# Seasonal asset attribution

## dendrite-snowflake.svg
- Source: https://www.plotcaster.com/svg/snowflake/dendrite/
- Licence: Free for personal and commercial use, no sign-up (as stated on the source page, retrieved 2026-12-14).
- Use: elegant crystalline snowflake motif; the path geometry is also embedded in `../index.html` defs (`#flake-dendrite`) for the single-file build, with this file kept as the original source.
- Transparency: single filled path on transparent background (verified in SVG source).

## Character illustrations (walker artwork only; animation logic unchanged)

All from the OpenClipart library (CC0 public domain dedication), retrieved 2026-12-14:

- Santa walker reverted to canvas-drawn walking gait (2026-12-14 feedback: sprite pounced); removed illustration was: 'Black Santa', https://openclipart.org/detail/339462/black-santa/
- `characters/penguin.svg` — 'Penguin with scarf', https://openclipart.org/detail/334399/penguin-with-scarf/

Used as canvas sprites at the existing walker sizes; the original canvas-drawn characters remain in the code as fallback artwork if an image fails to load.
- Elf walker artwork reverted to the original canvas-drawn character (2026-12-14 feedback); the OpenClipart elf sprite was removed.
