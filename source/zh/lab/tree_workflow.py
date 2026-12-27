"""Eight hypothetical moss accessions. Python 3 standard library only."""
import argparse
from collections import Counter
from hashlib import sha256
from itertools import combinations
from math import exp, log
from pathlib import Path
from random import Random

DNA = "ACGT"
TIPS = tuple("ABCDEFGH")
CHILDREN = {
    "ROOT": ("LEFT", "RIGHT"), "LEFT": ("AB", "CD"),
    "RIGHT": ("EF", "GH"), "AB": ("A", "B"), "CD": ("C", "D"),
    "EF": ("E", "F"), "GH": ("G", "H"),
}
AGE = {"ROOT": 8., "LEFT": 5., "RIGHT": 5., "AB": 2., "CD": 3.,
       "EF": 3., "GH": 1., **dict.fromkeys(TIPS, 0.), "H": 0.5}
PARTITIONS = [("slow", 96, .014), ("fast", 144, .032)]
ID = {t: f"Moss_{t}" for t in TIPS}
SEED = 20261209


def mutate(state, length, rate, rng):
    """One draw from JC69's transition probabilities."""
    same = (1 + 3 * exp(-4 * rate * length / 3)) / 4
    other = (1 - same) / 3
    target = rng.random()
    cumulative = 0.0
    for nucleotide in DNA:
        cumulative += same if nucleotide == state else other
        if target <= cumulative:
            return nucleotide
    return DNA[-1]  # floating-point roundoff only


def simulate(seed=SEED):
    rng = Random(seed)
    columns = {t: [] for t in TIPS}

    def visit(node, state, rate):
        if node not in CHILDREN:
            columns[node].append(state)
            return
        for child in CHILDREN[node]:
            child_state = mutate(state, AGE[node] - AGE[child], rate, rng)
            visit(child, child_state, rate)

    for _, length, rate in PARTITIONS:
        for _ in range(length):
            visit("ROOT", DNA[int(4 * rng.random())], rate)
    for taxon, site in [("B", 25), ("G", 143)]:
        base = columns[taxon][site - 1]
        columns[taxon][site - 1] = "R" if base in "AG" else "Y"
    for position in range(109, 113):
        columns["F"][position - 1] = "-"
    for t in TIPS:
        columns[t][229] = "N"  # one-based site 230, all missing
    for position in [36, 37, 205]:
        columns["H"][position - 1] = "?"
    return {ID[t]: "".join(columns[t]) for t in TIPS}


def newick(node="ROOT", parent=None, scale=1.):
    children = CHILDREN.get(node, ())
    value = (("(" + ",".join(newick(c, node, scale) for c in children) + ")")
             if children else ID[node])
    return value + (";" if parent is None else f":{scale*(AGE[parent]-AGE[node]):g}")


def parse_fasta(contents):
    """Retains the complete, whitespace-free ID and rejects repeated names."""
    result, current, buffer = {}, None, []
    for line in contents.splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith(">"):
            if current is not None:
                result[current] = "".join(buffer)
            current, buffer = line[1:], []
            if not current or current in result or len(current.split()) != 1:
                raise ValueError("IDs must be unique, nonempty and free of whitespace")
        elif current is None:
            raise ValueError("sequence before identifier")
        else:
            if any(base not in "ACGTRYN?-" for base in line):
                raise ValueError("invalid or unsupported character")
            buffer.append(line)
    if current is not None:
        result[current] = "".join(buffer)
    if not result or len({len(v) for v in result.values()}) != 1:
        raise ValueError("no sequences or unequal alignment lengths")
    if not next(iter(result.values())):
        raise ValueError("alignment has no sites")
    return result


def classify(alignment, start, end):
    """Disjoint column categories using strict complete-case classification."""
    values = list(alignment.values())
    counts = Counter()
    for j in range(start - 1, end):
        column = [s[j] for s in values]
        if all(c not in DNA for c in column):
            counts["unresolved_all"] += 1
        elif any(c not in DNA for c in column):
            counts["partial"] += 1
        else:
            n = Counter(column)
            if len(n) == 1:
                counts["constant"] += 1
            elif sum(v >= 2 for v in n.values()) >= 2:
                counts["informative"] += 1
            else:
                counts["other_variable"] += 1
    return counts


def pair_counts(alignment, i, j, start=1, end=240, all_taxa=False):
    rows = list(alignment.values())
    a, b = alignment[ID[i]], alignment[ID[j]]
    n = diff = 0
    for pos in range(start - 1, end):
        if all_taxa and any(row[pos] not in DNA for row in rows):
            continue
        if a[pos] in DNA and b[pos] in DNA:
            n += 1
            diff += a[pos] != b[pos]
    return n, diff


def emit(out, data):
    out.mkdir(parents=True, exist_ok=True)
    for name, s in data.items():
        p = out / name
        if p.exists() and p.read_bytes() != s.encode("ascii"):
            raise SystemExit(f"Refusing to replace a different file: {p}")
    for name, s in data.items():
        (out / name).write_bytes(s.encode("ascii"))


