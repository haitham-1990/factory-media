# style_notes.py — أسلوب «صفحة ملاحظات مرسومة» (الدليل 27-ج-3) لفيديوهات ناصر.
# صفحة منقّطة، قلم أسود رفيع وماركر رمادي وماركر أصفر، الخط اليدوي (Aref Ruqaa) هو الطباعة.
# الصفحة طويلة وتنقسم مناطق (region) كل 1700 بكسل؛ الكاميرا تنزل من منطقة لأخرى.
import os, shutil
from hfb import Video, ar

GAP = 1700
INK = '#1d1d1f'; GREY = '#8a8f98'; YEL = '#F7DC5C'

class Notes:
    def __init__(self, v: Video, accent):
        self.v = v; self.acc = accent; self.items = []; self.cams = []
        fs = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'w/node_modules/@fontsource/aref-ruqaa/files')
        for w in (400, 700):
            shutil.copy(f'{fs}/aref-ruqaa-arabic-{w}-normal.woff2', f'{v.proj}/assets/fonts/ruqaa-{w}.woff2')

    def put(self, html, js=''):
        self.items.append(html)
        if js: self.v.js.append(js)

    def reveal(self, eid, t0, wd):
        # كتابة من اليمين إلى اليسار
        return (f'tl.set("#{eid}",{{opacity:0}},0);tl.set("#{eid}",{{opacity:1}},{t0:.3f});'
                f'tl.fromTo("#{eid}",{{clipPath:"inset(-30% 0% -30% 100%)"}},{{clipPath:"inset(-30% 0% -30% 0%)",duration:{wd:.2f},ease:"none"}},{t0:.3f});')

    def write(self, eid, text, t0, r, y, size=64, color=INK, x=140, w=700, font='ruqaa', weight=700, wd=None, align='center', instant=False, extra=''):
        fam = "'Aref Ruqaa'" if font == 'ruqaa' else "'Cairo'"
        wd = wd or min(1.0, 0.15 + 0.04 * len(text))
        top = r * GAP + y
        html = f'<div id="{eid}" class="nw" style="left:{x}px;top:{top}px;width:{w}px;font-size:{size}px;color:{color};font-family:{fam};font-weight:{weight};text-align:{align};{extra}">{text}</div>'
        js = f'tl.set("#{eid}",{{opacity:1}},0);' if instant else self.reveal(eid, t0, wd)
        self.put(html, js)

    def hl(self, eid, t0, r, x, y, w, h=34, color=YEL, wd=0.35):
        top = r * GAP + y
        self.put(f'<div id="{eid}" class="hl" style="left:{x}px;top:{top}px;width:{w}px;height:{h}px;background:{color}"></div>',
                 f'tl.fromTo("#{eid}",{{scaleX:0}},{{scaleX:1,duration:{wd},ease:"power2.out"}},{t0:.3f});')

    def strike(self, eid, t0, r, x, y, w, color='#E76F51'):
        top = r * GAP + y
        self.put(f'<svg id="{eid}" class="abs" style="left:{x}px;top:{top}px;z-index:9" width="{w}" height="40" viewBox="0 0 {w} 40"><path d="M{w-6} 26 Q{w/2} 8 6 22" fill="none" stroke="{color}" stroke-width="9" stroke-linecap="round" stroke-dasharray="{w*1.2:.0f}" stroke-dashoffset="{w*1.2:.0f}"/></svg>',
                 f'tl.to("#{eid} path",{{strokeDashoffset:0,duration:0.35,ease:"power1.in"}},{t0:.3f});')

    def photo(self, eid, src, t0, r, x, y, w, h, rot=-2, kind='img', t_media=None, dur=None, instant=False):
        top = r * GAP + y
        if kind == 'video':
            m = self.v.prep_video(src, eid, w, h, (dur or 8) + 0.5)
            inner = f'<video id="{eid}v" class="clip" src="{m}" muted playsinline data-start="{t0:.2f}" data-duration="{dur:.2f}" data-track-index="2" style="width:{w}px;height:{h}px;object-fit:cover;display:block"></video>'
        else:
            m = self.v.prep_img(src, eid, w, h)
            inner = f'<div style="width:{w}px;height:{h}px;overflow:hidden"><img id="{eid}i" src="{m}" style="width:100%;height:100%;object-fit:cover;display:block"/></div>'
        html = (f'<div id="{eid}" class="ph" style="left:{x}px;top:{top}px;width:{w+28}px;height:{h+28}px">{inner}'
                f'<i class="tp" style="left:{(w+28)/2-60:.0f}px;top:-16px"></i></div>')
        if instant:
            js = f'tl.set("#{eid}",{{opacity:1,rotation:{rot}}},0);'
        else:
            js = (f'tl.set("#{eid}",{{opacity:0}},0);'
                  f'tl.fromTo("#{eid}",{{opacity:1,y:-60,scale:1.06,rotation:{rot}}},{{y:0,scale:1,rotation:{rot},duration:0.45,ease:"back.out(1.6)"}},{t0:.3f});')
        if kind == 'img':
            js += f'tl.fromTo("#{eid}i",{{scale:1.10}},{{scale:1.0,duration:6,ease:"none"}},{t0:.3f});'
        self.put(html, js)

    def counter(self, eid, a, b, t0, dur, r, y, size=200, suffix='٪', color=None, x=140, w=700):
        color = color or self.acc; top = r * GAP + y
        self.put(f'<div id="{eid}" class="nw" style="left:{x}px;top:{top}px;width:{w}px;font-size:{size}px;color:{color};font-family:Cairo;font-weight:800;text-align:center;line-height:1.1"><span id="{eid}n">{ar(a)}</span>{suffix}</div>',
                 f'''tl.set("#{eid}",{{opacity:0}},0);tl.set("#{eid}",{{opacity:1}},{t0:.3f});
(function(){{const o={{v:{a}}};tl.to(o,{{v:{b},duration:{dur},ease:"power3.out",onUpdate:()=>{{document.getElementById("{eid}n").textContent=String(Math.round(o.v)).replace(/\\d/g,d=>"٠١٢٣٤٥٦٧٨٩"[d])}}}},{t0:.3f});}})();''')

    def raw(self, html, js=''):
        self.put(html, js)

    def cam(self, t, r, dur=0.6, scale=1.0, y_extra=0):
        self.v.js.append(f'tl.to("#page",{{y:{-(r*GAP)+y_extra},scale:{scale},duration:{dur},ease:"power2.inOut"}},{t:.3f});')

    def css(self):
        return f'''
@font-face{{font-family:"Aref Ruqaa";font-weight:400;src:url("assets/fonts/ruqaa-400.woff2") format("woff2");}}
@font-face{{font-family:"Aref Ruqaa";font-weight:700;src:url("assets/fonts/ruqaa-700.woff2") format("woff2");}}
#page{{position:absolute;left:0;top:0;width:1080px;height:{GAP*10}px;transform-origin:540px 0px;
 background-color:#FBF8F1;background-image:radial-gradient(circle,#c9c3b6 2.2px,transparent 2.6px);background-size:44px 44px;background-position:22px 22px}}
.abs{{position:absolute;left:0;top:0}}
.nw{{position:absolute;direction:rtl;line-height:1.25;white-space:normal;z-index:5}}
.hl{{position:absolute;z-index:4;opacity:.75;transform-origin:100% 50%;border-radius:6px}}
.ph{{position:absolute;background:#fff;padding:14px;box-shadow:0 10px 22px rgba(0,0,0,.22);z-index:3}}
.tp{{position:absolute;width:120px;height:34px;background:rgba(236,224,190,.85);transform:rotate(-3deg);box-shadow:0 1px 2px rgba(0,0,0,.15)}}
.box{{position:absolute;border:5px solid {INK};border-radius:14px;z-index:4}}
'''

    def page_html(self):
        return '<div id="page">' + '\n'.join(self.items) + '</div>'
