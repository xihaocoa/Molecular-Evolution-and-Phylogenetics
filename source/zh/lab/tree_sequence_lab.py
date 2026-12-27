"""Appendix M: an exact four-haplotype table example. Python 3; no packages."""
from collections import Counter, defaultdict
from itertools import combinations
from math import isclose

LENGTH = 10
SAMPLES = tuple(range(4))
PAIRS = tuple(combinations(SAMPLES, 2))
TIMES = {0: 0, 1: 0, 2: 0, 3: 0, 4: 1, 5: 2, 6: 2,
         7: 1.5, 8: 5, 9: 6, 10: 3}
# (left, right, parent, children): expand each group into single-child edges.
GROUPS = [(0, 7, 4, (0, 1)), (0, 4, 5, (2, 3)), (0, 4, 8, (4, 5)),
          (4, 7, 10, (2, 3)), (4, 7, 9, (4, 10)), (7, 10, 6, (0, 2)),
          (7, 10, 7, (1, 3)), (7, 10, 9, (6, 7))]
EDGES = [(l, r, p, c) for l, r, p, children in GROUPS for c in children]
ANCESTRAL = {1: "A", 4: "C", 6: "G", 7: "T", 8: "A", 9: "G"}
# (mutation id, position, node, new state, parent mutation id)
MUTATIONS = [(0, 1, 4, "G", None), (1, 4, 10, "T", None),
             (2, 4, 3, "C", 1), (3, 6, 9, "A", None),
             (4, 7, 6, "C", None), (5, 7, 7, "C", None),
             (6, 8, 6, "G", None), (7, 8, 2, "T", 6)]


def local_trees():
    """Yield independent parent maps for half-open intervals."""
    starts, stops = defaultdict(list), defaultdict(list)
    for left, right, parent, child in EDGES:
        assert 0 <= left < right <= LENGTH and TIMES[parent] > TIMES[child]
        starts[left].append((parent, child))
        stops[right].append((parent, child))
    breaks = sorted({0, LENGTH, *starts, *stops})
    parents = {}
    for i, left in enumerate(breaks):
        for parent, child in stops[left]:
            assert parents.pop(child) == parent
        for parent, child in starts[left]:
            assert child not in parents
            parents[child] = parent
        if i + 1 < len(breaks):
            yield left, breaks[i+1], parents.copy()
    assert not parents


def lineage(node, parents):
    path = [node]
    while path[-1] in parents:
        path.append(parents[path[-1]])
    return path


def mrca(a, b, parents):
    b_path = set(lineage(b, parents))
    return next((n for n in lineage(a, parents) if n in b_path), None)


def alleles(pos, parents):
    """Walk the ancestral path from root to sample; check mutation parent IDs."""
    by_node = defaultdict(list)
    for mid, site, node, state, previous in MUTATIONS:
        if site == pos:
            by_node[node].append((mid, state, previous))
    result = []
    for sample in SAMPLES:
        state, last = ANCESTRAL[pos], None
        for node in reversed(lineage(sample, parents)):
            for mid, derived, previous in by_node[node]:
                assert previous == last
                state, last = derived, mid
        result.append(state)
    return result


def run():
    times_sum = Counter()
    differences = Counter()
    length_sum = Counter()
    genotypes = {}
    for left, right, parents in local_trees():
        span = right - left
        paths = [lineage(n, parents) for n in SAMPLES]
        heads = {path[-1] for path in paths}
        assert len(heads) == 1
        descendants = Counter(n for path in paths for n in path)
        local_lengths = Counter()
        for child, parent in parents.items():
            size = descendants[child]
            local_lengths[size] += TIMES[parent] - TIMES[child]
        ages = {}
        for pair in PAIRS:
            ancestor = mrca(*pair, parents)
            assert ancestor is not None
            ages[pair] = TIMES[ancestor]
            times_sum[pair] += span * ages[pair]
        for size, length in local_lengths.items():
            length_sum[size] += span * length
        for pos in ANCESTRAL:
            if left <= pos < right:
                state = alleles(pos, parents)
                genotypes[pos] = "".join(state)
                for a, b in PAIRS:
                    differences[a, b] += int(state[a] != state[b])
        print(f"[{left}, {right})", "root age", TIMES[next(iter(heads))],
              "B1, B2", local_lengths[1], local_lengths[2],
              "pair ages", [ages[p] for p in PAIRS])

    mean_mrca = sum(times_sum.values()) / (LENGTH * len(PAIRS))
    mean_distance = sum(differences.values()) / (LENGTH * len(PAIRS))
    assert genotypes == {1: "GGAA", 4: "CCTC", 6: "AAAA",
                         7: "CCCC", 8: "GATA", 9: "GGGG"}
    assert [differences[p] for p in PAIRS] == [1, 3, 2, 3, 1, 2]
    assert isclose(times_sum[0, 1] / LENGTH, 2.5)
    assert isclose(mean_mrca, 258.5 / 60)
    assert isclose(sum(length_sum.values()) / LENGTH, 14.65)
    assert isclose(mean_distance, .2)
    print("Genotypes A,B,C,D:", genotypes)
    print("Mean MRCA time:", mean_mrca)
    print("Mean pair path:", 2 * mean_mrca)
    print("Mean site diversity per coordinate:", mean_distance)
    print("Average B1, B2:", length_sum[1] / LENGTH, length_sum[2] / LENGTH)


if __name__ == "__main__":
    run()

