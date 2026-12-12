import json,sys
sys.path.insert(0,'/home/claude/work/tue')
M=json.load(open('map.json'))
def ar(s): return str(s).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩'))
F='/home/claude/work/w/node_modules/@fontsource'
CSS=f'''@font-face{{font-family:Cairo;font-weight:800;src:url({F}/cairo/files/cairo-arabic-800-normal.woff2)}}
@font-face{{font-family:Tajawal;font-weight:700;src:url({F}/tajawal/files/tajawal-arabic-700-normal.woff2)}}
@font-face{{font-family:Tajawal;font-weight:500;src:url({F}/tajawal/files/tajawal-arabic-500-normal.woff2)}}
@font-face{{font-family:Ruqaa;font-weight:700;src:url({F}/aref-ruqaa/files/aref-ruqaa-arabic-700-normal.woff2)}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{background:#333}}
.st{{width:1080px;height:1920px;position:relative;overflow:hidden;color:#F8F5F0;font-family:Tajawal;margin-bottom:20px;direction:rtl}}
.pill{{position:absolute;top:64px;height:58px;display:flex;align-items:center;gap:12px;background:#102A43;border-radius:40px;padding:10px 28px;font-weight:700;z-index:5;white-space:nowrap;color:#F8F5F0}}
.name{{left:48px;font-size:30px}}.series{{right:48px;font-size:28px;padding-right:10px}}
.dot{{width:40px;height:40px;border-radius:50%;color:#102A43;display:flex;align-items:center;justify-content:center;font-family:Cairo;font-weight:800;font-size:28px;padding-bottom:4px}}
.box{{position:absolute;left:140px;width:700px;top:250px;text-align:center}}
.tag{{display:inline-block;padding:10px 36px;border-radius:30px;font-weight:700;font-size:42px;background:rgba(16,42,67,.9)}}
h1{{font-family:Cairo;font-weight:800;line-height:1.35}}
.zone{{position:absolute;left:140px;top:1000px;width:800px;height:500px;border-radius:40px;border:4px dashed rgba(248,245,240,.25)}}
.src{{position:absolute;left:140px;width:800px;bottom:300px;text-align:center;font-size:28px;color:rgba(248,245,240,.7)}}
'''
SER={'A':('م','ما وراء السبورة','#2CB1BC'),'C':('خ','خذوها مني!','#D9A441'),'D':('ح','حكاية من عُمان','#C9805F')}
def pills(s):
    l,n,c=SER[s];return f'<div class="pill name">أ. هيثم الجهوري</div><div class="pill series"><span class="dot" style="background:{c}">{l}</span>{n}</div>'
def omap(w,hl=None,fill='#24405e'):
    ps=''.join(f'<path d="{f["d"]}" fill="{"#C9805F" if f["ar"]==hl else fill}" stroke="#102A43" stroke-width="3"/>' for f in M['feats'])
    return f'<svg width="{w}" viewBox="0 0 {M["W"]} {M["H"]}">{ps}</svg>'
