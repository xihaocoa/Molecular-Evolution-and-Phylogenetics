"""Seven numerical illustrations on tree inference and molecular clocks."""
from pathlib import Path
import itertools
import json
import math
import numpy as np
from scipy import integrate, optimize
from matplotlib.patches import Rectangle
from pub_fig import plt, PALETTE as P, save_pub_fig

INK, T, C, B, M, G, BG, W = [P[k] for k in ("Ink","Teal","Copper","Steel","Muted","Gold","Mist","WarmMist")]
TYPES = ["AB | CD", "AC | BD", "AD | BC"]
COLORS = [T,C,B]
STYLES = ["-","--","-."]
META = []
HERE = Path(__file__).resolve().parent

def layout(width, height, boxes):
    fig = plt.figure(figsize=(width,height),layout="none")
    return fig,[fig.add_axes(b) for b in boxes]

def head(ax, s):
    ax.set_title(s,loc="left",fontsize=13,weight="bold",pad=13)

def note(fig,s,x=.057,y=.052):
    fig.text(x,y,s,fontsize=9.7,color=M,ha="left",va="center")

def plain(ax,w=1,h=1):
    ax.set(xlim=(0,w),ylim=(0,h));ax.axis('off')

def line(ax,xy,color=INK,lw=1.8,**kw):
    x,y=zip(*xy);ax.plot(x,y,color=color,lw=lw,**kw)

def finish(fig, stem, title, caption):
    save_pub_fig(fig,stem);plt.close(fig)
    META.append(dict(stem=stem,title=title,caption=caption))

def fitch(col,pairs):
    tips={key:{value} for key,value in zip("ABCD",col)}
    def join(a,b):
        both=a&b
        return (both,0) if both else (a|b,1)
    left,n=join(tips[pairs[0][0]],tips[pairs[0][1]])
    right,m=join(tips[pairs[1][0]],tips[pairs[1][1]])
    root,k=join(left,right)
    return [left,right,root],n+m+k

def parsimony():
    cols=["AATT","AATT","GGCC","ATAT","TTTT","GGGA"]
    fig,axes=layout(11.55,4.58,[(.032,.205,.31,.67),(.385,.205,.27,.67),(.710,.205,.26,.67)])
    ax=axes[0]; head(ax,"(a)  六列教学比对");plain(ax,7.7,6)
    for j in range(6): ax.text(j+.98,5.45,str(j+1),ha="center",fontsize=10,color=M)
    for i,sample in enumerate("ABCD"):
        y=4.46-i*.80;ax.text(.20,y,sample,ha='center',va='center',weight='bold')
        for j,col in enumerate(cols):
            x=.98+j
            ax.add_patch(Rectangle((x-.44,y-.34),.88,.68,fc=W if j==0 else BG,ec="white"))
            ax.text(x,y,col[i],ha='center',va='center',color=C if j==0 else INK,weight='bold',fontsize=12)
    ax.text(.15,.67,'高亮列 1：A、B 为 A，C、D 为 T。',fontsize=9.4)
    for ax,pairs,letter in zip(axes[1:],[(("A","B"),("C","D")),(("A","C"),("B","D"))],"bc"):
        head(ax,f"({letter})  {''.join(pairs[0])} | {''.join(pairs[1])} 的状态集")
        plain(ax,1.12,1)
        states,score=fitch(cols[0],pairs)
        yy=[.86,.65,.39,.18]
        def drawset(x,y,s,color):
            ax.text(x,y,"{"+",".join(sorted(s))+"}",ha="center",va="center",color=color,weight="bold",fontsize=10.3,
                    bbox=dict(fc="white",ec="none",pad=.8),zorder=5)
        mids=[]
        for half in range(2):
            y1,y2=yy[2*half:2*half+2];mid=(y1+y2)/2;mids.append(mid)
            line(ax,[(.42,y1),(.42,y2)])
            for leaf,y in zip(pairs[half],(y1,y2)):
                line(ax,[(.42,y),(.81,y)])
                base=cols[0]["ABCD".index(leaf)]
                ax.text(.84,y,f"{leaf}  {base}",va="center",fontsize=10.8)
            line(ax,[(.11,mid),(.42,mid)])
            drawset(.42,mid,states[half],T)
        line(ax,[(.11,mids[0]),(.11,mids[1])])
        drawset(.11,sum(mids)/2,states[2],C)
        steps=[fitch(col,pairs)[1] for col in cols]
        ax.text(.012,.028,"逐列步数 "+" ".join(map(str,steps))+"   总计 "+str(sum(steps)),fontsize=9.5,weight="bold")
    assert [sum(fitch(col,p)[1] for col in cols) for p in [(("A","B"),("C","D")),(("A","C"),("B","D"))]]==[6,8]
    note(fig,"Fitch 自叶向根合并两个子集。有交集时取交集，交集为空时取并集并计 1 步。枝旁的花括号只展示第 1 列。")
    finish(fig,"fig_ch04_03_fitch_parsimony","Fitch 状态集与最简约步数",
           "四条教学序列共有六列。对每个位置从叶向根递推，两个子集相交时保留其交集，不相交时取并集并增加一步。图示位点 1，分裂 AB 与 CD 配对需要一步，AC 与 BD 配对需要两步。六列得分分别为 6 与 8。")

