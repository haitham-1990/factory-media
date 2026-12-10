import sys, json, os, shutil, subprocess
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # hfb.py في templates/naser
from hfb import *
S = os.path.dirname(os.path.abspath(__file__))  # مجلد العمل: raw/ sfx/ vo3.mp3 words3.json paper.jpg map.json
R = S + '/raw'; SFX = S + '/sfx'; P = S + '/proj'
VO = 40.90; END = 41.3; OLD_END = 38.15; DUR = END + 3.0
ACC = '#C0806F'; CORAL = '#B5674F'; NAVY = '#102A43'; TQ = '#2CB1BC'; GOLD = '#D9A441'; INK = '#1b1b1b'; HL = '#F2D04B'
v = Video(P, 'D', DUR, ACC)
shutil.copy(S + '/vo3.mp3', P + '/assets/vo.mp3')
shutil.copy(S + '/paper.jpg', P + '/assets/media/paper.jpg')
M = json.load(open(S + '/map.json'))

def photo(eid, src, t0, t1, x, y, w, h, rot=-1.5, ss=0.0, tag=None, enter='drop', exit='fade', name=None, extra=''):
    m = v.prep_video(src, name or eid, w, h, t1 - t0 + 2.5, ss=ss)
    still = f'{P}/assets/media/{name or eid}0.jpg'
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', f'{P}/{m}', '-frames:v', '1', '-q:v', '2', still], check=True)
    t = f'<div class="ptag">{tag}</div>' if tag else ''
    v.add(f'''<div id="{eid}" class="photo" style="left:{x}px;top:{y}px;width:{w+28}px;height:{h+28}px;transform:rotate({rot}deg)">
<img src="assets/media/{name or eid}0.jpg" style="position:absolute;left:14px;top:14px;width:{w}px;height:{h}px;object-fit:cover"/>
<video id="{eid}v" class="clip" src="{m}" muted playsinline data-start="{t0:.2f}" data-duration="{t1-t0:.2f}" data-track-index="2" style="position:absolute;left:14px;top:14px;width:{w}px;height:{h}px;object-fit:cover"></video>
<div class="tape" style="left:{w/2-80:.0f}px;top:-22px;transform:rotate(-4deg)"></div>{t}{extra}</div>''', v.window(eid, t0, t1, enter=enter, exit=exit))

def label(eid, text, t0, t1, x, y, size=78, bg=INK, color='#fff', rot=-1.0, w=None, enter='pop'):
    ww = f'width:{w}px;' if w else ''
    v.add(f'<div id="{eid}" class="lab" style="left:{x}px;top:{y}px;{ww}font-size:{size}px;background:{bg};color:{color};transform:rotate({rot}deg)">{text}</div>',
          f'tl.set("#{eid}",{{opacity:0}},0);' +
          (f'tl.fromTo("#{eid}",{{opacity:0,clipPath:"inset(0% 0% 0% 100%)"}},{{opacity:1,clipPath:"inset(0% 0% 0% 0%)",duration:.35,ease:"power3.out"}},{t0:.3f});' if enter == 'wipe' else
           f'tl.fromTo("#{eid}",{{opacity:0,scale:1.25,y:-20}},{{opacity:1,scale:1,y:0,duration:.35,ease:"back.out(1.7)"}},{t0:.3f});') +
          (f'tl.to("#{eid}",{{opacity:0,duration:.2}},{t1-0.2:.3f});tl.set("#{eid}",{{opacity:0}},{t1:.3f});' if t1 else ''))

def hl(eid, t):  # yellow highlighter sweep on a span
    v.js.append(f'tl.set("#{eid}",{{backgroundSize:"0% 100%"}},0);tl.to("#{eid}",{{backgroundSize:"100% 100%",duration:.35,ease:"power2.out"}},{t:.3f});')

