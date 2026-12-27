"""Figures for fossil calibration, posterior tree summaries and codon selection."""
import json
from itertools import product
from pathlib import Path

import numpy as np
from scipy import integrate, stats
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
from pub_fig import plt, PALETTE, save_pub_fig

I,T,C,B,G,M,L,W=[PALETTE[k] for k in ("Ink","Teal","Copper","Steel","Gold","Muted","Mist","WarmMist")]
INFO=[]
def sheet(figsize=(11.5,4.95)):
    return plt.figure(figsize=figsize,layout='none',facecolor='white')
def panel(f,x,title,subtitle):
    f.text(x,.955,title,va='top',fontsize=13,fontweight='bold',color=I)
    f.text(x,.877,subtitle,va='top',fontsize=9.6,color=M)
def foot(f,s):
    f.text(.047,.047,s,va='bottom',fontsize=9.7,color=M)
def box(f,pos,lims=(0,1,0,1)):
    ax=f.add_axes(pos)
    ax.set(xlim=lims[:2],ylim=lims[2:]);ax.set_axis_off()
    return ax
def label(ax,x,y,s,**kwargs):
    kw=dict(ha='left',va='center',fontsize=10,color=I)
    kw.update(kwargs);return ax.text(x,y,s,**kw)
def draw(ax,xs,ys,c=I,lw=1.8,**kw):
    ax.plot(xs,ys,c=c,lw=lw,solid_capstyle='round',**kw)
def fill(ax,x,y,w,h,color):
    ax.add_patch(Rectangle((x,y),w,h,fc=color,ec='none',zorder=0))
def done(f,stem,title,cap):
    save_pub_fig(f,stem);plt.close(f);INFO.append({'stem':stem,'title':title,'caption':cap})

def fossil():
    lower=50.
    age=np.linspace(50.00001,250,30000)
    prior=stats.lognorm.pdf(age-lower,s=.55,scale=12)
    like=stats.norm.pdf(age,loc=70,scale=5)
    post=prior*like/integrate.trapezoid(prior*like,age)
    cdf=integrate.cumulative_trapezoid(post,age,initial=0)
    lo,med,hi=np.interp([.025,.50,.975],cdf,age)
    assert np.isclose(integrate.trapezoid(post,age),1)
    f=sheet()
    panel(f,.047,'(a) 化石约束哪个节点','三种现生树木与一枚教学化石 F，横轴为距今年龄。')
    panel(f,.535,'(b) 从校准先验到后验','示例分子数据给出年龄似然，峰值位于 70 Ma。')
    ax=f.add_axes([.049,.232,.438,.534]);ax.set(xlim=(102,-21),ylim=(.16,3.05),xlabel='距今时间（Ma）',xticks=[100,75,50,25,0]);ax.set_yticks([]);ax.spines['left'].set_visible(False)
    root=95.;yold=1.41;yc=2.13;yt=2.70;yb=1.55;yo=.68
    draw(ax,[root,root],[yo,yc]);draw(ax,[root,0],[yo,yo])
    draw(ax,[root,med],[yc,yc],B,2.7);draw(ax,[med,med],[yb,yt],T)
    for y in [yt,yb]:draw(ax,[med,0],[y,y],T)
    for y,t in [(yt,'水杉'),(yb,'北美红杉'),(yo,'杉木')]:label(ax,-1.8,y,t,fontsize=9.5)
    draw(ax,[57,57,50],[yt,2.40,2.40],G,1.8)
    ax.scatter([50],[2.4],s=56,marker='D',color=G,zorder=4)
    label(ax,48,2.33,'化石 F：50 Ma',fontsize=9.1,color=C)
    ax.scatter([root,med],[yc,yc],s=24,c=[B,T],zorder=4)
    label(ax,root+1,2.53,'茎节点',color=B,ha='center')
    label(ax,med,1.94,'冠节点',color=T,ha='center')
    ax.axvline(50,ymin=.01,ymax=.73,c=G,ls=':',lw=.9,zorder=0)
    ax=f.add_axes([.573,.232,.397,.534])
    ax.plot(age,prior,lw=2,ls='--',color=B,label='平移对数正态先验')
    ax.plot(age,post,lw=2.5,color=T,label='后验密度')
    visible=(age>=lo)&(age<=hi)
    ax.fill_between(age[visible],post[visible],color=T,alpha=.14)
    ax.axvline(lower,c=G,lw=1.4,ls=':');ax.set(xlim=(47,95),ylim=(0,max(post)*1.22),xlabel='冠节点年龄（Ma）',ylabel='概率密度（每 Ma）')
    ax.set_yticks(np.arange(0, .101, .02))
    ax.legend(loc='upper right',fontsize=8.5);ax.grid(axis='y',lw=.5)
    foot(f,f'F 属于冠群内部，提供 50 Ma 的下限。后验中位数 {med:.1f} Ma，阴影为等尾 95% 可信区间 [{lo:.1f}, {hi:.1f}] Ma。')
    done(f,'fig_ch05_04_fossil_calibration','化石下限、校准先验与节点年龄后验',
         r'化石 F 在教学树中位于水杉一侧，落在水杉与北美红杉共同祖先之后，可将其年龄 50 Ma 作为两者最近共同祖先的最小年龄。横坐标越向左，年代越久。先验取 $t=50+\exp(Z)$，其中 $Z\sim N(\log 12,0.55^2)$，各年龄数值以 Ma 计。右图将先验乘以正比于 $\exp[-(t-70)^2/(2\times5^2)]$ 的教学似然后归一化。化石及年代均为构造示例。')

