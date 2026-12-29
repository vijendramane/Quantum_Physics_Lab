"""Ideal Michelson interferometer phase response, without optical cavities."""
import numpy as np
import matplotlib.pyplot as plt
from chirp_signal import chirp

def main():
    t,h,_ = chirp()
    L,wavelength = 4000,1064e-9
    phase = 4*np.pi*L*h/wavelength
    plt.plot(t,phase); plt.xlabel('Time (s)'); plt.ylabel('Differential phase (rad)'); plt.title('Ideal interferometer response'); plt.grid(); plt.show()

if __name__ == '__main__': main()
