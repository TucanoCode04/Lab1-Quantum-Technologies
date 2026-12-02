import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.signal import savgol_filter

#read data for fixed temp
sub_23 = pd.read_csv('./oscilloscope_data/temp_fixed/CSV24_NEW_SUB.csv',skiprows=12,names=['seconds','dc','channel2','ac'])
dopp_23 = pd.read_csv('./oscilloscope_data/temp_fixed/CSV24_NEW.csv',skiprows=12,names=['seconds','dc','channel2','ac'])

#read data for temp changing
#sub_29 = pd.read_csv('./oscilloscope_data/temp_changing/sub_doppler_29.csv',skiprows=12,names=['seconds','dc','channel2','ac'])
#dopp_29 = pd.read_csv('./oscilloscope_data/temp_changing/doppler_29.csv',skiprows=12,names=['seconds','dc','channel2','ac'])
sub_34 = pd.read_csv('./oscilloscope_data/temp_changing/CSV29_.csv',skiprows=12,names=['seconds','dc','channel2','ac'])
dopp_34 = pd.read_csv('./oscilloscope_data/temp_changing/CSV29_SUB.csv',skiprows=12,names=['seconds','dc','channel2','ac'])


t = sub_23['seconds']
V_sub = sub_23['dc']
V_dopp = dopp_23['dc']
mask =  ((t > 0.26190) & (t < 0.28414))
coeff_sub = np.polyfit(t[mask], V_sub[mask], deg=1)
coeff_dop = np.polyfit(t[mask], V_dopp[mask], deg=1)
baseline_sub = np.polyval(coeff_sub, t)
baseline_dop = np.polyval(coeff_dop, t)







#plot
#df = sub_34 #choose which file visualize (only for now)
y_smooth_sub = savgol_filter(sub_23['dc'], window_length=51, polyorder=3)
y_smooth_dop = savgol_filter(dopp_23['dc'], window_length=51, polyorder=3)
G_sub = y_smooth_sub / baseline_sub
G_dop = y_smooth_dop / baseline_dop
pisellini = G_sub - G_dop
plt.figure(figsize=(8,5))
plt.plot(t,pisellini)
#plt.plot(t,G_sub,'-',label='Experimental Sub',lw=0.6)
#plt.plot(t,baseline_sub,color='green', label='Fit Sub')
#plt.plot(t,y_smooth_sub,color='green', label='Fit Sub')

#plt.plot(t,G_dop,'-',label='Experimental Dop',lw=0.6)
#plt.plot(t,baseline_dop,color='green',label='Fit Dopp')


plt.xlabel('Time (us)')
plt.ylabel('Voltage (V)')
plt.legend()
plt.tight_layout()
plt.show()