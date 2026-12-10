import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
from scipy import constants
from scipy.special import voigt_profile


eps_0 = 8.8541878128e-12
atomic_mass = 2.2069*1e-25

# Opzioni di output per grafici e log
SAVE_PLOTS = True
SHOW_PLOTS = True     # True: mostra i 5 grafici di una temperatura alla volta; False: salva solo i PNG
PLOTS_DIR = './plots'
LOG_FILE = 'analysis_results.log'

# Configurazione di tutti i dataset (verifica solo i nomi esatti dei file nelle tue cartelle)
datasets = [
    {
        "temp_label": "23 °C",
        "tag": "23C",
        "sub_file": "./oscilloscope_data/temp_fixed/CSV24_NEW_SUB.csv",
        "dopp_file": "./oscilloscope_data/temp_fixed/CSV24_NEW.csv",
        "ramp": (250.0, 295.0),
        "bmask": [(250.0, 252.5), (261.90, 283.14), (292.2, 295.0)],
        "transitions": [
            ("F=4 -> F'=3", 251.5, 255.8, 253.75),
            ("F=4 -> F'=4", 256.0, 260.5, 258.20),
            ("F=3 -> F'=3", 283.5, 287.3, 285.27),
            ("F=3 -> F'=4", 287.5, 291.0, 289.20),
        ],
        "A_l_guess": 0.05,
        "pairs": [
            ("F=4 (lines 1-2)", 0, 1, 250.5, 262.0),
            ("F=3 (lines 3-4)", 2, 3, 282.0, 293.0),
        ],
    },
    {
        "temp_label": "29 °C",
        "tag": "29C",
        "sub_file": "./oscilloscope_data/temp_changing/CSV29_SUB.csv",
        "dopp_file": "./oscilloscope_data/temp_changing/CSV29_.csv",
        "ramp": (250.3, 294.5),
        "bmask": [(250.3, 251.8), (261.2, 283.6), (291.8, 294.5)],
        "transitions": [
            ("F=4 -> F'=3", 251.8, 256.5, 254.35),
            ("F=4 -> F'=4", 256.5, 261.2, 258.73),
            ("F=3 -> F'=3", 283.6, 287.6, 285.81),
            ("F=3 -> F'=4", 287.6, 291.8, 289.68),
        ],
        "A_l_guess": 0.15,
        "pairs": [
            ("F=4 (lines 1-2)", 0, 1, 250.5, 262.0),
            ("F=3 (lines 3-4)", 2, 3, 282.5, 293.0),
        ],
    },
    {
        "temp_label": "34 °C",
        "tag": "34C",
        "sub_file": "./oscilloscope_data/temp_changing/CSV34SUB.csv",
        "dopp_file": "./oscilloscope_data/temp_changing/CSV34.csv",
        "ramp": (250.3, 294.5),
        "bmask": [(250.3, 251.8), (261.2, 283.6), (291.8, 294.5)],
        "transitions": [
            ("F=4 -> F'=3", 251.8, 256.5, 254.27),
            ("F=4 -> F'=4", 256.5, 261.2, 258.65),
            ("F=3 -> F'=3", 283.6, 287.6, 285.75),
            ("F=3 -> F'=4", 287.6, 291.8, 289.62),
        ],
        "A_l_guess": 0.20,
        "pairs": [
            ("F=4 (lines 1-2)", 0, 1, 250.5, 262.0),
            ("F=3 (lines 3-4)", 2, 3, 282.5, 293.0),
        ],
    },
    {
        "temp_label": "39 °C",
        "tag": "39C",
        "sub_file": "./oscilloscope_data/temp_changing/CSV39_SUB.csv",
        "dopp_file": "./oscilloscope_data/temp_changing/CSV39.csv",
        "ramp": (250.5, 294.5),
        "bmask": [(250.5, 252.8), (261.8, 284.2), (292.3, 294.5)],
        "transitions": [
            ("F=4 -> F'=3", 252.8, 257.4, 255.37),
            ("F=4 -> F'=4", 257.5, 261.8, 259.67),
            ("F=3 -> F'=3", 284.2, 288.4, 286.65),
            ("F=3 -> F'=4", 288.4, 292.3, 290.52),
        ],
        "A_l_guess": 0.25,
        "pairs": [
            ("F=4 (lines 1-2)", 0, 1, 251.5, 262.5),
            ("F=3 (lines 3-4)", 2, 3, 283.5, 293.5),
        ],
    },
    {
        "temp_label": "44 °C",
        "tag": "44C",
        "sub_file": "./oscilloscope_data/temp_changing/CSV44_SUB.csv",
        "dopp_file": "./oscilloscope_data/temp_changing/CSV44.csv",
        "ramp": (250.3, 294.3),
        "bmask": [(250.3, 252.2), (261.5, 284.0), (292.2, 294.3)],
        "transitions": [
            ("F=4 -> F'=3", 252.2, 257.0, 254.90),
            ("F=4 -> F'=4", 257.1, 261.5, 259.22),
            ("F=3 -> F'=3", 284.0, 288.0, 286.26),
            ("F=3 -> F'=4", 288.0, 292.2, 290.13),
        ],
        "A_l_guess": 0.30,
        "pairs": [
            ("F=4 (lines 1-2)", 0, 1, 251.0, 262.0),
            ("F=3 (lines 3-4)", 2, 3, 283.0, 293.5),
        ],
    },
]

