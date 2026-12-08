# Shared 2D animation rig

This package is the reusable motion layer for both lead characters. The same clips are sampled for each character, while each character supplies its own proportions, pivot map, artwork layers, and acting profile.

## Current motion library

- idle / breathing / blink
- walk / run
- talk (mouth-open control for a renderer or viseme adapter)
- gesture / point
- laugh / surprised / react
- turn / look
- fall / recover

## Design

- shared_rig.py returns a normalized pose for any timestamp; it does not depend on a specific frame rate.
- ActingProfile changes motion amplitude, tempo, blink cadence, posture, gait, and reaction delay.
- A renderer maps each part transform to the actual character's artwork and pivot points.
- Both characters can share the clip library. Their visual models and pivot maps remain independent.

## Current limitation

The code is not yet attached to the two approved portrait references. The references must be available as source images and prepared into clean, layered artwork (head, torso, upper/lower limbs, hands, feet, eyes, brows, mouth, and clothing). Do not use this motion layer with a crude placeholder and call it a finished character.

Run tests:

    python -m unittest discover -s production/animation/tests -v
