import sys, json, os, random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from hfb import *
S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = S + '/mon/raw'; SFX = S + '/sfx'; P = S + '/mon/proj'
VO = 55.36; END = 55.6; DUR = END + 3.0
GOLD = '#D9A441'; TQ = '#2CB1BC'; CORAL = '#E76F51'
v = Video(P, 'C', DUR, GOLD)
shutil.copy(S + '/mon/vo.mp3', P + '/assets/vo.mp3')

def frame(eid, src, t0, t1, kind='img', x=140, y=250, w=800, h=600, enter='glow', exit='fade', ss=0, hdr=False, name=None, tag=None, glow=GOLD):
    name = name or eid
    if kind == 'video':
        m = v.prep_video(src, name, w, h, t1 - t0 + 0.6, ss=ss, hdr=hdr)
        inner = f'<video id="{eid}v" class="clip" src="{m}" muted playsinline data-start="{t0:.2f}" data-duration="{t1-t0:.2f}" data-track-index="2" style="width:{w}px;height:{h}px;object-fit:cover;display:block"></video>'
    else:
        m = v.prep_img(src, name, w, h)
        inner = f'<img id="{eid}i" src="{m}" style="width:{w}px;height:{h}px;object-fit:cover;display:block"/>'
    t = f'<div class="tag">{tag}</div>' if tag else ''
    v.add(f'<div id="{eid}" class="lf" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;box-shadow:0 0 0 3px {glow},0 0 50px {glow}88,0 0 120px {glow}33">{inner}{t}</div>',
          v.window(eid, t0, t1, enter=enter, exit=exit) + (f'\ntl.fromTo("#{eid}i",{{scale:1.1}},{{scale:1.0,duration:{t1-t0:.2f},ease:"none"}},{t0:.3f});' if kind == 'img' else ''))

def light(eid, text, t0, t1, y, size=76, color='#F8F5F0', x=140, w=700, weight=800, fam='Cairo', glow=GOLD, enter='words'):
    html = f'<div id="{eid}" class="lt" style="left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;color:{color};font-family:{fam};font-weight:{weight};text-shadow:0 0 18px {glow}aa,0 0 40px {glow}55">{text}</div>'
    js = [f'tl.set("#{eid}",{{opacity:0}},0);',
          f'tl.fromTo("#{eid}",{{opacity:0,filter:"blur(8px)"}},{{opacity:1,filter:"blur(0px)",duration:0.2,ease:"power4.out"}},{t0:.3f});']
    if t1 is not None:
        js.append(f'tl.to("#{eid}",{{opacity:0,filter:"blur(6px)",duration:0.18,ease:"power2.in"}},{t1-0.18:.3f});tl.set("#{eid}",{{opacity:0}},{t1:.3f});')
    v.add(html, '\n'.join(js))

def counter(eid, a, b, t0, dur, y, size=150, suffix='', prefix='', color=GOLD, t1=None, x=140, w=700, ease='power3.out'):
    html = f'<div id="{eid}" class="lt" style="left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;color:{color};font-family:Cairo;font-weight:800;text-shadow:0 0 24px {color}aa"><span>{prefix}</span><span id="{eid}n">{ar(a)}</span><span>{suffix}</span></div>'
    js = f'''tl.set("#{eid}",{{opacity:0}},0);tl.set("#{eid}",{{opacity:1}},{t0:.3f});
(function(){{const o={{v:{a}}};tl.to(o,{{v:{b},duration:{dur},ease:"{ease}",onUpdate:()=>{{document.getElementById("{eid}n").textContent=String(Math.round(o.v)).replace(/\\d/g,d=>"٠١٢٣٤٥٦٧٨٩"[d])}}}},{t0:.3f});}})();'''
    if t1: js += f'\ntl.to("#{eid}",{{opacity:0,duration:0.2}},{t1-0.2:.3f});tl.set("#{eid}",{{opacity:0}},{t1:.3f});'
    v.add(html, js)

rnd = random.Random(138)
def stars_svg(n, w, h, seed, rmax=2.2):
    r = random.Random(seed)
    return ''.join(f'<circle cx="{r.uniform(0,w):.1f}" cy="{r.uniform(0,h):.1f}" r="{r.uniform(0.6,rmax):.2f}" fill="{"#F8F5F0" if r.random()<0.8 else "#cfe9ff"}" opacity="{r.uniform(0.35,1):.2f}"/>' for _ in range(n))

