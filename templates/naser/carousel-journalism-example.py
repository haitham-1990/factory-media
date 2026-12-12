import json
M=json.load(open('map.json'))
def ar(s): return str(s).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩'))
F='/home/claude/work/w/node_modules/@fontsource'
CSS=f'''@font-face{{font-family:Cairo;font-weight:800;src:url({F}/cairo/files/cairo-arabic-800-normal.woff2)}}
@font-face{{font-family:Tajawal;font-weight:700;src:url({F}/tajawal/files/tajawal-arabic-700-normal.woff2)}}
@font-face{{font-family:Tajawal;font-weight:500;src:url({F}/tajawal/files/tajawal-arabic-500-normal.woff2)}}
@font-face{{font-family:Ruqaa;font-weight:700;src:url({F}/aref-ruqaa/files/aref-ruqaa-arabic-700-normal.woff2)}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{background:#333}}
.s{{width:1080px;height:1350px;position:relative;overflow:hidden;background:#0b0b0d;color:#F8F5F0;font-family:Tajawal;margin-bottom:20px;direction:rtl}}
.pill{{position:absolute;top:40px;height:58px;display:flex;align-items:center;gap:12px;background:#102A43;border-radius:40px;padding:10px 28px;font-weight:700;color:#F8F5F0;z-index:9;white-space:nowrap}}
.me{{left:40px;font-size:30px}}.se{{right:40px;font-size:28px;padding-right:10px}}
.dot{{width:40px;height:40px;border-radius:50%;background:#C9805F;color:#102A43;display:flex;align-items:center;justify-content:center;font-family:Cairo;font-weight:800;font-size:28px;padding-bottom:4px}}
.h{{font-family:Cairo;font-weight:800;line-height:1.25}}
.mk{{background:linear-gradient(transparent 55%,rgba(247,220,92,.85) 55%);color:#fff;padding:0 6px}}
.tagsrc{{position:absolute;right:90px;bottom:70px;font-size:26px;color:#9aa3ad;font-weight:500;border-top:2px dashed #444;padding-top:14px;width:900px}}
.note{{font-family:Ruqaa;font-weight:700;color:#F7DC5C}}
.ph{{position:absolute;background:#fff;padding:12px;box-shadow:0 12px 30px rgba(0,0,0,.6)}}
.ph img{{display:block;object-fit:cover}}
.yr{{display:inline-block;background:#F7DC5C;color:#0b0b0d;font-family:Cairo;font-weight:800;border-radius:14px;padding:4px 26px}}
'''
ROCKET='''<g><path d="M0 -150 C30 -110 34 -40 30 40 L-30 40 C-34 -40 -30 -110 0 -150Z" fill="#F8F5F0" stroke="#0b0b0d" stroke-width="6"/><circle cx="0" cy="-60" r="16" fill="#2CB1BC" stroke="#0b0b0d" stroke-width="5"/><path d="M-30 10 L-62 60 L-30 46Z M30 10 L62 60 L30 46Z" fill="#C9805F" stroke="#0b0b0d" stroke-width="5"/><path d="M-20 44 Q0 140 20 44Z" fill="#F7DC5C"/></g>'''
def pills(): return '<div class="pill me">أ. هيثم الجهوري</div><div class="pill se"><span class="dot">ح</span>حكاية من عُمان</div>'
def omap(w,pin=True,hl='الوسطى'):
    ps=''.join(f'<path d="{f["d"]}" fill="{"#C9805F" if f["ar"]==hl else "#2a2f36"}" stroke="#0b0b0d" stroke-width="2"/>' for f in M['feats'])
    x,y=M['pins']['الدقم']
    pn=f'<circle cx="{x}" cy="{y}" r="16" fill="#F7DC5C" stroke="#0b0b0d" stroke-width="5"/><circle cx="{x}" cy="{y}" r="44" fill="none" stroke="#F7DC5C" stroke-width="5" stroke-dasharray="10 8"/>' if pin else ''
    return f'<svg width="{w}" viewBox="0 0 {M["W"]} {M["H"]}">{ps}{pn}</svg>'
