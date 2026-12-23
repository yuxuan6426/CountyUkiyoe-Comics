"""Build only the published reader, from a reviewed panel inventory and editorial metadata."""
import argparse
from hashlib import sha256
from html import escape
import json
from pathlib import Path
import re
import shutil

from comic_data import CREDIT, LICENSE, REPOSITORY, ROOT, load_book, require, slugify

DIST = ROOT / "dist"
ASSETS = ("reader.css", "reader.js")
INTRO = "顺着步行街去理发，赶末班车，坐上联谊宴的主桌，再逛刚开张的夜市。四季县城故事，可以从任何一话读起。"
SEASONS = {1: "人情账", 2: "街坊小事", 3: "主桌", 4: "试营业"}
CSP = ("default-src 'none'; img-src 'self'; script-src 'self'; style-src 'self'; "
       "connect-src 'self'; object-src 'none'; base-uri 'none'; form-action 'none'")


def page(title, description, main, *, root=False):
    prefix = "" if root else "../../"
    kind = "index" if root else "chapter"
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta http-equiv="Content-Security-Policy" content="{CSP}">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <meta name="theme-color" content="#fffdf7">
  <meta name="description" content="{escape(description)}">
  <meta name="referrer" content="no-referrer">
  <title>{escape(title)} · 县城浮世绘</title>
  <link rel="stylesheet" href="{prefix}assets/reader.css">
  <script defer src="{prefix}assets/reader.js"></script>
</head>
<body class="{kind}-page" id="top">
  <a class="skip" href="#main">跳到正文</a>
  <header class="masthead"><div class="measure">
    <a class="brand" href="{prefix}index.html">县城浮世绘 <span>竖屏连环画</span></a>
    <a href="{prefix}index.html#directory">选一话</a>
  </div></header>
  <main class="{kind}" id="main"><div class="measure">{main}</div></main>
  <footer class="measure">
    <p>{CREDIT} · <a href="{REPOSITORY}">项目地址</a> · <a href="{LICENSE}">CC BY-NC-ND 4.0</a></p>
    <p>编剧与分镜 · Gemini Carbon　插画 · GPT Image</p>
    <p>作品为虚构故事。分享原作请保留署名、项目地址与许可。<a href="{prefix}ASSET-LICENSE.md">内容许可</a></p>
    <a href="#top">回到页首 ↑</a>
  </footer>
