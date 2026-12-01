"""
Experiment 17: Frequency (Co-channel) Reuse: Cluster Size, Capacity and S/I
Course: ITA03 - Mobile Computing LAB
Author: K. Showkath Ali (Reg. No.: 192324224)
"""

import argparse
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import RegularPolygon


def generate_valid_cluster_sizes(max_ij: int = 4) -> list[int]:
    """Return sorted unique hexagonal cluster sizes N = i^2 + i*j + j^2."""
    sizes = set()
    for i in range(0, max_ij + 1):
        for j in range(0, max_ij + 1):
            n = i * i + i * j + j * j
            if 1 <= n <= 19:
                sizes.add(n)
    return sorted(sizes)


def cochannel_si_db(cluster_size: int, path_loss_exp: float, interferers: int = 6) -> float:
    """Compute first-tier co-channel S/I ratio in dB."""
    q = np.sqrt(3.0 * cluster_size)
    si_linear = (q ** path_loss_exp) / interferers
    return float(10.0 * np.log10(si_linear))


def draw_hex_clusters(ax) -> None:
    """Draw N=7 hexagonal cellular reuse pattern highlighting co-channel group A."""
    radius = 1.0
    dx = np.sqrt(3.0) * radius
    dy = 1.5 * radius
    palette = ["#dbeafe", "#dcfce7", "#fef3c7", "#fce7f3", "#ede9fe", "#ffedd5", "#cffafe"]
    labels = ["A", "B", "C", "D", "E", "F", "G"]

    # Axial coordinates (q, r) mapped into 7-cell reuse colors via (3*q + r) % 7
    for q in range(-3, 4):
        for r in range(-3, 4):
            cx = dx * (q + r / 2.0)
            cy = dy * r
            if abs(cx) > 4.6 or abs(cy) > 3.9:
                continue
            idx = (2 * q + r) % 7
            is_a = (idx == 0)
            poly = RegularPolygon(
                (cx, cy), numVertices=6, radius=radius * 0.98, orientation=0,
                facecolor="#93c5fd" if is_a else palette[idx],
                edgecolor="#1d4ed8" if is_a else "#64748b",
                linewidth=1.8 if is_a else 0.9,
            )
            ax.add_patch(poly)
            ax.text(cx, cy, labels[idx], ha="center", va="center",
                    fontsize=8.5, fontweight="bold" if is_a else "normal",
                    color="#1e3a8a" if is_a else "#334155")

    ax.annotate("", xy=(dx * 2.5, dy * 1.0), xytext=(0, 0),
                arrowprops=dict(arrowstyle="<->", color="#dc2626", lw=1.8))
    ax.text(dx * 1.25, dy * 0.72, "D = √(3N)·R", color="#dc2626",
            fontsize=8, fontweight="bold", ha="center",
            bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="#dc2626", lw=0.8))
    ax.set_xlim(-4.8, 4.8)
    ax.set_ylim(-4.0, 4.0)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("7-Cell Frequency Reuse (N=7, Co-Channel 'A')", fontsize=9.5, fontweight="bold", color="#0f172a")


def main() -> None:
    parser = argparse.ArgumentParser(description="Lab 17: Frequency Reuse Analysis")
    parser.add_argument("--out", default="outputs/lab_17_reuse.png", help="Output plot path")
    args = parser.parse_args()

    out_dir = os.path.dirname(args.out)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    cluster_sizes = generate_valid_cluster_sizes()
    s_total = 350   # Total duplex voice/traffic channels
    m_clusters = 16 # Clusters in service area

    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(12.2, 3.8), dpi=300)
    fig.patch.set_facecolor("white")

    draw_hex_clusters(ax1)

    for n_exp, color in [(2.5, "#f59e0b"), (3.0, "#16a34a"), (3.5, "#0284c7"), (4.0, "#7c3aed")]:
        si_vals = [cochannel_si_db(n, n_exp) for n in cluster_sizes]
        ax2.plot(cluster_sizes, si_vals, marker="o", markersize=4.5, linewidth=1.8, color=color, label=f"n = {n_exp}")

    ax2.axhline(18.0, color="#dc2626", linestyle="--", linewidth=1.4, label="Target S/I = 18 dB")
    ax2.set_title("Co-Channel S/I vs. Cluster Size N", fontsize=9.5, fontweight="bold", color="#0f172a")
    ax2.set_xlabel("Cluster Size N", fontsize=8.5)
    ax2.set_ylabel("S/I Ratio (dB)", fontsize=8.5)
    ax2.set_xticks(cluster_sizes)
    ax2.tick_params(axis="x", labelsize=7.5)
    ax2.grid(True, linestyle="--", alpha=0.45)
    ax2.legend(fontsize=7.2, loc="lower right")

    capacities = [m_clusters * (s_total / n) for n in cluster_sizes]
    bars = ax3.bar([str(n) for n in cluster_sizes], capacities, color="#2563eb", edgecolor="#1e3a8a", width=0.62)
    bars[cluster_sizes.index(7)].set_color("#16a34a")
    ax3.set_title("System Capacity (S=350, M=16 Clusters)", fontsize=9.5, fontweight="bold", color="#0f172a")
    ax3.set_xlabel("Cluster Size N", fontsize=8.5)
    ax3.set_ylabel("Total Simultaneous Calls C", fontsize=8.5)
    ax3.tick_params(axis="x", labelsize=7.5)
    ax3.grid(True, axis="y", linestyle="--", alpha=0.45)

    print("Cluster Reuse Analysis (S=350 channels, M=16 clusters):")
    for n in cluster_sizes:
        q = np.sqrt(3.0 * n)
        si_n4 = cochannel_si_db(n, 4.0)
        si_n3 = cochannel_si_db(n, 3.0)
        cap = m_clusters * s_total / n
        print(f"  N={n:2d} | Q=D/R={q:5.2f} | S/I(n=3)={si_n3:5.2f} dB | S/I(n=4)={si_n4:5.2f} dB | Cap={cap:7.1f} channels")

    plt.tight_layout(pad=1.2)
    plt.savefig(args.out, dpi=300, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()
