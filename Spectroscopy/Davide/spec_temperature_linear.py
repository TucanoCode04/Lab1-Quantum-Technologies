"""
Doppler temperature of the Cs D1 line with a LINEAR frequency calibration.

Based on ../spec_analysis_2.py (same data, same baseline, same sub-Doppler fits).
The only change is the time -> frequency calibration:

  original : one 2nd-order polynomial through the 4 Lamb dips (whole scan)
  here     : one LINEAR map per hyperfine pair (F=4 pair and F=3 pair),
             fixed by the two Lamb dips of that pair, whose known spacing is
             the excited-state splitting F'=3 <-> F'=4 = 1167.680 MHz.

Each pair is then fitted with 2 Gaussians on its own frequency axis and
T is computed from each sigma as in the original script.

Run from anywhere:  py -3.13 spec_temperature_linear.py
Figures are saved in Davide/figures/.
"""
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
from scipy import constants

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "oscilloscope_data" / "temp_fixed"
FIG_DIR = HERE / "figures"
FIG_DIR.mkdir(exist_ok=True)

ATOMIC_MASS = 2.2069e-25          # kg, 133Cs
NU0_GHZ = 335116.049              # GHz, D1 centre (Steck)
T_ROOM_C = 23.0                   # cell temperature (deg C)

# ---------------------------------------------------------------------------
# 1. Data, baseline, ln(T)  (identical to spec_analysis_2.py)
# ---------------------------------------------------------------------------
cols = ['seconds', 'dc', 'channel2', 'ac']
sub_23 = pd.read_csv(DATA / 'CSV24_NEW_SUB.csv', skiprows=12, names=cols)
dopp_23 = pd.read_csv(DATA / 'CSV24_NEW.csv', skiprows=12, names=cols)

time_sub = sub_23['seconds'] * 1e3     # ms
time_dopp = dopp_23['seconds'] * 1e3

ramp = lambda t: (t > 250) & (t < 295)  # descending ramp
t_sub = time_sub[ramp(time_sub)].values
t_dopp = time_dopp[ramp(time_dopp)].values
v_sub = sub_23['dc'][ramp(time_sub)].values
v_dopp = dopp_23['dc'][ramp(time_dopp)].values

baseline_mask = lambda x: (((x > 250) & (x < 252.5))
                           | ((x > 261.90) & (x < 283.14))
                           | ((x > 292.2) & (x < 295)))
coeff_sub = np.polyfit(t_sub[baseline_mask(t_sub)], v_sub[baseline_mask(t_sub)], deg=2)
coeff_dop = np.polyfit(t_dopp[baseline_mask(t_dopp)], v_dopp[baseline_mask(t_dopp)], deg=2)
lnT_sub = np.log(v_sub / np.polyval(coeff_sub, t_sub))
lnT_dopp = np.log(v_dopp / np.polyval(coeff_dop, t_dopp))

# ---------------------------------------------------------------------------
# 2. Lamb-dip positions from the sub-Doppler trace  (identical fit)
# ---------------------------------------------------------------------------
def gauss_lorentz_fit(t, c0, A_g, A_l, sigma, gamma, t_0, t_g):
    gauss = -A_g * np.exp(-((t - t_g) ** 2) / (2 * sigma ** 2))
    loren = A_l / (1 + ((t - t_0) ** 2) / gamma ** 2)
    return gauss + loren + c0

transitions = [
    ("F=4 -> F'=3", 251.5, 255.8, 253.75),
    ("F=4 -> F'=4", 256.0, 260.5, 258.2),
    ("F=3 -> F'=3", 283.5, 287.3, 285.27),
    ("F=3 -> F'=4", 287.5, 291.0, 289.2),
]
freq_known = np.array([-4.678596, -3.510916, 4.514035, 5.681715])  # GHz

