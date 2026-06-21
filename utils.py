import numpy as np

def ber(bits_tx, bits_rx):

    bits_tx = bits_tx[:len(bits_rx)]

    errors = np.sum(bits_tx != bits_rx)

    return errors / len(bits_tx)