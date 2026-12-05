"""مولّد تلقائياً — مكتبة icalevents لـ APL.

مكتبة icalevents للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية icalevents، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ICALEVENTS_FUNCS = {
    "يكاليفينتس_يكالبارسير_إنشاء_يفينت": "icalevents.icalparser.create_event",
    "يكاليفينتس_يكالبارسير_اتيندي": "icalevents.icalparser.Attendee",
    "يكاليفينتس_يكالبارسير_بارس_رول": "icalevents.icalparser.parse_rrule",
    "يكاليفينتس_يكالبارسير_بارس_يفينتس": "icalevents.icalparser.parse_events",
    "يكاليفينتس_يكالبارسير_جلب_تيميزون": "icalevents.icalparser.get_timezone",
    "يكاليفينتس_يكالبارسير_نو": "icalevents.icalparser.now",
    "يكاليفينتس_يكالبارسير_يفينت": "icalevents.icalparser.Event",
    "يكاليفينتس_يكالبارسير_يفينت_استيميزون": "icalevents.icalparser.Event.astimezone",
    "يكاليفينتس_يكالبارسير_يفينت_انسخ_إلى": "icalevents.icalparser.Event.copy_to",
    "يكاليفينتس_يكالبارسير_يفينت_وقت_يسار": "icalevents.icalparser.Event.time_left",
    "يكاليفينتس_يكالبارسير_يكستراكت_يكسداتيس": "icalevents.icalparser.extract_exdates",
    "يكاليفينتس_يكالبارسير_ينكود": "icalevents.icalparser.encode",
    "يكاليفينتس_يكالدونلود_I_كال_دونلود": "icalevents.icaldownload.ICalDownload",
    "يكاليفينتس_يكالدونلود_I_كال_دونلود_بيانات_فروم_ملف": "icalevents.icaldownload.ICalDownload.data_from_file",
    "يكاليفينتس_يكالدونلود_I_كال_دونلود_بيانات_فروم_نص": "icalevents.icaldownload.ICalDownload.data_from_string",
    "يكاليفينتس_يكالدونلود_I_كال_دونلود_بيانات_فروم_ورل": "icalevents.icaldownload.ICalDownload.data_from_url",
    "يكاليفينتس_يكالدونلود_I_كال_دونلود_ديكود": "icalevents.icaldownload.ICalDownload.decode",
    "يكاليفينتس_يكالدونلود_ابل_بيانات_فيكس": "icalevents.icaldownload.apple_data_fix",
    "يكاليفينتس_يكالدونلود_ابل_ورل_فيكس": "icalevents.icaldownload.apple_url_fix",
    "يكاليفينتس_يكاليفينتس_حدّث_يفينتس": "icalevents.icalevents.update_events",
    "يكاليفينتس_يكاليفينتس_ريكويست_بيانات": "icalevents.icalevents.request_data",
    "يكاليفينتس_يكاليفينتس_ريكويست_فينيشيد": "icalevents.icalevents.request_finished",
    "يكاليفينتس_يكاليفينتس_كل_دون": "icalevents.icalevents.all_done",
    "يكاليفينتس_يكاليفينتس_لاتيست_يفينتس": "icalevents.icalevents.latest_events",
    "يكاليفينتس_يكاليفينتس_يفينتس": "icalevents.icalevents.events",
    "يكاليفينتس_يكاليفينتس_يفينتس_اسينك": "icalevents.icalevents.events_async",
}

ICALEVENTS_CONSTS = {
}

IMPORT_MODULES = ['icalevents', 'icalevents.icaldownload', 'icalevents.icalevents', 'icalevents.icalparser']
IMPORT_CHECK = r"(?<![\w.])(?:icalevents)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ICALEVENTS_HELP = [
    "# icalevents - مكتبة icalevents للغة APL",
]

_ICALEVENTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _icalevents_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ICALEVENTS_CONSTS:
        return ICALEVENTS_CONSTS[word]
    if word in ICALEVENTS_FUNCS:
        return ICALEVENTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ICALEVENTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ICALEVENTS_TOKEN.sub(_icalevents_replace, text)
