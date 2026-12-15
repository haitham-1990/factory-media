import sys,json,shutil,subprocess
S=sys.argv[1]; sys.path.insert(0,S)
from hfb import *
P=S+'/thu/proj'; R=S+'/raw'; I=S+'/img'; X=S+'/sfx'
VO=39.63; END=40.2; DUR=END+3.0
ACC='#C9805F'; CORAL='#B5674F'; NAVY='#102A43'; TQ='#2CB1BC'; GOLD='#D9A441'; INK='#1b1b1b'; HL='#F2D04B'
v=Video(P,'D',DUR,ACC); shutil.copy(S+'/thu/vo.mp3',P+'/assets/vo.mp3')
from PIL import Image
Image.blend(Image.open(S+'/pap/paper.png').convert('RGB'),Image.new('RGB',(1080,1920),(250,236,210)),.55).save(P+'/assets/media/paper.jpg',quality=88)
M=json.load(open(S+'/thu/map.json'))
def photo(eid,src,t0,t1,x,y,w,h,rot=-1.5,ss=0,tag=None,enter='drop',exit='fade',still=False,z=1.1,instant=False):
    if still:
        m=v.prep_img(src,eid,w,h); inner=f'<div style="position:absolute;left:14px;top:14px;width:{w}px;height:{h}px;overflow:hidden"><img id="{eid}i" src="{m}" style="width:{w}px;height:{h}px;object-fit:cover"/></div>'
    else:
        m=v.prep_video(src,eid,w,h,t1-t0+.6,ss=ss); st=f'{P}/assets/media/{eid}0.jpg'
        subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',f'{P}/{m}','-frames:v','1','-q:v','2',st],check=True)
        inner=f'<div id="{eid}i" style="position:absolute;left:14px;top:14px;width:{w}px;height:{h}px;overflow:hidden"><img src="assets/media/{eid}0.jpg" style="position:absolute;left:0;top:0;width:{w}px;height:{h}px;object-fit:cover"/><video id="{eid}v" class="clip" src="{m}" muted playsinline data-start="{t0:.2f}" data-duration="{t1-t0:.2f}" data-track-index="2" style="position:absolute;left:0;top:0;width:{w}px;height:{h}px;object-fit:cover"></video></div>'
    t=f'<div class="ptag">{tag}</div>' if tag else ''
    v.add(f'<div style="position:absolute;left:{x}px;top:{y}px;transform:rotate({rot}deg);z-index:12"><div id="{eid}" class="photo" style="width:{w+28}px;height:{h+28}px">{inner}<div class="tape" style="left:{w/2-80:.0f}px;top:-22px"></div>{t}</div></div>',
      v.window(eid,t0,t1,enter=enter,exit=exit).replace(',rotation:-4','').replace(',rotation:-1.5','')+(f'tl.fromTo("#{eid}i",{{scale:1}},{{scale:{z},duration:{t1-t0:.2f},ease:"none"}},{t0:.3f});' if still else ''))
