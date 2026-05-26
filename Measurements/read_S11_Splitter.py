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
filename1 = "branch_up.s2p"
filename2 = "branch_down.s2p"

data1 = np.loadtxt(f"{folder}{filename1}")
data2 = np.loadtxt(f"{folder}{filename2}")

freq = data1[:,0]

S11up = S_param(data1, 1, 2)
S11up_dB = 20*np.log10(abs(S11up))
S11up_phase = np.angle(S11up)

S11dw = S_param(data2, 1, 2)
S11dw_dB = 20*np.log10(abs(S11dw))
S11dw_phase = np.angle(S11dw)

Zinup= 50*(1 + S11up)/(1 - S11up) 


plt.subplot(2,1,1)
plt.plot(freq,S11up_dB, 'b')
plt.plot(freq,S11dw_dB, 'r')
plt.xscale("log")
plt.grid()
plt.xlabel("Frequency [Hz]")
plt.ylabel(r"$S_{11}$ [dB]")
#plt.ylim([-10,-5])

plt.subplot(2,1,2)
#plt.plot(freq,S21up_phase, 'b')
#plt.plot(freq,S21dw_phase, 'r')
plt.plot(freq,np.abs(Zinup), 'r')
#plt.xscale("log")
plt.grid()
plt.xlabel("Frequency [Hz]")
plt.ylabel(r"$Z_{IN}$ [deg]")


plt.tight_layout()
plt.show()