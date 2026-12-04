from driver import *
import time
if __name__=='__main__':
  with Pool(14) as P:
    print('controls perfect',[s(cell(P,p,4,frac=0.)) for p in j.PAIRS],'sep',s(cell(P,'m2-n1',4,frac=0.,G=1.1)),'crush',s(cell(P,'m2-n1',4,frac=0.,G=0.)),flush=True)
    for p in('m2-n1','m3-e3','n2-o1'):
      t=time.time()
      for d in(0,.1,.05,.02,.01,.005): print(p,'rand.06 delta',d,s(cell(P,p,100,delta=d,frac=.06)),'jams@',[i for i,x in enumerate(cell(P,p,100,delta=d,frac=.06)) if x[0][0]=='j'][:30],round(time.time()-t),flush=True)
      for k in(1,4,8): print(p,'sub',k,s(cell(P,p,100,sub=k,delta=.02,frac=.06)),flush=True)
      for st in (48,192): 
        r=dec(P,p,100,frac=.06,steps_per_tooth=st,full=False);print(p,'dec',st,[i for i,x in enumerate(r) if x[0]=='jam'],round(time.time()-t),flush=True)
