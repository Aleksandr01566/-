# Third-party tool audit (initial shortlist)

This is a tool-selection register, not a claim that these applications have been installed or tested on the creator's PC. Verify current releases, installers, system requirements, and full licenses before adoption.

## Primary 2D animation candidates

### Tahoma2D
- Repository: https://github.com/Tahoma2D/tahoma2d
- Role: standalone authoring application for drawing, levels, scenes, camera work, compositing, and 2D animation.
- Repository checked: active and not archived; LICENSE.txt declares BSD 3-Clause for project contributions and identifies separate notices for bundled third-party components/assets.
- Strategy: primary candidate to test first. Do not copy the whole application into this repository.
- Gate: install on the creator's Windows PC; create one short scene and test export.

### OpenToonz
- Repository: https://github.com/opentoonz/opentoonz
- Role: alternative 2D animation authoring application and interchange route.
- Repository checked: active and not archived; LICENSE.txt declares BSD 3-Clause for project contributions and points to separate licenses for third-party components and bundled brush assets.
- Strategy: fallback if Tahoma2D workflow or export is unsuitable.

### Synfig Studio
- Repository: https://github.com/synfig/synfig
- Role: optional vector/cut-out rigging and tweening application.
- Repository checked: active and not archived; GPL-3.0.
- Strategy: standalone alternative only. Do not copy GPL code into this repository without a deliberate license-compatibility decision.

## Programmatic assembly and delivery

### Remotion
- Repository: https://github.com/remotion-dev/remotion
- Role: programmatic shot assembly, titles, transitions, audio timing, camera-like transforms, and deterministic video rendering. Not a replacement for character drawing or rigging.
- License note: current LICENSE.md provides a free tier for individuals and qualifying small organizations, and a company license for other cases. Re-check eligibility before commercial use.
- Gate: verify exact version and license terms before adoption.

### FFmpeg
- Repository: https://github.com/FFmpeg/FFmpeg
- Role: final muxing, encoding, format conversion, and audio/video utilities.
- License note: build configuration matters; FFmpeg builds can be LGPL or GPL depending on enabled components.
- Gate: record the exact binary source, version, and build configuration.

### Lottie Web
- Repository: https://github.com/airbnb/lottie-web
- Role: playback of exported motion-graphics animations (for example, authored elsewhere). Useful for titles and small motion graphics, not the main character rig.
- Repository checked: MIT license declared.
- Gate: test supported features and render/export fidelity before use.

## Audio helper

### whisper.cpp
- Repository: https://github.com/ggml-org/whisper.cpp
- Role: local speech-to-text and subtitle/transcript timing assistance. It does not generate voices or perform character lip-sync by itself.
- Repository checked: MIT license declared.
- Gate: test model size and speed on the creator's hardware; model files have their own terms and must be checked separately.

## Effects
No particle engine is approved yet. We will select one only after confirming the exact repository, license, browser/runtime support, deterministic rendering, and whether its output matches the show's art direction. For stylized cartoon explosions and smoke, authored sprite sequences may outperform generic particle presets.

## Not approved yet
- Rigby2D, Bone-2D, and other small/new GitHub animation editors are not approved just because they appear in search. Verify maintainers, releases, export paths, license, and real production suitability first.
- Do not bundle third-party art, fonts, audio, brushes, model weights, or example scenes without separately checking their licenses.

## Decision rule
Use a dedicated animation application for artwork and character animation; use code for repeatable scene assembly and effects. Keep all integrations modular so a tool can be replaced without rebuilding character assets.
