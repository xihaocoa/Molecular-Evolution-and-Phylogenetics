"""Seven figures on reading phylogenies, neighbor joining, and pruning."""
from pathlib import Path
import json
from itertools import combinations
import numpy as np
from matplotlib.patches import Rectangle
from pub_fig import plt, PALETTE as P, save_pub_fig

I,T,C,B,G,M,S,W=[P[k] for k in ("Ink","Teal","Copper","Steel","Gold","Muted","Mist","WarmMist")]
stems=["fig_ch03_01_topology_rotation","fig_ch03_02_mono_para_poly","fig_ch03_03_branch_length_units","fig_ch03_04_rooting_splits","fig_ch03_05_crown_stem_tmrca","fig_ch04_01_neighbor_joining","fig_ch04_02_felsenstein_pruning"]
meta=[]
def page(n=2, width=11.2,height=4.9, top=.83,bottom=.21,wspace=.16,ratio=None):
    fig,axs=plt.subplots(1,n,figsize=(width,height),layout="none",
                        gridspec_kw={'width_ratios':ratio or [1]*n})
    fig.subplots_adjust(left=.052,right=.983,top=top,bottom=bottom,wspace=wspace)
    return fig,axs
def frame(ax,xmin,xmax,ymin,ymax):
    ax.set(xlim=(xmin,xmax),ylim=(ymin,ymax)); ax.set_axis_off()
def head(ax,letter,label,sub):
    ax.text(0,1.15,f"({letter})  {label}",transform=ax.transAxes,fontsize=13,ha='left',va='bottom',weight='bold')
    ax.text(0,1.045,sub,transform=ax.transAxes,fontsize=9.3,ha='left',va='bottom',color=M)
def legendline(fig,x,y,label,color=I,fontsize=10,weight='normal'):
    fig.text(x,y,label,fontsize=fontsize,color=color,weight=weight,va='center')
def line(ax,x,y,color=I,lw=1.6,**kw):
    return ax.plot(x,y,color=color,linewidth=lw,solid_capstyle='round',**kw)
def txt(ax,x,y,s,**kw):
    style=dict(ha="left",va="center",fontsize=10,color=I)
    style.update(kw);return ax.text(x,y,s,**style)
def drawtree(ax,children,root,x,order,names,colors=None,node_colors=None,dx=.1,tip_x=None,marker=False,width=2.1):
    colors=colors or {};node_colors=node_colors or {}
    y={name:len(order)-1-i for i,name in enumerate(order)}
    def walk(node):
        if node not in children:return y[node]
        ys=[walk(k) for k in children[node]];y[node]=sum(ys)/len(ys)
        for child,cy in zip(children[node],ys):
            col=colors.get((node,child),I)
            line(ax,[x[node],x[node]],[y[node],cy],color=col,lw=width)
            line(ax,[x[node],x[child]],[cy,cy],color=col,lw=width)
        return y[node]
    walk(root)
    for leaf in order:
        col=node_colors.get(leaf,I)
        if marker:ax.plot(x[leaf],y[leaf],'o',ms=4.0,color=col,zorder=4)
        txt(ax,(tip_x if tip_x is not None else x[leaf])+dx,y[leaf],names[leaf],color=col,fontsize=10.2)
    return y
def node(ax,x,y,color,open=False,form='o',size=6):
    ax.plot(x,y,marker=form,ms=size,mec=color,mfc='white' if open else color,mew=1.6,zorder=6,ls='none')
def save(fig,k,title,caption):
    save_pub_fig(fig,stems[k]);plt.close(fig);meta.append(dict(stem=stems[k],title=title,caption=caption))

