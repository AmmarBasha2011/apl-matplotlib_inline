"""مولّد تلقائياً — مكتبة matplotlib_inline لـ APL.

مكتبة matplotlib_inline للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية matplotlib_inline، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MATPLOTLIB_INLINE_FUNCS = {
    "ماتبلوتليب_ينلين_إعداد_بيل_افيلابل": "matplotlib_inline.config.pil_available",
    "ماتبلوتليب_ينلين_إعداد_ينلين_باكيند": "matplotlib_inline.config.InlineBackend",
    "ماتبلوتليب_ينلين_إعداد_ينلين_باكيند_إعداد": "matplotlib_inline.config.InlineBackendConfig",
    "ماتبلوتليب_ينلين_باكيند_ينلين_جديد_فيجور_ماناجير": "matplotlib_inline.backend_inline.new_figure_manager",
    "ماتبلوتليب_ينلين_باكيند_ينلين_جديد_فيجور_ماناجير_جيفين_فيجور": "matplotlib_inline.backend_inline.new_figure_manager_given_figure",
    "ماتبلوتليب_ينلين_باكيند_ينلين_شو": "matplotlib_inline.backend_inline.show",
    "ماتبلوتليب_ينلين_باكيند_ينلين_ضبط_ماتبلوتليب_أغلق": "matplotlib_inline.backend_inline.set_matplotlib_close",
    "ماتبلوتليب_ينلين_باكيند_ينلين_ضبط_ماتبلوتليب_فورماتس": "matplotlib_inline.backend_inline.set_matplotlib_formats",
    "ماتبلوتليب_ينلين_باكيند_ينلين_فلوش_فيجوريس": "matplotlib_inline.backend_inline.flush_figures",
    "ماتبلوتليب_ينلين_باكيند_ينلين_كونفيجور_ينلين_سوبورت": "matplotlib_inline.backend_inline.configure_inline_support",
}

MATPLOTLIB_INLINE_CONSTS = {
}

IMPORT_MODULES = ['matplotlib_inline', 'matplotlib_inline.backend_inline', 'matplotlib_inline.config']
IMPORT_CHECK = r"(?<![\w.])(?:matplotlib_inline)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MATPLOTLIB_INLINE_HELP = [
    "# matplotlib_inline - مكتبة matplotlib_inline للغة APL",
]

_MATPLOTLIB_INLINE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _matplotlib_inline_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MATPLOTLIB_INLINE_CONSTS:
        return MATPLOTLIB_INLINE_CONSTS[word]
    if word in MATPLOTLIB_INLINE_FUNCS:
        return MATPLOTLIB_INLINE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MATPLOTLIB_INLINE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MATPLOTLIB_INLINE_TOKEN.sub(_matplotlib_inline_replace, text)
