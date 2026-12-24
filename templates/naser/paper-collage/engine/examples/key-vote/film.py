import sys;sys.path[:0]=['/tmp/claude-0/-home-claude-factory-media/708f0b76-9cc3-5708-84b5-6d928ef327fc/scratchpad/gh/templates/naser/paper-collage/engine','/tmp/claude-0/-home-claude-factory-media/708f0b76-9cc3-5708-84b5-6d928ef327fc/scratchpad/mdr/v5/paper','/tmp/claude-0/-home-claude-factory-media/708f0b76-9cc3-5708-84b5-6d928ef327fc/scratchpad/key']
S='/tmp/claude-0/-home-claude-factory-media/708f0b76-9cc3-5708-84b5-6d928ef327fc/scratchpad'
from collage_engine import *
from madar_paper import *
import json,os
PJ=S+'/key/p';ARG=sys.argv[1:]
if 'cards' in ARG:
    from cards import make
    make(PJ,{'a1':('s','مفتاح واحد',66),'a2':('g','يفتح باب ولاية واحدة',104),'b1':('g','<b>٦٣</b>&nbsp;بابًا',140),'b2':('s','وكل بابٍ ولاية',62),'b3':('r','أوقف الفيديو على باب ولايتك!',74),
    'c1':('t','عبري',150),'c1k':('k','الجولة الأولى',46),'c2':('t','البُريمي',150),'c2k':('k','الجولة الثانية',46),'c3':('s','فازتا سابقًا، فلا تدخلان المنافسة',46),
    'd1':('s','وراء كل بابٍ حلقة عن ولاية',58),'d2':('t','كيف كانت الولاية؟',108),'d3':('g','وماذا يحدث فيها الآن؟',100),'e1':('s','والمفتاح الآن',62),'e2':('g','بيدك أنت',160),'lz':('g','تعال أورّيك',140),
    'f1':('s','اكتب اسم ولايتك',62),'f2':('t','في التعليقات',122),'f3':('s','كل صوتٍ',62),'f4':('t','يدفع الباب',122),'f5':('s','الولاية الأكثر أصواتًا',60),'f6':('g','حلقتها <b>الخميس ٣١ ديسمبر</b>',88),'f7':('k','صوت واحد لكل حساب',42),'f8':('k','تُحتسب الأصوات من تعليقات إنستغرام فقط',38),
    'qm':('k','؟',96),'s1':('s','ولايتي!',50),'s2':('g','صوتي لولايتي',42),'s3':('t','هذه ولايتي',42),'g1':('r','آخر موعد',120),'g2':('s','الساعة <b>١١:٥٩</b> مساءً بتوقيت عُمان',50),
    'h1':('s','أرسله لأهل ولايتك',62),'h2':('r','قبل أن تسبقكم ولاية أخرى',90),'y':('k','ولايتكم',56),'o':('k','ولاية أخرى',56),'i1':('s','تابعنا لتعرف',62),'i2':('g','أيّ بابٍ سيُفتح',130)},series='يوم الولاية')
    import shutil;shutil.copy(S+'/bur/cut/end.png',PJ+'/cut/end.png')
    from playwright.sync_api import sync_playwright
    F='file://'+S+'/gh/templates/naser/paper-collage/engine/fonts'
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport={'width':760,'height':900})
        for d,n in ((25,'الجمعة'),(26,'السبت'),(27,'الأحد'),(28,'الاثنين')):
            x=''.join('٠١٢٣٤٥٦٧٨٩'[int(c)] for c in str(d))
            open(PJ+'/_c.html','w').write(f"<meta charset=utf-8><style>@font-face{{font-family:C;src:url({F}/cairo-900.woff2)}}@font-face{{font-family:T;src:url({F}/tajawal-700.woff2)}}body{{margin:0;background:transparent}}.p{{margin:20px;width:640px;height:760px;background:#F6EFE0;border:12px solid #fff;box-sizing:border-box;text-align:center;direction:rtl;color:#17302E}}.h{{background:#A63C2F;color:#fff;font:700 62px/130px T}}.n{{font:900 340px/400px C;color:{'#A63C2F' if d==28 else '#17302E'}}}.d{{font:900 92px/150px C}}</style><div class=p><div class=h>ديسمبر ٢٠٢٦</div><div class=n>{x}</div><div class=d>{n}</div></div>")
            g.goto('file://'+PJ+'/_c.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(150);g.locator('.p').screenshot(path=f'{PJ}/cut/cal{d}.png',omit_background=True)
        b.close()
    pl=np.zeros((420,560,4),np.uint8)
    for pts,c in (([(20,60),(540,200),(250,250)],(250,250,250,255)),([(20,60),(250,250),(170,300)],(188,200,208,255)),([(170,300),(250,250),(230,370)],(150,164,172,255)),([(250,250),(540,200),(230,370)],(226,233,238,255))):cv2.fillPoly(pl,[np.array(pts)],c,cv2.LINE_AA)
    m=cv2.dilate(pl[...,3],np.ones((13,13),np.uint8));o=np.dstack([np.full((420,560,3),255,np.uint8),m]);a=pl[...,3:]/255.;o[...,:3]=o[...,:3]*(1-a)+pl[...,:3]*a;cv2.imwrite(PJ+'/cut/plane.png',o)
init(PJ);load_madar(S+'/mdr/v5/paper/parts.json')
DI=json.load(open(PJ+'/doors.json'));POS=json.load(open(PJ+'/pos.json'));NM=[p[0] for p in POS]
PY=PX=300
def lv(p):a=cv2.imread(PJ+p);return [a,cv2.resize(a,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)]
WL=lv('/wall.png');WN=lv('/wall_nl.png');LOCK=cv2.imread(PJ+'/lock.jpg').astype(np.float32)
WW,WH=2520,4500;IB,BU=NM.index('عبري'),NM.index('البريمي')
def hx(c):return np.array([int(c[i:i+2],16) for i in(4,2,0)],np.float32)
def tint(k,c):
    for p in('_frame','_L','_R'):
        a=I[k+p][0];al=np.maximum(a[...,3:],1)/255;l=(a[...,:3]/al).mean(2,keepdims=True)/255;o=np.clip(hx(c)*(.18+1.35*l)+380*np.clip(l-.8,0,1),0,255);w=(l>.93);o=np.where(w,a[...,:3]/al,o);I[f'{k}{p}_{c}']=[np.dstack([o*al,a[...,3]]).astype(np.float32)]
for k,c in(('doorB','6E95BF'),('doorA','E0A63F'),('doorA','2F8C84'),('doorB','C9805F')):tint(k,c)
def wallcam(cx,cy,z,nl=0):
    l=1 if z<.75 else 0;im=(WN if nl else WL)[l];k=z*(2**l);M=np.float32([[k,0,540-(cx+PX)*z],[0,k,960-(cy+PY)*z]])
    return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR if z>.5 or l else cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT).astype(np.float32)
