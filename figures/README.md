# 插图索引 · Figure index

## Added plates · 增补图版

[H.1, P.1–P.2, 1A–1G](../source/plates/README.md) · [R script](scripts/field_notes.R) · [Underlying tables](data)

In the repository root, run `Rscript figures/scripts/field_notes.R` to regenerate 1B–1G. The script writes six PDFs under source/plates and four tables under figures/data. The new 1A–1G labels preserve existing cross-references to Figures 1.1–1.8.

在根目录运行上列 R 程序，生成 1B 至 1G 六幅图和四个数据表。字母编号保留原有图 1.1 至图 1.8 的交叉引用。原始肖像及显微图的出处状态见图版清单。

## Original illustrations · 原有插图

按书中实际出现的章节排序。文件名沿用早期编号，以本表及正文位置为准。标为 TikZ 的插图直接在对应 LaTeX 源文件中绘制。
The chapter number follows the printed text. Historical filenames may use older chapter numbers. Inline diagrams link to the corresponding TikZ source.

| 位置 · Location | 图 · Figure | 绘图源代码 · Source |
|---|---|---|
| [生物学基础](../source/zh/foundations/biology.tex#L22) | TikZ 1 | [LaTeX](../source/zh/foundations/biology.tex#L22) |
| [生物学基础](../source/zh/foundations/biology.tex#L107) | TikZ 2 | [LaTeX](../source/zh/foundations/biology.tex#L107) |
| [数学基础](../source/zh/foundations/mathematics.tex#L282) | TikZ 1 | [LaTeX](../source/zh/foundations/mathematics.tex#L282) |
| [群体遗传与溯祖理论](../source/zh/chapters/ch01.tex#L110) | TikZ 1 | [LaTeX](../source/zh/chapters/ch01.tex#L110) |
| [群体遗传与溯祖理论](../source/zh/chapters/ch01.tex#L270) | TikZ 2 | [LaTeX](../source/zh/chapters/ch01.tex#L270) |
| [群体遗传与溯祖理论](../source/zh/chapters/ch01.tex#L305) | [fig_ch01_01_wf_to_coalescent](../source/zh/figures_pub/fig_ch01_01_wf_to_coalescent.pdf) | [batch1_wfsfs.py](scripts/batch1_wfsfs.py) |
| [群体遗传与溯祖理论](../source/zh/chapters/ch01.tex#L457) | [fig_ch01_02_genealogy_to_sfs](../source/zh/figures_pub/fig_ch01_02_genealogy_to_sfs.pdf) | [batch1_wfsfs.py](scripts/batch1_wfsfs.py) |
| [群体遗传与溯祖理论](../source/zh/chapters/ch01.tex#L509) | [fig_ch01_03_demography_sfs_tajimaD](../source/zh/figures_pub/fig_ch01_03_demography_sfs_tajimaD.pdf) | [batch1_demoils.py](scripts/batch1_demoils.py) |
| [群体遗传与溯祖理论](../source/zh/chapters/ch01.tex#L539) | [fig_ch01_04_structured_coalescent_ils](../source/zh/figures_pub/fig_ch01_04_structured_coalescent_ils.pdf) | [batch1_demoils.py](scripts/batch1_demoils.py) |
| [群体遗传与溯祖理论](../source/zh/chapters/ch01.tex#L693) | TikZ 7 | [LaTeX](../source/zh/chapters/ch01.tex#L693) |
| [群体遗传与溯祖理论](../source/zh/chapters/ch01.tex#L715) | [fig_ch01_05_arg_tree_sequence](../source/zh/figures_pub/fig_ch01_05_arg_tree_sequence.pdf) | [batch1_argglobin.py](scripts/batch1_argglobin.py) |
| [分子序列替换模型](../source/zh/chapters/ch02.tex#L32) | [fig_ch02_01_ortholog_vs_paralog](../source/zh/figures_pub/fig_ch02_01_ortholog_vs_paralog.pdf) | [batch1_argglobin.py](scripts/batch1_argglobin.py) |
| [分子序列替换模型](../source/zh/chapters/ch02.tex#L98) | [fig_ch02_02_nw_alignment_dp](../source/zh/figures_pub/fig_ch02_02_nw_alignment_dp.pdf) | [batch1_dpmodels.py](scripts/batch1_dpmodels.py) |
| [分子序列替换模型](../source/zh/chapters/ch02.tex#L244) | TikZ 3 | [LaTeX](../source/zh/chapters/ch02.tex#L244) |
| [分子序列替换模型](../source/zh/chapters/ch02.tex#L299) | [fig_ch02_03_nucleotide_models_hierarchy](../source/zh/figures_pub/fig_ch02_03_nucleotide_models_hierarchy.pdf) | [batch1_dpmodels.py](scripts/batch1_dpmodels.py) |
| [分子序列替换模型](../source/zh/chapters/ch02.tex#L371) | TikZ 5 | [LaTeX](../source/zh/chapters/ch02.tex#L371) |
| [分子序列替换模型](../source/zh/chapters/ch02.tex#L394) | [fig_ch02_04_gamma_rate_heterogeneity](../source/zh/figures_pub/fig_ch02_04_gamma_rate_heterogeneity.pdf) | [batch1_gammasnp.py](scripts/batch1_gammasnp.py) |
| [分子序列替换模型](../source/zh/chapters/ch02.tex#L437) | TikZ 7 | [LaTeX](../source/zh/chapters/ch02.tex#L437) |
| [分子序列替换模型](../source/zh/chapters/ch02.tex#L600) | [fig_ch02_05_ascertainment_bias_snp](../source/zh/figures_pub/fig_ch02_05_ascertainment_bias_snp.pdf) | [batch1_gammasnp.py](scripts/batch1_gammasnp.py) |
| [系统发育树与祖先重建](../source/zh/chapters/ch03.tex#L30) | TikZ 1 | [LaTeX](../source/zh/chapters/ch03.tex#L30) |
| [系统发育树与祖先重建](../source/zh/chapters/ch03.tex#L67) | [fig_ch03_01_topology_rotation](../source/zh/figures_pub/fig_ch03_01_topology_rotation.pdf) | [all_readtrees.py](scripts/all_readtrees.py) |
| [系统发育树与祖先重建](../source/zh/chapters/ch03.tex#L76) | [fig_ch03_02_mono_para_poly](../source/zh/figures_pub/fig_ch03_02_mono_para_poly.pdf) | [all_readtrees.py](scripts/all_readtrees.py) |
| [系统发育树与祖先重建](../source/zh/chapters/ch03.tex#L167) | TikZ 4 | [LaTeX](../source/zh/chapters/ch03.tex#L167) |
| [系统发育树与祖先重建](../source/zh/chapters/ch03.tex#L204) | [fig_ch03_04_rooting_splits](../source/zh/figures_pub/fig_ch03_04_rooting_splits.pdf) | [all_readtrees.py](scripts/all_readtrees.py) |
| [系统发育树与祖先重建](../source/zh/chapters/ch03.tex#L259) | [fig_ch03_03_branch_length_units](../source/zh/figures_pub/fig_ch03_03_branch_length_units.pdf) | [all_readtrees.py](scripts/all_readtrees.py) |
| [系统发育树与祖先重建](../source/zh/chapters/ch03.tex#L285) | [fig_ch03_05_crown_stem_tmrca](../source/zh/figures_pub/fig_ch03_05_crown_stem_tmrca.pdf) | [all_readtrees.py](scripts/all_readtrees.py) |
| [系统发育树与祖先重建](../source/zh/chapters/ch03.tex#L327) | TikZ 8 | [LaTeX](../source/zh/chapters/ch03.tex#L327) |
| [系统发育树重建算法](../source/zh/chapters/ch04.tex#L55) | [fig_ch04_01_neighbor_joining](../source/zh/figures_pub/fig_ch04_01_neighbor_joining.pdf) | [all_readtrees.py](scripts/all_readtrees.py) |
| [系统发育树重建算法](../source/zh/chapters/ch04.tex#L82) | [fig_ch04_03_fitch_parsimony](../source/zh/figures_pub/fig_ch04_03_fitch_parsimony.pdf) | [all_methodsclock.py](scripts/all_methodsclock.py) |
| [系统发育树重建算法](../source/zh/chapters/ch04.tex#L147) | TikZ 3 | [LaTeX](../source/zh/chapters/ch04.tex#L147) |
| [系统发育树重建算法](../source/zh/chapters/ch04.tex#L251) | TikZ 4 | [LaTeX](../source/zh/chapters/ch04.tex#L251) |
| [系统发育树重建算法](../source/zh/chapters/ch04.tex#L273) | [fig_ch04_02_felsenstein_pruning](../source/zh/figures_pub/fig_ch04_02_felsenstein_pruning.pdf) | [all_readtrees.py](scripts/all_readtrees.py) |
| [系统发育树重建算法](../source/zh/chapters/ch04.tex#L372) | [fig_ch04_04_likelihood_profile](../source/zh/figures_pub/fig_ch04_04_likelihood_profile.pdf) | [all_methodsclock.py](scripts/all_methodsclock.py) |
| [系统发育树重建算法](../source/zh/chapters/ch04.tex#L424) | [fig_ch04_06_bayesian_tree_posterior](../source/zh/figures_pub/fig_ch04_06_bayesian_tree_posterior.pdf) | [all_methodsclock.py](scripts/all_methodsclock.py) |
| [系统发育树重建算法](../source/zh/chapters/ch04.tex#L476) | TikZ 8 | [LaTeX](../source/zh/chapters/ch04.tex#L476) |
| [系统发育树重建算法](../source/zh/chapters/ch04.tex#L522) | [fig_ch04_05_bootstrap_support](../source/zh/figures_pub/fig_ch04_05_bootstrap_support.pdf) | [all_methodsclock.py](scripts/all_methodsclock.py) |
| [分子钟与分歧时间推断](../source/zh/chapters/ch05.tex#L27) | TikZ 1 | [LaTeX](../source/zh/chapters/ch05.tex#L27) |
| [分子钟与分歧时间推断](../source/zh/chapters/ch05.tex#L108) | [fig_ch05_01_rate_time_identifiability](../source/zh/figures_pub/fig_ch05_01_rate_time_identifiability.pdf) | [all_methodsclock.py](scripts/all_methodsclock.py) |
| [分子钟与分歧时间推断](../source/zh/chapters/ch05.tex#L150) | TikZ 3 | [LaTeX](../source/zh/chapters/ch05.tex#L150) |
| [分子钟与分歧时间推断](../source/zh/chapters/ch05.tex#L197) | [fig_ch05_03_tipdating_temporal_signal](../source/zh/figures_pub/fig_ch05_03_tipdating_temporal_signal.pdf) | [all_methodsclock.py](scripts/all_methodsclock.py) |
| [分子钟与分歧时间推断](../source/zh/chapters/ch05.tex#L290) | [fig_ch05_02_strict_relaxed_clock](../source/zh/figures_pub/fig_ch05_02_strict_relaxed_clock.pdf) | [all_methodsclock.py](scripts/all_methodsclock.py) |
| [分子钟与分歧时间推断](../source/zh/chapters/ch05.tex#L340) | TikZ 6 | [LaTeX](../source/zh/chapters/ch05.tex#L340) |
| [分子钟与分歧时间推断](../source/zh/chapters/ch05.tex#L368) | TikZ 7 | [LaTeX](../source/zh/chapters/ch05.tex#L368) |
| [分子钟与分歧时间推断](../source/zh/chapters/ch05.tex#L400) | [fig_ch05_04_fossil_calibration](../source/zh/figures_pub/fig_ch05_04_fossil_calibration.pdf) | [all_clockcodon.py](scripts/all_clockcodon.py) |
| [分子钟与分歧时间推断](../source/zh/chapters/ch05.tex#L429) | TikZ 9 | [LaTeX](../source/zh/chapters/ch05.tex#L429) |
| [分子钟与分歧时间推断](../source/zh/chapters/ch05.tex#L629) | [fig_ch05_05_mcc_node_ages](../source/zh/figures_pub/fig_ch05_05_mcc_node_ages.pdf) | [all_clockcodon.py](scripts/all_clockcodon.py) |
| [密码子模型与选择检验](../source/zh/chapters/ch06.tex#L22) | TikZ 1 | [LaTeX](../source/zh/chapters/ch06.tex#L22) |
| [密码子模型与选择检验](../source/zh/chapters/ch06.tex#L41) | [fig_ch06_01_synonymous_opportunities](../source/zh/figures_pub/fig_ch06_01_synonymous_opportunities.pdf) | [all_clockcodon.py](scripts/all_clockcodon.py) |
| [密码子模型与选择检验](../source/zh/chapters/ch06.tex#L139) | [fig_ch06_02_codon_rate_matrix](../source/zh/figures_pub/fig_ch06_02_codon_rate_matrix.pdf) | [all_clockcodon.py](scripts/all_clockcodon.py) |
| [密码子模型与选择检验](../source/zh/chapters/ch06.tex#L215) | TikZ 4 | [LaTeX](../source/zh/chapters/ch06.tex#L215) |
| [密码子模型与选择检验](../source/zh/chapters/ch06.tex#L303) | [fig_ch06_03_fel_meme](../source/zh/figures_pub/fig_ch06_03_fel_meme.pdf) | [all_clockcodon.py](scripts/all_clockcodon.py) |
| [密码子模型与选择检验](../source/zh/chapters/ch06.tex#L324) | TikZ 6 | [LaTeX](../source/zh/chapters/ch06.tex#L324) |
| [密码子模型与选择检验](../source/zh/chapters/ch06.tex#L344) | [fig_ch06_04_branchsite_relax](../source/zh/figures_pub/fig_ch06_04_branchsite_relax.pdf) | [all_clockcodon.py](scripts/all_clockcodon.py) |
| [密码子模型与选择检验](../source/zh/chapters/ch06.tex#L440) | [fig_ch06_05_multiple_testing_fdr](../source/zh/figures_pub/fig_ch06_05_multiple_testing_fdr.pdf) | [all_clockcodon.py](scripts/all_clockcodon.py) |
| [密码子模型与选择检验](../source/zh/chapters/ch06.tex#L450) | TikZ 9 | [LaTeX](../source/zh/chapters/ch06.tex#L450) |
| [群体分化与比较方法](../source/zh/chapters/ch07.tex#L48) | TikZ 1 | [LaTeX](../source/zh/chapters/ch07.tex#L48) |
| [群体分化与比较方法](../source/zh/chapters/ch07.tex#L175) | TikZ 2 | [LaTeX](../source/zh/chapters/ch07.tex#L175) |
| [群体分化与比较方法](../source/zh/chapters/ch07.tex#L196) | [fig_ch07_01_abba_baba](../source/zh/figures_pub/fig_ch07_01_abba_baba.pdf) | [all_statscompare.py](scripts/all_statscompare.py) |
| [群体分化与比较方法](../source/zh/chapters/ch07.tex#L273) | TikZ 4 | [LaTeX](../source/zh/chapters/ch07.tex#L273) |
| [群体分化与比较方法](../source/zh/chapters/ch07.tex#L293) | [fig_ch07_02_phylo_covariance](../source/zh/figures_pub/fig_ch07_02_phylo_covariance.pdf) | [all_statscompare.py](scripts/all_statscompare.py) |
| [群体分化与比较方法](../source/zh/chapters/ch07.tex#L363) | [fig_ch07_04_phylogenetic_signal](../source/zh/figures_pub/fig_ch07_04_phylogenetic_signal.pdf) | [all_statscompare.py](scripts/all_statscompare.py) |
| [群体分化与比较方法](../source/zh/chapters/ch07.tex#L440) | TikZ 7 | [LaTeX](../source/zh/chapters/ch07.tex#L440) |
| [群体分化与比较方法](../source/zh/chapters/ch07.tex#L455) | [fig_ch07_03_pgls_residuals](../source/zh/figures_pub/fig_ch07_03_pgls_residuals.pdf) | [all_statscompare.py](scripts/all_statscompare.py) |
| [群体分化与比较方法](../source/zh/chapters/ch07.tex#L561) | TikZ 9 | [LaTeX](../source/zh/chapters/ch07.tex#L561) |
| [群体分化与比较方法](../source/zh/chapters/ch07.tex#L692) | TikZ 10 | [LaTeX](../source/zh/chapters/ch07.tex#L692) |
| [群体分化与比较方法](../source/zh/chapters/ch07.tex#L1056) | TikZ 11 | [LaTeX](../source/zh/chapters/ch07.tex#L1056) |
| [树空间度量与物种树](../source/zh/chapters/ch08.tex#L41) | TikZ 1 | [LaTeX](../source/zh/chapters/ch08.tex#L41) |
| [树空间度量与物种树](../source/zh/chapters/ch08.tex#L84) | [fig_ch08_01_rf_tree_distance](../source/zh/figures_pub/fig_ch08_01_rf_tree_distance.pdf) | [all_statscompare.py](scripts/all_statscompare.py) |
| [树空间度量与物种树](../source/zh/chapters/ch08.tex#L180) | [fig_ch08_02_quartet_discordance](../source/zh/figures_pub/fig_ch08_02_quartet_discordance.pdf) | [all_statscompare.py](scripts/all_statscompare.py) |
| [树空间度量与物种树](../source/zh/chapters/ch08.tex#L217) | [fig_ch08_03_branchscore_distance](../source/zh/figures_pub/fig_ch08_03_branchscore_distance.pdf) | [all_statscompare.py](scripts/all_statscompare.py) |
| [树空间度量与物种树](../source/zh/chapters/ch08.tex#L233) | TikZ 5 | [LaTeX](../source/zh/chapters/ch08.tex#L233) |
| [树空间度量与物种树](../source/zh/chapters/ch08.tex#L254) | TikZ 6 | [LaTeX](../source/zh/chapters/ch08.tex#L254) |
| [树空间度量与物种树](../source/zh/chapters/ch08.tex#L423) | TikZ 7 | [LaTeX](../source/zh/chapters/ch08.tex#L423) |
| [树空间度量与物种树](../source/zh/chapters/ch08.tex#L444) | [fig_ch08_04_tanglegram_rotation](../source/zh/figures_pub/fig_ch08_04_tanglegram_rotation.pdf) | [all_diversity.py](scripts/all_diversity.py) |
| [树空间度量与物种树](../source/zh/chapters/ch08.tex#L540) | [fig_ch08_05_phylogenetic_network](../source/zh/figures_pub/fig_ch08_05_phylogenetic_network.pdf) | [fig_phylo_network.py](scripts/fig_phylo_network.py) |
| [树空间度量与物种树](../source/zh/chapters/ch08.tex#L638) | TikZ 10 | [LaTeX](../source/zh/chapters/ch08.tex#L638) |
| [生灭过程与系统发育多样性](../source/zh/chapters/ch09.tex#L18) | [fig_ch09_01_ltt_lineage_time](../source/zh/figures_pub/fig_ch09_01_ltt_lineage_time.pdf) | [all_diversity.py](scripts/all_diversity.py) |
| [生灭过程与系统发育多样性](../source/zh/chapters/ch09.tex#L151) | TikZ 2 | [LaTeX](../source/zh/chapters/ch09.tex#L151) |
| [生灭过程与系统发育多样性](../source/zh/chapters/ch09.tex#L237) | TikZ 3 | [LaTeX](../source/zh/chapters/ch09.tex#L237) |
| [生灭过程与系统发育多样性](../source/zh/chapters/ch09.tex#L314) | [fig_ch09_03_sampling_diversification](../source/zh/figures_pub/fig_ch09_03_sampling_diversification.pdf) | [all_diversity.py](scripts/all_diversity.py) |
| [生灭过程与系统发育多样性](../source/zh/chapters/ch09.tex#L362) | [fig_ch09_02_tree_balance](../source/zh/figures_pub/fig_ch09_02_tree_balance.pdf) | [all_diversity.py](scripts/all_diversity.py) |
| [生灭过程与系统发育多样性](../source/zh/chapters/ch09.tex#L469) | [fig_ch09_04_lbi_lineage_frequency](../source/zh/figures_pub/fig_ch09_04_lbi_lineage_frequency.pdf) | [all_diversity.py](scripts/all_diversity.py) |
| [生灭过程与系统发育多样性](../source/zh/chapters/ch09.tex#L557) | TikZ 7 | [LaTeX](../source/zh/chapters/ch09.tex#L557) |
| [生灭过程与系统发育多样性](../source/zh/chapters/ch09.tex#L734) | TikZ 8 | [LaTeX](../source/zh/chapters/ch09.tex#L734) |
| [机器学习系统发育推断](../source/zh/chapters/ch10.tex#L63) | [fig_ch10_01_ml_tree_representation](../source/zh/figures_pub/fig_ch10_01_ml_tree_representation.pdf) | [all_diversity.py](scripts/all_diversity.py) |
| [机器学习系统发育推断](../source/zh/chapters/ch10.tex#L139) | TikZ 2 | [LaTeX](../source/zh/chapters/ch10.tex#L139) |
| [机器学习系统发育推断](../source/zh/chapters/ch10.tex#L177) | TikZ 3 | [LaTeX](../source/zh/chapters/ch10.tex#L177) |
| [机器学习系统发育推断](../source/zh/chapters/ch10.tex#L340) | [fig_ch10_02_phylo_leakage](../source/zh/figures_pub/fig_ch10_02_phylo_leakage.pdf) | [all_ai_epi.py](scripts/all_ai_epi.py) |
| [机器学习系统发育推断](../source/zh/chapters/ch10.tex#L386) | TikZ 5 | [LaTeX](../source/zh/chapters/ch10.tex#L386) |
| [机器学习系统发育推断](../source/zh/chapters/ch10.tex#L483) | [fig_ch10_03_ai_tree_calibration](../source/zh/figures_pub/fig_ch10_03_ai_tree_calibration.pdf) | [all_ai_epi.py](scripts/all_ai_epi.py) |
| [机器学习系统发育推断](../source/zh/chapters/ch10.tex#L529) | [fig_ch10_04_masked_alignment_model](../source/zh/figures_pub/fig_ch10_04_masked_alignment_model.pdf) | [all_ai_epi.py](scripts/all_ai_epi.py) |
| [病原体分子进化总论](../source/zh/chapters/ch11.tex#L13) | [fig_ch11_p2_01_mutation_genome_space](../source/zh/figures_pub/fig_ch11_p2_01_mutation_genome_space.pdf) | [part_two.py](scripts/part_two.py) |
| [病原体系统发育动力学与演化分析方法](../source/zh/chapters/ch12.tex#L55) | [fig_ch11_01_surveillance_sampling_bias](../source/zh/figures_pub/fig_ch11_01_surveillance_sampling_bias.pdf) | [all_ai_epi.py](scripts/all_ai_epi.py) |
| [病原体系统发育动力学与演化分析方法](../source/zh/chapters/ch12.tex#L68) | TikZ 2 | [LaTeX](../source/zh/chapters/ch12.tex#L68) |
| [病原体系统发育动力学与演化分析方法](../source/zh/chapters/ch12.tex#L110) | [fig_ch11_03_genomic_surveillance_uncertainty](../source/zh/figures_pub/fig_ch11_03_genomic_surveillance_uncertainty.pdf) | [all_ai_epi.py](scripts/all_ai_epi.py) |
| [病原体系统发育动力学与演化分析方法](../source/zh/chapters/ch12.tex#L230) | TikZ 4 | [LaTeX](../source/zh/chapters/ch12.tex#L230) |
| [病原体系统发育动力学与演化分析方法](../source/zh/chapters/ch12.tex#L256) | [fig_ch11_02_tree_vs_transmission](../source/zh/figures_pub/fig_ch11_02_tree_vs_transmission.pdf) | [all_ai_epi.py](scripts/all_ai_epi.py) |
| [病毒分子演化、准种理论与古病毒学](../source/zh/chapters/ch13.tex#L53) | [fig_ch13_p2_01_quasispecies_flattest](../source/zh/figures_pub/fig_ch13_p2_01_quasispecies_flattest.pdf) | [part_two.py](scripts/part_two.py) |
| [病毒基因重配与同源重组的系统发育证据](../source/zh/chapters/ch14.tex#L48) | [fig_ch14_reassort_02_coalre_arg_methods](../source/zh/figures_pub/fig_ch14_reassort_02_coalre_arg_methods.pdf) | [part_two.py](scripts/part_two.py) |
| [病毒蛋白质演化、适应度景观与模型解释](../source/zh/chapters/ch15.tex#L42) | TikZ 1 | [LaTeX](../source/zh/chapters/ch15.tex#L42) |
| [病毒演化案例与历史证据的解释](../source/zh/chapters/ch16.tex#L48) | [fig_ch14_p2_02_mpox_apobec3_clock](../source/zh/figures_pub/fig_ch14_p2_02_mpox_apobec3_clock.pdf) | [part_two.py](scripts/part_two.py) |
| [病毒演化案例与历史证据的解释](../source/zh/chapters/ch16.tex#L60) | [fig_ch14_p2_03_ebola_em_latency](../source/zh/figures_pub/fig_ch14_p2_03_ebola_em_latency.pdf) | [part_two.py](scripts/part_two.py) |
| [细菌分子进化、标记分辨率与结核分枝杆菌历史](../source/zh/chapters/ch17.tex#L50) | [fig_ch15_p2_01_rRNA_ITS_MLST_markers](../source/zh/figures_pub/fig_ch15_p2_01_rRNA_ITS_MLST_markers.pdf) | [part_two.py](scripts/part_two.py) |
| [病毒组学、宏转录组与深层演化证据](../source/zh/chapters/ch18.tex#L51) | [fig_ch16_p2_01_viromics_lucaprot_hvt](../source/zh/figures_pub/fig_ch16_p2_01_viromics_lucaprot_hvt.pdf) | [part_two.py](scripts/part_two.py) |
| [病毒组学、宏转录组与深层演化证据](../source/zh/chapters/ch18.tex#L75) | TikZ 2 | [LaTeX](../source/zh/chapters/ch18.tex#L75) |
| [综合习题与解答](../source/zh/foundations/exercises.tex#L58) | TikZ 1 | [LaTeX](../source/zh/foundations/exercises.tex#L58) |

## English edition

The 106 [print figures](../source/en/figures) follow the order of appearance in the textbook. They include 48 standalone PDF renderings of diagrams adapted from inline TikZ in the Chinese chapter files. For the other 58 figures, run `python tools/english_figures.py` from the repository root with the same dependencies as the original illustrations. The script uses [English labels](english-labels.json) and writes to `build/figures/translated`. Files in the book remain unchanged.

[Supplementary English plots](../source/en/plots) · [english.py](scripts/english.py)

## Reproduction · 复现

Use Python 3.10 or later. Install the packages in the root requirements file. Run `python tools/figures.py` from the repository root. Outputs go to `build/figures/`. For Chinese labels use Noto Sans CJK SC or a supported CJK font. The scripts reconstruct textbook illustrations from examples, including simulated values. They are not clinical records. The micrograph in the historical illustration for Chapter 16 is a supplied image from the original book materials. No separate license for that image is asserted here.

在仓库根目录执行 `python tools/figures.py`，结果写入 `build/figures/`。中文图需要安装可用的中文字体，推荐 Noto Sans CJK SC。示意图含模拟值，不能当作原始观测数据使用。第 16 章电镜图沿用原稿附件，未另行授予该图许可。

## Standalone figure crosswalk

| English | Original plot |
|---|---|
| [fig007](../source/en/figures/fig007.pdf) | [fig_ch01_01_wf_to_coalescent](../source/zh/figures_pub/fig_ch01_01_wf_to_coalescent.pdf) |
| [fig008](../source/en/figures/fig008.pdf) | [fig_ch01_02_genealogy_to_sfs](../source/zh/figures_pub/fig_ch01_02_genealogy_to_sfs.pdf) |
| [fig009](../source/en/figures/fig009.pdf) | [fig_ch01_03_demography_sfs_tajimaD](../source/zh/figures_pub/fig_ch01_03_demography_sfs_tajimaD.pdf) |
| [fig010](../source/en/figures/fig010.pdf) | [fig_ch01_04_structured_coalescent_ils](../source/zh/figures_pub/fig_ch01_04_structured_coalescent_ils.pdf) |
| [fig011](../source/en/figures/fig011.pdf) | [fig_ch01_05_arg_tree_sequence](../source/zh/figures_pub/fig_ch01_05_arg_tree_sequence.pdf) |
| [fig015](../source/en/figures/fig015.pdf) | [fig_ch02_01_ortholog_vs_paralog](../source/zh/figures_pub/fig_ch02_01_ortholog_vs_paralog.pdf) |
| [fig016](../source/en/figures/fig016.pdf) | [fig_ch02_02_nw_alignment_dp](../source/zh/figures_pub/fig_ch02_02_nw_alignment_dp.pdf) |
| [fig017](../source/en/figures/fig017.pdf) | [fig_ch02_03_nucleotide_models_hierarchy](../source/zh/figures_pub/fig_ch02_03_nucleotide_models_hierarchy.pdf) |
| [fig018](../source/en/figures/fig018.pdf) | [fig_ch02_04_gamma_rate_heterogeneity](../source/zh/figures_pub/fig_ch02_04_gamma_rate_heterogeneity.pdf) |
| [fig019](../source/en/figures/fig019.pdf) | [fig_ch02_05_ascertainment_bias_snp](../source/zh/figures_pub/fig_ch02_05_ascertainment_bias_snp.pdf) |
| [fig023](../source/en/figures/fig023.pdf) | [fig_ch03_01_topology_rotation](../source/zh/figures_pub/fig_ch03_01_topology_rotation.pdf) |
| [fig024](../source/en/figures/fig024.pdf) | [fig_ch03_02_mono_para_poly](../source/zh/figures_pub/fig_ch03_02_mono_para_poly.pdf) |
| [fig025](../source/en/figures/fig025.pdf) | [fig_ch03_04_rooting_splits](../source/zh/figures_pub/fig_ch03_04_rooting_splits.pdf) |
| [fig026](../source/en/figures/fig026.pdf) | [fig_ch03_03_branch_length_units](../source/zh/figures_pub/fig_ch03_03_branch_length_units.pdf) |
| [fig027](../source/en/figures/fig027.pdf) | [fig_ch03_05_crown_stem_tmrca](../source/zh/figures_pub/fig_ch03_05_crown_stem_tmrca.pdf) |
| [fig031](../source/en/figures/fig031.pdf) | [fig_ch04_01_neighbor_joining](../source/zh/figures_pub/fig_ch04_01_neighbor_joining.pdf) |
| [fig032](../source/en/figures/fig032.pdf) | [fig_ch04_03_fitch_parsimony](../source/zh/figures_pub/fig_ch04_03_fitch_parsimony.pdf) |
| [fig033](../source/en/figures/fig033.pdf) | [fig_ch04_02_felsenstein_pruning](../source/zh/figures_pub/fig_ch04_02_felsenstein_pruning.pdf) |
| [fig034](../source/en/figures/fig034.pdf) | [fig_ch04_04_likelihood_profile](../source/zh/figures_pub/fig_ch04_04_likelihood_profile.pdf) |
| [fig035](../source/en/figures/fig035.pdf) | [fig_ch04_06_bayesian_tree_posterior](../source/zh/figures_pub/fig_ch04_06_bayesian_tree_posterior.pdf) |
| [fig036](../source/en/figures/fig036.pdf) | [fig_ch04_05_bootstrap_support](../source/zh/figures_pub/fig_ch04_05_bootstrap_support.pdf) |
| [fig042](../source/en/figures/fig042.pdf) | [fig_ch05_01_rate_time_identifiability](../source/zh/figures_pub/fig_ch05_01_rate_time_identifiability.pdf) |
| [fig043](../source/en/figures/fig043.pdf) | [fig_ch05_03_tipdating_temporal_signal](../source/zh/figures_pub/fig_ch05_03_tipdating_temporal_signal.pdf) |
| [fig044](../source/en/figures/fig044.pdf) | [fig_ch05_02_strict_relaxed_clock](../source/zh/figures_pub/fig_ch05_02_strict_relaxed_clock.pdf) |
| [fig045](../source/en/figures/fig045.pdf) | [fig_ch05_04_fossil_calibration](../source/zh/figures_pub/fig_ch05_04_fossil_calibration.pdf) |
| [fig046](../source/en/figures/fig046.pdf) | [fig_ch05_05_mcc_node_ages](../source/zh/figures_pub/fig_ch05_05_mcc_node_ages.pdf) |
| [fig051](../source/en/figures/fig051.pdf) | [fig_ch06_01_synonymous_opportunities](../source/zh/figures_pub/fig_ch06_01_synonymous_opportunities.pdf) |
| [fig052](../source/en/figures/fig052.pdf) | [fig_ch06_02_codon_rate_matrix](../source/zh/figures_pub/fig_ch06_02_codon_rate_matrix.pdf) |
| [fig053](../source/en/figures/fig053.pdf) | [fig_ch06_03_fel_meme](../source/zh/figures_pub/fig_ch06_03_fel_meme.pdf) |
| [fig054](../source/en/figures/fig054.pdf) | [fig_ch06_04_branchsite_relax](../source/zh/figures_pub/fig_ch06_04_branchsite_relax.pdf) |
| [fig055](../source/en/figures/fig055.pdf) | [fig_ch06_05_multiple_testing_fdr](../source/zh/figures_pub/fig_ch06_05_multiple_testing_fdr.pdf) |
| [fig063](../source/en/figures/fig063.pdf) | [fig_ch07_01_abba_baba](../source/zh/figures_pub/fig_ch07_01_abba_baba.pdf) |
| [fig064](../source/en/figures/fig064.pdf) | [fig_ch07_02_phylo_covariance](../source/zh/figures_pub/fig_ch07_02_phylo_covariance.pdf) |
| [fig065](../source/en/figures/fig065.pdf) | [fig_ch07_04_phylogenetic_signal](../source/zh/figures_pub/fig_ch07_04_phylogenetic_signal.pdf) |
| [fig066](../source/en/figures/fig066.pdf) | [fig_ch07_03_pgls_residuals](../source/zh/figures_pub/fig_ch07_03_pgls_residuals.pdf) |
| [fig072](../source/en/figures/fig072.pdf) | [fig_ch08_01_rf_tree_distance](../source/zh/figures_pub/fig_ch08_01_rf_tree_distance.pdf) |
| [fig073](../source/en/figures/fig073.pdf) | [fig_ch08_02_quartet_discordance](../source/zh/figures_pub/fig_ch08_02_quartet_discordance.pdf) |
| [fig074](../source/en/figures/fig074.pdf) | [fig_ch08_03_branchscore_distance](../source/zh/figures_pub/fig_ch08_03_branchscore_distance.pdf) |
| [fig075](../source/en/figures/fig075.pdf) | [fig_ch08_04_tanglegram_rotation](../source/zh/figures_pub/fig_ch08_04_tanglegram_rotation.pdf) |
| [fig076](../source/en/figures/fig076.pdf) | [fig_ch08_05_phylogenetic_network](../source/zh/figures_pub/fig_ch08_05_phylogenetic_network.pdf) |
| [fig081](../source/en/figures/fig081.pdf) | [fig_ch09_01_ltt_lineage_time](../source/zh/figures_pub/fig_ch09_01_ltt_lineage_time.pdf) |
| [fig082](../source/en/figures/fig082.pdf) | [fig_ch09_03_sampling_diversification](../source/zh/figures_pub/fig_ch09_03_sampling_diversification.pdf) |
| [fig083](../source/en/figures/fig083.pdf) | [fig_ch09_02_tree_balance](../source/zh/figures_pub/fig_ch09_02_tree_balance.pdf) |
| [fig084](../source/en/figures/fig084.pdf) | [fig_ch09_04_lbi_lineage_frequency](../source/zh/figures_pub/fig_ch09_04_lbi_lineage_frequency.pdf) |
| [fig088](../source/en/figures/fig088.pdf) | [fig_ch10_01_ml_tree_representation](../source/zh/figures_pub/fig_ch10_01_ml_tree_representation.pdf) |
| [fig089](../source/en/figures/fig089.pdf) | [fig_ch10_02_phylo_leakage](../source/zh/figures_pub/fig_ch10_02_phylo_leakage.pdf) |
| [fig090](../source/en/figures/fig090.pdf) | [fig_ch10_03_ai_tree_calibration](../source/zh/figures_pub/fig_ch10_03_ai_tree_calibration.pdf) |
| [fig091](../source/en/figures/fig091.pdf) | [fig_ch10_04_masked_alignment_model](../source/zh/figures_pub/fig_ch10_04_masked_alignment_model.pdf) |
| [fig092](../source/en/figures/fig092.pdf) | [fig_ch11_p2_01_mutation_genome_space](../source/zh/figures_pub/fig_ch11_p2_01_mutation_genome_space.pdf) |
| [fig095](../source/en/figures/fig095.pdf) | [fig_ch11_01_surveillance_sampling_bias](../source/zh/figures_pub/fig_ch11_01_surveillance_sampling_bias.pdf) |
| [fig096](../source/en/figures/fig096.pdf) | [fig_ch11_03_genomic_surveillance_uncertainty](../source/zh/figures_pub/fig_ch11_03_genomic_surveillance_uncertainty.pdf) |
| [fig097](../source/en/figures/fig097.pdf) | [fig_ch11_02_tree_vs_transmission](../source/zh/figures_pub/fig_ch11_02_tree_vs_transmission.pdf) |
| [fig098](../source/en/figures/fig098.pdf) | [fig_ch13_p2_01_quasispecies_flattest](../source/zh/figures_pub/fig_ch13_p2_01_quasispecies_flattest.pdf) |
| [fig099](../source/en/figures/fig099.pdf) | [fig_ch14_reassort_02_coalre_arg_methods](../source/zh/figures_pub/fig_ch14_reassort_02_coalre_arg_methods.pdf) |
| [fig101](../source/en/figures/fig101.pdf) | [fig_ch14_p2_02_mpox_apobec3_clock](../source/zh/figures_pub/fig_ch14_p2_02_mpox_apobec3_clock.pdf) |
| [fig102](../source/en/figures/fig102.pdf) | [fig_ch14_p2_03_ebola_em_latency](../source/zh/figures_pub/fig_ch14_p2_03_ebola_em_latency.pdf) |
| [fig103](../source/en/figures/fig103.pdf) | [fig_ch15_p2_01_rRNA_ITS_MLST_markers](../source/zh/figures_pub/fig_ch15_p2_01_rRNA_ITS_MLST_markers.pdf) |
| [fig105](../source/en/figures/fig105.pdf) | [fig_ch16_p2_01_viromics_lucaprot_hvt](../source/zh/figures_pub/fig_ch16_p2_01_viromics_lucaprot_hvt.pdf) |
