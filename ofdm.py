import numpy as np
from modulation import qpsk_mod, qpsk_demod
from channel import awgn
from utils import ber

class OFDMSystem:

    def __init__(self, N=64, cp_len=16):
        self.N = N
        self.cp_len = cp_len

    def transmitter(self, bits):

        symbols = qpsk_mod(bits)

        # padding
        if len(symbols) < self.N:
            symbols = np.pad(symbols, (0, self.N - len(symbols)))

        # IFFT
        ofdm_time = np.fft.ifft(symbols)

        # cyclic prefix
        cp = ofdm_time[-self.cp_len:]

        tx_signal = np.concatenate([cp, ofdm_time])

        return tx_signal

    def receiver(self, rx_signal):

        rx_signal = rx_signal[self.cp_len:]  # remove CP

        freq_signal = np.fft.fft(rx_signal)

        bits = qpsk_demod(freq_signal)

        return bits

    def simulate(self, snr_db):

        bits = np.random.randint(0, 2, self.N * 2)

        tx = self.transmitter(bits)

        rx = awgn(tx, snr_db)

        bits_hat = self.receiver(rx)

        return ber(bits[:len(bits_hat)], bits_hat)