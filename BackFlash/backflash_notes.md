# Backflash (SP-OTDR) — analysis notes

What we understood from the data in `BackFlash/`, which numbers we already have,
and what is still missing for the final report.

## 1. Folder layout

```
BackFlash/
├── DUT_ON/                    DUT biased (avalanches happen)
│   ├── DUT/01…12.txt              histogram of the DUT's own detections
│   └── Output/01…12.txt           histogram of the reference SPAD (backward light)
├── DUT_OFF/                   DUT not biased (no avalanches)
│   ├── DUT/01…12.txt              all zeros (DUT off)
│   └── Output/01…12.txt
├── WITH_Isolator/DUT_ON/      DUT biased, optical isolator in front of the DUT
│   ├── DUT/01.txt
│   └── Output/01.txt
├── Histogram_2026-11-18_123125.txt   internal-reflection check (see §4)
├── backflash_common.py        constants, loaders, N_bf calculation
├── backflash_plots.py         figures 1–6 and 8
├── backflash_PL.py            P_L with uncertainties and figure 7
└── figures/                   output of the scripts
```

- **DUT** = the SPAD under test. **Output** = the reference SPAD behind the
  optical circulator, which only sees light travelling *back* from the DUT.
- **01…12** are 12 repeated acquisitions of the same measurement (Type A statistics).
  Totals are consistent: about 113–115 k DUT counts per file.

## 2. File format

- `DUT/` and `Output/` files: **one line of 1206 tab-separated integers**, the
  counts in each time bin. No header, no time column.
- `Histogram_*.txt`: two columns with a header, `"Time (ps)"` and
  `"Counts per bin"`, 1000 rows, Windows line endings.
- **Bin width: 100 ps for every file** → bin *i* = *i* × 0.1 ns, 1206 bins = 120.6 ns.
  The `Histogram_*.txt` time axis lines up exactly with the 1206-bin files
  (same reflection peak at bins 917–920), which confirms the 100 ps.

### Measurement parameters

| Parameter | Value |
|---|---|
| Laser repetition rate | 1 MHz → one pulse every **1 µs** |
| Acquisition time per file | 10 s → ≈ 10⁷ laser pulses per file |
| Laser attenuation (VOA) | 57 dB (factor 10⁻⁵·⁷ ≈ 2.0×10⁻⁶) |
| Histogram bin width | 100 ps |
| Number of bins | 1206 → window of **120.6 ns** after each pulse |
| Repeats | 12 (DUT ON), 12 (DUT OFF), 1 (isolator) |

With 10 s per file, the DUT counts **recorded in the histogram** arrive at
**≈ 11.4 kcounts/s** (11.30–11.52 k per acquisition), i.e. **1 count every ~88
pulses**; photon-induced clicks alone are 1 every ~90 pulses. The backflash
detected at the reference is ≈ 19 counts/s. (Calculations in §9.)

A 1 µs period (1 MHz) is normal for this kind of measurement: typical values are
100 ns – 1 µs (1–10 MHz). The period must leave room for all the echoes of one
pulse to arrive before the next one, and for the SPAD dead time. (Commercial QKD
systems run much faster, ~100 MHz to a few GHz.)

### How the histogram is built (why 1206 bins and not 10 s / 100 ps)

The histogram is **not a timeline of the 10 s acquisition**. It is a
**time-correlation histogram**: it records *how long after each laser pulse*
each detection happens.

1. Every laser pulse sends a **trigger** that resets the time tagger's clock to 0.
2. When the detector clicks, the time tagger measures the delay since the
   **last trigger** (e.g. 92.5 ns) and adds +1 to that bin (bin 925).
3. At the next pulse the clock resets to 0 and the counts are **added on top of
   the same 1206 bins**.

With 1 MHz, after every pulse:

```
pulse                                                          next pulse
  |<--- 0-120.6 ns: recorded in 1206 bins --->|<--- ~879 ns: ignored --->|
  0                                         120.6 ns                   1000 ns
```

- **0 → 120.6 ns**: each detection goes into its 100 ps bin.
- **120.6 ns → 1 µs**: detections fall outside the histogram range and are
  **discarded** — nothing is interpolated or reconstructed.
- After 10 s, ≈ 10⁷ pulses are **summed onto the same 120.6 ns window**: every
  bin is a real count, accumulated over all pulses.

The discarded ~879 ns contain only background (dark counts), because all the
features of interest — DUT clicks (~64 ns), chip reflection (~91.8 ns),
backflash (~92.5 ns) — fall inside the first 120.6 ns. So nothing useful is lost.

