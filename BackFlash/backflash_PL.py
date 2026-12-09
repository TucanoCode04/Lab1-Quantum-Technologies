"""
Information leakage P_L = N_bf / (N_DUT * eta_CH * eta_OTDR), per acquisition.

Run from anywhere:
    python BackFlash/backflash_PL.py

Before eta_OTDR is known (ETA_OTDR = None in backflash_common.py) it prints
N_bf, N_DUT and N_bf / (N_DUT * eta_CH) for each acquisition and stops.
Once ETA_OTDR and U_ETA_OTDR are filled in, it also computes P_L with
uncertainties and saves figures/fig7_PL_per_acquisition.png.

Uncertainties:
  Type A  spread of the 12 per-acquisition values: s / sqrt(12)
  Type B  eta_CH and eta_OTDR, propagated as relative uncertainties
"""

import numpy as np
import matplotlib.pyplot as plt

import backflash_common as bc


def main():
    out_on = bc.load_set("DUT_ON/Output")
    dut_on = bc.load_set("DUT_ON/DUT")

    n_bf, u_n_bf = bc.backflash_counts(out_on)       # per acquisition
    n_dut = dut_on.sum(axis=1)                        # per acquisition
    ratio = n_bf / (n_dut * bc.ETA_CH)                # P_L * eta_OTDR

    print(f"Backflash window: bins {bc.BF_FIRST_BIN}-{bc.BF_LAST_BIN} "
          f"({bc.BF_FIRST_BIN * bc.BIN_NS:.1f}-{(bc.BF_LAST_BIN + 1) * bc.BIN_NS:.1f} ns)")
    print(f"eta_CH = {bc.ETA_CH:.4f} +/- {bc.U_ETA_CH:.4f}\n")
    print(" acq     N_bf    u(N_bf)     N_DUT    N_bf/(N_DUT*eta_CH)")
    for i, (a, ua, b, r) in enumerate(zip(n_bf, u_n_bf, n_dut, ratio), 1):
        print(f" {i:3d} {a:8.1f} {ua:8.1f} {b:10.0f}    {r:.3e}")
    print(f"\n mean N_bf/(N_DUT*eta_CH) = {ratio.mean():.3e} "
          f"+/- {ratio.std(ddof=1) / np.sqrt(len(ratio)):.1e} (Type A)")

    if bc.ETA_OTDR is None:
        print("\nETA_OTDR not set in backflash_common.py: P_L and fig7 skipped.")
        return

    p_l = ratio / bc.ETA_OTDR
    mean = p_l.mean()
    u_a = p_l.std(ddof=1) / np.sqrt(len(p_l))
    u_b = mean * np.hypot(bc.U_ETA_CH / bc.ETA_CH, bc.U_ETA_OTDR / bc.ETA_OTDR)
    u_tot = np.hypot(u_a, u_b)
    print(f"\nP_L = {mean:.3e}  +/- {u_a:.1e} (A)  +/- {u_b:.1e} (B)  "
          f"= {mean:.3e} +/- {u_tot:.1e}")

    # error bar of each point: Poisson on N_bf only (relative)
    u_points = p_l * u_n_bf / n_bf
    acq = np.arange(1, len(p_l) + 1)
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.errorbar(acq, p_l, yerr=u_points, fmt="o", color="black",
                capsize=3, label="single acquisition (Poisson)")
    ax.axhline(mean, color="#1f5fa8", label=f"mean = {mean:.2e}")
    ax.axhspan(mean - u_tot, mean + u_tot, color="#1f5fa8", alpha=0.15,
               label=f"± combined u = {u_tot:.1e}")
    ax.set_xticks(acq)
    ax.set_xlabel("Acquisition")
    ax.set_ylabel(r"$P_L$ [backflash photons per avalanche]")
    ax.set_title("Information leakage per acquisition")
    ax.grid(alpha=0.3)
    ax.legend(fontsize=9, loc="upper left")
    path = bc.setup_figure_dir() / "fig7_PL_per_acquisition.png"
    fig.tight_layout()
    fig.savefig(path, dpi=200)
    print(f"saved {path.relative_to(bc.HERE.parent)}")


if __name__ == "__main__":
    main()
