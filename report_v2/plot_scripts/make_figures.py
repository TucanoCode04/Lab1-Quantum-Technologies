"""
Makes the plots of report_v2 at the size at which they are printed, all in the
same style (vector PDF, serif font, 8 pt text).

Run from anywhere:
    py -3.13 report_v2/plot_scripts/make_figures.py

Data, settings and models are read from the analysis scripts of the group
(BackFlash/, Spectroscopy/, and the listings in SPAD/spad_appendix.tex), which
are not modified: only the drawing is different.
"""

from pathlib import Path
import contextlib
import io
import os
import re
import shutil
import sys
import tempfile
import xml.etree.ElementTree as ET
import zipfile

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.optimize import curve_fit

REPORT = Path(__file__).resolve().parent.parent
REPO = REPORT.parent
sys.path.insert(0, str(REPO / "BackFlash"))
import backflash_common as bc
import backflash_PL as bpl

TEXT_WIDTH = 7.0          # width of the text of the report [inch]
STYLE = {
    "font.family": "serif", "font.serif": ["STIXGeneral"],
    "mathtext.fontset": "stix", "font.size": 9, "axes.labelsize": 9,
    "xtick.labelsize": 8, "ytick.labelsize": 8, "legend.fontsize": 8,
    "axes.linewidth": 0.7, "lines.linewidth": 1.0, "axes.grid": True,
    "grid.alpha": 0.3, "grid.linewidth": 0.5, "pdf.fonttype": 42,
}
plt.rcParams.update(STYLE)

# One colour for each thing, the same in all the backflash figures.
ON, OFF, ISO = "#1f5fa8", "#d1495b", "#2e8b57"


# New figure: width as a fraction of the text width, height in inches.
def new_figure(fraction, height, *args, **kw):
    return plt.subplots(*args, figsize=(fraction * TEXT_WIDTH, height),
                        layout="constrained", **kw)


# Save a figure as PDF in report_v2/<path> and close it.
def save(fig, path):
    out = REPORT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out)
    plt.close(fig)
    print("saved", out.relative_to(REPO))


# Run the first part of a script of the group (up to the text `stop`) and
# return its variables: constants, data and functions, without its plots.
def variables_of(script, stop):
    code = script.read_text(encoding="utf-8").split(stop)[0]
    names = {}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(code, str(script), "exec"), names)
    return names


# ------------------------------------------------------------------ backflash

# Histogram drawn as steps; on a log axis the empty bins are not drawn.
def step(ax, t, y, color, label=None):
    ax.step(t, y, where="post", lw=0.8, color=color, label=label)


# Shade the time interval of the bins first..last (both included).
def shade(ax, first, last, color, label=None):
    ax.axvspan(first * bc.BIN_NS, (last + 1) * bc.BIN_NS, color=color,
               alpha=0.18, lw=0, label=label)


