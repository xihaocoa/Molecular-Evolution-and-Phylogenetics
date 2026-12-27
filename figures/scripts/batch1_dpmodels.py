"""Chapter 2, illustrations 2 and 3: global alignment and substitution models."""
from itertools import combinations
from math import atan2, degrees, hypot, sqrt

from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Rectangle
from matplotlib.transforms import Affine2D
import numpy as np
from pub_fig import PALETTE, plt, save_pub_fig

ink, teal, copper, steel, muted, mist, warm = [PALETTE[key] for key in
    ("Ink", "Teal", "Copper", "Steel", "Muted", "Mist", "WarmMist")]

def drawing(ax, width, height):
    ax.set(xlim=(0, width), ylim=(0, height))
    ax.set_axis_off()

def text(ax, x, y, label, **kw):
    options = dict(ha="left", va="center", color=ink)
    options.update(kw)
    return ax.text(x, y, label.replace("−","-"), **options)

def rounded(ax, x, y, w, h, face, edge="none", **kw):
    box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.0,rounding_size=0.11",
                         facecolor=face, edgecolor=edge, **kw)
    ax.add_patch(box)
    return box

def make_dp(x, y, match=2, mismatch=-1, gap=-2):
    # Prefix lengths are the array coordinates. Traceback returns every optimum.
    a = np.zeros((len(x)+1, len(y)+1), dtype=int)
    a[0,:] = np.arange(a.shape[1])*gap
    a[:,0] = np.arange(a.shape[0])*gap
    for i in range(1,a.shape[0]):
        for j in range(1,a.shape[1]):
            a[i,j] = max(a[i-1,j-1] + (match if x[i-1]==y[j-1] else mismatch),
                         a[i-1,j]+gap, a[i,j-1]+gap)
    def trace(i,j):
        if (i,j)==(0,0):
            yield [(0,0)]
            return
        choices = []
        if i and j:
            choices.append((i-1,j-1,match if x[i-1]==y[j-1] else mismatch))
        if i:
            choices.append((i-1,j,gap))
        if j:
            choices.append((i,j-1,gap))
        for pi,pj,v in choices:
            if a[i,j] == a[pi,pj]+v:
                for rest in trace(pi,pj):
                    yield [(i,j)]+rest
    return a,list(trace(len(x),len(y)))

def alignment(x,y,path):
    a,b=[],[]
    for (i,j),(ii,jj) in zip(path,path[1:]):
        a.append(x[i-1] if i!=ii else "-")
        b.append(y[j-1] if j!=jj else "-")
    return "".join(reversed(a)),"".join(reversed(b))

