"""مولّد تلقائياً — مكتبة recordclass لـ APL.

مكتبة recordclass للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية recordclass، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RECORDCLASS_FUNCS = {
    "ريكوردكلاس_ادابتير_اس_داتاكلاس": "recordclass.adapter.as_dataclass",
    "ريكوردكلاس_ادابتير_اس_ريكورد": "recordclass.adapter.as_record",
    "ريكوردكلاس_اريكلاس_ماك_اريكلاس": "recordclass.arrayclass.make_arrayclass",
    "ريكوردكلاس_تولس_سقليت_داتاكلاس_رو_فاكتوري": "recordclass.tools.sqlite.dataclass_row_factory",
    "ريكوردكلاس_تولس_سقليت_ماك_رو_فاكتوري": "recordclass.tools.sqlite.make_row_factory",
    "ريكوردكلاس_تولس_كسف_داتاوبجيكت_جينيرال_ريدير": "recordclass.tools.csv_dataobject.GeneralReader",
    "ريكوردكلاس_تولس_كسف_داتاوبجيكت_جينيرال_وريتير": "recordclass.tools.csv_dataobject.GeneralWriter",
    "ريكوردكلاس_تولس_كسف_داتاوبجيكت_جينيرال_وريتير_وريتيرو": "recordclass.tools.csv_dataobject.GeneralWriter.writerow",
    "ريكوردكلاس_تولس_كسف_داتاوبجيكت_جينيرال_وريتير_وريتيروس": "recordclass.tools.csv_dataobject.GeneralWriter.writerows",
    "ريكوردكلاس_تولس_كسف_داتاوبجيكت_جينيرال_وريتير_وريتيهيدير": "recordclass.tools.csv_dataobject.GeneralWriter.writeheader",
    "ريكوردكلاس_تيبينج_ريكورد_كلاس": "recordclass.typing.RecordClass",
    "ريكوردكلاس_تيبينج_ريكوردكلاسميتا": "recordclass.typing.recordclassmeta",
    "ريكوردكلاس_داتاكلاس_اربط_داتاكلاسيس": "recordclass.dataclass.join_dataclasses",
    "ريكوردكلاس_داتاكلاس_داتاكلاس_ستوراج": "recordclass.dataclass.DataclassStorage",
    "ريكوردكلاس_داتاكلاس_داتاكلاس_ستوراج_امسح_ستوراج": "recordclass.dataclass.DataclassStorage.clear_storage",
    "ريكوردكلاس_داتاكلاس_داتاكلاس_ستوراج_ماك_داتاكلاس": "recordclass.dataclass.DataclassStorage.make_dataclass",
    "ريكوردكلاس_داتاكلاس_داتاكلاس_ستوراج_ماك_كلاس": "recordclass.dataclass.DataclassStorage.make_class",
    "ريكوردكلاس_داتاكلاس_ماك_داتاكلاس": "recordclass.dataclass.make_dataclass",
    "ريكوردكلاس_داتاكلاس_ماك_ستروكتكلاس": "recordclass.dataclass.make_structclass",
    "ريكوردكلاس_ديكتكلاس_ديكتكلاس_ستوراج": "recordclass.dictclass.DictclassStorage",
    "ريكوردكلاس_ديكتكلاس_ديكتكلاس_ستوراج_امسح_ستوراج": "recordclass.dictclass.DictclassStorage.clear_storage",
    "ريكوردكلاس_ديكتكلاس_ديكتكلاس_ستوراج_ماك_ديكتكلاس": "recordclass.dictclass.DictclassStorage.make_dictclass",
    "ريكوردكلاس_ديكتكلاس_ماك_ديكتكلاس": "recordclass.dictclass.make_dictclass",
    "ريكوردكلاس_وتيلس_بروسيس_فيلدس": "recordclass.utils.process_fields",
    "ريكوردكلاس_وتيلس_تشيك_اسم": "recordclass.utils.check_name",
    "ريكوردكلاس_وتيلس_رقم_من_داتيتيمس": "recordclass.utils.number_of_dataitems",
    "ريكوردكلاس_وتيلس_كوليكت_معلومات_فروم_باسيس": "recordclass.utils.collect_info_from_bases",
}

RECORDCLASS_CONSTS = {
}

IMPORT_MODULES = ['recordclass', 'recordclass.adapter', 'recordclass.arrayclass', 'recordclass.dataclass', 'recordclass.datatype', 'recordclass.dictclass', 'recordclass.recordclass', 'recordclass.tools.csv_dataobject', 'recordclass.tools.sqlite', 'recordclass.typing', 'recordclass.utils']
IMPORT_CHECK = r"(?<![\w.])(?:recordclass)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RECORDCLASS_HELP = [
    "# recordclass - مكتبة recordclass للغة APL",
]

_RECORDCLASS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _recordclass_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RECORDCLASS_CONSTS:
        return RECORDCLASS_CONSTS[word]
    if word in RECORDCLASS_FUNCS:
        return RECORDCLASS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RECORDCLASS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RECORDCLASS_TOKEN.sub(_recordclass_replace, text)