# ---- 1 hook / cover (full-bleed star trails + title) ----
m = v.prep_video(R + '/40265344.mp4', 'hookbg2', 1080, 1920, 5.6, ss=1.2)
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',P+'/'+m,'-frames:v','1','-q:v','2',P+'/assets/media/hook0.jpg'],check=True)
v.add(f'<div id="hk" class="abs" style="width:1080px;height:1920px;z-index:5"><img src="assets/media/hook0.jpg" class="abs" style="width:1080px;height:1920px;opacity:.75"/><video id="hkv" class="clip" src="{m}" muted playsinline data-start="0" data-duration="5.0" data-track-index="2" style="width:1080px;height:1920px;object-fit:cover;opacity:.75"></video><div class="abs" style="width:1080px;height:1920px;background:radial-gradient(ellipse at 50% 45%,rgba(5,9,15,.15),rgba(5,9,15,.85) 75%)"></div></div>',
      'tl.set("#hk",{opacity:1},0);tl.to("#hk",{opacity:0,duration:0.3},4.7);tl.set("#hk",{opacity:0},5.0);')
v.add(f'<div id="hkt" class="lt" style="left:140px;top:620px;width:700px;font-size:96px;font-family:Cairo;font-weight:800;line-height:1.25;color:#F8F5F0;text-shadow:0 0 30px {GOLD}aa">جسم قطره<br><span style="color:{GOLD}">حتى {ar(1500)} كم</span><br>ومختفي!</div>',
      'tl.set("#hkt",{opacity:1},0);tl.to("#hkt",{opacity:0,filter:"blur(8px)",duration:0.25},4.7);tl.set("#hkt",{opacity:0},4.96);')
v.add(f'<svg id="hkd" class="abs" style="left:700px;top:470px;z-index:30" width="80" height="80"><circle cx="40" cy="40" r="9" fill="{GOLD}"/><circle cx="40" cy="40" r="22" fill="none" stroke="{GOLD}" stroke-width="3" opacity=".6"/></svg>',
      'tl.set("#hkd",{opacity:1},0);tl.fromTo("#hkd",{x:0,y:0},{x:-40,y:24,duration:4.6,ease:"none"},0);tl.set("#hkd",{opacity:0},4.96);')
# ---- 2 millions of stars ----
frame('f2', R + '/27638338.mp4', 4.96, 7.25, kind='video', ss=0.3, enter='iris')
v.add(f'<svg id="dots2" class="abs" style="left:140px;top:250px;z-index:25" width="800" height="600">{stars_svg(260, 800, 600, 5, 2.6)}</svg>',
      'tl.set("#dots2",{opacity:0},0);tl.fromTo("#dots2",{opacity:0,scale:1.2,transformOrigin:"50% 50%"},{opacity:1,scale:1,duration:0.8,ease:"power3.out"},5.76);tl.set("#dots2",{opacity:0},7.25);')
light('l2', 'ملايين النجوم', 5.76, 7.25, 920, size=84)
# ---- 3 October, Holman ----
frame('f3', R + '/dome1.jpg', 7.3, 12.38, tag='صورة تعبيرية')
light('l3a', f'أكتوبر {ar(2026)}', 7.44, 12.38, 920, size=80, color=GOLD)
light('l3b', 'ماثيو هولمان · عالم فلك', 10.0, 12.38, 1030, size=56, weight=700, fam='Tajawal', glow=TQ)
# ---- 4 data, Rubin, Chile ----
frame('f4a', R + '/screen.jpg', 12.4, 13.45, enter='cut', tag='صورة تعبيرية', glow=TQ)
frame('f4b', R + '/dome2.jpg', 13.44, 15.75, enter='cut', tag='صورة تعبيرية')
frame('f4c', R + '/atacama.jpg', 15.74, 16.78, enter='cut', tag='صحراء أتاكاما، تشيلي', glow=TQ)
light('l4a', 'بيانات', 12.64, 13.44, 920, size=80, glow=TQ)
light('l4b', 'مرصد فيرا روبين', 13.92, 16.78, 920, size=80, color=GOLD)
light('l4c', 'تشيلي', 15.76, 16.78, 1040, size=60, weight=700, fam='Tajawal', glow=TQ)
# ---- 5 a small moving dot ----
v.add(f'''<div id="s5" class="abs" style="left:140px;top:250px;width:800px;height:600px;z-index:12;border-radius:26px;overflow:hidden;background:#03060b;box-shadow:0 0 0 3px {GOLD},0 0 50px {GOLD}88"><svg width="800" height="600">{stars_svg(320, 800, 600, 11)}<circle id="mv5" cx="300" cy="320" r="7" fill="{GOLD}"/><circle id="mr5" cx="300" cy="320" r="30" fill="none" stroke="{GOLD}" stroke-width="3"/></svg></div>''',
      v.window('s5', 16.8, 19.92, enter='glow') + '\ntl.fromTo(["#mv5","#mr5"],{attr:{cx:300}},{attr:{cx:420},duration:3.0,ease:"none"},16.85);tl.fromTo("#mr5",{opacity:0,attr:{r:60}},{opacity:1,attr:{r:30},duration:0.4,ease:"power3.out"},17.4);')
