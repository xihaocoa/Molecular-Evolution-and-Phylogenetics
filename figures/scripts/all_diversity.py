"""Six worked textbook plates on tree comparison, diversification and tree representations."""
from itertools import combinations, product
from pathlib import Path
import json
import numpy as np
from matplotlib.lines import Line2D
from pub_fig import PALETTE, plt, save_pub_fig

INK,TEAL,COPPER,STEEL,GOLD,MUTED,MIST,WARM=(PALETTE[k] for k in ('Ink','Teal','Copper','Steel','Gold','Muted','Mist','WarmMist'))
META=[]

def canvas(w=11.5,h=4.9):
    return plt.figure(figsize=(w,h),layout="none")
def panel(fig,rect,title,xlim,ylim,off=False):
    a=fig.add_axes(rect)
    a.set(xlim=xlim,ylim=ylim)
    a.set_title(title,loc='left',fontweight='bold',pad=12,fontsize=12.7)
    if off:a.set_axis_off()
    return a
def note(fig,x,y,s,**kw):
    st=dict(fontsize=10,color=INK,ha='left',va='center')
    st.update(kw);fig.text(x,y,s,**st)
def emit(fig,stem,title,caption):
    save_pub_fig(fig,stem)
    plt.close(fig)
    META.append(dict(stem=stem,title=title,caption=caption))

def leaves(t):
    return [t] if isinstance(t,str) else leaves(t[0])+leaves(t[1])
def children(t):
    if isinstance(t,tuple):
        yield t
        yield from children(t[0]);yield from children(t[1])
def clades(t):
    ls=set(leaves(t))
    return {frozenset(leaves(n)) for n in children(t) if set(leaves(n))!=ls}
def orientations(t):
    if isinstance(t,str):
        yield t
    else:
        for a,b in product(orientations(t[0]),orientations(t[1])):
            yield (a,b);yield (b,a)
def cross(order,perm):
    positions={x:i for i,x in enumerate(perm)}
    return sum(positions[a]>positions[b] for a,b in combinations(order,2))
def mad(order,perm):
    return sum(abs(order.index(l)-perm.index(l)) for l in order)/len(order)
def treelines(ax,t,x,y,col=INK,lw=1.6,bcol=None):
    if isinstance(t,str):return
    a,b=t
    ax.plot([x[t]]*2,[y[a],y[b]],color=col,lw=lw,solid_capstyle='butt')
    for ch in t:
        ax.plot([x[t],x[ch]],[y[ch]]*2,color=bcol(ch) if bcol else col,lw=lw,solid_capstyle='butt')
        treelines(ax,ch,x,y,col,lw,bcol)
def ylayout(t,pos):
    if isinstance(t,str):return pos[t]
    pos[t]=sum(ylayout(ch,pos) for ch in t)/2
    return pos[t]
def locs(t):
    y={l:len(leaves(t))-1-i for i,l in enumerate(leaves(t))}
    ylayout(t,y);return y

