# 病原体分子流行病学：基于演化生物学方法（第一版）

原稿署名为 Xihao Cao 与 Gemini。完整版和基础分册共享两部分基础内容与综合习题，采用同一套排版文件。基础部分的图、表及例题分别以 I、II 标记，正文的篇章与附录各自编号。

## 全书结构与文件

- main.tex 为完整版入口。目录之后依次为生物学基础、数学基础、上篇十章、下篇八章、综合习题与解答、附录 A 至 C 和参考文献。
- primer.tex 为基础分册入口，含两部分基础内容、综合习题与解答及相应参考文献。
- foundations/biology.tex 包含遗传物质与遗传信息的表达、同源关系与序列比对、分子变异与序列多态性、基因型与遗传多样性四节。
- foundations/mathematics.tex 包含组合计数、微积分、条件概率、随机变量、概率分布、马尔可夫过程、统计推断与模型选择等十二节。
- foundations/exercises.tex 包含八节综合习题与解答。对两个版本中共有内容的修改只需在相应文件中进行一次。
- chapters/ 存放第 1 至 18 章及附录。preamble.tex 与 design.tex 定义字体、图表、版式与目录层级。完整版目录从上篇开始，基础内容放在正文前。分册目录另列各节标题。
- figures_pub/ 存放排版用的 PDF 插图，部分插图使用 TikZ 直接写在对应的 TeX 文件中。references.bib 为两册共用的文献库，各册按实际引用生成参考文献表。

## 编译

请先完整解压，保留目录结构。使用 XeLaTeX 和 BibTeX，推荐安装含中文、数学、TikZ、PGFPlots 和 natbib 等组件的完整 TeX Live。交付的 PDF 使用 Noto Serif CJK SC、Noto Sans CJK SC 和 Noto Sans Mono CJK SC 字体。缺少 Noto Serif CJK SC 时将尝试使用 ctex 和 Fandol，未在该字体组合下验证分页。

在项目根目录运行以下命令即可依次编译两册。

```sh
sh build.sh
```

也可以在项目根目录只编译完整版。

```sh
xelatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

仅编译基础分册时，将上述命令中的 main 全部改为 primer。若编辑后日志仍提示交叉引用发生变化，再运行一次对应的 XeLaTeX 命令。使用在线编辑器时，指定主文件并选择 XeLaTeX。

## 复核教学算例

四份虚构苔藓标本的 40 列比对保存在 quartet.fasta 中。推荐 Python 3.10 或更新版本。以下两项只使用标准库，在项目根目录执行。

```sh
python3 check_examples.py
python3 quartet_lab.py
```

第一项从比对表核对列模式、样本间的差异数、群体多样性、校正距离、固定枝长下的树似然和若干概率算例。第二项给出第 4 章四叶树手算实验的计算细节。固定枝长的似然比较不能替代每个拓扑各自优化枝长的结果。

lab/ 中保留附录 C 所列的配套脚本与教学数据。部分扩展练习需要额外的 R 包或软件，具体见相应脚本。编译 PDF 不需要运行这些脚本。