The two numbers do different jobs:

| Quantity | What it sets |
|---|---|
| 100 ps × 1206 bins = 120.6 ns | **How far after each pulse** we look (time window) |
| 10 s acquisition | **How many pulses** are accumulated (statistics) |

10 s / 100 ps = 10¹¹ bins would be the full timeline: each bin would hold 0 or
1 count and no structure would be visible. Folding all pulses onto one window is
what turns the reflection and the backflash into **peaks**: they always occur at
the same delay after the pulse, while dark counts fall at random delays and
spread evenly over all bins.

### Time zero

Pressing *start* in the software only begins the **accumulation** (the 10 s).
The time axis of the histogram is measured from the **laser trigger of each
pulse**. Proof: the reflection is a sharp peak at the same bin in every file. If
time were counted from the button press, the peak would be smeared over the
whole range.

## 3. What the histograms show (sums of the 12 acquisitions)

| Bins (time) | DUT_ON / DUT | DUT_ON / Output | DUT_OFF / Output | Meaning |
|---|---|---|---|---|
| 638–644 (≈ 64 ns) | ≈ 1.3 M, peak at 640–641 | ≈ 5/bin | ≈ 5/bin | DUT avalanches |
| 917–920 (≈ 91.8 ns) | – | 823, 3321, 2854, 795 | 578, 2250, 2029, 514 | **Internal reflection** (present with DUT OFF too) |
| 922–931 (≈ 92.2–93.2 ns) | – | 141 … 410 … 105 | ≈ 6/bin | **Backflash** (only with DUT ON) |
| elsewhere | – | ≈ 5/bin | ≈ 5/bin | Background: dark counts of the reference SPAD (≈ 0.42 counts/bin per acquisition) |

- **Reflection** (~91.8 ns): narrow (~3 bins), laser light reflected inside the
  DUT package. It is there whether or not the DUT is biased.
- **Backflash** (peak ~92.5 ns): ~0.7 ns **after** the reflection and **wider**
  (~10 bins). Exists only when the DUT avalanches.
- **With the isolator**: the Output histogram is flat (498 counts in total,
  ≤ 4 per bin, no peaks). The isolator blocks **both** the reflection and the
  backflash → it works as a countermeasure.
- The DUT click peak is at 64.0 ns without the isolator and at 74.6 ns with it:
  the isolator adds fiber, so all delays change. A 10.6 ns shift corresponds to
  about 2.2 m of extra fiber one-way (≈ two ~1 m isolator pigtails) — plausible,
  check the isolator model if you want to state it.

## 4. The 1 m internal fiber and the two reflections

The DUT package contains a **1 m fiber** between its input connector and the chip.
Light reflected at the far end (the chip) travels 2 m more than light reflected at
the input connector:

$$\Delta t = \frac{2Ln}{c} = \frac{2 \times 1\,\text{m} \times 1.468}{2.998\times10^8\,\text{m/s}} = 9.79\ \text{ns}$$

`Histogram_2026-11-18_123125.txt` shows exactly this: two peaks at **81.9 ns**
(input connector) and **91.9 ns** (chip end of the internal fiber), **10.0 ns apart**.
That agrees with 9.79 ns within the 100 ps bin (10.0 ns ↔ 1.02 m).

Consequences:
- In the ON/OFF data **only the chip reflection** (bin ~918) is visible; the
  connector peak (bin ~819) is absent, so it was suppressed for the real
  measurement (check the logbook for how).
- The **backflash is emitted at the chip**, the same place as that reflection.
  Its extra ~0.7 ns delay is not distance: it is the time the avalanche needs
  to build up and emit light after the photon arrives.
- The chip-reflection peak is **~45 % higher with the DUT ON** (3321 vs 2250 at
  bin 918) while the background is the same. The reflection and backflash come
  from the same spot, so the **leading edge of the backflash overlaps the
  reflection** (excess already visible at bins 920–922). Possibly the biased chip
  also reflects differently.

## 5. Information leakage

$$P_L=\frac{N_{bf}}{N_{DUT}\,\eta_{CH}\,\eta_{OTDR}}$$

| Quantity | How we get it | Value |
|---|---|---|
| N_DUT | sum of each `DUT_ON/DUT` file | ≈ 113–115 k per acquisition (1 365 278 in total) |
| N_bf | counts in the backflash window of `DUT_ON/Output` (bins 922–933, 92.2–93.4 ns) minus background (mean of bins 100–800 × 12 bins) | 167–206 per acquisition, ± ≈ 14 (Poisson); 2231 ± 48 in total |
| η_CH | power after / before the DUT → reference path | **0.734 ± 0.003** (1.34 dB loss) |
| η_OTDR | efficiency of the reference SPAD | **0.196 ± 0.004** |

