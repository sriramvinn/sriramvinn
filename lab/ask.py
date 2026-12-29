"""When should an agent ask a person? Chow's rule, and what overconfidence does to it.

Synthetic tasks: each has a true chance p that the agent is right. Acting wrongly costs C_ERR,
asking costs C_ASK. Run: python ask.py (needs numpy)
"""
import json

import numpy as np

C_ERR, C_ASK, N, SEED = 10.0, 1.0, 200_000, 91
rng = np.random.default_rng(SEED)
sigmoid = lambda z: 1 / (1 + np.exp(-z))

z = rng.normal(2.0, 1.6, N)                  # true log-odds of being right
right = rng.random(N) < sigmoid(z)
stated = {"calibrated": sigmoid(z), "overconfident": sigmoid(2.5 * z)}

# Repair: temperature scaling, one number fitted on 1,000 labelled tasks that are not scored below
fit, test = slice(0, 1000), slice(1000, N)
temps = np.linspace(0.5, 5, 451)
logit = 2.5 * z
nll = [-np.mean(np.log(np.where(right[fit], sigmoid(logit[fit] / t), 1 - sigmoid(logit[fit] / t)))) for t in temps]
T = float(temps[int(np.argmin(nll))])
stated["repaired"] = sigmoid(logit / T)


def policy(p, tau):
    """Act when p >= tau, else ask. Returns share acted on, error rate when acting, cost per task."""
    act = p[test] >= tau
    wrong = act & ~right[test]
    return act.mean(), wrong.sum() / max(act.sum(), 1), (wrong * C_ERR + ~act * C_ASK).mean()


tau = 1 - C_ASK / C_ERR
grid = np.round(np.linspace(0.5, 0.995, 100), 4)
out = {"tau": tau, "T": round(T, 2), "accuracy": round(float(right[test].mean()), 3), "curves": {}, "at_tau": {}}
print(f"rule: act if p >= {tau:.2f}   fitted temperature {T:.2f} (true value 2.5)")
print(f"never ask: {(~right[test]).mean() * C_ERR:.3f} per task   always ask: {C_ASK:.3f}")
for name, p in stated.items():
    acted, err, cost = policy(p, tau)
    costs = [policy(p, t)[2] for t in grid]
    out["curves"][name] = [round(float(c), 4) for c in costs]
    out["at_tau"][name] = [round(float(x), 4) for x in (acted, err, cost)]
    print(f"{name:14} acts on {acted:5.1%}, wrong {err:5.1%} of those, cost {cost:.3f}   cheapest threshold {grid[int(np.argmin(costs))]:.3f}")
out["grid"], out["never"] = [float(g) for g in grid], round(float((~right[test]).mean() * C_ERR), 4)
json.dump(out, open("ask.json", "w"))
