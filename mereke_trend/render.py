"""Тренд: дәрігер бәрібір жұмыс істейді. render.py <0..3> | render.py still t..."""
import sys,cv2,numpy as np,subprocess,math
cv2.setNumThreads(1)
W,H,FPS=1080,1920,30
CUT=[0,4.4667,5.4667,6.4,7.4333,8.6,9.8667,11.1];TOT=15.1;FZ=135
F32=np.float32
def png(n): 
    im=cv2.imread(f's/{n}.png',-1).astype(F32);return im[...,:3],im[...,3:]/255
F=cv2.imread(f'f/{FZ+1:04d}.jpg').astype(F32)/255
Y,X=np.mgrid[0:H,0:W].astype(F32)
def blur(a,s): return cv2.GaussianBlur(a,(0,0),s)
def poly(*ps,s=1.5):
    m=np.zeros((H,W),np.uint8)
    for p in ps: cv2.fillPoly(m,[np.int32(p)],255,cv2.LINE_AA)
    return blur(m.astype(F32)/255,s)
def fbm(seed,sx,sy,o=5,w=W,h=H):
    r=np.random.default_rng(seed);z=np.zeros((h,w),F32);a=1;t=0
    for _ in range(o):
        n=r.random((max(2,int(h/sy)+3),max(2,int(w/sx)+3))).astype(F32)
        z+=a*cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC);t+=a;a*=.5;sx=max(1,sx/2);sy=max(1,sy/2)
    return z/t
def g(cx,cy,sx,sy): return np.exp(-((X-cx)/sx)**2-((Y-cy)/sy)**2)
def ss(a,lo,hi): t=np.clip((a-lo)/(hi-lo),0,1);return t*t*(3-2*t)
def c(b,g_,r): return F32([b,g_,r])
al=cv2.resize(cv2.imread(f'a/{FZ+1:04d}.png',0),(W,H)).astype(F32)/255
PAT=poly([(650,1378),(700,1328),(790,1292),(842,1282),(835,1228),(858,1212),(878,1140),(930,1100),(962,1112),(985,1115),(1028,1175),(1036,1215),(1062,1250),(1082,1300),(1082,1925),(-2,1925),(-2,1720),(110,1690),(200,1695),(230,1500),(640,1500)])
A=np.clip(np.maximum(al,PAT),0,1)
LAMP=poly([(318,620),(310,370),(318,322),(345,292),(400,272),(860,285),(900,235),(960,175),(1040,148),(1082,142),(1082,472),(1000,462),(900,432),(850,397),(830,370),(797,387),(776,440),(766,522),(750,524),(748,480),(765,400),(785,347),(800,326),(400,314),(372,330),(358,370),(372,620)],[(945,188),(1035,-2),(1082,-2),(1082,110),(980,184)],[(806,850),(1082,795),(1082,866),(890,902),(888,960),(870,1010),(820,1046),(490,1116),(455,1142),(430,1195),(405,1195),(405,1170),(425,1110),(470,1088),(780,1025),(825,990),(840,915),(815,908)])
LAMP*=1-poly([(925,275),(965,225),(1045,205),(1082,205),(1082,238),(990,250)])
WIN=poly([(312,232),(785,205),(822,960),(412,1000),(330,700)],[(845,225),(1055,215),(1075,905),(890,935),(870,600)])*(1-LAMP)*(1-A)
LED=poly(*[[(cx+a*math.cos(t),cy+b*math.sin(t)) for t in np.linspace(0,6.28,24)] for cx,cy,a,b in((886,408,24,15),(946,388,28,21),(1045,404,30,21))],s=2)
BG=1-A
lum=F.mean(2)
def N(a): return a[...,None]
SPOT=g(420,1290,250,190)+.35*g(500,850,240,260)
rg=np.random.default_rng(5)
PT=rg.random((420,5))
def parts(im,t,n,vx,vy,rad,col,op,streak=0,b=0):
    m=np.zeros((H,W),np.uint8)
    for p in PT[:n]:
        x=(p[0]*W+(vx*(.6+p[2])+40*math.sin(p[3]*9+t*2))*t)%(W+80)-40;y=(p[1]*H+vy*(.5+p[2])*t)%(H+80)-40
        r=rad*(.35+p[4]**3*1.6)
        if streak: cv2.line(m,(int(x),int(y)),(int(x-vx*streak*(.6+p[2])),int(y-vy*streak)),255,max(1,int(r)),cv2.LINE_AA)
        else: cv2.circle(m,(int(x*8),int(y*8)),int(r*8),255,-1,cv2.LINE_AA,3)
    m=m.astype(F32)/255*op
    if b: m=blur(m,b)
    return im*(1-N(m))+col*N(m)
