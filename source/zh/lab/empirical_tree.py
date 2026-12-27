"""Recompute the Darwin finch exercise using only Python 3 standard modules.

Data provenance: phylobase 0.8.12, geospiza_raw$tree, Dolph Schluter via
Luke Harmon. The bundled TSV records the published vignette's rounded
edge lengths only. Use --online to read the same two printed tables anew.
R package DOI: https://doi.org/10.32614/CRAN.package.phylobase (GPL >=2).
"""
import argparse
import csv
from collections import defaultdict
from functools import lru_cache
from html.parser import HTMLParser
from itertools import combinations
from math import comb
from pathlib import Path
from statistics import mean
from urllib.request import Request, urlopen
import re

SOURCE = "https://cran.r-project.org/web/packages/phylobase/vignettes/phylobase.html"
LOCAL = Path(__file__).with_name("finch_edges.tsv")


class CodeBlocks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_pre = False
        self.fragments = []

    def handle_starttag(self, tag, attrs):
        if tag == "pre":
            self.in_pre = True
            self.fragments.append("\n")

    def handle_endtag(self, tag):
        if tag == "pre":
            self.in_pre = False
            self.fragments.append("\n")

    def handle_data(self, text):
        if self.in_pre:
            self.fragments.append(text)


def rows_from_document(document):
    parser = CodeBlocks()
    parser.feed(document)
    text = "".join(parser.fragments)
    key = re.compile(r"^#>\s*\d+\s+([A-Za-z]+)\s+(\d+)\s+\d+\s+[0-9.]+\s+tip\s*$", re.M)
    labels = {int(n): name for name, n in key.findall(text.split("nodeLabels(g1)")[0])}
    edge_text = re.search(r"edgeLength\(g1\)\s*\n((?:#>[^\n]*\n?){6})", text)
    if edge_text is None or len(labels) != 14:
        raise ValueError("Published table layout differs; inspect the cited vignette.")
    lines = [line.removeprefix("#>").split() for line in edge_text[1].splitlines()]
    results = []
    for idx in range(0, 6, 2):
        if len(lines[idx]) != len(lines[idx+1]):
            raise ValueError("Header/value count mismatch in published edge table.")
        for edge, value in zip(lines[idx], lines[idx+1]):
            parent, child = map(int, edge.split("-"))
            if parent != 0:
                results.append((parent, child, float(value), labels.get(child, "")))
    return results


def load(args):
    if args.online or args.html:
        if args.online:
            req = Request(SOURCE, headers={"User-Agent": "Educational phylogenetics exercise"})
            with urlopen(req, timeout=20) as response:
                document = response.read().decode("utf-8")
        else:
            document = args.html.read_text(encoding="utf-8")
        return rows_from_document(document)
    with LOCAL.open(encoding="utf-8-sig", newline="") as source:
        return [(int(r["parent"]), int(r["child"]), float(r["length"]), r["label"])
                for r in csv.DictReader(source, delimiter="\t")]


