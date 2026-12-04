#!/usr/bin/env python3
"""
Shurshik image-based animation prototype.

This pipeline uses the approved character artwork as the source of truth.
It does NOT redraw Shurshik with geometric primitives.

Input:
    assets/shurshik_reference.png

Output:
    output/shurshik_cutout.png
    output/shurshik_motion.gif
    output/shurshik_motion.mp4 (when FFmpeg is installed)

The first pass extracts the large standing Shurshik from the model-sheet image
with GrabCut seeded by the orange/cream fur colors, then animates the actual
cutout. It is deliberately conservative: no fake replacement anatomy.
"""
from __future__ import annotations

import argparse
import math
import shutil
import subprocess
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent
DEFAULT_INPUT = ROOT / "assets" / "shurshik_reference.png"
OUT = ROOT / "output"
REFERENCE_SIZE = (1280, 1169)
# Main large standing pose on the supplied character sheet, in reference pixels.
REFERENCE_CROP = (0, 0, 660, 800)


def load_reference(path: Path) -> np.ndarray:
    if not path.exists():
        raise FileNotFoundError(
            f"Не найден файл {path}. Сохрани исходный лист персонажа как "
            "assets/shurshik_reference.png."
        )
    image = cv2.imread(str(path), cv2.IMREAD_COLOR)
    if image is None:
        raise ValueError(f"Не удалось прочитать изображение: {path}")
    return image


def crop_main_pose(image: np.ndarray) -> np.ndarray:
    h, w = image.shape[:2]
    sx, sy = w / REFERENCE_SIZE[0], h / REFERENCE_SIZE[1]
    x0, y0, x1, y1 = REFERENCE_CROP
    crop = image[round(y0*sy):round(y1*sy), round(x0*sx):round(x1*sx)]
    if crop.size == 0:
        raise ValueError("Не удалось вырезать основную позу Шуршика.")
    return crop


def extract_character(crop: np.ndarray) -> Image.Image:
    """Extract the character from the forest/stump using color-seeded GrabCut."""
    h, w = crop.shape[:2]
    hsv = cv2.cvtColor(crop, cv2.COLOR_BGR2HSV)

    # Orange fur and warm cream fur are probable foreground seeds.
    orange = cv2.inRange(hsv, np.array([3, 65, 55]), np.array([28, 255, 255]))
    cream = cv2.inRange(hsv, np.array([8, 12, 135]), np.array([38, 175, 255]))
    seed = cv2.bitwise_or(orange, cream)

    mask = np.full((h, w), cv2.GC_PR_BGD, np.uint8)
    mask[seed > 0] = cv2.GC_PR_FGD

    # Keep the crop boundary as background; the main character is inside it.
    border = max(3, round(min(h, w) * 0.012))
    mask[:border, :] = cv2.GC_BGD
    mask[-border:, :] = cv2.GC_BGD
    mask[:, :border] = cv2.GC_BGD
    mask[:, -border:] = cv2.GC_BGD

    # Confident orange pixels seed the foreground.
    sure_orange = cv2.erode(orange, np.ones((5, 5), np.uint8), iterations=1)
    mask[sure_orange > 0] = cv2.GC_FGD

    bg_model = np.zeros((1, 65), np.float64)
    fg_model = np.zeros((1, 65), np.float64)
    cv2.grabCut(crop, mask, None, bg_model, fg_model, 7, cv2.GC_INIT_WITH_MASK)

    alpha = np.where(
        (mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD), 255, 0
    ).astype(np.uint8)

    # Remove tiny isolated color flecks without erasing thin tufts.
    count, labels, stats, _ = cv2.connectedComponentsWithStats(alpha, 8)
    if count > 1:
        keep = np.zeros_like(alpha)
        for idx in range(1, count):
            if stats[idx, cv2.CC_STAT_AREA] >= max(35, int(h*w*0.000025)):
                keep[labels == idx] = 255
        alpha = keep

    # Gentle edge cleanup, retaining the hand-drawn contour.
    alpha = cv2.medianBlur(alpha, 3)
    rgba = cv2.cvtColor(crop, cv2.COLOR_BGR2RGBA)
    rgba[:, :, 3] = alpha

    ys, xs = np.where(alpha > 0)
    if len(xs) == 0:
        raise RuntimeError("Сегментация не выделила персонажа. Нужна ручная маска.")
    pad = 8
    x0, x1 = max(0, xs.min()-pad), min(w, xs.max()+pad+1)
    y0, y1 = max(0, ys.min()-pad), min(h, ys.max()+pad+1)
    return Image.fromarray(rgba[y0:y1, x0:x1], "RGBA")


