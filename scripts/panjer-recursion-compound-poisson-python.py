"""
RS Monographs — Verified Companion Python Script
Lecture: Panjer Recursion for Compound Aggregate Loss Distributions in Python
Canonical URL: https://rsmonographs.com/learn/panjer-recursion-compound-poisson-python
Interactive Lab: https://rsmonographs.com/labs/cramer-lundberg
"""

import math
import numpy as np

# Compound Poisson(lambda=2.0), discrete severity X in {1, 2, 3} with f = [0, 0.5, 0.3, 0.2]
lam = 2.0
f = [0.0, 0.5, 0.3, 0.2]
N_max = 40

# 1. Exact Panjer recursion (Poisson: a = 0, b = lam)
g = np.zeros(N_max + 1)
g[0] = math.exp(-lam * (1.0 - f[0]))
for x in range(1, N_max + 1):
    s = 0.0
    for j in range(1, min(x, len(f) - 1) + 1):
        s += (lam * j / x) * f[j] * g[x - j]
    g[x] = s

# 2. Exact cross-check via FFT of compound Poisson characteristic function (zero-padded to 256)
M_fft = 256
f_pad = np.zeros(M_fft)
f_pad[:len(f)] = f
g_fft = np.fft.ifft(np.exp(lam * (np.fft.fft(f_pad) - 1.0))).real

# 3. Exact moments & Stop-Loss premium E[(S - 4)_+]
EX = sum(j * f[j] for j in range(len(f)))
EX2 = sum((j ** 2) * f[j] for j in range(len(f)))
ES_exact, VarS_exact = lam * EX, lam * EX2
x_idx = np.arange(N_max + 1)
ES_panjer = float(np.dot(x_idx, g))
VarS_panjer = float(np.dot((x_idx - ES_panjer) ** 2, g))
stop_loss_d4 = ES_exact - 4.0 + sum((4 - x) * g[x] for x in range(4))

print(f"Panjer g_4 = P(S=4):   {g[4]:.8f} (FFT check: {g_fft[4]:.8f}, err={abs(g[4]-g_fft[4]):.2e})")
print(f"Exact E[S] = {ES_exact:.4f} (Panjer: {ES_panjer:.6f}) | Var[S] = {VarS_exact:.4f} (Panjer: {VarS_panjer:.6f})")
print(f"Exact Stop-Loss E[(S-4)_+]: {stop_loss_d4:.6f} | Total prob mass: {g.sum():.8f}")
