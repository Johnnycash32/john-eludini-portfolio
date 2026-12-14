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

## Santa walk animation (DOM-synced to existing walker)

- `characters/santa-walk.webp` — 'Free Walking Santa Animation' by Ahmed Butt via LottieFiles: https://lottiefiles.com/free-animation/walking-santa-cybr52S3lk (source GIF: https://assets-v2.lottiefiles.com/a/1dcd90c2-1184-11ee-9f31-739121740b14/jc2vqdmTHc.gif)
- Licence: Lottie Simple License (FL 9.13.21) https://lottiefiles.com/page/license — use/modify/distribute incl. commercial; attribution encouraged (credited in site footer).
- Processing: white background keyed out, ground-shadow band cropped, resized to 200px height, converted to animated WebP (46 frames).

## Reindeer walk animation (DOM-synced to existing walker)

- `characters/reindeer-walk.webp` — 'Free Reindeer Animation' (walking reindeer) by Bashir Ahmad via LottieFiles: https://lottiefiles.com/free-animation/reindeer-CA4uZlLjCK (source GIF: https://assets-v2.lottiefiles.com/a/3afcb780-95b5-11ee-8e5a-67b9860091ba/eDIdhzBN6d.gif)
- Licence: Lottie Simple License (FL 9.13.21) https://lottiefiles.com/page/license — use/modify/distribute incl. commercial; attribution encouraged (credited in site footer).
- Processing: ground-shadow band cropped, resized to 180px height, converted to animated WebP (20 frames). Background was already transparent in the source.
