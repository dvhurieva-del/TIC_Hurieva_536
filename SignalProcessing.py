import numpy as np
import matplotlib.pyplot as plt
from scipy.fft import fft, fftshift, fftfreq
from scipy import signal
import os

# ========================
# ПАРАМЕТРИ (ВАРІАНТ 3)
# ========================
n = 500
Fs = 1000
F_max = 7
F_filter = 14

# створення папки для графіків
os.makedirs("figures", exist_ok=True)

t = np.arange(n) / Fs

# ========================
# ГЕНЕРАЦІЯ СИГНАЛУ
# ========================
np.random.seed(0)
signal_original = np.random.randn(n)

w = F_max / (Fs / 2)
sos = signal.butter(3, w, 'low', output='sos')
signal_original = signal.sosfiltfilt(sos, signal_original)

# ========================
# ОСНОВНИЙ ЦИКЛ
# ========================
Dt_values = [2, 4, 8, 16]

discrete_signals = []
discrete_spectrums = []
restored_signals = []
variances = []
snr_values = []

for Dt in Dt_values:
    # дискретизація
    discrete_signal = np.zeros(n)
    for i in range(0, n // Dt):
        discrete_signal[i * Dt] = signal_original[i * Dt]

    discrete_signals.append(discrete_signal)

    # спектр
    spectrum = np.abs(fftshift(fft(discrete_signal)))
    discrete_spectrums.append(spectrum)

    # відновлення
    w_filter = F_filter / (Fs / 2)
    sos_filter = signal.butter(3, w_filter, 'low', output='sos')
    restored = signal.sosfiltfilt(sos_filter, discrete_signal)
    restored_signals.append(restored)

    # похибка
    error = restored - signal_original
    var_signal = np.var(signal_original)
    var_error = np.var(error)

    variances.append(var_error)
    snr_values.append(var_signal / var_error)

# ========================
# ГРАФІКИ
# ========================

# 1. Дискретні сигнали
fig, ax = plt.subplots(2, 2, figsize=(21/2.54, 14/2.54))
s = 0
for i in range(2):
    for j in range(2):
        ax[i][j].plot(t, discrete_signals[s], linewidth=1)
        ax[i][j].set_title(f"Dt = {Dt_values[s]}")
        s += 1

fig.supxlabel("Time")
fig.supylabel("Amplitude")
fig.suptitle("Discrete Signals")
plt.savefig('./figures/discrete_signals.png', dpi=600)
plt.close()

# 2. Спектри
freqs = fftshift(fftfreq(n, 1/Fs))

fig, ax = plt.subplots(2, 2, figsize=(21/2.54, 14/2.54))
s = 0
for i in range(2):
    for j in range(2):
        ax[i][j].plot(freqs, discrete_spectrums[s], linewidth=1)
        ax[i][j].set_title(f"Dt = {Dt_values[s]}")
        s += 1

fig.supxlabel("Frequency")
fig.supylabel("Amplitude")
fig.suptitle("Spectrums")
plt.savefig('./figures/spectrums.png', dpi=600)
plt.close()

# 3. Відновлені сигнали
fig, ax = plt.subplots(2, 2, figsize=(21/2.54, 14/2.54))
s = 0
for i in range(2):
    for j in range(2):
        ax[i][j].plot(t, restored_signals[s], linewidth=1)
        ax[i][j].set_title(f"Dt = {Dt_values[s]}")
        s += 1

fig.supxlabel("Time")
fig.supylabel("Amplitude")
fig.suptitle("Restored Signals")
plt.savefig('./figures/restored_signals.png', dpi=600)
plt.close()

# 4. Дисперсія
plt.figure()
plt.plot(Dt_values, variances, marker='o')
plt.xlabel("Dt")
plt.ylabel("Variance")
plt.title("Variance vs Dt")
plt.savefig('./figures/variance.png', dpi=600)
plt.close()

# 5. SNR
plt.figure()
plt.plot(Dt_values, snr_values, marker='o')
plt.xlabel("Dt")
plt.ylabel("SNR")
plt.title("SNR vs Dt")
plt.savefig('./figures/snr.png', dpi=600)
plt.close()

print("Готово! Графіки збережені у папці figures")