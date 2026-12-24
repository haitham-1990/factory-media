import cv2,numpy as np,os,json,sys
from playwright.sync_api import sync_playwright
S='/tmp/claude-0/-home-claude-factory-media/708f0b76-9cc3-5708-84b5-6d928ef327fc/scratchpad';R=S+'/key/raw/';C=S+'/key/p/cut/'
sys.path.insert(0,S+'/gh/templates/naser/paper-collage/engine')
def bb(a,t=20):ys,xs=np.where(a[...,3]>t);return xs.min(),ys.min(),xs.max()+1,ys.max()+1
for k in('key','hand','truck'):
    a=cv2.imread(R+k+'.png',-1);n,l,st,_=cv2.connectedComponentsWithStats((a[...,3]>20).astype(np.uint8));a[(l!=1+np.argmax(st[1:,4]))]=0;x0,y0,x1,y1=bb(a);cv2.imwrite(C+k+'.png',a[y0:y1,x0:x1]);print(k,x0,y0,x1,y1)
info={}
# حدود فتحة الباب داخل الصورة الأصلية (بكسل)
DW={'doorA':(300,258,1062,1880,680),'doorB':(324,604,1040,1898,682)}
for k,(x0,y0,x1,y1,mid) in DW.items():
    a=cv2.imread(R+k+'.png',-1);n,l,st,_=cv2.connectedComponentsWithStats((a[...,3]>20).astype(np.uint8));a[(l!=1+np.argmax(st[1:,4]))]=0;bx0,by0,bx1,by1=bb(a)
    a=a[by0:by1,bx0:bx1];X0,Y0,X1,Y1,M=x0-bx0,y0-by0,x1-bx0,y1-by0,mid-bx0
    fr=a.copy();fr[Y0:Y1,X0:X1]=0;cv2.imwrite(C+k+'_frame.png',fr);cv2.imwrite(C+k+'_L.png',a[Y0:Y1,X0:M]);cv2.imwrite(C+k+'_R.png',a[Y0:Y1,M:X1]);cv2.imwrite(C+k+'.png',a)
    info[k]=dict(w=a.shape[1],h=a.shape[0],x0=X0,y0=Y0,x1=X1,y1=Y1,m=M);print(k,info[k])
json.dump(info,open(S+'/key/p/doors.json','w'),default=int)
cv2.imwrite(S+'/key/p/lock.jpg',cv2.resize(cv2.imread(R+'lock.png'),(1080,1920),interpolation=cv2.INTER_AREA),[1,95])
# ---------- الجدار: ٦٣ بابًا بترتيب المحافظات من الشمال إلى الجنوب، من اليمين إلى اليسار
G=[('مسندم','خصب،دبا،بخاء،مدحاء','C9805F'),('شمال الباطنة','صحار،شناص،لوى،صحم،الخابورة،السويق','2F8C84'),('البريمي','البريمي،محضة،السنينة','E0A63F'),('الظاهرة','عبري،ينقل،ضنك','6E95BF'),
('جنوب الباطنة','الرستاق،العوابي،نخل،وادي المعاول،بركاء،المصنعة','A9503F'),('مسقط','مسقط،مطرح،العامرات،بوشر،السيب،قريات','D9B36A'),('الداخلية','نزوى،بهلاء،منح،الحمراء،أدم،إزكي،سمائل،بدبد،الجبل الأخضر','4F7F6B'),
('شمال الشرقية','إبراء،المضيبي،بدية،القابل،وادي بني خالد،دماء والطائيين،سناو','C9805F'),('جنوب الشرقية','صور،الكامل والوافي،جعلان بني بو حسن،جعلان بني بو علي،مصيرة','3F6E96'),('الوسطى','هيماء،محوت،الدقم،الجازر','E0A63F'),
('ظفار','صلالة،طاقة،مرباط،رخيوت،ثمريت،ضلكوت،المزيونة،مقشن،شليم وجزر الحلانيات،سدح','2F8C84')]
N=[(w,c) for _,ws,c in G for w in ws.split('،')];assert len(N)==63 and len(set(w for w,_ in N))==63,len(N)
json.dump([w for w,_ in N],open(S+'/key/p/names.json','w'),ensure_ascii=False)
CW,CH=360,500;W,H=CW*7,CH*9
bg=cv2.imread(S+'/gh/templates/naser/paper-collage/assets/pc_bg_cream.jpg');bg=cv2.resize(bg,(1080,1920)).astype(np.float32);t=cv2.GaussianBlur(bg,(0,0),1).mean(2);t=t/cv2.GaussianBlur(t,(0,0),60)
T=np.tile(np.hstack([t,t[:,::-1]]),(3,2))[:H,:W];wall=np.array([128,172,206],np.float32)*(.72+.28*T[...,None])
def tint(a,hexc,k=1):
    c=np.array([int(hexc[i:i+2],16) for i in(4,2,0)],np.float32);l=a[...,:3].astype(np.float32).mean(2,keepdims=True)/255;o=a.astype(np.float32).copy()
    er=cv2.erode((a[...,3]>200).astype(np.uint8),np.ones((3,3)),iterations=1);m=((l[...,0]<.86)|(er>0)).astype(np.float32);o[...,:3]=np.clip(c*(.18+1.35*l)+255*np.clip(l-.8,0,1)*1.5,0,255);w=(l>.93)*(1-0.);o[...,:3]=o[...,:3]*(1-w)+a[...,:3]*w;return o
