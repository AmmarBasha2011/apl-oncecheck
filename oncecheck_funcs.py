"""مولّد تلقائياً — مكتبة oncecheck لـ APL.

مكتبة oncecheck للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية oncecheck، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ONCECHECK_FUNCS = {
    "ونسيتشيك_اوث_ابي_بروسيس_فيندينجس": "oncecheck.auth.api.process_findings",
    "ونسيتشيك_اوث_ابي_بروسيس_نتيجة": "oncecheck.auth.api.ProcessResult",
    "ونسيتشيك_اوث_ابي_بروسيسيد_سكان": "oncecheck.auth.api.ProcessedScan",
    "ونسيتشيك_اوث_ابي_تشيك_سكان_كوتا": "oncecheck.auth.api.check_scan_quota",
    "ونسيتشيك_اوث_ابي_ريكورد_سكان": "oncecheck.auth.api.record_scan",
    "ونسيتشيك_اوث_ابي_كوتا_نتيجة": "oncecheck.auth.api.QuotaResult",
    "ونسيتشيك_اوث_ابي_نورماليز_كوتا_نتيجة": "oncecheck.auth.api.normalize_quota_result",
    "ونسيتشيك_اوث_توكين_ستور_امسح_توكين": "oncecheck.auth.token_store.clear_token",
    "ونسيتشيك_اوث_توكين_ستور_حمّل_توكين": "oncecheck.auth.token_store.load_token",
    "ونسيتشيك_اوث_توكين_ستور_ساف_توكين": "oncecheck.auth.token_store.save_token",
    "ونسيتشيك_اوث_لوجين_لوجاوت": "oncecheck.auth.login.logout",
    "ونسيتشيك_اوث_لوجين_لوجين_فلو": "oncecheck.auth.login.login_flow",
    "ونسيتشيك_اوث_لوجين_ينسور_اوثينتيكاتيد": "oncecheck.auth.login.ensure_authenticated",
    "ونسيتشيك_بينتشمارك_ميتريكس_تروث_تيمبلات": "oncecheck.benchmark.metrics.truth_template",
    "ونسيتشيك_بينتشمارك_ميتريكس_حمّل_بريديكتيونس": "oncecheck.benchmark.metrics.load_predictions",
    "ونسيتشيك_بينتشمارك_ميتريكس_حمّل_تروث": "oncecheck.benchmark.metrics.load_truth",
    "ونسيتشيك_بينتشمارك_ميتريكس_سكور": "oncecheck.benchmark.metrics.score",
    "ونسيتشيك_بينتشمارك_ميتريكس_صفّي_مفاتيح_حسب_بريفيكسيس": "oncecheck.benchmark.metrics.filter_keys_by_prefixes",
    "ونسيتشيك_بينتشمارك_ميتريكس_يفالوات_ثريشولدس": "oncecheck.benchmark.metrics.evaluate_thresholds",
    "ونسيتشيك_روليس_بوليسي_طبّق_ابلي_بوليسي_ميتاداتا": "oncecheck.rules.policy_map.apply_policy_metadata",
    "ونسيتشيك_روليس_بوليسي_طبّق_بوليسي_كلاوس_فور_رول": "oncecheck.rules.policy_map.policy_clause_for_rule",
    "ونسيتشيك_روليس_بوليسي_طبّق_يمباكتيد_روليس_فور_ساورسيس": "oncecheck.rules.policy_map.impacted_rules_for_sources",
    "ونسيتشيك_روليس_تزامن_افتراضي_بوليسي_ساورسيس": "oncecheck.rules.sync.default_policy_sources",
    "ونسيتشيك_روليس_تزامن_بوليسي_ساورك": "oncecheck.rules.sync.PolicySource",
    "ونسيتشيك_روليس_تزامن_تزامن_بوليسيس": "oncecheck.rules.sync.sync_policies",
    "ونسيتشيك_روليس_تزامن_جلب_بوليسي_تزامن_ستاتوس": "oncecheck.rules.sync.get_policy_sync_status",
    "ونسيتشيك_روليس_تزامن_جلب_ريسينت_بوليسي_تشانجيس": "oncecheck.rules.sync.get_recent_policy_changes",
    "ونسيتشيك_روليس_تزامن_ميب_اوتو_تزامن": "oncecheck.rules.sync.maybe_auto_sync",
    "ونسيتشيك_روليس_لودير_ابلي_كاتالوج_إلى_فيندينجس": "oncecheck.rules.loader.apply_catalog_to_findings",
    "ونسيتشيك_روليس_لودير_جلب_رول_حسب_يد": "oncecheck.rules.loader.get_rule_by_id",
    "ونسيتشيك_روليس_لودير_جلب_رول_فهرس": "oncecheck.rules.loader.get_rule_index",
    "ونسيتشيك_روليس_لودير_جلب_رول_يدس": "oncecheck.rules.loader.get_rule_ids",
    "ونسيتشيك_روليس_لودير_حمّل_روليس": "oncecheck.rules.loader.load_rules",
    "ونسيتشيك_روليس_لودير_فاليدات_روليس": "oncecheck.rules.loader.validate_rules",
    "ونسيتشيك_سكانيرس_اندرويد_سكان": "oncecheck.scanners.android.scan",
    "ونسيتشيك_سكانيرس_ديتيكتور_بلاتفورم": "oncecheck.scanners.detector.Platform",
    "ونسيتشيك_سكانيرس_ديتيكتور_ديتيكت_بلاتفورمس": "oncecheck.scanners.detector.detect_platforms",
    "ونسيتشيك_سكانيرس_ديتيكتور_ديتيكتيون_نتيجة": "oncecheck.scanners.detector.DetectionResult",
    "ونسيتشيك_سكانيرس_كومون_سكان": "oncecheck.scanners.common.scan",
    "ونسيتشيك_سكانيرس_ويب_سكان": "oncecheck.scanners.web.scan",
    "ونسيتشيك_سكانيرس_يوس_سكان": "oncecheck.scanners.ios.scan",
    "ونسيتشيك_موديلس_فراميوركس_جلب_ريديريكت_الوليستس": "oncecheck.models.frameworks.get_redirect_allowlists",
    "ونسيتشيك_موديلس_فراميوركس_جلب_سانيتيزيرس": "oncecheck.models.frameworks.get_sanitizers",
    "ونسيتشيك_موديلس_فراميوركس_ديتيكت_ويب_فراميوركس": "oncecheck.models.frameworks.detect_web_frameworks",
    "ونسيتشيك_وي_ريتش_كونسول_ارو_سيليكت": "oncecheck.ui.rich_console.arrow_select",
    "ونسيتشيك_وي_ريتش_كونسول_برومبت_ادفانسيد_بروفيل": "oncecheck.ui.rich_console.prompt_advanced_profile",
    "ونسيتشيك_وي_ريتش_كونسول_برومبت_اناليسيس_نمط": "oncecheck.ui.rich_console.prompt_analysis_mode",
    "ونسيتشيك_وي_ريتش_كونسول_برومبت_بروجيكت_مسار": "oncecheck.ui.rich_console.prompt_project_path",
    "ونسيتشيك_وي_ريتش_كونسول_برومبت_بلاتفورم": "oncecheck.ui.rich_console.prompt_platform",
    "ونسيتشيك_وي_ريتش_كونسول_برومبت_بوست_سكان": "oncecheck.ui.rich_console.prompt_post_scan",
    "ونسيتشيك_وي_ريتش_كونسول_برومبت_بينتشمارك_سويت": "oncecheck.ui.rich_console.prompt_benchmark_suite",
    "ونسيتشيك_وي_ريتش_كونسول_برومبت_بينتشمارك_مينو": "oncecheck.ui.rich_console.prompt_benchmark_menu",
    "ونسيتشيك_وي_ريتش_كونسول_برومبت_تولس_مينو": "oncecheck.ui.rich_console.prompt_tools_menu",
    "ونسيتشيك_وي_ريتش_كونسول_برومبت_روليس_بلاتفورم": "oncecheck.ui.rich_console.prompt_rules_platform",
    "ونسيتشيك_وي_ريتش_كونسول_برومبت_روليس_تير": "oncecheck.ui.rich_console.prompt_rules_tier",
    "ونسيتشيك_وي_ريتش_كونسول_برومبت_روليس_سيفيريتي": "oncecheck.ui.rich_console.prompt_rules_severity",
    "ونسيتشيك_وي_ريتش_كونسول_برومبت_روليس_مينو": "oncecheck.ui.rich_console.prompt_rules_menu",
    "ونسيتشيك_وي_ريتش_كونسول_برومبت_ريكوير_كومبيلير_ينجين": "oncecheck.ui.rich_console.prompt_require_compiler_engine",
    "ونسيتشيك_وي_ريتش_كونسول_برومبت_سوبريسيونس_مينو": "oncecheck.ui.rich_console.prompt_suppressions_menu",
    "ونسيتشيك_وي_ريتش_كونسول_برومبت_شيل": "oncecheck.ui.rich_console.prompt_shell",
    "ونسيتشيك_وي_ريتش_كونسول_برومبت_كومبليتيونس_اكتيون": "oncecheck.ui.rich_console.prompt_completions_action",
    "ونسيتشيك_وي_ريتش_كونسول_برومبت_كونفيدينك_ثريشولد": "oncecheck.ui.rich_console.prompt_confidence_threshold",
    "ونسيتشيك_وي_ريتش_كونسول_برومبت_مين_مينو": "oncecheck.ui.rich_console.prompt_main_menu",
    "ونسيتشيك_وي_ريتش_كونسول_برومبت_يكسبورت_فورمات": "oncecheck.ui.rich_console.prompt_export_format",
    "ونسيتشيك_وي_ريتش_كونسول_برومبت_يكسبورت_لوكاتيون": "oncecheck.ui.rich_console.prompt_export_location",
    "ونسيتشيك_وي_ريتش_كونسول_برومبت_ينبوت": "oncecheck.ui.rich_console.prompt_input",
    "ونسيتشيك_وي_ريتش_كونسول_برومبت_ينجين_ينستال_نمط": "oncecheck.ui.rich_console.prompt_engine_install_mode",
    "ونسيتشيك_وي_ريتش_كونسول_برينت_ستيب_ستاتوس": "oncecheck.ui.rich_console.print_step_status",
    "ونسيتشيك_وي_ريتش_كونسول_برينت_سكان_نتيجة": "oncecheck.ui.rich_console.print_scan_result",
    "ونسيتشيك_وي_ريتش_كونسول_برينت_فوتير": "oncecheck.ui.rich_console.print_footer",
    "ونسيتشيك_وي_ريتش_كونسول_برينت_هيدير": "oncecheck.ui.rich_console.print_header",
    "ونسيتشيك_وي_ريتش_كونسول_برينت_ويلكوم": "oncecheck.ui.rich_console.print_welcome",
    "ونسيتشيك_وي_ينتيراكتيف_شو_ينتيراكتيف": "oncecheck.ui.interactive.show_interactive",
    "ونسيتشيك_ينجين_إعداد_سكان_إعداد": "oncecheck.engine.config.ScanConfig",
    "ونسيتشيك_ينجين_إعداد_سكان_إعداد_جلب_سيفيريتي": "oncecheck.engine.config.ScanConfig.get_severity",
    "ونسيتشيك_ينجين_إعداد_سكان_إعداد_صفّي_فيندينجس": "oncecheck.engine.config.ScanConfig.filter_findings",
    "ونسيتشيك_ينجين_إعداد_سكان_إعداد_هل_سوبريسيد": "oncecheck.engine.config.ScanConfig.is_suppressed",
    "ونسيتشيك_ينجين_ادفانسيد_اناليزيرس_افيلابل_ينجينيس": "oncecheck.engine.advanced_analyzers.available_engines",
    "ونسيتشيك_ينجين_ادفانسيد_اناليزيرس_ديتيكتيد_لانجواجيس": "oncecheck.engine.advanced_analyzers.detected_languages",
    "ونسيتشيك_ينجين_ادفانسيد_اناليزيرس_شغّل_ادفانسيد_اناليسيس": "oncecheck.engine.advanced_analyzers.run_advanced_analysis",
    "ونسيتشيك_ينجين_ادفانسيد_اناليزيرس_شغّل_سيمجريب": "oncecheck.engine.advanced_analyzers.run_semgrep",
    "ونسيتشيك_ينجين_ادفانسيد_اناليزيرس_شغّل_كوديقل": "oncecheck.engine.advanced_analyzers.run_codeql",
    "ونسيتشيك_ينجين_رونير_سكان_نتيجة": "oncecheck.engine.runner.ScanResult",
    "ونسيتشيك_ينجين_رونير_سكان_نتيجة_إلى_قاموس": "oncecheck.engine.runner.ScanResult.to_dict",
    "ونسيتشيك_ينجين_رونير_شغّل_سكان": "oncecheck.engine.runner.run_scan",
    "ونسيتشيك_ينجين_رونير_فيندينج": "oncecheck.engine.runner.Finding",
    "ونسيتشيك_ينجين_ريبورتير_يكسبورت_جسون": "oncecheck.engine.reporter.export_json",
    "ونسيتشيك_ينجين_ريبورتير_يكسبورت_ساريف": "oncecheck.engine.reporter.export_sarif",
    "ونسيتشيك_ينجين_ريبورتير_يكسبورت_نص": "oncecheck.engine.reporter.export_text",
    "ونسيتشيك_ينجين_سوبريسيونس_أضف_سوبريسيون": "oncecheck.engine.suppressions.add_suppression",
    "ونسيتشيك_ينجين_سوبريسيونس_جلب_سوبريسيون_ريسونس": "oncecheck.engine.suppressions.get_suppression_reasons",
    "ونسيتشيك_ينجين_سوبريسيونس_قائمة_سوبريسيونس": "oncecheck.engine.suppressions.list_suppressions",
    "ونسيتشيك_ينجين_ينستاليرس_ميسينج_ينجينيس": "oncecheck.engine.installers.missing_engines",
    "ونسيتشيك_ينجين_ينستاليرس_ينستال_ميسينج_ينجينيس": "oncecheck.engine.installers.install_missing_engines",
}

ONCECHECK_CONSTS = {
    "ونسيتشيك_اوث_ابي_WEB_APP_URL": "oncecheck.auth.api.WEB_APP_URL",
    "ونسيتشيك_اوث_توكين_ستور_APP_NAME": "oncecheck.auth.token_store.APP_NAME",
    "ونسيتشيك_اوث_توكين_ستور_TOKEN_TTL_ثوانٍ": "oncecheck.auth.token_store.TOKEN_TTL_SECONDS",
    "ونسيتشيك_اوث_لوجين_WEB_APP_URL": "oncecheck.auth.login.WEB_APP_URL",
    "ونسيتشيك_روليس_تزامن_APP_NAME": "oncecheck.rules.sync.APP_NAME",
    "ونسيتشيك_روليس_تزامن_INDEX_فيلينام": "oncecheck.rules.sync.INDEX_FILENAME",
    "ونسيتشيك_روليس_تزامن_STALE_AFTER_DAYS": "oncecheck.rules.sync.STALE_AFTER_DAYS",
    "ونسيتشيك_سكانيرس_اندرويد_اندرويد_NS": "oncecheck.scanners.android.ANDROID_NS",
    "ونسيتشيك_سكانيرس_ديتيكتور_بلاتفورم_IOS": "oncecheck.scanners.detector.Platform.IOS",
    "ونسيتشيك_سكانيرس_ديتيكتور_بلاتفورم_WEB": "oncecheck.scanners.detector.Platform.WEB",
    "ونسيتشيك_سكانيرس_ديتيكتور_بلاتفورم_اندرويد": "oncecheck.scanners.detector.Platform.ANDROID",
    "ونسيتشيك_ينجين_سوبريسيونس_ريسونس_FILE": "oncecheck.engine.suppressions.REASONS_FILE",
}

IMPORT_MODULES = ['oncecheck', 'oncecheck.auth.api', 'oncecheck.auth.login', 'oncecheck.auth.token_store', 'oncecheck.benchmark.metrics', 'oncecheck.engine.advanced_analyzers', 'oncecheck.engine.config', 'oncecheck.engine.installers', 'oncecheck.engine.reporter', 'oncecheck.engine.runner', 'oncecheck.engine.suppressions', 'oncecheck.models.frameworks', 'oncecheck.rules.loader', 'oncecheck.rules.policy_map', 'oncecheck.rules.sync', 'oncecheck.scanners.android', 'oncecheck.scanners.common', 'oncecheck.scanners.detector', 'oncecheck.scanners.ios', 'oncecheck.scanners.web', 'oncecheck.ui.interactive', 'oncecheck.ui.rich_console']
IMPORT_CHECK = r"(?<![\w.])(?:oncecheck)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ONCECHECK_HELP = [
    "# oncecheck - مكتبة oncecheck للغة APL",
]

_ONCECHECK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _oncecheck_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ONCECHECK_CONSTS:
        return ONCECHECK_CONSTS[word]
    if word in ONCECHECK_FUNCS:
        return ONCECHECK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ONCECHECK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ONCECHECK_TOKEN.sub(_oncecheck_replace, text)
