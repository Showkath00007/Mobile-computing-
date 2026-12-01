"""
Experiment 21: Effect of OFDMA Downlink Scheduler on User Throughput and Fairness
Course: ITA03 - Mobile Computing LAB
Author: K. Showkath Ali (Reg. No.: 192324224)
"""

import argparse
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def jains_fairness_index(values: np.ndarray) -> float:
    """Compute Jain's Fairness Index in [1/K, 1]."""
    s = np.sum(values)
    sq = np.sum(values ** 2)
    return float((s ** 2) / (len(values) * sq)) if sq > 0 else 0.0


def simulate_ofdma(n_users: int = 10, n_rbs: int = 50, n_ttis: int = 300, seed: int = 99):
    """Simulate OFDMA downlink scheduling under Max-C/I, Proportional Fair, and Round Robin."""
    rng = np.random.default_rng(seed)
    avg_snr_db = np.linspace(24.0, 1.0, n_users)
    avg_snr_lin = 10.0 ** (avg_snr_db / 10.0)
    bw_per_rb_mhz = 0.18  # 180 kHz LTE/5G NR 15kHz SCS PRB

    fading = rng.exponential(scale=1.0, size=(n_ttis, n_users, n_rbs))
    inst_snr = fading * avg_snr_lin[None, :, None]
    inst_rate_mbps = bw_per_rb_mhz * np.minimum(np.log2(1.0 + inst_snr), 6.0)

    results = {}
    for sched in ["Max-C/I", "Proportional Fair", "Round Robin"]:
        user_bytes = np.zeros(n_users)
        avg_rate = np.ones(n_users) * 1e-3
        alpha = 0.05

        for t in range(n_ttis):
            tti_rates = np.zeros(n_users)
            for rb in range(n_rbs):
                r = inst_rate_mbps[t, :, rb]
                if sched == "Max-C/I":
                    chosen = int(np.argmax(r))
                elif sched == "Round Robin":
                    chosen = (t * n_rbs + rb) % n_users
                else:
                    chosen = int(np.argmax(r / avg_rate))
                tti_rates[chosen] += r[chosen]
            user_bytes += tti_rates
            avg_rate = (1.0 - alpha) * avg_rate + alpha * tti_rates

        mean_user_mbps = user_bytes / n_ttis
        results[sched] = {
            "user_mbps": mean_user_mbps,
            "total_mbps": float(np.sum(mean_user_mbps)),
            "jfi": jains_fairness_index(mean_user_mbps),
            "edge_mbps": float(mean_user_mbps[-1]),
        }
    return avg_snr_db, results


def main() -> None:
    parser = argparse.ArgumentParser(description="Lab 21: OFDMA Downlink Scheduler Comparison")
    parser.add_argument("--out", default="outputs/lab_21_ofdma.png", help="Output plot path")
    args = parser.parse_args()

    out_dir = os.path.dirname(args.out)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    avg_snr_db, res = simulate_ofdma()
    users = np.arange(1, len(avg_snr_db) + 1)

    print("OFDMA Downlink Scheduler Comparison (10 Users, 50 RBs, 300 TTIs):")
    for name, d in res.items():
        print(f"  {name:18s} | Total={d['total_mbps']:5.2f} Mbps | JFI={d['jfi']:.4f} | Edge UE10={d['edge_mbps']:.3f} Mbps")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.8, 4.1), dpi=300)
    fig.patch.set_facecolor("white")

    w = 0.26
    ax1.bar(users - w, res["Max-C/I"]["user_mbps"], width=w, color="#dc2626", label="Max-C/I (Max Rate)")
    ax1.bar(users, res["Proportional Fair"]["user_mbps"], width=w, color="#16a34a", label="Proportional Fair (PF)")
    ax1.bar(users + w, res["Round Robin"]["user_mbps"], width=w, color="#2563eb", label="Round Robin (RR)")

    ax1.set_xticks(users)
    ax1.set_xticklabels([f"U{u}\n({s:.0f}dB)" for u, s in zip(users, avg_snr_db)], fontsize=7.0)
    ax1.set_title("Per-User Average Throughput across Channel Conditions", fontsize=9.5, fontweight="bold", color="#0f172a")
    ax1.set_ylabel("Throughput (Mbps)", fontsize=9)
    ax1.grid(True, axis="y", linestyle="--", alpha=0.45)
    ax1.legend(fontsize=7.5, loc="upper right")

    names = ["Max-C/I", "Proportional Fair", "Round Robin"]
    totals = [res[n]["total_mbps"] for n in names]
    jfis = [res[n]["jfi"] for n in names]
    colors = ["#dc2626", "#16a34a", "#2563eb"]

    x2 = np.arange(len(names))
    ax2_t = ax2.twinx()
    b1 = ax2.bar(x2 - 0.17, totals, width=0.32, color=colors, alpha=0.85, label="Total Cell Throughput (Mbps)")
    b2 = ax2_t.bar(x2 + 0.17, jfis, width=0.32, color="#0f172a", alpha=0.75, label="Jain's Fairness Index (JFI)")

    for i, (tot, jfi) in enumerate(zip(totals, jfis)):
        ax2.text(i - 0.17, tot + 0.8, f"{tot:.1f}", ha="center", fontsize=7.5, fontweight="bold")
        ax2_t.text(i + 0.17, jfi + 0.02, f"{jfi:.2f}", ha="center", fontsize=7.5, fontweight="bold")

    ax2.set_xticks(x2)
    ax2.set_xticklabels(names, fontsize=8.5, fontweight="bold")
    ax2.set_ylim(0, max(totals) * 1.22)
    ax2_t.set_ylim(0, 1.15)
    ax2.set_ylabel("Cell Throughput (Mbps)", fontsize=9)
    ax2_t.set_ylabel("Jain's Fairness Index", fontsize=9)
    ax2.set_title("System Throughput vs. Fairness Index Trade-off", fontsize=9.5, fontweight="bold", color="#0f172a")
    ax2.grid(True, axis="y", linestyle="--", alpha=0.45)
    ax2.legend([b1[0], b2[0]], ["Total Throughput (Mbps)", "Jain's Fairness Index"], fontsize=7.5, loc="upper right")

    plt.tight_layout(pad=1.4)
    plt.savefig(args.out, dpi=300, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()