#now do the gaussian + lorentzian fit on 1 transition
#function to use as fit
def gauss_lorentz_fit(t, c0, A_g, A_l, sigma, gamma, t_0, t_g):
    
    gauss = - A_g * (np.exp( -((t-t_g)**2) / (2*sigma**2)))
    loren = A_l / (1 + ((t - t_0)**2 )/ gamma**2 )

    return gauss + loren + c0

# Funzione modello: somma di 2 profili di Voigt con sigma (Doppler) e gamma (Lorentz) condivisi
# Nota: voigt_profile ha area unitaria, quindi area1 e area2 sono gia' gli integrali di K*L in GHz
def double_voigt(nu, c0, area1, mu1, area2, mu2, sigma, gamma):
    return (c0
            - area1 * voigt_profile(nu - mu1, sigma, gamma)
            - area2 * voigt_profile(nu - mu2, sigma, gamma))

#the known values of frequencies for each transition (from Daniel A. Steck), determined as detuning from the transition frequency between the 6^2 S 1/2 and excited state 6^2 P 1/2
freq_known = np.array([-4.678596, -3.510916, 4.514035, 5.681715]) # GHz
splitting_GHz = 1.167680  # splitting stato eccitato 6^2P_1/2 (F'=3 <-> F'=4) in GHz
cf_i = [7 / 12, 5 / 12, 7 / 36, 7 / 12]
L_cell = 0.075
un_l = 0.0008
colors = ['tab:red', 'tab:orange', 'tab:green', 'tab:purple']

# Contenitori per il file di log finale
log_lines = []
summary_rows = []

