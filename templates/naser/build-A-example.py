import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from hfb import *
S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = S + '/sun/raw'; SFX = S + '/sfx'
P = S + '/sun/proj'
VO = 73.0; END = 73.3; DUR = END + 3.0
v = Video(P, 'A', DUR, '#2CB1BC')
shutil.copy(S + '/sun/vo.mp3', P + '/assets/vo.mp3')

TQ = '#2CB1BC'
FW, FH = 600, 470   # framed media size

def frame(eid, src, t0, t1, kind='video', x=240, y=250, w=FW, h=FH, rot=-1.5, enter='drop', exit='fade', ss=0, hdr=False, kb=True, name=None):
    name = name or eid
    if kind == 'video':
        m = v.prep_video(src, name, w, h, t1 - t0 + 0.6, ss=ss, hdr=hdr)
        inner = f'<video id="{eid}v" class="clip" src="{m}" muted playsinline data-start="{t0:.2f}" data-duration="{t1-t0:.2f}" data-track-index="2" style="width:{w}px;height:{h}px;object-fit:cover;display:block"></video>'
    else:
        m = v.prep_img(src, name, w, h)
        inner = f'<div style="width:{w}px;height:{h}px;overflow:hidden"><img id="{eid}i" src="{m}" style="width:100%;height:100%;object-fit:cover;display:block"/></div>'
    html = f'''<div id="{eid}" class="pin" style="left:{x}px;top:{y}px;width:{w+24}px;height:{h+24}px">{inner}<i class="mag" style="left:{w*0.22:.0f}px"></i><i class="mag" style="left:{w*0.78:.0f}px"></i></div>'''
    js = v.window(eid, t0, t1, enter=enter, exit=exit)
    if kind == 'img' and kb:
        js += f'\ntl.fromTo("#{eid}i",{{scale:1.12,x:20}},{{scale:1.0,x:-10,duration:{t1-t0:.2f},ease:"none"}},{t0:.3f});'
    v.add(html, js)

def chalk(eid, text, t0, t1, y, size=78, color='#F4F1E8', wd=None, x=140, w=700, erase=None, weight=800, fam='Cairo', align='center', extra=''):
    wd = wd or min(1.1, 0.12 + 0.045 * len(text))
    html = f'<div id="{eid}" class="chalk" style="left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;color:{color};font-family:{fam};font-weight:{weight};text-align:{align};{extra}"><span id="{eid}s" class="ink">{text}</span></div>'
    js = [f'tl.set("#{eid}",{{opacity:0}},0);tl.set("#{eid}",{{opacity:1}},{t0:.3f});',
          f'tl.fromTo("#{eid}s",{{clipPath:"inset(-20% 0% -20% 100%)"}},{{clipPath:"inset(-20% 0% -20% 0%)",duration:{wd:.2f},ease:"none"}},{t0:.3f});']
    if erase:
        js.append(f'tl.fromTo("#{eid}s",{{clipPath:"inset(-20% 0% -20% 0%)"}},{{clipPath:"inset(-20% 100% -20% 0%)",duration:0.35,ease:"power1.in",immediateRender:false}},{erase:.3f});')
        js.append(f'tl.set("#{eid}",{{opacity:0}},{erase+0.36:.3f});')
    elif t1 is not None:
        js.append(f'tl.to("#{eid}",{{opacity:0,duration:0.2}},{t1-0.2:.3f});tl.set("#{eid}",{{opacity:0}},{t1:.3f});')
    v.add(html, '\n'.join(js))

def eraser(t, y=820, h=420):
    eid = v.id('er')
    v.add(f'<div id="{eid}" class="eraser" style="top:{y}px;height:{h}px"></div>',
          f'tl.set("#{eid}",{{opacity:0,x:900}},0);tl.set("#{eid}",{{opacity:1}},{t:.3f});tl.to("#{eid}",{{x:-1000,duration:0.42,ease:"power1.inOut"}},{t:.3f});tl.set("#{eid}",{{opacity:0}},{t+0.43:.3f});')

def counter(eid, a, b, t0, dur, y, size=150, suffix='', color=TQ, t1=None):
    html = f'<div id="{eid}" class="chalk" style="left:140px;top:{y}px;width:700px;font-size:{size}px;color:{color};font-family:Cairo;font-weight:800;text-align:center"><span id="{eid}n">{ar(a)}</span><span>{suffix}</span></div>'
    js = f'''tl.set("#{eid}",{{opacity:0}},0);tl.set("#{eid}",{{opacity:1}},{t0:.3f});
(function(){{const o={{v:{a}}};tl.to(o,{{v:{b},duration:{dur},ease:"power3.out",onUpdate:()=>{{document.getElementById("{eid}n").textContent=String(Math.round(o.v)).replace(/\\d/g,d=>"٠١٢٣٤٥٦٧٨٩"[d])}}}},{t0:.3f});}})();'''
    if t1: js += f'\ntl.to("#{eid}",{{opacity:0,duration:0.2}},{t1-0.2:.3f});tl.set("#{eid}",{{opacity:0}},{t1:.3f});'
    v.add(html, js)

