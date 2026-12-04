"""Full-cycle run, see PROTOCOL-full-cycle.md. Resumable: appends one JSON line per trial."""
from driver import *
import math,os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'results-full-cycle.jsonl')
def cyc(p):
    a,b=p.split('-');na,nb=j.TEETH[a],j.TEETH[b];return na*nb//math.gcd(na,nb)/max(na,nb)
def job(a):
    p,m,seeds=a;T=cyc(p)
    r=chunk((p,seeds,1,T,.02,dict(frac=.04,marking_deg=m)))
    return [dict(pair=p,marking=m,seed=s,turns=T,outcome=x[0],at_turn=(x[1]*T if x[0] in('jam','dis') else None)) for s,x in zip(seeds,r)]
if __name__=='__main__':
    done=set()
    if os.path.exists(OUT):
        for l in open(OUT): d=json.loads(l);done.add((d['pair'],d['marking'],d['seed']))
    jobs=[(p,m,[s for s in range(i,i+2) if (p,m,s) not in done]) for p in sorted(j.PAIRS,key=cyc,reverse=True)
          for m in(0.,.5,1.) for i in range(20000,20300,2)]
    jobs=[x for x in jobs if x[2]]
    with Pool(14) as P, open(OUT,'a') as f:
        for k,res in enumerate(P.imap_unordered(job,jobs)):
            for d in res: f.write(json.dumps(d)+'\n')
            f.flush()
            if k%100==0: print(k,len(jobs),flush=True)
    print('DONE')