S=[]
S.append(f'''<div class="s" id="sl1"><img src="raw/stars.jpg" style="position:absolute;inset:0;width:1080px;height:1350px;object-fit:cover;opacity:.75"/>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(11,11,13,.1),rgba(11,11,13,.2) 50%,rgba(11,11,13,.92) 80%)"></div>{pills()}
<svg style="position:absolute;left:390px;top:160px" width="300" height="640" viewBox="-150 -170 300 640"><path d="M0 60 Q-10 300 -60 460" stroke="#F7DC5C" stroke-width="18" fill="none" stroke-linecap="round" opacity=".55"/><g transform="rotate(8)">{ROCKET}</g></svg>
<div class="h" style="position:absolute;right:90px;width:900px;top:860px;font-size:92px">صاروخ انطلق<br>من <span class="mk">أرض عُمان</span></div>
<div style="position:absolute;right:90px;top:1110px;font-size:42px;font-weight:500;color:#cfd6dd">وقصة محاولة توقفت قبل النجاح</div>
<div class="tagsrc" style="bottom:40px">رسم توضيحي فوق صورة سماء ليلية (Pexels)</div></div>''')
S.append(f'''<div class="s" id="sl2">{pills()}
<div class="h" style="position:absolute;right:90px;width:900px;top:200px;font-size:300px;color:#F7DC5C;line-height:1">{ar(2)}</div>
<div class="h" style="position:absolute;right:90px;width:900px;top:520px;font-size:74px">إطلاقان تجريبيان<br><span class="mk">ناجحان</span> من الدقم</div>
<div style="position:absolute;right:90px;width:900px;top:780px;font-size:44px;line-height:1.6;font-weight:500">شهد ميناء «إطلاق» الفضائي في الدقم إطلاقًا تجريبيًا في <b>ديسمبر {ar(2024)}</b>، ثم نجاحًا ثانيًا في <b>أكتوبر {ar(2026)}</b>.</div>
<div class="note" style="position:absolute;left:90px;top:1060px;font-size:46px">وبينهما محاولة توقفت ←</div>
<div class="tagsrc">المصادر: وزارة الخارجية العُمانية fm.gov.om (أكتوبر {ar(2026)})، جريدة عُمان (ديسمبر {ar(2024)})</div></div>''')
S.append(f'''<div class="s" id="sl3">{pills()}
<div style="position:absolute;left:150px;top:150px">{omap(600)}</div>
<div class="h" style="position:absolute;right:90px;top:250px;font-size:84px">الدقم</div>
<div style="position:absolute;right:90px;top:370px;font-size:42px;font-weight:500;color:#cfd6dd;width:380px;line-height:1.5">في محافظة الوسطى،<br>على ساحل بحر العرب</div>
<div class="note" style="position:absolute;right:120px;top:880px;font-size:50px">هنا يقع ميناء «إطلاق» الفضائي</div>
<div class="tagsrc">الخريطة: Natural Earth (ملكية عامة)</div></div>''')
def event(i,yr,title,body,note,src):
    return f'''<div class="s" id="sl{i}">{pills()}
<div style="position:absolute;right:90px;top:200px"><span class="yr" style="font-size:58px">{yr}</span></div>
<div class="h" style="position:absolute;right:90px;width:900px;top:330px;font-size:84px">{title}</div>
<svg style="position:absolute;left:110px;top:560px" width="300" height="560" viewBox="-150 -170 300 560"><g transform="rotate(-6)">{ROCKET}</g></svg>
<div style="position:absolute;right:90px;width:560px;top:620px;font-size:46px;line-height:1.6;font-weight:500">{body}</div>
<div class="note" style="position:absolute;right:90px;top:1020px;font-size:48px;border:3px dashed #F7DC5C;border-radius:20px;padding:8px 26px">{note}</div>
<div class="tagsrc">{src}</div></div>'''
S.append(event(4,f'٤ ديسمبر {ar(2024)}','«الدقم-١»',f'أول صاروخ علمي تجريبي يُطلَق من سلطنة عُمان، وضمّ فريق الإطلاق {ar(15)} عُمانيًا.','البداية','المصادر: جريدة عُمان، Times of Oman، Oman Observer'))
S.append(event(5,f'يوليو {ar(2025)}','محاولة «الدقم-٢» <span class="mk">توقفت</span>','أُوقف الإطلاق بسبب خلل فني قبل الإشعال.','التوقف جزء من التجربة','المصادر: Times of Oman، The National، Oman Observer'))
S.append(event(6,f'أكتوبر {ar(2026)}','نجاح إطلاق <span class="mk">تجريبي ثانٍ</span>','أعلن ميناء «إطلاق» نجاح إطلاق تجريبي جديد لصاروخ من الدقم.','المحاولة الثانية نجحت','المصادر: وزارة الخارجية العُمانية fm.gov.om، Muscat Daily'))
S.append(f'''<div class="s" id="sl7">{pills()}
<div class="h" style="position:absolute;right:90px;width:900px;top:200px;font-size:84px">ماذا يعني ذلك لك؟</div>
<div style="position:absolute;right:90px;width:900px;top:380px;font-size:48px;line-height:1.65;font-weight:500">يستهدف الميناء بدء <b class="mk">التشغيل التجاري بحلول {ar(2027)}</b>.<br>وهذا قطاع فضائي ناشئ في عُمان، يحتاج إلى مهندسين ومبرمجين وفنيين.</div>
<div style="position:absolute;left:90px;top:800px">{omap(330,hl='الوسطى')}</div>
<div class="note" style="position:absolute;right:110px;top:900px;font-size:50px;width:520px">تخصصات قد يحتاجها<br>طلاب اليوم غدًا</div>
<div class="tagsrc">المصادر: Muscat Daily (يوليو {ar(2025)})، Zawya</div></div>''')
S.append(f'''<div class="s" id="sl8" style="background:#102A43">{pills()}
<div class="h" style="position:absolute;right:90px;width:900px;top:220px;font-size:80px">محاولة متوقفة<br><span class="mk">لم تُنهِ القصة</span></div>
<div style="position:absolute;right:90px;width:900px;top:560px;font-size:52px;line-height:1.6;font-weight:700">لو عملت في ميناء «إطلاق»:<br>الهندسة أم البرمجة؟</div>
<div style="position:absolute;right:90px;width:900px;top:790px;font-size:46px;color:#F7DC5C;font-weight:700">اكتب جوابك في التعليقات</div>
<div style="position:absolute;right:90px;width:900px;top:900px;font-size:40px;line-height:1.6;font-weight:500;color:#cfd6dd">احفظ المنشور لطالب يفكر في تخصصه،<br>وتابع «حكاية من عُمان» لقصص عُمانية حديثة.</div></div>''')
open('carousel.html','w').write(f'<!doctype html><html lang="ar"><head><meta charset="utf-8"><style>{CSS}</style></head><body>'+'\n'.join(S)+'</body></html>')