### Uncertainty scheme (as the professor asked)

1. **Type A on every point.** Each acquisition i gets its own P_L,i with the
   Poisson uncertainty of *its* counts (these change from run to run):
   u(P_L,i)/P_L,i = √[(u(N_bf,i)/N_bf,i)² + 1/N_DUT,i]  (≈ 7 %, almost all from N_bf).
2. **Statistical fit.** A constant is fitted to the 12 points (weighted mean,
   weights 1/u_i²) → P_L and u_A. χ²/dof checks that the error bars explain the scatter.
3. **Type B added once at the end.** η_CH and η_OTDR are the *same number for all
   12 runs* (a common scale factor): they cannot average out, so they are not in
   the fit. u_tot = √(u_A² + u_B²).

$$\boxed{P_L = (1.130 \pm 0.034)\times10^{-2}\ \text{backflash photons per avalanche}}$$

| Contribution | Value | Relative |
|---|---|---|
| Type A (fit of a constant to the 12 points) | 2.45×10⁻⁴ | 2.2 % |
| (cross-check: spread s/√12) | 2.48×10⁻⁴ | 2.2 % |
| Type B: η_CH (0.0034/0.734) | – | 0.46 % |
| Type B: η_OTDR (0.004/0.196) | – | 2.04 % |
| Type B combined | 2.36×10⁻⁴ | 2.1 % |
| **Total** √(A² + B²) | **3.4×10⁻⁴** | **3.0 %** |

χ²/dof = 1.01: the scatter of the 12 acquisitions is fully explained by counting
statistics (N_bf ≈ 186 per acquisition → √186/186 = 7.4 %, measured spread 7.4 %).

The weighted mean (1.130) is slightly lower than the plain mean (1.136): with
Poisson errors a lower count has a smaller error bar, so it weighs a bit more.
The difference is 0.2 σ.

In words: about **1 avalanche in 88** sends a backflash photon back into the fiber,
which an ideal Eve at Bob's input could collect.

**Pattern in the 12 values:** acquisitions 5–7 are all high and 8–11 all low
(lag-1 autocorrelation 0.43, ~2 % probability by chance). It may be a small
drift of the setup, but with 12 points and χ²/dof = 1.01 it is not significant.
N_DUT drops steadily by ≈ 1.8 % over the 12 runs (laser power drift), which
cancels in P_L. The timing is stable (peaks move by ±10 ps, 0.1 bin).

### η_CH data (mW)

| Before | After | Ratio |
|---|---|---|
| 1.476 | 1.099 | 0.7446 |
| 1.490 | 1.081 | 0.7255 |
| 1.473 | 1.086 | 0.7373 |
| 1.473 | 1.081 | 0.7339 |
| 1.484 | 1.081 | 0.7284 |

How η_CH is calculated (in `backflash_common.py`: `P_BEFORE_MW`, `P_AFTER_MW`, `ETA_CH`):

1. **Transmission of each pair:** η_i = P_after / P_before (the five ratios above).
2. **Mean:** η_CH = (1/5) Σ η_i = **0.7339**.
3. **Uncertainty (Type A):** standard deviation
   s = √[ Σ(η_i − η_CH)² / (5 − 1) ] = 0.0075, and uncertainty of the mean
   u = s / √5 = **0.0034**.

**Result: η_CH = 0.734 ± 0.003**, i.e. a loss of −10·log₁₀(0.734) = **1.34 dB**.

If the same power meter was
used before and after, its calibration largely cancels in the ratio; if two meters
were used, add their calibration uncertainties (Type B). The path must be the
**backward** one, DUT port → reference SPAD, because that is the path the
backflash travels.

### The two analysis choices (discuss them in the report)

**Choice 1 — where the backflash window starts (bin 922, 92.2 ns).**
The window starts where the DUT-OFF reflection has dropped back to background,
so it contains no reflected laser light. The price: the backflash counts hidden
**under** the reflection peak (bins 916–921) are not counted. There, ON − OFF is
+2519 counts, more than the 2231 in the window. If all of that excess were
backflash, N_bf and P_L would roughly double:

| Window | N_bf (sum of 12) | P_L |
|---|---|---|
| Bins 922–933 (used) — **lower bound** | 2231 ± 48 | 1.13×10⁻² |
| Bins 916–933, ON − OFF — **upper bound** | ≈ 4750 | ≈ 2.4×10⁻² |

