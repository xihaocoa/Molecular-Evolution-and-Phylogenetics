"""Recheck the invented teaching data in the textbook (Python 3, standard library only)."""
from pathlib import Path
from itertools import combinations, product
from collections import Counter
from math import log, exp, isclose, comb, sqrt
from quartet_lab import PATTERNS, ORDERS, site_likelihood, fitch_site


def check(label, x, expected, tol=0.000005):
    if not isclose(x, expected, abs_tol=tol):
        raise ValueError(f"{label}: observed {x}, expected about {expected}")
    print(f"{label:30} {x:.9f}")


def main():
    seqs = {}
    for line in Path(__file__).with_name('quartet.fasta').read_text().splitlines():
        if line.startswith('>'):
            key = line[1:].strip()
            seqs[key] = ''
        else:
            seqs[key] += line.strip()
    if set(seqs) != set('ABCD') or any(len(x) != 40 for x in seqs.values()):
        raise ValueError('Expected the four artificial moss sequences, each with 40 characters.')
    cols = [''.join(col) for col in zip(*(seqs[k] for k in 'ABCD'))]
    if Counter(cols) != PATTERNS:
        raise ValueError('FASTA and column-pattern table differ')
    dis = {i+j: sum(a != b for a,b in zip(seqs[i],seqs[j])) for i,j in combinations('ABCD',2)}
    print('Pairs', dis)
    check('pairwise diversity', sum(dis.values())/240, 7/60)
    hsum = sum(1/i for i in range(1,4))
    check('Watterson per site', sum(len(set(c))>1 for c in cols)/(40*hsum), 0.10909)
    def distance(k):
        return -.75*log(1-4*(k/40)/3)
    h = distance(dis['AB'])/2
    v = distance(dis['AC'])
    e = v-2*h
    check('terminal', h,.02587233)
    check('internal', e,.11561301)
    for (name,order),score,ll in zip(ORDERS.items(),[8,12,12],[-95.783769,-117.946510,-117.946510]):
        check('steps '+name,sum(fitch_site(c,order) for c in cols),score)
        check('fixed log likelihood '+name,sum(log(site_likelihood(c,order,h,e)) for c in cols),ll)
    check('site bootstrap',1-(36/40)**40,.985219)
    check('block bootstrap',1-(9/10)**10,.651322)
    check('clock rate',v/8,.02091971)
    check('AB age',8*h/v,1.23674)
    def trans(i,j,p):
        return p if i!=j else 1-p
    for miss,y in [(False,.07210),(True,.1090)]:
        L=sum(.5*trans(i,0,.1)**2*trans(i,j,.2)*trans(j,1,.1)**(1 if miss else 2)
              for i,j in product([0,1],repeat=2))
        check('binary likelihood missing='+str(miss),L,y)
    check('zero-event upper bound', 1-.05**(1/40),.0721575)
    check('relative clock age',2*h/v,.30918,.00002)
    check('MCMC estimate precision',sqrt(.8*.2*19/10000),.0174,.00005)
    ps=[.012,.019,.041,.120,.400]
    bh=[min([1]+[p*len(ps)/(k+1) for k,p in enumerate(ps) if k>=i]) for i in range(len(ps))]
    for i,(p,b) in enumerate(zip(bh,[.0475,.0475,.0683333,.15,.4])):
        check('BH rank '+str(i+1),p,b)
    check('coalescent scale',(6*1+3*2+1*6)/3,6)
    check('tree draw discordance',1-sum(p*q for p,q in zip([.5,.45,.05],[.45,.5,.05])),.5475)
    check('Poisson <=2',exp(-8)*(1+8+32),.01375,.00001)
    check('rarefaction',sum(1-comb(6-n,2)/comb(6,2) for n in [3,2,1]),26/15)
    check('pooled odds ratio',(27/73)**2,.1368,.00005)
    check('additive residual',3-(10+7/6*(-2-1)),-3.5)
    print('All checks passed.')


if __name__=='__main__':
    main()

