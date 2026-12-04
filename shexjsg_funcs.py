"""مولّد تلقائياً — مكتبة shexjsg لـ APL.

مكتبة ShExJSG للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ShExJSG، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SHEXJSG_FUNCS = {
    "ش_يكس_JSG_ستشيما_ويث_كونتيكست_ستشيما": "ShExJSG.SchemaWithContext.Schema",
    "ش_يكس_JSG_ش_يكس_J_BNODE": "ShExJSG.ShExJ.BNODE",
    "ش_يكس_JSG_ش_يكس_J_HEX": "ShExJSG.ShExJ.HEX",
    "ش_يكس_JSG_ش_يكس_J_PN_CHARS": "ShExJSG.ShExJ.PN_CHARS",
    "ش_يكس_JSG_ش_يكس_J_PN_CHARS_BASE": "ShExJSG.ShExJ.PN_CHARS_BASE",
    "ش_يكس_JSG_ش_يكس_J_PN_CHARS_U": "ShExJSG.ShExJ.PN_CHARS_U",
    "ش_يكس_JSG_ش_يكس_J_PN_بريفيكس": "ShExJSG.ShExJ.PN_PREFIX",
    "ش_يكس_JSG_ش_يكس_J_UCHAR": "ShExJSG.ShExJ.UCHAR",
    "ش_يكس_JSG_ش_يكس_J_انوتاتيون": "ShExJSG.ShExJ.Annotation",
    "ش_يكس_JSG_ش_يكس_J_تريبل_كونسترينت": "ShExJSG.ShExJ.TripleConstraint",
    "ش_يكس_JSG_ش_يكس_J_ستشيما": "ShExJSG.ShExJ.Schema",
    "ش_يكس_JSG_ش_يكس_J_سيم_اكت": "ShExJSG.ShExJ.SemAct",
    "ش_يكس_JSG_ش_يكس_J_شاب": "ShExJSG.ShExJ.Shape",
    "ش_يكس_JSG_ش_يكس_J_شاب_اند": "ShExJSG.ShExJ.ShapeAnd",
    "ش_يكس_JSG_ش_يكس_J_شاب_ديكل": "ShExJSG.ShExJ.ShapeDecl",
    "ش_يكس_JSG_ش_يكس_J_شاب_نوت": "ShExJSG.ShExJ.ShapeNot",
    "ش_يكس_JSG_ش_يكس_J_شاب_ور": "ShExJSG.ShExJ.ShapeOr",
    "ش_يكس_JSG_ش_يكس_J_شاب_يكستيرنال": "ShExJSG.ShExJ.ShapeExternal",
    "ش_يكس_JSG_ش_يكس_J_كس_فاسيت": "ShExJSG.ShExJ.xsFacet",
    "ش_يكس_JSG_ش_يكس_J_كس_فاسيت_1": "ShExJSG.ShExJ.xsFacet_1_",
    "ش_يكس_JSG_ش_يكس_J_كس_فاسيت_2": "ShExJSG.ShExJ.xsFacet_2_",
    "ش_يكس_JSG_ش_يكس_J_لانجتاج": "ShExJSG.ShExJ.LANGTAG",
    "ش_يكس_JSG_ش_يكس_J_لانجواج": "ShExJSG.ShExJ.Language",
    "ش_يكس_JSG_ش_يكس_J_لانجواج_ستيم": "ShExJSG.ShExJ.LanguageStem",
    "ش_يكس_JSG_ش_يكس_J_لانجواج_ستيم_مدى": "ShExJSG.ShExJ.LanguageStemRange",
    "ش_يكس_JSG_ش_يكس_J_ليتيرال_ستيم": "ShExJSG.ShExJ.LiteralStem",
    "ش_يكس_JSG_ش_يكس_J_ليتيرال_ستيم_مدى": "ShExJSG.ShExJ.LiteralStemRange",
    "ش_يكس_JSG_ش_يكس_J_نص_فاسيت": "ShExJSG.ShExJ.stringFacet",
    "ش_يكس_JSG_ش_يكس_J_نص_فاسيت_1": "ShExJSG.ShExJ.stringFacet_1_",
    "ش_يكس_JSG_ش_يكس_J_نص_فاسيت_2": "ShExJSG.ShExJ.stringFacet_2_",
    "ش_يكس_JSG_ش_يكس_J_نود_كونسترينت": "ShExJSG.ShExJ.NodeConstraint",
    "ش_يكس_JSG_ش_يكس_J_نوميريك_فاسيت": "ShExJSG.ShExJ.numericFacet",
    "ش_يكس_JSG_ش_يكس_J_واحد_من": "ShExJSG.ShExJ.OneOf",
    "ش_يكس_JSG_ش_يكس_J_وبجيكت_ليتيرال": "ShExJSG.ShExJ.ObjectLiteral",
    "ش_يكس_JSG_ش_يكس_J_ويلدكارد": "ShExJSG.ShExJ.Wildcard",
    "ش_يكس_JSG_ش_يكس_J_يتش_من": "ShExJSG.ShExJ.EachOf",
    "ش_يكس_JSG_ش_يكس_J_يري_ستيم": "ShExJSG.ShExJ.IriStem",
    "ش_يكس_JSG_ش_يكس_J_يري_ستيم_مدى": "ShExJSG.ShExJ.IriStemRange",
    "ش_يكس_JSG_ش_يكس_J_يريريف": "ShExJSG.ShExJ.IRIREF",
    "ش_يكس_JSG_ش_يكس_J_ينير_كونتيكست": "ShExJSG.ShExJ.InnerContext",
}

SHEXJSG_CONSTS = {
}

IMPORT_MODULES = ['ShExJSG', 'ShExJSG.SchemaWithContext', 'ShExJSG.ShExC', 'ShExJSG.ShExJ']
IMPORT_CHECK = r"(?<![\w.])(?:ShExJSG)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SHEXJSG_HELP = [
    "# shexjsg - مكتبة ShExJSG للغة APL",
]

_SHEXJSG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _shexjsg_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SHEXJSG_CONSTS:
        return SHEXJSG_CONSTS[word]
    if word in SHEXJSG_FUNCS:
        return SHEXJSG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SHEXJSG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SHEXJSG_TOKEN.sub(_shexjsg_replace, text)
