# Remotion animation system

Remotion is the single animation and rendering engine for this project. The active implementation is in ../../remotion/.

The Remotion project contains a reusable, frame-driven TypeScript motion library and an AnimationLab composition. Its current clips are idle (breathing / blink), walk, run, talk, gesture, point, laugh, surprised, react, turn, look, fall and recover.

Run it from the repository root:

    cd remotion
    npm install
    npm run studio

See ../../remotion/README.md for setup, rendering, and limitations.

## Important status

The AnimationLab is a technical motion-system preview using abstract shapes. It is not the approved lead-character rig and does not claim to be final animation. Character artwork must first be separated into clean, independently movable layers, repaired behind occlusions, and assigned reviewed pivot points. The same motion clips can then drive both lead characters through separate character adapters and acting profiles.

Older Python prototypes elsewhere in the repository are legacy experiments only; they are not the active animation engine.
