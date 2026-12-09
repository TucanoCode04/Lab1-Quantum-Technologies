# Why the Doppler temperature comes out ~100 °C instead of 23 °C

Notes on `spec_analysis_2.py` (Doppler fit of the Cs D1 line, data in
`oscilloscope_data/temp_fixed/CSV24_NEW*.csv`).

## Short version

- **The temperature formula in the script is correct**, and so are the units.
- The problem is the **fitted Doppler width σ**, which is 5–15 % too large.
- Temperature goes as **T ∝ σ²**, so a width only 12 % too large turns
  23 °C into 100 °C.
- Three causes: (1) the frequency calibration, (2) the scan not being linear at
  the start of the ramp, (3) fitting a pure Gaussian instead of a Voigt.
- With a per-pair calibration and a Voigt fit, the F=3 pair gives
  **σ = 151 MHz → T ≈ 19 °C**, consistent with 23 °C.

## 1. The formula is fine

From the Doppler width (handout Eq. 10):

$$\sigma_\omega = \omega_0\sqrt{\frac{k_BT}{Mc^2}} \quad\Longrightarrow\quad T = \frac{\sigma_\omega^2\,M c^2}{k_B\,\omega_0^2}$$

In the script (line ~173):

```python
t_i = (sigma_rad**2)*atomic_mass*(constants.c**2) / (constants.k * (mu*2*np.pi*1e9)**2) - 273.15
```

- `sigma_rad = 2π·10⁹·σ[GHz]` → angular frequency ✓
- `mu + 335116.049` GHz → absolute frequency ν₀ ≈ 335.116 THz ✓
- `atomic_mass = 2.2069e-25 kg` (¹³³Cs) ✓
- `- 273.15` → °C ✓

## 2. Why T is so sensitive

Expected Doppler width (standard deviation, in Hz) for Cs D1:

$$\sigma_\nu = \nu_0\sqrt{\frac{k_BT}{Mc^2}}$$

| | σ | T |
|---|---|---|
| Cs at 23 °C (theory) | **152.2 MHz** | 23 °C |
| Our fits (current script) | 159–174 MHz | 48–116 °C |
| Cs at 100 °C (theory) | 170.8 MHz | 100 °C |

Because T ∝ σ², **every relative error on σ is doubled on T** (in kelvin):
- σ 4 % too large → T 8 % too large (≈ +25 K)
- σ 12 % too large → T 25 % too large (≈ +75 K → ≈ 100 °C)

To get T within ±10 K, σ must be right to about ±1.7 %, i.e. ±2.5 MHz on 152 MHz.

## 3. What makes σ too large

Results of running the current script:

| Transition | σ (fit) | T |
|---|---|---|
| F=4 → F'=3 | 171.6 MHz | 103 °C |
| F=4 → F'=4 | 158.5 MHz | 48 °C |
| F=3 → F'=3 | 174.4 MHz | 116 °C |
| F=3 → F'=4 | 172.7 MHz | 108 °C |

### Cause 1 — frequency calibration (main issue)

The script fits a 2nd-order polynomial through the 4 Lamb-dip centres
(`coeffs_nu = np.polyfit(t0_peaks, freq_known, 2)`). With 4 points and 3
parameters it cannot pass through all of them: the residuals are

| Lamb dip | residual |
|---|---|
| F=4 → F'=3 | −18 MHz |
| F=4 → F'=4 | +25 MHz |
| F=3 → F'=3 | −28 MHz |
| F=3 → F'=4 | +22 MHz |

So inside each pair the 1167.7 MHz spacing comes out ≈ 43–50 MHz too large,
i.e. the frequency scale is **≈ 4 % too large** → every σ is ≈ 4 % too large
→ T ≈ +25 K.

The scan really is non-linear: the local scale is 263 MHz/ms for the F=4 pair
and 302 MHz/ms for the F=3 pair (15 % different), and a single quadratic over
the whole 10 GHz does not follow it closely enough.

**Fix:** calibrate **each pair separately and linearly**, using its own
excited-state splitting of **1167.68 MHz** (F'=3 ↔ F'=4, Fig. 4 of the handout):

