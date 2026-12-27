"""Worked diagrams for comparative genetics and tree metrics. Data are instructional."""
from pathlib import Path
from collections import defaultdict
from itertools import combinations
import json
import numpy as np
from scipy.linalg import solve_triangular
from scipy.optimize import minimize_scalar
from matplotlib.patches import Rectangle
from pub_fig import plt, PALETTE, save_pub_fig

INK,TEAL,COP,BLUE,GOLD,MUT,MIST,WARM=[PALETTE[k] for k in ('Ink','Teal','Copper','Steel','Gold','Muted','Mist','WarmMist')]
RECORDS=[]
def finish(fig,stem,title,caption):
    save_pub_fig(fig,stem)
    plt.close(fig)
    RECORDS.append(dict(stem=stem,title=title,caption=caption))
def canvas(size=(11.3,4.6)):return plt.figure(figsize=size,layout='none',facecolor='white')
def header(fig,x,y,letter,title,sub=''):
    fig.text(x,y,'('+letter+')  '+title,fontsize=13,fontweight='bold',ha='left',va='top')
    if sub:fig.text(x,y-.061,sub,fontsize=9.5,color=MUT,ha='left',va='top')
def panel(fig,rect,xlim=(0,1),ylim=(0,1),axis=False):
    a=fig.add_axes(rect);a.set(xlim=xlim,ylim=ylim)
    if not axis:a.axis('off')
    return a
def label(a,x,y,s,color=INK,ha='left',**kw):
    kw.setdefault('fontsize',10)
    return a.text(x,y,s,color=color,ha=ha,va='center',**kw)
def seg(a,xs,ys,c=INK,w=1.8,**kw):
    a.plot(xs,ys,color=c,lw=w,solid_capstyle='round',**kw)
def note(fig,x,y,s,c=INK):fig.text(x,y,s,fontsize=10.1,color=c,va='center')

def abba_baba():
    abba=np.array([16,19,17,20,13,23]);baba=30-abba
    def dst(a,b):return (a-b)/(a+b)
    D=dst(abba.sum(),baba.sum());loo=dst(abba.sum()-abba,baba.sum()-baba)
    k=len(abba);se=np.sqrt((k-1)/k*np.sum((loo-loo.mean())**2));assert np.isclose(D,.2)
    fig=canvas();header(fig,.045,.96,'a','从四群体树读出两种位点模式','教学群体，A 为祖先状态，B 为衍生状态。')
    header(fig,.535,.96,'b','每次删除一个基因组区块','六个等长区块，各含 30 个 ABBA 或 BABA 位点。')
    a=panel(fig,[.045,.26,.45,.52],(0,6.3),(-.6,4.1))
    ypos=[3,2,1,0]
    seg(a,[.15,.15],[0,1.75]);seg(a,[.15,1.05],[1.75,1.75])
    seg(a,[1.05,1.05],[1,2.5]);seg(a,[1.05,1.95],[2.5,2.5]);seg(a,[1.95,1.95],[2,3])
    for i,(x0,n) in enumerate(zip([1.95,1.95,1.05,.15],[r'$P_1$  东岸',r'$P_2$  西岸',r'$P_3$  高地','O   外群'])):
        seg(a,[x0,2.45],[ypos[i]]*2);label(a,2.54,ypos[i],n)
    for cx,pat,c in [(4.55,'ABBA',TEAL),(5.72,'BABA',COP)]:
        label(a,cx,3.81,pat,c,ha='center',fontweight='bold')
        for y,v in zip(ypos,pat):
            a.add_patch(Rectangle((cx-.43,y-.39),.86,.78,facecolor=(c if v=='B' else MIST),edgecolor='white'))
            label(a,cx,y,v,'white' if v=='B' else INK,ha='center',fontweight='bold')
    b=panel(fig,[.56,.29,.385,.44],(.4,6.6),(.095,.30),True);b.axhline(D,color=COP,ls='--',lw=1.4)
    for i,v in enumerate(loo,1):
        b.plot([i,i],[D,v],color=MUT,lw=1);b.scatter(i,v,color=TEAL,s=35,zorder=3)
        b.annotate(f'{v:.3f}',(i,v),xytext=(0,8 if v>=D else -15),textcoords='offset points',ha='center',fontsize=9)
    b.set(xticks=range(1,7),xlabel='删除的区块编号',ylabel='删一区块后的 D',yticks=[.15,.20,.25]);b.grid(axis='y',alpha=.18)
    note(fig,.047,.145,r'$D=(108-72)/(108+72)=0.200$')
    note(fig,.047,.065,r'$P_2$ 与 $P_3$ 共享的衍生态较多，符号取决于群体顺序。',MUT)
    note(fig,.535,.145,'各块 ABBA 数为 16、19、17、20、13、23。')
    note(fig,.535,.065,'区块刀切标准误为 '+f'{se:.3f}'+'，区块应足够长以减弱连锁。',MUT)
    finish(fig,'fig_ch07_01_abba_baba','共享衍生态与区块刀切误差',r'在 $((P_1,P_2),P_3)$ 的群体树与外群 $O$ 上，六个等长区块共有 108 个 ABBA 位点、72 个 BABA 位点。散点为分别删除每个区块后的 $D$。由删一估计量得到标准误 '+f'{se:.3f}。'+r'$D$ 的正负描述两类共享的相对强度，单凭此数值无法确定混合方向。')