def logl(q, n0, m, nvar):
    return n0*np.log(.3281-.32*q)+m*np.log(.0081+.32*q)+(nvar-m)*np.log(.0081)

def cond_like(site,q,order):
    # Independent enumeration for a fixed site, including the two internal states.
    out=0.
    for i,j in itertools.product(range(2),repeat=2):
        pr=.5*(q if i!=j else 1-q)
        for x,k in zip([i,i,j,j],order):
            pr*=.1 if int(site[k])!=x else .9
        out+=pr
    return out

def profq(n0,m):
    return max(0.,min(.5,(.3281*m-.0081*n0)/(.32*(n0+m))))

def profiles():
    fig,(a,b)=layout(11.5,4.65,[(.085,.235,.335,.62),(.536,.235,.43,.62)])
    head(a,"(a)  120 列有序位点模式")
    cats=["0000","0011","0101","0110"];freq=[100,12,6,2]
    a.barh(np.arange(4),freq,color=[M,T,C,B],height=.58)
    for y,v in enumerate(freq):a.text(v+2,y,str(v),va="center",fontsize=10.5)
    a.set(yticks=np.arange(4),yticklabels=cats,xlim=(0,115),xlabel="比对列数");a.invert_yaxis();a.grid(axis="x",lw=.6);a.set_axisbelow(True)
    head(b,"(b)  对每种配对优化同一条内枝")
    bg=np.linspace(0,.38,360);q=-np.expm1(-2*bg)/2
    for k,m in enumerate(freq[1:]):
        qhat=profq(100,m); bhat=-np.log1p(-2*qhat)/2
        vals=logl(q,100,m,20);peak=logl(qhat,100,m,20)
        b.plot(bg,vals,color=COLORS[k],ls=STYLES[k],label=TYPES[k]+f"   {peak:.2f}")
        b.plot(bhat,peak,'o',ms=7,color=COLORS[k],mec="white",mew=.8,clip_on=False,zorder=4)
        order=[(0,1,2,3),(0,2,1,3),(0,3,1,2)][k]
        for test in (0,.097,.2):
            ref=sum(f*np.log(cond_like(s,test,order)) for s,f in zip(cats,freq))
            np.testing.assert_allclose(ref,logl(test,100,m,20))
    b.set(xlim=(0,.38),ylim=(-231,-196),xlabel="内枝长 b（替换/位点）",ylabel="自然对数似然")
    b.grid(axis="y",lw=.6);b.legend(loc="lower left",title="配对与最大对数似然",fontsize=9,title_fontsize=9)
    note(fig,"二态对称模型，四条末端枝的改变概率固定为 0.10。标记为各曲线最高点，AD | BC 的最大值位于 b = 0。")
    finish(fig,"fig_ch04_04_likelihood_profile","三个四叶拓扑的内枝似然剖面",
           r"在固定四条末端枝改变概率为 $0.1$ 的二态对称模型中，内枝改变概率为 $q=(1-e^{-2b})/2$。分别优化后，三个候选分裂的最大自然对数似然依次为 $-198.749,-206.025,-207.762$。第三种分裂的最高点落在星形树边界 $b=0$。")


