# CountyUkiyoe-Comics · 检索与复用

[English](agent.en.md) · [README](../README.md) · [Pages](https://yuxuan6426.github.io/CountyUkiyoe-Comics/guide/) · [JSON](../agent.json)

第 1、3、4 季取材于图鉴。第 2 季是原创虚构故事。Gemini Carbon 负责剧本与分镜，GPT Image 生成插画。

在仓库根目录运行以下命令。检索只读取任务元数据和选中的文件，不执行示例中的命令。 Python 3.13+

```sh
python tools/reuse.py list
python tools/reuse.py search wonton
python tools/reuse.py show wonton
```

成功时返回一行 JSON，退出码 0。空搜索结果有效。未知任务或空查询返回 2，文件缺失或来源变化返回 1。错误写入标准错误流。用 `source.path` 和 `source.line` 标注本地出处。

## wonton · 赵叔说“夹不起来”，是哪一幅？

搜索“夹不起来”。只列话数、幅号和两个入口，不复述后面的情节。

```sh
python tools/reuse.py show wonton
```

从一句原话定位画面和文字稿。 [`season.json`](https://github.com/yuxuan6426/CountyUkiyoe-Comics/blob/main/season.json#L2029)

唯一结果在第 15 话第 4 幅。画面和文字稿分别指向 #panel-04 与 #text-04。

在根目录复核

```sh
python tools/panels.py find 夹不起来
```


## stall · A01 这个摊位出现在哪几话？

搜索 A01，按话数列出命中幅数，比较一幅的台词和画面说明。

```sh
python tools/reuse.py show stall
```

查台词和画面说明，按话数分组。 [`season.json`](https://github.com/yuxuan6426/CountyUkiyoe-Comics/blob/main/season.json#L2954)

第 21 至 24 话依次命中 3、3、1、6 幅。画面说明也参与检索。

在根目录复核

```sh
python tools/panels.py find A01
```


## balance · 谁说“谁签字谁担尾款”？

读取第 17 话第 4 幅，分别指出说话人、对白和画面说明。

```sh
python tools/reuse.py show balance
```

区分原话和画面说明。 [`season.json`](https://github.com/yuxuan6426/CountyUkiyoe-Comics/blob/main/season.json#L2239)

王二丫说“谁签字谁担尾款。”黑板变动属于画面说明。

在根目录复核

```sh
python tools/panels.py show 17 4
```


## ginger · 末班车和一罐姜片怎么引用？

只为第 13 话第 1 幅生成出处，保留项目地址、署名和许可链接。

```sh
python tools/reuse.py show ginger
```

生成链接、编号和署名。 [`season.json`](https://github.com/yuxuan6426/CountyUkiyoe-Comics/blob/main/season.json#L1784)

陶罐故事的 #panel-01，附县城浮世绘竖屏连环画 · yuxuan6426 和 CC BY-NC-ND 4.0。

在根目录复核

```sh
python tools/panels.py cite 13 1
```


## work-47 · 第 47 篇能佐证哪张卡？

核对第 3 话的 0006 和 0098，区分作品索引、背景说明与仍需核实的 47。

```sh
python tools/reuse.py show work-47
```

对照原始编目与固定图鉴。 [`reference-map.json`](https://github.com/yuxuan6426/CountyUkiyoe-Comics/blob/main/reference-map.json#L24)

两张卡都列第 205 篇。47 是 0098 的作品索引，0006 的 47 仅保留原编目待核。

在根目录复核

```sh
python tools/panels.py sources 3
```


## cast · 参考过的人物，就是出场人物吗？

分别列第 20 话的出场人物和材料编号。说明 0119 的作品索引和背景说明有什么区别。

```sh
python tools/reuse.py show cast
```

对照第 20 话的人物名单与第六份参考材料。 [`tools/comic_data.py`](https://github.com/yuxuan6426/CountyUkiyoe-Comics/blob/main/tools/comic_data.py#L32)

0119 是创作材料，作品索引有 16 和 18，70 仅见于背景说明。

在根目录复核

```sh
python tools/panels.py sources 20
```


## seasons · 四季分别有多少话？

按季统计话数和画幅数。请勿复述剧情。

```sh
python tools/reuse.py show seasons
```

按季汇总目录。 [`tools/panels.py`](https://github.com/yuxuan6426/CountyUkiyoe-Comics/blob/main/tools/panels.py#L20)

四季各有 12、4、4、8 话，分别为 120、40、48、96 幅，共 304 幅。

在根目录复核

```sh
python tools/panels.py list
```

## 使用范围与维护

保留话数、幅号、原作链接和署名。按需取单幅文字稿，不改画面，不扩写情节，不把创作参考当作出场记录。 图鉴材料与出场人物分列。第 3 话 0006 对应的第 47 篇仍待核。角色关系和故事情节均为虚构。

按 docs/reader.md 验证定稿和两种跳转。只从独立 gh-pages 根目录发布。

县城浮世绘竖屏连环画 · yuxuan6426　原创图文 CC BY-NC-ND 4.0，代码 AGPL-3.0-only。第三方材料权利归各权利人。
