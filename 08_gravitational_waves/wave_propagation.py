"""Animate the transverse plus polarization of a gravitational wave."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

def main():
    theta = np.linspace(0, 2*np.pi, 24, endpoint=False)
    x, y = np.cos(theta), np.sin(theta)
    fig, ax = plt.subplots()
    ax.set(xlim=(-1.5,1.5), ylim=(-1.5,1.5), aspect='equal', title='Plus polarization (exaggerated strain)')
    ax.plot(x, y, '.', alpha=.25)
    points, = ax.plot(x, y, 'o')
    def update(t):
        h = .4*np.sin(t)
        points.set_data(x*(1+h/2), y*(1-h/2))
        return points,
    animation = FuncAnimation(fig, update, frames=np.linspace(0, 2*np.pi, 120), interval=30, blit=True)
    plt.show()
    return animation

if __name__ == '__main__':
    main()
