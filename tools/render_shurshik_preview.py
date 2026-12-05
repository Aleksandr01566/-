"""Deterministic preview renderer for an extracted Shurshik sprite.

This produces a real MP4 from the extracted artwork, but currently animates
the complete cutout as a held cel (camera drift / subtle whole-sprite motion).
It is a pipeline validation render, not the final articulated character rig.
"""
from pathlib import Path
import argparse
import cv2
import numpy as np

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--input", default="build/shurshik_cutout.png")
    p.add_argument("--output", default="build/shurshik_preview.mp4")
    p.add_argument("--seconds", type=float, default=3.0)
    p.add_argument("--fps", type=int, default=24)
    args = p.parse_args()

    src = cv2.imread(args.input, cv2.IMREAD_UNCHANGED)
    if src is None or src.ndim != 3 or src.shape[2] != 4:
        raise SystemExit(f"Expected RGBA cutout at {args.input}")
    h,w = 1080,1920
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    writer = cv2.VideoWriter(str(out), cv2.VideoWriter_fourcc(*"mp4v"), args.fps, (w,h))
    if not writer.isOpened():
        raise SystemExit("Could not initialize MP4 writer")

    sh,sw = src.shape[:2]
    scale = min(1050/sw, 930/sh)
    nw,nh = int(sw*scale),int(sh*scale)
    sprite = cv2.resize(src,(nw,nh),interpolation=cv2.INTER_LANCZOS4)
    total = max(1,int(args.seconds*args.fps))
    yy,xx = np.mgrid[0:h,0:w]
    for i in range(total):
        t=i/args.fps
        # Simple forest-color stage to validate alpha compositing and export.
        bg=np.zeros((h,w,3),np.uint8)
        bg[:]=(54,76,48)
        glow=np.clip(1.0-((xx-w*.5)**2/(w*.8)**2+(yy-h*.36)**2/(h*.8)**2),0,1)
        bg[:,:,1]=np.clip(bg[:,:,1].astype(float)+glow*38,0,255).astype(np.uint8)
        bg[:,:,2]=np.clip(bg[:,:,2].astype(float)+glow*12,0,255).astype(np.uint8)
        # Slow camera float; the character artwork itself remains intact.
        bob=int(np.sin(t*2*np.pi*.8)*3)
        x=(w-nw)//2
        y=(h-nh)//2+bob
        roi=bg[y:y+nh,x:x+nw]
        a=sprite[:,:,3:4].astype(np.float32)/255.0
        roi[:]=np.clip(sprite[:,:,:3]*a+roi*(1-a),0,255).astype(np.uint8)
        writer.write(bg)
    writer.release()
    print(f"Rendered {total} frames to {out}")

if __name__ == "__main__":
    main()