This is the **largest systematic effect** of the analysis, much larger than the
3 % statistical + calibration uncertainty. Quote P_L as a lower bound and give
the upper bound in the discussion.

**But the upper bound is probably an overestimate.** Bin by bin, ON / OFF under
the reflection is constant (bins 917–920: 1.42, 1.48, 1.41, 1.55): the excess
has exactly the **shape of the reflection**, so it is mostly the same reflection
≈ 46 % stronger in the ON run (laser power / attenuation / fiber reconnection
between the ON and OFF runs, or the chip reflecting differently when biased), not
hidden backflash (which has its own shape, ≈ 0.7 ns later). This is also why the
reflection is still visible in fig 5.

**Update — it is a drift of the OFF run, not a stronger ON reflection.** Per
acquisition, reflection counts (bins 916–921): ON = 615, 698, 662, 681, 668, 687,
680, 634, 674, 697, 651, 680 (stable); OFF = 625, 554, 464, 468, 442, 414, 430,
438, 427, 414, 429, 403 (falls by ≈ 35 %). Totals 8027 vs 5508 (ratio 1.457, same
for sums and means since both sets have 12 files). Against the first OFF
acquisition the excess is 669 − 625 = 44 ± 26 per acquisition, compatible with 0. Effect on the window: the reflection tail
puts at most ≈ 18 extra counts into bin 922, ≈ 0.8 % of N_bf (small systematic).

**Choice 2 — what counts as N_DUT.**
N_DUT = all counts in the DUT histogram, i.e. photon-induced clicks **plus dark
counts**, following "total amount of valid detections registered by the DUT"
(slide 27). Dark counts (≈ 30 counts/bin outside the peak, sum of 12) are
**2.6 %** of the total. Counting only the photon peak (bins 630–650, 97.4 % of the
counts) would raise P_L by 2.6 %, to ≈ 1.17×10⁻². Small compared with choice 1,
but comparable to the quoted uncertainty, so state it.

An argument for the peak-only version: a dark-count avalanche happens at a
random time, so its backflash also lands at a random time and ends up in the
flat background, which we subtract. Only the photon-triggered avalanches (the
peak) put their backflash into the window, so N_DUT = peak counts is the more
consistent normalisation. Either way, say which one you use.

### Other remarks

- **Background** from the flat region of the same file (bins 100–800) rather than
  from DUT_OFF: same value within 2 % (0.415 vs 0.407 counts/bin/acq), and it
  uses the same acquisition.
- **Dark counts with the laser off** (lab log, `elaborate.txt`): DUT 2.7×10³ /s,
  REF 400 /s. They are **not needed** for N_bf (the background is taken from the
  histogram itself, same run and conditions), but they are a good **consistency
  check** for the report. A rate R gives R × (f × Δ) × t_acq = R × 10⁻³ counts per
  bin per acquisition, so:

  | Detector | From histograms | Laser off (display) |
  |---|---|---|
  | REF | 0.415 counts/bin/acq → **415 /s** | **400 /s** |
  | DUT | 2.47 counts/bin/acq → **2.5 k/s** | **2.7 k/s** |

  The DUT value from the histogram includes afterpulsing and was taken on a
  different run, so a few % difference is expected.
- **Attenuation: 57 dB** (confirmed). The lab log says 60 dB: that is wrong / an
  earlier setting.

## 6. Plots

All figures are in `BackFlash/figures/`. Time axis in ns from the laser trigger;
log y-axis unless stated.

| # | File | What it shows | Status |
|---|---|---|---|
| 1 | `fig1_output_DUT_ON.png` | Reference SPAD, DUT ON, sum of 12: background, chip reflection, backflash | done |
| 2 | `fig2_output_DUT_OFF.png` | Reference SPAD, DUT OFF, sum of 12: only background + reflection | done |
| 3 | `fig3_output_isolator.png` | Reference SPAD with the isolator (linear y): flat, no peaks | done |
| 4 | `fig4_overlay.png` | ON vs OFF vs isolator per acquisition: full range + zoom 90.5–94.5 ns with reflection and backflash window shaded | done |
| 5 | `fig5_difference_ON_OFF.png` | ON − OFF (linear y, error bars √(ON+OFF)), reflection region and backflash window shaded, N_bf in the title — shows how N_bf is obtained | done |
| 6 | `fig6_internal_reflection.png` | `Histogram_*.txt`: connector (81.9 ns) and chip (91.9 ns) reflections, Δt = 10.0 ns vs 9.79 ns expected for 1 m | done |
| 7 | `fig7_PL_per_acquisition.png` | P_L for each acquisition (± Type A), fitted constant, dark band ± u_A, light band ± u_tot (A+B) | done |
| 1b | `fig1b_output_DUT_ON_mean.png` | as 1 but mean per 10 s acquisition, band = standard error of the mean of the 12 repeats; background in counts/s | done |
| 2b | `fig2b_output_DUT_OFF_mean.png` | as 2, mean per acquisition | done |
| 5b | `fig5b_difference_mean.png` | as 5, per acquisition (mean ON − mean OFF, error bars from the SEM) | done |

