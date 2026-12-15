"""Figure 3: FrontierOR. a-d: four metrics for five methods over the same 100 official large instances;
e: ACRE versus the Gurobi reference on all FrontierOR tasks."""
from collections import defaultdict
from pathlib import Path
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
OUT = HERE / 'output'
DATA = HERE.parent / 'results' / 'data'
TASKS = DATA / 'frontieror_full_tasks.json'
INSTANCES = DATA / 'frontieror_full_instances.json'
EPS = 1e-6
rows = [dict(r, solution_quality=r['quality'])
        for r in json.loads((HERE / 'data' / 'fig3_frontieror.json').read_text())['methods']]

tasks = json.loads(TASKS.read_text(encoding='utf-8'))
instances = json.loads(INSTANCES.read_text(encoding='utf-8'))

# Use the lower median for even counts, as in the original figure.
gaps_by_task = defaultdict(list)
for instance in instances:
    if instance['status'] == 'compared':
        gaps_by_task[instance['task']].append(instance['signed_gap'])

medians = [
    sorted(gaps)[(len(gaps) - 1) // 2]
    for gaps in gaps_by_task.values()
]
n_cmp = len(medians)
n_na = sum(task['task'] not in gaps_by_task for task in tasks)

# Negative signed gaps favor ACRE. Exactly 1% and 5% go in the milder bands.
bins = [
    ('Beyond by >5%', sum(g < -.05 for g in medians)),
    ('Beyond by 1–5%', sum(-.05 <= g < -.01 for g in medians)),
    ('Beyond by ≤1%', sum(-.01 <= g <= -EPS for g in medians)),
    ('Match', sum(-EPS < g <= EPS for g in medians)),
    ('Behind by ≤1%', sum(EPS < g <= .01 for g in medians)),
    ('Behind by 1–5%', sum(.01 < g <= .05 for g in medians)),
    ('Behind by >5%', sum(g > .05 for g in medians)),
]
assert sum(count for _, count in bins) == n_cmp
assert n_cmp + n_na == len(tasks)

plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'font.size': 9,
    'axes.spines.top': False,
    'axes.spines.right': False,
    'axes.labelcolor': '#253344',
    'text.color': '#253344',
    'axes.edgecolor': '#9aabb6',
    'xtick.color': '#465868',
    'ytick.color': '#465868',
    'pdf.fonttype': 42,
    'svg.fonttype': 'none',
})

BLUE = '#28679a'
GRAY = '#abb7c1'
INK = '#465868'
SHADES = [
    '#163f60', '#3d7da9', '#85b3d2', BLUE,
    '#f2d0ae', '#e6a571', '#c06b3b',
]

names = [row['method'] for row in rows]
colors = [BLUE if name == 'ACRE' else GRAY for name in names]

metrics = [
    ('execution', 'a  Execution success'),
    ('feasibility', 'b  Feasibility'),
    ('solution_quality', 'c  Solution quality'),
    ('qte', 'd  Quality-time efficiency (QTE)'),
]

fig = plt.figure(figsize=(10.4, 10.9))
gs = fig.add_gridspec(
    3, 2,
    left=.15, right=.97,
    wspace=.65, hspace=.62,
    bottom=.06, top=.95,
    height_ratios=[1, 1, 1.55],
)
axs = [
    fig.add_subplot(gs[r, c])
    for r in range(2)
    for c in range(2)
]

for ax, (key, title) in zip(axs, metrics):
    values = [row[key] for row in rows]
    labels = names
    bars = ax.barh(labels, values, color=colors, height=.56)
    ax.invert_yaxis()
    ax.set_xlim(0, 1.16)
    ax.set_xticks([0, .5, 1])
    ax.set_xlabel('Score')
    ax.set_title(
        title, loc='left', fontweight='bold', pad=12, fontsize=10
    )
    ax.tick_params(axis='y', length=0)
    for bar, value in zip(bars, values):
        ax.text(
            value + .025,
            bar.get_y() + bar.get_height() / 2,
            f'{value:.2f}',
            va='center',
            fontsize=9,
        )

# Panel e percentages use comparable tasks as the denominator.
ax = fig.add_subplot(gs[2, :])
labels, counts = zip(*bins)
positions = list(range(len(bins)))
na_position = len(bins) + .9
bars = ax.barh(positions, counts, color=SHADES, height=.56)
ax.barh(na_position, n_na, color='white', edgecolor=GRAY,
        hatch='////', linewidth=.6, height=.56)
ax.set_yticks(positions + [na_position], [*labels, 'Not comparable'])
ax.invert_yaxis()
ax.tick_params(axis='y', length=0)
ax.set_xlim(0, 155)
ax.set_xticks([0, 25, 50, 75, 100])
ax.spines['bottom'].set_bounds(0, 100)
ax.set_xlabel('Number of tasks', x=50 / 155)
ax.set_title(f'e  ACRE (60 s) vs Gurobi (1 h) on {len(tasks)} FrontierOR tasks',
             loc='left', fontweight='bold', pad=12, fontsize=10)
for bar, count in zip(bars, counts):
    ax.text(count + 1.5, bar.get_y() + bar.get_height() / 2,
            f'{count} ({count / n_cmp:.0%})', va='center', fontsize=9)
ax.text(n_na + 1.5, na_position, str(n_na), va='center', fontsize=9)


def bracket(x, end, label, count):
    ax.plot([x - 1.5, x, x, x - 1.5], [-.3, -.3, end + .3, end + .3],
            color=INK, lw=.8, clip_on=False)
    ax.text(x + 2, end / 2, f'{label}\n{count} ({count / n_cmp:.0%})',
            va='center', fontsize=9, linespacing=1.3)


match = labels.index('Match')
within_1pct = labels.index('Behind by ≤1%')
match_or_better_count = sum(counts[:match + 1])
within_1pct_count = sum(counts[:within_1pct + 1])
bracket(103, match, 'Match or better', match_or_better_count)
bracket(129, within_1pct, 'At most 1%\nbehind', within_1pct_count)

for ext in ['svg', 'pdf', 'png']:
    fig.savefig(OUT / f'fig3.{ext}', dpi=220, facecolor='white', bbox_inches='tight')
plt.close(fig)
print('fig3')