def rotation():
    ch={'r':('v','m'),'v':('u','g'),'u':('h','c'),'m':('s','t')}
    nm=dict(h='人',c='黑猩猩',g='大猩猩',s='小鼠',t='大鼠')
    x={'r':0,'v':1.12,'m':1.7,'u':2.22,**{k:3.4 for k in nm}}
    def clades(v,tree):
        if v not in tree:return frozenset([v]),set()
        a,b=[clades(c,tree) for c in tree[v]]
        s=a[0]|b[0];return s,a[1]|b[1]|{s}
    rotations={**ch,'r':('m','v'),'m':('t','s'),'v':('g','u')}
    assert clades('r',ch)==clades('r',rotations)
    f,axes=page()
    for q,(ax,tree,order) in enumerate(zip(axes,[ch,rotations],[['h','c','g','s','t'],['t','s','g','h','c']])):
        frame(ax,-.22,4.58,-.45,4.45)
        head(ax,'ab'[q],['原始叶序','旋转三个内部节点'][q],['在节点 u 与 m 处分别识别一对姐妹种。','翻转根、v 与 m 处的两个子树。'][q])
        co={(p,k):T if p in ('u','v') or k=='v' else B if p=='m' or k=='m' else I for p,v in tree.items() for k in v}
        y=drawtree(ax,tree,'r',x,order,nm,colors=co,node_colors={k:T if k in 'hcg' else B for k in nm},marker=True)
        for k in ('v','u','m'):
            color=T if k=='u' or k=='v' else B
            node(ax,x[k],y[k],color);txt(ax,x[k]+.085,y[k]+.23,k,color=color,fontsize=10.4,weight='bold')
        node(ax,x['r'],y['r'],I,open=True)
    legendline(f,.052,.135,'节点 u 的后代：人、黑猩猩。节点 v 再包括大猩猩。',T)
    legendline(f,.052,.063,'两图中这三个单系群的成员逐一相同，横向长度仅作布局。',M)
    save(f,0,'旋转分枝与有根拓扑',r'五个叶端组成三个人为标出的非平凡内部群。交换同一父节点下两个子树的绘图次序后，u、v 和 m 各自的后代集合全部保留。核对有根拓扑时可逐一比较这些集合。')

def groups():
    ch={'r':('mam','rep'),'mam':('h','m'),'rep':('l','arc'),'arc':('c','b')}
    labels=dict(h='人',m='小鼠',l='蜥蜴',c='鳄鱼',b='麻雀')
    x={'r':0,'mam':1.35,'rep':1.05,'arc':2.05,**{k:3 for k in labels}}
    orders=list('hmlcb')
    f,axs=page(3,width=11.7,height=4.85,top=.82,bottom=.27,wspace=.17)
    for idx,ax in enumerate(axs):
        frame(ax,-.24,3.97,-.35,4.4)
        head(ax,'abc'[idx],['单系群','并系群','复系群'][idx],['鳄鱼、麻雀所在的主龙类','传统爬行动物，排除鸟类','按恒温性合并哺乳类和鸟类'][idx])
        chrom=[T,C,G][idx]
        tipsets=[set('cb'),set('lc'),set('hmb')]
        colored=[ [('rep','arc'),('arc','c'),('arc','b')],
                  [('r','rep'),('rep','l'),('rep','arc'),('arc','c')],
                  [('r','mam'),('mam','h'),('mam','m'),('arc','b')] ][idx]
        es={k:chrom for k in colored}
        y=drawtree(ax,ch,'r',x,orders,labels,colors=es,node_colors={k:chrom for k in tipsets[idx]},marker=True,dx=.1,width=2.25)
        key=['arc','rep','r'][idx]
        node(ax,x[key],y[key],chrom,open=(idx==2),size=7)
        if idx==2:
            for k in ('mam',):node(ax,x[k],y[k],chrom,size=5)
        ax.text(0,-.14,['纳入共同祖先及全部后代','纳入共同祖先，省略鸟支','选定两个分离群，排除其共同祖先'][idx],
                transform=ax.transAxes,color=chrom,fontsize=9.6,weight='bold')
    legendline(f,.052,.077,'彩色末端为选定成员。实心大圆表示纳入最近共同祖先，空心大圆表示将其排除。树上只展示五个代表。',M,9.5)
    save(f,1,'共同祖先与三种分组方式',r'三个面板使用同一棵有根树。主龙类示例包含已画出的鳄鱼与鸟及其共同祖先，传统爬行动物分组从祖先后代中去掉鸟支。按恒温性合并现生哺乳动物与鸟类时，分组排除它们更深的共同祖先。彩色线段标明相关谱系，精确的祖先纳入规则见各图下方。')

