"""مولّد تلقائياً — مكتبة antithesis لـ APL.

مكتبة antithesis للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية antithesis، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ANTITHESIS_FUNCS = {
    "انتيثيسيس_اسيرتيونس_اسيرت_راو": "antithesis.assertions.assert_raw",
    "انتيثيسيس_اسيرتيونس_دائماً": "antithesis.assertions.always",
    "انتيثيسيس_اسيرتيونس_دائماً_جريتير_ثان": "antithesis.assertions.always_greater_than",
    "انتيثيسيس_اسيرتيونس_دائماً_جريتير_ثان_ور_يكوال_إلى": "antithesis.assertions.always_greater_than_or_equal_to",
    "انتيثيسيس_اسيرتيونس_دائماً_سوم": "antithesis.assertions.always_some",
    "انتيثيسيس_اسيرتيونس_دائماً_ليس_ثان": "antithesis.assertions.always_less_than",
    "انتيثيسيس_اسيرتيونس_دائماً_ليس_ثان_ور_يكوال_إلى": "antithesis.assertions.always_less_than_or_equal_to",
    "انتيثيسيس_اسيرتيونس_دائماً_ور_ونريتشابل": "antithesis.assertions.always_or_unreachable",
    "انتيثيسيس_اسيرتيونس_ريتشابل": "antithesis.assertions.reachable",
    "انتيثيسيس_اسيرتيونس_سوميتيميس": "antithesis.assertions.sometimes",
    "انتيثيسيس_اسيرتيونس_سوميتيميس_جريتير_ثان": "antithesis.assertions.sometimes_greater_than",
    "انتيثيسيس_اسيرتيونس_سوميتيميس_جريتير_ثان_ور_يكوال_إلى": "antithesis.assertions.sometimes_greater_than_or_equal_to",
    "انتيثيسيس_اسيرتيونس_سوميتيميس_كل": "antithesis.assertions.sometimes_all",
    "انتيثيسيس_اسيرتيونس_سوميتيميس_ليس_ثان": "antithesis.assertions.sometimes_less_than",
    "انتيثيسيس_اسيرتيونس_سوميتيميس_ليس_ثان_ور_يكوال_إلى": "antithesis.assertions.sometimes_less_than_or_equal_to",
    "انتيثيسيس_اسيرتيونس_ونريتشابل": "antithesis.assertions.unreachable",
    "انتيثيسيس_عشوائي_انتيثيسيس_عشوائي": "antithesis.random.AntithesisRandom",
    "انتيثيسيس_عشوائي_انتيثيسيس_عشوائي_جيتراندبيتس": "antithesis.random.AntithesisRandom.getrandbits",
    "انتيثيسيس_عشوائي_انتيثيسيس_عشوائي_جيتستات": "antithesis.random.AntithesisRandom.getstate",
    "انتيثيسيس_عشوائي_انتيثيسيس_عشوائي_سيتستات": "antithesis.random.AntithesisRandom.setstate",
    "انتيثيسيس_عشوائي_انتيثيسيس_عشوائي_عشوائي": "antithesis.random.AntithesisRandom.random",
    "انتيثيسيس_عشوائي_جلب_عشوائي": "antithesis.random.get_random",
    "انتيثيسيس_عشوائي_عشوائي_تشويك": "antithesis.random.random_choice",
    "انتيثيسيس_كاتالوج_اسيرتيونس": "antithesis.catalog.assertions",
    "انتيثيسيس_كاتالوج_اكتب": "antithesis.catalog.write",
    "انتيثيسيس_كاتالوج_حمّل": "antithesis.catalog.load",
    "انتيثيسيس_كاتالوج_ريجيستير": "antithesis.catalog.register",
    "انتيثيسيس_ليفيسيكل_سيتوب_كومبليت": "antithesis.lifecycle.setup_complete",
    "انتيثيسيس_ليفيسيكل_سيند_يفينت": "antithesis.lifecycle.send_event",
}

ANTITHESIS_CONSTS = {
    "انتيثيسيس_اسيرتيونس_اسيرتيون_كاتالوج_ENV_VAR": "antithesis.assertions.ASSERTION_CATALOG_ENV_VAR",
    "انتيثيسيس_اسيرتيونس_اسيرتيون_كاتالوج_NAME": "antithesis.assertions.ASSERTION_CATALOG_NAME",
    "انتيثيسيس_اسيرتيونس_بولين": "antithesis.assertions.BOOLEAN",
    "انتيثيسيس_اسيرتيونس_نوميريك": "antithesis.assertions.NUMERIC",
    "انتيثيسيس_كاتالوج_اسيرتيون_كاتالوج_ENV_VAR": "antithesis.catalog.ASSERTION_CATALOG_ENV_VAR",
    "انتيثيسيس_كاتالوج_اسيرتيون_كاتالوج_NAME": "antithesis.catalog.ASSERTION_CATALOG_NAME",
    "انتيثيسيس_كاتالوج_نوميريك": "antithesis.catalog.NUMERIC",
}

IMPORT_MODULES = ['antithesis', 'antithesis.assertions', 'antithesis.catalog', 'antithesis.lifecycle', 'antithesis.random']
IMPORT_CHECK = r"(?<![\w.])(?:antithesis)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ANTITHESIS_HELP = [
    "# antithesis - مكتبة antithesis للغة APL",
]

_ANTITHESIS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _antithesis_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ANTITHESIS_CONSTS:
        return ANTITHESIS_CONSTS[word]
    if word in ANTITHESIS_FUNCS:
        return ANTITHESIS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ANTITHESIS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ANTITHESIS_TOKEN.sub(_antithesis_replace, text)
