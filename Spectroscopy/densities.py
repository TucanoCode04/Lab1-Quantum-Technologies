import numpy as np
from scipy import constants

def d_s(t):
    log_ps = 12.6709 - np.log10(t) - 4150/t
    ps = 10**(log_ps)
    return ps / (constants.k * t)

def d_l(t):
    log_pl = 13.178 - 1.35*np.log10(t) - 4041/t
    pl = 10**(log_pl)
    return pl / (constants.k *t)

temps = np.array([23, 29, 34, 49, 44])
temps = temps + 273.15

print('Theoretical values of densities using the ideal gas law\nTEMPERATURE DENSITY')
for t in temps:
    if t<302:
        print(f'{t}K    {d_s(t)}m^-3')
    else:
        print(f'{t}K    {d_l(t)}m^-3')