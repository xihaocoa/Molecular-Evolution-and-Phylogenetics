"""Build the bilingual reader and embed its illustrations using Pandoc."""
from pathlib import Path
import argparse
import re
import html
import json
import base64
import subprocess


here = Path(__file__).resolve().parent
root = here.parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", type=Path, default=root/"docs/index.html")
args=parser.parse_args()
ids=['history','pathogens','biology','mathematics']+[f'ch{i:02}' for i in range(1,19)]+['exercises','appA','appB','appC','references']
data={'ids':ids,'zh':[],'en':[]}
for lang in ('zh','en'):
  for name in ids:
    f = root / "notebooks" / lang / (name + ".Rmd")
    src = f.read_text(encoding="utf-8")
    title = json.loads(re.search(r'^title:\s*(.+)$',src,re.M)[1])
    src = src.split('\n---\n',1)[1]
    src = re.sub(r'(?m)^### Q(\d+)\n',r'\n<div class="exercise">\n\n',src)
    src = re.sub(r'(<summary>(?:Show solution|查看解答)</summary>.*?</details>)',r'\1\n\n</div>\n',src,flags=re.S)
    result = subprocess.run(['pandoc','--from=markdown+raw_html+markdown_in_html_blocks+tex_math_dollars+pipe_tables','--to=html5','--mathml','--wrap=none','--no-highlight'],input=src,encoding="utf-8",capture_output=True,check=True)
    if result.stderr:
        print(result.stderr)
    body = result.stdout
    def inline(m):
        asset = (f.parent / m[1]).resolve()
        if asset.parent != (root/'notebooks/images').resolve() or asset.suffix!='.webp':
            raise ValueError("Reader images must be WebP files in notebooks/images")
        return 'src="data:image/webp;base64,' + base64.b64encode(asset.read_bytes()).decode() + '"'
    body = re.sub(r'src="([^"]+)"',inline,body)
    body = re.sub(r'<p>(<img [^>]*>)\s+(<img [^>]*>)</p>\s*<p>([^<]*?)</p>',r'<figure class="pair"><div>\1\2</div><figcaption>\3</figcaption></figure>',body)
    body = re.sub(r'<figure>\s*(<img [^>]*>)\s*<figcaption[^>]*>.*?</figcaption>\s*</figure>\s*<p>((?:<strong>)?(?:Figure |Plate |图\s*).+?)</p>',r'<figure>\1<figcaption>\2</figcaption></figure>',body)
    body = body.replace('<table','<div class="scroll"><table').replace('</table>','</table></div>')
    data[lang].append([title,body])
    print(lang,name,body.count('<pre'),body.count('<math'),body.count('<img'),body.count('<details'),body.count('<div class="exercise">'),body.count('<figure'),body.count('<table'))
template = (here / "template.html").read_text(encoding="utf-8")
script = (here / "reader.js").read_text(encoding="utf-8")
out = template.replace('__JS__',script).replace('__JSON__',json.dumps(data,ensure_ascii=False).replace('</','<\\/'))
args.output.parent.mkdir(exist_ok=True, parents=True)
args.output.write_text(out,encoding="utf-8")
print(args.output)
