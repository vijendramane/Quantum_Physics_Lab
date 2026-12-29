"""Leading-order circular binary inspiral waveform, face-on orientation."""
import numpy as np
import matplotlib.pyplot as plt
G = 6.67430e-11
C = 299792458.0
MSUN = 1.98847e30
MPC = 3.085677581e22

def chirp(m1=30, m2=30, distance=400, fs=4096, f_start=25):
    if min(m1,m2,distance,fs,f_start) <= 0:
        raise ValueError('Parameters must be positive')
    mc = (m1*m2)**(3/5)/(m1+m2)**(1/5)*MSUN
    f_end = C**3/(6**1.5*np.pi*G*(m1+m2)*MSUN)
    if not f_start < f_end < fs/2:
        raise ValueError('Require start frequency < ISCO frequency < Nyquist frequency')
    k = 5/256*(G*mc/C**3)**(-5/3)*np.pi**(-8/3)
    duration = k*(f_start**(-8/3)-f_end**(-8/3))
    t = np.arange(0,duration,1/fs)
    f = ((k*f_start**(-8/3)-t)/k)**(-3/8)
    phase = 2*np.pi*np.cumsum(f)/fs
    amplitude = 4*(G*mc)**(5/3)*(np.pi*f)**(2/3)/(C**4*distance*MPC)
    return t, amplitude*np.cos(phase), f

if __name__ == '__main__':
    t,h,f = chirp()
    plt.plot(t,h)
    plt.xlabel('Time (s)'); plt.ylabel('Strain'); plt.title('Binary inspiral chirp'); plt.grid(); plt.show()
