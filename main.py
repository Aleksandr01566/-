from PIL import Image, ImageDraw
import math
from pathlib import Path

W, H = 640, 360
OUT = Path("output")
OUT.mkdir(exist_ok=True)

def ellipse(draw, box, fill, outline="#3b2419", width=4):
    draw.ellipse(box, fill=fill, outline=outline, width=width)

def draw_scene(frame):
    t = frame / 24
    im = Image.new("RGB", (W, H), "#b8e6f2")
    d = ImageDraw.Draw(im)

    # Simple layered forest background
    d.rectangle((0, 245, W, H), fill="#78b85a")
    for x, y, r, c in [(45, 125, 78, "#4b9b57"), (170, 105, 95, "#63aa58"),
                       (495, 115, 100, "#4b9b57"), (610, 135, 85, "#68ae5d")]:
        ellipse(d, (x-r, y-r, x+r, y+r), c, outline=c, width=1)
    d.rectangle((0, 260, W, H), fill="#579a45")
    for x in range(20, W, 42):
        d.ellipse((x, 278 + (x % 3)*7, x+9, 288 + (x % 3)*7), fill="#d8e98a")

    # Character bounce and tail wag
    bob = int(7 * math.sin(t * math.tau))
    cx, cy = 320, 220 + bob
    tail_wag = math.sin(t * math.tau * 2) * 10

    # Big fluffy tail
    ellipse(d, (cx+36, cy-104+tail_wag, cx+168, cy+38+tail_wag), "#c96a2d", width=5)
    ellipse(d, (cx+65, cy-76+tail_wag, cx+142, cy+13+tail_wag), "#f5c58c", outline="#f5c58c", width=1)

    # Body, belly, head and ears
    ellipse(d, (cx-43, cy+12, cx+40, cy+112), "#d97832")
    ellipse(d, (cx-22, cy+42, cx+25, cy+101), "#f5c58c", outline="#f5c58c", width=1)
    ellipse(d, (cx-53, cy-105, cx-8, cy-48), "#d97832")
    ellipse(d, (cx+8, cy-105, cx+53, cy-48), "#d97832")
    ellipse(d, (cx-65, cy-100, cx+65, cy+30), "#df8138")

    # Face details
    ellipse(d, (cx-39, cy-65, cx-7, cy-24), "white", width=3)
    ellipse(d, (cx+8, cy-65, cx+40, cy-24), "white", width=3)
    ellipse(d, (cx-25, cy-53, cx-12, cy-32), "#251b18", outline="#251b18", width=1)
    ellipse(d, (cx+20, cy-53, cx+33, cy-32), "#251b18", outline="#251b18", width=1)
    ellipse(d, (cx-9, cy-22, cx+10, cy-8), "#51251d", outline="#51251d", width=1)
    d.arc((cx-28, cy-25, cx+29, cy+14), 5, 175, fill="#51251d", width=5)
    d.line((cx-8, cy-7, cx-2, cy+1, cx+4, cy-7), fill="white", width=3)

    # Arms and feet
    d.line((cx-34, cy+43, cx-67, cy+24), fill="#b95e2b", width=13)
    d.line((cx+34, cy+43, cx+67, cy+23), fill="#b95e2b", width=13)
    ellipse(d, (cx-52, cy+98, cx-5, cy+119), "#6d3925")
    ellipse(d, (cx+5, cy+98, cx+52, cy+119), "#6d3925")

    # Speech bubble: a little signature laugh
    if frame % 48 < 22:
        d.rounded_rectangle((cx+80, cy-145, cx+195, cy-92), radius=14, fill="white", outline="#3b2419", width=3)
        d.polygon([(cx+95, cy-94), (cx+84, cy-78), (cx+119, cy-94)], fill="white", outline="#3b2419")
        d.text((cx+98, cy-130), "ХЕ-ХЕ!", fill="#3b2419")

    d.text((18, 18), "ЛЕСНОЙ БЕСПРЕДЕЛ — ТЕСТ №1", fill="#24452b")
    d.text((18, 328), "Пробная процедурная анимация Шуршика", fill="white")
    return im

frames = [draw_scene(i) for i in range(96)]
frames[0].save(OUT / "shurshik_test.gif", save_all=True,
               append_images=frames[1:], duration=42, loop=0, optimize=True)
frames[0].save(OUT / "shurshik_preview.png")
print("Готово: output/shurshik_test.gif и output/shurshik_preview.png")
