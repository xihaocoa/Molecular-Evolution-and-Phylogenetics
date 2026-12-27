from itertools import combinations, product

diffs = ((4, 2), (3, 4), (2, -1), (1, 3))
obs = tuple(sum(pair[j] for pair in diffs)
            for j in range(2))

def totals(signs):
    return tuple(
        sum(s * pair[j] for s, pair in zip(signs, diffs))
        for j in range(2)
    )

rows = [totals(s) for s in product((1, -1), repeat=4)]
assert obs == (10, 8) and len(rows) == 16

def tail_counts(rows, obs, two_sided=False):
    f = abs if two_sided else (lambda x: x)
    vals = [(f(a), f(b)) for a, b in rows]
    thresholds = [f(x) for x in obs]
    raw, adjusted = [], []
    for j, t in enumerate(thresholds):
        raw.append(sum(v[j] >= t for v in vals))
        adjusted.append(sum(max(v) >= t for v in vals))
    return raw, adjusted

for two_sided in (False, True):
    print(*tail_counts(rows, obs, two_sided))

leaves = (14, 10, 23, 20, 32, 30, 41, 40)
global_scores = [
    2 * sum(leaves[i] for i in subset) - sum(leaves)
    for subset in combinations(range(8), 4)
]
print(sum(t >= obs[0] for t in global_scores),
      len(global_scores))
