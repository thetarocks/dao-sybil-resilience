"""Compute strict runner-up thresholds from Arbitrum square-root tallies."""
import argparse
import csv
from fractions import Fraction
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

SOURCE = Path(__file__).with_name("square_root.csv")
FIGURE = "empirical_reversal_thresholds_k_boundary_phase_space.png"
NAMES = {
    "0xa0e14": "Grants Milestone 1",
    "0xf08fe": "ACryptoS LTIPP",
    "0x42f68": "Arbitrum Coalition",
    "0xd295a": "Security Enhancement",
}


def threshold(gap, weight):
    """Use exact arithmetic on the supplied decimals. Equality is a tie."""
    g, w = Fraction(str(gap)), Fraction(str(weight))
    if g < 0 or w <= 0:
        raise ValueError("Require a nonnegative gap and positive weight")
    boundary = (1 + g / w) ** 2
    return boundary.numerator // boundary.denominator + 1


def load_results(source=SOURCE):
    with Path(source).open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    for row in rows:
        if float(row["alpha"]) != 0.5:
            raise ValueError("Expected square-root tallies")
        k = threshold(row["gap_G"], row["attacker_W"])
        if k != int(row["runner_up_k"]):
            raise ValueError(f"Threshold mismatch for {row['title']}")
        row["k"] = k
    return sorted(rows, key=lambda row: row["k"])


def render_plot(output_filename=FIGURE, source=SOURCE):
    rows = load_results(source)
    fig, ax = plt.subplots(figsize=(10, 6.5), layout="constrained")
    x = np.linspace(0, 7000, 200)
    levels = [2, 5, 10, 25, 50, 100, 500, 1000]
    for k, color in zip(levels, plt.cm.viridis(np.linspace(.12, .85, len(levels)))):
        ax.plot(x, x * (np.sqrt(k) - 1), label=f"k = {k}", color=color,
                linestyle="--", linewidth=1.2)

    for row in rows:
        if row["outcome_changed"] != "True":
            continue
        name = NAMES.get(row["proposal_id"][:7], row["title"])
        w, g = float(row["attacker_W"]), float(row["gap_G"])
        provisional = row["validated"] != "True"
        label = name + (" (provisional)" if provisional else "")
        print(f"{label} | runner-up: {row['runner_up']} | k* = {row['k']}")
        ax.scatter(w, g, color="#ad4517" if provisional else "#143455",
                   marker="D" if provisional else "o", s=65, zorder=5)
        offset = (-18, 30) if name == "ACryptoS LTIPP" else (12, 12)
        ax.annotate(f"{label}\nr = {g/w:.4f}   k* = {row['k']}", (w, g),
                    xytext=offset, textcoords="offset points",
                    ha="right" if offset[0] < 0 else "left",
                    bbox=dict(facecolor="white", edgecolor="none", alpha=.9),
                    arrowprops=dict(arrowstyle="-", color=".45"), fontsize=10)
    ax.set(xlim=(0, 7000), ylim=(0, 133000),
           xlabel="Largest runner-up wallet weight (W)",
           ylabel="Square-root winner’s lead over runner-up (G)")
    ax.set_title("Strict reversal thresholds for four Arbitrum outcome changes", pad=14)
    ax.legend(title="Equal splits", loc="upper left")
    ax.grid(alpha=.15)
    fig.savefig(output_filename, dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=SOURCE)
    parser.add_argument("--output", type=Path, default=FIGURE)
    args = parser.parse_args()
    render_plot(args.output, args.input)
