import film as F,film2 as G
from film2 import *
sp=lambda f,k,x,y,r=0,s=1,mx=800:put(f,'t_'+k,x,y,min(mx,I['t_'+k][0].shape[1])*s,r,1,16)
def fin(f,n,dark=0):
    f=f*VIG;ui=np.roll(I['ui'][0],134,0);f=f*(1-ui[...,3:]/255)+ui[...,:3];cv2.imwrite(f'st/{n}.png',np.clip(f,0,255).astype(np.uint8))
def glow(f,x,y,r):
    o=f.copy();cv2.circle(o,(int(x),int(y)),r*2,(70,150,240),-1,cv2.LINE_AA);f+=cv2.GaussianBlur(o-f,(0,0),16)*.6;cv2.ellipse(f,(int(x),int(y)),(8,17),0,0,360,(150,225,255),-1,cv2.LINE_AA)
def s1():
    f=bgT*.62;w=1010;b=1150;fy=b-w*AR('fort')/2+30
    put(f,'moon',835,745,120,0,1,6) if 'moon' in I else None
    base(f,'palms',90,b,760);base(f,'palms',1000,b,700);put(f,'fort',540,fy,w,0,1,22)
    f*=np.array([.86,.72,.60],np.float32)
    for sx_,sy_ in((.094,.226),(.147,.222),(.885,.22),(.931,.222),(.414,.434),(.574,.434)):glow(f,540+(sx_-.5)*w,fy+(sy_-.5)*w*AR('fort'),26)
    top=f[:1160].copy();e=1160+6*np.sin(XS/38)+edge(XS,91,(2,3,3,0));d=YS-e[None]
    ref=np.zeros_like(f);n=H-1160;src=top[::-1][:n];ref[1160:1160+len(src)]=src
    for y in range(1160,H):ref[y]=np.roll(ref[y],int(7*math.sin(y/13)+4*math.sin(y/5)),0)
    dep=np.clip((YS-1160)/760,0,1)[...,None];water=WATER*np.array([.62,.60,.70],np.float32)*(.86+.12*np.sin(XS[None]/34+YS/10))[...,None]*TEX
    wt=ref*(.62-.45*dep)+water*(.42+.4*dep);m=np.clip(d,0,1)[...,None];f[:]=f*(1-m)+wt*m
    l=(np.abs(d-5)<6)[...,None];f[:]=np.where(l,np.array([238,246,244],np.float32),f)
    sp(f,'s12',540,562,1.2);sp(f,'s11',540,392,-1.4);sp(f,'s14',540,1475,-1.5);sp(f,'s13',540,1318,1.4);fin(f,'1')
def s2():
    f=bgC.copy();x,y,r=540,900,300
    for i in range(24):
        an=i/24*2*math.pi;r0=r*1.1;r1=r*(1.34 if i%2 else 1.22);cv2.line(f,(int(x+r0*math.cos(an)),int(y+r0*math.sin(an))),(int(x+r1*math.cos(an)),int(y+r1*math.sin(an))),(96,170,214),14,cv2.LINE_AA)
    cv2.circle(f,(x,y),r+12,(226,238,244),-1,cv2.LINE_AA);cv2.circle(f,(x,y),r,(88,168,216),-1,cv2.LINE_AA)
    band(f,1080-edge(XS,1,(1,3,26,60)),FAR,8);band(f,1170-edge(XS,2,(1,3,20,50)),SAND2,8)
    base(f,'palms',120,1230,720);base(f,'palms',1010,1235,560)
    band(f,1225-edge(XS,5,(2,4,6,0)),SAND,10)
    base(f,'camel2',905,1330,360);base(f,'camel1',470,1345,720,sh=26)
    for i,(y_,c) in enumerate(((1660,EARTH[0]),(1800,EARTH[1]))):band(f,y_-edge(XS,11+i,(2,6,20,24)),c,8)
    sp(f,'s22',540,612,1.2);sp(f,'s21',540,388,-1.4);sp(f,'s23',560,1446,-1.3);sp(f,'s24',430,1606,1.4);fin(f,'2')