def phylo_covariance():
    B=np.array([[1,0,1,0,0,0],[1,0,0,1,0,0],[0,1,0,0,1,0],[0,1,0,0,0,1]])
    lengths=np.array([2,1,1,1,2,2]);C=(B*lengths)@B.T
    assert np.array_equal(C,[[3,2,0,0],[2,3,0,0],[0,0,3,1],[0,0,1,3]])
    fig=canvas();header(fig,.05,.96,'a','沿根到叶端累加共享时间','四种教学植物的树高为 3 Myr，根状态固定。')
    header(fig,.56,.96,'b','布朗模型的协方差矩阵',r'设 $\sigma^2=1$ 性状单位平方/Myr，对角项等于根至叶的时间。')
    a=panel(fig,[.06,.27,.41,.48],(-.1,3.58),(-.5,3.5),True)
    for spine in ('left','top','right'):a.spines[spine].set_visible(False)
    a.set(yticks=[],xticks=[0,1,2,3],xlabel='自根起的时间 / Myr')
    seg(a,[0,0],[.5,2.5]);seg(a,[0,2],[2.5,2.5],TEAL,3);seg(a,[0,1],[.5,.5],BLUE,3)
    for t,ymin,col in [(2,2,TEAL),(1,0,BLUE)]:
        seg(a,[t,t],[ymin,ymin+1],col)
        for y in (ymin,ymin+1):
            seg(a,[t,3],[y,y],col);label(a,3.07,y,'DCBA'[y],fontweight='bold')
    label(a,1,2.78,'共享 2 Myr',TEAL,ha='center');label(a,.54,.78,'1 Myr',BLUE,ha='center')
    b=panel(fig,[.55,.25,.40,.51],(-.6,4),(-.25,4.68))
    for i,n in enumerate('ABCD'):
        label(b,-.27,3.5-i,n,ha='center',fontweight='bold');label(b,i+.5,4.33,n,ha='center',fontweight='bold')
        for j,v in enumerate(C[i]):
            color={0:'white',1:'#C0D8DF',2:'#73A99E',3:TEAL}[v]
            b.add_patch(Rectangle((j,3-i),1,1,facecolor=color,edgecolor='#CDD9D8',lw=1))
            label(b,j+.5,3.5-i,str(v),'white' if v==3 else INK,ha='center',fontsize=13)
    note(fig,.053,.10,r'$\mathrm{Var}(X_A-X_B)=3+3-2(2)=2$。');note(fig,.56,.10,r'$\mathrm{Var}(X_A-X_C)=3+3-2(0)=6$。')
    finish(fig,'fig_ch07_02_phylo_covariance','从共同祖先路径到布朗协方差',r'以固定根状态为起点，在不相交的枝上累积独立布朗增量。两种植物性状的协方差为 $\sigma^2$ 乘以根到其最近共同祖先的时间。A 与 B 的共享时间为 2 Myr，A 与 C 的共享时间为零，二者的成对差值方差分别为 2 和 6 个性状单位平方。')

def base_cov():
    C=np.zeros((8,8))
    for i in range(8):
        for j in range(8):
            if i//4==j//4:C[i,j]+=2
            if i//2==j//2:C[i,j]+=.75
            if i==j:C[i,j]+=.25
    assert np.linalg.eigvalsh(C).min()>0
    return C


