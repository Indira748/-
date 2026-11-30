# Generates a soft ambient pad + sparse bell notes (original, royalty-free)
import numpy as np, wave, sys
SR=44100; D=float(sys.argv[2]); out=sys.argv[1]
n=int(SR*D); t=np.arange(n)/SR
def hz(m): return 440*2**((m-69)/12)
chords=[[48,55,64,71],[45,52,60,67,71],[41,48,57,64],[43,50,59,62,69]]
CL=8.0; L=np.zeros(n); R=np.zeros(n)
rng=np.random.default_rng(7)
for k in range(int(D/CL)+2):
    c=chords[k%4]; s0=k*CL-1.5; s1=s0+CL+3
    i0=max(0,int(s0*SR)); i1=min(n,int(s1*SR))
    if i1<=i0: continue
    tt=t[i0:i1]-s0; dur=s1-s0
    env=np.sin(np.pi*np.clip(tt/dur,0,1))**1.5
    for m in c:
        for det,pan in ((-0.07,0.3),(0.07,0.7)):
            f=hz(m+det); ph=rng.random()*6.28
            v=(np.sin(2*np.pi*f*tt+ph)+0.25*np.sin(4*np.pi*f*tt+ph)+0.08*np.sin(6*np.pi*f*tt))*env*0.05
            L[i0:i1]+=v*(1-pan); R[i0:i1]+=v*pan
# bells
mel=[76,79,83,84,79,76,74,72]
for k in range(int(D/2.0)):
    if rng.random()<0.45: continue
    st=k*2.0+rng.random()*0.3; m=mel[rng.integers(len(mel))]
    i0=int(st*SR); i1=min(n,i0+int(4*SR)); tt=t[i0:i1]-st
    v=(np.sin(2*np.pi*hz(m)*tt)+0.3*np.sin(2*np.pi*hz(m)*2.01*tt))*np.exp(-tt*1.6)*np.minimum(tt/0.01,1)*0.035
    p=rng.random(); L[i0:i1]+=v*(1-p); R[i0:i1]+=v*p
# simple echo/reverb
for d,g in ((0.37,0.35),(0.61,0.25),(0.89,0.15)):
    s=int(d*SR); L[s:]+=g*R[:-s]; R[s:]+=g*L[:-s]
fade=np.minimum(1,np.minimum(t/3,(D-t)/4)); L*=fade; R*=fade
mx=max(abs(L).max(),abs(R).max()); a=np.stack([L,R],1)/mx*0.8
w=wave.open(out,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a*32767).astype(np.int16).tobytes()); w.close()
