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
    page_class = "index-page" if root else "chapter-page"
    main_class = "index" if root else "chapter"
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <meta name="theme-color" content="#ffffff">
  <meta name="description" content="{escape(description, quote=True)}">
  <title>{escape(title)} · 县城浮世绘</title>
  <link rel="stylesheet" href="{asset_prefix}assets/reader.css">
</head>
<body class="{page_class}">
  <header class="masthead">
    <div class="measure"><a href="{asset_prefix}index.html">县城浮世绘 · 竖屏连环画</a></div>
  </header>
  <main class="{main_class}">
    <div class="measure">
      {main}
    </div>
  </main>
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
        f'<li><strong>第 {index} 幅 · {escape(panel["beat"])}</strong>'
        f'<span class="transcript-lines">{escape(panel["transcript"])}</span></li>'
        for index, panel in enumerate(chapter["panels"], 1)
    )
    sources = "\n".join(
        f'<li><a href="https://github.com/yuxuan6426/CountyUkiyoe/blob/main/gallery/characters/{escape(ref["slug"], quote=True)}/dossier.md">'
        f'{ref["id"]:04d} · {escape(ref["name"])}</a> · 材料索引 {escape(", ".join(map(str, ref["source_indices"])))}</li>'
        for ref in chapter["references"]
    )
    previous_link = (
        f'<a class="previous" rel="prev" href="../{previous}/index.html">上一话</a>'
        if previous else '<a class="previous" href="../../index.html">章节目录</a>'
    )
    next_link = (
        f'<a class="next" rel="next" href="../{next_chapter}/index.html">下一话</a>'
        if next_chapter else '<a class="next" href="../../index.html">章节目录</a>'
    )
    source_list = (
        f'<h2>人物材料</h2><ul>{sources}</ul>'
        if sources else
        '<h2>人物材料</h2><p>本话人物与故事为原创虚构设定。</p>'
    )
    source_note = chapter.get("source_note")
    if source_note:
        source_list = f"<p>{escape(source_note)}</p>" + source_list
    if sources and chapter.get("season") == 4:
        source_list += "<p>本话为虚构连环画，人物塑造参考公开图鉴。</p>"
    main = f"""<nav class="chapter-nav chapter-nav-top" aria-label="章首导航">
    {previous_link}<span class="chapter-count">第 {ordinal} 话 / 共 {total} 话</span>{next_link}
  </nav>
  <section class="chapter-intro"><p class="chapter-arc">{escape(chapter["arc"])}</p>
    <h1>{escape(title)}</h1><p>{escape(chapter["logline"])}</p><p class="cast">{escape(cast)}</p>
  </section>
  <article class="long-scroll" aria-label="{escape(title, quote=True)}">{''.join(figures)}</article>
  <section class="accessible-text"><details><summary>文字稿与出处</summary>
    <ol>{transcript}</ol>{source_list}
  </details></section>
  <nav class="chapter-nav chapter-nav-bottom" aria-label="章末导航">{previous_link}{next_link}</nav>"""
    return page(title, chapter["logline"], main)


def build():
    season = json.loads(SEASON.read_text(encoding="utf-8"))
    chapters = season["chapters"]
    DIST.mkdir(parents=True, exist_ok=True)
    assets = DIST / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT / "assets" / "reader.css", assets / "reader.css")
    season_cards = {}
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
        season_number = chapter.get("season", 1)
        season_cards.setdefault(season_number, []).append(
            f'<article class="chapter-card"><p class="chapter-arc">{escape(chapter["arc"])}</p>'
            f'<h3><a href="chapters/{slug}/index.html">{escape(chapter["title"])}</a></h3>'
            f'<p>{escape(chapter["logline"])}</p><p class="chapter-meta">{len(chapter["panels"])} 幅 · '
            f'{escape("、".join(chapter["cast_names"]))}</p></article>'
        )
    title = season["title"]
    season_sections = "".join(
        f'<section class="season-group" aria-labelledby="season-{number}-title">'
        f'<h2 id="season-{number}-title">第{number}季</h2>'
        f'<div class="chapters">{"".join(cards)}</div></section>'
        for number, cards in sorted(season_cards.items())
    )
    index_main = f"""<section class="hero"><h1>{escape(title)}</h1>
    <p>{escape(season["synopsis"])}</p><p class="credits">编剧与分镜 · Gemini Carbon　插画 · GPT Image</p></section>
  <section class="chapter-directory" aria-labelledby="directory-title">
    <h2 id="directory-title">章节目录</h2>
    {season_sections}
  </section>"""
    (DIST / "index.html").write_text(page(title, season["synopsis"], index_main, root=True), encoding="utf-8")
    (DIST / "robots.txt").write_text("User-agent: *\nAllow: /\n", encoding="utf-8")
    print(f"Built {len(chapters)} chapters")


if __name__ == "__main__":
    build()