def animate_cutout(character: Image.Image, fps: int = 24, seconds: float = 4.0):
    """Animate the real extracted drawing with restrained breathing/bounce."""
    frames = []
    canvas_size = (960, 720)
    base = character.copy()
    max_w, max_h = 600, 650
    scale = min(max_w / base.width, max_h / base.height)
    base = base.resize(
        (round(base.width*scale), round(base.height*scale)),
        Image.Resampling.LANCZOS
    )

    total = round(fps * seconds)
    for frame_no in range(total):
        t = frame_no / fps
        bob = 5.0 * math.sin(2 * math.pi * t * 1.2)
        breathing = 1.0 + 0.008 * math.sin(2 * math.pi * t * 0.7)
        angle = 0.7 * math.sin(2 * math.pi * t * 0.45)

        width = max(1, round(base.width * breathing))
        height = max(1, round(base.height * breathing))
        sprite = base.resize((width, height), Image.Resampling.LANCZOS)
        sprite = sprite.rotate(angle, resample=Image.Resampling.BICUBIC, expand=True)

        frame = Image.new("RGBA", canvas_size, (190, 232, 242, 255))
        # Simple neutral forest-green ground line; no substitute character art.
        from PIL import ImageDraw
        draw = ImageDraw.Draw(frame)
        draw.rectangle((0, 610, canvas_size[0], 720), fill=(91, 151, 68, 255))
        x = (canvas_size[0] - sprite.width) // 2
        y = round(610 - sprite.height + bob)
        frame.alpha_composite(sprite, (x, y))
        frames.append(frame.convert("RGB"))

    return frames


def main():
    parser = argparse.ArgumentParser(description="Prepare and animate the approved Shurshik artwork.")
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--seconds", type=float, default=4.0)
    parser.add_argument("--fps", type=int, default=24)
    args = parser.parse_args()

    OUT.mkdir(parents=True, exist_ok=True)
    reference = load_reference(args.input)
    crop = crop_main_pose(reference)
    character = extract_character(crop)
    cutout_path = OUT / "shurshik_cutout.png"
    character.save(cutout_path)

    frames = animate_cutout(character, args.fps, args.seconds)
    gif_path = OUT / "shurshik_motion.gif"
    frames[0].save(
        gif_path, save_all=True, append_images=frames[1:],
        duration=round(1000/args.fps), loop=0, optimize=False
    )

    print(f"Character cutout: {cutout_path}")
    print(f"Animated preview: {gif_path}")

    ffmpeg = shutil.which("ffmpeg")
    if ffmpeg:
        mp4_path = OUT / "shurshik_motion.mp4"
        command = [
            ffmpeg, "-y", "-framerate", str(args.fps),
            "-i", str(OUT / "frame_%04d.png"),
            "-pix_fmt", "yuv420p", str(mp4_path)
        ]
        # Write numbered frames only when MP4 export is available.
        for index, frame in enumerate(frames):
            frame.save(OUT / f"frame_{index:04d}.png")
        subprocess.run(command, check=True, capture_output=True)
        print(f"MP4 video: {mp4_path}")
    else:
        print("FFmpeg не найден: GIF готов, MP4 можно собрать после установки FFmpeg.")


if __name__ == "__main__":
    main()