Sum or mean: same shape, only the y scale changes (÷ 12). The sum keeps integer
counts (Poisson error = √N) and fills the log plot better; the mean is "per
acquisition" and is needed when comparing sets with a different number of files
(figs 4 and 8: isolator has 1 file).
| 8 | `fig8_DUT_clicks.png` | DUT's own detection histogram, with and without the isolator (64.0 ns vs 74.6 ns) | done |

## 7. How to run

From the repo root (needs `numpy` and `matplotlib`):

```
python BackFlash/backflash_plots.py   # figures 1-6, 8 + summary
python BackFlash/backflash_PL.py      # table of N_bf, N_DUT, P_L with uncertainties + fig 7
```

On this PC the Anaconda base Python has a broken matplotlib (built for NumPy 1.x,
NumPy 2 installed); `py -3.13` works.

All constants (η_CH data, η_OTDR, acquisition settings) and the analysis windows
(backflash, reflection, background) are defined in `backflash_common.py`.

## 8. Still to find out

1. Whether η_CH was measured on the **backward** path (DUT port → reference).
2. How the input-connector reflection was suppressed in the ON/OFF runs.
3. Optional: the isolator model, to confirm the 10.6 ns extra delay.
4. **Where does "0.2 photons per pulse" (lab log) come from?** It is not
   derived from "11.4 k": that is the DUT **click rate** (113 773 clicks / 10 s),
   not a power. To check μ we need ONE of these:
   - **(a) the laser power** measured with the power meter **at the VOA input**
     (or right before the DUT), plus **which point** it was measured at and any
     loss between there and the DUT (circulator, connectors). Then
     μ = P_DUT / (E_ph × f), with E_ph = hc/λ = 1.28×10⁻¹⁹ J, f = 1 MHz and
     P_DUT = P_in × 10^(−57/10). μ = 0.2 would need P_DUT = 25.6 fW, i.e.
     P_in ≈ 12.8 nW before 57 dB.
   - **(b) the DUT detection efficiency η_DUT** (datasheet or the setting on the
     detector). The DUT clicks on p = 110.8 k photon clicks / 10⁷ pulses = 0.0111
     of the pulses, and p = 1 − e^(−μ η_DUT), so μ = −ln(1 − p) / η_DUT
     ≈ 0.0111 / η_DUT. μ = 0.2 would need η_DUT ≈ 5.6 %.
   - **From the lab notebook:** laser power measured with the power meter =
     **5.97 nW** (before the VOA). With 57 dB: P_DUT = 5.97 nW × 10⁻⁵·⁷ = 11.9 fW →
     **μ = 11.9 fW / (1.28×10⁻¹⁹ J × 10⁶ /s) ≈ 0.093 photons per pulse**, which
     gives η_DUT ≈ 0.0111 / 0.093 ≈ 12 % (ignoring circulator/filter losses and
     dead time). μ = 0.2 would need 53.7 dB. So the "0.2" in the log is probably a
     target value / estimate, not what we had at 57 dB. The 5.97 nW was measured **before the
     VOA** (confirmed).
   - **Open inconsistency:** the notebook says the DUT has **80 % efficiency**.
     With μ = 0.093 that predicts 1 − e^(−0.093×0.8) = 7.2 % clicks per pulse
     ≈ 72 kcounts/s, but we recorded 11.4 kcounts/s (6× fewer). Possible reasons:
     (1) dead time: a free-running SPAD is blind after each click; ≈ 70 µs of dead
     time would explain the factor 6 (ID Qube allows up to 80 µs — check the
     setting); (2) ≈ 8 dB of extra loss between VOA and DUT (filter, circulator,
     connectors) — unlikely to be that much; (3) 80 % may not be the DUT's value
     (free-running InGaAs SPADs reach ~35 %; 80 % is typical of SNSPDs).
     Do not quote 80 % in the report before this is clear.

**Notebook page with the three histogram settings (10 s each):**

