"""Create a first-pass character silhouette alpha from the supplied source artwork.

This is deliberately a coarse cutout, not semantic part segmentation. Review the
PNG on a checkerboard before rigging; manually repair hands, hair, shoes and
occluded edges in an image editor before using it in production.
Requires: opencv-python, numpy.
"""
from pathlib import Path
import argparse
import cv2
import numpy as np

# Polygon is authored for the current 864x1152 young-lead reference.
POLYGON = np.array([
    [365,55],[405,48],[455,57],[500,105],[512,180],[500,235],
    [535,260],[590,300],[630,390],[658,480],[635,520],[590,535],
    [578,580],[595,690],[590,800],[625,930],[650,1035],[625,1095],
    [575,1118],[530,1095],[515,1030],[500,970],[470,970],[455,1030],
    [445,1080],[395,1090],[330,1070],[275,1080],[250,1050],[265,1000],
    [285,930],[300,850],[300,760],[310,680],[315,625],[290,610],
    [270,570],[240,520],[220,470],[205,430],[185,395],[180,365],
    [195,345],[215,355],[235,390],[220,330],[205,290],[185,265],
    [180,245],[195,225],[215,230],[245,280],[265,315],[280,300],
    [300,285],[320,270],[345,250],[350,220],[360,180],[350,135]
], dtype=np.int32)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("source", type=Path)
    ap.add_argument("output", type=Path)
    args = ap.parse_args()
    image = cv2.imread(str(args.source), cv2.IMREAD_COLOR)
    if image is None:
        raise SystemExit(f"Cannot read image: {args.source}")
    h, w = image.shape[:2]
    if (w, h) != (864, 1152):
        raise SystemExit(f"Expected 864x1152 reference, got {w}x{h}; adjust POLYGON.")
    seed = np.zeros((h, w), np.uint8)
    cv2.fillPoly(seed, [POLYGON], 1)
    labels = np.where(seed == 1, cv2.GC_PR_FGD, cv2.GC_BGD).astype(np.uint8)
    core = cv2.erode(seed, np.ones((25, 25), np.uint8))
    labels[core == 1] = cv2.GC_FGD
    bgd = np.zeros((1, 65), np.float64)
    fgd = np.zeros((1, 65), np.float64)
    cv2.grabCut(image, labels, None, bgd, fgd, 8, cv2.GC_INIT_WITH_MASK)
    binary = np.where(
        (labels == cv2.GC_FGD) | (labels == cv2.GC_PR_FGD), 255, 0
    ).astype(np.uint8)
    alpha = cv2.GaussianBlur(binary, (3, 3), 0.6)
    rgba = cv2.cvtColor(image, cv2.COLOR_BGR2BGRA)
    rgba[:, :, 3] = alpha
    args.output.parent.mkdir(parents=True, exist_ok=True)
    if not cv2.imwrite(str(args.output), rgba):
        raise SystemExit(f"Cannot write: {args.output}")
    print(f"Wrote draft cutout: {args.output}")

if __name__ == "__main__":
    main()
