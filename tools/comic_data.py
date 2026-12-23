"""Shared, read-only view of the published stories. Never export production prompts."""
from collections import defaultdict
import json
from pathlib import Path
import re
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://yuxuan6426.github.io/CountyUkiyoe-Comics/"
REPOSITORY = "https://github.com/yuxuan6426/CountyUkiyoe-Comics"
CREDIT = "县城浮世绘竖屏连环画 · yuxuan6426"
LICENSE = "https://creativecommons.org/licenses/by-nc-nd/4.0/deed.zh-hans"
KINDS = ("direct", "note", "review")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def slugify(value):
    ascii_value = "".join(char for char in unicodedata.normalize("NFKD", value)
                          if not unicodedata.combining(char))
    slug = "".join(char.lower() if char.isalnum() else "-" for char in ascii_value)
    return "-".join(part for part in slug.split("-") if part) or "chapter"


def normalize(value):
    return " ".join(unicodedata.normalize("NFKC", value).lower().split())


def public_references(chapter, index):
    items = []
    for ref in chapter["references"]:
        key = ref["slug"]
        require(re.fullmatch(r"[0-9]{4}-[a-z0-9]+(?:-[a-z0-9]+)*", key)
                and key[:4] == f'{ref["id"]:04d}', "Invalid gallery ID")
        groups = index["profiles"][key]
        require(set(groups) == set(KINDS), f"Review profile {key}")
        sources = {kind: [] for kind in KINDS}
        for number in ref["source_indices"]:
            categories = [kind for kind in KINDS if number in groups[kind]]
            require(type(number) is int and len(categories) == 1, f"Verify {key} / {number}")
            sources[categories[0]].append(number)
        revision = index["gallery_revision"]
        url = f"https://github.com/yuxuan6426/CountyUkiyoe/blob/{revision}/gallery/characters/{key}/dossier.md"
        items.append({"id": key[:4], "name": ref["name"], "slug": key,
                      "url": url, **sources})
    return items


def load_book(root=ROOT):
    raw = (root / "season.json").read_text(encoding="utf-8")
    edition = json.loads(raw)
    index = json.loads((root / "reference-map.json").read_text(encoding="utf-8"))
    require(re.fullmatch(r"[0-9a-f]{40}", index["gallery_revision"]), "Expected a fixed gallery revision")
    # Source line links must still address the actual transcript after editorial changes.
    positions = [(pos, json.loads("{" + line.strip().rstrip(",") + "}")["transcript"])
                 for pos, line in enumerate(raw.splitlines(), 1)
                 if line.strip().startswith('"transcript":')]
    chapters = []
    used = defaultdict(set)
    offset = 0
    for number, entry in enumerate(edition["chapters"], 1):
        title = entry["title"]
        slug = f"{number:02d}-{slugify(title)}"
        key = entry.get("season", 1)
        require(type(key) is int and key >= 1 and title.strip() and 8 <= len(entry["panels"]) <= 12, slug)
        refs = public_references(entry, index)
        for r in refs:
            for kind in KINDS:
                used[r["slug"]].update(r[kind])
        require(set(entry["character_ids"]) <= {int(r["id"]) for r in refs}, f"Missing reference for {slug}")
        scenes = []
        for pos, panel in enumerate(entry["panels"], 1):
            text = panel["transcript"]
            require(text.strip() and panel["image_alt"].strip() and panel["beat"].strip(), slug)
            require(offset < len(positions) and positions[offset][1] == text,
                    "Keep each transcript on its own line in season.json")
            scenes.append({"number": pos, "beat": panel["beat"], "transcript": text,
                           "alt": panel["image_alt"], "line": positions[offset][0]})
            offset += 1
        chapters.append({"number": number, "season": key, "slug": slug, "title": title,
                         "arc": entry["arc"], "cast": entry["cast_names"], "references": refs,
                         "logline": entry["logline"], "note": entry.get("source_note", ""),
                         "panels": scenes})
    require(chapters and len(positions) == offset, "Missing chapter or duplicate transcript")
    covered = {s: {i for kind in KINDS for i in data[kind]} for s, data in index["profiles"].items()}
    require(used == covered, "Refresh reference-map.json for this edition")
    return {"title": edition["title"], "chapters": chapters,
            "gallery_revision": index["gallery_revision"], "credit": CREDIT,
            "project": REPOSITORY, "license": LICENSE}
