import numpy as np 
import matplotlib.pyplot as plt
import os

from Enclosure_Compensation import *

folder=f"{os.getcwd()}/Measurements/Splitter/"


filename1 = "S11_S21_SPL2-50_ORL.s2p"
filename2 = "S11_S21_SPL1-50_ORL.s2p"

spl2 = np.loadtxt(f"{folder}{filename2}")
spl1 = np.loadtxt(f"{folder}{filename1}")

freq = spl1[:,0]
S21_1 = S_param(spl1, 1,2)
S21_2 = S_param(spl2, 1,2)

S21_1_dB = 20*np.log10(np.abs(S21_1))
S21_2_dB = 20*np.log10(np.abs(S21_2))

S21_1_deg = np.degrees(np.angle(S21_1))
S21_2_deg = np.degrees(np.angle(S21_2))

plt.subplot(2,1,1)
plt.plot(freq*1e-6, S21_1_dB, label=r"$OUT_1$")
plt.plot(freq*1e-6, S21_2_dB, label=r"$OUT_2$")
plt.grid()
plt.legend()
plt.xscale("log")
plt.xlabel("frequency [MHz]")
plt.ylabel(r"$S_{21}$ [dB]")
plt.title("Output return Loss")

plt.subplot(2,1,2)
plt.plot(freq*1e-6, S21_1_deg, label=r"$OUT_1$")
plt.plot(freq*1e-6, S21_2_deg, label=r"$OUT_2$")
plt.grid()
plt.legend()
plt.xscale("log")
plt.xlabel("frequency [MHz]")
plt.ylabel(r"$\Phi_{21}$ [deg]")
plt.tight_layout()


plt.show()