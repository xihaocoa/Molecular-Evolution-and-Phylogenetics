"""Two publication figures for chapter 2. One file is enough to reproduce both.

Methods: Yang (1994), doi:10.1007/BF00160154; Lewis (2001),
doi:10.1080/106351501753462876. The DNA matrix and trees are didactic.
"""
from pathlib import Path
import numpy as np
from scipy import stats, special
from matplotlib.patches import Rectangle
from pub_fig import PALETTE as C, plt, save_pub_fig

def ptitle(ax, title):
    ax.set_title(title, loc='left', fontsize=13, fontweight='bold', pad=12)

def interval_rates(alpha, categories):
    probs = np.linspace(0.,1.,categories+1)
    cuts = stats.gamma.ppf(probs, a=alpha, scale=1/alpha)
    # r*f(r; a,a) equals the density f(r; a+1,a) as E[r]=1.
    rates = categories*np.diff(special.gammainc(alpha+1, alpha*cuts))
    assert np.isclose(rates.mean(),1.) and np.all(np.diff(rates)>0)
    return cuts, rates

def row_table(ax, labels, values, y0, y1):
    ax.text(.005,y0,labels[0],ha='left',va='center',fontsize=10,color=C['Muted'])
    ax.text(.005,y1,labels[1],ha='left',va='center',fontsize=10,color=C['Muted'])
    for j,(span,mean) in enumerate(values):
        x=.323+j*.184
        ax.text(x,y0,span,ha='center',va='center',fontsize=8.8,color=C['Ink'])
        ax.text(x,y1,mean,ha='center',va='center',fontsize=11.5,color=C['Teal'],fontweight='bold')

def gamma_figure():
    fig=plt.figure(figsize=(11.65,4.85),layout='none')
    ax=fig.add_axes([.066,.315,.398,.56]); bx=fig.add_axes([.575,.315,.405,.56])
    left=fig.add_axes([.066,.047,.398,.135]); right=fig.add_axes([.575,.051,.405,.140])
    x=np.linspace(.001,4.5,1800)
    settings=[(.25,'Copper','-'),(.8,'Steel','--'),(2,'Teal','-.'),(10,'Ink',':')]
    for a,col,ls in settings:
        ax.plot(x,stats.gamma.pdf(x,a=a,scale=1/a),color=C[col],ls=ls,lw=2.2,
                label=rf'$\alpha={a:g}$')
    ax.set(xlim=(0,4.5),ylim=(0,3.0),xticks=range(5),yticks=np.arange(0,3.1,.5),
           xlabel=r'相对替换速率 $r$',ylabel=r'概率密度 $f(r)$')
    ax.grid(axis='y',lw=.6);ax.legend(ncol=2,loc='upper right',columnspacing=1.4,handlelength=2.4)
    ptitle(ax,'(a)  同一均值下的位点速率分布')
    bx.set(xlim=(0,4.5),ylim=(0,1.025),xticks=range(5),yticks=[0,.25,.5,.75,1],
           xlabel=r'相对替换速率 $r$',ylabel=r'累积概率 $F(r)$')
    bx.set_yticklabels(['0','0.25','0.50','0.75','1.00'])
    cuts,rates=interval_rates(.5,4)
    for j in range(4):
        bx.axhspan(j/4,(j+1)/4,facecolor=C['Mist' if j%2==0 else 'WarmMist'],lw=0)
    for j,q in enumerate(cuts[1:-1],1):
        h=j/4
        bx.plot([0,q,q],[h,h,0],ls=(0,(3,2)),color=C['Muted'],lw=1.05)
        bx.plot(q,h,'o',ms=5,mec='white',mew=.65,mfc=C['Copper'],zorder=5)
    for j in range(4):
        bx.text(4.39,(j+.5)/4,rf'$P_{j+1}=0.25$',ha='right',va='center',
                color=C['Muted'],fontsize=9.6)
    bx.plot(x,stats.gamma.cdf(x,a=.5,scale=2),color=C['Teal'],lw=2.2)
    ptitle(bx,r'(b)  $\alpha=0.5$ 时的四个等概率类别')
    for a in (left,right):a.set(xlim=(0,1),ylim=(0,1));a.axis('off')
    left.text(0,.88,r'$r\sim\mathrm{Gamma}(\alpha,\mathrm{rate}=\alpha)$'
              r'，$\mathrm{E}(r)=1$，$\mathrm{Var}(r)=1/\alpha$。',fontsize=11,va='center')
    left.text(0,.48,r'当 $\alpha=0.25$ 时，$P(r<0.1)=$'+f'{stats.gamma.cdf(.1,.25,scale=4):.3f}。',fontsize=10.3,va='center')
    left.text(0,.11,r'当 $\alpha<1$ 时，密度在零点右侧趋于无穷。',fontsize=10,color=C['Muted'],va='center')
    right.text(0,.99,r'代表速率 $r_j=4\int_{q_{j-1}}^{q_j}r f(r)\,\mathrm{d}r$，四类均值的平均数为 1。',va='center',fontsize=10.2)
    right.plot([0,1],[.79,.79],color=C['Muted'],alpha=.4,lw=.6)
    bounds=[f'{q:.3f}' for q in cuts[1:-1]] + [r'$\infty$']
    row_table(right,['分位上界','条件均值'],list(zip(bounds,[f'{k:.6f}' for k in rates])),.59,.17)
    # Boundaries are displayed rounded; exact endpoints computed above.
    right.text(.0,-.17,'从零开始分组，末组上界为无穷。',fontsize=8.8,color=C['Muted'])
    save_pub_fig(fig,'fig_ch02_04_gamma_rate_heterogeneity');plt.close(fig)
    return cuts,rates

