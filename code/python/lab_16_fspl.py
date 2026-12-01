"""
Experiment 16: Free-Space Path Loss (FSPL) and Received Power
Course: ITA03 - Mobile Computing LAB
Author: K. Showkath Ali (Reg. No.: 192324224)
"""

import argparse
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SPEED_OF_LIGHT = 3e8  # m/s


def compute_fspl_db(distance_m: np.ndarray, freq_hz: float) -> np.ndarray:
    """Calculate Free-Space Path Loss in dB using Friis equation."""
    return 20.0 * np.log10(distance_m) + 20.0 * np.log10(freq_hz) + 20.0 * np.log10(4.0 * np.pi / SPEED_OF_LIGHT)


def compute_received_power_dbm(pt_dbm: float, gt_dbi: float, gr_dbi: float, fspl_db: np.ndarray) -> np.ndarray:
    """Compute received signal power in dBm."""
    return pt_dbm + gt_dbi + gr_dbi - fspl_db


def main() -> None:
    parser = argparse.ArgumentParser(description="Lab 16: Free-Space Path Loss and Received Power")
    parser.add_argument("--out", default="outputs/lab_16_fspl.png", help="Output plot path")
    args = parser.parse_args()

    out_dir = os.path.dirname(args.out)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    # Simulation parameters
    pt_dbm = 43.0   # 20 W macro/micro BS transmit power (43 dBm)
    gt_dbi = 15.0   # Transmit antenna gain (dBi)
    gr_dbi = 0.0    # Mobile station antenna gain (dBi)
    rx_sens_dbm = -100.0

    distances = np.logspace(1, 3.7, 300)  # 10 m to 5012 m
    bands = [
        ("900 MHz (GSM)", 900e6, "#2563eb"),
        ("1.8 GHz (LTE B3)", 1.8e9, "#16a34a"),
        ("2.4 GHz (Wi-Fi)", 2.4e9, "#d97706"),
        ("3.5 GHz (5G NR n78)", 3.5e9, "#9333ea"),
        ("28 GHz (5G mmWave)", 28e9, "#dc2626"),
    ]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.2), dpi=300)
    fig.patch.set_facecolor("white")

    print("Distance=1000m Summary:")
    for label, freq, color in bands:
        fspl = compute_fspl_db(distances, freq)
        pr = compute_received_power_dbm(pt_dbm, gt_dbi, gr_dbi, fspl)
        ax1.semilogx(distances, fspl, label=label, color=color, linewidth=2.0)
        ax2.semilogx(distances, pr, label=label, color=color, linewidth=2.0)

        fspl_1k = float(compute_fspl_db(np.array([1000.0]), freq)[0])
        pr_1k = float(compute_received_power_dbm(pt_dbm, gt_dbi, gr_dbi, np.array([fspl_1k]))[0])
        fspl_100 = float(compute_fspl_db(np.array([100.0]), freq)[0])
        pr_100 = float(compute_received_power_dbm(pt_dbm, gt_dbi, gr_dbi, np.array([fspl_100]))[0])
        print(f"  {label:22s} | d=100m: FSPL={fspl_100:6.2f} dB, Pr={pr_100:7.2f} dBm | d=1000m: FSPL={fspl_1k:6.2f} dB, Pr={pr_1k:7.2f} dBm")

    ax1.set_title("Free-Space Path Loss vs. Distance", fontsize=10.5, fontweight="bold", color="#0f172a")
    ax1.set_xlabel("Distance d (meters, log scale)", fontsize=9)
    ax1.set_ylabel("FSPL (dB)", fontsize=9)
    ax1.grid(True, which="both", linestyle="--", alpha=0.45)
    ax1.legend(fontsize=7.5, loc="lower right", frameon=True)

    ax2.axhline(rx_sens_dbm, color="#334155", linestyle=":", linewidth=1.4, label="Rx Sensitivity (-100 dBm)")
    ax2.set_title("Received Signal Power vs. Distance (Pt=43 dBm, Gt=15 dBi)", fontsize=10.5, fontweight="bold", color="#0f172a")
    ax2.set_xlabel("Distance d (meters, log scale)", fontsize=9)
    ax2.set_ylabel("Received Power Pr (dBm)", fontsize=9)
    ax2.grid(True, which="both", linestyle="--", alpha=0.45)
    ax2.legend(fontsize=7.5, loc="upper right", frameon=True)

    plt.tight_layout(pad=1.4)
    plt.savefig(args.out, dpi=300, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()
