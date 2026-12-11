# John Eludini Portfolio

Live site: https://johnnycash32.github.io/john-eludini-portfolio/

## Adding 3D design images (no HTML editing needed)

The 3D Design gallery is generated automatically from the image files in
`assets/projects/3d-design/`.

1. Copy your image (`.jpg`, `.jpeg`, `.png` or `.webp`) into
   `assets/projects/3d-design/`
   - Keep files reasonably sized (aim for under ~500 KB; resize large
     exports to about 1600px wide first so the page stays fast).
   - To control the order in the gallery, prefix filenames with numbers,
     e.g. `01-living-room.jpg`, `02-kitchen-view.jpg`.
     (`club-interior.jpg` and `clubhouse-1.jpg` are always shown first.)
2. Optional, to preview locally: run
   `python scripts/generate_3d_gallery.py`
   This rewrites `assets/projects/3d-design/gallery.json`.
3. Commit and push (or upload the file through the GitHub web UI into
   `assets/projects/3d-design/`).

That is it: every deployment re-runs the generator script, so the live
gallery always shows exactly the images in that folder. To remove an
image from the gallery, delete its file from the folder and push.

## Local preview

```bash
python -m http.server 5501 --bind 127.0.0.1
# open http://127.0.0.1:5501/
```