# ---------------- scenes ----------------
# 1 hook (cover frame at t=0: text + photo already visible)
v.add(f'<div id="hook" class="grp"><div class="pin" style="left:240px;top:250px;width:624px;height:494px"><video id="hookv" class="clip" src="{v.prep_video(R+"/5897643.mp4","hook",FW,FH,7.0,ss=1.0)}" muted playsinline data-start="0" data-duration="6.6" data-track-index="2" style="width:600px;height:470px;object-fit:cover;display:block"></video><i class="mag" style="left:132px"></i><i class="mag" style="left:468px"></i></div>'
      f'<div class="chalk" style="left:140px;top:790px;width:700px;font-size:60px;font-family:Cairo;font-weight:800;text-align:center;color:#2CB1BC">انته «بصري»؟</div><div class="chalk" style="left:140px;top:890px;width:700px;font-size:84px;font-family:Cairo;font-weight:800;text-align:center;color:#F4F1E8;line-height:1.3">{ar(9)} من كل {ar(10)}<br>معلمين يصدقونها</div></div>',
      'tl.set("#hook",{opacity:1},0);tl.to("#hook",{opacity:0,duration:0.25},6.35);tl.set("#hook",{opacity:0},6.6);')
chalk('c1', 'والعلم؟', 4.27, 6.6, 1110, size=70, color=TQ)
chalk('c1b', 'ما لقى لها دليل', 5.3, 6.6, 1200, size=60, color=TQ, weight=700)
# 2 parent & son
frame('f2', R + '/9115983.mp4', 6.7, 13.0, ss=0.5, enter='slide')
chalk('c2', '«انته بصري…»', 10.08, 13.0, 820, size=86, color='rgba(244,241,232,.55)')
chalk('c2b', 'ما تفهم إلا بالصور', 11.2, 13.0, 950, size=60, color='rgba(244,241,232,.55)', weight=700)
# 3 three styles with three mini frames
for k, (img, word, t) in enumerate([('sketch.jpg', 'بصري', 14.72), ('headphones.jpg', 'سمعي', 15.4), ('block.jpg', 'حركي', 16.0)]):
    xx = 620 - k * 240
    frame(f'm3{k}', R + '/' + img, t - 0.1, 20.5, kind='img', x=xx - 20, y=430, w=200, h=250, rot=0, enter='drop', name=f'm3{k}')
    chalk(f'c3{k}', word, t, 20.5, 720, size=58, x=xx - 10, w=220, color='rgba(244,241,232,.55)')
chalk('c3t', 'أنماط التعلّم', 13.3, 20.5, 270, size=74)
# 4 the claim (pale = common belief)
chalk('c4', 'كل طالب ← على نمطه', 17.44, 39.9, 900, size=64, color='rgba(244,241,232,.5)', erase=39.9)
chalk('c4b', 'يتعلم أفضل؟', 19.36, 39.9, 1010, size=64, color='rgba(244,241,232,.5)', erase=39.95)
v.add('', 'tl.to(["#c4","#c4b"],{opacity:0,duration:0.2},28.2);tl.to(["#c4","#c4b"],{opacity:1,duration:0.25},39.2);')
# 5 research 2020 (frame top, counters below the belief? -> belief hides during 20.6-39.9 behind media? keep belief on board; numbers above)
frame('f5', R + '/13721415.mp4', 20.6, 28.3, w=600, h=330, y=240, ss=0.0, enter='drop')
chalk('c5y', f'{ar(2020)}', 20.96, 28.3, 600, size=60, color=TQ)
chalk('c5a', f'{ar(37)} دراسة', 23.04, 28.3, 680, size=52, x=500, w=340)
chalk('c5b', f'+{ar(15)} ألف معلم', 25.36, 28.3, 680, size=52, x=140, w=360)
chalk('c5c', f'{ar(18)} دولة', 27.04, 28.3, 760, size=52, x=320, w=340)
# 6 89%
v.add('<svg id="pie" class="abs" style="left:340px;top:270px" width="400" height="400" viewBox="0 0 400 400"><circle cx="200" cy="200" r="150" fill="none" stroke="rgba(244,241,232,.25)" stroke-width="22"/><circle id="pieA" cx="200" cy="200" r="150" fill="none" stroke="#2CB1BC" stroke-width="22" stroke-linecap="round" stroke-dasharray="942.5" stroke-dashoffset="942.5" transform="rotate(-90 200 200)" filter="url(#chalkf)"/></svg>',
      'tl.set("#pie",{opacity:0},0);tl.set("#pie",{opacity:1},28.4);tl.to("#pieA",{strokeDashoffset:942.5*(1-0.891),duration:1.6,ease:"power3.out"},28.53);tl.to("#pie",{opacity:0,duration:0.25},30.95);tl.set("#pie",{opacity:0},31.2);')
