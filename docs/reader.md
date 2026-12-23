# 县城日常读者手册

[阅读](https://yuxuan6426.github.io/CountyUkiyoe-Comics/) · [选一幅试读](https://yuxuan6426.github.io/CountyUkiyoe-Comics/guide/) · [English](../README.en.md)

## 从一句话往下读

在章节目录里输入“夹不起来”。点画面，能看到赵叔和面前的碗。点文字稿，会直接展开第 15 话第 4 幅。每行都有返回原画的链接。如果只想知道某段话在哪儿，停在搜索结果就行，梗概默认收起。

找“Ａ０１”可以顺着同一处夜市摊位读第 21 至 24 话。检索覆盖标题、篇名、出场人物、对白、画面说明和情节描述。英文大小写和字母宽度不影响匹配。同一幅里出现两次只列一次。检索在浏览器内进行，首次输入时加载本站的 `reader-index.json`，搜索词不交给服务器。禁用脚本也能按季浏览、进章节和展开文字稿。

## 在本地查

下载代码后在根目录使用 Python 3.13 或更高版本。这些命令只读公开编目，无需安装图像库、运行服务器或连接模型。

| 目的 | 命令 | 返回内容 |
| --- | --- | --- |
| 按季选话 | `python tools/panels.py list` | 话数、人物、幅数与页面 |
| 反查台词 | `python tools/panels.py find 夹不起来` | 画面、文字稿、编目行号 |
| 取一幅 | `python tools/panels.py show 15 4` | 原文、情节、图像说明与文件路径 |
| 分享出处 | `python tools/panels.py cite 13 1` | 话数、幅号、署名、项目和许可 |
| 区分出处 | `python tools/panels.py sources 3` | 出场人物、图鉴材料、分类与待核索引 |
| 查图鉴编号 | `python tools/panels.py role 0119` | 引用了这份材料的各话 |

话数和幅号都从 1 开始。未命中时返回空列表，编号非法或参数有误时退出码为 2。分享时请复制原作链接，带上署名和许可。请勿发布修改过的图文。参阅[漫画内容许可](../ASSET-LICENSE.md)。

## 怎样读材料编号

`season.json` 是原始编目。`cast_names` 列故事里的人物，`references` 列创作时用到的图鉴材料，两者分别保留。第 20 话参考 0119 号材料，不能据此把这个类型名称写进出场名单。第 13 至 16 话为原创虚构故事，没有对应人物材料。

[核对清单](../reference-map.json)依据[图鉴固定版本](https://github.com/yuxuan6426/CountyUkiyoe/tree/80ead39ea191c8fe49878a00e22592d8e9f07d16)整理。每条材料编号按以下顺序归类。

1. `direct` 出现在该人物的作品索引中。
2. `note` 只出现在该人物档案的 `source_coverage` 说明中。
3. `review` 保留漫画原编目，以上两处都未核实关联。第 3 话的 0006 号材料列了 47，暂不能据此引用。0098 号档案的第 47 篇可以核实。

图鉴记录可说明素材来历，作品中的交谈、纠纷和结局属于虚构叙事。请勿用这些故事识别现实中的个人。

## 维护阅读器

保留 `season.json` 的顺序、题名和原图。新话追加到末尾。调整原图清单前，先核对出处、文件名和作者确认的定稿。每一幅的 `transcript` 独占一行，行号作为检索依据。更改分类时逐条对照图鉴的作品索引和档案说明，核对后再更新固定版本。已发布章节的文件夹名称包含标题，改标题前需要处理旧链接。

```sh
python -m pip install --only-binary=:all: Pillow==13.0.0
python -m unittest discover -s tests
python tools/build_reader.py
python tools/verify_release.py
python -m http.server --bind 127.0.0.1 --directory dist 8028
```

在专用 Python 环境运行。Pillow 用于解码已列入清单的 WebP。打开[本地目录页](http://127.0.0.1:8028/)。构建只写空目录。再次构建时，给两个脚本同时传入 `--output artifacts/check-2`。不要在一个旧站点上叠加文件。

## 发布分支

- `main` 保存编目、素材、阅读器源码、检索工具和文档。工作流只有读取权限，验证构建和图片。
- `gh-pages` 根目录发布完整站点，独立管理 `guide/` 下的五个导览文件。保留既有分支历史。
- 新建空暂存目录，将验证后的 `dist/` 内容（含 `.nojekyll`）、源分支根目录的 `agent.json`、`llms.txt` 和 `llms-full.txt`、发布分支的 `guide/` 放在一起。任务变更时同步 `guide/entries.js` 与 `agent.json`。
- 在代码仓运行 `python tools/assemble_pages.py artifacts/stage` 后运行 `python tools/verify_release.py --pages --output artifacts/stage`，示例假定暂存目录为 `artifacts/stage`。核验手机、桌面、无脚本阅读、署名和跨话链接后，将暂存内容提交到 `gh-pages`。不要发布制作提示词、缓存或未列入清单的文件。

### English release notes

Build with Python 3.13 and the Pillow version above. Use a fresh directory for each build. Preserve the title-based chapter paths. The source workflow only verifies the release. Stage the reader, three discovery files and the five existing guide files separately. Run the assembler and verify the staged site with `--pages`. Commit the verified tree to the dedicated `gh-pages` branch.
