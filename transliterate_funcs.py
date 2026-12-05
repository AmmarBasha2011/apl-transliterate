"""مولّد تلقائياً — مكتبة transliterate لـ APL.

مكتبة transliterate للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية transliterate، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TRANSLITERATE_FUNCS = {
    "ترانسليتيرات_أساس_ترانسليت_ريجيستري": "transliterate.base.TranslitRegistry",
    "ترانسليتيرات_أساس_ترانسليت_ريجيستري_جلب": "transliterate.base.TranslitRegistry.get",
    "ترانسليتيرات_أساس_ترانسليت_ريجيستري_ريجيستير": "transliterate.base.TranslitRegistry.register",
    "ترانسليتيرات_أساس_ترانسليت_ريجيستري_ونريجيستير": "transliterate.base.TranslitRegistry.unregister",
    "ترانسليتيرات_أساس_ترانسليت_لانجواج_باك": "transliterate.base.TranslitLanguagePack",
    "ترانسليتيرات_أساس_ترانسليت_لانجواج_باك_ترانسليت": "transliterate.base.TranslitLanguagePack.translit",
    "ترانسليتيرات_أساس_ترانسليت_لانجواج_باك_ديتيكت": "transliterate.base.TranslitLanguagePack.detect",
    "ترانسليتيرات_أساس_ترانسليت_لانجواج_باك_سوجيست": "transliterate.base.TranslitLanguagePack.suggest",
    "ترانسليتيرات_أساس_ترانسليت_لانجواج_باك_ماك_صارم": "transliterate.base.TranslitLanguagePack.make_strict",
    "ترانسليتيرات_أساس_ترانسليت_لانجواج_باك_يحتوي": "transliterate.base.TranslitLanguagePack.contains",
    "ترانسليتيرات_ديسكوفير_اوتوديسكوفير": "transliterate.discover.autodiscover",
    "ترانسليتيرات_ديكوراتورس_ترانسليتيرات_فونكتيون": "transliterate.decorators.TransliterateFunction",
    "ترانسليتيرات_ديكوراتورس_ترانسليتيرات_ميثود": "transliterate.decorators.TransliterateMethod",
    "ترانسليتيرات_كونتريب_ابس_ترانسليبسوم_ترانسليبسوم_جينيراتور": "transliterate.contrib.apps.translipsum.TranslipsumGenerator",
    "ترانسليتيرات_كونتريب_ابس_ترانسليبسوم_ترانسليبسوم_جينيراتور_جينيرات_باراجراف": "transliterate.contrib.apps.translipsum.TranslipsumGenerator.generate_paragraph",
    "ترانسليتيرات_كونتريب_ابس_ترانسليبسوم_ترانسليبسوم_جينيراتور_جينيرات_سينتينك": "transliterate.contrib.apps.translipsum.TranslipsumGenerator.generate_sentence",
    "ترانسليتيرات_كونتريب_ابس_ترانسليبسوم_وتيلس_جينيراتور": "transliterate.contrib.apps.translipsum.utils.Generator",
    "ترانسليتيرات_كونتريب_ابس_ترانسليبسوم_وتيلس_جينيراتور_جينيرات_باراجراف": "transliterate.contrib.apps.translipsum.utils.Generator.generate_paragraph",
    "ترانسليتيرات_كونتريب_ابس_ترانسليبسوم_وتيلس_جينيراتور_جينيرات_سينتينك": "transliterate.contrib.apps.translipsum.utils.Generator.generate_sentence",
    "ترانسليتيرات_كونتريب_ابس_ترانسليبسوم_وتيلس_جينيراتور_جينيرات_كلمة": "transliterate.contrib.apps.translipsum.utils.Generator.generate_word",
    "ترانسليتيرات_كونتريب_ابس_ترانسليبسوم_وتيلس_قسّم": "transliterate.contrib.apps.translipsum.utils.split",
    "ترانسليتيرات_كونتريب_ابس_ترانسليبسوم_وتيلس_قسّم_سينتينسيس": "transliterate.contrib.apps.translipsum.utils.split_sentences",
    "ترانسليتيرات_كونتريب_ابس_ترانسليبسوم_وتيلس_قسّم_كلمات": "transliterate.contrib.apps.translipsum.utils.split_words",
    "ترانسليتيرات_كونتريب_لانجواجيس_بج_ترانسليت_لانجواج_باك_بولجاريان_لانجواج_باك": "transliterate.contrib.languages.bg.translit_language_pack.BulgarianLanguagePack",
    "ترانسليتيرات_كونتريب_لانجواجيس_رو_ترانسليت_لانجواج_باك_روسيان_لانجواج_باك": "transliterate.contrib.languages.ru.translit_language_pack.RussianLanguagePack",
    "ترانسليتيرات_كونتريب_لانجواجيس_سر_ترانسليت_لانجواج_باك_سيربيان_لانجواج_باك": "transliterate.contrib.languages.sr.translit_language_pack.SerbianLanguagePack",
    "ترانسليتيرات_كونتريب_لانجواجيس_كا_ترانسليت_لانجواج_باك_جيورجيان_لانجواج_باك": "transliterate.contrib.languages.ka.translit_language_pack.GeorgianLanguagePack",
    "ترانسليتيرات_كونتريب_لانجواجيس_كا_ترانسليت_لانجواج_باك_جيورجيان_لانجواج_باك_ترانسليت": "transliterate.contrib.languages.ka.translit_language_pack.GeorgianLanguagePack.translit",
    "ترانسليتيرات_كونتريب_لانجواجيس_ل_1_ترانسليت_لانجواج_باك_لاتين_1_سوبليمينت_لانجواج_باك": "transliterate.contrib.languages.l1.translit_language_pack.Latin1SupplementLanguagePack",
    "ترانسليتيرات_كونتريب_لانجواجيس_مك_ترانسليت_لانجواج_باك_ماسيدونيان_لانجواج_باك": "transliterate.contrib.languages.mk.translit_language_pack.MacedonianLanguagePack",
    "ترانسليتيرات_كونتريب_لانجواجيس_من_ترانسليت_لانجواج_باك_مونجوليان_لانجواج_باك": "transliterate.contrib.languages.mn.translit_language_pack.MongolianLanguagePack",
    "ترانسليتيرات_كونتريب_لانجواجيس_هي_ترانسليت_لانجواج_باك_ارمينيان_لانجواج_باك": "transliterate.contrib.languages.hy.translit_language_pack.ArmenianLanguagePack",
    "ترانسليتيرات_كونتريب_لانجواجيس_هي_ترانسليت_لانجواج_باك_هيبريو_لانجواج_باك": "transliterate.contrib.languages.he.translit_language_pack.HebrewLanguagePack",
    "ترانسليتيرات_كونتريب_لانجواجيس_هي_ترانسليت_لانجواج_باك_هيندي_لانجواج_باك": "transliterate.contrib.languages.hi.translit_language_pack.HindiLanguagePack",
    "ترانسليتيرات_كونتريب_لانجواجيس_وك_ترانسليت_لانجواج_باك_وكرينيان_لانجواج_باك": "transliterate.contrib.languages.uk.translit_language_pack.UkrainianLanguagePack",
    "ترانسليتيرات_كونتريب_لانجواجيس_يل_ترانسليت_لانجواج_باك_جريك_لانجواج_باك": "transliterate.contrib.languages.el.translit_language_pack.GreekLanguagePack",
    "ترانسليتيرات_كونف_سيتينجس": "transliterate.conf.Settings",
    "ترانسليتيرات_كونف_سيتينجس_جلب": "transliterate.conf.Settings.get",
    "ترانسليتيرات_كونف_سيتينجس_ريسيت_إلى_ديفاولتس": "transliterate.conf.Settings.reset_to_defaults",
    "ترانسليتيرات_كونف_سيتينجس_ضبط": "transliterate.conf.Settings.set",
    "ترانسليتيرات_هيلبيرس_بروجيكت_دير": "transliterate.helpers.project_dir",
    "ترانسليتيرات_وتيلس_ترانسليت": "transliterate.utils.translit",
    "ترانسليتيرات_وتيلس_جلب_افيلابل_لانجواج_باكس": "transliterate.utils.get_available_language_packs",
    "ترانسليتيرات_وتيلس_جلب_افيلابل_لانجواج_كوديس": "transliterate.utils.get_available_language_codes",
    "ترانسليتيرات_وتيلس_جلب_ترانسليت_فونكتيون": "transliterate.utils.get_translit_function",
    "ترانسليتيرات_وتيلس_جلب_لانجواج_باك": "transliterate.utils.get_language_pack",
    "ترانسليتيرات_وتيلس_ديتيكت_لانجواج": "transliterate.utils.detect_language",
    "ترانسليتيرات_وتيلس_ستريب_أرقام": "transliterate.utils.strip_numbers",
    "ترانسليتيرات_وتيلس_سلوجيفي": "transliterate.utils.slugify",
    "ترانسليتيرات_وتيلس_سوجيست": "transliterate.utils.suggest",
    "ترانسليتيرات_وتيلس_يكستراكت_موست_كومون_كلمات": "transliterate.utils.extract_most_common_words",
    "ترانسليتيرات_وتيلس_ينسور_اوتوديسكوفير": "transliterate.utils.ensure_autodiscover",
    "ترانسليتيرات_يكسيبتيونس_لانجواج_باك_نوت_فاوند": "transliterate.exceptions.LanguagePackNotFound",
    "ترانسليتيرات_يكسيبتيونس_لانجواج_ديتيكتيون_خطأ": "transliterate.exceptions.LanguageDetectionError",
    "ترانسليتيرات_يكسيبتيونس_لانجواج_كود_خطأ": "transliterate.exceptions.LanguageCodeError",
    "ترانسليتيرات_يكسيبتيونس_يمبروبيرلي_كونفيجوريد": "transliterate.exceptions.ImproperlyConfigured",
    "ترانسليتيرات_يكسيبتيونس_ينفاليد_ريجيستري_عنصر_نوع": "transliterate.exceptions.InvalidRegistryItemType",
}

TRANSLITERATE_CONSTS = {
    "ترانسليتيرات_ديفاولتس_DEBUG": "transliterate.defaults.DEBUG",
    "ترانسليتيرات_ديفاولتس_لانجواج_PACK_مودول_NAME": "transliterate.defaults.LANGUAGE_PACK_MODULE_NAME",
    "ترانسليتيرات_ديفاولتس_لانجواج_ديتيكتيون_MAX_NUM_كيوردس": "transliterate.defaults.LANGUAGE_DETECTION_MAX_NUM_KEYWORDS",
    "ترانسليتيرات_كونتريب_ابس_ترانسليبسوم_PY3": "transliterate.contrib.apps.translipsum.PY3",
    "ترانسليتيرات_كونتريب_ابس_ترانسليبسوم_وتيلس_PY3": "transliterate.contrib.apps.translipsum.utils.PY3",
    "ترانسليتيرات_كونتريب_ابس_ترانسليبسوم_وتيلس_فاكتوري": "transliterate.contrib.apps.translipsum.utils.FACTORY",
    "ترانسليتيرات_هيلبيرس_PY32": "transliterate.helpers.PY32",
}

IMPORT_MODULES = ['transliterate', 'transliterate.base', 'transliterate.conf', 'transliterate.contrib.apps.translipsum', 'transliterate.contrib.apps.translipsum.utils', 'transliterate.contrib.languages.bg.translit_language_pack', 'transliterate.contrib.languages.el.translit_language_pack', 'transliterate.contrib.languages.he.translit_language_pack', 'transliterate.contrib.languages.hi.translit_language_pack', 'transliterate.contrib.languages.hy.translit_language_pack', 'transliterate.contrib.languages.ka.translit_language_pack', 'transliterate.contrib.languages.l1.translit_language_pack', 'transliterate.contrib.languages.mk.translit_language_pack', 'transliterate.contrib.languages.mn.translit_language_pack', 'transliterate.contrib.languages.ru.translit_language_pack', 'transliterate.contrib.languages.sr.translit_language_pack', 'transliterate.contrib.languages.uk.translit_language_pack', 'transliterate.decorators', 'transliterate.defaults', 'transliterate.discover', 'transliterate.exceptions', 'transliterate.helpers', 'transliterate.utils']
IMPORT_CHECK = r"(?<![\w.])(?:transliterate)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TRANSLITERATE_HELP = [
    "# transliterate - مكتبة transliterate للغة APL",
]

_TRANSLITERATE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _transliterate_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TRANSLITERATE_CONSTS:
        return TRANSLITERATE_CONSTS[word]
    if word in TRANSLITERATE_FUNCS:
        return TRANSLITERATE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TRANSLITERATE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TRANSLITERATE_TOKEN.sub(_transliterate_replace, text)