t0_peaks, u_t0 = [], []
fig1, axs1 = plt.subplots(2, 2, figsize=(10, 7))
for ax, (name, t_min, t_max, t_guess) in zip(axs1.flat, transitions):
    m = (t_sub > t_min) & (t_sub < t_max)
    p0 = [0.0, -np.min(lnT_sub[m]), 0.05, 0.6, 0.12, t_guess, t_guess]
    p, cov = curve_fit(gauss_lorentz_fit, t_sub[m], lnT_sub[m], p0)
    t0_peaks.append(p[5]); u_t0.append(np.sqrt(cov[5, 5]))
    ax.plot(t_sub[m], lnT_sub[m], lw=0.8, label='Data')
    ax.plot(t_sub[m], gauss_lorentz_fit(t_sub[m], *p), lw=1.2, label='Gauss + Lorentz fit')
    ax.axvline(p[5], ls='--', color='green', label=f't0 = {p[5]:.3f} ms')
    ax.set_title(name); ax.set_xlabel('Time (ms)'); ax.set_ylabel('ln(T)')
    ax.legend(fontsize=8)
fig1.suptitle('Sub-Doppler: Lamb-dip positions used for the calibration')
fig1.tight_layout()
fig1.savefig(FIG_DIR / 'fig1_lamb_dips.png', dpi=200)
t0_peaks = np.array(t0_peaks); u_t0 = np.array(u_t0)

# ---------------------------------------------------------------------------
# 3. Calibration: quadratic (original) vs linear per pair (new)
# ---------------------------------------------------------------------------
coeffs_quad = np.polyfit(t0_peaks, freq_known, 2)

pairs = [  # (label, index F'=3, index F'=4, Doppler time window in ms)
    ("F=4 pair", 0, 1, (250.5, 262.0)),
    ("F=3 pair", 2, 3, (282.0, 293.0)),
]
lin = {}  # label -> (slope GHz/ms, intercept GHz)
for label, a, b, _ in pairs:
    slope = (freq_known[b] - freq_known[a]) / (t0_peaks[b] - t0_peaks[a])
    lin[label] = (slope, freq_known[a] - slope * t0_peaks[a])

print("Calibration")
print(f"  quadratic, residuals at the Lamb dips (MHz): "
      f"{np.round((np.polyval(coeffs_quad, t0_peaks) - freq_known) * 1e3, 1)}")
for label, a, b, _ in pairs:
    s, _i = lin[label]
    print(f"  linear {label}: {s * 1e3:.1f} MHz/ms (exact at both dips)")

fig2, ax2 = plt.subplots(figsize=(8, 5))
tt = np.linspace(250, 295, 500)
ax2.plot(t0_peaks, freq_known, 'ko', label='Lamb dips (known frequency)')
ax2.plot(tt, np.polyval(coeffs_quad, tt), 'C1--', label='Quadratic (original)')
for (label, a, b, (lo, hi)), c in zip(pairs, ['C0', 'C2']):
    s, i0 = lin[label]
    tl = np.linspace(lo, hi, 50)
    ax2.plot(tl, s * tl + i0, c, lw=2, label=f'Linear, {label} ({s * 1e3:.0f} MHz/ms)')
ax2.set_xlabel('Time (ms)'); ax2.set_ylabel('Detuning (GHz)')
ax2.set_title('Time -> frequency calibration')
ax2.grid(alpha=0.3); ax2.legend(fontsize=8)
fig2.tight_layout()
fig2.savefig(FIG_DIR / 'fig2_calibration.png', dpi=200)

# ---------------------------------------------------------------------------
# 4. Doppler fit per pair (2 Gaussians) and temperature
# ---------------------------------------------------------------------------
def two_gauss(nu, c, A1, mu1, s1, A2, mu2, s2):
    return (c - A1 * np.exp(-(nu - mu1) ** 2 / (2 * s1 ** 2))
              - A2 * np.exp(-(nu - mu2) ** 2 / (2 * s2 ** 2)))

