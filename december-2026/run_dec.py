import jam_dec as j,numpy as np,time
from multiprocessing import Pool
def one(a):
    p,seed,kw=a
    return j.trial(p,rng=np.random.default_rng(seed),**kw)[0]=="jam"
def cell(P,p,n,**kw): return sum(P.map(one,[(p,i,dict(full=False,**kw)) for i in range(n)],chunksize=1))
if __name__=="__main__":
    six=["b2-c1","d2-e2","l2-m1","m3-e3","e4-f1","m2-n1"]
    with Pool(14) as P:
        def row(lab,ps,n,**kw):
            t=time.time();r=[cell(P,p,n,**kw) for p in ps];print(lab,dict(zip(ps,r)),f"{time.time()-t:.0f}s",flush=True)
        kw48=dict(frac=.04,steps_per_tooth=48)
        row("marking 1.0",six,50,marking_deg=1.,**kw48)
        row("50/50 .5",six,50,marking_deg=.25,ecc_deg=.25,**kw48)
        row("ecc .5deg",six,50,ecc_deg=.5,**kw48)
        row("ecc .25deg",six,50,ecc_deg=.25,**kw48)
        for e in(.04,.06,.08,.12): row(f"ecc {e}mm",six,50,ecc_mm=e,**kw48)
        for g in(.4,.5,.6): row(f"G={g} ecc .12mm (jams only)",["b2-c1","d2-e2","m2-n1"],50,ecc_mm=.12,G=g,**kw48)
        for q in(1.4,1.6,1.84): row(f"pitch {q} random .06",["n2-o1","h2-i1","m2-n1"],100,frac=.06,steps_per_tooth=48,pitch=q)
        row("random .06 all pairs",j.PAIRS,50,frac=.06,steps_per_tooth=48)
        row("96 steps random .06",["n2-o1","h2-i1","m2-n1"],100,frac=.06,steps_per_tooth=96)