def pgls_residuals():
    x=np.array([1.2,1.6,2.,2.6,4.,4.5,5.,5.6])
    y=np.array([14.,12,13,11,20,19,19,17]);X=np.column_stack([np.ones(8),x]);C=base_cov()
    def fit(V):
        Z=np.linalg.solve(V,X)
        return np.linalg.solve(X.T@Z,Z.T@y)
    b0,b1=fit(np.eye(8)),fit(C)
    residual=y-X@b1;L=np.linalg.cholesky(C);white=solve_triangular(L,residual,lower=True)
    assert np.allclose(L@white,residual) and b0[1]>0>b1[1]
    fig=canvas((11.8,4.85));header(fig,.045,.97,'a','同一组叶宽与叶长','A–D 和 E–H 分属两个教学植物支系。')
    header(fig,.54,.97,'b','用树协方差变换拟合残差','上排为 PGLS 拟合残差，下排为 Cholesky 变换结果。')
    a=panel(fig,[.09,.29,.37,.46],(.85,5.95),(8.8,21.8),True)
    xx=np.linspace(x.min(),x.max(),100)
    for beta,c,ls,lbl in [(b0,COP,'--','OLS'),(b1,TEAL,'-','PGLS')]:
        a.plot(xx,beta[0]+beta[1]*xx,color=c,ls=ls,label=lbl,lw=2)
    for i,(u,v) in enumerate(zip(x,y)):
        a.scatter(u,v,facecolor=(BLUE if i<4 else GOLD),edgecolor='white',s=57,zorder=3,marker='o' if i<4 else 's')
        a.annotate('ABCDEFGH'[i],(u,v),xytext=(5,4),textcoords='offset points',fontsize=10)
    a.set(xlabel='叶宽 / mm',ylabel='叶长 / mm');a.legend(loc='upper left',ncol=2,fontsize=9)
    limits=max(np.abs(np.r_[residual,white]))*1.19
    for j,(vals,cl) in enumerate([(residual,BLUE),(white,TEAL)]):
        b=panel(fig,[.60,.53-.25*j,.345,.19],(-.55,7.55),(-limits,limits),True)
        b.axhline(0,color=MUT,lw=.7);b.bar(np.arange(8),vals,color=cl,width=.57)
        b.set_xticks(np.arange(8),list('ABCDEFGH') if j else ['']*8);b.set_yticks([-5,0,5]);b.set_ylim(-max(5.4,limits),max(5.4,limits))
        b.set_ylabel(r'$e$' if j==0 else r'$L^{-1} e$')
    note(fig,.049,.135,f'斜率   OLS  {b0[1]:+.2f}         PGLS  {b1[1]:+.2f}   mm/mm')
    note(fig,.049,.064,'拟合保留截距，叶长、叶宽为构造数据。',MUT)
    note(fig,.54,.135,r'$C=LL^\mathsf{T}$，根至各叶为 3，姐妹种共享 2.75。')
    note(fig,.54,.064,'同支系非姐妹种共享 2，跨支系共享 0。变换顺序为 A–H。',MUT)
    finish(fig,'fig_ch07_03_pgls_residuals','系统发育广义最小二乘改变回归权重',f'八种教学植物的叶宽和叶长取构造值。普通最小二乘斜率为 {b0[1]:.3f}，使用布朗树协方差的 PGLS 斜率为 {b1[1]:.3f}。'+r'两个大支系之间的均值差与支系内部趋势相反。右侧给出原始拟合残差及 $L^{-1}e$，其中 $LL^\mathsf{T}=C$。拟合参数会约束残差，变换分量与所用的叶顺序有关。')

