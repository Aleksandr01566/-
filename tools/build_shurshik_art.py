"""Prepare an alpha cutout from the approved Shurshik model sheet.

Input: assets/shurshik_reference.png (the author's approved sheet).
Output: build/shurshik_cutout.png and build/shurshik_mask.png.

This is a supervised first-pass extraction, not automatic decomposition into
independent body parts. Inspect the mask before treating it as production art.
"""
from pathlib import Path
import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "assets" / "shurshik_reference.png"
OUT = ROOT / "build"
# Main standing pose on the left side of the supplied character sheet.
# Coordinates are proportional to the original 1312x1199 reference.
ROI = (0.0, 0.0, 0.505, 0.665)

def main():
    if not SOURCE.exists():
        raise SystemExit(
            f"Missing {SOURCE}. Put the approved character sheet at this path "
            "without changing its design or cropping."
        )
    image = cv2.imread(str(SOURCE), cv2.IMREAD_COLOR)
    if image is None:
        raise SystemExit(f"Cannot read image: {SOURCE}")
    h, w = image.shape[:2]
    x0, y0, x1, y1 = ROI
    x, y = int(w*x0), int(h*y0)
    rw, rh = int(w*(x1-x0)), int(h*(y1-y0))
    crop = image[y:y+rh, x:x+rw].copy()

    # GrabCut initializes a foreground estimate inside a tight rectangle.
    # A conservative interior polygon marks the large silhouette as probable
    # foreground; the outer margin remains definite background.
    mask = np.full((rh, rw), cv2.GC_BGD, np.uint8)
    margin = max(8, int(min(rw, rh)*0.025))
    rect = (margin, margin, rw-2*margin, rh-2*margin)
    mask[margin:rh-margin, margin:rw-margin] = cv2.GC_PR_FGD

    # Keep the main character and exclude the stump as much as possible.
    # These points are normalized to the cropped standing-pose region.
    poly = np.array([
        [0.00,0.20],[0.10,0.10],[0.32,0.05],[0.48,0.00],
        [0.72,0.05],[0.91,0.20],[0.99,0.42],[0.91,0.62],
        [0.86,0.80],[0.92,0.94],[0.75,0.98],[0.57,0.91],
        [0.40,0.97],[0.22,0.90],[0.08,0.75],[0.00,0.55]
    ], np.int32)
    poly[:,0] = (poly[:,0] * (rw-1)).astype(np.int32)
    poly[:,1] = (poly[:,1] * (rh-1)).astype(np.int32)
    polygon_mask = np.zeros((rh,rw), np.uint8)
    cv2.fillPoly(polygon_mask, [poly], 1)
    mask[polygon_mask == 1] = cv2.GC_PR_FGD

    # The lower band contains the stump; mark most of it as background.
    # Feet overlapping the stump may need manual mask correction.
    mask[int(rh*0.91):, :] = cv2.GC_BGD
    bgd = np.zeros((1,65), np.float64)
    fgd = np.zeros((1,65), np.float64)
    cv2.grabCut(crop, mask, rect, bgd, fgd, 8, cv2.GC_INIT_WITH_MASK)
    alpha = np.where((mask==cv2.GC_FGD)|(mask==cv2.GC_PR_FGD),255,0).astype(np.uint8)

    # Clean isolated speckles, preserve fine hair edges with a light feather.
    kernel = np.ones((3,3), np.uint8)
    alpha = cv2.morphologyEx(alpha, cv2.MORPH_CLOSE, kernel)
    alpha = cv2.GaussianBlur(alpha, (3,3), 0.55)
    rgba = cv2.cvtColor(crop, cv2.COLOR_BGR2BGRA)
    rgba[:,:,3] = alpha

    OUT.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(OUT/"shurshik_cutout.png"), rgba)
    cv2.imwrite(str(OUT/"shurshik_mask.png"), alpha)
    print(f"Wrote {OUT/'shurshik_cutout.png'}")
    print(f"Wrote {OUT/'shurshik_mask.png'}")
    print("Review the mask: this is one extracted pose, not a layered rig.")

if __name__ == "__main__":
    main()
