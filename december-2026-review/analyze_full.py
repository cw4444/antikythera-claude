"""Analysis fixed in PROTOCOL-full-cycle.md. Written before the run."""
import json,os
from collections import defaultdict
from scipy.stats import beta,binomtest
IN=os.path.join(os.path.dirname(os.path.abspath(__file__)),'results-full-cycle.jsonl')
A=.05/15
R=defaultdict(dict)
for l in open(IN):
    d=json.loads(l); R[(d['pair'],d['marking'])][d['seed']]=d
def jam(d): return d['outcome'] in('jam','jam0')
def lo(k,n,a): return 0. if k==0 else beta.ppf(a,k,n-k+1)
def hi(k,n,a): return 1. if k==n else beta.ppf(1-a,k+1,n-k)
pairs=sorted({p for p,_ in R},key=lambda p:-max(d['turns'] for d in R[(p,0.)].values()) if (p,0.) in R else 0)
print('pair    turns | marking: jams/n  rate  [lower .05/15, upper .05/15] verdict | first-turn/later | McNemar vs none (Bonferroni)')
for p in pairs:
    for m in(0.,.5,1.):
        if (p,m) not in R: continue
        T=R[(p,m)]; n=len(T); k=sum(jam(d) for d in T.values()); other=sum(d['outcome'] not in('ok','jam','jam0') for d in T.values())
        l,h=lo(k,n,A),hi(k,n,A); v='FAIL' if l>.01 else 'pass' if h<.01 else 'undecided'
        early=sum(jam(d) and (d['at_turn'] or 0)<=1 for d in T.values())
        mc=''
        if m and (p,0.) in R:
            B=R[(p,0.)]; s=set(T)&set(B); b=sum(jam(T[x]) and not jam(B[x]) for x in s); c=sum(jam(B[x]) and not jam(T[x]) for x in s)
            mc=f'new {b} lost {c} p={min(1,15*binomtest(b,b+c).pvalue):.3g}' if b+c else 'new 0 lost 0'
        print(f'{p:6} {max(d["turns"] for d in T.values()):5.0f} | {m:3.1f}: {k:3}/{n} {100*k/n:5.2f}% [{100*l:5.2f}, {100*h:5.2f}] {v:9} | {early}/{k-early} | {mc}'+(f' | other outcomes {other}' if other else ''))
