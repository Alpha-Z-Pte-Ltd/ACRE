"""Figure 4: CO-Bench, three metrics for ACRE, three LLM-based methods, the bare LLM and the classical solver."""
from pathlib import Path
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
OUT = HERE / 'output'
rows = json.loads((HERE / 'data' / 'fig4_cobench.json').read_text())['methods']

plt.rcParams.update({
    'font.family': 'DejaVu Sans', 'font.size': 10,
    'axes.spines.top': False, 'axes.spines.right': False,
    'axes.spines.left': False, 'axes.edgecolor': '#9aabb6',
    'text.color': '#253344', 'axes.labelcolor': '#253344',
    'xtick.color': '#465868', 'ytick.color': '#465868',
    'pdf.fonttype': 42, 'svg.fonttype': 'none',
})
# ACRE, three search baselines, one-shot model, and published classical solver.
y = [0, 1.45, 2.45, 3.45, 4.9, 6.35]
colours = ['#c45f1c'] + ['#c9c1b8'] * (len(rows) - 1)
fig, axs = plt.subplots(1, 3, figsize=(11.4, 5.2), sharey=True)
fig.subplots_adjust(left=.20, right=.985, top=.91, bottom=.16, wspace=.15)
panels = zip(
    axs, ['avg', 'valid', 'surv'],
    ['a  Average score', 'b  Valid rate', 'c  Survival rate'],
    ['Mean normalized score', 'Fraction of problems', 'Mean fraction of instances'],
)
for ax, key, title, xlabel in panels:
    values = [row[key] for row in rows]
    bars = ax.barh(y, values, color=colours, height=.67)
    for index, (bar, value) in enumerate(zip(bars, values)):
        ax.text(value + .02, bar.get_y() + bar.get_height() / 2,
                f'{value:.3f}', va='center', fontsize=9,
                fontweight='bold' if index == 0 else 'normal')
    for split in [.72, 4.18, 5.62]:
        ax.axhline(split, color='#dce3e8', linewidth=.7)
    ax.set_xlim(0, 1.17)
    ax.set_xticks([0, .5, 1])
    ax.tick_params(axis='y', length=0)
    ax.set_xlabel(xlabel, fontsize=9, labelpad=10)
    ax.set_title(title, fontsize=12, fontweight='bold', loc='left', pad=12)
# Source provenance is retained in the data sidecar; the figure has no footer.
axs[0].set_yticks(y, [row['name'] for row in rows])
axs[0].set_ylim(7.05, -.7)
axs[0].get_yticklabels()[0].set_fontweight('bold')
for ext in ['svg', 'pdf', 'png']:
    fig.savefig(OUT / f'fig4.{ext}', dpi=240, facecolor='white', bbox_inches='tight')
plt.close(fig)
print('fig4')
