# أسلوب «الكولاج الورقي» (الدليل 45-خ، اعتمده هيثم 2026-12-23)

أسلوب ثانٍ بجانب كولاج عبري (45-ت-٢)، لشرح «كيف يعمل الشيء». أول ريل به: «كيف يصبح جبلٌ في عُمان بطاريةً؟» (وادي ضيقة، 2026-12-23). لقطاته في `ref/hydro-collage-sheet.jpg`، والكبسولتان وبطاقة النهاية في `ref/capsules-and-endcard.jpg`.

## الملفات
- `paper_collage.py`: `torn_poly` (حواف ورق ممزق بـ clip-path)، `circ_poly` (دائرة ورقية)، `PC_CSS`، `pills_collage(series, color)` (الكبسولتان بنسخة الكولاج، المعرّفات pl وpr)، `endcard_collage(start, dur)` (بطاقة النهاية بنسخة الكولاج، المعرّفات endph وendnm وendhd).
- `assets/`: `pc_bg_teal.jpg` و`pc_bg_cream.jpg` (ورق الخلفية)، `pc_grain.jpg` (حبيبات overlay بشفافية 0.16)، `ropetile.png` (حبل يتكرر عموديًا).
- `build-hydro-collage-example.py`: بناء الريل كاملًا (مرجع تقني لا قالب): القصاصات `E()`، الدخول `rise/slidein/pop/fall`، الطفو `bob`، الدوران `spin`، الانتقال الدائري `wipe()`، الملصقات `card()` و`label()`، قطرة الماء SVG، المقياس، الحبل، المسطرة، الساعة، الأختام. يقرأ الأزمنة من words.json (تفريغ eleven_scribe_v1).
- `cutout-prompt.txt`: صيغة طلب القصاصات من ElevenLabs.

## القصاصات (ElevenLabs)
- `creative_generate_image` بـ `gpt-image-2.5-sunburst`، `background: transparent`، `quality: high`، `resolution 1K` (2K للعنصر العريض كالجبل)، بنسبة تناسب العنصر (3:2 أو 2:3 أو 1:1). الخلفيتان `9:16` `opaque` `medium`.
- أول السطر: «Subject: …» ثم نص `cutout-prompt.txt`. البطل الملون: «in color, with a vintage print texture … thin irregular white paper border».
- بعد التنزيل: قصّ الحواف الشفافة (`getbbox` على قناة ألفا) وسجّل المقاس، ثم افتح كل قصاصة بحجمها: المولّد قد يضيف شيئًا لم يُطلب (حصاة في الكف في أول تجربة؛ أُزيلت بنسخ نسيج الكف).
- أشياء وأماكن فقط؛ الإنسان من الخلف. لا وجه لشخص حقيقي.

## قواعد عرفناها في أول ريل
- `.box` محجوز في hflib؛ استعمل أسماء أخرى. اجعل `#pills` بـ z-index 25 و`#end` بـ 30، وإلا غطتهما الخلفية (z-index 1).
- «٤٫٢» بخط الرقعة يُقرأ خطأ؛ الأرقام العشرية بخط Cairo داخل الملصق.
- حركة العنصر لا تبدأ قبل انتهاء حركة دخوله (تعارض الحجر في أول نسخة).
- الرقم بعد العدّ يثبت ٢ ث على الأقل؛ أدخل وقفة قصيرة في الصوت (concat بصمت) عند معادلة أو رقم مهم بدل إعادة توليد الصوت.
