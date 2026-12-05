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
