import numpy as np
import matplotlib.pyplot as plt
import time

fig, axs = plt.subplots()
fig.suptitle('Exercițiul 3')

Ns = [10, 100, 1000, 10000, 100000]

timp = {'inmultire directa': [], 'fft': []}

for N in Ns:
    p = np.random.randint(-10, 11, N + 1)
    q = np.random.randint(-10, 11, N + 1)

    # inmultire directa
    
    start = time.perf_counter()

    r = np.convolve(p, q)

    timp['inmultire directa'].append(time.perf_counter() - start)
    
    # fft
    
    start = time.perf_counter()

    L = 2 * N + 1

    P = np.fft.fft(p, L)
    Q = np.fft.fft(q, L)

    rf = np.fft.ifft(P * Q)
    rf = np.round(np.real(rf)).astype(int)

    timp['fft'].append(time.perf_counter() - start)
    
    # print(np.array_equal(r, rf))

axs.plot(Ns, timp['inmultire directa'], color='green', label='inmultire directa')
axs.plot(Ns, timp['fft'], color='cornflowerblue', label='fft')

axs.set_xlabel('N')
axs.set_ylabel('Timp (s)')
axs.set_xscale('log')
axs.set_yscale('log')
axs.legend()
axs.grid(True)

plt.savefig('lab/06/ex3.pdf')
plt.show()