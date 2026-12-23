import sys, json, shutil, re, os, random
sys.path.insert(0, '/tmp/claude-0/-home-claude-factory-media/708f0b76-9cc3-5708-84b5-6d928ef327fc/scratchpad/tools')
import hflib
from hflib import TL, pills, endcard, page
sys.path.insert(0, '/tmp/claude-0/-home-claude-factory-media/708f0b76-9cc3-5708-84b5-6d928ef327fc/scratchpad/col/pc')
from paper_collage import pills_collage, endcard_collage, PC_CSS

SCR = hflib.SCR
H = SCR + '/col'
P = H + '/proj'
SZ = json.load(open(H + '/cut/sizes.json'))
SZ['pulley'] = (440, 1009)

CUTS = ['hand', 'mountain', 'dam', 'solar', 'boulder', 'pump', 'turbine', 'pylon', 'houses', 'tank', 'moon', 'sun', 'man', 'window']
SFX = ['swish', 'ptap', 'tear', 'whoosh', 'drop', 'boom', 'rope', 'pumps', 'torrent', 'rush', 'turbine', 'lights', 'stamp', 'shimmer', 'night', 'drone', 'riser', 'water_up']
assets = [H + f'/cut/{c}.png' for c in CUTS] + [H + '/cut/bg_teal.jpg', H + '/cut/bg_cream.jpg', H + '/cut/grain.jpg', H + '/cut/ropetile.png']
assets += [SCR + '/assets/endcard-portrait.jpg', SCR + '/cin/dl/voice.mp3'] + [H + f'/sfx/{s}.mp3' for s in SFX]
if os.path.exists(P): shutil.rmtree(P)
hflib.setup(P, assets)
shutil.copy(SCR + '/hy/aref-700.woff2', P + '/assets/fonts/aref-700.woff2')

# ---------- words ----------
RAW = json.load(open(SCR + '/cin/words.json'))
DI = re.compile(r'[\u064B-\u0652\u0670]')
def key(s): return re.sub(r'[\.\،\:؟\?…,!]', '', DI.sub('', s))
W = [w for w in RAW if not w['text'].startswith('[')]
IDX = {}
for i, w in enumerate(W): IDX.setdefault(key(w['text']), []).append(i)
def t(word, n=1): return W[IDX[key(word)][n - 1]]['start']
def te(word, n=1): return W[IDX[key(word)][n - 1]]['end']
END = round(W[-1]['end'] + 0.6, 2)
DUR = round(END + 2.6, 2)

S_B = t('عشان') - .1; S_C = t('وفي') - .05; S_D = t('الجواب') - .1; S_E = t('لما') - .1
S_F = t('في', 3) - .1; S_G = t('وهناك') - .1; S_H = t('ينطلق') - .25; S_I = t('يدور') - .2
S_J = t('المولدات') + .5; S_K = t('تخيل') - .2; S_L = t('وهذا') - .2; S_J2 = t('وفيه') - .15
S_D2 = t('والتشغيل') - .15; S_M = t('فالمرة') - .15

tl = TL(); A = tl.add
B = []
SFXL = []
def fx(name, at, d, v): SFXL.append((name + '.mp3', round(at, 3), d, v))

# ---------- helpers ----------
def E(id, img, x, y, w, z, rot=0, extra=''):
    wi, hi = SZ[img]; h = round(w * hi / wi)
    B.append(f'<div class="abs cut" id="{id}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:{z};opacity:0;transform:rotate({rot}deg)">{extra}<img id="{id}i" src="assets/{img}.png"></div>')
    return h
def rise(id, at, dy=760, d=.75, ease='expo.out', rot=0):
    A(f"tl.fromTo('#{id}',{{y:{dy},opacity:0,rotation:{rot - 4}}},{{y:0,opacity:1,rotation:{rot},duration:{d},ease:'{ease}'}},{at:.3f});")
def slidein(id, at, dx=900, d=.7, rot=0):
    A(f"tl.fromTo('#{id}',{{x:{dx},opacity:0,rotation:{rot + (6 if dx > 0 else -6)}}},{{x:0,opacity:1,rotation:{rot},duration:{d},ease:'expo.out'}},{at:.3f});")
def pop(id, at, d=.5, rot=0, s0=.25):
    A(f"tl.fromTo('#{id}',{{scale:{s0},opacity:0,rotation:{rot - 10}}},{{scale:1,opacity:1,rotation:{rot},duration:{d},ease:'back.out(1.8)'}},{at:.3f});")
def fall(id, at, dy=900, d=.45):
    A(f"tl.to('#{id}',{{y:'+={dy}',opacity:0,rotation:'+=6',duration:{d},ease:'power3.in'}},{at:.3f});")
def fade(id, at, d=.3, o=0):
    A(f"tl.to('#{id}',{{opacity:{o},duration:{d},ease:'power1.inOut'}},{at:.3f});")
def setv(id, at, props): A(f"tl.set('#{id}',{{{props}}},{at:.3f});")
def bob(id, t0, t1, amp=8, per=2.0):
    n = max(1, int((t1 - t0) / (per / 2)) - 1)
    A(f"tl.fromTo('#{id}',{{y:{-amp}}},{{y:{amp},duration:{per / 2:.2f},ease:'sine.inOut',repeat:{n},yoyo:true,immediateRender:false}},{t0:.3f});")
def spin(id, t0, t1, deg):
    A(f"tl.fromTo('#{id}',{{rotation:0}},{{rotation:{deg},duration:{t1 - t0:.3f},ease:'none',immediateRender:false}},{t0:.3f});")

WIPES = [0]
def wipe(color, cx, cy, at, hide=(), to_bg=None, d=.55, night=None):
    WIPES[0] += 1; wid = f'wp{WIPES[0]}'
    B.append(f'<div class="abs wipe" id="{wid}" style="left:{cx - 60}px;top:{cy - 60}px;background:{color};opacity:0"></div>')
    A(f"tl.fromTo('#{wid}',{{scale:0,opacity:1}},{{scale:42,opacity:1,duration:{d},ease:'power3.in'}},{at:.3f});")
    for h in hide: setv(h, at + d, 'opacity:0')
    if to_bg == 'C': setv('bgC', at + d, 'opacity:1')
    if to_bg == 'T': setv('bgC', at + d, 'opacity:0')
    if night is not None: setv('bgN', at + d, f'opacity:{night}')
    A(f"tl.to('#{wid}',{{opacity:0,duration:.3,ease:'power1.out'}},{at + d + .02:.3f});")
    fx('tear', at + d - .35, .8, .22); fx('whoosh', at, 1.4, .2)

DROP = '''<svg viewBox="0 0 100 130" width="100%" height="100%"><defs><radialGradient id="dg{n}" cx=".4" cy=".55" r=".7"><stop offset="0" stop-color="#E9FFFE"/><stop offset=".45" stop-color="#3FC7CB"/><stop offset="1" stop-color="#0E6F7A"/></radialGradient></defs>
<path d="M50 4 C50 4 92 58 92 84 A42 42 0 0 1 8 84 C8 58 50 4 50 4Z" fill="url(#dg{n})" stroke="#F4ECDC" stroke-width="5"/>
<ellipse cx="34" cy="80" rx="8" ry="15" fill="#fff" opacity=".85" transform="rotate(18 34 80)"/></svg>'''
def drop(id, x, y, w=150, z=10):
    B.append(f'<div class="abs glowdrop" id="{id}" style="left:{x}px;top:{y}px;width:{w}px;height:{round(w * 1.3)}px;z-index:{z};opacity:0"><div id="{id}i" style="width:100%;height:100%">{DROP.format(n=id)}</div></div>')

def torn_poly(seed, n=12, amp=7):
    r = random.Random(seed); pts = []
    for i in range(n + 1): pts.append(f'{i * 100 / n:.1f}% {r.uniform(0, amp):.1f}%')
    pts.append(f'{100 - r.uniform(0, 1.5):.1f}% 50%')
    for i in range(n, -1, -1): pts.append(f'{i * 100 / n:.1f}% {100 - r.uniform(0, amp):.1f}%')
    pts.append(f'{r.uniform(0, 1.5):.1f}% 50%')
    return 'polygon(' + ','.join(pts) + ')'
