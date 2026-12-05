"""مولّد تلقائياً — مكتبة feu لـ APL.

مكتبة feu للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية feu، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FEU_FUNCS = {
    "فيو_بينتشمارك_تريند_جد_ريجريسيونس": "feu.benchmark.trend.find_regressions",
    "فيو_بينتشمارك_تريند_ريجريسيون": "feu.benchmark.trend.Regression",
    "فيو_بينتشمارك_رونس_برون_رونس": "feu.benchmark.runs.prune_runs",
    "فيو_بينتشمارك_رونس_حمّل_رونس": "feu.benchmark.runs.load_runs",
    "فيو_بينتشمارك_رونس_شغّل": "feu.benchmark.runs.Run",
    "فيو_بينتشمارك_ريبورت_تريند_ريبورت": "feu.benchmark.report.TrendReport",
    "فيو_بينتشمارك_ريبورت_ماك_ريبورت": "feu.benchmark.report.make_report",
    "فيو_جيثوب_اوث_بويلد_جيثوب_هيديرس": "feu.github.auth.build_github_headers",
    "فيو_جيثوب_ريبوس_ديسبلي_ريبوس_سوماري": "feu.github.repos.display_repos_summary",
    "فيو_جيثوب_سورتينج_رتّب_ريبوس_حسب_مفتاح": "feu.github.sorting.sort_repos_by_key",
    "فيو_فيرسيون_باكاج_فيتش_باكاج_فيرسيونس": "feu.version.package.fetch_package_versions",
    "فيو_فيرسيون_باكاج_فيتش_فيرسيونس": "feu.version.package.fetch_versions",
    "فيو_فيرسيون_باكاج_فيتش_لاتيست_ستابل_فيرسيون": "feu.version.package.fetch_latest_stable_version",
    "فيو_فيرسيون_باكاج_فيتش_لاتيست_فيرسيون": "feu.version.package.fetch_latest_version",
    "فيو_فيرسيون_باكاج_فيتش_لاتيست_فيرسيونس": "feu.version.package.fetch_latest_versions",
    "فيو_فيرسيون_باكاج_فيتش_لاتيست_ماجور_فيرسيونس_طبّق": "feu.version.package.fetch_latest_major_versions_map",
    "فيو_فيرسيون_باكاج_فيتش_لاتيست_مينور_فيرسيونس_طبّق": "feu.version.package.fetch_latest_minor_versions_map",
    "فيو_فيرسيون_باوند_باكاج_باوندس": "feu.version.bound.PackageBounds",
    "فيو_فيرسيون_باوند_جلب_باكاج_باوندس": "feu.version.bound.get_package_bounds",
    "فيو_فيرسيون_باوند_قسّم_باكاج_باوندس": "feu.version.bound.partition_package_bounds",
    "فيو_فيرسيون_بيبروجيكت_اقرأ_بيبروجيكت_باكاج_باوندس": "feu.version.pyproject.read_pyproject_package_bounds",
    "فيو_فيرسيون_بيبروجيكت_اقرأ_بيبروجيكت_باوندس": "feu.version.pyproject.read_pyproject_bounds",
    "فيو_فيرسيون_بيبروجيكت_اقرأ_بيبروجيكت_ديبيندينسيس": "feu.version.pyproject.read_pyproject_dependencies",
    "فيو_فيرسيون_بيبروجيكت_اقرأ_بيبروجيكت_وبتيونال_ديبيندينسيس": "feu.version.pyproject.read_pyproject_optional_dependencies",
    "فيو_فيرسيون_بيبي_بيبي_بروجيكت": "feu.version.pypi.PypiProject",
    "فيو_فيرسيون_بيبي_بيبي_ملف": "feu.version.pypi.PypiFile",
    "فيو_فيرسيون_بيبي_فيتش_بيبي_بروجيكت": "feu.version.pypi.fetch_pypi_project",
    "فيو_فيرسيون_بيبي_فيتش_بيبي_ريكويريس_بيثون": "feu.version.pypi.fetch_pypi_requires_python",
    "فيو_فيرسيون_بيبي_فيتش_بيبي_فيرسيونس": "feu.version.pypi.fetch_pypi_versions",
    "فيو_فيرسيون_بيبي_فيتش_بيبي_وهيل_فيليناميس": "feu.version.pypi.fetch_pypi_wheel_filenames",
    "فيو_فيرسيون_رونتيم_جلب_باكاج_فيرسيون": "feu.version.runtime.get_package_version",
    "فيو_فيرسيون_ريكويست_بارس_فيرسيون_ريكويست": "feu.version.request.parse_version_request",
    "فيو_فيرسيون_ريكويست_فيرسيون_ريكويست": "feu.version.request.VersionRequest",
    "فيو_فيرسيون_ريكويست_فيرسيون_ريكويست_مطابقات": "feu.version.request.VersionRequest.matches",
    "فيو_فيرسيون_ريكويست_فيرسيون_ريكويست_ينتيريلي_بيلو": "feu.version.request.VersionRequest.entirely_below",
    "فيو_فيرسيون_فيلتيرينج_صفّي_آخر_ن_فيرسيونس": "feu.version.filtering.filter_last_n_versions",
    "فيو_فيرسيون_فيلتيرينج_صفّي_ستابل_فيرسيونس": "feu.version.filtering.filter_stable_versions",
    "فيو_فيرسيون_فيلتيرينج_صفّي_فاليد_فيرسيونس": "feu.version.filtering.filter_valid_versions",
    "فيو_فيرسيون_فيلتيرينج_صفّي_مدى_فيرسيونس": "feu.version.filtering.filter_range_versions",
    "فيو_فيرسيون_فيلتيرينج_صفّي_يفيري_ن_فيرسيونس": "feu.version.filtering.filter_every_n_versions",
    "فيو_فيرسيون_فيلتيرينج_فريد_فيرسيونس": "feu.version.filtering.unique_versions",
    "فيو_فيرسيون_فيلتيرينج_لاتيست_ماجور_فيرسيونس": "feu.version.filtering.latest_major_versions",
    "فيو_فيرسيون_فيلتيرينج_لاتيست_مينور_فيرسيونس": "feu.version.filtering.latest_minor_versions",
    "فيو_فيرسيون_كومباريسون_رتّب_فيرسيونس": "feu.version.comparison.sort_versions",
    "فيو_فيرسيون_كومباريسون_كومبار_فيرسيون": "feu.version.comparison.compare_version",
    "فيو_فيرسيون_كومباريسون_لاتيست_فيرسيون": "feu.version.comparison.latest_version",
    "فيو_كلي_تارجيت_خيارات": "feu.cli.target_options",
    "فيو_كومبات_تارجيت_تارجيت": "feu.compat.target.Target",
    "فيو_كومبات_تارجيت_ريسولف_تارجيت": "feu.compat.target.resolve_target",
    "فيو_كومبات_ديسبلي_شو_كومبات_تارجيتس": "feu.compat.display.show_compat_targets",
    "فيو_كومبات_ديسكوفير_بينيد_ديبيندينسي": "feu.compat.discover.PinnedDependency",
    "فيو_كومبات_ديسكوفير_تاجس_طابق_بالضبط": "feu.compat.discover.tags_match_exactly",
    "فيو_كومبات_ديسكوفير_جمّع_ينتو_رانجيس": "feu.compat.discover.group_into_ranges",
    "فيو_كومبات_ديسكوفير_ديسكوفير_كومبات_تارجيتس": "feu.compat.discover.discover_compat_targets",
    "فيو_كومبات_ديسكوفير_ديسكوفيري": "feu.compat.discover.Discovery",
    "فيو_كومبات_ديسكوفير_سام_فيرسيون": "feu.compat.discover.SameVersion",
    "فيو_كومبات_ديسكوفير_فيتش_كنون_فيرسيونس": "feu.compat.discover.fetch_known_versions",
    "فيو_كومبات_ديسكوفير_هل_كومباتيبل": "feu.compat.discover.is_compatible",
    "فيو_كومبات_ريجيستري_باكاج_بيانات": "feu.compat.registry.PackageData",
    "فيو_كومبات_ريجيستري_بيانات_لودير": "feu.compat.registry.DataLoader",
    "فيو_كومبات_ريجيستري_بيانات_لودير_باكاجيس": "feu.compat.registry.DataLoader.packages",
    "فيو_كومبات_ريجيستري_بيانات_لودير_حمّل": "feu.compat.registry.DataLoader.load",
    "فيو_كومبات_ريجيستري_فيرسيون_مدى": "feu.compat.registry.VersionRange",
    "فيو_كومبات_ريجيستري_كومبات_ريجيستري": "feu.compat.registry.CompatRegistry",
    "فيو_كومبات_ريجيستري_كومبات_ريجيستري_باكاجيس": "feu.compat.registry.CompatRegistry.packages",
    "فيو_كومبات_ريجيستري_كومبات_ريجيستري_جد_كلوسيست_فيرسيون": "feu.compat.registry.CompatRegistry.find_closest_version",
    "فيو_كومبات_ريجيستري_كومبات_ريجيستري_جلب_إعداد": "feu.compat.registry.CompatRegistry.get_config",
    "فيو_كومبات_ريجيستري_كومبات_ريجيستري_جلب_فيرسيون_رانجيس": "feu.compat.registry.CompatRegistry.get_version_ranges",
    "فيو_كومبات_ريجيستري_كومبات_ريجيستري_جلب_كومباتيبل_فيرسيونس": "feu.compat.registry.CompatRegistry.get_compatible_versions",
    "فيو_كومبات_ريجيستري_كومبات_ريجيستري_ريجيستير": "feu.compat.registry.CompatRegistry.register",
    "فيو_كومبات_ريجيستري_كومبات_ريجيستري_ريجيستير_فيرسيونس": "feu.compat.registry.CompatRegistry.register_versions",
    "فيو_كومبات_ريجيستري_كومبات_ريجيستري_ريجيستير_كثير": "feu.compat.registry.CompatRegistry.register_many",
    "فيو_كومبات_ريجيستري_كومبات_ريجيستري_هل_فاليد_فيرسيون": "feu.compat.registry.CompatRegistry.is_valid_version",
    "فيو_كومبات_ريجيستري_كومبات_ريجيستري_هل_ونسوبورتيد": "feu.compat.registry.CompatRegistry.is_unsupported",
    "فيو_كومبات_ريجيستري_كومبات_ريجيستري_يملك_باكاج": "feu.compat.registry.CompatRegistry.has_package",
    "فيو_كومبات_ريجيستري_ونسوبورتيد_فيرسيون_خطأ": "feu.compat.registry.UnsupportedVersionError",
    "فيو_كومبات_شيبيد_بارس_باكاج_بيانات": "feu.compat.shipped.parse_package_data",
    "فيو_كومبات_شيبيد_شيبيد_بيانات": "feu.compat.shipped.ShippedData",
    "فيو_كومبات_شيبيد_شيبيد_بيانات_باكاجيس": "feu.compat.shipped.ShippedData.packages",
    "فيو_كومبات_شيبيد_شيبيد_بيانات_حمّل": "feu.compat.shipped.ShippedData.load",
    "فيو_كومبات_شيبيد_فورمات_باكاج_بيانات": "feu.compat.shipped.format_package_data",
    "فيو_كومبات_وهيل_تاجس_بارس_وهيل_فيلينام": "feu.compat.wheel_tags.parse_wheel_filename",
    "فيو_كومبات_وهيل_تاجس_وهيل_تاج": "feu.compat.wheel_tags.WheelTag",
    "فيو_كومبات_ينتيرفاك_جد_كلوسيست_فيرسيون": "feu.compat.interface.find_closest_version",
    "فيو_كومبات_ينتيرفاك_جلب_كومباتيبل_فيرسيونس": "feu.compat.interface.get_compatible_versions",
    "فيو_كومبات_ينتيرفاك_ريجيستير_كومبات": "feu.compat.interface.register_compat",
    "فيو_كومبات_ينتيرفاك_هل_فاليد_فيرسيون": "feu.compat.interface.is_valid_version",
    "فيو_لوكال_جيت_جلب_آخر_تاج_اسم": "feu.local_git.get_last_tag_name",
    "فيو_لوكال_جيت_جلب_آخر_فيرسيون_تاج_اسم": "feu.local_git.get_last_version_tag_name",
    "فيو_لوكال_جيت_جلب_تاجس": "feu.local_git.get_tags",
    "فيو_وتيلس_باكاج_باكاج_سبيك": "feu.utils.package.PackageSpec",
    "فيو_وتيلس_باكاج_باكاج_سبيك_إلى_ريكويريمينت": "feu.utils.package.PackageSpec.to_requirement",
    "فيو_وتيلس_باكاج_باكاج_سبيك_ويث_فيرسيون": "feu.utils.package.PackageSpec.with_version",
    "فيو_وتيلس_بلاتفورم_جلب_بيثون_فيرسيون": "feu.utils.platform.get_python_version",
    "فيو_وتيلس_بلاتفورم_جلب_كورينت_ارتش": "feu.utils.platform.get_current_arch",
    "فيو_وتيلس_بلاتفورم_جلب_كورينت_وس": "feu.utils.platform.get_current_os",
    "فيو_وتيلس_بلاتفورم_هل_فري_ثريديد": "feu.utils.platform.is_free_threaded",
    "فيو_وتيلس_ريجيستري_ريجيستري": "feu.utils.registry.Registry",
    "فيو_وتيلس_ريجيستري_ريجيستري_جد": "feu.utils.registry.Registry.find",
    "فيو_وتيلس_ريجيستري_ريجيستري_جلب": "feu.utils.registry.Registry.get",
    "فيو_وتيلس_ريجيستري_ريجيستري_ريجيستير": "feu.utils.registry.Registry.register",
    "فيو_وتيلس_ريجيستري_ريجيستري_ريجيستير_كثير": "feu.utils.registry.Registry.register_many",
    "فيو_وتيلس_ريجيستري_ريجيستري_مفاتيح": "feu.utils.registry.Registry.keys",
    "فيو_وتيلس_كوماند_شغّل_كوماند": "feu.utils.command.run_command",
    "فيو_وتيلس_مابينج_رتّب_حسب_قيم": "feu.utils.mapping.sort_by_values",
    "فيو_وتيلس_مابينج_رتّب_حسب_مفاتيح": "feu.utils.mapping.sort_by_keys",
    "فيو_وتيلس_هتب_فيتش_بيانات": "feu.utils.http.fetch_data",
    "فيو_وتيلس_هتب_فيتش_ريسبونس": "feu.utils.http.fetch_response",
    "فيو_وتيلس_يو_جينيرات_فريد_تمب_مسار": "feu.utils.io.generate_unique_tmp_path",
    "فيو_وتيلس_يو_حمّل_جسون": "feu.utils.io.load_json",
    "فيو_وتيلس_يو_ساف_جسون": "feu.utils.io.save_json",
    "فيو_يمبورتس_باكاج_افيلابيليتي_ذاكرة_مؤقتة": "feu.imports.package.availability_cache",
    "فيو_يمبورتس_باكاج_امسح_افيلابيليتي_كاتشيس": "feu.imports.package.clear_availability_caches",
    "فيو_يمبورتس_باكاج_تشيك_باكاج": "feu.imports.package.check_package",
    "فيو_يمبورتس_باكاج_ريس_باكاج_ميسينج_خطأ": "feu.imports.package.raise_package_missing_error",
    "فيو_يمبورتس_باكاج_ميسينج_باكاج_خطأ": "feu.imports.package.MissingPackageError",
    "فيو_يمبورتس_كسول_كسول_يكسبورتس": "feu.imports.lazy.lazy_exports",
    "فيو_يمبورتس_وبتيونال_تشيك_جيت": "feu.imports.optional.check_git",
    "فيو_يمبورتس_وبتيونال_تشيك_ريتش": "feu.imports.optional.check_rich",
    "فيو_يمبورتس_وبتيونال_تشيك_ريكويستس": "feu.imports.optional.check_requests",
    "فيو_يمبورتس_وبتيونال_تشيك_كليك": "feu.imports.optional.check_click",
    "فيو_ينستال_ابي_ينستال_باكاج": "feu.install.api.install_package",
    "فيو_ينستال_ابي_ينستال_باكاج_كلوسيست_فيرسيون": "feu.install.api.install_package_closest_version",
    "فيو_ينستال_ريسولفير_افتراضي_ريسولفير": "feu.install.resolver.default_resolver",
    "فيو_ينستال_ريسولفير_جاكس_ريسولفير": "feu.install.resolver.jax_resolver",
    "فيو_ينستال_ريسولفير_ريجيستير_ريسولفير": "feu.install.resolver.register_resolver",
    "فيو_ينستال_ريسولفير_ريسولف": "feu.install.resolver.resolve",
    "فيو_ينستال_ريسولفير_نومبي_2_ريسولفير": "feu.install.resolver.numpy2_resolver",
    "فيو_ينستال_كل_فيرسيونس_جلب_ينستالابل_فيرسيونس": "feu.install.all_versions.get_installable_versions",
    "فيو_ينستال_كل_فيرسيونس_ينستال_كل_فيرسيونس": "feu.install.all_versions.install_all_versions",
    "فيو_ينستال_كل_فيرسيونس_ينستال_نتيجة": "feu.install.all_versions.InstallResult",
    "فيو_ينستال_ينستالير_بيب_ينستالير": "feu.install.installer.PipInstaller",
    "فيو_ينستال_ينستالير_بيب_ينستالير_تشيك_افيلابل": "feu.install.installer.PipInstaller.check_available",
    "فيو_ينستال_ينستالير_ريجيستير_ينستالير": "feu.install.installer.register_installer",
    "فيو_ينستال_ينستالير_نورماليز_ارجومينتس": "feu.install.installer.normalize_arguments",
    "فيو_ينستال_ينستالير_وف_ينستالير": "feu.install.installer.UvInstaller",
    "فيو_ينستال_ينستالير_وف_ينستالير_تشيك_افيلابل": "feu.install.installer.UvInstaller.check_available",
    "فيو_ينستال_ينستالير_ينستالير": "feu.install.installer.Installer",
    "فيو_ينستال_ينستالير_ينستالير_تشيك_افيلابل": "feu.install.installer.Installer.check_available",
    "فيو_ينستال_ينستالير_ينستالير_سبيك": "feu.install.installer.InstallerSpec",
    "فيو_ينستال_ينستالير_ينستالير_كوماند": "feu.install.installer.Installer.command",
    "فيو_ينستال_ينستالير_ينستالير_ينستال": "feu.install.installer.Installer.install",
}

FEU_CONSTS = {
    "فيو_TYPE_تشيكينج": "feu.TYPE_CHECKING",
    "فيو_بينتشمارك_تريند_TYPE_تشيكينج": "feu.benchmark.trend.TYPE_CHECKING",
    "فيو_بينتشمارك_رونس_TYPE_تشيكينج": "feu.benchmark.runs.TYPE_CHECKING",
    "فيو_بينتشمارك_رونس_نتيجة_باتيرن": "feu.benchmark.runs.RESULT_PATTERN",
    "فيو_بينتشمارك_ريبورت_TYPE_تشيكينج": "feu.benchmark.report.TYPE_CHECKING",
    "فيو_بينتشمارك_ريبورت_سباركس": "feu.benchmark.report.SPARKS",
    "فيو_جيثوب_ريبوس_TYPE_تشيكينج": "feu.github.repos.TYPE_CHECKING",
    "فيو_جيثوب_سورتينج_TYPE_تشيكينج": "feu.github.sorting.TYPE_CHECKING",
    "فيو_جيثوب_ميتاداتا_TYPE_تشيكينج": "feu.github.metadata.TYPE_CHECKING",
    "فيو_فيرسيون_باكاج_TYPE_تشيكينج": "feu.version.package.TYPE_CHECKING",
    "فيو_فيرسيون_باوند_TYPE_تشيكينج": "feu.version.bound.TYPE_CHECKING",
    "فيو_فيرسيون_بيبي_TYPE_تشيكينج": "feu.version.pypi.TYPE_CHECKING",
    "فيو_فيرسيون_فيلتيرينج_TYPE_تشيكينج": "feu.version.filtering.TYPE_CHECKING",
    "فيو_فيرسيون_كومباريسون_TYPE_تشيكينج": "feu.version.comparison.TYPE_CHECKING",
    "فيو_كلي_TYPE_تشيكينج": "feu.cli.TYPE_CHECKING",
    "فيو_كومبات_ديسبلي_TYPE_تشيكينج": "feu.compat.display.TYPE_CHECKING",
    "فيو_كومبات_ديسكوفير_TYPE_تشيكينج": "feu.compat.discover.TYPE_CHECKING",
    "فيو_كومبات_ريجيستري_TYPE_تشيكينج": "feu.compat.registry.TYPE_CHECKING",
    "فيو_كومبات_شيبيد_TYPE_تشيكينج": "feu.compat.shipped.TYPE_CHECKING",
    "فيو_كومبات_ينتيرفاك_TYPE_تشيكينج": "feu.compat.interface.TYPE_CHECKING",
    "فيو_لوكال_جيت_TYPE_تشيكينج": "feu.local_git.TYPE_CHECKING",
    "فيو_وتيلس_باكاج_TYPE_تشيكينج": "feu.utils.package.TYPE_CHECKING",
    "فيو_وتيلس_ريجيستري_TYPE_تشيكينج": "feu.utils.registry.TYPE_CHECKING",
    "فيو_وتيلس_كوماند_TYPE_تشيكينج": "feu.utils.command.TYPE_CHECKING",
    "فيو_وتيلس_مابينج_TYPE_تشيكينج": "feu.utils.mapping.TYPE_CHECKING",
    "فيو_وتيلس_هتب_TYPE_تشيكينج": "feu.utils.http.TYPE_CHECKING",
    "فيو_يمبورتس_باكاج_TYPE_تشيكينج": "feu.imports.package.TYPE_CHECKING",
    "فيو_يمبورتس_كسول_TYPE_تشيكينج": "feu.imports.lazy.TYPE_CHECKING",
    "فيو_ينستال_ابي_TYPE_تشيكينج": "feu.install.api.TYPE_CHECKING",
    "فيو_ينستال_ريسولفير_TYPE_تشيكينج": "feu.install.resolver.TYPE_CHECKING",
    "فيو_ينستال_كل_فيرسيونس_TYPE_تشيكينج": "feu.install.all_versions.TYPE_CHECKING",
    "فيو_ينستال_ينستالير_TYPE_تشيكينج": "feu.install.installer.TYPE_CHECKING",
}

IMPORT_MODULES = ['feu', 'feu.benchmark.report', 'feu.benchmark.runs', 'feu.benchmark.trend', 'feu.cli', 'feu.compat.discover', 'feu.compat.display', 'feu.compat.interface', 'feu.compat.registry', 'feu.compat.shipped', 'feu.compat.target', 'feu.compat.wheel_tags', 'feu.github.auth', 'feu.github.metadata', 'feu.github.repos', 'feu.github.sorting', 'feu.imports.lazy', 'feu.imports.optional', 'feu.imports.package', 'feu.install.all_versions', 'feu.install.api', 'feu.install.installer', 'feu.install.resolver', 'feu.local_git', 'feu.utils.command', 'feu.utils.http', 'feu.utils.io', 'feu.utils.mapping', 'feu.utils.package', 'feu.utils.platform', 'feu.utils.registry', 'feu.version.bound', 'feu.version.comparison', 'feu.version.filtering', 'feu.version.package', 'feu.version.pypi', 'feu.version.pyproject', 'feu.version.request', 'feu.version.runtime']
IMPORT_CHECK = r"(?<![\w.])(?:feu)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FEU_HELP = [
    "# feu - مكتبة feu للغة APL",
]

_FEU_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _feu_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FEU_CONSTS:
        return FEU_CONSTS[word]
    if word in FEU_FUNCS:
        return FEU_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FEU_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FEU_TOKEN.sub(_feu_replace, text)
