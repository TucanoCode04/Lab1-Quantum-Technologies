import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.signal import savgol_filter

df = pd.read_csv('./oscilloscope_data/csv_full_sweep.csv',skiprows=12,names=['seconds','laser','channel2'])

y_smooth = savgol_filter(df['laser'], window_length=51, polyorder=3)
plt.figure(figsize=(8,5))
plt.plot(df['seconds'],y_smooth,'-',color='red',label='Detector response',lw=0.6)
plt.xlabel('Time (us)')
plt.ylabel('Voltage (V)')
plt.legend()
plt.tight_layout()
plt.show()