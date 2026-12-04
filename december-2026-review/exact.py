"""Independent check. No alpha step, no beta grid: alternately rotate one gear up to analytic first
vertex-edge contact. Jam = free interval of gear 2 closes to <1e-4 mm. Disengaged = interval >= 1 pitch."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','december-2026'))
import numpy as np, jam_dec as j
T=2*np.pi
def poly(g,sub):
    a=g.prof_ang; r=g.prof_rad
    if sub==1: pa,pr=a,r                       # straight Cartesian flanks
    else:                                      # polyline of the original polar-linear flanks
        an=np.r_[a[1:],a[0]+T]; rn=np.r_[r[1:],r[0]]; t=np.arange(sub)/sub
        pa=(a[:,None]+(an-a)[:,None]*t).ravel(); pr=(r[:,None]+(rn-r)[:,None]*t).ravel()
    P=np.c_[pr*np.cos(pa),pr*np.sin(pa)]-g.E   # about the axis
    return P
def rot(P,t):
    c,s=np.cos(t),np.sin(t); return np.c_[c*P[:,0]-s*P[:,1],s*P[:,0]+c*P[:,1]]
def hits(V,S0,S1,O):
    """Angles (mod 2pi, ccw) by which points V turn about O to land on segments S."""
    V=V-O; S0=S0-O; d=S1-O-S0
    rho2=(V**2).sum(1)[:,None]; a=(d**2).sum(1)[None]; b=(S0*d).sum(1)[None]; c=(S0**2).sum(1)[None]-rho2
    disc=b*b-a*c; ok=disc>=0; q=np.sqrt(np.where(ok,disc,0)); th=np.arctan2(V[:,1],V[:,0])[:,None]
    out=[]
    for sg in(-1,1):
        u=(-b+sg*q)/a; m=ok&(u>=0)&(u<=1)
        if m.any():
            x=S0[None,:,0]+u*d[None,:,0]; y=S0[None,:,1]+u*d[None,:,1]
            out.append(((np.arctan2(y,x)-th)%T)[m])
    return np.concatenate(out) if out else np.empty(0)
class Pair:
    def __init__(s,A,B,OB,sub):
        s.PA,s.PB=poly(A,sub),poly(B,sub); s.OB=OB; C=OB[0]
        ra=np.hypot(*s.PA.T).max(); rb=np.hypot(*s.PB.T).max()
        def lens(r1,r2): return np.arccos(np.clip((C*C+r1*r1-r2*r2)/(2*C*r1),-1,1))
        s.wa=lens(ra,rb); s.wb=lens(rb,ra); s.pa=T/A.n; s.pb=T/B.n
        s.aa=np.arctan2(s.PA[:,1],s.PA[:,0]); s.ab=np.arctan2(s.PB[:,1],s.PB[:,0])
    def win(s,P,ang,t,c,w):
        d=(ang+t-c+np.pi)%T-np.pi; m=abs(d)<w; e=m|np.roll(m,-1)
        return rot(P[m],t),rot(P[e],t),rot(np.roll(P,-1,0)[e],t)
    def get(s,al,be):
        A=s.win(s.PA,s.aa,al,0,s.wa+2.2*s.pa); B=s.win(s.PB,s.ab,be,np.pi,s.wb+2.2*s.pb)
        return A,tuple(x+s.OB for x in B)
    def interval(s,al,be):
        A,B=s.get(al,be); f=hits(B[0],A[1],A[2],s.OB); g=(-hits(A[0],B[1],B[2],s.OB))%T
        h=np.r_[f,g]; L=1.2*s.pb
        return min(L,h.min(initial=L)),min(L,((-h)%T).min(initial=L))      # ccw room, cw room
    def advance(s,al,be):
        A,B=s.get(al,be); O=np.zeros(2); h=np.r_[hits(A[0],B[1],B[2],O),(-hits(B[0],A[1],A[2],O))%T]
        return min(.25*s.pa,h.min(initial=9.))
    def overlap(s,al,be):
        A,B=s.get(al,be)
        p,r=A[1][:,None],(A[2]-A[1])[:,None]; q,t=B[1][None],(B[2]-B[1])[None]
        cr=lambda x,y:x[...,0]*y[...,1]-x[...,1]*y[...,0]
        k=cr(r,t); k=np.where(k==0,1e-30,k); u=cr(q-p,t)/k; v=cr(q-p,r)/k
        return bool(((u>=0)&(u<=1)&(v>=0)&(v<=1)).any())
def setup(pair,seed,frac,marking_deg=0.,ecc_deg=0.,ecc_mm=None,G=.4,pitch=None):
    rng=np.random.default_rng(seed); na,nb,Ra,Rb=j.pair_radii(pair)
    if pitch: Ra,Rb=na*pitch/T,nb*pitch/T
    ea=ecc_mm if ecc_mm is not None else np.radians(ecc_deg)*Ra
    eb=ecc_mm if ecc_mm is not None else np.radians(ecc_deg)*Rb
    A=j.Gear(na,Ra,frac,marking_deg,ea,rng);B=j.Gear(nb,Rb,frac,marking_deg,eb,rng)
    return A,B,np.array([Ra+Rb-j.H+G*j.H,0.]),rng.uniform(0,T),rng.uniform(0,T),Rb
def run(pair,seed,sub=1,turns=1,place=.5,**kw):
    A,B,OB,al,be0,Rb=setup(pair,seed,**kw); s=Pair(A,B,OB,sub)
    for be in be0-np.linspace(0,1.6*s.pb,481):
        if not s.overlap(al,be): break
    else: return 'jam0',0.
    need=turns*max(A.n,B.n)*s.pa; done=0.; it=0; wmin=9
    while done<need:
        up,dn=s.interval(al,be); w=up+dn; wmin=min(wmin,w*Rb)
        if w>=s.pb: return 'dis',done/need
        if w*Rb<1e-4: return 'jam',done/need
        be+=up-place*w                       # gear 2 turns cw (negative); place = fraction ahead of ccw limit
        d=.9*s.advance(al,be); al+=d; done+=d; it+=1
        if it>400000: return 'iter',done/need
    return 'ok',wmin
