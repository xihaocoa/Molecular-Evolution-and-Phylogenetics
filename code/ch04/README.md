# 4 · 系统发育树重建算法

Phylogenetic inference

[R calculation](example.R) · [RStudio practical](practical.Rmd) · [题目](../../exercises/zh/ch04.md) · [解答](../../solutions/zh/ch04.md) · [Questions](../../exercises/en/ch04.md) · [Solutions](../../solutions/en/ch04.md)

六个距离支持哪个四叶分裂？

Which quartet split explains all six distances?

<details>
<summary>查看解答 · Show solution</summary>

三个和依次为 14、16、16，较小的和对应 AB 与 CD 分开。相差的 2 是内部枝长的两倍。

The pair sums are 14, 16 and 16. The smaller sum identifies AB versus CD. The difference of 2 is twice the internal edge length.

</details>

[Quartet](../../source/zh/quartet.fasta) · [Checks](../../source/zh/check_examples.py) · [Hand calculation](../../source/zh/quartet_lab.py) · [Four taxa](../../source/zh/lab/quartet_experiments.py) · [Power](../../source/zh/lab/phylo_power.py)

The power example uses NumPy and SciPy. 末项需要 NumPy 和 SciPy。

[All chapters · 返回索引](../README.md)