def aff(f,im,M,sh=12,a=1):
    o=cv2.warpAffine(im,np.float32(M),(W,H),flags=cv2.INTER_LINEAR)
    if sh:
        c=cv2.resize(o[...,3],(270,480));c=cv2.GaussianBlur(np.roll(c,int(sh/4)+1,0),(0,0),max(1,sh/5));f*=(1-.42*a*cv2.resize(c,(W,H))/255)[...,None]
    f*=1-o[...,3:]/255*a;f+=o[...,:3]*a
def ML(ax,ay,x,y,sx,sy,ang):
    r=math.radians(ang);c,s=math.cos(r),math.sin(r);A=np.array([[c*sx,-s*sy],[s*sx,c*sy]]);t=np.array([x,y])-A@np.array([ax,ay]);return np.hstack([A,t[:,None]])
KEY=I['key'][0];KY=391
def key(f,x,y,ang,s,roll=1,cut=0,sh=16,a=1,ax=None):
    """المفتاح: النقطة (cut على محوره) تقع عند (x,y). ang=0 أسنانه لليسار. roll لفّه حول محوره."""
    im=KEY
    if cut>0:im=KEY.copy();im[:,:int(cut)]=0
    if abs(roll)<.12:roll=.12 if roll>=0 else -.12
    aff(f,im,ML(cut if ax is None else ax,KY,x,y,s,s*roll,ang),sh,a)