def temperature_C(sigma_ghz, mu_ghz):
    """Same formula as spec_analysis_2.py: T = sigma_w^2 M c^2 / (k_B w0^2)."""
    sigma_rad = 2 * np.pi * 1e9 * sigma_ghz
    w0 = 2 * np.pi * 1e9 * (mu_ghz + NU0_GHZ)
    return sigma_rad ** 2 * ATOMIC_MASS * constants.c ** 2 / (constants.k * w0 ** 2) - 273.15

sigma_expected = NU0_GHZ * np.sqrt(constants.k * (T_ROOM_C + 273.15)
                                   / (ATOMIC_MASS * constants.c ** 2))  # GHz

results = []  # name, sigma, u_sigma, T, u_T
fig3, axs3 = plt.subplots(2, 2, figsize=(12, 7),
                          gridspec_kw={'height_ratios': [3, 1]}, sharex='col')
for col, (label, a, b, (lo, hi)) in enumerate(pairs):
    s, i0 = lin[label]
    m = (t_dopp > lo) & (t_dopp < hi)
    nu = s * t_dopp[m] + i0
    y = lnT_dopp[m]
    p0 = [0.0, -y.min(), freq_known[a], 0.16, -y.min() / 2, freq_known[b], 0.16]
    p, cov = curve_fit(two_gauss, nu, y, p0)
    err = np.sqrt(np.diag(cov))
    # relative uncertainty of the scale from the two Lamb-dip positions
    rel_cal = np.hypot(u_t0[a], u_t0[b]) / (t0_peaks[b] - t0_peaks[a])
    for k, idx in enumerate((a, b)):
        A, mu, sig = p[1 + 3 * k: 4 + 3 * k]
        sig = abs(sig)
        u_sig = np.hypot(err[3 + 3 * k], rel_cal * sig)   # fit + calibration
        T = temperature_C(sig, mu)
        u_T = 2 * (T + 273.15) * u_sig / sig   # T in K is proportional to sigma^2
        results.append((transitions[idx][0], sig, u_sig, T, u_T, mu))

    fit = two_gauss(nu, *p)
    ax, axr = axs3[0, col], axs3[1, col]
    ax.plot(nu, y, lw=0.6, label='Doppler data ln(T)')
    ax.plot(nu, fit, 'C3', lw=1.2, label='2-Gaussian fit')
    for idx in (a, b):
        ax.axvline(freq_known[idx], ls='--', color='grey', lw=0.8)
    txt = "\n".join(f"{r[0]}: sigma = {r[1] * 1e3:.1f} MHz, T = {r[3]:.0f} C"
                    for r in results[-2:])
    ax.text(0.02, 0.05, txt, transform=ax.transAxes, fontsize=8,
            bbox=dict(fc='white', ec='0.7'))
    ax.set_title(f'{label} (linear calibration {s * 1e3:.0f} MHz/ms)')
    ax.set_ylabel('ln(T)'); ax.grid(alpha=0.3); ax.legend(fontsize=8, loc='upper right')
    axr.plot(nu, y - fit, lw=0.6, color='k')
    axr.axhline(0, color='C3', lw=0.8)
    axr.set_xlabel('Detuning (GHz)'); axr.set_ylabel('Residual'); axr.grid(alpha=0.3)
fig3.suptitle('Doppler spectrum, linear calibration per pair')
fig3.tight_layout()
fig3.savefig(FIG_DIR / 'fig3_doppler_fit_linear.png', dpi=200)

# ---------------------------------------------------------------------------
# 5. Comparison with the original quadratic calibration (4-Gaussian fit)
# ---------------------------------------------------------------------------
def fit_sum_gaussians(nu, *params):
    y = params[0]
    for i in range(4):
        A, mu, sig = params[1 + 3 * i: 4 + 3 * i]
        y = y - A * np.exp(-(nu - mu) ** 2 / (2 * sig ** 2))
    return y

