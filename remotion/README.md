# Remotion production workspace

This is the animation and rendering engine for the series. GitHub stores source code, motion clips, scene definitions and artwork; Remotion Studio and rendering run on your Windows PC (or a configured CI runner).

## Requirements

- Windows 10/11, 64-bit
- Node.js 20 LTS or 22 LTS (recommended)
- npm (included with Node.js)
- Git

Remotion 4.0.549 and its CLI are pinned to the same exact version. React and TypeScript are pinned in package.json.

## First run (PowerShell)

```powershell
cd remotion
npm install
npm run typecheck
npm run studio
```

Remotion Studio opens in your browser. Select AnimationLab. It is a technical preview of the motion engine, not the finished lead-character artwork.

## Render a test

```powershell
npm run render
```

The MP4 is written to remotion/out/animation-lab.mp4. To render a still frame:

```powershell
New-Item -ItemType Directory -Force out | Out-Null
npm run render-still
```

## Motion library

The frame-driven clips live in src/motion/clips.ts: idle (breathing and blink), walk, run, talk, gesture, point, laugh, surprised, react, turn, look, fall and recover.

Each clip returns normalized transforms and facial controls. Character-specific pivot maps, artwork layers, proportions and acting profiles will be connected separately; motion definitions do not contain or replace character artwork.

## Folder map

- src/motion/ — reusable frame-based motion functions and pose types
- src/compositions/ — test and episode compositions
- src/characters/ — reserved for approved character rigs and artwork adapters
- public/characters/ — reserved for approved exported artwork layers
- out/ — local renders (do not commit large renders)

## Quality boundary

AnimationLab uses abstract technical shapes solely to verify Remotion, timing and motion sampling. It is not a character design, rig, lip-sync solution, or finished animation. Do not mark the first animation milestone complete until approved layered artwork is rigged, a scene is rendered, and the video has been visually reviewed.

## License note

Remotion has its own licensing terms. Review the current terms before commercial production: https://www.remotion.dev/license
