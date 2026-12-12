import sys, json, os, shutil
W = '/home/claude/work'
sys.path.insert(0, W)
from hfb import *
from style_notes import Notes, GAP, INK, GREY, YEL
S = W + '/mon'; R = S + '/raw'; SFX = W + '/sfx'; P = S + '/proj'
VO = 44.40; END = 44.7; DUR = END + 3.0
GOLD = '#D9A441'; GD = '#9A6B12'; COR = '#E76F51'; NAVY = '#102A43'
v = Video(P, 'C', DUR, GOLD)
shutil.copy(S + '/vo.mp3', P + '/assets/vo.mp3')
n = Notes(v, GD)

def sticker(eid, src, t0, r, cx, cy, d, instant=False, rot=0):
    m = v.prep_img(src, eid, d, d)
    top = r * GAP + cy - d // 2
    n.raw(f'<div id="{eid}" class="stk" style="left:{cx-d//2}px;top:{top}px;width:{d}px;height:{d}px"><img src="{m}" style="width:100%;height:100%;object-fit:cover;border-radius:50%"/></div>',
          f'tl.set("#{eid}",{{opacity:1,rotation:{rot}}},0);' if instant else
          f'tl.set("#{eid}",{{opacity:0}},0);tl.fromTo("#{eid}",{{opacity:1,x:300,rotation:{rot+25},scale:0.7}},{{x:0,rotation:{rot},scale:1,duration:0.55,ease:"back.out(1.7)"}},{t0:.3f});')

def pill(eid, text, t0, r, x, y, bg=GOLD, fg=NAVY, size=58, w=None):
    top = r * GAP + y
    n.raw(f'<div id="{eid}" class="cap" style="left:{x}px;top:{top}px;background:{bg};color:{fg};font-size:{size}px;{'width:%dpx;text-align:center;' % w if w else ''}">{text}</div>',
          f'tl.set("#{eid}",{{opacity:0}},0);tl.fromTo("#{eid}",{{opacity:1,scale:0.3,transformOrigin:"50% 50%"}},{{scale:1,duration:0.4,ease:"back.out(2.4)"}},{t0:.3f});')

PROBE = f'''<g><rect x="-34" y="-26" width="68" height="52" rx="8" fill="{GOLD}" stroke="{NAVY}" stroke-width="5"/><rect x="-120" y="-14" width="80" height="28" fill="#2CB1BC" stroke="{NAVY}" stroke-width="5"/><rect x="40" y="-14" width="80" height="28" fill="#2CB1BC" stroke="{NAVY}" stroke-width="5"/><circle cx="0" cy="0" r="9" fill="{NAVY}"/></g>'''

# R0 kinetic hook over the Sun (dark)
n.raw(f'<div id="r0bg" class="abs" style="top:0;width:1080px;height:1920px;background:{NAVY}"></div>', 'tl.set("#r0bg",{opacity:1},0);')
sticker('sun0', R + '/sun.jpg', 0, 0, 540, 770, 500, instant=True)
n.write('k1', 'الأصعب', 0, 0, 250, size=170, color='#F8F5F0', font='cairo', weight=800, instant=True)
n.write('k2', 'أن تقترب', 0, 0, 1040, size=140, color=GOLD, font='cairo', weight=800, instant=True)
n.write('k3', 'من الشمس', 0, 0, 1200, size=110, color='#F8F5F0', font='cairo', weight=800, instant=True)
v.js.append('tl.fromTo("#sun0",{scale:1},{scale:1.12,duration:5.5,ease:"none"},0);tl.fromTo("#k2",{scale:1},{scale:1.1,duration:0.25,yoyo:true,repeat:1,ease:"power2.out"},3.1);tl.fromTo("#k1",{opacity:1},{opacity:0.45,duration:0.3},2.5);')
# R1 launch -> Mercury
n.cam(5.45, 1)
sticker('e1', R + '/earth.jpg', 5.6, 1, 760, 520, 300)
sticker('m1', R + '/mercury2.jpg', 9.84, 1, 280, 520, 240)
n.raw(f'<svg id="pr1" class="abs" style="left:0;top:{GAP}px;z-index:7" width="1080" height="1300" viewBox="0 0 1080 1300"><path id="pa1" d="M700 560 Q520 300 330 560" fill="none" stroke="{NAVY}" stroke-width="7" stroke-dasharray="18 14" opacity=".7"/><g id="pb1" transform="translate(700 560) scale(.8)">{PROBE}</g></svg>',
      'tl.set("#pr1",{opacity:0},0);tl.set("#pr1",{opacity:1},6.0);tl.fromTo("#pa1",{opacity:0},{opacity:.7,duration:.3},9.1);'
      'tl.fromTo("#pb1",{attr:{transform:"translate(700 560) scale(.8)"}},{attr:{transform:"translate(330 560) scale(.8)"},duration:3.0,ease:"power1.inOut"},9.2);')