D={k:cv2.imread(C+k+'.png',-1) for k in('doorA','doorB')};pos=[]
for i,(n,c) in enumerate(N):
    r,q=divmod(i,7);cx=W-CW*q-CW/2;y0=r*CH;k='doorA' if (r+q)%2==0 else 'doorB';w,h=(236,412) if k=='doorA' else (214,412)
    d=cv2.resize(tint(D[k],c),(w,h),interpolation=cv2.INTER_AREA);x=int(cx-w/2);y=y0+14;s=cv2.GaussianBlur(np.pad(d[...,3],20),(0,0),9)/255*.5
    wall[y-20+10:y+h+20+10,x-20:x+w+20]*=(1-s)[:min(h+40,H-(y-10)),:,None] if y-10>=0 else (1-s)[10-y:,:,None]
    a=d[...,3:]/255;wall[y:y+h,x:x+w]=wall[y:y+h,x:x+w]*(1-a)+d[...,:3]*a;pos.append((n,k,c,cx,y+h/2,w,h))
json.dump(pos,open(S+'/key/p/pos.json','w'),ensure_ascii=False)
F='file://'+S+'/gh/templates/naser/paper-collage/engine/fonts'
sys.path.insert(0,S+'/gh/templates/naser/paper-collage')
from paper_collage import torn_poly
h=f'<meta charset=utf-8><style>@font-face{{font-family:T;src:url({F}/cairo-900.woff2)}}body{{margin:0;background:transparent;width:{W}px;height:{H}px;position:relative}}.c{{position:absolute;width:{CW}px;height:62px;display:flex;justify-content:center;align-items:center}}.c span{{font:900 40px/1 T;background:#F1E8D4;color:#17302E;padding:11px 24px 15px;white-space:nowrap;direction:rtl}}</style>'
for i,(n,_) in enumerate(N):
    r,q=divmod(i,7);z=40 if len(n)<=11 else (35 if len(n)<=15 else 31);h+=f'<div class=c style="left:{W-CW*(q+1)}px;top:{r*CH+430}px"><span style="font-size:{z}px;clip-path:{torn_poly(300+i,10,5)};transform:rotate({(-1.2,1,-.6,1.4)[i%4]}deg)">{n}</span></div>'
open(S+'/key/p/w.html','w').write(h)
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':W,'height':H});g.goto('file://'+S+'/key/p/w.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(400);print('أعرض لافتة',g.evaluate("Math.max(...[...document.querySelectorAll('span')].map(e=>e.offsetWidth))"));g.screenshot(path=S+'/key/p/w.png',omit_background=True);b.close()
wall0=wall.copy();o=cv2.imread(S+'/key/p/w.png',-1).astype(np.float32);sh=cv2.GaussianBlur(o[...,3],(0,0),6);wall*=1-np.roll(sh,6,0)[...,None]/255*.4;a=o[...,3:]/255;wall=wall*(1-a)+o[...,:3]*a
PAD=(300,1100,300,300);full=np.array([128,172,206],np.float32)*(.72+.28*np.pad(T,((PAD[0],PAD[1]),(PAD[2],PAD[3])),mode='reflect')[...,None])
def pad(w):
    q=full.copy();q[PAD[0]:PAD[0]+H,PAD[2]:PAD[2]+W]=w;return np.clip(q,0,255).astype(np.uint8)
cv2.imwrite(S+'/key/p/wall.png',pad(wall))
o2=np.zeros_like(o)
for i,(n,_) in enumerate(N):
    if n in('عبري','البريمي'):
        r,q=divmod(i,7);y0=r*CH+415;x0=W-CW*(q+1);o2[y0:y0+85,x0:x0+CW]=o[y0:y0+85,x0:x0+CW]
sh=cv2.GaussianBlur(o2[...,3],(0,0),6);w2=wall0*(1-np.roll(sh,6,0)[...,None]/255*.4);a=o2[...,3:]/255;w2=w2*(1-a)+o2[...,:3]*a;cv2.imwrite(S+'/key/p/wall_nl.png',pad(w2));cv2.imwrite(S+'/key/q.jpg',cv2.resize(np.clip(wall,0,255).astype(np.uint8),(1080,1929),interpolation=cv2.INTER_AREA))