# ---------- map svg ----------
cols = ['#2CB1BC', '#1F7F8A', '#D9A441', '#B5674F', '#3E8E7E', '#E2B868', '#2A6F97', '#C98B5A', '#5FA8A0', '#9C5B45', '#2CB1BC']
paths = ''.join(f'<path id="g{i}" d="{f["d"]}" fill="{cols[i]}" stroke="#fbf6ea" stroke-width="4" stroke-linejoin="round"/>' for i, f in enumerate(M['feats']))
pins = ''.join(f'<g id="p{k}" transform="translate({x:.1f},{y:.1f})"><circle r="11" fill="{INK}" stroke="#fbf6ea" stroke-width="4"/></g>' for k, (n, (x, y)) in enumerate(M['pins'].items()))
v.add(f'''<div id="mapw" class="abs" style="left:140px;top:250px;width:800px;height:940px;z-index:10;filter:drop-shadow(0 18px 18px rgba(60,35,10,.35))"><svg width="800" height="940">{paths}<g id="pins">{pins}</g></svg></div>''')
# order of reveal (north->south roughly)
order = [0, 2, 1, 3, 9, 8, 10, 7, 6, 5, 4]
js = ['tl.set("#mapw",{opacity:0},0);tl.set("#mapw",{opacity:1},2.7);']
for k, i in enumerate(order):
    js.append(f'tl.fromTo("#g{i}",{{opacity:0,scale:.6,transformOrigin:"{M["feats"][i]["c"][0]:.0f}px {M["feats"][i]["c"][1]:.0f}px"}},{{opacity:1,scale:1,duration:.32,ease:"back.out(1.8)"}},{2.82 + k*0.13:.3f});')
for k in range(len(M['pins'])):
    js.append(f'tl.fromTo("#p{k}",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:.25,ease:"back.out(2.5)"}},{6.3 + k*0.04:.3f});')
# scene 3: push map back ; scene 4 hide ; scene 8 return
js.append('tl.to("#mapw",{scale:.5,y:-150,opacity:.28,duration:.6,ease:"power3.inOut"},9.25);')
js.append('tl.to("#mapw",{opacity:0,duration:.25},11.6);')
js.append('tl.set("#mapw",{scale:.82,y:-40},36.0);tl.to("#mapw",{opacity:1,duration:.35},36.2);')
js.append('tl.to("#pins circle",{attr:{r:15},duration:.3,yoyo:true,repeat:3,ease:"sine.inOut"},36.6);')
js.append('tl.set("#mapw",{opacity:0},38.4);')
v.js.append('\n'.join(js))

# ---------- S1 hook ----------
photo('h1', R + '/fort.mp4', 0, 2.7, 96, 250, 860, 700, rot=-2, ss=8, enter='cut', tag='صورة تعبيرية من عُمان')
v.add(f'<div id="hk1" class="big" style="left:90px;top:1000px;width:900px"><span class="lab2" style="background:{INK};color:#fff">ولايتك</span></div>',
      'tl.set("#hk1",{opacity:1},0);tl.to("#hk1",{opacity:0,duration:.2},2.5);tl.set("#hk1",{opacity:0},2.7);')
v.add(f'<div id="hk2" class="big" style="left:90px;top:1222px;width:900px;font-size:74px;color:{INK}">تستحق <span id="hkh" class="hlt">حلقة كاملة</span>؟</div>',
      'tl.set("#hk2",{opacity:1},0);tl.to("#hk2",{opacity:0,duration:.2},2.5);tl.set("#hk2",{opacity:0},2.7);')
hl('hkh', 1.55)

# ---------- S2 map + 11 ----------
v.add(f'<div id="n11" class="big" style="left:560px;top:880px;width:400px;font-size:150px;color:{CORAL};line-height:1">{ar(11)}</div>',
      'tl.set("#n11",{opacity:0},0);tl.fromTo("#n11",{opacity:0,scale:.4},{opacity:1,scale:1,duration:.4,ease:"back.out(2)"},3.5);tl.to("#n11",{opacity:0,duration:.2},7.5);tl.set("#n11",{opacity:0},7.7);')
