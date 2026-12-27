# 病原体分子流行病学：基于演化生物学方法

[在线阅读](https://xihaocoa.github.io/Molecular-Evolution-and-Phylogenetics/#zh/history) · [English](README.md) · [中文第一版 PDF](books/Pathogen-Evolution-zh.pdf) · [英文第一版 PDF](books/Pathogen-Evolution-en.pdf) · [分章正文](notebooks/README.md) · [绘图脚本索引](figures/README.md)

**Xihao Cao · Gemini**  
第一版 · 2026-12-07

预防兽医学院  
中国农业大学

1854 年伦敦一户人家的水费单，能告诉斯诺多少有关霍乱的事？一百四十年以后，旧金山两位患者的细菌分子指纹相同，又能告诉调查者多少有关两人接触的事？要回答这些问题，先得认清每一次观察代表什么。数果蝇的基因拷贝、量两条序列的距离、推算一棵树的年代时，我们还会遇到这个问题。

## 阅读第一版增订稿

中文 388 页，英文 533 页。书前依次讲微生物学与演化遗传学史、病原体生物学基础、分子生物学基础和数学基础。正文分两篇，共 18 章、96 个编号小节，另有 87 道章末习题及解答、综合习题、三个附录和参考文献。

下载仓库并解压后，在浏览器打开 [docs/index.html](docs/index.html)，即可离线阅读。目录从第 1 章开始。点击书名回到学科史，在书前四部分之间切换。中英按钮保留当前章节，可以搜索、放大插图、展开解答。六幅交互图可调节遗传漂变、距离校正、分子钟、分裂距离、标准化比例和多样性的参数。

## 配套材料

| 入口 | 内容 |
|---|---|
| [章节程序](code/README.md) | 各章 R 示例、独立的双语 R Markdown 练习及扩展程序 |
| [插图索引](figures/README.md) | 图表脚本、模拟数据、新增图版与原图出处说明 |
| [中文习题](exercises/zh) · [English](exercises/en) | 分章习题 |
| [中文解答](solutions/zh) · [English](solutions/en) | 按题号编排的参考解答 |
| [分章正文](notebooks/README.md) | 交互书采用的中英文正文、公式与图表 |
| [附录 C](code/appC/README.md) | 用四份标本和八份标本复核计算结果 |
| [中文排印稿](source/zh/README.md) · [英文排印稿](source/en/README.md) | 章节文件、排版设置与参考文献 |

第 1 章虎蛾的观察数取自早期讲义。五组果蝇遗传漂变图是按文中条件重新模拟的结果。输入数值、计算方法和输出表见[第 1 章程序](code/ch01)。两本 PDF 和交互版正文均不嵌入程序源码。

## 复算与编译

在仓库根目录执行以下命令。前两项使用 Python 标准库，第三项需要 R，第四项需要支持 MathML 的 Pandoc。

```sh
python source/zh/check_examples.py
python source/zh/quartet_lab.py
Rscript figures/scripts/field_notes.R
python tools/reader/build.py
```

印刷版和网页正文分别维护。修改插图后，应先更新 notebooks/images 内的同名网页图，再重建阅读器。其余绘图方法见插图索引。

## 校订与转载

原讲义英文翻译使用过腾讯混元翻译模型 HY-MT1.5 等工具。本次增订尚待独立的学术和语言审校。如发现问题，请提供章节、公式或图表编号。

资料来源见各篇所列文献及[参考文献库](source/zh/references.bib)。原稿中的肖像、显微图及第 16 章电镜图保留各自的权利归属。使用或公开分发前请核对[图版清单](source/plates/README.md)。本仓库未统一授予第三方材料的转载许可。

## 致谢

感谢 ChatGPT 和 Gemini 在文字整理、概念讲解、图表与代码编写过程中提供的帮助。当我在帝国理工学院学习流行病学的时候我就尝试取写一本关于病原体分子流行病学的书籍。但是碍于时间和精力一直没有完成。目前有了ai的帮助让这个工作变的异常简单了。甚至我都没有仔细读完这样一本可以被算作是书籍的讲义。我只是设计了其中的一些章节以及进行了一些无关痛痒的指导。我相信进入2027年以来，ai的发展将会更加迅猛，但是人类对于未知的探索永远不会停止。12月中旬MERS再次在中国被检测到，这说明我们与致命的病原体的博弈远没有结束的那一天。仍然需要不断地有人去参与这项工作，去为了动物与人类的健康所努力。 这也是one health所一直倡导的。

特别感谢我的妻子 **Jesmine Jiang**。感谢你在我写作这本书的日子里，始终给予我耐心、鼓励与支持。
