import numpy as np 
import matplotlib.pyplot as plt
import os

from S_T_matrix_transformations import *

def S_param(data, r,i):
    S_real = data[:,r]
    S_imag = data[:,i]
    S = S_real +1j*S_imag
    return S 

def enclosure_removal(Tmeas, Tenc, side="single"):
    #* VNA → enclosure → DUT → enclosure → VNA
    Tenc_inv = np.linalg.inv(Tenc)
    if side== "single":
        return Tenc_inv @ Tmeas
    elif side == "both": 
        return  Tenc_inv @ Tmeas @ Tenc_inv

def compensate(folder_meas, folder_enc, file_data12, file_data21, file_enc, side):

    data1 = np.loadtxt(f"{folder_meas}{file_data12}")
    data2 = np.loadtxt(f"{folder_meas}{file_data21}")
    data_enc = np.loadtxt(f"{folder_enc}{file_enc}")
    # get frequency axis
    freq = data1[:,0]

    #* S measured
    S11 = S_param(data1, 1, 2)
    S21 = S_param(data1, 3, 4)
    S22 = S_param(data2, 1, 2)
    S12 = S_param(data2, 3, 4)

    #* S enclosure
    S11_enc = S_param(data_enc, 1, 2)
    S21_enc = S_param(data_enc, 3, 4)
    S22_enc = S_param(data_enc, 1, 2)
    S12_enc = S_param(data_enc, 3, 4)

    #* Convert to T-Matrix
    Tmeas = S_to_T(S11, S12, S21, S22)
    Tenc = S_to_T(S11_enc, S12_enc, S21_enc, S22_enc)

    #* Compensation
    Tdut = enclosure_removal(Tmeas, Tenc, side)
    #* Convert to S-Matrix
    S11c, S12c, S21c, S22c = T_to_S(Tdut)
    return freq, S11c, S12c, S21c, S22c

def s11_to_tdr(S11, window=True):

    N = len(S11)

    if window:
        S11 = S11 * np.hanning(N)

    tdr = np.fft.ifft(S11)

    tdr = np.fft.fftshift(tdr)

    return tdr


if __name__=="__main__":

    folder_meas=f"{os.getcwd()}/Measurements/Splitter/"
    folder_enc=f"{os.getcwd()}/Measurements/Enclosure/"
    file_enc = "S11_S21_single.s2p"
    filename1 = "S11_S21_up.s2p"
    filename2 = "S22_S12_up.s2p"

    freq, S11c, S12c, S21c, S22c = compensate(folder_meas, folder_enc, filename1, filename2, file_enc)

    S11c_dB = 20*np.log10(abs(S11c))
    S11c_phase = np.angle(S11c)

    S21c_dB = 20*np.log10(abs(S21c))
    S21c_phase = np.angle(S21c)

    plt.subplot(2,2,1)
    plt.plot(freq,S11c_dB, 'k')
    plt.xscale("log")
    plt.grid()
    plt.xlabel("Frequency [Hz]")
    plt.ylabel(r"$S_{11}$ [dB]")

    plt.subplot(2,2,2)
    plt.plot(freq,np.degrees(S11c_phase), 'k')
    plt.grid()
    plt.xlabel("Frequency [Hz]")
    plt.ylabel(r"$\Phi_{11}$ [deg]")

    plt.subplot(2,2,3)
    plt.plot(freq,S21c_dB, 'k')
    plt.xscale("log")
    plt.grid()
    plt.xlabel("Frequency [Hz]")
    plt.ylabel(r"$S_{21}$ [dB]")

    plt.subplot(2,2,4)
    plt.plot(freq,np.degrees(S21c_phase), 'k')

    plt.grid()
    plt.xlabel("Frequency [Hz]")
    plt.ylabel(r"$\Phi_{21}$ [deg]")

    plt.tight_layout()
    plt.show()