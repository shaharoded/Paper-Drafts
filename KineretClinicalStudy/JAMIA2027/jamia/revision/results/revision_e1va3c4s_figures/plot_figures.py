"""Redraw Figures 1 and 2 from the archived aggregate tables in this folder.

Run from anywhere: python plot_figures.py
Writes adherence_trend.{png,pdf} and adherence_mortality.{png,pdf} into jamia/figures.
"""
from pathlib import Path
import re

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib.transforms import blended_transform_factory
import numpy as np
import pandas as pd
from scipy.stats import norm

HERE = Path(__file__).resolve().parent
OUT = HERE.parents[2] / 'figures'
MIN_BIN = 30
OR_TEXT = 'Adjusted OR per 0.1-point increase 0.827 (95% CI 0.805–0.849)'

INK, MUTED, GRID = '#1f2328', '#59636e', '#d8dee4'
BEFORE, AFTER, LINE = '#9aa4ae', '#1f5f8b', '#1f5f8b'

plt.rcParams.update({
    'font.family': 'DejaVu Sans', 'font.size': 9, 'axes.titlesize': 10,
    'axes.labelsize': 9, 'axes.edgecolor': MUTED, 'axes.labelcolor': INK,
    'xtick.color': MUTED, 'ytick.color': MUTED, 'text.color': INK,
    'axes.spines.top': False, 'axes.spines.right': False,
    'axes.titleweight': 'bold', 'axes.titlelocation': 'left',
})


def welch_p(a, b):
    se = np.hypot(a.sd / np.sqrt(a.n), b.sd / np.sqrt(b.n))
    return 2 * norm.sf(abs(a['mean'] - b['mean']) / se)


def p_label(p):
    return 'P<.001' if p < .001 else f'P={p:.3f}'.replace('0.', '.')


def p_bracket(ax, p, y=0.77):
    ax.plot([0, 0, 1, 1], [y - 0.015, y, y, y - 0.015], color=INK, lw=0.9)
    ax.text(0.5, y + 0.008, p_label(p), ha='center', va='bottom', fontsize=9)


def mean_bars(ax, rows, labels, colors, ylabel):
    x = np.arange(len(rows))
    err = [rows['mean'] - rows.ci_low, rows.ci_high - rows['mean']]
    ax.bar(x, rows['mean'], width=0.6, color=colors, edgecolor='white', linewidth=1)
    ax.errorbar(x, rows['mean'], yerr=err, fmt='none', ecolor=INK, elinewidth=1, capsize=4)
    for i, r in enumerate(rows.itertuples()):
        ax.text(i, r.ci_high + 0.015, f'{r.mean:.3f}', ha='center', va='bottom', fontsize=9, fontweight='bold')
    ax.set_xticks(x, [f'{lab}\nn = {n:,}' for lab, n in zip(labels, rows.n)])
    ax.set_ylim(0, 0.86)
    ax.set_ylabel(ylabel)
    ax.yaxis.grid(True, color=GRID, lw=0.6)
    ax.set_axisbelow(True)


