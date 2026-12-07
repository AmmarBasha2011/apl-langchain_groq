"""مولّد تلقائياً — مكتبة langchain_groq لـ APL.

مكتبة langchain_groq للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langchain_groq، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGCHAIN_GROQ_FUNCS = {
    "لانجتشين_جروق_تشات_موديلس_تشات_جروق": "langchain_groq.chat_models.ChatGroq",
    "لانجتشين_جروق_تشات_موديلس_تشات_جروق_بويلد_يكسترا": "langchain_groq.chat_models.ChatGroq.build_extra",
    "لانجتشين_جروق_تشات_موديلس_تشات_جروق_بيند_تولس": "langchain_groq.chat_models.ChatGroq.bind_tools",
    "لانجتشين_جروق_تشات_موديلس_تشات_جروق_فاليدات_ينفيرونمينت": "langchain_groq.chat_models.ChatGroq.validate_environment",
    "لانجتشين_جروق_تشات_موديلس_تشات_جروق_موديل_بوست_ينيت": "langchain_groq.chat_models.ChatGroq.model_post_init",
    "لانجتشين_جروق_تشات_موديلس_تشات_جروق_هل_لك_سيرياليزابل": "langchain_groq.chat_models.ChatGroq.is_lc_serializable",
    "لانجتشين_جروق_تشات_موديلس_تشات_جروق_ويث_ستروكتوريد_اوتبوت": "langchain_groq.chat_models.ChatGroq.with_structured_output",
    "لانجتشين_جروق_تشات_موديلس_جروق_كونتيكست_وفيرفلو_خطأ": "langchain_groq.chat_models.GroqContextOverflowError",
}

LANGCHAIN_GROQ_CONSTS = {
}

IMPORT_MODULES = ['langchain_groq', 'langchain_groq.chat_models']
IMPORT_CHECK = r"(?<![\w.])(?:langchain_groq)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGCHAIN_GROQ_HELP = [
    "# langchain_groq - مكتبة langchain_groq للغة APL",
]

_LANGCHAIN_GROQ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langchain_groq_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGCHAIN_GROQ_CONSTS:
        return LANGCHAIN_GROQ_CONSTS[word]
    if word in LANGCHAIN_GROQ_FUNCS:
        return LANGCHAIN_GROQ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGCHAIN_GROQ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGCHAIN_GROQ_TOKEN.sub(_langchain_groq_replace, text)
