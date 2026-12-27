"""Refresh the single-file reader. Use --chapter zh/ch04 to update edited Rmd text.
Requires a current Pandoc for --chapter. R code is displayed without evaluation.
"""
from pathlib import Path
import argparse
import re
import html
import json
import base64
import subprocess
from html.parser import HTMLParser

here = Path(__file__).resolve().parent
root = here.parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--chapter", action="append", default=[], help="e.g. en/ch04 or zh/appA")
parser.add_argument("--output", type=Path, default=root / "build" / "index.html")
args = parser.parse_args()
original = (root / "docs/index.html").read_text(encoding="utf-8")
payload = re.search(r'<script type="application/json" id="data">(.*?)</script>', original, re.S)
if not payload:
    raise ValueError("Missing bundled book data")
data = json.loads(payload[1])
examples = [x.strip().split("\n", 1) for x in (here / "examples.txt").read_text(encoding="utf-8").split("===")]
for chapter in args.chapter:
    lang, name = chapter.split("/")
    if lang not in ("zh","en") or name not in data["ids"]:
        raise ValueError("Unknown language or chapter")
    i = data["ids"].index(name)
    f = root / "notebooks" / lang / (name + ".Rmd")
    src = f.read_text(encoding="utf-8")
    title = json.loads(re.search(r'^title:\s*(.+)$',src,re.M)[1])
    src = src.split('\n---\n',1)[1]
    src = re.sub(r'```\{r demo-[^\n]+\}', '```{.sim}', src)
    # Verbatim input is rendered as text, never executed during a web rebuild.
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
    body = re.sub(r'<h1[^>]*>R · ',r'<h1 id="sample">R · ',body)
    body = body.replace('<table','<div class="scroll"><table').replace('</table>','</table></div>')
    data[lang][i] = [title,body]
template = (here / "template.html").read_text(encoding="utf-8")
script = (here / "reader.js").read_text(encoding="utf-8")
out = template.replace('__JS__',script).replace('__JSON__',json.dumps(data,ensure_ascii=False).replace('</','<\\/'))
args.output.parent.mkdir(exist_ok=True, parents=True)
args.output.write_text(out,encoding="utf-8")
print(args.output)
