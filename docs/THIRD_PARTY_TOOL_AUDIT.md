# Third-party tool audit (initial shortlist)

This is a tool-selection register, not a claim that these applications have been installed or tested on the creator's PC. Verify current release, installer, system requirements, and full license before adoption.

## Primary 2D animation candidates

### Tahoma2D
- Repository: https://github.com/Tahoma2D/tahoma2d
- Role: primary candidate for drawing, levels, scenes, camera work, compositing, and 2D animation authoring.
- Repository metadata checked: active, not archived; BSD 3-Clause license declared in LICENSE.txt.
- Integration strategy: use as a standalone authoring application. Do not copy its entire codebase into this project.
- Gate: install and test on the creator's Windows machine; validate a simple character scene and export format.

### OpenToonz
- Repository: https://github.com/opentoonz/opentoonz
- Role: alternative 2D animation authoring application and interchange route.
- Repository metadata checked: active, not archived; LICENSE.txt declares BSD 3-Clause for project contributions and points to separate licenses for third-party components and bundled brush assets.
- Integration strategy: standalone application, not embedded source code.
- Gate: compare workflow and export compatibility with Tahoma2D on the creator's hardware.

### Synfig Studio
- Repository: https://github.com/synfig/synfig
- Role: alternative vector/cut-out rigging and tweening tool.
- Repository metadata checked: active, not archived; GPL-3.0.
- Integration strategy: optional standalone tool. Do not copy GPL code into the main project without an explicit license compatibility decision.
- Gate: test deformation quality and whether its workflow fits the chosen character artwork.

## Assembly, effects, and delivery

### Remotion
- Repository: https://github.com/remotion-dev/remotion
- Role: programmatic shot assembly, titles, transitions, audio timing, camera-like transforms, and deterministic video rendering. It is not a replacement for a dedicated character drawing/rigging application.
- License note: current repository LICENSE.md describes a free tier for individuals and qualifying small organizations, plus a company license for other cases. Re-check eligibility before commercial use; do not assume the source being public means unrestricted commercial use.
- Gate: verify the exact version and license terms at the time of adoption.

### FFmpeg
- Repository: https://github.com/FFmpeg/FFmpeg
- Role: final muxing, encoding, format conversion, and audio/video utilities.
- License note: build configuration matters. FFmpeg may be LGPL or GPL depending on enabled components; select and record a specific build and its configuration.
- Gate: record the exact binary source, version, and build configuration.

### Particle effects
- Candidate: https://github.com/Protonemedia/Proton (re-check exact project identity before use)
- Candidate: https://github.com/tsparticles/tsparticles
- Role: optional procedural particles for sparks, dust, embers, and stylized bursts.
- Gate: inspect exact repository, license, maintenance, browser/runtime support, and render determinism. Prefer authored effect assets when procedural particles look too generic.

## Not approved yet
- Rigby2D, Bone-2D, and other small/new GitHub animation editors are not approved just because they appear in search. Verify maintainers, releases, export paths, license, and real production suitability first.
- Do not bundle third-party art, fonts, audio, model weights, or example scenes without separately checking their licenses.

## Decision rule
Prefer a stable standalone animation application for the actual character artwork and rigging, then use code for repeatable scene assembly and effects. Keep the project modular so a tool can be replaced without rebuilding all character assets.
