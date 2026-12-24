import film as F
from film import *
OFF=36.0;T0,T1=61.95,98.3;END2=END+OFF;DUR2=DUR+OFF
WARM=np.array([.78,.91,1.0],np.float32);LIP=np.array([226,238,244],np.float32)
def lipmask(f,g,e,vert=True):
    """reveal g where the coordinate is past edge e (array); torn white lip on the edge"""
    d=(YS-e[None]) if vert else (XS[None]-e)
    m=np.clip(d,0,1)[...,None];l=(np.abs(d-5)<7)[...,None]
    o=f*(1-m)+g*m;return np.where(l,LIP,o)
def pop(t,a,d=.45,c=2.2):return 0 if t<a else back(P(t,a,a+d),c)
def base(f,k,x,b,w,q=1,rot=0,a=1,sh=12):
    """stand a cut-out on the line b; q<1 sinks it below the line"""
    h=w*AR(k);put(f,k,x,b-h/2+(1-q)*h*1.08,w,rot,a,sh)
# ---- 1. the oasis between the two forts
ROWS=[(1255,15),(1312,15),(1370,15),(1430,14),(1492,14),(1556,14)]
PALMS=[]
for r,(y,n) in enumerate(ROWS):
    for s_ in(-1,1):
        for i in range(n):
            gap=70+r*17;x=540+s_*(gap+30+i*(29+r*1.4));PALMS.append((x+rs.uniform(-5,5),y+rs.uniform(-6,6),56+r*5,r,i,s_))
PALMS.sort(key=lambda p:p[1]);assert len(PALMS)==174
rk=np.argsort(np.argsort([p[3]*.6+p[4]*.16+rs.uniform(0,.5) for p in PALMS]));PT=[68.35+1.75*(k/174) for k in rk]
def oasis(t):
    f=bgT.copy();s=io(P(t,64.45,65.75));pu=1+.03*sm(P(t,66,72.4))
    b=mix(1230,1012,s)
    e=b-26-edge(XS,41,(1,3,5,0));
    for x,w in((120,620),(980,560)):base(f,'palms',mix(x,x+(-60 if x<500 else 90),s),b,w*mix(1,.72,s),a=1)
    base(f,'fort',mix(540,222,s),b,mix(820+90*P(t,62,64.6),430,s)*pu,sh=20)
    if t>64.6:base(f,'hilla',mix(1420,868,back(P(t,64.7,65.55),1.3)),b,410*pu,rot=5*(1-P(t,64.7,65.55)),sh=20)
    band(f,e,SAND,9)
    if t<66.6:
        q=P(t,65.7,66.2)*(1-P(t,66.45,66.65))   # the empty plot between them
        if q>0:
            for x in range(330,760,46):cv2.line(f,(x,1125),(min(x+26,750),1125),(74,183,232),7,cv2.LINE_AA)
    qs=pop(t,66.72,.5,1.7)
    if qs:base(f,'shops',540,1190,700*(1+.035*math.sin(math.pi*P(t,71.2,71.6))),qs,sh=16)
    band(f,1190-14-edge(XS,43,(1,3,4,0)),SAND2,9)
    qp=io(P(t,70.1,70.75))
    if qp>0:  # paper path unrolls towards us
        y0,y1=1196,mix(1196,1960,qp);yy=YS;hw=62+(yy-1190)*.27
        m=((yy>y0)&(yy<y1)).astype(np.float32)*np.clip(hw-np.abs(XS[None]-540),0,1);l=((yy>y0)&(yy<y1+8)).astype(np.float32)*np.clip(hw+9-np.abs(XS[None]-540),0,1)
        f*=1-l[...,None];f+=l[...,None]*LIP;f*=1-m[...,None];f+=m[...,None]*np.array([88,128,166],np.float32)*TEX
    fg=1-io(P(t,67.6,68.3))
    if fg>0:
        dx=70*(t-62)*.5;put(f,'palms',40-dx*.6-120*s,1690+900*(1-fg),1050,0,1,26);put(f,'palms',1075+dx*.6+60*s,1760+900*(1-fg),980,0,1,26)
    for (x,y,w,r,i,_),at in zip(PALMS,PT):
        if t>at:put(f,'palm1',x,y-w*AR('palm1')*.5+(1-pop(t,at,.3,2.6))*60,w*min(1.15,.3+.7*pop(t,at,.3,2.6)),0,1,4)
    u=P(t,70.35,72.9)
    if t>70.35:
        w=mix(330,215,u);y=mix(1640,1385,u);put(f,'family',540,y-w*AR('family')/2+260*(1-out(P(t,70.35,70.85)))+4*abs(math.sin(t*6.5)),w,1.1*math.sin(t*6.5),1,16)
    for k,x,at in(('oa',222,65.0),('ob',868,65.65)):
        if at<t:put(f,'t_'+k,min(x,745) if k=='ob' else x,742,I['t_'+k][0].shape[1]*pop(t,at,.3,2.4),(-2,2)[k=='ob'],1,8)
    slip(f,'o1',t,62.25,66.5,285,rot=-1.4);slip(f,'o2',t,66.85,72.35,328,rot=1.2)
    if 68.4<t<70.15:number(f,min(174,int(sum(t>a for a in PT))),500,532,1.15)
    slip(f,'o3',t,70.15,72.35,527,rot=-1.3);slip(f,'o4',t,70.4,72.35,652,rot=1)
    # the empty water skin of the opening swings back in
    if t>72.2:
        q=back(P(t,72.2,72.75),1.4);sw=7*math.sin((t-72.2)*4.6)*math.exp(-.5*(t-72.2));gx,gy=470+sw*9,mix(-560,800,q)
        put(f,'girba',gx,gy,800,sw,1,30);slip(f,'p1',t,72.45,74,300,x=300,rot=-2)
    return f
