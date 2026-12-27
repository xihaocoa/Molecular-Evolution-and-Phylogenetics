"""Six worked figures on tree-aware model evaluation and retrospective surveillance."""
import json
from pathlib import Path

import numpy as np
from scipy.optimize import minimize_scalar
from matplotlib.patches import Rectangle, FancyArrowPatch
from pub_fig import plt, PALETTE, save_pub_fig

INK, TEAL, COPPER, STEEL, GOLD, MUTED, MIST, WARM = (PALETTE[x] for x in
    ("Ink", "Teal", "Copper", "Steel", "Gold", "Muted", "Mist", "WarmMist"))
ROOT = Path(__file__).resolve().parent
captions = []

def fig_panel(w=11.3,h=4.65):
    return plt.figure(figsize=(w,h),layout="none")

def axis(fig,loc,free=False):
    ax=fig.add_axes(loc)
    if free:
        ax.set_xlim(0,1); ax.set_ylim(0,1); ax.set_axis_off()
    return ax

def heading(fig,x,y,letter,title):
    fig.text(x,y,"("+letter+")  "+title,va="top",ha="left",weight="bold",fontsize=13,color=INK)

def put(ax,x,y,label,**kw):
    opt=dict(va="center",ha="left",color=INK,fontsize=10)
    opt.update(kw)
    return ax.text(x,y,label,**opt)

def finish(fig,stem,title,caption):
    save_pub_fig(fig,stem)
    plt.close(fig)
    captions.append(dict(stem=stem,title=title,caption=caption))

def plot_validation():
    # A fixed synthetic dataset. The four observations per lineage have equal offsets.
    means=np.array([8.,17.,10.,21.])
    trait=means[:,None]+np.array([-1.2,-.3,.4,1.1])[None,:]
    groups=np.broadcast_to(np.arange(4)[:,None],trait.shape)
    rng=np.random.default_rng(128)
    folds_within=np.stack([rng.permutation(4) for _ in range(4)])
    folds_block=groups.copy()

    def scores(folds):
        maes=[]
        for k in range(4):
            test=(folds==k); train=~test
            assert test.sum()==4
            errors=[]
            for g,val in zip(groups[test],trait[test]):
                same=train&(groups==g)
                estimate=trait[same].mean() if same.any() else trait[train].mean()
                errors.append(abs(val-estimate))
            maes.append(np.mean(errors))
        return np.array(maes)

    s1,s2=scores(folds_within),scores(folds_block)
    fig=fig_panel(11.55,4.5)
    xs=(.025,.336)
    for col,(xf,folds,ttl) in enumerate(zip(xs,[folds_within,folds_block],
                                     ["同一谱系内随机分折","整条谱系留出"])):
        heading(fig,xf,.97,"ab"[col],ttl)
        ax=axis(fig,[xf,.215,.292,.64],True)
        put(ax,.01,1.0,"第 1 折（训练 12 株，测试 4 株）",fontsize=9.3,color=MUTED)
        for j in range(4):
            put(ax,.33+.168*j,.84,str(j+1),ha="center",color=MUTED)
        for i in range(4):
            yy=.655-i*.17
            put(ax,.012,yy,"谱系 "+chr(65+i),color=MUTED)
            for j in range(4):
                xx=.33+.168*j;test=(folds[i,j]==0)
                ax.plot(xx,yy,marker="^" if test else "o",ms=13 if test else 12,
                        mfc=COPPER if test else MIST,mec=COPPER if test else TEAL,mew=1)
        put(ax,.01,-.015,"同谱系近缘植株的性状相关",fontsize=9.2,color=MUTED)
    heading(fig,.66,.97,"c","同一预测规则的绝对误差")
    ax=axis(fig,[.708,.24,.263,.49])
    xpos=np.arange(2)
    for k,ss in enumerate((s1,s2)):
        ax.scatter(np.arange(4)*.046-.069+k,ss,s=32,c=STEEL,edgecolors="white",linewidth=.5,zorder=4)
        ax.plot([k-.19,k+.19],[ss.mean()]*2,color=TEAL,lw=2.5,zorder=2)
        ax.text(k,ss.max()+.75,f"平均 {ss.mean():.2f}",ha="center",fontsize=10.3,color=TEAL)
    ax.set(xticks=xpos,xticklabels=["谱系内分折","留出谱系"],ylabel="平均绝对误差（mm）",
           xlim=(-.45,1.45),ylim=(0,13.8))
    ax.grid(axis="y",alpha=.23)
    fig.text(.026,.115,"圆形  训练株     三角  留出株       四个教学植物谱系各含 4 株。表型为模拟叶宽，谱系均值依次为 8、17、10、21 mm。",color=INK,fontsize=9.7)
    fig.text(.026,.046,"预测已见谱系时取该谱系训练均值，遇到新谱系取全体训练均值。每个点为一折，横线为四折均值。",color=MUTED,fontsize=9.6)
    finish(fig,"fig_ch10_02_phylo_leakage","亲缘结构与交叉验证的目标",
           "四个模拟植物谱系各有四株，预测量是叶宽。第一个方案在每个谱系内打乱并分成四折，第二个按谱系分折。两个方案使用同一预测规则和相同的训练、测试株数。四折平均绝对误差分别为 "+f"{s1.mean():.2f} 和 {s2.mean():.2f} mm。对已有谱系内的新植株与全新谱系的泛化能力是两个不同的估计目标。")
    return s1,s2

