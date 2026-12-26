# 60 к/с эффект бөлігі: W-қабырға/терезе (гомография), L-шам, D-дәрігердің басы; тірек = f6 кадр 0 (=v2 FZ кадры)
import cv2,numpy as np
from concurrent.futures import ProcessPoolExecutor as E
N=268
def g(i): return cv2.resize(cv2.imread(f'f6/{i+1:04d}.jpg',0),(540,960),interpolation=cv2.INTER_AREA)
Bx={'D':[[(360,560),(640,530),(760,700),(700,860),(540,880),(330,900),(330,760)]],'L':[[(745,140),(1300,140),(1300,530),(745,530)]],'P':[[(150,1330),(660,1330),(1060,1500),(1060,1850),(150,1750)]],'A':[[(300,265),(860,265),(860,325),(380,325),(370,610),(300,610)]],'R':[[(806,790),(1200,760),(1200,910),(890,930),(870,1040),(450,1150),(410,1090),(780,1010)]]}
def run(k):
    T=[np.eye(3)];p=g(0)
    for i in range(1,N):
        c=g(i);m=np.zeros((960,540),np.uint8)
        if k=='W':
            m[:]=255;m[660:]=0
            a=cv2.dilate(cv2.resize(cv2.imread(f'a6/{i:04d}.png',0),(540,960)),np.ones((13,13)));m[a>20]=0
            for b in 'LAR':
                for q in Bx[b]: cv2.fillPoly(m,[np.int32(cv2.perspectiveTransform(np.float32([q])/2,T[-1])[0])],0)
        else:
            for q in Bx[k]: cv2.fillPoly(m,[np.int32(cv2.perspectiveTransform(np.float32([q])/2,T[-1])[0])],255)
            if k not in 'PD':
                a=cv2.dilate(cv2.resize(cv2.imread(f'a6/{i:04d}.png',0),(540,960)),np.ones((9,9)));m[a>20]=0
        pt=cv2.goodFeaturesToTrack(p,400,.004,5,mask=m)
        M=None
        if pt is not None and len(pt)>7:
            n,s,_=cv2.calcOpticalFlowPyrLK(p,c,pt,None,winSize=(21,21));b,s2,_=cv2.calcOpticalFlowPyrLK(c,p,n,None,winSize=(21,21))
            ok=(s[:,0]==1)&(np.abs(b-pt).max((1,2))<.5)
            if ok.sum()>5:M,_=cv2.estimateAffinePartial2D(pt[ok],n[ok],ransacReprojThreshold=.8)
        T.append((np.vstack([M,[0,0,1]]) if M is not None else np.eye(3))@T[-1]);p=c
    A=np.array(T);A[:,:2,2]*=2;np.save(f'T_{k}.npy',A);return k,A[-1][:2].round(2).tolist()
if __name__=='__main__':
    with E(4) as e:
        for r in e.map(run,'WD'):print(r)
