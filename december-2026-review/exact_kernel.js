const T=2*Math.PI,md=x=>{x%=T;return x<0?x+T:x};
function prep(P){const n=P.length;return {n,x:Float64Array.from(P,p=>p[0]),y:Float64Array.from(P,p=>p[1]),a:Float64Array.from(P,p=>Math.atan2(p[1],p[0])),R:Math.max(...P.map(p=>Math.hypot(...p)))}}
function win(g,t,c,w,ox){const V=[],S=[],ct=Math.cos(t),st=Math.sin(t),n=g.n;
 const inn=i=>{let d=md(g.a[i]+t-c+Math.PI)-Math.PI;return d<w&&d>-w};
 const X=i=>ct*g.x[i]-st*g.y[i]+ox,Y=i=>st*g.x[i]+ct*g.y[i];
 for(let i=0;i<n;i++){const k=(i+1)%n,a=inn(i),b=inn(k);if(a)V.push(X(i),Y(i));if(a||b)S.push(X(i),Y(i),X(k),Y(k))}return [V,S]}
// cb(angle ccw)
function hits(V,S,ox,cb){for(let e=0;e<S.length;e+=4){const sx=S[e]-ox,sy=S[e+1],dx=S[e+2]-S[e],dy=S[e+3]-S[e+1];const a=dx*dx+dy*dy,b=sx*dx+sy*dy,c0=sx*sx+sy*sy;
 for(let i=0;i<V.length;i+=2){const vx=V[i]-ox,vy=V[i+1],D=b*b-a*(c0-vx*vx-vy*vy);if(D<0)continue;const q=Math.sqrt(D);
  for(let sg=-1;sg<2;sg+=2){const u=(-b+sg*q)/a;if(u<0||u>1)continue;const x=sx+u*dx,y=sy+u*dy;cb(md(Math.atan2(vx*y-vy*x,vx*x+vy*y)))}}}}
function overlap(A,B){const p=A[1],q=B[1];for(let i=0;i<p.length;i+=4)for(let k=0;k<q.length;k+=4){
 const rx=p[i+2]-p[i],ry=p[i+3]-p[i+1],tx=q[k+2]-q[k],ty=q[k+3]-q[k+1],cr=rx*ty-ry*tx;if(!cr)continue;const wx=q[k]-p[i],wy=q[k+1]-p[i+1];
 const u=(wx*ty-wy*tx)/cr,v=(wx*ry-wy*rx)/cr;if(u>=0&&u<=1&&v>=0&&v<=1)return true}return false}
function run(t){const A=prep(t.PA),B=prep(t.PB),C=t.C,pa=T/t.na,pb=T/t.nb;
 const lens=(r,s)=>Math.acos(Math.max(-1,Math.min(1,(C*C+r*r-s*s)/(2*C*r))));
 const wa=lens(A.R,B.R)+2.2*pa,wb=lens(B.R,A.R)+2.2*pb;let al=t.al,be,ok=false,WA,WB;
 const get=()=>{WA=win(A,al,0,wa,0);WB=win(B,be,Math.PI,wb,C)};
 for(let i=0;i<481;i++){be=t.be-1.6*pb*i/480;get();if(!overlap(WA,WB)){ok=true;break}}
 if(!ok)return['jam0',0,0];
 const need=t.turns*Math.max(t.na,t.nb)*pa;let done=0,wmin=9,wmax=0,stall=0;
 for(let it=0;;it++){if(done>=need)return['ok',wmin,wmax];if(it>3e6)return['iter',done/need,wmax];
  get();const L=1.2*pb;let up=L,dn=L;const f=h=>{if(h<up)up=h;if(T-h<dn)dn=T-h};
  hits(WB[0],WA[1],C,f);hits(WA[0],WB[1],C,h=>f(md(-h)));
  const w=up+dn;if(w<wmin)wmin=w;if(w>wmax)wmax=w;
  if(w>=pb)return['dis',done/need,wmax];if(w*t.Rb<1e-4)return['jam',done/need,wmax];
  be+=up-(t.delta?Math.min(t.delta/t.Rb,w/2):.5*w);get();
  let m=.25*pa;const g=h=>{if(h<m)m=h};hits(WA[0],WB[1],0,g);hits(WB[0],WA[1],0,h=>g(md(-h)));
  al+=.9*m;done+=.9*m;
  stall=m*t.Ra<1e-9?stall+1:0;if(stall>200)return['stall',done/need,wmax]}}
const out=[];for(const l of require('fs').readFileSync(0,'utf8').trim().split('\n'))out.push(run(JSON.parse(l)));console.log(JSON.stringify(out));