label('l2a', 'محافظة', 4.08, 7.7, 610, 1050, size=58, rot=-2)
label('l2b', 'ولكل ولاية <span id="hk3" class="hlt" style="color:#fff">حكاية</span>', 7.68, 9.2, 380, 960, size=64, rot=-2)
v.js.append(f'tl.set("#hk3",{{backgroundSize:"0% 100%"}},0);tl.to("#hk3",{{backgroundSize:"100% 100%",duration:.35}},8.44);')
v.add(f'<style>#hk3{{background-image:linear-gradient({CORAL},{CORAL});background-repeat:no-repeat;padding:0 10px}}</style>')

# ---------- S3 you choose ----------
v.add(f'<div id="s3a" class="big" style="left:90px;top:640px;width:900px;font-size:84px;color:{INK}">الحلقة القادمة…</div>',
      'tl.set("#s3a",{opacity:0},0);tl.fromTo("#s3a",{opacity:0,y:30},{opacity:1,y:0,duration:.3,ease:"power3.out"},9.4);tl.to("#s3a",{opacity:0,duration:.2},11.65);tl.set("#s3a",{opacity:0},11.85);')
v.add(f'<div id="s3b" class="big" style="left:90px;top:800px;width:900px;font-size:120px;color:{INK}"><span class="lab2" style="background:{CORAL};color:#fff">أنتم</span> تختارونها</div>',
      'tl.set("#s3b",{opacity:0},0);tl.fromTo("#s3b",{opacity:0,scale:1.3},{opacity:1,scale:1,duration:.35,ease:"back.out(1.6)"},10.56);tl.to("#s3b",{opacity:0,duration:.2},11.65);tl.set("#s3b",{opacity:0},11.85);')

# ---------- S4 comments ----------
rows = [('صحار', 12.55), ('نزوى', 13.05), ('صلالة', 13.45), ('صور', 13.85), ('عبري', 14.2)]
rh = ''
for k, (n, t) in enumerate(rows):
    rh += f'<div id="cr{k}" class="crow" style="top:{130 + k*120}px"><div class="av av{k%3}"></div><div class="cbody"><div class="cuser">متابع {ar(k+1)}</div><div class="ctext" id="ct{k}">{n}</div></div></div>'
v.add(f'<div id="s4" class="card" style="left:120px;top:400px;width:840px;height:780px;transform:rotate(1deg)"><div class="chead">التعليقات</div>{rh}<div class="tape" style="left:330px;top:-22px"></div></div>',
      v.window('s4', 11.85, 15.1, enter='drop') + ''.join(
          f'tl.fromTo("#cr{k}",{{opacity:0,x:-60}},{{opacity:1,x:0,duration:.28,ease:"power3.out"}},{t:.3f});' for k, (n, t) in enumerate(rows)) +
      'tl.fromTo("#ct0",{clipPath:"inset(0% 0% 0% 100%)"},{clipPath:"inset(0% 0% 0% 0%)",duration:.45,ease:"steps(4)"},12.6);')
label('l4', 'اكتب اسم ولايتك في التعليقات', 11.92, 15.1, 95, 250, size=58, rot=-1.5, enter='wipe')
label('l4b', 'اسم الولاية فقط', 13.92, 15.1, 560, 1205, size=54, bg=CORAL, rot=3)

# ---------- S5a bars ----------
bars = [('صحار', 92), ('نزوى', 78), ('صلالة', 64), ('صور', 51), ('عبري', 37)]
bh = ''
for k, (n, val) in enumerate(bars):
    bh += f'<div class="brow" style="top:{k*120}px"><div class="bname">{n}</div><div class="btrack"><div id="bb{k}" class="bar" style="width:{val*5.2:.0f}px;background:{CORAL if k==0 else NAVY}"></div></div></div>'
