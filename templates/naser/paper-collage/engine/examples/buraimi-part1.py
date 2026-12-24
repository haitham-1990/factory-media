import numpy as np,cv2,math,sys,json,os
from multiprocessing import Pool
cv2.setNumThreads(1)
S='/path/to/work';D=S+'/bur/cut/'
W,H,FPS=1080,1920,30;END=68.75;DUR=71.5
INF=json.load(open(S+'/bur/info.json'))
def load(p):
    a=cv2.imread(p,cv2.IMREAD_UNCHANGED).astype(np.float32)
    if a.shape[2]==3:a=np.dstack([a,np.full(a.shape[:2],255,np.float32)])
    a[...,:3]*=a[...,3:]/255
    pyr=[a]
    while min(pyr[-1].shape[:2])>50:pyr.append(cv2.resize(pyr[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
    return pyr
I={f[:-4]:load(D+f) for f in os.listdir(D) if f.endswith('.png')}
for k in ['mountain','man','hand']:I[k]=load(f'{S}/col/cut/{k}.png')
I['fortf']=[a[::-1].copy() for a in I['fort']]
def AR(k):a=I[k][0];return a.shape[0]/a.shape[1]
bgT=cv2.resize(cv2.imread(S+'/col/cut/bg_teal.jpg'),(W,H)).astype(np.float32);bgC=cv2.resize(cv2.imread(S+'/col/cut/bg_cream.jpg'),(W,H)).astype(np.float32)
TEX=(cv2.GaussianBlur(bgC,(0,0),1).mean(2)/bgC.mean())[...,None];TEX=1+(TEX-cv2.GaussianBlur(TEX,(0,0),60)[...,None])*2.2
def put(f,k,x,y,w,rot=0,a=1,sh=12,mask=None):
    if a<=0 or w<3:return
    pyr=I[k];l=0
    while l<len(pyr)-1 and w<pyr[l].shape[1]*.6:l+=1
    im=pyr[l];h0,w0=im.shape[:2];s=w/w0
    M=cv2.getRotationMatrix2D((w0/2,h0/2),-rot,s)
    r=math.radians(rot);C,N=abs(math.cos(r)),abs(math.sin(r));bw=(w*C+h0*s*N)/2+sh*2+30;bh=(w*N+h0*s*C)/2+sh*2+40
    x0,x1=int(max(0,x-bw)),int(min(W,x+bw));y0,y1=int(max(0,y-bh)),int(min(H,y+bh))
    if x1-x0<4 or y1-y0<4:return
    M[0,2]+=x-w0/2-x0;M[1,2]+=y-h0/2-y0
    o=cv2.warpAffine(im,M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR)
    if mask is not None:o=o*mask[y0:y1,x0:x1,None]
    R=f[y0:y1,x0:x1]
    if sh:
        c=cv2.resize(o[...,3],None,fx=.25,fy=.25);c=cv2.GaussianBlur(cv2.warpAffine(c,np.float32([[1,0,0],[0,1,int(sh/4)+1]]),(c.shape[1],c.shape[0])),(0,0),max(1,sh/5));c=cv2.resize(c,(x1-x0,y1-y0))/255
        R*=(1-.42*a*c)[...,None]
    R*=1-o[...,3:]/255*a;R+=o[...,:3]*a
cl=lambda v:min(1,max(0,v))
def P(t,a,b):return cl((t-a)/(b-a))
out=lambda u:1-(1-u)**4
io=lambda u:8*u**4 if u<.5 else 1-(-2*u+2)**4/2
sm=lambda u:u*u*(3-2*u)
def back(u,c=1.9):return 1+(c+1)*(u-1)**3+c*(u-1)**2
mix=lambda a,b,u:a+(b-a)*u
def slip(f,k,t,at,off,y,x=500,rot=0,s=1,mx=760):
    if t<at or t>off+.2:return
    k='t_'+k;w=min(mx,I[k][0].shape[1])*s
    u=P(t,at,at+.3);q=P(t,off,off+.2)
    j=0 if t>at+.5 else ((int(t*12)*7)%5-2)*.8*(1-u*.6)
    put(f,k,x,y-60*(1-out(u))-240*q**2,w*mix(1.35,1,back(u)),rot+j-6*(1-u)+10*q,min(1,u*4)*(1-q),14*(2-u))
def number(f,n,x,y,s,rot=0):
    ds=[int(c) for c in str(n)];ws=[I[f'd{d}'][0].shape[1]*s for d in ds];tw=sum(ws);h=100*s
    x0,x1,y0,y1=int(x-tw/2-30*s),int(x+tw/2+30*s),int(y-h*.55),int(y+h*.6)
    f[y0+8:y1+8,x0+5:x1+5]*=.7;f[y0:y1,x0:x1]=(74,183,232)
    c=x-tw/2
    for d,w in zip(ds,ws):put(f,f'd{d}',c+w/2,y,w,sh=0);c+=w
# ---- paper bands with torn edges, defined in world space
rg=np.random.default_rng(7);NZ=[cv2.GaussianBlur(np.tile(rg.normal(0,1,8192).astype(np.float32),3)[None],(0,0),s)[0][8192:16384] for s in (3,14,90,400)];NZ=[n/n.std() for n in NZ]
def edge(X,seed,amp):
    q=np.zeros(W,np.float32)
    for n,a in zip(NZ,amp):q+=np.interp((X+seed*977)%8192,np.arange(8192),n,period=8192)*a
    return q
XS=np.arange(W,dtype=np.float32);YS=np.arange(H,dtype=np.float32)[:,None]
def band(f,e,col,border=9,a=1,e2=None,sh=True):
    """fill from edge e (px per column) downwards, with a white torn paper lip and a soft shadow above."""
    y0=int(max(0,e.min()-40));y1=H if e2 is None else int(min(H,e2.max()+4))
    if y0>=y1:return
    Y=YS[y0:y1];d=Y-e[None]
    if e2 is not None:cut=np.clip(e2[None]-Y,0,1)
    else:cut=1
    R=f[y0:y1]
    if sh:R*=(1-.3*a*np.clip(1+d/26,0,1)*(d<0)*cut)[...,None]
    m=(np.clip(d,0,1)*cut*a)[...,None];w=(np.clip(border-d,0,1))[...,None]
    c=(np.array(col,np.float32)*(1-w)+np.array([226,238,244],np.float32)*w)*TEX[y0:y1]
    R*=1-m;R+=c*m
SAND=(108,152,190);SAND2=(140,182,214);FAR=(178,208,230);EARTH=[(74,112,150),(58,88,122),(46,68,96),(40,54,74)]
WATER=np.array([203,199,63],np.float32)
def cam(t,keys):
    i=0
    while i<len(keys)-2 and t>keys[i+1][0]:i+=1
    a,b=keys[i],keys[i+1];u=P(t,a[0],b[0]);u={'io':io,'sm':sm,'li':lambda v:v,'out':out,'in':lambda v:v**3}[b[4] if len(b)>4 else 'sm'](u)
    z=math.exp(mix(math.log(a[3]),math.log(b[3]),u));
    return mix(a[1],b[1],u),mix(a[2],b[2],u),z
CW=520;CH=CW*AR('camel0')
def camel(f,x,h,z,cx,ch,t,moving=1,ph=0,a=1,w=CW,rot=0):
    fr=(int(t*7+ph)%4) if moving else 1;fr=[0,1,2,3][fr]
    bob=(6*abs(math.sin((t*7+ph)*math.pi/2)) if moving else 0)
    hh=w*AR('camel0');px=540+(x-cx)*z;py=1080-(h+hh/2-6+bob-ch)*z
    put(f,f'camel{fr}',px,py,w*z,rot+(1.2*math.sin(t*5.5+ph) if moving else 0),a,min(20,16*z**.5))
    return px,py
PX=-2650
def desert(f,t,cx,ch,z,sun=None,palm=1,road=0,seas=0,falaj=(0,0),dusk=0,caravan=None,fort=0,rails=None,mount=1):
    sx=lambda x,d=1:540+(x-cx)*z*d
    sy=lambda h:1080-(h-ch)*z
    f[:]=bgC*(1-dusk*np.array([.30,.24,.12],np.float32))
    if sun:
        x,y,r=sun
        for i in range(20):
            an=i/20*2*math.pi+t*.12;r0=r*1.16;r1=r*(1.42 if i%2 else 1.3)
            cv2.line(f,(int(x+r0*math.cos(an)),int(y+r0*math.sin(an))),(int(x+r1*math.cos(an)),int(y+r1*math.sin(an))),(96,170,214),max(3,int(r*.06)),cv2.LINE_AA)
        cv2.circle(f,(int(x),int(y)+8),int(r*1.05),(120,165,190),-1,cv2.LINE_AA);cv2.circle(f,(int(x),int(y)),int(r*1.05),(226,238,244),-1,cv2.LINE_AA);cv2.circle(f,(int(x),int(y)),int(r),(88,168,216),-1,cv2.LINE_AA)
    g=sy(0)
    for (d,h,amp,col,sd) in [(.35,330,(1,3,26,70),FAR,1),(.6,170,(1,3,20,60),SAND2,2)]:
        zz=z**.75;X=cx*d+(XS-540)/zz;e=g-h*zz-edge(X,sd,amp)*zz
        if e.min()<H:band(f,e,np.array(col)*(1-dusk*.25),7,sh=False)
    if mount:
        w=1700*z;put(f,'mountain',sx(560),sy(0)-w*AR('mountain')/2+30*z,w,0,1,10)
    if fort:put(f,'fort',sx(fort),sy(0)-900*z*AR('fort')/2+20*z,900*z,0,1,14)
    if palm>0:
        for i,(dx,w,at) in enumerate([(520,1050,.0),(-560,1150,.12),(0,1500,.22)]):
            q=back(P(palm,at,at+.6),2.4) if palm<1 else 1
            if q>0:ww=w*z;hh=ww*AR('palms');put(f,'palms',sx(PX+dx),sy(-8)-hh/2+hh*(1-q)*1.05,ww,(1-q)*9+.5*math.sin(t*1.3+i),1,14)
    # ground
    X=cx+(XS-540)/z;e=g-edge(X,5,(1.2,3,5,0))*min(1,z**.4)
    if seas:
        for s0,s1,x in ((-99999,-4250,-4250),(1560,99999,1560)):pass
    if rails is not None:
        ry=g-16*z
    band(f,e,np.array(SAND)*(1-dusk*.25),max(4,9*min(1,z**.5)))
    for i,(dep,c) in enumerate(zip((260,620,1050,1600),EARTH)):
        e=sy(-dep)-edge(X,11+i,(2,6,26,30))*z
        if e.min()<H:band(f,e,c,max(3,7*min(1,z**.5)))
    if seas:
        for sgn,x in ((-1,-4300),(1,1560)):
            ex=sx(x);wv=g+26*z**.3+np.sin(XS/34+t*3)*5
            c=np.clip((XS-ex)*sgn,0,1)
            m=(np.clip(YS-wv[None]+22,0,1)*c[None])[...,None]*seas
            f*=1-m;f+=m*np.array([120,116,38],np.float32)*TEX
            m2=((np.abs(YS-wv[None]+22)<4)*c[None])[...,None]*seas;f*=1-m2;f+=m2*np.array([226,238,244],np.float32)
    for i,(q,dep) in enumerate(zip(falaj,(78,186))):
        if q>0:
            lead=mix(1200,-140,q);wv=sy(-dep)+np.sin(XS/46+t*5+i)*4*min(1,z);th=33*z
            m=np.clip(XS-lead-20*np.sin(YS/9),0,1)*(np.abs(YS-wv[None])<th+7*z)
            y0,y1=int(max(0,wv.min()-th-12*z)),int(min(H,wv.max()+th+12*z))
            if y1>y0:
                m=np.clip(XS[None]-lead-14*np.sin(YS[y0:y1]/9),0,1);ab=np.abs(YS[y0:y1]-wv[None])
                o=(m*np.clip(th+9*z-ab,0,1))[...,None];n=(m*np.clip(th-ab,0,1))[...,None]
                R=f[y0:y1];R*=1-o;R+=o*np.array([226,238,244],np.float32);R*=1-n
                sp=.88+.12*np.sin((XS[None]+t*330)/38+ab/6)
                R+=n*(WATER*sp[...,None])
    if road>0:
        a,b=sx(1480),sx(-4200);n=44
        for i in range(n):
            q=i/n
            if q<road:
                xa,xb=mix(a,b,q),mix(a,b,q+.55/n);yy=sy(0)+34;cv2.line(f,(int(xa),int(yy)),(int(xb),int(yy)),(38,60,166),9,cv2.LINE_AA)
    if rails:
        r0,r1=rails;y=int(g+10*z)
        for x in np.arange(math.floor((cx-540/z)/60)*60,cx+540/z+60,60):
            cv2.line(f,(int(sx(x)),y-int(4*z)),(int(sx(x)),y+int(26*z)),(46,58,75),max(2,int(18*z)))
        cv2.line(f,(0,y),(W,y),(60,60,60),max(3,int(12*z)));cv2.line(f,(0,y-int(3*z)),(W,y-int(3*z)),(215,220,225),max(2,int(4*z)))
    if caravan:caravan(f,cx,ch,z)
# --- caravan position
def LX(t):return -190*min(t,11.3)
def car(t,mv=True,a=1,n=3):
    def go(f,cx,ch,z):
        for i in reversed(range(n)):camel(f,LX(t)+i*620,0,z,cx,ch,t,mv and t<11.3,i*1.3,a)
    return go
KA=[(0,140,300,2.7),(1.0,-60,300,2.45,'li'),(2.9,60,430,.86,'io'),(4.3,-250,470,.84,'li'),(5.2,-420,640,.80,'io'),(8.4,-1000,640,.80,'li'),(9.35,PX+240,520,.74,'io'),(11.3,PX+430,500,.80,'sm'),(14.45,PX+470,480,.84,'li'),
    (15.0,PX+430,260,.98,'io'),(15.9,PX+430,255,1.0,'li'),(16.75,-1370,900,.152,'io'),(18.35,-1370,900,.157,'li'),(19.5,PX+260,480,.82,'io'),(21.4,PX+280,470,.84,'li'),(22.1,PX+330,230,1.02,'io'),(24.7,PX+345,225,1.06,'li')]
FX=LX(20)-.33*CW   # front foot of leader
KD=[(24.7,PX+345,225,1.06),(25.9,FX+30,60,2.5,'io'),(26.85,FX+34,55,2.62,'li'),(28.0,FX+20,-960,1.05,'io'),(31.2,FX+10,-1130,1.1,'li'),(37.6,FX,-1200,1.12,'li')]
rs=np.random.default_rng(3)
N=165;cols=11
GR=[(165+(i%cols)*75+rs.uniform(-12,12),700+(i//cols)*62+rs.uniform(-10,10)) for i in range(N)]
order=np.argsort([abs(g[0]-540)*.5+abs(g[1]-1150)+rs.uniform(0,260) for g in GR]);ARR=np.zeros(N)
for r,i in enumerate(order):ARR[i]=32.2+4.0*(r/N)**.75
SK=[int(v) for v in rs.integers(0,9,N)];SR=rs.uniform(-60,60,N);SRC=[(rs.uniform(60,1020),rs.uniform(1500,2100)) for _ in range(N)]
FA=I['fort'][0][...,3]>120;fh,fw=FA.shape;FW=980;FC=(540,905)
pts=[]
while len(pts)<N:
    x,y=rs.integers(0,fw),rs.integers(0,fh)
    if FA[y,x]:pts.append((FC[0]+(x/fw-.5)*FW,FC[1]+(y/fh-.5)*FW*AR('fort')))
pts=sorted(pts,key=lambda p:-p[1])
EMB=[(FX+rs.uniform(-420,420),-rs.uniform(640,1560),int(rs.integers(0,9)),rs.uniform(-90,90),rs.uniform(90,150)) for _ in range(16)]
def sherds(f,t):
    for i in range(N):
        if t<ARR[i]-.55:continue
        u=P(t,ARR[i]-.55,ARR[i]);gx,gy=GR[i];sxx,syy=SRC[i]
        x=mix(sxx,gx,out(u));y=mix(syy,gy,back(u,1.4));r=mix(SR[i]*4,SR[i]*.35,out(u));w=mix(120,70,u)
        v=P(t,37.55+(i%13)*.022,38.95)
        if v>0:
            tx,ty=pts[i];e=v**2.2;an=i*2.4+v*math.pi*1.5*(1 if i%2 else -1);R=(1-v)*v*900
            x=mix(x,tx,e)+R*math.cos(an);y=mix(y,ty,e)+R*math.sin(an)*.8;r+=v*420*(1-v*.9);w=mix(70,96,v)
        put(f,f'sh{SK[i]}',x,y,w,r,1,5)
def scene_top(t):
    f=np.empty((H,W,3),np.float32)
    if t<24.7:
        cx,ch,z=cam(t,KA)
        sun=None
        s=io(P(t,4.15,5.0));sy_=mix(760,520,s);sr=mix(120,190,s)
        if t<16.3:sun=(mix(800,560,s)-P(t,8.4,9.3)*0+P(t,9,20)*60,sy_+io(P(t,9.2,10.2))*230,mix(sr,130,io(P(t,9.2,10.2))))
        elif t>18.6:sun=(620,mix(1500,760,out(P(t,18.6,19.6))),130)
        zo=P(t,16.0,16.5)*(1-P(t,18.5,19.2))
        fal=(io(P(t,14.6,15.4))*(1-P(t,16.0,16.3))+(io(P(t,22.0,22.7)) if t>20 else 0),io(P(t,22.75,23.45)))
        desert(f,t,cx,ch,z,sun=sun,palm=P(t,9.25,10.2),road=io(P(t,16.35,17.7))*(1 if t<18.9 else 0),seas=1 if 15.9<t<19.2 else 0,falaj=fal,caravan=car(t))
        # water skin
        if 5.6<t<8.75:
            q=back(P(t,5.6,6.2),1.5);e=P(t,8.35,8.75)**2;sw=7*math.sin((t-5.6)*4.2)*math.exp(-.35*(t-5.6))
            gx,gy=560+sw*9,mix(-500,880,q)-1500*e
            cv2.line(f,(int(520),-10),(int(gx-40+0*sw),int(gy-380)),(150,170,185),12,cv2.LINE_AA);put(f,'girba',gx,gy,800,sw,1,26)
            for k in range(3):
                t0=6.75+k*.5;u=t-t0
                if 0<u<.75:
                    yy=gy+672+900*u*u*2;xx=gx+338-sw*11.7
                    cv2.ellipse(f,(int(xx),int(yy)),(13,19+int(22*u)),0,0,360,(226,238,244),-1,cv2.LINE_AA);cv2.ellipse(f,(int(xx),int(yy)),(9,15+int(20*u)),0,0,360,(203,199,63),-1,cv2.LINE_AA)
        if zo>0:
            for k,x,h in (('sohar',1050,-150),('bur',PX,1180),('gulf',-4560,-150)):
                px=540+(x-cx)*z;py=1080-(h-ch)*z
                at={'sohar':16.75,'bur':16.95,'gulf':17.2}[k];u=back(P(t,at,at+.3))
                if t>at:put(f,'t_'+k,min(755,max(150,px)),py+(95 if h<0 else 0),I['t_'+k][0].shape[1]*u,-2,zo,8)
            if t>16.95:cv2.circle(f,(int(540+(PX-cx)*z),int(1080-(0-ch)*z)+34),15,(38,60,166),-1,cv2.LINE_AA)
        slip(f,'a1',t,.12,3.95,285,rot=-1.6);slip(f,'a2',t,1.3,3.95,448,rot=1.4)
        slip(f,'a3',t,4.35,5.75,300,x=330,rot=-2)
        slip(f,'a4',t,6.95,8.35,300,rot=1.4)
        slip(f,'b1',t,10.1,11.55,275,rot=-1.5);slip(f,'b2',t,10.5,11.55,478,rot=1.5)
        slip(f,'c1',t,11.85,14.55,320,rot=-1.4)
        slip(f,'c2',t,14.7,16.0,320,rot=1.3);slip(f,'c3',t,16.15,18.1,320,rot=-1.4)
        slip(f,'c4',t,18.5,20.75,280,rot=1.2);slip(f,'c5',t,19.85,24.5,492,rot=-1.5);slip(f,'c6',t,21.0,24.5,280,rot=1.2)
    elif t<38.3:
        cx,ch,z=cam(t,KD)
        desert(f,t,cx,ch,z,sun=None,palm=1,falaj=(1-P(t,24.9,25.5),1-P(t,24.9,25.5)),caravan=None,mount=0)
        if t<28.2:
            # the leader stops with one foot in the air, then sets it down
            lift=34*io(P(t,25.0,25.7))*(1-P(t,26.55,26.75)**3)
            for i in (2,1):camel(f,LX(20)+i*620,0,z,cx,ch,t,0)
            put(f,'camel0' if t>25.2 else 'camel1',540+(LX(20)-cx)*z,1080-(CH/2-6+lift*.55-ch)*z,CW*z,-lift*.10,1,18)
            if 26.72<t<27.4:
                for k in range(12):
                    u=t-26.74;a=k/12*math.pi
                    if u>0:cv2.circle(f,(int(540+(FX-cx)*z+math.cos(a)*260*u**.5),int(1080+ch*z-math.sin(a)*120*u**.5)),int(14*(1-u/.7))+1,(140,182,214),-1,cv2.LINE_AA)
        if t<34:
            for x,h,k,r,w in EMB:
                a=1-P(t,32.6,33.6);wob=(3*math.sin(t*38+x) if 31.3<t<32.6 else 0)
                put(f,f'sh{k}',540+(x-cx)*z,1080-(h-ch)*z-420*P(t,32.3,33.6)**2,w*z,r+wob,a,6)
        v=P(t,37.5,38.3)
        if v>0:  # teal sheet rises behind the flying sherds
            e=mix(H+60,-60,io(v))+edge(XS,21,(3,8,24,10));band(f,e,(1,1,1),10);m=(YS>e[None]+10)[...,None];f[:]=np.where(m,bgT,f)
        if t>31.9:sherds(f,t)
        slip(f,'d1',t,27.0,31.1,300,rot=-1.5);slip(f,'d2',t,28.8,31.1,440,rot=1.4)
        slip(f,'d3',t,31.45,37.4,275,rot=-1.2)
        if 33.4<t<35.5:number(f,min(1400,int(1400*P(t,33.4,35.45)**1.3)//7*7),500,440,1.15)
        slip(f,'d4',t,35.5,37.4,430,rot=1.3)
    else:f=fortscene(t)
    return f
PPM=88
def fortscene(t):
    f=bgT.copy()
    push=1+.05*sm(P(t,39,52));dn=io(P(t,41.4,42.3))
    w=FW*mix(1,.92,dn);fy=mix(FC[1],1172-w*AR('fort')/2+26,dn);base=fy+w*AR('fort')/2-34
    if t<39.0:sherds(f,t);slip(f,'e1',t,37.75,41.4,270,rot=-1.4);return f
    hit=P(t,38.98,39.35);night=sm(P(t,48.4,51.3));sf=w*mix(1.09,1,out(hit))
    for i in range(24):
        u=t-39.0;a=i/24*2*math.pi
        if u<.7:cv2.circle(f,(int(540+math.cos(a)*(420+500*u**.5)),int(FC[1]+130+math.sin(a)*(150+260*u**.5))),int(26*(1-u/.7))+1,(178,208,230),-1,cv2.LINE_AA)
    # palms behind
    q=out(P(t,39.15,39.8))
    put(f,'palms',150-620*(1-q),base-760*AR('palms')/2,760,0,1,10);put(f,'palms',960+620*(1-q),base-700*AR('palms')/2,700,0,1,10)
    put(f,'fort',540,fy,sf,0,1,22)
    surf=1172
    if dn>0:
        y0=mix(2100,surf,dn);X=XS;e=y0-edge(X,31,(1,3,4,0))
        wd=PPM*7.5*io(P(t,42.05,43.15));dep=mix(46,PPM*3,io(P(t,44.35,45.5)))*P(t,42.05,42.3)
        x0,x1=480-wd/2,480+wd/2
        ex=e.copy();ins=np.clip((XS-x0)/16,0,1)*np.clip((x1-XS)/16,0,1);ex=e+ins*(dep+edge(X,33,(1,2,2,0)))
        wl=surf+22
        fill=io(P(t,46.55,47.95))
        if wd>20:  # inside of trench: darker back wall
            m=((YS>e[None]+4)&(YS<=ex[None]+4))[...,None];f[:]=np.where(m,np.array([44,62,52],np.float32)*TEX,f)
        if fill>0 and wd>20:
            wtop=mix(surf+PPM*3,wl,fill)+np.sin(XS/38+t*4)*5+np.sin(XS/15-t*6)*2
            m=((YS>wtop[None])&(YS<=ex[None]+4)&(XS>x0)&(XS<x1))[...,None].astype(np.float32)
            sp=(.86+.14*np.sin(XS[None]/30+YS/11+t*4))[...,None]
            f*=1-m;f+=m*WATER*sp*(1-.35*night)
            refl=((YS>wtop[None]+6)&(YS<=ex[None]+4)&(XS>x0)&(XS<x1)).astype(np.float32)
            put(f,'fortf',540+4*math.sin(t*3),surf+20+w*.86*AR('fort')/2,w*.86,0,.20*fill,0,mask=refl)
            ln=((np.abs(YS-wtop[None])<4)&(XS>x0+4)&(XS<x1-4))[...,None];f[:]=np.where(ln,np.array([238,246,244],np.float32),f)
        band(f,ex,SAND,9,sh=False)
        e2=y0+PPM*3+90-edge(X,34,(2,5,12,0));band(f,e2,EARTH[0],7);band(f,e2+150-edge(X,35,(2,5,14,0)),EARTH[1],7)
        mq=out(P(t,42.6,43.0))
        if t>42.6:put(f,'man',905,surf-PPM*.85+6+200*(1-mq),PPM*1.7/AR('man'),0,mq,8)
        def dim(p,q,u):
            if u<=0:return
            c=((p[0]+q[0])/2,(p[1]+q[1])/2);a=tuple(int(mix(c[i],p[i],u)) for i in(0,1));b=tuple(int(mix(c[i],q[i],u)) for i in(0,1))
            for col,wi in (((30,30,30),16),((74,183,232),9)):
                cv2.line(f,a,b,col,wi,cv2.LINE_AA)
                n=(-(b[1]-a[1]),b[0]-a[0]);L=max(1,math.hypot(*n));n=(n[0]/L*22,n[1]/L*22)
                for e_ in (a,b):cv2.line(f,(int(e_[0]-n[0]),int(e_[1]-n[1])),(int(e_[0]+n[0]),int(e_[1]+n[1])),col,wi,cv2.LINE_AA)
        fade=1 if t<47.2 else 0
        if fade:
            dim((x0+12,surf-46),(x1-12,surf-46),back(P(t,42.95,43.4),1.2) if t>42.95 else 0)
            dim((x0+70,surf+8),(x0+70,surf+PPM*3),out(P(t,45.0,45.5)))
        slip(f,'e8',t,42.7,53.5,1500,x=480)
        slip(f,'e3',t,43.0,47.15,surf-118,x=480,rot=-1);slip(f,'e4',t,45.35,47.15,surf+140,x=x0+290,rot=1)
    if night>0:
        f*=1-night*np.array([.38,.52,.62],np.float32)
        a=I['fort'][0]
        for sx_,sy_ in ((.094,.226),(.147,.222),(.885,.22),(.931,.222),(.414,.434),(.574,.434)):
            gx,gy=540+(sx_-.5)*w,fy+(sy_-.5)*w*AR('fort');r=int(26*night)
            if r>2:
                o=f.copy();cv2.circle(o,(int(gx),int(gy)),r*2,(70,150,240),-1,cv2.LINE_AA);f+=(cv2.GaussianBlur(o-f,(0,0),14))*.55*night;cv2.ellipse(f,(int(gx),int(gy)),(6,13),0,0,360,(150,225,255),-1,cv2.LINE_AA)
        if dn>0 and t>51.4:
            for k in range(3):
                u=P(t,51.45+k*.18,52.5+k*.18)
                if 0<u<1:o=f.copy();cv2.ellipse(o,(480,1200),(int(110+215*u),int(6+13*u)),0,0,360,(238,246,244),3,cv2.LINE_AA);b=.8*math.sin(math.pi*u);f[:]=f*(1-b)+o*b
    for i,(k,sx_,sy_) in enumerate((('n1',.10,.02),('n2',.262,-.045),('n3',.735,-.045),('n4',.90,.02))):
        at=40.4+i*.13
        if at<t<42.0:put(f,'t_'+k,540+(sx_-.5)*w,fy+(sy_-.5)*w*AR('fort')-34,I['t_'+k][0].shape[1]*back(P(t,at,at+.25),2.6),(-4,3,-3,4)[i],1-P(t,41.8,42.0),8)
    slip(f,'e1',t,37.75,41.4,270,rot=-1.4);slip(f,'e2',t,39.02,46.4,mix(420,300,dn),rot=1.3,s=mix(1,.8,dn))
    slip(f,'e5',t,46.6,48.3,300,rot=-1.4);slip(f,'e6',t,48.7,52.4,285,rot=1.2);slip(f,'e7',t,51.4,52.4,480,rot=-1.6)
    # water swallows the frame
    u=P(t,52.3,52.92)
    if u>0:flood(f,mix(1196,-80,io(u)),t)
    return f
def flood(f,y,t):
    e=y+np.sin(XS/90+t*6)*22+np.sin(XS/37-t*8)*9;d=YS-e[None]
    m=np.clip(d,0,1)[...,None];f*=1-m;f+=m*WATER*.86*TEX
    l=(np.abs(d-6)<7)[...,None];f[:]=np.where(l,np.array([238,246,244],np.float32),f)
BAG=INF['bag1']
def BX(i=0):return 0
def scene_bot(t):
    f=np.empty((H,W,3),np.float32)
    if t<56.05:
        # last camel walks on; we travel with it into the woven bag
        x=-150*(t-52.5)
        kc=[(52.5,150,460,.74),(54.0,-160,470,.78,'li'),(55.0,x+20,330,1.1,'sm'),(56.05,-150*3.55+(BAG[0]-.5)*CW,CH*(1-BAG[1]),13,'in')]
        cx,ch,z=cam(t,kc)
        if t>55:
            u=P(t,55.0,55.75);u=sm(u);x5=-150*2.5+20;cx=mix(x5,x+(BAG[0]-.5)*CW,u);ch=mix(330,CH*(1-BAG[1]),u)
        def go(f,cx,ch,z):
            for i,(dx) in enumerate((-1750,-1130,-510,0)):camel(f,x+dx-(3-i)*90*(t-52.5),0,z,cx,ch,t,t<55.75,i*1.3)
        th=90*io(P(t,55.35,56.05));TS=1.02*(math.cos(math.radians(th))+1.7778*math.sin(math.radians(th))) if th>0 else 1
        z*=(1+.35*P(t,55.35,56.05))/TS
        desert(f,t,cx,ch,z,sun=(820,mix(560,700,P(t,52.5,56)),130),palm=0,dusk=.75,caravan=go,mount=1)
        slip(f,'f1',t,53.2,55.5,290,rot=-1.5);slip(f,'f2',t,54.3,55.5,440,rot=1.4)
        if th>0:
            s=1+.0*th;f=cv2.warpAffine(f,cv2.getRotationMatrix2D((540,960),th,TS),(W,H),borderMode=cv2.BORDER_REFLECT)
        u=P(t,52.75,53.35)
        if u<1:
            o=f.copy();flood(o,-90,t);e=mix(-40,H+80,io(u))+np.sin(XS/90+t*6)*22;m=(YS>e[None])[...,None];f=np.where(m,o,f)
            l=(np.abs(YS-e[None])<7)[...,None];f=np.where(l,np.array([238,246,244],np.float32),f)
        return f
    if t<61.95:
        TW=2300;x=-60-330*(t-56.05)-140*P(t,59,61.5)**2*3
        c=INF['cont'];ccx=((c[0]+c[2])/2-.5)*TW;cch=(1-(c[1]+c[3])/2)*TW*AR('train')
        k=[(56.05,x+ccx,cch,8.4),(57.15,x+ccx-560,560,.62,'out'),(61.0,x+120,560,.56,'li'),(61.95,x+120,560,.56,'li')]
        cx,ch,z=cam(t,k);cx=mix(x+ccx,x+ccx-560,out(P(t,56.05,57.15))) if t<57.15 else mix(x+ccx-560,x+80,sm(P(t,57.15,61)))
        def go(f,cx,ch,z):
            put(f,'train',540+(x-cx)*z,1080-(TW*AR('train')/2+4-ch)*z+1.5*math.sin(t*31),TW*z,0,1,min(20,18*z**.5))
        global PX
        o=PX;PX=-2350
        desert(f,t,cx,ch,z,sun=(260,600,140),palm=1,caravan=go,rails=(0,0),mount=1);PX=o
        # the part of the line still to be built
        slip(f,'g1',t,57.05,59.55,285,rot=-1.4);slip(f,'g2',t,57.4,61.6,435,rot=1.3);slip(f,'g3',t,59.65,61.6,285,rot=-1.3)
        return f
    # grandfather
    u=P(t,61.9,68.7);z=mix(.92,1.02,u);cx=0;ch=560
    def go(f,cx,ch,z):pass
    desert(f,t,-900,175,.62*z,sun=(300,mix(640,800,u),160),palm=0,dusk=.55,mount=0)
    q=I['fort'][0]
    put(f,'palms',1000,1190-560*AR('palms')/2,560,0,1,10);put(f,'fort',735,1212-620*z*AR('fort')/2,620*z,0,1,16)
    r=out(P(t,62.0,62.7));put(f,'elder',470,1475+600*(1-r),830*z,.4*math.sin(t*1.2),1,24)
    rr=np.random.default_rng(5)
    for i in range(16):  # blank notes rise from the raised hand: stories to be written
        t0=63.4+i*.24;q=t-t0
        a,b,c=rr.uniform(-1,1),rr.uniform(.6,1.3),rr.uniform(-40,40)
        if q>0:
            sx_,sy_=NOTE;x=sx_+a*330*(1-math.exp(-.9*q))+18*math.sin(q*2.4+i);y=sy_-(230*b*(1-math.exp(-.8*q)))-26*q
            w=(30+34*b)*back(P(q,0,.35));ang=math.radians(c+25*math.sin(q*1.9+i));cc,ss=math.cos(ang),math.sin(ang);hw,hh=w*.62,w*.44
            poly=np.array([[x+dx*cc-dy*ss,y+dx*ss+dy*cc] for dx,dy in((-hw,-hh),(hw*.96,-hh*1.05),(hw,hh),(-hw*1.03,hh*.95))],np.float32)
            cv2.fillPoly(f,[(poly+[5,8]).astype(np.int32)],(96,126,150),cv2.LINE_AA);cv2.fillPoly(f,[poly.astype(np.int32)],(222,240,248),cv2.LINE_AA)
            for l in (-.35,0,.35):
                p=np.array([[x+dx*cc-l*hh*ss*1.3,y+dx*ss+l*hh*cc*1.3] for dx in(-hw*.7,hw*(.7 if l<.3 else .2))]);cv2.line(f,tuple(p[0].astype(int)),tuple(p[1].astype(int)),(38,60,166),max(1,int(w*.05)),cv2.LINE_AA)
    slip(f,'h1',t,61.95,66.05,275,rot=-1.4);slip(f,'h2',t,63.2,66.05,415,rot=1.2);slip(f,'h3',t,66.2,68.6,360,rot=-1.3)
    if t<62.55:  # the wagon crosses close to the lens and wipes the frame
        pass
    v=P(t,68.55,69.0)
    if v>0:
        R=1250*io(v);m=np.clip(R-np.hypot(XS-540,YS-820),0,1)[...,None];l=(np.abs(np.hypot(XS-540,YS-820)-R)<14)[...,None]
        e=I['end'][0][...,:3];s=mix(.9,1,out(P(t,68.6,69.2)));e=cv2.warpAffine(e,np.float32([[s,0,540*(1-s)],[0,s,820*(1-s)]]),(W,H),borderMode=cv2.BORDER_REFLECT)
        f=f*(1-m)+e*m
        if v<1:f=np.where(l,np.array([74,183,232],np.float32),f)
    return f
NOTE=(790,1150)
def wag(f,t):
    # container passes in front of the camera, hiding the cut at 61.95
    u=P(t,61.45,62.45)
    if not 0<u<1:return f
    c=INF['cont'];a=I['train'][0];hh,ww=a.shape[:2];q=a[int(c[1]*hh)+8:int(c[3]*hh)-8,int(c[0]*ww)+8:int(c[2]*ww)-8]
    q=cv2.resize(q,(1700,2050));x=int(mix(1100,-1720,u));o=cv2.warpAffine(q,np.float32([[1,0,x],[0,1,-60]]),(W,H));m=o[...,3:]/255
    e=np.zeros((1,W,1),np.float32);xl=np.clip((XS-x)/14,0,1)*np.clip((x+1700-XS)/14,0,1);m=m*xl[None,:,None]
    return f*(1-m)+o[...,:3]*m
def scene(t):
    if t>=69.05:return I['end'][0][...,:3].copy()
    f=scene_top(t) if t<52.8 else scene_bot(t)
    return wag(f,t)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);VIG=(1-.32*np.clip((np.hypot((xx-540)/760,(yy-960)/1180)-.62)/.6,0,1)**1.5)[...,None]
FAST=[(1.0,2.9,5),(4.3,5.2,3),(8.35,9.45,9),(9.3,10.1,3),(14.45,15,4),(15.9,16.75,6),(18.35,19.5,5),(21.4,22.1,3),(24.7,25.9,4),(26.85,28,7),(37.5,39.1,4),(41.4,42.3,3),(52.3,53.35,3),(55.2,56.1,7),(56.05,57.2,7),(61.4,62.5,6),(68.55,69.1,3)]
def frame(i):
    t=i/FPS;n=max([1]+[k for a,b,k in FAST if a<=t<=b])
    f=sum(scene(t+k/n*.5/FPS) for k in range(n))/n
    if t<END:
        f=f*VIG;ui=I['ui'][0];a=P(t,2,2.3);b=f*(1-ui[...,3:]/255)+ui[...,:3]
        f[134:210]=b[134:210];f[:134]=f[:134]*(1-a)+b[:134]*a
    cv2.imwrite(f'{S}/bur/fr/{i:05d}.jpg',np.clip(f,0,255).astype(np.uint8),[1,95])
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='r':ids=range(int(float(sys.argv[2])*FPS),int(float(sys.argv[3])*FPS))
    else:ids=[int(float(x)*FPS+.001) for x in sys.argv[1:]] or range(int(DUR*FPS))
    with Pool(2) as p:p.map(frame,ids,chunksize=4)
