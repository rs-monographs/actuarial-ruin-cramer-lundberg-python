"""
RS Monographs — Verified Companion Python Script
Lecture: Actuarial Present Value (APV) & Variance via the Rule of Moments
Canonical URL: https://rsmonographs.com/learn/actuarial-present-value-rule-of-moments-variance
Interactive Lab: https://rsmonographs.com/labs/actuarial-life-tables
"""

import math
import numpy as np
from scipy.integrate import quad

# Constant force of mortality mu = 0.02, constant force of interest delta = 0.05
mu, delta = 0.02, 0.05

# 1. Closed-form APV and Rule of Moments variance for $1 whole-life insurance Z = e^{-delta*T}
A_bar = mu / (mu + delta)
A2_bar = mu / (mu + 2.0 * delta)
var_Z = A2_bar - A_bar ** 2
sd_Z = math.sqrt(var_Z)

# Continuous whole-life annuity Y = (1 - Z) / delta
a_bar = (1.0 - A_bar) / delta
sd_Y = sd_Z / delta

# 2. Numerical quadrature cross-check directly from density f(t) = mu * exp(-mu * t)
E_Z_quad, _ = quad(lambda t: math.exp(-delta * t) * mu * math.exp(-mu * t), 0.0, np.inf)
E_Z2_quad, _ = quad(lambda t: math.exp(-2.0 * delta * t) * mu * math.exp(-mu * t), 0.0, np.inf)
sd_Z_quad = math.sqrt(E_Z2_quad - E_Z_quad ** 2)

# 3. Monte Carlo check (200,000 independent lives) + 99% CLT fund per policy for n=1000
rng = np.random.default_rng(7)
T_sim = rng.exponential(scale=1.0 / mu, size=200000)
Z_sim = np.exp(-delta * T_sim)
sd_Z_mc = float(np.std(Z_sim, ddof=1))
fund_per_policy_1000 = A_bar + 2.326348 * sd_Z / math.sqrt(1000)

print(f"APV A_bar_x:    {A_bar:.6f} | 2nd moment 2_A_bar_x: {A2_bar:.6f}")
print(f"Exact SD(Z):    {sd_Z:.6f} (Quad: {sd_Z_quad:.6f} | MC: {sd_Z_mc:.6f})")
print(f"Annuity a_bar:  {a_bar:.6f} | Exact SD(Y): {sd_Y:.6f}")
print(f"99% CLT Fund/policy (n=1000): {fund_per_policy_1000:.6f} (+{(fund_per_policy_1000/A_bar - 1)*100:.2f}% loading)")
