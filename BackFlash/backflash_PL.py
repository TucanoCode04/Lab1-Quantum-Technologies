"""
Information leakage P_L = N_bf / (N_DUT * eta_CH * eta_OTDR), per acquisition.

Run from anywhere:
    python BackFlash/backflash_PL.py

Prints N_bf, N_DUT and P_L for each acquisition, the fitted mean P_L with
its uncertainties, and saves figures/fig7_PL_per_acquisition.png.
(eta_OTDR = 0.196 +- 0.004 is set in backflash_common.py.)

Uncertainty scheme:
  1. Type A, on every point: Poisson statistics of the counts of THAT
     acquisition (N_bf and N_DUT). These change from run to run.
  2. Statistical fit: the 12 points are fitted with a constant
     (weighted mean, weights 1/u_i^2). This gives P_L and u_A.
  3. Type B, added once at the end: eta_CH and eta_OTDR. They are the same
     number for all 12 runs (a systematic scale factor), so they cannot
     average out and must not go into the fit. They are added in quadrature:
         u_tot = sqrt(u_A^2 + u_B^2)
"""

import numpy as np
import matplotlib.pyplot as plt

import backflash_common as bc


# P_L of each acquisition and its Type A (Poisson) uncertainty.
#
#   P_L,i = N_bf,i / (N_DUT,i * eta_CH * eta_OTDR)
#
# Relative uncertainties add in quadrature for a product/ratio:
#   u(P_L,i) / P_L,i = sqrt( (u(N_bf,i)/N_bf,i)^2 + (u(N_DUT,i)/N_DUT,i)^2 )
# with u(N_bf,i) from backflash_counts (Poisson incl. background subtraction)
# and u(N_DUT,i) = sqrt(N_DUT,i) (Poisson). The N_DUT term is tiny
# (1/sqrt(113000) = 0.3 %) compared with N_bf (about 7 %).
# eta_CH and eta_OTDR are NOT included here: they are Type B (see top).
# Returns (P_L,i, u_A(P_L,i), N_bf,i, u(N_bf,i), N_DUT,i).
def pl_per_acquisition():
    out_on = bc.load_set("DUT_ON/Output")
    dut_on = bc.load_set("DUT_ON/DUT")
    n_bf, u_n_bf = bc.backflash_counts(out_on)
    n_dut = dut_on.sum(axis=1)
    p_l = n_bf / (n_dut * bc.ETA_CH * bc.ETA_OTDR)
    u_p_l = p_l * np.hypot(u_n_bf / n_bf, 1 / np.sqrt(n_dut))
    return p_l, u_p_l, n_bf, u_n_bf, n_dut


# Fit of a constant to the points y_i +- u_i (weighted least squares).
# The best constant is the weighted mean:
#   y_fit = sum(w_i y_i) / sum(w_i),   w_i = 1 / u_i^2
#   u_fit = 1 / sqrt(sum(w_i))
#   chi2  = sum( ((y_i - y_fit) / u_i)^2 ),   dof = n - 1
# chi2/dof close to 1 means the scatter of the points is explained by their
# error bars. If chi2/dof > 1 the error bars underestimate the scatter and
# u_fit is enlarged by sqrt(chi2/dof) (Birge ratio); if < 1 it is kept.
# Returns (y_fit, u_fit, chi2/dof).
def fit_constant(y, u):
    w = 1 / u ** 2
    y_fit = np.sum(w * y) / np.sum(w)
    u_fit = 1 / np.sqrt(np.sum(w))
    chi2_red = np.sum(((y - y_fit) / u) ** 2) / (len(y) - 1)
    u_fit *= np.sqrt(max(chi2_red, 1.0))
    return y_fit, u_fit, chi2_red