def plot_alignment():
    x,y="ACTTG","ACTG"
    score,paths=make_dp(x,y)
    paths.sort(key=lambda path:alignment(x,y,path)[1].index("-"))
    assert score[-1,-1]==6
    assert [alignment(x,y,p) for p in paths]==[(x,"AC-TG"),(x,"ACT-G")]
    fig,(left,right)=plt.subplots(1,2,figsize=(11.5,4.9),width_ratios=[1.04,1])
    fig.set_constrained_layout_pads(w_pad=.14, h_pad=.11, wspace=.06)
    for ax in (left,right):
        drawing(ax,10,9.55)
    left.set_title("(a) 全局比对的得分矩阵",loc="left")
    right.set_title("(b) 两条最优路径给出的列同源假设",loc="left")
    text(left,.03,9.17,"匹配 +2    错配 −1    空位 −2",fontsize=10.3)
    text(left,.03,8.57,"行 X = ACTTG     列 Y = ACTG",color=muted,fontsize=9.2)
    x0,y0,dx,dy=1.75,7.17,1.63,.98
    def xy(i,j):
        return x0+j*dx,y0-i*dy
    traced = set(paths[0])|set(paths[1])
    for i,row in enumerate(score):
        for j,v in enumerate(row):
            cx,cy=xy(i,j)
            left.add_patch(Rectangle((cx-dx/2,cy-dy/2),dx,dy,linewidth=.65,
                                     edgecolor="#CFD9DB",facecolor=mist if (i,j) in traced else "white"))
    for j,c in enumerate([r"$\varnothing$",*y]):
        text(left,*xy(-.91,j),c,fontsize=11.3,ha="center",weight="bold")
    for i,c in enumerate([r"$\varnothing$",*x]):
        text(left,*xy(i,-.74),c,fontsize=11.3,ha="center",weight="bold")
    p1,p2=(list(zip(p,p[1:])) for p in paths)
    common=set(p1)&set(p2)
    for edge in dict.fromkeys(p1+p2):
        start,end=edge
        dashed=edge in p2 and edge not in common
        arrow=FancyArrowPatch(xy(*start), xy(*end), arrowstyle="-|>",
                    mutation_scale=10.5, linewidth=2.15, color=teal, linestyle=(0,(1.4,1.05)) if dashed else "-",
                    shrinkA=8.4, shrinkB=8.4,zorder=3)
        left.add_patch(arrow)
    for i,row in enumerate(score):
        for j,v in enumerate(row):
            cx,cy=xy(i,j)
            text(left,cx,cy,str(v).replace("-","−"), ha="center",
                 weight="bold" if (i,j) in traced else "normal",
                 color=teal if (i,j) in traced else ink,fontsize=11.4,zorder=4)
    text(left,.03,1.31,r"$F_{ij}=\max\{F_{i-1,j-1}+s_{ij},\ F_{i-1,j}-2,\ F_{i,j-1}-2\}$",fontsize=10.0)
    text(left,.03,.62,r"$F_{i0}=-2i,\quad F_{0j}=-2j$"+"。箭头从右下角回溯。",color=muted,fontsize=9.2)
    text(right,.03,9.17,"差别只发生在 X 的第 3、4 位连续 T。",fontsize=10.2)
    for case,(path,top) in enumerate(zip(paths,[8.03,4.45]),start=1):
        s1,s2=alignment(x,y,path)
        gap_at=s2.index("-")+1
        title="路径 "+str(case)+"    X 的第 "+str(gap_at)+" 位 T 对应空位"
        right.plot([.05,.9],[top,top],color=teal,lw=2.3,ls="solid" if case==1 else (0,(1.6,1.1)))
        text(right,1.13,top,title,color=teal,weight="bold",fontsize=10.6)
        for row,name,s in [(0,"X",s1),(1,"Y",s2)]:
            cy=top-1.00-.85*row
            text(right,.22,cy,name,color=muted,fontsize=10.3,weight="bold")
            for col,c in enumerate(s):
                cx=1.82+col*1.38
                if col==gap_at-1:
                    right.add_patch(Rectangle((cx-.64,cy-.398),1.28,.795,
                                              facecolor=warm,edgecolor="none"))
                text(right,cx,cy,"−" if c=="-" else c,
                     color=copper if col==gap_at-1 else ink,ha="center",fontsize=14,
                     family="DejaVu Sans Mono",weight="bold")
    right.plot([.03,9.85],[1.67,1.67],color="#CAD7D7",lw=.8)
    text(right,.03,1.12,"两条路径得分相同：4 × 2 − 2 = 6。", fontsize=10.3,weight="bold")
    text(right,.03,.57,"在此打分方案下，两个 T 的位置同源关系无法唯一区分。",fontsize=9.05,color=muted)
    save_pub_fig(fig,"fig_ch02_02_nw_alignment_dp")
    plt.close(fig)

def edge(ax, start, end, color, width=1.5, dash="solid", both=False, scale=10, **kw):
    arrow=FancyArrowPatch(start,end, arrowstyle="<|-|>" if both else "-|>",
                          mutation_scale=scale, lw=width,color=color,linestyle=dash,
                          shrinkA=0,shrinkB=0,**kw)
    ax.add_patch(arrow)

