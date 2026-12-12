"""
RS Monographs — Verified Companion Python Script
Lecture: Why Heavy-Tailed Severities (Pareto & Lognormal) Break the Lundberg Bound
Canonical URL: https://rsmonographs.com/learn/heavy-tailed-claims-break-lundberg-bound
Interactive Lab: https://rsmonographs.com/labs/cramer-lundberg
"""

import math
import numpy as np

# Compare Exponential(mean=10) vs Pareto Type II (alpha=3, kappa=20 -> mean=10) at theta=0.25
alpha, kappa = 3.0, 20.0
mu = kappa / (alpha - 1.0)  # 10.0
theta = 0.25
beta_exp = 1.0 / mu

def psi_exp_exact(u):
    return (1.0 / (1.0 + theta)) * math.exp(-theta * beta_exp * u / (1.0 + theta))

def psi_pareto_asym(u):
    return (1.0 / theta) * ((kappa / (kappa + u)) ** (alpha - 1.0))

# Independent cross-check via numerical quadrature of integrated tail (1/(theta*mu)) * int_u^inf S_X(x) dx
from scipy.integrate import quad
u_eval = 300.0
quad_tail, _ = quad(lambda x: (kappa / (kappa + x)) ** alpha, u_eval, np.inf)
psi_quad = quad_tail / (theta * mu)

# Required capital u for 0.5% (Solvency II 1-in-200) ruin tolerance
eps = 0.005
u_exp_req = -((1.0 + theta) / (theta * beta_exp)) * math.log(eps * (1.0 + theta))
u_par_req = kappa * ((1.0 / (theta * eps)) ** (1.0 / (alpha - 1.0)) - 1.0)

print(f"At u={u_eval:.0f}: Pareto asym = {psi_pareto_asym(u_eval)*100:.4f}% (Quad check: {psi_quad*100:.4f}%)")
print(f"At u={u_eval:.0f}: Exp exact   = {psi_exp_exact(u_eval)*100:.4f}% (Ratio: {psi_pareto_asym(u_eval)/psi_exp_exact(u_eval):.2f}x)")
print(f"0.5% Solvency II capital:  Exp u = {u_exp_req:.2f} vs Pareto u = {u_par_req:.2f} ({u_par_req/u_exp_req:.2f}x)")
