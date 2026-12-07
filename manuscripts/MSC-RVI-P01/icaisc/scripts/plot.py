#!/usr/bin/env python3
"""Regenerate the current scientific figure from immutable paired records."""
import argparse
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, ScalarFormatter

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT.parents[2] / "research/evidence/p01"
REVISION = EVIDENCE / "icaisc/revision-v1.5.0"
METHODS = ("feasible_greedy", "gain_per_cost", "receding_horizon_2", "receding_horizon_3")
NAMES = ("Feas. greedy", "GPC", "H2", "H3")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "figures")
    out = parser.parse_args().out
    out.mkdir(parents=True, exist_ok=True)
    records = json.loads((EVIDENCE / "rvi-r03-r06/rvi_r06_results.json").read_text())["rows"]
    summary = json.loads((REVISION / "e2/summary.json").read_text())["methods"]
    plt.rcParams.update({"font.size": 8, "font.family": "sans-serif",
                         "pdf.use14corefonts": True, "axes.spines.top": False,
                         "axes.spines.right": False, "savefig.bbox": "tight"})
    fig, (ax, bx) = plt.subplots(2, 1, figsize=(5.0, 5.2),
                                gridspec_kw={"height_ratios": [1.35, 1]})
    data, labels = [], []
    for method, name in zip(METHODS, NAMES):
        group = [r for r in records if r["feasible"] and r["method"] == method]
        if len(group) != 84:
            raise ValueError("Incomplete paired effort records")
        for success, label in ((True, "done"), (False, "fail")):
            values = [r["expanded_transitions"] for r in group if r["success"] == success]
            if not values or min(values) <= 0:
                raise ValueError("Invalid log-scale effort values")
            data.append(values)
            labels.append(f"{name}, {label} (n={len(values)})")
    boxes = ax.boxplot(data, vert=False, patch_artist=True, widths=.62,
                       medianprops={"color": "black", "linewidth": 1.1},
                       flierprops={"marker": "o", "markersize": 2.5,
                                   "markerfacecolor": "none", "markeredgecolor": ".3"})
    for i, patch in enumerate(boxes["boxes"]):
        patch.set_facecolor(".82" if i % 2 == 0 else "white")
        patch.set_hatch("" if i % 2 == 0 else "//")
    ax.set_yticks(range(1, len(labels)+1), labels)
    ax.invert_yaxis()
    ax.set_xscale("log")
    ax.xaxis.set_major_locator(FixedLocator([10, 20, 50, 100, 200, 500, 1000]))
    ax.xaxis.set_major_formatter(ScalarFormatter())
    ax.set_xlabel("Candidate transition checks (log scale)")
    ax.set_title("(a) Effort by completion outcome", loc="left")
    ax.grid(axis="x", alpha=.2)
    for i, (method, name) in enumerate(zip(METHODS, NAMES)):
        counts = summary[method]["flf_steps"]
        bx.bar([k + (i-1.5)*.19 for k in range(1,5)],
               [counts.get(str(k), 0) for k in range(1,5)], width=.18,
               label=name, color=(".2", ".45", ".72", "white")[i],
               edgecolor=".15", linewidth=.5, hatch=("", "//", "..", "xx")[i])
    bx.set_xticks(range(1,5))
    bx.set(xlabel="First loss of feasibility (step)", ylabel="Failed cases",
           ylim=(0, 32))
    bx.set_title("(b) Localization of first loss", loc="left")
    bx.legend(ncol=2, fontsize=7, frameon=False, loc="upper right")
    bx.grid(axis="y", alpha=.2)
    fig.tight_layout()
    fig.savefig(out / "planning-effort.pdf", metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)


if __name__ == "__main__":
    main()
