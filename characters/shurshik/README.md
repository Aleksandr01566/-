# Shurshik production package

This directory is the character-specific package for PhotoMotion.

## Current implementation
- `design_spec.md`: approved visual design and acceptance criteria.
- `rig.py`: normalized transform/pose interface, facial controls and five-joint tail follow-through.
- `animations.py`: named, reusable acting clips (idle, point, laugh, startled, smug, talk).
- `tests/test_rig.py`: automated checks for the pose and clip API.

## Run tests
From the repository root:

```bash
python -m unittest discover -s characters/shurshik/tests -v
```

## Important production status
The code currently provides animation controls and clip sampling, not a finished rendered character. The approved model-sheet still needs to be converted into clean transparent artwork layers, including reconstructed hidden areas. A true character renderer must bind those layers to the rig and be validated with a rendered turn/pose test. Do not use geometric placeholder art as a substitute for the approved character.
