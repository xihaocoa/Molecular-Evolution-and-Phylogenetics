"""Two textbook figures: local genealogies across a chromosome, and globin homology."""
from collections import defaultdict
from operator import itemgetter

import numpy as np
from matplotlib.patches import Rectangle, FancyArrowPatch
from pub_fig import plt, PALETTE, save_pub_fig

INK, TEAL, COPPER, STEEL, GOLD, MUTED, MIST, WARM = [
    PALETTE[c] for c in ('Ink','Teal','Copper','Steel','Gold','Muted','Mist','WarmMist')
]


def canvas(width, height):
    return plt.figure(figsize=(width, height), layout="none", facecolor="white")


def panel(fig, rect, xlim=(0, 1), ylim=(0, 1)):
    ax=fig.add_axes(rect)
    ax.set(xlim=xlim, ylim=ylim)
    ax.axis("off")
    return ax


def title(fig, x, y, text):
    fig.text(x, y, text, ha="left", va="center", color=INK, fontsize=12.0,
             fontweight="bold")


def arrow(ax, p1, p2, color, style="-|>", ls="-", width=1.45, size=10, z=4):
    a=FancyArrowPatch(p1,p2,arrowstyle=style, mutation_scale=size, shrinkA=0,
                      shrinkB=0,lw=width,linestyle=ls, color=color,zorder=z)
    ax.add_patch(a)
    return a


NAMES = dict(enumerate("ABCD"))
AGE = {0:0,1:0,2:0,3:0,4:.95,5:2.20,6:3.10,7:1.0,8:1.15}
INTERVALS = [(0.,4.),(4.,7.5),(7.5,10.)]
CHILDREN = [{6:(4,5),4:(0,1),5:(2,3)},
            {6:(0,5),5:(7,3),7:(1,2)},
            {6:(0,5),5:(2,8),8:(1,3)}]


def compact_edge_table():
    raw=defaultdict(list)
    for interval, topology in zip(INTERVALS, CHILDREN):
        for parent, children in topology.items():
            for child in children:
                assert AGE[parent] > AGE[child]
                raw[(parent,child)].append(interval)
    edges=[]
    for (parent,child), spans in raw.items():
        left,right=spans[0]
        for l,r in spans[1:]:
            if l == right:
                right=r
            else:
                edges.append((left,right,parent,child))
                left,right=l,r
        edges.append((left,right,parent,child))
    for (l,r), children in zip(INTERVALS,CHILDREN):
        assert {(p,c) for a,b,p,c in edges if a<=(l+r)/2<b} == {
            (p,c) for p,cs in children.items() for c in cs}
    return edges


def local_tree(ax, topology):
    root=(set(topology)-{c for cs in topology.values() for c in cs}).pop()
    def leaves(u):
        return [u] if u not in topology else sum((leaves(c) for c in topology[u]),[])
    order=leaves(root)
    pos={n:i for i,n in enumerate(order)}
    def draw(u):
        if u not in topology:
            return pos[u]
        a,b=topology[u]
        x1,x2=draw(a),draw(b)
        xu=(x1+x2)/2.
        for xc,ch in ((x1,a),(x2,b)):
            ax.plot([xu,xc,xc],[AGE[u],AGE[u],AGE[ch]],
                    solid_joinstyle="round",solid_capstyle="round",
                    color=COPPER if ch==1 else TEAL,lw=2 if ch==1 else 1.7)
        ax.scatter(xu,AGE[u],s=15,zorder=5,c=INK)
        ax.annotate(str(u),(xu,AGE[u]),xytext=(0,5) if u==root else (5,5),textcoords="offset points",
                    va="bottom",ha="center" if u==root else "left",fontsize=9.3,color=INK)
        return xu
    draw(root)
    for leaf, x in pos.items():
        ax.scatter(x,0,s=20,c=COPPER if leaf==1 else TEAL,zorder=5)
        ax.text(x,-.17,NAMES[leaf],ha="center",va="top",
                color=COPPER if leaf==1 else INK,fontsize=12,
                fontweight="bold" if leaf==1 else "normal")


