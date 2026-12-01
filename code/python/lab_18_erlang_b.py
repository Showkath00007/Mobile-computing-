"""
Experiment 18: Call Blocking Probability using the Erlang B Formula
Course: ITA03 - Mobile Computing LAB
Author: K. Showkath Ali (Reg. No.: 192324224)
"""

import argparse
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def erlang_b(channels: int, traffic_erlang: float) -> float:
    """Compute Erlang B blocking probability iteratively (overflow-safe)."""
    if traffic_erlang <= 0:
        return 0.0
    b = 1.0
    for k in range(1, channels + 1):
        b = (traffic_erlang * b) / (k + traffic_erlang * b)
    return b


def max_traffic_for_gos(channels: int, target_gos: float) -> float:
    """Binary search maximum offered traffic A (Erlangs) satisfying B(N, A) <= target_gos."""
    lo, hi = 0.0, float(channels) * 1.5 + 5.0
    for _ in range(50):
        mid = 0.5 * (lo + hi)
        if erlang_b(channels, mid) <= target_gos:
            lo = mid
        else:
            hi = mid
    return lo


def main() -> None:
    parser = argparse.ArgumentParser(description="Lab 18: Erlang B Call Blocking Probability")
    parser.add_argument("--out", default="outputs/lab_18_erlang_b.png", help="Output plot path")
    args = parser.parse_args()

    out_dir = os.path.dirname(args.out)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    channel_sets = [5, 10, 20, 30, 50]
    colors = ["#dc2626", "#d97706", "#16a34a", "#2563eb", "#7c3aed"]
    offered_a = np.linspace(0.5, 65.0, 250)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.1), dpi=300)
    fig.patch.set_facecolor("white")

    print("Erlang B Grade of Service Summary (GoS = 2% & 1%):")
    efficiencies_2pct = []
    efficiencies_1pct = []
    for n, color in zip(channel_sets, colors):
        probs = [erlang_b(n, float(a)) for a in offered_a]
        ax1.semilogy(offered_a, probs, label=f"N = {n} channels", color=color, linewidth=2.0)

        a_2pct = max_traffic_for_gos(n, 0.02)
        a_1pct = max_traffic_for_gos(n, 0.01)
        eff_2 = 100.0 * a_2pct / n
        eff_1 = 100.0 * a_1pct / n
        efficiencies_2pct.append(eff_2)
        efficiencies_1pct.append(eff_1)
        print(f"  N={n:2d} | Max A (GoS=2%)={a_2pct:5.2f} Erl ({eff_2:5.1f}% eff) | Max A (GoS=1%)={a_1pct:5.2f} Erl ({eff_1:5.1f}% eff)")

    ax1.axhline(0.02, color="#0f172a", linestyle="--", linewidth=1.2, label="GoS = 0.02 (2%)")
    ax1.axhline(0.01, color="#64748b", linestyle=":", linewidth=1.2, label="GoS = 0.01 (1%)")
    ax1.set_ylim(1e-4, 1.0)
    ax1.set_title("Erlang B Call Blocking Probability vs. Offered Traffic", fontsize=10, fontweight="bold", color="#0f172a")
    ax1.set_xlabel("Offered Traffic Intensity A (Erlangs)", fontsize=9)
    ax1.set_ylabel("Blocking Probability B(N, A)", fontsize=9)
    ax1.grid(True, which="both", linestyle="--", alpha=0.45)
    ax1.legend(fontsize=7.5, loc="lower right")

    x = np.arange(len(channel_sets))
    w = 0.36
    ax2.bar(x - w / 2, efficiencies_2pct, width=w, color="#2563eb", label="GoS = 2% (B=0.02)")
    ax2.bar(x + w / 2, efficiencies_1pct, width=w, color="#16a34a", label="GoS = 1% (B=0.01)")
    for idx, (v2, v1) in enumerate(zip(efficiencies_2pct, efficiencies_1pct)):
        ax2.text(idx - w / 2, v2 + 1.2, f"{v2:.1f}%", ha="center", fontsize=7.5, fontweight="bold")
        ax2.text(idx + w / 2, v1 + 1.2, f"{v1:.1f}%", ha="center", fontsize=7.5, fontweight="bold")

    ax2.set_xticks(x)
    ax2.set_xticklabels([f"N={n}" for n in channel_sets], fontsize=8.5)
    ax2.set_ylim(0, 95)
    ax2.set_title("Trunking Efficiency vs. Trunk Group Size", fontsize=10, fontweight="bold", color="#0f172a")
    ax2.set_ylabel("Channel Utilization Efficiency (%)", fontsize=9)
    ax2.grid(True, axis="y", linestyle="--", alpha=0.45)
    ax2.legend(fontsize=8, loc="upper left")

    plt.tight_layout(pad=1.4)
    plt.savefig(args.out, dpi=300, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()