# ---------- көріністер: init бір рет, қайтаратын функция әр кадрға
def flood():
    y0=1022.; base=F*c(.80,.88,.88)
    refl=blur(F[::-1].copy(),1.2) # тік шағылысу
    n1=blur(fbm(1,130,30,3,2400,1400),2);n2=blur(fbm(2,60,15,3,2400,1400),1.5)
    d=np.maximum(Y-y0,0)+14; u=(X-540)/(d+60)*330+1200; v=330*np.log(d+60)-1380
    fr=1700+9*np.sin(X/75)+5*np.sin(X/31+1)
    edge=np.maximum(ss(Y,y0-2,y0+3)*BG,ss(Y-fr,-3,5))
    legs=ss(Y,1640,1660)*ss(-X,-190,-160); edge=np.maximum(edge,legs*(1-al*ss(X,150,170)))
    bw=N(np.clip(BG,0,1)**2+1e-3); far=blur(F*bw,60)/blur(bw[...,0],60)[...,None]; near=N(ss(BG,.9,1)); src=far*.65+.35*(F*near+far*(1-near))
    contact=blur(edge,9)*(1-edge)
    def f(t):
        q=lambda n,a,b:cv2.remap(n,(u+a*t)%2395,(v+b*t)%1395,cv2.INTER_LINEAR)
        w=q(n1,70,45)+.6*q(n2,-50,60)
        amp=np.clip(d/520,.05,.8); con=np.clip(.38+d/700,0,1)
        dx=cv2.Sobel(w,cv2.CV_32F,1,0,ksize=5)*30;dy=(w-.8)*330*amp
        r=cv2.remap(src,np.clip(X+dx*amp*5,0,W-1),np.clip(y0-30-(Y-y0)*.85+dy,0,y0-60),cv2.INTER_LINEAR)
        r=blur(r,2.2); s=ss(w,.90,1.15); dk=ss(w,.86,.50)
        wat=c(.15,.19,.18)+r*c(.44,.47,.42)
        wat=wat*(1-.60*N(dk*con))+N(s*.34*con)*c(.80,.88,.90)
        wat=wat*N(1-.28*ss(Y,1500,1920))
        im=base*N(1-.45*contact)
        return im*N(1-edge)+wat*N(edge)
    return f
def dark():
    gr=N(lum)*c(1.0,.72,.55)
    amb=gr*.13+N(WIN*lum)*c(.16,.10,.06)
    amb=amb*N(1-.8*LED)-N(LED*.02)
    tor=F*N(np.clip(1.15*g(430,1280,185,140)+.28*g(500,860,190,230)+.10*g(560,1450,420,260),0,1.1))*c(1.0,.98,.93)
    def f(t):
        k=1+.05*math.sin(t*23)*math.sin(t*9); return np.maximum(amb,0)+tor*k
    return f
def sand():
    n=fbm(11,520,130,6,2600,H);n2=fbm(12,240,60,5,2600,H)
    pile=ss(Y-(1262+34*np.sin(X/140+1)-60*ss(X,560,1080)+18*fbm(13,120,60)),0,8)*BG*ss(X,430,470)
    grain=fbm(14,3,3,2)
    lit=N(lum**1.15)*c(.42,.70,.98)*.55+F*c(.45,.72,.92)*.35
    pc=c(.28,.50,.72)*N(.62+.5*grain+.3*(fbm(15,200,26)-.5))
    im0=lit*N(1-pile)+pc*N(pile); im0=im0*N(1-WIN*.85)+c(.27,.55,.90)*N(WIN*.85*(.55+.55*lum))
    def f(t):
        o=int(t*620);o2=int(t*1100)
        h=n[:,o:o+W];h2=n2[:,o2:o2+W] if o2+W<=2600 else n2[:,-W:]
        k=np.clip((ss(h,.32,.72)*.66+ss(h2,.45,.8)*.3)*(1-.62*A),0,.9)
        im=im0*N(1-k)+c(.32,.57,.84)*N(k)
        im=parts(im,t+1,300,1500,130,2.2,c(.45,.70,.92),.55,.012); return im*N(1-.35*ss(Y,1300,1920))
    return f
