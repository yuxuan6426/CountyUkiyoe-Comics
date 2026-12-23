[English](README.en.md) · [产品与用法](https://yuxuan6426.github.io/CountyUkiyoe-Comics/guide/) · [检索与复用](docs/agent.md) · [Agent](AGENTS.md)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/reuse/cover-zh-dark.svg">
  <img src="docs/reuse/cover-zh-light.svg" width="100%" alt="一句对白，找到一幅画 · 15 / 04   #text-04">
</picture>

# 县城浮世绘 · 县城日常

早市上，新来的陈禾把馄饨煮散了。熟客赵叔会怎么说？翻一幅画，沿着一句对白读完一话。

[打开阅读器](https://yuxuan6426.github.io/CountyUkiyoe-Comics/) · [试读早市](https://yuxuan6426.github.io/CountyUkiyoe-Comics/guide/?ch=15&panel=4#start) · [查 A01 摊位](https://yuxuan6426.github.io/CountyUkiyoe-Comics/guide/?q=A01#lines) · [核对第 47 篇](https://yuxuan6426.github.io/CountyUkiyoe-Comics/guide/?ref=3#from)

## 先挑一话读

4 季、28 话、304 幅。手机上纵向翻阅，想只看对白和旁白，选“只读文字”。点每段的“回到画面”就能跳到同一幅。梗概手动展开，方便先读故事。

- [第 1 季 · 1–12 话](https://yuxuan6426.github.io/CountyUkiyoe-Comics/#season-1-title)　明明上次也是他剪的，理发师怎么说剪斜了？
- [第 2 季 · 13–16 话](https://yuxuan6426.github.io/CountyUkiyoe-Comics/#season-2-title)　赶末班车，帮陌生人带一罐姜片。四个独立的原创故事。
- [第 3 季 · 17–20 话](https://yuxuan6426.github.io/CountyUkiyoe-Comics/#season-3-title)　《主桌》从一笔订金开始，谁来认领多出来的两桌？
- [第 4 季 · 21–28 话](https://yuxuan6426.github.io/CountyUkiyoe-Comics/#season-4-title)　《试营业》跟着 A01 入口摊位逛夜市，再读四篇番外。

## 拿一句对白找原画

在阅读器目录输入“夹不起来”，或在仓库根目录用 Python 3.13 及以上版本运行下面的命令。前三条依次给出位置、单幅内容和署名，最后一条核对人物参考材料。无需装依赖或连网。

```sh
python tools/panels.py find 夹不起来
python tools/panels.py show 15 4
python tools/panels.py cite 15 4
python tools/panels.py sources 3
```

分享原作时请保留“县城浮世绘竖屏连环画 · yuxuan6426”、[项目地址](https://github.com/yuxuan6426/CountyUkiyoe-Comics)和 [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.zh-hans)。参阅[图文许可](ASSET-LICENSE.md)、[代码许可](LICENSE)及[阅读与构建手册](docs/reader.md)。

## 交给 AI 助手

> 使用 https://github.com/yuxuan6426/CountyUkiyoe-Comics 的本地副本。先读 AGENTS.md，保留已有改动。在仓库根目录运行 `python tools/reuse.py show wonton`。搜索“夹不起来”。只列话数、幅号和两个入口，不复述后面的情节。附上命令、源文件和行号，标明未核实项。保留话数、幅号、原作链接和署名。按需取单幅文字稿，不改画面，不扩写情节，不把创作参考当作出场记录。

本地检索仅需 Python 3.13+，无需联网。

```sh
python tools/reuse.py list
python tools/reuse.py show wonton
python tools/panels.py find 夹不起来
```

唯一结果在第 15 话第 4 幅。画面和文字稿分别指向 #panel-04 与 #text-04。 [查看源文件](https://github.com/yuxuan6426/CountyUkiyoe-Comics/blob/main/season.json#L2029)

[agent.json](agent.json) · [llms.txt](llms.txt) · [llms-full.txt](llms-full.txt) · [任务与验证](docs/agent.md)

## 内容与制作

第一、三、四季参考[县城浮世绘人物图鉴](https://github.com/yuxuan6426/CountyUkiyoe)中的材料，人物关系与故事情节均为虚构。第二季采用原创人物和独立故事，阅读页标明虚构设定。每话的故事、镜头、对白和生图提示词由 Gemini Carbon 撰写，插画由 GPT Image 生成。

本仓库发布可阅读的定稿。候选图、逐格选优过程和未发布草稿保存在项目制作目录。

每话末尾的“文字稿与出处”分别列出作品索引、档案中的背景说明和待核条目。第 3 话曾为 0006 标注 47，在固定版本图鉴中尚未找到对应记录。详见[材料核对方法](docs/reader.md#怎样读材料编号)。

## 发布方式

代码、编目和测试保存在 `main`。只读工作流构建并校验完整阅读器。独立的 `gh-pages` 根目录发布阅读器与双语导览。保留已有的 `chapters/` 目录和每话的 `index.html` 地址。

## 许可

项目代码采用 AGPL-3.0-only。由项目维护者持有权利的原创漫画图文采用 CC BY-NC-ND 4.0。出处链接指向的角色材料、作品及第三方素材仍由各自权利人持有。
