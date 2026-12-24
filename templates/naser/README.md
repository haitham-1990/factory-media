# أداة بناء فيديوهات ناصر (HyperFrames)

قالب ثابت يُعاد استخدامه لتوفير الاستهلاك (قرار هيثم 2026-12-05): غيّر النص والأصول والتوقيت فقط.

## التجهيز (مرة لكل تشغيل)
1. انسخ هذا المجلد إلى مجلد العمل: `hfb.py` بجانبه مجلدان:
   - `w/` : `cd w && npm i @fontsource/cairo @fontsource/tajawal`
   - `tpl/` : فكّ `templates/قالب-الفيديو-2.zip` (يحتوي assets/gsap.min.js وassets/portrait.jpg وhyperframes.json وmeta.json وpackage.json)
2. انسخ مثال السلسلة إلى مجلد اليوم (مثلًا `sun/build.py`) وعدّل: النص، كلمات التوقيت (من التفريغ)، الأصول، المشاهد.
3. `python3 build.py` ثم `npx hyperframes check --json` ثم snapshots ثم رندر واحد `render --sdr --quiet -o`.

## المحتوى
- `hfb.py`: الصنف Video (prep_video/prep_img، window بانتقالات fade|drop|slide|iris|star|glow|cut، sfx، subtitles، endcard، write) ومساعدات clean_words وapply_subs وgroup.
- `build-A-example.py`: حلقة A (السبورة) — أنماط التعلّم م1ح2.
- `build-C-example.py`: حلقة C (العلم كضوء) — ED138.

## فهارس الوسائط (لا تُقرأ كاملة أبدًا)
- `media-index.tsv`: مقاطع وصور Pexels من المكتبتين (c = ما وراء السبورة، g = العامة). ابحث بـ grep فقط، مثل:
  `grep -i -E "chalk|classroom" media-index.tsv | awk -F'\t' '$4=="عمودي"' | head -15`
- `sfx-index.tsv`: مؤثرات Mixkit حسب الفئة (bell, chime, click, clock, erase, magic, notification, paper, pencil, pop, sea, shimmer, sparkle, tape, transition, whoosh, wind, writing):
  `grep -P "^whoosh\t" sfx-index.tsv | head -10`
- تحديث `media-index.tsv`: يوم السبت فقط، من جداول Drive (download_file_content إلى ملف ثم نفس الأعمدة)، وسجّل المستخدم في العمود الأخير.

## الكاروسيل والستوري (بدل Canva)
- `carousel-example.html` (شرائح 1080×1350 + ستوري) و`stories-example.html` (ستوري 1080×1920 بأسلوبي «صح ولا خطأ» و«لغز من أنا؟»): انسخ وغيّر النص والصورة (img/) فقط. الخطوط من `../w/node_modules/@fontsource`.
- `shot.js`: لقطة Playwright لعنصر بالمعرّف: `node shot.js /abs/path/file.html outDir id1,id2` (PNG لكل معرّف، ثم حوّل إلى JPG بـ ffmpeg).

## صور مفتوحة الحقوق (Openverse: Flickr وويكيميديا والمتاحف)
- `python3 openverse.py search "nizwa fort" 8` ← المعرّف والرخصة والمقاس والمصدر والعنوان والمصوّر (cc0 وpdm وby فقط).
- `python3 openverse.py get <id> out.jpg` ← ينزّل الصورة (ويكيميديا بمصغّر 1920 أو 1280) ويطبع JSON فيه سطر `credit` للنسب.
- ابحث بالإنجليزية غالبًا (nizwa fort، muttrah souq، bahla، dhofar khareef). حد الطلبات المجاني: لا تتجاوز 15 طلبًا في التشغيل؛ السكربت ينتظر تلقائيًا عند 429.
- تحقّق بصريًا: لا وجوه أشخاص بارزة، لا شعارات، لا نص أجنبي مشوّش؛ واحتشام اللقطة.
- مؤثرات صوتية: `python3 openverse.py asearch "chalk writing" 8` ثم `python3 openverse.py aget <id> out.mp3`. مؤثرات فقط (Freesound)، والموسيقى مستبعدة تلقائيًا. التنزيل يحتاج أن يكون cdn.freesound.org مسموحًا في إعدادات الشبكة؛ إن رُفض فاستخدم Mixkit (sfx-index.tsv).

## الكولاج (قرار هيثم 2026-12-05 — يُستخدم في كل السلاسل)
- `collage.py`: paper (خلفية ورق)، sticker (قص من السماء + حافة بيضاء)، torn (شريط بحواف ممزقة)، mask (ملصق بقناع).
- `collage.css`: الملصق، الشريط، الشريط اللاصق، الملصق الأسود، تظليل القلم الأصفر، ورقة التعليق، نقاط الطباعة، وحركات GSAP المقترحة.
- `collage-example.html` ومعاينته `img/collage-example-preview.jpg` (قلعة جبرين، حكاية من عُمان).
- `collage-motion-example.html`: مشهد كولاج متحرك جاهز لـ HyperFrames (7.5 ث): كشف الشريط، الشريط اللاصق، سقوط الملصق، رسم الدائرة والسهم، دخول العنوان وتظليله، وعمق بالطبقات، مع مؤثرات Freesound (slap/tape/marker). انسخه داخل مشروع الفيديو وغيّر الصور والنصوص والتوقيت حسب الصوت.

