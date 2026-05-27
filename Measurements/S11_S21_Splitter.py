import numpy as np 
import matplotlib.pyplot as plt
import os

from Enclosure_Compensation import *

folder=f"{os.getcwd()}/Measurements/Splitter/"
folder_enc=f"{os.getcwd()}/Measurements/Enclosure/"
file_enc = "S11_S21_single.s2p"
filename1 = "S11_S21_up.s2p"
filename2 = "S22_S12_up.s2p"

folder_meas=f"{os.getcwd()}/Measurements/Splitter/"
folder_enc=f"{os.getcwd()}/Measurements/Enclosure/"
file_enc = "S11_S21_single.s2p"
#* Branch up
filename1 = "S11_S21_up.s2p"
filename2 = "S22_S12_up.s2p"
freq, S11u, _, S21u, _ = compensate(folder_meas, folder_enc, filename1, filename2, file_enc)
S11u_dB = 20*np.log10(abs(S11u))
S11u_phase = np.angle(S11u)
S21u_dB = 20*np.log10(abs(S21u))
S21u_phase = np.angle(S21u)
#* Branch down
filename1 = "S11_S21_dw.s2p"
filename2 = "S22_S12_dw.s2p"
freq, S11d, _, S21d, _ = compensate(folder_meas, folder_enc, filename1, filename2, file_enc)
S11d_dB = 20*np.log10(abs(S11d))
S11d_phase = np.angle(S11d)
S21d_dB = 20*np.log10(abs(S21d))
S21d_phase = np.angle(S21d)

# Plots
plt.subplot(2,2,1)
plt.plot(freq,S11u_dB, 'r')
plt.plot(freq,S11d_dB, 'k')
plt.xscale("log")
plt.grid()
plt.xlabel("Frequency [Hz]")
plt.ylabel(r"$S_{11}$ [dB]")
plt.legend(["up", "down"])

plt.subplot(2,2,2)
plt.plot(freq,np.degrees(S11u_phase), 'r')
plt.plot(freq,np.degrees(S11d_phase), 'k')
plt.grid()
plt.xlabel("Frequency [Hz]")
plt.ylabel(r"$\Phi_{11}$ [deg]")
plt.legend(["up", "down"])

plt.subplot(2,2,3)
plt.plot(freq,S21u_dB, 'r')
plt.plot(freq,S21d_dB, 'k')
plt.xscale("log")
plt.grid()
plt.xlabel("Frequency [Hz]")
plt.ylabel(r"$S_{21}$ [dB]")
plt.legend(["up", "down"])

plt.subplot(2,2,4)
plt.plot(freq,np.degrees(S21u_phase), 'r')
plt.plot(freq,np.degrees(S21d_phase), 'k')

plt.grid()
plt.xlabel("Frequency [Hz]")
plt.ylabel(r"$\Phi_{21}$ [deg]")
plt.legend(["up", "down"])

plt.tight_layout()
plt.show()