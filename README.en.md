[简体中文](README.md) · [Product tour](https://yuxuan6426.github.io/CountyUkiyoe-Comics/guide/?lang=en) · [Source lookup](docs/agent.en.md) · [Agent](AGENTS.md)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/reuse/cover-en-dark.svg">
  <img src="docs/reuse/cover-en-light.svg" width="100%" alt="Find a panel by a line · 15 / 04   #text-04">
</picture>

# County Life · Vertical comics

On his first shift at the breakfast stall, Chen He’s wontons fall apart. What will the regular say? Start with one line and read on.

[Read in Chinese](https://yuxuan6426.github.io/CountyUkiyoe-Comics/) · [Explore in English](https://yuxuan6426.github.io/CountyUkiyoe-Comics/guide/?lang=en) · [Trace the A01 stand](https://yuxuan6426.github.io/CountyUkiyoe-Comics/guide/?lang=en&q=A01#lines)

## Pick a story

Four seasons, 28 chapters, 304 original panels. Start at a barbershop in season one, catch the last bus in season two, attend a banquet in season three or follow the night-market opening and the four side stories in season four. Plot summaries stay folded. The art and its transcripts are in Chinese. The English guide explains how to navigate and cite them.

## Retrieve one panel without spoiling the rest

From a checkout with Python 3.13 or later, locate a line first. Then request either the single panel’s transcript or its citation. These commands use the standard library and stay offline.

```sh
python tools/panels.py find 夹不起来
python tools/panels.py show 15 4
python tools/panels.py cite 15 4
python tools/panels.py sources 3
```

When sharing the work unchanged for noncommercial use, keep “县城浮世绘竖屏连环画 · yuxuan6426”, the [project URL](https://github.com/yuxuan6426/CountyUkiyoe-Comics) and the [CC BY-NC-ND 4.0 link](https://creativecommons.org/licenses/by-nc-nd/4.0/). See the [artwork terms](ASSET-LICENSE.md), [code license](LICENSE) and [reader manual](docs/reader.md).

## Ask an agent

> Use a checkout of https://github.com/yuxuan6426/CountyUkiyoe-Comics. Read AGENTS.md, preserve local changes and run `python tools/reuse.py show wonton` at the root. Search for 夹不起来. Return the chapter, panel and both links. Avoid revealing the ending. Cite the command and source lines. Identify anything unverified. Keep the chapter, panel, original link and credit. Fetch only the requested transcript. Preserve the art and story. A reference does not establish an appearance.

Local lookup requires Python 3.13+ and works offline.

```sh
python tools/reuse.py list
python tools/reuse.py show wonton
python tools/panels.py find 夹不起来
```

Chapter 15, panel 4 is the sole match. The anchors are #panel-04 and #text-04. [Inspect source](https://github.com/yuxuan6426/CountyUkiyoe-Comics/blob/main/season.json#L2029)

[agent.json](agent.json) · [llms.txt](llms.txt) · [llms-full.txt](llms-full.txt) · [Tasks and checks](docs/agent.en.md)

## Where to start

### Where is the line about the wontons?

Find a panel and its transcript from one line. [`season.json`](https://github.com/yuxuan6426/CountyUkiyoe-Comics/blob/main/season.json#L2029)

### Follow stand A01 through the night market

Check dialogue and descriptions by chapter. [`season.json`](https://github.com/yuxuan6426/CountyUkiyoe-Comics/blob/main/season.json#L2954)

### Who mentions the final banquet bill?

Distinguish speech and visual notes. [`season.json`](https://github.com/yuxuan6426/CountyUkiyoe-Comics/blob/main/season.json#L2239)

### Credit the last-bus panel

Prepare the links, number and credit. [`season.json`](https://github.com/yuxuan6426/CountyUkiyoe-Comics/blob/main/season.json#L1784)

### Which profile lists work 47?

Compare the editorial references with the pinned gallery. [`reference-map.json`](https://github.com/yuxuan6426/CountyUkiyoe-Comics/blob/main/reference-map.json#L24)

### Do all sources appear in the cast?

Compare chapter 20’s cast with its sixth reference. [`tools/comic_data.py`](https://github.com/yuxuan6426/CountyUkiyoe-Comics/blob/main/tools/comic_data.py#L32)

### How many chapters are in each season?

Group the chapter list by season. [`tools/panels.py`](https://github.com/yuxuan6426/CountyUkiyoe-Comics/blob/main/tools/panels.py#L20)

Seasons 1, 3 and 4 draw on the gallery. Season 2 is original fiction. Scripts and storyboards by Gemini Carbon. Illustrations by GPT Image.

The cast and the gallery references are listed separately. Chapter 3’s link between card 0006 and work 47 is unconfirmed. Relationships and events are fictional.

县城浮世绘竖屏连环画 · yuxuan6426. Original work under CC BY-NC-ND 4.0. Code under AGPL-3.0-only. Third-party rights remain with their owners.