def hand(f,x,y,s,ang,sh=20):aff(f,I['hand'][0],ML(67,220,x,y,s,s,ang),sh)
def rays(f,x,y,a,t,n=14,r=1500,col=(150,222,255)):
    if a<=0:return
    dx=XS[None]-x;dy=YS-y;d=np.hypot(dx,dy);th=np.arctan2(dy,dx);g=(np.clip(np.sin(th*n+t*.8)*.6+np.sin(th*(n*2+1)-t*1.3)*.5,0,1)*.55+.45)*np.clip(1-d/r,0,1)**1.4*a;g=np.clip(g,0,1)[...,None];f*=1-g;f+=np.array(col,np.float32)*g
def flash(f,a):
    if a>0:f*=1-a;f+=np.array([196,236,252],np.float32)*a
def grad(c0,c1,y0=0,y1=1920):
    u=np.clip((YS-y0)/(y1-y0),0,1)[...,None];return ((hx(c0)*(1-u)+hx(c1)*u)*np.ones((1,W,1),np.float32)*G['TEX']).astype(np.float32)
def door(f,k,x,y,w,op=0,inn=None,c=None,rot=0,sh=26,li=1):
    """باب بمصراعين. op من 0 إلى 1، inn صورة ما وراءه (إطار كامل) أو None فيملؤه الضوء."""
    d=DI[k];s=w/d['w'];ww,hh=int(w),int(d['h']*s);n=lambda p:I[k+p+('_'+c if c else '')][0]
    x0,y0,x1,y1,m=[int(round(d[q]*s)) for q in('x0','y0','x1','y1','m')];dw,dh=x1-x0,y1-y0;cv=np.zeros((hh,ww,4),np.float32)
    if op>0:
        if inn is None:
            u=np.linspace(-1,1,dw,dtype=np.float32)[None];v=np.linspace(-1,1,dh,dtype=np.float32)[:,None];q=np.clip(1.25-.5*np.hypot(u,v*.7),0,1)[...,None];cv[y0:y1,x0:x1,:3]=np.array([150,222,255],np.float32)*q
        else:
            z=max(dw/W,dh/H);M=np.float32([[z,0,dw/2-W/2*z],[0,z,dh/2-H/2*z]]);cv[y0:y1,x0:x1,:3]=cv2.warpAffine(inn,M,(dw,dh),flags=cv2.INTER_AREA if z<.6 else cv2.INTER_LINEAR)
        cv[y0:y1,x0:x1,3]=255
    th=math.radians(80*op);cs,sn=math.cos(th),math.sin(th);e=.16*sn
    for p,xa,xb,left in(('_L',x0,m,1),('_R',m,x1,0)):
        im=n(p);lh,lw=im.shape[:2];L=(xb-xa);r=max(3,L*cs);h0=y1-y0
        if left:dst=[(xa,y0),(xa+r,y0+h0*e/2),(xa+r,y1-h0*e/2),(xa,y1)]
        else:dst=[(xb-r,y0+h0*e/2),(xb,y0),(xb,y1),(xb-r,y1-h0*e/2)]
        MM=cv2.getPerspectiveTransform(np.float32([(0,0),(lw,0),(lw,lh),(0,lh)]),np.float32(dst));o=cv2.warpPerspective(im,MM,(ww,hh),flags=cv2.INTER_LINEAR if s>.5 else cv2.INTER_AREA);o[...,:3]*=1-.45*sn;a=o[...,3:]/255;cv=cv*(1-a)+o
    fr=cv2.resize(n('_frame'),(ww,hh),interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_LINEAR);a=fr[...,3:]/255;cv=cv*(1-a)+fr
    aff(f,cv,ML(ww/2,hh/2,x,y,1,1,rot),sh)
    return s
# ---------- المشاهد
def shake(t,a,d=.45,k=26):
    u=(t-a)/d
    if not 0<u<1:return 0,0
    e=(1-u)**2*k;return e*math.sin(t*95),e*math.cos(t*83)