def quartet_labels(successes,seed):
    # Balanced topologies; labels are constructed independently for the calibration and test sets.
    probs=[];labels=[];bands=[]
    r=np.random.default_rng(seed)
    for i,(q,hit) in enumerate(zip([.46,.56,.70,.80,.94],successes)):
        winner=np.repeat(np.arange(3),20)
        r.shuffle(winner)
        correct=np.zeros(60,dtype=bool);correct[:hit]=True;r.shuffle(correct)
        alt=np.tile([1,2],30);r.shuffle(alt)
        y=np.where(correct,winner,(winner+alt)%3)
        p=np.full((60,3),(1-q)/2)
        p[np.arange(60),winner]=q
        probs.append(p);labels.append(y);bands.extend([i]*60)
    return np.vstack(probs),np.concatenate(labels),np.array(bands)

def temperature_probs(p,T):
    a=p**(1/T)
    return a/a.sum(axis=1,keepdims=True)

def plot_calibration():
    pcal,ycal,gcal=quartet_labels([25,28,32,38,43],235)
    prob,y,g=quartet_labels([26,30,35,39,44],981)
    loss=lambda T: -np.log(temperature_probs(pcal,T)[np.arange(len(ycal)),ycal]).mean()
    T=minimize_scalar(loss,bounds=(.25,8),method="bounded").x
    aft=temperature_probs(prob,T)
    y1=np.eye(3)[y]
    brier=lambda p: ((p-y1)**2).sum(axis=1).mean()
    b0,b1=brier(prob),brier(aft)
    assert np.all(aft.argmax(axis=1)==prob.argmax(axis=1))
    conf=np.array([prob[g==i].max(axis=1).mean() for i in range(5)])
    conf1=np.array([aft[g==i].max(axis=1).mean() for i in range(5)])
    acc=np.array([(prob[g==i].argmax(axis=1)==y[g==i]).mean() for i in range(5)])
    fig=fig_panel(11.35,4.65)
    heading(fig,.012,.97,"a","一个四叶样本的三个拓扑概率")
    ax=axis(fig,[.095,.26,.325,.53])
    raw=np.asarray([[.8,.1,.1]])
    xx=np.arange(3)
    ax.bar(xx-.16,raw[0],width=.30,color=COPPER,label="原始预测")
    ax.bar(xx+.16,temperature_probs(raw,T)[0],width=.30,color=TEAL,label="温度校准")
    ax.set(ylim=(0,1.02),xticks=xx,xticklabels=["AB | CD","AC | BD","AD | BC"],ylabel="模型赋予的概率")
    ax.legend(loc="upper right",fontsize=9.3);ax.grid(axis="y",alpha=.22)
    for i,pi in enumerate(temperature_probs(raw,T)[0]):
        ax.text(i+.16,pi+.035,f"{pi:.2f}",ha="center",fontsize=8.8,color=TEAL)
    heading(fig,.506,.97,"b","留出测试集的置信度与正确率")
    bx=axis(fig,[.585,.26,.359,.53])
    bx.plot([.32,1],[.32,1],ls="--",lw=1,color=MUTED)
    for i in range(5):
        bx.annotate("",xy=(conf1[i],acc[i]),xytext=(conf[i],acc[i]),
                    arrowprops=dict(arrowstyle="-|>",color=MUTED,linewidth=1,shrinkA=2,shrinkB=1))
    bx.scatter(conf,acc,s=38,facecolors="white",edgecolors=COPPER,lw=1.5,label="校准前",zorder=4)
    bx.scatter(conf1,acc,s=35,c=TEAL,label="校准后",zorder=5)
    bx.set(xlim=(.32,1),ylim=(.32,1),xticks=[.4,.6,.8,1],yticks=[.4,.6,.8,1],
           xlabel="预测首选拓扑的概率",ylabel="该组首选拓扑的正确率")
    bx.grid(alpha=.2);bx.legend(loc="upper left",fontsize=9.2)
    fig.text(.018,.117,f"合成数据分为校准集 300 例与独立测试集 300 例。温度 T = {T:.2f} 由校准集对数损失选出，测试集中每组 60 例。",fontsize=9.8)
    fig.text(.018,.045,f"测试集三分类 Brier 得分从 {b0:.3f} 降至 {b1:.3f}（每例对三类的概率误差平方求和后取均值）。拓扑首选顺序保持不变。",fontsize=9.7,color=MUTED)
    finish(fig,"fig_ch10_03_ai_tree_calibration","四叶拓扑预测的置信度校准",
           "三分类合成预测使用互斥的四叶分裂。以校准集上的负对数似然选择温度 $T$，随后在留出测试集比较预测首选拓扑的概率与组内命中率。温度变换为 $p'_j=p_j^{1/T}/\\sum_k p_k^{1/T}$。三类 Brier 得分定义为每例三个类别的平方误差之和再取平均，数值越小表示概率预测越准确。")
    return T,b0,b1

