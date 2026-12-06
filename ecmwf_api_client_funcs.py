"""مولّد تلقائياً — مكتبة ecmwf_api_client لـ APL.

مكتبة ecmwfapi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ecmwfapi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ECMWF_API_CLIENT_FUNCS = {
    "يكموفابي_ابي_API_استثناء": "ecmwfapi.api.APIException",
    "يكموفابي_ابي_API_ريكويست": "ecmwfapi.api.APIRequest",
    "يكموفابي_ابي_API_ريكويست_شو_معلومات": "ecmwfapi.api.APIRequest.show_info",
    "يكموفابي_ابي_API_ريكويست_يكسيكوت": "ecmwfapi.api.APIRequest.execute",
    "يكموفابي_ابي_API_مفتاح_فيتش_خطأ": "ecmwfapi.api.APIKeyFetchError",
    "يكموفابي_ابي_API_مفتاح_نوت_فاوند_خطأ": "ecmwfapi.api.APIKeyNotFoundError",
    "يكموفابي_ابي_ECMWF_بيانات_سيرفير": "ecmwfapi.api.ECMWFDataServer",
    "يكموفابي_ابي_ECMWF_بيانات_سيرفير_ريتريف": "ecmwfapi.api.ECMWFDataServer.retrieve",
    "يكموفابي_ابي_ECMWF_سيرفيك": "ecmwfapi.api.ECMWFService",
    "يكموفابي_ابي_ECMWF_سيرفيك_يكسيكوت": "ecmwfapi.api.ECMWFService.execute",
    "يكموفابي_ابي_إعادة_محاولة_خطأ": "ecmwfapi.api.RetryError",
    "يكموفابي_ابي_برينت_ويث_تيميستامب": "ecmwfapi.api.print_with_timestamp",
    "يكموفابي_ابي_جلب_ابي_ورل": "ecmwfapi.api.get_api_url",
    "يكموفابي_ابي_جلب_ابيكي_قيم": "ecmwfapi.api.get_apikey_values",
    "يكموفابي_ابي_جلب_ابيكي_قيم_فروم_ركفيل": "ecmwfapi.api.get_apikey_values_from_rcfile",
    "يكموفابي_ابي_جلب_ابيكي_قيم_فروم_ينفيرون": "ecmwfapi.api.get_apikey_values_from_environ",
    "يكموفابي_ابي_روبوست": "ecmwfapi.api.robust",
    "يكموفابي_ابي_كونيكتيون": "ecmwfapi.api.Connection",
    "يكموفابي_ابي_كونيكتيون_GET": "ecmwfapi.api.Connection.GET",
    "يكموفابي_ابي_كونيكتيون_POST": "ecmwfapi.api.Connection.POST",
    "يكموفابي_ابي_كونيكتيون_استدعاء": "ecmwfapi.api.Connection.call",
    "يكموفابي_ابي_كونيكتيون_انتظار": "ecmwfapi.api.Connection.wait",
    "يكموفابي_ابي_كونيكتيون_ريدي": "ecmwfapi.api.Connection.ready",
    "يكموفابي_ابي_كونيكتيون_سوبميت": "ecmwfapi.api.Connection.submit",
    "يكموفابي_ابي_كونيكتيون_كلينوب": "ecmwfapi.api.Connection.cleanup",
    "يكموفابي_ابي_كونيكتيون_نتيجة": "ecmwfapi.api.Connection.result",
    "يكموفابي_ابي_نو_سجل": "ecmwfapi.api.no_log",
    "يكموفابي_ابي_يجنور_303": "ecmwfapi.api.Ignore303",
    "يكموفابي_ابي_يجنور_303_ريديريكت_ريكويست": "ecmwfapi.api.Ignore303.redirect_request",
    "يكموفابي_ابي_يجنور_303_هتب_خطأ_303": "ecmwfapi.api.Ignore303.http_error_303",
}

ECMWF_API_CLIENT_CONSTS = {
    "يكموفابي_ابي_افتراضي_ركفيل_PATH": "ecmwfapi.api.DEFAULT_RCFILE_PATH",
    "يكموفابي_ابي_فيرسيون": "ecmwfapi.api.VERSION",
}

IMPORT_MODULES = ['ecmwfapi', 'ecmwfapi.api']
IMPORT_CHECK = r"(?<![\w.])(?:ecmwfapi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ECMWF_API_CLIENT_HELP = [
    "# ecmwf_api_client - مكتبة ecmwfapi للغة APL",
]

_ECMWF_API_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ecmwf_api_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ECMWF_API_CLIENT_CONSTS:
        return ECMWF_API_CLIENT_CONSTS[word]
    if word in ECMWF_API_CLIENT_FUNCS:
        return ECMWF_API_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ECMWF_API_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ECMWF_API_CLIENT_TOKEN.sub(_ecmwf_api_client_replace, text)