for cfg in datasets:
    temp_label = cfg["temp_label"]
    tag = cfg["tag"]

    if not (os.path.exists(cfg["sub_file"]) and os.path.exists(cfg["dopp_file"])):
        print(f"[SKIP] File non trovati per {temp_label}: {cfg['sub_file']} / {cfg['dopp_file']}")
        continue

    print(f"\n{'='*70}\nANALISI DATASET: {temp_label}\n{'='*70}")

    #read the data
    sub_23 = pd.read_csv(cfg["sub_file"], skiprows=12, names=['seconds','dc','channel2','ac'])
    dopp_23 = pd.read_csv(cfg["dopp_file"], skiprows=12, names=['seconds','dc','channel2','ac'])

    #extract times
    time_sub = sub_23['seconds']*1e3 #convert time in ms
    time_dopp = dopp_23['seconds']*1e3
    #extract dc components (V)
    dc_sub = sub_23['dc']
    dc_dopp = dopp_23['dc']
    #select only the descending ramp with a mask
    t_ramp_min, t_ramp_max = cfg["ramp"]
    mask = lambda t: ((t > t_ramp_min) & (t < t_ramp_max))
    #convert in numpy arrays
    t_sub = time_sub[mask(time_sub)].values
    t_dopp = time_dopp[mask(time_dopp)].values
    v_sub = dc_sub[mask(time_sub)].values
    v_dopp = dc_dopp[mask(time_dopp)].values

    #baseline fit
    #first we find the out of resonance regions
    b1, b2, b3 = cfg["bmask"]
    baseline_mask = lambda x: (((x > b1[0]) & (x < b1[1])) | ((x > b2[0]) & (x < b2[1])) | ((x > b3[0]) & (x < b3[1])))
    #fit the baseline
    coeff_sub = np.polyfit(t_sub[baseline_mask(t_sub)], v_sub[baseline_mask(t_sub)], deg=2)
    coeff_dop = np.polyfit(t_dopp[baseline_mask(t_dopp)], v_dopp[baseline_mask(t_dopp)], deg=2)
    baseline_sub = np.polyval(coeff_sub, t_sub)
    baseline_dopp = np.polyval(coeff_dop, t_dopp)

    #calculate the transmittance
    T_sub = v_sub / baseline_sub
    T_dopp = v_dopp / baseline_dopp
    #make the log in order to retrieve the absorpion -K*L = ln(T)
    lnT_sub = np.log(T_sub)
    lnT_dopp = np.log(T_dopp)

    # 1. PLOT OF RAW DATA (DESCENDING RAMP ONLY) ----------------
    fig0, axs0 = plt.subplots(2, 1, sharex=True, figsize=(9, 6))
    fig0.canvas.manager.set_window_title(f'Raw Data (Descending Ramp) — {temp_label}')
    axs0[0].plot(t_sub, v_sub, lw=0.8, label='Raw Sub-Doppler DC')
    axs0[0].plot(t_sub, baseline_sub, 'r--', lw=1.0, label='Baseline fit (deg=2)')
    axs0[0].set_title(f'Raw Data (Descending Ramp) — Sub-Doppler ({temp_label})')
    axs0[0].set_ylabel('Voltage (V)')
    axs0[0].legend(fontsize=8)
    axs0[0].grid(alpha=0.3)
    axs0[1].plot(t_dopp, v_dopp, lw=0.8, label='Raw Doppler DC')
    axs0[1].plot(t_dopp, baseline_dopp, 'r--', lw=1.0, label='Baseline fit (deg=2)')
    axs0[1].set_title(f'Raw Data (Descending Ramp) — Doppler ({temp_label})')
    axs0[1].set_xlabel('Time (ms)')
    axs0[1].set_ylabel('Voltage (V)')
    axs0[1].legend(fontsize=8)
    axs0[1].grid(alpha=0.3)
    # -----------------------------------------------------------

    # 2. PLOT OF THE T(LOG) VS TIME -----------------------------
    fig1, axs1 = plt.subplots(2, 1, sharex=True, figsize=(9, 6))
    fig1.canvas.manager.set_window_title(f'Transmittance (log scale) vs Time — {temp_label}')
    axs1[0].plot(t_sub, lnT_sub, lw=0.8)
    axs1[0].set_title(f'SubDoppler Spectroscopy ({temp_label})')
    axs1[0].set_ylabel('Log(T)')
    axs1[0].grid(alpha=0.3)
    axs1[1].plot(t_dopp, lnT_dopp, lw=0.8)
    axs1[1].set_title(f'Doppler Spectroscopy ({temp_label})')
    axs1[1].set_xlabel('Time (ms)')
    axs1[1].set_ylabel('Log(T)')
    axs1[1].grid(alpha=0.3)
    # -----------------------------------------------------------

    # 3. SUB-DOPPLER FIT (GAUSSIAN + LORENTZIAN) ----------------
    transitions = cfg["transitions"]
    opt_values = []
    err_values = []
    fig2, axs2 = plt.subplots(2, 2, figsize=(10, 7))
    fig2.canvas.manager.set_window_title(f'Sub-Doppler Fit — {temp_label}')
    fig2.suptitle(f'Sub-Doppler Gaussian + Lorentzian Fit ({temp_label})')

    for ax, (name, t_min, t_max, t_guess) in zip(axs2.flat, transitions):

        mask = lambda t: ((t > t_min) & (t < t_max))

        t_tran = t_sub[mask(t_sub)]
        y_tran = lnT_sub[mask(t_sub)]

        p0 = [0.0, -np.min(y_tran), cfg["A_l_guess"], 0.6, 0.12, t_guess, t_guess]

        opt_params, un_params = curve_fit(gauss_lorentz_fit, t_tran, y_tran, p0, maxfev=10000)
        err_params = np.sqrt(np.diag(un_params))
        opt_values.append(opt_params)
        err_values.append(err_params)

        y_fitted = gauss_lorentz_fit(t_tran, *opt_params)
        ax.plot(t_tran, y_tran, label='Experimental Data')
        ax.plot(t_tran, y_fitted, label='Fit')
        ax.axvline(opt_params[5], linestyle='--', color='green', label=f't0 = {opt_params[5]:.3f} ms')
        ax.set_title(name)
        ax.set_xlabel('Time (ms)')
        ax.set_ylabel('Log(T)')
        ax.legend(fontsize=8)

    #retrieve the peaks (in time) of the 4 transitions and their uncertainties
    t0_peaks = np.array([val[5] for val in opt_values])
    t0_errs = np.array([err[5] for err in err_values])

    # --- STEP 4 & 5: Calibrazione lineare per coppia + fit doppio Voigt ---
    pairs = cfg["pairs"]

    # 4. PLOT OF RAW DATA WITH FREQUENCY AXIS
    fig3, ax3 = plt.subplots(figsize=(9, 5))
    fig3.canvas.manager.set_window_title(f'Raw Doppler Data vs Frequency — {temp_label}')

    # 5. PLOT OF DOPPLER DOUBLE-VOIGT FIT WITH FREQUENCY LINES
    fig4, axs4 = plt.subplots(1, 2, figsize=(12, 5))
    fig4.canvas.manager.set_window_title(f'Doppler Double-Voigt Fit (Per Pair) — {temp_label}')
    fig4.suptitle(f'Doppler Double-Voigt Fit — $^{{133}}$Cs D1 ({temp_label})')

    densities = []
    densities_err = []
    temperatures = []
    temperatures_err = []

    # Intestazione sezione log per questa temperatura
    log_lines.append("=" * 85)
    log_lines.append(f"DATASET: {temp_label}  |  Sub: {cfg['sub_file']}  |  Dopp: {cfg['dopp_file']}")
    log_lines.append("=" * 85)
    log_lines.append("[1] Sub-Doppler Fit (Gaussian + Lorentzian, dominio temporale):")
    for (name, *_), opt_p, err_p in zip(transitions, opt_values, err_values):
        log_lines.append(
            f"  {name:12s} | t0 = {opt_p[5]:.4f} ± {err_p[5]:.4f} ms | "
            f"t_g = {opt_p[6]:.4f} ± {err_p[6]:.4f} ms | "
            f"sigma_t = {abs(opt_p[3]):.4f} ± {err_p[3]:.4f} ms | "
            f"gamma_t = {abs(opt_p[4]):.4f} ± {err_p[4]:.4f} ms | "
            f"A_g = {opt_p[1]:.4f} ± {err_p[1]:.4f} | A_l = {opt_p[2]:.4f} ± {err_p[2]:.4f}"
        )

    log_lines.append("\n[2] Doppler Double-Voigt Fit (calibrazione lineare per coppia):")

    for ax, (pair_name, idx1, idx2, w_min, w_max) in zip(axs4, pairs):
        # 1. Calibrazione lineare esatta sulla coppia usando lo splitting 1.16768 GHz
        dt_pair = t0_peaks[idx2] - t0_peaks[idx1]
        u_dt_pair = np.sqrt(t0_errs[idx1]**2 + t0_errs[idx2]**2)
        scale_pair = splitting_GHz / dt_pair                         # GHz / ms
        u_scale_pair = scale_pair * (u_dt_pair / dt_pair)            # GHz / ms

        m_pair = (t_dopp > w_min) & (t_dopp < w_max)
        t_pair = t_dopp[m_pair]
        v_pair = v_dopp[m_pair]
        y_pair = lnT_dopp[m_pair]
        nu_pair = freq_known[idx1] + (t_pair - t0_peaks[idx1]) * scale_pair

        # Plot in fig3: dati grezzi (Volt DC) con asse x in frequenza
        ax3.plot(nu_pair, v_pair, lw=0.8, label=f'{pair_name} (scale={scale_pair*1e3:.1f} MHz/ms)')
        for idx in (idx1, idx2):
            tr_name = transitions[idx][0]
            f_val = freq_known[idx]
            ax3.axvline(f_val, linestyle='--', lw=1.0, color=colors[idx], alpha=0.8,
                        label=f'{tr_name} ({f_val:+.2f} GHz)')

        # 2. Stima iniziale automatica delle aree (Area ≈ picco * sigma * sqrt(2*pi))
        m1 = np.abs(nu_pair - freq_known[idx1]) < 0.4
        m2 = np.abs(nu_pair - freq_known[idx2]) < 0.4
        area1_0 = -np.min(y_pair[m1]) * 0.152 * np.sqrt(2 * np.pi)
        area2_0 = -np.min(y_pair[m2]) * 0.152 * np.sqrt(2 * np.pi)

        p0_v = [0.0, area1_0, freq_known[idx1], area2_0, freq_known[idx2], 0.152, 0.020]
        bounds_v = (
            [-0.1, 0.0, freq_known[idx1] - 0.3, 0.0, freq_known[idx2] - 0.3, 0.05, 0.0],
            [ 0.1, 5.0, freq_known[idx1] + 0.3, 5.0, freq_known[idx2] + 0.3, 0.30, 0.2],
        )

        # 3. Fit doppio Voigt sulla coppia
        opt_v, cov_v = curve_fit(double_voigt, nu_pair, y_pair, p0=p0_v, bounds=bounds_v, maxfev=20000)
        err_v = np.sqrt(np.diag(cov_v))

        c0, area1, mu1, area2, mu2, sigma, gamma = opt_v
        ec0, earea1, emu1, earea2, emu2, esig, egam = err_v

        # Plot dati e fit doppio Voigt in fig4 + linee verticali sulle frequenze di transizione
        y_fit_pair = double_voigt(nu_pair, *opt_v)
        ax.plot(nu_pair, y_pair, lw=0.8, label='Doppler data $\\ln(T)$')
        ax.plot(nu_pair, y_fit_pair, 'r-', lw=1.2, label='Double-Voigt fit')
        for idx in (idx1, idx2):
            tr_name = transitions[idx][0]
            f_val = freq_known[idx]
            ax.axvline(f_val, linestyle='--', lw=1.0, color=colors[idx], alpha=0.8,
                       label=f'{tr_name} ({f_val:+.2f} GHz)')
        ax.set_title(f'{pair_name}\n$\\sigma_D$={sigma*1e3:.1f}±{esig*1e3:.1f} MHz, $\\gamma_L$={gamma*1e3:.1f}±{egam*1e3:.1f} MHz')
        ax.set_xlabel('Frequency detuning $\\Delta\\nu$ (GHz)')
        ax.set_ylabel('$\\ln(T) = -KL$')
        ax.grid(alpha=0.3)
        ax.legend(fontsize=7)

        # 4. Calcolo Temperatura dalla sigma Doppler + incertezza propagata (fit + calibrazione)
        mu_mid_GHz = 0.5 * (mu1 + mu2) + 335116.049
        omega_mid = mu_mid_GHz * 2 * np.pi * 1e9
        sigma_rad = 2 * np.pi * 1e9 * sigma
        T_K = (sigma_rad**2) * atomic_mass * (constants.c**2) / (constants.k * omega_mid**2)
        T_C = T_K - 273.15
        u_T = T_K * 2 * np.sqrt((esig / sigma)**2 + (u_scale_pair / scale_pair)**2)
        fwhm_D_MHz = 2 * np.sqrt(2 * np.log(2)) * sigma * 1e3
        u_fwhm_D_MHz = 2 * np.sqrt(2 * np.log(2)) * esig * 1e3
        temperatures.append(T_C)
        temperatures_err.append(u_T)

        print(f"\n=== {pair_name} (scale = {scale_pair*1e3:.2f} ± {u_scale_pair*1e3:.2f} MHz/ms) ===")
        print(f"  sigma_D = {sigma*1e3:.2f} ± {esig*1e3:.2f} MHz | FWHM_D = {fwhm_D_MHz:.2f} ± {u_fwhm_D_MHz:.2f} MHz | gamma_L = {gamma*1e3:.2f} ± {egam*1e3:.2f} MHz")
        print(f"  T       = {T_C:.2f} ± {u_T:.2f} °C")

        log_lines.append(f"  --- {pair_name} (scale = {scale_pair*1e3:.2f} ± {u_scale_pair*1e3:.2f} MHz/ms) ---")
        log_lines.append(
            f"    sigma_D = {sigma*1e3:.2f} ± {esig*1e3:.2f} MHz | "
            f"FWHM_D = {fwhm_D_MHz:.2f} ± {u_fwhm_D_MHz:.2f} MHz | "
            f"gamma_L = {gamma*1e3:.2f} ± {egam*1e3:.2f} MHz | "
            f"T = {T_C:.2f} ± {u_T:.2f} °C"
        )

        # 5. Calcolo Densita' per ciascuna delle due righe della coppia dall'area Voigt + incertezza
        for idx, area_val, earea_val, mu_val, emu_val in [
            (idx1, area1, earea1, mu1, emu1),
            (idx2, area2, earea2, mu2, emu2),
        ]:
            tr_name = transitions[idx][0]
            omega_res = (mu_val + 335116.049) * 2 * np.pi * 1e9
            s_i = (cf_i[idx] * 9 * np.pi * 2 * np.pi * 4.5612e6 * eps_0 * constants.hbar * (constants.c)**3) / (omega_res**3)

            # Area integrata di K*L in rad/s = 2*pi*1e9 * area_GHz
            area_rad = 2 * np.pi * 1e9 * area_val
            n_i = (area_rad / L_cell) * (1 / np.pi) * (eps_0 * constants.hbar * constants.c * 16) / (omega_res * s_i)
            u_n_i = n_i * np.sqrt((earea_val / area_val)**2 + (un_l / L_cell)**2 + (u_scale_pair / scale_pair)**2)
            densities.append(n_i)
            densities_err.append(u_n_i)

            line_str = (
                f"  {tr_name:12s} | mu = {mu_val:+.4f} ± {emu_val:.4f} GHz | "
                f"Area = {area_val:.4f} ± {earea_val:.4f} GHz | "
                f"n = ({n_i/1e6:.3e} ± {u_n_i/1e6:.3e}) cm^-3"
            )
            print(line_str)
            log_lines.append("  " + line_str)

    ax3.set_title(f'Raw Doppler Data vs Frequency — $^{{133}}$Cs D1 ({temp_label})')
    ax3.set_xlabel('Frequency detuning $\\Delta\\nu$ (GHz)')
    ax3.set_ylabel('Raw DC Voltage (V)')
    ax3.grid(alpha=0.3)
    ax3.legend(fontsize=7, loc='lower center')

    # Medie e incertezze complessive per questa temperatura
    densities = np.array(densities)
    densities_err = np.array(densities_err)
    n_mean = np.mean(densities) / 1e6
    n_std = np.std(densities, ddof=1) / 1e6
    n_sem = n_std / np.sqrt(len(densities))

    temperatures = np.array(temperatures)
    temperatures_err = np.array(temperatures_err)
    T_mean = np.mean(temperatures)
    T_std = np.std(temperatures, ddof=1)
    T_sem = T_std / np.sqrt(len(temperatures))

    print(f"\nDensity (mean ± std):     ({n_mean:.3e} ± {n_std:.3e}) cm^-3  | SEM = {n_sem:.3e} cm^-3")
    print(f"Temperature (mean ± std): ({T_mean:.2f} ± {T_std:.2f}) °C     | SEM = {T_sem:.2f} °C")
    print(f"Temperatures [F=4, F=3] (°C): [{temperatures[0]:.2f} ± {temperatures_err[0]:.2f}, {temperatures[1]:.2f} ± {temperatures_err[1]:.2f}]")

    log_lines.append("\n[3] Valori Medi Finali:")
    log_lines.append(f"  Density n_mean     = ({n_mean:.3e} ± {n_std:.3e}) cm^-3  [std]  |  SEM = {n_sem:.3e} cm^-3")
    log_lines.append(f"  Temperature T_mean = ({T_mean:.2f} ± {T_std:.2f}) °C     [std]  |  SEM = {T_sem:.2f} °C")
    log_lines.append(f"  Temperature F=3    = ({temperatures[1]:.2f} ± {temperatures_err[1]:.2f}) °C  (coppia centrale della rampa)\n")

    summary_rows.append((temp_label, n_mean, n_std, n_sem, T_mean, T_std, temperatures[1], temperatures_err[1]))

    fig0.tight_layout()
    fig1.tight_layout()
    fig2.tight_layout()
    fig3.tight_layout()
    fig4.tight_layout()

    if SAVE_PLOTS:
        out_dir = os.path.join(PLOTS_DIR, tag)
        os.makedirs(out_dir, exist_ok=True)
        fig0.savefig(os.path.join(out_dir, f'1_raw_ramp_{tag}.png'), dpi=150)
        fig1.savefig(os.path.join(out_dir, f'2_lnT_vs_time_{tag}.png'), dpi=150)
        fig2.savefig(os.path.join(out_dir, f'3_subdoppler_fit_{tag}.png'), dpi=150)
        fig3.savefig(os.path.join(out_dir, f'4_raw_vs_freq_{tag}.png'), dpi=150)
        fig4.savefig(os.path.join(out_dir, f'5_voigt_fit_{tag}.png'), dpi=150)

    if SHOW_PLOTS:
        plt.show()
    plt.close('all')