def s1(t):
    # القفل: المفتاح يدخل ويدور، الباب ينفرج ثم يُصفق
    op=io(P(t,1.75,2.75))*(1-P(t,3.12,3.26)**2);gap=230*op;z=mix(1.2,1.07,out(P(t,0,1.6)))+.05*op;sx,sy=shake(t,1.42,.35,18);s2=shake(t,3.24,.4,40);sx+=s2[0];sy+=s2[1]
    f=np.empty((H,W,3),np.float32);f[:]=np.array([120,205,250],np.float32);
    if op>0:rays(f,540,900,.9,t*2,16,1700,(215,244,255))
    for left in(1,0):
        im=np.dstack([LOCK,np.full((H,W),255,np.float32)]);im[:,540:]=0 if left else im[:,540:]
        if not left:im[:,:540]=0
        k=1-.16*op;M=np.array([[z*k,0,(540-gap+sx)-540*z*k if left else (540+gap+sx)-540*z*k],[0,z,948-948*z+sy]]);aff(f,im,M,18 if op>0 else 0)
    li=P(t,1.35,1.6)*(1-P(t,3.1,3.25));glow(f,540+sx,940+sy,420,.75*li)
    kin=io(P(t,.1,.62));cut=mix(0,620,P(kin,.42,1));back_=mix(430,0,P(kin,0,.42));roll=math.cos(math.pi*io(P(t,.85,1.42)));fall=P(t,1.75,2.4);ks=.45
    if fall<1:
        ang=51+70*fall;r=math.radians(ang);kx,ky=544+sx+math.cos(r)*back_,935+sy+math.sin(r)*back_+1500*fall**2;hs=io(P(t,.92,1.4))
        key(f,kx,ky,ang,ks,roll,cut,24);bx=(1830-cut)*ks
        if hs<1:hand(f,kx+math.cos(r)*bx+800*hs,ky+math.sin(r)*bx+800*hs,.5,12)
    slip(f,'a1',t,-.3,3.2,330,rot=-1.4);slip(f,'a2',t,.5,3.2,490,rot=1.2)
    return f
def grid(l,cx,cy,z):   # إضاءة الأبواب 9×7 بإحداثيات الجدار نفسها، ثم تقريب الكاميرا
    u=np.abs(np.linspace(-1,1,108))[None];v=np.linspace(0,1,150)[:,None];c=np.clip((.70-u)/.10,0,1)*np.clip((.86-v)/.05,0,1)*np.clip(v/.05,0,1)
    m=np.kron(np.asarray(l,np.float32),c.astype(np.float32));k=z/.3;return cv2.warpAffine(m,np.float32([[k,0,540-cx*z],[0,k,960-cy*z]]),(W,H),flags=cv2.INTER_LINEAR)
def sweepcam(t):
    K=[(3.42,1260,2290,3.0),(4.45,1260,2290,.403,'out'),(6.75,1260,2290,.411,'li'),(7.3,2016,1000,.85,'io'),(7.42,2016,1010,.85,'li'),(8.25,2016,3980,.85,'li'),(8.4,2016,3990,.85,'li'),(8.56,1296,3990,.85,'sm'),(8.64,1296,3985,.85,'li'),(9.44,1296,1010,.85,'li'),(9.58,1296,1000,.85,'li'),(9.74,576,1000,.85,'sm'),(9.82,576,1010,.85,'li'),(10.62,576,3985,.85,'li'),(10.75,576,3990,.85,'li')]
    return cam(t,K)
CI=(POS[IB][3],POS[IB][4]);CB=(POS[BU][3],POS[BU][4])
def sc_ibri(t):
    f=grad('E9853F','F7D08A',0,1350);cv2.circle(f,(560,760),250,(120,214,255),-1,cv2.LINE_AA);stand(f,'mountain',620,1290,1500);band(f,1260-edge(XS+t*60,5,(2,4,8,8)),SAND2);f[1420:1560]*=.45
    for x in range(-200,1300,220):
        a=int((x-t*900)%1500)-200;cv2.rectangle(f,(a,1484),(a+110,1496),(215,235,245),-1)
    stand(f,'truck',mix(1750,-250,P(t,11.4,12.9)),1500,1750);band(f,1600-edge(XS+t*300,9,(2,5,12,16)),SAND);return f
def sc_bur(t):
    f=G['bgT'].copy();put(f,'moon',250,800,250,0,1,16);stand(f,'palms',800,1300,900);stand(f,'fort',430,1335,900);band(f,1290-edge(XS+t*8,5,(2,4,8,8)),SAND2)
    y=1420;m=np.clip(1-np.abs(YS-y-np.sin(XS/60+t*5)*5)/44,0,1)[...,None];m=np.clip(m*6,0,1);f*=1-m;f+=m*WATER*(.88+.12*np.sin((XS+t*300)/40))[None,:,None]
    for j,(o,w) in enumerate([(0,400),(430,370)]):stand(f,f'camel{int(t*6+j*2)%4}',1180+o-(t-12.7)*205,1595+j*6+5*math.sin(t*9+j),w)
    band(f,1570-edge(XS+t*120,9,(2,5,12,16)),SAND);return f