def mini_tree(ax,tree,ys,left,right):
    def depth(n):
        return 0 if isinstance(n,str) else 1+max(map(depth,n))
    den=depth(tree)
    def plot(n):
        if isinstance(n,str):
            yy=ys[n];label(ax,right+.019,yy,n,fontsize=8.8);return right,yy
        a,b=map(plot,n);x=right-(right-left)*depth(n)/den;y=(a[1]+b[1])/2
        draw(ax,[x,x],[a[1],b[1]],T,1.2)
        for xx,yy in (a,b):draw(ax,[x,xx],[yy,yy],T,1.2)
        return x,y
    plot(tree)

def mcc():
    trees=[(('A','B'),('C','D')),((('A','B'),'C'),'D'),((('A','C'),'B'),'D')]
    n=np.array([5,4,3]);ps=n/n.sum()
    def groups(node):
        if isinstance(node,str):return {node},[]
        a,x=groups(node[0]);b,y=groups(node[1]);return a|b,x+y+[frozenset(a|b)]
    cls=[groups(tr)[1][:-1] for tr in trees]
    freq={g:sum(w for w,cl in zip(ps,cls) if g in cl) for g in set().union(*cls)}
    scores=np.array([np.prod([freq[g] for g in cl]) for cl in cls])
    assert scores.argmax()==1 and ps.argmax()==0
    yes=np.array([2,2.2,2.4,2.6,2.8,2.1,2.3,2.5,2.7]);no=np.array([6.,6.4,6.8]);allages=np.r_[yes,no]
    f=sheet()
    panel(f,.047,'(a) 12 棵后验树的拓扑摘要','A、B、C、D 为四份植物样本，各树权重相同。')
    panel(f,.555,'(b) 两种节点年龄统计','取样树上的 A、B 最近共同祖先年龄（Ma）。')
    ax=box(f,[.049,.19,.475,.60])
    for j,(tr,cl,cnt,score) in enumerate(zip(trees,cls,n,scores)):
        x=.009+j*.334
        fill(ax,x,0,.313,.99,L if j==1 else '#F5F6F6')
        label(ax,x+.020,.91,f'T{j+1}   {cnt}/12',fontweight='bold',color=T if j==1 else I)
        order=['A','B','C','D'] if j!=2 else ['A','C','B','D']
        mini_tree(ax,tr,dict(zip(order,[.765,.665,.565,.465])),x+.03,x+.215)
        for k,g in enumerate(cl):
            label(ax,x+.019,.33-k*.094,f'{"".join(sorted(g))}   {freq[g]:.3f}',fontsize=9)
        label(ax,x+.018,.088,f'乘积 {score:.4f}',fontsize=10,fontweight='bold',color=T if j==1 else I)
    ax=f.add_axes([.60,.27,.355,.42]);ax.set(xlim=(1.5,7.15),ylim=(-.5,1.55),yticks=[0,1],yticklabels=['全部树','含 AB'],xlabel='A、B 最近共同祖先年龄（Ma）')
    ax.spines['left'].set_visible(False);ax.tick_params(axis='y',length=0)
    for y,vals in [(1,yes),(0,allages)]:
        ax.scatter(yes,np.repeat(y,len(yes)),s=24,c=T,zorder=3)
        if y==0:ax.scatter(no,np.repeat(y,3),s=29,c=C,marker='s',zorder=3)
        ax.scatter([vals.mean()],[y+.25],marker='v',s=39,c=I)
        label(ax,vals.mean()+.13,y+.27,f'均值 {vals.mean():.2f}',fontsize=9.4)
    ax.grid(axis='x',lw=.5)
    foot(f,'T2 的进化枝频率乘积最大。若 AB 未成单系群，其最近共同祖先还包含其他样本，三个铜色方块取自这类树。')
    done(f,'fig_ch05_05_mcc_node_ages','最大进化枝可信度树与节点年龄的两种摘要',
         r'12 棵等权重后验树的三个拓扑分别出现 5、4、3 次。对每棵树，将非平凡进化枝的后验频率相乘，最高者为 T2。AB 具有单系关系的 9 棵树给出条件年龄均值 2.40 Ma，在全部 12 棵树上都寻找 A 和 B 的最近共同祖先，均值为 3.40 Ma。图中每个点代表一棵取样树。')