def fig_tangle():
    left=((('A','B'),'C'),(('D','E'),'F'))
    right= (('F',('E','C')),('D',('A','B')))
    order=leaves(left)
    rotated=min(orientations(right),key=lambda t:(cross(order,leaves(t)),mad(order,leaves(t))))
    rf=len(clades(left)^clades(right))
    assert rf==6 and clades(right)==clades(rotated)
    fig=canvas(h=4.55)
    for j,(r,tit) in enumerate([(right,'(a) 原始叶序'),(rotated,'(b) 旋转乙树内部节点')]):
        a=panel(fig,[.04+.5*j,.21,.43,.62],tit,(0,1),(-.45,5.6),True)
        lo=leaves(r);cr=cross(order,lo);mv=mad(order,lo)
        for tree,xend,rootx,direction in [(left,.29,.015,1),(r,.71,.985,-1)]:
            y=locs(tree);x={l:xend for l in leaves(tree)}
            def height(n):
                return 0 if isinstance(n,str) else 1+max(height(s) for s in n)
            for n in children(tree):x[n]=xend-direction*height(n)*abs(rootx-xend)/height(tree)
            treelines(a,tree,x,y)
            for l in leaves(tree):
                color={'C':COPPER,'D':TEAL}.get(l,INK)
                a.text(xend+direction*.024,y[l],l,ha='center',va='center',color=color,fontweight='bold')
        yl=locs(left);yr=locs(r)
        for l in order:
            col={'C':COPPER,'D':TEAL}.get(l,MUTED)
            a.plot([.341,.659],[yl[l],yr[l]],color=col,alpha=.95 if l in 'CD' else .65,
                   lw=1.65 if l in 'CD' else 1.0,zorder=0)
        a.text(.17,5.44,'基因座甲',ha='center',fontsize=9.4,color=MUTED)
        a.text(.83,5.44,'基因座乙',ha='center',fontsize=9.4,color=MUTED)
        note(fig,.04+.5*j,.135,f'成对交叉数 = {cr}     平均叶序位移 = {mv:.2f} 个位置',fontweight='bold',color=TEAL)
    note(fig,.04,.045,f'青冈样株 A–F，教学基因树。固定甲的叶序，遍历乙的全部合法旋转。两图的有根 RF 距离均为 {rf}。',fontsize=9.3)
    emit(fig,'fig_ch08_04_tanglegram_rotation','旋转节点与对树图上的交叉',rf'两棵教学基因树有相同的六个叶标签。固定左树叶序，逐一枚举右树的合法旋转，按叶对的逆序数计算连线交叉。交叉数从 {cross(order,leaves(right))} 变为 {cross(order,leaves(rotated))}，两棵有根树非平凡后代集合的对称差始终为 {rf}。因此叶序及其位移可受绘图方式影响。')

BAL=((('A','B'),'C'),('D',('E','F')))
COMB=('A',('B',('C',('D',('E','F')))))
def time_tree(t,h=6):
    x={l:h for l in leaves(t)}
    if t==BAL:
        x.update({t:0,t[0]:1,t[1]:2,t[0][0]:3,t[1][1]:4})
    else:
        assert t==COMB
        x.update({n:i for i,n in enumerate(children(t))})
    return x
def abstract_time_tree(a,t,leaf_fmt=None,drawgrid=False):
    x=time_tree(t);y=locs(t)
    if drawgrid:
        for v in [0,1,2,3,4,6]:a.axvline(v,color=MUTED,lw=.56,alpha=.25,zorder=-2)
    treelines(a,t,x,y,col=INK,lw=1.8)
    for n in children(t):
        a.scatter(x[n],y[n],s=18,c=TEAL,zorder=4)
    for l in leaves(t):
        a.scatter(x[l],y[l],s=12,color=COPPER)
        a.text(x[l]+.08,y[l],leaf_fmt(l) if leaf_fmt else l,va='center',fontsize=9.6)
    a.set_yticks([]);a.spines['left'].set_visible(False)
    a.set_xticks([0,1,2,3,4,5,6]);a.set_xlabel('冠群根后的时间（百万年）')
    return x,y

