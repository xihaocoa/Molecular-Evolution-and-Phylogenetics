"""Render the English edition's worked examples. All values are illustrative."""
from pathlib import Path
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from math import comb
out=Path(os.environ.get("TEXTBOOK_FIGURES_ROOT", Path(__file__).resolve().parents[2]/"build"/"figures"))/"en"
out.mkdir(parents=True, exist_ok=True)
a,b,c='#00766f','#b25833','#244058'
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#b3c8c9','axes.labelcolor':c,'xtick.color':c,'ytick.color':c,'legend.frameon':False,'pdf.fonttype':42})
def setup():
 global ax,fig
 fig,ax=plt.subplots(figsize=(7.4,2.55),layout="constrained")
 ax.grid(axis='y',lw=.6,color='#dbe6e6');ax.set_axisbelow(True)
def end(num,x,y):
 ax.set(xlabel=x,ylabel=y)
 if ax.get_legend_handles_labels()[1]: ax.legend(ncol=2,fontsize=9)
 fig.savefig(out/f'{num:02d}.pdf');plt.close(fig)
def line(x,y,label=None,color=a):
 ax.plot(x,y,label=label,lw=2.2,color=color)
def bars(x,y,ylabel,n,colors=None):
 setup(); ax.bar(x,y,color=colors or [a,b]*((len(x)+1)//2),width=.57)
 end(n,'',ylabel)
t=np.linspace(0,700,301)
setup()
for n,clr in zip([50,100,500],[b,a,c]):line(t,(1-1/(2*n))**t,f'N = {n}',clr)
end(1,'Generations','Fraction of diversity retained')
setup();p=np.linspace(0,.735,210)
line(p,p,'Observed difference',c);line(p,-.75*np.log1p(-4*p/3),'JC69 distance',a)
end(2,'Observed difference per site','Distance per site')
setup();ax.set_axis_off()
for y,w,tips,clr in [(3,3,'AB',a),(1,4,'CD',b)]:
 ax.plot([1,w,w,6],[y,y,y+.42,y+.42],color=clr,lw=2.7)
 ax.plot([w,w,6],[y,y-.42,y-.42],color=clr,lw=2.7)
 for v,t in zip([y+.42,y-.42],tips):ax.text(6.08,v,t,va='center',color=c,weight='bold')
 ax.text(w+.1,y,'u' if tips=='AB' else 'v',va='center',color=clr)
ax.plot([0,0,6],[2,0,0],color=c,lw=2.7);ax.plot([0,1,1,1],[2,2,3,1],color=c,lw=2.7)
ax.text(6.08,0,'O',va='center',color=c,weight='bold');ax.text(.81,2.17,'x');ax.text(-.17,2,'r')
for i in range(7):ax.text(i,-.6,str(i),ha='center',color=c)
ax.text(3,-1.12,'Path length from the root',ha='center',color=c)
ax.set(xlim=(-.3,6.35),ylim=(-1.25,3.58));end(3,'','')
bars(['AB | CD','AC | BD','AD | BC'],[8,12,12],'Parsimony steps',4,[a,c,c])
setup();x=np.linspace(.0005,.005,300);line(x,.04/(2*x));end(5,'Rate per site per year','Age in years for d = 0.04')
setup();k=np.arange(7);ax.bar(k,[comb(6,i)*(2/3)**i*(1/3)**(6-i) for i in k],color=[a]*6+[b],width=.6);end(6,'Count in six independent trials, p = 2/3','Probability')
setup();x=np.arange(2);ax.bar(x-.17,[.003,.009],.33,color=a,label='Within');ax.bar(x+.17,[.004,.012],.33,color=b,label='Between');ax.set_xticks(x,['Region A','Region B']);ax.set_ylim(0,.015);end(7,'','Diversity per site')
setup();x=np.arange(10);line(x,1-x/9);ax.scatter(x,1-x/9,color=a);end(8,'Shared internal splits on 12 tips','Normalized RF')
setup();ax.step([0,2,3,4],[2,3,4,4],where='post',color=a,lw=3);ax.set(ylim=(1.5,4.4),yticks=[2,3,4]);end(9,'Time since the crown split','Surviving lineages')
setup();x=np.linspace(.005,1,200);line(x,-np.log(x));end(10,'Probability assigned to the correct class','Negative log probability')
setup();x=np.linspace(0,1);line(x,x*(1-x)/100);end(11,'Population frequency','Sampling variance, N = 100')
setup();line(x,.1*x+.7*(1-x));ax.scatter([.3,.8],[.52,.22],s=44,color=b,zorder=3);end(12,'Weight given to the first region','Standardized proportion')
setup();line(x,x,'Perfect observation',c);line(x,.02+.9*x,'Observation error',b);end(13,'True proportion','Expected observed proportion')
setup();x=np.arange(3);ax.bar(x-.17,[.8,.1,.1],.33,color=a,label='Collection P');ax.bar(x+.17,[.6,.3,.1],.33,color=b,label='Collection Q');ax.set_xticks(x,['Tree 1','Tree 2','Tree 3']);end(14,'','Relative frequency')
setup();line([0,1],[2,4],'Group 1');line([0,1],[6,12],'Group 2',b);ax.set_xticks([0,1],['Condition A','Condition B']);end(15,'','Mean response')
setup();ax.axhline(0,color=c,lw=.9);ax.bar(['A','B','C'],[-.002,.005,.001],width=.5,color=[b,a,a]);end(16,'Illustrative branches','Observed minus expected')
setup();x=np.arange(1,1001);line(x,np.cumsum(1/x));end(17,'Number of records','Cumulative harmonic sum')
setup();x=np.linspace(.1,.999,200);line(x,np.exp(-x*np.log(x)-(1-x)*np.log((1-x)/9)));end(18,'Proportion in the first of ten categories','Effective number')