def cold():
    gl=N(lum); im=(gl*c(1.0,.74,.52)*.70+F*c(.75,.58,.45)*.30)*.74
    cr=1-np.abs(fbm(21,70,70,6)*2-1); cr2=1-np.abs(fbm(22,26,26,5)*2-1); fine=fbm(23,4,4,2)
    fr=blur(ss(cr*.55+cr2*.45+.10*(fine-.5),.70,1.0),1.1)*(.55+.45*ss(fbm(25,240,240,4),.35,.65))
    vig=ss(np.sqrt(((X-540)/540)**2+((Y-960)/960)**2),.45,1.25)
    k=fr*BG*(.30+.45*vig)+.55*vig*BG*fine; k=np.maximum(k,WIN*(.30+.6*fr)); k=np.maximum(k,.5*BG*fr*ss(Y,1650,1720))
    im=im*N(1-k)+c(.98,.88,.78)*N(k)
    # заттардың үстіндегі қар
    solid=np.maximum(LAMP*BG,0);cap_=np.zeros((H,W),F32)
    for j in range(2,26,3): cap_=np.maximum(cap_,np.clip(solid-np.roll(solid,j,0),0,1)*(1-j/30))
    cp=ss(cap_+.9*(fine-.5)+.5*(cr2-.8),.30,.55)*solid; sh=ss(cap_+.7*(fine-.5),.02,.6)*solid*.45
    top=np.clip(A-np.roll(A,9,0),0,1)*ss(X,-1,1)*(ss(-X,-240,-200)+ss(X,650,700)*ss(Y,1050,1090)*ss(-Y,-1330,-1290)) # киім үстінде
    cp=np.maximum(cp,ss(top+.8*(fine-.5),.45,.7)*.85)
    cp=np.clip(cp+sh,0,1); im=im*N(1-cp)+c(1.0,.94,.88)*N(cp*(.78+.3*fine))
    # сүңгілер
    ice=np.zeros((H,W),F32);hi=ice.copy();r=np.random.default_rng(8)
    def icicle(x,y,L,w):
        ys=np.linspace(0,L,14);wb=w*(1-ys/L)**.8*(1+.13*np.sin(ys/9+x))
        pl=[(x-a,y+b) for a,b in zip(wb,ys)]+[(x+a,y+b) for a,b in zip(wb[::-1],ys[::-1])]
        m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.int32(np.array(pl)*8)],255,cv2.LINE_AA,3);np.maximum(ice,m/255.,out=ice)
        cv2.line(hi,(int(x-w*.3),int(y)),(int(x-1),int(y+L*.8)),1.,max(1,int(w*.28)),cv2.LINE_AA)
    lm=(LAMP>.5)
    for x in list(range(385,790,13))+list(range(860,1078,12))+list(range(500,830,15)):
        x+=int(r.integers(-4,5)); col=np.where(lm[:,min(x,W-1)])[0]
        if not len(col):continue
        if x>=860: yy=col[(col<480)]
        elif r.random()<.5: yy=col[col<330]
        else: yy=col[(col>980)&(col<1125)]
        if len(yy): icicle(x,yy.max()-4,(14+r.random()**2.2*105),3+r.random()*5)
    for x in range(8,1080,17): icicle(x+r.integers(-6,7),-6,25+r.random()**2.6*190,5+r.random()*7)
    for x in range(425,1075,16): icicle(x+r.integers(-5,6),(1008-(x-425)*.07),10+r.random()**2*55,3+r.random()*3)
    ice*=1-A; hi=blur(hi,1)*(1-A)
    im=im*N(1-.62*ice)+c(.95,.84,.72)*N(.62*ice*(.75+.4*fine)); im=im+N(hi*.35)*c(1,.95,.9)
    im=im+F*N(.42*g(420,1290,230,170))*c(.55,.8,1.0)
    fog=fbm(24,500,240,5,1800,H)
    def f(t):
        o=int(60+t*70);k=ss(fog[:,o:o+W],.42,.85)*(.42*BG+.12); k=k+.30*ss(Y,900,1300)*BG*fog[:,o:o+W]
        z=im*N(1-k)+c(.90,.76,.62)*N(k)
        br=.30*g(500+40*t,960-20*t,70+50*t,46+25*t)*ss(np.float32(t),0,.2)*fog[:,o:o+W]*1.6
        z=z*N(1-br)+N(br); z=parts(z,t+2,230,60,150,3.4,c(1,.97,.94),.8,0,1.0); return z
    return f