</body>
</html>
"""


def sources_html(chapter):
    links = []
    for ref in chapter["references"]:
        labels = []
        for key, label in (("direct", "作品索引"), ("note", "背景说明"), ("review", "原编目待核")):
            if ref[key]:
                numbers = "、".join(str(number) for number in ref[key])
                labels.append(f'<span class="source-{key}">{label} {numbers}</span>')
        links.append(f'<li><a href="{ref["url"]}">{ref["id"]} · {escape(ref["name"])}</a>'
                     + "　" + " · ".join(labels) + "</li>")
    if not links:
        return "<p>本话为原创虚构故事，没有引用人物图鉴。</p>"
    note = f'<p>{escape(chapter["note"])}</p>' if chapter["note"] else ""
    return (note + "<p>图鉴材料是创作参考，人物关系与故事情节为虚构。作品索引与档案背景分列，"
            "待核条目只保留原编目，不作为已证实的出处。</p><ul>" + "".join(links) + "</ul>")


def chapter_html(chapter, total, previous, following):
    title = escape(chapter["title"])
    ordinal = chapter["number"]
    figures, transcript = [], []
    for panel in chapter["panels"]:
        number = panel["number"]
        key = f"{number:02d}"
        loading = "eager" if number == 1 else "lazy"
        figures.append(
            f'<figure class="panel" id="panel-{key}" tabindex="-1">'
            f'<img src="panels/{key}.webp" width="1024" height="1536" '
            f'loading="{loading}" decoding="async" alt="第 {number} 幅 · {escape(panel["alt"])}">'
            f'<figcaption><a href="#panel-{key}">第 {number} 幅</a>'
            f'<a href="#text-{key}">看文字稿</a>'
            f'<button type="button" hidden data-cite="{key}">复制出处</button></figcaption></figure>')
        transcript.append(
            f'<li id="text-{key}" tabindex="-1"><a href="#panel-{key}">第 {number} 幅 · 回到画面 ↑</a>'
            f'<strong>{escape(panel["beat"])}</strong>'
            f'<span class="transcript-lines">{escape(panel["transcript"])}</span></li>')
    prev = (f'<a class="previous" rel="prev" href="../{previous}/index.html">← 上一话</a>'
            if previous else '<a class="previous" href="../../index.html#directory">章节目录</a>')
    nxt = (f'<a class="next" rel="next" href="../{following}/index.html">下一话 →</a>'
           if following else '<a class="next" href="../../index.html#directory">章节目录</a>')
    cast = escape("、".join(chapter["cast"]))
    main = f"""<nav class="chapter-nav chapter-nav-top" aria-label="章首导航">
      {prev}<span class="chapter-count">第 {ordinal} 话 / 共 {total} 话</span>{nxt}
    </nav>
    <section class="chapter-intro">
      <p class="chapter-arc">第 {chapter['season']} 季 · {escape(chapter["arc"])}</p>
      <h1 data-number="{ordinal}">{title}</h1>
      <p class="cast">出场人物 · {cast}</p>
      <details><summary>查看本话梗概（含剧情）</summary><p>{escape(chapter["logline"])}</p></details>
      <nav class="reading-links" aria-label="阅读选择">
        <a href="#panel-01">从头读 · {len(figures)} 幅</a><a href="#text-01">只读文字</a>
        <a href="#references">人物材料</a>
      </nav>
    </section>
    <article class="long-scroll" aria-label="{title}">{''.join(figures)}</article>
    <nav class="chapter-nav chapter-nav-bottom" aria-label="章末导航">{prev}{nxt}</nav>
    <section class="accessible-text">
      <details id="transcript"><summary>文字稿与出处</summary>
        <ol>{''.join(transcript)}</ol>
        <h2 id="references" tabindex="-1">人物材料</h2>{sources_html(chapter)}
      </details>
    </section>
    <p id="copy-result" hidden role="status"></p>
    <dialog id="manual"><label>复制以下出处<textarea readonly rows="8"></textarea></label>
      <button type="button">关闭</button></dialog>"""
    return page(chapter["title"], chapter["logline"], main)


def directory(book):
    chapters = book["chapters"]
    by_season = {}
    for c in chapters:
        season = c["season"]
        slug = c["slug"]
        by_season.setdefault(season, []).append(f"""
        <article class="chapter-card">
          <div class="chapter-head">
            <span class="folio">{c['number']:02d}</span>
            <h3><a href="chapters/{slug}/index.html">{escape(c['title'])}</a></h3>
          </div>
          <p class="chapter-meta">{len(c["panels"])} 幅 · {escape("、".join(c["cast"]))}</p>
          <details><summary>本话梗概</summary><p>{escape(c["logline"])}</p></details>
        </article>""")
    sections, navigation = [], []
    for number, cards in sorted(by_season.items()):
        title = f'第 {number} 季 · {SEASONS.get(number, "新篇")}'
        anchor = f"season-{number}-title"
        navigation.append(f'<a href="#{anchor}">{title}</a>')
        sections.append(
            f'<section class="season-group" aria-labelledby="{anchor}"><h2 id="{anchor}">{title}</h2>'
            f'<div class="chapters">{"".join(cards)}</div></section>')
    featured = chapters[14]
    intro = f'chapters/{featured["slug"]}/'
    panels = sum(len(c["panels"]) for c in chapters)
    main = f"""<section class="hero">
      <div class="hero-copy">
        <p class="folio">{len(by_season)} 季　{len(chapters)} 话　{panels} 幅</p>
        <h1>县城日常</h1>
        <p>{INTRO}</p>
        <div class="reading-links">
          <a class="start" href="{intro}index.html">读《第一碗没散的馄饨》 →</a>
          <a id="walkthrough" href="{REPOSITORY}#readme">找台词与出处 ↗</a>
        </div>
        <a href="#directory">浏览全部章节 ↓</a>
      </div>
      <figure class="front"><a href="{intro}index.html#panel-01">
        <img src="{intro}panels/01.webp" width="1024" height="1536"
             alt="{escape(featured['panels'][0]['alt'])}"></a>
        <figcaption>早市开张 · 第 15 话，第 1 幅</figcaption>
      </figure>
    </section>
    <section id="directory" class="chapter-directory" aria-labelledby="directory-title">
      <h2 id="directory-title">章节目录</h2>
      <nav aria-label="按季浏览" class="browse">{"".join(navigation)}</nav>
      <section id="search" hidden>
        <label for="query">找人物、台词或场景</label>
        <div class="search-row"><input id="query" type="search" maxlength="80"
          placeholder="试试 夹不起来、姜片、A01" autocomplete="off"><button id="clear" type="button">清空</button></div>
        <p id="hits" role="status"></p><ol id="matches"></ol><button hidden id="more" type="button">再看 20 条</button>
      </section>
      {''.join(sections)}
    </section>"""
    return page(book["title"], INTRO, main, root=True)


def empty_directory(folder):
    folder = folder.absolute()
    require(folder.resolve() == folder and not folder.is_junction() and not folder.is_symlink(),
            "Expected an ordinary directory")
    if folder.is_relative_to(ROOT):
        require(folder.relative_to(ROOT).parts[:1] in (("dist",), ("artifacts",)),
                "Use dist/ or artifacts/ inside the checkout")
    require(not folder.exists() or (folder.is_dir() and not any(folder.iterdir())),
            "Use a new empty directory. Never merge into an older release")
    return folder


def panel_paths(chapters):
    return [f"chapters/{c['slug']}/panels/{panel['number']:02d}.webp"
            for c in chapters for panel in c["panels"]]


def inventory(book, root=ROOT):
    expected = set(panel_paths(book["chapters"]))
    pins = json.loads((root / "published-panels.json").read_bytes())
    require(set(pins) == expected, "Review the ordered panel inventory")
    for key in expected:
        item = root / key
        require(item.resolve() == item and not item.is_symlink() and item.is_file()
                and re.fullmatch("[a-f0-9]{64}", pins[key]), f"Check published panel {key}")
    return pins


def render(book):
    chapters = book["chapters"]
    output = {"index.html": directory(book), ".nojekyll": "", "robots.txt": "User-agent: *\nAllow: /\n"}
    output["reader-index.json"] = json.dumps(book, ensure_ascii=False, separators=(",", ":")) + "\n"
    for i, chapter in enumerate(chapters):
        output[f"chapters/{chapter['slug']}/index.html"] = chapter_html(
            chapter, len(chapters), chapters[i-1]["slug"] if i else None,
            chapters[i+1]["slug"] if i+1 < len(chapters) else None)
    return output


def files_to_copy():
    return ["LICENSE", "ASSET-LICENSE.md", *["assets/" + file for file in ASSETS]]


def build(output=DIST):
    folder = empty_directory(output)
    book = load_book()
    require(len(book["chapters"]) >= 15 and book["chapters"][14]["title"].endswith("第一碗没散的馄饨"),
            "Review the featured reading")
    pins = inventory(book)
    generated = render(book)
    copy = files_to_copy()
    folder.mkdir(parents=True, exist_ok=True)
    for name, content in generated.items():
        target = folder / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8", newline="\n")
    for name in copy:
        (folder / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / name, folder / name)
    for name, digest in pins.items():
        raw = (ROOT / name).read_bytes()
        require(sha256(raw).hexdigest() == digest, f"Check panel bytes of {name}")
        (folder / name).parent.mkdir(parents=True, exist_ok=True)
        (folder / name).write_bytes(raw)
    print(f"Built {len(book['chapters'])} chapters and {len(pins)} approved panels")


if __name__ == "__main__":
    options = argparse.ArgumentParser(description=__doc__)
    options.add_argument("--output", type=Path, default=DIST)
    build(options.parse_args().output)
