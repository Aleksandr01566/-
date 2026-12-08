# Animated Series Production Pipeline

## Goal

Build a reusable 2D production pipeline for an original comedy series. The quality target is the level of polish, readability, expressive acting, visual consistency, and comic timing associated with high-quality TV animation. This is a quality reference, not a request to copy another show's designs, assets, scripts, or visual identity.

The pipeline must be practical on the creator's Windows PC. Do not assume a powerful GPU. Prefer tools that can run locally, use CPU rendering where reasonable, and keep AI-assisted artwork generation optional rather than a runtime dependency.

## Repository strategy

- Keep the existing `main` branch intact as a recoverable baseline.
- Develop the series pipeline on `series-pipeline-foundation`.
- Do not delete either existing repository or overwrite the Shurshik work.
- Treat existing character concepts as visual references only until approved animation-ready artwork exists.
- Add third-party dependencies only after checking maintenance, license, runtime compatibility, export format, and hardware requirements.
- Keep an inventory of third-party code, assets, fonts, audio, and models with source URL, exact version/commit, license, and required attribution.
- Never assume that a public GitHub repository is automatically open-source or commercially reusable.

## Target architecture

### 1. Character artwork and rigs
- Layered 2D artwork with clean alpha edges and reconstructed hidden areas.
- Reusable rig interface for root, torso, head, arms, legs, hands, eyes, brows, eyelids, mouth, and optional secondary motion.
- Character-specific pivots, proportions, limits, and acting profiles.
- Support alternate drawings for genuine head/body turns; do not fake a profile view by rotating a flat front-facing drawing.
- Reusable animation clips: idle, breathing, walk, run, stop, turn, look, talk, blink, gesture, laugh, surprise, anger, fall, and recover.
- Animation blending and timing must be deterministic and frame-addressable.

### 2. Scene and camera system
- Scene timeline with shots, actors, props, backgrounds, audio cues, and transitions.
- Camera pan, zoom, shake, framing, and cuts.
- Layered environments for foreground/midground/background parallax and occlusion.
- Reusable sets and prop libraries, with per-shot overrides.

### 3. Effects
- Reusable effects for impact, dust, smoke, fire, sparks, electricity, portals, debris, speed lines, and comic accents.
- Prefer procedural/vector/particle effects where they remain visually controllable.
- Use rendered sprite sequences or image assets where they provide better art direction.
- Effects must be adjustable by duration, scale, intensity, and color.

### 4. Dialogue and audio
- Dialogue timing stored independently from rendered video.
- Voice tracks, room tone, music, and sound effects on separate tracks.
- Lip-sync driven by timed mouth cues or phoneme/viseme analysis, with manual override.
- Subtitles and localization support.
- Do not depend on one paid cloud voice service; keep voice generation and recorded dialogue replaceable.

### 5. Rendering and delivery
- Use a deterministic scene description and frame renderer.
- Evaluate Remotion as the episode assembly/timeline layer; evaluate a dedicated 2D rigging tool for character animation rather than forcing Remotion to become a rig editor.
- Use FFmpeg for final encoding/muxing where appropriate.
- Export preview renders quickly and final masters at the selected resolution/frame rate.
- Keep render settings configurable for low-memory/CPU-only machines.

## Third-party project acceptance checklist

Before integrating any GitHub project:

1. Confirm the repository URL, maintainer, recent activity, release/version, open issues, and whether it is archived.
2. Read the actual LICENSE file and check whether it covers code, assets, fonts, and example media.
3. Confirm compatibility with Windows and the chosen runtime (Python, browser/JS, Blender, or other).
4. Check whether it can export/import a usable format (SVG, PNG sequence, JSON, glTF, video, audio, etc.).
5. Run a minimal isolated proof of concept before adding it to the production pipeline.
6. Pin a version or commit and document modifications.
7. Keep optional integrations behind adapters so a dependency can be replaced without rewriting the whole project.

Candidate categories to investigate (not yet approved dependencies):
- 2D skeletal animation and deformation.
- SVG/Canvas/particle effects.
- Procedural backgrounds and map/environment generators.
- Audio editing, speech-to-text, and local TTS.
- Lip-sync/viseme extraction.
- Timeline/video rendering and encoding.
- Storyboard/shot management.

No candidate is considered integrated or tested merely because it is listed here.

## Quality gates

### Gate A — approved character model
- Consistent face and proportions across front, three-quarter, profile, and back views.
- Clean linework, readable silhouette, controlled color palette.
- Layered artwork with clean overlaps and no missing hidden anatomy.
- Expression sheet and mouth/eye shapes reviewed by the creator.

### Gate B — animation test
Create a 10–15 second shot with two characters. It must include:
- idle/breathing and blinking;
- dialogue with readable mouth movement;
- at least two distinct gestures;
- a reaction and a change of expression;
- a camera change or motivated camera move;
- one environmental interaction or prop action.

Review the rendered video, not only the code or editor preview. Check silhouette stability, pivots, intersections, timing, facial readability, and frame-to-frame consistency.

### Gate C — effects and environment
Add a layered location, parallax, foreground occlusion, and at least two effects. Check that effects support the action rather than obscure characters.

### Gate D — episode assembly
Only after the short shot passes review, add reusable shot sequencing, audio mix, subtitles, transitions, and full-episode export.

## Immediate next steps

1. Audit the current repository and preserve the existing character/rig work.
2. Inspect candidate animation tools and their licenses; shortlist one primary 2D rigging route and one fallback.
3. Check the creator's Windows hardware and installed software before selecting heavy tools.
4. Build one approved character model from the supplied reference artwork.
5. Produce and visually review the first 10–15 second two-character test.
6. Expand the reusable library only after the test passes.

## Non-goals for the first milestone

- No full episode automation.
- No giant asset library before the first shot works.
- No automatic generation of finished characters from a single flattened image.
- No copying of proprietary character designs, animation clips, backgrounds, music, or other show assets.
- No claim of production quality based only on successful compilation or unit tests.
