window.ENTRIES = [
  {
    "id": "wonton",
    "title": "赵叔说“夹不起来”，是哪一幅？",
    "en": "Where is the line about the wontons?",
    "path": "season.json",
    "anchor": "\"transcript\": \"【赵叔】汤味挺鲜，就是皮散了，夹不起来。\"",
    "tags": [
      "夹不起来",
      "早市",
      "赵叔",
      "馄饨",
      "台词",
      "wonton",
      "dialogue",
      "15"
    ],
    "evidence": [
      "从一句原话定位画面和文字稿。",
      "Find a panel and its transcript from one line."
    ],
    "request": [
      "搜索“夹不起来”。只列话数、幅号和两个入口，不复述后面的情节。",
      "Search for 夹不起来. Return the chapter, panel and both links. Avoid revealing the ending."
    ],
    "expected": [
      "唯一结果在第 15 话第 4 幅。画面和文字稿分别指向 #panel-04 与 #text-04。",
      "Chapter 15, panel 4 is the sole match. The anchors are #panel-04 and #text-04."
    ],
    "command": "python tools/panels.py find 夹不起来",
    "url": "https://github.com/yuxuan6426/CountyUkiyoe-Comics/blob/main/season.json#L2029",
    "lookup": "python tools/reuse.py show wonton"
  },
  {
    "id": "stall",
    "title": "A01 这个摊位出现在哪几话？",
    "en": "Follow stand A01 through the night market",
    "path": "season.json",
    "anchor": "招呼小波推车进A01",
    "tags": [
      "A01",
      "摊位",
      "夜市",
      "试营业",
      "stand",
      "market",
      "stall"
    ],
    "evidence": [
      "查台词和画面说明，按话数分组。",
      "Check dialogue and descriptions by chapter."
    ],
    "request": [
      "搜索 A01，按话数列出命中幅数，比较一幅的台词和画面说明。",
      "Search for A01 and count matching panels per chapter. Compare one transcript with its description."
    ],
    "expected": [
      "第 21 至 24 话依次命中 3、3、1、6 幅。画面说明也参与检索。",
      "Chapters 21–24 match 3, 3, 1 and 6 panels. Scene descriptions are indexed too."
    ],
    "command": "python tools/panels.py find A01",
    "url": "https://github.com/yuxuan6426/CountyUkiyoe-Comics/blob/main/season.json#L2954",
    "lookup": "python tools/reuse.py show stall"
  },
  {
    "id": "balance",
    "title": "谁说“谁签字谁担尾款”？",
    "en": "Who mentions the final banquet bill?",
    "path": "season.json",
    "anchor": "\"transcript\": \"【王二丫】“谁签字谁担尾款。”【画面】后厨小黑板上",
    "tags": [
      "主桌",
      "尾款",
      "订金",
      "王二丫",
      "banquet",
      "balance",
      "17"
    ],
    "evidence": [
      "区分原话和画面说明。",
      "Distinguish speech and visual notes."
    ],
    "request": [
      "读取第 17 话第 4 幅，分别指出说话人、对白和画面说明。",
      "Identify the speaker, speech and visual description of chapter 17, panel 4."
    ],
    "expected": [
      "王二丫说“谁签字谁担尾款。”黑板变动属于画面说明。",
      "Wang Erya speaks. The change on the board is visual context."
    ],
    "command": "python tools/panels.py show 17 4",
    "url": "https://github.com/yuxuan6426/CountyUkiyoe-Comics/blob/main/season.json#L2239",
    "lookup": "python tools/reuse.py show balance"
  },
  {
    "id": "ginger",
    "title": "末班车和一罐姜片怎么引用？",
    "en": "Credit the last-bus panel",
    "path": "season.json",
    "anchor": "\"transcript\": \"【旁白】晚八点半，末班车快到了。\\n【周明远】这罐",
    "tags": [
      "姜片",
      "末班车",
      "陶罐",
      "署名",
      "引用",
      "出处",
      "bus",
      "credit",
      "13"
    ],
    "evidence": [
      "生成链接、编号和署名。",
      "Prepare the links, number and credit."
    ],
    "request": [
      "只为第 13 话第 1 幅生成出处，保留项目地址、署名和许可链接。",
      "Prepare a citation for chapter 13, panel 1. Include the project, author credit and license URL."
    ],
    "expected": [
      "陶罐故事的 #panel-01，附县城浮世绘竖屏连环画 · yuxuan6426 和 CC BY-NC-ND 4.0。",
      "The citation links to #panel-01 of the jar story and includes credit and CC BY-NC-ND 4.0."
    ],
    "command": "python tools/panels.py cite 13 1",
    "url": "https://github.com/yuxuan6426/CountyUkiyoe-Comics/blob/main/season.json#L1784",
    "lookup": "python tools/reuse.py show ginger"
  },
  {
    "id": "work-47",
    "title": "第 47 篇能佐证哪张卡？",
    "en": "Which profile lists work 47?",
    "path": "reference-map.json",
    "anchor": "\"0006-county-petite-bourgeoisie\":",
    "tags": [
      "图鉴",
      "0006",
      "0098",
      "待核",
      "47",
      "火锅",
      "evidence",
      "review"
    ],
    "evidence": [
      "对照原始编目与固定图鉴。",
      "Compare the editorial references with the pinned gallery."
    ],
    "request": [
      "核对第 3 话的 0006 和 0098，区分作品索引、背景说明与仍需核实的 47。",
      "Check cards 0006 and 0098 for chapter 3. Distinguish direct works, background notes and the unresolved reference to 47."
    ],
    "expected": [
      "两张卡都列第 205 篇。47 是 0098 的作品索引，0006 的 47 仅保留原编目待核。",
      "Both list 205. Work 47 is direct for 0098. Its connection to 0006 is unconfirmed."
    ],
    "command": "python tools/panels.py sources 3",
    "url": "https://github.com/yuxuan6426/CountyUkiyoe-Comics/blob/main/reference-map.json#L24",
    "lookup": "python tools/reuse.py show work-47"
  },
  {
    "id": "cast",
    "title": "参考过的人物，就是出场人物吗？",
    "en": "Do all sources appear in the cast?",
    "path": "tools/comic_data.py",
    "anchor": "def public_references(",
    "tags": [
      "出场人物",
      "参考",
      "0119",
      "主桌",
      "人物材料",
      "cast",
      "sources"
    ],
    "evidence": [
      "对照第 20 话的人物名单与第六份参考材料。",
      "Compare chapter 20’s cast with its sixth reference."
    ],
    "request": [
      "分别列第 20 话的出场人物和材料编号。说明 0119 的作品索引和背景说明有什么区别。",
      "List the cast and source IDs of chapter 20 separately. Compare direct and contextual references for 0119."
    ],
    "expected": [
      "0119 是创作材料，作品索引有 16 和 18，70 仅见于背景说明。",
      "0119 is a source. Works 16 and 18 are direct, 70 is background. The cast has a separate list."
    ],
    "command": "python tools/panels.py sources 20",
    "url": "https://github.com/yuxuan6426/CountyUkiyoe-Comics/blob/main/tools/comic_data.py#L32",
    "lookup": "python tools/reuse.py show cast"
  },
  {
    "id": "seasons",
    "title": "四季分别有多少话？",
    "en": "How many chapters are in each season?",
    "path": "tools/panels.py",
    "anchor": "def summary(chapter)",
    "tags": [
      "四季",
      "目录",
      "总数",
      "话数",
      "番外",
      "chapters",
      "seasons",
      "index"
    ],
    "evidence": [
      "按季汇总目录。",
      "Group the chapter list by season."
    ],
    "request": [
      "按季统计话数和画幅数。请勿复述剧情。",
      "Count chapters and panels by season, without spoilers."
    ],
    "expected": [
      "四季各有 12、4、4、8 话，分别为 120、40、48、96 幅，共 304 幅。",
      "The seasons have 12, 4, 4 and 8 chapters with 120, 40, 48 and 96 panels. The total is 304."
    ],
    "command": "python tools/panels.py list",
    "url": "https://github.com/yuxuan6426/CountyUkiyoe-Comics/blob/main/tools/panels.py#L20",
    "lookup": "python tools/reuse.py show seasons"
  }
];
