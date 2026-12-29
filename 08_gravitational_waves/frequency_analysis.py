"""Analyze the frequency evolution of an inspiral using an STFT."""
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import stft
from chirp_signal import chirp

def main():
    t,h,_ = chirp()
    f,ts,z = stft(h/np.max(np.abs(h)),fs=4096,nperseg=512,noverlap=480)
    power = 20*np.log10(np.maximum(np.abs(z),1e-8))
    plt.pcolormesh(ts,f,power,shading='auto',vmin=-60,vmax=0)
    plt.ylim(0,150); plt.xlabel('Time (s)'); plt.ylabel('Frequency (Hz)'); plt.colorbar(label='Relative magnitude (dB)'); plt.title('Inspiral spectrogram'); plt.show()

if __name__ == '__main__': main()