def plot_masked():
    names=["拟南芥 A","荠菜 B","豌豆 C","大豆 D"]
    seqs=["ACGTACAACCGT","ACGTACAACCAT","TAGTGTGGTTGC","TAATGTGGTTGT"]
    x=np.array([list(a) for a in seqs]);i,j=0,2
    bases="ACGT";counts=np.array([np.sum(x[1:,j]==b) for b in bases])
    p=(counts+1)/(sum(counts)+4);loss=-np.log(p[bases.index(x[i,j])])
    def dist(m,n): return int((x[m,6:]!=x[n,6:]).sum())
    sums=[dist(0,1)+dist(2,3),dist(0,2)+dist(1,3),dist(0,3)+dist(1,2)]
    assert list(counts)==[1,0,2,0] and np.argmin(sums)==0
    fig=fig_panel(11.55,5.05)
    heading(fig,.021,.975,"a","掩去一个碱基，记录同列证据")
    ax=axis(fig,[.015,.41,.58,.43],True)
    ax.set(xlim=(-3.6,12.15),ylim=(-.66,4.45))
    for row,name in enumerate(names):
        yy=3-row; put(ax,-.83,yy,name,ha="right",fontsize=9.6)
        for col,ch in enumerate(x[row]):
            cx=col+(.42 if col>=6 else 0)
            masked=row==0 and col==j
            color=(TEAL if masked else (MIST if col==j else (WARM if col>=6 else "white")))
            ax.add_patch(Rectangle((cx-.46,yy-.4),.92,.8,facecolor=color,
                                   edgecolor="none" if col>=6 or col==j else "#DFE7E6",lw=.35))
            put(ax,cx,yy,"?" if masked else ch,ha="center",color="white" if masked else INK,
                family="DejaVu Sans Mono",weight="bold",fontsize=11)
    for col in range(12):
        cx=col+(.42 if col>=6 else 0)
        put(ax,cx,4.0,str(col+1),ha="center",color=MUTED,fontsize=8.4)
    fig.text(.03,.329,"碱基顺序 A、C、G、T    观察计数 (1, 0, 2, 0)",fontsize=10.8)
    fig.text(.03,.254,"每种碱基加 1 个伪计数，预测概率为 (2, 1, 3, 1) / 7。",fontsize=10.6)
    fig.text(.03,.179,f"揭示真值 G 后，该位点的对数损失为 -ln(3/7) = {loss:.3f}。",fontsize=10.6,color=TEAL)
    heading(fig,.62,.975,"b","用独立保留列检查树形")
    bx=axis(fig,[.705,.395,.25,.41])
    order=np.arange(3)[::-1]
    bx.barh(order,sums,color=[TEAL,MUTED,MUTED],height=.5)
    bx.set(xlim=(0,max(sums)+2),yticks=order,yticklabels=["AB | CD","AC | BD","AD | BC"],
           xticks=[0,2,4,6,8,10],xlabel="两对序列的错配数之和")
    for y,v in zip(order,sums):bx.text(v+.15,y,str(v),va="center",color=INK,fontsize=10)
    bx.grid(axis="x",alpha=.2)
    fig.text(.625,.211,"第 7–12 列的最小距离和支持 AB | CD，",fontsize=10.3)
    fig.text(.625,.150,"与预设教学参考树一致。",fontsize=10.3,color=TEAL)
    fig.text(.025,.047,"示例使用人工植物比对。左侧为列频率基线，它与右侧的四叶树评价分别检验字符预测和拓扑恢复。",color=MUTED,fontsize=9.7)
    finish(fig,"fig_ch10_04_masked_alignment_model","掩码位点预测和树拓扑评价",
           "第一至六列用于演示单个位点预测。屏蔽拟南芥一行的第三个字符，按其余三行的计数和加一平滑得到真值 G 的概率 $3/7$。另取第七至十二列形成三种配对的 序列差异计数和，最小的一组与预设参考分裂一致。所有碱基均为教学构造，列频率基线提供可手算的对照。")
    return p,sums