def circ_poly(seed, n=36, amp=3.5):
    import math
    r = random.Random(seed); pts = []
    for i in range(n):
        a = 2 * math.pi * i / n; rr = 50 - r.uniform(0, amp)
        pts.append(f'{50 + rr * math.cos(a):.1f}% {50 + rr * math.sin(a):.1f}%')
    return 'polygon(' + ','.join(pts) + ')'

def fit(text, base, maxw=680, k=.5):
    n = len(DI.sub('', re.sub(r'<[^>]+>', '', text)))
    return int(min(base, maxw / max(1, n * k)))

SEED = [100]
def card(cid, st, en, lines, top=246):
    html = []
    for li, (kind, text, at) in enumerate(lines):
        SEED[0] += 1; lid = f'{cid}l{li}'
        rot = [-1.6, 1.2, -0.8, 1.8][(SEED[0]) % 4]
        if kind == 's':
            html.append(f'<div class="ln"><span class="lb s" id="{lid}" style="font-size:{fit(text, 48, 690, .44)}px;clip-path:{torn_poly(SEED[0], 10, 9)};transform:rotate({rot}deg)">{text}</span></div>')
        elif kind == 'big':
            html.append(f'<div class="ln"><div class="bigc" id="{lid}" style="clip-path:{circ_poly(SEED[0])}"><span>{text}</span></div></div>')
        else:
            html.append(f'<div class="ln"><span class="lb {kind}" id="{lid}" style="font-size:{fit(text, 104)}px;clip-path:{torn_poly(SEED[0], 12, 6)};transform:rotate({rot}deg)">{text}</span></div>')
        at = st if at is None else at
        if at <= 0.01: pass
        elif kind == 's':
            A(f"tl.fromTo('#{lid}',{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.3,ease:'power3.out'}},{at - .05:.3f});")
        else:
            A(f"tl.fromTo('#{lid}',{{opacity:0,scale:.55,rotation:{rot - 8}}},{{opacity:1,scale:1,rotation:{rot},duration:.42,ease:'back.out(2.2)'}},{at - .08:.3f});")
            fx('swish', at - .1, .8, .16)
    B.append(f'<div class="card" id="{cid}" style="top:{top}px;opacity:{1 if st <= 0 else 0}">{"".join(html)}</div>')
    if st > 0: setv(cid, st - .1, 'opacity:1')
    A(f"tl.to('#{cid}',{{opacity:0,y:-18,duration:.18,ease:'power2.in'}},{en - .18:.3f});")

def label(lid, text, x, y, at, out, cls='lab', rot=-1.5):
    SEED[0] += 1
    B.append(f'<div class="abs {cls}" id="{lid}" style="left:{x}px;top:{y}px;opacity:0;clip-path:{torn_poly(SEED[0], 8, 10)};transform:rotate({rot}deg)">{text}</div>')
    A(f"tl.fromTo('#{lid}',{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.32,ease:'back.out(2)'}},{at:.3f});tl.to('#{lid}',{{opacity:0,duration:.2}},{out:.3f});")
    fx('ptap', at, .6, .25)

# ---------- backgrounds ----------
B.append('<img class="abs full" id="bgT" src="assets/bg_teal.jpg" style="z-index:1">')
B.append('<img class="abs full" id="bgC" src="assets/bg_cream.jpg" style="z-index:1;opacity:0">')
B.append('<div class="abs full" id="bgN" style="z-index:2;background:#03111C;opacity:0"></div>')

# ================= SCENE 1: hand + drop → mountain (0 → S_B) =================
E('hand1', 'hand', 280, 1080, 900, 9)
setv('hand1', 0, 'opacity:1')
drop('d1', 525, 1240, 150, 10); setv('d1', 0, 'opacity:1')
bob('d1i', 0, t('سد') - .2, amp=10, per=1.8); bob('hand1i', 0, t('سد') - .5, amp=6, per=2.4)
A(f"tl.to('#hand1',{{y:760,opacity:0,rotation:8,duration:.6,ease:'power3.in'}},{t('سد') - .45:.3f});")
mh = E('mtn1', 'mountain', -100, 840, 1280, 4)
E('dam1', 'dam', 330, 1290, 420, 6)
B.append('<svg class="abs" id="wave1" style="left:0;top:1490px;z-index:7;opacity:0" width="1080" height="430" viewBox="0 0 1080 430"><path d="M0 40 Q 90 0 180 34 T 360 34 T 540 34 T 720 34 T 900 34 T 1080 34 V430 H0Z" fill="#1E6A65" stroke="#EFE5D0" stroke-width="10"/><path d="M0 110 Q 120 80 240 108 T 480 108 T 720 108 T 960 108 T 1200 108" fill="none" stroke="#3FA7A3" stroke-width="6" opacity=".7"/></svg>')
E('man1', 'man', 690, 1320, 150, 8)
rise('mtn1', t('سد') - .35, dy=800, d=.85); fx('swish', t('سد') - .35, .8, .3)
pop('dam1', t('سد') - .05, d=.45); rise('wave1', t('سد') - .15, dy=300, d=.6)
slidein('man1', t('أعلى') - .1, dx=500)
# drop dives to the lake then climbs the mountain along a dashed trail
A(f"tl.to('#d1',{{x:-80,y:162,scale:.55,duration:.55,ease:'power2.in'}},{t('سد') - .45:.3f});")
B.append('<svg class="abs" id="trail" style="left:0;top:0;z-index:9" width="1080" height="1920"><path id="trailp" d="M520 1520 C 470 1350, 640 1200, 560 1060 S 600 900, 600 880" fill="none" stroke="#EFE5D0" stroke-width="9" stroke-linecap="round" stroke-dasharray="4 22"/></svg>')
A("tl.set('#trailp',{strokeDashoffset:900},0);")
A(f"tl.fromTo('#trail',{{opacity:0}},{{opacity:1,duration:.2}},{t('فوق') - .2:.3f});tl.fromTo('#trailp',{{strokeDashoffset:900}},{{strokeDashoffset:0,duration:2.0,ease:'power1.inOut'}},{t('فوق') - .2:.3f});")
A(f"tl.to('#d1',{{x:-40,y:-278,scale:.7,duration:.9,ease:'power1.inOut'}},{t('فوق') - .2:.3f});tl.to('#d1',{{x:0,y:-518,duration:1.1,ease:'power1.inOut'}},{t('فوق') + .7:.3f});")
fx('water_up', t('فوق') - .2, 3.0, .3)
# ruler 940 m
B.append('<div class="abs" id="ruler" style="left:110px;top:880px;width:40px;height:560px;transform-origin:50% 100%;opacity:0;z-index:9"><div class="rul"></div></div>')
label('rtag', 'نحو ٩٤٠ م', 90, 800, t('تسعمية'), t('لا') - .1, cls='lab gold')
A(f"tl.fromTo('#ruler',{{opacity:0,scaleY:0}},{{opacity:1,scaleY:1,duration:1.3,ease:'power2.inOut'}},{t('فوق') - .1:.3f});tl.to('#ruler',{{opacity:0,duration:.3}},{t('لا') - .1:.3f});")
# "why?" — everything falls, the drop returns to center
for h in ('mtn1', 'dam1', 'wave1', 'man1', 'trail'): fall(h, t('طيب') - .25, d=.5)
fx('whoosh', t('طيب') - .25, 1.4, .25)
A(f"tl.to('#d1',{{x:-60,y:-188,scale:1.5,duration:.55,ease:'back.out(1.6)'}},{t('طيب') - .15:.3f});")
fx('drop', t('طيب') + .3, 1.4, .45)
# drop grows → cream world
A(f"tl.to('#d1',{{scale:14,opacity:0,duration:.5,ease:'power3.in'}},{S_B - .5:.3f});")
wipe('#EDE3CE', 540, 1150, S_B - .45, hide=('d1',), to_bg='C', d=.5)

