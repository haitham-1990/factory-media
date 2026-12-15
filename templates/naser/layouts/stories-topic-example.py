import json,sys
S=sys.argv[1]; M=json.load(open(S+'/thu/map.json')); I=S+'/img'; F=S+'/z1/carousels'
SER={'A':('م','ما وراء السبورة','#2CB1BC'),'C':('خ','خذوها مني!','#D9A441'),'D':('ح','حكاية من عُمان','#C9805F')}
def pills(s):
    l,n,c=SER[s]; return f'<div class="pill n">أ. هيثم الجهوري</div><div class="pill s"><span class=d style="background:{c}">{l}</span>{n}</div>'
CSS=f'''@font-face{{font-family:Cairo;src:url({F}/Cairo.ttf);font-weight:200 1000}}@font-face{{font-family:Tajawal;src:url({F}/Tajawal-Bold.ttf);font-weight:700}}@font-face{{font-family:Tajawal;src:url({F}/Tajawal-Medium.ttf);font-weight:500}}@font-face{{font-family:Ruqaa;src:url({F}/ArefRuqaa-Bold.ttf);font-weight:700}}
*{{margin:0;box-sizing:border-box}}.st{{width:1080px;height:1920px;position:relative;overflow:hidden;direction:rtl;font-family:Cairo;margin-bottom:20px}}.st>*{{position:absolute}}
.pill{{top:64px;height:58px;display:flex;align-items:center;gap:12px;background:#102A43;border-radius:40px;padding:10px 28px;font:700 30px/1 Tajawal;color:#F8F5F0;z-index:30;box-shadow:0 6px 16px rgba(0,0,0,.25)}}.n{{left:48px}}.s{{right:48px;font-size:28px;padding-right:10px}}.d{{width:40px;height:40px;border-radius:50%;display:grid;place-items:center;font:800 24px/1 Cairo;color:#102A43}}
.full{{inset:0;width:100%;height:100%;object-fit:cover}}.src{{right:72px;left:72px;bottom:250px;font:500 34px/1.35 Tajawal;z-index:20}}
.torn{{background:#fbf8f1;padding:18px;box-shadow:0 26px 40px rgba(60,35,10,.42)}}.torn img{{width:100%;height:100%;object-fit:cover;display:block}}
.tape{{width:180px;height:52px;background:rgba(240,232,200,.88);box-shadow:0 2px 5px rgba(0,0,0,.18);z-index:9}}
.blk{{background:#1b1b1b;color:#fff;padding:2px 34px 18px;font-weight:900;line-height:1.35;box-shadow:0 14px 24px rgba(0,0,0,.3);z-index:12;white-space:nowrap}}
.hl{{background:linear-gradient(transparent 48%,#F2D04B 48%,#F2D04B 92%,transparent 92%);padding:0 10px}}
.note{{background:#FCE7A8;padding:34px 44px 44px;box-shadow:0 20px 30px rgba(60,35,10,.34);font:700 50px/1.45 Tajawal;color:#102A43;z-index:14}}
.topic{{z-index:20;font:700 40px/1 Tajawal;padding:16px 28px;border-radius:12px}}
'''
ink=lambda w,h,b,x,y,c='#E76F51',sw=14,z=15:f'<svg style="left:{x}px;top:{y}px;z-index:{z}" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><g fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{b}</g></svg>'
st=[]
def add(i,s,body,bg='#102A43'): st.append((i,f'<div class=st id={i} style="background:{bg}">{pills(s)}{body}</div>'))
paper=f'<img class=full src="{S}/thu/proj/assets/media/paper.jpg">'
# الأربعاء: الأبناء وروبوتات المحادثة (كولاج بالطبقات)
add('d16_1','A',paper+f'''<div class=topic style="right:72px;top:190px;background:#102A43;color:#fff">أبناؤنا وروبوت المحادثة</div>
<div class=torn style="left:90px;top:320px;width:860px;height:760px;transform:rotate(-2.5deg)"><img src="{I}/F_kids.jpg" style="object-position:50% 30%"></div><div class=tape style="left:420px;top:285px;transform:rotate(-5deg)"></div>
<div class=blk style="right:72px;top:990px;font-size:170px;background:#2CB1BC;color:#102A43;transform:rotate(-2deg)">٨ من كل ١٠</div>
<div style="right:72px;left:72px;top:1300px;font-size:64px;font-weight:800;line-height:1.35;color:#102A43">أطفال في بريطانيا يستخدمون<br>روبوتات المحادثة</div>
<div style="right:72px;left:72px;top:1495px;font:700 42px/1.4 Tajawal;color:#3A4F66">برنامج ذكاء اصطناعي يردّ على أسئلتك كأنه إنسان</div>
<div class=src style="color:#3A4F66;bottom:230px">المصدر: هيئة أوفكوم البريطانية، نوفمبر ٢٠٢٦</div>''')
add('d16_2','A',paper+f'''<div class=topic style="right:72px;top:190px;background:#102A43;color:#fff">أبناؤنا وروبوت المحادثة</div>
<div class=torn style="right:70px;top:310px;width:800px;height:640px;transform:rotate(2.5deg)"><img src="{I}/F_lap2.jpg" style="object-position:50% 35%"></div><div class=tape style="right:380px;top:275px;transform:rotate(4deg)"></div>
<div class=blk style="left:80px;top:860px;font-size:170px;transform:rotate(-3deg)">٤٨٪</div>
<div style="right:72px;left:72px;top:1130px;font-size:60px;font-weight:800;line-height:1.35;color:#102A43">من مستخدميه بين ٨ و١٧ عامًا<br><span class=hl>طلبوا منه نصيحة أو رفقة</span></div>
<div class=note style="right:90px;width:860px;top:1330px;transform:rotate(-1.2deg)">الليلة: اجلس بجانب ابنك، واطلب منه أن يريك آخر سؤال كتبه.</div>
<div class=src style="color:#3A4F66;bottom:220px">المصدر: هيئة أوفكوم البريطانية، نوفمبر ٢٠٢٦</div>''')
ps=''.join(f'<path d="{f["d"]}" fill="{"#C9805F" if k%2 else "#B5674F"}" stroke="#102A43" stroke-width="4"/>' for k,f in enumerate(M['feats']))
add('d16_3','D',f'''<svg style="left:150px;top:230px" width="800" height="940" viewBox="0 0 {M["W"]} {M["H"]}">{ps}<g fill="#F2D04B" stroke="#102A43" stroke-width="5">{"".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="15"/>' for x,y in M["pins"].values())}</g></svg>
<div class=topic style="right:72px;top:190px;background:#C9805F;color:#102A43">مسابقة الولايات</div>
<div style="right:72px;left:72px;top:1130px;font-size:150px;font-weight:900;color:#fff;line-height:1.2;text-shadow:0 8px 24px rgba(0,0,0,.5)">٢٥ ولاية<br><span style="color:#F2D04B">وفائزة واحدة</span></div>
<div class=blk style="right:72px;top:1530px;font-size:66px;background:#F8F5F0;color:#102A43">النتيجة غدًا ٧:٣٠ مساءً</div>''')
# الخميس: السيارة الكهربائية (إنفوجرافيك جريء)
add('d17_1','C',f'''<img class=full src="{I}/ev1.jpg" style="object-position:60% 50%"><div class=full style="background:linear-gradient(180deg,rgba(16,42,67,.5),rgba(16,42,67,0) 18%,rgba(16,42,67,0) 42%,rgba(16,42,67,.96) 68%)"></div>
<div class=topic style="right:72px;top:190px;background:#D9A441;color:#102A43">السيارة الكهربائية في عُمان</div>
<div style="right:72px;left:72px;top:930px;font-size:270px;font-weight:1000;line-height:1.1;color:#D9A441">+٩٠٠٠</div>
<div style="right:72px;left:72px;top:1250px;font-size:72px;font-weight:800;line-height:1.35;color:#fff">سيارة كهربائية في عُمان<br>منتصف عام ٢٠٢٦</div>
<div style="right:72px;left:72px;top:1465px;font:700 48px/1.4 Tajawal;color:#F8F5F0">كانت ٤٠٠٠ قبل عام ونصف</div>
<div class=src style="color:rgba(255,255,255,.85);bottom:280px">المصدر: مركز عُمان للوجستيات، يوليو ٢٠٢٦. الصورة: Precious Madubuike</div>''')
bars=[('٥٠','الشاحن العادي',50,'#F8F5F0'),('٩٠','الأسرع',90,'#2CB1BC'),('١٢٠','الأسرع جدًا',120,'#D9A441')]
bh=''.join(f'<div style="position:absolute;bottom:0;right:{60+k*310}px;width:250px;height:{v*5.2:.0f}px;background:{c};border-radius:22px 22px 0 0;text-align:center;font-weight:1000;font-size:120px;line-height:1;padding-top:34px;color:#102A43;box-shadow:0 18px 30px rgba(0,0,0,.3)">{n}</div>' for k,(n,l,v,c) in enumerate(bars))
add('d17_2','C',f'''<img class=full src="{I}/ev2.jpg" style="height:900px;object-position:50% 55%"><div style="left:0;right:0;top:0;height:900px;background:linear-gradient(180deg,rgba(16,42,67,.35),rgba(16,42,67,0) 30%,#102A43 100%)"></div>
<div class=topic style="right:72px;top:190px;background:#D9A441;color:#102A43">السيارة الكهربائية في عُمان</div>
<div style="left:0;right:0;top:560px;height:800px">{bh}</div>
<div style="right:60px;top:1385px;width:250px;text-align:center;font:700 38px/1.25 Tajawal;color:#fff">حتى ٩٠<br>كيلوواط</div><div style="right:370px;top:1385px;width:250px;text-align:center;font:700 38px/1.25 Tajawal;color:#fff">من ٩١<br>إلى ١٨٠</div><div style="right:680px;top:1385px;width:250px;text-align:center;font:700 38px/1.25 Tajawal;color:#fff">١٨١<br>فأكثر</div>
<div style="right:72px;left:72px;top:1500px;font-size:54px;font-weight:800;line-height:1.35;color:#D9A441">بيسة رسوم خدمة الشحن لكل كيلوواط ساعة، حسب قدرة الشاحن</div>
<div class=src style="color:rgba(255,255,255,.85);bottom:195px">المصدر: وزارة النقل والاتصالات، من أكتوبر ٢٠٢٦. الصورة: JUICE</div>''')
add('d17_3','C',f'''<img class=full src="{I}/F_mroad.jpg" style="object-position:50% 100%"><div class=full style="background:linear-gradient(180deg,rgba(16,42,67,.35),rgba(16,42,67,0) 22%,rgba(16,42,67,.1) 35%,rgba(16,42,67,.93) 62%)"></div>
<div class=topic style="right:72px;top:190px;background:#D9A441;color:#102A43">السيارة الكهربائية في عُمان</div>
<div style="right:72px;left:72px;top:860px;font-size:84px;font-weight:900;line-height:1.3;color:#fff">احسبها قبل أن تشحن</div>
<div style="right:72px;width:450px;top:1030px;background:#F8F5F0;border-radius:26px;padding:30px;text-align:center;color:#102A43;box-shadow:0 20px 30px rgba(0,0,0,.35)"><div style="font-size:120px;font-weight:1000;line-height:1.1">٢٫٥</div><div style="font:700 44px/1.35 Tajawal">ريال في الأبطأ</div></div>
<div style="left:72px;width:450px;top:1030px;background:#D9A441;border-radius:26px;padding:30px;text-align:center;color:#102A43;box-shadow:0 20px 30px rgba(0,0,0,.35)"><div style="font-size:120px;font-weight:1000;line-height:1.1">٦</div><div style="font:700 44px/1.35 Tajawal">ريالات في الأسرع</div></div>
<div style="right:72px;left:72px;top:1310px;font:700 50px/1.45 Tajawal;color:#fff">رسوم خدمة شحن ٥٠ كيلوواط ساعة. إن لم تكن مستعجلًا، فالشاحن الأبطأ أوفر.</div>
<div class=src style="color:rgba(255,255,255,.85);bottom:280px">حساب على رسوم أكتوبر ٢٠٢٦. الصورة تعبيرية: Pexels</div>''')
# الجمعة: العربية في هاتفك (طباعة كبيرة وحبر)
add('d18_1','C',f'''<img class=full src="{I}/F_cal1.jpg" style="object-position:60% 40%"><div class=full style="background:linear-gradient(180deg,rgba(27,20,12,.55),rgba(27,20,12,.05) 20%,rgba(27,20,12,.05) 42%,rgba(27,20,12,.93) 68%)"></div>
<div class=topic style="right:72px;top:190px;background:#F8F5F0;color:#1B1A17">العربية في هاتفك</div>
<div style="right:72px;left:40px;top:950px;font-size:205px;font-weight:1000;line-height:1.25;color:#F2D04B;white-space:nowrap">خوارزمية</div>
<div style="right:72px;left:72px;top:1250px;font-size:62px;font-weight:800;line-height:1.4;color:#fff">الكلمة التي ترتّب لك ما تراه في هاتفك جاءت من اسم الخوارزمي، عالم بغداد قبل ١٢ قرنًا</div>
<div class=src style="color:rgba(255,255,255,.85)">المصدر: الإذاعة الأمريكية NPR، يونيو ٢٠٢٦. الصورة: Pexels</div>''','#1b140c')
add('d18_2','C',f'''<img class=full src="{I}/F_dome.jpg" style="height:1150px;object-position:50% 30%"><div style="left:0;right:0;top:0;height:1150px;background:linear-gradient(180deg,rgba(27,20,12,.6),rgba(27,20,12,0) 22%,rgba(27,20,12,0) 60%,#F3E7CF 100%)"></div>
<div class=topic style="right:72px;top:190px;background:#1B1A17;color:#F2D04B">العربية في هاتفك</div>
<div style="right:72px;left:72px;top:1020px;font-size:250px;font-weight:1000;line-height:1.1;color:#1B1A17;white-space:nowrap">الجبر</div>
<div style="right:72px;left:72px;top:1310px;font-size:62px;font-weight:800;line-height:1.4;color:#1B1A17">في الإنجليزية <span class=hl dir=ltr>Algebra</span><br>والكلمة من عنوان كتاب الخوارزمي عن حل المعادلات</div>
<div class=src style="color:#4a3d28;bottom:230px">المصدر: جامعة ملبورن. الصورة: Pexels</div>''','#F3E7CF')
add('d18_3','C',f'''<img class=full src="{I}/pens.jpg" style="object-position:60% 50%"><div class=full style="background:linear-gradient(180deg,rgba(20,15,9,.3),rgba(20,15,9,0) 20%,rgba(20,15,9,.1) 36%,rgba(20,15,9,.9) 64%)"></div>
<div class=topic style="right:72px;top:190px;background:#F2D04B;color:#1B1A17">العربية في هاتفك</div>
<div style="right:72px;left:72px;top:870px;font-size:150px;font-weight:1000;line-height:1.2;color:#F2D04B">١٨ ديسمبر</div>
<div style="right:72px;left:72px;top:1070px;font-size:60px;font-weight:800;line-height:1.4;color:#fff">اليوم العالمي للغة العربية. في مثله من عام ١٩٧٣ صارت لغة رسمية في الأمم المتحدة</div>
<div class=note style="right:72px;left:72px;top:1370px;transform:rotate(-1deg);background:#F8F5F0">الليلة: أرسل رسالة واحدة كلها بالعربية الفصحى، بلا كلمة أجنبية.</div>
<div class=src style="color:rgba(255,255,255,.85);bottom:210px">المصدر: الأمم المتحدة. الصورة: Pexels</div>''','#140f09')
# السبت: بعد المذاكرة مباشرة (قلم فوق صورة)
add('d19_1','A',f'''<div class=full style="background:linear-gradient(180deg,#102A43 0 45%,#cfcac4 75%)"></div><img src="{I}/F_ip.jpg" style="left:0;top:640px;width:1080px;height:720px;object-fit:cover;object-position:78% 50%"><div style="left:0;right:0;top:638px;height:200px;background:linear-gradient(180deg,#102A43,rgba(16,42,67,0))"></div><div style="left:0;right:0;top:1180px;bottom:0;background:linear-gradient(180deg,rgba(16,42,67,0),#102A43 24%)"></div>
<div class=topic style="right:72px;top:190px;background:#2CB1BC;color:#102A43">بعد المذاكرة مباشرة</div>
<div style="right:72px;left:72px;top:330px;font-size:124px;font-weight:1000;line-height:1.3;color:#fff;white-space:nowrap">أغلق الكتاب<br><span style="color:#FFE7A3;font-size:116px">ولا تفتح هاتفك</span></div>
{ink(560,420,'<path d="M40 40 C 190 130, 380 270, 520 380"/><path d="M520 40 C 380 150, 180 280, 40 380"/>',280,800,sw=20)}
<div style="right:72px;left:72px;top:1380px;font-size:62px;font-weight:800;line-height:1.4;color:#fff">دقائق من الهدوء بعد الدرس<br>تساعد الدماغ على تثبيته</div>
<div class=src style="color:rgba(255,255,255,.88);bottom:230px">المصدر: تحليل ٥١ دراسة، Psychonomic Bulletin & Review، ٢٠٢٦. الصورة: Pexels</div>''','#102A43')
add('d19_2','A',f'''<img class=full src="{I}/chair.jpg"><div class=full style="background:linear-gradient(180deg,rgba(30,18,6,.5),rgba(30,18,6,0) 22%,rgba(30,18,6,0) 45%,rgba(30,18,6,.92) 70%)"></div>
<div class=topic style="right:72px;top:190px;background:#2CB1BC;color:#102A43">بعد المذاكرة مباشرة</div>
<div style="right:72px;left:72px;top:960px;font-size:200px;white-space:nowrap;font-weight:1000;line-height:1.2;color:#FFE7A3">٥١ دراسة</div>
<div style="right:72px;left:72px;top:1270px;font-size:62px;font-weight:800;line-height:1.4;color:#fff">من ارتاح بهدوء بعد التعلّم تذكّر أكثر ممن انتقل مباشرة إلى مهمة أخرى</div>
<div class=src style="color:rgba(255,255,255,.88);bottom:250px">والأثر عند الشباب أصغر منه عند الكبار. المصدر: Psychonomic Bulletin & Review، ٢٠٢٦. الصورة: Elliot Gouy</div>''','#1e1206')
add('d19_3','A',f'''<img class=full src="{I}/sunfl.jpg"><div class=full style="background:linear-gradient(180deg,rgba(10,20,20,.35),rgba(10,20,20,0) 25%,rgba(10,20,20,.25))"></div>
<div class=topic style="right:72px;top:190px;background:#2CB1BC;color:#102A43">بعد المذاكرة مباشرة</div>
<div class=note style="right:90px;left:90px;top:640px;background:#FBF8F1;transform:rotate(-1.2deg);padding:60px 64px 70px"><div style="font:900 92px/1.3 Cairo">جرّبها الليلة</div>
<div style="font:700 58px/1.4 Tajawal;margin-top:30px;border-top:4px dashed #b9c4cc;padding-top:34px">١. أغلق الكتاب.</div><div style="font:700 58px/1.4 Tajawal;margin-top:26px">٢. ضع الهاتف في غرفة أخرى.</div><div style="font:700 58px/1.4 Tajawal;margin-top:26px">٣. اجلس بهدوء بضع دقائق.</div><div style="font:700 58px/1.4 Tajawal;margin-top:26px">٤. ثم اكتب ما تتذكره.</div></div><div class=tape style="left:450px;top:610px;transform:rotate(-4deg)"></div>
<div class=src style="color:#fff;bottom:270px">المصدر: Psychonomic Bulletin & Review، ٢٠٢٦. الصورة: Mustafa Emad</div>''','#0c2626')
open(S+'/st/s.html','w').write(f'<html><head><meta charset=utf8><style>{CSS}</style></head><body>'+''.join(h for _,h in st)+'</body></html>')
print(','.join(i for i,_ in st))