def units():
    ch={'r':('v','m'),'v':('u','g'),'u':('h','c')}
    nm=dict(h='人',c='黑猩猩',g='大猩猩',m='猕猴');order=list('hcgm')
    phy={'r':0,'v':.025,'u':.038,'g':.060,'h':.054,'c':.061,'m':.092}
    ages={'r':25,'v':9,'u':6,**{k:0 for k in nm}}
    sets=[{'r':0,'v':1,'u':2,**{k:3 for k in nm}},phy,{k:25-age for k,age in ages.items()}]
    f,axs=page(3,width=11.6,height=4.9,bottom=.27,wspace=.20)
    for idx,(ax,x) in enumerate(zip(axs,sets)):
        xend=[3,.092,25][idx]
        frame(ax,-.045*xend,xend*1.47,-.52,3.58)
        head(ax,'abc'[idx],['拓扑树','替换距离树','时间树'][idx],['横向长度供布局','横轴为每个位点的期望替换数','横轴为距今时间（Ma）'][idx])
        y=drawtree(ax,ch,'r',x,order,nm,colors={('u','h'):T,('u','c'):T},marker=True,dx=xend*.047)
        for k in ('r','v','u'):node(ax,x[k],y[k],T if k=='u' else I,open=k=='r',size=4)
        if idx==1:
            for a,b in [('r','v'),('v','u'),('u','h'),('u','c')]:
                txt(ax,(x[a]+x[b])/2,y[b]+.17,f'{x[b]-x[a]:.3f}',ha='center',fontsize=7.95,color=M)
            line(ax,[.01,.03],[-.30,-.30],lw=2.0);txt(ax,.034,-.30,'0.02 替换/位点',fontsize=8.5)
        if idx==2:
            line(ax,[0,25],[-.33,-.33],color=M,lw=.8)
            for a in [25,15,6,0]:
                h=25-a;line(ax,[h,h],[-.37,-.28],color=M,lw=.8)
                txt(ax,h,-.49,str(a),ha='center',fontsize=8.5,color=M)
            for k in ('r','v','u'):txt(ax,x[k]+.5,y[k]+.21,f'{ages[k]}',color=T,fontsize=9.0)
    legendline(f,.052,.125,'同一对姐妹种：人、黑猩猩。示例中的分子路径长为 0.016 + 0.023 = 0.039 替换/位点，共同祖先距今 6 Ma。',T,9.7)
    legendline(f,.052,.056,'枝长与年代是教学设定。将替换数换算为时间还需要速率或校准信息。',M,9.2)
    save(f,2,'拓扑、替换长度与时间的三种树图',r'同一拓扑采用三套横坐标。替换距离树中，人和黑猩猩之间的路径长为 $0.039$ 替换/位点，教学时间树把两者最近共同祖先放在距今 $6$ Ma。这里分别指定分子枝长与年代，用于辨认枝长单位。')