counter('n6', 0, 89, 28.53, 1.6, 410, size=92, suffix='٪', t1=31.2)
chalk('c6', 'منهم يصدقونها', 29.76, 31.2, 700, size=64)
# 7 review of research
frame('f7', R + '/32903391.mp4', 31.2, 35.4, w=600, h=430, ss=0.2, enter='slide')
frame('f7b', R + '/36114346.mp4', 35.4, 39.8, w=600, h=430, ss=12.0, enter='cut', name='notes')
chalk('c7', 'قبلها بسنين: مراجعة للأبحاث', 32.04, 39.8, 720, size=48, weight=700, fam='Tajawal')
chalk('c7y', f'{ar(2008)}', 33.12, 39.8, 800, size=64, color=TQ)
chalk('c7b', 'تجربة تثبت؟', 36.0, 39.8, 1110, size=60, color=TQ)
# 8 no strong evidence (eraser wipes the belief)
eraser(39.82, 880, 260)
chalk('c8', 'ما لقوا دليل قوي', 40.04, 47.0, 900, size=84, color=TQ)
# 9 preference is real
frame('f9', R + '/8363252.mp4', 41.4, 47.0, w=600, h=430, ss=1.0, enter='drop')
chalk('c9', 'التفضيل ✓ موجود', 45.64, 47.0, 1040, size=64)
# 10 one way = box
frame('f10', R + '/37892573.mp4', 47.0, 49.8, w=600, h=430, ss=1.0, hdr=True, enter='iris')
chalk('c10', 'طريقة وحدة', 48.8, 49.8, 880, size=84, extra='border:5px solid rgba(244,241,232,.8);border-radius:12px;padding:0 10px;')
# 11 vary: the three frames return together
for k, (img, word) in enumerate([('sketch.jpg', 'صورة'), ('headphones.jpg', 'صوت'), ('block.jpg', 'حركة')]):
    xx = 620 - k * 240
    frame(f'm11{k}', R + '/' + img, 51.0 + k * 0.15, 53.25, kind='img', x=xx - 20, y=430, w=200, h=250, enter='drop', name=f'm3{k}')
    chalk(f'c11{k}', word, 51.1 + k * 0.15, 53.25, 720, size=56, x=xx - 10, w=220, color=TQ)
chalk('c11', 'نوّع الشرح للكل', 51.88, 53.25, 270, size=74, color=TQ)
# 12 close the book and recall
frame('f12', R + '/paper.jpg', 53.3, 56.45, kind='img', w=600, h=430, enter='slide', name='paper')
chalk('c12', 'سكّر الكتاب ← تذكّر', 54.2, 56.45, 880, size=66)
# 13 good news 78 -> 37 bars
v.add('''<svg id="bars" class="abs" style="left:240px;top:300px" width="600" height="520" viewBox="0 0 600 520"><line x1="20" y1="470" x2="580" y2="470" stroke="rgba(244,241,232,.8)" stroke-width="5" filter="url(#chalkf)"/>
<rect x="360" y="70" width="150" height="400" fill="none" stroke="rgba(244,241,232,.35)" stroke-width="3" stroke-dasharray="12 10"/><rect x="90" y="70" width="150" height="400" fill="none" stroke="rgba(44,177,188,.4)" stroke-width="3" stroke-dasharray="12 10"/><rect id="barA" x="360" y="470" width="150" height="0" fill="rgba(244,241,232,.55)" filter="url(#chalkf)"/><rect id="barB" x="90" y="470" width="150" height="0" fill="#2CB1BC" filter="url(#chalkf)"/></svg>''',
      'tl.set("#bars",{opacity:0},0);tl.set("#bars",{opacity:1},57.4);tl.to("#barA",{attr:{y:470-78*5,height:78*5},duration:0.9,ease:"power3.out"},60.48);tl.to("#barB",{attr:{y:470-37*5,height:37*5},duration:0.9,ease:"power3.out"},62.08);tl.to("#bars",{opacity:0,duration:0.25},65.3);tl.set("#bars",{opacity:0},65.55);')