def bootstrap():
    # 3 AB, 2 AC, 1 AD, 2 constant columns. Define an unresolved tie explicitly.
    kinds=np.array([0,0,0,1,1,2,3,3]);prob=np.bincount(kinds)/8
    lookup=["AB","AC","AD","—"]
    exact=np.zeros(4)
    for a in range(9):
        for b in range(9-a):
            for c in range(9-a-b):
                counts=[a,b,c,8-a-b-c]
                f=math.factorial(8)*math.prod(p**k/math.factorial(k) for p,k in zip(prob,counts))
                best=np.flatnonzero(np.array(counts[:3])==max(counts[:3]))
                exact[best[0] if len(best)==1 else 3]+=f
    assert np.isclose(exact.sum(),1)
    fig,(left,right)=layout(11.5,4.75,[(.045,.23,.46,.61),(.625,.23,.33,.61)])
    head(left,"(a)  按列有放回抽样");plain(left,10.8,5.7)
    original=np.arange(8);resampled=np.array([2,0,1,7,2,5,4,0])
    for top,arr,name in [(4.9,original,"原始"),(2.7,resampled,"重采样")]:
        left.text(.05,top-.35,name,fontsize=10.5,weight="bold",va="center")
        for j,k in enumerate(arr):
            x=1.85+j*1.12
            left.text(x,top,str(k+1),fontsize=9,ha="center",va="center",color=M)
            code=kinds[k]
            left.add_patch(Rectangle((x-.48,top-.98),.96,.62,fc=[T,C,B,M][code],ec="none"))
            left.text(x,top-.66,lookup[code],color="white",ha="center",va="center",fontsize=10)
    left.text(.08,.65,"本次示例：AB 5 列，AC 1 列，AD 1 列，常数 1 列。",fontsize=9.8)
    head(right,"(b)  对所有重采样结果求概率")
    labels=TYPES+["并列／未解析"];ys=np.arange(4);right.barh(ys,exact*100,color=COLORS+[M],height=.57)
    for y,f in enumerate(exact):right.text(100*f+.8,y,f"{100*f:.1f}%",va="center",fontsize=10.5)
    right.set(yticks=ys,yticklabels=labels,xlabel="重复抽样概率（%）",xlim=(0,70));right.invert_yaxis();right.grid(axis="x",lw=.6);right.set_axisbelow(True)
    note(fig,"AB 表示支持 AB | CD 的二对二位点，灰色为常数列。每份复制用最简约法选树，最优得分并列时保留未解析。")
    finish(fig,"fig_ch04_05_bootstrap_support","从比对列自举到分裂支持率",
           r"八个位点中，支持三种四叶分裂的列数为 3、2、1，另有两个常数位点。每份自举比对从原始八列有放回地抽八次，右图按多项分布完整枚举复制结果。并列时保留未解析，因此四项概率之和为一。条形表示在指定方法和并列规则下的自举支持率。")
    return exact

