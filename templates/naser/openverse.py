#!/usr/bin/env python3
"""بحث وتنزيل صور مفتوحة الحقوق من Openverse (قرار هيثم 2026-12-05).
الاستخدام:
  python3 openverse.py search "nizwa fort" [عدد=8]        -> قائمة مختصرة (المعرّف، الرخصة، المقاس، المصدر، العنوان، المصوّر)
  python3 openverse.py get <id> <out.jpg>                   -> تنزيل الصورة + طباعة سطر النسب
الرخص المسموحة فقط: cc0 وpdm وby. لا nc ولا nd ولا sa.
"""
import json, sys, urllib.request, urllib.parse
UA = {'User-Agent': 'FactoryMediaBot/1.0 (https://github.com/haitham-1990/factory-media)'}
API = 'https://api.openverse.org/v1/images/'
ALLOWED = {'cc0', 'pdm', 'by'}

def fetch(url, tries=4):
    import time, urllib.error
    for i in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30).read()
        except urllib.error.HTTPError as e:
            if e.code != 429 or i == tries - 1: raise
            time.sleep(20 * (i + 1))  # حد الطلبات المجاني: انتظر وأعد

def search(q, n=8):
    url = API + '?' + urllib.parse.urlencode({'q': q, 'license': 'cc0,pdm,by', 'page_size': n, 'mature': 'false'})
    d = json.loads(fetch(url))
    print(f"# {d['result_count']} نتيجة")
    for r in d['results']:
        if r['license'] not in ALLOWED: continue
        print('\t'.join([r['id'], f"{r['license']} {r['license_version'] or ''}".strip(), f"{r['width']}x{r['height']}", r['source'], (r['title'] or '')[:60], r['creator'] or '?']))

def wiki_thumb(url, orig_w):
    # الأصل الكبير مرفوض (429) وthumb.wikimedia.org محجوب؛ المصغّرات القياسية على upload.wikimedia.org تعمل
    path = url.split('/wikipedia/commons/', 1)[1]          # a/ab/Name.jpg
    name = path.rsplit('/', 1)[1]
    for w in (1920, 1280, 960):
        if orig_w and orig_w <= w: continue
        yield f"https://upload.wikimedia.org/wikipedia/commons/thumb/{path}/{w}px-{name}"
    yield url

def get(iid, out):
    r = json.loads(fetch(API + iid + '/'))
    if r['license'] not in ALLOWED:
        sys.exit(f"رخصة غير مسموحة: {r['license']}")
    url = r['url']
    cands = list(wiki_thumb(url, r.get('width') or 0)) if 'upload.wikimedia.org/wikipedia/commons/' in url else [url]
    data = None
    for u in cands:
        try:
            data = fetch(u, tries=2); break
        except Exception as e:
            err = e
    if data is None: sys.exit(f"تعذّر التنزيل: {err}")
    open(out, 'wb').write(data)
    lic = f"CC {r['license'].upper()} {r['license_version'] or ''}".strip() if r['license'] == 'by' else r['license'].upper()
    print(json.dumps({'file': out, 'title': r['title'], 'creator': r['creator'], 'license': lic, 'license_url': r['license_url'],
                      'source': r['source'], 'page': r['foreign_landing_url'],
                      'credit': f"صورة: {r['creator'] or 'غير معروف'} / {r['source']} ({lic})"}, ensure_ascii=False))

def asearch(q, n=8):
    # مؤثرات صوتية فقط (Freesound؛ صوتيات ويكيميديا أغلبها نطق وموسيقى فاستُبعدت)؛ لا موسيقى أبدًا (لا Jamendo ولا ccMixter ولا أي تصنيف music)
    url = 'https://api.openverse.org/v1/audio/?' + urllib.parse.urlencode({'q': q, 'license': 'cc0,pdm,by', 'page_size': n, 'source': 'freesound'})
    d = json.loads(fetch(url))
    print(f"# {d['result_count']} نتيجة")
    for r in d['results']:
        if r['license'] not in ALLOWED or (r.get('category') or '') == 'music' or r.get('genres'): continue
        print('\t'.join([r['id'], f"{r['license']} {r['license_version'] or ''}".strip(), f"{(r.get('duration') or 0)/1000:.1f}s", r['source'], (r['title'] or '')[:60], r['creator'] or '?']))

def aget(iid, out):
    r = json.loads(fetch('https://api.openverse.org/v1/audio/' + iid + '/'))
    if r['license'] not in ALLOWED or (r.get('category') or '') == 'music' or r.get('genres'):
        sys.exit('غير مسموح: رخصة أو موسيقى')
    open(out, 'wb').write(fetch(r['url']))  # يتطلب السماح بـ cdn.freesound.org في إعدادات الشبكة
    lic = f"CC BY {r['license_version']}" if r['license'] == 'by' else r['license'].upper()
    print(json.dumps({'file': out, 'title': r['title'], 'creator': r['creator'], 'license': lic, 'page': r['foreign_landing_url'],
                      'credit': f"مؤثر صوتي: {r['creator']} / {r['source']} ({lic})"}, ensure_ascii=False))

if __name__ == '__main__':
    if sys.argv[1] == 'search': search(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 8)
    elif sys.argv[1] == 'get': get(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == 'asearch': asearch(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 8)
    elif sys.argv[1] == 'aget': aget(sys.argv[2], sys.argv[3])
