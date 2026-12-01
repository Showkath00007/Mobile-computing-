"""
Experiment 20: Code Division Multiple Access (CDMA): Spreading and Despreading
Course: ITA03 - Mobile Computing LAB
Author: K. Showkath Ali (Reg. No.: 192324224)
"""

import argparse
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def walsh_hadamard_matrix(n: int) -> np.ndarray:
    """Recursively construct n x n Walsh-Hadamard matrix (entries +1 / -1)."""
    if n == 1:
        return np.array([[1.0]])
    h = walsh_hadamard_matrix(n // 2)
    return np.block([[h, h], [h, -h]])


def simulate_cdma_ber(sf: int, num_users: int, eb_n0_db_list: np.ndarray, n_bits: int = 4000,
                      asynchronous_mui: bool = True, rng: np.random.Generator = None) -> np.ndarray:
    """Simulate BPSK-CDMA BER with Walsh codes (synchronous or asynchronous multi-user interference)."""
    walsh = walsh_hadamard_matrix(sf)
    bers = []
    for eb_db in eb_n0_db_list:
        eb_n0 = 10.0 ** (eb_db / 10.0)
        # Chip energy Ec = Eb / sf -> noise variance per chip for real BPSK is N0/2 = sf / (2 * eb_n0)
        noise_std = np.sqrt(sf / (2.0 * eb_n0))
        tx_bits = rng.choice([-1.0, 1.0], size=(num_users, n_bits))
        composite = np.zeros(n_bits * sf)
        for u in range(num_users):
            code = walsh[u]
            spread = np.repeat(tx_bits[u], sf) * np.tile(code, n_bits)
            if asynchronous_mui and u > 0:
                shift = int(rng.integers(1, sf))
                spread = np.roll(spread, shift)
            composite += spread
        rx_sig = composite + rng.normal(0.0, noise_std, size=composite.shape)
        # Despread User 0
        despread_chips = rx_sig * np.tile(walsh[0], n_bits)
        decision_metrics = despread_chips.reshape(n_bits, sf).sum(axis=1)
        rx_bits = np.where(decision_metrics >= 0, 1.0, -1.0)
        bers.append(float(np.mean(rx_bits != tx_bits[0])))
    return np.array(bers)


def main() -> None:
    parser = argparse.ArgumentParser(description="Lab 20: CDMA Spreading and Despreading")
    parser.add_argument("--out", default="outputs/lab_20_cdma.png", help="Output plot path")
    args = parser.parse_args()

    out_dir = os.path.dirname(args.out)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    rng = np.random.default_rng(7)
    sf_wave = 8
    walsh8 = walsh_hadamard_matrix(sf_wave)
    u1_bits = np.array([1, -1, 1, 1])
    u2_bits = np.array([-1, 1, 1, -1])
    u3_bits = np.array([1, 1, -1, 1])

    code1, code2, code3 = walsh8[1], walsh8[2], walsh8[3]
    s1 = np.repeat(u1_bits, sf_wave) * np.tile(code1, len(u1_bits))
    s2 = np.repeat(u2_bits, sf_wave) * np.tile(code2, len(u2_bits))
    s3 = np.repeat(u3_bits, sf_wave) * np.tile(code3, len(u3_bits))
    channel_rx = s1 + s2 + s3 + rng.normal(0, 0.25, size=s1.shape)
    corr_u1 = (channel_rx * np.tile(code1, len(u1_bits))).reshape(len(u1_bits), sf_wave).mean(axis=1)
    recovered_u1 = np.where(corr_u1 >= 0, 1, -1)

    print("CDMA Spreading & Despreading (SF=8 Walsh Codes):")
    print(f"  User 1 TX Bits       : {u1_bits.tolist()}")
    print(f"  User 1 Correlator    : {[round(float(x), 3) for x in corr_u1]}")
    print(f"  User 1 Recovered     : {recovered_u1.tolist()} (Exact Match={np.array_equal(u1_bits, recovered_u1)})")

    eb_db = np.arange(0, 13, 2)
    ber_1u = simulate_cdma_ber(16, 1, eb_db, n_bits=12000, asynchronous_mui=False, rng=rng)
    ber_sync_8u = simulate_cdma_ber(16, 8, eb_db, n_bits=12000, asynchronous_mui=False, rng=rng)
    ber_async_4u = simulate_cdma_ber(16, 4, eb_db, n_bits=12000, asynchronous_mui=True, rng=rng)
    ber_async_8u = simulate_cdma_ber(16, 8, eb_db, n_bits=12000, asynchronous_mui=True, rng=rng)

    print("CDMA BER at Eb/N0 = 8 dB (SF=16):")
    idx8 = list(eb_db).index(8)
    print(f"  1 User (Baseline)    : {ber_1u[idx8]:.5f}")
    print(f"  8 Users (Synchronous): {ber_sync_8u[idx8]:.5f}")
    print(f"  4 Users (Async MUI)  : {ber_async_4u[idx8]:.5f}")
    print(f"  8 Users (Async MUI)  : {ber_async_8u[idx8]:.5f}")

    fig = plt.figure(figsize=(10.8, 4.4), dpi=300)
    fig.patch.set_facecolor("white")
    gs = fig.add_gridspec(3, 2, width_ratios=[1.15, 1.0], hspace=0.72, wspace=0.28)

    chips = np.arange(len(s1))
    ax_d = fig.add_subplot(gs[0, 0])
    ax_s = fig.add_subplot(gs[1, 0])
    ax_c = fig.add_subplot(gs[2, 0])
    ax_ber = fig.add_subplot(gs[:, 1])

    ax_d.step(chips, np.repeat(u1_bits, sf_wave), where="post", color="#2563eb", lw=1.8)
    ax_d.set_title("User 1 Baseband Data d1(t) [+1, -1, +1, +1]", fontsize=8.5, fontweight="bold")
    ax_d.set_ylim(-1.4, 1.4)
    ax_d.set_yticks([-1, 1])
    ax_d.grid(True, linestyle="--", alpha=0.4)

    ax_s.step(chips, s1, where="post", color="#16a34a", lw=1.6)
    ax_s.set_title("User 1 Spread Signal s1(t) = d1(t) · Walsh[1] (SF=8)", fontsize=8.5, fontweight="bold")
    ax_s.set_ylim(-1.4, 1.4)
    ax_s.set_yticks([-1, 1])
    ax_s.grid(True, linestyle="--", alpha=0.4)

    ax_c.step(chips, channel_rx, where="post", color="#7c3aed", lw=1.4)
    ax_c.set_title("Composite Multi-User Channel Signal (U1+U2+U3+AWGN)", fontsize=8.5, fontweight="bold")
    ax_c.set_xlabel("Chip Index", fontsize=8.5)
    ax_c.grid(True, linestyle="--", alpha=0.4)

    ax_ber.semilogy(eb_db, np.maximum(ber_1u, 1e-4), "o-", color="#0f172a", lw=1.8, label="1 User (Orthogonal Baseline)")
    ax_ber.semilogy(eb_db, np.maximum(ber_sync_8u, 1e-4), "s--", color="#16a34a", lw=1.6, label="8 Users (Sync Walsh)")
    ax_ber.semilogy(eb_db, np.maximum(ber_async_4u, 1e-4), "^-", color="#d97706", lw=1.8, label="4 Users (Async MUI)")
    ax_ber.semilogy(eb_db, np.maximum(ber_async_8u, 1e-4), "d-", color="#dc2626", lw=1.8, label="8 Users (Async MUI)")
    ax_ber.set_title("CDMA Bit Error Rate vs. Eb/N0 (SF=16)", fontsize=9.5, fontweight="bold")
    ax_ber.set_xlabel("Eb / N0 (dB)", fontsize=8.5)
    ax_ber.set_ylabel("Bit Error Rate (BER)", fontsize=8.5)
    ax_ber.set_ylim(1e-4, 0.5)
    ax_ber.grid(True, which="both", linestyle="--", alpha=0.45)
    ax_ber.legend(fontsize=7.5, loc="lower left")

    plt.savefig(args.out, dpi=300, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()
