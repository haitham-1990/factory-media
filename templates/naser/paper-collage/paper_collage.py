# أسلوب «الكولاج الورقي» لناصر (اعتمده هيثم 2026-12-23، الدليل 45-خ)
# مساعدات: حواف ورق ممزق، الكبسولتان بنسخة الكولاج، بطاقة النهاية بنسخة الكولاج.
# الاستخدام داخل build.py: from paper_collage import *  ثم أضف PC_CSS إلى <style> وانسخ assets/pc_*.jpg إلى assets المشروع.
import random, math

def torn_poly(seed, n=12, amp=7):
    r = random.Random(seed); pts = []
    for i in range(n + 1): pts.append(f'{i * 100 / n:.1f}% {r.uniform(0, amp):.1f}%')
    pts.append(f'{100 - r.uniform(0, 1.5):.1f}% 50%')
    for i in range(n, -1, -1): pts.append(f'{i * 100 / n:.1f}% {100 - r.uniform(0, amp):.1f}%')
    pts.append(f'{r.uniform(0, 1.5):.1f}% 50%')
    return 'polygon(' + ','.join(pts) + ')'

def circ_poly(seed, n=40, amp=2.5):
    r = random.Random(seed); pts = []
    for i in range(n):
        a = 2 * math.pi * i / n; rr = 50 - r.uniform(0, amp)
        pts.append(f'{50 + rr * math.cos(a):.1f}% {50 + rr * math.sin(a):.1f}%')
    return 'polygon(' + ','.join(pts) + ')'

PC_CSS = '''
.pcpill{position:absolute;top:64px;filter:drop-shadow(0 6px 7px rgba(0,0,0,.35));z-index:25}
.pcpill span{display:inline-block;white-space:nowrap;direction:rtl;font-family:'Tajawal';font-weight:700}
.pcL{left:48px}.pcL span{font-size:30px;color:#17302E;background:#EFE5D0;padding:8px 26px 12px;transform:rotate(-1.5deg)}
.pcR{right:48px}.pcR span{font-size:26px;color:#F6EFE2;background:#1E6A65;padding:8px 22px 11px 18px;transform:rotate(1.2deg);display:inline-flex;align-items:center;gap:10px}
.pcR .pdot{width:20px;height:20px;border-radius:50%;display:inline-block;box-shadow:0 0 0 3px rgba(239,229,208,.9)}
.pcend{position:absolute;inset:0;overflow:hidden;z-index:30}
.pcend .bg{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover}
.pcend .gr{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;opacity:.16;mix-blend-mode:overlay}
.pcend .vg{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,transparent 50%,rgba(0,0,0,.5) 100%)}
.pcend .col{position:absolute;left:0;right:0;top:560px;display:flex;flex-direction:column;align-items:center;gap:34px}
.pcend .ph{width:420px;height:420px;border-radius:50%;background:#FBF7EE;padding:14px;filter:drop-shadow(0 18px 20px rgba(0,0,0,.45));transform:rotate(-3deg)}
.pcend .ph img{width:100%;height:100%;border-radius:50%;object-fit:cover;display:block}
.pcend .tape{position:absolute;width:150px;height:46px;background:rgba(232,183,74,.85)}
.pcend .nmw,.pcend .hdw{filter:drop-shadow(0 8px 9px rgba(0,0,0,.4))}
.pcend .nm{display:inline-block;font-family:'Cairo';font-weight:800;font-size:70px;color:#1A1A1A;background:#E8B74A;padding:4px 44px 16px;direction:rtl;white-space:nowrap;transform:rotate(-1.5deg)}
.pcend .hd{display:inline-block;font-family:'Tajawal';font-weight:700;font-size:40px;color:#17302E;background:#EFE5D0;padding:6px 30px 10px;white-space:nowrap;transform:rotate(1.2deg)}
'''

def pills_collage(series, color='#C9805F', dur='{DUR}'):
    """الكبسولتان: «أ. هيثم الجهوري» على ورقة كريمية ممزقة أعلى اليسار، واسم السلسلة على شريط تيل أعلى اليمين.
    المعرّفات pl وpr كما في القالب القديم، فتعمل معها حركة الظهور من الثانية 2."""
    return (f'<div class="clip" id="pills" data-start="0" data-duration="{dur}" data-track-index="8" style="position:absolute;inset:0;z-index:25">'
            f'<div class="pcpill pcL" id="pl"><span style="clip-path:{torn_poly(901, 8, 10)}">أ. هيثم الجهوري</span></div>'
            f'<div class="pcpill pcR" id="pr"><span style="clip-path:{torn_poly(902, 8, 10)}"><i class="pdot" style="background:{color}"></i>{series}</span></div></div>')

def endcard_collage(start, dur, photo='assets/endcard-portrait.jpg', bg='assets/pc_bg_teal.jpg', grain='assets/pc_grain.jpg'):
    """بطاقة النهاية بنسخة الكولاج: ورق تيل بحبيبات، صورة هيثم قصاصة دائرية بحافة ورقية وشريط لاصق،
    الاسم على ورقة ذهبية ممزقة، والمعرّف على ورقة كريمية. المعرّفات endph وendnm وendhd كما في القالب القديم."""
    return f'''<div class="scene clip pcend" id="end" data-start="{start:.3f}" data-duration="{dur:.3f}" data-track-index="1">
<img class="bg" src="{bg}"><img class="gr" src="{grain}"><div class="vg"></div>
<div class="col"><div style="position:relative"><div class="ph" id="endph" style="clip-path:{circ_poly(903)}"><img src="{photo}"></div>
<i class="tape" style="left:-30px;top:40px;transform:rotate(-38deg);clip-path:{torn_poly(904, 6, 12)}"></i><i class="tape" style="right:-36px;top:330px;transform:rotate(-34deg);clip-path:{torn_poly(905, 6, 12)}"></i></div>
<div class="nmw" id="endnm"><span class="nm" style="clip-path:{torn_poly(906, 10, 7)}">أ. هيثم الجهوري</span></div>
<div class="hdw" id="endhd"><span class="hd" style="clip-path:{torn_poly(907, 8, 10)}">@hai4am_jahwari</span></div></div></div>'''