# The standard genetic code is enumerated in T,C,A,G order for all three positions.
bases='TCAG'
aas='FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG'
code=dict(zip((''.join(x) for x in product(bases,repeat=3)),aas))
def neighbors(c):
    for i in range(3):
        for b in 'ACGT':
            if b!=c[i]:
                d=c[:i]+b+c[i+1:]
                yield i,d,('stop' if code[d]=='*' else 'syn' if code[d]==code[c] else 'non')

def opportunities():
    cats={'syn':(T,'同义'),'non':(C,'非同义'),'stop':(M,'终止')}
    f=sheet()
    panel(f,.047,'(a) 单步邻居按突变位置列出','标准遗传密码，两个祖先密码子均为教学植物编码序列片段。')
    panel(f,.576,'(b) 用机会数校正替换数','GCT 与 TGG 各观察 100 个祖先拷贝。')
    ax=box(f,[.048,.195,.48,.59])
    for i,t in enumerate(['祖先','第 1 位','第 2 位','第 3 位']):label(ax,[.008,.287,.543,.802][i],.935,t,fontweight='bold',color=M)
    totals={'syn':0,'non':0,'stop':0}
    for j,c in enumerate(['GCT','TGG']):
        y=.742-.402*j;label(ax,.012,y-.026,c,fontweight='bold',fontsize=16)
        label(ax,.012,y-.143,'丙氨酸' if j==0 else '色氨酸',fontsize=9)
        for i,dd,cat in neighbors(c):
            neighborlist=[p[1] for p in neighbors(c) if p[0]==i];r=neighborlist.index(dd)
            xx=.273+i*.258;yy=y-r*.100
            label(ax,xx,yy,dd,fontsize=10.6,color=cats[cat][0],fontweight='bold')
            if cat=='stop':label(ax,xx+.10,yy,'终止',fontsize=8.5,color=M)
            totals[cat]+=100
    assert totals=={'syn':300,'non':1300,'stop':200}
    for j,(key,(cc,word)) in enumerate(cats.items()):
        draw(ax,[.020+j*.31,.065+j*.31],[.008,.008],cc,3)
        label(ax,.077+j*.31,.008,word,fontsize=9.3,color=cc)
    ax=box(f,[.578,.19,.391,.60])
    for x,t in [(.009,'类型'),(.304,'机会数'),(.549,'观察数'),(.772,'每机会')]:label(ax,x,.915,t,color=M,fontweight='bold')
    for j,(typ,op,obs,rate) in enumerate([('同义','300','6','0.020'),('非同义','1300','13','0.010')]):
        y=.703-j*.192;fill(ax,.0,y-.08,1,.160,L if j==0 else W)
        for x,t in [(.013,typ),(.318,op),(.592,obs),(.772,rate)]:label(ax,x,y,t,color=(T,C)[j],fontsize=12)
    label(ax,.012,.237,r'相对率  $\dfrac{13/1300}{6/300}=0.50$',fontsize=16)
    foot(f,'此例按短枝、候选单碱基改变等权计算，剔除通向终止密码子的机会，13 与 6 为教学替换计数。')
    done(f,'fig_ch06_01_synonymous_opportunities','从单步密码子邻居到机会校正的相对率',
         r'GCT 的九个单步邻居中有 3 个同义、6 个非同义，TGG 有 7 个非同义和 2 个终止邻居。以每种祖先密码子 100 个拷贝为暴露量，计及候选改变的机会后，两类变化的相对率为 $(13/1300)/(6/300)=0.50$。这是等突变机会、短枝计数近似，实际密码子模型还需处理突变偏好和多次替换。')


