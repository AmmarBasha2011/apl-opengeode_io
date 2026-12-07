"""مولّد تلقائياً — مكتبة opengeode_io لـ APL.

مكتبة opengeode_io للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية opengeode_io، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPENGEODE_IO_FUNCS = {
    "وبينجيود_يو_وبينجيود_يو_بي_موديل_افتح_جيود_IO_موديل_ليبراري": "opengeode_io.opengeode_io_py_model.OpenGeodeIOModelLibrary",
    "وبينجيود_يو_وبينجيود_يو_بي_موديل_افتح_جيود_IO_موديل_ليبراري_ينيتياليز": "opengeode_io.opengeode_io_py_model.OpenGeodeIOModelLibrary.initialize",
    "وبينجيود_يو_وبينجيود_يو_بي_ميش_افتح_جيود_IO_ميش_ليبراري": "opengeode_io.opengeode_io_py_mesh.OpenGeodeIOMeshLibrary",
    "وبينجيود_يو_وبينجيود_يو_بي_ميش_افتح_جيود_IO_ميش_ليبراري_ينيتياليز": "opengeode_io.opengeode_io_py_mesh.OpenGeodeIOMeshLibrary.initialize",
    "وبينجيود_يو_وبينجيود_يو_بي_وقت_سيريس_افتح_جيود_IO_وقت_سيريس_ليبراري": "opengeode_io.opengeode_io_py_time_series.OpenGeodeIOTimeSeriesLibrary",
    "وبينجيود_يو_وبينجيود_يو_بي_وقت_سيريس_افتح_جيود_IO_وقت_سيريس_ليبراري_ينيتياليز": "opengeode_io.opengeode_io_py_time_series.OpenGeodeIOTimeSeriesLibrary.initialize",
    "وبينجيود_يو_وبينجيود_يو_بي_يماج_افتح_جيود_IO_يماج_ليبراري": "opengeode_io.opengeode_io_py_image.OpenGeodeIOImageLibrary",
    "وبينجيود_يو_وبينجيود_يو_بي_يماج_افتح_جيود_IO_يماج_ليبراري_ينيتياليز": "opengeode_io.opengeode_io_py_image.OpenGeodeIOImageLibrary.initialize",
}

OPENGEODE_IO_CONSTS = {
}

IMPORT_MODULES = ['opengeode_io', 'opengeode_io.opengeode_io_py_image', 'opengeode_io.opengeode_io_py_mesh', 'opengeode_io.opengeode_io_py_model', 'opengeode_io.opengeode_io_py_time_series']
IMPORT_CHECK = r"(?<![\w.])(?:opengeode_io)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPENGEODE_IO_HELP = [
    "# opengeode_io - مكتبة opengeode_io للغة APL",
]

_OPENGEODE_IO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _opengeode_io_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPENGEODE_IO_CONSTS:
        return OPENGEODE_IO_CONSTS[word]
    if word in OPENGEODE_IO_FUNCS:
        return OPENGEODE_IO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPENGEODE_IO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPENGEODE_IO_TOKEN.sub(_opengeode_io_replace, text)