pill('y1', ar(2018), 7.76, 1, 640, 760)
n.write('t1', '«بيبي كولومبو»', 6.0, 1, 230, size=84, color=NAVY)
pill('y2', f'نوفمبر {ar(2026)}', 11.1, 1, 160, 760, bg='#2CB1BC')
n.write('t1b', 'وصل مدار عطارد', 10.0, 1, 960, size=80)
# R2 8 years
n.cam(12.7, 2)
n.write('t2', f'{ar(8)} سنوات', 13.06, 2, 300, size=160, color=GD, font='cairo', weight=800, extra='white-space:nowrap;')
n.write('t2b', 'لأقرب كوكب إلى الشمس!', 14.08, 2, 560, size=84)
sticker('m2', R + '/mercury2.jpg', 14.6, 2, 540, 1000, 280, rot=-6)
# R3 why: gravity speeds you up
n.cam(15.95, 3)
n.write('t3', 'السبب؟', 16.13, 3, 240, size=110, color=NAVY)
sticker('s3', R + '/sun.jpg', 16.4, 3, 790, 700, 320)
n.raw(f'<svg id="pr3" class="abs" style="left:0;top:{3*GAP}px;z-index:7" width="1080" height="1300" viewBox="0 0 1080 1300"><g id="sl3" stroke="{COR}" stroke-width="8" stroke-linecap="round" opacity="0"><line x1="120" y1="660" x2="40" y2="660"/><line x1="130" y1="700" x2="20" y2="700"/><line x1="120" y1="740" x2="40" y2="740"/></g><g id="pb3" transform="translate(180 700) scale(.9)">{PROBE}</g></svg>',
      'tl.set("#pr3",{opacity:0},0);tl.set("#pr3",{opacity:1},16.9);tl.fromTo("#pb3",{attr:{transform:"translate(180 700) scale(.9)"}},{attr:{transform:"translate(560 700) scale(.9)"},duration:3.2,ease:"power3.in"},17.0);'
      'tl.to("#sl3",{opacity:1,duration:.2},18.6);tl.fromTo("#sl3",{x:0},{x:420,duration:1.6,ease:"power3.in"},18.6);')
n.write('t3b', 'الجاذبية تُسرّعك', 18.56, 3, 1000, size=96, color=COR)
# R4 brakes not push
n.cam(20.38, 4)
n.write('t4', 'المسبار يحتاج…', 20.6, 4, 260, size=84)
pill('c4a', 'دفعة ✗', 21.6, 4, 290, 400, bg='#E5E1D8', fg=GREY, size=76, w=500)
pill('c4b', 'فرامل ✓', 22.62, 4, 290, 560, bg=COR, fg='#FFFFFF', size=80, w=500)
n.strike('k4', 22.0, 4, 360, 440, 360, color=NAVY)
sticker('r4', R + '/road.jpg', 23.3, 4, 540, 960, 340, rot=4)
n.write('t4b', 'كسيارة تنزل عقبة طويلة', 23.6, 4, 1170, size=64)
# R5 flybys
n.cam(25.45, 5)
n.write('t5', 'مرّ قرب…', 25.55, 5, 240, size=80, color=GREY)
for k, (img, nm, cnt, t) in enumerate([('earth', 'الأرض', 1, 26.16), ('venus', 'الزهرة', 2, 27.04), ('mercury2', 'عطارد', 6, 28.4)]):
    cy = 520 + k * 270
    sticker(f'f5{k}', R + f'/{img}.jpg', t, 5, 760, cy, 220, rot=(-5, 4, -3)[k])
    n.write(f'f5n{k}', nm, t + 0.1, 5, cy - 60, size=70, x=240, w=380, align='right')
    pill(f'f5c{k}', f'× {ar(cnt)}', t + 0.25, 5, 200, cy - 50, size=64)
# R6 each pass slows it
n.cam(29.95, 6)
n.write('t6', 'كل مرور يُبطئه', 30.0, 6, 240, size=96, color=GD)
sticker('m6', R + '/mercury2.jpg', 31.0, 6, 540, 760, 360)
n.raw(f'<svg id="or6" class="abs" style="left:0;top:{6*GAP}px;z-index:7" width="1080" height="1300" viewBox="0 0 1080 1300"><ellipse id="el6" cx="540" cy="760" rx="420" ry="300" fill="none" stroke="{NAVY}" stroke-width="6" stroke-dasharray="16 12"/><g id="pb6" transform="translate(960 760) scale(.6)">{PROBE}</g></svg>',
      'tl.set("#or6",{opacity:0},0);tl.set("#or6",{opacity:1},31.2);tl.fromTo("#el6",{attr:{rx:420,ry:300}},{attr:{rx:270,ry:250},duration:3.0,ease:"power2.out"},31.3);'
      'tl.fromTo("#pb6",{attr:{transform:"translate(960 760) scale(.6)"}},{attr:{transform:"translate(810 760) scale(.6)"},duration:3.0,ease:"power2.out"},31.3);')