def figure1():
    periods = pd.read_csv(HERE / 'figure1_periods.csv').set_index('period')
    monthly = pd.read_csv(HERE / 'figure1_monthly_pooled.csv')
    monthly['month'] = pd.to_datetime(monthly.month)
    rows = periods.loc[['before', 'after']].reset_index()
    p = welch_p(periods.loc['before'], periods.loc['after'])

    fig, (left, right) = plt.subplots(1, 2, figsize=(10, 3.8), gridspec_kw=dict(width_ratios=[1, 2.3]))
    mean_bars(left, rows, ['Before\nAug 2022–Jul 2023', 'After\nAug 2024–Dec 2025'],
              [BEFORE, AFTER], 'Mean overall adherence')
    left.set_title('A. Comparison periods')
    p_bracket(left, p)

    m = monthly.month
    right.fill_between(m, monthly.ci_low, monthly.ci_high, color=LINE, alpha=0.15, lw=0, label='95% CI')
    right.plot(m, monthly['mean'], color=LINE, lw=1.6, marker='o', ms=3.5, label='Monthly mean')
    t = np.arange(len(monthly))
    slope, intercept = np.polyfit(t, monthly['mean'], 1)
    right.plot(m, intercept + slope * t, color=INK, lw=1.2, ls='--', label='Overall trend')
    # gray spans from the last before month (Jul 2023) to the first after month (Aug 2024)
    lo, hi = pd.Timestamp('2023-07-01'), pd.Timestamp('2024-08-01')
    for cut in (lo, hi):
        right.axvline(cut, color=MUTED, lw=1, ls=':')
    right.axvspan(lo, hi, color=GRID, alpha=0.35, lw=0)
    right.text(pd.Timestamp('2024-02-01'), 0.728, 'Omitted from\nperiod comparison',
               ha='center', va='top', fontsize=8, color=MUTED)
    right.axvline(pd.Timestamp('2023-09-01'), color='#a33a3a', lw=1, ls='-')
    right.text(pd.Timestamp('2023-09-10'), 0.648, 'Publication', color='#a33a3a', fontsize=8, va='bottom')
    right.set_xlim(pd.Timestamp('2022-06-15'), pd.Timestamp('2026-01-15'))
    right.set_ylim(0.645, 0.73)
    right.xaxis.set_major_locator(mdates.MonthLocator(bymonth=(1, 4, 7, 10)))
    right.xaxis.set_major_formatter(mdates.DateFormatter('%b\n%Y'))
    right.xaxis.set_minor_locator(mdates.MonthLocator())
    right.tick_params(axis='x', which='minor', length=2)
    right.set_ylabel('Mean overall adherence')
    right.set_title('B. Monthly mean overall adherence')
    right.yaxis.grid(True, color=GRID, lw=0.6)
    right.set_axisbelow(True)
    right.legend(loc='lower right', frameon=False, fontsize=8, ncol=1)
    fig.tight_layout()
    return fig


def figure2():
    linkage = pd.read_csv(HERE / 'figure2_by_linkage.csv')
    linkage['death_linked'] = linkage.death_linked.astype(str).eq('True')
    linkage = linkage.sort_values('death_linked').reset_index(drop=True)
    bins = pd.read_csv(HERE / 'figure2_bins.csv')
    bins = bins.loc[bins.outcome_definition.eq('death_linked') & bins.n.ge(MIN_BIN)].reset_index(drop=True)
    p = welch_p(linkage.iloc[0], linkage.iloc[1])

    fig = plt.figure(figsize=(12, 7.6))
    grid = fig.add_gridspec(2, 2, width_ratios=[1, 2.3], height_ratios=[3.8, 3.0])
    left, right, bottom = fig.add_subplot(grid[0, 0]), fig.add_subplot(grid[0, 1]), fig.add_subplot(grid[1, :])
    mean_bars(left, linkage, ['No linked death', 'Linked death\nwithin 30 days'],
              [BEFORE, AFTER], 'Mean overall adherence')
    left.set_title('A. By mortality linkage')
    p_bracket(left, p)

    edges = bins.score_bin.str.extract(r'\(([\d.]+), ([\d.]+)\]').astype(float)
    labels = [f'{a:.2f}–{b:.2f}' for a, b in zip(edges[0], edges[1])]
    x = np.arange(len(bins))
    err = [bins.rate_pct - bins.ci_low_pct, bins.ci_high_pct - bins.rate_pct]
    right.bar(x, bins.rate_pct, width=0.72, color=AFTER, edgecolor='white', linewidth=1)
    right.errorbar(x, bins.rate_pct, yerr=err, fmt='none', ecolor=INK, elinewidth=1, capsize=3)
    for i, r in bins.iterrows():
        right.text(i, r.ci_high_pct + 0.6, f'{r.rate_pct:.1f}%', ha='center', va='bottom', fontsize=8, fontweight='bold')
    right.set_xticks(x, [f'{lab}\nn = {n:,}' for lab, n in zip(labels, bins.n)], fontsize=7.5)
    right.set_xlabel('Overall adherence (equal-width bins)')
    right.set_ylabel('Death-linked admissions (%)')
    right.set_ylim(0, 33)
    right.set_title('B. 30-day mortality by adherence')
    right.text(0.99, 0.97, OR_TEXT, transform=right.transAxes, ha='right', va='top', fontsize=8.5)
    right.yaxis.grid(True, color=GRID, lw=0.6)
    right.set_axisbelow(True)
    falsification(bottom)
    fig.tight_layout()
    return fig


