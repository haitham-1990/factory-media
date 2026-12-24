"""ملصقات النص والأرقام والكبسولتان وبطاقة النهاية، صورًا شفافة في project/cut.
from cards import make;  make(project, {'a1': ('s', 'سطر تمهيد', 56), 'a2': ('t', 'كلمة المفتاح', 150)}, series='عُمان القادمة', dot='#C9805F')
الأنواع: s ورقة كريمية (تمهيد)، t تيل (اسم أو مكان)، g ذهبي (الكلمة المفتاح أو الرقم)، r أحمر (موعد)، k داكن صغير (وسم أو مصدر).
الأرقام هندية وداخل <b> لتُكتب بخط Cairo، مثل: 'أكثر من <b>٣٧٠</b> مشروعًا'. كل النص بالفصحى السليمة."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..'))
from paper_collage import torn_poly, pills_collage, endcard_collage, PC_CSS
from playwright.sync_api import sync_playwright
F = 'file://' + HERE + '/fonts'; A = 'file://' + os.path.abspath(os.path.join(HERE, '..', 'assets'))
CSS = f'''@font-face{{font-family:R;src:url({F}/aref-700.woff2)}}@font-face{{font-family:C;src:url({F}/cairo-900.woff2)}}@font-face{{font-family:T;src:url({F}/tajawal-700.woff2)}}
body{{margin:0;background:transparent}}span,b{{display:inline-block;white-space:nowrap;direction:rtl}}.w{{display:inline-block;padding:16px}}
.s{{font-family:T;background:#EFE5D0;color:#17302E;padding:.56em 32px .26em;line-height:1.3}}.k{{font-family:T;background:#17302E;color:#EFE5D0;padding:.5em 24px .24em;line-height:1.3}}
.g,.t,.r{{font-family:R;padding:.36em 44px .34em;line-height:1.5;word-spacing:.16em}}.g{{background:#E8B74A;color:#1a1a1a}}.t{{background:#1E6A65;color:#F6EFE2}}.r{{background:#A63C2F;color:#fff}}
.d{{font-family:C;font-size:84px;color:#17302E;line-height:1.2}}b{{font-family:C;font-size:.82em;font-weight:900}}'''
DISC = 'مشاهد تمثيلية مولّدة بالذكاء الاصطناعي'

def make(project, cards, series, dot='#E8B74A', disclosure=DISC, seed=140, portrait=None):
    cut = os.path.join(project, 'cut'); os.makedirs(cut, exist_ok=True); tmp = os.path.join(project, '_card.html')
    portrait = portrait or os.path.abspath(os.path.join(HERE, '..', '..', '..', 'صورة-بطاقة-النهاية.jpg'))
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1500, 'height': 900})
        def show(h, css): open(tmp, 'w').write(f'<meta charset=utf-8><style>{css}</style>{h}'); pg.goto('file://' + tmp); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(200)
        for i, (k, (c, t, z)) in enumerate(cards.items()):
            show(f'<div class=w><span class={c} style="font-size:{z}px;clip-path:{torn_poly(seed + i, 12, 8)}">{t}</span></div>', CSS); pg.locator('.w').screenshot(path=f'{cut}/t_{k}.png', omit_background=True)
        for i, d in enumerate('٠١٢٣٤٥٦٧٨٩'):
            show(f'<div class=w style="padding:0"><span class=d>{d}</span></div>', CSS); pg.locator('.w').screenshot(path=f'{cut}/d{i}.png', omit_background=True)
        pg.set_viewport_size({'width': 1080, 'height': 1920})
        ff = f"@font-face{{font-family:Tajawal;src:url({F}/tajawal-700.woff2);unicode-range:U+600-6ff}}@font-face{{font-family:Tajawal;src:url({F}/tajawal-latin-700.woff2);unicode-range:U+0-ff}}@font-face{{font-family:Cairo;src:url({F}/cairo-800.woff2)}}body{{margin:0;background:transparent}}" + PC_CSS
        disc = f'<div style="position:absolute;top:142px;left:0;right:0;text-align:center;font:700 28px Tajawal;color:#EFE5D0;direction:rtl"><span style="background:#17302edd;display:inline-block;line-height:1.55;padding:3px 16px 1px;border-radius:6px">{disclosure}</span></div>' if disclosure else ''
        show(pills_collage(series, color=dot, dur='1') + disc, ff); pg.screenshot(path=f'{cut}/ui.png', omit_background=True)
        show(endcard_collage(0, 1, photo='file://' + portrait, bg=A + '/pc_bg_teal.jpg', grain=A + '/pc_grain.jpg'), ff); pg.screenshot(path=f'{cut}/end.png')
        b.close()
    os.remove(tmp)
