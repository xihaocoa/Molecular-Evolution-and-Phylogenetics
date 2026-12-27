"""Reproduce the seven additional static plates retained in the revised edition."""
from pathlib import Path
import numpy as np
import pub_fig as pf
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Rectangle
from PIL import Image
P = pf.PALETTE

def save_to_book(fig, stem):
    pf.save_pub_fig(fig, stem)
    plt.close(fig)

def fig_reassort_02():
    """Ancestral Reassortment Graph (CoalRe / TreeKnit) backward process & RIPPLES pandemic-scale MAT parsimony scan."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4))

    # Panel (a): Explicit time-calibrated Ancestral Reassortment Graph (ARG / CoalRe)
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 6.8)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.spines["bottom"].set_visible(False)
    ax1.set_xticks([])
    ax1.set_yticks([0.8, 2.4, 4.2, 6.0])
    ax1.set_yticklabels(["采样时刻 $t_0$", "溯祖节点 $t_1$", "重配分裂 $t_R$", "共同祖先 $t_{\\mathrm{root}}$"], fontsize=8.3)
    ax1.set_ylabel("逆向回溯时间轴（CoalRe 联合溯祖-重配过程）")
    ax1.set_title("(a) 显式祖先重配网络（ARG：CoalRe / TreeKnit）")

    # Tips at y=0.8: Tip A (x=2.0), Tip R (reassortant, x=5.0), Tip B (x=8.0)
    tips_x = [(2.0, "毒株 A\n{HA, PB2}"), (5.0, "重配株 R\n{HA, PB2}"), (8.0, "毒株 B\n{HA, PB2}")]
    for tx, tlb in tips_x:
        ax1.scatter([tx], [0.8], s=55, color=P["Ink"], zorder=6)
        ax1.text(tx, 0.25, tlb, ha="center", fontsize=8.0, fontweight="bold")

    # Reassortment node at (5.0, 2.6): backward in time, R splits into left parent carrying {HA} and right parent carrying {PB2}!
    ax1.scatter([5.0], [2.6], s=95, marker="D", color=P["Gold"], edgecolors=P["Ink"], lw=1.2, zorder=7)
    ax1.text(5.28, 2.25, "重配分裂节点\n速率 $\\rho(1 - 2^{1-|\\mathcal{S}|})$", ha="left", fontsize=7.5, color=P["Copper"], fontweight="bold")

    # Up to y=2.6 from Tip R: carries both HA (Teal) and PB2 (Copper) side by side
    ax1.plot([4.93, 4.93], [0.8, 2.6], color=P["Teal"], lw=2.3)
    ax1.plot([5.07, 5.07], [0.8, 2.6], color=P["Copper"], lw=2.3)

    # Tip A goes up to coalescent node C1 at (3.2, 4.3)
    ax1.plot([1.93, 3.13], [0.8, 4.3], color=P["Teal"], lw=2.3)
    ax1.plot([2.07, 3.27], [0.8, 4.3], color=P["Copper"], lw=2.0, ls=":")
    # Left parent of R carries ONLY HA (Teal) to C1 (3.2, 4.3)
    ax1.plot([4.95, 3.20], [2.6, 4.3], color=P["Teal"], lw=2.3)
    ax1.text(3.75, 3.22, "仅携带 {HA}", fontsize=7.7, color=P["Teal"], fontweight="bold", rotation=-42)

    # Tip B goes up to coalescent node C2 at (6.8, 4.0)
    ax1.plot([7.93, 6.73], [0.8, 4.0], color=P["Teal"], lw=2.0, ls=":")
    ax1.plot([8.07, 6.87], [0.8, 4.0], color=P["Copper"], lw=2.3)
    # Right parent of R carries ONLY PB2 (Copper) to C2 (6.8, 4.0)
    ax1.plot([5.05, 6.80], [2.6, 4.0], color=P["Copper"], lw=2.3)
    ax1.text(5.85, 3.05, "仅携带 {PB2}", fontsize=7.7, color=P["Copper"], fontweight="bold", rotation=36)

    # Coalescent nodes C1, C2 merge at Root (5.0, 6.0)
    ax1.scatter([3.2, 6.8, 5.0], [4.3, 4.0, 6.0], s=60, color=P["Teal"], edgecolors=P["Ink"], zorder=6)
    ax1.plot([3.15, 4.95], [4.3, 6.0], color=P["Teal"], lw=2.3)
    ax1.plot([3.25, 4.98], [4.3, 6.0], color=P["Copper"], lw=2.0, ls=":")
    ax1.plot([6.85, 5.05], [4.0, 6.0], color=P["Copper"], lw=2.3)
    ax1.plot([6.75, 5.02], [4.0, 6.0], color=P["Teal"], lw=2.0, ls=":")

    ax1.text(1.5, 5.5, "实线青：嵌入的 HA 节段树\n实线铜：嵌入的 PB2 节段树\n溯祖率：$\\binom{k}{2} / N_e(t)$",
             fontsize=7.8, bbox=dict(boxstyle="round,pad=0.28", facecolor=P["Mist"], edgecolor=P["Teal"], lw=0.8))

    # Panel (b): RIPPLES pandemic-scale parsimony improvement scan across genome coordinates
    x_kb = np.linspace(0, 30, 300)
    # Single-parent placement costs 18 mutations total; chimeric placement (Donor 1 on [0, 22.8], Donor 2 on [22.8, 25.4], Donor 1 on [25.4, 30]) drops cost to 3!
    p_single = np.full_like(x_kb, 18.0)
    # Cumulative parsimony cost for candidate breakpoint intervals centered around Spike RBD (22.5-25.2 kb)
    p_recomb = 18.0 - 15.0 * np.exp(-0.5 * ((x_kb - 23.6) / 1.45) ** 2)
    p_null_99 = np.full_like(x_kb, 14.0)  # Delta P >= 4 threshold

    ax2.plot(x_kb, p_single, color=P["Muted"], ls="--", lw=1.6, label="单一亲本放置总简约步数 ($P_{\\mathrm{single}} = 18$)")
    ax2.plot(x_kb, p_null_99, color=P["Gold"], ls="-.", lw=1.3, label="随机同塑零分布显著性阈值 ($\\Delta P \\geq 4$)")
    ax2.plot(x_kb, p_recomb, color=P["Copper"], lw=2.2, label="双亲本嵌合放置总简约步数 $P_{\\mathrm{recomb}}(b)$")
    ax2.fill_between(x_kb, p_recomb, p_single, where=(p_recomb < 14.0), color=P["Copper"], alpha=0.15)

    ax2.scatter([23.6], [3.0], color=P["Copper"], s=55, zorder=6)
    ax2.annotate("最优重组断点区间 (刺突基因区)\n简约步数骤降 $\\Delta P = 18 - 3 = 15$\n(Turakhia et al., 2022 RIPPLES)",
                 xy=(23.6, 3.2), xytext=(7.5, 6.2),
                 arrowprops=dict(arrowstyle="->", color=P["Copper"], lw=1.5),
                 fontsize=8.1, color=P["Copper"], fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.28", facecolor=P["WarmMist"], edgecolor=P["Copper"], lw=0.8))

    ax2.set_xlim(0, 30)
    ax2.set_ylim(0, 22.5)
    ax2.set_xlabel("病毒基因组候选重组断点坐标（kb）")
    ax2.set_ylabel("突变注释树（MAT）放置所需简约突变数")
    ax2.set_title("(b) 百万基因组尺度突变注释树重组扫描（RIPPLES）")
    ax2.legend(loc="lower left", fontsize=7.8)
    ax2.grid(True)

    save_to_book(fig, "fig_ch14_reassort_02_coalre_arg_methods")

def fig_ch11_01():
    """Drake inverse law & pathogen evolutionary parameter space."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.4))

    # Panel (a): log10(L) vs log10(mu)
    Lx = np.logspace(2.3, 7.0, 200)
    ax1.plot(Lx, 1.0 / Lx, color=P["Copper"], ls="--", lw=1.6, label=r"RNA 误差阈值区 ($U = \mu L \approx 1$)")
    ax1.plot(Lx, 0.0034 / Lx, color=P["Teal"], ls="-.", lw=1.6, label=r"DNA 微生物 Drake 定律 ($U \approx 0.0034$)")
    ax1.fill_between(Lx, 0.3 / Lx, 2.5 / Lx, color=P["Copper"], alpha=0.08)
    ax1.fill_between(Lx, 0.0012 / Lx, 0.009 / Lx, color=P["Teal"], alpha=0.08)

    pts = [
        ("类病毒 (ASBVd)", 247, 2.5e-3, P["Gold"], "o", (8, 4)),
        ("噬菌体 Qβ", 4.2e3, 1.4e-3, P["Copper"], "o", (6, 4)),
        ("流感病毒 / VSV", 1.35e4, 1.2e-4, P["Copper"], "o", (6, 5)),
        ("脊髓灰质炎病毒", 7.5e3, 1.0e-4, P["Copper"], "o", (-68, -13)),
        ("HIV-1 (逆转录)", 9.7e3, 2.4e-5, P["Gold"], "s", (6, -10)),
        ("SARS-CoV-2 (ExoN校正)", 2.99e4, 1.3e-6, P["Steel"], "D", (6, 4)),
        ("噬菌体 φX174 (ssDNA)", 5.4e3, 1.0e-6, P["Steel"], "^", (-55, -16)),
        ("单纯疱疹病毒 HSV-1", 1.52e5, 1.8e-8, P["Teal"], "v", (6, 5)),
        ("猴痘病毒 (基线复制)", 1.97e5, 1.2e-8, P["Teal"], "v", (6, -11)),
        ("大肠杆菌 E. coli", 4.6e6, 5.4e-10, P["Ink"], "P", (-52, 7)),
        ("结核分枝杆菌 MTBC", 4.41e6, 2.1e-10, P["Ink"], "P", (-58, -13)),
    ]
    for name, L, mu, col, mk, off in pts:
        ax1.scatter([L], [mu], color=col, marker=mk, s=52, zorder=5, edgecolors="white", linewidths=0.6)
        ax1.annotate(name, (L, mu), xytext=off, textcoords="offset points", fontsize=8.3, color=P["Ink"])

    ax1.set_xscale("log")
    ax1.set_yscale("log")
    ax1.set_xlim(150, 1.5e7)
    ax1.set_ylim(8e-11, 1e-2)
    ax1.set_xlabel("基因组大小 $L$（核苷酸或碱基对数）")
    ax1.set_ylabel("每碱基每次复制突变率 $\\mu$（s/n/c）")
    ax1.set_title("(a) 病原体基因组大小与复制突变率反比相空间")
    ax1.legend(loc="lower left", fontsize=8.2)
    ax1.grid(True, which="major")

    # Panel (b): Evolutionary substitution rate ranges (subs/site/year)
    groups = [
        "结核分枝杆菌\n(MTBC 严格克隆)",
        "双链 DNA 病毒\n(疱疹/乳头瘤病毒)",
        "猴痘病毒 MPXV\n(APOBEC3 编辑期)",
        "冠状病毒\n(含 ExoN 外切校正)",
        "单链 DNA 病毒\n(犬细小病毒 CPV-2)",
        "RNA 病毒\n(流感 / HIV-1 / 登革)",
    ]
    lows = [1e-8, 3e-9, 4e-5, 4e-4, 8e-5, 3e-4]
    highs = [1.5e-7, 5e-8, 1.5e-4, 1.5e-3, 4e-4, 8e-3]
    cols = [P["Ink"], P["Teal"], P["Gold"], P["Steel"], P["Steel"], P["Copper"]]

    y = np.arange(len(groups))
    for i, (lo, hi, c) in enumerate(zip(lows, highs, cols)):
        ax2.plot([lo, hi], [i, i], color=c, lw=7, solid_capstyle="round", alpha=0.85)
        gm = np.sqrt(lo * hi)
        ax2.scatter([gm], [i], color="white", edgecolors=c, s=36, zorder=5, lw=1.5)

    ax2.set_xscale("log")
    ax2.set_xlim(1e-9, 3e-2)
    ax2.set_yticks(y)
    ax2.set_yticklabels(groups, fontsize=8.6)
    ax2.set_xlabel("长期群体核苷酸替换速率 $r$（替换/位点/年）")
    ax2.set_title("(b) 不同类别病原体的分子钟替换速率跨度")
    ax2.grid(True, axis="x")

    save_to_book(fig, "fig_ch11_p2_01_mutation_genome_space")

