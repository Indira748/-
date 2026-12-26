"""Тренд v3: тірі видеоның (60 к/с, баяу) үстіне нағыз түсірілген су/аспан/от. render.py <0..3> | still t..."""
import sys,cv2,numpy as np,subprocess,math,os
cv2.setNumThreads(1)
W,H,FPS=1080,1920,30
CUT=[0,4.4667,5.4667,6.4,7.4333,8.6,9.8667,11.1];TOT=15.1;N0=134
F32=np.float32;Y,X=np.mgrid[0:H,0:W].astype(F32)
def png(n): im=cv2.imread(f's/{n}.png',-1).astype(F32);return im[...,:3],im[...,3:]/255
def rd(p,g=1): return cv2.imread(p,g).astype(F32)/255
def blur(a,s): # үлкен blur кішірейтіп есептеледі
    if s<6: return cv2.GaussianBlur(a,(0,0),s)
    k=max(2,int(s/3));h,w=a.shape[:2];z=cv2.resize(a,(w//k,h//k),interpolation=cv2.INTER_AREA);return cv2.resize(cv2.GaussianBlur(z,(0,0),s/k),(w,h))
def N(a): return a[...,None]
def c(*v): return F32(v)
def ss(a,lo,hi): t=np.clip((a-lo)/(hi-lo),0,1);return t*t*(3-2*t)
def g(cx,cy,sx,sy): return np.exp(-((X-cx)/sx)**2-((Y-cy)/sy)**2)
def fbm(seed,sx,sy,o=5,w=W,h=H):
    r=np.random.default_rng(seed);z=np.zeros((h,w),F32);a=1;t=0
    for _ in range(o):
        n=r.random((max(2,int(h/sy)+3),max(2,int(w/sx)+3))).astype(F32);z+=a*cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC);t+=a;a*=.5;sx=max(1,sx/2);sy=max(1,sy/2)
    return z/t
def poly(ps,s=1.5):
    m=np.zeros((H,W),np.uint8)
    for p in ps: cv2.fillPoly(m,[np.int32(p)],255,cv2.LINE_AA)
    return blur(m.astype(F32)/255,s) if s else m
TW=np.load('T_W.npy')
def warp(a,M,b=cv2.BORDER_CONSTANT): return cv2.warpAffine(a,F32(M[:2]),(W,H),flags=cv2.INTER_LINEAR,borderMode=b)
# ---- маскалар
PANE=poly([[(312,232),(785,205),(822,960),(412,1000),(330,700)],[(845,225),(1055,215),(1075,905),(890,935),(870,600)]])
off=lambda ps:[[(x+230 if x<850 else 1090,y) for x,y in p] for p in ps]
K={124:off([[(95,580),(80,370),(85,315),(105,275),(150,250),(370,250),(640,275),(690,270),(690,170),(715,165),(720,200),(770,155),(850,128),(850,440),(740,405),(690,385),(655,355),(660,340),(610,345),(590,400),(560,495),(545,495),(550,430),(575,350),(600,310),(370,295),(165,288),(135,305),(128,350),(142,580)],[(682,170),(800,0),(850,0),(850,30),(720,165)],[(545,828),(850,770),(850,828),(625,862),(627,915),(610,980),(570,1020),(210,1112),(210,1075),(520,995),(560,965),(580,890),(555,885)]]),
162:off([[(80,552),(65,345),(70,285),(95,240),(140,218),(370,225),(600,268),(675,260),(675,178),(712,175),(715,200),(760,145),(850,110),(850,423),(740,390),(690,368),(668,345),(668,328),(620,320),(595,345),(575,400),(563,478),(547,478),(550,410),(575,320),(600,293),(370,275),(160,262),(125,275),(115,310),(122,345),(130,552)],[(672,162),(775,0),(850,0),(850,10),(715,158)],[(530,815),(850,742),(850,808),(610,858),(612,900),(600,965),(560,1008),(225,1100),(225,1060),(510,985),(545,950),(560,880),(540,872)]]),
199:off([[(52,522),(38,305),(45,240),(70,195),(125,172),(250,180),(470,202),(600,237),(668,232),(668,145),(712,140),(712,180),(770,110),(850,72),(850,385),(740,350),(690,335),(675,300),(680,290),(630,285),(605,300),(585,350),(563,448),(545,448),(548,390),(572,310),(600,262),(440,245),(250,228),(130,222),(95,240),(90,262),(95,310),(105,522)],[(662,120),(770,0),(820,0),(712,115)],[(516,812),(850,728),(850,798),(590,852),(596,880),(590,930),(555,985),(520,1010),(200,1100),(200,1042),(490,970),(530,930),(540,868),(525,860)]])}
SD={}
def sdf(k):
    if k not in SD:
        m=poly(K[k],0);m=(m>127).astype(np.uint8);SD[k]=cv2.distanceTransform(m,2,5)-cv2.distanceTransform(1-m,2,5)
    return SD[k]
def armmask(i):
    if i<=162:a,b=124,162
    else:a,b=162,199
    j=min(max(i,124),199);u=(j-a)/(b-a);m=ss(sdf(a)*(1-u)+sdf(b)*u,-1.5,2)
    if i>199: m=warp(m,TW[i]@np.linalg.inv(TW[199]))
    return m
PAT=[(-90,1720),(110,1690),(200,1695),(230,1500),(640,1500),(650,1378),(700,1328),(790,1292),(842,1282),(835,1228),(858,1212),(878,1140),(930,1100),(962,1112),(985,1115),(1028,1175),(1036,1215),(1062,1250),(1082,1300),(1190,1300),(1190,1990),(-90,1990)]
MSK=F32([[365,752],(325,830),(325,870),(370,905),(425,930),(531,880),(478,748)])
TD=np.load('T_D.npy') if os.path.exists('T_D.npy') else None
def alpha(i):
    a=cv2.resize(cv2.imread(f'a6/{i+1:04d}.png',0),(W,H)).astype(F32)/255
    return np.maximum(a,poly([cv2.transform(MSK[None],F32(TD[i][:2]))[0]],2))
def hand(i): p=TD[i]@[430,1285,1];return p[0],p[1]
def winmask(i,al): return warp(PANE,TW[i])*(1-armmask(i))*(1-al)
def blinds(L): return np.clip(L/np.maximum(blur(L,36),.05),0,1.3)
# ---- көріністер: (F түсі, L жарықтық, i кадр, t сек)
def flood(F,L,i,t):
    al=alpha(i);sh=(-.22*i,-.18*i);pt=poly([[(x+sh[0],y+sh[1]) for x,y in PAT]],2);A=np.maximum(al,pt)
    y0=float(1040+3*math.sin(t*5)+TW[i][1,2]*.5)
    sea=rd(f'sf/sea{int(t*30)+1:03d}.jpg',0);sea=sea/np.maximum(blur(sea,30),.02)-1
    dd=np.maximum(Y-y0,0);z=1.9+dd/150.                    # перспектива: жақын толқын ірі
    sx=((X-540)/z+430+t*14)%880;sy=8+273*np.log1p(dd/285.)
    sea=blur(sea,.8);d=cv2.remap(sea,sx.astype(F32),sy.astype(F32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    d=(np.clip(d*1.25,-.9,1.2)*(.55+.45*ss(dd,0,160))).astype(F32)
    # бөлменің судағы шағылысы
    w=N(np.clip(1-al,0,1)**2+1e-3);clean=blur(F*w,34)/blur(w[...,0],34)[...,None]
    my=np.clip(2*y0-Y*.92-60+d*190*ss(Y,y0,y0+200),0,y0-8).astype(F32);r=cv2.remap(clean,np.clip(X+d*60,0,W-1).astype(F32),my,cv2.INTER_LINEAR)
    fres=1-.45*ss(Y,y0,1500)
    wat=c(.115,.125,.115)+r*c(.66,.67,.62)*N((.72+.28*fres)*np.clip(.66+1.5*d,.05,1.6));wat=wat+N(ss(d,.22,.75)*.30)*c(1,.98,.94)
    fl=1706+7*np.sin(X/88+t*3)+5*np.sin(X/37-t*4)+4*d*4
    e=np.maximum(ss(Y,y0-1.5,y0+2)*(1-A),ss(Y-fl,-3,6));e=np.maximum(e,ss(Y,1630,1650)*ss(-X,-262,-225)*(1-al))
    foam=np.exp(-((Y-fl)/5)**2)*.18+np.exp(-((Y-y0-3)/3.)**2)*.10*(1-A)
    base=F*c(.86,.92,.92);ct=blur(e,10)*(1-e);base=base*N(1-.45*ct)
    ca=blur(ss(d,.15,.8)*e,16)*(1-e)*.10   # судан қабырғаға түскен жарқыл
    return base*N(1+ca)*N(1-e)+wat*N(e)+N(foam*e)
def dark(F,L,i,t):
    hx,hy=hand(i);amb=N(L**1.15)*c(.150,.105,.080)
    k=1+.04*math.sin(t*23)*math.sin(t*9)
    lamp=np.clip(1.1*g(hx,hy,175,130)+.20*g(hx+70,hy-430,200,240)+.10*g(hx+100,hy+150,430,280),0,1)
    led=ss(L,.93,1)*ss(X,840,870)*ss(-Y,-480,-440);amb=amb*N(1-.85*blur(led,2))
    return amb+np.minimum(F,1)*c(1,.97,.92)*N(lamp*k)
HZ={}
def haze(s,*a):
    if s not in HZ:HZ[s]=fbm(s,*a)
    return HZ[s]
def dust(im,t,n,vx,vy,rad,col,op,b):
    r=np.random.default_rng(5).random((n,5));m=np.zeros((H//2,W//2),np.uint8)
    for p in r:
        x=(p[0]*W+(vx*(.5+p[2])+50*math.sin(p[3]*9+t*2.2))*t)%(W+60)-30;y=(p[1]*H+(vy*(.5+p[2])+30*math.sin(p[4]*9+t*3))*t)%(H+60)-30
        q=rad*(.3+p[4]**3*1.8);v=(vx*(.5+p[2])/110,vy*(.5+p[2])/110)
        cv2.line(m,(int(x*4),int(y*4)),(int((x+v[0])*4),int((y+v[1])*4)),int(90+165*p[3]),max(1,int(q)),cv2.LINE_AA,3)
    m=cv2.resize(blur(m.astype(F32)/255,b),(W,H))*op;return im*(1-N(m))+col*N(m)
def sand(F,L,i,t):
    al=alpha(i);n=haze(11,620,260,4,2400,H);o=int(t*430);h=n[:,o:o+W]
    G=N(L)*c(.36,.62,.88)*.45+F*c(.40,.64,.86)*.50
    win=warp(PANE,TW[i])*(1-al);G=G+N(blur(win,45)*.20)*c(.30,.62,1.0)+N(win*.16)*c(.25,.6,1.0)
    k=np.clip((.30+.75*ss(h,.35,.70))*(1-.66*blur(al,3)),0,.8)*(.72+.28*ss(-Y,-1500,-500))
    im=G*N(1-k)+c(.31,.55,.80)*N(k)
    im=dust(im,t+1,240,620,120,2.0,c(.55,.78,.95),.40,.8);return dust(im,t+2,16,900,140,9,c(.40,.64,.86),.20,4)
SNOW=None;ICE=None
def ice_layer():
    r=np.random.default_rng(8);m=np.zeros((H,W),F32);hi=m.copy()
    def one(x,y,Ln,w):
        ys=np.linspace(0,Ln,16);wb=w*(1-ys/Ln)**.7*(1+.10*np.sin(ys/7+x));bend=2*np.sin(ys/40+x)
        q=np.zeros((H,W),np.uint8);cv2.fillPoly(q,[np.int32(np.array([(x-a+b,y+s) for a,b,s in zip(wb,bend,ys)]+[(x+a+b,y+s) for a,b,s in zip(wb[::-1],bend[::-1],ys[::-1])])*8)],255,cv2.LINE_AA,3)
        np.maximum(m,q/255.*(.55+.45*r.random()),out=m);cv2.line(hi,(int(x-w*.35),int(y+3)),(int(x-w*.1),int(y+Ln*.75)),.9,max(1,int(w*.25)),cv2.LINE_AA)
    x=300
    while x<1090:
        y=190-(x-300)*.035;one(x,y,16+r.random()**3*120,3+r.random()*4.5);x+=int(r.integers(7,34))
    x=395
    while x<1090:
        y=1012-(x-425)*.075;one(x,y,12+r.random()**3*95,2.5+r.random()*4);x+=int(r.integers(7,30))
    return blur(m,.9),blur(hi,1.0)
def cold(F,L,i,t):
    global SNOW,ICE
    if SNOW is None:
        s=rd('st/snow_02.jpg');s=cv2.resize(s,(1500,1500))[:, :W+0];s=np.vstack([s,s[::-1]])[:H];gr=blur(fbm(21,46,46,6),.8);big=fbm(22,300,300,4)
        ICE=ice_layer()
        edge=1-np.clip(cv2.distanceTransform((PANE>.5).astype(np.uint8),2,5)/125,0,1)
        fw=PANE*np.clip(.30+edge**1.3*.75+(gr-.5)*1.7,0,1)              # терезе қырауы
        ledge=np.exp(-((Y-(1000-(X-425)*.075))/11)**2)*ss(X,300,330)+np.exp(-((Y-(180-(X-300)*.035))/9)**2)*ss(X,285,300)+.0
        led=ss(ledge+(gr-.5)*1.2,.30,.62)
        rad=ss(np.exp(-((Y-(1128-(X-610)*.12))/22)**2)*ss(X,600,620)*ss(-X,-1050,-1035)+(gr-.5)*1.0,.35,.6)
        wall=(1-PANE)*ss(gr*.6+big*.4+.16*ss(np.hypot((X-540)/540,(Y-900)/900),.6,1.3),.52,.80)*.42
        SNOW=[s,np.clip(np.maximum(fw*.88,np.maximum(wall,np.maximum(led,rad)*.95)),0,1)]
    al=alpha(i);T=TW[i];b=(1-al)*(1-ss(Y,1150,1240)*.8)
    arm=ss(L,.74,.9)*0
    im=(N(L)*c(.92,.72,.53)*.62+F*c(.80,.66,.54)*.38)*.80
    # пациент киімі қырауланбайды: қара пиксельдер шеттетіледі
    dk=ss(blur(L,2),.16,.36);m=warp(SNOW[1],T,cv2.BORDER_REPLICATE)*b*dk;sn=warp(SNOW[0],T,cv2.BORDER_REFLECT)
    im=im*N(1-m)+(np.clip(sn*1.18,0,1)*c(1.0,.93,.86)*N(.62+.38*L))*N(m)
    ic,hi=[warp(z,T)*(1-al)*dk for z in ICE];ref=np.roll(blur(im,2),(14,5),(0,1))
    im=im*N(1-.72*ic)+(ref*.72+c(.26,.23,.20))*N(.72*ic)+N(hi*.30)
    n=haze(24,560,300,4,1700,H);o=int(40+t*60);k=ss(n[:,o:o+W],.38,.8)*(.30*(1-al)+.07);im=im*N(1-k)+c(.86,.76,.66)*N(k)
    p=TD[i]@[455,900,1];u=(t%1.1)/1.1;q=fbm(33,120,90,4) if 'q' not in HZ else HZ['q'];HZ['q']=q   # дем буы
    br=ss(q*g(p[0]+30+90*u,p[1]+30-70*u,60+110*u,45+80*u),.10,.62)*.62*math.sin(math.pi*u)**.7;im=im*N(1-br)+c(.97,.93,.89)*N(br)
    im=dust(im,t+2,150,-70,170,2.6,c(1,.98,.96),.62,.9);return dust(im,t+5,16,-120,260,11,c(1,.97,.94),.30,5)
def zombie(F,L,i,t):
    """Терезе сыртында - Night of the Living Dead (1968, қоғамдық игілік) кадрлары"""
    al=alpha(i);T=TW[i];wm=winmask(i,al);hx,hy=hand(i);j=int(t*30)+1
    def clip(n,m,s,x,y,x0,x1):
        z=rd(f'sf/{n}{min(j,m):03d}.jpg',0);h,w=z.shape
        u=np.arange(w,dtype=F32)/w;e=ss(u,0,.03)*ss(-u,-1,-.97)*(ss(u,.575,.61) if n=='zb' else 1);z=np.clip((z-.045)/.80,0,1)**.80*e
        z=cv2.warpAffine(z,F32([[s,0,x],[0,s,y]]),(W,H),flags=cv2.INTER_CUBIC);return np.clip(z,0,1)*(X>x0)*(X<x1)
    sl=max(0,math.sin(t*9))**6
    z=clip('za',NA,.86,-30-6*sl,190+4*sl,0,832)+clip('zb',NB,.95,296,318,832,W)
    z=warp(blur(z,1.3),T)
    n=haze(33,330,260,4,1500,H);o=int(t*70);m=n[:,o:o+W]
    out=c(.075,.072,.055)*N(.4+1.1*m)*N(1-.6*z)+N(z)*c(.62,.74,.66)*.88
    bl=blinds(L);win=out*N(.34+.70*bl)+c(.020,.019,.015)*N(bl)
    fl=1-.6*(math.sin(t*37)>.80)*(t<.5)
    im=(N(L)*c(.88,.84,.66)*.55+F*.45)*c(.150,.145,.120)
    lamp=np.clip(1.0*g(hx,hy,215,160)+.26*g(hx+70,hy-430,230,250)+.07*g(hx+100,hy+100,520,420),0,1)
    led=blur(ss(L,.93,1)*ss(X,840,870)*ss(-Y,-480,-440),1.5)
    return im*N(1-wm)+win*N(wm)+F*c(.80,.94,1.0)*N(lamp*fl)*N(1-wm)+N(led*fl*(1-wm))*c(.7,.85,.9)
import glob;NA=len(glob.glob('sf/za*'));NB=len(glob.glob('sf/zb*'))
RU=None
def apoc(F,L,i,t):
    global RU
    if RU is None:
        h=cv2.imread('st/h_roofless_ruins.jpg');q=h[819:2540,2300:7000];q=cv2.resize(q,None,fx=.40,fy=.40,interpolation=cv2.INTER_AREA).astype(F32)/255
        sky=ss(q[...,0]-q[...,2],.02,.12)*ss(q.mean(2),.45,.62);sky=blur(cv2.morphologyEx(sky,cv2.MORPH_CLOSE,np.ones((5,5))),1)
        RU=[cv2.warpAffine(z,F32([[1,0,60],[0,1,285]]),(W,H),borderMode=cv2.BORDER_REPLICATE,borderValue=0) for z in (q,1-sky)];RU[1]=RU[1]*ss(Y,290,300)
    j=int(t*30)+1;al=alpha(i);T=TW[i];wm=winmask(i,al);hx,hy=hand(i)
    sk=rd(f'sf/sky{min(j,160):03d}.jpg');s2=cv2.warpAffine(sk,F32([[1.72,0,-560],[0,1.72,75]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
    s2=np.clip(s2*c(.55,.75,1.15),0,1.3)
    fr=rd(f'sf/fire{min(j,160):03d}.jpg');fr2=rd(f'sf/fire{min(j+40,164) if j+40<=164 else j-60:03d}.jpg')
    P=lambda im,s,x,y,f=1:cv2.warpAffine(im[:,::f],F32([[s,0,x],[0,s,y]]),(W,H))
    lum=fr.mean();fl=.85+1.6*lum
    out=s2; ru=RU[0]*c(.20,.26,.36)*N(.55+.45*ss(Y,1000,500))
    n=haze(41,360,300,5,1500,H);o=int(t*55);sm=ss(n[:,o:o+W],.42,.72)
    out=out+P(fr,.75,560,480)*.9
    out=out*N(1-RU[1])+(ru*(1+N(g(860,760,260,200)+g(470,640,260,220))*c(.1,.9,2.0)*fl))*N(RU[1])
    out=out+P(fr2,.62,470,520,-1)*1.0+P(fr,.42,150,610)*.9
    out=out*N(1-.62*sm)+c(.045,.055,.075)*N(.62*sm)
    out=warp(blur(out,1.6),T,cv2.BORDER_REPLICATE)*N(.42+.58*blinds(L))
    im=(N(L)*c(.62,.74,.95)*.5+F*.5)*c(.17,.18,.225)
    gl=blur(wm,75)*(1-wm);rim=blur(wm,22)*al;im=im+F*N((gl*.42+rim*.40)*fl)*c(.10,.36,.85)
    lamp=np.clip(.9*g(hx,hy,215,160)+.20*g(hx+70,hy-430,230,250)+.06*g(hx+100,hy+100,520,420),0,1)
    led=blur(ss(L,.93,1)*ss(X,840,870)*ss(-Y,-480,-440),1.5)
    z=im*N(1-wm)+out*N(wm)+F*c(.76,.91,1.0)*N(lamp)+N(led)*c(.6,.8,.9)
    k=ss(n[::-1,o:o+W],.45,.85)*.20*(1-.6*al);z=z*N(1-k)+c(.07,.10,.15)*N(k)
    return dust(z,t+3,26,-60,-170,3.0,c(.2,.6,1.0),.85,.9)
MK=[None,flood,dark,sand,cold,zombie,apoc];TX={}
def txt(im,n,op=1):
    if n not in TX:TX[n]=png(n)
    p,a=TX[n];return im*(1-a*op)+p/255*a*op
TOPG=N(1-.60*ss(-Y,-620,-60));GR=blur(np.random.default_rng(2).normal(0,1,(H+64,W+64)).astype(F32),.7)*.021
def frame(n):
    T=n/FPS;k=max(j for j,x in enumerate(CUT) if T>=x-.002)
    if k==0: im=rd(f'f/{n+1:04d}.jpg')*c(.94,.95,.95)
    else:
        i=min(n-N0,267);kk=min(k,6);t=T-CUT[kk];F=rd(f'f6/{i+1:04d}.jpg')
        im=np.clip(MK[kk](F,F.mean(2),i,max(0,t)),0,1)
        if kk in(5,6):   # соққы дірілі
            q=(7 if kk==6 else 4)*(math.exp(-2.2*t)+.15);im=cv2.warpAffine(im,F32([[1.012,0,-6+q*math.sin(t*47)],[0,1.012,-11+q*math.sin(t*39+1)]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    if k in(0,1,3,4): im=im*TOPG
    if k: r=np.random.default_rng(n).integers(0,64,2);im=im+N(GR[r[0]:r[0]+H,r[1]:r[1]+W])
    if k<7: im=txt(im,f't{k}')
    else:
        u=T-CUT[7];im=txt(im,'t6',max(0,1-u*4))*(1-.84*min(1,u/.35));im=txt(im,'end',min(1,max(0,(u-.25)/.35)))*min(1,(TOT-T)/.35)
    return (np.clip(im,0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='still': cv2.imwrite(f'st{sys.argv[2]}.jpg',np.hstack([cv2.resize(frame(int(float(t)*FPS)),(648,1152),interpolation=cv2.INTER_AREA) for t in sys.argv[2:]]))
    else:
        p=int(sys.argv[1]);q=[0,206,285,364,453]
        e=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -threads 1 -preset veryfast -crf 18 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 p{p}.mp4'.split(),stdin=subprocess.PIPE)
        for n in range(q[p],q[p+1]): e.stdin.write(frame(n).tobytes())
        e.stdin.close();assert e.wait()==0