# ================= SCENE 2: sun over solar (S_B → S_C) =================
B.append('<svg class="abs" id="rays" style="left:190px;top:497px;z-index:4;opacity:0" width="700" height="700" viewBox="-350 -350 700 700">' + ''.join(
    f'<line x1="0" y1="-{300 if i % 2 else 330}" x2="0" y2="-262" stroke="#E2A23A" stroke-width="16" stroke-linecap="round" transform="rotate({i * 15})"/>' for i in range(24)) + '</svg>')
E('sun1', 'sun', 290, 600, 500, 5)
E('solar1', 'solar', -60, 1150, 1200, 6)
pop('sun1', S_B + .1, d=.6); fx('shimmer', S_B + .1, 2.5, .3)
A(f"tl.fromTo('#rays',{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.6,ease:'back.out(1.6)'}},{S_B + .2:.3f});")
spin('rays', S_B + .2, S_C + .4, 40); spin('sun1i', S_B + .1, S_C + .4, 25)
rise('solar1', t('شمس') - .1, dy=700, d=.7); fx('swish', t('شمس') - .1, .8, .25)
# gauge
B.append('''<div class="abs gauge" id="gauge" style="left:110px;top:720px;opacity:0;z-index:11">
<div class="glab" id="glab">طاقة</div><div class="gbody"><div class="gfill" id="gfill"></div></div></div>''')
B.append('<div class="abs" id="spill" style="left:90px;top:660px;width:160px;height:140px;opacity:0;z-index:11">' + ''.join(
    f'<i class="sp" id="spl{i}" style="left:{20 + i * 22}px;top:{60 + (i % 2) * 14}px"></i>' for i in range(6)) + '</div>')
A("tl.set('#gfill',{scaleY:0},0);")
A(f"tl.to('#gauge',{{opacity:1,duration:.3}},{t('الشمس') - .1:.3f});tl.to('#gfill',{{scaleY:.8,duration:1.6,ease:'power1.inOut'}},{t('الشمس'):.3f});tl.to('#gfill',{{scaleY:1,duration:.4}},{t('أكثر'):.3f});")
A(f"tl.to('#spill',{{opacity:1,duration:.1}},{t('أكثر') + .3:.3f});")
for i in range(6):
    A(f"tl.fromTo('#spl{i}',{{y:0,x:0,opacity:1}},{{y:{200 + i * 30},x:{(i - 2.5) * 30},opacity:0,duration:1.1,ease:'power1.in',immediateRender:false}},{t('أكثر') + .3 + i * .12:.3f});")

# ================= SCENE 3: night (S_C → S_D) =================
E('moon1', 'moon', 660, 640, 250, 4)
setv('bgC', S_C - .25, 'opacity:1'); fade('bgC', S_C - .25, .5, 0); fade('bgN', S_C - .25, .5, .35)
A(f"tl.to('#sun1',{{y:620,duration:.9,ease:'power2.in'}},{S_C - .2:.3f});tl.to('#rays',{{opacity:0,duration:.4}},{S_C - .2:.3f});")
rise('moon1', S_C + .15, dy=260, d=.8, ease='power2.out')
fx('night', S_C, S_D - S_C + .4, .3)
A(f"tl.to('#gfill',{{scaleY:0,duration:.8,ease:'power2.in'}},{t('ولا', 2) - .2:.3f});")
for h in ('solar1', 'sun1', 'gauge'): fall(h, S_D - .35, d=.4)
fade('moon1', S_D - .3, .3); fade('bgN', S_D - .3, .3, 0)

# ================= SCENE 4: dam + mountain → battery (S_D → S_E) =================
B.append('<div class="abs" id="bfill" style="left:96px;top:786px;width:888px;height:708px;border-radius:40px;z-index:3;opacity:0;transform-origin:50% 100%;background:linear-gradient(0deg,#1E8C87,#59E0D6);box-shadow:0 0 80px rgba(89,224,214,.65)"></div>')
E('mtn2', 'mountain', -100, 840, 1280, 4)
E('dam2', 'dam', 330, 1290, 420, 6)
B.append('<svg class="abs" id="wave2" style="left:0;top:1490px;z-index:7;opacity:0" width="1080" height="430" viewBox="0 0 1080 430"><path d="M0 40 Q 90 0 180 34 T 360 34 T 540 34 T 720 34 T 900 34 T 1080 34 V430 H0Z" fill="#1E6A65" stroke="#EFE5D0" stroke-width="10"/></svg>')
rise('mtn2', S_D - .05, dy=800, d=.8); pop('dam2', t('سد', 2) - .1, d=.45); rise('wave2', S_D + .1, dy=300, d=.6)
label('lb_lake', 'سد وادي ضِيقة', 110, 1190, t('سد', 2), t('الجبل') - .1)
label('lb_top', 'الجبل الأبيض', 560, 740, t('والجبل'), t('الجبل') - .1)
B.append('''<svg class="abs" id="batt" style="left:0;top:0;opacity:0;z-index:8" width="1080" height="1920"><g fill="none" stroke-linejoin="round">
<rect id="brect2" x="84" y="774" width="912" height="732" rx="46" stroke="#0B2A2A" stroke-width="22" opacity=".55"/>
<rect id="brect" x="84" y="768" width="912" height="732" rx="46" stroke="#EFE5D0" stroke-width="14"/><rect id="bterm" x="470" y="718" width="140" height="50" rx="10" fill="#EFE5D0" stroke="none"/></g></svg>''')
A("tl.set('#brect',{strokeDasharray:3400,strokeDashoffset:3400},0);tl.set('#brect2',{strokeDasharray:3400,strokeDashoffset:3400},0);")
A(f"tl.to('#batt',{{opacity:1,duration:.1}},{t('بيصير') - .15:.3f});tl.to('#brect',{{strokeDashoffset:0,duration:.8,ease:'power2.inOut'}},{t('بيصير') - .15:.3f});tl.to('#brect2',{{strokeDashoffset:0,duration:.8,ease:'power2.inOut'}},{t('بيصير') - .15:.3f});")
A(f"tl.fromTo('#bfill',{{opacity:0,scaleY:0}},{{opacity:1,scaleY:.72,duration:1.2,ease:'power2.out'}},{t('بيصير') + .3:.3f});")
fx('boom', t('بيصير') - .1, 3.0, .5); fx('riser', t('بيصير') - 2.45, 2.5, .3)
wipe('#EDE3CE', 540, 1150, S_E - .45, hide=('mtn2', 'dam2', 'wave2', 'batt', 'bfill'), to_bg='C', d=.5)

# ================= SCENE 5: lifting a heavy stone (S_E → S_F) =================
BX = 520; BW = 420
B.append(f'<div class="abs rope" id="rope1" style="left:{BX + 211 - 18}px;top:0;width:35px;height:1px;z-index:5;opacity:0"></div>')
E('boul', 'boulder', BX, 0, BW, 6)
def stone(at, top, d, ease='power2.inOut'):
    A(f"tl.to('#boul',{{y:{top},duration:{d},ease:'{ease}'}},{at:.3f});tl.to('#rope1',{{height:{top + 30},duration:{d},ease:'{ease}'}},{at:.3f});")
