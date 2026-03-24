import numpy as np
import matplotlib.pyplot as plt
from scipy import signal, fft
import os

# параметри варіанту 3
n = 500
Fs = 1000
F_max = 7

# створення папки figures
os.makedirs("figures", exist_ok=True)

# 1. генерація випадкового сигналу
random_signal = np.random.normal(0, 10, n)

# 2. часові відліки
t = np.arange(n) / Fs

# 3. нормована частота
w = F_max / (Fs / 2)

# 4. фільтр низьких частот
sos = signal.butter(3, w, 'low', output='sos')

# 5. фільтрація сигналу
filtered_signal = signal.sosfiltfilt(sos, random_signal)

# функція для побудови графіків
def plot_graph(x, y, title, xlabel, ylabel, filename):
    fig, ax = plt.subplots(figsize=(21/2.54, 14/2.54))
    ax.plot(x, y, linewidth=1)
    ax.set_xlabel(xlabel, fontsize=14)
    ax.set_ylabel(ylabel, fontsize=14)
    plt.title(title, fontsize=14)
    fig.savefig(f'./figures/{filename}.png', dpi=600)
    plt.close()

# 6. графік сигналу
plot_graph(t, filtered_signal,
           "Filtered Signal",
           "Time (s)",
           "Amplitude",
           "signal")

# 7. спектр сигналу
spectrum = fft.fft(filtered_signal)
spectrum = np.abs(fft.fftshift(spectrum))

# 8. частотні відліки
freqs = fft.fftfreq(n, 1/Fs)
freqs = fft.fftshift(freqs)

# 9. графік спектру
plot_graph(freqs, spectrum,
           "Spectrum",
           "Frequency (Hz)",
           "Magnitude",
           "spectrum")
plt.show()