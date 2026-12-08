# Animated Series Production Pipeline

Active development branch: `series-pipeline-foundation`.

## Animation engine

The series uses **Remotion** as its single animation and rendering engine. The runnable project, reusable TypeScript motion clips, AnimationLab preview, setup instructions and automated type-check workflow are in [`remotion/`](remotion/README.md).

To start on Windows PowerShell:

```powershell
cd remotion
npm install
npm run typecheck
npm run studio
```

Choose **AnimationLab** in Remotion Studio. This is a technical motion preview; the approved character artwork and final rigs are not connected yet. See the Remotion README for rendering and current limitations.

## Existing production materials

- `production/characters/young_lead/` — character reference review, layer plan and artwork preparation notes.
- `production/characters/young_lead/reference_collage/` — six uploaded character reference sheets.
- `tools/character-layer-mapper/` — browser-based manual layer/mask mapping and image QA tools.
- `production/episodes/` — episode scene data and schema.
- `blender/`, `characters/shurshik/`, and earlier Python scripts — preserved legacy experiments, not the active Remotion engine.

## Production quality gate

The first real animation milestone is a short scene using approved, properly separated character artwork, expressive acting, dialogue/lip-sync, camera staging and a rendered video that has been visually reviewed. A successful TypeScript check or abstract rig preview alone does not satisfy that milestone.