def rooting():
    leaves=['h','c','g','m']; nm=dict(h='人',c='黑猩猩',g='大猩猩',m='猕猴')
    edges=[('u','h',.012),('u','c',.018),('u','v',.016),('v','g',.015),('v','m',.045)]
    def distances(es):
        adj={}
        for a,b,d in es:
            adj.setdefault(a,[]).append((b,d));adj.setdefault(b,[]).append((a,d))
        def path(a,b,par=None):
            if a==b:return 0
            for c,d in adj[a]:
                if c==par:continue
                more=path(c,b,a)
                if more is not None:return more+d
        return np.array([path(a,b) for a,b in combinations(leaves,2)])
    f,ax=page(3,width=11.65,height=4.95,wspace=.19,bottom=.26)
    a=ax[0];frame(a,-.6,3.5,-.6,3.2)
    head(a,'a','无根树与候选根位','示例枝长的单位为替换/位点。')
    pos=dict(u=(.72,1.65),v=(2.07,1.65),h=(.12,2.75),c=(.12,.48),g=(2.75,2.75),m=(2.75,.48))
    for a_,b_,d in edges:
        p=np.array(pos[a_]);q=np.array(pos[b_]);line(a,[p[0],q[0]],[p[1],q[1]])
        mid=(p+q)/2
        offsets={'h':(-.42,.03),'c':(-.43,-.10),'v':(0,.20),'g':(.49,-.05),'m':(.5,-.06)}
        dx,dy=offsets[b_];txt(a,mid[0]+dx,mid[1]+dy,f'{d:.3f}',ha='center',fontsize=8.3,color=M)
    for k in leaves:
        xx,yy=pos[k];txt(a,xx,yy+(.21 if k in ('h','g') else -.23),nm[k],ha='center',fontsize=10.0)
    for tip,start,ratio,col,num in [('m','v',.020/.045,T,'1'),('c','u',.010/.018,C,'2')]:
        v=(1-ratio)*np.array(pos[start])+ratio*np.array(pos[tip])
        node(a,*v,col,form='D',size=6)
        txt(a,v[0]+(.18 if num=='1' else -.20),v[1]+.20,num,color=col,weight='bold',fontsize=9.7)
    for idx,par,tip,l1,l2,order,ch in [
        (1,'v','m',.020,.025,['h','c','g','m'],{'r':('v','m'),'v':('u','g'),'u':('h','c')}),
        (2,'u','c',.010,.008,['m','g','h','c'],{'r':('u','c'),'u':('v','h'),'v':('m','g')})]:
        ax0=ax[idx]; color=T if idx==1 else C
        head(ax0,'bc'[idx-1],['根位 1：猕猴作外群','根位 2：改到黑猩猩枝'][idx-1],['人和黑猩猩形成有根姐妹群。','演示根位变化对祖先关系的影响。'][idx-1])
        ed=[(a,b,d) for a,b,d in edges if {a,b}!={par,tip}]+[('r',par,l1),('r',tip,l2)]
        assert np.allclose(distances(ed),distances(edges))
        e={frozenset([a,b]):d for a,b,d in ed}
        x={'r':0.}
        def travel(k):
            for c in ch.get(k,[]):x[c]=x[k]+e[frozenset([c,k])];travel(c)
        travel('r')
        frame(ax0,-.003,.097,-.55,3.45)
        y=drawtree(ax0,ch,'r',x,order,nm,dx=.003,marker=True);node(ax0,0,y['r'],color,form='D',size=7)
        ax0.text(0,-.075,f'原枝分为 {l1:.3f} + {l2:.3f}',transform=ax0.transAxes,fontsize=9.6,color=color)
    legendline(f,.052,.11,'三个面板共有的内部二分割：{人，黑猩猩} | {大猩猩，猕猴}。',T)
    legendline(f,.052,.048,'重定根保留全部六个叶间距离，例如人至猕猴始终为 0.012 + 0.016 + 0.045 = 0.073 替换/位点。',M,9.4)
    save(f,3,'重定根保留二分割与叶间距离',r'同一棵无根四叶树可在两条边上分别插入根。插入点两侧的长度之和等于原边长，全部六对叶端的路径距离随之保留。猕猴作为外群有生物学依据，黑猩猩枝上的根位用于展示替代根位的拓扑后果。')