def zombie():
    im=(N(lum)*c(.95,.86,.62)*.65+F*.35)*c(.26,.25,.20)
    _,zf=png('zfar');_,zn=png('znear');pr,pa=png('prints')
    st=BG*ss(fbm(31,120,120,6),.50,.72)*(1-LAMP)*(1-WIN); im=im*N(1-.6*st)
    pk=pa*N(BG*(1-LAMP)*(.45+.75*fbm(32,14,14,3))); im=im*(1-pk)+c(.02,.02,.17)*pk*(.5+N(lum)*.7)
    bl=np.clip((lum/np.maximum(blur(lum,40),.05)),0,1.35)
    mist=fbm(33,260,200,5,1500,H)
    im0=im; warm=F*N(np.clip(.95*g(420,1290,215,160)+.24*g(500,860,210,240),0,1))*c(.80,.96,1.04)+N(LED)*c(.75,.95,1.0)
    def f(t):
        dx,dy=9*math.sin(t*5),7*math.sin(t*3.7+1)
        M=lambda a,b:F32([[1,0,a],[0,1,b]])
        a=cv2.warpAffine(zn[...,0],M(dx,dy),(W,H));b=cv2.warpAffine(zf[...,0],M(-dx*.6,dy*.5),(W,H))
        o=int(t*50);m=mist[:,o:o+W]
        back=c(.52,.50,.40)*N(.45+.95*m)
        back=back*N(1-.62*b);back=back*N(1-.93*a)+c(.05,.055,.045)*N(a)
        win=back*N(.35+.65*bl)
        fl=1-.35*(math.sin(t*41)>.86)
        return im0*N(1-WIN)+win*N(WIN)+warm*fl
    return f
def apoc():
    im=(N(lum)*c(.45,.60,.95)*.55+F*.45)*c(.25,.29,.38)
    # терезе сырты
    sm=fbm(41,420,170,6,1700,H);sm2=fbm(42,160,120,6)
    sky=np.zeros((H,W,3),F32);q=np.clip((Y-150)/700,0,1)
    sky[:]=c(.05,.06,.10); sky=sky*N(1-q)+c(.06,.36,1.0)*N(q)
    bx,by=640,700
    fire=.0
    sil=np.zeros((H,W),np.uint8);r=np.random.default_rng(44);x=290
    while x<1090:
        w=int(r.integers(26,66));h=int(r.integers(70,230));top=870-h
        pts=[(x,1100),(x,top+int(r.integers(0,14)))]+[(x+int(w*k/4),top+int(r.integers(0,22))) for k in range(1,4)]+[(x+w,top+int(r.integers(0,30))),(x+w,1100)]
        cv2.fillPoly(sil,[np.int32(pts)],255,cv2.LINE_AA);x+=w+int(r.integers(-6,12))
    holes=np.zeros_like(sil)
    for _ in range(90):
        a,b=int(r.integers(300,1070)),int(r.integers(700,980));cv2.rectangle(holes,(a,b),(a+5,b+8),255,-1)
    sil=blur(sil.astype(F32)/255,1.4);holes=blur(holes.astype(F32)/255,1)*sil
    # саңырауқұлақ бұлт
    mx=960;MU=np.clip(g(mx,500,120,62)+g(mx-45,535,70,45)+g(mx+45,535,70,45)+1.0*g(mx,680,34,150)+.8*g(mx,830,110,40),0,1)
    MU=ss(MU+.55*(sm2-.5),.35,.75)
    cr=np.zeros((H,W),np.uint8)
    def crack(x,y,a,L,w):
        while L>0 and w>0:
            s=r.integers(6,16);a+=r.normal(0,.5);nx,ny=x+s*math.cos(a),y+s*math.sin(a)
            cv2.line(cr,(int(x),int(y)),(int(nx),int(ny)),255,int(max(1,w)),cv2.LINE_AA);x,y=nx,ny;L-=s
            if r.random()<.09: crack(x,y,a+r.choice([-1,1])*.8,L*.5,w-1)
            if r.random()<.06:w-=1
    for a in((290,190,2.5,420,3),(300,480,3.0,300,3),(560,170,-1.2,260,3),(820,170,-1.7,250,2),(640,1010,1.2,200,2),(20,60,1.0,420,3)): crack(*a)
    crk=blur(cr.astype(F32)/255,.7)*BG*(1-LAMP)*(1-WIN)
    im=im*N(1-.45*BG*ss(fbm(45,110,110,6),.47,.7)*(1-WIN)); im=im*N(1-.7*crk)+N(np.roll(crk,(2,2),(0,1))*(1-crk))*c(.10,.13,.2)
    glow=blur(WIN,70)*(1-WIN); rim=blur(WIN,26)*A; im=im+F*N(glow*.55+rim*.6)*c(.10,.42,1.0)
    warm=F*N(np.clip(.85*g(420,1290,215,160)+.2*g(500,860,210,240),0,1))*c(.72,.9,1.05)+N(LED)*c(.6,.85,1.0)
    gd=ss(lum/np.maximum(blur(lum,30),.05),.93,.72)
    hz=fbm(46,500,260,5,1700,H)
    def f(t):
        fl=1+.10*math.sin(t*17)+.06*math.sin(t*31)
        o=int(t*45);s=ss(sm[:,o:o+W],.45,.68)*(1-.55*ss(Y,650,900))
        w=sky*(1-.88*N(s)); w=w+N(g(mx,720,240,240))*c(.05,.35,.9)*.7*fl+N(g(480,860,220,90))*c(.03,.28,.85)*.6*fl
        w=w*N(1-MU*.85)+N(MU)*(c(.05,.22,.62)+N(ss(sm2,.45,.72))*c(.12,.52,1.0))*.95*fl
        w=w*N(1-sil)+c(.02,.025,.04)*N(sil)+N(holes)*c(.05,.4,1)*fl; w=w*N(1-.6*gd)
        z=im*N(1-WIN)+w*N(WIN)+warm
        k=ss(hz[:,o:o+W],.45,.85)*.34*(1-.6*A); z=z*N(1-k)+c(.07,.11,.19)*N(k)
        return parts(z,t+3,110,-90,-260,3.0,c(.15,.6,1.0),.95,.02)
    return f
