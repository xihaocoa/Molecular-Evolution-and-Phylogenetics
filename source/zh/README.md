# 病原体分子流行病学：基于演化生物学方法（第一版）

两个排印入口共享书前四部分、综合习题、版式与参考文献。编译前须保留上一级的 plates 目录。

- main.tex 对应中文全书。书前四部分依次为 foundations/history.tex、pathogens.tex、biology.tex、mathematics.tex。完整版目录从上篇开始。
- primer.tex 为独立基础分册入口。综合习题与解答在 foundations/exercises.tex。
- chapters 存放 18 章及三个附录，figures_pub 存放原有插图。新增图版在 [plates](../plates/README.md)，配套程序按章列在[程序索引](../../code/README.md)。

## 编译

请先完整解压，保留目录结构。使用 XeLaTeX 和 BibTeX，推荐安装含中文、数学、TikZ、PGFPlots 和 natbib 等组件的完整 TeX Live。交付的 PDF 使用 Noto Serif CJK SC、Noto Sans CJK SC 和 Noto Sans Mono CJK SC 字体。缺少 Noto Serif CJK SC 时将尝试使用 ctex 和 Fandol，未在该字体组合下验证分页。

在 source/zh 目录运行以下命令即可依次编译两册。

```sh
sh build.sh
```

也可以在 source/zh 目录只编译完整版。

```sh
xelatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

仅编译基础分册时，将上述命令中的 main 全部改为 primer。若编辑后日志仍提示交叉引用发生变化，再运行一次对应的 XeLaTeX 命令。使用在线编辑器时，指定主文件并选择 XeLaTeX。

## 复核教学算例

四份虚构苔藓标本的 40 列比对保存在 quartet.fasta 中。推荐 Python 3.10 或更新版本。以下两项只使用标准库，在 source/zh 目录执行。

```sh
python3 check_examples.py
python3 quartet_lab.py
```

第一项从比对表核对列模式、样本间的差异数、群体多样性、校正距离、固定枝长下的树似然和若干概率算例。第二项给出第 4 章四叶树手算实验的计算细节。固定枝长的似然比较不能替代每个拓扑各自优化枝长的结果。

lab/ 中保留附录 C 所列的配套脚本与教学数据。部分扩展练习需要额外的 R 包或软件，具体见相应脚本。编译 PDF 不需要运行这些脚本。
