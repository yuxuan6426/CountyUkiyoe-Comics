"""Verify season structure and that each published panel file is readable."""

import json
from pathlib import Path
from PIL import Image
from build_reader import slugify


ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
season = json.loads((ROOT / "season.json").read_text(encoding="utf-8"))
chapters = season["chapters"]
assert chapters, "No chapters"
for index, chapter in enumerate(chapters, 1):
    assert 8 <= len(chapter["panels"]) <= 12, chapter["title"]
    slug = f"{index:02d}-{slugify(chapter['title'])}"
    page_path = DIST / "chapters" / slug / "index.html"
    assert page_path.is_file(), page_path
    html = page_path.read_text(encoding="utf-8")
    assert html.count("<figure class=\"panel\">") == len(chapter["panels"])
    for panel_index in range(1, len(chapter["panels"]) + 1):
        image = DIST / "chapters" / slug / "panels" / f"{panel_index:02d}.webp"
        with Image.open(image) as opened:
            opened.load()
            assert opened.width >= 700 and opened.height >= 900, image
index_html = (DIST / "index.html").read_text(encoding="utf-8")
assert all(chapter["title"] in index_html for chapter in chapters)
print(f"Verified {len(chapters)} chapters and {sum(len(c['panels']) for c in chapters)} images")
