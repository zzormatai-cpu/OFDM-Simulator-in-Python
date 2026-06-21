from ofdm import OFDMSystem
import matplotlib.pyplot as plt
import numpy as np

ofdm = OFDMSystem(N=64, cp_len=16)

snr_range = range(0, 21, 2)
ber_list = []

for snr in snr_range:
    ber_val = ofdm.simulate(snr)
    ber_list.append(ber_val)
    print(f"SNR: {snr} dB -> BER: {ber_val}")

plt.plot(snr_range, ber_list, marker='o')
plt.xlabel("SNR (dB)")
plt.ylabel("BER")
plt.title("OFDM BER vs SNR")
plt.grid()
plt.show()