setv('boul', S_E, 'y:1080'); setv('rope1', S_E, 'height:1110')
A(f"tl.to('#boul',{{opacity:1,duration:.15}},{S_E + .05:.3f});tl.to('#rope1',{{opacity:1,duration:.15}},{S_E + .05:.3f});")
stone(t('ترفع') + .15, 760, 1.6)
stone(t('ينزل'), 1000, 1.1)
stone(t('ارتفع'), 640, 1.3)
fx('rope', t('ترفع') - .1, 3.0, .32); fx('rope', t('ارتفع') - .1, 2.4, .25); fx('whoosh', t('ينزل') - .1, 1.2, .16)
A(f"tl.set('#glab',{{innerHTML:'طاقة مخزّنة'}},{S_E:.3f});tl.set('#gauge',{{y:0,x:0,rotation:0,left:150,top:840}},{S_E:.3f});tl.set('#gfill',{{scaleY:0}},{S_E:.3f});")
A(f"tl.to('#gauge',{{opacity:1,duration:.3}},{t('ترفع') - .1:.3f});")
A(f"tl.to('#gfill',{{scaleY:.7,duration:1.6,ease:'power1.inOut'}},{t('ترفع') + .15:.3f});tl.to('#gfill',{{scaleY:.15,duration:1.1,ease:'power1.inOut'}},{t('ينزل'):.3f});tl.to('#gfill',{{scaleY:1,duration:1.3,ease:'power1.inOut'}},{t('ارتفع'):.3f});")
A(f"tl.to('#gauge',{{opacity:0,duration:.3}},{t('وهني') - .1:.3f});")
B.append('''<svg class="abs" id="bulb" style="left:290px;top:1360px;opacity:0;z-index:11" width="120" height="170" viewBox="0 0 120 170">
<circle id="bglow" cx="60" cy="60" r="58" fill="#FFD76A" opacity="0"/><path d="M60 14 a40 40 0 0 1 24 72 v18 h-48 v-18 a40 40 0 0 1 24 -72z" fill="#FFF3C4" stroke="#1B2B2A" stroke-width="5"/>
<rect x="38" y="108" width="44" height="12" fill="#8E959B"/><rect x="40" y="122" width="40" height="10" fill="#6F757A"/></svg>''')
A(f"tl.to('#bulb',{{opacity:1,duration:.25}},{t('ينزل'):.3f});tl.to('#bglow',{{opacity:.8,duration:.4}},{t('يرجع'):.3f});tl.to('#bulb',{{opacity:0,duration:.25}},{t('وكل') - .1:.3f});")
B.append('<svg class="abs" id="harrow" style="left:330px;top:700px;opacity:0;z-index:11" width="90" height="620" viewBox="0 0 90 620"><line x1="45" y1="610" x2="45" y2="40" stroke="#1E6A65" stroke-width="10" stroke-dasharray="22 14"/><path d="M45 0 L82 60 L8 60Z" fill="#1E6A65"/></svg>')
A(f"tl.fromTo('#harrow',{{opacity:0,scaleY:.2,transformOrigin:'50% 100%'}},{{opacity:1,scaleY:1,duration:1.2,ease:'power2.out'}},{t('ارتفع'):.3f});tl.to('#harrow',{{opacity:0,duration:.25}},{t('وهني') - .1:.3f});")
# stone → water drop
drop('d2', BX + 110, 980, 200, 9)
A(f"tl.to('#boul',{{scale:.4,opacity:0,duration:.45,ease:'power2.in'}},{t('هو', 2) - .35:.3f});tl.to('#rope1',{{opacity:0,duration:.3}},{t('هو', 2) - .3:.3f});")
A(f"tl.fromTo('#d2',{{opacity:0,scale:.2,rotation:-20}},{{opacity:1,scale:1.15,rotation:0,duration:.5,ease:'back.out(2)'}},{t('هو', 2) - .1:.3f});")
fx('drop', t('هو', 2) - .1, 1.4, .5)
A(f"tl.to('#d2',{{scale:12,opacity:0,duration:.45,ease:'power3.in'}},{S_F - .45:.3f});")
wipe('#163F3D', BX + 210, 1110, S_F - .42, hide=('d2', 'boul', 'rope1'), to_bg='T', d=.5)

# ================= SCENES 6–8: pumping, waiting, release (S_F → S_I) =================
B.append('<div class="abs" id="w6" style="left:0;top:0;width:1080px;height:1920px;z-index:4;transform-origin:430px 1220px">')
E('sun2', 'sun', 70, 640, 200, 3)
E('moon2', 'moon', 760, 650, 200, 3)
E('mtn3', 'mountain', -100, 840, 1280, 4)
B.append('''<svg class="abs" id="xsec" style="left:0;top:0;z-index:5;opacity:0" width="1080" height="1920">
<ellipse id="upres" cx="640" cy="884" rx="150" ry="26" fill="#2FB3AE" stroke="#EFE5D0" stroke-width="7"/>
<path id="tun" d="M330 1470 C 380 1300, 470 1180, 520 1080 S 610 930, 640 900" fill="none" stroke="#0B2A2A" stroke-width="34" stroke-linecap="round"/>
<path id="tunw" d="M330 1470 C 380 1300, 470 1180, 520 1080 S 610 930, 640 900" fill="none" stroke="#EFE5D0" stroke-width="22" stroke-linecap="round"/>
<path id="flow" d="M330 1470 C 380 1300, 470 1180, 520 1080 S 610 930, 640 900" fill="none" stroke="#2FB3AE" stroke-width="14" stroke-linecap="round" stroke-dasharray="26 22"/>
</svg>''')
E('dam3', 'dam', 330, 1290, 420, 6)
B.append('<svg class="abs" id="wave3" style="left:0;top:1490px;z-index:7;opacity:0" width="1080" height="430" viewBox="0 0 1080 430"><path d="M0 40 Q 90 0 180 34 T 360 34 T 540 34 T 720 34 T 900 34 T 1080 34 V430 H0Z" fill="#1E6A65" stroke="#EFE5D0" stroke-width="10"/></svg>')
E('pump1', 'pump', 120, 1350, 230, 8)
E('stat1', 'turbine', 250, 1460, 150, 8)
E('houses1', 'houses', 520, 1440, 560, 9)
B.append('<svg class="abs" id="eline" style="left:0;top:0;z-index:8;opacity:0" width="1080" height="1920"><path id="elp" d="M170 740 C 120 900, 60 1150, 200 1380" fill="none" stroke="#E8B74A" stroke-width="10" stroke-linecap="round" stroke-dasharray="18 16"/></svg>')
B.append('</div>')
setv('xsec', 0, 'opacity:0')
rise('mtn3', S_F - .1, dy=600, d=.7); rise('wave3', S_F, dy=300, d=.6); pop('dam3', S_F + .1, d=.4)
pop('sun2', S_F + .2, d=.5); spin('sun2i', S_F + .2, S_H, 30)
A(f"tl.to('#xsec',{{opacity:1,duration:.3}},{t('تشغل') - .3:.3f});")
A("tl.set('#upres',{scaleY:.2,svgOrigin:'640 884'},0);")
pop('pump1', t('مضخات') - .1, d=.45)
A(f"tl.to('#eline',{{opacity:1,duration:.2}},{t('الكهربا', 2) - .1:.3f});tl.fromTo('#elp',{{strokeDashoffset:0}},{{strokeDashoffset:-340,duration:{S_G - t('الكهربا', 2):.2f},ease:'none'}},{t('الكهربا', 2) - .1:.3f});")
A(f"tl.fromTo('#flow',{{strokeDashoffset:0}},{{strokeDashoffset:-480,duration:{S_H - t('ترفع', 2):.2f},ease:'none'}},{t('ترفع', 2) - .1:.3f});")
A(f"tl.to('#upres',{{scaleY:1.25,duration:2.6,ease:'power1.inOut'}},{t('ترفع', 2):.3f});")
fx('pumps', t('تشغل') - .1, 5.0, .32)
label('lb_pump', 'مضخّات', 110, 1270, t('مضخات'), S_G - .2)
label('lb_new', 'خزان جديد', 600, 760, t('لخزان'), S_G - .2)
# waiting at night
A(f"tl.to('#eline',{{opacity:0,duration:.3}},{S_G:.3f});")
A(f"tl.to('#sun2',{{y:420,opacity:0,duration:1.4,ease:'power2.in'}},{t('تغيب') - .3:.3f});")
fade('bgN', S_G, .8, .45); fx('night', S_G, S_H - S_G + .3, .3)
rise('moon2', S_G + .3, dy=240, d=.9, ease='power2.out')
A(f"tl.to('#upres',{{fill:'#7FF6F2',duration:.6,yoyo:true,repeat:3,ease:'sine.inOut'}},{S_G + .2:.3f});")
slidein('houses1', t('تغيب') - .1, dx=700)
# release: flow reverses, camera dives into the tunnel
A(f"tl.fromTo('#flow',{{strokeDashoffset:0}},{{strokeDashoffset:1400,duration:{S_I - S_H:.2f},ease:'none',immediateRender:false}},{S_H:.3f});")
A(f"tl.set('#flow',{{stroke:'#7FF6F2'}},{S_H:.3f});tl.to('#upres',{{scaleY:.35,duration:3.2,ease:'power1.inOut'}},{S_H + .1:.3f});")
A(f"tl.to('#w6',{{scale:1.32,duration:1.4,ease:'power2.inOut'}},{S_H + .1:.3f});")
fx('torrent', S_H, 6.0, .3); fx('rush', S_H - .1, 5.0, .35); fx('riser', S_H - 2.35, 2.5, .28)
pop('stat1', t('محطة') - .1, d=.4); spin('stat1i', t('محطة'), S_I + .2, 540)
label('lb_design', 'حسب التصميم الفني الحالي', 250, 690, t('تحت') + .2, S_I - .1, cls='lab small')
wipe('#EDE3CE', 330, 1500, S_I - .42, hide=('w6',), to_bg='C', d=.5, night=0)

