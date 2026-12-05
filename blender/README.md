# Shurshik — procedural character project

This repository contains the approved visual reference and a Blender generator.

## Build in Blender
1. Open a new empty Blender file (3.6 LTS or 4.x).
2. Open the Scripting workspace.
3. Open `blender/create_shurshik.py`.
4. Run Script, inspect the camera view, then press F12.
5. Save the resulting scene as `shurshik.blend`.

The script uses built-in Blender Python only. It creates a stylized cartoon squirrel, separate facial/body pieces, a starter armature, six named Actions, camera and lights.

## Included Actions
- `SHURSHIK_Idle` — subtle breathing/head/tail loop
- `SHURSHIK_Point` — pointing gesture
- `SHURSHIK_Laugh` — bouncing laugh
- `SHURSHIK_Startled` — startled recoil
- `SHURSHIK_Smug` — smug pose
- `SHURSHIK_TailWag` — looping tail sway

## Accuracy and limitations
This is a procedural starter asset, not a finished studio-ready character. The shapes are separate objects attached to a starter armature; this is not yet a deformation-weighted mesh. Facial parts are separate objects; eyelid blink and phoneme mouth shapes still need proper shape keys/controllers. The generated actions must be inspected in Blender because the script has not been executed in this environment. The approved reference sheet remains the design authority.

No existing repository content is deleted by this update.
