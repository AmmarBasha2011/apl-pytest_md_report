"""مولّد تلقائياً — مكتبة pytest_md_report لـ APL.

مكتبة pytest_md_report للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_md_report، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_MD_REPORT_FUNCS = {
    "مكتبة_بلوجين_بيتيست_ادوبتيون": "pytest_md_report.plugin.pytest_addoption",
    "مكتبة_بلوجين_بيتيست_كوليكتيون_موديفيتيمس": "pytest_md_report.plugin.pytest_collection_modifyitems",
    "مكتبة_بلوجين_بيتيست_ونكونفيجور": "pytest_md_report.plugin.pytest_unconfigure",
    "مكتبة_بلوجين_ريتريف_استثناء_اوتكوميس": "pytest_md_report.plugin.retrieve_exclude_outcomes",
    "مكتبة_بلوجين_ريتريف_اوتبوت_فيليباث": "pytest_md_report.plugin.retrieve_output_filepath",
    "مكتبة_بلوجين_ريتريف_تي": "pytest_md_report.plugin.retrieve_tee",
    "مكتبة_بلوجين_ريتريف_حالة_عدد_طبّق": "pytest_md_report.plugin.retrieve_stat_count_map",
    "مكتبة_بلوجين_ريتريف_دوراتيون_بريسيسيون": "pytest_md_report.plugin.retrieve_duration_precision",
    "مكتبة_بلوجين_ريتريف_ريبورت_ريسولتس_كولور": "pytest_md_report.plugin.retrieve_report_results_color",
    "مكتبة_بلوجين_ريتريف_ريبورت_زيروس": "pytest_md_report.plugin.retrieve_report_zeros",
    "مكتبة_بلوجين_ريتريف_ريبورت_مارجين": "pytest_md_report.plugin.retrieve_report_margin",
    "مكتبة_بلوجين_ريتريف_شو_دوراتيون": "pytest_md_report.plugin.retrieve_show_duration",
    "مكتبة_بلوجين_ريتريف_فيربوسيتي_ليفيل": "pytest_md_report.plugin.retrieve_verbosity_level",
    "مكتبة_بلوجين_ريتريف_كولور_بوليسي": "pytest_md_report.plugin.retrieve_color_policy",
    "مكتبة_بلوجين_ريتريف_مارك_كولس": "pytest_md_report.plugin.retrieve_mark_cols",
    "مكتبة_بلوجين_ريتريف_مد_فلافور": "pytest_md_report.plugin.retrieve_md_flavor",
    "مكتبة_بلوجين_زيرو_إلى_نولستر": "pytest_md_report.plugin.zero_to_nullstr",
    "مكتبة_بلوجين_ماك_مد_ريبورت": "pytest_md_report.plugin.make_md_report",
    "مكتبة_بلوجين_هل_ابلي_انسي_يسكاب_إلى_تيرم": "pytest_md_report.plugin.is_apply_ansi_escape_to_term",
    "مكتبة_بلوجين_هل_ابلي_انسي_يسكاب_إلى_ملف": "pytest_md_report.plugin.is_apply_ansi_escape_to_file",
    "مكتبة_بلوجين_هل_ماك_مد_ريبورت": "pytest_md_report.plugin.is_make_md_report",
    "مكتبة_بلوجين_يكستراكت_بيتيست_إحصاءات": "pytest_md_report.plugin.extract_pytest_stats",
    "مكتبة_بلوجين_يكستراكت_ملف_كولور_بوليسي": "pytest_md_report.plugin.extract_file_color_policy",
}

PYTEST_MD_REPORT_CONSTS = {
}

IMPORT_MODULES = ['pytest_md_report', 'pytest_md_report.plugin']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_md_report)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_MD_REPORT_HELP = [
    "# pytest_md_report - مكتبة pytest_md_report للغة APL",
]

_PYTEST_MD_REPORT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_md_report_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_MD_REPORT_CONSTS:
        return PYTEST_MD_REPORT_CONSTS[word]
    if word in PYTEST_MD_REPORT_FUNCS:
        return PYTEST_MD_REPORT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_MD_REPORT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_MD_REPORT_TOKEN.sub(_pytest_md_report_replace, text)
