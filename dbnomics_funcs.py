"""مولّد تلقائياً — مكتبة dbnomics لـ APL.

مكتبة dbnomics للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dbnomics، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DBNOMICS_FUNCS = {
    "دبنوميكس_تكرار_سيريس_ينفوس": "dbnomics.iter_series_infos",
    "دبنوميكس_تكرار_فيلتيريد_سيريس": "dbnomics.iter_filtered_series",
    "دبنوميكس_تو_كثير_سيريس": "dbnomics.TooManySeries",
    "دبنوميكس_جراوبير": "dbnomics.grouper",
    "دبنوميكس_سطّح_دبنوميكس_سيريس": "dbnomics.flatten_dbnomics_series",
    "دبنوميكس_سطّح_يديتور_سيريس": "dbnomics.flatten_editor_series",
    "دبنوميكس_صفّي_سيريس": "dbnomics.filter_series",
    "دبنوميكس_فيتش_خطأ": "dbnomics.FetchError",
    "دبنوميكس_فيتش_سيريس": "dbnomics.fetch_series",
    "دبنوميكس_فيتش_سيريس_باج": "dbnomics.fetch_series_page",
    "دبنوميكس_فيتش_سيريس_حسب_ابي_لينك": "dbnomics.fetch_series_by_api_link",
    "دبنوميكس_نورماليز_بيريود": "dbnomics.normalize_period",
    "دبنوميكس_نورماليز_قيمة": "dbnomics.normalize_value",
    "دبنوميكس_ويثاوت_مفاتيح": "dbnomics.without_keys",
}

DBNOMICS_CONSTS = {
}

IMPORT_MODULES = ['dbnomics']
IMPORT_CHECK = r"(?<![\w.])(?:dbnomics)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DBNOMICS_HELP = [
    "# dbnomics - مكتبة dbnomics للغة APL",
]

_DBNOMICS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dbnomics_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DBNOMICS_CONSTS:
        return DBNOMICS_CONSTS[word]
    if word in DBNOMICS_FUNCS:
        return DBNOMICS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DBNOMICS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DBNOMICS_TOKEN.sub(_dbnomics_replace, text)
