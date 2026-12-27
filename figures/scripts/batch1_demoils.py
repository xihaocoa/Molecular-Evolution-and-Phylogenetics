"""Teaching figures on demographic histories, site spectra, and lineage sorting."""
from pathlib import Path
import numpy as np
from matplotlib.lines import Line2D
from matplotlib.patches import Polygon, Rectangle
from matplotlib.transforms import blended_transform_factory
from pub_fig import plt, PALETTE as P, save_pub_fig

def tajima(counts):
    n = len(counts) + 1
    i = np.arange(1, n, dtype=float)
    a1 = (1/i).sum()
    a2 = (1/i**2).sum()
    b1 = (n + 1)/(3*(n-1))
    b2 = 2*(n*n+n+3)/(9*n*(n-1))
    e1 = (b1-1/a1)/a1
    e2 = (b2-(n+2)/(a1*n)+a2/a1**2)/(a1**2+a2)
    sites = sum(counts)
    pi = np.dot(counts,2*i*(n-i)/(n*(n-1)))
    return (pi-sites/a1)/np.sqrt(e1*sites+e2*sites*(sites-1))

def rooted_panel(ax, merges, history):
    nodes = {i:(i+1,0) for i in range(8)}
    for k,(one,two,t) in enumerate(merges,8):
        for child in (one,two):
            x,y = nodes[child]
            accent = ((history==1 and child<8) or (history==2 and k==14))
            color = P["Copper"] if history==1 and accent else P["Steel"] if accent else P["Teal"] if history==0 else P["Ink"]
            ax.plot([x,x],[y,t],c=color,lw=2 if accent else 1.55,solid_capstyle="butt")
        x1,x2 = nodes[one][0],nodes[two][0]
        ax.plot([x1,x2],[t,t],c=P["Ink"],lw=1.4)
        nodes[k] = ((x1+x2)/2,t)
    ax.scatter(range(1,9),np.zeros(8),s=10,zorder=3,color=P["Ink"])
    ax.set(xticks=range(1,9),yticks=[0,.5,1],yticklabels=["0","0.5","1"],
           xlim=(.5,8.5),ylim=(-.035,1.065),xlabel="单倍体样本编号")
    ax.spines["bottom"].set_visible(False)
    ax.tick_params(axis="x",length=0,pad=2)
    ax.tick_params(axis="y",length=3,labelsize=8.5)
    ax.set_axisbelow(True)
    ax.yaxis.grid(True,lw=.7,linestyle=":")

def panel_title(ax, letter, title):
    ax.set_title("("+letter+")  "+title,fontsize=12,loc="left",pad=7)

