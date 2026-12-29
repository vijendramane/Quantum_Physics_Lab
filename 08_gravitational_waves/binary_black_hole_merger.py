"""Approximate inspiral trajectory; terminates at the ISCO, before merger."""
import numpy as np
import matplotlib.pyplot as plt
from chirp_signal import chirp, G, C, MSUN

def main():
    m1,m2 = 30,30
    t,_,f = chirp(m1,m2)
    separation = (G*(m1+m2)*MSUN/(np.pi*f)**2)**(1/3)
    angle = np.cumsum(np.pi*f)/4096
    x,y = separation*np.cos(angle)/1000,separation*np.sin(angle)/1000
    plt.plot(x*m2/(m1+m2),y*m2/(m1+m2),label='Black hole 1')
    plt.plot(-x*m1/(m1+m2),-y*m1/(m1+m2),label='Black hole 2')
    plt.axis('equal'); plt.xlabel('x (km)'); plt.ylabel('y (km)'); plt.title('Approximate binary inspiral'); plt.legend(); plt.show()

if __name__ == '__main__': main()
