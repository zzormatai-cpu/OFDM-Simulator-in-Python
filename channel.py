import numpy as np

def awgn(signal, snr_db):
    snr_linear = 10 ** (snr_db / 10)

    power_signal = np.mean(np.abs(signal)**2)
    noise_power = power_signal / snr_linear

    noise = np.sqrt(noise_power/2) * (
        np.random.randn(len(signal)) + 1j*np.random.randn(len(signal))
    )

    return signal + noise