# =============================================================================
# SCRITTURA FILE DI LOG ESTERNO (RIEPILOGO FINALE DI TUTTE LE TEMPERATURE)
# =============================================================================
log_lines.append("=" * 95)
log_lines.append("RIEPILOGO FINALE — TUTTE LE TEMPERATURE")
log_lines.append("=" * 95)
log_lines.append(
    f"{'T nominale':10s} | {'n_mean ± std (cm^-3)':26s} | {'SEM n (cm^-3)':13s} | "
    f"{'T_mean ± std (°C)':18s} | {'T (F=3) ± u_T (°C)':18s}"
)
log_lines.append("-" * 95)
for t_nom, nm, ns, nsem, tm, ts, tf3, utf3 in summary_rows:
    log_lines.append(
        f"{t_nom:10s} | ({nm:.3e} ± {ns:.3e}) | {nsem:13.3e} | "
        f"{tm:6.2f} ± {ts:5.2f}     | {tf3:6.2f} ± {utf3:5.2f}"
    )

with open(LOG_FILE, 'w', encoding='utf-8') as f_log:
    f_log.write('\n'.join(log_lines) + '\n')

print(f"\n[OK] Log completo salvato in: {os.path.abspath(LOG_FILE)}")
if SAVE_PLOTS:
    print(f"[OK] Tutti i grafici salvati in: {os.path.abspath(PLOTS_DIR)}")