# Builder for Naser HyperFrames videos (single index.html, one GSAP timeline)
import json, os, shutil, subprocess, re, math, random

SCR = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(SCR, 'w/node_modules/@fontsource')
TPL = os.path.join(SCR, 'tpl')
AR = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')

def ar(n):
    return str(n).translate(AR)

class Video:
    def __init__(self, proj, series, dur, accent):
        self.proj = proj; self.series = series; self.dur = dur; self.accent = accent
        self.html = []; self.js = []; self.n = 0; self.audio = []
        os.makedirs(proj + '/assets/fonts', exist_ok=True)
        os.makedirs(proj + '/assets/media', exist_ok=True)
        os.makedirs(proj + '/assets/sfx', exist_ok=True)
        for fam, w in [('cairo', 800), ('cairo', 700), ('tajawal', 500), ('tajawal', 700)]:
            for sub in ['arabic', 'latin']:
                src = f'{FONTS}/{fam}/files/{fam}-{sub}-{w}-normal.woff2'
                shutil.copy(src, f'{proj}/assets/fonts/{fam}-{sub}-{w}.woff2')
        shutil.copy(f'{TPL}/assets/gsap.min.js', proj + '/assets/gsap.min.js')
        shutil.copy(f'{TPL}/assets/portrait.jpg', proj + '/assets/portrait.jpg')
        for f in ['hyperframes.json', 'meta.json', 'package.json']:
            shutil.copy(f'{TPL}/{f}', f'{proj}/{f}')

    def id(self, p='e'):
        self.n += 1; return f'{p}{self.n}'

    def add(self, h, j=''):
        self.html.append(h)
        if j: self.js.append(j)

    # ---------- media prep ----------
    def prep_video(self, src, name, w, h, dur, ss=0.0, hdr=False):
        out = f'{self.proj}/assets/media/{name}.mp4'
        if os.path.exists(out): return f'assets/media/{name}.mp4'
        tm = 'zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,' if hdr else ''
        vf = f'{tm}scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},fps=30,format=yuv420p'
        cmd = ['ffmpeg', '-nostdin', '-v', 'error', '-y', '-stream_loop', '-1', '-ss', str(ss), '-i', src, '-t', f'{dur:.2f}', '-an', '-vf', vf,
               '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-movflags', '+faststart', out]
        subprocess.run(cmd, check=True)
        return f'assets/media/{name}.mp4'

    def prep_img(self, src, name, w, h):
        from PIL import Image
        out = f'{self.proj}/assets/media/{name}.jpg'
        im = Image.open(src).convert('RGB')
        r = max(w * 1.15 / im.width, h * 1.15 / im.height)
        im = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
        im.save(out, quality=88)
        return f'assets/media/{name}.jpg'

    # ---------- show/hide helper ----------
    def window(self, eid, t0, t1, enter='fade', exit='fade', din=0.35, dout=0.25):
        j = [f'tl.set("#{eid}",{{opacity:0}},0);']
        if enter == 'fade':
            j.append(f'tl.fromTo("#{eid}",{{opacity:0}},{{opacity:1,duration:{din},ease:"power2.out"}},{t0:.3f});')
        elif enter == 'drop':
            j.append(f'tl.fromTo("#{eid}",{{opacity:0,y:-120,rotation:-4}},{{opacity:1,y:0,rotation:-1.5,duration:{din+0.25},ease:"expo.out"}},{t0:.3f});')
        elif enter == 'slide':
            j.append(f'tl.fromTo("#{eid}",{{opacity:1,x:1100}},{{x:0,duration:{din+0.2},ease:"power4.out"}},{t0:.3f});')
        elif enter == 'iris':
            j.append(f'tl.fromTo("#{eid}",{{opacity:1,clipPath:"circle(0% at 50% 45%)"}},{{clipPath:"circle(85% at 50% 45%)",duration:{din+0.2},ease:"power3.out"}},{t0:.3f});')
        elif enter == 'star':
            j.append(f'tl.fromTo("#{eid}",{{opacity:1,clipPath:star(0)}},{{clipPath:star(1500),duration:{din+0.35},ease:"power3.in"}},{t0:.3f});')
        elif enter == 'glow':
            j.append(f'tl.fromTo("#{eid}",{{opacity:0,scale:1.08,filter:"blur(14px) brightness(2)"}},{{opacity:1,scale:1,filter:"blur(0px) brightness(1)",duration:{din+0.2},ease:"power3.out"}},{t0:.3f});')
        elif enter == 'cut':
            j.append(f'tl.set("#{eid}",{{opacity:1}},{t0:.3f});')
        if t1 is not None:
            if exit == 'fade':
                j.append(f'tl.to("#{eid}",{{opacity:0,duration:{dout},ease:"power2.in"}},{t1-dout:.3f});')
            elif exit == 'up':
                j.append(f'tl.to("#{eid}",{{opacity:0,y:-80,filter:"blur(6px)",duration:{dout},ease:"power3.in"}},{t1-dout:.3f});')
            elif exit == 'wipe':
                j.append(f'tl.to("#{eid}",{{clipPath:"inset(0% 0% 0% 100%)",duration:{dout+0.15},ease:"power2.inOut"}},{t1-dout-0.15:.3f});')
            j.append(f'tl.set("#{eid}",{{opacity:0}},{t1:.3f});')
        return '\n'.join(j)

    def sfx(self, path, t, vol=0.1):
        name = os.path.basename(path)
        dst = f'{self.proj}/assets/sfx/{name}'
        if not os.path.exists(dst): shutil.copy(path, dst)
        d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path], capture_output=True, text=True).stdout)
        d = min(d, max(0.3, self.dur - t - 0.05))
        aid = self.id('sx')
        self._sxt = (getattr(self, '_sxt', 0) + 1) % 2
        self.audio.append(f'<audio id="{aid}" class="clip" src="assets/sfx/{name}" data-start="{t:.2f}" data-duration="{d:.2f}" data-track-index="{6 + self._sxt}" data-volume="{vol}"></audio>')

    def pills_from(self, t=2.0, ids=('#pill-me', '#pill-se', '#season')):
        # قرار هيثم 2026-12-12: أول ثانيتين للخطاف وحده؛ الكبسولتان (وسطر الموسم) تظهران من الثانية 2 بانزلاق 0.3 ث
        sel = '[' + ','.join(f'"{i}"' for i in ids) + ']'
        self.js.append(f'tl.set({sel},{{opacity:0}},0);tl.fromTo({sel},{{opacity:0,y:-24}},{{opacity:1,y:0,duration:0.3,ease:"power3.out"}},{t});')

    # ---------- subtitles ----------
    def subtitles(self, groups, t_end, bar='#102A43'):
        # groups: list of list of (text, start, end)
        hs = []; js = []
        for gi, g in enumerate(groups):
            gid = f'sub{gi}'
            spans = []
            for wi, (txt, s, e) in enumerate(g):
                spans.append(f'<span id="{gid}w{wi}" class="sw">{txt}</span>')
            gs = max(0.05, g[0][1] - 0.08)
            ge = g[-1][2] + 0.12
            if gi + 1 < len(groups): ge = min(ge, groups[gi + 1][0][1] - 0.08)
            ge = max(ge, gs + 0.3); ge = min(ge, t_end - 0.02)
            hs.append(f'<div id="{gid}" class="sub"><div class="subin">{" ".join(spans)}</div></div>')
            js.append(f'tl.set("#{gid}",{{opacity:0}},0);tl.set("#{gid}",{{opacity:1}},{gs:.3f});tl.set("#{gid}",{{opacity:0}},{ge:.3f});')
            for wi, (txt, s, e) in enumerate(g):
                nxt = g[wi + 1][1] if wi + 1 < len(g) else ge
                js.append(f'tl.set("#{gid}w{wi}",{{color:"{self.accent}"}},{s:.3f});tl.set("#{gid}w{wi}",{{color:"#F8F5F0"}},{max(e, nxt - 0.02):.3f});')
        self.add('<div id="subs" data-layout-allow-caption-zone>' + ''.join(hs) + '</div>', '\n'.join(js))

    # ---------- end card ----------
    def endcard(self, t0):
        self.add(f'''<div id="endc" data-layout-allow-overlap><svg style="position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:.06" viewBox="0 0 1080 1920"><defs><pattern id="p3" width="180" height="180" patternUnits="userSpaceOnUse"><g fill="none" stroke="#F8F5F0" stroke-width="3" transform="translate(90 90)"><rect x="-40" y="-40" width="80" height="80"/><rect x="-40" y="-40" width="80" height="80" transform="rotate(45)"/></g></pattern></defs><rect width="1080" height="1920" fill="url(#p3)"/></svg>
<img id="end-pic" src="assets/portrait.jpg" alt="أ. هيثم الجهوري"/><div id="end-name" class="et">أ. هيثم الجهوري</div><div id="end-h" class="et">@hai4am_jahwari</div></div>''',
                 f'''tl.set("#endc",{{clipPath:"circle(0% at 50% 38%)",opacity:1}},0);
tl.to("#endc",{{clipPath:"circle(120% at 50% 38%)",duration:.6,ease:"power3.out"}},{t0:.3f});
tl.fromTo("#end-pic",{{scale:.94,opacity:0}},{{scale:1,opacity:1,duration:.5,ease:"expo.out"}},{t0+.25:.3f});
tl.fromTo("#end-name",{{opacity:0,filter:"blur(8px)"}},{{opacity:1,filter:"blur(0px)",duration:.25,ease:"power4.out"}},{t0+.45:.3f});
tl.fromTo("#end-h",{{opacity:0,filter:"blur(8px)"}},{{opacity:1,filter:"blur(0px)",duration:.25,ease:"power4.out"}},{t0+.55:.3f});
tl.set(["#pill-me","#pill-se","#season","#clock"],{{opacity:0}},{t0+0.3:.3f});''')

    def write(self, css, bg_html, vo_dur):
        ff = ''
        for fam, w in [('Cairo', 800), ('Cairo', 700), ('Tajawal', 500), ('Tajawal', 700)]:
            lo = fam.lower()
            ff += f'@font-face{{font-family:"{fam}";font-weight:{w};src:url("assets/fonts/{lo}-arabic-{w}.woff2") format("woff2");unicode-range:U+0600-06FF,U+0660-0669,U+200C-200E,U+2010-2027,U+FB50-FDFF,U+FE70-FEFF;}}\n'
            ff += f'@font-face{{font-family:"{fam}";font-weight:{w};src:url("assets/fonts/{lo}-latin-{w}.woff2") format("woff2");unicode-range:U+0000-00FF,U+2000-200B,U+2030-206F;}}\n'
        base = f'''*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;background:#05090f}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden}}
.abs{{position:absolute;left:0;top:0}}
.pill{{position:absolute;top:64px;height:58px;display:flex;align-items:center;gap:12px;background:#102A43;border-radius:40px;padding:10px 28px;font-family:"Tajawal";font-weight:700;color:#F8F5F0;z-index:60;direction:rtl;white-space:nowrap}}
#pill-me{{left:48px;font-size:30px}}
#pill-se{{right:48px;font-size:28px;padding-right:10px}}
.dot{{width:40px;height:40px;border-radius:50%;background:{self.accent};color:#102A43;display:flex;align-items:center;justify-content:center;font-family:"Cairo";font-weight:800;font-size:28px;line-height:40px;overflow:visible;padding-bottom:4px}}
#subs{{position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:55;pointer-events:none}}
.sub{{position:absolute;left:140px;width:700px;top:1372px;display:flex;justify-content:center}}
.subin{{background:rgba(16,42,67,.8);border-radius:22px;padding:10px 26px 14px;font-family:"Tajawal";font-weight:700;font-size:46px;line-height:1.35;color:#F8F5F0;direction:rtl;text-align:center;max-width:700px}}
#endc{{position:absolute;left:0;top:0;width:1080px;height:1920px;background:#102A43;z-index:80}}
#end-pic{{position:absolute;left:330px;top:540px;width:420px;height:420px;border-radius:50%;object-fit:cover;border:14px solid {self.accent};background:#F8F5F0}}
.et{{position:absolute;left:250px;width:580px;text-align:center;direction:rtl;color:#F8F5F0;line-height:1.2}}
#end-name{{top:1030px;font-family:"Cairo";font-weight:800;font-size:70px;white-space:nowrap}}
#end-h{{top:1160px;font-family:"Tajawal";font-weight:500;font-size:56px;color:#B9C7D3;direction:ltr}}
'''
        audio = f'<audio id="vo" class="clip" src="assets/vo.mp3" data-start="0" data-duration="{vo_dur:.3f}" data-track-index="5" data-volume="1"></audio>\n' + '\n'.join(self.audio)
        page = f'''<!doctype html><html lang="ar"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="assets/gsap.min.js"></script><style>{ff}{base}{css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{self.dur:.3f}" data-width="1080" data-height="1920">
{bg_html}
{chr(10).join(self.html)}
{audio}
</div>
<script>
const star=(r,cx=540,cy=860)=>{{const p=[];for(let k=0;k<16;k++){{const a=k*Math.PI/8-Math.PI/2,rr=k%2===0?r:r*0.62;p.push(`${{(cx+rr*Math.cos(a)).toFixed(1)}}px ${{(cy+rr*Math.sin(a)).toFixed(1)}}px`)}}return `polygon(${{p.join(",")}})`}};
const tl=gsap.timeline({{paused:true}});
{chr(10).join(self.js)}
tl.set({{}},{{}},{self.dur:.3f});
window.__timelines["main"]=tl;
</script></body></html>'''
        open(self.proj + '/index.html', 'w').write(page)