def phylogenetic_signal():
    C=base_cov();diag=np.diag(np.diag(C));rng=np.random.default_rng(19)
    trait=np.round(14+rng.multivariate_normal(np.zeros(8),.7*C+.3*diag),2)
    def profile(lam):
        V=lam*C+(1-lam)*diag
        iv1=np.linalg.solve(V,np.ones(8));mu=iv1@trait/iv1.sum()
        residual=trait-mu;var=residual@np.linalg.solve(V,residual)/len(trait)
        return -.5*(8*(np.log(2*np.pi*var)+1)+np.linalg.slogdet(V)[1])
    best=minimize_scalar(lambda lam:-profile(lam),method='bounded',bounds=(0,1)).x;assert 0.49<best<.51
    grid=np.linspace(0,1,300);fig=canvas()
    header(fig,.048,.96,'a','共享枝长随 λ 调整','树高为 3，A、B 共享 2.75，A、C 共享 2。')
    header(fig,.545,.96,'b','用观测性状估计 λ','每个固定的 λ 均重新估计根均值与布朗速率。')
    a=panel(fig,[.09,.29,.355,.44],(0,1.02),(-.2,3.55),True)
    a.plot(grid,3+0*grid,color=INK,ls='-.',label=r'方差 $C_{AA}$')
    a.plot(grid,2.75*grid,color=TEAL,label=r'$C_{AB}$')
    a.plot(grid,2*grid,color=COP,ls='--',label=r'$C_{AC}$')
    a.plot(grid,0*grid,color=BLUE,ls=':',label=r'$C_{AE}$')
    a.legend(loc='upper left',bbox_to_anchor=(.0,.85),ncol=2,fontsize=8.6,handlelength=1.6)
    a.set(xlabel=r'谱系信号参数 $\lambda$',ylabel='协方差系数 / 时间单位',yticks=[0,1,2,3])
    vals=np.array([profile(l) for l in grid])-profile(best)
    b=panel(fig,[.585,.29,.35,.44],(0,1.02),(min(vals)*1.07,.14),True)
    b.plot(grid,vals,color=TEAL,lw=2.4);b.axvline(best,color=COP,ls='--',lw=1)
    b.scatter([best],[0],s=52,c=COP,zorder=4,edgecolor='white')
    b.annotate(r'$\hat{\lambda}$'+' = '+f'{best:.3f}',(best,0),xytext=(14,-19),textcoords='offset points',color=COP)
    b.set(xlabel=r'谱系信号参数 $\lambda$',ylabel='相对最大值的对数似然')
    note(fig,.05,.139,r'$C_\lambda=\lambda C+(1-\lambda)\,\mathrm{diag}(C)$。')
    note(fig,.05,.064,'λ = 0 时仅保留对角项，λ = 1 时恢复布朗树协方差。',MUT)
    note(fig,.545,.139,'模拟叶长 A–D：'+', '.join(f'{v:.2f}' for v in trait[:4])+' mm')
    note(fig,.545,.064,'模拟叶长 E–H：'+', '.join(f'{v:.2f}' for v in trait[4:])+' mm',MUT)
    finish(fig,'fig_ch07_04_phylogenetic_signal','Pagel 系数与谱系信号的似然轮廓',r'在已知树和 $0\leq\lambda\leq1$ 上，保持对角方差并令非对角协方差变为原值的 $\lambda$ 倍。右图在每个候选值上重新估计均值和方差尺度，并将最大对数似然平移到零。八个模拟叶端值给出 $\hat\lambda=0.500$，该估计随观测性状、树与模型变化。')


def graph(p='AB',q='DE'):
    single=(set('ABCDE')-set(p+q)).pop()
    return [('u',p[0]),('u',p[1]),('v',single),('w',q[0]),('w',q[1]),('u','v'),('v','w')]
def bipartitions(edges):
    adj=defaultdict(set)
    for i,j in edges:adj[i].add(j);adj[j].add(i)
    leaves={n for n in adj if len(adj[n])==1}
    def side(n,prev):
        if n in leaves:return {n}
        return set().union(*(side(k,n) for k in adj[n]-{prev}))
    def canonical(a,b):
        return '|'.join(sorted([''.join(sorted(a)),''.join(sorted(b))],key=lambda s:(len(s),s)))
    return {canonical(side(a,b),side(b,a)) for a,b in edges if a not in leaves and b not in leaves}
def draw_five(a,p,q,c):
    single=(set('ABCDE')-set(p+q)).pop()
    pos={p[0]:(.10,.84),p[1]:(.10,.17),q[0]:(.90,.84),q[1]:(.90,.17),
         single:(.5,.97),'u':(.28,.50),'v':(.5,.50),'w':(.72,.50)}
    for u,v in graph(p,q):
        color=c if (u,v)==('u','v') else TEAL if (u,v)==('v','w') else INK
        seg(a,[pos[u][0],pos[v][0]],[pos[u][1],pos[v][1]],color,3.5 if color!=INK else 1.65)
    for n in 'ABCDE':
        x,y=pos[n];label(a,x,y+.075 if y>.51 else y-.075,n,ha='center',fontweight='bold',fontsize=12)
    for n in 'uvw':a.scatter(*pos[n],s=18,c=INK,zorder=3)

