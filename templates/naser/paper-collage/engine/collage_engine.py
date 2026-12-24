"""محرّك «الكولاج الورقي المتحرك» (دليل-ناصر 45-ض، أسلوب كل المحتوى بقرار هيثم 2026-12-24).
يرسم كل إطار بـ numpy وOpenCV: قصاصات PNG شفافة، حواف ورق ممزق، كاميرا في فضاء المشهد، وتمويه حركة حقيقي.
الاستخدام:  from collage_engine import *;  init('/path/to/project');  ثم اكتب scene(t) تعيد صورة float32 بحجم 1920x1080x3 (BGR)،
وفي النهاية run(scene, dur=.., end=.., fast=[(من، إلى، عينات)]).  المشروع فيه مجلد cut/ (القصاصات والملصقات وui.png وend.png).
"""
import numpy as np, cv2, math, os, sys
from multiprocessing import Pool
cv2.setNumThreads(1)
W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__)); I = {}; G = {}
XS = np.arange(W, dtype=np.float32); YS = np.arange(H, dtype=np.float32)[:, None]
# ألوان BGR
LIP = np.array([226, 238, 244], np.float32); GOLD = (74, 183, 232); RED = (47, 60, 166); TEAL = (101, 106, 30)
SAND = (108, 152, 190); SAND2 = (140, 182, 214); FAR = (178, 208, 230)
EARTH = [(74, 112, 150), (58, 88, 122), (46, 68, 96), (40, 54, 74)]; WATER = np.array([203, 199, 63], np.float32)

def load(p):
    a = cv2.imread(p, cv2.IMREAD_UNCHANGED).astype(np.float32)
    if a.shape[2] == 3: a = np.dstack([a, np.full(a.shape[:2], 255, np.float32)])
    a[..., :3] *= a[..., 3:] / 255; pyr = [a]
    while min(pyr[-1].shape[:2]) > 50: pyr.append(cv2.resize(pyr[-1], None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA))
    return pyr

def init(project):
    """حمّل قصاصات المشروع وورق الخلفية. bgT تيل، bgC كريمي، TEX نسيج الورق الذي يُضرب في كل لون مسطح."""
    G['project'] = project; d = os.path.join(project, 'cut')
    for f in sorted(os.listdir(d)):
        if f.endswith('.png'): I[f[:-4]] = load(os.path.join(d, f))
    A = os.path.join(HERE, '..', 'assets')
    G['bgT'] = cv2.resize(cv2.imread(os.path.join(A, 'pc_bg_teal.jpg')), (W, H)).astype(np.float32)
    G['bgC'] = c = cv2.resize(cv2.imread(os.path.join(A, 'pc_bg_cream.jpg')), (W, H)).astype(np.float32)
    x = (cv2.GaussianBlur(c, (0, 0), 1).mean(2) / c.mean())[..., None]
    G['TEX'] = 1 + (x - cv2.GaussianBlur(x, (0, 0), 60)[..., None]) * 2.2
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    G['VIG'] = (1 - .32 * np.clip((np.hypot((xx - 540) / 760, (yy - 960) / 1180) - .62) / .6, 0, 1) ** 1.5)[..., None]

# ---------- توقيت
cl = lambda v: min(1, max(0, v))
def P(t, a, b): return cl((t - a) / (b - a))                 # تقدّم من 0 إلى 1 بين زمنين
out = lambda u: 1 - (1 - u) ** 4
io = lambda u: 8 * u ** 4 if u < .5 else 1 - (-2 * u + 2) ** 4 / 2
sm = lambda u: u * u * (3 - 2 * u)
mix = lambda a, b, u: a + (b - a) * u
def back(u, c=1.9): return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2   # قفزة ثم استقرار
def pop(t, a, d=.45, c=2.2): return 0 if t < a else back(P(t, a, a + d), c)
def cam(t, keys):
    """مفاتيح كاميرا (زمن، مركز x، ارتفاع، تقريب[، نوع التخفيف io|sm|li|out|in]). التقريب يُستكمل لوغاريتميًا."""
    i = 0
    while i < len(keys) - 2 and t > keys[i + 1][0]: i += 1
    a, b = keys[i], keys[i + 1]; e = b[4] if len(b) > 4 else 'sm'
    u = {'io': io, 'sm': sm, 'li': lambda v: v, 'out': out, 'in': lambda v: v ** 3}[e](P(t, a[0], b[0]))
    return mix(a[1], b[1], u), mix(a[2], b[2], u), math.exp(mix(math.log(a[3]), math.log(b[3]), u))

