"""
RS Monographs — Verified Companion Python Script
Lecture: Exact Ultimate Ruin Probability for Exponential & Mixture Claims
Canonical URL: https://rsmonographs.com/learn/exact-ruin-probability-exponential-claims
Interactive Lab: https://rsmonographs.com/labs/cramer-lundberg
"""

import math
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad

# 2-component exponential mixture: p=0.6 Exp(beta1=0.5) + 0.4 Exp(beta2=0.1), theta=0.25
p, b1, b2 = 0.6, 0.5, 0.1
theta, u_target = 0.25, 20.0
mu = p / b1 + (1.0 - p) / b2  # 5.2

# 1. Solve D(-r) = 1 + theta - (p/mu)/(b1 - r) - ((1-p)/mu)/(b2 - r) = 0 for R1, R2
def D_neg(r):
    return (1.0 + theta) - (p / mu) / (b1 - r) - ((1.0 - p) / mu) / (b2 - r)

R1 = brentq(D_neg, 1e-9, b2 - 1e-6)
R2 = brentq(D_neg, b2 + 1e-6, b1 - 1e-6)

def D_prime_neg(r):
    return (p / mu) / ((b1 - r) ** 2) + ((1.0 - p) / mu) / ((b2 - r) ** 2)

C1 = theta / (R1 * D_prime_neg(R1))
C2 = theta / (R2 * D_prime_neg(R2))

def psi_exact(u):
    return C1 * math.exp(-R1 * u) + C2 * math.exp(-R2 * u)

# 2. Cross-check against the Pollaczek-Khinchine renewal integral equation at u = 20
def f_I(x):
    return (p * math.exp(-b1 * x) + (1.0 - p) * math.exp(-b2 * x)) / mu

F_I_bar_u = (p / b1 * math.exp(-b1 * u_target) + (1.0 - p) / b2 * math.exp(-b2 * u_target)) / mu
conv_val, _ = quad(lambda x: psi_exact(u_target - x) * f_I(x), 0.0, u_target)
rhs_check = (F_I_bar_u + conv_val) / (1.0 + theta)

print(f"Roots: R1 = {R1:.6f}, R2 = {R2:.6f} | Weights: C1 = {C1:.6f}, C2 = {C2:.6f}")
print(f"Boundary check psi(0) = C1+C2: {C1+C2:.6f} (exact 1/(1+theta) = {1/(1+theta):.6f})")
print(f"Exact psi(20):                 {psi_exact(u_target):.6f} ({psi_exact(u_target)*100:.4f}%)")
print(f"Renewal integral RHS check:    {rhs_check:.6f} (abs err = {abs(psi_exact(u_target)-rhs_check):.2e})")