def sc_now(t):
    f=grad('F3D79A','F7E7C2',0,1300);cv2.circle(f,(830,640),120,(96,184,240),-1,cv2.LINE_AA);stand(f,'factory',800,1290,760);stand(f,'palms',160,1300,560);stand(f,'shops',300,1330,640);band(f,1290-edge(XS,8,(2,4,8,8)),SAND2)
    cv2.rectangle(f,(0,1478),(W,1488),(70,74,80),-1);[cv2.rectangle(f,(int((x-t*200)%1240)-80,1486),(int((x-t*200)%1240)-40,1506),(60,78,98),-1) for x in range(0,1240,62)]
    tx=mix(-1300,3300,P(t,16.62,17.85))
    if tx<2700:stand(f,'train',tx,1492,2100)
    band(f,1530-edge(XS,9,(2,5,12,16)),SAND);stand(f,'family',330,1800,330);return f
def s3(t):
    # عبري ثم البريمي داخل الجدار
    a=io(P(t,10.75,11.35));b=io(P(t,12.66,12.98));zi=2.75
    if t<12.66:cx,cy,z=mix(576,CI[0],a),mix(3990,CI[1]-20,a),math.exp(mix(math.log(.85),math.log(zi),a))+.06*P(t,11.3,12.66)
    else:cx,cy,z=mix(CI[0],CB[0],b),mix(CI[1]-20,CB[1]-20,b),zi+.06-.5*math.sin(math.pi*b)
    n=P(t,10.85,11.2);f=wallcam(cx,cy,z,1) if n>=1 else (wallcam(cx,cy,z) if n<=0 else wallcam(cx,cy,z)*(1-n)+wallcam(cx,cy,z,1)*n);X=lambda c:(540+(c[0]-cx)*z,960+(c[1]-cy)*z)
    if t>11.15:
        q=P(t,11.15,11.4);f*=1-.55*q
        for i,k,c,op,sc in((IB,'doorB','6E95BF',back(P(t,11.42,11.95),1.2),sc_ibri),(BU,'doorA','E0A63F',back(P(t,12.9,13.35),1.2),sc_bur)):
            x,y=X((POS[i][3],POS[i][4]))
            if -500<x<1580 and -900<y<2800:
                op=max(0,min(1.05,op));
                if op>0:rays(f,x,y,.5*op,t,12,1100)
                door(f,k,x,y,POS[i][5]*z*(1 if k=='doorA' else 1),op,sc(t) if op>0 else None,c)
    slip(f,'c1k',t,11.75,12.68,252,rot=-1.2);slip(f,'c1',t,11.98,12.68,472,rot=1.2);slip(f,'c2k',t,12.8,14.0,252,rot=1.2);slip(f,'c2',t,12.9,14.0,472,rot=-1.2)
    return f
def zoomf(f,z,cy=960):return cv2.warpAffine(f,np.float32([[z,0,540-540*z],[0,z,cy-cy*z]]),(W,H),borderMode=cv2.BORDER_REFLECT)
def s4(t):
    q=io(P(t,14.0,14.75))
    if q<1:
        z=2.81;x,y=540,1015;w0=POS[BU][5]*z;w=math.exp(mix(math.log(w0),math.log(1680),q));f=wallcam(CB[0],CB[1]-20,z*w/w0,1)*.65;d=DI['doorA'];sc=w/d['w'];oy=((d['y0']+d['y1'])/2-d['h']/2)*sc
        door(f,'doorA',540+0*q,mix(y,960-oy,q),w,1.0,sc_bur(t),'E0A63F');return f
    f=zoomf(sc_bur(t),mix(1.25,1,out(P(t,14.75,15.3)))+.09*sm(P(t,15.2,16.9)),1250)
    u=P(t,16.55,17.2)
    if u>0:
        g=sc_now(t);f=sweep(f,g,mix(-200,1900,sm(u)));
    slip(f,'d1',t,14.1,15.25,330,rot=-1.3);slip(f,'d2',t,15.36,16.62,470,rot=1.2);slip(f,'d3',t,16.85,18.2,470,rot=-1.2);return f