def arg_figure():
    fig=canvas(11.5,7.35)
    title(fig,.037,.965,"(a)  染色体上的两个历史重组断点")
    a=panel(fig,[.072,.772,.86,.153],(-.15,10.15),(-.53,1.16))
    colors=[TEAL,STEEL,MUTED]
    for (left,right),col in zip(INTERVALS,colors):
        a.add_patch(Rectangle((left,.22),right-left,.29,facecolor=col,lw=0))
    for x in (0,4,7.5,10):
        a.plot([x,x],[.17,.55],c=INK,lw=1, zorder=3)
        a.text(x,.01,f"{x:g}",ha="center",va="top",fontsize=12)
    for i,(x,what) in enumerate(((4,"B 支重接到 C 支"),(7.5,"B 支重接到 D 支")),1):
        a.annotate("",(x,.53),(x,.78),arrowprops=dict(arrowstyle="-|>",color=COPPER,lw=1.2,shrinkA=0,shrinkB=0))
        a.text(x,.88,rf"$x_{i}$ = {x:g} kb · {what}",va="bottom",ha="center",fontsize=10.2,color=COPPER)
    a.text(5,-.38,"染色体坐标（kb）",va="center",ha="center",fontsize=10.5,color=MUTED)
    xstarts=[.037,.365,.693]
    titles=["(b)  [0, 4) kb","(c)  [4, 7.5) kb","(d)  [7.5, 10) kb"]
    for i,(xs,topo) in enumerate(zip(xstarts,CHILDREN)):
        title(fig,xs,.736,titles[i])
        ax=panel(fig,[xs+.012,.405,.235,.284],(-.18,3.18),(-.50,3.62))
        local_tree(ax,topo)
    for c in [.313,.641]:
        a=panel(fig,[c-.026,.49,.064,.115],(0,1),(0,1))
        arrow(a,(.04,.58),(.94,.58),COPPER,ls=(0,(3,2)),width=1.4,size=12)
        a.text(.48,.30,"SPR",ha="center",va="center",fontsize=9.5,color=COPPER)
    title(fig,.037,.368,"(e)  边区间表节选")
    ax=panel(fig,[.037,.081,.432,.251])
    table=compact_edge_table()
    selected=[(0.,10.,6,5)]+sorted((e for e in table if e[3]==1),key=itemgetter(0))
    assert len(selected)==4 and all(e in table for e in selected)
    xx=[.12,.38,.64,.87]; yy=[.87,.68,.50,.32,.14]
    ax.add_patch(Rectangle((0,.775),1,.21,facecolor=MIST,lw=0))
    for x,col in zip(xx,("left (kb)","right (kb)","parent","child")):
        ax.text(x,yy[0],col,ha="center",va="center",color=TEAL,fontsize=10.3,fontweight="bold")
    for y,vals in zip(yy[1:],selected):
        for j,(x,val) in enumerate(zip(xx,vals)):
            ax.text(x,y,f"{val:g}",ha="center",va="center",fontsize=10.3,
                    color=COPPER if vals[3]==1 and j==3 else INK)
    ax.plot([0,1],[.03,.03],lw=.75,c=MUTED)
    fig.text(.037,.048,"样本节点 0–3 分别是 A–D。边 6→5 跨越整个片段。",fontsize=9.2,color=MUTED)
    title(fig,.530,.368,"(f)  B 拷贝的局部祖先重组图（ARG）")
    ax=panel(fig,[.530,.085,.438,.244],(-.04,1.06),(-.08,1.05))
    B=(.04,.46); R2=(.245,.46); R1=(.45,.73)
    parents={4:(.68,.94),7:(.68,.55),8:(.68,.08)}
    def link(u,v,color):
        ax.plot([u[0],v[0]],[u[1],v[1]],c=color,lw=1.65,solid_capstyle="round")
    link(B,R2,INK);link(R2,R1,INK);link(R2,parents[8],MUTED)
    link(R1,parents[4],TEAL);link(R1,parents[7],STEEL)
    for q,name,offset in ((R2,r"$R_{7.5}$",(0,-11)),(R1,r"$R_4$",(0,10))):
        ax.scatter(*q,s=32,c=COPPER,zorder=3,marker="D")
        ax.annotate(name,q,xytext=offset,textcoords="offset points",ha="center",va="center",color=COPPER,fontsize=10)
    ax.scatter(*B,s=35,c=INK,zorder=4);ax.annotate("B",B,xytext=(0,6),textcoords="offset points",ha="center",va="bottom",fontsize=10.5,color=INK)
    for j,(u,point) in enumerate(parents.items()):
        ax.scatter(*point,s=22,c=colors[j],zorder=4)
        left,right=INTERVALS[j]
        ax.text(point[0]+.025,point[1],f"{u}   [{left:g}, {right:g}) kb",ha="left",va="center",fontsize=10.0,color=INK)
    fig.text(.530,.048,"向右回溯，菱形为重组节点。图示给出一种相容的祖先史。",fontsize=9.2,color=MUTED)
    with plt.rc_context({"figure.constrained_layout.use": False}):
        save_pub_fig(fig,"fig_ch01_05_arg_tree_sequence")
    plt.close(fig)


