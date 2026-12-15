import sys,json,shutil
S=sys.argv[1]; sys.path.insert(0,S)
from hfb import *
from style_doodle import *
P=S+'/wed/proj'; R=S+'/raw'; I=S+'/img'; X=S+'/sfx'
VO=44.2; END=44.45; DUR=END+3.0; TQ='#2CB1BC'
v=Video(P,'A',DUR,TQ); shutil.copy(S+'/wed/vo.mp3',P+'/assets/vo.mp3')
D=Doodle(v,TQ)
tq=lambda s:f'<span style="color:{"#57D3DD"}">{s}</span>'
co=lambda s:f'<span style="color:#FF9277">{s}</span>'
# 1 الخطاف
D.clip('a1',R+'/scroll.mp4',0,2.42,ss=1,z=(1.0,1.12))
D.ink('i1',[('M330 470 C 470 330, 760 330, 830 560 C 890 800, 800 1020, 590 1040 C 370 1050, 270 860, 300 640 C 310 560, 340 500, 400 450',CORAL)],-0.9,2.42,w=14,d=0.8)
D.txt('t1a','سحبُ هاتفه',0,4.5,880,size=150,mode='now')
D.txt('t1b',tq('يرفع درجاته؟'),0,4.5,1060,size=150,mode='now')
D.clip('a2',R+'/boy.mp4',2.42,4.5,ss=4,enter='slide',z=(1.06,1.0))
D.ink('i2',['M300 640 C 420 600, 520 520, 620 420 C 660 380, 700 340, 740 300',('M650 300 L 745 295 L 735 392',CREAM)],2.95,4.5,w=14,stag=0.35)
# 2 الدراسة
D.clip('a3',R+'/lecture.mp4',4.5,7.92,ss=1,enter='iris',z=(1.12,1.0))
v.add('<div class="tx" style="left:140px;top:290px;width:700px;text-align:center"><div id="t2n" style="display:inline-block;font-family:Cairo;font-size:56px;color:#FFE7A3;background:#102A43;border-radius:16px;padding:8px 34px 16px">دراسة أمريكية، هارفارد ٢٠٢٦</div></div>','tl.set("#t2n",{opacity:0},0);tl.fromTo("#t2n",{opacity:0,y:-30},{opacity:1,y:0,duration:.3,ease:"power3.out"},4.7);tl.set("#t2n",{opacity:0},7.92);')
D.txt('t2a',tq('+٣ ملايين'),6.24,7.92,900,size=150,mode='pop')
D.txt('t2b','طالب في الدراسة',7.0,7.92,1110,size=84)
# 3 مدارس تقفل / لا تقفل
D.clip('a4',R+'/lie.mp4',7.92,10.2,ss=1,z=(1.0,1.1))
D.ink('i4',[('M330 690 L 750 690 L 750 1000 L 330 1000 Z',CREAM),('M420 690 C 420 470, 660 470, 660 690',CREAM),('M540 800 L 540 890',CORAL)],8.3,10.2,w=16,stag=0.28)
D.txt('t3a','مدارس '+tq('تقفل الهواتف'),8.32,10.2,1080,size=120,mode='pop')
D.clip('a5',R+'/socialb.mp4',10.2,11.68,ss=1,enter='slide',z=(1.0,1.08))
D.txt('t3b','ومدارس '+co('لا تقفلها'),10.24,11.68,1080,size=116,mode='pop')
# 4 النتيجة
D.clip('a6',R+'/backk.mp4',11.68,14.84,ss=3,enter='glow',z=(1.0,1.1))
D.txt('t4a','النتيجة: تعلّم زيادة',11.74,16.12,990,size=70)
D.txt('t4b',tq('أسبوع إلى أسبوعين'),13.48,16.12,1070,size=120,mode='pop')
D.clip('a7',R+'/writ.mp4',14.84,16.12,ss=9,z=(1.2,1.1),dim=.45)
cal=[]
for r in range(5): cal.append((f'M250 {330+r*95} L 830 {330+r*95}',WHITE))
for c in range(8): cal.append((f'M{250+c*580/7:.0f} 330 L {250+c*580/7:.0f} 710',WHITE))
D.ink('i5',cal,14.9,16.12,w=5,stag=0.02,d=0.2)
D.ink('i5b',[('M225 335 C 400 310, 700 312, 850 335 C 870 400, 868 470, 850 525 C 650 545, 400 545, 228 525 C 205 470, 208 400, 235 330',CORAL)],15.25,16.12,w=14,d=0.45)
D.txt('t4c','في السنة كلها',14.9,16.12,1195,size=100,mode='pop')
# 5 رقم صغير
D.clip('a8',I+'/bookwin.jpg',16.12,18.14,still=True,z=(1.12,1.0))
D.txt('t5a','رقم صغير…',16.16,18.14,960,size=110)
D.txt('t5b',tq('لكنه موجود'),17.12,18.14,1110,size=110,mode='pop')
# 6 الغريب −20٪
D.clip('a9',R+'/emptyc.mp4',18.14,20.24,ss=1,enter='slide',z=(1.0,1.1))
D.clip('a10',R+'/scroll.mp4',20.24,24.12,ss=3,z=(1.3,1.1),dim=.6)
D.txt('t6a','والغريب:',18.18,20.24,920,size=120,mode='pop',color=CREAM)
D.txt('t6b','حتى بعد القفل',19.1,20.24,1090,size=110)
D.txt('t6c','استخدام الهاتف في المدرسة',20.28,24.12,870,size=62)
v.add('<div id="bars" class="bars" data-layout-ignore><div class="bl" style="right:60px">قبل</div><div class="bl" style="left:60px">بعد</div><div id="b1" class="bar" style="right:40px;height:430px;background:#F8F5F0"></div><div id="b2" class="bar" style="left:40px;height:430px;background:#57D3DD"></div></div>',
 'tl.set("#bars",{opacity:0},0);tl.set("#bars",{opacity:1},20.3);tl.fromTo("#b1",{scaleY:0},{scaleY:1,duration:.5,ease:"power3.out"},20.35);tl.fromTo("#b2",{scaleY:0},{scaleY:1,duration:.5,ease:"power3.out"},20.6);tl.to("#b2",{scaleY:.8,duration:.6,ease:"power2.inOut"},21.84);tl.set("#bars",{opacity:0},24.12);')