# Print the table, do the fit, add Type B, and make figure 7:
#   points      : P_L of each acquisition with its Type A error bar
#   line        : fitted constant (weighted mean)
#   dark band   : +- u_A (statistical, from the fit)
#   light band  : +- u_tot = sqrt(u_A^2 + u_B^2) (all uncertainties)
def main():
    p_l, u_p_l, n_bf, u_n_bf, n_dut = pl_per_acquisition()

    print(f"Backflash window: bins {bc.BF_FIRST_BIN}-{bc.BF_LAST_BIN} "
          f"({bc.BF_FIRST_BIN * bc.BIN_NS:.1f}-{(bc.BF_LAST_BIN + 1) * bc.BIN_NS:.1f} ns)")
    print(f"eta_CH   = {bc.ETA_CH:.4f} +/- {bc.U_ETA_CH:.4f}")
    print(f"eta_OTDR = {bc.ETA_OTDR:.3f} +/- {bc.U_ETA_OTDR:.3f}\n")
    print(" acq     N_bf  u(N_bf)     N_DUT        P_L      u_A(P_L)")
    for i, (a, ua, b, p, up) in enumerate(zip(n_bf, u_n_bf, n_dut, p_l, u_p_l), 1):
        print(f" {i:3d} {a:8.1f} {ua:8.1f} {b:9.0f}    {p:.4e}  {up:.2e}")

    # 2. statistical fit (Type A only)
    mean, u_a, chi2_red = fit_constant(p_l, u_p_l)
    u_a_spread = p_l.std(ddof=1) / np.sqrt(len(p_l))      # cross-check

    # 3. Type B: common scale factors, relative uncertainties in quadrature
    rel_b = np.hypot(bc.U_ETA_CH / bc.ETA_CH, bc.U_ETA_OTDR / bc.ETA_OTDR)
    u_b = mean * rel_b
    u_tot = np.hypot(u_a, u_b)

    print(f"\nFit of a constant (Type A only): P_L = {mean:.4e} +/- {u_a:.2e}"
          f"   chi2/dof = {chi2_red:.2f}")
    print(f"  cross-check, spread of the 12 values s/sqrt(12) = {u_a_spread:.2e}")
    print(f"Type B (eta_CH {bc.U_ETA_CH / bc.ETA_CH * 100:.2f} %, "
          f"eta_OTDR {bc.U_ETA_OTDR / bc.ETA_OTDR * 100:.2f} %): u_B = {u_b:.2e}")
    print(f"\nP_L = {mean:.3e} +/- {u_a:.1e} (A) +/- {u_b:.1e} (B)"
          f"  =  ({mean * 100:.3f} +/- {u_tot * 100:.3f}) %")

    acq = np.arange(1, len(p_l) + 1)
    fig, ax = plt.subplots(figsize=(7.5, 4.5))
    ax.axhspan(mean - u_tot, mean + u_tot, color="#1f5fa8", alpha=0.12,
               label=f"± u_tot (A+B) = {u_tot:.1e}")
    ax.axhspan(mean - u_a, mean + u_a, color="#1f5fa8", alpha=0.30,
               label=f"± u_A (fit) = {u_a:.1e}")
    ax.axhline(mean, color="#1f5fa8",
               label=f"fit (weighted mean) = {mean:.3e},  χ²/dof = {chi2_red:.2f}")
    ax.errorbar(acq, p_l, yerr=u_p_l, fmt="o", color="black", capsize=3,
                label="single acquisition ± u_A (Poisson)")
    ax.set_xticks(acq)
    ax.set_xlabel("Acquisition")
    ax.set_ylabel(r"$P_L$ [backflash photons per avalanche]")
    ax.set_title("Information leakage per acquisition")
    ax.grid(alpha=0.3)
    ax.set_ylim(top=ax.get_ylim()[1] + 0.25 * np.ptp(ax.get_ylim()))
    ax.legend(fontsize=8, loc="upper left", ncol=2)
    path = bc.setup_figure_dir() / "fig7_PL_per_acquisition.png"
    fig.tight_layout()
    fig.savefig(path, dpi=200)
    print(f"saved {path.relative_to(bc.HERE.parent)}")


if __name__ == "__main__":
    main()
