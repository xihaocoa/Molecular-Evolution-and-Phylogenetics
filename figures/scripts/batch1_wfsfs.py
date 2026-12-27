"""Forward / backward genealogy and site frequency spectrum illustrations."""
import numpy as np
from scipy.special import comb
from matplotlib.patches import Rectangle
from matplotlib.lines import Line2D
from pub_fig import PALETTE as C, plt, save_pub_fig

INK, TEAL, COPPER = C["Ink"], C["Teal"], C["Copper"]
MUTED, STEEL = C["Muted"], C["Steel"]


def panel_heading(ax, letter, title, description):
    ax.text(0, 1.145, f"({letter}) {title}", transform=ax.transAxes, va="bottom",
            ha="left", fontsize=13, fontweight="bold", clip_on=False)
    ax.text(0, 1.075, description, transform=ax.transAxes, va="bottom",
            ha="left", fontsize=9.7, color=MUTED, clip_on=False)


def sample_wf():
    """Condition an actual 8-generation neutral WF draw on the illustrated event history.
    Reorder arbitrary copy IDs within each generation by parental display order.
    This layout step changes neither the map nor the sampling probabilities.
    """
    rng = np.random.default_rng(173112)
    for _ in range(750000):
        parent = rng.integers(10, size=(8, 10))
        tips = rng.choice(10, 4, replace=False)
        history = [tips]
        for step in parent[::-1]:
            history.append(step[history[-1]])
        paths = np.array(history[::-1])
        if [len(set(row)) for row in paths] != [1,1,2,2,2,3,3,4,4]:
            continue
        if sorted(np.unique(paths[4],return_counts=True)[1]) != [2,2]:
            continue
        ranks = np.zeros((9,10),dtype=int)
        ranks[0] = np.arange(10)
        for t,step in enumerate(parent,1):
            order=np.argsort(ranks[t-1,step],kind="stable")
            ranks[t,order]=np.arange(10)
        order=np.argsort(ranks[8,tips])
        paths=paths[:,order]
        if paths[6,0]!=paths[6,1]:
            ranks=9-ranks
            paths=paths[:,::-1]
        coords=ranks[8,paths[8]]
        if min(np.diff(coords)) < 2 or np.ptp(coords)<7:
            continue
        assert paths[6,0]==paths[6,1] and paths[4,2]==paths[4,3]
        return parent,paths,ranks
    raise RuntimeError("WF sample not found")