def plot_hierarchy():
    fig,(a,b)=plt.subplots(1,2,figsize=(11.5,5.30),width_ratios=[.90,1.22])
    fig.set_constrained_layout_pads(w_pad=.13,h_pad=.09,wspace=.065)
    drawing(a,8,8.9);drawing(b,10.8,8.95)
    a.set_aspect("equal",adjustable="box")
    a.set_title("(a) 四种碱基之间的可逆替换",loc="left")
    b.set_title("(b) 施加参数约束得到的模型层级",loc="left")
    text(a,.01,8.47,"HKY85 示例，转换交换率比 κ = 2。",fontsize=10.0)
    positions={"A":(4.02,6.84),"G":(1.96,4.95),"C":(6.08,4.95),"T":(4.02,3.06)}
    freq={"A":.32,"C":.18,"G":.20,"T":.30}
    radius={k:1.06*sqrt(v) for k,v in freq.items()}
    for left,right,face in [("G","A",mist),("T","C",warm)]:
        xi,yi=positions[left];xj,yj=positions[right]
        cx,cy=(xi+xj)/2,(yi+yj)/2
        length=hypot(xi-xj,yi-yj)+1.55
        box=FancyBboxPatch((cx-length/2,cy-.69),length,1.38,
            boxstyle="round,pad=0.02,rounding_size=.44",facecolor=face,
            edgecolor="#CDD6D5",linewidth=.75,
            transform=Affine2D().rotate_deg_around(cx,cy,degrees(atan2(yj-yi,xj-xi)))+a.transData)
        a.add_patch(box)
    text(a,.52,6.8,"嘌呤",fontsize=10.6,weight="bold",color=teal)
    text(a,6.19,3.26,"嘧啶",fontsize=10.6,weight="bold",color=copper)
    tv=[("A","C"),("A","T"),("G","C"),("G","T")]
    for i,j in tv+[("A","G"),("C","T")]:
        x0,y0=positions[i];x1,y1=positions[j];length=hypot(x1-x0,y1-y0)
        ux,uy=(x1-x0)/length,(y1-y0)/length
        start=(x0+ux*(radius[i]+.09),y0+uy*(radius[i]+.09))
        end=(x1-ux*(radius[j]+.09),y1-uy*(radius[j]+.09))
        is_ts=(i,j) not in tv
        edge(a,start,end,teal if is_ts else muted,width=2.6 if is_ts else 1.1,
             dash="solid" if is_ts else (0,(2,2.25)),both=True,scale=9.5)
    for k,(cx,cy) in positions.items():
        a.add_patch(Circle((cx,cy),radius[k],facecolor="white",edgecolor=ink,linewidth=1.4,zorder=4))
        text(a,cx,cy,k,ha="center",fontsize=12,weight="bold",zorder=5)
    a.plot([.08,.78],[2.02,2.02],color=teal,lw=2.6)
    text(a,.91,2.02,"转换（2 对）",fontsize=9.6)
    a.plot([3.76,4.46],[2.02,2.02],color=muted,lw=1.2,ls=(0,(2,2.25)))
    text(a,4.59,2.02,"颠换（4 对）",fontsize=9.6)
    text(a,.03,1.39,r"$q_{ij}\propto s_{ij}\pi_j$，圆面积表示平稳频率。",fontsize=10.0)
    text(a,.03,.77,r"$(\pi_A,\pi_C,\pi_G,\pi_T)=(0.32,\,0.18,\,0.20,\,0.30)$",fontsize=10.0)
    text(b,0,8.50,"括号内为模型自由度，箭头旁为减少的参数个数。",fontsize=9.8)
    nodes={
        "GTR":(5.35,7.61,2.63,"GTR (8)","一般可逆"),
        "SYM":(2.14,5.99,2.78,"SYM (5)","四种碱基等频"),
        "TN93":(7.86,5.99,3.71,"TN93 (5)","四种颠换的交换率相等"),
        "HKY85":(7.86,4.31,3.71,"HKY85 (4)","两种转换的交换率相等"),
        "K80":(2.67,2.57,3.25,"K80 (1)","等频，保留转换偏好"),
        "F81":(8.06,2.57,3.46,"F81 (3)","六种交换率相等"),
        "JC69":(5.35,.89,3.45,"JC69 (0)","等频，六种交换率相等")}
    h=.94
    def direct(k1,k2,loss,label_x,label_y):
        x1,y1,*_=nodes[k1];x2,y2,*_=nodes[k2]
        dx,dy=x2-x1,y2-y1
        # Trim at the first boundary of each rectangular node.
        start_ratio=min((nodes[k1][2]/2)/abs(dx) if dx else 10,(h/2+.055)/abs(dy))
        end_ratio=min((nodes[k2][2]/2)/abs(dx) if dx else 10,(h/2+.055)/abs(dy))
        edge(b,(x1+dx*start_ratio,y1+dy*start_ratio),(x2-dx*end_ratio,y2-dy*end_ratio),
             muted,width=1.3,scale=8.5,zorder=1)
        text(b,label_x,label_y,"−"+str(loss),ha="center",color=copper,fontsize=9.1,weight="bold",zorder=2)
    for spec in [
        ("GTR","SYM",3,3.37,6.98),("GTR","TN93",3,7.15,6.98),
        ("TN93","HKY85",1,8.26,5.16),("SYM","K80",4,1.98,4.27),
        ("HKY85","K80",3,5.30,3.65),("HKY85","F81",1,8.30,3.42),
        ("K80","JC69",1,3.44,1.53),("F81","JC69",3,7.41,1.55)]:
        direct(*spec)
    for key,(cx,cy,w,title,desc) in nodes.items():
        main=key in ("GTR","JC69")
        rounded(b,cx-w/2,cy-h/2,w,h,teal if main else mist,
                edge=teal if main else "#BDCDCC",linewidth=.9,zorder=3)
        text(b,cx,cy+.171,title,ha="center",fontsize=10.7,weight="bold",
             color="white" if main else ink,zorder=4)
        text(b,cx,cy-.189,desc,ha="center",fontsize=8.6,
             color="white" if main else ink,zorder=4)
    text(b,0,.025,"均以平均替换率为 1 定标，自由度不含树的枝长。",fontsize=8.9,color=muted)
    save_pub_fig(fig,"fig_ch02_03_nucleotide_models_hierarchy")
    plt.close(fig)

if __name__=="__main__":
    plot_alignment()
    plot_hierarchy()

