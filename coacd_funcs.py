"""مولّد تلقائياً — مكتبة coacd لـ APL.

مكتبة coacd للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية coacd، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COACD_FUNCS = {
    "كوكد_شغّل_كوكد": "coacd.run_coacd",
    "كوكد_ضبط_سجل_ليفيل": "coacd.set_log_level",
    "كوكد_كو_ACD_ميش": "coacd.CoACD_Mesh",
    "كوكد_كو_ACD_ميش_اري": "coacd.CoACD_MeshArray",
    "كوكد_ميش": "coacd.Mesh",
}

COACD_CONSTS = {
}

IMPORT_MODULES = ['coacd']
IMPORT_CHECK = r"(?<![\w.])(?:coacd)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COACD_HELP = [
    "# coacd - مكتبة coacd للغة APL",
]

_COACD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _coacd_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COACD_CONSTS:
        return COACD_CONSTS[word]
    if word in COACD_FUNCS:
        return COACD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COACD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COACD_TOKEN.sub(_coacd_replace, text)
