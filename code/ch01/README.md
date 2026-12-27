# 1 · 群体遗传与溯祖理论

Population genetics and coalescent theory

[R calculation](example.R) · [RStudio practical](practical.Rmd) · [题目](../../exercises/zh/ch01.md) · [解答](../../solutions/zh/ch01.md) · [Questions](../../exercises/en/ch01.md) · [Solutions](../../solutions/en/ch01.md)

不用随机交配假设，能数出等位基因频率吗？

Can you count alleles without assuming random mating?

<details>
<summary>查看解答 · Show solution</summary>

每个杂合子贡献一个 A。80 个拷贝中有 42 个 A。数完以后，才用随机交配假设预测杂合度 0.49875。实际观察值为 0.45。

Each heterozygote contributes one A. The 80 copies include 42 A copies. Random mating enters the prediction of heterozygosity, 0.49875, after counting. The observed fraction is 0.45.

</details>

[Five drift plots, mating table and moth test](../../figures/scripts/field_notes.R) · [CSV tables](../../figures/data) · [Coalescent pseudocode](coalescent.txt) · [Tree sequences](../../source/zh/lab/tree_sequence_lab.py)

在仓库根目录执行 `Rscript figures/scripts/field_notes.R`。固定随机种子的模拟记录保存在 figures/data。图 1E 保留 107 条轨迹。图 1F 和 1G 各子图显示其中 18 条轨迹，红线使用全部 107 个群体。coalescent.txt 仅说明算法。

Run `Rscript figures/scripts/field_notes.R` at the repository root. The diagram and five simulations are written to source/plates. The moth counts come from the original notes. The drift trajectories are simulated. Panels in 1F and 1G show 18 paths each, with the mean computed over all 107. The coalescent text is pseudocode.

[All chapters · 返回索引](../README.md)
