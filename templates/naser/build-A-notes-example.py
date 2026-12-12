import sys, json, os, shutil
W = '/home/claude/work'
sys.path.insert(0, W)
from hfb import *
from style_notes import Notes, GAP, INK, GREY, YEL
S = W + '/sun'; R = S + '/raw'; SFX = W + '/sfx'; P = S + '/proj'
VO = 42.88; END = 43.2; DUR = END + 3.0
TQ = '#2CB1BC'; TQD = '#1B8791'
v = Video(P, 'A', DUR, TQ)
shutil.copy(S + '/vo.mp3', P + '/assets/vo.mp3')
n = Notes(v, TQD)

# R0 hook (ظاهر من أول إطار)
n.photo('p0', R + '/night.jpg', 0, 0, 200, 270, 640, 560, rot=-2, instant=True)
n.write('h0', f'{ar(90)}٪ تعلّموا أكثر', 0, 0, 885, size=92, color=TQD, font='cairo', weight=800, instant=True, extra='white-space:nowrap;')
n.write('h1', 'بطريقة ظنّها أغلبهم الأضعف', 0, 0, 1040, size=92, instant=True)
v.js.append('tl.fromTo("#h0",{scale:1},{scale:1.07,duration:0.2,yoyo:true,repeat:1},2.84);')
n.hl('h1h', 2.9, 0, 200, 1250, 680, h=30)
# R1 the experiment
n.cam(4.95, 1)
n.photo('p1', R + '/v6209576.mp4', 5.1, 1, 230, 250, 600, 420, rot=1.5, kind='video', dur=7.5)
n.write('t1', 'البطاقات نفسها… والوقت نفسه', 6.8, 1, 720, size=76)
n.raw(f'''<svg id="stk" class="abs" style="left:560px;top:{GAP+860}px;z-index:5" width="280" height="220" viewBox="0 0 280 220">{''.join(f'<rect x="{60+k*10}" y="{40+k*12}" width="150" height="100" rx="10" fill="#fff" stroke="{INK}" stroke-width="5"/>' for k in range(4))}</svg>''',
      f'tl.set("#stk",{{opacity:0}},0);tl.fromTo("#stk rect",{{opacity:0,y:-30}},{{opacity:1,y:0,duration:0.25,stagger:0.08,ease:"power2.out"}},9.2);tl.set("#stk",{{opacity:1}},9.2);')
n.write('t1a', 'مكدّسة', 9.28, 1, 1110, size=80, x=560, w=280)
n.raw(f'''<svg id="spc" class="abs" style="left:140px;top:{GAP+860}px;z-index:5" width="360" height="220" viewBox="0 0 360 220">{''.join(f'<rect x="{10+k*120}" y="70" width="100" height="70" rx="8" fill="#fff" stroke="{TQ}" stroke-width="5"/>' for k in range(3))}</svg>''',
      f'tl.set("#spc",{{opacity:0}},0);tl.set("#spc",{{opacity:1}},10.56);tl.fromTo("#spc rect",{{opacity:0,scale:0.6,transformOrigin:"50% 50%"}},{{opacity:1,scale:1,duration:0.25,stagger:0.15,ease:"back.out(2)"}},10.56);')
n.write('t1b', 'متباعدة', 10.96, 1, 1110, size=80, x=140, w=360, color=TQD)
# R2 result
n.cam(11.75, 2)
n.write('t2', 'النتيجة', 11.84, 2, 250, size=60, color=GREY)
n.write('t2a', 'تعلّموا أكثر بالتباعد', 12.8, 2, 360, size=96)
n.counter('c2', 0, 90, 14.0, 0.9, 2, 560, size=240)
n.hl('c2h', 14.7, 2, 300, 800, 480, h=40)
n.photo('p2', R + '/cards.jpg', 13.4, 2, 360, 900, 380, 250, rot=3)
# R3 72%
n.cam(15.45, 3)
n.counter('c3', 0, 72, 15.68, 0.8, 3, 280, size=200, color=GREY)
n.write('t3', 'قالوا: المكدّس أنفع!', 16.88, 3, 540, size=100, color=GREY)
n.strike('k3', 18.15, 3, 180, 610, 720)
n.write('t3b', 'ظنٌّ لا دليل', 18.3, 3, 760, size=80, color='#E76F51')
# R4 why
n.cam(18.85, 4)
n.write('t4', 'لماذا؟', 18.9, 4, 230, size=110, color=TQD)
n.photo('p4', R + '/v8939662.mp4', 19.6, 4, 240, 400, 600, 400, rot=-1.5, kind='video', dur=5.0)
n.write('t4a', 'إحساس بالحفظ…', 20.69, 4, 850, size=100)
n.write('t4b', 'يتبخّر سريعًا', 22.96, 4, 990, size=88, color=GREY)
# R5 2022 review
n.cam(23.95, 5)
n.photo('p5', R + '/v6344224.mp4', 24.1, 5, 240, 250, 600, 400, rot=1.5, kind='video', dur=6.4)
n.write('t5', 'مراجعة علمية', 24.14, 5, 700, size=90)
n.write('t5y', ar(2022), 25.12, 5, 810, size=120, color=TQD, font='cairo', weight=800)
n.write('t5a', '✓ التباعد من أقوى الطرق', 27.04, 5, 980, size=80)
n.hl('t5h', 28.4, 5, 200, 1080, 680, h=30)
# R6 schedule
n.cam(29.7, 6)
n.photo('p6', R + '/calendar.jpg', 29.8, 6, 330, 240, 420, 460, rot=-2)
n.write('t6', 'جرّب هذا الجدول:', 30.4, 6, 740, size=90)
n.raw(f'''<svg id="tl6" class="abs" style="left:140px;top:{6*GAP+900}px;z-index:5" width="700" height="80" viewBox="0 0 700 80"><path d="M680 40 L20 40" stroke="{INK}" stroke-width="6" stroke-linecap="round" fill="none" stroke-dasharray="680" stroke-dashoffset="680"/>{''.join(f'<circle id="d6{k}" cx="{x}" cy="40" r="22" fill="{TQ}" stroke="{INK}" stroke-width="5"/>' for k, x in enumerate((620, 350, 80)))}</svg>''',
      'tl.to("#tl6 path",{strokeDashoffset:0,duration:2.0,ease:"none"},31.3);' + ''.join(f'tl.fromTo("#d6{k}",{{scale:0,transformOrigin:"50% 50%"}},{{scale:1,duration:0.3,ease:"back.out(2.5)"}},{t});' for k, t in enumerate((31.44, 32.32, 33.28))))