def rate_matrix():
    codons=[c for c in code if code[c]!='*'];idx={c:i for i,c in enumerate(codons)}
    kappa=3.;omega=.25
    raw=np.zeros((61,61))
    for c in codons:
        for j,new,kind in neighbors(c):
            if kind=='stop':continue
            ts=frozenset((c[j],new[j])) in (frozenset('AG'),frozenset('CT'))
            raw[idx[c],idx[new]]=(kappa if ts else 1)*(omega if kind=='non' else 1)/61
    np.fill_diagonal(raw,-raw.sum(axis=1))
    factors=-np.diag(raw).mean();q=raw/factors
    assert len(code)==64 and np.allclose(q.sum(axis=1),0) and np.allclose(q,q.T) and np.isclose(-np.diag(q).mean(),1)
    subset=['TTT','TTC','TTA','TTG','CTT','ATG'];subidx=[idx[c] for c in subset];sub=q[np.ix_(subidx,subidx)]
    f=sheet()
    panel(f,.047,'(a) 61 态生成矩阵中的六行六列','片段保留完整 Q 的对角元，数值为每单位枝长的瞬时率。')
    panel(f,.572,'(b) 从相邻状态读出速率','均匀密码子频率，转换偏好 κ = 3，选择参数 ω = 0.25。')
    ax=box(f,[.048,.19,.467,.594],(0,7,0,7))
    for j,c in enumerate(subset):
        label(ax,1.41+j*.93,6.45,c,ha='center',fontweight='bold')
        label(ax,.41,5.66-j*.89,c,ha='center',fontweight='bold')
    for i in range(6):
        for j in range(6):
            x=1.41+j*.93;y=5.66-i*.89;v=sub[i,j]
            face=W if i==j else L if v>0 else '#F5F6F6'
            fill(ax,x-.45,y-.422,.90,.845,face)
            label(ax,x,y,f'{v:.2f}' if v else '·',fontsize=10.3,ha='center',color=C if v<0 else T if v>0 else M)
    ax=box(f,[.575,.206,.395,.557])
    routes=[('TTC','同义转换',T),('CTT','非同义转换',C),('TTA','非同义颠换',C),('ATG','相差两个碱基',M)]
    for j,(target,word,col) in enumerate(routes):
        y=.866-j*.205
        label(ax,0,y,'TTT',fontweight='bold',fontsize=12)
        ax.annotate('',xy=(.265,y),xytext=(.115,y),arrowprops=dict(arrowstyle='->',color=col,lw=1.7))
        label(ax,.283,y,target,color=col,fontsize=12,fontweight='bold')
        label(ax,.452,y,word,fontsize=10.3)
        label(ax,.965,y,f'{q[idx["TTT"],idx[target]]:.3f}',ha='right',color=col,fontsize=12)
    foot(f,'圆点表示直接速率为零。对角元包含流向全部 60 个其他状态的总速率，六列子矩阵本身一般不满足行和为零。')
    done(f,'fig_ch06_02_codon_rate_matrix','密码子生成矩阵的邻接、选择权重与标准化',
         r'使用 61 个有义密码子，平稳频率均为 $1/61$。对仅差一个碱基的两个状态，原始交换率在转换时乘 $\kappa=3$、在非同义时乘 $\omega=0.25$，再乘目标密码子的平稳频率。各行和补至零，整个矩阵再缩放至 $-\sum_i\pi_i q_{ii}=1$。部分状态之间虽不能一步到达，但经过适当中间状态，其有限时间转移概率可以大于零。')

def six_tree(ax,test_edges,mode,leaves,upper=.91,lower=.22):
    # Vertically sorted leaves, node heights arbitrary: these panels illustrate
    # assignment of rates, not dating. Branch identity is encoded by child id.
    y=dict(zip('abcdef',np.linspace(upper,lower,6)))
    child={'p':('a','b'),'q':('d','e'),'s':('q','f'),'v':('p','c'),'r':('v','s')}
    x={'r':.032,'s':.28,'v':.28,'p':.48,'q':.48,**dict.fromkeys(y,.74)}
    for v in ('p','q','s','v','r'):
        a,b=child[v];y[v]=(y[a]+y[b])/2
    for v,(a,b) in child.items():
        draw(ax,[x[v],x[v]],[y[a],y[b]],M,1.05)
        for c in (a,b):
            cc=C if c in test_edges else T
            if mode=='relax' and c in ('s','v'):cc=M
            draw(ax,[x[v],x[c]],[y[c]]*2,cc,2.8 if c in test_edges else 1.9)
    for childid,name in zip('abcdef',leaves):
        label(ax,.76,y[childid],name,fontsize=9.8)
    return y