light('l5', 'نقطة… تتحرك', 17.08, 19.92, 920, size=84)
# ---- 6 icy, 46x ----
frame('f6', R + '/ice.jpg', 19.96, 21.05, enter='cut', glow=TQ, tag='صورة تعبيرية')
light('l6a', 'جسم جليدي (غالبًا)', 20.24, 21.05, 920, size=76, glow=TQ)
SX, Y6 = 830, 560
U = (830 - 170) / 46.0
ticks = ''.join(f'<line x1="{SX-k*U:.1f}" y1="{Y6-8}" x2="{SX-k*U:.1f}" y2="{Y6+8}" stroke="#F8F5F0" stroke-width="2" opacity=".35"/>' for k in range(0, 47, 5))
v.add(f'''<svg id="s6" class="abs" style="left:0;top:0;z-index:12" width="1080" height="1300">
<defs><radialGradient id="sun"><stop offset="0" stop-color="#fff3c4"/><stop offset=".5" stop-color="{GOLD}"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient></defs>
<circle cx="{SX}" cy="{Y6}" r="70" fill="url(#sun)"/>
<line id="ln6" x1="{SX}" y1="{Y6}" x2="{SX-46*U:.1f}" y2="{Y6}" stroke="{GOLD}" stroke-width="4" stroke-dasharray="{46*U:.1f}" stroke-dashoffset="{46*U:.1f}"/>{ticks}
<circle cx="{SX-U:.1f}" cy="{Y6}" r="8" fill="{TQ}"/><line x1="{SX-U:.1f}" y1="{Y6+12}" x2="{SX-U:.1f}" y2="{Y6+70}" stroke="{TQ}" stroke-width="2"/><text x="{SX-U:.1f}" y="{Y6+104}" fill="{TQ}" font-family="Tajawal" font-weight="700" font-size="30" text-anchor="middle">الأرض</text>
<text x="{SX}" y="{Y6-90}" fill="{GOLD}" font-family="Tajawal" font-weight="700" font-size="30" text-anchor="middle">الشمس</text>
<g id="pl6"><circle cx="{SX-40*U:.1f}" cy="{Y6}" r="9" fill="#cfd8e3"/><text x="{SX-40*U:.1f}" y="{Y6-30}" fill="#cfd8e3" font-family="Tajawal" font-weight="700" font-size="30" text-anchor="middle">بلوتو ~{ar(40)}</text></g>
<g id="ed6"><circle cx="{SX-46*U:.1f}" cy="{Y6}" r="11" fill="{GOLD}"/><circle cx="{SX-46*U:.1f}" cy="{Y6}" r="26" fill="none" stroke="{GOLD}" stroke-width="3"/></g>
</svg>''',
      f'''tl.set("#s6",{{opacity:0}},0);tl.fromTo("#s6",{{opacity:0}},{{opacity:1,duration:0.3}},21.04);tl.to("#ln6",{{strokeDashoffset:0,duration:1.6,ease:"power2.inOut"}},21.5);
tl.set("#pl6",{{opacity:0}},0);tl.fromTo("#pl6",{{opacity:0,scale:0.5,transformOrigin:"{SX-40*U:.0f}px {Y6}px"}},{{opacity:1,scale:1,duration:0.4,ease:"back.out(1.6)"}},24.8);
tl.set("#ed6",{{opacity:0}},0);tl.to("#ed6",{{opacity:1,duration:0.3}},23.0);tl.to("#s6",{{opacity:0,duration:0.25}},25.95);tl.set("#s6",{{opacity:0}},26.2);''')
counter('n6', 1, 46, 22.08, 1.0, 820, size=130, suffix=' ×', t1=24.3)
light('l6b', 'بعد الأرض عن الشمس', 23.36, 24.3, 1000, size=52, weight=700, fam='Tajawal', glow=TQ)
light('l6c', 'أبعد من بلوتو', 24.8, 26.2, 880, size=84, color=GOLD)
# ---- 7 diameter 600-1500 ----
v.add(f'''<svg id="s7" class="abs" style="left:140px;top:240px;z-index:12" width="800" height="620"><circle id="c7" cx="400" cy="310" r="80" fill="none" stroke="{GOLD}" stroke-width="6" filter="url(#gl)"/><line id="d7" x1="320" y1="310" x2="480" y2="310" stroke="{TQ}" stroke-width="4" stroke-dasharray="10 8"/>
<defs><filter id="gl"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs></svg>''',
      'tl.set("#s7",{opacity:0},0);tl.to("#s7",{opacity:1,duration:0.3},26.2);tl.fromTo("#c7",{attr:{r:80}},{attr:{r:200},duration:1.2,ease:"power2.inOut"},28.0);tl.fromTo("#d7",{attr:{x1:320,x2:480}},{attr:{x1:200,x2:600},duration:1.2,ease:"power2.inOut"},28.0);tl.to("#s7",{opacity:0,duration:0.25},29.65);tl.set("#s7",{opacity:0},29.9);')