def crown():
    f,axs=page(2,width=11.4,height=5.0,ratio=[1.52,1],bottom=.20,wspace=.15)
    a,b=axs
    head(a,'a','现生与异时叶端的时间树','横轴为距今时间（Ma），实心菱形标记化石叶端。')
    ch={'r':('s','o'),'s':('k','f1'),'k':('u','q'),'u':('p','f2')}
    ages=dict(r=12,s=9,k=6,u=3,p=0,q=0,f1=7,f2=2,o=0)
    xx={k:12-age for k,age in ages.items()}
    nm=dict(p='红松（今）',q='偃松（今）',f1='化石 F1',f2='化石 F2',o='云杉（外群）')
    frame(a,-.45,15.5,-.67,4.55)
    colors={(p,c):(T if p in ('k','u') else C if (p,c) in [('r','s'),('s','k')] else I) for p,cc in ch.items() for c in cc}
    y=drawtree(a,ch,'r',xx,list(('p','f2','q','f1','o')),nm,colors=colors,dx=.3)
    for k in ['k','r']:node(a,xx[k],y[k],T if k=='k' else C,size=7)
    for k in ['f1','f2']:node(a,xx[k],y[k],G,form='D')
    line(a,[0,12],[-.5,-.5],color=M,lw=.8)
    for age in [12,9,7,6,3,2,0]:
        pos=12-age;line(a,[pos,pos],[-.55,-.44],color=M,lw=.8);txt(a,pos,-.75,str(age),ha='center',fontsize=8.6,color=M,clip_on=False)
    head(b,'b','先指定目标群，再读年龄','目标为图中两种现生松属样本。')
    frame(b,0,1,0,1)
    for y_,name,desc,color in [( .87,'12 Ma  茎年龄','松属一侧与云杉一侧分开。',C),
                              (.61,'6 Ma   冠年龄','红松、偃松两种现生样本的 MRCA。',T),
                              (.35,'3 Ma   另一对叶的 MRCA','红松与化石 F2 的祖先早于 F2 的采样。',I)]:
        b.add_patch(Rectangle((0,y_-.10),.012,.175,facecolor=color,edgecolor='none'))
        txt(b,.05,y_+.03,name,color=color,fontsize=11.5,weight='bold');txt(b,.05,y_-.055,desc,fontsize=9.4)
    txt(b,.00,.085,'从茎节点到冠节点相隔 12 - 6 = 6 Myr。',fontsize=9.6,color=M)
    legendline(f,.052,.072,'F1（7 Ma）位于冠群之外的茎支系，F2（2 Ma）落在冠群内部。化石年龄给出的最低年龄约束取决于其系统位置。',M,9.4)
    assert np.isclose(ages['r']-ages['k'],6)
    save(f,4,'冠年龄、茎年龄及异时样本的共同祖先',r'此处冠群以两种现生松属代表的最近共同祖先界定。茎年龄、冠年龄、化石采样年龄均从同一条距今时间轴读取。F$_1$ 位于茎支系，F$_2$ 位于冠群内，图中数字和化石关系均为教学设定。')


