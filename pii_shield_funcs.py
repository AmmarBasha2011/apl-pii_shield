"""مولّد تلقائياً — مكتبة pii_shield لـ APL.

مكتبة pii_shield للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pii_shield، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PII_SHIELD_FUNCS = {
    "بي_شيلد_باتيرنس_جلب_باتيرن_كاتيجوريس": "pii_shield.patterns.get_pattern_categories",
    "بي_شيلد_باتيرنس_جلب_باتيرن_معلومات": "pii_shield.patterns.get_pattern_info",
    "بي_شيلد_توكينيزير_توكينيزير": "pii_shield.tokenizer.Tokenizer",
    "بي_شيلد_توكينيزير_توكينيزير_جلب_كونتيكست_نافذة": "pii_shield.tokenizer.Tokenizer.get_context_window",
    "بي_شيلد_ريبورت_جينيرات_هتمل": "pii_shield.report.generate_html",
    "بي_شيلد_ريبورت_يكسبورت_هتمل": "pii_shield.report.export_html",
    "بي_شيلد_سكانير_سكانير": "pii_shield.scanner.Scanner",
    "بي_شيلد_سكانير_سكانير_سكان_ديريكتوري": "pii_shield.scanner.Scanner.scan_directory",
    "بي_شيلد_سكانير_سكانير_سكان_ملف": "pii_shield.scanner.Scanner.scan_file",
    "بي_شيلد_سكانير_سكانير_سكان_نص": "pii_shield.scanner.Scanner.scan_text",
    "بي_شيلد_فاليداتورس_ابي_مفتاح_ينتروبي_تشيك": "pii_shield.validators.api_key_entropy_check",
    "بي_شيلد_فاليداتورس_سن_فورمات_فاليداتيون": "pii_shield.validators.ssn_format_validation",
    "بي_شيلد_فاليداتورس_لوهن_تشيك": "pii_shield.validators.luhn_check",
    "بي_شيلد_فاليداتورس_يبان_تشيكسوم": "pii_shield.validators.iban_checksum",
    "بي_شيلد_فاليداتورس_يميل_دومين_تشيك": "pii_shield.validators.email_domain_check",
    "بي_شيلد_فورماتيرس_CSV_فورماتير": "pii_shield.formatters.CSVFormatter",
    "بي_شيلد_فورماتيرس_CSV_فورماتير_فورمات": "pii_shield.formatters.CSVFormatter.format",
    "بي_شيلد_فورماتيرس_JSON_فورماتير": "pii_shield.formatters.JSONFormatter",
    "بي_شيلد_فورماتيرس_JSON_فورماتير_فورمات": "pii_shield.formatters.JSONFormatter.format",
    "بي_شيلد_فورماتيرس_نص_فورماتير": "pii_shield.formatters.TextFormatter",
    "بي_شيلد_فورماتيرس_نص_فورماتير_فورمات": "pii_shield.formatters.TextFormatter.format",
    "بي_شيلد_كلي_مين": "pii_shield.cli.main",
    "بي_شيلد_كونتيكست_كونتيكست_اناليزير": "pii_shield.context.ContextAnalyzer",
    "بي_شيلد_كونتيكست_كونتيكست_اناليزير_اناليز_كونتيكست": "pii_shield.context.ContextAnalyzer.analyze_context",
    "بي_شيلد_ماسكير_ماسكير": "pii_shield.masker.Masker",
    "بي_شيلد_ماسكير_ماسكير_بارتيال_ماسك": "pii_shield.masker.Masker.partial_mask",
    "بي_شيلد_ماسكير_ماسكير_توكين_ريبلاك": "pii_shield.masker.Masker.token_replace",
    "بي_شيلد_ماسكير_ماسكير_فول_ريداكت": "pii_shield.masker.Masker.full_redact",
    "بي_شيلد_ماسكير_ماسكير_ماسك": "pii_shield.masker.Masker.mask",
    "بي_شيلد_ماسكير_ماسكير_هاش_ريبلاك": "pii_shield.masker.Masker.hash_replace",
    "بي_شيلد_موديلس_PII_طابق": "pii_shield.models.PIIMatch",
    "بي_شيلد_موديلس_سكان_نتيجة": "pii_shield.models.ScanResult",
    "بي_شيلد_موديلس_ماسكينج_ستراتيجي": "pii_shield.models.MaskingStrategy",
}

PII_SHIELD_CONSTS = {
}

IMPORT_MODULES = ['pii_shield', 'pii_shield.cli', 'pii_shield.context', 'pii_shield.formatters', 'pii_shield.masker', 'pii_shield.models', 'pii_shield.patterns', 'pii_shield.report', 'pii_shield.scanner', 'pii_shield.tokenizer', 'pii_shield.validators']
IMPORT_CHECK = r"(?<![\w.])(?:pii_shield)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PII_SHIELD_HELP = [
    "# pii_shield - مكتبة pii_shield للغة APL",
]

_PII_SHIELD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pii_shield_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PII_SHIELD_CONSTS:
        return PII_SHIELD_CONSTS[word]
    if word in PII_SHIELD_FUNCS:
        return PII_SHIELD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PII_SHIELD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PII_SHIELD_TOKEN.sub(_pii_shield_replace, text)
