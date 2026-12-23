"""Attach the independent, reviewed gh-pages guide to a fresh reader build."""
import argparse
from pathlib import Path

from build_reader import ROOT, files_to_copy, inventory, render
from comic_data import load_book, require
from verify_release import GUIDE, META, LINK, PUBLIC_LINK, exact, files, verify


def assemble(stage):
    book = load_book()
    generated = render(book)
    app = set(generated) | set(inventory(book)) | set(files_to_copy())
    require(stage.resolve() != ROOT, "Use a separate public directory")
    exact(files(stage), app | GUIDE | META)
    front = stage / "index.html"
    html = front.read_text(encoding="utf-8")
    require(html == generated["index.html"] and html.count(LINK) == 1,
            "Start with an unmodified build of the reader")
    course = stage / "guide/course.js"
    metadata = course.read_text(encoding="utf-8").split("\n// Reader edition\n", 1)[0].rstrip()
    require(metadata.startswith("window.COURSE"), "Review guide metadata")
    payload = generated["reader-index.json"].strip()
    course.write_text(metadata + "\n// Reader edition\nwindow.PRODUCT_DATA = " + payload + ";\n",
                      encoding="utf-8", newline="\n")
    front.write_text(html.replace(LINK, PUBLIC_LINK), encoding="utf-8", newline="\n")
    verify(stage, pages=True, decode=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", type=Path)
    assemble(parser.parse_args().stage)