def neighbor():
    f,axs=page(2,width=11.5,height=5.0,ratio=[1.02,1.22],bottom=.20,wspace=.19,top=.815)
    D=np.array([[0,5,9,9,8],[5,0,10,10,9],[9,10,0,8,7],[9,10,8,0,3],[8,9,7,3,0]],dtype=float)
    r=D.sum(1);Q=(len(D)-2)*D-r[:,None]-r[None,:]
    mi=min(Q[i,j] for i,j in combinations(range(5),2))
    assert [(i,j) for i,j in combinations(range(5),2) if Q[i,j]==mi]==[(0,1)]
    la=D[0,1]/2+(r[0]-r[1])/(2*(len(D)-2));lb=D[0,1]-la
    assert np.allclose([la,lb],[2,3])
    dx=(D[0,2:]+D[1,2:]-D[0,1])/2
    D2=np.zeros((4,4));D2[1:,1:]=D[2:,2:];D2[0,1:]=D2[1:,0]=dx
    rr=D2.sum(1);Q2=2*D2-rr[:,None]-rr[None,:]
    assert np.allclose(dx,[7,7,6])
    tied=min(Q2[i,j] for i,j in combinations(range(4),2))
    assert [(i,j) for i,j in combinations(range(4),2) if Q2[i,j]==tied]==[(0,1),(2,3)]
    a,b=axs
    head(a,'a','怎样选出第一对近邻','上三角为距离 d，下三角为 Q，右侧是距离行和。')
    frame(a,-1.25,5.45,-.75,5.08)
    labels=['A  柳','B  杨','C  桦','D  云杉','E  冷杉']
    for j,name in enumerate('ABCDE'):txt(a,j,4.68,name,ha='center',weight='bold')
    txt(a,4.98,4.68,r'$r_i$',ha='center',color=M)
    for i,l in enumerate(labels):
        y=4-i
        txt(a,-.60,y,l,ha='right',fontsize=9.4)
        txt(a,4.98,y,f'{r[i]:.0f}',ha='center',color=M)
        for j in range(5):
            special=(i,j)==(1,0)
            face=C if special else S if j>i else W if j<i else 'white'
            a.add_patch(Rectangle((j-.465,y-.425),.93,.85,facecolor=face,edgecolor='none'))
            symbol='·' if i==j else str(int(D[i,j] if j>i else Q[i,j]))
            txt(a,j,y,symbol,ha='center',color='white' if special else I,weight='bold' if special else 'normal',fontsize=11)
    head(b,'b','接合 A 与 B，递推至无根树','边旁的整数为枝长，合并次序的并列可产生同一棵树。')
    frame(b,-.25,8.7,-.70,4.8)
    pos={'A':(.25,3.50),'B':(.25,.67),'u':(1.80,2.07),'v':(4.10,2.07),
         'C':(4.10,4.13),'w':(6.02,2.07),'D':(7.60,3.40),'E':(7.60,.84)}
    ed=[('u','A',2),('u','B',3),('u','v',3),('v','C',4),('v','w',2),('w','D',2),('w','E',1)]
    for l,rt,d in ed:
        pp,qq=np.array(pos[l]),np.array(pos[rt]);cc=T if l=='u' and rt in 'AB' else I
        line(b,[pp[0],qq[0]],[pp[1],qq[1]],color=cc)
        mid=(pp+qq)/2
        shifts={'A':(.03,.25),'B':(.03,-.25),'v':(0,.20),'C':(.18,.04),'w':(0,.20),'D':(.02,.25),'E':(.02,-.25)}
        sx,sy=shifts[rt];txt(b,mid[0]+sx,mid[1]+sy,str(d),ha='center',color=cc,fontsize=9.2)
    for k in 'uvw':
        node(b,*pos[k],T if k=='u' else I,size=4.5)
    for i,k in enumerate('ABCDE'):
        x,y=pos[k];txt(b,x+(0 if k in 'ABC' else .08),y+(.23 if k in 'ACD' else -.25),labels[i],ha='center',fontsize=10.2)
    txt(b,4.1,-.28,'d(A, C) = 2 + 3 + 4 = 9',ha='center',color=T,fontsize=10.3)
    # Check the recovered tree metric against every entry of the input.
    neigh={}
    for l,rt,d in ed:neigh.setdefault(l,[]).append((rt,d));neigh.setdefault(rt,[]).append((l,d))
    def dist(l,rt,pr=None):
        if l==rt:return 0
        for n,d in neigh[l]:
            if n!=pr:
                val=dist(n,rt,l)
                if val is not None:return val+d
    assert all(dist('ABCDE'[i],'ABCDE'[j])==D[i,j] for i,j in combinations(range(5),2))
    legendline(f,.052,.124,r'$Q_{ij}=(n-2)d_{ij}-r_i-r_j$。此例 $Q_{AB}=3\times5-31-34=-50$ 最小，A、B 到新节点的枝长分别为 2、3。',I,9.65)
    legendline(f,.052,.055,'缩并后 U 到 C、D、E 的距离为 7、7、6，下一轮 (U,C) 与 (D,E) 并列。所得树能精确重建全部 10 对输入距离。',M,9.35)
    save(f,5,'从邻接法的 Q 矩阵到枝长',r'五个植物标签仅标记教学样本。首次迭代中 $Q_{AB}=-50$ 为唯一最小值，原始距离最小的一对则是 D 与 E。AB 缩并后，剩余四个节点出现互补近邻对并列，可构造相同的无根树。图上的枝长重现给定的可加距离矩阵。')