def globin_figure():
    fig=canvas(11.5,5.55)
    title(fig,.035,.945,"(a)  珠蛋白基因树上的复制与物种形成")
    title(fig,.57,.945,"(b)  沿两个叶端回溯到共同祖先")
    ax=panel(fig,[.035,.268,.507,.577],(-.22,8.33),(-.20,3.71))
    dup=(.62,1.5)
    branch=2.62;end=3.84
    labeled=[("人",r"$\alpha$",3.0),("小鼠",r"$\alpha$",2.0),
             ("人",r"$\beta$",1.0),("小鼠",r"$\beta$",0.0)]
    ax.plot([-.08,dup[0]],[1.5,1.5],color=INK,lw=1.9)
    for y, ys, col in ((2.50,(3,2),TEAL),(.5,(1,0),STEEL)):
        ax.plot([dup[0],dup[0],branch],[1.5,y,y],c=col,lw=2,
                solid_capstyle="round")
        for child in ys:
            ax.plot([branch,branch,end],[y,child,child],c=col,lw=2)
            ax.scatter(end,child,s=18,c=col,zorder=4)
        ax.scatter(branch,y,facecolors="white",edgecolors=INK,lw=1.55,s=55,zorder=4)
    ax.scatter(*dup,c=COPPER,marker="*",s=220,zorder=5,edgecolors="white",linewidths=.6)
    ax.text(.82,1.15,"祖先珠蛋白",color=COPPER,fontsize=9.6,ha="left",va="center")
    ax.text(1.63,2.69,r"$\alpha$ 支",color=TEAL,fontsize=10,ha="center")
    ax.text(1.63,.68,r"$\beta$ 支",color=STEEL,fontsize=10,ha="center")
    for species,symbol,y in labeled:
        ax.text(end+.15,y,f"{species} {symbol}-globin",fontsize=10.5,ha="left",va="center")
    # Three unambiguous pair spans; each arrow has short bilateral terminal caps.
    for x,low,letter,col in ((6.20,2.0,"1",TEAL),(7.02,1.0,"2",COPPER),(7.84,0.0,"3",STEEL)):
        arrow(ax,(x,low+.05),(x,2.95),col,style="<->",width=1.5,size=9)
        for y in (low,3.0):
            ax.plot([x-.12,x+.12],[y,y],c=col,lw=1.35)
        ax.text(x,3.35,letter,ha="center",va="center",fontsize=10.0,color="white",
                bbox=dict(boxstyle="circle,pad=.18",fc=col,ec="none"))
    right=panel(fig,[.57,.270,.406,.585])
    rows=[(TEAL,r"人 $\alpha$ 与小鼠 $\alpha$","直系同源（orthologs）",
           "共同祖先处为物种形成，可用于比较物种分歧。"),
          (COPPER,r"人 $\alpha$ 与人 $\beta$","种内旁系同源",
           "两基因在同一物种内，源于早于人鼠分歧的复制。"),
          (STEEL,r"人 $\alpha$ 与小鼠 $\beta$","跨物种旁系同源",
           "两基因虽来自不同物种，仍在祖先复制处分开。")]
    for i,(col,pair,relation,why) in enumerate(rows):
        top=.925-i*.329
        right.text(.042,top,str(i+1),color="white",fontsize=10.0,ha="center",va="center",
                   bbox=dict(boxstyle="circle,pad=.18",fc=col,ec="none"))
        right.text(.103,top,pair,ha="left",va="center",fontsize=12.2,color=INK,fontweight="bold")
        right.text(.103,top-.11,relation,ha="left",va="center",fontsize=11.2,color=col)
        right.text(.103,top-.214,why,ha="left",va="center",fontsize=9.6,color=MUTED)
        if i<2:
            right.plot([.005,.994],[top-.274]*2,c=MIST,lw=1.1)
    # Event legend and the point of reference used by the historical terms.
    leg=panel(fig,[.035,.159,.505,.070])
    leg.scatter(.025,.5,s=132,c=COPPER,marker="*")
    leg.text(.063,.5,"基因复制  Gene duplication",ha="left",va="center",fontsize=9.7)
    leg.scatter(.560,.5,s=52,facecolor="white",edgecolor=INK,lw=1.5)
    leg.text(.593,.5,"物种形成  Speciation",ha="left",va="center",fontsize=9.7)
    foot=panel(fig,[.035,.029,.94,.09]);foot.add_patch(Rectangle((0,0),1,1,color=MIST,lw=0))
    foot.text(.014,.50,"以人鼠物种分歧为参照，配对 2、3 均为 out-paralogs，只有该分歧之后的复制才会产生 in-paralogs。",fontsize=10.1,va="center",ha="left")
    fig.text(.57,.18,"每种各取一个代表性 α、β 拷贝，省略家族内部的后续复制。",color=MUTED,fontsize=9.2,va="center")
    with plt.rc_context({"figure.constrained_layout.use": False}):
        save_pub_fig(fig,"fig_ch02_01_ortholog_vs_paralog")
    plt.close(fig)


if __name__=="__main__":
    arg_figure()
    globin_figure()

