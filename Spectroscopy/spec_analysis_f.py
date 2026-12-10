import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
from scipy import constants
from scipy.special import voigt_profile


eps_0 = 8.8541878128e-12
atomic_mass = 2.2069*1e-25

#read the data of fixed temperature
sub_23 = pd.read_csv('./oscilloscope_data/temp_fixed/CSV24_NEW_SUB.csv',skiprows=12,names=['seconds','dc','channel2','ac'])
dopp_23 = pd.read_csv('./oscilloscope_data/temp_fixed/CSV24_NEW.csv',skiprows=12,names=['seconds','dc','channel2','ac'])

#extract times
time_sub = sub_23['seconds']*1e3 #convert time in ms
time_dopp = dopp_23['seconds']*1e3
#extract dc components (V)
dc_sub = sub_23['dc']
dc_dopp = dopp_23['dc']
#select only the descending ramp with a mask 250,295
mask = lambda t: ((t > 250) & (t < 295))
#convert in numpy arrays
t_sub = time_sub[mask(time_sub)].values
t_dopp = time_dopp[mask(time_dopp)].values
v_sub = dc_sub[mask(time_sub)].values
v_dopp = dc_dopp[mask(time_dopp)].values


#baseline fit
#first we find the out of resonance regions
baseline_mask = lambda x: (((x > 250) & (x < 252.5)) | ((x > 261.90) &  (x < 283.14)) | ((x > 292.2) & (x < 295)))
#fit the baseline
coeff_sub = np.polyfit(t_sub[baseline_mask(t_sub)], v_sub[baseline_mask(t_sub)], deg=2)
coeff_dop = np.polyfit(t_dopp[baseline_mask(t_dopp)], v_dopp[baseline_mask(t_dopp)], deg=2)
baseline_sub = np.polyval(coeff_sub, t_sub)
baseline_dopp = np.polyval(coeff_dop, t_dopp)

#calculate the transmittance
T_sub = v_sub / baseline_sub
T_dopp = v_dopp / baseline_dopp
#make the log in order to retrieve the absorpion -K*L = ln (T)
lnT_sub = np.log(T_sub)
lnT_dopp = np.log(T_dopp)

#PLOT OF THE T(LOG) VS TIME--------------------
fig1, axs1 = plt.subplots(2,1,sharex=True)
fig1.canvas.manager.set_window_title('Transmittance (log scale) vs Time')
axs1[0].plot(t_sub,lnT_sub)
axs1[0].set_title('SubDoppler Spectroscopy')
axs1[0].set_ylabel('Log(T)')
axs1[1].plot(t_dopp,lnT_dopp)
axs1[1].set_title('Doppler Spectroscopy')
axs1[1].set_xlabel('Time (ms)')
axs1[1].set_ylabel('Log(T)')
#------------------------------------------

#now do the gaussian + lorentzian fit on 1 transition
#function to use as fit
def gauss_lorentz_fit(t, c0, A_g, A_l, sigma, gamma, t_0, t_g):
    
    gauss = - A_g * (np.exp( -((t-t_g)**2) / (2*sigma**2)))
    loren = A_l / (1 + ((t - t_0)**2 )/ gamma**2 )

    return gauss + loren + c0

#make a list of intervals to automatize the process of fitting each transition
transitions = [
    ("F=4 -> F'=3", 251.5, 255.8, 253.75),
    ("F=4 -> F'=4", 256, 260.5, 258.2),
    ("F=3 -> F'=3", 283.5, 287.3, 285.27),  
    ("F=3 -> F'=4", 287.5, 291, 289.2),
]

opt_values = []
fig2,axs2 = plt.subplots(2,2, figsize=(10,7))
for ax,(name,t_min,t_max,t_guess) in zip(axs2.flat,transitions):

    mask = lambda t: ((t > t_min) & (t < t_max))

    t_tran = t_sub[mask(t_sub)]
    y_tran = lnT_sub[mask(t_sub)]

    p0 = [0.0, -np.min(y_tran), 0.05, 0.6, 0.12, t_guess, t_guess]

    opt_params,un_params = curve_fit(gauss_lorentz_fit,t_tran,y_tran,p0)
    opt_values.append(opt_params)

    y_fitted = gauss_lorentz_fit(t_tran,*opt_params)
    ax.plot(t_tran, y_tran, label='Experimental Data')
    ax.plot(t_tran, y_fitted, label='Fit')
    ax.axvline(opt_params[5], linestyle='--', color='green', label=f't0 = {opt_params[5]:.3f} ms')
    ax.set_title(name)
    ax.set_xlabel('Time (ms)')
    ax.set_ylabel('Log(T)')
    ax.legend(fontsize=8)

#retrieve the peaks (in time) of the 4 transitions
t0_peaks = np.array([val[5] for val in opt_values])

#the known values of frequencies for each transition (from  Daniel A. Steck), determined as detuning from the transition frequency between the 6^2 S 1/ 2 and excited 
#state 6^2 P 1/ 2
freq_known = np.array([-4.678596,-3.510916,4.514035,5.681715]) #Ghz

# --- STEP 4 & 5 (CORRETTI): Calibrazione lineare per coppia + fit doppio Voigt ---

# Funzione modello: somma di 2 profili di Voigt con sigma (Doppler) e gamma (Lorentz) condivisi
# Nota: voigt_profile ha area unitaria, quindi area1 e area2 sono gia' gli integrali di K*L in GHz
def double_voigt(nu, c0, area1, mu1, area2, mu2, sigma, gamma):
    return (c0
            - area1 * voigt_profile(nu - mu1, sigma, gamma)
            - area2 * voigt_profile(nu - mu2, sigma, gamma))