counter('n7a', 0, 600, 27.2, 0.6, 900, size=96, x=490, w=350, t1=29.9)
counter('n7b', 600, 1500, 28.0, 1.0, 900, size=96, x=140, w=350, t1=29.9)
light('l7', 'القطر بالكيلومتر (تقدير)', 26.3, 29.9, 1040, size=46, weight=700, fam='Tajawal', glow=TQ)
v.add('<style>#n7a{text-align:center}#n7b{text-align:center}</style>')
# ---- 8 already in 2016 images ----
frame('f8', R + '/39054455.mp4', 29.9, 35.22, kind='video', ss=1.0, hdr=True, enter='slide')
counter('n8', 2026, 2016, 32.4, 1.4, 900, size=120, color=GOLD, t1=35.22, ease='power2.inOut')
light('l8', 'صور قديمة… وما أحد انتبه', 34.0, 35.22, 1050, size=56, weight=700, fam='Tajawal', glow=TQ)
# ---- 9 Milky Way crowd ----
frame('f9', R + '/27638338.mp4', 35.24, 38.68, kind='video', ss=2.5, enter='glow', name='mw2')
v.add(f'<svg id="h9" class="abs" style="left:140px;top:250px;z-index:25" width="800" height="600"><circle id="h9c" cx="470" cy="300" r="46" fill="none" stroke="{GOLD}" stroke-width="4" stroke-dasharray="289" stroke-dashoffset="289"/></svg>',
      'tl.set("#h9",{opacity:0},0);tl.set("#h9",{opacity:1},37.2);tl.to("#h9c",{strokeDashoffset:0,duration:0.6,ease:"power2.out"},37.3);tl.set("#h9",{opacity:0},38.68);')
light('l9', 'درب التبانة', 36.04, 38.68, 920, size=84, color=GOLD)
light('l9b', 'زحمة نجوم', 37.5, 38.68, 1030, size=60, weight=700, fam='Tajawal', glow=TQ)
# ---- 10 observatory + blink comparator ----
frame('f10o', R + '/dish.jpg', 38.72, 40.75, enter='cut', tag='صورة تعبيرية', glow=TQ)
light('l10o', 'المرصد', 38.9, 40.75, 920, size=84, color=GOLD)
st = stars_svg(170, 380, 520, 23)
v.add(f'''<div id="s10" class="abs" style="left:110px;top:260px;width:860px;height:600px;z-index:12">
<div class="pane" style="left:450px"><svg width="380" height="520">{st}<circle cx="170" cy="250" r="7" fill="{GOLD}"/></svg><div class="pl">صورة {ar(1)}</div></div>
<div class="pane" style="left:30px"><svg width="380" height="520">{st}<circle cx="215" cy="268" r="7" fill="{GOLD}"/></svg><div class="pl">صورة {ar(2)}</div></div></div>''',
      v.window('s10', 40.75, 42.4, enter='slide'))