def fig_ltt():
    fig=canvas(10.65,6.4)
    a=panel(fig,[.095,.57,.76,.29],'(a) 六条现生谱系的时间树',(-.05,6.46),(-.3,5.35))
    abstract_time_tree(a,BAL,drawgrid=True)
    a.set_xlabel('');a.set_xticklabels([]);a.spines['bottom'].set_visible(False);a.tick_params(axis='x',length=0)
    a.text(6.08,5.7,'样本',color=MUTED,fontsize=9)
    ts=time_tree(BAL);segs=[(ts[n],ts[ch]) for n in children(BAL) for ch in n]
    breaks=np.array([0,1,2,3,4,6]);counts=np.array([sum(i<=t<j for i,j in segs) for t in breaks[:-1]])
    area=sum(np.diff(breaks)*counts)
    assert counts.tolist()==[2,3,4,5,6] and area==sum(j-i for i,j in segs)==26
    b=panel(fig,[.095,.18,.76,.28],'(b) 与上图共用时间轴的 LTT',(-.05,6.46),(0,7))
    for i,(start,stop,k) in enumerate(zip(breaks[:-1],breaks[1:],counts)):
        b.fill_between([start,stop],0,k,color=MIST if i%2==0 else WARM)
        b.text((start+stop)/2,k+.22,f'{k} 支',ha='center',color=TEAL,fontweight='bold',fontsize=9.4)
        b.text((start+stop)/2,.45,f'{(stop-start)*k}',ha='center',color=MUTED)
    b.step(breaks,np.r_[counts,counts[-1]],where='post',color=TEAL,lw=2.4)
    b.set(xticks=range(7),yticks=[0,2,4,6],xlabel='冠群根后的时间（百万年）',ylabel='跨过截面的谱系数')
    note(fig,.095,.055,'各时间段的面积：2 ＋ 3 ＋ 4 ＋ 5 ＋ 12 ＝ 26 谱系百万年，与所有枝长之和相等。',fontsize=10.1)
    emit(fig,'fig_ch09_01_ltt_lineage_time','从时间树逐段计算谱系累积曲线',r'将冠群根设在横轴零点，六个现生样本均在第 6 百万年取样。根后四次分枝分别位于 1、2、3、4 百万年。采用左闭右开的边区间，五段谱系数为 2、3、4、5、6，现生时刻展示左极限。曲线下面积等于总枝长 $2+3+4+5+2\times6=26$ 谱系百万年。')

def depths(t,d=0):
    return {t:d} if isinstance(t,str) else {**depths(t[0],d+1),**depths(t[1],d+1)}
def imbalance(n):
    return abs(len(leaves(n[0]))-len(leaves(n[1])))
def fig_balance():
    fig=canvas(h=4.85)
    for j,(t,label) in enumerate([(BAL,'(a) 根分为两个三叶子树'),(COMB,'(b) 梳状树')]):
        deep=depths(t);times=time_tree(t);ns=sorted(children(t),key=times.get)
        imbalances=[imbalance(n) for n in ns];s=sum(deep.values());c=sum(imbalances)
        assert (s,c)==[(16,2),(20,10)][j]
        a=panel(fig,[.055+.51*j,.34,.40,.51],label,(-.12,7.0),(-.35,5.45))
        abstract_time_tree(a,t,lambda l:f'{l} · {deep[l]}')
        note(fig,.055+.51*j,.193,'叶端标记为样本名和根到叶的边数',fontsize=9,color=MUTED)
        note(fig,.055+.51*j,.128,rf'Sackin  $I_S={s}$     Colless  $I_C={c}$',color=TEAL if j==0 else COPPER,fontweight='bold',fontsize=12)
        note(fig,.055+.51*j,.064,'各分枝处两子树的叶数之差：'+'、'.join(map(str,imbalances)),fontsize=9.4)
    emit(fig,'fig_ch09_02_tree_balance','相同分枝时刻下的树形平衡差异',r'两棵六叶树有相同的内节点时刻和取样时刻。Sackin 指数把根到每个叶的边数相加，分别得到 $16$ 与 $20$。Colless 指数把每个内部节点两子树叶数之差的绝对值相加，分别得到 $2$ 与 $10$。图中使用有根二叉树的未标准化指数。')