def rf_tree_distance():
    a,b=bipartitions(graph()),bipartitions(graph('AC'))
    assert a=={'AB|CDE','DE|ABC'} and b=={'AC|BDE','DE|ABC'}
    n=len(a^b);den=len(a)+len(b)
    fig=canvas(); header(fig,.055,.96,'a',r'无根树 $T_1$','保留两条非平凡内部边。')
    header(fig,.54,.96,'b',r'无根树 $T_2$','叶集合相同，D、E 始终成对。')
    for xx,p,cl,cap in [(.07,'AB',COP,'AB | CDE'),(.55,'AC',BLUE,'AC | BDE')]:
        ax=panel(fig,[xx,.35,.38,.40],(0,1),(-.04,1.12));draw_five(ax,p,'DE',cl)
        note(fig,xx+.01,.28,'独有分裂  '+cap,cl);note(fig,xx+.01,.20,'共同分裂  DE | ABC',TEAL)
    note(fig,.055,.065,fr'分裂集合的对称差给出 $d_{{\rm RF}}={n}$，用两棵树的内部边总数 2 + 2 归一化，距离为 {n/den:.2f}。')
    finish(fig,'fig_ch08_01_rf_tree_distance','Robinson--Foulds 距离逐边比较无根树',r'在相同五叶集合上，两棵二叉无根树各有两条非平凡内部边。删除一条内部边，把叶集划成两个无顺序的子集。两棵树共享 $\mathrm{DE}\mid\mathrm{ABC}$，其余各有一项独有分裂。按对称差计数的 RF 距离为 2，以 $2(n-3)=4$ 归一化后为 0.50。')

def induced(edges,tips):
    tips=set(tips)
    res=set()
    for sp in bipartitions(edges):
        a,b=sp.split('|');s=tips&set(a);t=tips&set(b)
        if len(s)==len(t)==2:res.add('|'.join(sorted([''.join(sorted(s)),''.join(sorted(t))])))
    assert len(res)==1
    return res.pop()
def draw_quartet(a,x0,y0,qu,c):
    (l,r)=qu.split('|');coords=[(x0+.03,y0+.29),(x0+.03,y0-.29),(x0+.97,y0+.29),(x0+.97,y0-.29)]
    seg(a,[x0+.28,x0+.72],[y0,y0],c,3)
    for idx,(x,y) in enumerate(coords):
        node=x0+(.28 if idx<2 else .72)
        seg(a,[node,x-.03 if idx>=2 else x+.03],[y0,y],INK)
        label(a,x,y,l[idx] if idx<2 else r[idx-2],ha='center',fontweight='bold')
def quartet_discordance():
    sets=list(combinations('ABCDE',4));qs=[(induced(graph(),s),induced(graph('AC'),s)) for s in sets]
    diff=sum(x!=y for x,y in qs);assert diff==2
    fig=canvas();header(fig,.05,.96,'a','剪到同一组四个叶端','依次删除其余叶端，压缩度数为 2 的节点。')
    header(fig,.525,.96,'b','枚举五叶树的全部四元组',r'每一行均对应一组叶端，分母为 $\binom{5}{4}=5$。')
    a=panel(fig,[.05,.28,.42,.45],(-.03,2.34),(-.27,1.7))
    for i,j in enumerate([0,2]):
        yy=1.33-.95*i
        label(a,0,yy+.30,'',fontsize=8)
        for k,(xq,col) in enumerate(zip(qs[j],(COP,BLUE))):draw_quartet(a,k*1.22,yy,xq,col)
    label(a,.50,1.65,r'$T_1$',COP,ha='center');label(a,1.72,1.65,r'$T_2$',BLUE,ha='center')
    label(a,1.11,.87,'ABCD  /  冲突',COP,ha='center',fontsize=9)
    label(a,1.11,-.08,'ABDE  /  一致',TEAL,ha='center',fontsize=9)
    b=panel(fig,[.525,.25,.435,.50],(0,4),(0,6))
    for j,name in enumerate(['叶集合',r'$T_1$',r'$T_2$','关系']):label(b,j+.5,5.57,name,ha='center',fontweight='bold')
    for i,(s,(q1,q2)) in enumerate(zip(sets,qs)):
        y=4.65-i;b.add_patch(Rectangle((.04,y-.43),3.92,.86,facecolor=WARM if q1!=q2 else MIST,edgecolor='none'))
        for j,txt in enumerate([''.join(s),q1,q2,'一致' if q1==q2 else '冲突']):label(b,j+.5,y,txt,TEAL if q1==q2 else COP,ha='center')
    note(fig,.05,.11,'同一处邻近子树交换会同时改变多个四元组。',MUT)
    note(fig,.525,.11,'冲突 2 组 / 已解析 5 组 = 0.40。')
    finish(fig,'fig_ch08_02_quartet_discordance','四元组不一致从哪个叶子集合产生',r'比较具有 AB、DE 两对樱桃和 AC、DE 两对樱桃的五叶树。樱桃指与同一内部节点相邻的两个叶。两棵树在五个四元组上均已解析，ABCD 和 ABCE 所诱导的无根分裂不同，另三组相同，四元组不一致比例为 $2/5$。若有多分叉，需另报未解析的四元组数以及所选的分母。')
