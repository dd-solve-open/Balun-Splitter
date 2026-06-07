import numpy as np 
import matplotlib.pyplot as plt
import os

from Enclosure_Compensation import *

folder=f"{os.getcwd()}/Measurements/Balun/"


filename1 = "S11_S21_N1_SPL1-50_S31.s2p"
filename2 = "S11_S21_N1_SPL2-50_S21.s2p"

data1 = np.loadtxt(f"{folder}{filename1}")
data2 = np.loadtxt(f"{folder}{filename2}")

freq = data1[:,0]
S31 = S_param(data1, 3,4)
S21 = S_param(data2, 3,4)

S31_dB = 20*np.log10(np.abs(S31))
S21_dB = 20*np.log10(np.abs(S21))

S31_deg = np.degrees(np.angle(S31))
S21_deg = np.degrees(np.angle(S21))

#* Ssd21 = (S31 - S21) / sqrt(2)
Ssd21 = (S31 - S21) / np.sqrt(2)
#* Ssc21 =(S31 + S21) / sqrt(2)
Ssc21 = (S31 + S21) / np.sqrt(2)
#* CMRR = 20*log10(|Ssd21|/|Ssc21|)
CMRR = 20*np.log10(np.abs(Ssd21) / np.abs(Ssc21))



plt.subplot(2,1,1)
plt.plot(freq*1e-6, S31_dB, label=r"$BAL^+$")
plt.plot(freq*1e-6, S21_dB, label=r"$BAL^-$")
plt.grid()
plt.legend()
plt.xscale("log")
plt.xlabel("frequency [MHz]")
plt.ylabel(r"$S_{21}$ [dB]")
plt.title("Insertion Loss")
plt.xlim(50, 350)
plt.subplot(2,1,2)
plt.plot(freq*1e-6, S31_deg-S21_deg)
plt.grid()
plt.xscale("log")
plt.xlabel("frequency [MHz]")
plt.ylabel(r"$\Delta \Phi$ [deg]")
plt.xlim(50, 350)
plt.tight_layout()

plt.figure()
plt.plot(freq*1e-6, CMRR)
plt.grid()
plt.xscale("log")
plt.xlabel("frequency [MHz]")
plt.ylabel("CMRR [dB]")
plt.title(r"Common Mode Rejection Ratio $20\log_{10}\left(\dfrac{|S_{sd21}|}{|S_{sc21}|}\right)$")
plt.xlim(50, 350)

plt.show()