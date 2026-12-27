"""Reproduce Chapter 4's invented alignment. Requires only Python 3."""
from collections import Counter
from itertools import combinations, product
from math import exp, log
from random import Random

TAXA = "ABCD"
BASES = "ACGT"
PATTERNS = Counter({"AAAA": 8, "CCCC": 8, "GGGG": 8, "TTTT": 8,
                    "AAGG": 3, "CCTT": 1, "CAAA": 1, "ACAA": 1,
                    "AACA": 1, "AAAC": 1})
ORDERS = {"AB|CD": (0, 1, 2, 3), "AC|BD": (0, 2, 1, 3),
          "AD|BC": (0, 3, 1, 2)}


def jc_distance(mismatch):
    if not 0 <= mismatch < 0.75:
        raise ValueError("JC69 has no finite inverse at this mismatch.")
    return -0.75 * log(1 - 4 * mismatch / 3)


def transition(src, dst, distance):
    decay = exp(-4 * distance / 3)
    return (1 + 3 * decay) / 4 if src == dst else (1 - decay) / 4


def site_likelihood(pattern, order, terminal, internal):
    a, b, c, d = [pattern[idx] for idx in order]
    total = 0
    for root, other in product(BASES, repeat=2):
        p = 0.25 * transition(root, other, internal)
        p *= transition(root, a, terminal) * transition(root, b, terminal)
        p *= transition(other, c, terminal) * transition(other, d, terminal)
        total += p
    return total


def fitch_site(pattern, order):
    a, b, c, d = [set(pattern[idx]) for idx in order]
    left, right = (a & b or a | b), (c & d or c | d)
    return int(not (a & b)) + int(not (c & d)) + int(not (left & right))


def main():
    n_sites = sum(PATTERNS.values())
    for i, j in combinations(range(4), 2):
        mismatches = sum(n for col, n in PATTERNS.items() if col[i] != col[j])
        print(TAXA[i] + TAXA[j], mismatches, f"{jc_distance(mismatches/n_sites):.8f}")
    u, v = jc_distance(2/n_sites), jc_distance(6/n_sites)
    terminal, internal = u/2, v-u
    for name, order in ORDERS.items():
        steps = sum(n * fitch_site(col, order) for col, n in PATTERNS.items())
        log_l = sum(n * log(site_likelihood(col, order, terminal, internal))
                    for col, n in PATTERNS.items())
        print(f"{name}: steps={steps}, fixed-branch log L={log_l:.6f}")
    print(f"Exact collapsed-tie support = {1 - 0.9**n_sites:.8f}")
    rng = Random(2026)
    columns = list(PATTERNS.elements())
    replicates = 2000
    supported = 0
    for _ in range(replicates):
        bootstrap = Counter(rng.choices(columns, k=n_sites))
        lengths = [sum(n*fitch_site(c, order) for c, n in bootstrap.items())
                   for order in ORDERS.values()]
        supported += lengths[0] < min(lengths[1:])
    print(f"Monte Carlo support ({replicates} draws) = {supported/replicates:.4f}")
    r = (v/2) / 4
    print(f"Clock rate = {r:.8f} per site per Myr; cherry age = {terminal/r:.5f} Myr")


if __name__ == "__main__":
    main()
