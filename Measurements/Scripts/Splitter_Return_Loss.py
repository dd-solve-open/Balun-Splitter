import numpy as np 
import matplotlib.pyplot as plt
import os

from Enclosure_Compensation import *

folder=f"{os.getcwd()}/Measurements/Splitter/"


filename = "S11_S21_both50_RL.s2p"

data = np.loadtxt(f"{folder}{filename}")

freq = data[:,0]
S11 = S_param(data, 1,2)
Zin = 50 * (1 + S11) / (1 - S11)
S11_dB = 20*np.log10(np.abs(S11))


plt.plot(freq*1e-6, S11_dB)
plt.grid()
plt.title("Return Loss")
plt.xscale("log")
plt.xlabel("frequency [MHz]")
plt.ylabel(r"$S_{11}$ [dB]")
plt.show()