chalk('c13', 'بعد ما شافوا الأدلة', 57.48, 65.55, 230, size=56, weight=700, fam='Tajawal')
counter('n13a', 0, 78, 60.48, 0.9, 820, size=80, suffix='٪', color='rgba(244,241,232,.75)', t1=65.55)
counter('n13b', 0, 37, 62.08, 0.9, 820, size=80, suffix='٪', t1=65.55)
v.add('<style>#n13a{left:520px!important;width:300px!important}#n13b{left:250px!important;width:300px!important}</style>')
chalk('c13q', 'قبل', 57.7, 65.55, 935, size=44, x=520, w=300, color='rgba(244,241,232,.75)', weight=700, fam='Tajawal')
chalk('c13r', 'بعد', 57.9, 65.55, 935, size=44, x=250, w=300, color=TQ, weight=700, fam='Tajawal')
chalk('c13c', 'الفكرة تتغير… لما نعرف', 63.2, 65.55, 1040, size=64, color=TQ)
# 14 question (wide shot)
chalk('c14', 'بصري؟', 67.2, 68.55, 560, size=110, x=470, w=380)
chalk('c14b', 'سمعي؟', 67.84, 68.55, 560, size=110, x=140, w=380, color=TQ)
chalk('c14q', 'وانته… كنت تحسب نفسك', 65.6, 68.55, 420, size=60, weight=700, fam='Tajawal')
v.add('', 'tl.to("#cam",{scale:0.86,y:-40,duration:0.8,ease:"power2.inOut"},65.5);tl.to("#cam",{scale:1,y:0,duration:0.6,ease:"power2.inOut"},68.5);')
# 15 teaser
frame('f15', R + '/13721415.mp4', 68.62, 73.25, w=600, h=380, y=240, ss=0.0, enter='star', name='pages2')
chalk('c15a', f'الحلقة {ar(3)}', 68.62, 73.25, 690, size=56, color=TQ)
chalk('c15', f'تقرأ الدرس {ar(5)} مرات…', 69.64, 73.25, 790, size=68)
chalk('c15b', 'وتنساه. ليش؟', 71.4, 73.25, 900, size=76, color=TQ)

# ---------------- subtitles ----------------
words = clean_words(json.load(open(S + '/sun/words.json'))['words'])
reps = [(['تسعة', 'من', 'كل', 'عشرة'], f'{ar(9)} من كل {ar(10)}'), (['ألفين', 'وعشرين'], ar(2020)), (['سبعة', 'وثلاثين'], ar(37)),
        (['خمستاعش', 'ألف'], f'{ar(15)} ألف'), (['ثمانية', 'عشر'], ar(18)), (['تسعة', 'وثمانين', 'بالمية'], ar(89) + '٪'),
        (['ثمانية', 'وسبعين', 'بالمية'], ar(78) + '٪'), (['خمس', 'مرات'], f'{ar(5)} مرات')]
words = apply_subs(words, reps)
v.subtitles(group(words, 4), END)
v.endcard(END)

# ---------------- sfx (every 8-10 s, under voice) ----------------
for f, t, vol in [('2372', 0.05, 0.07), ('2385', 4.25, 0.08), ('1489', 6.6, 0.07), ('2370', 13.3, 0.08), ('2998', 23.0, 0.08), ('3083', 28.5, 0.07),
                  ('1490', 31.1, 0.06), ('2380', 39.8, 0.09), ('2386', 45.6, 0.08), ('1061', 47.0, 0.08), ('2372', 51.9, 0.08), ('1104', 53.3, 0.08),
                  ('2384', 60.5, 0.08), ('1063', 65.5, 0.07), ('2370', 69.6, 0.08), ('3005', END, 0.08)]:
    v.sfx(f'{SFX}/{f}.mp3', t, vol)

