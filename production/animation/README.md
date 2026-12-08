# Shared 2D animation rig

The two lead characters use one shared animation system and separate acting profiles.

- `shared_rig.py` defines normalized body-part transforms, facial controls, reusable clips, and character-specific performance parameters.
- `profiles.py` (planned) will hold the final pivot positions and proportions after each approved model sheet is prepared.
- `tests/` checks deterministic sampling and distinct performance profiles.

Important: this is the procedural motion layer, not a finished rigged character. It does not create missing artwork, hidden body parts, clean joints, or alternate views. The next step is to connect these controls to the approved layered artwork using a dedicated 2D animation tool/export format.