splitting_GHz = 1.167680  # splitting stato eccitato 6^2P_1/2 (F'=3 <-> F'=4) in GHz
cf_i = [7 / 12, 5 / 12, 7 / 36, 7 / 12]
L_cell = 0.075
un_l = 0.0008

# Definizione delle 2 coppie: (etichetta, indice1, indice2, finestra_t_min, finestra_t_max)
# Per CSV24_NEW (23 °C): (250.5, 262.0) e (282.0, 293.0)
pairs = [
    ("F=4 (lines 1-2)", 0, 1, 250.5, 262.0),
    ("F=3 (lines 3-4)", 2, 3, 282.0, 293.0),
]

fig3, ax3 = plt.subplots(figsize=(9, 5))
fig3.canvas.manager.set_window_title('Doppler Spectroscopy (Per-pair calibrated)')

fig4, axs4 = plt.subplots(1, 2, figsize=(12, 5))
fig4.canvas.manager.set_window_title('Doppler Double-Voigt Fit (Per Pair)')

colors = ['tab:red', 'tab:orange', 'tab:green', 'tab:purple']
densities = []
temperatures = []

for ax, (pair_name, idx1, idx2, w_min, w_max) in zip(axs4, pairs):
    # 1. Calibrazione lineare esatta sulla coppia usando lo splitting 1.16768 GHz
    scale_pair = splitting_GHz / (t0_peaks[idx2] - t0_peaks[idx1])  # GHz / ms

    m_pair = (t_dopp > w_min) & (t_dopp < w_max)
    t_pair = t_dopp[m_pair]
    y_pair = lnT_dopp[m_pair]
    nu_pair = freq_known[idx1] + (t_pair - t0_peaks[idx1]) * scale_pair

    # Plot in fig3 della coppia calibrata
    ax3.plot(nu_pair, y_pair, lw=0.8, label=f'{pair_name} (scale={scale_pair*1e3:.1f} MHz/ms)')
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

    # Plot dati e fit doppio Voigt in fig4
    y_fit_pair = double_voigt(nu_pair, *opt_v)
    ax.plot(nu_pair, y_pair, lw=0.8, label='Doppler data $\\ln(T)$')
    ax.plot(nu_pair, y_fit_pair, 'r-', lw=1.2, label='Double-Voigt fit')
    ax.set_title(f'{pair_name}\n$\\sigma$={sigma*1e3:.1f} MHz, $\\gamma$={gamma*1e3:.1f} MHz')
    ax.set_xlabel('Frequency detuning $\\Delta\\nu$ (GHz)')
    ax.set_ylabel('$\\ln(T) = -KL$')
    ax.grid(alpha=0.3)
    ax.legend(fontsize=8)

    # 4. Calcolo Temperatura dalla sigma Doppler + incertezza u(T)/T_K = 2*u(sigma)/sigma
    mu_mid_GHz = 0.5 * (mu1 + mu2) + 335116.049 #we use the mean between the two peaks, since the difference between them or also the difference between the centroid of the D1 line is like 3.5e-6%
    omega_mid = mu_mid_GHz * 2 * np.pi * 1e9
    sigma_rad = 2 * np.pi * 1e9 * sigma
    T_K = (sigma_rad**2) * atomic_mass * (constants.c**2) / (constants.k * omega_mid**2) #here we use the mean frequency and the sigma obtained with this new fit
    T_C = T_K - 273.15
    u_T = T_K * 2 * (esig / sigma)
    temperatures.append(T_C)

    print(f"\n=== {pair_name} (scale = {scale_pair*1e3:.2f} MHz/ms) ===")
    print(f"  sigma_D = {sigma*1e3:.2f} ± {esig*1e3:.2f} MHz | gamma_L = {gamma*1e3:.2f} ± {egam*1e3:.2f} MHz")
    print(f"  T       = {T_C:.1f} ± {u_T:.1f} °C")

    # 5. Calcolo Densita' per ciascuna delle due righe della coppia dall'area Voigt
    for idx, area_val, earea_val, mu_val in [(idx1, area1, earea1, mu1), (idx2, area2, earea2, mu2)]:
        tr_name = transitions[idx][0]
        omega_res = (mu_val + 335116.049) * 2 * np.pi * 1e9
        s_i = (cf_i[idx] * 9 * np.pi * 2 * np.pi * 4.5612e6 * eps_0 * constants.hbar * (constants.c)**3) / (omega_res**3)

        # Area integrata di K*L in rad/s = 2*pi*1e9 * area_GHz
        area_rad = 2 * np.pi * 1e9 * area_val
        n_i = (area_rad / L_cell) * (1 / np.pi) * (eps_0 * constants.hbar * constants.c * 16) / (omega_res * s_i)
        densities.append(n_i)
        print(f"  {tr_name:12s} | Area = {area_val:.4f} ± {earea_val:.4f} GHz | mu = {mu_val:+.4f} GHz | n = {n_i/1e6:.3e} cm^-3")

ax3.set_title('Doppler Spectroscopy — $^{133}$Cs D1 (Per-pair calibration)')
ax3.set_xlabel('Frequency detuning $\\Delta\\nu$ (GHz)')
ax3.set_ylabel('$\\ln(T) = -KL$')
ax3.grid(alpha=0.3)
ax3.legend(fontsize=7, loc='lower center')

densities = np.array(densities)
n_mean = np.mean(densities) / 1e6
n_std = np.std(densities, ddof=1) / 1e6
print(f"\nDensity (mean ± std): ({n_mean:.3e} ± {n_std:.3e}) cm^-3")
temperatures = np.array(temperatures)
print("Temperatures [F=4, F=3] (°C):", np.round(temperatures, 1))

fig1.tight_layout()
fig2.tight_layout()
fig3.tight_layout()
fig4.tight_layout()
plt.show()