| Setting | Ch 2 (DUT) total | Ch 3 (reference) total | Meaning |
|---|---|---|---|
| large bin width ("10 µs") | 138 783 | 5 130 | window longer than the 1 µs period → **all** clicks: 13.9 kcounts/s and 513 counts/s (= the "14 k" and "500" in the notebook) |
| "1 µs" | 118 311 | 115 (?) | unclear, ch 3 value probably mis-written |
| 100 ps × 1206 bins (the one we used) | 118 31x | 1 324 | only the 120.6 ns window after each pulse |

Check against our data: in-window totals per acquisition are DUT 113 773 and
reference 1 355 (range 1248–1422), matching the 100 ps row. Adding the dark
counts that fall in the discarded 879 ns (rate × 0.879 × 10 s) predicts the full
totals: DUT 113 773 + 2470 × 0.879 × 10 = **135 500** (notebook 138 783) and
reference 1 355 + 415 × 0.879 × 10 = **5 000** (notebook 5 130). So the window
loses only dark counts, as expected; nothing correlated with the pulse is cut.
The "10 µs" is the bin width, not the dead time, so the dead time is still
unknown (a 10 µs dead time would only bring 13.9 k to ≈ 16 k true counts/s,
not the 72 k expected for 80 % efficiency).

**Setup from the notebook (photos in `figures/Notebook/`):** laser (Hamamatsu
PLP-10, C10196 + M10306, 1550 nm) → isolator → VOA (OZ Optics, 57 dB) → filter
(1550 nm) → circulator port 1; port 2 → DUT; port 3 → reference SPAD ("Output").
Isolator measurement: fiber isolator between circulator port 2 and the DUT.
Detectors: IDQ free-running mode SPDs. Time tagger: Swabian Instruments.
Power meter: Thorlabs PM60. Time-tagger channels: 1 = laser, 2 = DUT, 3 = reference.

## 9. All calculations, step by step

Constants: c = 2.998×10⁸ m/s, fiber index n = 1.468 (SMF-28, 1550 nm),
bin width Δ = 100 ps, 12 acquisitions of t_acq = 10 s, repetition rate f = 1 MHz.
"Sum of 12" = all 12 files added bin by bin; "per acq" = sum of 12 / 12.

### 9.1 Time axis and acquisition

| Calculation | Formula | Result |
|---|---|---|
| Time of bin i | t = i × Δ | bin 918 → 91.8 ns, bin 925 → 92.5 ns |
| Histogram window | 1206 × 100 ps | 120.6 ns |
| Pulse period | T = 1/f = 1/10⁶ Hz | 1 µs |
| Pulses per file | f × t_acq = 10⁶ × 10 | 10⁷ |
| Fraction of each period recorded | 120.6 ns / 1 µs | 12.06 % |
| Attenuation factor | 10^(−57/10) | 2.0×10⁻⁶ |

### 9.2 Count rates

| Calculation | Formula | Result |
|---|---|---|
| Recorded DUT rate | N_DUT,acq / t_acq = 113 773 / 10 s | 11.4 kcounts/s |
| DUT counts per pulse | 113 773 / 10⁷ | 1.14×10⁻² (1 in 88) |
| Photon clicks per pulse (peak, bins 630–650) | 110 836 / 10⁷ | 1.11×10⁻² (1 in 90) |
| DUT background per bin | mean of bins outside the peak, per acq | 2.47 counts/bin |
| DUT background rate | 2.47 / (10⁷ pulses × 100 ps) | ≈ 2.5 kcounts/s (dark counts + afterpulsing) |
| Reference background per bin | mean of bins 100–800, per acq | 0.415 (ON), 0.407 (OFF) |
| Reference dark-count rate | 0.415 / (10⁷ × 100 ps) | ≈ 415 counts/s |
| Backflash detected | N_bf,acq / t_acq = 185.9 / 10 s | 18.6 counts/s |
| Backflash emitted at the DUT | 18.6 / (η_CH × η_OTDR) = 18.6 / (0.734 × 0.196) | ≈ 129 photons/s |

The background rate is "counts per bin ÷ time covered by that bin". Each bin is
looked at once per pulse for 100 ps, so over 10⁷ pulses it covers
10⁷ × 100 ps = 1 ms of real time.

### 9.3 Fiber lengths from delays

Light reflected at distance L travels there **and back**: Δt = 2Ln/c, so
L = cΔt / (2n).

