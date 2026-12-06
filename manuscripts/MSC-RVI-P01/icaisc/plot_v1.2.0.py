#!/usr/bin/env python3
"""Regenerate the two vector figures from archived summary and first-action diagnosis."""
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, ScalarFormatter

ROOT = Path(__file__).resolve().parent
METHODS = ('feasible_greedy', 'gain_per_cost', 'receding_horizon_2', 'receding_horizon_3')
NAMES = ('Feasible greedy', 'Gain per cost', 'Horizon 2', 'Horizon 3')

def main():
    report = json.loads((ROOT / 'r06-report.json').read_text())['oracle_feasible_cases']
    diagnosis = json.loads((ROOT / 'first-action-diagnosis-v1.2.0.json').read_text())['counts']
    out = ROOT / 'figures'
    out.mkdir(exist_ok=True)
    plt.rcParams.update({'font.size': 9, 'font.family': 'sans-serif',
                         'pdf.use14corefonts': True, 'axes.spines.top': False,
                         'axes.spines.right': False, 'savefig.bbox': 'tight'})
    fig, ax = plt.subplots(figsize=(5.0, 2.8))
    ax.set_xscale('log')
    for i, (method, name) in enumerate(zip(METHODS, NAMES)):
        row = report[method]
        assert row['n'] == 84 and row['transition_count_n'] == 84
        x, y = row['transition_mean'], 100 * row['completed'] / 84
        ax.scatter(x, y, marker=('o', 's', '^', 'D')[i], s=40,
                   c='0.16', zorder=3)
        offsets = ((6, 5), (6, -2), (6, 5), (-6, 5))
        ax.annotate(f"{name} ({row['completed']}/84)", (x, y),
                    xytext=offsets[i], textcoords='offset points',
                    ha='right' if i == 3 else 'left', fontsize=8)
    ax.set(xlim=(16, 750), ylim=(0, 100), xlabel='Mean candidate transition checks per case (log scale)',
           ylabel='Completed feasible cases (%)')
    ax.xaxis.set_major_locator(FixedLocator([20, 50, 100, 200, 500]))
    ax.xaxis.set_major_formatter(ScalarFormatter())
    ax.grid(axis='y', alpha=.3, linewidth=.5)
    fig.tight_layout()
    fig.savefig(out / 'planning-effort-v1.2.0.pdf', metadata={'CreationDate': None, 'ModDate': None})
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(5.0, 2.75))
    fields = ('completed', 'dead_end_first_action', 'failure_after_viable_first_action')
    labels = ('Completed', 'Legal dead-end first action', 'Failure after viable first action')
    fills = ('0.78', '0.24', '1.0')
    left = [0] * len(METHODS)
    for j, field in enumerate(fields):
        vals = [diagnosis[m][field] for m in METHODS]
        ax.barh(NAMES, vals, left=left, height=.56, color=fills[j],
                edgecolor='0.2', linewidth=.6, label=labels[j],
                hatch='//' if j == 2 else None)
        for i, (l, v) in enumerate(zip(left, vals)):
            if v:
                ax.text(l + v / 2, i, str(v), ha='center', va='center',
                        fontsize=8, color='white' if j == 1 else 'black',
                        bbox={'facecolor': fills[j], 'edgecolor': 'none', 'pad': .5})
        left = [l+v for l, v in zip(left, vals)]
    assert left == [84] * len(METHODS)
    ax.set(xlim=(0, 84), xlabel='Oracle-feasible cases (count)')
    ax.set_xticks([0, 21, 42, 63, 84])
    ax.invert_yaxis()
    ax.legend(loc='lower left', bbox_to_anchor=(0, 1.02), frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig(out / 'first-action-diagnosis-v1.2.0.pdf', metadata={'CreationDate': None, 'ModDate': None})
    plt.close(fig)

if __name__ == '__main__':
    main()