def demography():
    fig,axes=plt.subplots(2,3,figsize=(11.5,6.65),layout="none")
    fig.subplots_adjust(left=.068,right=.986,top=.884,bottom=.177,wspace=.26,hspace=.50)
    titles=["恒定群体","近期指数扩张或选择性清除后恢复","瓶颈收缩、平衡选择或亚群混合"]
    notes=["内、外枝均有累积时间","外枝延长，内部分枝集中在根附近","两组样本由深长内枝隔开"]
    mergers=[
      [(0,1,.13),(4,5,.22),(8,2,.36),(6,7,.42),(9,11,.58),(10,3,.74),(13,12,1.)],
      [(0,1,.78),(2,3,.81),(4,5,.84),(6,7,.87),(8,9,.91),(10,11,.95),(12,13,1.)],
      [(0,1,.07),(2,3,.12),(4,5,.09),(6,7,.11),(8,9,.21),(10,11,.25),(12,13,1.)]]
    spectra=np.array([[20,10,7,5,4,3,3],[39,6,3,2,1,1,0],[5,6,9,16,9,4,3]])
    assert np.all(spectra.sum(axis=1)==52)
    index=np.arange(1,8); expected=52/(np.sum(1/index)*index)
    stats=list(map(tajima,spectra))
    assert abs(stats[0])<.1 and stats[1]<0<stats[2]
    colors=[P["Teal"],P["Copper"],P["Steel"]]
    for j,(title,note,merges,counts,d) in enumerate(zip(titles,notes,mergers,spectra,stats)):
        a,b=axes[:,j]
        a.set_title("("+ "abc"[j] +")  "+title,fontsize=12,loc="left",y=1.108,pad=2)
        rooted_panel(a,merges,j)
        a.text(.0,.99,note,transform=a.transAxes,va="bottom",ha="left",fontsize=8.5,
               color=P["Muted"],backgroundcolor="white",clip_on=False)
        b.grid(axis="y",lw=.6,linestyle=":",zorder=0)
        b.set_axisbelow(True)
        b.bar(index,counts,width=.66,color=colors[j],zorder=2)
        b.plot(index,expected,color=P["Ink"],dashes=(3,2),lw=1.3,zorder=3)
        for i,y in enumerate(counts,1):
            b.annotate(str(y),(i,y),xytext=(0,3),textcoords="offset points",
                       va="bottom",ha="center",fontsize=8,color=P["Ink"],
                       bbox=dict(fc="white",ec="none",pad=.1,alpha=.86),zorder=4)
        b.set(xticks=index,yticks=[0,10,20,30,40],ylim=(0,45),xlim=(.45,7.55),
              xlabel=r"衍生等位基因拷贝数  $i$")
        panel_title(b,"def"[j],["近中性频谱","单例富集","中频变异富集"][j])
        b.text(.99,.98,rf"$D={d:+.3f}$",ha="right",va="top",transform=b.transAxes,
               color=colors[j],fontsize=11,weight="bold")
    axes[0,0].set_ylabel("相对祖先时间")
    axes[1,0].set_ylabel(r"位点数  $\xi_i$")
    fig.legend(handles=[Line2D([],[],color=P["Ink"],dashes=(3,2),lw=1.4,
                          label=r"中性参照   $\widehat{\theta}_W/i$")],
               loc="lower right",bbox_to_anchor=(.986,.032),borderaxespad=0,fontsize=9.5)
    fig.text(.068,.084,"上排为代表性系谱，根高各归一至 1。下排为独立的教学频谱，每份含 8 条拷贝、52 个分离位点。",fontsize=9.4)
    fig.text(.068,.045,"柱高用于计算 Tajima D，相同符号可由多种历史产生，瓶颈效应还取决于发生时间和恢复阶段。",fontsize=9.3,color=P["Muted"])
    with plt.rc_context({"figure.constrained_layout.use": False}):
        save_pub_fig(fig,"fig_ch01_03_demography_sfs_tajimaD")
    plt.close(fig)
    return stats

def tubes(ax):
    xh,xc,xg=0.,1.22,2.44
    half=.37
    left,right=xh-half,xg+half
    # The notches between descendant demes disappear at their divergence times.
    outline=[(left,0),(xh+half,0),(xh+half,6),(xc-half,6),(xc-half,0),
             (xc+half,0),(xc+half,8),(xg-half,8),(xg-half,0),(right,0),
             (right,10.55),(left,10.55)]
    pipe=Polygon(outline,facecolor=P["Muted"],alpha=.115,edgecolor="none",closed=True,zorder=0)
    ax.add_patch(pipe)
    ax.plot(*np.array(outline+[outline[0]]).T,lw=1.1,c=P["Muted"],alpha=.60,zorder=1)
    for y in [6,8]:
        ax.plot([left,right],[y,y],dashes=(2,3),lw=.8,c=P["Muted"],alpha=.7,zorder=1)
    ax.set(xlim=(-.62,2.99),ylim=(-.17,10.8),yticks=[0,2,4,6,8,10],
           xticks=[xh,xc,xg],xticklabels=["人\nHuman","黑猩猩\nChimp","大猩猩\nGorilla"])
    ax.tick_params(axis="x",length=0,pad=3)
    ax.tick_params(axis="y",length=3)
    ax.spines["bottom"].set_visible(False)
    ax.set_ylabel("距今时间（Ma）")
    ax.annotate("",(1.69,8),(1.69,6),xycoords="data",
                arrowprops=dict(arrowstyle="|-|",color=P["Muted"],lw=.8,mutation_scale=6,shrinkA=2,shrinkB=2))
    ax.text(1.74,7.0,"2 Myr",ha="left",va="center",fontsize=8.5,color=P["Muted"])