# The five backflash plots (Figures 3.3 to 3.7).
def backflash():
    t = bc.time_axis_ns()
    out_on, out_off = bc.load_set("DUT_ON/Output"), bc.load_set("DUT_OFF/Output")
    out_iso = bc.load_set("WITH_Isolator/DUT_ON/Output")
    dut_on = bc.load_set("DUT_ON/DUT")
    dut_iso = bc.load_set("WITH_Isolator/DUT_ON/DUT")
    x_label = "Time from laser trigger (ns)"
    folder = "BackFlash/figures/"

    # Reference SPAD: DUT ON, DUT OFF, isolator (full window and zoom)
    fig, axes = new_figure(1.0, 2.9, 1, 2, sharey=True,
                           gridspec_kw={"width_ratios": [1.25, 1]})
    for ax in axes:
        step(ax, t, out_iso.mean(0), ISO, "DUT ON + isolator")
        step(ax, t, out_off.mean(0), OFF, "DUT OFF")
        step(ax, t, out_on.mean(0), ON, "DUT ON")
        ax.set_yscale("log", nonpositive="mask")
        ax.set_ylim(0.05, 900)
        ax.set_xlabel(x_label)
    axes[0].set_ylabel("Counts per bin, per acquisition")
    axes[0].set_xlim(0, t[-1] + bc.BIN_NS)
    axes[0].legend(loc="upper left")
    axes[1].set_xlim(90.6, 94.4)
    shade(axes[1], bc.REFL_FIRST_BIN, bc.REFL_LAST_BIN, "gray")
    shade(axes[1], bc.BF_FIRST_BIN, bc.BF_LAST_BIN, "orange")
    axes[1].text(91.55, 560, "reflection", ha="right", fontsize=8)
    axes[1].text(92.8, 110, "backflash\nwindow", ha="center", fontsize=8)
    save(fig, folder + "overlay.pdf")

    # Reflections at the connector and at the chip
    th, ch, _ = bc.load_internal_reflection_check()
    i1 = np.argmax(ch[:870])
    i2 = 870 + np.argmax(ch[870:])
    fig, ax = new_figure(0.65, 1.9)
    step(ax, th, ch, "black")
    ax.set_yscale("log", nonpositive="mask")
    ax.set_ylim(0.5, ch.max() * 30)
    ax.set_xlim(0, 118)
    arrow = dict(arrowstyle="->", lw=0.7)
    ax.annotate(f"input connector\n{th[i1]:.1f} ns", xy=(th[i1] - 0.5, ch[i1] * 0.8),
                xytext=(45, ch[i1] * 0.5), ha="center", va="center",
                arrowprops=arrow, fontsize=8)
    ax.annotate(f"chip end\n{th[i2]:.1f} ns", xy=(th[i2] + 0.6, ch[i2] * 0.6),
                xytext=(107, ch[i2] * 0.25), ha="center", va="center",
                arrowprops=arrow, fontsize=8)
    y = ch.max() * 3
    ax.annotate("", xy=(th[i2], y), xytext=(th[i1], y),
                arrowprops=dict(arrowstyle="<->", lw=0.7, shrinkA=0, shrinkB=0))
    ax.text((th[i1] + th[i2]) / 2, y * 1.5,
            rf"$\Delta t$ = {th[i2] - th[i1]:.1f} ns", ha="center", fontsize=8)
    ax.set_xlabel(x_label)
    ax.set_ylabel(f"Counts per {bc.BIN_PS} ps bin")
    save(fig, folder + "internal_reflection.pdf")

    # (a) reference SPAD with the isolator
    iso = out_iso.sum(0)
    fig, ax = new_figure(0.486, 2.4)
    step(ax, t, iso, ISO)
    bg = bc.background_per_bin(iso)
    ax.axhline(bg, color="black", ls="--", lw=0.8,
               label=f"mean background: {bg:.2f} counts/bin")
    ax.set_ylim(0, max(iso.max() * 1.6, 5))
    ax.set_xlim(0, t[-1] + bc.BIN_NS)
    ax.set_xlabel(x_label)
    ax.set_ylabel(f"Counts per {bc.BIN_PS} ps bin")
    ax.legend(loc="upper right")
    ax.text(0.03, 0.95, "(a)", transform=ax.transAxes, va="top")
    save(fig, folder + "isolator.pdf")

    # (b) DUT detections with and without the isolator
    fig, ax = new_figure(0.486, 2.4)
    for y, col, label, side in ((dut_on.mean(0), ON, "DUT ON", "right"),
                                (dut_iso.mean(0), ISO, "DUT ON + isolator", "left")):
        step(ax, t, y, col, label)
        i = np.argmax(y)
        ax.text(t[i] + (3 if side == "left" else -3), y[i], f"{t[i]:.1f} ns",
                color=col, ha=side, va="center", fontsize=8)
    ax.set_yscale("log", nonpositive="mask")
    ax.set_ylim(0.5, dut_on.mean(0).max() * 60)
    ax.set_xlim(0, t[-1] + bc.BIN_NS)
    ax.set_xlabel(x_label)
    ax.set_ylabel("Counts per bin, per acq.")
    ax.legend(loc="upper right")
    ax.text(0.03, 0.95, "(b)", transform=ax.transAxes, va="top")
    save(fig, folder + "dut_clicks.pdf")

    # DUT ON - DUT OFF
    on, off = out_on.sum(0), out_off.sum(0)
    sel = slice(880, 960)
    fig, ax = new_figure(0.65, 2.6)
    ax.errorbar(t[sel] + bc.BIN_NS / 2, (on - off)[sel], yerr=np.sqrt(on + off)[sel],
                fmt="o", ms=2.2, lw=0.7, color="black", label="ON $-$ OFF")
    shade(ax, bc.REFL_FIRST_BIN, bc.REFL_LAST_BIN, "gray", "reflection")
    shade(ax, bc.BF_FIRST_BIN, bc.BF_LAST_BIN, "orange", "backflash window")
    ax.axhline(0, color="gray", lw=0.7)
    ax.set_xlabel(x_label)
    ax.set_ylabel(f"Excess counts per {bc.BIN_PS} ps bin")
    ax.legend(loc="upper left")
    save(fig, folder + "difference_on_off.pdf")

    # P_L of the 12 acquisitions
    p, u, *_ = bpl.pl_per_acquisition()
    mean, u_a, chi2 = bpl.fit_constant(p, u)
    u_b = mean * np.hypot(bc.U_ETA_CH / bc.ETA_CH, bc.U_ETA_OTDR / bc.ETA_OTDR)
    u_tot = np.hypot(u_a, u_b)
    fig, ax = new_figure(0.65, 2.35)
    ax.axhspan(100 * (mean - u_tot), 100 * (mean + u_tot), color=ON, alpha=0.13, lw=0,
               label=r"$\pm u_{\mathrm{tot}}$")
    ax.axhspan(100 * (mean - u_a), 100 * (mean + u_a), color=ON, alpha=0.33, lw=0,
               label=r"$\pm u_A$")
    ax.axhline(100 * mean, color=ON, label="fitted constant")
    n = np.arange(1, len(p) + 1)
    ax.errorbar(n, 100 * p, yerr=100 * u, fmt="o", ms=3, lw=0.8, capsize=2,
                color="black", label="acquisitions (Type A)")
    ax.set_xticks(n)
    ax.set_ylim(top=1.42)
    ax.set_xlabel("Acquisition")
    ax.set_ylabel(r"$P_L$ (%)")
    ax.legend(loc="upper center", ncol=4, columnspacing=1.0, handlelength=1.4)
    save(fig, folder + "PL_per_acquisition.pdf")
    print(f"  P_L = {mean:.4e} +- {u_a:.1e} (A) +- {u_b:.1e} (B), chi2/dof {chi2:.2f}")