# ================= SCENE 9: turbine (S_I → S_J) =================
E('turb', 'turbine', 240, 680, 600, 6)
E('pyl', 'pylon', 690, 820, 280, 5)
pop('turb', S_I + .05, d=.55); spin('turbi', S_I + .05, S_J + .2, 900)
fx('turbine', S_I - .1, 4.0, .38)
B.append('<svg class="abs" id="jets" style="left:0;top:0;z-index:7;opacity:0" width="1080" height="1920">' + ''.join(
    f'<path id="jet{i}" d="M{60 + i * 40} {560 + i * 50} Q {300} {800 + i * 30}, {420 + i * 20} {900 + i * 40}" fill="none" stroke="#2FB3AE" stroke-width="16" stroke-linecap="round" stroke-dasharray="30 24"/>' for i in range(3)) + '</svg>')
A(f"tl.to('#jets',{{opacity:1,duration:.3}},{t('يدفعها') - .3:.3f});")
for i in range(3): A(f"tl.fromTo('#jet{i}',{{strokeDashoffset:0}},{{strokeDashoffset:-260,duration:2.4,ease:'none'}},{t('يدفعها') - .3:.3f});")
slidein('pyl', t('المولدات') - .3, dx=500)
B.append('<div class="abs" id="sparks" style="left:520px;top:960px;width:10px;height:10px;z-index:8">' + ''.join(f'<i class="sp" id="spk{i}" style="left:0;top:0;opacity:0"></i>' for i in range(10)) + '</div>')
for i in range(10):
    import math
    a = -60 + i * 14
    A(f"tl.fromTo('#spk{i}',{{x:0,y:0,opacity:1}},{{x:{int(300 * math.cos(math.radians(a)))},y:{int(300 * math.sin(math.radians(a)))},opacity:0,duration:.9,ease:'power2.out',immediateRender:false}},{t('المولدات') - .1 + i * .05:.3f});")
wipe('#163F3D', 540, 980, S_J - .4, hide=('turb', 'pyl', 'jets', 'sparks'), to_bg='T', d=.5, night=.35)

# ================= SCENE 10: town lights (S_J → S_K) =================
E('town', 'houses', -40, 1000, 1160, 6)
E('moon3', 'moon', 700, 640, 200, 4)
B.append('<svg class="abs" id="pline" style="left:0;top:0;z-index:7;opacity:0" width="1080" height="1920"><path id="plp" d="M1080 700 C 900 760, 760 900, 640 1060" fill="none" stroke="#E8B74A" stroke-width="10" stroke-linecap="round" stroke-dasharray="18 14"/></svg>')
rise('town', S_J + .05, dy=500, d=.7); pop('moon3', S_J + .2, d=.5)
A(f"tl.to('#pline',{{opacity:1,duration:.2}},{S_J + .3:.3f});tl.fromTo('#plp',{{strokeDashoffset:0}},{{strokeDashoffset:-300,duration:2.2,ease:'none'}},{S_J + .3:.3f});")
rnd = random.Random(11)
for i in range(14):
    x = rnd.randint(60, 980); y = rnd.randint(1180, 1520)
    B.append(f'<i class="abs wl" id="wl{i}" style="left:{x}px;top:{y}px;opacity:0;z-index:7"></i>')
    A(f"tl.fromTo('#wl{i}',{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.25,ease:'power2.out'}},{S_J + .6 + i * .12:.3f});")
fx('lights', S_J + .5, 3.0, .32)

# ================= SCENE 11: how much? tank (S_K → S_L) =================
wipe('#EDE3CE', 540, 1100, S_K - .42, hide=('town', 'moon3', 'pline') + tuple(f'wl{i}' for i in range(14)), to_bg='C', d=.5, night=0)
E('tank1', 'tank', 250, 640, 520, 6)
pop('tank1', S_K + .05, d=.55)
B.append('<div class="abs" id="sight" style="left:395px;top:820px;width:46px;height:520px;z-index:7;border:5px solid #1B2B2A;border-radius:14px;background:#EDE3CE;overflow:hidden;opacity:0"><div id="slevel" style="position:absolute;left:0;right:0;bottom:0;height:100%;background:linear-gradient(0deg,#1E8C87,#59E0D6);transform-origin:50% 100%"></div></div>')
B.append('<svg class="abs" id="stream" style="left:0;top:0;z-index:7;opacity:0" width="1080" height="1920"><path id="strp" d="M712 1322 C 740 1360, 742 1450, 742 1600" fill="none" stroke="#2FB3AE" stroke-width="26" stroke-linecap="round" stroke-dasharray="40 14"/><ellipse cx="742" cy="1610" rx="90" ry="20" fill="#2FB3AE" stroke="#EFE5D0" stroke-width="6"/></svg>')
A(f"tl.to('#sight',{{opacity:1,duration:.3}},{S_K + .4:.3f});tl.to('#stream',{{opacity:1,duration:.3}},{S_K + .5:.3f});")
A(f"tl.fromTo('#strp',{{strokeDashoffset:0}},{{strokeDashoffset:-540,duration:{S_L - S_K:.2f},ease:'none'}},{S_K + .5:.3f});")
A(f"tl.fromTo('#slevel',{{scaleY:.9}},{{scaleY:.25,duration:{S_L - S_K - 1:.2f},ease:'none',immediateRender:false}},{S_K + .5:.3f});")
fx('water_up', S_K + .5, 4.0, .2)
label('lb_tap', 'قوة الحنفية = الميغاواط', 300, 1190, t('قوة'), t('والمشروع') - .2)
label('lb_tank', 'حجم الخزان = الميغاواط ساعة', 150, 760, t('وحجم'), t('والمشروع') - .2)
A(f"(function(){{const o={{v:0}};tl.to(o,{{v:2000,duration:.4,ease:'power2.out',onUpdate:()=>{{document.getElementById('n2000').textContent=Math.round(o.v).toString().replace(/[0-9]/g,d=>'٠١٢٣٤٥٦٧٨٩'[d])}}}},{t('ألفين') - .05:.3f});}})();")
A(f"(function(){{const o={{v:0}};tl.to(o,{{v:18,duration:.4,ease:'power2.out',onUpdate:()=>{{document.getElementById('n18').textContent=Math.round(o.v).toString().replace(/[0-9]/g,d=>'٠١٢٣٤٥٦٧٨٩'[d])}}}},{t('ثمنطعش') - .05:.3f});}})();")
B.append('''<svg class="abs" id="clock" style="left:390px;top:880px;opacity:0;z-index:9" width="300" height="300" viewBox="0 0 300 300">
<circle cx="150" cy="150" r="124" fill="#EFE5D0" stroke="#1B2B2A" stroke-width="10"/>
<circle id="cring" cx="150" cy="150" r="104" fill="none" stroke="#E8B74A" stroke-width="22" stroke-linecap="round" transform="rotate(-90 150 150)"/>
<text x="150" y="192" text-anchor="middle" font-family="Cairo" font-weight="800" font-size="120" fill="#1B2B2A">٩</text></svg>''')
A("tl.set('#cring',{strokeDasharray:654,strokeDashoffset:654},0);")
A(f"tl.to('#tank1',{{opacity:.35,duration:.3}},{t('تسع') - .2:.3f});tl.to('#sight',{{opacity:.35,duration:.3}},{t('تسع') - .2:.3f});")
A(f"tl.fromTo('#clock',{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.4,ease:'back.out(2)'}},{t('تسع') - .1:.3f});tl.to('#cring',{{strokeDashoffset:{654 * .25:.1f},duration:1.4,ease:'power2.inOut'}},{t('تسع'):.3f});")
label('lb_eq', '١٨٠٠٠ ÷ ٢٠٠٠ = ٩', 300, 720, t('تسع') + .5, S_L - .2, cls='lab eq')
fx('boom', t('تسع') - .05, 2.0, .22); fx('riser', t('كم') - 2.4, 2.5, .24)
for h in ('tank1', 'sight', 'stream', 'clock'): fall(h, S_L - .3, d=.4)