D.txt('t6d',co('أقل بنحو ٢٠٪ فقط'),22.5,24.12,990,size=110,mode='pop')
# 7 البيت
D.clip('b1c',I+'/deskph.jpg',24.12,27.86,still=True,z=(1.0,1.14))
D.ink('i7',[('M300 620 C 320 400, 700 330, 850 520 C 930 700, 780 880, 560 870 C 380 860, 280 760, 305 600',CORAL)],24.96,27.86,w=14,d=0.7)
D.txt('t7a','وطاولة المذاكرة؟',24.2,26.2,1010,size=96,mode='pop')
D.txt('t7b','الدراسة '+co('لم تقس البيت'),26.24,27.86,1010,size=96)
# 8 التجربة
D.clip('b2c',R+'/read.mp4',27.86,31.6,ss=1,enter='iris',z=(1.0,1.1))
D.txt('t8a','جرّبها '+tq('أسبوعًا'),28.36,31.6,900,size=120,mode='pop')
ck=[]
for k in range(7):
    x=180+k*94; ck.append((f'M{x} 1090 l70 0 l0 70 l-70 0 Z',WHITE))
D.ink('i8',ck,28.9,31.6,w=7,stag=0.05,d=0.2)
D.ink('i8b',[(f'M{180+k*94+14} 1126 l18 22 l38 -52',CREAM) for k in range(7)],29.5,31.6,w=10,stag=0.12,d=0.18)
D.txt('t8b','الهاتف في غرفة أخرى',30.0,31.6,1190,size=66)
D.clip('b3c',R+'/writ.mp4',31.6,33.42,ss=3,z=(1.12,1.0))
D.txt('t8c','كم صفحة '+tq('ستنهي')+'؟',31.66,33.42,1010,size=100,mode='pop')
# 9 الخلاصة
D.clip('b4c',R+'/review.mp4',33.42,35.6,ss=2,z=(1.0,1.1))
D.clip('b41',R+'/exam.mp4',35.6,37.66,ss=7,enter='slide',z=(1.1,1.0))
D.txt('t9a','إبعاد الهاتف '+tq('قد يساعدك'),34.42,37.66,1010,size=110)
D.txt('t9b','ولا يذاكر عنك',36.24,37.66,1130,size=130,mode='pop',color=CREAM)
D.ink('i9',[('M190 1318 C 380 1334, 620 1300, 800 1320',CORAL)],36.8,37.66,w=14,d=0.4)
# 10 القادمة
D.clip('b50',R+'/cls.mp4',37.66,39.3,ss=2,z=(1.0,1.1))
D.txt('t10z','ما وراء '+tq('السبورة'),37.8,39.3,960,size=120,mode='pop')
D.clip('b5c',R+'/kids.mp4',39.3,42.5,ss=1,enter='slide',z=(1.0,1.12))
D.txt('t10a','الحلقة القادمة:',39.3,44.45,1000,size=64,color=CREAM)
D.txt('t10b','الآلة حلّت الواجب',40.5,44.45,1080,size=110,mode='pop')
D.clip('b6c',R+'/exam1.mp4',42.5,44.9,ss=8,z=(1.1,1.0),dim=.15)
D.txt('t10c','والدرجة '+co('نزلت'),42.6,44.45,1200,size=120,mode='pop')
D.ink('i10',[('M280 330 C 420 380, 520 480, 620 590 C 670 640, 710 690, 750 730',CORAL),('M655 735 L 757 737 L 750 632',CORAL)],43.1,44.45,w=16,stag=0.3)
words=clean_words(json.load(open(S+'/wed/words.json'))['words'])
# الترجمة: إسقاط وسوم الأداء متعددة الكلمات
words=[w for w in words if not any(c.isascii() and c.isalpha() for c in w[0])]
words=apply_subs(words,[(['عشرين','بالمية'],'٢٠٪'),(['ثلاثة','ملايين'],'٣ ملايين')])
v.subtitles(group2(words),END)
v.endcard(END); v.pills_from(2.0)
for f,t,vol in [('2369',0.3,.09),('1490',2.38,.08),('2369',3.0,.08),('1492',4.45,.07),('3005',6.24,.09),('2995',8.9,.09),('1489',10.15,.07),('2870',12.7,.06),('2364',15.25,.08),('1489',18.1,.07),('2357',22.5,.08),('2369',25.0,.08),('1492',27.8,.07),('2369',29.5,.09),('1104',31.6,.09),('2369',36.8,.08),('1490',37.6,.07),('2364',42.6,.08),('871',END,.07)]:
    v.sfx(f'{X}/{f}.mp3',t,vol)
for w in (700,):
    shutil.copy(f'{S}/w/node_modules/@fontsource/aref-ruqaa/files/aref-ruqaa-arabic-{w}-normal.woff2',P+'/assets/fonts/ruqaa.woff2')
css=Doodle.CSS+'''@font-face{font-family:"Aref Ruqaa";font-weight:800;src:url("assets/fonts/ruqaa.woff2") format("woff2")}
.bars{position:absolute;left:240px;top:290px;width:600px;height:520px;z-index:14;border-bottom:8px solid #F8F5F0}
.bar{position:absolute;bottom:0;width:200px;transform-origin:50% 100%;border-radius:10px 10px 0 0}
.bl{position:absolute;bottom:20px;width:160px;text-align:center;font-family:Cairo;font-weight:800;font-size:54px;color:#102A43;z-index:3}
'''
bg='''<div class="abs" style="width:1080px;height:1920px;background:#081422"></div>
<div id="pill-me" class="pill">أ. هيثم الجهوري</div><div id="pill-se" class="pill"><span class="dot">م</span>ما وراء السبورة</div>
<div id="season" data-layout-ignore>الموسم ١ · الحلقة ٥ من ٨</div>'''
v.write(css,bg,VO); print('ok',DUR)
