"""
RS Monographs — Verified Companion Python Script
Lecture: Excess-of-Loss vs. Proportional Reinsurance: Maximizing Adjustment Coefficient R
Canonical URL: https://rsmonographs.com/learn/optimal-reinsurance-maximizing-lundberg-coefficient
Interactive Lab: https://rsmonographs.com/labs/cramer-lundberg
"""

import math
from scipy.optimize import brentq, minimize_scalar

# Exp(beta=0.1) claims (mean=10), primary loading theta=0.25, reinsurer loading theta_R=0.40
beta, theta, theta_R = 0.1, 0.25, 0.40
R_no_re = theta * beta / (1.0 + theta)
M_min = math.log(theta_R / theta) / beta

def R_xl(M):
    c_net = (1.0 + theta) / beta - (1.0 + theta_R) * math.exp(-beta * M) / beta
    ex_ret = (1.0 - math.exp(-beta * M)) / beta
    if c_net <= ex_ret:
        return 0.0
    def lundberg(r):
        mgf_m1 = beta * M if abs(r - beta) < 1e-10 else (r / (beta - r)) * (1.0 - math.exp(-(beta - r) * M))
        return mgf_m1 - c_net * r
    return brentq(lundberg, 1e-10, 5.0)

# 1. Direct numerical maximization of R(M) over M > M_min
res = minimize_scalar(lambda M: -R_xl(M), bounds=(M_min + 0.05, 60.0), method="bounded")
M_star, R_star = res.x, -res.fun

# 2. Independent cross-check via Centeno-Waters exact 1D invariant R* = ln(1 + theta_R) / M*
def cw_eq(M):
    r = math.log(1.0 + theta_R) / M
    c_net = (1.0 + theta) / beta - (1.0 + theta_R) * math.exp(-beta * M) / beta
    mgf_m1 = (r / (beta - r)) * (1.0 - math.exp(-(beta - r) * M))
    return mgf_m1 - c_net * r

M_star_cw = brentq(cw_eq, M_min + 0.05, 60.0)

# 3. Optimal Quota Share benchmark
def R_qs(a):
    num = beta * (theta - (1.0 - a) * theta_R)
    den = a * (1.0 + theta - (1.0 - a) * (1.0 + theta_R))
    return num / den if num > 0 else 0.0
res_qs = minimize_scalar(lambda a: -R_qs(a), bounds=(1.0 - theta / theta_R + 1e-4, 1.0), method="bounded")

print(f"No Reinsurance R0:     {R_no_re:.6f} | Min XL retention M_min: {M_min:.4f}")
print(f"Optimal Quota Share:   a* = {res_qs.x:.4f} -> R_qs* = {-res_qs.fun:.6f}")
print(f"Optimal XL Retention:  M* = {M_star:.6f} (CW invariant chk: {M_star_cw:.6f}) -> R* = {R_star:.6f}")
print(f"Invariant check R*M*:  {R_star * M_star:.6f} vs ln(1+theta_R) = {math.log(1 + theta_R):.6f}")
