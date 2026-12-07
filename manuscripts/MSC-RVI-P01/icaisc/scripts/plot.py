#!/usr/bin/env python3
"""Regenerate the current external planning-effort figure from archived summary."""
import argparse
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, ScalarFormatter

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT.parents[2] / 'research/evidence/p01/icaisc/history'
METHODS = ('feasible_greedy', 'gain_per_cost', 'receding_horizon_2', 'receding_horizon_3')
NAMES = ('Feasible greedy', 'Gain per cost', 'Horizon 2', 'Horizon 3')

def main():
    report = json.loads((EVIDENCE / 'r06-report.json').read_text())['oracle_feasible_cases']
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=ROOT / 'figures')
    out = parser.parse_args().out
    out.mkdir(parents=True, exist_ok=True)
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
    fig.savefig(out / 'planning-effort.pdf', metadata={'CreationDate': None, 'ModDate': None})
    plt.close(fig)


if __name__ == '__main__':
    main()