def fel_meme():
    f=sheet((11.35,5.03))
    panel(f,.047,'(a) FEL：同一位点的跨枝速率','教学位点 48，全部分支使用同一对相对速率。')
    panel(f,.535,'(b) MEME：同一位点的分支混合','教学位点 117，着色为一组可能的隐含类别实现。')
    leaves=['拟南芥','荠菜','油菜','水稻','大麦','高粱']
    axes=[box(f,[x,.30,.414,.527]) for x in (.065,.553)]
    six_tree(axes[0],set(),'fel',leaves);six_tree(axes[1],{'e','p'},'meme',leaves)
    f.text(.062,.24,r'$\alpha=1,\quad\beta=0.35,\quad\omega=\beta/\alpha=0.35$',fontsize=12,color=T)
    f.text(.548,.24,r'$\alpha=1,\quad\beta^-=0.25,\quad\beta^+=3$',fontsize=12)
    f.text(.062,.162,'检验位点整体的同义率与非同义率是否相等。',fontsize=9.5)
    f.text(.548,.162,r'$P(\beta^+)=0.15$，混合平均比值 $0.85(0.25)+0.15(3)=0.6625$。',fontsize=9.5)
    foot(f,'Teal 色枝表示共同或低速率，铜色枝表示一次示例中的高速率类别。类属与速率均须用数据推断。'.replace('Teal 色','深青'))
    done(f,'fig_ch06_03_fel_meme','持续性与间歇性选择的两种位点模型',
         r'两幅教学树展示不同模型怎样将位点速率分配给分支。FEL 示例在整棵树共享一组同义率 $\alpha$ 和非同义率 $\beta$。MEME 在备择模型中允许同一位点的一部分分支属于 $\beta^+>\alpha$ 类，这类分支的先验混合权重在例中为 0.15。铜色仅展示一种潜在类别配置，位点层面的检验并不等于逐枝确认正选择。示例参数未经真实序列拟合。')

def relax():
    w=np.array([.1,.8,2.0]);weights=np.array([.6,.3,.1]);powers=np.array([.5,1,2])
    f=sheet((11.35,4.92))
    panel(f,.047,'(a) 比较枝集在分析前指定','选定水稻、大麦和高粱三条末端枝为检验组。')
    panel(f,.535,'(b) 一个指数改变三种速率类别',r'每类都应用 $\omega_{\rm test}=(\omega_{\rm ref})^k$，圆圈面积随类别权重变化。')
    ax=box(f,[.053,.245,.407,.547])
    leaves=['拟南芥','荠菜','油菜','水稻','大麦','高粱']
    six_tree(ax,{'d','e','f'},'relax',leaves)
    for j,(c,name) in enumerate([(T,'参照枝'),(C,'检验枝'),(M,'未指定枝')]):
        x=.02+j*.33;draw(ax,[x,x+.065],[.012,.012],c,2.6);label(ax,x+.078,.012,name,fontsize=8.8)
    ax=f.add_axes([.595,.26,.324,.48])
    ax.set(xlim=(-.18,2.34),ylim=(.0055,7),yscale='log',xticks=[0,1,2],xticklabels=['k = 0.5','k = 1','k = 2'],ylabel='检验枝 ω（对数刻度）')
    ax.set_yticks([.01,.1,1,4],labels=['0.01','0.1','1','4'])
    ax.axhline(1,c=M,lw=.8,ls='--')
    for j,(v,p,cc) in enumerate(zip(w,weights,[T,B,C])):
        vals=v**powers
        ax.plot(range(3),vals,c=cc,lw=1.7)
        ax.scatter(range(3),vals,s=260*p,c=cc,edgecolors='white',lw=.7,zorder=3)
        for i,vi in enumerate(vals):
            if j==1: offset=(0,-16)
            elif j==0:offset=(0,8) if i==2 else (0,-15)
            else:offset=(4,8)
            ax.annotate(f'{vi:.3f}'.rstrip('0').rstrip('.'),(i,vi),xytext=offset,textcoords='offset points',ha='center',color=cc,fontsize=9.3)
    foot(f,'参照组 ω 为 0.1、0.8、2，权重依次为 0.6、0.3、0.1。k < 1 时各类向 1 靠近，k > 1 时均远离 1。')
    done(f,'fig_ch06_04_branchsite_relax','RELAX 模型中的选择强度与枝集',
         r'在预先指定的参照枝上设置三类比值 $\omega=(0.1,0.8,2)$。检验枝上使用共同强度参数 $k$ 对每个 $\omega$ 取幂。图中以固定权重展示指数变换轨迹，灰色水平虚线是中性比值 1。RELAX 的原假设为 $k=1$。检验组整体的约束增强或放松与在某个密码子上识别正选择是不同的统计问题。三种 $k$ 均为示例。')