def analyze(rows):
    parent, length, label = {}, {}, {}
    children = defaultdict(list)
    for ancestor, node, branch, name in rows:
        if node in parent or branch < 0:
            raise ValueError("Duplicate child or invalid length")
        parent[node], length[node] = ancestor, branch
        children[ancestor].append(node)
        if name:
            label[node] = name
    roots = set(parent.values()) - set(parent)
    if len(roots) != 1 or len(rows) != 26 or len(label) != 14:
        raise ValueError("This edition expects the documented 14-tip tree")
    root = roots.pop()
    if len(set(label.values())) != len(label) or set(label) != set(parent)-set(children):
        raise ValueError("Leaf key does not match the tip set")
    tips = tuple(sorted(label))
    name_to_id = {v:k for k,v in label.items()}

    @lru_cache(None)
    def path(n):
        if n == root:
            return (root,)
        return path(parent[n]) + (n,)

    def height(n):
        return sum(length.get(k, 0) for k in path(n))

    def mrca(group):
        shared = set.intersection(*(set(path(n)) for n in group))
        return max(shared, key=lambda n: len(path(n)))

    def rooted_pd(group):
        edges = set.union(*(set(path(n)[1:]) for n in group))
        return sum(length[e] for e in sorted(edges))

    def distance(a,b):
        h = height(mrca((a,b)))
        return height(a) + height(b) - 2*h

    def mean_pairwise(group):
        return mean(distance(a,b) for a,b in combinations(group,2))

    def calculations(group):
        ancestor = mrca(group)
        pd = rooted_pd(group)
        return ancestor, height(ancestor), pd, pd-height(ancestor), mean_pairwise(group)

    descendant_count = {n:sum(n in path(i) for i in tips) for n in set(parent)|{root}}
    parents = sorted(children)
    assert all(len(children[n]) == 2 for n in parents)
    assert all(root in path(i) for i in tips)
    sackin = sum(len(path(i))-1 for i in tips)
    colless = sum(abs(descendant_count[children[n][0]] - descendant_count[children[n][1]])
                 for n in parents)
    n = len(tips)
    print("tree: tips, internal nodes, total length, min/max root-to-tip, Sackin, Colless")
    print(n, len(parents), round(sum(length.values()),6),
          round(min(map(height,tips)),6), round(max(map(height,tips)),6), sackin, colless)
    print("node, descendants, height, two child sizes")
    for k in parents:
        print(k, descendant_count[k], round(height(k),5),
              tuple(descendant_count[c] for c in children[k]))
    print("pairs [MRCA, depth, distance]")
    for pair in [("fortis","fuliginosa"),("parvulus","psittacula"),
                 ("fortis","scandens"),("fortis","pauper"),("olivacea","Pinaroloxias")]:
        a,b = (name_to_id[t] for t in pair)
        v = mrca((a,b))
        print(pair,v,round(height(v),5),round(distance(a,b),5))
    print("sample; MRCA, depth, root-inclusive PD, connecting PD, MPD")
    for names in [("fortis","fuliginosa","magnirostris","conirostris"),
                  ("fortis","pallida","Pinaroloxias","olivacea"),
                  ("fortis","pallida","Platyspiza","Pinaroloxias")]:
        print(names,tuple(round(x,5) for x in calculations([name_to_id[t] for t in names])))
    print("k, number of subsets, mean/min/max root-inclusive PD, mean MPD")
    for k in (2,4,7,10,13,14):
        sets = list(combinations(tips,k))
        vals = [rooted_pd(q) for q in sets]
        expected = sum(length[e] * (1-(comb(n-descendant_count[e],k)
                       if n-descendant_count[e] >= k else 0)/comb(n,k)) for e in length)
        assert abs(mean(vals) - expected) < 1e-10
        print(k,len(sets),*[round(v,5) for v in (expected,min(vals),max(vals),mean_pairwise(tips))])
    print("mean nearest-neighbor distance",
          round(mean(min(distance(i,j) for j in tips if i!=j) for i in tips),5))
    print("root-inclusive PD after deleting each leaf")
    for i in tips:
        group = tuple(t for t in tips if t!=i)
        print(label[i],round(rooted_pd(group),5),round(mean_pairwise(group),5))


    # Two columns of published geiger teaching measurements (six decimal places).
    # Source: https://github.com/mwpennell/traitmodels-wme/blob/master/R/fitting-models-geiger.md
    with Path(__file__).with_name("finch_traits.tsv").open(encoding="utf8",newline="") as source:
        vals = {name_to_id[r["label"]]:(float(r["wingL"]),float(r["beakD"]))
                for r in csv.DictReader(source,delimiter="\t")}
    def fit_traits(subset):
        contrasts = []
        def descend(node):
            if node in label:
                return (*subset[node], 0.0) if node in subset else None
            children_data = []
            for child in children[node]:
                got = descend(child)
                if got is not None:
                    x,y,v = got
                    children_data.append((x,y,v+length[child]))
            if len(children_data) < 2:
                return children_data[0] if children_data else None
            (x1,y1,v1),(x2,y2,v2) = children_data
            denom = v1+v2
            contrasts.append((node,(x2-x1)/denom**0.5,(y2-y1)/denom**0.5))
            return ((v2*x1+v1*x2)/denom,(v2*y1+v1*y2)/denom,v1*v2/denom)
        descend(root)
        assert len(contrasts)==len(subset)-1
        slope = sum(x*y for _,x,y in contrasts)/sum(x*x for _,x,y in contrasts)
        xx,yy=zip(*subset.values())
        ols=sum((x-mean(xx))*(y-mean(yy)) for x,y in subset.values()) / sum((x-mean(xx))**2 for x in xx)
        return ols,slope,contrasts
    ols, pic, contrasts = fit_traits(vals)
    print("traits: OLS slope, PIC slope, no. contrasts",round(ols,6),round(pic,6),len(contrasts))
    print("PIC rows (node, signed wing contrast, signed beak contrast)")
    for node,x,y in contrasts:
        print(node,round(x,5),round(y,5))
    print("drop-one OLS, PIC")
    for leaf in vals:
        ols,pic,_=fit_traits({k:v for k,v in vals.items() if k!=leaf})
        print(label[leaf],round(ols,5),round(pic,5))



if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--online", action="store_true", help="Re-read the published CRAN vignette")
    mode.add_argument("--html", type=Path, help="Read a saved copy of that HTML document")
    analyze(load(parser.parse_args()))

