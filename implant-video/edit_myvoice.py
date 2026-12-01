# Cuts the user's recording: false start, repeated "қызмет", and 3 sentences removed to shorten.
import subprocess,sys,json
SRC=sys.argv[1]; OUT=sys.argv[2]
KEEP=[(0.45,17.05,.2),(21.30,44.62,0),(52.52,79.45,.2),(84.45,90.2,.2),(93.5,128.23,0),(128.92,138.0,0)]  # (start,end,silence after)
fc=[];lab=[];n=0
for i,(a,b,g) in enumerate(KEEP):
    fc.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={b-a-0.03:.3f}:d=0.03[k{i}]");lab.append(f"[k{i}]")
    if g: fc.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{g}[s{i}]");lab.append(f"[s{i}]")
fc.append("".join(lab)+f"concat=n={len(lab)}:v=0:a=1[o]")
subprocess.run(["ffmpeg","-y","-loglevel","error","-i",SRC,"-filter_complex",";".join(fc),"-map","[o]","-c:a","aac","-b:a","192k",OUT],check=True)
json.dump(KEEP,open("keep.json","w"))
