Last updated: 2026-12-05

# مكتبة icalevents للغة APL

مكتبة icalevents للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `icalevents`.

## التثبيت

```
عمار مكتبة تحميل icalevents
```

أو من داخل مشروعك:

```apl
استورد icalevents
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `icalevents`، فلازم تكون متسطبة:

```
pip install icalevents
```

## الكلمات اللي بتضيفها

**26 عنصراً عربياً** (الدوال: 26، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يكاليفينتس_يكالبارسير_إنشاء_يفينت` | `icalevents.icalparser.create_event` | دالة |
| `يكاليفينتس_يكالبارسير_اتيندي` | `icalevents.icalparser.Attendee` | دالة |
| `يكاليفينتس_يكالبارسير_بارس_رول` | `icalevents.icalparser.parse_rrule` | دالة |
| `يكاليفينتس_يكالبارسير_بارس_يفينتس` | `icalevents.icalparser.parse_events` | دالة |
| `يكاليفينتس_يكالبارسير_جلب_تيميزون` | `icalevents.icalparser.get_timezone` | دالة |
| `يكاليفينتس_يكالبارسير_نو` | `icalevents.icalparser.now` | دالة |
| `يكاليفينتس_يكالبارسير_يفينت` | `icalevents.icalparser.Event` | دالة |
| `يكاليفينتس_يكالبارسير_يفينت_استيميزون` | `icalevents.icalparser.Event.astimezone` | دالة |
| `يكاليفينتس_يكالبارسير_يفينت_انسخ_إلى` | `icalevents.icalparser.Event.copy_to` | دالة |
| `يكاليفينتس_يكالبارسير_يفينت_وقت_يسار` | `icalevents.icalparser.Event.time_left` | دالة |
| `يكاليفينتس_يكالبارسير_يكستراكت_يكسداتيس` | `icalevents.icalparser.extract_exdates` | دالة |
| `يكاليفينتس_يكالبارسير_ينكود` | `icalevents.icalparser.encode` | دالة |
| `يكاليفينتس_يكالدونلود_I_كال_دونلود` | `icalevents.icaldownload.ICalDownload` | دالة |
| `يكاليفينتس_يكالدونلود_I_كال_دونلود_بيانات_فروم_ملف` | `icalevents.icaldownload.ICalDownload.data_from_file` | دالة |
| `يكاليفينتس_يكالدونلود_I_كال_دونلود_بيانات_فروم_نص` | `icalevents.icaldownload.ICalDownload.data_from_string` | دالة |
| `يكاليفينتس_يكالدونلود_I_كال_دونلود_بيانات_فروم_ورل` | `icalevents.icaldownload.ICalDownload.data_from_url` | دالة |
| `يكاليفينتس_يكالدونلود_I_كال_دونلود_ديكود` | `icalevents.icaldownload.ICalDownload.decode` | دالة |
| `يكاليفينتس_يكالدونلود_ابل_بيانات_فيكس` | `icalevents.icaldownload.apple_data_fix` | دالة |
| `يكاليفينتس_يكالدونلود_ابل_ورل_فيكس` | `icalevents.icaldownload.apple_url_fix` | دالة |
| `يكاليفينتس_يكاليفينتس_حدّث_يفينتس` | `icalevents.icalevents.update_events` | دالة |
| `يكاليفينتس_يكاليفينتس_ريكويست_بيانات` | `icalevents.icalevents.request_data` | دالة |
| `يكاليفينتس_يكاليفينتس_ريكويست_فينيشيد` | `icalevents.icalevents.request_finished` | دالة |
| `يكاليفينتس_يكاليفينتس_كل_دون` | `icalevents.icalevents.all_done` | دالة |
| `يكاليفينتس_يكاليفينتس_لاتيست_يفينتس` | `icalevents.icalevents.latest_events` | دالة |
| `يكاليفينتس_يكاليفينتس_يفينتس` | `icalevents.icalevents.events` | دالة |
| `يكاليفينتس_يكاليفينتس_يفينتس_اسينك` | `icalevents.icalevents.events_async` | دالة |
