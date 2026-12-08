# مكتبة oncecheck للغة APL

مكتبة oncecheck للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `oncecheck`.

## التثبيت

```
عمار مكتبة تحميل oncecheck
```

أو من داخل مشروعك:

```apl
استورد oncecheck
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `oncecheck`، فلازم تكون متسطبة:

```
pip install oncecheck
```

## الكلمات اللي بتضيفها

**106 عنصراً عربياً** (الدوال: 94، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ونسيتشيك_اوث_ابي_بروسيس_فيندينجس` | `oncecheck.auth.api.process_findings` | دالة |
| `ونسيتشيك_اوث_ابي_بروسيس_نتيجة` | `oncecheck.auth.api.ProcessResult` | دالة |
| `ونسيتشيك_اوث_ابي_بروسيسيد_سكان` | `oncecheck.auth.api.ProcessedScan` | دالة |
| `ونسيتشيك_اوث_ابي_تشيك_سكان_كوتا` | `oncecheck.auth.api.check_scan_quota` | دالة |
| `ونسيتشيك_اوث_ابي_ريكورد_سكان` | `oncecheck.auth.api.record_scan` | دالة |
| `ونسيتشيك_اوث_ابي_كوتا_نتيجة` | `oncecheck.auth.api.QuotaResult` | دالة |
| `ونسيتشيك_اوث_ابي_نورماليز_كوتا_نتيجة` | `oncecheck.auth.api.normalize_quota_result` | دالة |
| `ونسيتشيك_اوث_توكين_ستور_امسح_توكين` | `oncecheck.auth.token_store.clear_token` | دالة |
| `ونسيتشيك_اوث_توكين_ستور_حمّل_توكين` | `oncecheck.auth.token_store.load_token` | دالة |
| `ونسيتشيك_اوث_توكين_ستور_ساف_توكين` | `oncecheck.auth.token_store.save_token` | دالة |
| `ونسيتشيك_اوث_لوجين_لوجاوت` | `oncecheck.auth.login.logout` | دالة |
| `ونسيتشيك_اوث_لوجين_لوجين_فلو` | `oncecheck.auth.login.login_flow` | دالة |
| `ونسيتشيك_اوث_لوجين_ينسور_اوثينتيكاتيد` | `oncecheck.auth.login.ensure_authenticated` | دالة |
| `ونسيتشيك_بينتشمارك_ميتريكس_تروث_تيمبلات` | `oncecheck.benchmark.metrics.truth_template` | دالة |
| `ونسيتشيك_بينتشمارك_ميتريكس_حمّل_بريديكتيونس` | `oncecheck.benchmark.metrics.load_predictions` | دالة |
| `ونسيتشيك_بينتشمارك_ميتريكس_حمّل_تروث` | `oncecheck.benchmark.metrics.load_truth` | دالة |
| `ونسيتشيك_بينتشمارك_ميتريكس_سكور` | `oncecheck.benchmark.metrics.score` | دالة |
| `ونسيتشيك_بينتشمارك_ميتريكس_صفّي_مفاتيح_حسب_بريفيكسيس` | `oncecheck.benchmark.metrics.filter_keys_by_prefixes` | دالة |
| `ونسيتشيك_بينتشمارك_ميتريكس_يفالوات_ثريشولدس` | `oncecheck.benchmark.metrics.evaluate_thresholds` | دالة |
| `ونسيتشيك_روليس_بوليسي_طبّق_ابلي_بوليسي_ميتاداتا` | `oncecheck.rules.policy_map.apply_policy_metadata` | دالة |
| `ونسيتشيك_روليس_بوليسي_طبّق_بوليسي_كلاوس_فور_رول` | `oncecheck.rules.policy_map.policy_clause_for_rule` | دالة |
| `ونسيتشيك_روليس_بوليسي_طبّق_يمباكتيد_روليس_فور_ساورسيس` | `oncecheck.rules.policy_map.impacted_rules_for_sources` | دالة |
| `ونسيتشيك_روليس_تزامن_افتراضي_بوليسي_ساورسيس` | `oncecheck.rules.sync.default_policy_sources` | دالة |
| `ونسيتشيك_روليس_تزامن_بوليسي_ساورك` | `oncecheck.rules.sync.PolicySource` | دالة |
| `ونسيتشيك_روليس_تزامن_تزامن_بوليسيس` | `oncecheck.rules.sync.sync_policies` | دالة |
| `ونسيتشيك_روليس_تزامن_جلب_بوليسي_تزامن_ستاتوس` | `oncecheck.rules.sync.get_policy_sync_status` | دالة |
| `ونسيتشيك_روليس_تزامن_جلب_ريسينت_بوليسي_تشانجيس` | `oncecheck.rules.sync.get_recent_policy_changes` | دالة |
| `ونسيتشيك_روليس_تزامن_ميب_اوتو_تزامن` | `oncecheck.rules.sync.maybe_auto_sync` | دالة |
| `ونسيتشيك_روليس_لودير_ابلي_كاتالوج_إلى_فيندينجس` | `oncecheck.rules.loader.apply_catalog_to_findings` | دالة |
| `ونسيتشيك_روليس_لودير_جلب_رول_حسب_يد` | `oncecheck.rules.loader.get_rule_by_id` | دالة |
| `ونسيتشيك_روليس_لودير_جلب_رول_فهرس` | `oncecheck.rules.loader.get_rule_index` | دالة |
| `ونسيتشيك_روليس_لودير_جلب_رول_يدس` | `oncecheck.rules.loader.get_rule_ids` | دالة |
| `ونسيتشيك_روليس_لودير_حمّل_روليس` | `oncecheck.rules.loader.load_rules` | دالة |
| `ونسيتشيك_روليس_لودير_فاليدات_روليس` | `oncecheck.rules.loader.validate_rules` | دالة |
| `ونسيتشيك_سكانيرس_اندرويد_سكان` | `oncecheck.scanners.android.scan` | دالة |
| `ونسيتشيك_سكانيرس_ديتيكتور_بلاتفورم` | `oncecheck.scanners.detector.Platform` | دالة |
| `ونسيتشيك_سكانيرس_ديتيكتور_ديتيكت_بلاتفورمس` | `oncecheck.scanners.detector.detect_platforms` | دالة |
| `ونسيتشيك_سكانيرس_ديتيكتور_ديتيكتيون_نتيجة` | `oncecheck.scanners.detector.DetectionResult` | دالة |
| `ونسيتشيك_سكانيرس_كومون_سكان` | `oncecheck.scanners.common.scan` | دالة |
| `ونسيتشيك_سكانيرس_ويب_سكان` | `oncecheck.scanners.web.scan` | دالة |
| `ونسيتشيك_سكانيرس_يوس_سكان` | `oncecheck.scanners.ios.scan` | دالة |
| `ونسيتشيك_موديلس_فراميوركس_جلب_ريديريكت_الوليستس` | `oncecheck.models.frameworks.get_redirect_allowlists` | دالة |
| `ونسيتشيك_موديلس_فراميوركس_جلب_سانيتيزيرس` | `oncecheck.models.frameworks.get_sanitizers` | دالة |
| `ونسيتشيك_موديلس_فراميوركس_ديتيكت_ويب_فراميوركس` | `oncecheck.models.frameworks.detect_web_frameworks` | دالة |
| `ونسيتشيك_وي_ريتش_كونسول_ارو_سيليكت` | `oncecheck.ui.rich_console.arrow_select` | دالة |
| `ونسيتشيك_وي_ريتش_كونسول_برومبت_ادفانسيد_بروفيل` | `oncecheck.ui.rich_console.prompt_advanced_profile` | دالة |
| `ونسيتشيك_وي_ريتش_كونسول_برومبت_اناليسيس_نمط` | `oncecheck.ui.rich_console.prompt_analysis_mode` | دالة |
| `ونسيتشيك_وي_ريتش_كونسول_برومبت_بروجيكت_مسار` | `oncecheck.ui.rich_console.prompt_project_path` | دالة |
| `ونسيتشيك_وي_ريتش_كونسول_برومبت_بلاتفورم` | `oncecheck.ui.rich_console.prompt_platform` | دالة |
| `ونسيتشيك_وي_ريتش_كونسول_برومبت_بوست_سكان` | `oncecheck.ui.rich_console.prompt_post_scan` | دالة |
| `ونسيتشيك_وي_ريتش_كونسول_برومبت_بينتشمارك_سويت` | `oncecheck.ui.rich_console.prompt_benchmark_suite` | دالة |
| `ونسيتشيك_وي_ريتش_كونسول_برومبت_بينتشمارك_مينو` | `oncecheck.ui.rich_console.prompt_benchmark_menu` | دالة |
| `ونسيتشيك_وي_ريتش_كونسول_برومبت_تولس_مينو` | `oncecheck.ui.rich_console.prompt_tools_menu` | دالة |
| `ونسيتشيك_وي_ريتش_كونسول_برومبت_روليس_بلاتفورم` | `oncecheck.ui.rich_console.prompt_rules_platform` | دالة |
| `ونسيتشيك_وي_ريتش_كونسول_برومبت_روليس_تير` | `oncecheck.ui.rich_console.prompt_rules_tier` | دالة |
| `ونسيتشيك_وي_ريتش_كونسول_برومبت_روليس_سيفيريتي` | `oncecheck.ui.rich_console.prompt_rules_severity` | دالة |
| `ونسيتشيك_وي_ريتش_كونسول_برومبت_روليس_مينو` | `oncecheck.ui.rich_console.prompt_rules_menu` | دالة |
| `ونسيتشيك_وي_ريتش_كونسول_برومبت_ريكوير_كومبيلير_ينجين` | `oncecheck.ui.rich_console.prompt_require_compiler_engine` | دالة |
| `ونسيتشيك_وي_ريتش_كونسول_برومبت_سوبريسيونس_مينو` | `oncecheck.ui.rich_console.prompt_suppressions_menu` | دالة |
| `ونسيتشيك_وي_ريتش_كونسول_برومبت_شيل` | `oncecheck.ui.rich_console.prompt_shell` | دالة |
| `ونسيتشيك_وي_ريتش_كونسول_برومبت_كومبليتيونس_اكتيون` | `oncecheck.ui.rich_console.prompt_completions_action` | دالة |
| `ونسيتشيك_وي_ريتش_كونسول_برومبت_كونفيدينك_ثريشولد` | `oncecheck.ui.rich_console.prompt_confidence_threshold` | دالة |
| `ونسيتشيك_وي_ريتش_كونسول_برومبت_مين_مينو` | `oncecheck.ui.rich_console.prompt_main_menu` | دالة |
| `ونسيتشيك_وي_ريتش_كونسول_برومبت_يكسبورت_فورمات` | `oncecheck.ui.rich_console.prompt_export_format` | دالة |
| `ونسيتشيك_وي_ريتش_كونسول_برومبت_يكسبورت_لوكاتيون` | `oncecheck.ui.rich_console.prompt_export_location` | دالة |
| `ونسيتشيك_وي_ريتش_كونسول_برومبت_ينبوت` | `oncecheck.ui.rich_console.prompt_input` | دالة |
| `ونسيتشيك_وي_ريتش_كونسول_برومبت_ينجين_ينستال_نمط` | `oncecheck.ui.rich_console.prompt_engine_install_mode` | دالة |
| `ونسيتشيك_وي_ريتش_كونسول_برينت_ستيب_ستاتوس` | `oncecheck.ui.rich_console.print_step_status` | دالة |
| `ونسيتشيك_وي_ريتش_كونسول_برينت_سكان_نتيجة` | `oncecheck.ui.rich_console.print_scan_result` | دالة |
| `ونسيتشيك_وي_ريتش_كونسول_برينت_فوتير` | `oncecheck.ui.rich_console.print_footer` | دالة |
| `ونسيتشيك_وي_ريتش_كونسول_برينت_هيدير` | `oncecheck.ui.rich_console.print_header` | دالة |
| `ونسيتشيك_وي_ريتش_كونسول_برينت_ويلكوم` | `oncecheck.ui.rich_console.print_welcome` | دالة |
| `ونسيتشيك_وي_ينتيراكتيف_شو_ينتيراكتيف` | `oncecheck.ui.interactive.show_interactive` | دالة |
| `ونسيتشيك_ينجين_إعداد_سكان_إعداد` | `oncecheck.engine.config.ScanConfig` | دالة |
| `ونسيتشيك_ينجين_إعداد_سكان_إعداد_جلب_سيفيريتي` | `oncecheck.engine.config.ScanConfig.get_severity` | دالة |
| `ونسيتشيك_ينجين_إعداد_سكان_إعداد_صفّي_فيندينجس` | `oncecheck.engine.config.ScanConfig.filter_findings` | دالة |
| `ونسيتشيك_ينجين_إعداد_سكان_إعداد_هل_سوبريسيد` | `oncecheck.engine.config.ScanConfig.is_suppressed` | دالة |
| `ونسيتشيك_ينجين_ادفانسيد_اناليزيرس_افيلابل_ينجينيس` | `oncecheck.engine.advanced_analyzers.available_engines` | دالة |
| `ونسيتشيك_ينجين_ادفانسيد_اناليزيرس_ديتيكتيد_لانجواجيس` | `oncecheck.engine.advanced_analyzers.detected_languages` | دالة |
| `ونسيتشيك_ينجين_ادفانسيد_اناليزيرس_شغّل_ادفانسيد_اناليسيس` | `oncecheck.engine.advanced_analyzers.run_advanced_analysis` | دالة |
| `ونسيتشيك_ينجين_ادفانسيد_اناليزيرس_شغّل_سيمجريب` | `oncecheck.engine.advanced_analyzers.run_semgrep` | دالة |
| `ونسيتشيك_ينجين_ادفانسيد_اناليزيرس_شغّل_كوديقل` | `oncecheck.engine.advanced_analyzers.run_codeql` | دالة |
| `ونسيتشيك_ينجين_رونير_سكان_نتيجة` | `oncecheck.engine.runner.ScanResult` | دالة |
| `ونسيتشيك_ينجين_رونير_سكان_نتيجة_إلى_قاموس` | `oncecheck.engine.runner.ScanResult.to_dict` | دالة |
| `ونسيتشيك_ينجين_رونير_شغّل_سكان` | `oncecheck.engine.runner.run_scan` | دالة |
| `ونسيتشيك_ينجين_رونير_فيندينج` | `oncecheck.engine.runner.Finding` | دالة |
| `ونسيتشيك_ينجين_ريبورتير_يكسبورت_جسون` | `oncecheck.engine.reporter.export_json` | دالة |
| `ونسيتشيك_ينجين_ريبورتير_يكسبورت_ساريف` | `oncecheck.engine.reporter.export_sarif` | دالة |
| `ونسيتشيك_ينجين_ريبورتير_يكسبورت_نص` | `oncecheck.engine.reporter.export_text` | دالة |
| `ونسيتشيك_ينجين_سوبريسيونس_أضف_سوبريسيون` | `oncecheck.engine.suppressions.add_suppression` | دالة |
| `ونسيتشيك_ينجين_سوبريسيونس_جلب_سوبريسيون_ريسونس` | `oncecheck.engine.suppressions.get_suppression_reasons` | دالة |
| `ونسيتشيك_ينجين_سوبريسيونس_قائمة_سوبريسيونس` | `oncecheck.engine.suppressions.list_suppressions` | دالة |
| `ونسيتشيك_ينجين_ينستاليرس_ميسينج_ينجينيس` | `oncecheck.engine.installers.missing_engines` | دالة |
| `ونسيتشيك_ينجين_ينستاليرس_ينستال_ميسينج_ينجينيس` | `oncecheck.engine.installers.install_missing_engines` | دالة |
| `ونسيتشيك_اوث_ابي_WEB_APP_URL` | `oncecheck.auth.api.WEB_APP_URL` | ثابت |
| `ونسيتشيك_اوث_توكين_ستور_APP_NAME` | `oncecheck.auth.token_store.APP_NAME` | ثابت |
| `ونسيتشيك_اوث_توكين_ستور_TOKEN_TTL_ثوانٍ` | `oncecheck.auth.token_store.TOKEN_TTL_SECONDS` | ثابت |
| `ونسيتشيك_اوث_لوجين_WEB_APP_URL` | `oncecheck.auth.login.WEB_APP_URL` | ثابت |
| `ونسيتشيك_روليس_تزامن_APP_NAME` | `oncecheck.rules.sync.APP_NAME` | ثابت |
| `ونسيتشيك_روليس_تزامن_INDEX_فيلينام` | `oncecheck.rules.sync.INDEX_FILENAME` | ثابت |
| `ونسيتشيك_روليس_تزامن_STALE_AFTER_DAYS` | `oncecheck.rules.sync.STALE_AFTER_DAYS` | ثابت |
| `ونسيتشيك_سكانيرس_اندرويد_اندرويد_NS` | `oncecheck.scanners.android.ANDROID_NS` | ثابت |
| `ونسيتشيك_سكانيرس_ديتيكتور_بلاتفورم_IOS` | `oncecheck.scanners.detector.Platform.IOS` | ثابت |
| `ونسيتشيك_سكانيرس_ديتيكتور_بلاتفورم_WEB` | `oncecheck.scanners.detector.Platform.WEB` | ثابت |
| `ونسيتشيك_سكانيرس_ديتيكتور_بلاتفورم_اندرويد` | `oncecheck.scanners.detector.Platform.ANDROID` | ثابت |
| `ونسيتشيك_ينجين_سوبريسيونس_ريسونس_FILE` | `oncecheck.engine.suppressions.REASONS_FILE` | ثابت |
