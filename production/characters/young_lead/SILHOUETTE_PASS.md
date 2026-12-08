# Young lead — first silhouette pass

The source illustration is a single flattened image. This stage creates a
**rough whole-character alpha cutout** so the character can be composited over a
new background. It does not separate head, torso, arms, hands, legs or facial
features into independently animatable layers.

## Recreate the draft

```bash
python -m pip install opencv-python numpy
python tools/character-layer-mapper/make_silhouette.py source.webp output.png
```

The polygon is calibrated to the current 864×1152 young-lead reference. The
result needs manual edge cleanup. In particular, inspect the raised fingers,
drink/straw, jacket outline, trouser edges and both shoes on a checkerboard.

## What this unlocks

- A first transparent character cutout for compositing and scale/position tests.
- A basis for separating the character from the rooftop background.
- A clear next step: hand-authored masks and repaired hidden areas for each
  independently moving body part.

## What it does not unlock

A whole-character cutout cannot safely animate a wave, walk cycle, head turn or
mouth shapes. Those require separate layers and painted/inpainted pixels behind
overlapping parts. Do not treat this automatic mask as production-ready.
