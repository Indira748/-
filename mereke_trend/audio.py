"""Өзіміз синтездеген фон музыка мен эффектілер -> a.wav"""
import numpy as np,wave
SR=44100;TOT=15.1;N=int(TOT*SR);rng=np.random.default_rng(1);b=np.zeros(N+SR*4)
C=[0,4.4667,5.4667,6.4,7.4333,8.6,9.8667,11.1]
def put(x,at,g=1): i=max(0,int(at*SR));x=x[:len(b)-i];b[i:i+len(x)]+=x*g
def q(d): return np.arange(int(d*SR))/SR
def lp(x,k): return np.convolve(x,np.ones(k)/k,'same')
def m(n): return 440*2**((n-69)/12)
def env(d,a=.12): t=q(d);return np.clip(t/a,0,1)*np.clip((d-t)/a,0,1)
def nz(d,k): return lp(rng.normal(size=len(q(d))),k)*k**.5
def pno(n,d=3): t=q(d);f=m(n);return sum(a*np.sin(2*np.pi*f*h*(1+.0004*h*h)*t)*np.exp(-t*(1.1+.7*h)) for h,a in((1,1),(2,.45),(3,.22),(4,.1)))*np.minimum(1,t*250)
def boom(at,g=.7): t=q(1.1);put(np.sin(2*np.pi*(38*t+18*(1-np.exp(-t*9))))*np.exp(-4*t),at,g);put(nz(.12,6)*np.exp(-q(.12)*40),at,.12)
ch=[(45,57,60,64),(41,53,57,60),(36,55,60,64),(43,55,59,62)]
for i in range(8):
    at=i*2.2333/1.0
    if at>TOT-1:break
    c=ch[i%4];put(pno(c[0],4),at,.20)
    for j,k in enumerate((1,2,3,2,1,2,3,2)): put(pno(c[k]+12,2),at+j*2.2333/8,.085)
for x in C[1:]: boom(x);put(nz(.3,8)*np.linspace(0,1,len(q(.3)))**3,x-.3,.12)
t=q(1.0);put(nz(1.0,40)*env(1.0)*(.6+.4*np.sin(2*np.pi*1.7*t)),C[1],.22)
for _ in range(14): f=rng.uniform(300,800);u=q(.09);put(np.sin(2*np.pi*(f*u+f*4*u*u))*np.exp(-28*u),C[1]+rng.uniform(0,.85),.09)
t=q(.7);put(np.sin(2*np.pi*(160*t-95*t*t))*np.exp(-3*t),C[2],.2);put(np.sign(np.sin(2*np.pi*50*q(.12)))*env(.12,.01),C[2],.1)
t=q(1.03);put(nz(1.03,14)*env(1.03)*(.7+.3*np.sin(2*np.pi*1.3*t)),C[3],.3)
t=q(1.16);w=nz(1.16,20);put(w*env(1.16)*(.6+.4*np.sin(2*np.pi*.9*t)),C[4],.2)
for _ in range(12): f=rng.uniform(2500,5200);u=q(.18);put(np.sin(2*np.pi*f*u)*np.exp(-26*u),C[4]+rng.uniform(0,1),.035)
def growl(at,d,f0,g):
    t=q(d);f=f0*(1+.3*np.sin(np.pi*t/d)+.03*np.sin(2*np.pi*23*t));p=np.cumsum(f)/SR
    put(lp(2*(p%1)-1,14)*(1+.5*np.sin(2*np.pi*27*t))*env(d,.15),at,g)
growl(C[5]+.03,1.1,82,.32);growl(C[5]+.4,.85,60,.3)
for k in(.25,.42,.8,.95): put(nz(.15,30)*np.exp(-q(.15)*28),C[5]+k,.4)
put(nz(1.25,90)*env(1.25),C[6],.45)
for _ in range(16): put(nz(.03,3)*np.exp(-q(.03)*150),C[6]+rng.uniform(0,1.2),.22)
b=b[:N]*np.minimum(1,(TOT-np.arange(N)/SR)/1.0);b=np.tanh(b*1.2)
w=wave.open('a.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((b/abs(b).max()*30000).astype('<i2').tobytes())