# ---- 2. the water comes back as a lake
LC=(520,1225);LR=(455,238)
def barrier(f,x,y,w):
    h=w*.2
    for dx in(-.36,.36):
        for wd,c in((26,(226,238,244)),(14,(70,70,74))):cv2.line(f,(int(x+dx*w),int(y-h*.2)),(int(x+dx*w),int(y+h*1.5)),c,wd,cv2.LINE_AA)
    x0,x1,y0,y1=int(x-w/2),int(x+w/2),int(y-h/2),int(y+h/2);x0=max(0,x0);x1=min(W,x1)
    f[y1:y1+10,x0:x1]*=.75;f[y0-7:y1+7,max(0,x0-7):x1+7]=LIP
    st=((XS[None,x0:x1]+YS[y0:y1])//34%2)[...,None];f[y0:y1,x0:x1]=(st*np.array([47,60,166],np.float32)+(1-st)*np.array([226,238,244],np.float32))*TEX[y0:y1,x0:x1]
def lakescene(t):
    f=bgC.copy();
    for (h,amp,c,sd,b_) in((905,(1,3,24,40),FAR,51,7),(965,(1,3,14,30),SAND2,52,7)):band(f,h-edge(XS,sd,amp)*.6,c,b_,sh=False)
    cv2.circle(f,(800,mix_i(760,700,P(t,73.6,79))),105,(226,238,244),-1,cv2.LINE_AA);cv2.circle(f,(800,mix_i(760,700,P(t,73.6,79))),98,(88,168,216),-1,cv2.LINE_AA)
    band(f,965-edge(XS,52,(1,3,14,30))*.6,SAND2,7,sh=False)
    base(f,'palms',170,1010,520);base(f,'palms',905,1015,480)
    band(f,985-edge(XS,53,(1,3,5,0)),SAND,8)
    g=back(P(t,73.78,74.5),1.25)
    if t>73.78:
        rx,ry=LR[0]*g,LR[1]*g;Y=YS-LC[1];X=XS[None]-LC[0]
        wob=1+.012*np.sin(np.arctan2(Y/ry,X/rx)*9+t*2.2)
        d=np.sqrt((X/rx)**2+(Y/ry)**2)/wob;px=ry
        l=np.clip((1+16/px-d)*px,0,1)[...,None];m=np.clip((1-d)*px,0,1)[...,None]
        sh=np.clip((1+44/px-d)*px/30,0,1)[...,None];f*=1-.25*sh;f*=1-l;f+=l*LIP;f*=1-m
        sp=(.84+.13*np.sin(X/36+Y/9+t*3.2)+.05*np.sin(X/13-Y/17-t*4))[...,None];f+=m*WATER*sp*TEX
        for k in range(5):  # rings from the drop
            u=P(t,73.78+k*.22,75.4+k*.34)
            if 0<u<1:
                o=f.copy();cv2.ellipse(o,LC,(int(rx*.95*u)+2,int(ry*.95*u)+2),0,0,360,(244,250,250),4,cv2.LINE_AA);a=.85*(1-u);f[:]=f*(1-a)+o*a
        # the shore path: 92 parts in gold, the rest still dashed
        q=.92*io(P(t,76.2,77.75));N_=100
        if t>75.9:
            for i in range(N_):
                a0=-math.pi/2+i/N_*2*math.pi;a1=a0+2*math.pi/N_*(.62 if i>=92 else 1.12);done=i/N_<q
                if not done and not(i>=92 or t<77.8):continue
                pt=lambda a,k_:(int(LC[0]+(rx+34)*math.cos(a)),int(LC[1]+(ry+34)*math.sin(a)))
                if done:cv2.line(f,pt(a0,0),pt(a1,0),(40,60,80),26,cv2.LINE_AA)
            for i in range(N_):
                a0=-math.pi/2+i/N_*2*math.pi;a1=a0+2*math.pi/N_*(.5 if i>=92 else 1.12);done=i/N_<q
                pt=lambda a:(int(LC[0]+(rx+34)*math.cos(a)),int(LC[1]+(ry+34)*math.sin(a)))
                if done:cv2.line(f,pt(a0),pt(a1),(74,183,232),17,cv2.LINE_AA)
                elif i>=92:cv2.line(f,pt(a0),pt(a1),(47,60,166),9,cv2.LINE_AA)
    for i,(x,y,w) in enumerate(((255,1535,250),(520,1575,270),(790,1535,250))):
        if t>74.95+i*.14:barrier(f,x,y+260*(1-pop(t,74.95+i*.14,.4,1.8)),w)
    if t>75.2:put(f,'roller',945,1452+2*math.sin(t*38),215*pop(t,75.2,.4,1.6),0,1,12)
    slip(f,'p2',t,73.82,74.8,350,rot=-1.5);slip(f,'p3',t,74.95,78.95,300,rot=1.2)
    if 76.2<t<77.75:number(f,int(92*io(P(t,76.2,77.75))),500,480,1.35)
    slip(f,'p4',t,77.75,78.95,490,rot=-1.4);slip(f,'p5',t,76.3,78.95,640,rot=1)
    return f
mix_i=lambda a,b,u:int(a+(b-a)*u)
def drop(f,x,y,s,t):
    th=np.linspace(0,2*math.pi,60)
    for k,c in((1.13,(226,238,244)),(1,(203,199,63))):
        r=s*k;pts=np.stack([x+r*.62*np.sin(th)*np.sin(th/2)**1.5,y-r*np.cos(th)*1.0],1);cv2.fillPoly(f,[pts.astype(np.int32)],c,cv2.LINE_AA)
    cv2.ellipse(f,(int(x-s*.2),int(y+s*.35)),(int(s*.09),int(s*.22)),20,0,360,(244,250,250),-1,cv2.LINE_AA)
def pan12(t):
    q=io(P(t,73.2,73.78));Y=int(q*H)
    if Y<=0:f=oasis(t)
    elif Y>=H:f=lakescene(t)
    else:
        f=np.empty((H,W,3),np.float32);f[:H-Y]=oasis(t)[Y:];f[H-Y:]=lakescene(t)[:Y]
        l=np.abs(YS-(H-Y)-edge(XS,55,(3,5,6,0))[None])<8;f=np.where(l[...,None],LIP,f)
    if 72.85<t<73.82:   # one last drop, falling with us
        g=P(t,72.85,73.2);x=mix(812,LC[0],io(P(t,73.2,73.78)));y=mix(1490,LC[1]-20,io(P(t,73.2,73.78)));drop(f,x,y,mix(12,74,out(g))*(1-.55*P(t,73.74,73.82)),t)
    return f
# ---- 3. trade no longer waits for a caravan
FW2=1250;FX2=690;FB=1190;GX=FX2-FW2/2+.128*FW2
GRID=[(208+(i%5)*146,1552-(i//5)*45) for i in range(37)]
BT=[83.5+.98*(i/37)**.9 for i in range(37)]
def trade(t):
    f=bgC*WARM
    cv2.circle(f,(230,560),150,(226,238,244),-1,cv2.LINE_AA);cv2.circle(f,(230,560),142,(120,190,232),-1,cv2.LINE_AA)
    band(f,1010-edge(XS+t*14,61,(1,3,26,60)),FAR,7,sh=False);band(f,1090-edge(XS+t*24,62,(1,3,18,40)),SAND2,7,sh=False)
    h=FW2*AR('factory');q=pop(t,79.9,.55,1.5)
    if q:put(f,'factory',FX2,FB-h/2+(1-q)*h,FW2,0,1,18)
    band(f,FB-10-edge(XS,63,(1,3,4,0)),SAND,9)
    if 80.0<t<82.1:   # the last camel walks into the gate
        for i,d in((1,.75),(0,0)):
            u=P(t,80.0+d*.6,81.6+d*.5);x=mix(-150,GX-6,u);a=1-P(u,.9,1)
            if 0<u<1:fr=int(t*8+i)%4;w=235;h_=w*AR('camel0');put(f,f'camr{fr}',x,FB-4-h_/2-3*abs(math.sin(t*8)),w,1.2*math.sin(t*6),a,8)
    n=0
    for i,((gx,gy),at) in enumerate(zip(GRID,BT)):
        if t<at:continue
        u=P(t,at,at+.42);n+=u>.9;x=mix(GX,gx,out(u));y=mix(FB-70,gy,u**1.6)-210*math.sin(math.pi*u)*(1-u*.4);put(f,'box',x,y,mix(70,140,u),(1-u)*50*(1 if i%2 else -1),1,7)
    slip(f,'q1',t,79.2,81.75,285,rot=-1.5);slip(f,'q2',t,80.0,81.85,440,rot=1.3)
    slip(f,'q3',t,81.95,86.4,300,rot=-1.2)
    if 83.5<t<84.95:number(f,n*10,500,470,1.3)
    slip(f,'q4',t,84.95,87.2,470,rot=1.3);slip(f,'q5',t,83.6,87.2,615,rot=-1)
    return f
# ---- 4. roads
_q=np.linspace(0,1,1400);_x=505+300*np.sin(-1.57+_q*7.6);_y=1530-840*_q
_l=np.concatenate([[0],np.cumsum(np.hypot(np.diff(_x),np.diff(_y)))]);_l/=_l[-1]
def rp(s):return np.interp(s,_l,_x),np.interp(s,_l,_y)
def poly(a,b,n=220):s=np.linspace(a,b,max(2,int(n*(b-a))+2));return np.stack(rp(s),1).astype(np.int32)
def roads(t):
    f=bgC*np.array([.70,.84,.95],np.float32)
    for y,c,sd in((800,(.97,.97,.97),81),(1190,(.93,.94,.95),82),(1590,(.88,.90,.92),83)):band(f,y-edge(XS+(t-86)*6,sd,(1,4,22,46)),(np.array([165,204,232])*c).tolist(),6,sh=False)
    for x,y,w in((985,850,430),(70,1190,400),(1000,1600,470)):put(f,'palms',x,y-w*AR('palms')/2,w,0,1,10)
    a=.4*io(P(t,86.75,88.5));b=.4+.6*io(P(t,89.35,90.6))
    if b>.401:
        p=poly(.4,b);cv2.polylines(f,[p],False,(226,238,244),104,cv2.LINE_AA);cv2.polylines(f,[p],False,(96,140,178),88,cv2.LINE_AA)
        for s in np.arange(.405,b,.0125):
            x,y=rp(s+((t*.02)%.0125));x2,y2=rp(s+.004+((t*.02)%.0125));n=np.array([-(y2-y),x2-x]);n=n/max(1e-3,np.hypot(*n))*30;cv2.line(f,(int(x-n[0]),int(y-n[1])),(int(x+n[0]),int(y+n[1])),(70,106,142),5,cv2.LINE_AA)
    if a>.002:
        p=poly(0,a);cv2.polylines(f,[p+[4,10]],False,(60,90,120),112,cv2.LINE_AA);cv2.polylines(f,[p],False,(226,238,244),112,cv2.LINE_AA);cv2.polylines(f,[p],False,(58,52,48),94,cv2.LINE_AA)
        for s in np.arange(.006,a-.006,.022):cv2.polylines(f,[poly(s,s+.011,900)],False,(74,183,232),8,cv2.LINE_AA)
    s=a if t<89.35 else min(b,.4+.07*sm(P(t,89.35,91.5)));x,y=rp(max(.004,s));x2,_=rp(min(1,s+.01));put(f,'roller',x,y-70+2*math.sin(t*40),250,0,1,16)
    slip(f,'r1',t,87.15,91.45,285,rot=-1.3)
    slip(f,'r2',t,87.75,91.45,430,x=500,rot=1.3);slip(f,'r3',t,89.45,91.45,575,x=500,rot=-1.2)
    return f
# ---- 5. what stayed, turned over
TX=(890,540,190)
def tile(k,new):
    w,h=318,640;c=np.zeros((h,w,3),np.float32);c[:]=cv2.resize(bgC if not new else bgC*WARM,(w,h));big=np.zeros((H,W,3),np.float32);big[:h,:w]=c;msk=np.zeros((H,W),np.float32);msk[:h,:w]=1
    P_=lambda n,x,y,w_,r=0:put(big,n,x,y,w_,r,1,8,msk)
    def gr(y,col=SAND):big[y:h,:w]=np.array(col,np.float32)*TEX[y:h,:w];big[y-5:y+4,:w]=LIP
    if not new:
        if k==0:P_('girba',150,330,270)
        if k==1:gr(470);P_('fort',159,470-300*AR('fort')/2+12,300)
        if k==2:gr(470);P_('camel0',159,470-290*AR('camel0')/2+6,290)
    else:
        if k==0:
            P_('palms',159,300,420);gr(395)
            cv2.ellipse(big,(159,500),(140,72),0,0,360,LIP.tolist(),-1,cv2.LINE_AA);cv2.ellipse(big,(159,500),(130,63),0,0,360,WATER.tolist(),-1,cv2.LINE_AA)
            for r in(40,80):cv2.ellipse(big,(159,500),(r,r//2),0,0,360,(244,250,250),3,cv2.LINE_AA)
        if k==1:P_('palms',250,250,360);P_('fort',118,372-250*AR('fort')/2,250);gr(352);P_('shops',205,500-330*AR('shops')/2,330)
        if k==2:gr(440);cv2.line(big,(0,452),(w,452),(60,60,60),7);P_('train',40,440-640*AR('train')/2+8,640)
    o=big[:h,:w];b=np.ones((h+28,w+28,3),np.float32)*LIP;b[14:-14,14:-14]=o;return np.dstack([b,np.full(b.shape[:2],255,np.float32)])
TL={}
def still(t):
    if not TL:
        for k in range(3):
            for n in(0,1):F.I[f'tl{k}{n}']=[tile(k,n)];TL[k,n]=1
    f=bgT.copy()
    for k,(x,at,fl) in enumerate(zip(TX,(91.8,92.5,93.3),(95.2,95.65,96.15))):
        if t<at:continue
        q=back(P(t,at,at+.32),1.7);v=P(t,fl,fl+.42);c=math.cos(math.pi*io(v));w=max(4,346*abs(c));n=int(c<0)
        im=F.I[f'tl{k}{n}'][0];hh=im.shape[0]*(1+.05*math.sin(math.pi*v));y=mix(1100,1020,q)+8*math.sin(t*1.6+k)
        s=cv2.resize(im,(int(w),int(hh)),interpolation=cv2.INTER_AREA)
        F.I['_t']=[s*np.array([1,1,1,1],np.float32)*(1 if v in(0,1) else np.array([.8+.2*abs(c)]*3+[1],np.float32))];put(f,'_t',x,y,w,(3,-1.5,2.2)[k]*(1 if n==0 else -.8)+8*(1-q),min(1,q*1.5),22)
    slip(f,'u1',t,91.85,99,285,rot=-1.3);slip(f,'u2',t,94.05,95.95,450,rot=1.3);slip(f,'u3',t,96.1,99,450,rot=-1.5)
    return f
def new(t):
    if t<79.0:f=pan12(t)
    elif t<79.95:
        x=mix(-700,1900,P(t,79.0,79.95));e=x+40*np.sin(YS/140+2)+edge(XS,71,(2,4,8,0))[:,None][np.minimum(np.arange(H)//2,W-1)]
        a,b=pan12(t),trade(t);m=np.clip(e-XS[None],0,1)[...,None];f=a*(1-m)+b*m;f=np.where((np.abs(e-XS[None])<8)[...,None],LIP,f)
        w=1250;put(f,f'camr{int(t*7)%4}',x-60,1560-w*AR('camel0')/2+60-10*abs(math.sin(t*11)),w,1.5*math.sin(t*6),1,34)
    elif t<86.3:f=trade(t)
    elif t<87.2:
        x=mix(-900,2000,P(t,86.3,87.2));e=x-80+0*YS;a,b=trade(t),roads(t);m=np.clip(e-XS[None],0,1)[...,None];f=a*(1-m)+b*m;f=np.where((np.abs(e-XS[None])<8)[...,None],LIP,f)
        w=1500;put(f,'roller',x,1500-w*AR('roller')/2+5*math.sin(t*45),w,0,1,34)
    elif t<91.5:f=roads(t)
    elif t<92.05:f=lipmask(roads(t),still(t),mix(H+60,-60,io(P(t,91.5,92.05)))-edge(XS,72,(3,8,20,10)))
    else:f=still(t)
    v=P(t,97.55,98.2)
    if v>0:
        d=int(io(v)*(H+90));g=np.zeros_like(f);g[:max(0,H-d)]=f[d:] if d<H else 0
        eld=scene_bot(max(61.96,t-OFF));e=H-d+edge(XS,73,(3,8,14,0));f=lipmask(g,eld,e)
    return f
def scene2(t):
    if t<T0:f=F.scene_top(t) if t<52.8 else scene_bot(t);return wag(f,t)
    if t<98.25:return wag(new(t),t)
    if t>=69.05+OFF:return I['end'][0][...,:3].copy()
    return scene_bot(t-OFF)
FAST2=[(a,b,k) for a,b,k in FAST if a<61]+[(61.4,62.5,6),(64.45,65.8,3),(66.7,67.2,3),(72.2,72.8,3),(73.15,73.85,5),(79.0,80.0,5),(80.0,80.4,3),(83.7,85.8,3),(86.25,87.25,5),(91.5,92.1,3),(95.2,96.6,4),(97.55,98.3,4),(68.55+OFF,69.1+OFF,3)]
def frame2(i):
    t=i/FPS;n=max([1]+[k for a,b,k in FAST2 if a<=t<=b])
    f=sum(scene2(t+k/n*.5/FPS) for k in range(n))/n
    if t<END2:
        f=f*VIG;ui=I['ui'][0];a=P(t,2,2.3);b=f*(1-ui[...,3:]/255)+ui[...,:3]
        f[134:210]=b[134:210];f[:134]=f[:134]*(1-a)+b[:134]*a
    cv2.imwrite(f'{S}/bur/fr2/{i:05d}.jpg',np.clip(f,0,255).astype(np.uint8),[1,95])
if __name__=='__main__':
    os.makedirs(S+'/bur/fr2',exist_ok=True)
    if sys.argv[1]=='r':ids=range(int(round(float(sys.argv[2])*FPS)),int(round(float(sys.argv[3])*FPS)))
    else:ids=[int(float(x)*FPS+.001) for x in sys.argv[1:]]
    with Pool(2) as p:p.map(frame2,ids,chunksize=4)
