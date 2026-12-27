# 10 · 机器学习系统发育推断

Machine learning for phylogenetics

[R calculation](example.R) · [RStudio practical](practical.Rmd) · [题目](../../exercises/zh/ch10.md) · [解答](../../solutions/zh/ch10.md) · [Questions](../../exercises/en/ch10.md) · [Solutions](../../solutions/en/ch10.md)

哪组预测的平均对数损失较小？

Which forecast gives the smaller mean log loss?

<details>
<summary>查看解答 · Show solution</summary>

B 的损失约为 1.0601，A 约为 2.6542。A 给第二个实际结果的概率仅为 0.005，抵消了第一项的优势。

B has loss 1.0601 against 2.6542 for A. A probability of 0.005 assigned to the second observed outcome more than offsets the first success.

</details>



[All chapters · 返回索引](../README.md)