def lab(eid,text,t0,t1,y,size=90,bg=INK,color='#fff',rot=-1.5,mode='pop',x=90,w=800):
    j=f'tl.set("#{eid}",{{opacity:0}},0);'
    if mode=='now': j=f'tl.set("#{eid}",{{opacity:1}},0);'
    elif mode=='wipe': j+=f'tl.fromTo("#{eid}",{{opacity:1,clipPath:"inset(-10% 0% -10% 100%)"}},{{clipPath:"inset(-10% 0% -10% 0%)",duration:.32,ease:"power3.out"}},{t0:.3f});'
    else: j+=f'tl.fromTo("#{eid}",{{opacity:0,scale:1.3,y:-18}},{{opacity:1,scale:1,y:0,duration:.32,ease:"back.out(1.6)"}},{t0:.3f});'
    if t1: j+=f'tl.set("#{eid}",{{opacity:0}},{t1:.3f});'
    b=f'background:{bg};padding:2px 30px 14px;box-shadow:0 12px 20px rgba(0,0,0,.28);' if bg else ''
    v.add(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;text-align:center;transform:rotate({rot}deg);z-index:30"><div id="{eid}" class="lab" style="font-size:{size}px;color:{color};{b}">{text}</div></div>',j)
# الخريطة
cols=['#2CB1BC','#1F7F8A','#D9A441','#B5674F','#3E8E7E','#E2B868','#2A6F97','#C98B5A','#5FA8A0','#9C5B45','#2CB1BC']
dh=[i for i,f in enumerate(M['feats']) if f['ar']=='الظاهرة'][0]
pth=lambda p:''.join(f'<path id="{p}{i}" d="{f["d"]}" fill="{cols[i]}" stroke="#fbf6ea" stroke-width="4" stroke-linejoin="round"/>' for i,f in enumerate(M['feats']))
cx,cy=M['feats'][dh]['c']
v.add(f'<div id="mapw" class="map"><svg width="800" height="940" viewBox="0 0 {M["W"]} {M["H"]}">{pth("g")}</svg></div>',
 'tl.set("#mapw",{opacity:0},0);tl.set("#mapw",{opacity:1},3.75);'+''.join(f'tl.fromTo("#g{i}",{{opacity:0}},{{opacity:1,duration:.2,ease:"power2.out"}},{3.8+k*0.09:.3f});' for k,i in enumerate([0,2,1,3,9,8,10,7,6,5,4]))+
 ''.join(f'tl.to("#g{i}",{{fill:"#d9cbb2",duration:.3}},6.2);' for i in range(11) if i!=dh)+f'tl.to("#g{dh}",{{fill:"{CORAL}",duration:.3}},6.2);tl.to("#mapw",{{scale:1.9,transformOrigin:"{cx/M["W"]*100:.1f}% {cy/M["H"]*100:.1f}%",duration:.85,ease:"power2.inOut"}},6.25);tl.set("#mapw",{{opacity:0}},7.28);')
# 1 الخطاف
photo('h1',R+'/flag.mp4',0,3.75,80,250,880,720,rot=-2,ss=3,enter='cut',exit='none')
lab('k1','ولاية واحدة',0,3.75,960,size=130,mode='now',rot=-2)
lab('k2',f'<span id="hh" class="hlt">بضعف أصوات الثانية</span>',0,3.75,1160,size=88,bg=None,color=INK,mode='now',rot=0)
v.js.append('tl.fromTo("#hh",{backgroundSize:"0% 100%"},{backgroundSize:"100% 100%",duration:.4},1.95);')
# 2 ٢٥ ولاية
lab('k3','٢٥ ولاية',3.95,6.12,950,size=130,bg=NAVY,rot=-2)
lab('k3b','دخلت الترتيب',5.04,6.12,1160,size=80,bg=None,color=INK,rot=0)
lab('k4','والفائزة…',6.2,7.28,1080,size=110,rot=-2)
# 3 الكشف
photo('ib',I+'/ibri.jpg',7.28,9.55,50,240,950,600,rot=1.5,still=True,enter='cut',z=1.12,tag='ولاية عبري')
lab('k5','عبري',7.3,9.55,800,size=210,bg=CORAL,rot=-3)
v.js.append('tl.set("#k5",{paddingBottom:"56px"},0);')
lab('k6','٨ أصوات',8.05,9.55,1210,size=100,bg=None,color=INK,rot=0)
# 4 الترتيب
rows=[('عبري','٨',8,9.65,CORAL),('صحار','٤',4,10.1,NAVY),('الخابورة','٤',4,10.6,NAVY)]
h=''.join(f'<div id="rw{k}" class="brow" style="top:{k*230}px"><div class="bn">{n}</div><div class="bt"><div id="bb{k}" class="bar" style="width:{val*62}px;background:{c}"></div><div id="bv{k}" class="bv">{a}</div></div></div>' for k,(n,a,val,t,c) in enumerate(rows))
v.add(f'<div id="s4" style="position:absolute;left:110px;top:440px;width:760px;height:700px;z-index:14">{h}</div>',v.window('s4',9.55,13.45,enter='cut',exit='none')+''.join(f'tl.fromTo("#rw{k}",{{opacity:0}},{{opacity:1,duration:.15}},{t});tl.fromTo("#bb{k}",{{scaleX:0}},{{scaleX:1,duration:.6,ease:"power3.out"}},{t});tl.fromTo("#bv{k}",{{opacity:0}},{{opacity:1,duration:.2}},{t+.45});' for k,(n,a,val,t,c) in enumerate(rows)))
lab('k7','أعلى ثلاث ولايات',9.6,13.45,280,size=84,rot=-1.5,mode='wipe')
# 5 وعد
photo('ib2',I+'/ibri_fort.jpg',13.45,17.62,60,270,920,620,rot=-2,still=True,enter='slide',exit='none',z=1.2)
v.add('<div class="stw"><div id="stamp" class="stamp">حلقة خاصة</div></div>','tl.set("#stamp",{opacity:0},0);tl.fromTo("#stamp",{opacity:0,scale:2},{opacity:1,scale:1,duration:.28,ease:"power4.out"},14.2);tl.set("#stamp",{opacity:0},17.62);')
lab('k8','الثلاثاء القادم',15.0,17.62,1150,size=110,bg=NAVY,rot=-2)
# 6 جولة جديدة
photo('n1',R+'/dhow2.mp4',17.62,19.55,80,250,880,700,rot=2,ss=0,enter='cut',exit='none')
lab('k9','جولة جديدة!',18.35,19.55,1000,size=140,bg=CORAL,rot=-3)
# 7 اكتب اسم ولايتك
nm=[('صلالة',20.3),('نزوى',20.75),('صور',21.2),('خصب',21.65)]
rh=''.join(f'<div id="cr{k}" class="crow" style="top:{120+k*135}px"><div class="av" style="background:{[TQ,GOLD,NAVY,CORAL][k]}"></div><div class="ct">{n}</div></div>' for k,(n,t) in enumerate(nm))
v.add(f'<div style="position:absolute;left:120px;top:480px;transform:rotate(1.2deg);z-index:12"><div id="s7" class="card" style="width:800px;height:690px"><div class="ch">التعليقات</div>{rh}<div class="tape" style="left:310px;top:-22px"></div></div></div>',v.window('s7',19.55,22.98,enter='cut',exit='none')+''.join(f'tl.fromTo("#cr{k}",{{opacity:0,x:60}},{{opacity:1,x:0,duration:.25,ease:"power3.out"}},{t});' for k,(n,t) in enumerate(nm)))
lab('k10','اكتب اسم ولايتك',19.6,22.98,280,size=96,rot=-1.5,mode='wipe')
lab('k11','اسم الولاية فقط',21.75,22.98,1200,size=74,bg=CORAL,rot=2)
# 8 القواعد
it=[('١','صوت واحد لكل حساب',23.05),('٢','التكرار لا يُحتسب',24.56),('٣','آخر موعد للتصويت',26.48)]
ih=''.join(f'<div id="ri{k}" class="ritem" style="top:{120+k*145}px"><span class="rn">{n}</span>{t}</div>' for k,(n,t,s) in enumerate(it))
v.add(f'<div style="position:absolute;left:105px;top:320px;transform:rotate(-1deg);z-index:12"><div id="s8" class="card lined" style="width:840px;height:600px">{ih}<div class="tape" style="left:335px;top:-22px"></div></div></div>',v.window('s8',22.98,30.74,enter='drop',exit='none').replace(',rotation:-4','').replace(',rotation:-1.5','')+''.join(f'tl.fromTo("#ri{k}",{{opacity:0,x:50}},{{opacity:1,x:0,duration:.28,ease:"power3.out"}},{s});' for k,(n,t,s) in enumerate(it)))
lab('k12','القواعد',23.0,30.74,270,size=80,rot=-2,mode='wipe')
v.add('<div class="nw"><div id="date" class="note"><div style="font-size:60px">الإثنين</div><div style="font-size:120px;line-height:1.15">٢١ ديسمبر</div><div id="dt2" style="font-size:54px">الساعة ١١:٥٩ مساءً</div></div></div>','tl.set("#date",{opacity:0},0);tl.fromTo("#date",{opacity:0,y:-140},{opacity:1,y:0,duration:.45,ease:"back.out(1.4)"},27.28);tl.fromTo("#dt2",{opacity:0},{opacity:1,duration:.2},29.48);tl.set("#date",{opacity:0},30.74);')
# 9 الفائزة لا تدخل
px,py=M['pins']['عبري']
v.add(f'<div id="map3" class="map" style="top:170px"><svg width="800" height="940" viewBox="0 0 {M["W"]} {M["H"]}">{pth("z")}<g transform="translate({px:.0f},{py:.0f})"><g id="pin3"><circle r="30" fill="{HL}" stroke="{INK}" stroke-width="7"/><text y="13" text-anchor="middle" font-family="Cairo" font-weight="800" font-size="36" fill="{INK}">١</text></g><circle id="rng3" r="62" fill="none" stroke="{INK}" stroke-width="9" stroke-dasharray="16 12"/></g></svg></div>',v.window('map3',30.74,33.4,enter='cut',exit='none')+'tl.fromTo("#pin3",{scale:0,transformOrigin:"50% 50%"},{scale:1,duration:.35,ease:"back.out(2.2)"},30.9);tl.fromTo("#rng3",{opacity:0,scale:1.8,transformOrigin:"50% 50%"},{opacity:1,scale:1,duration:.35,ease:"power3.out"},31.95);')
lab('k13','عبري فازت',30.8,33.4,900,size=120,bg=CORAL,rot=-2)
lab('k14','فلا تدخل هذه الجولة',31.9,33.4,1110,size=84,bg=None,color=INK,rot=0)
# 10 أرسل
photo('sh',R+'/mosque.mp4',33.4,36.0,80,250,880,660,rot=-1.5,ss=1,enter='cut',exit='none')
lab('k15','أرسلها لأهل ولايتك',33.45,36.0,920,size=92,bg=NAVY,rot=-1.5)
av=''.join(f'<circle id="sa{k}" cx="{x}" cy="{y}" r="36" fill="{c}" stroke="#fbf6ea" stroke-width="6"/>' for k,(x,y,c) in enumerate([(90,60,TQ),(260,130,GOLD),(430,60,CORAL),(600,130,NAVY),(760,60,TQ)]))
v.add(f'<svg id="sd" style="position:absolute;left:70px;top:1110px;z-index:16" width="850" height="200"><path d="M90 60 L260 130 L430 60 L600 130 L760 60" fill="none" stroke="{INK}" stroke-width="5" stroke-dasharray="12 12"/>{av}</svg>','tl.set("#sd",{opacity:0},0);tl.set("#sd",{opacity:1},34.1);'+''.join(f'tl.fromTo("#sa{k}",{{scale:0,transformOrigin:"50% 50%"}},{{scale:1,duration:.25,ease:"back.out(2)"}},{34.15+k*.15:.2f});' for k in range(5))+'tl.set("#sd",{opacity:0},36);')
# 11 صوت واحد
v.add(f'<div id="s11" style="position:absolute;left:110px;top:420px;width:760px;height:520px;z-index:14"><div id="y1" class="yb" style="top:40px;width:560px;background:{NAVY}"></div><div id="y2" class="yb" style="top:260px;width:560px;background:{CORAL}"></div><div id="y3" class="yb" style="top:260px;right:580px;width:80px;background:{HL};border:6px dashed {INK}"></div></div>',v.window('s11',36.0,38.68,enter='cut',exit='none')+'tl.fromTo("#y1",{scaleX:0},{scaleX:1,duration:.35},36.02);tl.fromTo("#y2",{scaleX:0},{scaleX:1,duration:.35},36.1);tl.fromTo("#y3",{opacity:0,x:-120},{opacity:1,x:0,duration:.35,ease:"back.out(1.6)"},36.5);tl.to("#y2",{y:-220,duration:.5,ease:"power2.inOut"},37.32);tl.to("#y3",{y:-220,duration:.5,ease:"power2.inOut"},37.32);tl.to("#y1",{y:220,duration:.5,ease:"power2.inOut"},37.32);')
lab('k16','صوت واحد',36.04,38.68,960,size=130,rot=-2)
lab('k17','قد يغيّر الترتيب',36.96,38.68,1160,size=90,bg=None,color=INK,rot=0)
# 12 ما ولايتك
v.add(f'<div id="map2" class="map"><svg width="800" height="940" viewBox="0 0 {M["W"]} {M["H"]}">{pth("q")}</svg></div>',v.window('map2',38.68,END+.5,enter='cut',exit='none')+'tl.fromTo("#map2",{scale:1.08},{scale:1,duration:1.5,ease:"power2.out"},38.68);')
lab('k18','ما ولايتك؟',38.72,END+.5,1010,size=150,bg=CORAL,rot=-2)
words=clean_words(json.load(open(S+'/thu/words.json'))['words'])
words=[w for w in words if not any(c.isascii() and c.isalpha() for c in w[0])]
words=apply_subs(words,[(['خمسة','وعشرين','ولاية'],'٢٥ ولاية'),(['بثمانية','أصوات'],'بـ٨ أصوات'),(['أربعة','أصوات'],'٤ أصوات'),(['واحد','وعشرين','ديسمبر'],'٢١ ديسمبر')])
v.accent='#F3B994'; v.subtitles(group2(words),END); v.accent=ACC; v.endcard(END); v.pills_from(2.0)
for f,t,vol in [('2369',1.95,.08),('1492',3.6,.07),('3005',3.95,.08),('1489',6.2,.08),('2364',7.28,.1),('2870',8.05,.06),('2354',9.65,.07),('2354',10.1,.06),('2354',10.6,.06),('1530',13.45,.08),('2995',14.2,.1),('1490',17.6,.08),('3005',18.35,.08),('2358',20.3,.07),('2358',21.2,.06),('1530',22.98,.08),('2369',24.56,.08),('2995',27.3,.09),('1530',30.74,.08),('1492',33.35,.06),('2357',34.2,.07),('3005',36.5,.08),('1489',37.3,.07),('2364',38.7,.08),('1492',END-.1,.06)]:
    v.sfx(f'{X}/{f}.mp3',t,vol)
css=f'''.photo{{position:relative;background:#fbf8f1;box-shadow:0 24px 34px rgba(60,35,10,.4)}}
.tape{{position:absolute;width:170px;height:50px;background:rgba(240,232,200,.85);box-shadow:0 2px 4px rgba(0,0,0,.15);transform:rotate(-4deg);z-index:3}}
.ptag{{position:absolute;right:30px;top:30px;background:#fbf6ea;padding:6px 22px 10px;font-family:Tajawal;font-weight:700;font-size:36px;color:{INK};direction:rtl;z-index:4}}
.lab{{display:inline-block;font-family:Cairo;font-weight:800;direction:rtl;white-space:nowrap;line-height:1.35}}
.hlt{{background-image:linear-gradient(transparent 50%,{HL} 50%,{HL} 92%,transparent 92%);background-repeat:no-repeat;background-position:100% 0;padding:0 10px}}
.map{{position:absolute;left:130px;top:240px;width:800px;height:940px;z-index:10}}
.brow{{position:absolute;left:0;right:0;height:210px;direction:rtl}}
.bn{{font-family:Cairo;font-weight:800;font-size:72px;color:{INK};line-height:1.5}}
.bt{{margin-top:14px;display:flex;align-items:center;gap:26px}}
.bar{{height:84px;border-radius:8px;transform-origin:100% 50%;box-shadow:0 8px 12px rgba(0,0,0,.2)}}
.bv{{font-family:Cairo;font-weight:800;font-size:96px;line-height:1;color:{INK}}}
.stw{{position:absolute;left:120px;top:910px;width:740px;text-align:center;transform:rotate(-6deg);z-index:32}}
.stamp{{display:inline-block;font-family:Cairo;font-weight:800;font-size:120px;line-height:1.3;color:{CORAL};border:12px solid {CORAL};border-radius:24px;padding:0 40px 14px;background:rgba(251,246,234,.92);direction:rtl;white-space:nowrap}}
.card{{position:relative;background:#fffdf8;border-radius:8px;box-shadow:0 24px 36px rgba(60,35,10,.35)}}
.ch{{position:absolute;left:0;right:0;top:30px;text-align:center;font-family:Tajawal;font-weight:700;font-size:44px;color:#6b6457}}
.crow{{position:absolute;right:60px;left:60px;height:120px;direction:rtl;display:flex;align-items:center;gap:28px}}
.av{{width:92px;height:92px;border-radius:50%}}.ct{{font-family:Cairo;font-weight:800;font-size:76px;color:{INK};line-height:1.2}}
.lined{{background-image:repeating-linear-gradient(#fffdf8 0 96px,#d7e3ea 96px 99px)}}
.ritem{{position:absolute;right:60px;left:40px;height:120px;display:flex;align-items:center;gap:26px;direction:rtl;font-family:Cairo;font-weight:800;font-size:66px;color:{INK};white-space:nowrap}}
.rn{{width:88px;height:88px;border-radius:50%;background:{CORAL};color:#fff;display:flex;align-items:center;justify-content:center;font-size:54px;line-height:1;padding-bottom:8px;flex:none}}
.nw{{position:absolute;left:200px;top:900px;transform:rotate(3deg);z-index:34}}
.note{{width:620px;background:{HL};padding:20px 20px 28px;text-align:center;direction:rtl;font-family:Cairo;font-weight:800;color:{INK};box-shadow:0 20px 26px rgba(60,35,10,.35)}}
.yb{{position:absolute;right:0;height:170px;border-radius:12px;transform-origin:100% 50%}}
'''
bg='''<img class="abs" src="assets/media/paper.jpg" style="width:1080px;height:1920px"/>
<div id="pill-me" class="pill">أ. هيثم الجهوري</div><div id="pill-se" class="pill"><span class="dot">ح</span>حكاية من عُمان</div><div id="season" style="display:none"></div>'''
v.write(css,bg,VO); print('ok',DUR)
