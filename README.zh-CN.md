# 病原体分子流行病学：基于演化生物学方法

[English](README.md) · [中文第一版 PDF](books/Pathogen-Evolution-zh.pdf) · [英文第一版 PDF](books/Pathogen-Evolution-en.pdf) · [分章笔记本](notebooks/README.md) · [绘图脚本索引](figures/README.md)

**Xihao Cao · Gemini**  
第一版 · 2026-12-07

预防兽医学院  
中国农业大学

两条序列有 15% 的位点不同，为什么估算的演化距离会大于 0.15？一条分支的支持率很高，为什么它的分歧年代仍然很难确定？本书从遗传物质与概率模型出发，用可以手算的小例子解释系统发育推断中每个量的含义、单位与适用条件。

## 交互阅读

下载仓库并完整解压，在浏览器中打开 [docs/index.html](docs/index.html)。网页中的正文、插图、公式、代码和解答均可离线查看。GitHub 文件预览会显示源码，启用 GitHub Pages 后可直接在线阅读。

- 点击书名返回生物学基础和数学基础。目录从第 1 章开始，章内可按小节跳转。
- 用中文或英文按钮切换当前章节，搜索当前语言的全书内容。点击图片可查看大图。
- 用滑块调整参数，观察遗传漂变、JC69 距离、分子钟、RF 距离、标准化比例和多样性的变化。
- 点击代码块右上角即可复制。浏览器限制剪贴板权限时，可复制已选中的文本。R 示例可在 RStudio 中运行。
- 每道章节习题单独展开参考解答。也可以下载独立的题目文件练习。

中文第一版共 333 页，英文完整版共 399 页。两版均含生物学基础、数学基础、两篇 18 章、96 个编号小节、87 道章节练习及解答、综合习题与三个附录。106 幅插图和 110 张表按原书顺序编排，512 处独立公式或公式组随文呈现。

英文版采用机器辅助翻译，使用的工具包括腾讯混元翻译模型 HY-MT1.5。已对照原稿核查公式标记和章节结构，尚未经过独立的英文逐句学术审校。反馈问题时请附章节、公式或图表编号。

## 文件分类

| 目录 | 内容 |
|---|---|
| [books](books) | 中文与英文 PDF |
| [notebooks](notebooks/README.md) | 中文和英文各 25 个 R Markdown 文件及配套图片 |
| [examples](examples) | 按章编号的 18 个基础 R 示例 |
| [中文习题](exercises/zh) · [英文习题](exercises/en) | 逐章题目 |
| [中文答案](solutions/zh) · [英文答案](solutions/en) | 对应题号与解题过程 |
| [figures](figures/README.md) | 每种语言各有 58 幅独立插图及 48 幅示意图，另附 18 幅补充图 |
| [原书实验](source/zh/lab) | 教学数据、Python 和 R 脚本，另附[四叶树比对](source/zh/quartet.fasta)和[计算示例](source/zh/quartet_lab.py) |
| [中文排版源文件](source/zh) · [英文排版源文件](source/en) | XeLaTeX 源码、参考文献和成书插图 |

## 复核算例与绘图

在仓库根目录使用 Python 运行以下命令。前两项只需要标准库。重新绘图建议使用 Python 3.10 或更新版本，并安装 Noto Sans CJK SC 等中文字体。绘图结果保存在 `build/figures/`。

```sh
python source/zh/check_examples.py
python source/zh/quartet_lab.py
python -m pip install -r requirements.txt
python tools/figures.py
```

分章编辑、运行 R 代码及更新网页的方法见[笔记本说明](notebooks/README.md)。原始图中部分数值为教学模拟，引用前请核对图注与[参考文献](source/zh/references.bib)。第 16 章电镜图沿用原稿材料，其权利归原权利人。此仓库未另行指定统一的开源或转载许可。

## 致谢

感谢 ChatGPT 和 Gemini 在文字整理、概念讲解、图表与代码编写过程中提供的帮助。

特别感谢我的妻子 **Jesmine Jiang**。感谢你在我写作这本书的日子里，始终给予我耐心、鼓励与支持。