light('l10a', 'نقطة؟ لا…', 40.8, 42.4, 920, size=72)
big = stars_svg(300, 800, 600, 31)
v.add(f'''<div id="s10b" class="lf" style="left:140px;top:250px;width:800px;height:600px;box-shadow:0 0 0 3px {GOLD},0 0 50px {GOLD}88"><svg width="800" height="600">{big}<g id="bA"><circle cx="360" cy="300" r="9" fill="{GOLD}"/></g><g id="bB"><circle cx="450" cy="330" r="9" fill="{GOLD}"/></g>
<line id="arr" x1="372" y1="304" x2="436" y2="326" stroke="{CORAL}" stroke-width="4" stroke-dasharray="70" stroke-dashoffset="70"/><circle id="rb" cx="450" cy="330" r="34" fill="none" stroke="{CORAL}" stroke-width="4" stroke-dasharray="214" stroke-dashoffset="214"/></svg><div class="tag" id="btag">صورة {ar(1)}</div></div>''',
      v.window('s10b', 42.4, 45.45, enter='cut') + ''.join(f'tl.set("#bA",{{opacity:{1 if k%2==0 else 0}}},{42.4+k*0.45:.2f});tl.set("#bB",{{opacity:{0 if k%2==0 else 1}}},{42.4+k*0.45:.2f});tl.set("#btag",{{textContent:"صورة {ar(1 if k%2==0 else 2)}"}},{42.4+k*0.45:.2f});' for k in range(6)) + 'tl.set("#bA",{opacity:0.35},45.1);tl.set("#bB",{opacity:1},45.1);tl.to("#arr",{strokeDashoffset:0,duration:0.4},44.0);tl.to("#rb",{strokeDashoffset:0,duration:0.5},44.2);')
light('l10b', 'نقطة تغيّر مكانها', 42.44, 45.45, 920, size=76, color=GOLD)
# ---- 11 candidate stamp ----
v.add(f'<div id="s11" class="lt" style="left:240px;top:520px;width:600px;font-size:150px;font-family:Cairo;font-weight:800;color:{CORAL};border:10px solid {CORAL};border-radius:30px;text-shadow:0 0 30px {CORAL}aa;box-shadow:0 0 40px {CORAL}66">مرشّح</div>',
      f'tl.set("#s11",{{opacity:0}},0);tl.fromTo("#s11",{{opacity:0,scale:1.8,rotation:-14}},{{opacity:1,scale:1,rotation:-8,duration:0.35,ease:"power4.out"}},46.84);tl.to("#s11",{{opacity:0,duration:0.2}},47.65);tl.set("#s11",{{opacity:0}},47.85);')
light('l11', 'بس انتبه…', 45.6, 47.85, 300, size=70)
v.add(f'<div id="q11" class="lt" style="left:140px;top:430px;width:700px;font-size:260px;font-family:Cairo;font-weight:800;color:{TQ};text-shadow:0 0 40px {TQ}">؟</div>','tl.set("#q11",{opacity:0},0);tl.fromTo("#q11",{opacity:0,scale:0.6},{opacity:0.9,scale:1,duration:0.35,ease:"back.out(2)"},45.6);tl.to("#q11",{opacity:0,duration:0.15},46.7);tl.set("#q11",{opacity:0},46.85);')
# ---- 12 sixth dwarf planet ----
v.add(f'<div id="f12" class="lf" style="left:140px;top:250px;width:800px;height:600px;box-shadow:0 0 0 3px {TQ},0 0 50px {TQ}88"><svg width="800" height="600">{stars_svg(200,800,600,41)}<defs><radialGradient id="ice" cx="38%" cy="35%"><stop offset="0" stop-color="#eef4f8"/><stop offset=".55" stop-color="#9fb2c2"/><stop offset="1" stop-color="#3b4a58"/></radialGradient></defs><circle id="sph" cx="400" cy="300" r="190" fill="url(#ice)"/></svg><div class="tag">رسم توضيحي</div></div>',
      v.window('f12', 47.84, 53.1, enter='iris') + 'tl.fromTo("#sph",{attr:{r:150}},{attr:{r:190},duration:2.0,ease:"power2.out"},48.5);')