def weighted_tree(a,lengths):
    la,lb,lc,ld,le,lab,lde=lengths; y={'A':4,'B':3,'C':2,'D':1,'E':0}
    seg(a,[0,0],[.5,3.5]); seg(a,[0,lab],[3.5,3.5],COP,2.6);seg(a,[0,lde],[.5,.5],TEAL,2.6)
    seg(a,[lab,lab],[3,4]);seg(a,[lde,lde],[0,1])
    starts=[lab,lab,0,lde,lde]
    for n,x,w in zip('ABCDE',starts,lengths[:5]):
        seg(a,[x,x+w],[y[n],y[n]]);label(a,x+w+.005,y[n],n,fontweight='bold',fontsize=10)
    seg(a,[.005,.055],[-.66,-.66]);label(a,.064,-.66,'0.05',fontsize=9,color=MUT)
def branchscore_distance():
    v1=np.array([.10,.12,.09,.10,.13,.08,.04]);v2=np.array([.10,.16,.09,.10,.10,.02,.06])
    delta=v2-v1;dist=np.linalg.norm(delta);assert np.isclose(dist**2,.0065)
    fig=canvas((11.65,4.75))
    header(fig,.038,.96,'a',r'树 $T_1$','统一标尺，水平枝长有量纲。')
    header(fig,.355,.96,'b',r'树 $T_2$','叶顺序和拓扑均与左图相同。')
    header(fig,.68,.96,'c','逐边计算差值',r'差值定义为 $b_2-b_1$。')
    for x,vs in [(.045,v1),(.36,v2)]:
        a=panel(fig,[x,.32,.282,.45],(-.015,.245),(-.88,4.4));weighted_tree(a,vs)
    b=panel(fig,[.70,.27,.259,.52],(-.08,.065),(-.52,6.6),True)
    b.barh(np.arange(7),delta,color=[COP if v<0 else TEAL for v in delta],height=.53)
    b.axvline(0,color=MUT,lw=.8);b.set_yticks(np.arange(7),['A','B','C','D','E','AB','DE']);b.invert_yaxis()
    b.set(xticks=[-.06,0,.04],xlabel='枝长差 / 替换每位点')
    for i,v in enumerate(delta):
        if abs(v)<1e-12:b.plot(0,i,'o',color=MUT,ms=3)
    note(fig,.04,.205,'枝长 A、B、C、D、E、AB、DE',MUT)
    note(fig,.04,.125,r'$T_1$   0.10  0.12  0.09  0.10  0.13  0.08  0.04')
    note(fig,.04,.060,r'$T_2$   0.10  0.16  0.09  0.10  0.10  0.02  0.06')
    note(fig,.68,.080,r'$d_{\rm BS}=\sqrt{0.0065}=0.0806$')
    finish(fig,'fig_ch08_03_branchscore_distance','在相同拓扑上辨别枝长变化',r'无根五叶树以中间内部节点作为绘图起点。横向距离与枝长成正比，竖直连接线仅排布叶端。按相同分裂配对全部五条外枝和两条内枝，逐边长度差的平方和为 0.0065，开方得到 branch score 距离 0.0806 替换/位点。这对树的无权 RF 距离为零。')

if __name__=='__main__':
    abba_baba();phylo_covariance();pgls_residuals();phylogenetic_signal()
    rf_tree_distance();quartet_discordance();branchscore_distance()
    (__import__("pub_fig").OUT / "all_statscompare.json").write_text(json.dumps(RECORDS,ensure_ascii=False,indent=2),'utf8')

