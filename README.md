<p align="center">
  <img src="assets/social-preview.svg" alt="Actuarial Ruin Theory & SOA/CAS Stochastic Risk Mathematics — Verified Python Companion Lab" width="100%" />
</p>

# Actuarial Ruin Theory & SOA/CAS Stochastic Risk Mathematics — Verified Python & Colab Laboratories

[![Verify Companion Scripts](https://github.com/rs-monographs/actuarial-ruin-cramer-lundberg-python/actions/workflows/verify.yml/badge.svg)](https://github.com/rs-monographs/actuarial-ruin-cramer-lundberg-python/actions/workflows/verify.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Code License: MIT](https://img.shields.io/badge/code%20license-MIT-10B981.svg)](LICENSE)
[![Open Track](https://img.shields.io/badge/Open%20Track-RS%20Monographs-C2410C.svg)](https://rsmonographs.com/tracks/actuarial-ruin-stochastic-risk?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=hero-track)
[![Free 20% Sample PDF](https://img.shields.io/badge/Free%20Sample-157%20Pages%20PDF-0F172A.svg)](https://pub-a3680ffc9dfd476eb20651b1e4551ddb.r2.dev/samples/actuarial-ruin-and-stochastic-risk_sample_20pct.pdf)

> **Cramér-Lundberg martingales, adjustment coefficient R, heavy-tail breakdown, Panjer recursion, mortality laws, APV moments, Kolmogorov equations, and optimal reinsurance.**

Actuarial solvency depends on controlling the tail behavior of compound claim processes and multi-state life contingencies. This track builds from the exponential Lundberg martingale and exact exponential ruin formulas through heavy-tail failure regimes, recursive aggregate loss computation, life-table interpolation, and reinsurance optimization.

- **Domain:** Actuarial Science & Ruin Theory
- **Target Audience:** Actuarial analysts, SOA (FAM/ALTAM/ASTAM), CAS, and IFoA candidates, reinsurance pricing actuaries, and insurance capital modelers.
- **Prerequisites:** Calculus, moment generating functions, Poisson processes, and discrete/continuous random variables.
- **Full Open Curriculum (8 Free Lectures):** [Read on RS Monographs](https://rsmonographs.com/tracks/actuarial-ruin-stochastic-risk?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=hero-track)
- **Zero-Login Interactive Browser Simulators:** [Launch Interactive Labs](https://rsmonographs.com/labs?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=hero-labs)

---

## Quick Start (Run & Verify Locally)

```bash
git clone https://github.com/rs-monographs/actuarial-ruin-cramer-lundberg-python.git
cd actuarial-ruin-cramer-lundberg-python
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt pytest
pytest -v
```

Run any individual verification script directly:

```bash
python scripts/cramer-lundberg-adjustment-coefficient-derivation.py
```

---

## 8 Executable Python Laboratories & Colab Notebooks

| # | Topic & Mathematical Derivation | Python Script | Google Colab | Open Lecture & Simulator |
|---:|---|---|---|---|
| 01 | **Deriving the Cramér-Lundberg Adjustment Coefficient R from First Principles** | [`cramer-lundberg-adjustment-coefficient-derivation.py`](scripts/cramer-lundberg-adjustment-coefficient-derivation.py) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rs-monographs/actuarial-ruin-cramer-lundberg-python/blob/main/notebooks/cramer-lundberg-adjustment-coefficient-derivation.ipynb) | [Open Lecture](https://rsmonographs.com/learn/cramer-lundberg-adjustment-coefficient-derivation?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=table-lecture) · [Simulator](https://rsmonographs.com/labs/cramer-lundberg?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=table-lab) |
| 02 | **Exact Ultimate Ruin Probability for Exponential & Mixture Claims** | [`exact-ruin-probability-exponential-claims.py`](scripts/exact-ruin-probability-exponential-claims.py) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rs-monographs/actuarial-ruin-cramer-lundberg-python/blob/main/notebooks/exact-ruin-probability-exponential-claims.ipynb) | [Open Lecture](https://rsmonographs.com/learn/exact-ruin-probability-exponential-claims?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=table-lecture) · [Simulator](https://rsmonographs.com/labs/cramer-lundberg?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=table-lab) |
| 03 | **Why Heavy-Tailed Severities (Pareto & Lognormal) Break the Lundberg Bound** | [`heavy-tailed-claims-break-lundberg-bound.py`](scripts/heavy-tailed-claims-break-lundberg-bound.py) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rs-monographs/actuarial-ruin-cramer-lundberg-python/blob/main/notebooks/heavy-tailed-claims-break-lundberg-bound.ipynb) | [Open Lecture](https://rsmonographs.com/learn/heavy-tailed-claims-break-lundberg-bound?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=table-lecture) · [Simulator](https://rsmonographs.com/labs/cramer-lundberg?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=table-lab) |
| 04 | **Panjer Recursion for Compound Aggregate Loss Distributions in Python** | [`panjer-recursion-compound-poisson-python.py`](scripts/panjer-recursion-compound-poisson-python.py) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rs-monographs/actuarial-ruin-cramer-lundberg-python/blob/main/notebooks/panjer-recursion-compound-poisson-python.ipynb) | [Open Lecture](https://rsmonographs.com/learn/panjer-recursion-compound-poisson-python?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=table-lecture) · [Simulator](https://rsmonographs.com/labs/cramer-lundberg?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=table-lab) |
| 05 | **Force of Mortality & Fractional Ages: UDD, Constant Force vs. Balducci** | [`force-of-mortality-udd-constant-force-balducci.py`](scripts/force-of-mortality-udd-constant-force-balducci.py) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rs-monographs/actuarial-ruin-cramer-lundberg-python/blob/main/notebooks/force-of-mortality-udd-constant-force-balducci.ipynb) | [Open Lecture](https://rsmonographs.com/learn/force-of-mortality-udd-constant-force-balducci?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=table-lecture) · [Simulator](https://rsmonographs.com/labs/actuarial-life-tables?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=table-lab) |
| 06 | **Actuarial Present Value (APV) & Variance via the Rule of Moments** | [`actuarial-present-value-rule-of-moments-variance.py`](scripts/actuarial-present-value-rule-of-moments-variance.py) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rs-monographs/actuarial-ruin-cramer-lundberg-python/blob/main/notebooks/actuarial-present-value-rule-of-moments-variance.ipynb) | [Open Lecture](https://rsmonographs.com/learn/actuarial-present-value-rule-of-moments-variance?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=table-lecture) · [Simulator](https://rsmonographs.com/labs/actuarial-life-tables?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=table-lab) |
| 07 | **Multi-State Markov Actuarial Models: Kolmogorov Equations & Thiele's ODE** | [`multi-state-markov-models-kolmogorov-thiele.py`](scripts/multi-state-markov-models-kolmogorov-thiele.py) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rs-monographs/actuarial-ruin-cramer-lundberg-python/blob/main/notebooks/multi-state-markov-models-kolmogorov-thiele.ipynb) | [Open Lecture](https://rsmonographs.com/learn/multi-state-markov-models-kolmogorov-thiele?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=table-lecture) · [Simulator](https://rsmonographs.com/labs/markov-chains?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=table-lab) |
| 08 | **Excess-of-Loss vs. Proportional Reinsurance: Maximizing Adjustment Coefficient R** | [`optimal-reinsurance-maximizing-lundberg-coefficient.py`](scripts/optimal-reinsurance-maximizing-lundberg-coefficient.py) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rs-monographs/actuarial-ruin-cramer-lundberg-python/blob/main/notebooks/optimal-reinsurance-maximizing-lundberg-coefficient.ipynb) | [Open Lecture](https://rsmonographs.com/learn/optimal-reinsurance-maximizing-lundberg-coefficient?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=table-lecture) · [Simulator](https://rsmonographs.com/labs/cramer-lundberg?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=table-lab) |

### Featured Interactive Browser Labs (Zero Login)

- [`/labs/cramer-lundberg`](https://rsmonographs.com/labs/cramer-lundberg?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=featured-lab)
- [`/labs/markov-chains`](https://rsmonographs.com/labs/markov-chains?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=featured-lab)
- [`/labs/actuarial-life-tables`](https://rsmonographs.com/labs/actuarial-life-tables?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=featured-lab)

---

## Canonical Formulas, Proofs & Desk Failure Modes

### 1. Deriving the Cramér-Lundberg Adjustment Coefficient R from First Principles

In the classical Cramér-Lundberg surplus process U_t = u + ct - S_t, the adjustment coefficient R > 0 is the unique positive root of lambda + cR = lambda * M_X(R). Constructing the exponential martingale Z_t = exp(-R U_t) and applying the Optional Stopping Theorem at the ruin stopping time tau yields the universal Lundberg upper bound psi(u) <= exp(-R u), quantifying how fast solvency risk decays with initial capital u.

$$\lambda + c R = \lambda M_X(R), \qquad \psi(u) \le e^{-R u}$$

- **Verified Script:** [`scripts/cramer-lundberg-adjustment-coefficient-derivation.py`](scripts/cramer-lundberg-adjustment-coefficient-derivation.py) · **Interactive Notebook:** [Open in Google Colab](https://colab.research.google.com/github/rs-monographs/actuarial-ruin-cramer-lundberg-python/blob/main/notebooks/cramer-lundberg-adjustment-coefficient-derivation.ipynb)
- **Full Derivation & Proof:** [Read Open Lecture](https://rsmonographs.com/learn/cramer-lundberg-adjustment-coefficient-derivation?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=table-lecture) · **Browser Lab:** [Simulator](https://rsmonographs.com/labs/cramer-lundberg?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=table-lab)
- **Common Failure Mode:** *R can be approximated safely by R ≈ 2*theta*mu / E[X^2].* → Underestimates ruin probability exp(-R u) exponentially at large surplus u.

### 2. Exact Ultimate Ruin Probability for Exponential & Mixture Claims

For Exponential(beta) claim severities with relative security loading theta, memorylessness fixes the deficit at ruin identically to Exp(beta), yielding the exact closed-form ruin probability psi(u) = (1/(1+theta)) * exp(-theta*beta*u/(1+theta)). Extending to a 2-component exponential mixture via the Pollaczek-Khinchine Laplace transform gives an exact two-exponential sum psi(u) = C1*exp(-R1*u) + C2*exp(-R2*u) whose boundary value at zero always equals 1/(1+theta).

$$\psi(u) = \frac{1}{1+\theta}\exp\!\left(-\frac{\theta}{1+\theta}\frac{u}{\mu}\right), \qquad \psi(0) = \frac{1}{1+\theta}$$

- **Verified Script:** [`scripts/exact-ruin-probability-exponential-claims.py`](scripts/exact-ruin-probability-exponential-claims.py) · **Interactive Notebook:** [Open in Google Colab](https://colab.research.google.com/github/rs-monographs/actuarial-ruin-cramer-lundberg-python/blob/main/notebooks/exact-ruin-probability-exponential-claims.ipynb)
- **Full Derivation & Proof:** [Read Open Lecture](https://rsmonographs.com/learn/exact-ruin-probability-exponential-claims?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=table-lecture) · **Browser Lab:** [Simulator](https://rsmonographs.com/labs/cramer-lundberg?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=table-lab)
- **Common Failure Mode:** *Replacing a bimodal claim book with a single Exponential matching the mean μ.* → Single-exponential formula predicts 37.1% ruin at u=20 when true mixture ruin is 48.0%—a severe solvency understatement.

### 3. Why Heavy-Tailed Severities (Pareto & Lognormal) Break the Lundberg Bound

Pareto and Lognormal claim severities have tails decaying slower than any exponential, causing the moment generating function M_X(r) = infinity for every r > 0. Consequently, the Cramér-Lundberg adjustment coefficient collapses to R = 0 and exponential ruin bounds fail completely. Instead, subexponential ruin obeys the Embrechts-Veraverbeke asymptotic psi(u) ~ (1/(theta*mu)) * int_u^inf S_X(x) dx, decaying only polynomially and driven almost entirely by a single catastrophic claim.

$$\psi(u) \sim \frac{1}{\theta\,\mu}\int_u^\infty \overline{F}_X(x)\,dx \quad (u \to \infty), \qquad M_X(r) = \infty \ \forall\, r > 0$$

- **Verified Script:** [`scripts/heavy-tailed-claims-break-lundberg-bound.py`](scripts/heavy-tailed-claims-break-lundberg-bound.py) · **Interactive Notebook:** [Open in Google Colab](https://colab.research.google.com/github/rs-monographs/actuarial-ruin-cramer-lundberg-python/blob/main/notebooks/heavy-tailed-claims-break-lundberg-bound.ipynb)
- **Full Derivation & Proof:** [Read Open Lecture](https://rsmonographs.com/learn/heavy-tailed-claims-break-lundberg-bound?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=table-lecture) · **Browser Lab:** [Simulator](https://rsmonographs.com/labs/cramer-lundberg?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=table-lab)
- **Common Failure Mode:** *Using empirical sample MGF or normal/exponential approximation on heavy-tailed claims.* → Underestimates 1-in-200 solvency capital by factors of 2× to 10×.

### 4. Panjer Recursion for Compound Aggregate Loss Distributions in Python

Panjer recursion computes the exact probability mass function g_x = P(S = x) of a compound aggregate loss S = X_1 + ... + X_N for any (a, b, 0) claim frequency (Poisson, Binomial, Negative Binomial) and discrete severity X. Starting from g_0 = P_N(f_0), each probability follows recursively via g_x = (1/(1 - a f_0)) * sum_{j=1}^x (a + b j / x) f_j g_{x-j} without infinite convolutions.

$$g_x = \frac{1}{1 - a f_0}\sum_{j=1}^{x} \left(a + \frac{b j}{x}\right) f_j\, g_{x-j}, \qquad \frac{p_k}{p_{k-1}} = a + \frac{b}{k}$$

- **Verified Script:** [`scripts/panjer-recursion-compound-poisson-python.py`](scripts/panjer-recursion-compound-poisson-python.py) · **Interactive Notebook:** [Open in Google Colab](https://colab.research.google.com/github/rs-monographs/actuarial-ruin-cramer-lundberg-python/blob/main/notebooks/panjer-recursion-compound-poisson-python.ipynb)
- **Full Derivation & Proof:** [Read Open Lecture](https://rsmonographs.com/learn/panjer-recursion-compound-poisson-python?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=table-lecture) · **Browser Lab:** [Simulator](https://rsmonographs.com/labs/cramer-lundberg?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=table-lab)
- **Common Failure Mode:** *Panjer recursion is unconditionally stable for all three (a, b, 0) distributions.* → Computed probabilities g_x can turn negative or explode for large n and q > 0.5.

### 5. Force of Mortality & Fractional Ages: UDD, Constant Force vs. Balducci

The force of mortality mu_{x+t} = -d/dt ln(t_p_x) defines continuous survival probabilities t_p_x = exp(-int_0^t mu_{x+s} ds). Between integer life-table ages [x, x+1], three fractional-age assumptions bridge discrete q_x values: UDD (linear t_q_x = t q_x, increasing hazard), Constant Force (t_p_x = p_x^t, flat hazard), and Balducci (hyperbolic, decreasing hazard). For all 0 < t < 1, they obey the strict ordering t_q_x^UDD < t_q_x^CFM < t_q_x^Balducci.

$$\mu_{x+t} = -\frac{d}{dt}\ln({}_t p_x), \qquad {}_t p_x = \exp\!\left(-\int_0^t \mu_{x+s}\,ds\right)$$

- **Verified Script:** [`scripts/force-of-mortality-udd-constant-force-balducci.py`](scripts/force-of-mortality-udd-constant-force-balducci.py) · **Interactive Notebook:** [Open in Google Colab](https://colab.research.google.com/github/rs-monographs/actuarial-ruin-cramer-lundberg-python/blob/main/notebooks/force-of-mortality-udd-constant-force-balducci.ipynb)
- **Full Derivation & Proof:** [Read Open Lecture](https://rsmonographs.com/learn/force-of-mortality-udd-constant-force-balducci?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=table-lecture) · **Browser Lab:** [Simulator](https://rsmonographs.com/labs/actuarial-life-tables?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=table-lab)
- **Common Failure Mode:** *Using UDD or Constant Force during the first year of life (age 0).* → Underestimates early infant death risk by an order of magnitude.

### 6. Actuarial Present Value (APV) & Variance via the Rule of Moments

For any unit-benefit life insurance with present-value random variable Z = exp(-delta * T_x), squaring Z simply doubles the force of interest: Z^2 = exp(-2*delta * T_x). Therefore E[Z^2] = 2_A_bar_x (evaluated at double force of interest 2*delta) and Var(Z) = 2_A_bar_x - (A_bar_x)^2. This Rule of Moments extends to life annuities via Y = (1 - Z)/delta, but breaks immediately whenever benefits vary over time or differ between death and maturity.

$$\operatorname{Var}(Z) = {}^2\bar{A}_x - (\bar{A}_x)^2, \qquad {}^2\bar{A}_x = \int_0^\infty e^{-2\delta t}\,{}_t p_x\,\mu_{x+t}\,dt$$

- **Verified Script:** [`scripts/actuarial-present-value-rule-of-moments-variance.py`](scripts/actuarial-present-value-rule-of-moments-variance.py) · **Interactive Notebook:** [Open in Google Colab](https://colab.research.google.com/github/rs-monographs/actuarial-ruin-cramer-lundberg-python/blob/main/notebooks/actuarial-present-value-rule-of-moments-variance.ipynb)
- **Full Derivation & Proof:** [Read Open Lecture](https://rsmonographs.com/learn/actuarial-present-value-rule-of-moments-variance?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=table-lecture) · **Browser Lab:** [Simulator](https://rsmonographs.com/labs/actuarial-life-tables?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=table-lab)
- **Common Failure Mode:** *Applying Rule of Moments directly to an annuity as 2_a_x - (a_x)^2.* → Produces completely wrong (even negative!) variance estimates.

### 7. Multi-State Markov Actuarial Models: Kolmogorov Equations & Thiele's ODE

Modern disability, critical-illness, and long-term care policies are modeled as continuous-time multi-state Markov chains driven by a transition-intensity generator matrix Q(t). Transition probabilities evolve forward via Kolmogorov's equation dP/dt = P(t) Q(t) (with exact matrix exponential P(t) = exp(t Q) for constant intensities), while state-dependent policy reserves evolve via Thiele's ODE balancing interest, premiums, benefits, and transition Sums at Risk.

$$\frac{d}{dt} {}_t V^{(i)} = \delta_t\, {}_t V^{(i)} + P_t^{(i)} - B_t^{(i)} - \sum_{j \neq i} \mu_{x+t}^{ij}\!\left(S_t^{ij} + {}_t V^{(j)} - {}_t V^{(i)}\right)$$

- **Verified Script:** [`scripts/multi-state-markov-models-kolmogorov-thiele.py`](scripts/multi-state-markov-models-kolmogorov-thiele.py) · **Interactive Notebook:** [Open in Google Colab](https://colab.research.google.com/github/rs-monographs/actuarial-ruin-cramer-lundberg-python/blob/main/notebooks/multi-state-markov-models-kolmogorov-thiele.ipynb)
- **Full Derivation & Proof:** [Read Open Lecture](https://rsmonographs.com/learn/multi-state-markov-models-kolmogorov-thiele?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=table-lecture) · **Browser Lab:** [Simulator](https://rsmonographs.com/labs/markov-chains?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=table-lab)
- **Common Failure Mode:** *Integrating Thiele's ODE forward from t = 0 with arbitrary guess V(0) = 0.* → Forward integration diverges wildly from exact maturity reserves.

### 8. Excess-of-Loss vs. Proportional Reinsurance: Maximizing Adjustment Coefficient R

Under non-cheap reinsurance (reinsurer loading theta_R > insurer loading theta), ceding too much risk violates the insurer's Net Profit Condition, while retaining too much exposes surplus to severe tail claims. Maximizing the insurer's Cramér-Lundberg adjustment coefficient R proves that Excess-of-Loss (XL) reinsurance strictly dominates proportional quota share, with optimal retention M* satisfying the exact closed-form Centeno-Waters optimality invariant R* M* = ln(1 + theta_R).

$$R^*(M) = \arg\max_{M > 0} \left\{ r > 0 : \lambda\big(M_{X \wedge M}(r) - 1\big) = \big(c - c_{\text{re}}(M)\big) r \right\}$$

- **Verified Script:** [`scripts/optimal-reinsurance-maximizing-lundberg-coefficient.py`](scripts/optimal-reinsurance-maximizing-lundberg-coefficient.py) · **Interactive Notebook:** [Open in Google Colab](https://colab.research.google.com/github/rs-monographs/actuarial-ruin-cramer-lundberg-python/blob/main/notebooks/optimal-reinsurance-maximizing-lundberg-coefficient.ipynb)
- **Full Derivation & Proof:** [Read Open Lecture](https://rsmonographs.com/learn/optimal-reinsurance-maximizing-lundberg-coefficient?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=table-lecture) · **Browser Lab:** [Simulator](https://rsmonographs.com/labs/cramer-lundberg?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=table-lab)
- **Common Failure Mode:** *Buying lower XL retention M always increases solvency safety.* → Net Profit Condition fails (θ_net <= 0), collapsing R to 0 and guaranteeing eventual ruin from premium bleed.


---

## Companion Treatise (Full Reference Monograph)

<table>
  <tr>
    <td width="190" valign="top">
      <a href="https://rsmonographs.com/monographs/actuarial-ruin-and-stochastic-risk?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=monograph-page">
        <img src="https://rsmonographs.com/media/flow/covers/actuarial-ruin-and-stochastic-risk.webp" alt="Actuarial Ruin Theory & Stochastic Risk Models Cover" width="175" />
      </a>
    </td>
    <td valign="top">
      <h3><a href="https://rsmonographs.com/monographs/actuarial-ruin-and-stochastic-risk?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=monograph-page">Actuarial Ruin Theory & Stochastic Risk Models</a></h3>
      <p><em>Survival Mathematics, Life Contingencies, Collective Risk, Cramér-Lundberg Bounds, Panjer Recursion, Credibility, IBNR & IFRS 17</em></p>
      <ul>
        <li><strong>Scope:</strong> 886 typeset pages · 241+ step-by-step worked problems · 105+ native vector SVG diagrams</li>
        <li><strong>Formats:</strong> Dual Swiss Paper Light &amp; Carbon Obsidian OLED Dark PDFs (KaTeX + verified SciPy/SymPy math)</li>
        <li><strong>Free Proof of Rigor:</strong> <a href="https://pub-a3680ffc9dfd476eb20651b1e4551ddb.r2.dev/samples/actuarial-ruin-and-stochastic-risk_sample_20pct.pdf">Download Free 20% Sample PDF (157 pages)</a> — no login required</li>
        <li><strong>Discount &amp; L&amp;D Reimbursement:</strong> 20% off for SOA/CAS/IFoA candidates & students with `ACADEMIC20`. Automatic VAT/tax receipts issued at checkout for corporate L&amp;D / study-budget reimbursement.</li>
      </ul>
      <p><strong>Links:</strong> [Inspect Look Inside & Ch. 1](https://rsmonographs.com/monographs/actuarial-ruin-and-stochastic-risk?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=monograph-page) · [Download Free 20% Sample PDF (157 pp.)](https://pub-a3680ffc9dfd476eb20651b1e4551ddb.r2.dev/samples/actuarial-ruin-and-stochastic-risk_sample_20pct.pdf) · [Digital Edition ($69) on Gumroad](https://gum.co/mpyuk?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=checkout-gumroad)</p>
    </td>
  </tr>
</table>

### Related Monographs in This Curriculum

- **[Quantitative Financial Risk Management (GARP FRM & Basel III/IV)](https://rsmonographs.com/monographs/quantitative-financial-risk-management-frm-basel?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=secondary-monograph)** — 1055 pp. · 246+ worked problems · [Free 20% Sample PDF](https://pub-a3680ffc9dfd476eb20651b1e4551ddb.r2.dev/samples/quantitative-financial-risk-management-frm-basel_sample_20pct.pdf)
- **[International Financial Audit, IFRS Standards & Forensic Assurance](https://rsmonographs.com/monographs/international-financial-audit-ifrs-forensic-assurance?utm_source=github&utm_medium=actuarial-ruin-cramer-lundberg-python&utm_campaign=track-04&utm_content=secondary-monograph)** — 1178 pp. · 180+ worked problems · [Free 20% Sample PDF](https://pub-a3680ffc9dfd476eb20651b1e4551ddb.r2.dev/samples/international-financial-audit-ifrs-forensic-assurance_sample_20pct.pdf)

---

## Explore the Rest of the RS Monographs GitHub Network

- **Central Index, All 58 Volumes & Official Errata:** [`rs-monographs/quantitative-monographs-labs`](https://github.com/rs-monographs/quantitative-monographs-labs)
- [`rs-monographs/stochastic-derivatives-black-scholes-frm-python`](https://github.com/rs-monographs/stochastic-derivatives-black-scholes-frm-python) — Stochastic Derivatives, FRM Risk & CFA Quantitative Core
- [`rs-monographs/quant-interview-probability-martingales-python`](https://github.com/rs-monographs/quant-interview-probability-martingales-python) — Quant Interview Mathematics: Probability, Markov Chains & Martingales
- [`rs-monographs/prop-firm-drawdown-kelly-python`](https://github.com/rs-monographs/prop-firm-drawdown-kelly-python) — Prop Firm Drawdown Mathematics & Optimal Position Sizing

---

## Errata, Bug Reports & Academic Citation

- **Found a typo, edge case, or numerical discrepancy?** Report it in the [Official RS Monographs Errata Tracker](https://github.com/rs-monographs/quantitative-monographs-labs/issues/new?template=errata.yml).
- **Citation:** Click **"Cite this repository"** in the GitHub sidebar (powered by [`CITATION.cff`](CITATION.cff)) or use BibTeX:

```bibtex
@software{rsmonographs_actuarial_ruin_cramer_lundberg_python,
  author = {RS Monographs Editorial Desk},
  title  = {Actuarial Ruin Theory & SOA/CAS Stochastic Risk Mathematics — Verified Python Companion Laboratories},
  year   = {2026},
  url    = {https://github.com/rs-monographs/actuarial-ruin-cramer-lundberg-python},
  note   = {Companion code for Actuarial Ruin Theory & Stochastic Risk Models (https://rsmonographs.com/tracks/actuarial-ruin-stochastic-risk)}
}
```

## License

All Python scripts and Jupyter notebooks in this repository are released under the **MIT License** (see [`LICENSE`](LICENSE)). Linked full-text monographs, sample PDFs, and editorial diagrams remain **Copyright © 2026 RS Monographs — All Rights Reserved**.