v.add(f'<div id="s5" class="abs" style="left:90px;top:470px;width:900px;height:640px;z-index:14">{bh}<div id="crown" class="crown">★</div><div class="ptag" style="left:auto;right:10px;bottom:-60px">مثال توضيحي</div></div>',
      v.window('s5', 15.2, 19.95, enter='fade') + ''.join(
          f'tl.fromTo("#bb{k}",{{scaleX:0,transformOrigin:"100% 50%"}},{{scaleX:1,duration:1.2,ease:"power3.out"}},{15.4 + k*0.1:.3f});' for k in range(5)) +
      'tl.fromTo("#crown",{opacity:0,scale:0,rotation:-40},{opacity:1,scale:1,rotation:0,duration:.4,ease:"back.out(2.5)"},16.56);')
label('l5', 'الولاية الأكثر ذكرًا', 15.25, 19.95, 120, 280, size=70, rot=-1.5, enter='wipe')
v.add(f'<div id="stamp" class="stamp" style="left:260px;top:950px">حلقة خاصة</div>',
      'tl.set("#stamp",{opacity:0},0);tl.fromTo("#stamp",{opacity:0,scale:2.2,rotation:-18},{opacity:1,scale:1,rotation:-7,duration:.3,ease:"power4.out"},17.92);tl.to("#stamp",{opacity:0,duration:.2},19.75);tl.set("#stamp",{opacity:0},19.95);')
label('l5b', 'في «حكاية من عُمان»', 18.76, 19.95, 330, 1180, size=50, bg=NAVY, rot=2)

# ---------- S5b history / places / stories ----------
photo('ph1', R + '/fort.mp4', 19.95, 23.75, 90, 250, 560, 380, rot=-3, ss=22, name='fort2', tag='تاريخها')
photo('ph2', R + '/wadi.mp4', 20.6, 23.75, 420, 560, 560, 380, rot=3, ss=1, tag='أماكنها')
photo('ph3', R + '/dhow.mp4', 21.65, 23.75, 110, 870, 560, 380, rot=-2, ss=3, tag='قصصها')
v.add('<style>#ph1 .ptag{left:-14px!important;right:auto!important}</style>')
for e in ['ph1', 'ph2', 'ph3']:
    v.add(f'<style>#{e} .ptag{{font-size:46px;padding:6px 26px 12px;background:{INK};color:#fff;left:auto;right:-14px;bottom:-26px;font-family:Cairo;font-weight:800}}</style>')

# ---------- S6 rules ----------
items = [('١', 'صوت واحد لكل حساب', 25.04), ('٢', 'التعليق المكرر لا يُحتسب', 26.72), ('٣', 'آخر موعد للتصويت:', 28.64)]
ih = ''.join(f'<div id="ri{k}" class="ritem" style="top:{200 + k*150}px"><span class="rnum">{n}</span>{t}</div>' for k, (n, t, s) in enumerate(items))
v.add(f'<div id="s6" class="card lined" style="left:110px;top:300px;width:860px;height:820px;transform:rotate(-1deg)">{ih}<div class="tape" style="left:340px;top:-22px"></div></div>',
      v.window('s6', 23.8, 31.0, enter='drop') + ''.join(
          f'tl.fromTo("#ri{k}",{{opacity:0,x:50}},{{opacity:1,x:0,duration:.3,ease:"power3.out"}},{s:.3f});' for k, (n, t, s) in enumerate(items)))
label('l6', 'قواعد التصويت', 23.82, 31.0, 300, 250, size=74, rot=-2, enter='wipe')
v.add(f'<div id="date" class="note" style="left:300px;top:950px"><div style="font-size:52px;font-family:Tajawal;font-weight:700">الإثنين</div><div style="font-size:110px;line-height:1.05">{ar(14)} ديسمبر</div><div style="font-size:40px;font-family:Tajawal;font-weight:700;margin-top:14px">الساعة <span dir="ltr">{ar(11)}:{ar(59)}</span> مساءً</div></div>',
      'tl.set("#date",{opacity:0},0);tl.fromTo("#date",{opacity:0,y:-160,rotation:-12},{opacity:1,y:0,rotation:4,duration:.5,ease:"back.out(1.4)"},30.0);tl.to("#date",{opacity:0,y:40,duration:.2},30.25);tl.set("#date",{opacity:0},30.45);')

