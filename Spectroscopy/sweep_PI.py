import numpy as np
import matplotlib.pyplot as plt

# Dati: corrente in mA, potenza in mW
I = np.array([25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75,
              100.03, 110.03, 120.03, 130.01, 140.02, 150.03,
              160.00, 170.00, 180.01, 190.01, 200.02])
P = np.array([0.0007, 0.00111, 0.00116, 0.00166, 0.00209, 0.00252, 0.0032,
              0.3927, 0.591, 0.788, 0.984,
              1.976, 2.386, 2.803, 3.227, 3.659, 4.099,
              4.545, 4.992, 5.449, 5.91, 6.316])

# Incertezze
err_I = 1.0         # 1 mA
err_P = 0.05 * P    # 5% del valore

# Fit lineare P = a*I + b, solo con i punti da 60 mA in su
sopra = I >= 60
coeff, cov = np.polyfit(I[sopra], P[sopra], 1, cov=True)
a, b = coeff
err_a = np.sqrt(cov[0, 0])
err_b = np.sqrt(cov[1, 1])

# Corrente di soglia: dove la retta vale zero
I_th = -b / a
err_I_th = I_th * np.sqrt((err_a/a)**2 + (err_b/b)**2 - 2*cov[0, 1]/(a*b))

print("a =", a, "+/-", err_a, "mW/mA")
print("b =", b, "+/-", err_b, "mW")
print("I_th =", I_th, "+/-", err_I_th, "mA")

# Grafico
plt.errorbar(I, P, xerr=err_I, yerr=err_P, fmt="o", markersize=4, label="Data")
x = np.array([I_th, 205])
plt.plot(x, a*x + b, label="Linear fit")
plt.xlabel("Current [mA]")
plt.ylabel("Power [mW]")
plt.legend()
plt.grid()
plt.savefig("PI_curve.pdf")
plt.show()