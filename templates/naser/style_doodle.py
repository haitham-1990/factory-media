# style_doodle.py — أسلوب «رسم بالقلم فوق لقطات حقيقية» (الدليل 36) كفيديو كامل فوق hfb.Video
# لقطة تملأ الإطار + تدرّج داكن + خطوط تُرسم مع الكلمة + عنوان كبير. النص داخل x 140–840 وy 230–1300.
import subprocess, re, os
from PIL import ImageFont
_F=os.environ.get('CAIRO_TTF','Cairo.ttf')
def fit(html,size,w):
    # يصغّر الخط حتى يدخل السطر الواحد في العرض
    t=re.sub(r'<.*?>','',html); f=ImageFont.truetype(_F,200); f.set_variation_by_axes([800,0])
    L=f.getlength(t,direction='rtl',language='ar')*size/200
    return size if L<=w else int(size*w/L)
from hfb import ar
CREAM='#FFE7A3'; CORAL='#E76F51'; WHITE='#FFFFFF'
class Doodle:
    def __init__(s, v, acc):
        s.v=v; s.acc=acc
    def clip(s, eid, src, t0, t1, ss=0, z=(1.0,1.08), enter='cut', pos='50% 50%', still=False, hdr=False, dim=0):
        v=s.v; d=t1-t0
        if still:
            m=v.prep_img(src, eid, 1080, 1920)
            inner=f'<img src="{m}" style="width:1080px;height:1920px;object-fit:cover;object-position:{pos}"/>'
        else:
            m=v.prep_video(src, eid, 1080, 1920, d+0.4, ss=ss, hdr=hdr)
            p=f'{v.proj}/assets/media/{eid}0.jpg'
            subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',f'{v.proj}/{m}','-frames:v','1','-q:v','3',p],check=True)
            inner=f'<img src="assets/media/{eid}0.jpg" style="position:absolute;left:0;top:0;width:1080px;height:1920px"/><video id="{eid}v" class="clip" src="{m}" muted playsinline data-start="{t0:.2f}" data-duration="{d:.2f}" data-track-index="2" style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover"></video>'
        dm=f'<div class="dim" style="opacity:{dim}"></div>' if dim else ''
        v.add(f'<div id="{eid}" class="shot" data-layout-ignore><div id="{eid}z" class="zoom">{inner}</div>{dm}<div class="shade"></div></div>',
              v.window(eid, t0, None, enter=enter, din=0.25)+f'tl.fromTo("#{eid}z",{{scale:{z[0]}}},{{scale:{z[1]},duration:{d:.2f},ease:"none"}},{t0:.3f});tl.set("#{eid}",{{opacity:0}},{t1+0.45:.3f});')
    def ink(s, eid, paths, t0, t1, color=CREAM, w=11, stag=0.18, d=0.45):
        # paths: قائمة (مسار SVG, لون اختياري)
        h=''; j=f'tl.set("#{eid}",{{opacity:0}},0);tl.set("#{eid}",{{opacity:1}},{t0:.3f});tl.set("#{eid}",{{opacity:0}},{t1:.3f});'
        for k,p in enumerate(paths):
            c=color
            if isinstance(p,tuple): p,c=p
            h+=f'<path id="{eid}p{k}" d="{p}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round" pathLength="100" stroke-dasharray="101" stroke-dashoffset="101"/>'
            j+=f'tl.fromTo("#{eid}p{k}",{{strokeDashoffset:101}},{{strokeDashoffset:0,duration:{d},ease:"power2.inOut"}},{t0+k*stag:.3f});'
        s.v.add(f'<svg id="{eid}" class="ink" viewBox="0 0 1080 1920" width="1080" height="1920" data-layout-ignore>{h}</svg>', j)
    def txt(s, eid, html, t0, t1, y, size=110, color=WHITE, x=140, w=700, font='Cairo', rot=0, mode='blur', align='center'):
        if font=='Cairo': size=fit(html,size,w-10)
        j=f'tl.set("#{eid}",{{opacity:0}},0);'
        if mode=='now': j=f'tl.set("#{eid}",{{opacity:1}},0);'
        elif mode=='blur': j+=f'tl.fromTo("#{eid}",{{opacity:0,filter:"blur(10px)"}},{{opacity:1,filter:"blur(0px)",duration:0.22,ease:"power4.out"}},{t0:.3f});'
        elif mode=='pop': j+=f'tl.fromTo("#{eid}",{{opacity:0,scale:1.5}},{{opacity:1,scale:1,duration:0.32,ease:"back.out(1.5)"}},{t0:.3f});'
        elif mode=='write': j+=f'tl.set("#{eid}",{{opacity:1}},{t0:.3f});tl.fromTo("#{eid}",{{clipPath:"inset(-30% 0% -30% 100%)"}},{{clipPath:"inset(-30% 0% -30% 0%)",duration:0.45,ease:"none"}},{t0:.3f});'
        j+=f'tl.set("#{eid}",{{opacity:0}},{t1:.3f});'
        st=f'left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;color:{color};font-family:{font};text-align:{align};'
        s.v.add(f'<div class="tx" style="{st}transform:rotate({rot}deg)"><div id="{eid}">{html}</div></div>', j)
    CSS='''
.shot{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;z-index:1}
.zoom{position:absolute;left:0;top:0;width:1080px;height:1920px}
.dim{position:absolute;inset:0;background:#081422}
.shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,20,34,.62),rgba(8,20,34,.12) 16%,rgba(8,20,34,.08) 34%,rgba(8,20,34,.66) 54%,rgba(8,20,34,.7) 72%,rgba(8,20,34,.5))}
.ink{position:absolute;left:0;top:0;z-index:12;filter:drop-shadow(0 4px 8px rgba(0,0,0,.45))}
.tx{position:absolute;direction:rtl;font-weight:800;line-height:1.22;white-space:nowrap;z-index:20;text-shadow:0 6px 24px rgba(0,0,0,.65)}
#season{position:absolute;right:52px;top:128px;font-family:Tajawal;font-weight:700;font-size:24px;color:rgba(255,255,255,.85);direction:rtl;z-index:60}
'''
