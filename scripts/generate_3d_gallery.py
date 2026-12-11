#!/usr/bin/env python3
"""Generate the 3D design gallery manifest from the images in the 3D folder.

How to add images to the portfolio gallery (no HTML editing needed):
  1. Copy your image (.jpg/.jpeg/.png/.webp) into
     assets/projects/3d-design/
  2. (Optional, for local preview) run this script:
         python scripts/generate_3d_gallery.py
  3. Commit and push. GitHub Pages deployment re-runs this script, so the
     live gallery always reflects whatever image files are in the folder.

Ordering: files listed in FEATURED_FIRST come first, then everything else
in alphabetical order. To control order, prefix filenames with numbers
(e.g. 01-my-render.jpg, 02-other-view.jpg).

Only the Python standard library is used, so it runs anywhere
(locally and in CI) with no installs.
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GALLERY_DIR = os.path.join(ROOT, "assets", "projects", "3d-design")
MANIFEST = os.path.join(GALLERY_DIR, "gallery.json")

FEATURED_FIRST = ["club-interior.jpg", "clubhouse-1.jpg"]
EXTENSIONS = (".jpg", ".jpeg", ".png", ".webp")


def humanize(filename):
    base = os.path.splitext(filename)[0]
    base = re.sub(r"[-_]+", " ", base).strip()
    base = re.sub(r"\s+", " ", base)
    if not base:
        return "3D interior design visualisation"
    return base[0].upper() + base[1:] + ": 3D interior design visualisation"


def main():
    files = []
    if os.path.isdir(GALLERY_DIR):
        for name in os.listdir(GALLERY_DIR):
            path = os.path.join(GALLERY_DIR, name)
            if os.path.isfile(path) and name.lower().endswith(EXTENSIONS):
                files.append(name)
    files.sort(key=str.lower)
    ordered = [f for f in FEATURED_FIRST if f in files]
    ordered += [f for f in files if f not in FEATURED_FIRST]

    items = [
        {
            "src": "assets/projects/3d-design/" + name,
            "alt": humanize(name),
        }
        for name in ordered
    ]
    with open(MANIFEST, "w", encoding="utf-8") as fh:
        json.dump(items, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    print(f"gallery.json: {len(items)} images")
    for it in items:
        print(" -", it["src"])


if __name__ == "__main__":
    main()
