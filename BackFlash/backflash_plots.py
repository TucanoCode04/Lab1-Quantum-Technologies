"""
Backflash (SP-OTDR) plots that do not need the reference-SPAD efficiency.

Run from anywhere:
    python BackFlash/backflash_plots.py
Figures are saved in BackFlash/figures/.

Figures:
    fig1_output_DUT_ON.png        reference SPAD, DUT biased
    fig2_output_DUT_OFF.png       reference SPAD, DUT off
    fig3_output_isolator.png      reference SPAD, DUT biased, isolator inserted
    fig4_overlay.png              ON vs OFF vs isolator (full range + zoom)
    fig5_difference_ON_OFF.png    ON - OFF with the backflash window
    fig6_internal_reflection.png  Histogram_*.txt: connector + chip reflections
    fig8_DUT_clicks.png           DUT's own detection histogram
(fig7, P_L per acquisition, is made by backflash_PL.py.)
"""

import numpy as np
import matplotlib.pyplot as plt

import backflash_common as bc

plt.rcParams.update({
    "figure.dpi": 110,
    "savefig.dpi": 200,
    "font.size": 10,
    "axes.grid": True,
    "grid.alpha": 0.3,
})

COLORS = {"on": "#1f5fa8", "off": "#d1495b", "iso": "#2e8b57", "dut": "#6a3d9a"}


def step(ax, t, y, **kw):
    ax.step(t, y, where="post", lw=1.0, **kw)


def log_axis(ax):
    ax.set_yscale("log", nonpositive="mask")
    ax.set_ylim(bottom=0.5)


def shade(ax, first, last, color, label):
    ax.axvspan(first * bc.BIN_NS, (last + 1) * bc.BIN_NS,
               color=color, alpha=0.15, lw=0, label=label)


def save(fig, name):
    path = bc.setup_figure_dir() / name
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)
    print(f"saved {path.relative_to(bc.HERE.parent)}")


def single_output_plot(counts, n_files, title, color, name, annotate=True,
                       log=True):
    """Figures 1-3: one reference-SPAD histogram, summed over repeats."""
    t = bc.time_axis_ns()
    fig, ax = plt.subplots(figsize=(8, 4))
    step(ax, t, counts, color=color)
    if log:
        log_axis(ax)
    else:                       # isolator: only 0-4 counts per bin
        ax.set_ylim(0, max(counts.max() * 1.5, 5))
    ax.set_xlim(t[0], t[-1] + bc.BIN_NS)
    ax.set_xlabel("Time from laser trigger [ns]")
    ax.set_ylabel(f"Counts per {bc.BIN_PS} ps bin")
    ax.set_title(f"{title}  (sum of {n_files} acquisition{'s' * (n_files > 1)})")

    bg = bc.background_per_bin(counts)
    ax.axhline(bg, color="gray", ls="--", lw=0.8,
               label=f"background ≈ {bg:.1f} counts/bin")
    if annotate:
        i_refl = bc.REFL_FIRST_BIN + np.argmax(
            counts[bc.REFL_FIRST_BIN:bc.REFL_LAST_BIN + 1])
        ax.annotate("internal reflection\n(chip end of 1 m fiber)",
                    xy=(i_refl * bc.BIN_NS, counts[i_refl]),
                    xytext=(60, counts[i_refl] * 0.6),
                    arrowprops=dict(arrowstyle="->", lw=0.8), fontsize=9)
        i_bf = bc.BF_FIRST_BIN + np.argmax(
            counts[bc.BF_FIRST_BIN:bc.BF_LAST_BIN + 1])
        if counts[i_bf] > 5 * max(bg, 1):
            ax.annotate("backflash", xy=(i_bf * bc.BIN_NS, counts[i_bf]),
                        xytext=(100, counts[i_bf] * 1.5),
                        arrowprops=dict(arrowstyle="->", lw=0.8), fontsize=9)
    ax.legend(loc="upper left", fontsize=9)
    save(fig, name)


