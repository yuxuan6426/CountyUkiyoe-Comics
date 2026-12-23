# CountyUkiyoe-Comics · Lookup and reuse

[简体中文](agent.md) · [README](../README.en.md) · [Pages](https://yuxuan6426.github.io/CountyUkiyoe-Comics/guide/?lang=en) · [JSON](../agent.json)

Seasons 1, 3 and 4 draw on the gallery. Season 2 is original fiction. Scripts and storyboards by Gemini Carbon. Illustrations by GPT Image.

Run these from the repository root. Lookup reads task metadata and the selected file. It does not run the example commands. Python 3.13+

```sh
python tools/reuse.py list
python tools/reuse.py search wonton
python tools/reuse.py show wonton
```

Read one JSON object on success (exit 0). Empty search results are valid. Invalid input or unknown IDs return 2. Missing or stale sources return 1. Errors go to stderr. Cite `source.path` and `source.line` from your checkout.

## wonton · Where is the line about the wontons?

Search for 夹不起来. Return the chapter, panel and both links. Avoid revealing the ending.

```sh
python tools/reuse.py show wonton
```

Find a panel and its transcript from one line. [`season.json`](https://github.com/yuxuan6426/CountyUkiyoe-Comics/blob/main/season.json#L2029)

Chapter 15, panel 4 is the sole match. The anchors are #panel-04 and #text-04.

Verify at the root

```sh
python tools/panels.py find 夹不起来
```


## stall · Follow stand A01 through the night market

Search for A01 and count matching panels per chapter. Compare one transcript with its description.

```sh
python tools/reuse.py show stall
```

Check dialogue and descriptions by chapter. [`season.json`](https://github.com/yuxuan6426/CountyUkiyoe-Comics/blob/main/season.json#L2954)

Chapters 21–24 match 3, 3, 1 and 6 panels. Scene descriptions are indexed too.

Verify at the root

```sh
python tools/panels.py find A01
```


## balance · Who mentions the final banquet bill?

Identify the speaker, speech and visual description of chapter 17, panel 4.

```sh
python tools/reuse.py show balance
```

Distinguish speech and visual notes. [`season.json`](https://github.com/yuxuan6426/CountyUkiyoe-Comics/blob/main/season.json#L2239)

Wang Erya speaks. The change on the board is visual context.

Verify at the root

```sh
python tools/panels.py show 17 4
```


## ginger · Credit the last-bus panel

Prepare a citation for chapter 13, panel 1. Include the project, author credit and license URL.

```sh
python tools/reuse.py show ginger
```

Prepare the links, number and credit. [`season.json`](https://github.com/yuxuan6426/CountyUkiyoe-Comics/blob/main/season.json#L1784)

The citation links to #panel-01 of the jar story and includes credit and CC BY-NC-ND 4.0.

Verify at the root

```sh
python tools/panels.py cite 13 1
```


## work-47 · Which profile lists work 47?

Check cards 0006 and 0098 for chapter 3. Distinguish direct works, background notes and the unresolved reference to 47.

```sh
python tools/reuse.py show work-47
```

Compare the editorial references with the pinned gallery. [`reference-map.json`](https://github.com/yuxuan6426/CountyUkiyoe-Comics/blob/main/reference-map.json#L24)

Both list 205. Work 47 is direct for 0098. Its connection to 0006 is unconfirmed.

Verify at the root

```sh
python tools/panels.py sources 3
```


## cast · Do all sources appear in the cast?

List the cast and source IDs of chapter 20 separately. Compare direct and contextual references for 0119.

```sh
python tools/reuse.py show cast
```

Compare chapter 20’s cast with its sixth reference. [`tools/comic_data.py`](https://github.com/yuxuan6426/CountyUkiyoe-Comics/blob/main/tools/comic_data.py#L32)

0119 is a source. Works 16 and 18 are direct, 70 is background. The cast has a separate list.

Verify at the root

```sh
python tools/panels.py sources 20
```


## seasons · How many chapters are in each season?

Count chapters and panels by season, without spoilers.

```sh
python tools/reuse.py show seasons
```

Group the chapter list by season. [`tools/panels.py`](https://github.com/yuxuan6426/CountyUkiyoe-Comics/blob/main/tools/panels.py#L20)

The seasons have 12, 4, 4 and 8 chapters with 120, 40, 48 and 96 panels. The total is 304.

Verify at the root

```sh
python tools/panels.py list
```

## Scope and maintenance

Keep the chapter, panel, original link and credit. Fetch only the requested transcript. Preserve the art and story. A reference does not establish an appearance. The cast and the gallery references are listed separately. Chapter 3’s link between card 0006 and work 47 is unconfirmed. Relationships and events are fictional.

Follow docs/reader.md to verify the final panels and both directions of navigation. Publish only from the independent gh-pages branch.

县城浮世绘竖屏连环画 · yuxuan6426. Original work under CC BY-NC-ND 4.0. Code under AGPL-3.0-only. Third-party rights remain with their owners.