MK=[None,flood,dark,sand,cold,zombie,apoc];FN={}
TX={}
def txt(im,n,op=1,dim=1):
    if n not in TX:TX[n]=png(n)
    p,a=TX[n];return im*(1-a*op)+p/255*a*op*dim
def scene(k,t):
    if k not in FN:FN[k]=MK[k]()
    z=np.clip(FN[k](t),0,1); s=1+.022*t
    return cv2.warpAffine(z,F32([[s,0,(1-s)*470],[0,s,(1-s)*1000]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
TOPG=N(1-.62*ss(-Y,-620,-60)); GR=np.random.default_rng(2).normal(0,.012,(H+64,W+64,1)).astype(F32)
def frame(n):
    T=n/FPS;k=max(j for j,x in enumerate(CUT) if T>=x-.002)
    if k==0: im=cv2.imread(f'f/{min(FZ,n)+1:04d}.jpg').astype(F32)/255*c(.92,.94,.93)
    elif k<7: im=scene(k,T-CUT[k])
    else: im=scene(6,T-CUT[6])
    im=im*(TOPG if k in(0,1,3,4) else 1)
    if 0<k<7: r=np.random.default_rng(n).integers(0,64,2);im=im+GR[r[0]:r[0]+H,r[1]:r[1]+W]
    if k<7: im=txt(im,f't{k}')
    else:
        u=T-CUT[7];im=txt(im,'t6',max(0,1-u*4))*(1-.86*min(1,u/.35));im=txt(im,'end',min(1,max(0,(u-.25)/.35)))
        im=im*min(1,(TOT-T)/.35)
    return (np.clip(im,0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='still':
        cv2.imwrite(f'st{sys.argv[2]}.jpg',np.hstack([cv2.resize(frame(int(float(t)*FPS)),(648,1152),interpolation=cv2.INTER_AREA) for t in sys.argv[2:]]))
    else:
        # бөліктер көрініс шекарасымен, жүктеме шамамен тең
        p=int(sys.argv[1]);q=[0,192,258,333,453]
        e=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -threads 1 -preset veryfast -crf 17 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 p{p}.mp4'.split(),stdin=subprocess.PIPE)
        for n in range(q[p],q[p+1]): e.stdin.write(frame(n).tobytes())
        e.stdin.close();assert e.wait()==0
