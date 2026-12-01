"""
Experiment 19: Handoff Simulation with Hysteresis
Course: ITA03 - Mobile Computing LAB
Author: K. Showkath Ali (Reg. No.: 192324224)
"""

import argparse
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def simulate_rssi(positions: np.ndarray, bs_pos: float, p0_dbm: float = -35.0, n_exp: float = 3.2,
                  sigma_db: float = 5.5, corr: float = 0.85, rng: np.random.Generator = None) -> np.ndarray:
    """Simulate log-distance path loss with spatially correlated shadow fading."""
    d = np.maximum(np.abs(positions - bs_pos), 25.0)
    mean_rssi = p0_dbm - 10.0 * n_exp * np.log10(d / 25.0)

    # AR(1) correlated Gaussian shadowing
    shadow = np.zeros_like(positions)
    innov_std = sigma_db * np.sqrt(1.0 - corr ** 2)
    shadow[0] = rng.normal(0.0, sigma_db)
    for k in range(1, len(positions)):
        shadow[k] = corr * shadow[k - 1] + rng.normal(0.0, innov_std)
    return mean_rssi + shadow


def run_handoff(rssi1: np.ndarray, rssi2: np.ndarray, hysteresis_db: float, drop_thresh_dbm: float = -92.0):
    """Run hysteresis-based handoff decision along trajectory."""
    serving = np.ones(len(rssi1), dtype=int)
    handoff_indices = []
    cur = 1
    for i in range(1, len(rssi1)):
        if cur == 1 and rssi2[i] > rssi1[i] + hysteresis_db:
            cur = 2
            handoff_indices.append(i)
        elif cur == 2 and rssi1[i] > rssi2[i] + hysteresis_db:
            cur = 1
            handoff_indices.append(i)
        serving[i] = cur
    active_rssi = np.where(serving == 1, rssi1, rssi2)
    outage_pct = 100.0 * float(np.mean(active_rssi < drop_thresh_dbm))
    return serving, handoff_indices, active_rssi, outage_pct


def main() -> None:
    parser = argparse.ArgumentParser(description="Lab 19: Handoff Simulation with Hysteresis")
    parser.add_argument("--out", default="outputs/lab_19_handoff.png", help="Output plot path")
    args = parser.parse_args()

    out_dir = os.path.dirname(args.out)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    rng = np.random.default_rng(104)
    positions = np.linspace(50.0, 1950.0, 260)  # MS moves from BS1(0) -> BS2(2000)
    rssi1 = simulate_rssi(positions, 0.0, sigma_db=3.8, corr=0.88, rng=rng)
    rssi2 = simulate_rssi(positions, 2000.0, sigma_db=3.8, corr=0.88, rng=rng)
    drop_thresh = -90.0

    _, ho_0, act_0, out_0 = run_handoff(rssi1, rssi2, 0.0, drop_thresh)
    _, ho_6, act_6, out_6 = run_handoff(rssi1, rssi2, 6.0, drop_thresh)
    _, ho_14, act_14, out_14 = run_handoff(rssi1, rssi2, 14.0, drop_thresh)

    h_margins = np.arange(0.0, 16.5, 1.0)
    ho_counts = []
    outage_rates = []
    for h in h_margins:
        _, ho, _, out = run_handoff(rssi1, rssi2, float(h), drop_thresh)
        ho_counts.append(len(ho))
        outage_rates.append(out)

    print("Handoff Simulation Results (D=2000m, sigma=3.8dB):")
    print(f"  H =  0 dB (No Hysteresis) : {len(ho_0):2d} handoffs (ping-pong), outage = {out_0:4.2f}%")
    print(f"  H =  6 dB (Optimal)       : {len(ho_6):2d} handoffs at x={[round(float(positions[i]),1) for i in ho_6]} m, outage = {out_6:4.2f}%")
    print(f"  H = 14 dB (Excessive)     : {len(ho_14):2d} handoffs at x={[round(float(positions[i]),1) for i in ho_14]} m, outage = {out_14:4.2f}%")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.8, 4.1), dpi=300)
    fig.patch.set_facecolor("white")

    ax1.plot(positions, rssi1, color="#2563eb", alpha=0.65, linewidth=1.4, label="BS1 RSSI (x=0m)")
    ax1.plot(positions, rssi2, color="#16a34a", alpha=0.65, linewidth=1.4, label="BS2 RSSI (x=2000m)")
    ax1.plot(positions, act_6, color="#0f172a", linewidth=2.0, linestyle="--", label="Serving RSSI (H=6 dB)")
    ax1.axhline(drop_thresh, color="#dc2626", linestyle=":", linewidth=1.5, label="Drop Threshold (-90 dBm)")
    for idx in ho_0:
        ax1.scatter(positions[idx], rssi1[idx], color="#f59e0b", marker="x", s=38, zorder=5)
    for k, idx in enumerate(ho_6):
        ax1.axvline(positions[idx], color="#7c3aed", linestyle="-.", linewidth=1.4, label="H=6dB Handoff" if k == 0 else None)
    ax1.scatter([], [], color="#f59e0b", marker="x", s=38, label=f"H=0dB Ping-Pong ({len(ho_0)} HOs)")

    ax1.set_title("MS Signal Profile & Handoff Trajectory", fontsize=10, fontweight="bold", color="#0f172a")
    ax1.set_xlabel("Mobile Station Position x (meters)", fontsize=9)
    ax1.set_ylabel("Received Signal Strength (dBm)", fontsize=9)
    ax1.grid(True, linestyle="--", alpha=0.45)
    ax1.legend(fontsize=7.0, loc="lower left")

    ax2_twin = ax2.twinx()
    l1 = ax2.plot(h_margins, ho_counts, marker="o", color="#2563eb", linewidth=2.0, label="Total Handoffs (Ping-Pong)")
    l2 = ax2_twin.plot(h_margins, outage_rates, marker="s", color="#dc2626", linewidth=2.0, linestyle="--", label="Outage Rate (% < -90 dBm)")
    ax2.axvspan(5.0, 8.0, color="#dcfce7", alpha=0.6, label="Optimal Hysteresis Window")
    ax2.set_title("Handoff Count vs. Outage Trade-off", fontsize=10, fontweight="bold", color="#0f172a")
    ax2.set_xlabel("Hysteresis Margin H (dB)", fontsize=9)
    ax2.set_ylabel("Number of Handoffs", fontsize=9, color="#2563eb")
    ax2_twin.set_ylabel("Outage Rate (%)", fontsize=9, color="#dc2626")
    ax2.grid(True, linestyle="--", alpha=0.45)

    lines = l1 + l2
    labels = [line.get_label() for line in lines]
    ax2.legend(lines, labels, fontsize=7.5, loc="upper center")

    plt.tight_layout(pad=1.4)
    plt.savefig(args.out, dpi=300, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()
