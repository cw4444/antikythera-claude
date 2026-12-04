from driver import *
import time
six=["b2-c1","d2-e2","l2-m1","m3-e3","e4-f1","m2-n1"]
if __name__=='__main__':
  with Pool(14) as P:
    def row(lab,ps,n,**kw):
      t=time.time();print(lab.ljust(30),{p:s(cell(P,p,n,**kw)) for p in ps},round(time.time()-t),flush=True)
    f=dict(frac=.04)
    for sub in(1,4):
      row(f'sub{sub} none',six,50,sub=sub,**f)
      row(f'sub{sub} marking 1.0',six,50,sub=sub,marking_deg=1.,**f)
      row(f'sub{sub} 50/50 .5',six,50,sub=sub,marking_deg=.25,ecc_deg=.25,**f)
      row(f'sub{sub} ecc .25deg',six,50,sub=sub,ecc_deg=.25,**f)
      for e_ in(.06,.08,.12): row(f'sub{sub} ecc {e_}mm',six,50,sub=sub,ecc_mm=e_,**f)
      for g in(.4,.5,.6): row(f'sub{sub} G={g} ecc .12',["b2-c1","d2-e2","m2-n1"],50,sub=sub,ecc_mm=.12,G=g,**f)
    r=dec(P,'m2-n1',50,frac=.04,ecc_mm=.12,G=.6,steps_per_tooth=48,full=True)
    print('dec full=True m2-n1 G.6',Counter(r),flush=True)
    row('none all15 n=300',j.PAIRS,300,**f)
    row('marking 1 all15 n=300',j.PAIRS,300,marking_deg=1.,**f)
    row('random .06',["n2-o1","h2-i1","m3-e3"],100,frac=.06)
    for p,k in(("m2-n1",15),("b2-c1",19)):
      for tr in(1,k): row(f'horizon {tr}x ecc .06',[p],50,turns=tr,ecc_mm=.06,**f)
    for tr in(1,5): row(f'horizon {tr}x ecc .06',['m3-e3'],50,turns=tr,ecc_mm=.06,**f)
    print('DONE')
