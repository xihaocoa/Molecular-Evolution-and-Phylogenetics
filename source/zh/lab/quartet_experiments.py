"""Exact, deterministic model checks for the four-taxon examples. No nonstandard Python modules.
States 0/1 are abstract characters. Topology is AB|CD unless otherwise stated.
Lengths in the calculations are flip probabilities, not calendar times.
"""
from itertools import product
from math import comb, log, sqrt, exp
from collections import Counter

NAMES=("AB|CD","AC|BD","AD|BC")
ORDERS=((0,1,2,3),(0,2,1,3),(0,3,1,2))
PATTERNS=tuple("".join(map(str,row)) for row in product((0,1), repeat=4))

def transition(src, dst, flip):
    return flip if src!=dst else 1-flip

def column(pattern, terminal, middle, topo=0):
    x=list(map(int,pattern))
    a,b,c,d=ORDERS[topo]
    s=0.
    for u,v in product((0,1),repeat=2):
        w=.5*transition(u,v,middle)
        for leaf,state in ((a,u),(b,u),(c,v),(d,v)):
            w*=transition(state,x[leaf],terminal[leaf])
        s+=w
    return s

def pattern_distribution(terminal,middle,topo=0):
    result={p:column(p,terminal,middle,topo) for p in PATTERNS}
    assert abs(sum(result.values())-1)<1e-14
    return result

def informative(d):
    return [d[a]+d[b] for a,b in (("0011","1100"),("0101","1010"),("0110","1001"))]

def expected_steps(d,topo):
    singleton=sum(w for p,w in d.items() if p.count("1") in (1,3))
    f=informative(d)
    return singleton+2*sum(f)-f[topo]

def kl(p,q):
    return sum(v*log(v/q[k]) for k,v in p.items() if v)

def tail(n,x,p):
    return sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(x,n+1))

def cherry_counts(n):
    # Give a rooted labeled, strictly binary tree a Yule shape by uniform tip splitting.
    hist={1:1.}
    for size in range(2,n):
        nxt=Counter()
        for c,w in hist.items():
            nxt[c]+=w*2*c/size
            nxt[c+1]+=w*(1-2*c/size)
        hist={c:w for c,w in nxt.items() if w>1e-14}
    return hist

def results():
    for label,t,b in (("balanced",[.06]*4,.08),("two long",[.32,.025,.32,.025],.025),
                      ("star",[.10]*4,0.0)):
        p=pattern_distribution(t,b)
        print(label,"split probabilities",*[round(i,6) for i in informative(p)],
              "steps",*[round(expected_steps(p,i),6) for i in range(3)])
        print("fixed-rate alternatives KL",[round(kl(p,pattern_distribution(t,b,j)),7) for j in range(3)])
    print("long tips and increasing middle branch")
    for b in (.00,.01,.025,.05,.08,.10,.12,.15,.20,.25):
        p=pattern_distribution([.32,.025,.32,.025],b)
        print(b,*(round(x,6) for x in informative(p)))
    print("constant-rate vs mixture")
    low=pattern_distribution([.01]*4,.01)
    high=pattern_distribution([.28]*4,.28)
    mix={p:.7*low[p]+.3*high[p] for p in PATTERNS}
    avg=pattern_distribution([.091]*4,.091)
    for p in ("0000","0001","0011","0101"):
        print(p,round(mix[p],8),round(avg[p],8))
    print("Yule cherry count",cherry_counts(8),cherry_counts(12))
    print("clade support simulation uncertainty",tail(20,18,.8))
    p=pattern_distribution([.32,.025,.32,.025],.025)
    print("all detailed pattern probabilities",[(k,round(v,8)) for k,v in p.items()])

if __name__=="__main__":
    results()

def binom_mass(n,k,p):
    from math import lgamma,log1p
    if p == 0: return float(k == 0)
    if p == 1: return float(k == n)
    return exp(lgamma(n+1)-lgamma(k+1)-lgamma(n-k+1)+k*log(p)+(n-k)*log1p(-p))

def compare_two_splits(n,a,b):
    """P(count(a)>count(b)), equality, <; the third contender is not compared."""
    pa=pt=0.
    for k in range(n+1):
        any_info=binom_mass(n,k,a+b)
        if any_info<1e-15: continue
        weight=a/(a+b)
        pa+=any_info*sum(binom_mass(k,j,weight) for j in range(k//2+1,k+1))
        if k%2==0: pt+=any_info*binom_mass(k,k//2,weight)
    return pa,pt,1-pa-pt

if __name__=="__main__":
    for t,b,lab in (([.06]*4,.08,"balanced"),([.32,.025,.32,.025],.025,"long")):
        a,c,_=informative(pattern_distribution(t,b))
        for n in (20,50,200,1000):
            print("pairwise contest",lab,n,tuple(round(x,6) for x in compare_two_splits(n,a,c)))