# ---------- قصاصات وملصقات
def AR(k): a = I[k][0]; return a.shape[0] / a.shape[1]
def put(f, k, x, y, w, rot=0, a=1, sh=12, mask=None):
    """ضع قصاصة مركزها (x,y) وعرضها w، بميل وشفافية وظل ورقي. mask اختياري بحجم الإطار."""
    if a <= 0 or w < 3: return
    pyr = I[k]; l = 0
    while l < len(pyr) - 1 and w < pyr[l].shape[1] * .6: l += 1
    im = pyr[l]; h0, w0 = im.shape[:2]; s = w / w0
    M = cv2.getRotationMatrix2D((w0 / 2, h0 / 2), -rot, s)
    r = math.radians(rot); C, N = abs(math.cos(r)), abs(math.sin(r))
    bw = (w * C + h0 * s * N) / 2 + sh * 2 + 30; bh = (w * N + h0 * s * C) / 2 + sh * 2 + 40
    x0, x1 = int(max(0, x - bw)), int(min(W, x + bw)); y0, y1 = int(max(0, y - bh)), int(min(H, y + bh))
    if x1 - x0 < 4 or y1 - y0 < 4: return
    M[0, 2] += x - w0 / 2 - x0; M[1, 2] += y - h0 / 2 - y0
    o = cv2.warpAffine(im, M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR)
    if mask is not None: o = o * mask[y0:y1, x0:x1, None]
    R = f[y0:y1, x0:x1]
    if sh:
        c = cv2.resize(o[..., 3], None, fx=.25, fy=.25)
        c = cv2.GaussianBlur(cv2.warpAffine(c, np.float32([[1, 0, 0], [0, 1, int(sh / 4) + 1]]), (c.shape[1], c.shape[0])), (0, 0), max(1, sh / 5))
        R *= (1 - .42 * a * cv2.resize(c, (x1 - x0, y1 - y0)) / 255)[..., None]
    R *= 1 - o[..., 3:] / 255 * a; R += o[..., :3] * a
def stand(f, k, x, b, w, q=1, rot=0, a=1, sh=12):
    """أوقف قصاصة على خط الأرض b؛ q أقل من 1 يُنزلها تحته (ارسم الأرض بعدها فتخرج منها)."""
    h = w * AR(k); put(f, k, x, b - h / 2 + (1 - q) * h * 1.08, w, rot, a, sh)
def slip(f, k, t, at, off, y, x=500, rot=0, s=1, mx=760):
    """ملصق نص (cut/t_<k>.png): يسقط برعشة ورق، يثبت، ثم يطير. القراءة: 0.5 ث + 0.3 لكل كلمة على الأقل."""
    if t < at or t > off + .2: return
    k = 't_' + k; w = min(mx, I[k][0].shape[1]) * s; u = P(t, at, at + .3); q = P(t, off, off + .2)
    j = 0 if t > at + .5 else ((int(t * 12) * 7) % 5 - 2) * .8 * (1 - u * .6)
    put(f, k, x, y - 60 * (1 - out(u)) - 240 * q ** 2, w * mix(1.35, 1, back(u)), rot + j - 6 * (1 - u) + 10 * q, min(1, u * 4) * (1 - q), 14 * (2 - u))
def number(f, n, x, y, s):
    """عدّاد بأرقام هندية (cut/d0..d9.png) على مستطيل ذهبي."""
    ds = [int(c) for c in str(n)]; ws = [I[f'd{d}'][0].shape[1] * s for d in ds]; tw = sum(ws); h = 100 * s
    x0, x1, y0, y1 = int(x - tw / 2 - 30 * s), int(x + tw / 2 + 30 * s), int(y - h * .55), int(y + h * .6)
    f[y0 + 8:y1 + 8, x0 + 5:x1 + 5] *= .7; f[y0:y1, x0:x1] = GOLD; c = x - tw / 2
    for d, w in zip(ds, ws): put(f, f'd{d}', c + w / 2, y, w, sh=0); c += w

# ---------- ورق ممزق
_r = np.random.default_rng(7)
NZ = [cv2.GaussianBlur(np.tile(_r.normal(0, 1, 8192).astype(np.float32), 3)[None], (0, 0), s)[0][8192:16384] for s in (3, 14, 90, 400)]; NZ = [n / n.std() for n in NZ]
def edge(X, seed, amp):
    """حافة ممزقة: amp أربع سعات (خشنة إلى ناعمة). مرّر X في فضاء المشهد كي تتحرك الحافة مع الكاميرا."""
    q = np.zeros(W, np.float32)
    for n, a in zip(NZ, amp): q += np.interp((X + seed * 977) % 8192, np.arange(8192), n, period=8192) * a
    return q
def band(f, e, col, border=9, sh=True):
    """طبقة ورق تملأ ما تحت الحافة e، بشفة بيضاء وظل خفيف فوقها."""
    y0 = int(max(0, e.min() - 40))
    if y0 >= H: return
    d = YS[y0:] - e[None]; R = f[y0:]
    if sh: R *= (1 - .3 * np.clip(1 + d / 26, 0, 1) * (d < 0))[..., None]
    m = np.clip(d, 0, 1)[..., None]; w = np.clip(border - d, 0, 1)[..., None]
    R *= 1 - m; R += (np.array(col, np.float32) * (1 - w) + LIP * w) * G['TEX'][y0:] * m
