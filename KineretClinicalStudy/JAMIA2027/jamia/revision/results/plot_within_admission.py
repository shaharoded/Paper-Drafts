"""Draft figure: next-day glucose after full vs no day-K insulin adherence (cell E).

Run from anywhere: python plot_within_admission.py
Writes within_admission_glucose.{png,pdf} into jamia/figures.
"""
from pathlib import Path
import re

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
OUT = HERE.parents[1] / 'figures'
SRC = HERE / 'coauthor_supporting_analyses_vm_section_e.txt'

INK, MUTED, GRID = '#1f2328', '#59636e', '#d8dee4'
ACROSS, WITHIN = '#9aa4ae', '#1f5f8b'
plt.rcParams.update({
    'font.family': 'DejaVu Sans', 'font.size': 9, 'axes.titlesize': 10,
    'axes.labelsize': 9, 'axes.edgecolor': MUTED, 'axes.labelcolor': INK,
    'xtick.color': MUTED, 'ytick.color': MUTED, 'text.color': INK,
    'axes.spines.top': False, 'axes.spines.right': False,
    'axes.titleweight': 'bold', 'axes.titlelocation': 'left',
})


def read_table(path, header_start):
    lines = path.read_text().splitlines()
    i = next(n for n, l in enumerate(lines) if l.startswith(header_start))
    rows = []
    for l in lines[i + 1:]:
        if '|' not in l:
            break
        rows.append(l.split('|'))
    return pd.DataFrame(rows, columns=lines[i].split('|'))


def parse_ci(text):
    est, lo, hi = (float(v) for v in re.findall(r'[+-]?\d+\.?\d*', text))
    return est, lo, hi


e = read_table(SRC, 'group|day|outcome')
e = e.loc[e.group.eq('early HYPER')]

PANELS = [
    ('A. Glucose level (mg/dL)', [('mean glucose (mg/dL)', 'Mean glucose'), ('highest glucose (mg/dL)', 'Highest glucose')],
     'Difference, full vs no adherence on day K (mg/dL)'),
    ('B. High and low readings (percentage points)', [('readings >=180 (%)', 'Readings ≥180 mg/dL'),
                                                       ('any reading <=70 (%)', 'Any reading ≤70 mg/dL')],
     'Difference, full vs no adherence on day K (points)'),
]

fig, axes = plt.subplots(1, 2, figsize=(10, 3.9))
for ax, (title, outcomes, xlabel) in zip(axes, PANELS):
    labels, y = [], 0
    for key, name in outcomes:
        for day in ('K+1', 'K+2'):
            r = e.loc[e.outcome.eq(key) & e.day.eq(day)].iloc[0]
            for col, colour, dy, lab in (('adjusted_full_vs_none', ACROSS, 0.17, 'Comparing different patients'),
                                         ('within_admission_full_vs_none', WITHIN, -0.17, 'Same admission, day by day')):
                est, lo, hi = parse_ci(r[col])
                ax.errorbar(est, y + dy, xerr=[[est - lo], [hi - est]], fmt='o', color=colour, ms=5,
                            elinewidth=1.4, capsize=0, label=lab)
            labels.append(f'{name}, day {day}')
            y -= 1
        y -= 0.4
    pos, yy = [], 0
    for key, name in outcomes:
        for day in ('K+1', 'K+2'):
            pos.append(yy); yy -= 1
        yy -= 0.4
    ax.set_yticks(pos)
    ax.set_yticklabels(labels)
    ax.axvline(0, color=MUTED, lw=0.9)
    ax.xaxis.grid(True, color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    ax.set_xlabel(xlabel)
    ax.set_title(title)
    ax.tick_params(axis='y', length=0)
    ax.spines['left'].set_visible(False)
handles, labs = axes[0].get_legend_handles_labels()
seen = dict(zip(labs, handles))
fig.legend(seen.values(), seen.keys(), loc='lower center', ncol=2, frameon=False, fontsize=9, bbox_to_anchor=(0.5, -0.02))
fig.tight_layout(rect=(0, 0.07, 1, 1))
OUT.mkdir(exist_ok=True)
for ext in ('png', 'pdf'):
    path = OUT / f'within_admission_glucose.{ext}'
    fig.savefig(path, dpi=600 if ext == 'png' else None, bbox_inches='tight')
    print('wrote', path)
