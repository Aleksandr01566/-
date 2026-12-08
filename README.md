# Animated Series Production Pipeline

This repository is being reorganized into a reusable production workspace for an original 2D comedy series.

## Current development branch
Use `series-pipeline-foundation` for active work. The `main` branch remains untouched as a baseline.

## What is already here
- `characters/shurshik/` — preserved prototype character specification, pose API, animation clips, and tests from earlier experiments. This is legacy prototype material, not yet the approved lead-character rig.
- `blender/` and `tools/` — earlier artwork extraction and preview experiments. Their output must be visually checked; a whole-image cutout is not articulated character animation.
- `docs/PRODUCTION_PIPELINE_PLAN.md` — target architecture and quality gates.
- `docs/THIRD_PARTY_TOOL_AUDIT.md` — initial external tool shortlist and licensing checks.
- `production/` — new workspace for character assets, locations, effects, episode scene data, and license records.

## Production direction
- Use a dedicated 2D animation application for artwork, drawing, and character rigging.
- Use programmatic tools for repeatable scene assembly, camera moves, effects, audio timing, subtitles, and final rendering.
- Keep the pipeline modular; do not copy large third-party applications into this repository.
- Preserve original layered artwork and track the license/source of every external asset.
- Target high-quality TV animation polish and expressive acting without copying another show's characters, designs, assets, or scripts.

## First milestone
Create and review a 10–15 second scene with the two approved lead characters. The shot must demonstrate facial acting, dialogue/lip-sync, gestures, a reaction, camera staging, and a small interaction with the environment. Do not call the milestone complete until an actual rendered video has been visually reviewed.

## Validation
The existing Python prototype tests can be run with:
```bash
python -m unittest discover -s characters/shurshik/tests -v
```

The repository CI runs this test suite on pushes and pull requests. This validates the legacy pose API only; it does not validate final character art or animation quality.