def draw_wf():
    parent,paths,ranks=sample_wf()
    fig, (a,b)=plt.subplots(1,2,figsize=(11.5,5.55),
                            gridspec_kw={"width_ratios":[1.05,1]},layout="none")
    fig.subplots_adjust(left=.073,right=.989,top=.81,bottom=.237,wspace=.17)
    panel_heading(a,"a","Wright–Fisher 世代抽样","每代 $2N=10$ 条单倍体拷贝｜第 8 代抽取 $n=4$ 条")
    panel_heading(b,"b","提取样本的溯祖时间树","从上向下回溯同一样本，合并率采用 Kingman 连续时间近似")
    live = [set() for _ in range(9)]
    live[-1]=set(range(10))
    for t in range(8,0,-1):
        live[t-1]={int(parent[t-1,j]) for j in live[t]}
    for t in range(1,9):
        for child,anc in enumerate(parent[t-1]):
            x,y = (ranks[t-1,anc],ranks[t,child]),(t-1,t)
            if child in live[t]:
                a.plot(x,y,c=MUTED,lw=.8,alpha=.68,zorder=1)
            else:
                a.plot(x,y,c=MUTED,lw=.68,alpha=.42,ls=(0,(2.3,2.4)),zorder=1)
    for t in range(9):
        a.scatter(ranks[t],np.repeat(t,10),s=18,
                  facecolor="white",edgecolor=MUTED,linewidth=.8,zorder=2)
    for t in range(2,9):
        for group,col in [(range(2),TEAL),(range(2,4),COPPER)]:
            for j in set(paths[t,list(group)]):
                par=parent[t-1,j]
                a.plot([ranks[t-1,par],ranks[t,j]],[t-1,t],c=col,lw=2.15,zorder=3)
                a.scatter(ranks[t,j],t,s=21,facecolor=col,edgecolor="white",lw=.5,zorder=4)
    for j in [0,2]:
        t=[6,4][j//2]
        a.scatter(ranks[t,paths[t,j]],t,s=47,facecolor=[TEAL,COPPER][j//2],
                  edgecolor="white",lw=1.1,zorder=6)
    a.scatter(ranks[1,paths[1,0]],1,s=61,facecolor=INK,ec="white",lw=1.1,zorder=6)
    for i,j in enumerate(paths[8]):
        a.text(ranks[8,j],8.26,rf"$s_{i+1}$",ha="center",color=[TEAL,COPPER][i//2])
    a.set_xlim(-.42,9.42);a.set_ylim(-.25,8.72)
    a.set_yticks(range(9));a.set_ylabel("正向世代  "+r"$t$")
    a.set_xticks([]);a.spines['bottom'].set_visible(False)
    a.spines['left'].set_color(MUTED);a.tick_params(axis='y',length=3,pad=4)
    a.text(0,-.13,"灰虚线：至第 8 代已无后代　｜　灰实线：其余未高亮祖系",
           transform=a.transAxes,color=MUTED,va="top",fontsize=8.9)
    a.text(0,-.245,"第 6 代合并 "+r"$s_1,s_2$"+"，第 4 代合并 "+r"$s_3,s_4$"+
           "，第 1 代为四者的最近共同祖先。",transform=a.transAxes,va="top",fontsize=8.8)
    b.set_xlim(-.23,6.47);b.set_ylim(-.25,8.72)
    b.set_xticks([]);b.set_yticks([1,4,6,8]);b.set_ylabel("正向世代  "+r"$t$")
    b.spines['bottom'].set_visible(False);b.spines['left'].set_color(MUTED)
    b.tick_params(axis='y',length=3,pad=4)
    br=[.15,1.00,1.90,2.75]
    for ix,(ix1,ix2,merge_t,col) in enumerate([(0,1,6,TEAL),(2,3,4,COPPER)]):
        left,right=br[ix1],br[ix2]; mid=(left+right)/2
        b.plot([left,left,right,right],[8,merge_t,merge_t,8],c=col,lw=2.5)
        b.plot([mid,mid],[merge_t,1],c=col,lw=2.5)
        b.scatter(mid,merge_t,s=36,c=col,edgecolor='white',lw=.7,zorder=5)
        for j in (ix1,ix2):
            b.scatter(br[j],8,s=24,c=col,zorder=4)
            b.text(br[j],8.26,rf"$s_{j+1}$",ha='center',color=col)
    centers=[np.mean(br[:2]),np.mean(br[2:])]
    b.plot(centers,[1,1],c=INK,lw=2.5)
    b.scatter(np.mean(centers),1,c=INK,s=43,zorder=5)
    b.text(np.mean(centers),.36,"MRCA",ha="center",fontsize=8.4,color=MUTED)
    rates={4:r"\binom{4}{2}/(2N_e)",3:r"\binom{3}{2}/(2N_e)",2:r"1/(2N_e)"}
    for k,low,high in [(4,6,8),(3,4,6),(2,1,4)]:
        mid=(low+high)/2
        b.plot([3.05,3.05],[low+.04,high-.04],lw=1.2,c=MUTED)
        for y in (low,high):b.plot([3.02,3.14],[y,y],c=MUTED,lw=1)
        b.text(3.27,mid+.25,rf"$T_{k}={high-low}$ 代",va="center",fontsize=10.4)
        b.text(3.27,mid-.26,rf"$k={k}$ 支，$\lambda_{k}={rates[k]}$",va="center",
               fontsize=8.8,color=MUTED)
    b.text(0,-.13,r"本例 $T_2/H=3/7$。常群体 Kingman 模型给出 $\mathrm{E}[T_k]=2N_e/\binom{k}{2}$。",
           transform=b.transAxes,va="top",fontsize=8.9)
    b.text(0,-.245,r"均值之比 $\mathrm{E}[T_2]/\mathrm{E}[H_n]=n/[2(n-1)]$："+r"$n=4$ 为 $2/3$，$n\to\infty$ 趋于 $1/2$。",
           transform=b.transAxes,va="top",fontsize=8.8)
    assert np.isclose(1/comb(2,2)/sum(1/comb(k,2) for k in [4,3,2]),2/3)
    save_pub_fig(fig,"fig_ch01_01_wf_to_coalescent");plt.close(fig)


def draw_sfs():
    fig, axes=plt.subplots(1,3,figsize=(11.5,4.7),layout="none",
                           gridspec_kw={"width_ratios":[1.05,1.01,.97]})
    fig.subplots_adjust(left=.03,right=.98,top=.79,bottom=.235,wspace=.27)
    tree,matrix,sfs=axes
    panel_heading(tree,"a","基因树上的突变","无限位点模型，每个突变仅发生一次")
    panel_heading(matrix,"b","二态比对矩阵","每列是一个位点，每行是一条样本序列")
    panel_heading(sfs,"c","未折叠位点频谱","按衍生态的拷贝数分箱")
    tree.set_axis_off();tree.set_xlim(-.02,1.26);tree.set_ylim(-.7,5.98)
    tip={str(i): (1.0,6-i) for i in range(1,7)}
    children={"root":("12","3456"),"12":("1","2"),
              "3456":("34","56"),"34":("3","4"),"56":("5","6")}
    nodes=dict(tip)
    for key,x in [("12",.53),("34",.71),("56",.68),("3456",.43),("root",.065)]:
        y=sum(nodes[i][1] for i in children[key])/2
        nodes[key]=(x,y)
    for node,(l,r) in children.items():
        x,y=nodes[node];yl,yr=nodes[l][1],nodes[r][1]
        tree.plot([x,x],[yl,yr],c=INK,lw=1.5)
        for j in [l,r]:tree.plot([x,nodes[j][0]],[nodes[j][1]]*2,c=INK,lw=1.5)
    tree.plot([0,nodes["root"][0]], [nodes["root"][1]]*2,c=INK,lw=1.5)
    for j,(x,y) in tip.items():
        tree.text(x+.047,y,"样本 "+j,ha="left",va="center",fontsize=9.4)
    mutations=[("1",.80),("3",.83),("6",.84),("12",.30),("3456",.25)]
    def leaves(child):
        return {int(child)} if child in tip else set.union(*(leaves(t) for t in children[child]))
    for j,(branch,x) in enumerate(mutations,1):
        y=nodes[branch][1]
        tree.scatter(x,y,c=COPPER,marker="*",s=115,ec="white",lw=.6,zorder=3)
        tree.text(x,y+.19,rf"$m_{j}$",color=COPPER,va="bottom",ha="center",fontsize=10.4)
    carriers=[leaves(branch) for branch,_ in mutations]
    data=np.array([[int(i in col) for col in carriers] for i in range(1,7)])
    counts=data.sum(axis=0)
    assert np.array_equal(counts,[1,1,1,2,4])
    matrix.set_xlim(-1.35,4.68);matrix.set_ylim(-.67,6.73);matrix.axis('off')
    for j,n in enumerate(counts):
        matrix.text(j,6.28,rf"$m_{j+1}$",ha='center',va='center',fontsize=10.4)
        matrix.text(j,5.64,str(n),ha='center',va='center',color=COPPER,fontsize=9.5)
    matrix.text(-.68,5.65,"携带数",ha='right',va='center',color=COPPER,fontsize=8.5)
    for i in range(6):
        y=4.72-i*.93
        matrix.text(-.69,y,str(i+1),ha='right',va='center',fontsize=10.5)
        for j in range(5):
            d=data[i,j]
            matrix.add_patch(Rectangle((j-.455,y-.426),.91,.852,
                                       facecolor=COPPER if d else '#E8ECEE',edgecolor='none'))
            matrix.text(j,y,str(d),ha='center',va='center',
                        fontsize=10.5,color='white' if d else MUTED)
    matrix.text(-1.25,2.4,"样本",rotation=90,ha='center',va='center',fontsize=9)
    freq=np.arange(1,6);observed=np.bincount(counts,minlength=6)[1:6]
    theta=counts.size/sum(1/freq)
    assert np.array_equal(observed,[3,1,0,1,0]) and np.isclose(sum(theta/freq),5)
    sfs.bar(freq,observed,.57,facecolor=TEAL,edgecolor='none',zorder=2)
    sfs.plot(freq,theta/freq,color=STEEL,ls='--',marker='o',ms=4.2,mfc='white',
             mec=STEEL,lw=1.8,zorder=3)
    for x,value in zip(freq,observed):
        sfs.text(x,value+.10,str(value),ha='center',va='bottom',color=TEAL,fontsize=9.6)
    sfs.set(xlim=(.52,5.48),ylim=(0,3.68));sfs.set_xticks(freq);sfs.set_yticks(range(4))
    sfs.set_xlabel(r"衍生拷贝数 $i$");sfs.set_ylabel(r"位点数 $\xi_i$",labelpad=4)
    sfs.yaxis.grid(True,zorder=0);sfs.tick_params(axis='both',length=3)
    tree.text(0,-.33,"星号表示突变，其全部后代继承该衍生态。",transform=tree.transAxes,fontsize=8.7,color=MUTED)
    matrix.text(0,-.33,"灰底 0 为祖先态，铜底 1 为衍生态。",transform=matrix.transAxes,fontsize=8.7,color=MUTED)
    sfs.text(0,-.33,r"虚线为中性期望 $\hat{\theta}_W/i$，$\hat{\theta}_W=5/\sum_{j=1}^{5}(1/j)=2.19$。",
             transform=sfs.transAxes,fontsize=8.6,color=STEEL)
    save_pub_fig(fig,"fig_ch01_02_genealogy_to_sfs");plt.close(fig)


if __name__=="__main__":
    draw_wf();draw_sfs()