def fig_sampling():
    # Internal times and end states for one resolved, fully observed history.
    history=((('A','Y'),(('B','C'),'E')),('F','X'))
    root=history; lineage,side=root; branch_a,branch_b=lineage; bc=branch_b[0]
    x={root:0,lineage:1,side:2,branch_b:2.5,bc:4,branch_a:5}
    x.update({l:6 for l in 'ABCEF'});x.update(X=3.5,Y=5.5)
    crown=('A',('B','C'))
    small={crown:1,crown[1]:4,'A':6,'B':6,'C':6}
    def edge_intervals(t,times):
        return [(times[node],times[ch]) for node in children(t) for ch in node]
    def steps(segs):
        grid=sorted({u for e in segs for u in e})
        vals=[sum(a<=v<b for a,b in segs) for v in grid[:-1]]
        return grid,vals+[vals[-1]]
    g,y=steps(edge_intervals(root,x));g2,y2=steps(edge_intervals(crown,small))
    assert y[:-1]==[2,3,4,5,4,5,6,5] and (g2,y2)==([1,4,6],[2,3,3])
    fig=canvas(11.9,4.7)
    aa=panel(fig,[.042,.255,.285,.58],'(a) 一次完整的分化与灭绝史',(-.18,6.60),(-.45,6.4))
    bb=panel(fig,[.359,.255,.242,.58],'(b) 三个入样叶的冠群树',(-.18,6.7),(-.18,2.2))
    cc=panel(fig,[.677,.255,.298,.58],'(c) 同一历史的谱系计数',(-.1,6.1),(0,7.7))
    yfull=locs(root)
    def draw_complete(n):
        if isinstance(n,str):return
        k,m=n
        aa.plot([x[n]]*2,[yfull[k],yfull[m]],color=MUTED,lw=1.2)
        for ch in n:
            has=bool(set(leaves(ch))&set('ABC'))
            extinct=ch in ('X','Y')
            aa.plot([x[n],x[ch]],[yfull[ch]]*2,color=TEAL if has else MUTED,
                    lw=1.8 if has else 1.4,ls='--' if extinct else '-')
            draw_complete(ch)
    draw_complete(root)
    for l in leaves(root):
        color=TEAL if l in 'ABC' else MUTED
        if l in 'ABC':aa.scatter(x[l],yfull[l],s=20,color=color,zorder=4)
        elif l in 'XY':aa.scatter(x[l],yfull[l],s=36,color=COPPER,marker='x',lw=1.6,zorder=4)
        else:aa.scatter(x[l],yfull[l],s=23,edgecolor=color,facecolor='white',lw=1.2,zorder=4)
        aa.text(x[l]+.14,yfull[l],l,va='center',fontsize=9.4)
    sy=locs(crown)
    treelines(bb,crown,small,sy,col=TEAL,lw=1.9)
    for l in leaves(crown):
        bb.scatter(6,sy[l],s=20,color=TEAL)
        bb.text(6.16,sy[l],l,va='center',fontsize=9.4)
    bb.scatter(1,sy[crown],s=27,color=COPPER,zorder=4)
    bb.text(1.15,sy[crown]-.18,'冠群根',color=COPPER,fontsize=9,va='top')
    for ax in (aa,bb):
        ax.spines['left'].set_visible(False);ax.set_yticks([])
        ax.set(xticks=[0,2,4,6],xlabel='自历史根起（百万年）')
    cc.step(g,y,where='post',color=INK,lw=2,label='完整历史')
    cc.step(g2,y2,where='post',color=TEAL,lw=2.4,ls='--',label='入样冠群')
    cc.set(xticks=[0,2,4,6],yticks=[0,2,4,6],xlabel='自历史根起（百万年）',ylabel='谱系数')
    cc.legend(loc='upper left',fontsize=9,ncol=2,handlelength=1.5,columnspacing=1)
    note(fig,.042,.119,'实心点：现生入样 A、B、C      空心点：现生漏采 E、F      叉号：在取样前灭绝的 X、Y',fontsize=9.6)
    note(fig,.042,.050,'在本例的 5 条现生谱系中取到 3 条，入样样本的最近共同祖先位于第 1 百万年。冠群 LTT 从这个节点开始。',fontsize=9.5)
    emit(fig,'fig_ch09_03_sampling_diversification','灭绝和不完整取样对重建树的影响',r'教学历史中，X、Y 分别在 3.5 和 5.5 百万年灭绝。现生的五支中有三支入样。删去两条灭绝支与两个漏采叶，再压缩单子节点，入样冠群只保留第 1、4 百万年的分枝。右图只在入样冠群根以后的区间绘制它的 LTT。不同的隐含历史也能产生同一棵入样树，因此仅凭这条曲线不能唯一确定灭绝率。')

