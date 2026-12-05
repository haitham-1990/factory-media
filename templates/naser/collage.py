#!/usr/bin/env python3
"""أدوات الكولاج لناصر (قرار هيثم 2026-12-05) — صور حقيقية فقط، لا توليد.
  python3 collage.py paper out.jpg [W H]                    خلفية ورق دافئ بحبيبات وألياف وتظليل أطراف
  python3 collage.py sticker in.jpg out.png [x0 y0 x1 y1]   قص العنصر من السماء (مفتاح الأزرق) + حافة بيضاء كملصق + حافة سفلية ممزقة
  python3 collage.py torn in.jpg out.png [x0 y0 x1 y1] [--keysky]   شريط صورة بحواف ورق ممزقة (أعلى وأسفل)
  python3 collage.py mask in.jpg mask.png out.png           ملصق بقناع جاهز (أبيض=يبقى) لعناصر بلا سماء زرقاء
ملاحظة: مفتاح السماء يعمل مع السماء الزرقاء الصافية فقط؛ لغيرها استعمل torn أو قصًا هندسيًا (دائرة/مستطيل) أو قناعًا يدويًا.
"""
import sys, random
import numpy as np
from PIL import Image, ImageFilter, ImageDraw

def skykey(im):
    a = np.asarray(im.convert('RGB')).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    sky = (b > r + 30) & (b > g + 8) & (b > 110)
    return Image.fromarray(np.where(sky, 0, 255).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(0.8))

def torn_mask(size, amp=14, top=True, bottom=True, seed=7):
    random.seed(seed); W, H = size; m = Image.new('L', (W, H), 255); d = ImageDraw.Draw(m)
    if bottom:
        pts, x = [], 0
        while x <= W: pts.append((x, H - amp - random.randint(0, amp))); x += random.randint(6, 18)
        d.polygon([(0, H)] + pts + [(W, H)], fill=0)
    if top:
        pts, x = [], 0
        while x <= W: pts.append((x, amp + random.randint(-amp // 2, amp))); x += random.randint(6, 18)
        d.polygon([(0, 0)] + pts + [(W, 0)], fill=0)
    return m

def add_border(im, mask, border=14):
    big = mask.point(lambda v: 255 if v > 128 else 0).filter(ImageFilter.MaxFilter(border * 2 + 1)).filter(ImageFilter.GaussianBlur(1))
    out = Image.new('RGBA', im.size, (0, 0, 0, 0)); out.paste(Image.new('RGBA', im.size, (255, 253, 246, 255)), (0, 0), big)
    rgba = im.convert('RGBA'); rgba.putalpha(mask); return Image.alpha_composite(out, rgba)

def crop(im, args):
    return im.crop(tuple(int(v) for v in args[:4])) if len(args) >= 4 else im

def paper(out, W=1080, H=1920):
    rnd = np.random.default_rng(7)
    base = np.ones((H, W, 3)) * np.array([239, 227, 204]) + rnd.normal(0, 7, (H, W, 1))
    yy, xx = np.mgrid[0:H, 0:W]; v = ((xx - W / 2) ** 2 / (W * .75) ** 2 + (yy - H / 2) ** 2 / (H * .7) ** 2)
    base *= (1 - .22 * np.clip(v, 0, 1))[..., None]
    img = Image.fromarray(np.clip(base, 0, 255).astype('uint8')).filter(ImageFilter.GaussianBlur(.6)); d = ImageDraw.Draw(img, 'RGBA')
    random.seed(7)
    for _ in range(int(260 * W * H / (1080 * 1920))):
        x, y = random.randint(0, W), random.randint(0, H); L = random.randint(8, 40); a = random.random() * 6.28
        d.line([(x, y), (x + L * np.cos(a), y + L * np.sin(a))], fill=(150, 120, 80, 28), width=1)
    img.save(out, quality=92)

if __name__ == '__main__':
    cmd, a = sys.argv[1], sys.argv[2:]
    if cmd == 'paper':
        paper(a[0], *(int(v) for v in a[1:3])) if len(a) >= 3 else paper(a[0])
    elif cmd == 'sticker':
        im = crop(Image.open(a[0]), a[2:]); m = np.asarray(skykey(im)).copy(); H = im.size[1]
        tb = np.asarray(torn_mask(im.size, amp=12, top=False)); m[H // 2:] = np.minimum(m[H // 2:], tb[H // 2:])
        add_border(im, Image.fromarray(m)).save(a[1])
    elif cmd == 'torn':
        keysky = '--keysky' in a; a = [x for x in a if x != '--keysky']
        im = crop(Image.open(a[0]), a[2:]); tm = np.asarray(torn_mask(im.size, amp=16))
        if keysky:
            k = np.asarray(skykey(im)); H = im.size[1]; tm = tm.copy(); tm[:H // 2] = np.minimum(tm[:H // 2], k[:H // 2])
        r = im.convert('RGBA'); r.putalpha(Image.fromarray(tm)); r.save(a[1])
    elif cmd == 'mask':
        im = Image.open(a[0]); m = Image.open(a[1]).convert('L').resize(im.size)
        add_border(im, m).save(a[2])