def example_alignment():
    ncol=12
    mat=np.tile(np.array(list('ACACACACACAC')), (4,1))
    mat[:,2]=list('GGAA');mat[:,6]=list('TTCC');mat[:,9]=list('AGAA')
    var=np.flatnonzero(np.any(mat!=mat[[0]],axis=0))
    ix=np.flatnonzero(mat[0]!=mat[2])
    assert var.tolist()==[2,6,9] and ix.tolist()==[2,6]
    assert all(''.join(mat[:,j]) in ('AAAA','CCCC') for j in range(ncol) if j not in var)
    return mat,var

def matrix(ax,mat,columns,var,anchor_x,anchor_y,cell_width,cell_height):
    taxa=('人','黑猩猩','小鼠','大鼠')
    for i,taxon in enumerate(taxa):
        ax.text(anchor_x-.025,anchor_y-(i+.5)*cell_height,taxon,ha='right',va='center',
                color=C['Ink'],fontsize=11)
    for idx,j in enumerate(columns):
        x=anchor_x+idx*cell_width
        ax.text(x+cell_width/2,anchor_y+.011,str(j+1),ha='center',va='bottom',
                fontsize=9.1,color=C['Copper' if j in var else 'Muted'])
        for i in range(4):
            y=anchor_y-(i+1)*cell_height
            color=C['WarmMist'] if j in var else C['Mist']
            ax.add_patch(Rectangle((x,y),cell_width,cell_height,facecolor=color,edgecolor='white',lw=1.1))
            ax.text(x+cell_width/2,y+.50*cell_height,mat[i,j],va='center',ha='center',
                    fontfamily='DejaVu Sans Mono',fontsize=11.8,color=C['Copper' if j in var else 'Ink'])
        if j in var:
            ax.plot([x+.003,x+cell_width-.003],[anchor_y-.001]*2,lw=1.7,color=C['Copper'])

def teaching_tree(ax,mid,height,total,color,xroot=.285,scale=1.32):
    # Two internal and four terminal edges by construction all have length e.
    e=total/6
    ys=mid+np.array([1.5,.5,-.5,-1.5])*height
    xnode=xroot+e*scale; xtip=xroot+2*e*scale
    for hi,lo in ((0,1),(2,3)):
        yy=(ys[hi]+ys[lo])/2
        ax.plot([xroot,xnode],[yy,yy],color=color,lw=1.65,solid_capstyle='butt')
        ax.plot([xnode,xnode],[ys[lo],ys[hi]],color=color,lw=1.65,solid_capstyle='butt')
        for k in (hi,lo):
            ax.plot([xnode,xtip],[ys[k]]*2,color=color,lw=1.65,solid_capstyle='butt')
    ax.plot([xroot,xroot],[np.mean(ys[2:]),np.mean(ys[:2])],color=color,lw=1.65)
    for y,sp in zip(ys,['人','黑猩猩','小鼠','大鼠']):
        ax.text(xtip+.012,y,sp,va='center',ha='left',fontsize=9.4)
    assert np.isclose((2*(xnode-xroot)+4*(xtip-xnode))/scale,total)
    return scale