def posterior():
    n0=12;ms=[3,2,1];nv=sum(ms)
    prior=np.ones(3)/3
    maxl=max(logl(profq(n0,m),n0,m,nv) for m in ms)
    areas=np.array([integrate.quad(lambda u:2*np.exp(logl(u,n0,m,nv)-maxl),0,.5,epsabs=1e-13)[0] for m in ms])
    posterior_prob=prior*areas/np.dot(prior,areas)
    assert np.isclose(posterior_prob.sum(),1)
    q=np.linspace(0,.5,101)
    fig,(left,right)=layout(11.5,4.75,[(.085,.25,.405,.603),(.605,.25,.355,.603)])
    head(left,"(a)  在内枝参数上积分")
    for k,m in enumerate(ms):
        val=np.exp(logl(q,n0,m,nv)-maxl)
        left.plot(q,val,color=COLORS[k],ls=STYLES[k],label=TYPES[k])
    left.set(xlim=(0,.5),ylim=(0,1.04),xlabel="内枝改变概率 q",ylabel="相对似然");left.grid(axis="y",lw=.6);left.legend(fontsize=9.7)
    head(right,"(b)  从等权先验到拓扑后验")
    y=np.arange(3)
    right.barh(y,posterior_prob,color=COLORS,height=.48,zorder=2)
    right.axvline(1/3,color=M,ls="--",lw=1.3,zorder=3)
    for i,val in enumerate(posterior_prob):right.text(val+.013,i,f"{val:.3f}",va="center",fontsize=11)
    right.text(1/3,-.56,"先验 1/3",ha="center",va="center",color=M,fontsize=9.7)
    right.set(yticks=y,yticklabels=TYPES,xlim=(0,1),ylim=(2.6,-.85),xlabel="后验概率");right.grid(axis="x",lw=.6);right.set_axisbelow(True)
    note(fig,"18 列：0000 有 12 列，0011、0101、0110 各有 3、2、1 列。给定拓扑，四条末端枝改变概率固定为 0.10。",y=.112)
    note(fig,r"三种拓扑共用 $q\sim\mathrm{Uniform}(0,1/2)$，后验拓扑概率正比于先验概率乘以似然曲线下的面积。",y=.042)
    finish(fig,"fig_ch04_06_bayesian_tree_posterior","内枝积分与贝叶斯拓扑后验",
           r"对称二态模型包含 12 个全零位点，三种分裂对应的二对二位点分别有 3、2、1 个。对三种拓扑给等权先验，共用内枝参数 $q\sim\mathrm{Uniform}(0,1/2)$。在同一纵轴尺度上绘出似然曲线，其面积乘以先验密度 2 给出相对边际似然，归一化后得到右图后验概率。")
    return posterior_prob

def tree_panel(ax, xs, names, colors=None):
    R,U,A,Bleaf,Cleaf=xs
    yA,yB,yC=.84,.58,.23
    yu=(yA+yB)/2;yr=(yu+yC)/2
    if colors is None: colors=[T,T,T,B]
    for x1,x2,y,cc in [(R,U,yu,colors[0]),(U,A,yA,colors[1]),(U,Bleaf,yB,colors[2]),(R,Cleaf,yC,colors[3])]:
        line(ax,[(x1,y),(x2,y)],cc,2.3)
    line(ax,[(R,yC),(R,yu)],INK,1.6);line(ax,[(U,yB),(U,yA)],INK,1.6)
    ax.plot(R,yr,'o',ms=4,color=INK);ax.plot(U,yu,'o',ms=4,color=INK)
    lo,hi=ax.get_xlim()
    for xx,yy,ll in zip([A,Bleaf,Cleaf],[yA,yB,yC],names):
        ax.plot(xx,yy,'o',ms=3,color=INK)
        ax.text(xx+.023*(hi-lo), yy,ll,va="center",fontsize=9.8)
    ax.set_ylim(.08,1);ax.set_yticks([]);ax.spines["left"].set_visible(False)
    return yu

def identifiability():
    fig,(a,b)=layout(11.6,4.8,[(.058,.25,.37,.615),(.555,.25,.403,.615)])
    head(a,"(a)  同时采样的教学基因树")
    a.set_xlim(-.002,.043);tree_panel(a,(0,.018,.03,.03,.03),["槭树 A","槭树 B","槭树 C"])
    a.set(xticks=[0,.01,.02,.03],xlabel="从根累计的替换数（替换/位点）")
    a.text(.015,.98,"每条根到叶路径 b = 0.03",color=T,ha="center",fontsize=10)
    head(b,"(b)  速率与时间的等似然脊")
    times=np.linspace(.45,6.5,180);rates=np.linspace(.002,.035,175)
    tm,rr=np.meshgrid(times,rates);lam=1000*tm*rr
    dev=2*(lam-30-30*np.log(lam/30))
    b.contourf(tm,rr,dev,levels=[-.01,1,3.84],colors=["#B9D8D3",BG])
    b.plot(times,.03/times,color=T,lw=2.1)
    b.axvline(3,ls=":",color=C,lw=1.5)
    for xx,yy in [(1,.03),(3,.01),(6,.005)]:
        b.plot(xx,yy,'o',ms=6,mec="white",mew=.8,color=C if xx==3 else T,zorder=5)
    b.text(3.1,.028,"根龄校准 3 Myr",color=C,fontsize=9.8)
    b.text(3.15,.0106,"(3, 0.010)",color=C,fontsize=9.6)
    b.set(xlim=(.45,6.5),ylim=(.002,.035),xticks=[1,2,3,4,5,6],
          yticks=[.005,.010,.015,.020,.025,.030,.035],xlabel="经历时间 Δt（Myr）",ylabel="速率 r（替换/位点/Myr）")
    note(fig,r"用一条根到叶路径的教学计数 $K=30$、长度 $L=1000$ 演算，$K\sim\mathrm{Poisson}(Lr\Delta t)$。绿线满足 $r\Delta t=0.03$。",y=.108)
    note(fig,r"深浅两层为 $2(\ell_{\max}-\ell)\leq1$ 和 $\leq3.84$。根龄固定后，绿线与竖线的交点给出速率估计。",y=.041)
    finish(fig,"fig_ch05_01_rate_time_identifiability","序列尺度上的枝长与速率时间混淆",
           r"左图为同时采样的三条教学序列，每条根到叶路径长为每位点 $0.03$ 次替换。右图用单条路径上的计数模型演算：1000 个位点观察到 30 个事件时，所有满足 $r\Delta t=0.03$ 的参数组合达到同一最大似然。给定根龄 3 Myr 后得到每位点每百万年 $0.010$ 次替换的速率估计。")


