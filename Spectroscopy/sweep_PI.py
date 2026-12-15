import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

# Data: current in mA, power in mW
I = np.array([25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75,
              100.03, 110.03, 120.03, 130.01, 140.02, 150.03,
              160.00, 170.00, 180.01, 190.01, 200.02])
P = np.array([0.0007, 0.00111, 0.00116, 0.00166, 0.00209, 0.00252, 0.0032,
              0.3927, 0.591, 0.788, 0.984,
              1.976, 2.386, 2.803, 3.227, 3.659, 4.099,
              4.545, 4.992, 5.449, 5.91, 6.316])

# Uncertainties
err_I = 0.1          # mA, from the datasheet of the current controller
err_P = 0.03 * P     # 3% of the measured power

# Model: below threshold the power is constant (P0, almost zero),
# above threshold it grows linearly with slope a
def model(I, I_th, a, P0):
    return P0 + a * np.maximum(0, I - I_th)

# Fit on all the points; p0 contains the starting values for the fit
par, cov = curve_fit(model, I, P, p0=[55, 0.04, 0])
I_th, a, P0 = par
err_I_th, err_a, err_P0 = np.sqrt(np.diag(cov))

# Total uncertainty on the threshold: fit error and current controller
# uncertainty, added in quadrature
err_I_th_tot = np.sqrt(err_I_th**2 + err_I**2)

print(f"I_th = {I_th:.2f} +/- {err_I_th_tot:.2f} mA")
print(f"a    = {a:.5f} +/- {err_a:.5f} mW/mA")
print(f"P0   = {P0:.4f} +/- {err_P0:.4f} mW")

# Plot: data with error bars, fit curve and threshold current
plt.errorbar(I, P, xerr=err_I, yerr=err_P, fmt="o", markersize=4, label="Data")
x = np.linspace(20, 205, 1000)
plt.plot(x, model(x, *par), label="Fit")
plt.axvline(I_th, linestyle="--", color="gray", label="Threshold")
plt.xlabel("Current [mA]")
plt.ylabel("Power [mW]")
plt.legend()
plt.grid()
plt.savefig("Polt_P_I.png", dpi=300)
plt.show()