def s5(t,clean=False):
    f=G['bgT'].copy();rays(f,540,1000,.22+.1*math.sin(t*3),t*.5,18,1300)
    a=out(P(t,18.05,18.7));b=back(P(t,19.55,19.95),1.8);c=io(P(t,20.0,20.6));d=P(t,20.95,21.42)
    x,y=540,1010
    if not clean:
        mx=mix(-520,540,out(P(t,19.95,20.6)));sq=sm(P(t,21.2,21.55))
        mad=lambda:madar(f,mx+7*math.sin(t*1.1),1010+11*math.sin(t*1.9),.82,14*math.sin(P(t,19.95,20.7)*6)*(1-P(t,19.95,20.7)),0,0,-20*(t-20)-70*sq,mix(1.4,1,P(t,20,20.7))-.22*sq,.7+.5*sq+.3*d)
        if t>19.95 and t<20.95:mad()
        # المفتاح: من اليد إلى المشاهد ثم إلى شق المدار
        s=mix(mix(.37,.47,b),.42,c);kx=mix(1300,235,a);ky=mix(1290,850,a)-40*b
        if t<20.0:
            ang=33+5*math.sin((t-18)*3.1);r=math.radians(ang);key(f,kx-60*b,ky,ang,s,1,0,30)
            hr=io(P(t,19.75,20.1));bx=1850*s;hand(f,kx-60*b+math.cos(r)*bx+900*hr,ky+math.sin(r)*bx+700*hr,s*1.15,-2,26)
        else:
            ang=mix(33,-42,c);px=mix(175,1000,c);py=mix(810,640,c)
            if d>0:px,py=mix(1000,548,io(P(t,20.95,21.2))),mix(640,1000,io(P(t,20.95,21.2)))
            cut=mix(0,1500,io(P(t,21.12,21.42)));
            if d<1:key(f,px-(0 if d>0 else 0),py,ang,s,math.cos(2*math.pi*P(t,20.1,20.9)) if d==0 else 1,cut,22)
        if t>=20.95:
            G['_k']=1;mad()
            if d<1:key(f,px,py,ang,s,1,cut,14,1)
    slip(f,'e1',t,18.35,20.72,268,rot=-1.3);slip(f,'e2',t,19.6,20.72,500,rot=1.3);slip(f,'lz',t,20.84,99,470,rot=-1.3);return f
TS=21.62
def bigdoor(f,t,op,y=1050,w=640):
    if op>0:rays(f,540,y,.15+.8*op,t,14,1300)
    door(f,'doorA',540,y,w,op,None,None,0,30)
    k='t_qm'
    if op<.75:put(f,k,540,y-w*.13,I[k][0].shape[1]*1.2*(1-op*.4),-3,1-P(op,.5,.75),14)
HIT=[24.55,24.95,25.35,25.75,26.1];HI2=[26.55,26.85,27.15,27.45]
def s6(t):
    f=G['bgC'].copy();band(f,1500-edge(XS,6,(2,4,8,10)),SAND)
    op=sum(.075*back(P(t,h,h+.3),2.2) for h in HIT)+sum(.035*back(P(t,h,h+.25),2.2) for h in HI2)+.48*io(P(t,27.75,28.75));dx,dy=(sum(shake(t,h,.25,12)[k] for h in HIT+HI2) for k in(0,1))
    g=zoomf(f,1) if False else f;bigdoor(g,t,min(1,op),1060+dy)
    for i in range(24):                    # تعليقات تطير إلى الباب
        h=HIT[i%5]+(0 if i<5 else (i-5)*.045-.2) if i<16 else HI2[i%4]+(i>19)*.09;u=P(t,h-.62,h)
        if 0<u<1:
            a=i*2.399;x0,y0=540+620*math.cos(a),1750+130*math.sin(a*1.7);e=u**1.5;x,y=mix(x0,540+60*math.cos(a),e),mix(y0,1060+140*math.sin(a),e)-190*math.sin(math.pi*u);put(f,'t_'+('s1','s2','s3')[i%3],x,y,I['t_'+('s1','s2','s3')[i%3]][0].shape[1]*mix(1.15,.45,e),14*math.sin(a+u*4),1-P(u,.9,1),12)
    slip(f,'f1',t,22.42,24.3,262,rot=-1.3);slip(f,'f2',t,23.2,24.3,440,rot=1.2);slip(f,'f3',t,24.38,26.4,262,rot=1.2);slip(f,'f4',t,25.14,26.4,440,rot=-1.2);slip(f,'f5',t,26.5,29.1,262,rot=-1.2);slip(f,'f6',t,27.45,29.1,435,rot=1.2)
    slip(f,'f7',t,22.9,26.4,1462,rot=1);slip(f,'f8',t,23.3,29.1,1552,rot=-.8)
    return f