def alternative_clocks():
    fig,axes=layout(11.6,4.65,[(.052,.285,.242,.56),(.376,.285,.245,.56),(.693,.285,.26,.56)])
    spans=np.array([3.,1.,1.,4.]);r1=np.repeat(.01,4);r2=np.array([.01,.02,.005,.015])
    for ax,vals,heading,clock in zip(axes,[spans,spans*r1,spans*r2],
                                  ["(a)  共同的时间树","(b)  严格分子钟","(c)  分支速率可变"],[None,r1,r2]):
        head(ax,heading)
        trunk,a,b,c=vals;xs=(0,trunk,trunk+a,trunk+b,c)
        if clock is None:
            ax.set_xlim(-.12,5.6);ax.set(xticks=[0,1,2,3,4],xticklabels=["4","3","2","1","0"],xlabel="距今（Ma）")
            yy=tree_panel(ax,xs,["A","B","C"])
            ax.text(1.45,yy+.07,"3 Myr",ha="center",color=T,fontsize=9.5)
            ax.text(2,.31,"4 Myr",ha="center",color=B,fontsize=9.5)
        else:
            ax.set_xlim(-.002,.071);ax.set(xticks=[0,.02,.04,.06],xlabel="从根累计的替换/位点")
            yy=tree_panel(ax,xs,["A","B","C"],[M,T,C,B])
            for x0,x1,y,lab,col in [(0,trunk,yy+.07,trunk,M),(trunk,trunk+a,.89,a,T),(trunk,trunk+b,.45,b,C),(0,c,.29,c,B)]:
                ax.text((x0+x1)/2,y,f"{lab:.3f}",ha="center",va="center",fontsize=8.8,color=col)
    note(fig,"三个槭树样本 A、B、C 同时采集。自根向前，内部枝及 A、B、C 三条末端枝的持续时间依次为 3、1、1、4 Myr。",y=.130)
    note(fig,"严格钟各枝 r = 0.010。变速示例中四枝的 r 依次为 0.010、0.020、0.005、0.015 替换/位点/Myr，横向长度为 b = rΔt。",y=.058)
    np.testing.assert_allclose([xs[2],xs[3],xs[4]],[.050,.035,.060])
    finish(fig,"fig_ch05_02_strict_relaxed_clock","同一时间树上的严格钟与变速分子钟",
           r"三个槭树样本同时采集，根龄 4 Ma，A、B 的共同祖先为 1 Ma。严格钟产生三条等长的根到叶遗传路径。指定四条枝分别具有不同速率后，由 $b_e=r_e\Delta t_e$ 算出的根到叶长度依次为 $0.050,0.035,0.060$ 替换/位点。图示一种分支速率实现。")