def reveal_up(f, g, e):
    """اكشف g مكان f تحت الحافة e (انتقال بتمزيق أفقي). حرّك e من H+60 إلى -60."""
    d = YS - e[None]; m = np.clip(d, 0, 1)[..., None]
    return np.where((np.abs(d - 5) < 7)[..., None], LIP, f * (1 - m) + g * m)
def sweep(f, g, x, k=None, w=1300, y=1500):
    """عنصر كبير (k) يعبر من اليسار إلى اليمين ويجرّ المشهد الجديد g خلفه."""
    m = np.clip(x - XS[None], 0, 1) * np.ones((H, 1), np.float32); o = f * (1 - m[..., None]) + g * m[..., None]
    o = np.where((np.abs(x - XS[None]) * np.ones((H, 1)) < 8)[..., None], LIP, o).astype(np.float32)
    if k: put(o, k, x, y - w * AR(k) / 2, w, 0, 1, 34)
    return o
def pan_down(fa, fb, q):
    """الكاميرا تهبط من المشهد fa إلى fb الذي تحته (q من 0 إلى 1)؛ أبقِ البطل ثابتًا على الشاشة أثناءها."""
    Y = int(cl(q) * H)
    if Y <= 0: return fa
    if Y >= H: return fb
    o = np.empty_like(fa); o[:H - Y] = fa[Y:]; o[H - Y:] = fb[:Y]
    return np.where((np.abs(YS - (H - Y) - edge(XS, 55, (3, 5, 6, 0))[None]) < 8)[..., None], LIP, o)
def flood(f, y, t):
    """ماء يغمر الإطار من الارتفاع y إلى أسفل."""
    d = YS - (y + np.sin(XS / 90 + t * 6) * 22 + np.sin(XS / 37 - t * 8) * 9)[None]; m = np.clip(d, 0, 1)[..., None]
    f *= 1 - m; f += m * WATER * .86 * G['TEX']; f[:] = np.where((np.abs(d - 6) < 7)[..., None], LIP, f)
def flip(f, front, rear, x, y, w, u, rot=0):
    """بطاقة تنقلب من صورة إلى أخرى (قصاصتان بالمقاس نفسه)؛ u من 0 إلى 1."""
    c = math.cos(math.pi * io(cl(u))); im = I[front if c >= 0 else rear][0]; ww = max(4, w * abs(c)); h = w * im.shape[0] / im.shape[1]
    I['_flip'] = [cv2.resize(im, (int(ww), int(h * (1 + .05 * math.sin(math.pi * cl(u))))), interpolation=cv2.INTER_AREA)]; put(f, '_flip', x, y, ww, rot, 1, 22)

# ---------- الرندر
def _frame(i):
    t = i / FPS; n = max([1] + [k for a, b, k in G['fast'] if a <= t <= b])
    f = sum(G['scene'](t + k / n * .5 / FPS) for k in range(n)) / n       # تمويه حركة: متوسط عينات داخل نصف إطار
    if t < G['end']:
        f = f * G['VIG']; ui = I['ui'][0]; a = P(t, 2, 2.3); b = f * (1 - ui[..., 3:] / 255) + ui[..., :3]
        f[134:210] = b[134:210]; f[:134] = f[:134] * (1 - a) + b[:134] * a  # سطر الإفصاح من أول إطار، والكبسولتان من الثانية 2
    cv2.imwrite(os.path.join(G['out'], f'{i:05d}.jpg'), np.clip(f, 0, 255).astype(np.uint8), [1, 95])
def run(scene, dur, end, fast=(), frames=None, workers=2):
    """ارسم كل الإطارات (أو قائمة frames للمعاينة) في project/fr. fast: مقاطع سريعة وعدد عيناتها 3 إلى 9."""
    G.update(scene=scene, end=end, fast=list(fast), out=os.path.join(G['project'], 'fr')); os.makedirs(G['out'], exist_ok=True)
    ids = list(frames) if frames is not None else range(int(dur * FPS))
    with Pool(workers) as p: p.map(_frame, ids, chunksize=4)
def sheet(times, path, cols=6):
    """لوحة معاينة من أزمنة محددة."""
    a = []
    for x in times:
        q = cv2.resize(cv2.imread(os.path.join(G['project'], 'fr', f'{int(x * FPS + .001):05d}.jpg')), (300, 533)); cv2.putText(q, str(x), (8, 525), 0, .6, (0, 0, 255), 2); a.append(q)
    while len(a) % cols: a.append(a[0] * 0)
    cv2.imwrite(path, np.vstack([np.hstack(a[i:i + cols]) for i in range(0, len(a), cols)]))