def fdr():
    positions=np.array([73,18,112,46,209,88,162,31]);p=np.array([.007,.010,.018,.031,.052,.090,.18,.32])
    m=len(p);rank=np.arange(1,m+1);level=.05
    adj=np.minimum.accumulate((m*p/rank)[::-1])[::-1].clip(0,1)
    passed=np.flatnonzero(p<=rank*level/m);cut=rank[passed[-1]]
    assert cut==3 and np.allclose(adj[:3],[.04,.04,.048])
    f=sheet()
    panel(f,.047,'(a) 按 P 值排序后寻找最大通过秩','检验 8 个预先指定的密码子，目标错误发现率设为 0.05。')
    panel(f,.554,'(b) 将调整结果映射回位点','同一批八个检验共同参与 Benjamini–Hochberg 校正。')
    ax=f.add_axes([.104,.245,.395,.535]);ax.set(yscale='log',xlim=(.5,8.5),ylim=(.0039,.5),xticks=rank,xlabel='从小到大的秩 i',ylabel='P 值（对数刻度）')
    ax.set_yticks([.005,.01,.02,.05,.1,.3],labels=['0.005','0.01','0.02','0.05','0.1','0.3'])
    ax.axvspan(.5,cut+.5,color=L)
    ax.plot(rank,rank*level/m,color=B,lw=1.65,ls='--',label=r'逐秩阈值 $i\times0.05/8$')
    ax.scatter(rank,p,c=[T]*cut+[M]*(m-cut),s=39,zorder=4)
    ax.scatter([cut],[p[cut-1]],marker='o',s=99,fc='none',ec=C,lw=1.4,zorder=5)
    ax.legend(loc='upper left',fontsize=9);ax.grid(axis='y',lw=.55)
    ax=box(f,[.556,.209,.403,.58])
    for x,word in [(0.055,'秩'),(.27,'密码子'),(.52,'原始 P'),(.86,'调整后 P')]:label(ax,x,.956,word,ha='center',fontweight='bold',color=M,fontsize=9.8)
    for j,(pos,raw,a) in enumerate(zip(positions,p,adj)):
        y=.844-j*.107
        if j<cut:fill(ax,.006,y-.046,.989,.092,L)
        for x,word in [(.055,str(j+1)),(.27,str(pos)),(.52,f'{raw:.3f}'),(.86,f'{a:.3f}')]:
            label(ax,x,y,word,ha='center',fontsize=10.8,color=T if j<cut else I)
    foot(f,'最大通过秩是 3，故纳入秩 1–3。秩 1 的原始 P 虽略高于该秩阈值，仍通过阶梯式检验。')
    done(f,'fig_ch06_05_multiple_testing_fdr','用 BH 阶梯法解释多位点选择检验',
         r'各位点的教学 $P$ 值从小到大排列。取总检验数 $m=8$、目标错误发现率 $\alpha=0.05$，最大满足 $p_{(i)}\le i\alpha/m$ 的秩是 3，故依序拒绝前三个原假设。右列按 $\min_{j\ge i}\{mp_{(j)}/j\}$ 计算，再截断到 1。调整后的 $P$ 值用于与目标水平比较，并非该位点为假阳性的后验概率。')

if __name__=='__main__':
    fossil();mcc();opportunities();rate_matrix();fel_meme();relax();fdr()
    (__import__("pub_fig").OUT / "all_clockcodon.json").write_text(json.dumps(INFO,ensure_ascii=False,indent=2),encoding='utf8')

