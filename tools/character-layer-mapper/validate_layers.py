"""Quality checks for non-destructive character layer exports.

Expected layout:
  source.png
  layers/
    head.png
    torso.png
    ...

Each layer is a full-canvas RGBA PNG. By default, visible RGB pixels must match
the source exactly; this catches accidental repainting/resampling. Use
--allow-painted only when a layer intentionally contains repaired/inpainted
pixels. This tool checks files; it does not create or repair artwork.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image


def load_rgba(path: Path) -> np.ndarray:
    with Image.open(path) as im:
        return np.asarray(im.convert("RGBA")).copy()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path, help="Untouched reference image")
    parser.add_argument("layers", type=Path, help="Folder of full-canvas RGBA PNGs")
    parser.add_argument("--allow-painted", action="store_true",
                        help="Do not fail when visible RGB differs from source")
    parser.add_argument("--report", type=Path, default=None,
                        help="Optional JSON report path")
    args = parser.parse_args()

    source = load_rgba(args.source)
    h, w = source.shape[:2]
    files = sorted(args.layers.glob("*.png"))
    errors: list[str] = []
    warnings: list[str] = []
    records = []
    if not files:
        errors.append(f"No PNG layers found in {args.layers}")

    masks: dict[str, np.ndarray] = {}
    for path in files:
        layer = load_rgba(path)
        if layer.shape[:2] != (h, w):
            errors.append(f"{path.name}: canvas {layer.shape[1]}x{layer.shape[0]} != source {w}x{h}")
            continue
        alpha = layer[:, :, 3]
        visible = alpha > 0
        count = int(visible.sum())
        if count == 0:
            errors.append(f"{path.name}: fully transparent layer")
            continue
        masks[path.name] = visible
        ys, xs = np.where(visible)
        changed = int(np.any(layer[:, :, :3] != source[:, :, :3], axis=2)[visible].sum())
        if changed and not args.allow_painted:
            errors.append(f"{path.name}: {changed} visible pixels differ from source; inspect resampling/repaint")
        elif changed:
            warnings.append(f"{path.name}: {changed} visible pixels differ from source (allowed; verify repairs manually)")
        records.append({
            "file": path.name,
            "visible_pixels": count,
            "bbox_xyxy": [int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1],
            "rgb_pixels_different_from_source": changed,
        })

    names = list(masks)
    overlaps = []
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            n = int(np.logical_and(masks[a], masks[b]).sum())
            if n:
                overlaps.append({"a": a, "b": b, "overlap_pixels": n})
    if overlaps:
        warnings.append("Layer overlaps exist; some are intentional at joints, but review them before rigging.")

    report = {
        "source": str(args.source),
        "canvas": [w, h],
        "layer_count": len(records),
        "layers": records,
        "overlaps": overlaps,
        "warnings": warnings,
        "errors": errors,
        "status": "FAIL" if errors else ("REVIEW" if warnings else "PASS"),
    }
    rendered = json.dumps(report, ensure_ascii=False, indent=2)
    print(rendered)
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(rendered + "\n", encoding="utf-8")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
