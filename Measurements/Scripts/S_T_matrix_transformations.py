
import numpy as np 


def S_to_A(S11, S12, S21, S22):
    eps = 1e-15
    S21 = np.where(np.abs(S21)<eps, eps, S21)
    return ((1 + S11) * ( 1 - S22) + S12*S21) / (2*S21)

def S_to_B(S11, S12, S21, S22, Z0):
    eps = 1e-15
    S21 = np.where(np.abs(S21)<eps, eps, S21)
    return Z0 * ((1 + S11)*(1 + S22) - S12*S21)/(2*S21)

def S_to_C(S11, S12, S21, S22, Z0):
    eps = 1e-15
    S21 = np.where(np.abs(S21)<eps, eps, S21)
    return ((1 - S11)*(1 - S22) - S12*S21)/(2*S21*Z0)

def S_to_D(S11, S12, S21, S22):
    eps = 1e-15
    S21 = np.where(np.abs(S21)<eps, eps, S21)
    return ((1 - S11) * ( 1 + S22) + S12*S21) / (2*S21)


def S_to_T(S11, S12, S21, S22, Z0=50):
    
    A = S_to_A(S11, S12, S21, S22)
    B = S_to_B(S11, S12, S21, S22, Z0)
    C = S_to_C(S11, S12, S21, S22, Z0)
    D = S_to_D(S11, S12, S21, S22)

    N = len(A)

    T = np.zeros((N, 2, 2), dtype=complex)
    T[:,0,0] = A
    T[:,0,1] = B
    T[:,1,0] = C
    T[:,1,1] = D
    return T

def enclosure_removal(Tmeas, Tenc, side="single"):
    #* VNA → enclosure → DUT → enclosure → VNA
    Tenc_inv = np.linalg.inv(Tenc)
    if side== "single":
        return Tenc_inv @ Tmeas
    elif side == "both": 
        return  Tenc_inv @ Tmeas @ Tenc_inv

def T_to_S(T, Z0=50):

    A = T[:,0,0]
    B = T[:,0,1]
    C = T[:,1,0]
    D = T[:,1,1]
    den = A + B/Z0 + C*Z0 + D

    S11 = (A + B/Z0 - C*Z0 - D)/den

    S21 = 2/den

    S12 = 2*(A*D - B*C)/den

    S22 = (-A + B/Z0 - C*Z0 + D)/den

    return S11, S12, S21, S22