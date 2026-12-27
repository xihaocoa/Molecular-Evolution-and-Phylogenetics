"""Shared textbook figure settings. Import before creating axes."""
import os
import warnings
from pathlib import Path, PurePosixPath

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.ft2font import FT2Font

FONT_ORDER = ("Noto Sans CJK SC", "Noto Serif CJK SC", "Source Han Sans SC",
              "WenQuanYi Zen Hei", "WenQuanYi Micro Hei", "Droid Sans Fallback",
              "SimHei", "Microsoft YaHei", "Noto Sans CJK JP", "PingFang SC", "Noto Sans CJK TC", "Arial Unicode MS")
TEST_PHRASE = "单系群、并系群、时间树"
PALETTE = dict(Ink="#13293D", Teal="#0B5D5B", Copper="#9E472A",
               Steel="#2B6CB0", Gold="#C07A1F", Muted="#5A6B73",
               Mist="#EEF4F3", WarmMist="#F8F3EF")
def output_root():
    return Path(os.environ.get("TEXTBOOK_FIGURES_ROOT", Path(__file__).resolve().parents[2] / "build" / "figures"))


_HERE = Path(__file__).resolve().parent
for _otf in (_HERE / "NotoSansCJKsc-Regular.otf", _HERE / "NotoSansCJKsc-Bold.otf"):
    if _otf.exists():
        fm.fontManager.addfont(str(_otf))

def select_font():
    for family in FONT_ORDER:
        try:
            path = fm.findfont(fm.FontProperties(family=[family]), fallback_to_default=False)
        except ValueError:
            continue
        font = FT2Font(path)
        if all(font.get_char_index(ord(c)) for c in TEST_PHRASE):
            return family, path
    raise RuntimeError("No candidate font covers the Chinese test phrase.")

FONT, FONT_FILE = select_font()
OUT = output_root()
for extension in ("pdf", "png"):
    (OUT / extension).mkdir(parents=True, exist_ok=True)

mpl.rcParams.update({
    "font.family":"sans-serif", "font.sans-serif":[FONT, "DejaVu Sans"],
    "pdf.fonttype":42, "ps.fonttype":42, "pdf.use14corefonts":False,
    "mathtext.fontset":"dejavusans", "axes.unicode_minus":bool(FT2Font(FONT_FILE).get_char_index(0x2212)),
    "font.size":10, "axes.titlesize":12, "axes.labelsize":10,
    "axes.titleweight":"bold", "axes.titlelocation":"left",
    "axes.spines.top":False, "axes.spines.right":False,
    "axes.edgecolor":PALETTE["Ink"], "axes.labelcolor":PALETTE["Ink"],
    "text.color":PALETTE["Ink"], "xtick.color":PALETTE["Ink"], "ytick.color":PALETTE["Ink"],
    "grid.color":PALETTE["Muted"], "grid.alpha":0.20,
    "axes.prop_cycle":mpl.cycler(color=[PALETTE[k] for k in ("Teal","Copper","Steel","Gold","Muted")]),
    "axes.linewidth":0.95, "lines.linewidth":1.65, "legend.frameon":False,
    "figure.constrained_layout.use":True, "figure.facecolor":"white",
    "axes.facecolor":"white", "savefig.facecolor":"white", "savefig.transparent":False,
    "savefig.dpi":300, "savefig.bbox":"tight", "savefig.pad_inches":0.12,
})

def save_pub_fig(fig, stem):
    """Write the supplied stem verbatim in both publication formats."""
    if not isinstance(stem,str) or not stem or stem in {".",".."} or any(c in stem for c in "/\\"):
        raise ValueError("The stem must be a single filename component.")
    paths = tuple(OUT / fmt / (stem + "." + fmt) for fmt in ("pdf","png"))
    with mpl.rc_context({'figure.constrained_layout.use': False}), warnings.catch_warnings():
        warnings.filterwarnings("error", message=r"Glyph .* missing from font.*")
        fig.canvas.draw()
        for path in paths:
            fig.savefig(path, format=path.suffix[1:], dpi=300, bbox_inches="tight",
                        pad_inches=.12, facecolor="white", transparent=False)
    return paths