def snp_figure():
    fig=plt.figure(figsize=(11.65,5.9),layout='none')
    gs=fig.add_gridspec(1,2,width_ratios=[1.13,1],left=.024,right=.984,bottom=.035,top=.922,wspace=.16)
    ax=fig.add_subplot(gs[0,0]);bx=fig.add_subplot(gs[0,1])
    for a in (ax,bx):
        a.set(xlim=(0,1),ylim=(0,1));a.axis('off')
    ptitle(ax,'(a)  常数列过滤如何改变错配率');ptitle(bx,'(b)  相同拓扑下的枝长标尺')
    mat,var=example_alignment()
    ax.text(.016,.951,'完整比对：12 列',fontsize=12,fontweight='bold',va='center')
    ax.text(.016,.915,'青灰底为 9 个常数列，铜褐底为 3 个 SNP。',fontsize=10,color=C['Muted'],va='center')
    matrix(ax,mat,range(12),var,.119,.841,.0715,.0555)
    ax.annotate('',xy=(.119+1.5*.0715,.497),xytext=(.119+1.5*.0715,.588),
                arrowprops=dict(arrowstyle='-|>',lw=1.35,color=C['Muted']))
    ax.text(.29,.559,'仅保留原位点 3、7、10',fontsize=10.8,va='center')
    matrix(ax,mat,var,var,.119,.419,.0715,.052)
    ax.text(.435,.415,'人 与 小鼠',fontsize=11.5,fontweight='bold',va='center')
    ax.text(.435,.352,'第 3、7 列不同',fontsize=10.4,va='center')
    ax.text(.435,.300,'第 10 列相同',fontsize=10.4,va='center')
    ax.axhline(.159,xmin=.016,xmax=.98,lw=.8,color=C['Muted'],alpha=.55)
    ax.text(.016,.106,r'完整比对  $2/12=16.7\%$',fontsize=12.1,color=C['Teal'],va='center')
    ax.text(.016,.046,r'仅含 SNP  $2/3=66.7\%$',fontsize=12.1,color=C['Copper'],va='center')
    totals=[.18,1.15,.18]
    mids=[.824,.584,.344]
    desc=[('完整序列','参考真树'),('仅 SNP','未校正'),('仅 SNP','Lewis +ASC')]
    cols=[C['Ink'],C['Copper'],C['Teal']]
    for k,(mid,total,(label,sub),col) in enumerate(zip(mids,totals,desc,cols)):
        bx.text(.008,mid+.043,label,fontsize=11.1,fontweight='bold',color=col,va='center')
        bx.text(.008,mid,sub,fontsize=10.5,color=col,va='center')
        bx.text(.008,mid-.044,f'总树长 {total:.2f}',fontsize=10.1,color=col,va='center')
        scale=teaching_tree(bx,mid,.050,total,col)
        if k<2:bx.axhline(mid-.119,xmin=.004,xmax=.993,color=C['Muted'],lw=.6,alpha=.3)
    xx=.285;y=.174
    bx.plot([xx,xx+.1*scale],[y,y],lw=1.5,color=C['Ink'])
    bx.vlines([xx,xx+.1*scale],y-.009,y+.009,color=C['Ink'],lw=1.2)
    bx.text(xx+.1*scale+.027,y,'0.10 替换/位点（三树共用）',va='center',fontsize=9.7)
    bx.text(.008,.103,r'$P(x\mid V,T)=P(x\mid T)/[1-P(\mathrm{constant}\mid T)]$',fontsize=11.2,color=C['Teal'],va='center')
    bx.text(.008,.049,'V 表示位点可变。三棵树为给定树长的尺度示例，',fontsize=9.6,va='center')
    bx.text(.008,.006,'实际校正估计随数据波动，左图 3 个 SNP 未用于拟合树长。',fontsize=9.6,va='center')
    save_pub_fig(fig,'fig_ch02_05_ascertainment_bias_snp');plt.close(fig)

if __name__=='__main__':
    print(gamma_figure())
    snp_figure()

