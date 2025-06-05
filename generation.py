import numpy as np
import matplotlib.pyplot as plt

# 1. Génération du signal
N = 10000
bits = np.random.randint(0, 2, N)
signal = 2*bits - 1  # BPSK

# 2. Canal bruité
SNR_dB = 5
SNR = 10**(SNR_dB/10)
noise = np.random.normal(0, np.sqrt(1/SNR), N)
received = signal + noise

# 3. Décodage
decoded = (received > 0).astype(int)

# 4. Taux d’erreur
BER = np.mean(decoded != bits)
print(received)
print("Bit Error Rate:", BER)