| Calculation | Formula | Result |
|---|---|---|
| Expected delay, 1 m internal fiber | 2 × 1 × 1.468 / 2.998×10⁸ | 9.79 ns |
| Measured delay (Histogram file) | 91.9 − 81.9 ns | 10.0 ns |
| Fiber length from measured delay | 2.998×10⁸ × 10.0×10⁻⁹ / (2 × 1.468) | 1.02 m |
| Uncertainty from one bin (±0.1 ns) | 2.998×10⁸ × 0.1×10⁻⁹ / (2 × 1.468) | ± 0.01 m |
| DUT peak shift with isolator | 74.6 − 64.0 ns (one-way, photon going to the DUT) | 10.6 ns |
| Extra fiber with isolator | L = cΔt / n = 2.998×10⁸ × 10.6×10⁻⁹ / 1.468 | 2.17 m |

The isolator shift is **one-way** (only the incoming photon is delayed), so no
factor 2 there.

### 9.4 Reflection and backflash timing

| Calculation | Formula | Result |
|---|---|---|
| Reflection peak | bin with max counts, DUT OFF | bin 918 → 91.8 ns |
| Backflash peak | bin with max counts in 922–933, DUT ON | bin 925 → 92.5 ns |
| Backflash centroid | Σ i·(ON−OFF)_i / Σ (ON−OFF)_i over 922–933 | bin 925.5 → 92.55 ns |
| Backflash delay after reflection | (925 − 918) × 0.1 ns (peak); centroid 0.75 ns | ≈ 0.7 ns |
| Reflection increase with DUT ON, bin 918 | 3321 / 2250 | ×1.48 |
| Reflection increase, bins 917–920 | 7793 / 5371 | ×1.45 (+45 %) |
| Hidden excess under reflection | Σ (ON − OFF), bins 916–921 | 2519 counts |

### 9.5 Isolator check

| Calculation | Formula | Result |
|---|---|---|
| Total counts with isolator | sum of the file | 498 |
| Expected from background only | 1206 bins × 0.415 counts/bin | ≈ 501 |
| Largest bin | max | 4 counts |

498 ≈ 501: everything is background, i.e. **no reflection and no backflash**
reach the reference.

### 9.6 N_bf for one acquisition (example: acquisition 1)

Window: bins 922–933 → n_win = 12 bins. Background: bins 100–800 → n_bg = 701 bins.

| Step | Formula | Acquisition 1 |
|---|---|---|
| Raw counts in window | R = Σ counts, bins 922–933 | 178 |
| Background counts | B = Σ counts, bins 100–800 | 284 |
| Background per bin | b = B / n_bg = 284 / 701 | 0.405 |
| Background in window | n_win × b = 12 × 0.405 | 4.9 |
| **Net backflash** | N_bf = R − n_win·B/n_bg = 178 − 4.9 | **173.1** |
| Poisson uncertainty | u = √[R + (n_win/n_bg)²·B] = √[178 + (12/701)²·284] | 13.3 |
| N_DUT | Σ all bins of `DUT_ON/DUT/01.txt` | 115 114 |

Over the 12 acquisitions: N_bf = 166.8 … 206.0, mean 185.9, standard deviation 13.7
(the Poisson ±13–14 explains the spread). Sum of 12: N_bf = 2231 ± 48.

The Poisson uncertainty: a count N has u = √N. N_bf = R − kB with k = n_win/n_bg,
so u² = u_R² + k²·u_B² = R + k²B.

### 9.7 From N_bf to P_L

| Step | Formula | Result |
|---|---|---|
| Ratio per acquisition | r_i = N_bf,i / (N_DUT,i × η_CH) | 2.00×10⁻³ … 2.48×10⁻³ |
| Example, acquisition 1 | 173.1 / (115 114 × 0.7339) | 2.049×10⁻³ |
| Mean ratio | r̄ = (1/12) Σ r_i | 2.227×10⁻³ |
| Standard deviation | s_r = √[Σ(r_i − r̄)² / 11] | 1.68×10⁻⁴ |
| Uncertainty of mean | s_r / √12 | 4.85×10⁻⁵ |
| Plain mean P_L | r̄ / η_OTDR = 2.227×10⁻³ / 0.196 | 1.136×10⁻² |
| Type A per point | u_i = P_L,i √[(u(N_bf,i)/N_bf,i)² + 1/N_DUT,i] | 8.0–8.9×10⁻⁴ (≈ 7 %) |
| **Fitted P_L** | Σ(w_i P_L,i) / Σ w_i, w_i = 1/u_i² | **1.130×10⁻²** |
| Type A (fit) | 1 / √(Σ w_i) | 2.45×10⁻⁴ (2.2 %) |
| χ²/dof | Σ((P_L,i − P_L)/u_i)² / 11 | 1.01 |
| Relative u(η_CH) | 0.0034 / 0.7339 | 0.46 % |
| Relative u(η_OTDR) | 0.004 / 0.196 | 2.04 % |
| Relative Type B | √(0.46² + 2.04²) % | 2.09 % |
| Type B | 0.0209 × 1.130×10⁻² | 2.36×10⁻⁴ |
| **Combined** | √(u_A² + u_B²) = √(2.45² + 2.36²) ×10⁻⁴ | **3.40×10⁻⁴ (3.0 %)** |
| In words | 1 / P_L | 1 backflash photon every ~88 avalanches |