n.write('t6a', 'اليوم', 31.44, 6, 985, size=64, x=640, w=200)
n.write('t6b', 'بعد يومين', 32.32, 6, 985, size=64, x=360, w=280)
n.write('t6c', 'بعد أسبوع', 33.28, 6, 985, size=64, x=120, w=240)
n.write('t6n', 'مثال للتوزيع', 33.8, 6, 1110, size=48, color=GREY)
# R7 question
n.cam(34.3, 7)
n.write('t7', 'وأنت؟', 34.31, 7, 240, size=130, color=TQD)
n.raw(f'<div id="b7a" class="box" style="left:500px;top:{7*GAP+440}px;width:340px;height:170px"></div><div id="b7b" class="box" style="left:140px;top:{7*GAP+440}px;width:340px;height:170px;border-color:{TQ}"></div>',
      'tl.set(["#b7a","#b7b"],{opacity:0},0);tl.fromTo("#b7a",{opacity:0,scale:0.8},{opacity:1,scale:1,duration:0.3,ease:"back.out(2)"},35.0);tl.fromTo("#b7b",{opacity:0,scale:0.8},{opacity:1,scale:1,duration:0.3,ease:"back.out(2)"},36.3);')
n.write('t7a', 'ليلة الاختبار', 35.04, 7, 485, size=60, x=500, w=340, font='cairo', weight=800)
n.write('t7b', 'التباعد', 36.32, 7, 480, size=72, x=140, w=340, color=TQD)
n.write('t7c', 'اكتبوا لنا في التعليقات', 37.64, 7, 700, size=96)
n.hl('t7h', 38.0, 7, 180, 830, 720, h=30)
# R8 next episode
n.cam(38.5, 8)
n.photo('p8', R + '/desk.jpg', 38.56, 8, 180, 250, 700, 400, rot=2)
n.write('t8', 'تابعوا «ما وراء السبورة»', 38.56, 8, 720, size=70)
n.write('t8a', 'الحلقة القادمة:', 40.24, 8, 830, size=70, color=GREY)
n.write('t8b', 'الجوال على الطاولة', 41.36, 8, 930, size=100, color=TQD)
n.hl('t8h', 42.2, 8, 200, 1050, 680, h=34)

# subtitles
words = clean_words(json.load(open(S + '/words.json'))['words'])
reps = [(['تسعين', 'بالمية'], f'{ar(90)}٪'), (['اثنين', 'وسبعين', 'بالمية'], f'{ar(72)}٪'), (['ألفين', 'واثنين', 'وعشرين'], ar(2022))]
words = apply_subs(words, reps)
v.subtitles(group(words, 4), END)
v.endcard(END)
for f, t, vol in [('1490', 4.9, 0.07), ('scr1', 6.8, 0.09), ('2358', 9.2, 0.08), ('3005', 14.0, 0.09), ('ml1', 18.1, 0.08), ('1104', 23.9, 0.08),
                  ('ml1', 31.3, 0.07), ('2358', 35.0, 0.07), ('scr2', 37.6, 0.08), ('1530', 38.5, 0.08), ('871', END, 0.08)]:
    v.sfx(f'{SFX}/{f}.mp3', t, vol)

css = n.css() + '''
#season{position:absolute;right:52px;top:128px;font-family:"Tajawal";font-weight:700;font-size:24px;color:rgba(255,255,255,.85);direction:rtl;z-index:60}
'''
bg = n.page_html() + f'''
<div id="band" class="abs" style="width:1080px;height:178px;z-index:40;background:#102A43"></div>
<div id="pill-me" class="pill">أ. هيثم الجهوري</div>
<div id="pill-se" class="pill"><span class="dot">م</span>ما وراء السبورة</div>
<div id="season" data-layout-ignore>الموسم {ar(1)} · الحلقة {ar(4)} من {ar(8)}</div>'''
v.js.append('tl.set(["#pill-me","#pill-se","#season"],{opacity:0},0);tl.fromTo(["#pill-me","#pill-se","#season"],{opacity:0,y:-24},{opacity:1,y:0,duration:0.3,ease:"power3.out"},2.0);'
            'tl.set("#band",{opacity:0},0);tl.to("#band",{opacity:1,duration:0.3},2.0);')
v.write(css, bg, VO)
print('ok', DUR)