def pruning():
    f,axs=page(2,width=11.5,height=5.05,ratio=[.86,1.16],bottom=.235,wspace=.18,top=.825)
    alphabet="ACGT"
    def trans(diag):
        return np.eye(4)*diag + (1-np.eye(4))*(1-diag)/3
    p,q,z=[trans(d) for d in [.75,.70,.85]]
    u=p[:,0]*p[:,2];msg=q@u;side=z[:,1];prod=msg*side;L=prod.mean()
    assert np.isclose(L,sum(.25*q[r,k]*p[k,0]*p[k,2]*z[r,1] for r in range(4) for k in range(4)))
    a,b=axs; head(a,'a','用叶端观测向根传递信息','三条教学序列各观察一个位点，碱基顺序为 A、C、G、T。')
    frame(a,-.15,3.75,-.45,2.5)
    ch={'R':('U','g'),'U':('h','c')}
    x={'R':0,'U':1.19,'h':2.30,'c':2.30,'g':2.30}
    y=drawtree(a,ch,'R',x,list('hcg'),{'h':'人       A','c':'黑猩猩   G','g':'大猩猩   C'},
        colors={('U','h'):T,('U','c'):T,('R','g'):B},dx=.14)
    for k in ['R','U']:
        node(a,x[k],y[k],I if k=='R' else T,size=6)
        txt(a,x[k]+.095,y[k]+.13,k,weight='bold')
    for (a1,b1,pd) in [('U','h','0.75'),('U','c','0.75'),('R','U','0.70'),('R','g','0.85')]:
        cx=x[a1]+.57*(x[b1]-x[a1]);txt(a,cx,y[b1]+.15,pd,ha='center',fontsize=9.8,color=M)
    head(b,'b','每次求和、相乘各做什么','列为父节点的假设状态，表中各项保留五位小数。')
    frame(b,-.05,7.62,-.65,4.38)
    cols=[2.3,3.78,5.26,6.74]
    for pos,l in zip(cols,alphabet):txt(b,pos,4.00,l,ha='center',weight='bold',color=T)
    for idx,(name,arr) in enumerate([('U 条件似然',u),('U 给 R 的消息',msg),('外侧叶给 R',side),('R 条件似然',prod)]):
        yy=3.25-idx*.86
        if idx in [0,3]:b.add_patch(Rectangle((-.02,yy-.32),7.57,.64,facecolor=S if idx==0 else W,edgecolor='none'))
        txt(b,.04,yy,name,fontsize=9.0,color=T if idx==0 else I)
        for x0,val in zip(cols,arr):txt(b,x0,yy,f'{val:.5f}',ha='center',fontsize=9.8)
    txt(b,.02,-.31,'根取等频先验。位点似然 L = '+f'{L:.8f}',color=C,weight='bold',fontsize=11.0)
    legendline(f,.052,.142,r'边上数字为保留原碱基的概率 $p$，JC69 对称转移矩阵的其他三项各为 $(1-p)/3$。',I,9.7)
    legendline(f,.052,.064,r'$L_U(i)=P_{iA}\,P_{iG}$，沿内部边传递 $\sum_j P_{ij}L_U(j)$，再乘外侧叶消息。表格的末行按根状态平均即可。',M,9.5)
    save(f,6,'Felsenstein 剪枝算法的逐节点条件似然',r'叶端的条件似然向量在所见碱基处取 1，其余取 0。内部节点先对一个子节点的未知状态求和，再将不同子树的消息相乘。示例用 JC69 对称转移矩阵，末行按根状态的等频先验求和，得到整个位点似然 $L='+f'{L:.8f}'+r'$。直接枚举 R、U 的十六个联合状态得到同一数值。')

if __name__=='__main__':
    rotation();groups();units();rooting();crown();neighbor();pruning()
    (__import__("pub_fig").OUT / "all_readtrees.json").write_text(json.dumps(meta,ensure_ascii=False,indent=2),encoding='utf8')