def temporal_signal():
    years=np.r_[np.arange(1900,1930,5),np.arange(1975,2005,5)]
    groups=np.repeat([0,1],6)
    # Fixed within-lineage residual ordering; neither lineage has a positive temporal slope.
    jitter=np.array([1,-2,1,-1,2,-1])*.00050
    dist=np.r_[.014+jitter,.028+jitter[::-1]]
    rng=np.random.default_rng(73144); reps=4999
    xc=years-years.mean();yc=dist-dist.mean();den=np.dot(xc,xc)
    obs=10000*np.dot(xc,yc)/den
    slopes=np.zeros((2,reps))
    for i in range(reps):
        p=rng.permutation(years)
        q=np.r_[rng.permutation(years[:6]),rng.permutation(years[6:])]
        slopes[:,i]=[10000*np.dot(u-u.mean(),yc)/den for u in (p,q)]
    ps=(1+np.sum(slopes>=obs-1e-12,axis=1))/(reps+1)
    fig,(a,b,c)=layout(11.65,4.9,[(.070,.245,.31,.597),(.458,.245,.216,.597),(.757,.245,.215,.597)])
    head(a,"(a)  年代与谱系相互混杂")
    xline=np.array([1897,2003])
    a.plot(xline, dist.mean()+(xline-years.mean())*obs/10000, color=M,ls="--",lw=1.45)
    for k,color,marker in [(0,T,"o"),(1,C,"^")]:
        sel=groups==k;x=years[sel];y=dist[sel]
        slope,intercept=np.polyfit(x,y,1)
        a.plot(x,slope*x+intercept,color=color,lw=1.6)
        a.scatter(x,y,color=color,s=26,marker=marker,zorder=3,label=["谱系 A","谱系 B"][k])
    a.set(xlabel="标本采集年份",ylabel="根到叶距离（替换/位点）",xlim=(1895,2005),ylim=(.009,.033),
          xticks=[1900,1930,1960,1990])
    a.legend(fontsize=9.4,loc="upper left");a.grid(axis="y",lw=.55);a.set_axisbelow(True)
    for ax,samples,title,cl in [(b,slopes[0],"(b)  跨谱系置换",B),(c,slopes[1],"(c)  谱系内置换",T)]:
        head(ax,title);ax.hist(samples,bins=19,color=cl,edgecolor="white",lw=.5)
        ax.axvline(obs,color=C,lw=2.0);ax.set(xlabel=r"斜率（$\times10^{-4}$/年）",ylabel="置换次数")
        if ax is b:
            ax.set_xlim(min(samples)*1.08,max(obs*1.18,max(samples)*1.04))
            ax.set_xticks([-1,0,1,2])
        else:
            ax.set_xticks([1.74,1.76,1.78,1.80])
        ax.text(.03,.93,"单侧 p = "+f"{ps[0 if ax is b else 1]:.4f}",transform=ax.transAxes,va="top",fontsize=9,
                bbox=dict(facecolor="white",edgecolor="none",pad=1.6))
    note(fig,f"12 份模拟植物馆藏标本，每谱系 6 份。合并回归斜率为 {obs:.2f} × $10^{{-4}}$ 替换/位点/年，橙线标出该观测斜率。",y=.128)
    note(fig,"每种规则置换 4,999 次，p = (1 + 大于等于观测值的次数)/5,000。两组采集年代分离，组内置换保留这种结构。",y=.052)
    assert ps[0]<.01 and .30<ps[1]<.70,(obs,ps)
    finish(fig,"fig_ch05_03_tipdating_temporal_signal","馆藏序列的时间信号与分组日期置换",
           r"两个模拟植物谱系的根到叶距离水平不同，采集年份分别集中于 1900--1925 和 1975--2000 年。图中将合并回归斜率与两种日期置换的结果比较。在谱系内置换保留了年代与谱系的关联，因此可以询问超出这一结构后是否仍有组内时间趋势。两种置换使用相同的斜率统计量，图中的橙线为观测值。")
    return obs, ps

if __name__=="__main__":
    parsimony()
    profiles()
    print("bootstrap",bootstrap())
    print("posterior",posterior())
    identifiability()
    alternative_clocks()
    print("dates",temporal_signal())
    (__import__("pub_fig").OUT / "all_methodsclock.json").write_text(json.dumps(META,ensure_ascii=False,indent=2),encoding="utf8")