def path(ax,points,color,width=2.3):
    ax.plot(*np.asarray(points).T,c=P[color],lw=width,
            solid_capstyle="round",solid_joinstyle="round",zorder=3)

def dot(ax,x,y,age,labelside):
    ax.scatter([x],[y],s=31,c=P["Ink"],edgecolors="white",linewidths=.7,zorder=4)
    ax.annotate(age,(x,y),xytext=(7*labelside,6),textcoords="offset points",
                ha="left" if labelside==1 else "right",va="bottom",fontsize=8.4,
                color=P["Ink"],bbox=dict(fc="white",ec="none",alpha=.88,pad=.55))

def lineage_sorting():
    fig,axes=plt.subplots(1,2,figsize=(11.1,6.15),layout="none")
    fig.subplots_adjust(left=.07,right=.98,top=.84,bottom=.31,wspace=.26)
    for ax in axes:tubes(ax)
    a,b=axes
    panel_title(a,"a","基因座 1　人和黑猩猩先合并")
    panel_title(b,"b","基因座 2　冲突拓扑与不完全谱系分选")
    path(a,[(0,0),(0,6),(.75,7.2)],"Teal")
    path(a,[(1.22,0),(1.22,6),(.75,7.2)],"Teal")
    path(a,[(.75,7.2),(.75,8),(1.47,9.45)],"Teal")
    path(a,[(2.44,0),(2.44,8),(1.47,9.45)],"Steel")
    path(a,[(1.47,9.45),(1.47,10.22)],"Ink")
    dot(a,.75,7.2,"7.2 Ma",1);dot(a,1.47,9.45,"9.45 Ma",1)
    path(b,[(0,0),(0,8),(.12,8.90),(1.10,9.85)],"Teal")
    path(b,[(1.22,0),(1.22,8),(1.90,8.80)],"Copper")
    path(b,[(2.44,0),(2.44,8),(1.90,8.80)],"Steel")
    path(b,[(1.90,8.80),(1.10,9.85)],"Copper")
    path(b,[(1.10,9.85),(1.10,10.30)],"Ink")
    dot(b,1.90,8.80,"8.8 Ma",1);dot(b,1.10,9.85,"9.85 Ma",1)
    for ax in axes:
        ax.scatter([0,1.22,2.44],[0]*3,s=20,facecolors="white",
                   edgecolors=P["Ink"],linewidths=1.2,zorder=5)
    fig.text(.07,.215,r"在 6–8 Ma 内合并：  $1-e^{-\tau}=0.632$",fontsize=11,color=P["Teal"])
    fig.text(.07,.161,r"一致拓扑总概率：  $1-\frac{2}{3}e^{-\tau}=0.755$",fontsize=11)
    fig.text(.575,.215,r"此特定冲突拓扑：  $\frac{1}{3}e^{-\tau}=0.123$",fontsize=11,color=P["Copper"])
    fig.text(.575,.161,r"若三支均进入深祖先池，任一首对概率为 $1/3$。",fontsize=10.4)
    fig.text(.07,.081,r"灰色管道为物种群体，6 与 8 Ma 为教学设定。示例采用 $\Delta t=2$ Myr、世代时长 $g=25$ 年、二倍体祖先 $N_e=40{,}000$。",fontsize=9.4)
    fig.text(.07,.035,r"内部物种枝 $\tau=\Delta t/(2N_e g)=1$ 个溯祖单位。分歧时刻固定，同一祖先池内的各对谱系具有相同合并率。",fontsize=9.4,color=P["Muted"])
    with plt.rc_context({"figure.constrained_layout.use": False}):
        save_pub_fig(fig,"fig_ch01_04_structured_coalescent_ils")
    plt.close(fig)

if __name__=="__main__":
    print("Tajima D:",demography())
    lineage_sorting()

