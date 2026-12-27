# Chapter notebooks · 分章笔记本

[中文](zh) · [English](en) · [Full book](../README.md)

## RStudio

保留 `images` 与两个语言目录的相对位置。在 RStudio 中打开 [中文版第 2 章](zh/ch02.Rmd) 或 [English Chapter 2](en/ch02.Rmd)。找到题目前的 R 代码块，点击代码块右上角的运行按钮。把 `p` 中的 0.15 改为 0.30，再次运行，观察校正距离的变化。每个输入必须满足 `0 ≤ p < 0.75`。18 个章节示例均只使用基础 R。原书命令行、Newick 和伪代码保留为静态文本。

若需生成单章网页，安装 R、RStudio 及 rmarkdown 和 knitr 后点击 Knit。第一次使用时可在 R 控制台运行以下命令。

```r
install.packages(c("rmarkdown", "knitr"))
```

Keep the two language folders next to the images directory. Open a chapter in RStudio and use the green Run button on its R chunk. Each numbered chapter has one executable base R example. Other command lines and tree records are shown verbatim. Knit renders one chapter. The complete offline reader is already included under [docs](../docs).

## 更新双语阅读器 · Refresh the reader

网页模板与交互控件在 [tools/reader](../tools/reader)。修改某一章的 Rmd 后，在仓库根目录运行以下命令。需要 Python 3.10 以上及 Pandoc 3。脚本从现有阅读器保留其他章节，重新排版指定章节，网页只显示代码，不执行代码。检查生成的 `build/index.html` 后再发布。一次可指定多个章节。

The following command refreshes two chapters in a local preview while preserving the other chapters in the bundled reader. It does not execute R. Use `--output docs/index.html` to replace the published copy after reviewing the preview. For a layout-only refresh, omit both chapter arguments.

```sh
python tools/reader/build.py --chapter zh/ch02 --chapter en/ch02
```

Each chapter's print edition is maintained separately in [source](../source). Keep numerical changes synchronized with [examples](../examples) and the corresponding question and answer files. The reader uses native MathML. Current versions of Safari, Firefox, Chrome and Edge are recommended. No external JavaScript or fonts are required by the bundled reader.

## GitHub Pages

在仓库的 Settings → Pages 中选择 Deploy from a branch，分支为 `main`，目录为 `/docs`。保存后从 Pages 提供的网址进入在线阅读器。发布脚本会在首次成功上传后尝试完成此设置。

Choose the `main` branch and `/docs` folder in the repository's Pages settings if the automatic setup was unavailable. Links such as `#zh/ch02`, `#en/ch02` and `#zh/appC` open specific chapters.
