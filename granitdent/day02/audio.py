"""Дауыс (Piper kk_KZ issai, CC-BY-4.0), музыка, SFX -> out/voice.wav, out/novoice.wav, timeline.json"""
import json, warnings, numpy as np
warnings.filterwarnings('ignore')
from piper import PiperVoice
from piper.config import SynthesisConfig
import wave
SR=44100
LINES=["Тісіңіз жоқ, бірақ бес жыл бойы, кейін салдырам, деп жүрсіз.",
"Бір тістің орны бос тұрса, көрші тістер сол жаққа қарай ығысады,",
"сүйек біртіндеп жұқарады.",
"Уақыт өткен сайын емі қиындап, қымбаттай береді.",
"Сондықтан кейінге қалдырмаңыз.",
"Консультация — тегін.",
"Келіп, тексеріп кетіңіз."]
v=PiperVoice.load('model/k.onnx'); clips=[]
for t in LINES:
    a=np.concatenate([c.audio_float_array for c in v.synthesize(t,SynthesisConfig(speaker_id=1,length_scale=.9))])
    i=np.where(abs(a)>.015)[0]; a=a[max(0,i[0]-600):i[-1]+1500]
    n=int(len(a)*SR/22050); clips.append(np.interp(np.arange(n)*22050/SR,np.arange(len(a)),a))
D=[len(c)/SR for c in clips]
st=[.25]; s2=max(5.4,st[0]+D[0]+1.6); s3=s2+3.2; s4=s3+3.4
t=s4+.45
for i,g in zip(range(1,7),[.18,.3,.3,.45,.25,0]):
    if i==5: s5=t-.1
    st.append(t); t+=D[i]+g
end=round(st[6]+D[6]+2.6,2)
T=dict(s2=s2,s3=s3,s4=s4,s5=s5,end=end,v=[[a,a+d] for a,d in zip(st,D)])
json.dump(T,open('timeline.json','w'),indent=1); print(T)
N=int(end*SR); rng=np.random.default_rng(1)
def put(b,x,at,g=1):
    i=int(at*SR); x=x[:max(0,N-i)]; b[i:i+len(x)]+=x*g
def tone(f,d,dec): q=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*f*q)*np.exp(-q*dec)*np.minimum(1,q*300)
def lp(x,k): return np.convolve(x,np.ones(k)/k,'same')
# музыка: жұмсақ аккордтар + бас + жеңіл перкуссия, 92 BPM
mus=np.zeros(N); beat=60/92
CH=[[220,261.6,329.6,392],[174.6,220,261.6,329.6],[261.6,329.6,392,493.9],[196,246.9,293.7,392]]
b=0
while b*beat<end:
    c=CH[(b//4)%4]
    if b%4==0:
        for j,f in enumerate(c): put(mus,tone(f,3,1.3)+.3*tone(2*f,3,2.5),b*beat+j*.03,.09)
        put(mus,tone(c[0]/2,2,1.5),b*beat,.2)
    put(mus,tone(c[(b*2+1)%4]*2,.8,6),(b+.5)*beat,.05)
    if b%2==0: put(mus,tone(58,.3,16),b*beat,.25)
    h=rng.normal(size=int(.06*SR)); put(mus,(h-lp(h,8))*np.exp(-np.arange(len(h))/500),(b+.5)*beat,.03); b+=1
mus*=np.minimum(1,(end-np.arange(N)/SR)/1.2)
sfx=np.zeros(N)
def pop(at,f=520,g=.28):
    q=np.arange(int(.12*SR))/SR; put(sfx,np.sin(2*np.pi*(f*q+f*3*q*q))*np.exp(-q*35),at,g)
def whoosh(at):
    n=int(.4*SR); put(sfx,lp(rng.normal(size=n),14)*np.hanning(n),at-.2,.55)
def shutter(at):
    for o in(0,.09):
        n=int(.035*SR); put(sfx,rng.normal(size=n)*np.exp(-np.arange(n)/350),at+o,.3)
for x in(s2,s3,s4,s5): whoosh(x)
pop(st[0]+D[0]+.25); pop(s2+.45); pop(s3+.45)
shutter(s2+1.7)
for k in range(6):
    n=int(.06*SR); put(sfx,lp(rng.normal(size=n),5)*np.exp(-np.arange(n)/600),s3+.45+k*.48,.3)
for k in range(3): pop(st[3]+.2+k*.65,500+130*k)
put(sfx,tone(150,.4,12),st[4]+.6,.5)
for k in range(4): pop(s5+.15+k*.35,600+60*k,.2)
vo=np.zeros(N)
for c,a in zip(clips,st): put(vo,c/abs(c).max(),a,.75)
env=np.convolve((abs(vo)>.02).astype(float)[::441],np.hanning(41)/np.hanning(41).sum(),'same')
duck=1-.6*np.clip(np.interp(np.arange(N),np.arange(len(env))*441,env)*1.5,0,1)
def save(p,x):
    x=np.tanh(x*.95)
    with wave.open(p,'wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32000).astype('<i2').tobytes())
save('out/voice.wav',vo+mus*duck+sfx*.8); save('out/novoice.wav',mus+sfx); save('out/vo_only.wav',vo)