st=[]
# Sun 13
st.append(('d13s1',f'''<div class="st" id="d13s1" style="background:linear-gradient(180deg,#102A43,#1d4a5c)">{pills('A')}
<div class="box"><div style="font-size:44px;font-weight:500;margin-bottom:40px;line-height:1.5">قبل الاختبار بأيام…</div><div class="tag" style="border:3px solid #2CB1BC">صواب أم خطأ؟</div>
<h1 style="font-size:68px;margin-top:50px">مراجعة الدرس على أيام <span style="color:#2CB1BC">متباعدة</span> تُثبّته أكثر من مراجعته كله في ليلة واحدة</h1></div><div class="zone"></div></div>'''))
st.append(('d13s2',f'''<div class="st" id="d13s2" style="background:#0f2a2c">{pills('D')}
<div style="position:absolute;left:290px;top:330px;opacity:.35">{omap(500,fill='#2c6b6e')}</div>
<div class="box" style="top:300px"><div class="tag" style="border:3px solid #C9805F">رقم اليوم</div>
<h1 style="font-size:240px;color:#F7DC5C;margin-top:60px;line-height:1.1">{ar(3000)}</h1>
<h1 style="font-size:64px;margin-top:20px">فلج تقريبًا ما زالت تعمل في عُمان</h1>
<div style="font-size:44px;line-height:1.6;margin-top:40px;font-weight:500">وسجّلت اليونسكو خمسة منها في قائمة التراث العالمي عام {ar(2006)}</div></div>
<div class="src">المصدر: مركز التراث العالمي – اليونسكو</div></div>'''))
st.append(('d13s3',f'''<div class="st" id="d13s3" style="background:#102A43">{pills('D')}
<div style="position:absolute;left:240px;top:560px">{omap(600,fill='#C9805F')}</div>
<div class="box"><h1 style="font-size:84px">لم تكتب اسم<br>ولايتك بعد؟</h1></div>
<div class="box" style="top:1280px"><div style="font-size:46px;line-height:1.6;font-weight:700;background:rgba(16,42,67,.85);border-radius:30px;padding:24px">الجولة مفتوحة حتى<br><span style="color:#F7DC5C">الإثنين {ar(14)} ديسمبر، {ar('11:59')} مساءً</span><br>اكتبه في تعليقات منشور المسابقة</div></div></div>'''))
# Mon 14
st.append(('d14s1',f'''<div class="st" id="d14s1" style="background:linear-gradient(180deg,#1b1f3a,#102A43)">{pills('A')}
<div class="box"><div class="tag" style="border:3px solid #2CB1BC">تصويت</div>
<h1 style="font-size:84px;margin-top:60px">ليلة الاختبار…<br>ماذا تفعل عادة؟</h1>
<div style="font-size:46px;margin-top:40px;font-weight:500;line-height:1.5">اختر بصراحة</div></div><div class="zone"></div></div>'''))
st.append(('d14s2',f'''<div class="st" id="d14s2" style="background:#f3e6cf;color:#102A43">{pills('D')}
<div class="box" style="top:280px"><div class="tag" style="border:3px solid #C9805F;color:#F8F5F0">كلمة من التراث</div>
<h1 style="font-family:Ruqaa;font-size:220px;margin-top:40px;color:#8a4b2f">اللَّمَد</h1>
<svg width="420" height="300" viewBox="0 0 420 300" style="margin-top:10px"><line x1="300" y1="40" x2="300" y2="260" stroke="#102A43" stroke-width="16" stroke-linecap="round"/><path d="M300 260 L60 280" stroke="rgba(16,42,67,.35)" stroke-width="20" stroke-linecap="round"/><circle cx="380" cy="40" r="30" fill="#F7DC5C" stroke="#102A43" stroke-width="5"/><line x1="20" y1="262" x2="400" y2="262" stroke="#102A43" stroke-width="5"/></svg>
<div style="font-size:50px;line-height:1.6;margin-top:30px;font-weight:700">عمود يقيس به أهل الفلج الوقت بطول ظله نهارًا، لتوزيع حصص الماء بين المزارعين، وفي الليل يعتمدون على النجوم</div></div>
<div class="src" style="color:rgba(16,42,67,.7)">المصادر: جريدة عُمان، ملف ترشيح الأفلاج لليونسكو</div></div>'''))
st.append(('d14s3',f'''<div class="st" id="d14s3" style="background:#C9805F">{pills('D')}
<div class="box" style="top:330px"><h1 style="font-size:110px;color:#102A43">آخر يوم<br>للتصويت</h1>
<div style="font-size:56px;font-weight:700;margin-top:40px;line-height:1.5;color:#F8F5F0">تُغلق الجولة الليلة<br>الساعة {ar('11:59')} مساءً</div></div>
<div style="position:absolute;left:340px;top:980px">{omap(400,fill='#102A43')}</div>
<div class="box" style="top:1500px"><div style="font-size:44px;font-weight:700;color:#102A43">اكتب اسم ولايتك في تعليقات منشور المسابقة</div></div></div>'''))
# Tue 15
st.append(('d15s1',f'''<div class="st" id="d15s1" style="background:radial-gradient(circle at 50% 30%,#2a2a46,#0b0b16)">{pills('C')}
<div class="box"><div class="tag" style="border:3px solid #D9A441">من أنا؟</div>
<h1 style="font-size:62px;margin-top:50px;line-height:1.5">أصغر كواكب المجموعة الشمسية،<br>وأقربها إلى الشمس،<br>ودخل مداري مسبار في <span style="color:#D9A441">نوفمبر {ar(2026)}</span><br>بعد رحلة ثماني سنوات</h1></div><div class="zone"></div></div>'''))
st.append(('d15s2',f'''<div class="st" id="d15s2" style="background:#FBF8F1;color:#1d1d1f;background-image:radial-gradient(circle,#c9c3b6 2.2px,transparent 2.6px);background-size:44px 44px">{pills('A')}
<div class="box" style="top:300px"><div class="tag" style="border:3px solid #2CB1BC;color:#F8F5F0">نصيحة مذاكرة في ١٠ ثوانٍ</div>
<h1 style="font-family:Ruqaa;font-size:96px;margin-top:70px;line-height:1.9">أغلق الكتاب</h1>
<h1 style="font-family:Ruqaa;font-size:96px;line-height:1.9;color:#1B8791">اكتب ما تتذكّره</h1>
<h1 style="font-family:Ruqaa;font-size:96px;line-height:1.9">ثم صحّح</h1>
<div style="font-size:46px;margin-top:40px;font-weight:700;line-height:1.5">الاسترجاع أقوى من إعادة القراءة</div></div>
<div class="src" style="color:rgba(29,29,31,.6)">المصادر: Roediger وKarpicke (٢٠٠٦)؛ Carpenter وزملاؤه (٢٠٢٢)</div></div>'''))
st.append(('d15s3',f'''<div class="st" id="d15s3" style="background:#102A43">{pills('C')}
<div class="box" style="top:330px"><div class="tag" style="border:3px solid #D9A441">لغز الليلة</div>
<h1 style="font-size:70px;margin-top:60px;line-height:1.55">عدد موجب، إذا ضربته في نفسه ثم أضفت إليه العدد نفسه كان الناتج <span style="color:#D9A441">{ar(12)}</span></h1>
<h1 style="font-size:96px;margin-top:50px;color:#D9A441">ما العدد؟</h1>
<div style="font-size:42px;margin-top:60px;font-weight:500">الحل في ستوري صباح الغد</div></div></div>'''))
open('stories.html','w').write(f'<!doctype html><html lang="ar"><head><meta charset="utf-8"><style>{CSS}</style></head><body>'+'\n'.join(h for _,h in st)+'</body></html>')
print(','.join(i for i,_ in st))
