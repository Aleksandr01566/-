# Preparing the first lead character

Source reference: the uploaded full-body young character illustration (brown tousled hair, expressive face, teal/purple/orange bomber jacket, beige shirt, olive cargo trousers, colorful high-top shoes).

## Current approach
Keep the supplied illustration as the visual source. Do not redraw it as crude vector shapes. The first practical step is to create polygon masks for separate parts, preserving original pixels. The in-browser mapper is at `tools/character-layer-mapper/index.html`.

## Layer order and rig plan
Back-to-front suggested order:
1. rear hair
2. torso / shirt
3. upper legs and lower legs
4. shoes
5. upper arms, forearms, hands
6. jacket front and collar
7. neck and head
8. eyes / brows / mouth overlays
9. front hair / accessories

The source image is a single flat illustration. A polygon mask alone cannot invent pixels hidden behind an arm, jacket, head, or prop. For clean movement, create hidden-area patches / inpainting for shoulders, elbows, wrists, waist, knees, and neck, or constrain early motion to subtle rotations that do not expose missing regions.

## First animation milestone
- neutral idle with breathing and occasional blink
- small head turn / glance
- right-hand gesture
- talking mouth shapes
- short walk cycle only after limb overlaps are repaired

## Character-specific rig mapping
Use the shared clip sampler in `production/animation/shared_rig.py`. Map its normalized transforms to per-character pivots. The second character reuses clips but gets its own pivot map and ActingProfile.

## Non-destructive asset QA
Keep the untouched source file in a separate `source/` folder and never overwrite it. Export each part as a full-canvas RGBA PNG in `layers/`; do not crop layers independently because the common canvas preserves pivot alignment. For ordinary cutout layers, preserve original RGB pixels exactly and use alpha only to define visibility. Intentional painted repairs should be isolated and documented.

Run the layer checker before rigging:

```bash
python -m pip install pillow numpy
python tools/character-layer-mapper/validate_layers.py source/young_lead.png layers/ --report layer-qa.json
```

The checker verifies canvas dimensions, empty layers, visible RGB changes, and pairwise mask overlaps. Overlap warnings are not automatically errors: shoulder/elbow/hip joint overlaps may be intentional, but must be reviewed visually. The checker cannot judge anatomy or whether a hidden area has been reconstructed convincingly.

## Quality gate
Do not call this production-ready until the model has front/three-quarter/side consistency, repaired occluded areas, clean joint deformations, readable facial poses, and a rendered 10–15 second scene. Every layer set must also pass the technical checks above and a human visual review at 100% zoom.
