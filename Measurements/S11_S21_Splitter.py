import numpy as np 
import matplotlib.pyplot as plt
import os

from Measurements.Scripts.Enclosure_Compensation import *

folder=f"{os.getcwd()}/Measurements/Splitter/"
folder_enc=f"{os.getcwd()}/Measurements/Enclosure/"
file_enc = "S11_S21_single.s2p"
filename1 = "S11_S21_up.s2p"
filename2 = "S22_S12_up.s2p"

data1 = np.loadtxt(f"{folder_enc}{file_enc}")
S11_enc = S_param(data1,1,2)

data2 = np.loadtxt(f"{folder}{filename1}")
S11_nc = S_param(data2,1,2)

folder_meas=f"{os.getcwd()}/Measurements/Splitter/"
folder_enc=f"{os.getcwd()}/Measurements/Enclosure/"
file_enc = "S11_S21_single.s2p"
#* Branch SPL1
filename1 = "S11_S21_up.s2p"
filename2 = "S22_S12_up.s2p"
freq, S11u, _, S21u, _ = compensate(folder_meas, folder_enc, filename1, filename2, file_enc, side="single")
S11u_dB = 20*np.log10(abs(S11u))
S11u_phase = np.angle(S11u)
S21u_dB = 20*np.log10(abs(S21u))
S21u_phase = np.angle(S21u)
#* Branch SPL2
filename1 = "S11_S21_dw.s2p"
filename2 = "S22_S12_dw.s2p"
freq, S11d, _, S21d, _ = compensate(folder_meas, folder_enc, filename1, filename2, file_enc, side="single")
S11d_dB = 20*np.log10(abs(S11d))
S11d_phase = np.angle(S11d)
S21d_dB = 20*np.log10(abs(S21d))
S21d_phase = np.angle(S21d)
#* Zin
Zin1_nc = 50 * (1+S11_nc)/(1-S11_nc)
Zin1_enc = 50 * (1+S11_enc)/(1-S11_enc)
Zin1 = 50 * (1+S11u)/(1-S11u)
Zin2 = 50 * (1+S11d)/(1-S11d)
# Plots
plt.subplot(2,2,1)
plt.plot(freq,S11u_dB, 'r')
plt.plot(freq,S11d_dB, 'k')
plt.xscale("log")
plt.grid()
plt.xlabel("Frequency [Hz]")
plt.ylabel(r"$S_{11}$ [dB]")
plt.legend(["SPL1", "SPL2"])

plt.subplot(2,2,2)
plt.plot(freq,np.degrees(S11u_phase), 'r')
plt.plot(freq,np.degrees(S11d_phase), 'k')
plt.grid()
plt.xlabel("Frequency [Hz]")
plt.ylabel(r"$\Phi_{11}$ [deg]")
plt.legend(["SPL1", "SPL2"])

plt.subplot(2,2,3)
plt.plot(freq,S21u_dB, 'r')
plt.plot(freq,S21d_dB, 'k')
plt.xscale("log")
plt.grid()
plt.xlabel("Frequency [Hz]")
plt.ylabel(r"$S_{21}$ [dB]")
plt.legend(["SPL1", "SPL2"])

plt.subplot(2,2,4)
plt.plot(freq,np.degrees(S21u_phase), 'r')
plt.plot(freq,np.degrees(S21d_phase), 'k')

plt.grid()
plt.xlabel("Frequency [Hz]")
plt.ylabel(r"$\Phi_{21}$ [deg]")
plt.legend(["SPL1", "SPL2"])

plt.tight_layout()

plt.figure()
plt.plot(freq, np.abs(Zin1_nc), 'b')
plt.plot(freq, np.abs(Zin1_enc), 'r')
"""plt.plot(freq, np.abs(Zin1), 'r')
plt.plot(freq, np.abs(Zin2), 'k')"""
"""
tdr = s11_to_tdr(S11_nc)
df = freq[1] - freq[0]
dt = 1/(101*df)
v = 3e8 * (1/(4.3)**0.5)
x = np.arange(101) * dt * v / 2
plt.plot(x, np.abs(tdr))"""

plt.show()