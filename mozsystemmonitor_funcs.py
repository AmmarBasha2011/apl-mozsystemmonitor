"""مولّد تلقائياً — مكتبة mozsystemmonitor لـ APL.

مكتبة mozsystemmonitor للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mozsystemmonitor، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOZSYSTEMMONITOR_FUNCS = {
    "موزسيستيمونيتور_باسيمونيتور_أساس_ريساورك_مونيتور": "mozsystemmonitor.basemonitor.BaseResourceMonitor",
    "موزسيستيمونيتور_باسيمونيتور_أساس_ريساورك_مونيتور_أدنى_ميموري_افيلابل": "mozsystemmonitor.basemonitor.BaseResourceMonitor.min_memory_available",
    "موزسيستيمونيتور_باسيمونيتور_أساس_ريساورك_مونيتور_أقصى_ميموري_بيرسينت": "mozsystemmonitor.basemonitor.BaseResourceMonitor.max_memory_percent",
    "موزسيستيمونيتور_باسيمونيتور_أساس_ريساورك_مونيتور_إيقاف": "mozsystemmonitor.basemonitor.BaseResourceMonitor.stop",
    "موزسيستيمونيتور_باسيمونيتور_أساس_ريساورك_مونيتور_اجريجات_كبو_بيرسينت": "mozsystemmonitor.basemonitor.BaseResourceMonitor.aggregate_cpu_percent",
    "موزسيستيمونيتور_باسيمونيتور_أساس_ريساورك_مونيتور_اجريجات_كبو_تيميس": "mozsystemmonitor.basemonitor.BaseResourceMonitor.aggregate_cpu_times",
    "موزسيستيمونيتور_باسيمونيتور_أساس_ريساورك_مونيتور_اجريجات_يو": "mozsystemmonitor.basemonitor.BaseResourceMonitor.aggregate_io",
    "موزسيستيمونيتور_باسيمونيتور_أساس_ريساورك_مونيتور_اس_بروفيل": "mozsystemmonitor.basemonitor.BaseResourceMonitor.as_profile",
    "موزسيستيمونيتور_باسيمونيتور_أساس_ريساورك_مونيتور_اكسيبت_فوروارديد": "mozsystemmonitor.basemonitor.BaseResourceMonitor.accept_forwarded",
    "موزسيستيمونيتور_باسيمونيتور_أساس_ريساورك_مونيتور_بدء": "mozsystemmonitor.basemonitor.BaseResourceMonitor.start",
    "موزسيستيمونيتور_باسيمونيتور_أساس_ريساورك_مونيتور_بدء_ستريمينج": "mozsystemmonitor.basemonitor.BaseResourceMonitor.start_streaming",
    "موزسيستيمونيتور_باسيمونيتور_أساس_ريساورك_مونيتور_بداية_فاس": "mozsystemmonitor.basemonitor.BaseResourceMonitor.begin_phase",
    "موزسيستيمونيتور_باسيمونيتور_أساس_ريساورك_مونيتور_بداية_ماركير": "mozsystemmonitor.basemonitor.BaseResourceMonitor.begin_marker",
    "موزسيستيمونيتور_باسيمونيتور_أساس_ريساورك_مونيتور_بيتوين_يفينتس_وساج": "mozsystemmonitor.basemonitor.BaseResourceMonitor.between_events_usage",
    "موزسيستيمونيتور_باسيمونيتور_أساس_ريساورك_مونيتور_بيرفهيردير_بيانات": "mozsystemmonitor.basemonitor.BaseResourceMonitor.perfherder_data",
    "موزسيستيمونيتور_باسيمونيتور_أساس_ريساورك_مونيتور_جلب_مونوتونيك_وقت_فروم_بيانات": "mozsystemmonitor.basemonitor.BaseResourceMonitor.get_monotonic_time_from_data",
    "موزسيستيمونيتور_باسيمونيتور_أساس_ريساورك_مونيتور_ريكورد_ماركير": "mozsystemmonitor.basemonitor.BaseResourceMonitor.record_marker",
    "موزسيستيمونيتور_باسيمونيتور_أساس_ريساورك_مونيتور_ريكورد_يفينت": "mozsystemmonitor.basemonitor.BaseResourceMonitor.record_event",
    "موزسيستيمونيتور_باسيمونيتور_أساس_ريساورك_مونيتور_فاس": "mozsystemmonitor.basemonitor.BaseResourceMonitor.phase",
    "موزسيستيمونيتور_باسيمونيتور_أساس_ريساورك_مونيتور_فاس_وساج": "mozsystemmonitor.basemonitor.BaseResourceMonitor.phase_usage",
    "موزسيستيمونيتور_باسيمونيتور_أساس_ريساورك_مونيتور_فوروارد_بيرفهيردير": "mozsystemmonitor.basemonitor.BaseResourceMonitor.forward_perfherder",
    "موزسيستيمونيتور_باسيمونيتور_أساس_ريساورك_مونيتور_فوروارد_ماركير": "mozsystemmonitor.basemonitor.BaseResourceMonitor.forward_marker",
    "موزسيستيمونيتور_باسيمونيتور_أساس_ريساورك_مونيتور_فينيش_فاس": "mozsystemmonitor.basemonitor.BaseResourceMonitor.finish_phase",
    "موزسيستيمونيتور_باسيمونيتور_أساس_ريساورك_مونيتور_كونفيرت_إلى_مونوتونيك_وقت": "mozsystemmonitor.basemonitor.BaseResourceMonitor.convert_to_monotonic_time",
    "موزسيستيمونيتور_باسيمونيتور_أساس_ريساورك_مونيتور_مدى_وساج": "mozsystemmonitor.basemonitor.BaseResourceMonitor.range_usage",
    "موزسيستيمونيتور_باسيمونيتور_أساس_ريساورك_مونيتور_نهاية_ماركير": "mozsystemmonitor.basemonitor.BaseResourceMonitor.end_marker",
    "موزسيستيمونيتور_باسيمونيتور_بسوتيل_ستوب": "mozsystemmonitor.basemonitor.PsutilStub",
    "موزسيستيمونيتور_باسيمونيتور_بسوتيل_ستوب_ديسك_يو_كاونتيرس": "mozsystemmonitor.basemonitor.PsutilStub.disk_io_counters",
    "موزسيستيمونيتور_باسيمونيتور_بسوتيل_ستوب_سواب_ميموري": "mozsystemmonitor.basemonitor.PsutilStub.swap_memory",
    "موزسيستيمونيتور_باسيمونيتور_بسوتيل_ستوب_فيرتوال_ميموري": "mozsystemmonitor.basemonitor.PsutilStub.virtual_memory",
    "موزسيستيمونيتور_باسيمونيتور_بسوتيل_ستوب_كبو_بيرسينت": "mozsystemmonitor.basemonitor.PsutilStub.cpu_percent",
    "موزسيستيمونيتور_باسيمونيتور_بسوتيل_ستوب_كبو_تيميس": "mozsystemmonitor.basemonitor.PsutilStub.cpu_times",
    "موزسيستيمونيتور_باسيمونيتور_بسوتيل_ستوب_كبو_عدد": "mozsystemmonitor.basemonitor.PsutilStub.cpu_count",
    "موزسيستيمونيتور_باسيمونيتور_بسوتيل_ستوب_نيت_يو_كاونتيرس": "mozsystemmonitor.basemonitor.PsutilStub.net_io_counters",
    "موزسيستيمونيتور_باسيمونيتور_جلب_ديسك_يو_كاونتيرس": "mozsystemmonitor.basemonitor.get_disk_io_counters",
    "موزسيستيمونيتور_باسيمونيتور_جلب_نيتورك_يو_كاونتيرس": "mozsystemmonitor.basemonitor.get_network_io_counters",
    "موزسيستيمونيتور_باسيمونيتور_سيستيم_ريساورك_وساج": "mozsystemmonitor.basemonitor.SystemResourceUsage",
    "موزسيستيمونيتور_ريساورسيمونيتور_سيستيم_ريساورك_مونيتور": "mozsystemmonitor.resourcemonitor.SystemResourceMonitor",
    "موزسيستيمونيتور_ريساورسيمونيتور_سيستيم_ريساورك_مونيتور_اسان_خطأ": "mozsystemmonitor.resourcemonitor.SystemResourceMonitor.asan_error",
    "موزسيستيمونيتور_ريساورسيمونيتور_سيستيم_ريساورك_مونيتور_اسيرتيون_فيلور": "mozsystemmonitor.resourcemonitor.SystemResourceMonitor.assertion_failure",
    "موزسيستيمونيتور_ريساورسيمونيتور_سيستيم_ريساورك_مونيتور_بداية_تيست": "mozsystemmonitor.resourcemonitor.SystemResourceMonitor.begin_test",
    "موزسيستيمونيتور_ريساورسيمونيتور_سيستيم_ريساورك_مونيتور_تسان_خطأ": "mozsystemmonitor.resourcemonitor.SystemResourceMonitor.tsan_error",
    "موزسيستيمونيتور_ريساورسيمونيتور_سيستيم_ريساورك_مونيتور_تيست_ستاتوس": "mozsystemmonitor.resourcemonitor.SystemResourceMonitor.test_status",
    "موزسيستيمونيتور_ريساورسيمونيتور_سيستيم_ريساورك_مونيتور_كراش": "mozsystemmonitor.resourcemonitor.SystemResourceMonitor.crash",
    "موزسيستيمونيتور_ريساورسيمونيتور_سيستيم_ريساورك_مونيتور_لسان_سوماري": "mozsystemmonitor.resourcemonitor.SystemResourceMonitor.lsan_summary",
    "موزسيستيمونيتور_ريساورسيمونيتور_سيستيم_ريساورك_مونيتور_لسان_ليك": "mozsystemmonitor.resourcemonitor.SystemResourceMonitor.lsan_leak",
    "موزسيستيمونيتور_ريساورسيمونيتور_سيستيم_ريساورك_مونيتور_موزليك_إجمالي": "mozsystemmonitor.resourcemonitor.SystemResourceMonitor.mozleak_total",
    "موزسيستيمونيتور_ريساورسيمونيتور_سيستيم_ريساورك_مونيتور_موزليك_وبجيكت": "mozsystemmonitor.resourcemonitor.SystemResourceMonitor.mozleak_object",
    "موزسيستيمونيتور_ريساورسيمونيتور_سيستيم_ريساورك_مونيتور_نهاية_تيست": "mozsystemmonitor.resourcemonitor.SystemResourceMonitor.end_test",
    "موزسيستيمونيتور_ريساورسيمونيتور_سيستيم_ريساورك_مونيتور_وبسان_خطأ": "mozsystemmonitor.resourcemonitor.SystemResourceMonitor.ubsan_error",
}

MOZSYSTEMMONITOR_CONSTS = {
    "موزسيستيمونيتور_باسيمونيتور_أساس_ريساورك_مونيتور_OTHER_كاتيجوري": "mozsystemmonitor.basemonitor.BaseResourceMonitor.OTHER_CATEGORY",
    "موزسيستيمونيتور_باسيمونيتور_أساس_ريساورك_مونيتور_PHASE_كاتيجوري": "mozsystemmonitor.basemonitor.BaseResourceMonitor.PHASE_CATEGORY",
    "موزسيستيمونيتور_باسيمونيتور_أساس_ريساورك_مونيتور_TASK_كاتيجوري": "mozsystemmonitor.basemonitor.BaseResourceMonitor.TASK_CATEGORY",
    "موزسيستيمونيتور_باسيمونيتور_فوروارد_ENV": "mozsystemmonitor.basemonitor.FORWARD_ENV",
    "موزسيستيمونيتور_ريساورسيمونيتور_فوروارد_ENV": "mozsystemmonitor.resourcemonitor.FORWARD_ENV",
}

IMPORT_MODULES = ['mozsystemmonitor', 'mozsystemmonitor.basemonitor', 'mozsystemmonitor.resourcemonitor']
IMPORT_CHECK = r"(?<![\w.])(?:mozsystemmonitor)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOZSYSTEMMONITOR_HELP = [
    "# mozsystemmonitor - مكتبة mozsystemmonitor للغة APL",
]

_MOZSYSTEMMONITOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mozsystemmonitor_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOZSYSTEMMONITOR_CONSTS:
        return MOZSYSTEMMONITOR_CONSTS[word]
    if word in MOZSYSTEMMONITOR_FUNCS:
        return MOZSYSTEMMONITOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOZSYSTEMMONITOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOZSYSTEMMONITOR_TOKEN.sub(_mozsystemmonitor_replace, text)
