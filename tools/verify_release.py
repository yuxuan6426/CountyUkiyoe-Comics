"""Check the complete static release. Run identically with or without Python assertions."""
import argparse
from hashlib import sha256
from pathlib import Path

from build_reader import DIST, ROOT, files_to_copy, inventory, render
from comic_data import load_book, require

GUIDE = {"guide/" + part for part in ("index.html", "app.js", "entries.js", "course.js", "styles.css")}
META = {"agent.json", "llms.txt", "llms-full.txt"}
LINK = 'id="walkthrough" href="https://github.com/yuxuan6426/CountyUkiyoe-Comics#readme"'
PUBLIC_LINK = 'id="walkthrough" href="./guide/"'


def files(folder):
    require(folder.resolve(strict=True) == folder.absolute() and folder.is_dir(), "Check release path")
    result = set()
    for f in folder.rglob("*"):
        require(f.resolve() == f.absolute() and not f.is_symlink() and not f.is_junction(),
                "Do not include links in the public directory")
        if f.is_dir():
            continue
        require(f.is_file() and f.stat().st_nlink == 1, f"Check publishable file {f.name}")
        result.add(f.relative_to(folder).as_posix())
    return result


def exact(actual, expected):
    require(actual == expected,
            f"Check release inventory, missing {sorted(expected-actual)[:4]}, extra {sorted(actual-expected)[:4]}")


def verify(folder, pages=False, decode=True):
    if decode:
        from PIL import Image
    book = load_book()
    source = render(book)
    pins = inventory(book)
    copy = set(files_to_copy())
    if pages:
        copy |= META
        require(source["index.html"].count(LINK) == 1, "Review the reading guide link")
        source["index.html"] = source["index.html"].replace(LINK, PUBLIC_LINK)
    expected = set(source) | set(pins) | copy | (GUIDE if pages else set())
    exact(files(folder), expected)
    for name, text in source.items():
        require((folder / name).read_bytes() == text.encode("utf-8"),
                f"Generated content changed in {name}")
    for name in copy:
        require((folder / name).read_bytes() == (ROOT / name).read_bytes(),
                f"Review the source copy of {name}")
    if pages:
        require(all((folder / name).stat().st_size for name in GUIDE), "Empty product guide file")
        course = (folder / "guide/course.js").read_text(encoding="utf-8")
        require(course.endswith("window.PRODUCT_DATA = " + source["reader-index.json"].strip() + ";\n"),
                "Check the guide against the same 304 panels")
    for path, digest in pins.items():
        file = folder / path
        require(sha256(file.read_bytes()).hexdigest() == digest, f"Image changed in {path}")
        if decode:
            with Image.open(file, formats=["WEBP"]) as image:
                require(image.size == (1024, 1536) and getattr(image, "n_frames", 1) == 1,
                        f"Review dimensions in {path}")
                image.load()
    print(f"Verified {len(book['chapters'])} chapters, {len(pins)} images and {len(expected)} files")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DIST)
    parser.add_argument("--pages", action="store_true")
    args = parser.parse_args()
    verify(args.output, args.pages)
