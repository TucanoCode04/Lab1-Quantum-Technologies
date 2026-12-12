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
    fig1b_output_DUT_ON_mean.png  as fig1, mean of the 12 acquisitions +- SEM
    fig2b_output_DUT_OFF_mean.png as fig2, mean of the 12 acquisitions +- SEM
    fig5b_difference_mean.png     as fig5, per acquisition (mean ON - mean OFF)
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


# Draw a histogram as steps: each bin is a flat segment starting at its left
# edge (where="post"), which matches the time axis of time_axis_ns().
def step(ax, t, y, **kw):
    ax.step(t, y, where="post", lw=1.0, **kw)


# Put the y axis in log scale. Bins with 0 counts are hidden (masked)
# instead of going to -infinity, and the axis starts at 0.5 counts.
def log_axis(ax):
    ax.set_yscale("log", nonpositive="mask")
    ax.set_ylim(bottom=0.5)


# Shade the time interval covered by bins first..last (both included),
# e.g. the backflash window or the reflection peak, with a legend label.
def shade(ax, first, last, color, label):
    ax.axvspan(first * bc.BIN_NS, (last + 1) * bc.BIN_NS,
               color=color, alpha=0.15, lw=0, label=label)


# Save a figure in BackFlash/figures/<name>, close it to free memory and
# print the saved path.
def save(fig, name):
    path = bc.setup_figure_dir() / name
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)
    print(f"saved {path.relative_to(bc.HERE.parent)}")


# Figures 1-3: one reference-SPAD (Output) histogram.
# counts   : histogram summed over all the acquisitions of that set
# n_files  : how many acquisitions were summed (shown in the title)
# title, color, name : plot title, line colour, output file name
# annotate : if True, add arrows on the internal-reflection peak and,
#            if it is clearly above the background, on the backflash peak
# log      : log y axis (False for the isolator, which has only 0-4 counts)
# A dashed grey line shows the background level per bin.
def single_output_plot(counts, n_files, title, color, name, annotate=True,
                       log=True):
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



# Figures 1b-2b: MEAN histogram of one set of acquisitions (counts per bin
# in ONE 10 s acquisition), instead of the sum used in figures 1-2.
# data  : 2-D array (n_files, 1206), one row per acquisition (from load_set)
# The shaded band is the standard error of the mean in each bin,
#   SEM = s / sqrt(n_files),   s = standard deviation of the n_files values,
# i.e. it is measured from the spread of the repeats, not assumed Poisson.
# Same shape as the summed plot: only the y scale is divided by n_files.
def mean_output_plot(data, title, color, name):
    t = bc.time_axis_ns()
    n = len(data)
    mean = data.mean(axis=0)
    sem = data.std(axis=0, ddof=1) / np.sqrt(n)
    fig, ax = plt.subplots(figsize=(8, 4))
    lo = mean - sem
    # SEM band drawn as one bar per bin (fill_between with ~1200 steps on a
    # log axis leaves rendering artefacts)
    ax.bar(t, mean + sem - np.where(lo > 0, lo, 0.05),
           bottom=np.where(lo > 0, lo, 0.05), width=bc.BIN_NS, align="edge",
           color=color, alpha=0.3, lw=0, label="± standard error of the mean")
    step(ax, t, mean, color=color, label=f"mean of {n} acquisitions")
    log_axis(ax)
    ax.set_ylim(bottom=0.05)
    ax.set_xlim(t[0], t[-1] + bc.BIN_NS)
    bg = bc.background_per_bin(mean)
    ax.axhline(bg, color="gray", ls="--", lw=0.8,
               label=f"background ≈ {bg:.2f} counts/bin "
                     f"(≈ {bg / (bc.T_ACQ_S * bc.REP_RATE_HZ * bc.BIN_PS * 1e-12):.0f} counts/s)")
    ax.set_xlabel("Time from laser trigger [ns]")
    ax.set_ylabel(f"Counts per {bc.BIN_PS} ps bin, per acquisition")
    ax.set_title(f"{title}  (mean per {bc.T_ACQ_S:g} s acquisition)")
    ax.legend(loc="upper left", fontsize=9)
    save(fig, name)


# Load all the data sets, make figures 1-6 and 8, and print a summary:
#   out_on / out_off / out_iso : reference SPAD (Output) histograms
#   dut_on / dut_iso           : DUT's own detection histograms
# Each set is summed over its acquisitions before plotting, except where
# sets with different numbers of acquisitions are compared (figs 4 and 8),
# which are divided by the number of acquisitions.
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

    # ------------------------------------------------- figures 1b-2b (mean)
    # (no 3b: the isolator set has only 1 acquisition, so mean = sum)
    mean_output_plot(out_on, "Reference SPAD, DUT ON", COLORS["on"],
                     "fig1b_output_DUT_ON_mean.png")
    mean_output_plot(out_off, "Reference SPAD, DUT OFF", COLORS["off"],
                     "fig2b_output_DUT_OFF_mean.png")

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

    # ------------------------------------------------------------ figure 5b
    # Same as figure 5 but per acquisition: mean(ON) - mean(OFF).
    # Error bar per bin: sqrt(SEM_ON^2 + SEM_OFF^2) from the 12 repeats.
    d_mean = out_on.mean(0) - out_off.mean(0)
    u_d_mean = np.hypot(out_on.std(0, ddof=1) / np.sqrt(len(out_on)),
                        out_off.std(0, ddof=1) / np.sqrt(len(out_off)))
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.errorbar(t[sel] + bc.BIN_NS / 2, d_mean[sel], yerr=u_d_mean[sel],
                fmt="o", ms=3, lw=0.8, color="black",
                label="mean ON − mean OFF (± SEM)")
    shade(ax, bc.REFL_FIRST_BIN, bc.REFL_LAST_BIN, "gray",
          "internal-reflection peak")
    shade(ax, bc.BF_FIRST_BIN, bc.BF_LAST_BIN, "orange", "backflash window")
    ax.axhline(0, color="gray", lw=0.8)
    ax.set_title(f"DUT ON − DUT OFF, per acquisition;  "
                 f"N_bf per acquisition = {n_bf / len(out_on):.1f} ± "
                 f"{u_n_bf / len(out_on):.1f}")
    ax.set_xlabel("Time from laser trigger [ns]")
    ax.set_ylabel(f"Excess counts per {bc.BIN_PS} ps bin, per acquisition")
    ax.legend(fontsize=9)
    save(fig, "fig5b_difference_mean.png")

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