label('l6r', 'النتيجة يوم الخميس', 30.45, 31.0, 220, 960, size=72, bg=NAVY, rot=-3)
# ---------- S7 share ----------
photo('s7p', R + '/nizwa.mp4', 31.0, 36.15, 110, 250, 820, 520, rot=-1.5, ss=0.5, tag='سوق نزوى', enter='slide')
label('l7', 'تريد أن تفوز ولايتك؟', 31.1, 36.15, 150, 840, size=72, bg=CORAL, rot=-2)
# share diagram
avs = ''.join(f'<circle id="sa{k}" cx="{x}" cy="{y}" r="38" fill="{c}" stroke="#fbf6ea" stroke-width="6"/>' for k, (x, y, c) in enumerate([(120, 70, TQ), (300, 40, GOLD), (480, 60, CORAL), (660, 40, NAVY), (820, 80, TQ)]))
v.add(f'''<svg id="s7d" class="abs" style="left:90px;top:960px;z-index:16" width="900" height="240">
<path id="arc" d="M 450 230 C 300 120, 200 120, 120 110" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="10 10" opacity=".5"/>
<path d="M 450 230 C 600 120, 700 120, 820 120" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="10 10" opacity=".5"/>
{avs}<g id="plane" transform="translate(450,215)"><path d="M -34 0 L 34 -22 L 10 24 L 2 6 Z" fill="{CORAL}" stroke="{INK}" stroke-width="3"/></g></svg>''',
      'tl.set("#s7d",{opacity:0},0);tl.set("#s7d",{opacity:1},32.4);' + ''.join(f'tl.fromTo("#sa{k}",{{opacity:0,scale:0,transformOrigin:"50% 50%"}},{{opacity:1,scale:1,duration:.25,ease:"back.out(2.5)"}},{33.1 + k*0.14:.3f});' for k in range(5)) +
      'tl.fromTo("#plane",{x:0,y:0,rotation:-10},{x:-260,y:-130,rotation:-25,duration:.9,ease:"power2.inOut"},32.45);tl.to("#plane",{x:300,y:-120,rotation:15,duration:.9,ease:"power2.inOut"},33.4);tl.set("#s7d",{opacity:0},36.15);')
label('l7b', 'أرسل المنشور لأصدقائك وأهل ولايتك', 32.4, 36.15, 80, 1210, size=50, rot=1, enter='wipe')

# ---------- S8 question ----------
v.add(f'<div id="s8" class="big" style="left:90px;top:1060px;width:900px;font-size:120px;color:{INK}">ما <span id="s8h" class="hlt">ولايتك</span>؟</div>',
      'tl.set("#s8",{opacity:0},0);tl.fromTo("#s8",{opacity:0,scale:1.3},{opacity:1,scale:1,duration:.35,ease:"back.out(1.6)"},36.5);tl.set("#s8",{opacity:0},38.4);')
hl('s8h', 37.12)

# ---------- subtitles ----------
words = [(w['text'], w['start'], w['end']) for w in json.load(open(S + '/words3.json'))['words']]
v.subtitles(group(words, 4), END)
v.endcard(END)
for f, t, vol in [('1492', 2.62, 0.08), ('3005', 2.85, 0.06), ('3005', 3.5, 0.07), ('2364', 6.3, 0.05), ('1530', 9.2, 0.07), ('3005', 10.56, 0.07),
                  ('1530', 11.85, 0.07), ('2354', 12.55, 0.07), ('2354', 13.45, 0.05), ('1489', 15.2, 0.07), ('2870', 16.56, 0.07), ('2364', 17.92, 0.08),
                  ('3102', 19.95, 0.07), ('3102', 20.6, 0.06), ('3102', 21.65, 0.06), ('1530', 23.8, 0.07), ('2369', 25.04, 0.06), ('2369', 26.72, 0.06),
                  ('2369', 28.64, 0.06), ('2995', 30.0, 0.08), ('1492', 31.0, 0.07), ('1489', 32.45, 0.07), ('2357', 33.1, 0.06), ('3005', 36.5, 0.07), ('1492', OLD_END, 0.07)]:
    v.sfx(f'{SFX}/{f}.mp3', t, vol)