# ================= SCENE 12: the award (S_L → S_J2) =================
B.append(f'''<div class="abs doc" id="doc" style="left:170px;top:640px;opacity:0;z-index:6;transform:rotate(-3deg)">
<svg width="740" height="900" viewBox="0 0 740 900"><g stroke="#4A5B5A" stroke-width="4" fill="none" opacity=".75">
<path d="M60 640 L180 420 L260 470 L360 260 L470 380 L560 300 L680 640 Z"/><ellipse cx="420" cy="262" rx="70" ry="14"/><path d="M180 600 C 260 520, 330 420, 410 280"/><rect x="120" y="580" width="90" height="60"/></g>
{''.join(f'<rect x="70" y="{700 + i * 34}" width="{600 - (i % 3) * 90}" height="12" rx="6" fill="#C9BFAA"/>' for i in range(5))}
<rect x="70" y="60" width="380" height="22" rx="8" fill="#1B2B2A" opacity=".75"/><rect x="70" y="104" width="260" height="14" rx="7" fill="#9C927E"/></svg></div>''')
rise('doc', S_L - .05, dy=900, d=.6, rot=-3); fx('swish', S_L - .05, .8, .3)
B.append('<div class="abs stampw" id="stamp1" style="left:170px;top:980px;width:740px;opacity:0;z-index:9"><div class="stamp2"><div class="s1">أسنده مجلس المناقصات</div><div class="s2">بشروط، ٢٢ ديسمبر ٢٠٢٦</div></div></div>')
A(f"tl.fromTo('#stamp1',{{opacity:0,scale:1.8,rotation:-12}},{{opacity:1,scale:1,rotation:-5,duration:.32,ease:'power4.in'}},{t('أسنده') - .2:.3f});")
fx('stamp', t('أسنده') + .1, 1.0, .5)
wipe('#163F3D', 540, 1100, S_J2 - .42, hide=('doc', 'stamp1'), to_bg='T', d=.5)

