import numpy as np 
import matplotlib.pyplot as plt
import os

def S_param(data, r,i):
    S_real = data[:,r]
    S_imag = data[:,i]
    S = S_real +1j*S_imag
    return S 

print(os.getcwd())
folder=f"{os.getcwd()}/Measurements/Splitter/"
filename = "S11_S21_dw.s2p"

data = np.loadtxt(f"{folder}{filename}")

freq = data[:,0]


S11 = S_param(data, 1, 2)
S11_dB = 20*np.log10(abs(S11))
S11_phase = np.angle(S11)


S21 = S_param(data, 3, 4)
S21_dB = 20*np.log10(abs(S21))
S21_phase = np.angle(S21)

plt.subplot(2,2,1)
plt.plot(freq,S11_dB, 'r')
plt.xscale("log")
plt.grid()
plt.xlabel("Frequency [Hz]")
plt.ylabel(r"$S_{11}$ [dB]")

plt.subplot(2,2,2)
plt.plot(freq,S11_phase, 'k')
#plt.xscale("log")
plt.grid()
plt.xlabel("Frequency [Hz]")
plt.ylabel(r"$\Phi_{11}$ [rad]")

plt.subplot(2,2,3)
plt.plot(freq*1e-9,S21_dB)
plt.xscale("log")
plt.grid()
plt.xlabel("Frequency [GHz]")
plt.ylabel(r"$S_{21}$ [dB]")
plt.ylim([-10,-5])

plt.subplot(2,2,4)
plt.plot(freq,S21_phase, 'orange')
#plt.xscale("log")
plt.grid()
plt.xlabel("Frequency [Hz]")
plt.ylabel(r"$\Phi_{21}$ [rad]")

plt.tight_layout()
plt.show()