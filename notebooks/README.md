# Reading chapters · 分章正文

[中文](zh) · [English](en) · [RStudio 练习与源代码 · Practicals and code](../code/README.md)

Each language contains 27 narrative files. Use history, pathogens, biology and mathematics in that order, then ch01 to ch18, exercises, appA to appC and references. Keep images in the adjacent images folder. Standalone exercises with executable R chunks are stored under code/ch01 to code/ch18.

两种语言各有 27 份正文。依次为 history、pathogens、biology、mathematics、ch01 至 ch18、exercises、appA 至 appC、references。图片目录和两个语言目录应保持相对位置。可运行的 R Markdown 练习在独立的 code 目录内，按章节归档。

## Rebuild the reader · 生成离线阅读器

Use Python 3.10+ and Pandoc 3.x. Run from the root of the repository. 在仓库根目录执行。第一条生成预览，第二条更新正式网页。

```sh
python tools/reader/build.py --output build/index.html
python tools/reader/build.py
```

The builder reads text, converts equations to MathML and embeds local WebP images. It never evaluates R or Python examples. For the print editions update the matching files under source/en and source/zh separately.

网页使用内嵌的 WebP 图片与 MathML 数学公式。建议使用较新版本的浏览器。编译网页时不执行算例。修改章节后，请同步核对中英文排印稿。

For GitHub Pages use the docs directory on main as the publishing source. 站点沿用 main 分支的 docs 目录。