def plot_sampling():
    n=np.array([[20,80],[50,50],[80,20]])
    pos=(n*np.array([.8,.2])).astype(int)
    rates=pos/n
    pool=pos.sum(1)/n.sum(1);stand=rates@np.array([.5,.5])
    assert np.allclose(pool,[.32,.50,.68]) and np.allclose(stand,.50)
    fig=fig_panel(11.4,4.8)
    heading(fig,.023,.97,"a","两地的分型样本怎样构成汇总数据")
    a=axis(fig,[.104,.265,.315,.51])
    t=np.arange(3)
    a.bar(t,n[:,0],color=TEAL,width=.55,label="甲地")
    a.bar(t,n[:,1],bottom=n[:,0],color=STEEL,width=.55,label="乙地")
    for k in range(3):
        for g in range(2):
            yy=(0 if g==0 else n[k,0])+n[k,g]/2
            a.text(k,yy,f"{pos[k,g]}/{n[k,g]}",color="white",ha="center",va="center",fontsize=10.4,weight="bold")
    a.set(ylim=(0,106),xticks=t,xticklabels=["第 1 周","第 2 周","第 3 周"],
          ylabel="成功分型样本数",yticks=[0,25,50,75,100])
    a.grid(axis="y",alpha=.18)
    fig.text(.102,.82,"深青  甲地       钢蓝  乙地",fontsize=9.6,color=MUTED)
    heading(fig,.514,.97,"b","固定地区权重后重算谱系 L 的比例")
    b=axis(fig,[.585,.265,.365,.51])
    for y,col,label,mark,ls in [(pool,COPPER,"合并样本","o","-"),(stand,TEAL,"两地各占一半","s","--")]:
        b.plot(t,100*y,color=col,lw=2.2,marker=mark,label=label,ls=ls,ms=6)
    for k,v in [(0,pool[0]),(2,pool[2])]:
        b.annotate(f"{v:.0%}",(k,100*v),xytext=(0,9),textcoords='offset points',ha="center",color=COPPER)
    b.set(ylim=(20,83),xlim=(-.2,2.2),xticks=t,xticklabels=["第 1 周","第 2 周","第 3 周"],
          ylabel="谱系 L 比例（%）",yticks=[20,35,50,65,80])
    b.grid(axis="y",alpha=.22);b.legend(loc="upper left",fontsize=9.0)
    fig.text(.026,.12,"柱内数字为谱系 L 数 / 成功分型数。甲地每周均为 80%，乙地均为 20%，两地在目标人群中的权重假设各为 0.5。",fontsize=9.8)
    fig.text(.026,.048,"三周均为模拟监测登记。标准化还要求每个地区已分型样本能够代表该地区的目标人群。",fontsize=9.6,color=MUTED)
    finish(fig,"fig_ch11_01_surveillance_sampling_bias","监测样本构成与地区标准化",
           "甲、乙两地三周内成功分型样本中的谱系 L 比例分别稳定在 $80\\%$ 与 $20\\%$。两地每周样本数由 $(20,80)$ 变到 $(80,20)$，直接合并的比例由 $32\\%$ 升至 $68\\%$。当目标总体的两地权重固定为各半时，直接标准化的比例始终为 $50\\%$。")
    return pool,stand