nu_quad = np.polyval(coeffs_quad, t_dopp)
p0q = [0.0, 0.32, -4.678596, 0.16, 0.19, -3.510916, 0.16,
       0.11, 4.514035, 0.16, 0.27, 5.681715, 0.16]
pq, _ = curve_fit(fit_sum_gaussians, nu_quad, lnT_dopp, p0q)
sig_quad = np.abs(pq[3::3]); mu_quad = pq[2::3]
T_quad = temperature_C(sig_quad, mu_quad)

print(f"\nExpected at {T_ROOM_C:.0f} C: sigma = {sigma_expected * 1e3:.1f} MHz "
      f"(FWHM {2.3548 * sigma_expected * 1e3:.0f} MHz)\n")
print(f"{'Transition':12s} | {'quadratic':>20s} | {'linear per pair':>32s}")
print(f"{'':12s} | {'sigma MHz':>9s} {'T (C)':>10s} | {'sigma MHz':>14s} {'T (C)':>17s}")
for r, sq, tq in zip(results, sig_quad, T_quad):
    print(f"{r[0]:12s} | {sq * 1e3:9.1f} {tq:10.0f} | "
          f"{r[1] * 1e3:7.1f} +- {r[2] * 1e3:4.1f} {r[3]:9.0f} +- {r[4]:4.0f}")

T_lin = np.array([r[3] for r in results])
sig_lin = np.array([r[1] for r in results])
print("\n(+- per line = fit + Lamb-dip position only. The spread between the lines")
print(" is much larger, so the mean is quoted with the scatter std/sqrt(n).)")
print(f"Linear, mean of the 4 lines : sigma = {sig_lin.mean() * 1e3:.1f} +- "
      f"{sig_lin.std(ddof=1) / 2 * 1e3:.1f} MHz,  T = {T_lin.mean():.0f} +- "
      f"{T_lin.std(ddof=1) / 2:.0f} C")
print(f"Linear, F=3 pair only       : sigma = {sig_lin[2:].mean() * 1e3:.1f} MHz,  "
      f"T = {T_lin[2:].mean():.0f} C")
print(f"Quadratic, mean of 4 lines  : sigma = {sig_quad.mean() * 1e3:.1f} MHz,  "
      f"T = {T_quad.mean():.0f} C")

# Bar chart quadratic vs linear
fig4, ax4 = plt.subplots(figsize=(8, 5))
x = np.arange(4)
ax4.bar(x - 0.2, sig_quad * 1e3, 0.4, label='Quadratic (original)', color='C1')
ax4.bar(x + 0.2, [r[1] * 1e3 for r in results], 0.4,
        yerr=[r[2] * 1e3 for r in results], capsize=3, label='Linear per pair', color='C0')
ax4.axhline(sigma_expected * 1e3, color='k', ls='--',
            label=f'Expected at {T_ROOM_C:.0f} C ({sigma_expected * 1e3:.0f} MHz)')
ax4.set_xticks(x, [t[0] for t in transitions])
ax4.set_ylabel('Doppler sigma (MHz)'); ax4.set_ylim(140, 180)
sec = ax4.secondary_yaxis('right', functions=(
    lambda s: (s * 1e-3 / NU0_GHZ) ** 2 * ATOMIC_MASS * constants.c ** 2 / constants.k - 273.15,
    lambda T: NU0_GHZ * 1e3 * np.sqrt(constants.k * (np.asarray(T) + 273.15)
                                      / (ATOMIC_MASS * constants.c ** 2))))
sec.set_ylabel('Temperature (C)')
ax4.set_title('Doppler width and temperature: quadratic vs linear calibration')
ax4.legend(fontsize=8, loc='upper left'); ax4.grid(alpha=0.3, axis='y')
fig4.tight_layout()
fig4.savefig(FIG_DIR / 'fig4_sigma_T_comparison.png', dpi=200)

plt.show()