def rate_loglike(alignment, start, stop):
    """Return ln L(rate) holding this known time tree fixed."""
    patterns = Counter(zip(*(alignment[ID[t]][start-1:stop] for t in TIPS)))
    allowed = {**{b:b for b in DNA}, "R":"AG", "Y":"CT",
               "N": DNA, "?": DNA, "-": DNA}
    order = ("AB", "CD", "EF", "GH", "LEFT", "RIGHT", "ROOT")
    leaf_vectors = {k:[int(b in states) for b in DNA] for k,states in allowed.items()}

    def score(rate):
        weights = {}
        for parent, cs in CHILDREN.items():
            for child in cs:
                a = exp(-4*rate*(AGE[parent]-AGE[child])/3)
                weights[child] = ((1-a)/4, a)
        total = 0.0
        for pattern, count in patterns.items():
            vectors = {t:leaf_vectors[x] for t,x in zip(TIPS,pattern)}
            for node in order:
                combined = [1.,1.,1.,1.]
                for child in CHILDREN[node]:
                    b, a = weights[child]
                    v = vectors[child]
                    off = b*sum(v)
                    combined = [cur*(off+a*val) for cur,val in zip(combined,v)]
                vectors[node] = combined
            total += count*log(sum(vectors["ROOT"])/4)
        return total
    return score


def grid_refine(score):
    """Use explicit coarse scan, then bounded golden section around best cell."""
    grid = [i/500 for i in range(1,76)]
    best = max(range(len(grid)), key=lambda i: score(grid[i]))
    if best in (0,len(grid)-1):
        return grid[best], score(grid[best])
    lo, hi = grid[best-1], grid[best+1]
    fraction = (5**.5-1)/2
    for _ in range(30):
        left, right = hi-fraction*(hi-lo), lo+fraction*(hi-lo)
        if score(left) < score(right):
            lo=left
        else:
            hi=right
    r = (lo+hi)/2
    return r,score(r)



def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="write inputs into this directory")
    args = parser.parse_args()
    a = simulate()
    fa = "".join(f">{name}\n{seq}\n" for name, seq in a.items())
    assert parse_fasta(fa) == a
    print("taxa", len(a), "sites", len(next(iter(a.values()))),
          "FASTA SHA256", sha256(fa.encode("ascii")).hexdigest())
    keys = ("constant", "other_variable", "informative", "partial", "unresolved_all")
    print("region", *keys)
    for label, start, end in [("slow",1,96), ("fast",97,240), ("all",1,240)]:
        c = classify(a, start, end)
        assert sum(c.values()) == end - start + 1
        print(label, *(c[k] for k in keys))
    print("pair compared differing JC69_completepair alltaxa_compared alltaxa_differing")
    for i, j in [("A","B"), ("A","C"), ("A","H"), ("E","F"), ("G","H")]:
        n, diff = pair_counts(a,i,j)
        n_all, diff_all = pair_counts(a,i,j, all_taxa=True)
        print(i+j,n,diff,f"{-.75*log(1-4*diff/(3*n)):.6f}",n_all,diff_all)
    print("AB partitions", [pair_counts(a,"A","B",s,e) for s,e in [(1,96),(97,240)]])
    print("A or B ambiguous 25", a["Moss_A"][24], a["Moss_B"][24])
    maps = [str(i) for i in range(1,241)]
    masked = [v for v in range(1,241) if all(s[v-1] in DNA for s in a.values())]
    print("strict_complete_kept",len(masked),"boundary_new",
          sum(p<=96 for p in masked),"masked_old",*[int(x) for x in maps if int(x) not in masked])
    print("generating chronogram",newick())
    descendants = {}
    def members(v):
        if v not in CHILDREN:
            descendants[v] = {v}
        else:
            descendants[v] = set.union(*(members(c) for c in CHILDREN[v]))
        return descendants[v]
    members("ROOT")
    for i,j in combinations(TIPS,2):
        ancestor = min((v for v,leaves in descendants.items() if {i,j}<=leaves),
                       key=AGE.__getitem__)
        d = 2*AGE[ancestor]-AGE[i]-AGE[j]
        assert d >= 0
    s1, s2 = rate_loglike(a,1,96), rate_loglike(a,97,240)
    r1, ll1 = grid_refine(s1)
    r2, ll2 = grid_refine(s2)
    rp, llp = grid_refine(lambda r:s1(r)+s2(r))
    print('known clock durations, fitted rates and log L')
    for name, r, ell in [('slow',r1,ll1),('fast',r2,ll2),('pooled',rp,llp)]:
        print(name, f'{r:.7f}', f'{ell:.6f}')
    print('log L by partition at generating rates',f'{s1(.014):.6f}',f'{s2(.032):.6f}')
    print('log L at generating rates',f'{s1(.014)+s2(.032):.6f}')
    print('twice log-likelihood difference',f'{2*(ll1+ll2-llp):.6f}')
    if args.out:
        data = {"moss8.fasta":fa,"chronogram.nwk":newick()+"\n",
                "parts.nex":"#nexus\nbegin sets;\n  charset slow = 1-96;\n"
                            "  charset fast = 97-240;\nend;\n",
                "tips.tsv":"id\tage_before_present\n"+
                    "".join(f"{ID[t]}\t{AGE[t]:g}\n" for t in TIPS),
                "complete_columns.tsv":"new_site\toriginal_site\n"+
                    "".join(f"{i}\t{old}\n" for i,old in enumerate(masked,1))}
        for name, first, last, rate in [('slow',1,96,.014),('fast',97,240,.032)]:
            data[name+'.fasta'] = ''.join('>'+key+'\n'+v[first-1:last]+'\n' for key,v in a.items())
            data[name+'_subst.nwk'] = newick(scale=rate)+'\n'
        emit(args.out,data)


if __name__ == "__main__":
    main()
