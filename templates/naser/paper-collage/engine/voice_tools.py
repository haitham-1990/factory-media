"""فحص النطق وتصحيح كلمة بلا إعادة توليد الصوت كله (يحتاج: pip install --break-system-packages librosa soundfile).
formants(file, a, b): الضمة F1 نحو 300 إلى 500 وF2 أقل من 1100؛ الفتحة F1 من 650 فأعلى. قِس الحركة التي يشكو منها هيثم قبل التعديل وبعده.
splice(voice, take, [(o0, o1, s0, s1), ...], out): يضع من التسجيل المصحح s0..s1 مكان o0..o1. اختر الحدود في الصمت (env)، ويُضبط المستوى آليًا."""
import numpy as np, librosa, soundfile as sf
SR = 44100
def formants(f, a, b, hop=.02):
    y, sr = librosa.load(f, sr=10000, offset=a, duration=b - a); y = np.append(y[0], y[1:] - .97 * y[:-1]); w = int(.03 * sr); o = []
    for i in range(0, len(y) - w, int(hop * sr)):
        s = y[i:i + w] * np.hamming(w)
        if np.abs(s).max() < 1e-4: continue
        r = [z for z in np.roots(librosa.lpc(s, order=12)) if z.imag > 0]
        fr = [int(x) for x, bw in sorted((np.angle(z) * sr / 2 / np.pi, -np.log(abs(z)) * sr / np.pi) for z in r) if x > 180 and bw < 400][:3]
        o.append((round(a + i / sr, 2), round(float(((s[1:] * s[:-1]) < 0).mean()), 2), fr))
    return o
def env(f, a, b, h=.01):
    x = librosa.load(f, sr=SR, mono=True, offset=a, duration=b - a)[0]; n = int(h * SR)
    return [(round(a + i * h, 2), int(20 * np.log10(np.sqrt((x[i * n:i * n + n] ** 2).mean()) + 1e-9))) for i in range(int((b - a) / h) - 1)]
def splice(voice, take, parts, out):
    V = librosa.load(voice, sr=SR, mono=True)[0].copy(); T = librosa.load(take, sr=SR, mono=True)[0]; rms = lambda x: np.sqrt((x ** 2).mean() + 1e-12)
    for o0, o1, s0, s1 in parts:
        i, j = int(o0 * SR), int(o1 * SR); y = T[int(s0 * SR):int(s1 * SR)].copy(); assert len(y) <= j - i + 2, 'المقطع المصحح أطول من مكانه'
        y *= rms(V[i:j]) / rms(y); n = int(.006 * SR); y[:n] *= np.linspace(0, 1, n); y[-n:] *= np.linspace(1, 0, n); V[i:j] = 0; V[i:i + len(y)] = y[:j - i]
    sf.write(out, V, SR)
