"""Shared helpers for the Store Sales project."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "Superstore Sales Dataset.csv"
CLEAN = ROOT / "data" / "processed" / "superstore_cleaned.csv"
ENRICHED = ROOT / "data" / "processed" / "superstore_enriched.csv"
IMG = ROOT / "images"
IMG.mkdir(exist_ok=True)

BLUE, ORANGE, AQUA, YELLOW, MAGENTA, GREEN, VIOLET, RED = (
    "#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647")
INK, MUTED, GRID = "#191919", "#666666", "#e6e6e6"

plt.rcParams.update({
    "font.size": 10, "axes.edgecolor": GRID, "axes.labelcolor": MUTED,
    "xtick.color": MUTED, "ytick.color": MUTED, "axes.spines.top": False,
    "axes.spines.right": False, "axes.grid": True, "grid.color": GRID,
    "axes.axisbelow": True, "axes.titleweight": "bold", "axes.titlecolor": INK,
    "axes.titlesize": 12, "axes.titlelocation": "left"})


def table_png(df, name, title, max_rows=6, max_cols=None, col_width=1.35):
    """Render the head of a dataframe as an image (used for before/after snapshots)."""
    d = df.head(max_rows)
    if max_cols:
        d = d.iloc[:, :max_cols]
    d = d.astype(str).apply(lambda s: s.str.slice(0, 22))
    fig, ax = plt.subplots(figsize=(max(6, col_width * len(d.columns)), 0.45 * (len(d) + 2) + 0.6))
    ax.axis("off")
    ax.set_title(title, loc="left", fontsize=11, fontweight="bold", color=INK)
    t = ax.table(cellText=d.values, colLabels=list(d.columns), loc="upper left", cellLoc="left")
    t.auto_set_font_size(False); t.set_fontsize(8); t.scale(1, 1.4)
    for (r, c), cell in t.get_celld().items():
        cell.set_edgecolor(GRID)
        if r == 0:
            cell.set_facecolor("#eef4fc"); cell.set_text_props(fontweight="bold", color=INK)
    fig.savefig(IMG / name, dpi=150, bbox_inches="tight")
    return fig


def bar_h(ax, labels, values, color=BLUE, fmt="${:,.0f}"):
    bars = ax.barh(labels, values, color=color, height=0.65)
    ax.invert_yaxis(); ax.grid(axis="y", visible=False)
    m = max(values)
    for b, v in zip(bars, values):
        ax.text(v + m * 0.01, b.get_y() + b.get_height() / 2, fmt.format(v), va="center", fontsize=8, color=INK)
    ax.set_xlim(0, m * 1.15)
    from matplotlib.ticker import MaxNLocator
    ax.xaxis.set_major_locator(MaxNLocator(4))
    if fmt.startswith("$"):
        ax.xaxis.set_major_formatter(lambda v, _: f"${v/1e3:,.0f}K")
