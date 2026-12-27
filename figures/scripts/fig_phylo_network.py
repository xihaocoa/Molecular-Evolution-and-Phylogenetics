"""Generate publication figure 51: fig_ch08_05_phylogenetic_network."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle
import pub_fig as pf

P = pf.PALETTE
INK = P["Ink"]
TEAL = P["Teal"]
COPPER = P["Copper"]
STEEL = P["Steel"]
GOLD = P["Gold"]
MUTED = P["Muted"]
MIST = P["Mist"]
WARM = P["WarmMist"]


def draw_phylogenetic_network():
    gamma = 0.30
    tau1 = 1.0
    tau2 = 0.8

    cf_msc = np.array([
        1.0 - (2.0 / 3.0) * np.exp(-tau1),
        (1.0 / 3.0) * np.exp(-tau1),
        (1.0 / 3.0) * np.exp(-tau1),
    ])
    assert np.isclose(cf_msc.sum(), 1.0) and np.isclose(cf_msc[1], cf_msc[2])

    cf_net = (1.0 - gamma) * np.array([
        1.0 - (2.0 / 3.0) * np.exp(-tau1),
        (1.0 / 3.0) * np.exp(-tau1),
        (1.0 / 3.0) * np.exp(-tau1),
    ]) + gamma * np.array([
        (1.0 / 3.0) * np.exp(-tau2),
        1.0 - (2.0 / 3.0) * np.exp(-tau2),
        (1.0 / 3.0) * np.exp(-tau2),
    ])
    assert np.isclose(cf_net.sum(), 1.0) and cf_net[1] > cf_net[2] + 0.15

    fig = plt.figure(figsize=(11.75, 5.15), layout="none")
    fig.patch.set_facecolor("white")

    fig.text(0.032, 0.955, "(a)  显式网状系统发育网络 N", fontsize=12, fontweight="bold", color=INK, va="top")
    fig.text(0.032, 0.892, "网状节点 H 融合两条亲本支系（杂交渗入或病毒节段重配）", fontsize=9.4, color=MUTED, va="top")

    fig.text(0.382, 0.955, "(b)  诱导的两棵亲本展示树", fontsize=12, fontweight="bold", color=INK, va="top")
    fig.text(0.382, 0.892, r"按遗传贡献比例拆分为凸组合 $(1-\gamma)T_1 + \gamma T_2$", fontsize=9.4, color=MUTED, va="top")

    fig.text(0.685, 0.955, "(c)  四元组一致因子对称性破缺", fontsize=12, fontweight="bold", color=INK, va="top")
    fig.text(0.685, 0.892, "次要拓扑不再等频是区分网状事件与纯 ILS 的统计判据", fontsize=9.4, color=MUTED, va="top")

    # ---------------- Panel (a): Explicit Level-1 Network ----------------
    ax = fig.add_axes([0.032, 0.215, 0.320, 0.625])
    ax.set_xlim(-0.12, 5.15)
    ax.set_ylim(-0.35, 4.45)
    ax.axis("off")

    yA, yB, yC, yD, yO = 4.0, 3.0, 2.0, 1.0, 0.1
    xR, xD_anc, xABC, xAB, xC_donor, xH, xTip = 0.14, 0.72, 1.38, 2.30, 2.45, 3.55, 4.22

    def seg(x0, y0, x1, y1, col=INK, lw=2.0, ls="-", z=2):
        ax.plot([x0, x1], [y0, y1], color=col, lw=lw, ls=ls, solid_capstyle="round", zorder=z)

    y_uABCD = 2.35
    y_uABC = 2.90
    y_uAB = 3.55
    yR = 1.25
    seg(0.0, yR, xR, yR, INK, 1.9)
    seg(xR, yO, xR, y_uABCD, INK, 1.9)
    seg(xR, yO, xTip, yO, MUTED, 1.7)

    seg(xR, y_uABCD, xD_anc, y_uABCD, INK, 1.9)
    seg(xD_anc, yD, xD_anc, y_uABC, INK, 1.9)
    seg(xD_anc, yD, xTip, yD, INK, 1.9)

    seg(xD_anc, y_uABC, xABC, y_uABC, INK, 1.9)
    seg(xABC, yC, xABC, y_uAB, INK, 1.9)
    seg(xABC, y_uAB, xAB, y_uAB, TEAL, 2.6)
    ax.text((xABC + xAB) / 2, y_uAB + 0.17, r"$\tau_1 = 1.0$", fontsize=9.2, color=TEAL, ha="center", va="bottom")

    seg(xAB, yB, xAB, yA, TEAL, 2.0)
    seg(xAB, yA, xTip, yA, INK, 1.9)
    arr_major = FancyArrowPatch((xAB, yB), (xH - 0.08, yB),
                                arrowstyle="-|>", mutation_scale=11, lw=2.1, color=TEAL, zorder=4)
    ax.add_patch(arr_major)
    ax.text((xAB + xH - 0.08) / 2, yB + 0.18, r"$1-\gamma=0.70$", fontsize=8.8, color=TEAL, ha="center")

    seg(xABC, yC, xC_donor, yC, STEEL, 2.4)
    ax.text((xABC + xC_donor) / 2, yC - 0.28, r"$\tau_2 = 0.8$", fontsize=9.1, color=STEEL, ha="center")
    seg(xC_donor, yC, xTip, yC, INK, 1.9)

    arr_minor = FancyArrowPatch((xC_donor, yC), (xH - 0.06, yB - 0.06),
                                arrowstyle="-|>", mutation_scale=11, lw=2.1,
                                linestyle=(0, (3.2, 2.0)), color=COPPER, zorder=4)
    ax.add_patch(arr_minor)
    ax.text((xC_donor + xH) / 2 + 0.14, (yC + yB) / 2 - 0.16, r"$\gamma=0.30$", fontsize=9.0, color=COPPER, ha="left")

    ax.scatter([xH], [yB], s=58, facecolor=WARM, edgecolor=COPPER, linewidth=1.8, zorder=6)
    ax.text(xH + 0.02, yB + 0.23, "H", fontsize=10.2, fontweight="bold", color=COPPER, ha="center")
    seg(xH, yB, xTip, yB, COPPER, 2.2)

    for yy, lab, col in [(yA, "物种 A", INK), (yB, "杂交/重配支 B", COPPER),
                         (yC, "物种 C", INK), (yD, "物种 D", INK), (yO, "外群 O", MUTED)]:
        ax.scatter([xTip], [yy], s=22, color=col, zorder=5)
        ax.text(xTip + 0.10, yy, lab, fontsize=9.5, color=col, va="center",
                fontweight=("bold" if col == COPPER else "normal"))

    # ---------------- Panel (b): Two Displayed Parental Trees ----------------
    bx = fig.add_axes([0.382, 0.215, 0.258, 0.625])
    bx.set_xlim(0, 1)
    bx.set_ylim(0, 1)
    bx.axis("off")

    def mini_displayed(y_base, title_str, subtitle_str, major=True):
        bx.add_patch(Rectangle((0.0, y_base), 0.98, 0.455,
                               facecolor=(MIST if major else WARM), edgecolor="none", zorder=0))
        col = TEAL if major else COPPER
        bx.text(0.035, y_base + 0.405, title_str, fontsize=10.0, fontweight="bold", color=col, va="top")
        bx.text(0.035, y_base + 0.330, subtitle_str, fontsize=8.8, color=MUTED, va="top")

        ys = [y_base + 0.255, y_base + 0.185, y_base + 0.115, y_base + 0.045]
        x0, x1, x2, x3, xt = 0.08, 0.20, 0.36, 0.56, 0.77
        if major:
            y_ab = (ys[0] + ys[1]) / 2
            y_abc = (y_ab + ys[2]) / 2
            y_root = (y_abc + ys[3]) / 2
            bx.plot([x0, x1], [y_root, y_root], color=INK, lw=1.6)
            bx.plot([x1, x1], [ys[3], y_abc], color=INK, lw=1.6)
            bx.plot([x1, xt], [ys[3], ys[3]], color=INK, lw=1.6)
            bx.plot([x1, x2], [y_abc, y_abc], color=INK, lw=1.6)
            bx.plot([x2, x2], [ys[2], y_ab], color=INK, lw=1.6)
            bx.plot([x2, xt], [ys[2], ys[2]], color=INK, lw=1.6)
            bx.plot([x2, x3], [y_ab, y_ab], color=TEAL, lw=2.5)
            bx.plot([x3, x3], [ys[1], ys[0]], color=TEAL, lw=1.8)
            bx.plot([x3, xt], [ys[0], ys[0]], color=INK, lw=1.6)
            bx.plot([x3, xt], [ys[1], ys[1]], color=TEAL, lw=2.0)
        else:
            y_bc = (ys[1] + ys[2]) / 2
            y_abc = (ys[0] + y_bc) / 2
            y_root = (y_abc + ys[3]) / 2
            bx.plot([x0, x1], [y_root, y_root], color=INK, lw=1.6)
            bx.plot([x1, x1], [ys[3], y_abc], color=INK, lw=1.6)
            bx.plot([x1, xt], [ys[3], ys[3]], color=INK, lw=1.6)
            bx.plot([x1, x2], [y_abc, y_abc], color=INK, lw=1.6)
            bx.plot([x2, x2], [y_bc, ys[0]], color=INK, lw=1.6)
            bx.plot([x2, xt], [ys[0], ys[0]], color=INK, lw=1.6)
            bx.plot([x2, x3], [y_bc, y_bc], color=COPPER, lw=2.5)
            bx.plot([x3, x3], [ys[2], ys[1]], color=COPPER, lw=1.8)
            bx.plot([x3, xt], [ys[1], ys[1]], color=COPPER, lw=2.0)
            bx.plot([x3, xt], [ys[2], ys[2]], color=INK, lw=1.6)

        for yy, nm in zip(ys, ["A", "B", "C", "D"]):
            bx.text(xt + 0.03, yy, nm, fontsize=9.2,
                    color=(col if nm == "B" else INK),
                    fontweight=("bold" if nm == "B" else "normal"), va="center")

    mini_displayed(0.525, r"主干展示树 $T_1$（权重 0.70）", "保留青色树边，支持分裂 AB | CD", major=True)
    mini_displayed(0.020, r"渗入/重配展示树 $T_2$（权重 0.30）", "保留铜色网状边，支持分裂 BC | AD", major=False)

    # ---------------- Panel (c): Quartet Concordance Factor Asymmetry ----------------
    cx = fig.add_axes([0.715, 0.255, 0.255, 0.545])
    x = np.arange(3)
    w = 0.34
    cx.bar(x - w / 2, cf_msc, width=w, color=STEEL, alpha=0.86, label=r"纯物种树 ILS ($\gamma = 0$)")
    cx.bar(x + w / 2, cf_net, width=w, color=COPPER, label=r"网状杂交模型 ($\gamma = 0.30$)")

    for idx in range(3):
        cx.text(x[idx] - w / 2, cf_msc[idx] + 0.018, f"{cf_msc[idx]:.3f}",
                ha="center", va="bottom", fontsize=8.3, color=STEEL)
        cx.text(x[idx] + w / 2, cf_net[idx] + 0.018, f"{cf_net[idx]:.3f}",
                ha="center", va="bottom", fontsize=8.3, color=COPPER, fontweight="bold")

    # Clean upper bracket above the two minor quartet groups so zero lines cross bars!
    y_brk = 0.395
    cx.plot([1 + w / 2, 1 + w / 2, 2 + w / 2, 2 + w / 2],
            [cf_net[1] + 0.068, y_brk, y_brk, cf_net[2] + 0.068],
            color=COPPER, lw=1.05, ls="--")
    cx.text(1.5 + w / 2, y_brk + 0.018, "网状流打破对称 (0.296 > 0.131)",
            fontsize=8.0, color=COPPER, ha="center")

    cx.set_xticks(x)
    cx.set_xticklabels(["AB | CD\n(主拓扑)", "BC | AD\n(渗入方向)", "AC | BD\n(对照拓扑)"], fontsize=8.9)
    cx.set_ylim(0, 0.92)
    cx.set_yticks([0.0, 0.2, 0.4, 0.6, 0.8])
    cx.set_ylabel("期望四元组一致因子 (CF)", fontsize=9.6)
    cx.grid(axis="y", alpha=0.22)
    cx.legend(loc="upper right", fontsize=8.6, frameon=False)

    fig.text(0.032, 0.105,
             rf"一级网络期望四元组频率满足 $CF = (1-\gamma)\,CF(T_1,\tau_1) + \gamma\,CF(T_2,\tau_2)$。"
             rf"纯多物种溯祖（$\gamma=0$）下两项次要四元组概率严格相等（均为 {cf_msc[1]:.3f}）。",
             fontsize=9.4, color=INK)
    fig.text(0.032, 0.042,
             rf"当存在跨支基因流或病毒节段重配（$\gamma = 0.30$）时，BC | AD 频率升至 {cf_net[1]:.3f} 而 AC | BD 为 {cf_net[2]:.3f}，"
             "构成 SNaQ 伪似然、NANUQ 单纯形与 CoalRe 推断的统计基础。",
             fontsize=9.3, color=MUTED)

    pf.save_pub_fig(fig, "fig_ch08_05_phylogenetic_network")
    plt.close(fig)
    print("Regenerated polished fig_ch08_05_phylogenetic_network.{pdf,png}!")


if __name__ == "__main__":
    draw_phylogenetic_network()
