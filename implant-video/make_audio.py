import json, wave, subprocess, sys, os, numpy as np
V=sys.argv[1]; out=sys.argv[2]; SPK=sys.argv[3] if len(sys.argv)>3 else '3'; LS=sys.argv[4] if len(sys.argv)>4 else '1.07'; os.makedirs(out,exist_ok=True)
sc=json.load(open('script.json'))
SR=22050; LEAD=0.5; GAP=0.3; TAIL=0.8
chunks=[]; t=0.0; timeline=[]
def sil(s): return np.zeros(int(s*SR),dtype=np.int16)
for i,s in enumerate(sc):
    start=t; chunks.append(sil(LEAD)); t+=LEAD; subs=[]
    for j,txt in enumerate(s['s']):
        f=f"{out}/{i:02d}_{j}.wav"
        subprocess.run([sys.executable,'-m','piper','-m',V,'-s',SPK,'--length-scale',LS,'-f',f],input=txt.encode(),check=True,capture_output=True)
        w=wave.open(f); a=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16); assert w.getframerate()==SR
        subs.append({"t0":round(t,3),"t1":round(t+len(a)/SR,3),"text":txt})
        chunks.append(a); t+=len(a)/SR; chunks.append(sil(GAP)); t+=GAP
    chunks.append(sil(TAIL)); t+=TAIL
    timeline.append({"id":s['id'],"start":round(start,3),"end":round(t,3),"subs":subs})
a=np.concatenate(chunks)
w=wave.open(f"{out}/voice.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(a.tobytes()); w.close()
json.dump(timeline,open('timeline.json','w'),ensure_ascii=False,indent=1)
print("total",t)
