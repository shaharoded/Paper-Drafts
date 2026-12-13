"""Figure 4: next-day glycemia after day-K insulin adherence, within the same admission (cells G and I).

Run from anywhere: python plot_within_admission.py
Writes insulin_within_admission.{png,pdf} into jamia/figures.
"""
from pathlib import Path
import re

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
OUT = HERE.parents[1] / 'figures'

INK, MUTED, GRID = '#1f2328', '#59636e', '#d8dee4'
BLUE, ORANGE, TEAL, PURPLE = '#1f5f8b', '#b35c1e', '#2a8a7a', '#6b4c9a'
plt.rcParams.update({
    'font.family': 'DejaVu Sans', 'font.size': 9, 'axes.titlesize': 10,
    'axes.labelsize': 9, 'axes.edgecolor': MUTED, 'axes.labelcolor': INK,
    'xtick.color': MUTED, 'ytick.color': MUTED, 'text.color': INK,
    'axes.spines.top': False, 'axes.spines.right': False,
    'axes.titleweight': 'bold', 'axes.titlelocation': 'left',
})


def read_table(name, header_start):
    lines = (HERE / name).read_text().splitlines()
    i = next(n for n, l in enumerate(lines) if l.startswith(header_start))
    rows = []
    for l in lines[i + 1:]:
        if '|' not in l:
            break
        rows.append(l.split('|'))
    return pd.DataFrame(rows, columns=lines[i].split('|'))


def ci(text):
    return tuple(float(v) for v in re.findall(r'[+-]?\d+\.?\d*', text))


BANDS = ['>0-0.25', '0.25-0.5', '0.5-0.75', '0.75-<1', '1']
BAND_LABELS = ['0\n(ref)', '>0 to\n0.25', '0.25 to\n0.5', '0.5 to\n0.75', '0.75 to\n<1', '1']
band = read_table('coauthor_supporting_analyses_vm_section_i.txt', 'group|outcome|>0-0.25')
band = band.loc[band.group.eq('early HYPER')].set_index('outcome')
counts = read_table('coauthor_supporting_analyses_vm_section_i.txt', 'group|0|>0-0.25')
counts = counts.loc[counts.group.eq('early HYPER')].iloc[0]
events = read_table('coauthor_supporting_analyses_vm_section_g.txt', 'group|day|event')
events = events.loc[events.group.eq('early HYPER')]

fig, axes = plt.subplots(1, 3, figsize=(12.5, 4.1), gridspec_kw=dict(width_ratios=[1, 1.15, 1.2]))
x = np.arange(len(BAND_LABELS))


def band_series(ax, outcome, colour, label, offset=0.):
    rows = [ci(band.loc[outcome, b]) for b in BANDS]
    est, lo, hi = (np.array([0.] + [r[i] for r in rows]) for i in range(3))
    ax.errorbar(x + offset, est, yerr=[est - lo, hi - est], fmt='o-', color=colour, ms=5, lw=1.4,
                elinewidth=1.4, capsize=0, label=label)


ax = axes[0]
band_series(ax, 'mean glucose (mg/dL)', BLUE, 'Mean glucose')
ax.axhline(0, color=MUTED, lw=0.9)
ax.set_xticks(x)
ax.set_xticklabels(BAND_LABELS, fontsize=8)
ax.set_xlabel('Insulin adherence on day K')
ax.set_ylabel('Difference on day K+1 (mg/dL)')
ax.set_title('A. Next-day mean glucose')
ax.yaxis.grid(True, color=GRID, lw=0.6)
ax.set_axisbelow(True)
ax.set_xticklabels([f'{l}\n{int(counts[b]):,}' for l, b in zip(BAND_LABELS, ['0', *BANDS])], fontsize=7.5)
ax.set_xlabel('Insulin adherence on day K (day pairs)')

ax = axes[1]
band_series(ax, 'readings 70-180 (%)', TEAL, 'Readings 70–180 mg/dL', -0.12)
band_series(ax, 'readings >=180 (%)', ORANGE, 'Readings ≥180 mg/dL', 0.)
band_series(ax, 'readings <=70 (%)', PURPLE, 'Readings ≤70 mg/dL', 0.12)
ax.axhline(0, color=MUTED, lw=0.9)
ax.set_xticks(x)
ax.set_xticklabels(BAND_LABELS, fontsize=8)
ax.set_xlabel('Insulin adherence on day K')
ax.set_ylabel('Difference on day K+1 (percentage points)')
ax.set_title('B. Next-day share of readings')
ax.yaxis.grid(True, color=GRID, lw=0.6)
ax.set_axisbelow(True)
ax.set_ylim(-8.8, 12.5)
ax.legend(loc='upper left', frameon=False, fontsize=8)

ax = axes[2]
names = [('hyper', 'Hyperglycemia'), ('severe hyper', 'Severe\nhyperglycemia'),
         ('hypo', 'Hypoglycemia'), ('severe hypo', 'Severe\nhypoglycemia')]
labels, y = [], 0
for key, name in names:
    for day, colour, dy in (('K+1', BLUE, 0.15), ('K+2', '#7aa6c8', -0.15)):
        r = events.loc[events.event.eq(key) & events.day.eq(day)].iloc[0]
        est, lo, hi = ci(r.within_admission_full_vs_none)
        ax.errorbar(est, y + dy, xerr=[[est - lo], [hi - est]], fmt='o', color=colour, ms=5,
                    elinewidth=1.4, capsize=0, label=f'Day {day}' if key == 'hyper' else None)
    labels.append(name)
    y -= 1
ax.set_yticks(np.arange(0, y, -1))
ax.set_yticklabels(labels)
ax.axvline(0, color=MUTED, lw=0.9)
ax.xaxis.grid(True, color=GRID, lw=0.6)
ax.set_axisbelow(True)
ax.set_xlabel('Event days per 1,000, full vs no adherence on day K')
ax.set_title('C. Glycemic event days')
ax.tick_params(axis='y', length=0)
ax.spines['left'].set_visible(False)
ax.legend(loc='lower left', frameon=False, fontsize=8)

fig.tight_layout()
OUT.mkdir(exist_ok=True)
for old in OUT.glob('within_admission_glucose.*'):
    old.unlink()
for ext in ('png', 'pdf'):
    path = OUT / f'insulin_within_admission.{ext}'
    fig.savefig(path, dpi=600 if ext == 'png' else None, bbox_inches='tight')
    print('wrote', path)
