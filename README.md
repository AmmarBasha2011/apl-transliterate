Last updated: 2026-12-05

# مكتبة transliterate للغة APL

مكتبة transliterate للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `transliterate`.

## التثبيت

```
عمار مكتبة تحميل transliterate
```

أو من داخل مشروعك:

```apl
استورد transliterate
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `transliterate`، فلازم تكون متسطبة:

```
pip install transliterate
```

## الكلمات اللي بتضيفها

**64 عنصراً عربياً** (الدوال: 57، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ترانسليتيرات_أساس_ترانسليت_ريجيستري` | `transliterate.base.TranslitRegistry` | دالة |
| `ترانسليتيرات_أساس_ترانسليت_ريجيستري_جلب` | `transliterate.base.TranslitRegistry.get` | دالة |
| `ترانسليتيرات_أساس_ترانسليت_ريجيستري_ريجيستير` | `transliterate.base.TranslitRegistry.register` | دالة |
| `ترانسليتيرات_أساس_ترانسليت_ريجيستري_ونريجيستير` | `transliterate.base.TranslitRegistry.unregister` | دالة |
| `ترانسليتيرات_أساس_ترانسليت_لانجواج_باك` | `transliterate.base.TranslitLanguagePack` | دالة |
| `ترانسليتيرات_أساس_ترانسليت_لانجواج_باك_ترانسليت` | `transliterate.base.TranslitLanguagePack.translit` | دالة |
| `ترانسليتيرات_أساس_ترانسليت_لانجواج_باك_ديتيكت` | `transliterate.base.TranslitLanguagePack.detect` | دالة |
| `ترانسليتيرات_أساس_ترانسليت_لانجواج_باك_سوجيست` | `transliterate.base.TranslitLanguagePack.suggest` | دالة |
| `ترانسليتيرات_أساس_ترانسليت_لانجواج_باك_ماك_صارم` | `transliterate.base.TranslitLanguagePack.make_strict` | دالة |
| `ترانسليتيرات_أساس_ترانسليت_لانجواج_باك_يحتوي` | `transliterate.base.TranslitLanguagePack.contains` | دالة |
| `ترانسليتيرات_ديسكوفير_اوتوديسكوفير` | `transliterate.discover.autodiscover` | دالة |
| `ترانسليتيرات_ديكوراتورس_ترانسليتيرات_فونكتيون` | `transliterate.decorators.TransliterateFunction` | دالة |
| `ترانسليتيرات_ديكوراتورس_ترانسليتيرات_ميثود` | `transliterate.decorators.TransliterateMethod` | دالة |
| `ترانسليتيرات_كونتريب_ابس_ترانسليبسوم_ترانسليبسوم_جينيراتور` | `transliterate.contrib.apps.translipsum.TranslipsumGenerator` | دالة |
| `ترانسليتيرات_كونتريب_ابس_ترانسليبسوم_ترانسليبسوم_جينيراتور_جينيرات_باراجراف` | `transliterate.contrib.apps.translipsum.TranslipsumGenerator.generate_paragraph` | دالة |
| `ترانسليتيرات_كونتريب_ابس_ترانسليبسوم_ترانسليبسوم_جينيراتور_جينيرات_سينتينك` | `transliterate.contrib.apps.translipsum.TranslipsumGenerator.generate_sentence` | دالة |
| `ترانسليتيرات_كونتريب_ابس_ترانسليبسوم_وتيلس_جينيراتور` | `transliterate.contrib.apps.translipsum.utils.Generator` | دالة |
| `ترانسليتيرات_كونتريب_ابس_ترانسليبسوم_وتيلس_جينيراتور_جينيرات_باراجراف` | `transliterate.contrib.apps.translipsum.utils.Generator.generate_paragraph` | دالة |
| `ترانسليتيرات_كونتريب_ابس_ترانسليبسوم_وتيلس_جينيراتور_جينيرات_سينتينك` | `transliterate.contrib.apps.translipsum.utils.Generator.generate_sentence` | دالة |
| `ترانسليتيرات_كونتريب_ابس_ترانسليبسوم_وتيلس_جينيراتور_جينيرات_كلمة` | `transliterate.contrib.apps.translipsum.utils.Generator.generate_word` | دالة |
| `ترانسليتيرات_كونتريب_ابس_ترانسليبسوم_وتيلس_قسّم` | `transliterate.contrib.apps.translipsum.utils.split` | دالة |
| `ترانسليتيرات_كونتريب_ابس_ترانسليبسوم_وتيلس_قسّم_سينتينسيس` | `transliterate.contrib.apps.translipsum.utils.split_sentences` | دالة |
| `ترانسليتيرات_كونتريب_ابس_ترانسليبسوم_وتيلس_قسّم_كلمات` | `transliterate.contrib.apps.translipsum.utils.split_words` | دالة |
| `ترانسليتيرات_كونتريب_لانجواجيس_بج_ترانسليت_لانجواج_باك_بولجاريان_لانجواج_باك` | `transliterate.contrib.languages.bg.translit_language_pack.BulgarianLanguagePack` | دالة |
| `ترانسليتيرات_كونتريب_لانجواجيس_رو_ترانسليت_لانجواج_باك_روسيان_لانجواج_باك` | `transliterate.contrib.languages.ru.translit_language_pack.RussianLanguagePack` | دالة |
| `ترانسليتيرات_كونتريب_لانجواجيس_سر_ترانسليت_لانجواج_باك_سيربيان_لانجواج_باك` | `transliterate.contrib.languages.sr.translit_language_pack.SerbianLanguagePack` | دالة |
| `ترانسليتيرات_كونتريب_لانجواجيس_كا_ترانسليت_لانجواج_باك_جيورجيان_لانجواج_باك` | `transliterate.contrib.languages.ka.translit_language_pack.GeorgianLanguagePack` | دالة |
| `ترانسليتيرات_كونتريب_لانجواجيس_كا_ترانسليت_لانجواج_باك_جيورجيان_لانجواج_باك_ترانسليت` | `transliterate.contrib.languages.ka.translit_language_pack.GeorgianLanguagePack.translit` | دالة |
| `ترانسليتيرات_كونتريب_لانجواجيس_ل_1_ترانسليت_لانجواج_باك_لاتين_1_سوبليمينت_لانجواج_باك` | `transliterate.contrib.languages.l1.translit_language_pack.Latin1SupplementLanguagePack` | دالة |
| `ترانسليتيرات_كونتريب_لانجواجيس_مك_ترانسليت_لانجواج_باك_ماسيدونيان_لانجواج_باك` | `transliterate.contrib.languages.mk.translit_language_pack.MacedonianLanguagePack` | دالة |
| `ترانسليتيرات_كونتريب_لانجواجيس_من_ترانسليت_لانجواج_باك_مونجوليان_لانجواج_باك` | `transliterate.contrib.languages.mn.translit_language_pack.MongolianLanguagePack` | دالة |
| `ترانسليتيرات_كونتريب_لانجواجيس_هي_ترانسليت_لانجواج_باك_ارمينيان_لانجواج_باك` | `transliterate.contrib.languages.hy.translit_language_pack.ArmenianLanguagePack` | دالة |
| `ترانسليتيرات_كونتريب_لانجواجيس_هي_ترانسليت_لانجواج_باك_هيبريو_لانجواج_باك` | `transliterate.contrib.languages.he.translit_language_pack.HebrewLanguagePack` | دالة |
| `ترانسليتيرات_كونتريب_لانجواجيس_هي_ترانسليت_لانجواج_باك_هيندي_لانجواج_باك` | `transliterate.contrib.languages.hi.translit_language_pack.HindiLanguagePack` | دالة |
| `ترانسليتيرات_كونتريب_لانجواجيس_وك_ترانسليت_لانجواج_باك_وكرينيان_لانجواج_باك` | `transliterate.contrib.languages.uk.translit_language_pack.UkrainianLanguagePack` | دالة |
| `ترانسليتيرات_كونتريب_لانجواجيس_يل_ترانسليت_لانجواج_باك_جريك_لانجواج_باك` | `transliterate.contrib.languages.el.translit_language_pack.GreekLanguagePack` | دالة |
| `ترانسليتيرات_كونف_سيتينجس` | `transliterate.conf.Settings` | دالة |
| `ترانسليتيرات_كونف_سيتينجس_جلب` | `transliterate.conf.Settings.get` | دالة |
| `ترانسليتيرات_كونف_سيتينجس_ريسيت_إلى_ديفاولتس` | `transliterate.conf.Settings.reset_to_defaults` | دالة |
| `ترانسليتيرات_كونف_سيتينجس_ضبط` | `transliterate.conf.Settings.set` | دالة |
| `ترانسليتيرات_هيلبيرس_بروجيكت_دير` | `transliterate.helpers.project_dir` | دالة |
| `ترانسليتيرات_وتيلس_ترانسليت` | `transliterate.utils.translit` | دالة |
| `ترانسليتيرات_وتيلس_جلب_افيلابل_لانجواج_باكس` | `transliterate.utils.get_available_language_packs` | دالة |
| `ترانسليتيرات_وتيلس_جلب_افيلابل_لانجواج_كوديس` | `transliterate.utils.get_available_language_codes` | دالة |
| `ترانسليتيرات_وتيلس_جلب_ترانسليت_فونكتيون` | `transliterate.utils.get_translit_function` | دالة |
| `ترانسليتيرات_وتيلس_جلب_لانجواج_باك` | `transliterate.utils.get_language_pack` | دالة |
| `ترانسليتيرات_وتيلس_ديتيكت_لانجواج` | `transliterate.utils.detect_language` | دالة |
| `ترانسليتيرات_وتيلس_ستريب_أرقام` | `transliterate.utils.strip_numbers` | دالة |
| `ترانسليتيرات_وتيلس_سلوجيفي` | `transliterate.utils.slugify` | دالة |
| `ترانسليتيرات_وتيلس_سوجيست` | `transliterate.utils.suggest` | دالة |
| `ترانسليتيرات_وتيلس_يكستراكت_موست_كومون_كلمات` | `transliterate.utils.extract_most_common_words` | دالة |
| `ترانسليتيرات_وتيلس_ينسور_اوتوديسكوفير` | `transliterate.utils.ensure_autodiscover` | دالة |
| `ترانسليتيرات_يكسيبتيونس_لانجواج_باك_نوت_فاوند` | `transliterate.exceptions.LanguagePackNotFound` | دالة |
| `ترانسليتيرات_يكسيبتيونس_لانجواج_ديتيكتيون_خطأ` | `transliterate.exceptions.LanguageDetectionError` | دالة |
| `ترانسليتيرات_يكسيبتيونس_لانجواج_كود_خطأ` | `transliterate.exceptions.LanguageCodeError` | دالة |
| `ترانسليتيرات_يكسيبتيونس_يمبروبيرلي_كونفيجوريد` | `transliterate.exceptions.ImproperlyConfigured` | دالة |
| `ترانسليتيرات_يكسيبتيونس_ينفاليد_ريجيستري_عنصر_نوع` | `transliterate.exceptions.InvalidRegistryItemType` | دالة |
| `ترانسليتيرات_ديفاولتس_DEBUG` | `transliterate.defaults.DEBUG` | ثابت |
| `ترانسليتيرات_ديفاولتس_لانجواج_PACK_مودول_NAME` | `transliterate.defaults.LANGUAGE_PACK_MODULE_NAME` | ثابت |
| `ترانسليتيرات_ديفاولتس_لانجواج_ديتيكتيون_MAX_NUM_كيوردس` | `transliterate.defaults.LANGUAGE_DETECTION_MAX_NUM_KEYWORDS` | ثابت |
| `ترانسليتيرات_كونتريب_ابس_ترانسليبسوم_PY3` | `transliterate.contrib.apps.translipsum.PY3` | ثابت |
| `ترانسليتيرات_كونتريب_ابس_ترانسليبسوم_وتيلس_PY3` | `transliterate.contrib.apps.translipsum.utils.PY3` | ثابت |
| `ترانسليتيرات_كونتريب_ابس_ترانسليبسوم_وتيلس_فاكتوري` | `transliterate.contrib.apps.translipsum.utils.FACTORY` | ثابت |
| `ترانسليتيرات_هيلبيرس_PY32` | `transliterate.helpers.PY32` | ثابت |