css = f'''
.photo{{position:absolute;background:#fbf8f1;box-shadow:0 22px 30px rgba(60,35,10,.38);z-index:12}}
.tape{{position:absolute;width:170px;height:50px;background:rgba(240,232,200,.82);box-shadow:0 2px 4px rgba(0,0,0,.15);z-index:3}}
.ptag{{position:absolute;left:14px;bottom:-18px;background:#fbf6ea;padding:4px 18px 8px;font-family:Tajawal;font-weight:700;font-size:30px;color:{INK};box-shadow:0 6px 10px rgba(0,0,0,.2);direction:rtl;white-space:nowrap;z-index:4}}
.lab{{position:absolute;font-family:Cairo;font-weight:800;padding:4px 30px 14px;direction:rtl;white-space:nowrap;z-index:30;line-height:1.35;box-shadow:0 10px 18px rgba(0,0,0,.25)}}
.lab2{{font-family:Cairo;font-weight:800;padding:0 30px 10px;display:inline-block;transform:rotate(-2deg)}}
.big{{position:absolute;direction:rtl;text-align:center;font-family:Cairo;font-weight:800;font-size:150px;line-height:1.3;z-index:30;white-space:nowrap}}
.hlt{{background-image:linear-gradient(transparent 55%,{HL} 55%,{HL} 92%,transparent 92%);background-repeat:no-repeat;padding:0 8px}}
.card{{position:absolute;background:#fffdf8;border-radius:8px;box-shadow:0 24px 36px rgba(60,35,10,.35);z-index:12}}
.chead{{position:absolute;left:0;right:0;top:40px;text-align:center;font-family:Tajawal;font-weight:700;font-size:42px;color:#6b6457;direction:rtl}}
.chead:after{{content:"";position:absolute;left:60px;right:60px;top:70px;height:2px;background:#e4dccb}}
.crow{{position:absolute;right:50px;left:50px;height:120px;direction:rtl;display:flex;align-items:center;gap:26px}}
.av{{width:92px;height:92px;border-radius:50%;flex:none}}
.av0{{background:{TQ}}}.av1{{background:{GOLD}}}.av2{{background:{NAVY}}}
.cbody{{display:flex;flex-direction:column}}
.cuser{{font-family:Tajawal;font-weight:700;font-size:30px;color:#8a8272}}
.ctext{{font-family:Cairo;font-weight:800;font-size:60px;color:{INK};line-height:1.15}}
.brow{{position:absolute;left:0;right:0;height:100px;direction:rtl;display:flex;align-items:center;gap:24px}}
.bname{{width:220px;text-align:right;font-family:Cairo;font-weight:800;font-size:58px;color:{INK}}}
.btrack{{flex:1;height:72px;display:flex;justify-content:flex-start}}
.bar{{height:72px;border-radius:6px;box-shadow:0 8px 12px rgba(0,0,0,.2)}}
.crown{{position:absolute;right:250px;top:-74px;width:90px;text-align:center;font-size:84px;color:{GOLD};text-shadow:0 4px 0 {INK}}}
.stamp{{position:absolute;width:560px;white-space:nowrap;text-align:center;font-family:Cairo;font-weight:800;font-size:96px;color:{CORAL};border:10px solid {CORAL};border-radius:24px;padding:0 10px 16px;z-index:32;direction:rtl;background:rgba(251,246,234,.85)}}
.lined{{background-image:repeating-linear-gradient(#fffdf8 0 96px,#d7e3ea 96px 99px)}}
.ritem{{position:absolute;right:60px;left:60px;height:120px;display:flex;align-items:center;gap:26px;direction:rtl;font-family:Cairo;font-weight:800;font-size:58px;color:{INK};white-space:nowrap}}
.rnum{{width:84px;height:84px;border-radius:50%;background:{CORAL};color:#fff;display:flex;align-items:center;justify-content:center;font-size:52px;padding-bottom:8px;flex:none}}
.note{{position:absolute;width:480px;background:{HL};padding:24px 20px 30px;text-align:center;direction:rtl;font-family:Cairo;font-weight:800;color:{INK};box-shadow:0 20px 26px rgba(60,35,10,.35);z-index:34}}
'''
bg = f'''<img class="abs" src="assets/media/paper.jpg" style="width:1080px;height:1920px"/>
<div id="pill-me" class="pill">أ. هيثم الجهوري</div>
<div id="pill-se" class="pill"><span class="dot">ح</span>حكاية من عُمان</div>
<div id="season" style="display:none"></div><div id="clock" style="display:none"></div>'''
v.write(css, bg, VO)
print('ok', DUR)

