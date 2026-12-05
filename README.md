# مكتبة feu للغة APL

مكتبة feu للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `feu`.

## التثبيت

```
عمار مكتبة تحميل feu
```

أو من داخل مشروعك:

```apl
استورد feu
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `feu`، فلازم تكون متسطبة:

```
pip install feu
```

## الكلمات اللي بتضيفها

**174 عنصراً عربياً** (الدوال: 142، الثوابت: 32).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فيو_بينتشمارك_تريند_جد_ريجريسيونس` | `feu.benchmark.trend.find_regressions` | دالة |
| `فيو_بينتشمارك_تريند_ريجريسيون` | `feu.benchmark.trend.Regression` | دالة |
| `فيو_بينتشمارك_رونس_برون_رونس` | `feu.benchmark.runs.prune_runs` | دالة |
| `فيو_بينتشمارك_رونس_حمّل_رونس` | `feu.benchmark.runs.load_runs` | دالة |
| `فيو_بينتشمارك_رونس_شغّل` | `feu.benchmark.runs.Run` | دالة |
| `فيو_بينتشمارك_ريبورت_تريند_ريبورت` | `feu.benchmark.report.TrendReport` | دالة |
| `فيو_بينتشمارك_ريبورت_ماك_ريبورت` | `feu.benchmark.report.make_report` | دالة |
| `فيو_جيثوب_اوث_بويلد_جيثوب_هيديرس` | `feu.github.auth.build_github_headers` | دالة |
| `فيو_جيثوب_ريبوس_ديسبلي_ريبوس_سوماري` | `feu.github.repos.display_repos_summary` | دالة |
| `فيو_جيثوب_سورتينج_رتّب_ريبوس_حسب_مفتاح` | `feu.github.sorting.sort_repos_by_key` | دالة |
| `فيو_فيرسيون_باكاج_فيتش_باكاج_فيرسيونس` | `feu.version.package.fetch_package_versions` | دالة |
| `فيو_فيرسيون_باكاج_فيتش_فيرسيونس` | `feu.version.package.fetch_versions` | دالة |
| `فيو_فيرسيون_باكاج_فيتش_لاتيست_ستابل_فيرسيون` | `feu.version.package.fetch_latest_stable_version` | دالة |
| `فيو_فيرسيون_باكاج_فيتش_لاتيست_فيرسيون` | `feu.version.package.fetch_latest_version` | دالة |
| `فيو_فيرسيون_باكاج_فيتش_لاتيست_فيرسيونس` | `feu.version.package.fetch_latest_versions` | دالة |
| `فيو_فيرسيون_باكاج_فيتش_لاتيست_ماجور_فيرسيونس_طبّق` | `feu.version.package.fetch_latest_major_versions_map` | دالة |
| `فيو_فيرسيون_باكاج_فيتش_لاتيست_مينور_فيرسيونس_طبّق` | `feu.version.package.fetch_latest_minor_versions_map` | دالة |
| `فيو_فيرسيون_باوند_باكاج_باوندس` | `feu.version.bound.PackageBounds` | دالة |
| `فيو_فيرسيون_باوند_جلب_باكاج_باوندس` | `feu.version.bound.get_package_bounds` | دالة |
| `فيو_فيرسيون_باوند_قسّم_باكاج_باوندس` | `feu.version.bound.partition_package_bounds` | دالة |
| `فيو_فيرسيون_بيبروجيكت_اقرأ_بيبروجيكت_باكاج_باوندس` | `feu.version.pyproject.read_pyproject_package_bounds` | دالة |
| `فيو_فيرسيون_بيبروجيكت_اقرأ_بيبروجيكت_باوندس` | `feu.version.pyproject.read_pyproject_bounds` | دالة |
| `فيو_فيرسيون_بيبروجيكت_اقرأ_بيبروجيكت_ديبيندينسيس` | `feu.version.pyproject.read_pyproject_dependencies` | دالة |
| `فيو_فيرسيون_بيبروجيكت_اقرأ_بيبروجيكت_وبتيونال_ديبيندينسيس` | `feu.version.pyproject.read_pyproject_optional_dependencies` | دالة |
| `فيو_فيرسيون_بيبي_بيبي_بروجيكت` | `feu.version.pypi.PypiProject` | دالة |
| `فيو_فيرسيون_بيبي_بيبي_ملف` | `feu.version.pypi.PypiFile` | دالة |
| `فيو_فيرسيون_بيبي_فيتش_بيبي_بروجيكت` | `feu.version.pypi.fetch_pypi_project` | دالة |
| `فيو_فيرسيون_بيبي_فيتش_بيبي_ريكويريس_بيثون` | `feu.version.pypi.fetch_pypi_requires_python` | دالة |
| `فيو_فيرسيون_بيبي_فيتش_بيبي_فيرسيونس` | `feu.version.pypi.fetch_pypi_versions` | دالة |
| `فيو_فيرسيون_بيبي_فيتش_بيبي_وهيل_فيليناميس` | `feu.version.pypi.fetch_pypi_wheel_filenames` | دالة |
| `فيو_فيرسيون_رونتيم_جلب_باكاج_فيرسيون` | `feu.version.runtime.get_package_version` | دالة |
| `فيو_فيرسيون_ريكويست_بارس_فيرسيون_ريكويست` | `feu.version.request.parse_version_request` | دالة |
| `فيو_فيرسيون_ريكويست_فيرسيون_ريكويست` | `feu.version.request.VersionRequest` | دالة |
| `فيو_فيرسيون_ريكويست_فيرسيون_ريكويست_مطابقات` | `feu.version.request.VersionRequest.matches` | دالة |
| `فيو_فيرسيون_ريكويست_فيرسيون_ريكويست_ينتيريلي_بيلو` | `feu.version.request.VersionRequest.entirely_below` | دالة |
| `فيو_فيرسيون_فيلتيرينج_صفّي_آخر_ن_فيرسيونس` | `feu.version.filtering.filter_last_n_versions` | دالة |
| `فيو_فيرسيون_فيلتيرينج_صفّي_ستابل_فيرسيونس` | `feu.version.filtering.filter_stable_versions` | دالة |
| `فيو_فيرسيون_فيلتيرينج_صفّي_فاليد_فيرسيونس` | `feu.version.filtering.filter_valid_versions` | دالة |
| `فيو_فيرسيون_فيلتيرينج_صفّي_مدى_فيرسيونس` | `feu.version.filtering.filter_range_versions` | دالة |
| `فيو_فيرسيون_فيلتيرينج_صفّي_يفيري_ن_فيرسيونس` | `feu.version.filtering.filter_every_n_versions` | دالة |
| `فيو_فيرسيون_فيلتيرينج_فريد_فيرسيونس` | `feu.version.filtering.unique_versions` | دالة |
| `فيو_فيرسيون_فيلتيرينج_لاتيست_ماجور_فيرسيونس` | `feu.version.filtering.latest_major_versions` | دالة |
| `فيو_فيرسيون_فيلتيرينج_لاتيست_مينور_فيرسيونس` | `feu.version.filtering.latest_minor_versions` | دالة |
| `فيو_فيرسيون_كومباريسون_رتّب_فيرسيونس` | `feu.version.comparison.sort_versions` | دالة |
| `فيو_فيرسيون_كومباريسون_كومبار_فيرسيون` | `feu.version.comparison.compare_version` | دالة |
| `فيو_فيرسيون_كومباريسون_لاتيست_فيرسيون` | `feu.version.comparison.latest_version` | دالة |
| `فيو_كلي_تارجيت_خيارات` | `feu.cli.target_options` | دالة |
| `فيو_كومبات_تارجيت_تارجيت` | `feu.compat.target.Target` | دالة |
| `فيو_كومبات_تارجيت_ريسولف_تارجيت` | `feu.compat.target.resolve_target` | دالة |
| `فيو_كومبات_ديسبلي_شو_كومبات_تارجيتس` | `feu.compat.display.show_compat_targets` | دالة |
| `فيو_كومبات_ديسكوفير_بينيد_ديبيندينسي` | `feu.compat.discover.PinnedDependency` | دالة |
| `فيو_كومبات_ديسكوفير_تاجس_طابق_بالضبط` | `feu.compat.discover.tags_match_exactly` | دالة |
| `فيو_كومبات_ديسكوفير_جمّع_ينتو_رانجيس` | `feu.compat.discover.group_into_ranges` | دالة |
| `فيو_كومبات_ديسكوفير_ديسكوفير_كومبات_تارجيتس` | `feu.compat.discover.discover_compat_targets` | دالة |
| `فيو_كومبات_ديسكوفير_ديسكوفيري` | `feu.compat.discover.Discovery` | دالة |
| `فيو_كومبات_ديسكوفير_سام_فيرسيون` | `feu.compat.discover.SameVersion` | دالة |
| `فيو_كومبات_ديسكوفير_فيتش_كنون_فيرسيونس` | `feu.compat.discover.fetch_known_versions` | دالة |
| `فيو_كومبات_ديسكوفير_هل_كومباتيبل` | `feu.compat.discover.is_compatible` | دالة |
| `فيو_كومبات_ريجيستري_باكاج_بيانات` | `feu.compat.registry.PackageData` | دالة |
| `فيو_كومبات_ريجيستري_بيانات_لودير` | `feu.compat.registry.DataLoader` | دالة |
| `فيو_كومبات_ريجيستري_بيانات_لودير_باكاجيس` | `feu.compat.registry.DataLoader.packages` | دالة |
| `فيو_كومبات_ريجيستري_بيانات_لودير_حمّل` | `feu.compat.registry.DataLoader.load` | دالة |
| `فيو_كومبات_ريجيستري_فيرسيون_مدى` | `feu.compat.registry.VersionRange` | دالة |
| `فيو_كومبات_ريجيستري_كومبات_ريجيستري` | `feu.compat.registry.CompatRegistry` | دالة |
| `فيو_كومبات_ريجيستري_كومبات_ريجيستري_باكاجيس` | `feu.compat.registry.CompatRegistry.packages` | دالة |
| `فيو_كومبات_ريجيستري_كومبات_ريجيستري_جد_كلوسيست_فيرسيون` | `feu.compat.registry.CompatRegistry.find_closest_version` | دالة |
| `فيو_كومبات_ريجيستري_كومبات_ريجيستري_جلب_إعداد` | `feu.compat.registry.CompatRegistry.get_config` | دالة |
| `فيو_كومبات_ريجيستري_كومبات_ريجيستري_جلب_فيرسيون_رانجيس` | `feu.compat.registry.CompatRegistry.get_version_ranges` | دالة |
| `فيو_كومبات_ريجيستري_كومبات_ريجيستري_جلب_كومباتيبل_فيرسيونس` | `feu.compat.registry.CompatRegistry.get_compatible_versions` | دالة |
| `فيو_كومبات_ريجيستري_كومبات_ريجيستري_ريجيستير` | `feu.compat.registry.CompatRegistry.register` | دالة |
| `فيو_كومبات_ريجيستري_كومبات_ريجيستري_ريجيستير_فيرسيونس` | `feu.compat.registry.CompatRegistry.register_versions` | دالة |
| `فيو_كومبات_ريجيستري_كومبات_ريجيستري_ريجيستير_كثير` | `feu.compat.registry.CompatRegistry.register_many` | دالة |
| `فيو_كومبات_ريجيستري_كومبات_ريجيستري_هل_فاليد_فيرسيون` | `feu.compat.registry.CompatRegistry.is_valid_version` | دالة |
| `فيو_كومبات_ريجيستري_كومبات_ريجيستري_هل_ونسوبورتيد` | `feu.compat.registry.CompatRegistry.is_unsupported` | دالة |
| `فيو_كومبات_ريجيستري_كومبات_ريجيستري_يملك_باكاج` | `feu.compat.registry.CompatRegistry.has_package` | دالة |
| `فيو_كومبات_ريجيستري_ونسوبورتيد_فيرسيون_خطأ` | `feu.compat.registry.UnsupportedVersionError` | دالة |
| `فيو_كومبات_شيبيد_بارس_باكاج_بيانات` | `feu.compat.shipped.parse_package_data` | دالة |
| `فيو_كومبات_شيبيد_شيبيد_بيانات` | `feu.compat.shipped.ShippedData` | دالة |
| `فيو_كومبات_شيبيد_شيبيد_بيانات_باكاجيس` | `feu.compat.shipped.ShippedData.packages` | دالة |
| `فيو_كومبات_شيبيد_شيبيد_بيانات_حمّل` | `feu.compat.shipped.ShippedData.load` | دالة |
| `فيو_كومبات_شيبيد_فورمات_باكاج_بيانات` | `feu.compat.shipped.format_package_data` | دالة |
| `فيو_كومبات_وهيل_تاجس_بارس_وهيل_فيلينام` | `feu.compat.wheel_tags.parse_wheel_filename` | دالة |
| `فيو_كومبات_وهيل_تاجس_وهيل_تاج` | `feu.compat.wheel_tags.WheelTag` | دالة |
| `فيو_كومبات_ينتيرفاك_جد_كلوسيست_فيرسيون` | `feu.compat.interface.find_closest_version` | دالة |
| `فيو_كومبات_ينتيرفاك_جلب_كومباتيبل_فيرسيونس` | `feu.compat.interface.get_compatible_versions` | دالة |
| `فيو_كومبات_ينتيرفاك_ريجيستير_كومبات` | `feu.compat.interface.register_compat` | دالة |
| `فيو_كومبات_ينتيرفاك_هل_فاليد_فيرسيون` | `feu.compat.interface.is_valid_version` | دالة |
| `فيو_لوكال_جيت_جلب_آخر_تاج_اسم` | `feu.local_git.get_last_tag_name` | دالة |
| `فيو_لوكال_جيت_جلب_آخر_فيرسيون_تاج_اسم` | `feu.local_git.get_last_version_tag_name` | دالة |
| `فيو_لوكال_جيت_جلب_تاجس` | `feu.local_git.get_tags` | دالة |
| `فيو_وتيلس_باكاج_باكاج_سبيك` | `feu.utils.package.PackageSpec` | دالة |
| `فيو_وتيلس_باكاج_باكاج_سبيك_إلى_ريكويريمينت` | `feu.utils.package.PackageSpec.to_requirement` | دالة |
| `فيو_وتيلس_باكاج_باكاج_سبيك_ويث_فيرسيون` | `feu.utils.package.PackageSpec.with_version` | دالة |
| `فيو_وتيلس_بلاتفورم_جلب_بيثون_فيرسيون` | `feu.utils.platform.get_python_version` | دالة |
| `فيو_وتيلس_بلاتفورم_جلب_كورينت_ارتش` | `feu.utils.platform.get_current_arch` | دالة |
| `فيو_وتيلس_بلاتفورم_جلب_كورينت_وس` | `feu.utils.platform.get_current_os` | دالة |
| `فيو_وتيلس_بلاتفورم_هل_فري_ثريديد` | `feu.utils.platform.is_free_threaded` | دالة |
| `فيو_وتيلس_ريجيستري_ريجيستري` | `feu.utils.registry.Registry` | دالة |
| `فيو_وتيلس_ريجيستري_ريجيستري_جد` | `feu.utils.registry.Registry.find` | دالة |
| `فيو_وتيلس_ريجيستري_ريجيستري_جلب` | `feu.utils.registry.Registry.get` | دالة |
| `فيو_وتيلس_ريجيستري_ريجيستري_ريجيستير` | `feu.utils.registry.Registry.register` | دالة |
| `فيو_وتيلس_ريجيستري_ريجيستري_ريجيستير_كثير` | `feu.utils.registry.Registry.register_many` | دالة |
| `فيو_وتيلس_ريجيستري_ريجيستري_مفاتيح` | `feu.utils.registry.Registry.keys` | دالة |
| `فيو_وتيلس_كوماند_شغّل_كوماند` | `feu.utils.command.run_command` | دالة |
| `فيو_وتيلس_مابينج_رتّب_حسب_قيم` | `feu.utils.mapping.sort_by_values` | دالة |
| `فيو_وتيلس_مابينج_رتّب_حسب_مفاتيح` | `feu.utils.mapping.sort_by_keys` | دالة |
| `فيو_وتيلس_هتب_فيتش_بيانات` | `feu.utils.http.fetch_data` | دالة |
| `فيو_وتيلس_هتب_فيتش_ريسبونس` | `feu.utils.http.fetch_response` | دالة |
| `فيو_وتيلس_يو_جينيرات_فريد_تمب_مسار` | `feu.utils.io.generate_unique_tmp_path` | دالة |
| `فيو_وتيلس_يو_حمّل_جسون` | `feu.utils.io.load_json` | دالة |
| `فيو_وتيلس_يو_ساف_جسون` | `feu.utils.io.save_json` | دالة |
| `فيو_يمبورتس_باكاج_افيلابيليتي_ذاكرة_مؤقتة` | `feu.imports.package.availability_cache` | دالة |
| `فيو_يمبورتس_باكاج_امسح_افيلابيليتي_كاتشيس` | `feu.imports.package.clear_availability_caches` | دالة |
| `فيو_يمبورتس_باكاج_تشيك_باكاج` | `feu.imports.package.check_package` | دالة |
| `فيو_يمبورتس_باكاج_ريس_باكاج_ميسينج_خطأ` | `feu.imports.package.raise_package_missing_error` | دالة |
| `فيو_يمبورتس_باكاج_ميسينج_باكاج_خطأ` | `feu.imports.package.MissingPackageError` | دالة |
| `فيو_يمبورتس_كسول_كسول_يكسبورتس` | `feu.imports.lazy.lazy_exports` | دالة |
| `فيو_يمبورتس_وبتيونال_تشيك_جيت` | `feu.imports.optional.check_git` | دالة |
| `فيو_يمبورتس_وبتيونال_تشيك_ريتش` | `feu.imports.optional.check_rich` | دالة |
| `فيو_يمبورتس_وبتيونال_تشيك_ريكويستس` | `feu.imports.optional.check_requests` | دالة |
| `فيو_يمبورتس_وبتيونال_تشيك_كليك` | `feu.imports.optional.check_click` | دالة |
| `فيو_ينستال_ابي_ينستال_باكاج` | `feu.install.api.install_package` | دالة |
| `فيو_ينستال_ابي_ينستال_باكاج_كلوسيست_فيرسيون` | `feu.install.api.install_package_closest_version` | دالة |
| `فيو_ينستال_ريسولفير_افتراضي_ريسولفير` | `feu.install.resolver.default_resolver` | دالة |
| `فيو_ينستال_ريسولفير_جاكس_ريسولفير` | `feu.install.resolver.jax_resolver` | دالة |
| `فيو_ينستال_ريسولفير_ريجيستير_ريسولفير` | `feu.install.resolver.register_resolver` | دالة |
| `فيو_ينستال_ريسولفير_ريسولف` | `feu.install.resolver.resolve` | دالة |
| `فيو_ينستال_ريسولفير_نومبي_2_ريسولفير` | `feu.install.resolver.numpy2_resolver` | دالة |
| `فيو_ينستال_كل_فيرسيونس_جلب_ينستالابل_فيرسيونس` | `feu.install.all_versions.get_installable_versions` | دالة |
| `فيو_ينستال_كل_فيرسيونس_ينستال_كل_فيرسيونس` | `feu.install.all_versions.install_all_versions` | دالة |
| `فيو_ينستال_كل_فيرسيونس_ينستال_نتيجة` | `feu.install.all_versions.InstallResult` | دالة |
| `فيو_ينستال_ينستالير_بيب_ينستالير` | `feu.install.installer.PipInstaller` | دالة |
| `فيو_ينستال_ينستالير_بيب_ينستالير_تشيك_افيلابل` | `feu.install.installer.PipInstaller.check_available` | دالة |
| `فيو_ينستال_ينستالير_ريجيستير_ينستالير` | `feu.install.installer.register_installer` | دالة |
| `فيو_ينستال_ينستالير_نورماليز_ارجومينتس` | `feu.install.installer.normalize_arguments` | دالة |
| `فيو_ينستال_ينستالير_وف_ينستالير` | `feu.install.installer.UvInstaller` | دالة |
| `فيو_ينستال_ينستالير_وف_ينستالير_تشيك_افيلابل` | `feu.install.installer.UvInstaller.check_available` | دالة |
| `فيو_ينستال_ينستالير_ينستالير` | `feu.install.installer.Installer` | دالة |
| `فيو_ينستال_ينستالير_ينستالير_تشيك_افيلابل` | `feu.install.installer.Installer.check_available` | دالة |
| `فيو_ينستال_ينستالير_ينستالير_سبيك` | `feu.install.installer.InstallerSpec` | دالة |
| `فيو_ينستال_ينستالير_ينستالير_كوماند` | `feu.install.installer.Installer.command` | دالة |
| `فيو_ينستال_ينستالير_ينستالير_ينستال` | `feu.install.installer.Installer.install` | دالة |
| `فيو_TYPE_تشيكينج` | `feu.TYPE_CHECKING` | ثابت |
| `فيو_بينتشمارك_تريند_TYPE_تشيكينج` | `feu.benchmark.trend.TYPE_CHECKING` | ثابت |
| `فيو_بينتشمارك_رونس_TYPE_تشيكينج` | `feu.benchmark.runs.TYPE_CHECKING` | ثابت |
| `فيو_بينتشمارك_رونس_نتيجة_باتيرن` | `feu.benchmark.runs.RESULT_PATTERN` | ثابت |
| `فيو_بينتشمارك_ريبورت_TYPE_تشيكينج` | `feu.benchmark.report.TYPE_CHECKING` | ثابت |
| `فيو_بينتشمارك_ريبورت_سباركس` | `feu.benchmark.report.SPARKS` | ثابت |
| `فيو_جيثوب_ريبوس_TYPE_تشيكينج` | `feu.github.repos.TYPE_CHECKING` | ثابت |
| `فيو_جيثوب_سورتينج_TYPE_تشيكينج` | `feu.github.sorting.TYPE_CHECKING` | ثابت |
| `فيو_جيثوب_ميتاداتا_TYPE_تشيكينج` | `feu.github.metadata.TYPE_CHECKING` | ثابت |
| `فيو_فيرسيون_باكاج_TYPE_تشيكينج` | `feu.version.package.TYPE_CHECKING` | ثابت |
| `فيو_فيرسيون_باوند_TYPE_تشيكينج` | `feu.version.bound.TYPE_CHECKING` | ثابت |
| `فيو_فيرسيون_بيبي_TYPE_تشيكينج` | `feu.version.pypi.TYPE_CHECKING` | ثابت |
| `فيو_فيرسيون_فيلتيرينج_TYPE_تشيكينج` | `feu.version.filtering.TYPE_CHECKING` | ثابت |
| `فيو_فيرسيون_كومباريسون_TYPE_تشيكينج` | `feu.version.comparison.TYPE_CHECKING` | ثابت |
| `فيو_كلي_TYPE_تشيكينج` | `feu.cli.TYPE_CHECKING` | ثابت |
| `فيو_كومبات_ديسبلي_TYPE_تشيكينج` | `feu.compat.display.TYPE_CHECKING` | ثابت |
| `فيو_كومبات_ديسكوفير_TYPE_تشيكينج` | `feu.compat.discover.TYPE_CHECKING` | ثابت |
| `فيو_كومبات_ريجيستري_TYPE_تشيكينج` | `feu.compat.registry.TYPE_CHECKING` | ثابت |
| `فيو_كومبات_شيبيد_TYPE_تشيكينج` | `feu.compat.shipped.TYPE_CHECKING` | ثابت |
| `فيو_كومبات_ينتيرفاك_TYPE_تشيكينج` | `feu.compat.interface.TYPE_CHECKING` | ثابت |
| `فيو_لوكال_جيت_TYPE_تشيكينج` | `feu.local_git.TYPE_CHECKING` | ثابت |
| `فيو_وتيلس_باكاج_TYPE_تشيكينج` | `feu.utils.package.TYPE_CHECKING` | ثابت |
| `فيو_وتيلس_ريجيستري_TYPE_تشيكينج` | `feu.utils.registry.TYPE_CHECKING` | ثابت |
| `فيو_وتيلس_كوماند_TYPE_تشيكينج` | `feu.utils.command.TYPE_CHECKING` | ثابت |
| `فيو_وتيلس_مابينج_TYPE_تشيكينج` | `feu.utils.mapping.TYPE_CHECKING` | ثابت |
| `فيو_وتيلس_هتب_TYPE_تشيكينج` | `feu.utils.http.TYPE_CHECKING` | ثابت |
| `فيو_يمبورتس_باكاج_TYPE_تشيكينج` | `feu.imports.package.TYPE_CHECKING` | ثابت |
| `فيو_يمبورتس_كسول_TYPE_تشيكينج` | `feu.imports.lazy.TYPE_CHECKING` | ثابت |
| `فيو_ينستال_ابي_TYPE_تشيكينج` | `feu.install.api.TYPE_CHECKING` | ثابت |
| `فيو_ينستال_ريسولفير_TYPE_تشيكينج` | `feu.install.resolver.TYPE_CHECKING` | ثابت |
| `فيو_ينستال_كل_فيرسيونس_TYPE_تشيكينج` | `feu.install.all_versions.TYPE_CHECKING` | ثابت |
| `فيو_ينستال_ينستالير_TYPE_تشيكينج` | `feu.install.installer.TYPE_CHECKING` | ثابت |
