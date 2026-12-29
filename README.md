Last updated: 2026-12-17

# مكتبة antithesis للغة APL

مكتبة antithesis للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `antithesis`.

## التثبيت

```
عمار مكتبة تحميل antithesis
```

أو من داخل مشروعك:

```apl
استورد antithesis
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `antithesis`، فلازم تكون متسطبة:

```
pip install antithesis
```

## الكلمات اللي بتضيفها

**36 عنصراً عربياً** (الدوال: 29، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `انتيثيسيس_اسيرتيونس_اسيرت_راو` | `antithesis.assertions.assert_raw` | دالة |
| `انتيثيسيس_اسيرتيونس_دائماً` | `antithesis.assertions.always` | دالة |
| `انتيثيسيس_اسيرتيونس_دائماً_جريتير_ثان` | `antithesis.assertions.always_greater_than` | دالة |
| `انتيثيسيس_اسيرتيونس_دائماً_جريتير_ثان_ور_يكوال_إلى` | `antithesis.assertions.always_greater_than_or_equal_to` | دالة |
| `انتيثيسيس_اسيرتيونس_دائماً_سوم` | `antithesis.assertions.always_some` | دالة |
| `انتيثيسيس_اسيرتيونس_دائماً_ليس_ثان` | `antithesis.assertions.always_less_than` | دالة |
| `انتيثيسيس_اسيرتيونس_دائماً_ليس_ثان_ور_يكوال_إلى` | `antithesis.assertions.always_less_than_or_equal_to` | دالة |
| `انتيثيسيس_اسيرتيونس_دائماً_ور_ونريتشابل` | `antithesis.assertions.always_or_unreachable` | دالة |
| `انتيثيسيس_اسيرتيونس_ريتشابل` | `antithesis.assertions.reachable` | دالة |
| `انتيثيسيس_اسيرتيونس_سوميتيميس` | `antithesis.assertions.sometimes` | دالة |
| `انتيثيسيس_اسيرتيونس_سوميتيميس_جريتير_ثان` | `antithesis.assertions.sometimes_greater_than` | دالة |
| `انتيثيسيس_اسيرتيونس_سوميتيميس_جريتير_ثان_ور_يكوال_إلى` | `antithesis.assertions.sometimes_greater_than_or_equal_to` | دالة |
| `انتيثيسيس_اسيرتيونس_سوميتيميس_كل` | `antithesis.assertions.sometimes_all` | دالة |
| `انتيثيسيس_اسيرتيونس_سوميتيميس_ليس_ثان` | `antithesis.assertions.sometimes_less_than` | دالة |
| `انتيثيسيس_اسيرتيونس_سوميتيميس_ليس_ثان_ور_يكوال_إلى` | `antithesis.assertions.sometimes_less_than_or_equal_to` | دالة |
| `انتيثيسيس_اسيرتيونس_ونريتشابل` | `antithesis.assertions.unreachable` | دالة |
| `انتيثيسيس_عشوائي_انتيثيسيس_عشوائي` | `antithesis.random.AntithesisRandom` | دالة |
| `انتيثيسيس_عشوائي_انتيثيسيس_عشوائي_جيتراندبيتس` | `antithesis.random.AntithesisRandom.getrandbits` | دالة |
| `انتيثيسيس_عشوائي_انتيثيسيس_عشوائي_جيتستات` | `antithesis.random.AntithesisRandom.getstate` | دالة |
| `انتيثيسيس_عشوائي_انتيثيسيس_عشوائي_سيتستات` | `antithesis.random.AntithesisRandom.setstate` | دالة |
| `انتيثيسيس_عشوائي_انتيثيسيس_عشوائي_عشوائي` | `antithesis.random.AntithesisRandom.random` | دالة |
| `انتيثيسيس_عشوائي_جلب_عشوائي` | `antithesis.random.get_random` | دالة |
| `انتيثيسيس_عشوائي_عشوائي_تشويك` | `antithesis.random.random_choice` | دالة |
| `انتيثيسيس_كاتالوج_اسيرتيونس` | `antithesis.catalog.assertions` | دالة |
| `انتيثيسيس_كاتالوج_اكتب` | `antithesis.catalog.write` | دالة |
| `انتيثيسيس_كاتالوج_حمّل` | `antithesis.catalog.load` | دالة |
| `انتيثيسيس_كاتالوج_ريجيستير` | `antithesis.catalog.register` | دالة |
| `انتيثيسيس_ليفيسيكل_سيتوب_كومبليت` | `antithesis.lifecycle.setup_complete` | دالة |
| `انتيثيسيس_ليفيسيكل_سيند_يفينت` | `antithesis.lifecycle.send_event` | دالة |
| `انتيثيسيس_اسيرتيونس_اسيرتيون_كاتالوج_ENV_VAR` | `antithesis.assertions.ASSERTION_CATALOG_ENV_VAR` | ثابت |
| `انتيثيسيس_اسيرتيونس_اسيرتيون_كاتالوج_NAME` | `antithesis.assertions.ASSERTION_CATALOG_NAME` | ثابت |
| `انتيثيسيس_اسيرتيونس_بولين` | `antithesis.assertions.BOOLEAN` | ثابت |
| `انتيثيسيس_اسيرتيونس_نوميريك` | `antithesis.assertions.NUMERIC` | ثابت |
| `انتيثيسيس_كاتالوج_اسيرتيون_كاتالوج_ENV_VAR` | `antithesis.catalog.ASSERTION_CATALOG_ENV_VAR` | ثابت |
| `انتيثيسيس_كاتالوج_اسيرتيون_كاتالوج_NAME` | `antithesis.catalog.ASSERTION_CATALOG_NAME` | ثابت |
| `انتيثيسيس_كاتالوج_نوميريك` | `antithesis.catalog.NUMERIC` | ثابت |