## إضافات 2026-12-12 (ناصر)
- `hfb.py`: `Video.pills_from(2.0)` يخفي الكبسولتين وسطر الموسم أول ثانيتين ثم يظهرها (قرار الإيقاع، الدليل 28-د). الكبسولتان في القالب عند top 64.
- `style_notes.py` + `build-A-notes-example.py`: أسلوب «صفحة ملاحظات مرسومة» (27-ج-3): صفحة منقطة طويلة مقسومة مناطق كل 1700 بكسل والكاميرا تنزل بينها، كتابة يدوية Aref Ruqaa تُكشف من اليمين، ماركر أصفر، صور ومقاطع ملصقة بشريط. الخط اليدوي يحتاج `npm i @fontsource/aref-ruqaa` في w/. تنبيه: كلمة «الاختبار» بخط الرقعة تبدو كأن تحت الألف همزة؛ اكتبها بخط Cairo.
- `build-C-cartoon-example.py`: «كولاج كرتوني» بافتتاحية نص متحرك (27-ج-6 و9): ورق كريمي، كواكب ملصقات دائرية بحافة بيضاء، كبسولات ملونة (مرّر w لعرض ثابت حتى لا يفيض النص)، رسوم SVG مسطحة (مسبار، قفل).
- `carousel-journalism-example.py`: كاروسيل «الصحافة المرئية» لـ D (خلفية سوداء، تظليل أصفر، وسوم مصادر، خريطة عُمان من contest/map.json مع دبوس مدينة).
- `stories-2026-example.py`: الستوريات الثلاث اليومية (القسم 30-أ): منطقة الملصق فارغة بين y 1000–1500، بوستر العصر، تذكير المسابقة واللغز. لون نص الكبسولة يُحدد صراحة (#F8F5F0) حتى لا يرث لون الشريحة.
- `collage-layers/`: قالب الكولاج بالطبقات (القسم 33).
- ملاحظة شبكة: صور Flickr عبر openverse.py تُرفض غالبًا (403)، وstatic.metricool.com محجوب؛ صور NASA Goddard وويكيميديا تعمل.

## إضافات 2026-12-15 (ناصر)
- `carousels/`: قوالب الكاروسيل التسعة (الدليل 35). shot.py يعمل بمتصفح Playwright المثبّت. اكتب الأرقام في DATA هندية مباشرة لأن بعض التخطيطات لا تمررها على ar().
- `video-styles/`: مشاهد الأساليب الستة (الدليل 36).
- `style_doodle.py` + `build-A-doodle-example.py`: أسلوب «رسم بالقلم فوق لقطات حقيقية» لفيديو كامل (clip، ink، txt مع fit يصغّر السطر حتى يدخل العرض). اضبط CAIRO_TTF على carousels/Cairo.ttf. التشغيل: `python3 build.py <مجلد العمل>`.
- `contest/build-contest-round2-example.py`: فيديو الخميس (كشف الفائز، الترتيب، القواعد، الموعد) بأزمنة مكتوبة مباشرة من words.json. غيّر الفائز والأصوات والتاريخ وصورة الولاية.
- `hfb.group2`: تقسيم الترجمة على الجمل (لا كلمة وحيدة ولا عبارة مقطوعة). استخدمه مكان group.
- `layouts/`: ستوري موضوع اليوم (كولاج، إنفوجرافيك، طباعة كبيرة، قلم فوق صورة)، والغلافان، وتخطيط «pic» لقالب C3.
- `ai-tells-ar.txt`: قائمة بصمات الكتابة الآلية للفحص (grep -F -f).
- تنبيه الصور: افتح كل لقطة بحجمها الكامل قبل الرندر. وُجدت اليوم علامات محمية وأغلفة كتب لا تظهر في المصغّرات.

## إضافات 2026-12-23 (ناصر)
- `paper-collage/`: أسلوب «الكولاج الورقي» (الدليل 45-خ): قصاصات بالأبيض والأسود على ورق تيل وكريمي، اللون للبطل، انتقالات دائرية، ملصقات ورق ممزق، والكبسولتان وبطاقة النهاية بنسخة الكولاج. اقرأ README داخله.

## إضافات 2026-12-24 (ناصر)
- `paper-collage/engine/`: محرّك «الكولاج الورقي المتحرك»، أسلوب كل المحتوى بقرار هيثم (الدليل 45-ض). يحل محل HyperFrames للفيديو، عدا نسخة الخريطة. اقرأ README داخله أولًا.
