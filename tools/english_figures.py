"""Render the 58 standalone English figures using the original drawing programs."""
import json, os, re, sys, runpy
from pathlib import Path
root=Path(__file__).resolve().parents[1]
scripts=root/'figures/scripts'
sys.path.insert(0,str(scripts))
import pub_fig as pf
from matplotlib.text import Text
from matplotlib.ticker import FixedLocator
dest=pf.OUT/'translated'
dest.mkdir(parents=True,exist_ok=True)
index=json.loads((root/'figures/english-labels.json').read_text())
collect=os.environ.get('COLLECT_LABELS')
textmap=index['labels']
def translate(fig,stem):
    name=index['plots'][stem]
    if collect:
        values=[t.get_text() for t in fig.findobj(Text) if re.search('[一-龥]',t.get_text())]
        (dest/(name+'.json')).write_text(json.dumps(values,ensure_ascii=False))
        return
    for ax in fig.axes:
        for axis in (ax.xaxis,ax.yaxis):
            if isinstance(axis.get_major_locator(), FixedLocator):
                labs=[t.get_text() for t in axis.get_ticklabels()]
                if any(t in textmap for t in labs):
                    axis.set_ticklabels([textmap.get(t,t) for t in labs])
    for t in fig.findobj(Text):
        src=t.get_text()
        if src not in textmap: continue
        val=textmap[src]
        t.set_text(val)
        t.set_fontfamily('DejaVu Sans')
        if len(val)>7:
            t.set_fontsize(t.get_fontsize()*.94)
    fig.savefig(dest/(name+'.pdf'),bbox_inches='tight',pad_inches=.12,facecolor='white')
    print(name,flush=True)
pf.save_pub_fig=translate
for p in sorted(scripts.glob('*.py')):
    if p.stem in {'pub_fig','english'}: continue
    if len(sys.argv)>1 and p.stem not in sys.argv[1:]:continue
    runpy.run_path(str(p),run_name="__main__")
    pf.plt.close('all')