# ---------- remap old (first take) timeline to the new voice ----------
import re, bisect
AN = [(0,0),(2.53,2.53),(2.78,2.78),(4.08,4.08),(4.77,4.8),(6.28,6.24),(7.68,7.84),(8.44,8.48),(9.0,9.16),(9.4,9.6),(10.56,10.72),(11.68,11.88),(11.92,12.144),
(13.0,13.173),(13.92,14.08),(15.0,15.28),(15.25,15.57),(16.56,16.88),(17.04,17.57),(17.92,18.32),(18.76,19.36),(20.12,20.64),(20.68,21.33),(21.72,22.32),
(23.68,24.16),(23.82,24.46),(25.04,25.68),(26.72,27.28),(28.56,29.4),(28.64,29.44),(30.0,30.72),(30.96,33.69),(31.1,33.76),(32.4,35.09),(34.56,37.57),
(36.08,39.08),(36.52,39.63),(37.12,40.16),(37.84,40.96),(38.15,41.3),(41.15,44.3)]
xs=[a for a,_ in AN]; ys=[b for _,b in AN]
def T(t):
    if t<=0: return t
    i=min(max(bisect.bisect_right(xs,t)-1,0),len(xs)-2)
    return ys[i]+(t-xs[i])*(ys[i+1]-ys[i])/(xs[i+1]-xs[i])
h=open(P+'/index.html').read()
head,scr=h.split('<script>\nconst star',1)
out=[]
for line in scr.split('\n'):
    if 'tl.' in line and not any(k in line for k in ('#sub','#end','#pill','tl.set({},{}')):
        line=re.sub(r',(\d+(?:\.\d+)?)\);', lambda m: ',%.3f);'%T(float(m.group(1))), line)
    out.append(line)
scr='\n'.join(out)
def fix(m):
    tag=m.group(0)
    if 'id="vo"' in tag or 'data-composition-id' in tag: return tag
    st=float(re.search(r'data-start="([\d.]+)"',tag).group(1)); du=float(re.search(r'data-duration="([\d.]+)"',tag).group(1))
    ns=T(st)
    nd=(T(st+du)-ns) if '<video' in tag else min(du, DUR-ns-0.05)
    tag=re.sub(r'data-start="[\d.]+"','data-start="%.2f"'%ns,tag); tag=re.sub(r'data-duration="[\d.]+"','data-duration="%.2f"'%nd,tag)
    return tag
head=re.sub(r'<(?:video|audio)[^>]*data-start="[^"]*"[^>]*>',fix,head)
open(P+'/index.html','w').write(head+'<script>\nconst star'+scr)
print('remapped')
