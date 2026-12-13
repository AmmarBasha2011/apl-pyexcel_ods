"""مولّد تلقائياً — مكتبة pyexcel_ods لـ APL.

مكتبة pyexcel_ods للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyexcel_ods، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYEXCEL_ODS_FUNCS = {
    "بيكسيل_ودس_جلب_بيانات": "pyexcel_ods.get_data",
    "بيكسيل_ودس_ساف_بيانات": "pyexcel_ods.save_data",
    "بيكسيل_ودس_ودسر_ODS_بوك": "pyexcel_ods.odsr.ODSBook",
    "بيكسيل_ودس_ودسر_ODS_بوك_أغلق": "pyexcel_ods.odsr.ODSBook.close",
    "بيكسيل_ودس_ودسر_ODS_بوك_اقرأ_شيت": "pyexcel_ods.odsr.ODSBook.read_sheet",
    "بيكسيل_ودس_ودسر_ODS_بوك_ين_كونتينت": "pyexcel_ods.odsr.ODSBookInContent",
    "بيكسيل_ودس_ودسر_ODS_شيت": "pyexcel_ods.odsr.ODSSheet",
    "بيكسيل_ودس_ودسر_ODS_شيت_رو_مكرر": "pyexcel_ods.odsr.ODSSheet.row_iterator",
    "بيكسيل_ودس_ودسر_ODS_شيت_كولومن_مكرر": "pyexcel_ods.odsr.ODSSheet.column_iterator",
    "بيكسيل_ودس_ودسو_ODS_شيت_وريتير": "pyexcel_ods.odsw.ODSSheetWriter",
    "بيكسيل_ودس_ودسو_ODS_شيت_وريتير_أغلق": "pyexcel_ods.odsw.ODSSheetWriter.close",
    "بيكسيل_ودس_ودسو_ODS_شيت_وريتير_اكتب_رو": "pyexcel_ods.odsw.ODSSheetWriter.write_row",
    "بيكسيل_ودس_ودسو_ODS_شيت_وريتير_اكتب_سيل": "pyexcel_ods.odsw.ODSSheetWriter.write_cell",
    "بيكسيل_ودس_ودسو_ODS_وريتير": "pyexcel_ods.odsw.ODSWriter",
    "بيكسيل_ودس_ودسو_ODS_وريتير_أغلق": "pyexcel_ods.odsw.ODSWriter.close",
    "بيكسيل_ودس_ودسو_ODS_وريتير_إنشاء_شيت": "pyexcel_ods.odsw.ODSWriter.create_sheet",
}

PYEXCEL_ODS_CONSTS = {
    "بيكسيل_ودس_ودسر_وفيسينس": "pyexcel_ods.odsr.OFFICENS",
    "بيكسيل_ودس_ودسو_وفيسينس": "pyexcel_ods.odsw.OFFICENS",
}

IMPORT_MODULES = ['pyexcel_ods', 'pyexcel_ods.odsr', 'pyexcel_ods.odsw']
IMPORT_CHECK = r"(?<![\w.])(?:pyexcel_ods)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYEXCEL_ODS_HELP = [
    "# pyexcel_ods - مكتبة pyexcel_ods للغة APL",
]

_PYEXCEL_ODS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyexcel_ods_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYEXCEL_ODS_CONSTS:
        return PYEXCEL_ODS_CONSTS[word]
    if word in PYEXCEL_ODS_FUNCS:
        return PYEXCEL_ODS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYEXCEL_ODS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYEXCEL_ODS_TOKEN.sub(_pyexcel_ods_replace, text)