n.write('t6b', 'حتى أمسكه عطارد', 33.84, 6, 1150, size=80)
# R7 question
n.cam(35.3, 7)
n.write('t7', 'لو كنت مكانهم؟', 35.36, 7, 250, size=96)
pill('q7a', 'رحلة سريعة؟', 36.59, 7, 240, 440, bg='#E5E1D8', fg=NAVY, size=72, w=600)
pill('q7b', 'أم وصول مضمون؟', 37.8, 7, 240, 600, bg=GOLD, fg=NAVY, size=64, w=600)
n.write('t7c', 'اكتبوا لنا في التعليقات', 38.78, 7, 760, size=90, color=GD)
# R8 next
n.cam(39.6, 8)
n.write('t8', 'تابعوا «خذوها مني!»', 39.63, 8, 250, size=80)
n.write('t8a', 'الحلقة القادمة:', 41.01, 8, 400, size=70, color=GREY)
n.raw(f'<svg id="lk8" class="abs" style="left:390px;top:{8*GAP+560}px;z-index:7" width="300" height="320" viewBox="0 0 300 320"><path d="M80 140 V90 a70 70 0 0 1 140 0 V140" fill="none" stroke="{NAVY}" stroke-width="22"/><rect x="40" y="140" width="220" height="160" rx="22" fill="{GOLD}" stroke="{NAVY}" stroke-width="8"/><circle cx="150" cy="210" r="18" fill="{NAVY}"/><rect x="143" y="215" width="14" height="45" fill="{NAVY}"/></svg>',
      'tl.set("#lk8",{opacity:0},0);tl.fromTo("#lk8",{opacity:1,y:-200,rotation:-10},{y:0,rotation:0,duration:0.6,ease:"bounce.out"},42.1);')
n.write('t8b', f'قفلٌ لم يُفتح منذ {ar(400)} عام', 42.16, 8, 940, size=84, color=GD)

words = clean_words(json.load(open(S + '/words.json'))['words'])
reps = [(['ألفين', 'وثمنتعش'], ar(2018)), (['ألفين', 'وستة', 'وعشرين'], ar(2026)), (['ثمان', 'سنين'], f'{ar(8)} سنين'), (['أربع', 'مية'], ar(400)), (['ست', 'مرات'], f'{ar(6)} مرات')]
words = apply_subs(words, reps)
v.subtitles(group(words, 4), END)
v.endcard(END)
for f, t, vol in [('1714', 5.5, 0.06), ('2358', 7.76, 0.08), ('1491', 9.2, 0.07), ('3005', 13.06, 0.09), ('1490', 17.0, 0.07), ('2358', 22.62, 0.08),
                  ('1530', 23.3, 0.08), ('3005', 28.4, 0.08), ('2350', 31.3, 0.06), ('2358', 37.8, 0.07), ('1104', 39.6, 0.08), ('871', END, 0.08)]:
    v.sfx(f'{SFX}/{f}.mp3', t, vol)

css = n.css() + f'''
#page{{background-image:none!important;background-color:#F6EBD6!important}}
#k1,#k2,#k3{{z-index:9!important;text-shadow:0 6px 18px rgba(0,0,0,.5)}}
.stk{{position:absolute;border-radius:50%;border:12px solid #fff;box-shadow:0 14px 26px rgba(0,0,0,.28);z-index:6;overflow:hidden;background:#000}}
.cap{{position:absolute;border-radius:60px;padding:6px 34px 14px;font-family:"Cairo";font-weight:800;direction:rtl;white-space:nowrap;z-index:8;box-shadow:0 6px 0 rgba(16,42,67,.25)}}
'''
bg = n.page_html() + f'''
<div id="pill-me" class="pill">أ. هيثم الجهوري</div>
<div id="pill-se" class="pill"><span class="dot">خ</span>خذوها مني!</div>'''
v.js.append('tl.set(["#pill-me","#pill-se"],{opacity:0},0);tl.fromTo(["#pill-me","#pill-se"],{opacity:0,y:-24},{opacity:1,y:0,duration:0.3,ease:"power3.out"},2.0);')
v.write(css, bg, VO)
print('ok', DUR)