# ----------------------------------------------------------------------- SPAD

# Read the first sheet of an .xlsx file without extra packages.
def read_xlsx(path, header=None):
    ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    with zipfile.ZipFile(path) as z:
        shared = []
        if "xl/sharedStrings.xml" in z.namelist():
            for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", ns):
                shared.append("".join(x.text or "" for x in si.iter(f"{{{ns['m']}}}t")))
        sheet = ET.fromstring(z.read("xl/worksheets/sheet1.xml"))
    cells = {}
    for c in sheet.iter(f"{{{ns['m']}}}c"):
        v = c.find("m:v", ns)
        if v is None:
            continue
        letters, row = re.match(r"([A-Z]+)(\d+)", c.get("r")).groups()
        col = 0
        for letter in letters:
            col = 26 * col + ord(letter) - 64
        cells[int(row) - 1, col - 1] = (shared[int(v.text)] if c.get("t") == "s"
                                        else float(v.text))
    n_rows, n_cols = (max(k[i] for k in cells) + 1 for i in (0, 1))
    return pd.DataFrame([[cells.get((r, k), np.nan) for k in range(n_cols)]
                         for r in range(n_rows)])


# Figure 4.4: runs exactly the listings printed in the appendix, on the data
# file of SPAD_characterization, and copies the figure that they save.
def spad():
    tex = (REPORT / "SPAD/spad_appendix.tex").read_text(encoding="utf-8")
    code = "\n".join(re.findall(r"\\begin\{lstlisting\}\[.*?\]\n(.*?)\\end\{lstlisting\}",
                                tex, re.S))
    old_dir, old_read = os.getcwd(), pd.read_excel
    names = {}
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(REPO / "SPAD_characterization/Data_file.xlsx", tmp)
        os.chdir(tmp)
        pd.read_excel = read_xlsx
        try:
            with plt.rc_context():
                exec(compile(code, "listings", "exec"), names)
            plt.close("all")
            out = REPORT / "SPAD/figures/zero_flux_efficiency_fit.pdf"
            shutil.copy("zero_flux_efficiency_fit.pdf", out)
        finally:
            os.chdir(old_dir)
            pd.read_excel = old_read
    print("saved", out.relative_to(REPO))
    return names


# --------------------------------------------------------------- spectroscopy

# Figure 5.3: power of the laser versus injection current.
def laser_power():
    v = variables_of(REPO / "Spectroscopy/sweep_PI.py", "# Plot:")
    fig, ax = new_figure(0.55, 2.6)
    ax.errorbar(v["I"], v["P"], xerr=v["err_I"], yerr=v["err_P"], fmt="o", ms=3,
                lw=0.8, color=ON, label="data")
    x = np.linspace(20, 205, 1000)
    ax.plot(x, v["model"](x, *v["par"]), color="tab:red", label="fit")
    ax.axvline(v["I_th"], ls="--", color="gray", label="threshold")
    ax.set_xlabel("Current (mA)")
    ax.set_ylabel("Power (mW)")
    ax.legend()
    save(fig, "spectroscopy/figures/laser_power.pdf")