names = ['بلوتو', 'سيريس', 'إيريس', 'هاوميا', 'ماكيماكي']
row = ''.join(f'<g id="dp{i}"><circle cx="{640-i*105}" cy="60" r="20" fill="#cfd8e3"/><text x="{640-i*105}" y="{112 if i%2==0 else 146}" fill="#F8F5F0" font-family="Tajawal" font-weight="700" font-size="26" text-anchor="middle">{n}</text></g>' for i, n in enumerate(names))
v.add(f'<svg id="s12" class="abs" style="left:140px;top:900px;z-index:25" width="700" height="170">{row}<g id="dp5"><circle cx="115" cy="60" r="24" fill="{GOLD}"/><text x="115" y="72" fill="#05090f" font-family="Cairo" font-weight="800" font-size="32" text-anchor="middle">؟</text><text x="115" y="146" fill="{GOLD}" font-family="Tajawal" font-weight="700" font-size="26" text-anchor="middle">السادس؟</text></g></svg>',
      'tl.set("#s12",{opacity:0},0);tl.set("#s12",{opacity:1},49.0);' + ''.join(f'tl.fromTo("#dp{i}",{{opacity:0}},{{opacity:1,duration:0.25}},{49.0+i*0.18:.2f});' for i in range(5)) + 'tl.fromTo("#dp5",{opacity:0,scale:0.3,transformOrigin:"115px 60px"},{opacity:1,scale:1,duration:0.4,ease:"back.out(2)"},50.8);tl.set("#s12",{opacity:0},53.1);')
light('l12', 'جاذبيته تشكّله كرة؟', 48.5, 53.1, 1080, size=56, weight=700, fam='Tajawal', glow=TQ)
# ---- 13 question ----
light('l13', 'لو تسمّيه انته…', 53.3, END, 640, size=80)
light('l13b', 'وش بتسمّيه؟', 54.4, END, 760, size=110, color=GOLD)

# ---- subtitles ----
words = clean_words(json.load(open(S + '/mon/words.json'))['words'])
reps = [(['ألف', 'وخمس', 'مية', 'كيلو'], f'{ar(1500)} كيلو'), (['ستة', 'وأربعين'], ar(46)), (['ست', 'مية'], ar(600)),
        (['وألف', 'وخمس', 'مية', 'كيلو'], f'و{ar(1500)} كيلو'), (['ألفين', 'وستاعش'], ar(2016))]
words = apply_subs(words, reps)
words = [(w.replace('ماثيو', 'ماثيو').replace('/ˈmæθjuː', ''), s, e) for (w, s, e) in words]
v.subtitles(group(words, 4), END)
v.endcard(END)
for f, t, vol in [('2633', 0.05, 0.07), ('2583', 4.9, 0.08), ('870', 13.4, 0.07), ('3083', 17.3, 0.08), ('166', 21.0, 0.08), ('2344', 28.0, 0.07),
                  ('2629', 29.9, 0.07), ('2586', 35.2, 0.07), ('1490', 38.7, 0.06), ('3082', 46.8, 0.09), ('2584', 47.84, 0.06), ('870', 50.8, 0.07), ('3005', END, 0.08)]:
    v.sfx(f'{SFX}/{f}.mp3', t, vol)

css = '''
.lf{position:absolute;border-radius:26px;overflow:hidden;z-index:12;background:#03060b}
.tag{position:absolute;left:16px;bottom:14px;background:rgba(5,9,15,.7);color:#F8F5F0;font-family:"Tajawal";font-weight:500;font-size:28px;padding:4px 14px;border-radius:12px;direction:rtl}
.lt{position:absolute;direction:rtl;text-align:center;line-height:1.3;white-space:nowrap;z-index:22}
.pane{position:absolute;top:0;width:380px;height:520px;border-radius:20px;overflow:hidden;background:#03060b;box-shadow:0 0 0 3px #D9A441,0 0 40px #D9A44166}
.pl{position:absolute;left:0;right:0;bottom:10px;text-align:center;font-family:"Tajawal";font-weight:700;font-size:30px;color:#D9A441;direction:rtl}
'''
bg = f'''<div class="abs" style="width:1080px;height:1920px;background:radial-gradient(ellipse at 50% 38%,#13263a 0%,#0a1420 50%,#05090f 100%)"></div>
<svg id="bgst" class="abs" width="1080" height="1920" style="opacity:.55">{stars_svg(420, 1080, 1920, 3, 1.8)}</svg>
<div id="pill-me" class="pill">أ. هيثم الجهوري</div>
<div id="pill-se" class="pill"><span class="dot">خ</span>خذوها مني!</div>
<div id="season" style="display:none"></div><div id="clock" style="display:none"></div>'''
v.js.append(f'tl.fromTo("#bgst",{{y:0}},{{y:-60,duration:{DUR:.2f},ease:"none"}},0);')
v.write(css, bg, VO)
print('ok', DUR)
