"""Quartet split power example for the molecular phylogenetics lecture.
Run with Python 3, NumPy and SciPy: python phylo_power.py
All inputs are synthetic. Each tree branch is in expected changes per site.
"""
from itertools import product
from math import sqrt

import numpy as np
from scipy.stats import beta, binom, norm

ALPHA = 0.05
REPS = 30000
P0 = 1 / 3


def jc(length):
    zp = np.exp(-4 * length / 3)
    return np.eye(4) * zp + np.full((4, 4), (1 - zp) / 4)


def site_probabilities(tip, edge):
    """Exact probabilities of AB|CD, AC|BD, AD|BC, other site patterns."""
    lengths = np.broadcast_to(np.asarray(tip, dtype=float), (4,))
    matrices = [jc(x) for x in lengths]
    core = jc(edge)
    probs = np.zeros(4)
    for a, b, c, d in product(range(4), repeat=4):
        left = matrices[0][:, a] * matrices[1][:, b]
        right = matrices[2][:, c] * matrices[3][:, d]
        p = (left @ core @ right) / 4
        if a == b and c == d and a != c:
            group = 0
        elif a == c and b == d and a != b:
            group = 1
        elif a == d and b == c and a != b:
            group = 2
        else:
            group = 3
        probs[group] += p
    assert np.isclose(probs.sum(), 1) and np.all(probs >= 0)
    if np.allclose(lengths[0], lengths[1]) or np.allclose(lengths[2], lengths[3]):
        assert np.isclose(probs[1], probs[2])
    return probs / probs.sum()


def lower_bounds(k, n, alpha=ALPHA):
    """A zero informative-site count returns the uninformative lower bound zero."""
    k, n = np.broadcast_arrays(np.asarray(k), np.asarray(n))
    valid = n > 0
    phat = np.divide(k, n, out=np.zeros(k.shape, float), where=valid)
    spread = np.sqrt(np.divide(phat*(1-phat), n, out=np.zeros(k.shape, float),
                               where=valid))
    wald = np.maximum(0, phat - norm.isf(alpha) * spread)
    cp = np.zeros(k.shape, float)
    positive = k > 0
    cp[positive] = beta.ppf(alpha, k[positive], n[positive]-k[positive]+1)
    return cp, wald


def finite_rejection(length, probs):
    """Integrate the exact procedure's rejection rate; omitted mass < 2e-13."""
    q = sum(probs[:3])
    theta = probs[0] / q
    cutoff = int(binom.ppf(1 - 1e-13, length, q))
    total = 0.0
    for n in range(1, cutoff+1):
        ks = np.arange(n+1)
        low, _ = lower_bounds(ks, n)
        conditional = binom.pmf(ks[low > P0+1e-12], n, theta).sum()
        total += binom.pmf(n, length, q) * conditional
    return total


def main():
    tip = 0.03
    print("columns: L edge E[N] theta P0N CP_rej W_rej delta_mcse "
          "CP_cov W_cov NA0 chosenCP bonfCP finite_CP")
    for length in (150, 600, 2400):
        for edge in (0.0, 0.002, 0.008):
            probs = site_probabilities(tip, edge)
            q = sum(probs[:3])
            theta = probs[0]/q
            seed = np.random.SeedSequence([20261209, length, round(edge*1e6)])
            rng = np.random.Generator(np.random.PCG64(seed))
            counts = rng.multinomial(length, probs, size=REPS)
            n = counts[:, :3].sum(axis=1)
            cp, wald = lower_bounds(counts[:, 0], n)
            c = cp > P0 + 1e-12
            w = wald > P0 + 1e-12
            diff = w.astype(int) - c.astype(int)
            best = counts[:, :3].max(axis=1)
            cbest, _ = lower_bounds(best, n)
            bonf, _ = lower_bounds(best, n, alpha=ALPHA/3)
            out = [length*q, theta, (1-q)**length, c.mean(), w.mean(),
                   diff.std(ddof=1)/sqrt(REPS), (cp <= theta+1e-12).mean(),
                   (wald <= theta+1e-12).mean(), (n==0).mean(),
                   (cbest > P0+1e-12).mean(), (bonf > P0+1e-12).mean(),
                   finite_rejection(length, probs)]
            print(length, edge, *(f"{v:.5f}" for v in out))


    p = site_probabilities([0.01, 0.01, 0.06, 0.06], 0.0)
    print("unequal-terminal star: q and theta", sum(p[:3]), p[0]/sum(p[:3]))


if __name__ == "__main__":
    main()
