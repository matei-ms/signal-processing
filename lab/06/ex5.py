import numpy as np
import matplotlib.pyplot as plt

fig, axs = plt.subplots(2)
fig.suptitle('Exercițiul 5')

fs = 2000
Nw = 200

t = np.linspace(0, Nw / fs, Nw, endpoint=False)
x = np.sin(2 * np.pi * 100 * t)

def fereastra(Nw):
    return np.ones(Nw)

def hanning(Nw):
    n = np.arange(Nw)

    return 0.5 * (1 - np.cos(2 * np.pi * n / Nw))

axs[0].plot(t, x * fereastra(Nw), color='pink')
axs[0].set_title('Fereastra dreptunghiulara')

axs[1].plot(t, x * hanning(Nw), color='red')
axs[1].set_title('Fereastra Hanning')

for ax in axs.flat:
    ax.set_xlabel('Timp (s)')
    ax.set_ylabel('Amplitudine')
    ax.grid(True)

plt.tight_layout()
plt.savefig('lab/06/ex5.pdf')
plt.show()