**Why relative uncertainties for Type B:** P_L is a product/quotient,
P_L ∝ 1/(η_CH·η_OTDR), and for products the relative uncertainties add in
quadrature: (u_P/P)² = (u_ηCH/η_CH)² + (u_ηOTDR/η_OTDR)².

**Consistency check:** χ²/dof of the 12 values around the mean, using their
Poisson error bars, is 1.01. The spread between acquisitions is fully explained
by counting statistics — no hidden drift.

### 9.8 The two bounds (choices 1 and 2)

| Calculation | Formula | Result |
|---|---|---|
| Upper-bound N_bf | Σ (ON − OFF), bins 916–933 | 4739 |
| Upper-bound P_L | 4739 / (1 365 278 × 0.7339 × 0.196) | 2.41×10⁻² |
| Dark share of N_DUT | 1 − (peak counts / all counts) | 2.58 % |
| Peak-only P_L | 2231 / (Σ peak bins 630–650 × 0.7339 × 0.196) | 1.17×10⁻² |

ON − OFF needs no background subtraction: the background is the same in both
(0.415 vs 0.407 counts/bin), so it cancels in the difference.

## 10. How `backflash_common.py` works (for whoever reads the code)

All scripts import it as `bc`. It holds the constants and the functions that
read the data and compute N_bf. Every function has a comment above it.

**Loading**
- `load_histogram(path)` → reads one file (one line, 1206 tab-separated numbers)
  into an array of 1206 counts.
- `load_set("DUT_ON/Output")` → reads all files 01…12 of a folder, sorted, into a
  2-D array of shape (12, 1206): row = acquisition, column = bin.
- `time_axis_ns()` → left edge of each bin in ns: 0, 0.1, 0.2, … 120.5.

**Background and window sums** (work on one histogram or on all 12 at once,
because they operate on the last axis `[..., a:b+1]`)
- `background_per_bin(h)` = mean counts per bin in bins 100–800 (10–80 ns, flat
  region, only dark counts). Example acq 1: ≈ 0.40 counts/bin.
- `window_sum(h, a, b)` = sum of bins a…b, both included.

**N_bf and its uncertainty** — `backflash_counts(output_on)`:

    n_win  = 933 − 922 + 1 = 12 bins (backflash window)
    n_bg   = 800 − 100 + 1 = 701 bins (background region)
    raw    = window_sum(bins 922–933)              counts in the window
    bg_sum = window_sum(bins 100–800)              counts in the background region
    N_bf   = raw − n_win × bg_sum / n_bg           = raw − 12 × (background per bin)
    u(N_bf) = √( raw + (n_win / n_bg)² × bg_sum )

Why that uncertainty: raw and bg_sum are independent counts, so each is Poisson,
u(raw) = √raw and u(bg_sum) = √bg_sum. N_bf = raw − k·bg_sum with
k = n_win/n_bg = 12/701, and for a difference the variances add:
u² = u(raw)² + k² u(bg_sum)² = raw + k² bg_sum. The background term is tiny
(k² ≈ 3×10⁻⁴) because it is averaged over 701 bins.

Example (acq 1): raw = 178, bg_sum = 284 → N_bf = 178 − 12 × 284/701 = 173.1,
u = √(178 + 0.000293 × 284) = 13.3.

**N_DUT** (in `backflash_PL.py`, not in bc): `dut_on.sum(axis=1)` = all counts of
each DUT file; Poisson, u(N_DUT) = √N_DUT (≈ 0.3 %, negligible).

**Constants**: η_CH is computed from the 10 power readings (`P_BEFORE_MW`,
`P_AFTER_MW`, mean of the 5 ratios, u = s/√5); η_OTDR = 0.196 ± 0.004 is given;
the windows (`BF_*`, `REFL_*`, `BG_*`) are bin numbers.
