import numpy as np

def qpsk_mod(bits):
    bits = bits.reshape((-1, 2))

    symbols = (2*bits[:, 0]-1) + 1j*(2*bits[:, 1]-1)
    symbols /= np.sqrt(2)

    return symbols


def qpsk_demod(symbols):
    bits = []

    for s in symbols:
        bits.append(1 if s.real > 0 else 0)
        bits.append(1 if s.imag > 0 else 0)

    return np.array(bits)