def plot_histories():
    fig=fig_panel(11.6,4.65)
    xleft=[.032,.359,.686]
    titles=["同一棵样本基因树","相容传播史一","相容传播史二"]
    for i,(xf,title) in enumerate(zip(xleft,titles)):heading(fig,xf,.96,"abc"[i],title)
    labels={"A":1.4,"B":2.6,"X":.67,"C":-.13}
    def setup(xf):
        ax=axis(fig,[xf,.265,.273,.515])
        ax.set(xlim=(-.75,18.0),ylim=(-.78,3.55),xticks=[0,4,8,12,16],xlabel="时间（天）",yticks=[])
        ax.spines['left'].set_visible(False)
        return ax
    def sampled(ax,d,y,host):
        ax.plot(d,y,"o",mfc=TEAL,mec="white",mew=.6,ms=7,zorder=5)
        ax.annotate(host,(d,y),xytext=(7,0),textcoords="offset points",va="center",fontsize=11,weight="bold",color=INK)
    a=setup(xleft[0])
    coals=[(2,1.5),(5,2.275)]
    a.plot([2,2],[.3,2.275],color=INK)
    a.plot([2,5],[2.275,2.275],color=INK)
    a.plot([5,5],[1.6,2.95],color=INK)
    for host,start,d,y in [('A',5,12,1.6),('B',5,14,2.95),('C',2,16,.3)]:
        a.plot([start,d],[y,y],color=INK);sampled(a,d,y,host)
    for d,y,dy in [(2,1.5,-.30),(5,2.275,.27)]:
        a.plot(d,y,'o',mfc="white",mec=COPPER,ms=6.5,mew=1.3,zorder=4)
        a.text(d+.35,y+dy,f"第 {d} 天",color=COPPER,fontsize=8.7)
    def history(ax,mediated):
        events=[("A","B",8)]
        if mediated: events.extend([("A","X",6),("X","C",10)])
        else:events.append(("A","C",6))
        first={"A":0,**{v:t for u,v,t in events}}
        for g,last in {"A":12,"B":14,"C":16,**({"X":10} if mediated else {})}.items():
            y=labels[g];linestyle="--" if g=="X" else "-"
            ax.plot([first[g],last],[y,y],ls=linestyle,color=MUTED if g=="X" else INK,lw=1.55)
            if g!="X":sampled(ax,last,y,g)
        for src,dst,t in events:
            y0,y1=labels[src],labels[dst]
            a1=FancyArrowPatch((t,y0),(t,y1),arrowstyle="-|>",mutation_scale=10,lw=1.3,color=COPPER,shrinkA=1,shrinkB=0)
            ax.add_patch(a1)
            ax.text(t+.28,(y0+y1)/2,f"{t}",color=COPPER,fontsize=9,va="center")
        if mediated:ax.text(5.8,labels['X']-.37,"X",ha="right",color=MUTED,fontsize=10)
    history(setup(xleft[1]),False);history(setup(xleft[2]),True)
    fig.text(.033,.8,"空心点为样本共同祖先",fontsize=9.3,color=MUTED)
    fig.text(.359,.8,"A 在第 6 天直接传给 C",fontsize=9.3,color=MUTED)
    fig.text(.686,.8,"A 经未采样的 X 传给 C",fontsize=9.3,color=MUTED)
    fig.text(.029,.105,"青色实点为 A、B、C 在第 12、14、16 天取得的样本。铜色箭头为假想传播事件。两段历史共享相同的样本与分枝年代。",fontsize=9.7)
    fig.text(.029,.04,"教学构造容许宿主体内先有不同祖先谱系。区分两种传播史还需采样史、接触记录等独立证据。",color=MUTED,fontsize=9.6)
    finish(fig,"fig_ch11_02_tree_vs_transmission","相同基因系谱所容许的传播史",
           "三份匿名教学样本的采样日为第 12、14、16 天。系谱中第 2 天与第 5 天标记基因拷贝的祖先分叉。给定图示的宿主体内祖先多样性，两条不同的传播史均与该系谱相容，其中一条含有未被取样的中间宿主 X。宿主身份、实际接触与传播方向需要来自系谱之外的证据。")

