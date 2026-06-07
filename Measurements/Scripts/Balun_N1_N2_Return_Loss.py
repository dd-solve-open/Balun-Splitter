import numpy as np 
import matplotlib.pyplot as plt
import os

from Enclosure_Compensation import *

folder=f"{os.getcwd()}/Measurements/Balun/"


filename1 = "S11_S21_100diff_N1_RL.s2p"
filename2 = "S11_S21_200diff_N2_RL.s2p"

data1 = np.loadtxt(f"{folder}{filename1}")
data2 = np.loadtxt(f"{folder}{filename2}")

freq = data1[:,0]
S11_N1 = S_param(data1, 1,2)
S11_N2 = S_param(data2, 1,2)
Zin_N1 = 50 * (1+ S11_N1) / (1 - S11_N1)
Zin_N2 = 50 * (1+ S11_N2) / (1 - S11_N2)
S11_dB_N1 = 20*np.log10(np.abs(S11_N1))
S11_dB_N2 = 20*np.log10(np.abs(S11_N2))


plt.plot(freq*1e-6, S11_dB_N1, label=r"$N=1$")
plt.plot(freq*1e-6, S11_dB_N2, label=r"$N=2$")
plt.grid()
plt.title("Return Loss")
plt.xscale("log")
plt.xlabel("frequency [MHz]")
plt.ylabel(r"$S_{11}$ [dB]")
plt.legend()
plt.show()