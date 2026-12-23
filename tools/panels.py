"""Look up a single comic panel, its transcript or its sources without network access."""
import argparse
import json
import re
import sys
from urllib.parse import quote

from comic_data import CREDIT, LICENSE, REPOSITORY, SITE, load_book, normalize


def locate(chapters, number, panel=None):
    if not 1 <= number <= len(chapters):
        raise ValueError("Unknown chapter number")
    chapter = chapters[number - 1]
    if panel is not None and not 1 <= panel <= len(chapter["panels"]):
        raise ValueError("Unknown panel number")
    return chapter


def summary(chapter):
    return {"chapter": chapter["number"], "season": chapter["season"],
            "title": chapter["title"], "cast": chapter["cast"],
            "panels": len(chapter["panels"]),
            "url": SITE + "chapters/" + quote(chapter["slug"]) + "/"}


def pointer(chapter, panel):
    index = panel["number"]
    address = summary(chapter)["url"]
    return {"chapter": chapter["number"], "panel": index,
            "picture": f"{address}#panel-{index:02d}", "text": f"{address}#text-{index:02d}",
            "source": f"season.json#L{panel['line']}"}


def search(chapters, term):
    query = normalize(term)
    if not 1 <= len(query) <= 80:
        raise ValueError("Use a term of 1 to 80 characters")
    matches = []
    for chapter in chapters:
        heads = [chapter["title"], chapter["arc"], *chapter["cast"]]
        if any(query in normalize(x) for x in heads):
            matches.append(summary(chapter))
        for panel in chapter["panels"]:
            if any(query in normalize(panel[k]) for k in ("transcript", "beat", "alt")):
                matches.append(pointer(chapter, panel))
    return {"matches": matches, "count": len(matches)}


def lookup(args):
    book = load_book()
    chapters = book["chapters"]
    if args.action == "list":
        return {"chapters": [summary(c) for c in chapters]}
    if args.action == "find":
        return search(chapters, args.term)
    if args.action == "role":
        if not re.fullmatch(r"[0-9]{4}", args.id):
            raise ValueError("Use a four-digit gallery ID")
        # A reference never implies that a character of that name is in the cast.
        return {"gallery_id": args.id,
                "referenced_by": [summary(c) for c in chapters if any(
                    item["id"] == args.id for item in c["references"])]}
    chapter = locate(chapters, args.chapter, getattr(args, "panel", None))
    if args.action == "sources":
        return {**summary(chapter), "gallery_revision": book["gallery_revision"],
                "references": chapter["references"], "note": chapter["note"]}
    panel = chapter["panels"][args.panel - 1]
    result = {**pointer(chapter, panel), "title": chapter["title"],
              "credit": CREDIT, "project": REPOSITORY, "license": LICENSE}
    if args.action == "show":
        result.update(transcript=panel["transcript"], beat=panel["beat"], alt=panel["alt"],
                      file=f"chapters/{chapter['slug']}/panels/{args.panel:02d}.webp")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    actions.add_parser("list", help="List chapters without the ending")
    actions.add_parser("find", help="Locate a line, cast member or scene").add_argument("term")
    actions.add_parser("sources", help="Separate cast and reference material").add_argument("chapter", type=int)
    actions.add_parser("role", help="Find chapters that cite a four-digit ID").add_argument("id")
    for action in ("show", "cite"):
        command = actions.add_parser(action)
        command.add_argument("chapter", type=int)
        command.add_argument("panel", type=int)
    args = parser.parse_args()
    try:
        result = lookup(args)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.error(str(exc))
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
