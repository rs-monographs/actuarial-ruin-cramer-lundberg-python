"""
RS Monographs — Verified Companion Python Script
Lecture: Deriving the Cramér-Lundberg Adjustment Coefficient R from First Principles
Canonical URL: https://rsmonographs.com/learn/cramer-lundberg-adjustment-coefficient-derivation
Interactive Lab: https://rsmonographs.com/labs/cramer-lundberg
"""

import math
import numpy as np
from scipy.optimize import brentq

# Gamma(alpha=2, beta=0.1) claims -> E[X] = 20, Var(X) = 200, E[X^2] = 600
alpha, beta = 2.0, 0.1
lam, theta = 5.0, 0.25
mu = alpha / beta
c = (1.0 + theta) * lam * mu

# 1. Exact closed-form quadratic root for Gamma(2, beta):
# (1 + (1+theta)*2*r/beta)*(1 - r/beta)^2 = 1 -> 500 r^2 - 80 r + 1 = 0
R_exact = (80.0 - math.sqrt(80.0**2 - 4.0 * 500.0 * 1.0)) / (2.0 * 500.0)

# 2. Numerical root-finding cross-check on g(r) = lam*(M_X(r) - 1) - c*r
def g(r):
    mgf = (beta / (beta - r)) ** alpha
    return lam * (mgf - 1.0) - c * r

R_brent = brentq(g, 1e-9, beta - 1e-6)

# 3. Second-order upper bound R < 2*theta*mu / E[X^2] & Monte Carlo martingale check E[e^{-R*U_t}] = e^{-R*u}
E_X2 = alpha * (alpha + 1.0) / (beta ** 2)
R_upper = 2.0 * theta * mu / E_X2

rng = np.random.default_rng(42)
u0, T_check, n_paths = 100.0, 10.0, 50000
N_T = rng.poisson(lam * T_check, size=n_paths)
S_T = np.array([rng.gamma(alpha, 1.0 / beta, size=n).sum() if n > 0 else 0.0 for n in N_T])
U_T = u0 + c * T_check - S_T
martingale_mc = float(np.mean(np.exp(-R_exact * U_T)))
martingale_exact = math.exp(-R_exact * u0)

print(f"Exact quadratic R:         {R_exact:.8f} (Brentq check: {R_brent:.8f})")
print(f"Strict 2nd-order bound:    {R_upper:.8f} (R < bound: {R_exact < R_upper})")
print(f"Lundberg bound at u=100:   {martingale_exact:.6f} ({martingale_exact*100:.3f}%)")
print(f"Martingale E[e^-RU_T] MC:  {martingale_mc:.6f} vs e^-Ru = {martingale_exact:.6f}")
