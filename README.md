# AURUM AI V1.0
ارفع الملفات مباشرة إلى جذر المستودع، ثم Settings > Pages > Deploy from a branch > main > /root > Save.
واجهة عربية تعليمية. الشارت الخارجي مستقل عن المحرك. استورد CSV بترتيب زمني تصاعدي وتوقيت ISO 8601، للشموع المغلقة فقط. اختر الفريم المطابق للملف. المحرك يستخدم EMA20/50 وكسر نطاق 20 شمعة وFVG مبسط وATR للوقف. لا يتضمن ICT كاملاً أو أخباراً أو تنبيهات خلفية أو ذكاء اصطناعياً مدرباً أو اختباراً تاريخياً آلياً. حد 10 إشارات لكل يوم UTC محلي في المتصفح وليس حد خادم. السجل لا يقيس النتائج بعد. لا تستخدم الإشارات كتوصيات حقيقية قبل الاختبار. لا تضع مفاتيح API سرية في المستودع العام.

## V2 — اختبار محرك متعدد الفريمات
ارفع الملفات العادية إلى جذر المستودع. أنشئ `.github/workflows/analyze.yml` في GitHub إذا لم يرفع مدير الملفات المجلد المخفي. شغّل AURUM AI Analysis V2 من Actions يدوياً. المفتاح محفوظ في TWELVE_DATA_API_KEY. السجلات العامة لا تعرض الأسعار أو الإشارات المشتقة منها. لا يوجد تشغيل دوري أو نشر نتائج المزود قبل التحقق من الترخيص. المحرك قواعد متوسطات واختراق وFVG مبسط وليس ICT كاملاً أو نموذج AI. لا يوجد اختبار تاريخي أو حد يومي مطبق بعد. الواجهة تحتفظ باستيراد CSV المحلي.

## V3
استبدل ملف .github/workflows/analyze.yml الموجود بمحتوى النسخة الجديدة يدوياً. الجدولة كل 15 دقيقة من الاثنين إلى الجمعة UTC، خمس طلبات في التشغيل، نحو 480 طلباً في اليوم المجدول دون التشغيل اليدوي. قد تتأخر الجدولة أو تتوقف بسبب حدود الخدمة. لا يتم نشر نتائج المزود أو تخزينها. الحد المحلي 10 إشارات لكل يوم UTC في المتصفح فقط، وليس حد خادم. لا يوجد تقييم آلي للصفقات أو تنبيهات أو ذكاء اصطناعي مدرب.

## V5 local lab
12 simplified rules, CSV or synthetic data. Server workflow remains V3; no live signals, backtest or ML. Seven selectable timeframes are analyzed individually, not synchronized.

V6: 25 simplified technical rules; local backtest for each and original ensemble, next-bar open, 2R target, stop-first ambiguity, spread cost, max 10 entries per UTC day per run. Open positions excluded from closed results. No live connection, no volume, no true Elliott/Wyckoff/Harmonic, no combined timeframes. Existing server workflow unchanged. Synthetic data is not evidence of profitability.

V7: local CSV multi-timeframe comparison, five heuristic rule families, trend confirmation, corrected Donchian lookback. Agreement is not probability. Provider workflow unchanged; no public provider output or live execution. Upload index.html, v6.js, v7.js to repository root. Existing files remain. News filter not implemented.
