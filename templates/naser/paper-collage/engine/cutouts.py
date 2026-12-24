"""تجهيز القصاصات بعد تنزيلها من ElevenLabs:  python3 cutouts.py raw.png out.png   (يحذف الفتات ويقص الشفاف)
pieces(raw, outdir, prefix, n) يفصل ورقة فيها عناصر كثيرة (قطع فخار، عملات) إلى ملفات."""
import cv2, numpy as np, sys
def _bb(a, t=20): ys, xs = np.where(a[..., 3] > t); return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
def clean(raw, out, minarea=4000):
    a = cv2.imread(raw, cv2.IMREAD_UNCHANGED); n, l, st, _ = cv2.connectedComponentsWithStats((a[..., 3] > 20).astype(np.uint8))
    for i in range(1, n):
        if st[i, 4] < minarea: a[l == i] = 0
    x0, y0, x1, y1 = _bb(a); cv2.imwrite(out, a[y0:y1, x0:x1]); return x1 - x0, y1 - y0
def pieces(raw, outdir, prefix, n, size=360):
    a = cv2.imread(raw, cv2.IMREAD_UNCHANGED); _, l, st, _ = cv2.connectedComponentsWithStats((a[..., 3] > 20).astype(np.uint8))
    for k, i in enumerate(np.argsort(-st[1:, 4])[:n] + 1):
        x, y, w, h, _ = st[i]; q = a[y:y + h, x:x + w].copy(); q[l[y:y + h, x:x + w] != i] = 0; f = size / max(w, h)
        cv2.imwrite(f'{outdir}/{prefix}{k}.png', cv2.resize(q, None, fx=f, fy=f, interpolation=cv2.INTER_AREA))
if __name__ == '__main__': print(clean(sys.argv[1], sys.argv[2]))
