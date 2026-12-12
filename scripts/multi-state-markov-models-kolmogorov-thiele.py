"""
RS Monographs — Verified Companion Python Script
Lecture: Multi-State Markov Actuarial Models: Kolmogorov Equations & Thiele's ODE
Canonical URL: https://rsmonographs.com/learn/multi-state-markov-models-kolmogorov-thiele
Interactive Lab: https://rsmonographs.com/labs/markov-chains
"""

import math
import numpy as np
from scipy.linalg import expm
from scipy.integrate import solve_ivp

# 3-state Healthy (0) - Disabled (1) - Dead (2) Markov generator Q
mu01, mu02, mu10, mu12 = 0.03, 0.01, 0.05, 0.06
Q = np.array([
    [-(mu01 + mu02),  mu01,          mu02],
    [ mu10,          -(mu10 + mu12), mu12],
    [ 0.0,            0.0,           0.0 ],
])

# 1. Exact 5-year transition matrix via Matrix Exponential exp(5 * Q)
T = 5.0
P5 = expm(T * Q)

# 2. Exact closed-form eigenvalue cross-check for active 2x2 sub-block Q_AA
Q_AA = Q[:2, :2]
eigvals, eigvecs = np.linalg.eig(Q_AA)
P5_eig = eigvecs @ np.diag(np.exp(T * eigvals)) @ np.linalg.inv(eigvecs)

# 3. Thiele's ODE backward integration (5-yr DI policy: B1=1000/yr while disabled, S02=S12=0, P0=40/yr, delta=0.04)
delta, P0, B1 = 0.04, 40.0, 1000.0
def thiele_rhs(t, V):
    V0, V1 = V
    dV0 = delta * V0 + P0 - mu01 * (V1 - V0) - mu02 * (0.0 - V0)
    dV1 = delta * V1 - B1 - mu10 * (V0 - V1) - mu12 * (0.0 - V1)
    return [dV0, dV1]

sol = solve_ivp(thiele_rhs, [T, 0.0], [0.0, 0.0], rtol=1e-10, atol=1e-12)
V0_0, V1_0 = sol.y[:, -1]

print(f"Exact 5-yr transition 5p01 (expm): {P5[0, 1]:.6f} (Eig check: {P5_eig[0, 1]:.6f})")
print(f"5-yr Healthy->Healthy 5p00:        {P5[0, 0]:.6f} | 5p02 (Dead): {P5[0, 2]:.6f}")
print(f"Row-sum stochasticity check:       {P5[0].sum():.10f}")
print(f"Thiele t=0 Reserves (P0=40):       V0(0) = {V0_0:+.4f} | V1(0) = {V1_0:+.4f}")
