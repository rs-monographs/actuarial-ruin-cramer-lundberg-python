"""
RS Monographs — Verified Companion Python Script
Lecture: Force of Mortality & Fractional Ages: UDD, Constant Force vs. Balducci
Canonical URL: https://rsmonographs.com/learn/force-of-mortality-udd-constant-force-balducci
Interactive Lab: https://rsmonographs.com/labs/actuarial-life-tables
"""

import math
from scipy.integrate import quad

# Senior life table entry: q_80 = 0.15, evaluate at fractional age t = 0.5
q = 0.15
p = 1.0 - q
t = 0.5

# 1. Exact closed-form fractional mortality probabilities t_q_x
q_udd = t * q
q_cfm = 1.0 - (p ** t)
q_bal = (t * q) / (1.0 - (1.0 - t) * q)

# 2. Verify each via numerical integration of its exact force of mortality mu_{x+s}
mu_udd = lambda s: q / (1.0 - s * q)
mu_cfm = lambda s: -math.log(p)
mu_bal = lambda s: q / (1.0 - (1.0 - s) * q)

q_udd_int = 1.0 - math.exp(-quad(mu_udd, 0.0, t)[0])
q_cfm_int = 1.0 - math.exp(-quad(mu_cfm, 0.0, t)[0])
q_bal_int = 1.0 - math.exp(-quad(mu_bal, 0.0, t)[0])

# 3. Verify reversed ordering on remaining half-year {1-t}q_{x+t}
rem_udd = ((1.0 - t) * q) / (1.0 - t * q)
rem_cfm = 1.0 - (p ** (1.0 - t))
rem_bal = (1.0 - t) * q

print(f"UDD      t_q_x: {q_udd:.6f} (mu-integral chk: {q_udd_int:.6f}) | rem_q: {rem_udd:.6f}")
print(f"CFM      t_q_x: {q_cfm:.6f} (mu-integral chk: {q_cfm_int:.6f}) | rem_q: {rem_cfm:.6f}")
print(f"Balducci t_q_x: {q_bal:.6f} (mu-integral chk: {q_bal_int:.6f}) | rem_q: {rem_bal:.6f}")
print(f"Strict ordering check (UDD < CFM < Bal): {q_udd < q_cfm < q_bal} | Spread: {(q_bal-q_udd)*1e4:.2f} bps")