def fig_lbi():
    tau=.8
    tree=(('A','B'),(('C','D'),'E'))
    root=tree;u,v=tree;w=v[0]
    x={root:0,u:1.5,v:1.5,w:1.9,**{l:3 for l in leaves(tree)}}
    yy=locs(tree)
    ed=[(n,ch,x[ch]-x[n]) for n in children(tree) for ch in n]
    graph={}
    for a,b,l in ed:
        graph.setdefault(a,[]).append((b,l));graph.setdefault(b,[]).append((a,l))
    def traversal(src):
        dist={src:0};queue=[src]
        while queue:
            a=queue.pop()
            for b,l in graph[a]:
                if b not in dist:dist[b]=dist[a]+l;queue.append(b)
        return dist
    def score(node):
        d=traversal(node)
        exact=sum(tau*np.exp(-min(d[a],d[b])/tau)*(-np.expm1(-l/tau)) for a,b,l in ed)
        # Numerical midpoint integration on tree edges independently checks the closed form.
        integ=sum(l*np.mean(np.exp(-(min(d[a],d[b])+(np.arange(4000)+.5)*l/4000)/tau)) for a,b,l in ed)
        assert abs(exact-integ)<1e-7
        return exact
    su,sv=score(u),score(v)
    assert sv>su
    fig=canvas(11.6,4.85)
    a=panel(fig,[.055,.28,.32,.55],'(a) 五份参考样本的时间树',(-.06,3.50),(-.35,4.45))
    treelines(a,tree,x,yy)
    for n,lab,col in [(u,'U',TEAL),(v,'V',COPPER)]:
        a.scatter(x[n],yy[n],s=45,color=col,zorder=5)
        a.text(x[n]-.08,yy[n]+.16,lab,color=col,ha='right',fontweight='bold')
    for l in leaves(tree):a.text(3.09,yy[l],l,va='center',fontsize=10)
    a.set_yticks([]);a.spines['left'].set_visible(False);a.set(xticks=[0,1,2,3],xlabel='距根时间（千年）')
    b=panel(fig,[.455,.28,.195,.55],'(b) 节点邻域的 LBI',(-.6,1.65),(0,max(su,sv)*1.27))
    c=panel(fig,[.755,.28,.215,.55],'(c) 独立调查的样本占比',(-.65,1.65),(0,1.04))
    for ax,vals,labs in [(b,[su,sv],[f'{su:.3f}',f'{sv:.3f}']),(c,[.65,.35],['52/80','28/80'])]:
        ax.bar([0,1],vals,width=.48,color=[TEAL,COPPER])
        for j,(val,lab) in enumerate(zip(vals,labs)):ax.text(j,val+ax.get_ylim()[1]*.036,lab,ha='center',fontsize=10,fontweight='bold')
        ax.set_xticks([0,1],['U','V'])
    b.set_ylabel('指数加权树长（千年）')
    c.set_yticks([0,.25,.5,.75,1],['0','25%','50%','75%','100%'])
    note(fig,.055,.148,r'$\mathrm{LBI}_{\tau}(v)=\int_T e^{-d(v,x)/\tau}\,\mathrm{d}\ell(x)$，本例沿整棵参考树积分，'r'$\tau=0.8$ 千年。',fontsize=10.2)
    note(fig,.055,.062,'同一地点、同一月份另采青冈 80 株，经分型分到 U、V 两个支系。局部枝条更密的 V，在这份调查中的占比更低。',fontsize=9.5)
    emit(fig,'fig_ch09_04_lbi_lineage_frequency','局部分枝指数和同期样本频率',rf'树上距离为 $d$，采用衰减尺度 $\tau=0.8$ 千年，沿全部参考枝长对 $\exp(-d/\tau)$ 积分得到未标准化 LBI。U 与 V 的 LBI 分别为 {su:.3f}、{sv:.3f} 千年。独立调查中有 52 株属于 U、28 株属于 V。后者的分母是同地同期的 80 份成功分型样本。参考树为教学构造，两种统计量的问题和单位均不同。')
    return su,sv