def falsification(ax):
    # 48 h landmark, early hyperglycemia, entropy-balanced ORs (cell H of the coauthor notebook).
    lines = (HERE.parent / 'coauthor_supporting_analyses_vm_section_h.txt').read_text().splitlines()
    i = next(n for n, l in enumerate(lines) if l.startswith('group|exposure|'))
    rows = []
    for l in lines[i + 1:]:
        if '|' not in l:
            break
        rows.append(l.split('|'))
    h = pd.DataFrame(rows, columns=lines[i].split('|'))
    h = h.loc[h.group.eq('early HYPER')]
    shown = [('Diabetes adherence score (paper)', 'Diabetes guideline adherence', AFTER),
             ('Diabetes score, also adjusted for the control processes', 'Diabetes guideline adherence,\nadjusted for control processes', AFTER),
             ('Control process score (mean of the processes)', 'Unrelated processes, combined', BEFORE),
             ('Potassium in first 24h', 'Potassium in first 24 h', BEFORE),
             ('Hemoglobin in first 24h', 'Hemoglobin in first 24 h', BEFORE),
             ('Albumin in first 24h', 'Albumin in first 24 h', BEFORE)]
    for y, (key, label, colour) in enumerate(shown):
        est, lo, hi = (float(v) for v in re.findall(r'\d+\.\d+', h.loc[h.exposure.eq(key), 'EB OR (95% CI)'].iloc[0]))
        ax.errorbar(est, -y, xerr=[[est - lo], [hi - est]], fmt='o', color=colour, ms=6, elinewidth=1.6, capsize=0)
        ax.text(1.01, -y, f'{est:.2f} ({lo:.2f}–{hi:.2f})', va='center', ha='left', fontsize=8,
                transform=blended_transform_factory(ax.transAxes, ax.transData))
    ax.set_xscale('log')
    ax.set_xlim(0.5, 6)
    ax.set_ylim(-len(shown) + 0.4, 0.5)
    ax.set_xticks([0.5, 0.75, 1, 1.5, 2, 3, 5])
    ax.set_xticklabels(['0.5', '0.75', '1', '1.5', '2', '3', '5'])
    ax.axvline(1, color=MUTED, lw=0.9)
    ax.set_yticks(-np.arange(len(shown)))
    ax.set_yticklabels([label for _, label, _ in shown], fontsize=8.5)
    ax.tick_params(axis='y', length=0)
    ax.spines['left'].set_visible(False)
    ax.xaxis.grid(True, color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    ax.set_xlabel('Odds ratio for linked 30-day death, high vs low adherence (log scale)')
    ax.set_title('C. Early hyperglycemia, 48-hour landmark: diabetes guideline vs unrelated care processes')
    ax.text(0.52, -len(shown) + 0.5, '← lower mortality', fontsize=8, color=MUTED, va='bottom')


if __name__ == '__main__':
    for name, build in (('adherence_trend', figure1), ('adherence_mortality', figure2)):
        fig = build()
        fig.savefig(OUT / f'{name}.png', dpi=600, bbox_inches='tight')
        fig.savefig(OUT / f'{name}.pdf', bbox_inches='tight')
        plt.close(fig)
        print('wrote', OUT / f'{name}.png')
