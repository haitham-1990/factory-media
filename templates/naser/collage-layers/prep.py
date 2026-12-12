# قالب الكولاج بالطبقات (الدليل القسم 33) — من ملف Drive «قالب-كولاج-طبقات-prep.py»
# يولّد: paper.png (ورقة مجعّدة، غيّر البذرة لكل حلقة)، صورة ممزقة الحافة، بولارويد، ملصقات مقصوصة بحافة بيضاء.
import numpy as np, cv2
from PIL import Image, ImageFilter, ImageDraw

rng = np.random.default_rng(7)
W, H = 1080, 1920

# ---------- crumpled paper (computed at half size, then upscaled) ----------
w, h = W // 2, H // 2
yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
height = np.zeros((h, w), np.float32)
for _ in range(70):  # random folds: ridge/valley lines with soft falloff
    a = rng.uniform(0, np.pi)
    nx, ny = np.cos(a), np.sin(a)
    c = rng.uniform(-0.2, 1.2) * (w * nx + h * ny)
    d = xx * nx + yy * ny - c
    width = rng.uniform(6, 40)
    amp = rng.uniform(0.4, 1.6) * rng.choice([-1, 1])
    cx, cy = rng.uniform(0, w), rng.uniform(0, h)
    seg = np.exp(-(((xx - cx) * ny - (yy - cy) * nx) ** 2) / (2 * rng.uniform(80, 400) ** 2))
    height += amp * np.exp(-np.abs(d) / width) * seg
noise = cv2.resize(rng.normal(0, 1, (12, 7)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
height += noise * 0.8
gy, gx = np.gradient(height)
light = np.array([-0.6, -0.8, 1.2]); light /= np.linalg.norm(light)
nrm = np.dstack([-gx * 3, -gy * 3, np.ones_like(gx)])
nrm /= np.linalg.norm(nrm, axis=2, keepdims=True)
shade = np.clip((nrm @ light), 0, 1)
shade = (shade - shade.mean()) * 1.25 + 1.0
shade = cv2.resize(shade, (W, H), interpolation=cv2.INTER_CUBIC)
base = np.array([246, 226, 192], np.float32)  # warm cream
grain = rng.normal(0, 5, (H, W, 1)).astype(np.float32)
paper = base[None, None, :] * shade[..., None] + grain
vy, vx = np.mgrid[0:H, 0:W]
vig = 1 - 0.22 * (((vx - W / 2) / (W / 2)) ** 2 + ((vy - H / 2) / (H / 2)) ** 2)
paper *= vig[..., None]
Image.fromarray(np.clip(paper, 0, 255).astype(np.uint8)).save("paper.png")


def torn_mask(size, edges="b", depth=14, seed=0):
    r = np.random.default_rng(seed)
    w, h = size
    m = Image.new("L", size, 255)
    d = ImageDraw.Draw(m)
    if "b" in edges:
        pts = [(0, h)]; x = 0
        while x <= w:
            pts.append((x, h - r.uniform(0, depth))); x += r.uniform(6, 16)
        pts += [(w, h)]; d.polygon(pts, fill=0)
    if "t" in edges:
        pts = [(0, 0)]; x = 0
        while x <= w:
            pts.append((x, r.uniform(0, depth))); x += r.uniform(6, 16)
        pts += [(w, 0)]; d.polygon(pts, fill=0)
    return m


def framed(path, crop, out_w, border, edges, seed):
    im = Image.open(path).convert("RGB")
    if crop: im = im.crop(crop)
    im = im.resize((out_w, int(im.height * out_w / im.width)), Image.LANCZOS)
    arr = np.asarray(im).astype(np.float32) * np.array([1.03, 1.0, 0.94]) + 4
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    bw, bh = im.width + 2 * border, im.height + 2 * border + (border * 3 if edges == "polaroid" else 0)
    card = Image.new("RGBA", (bw, bh), (250, 247, 240, 255))
    card.paste(im, (border, border))
    if edges != "polaroid":
        card.putalpha(torn_mask((bw, bh), edges, 16, seed))
    return card


def sticker(path, crop, out_w, outline=12):
    # path: صورة مقصوصة الخلفية (rembg، نموذج isnet-general-use)
    im = Image.open(path).convert("RGBA")
    if crop: im = im.crop(crop)
    im = im.resize((out_w, int(im.height * out_w / im.width)), Image.LANCZOS)
    a = np.asarray(im)[..., 3]
    a = np.where(a > 140, 255, 0).astype(np.uint8)
    pad = outline + 6
    big = np.pad(a, pad)
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (outline * 2 + 1, outline * 2 + 1))
    dil = cv2.GaussianBlur(cv2.dilate(big, k), (3, 3), 0)
    out = Image.new("RGBA", (big.shape[1], big.shape[0]), (0, 0, 0, 0))
    white = Image.new("RGBA", out.size, (252, 250, 244, 255))
    out.paste(white, (0, 0), Image.fromarray(dil))
    rgb = im.copy(); rgb.putalpha(Image.fromarray(a))
    out.alpha_composite(rgb, (pad, pad))
    return out


if __name__ == "__main__":
    # مثال النموذج المعتمد (جامع السلطان قابوس الأكبر): غيّر الملفات والقص لكل حلقة
    framed("dome.jpg", (0, 150, 1400, 1700), 760, 16, "b", 1).save("dome_torn.png")
    framed("hall.jpg", (0, 0, 1200, 1500), 420, 18, "polaroid", 2).save("hall_polaroid.png")
    sticker("wide_cut.png", (0, 40, 1600, 900), 980).save("mosque_sticker.png")
    sticker("minaret_cut.png", (640, 280, 800, 760), 170, 9).save("minaret_sticker.png")
    print("prep done")
