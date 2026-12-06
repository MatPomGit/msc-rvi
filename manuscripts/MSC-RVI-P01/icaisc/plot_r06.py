"""Generate manuscript figures from the verified R06 summary JSON."""
import argparse
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, NullFormatter

METHODS = (
    ("feasible_greedy", "Feasible greedy", "s", (13, 1)),
    ("gain_per_cost", "Gain per cost", "o", (13, 1)),
    ("receding_horizon_2", "Horizon 2", "^", (-5, 11)),
    ("receding_horizon_3", "Horizon 3", "D", (-10, 10)),
)
NAVY = "#245673"
INK = "#263844"

def plot(data, output):
    output.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"font.size": 9, "pdf.fonttype": 42, "axes.spines.top": False,
                         "axes.spines.right": False, "text.color": INK,
                         "axes.labelcolor": INK, "axes.edgecolor": "#63737b",
                         "axes.axisbelow": True})
    fig, ax = plt.subplots(figsize=(4.8, 2.45), layout="constrained")
    ax.set_xscale("log")
    ax.set(xlim=(16, 750), ylim=(0, 100),
           xlabel="Mean checked transitions per case (log scale)",
           ylabel="Full completion (%)")
    ax.xaxis.set_major_locator(FixedLocator([20, 50, 100, 200, 500]))
    ax.set_xticks([20, 50, 100, 200, 500], [20, 50, 100, 200, 500])
    ax.xaxis.set_minor_formatter(NullFormatter())
    ax.grid(axis="y", color="#dde4e8")
    for key, label, marker, offset in METHODS:
        row = data["oracle_feasible_cases"][key]
        x, y = row["transition_mean"], 100 * row["success_rate"]
        highlight = key == "gain_per_cost"
        ax.scatter(x, y, marker=marker, s=44, facecolors=NAVY if highlight else "white",
                   edgecolors=NAVY, zorder=3)
        ax.annotate(label, (x, y), xytext=offset, textcoords="offset points",
                    ha="right" if key.endswith("_3") else "left",
                    va="center", color=NAVY if highlight else INK)
    fig.savefig(output / "planning-cost.pdf", metadata={"Title": "Planning effort and completion"})
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(4.8, 2.5), layout="constrained")
    ax.set(ylim=(0, 114), ylabel="Full completion (%)")
    ax.set_yticks(range(0, 101, 20))
    ax.set_xticks([0, 1], ["No first-move trap\n(n = 21)", "First-move trap present\n(n = 63)"])
    ax.set_xlim(-0.49, 1.49)
    ax.grid(axis="y", color="#dde4e8")
    for dx, method, label, color, hatch in (
        (-0.17, "gain_per_cost", "Gain per cost", NAVY, None),
        (0.17, "receding_horizon_3", "Horizon 3", "#f0f3f5", "//"),
    ):
        for index, group in enumerate(("without_trap", "with_trap")):
            row = data["by_first_move_trap_on_feasible"][group][method]
            value = row["success_rate"] * 100
            x = index + dx
            ax.bar(x, value, width=.29, color=color, hatch=hatch, edgecolor=NAVY,
                   linewidth=.85, label=label if index == 0 else None)
            ax.text(x, value + 2.3, f"{row['completed']}/{row['n']}",
                    ha="center", va="bottom", fontweight="medium", fontsize=8)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.14),
              frameon=False, ncol=2, fontsize=8)
    fig.savefig(output / "first-move-trap.pdf", metadata={"Title": "Completion by first-move trap"})
    plt.close(fig)

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("summary", type=Path)
    p.add_argument("--out", type=Path, default=Path("figures"))
    args = p.parse_args()
    plot(json.loads(args.summary.read_text(encoding="utf-8")), args.out)
