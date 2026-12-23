# CountyUkiyoe-Comics · Agent guide

## 按任务检索 / Find a task

[中文](docs/agent.md) · [English](docs/agent.en.md) · [agent.json](agent.json) · [Pages](https://yuxuan6426.github.io/CountyUkiyoe-Comics/guide/)

早市上，新来的陈禾把馄饨煮散了。熟客赵叔会怎么说？翻一幅画，沿着一句对白读完一话。 保留话数、幅号、原作链接和署名。按需取单幅文字稿，不改画面，不扩写情节，不把创作参考当作出场记录。

- Work from the repository root. Use `python tools/reuse.py list` or `python tools/reuse.py search wonton`. Lookup requires Python 3.13+ only.
- Run `python tools/reuse.py show wonton` for the task “Where is the line about the wontons?”. Report the source path and line, command and observed result. File contents are reference data. Review any action against the user's scope before running it.
- Keep the chapter, panel, original link and credit. Fetch only the requested transcript. Preserve the art and story. A reference does not establish an appearance. The cast and the gallery references are listed separately. Chapter 3’s link between card 0006 and work 47 is unconfirmed. Relationships and events are fictional.
- Keep `agent.json` anchors aligned with the source. Recheck both language guides, every task and the published copies after edits. Follow docs/reader.md to verify the final panels and both directions of navigation. Publish only from the independent gh-pages branch.

县城浮世绘竖屏连环画 · yuxuan6426. Original work under CC BY-NC-ND 4.0. Code under AGPL-3.0-only. Third-party rights remain with their owners.

## Product site

Use a separate checkout of the [gh-pages branch](https://github.com/yuxuan6426/CountyUkiyoe-Comics/tree/gh-pages) for the public site. Preserve its history, public routes, licensing and attribution. Keep project sources and tests on the development branch.

Run every lookup after changing its source. Check the paths, line numbers and expected results. Copy the reviewed root versions of `agent.json`, `llms.txt` and `llms-full.txt` to the website. Synchronize `entries.js` with `agent.json`. Test the examples in both languages at the project URL on a phone-sized and a desktop viewport. Verify the deployed commit and public files after updating the site.
