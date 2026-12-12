import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
from scipy import constants


eps_0 = 8.8541878128e-12
atomic_mass = 2.2069*1e-25

#read the data of fixed temperature
sub_23 = pd.read_csv('./oscilloscope_data/temp_changing/CSV44_SUB.csv',skiprows=12,names=['seconds','dc','channel2','ac'])
dopp_23 = pd.read_csv('./oscilloscope_data/temp_changing/CSV44.csv',skiprows=12,names=['seconds','dc','channel2','ac'])

#extract times
time_sub = sub_23['seconds']*1e3 #convert time in ms
time_dopp = dopp_23['seconds']*1e3
#extract dc components (V)
dc_sub = sub_23['dc']
dc_dopp = dopp_23['dc']
#select only the descending ramp with a mask 250.3,294.3
mask = lambda t: ((t > 250.3) & (t < 294.3))
#convert in numpy arrays
t_sub = time_sub[mask(time_sub)].values
t_dopp = time_dopp[mask(time_dopp)].values
v_sub = dc_sub[mask(time_sub)].values
v_dopp = dc_dopp[mask(time_dopp)].values


#baseline fit
#first we find the out of resonance regions
baseline_mask = lambda x: (((x > 250.3) & (x < 252.2)) | ((x > 261.5) &  (x < 284.0)) | ((x > 292.2) & (x < 294.3)))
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
    ("F=4 -> F'=3", 252.2, 257.0, 254.90),
    ("F=4 -> F'=4", 257.1, 261.5, 259.22),
    ("F=3 -> F'=3", 284.0, 288.0, 286.26),  
    ("F=3 -> F'=4", 288.0, 292.2, 290.13),
]

opt_values = []
fig2,axs2 = plt.subplots(2,2, figsize=(10,7))
for ax,(name,t_min,t_max,t_guess) in zip(axs2.flat,transitions):

    mask = lambda t: ((t > t_min) & (t < t_max))

    t_tran = t_sub[mask(t_sub)]
    y_tran = lnT_sub[mask(t_sub)]

    p0 = [0.0, -np.min(y_tran), 0.30, 0.6, 0.12, t_guess, t_guess]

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

#now we find the second order polynomial that fits the peaks in time and these frequencies
coeffs_nu = np.polyfit(t0_peaks,freq_known,1)
nu_dopp = np.polyval(coeffs_nu,t_dopp)


#trying the new method
dt = np.diff(t0_peaks) 
dnu = np.diff(freq_known)    
slopes = dnu / dt            

nu_dopp = np.interp(t_dopp, t0_peaks, freq_known)

left = t_dopp < t0_peaks[0]
right = t_dopp > t0_peaks[-1]
nu_dopp[left] = freq_known[0] + slopes[0] * (t_dopp[left] - t0_peaks[0])
nu_dopp[right] = freq_known[-1] + slopes[-1] * (t_dopp[right] - t0_peaks[-1])

#plot of the new Doppler spectroscopy with the frequencies as x axis
fig3, ax3 = plt.subplots(figsize=(9, 5))
fig3.canvas.manager.set_window_title('Doppler Spectroscopy (Frequency calibrated)')

print(f'coefficienti: {slopes}, delta f: {dnu}, delta t: {dt}')


ax3.plot(nu_dopp, lnT_dopp, lw=0.8, label='Doppler data $\\ln(T)$')

colors = ['tab:red', 'tab:orange', 'tab:green', 'tab:purple']
for (name, *_), f, col in zip(transitions, freq_known, colors):
    ax3.axvline(f, linestyle='--', lw=1.0, color=col, alpha=0.8,
                label=f'{name} ({f:+.2f} GHz)')

ax3.set_title('Doppler Spectroscopy — $^{133}$Cs D1 (44 °C)')
ax3.set_xlabel('Frequency detuning $\\Delta\\nu$ (GHz)')
ax3.set_ylabel('$\\ln(T) = -KL$')
ax3.grid(alpha=0.3)
ax3.legend(fontsize=8, loc='lower center')

#TO DO
#fit the entire doppler spectra with 4 gaussians (the last plot with the frequency on the x axis) and retrieve the Ai,FWHMi, and the centre mu in order to calculate the Density and Temperature.

params = np.array([0.0, 1.90, -4.678596, 0.16, 1.05, -3.510916, 0.16, 0.62, 4.514035, 0.16, 1.55, 5.681715, 0.16]) #Ai, mui, sigmai
def fit_sum_gaussians(nu,*params):
    y = params[0]
    params = params[1:]
    for i in range(4):
        A,mu,sigma = params[3*i : 3*(i+1)]

        y -= A * np.exp( -( nu - mu)**2 / (2 * (sigma)**2 ))
    
    return y

#plot the fitted gaussians with the raw data
opt_params, un_params = curve_fit(fit_sum_gaussians, nu_dopp, lnT_dopp, params)
err_4g = np.sqrt(np.diag(un_params))
fitted_gauss4 = fit_sum_gaussians(nu_dopp,*opt_params)
fig4,ax4 = plt.subplots(figsize=(9,5))
ax4.plot(nu_dopp,lnT_dopp,lw=0.8, label='Doppler data $\\ln(T)$')
ax4.plot(nu_dopp,fitted_gauss4,lw=0.8, label='Fitted data')
ax4.legend(fontsize=8, loc='lower center')


#extract the optimal values and thei uncertaintess
densities = []
temperatures = []
cf_i = [7 / 12, 5 /12, 7 / 36, 7 /12]
for i, (name, *_) in enumerate(transitions):
    A, mu, sigma = opt_params[1 + 3*i : 1 + 3*(i+1)]
    eA, emu, esig = err_4g[1 + 3*i : 1 + 3*(i+1)]
    fwhm_MHz = 2 * np.sqrt(2 * np.log(2)) * abs(sigma) * 1e3
    efwhm_MHz = 2 * np.sqrt(2 * np.log(2)) * esig * 1e3
    print(f"{name:12s} | A = {A:.4f} ± {eA:.4f} | mu = {mu:+.4f} GHz | FWHM = {fwhm_MHz:.1f} ± {efwhm_MHz:.1f} MHz")

    #density calculation
    #first extract the absorption coefficient
    k = A / 0.075
    print('K ',k)
    un_l = 0.0008
    mu = mu + 335116.049
    sigma_rad = 2*np.pi*1e9*sigma
    s_i = (cf_i[i] * 9 * np.pi * 2 * np.pi * 4.5612*1e6 * eps_0 * constants.hbar * (constants.c)**3) / (mu*2*np.pi*1e9)**3
    print(sigma)
    n_i = k * sigma_rad * np.sqrt( 2 / np.pi) * (eps_0 * constants.hbar * constants.c * 16) / (mu*2*np.pi*1e9 * s_i)
    densities.append(n_i)

    #temperature calculation
    t_i = (sigma_rad**2)*atomic_mass*(constants.c**2) / (constants.k * (mu*2*np.pi*1e9)**2) - 273.15
    temperatures.append(t_i)


densities = np.array(densities)
n_mean = np.mean(densities) / 1e6
print(f' Density (mean value): {n_mean} cm^-3')
temperatures = np.array(temperatures)
print(temperatures)







fig1.tight_layout()
fig2.tight_layout()
fig3.tight_layout()
fig4.tight_layout()
#plt.show()