def s3():
    f=bgC*np.array([.80,.90,1.0],np.float32)
    band(f,1080-edge(XS,1,(1,3,26,60)),FAR,8);band(f,1180-edge(XS,2,(1,3,20,50)),SAND2,8)
    P_=lambda x:850+60*(1-((x-540)/540)**2)
    pts=np.array([[x,P_(x)] for x in range(-10,1100,10)],np.int32);cv2.polylines(f,[pts+[3,7]],False,(120,150,170),9,cv2.LINE_AA);cv2.polylines(f,[pts],False,(70,96,126),9,cv2.LINE_AA)
    for i,(x,r) in enumerate(((100,-5),(292,3),(792,4),(982,-4))):
        w,h=168,214;im=np.ones((h,w,4),np.float32)*255;im[...,:3]=LIP;im[10:-10,10:-10,:3]=cv2.resize(bgC,(w-20,h-20));F.I['_t']=[im];y=P_(x)+h/2-8;put(f,'_t',x,y,w,r,1,16);put(f,'t_q',x,y+4,92,r,1,0)
        cv2.rectangle(f,(int(x-11),int(P_(x)-20)),(int(x+11),int(P_(x)+30)),(74,183,232),-1);cv2.rectangle(f,(int(x-11),int(P_(x)-20)),(int(x+11),int(P_(x)+30)),(40,90,130),2,cv2.LINE_AA)
    w=590;put(f,'elder',500,1400-w*AR('elder')/2+0,w,0,1,24)
    band(f,1345-edge(XS,5,(2,4,8,0)),SAND,10);band(f,1700-edge(XS,11,(2,6,20,24)),EARTH[0],8)
    sp(f,'s32',540,452,-1.3);sp(f,'s33',540,636,1.2);sp(f,'s34',540,772,-1);sp(f,'s35',540,1450,1);sp(f,'s36',540,1552,-1.2);fin(f,'3')
def s4():
    f=bgT.copy();w,h=330,276
    def tl(k,new):
        big=np.zeros((H,W,3),np.float32);big[:h,:w]=cv2.resize(bgC if not new else bgC*WARM,(w,h));mk=np.zeros((H,W),np.float32);mk[:h,:w]=1
        Q=lambda n,x,y,w_:put(big,n,x,y,w_,0,1,8,mk)
        def gr(y):big[y:h,:w]=np.array(SAND,np.float32)*TEX[y:h,:w];big[y-5:y+4,:w]=LIP
        if not new:
            if k==0:Q('girba',165,120,128)
            if k==1:gr(212);Q('fort',165,212-300*AR('fort')/2+12,300)
            if k==2:gr(230);Q('camel0',165,230-255*AR('camel0')/2+5,255)
        else:
            if k==0:
                Q('palms',165,86,330);gr(150);cv2.ellipse(big,(165,207),(142,46),0,0,360,LIP.tolist(),-1,cv2.LINE_AA);cv2.ellipse(big,(165,207),(132,38),0,0,360,WATER.tolist(),-1,cv2.LINE_AA)
                for r in(34,72):cv2.ellipse(big,(165,207),(r,r//3),0,0,360,(244,250,250),3,cv2.LINE_AA)
            if k==1:Q('palms',250,86,270);Q('fort',100,150-190*AR('fort')/2,190);gr(136);Q('shops',185,242-300*AR('shops')/2,300)
            if k==2:gr(205);cv2.line(big,(0,216),(w,216),(60,60,60),6);Q('train',70,206-560*AR('train')/2+6,560)
        b=np.ones((h+28,w+28,3),np.float32)*LIP;b[14:-14,14:-14]=big[:h,:w];return np.dstack([b,np.full(b.shape[:2],255,np.float32)])
    sp(f,'s42',818,480,1.5);sp(f,'s43',262,480,-1.5)
    for k,y in enumerate((658,966,1274)):
        for new,x in((0,818),(1,262)):
            F.I['_t']=[tl(k,new)];put(f,'_t',x,y,w+28,(1.6,-1.2,1.1)[k]*(1 if new else -1),1,20)
        cv2.arrowedLine(f,(592,y+62),(488,y+62),(226,238,244),17,cv2.LINE_AA,tipLength=.36);cv2.arrowedLine(f,(588,y+62),(492,y+62),(74,183,232),9,cv2.LINE_AA,tipLength=.36)
        sp(f,('s44','s45','s46')[k],540,y-20,(-3,2,-2)[k]);sp(f,('s47','s48','s49')[k],262,y+140,1)
    sp(f,'s41',540,376,-1.2);sp(f,'s4a',540,1548,1.2);fin(f,'4')
if __name__=='__main__':
    s1();s2();s3();s4()
    a=[cv2.resize(cv2.imread(f'st/{i}.png'),(495,880),interpolation=cv2.INTER_AREA) for i in(1,2,3,4)];cv2.imwrite('st/all.jpg',np.hstack(a))
