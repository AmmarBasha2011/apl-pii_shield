Last updated: 2026-12-08

# مكتبة pii_shield للغة APL

مكتبة pii_shield للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pii_shield`.

## التثبيت

```
عمار مكتبة تحميل pii_shield
```

أو من داخل مشروعك:

```apl
استورد pii_shield
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pii_shield`، فلازم تكون متسطبة:

```
pip install pii-shield
```

## الكلمات اللي بتضيفها

**33 عنصراً عربياً** (الدوال: 33، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بي_شيلد_باتيرنس_جلب_باتيرن_كاتيجوريس` | `pii_shield.patterns.get_pattern_categories` | دالة |
| `بي_شيلد_باتيرنس_جلب_باتيرن_معلومات` | `pii_shield.patterns.get_pattern_info` | دالة |
| `بي_شيلد_توكينيزير_توكينيزير` | `pii_shield.tokenizer.Tokenizer` | دالة |
| `بي_شيلد_توكينيزير_توكينيزير_جلب_كونتيكست_نافذة` | `pii_shield.tokenizer.Tokenizer.get_context_window` | دالة |
| `بي_شيلد_ريبورت_جينيرات_هتمل` | `pii_shield.report.generate_html` | دالة |
| `بي_شيلد_ريبورت_يكسبورت_هتمل` | `pii_shield.report.export_html` | دالة |
| `بي_شيلد_سكانير_سكانير` | `pii_shield.scanner.Scanner` | دالة |
| `بي_شيلد_سكانير_سكانير_سكان_ديريكتوري` | `pii_shield.scanner.Scanner.scan_directory` | دالة |
| `بي_شيلد_سكانير_سكانير_سكان_ملف` | `pii_shield.scanner.Scanner.scan_file` | دالة |
| `بي_شيلد_سكانير_سكانير_سكان_نص` | `pii_shield.scanner.Scanner.scan_text` | دالة |
| `بي_شيلد_فاليداتورس_ابي_مفتاح_ينتروبي_تشيك` | `pii_shield.validators.api_key_entropy_check` | دالة |
| `بي_شيلد_فاليداتورس_سن_فورمات_فاليداتيون` | `pii_shield.validators.ssn_format_validation` | دالة |
| `بي_شيلد_فاليداتورس_لوهن_تشيك` | `pii_shield.validators.luhn_check` | دالة |
| `بي_شيلد_فاليداتورس_يبان_تشيكسوم` | `pii_shield.validators.iban_checksum` | دالة |
| `بي_شيلد_فاليداتورس_يميل_دومين_تشيك` | `pii_shield.validators.email_domain_check` | دالة |
| `بي_شيلد_فورماتيرس_CSV_فورماتير` | `pii_shield.formatters.CSVFormatter` | دالة |
| `بي_شيلد_فورماتيرس_CSV_فورماتير_فورمات` | `pii_shield.formatters.CSVFormatter.format` | دالة |
| `بي_شيلد_فورماتيرس_JSON_فورماتير` | `pii_shield.formatters.JSONFormatter` | دالة |
| `بي_شيلد_فورماتيرس_JSON_فورماتير_فورمات` | `pii_shield.formatters.JSONFormatter.format` | دالة |
| `بي_شيلد_فورماتيرس_نص_فورماتير` | `pii_shield.formatters.TextFormatter` | دالة |
| `بي_شيلد_فورماتيرس_نص_فورماتير_فورمات` | `pii_shield.formatters.TextFormatter.format` | دالة |
| `بي_شيلد_كلي_مين` | `pii_shield.cli.main` | دالة |
| `بي_شيلد_كونتيكست_كونتيكست_اناليزير` | `pii_shield.context.ContextAnalyzer` | دالة |
| `بي_شيلد_كونتيكست_كونتيكست_اناليزير_اناليز_كونتيكست` | `pii_shield.context.ContextAnalyzer.analyze_context` | دالة |
| `بي_شيلد_ماسكير_ماسكير` | `pii_shield.masker.Masker` | دالة |
| `بي_شيلد_ماسكير_ماسكير_بارتيال_ماسك` | `pii_shield.masker.Masker.partial_mask` | دالة |
| `بي_شيلد_ماسكير_ماسكير_توكين_ريبلاك` | `pii_shield.masker.Masker.token_replace` | دالة |
| `بي_شيلد_ماسكير_ماسكير_فول_ريداكت` | `pii_shield.masker.Masker.full_redact` | دالة |
| `بي_شيلد_ماسكير_ماسكير_ماسك` | `pii_shield.masker.Masker.mask` | دالة |
| `بي_شيلد_ماسكير_ماسكير_هاش_ريبلاك` | `pii_shield.masker.Masker.hash_replace` | دالة |
| `بي_شيلد_موديلس_PII_طابق` | `pii_shield.models.PIIMatch` | دالة |
| `بي_شيلد_موديلس_سكان_نتيجة` | `pii_shield.models.ScanResult` | دالة |
| `بي_شيلد_موديلس_ماسكينج_ستراتيجي` | `pii_shield.models.MaskingStrategy` | دالة |