# Figures 5.4 to 5.8: spectra at 23 C, with the settings and the fit functions
# of full_analysis_gauss.py.
def spectra():
    v = variables_of(REPO / "Spectroscopy/full_analysis_gauss.py", "log_lines = []")
    cfg = v["datasets"][0]
    known = v["freq_known"]
    folder = "spectroscopy/figures/"
    data_color, fit_color = ON, "tab:red"
    line_styles = ["--", ":", "--", ":"]

    # Descending ramp, quadratic baseline and logarithm of the transmittance
    trace = {}
    for key, file in (("sub", cfg["sub_file"]), ("dopp", cfg["dopp_file"])):
        d = pd.read_csv(REPO / "Spectroscopy" / file, skiprows=12,
                        names=["s", "dc", "c2", "ac"])
        t = d["s"].values * 1e3
        m = (t > cfg["ramp"][0]) & (t < cfg["ramp"][1])
        t, volt = t[m], d["dc"].values[m]
        b = np.any([(t > lo) & (t < hi) for lo, hi in cfg["bmask"]], axis=0)
        base = np.polyval(np.polyfit(t[b], volt[b], 2), t)
        trace[key] = t, volt, base, np.log(volt / base)
    panels = (("sub", "(a) sub-Doppler"), ("dopp", "(b) Doppler"))

    fig, axes = new_figure(0.75, 3.7, 2, 1, sharex=True)
    for ax, (key, name) in zip(axes, panels):
        t, volt, base, _ = trace[key]
        ax.plot(t, volt, lw=0.7, color=data_color, label="data")
        ax.plot(t, base, "--", lw=1.0, color=fit_color, label="baseline fit")
        ax.set_ylabel("Voltage (V)")
        ax.text(0.5, 0.93, name, transform=ax.transAxes, ha="center", va="top")
    axes[0].legend(loc="lower center")
    axes[1].set_xlabel("Time (ms)")
    save(fig, folder + "raw_ramp_23C.pdf")

    fig, axes = new_figure(0.75, 3.7, 2, 1, sharex=True)
    for ax, (key, name) in zip(axes, panels):
        ax.plot(trace[key][0], trace[key][3], lw=0.7, color=data_color)
        ax.set_ylabel(r"$\ln\,T$")
        ax.text(0.5, 0.80, name, transform=ax.transAxes, ha="center", va="top")
    axes[1].set_xlabel("Time (ms)")
    save(fig, folder + "lnT_vs_time_23C.pdf")

    # Lamb-dip fits
    t, _, _, y = trace["sub"]
    t0, u_t0 = [], []
    fig, axes = new_figure(0.8, 4.3, 2, 2)
    for ax, (name, lo, hi, guess) in zip(axes.flat, cfg["transitions"]):
        m = (t > lo) & (t < hi)
        p0 = [0.0, -np.min(y[m]), cfg["A_l_guess"], 0.6, 0.12, guess, guess]
        par, cov = curve_fit(v["gauss_lorentz_fit"], t[m], y[m], p0, maxfev=10000)
        t0.append(par[5])
        u_t0.append(np.sqrt(cov[5, 5]))
        ax.plot(t[m], y[m], color=data_color, lw=1.6, alpha=0.55, label="data")
        ax.plot(t[m], v["gauss_lorentz_fit"](t[m], *par), color=fit_color, lw=0.9,
                label="fit")
        ax.axvline(par[5], ls="--", lw=0.8, color="green",
                   label=rf"$t_0$ = {par[5]:.3f} ms")
        a, b = re.findall(r"\d", name)
        ax.set_title(rf"$F={a} \to F'={b}$", fontsize=9)
        ax.set_xlabel("Time (ms)")
        ax.set_ylabel(r"$\ln\,T$")
        ax.set_ylim(bottom=1.3 * np.min(y[m]))
        ax.legend(fontsize=7, loc="lower center", ncol=3, handlelength=1.2,
                  columnspacing=0.8, borderpad=0.3)
    save(fig, folder + "subdoppler_fit_23C.pdf")

    # Calibration of each doublet and double-Gaussian fits
    t, _, _, y = trace["dopp"]
    fig_c, ax_c = new_figure(0.75, 2.8, 1, 2, sharey=True)
    fig_g, ax_g = new_figure(0.95, 3.1, 1, 2)
    for k, (_, i1, i2, lo, hi) in enumerate(cfg["pairs"]):
        scale = v["splitting_GHz"] / (t0[i2] - t0[i1])
        m = (t > lo) & (t < hi)
        nu, yy = known[i1] + (t[m] - t0[i1]) * scale, y[m]
        p0, low, high = [0.0], [-0.1], [0.1]
        for i in (i1, i2):
            area = -np.min(yy[np.abs(nu - known[i]) < 0.4]) * 0.160 * np.sqrt(2 * np.pi)
            p0 += [area, known[i], 0.160]
            low += [0.0, known[i] - 0.3, 0.05]
            high += [5.0, known[i] + 0.3, 0.30]
        par, _ = curve_fit(v["double_gaussian_sep"], nu, yy, p0=p0,
                           bounds=(low, high), maxfev=20000)
        ground = 4 if k == 0 else 3
        for ax, with_fit in ((ax_c[k], False), (ax_g[k], True)):
            ax.plot(nu, yy, color=data_color, lw=0.9, label="data")
            if with_fit:
                ax.plot(nu, v["double_gaussian_sep"](nu, *par), color=fit_color,
                        lw=1.0, label="double-Gaussian fit")
            for i, up in ((i1, 3), (i2, 4)):
                ax.axvline(known[i], ls=line_styles[i], lw=1.0, color="black",
                           label=rf"reference, $F={ground} \to F'={up}$")
            ax.set_xlabel(r"Detuning $\Delta\nu$ (GHz)")
            ax.set_xlim(nu[0], nu[-1])
        print(f"  F={ground}: {1e3 * scale:.2f} MHz/ms, sigma = "
              f"{1e3 * par[3]:.2f}, {1e3 * par[6]:.2f} MHz, centers = "
              f"{par[2]:.4f}, {par[5]:.4f} GHz")
    ax_c[0].set_ylabel(r"$\ln\,T = -\kappa L$")
    for ax in ax_c:
        ax.set_ylim(-0.40, 0.12)
        ax.legend(loc="upper center", fontsize=7, handlelength=1.6, borderpad=0.3,
                  labelspacing=0.25)
    save(fig_c, folder + "calibrated_23C.pdf")
    for ax in ax_g:
        low = ax.get_ylim()[0]
        ax.set_ylim(low, -0.55 * low)
        ax.set_ylabel(r"$\ln\,T = -\kappa L$")
        ax.legend(loc="upper center", ncol=2, fontsize=7.5, handlelength=1.4,
                  columnspacing=0.8, borderpad=0.3)
    save(fig_g, folder + "gauss_fit_23C.pdf")
    print("  t0 =", ", ".join(f"{a:.4f}+-{b:.4f}" for a, b in zip(t0, u_t0)))