def s7(t):
    f=G['bgT'].copy()
    for k,(d,a) in enumerate(((28,0),(27,29.72),(26,29.56),(25,29.4))):
        u=P(t,a,a+.32) if a else 0
        if u<1:put(f,f'cal{d}',540+(60 if k%2 else -60)*u,1010+1500*u**2,620,(18 if k%2 else -22)*u+(-2+k),1,20)
    s=pop(t,29.95,.35,2.6)
    if s>0:put(f,'t_g1',540,1440,I['t_g1'][0].shape[1]*mix(1.7,1,min(1,P(t,29.95,30.1))),-9,min(1,P(t,29.95,30.05)),18)
    f=zoomf(f,1+.05*sm(P(t,29.9,31.36)),1010);slip(f,'g2',t,29.7,31.35,440,rot=1.2);return f
def s8(t):
    f=G['bgC'].copy();band(f,1500-edge(XS,16,(2,4,8,10)),SAND)
    him=.5*io(P(t,32.0,33.9));PH=[32.2,32.5,32.8,33.1,33.4,33.65,33.9,34.1,34.3,34.45];us=min(1,sum(.105*back(P(t,h,h+.25),1.8) for h in PH))
    if us>.05:rays(f,775,1060,.75*us,t,12,900)
    door(f,'doorB',295,1060,430,him,None,'C9805F',0,24);door(f,'doorA',775,1060,475+20*us,us,None,'2F8C84',0,28)
    put(f,'t_o',295,1560-40,I['t_o'][0].shape[1],1.5,1,10);put(f,'t_y',775,1560-40,I['t_y'][0].shape[1],-1.5,1,10)
    for i,h in enumerate(PH):
        u=P(t,h-.75,h)
        if 0<u<1:
            x0=-100 if i%2 else 1180;x=mix(x0,775,u);y=mix(1750-60*(i%4),1050,u)-330*math.sin(math.pi*u);put(f,'plane',x,y,mix(330,120,u),(-40 if i%2 else -150)+70*u,1-P(u,.92,1),16)
    slip(f,'h1',t,31.36,34.85,285,rot=-1.3);slip(f,'h2',t,33.12,34.85,455,rot=1.2);return f
SQ=[i for i in np.random.default_rng(5).permutation(63) if i not in(IB,BU)];ON=np.random.default_rng(9).uniform(37.0,37.75,63)
def s9(t):
    z=mix(.47,.403,out(P(t,34.8,37.9)));f=wallcam(1260,2290,z);l=np.zeros(63);l[[IB,BU]]=.55;k=9*(t-34.8)+1.6*(t-34.8)**2
    for j in range(9):
        i=int(k)-j
        if i>=0:l[SQ[i%61]]=max(l[SQ[i%61]],1-j/9)
    l=np.maximum(l,np.clip((t-ON)/.12,0,1)*(t>36.95));m=grid(l.reshape(9,7)[:,::-1],1260,2290,z)[...,None];f*=(.36+.95*m);f+=m*np.array([10,46,70],np.float32)
    x,y=540+330*math.sin(t*2.3),1000+420*math.sin(t*1.7+1)
    q=1-P(t,37.3,37.7)
    if q>0:key(f,x-240*.0,y,36+12*math.sin(t*3),.30*q+.001,math.cos(t*5),0,26,1,1013)
    slip(f,'i1',t,35.05,38.2,290,rot=-1.3);slip(f,'i2',t,36.9,38.2,490,rot=1.2);return f