def fig_ch13_01():
    """Quasispecies survival of the flattest & stamping-machine vs geometric replication."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.3))

    U = np.linspace(0.0, 2.6, 300)
    # Sharp peak: W0 = 1.8, steep mutational sensitivity alpha_s = 0.85 -> W_bar = 1.8 * exp(-0.85 * U)
    W_sharp = 1.85 * np.exp(-0.82 * U)
    # Flat peak: W0 = 1.32, buffered sensitivity alpha_f = 0.34 -> W_bar = 1.32 * exp(-0.34 * U)
    W_flat = 1.32 * np.exp(-0.34 * U)
    # Crossover at 1.85*exp(-0.82 U) = 1.32*exp(-0.34 U) => U_c = ln(1.85/1.32)/0.48 = 0.703
    U_c = np.log(1.85 / 1.32) / 0.48

    ax1.plot(U, W_sharp, color=P["Copper"], lw=2.1, label="尖峰基因型 A（单体最高复制率，突变敏感）")
    ax1.plot(U, W_flat, color=P["Teal"], lw=2.1, label="平坦峰基因型 B（单体次高，二级结构鲁棒）")
    ax1.axhline(0.75, color=P["Ink"], ls="--", lw=1.3, label=r"致死诱变灭绝阈值 ($R_{\max}\bar{W} < 1$)")
    ax1.axvline(U_c, color=P["Gold"], ls=":", lw=1.5)
    ax1.fill_between(U, 0, 0.75, color=P["Muted"], alpha=0.13)

    ax1.scatter([U_c], [1.85 * np.exp(-0.82 * U_c)], color=P["Gold"], s=55, zorder=5)
    ax1.annotate("临界突变率 $U_c$\n高突变下“最平坦者生存”", xy=(U_c, 1.04), xytext=(0.95, 1.38),
                 arrowprops=dict(arrowstyle="->", color=P["Ink"]), fontsize=8.5, fontweight="bold")
    ax1.text(0.82, 0.32, "致死诱变种群崩溃区\n(利巴韦林 / 5-FU 诱变剂)", fontsize=8.4, color=P["Copper"], fontweight="bold")

    ax1.set_xlim(0, 2.6)
    ax1.set_ylim(0.2, 1.95)
    ax1.set_xlabel("每基因组每次复制平均突变数 $U = \\mu L$")
    ax1.set_ylabel("准种突变云稳态平均适应度 $\\bar{W}(U)$")
    ax1.set_title("(a) 准种耦合、“最平坦者生存”与致死诱变灭绝阈值")
    ax1.legend(loc="upper right", fontsize=8.0)
    ax1.grid(True)

    # Panel (b): Stamping-machine vs Geometric replication schematic & Luria-Delbruck tail
    ax2.axis("off")
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 6.2)
    ax2.set_title("(b) 压印机式线性复制与几何级数复制的突变扩增差异")

    # Left sub-diagram: Stamping machine
    ax2.add_patch(FancyBboxPatch((0.2, 0.4), 4.5, 5.2, boxstyle="round,pad=0.15", facecolor=P["Mist"], edgecolor=P["Teal"], lw=1.2))
    ax2.text(2.45, 5.25, "压印机式复制 (Stamping Machine)", ha="center", fontsize=9.2, fontweight="bold", color=P["Teal"])
    ax2.scatter([2.45], [4.3], s=140, color=P["Teal"], zorder=4)
    ax2.text(2.45, 4.65, "单一亲本模板链", ha="center", fontsize=8.2)
    xs_s = [0.8, 1.6, 2.45, 3.3, 4.1]
    for idx, xk in enumerate(xs_s):
        ax2.annotate("", xy=(xk, 2.3), xytext=(2.45, 4.15), arrowprops=dict(arrowstyle="->", color=P["Teal"], lw=1.3))
        col = P["Copper"] if idx == 2 else P["Teal"]
        ax2.scatter([xk], [2.15], s=95, color=col, zorder=4)
    ax2.text(2.45, 1.35, "所有子代均直接以原始链为模板转录\n新突变仅影响单个子代（泊松分布）\n降低单细胞内有害突变早期克隆扩张", ha="center", fontsize=8.0, color=P["Ink"])

    # Right sub-diagram: Geometric replication
    ax2.add_patch(FancyBboxPatch((5.2, 0.4), 4.6, 5.2, boxstyle="round,pad=0.15", facecolor=P["WarmMist"], edgecolor=P["Copper"], lw=1.2))
    ax2.text(7.5, 5.25, "几何级数复制 (Geometric Replication)", ha="center", fontsize=9.2, fontweight="bold", color=P["Copper"])
    ax2.scatter([7.5], [4.55], s=120, color=P["Teal"], zorder=4)
    # Gen 1
    ax2.annotate("", xy=(6.4, 3.45), xytext=(7.5, 4.4), arrowprops=dict(arrowstyle="->", color=P["Ink"], lw=1.2))
    ax2.annotate("", xy=(8.6, 3.45), xytext=(7.5, 4.4), arrowprops=dict(arrowstyle="->", color=P["Copper"], lw=1.4))
    ax2.scatter([6.4], [3.35], s=95, color=P["Teal"], zorder=4)
    ax2.scatter([8.6], [3.35], s=95, color=P["Copper"], zorder=4)
    # Gen 2
    for xp, c_p, chs in [(6.4, P["Teal"], [5.8, 7.0]), (8.6, P["Copper"], [8.0, 9.2])]:
        for xc in chs:
            ax2.annotate("", xy=(xc, 2.25), xytext=(xp, 3.2), arrowprops=dict(arrowstyle="->", color=c_p, lw=1.3))
            ax2.scatter([xc], [2.15], s=85, color=c_p, zorder=4)
    ax2.text(7.5, 1.35, "子代链继续充当下一轮复制模板\n早期第 1 轮突变被指数放大（Luria-Delbrück 分布）\n加速多轮突变的串联积累但提高突变负荷", ha="center", fontsize=8.0, color=P["Ink"])

    save_to_book(fig, "fig_ch13_p2_01_quasispecies_flattest")

def fig_ch14_02():
    """Mpox APOBEC3 deaminase mutational signature & clock jump (O'Toole 2023; Vakaniaki 2024)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.3))

    groups = [
        "经典啮齿类溢出株\n(前 2016 动物源性基线)",
        "Clade IIb 全球暴发谱系\n(2016–2023 持续人际传播)",
        "Clade Ib 刚果东部新谱系\n(2023–2024 持续人际传播)",
    ]
    apobec_pct = [9.5, 89.2, 84.6]
    non_apobec_pct = [90.5, 10.8, 15.4]
    x = np.arange(len(groups))
    w = 0.46

    ax1.bar(x, apobec_pct, width=w, color=P["Copper"], alpha=0.90, label="APOBEC3 特征脱氨突变 (TC→TT / GA→AA)")
    ax1.bar(x, non_apobec_pct, width=w, bottom=apobec_pct, color=P["Steel"], alpha=0.78, label="DNA 聚合酶复制背景替换 (其他碱基上下文)")
    for xi, v in enumerate(apobec_pct):
        ax1.text(xi, v / 2 + 2, f"{v:.1f}%", ha="center", va="center", color="white", fontweight="bold", fontsize=9.5)

    ax1.set_xticks(x)
    ax1.set_xticklabels(groups, fontsize=8.4)
    ax1.set_ylim(0, 118)
    ax1.set_ylabel("全基因组单核苷酸替换频谱构成（%）")
    ax1.set_title("(a) 猴痘病毒人际传播分支的宿主 APOBEC3 超突变印记")
    ax1.legend(loc="upper right", fontsize=8.0)

    # Panel (b): Piecewise molecular clock rate acceleration
    years_zoo = np.linspace(1970, 2016, 50)
    snps_zoo = (years_zoo - 1970) * 0.35  # ~1-2e-6 subs/site/yr * 197kb ~ 0.35 SNP/yr
    years_hum = np.linspace(2016, 2024, 50)
    snps_hum = snps_zoo[-1] + (years_hum - 2016) * 6.5  # ~6-7 APOBEC3 SNPs/yr

    rng = np.random.default_rng(7)
    t_zpts = rng.uniform(1975, 2015.5, 16)
    y_zpts = (t_zpts - 1970) * 0.35 + rng.normal(0, 1.4, 16)
    t_hpts = rng.uniform(2017.2, 2023.8, 28)
    y_hpts = snps_zoo[-1] + (t_hpts - 2016) * 6.5 + rng.normal(0, 2.8, 28)

    ax2.plot(years_zoo, snps_zoo, color=P["Teal"], lw=2.0, label="动物宿主库基线钟 (~0.3–0.5 替换/基因组/年)")
    ax2.plot(years_hum, snps_hum, color=P["Copper"], lw=2.2, label="持续人传人 APOBEC3 钟 (~6–12 替换/基因组/年)")
    ax2.scatter(t_zpts, np.maximum(y_zpts, 0), color=P["Teal"], s=28, alpha=0.85)
    ax2.scatter(t_hpts, y_hpts, color=P["Copper"], s=30, alpha=0.88)
    ax2.axvline(2016.0, color=P["Gold"], ls="--", lw=1.5)
    ax2.annotate("约 2015–2016 年跨种进入人群\n转为持续人际传播链\n(O'Toole et al., 2023)",
                 xy=(2016.0, snps_zoo[-1]), xytext=(1982, 42),
                 arrowprops=dict(arrowstyle="->", color=P["Copper"], lw=1.4),
                 fontsize=8.3, color=P["Ink"], fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.3", facecolor=P["WarmMist"], edgecolor=P["Gold"]))

    ax2.set_xlim(1970, 2025)
    ax2.set_ylim(0, 75)
    ax2.set_xlabel("病毒标本采样年份")
    ax2.set_ylabel("累积全基因组核苷酸替换数（197 kb）")
    ax2.set_title("(b) 猴痘病毒分段分子钟与人际持续传播时间推演")
    ax2.legend(loc="upper left", fontsize=7.9)
    ax2.grid(True)

    save_to_book(fig, "fig_ch14_p2_02_mpox_apobec3_clock")

def fig_ch14_03():
    """Ebola virus TEM micrograph (user-uploaded), 18.9kb genome map, and 2021 Guinea latency branch deficit."""
    fig = plt.figure(figsize=(11.4, 4.9))
    gs = fig.add_gridspec(2, 2, width_ratios=[0.95, 1.25], height_ratios=[1.15, 0.85], wspace=0.22, hspace=0.36)
    ax_img = fig.add_subplot(gs[0, 0])
    ax_gen = fig.add_subplot(gs[1, :])
    ax_rtt = fig.add_subplot(gs[0, 1])

    # Panel (a): User-uploaded Ebola TEM micrograph
    em_path = Path(__file__).resolve().parents[1] / "assets" / "ebola_tem_micrograph.jpg"
    em_im = Image.open(em_path)
    ax_img.imshow(em_im)
    ax_img.set_xticks([])
    ax_img.set_yticks([])
    for sp in ax_img.spines.values():
        sp.set_visible(True)
        sp.set_edgecolor(P["Ink"])
        sp.set_linewidth(1.0)
    ax_img.set_title("(a) 埃博拉病毒着色透射电镜超微结构（牧羊杖状丝状颗粒）", fontsize=10.2)

    # Panel (c) top-right: Root-to-tip regression 2013-2016 Makona vs 2021 Guinea resurgence (Keita et al. 2021)
    rng = np.random.default_rng(2021)
    t_mak = rng.uniform(2014.1, 2016.1, 55)
    # ~1.2e-3 subs/site/yr * 18959 nt ~ 22.7 subs/genome/yr
    y_mak = (t_mak - 2013.95) * 22.5 + rng.normal(0, 2.4, 55)
    t_line = np.linspace(2013.95, 2021.4, 100)
    y_exp = (t_line - 2013.95) * 22.5

    t_2021 = np.array([2021.08, 2021.10, 2021.12, 2021.14, 2021.16])
    # 2021 Guinea genomes had only ~11-13 new substitutions relative to 2014-2015 Makona ancestor (~35-38 total vs ~162 expected!)
    y_2021 = np.array([37.0, 38.0, 38.5, 39.0, 40.0])

    ax_rtt.scatter(t_mak, np.maximum(y_mak, 0.5), color=P["Teal"], s=24, alpha=0.80, label="2013–2016 西非 Makona 急性传播链样本")
    ax_rtt.plot(t_line, y_exp, color=P["Teal"], ls="--", lw=1.5, label="活跃人际传播分子钟外推斜率 (~22.5 替换/年)")
    ax_rtt.scatter(t_2021, y_2021, color=P["Copper"], marker="D", s=46, zorder=6, label="2021 几内亚复燃暴发毒株 (Keita et al. 2021)")
    ax_rtt.plot([2014.85, 2021.12], [20.5, 38.5], color=P["Copper"], lw=1.8, ls="-.")

    ax_rtt.annotate("", xy=(2021.12, 42), xytext=(2021.12, 158),
                    arrowprops=dict(arrowstyle="<->", color=P["Gold"], lw=1.8))
    ax_rtt.text(2018.1, 102, "5–7 年潜伏期替换缺失\n仅累积 ~12 个突变\n证实幸存者免疫豁免器官\n长期持续潜伏复活范式",
                fontsize=8.0, color=P["Copper"], fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.25", facecolor=P["WarmMist"], edgecolor=P["Copper"], lw=0.8))

    ax_rtt.set_xlim(2013.8, 2021.8)
    ax_rtt.set_ylim(0, 175)
    ax_rtt.set_xlabel("临床样本采集年份")
    ax_rtt.set_ylabel("距 Makona 共同祖先替换数")
    ax_rtt.set_title("(b) 2021 几内亚复燃株短枝偏移与潜伏复活分子钟证据", fontsize=10.2)
    ax_rtt.legend(loc="upper left", fontsize=7.6)
    ax_rtt.grid(True)

    # Panel (b/c) bottom full width: 18.9 kb negative-sense ssRNA genome map
    ax_gen.axis("off")
    ax_gen.set_xlim(0, 19.2)
    ax_gen.set_ylim(0, 2.3)
    ax_gen.set_title("(c) 扎伊尔埃博拉病毒（EBOV）18.96 kb 单股负链不分段 RNA 基因组架构（3' → 5' 转录梯度）", fontsize=10.2)
    ax_gen.plot([0.2, 18.95], [1.15, 1.15], color=P["Ink"], lw=2.2, zorder=1)
    ebov_genes = [
        ("NP\n(核蛋白)", 0.45, 2.4, P["Teal"]),
        ("VP35\n(干扰素拮抗)", 3.05, 1.4, P["Steel"]),
        ("VP40\n(基质蛋白)", 4.6, 1.35, P["Teal"]),
        ("GP (sGP/GP1,2)\n[7U→8U RNA编辑]", 6.1, 2.35, P["Copper"]),
        ("VP30\n(转录激活)", 8.6, 1.3, P["Steel"]),
        ("VP24\n(核输入阻断)", 10.05, 1.3, P["Gold"]),
        ("L (RdRp 聚合酶大亚基, ~6.7 kb)", 11.55, 6.95, P["Ink"]),
    ]
    for gtxt, gx, gw, gc in ebov_genes:
        ax_gen.add_patch(FancyBboxPatch((gx, 0.72), gw, 0.86, boxstyle="round,pad=0.04",
                                        facecolor=gc, alpha=0.88, edgecolor="white", lw=1.0, zorder=3))
        ax_gen.text(gx + gw / 2, 1.15, gtxt, ha="center", va="center", color="white", fontsize=8.0, fontweight="bold", zorder=4)
    ax_gen.text(0.18, 1.82, "3' Leader", fontsize=8.2, fontweight="bold", color=P["Ink"])
    ax_gen.text(18.1, 1.82, "Trailer 5'", fontsize=8.2, fontweight="bold", color=P["Ink"])
    ax_gen.text(9.6, 0.18, "注：负链基因组由紧密核糖核蛋白复合体（NP-RNP）包裹，同源重组率极低，GP 基因通过聚合酶滑移编辑调控分泌型 sGP 与表面跨膜 GP 比例。",
                ha="center", fontsize=8.1, color=P["Muted"])

    save_to_book(fig, "fig_ch14_p2_03_ebola_em_latency")

def fig_ch15_01():
    """Prokaryotic 16S vs Eukaryotic 18S/ITS operon architecture & bacterial phylogenetic marker staircase."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.5))

    # Panel (a): 16S vs 18S/ITS ribosomal operon comparison
    ax1.axis("off")
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 6.8)
    ax1.set_title("(a) 原核细菌与真核真菌核糖体 RNA 操纵子靶标对比")

    # Prokaryotic rrn operon
    ax1.add_patch(FancyBboxPatch((0.15, 3.7), 9.65, 2.55, boxstyle="round,pad=0.12", facecolor=P["Mist"], edgecolor=P["Teal"], lw=1.1))
    ax1.text(0.35, 5.88, "原核生物（细菌 / 古菌）核糖体 rrn 操纵子（无 18S，采用 16S rRNA）", fontsize=8.8, fontweight="bold", color=P["Teal"])
    ax1.plot([0.35, 9.55], [4.95, 4.95], color=P["Ink"], lw=2.0, zorder=2)
    prok_blocks = [
        ("16S rRNA (~1,542 bp)\n含 V1–V9 九个高变区", 0.55, 3.35, P["Teal"]),
        ("IGS\n(16S-23S间隔)", 4.0, 1.15, P["Gold"]),
        ("23S rRNA (~2,900 bp)\n大亚基核糖体", 5.25, 3.05, P["Steel"]),
        ("5S", 8.45, 0.85, P["Muted"]),
    ]
    for txt, bx, bw, bc in prok_blocks:
        ax1.add_patch(FancyBboxPatch((bx, 4.52), bw, 0.86, boxstyle="round,pad=0.03", facecolor=bc, edgecolor="white", lw=0.9, zorder=3))
        ax1.text(bx + bw / 2, 4.95, txt, ha="center", va="center", color="white", fontsize=7.6, fontweight="bold", zorder=4)
    ax1.text(4.95, 4.0, "适用：细菌与古菌门-纲-科-属级系统发育与扩增子菌群测序（如 V3-V4 区），种内菌株分辨率不足",
             ha="center", fontsize=7.8, color=P["Ink"])

    # Eukaryotic Fungal rDNA cistron
    ax1.add_patch(FancyBboxPatch((0.15, 0.45), 9.65, 2.85, boxstyle="round,pad=0.12", facecolor=P["WarmMist"], edgecolor=P["Copper"], lw=1.1))
    ax1.text(0.35, 2.92, "真核生物（病原真菌 / 原虫）核糖体 rDNA 顺反子（18S + ITS 条形码）", fontsize=8.8, fontweight="bold", color=P["Copper"])
    ax1.plot([0.35, 9.55], [1.98, 1.98], color=P["Ink"], lw=2.0, zorder=2)
    euk_blocks = [
        ("18S rRNA (SSU)\n真核深层门纲系统发育", 0.50, 2.45, P["Steel"]),
        ("ITS1", 3.05, 0.95, P["Copper"]),
        ("5.8S", 4.05, 0.85, P["Muted"]),
        ("ITS2", 4.95, 0.95, P["Copper"]),
        ("28S rRNA (LSU, D1/D2区)\n真核大亚基辅助鉴定", 6.00, 3.35, P["Teal"]),
    ]
    for txt, bx, bw, bc in euk_blocks:
        ax1.add_patch(FancyBboxPatch((bx, 1.55), bw, 0.86, boxstyle="round,pad=0.03", facecolor=bc, edgecolor="white", lw=0.9, zorder=3))
        ax1.text(bx + bw / 2, 1.98, txt, ha="center", va="center", color="white", fontsize=7.5, fontweight="bold", zorder=4)
    # Bracket for ITS universal fungal barcode
    ax1.plot([3.05, 3.05, 5.90, 5.90], [1.45, 1.25, 1.25, 1.45], color=P["Copper"], lw=1.6)
    ax1.text(4.48, 0.78, "真菌通用物种 DNA 条形码全长 ITS 区 (~500–750 bp, Schoch et al. 2012)\n注：细菌绝对不含 18S rRNA 与 5.8S 夹心式真菌 ITS！",
             ha="center", fontsize=7.8, color=P["Copper"], fontweight="bold")

    # Panel (b): Bacterial typing resolution vs genomic coverage staircase
    markers = [
        "16S rRNA 单基因\n(~1.5 kb, 保守骨架)",
        "7 管家基因 MLST\n(~3.5 kb, 等位基因谱 ST)",
        "rMLST 核糖体蛋白\n(53 个 rps/rpl 基因座)",
        "核心基因组 cgMLST\n(如 MTBC 2,891 核基因)",
        "全基因组核心 SNP\n(~4.0 Mb 去重复与重组)",
    ]
    cov_kb = [1.5, 3.5, 22.0, 2900.0, 4100.0]
    res_levels = [1.0, 2.2, 3.1, 4.2, 5.0]
    res_labels = ["门 / 科 / 属级鉴定", "种内克隆复合体 (CC)", "跨属种通用分型", "暴发簇识别 (≤12 等位差)", "单病例微演化与耐药追踪"]
    cols = [P["Muted"], P["Steel"], P["Gold"], P["Teal"], P["Copper"]]

    for i, (rk, rl, mname, rdesc, c) in enumerate(zip(cov_kb, res_levels, markers, res_labels, cols)):
        ax2.scatter([rk], [rl], s=180, color=c, zorder=5, edgecolors="white", lw=1.2)
        if i < len(cov_kb) - 1:
            ax2.annotate("", xy=(cov_kb[i + 1], res_levels[i + 1]), xytext=(rk, rl),
                         arrowprops=dict(arrowstyle="->", color=P["Ink"], lw=1.3, shrinkA=9, shrinkB=9))
        offsets = [(12, -10), (12, -16), (14, -22), (-175, -24), (-180, -4)]
        off_x, off_y = offsets[i]
        ax2.annotate(f"{mname}\n→ {rdesc}", (rk, rl), xytext=(off_x, off_y),
                     textcoords="offset points", fontsize=8.0, color=P["Ink"], fontweight="bold")

    ax2.set_xscale("log")
    ax2.set_xlim(0.8, 1.5e4)
    ax2.set_ylim(0.5, 5.65)
    ax2.set_yticks([1, 2, 3, 4, 5])
    ax2.set_yticklabels(["属级", "克隆群级", "亚种级", "暴发簇级", "传播链级"], fontsize=8.6)
    ax2.set_xlabel("纳入比对的有效基因组序列跨度（kb，对数坐标）")
    ax2.set_ylabel("细菌系统发育与分子流行病学分辨率")
    ax2.set_title("(b) 细菌分子系统发育标记的基因组覆盖度与分辨率阶梯")
    ax2.grid(True)

    save_to_book(fig, "fig_ch15_p2_01_rRNA_ITS_MLST_markers")

def fig_ch16_01():
    """Viromics metatranscriptomic & LucaProt AI workflow + known RNA virosphere expansion."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.4))

    # Panel (a): Dual-channel sequence + ESMFold structure workflow (LucaProt, Hou et al. 2024 Cell)
    ax1.axis("off")
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 6.8)
    ax1.set_title("(a) 宏转录组与 AI 三维结构引导的病毒暗物质发现流程")

    steps = [
        (0.3, 5.2, 9.4, 1.05, P["Mist"], P["Teal"],
         "1. 无培养总 RNA 宏转录组测序：环境/组织样本去除宿主 rRNA → 深度测序 → MEGAHIT 从头组装重叠群"),
        (0.3, 3.4, 4.4, 1.25, P["WarmMist"], P["Steel"],
         "2a. 序列语义通道\n氨基酸序列切词编码\n捕捉保守催化三联体 (GDD/SDD)"),
        (5.3, 3.4, 4.4, 1.25, P["WarmMist"], P["Copper"],
         "2b. 三维结构表征通道\nESMFold 预测蛋白质三维折叠\n提取高度保守的 RdRp 手掌亚结构域"),
        (0.3, 1.65, 9.4, 1.15, P["Mist"], P["Ink"],
         "3. LucaProt 双通道深度注意力融合分类 + 质控审计（排除宿主内源 EVE、逆转录转座子与试剂污染）"),
        (0.3, 0.25, 9.4, 0.95, P["Teal"], P["Teal"],
         "4. 构建全球 RNA 病毒圈超群系统发育树、基因组结构注释（最长 47.25 kb）与跨界水平病毒转移评估"),
    ]
    for sx, sy, sw, sh, fc, ec, stxt in steps:
        tc = "white" if fc == P["Teal"] else P["Ink"]
        ax1.add_patch(FancyBboxPatch((sx, sy), sw, sh, boxstyle="round,pad=0.08", facecolor=fc, edgecolor=ec, lw=1.2))
        ax1.text(sx + sw / 2, sy + sh / 2, stxt, ha="center", va="center", fontsize=7.9, color=tc, fontweight="bold")

    ax1.annotate("", xy=(2.5, 4.68), xytext=(3.8, 5.18), arrowprops=dict(arrowstyle="->", lw=1.4, color=P["Ink"]))
    ax1.annotate("", xy=(7.5, 4.68), xytext=(6.2, 5.18), arrowprops=dict(arrowstyle="->", lw=1.4, color=P["Ink"]))
    ax1.annotate("", xy=(3.8, 2.83), xytext=(2.5, 3.38), arrowprops=dict(arrowstyle="->", lw=1.4, color=P["Ink"]))
    ax1.annotate("", xy=(6.2, 2.83), xytext=(7.5, 3.38), arrowprops=dict(arrowstyle="->", lw=1.4, color=P["Ink"]))
    ax1.annotate("", xy=(5.0, 1.23), xytext=(5.0, 1.63), arrowprops=dict(arrowstyle="->", lw=1.5, color=P["Ink"]))

    # Panel (b): Expansion of known RNA virus species across milestones
    milestones = [
        "传统分离培养\n(ICTV 2015 基线)",
        "无脊椎/脊椎动物\n宏转录组 (Shi 16/18)",
        "Tara Oceans\n海洋病毒组 (2022)",
        "Serratus 10.2 PB\n云计算比对 (2022)",
        "LucaProt AI 结构\n全球宏转录组 (2024)",
    ]
    counts = [1200, 3100, 8600, 105000, 161979]
    mcols = [P["Muted"], P["Steel"], P["Teal"], P["Gold"], P["Copper"]]
    xm = np.arange(len(milestones))

    bars = ax2.bar(xm, counts, width=0.54, color=mcols, alpha=0.90)
    ax2.set_yscale("log")
    ax2.set_ylim(400, 5e5)
    for xi, cnt in enumerate(counts):
        ax2.text(xi, cnt * 1.22, f"{cnt:,}", ha="center", fontsize=8.4, fontweight="bold", color=P["Ink"])

    ax2.set_xticks(xm)
    ax2.set_xticklabels(milestones, fontsize=8.0)
    ax2.set_ylabel("已记录或鉴定潜在 RNA 病毒物种数（对数坐标）")
    ax2.set_title("(b) 宏转录组与 AI 时代已知 RNA 病毒圈的数量级跃升")
    ax2.text(0.15, 1.2e5, "序列同源性超越 BLAST 检测极限后\nRdRp 三维折叠保守性解锁深层暗物质\n(Edgar et al., 2022. Hou et al., 2024)",
             fontsize=8.0, bbox=dict(boxstyle="round,pad=0.28", facecolor=P["WarmMist"], edgecolor=P["Copper"], lw=0.8))
    ax2.grid(True, axis="y")

    save_to_book(fig, "fig_ch16_p2_01_viromics_lucaprot_hvt")

if __name__ == "__main__":
    fig_reassort_02()
    fig_ch11_01()
    fig_ch13_01()
    fig_ch14_02()
    fig_ch14_03()
    fig_ch15_01()
    fig_ch16_01()
