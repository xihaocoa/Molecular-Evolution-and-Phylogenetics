"""Rebuild teaching figures into build/figures without changing the book sources."""
from pathlib import Path
import subprocess
import sys
import os

root = Path(__file__).resolve().parents[1]
scripts = root / 'figures' / 'scripts'
output = root / 'build' / 'figures'
run = os.environ.copy()
run.update(TEXTBOOK_FIGURES_ROOT=str(output), MPLBACKEND="Agg", PYTHONUTF8="1")
programs = sorted(p for p in scripts.glob('*.py') if p.name != 'pub_fig.py')
for script in programs:
    print(f'Running {script.name}', flush=True)
    subprocess.run([sys.executable, str(script)], env=run, cwd=script.parent, check=True)
expected = {p.name for p in (root/'source'/'zh'/'figures_pub').glob('*.pdf')}
actual = {p.name for p in (output/'pdf').glob('*.pdf')}
if expected - actual:
    raise SystemExit(f'Missing figures: {sorted(expected-actual)}')
assert len(list((output/'en').glob('*.pdf'))) == 18
print(f'{len(expected)} Chinese PDFs and 18 English plots are available in {output}.')