def scene(t):
    if t<3.42:f=s1(t)
    elif t<10.75:
        cx,cy,z=sweepcam(t);f=wallcam(cx,cy,z)
        if t<7.0:
            r=np.arange(9)[:,None];c=np.arange(7)[None];w=np.exp(-((c+r*.6)-(t-4.5)*7)**2/3)*P(t,4.4,4.6)*(1-P(t,6.6,6.8));m=grid(w,cx,cy,z)[...,None];f*=1+.55*m;f+=m*np.array([4,20,34],np.float32)
        flash(f,1-P(t,3.42,3.8));slip(f,'b1',t,4.1,6.75,395,rot=-1.4)
        if 4.1<t<4.75:pass
        slip(f,'b2',t,5.3,6.75,585,rot=1.2)
        if t>6.95:slip(f,'b3',t,6.95,10.85,330,rot=-1)
    elif t<14.0:
        f=s3(t)
        if t<10.95:slip(f,'b3',t,6.95,10.85,330,rot=-1)
        slip(f,'c3',t,13.0,99,1560,rot=.8)
    elif t<17.95:
        f=s4(t)
        if t<14.8:slip(f,'c3',t,13.0,14.75,1560,rot=.8)
    elif t<18.45:f=reveal_up(s4(t),s5(t),mix(H+80,-80,io(P(t,17.95,18.45)))-edge(XS,72,(3,8,20,10)))
    elif t<TS:
        f=s5(t);k=out(P(t,TS-.17,TS))
        if k>0:
            c=(540+1010+8)*.7071;d=np.abs(ND-c+JG);wd=11*np.clip(1-np.abs(AL-(540-1010)*.7071)/max(1,1500*k),0,1)**.5;m=np.clip(wd-d,0,1)[...,None];f=f*(1-m)+GP*1.05*m
    elif t<22.42:
        q=P(t,TS+.08,TS+.66);v=30*sm(P(t,TS,TS+.1))+1500*q**2.2;b=s6(t);f=b if v>1480 else tear_page(s5(TS,True),b,540,1010,v);r=P(t,TS+.38,TS+.72);gap=150*out(P(t,TS,TS+.18))*(1-back(r,2.4)) if r<1 else 0;k=io(P(t,TS+.3,TS+.8))
        madar(f,mix(540,1400,k),mix(1010,600,k),mix(.82,.5,k),0,gap,-gap*.75,-90-300*(t-TS),.8,1.1)
    elif t<29.02:
        f=s6(t);flash(f,.9*P(t,28.75,29.02)**2)
    elif t<31.36:
        f=s7(t);flash(f,.9*(1-P(t,29.02,29.3)))
        if t>31.1:f=reveal_up(f,s8(t),mix(H+80,-80,io(P(t,31.1,31.36)))-edge(XS,75,(3,8,20,10)))
    elif t<34.95:
        f=s8(t)
        if t>34.6:f=reveal_up(f,s9(t),mix(H+80,-80,io(P(t,34.6,34.95)))-edge(XS,78,(3,8,20,10)))
    elif t<38.2:f=s9(t);flash(f,P(t,37.85,38.2)**1.5)
    else:f=I['end'][0][...,:3].copy();flash(f,1-P(t,38.2,38.6));return f/G['VIG'] if False else f
    return f
FAST=[(0,.8,3),(.85,1.45,3),(3.1,3.42,4),(3.42,4.2,5),(6.75,7.3,3),(10.75,11.3,5),(11.42,11.9,3),(12.66,12.98,6),(14.0,14.7,3),(16.5,17.6,5),(17.95,18.45,7),(19.95,20.6,3),(20.95,22.4,4),(27.75,28.7,3),(29.02,30.1,6),(31.1,31.4,7),(34.6,35,7)]
if 'names' in ARG:
    r={}
    for i in range(219,323):
        cx,cy,z=sweepcam(i/30)
        for n,k,c,x,y,w,h in POS:
            X=540+(x-cx)*z;Y=960+(y-14-206+461-cy)*z
            if 60<X<880 and 450<Y<1560:r[n]=r.get(n,0)+1
    print(len(r),sorted(r.items(),key=lambda a:a[1])[:12]);sys.exit()
if __name__=='__main__':
    if 'full' in ARG:run(scene,dur=39.9,end=38.2,fast=FAST)
    elif 'part' in ARG:run(scene,dur=39.9,end=38.2,fast=FAST,frames=list(range(int(ARG[-2]),int(ARG[-1]))))
    else:
        ts=[float(x) for x in ARG[-1].split(',')];run(scene,dur=39.9,end=38.2,fast=[],frames=[int(x*30+.001) for x in ts]);sheet(ts,S+'/key/sheet.jpg',6)
