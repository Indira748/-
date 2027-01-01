# Original calm backing track, 16 s, 75 bpm
import numpy as np, wave, sys
R=44100;N=16*R;o=np.zeros(N+4*R);rng=np.random.default_rng(1)
f=lambda m:440*2**((m-69)/12)
def add(t,x,g): i=int(t*R);x=x[:len(o)-i];o[i:i+len(x)]+=g*x
for b,ch in enumerate([(53,60,64,69),(55,59,62,67),(52,59,62,67),(57,60,64,67),(53,60,64,69)]):
    t=np.arange(int(3.9*R))/R;env=np.minimum(1,t/.5)*np.minimum(1,(3.9-t)/.7)
    for m in ch: add(b*3.2,env*sum(np.sin(2*np.pi*f(m)*d*t) for d in(.998,1,1.002)),.022)
    t=np.arange(3*R)/R;add(b*3.2,np.sin(2*np.pi*f(ch[0]-12)*t)*np.exp(-t*1.1)*np.minimum(1,t/.01),.17)
    for i in range(8):
        m=ch[[1,2,3,2,1,3,2,3][i]]+12;t=np.arange(2*R)/R
        x=(np.sin(2*np.pi*f(m)*t)+.35*np.sin(4*np.pi*f(m)*t)*np.exp(-5*t))*np.exp(-3.2*t)*np.minimum(1,t/.004)
        for d in range(3): add(b*3.2+i*.4+d*.6,x,.085*.38**d)
    for i in range(1,8,2):
        t=np.arange(R//8)/R;add(b*3.2+i*.4,np.diff(rng.normal(size=len(t)+1))*np.exp(-t*60),.022)
o=o[:N];o[-int(1.0*R):]*=np.linspace(1,0,int(1.0*R));o*=.7/np.abs(o).max()
w=wave.open(sys.argv[1],'wb');w.setparams((1,2,R,0,'NONE',''));w.writeframes((o*32767).astype('<i2').tobytes())
