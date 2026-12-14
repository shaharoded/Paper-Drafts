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

fig, axes = plt.subplots(1, 2, figsize=(9.6, 4.1), gridspec_kw=dict(width_ratios=[1, 1.15]))
x = np.arange(len(BAND_LABELS))


def band_series(ax, outcome, colour, label, offset=0.):
    rows = [ci(band.loc[outcome, b]) for b in BANDS]
    est, lo, hi = (np.array([0.] + [r[i] for r in rows]) for i in range(3))
    ax.errorbar(x + offset, est, yerr=[est - lo, hi - est], fmt='o-', color=colour, ms=5, lw=1.4,
                elinewidth=1.4, capsize=0, label=label)


ax = axes[0]
rows = [ci(band.loc['mean glucose (mg/dL)', b]) for b in BANDS]
est, lo, hi = (np.array([r[k] for r in rows]) for k in range(3))
xb = np.arange(1, len(BANDS) + 1)
ax.axvspan(0.5, len(BANDS) + 0.85, color='#eef3f8', zorder=0)
ax.text((len(BANDS) + 1) / 2, 1.2, 'Any insulin adherence on day K', ha='center', fontsize=8, color=MUTED)
ax.plot(0, 0, 'o', ms=7, mfc='white', mec=BLUE, mew=1.6, zorder=3)
ax.errorbar(xb, est, yerr=[est - lo, hi - est], fmt='o', color=BLUE, ms=7, elinewidth=1.4, capsize=0, zorder=3)
for xi, e, h in zip(xb, est, lo):
    ax.text(xi + 0.12, e, f'{e:.1f}'.replace('-', '−'), ha='left', va='center', fontsize=8, color=INK)
ax.annotate('', xy=(0.75, -10.3), xytext=(0.12, -0.5),
            arrowprops=dict(arrowstyle='->', color=MUTED, lw=1.1, connectionstyle='arc3,rad=0.15'))
ax.axhline(0, color=MUTED, lw=0.9)
ax.set_xticks(x)
ax.set_xticklabels([f'{l}\n{int(counts[b]):,}' for l, b in zip(BAND_LABELS, ['0', *BANDS])], fontsize=7.5)
ax.set_xlim(-0.6, len(BANDS) + 0.85)
ax.set_ylim(-17, 2.4)
ax.set_xlabel('Insulin adherence on day K (day pairs)')
ax.set_ylabel('Change on day K+1 vs no-adherence days (mg/dL)')
ax.set_title('A. Next-day mean glucose, same admission')
ax.yaxis.grid(True, color=GRID, lw=0.6)
ax.set_axisbelow(True)

ax = axes[1]
names = [('hyper', 'Hyperglycemia', BLUE), ('severe hyper', 'Severe hyperglycemia', BLUE),
         ('hypo', 'Hypoglycemia', ORANGE), ('severe hypo', 'Severe hypoglycemia', ORANGE)]
y, heads = 0., []
for day in ('K+1', 'K+2'):
    heads.append((y, f'Day {day}'))
    y -= 0.75
    for key, name, colour in names:
        r = events.loc[events.event.eq(key) & events.day.eq(day)].iloc[0]
        est, lo, hi = ci(r.within_admission_full_vs_none)
        sig = lo > 0 or hi < 0
        ax.errorbar(est, y, xerr=[[est - lo], [hi - est]], fmt='o', color=colour, ms=6, elinewidth=1.4,
                    capsize=0, mfc=colour if sig else 'white', mec=colour, mew=1.4, zorder=3)
        ax.text(est, y + 0.3, f'{name}  {est:+.1f}'.replace('-', '−'), ha='center', va='bottom', fontsize=7.5,
                color=INK, zorder=4, bbox=dict(boxstyle='square,pad=0.1', fc='white', ec='none'))
        y -= 0.85
    y -= 0.35
for yh, text in heads:
    ax.text(-0.02, yh, text, transform=ax.get_yaxis_transform(), ha='left', va='center', fontsize=9,
            fontweight='bold', color=INK)
ax.set_ylim(y + 0.5, 0.5)
ax.set_yticks([])
ax.spines['left'].set_visible(False)
ax.axvline(0, color=MUTED, lw=0.9, zorder=1)
ax.set_xlim(-100, 35)
ax.xaxis.grid(True, color=GRID, lw=0.6)
ax.set_axisbelow(True)
ax.set_xlabel('Change in days with the event per 1,000 days,\nfull vs no insulin adherence on day K')
ax.text(-98, y + 0.62, '← fewer event days', ha='left', va='bottom', fontsize=7.5, color=MUTED)
ax.text(33, y + 0.62, 'more →', ha='right', va='bottom', fontsize=7.5, color=MUTED)
ax.set_title('B. Glycemic events on the following days')

fig.tight_layout()
OUT.mkdir(exist_ok=True)
for old in OUT.glob('within_admission_glucose.*'):
    old.unlink()
for ext in ('png', 'pdf'):
    path = OUT / f'insulin_within_admission.{ext}'
    fig.savefig(path, dpi=600 if ext == 'png' else None, bbox_inches='tight')
    print('wrote', path)
