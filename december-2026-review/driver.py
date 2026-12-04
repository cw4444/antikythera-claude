import os,exact as e,json,subprocess,numpy as np,jam_dec as j
from multiprocessing import Pool
from collections import Counter
def chunk(a):
    pair,seeds,sub,turns,delta,kw=a; L=[]
    for sd in seeds:
        A,B,OB,al,be,Rb=e.setup(pair,sd,**kw)
        L.append(json.dumps(dict(PA=e.poly(A,sub).tolist(),PB=e.poly(B,sub).tolist(),C=float(OB[0]),na=A.n,nb=B.n,al=al,be=be,Ra=A.R,Rb=Rb,turns=turns,delta=delta)))
    r=subprocess.run(['node',os.path.join(os.path.dirname(os.path.abspath(__file__)),'exact_kernel.js')],input='\n'.join(L),capture_output=True,text=True)
    if r.returncode: raise RuntimeError(r.stderr)
    return json.loads(r.stdout)
def cell(P,pair,n,sub=1,turns=1,delta=.02,**kw):
    r=P.map_async(chunk,[(pair,list(range(i,min(n,i+4))),sub,turns,delta,kw) for i in range(0,n,4)],chunksize=1).get()
    return [x for c in r for x in c]
def s(r): c=Counter(x[0] for x in r); return f"{c['jam']+c['jam0']}j/{c['dis']}d"+(f"/{c['stall']+c['iter']}?" if c['stall']+c['iter'] else '')
def dec1(a):
    p,sd,kw=a; return j.trial(p,rng=np.random.default_rng(sd),**kw)
def dec(P,p,n,**kw): return P.map(dec1,[(p,i,kw) for i in range(n)],chunksize=1)