def quartet_dist(pend,b):
    d=np.zeros((4,4))
    for i,j in combinations(range(4),2):
        d[i,j]=d[j,i]=pend[i]+pend[j]+(b if i//2!=j//2 else 0)
    return d
def signature(d):
    sums=np.sort([d[0,1]+d[2,3], d[0,2]+d[1,3], d[0,3]+d[1,2]])
    return sums,sums[1]-sums[0]
def distance_panel(a,d,leaf_names):
    for i in range(4):
        for j in range(4):
            val=d[i,j]
            a.add_patch(plt.Rectangle((j-.49,3-i-.49),.98,.98,
                                      facecolor=MIST if i!=j else WARM,edgecolor='white',lw=.8))
            a.text(j,3-i,'0' if val==0 else f'{val:.2f}',ha='center',va='center',
                   fontsize=11,color=INK if i!=j else MUTED)
    for i,l in enumerate(leaf_names):
        a.text(i,3.77,l,ha='center',va='center',color=TEAL,fontweight='bold')
        a.text(-.75,3-i,l,va='center',ha='center',color=TEAL,fontweight='bold')
    a.set_aspect('equal')
def fig_ml():
    d=quartet_dist([.10,.20,.30,.40],.25);perm=[2,0,3,1]
    d2=d[np.ix_(perm,perm)]
    s,gap=signature(d);s2,gap2=signature(d2)
    assert np.allclose(s,s2) and np.allclose(s,[1,1.5,1.5])
    train=np.array([.015,.045,.075,.10,.14,.175,.21,.29,.34,.40])
    examples=[quartet_dist([.1+.01*j,.08,.14,.2],b) for j,b in enumerate(train)]
    z=np.array([signature(dd)[1] for dd in examples]);weight=z@train/(z@z)
    assert np.allclose(weight,.5) and np.isclose(weight*gap,.25) and np.isclose(weight*gap2,.25)
    fig=canvas(11.8,4.65)
    a=panel(fig,[.043,.29,.267,.52],'(a) 按 A、B、C、D 排列',(-1.05,3.55),(-.55,4.0),True)
    b=panel(fig,[.345,.29,.267,.52],'(b) 行与列使用同一置换',(-1.05,3.55),(-.55,4.0),True)
    distance_panel(a,d,'ABCD');distance_panel(b,d2,'CADB')
    c=panel(fig,[.708,.29,.254,.52],'(c) 用不变特征预测内枝长',(0,.85),(0,.45))
    c.plot([0,.84],[0,.84*weight],color=INK,lw=1.5,label='线性拟合')
    c.scatter(z,train,s=27,color=TEAL,label='训练四叶树',zorder=3)
    c.scatter([gap],[weight*gap],marker='*',s=115,color=COPPER,label='两种叶序同点',zorder=5)
    c.set(xlabel=r'四点和的间距 $z=s_{(2)}-s_{(1)}$',ylabel='内枝长（替换/位点）',xticks=[0,.2,.4,.6,.8],yticks=[0,.1,.2,.3,.4]);c.legend(fontsize=8,loc='upper left')
    note(fig,.045,.174,'数据：四叶树 AB|CD，距离单位为替换/位点。两种排列的三个四点和排序后均为（1.00，1.50，1.50）。',fontsize=9.8)
    note(fig,.045,.082,r'从 10 棵加性训练树拟合 $\widehat{b}=wz$，得 $w=0.50$。两种叶序均预测 $\widehat{b}=0.25$，具体分裂仍须保留使四点和最小的标签配对。',fontsize=9.7)
    emit(fig,'fig_ch10_01_ml_tree_representation','叶标签重排与机器学习输入的置换不变性',r'对同一加性四叶距离矩阵同时置换行和列，数值位置改变。将三种四点和排序后，其前两项的差 $z$ 保持不变。在 10 棵无噪声训练树上以最小二乘拟合过原点模型 $\widehat b=wz$，得到 $w=0.50$，恰好复现四点公式。该模型预测内枝长度，从排序后的特征单独恢复具体叶标签的分裂需要额外信息。')

if __name__=='__main__':
    fig_tangle()
    fig_ltt()
    fig_balance()
    fig_sampling()
    print('LBI U,V',fig_lbi())
    fig_ml()
    (__import__("pub_fig").OUT / "all_diversity.json").write_text(json.dumps(META,ensure_ascii=False,indent=2),encoding='utf8')