# ---------- word timing helpers ----------
def clean_words(words):
    out = []
    for w in words:
        t = w['text']
        if t.startswith('[') or t.endswith(']') or t in ('natural', 'Omani'): continue
        if t.startswith('/') or t.endswith('/') or t.endswith('/،'):
            if out: out[-1] = (out[-1][0], out[-1][1], w['end'])
            continue
        out.append((t, w['start'], w['end']))
    return out

def apply_subs(words, reps):
    # reps: list of (list_of_texts_seq_without_punct, display)
    strip = lambda s: re.sub(r'[«»…،.؟?:!]', '', s)
    res = []; i = 0
    while i < len(words):
        done = False
        for seq, disp in reps:
            n = len(seq)
            if [strip(w[0]) for w in words[i:i + n]] == seq:
                last = words[i + n - 1][0]
                tail = re.sub(r'^[^«»…،.؟?:!]*', '', last)
                res.append((disp + tail, words[i][1], words[i + n - 1][2])); i += n; done = True; break
        if not done:
            res.append(words[i]); i += 1
    return res

def group(words, maxw=4):
    groups = []; cur = []
    for k, w in enumerate(words):
        cur.append(w)
        brk = bool(re.search(r'[…،.؟?:!»]$', w[0])) or len(cur) >= maxw
        if k + 1 < len(words) and words[k + 1][1] - w[2] > 0.18: brk = True
        if brk:
            groups.append(cur); cur = []
    if cur: groups.append(cur)
    # merge single-word groups into previous when short pause
    merged = []
    for g in groups:
        if merged and len(g) == 1 and len(merged[-1]) < 4 and g[0][1] - merged[-1][-1][2] < 0.15 and not re.search(r'[.؟?]$', merged[-1][-1][0]):
            merged[-1] = merged[-1] + g
        else:
            merged.append(g)
    return merged

def group2(words, maxw=5, maxc=30):
    """تقسيم الترجمة على الجمل لا على العدد: لا تُقطع العبارة ولا تبقى كلمة وحيدة (إصلاح 2026-12-15)."""
    segs=[]; cur=[]
    for k,w in enumerate(words):
        cur.append(w)
        if re.search(r'[…،.؟?:!]»?$|»[….]?$', w[0]): segs.append(cur); cur=[]
    if cur: segs.append(cur)
    out=[]
    for s in segs:
        n=len(s); c=len(' '.join(x[0] for x in s))
        parts=max(1, -(-n//maxw), -(-c//maxc))
        i=0
        for q in range(parts):
            j=round((q+1)*n/parts); out.append(s[i:j]); i=j
    m=[]
    for g in out:  # ضم المقطع القصير جدًا إلى ما قبله إن اتسع
        if m and len(g)==1 and len(m[-1])<=3 and not re.search(r'[.؟?:!]»?$',m[-1][-1][0]) and g[0][1]-m[-1][-1][2]<0.45 and len(' '.join(x[0] for x in m[-1]+g))<=maxc: m[-1]=m[-1]+g
        else: m.append(g)
    return m