# Figure 5.9: density versus temperature, with the numbers of density.py.
def density():
    v = variables_of(REPO / "Spectroscopy/density.py", "# 3. Grafico")
    T, n, u, alpha = v["T_exp_C"], v["n_exp"], v["n_exp_err"], v["alpha_opt"]
    curve = v["n_curve_th"]
    fig, (a, b) = new_figure(0.98, 3.1, 1, 2)
    a.semilogy(v["T_curve"], curve, "k-", label="Taylor\u2013Langmuir and ideal gas")
    a.semilogy(v["T_curve"], alpha * curve, "--", color=ON,
               label=rf"rescaled, $\alpha = {alpha:.3f}$")
    a.errorbar(T, n, yerr=u, fmt="o", ms=4, capsize=2, color="tab:red",
               label=r"experiment, $n_{\mathrm{mean}} \pm \mathrm{std}$")
    a.axvline(28.85, color="gray", ls=":", label="melting point (302 K)")
    a.set_ylabel(r"Density $n$ (cm$^{-3}$)")
    a.set_ylim(1e9, 5e11)
    a.legend(loc="lower right")
    b.plot(v["T_curve"], alpha * curve / 1e10, "--", color=ON,
           label=rf"rescaled theory, $\alpha = {alpha:.3f}$")
    b.errorbar(T, n / 1e10, yerr=u / 1e10, fmt="o", ms=4, capsize=2, color="tab:red",
               label=r"experiment, $n_{\mathrm{mean}} \pm \mathrm{std}$")
    b.set_ylabel(r"Density $n$ ($10^{10}$ cm$^{-3}$)")
    b.legend(loc="upper left")
    for ax in (a, b):
        ax.set_xlabel(r"Cell temperature ($^\circ$C)")
    save(fig, "spectroscopy/figures/density_vs_temperature.pdf")


if __name__ == "__main__":
    backflash()
    laser_power()
    spectra()
    density()
    spad()
