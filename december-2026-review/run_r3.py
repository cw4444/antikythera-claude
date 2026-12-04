from driver import *
from scipy.stats import binomtest
J=lambda r:np.array([x[0][0]=='j' for x in r])
def full_clear(A,B,OA,OB,al,be): # original tip test, no pruning
    pa=A.to_world(np.arange(A.n),OA,al)[0];v=B.to_body(pa,OB,be);ok=(np.hypot(*v.T)>=B.outline(np.arctan2(v[:,1],v[:,0]))).all()
    pb=B.to_world(np.arange(B.n),OB,be)[0];v=A.to_body(pb,OA,al);return bool(ok and (np.hypot(*v.T)>=A.outline(np.arctan2(v[:,1],v[:,0]))).all())
def static(a):
    p,sd=a;c=Counter();rng=np.random.default_rng(10**6+sd);A,B,OB,al,be,Rb=e.setup(p,sd,frac=.06,ecc_mm=.12);O=np.zeros(2)
    s1,s8=e.Pair(A,B,OB,1),e.Pair(A,B,OB,8);pb=2*np.pi/B.n
    for _ in range(4):
        al=rng.uniform(0,2*np.pi);be=rng.uniform(0,2*np.pi);g=be+np.linspace(0,-1.6*pb,481);ok=j.clear(A,B,O,OB,al,g)
        for i in range(0,481,8):
            f=full_clear(A,B,O,OB,al,g[i]);a=not s8.overlap(al,g[i]);b=not s1.overlap(al,g[i])
            c['n']+=1;c['pruned!=unpruned']+=bool(ok[i])!=f;c['tip clear, polar polygon overlaps']+=f and not a;c['tip blocked, polar polygon clear']+=(not f) and a
            c['polar clear, straight overlaps']+=a and not b;c['polar overlaps, straight clear']+=(not a) and b
    return c
if __name__=='__main__':
  with Pool(14) as P:
    for p in('m2-n1','m3-e3','d2-e2','n2-o1'):
        c=Counter()
        for x in P.map(static,[(p,i) for i in range(28)],chunksize=1): c.update(x)
        print('static',p,dict(c),flush=True)
    f=dict(frac=.04); sel=['m3-e3','m2-n1','n2-o1','h2-i1']; base={}
    for p in j.PAIRS: base[p]=J(cell(P,p,300,**f))
    tot=[0,0]
    for m in(.25,.5,1.):
      for p in (j.PAIRS if m!=.25 else sel):
        r=J(cell(P,p,300,marking_deg=m,**f));b=int((r&~base[p]).sum());c=int((base[p]&~r).sum())
        if m==1.: tot[0]+=b;tot[1]+=c
        if r.sum()+base[p].sum(): print(f'marking {m}',p,'none',base[p].sum(),'marked',r.sum(),'new',b,'lost',c,'McNemar p',round(binomtest(b,b+c).pvalue,4) if b+c else '-',flush=True)
    print('pooled 1.0 new/lost',tot)
    for m in(0.,1.): # convergence + fresh seeds come from larger range
        print('delta.005 marking',m,{p:int(J(cell(P,p,300,delta=.005,marking_deg=m,**f)).sum()) for p in('m3-e3','n2-o1')},flush=True)
    for m in(0.,.5,1.):
        r={p:int(J(P.map_async(chunk,[(p,list(range(10000+i,10004+i)),1,1,.02,dict(marking_deg=m,**f)) for i in range(0,600,4)]).get() and [x for c in P.map(chunk,[(p,list(range(10000+i,10004+i)),1,1,.02,dict(marking_deg=m,**f)) for i in range(0,600,4)]) for x in c]).sum()) for p in('m3-e3','n2-o1')}
        print('fresh seeds n=600 marking',m,r,flush=True)
    for p in('b2-c1','d2-e2','m2-n1'):
      for g in(.35,.4,.45,.5,.55,.6):
        r=cell(P,p,100,ecc_mm=.12,G=g,**f);q=cell(P,p,100,ecc_mm=.12,G=g,delta=0,**f)
        w=max(x[2] for x in r if len(x)>2)/(2*np.pi/j.TEETH[p.split('-')[1]])
        print(p,'G',g,'loaded',s(r),'mid-backlash',s(q),'start-jams',sum(x[0]=='jam0' for x in r),'max free play/pitch',round(w,2),flush=True)
    print('DONE')
