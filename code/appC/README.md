# Appendix C · 附录 C

The quartet and the eight moss specimens are separate teaching sets. Run the shell files with a POSIX shell. External checks require IQ-TREE 3 with the executable name iqtree3. The optional R examples require ape. Use a fresh output directory if repeating an external fit.

四叶算例和八份虚拟苔藓标本是两套数据。下列命令从仓库根目录出发。可选的外部软件核对需要 IQ-TREE 3，R 算例需要 ape。重复拟合时请使用新的输出目录。

```sh
sh code/appC/moss.sh
sh code/appC/quartet.sh
sh code/appC/fixed.sh
sh code/appC/partition.sh
Rscript code/appC/distances.R
(cd build/moss_run && Rscript ../../code/appC/ages.R)
```

Only the first command is needed for the standard-library Python reference. Check the slow and fast log likelihoods against −367.318707 and −816.821003 with fixed lengths. A refitted proportional model has different free parameters. A four-taxon tree with support labels is supplied as [quartet.nwk](quartet.nwk). [parts.nex](parts.nex) uses one-based, inclusive coordinates.

首行独立运行，只需 Python 标准库。固定枝长时，慢区、快区的对数似然应分别为 −367.318707 和 −816.821003。比例枝长模型重新估计部分参数，拟合值可以不同。带支持度标签的四叶树见 quartet.nwk，区间定义见 parts.nex。
