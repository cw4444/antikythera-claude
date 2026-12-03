import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / 'october-2026'))
import numpy as np,measurement_test as m,jam_test as j
m.TRIALS=200
for joint in(True,False):
    m.JOINT=joint; out=[]
    for g,(n,k,sd) in m.EDMUNDS.items():
        r=j.RADIUS[g]; m.PITCH_MM=2*np.pi*r/n; lo,hi=1.,500.
        for _ in range(16):
            mid=(lo+hi)/2; lo,hi=(mid,hi) if m.median_fraction(n,k,mid)<sd/(360/n) else (lo,mid)
        out.append(lo)
    out=np.array(out);print(joint,np.median(out),out.min(),out.max(),np.percentile(out,[25,75]))
m.JOINT=True;m.PITCH_MM=2*np.pi*15.5/64
print("b2 pitch",m.PITCH_MM)
for lim in(.04,.045,.055):
    lo,hi=1.,400.
    for _ in range(16):
        mid=(lo+hi)/2; lo,hi=(mid,hi) if m.median_fraction(64,58,mid)<lim else (lo,mid)
    print(lim,lo)
for floor in(False,True):
    m.JOINT=floor; m.PITCH_MM=1.27; print("floor joint" if floor else "floor seq",{g:round(m.median_fraction(*m.EDMUNDS[g][:2],0.001),3) for g in("d2","e3","m1","b3")})
