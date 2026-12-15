import numpy as np
import matplotlib.pyplot as plt
from scipy import constants

# -----------------------------------------------------------------------------
# 1. Dati sperimentali estratti dall'analisi doppio Gaussiano (23 - 44 °C)
# -----------------------------------------------------------------------------
T_exp_C = np.array([23.0, 29.0, 34.0, 39.0, 44.0])
n_exp = np.array([5.174e9, 1.073e10, 1.514e10, 2.062e10, 2.955e10])       # cm^-3
n_exp_err = np.array([7.553e8, 1.640e9, 2.364e9, 2.939e9, 4.297e9])       # std (cm^-3)


# -----------------------------------------------------------------------------
# 2. Modello teorico: Taylor-Langmuir (Eq. 12-13) + legge gas perfetti (Eq. 14)
# -----------------------------------------------------------------------------
def n_taylor_langmuir_cm3(T_C):
    T_K = np.asarray(T_C, dtype=float) + 273.15
    log10_P = np.where(
        T_K < 302.0,
        12.6709 - 1.00 * np.log10(T_K) - 4150.0 / T_K,   # Cesio solido (Pa)
        13.178  - 1.35 * np.log10(T_K) - 4041.0 / T_K    # Cesio liquido (Pa)
    )
    P_Pa = 10.0 ** log10_P
    n_m3 = P_Pa / (constants.k * T_K)
    return n_m3 / 1e6, P_Pa


# Calcolo teorico sui punti sperimentali e su una griglia continua
n_th_pts, P_th_pts = n_taylor_langmuir_cm3(T_exp_C)
T_curve = np.linspace(20.0, 47.0, 400)
n_curve_th, _ = n_taylor_langmuir_cm3(T_curve)

# Stima ai minimi quadrati pesati del fattore moltiplicativo costante alpha = n_exp / n_th
weights = 1.0 / (n_exp_err ** 2)
alpha_opt = np.sum(weights * n_exp * n_th_pts) / np.sum(weights * n_th_pts ** 2)
alpha_err = np.sqrt(1.0 / np.sum(weights * n_th_pts ** 2))

# Confronto pendenze di Arrhenius: d(log10 n) / d(1/T)
T_exp_K = T_exp_C + 273.15
slope_th = np.polyfit(1.0 / T_exp_K, np.log10(n_th_pts), 1)[0]
slope_exp = np.polyfit(1.0 / T_exp_K, np.log10(n_exp), 1)[0]

print(f"{'T (°C)':7s} | {'P_th (Pa)':11s} | {'n_th (cm^-3)':12s} | {'n_exp ± std (cm^-3)':25s} | {'n_exp/n_th':10s}")
print("-" * 76)
for t, p, nt, ne, ue in zip(T_exp_C, P_th_pts, n_th_pts, n_exp, n_exp_err):
    print(f"{t:7.1f} | {p:11.3e} | {nt:12.3e} | ({ne:.3e} ± {ue:.3e}) | {ne/nt:10.3f}")

print(f"\nFattore medio pesato alpha = n_exp / n_th = {alpha_opt:.4f} ± {alpha_err:.4f} (1/alpha = {1/alpha_opt:.2f})")
print(f"Pendenza Arrhenius d(log10 n)/d(1/T): teoria = {slope_th:.1f} K | esperimento = {slope_exp:.1f} K")


# -----------------------------------------------------------------------------
# 3. Grafico di confronto (2 pannelli: scala semi-logaritmica + scala lineare)
# -----------------------------------------------------------------------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.8))

# Pannello sinistro: scala logaritmica (mostra curva teorica esatta, scalata e dati)
ax1.semilogy(T_curve, n_curve_th, 'k-', lw=1.8,
             label='Ideal gas theory (Taylor–Langmuir, Eqs. 12–14)')
ax1.semilogy(T_curve, alpha_opt * n_curve_th, 'b--', lw=1.3,
             label=rf'Theory rescaled ($\alpha = {alpha_opt:.3f}$)')
ax1.errorbar(T_exp_C, n_exp, yerr=n_exp_err, fmt='o', color='tab:red', ecolor='tab:red',
             capsize=4, markersize=6, label=r'Experimental $n_{\mathrm{mean}} \pm \mathrm{std}$')
ax1.axvline(28.85, color='gray', ls=':', lw=1.0, alpha=0.8,
            label=r'Cs melting point ($302\,\mathrm{K}$)')
ax1.set_xlabel(r'Cell temperature $T$ ($^\circ$C)')
ax1.set_ylabel(r'Atomic vapor density $n$ ($\mathrm{cm}^{-3}$)')
ax1.set_title('Vapor Density vs. Temperature (Log Scale)')
ax1.grid(True, which='both', alpha=0.3)
ax1.legend(fontsize=8, loc='lower right')

# Pannello destro: scala lineare (evidenzia l'accordo con l'andamento esponenziale)
ax2.plot(T_curve, alpha_opt * n_curve_th / 1e10, 'b--', lw=1.5,
         label=rf'Rescaled theory ($\alpha \cdot n_{{\mathrm{{th}}}}$, $\alpha = {alpha_opt:.3f}$)')
ax2.errorbar(T_exp_C, n_exp / 1e10, yerr=n_exp_err / 1e10, fmt='o', color='tab:red', ecolor='tab:red',
             capsize=4, markersize=6, label=r'Experimental $n_{\mathrm{mean}} \pm \mathrm{std}$')
ax2.set_xlabel(r'Cell temperature $T$ ($^\circ$C)')
ax2.set_ylabel(r'Atomic vapor density $n$ ($10^{10}\,\mathrm{cm}^{-3}$)')
ax2.set_title('Experimental Trend vs. Rescaled Theory (Linear Scale)')
ax2.grid(True, alpha=0.3)
ax2.legend(fontsize=8, loc='upper left')

fig.tight_layout()
fig.savefig('density_vs_temperature.png', dpi=300)
plt.show()