def main():
    t = bc.time_axis_ns()

    out_on = bc.load_set("DUT_ON/Output")
    out_off = bc.load_set("DUT_OFF/Output")
    out_iso = bc.load_set("WITH_Isolator/DUT_ON/Output")
    dut_on = bc.load_set("DUT_ON/DUT")
    dut_iso = bc.load_set("WITH_Isolator/DUT_ON/DUT")

    on, off, iso = out_on.sum(0), out_off.sum(0), out_iso.sum(0)

    # ---------------------------------------------------------- figures 1-3
    single_output_plot(on, len(out_on), "Reference SPAD, DUT ON",
                       COLORS["on"], "fig1_output_DUT_ON.png")
    single_output_plot(off, len(out_off), "Reference SPAD, DUT OFF",
                       COLORS["off"], "fig2_output_DUT_OFF.png")
    single_output_plot(iso, len(out_iso), "Reference SPAD, DUT ON + isolator",
                       COLORS["iso"], "fig3_output_isolator.png", annotate=False,
                       log=False)

    # ------------------------------------------------------------- figure 4
    # Different numbers of repeats (12, 12, 1): compare counts per acquisition.
    per_acq = {
        "DUT ON": (on / len(out_on), COLORS["on"]),
        "DUT OFF": (off / len(out_off), COLORS["off"]),
        "DUT ON + isolator": (iso / len(out_iso), COLORS["iso"]),
    }
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4),
                                   gridspec_kw={"width_ratios": [1.4, 1]})
    for label, (y, col) in per_acq.items():
        step(ax1, t, y, color=col, label=label)
        step(ax2, t, y, color=col, label=label)
    for ax in (ax1, ax2):
        log_axis(ax)
        ax.set_ylim(bottom=0.05)
        ax.set_xlabel("Time from laser trigger [ns]")
    ax1.set_ylabel("Counts per bin, per acquisition")
    ax1.set_xlim(t[0], t[-1] + bc.BIN_NS)
    ax1.set_title("Full range")
    ax2.set_xlim(90.5, 94.5)
    ax2.set_title("Zoom: reflection and backflash")
    shade(ax2, bc.REFL_FIRST_BIN, bc.REFL_LAST_BIN, "gray", "reflection")
    shade(ax2, bc.BF_FIRST_BIN, bc.BF_LAST_BIN, "orange", "backflash window")
    ax1.legend(fontsize=9, loc="upper left")
    ax2.legend(fontsize=7, loc="upper left", framealpha=0.9)
    save(fig, "fig4_overlay.png")

    # ------------------------------------------------------------- figure 5
    diff = on - off
    u_diff = np.sqrt(on + off)
    fig, ax = plt.subplots(figsize=(8, 4))
    sel = slice(880, 960)
    ax.errorbar(t[sel] + bc.BIN_NS / 2, diff[sel], yerr=u_diff[sel],
                fmt="o", ms=3, lw=0.8, color="black", label="ON − OFF (±√(ON+OFF))")
    shade(ax, bc.REFL_FIRST_BIN, bc.REFL_LAST_BIN, "gray",
          "internal-reflection peak")
    shade(ax, bc.BF_FIRST_BIN, bc.BF_LAST_BIN, "orange",
          f"backflash window ({bc.BF_FIRST_BIN * bc.BIN_NS:.1f}–"
          f"{(bc.BF_LAST_BIN + 1) * bc.BIN_NS:.1f} ns)")
    ax.axhline(0, color="gray", lw=0.8)
    n_bf, u_n_bf = bc.backflash_counts(on)
    ax.set_title(f"DUT ON − DUT OFF (12 + 12 acquisitions);  "
                 f"N_bf (window, bg-subtracted) = {n_bf:.0f} ± {u_n_bf:.0f}")
    ax.set_xlabel("Time from laser trigger [ns]")
    ax.set_ylabel(f"Excess counts per {bc.BIN_PS} ps bin")
    ax.legend(fontsize=9)
    save(fig, "fig5_difference_ON_OFF.png")

    # ------------------------------------------------------------- figure 6
    th, ch, fname = bc.load_internal_reflection_check()
    i1 = np.argmax(ch[:870])                 # connector reflection
    i2 = 870 + np.argmax(ch[870:])           # chip reflection
    dt_meas = th[i2] - th[i1]
    dt_exp = 2 * bc.L_INTERNAL_FIBER * bc.N_FIBER / bc.C_LIGHT * 1e9
    fig, ax = plt.subplots(figsize=(8, 4))
    step(ax, th, ch, color="black")
    log_axis(ax)
    ax.set_xlim(th[0], th[-1] + bc.BIN_NS)
    ax.annotate(f"input connector\n{th[i1]:.1f} ns", xy=(th[i1], ch[i1]),
                xytext=(th[i1] - 35, ch[i1] * 0.3), ha="center",
                arrowprops=dict(arrowstyle="->", lw=0.8), fontsize=9)
    ax.annotate(f"chip end of\ninternal fiber\n{th[i2]:.1f} ns",
                xy=(th[i2], ch[i2]), xytext=(th[i2] - 20, ch[i2] * 0.02),
                ha="center",
                arrowprops=dict(arrowstyle="->", lw=0.8), fontsize=9)
    y_arrow = ch[i1] * 2.5
    ax.annotate("", xy=(th[i2], y_arrow), xytext=(th[i1], y_arrow),
                arrowprops=dict(arrowstyle="<->", lw=0.8))
    ax.text((th[i1] + th[i2]) / 2, y_arrow * 1.4,
            f"Δt = {dt_meas:.1f} ns measured\n"
            f"2Ln/c = {dt_exp:.2f} ns for L = {bc.L_INTERNAL_FIBER:g} m",
            ha="center", fontsize=9)
    ax.set_ylim(top=ch.max() * 20)
    ax.set_xlabel("Time from laser trigger [ns]")
    ax.set_ylabel(f"Counts per {bc.BIN_PS} ps bin")
    ax.set_title(f"Internal-reflection check ({fname})")
    save(fig, "fig6_internal_reflection.png")

    # ------------------------------------------------------------- figure 8
    d_on, d_iso = dut_on.sum(0), dut_iso.sum(0)
    fig, ax = plt.subplots(figsize=(8, 4))
    step(ax, t, d_on / len(dut_on), color=COLORS["dut"], label="DUT ON")
    step(ax, t, d_iso / len(dut_iso), color=COLORS["iso"],
         label="DUT ON + isolator", alpha=0.8)
    log_axis(ax)
    ax.set_ylim(bottom=0.5)
    ax.set_xlim(t[0], t[-1] + bc.BIN_NS)
    for y, col in ((d_on / len(dut_on), COLORS["dut"]),
                   (d_iso / len(dut_iso), COLORS["iso"])):
        i = np.argmax(y)
        ax.annotate(f"{t[i]:.1f} ns", xy=(t[i], y[i]), xytext=(t[i] + 6, y[i]),
                    fontsize=9, color=col, va="center")
    ax.set_xlabel("Time from laser trigger [ns]")
    ax.set_ylabel("Counts per bin, per acquisition")
    ax.set_title("DUT detections (photon-induced clicks + dark counts)")
    ax.legend(fontsize=9)
    save(fig, "fig8_DUT_clicks.png")

    # ------------------------------------------------------------- summary
    print("\nSummary")
    print(f"  N_DUT (sum of 12 DUT_ON/DUT files) = {dut_on.sum():.0f}")
    print(f"  background ON / OFF / iso [counts/bin/acq] = "
          f"{bc.background_per_bin(on) / 12:.2f} / "
          f"{bc.background_per_bin(off) / 12:.2f} / "
          f"{bc.background_per_bin(iso):.2f}")
    print(f"  N_bf (sum of 12, bg-subtracted) = {n_bf:.0f} +/- {u_n_bf:.0f}")
    print(f"  internal fiber: dt measured {dt_meas:.1f} ns, expected {dt_exp:.2f} ns")
    print(f"  eta_CH = {bc.ETA_CH:.4f} +/- {bc.U_ETA_CH:.4f}")


if __name__ == "__main__":
    main()