# ================= SCENE 13: jobs (S_J2 → S_D2) =================
PERSON = '<svg viewBox="0 0 60 100" width="100%" height="100%"><circle cx="30" cy="20" r="15" fill="#EFE5D0"/><path d="M8 100 V56 Q8 38 30 38 Q52 38 52 56 V100Z" fill="#EFE5D0"/></svg>'
for i in range(10):
    x = 150 + (i % 5) * 160; y = 860 + (i // 5) * 240
    B.append(f'<div class="abs" id="pp{i}" style="left:{x}px;top:{y}px;width:110px;height:180px;opacity:0;z-index:7;filter:drop-shadow(0 8px 8px rgba(0,0,0,.35))">{PERSON}</div>')
    A(f"tl.fromTo('#pp{i}',{{opacity:0,y:60,scale:.5}},{{opacity:1,y:0,scale:1,duration:.35,ease:'back.out(2.4)'}},{t('ألف', 2) - .2 + i * .07:.3f});")
label('lb_jobs', 'مباشرة وغير مباشرة، تقديرات أولية', 200, 1380, t('متوقعة'), S_D2 - .2, cls='lab small')
fx('ptap', t('ألف', 2) - .2, .6, .3)
for i in range(10): fade(f'pp{i}', S_D2 - .25, .25)

# ================= SCENE 14: 2033 (S_D2 → S_M) =================
B.append('<div class="abs cal2" id="cal" style="left:300px;top:640px;opacity:0;z-index:7;transform:rotate(3deg)"><div class="ct"></div><i class="rg" style="left:110px"></i><i class="rg" style="right:110px"></i><div class="cl"></div><div class="cl" style="top:330px"></div><div class="cl" style="top:400px;width:60%"></div></div>')
rise('cal', S_D2 + .05, dy=900, d=.6, rot=3); fx('swish', S_D2 + .05, .8, .3)
fade('cal', S_M - .25, .25)
B.append('<div class="abs stampw" id="stamp2" style="left:290px;top:760px;width:500px;opacity:0;z-index:9"><div class="stamp2 big"><div class="y">٢٠٣٣</div><div class="s2">الربع الأول، حسب الخطة</div></div></div>')
A(f"tl.fromTo('#stamp2',{{opacity:0,scale:1.8,rotation:10}},{{opacity:1,scale:1,rotation:4,duration:.32,ease:'power4.in'}},{t('مستهدف') - .1:.3f});")
fx('stamp', t('مستهدف') + .2, 1.0, .5)
fade('stamp2', S_M - .25, .25)

# ================= SCENE 15: ending — window, drop returns to the hand (S_M → END) =================
B.append('<div class="abs" id="winin" style="left:395px;top:830px;width:290px;height:510px;z-index:5;opacity:0;background:linear-gradient(180deg,#071B2A,#123A4A);overflow:hidden"><div id="wglow" style="position:absolute;inset:0;background:radial-gradient(circle at 50% 70%,rgba(255,206,110,.95),rgba(255,170,60,.35) 45%,transparent 75%);opacity:0"></div></div>')
E('win', 'window', 270, 640, 540, 6)
E('sun3', 'sun', 440, 560, 200, 4)
E('hand2', 'hand', 280, 1260, 900, 9)
drop('d3', 525, 700, 150, 10)
pop('sun3', t('شمس', 2) - .2, d=.5); fx('shimmer', t('شمس', 2) - .1, 2.5, .25)
rise('win', S_M + .1, dy=700, d=.7); A(f"tl.to('#winin',{{opacity:1,duration:.3}},{S_M + .3:.3f});")
A(f"tl.to('#sun3',{{y:380,opacity:0,duration:1.0,ease:'power2.in'}},{t('تذكر') - .2:.3f});")
fade('bgN', t('تذكر') - .2, .6, .4)
A(f"tl.to('#wglow',{{opacity:1,duration:.8}},{t('ضو') - .1:.3f});")
fx('lights', t('ضو') - .1, 2.0, .2); fx('night', t('تذكر'), END - t('تذكر'), .22)
A(f"tl.fromTo('#hand2',{{y:600,opacity:0,rotation:6}},{{y:0,opacity:1,rotation:0,duration:.7,ease:'expo.out'}},{t('ينزل', 2) - .4:.3f});")
A(f"tl.fromTo('#d3',{{opacity:0,scale:.4,y:0}},{{opacity:1,scale:1,duration:.4,ease:'back.out(2)'}},{t('ينزل', 2) - .1:.3f});")
A(f"tl.to('#d3',{{y:762,duration:1.3,ease:'bounce.out'}},{t('ينزل', 2) + .3:.3f});")
B.append('<div class="abs" id="endglow" style="left:250px;top:1240px;width:600px;height:600px;border-radius:50%;background:radial-gradient(circle,rgba(255,214,120,.6) 0%,rgba(255,190,80,.22) 40%,transparent 70%);opacity:0;z-index:8;mix-blend-mode:screen"></div>')
A(f"tl.to('#endglow',{{opacity:1,duration:1.0}},{t('قطرة') - .2:.3f});")
fx('drop', t('قطرة') - .05, 1.4, .5)

# ---------- motion upgrades (45-خ: طوّر الحركة باستمرار) ----------
A(f"tl.fromTo('#bgT',{{scale:1.0}},{{scale:1.08,duration:{DUR:.2f},ease:'none'}},0);tl.fromTo('#bgC',{{scale:1.0}},{{scale:1.08,duration:{DUR:.2f},ease:'none'}},0);")
A(f"tl.fromTo('#bouli',{{rotation:-3.5}},{{rotation:3.5,duration:1.15,ease:'sine.inOut',repeat:{int((S_F - S_E) / 1.15) - 1},yoyo:true,immediateRender:false}},{S_E + .1:.3f});")
for mid, a, b in (('mtn1i', t('سد'), t('طيب')), ('mtn2i', S_D, S_E), ('mtn3i', S_F, S_I)):
    A(f"tl.fromTo('#{mid}',{{scale:1.0}},{{scale:1.05,duration:{b - a:.2f},ease:'none',immediateRender:false}},{a:.3f});")
bob('moon1i', S_C + .2, S_D, amp=6, per=2.2); bob('moon2i', S_G + .4, S_I, amp=6, per=2.2); bob('moon3i', S_J + .3, S_K, amp=5, per=2.0)
bob('tank1i', S_K + .2, S_L - .4, amp=4, per=2.6); bob('pyli', t('المولدات'), S_J, amp=4, per=2.0)

# ---------- cards (Fusha) ----------
card('c1', 0, t('لا') - .1, [('s', 'في عُمان...', None), ('t', 'ماءٌ سيصعد الجبل', None)])
card('c2', t('لا') - .1, t('طيب') - .15, [('s', 'رفعُ الماء هنا ليس للشرب', t('للشرب')), ('s', 'ولا للزراعة', t('للزراعة')), ('s', 'مع الحفاظ على استخدامات السد المائية القائمة', t('للزراعة') + .5)], top=330)
card('c3', t('طيب') - .1, S_B - .1, [('s', 'إذن...', t('طيب')), ('big', 'لماذا؟', t('ليش'))], top=420)
card('c4', t('عشان'), t('المشكلة') - .1, [('s', 'ليخزّنوا فيه...', None), ('g', 'شمسَ الظهر', t('شمس'))])
card('c5', t('المشكلة') - .05, t('الشمس') - .1, [('s', 'المشكلة:', None), ('t', 'الكهرباء لا تُخزَّن بسهولة', t('الكهربا'))])
card('c6', t('الشمس') - .05, S_C, [('s', 'في الظهر تعطي الشمس الكثير', None), ('g', 'أحيانًا أكثر من حاجتنا', t('أحيانا'))])
card('c7', S_C + .05, S_D, [('s', 'وفي الليل؟', None), ('t', 'لا شيء', t('ولا', 2))])
card('c8', S_D + .05, t('الجبل') - .1, [('s', 'الجواب عند', None), ('t', 'سد وادي ضِيقة', t('سد', 2)), ('s', 'والجبل الأبيض فوقه...', t('والجبل'))])
card('c9', t('الجبل') - .05, S_E, [('s', 'الجبل...', None), ('g', 'سيصبح بطارية', t('بيصير'))])
card('c10', S_E + .05, t('ولما') - .1, [('s', 'حين ترفع شيئًا ثقيلًا...', t('لما')), ('g', 'تخزّن فيه طاقة', t('تخزن'))])
card('c11', t('ولما') - .05, t('وكل') - .1, [('s', 'وحين ينزل...', None), ('t', 'يعيد إليك أغلبها', t('يرجع'))])
card('c12', t('وكل') - .05, t('وهني') - .1, [('s', 'كلما ارتفع أكثر', None), ('g', 'خزّن أكثر', t('خزن'))])
card('c13', t('وهني') - .05, S_F, [('s', 'والشيء الثقيل هنا...', None), ('t', 'هو الماء', t('هو', 2))])
card('c14', S_F + .05, t('ترفع', 2) - .1, [('s', 'وقتَ سطوع الشمس', None), ('g', 'الكهرباء الفائضة', t('الكهربا', 2)), ('s', 'تشغّل مضخّات', t('تشغل'))])
card('c15', t('ترفع', 2) - .05, S_G, [('s', 'ترفع الماء من السد', None), ('t', 'إلى خزان جديد فوق الجبل', t('لخزان'))])
card('c16', S_G + .05, t('ولما', 2) - .1, [('s', 'وهناك...', None), ('t', 'ينتظر', t('ينتظر'))])
card('c17', t('ولما', 2) - .05, S_H + .1, [('s', 'وحين تغيب الشمس', None), ('s', 'أو يزيد استهلاك الكهرباء...', t('أو'))])
card('c18', S_H + .2, t('حوالي') - .1, [('g', 'ينطلق الماء نازلًا', t('ينطلق'))])
card('c19', t('حوالي') - .05, S_I, [('s', 'في مسار طوله نحو', None), ('t', '<span class="nm">٤٫٢ كم</span>', t('أربعة')), ('s', 'إلى محطة تحت الأرض', t('محطة'))])
card('c20', S_I + .05, t('المولدات') - .1, [('t', 'توربينات', t('توربينات')), ('s', 'أي: عجلات يدفعها الماء', t('يعني'))])
card('c21', t('المولدات') - .1, t('والسؤال') - .1, [('s', 'فتعمل', None), ('g', 'المولّدات', t('المولدات'))])
card('c22', t('والسؤال') - .05, S_K + .1, [('s', 'والسؤال الكبير:', None), ('big', 'كم؟', t('كم'))], top=300)
card('c23', S_K + .2, t('والمشروع') - .1, [('s', 'تخيّل خزان ماء', None)])
card('c24', t('والمشروع') - .05, t('وحوالي') - .1, [('s', 'القدرة المستهدفة: نحو', None), ('g', '<span id="n2000">٢٠٠٠</span> ميغاواط', t('ألفين'))])
card('c25', t('وحوالي') - .05, t('يعني', 2) - .1, [('s', 'ونحو', None), ('t', '<span id="n18">١٨</span> ألف ميغاواط ساعة', t('ثمنطعش'))])
card('c26', t('يعني', 2) - .05, S_L, [('s', 'أي إنه يعطي الكهرباء بكامل قدرته', None), ('g', 'حتى ٩ ساعات', t('تسع'))])
card('c27', S_L + .05, t('وهو') - .1, [('s', 'وهذا ليس خيالًا', None)])
card('c28', t('وهو') - .05, S_J2, [('t', 'الأول من نوعه في عُمان', t('الأول'))])
card('c29', S_J2 + .05, S_D2, [('s', 'نحو', None), ('g', '١٥٠٠ فرصة عمل', t('ألف', 2))])
card('c30', S_D2 + .05, S_M, [('s', 'التشغيل التجاري مستهدف في', None)])
card('c31', S_M + .05, t('تذكر') - .1, [('s', 'في المرة القادمة حين ترى', None), ('g', 'شمس الظهر...', None)])
card('c32', t('تذكر') - .05, t('يمكن') - .1, [('s', 'تذكّر أن ضوء بيتك', None), ('t', 'في الليل', t('الليل', 2))])
card('c33', t('يمكن') - .05, END, [('s', 'قد ينزل إليك من فوق جبل...', None), ('t', 'على شكل قطرة ماء', t('على'))])

# overlays, credit, pills, end card, mascot
B.append('<img class="abs full" id="grain" src="assets/grain.jpg" style="z-index:13;opacity:.16;mix-blend-mode:overlay">')
B.append('<div class="abs full vign" style="z-index:13"></div>')
B.append('<div class="credit" id="credit" style="top:132px;opacity:0;z-index:16"><span>رسوم توضيحية مولّدة بالذكاء الاصطناعي</span></div>')
setv('credit', 0, 'opacity:1')
A(f"tl.to('#credit',{{opacity:0,duration:.3}},{END - .3:.3f});")
B.append(endcard_collage(END, DUR - END, bg='assets/bg_teal.jpg', grain='assets/grain.jpg'))
tl.pop('endph', END + 0.05, d=.45); tl.blurin('endnm', END + 0.3); tl.blurin('endhd', END + 0.45)
B.append(pills_collage('عُمان القادمة', '#C9805F', dur=f'{END:.3f}'))
A("tl.fromTo('#pl',{opacity:0},{opacity:1,duration:.3},2.0);tl.fromTo('#pr',{opacity:0},{opacity:1,duration:.3},2.0);")
B.append(f'<svg id="madar" class="clip" data-start="0" data-duration="{END:.3f}" data-track-index="7" viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0;z-index:20;overflow:visible"></svg>')
MJ = f'''
const q=Madar.score({{x:930,y:1480,s:.2}});
q.attend(1.2,{{x:700}});
q.hold({S_D - .1:.2f});
q.land('discover',{t('بيصير'):.2f},{{blade:'human'}});
q.hold({S_H:.2f});
q.land('amaze',{t('تسع'):.2f});
q.home({END - 1.0:.2f},{END - .1:.2f});
const M=new Madar(document.getElementById('madar'),q.keys);M.t=0;
tl.to(M,{{t:{END:.2f},duration:{END:.2f},ease:'none'}},0);
'''
SFXL += [('drone.mp3', float(x), round(min(20.0, END - x), 2), .1) for x in range(0, int(END), 20) if END - x > .5]

CSSX = '''<style>
''' + PC_CSS + '''
@font-face{font-family:'ArefRuqaa';font-weight:700;src:url('assets/fonts/aref-700.woff2') format('woff2')}
.abs{position:absolute}
.full{left:0;top:0;width:1080px;height:1920px;object-fit:cover}
.cut{filter:drop-shadow(0 14px 14px rgba(0,0,0,.38));transform-origin:50% 50%}
.cut img{display:block;width:100%;height:100%;transform-origin:50% 50%}
#bouli{transform-origin:50% 0}
.wipe{width:120px;height:120px;border-radius:50%;z-index:12}
.vign{background:radial-gradient(ellipse at 50% 45%,transparent 55%,rgba(0,0,0,.45) 100%);pointer-events:none}
.glowdrop{filter:drop-shadow(0 0 22px rgba(89,224,214,.85)) drop-shadow(0 10px 10px rgba(0,0,0,.35))}
.card{position:absolute;left:140px;width:700px;display:flex;flex-direction:column;align-items:center;gap:14px;z-index:15;direction:rtl}
.card .ln{display:flex;justify-content:center;width:100%;filter:drop-shadow(0 8px 9px rgba(0,0,0,.38))}
.lb{display:inline-block;white-space:nowrap;transform-origin:50% 50%}
.lb.s{font-family:'Tajawal';font-weight:700;line-height:1.35;color:#17302E;background:#EFE5D0;padding:8px 30px 14px}
.lb.g{font-family:'ArefRuqaa';font-weight:700;line-height:1.25;color:#1A1A1A;background:#E8B74A;padding:6px 38px 20px}
.lb.t{font-family:'ArefRuqaa';font-weight:700;line-height:1.25;color:#F6EFE2;background:#1E6A65;padding:6px 38px 20px}
.lb .nm{font-family:'Cairo';font-weight:800;font-size:.78em;line-height:1.5}
.bigc{width:420px;height:420px;background:#EFE5D0;display:flex;align-items:center;justify-content:center}
.bigc span{font-family:'ArefRuqaa';font-weight:700;font-size:150px;color:#1E6A65;line-height:1;margin-top:-20px}
.rul{position:absolute;inset:0;background:rgba(239,229,208,.95);border:4px solid #1B2B2A;border-radius:8px;background-image:repeating-linear-gradient(to top,#1B2B2A 0 4px,transparent 4px 40px);background-size:55% 100%;background-repeat:no-repeat}
.rope{background:url('assets/ropetile.png') repeat-y;background-size:35px 74px;filter:drop-shadow(0 8px 8px rgba(0,0,0,.3))}
.gauge{width:110px;display:flex;flex-direction:column;align-items:center;gap:10px}
.glab{font-family:'Tajawal';font-weight:700;font-size:32px;color:#17302E;background:#EFE5D0;padding:2px 14px 6px;white-space:nowrap;direction:rtl;box-shadow:0 6px 10px rgba(0,0,0,.3)}
.gbody{position:relative;width:96px;height:420px;border:7px solid #1B2B2A;border-radius:22px;background:#EFE5D0;overflow:hidden;box-shadow:0 10px 22px rgba(0,0,0,.35)}
.gfill{position:absolute;left:6px;right:6px;bottom:6px;height:394px;border-radius:14px;background:linear-gradient(0deg,#D99E2E,#FFE08A);transform-origin:50% 100%}
.sp{position:absolute;width:22px;height:22px;border-radius:50%;background:#FFD76A;box-shadow:0 0 12px #FFD76A}
.wl{width:26px;height:20px;border-radius:4px;background:#FFC85A;box-shadow:0 0 18px 6px rgba(255,200,90,.75)}
.lab{font-family:'Tajawal';font-weight:700;font-size:40px;color:#17302E;background:#EFE5D0;padding:8px 22px 14px;direction:rtl;white-space:nowrap;z-index:14}
.lab.gold{background:#E8B74A;color:#1A1A1A;font-family:'Cairo';font-weight:800;font-size:46px}
.lab.small{font-size:30px}
.lab.eq{font-family:'Cairo';font-weight:800;font-size:50px;background:#1E6A65;color:#F6EFE2}
.doc{width:740px;height:900px;background:#FBF7EE;box-shadow:0 22px 40px rgba(0,0,0,.35)}
.stampw{display:flex;justify-content:center}
.stamp2{display:inline-flex;flex-direction:column;align-items:center;background:rgba(246,239,226,.96);border:6px double #A63C2F;border-radius:14px;padding:8px 30px 14px;box-shadow:0 16px 34px rgba(0,0,0,.45);direction:rtl}
.stamp2 .s1{font-family:'ArefRuqaa';font-weight:700;font-size:64px;color:#A63C2F;line-height:1.2;white-space:nowrap}
.stamp2 .s2{font-family:'Tajawal';font-weight:700;font-size:34px;color:#1D2B2E;white-space:nowrap}
.stamp2.big .y{font-family:'Cairo';font-weight:800;font-size:170px;color:#A63C2F;line-height:1.1}
#credit span{font-size:28px;background:rgba(16,42,67,.8)}
#pills{z-index:25}
.cal2{width:480px;height:560px;background:#FBF7EE;box-shadow:0 22px 40px rgba(0,0,0,.4);overflow:hidden}
.cal2 .ct{height:120px;background:#1E6A65}
.cal2 .rg{position:absolute;top:30px;width:28px;height:60px;border-radius:14px;background:#EFE5D0;border:4px solid #1B2B2A}
.cal2 .cl{position:absolute;left:60px;top:260px;width:75%;height:16px;border-radius:8px;background:#D8CFBB}
#end{z-index:30}
</style>'''

html = page('الجبل البطارية', DUR, CSSX + '\n'.join(B), '\n'.join(tl.lines), MJ, 'voice.mp3', SFXL)
open(P + '/index.html', 'w').write(html)
print('ok DUR', DUR, 'END', END, [round(x, 2) for x in (S_B, S_C, S_D, S_E, S_F, S_G, S_H, S_I, S_J, S_K, S_L, S_J2, S_D2, S_M)])