def plot_missingness():
    # The target is all registered episodes in each month, not the community.
    rows=np.array([[45,55,20,80],[72,48,30,50],[90,60,10,40]])
    N=rows.sum(1);k=rows[:,0];typed=rows[:,:2].sum(1);sampled=typed+rows[:,2]
    lo=k/N;hi=(k+N-typed)/N;obs=k/typed
    assert np.allclose(hi-lo,1-typed/N)
    fig=fig_panel(11.35,4.65)
    heading(fig,.018,.97,"a","随访登记中的四种去向")
    a=axis(fig,[.085,.30,.375,.48]);x=np.arange(3)
    off=np.zeros(3)
    colors=[TEAL,STEEL,GOLD,"#C5CECF"]
    labels=["分型 L","分型其他","已采未分型","未采样"]
    for j,(color,name) in enumerate(zip(colors,labels)):
        a.barh(x,rows[:,j],left=off,height=.54,color=color,edgecolor="white",lw=1,label=name)
        for i,val in enumerate(rows[:,j]):
            a.text(off[i]+val/2,i,str(val),va="center",ha="center",fontsize=8.8,
                   color=INK if j>=2 else "white",weight="bold")
        off+=rows[:,j]
    a.invert_yaxis();a.set(xlim=(0,200),xticks=[0,50,100,150,200],
                          xlabel="登记个案数",yticks=x,yticklabels=["1 月","2 月","3 月"])
    fig.legend(*a.get_legend_handles_labels(),ncol=4,loc="lower left",bbox_to_anchor=(.024,.105),frameon=False,fontsize=9.1,handlelength=1.1,columnspacing=.85,borderaxespad=0)
    heading(fig,.50,.97,"b","登记总体中的比例可落在哪里")
    b=axis(fig,[.584,.30,.355,.48])
    for i in range(3):
        b.plot(100*np.array([lo[i],hi[i]]),[i,i],color=MUTED,lw=2)
        b.plot(100*np.array([lo[i],hi[i]]),[i,i],ls="none",marker="|",color=MUTED,ms=9)
        b.plot(obs[i]*100,i,"o",color=TEAL,ms=7)
        b.text(lo[i]*100,i-.18,f"{lo[i]:.1%}",ha="center",va="bottom",fontsize=9.4,color=MUTED)
        b.text(hi[i]*100,i-.18,f"{hi[i]:.1%}",ha="center",va="bottom",fontsize=9.4,color=MUTED)
    b.set(xlim=(15,84),ylim=(2.55,-.66),xticks=[20,40,60,80],
        yticks=x,yticklabels=["1 月","2 月","3 月"],xlabel="谱系 L 占比（%）")
    b.grid(axis="x",alpha=.2)
    fig.text(.567,.117,"点为已分型中的比例，线段为登记总体的识别区间。",color=MUTED,fontsize=9.5)
    fig.text(.024,.043,"每月登记 200 例。区间两端分别把所有未知类型记为其他谱系或 L，不对缺失机制设假定。",fontsize=9.8)
    finish(fig,"fig_ch11_03_genomic_surveillance_uncertainty","未分型个案与比例的识别区间",
           "令 $N$ 为登记总数，$m$ 为成功分型数，$k$ 为已分型的 L 数。允许所有未分型登记记录的类型自由取值时，登记总体中 L 的比例介于 $k/N$ 与 $(k+N-m)/N$ 之间。点代表已分型样本中的比例 $k/m$。区间宽度为 $1-m/N$，描述识别不确定性，目标总体限于登记个案。")
    return lo,hi

if __name__=="__main__":
    print("MAE by fold:",plot_validation())
    print("T, test Brier before/after:",plot_calibration())
    print("masked probabilities, split sums:",plot_masked())
    print("pooled and standardized:",plot_sampling())
    plot_histories()
    print("lower/upper bounds:",plot_missingness())
    (__import__("pub_fig").OUT / "all_ai_epi.json").write_text(json.dumps(captions,ensure_ascii=False,indent=2),encoding="utf8")