```
scale_pair = 1167.68 MHz / (t0[F'=4] − t0[F'=3])     # MHz per ms
ν − ν[F'=3] = (t − t0[F'=3]) × scale_pair
```

This is exact at both Lamb dips of the pair, and the Doppler line only spans
about ±0.5 GHz around them. Alternative: use the Michelson-interferometer
fringes to linearise the scan (slides p.43–44).

### Cause 2 — the scan is not linear at the start of the ramp

Even with the per-pair calibration, the two lines of the F=4 pair disagree:
F=4 → F'=3 gives σ = 169 MHz, F=4 → F'=4 gives 154 MHz. They should be the
same (same atoms, same temperature).

F=4 → F'=3 is at t ≈ 253.7 ms, only ≈ 3.7 ms after the ramp starts (≈ 250 ms).
Right after the turning point the laser frequency is not yet sweeping linearly,
so that line gets stretched.

**Fix:** do not use the width of F=4 → F'=3 (or give it a large uncertainty),
or next time shift/enlarge the scan so that all four lines sit away from the
ends of the ramp.

### Cause 3 — pure Gaussian is the wrong line shape

The Lamb dips in the sub-Doppler fit have a half-width γ ≈ 28–33 MHz, i.e.
**≈ 60 MHz FWHM**, versus a natural linewidth of 4.6 MHz. So the line is
strongly broadened by something other than Doppler (probe/pump power
broadening, laser linewidth, residual angle between pump and probe, possibly
optical pumping).

The homogeneous part of that broadening (Lorentzian) is convolved with the
Doppler Gaussian. A pure Gaussian fit absorbs it into σ, which comes out too
large.

**Fix:** fit a **Voigt profile** (Gaussian ⊗ Lorentzian), with a free
Lorentzian width, so the extra broadening goes into the Lorentzian and σ keeps
only the Doppler part:

```python
from scipy.special import voigt_profile   # voigt_profile(x, sigma, gamma)
```

## 4. Results with the fixes

Per-pair linear calibration (cause 1), and Gaussian vs Voigt (cause 3):

| Pair | Fit | σ | Lorentz HWHM | T |
|---|---|---|---|---|
| F=4 (lines 1–2) | Gaussian | 169.3 / 154.2 MHz | – | 94 / 31 °C |
| F=4 (lines 1–2) | Voigt | 160.0 MHz | 12.9 MHz | 54 °C (still affected by cause 2) |
| F=3 (lines 3–4) | Gaussian | 162.1 / 161.6 MHz | – | 63 / 61 °C |
| **F=3 (lines 3–4)** | **Voigt** | **151.1 MHz** | 21.2 MHz | **19 °C** ✓ |

The F=3 pair, which sits in the middle of the ramp, gives **T ≈ 19 °C**,
consistent with the 23 °C of the cell.

## 5. Suggestions for the report

- **Compare the width, not only the temperature.** The handout asks to compare
  the measured Doppler width with σ_D = √(k_BT/Mc²)·ω_ge. In σ the result is
  151–160 MHz vs 152 MHz expected (0–5 % off), which is honest and reasonable;
  in T the same data looks alarming because T ∝ σ² doubles every error.
- If you quote T, give its uncertainty: u(T)/T = 2·u(σ)/σ.
- Watch ω vs ν: the handout formula uses angular frequencies (σ_ω = 2π·σ_ν).
  The script does this correctly; keep it that way if you rewrite it.
- Mention the three effects above as the reasons for any residual discrepancy:
  scan non-linearity, calibration, and homogeneous broadening of the line.

## 6. How the numbers above were obtained

All values come from the current data and script (`spec_analysis_2.py`), run
unchanged, plus a re-fit of `lnT_dopp`:

1. For each pair, scale = 1167.68 MHz / (t0[F'=4] − t0[F'=3]) from the Lamb-dip
   centres `t0_peaks` of the script.
2. Doppler data of that pair (t = 250.5–262 ms for F=4, 282–293 ms for F=3)
   converted to MHz with that scale.
3. Fit with two Gaussians (free σ each), and with two Voigts sharing σ and the
   Lorentzian γ.
4. T = (σ/ν₀)²·Mc²/k_B − 273.15, with ν₀ = 335.116 THz, M = 2.2069×10⁻²⁵ kg.
