"""مولّد تلقائياً — مكتبة flake8_annotations_complexity لـ APL.

مكتبة flake8_annotations_complexity للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flake8_annotations_complexity، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLAKE8_ANNOTATIONS_COMPLEXITY_FUNCS = {
    "فلاك_8_انوتاتيونس_كومبليكسيتي_است_هيلبيرس_جلب_انوتاتيون_طول": "flake8_annotations_complexity.ast_helpers.get_annotation_len",
    "فلاك_8_انوتاتيونس_كومبليكسيتي_است_هيلبيرس_جلب_انوتاتيون_كومبليكسيتي": "flake8_annotations_complexity.ast_helpers.get_annotation_complexity",
    "فلاك_8_انوتاتيونس_كومبليكسيتي_است_هيلبيرس_فاليدات_انوتاتيونس_ين_است_نود": "flake8_annotations_complexity.ast_helpers.validate_annotations_in_ast_node",
    "فلاك_8_انوتاتيونس_كومبليكسيتي_تشيكير_انوتاتيونس_كومبليكسيتي_تشيكير": "flake8_annotations_complexity.checker.AnnotationsComplexityChecker",
    "فلاك_8_انوتاتيونس_كومبليكسيتي_تشيكير_انوتاتيونس_كومبليكسيتي_تشيكير_أضف_خيارات": "flake8_annotations_complexity.checker.AnnotationsComplexityChecker.add_options",
    "فلاك_8_انوتاتيونس_كومبليكسيتي_تشيكير_انوتاتيونس_كومبليكسيتي_تشيكير_بارس_خيارات": "flake8_annotations_complexity.checker.AnnotationsComplexityChecker.parse_options",
    "فلاك_8_انوتاتيونس_كومبليكسيتي_تشيكير_انوتاتيونس_كومبليكسيتي_تشيكير_شغّل": "flake8_annotations_complexity.checker.AnnotationsComplexityChecker.run",
}

FLAKE8_ANNOTATIONS_COMPLEXITY_CONSTS = {
}

IMPORT_MODULES = ['flake8_annotations_complexity', 'flake8_annotations_complexity.ast_helpers', 'flake8_annotations_complexity.checker']
IMPORT_CHECK = r"(?<![\w.])(?:flake8_annotations_complexity)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLAKE8_ANNOTATIONS_COMPLEXITY_HELP = [
    "# flake8_annotations_complexity - مكتبة flake8_annotations_complexity للغة APL",
]

_FLAKE8_ANNOTATIONS_COMPLEXITY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flake8_annotations_complexity_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLAKE8_ANNOTATIONS_COMPLEXITY_CONSTS:
        return FLAKE8_ANNOTATIONS_COMPLEXITY_CONSTS[word]
    if word in FLAKE8_ANNOTATIONS_COMPLEXITY_FUNCS:
        return FLAKE8_ANNOTATIONS_COMPLEXITY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLAKE8_ANNOTATIONS_COMPLEXITY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLAKE8_ANNOTATIONS_COMPLEXITY_TOKEN.sub(_flake8_annotations_complexity_replace, text)