css = '''
#cam{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:540px 760px}
.wall{position:absolute;left:-400px;top:-300px;width:1880px;height:2600px;background:linear-gradient(180deg,#E8DDC7 0%,#DCCFB4 70%,#CBB997 100%)}
.board{position:absolute;left:34px;top:186px;width:1012px;height:1160px;border-radius:14px;background:#7A4E2A;box-shadow:0 14px 40px rgba(0,0,0,.35),inset 0 0 0 4px #5E3A1E}
.slate{position:absolute;left:22px;top:22px;right:22px;bottom:22px;border-radius:6px;background:radial-gradient(ellipse at 40% 35%,#2F5446 0%,#244537 55%,#1B3529 100%)}
.tray{position:absolute;left:60px;top:1336px;width:960px;height:26px;background:#6B4423;border-radius:4px;box-shadow:0 6px 10px rgba(0,0,0,.25)}
.chalk{position:absolute;direction:rtl;line-height:1.3;white-space:nowrap;z-index:20;filter:url(#chalkf)}
.ink{display:inline-block}
.pin{position:absolute;background:#F4F1E8;padding:12px;box-shadow:0 10px 24px rgba(0,0,0,.35);z-index:15}
.mag{position:absolute;top:-12px;width:30px;height:30px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#e8857a,#C0392B);box-shadow:0 3px 5px rgba(0,0,0,.35)}
.grp{position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:15}
.eraser{position:absolute;left:0;width:1080px;z-index:30;background:linear-gradient(90deg,rgba(36,69,55,0) 0%,rgba(52,88,72,.95) 30%,rgba(52,88,72,.95) 70%,rgba(36,69,55,0) 100%);filter:blur(10px)}
#season{position:absolute;right:52px;top:128px;font-family:"Tajawal";font-weight:700;font-size:24px;color:rgba(255,255,255,.85);direction:rtl;z-index:60;text-shadow:0 1px 3px rgba(0,0,0,.5)}
#clock{position:absolute;left:496px;top:58px;width:88px;height:88px;z-index:50}
'''
bg = f'''<svg width="0" height="0" style="position:absolute"><filter id="chalkf" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed="7" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="3"/><feComponentTransfer><feFuncA type="table" tableValues="0 0.92"/></feComponentTransfer></filter></svg>
<div id="cam"><div class="wall"></div>
<svg class="abs" style="opacity:.10" width="1080" height="1920"><defs><pattern id="st" width="160" height="160" patternUnits="userSpaceOnUse"><g fill="none" stroke="#7A4E2A" stroke-width="3" transform="translate(80 80)"><rect x="-34" y="-34" width="68" height="68"/><rect x="-34" y="-34" width="68" height="68" transform="rotate(45)"/></g></pattern></defs><rect width="1080" height="1920" fill="url(#st)"/></svg>
<div class="board"><div class="slate"><svg class="abs" width="968" height="1116" style="opacity:.09"><g transform="translate(70 80)" fill="none" stroke="#F4F1E8" stroke-width="3"><rect x="-34" y="-34" width="68" height="68"/><rect x="-34" y="-34" width="68" height="68" transform="rotate(45)"/></g></svg></div></div>
<div class="tray"></div>
{chr(10).join(v.html)}
</div>
<div class="abs" style="width:1080px;height:178px;z-index:40;background:linear-gradient(180deg,#102A43 0%,#16334f 100%);box-shadow:0 6px 18px rgba(0,0,0,.25)"></div>
<div id="pill-me" class="pill">أ. هيثم الجهوري</div>
<div id="pill-se" class="pill"><span class="dot">م</span>ما وراء السبورة</div>
<div id="season">الموسم {ar(1)} · الحلقة {ar(2)} من {ar(8)}</div>
<svg id="clock" viewBox="0 0 88 88"><circle cx="44" cy="44" r="40" fill="#F8F5F0" stroke="#7A4E2A" stroke-width="5"/>{''.join(f'<line x1="44" y1="9" x2="44" y2="15" stroke="#102A43" stroke-width="3" transform="rotate({a} 44 44)"/>' for a in range(0,360,30))}<line id="hh" x1="44" y1="44" x2="44" y2="26" stroke="#102A43" stroke-width="4" stroke-linecap="round"/><line id="mh" x1="44" y1="44" x2="44" y2="16" stroke="#2CB1BC" stroke-width="3" stroke-linecap="round"/><circle cx="44" cy="44" r="3.5" fill="#102A43"/></svg>
'''
# move scene html inside #cam except subs/endcard (they were added later)
scene_html = [h for h in v.html if not h.startswith('<div id="subs"') and not h.startswith('<div id="endc"')]
rest = [h for h in v.html if h.startswith('<div id="subs"') or h.startswith('<div id="endc"')]
bg = bg.replace(chr(10).join(v.html), chr(10).join(scene_html))
v.html = rest
v.js.append(f'tl.fromTo("#mh",{{rotation:0,svgOrigin:"44 44"}},{{rotation:{DUR*12:.1f},svgOrigin:"44 44",duration:{DUR:.2f},ease:"none"}},0);tl.fromTo("#hh",{{rotation:300,svgOrigin:"44 44"}},{{rotation:{300+DUR:.1f},svgOrigin:"44 44",duration:{DUR:.2f},ease:"none"}},0);')
v.write(css, bg, VO)
print('ok', DUR)
