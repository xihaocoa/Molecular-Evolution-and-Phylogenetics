# 7 · 群体分化与比较方法

Population contrasts and comparative methods

[R calculation](example.R) · [RStudio practical](practical.Rmd) · [题目](../../exercises/zh/ch07.md) · [解答](../../solutions/zh/ch07.md) · [Questions](../../exercises/en/ch07.md) · [Solutions](../../solutions/en/ch07.md)

若一个单拷贝变异改为双拷贝变异，两种估计如何变？

What happens if one singleton becomes a doubleton?

<details>
<summary>查看解答 · Show solution</summary>

分离位点数仍为四。改变后的位点多分开了五对拷贝，成对多样性增加 (12−7)/28。

The count of segregating sites stays at four. Pairwise diversity rises by (12−7)/28 because the changed site separates five more pairs.

</details>

[Exact randomisation](contrasts.py) · [Mammals](mammals.R) · [Baseline](../../source/zh/lab/mammals_baseline.R) · [Validation](../../source/zh/lab/mammals_validation.R)

Run `python code/ch07/contrasts.py` from the root. The two columns report raw and adjusted counts among 16 assignments. Global reassignment uses 70 configurations. The mammal examples use the R package MASS.

配对置换的分母为 16，整体重排的分母为 70。哺乳动物示例使用 R 的 MASS 包。

[All chapters · 返回索引](../README.md)
