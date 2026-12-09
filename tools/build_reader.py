"""Build the static mobile reader from approved editorial JSON and final panels."""

from html import escape
import json
from pathlib import Path
import shutil
import unicodedata


ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
SEASON = ROOT / "season.json"


def slugify(value):
    ascii_value = "".join(char for char in unicodedata.normalize("NFKD", value)
                          if not unicodedata.combining(char))
    slug = "".join(char.lower() if char.isalnum() else "-" for char in ascii_value)
    return "-".join(part for part in slug.split("-") if part) or "chapter"


def page(title, description, main, *, root=False):
    asset_prefix = "" if root else "../../"
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <meta name="theme-color" content="#19212a">
  <meta name="description" content="{escape(description, quote=True)}">
  <title>{escape(title)} · 县城浮世绘</title>
  <link rel="stylesheet" href="{asset_prefix}assets/reader.css">
</head>
<body>
  <header class="masthead"><a href="{asset_prefix}index.html">县城浮世绘 · 竖屏连环画</a></header>
  {main}
</body>
</html>
"""


def chapter_html(chapter, ordinal, total, slug, previous, next_chapter):
    title = chapter["title"]
    cast = "、".join(chapter["cast_names"])
    figures = []
    for position, panel in enumerate(chapter["panels"], 1):
        image = f"panels/{position:02d}.webp"
        figures.append(
            f'<figure class="panel"><img src="{image}" width="1024" height="1536" '
            f'loading="{"eager" if position == 1 else "lazy"}" decoding="async" '
            f'alt="第 {position} 幅连环画，{escape(panel["beat"], quote=True)}。'
            f'{escape(panel["image_alt"], quote=True)}"></figure>'
        )
    transcript = "\n".join(
        f'<li><strong>第 {index} 幅 · {escape(panel["beat"])}</strong><br>{escape(panel["transcript"])}</li>'
        for index, panel in enumerate(chapter["panels"], 1)
    )
    sources = "\n".join(
        f'<li><a href="https://github.com/yuxuan6426/CountyUkiyoe/blob/main/gallery/characters/{escape(ref["slug"], quote=True)}/dossier.md">'
        f'{ref["id"]:04d} · {escape(ref["name"])}</a> · 材料索引 {escape(", ".join(map(str, ref["source_indices"])))}</li>'
        for ref in chapter["references"]
    )
    previous_link = f'<a rel="prev" href="../{previous}/index.html">← 上一话</a>' if previous else "<span></span>"
    next_link = f'<a rel="next" href="../{next_chapter}/index.html">下一话 →</a>' if next_chapter else '<a href="../../index.html">回到目录 ↑</a>'
    main = f"""<main class="chapter">
  <nav class="chapter-nav">{previous_link}<span>{ordinal:02d} / {total:02d}</span>{next_link}</nav>
  <section class="chapter-intro"><p class="eyebrow">{ordinal:02d} · {escape(chapter["arc"])}</p>
    <h1>{escape(title)}</h1><p>{escape(chapter["logline"])}</p><p class="cast">{escape(cast)}</p>
  </section>
  <article class="long-scroll" aria-label="{escape(title, quote=True)}">{''.join(figures)}</article>
  <section class="accessible-text"><details><summary>文字稿与出处</summary>
    <ol>{transcript}</ol><h2>人物材料</h2><ul>{sources}</ul>
  </details></section>
  <nav class="chapter-nav chapter-nav-bottom">{previous_link}{next_link}</nav>
</main>"""
    return page(title, chapter["logline"], main)


def build():
    season = json.loads(SEASON.read_text(encoding="utf-8"))
    chapters = season["chapters"]
    DIST.mkdir(parents=True, exist_ok=True)
    assets = DIST / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT / "assets" / "reader.css", assets / "reader.css")
    summary_cards = []
    slugs = [f"{index:02d}-{slugify(chapter['title'])}" for index, chapter in enumerate(chapters, 1)]
    for index, (chapter, slug) in enumerate(zip(chapters, slugs)):
        output = DIST / "chapters" / slug
        output.mkdir(parents=True, exist_ok=True)
        shutil.copytree(ROOT / "chapters" / slug / "panels", output / "panels", dirs_exist_ok=True)
        (output / "index.html").write_text(
            chapter_html(chapter, index + 1, len(chapters), slug,
                         slugs[index - 1] if index else None,
                         slugs[index + 1] if index + 1 < len(slugs) else None),
            encoding="utf-8",
        )
        summary_cards.append(
            f'<article><p class="eyebrow">{index + 1:02d} · {escape(chapter["arc"])}</p>'
            f'<h2><a href="chapters/{slug}/index.html">{escape(chapter["title"])}</a></h2>'
            f'<p>{escape(chapter["logline"])}</p><small>{len(chapter["panels"])} 幅 · '
            f'{escape("、".join(chapter["cast_names"]))}</small></article>'
        )
    title = season["title"]
    index_main = f"""<main class="index">
  <section class="hero"><p class="eyebrow">原创 · 手机竖屏连环画</p><h1>{escape(title)}</h1>
    <p>{escape(season["synopsis"])}</p><p class="credits">编剧与分镜 · Gemini Carbon　插画 · GPT Image</p></section>
  <section class="chapters" aria-label="章节目录">{''.join(summary_cards)}</section>
</main>"""
    (DIST / "index.html").write_text(page(title, season["synopsis"], index_main, root=True), encoding="utf-8")
    (DIST / "robots.txt").write_text("User-agent: *\nAllow: /\n", encoding="utf-8")
    print(f"Built {len(chapters)} chapters")


if __name__ == "__main__":
    build()
