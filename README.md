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

**241 عنصراً عربياً** (الدوال: 186، الثوابت: 55).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فيو_جيثوب_اوث_بويلد_جيثوب_هيديرس` | `feu.github.auth.build_github_headers` | دالة |
| `فيو_جيثوب_ريبوس_ديسبلي_ريبوس_سوماري` | `feu.github.repos.display_repos_summary` | دالة |
| `فيو_جيثوب_سورتينج_رتّب_ريبوس_حسب_مفتاح` | `feu.github.sorting.sort_repos_by_key` | دالة |
| `فيو_فيرسيون_باكاج_فيتش_سامبليد_لاتيست_مينور_فيرسيونس` | `feu.version.package.fetch_sampled_latest_minor_versions` | دالة |
| `فيو_فيرسيون_باكاج_فيتش_فيرسيونس` | `feu.version.package.fetch_versions` | دالة |
| `فيو_فيرسيون_باكاج_فيتش_لاتيست_ستابل_فيرسيون` | `feu.version.package.fetch_latest_stable_version` | دالة |
| `فيو_فيرسيون_باكاج_فيتش_لاتيست_فيرسيون` | `feu.version.package.fetch_latest_version` | دالة |
| `فيو_فيرسيون_باكاج_فيتش_لاتيست_ماجور_فيرسيونس` | `feu.version.package.fetch_latest_major_versions` | دالة |
| `فيو_فيرسيون_باكاج_فيتش_لاتيست_ماجور_فيرسيونس_طبّق` | `feu.version.package.fetch_latest_major_versions_map` | دالة |
| `فيو_فيرسيون_باكاج_فيتش_لاتيست_مينور_فيرسيونس` | `feu.version.package.fetch_latest_minor_versions` | دالة |
| `فيو_فيرسيون_باكاج_فيتش_لاتيست_مينور_فيرسيونس_طبّق` | `feu.version.package.fetch_latest_minor_versions_map` | دالة |
| `فيو_فيرسيون_باوند_باكاج_باوندس` | `feu.version.bound.PackageBounds` | دالة |
| `فيو_فيرسيون_باوند_جلب_باكاج_باوندس` | `feu.version.bound.get_package_bounds` | دالة |
| `فيو_فيرسيون_باوند_قسّم_باكاج_باوندس` | `feu.version.bound.partition_package_bounds` | دالة |
| `فيو_فيرسيون_باوند_نورماليز_باكاج_اسم` | `feu.version.bound.normalize_package_name` | دالة |
| `فيو_فيرسيون_بيبروجيكت_اقرأ_بيبروجيكت_باكاج_باوندس` | `feu.version.pyproject.read_pyproject_package_bounds` | دالة |
| `فيو_فيرسيون_بيبروجيكت_اقرأ_بيبروجيكت_ديبيندينسيس` | `feu.version.pyproject.read_pyproject_dependencies` | دالة |
| `فيو_فيرسيون_بيبروجيكت_اقرأ_بيبروجيكت_وبتيونال_ديبيندينسيس` | `feu.version.pyproject.read_pyproject_optional_dependencies` | دالة |
| `فيو_فيرسيون_رونتيم_جلب_باكاج_فيرسيون` | `feu.version.runtime.get_package_version` | دالة |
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
| `فيو_كومبات_باكاجيس_جلب_باكاج_ناميس` | `feu.compat.packages.get_package_names` | دالة |
| `فيو_كومبات_تارجيت_تارجيت` | `feu.compat.target.Target` | دالة |
| `فيو_كومبات_تارجيت_ريسولف_تارجيت` | `feu.compat.target.resolve_target` | دالة |
| `فيو_كومبات_ديسكوفيريد_بانداس_كومبات` | `feu.compat.discovered.pandas.compat` | دالة |
| `فيو_كومبات_ديسكوفيريد_بوكيه_كومبات` | `feu.compat.discovered.bokeh.compat` | دالة |
| `فيو_كومبات_ديسكوفيريد_بولارس_كومبات` | `feu.compat.discovered.polars.compat` | دالة |
| `فيو_كومبات_ديسكوفيريد_بيارو_كومبات` | `feu.compat.discovered.pyarrow.compat` | دالة |
| `فيو_كومبات_ديسكوفيريد_بيدانتيك_كومبات` | `feu.compat.discovered.pydantic.compat` | دالة |
| `فيو_كومبات_ديسكوفيريد_تورتش_كومبات` | `feu.compat.discovered.torch.compat` | دالة |
| `فيو_كومبات_ديسكوفيريد_جاكس_كومبات` | `feu.compat.discovered.jax.compat` | دالة |
| `فيو_كومبات_ديسكوفيريد_دوكدب_كومبات` | `feu.compat.discovered.duckdb.compat` | دالة |
| `فيو_كومبات_ديسكوفيريد_ريجيستير_ديسكوفيريد` | `feu.compat.discovered.register_discovered` | دالة |
| `فيو_كومبات_ديسكوفيريد_ريكويستس_كومبات` | `feu.compat.discovered.requests.compat` | دالة |
| `فيو_كومبات_ديسكوفيريد_سافيتينسورس_كومبات` | `feu.compat.discovered.safetensors.compat` | دالة |
| `فيو_كومبات_ديسكوفيريد_سيبي_كومبات` | `feu.compat.discovered.scipy.compat` | دالة |
| `فيو_كومبات_ديسكوفيريد_سيكيت_ليرن_كومبات` | `feu.compat.discovered.scikit_learn.compat` | دالة |
| `فيو_كومبات_ديسكوفيريد_كساري_كومبات` | `feu.compat.discovered.xarray.compat` | دالة |
| `فيو_كومبات_ديسكوفيريد_كسي_كومبات` | `feu.compat.discovered.xy.compat` | دالة |
| `فيو_كومبات_ديسكوفيريد_كليك_كومبات` | `feu.compat.discovered.click.compat` | دالة |
| `فيو_كومبات_ديسكوفيريد_ماتبلوتليب_كومبات` | `feu.compat.discovered.matplotlib.compat` | دالة |
| `فيو_كومبات_ديسكوفيريد_نومبي_كومبات` | `feu.compat.discovered.numpy.compat` | دالة |
| `فيو_كومبات_ديسكوفيريرس_أساس_أساس_كومبات_ديسكوفيرير` | `feu.compat.discoverers.base.BaseCompatDiscoverer` | دالة |
| `فيو_كومبات_ديسكوفيريرس_أساس_أساس_كومبات_ديسكوفيرير_ديسكوفير` | `feu.compat.discoverers.base.BaseCompatDiscoverer.discover` | دالة |
| `فيو_كومبات_ديسكوفيريرس_افتراضي_ديسكوفير_فروم_وهيل_فيليناميس` | `feu.compat.discoverers.default.discover_from_wheel_filenames` | دالة |
| `فيو_كومبات_ديسكوفيريرس_افتراضي_كومبات_ديسكوفيرير` | `feu.compat.discoverers.default.CompatDiscoverer` | دالة |
| `فيو_كومبات_ديسكوفيريرس_افتراضي_كومبات_ديسكوفيرير_ديسكوفير` | `feu.compat.discoverers.default.CompatDiscoverer.discover` | دالة |
| `فيو_كومبات_ديسكوفيريرس_بولارس_بولارس_كومبات_ديسكوفيرير` | `feu.compat.discoverers.polars.PolarsCompatDiscoverer` | دالة |
| `فيو_كومبات_ديسكوفيريرس_بولارس_بولارس_كومبات_ديسكوفيرير_ديسكوفير` | `feu.compat.discoverers.polars.PolarsCompatDiscoverer.discover` | دالة |
| `فيو_كومبات_ديسكوفيريرس_بيدانتيك_بيدانتيك_كومبات_ديسكوفيرير` | `feu.compat.discoverers.pydantic.PydanticCompatDiscoverer` | دالة |
| `فيو_كومبات_ديسكوفيريرس_بيدانتيك_بيدانتيك_كومبات_ديسكوفيرير_ديسكوفير` | `feu.compat.discoverers.pydantic.PydanticCompatDiscoverer.discover` | دالة |
| `فيو_كومبات_ديسكوفيريرس_جاكس_جاكس_كومبات_ديسكوفيرير` | `feu.compat.discoverers.jax.JaxCompatDiscoverer` | دالة |
| `فيو_كومبات_ديسكوفيريرس_جاكس_جاكس_كومبات_ديسكوفيرير_ديسكوفير` | `feu.compat.discoverers.jax.JaxCompatDiscoverer.discover` | دالة |
| `فيو_كومبات_ديسكوفيريرس_دوكدب_دوكدب_كومبات_ديسكوفيرير` | `feu.compat.discoverers.duckdb.DuckdbCompatDiscoverer` | دالة |
| `فيو_كومبات_ديسكوفيريرس_دوكدب_دوكدب_كومبات_ديسكوفيرير_ديسكوفير` | `feu.compat.discoverers.duckdb.DuckdbCompatDiscoverer.discover` | دالة |
| `فيو_كومبات_ديسكوفيريرس_ريجيستري_كومبات_ديسكوفيرير_ريجيستري` | `feu.compat.discoverers.registry.CompatDiscovererRegistry` | دالة |
| `فيو_كومبات_ديسكوفيريرس_ريجيستري_كومبات_ديسكوفيرير_ريجيستري_جد_ديسكوفيرير` | `feu.compat.discoverers.registry.CompatDiscovererRegistry.find_discoverer` | دالة |
| `فيو_كومبات_ديسكوفيريرس_ريجيستري_كومبات_ديسكوفيرير_ريجيستري_ريجيستير` | `feu.compat.discoverers.registry.CompatDiscovererRegistry.register` | دالة |
| `فيو_كومبات_ديسكوفيريرس_ريجيستري_كومبات_ديسكوفيرير_ريجيستري_ريجيستير_كثير` | `feu.compat.discoverers.registry.CompatDiscovererRegistry.register_many` | دالة |
| `فيو_كومبات_ديسكوفيريرس_ريجيستري_كومبات_ديسكوفيرير_ريجيستري_يملك_ديسكوفيرير` | `feu.compat.discoverers.registry.CompatDiscovererRegistry.has_discoverer` | دالة |
| `فيو_كومبات_ديسكوفيريرس_وتيلس_بويلد_تاجس_حسب_فيرسيون` | `feu.compat.discoverers.utils.build_tags_by_version` | دالة |
| `فيو_كومبات_ديسكوفيريرس_وتيلس_بويلد_كومبات_رانجيس` | `feu.compat.discoverers.utils.build_compat_ranges` | دالة |
| `فيو_كومبات_ديسكوفيريرس_وتيلس_تاجس_طابق_بالضبط` | `feu.compat.discoverers.utils.tags_match_exactly` | دالة |
| `فيو_كومبات_ديسكوفيريرس_وتيلس_تارجيت_إلى_وهيل_تاجس` | `feu.compat.discoverers.utils.target_to_wheel_tags` | دالة |
| `فيو_كومبات_ديسكوفيريرس_وتيلس_جمّع_ينتو_رانجيس` | `feu.compat.discoverers.utils.group_into_ranges` | دالة |
| `فيو_كومبات_ديسكوفيريرس_وتيلس_رتّب_ستابل_فيرسيونس` | `feu.compat.discoverers.utils.sort_stable_versions` | دالة |
| `فيو_كومبات_ديسكوفيريرس_ينتيرفاك_ديسكوفير_كومبات_تارجيتس` | `feu.compat.discoverers.interface.discover_compat_targets` | دالة |
| `فيو_كومبات_ديسكوفيريرس_ينتيرفاك_ريجيستير_ديسكوفيريرس` | `feu.compat.discoverers.interface.register_discoverers` | دالة |
| `فيو_كومبات_ريجيستري_فيرسيون_مدى` | `feu.compat.registry.VersionRange` | دالة |
| `فيو_كومبات_ريجيستري_كومبات_ريجيستري` | `feu.compat.registry.CompatRegistry` | دالة |
| `فيو_كومبات_ريجيستري_كومبات_ريجيستري_جد_كلوسيست_فيرسيون` | `feu.compat.registry.CompatRegistry.find_closest_version` | دالة |
| `فيو_كومبات_ريجيستري_كومبات_ريجيستري_جلب_إعداد` | `feu.compat.registry.CompatRegistry.get_config` | دالة |
| `فيو_كومبات_ريجيستري_كومبات_ريجيستري_جلب_فيرسيون_رانجيس` | `feu.compat.registry.CompatRegistry.get_version_ranges` | دالة |
| `فيو_كومبات_ريجيستري_كومبات_ريجيستري_ريجيستير` | `feu.compat.registry.CompatRegistry.register` | دالة |
| `فيو_كومبات_ريجيستري_كومبات_ريجيستري_ريجيستير_كثير` | `feu.compat.registry.CompatRegistry.register_many` | دالة |
| `فيو_كومبات_ريجيستري_كومبات_ريجيستري_هل_فاليد_فيرسيون` | `feu.compat.registry.CompatRegistry.is_valid_version` | دالة |
| `فيو_كومبات_ريجيستري_كومبات_ريجيستري_هل_ونسوبورتيد` | `feu.compat.registry.CompatRegistry.is_unsupported` | دالة |
| `فيو_كومبات_ريجيستري_ونسوبورتيد_فيرسيون_خطأ` | `feu.compat.registry.UnsupportedVersionError` | دالة |
| `فيو_كومبات_ماتريكس_شو_كومبات_تارجيتس` | `feu.compat.matrix.show_compat_targets` | دالة |
| `فيو_كومبات_ماتريكس_هل_كومباتيبل` | `feu.compat.matrix.is_compatible` | دالة |
| `فيو_كومبات_وهيل_تاجس_بارس_ارتش` | `feu.compat.wheel_tags.parse_arch` | دالة |
| `فيو_كومبات_وهيل_تاجس_بارس_بور_بيثون_تاج` | `feu.compat.wheel_tags.parse_pure_python_tag` | دالة |
| `فيو_كومبات_وهيل_تاجس_بارس_بيثون_تاج` | `feu.compat.wheel_tags.parse_python_tag` | دالة |
| `فيو_كومبات_وهيل_تاجس_بارس_وس` | `feu.compat.wheel_tags.parse_os` | دالة |
| `فيو_كومبات_وهيل_تاجس_بارس_وهيل_فيلينام` | `feu.compat.wheel_tags.parse_wheel_filename` | دالة |
| `فيو_كومبات_وهيل_تاجس_وهيل_تاجس` | `feu.compat.wheel_tags.WheelTags` | دالة |
| `فيو_كومبات_ينتيرفاك_جد_كلوسيست_فيرسيون` | `feu.compat.interface.find_closest_version` | دالة |
| `فيو_كومبات_ينتيرفاك_ريجيستير_كومبات` | `feu.compat.interface.register_compat` | دالة |
| `فيو_كومبات_ينتيرفاك_هل_فاليد_فيرسيون` | `feu.compat.interface.is_valid_version` | دالة |
| `فيو_لوكال_جيت_جلب_آخر_تاج_اسم` | `feu.local_git.get_last_tag_name` | دالة |
| `فيو_لوكال_جيت_جلب_آخر_فيرسيون_تاج_اسم` | `feu.local_git.get_last_version_tag_name` | دالة |
| `فيو_لوكال_جيت_جلب_تاجس` | `feu.local_git.get_tags` | دالة |
| `فيو_وتيلس_باكاج_باكاج_ديبيندينسي` | `feu.utils.package.PackageDependency` | دالة |
| `فيو_وتيلس_باكاج_باكاج_سبيك` | `feu.utils.package.PackageSpec` | دالة |
| `فيو_وتيلس_باكاج_باكاج_سبيك_إلى_باكاج_ديبيندينسي` | `feu.utils.package.PackageSpec.to_package_dependency` | دالة |
| `فيو_وتيلس_باكاج_باكاج_سبيك_ويث_فيرسيون` | `feu.utils.package.PackageSpec.with_version` | دالة |
| `فيو_وتيلس_باكاج_جينيرات_يكستراس_نص` | `feu.utils.package.generate_extras_string` | دالة |
| `فيو_وتيلس_باكاج_هل_ويلدكارد_فيرسيون` | `feu.utils.package.is_wildcard_version` | دالة |
| `فيو_وتيلس_باكاج_يكستراكت_باكاج_اسم` | `feu.utils.package.extract_package_name` | دالة |
| `فيو_وتيلس_باكاج_يكستراكت_باكاج_يكستراس` | `feu.utils.package.extract_package_extras` | دالة |
| `فيو_وتيلس_بلاتفورم_جلب_بيثون_فيرسيون` | `feu.utils.platform.get_python_version` | دالة |
| `فيو_وتيلس_بلاتفورم_جلب_كورينت_ارتش` | `feu.utils.platform.get_current_arch` | دالة |
| `فيو_وتيلس_بلاتفورم_جلب_كورينت_وس` | `feu.utils.platform.get_current_os` | دالة |
| `فيو_وتيلس_بلاتفورم_هل_فري_ثريديد` | `feu.utils.platform.is_free_threaded` | دالة |
| `فيو_وتيلس_فالباك_ريكويستس_HTTP_ادابتير` | `feu.utils.fallback.requests.HTTPAdapter` | دالة |
| `فيو_وتيلس_فالباك_كليك_نوب_مزخرف` | `feu.utils.fallback.click.noop_decorator` | دالة |
| `فيو_وتيلس_فالباك_ورليب_3_إعادة_محاولة` | `feu.utils.fallback.urllib3.Retry` | دالة |
| `فيو_وتيلس_كوماند_شغّل_باش_كوماند` | `feu.utils.command.run_bash_command` | دالة |
| `فيو_وتيلس_مابينج_رتّب_حسب_قيم` | `feu.utils.mapping.sort_by_values` | دالة |
| `فيو_وتيلس_مابينج_رتّب_حسب_مفاتيح` | `feu.utils.mapping.sort_by_keys` | دالة |
| `فيو_وتيلس_هتب_فيتش_بيانات` | `feu.utils.http.fetch_data` | دالة |
| `فيو_وتيلس_هتب_فيتش_ريسبونس` | `feu.utils.http.fetch_response` | دالة |
| `فيو_وتيلس_ينستالير_ينستالير_سبيك` | `feu.utils.installer.InstallerSpec` | دالة |
| `فيو_وتيلس_يو_جينيرات_فريد_تمب_مسار` | `feu.utils.io.generate_unique_tmp_path` | دالة |
| `فيو_وتيلس_يو_حمّل_جسون` | `feu.utils.io.load_json` | دالة |
| `فيو_وتيلس_يو_ساف_جسون` | `feu.utils.io.save_json` | دالة |
| `فيو_يمبورتس_جيت_تشيك_جيت` | `feu.imports.git.check_git` | دالة |
| `فيو_يمبورتس_جيت_جيت_افيلابل` | `feu.imports.git.git_available` | دالة |
| `فيو_يمبورتس_جيت_ريس_جيت_ميسينج_خطأ` | `feu.imports.git.raise_git_missing_error` | دالة |
| `فيو_يمبورتس_ريتش_تشيك_ريتش` | `feu.imports.rich.check_rich` | دالة |
| `فيو_يمبورتس_ريتش_ريتش_افيلابل` | `feu.imports.rich.rich_available` | دالة |
| `فيو_يمبورتس_ريتش_ريس_ريتش_ميسينج_خطأ` | `feu.imports.rich.raise_rich_missing_error` | دالة |
| `فيو_يمبورتس_ريكويستس_تشيك_ريكويستس` | `feu.imports.requests.check_requests` | دالة |
| `فيو_يمبورتس_ريكويستس_ريس_ريكويستس_ميسينج_خطأ` | `feu.imports.requests.raise_requests_missing_error` | دالة |
| `فيو_يمبورتس_ريكويستس_ريكويستس_افيلابل` | `feu.imports.requests.requests_available` | دالة |
| `فيو_يمبورتس_كليك_تشيك_كليك` | `feu.imports.click.check_click` | دالة |
| `فيو_يمبورتس_كليك_ريس_كليك_ميسينج_خطأ` | `feu.imports.click.raise_click_missing_error` | دالة |
| `فيو_يمبورتس_كليك_كليك_افيلابل` | `feu.imports.click.click_available` | دالة |
| `فيو_يمبورتس_ورليب_3_تشيك_ورليب_3` | `feu.imports.urllib3.check_urllib3` | دالة |
| `فيو_يمبورتس_ورليب_3_ريس_ورليب_3_ميسينج_خطأ` | `feu.imports.urllib3.raise_urllib3_missing_error` | دالة |
| `فيو_يمبورتس_ورليب_3_ورليب_3_افيلابل` | `feu.imports.urllib3.urllib3_available` | دالة |
| `فيو_يمبورتس_ونيفيرسال_تشيك_باكاج` | `feu.imports.universal.check_package` | دالة |
| `فيو_يمبورتس_ونيفيرسال_ريس_باكاج_ميسينج_خطأ` | `feu.imports.universal.raise_package_missing_error` | دالة |
| `فيو_يمبورتس_ونيفيرسال_مزخرف_باكاج_افيلابل` | `feu.imports.universal.decorator_package_available` | دالة |
| `فيو_ينستال_بيب_ريسولفير_أساس_ديبيندينسي_ريسولفير` | `feu.install.pip.resolver.BaseDependencyResolver` | دالة |
| `فيو_ينستال_بيب_ريسولفير_أساس_ديبيندينسي_ريسولفير_ريسولف` | `feu.install.pip.resolver.BaseDependencyResolver.resolve` | دالة |
| `فيو_ينستال_بيب_ريسولفير_أساس_ديبيندينسي_ريسولفير_يكوال` | `feu.install.pip.resolver.BaseDependencyResolver.equal` | دالة |
| `فيو_ينستال_بيب_ريسولفير_بانداس_ديبيندينسي_ريسولفير` | `feu.install.pip.resolver.PandasDependencyResolver` | دالة |
| `فيو_ينستال_بيب_ريسولفير_بيارو_ديبيندينسي_ريسولفير` | `feu.install.pip.resolver.PyarrowDependencyResolver` | دالة |
| `فيو_ينستال_بيب_ريسولفير_تورتش_ديبيندينسي_ريسولفير` | `feu.install.pip.resolver.TorchDependencyResolver` | دالة |
| `فيو_ينستال_بيب_ريسولفير_جاكس_ديبيندينسي_ريسولفير` | `feu.install.pip.resolver.JaxDependencyResolver` | دالة |
| `فيو_ينستال_بيب_ريسولفير_جاكس_ديبيندينسي_ريسولفير_ريسولف` | `feu.install.pip.resolver.JaxDependencyResolver.resolve` | دالة |
| `فيو_ينستال_بيب_ريسولفير_ديبيندينسي_ريسولفير` | `feu.install.pip.resolver.DependencyResolver` | دالة |
| `فيو_ينستال_بيب_ريسولفير_ديبيندينسي_ريسولفير_ريجيستري` | `feu.install.pip.resolver.DependencyResolverRegistry` | دالة |
| `فيو_ينستال_بيب_ريسولفير_ديبيندينسي_ريسولفير_ريجيستري_أضف_ريسولفير` | `feu.install.pip.resolver.DependencyResolverRegistry.add_resolver` | دالة |
| `فيو_ينستال_بيب_ريسولفير_ديبيندينسي_ريسولفير_ريجيستري_جد_ريسولفير` | `feu.install.pip.resolver.DependencyResolverRegistry.find_resolver` | دالة |
| `فيو_ينستال_بيب_ريسولفير_ديبيندينسي_ريسولفير_ريجيستري_يملك_ريسولفير` | `feu.install.pip.resolver.DependencyResolverRegistry.has_resolver` | دالة |
| `فيو_ينستال_بيب_ريسولفير_ديبيندينسي_ريسولفير_ريسولف` | `feu.install.pip.resolver.DependencyResolver.resolve` | دالة |
| `فيو_ينستال_بيب_ريسولفير_ديبيندينسي_ريسولفير_يكوال` | `feu.install.pip.resolver.DependencyResolver.equal` | دالة |
| `فيو_ينستال_بيب_ريسولفير_سكليرن_ديبيندينسي_ريسولفير` | `feu.install.pip.resolver.SklearnDependencyResolver` | دالة |
| `فيو_ينستال_بيب_ريسولفير_سيبي_ديبيندينسي_ريسولفير` | `feu.install.pip.resolver.ScipyDependencyResolver` | دالة |
| `فيو_ينستال_بيب_ريسولفير_كساري_ديبيندينسي_ريسولفير` | `feu.install.pip.resolver.XarrayDependencyResolver` | دالة |
| `فيو_ينستال_بيب_ريسولفير_ماتبلوتليب_ديبيندينسي_ريسولفير` | `feu.install.pip.resolver.MatplotlibDependencyResolver` | دالة |
| `فيو_ينستال_بيب_ريسولفير_نومبي_2_ديبيندينسي_ريسولفير` | `feu.install.pip.resolver.Numpy2DependencyResolver` | دالة |
| `فيو_ينستال_بيب_ريسولفير_نومبي_2_ديبيندينسي_ريسولفير_ريسولف` | `feu.install.pip.resolver.Numpy2DependencyResolver.resolve` | دالة |
| `فيو_ينستال_بيب_ريسولفير_نومبي_2_ديبيندينسي_ريسولفير_يكوال` | `feu.install.pip.resolver.Numpy2DependencyResolver.equal` | دالة |
| `فيو_ينستال_بيب_ينستالير_أساس_بيب_ينستالير` | `feu.install.pip.installer.BasePipInstaller` | دالة |
| `فيو_ينستال_بيب_ينستالير_أساس_بيب_ينستالير_يكوال` | `feu.install.pip.installer.BasePipInstaller.equal` | دالة |
| `فيو_ينستال_بيب_ينستالير_أساس_بيب_ينستالير_ينستال` | `feu.install.pip.installer.BasePipInstaller.install` | دالة |
| `فيو_ينستال_بيب_ينستالير_أساس_بيب_ينستالير_ينستانتيات_ويث_ارجومينتس` | `feu.install.pip.installer.BasePipInstaller.instantiate_with_arguments` | دالة |
| `فيو_ينستال_بيب_ينستالير_بيب_ينستالير` | `feu.install.pip.installer.PipInstaller` | دالة |
| `فيو_ينستال_بيب_ينستالير_بيبكس_ينستالير` | `feu.install.pip.installer.PipxInstaller` | دالة |
| `فيو_ينستال_بيب_ينستالير_وف_ينستالير` | `feu.install.pip.installer.UvInstaller` | دالة |
| `فيو_ينستال_ريجيستري_ينستالير_ريجيستري` | `feu.install.registry.InstallerRegistry` | دالة |
| `فيو_ينستال_ريجيستري_ينستالير_ريجيستري_أضف_ينستالير` | `feu.install.registry.InstallerRegistry.add_installer` | دالة |
| `فيو_ينستال_ريجيستري_ينستالير_ريجيستري_يملك_ينستالير` | `feu.install.registry.InstallerRegistry.has_installer` | دالة |
| `فيو_ينستال_ريجيستري_ينستالير_ريجيستري_ينستال` | `feu.install.registry.InstallerRegistry.install` | دالة |
| `فيو_ينستال_وتيلس_جلب_ينستالابل_فيرسيونس` | `feu.install.utils.get_installable_versions` | دالة |
| `فيو_ينستال_وتيلس_ينستال_باكاج` | `feu.install.utils.install_package` | دالة |
| `فيو_ينستال_وتيلس_ينستال_باكاج_كلوسيست_فيرسيون` | `feu.install.utils.install_package_closest_version` | دالة |
| `فيو_ينستال_وتيلس_ينستال_باكاجيس_كل_فيرسيونس` | `feu.install.utils.install_packages_all_versions` | دالة |
| `فيو_ينستال_وتيلس_ينستال_كل_فيرسيونس` | `feu.install.utils.install_all_versions` | دالة |
| `فيو_ينستال_وتيلس_ينستال_نتيجة` | `feu.install.utils.InstallResult` | دالة |
| `فيو_ينستال_ينستالير_أساس_ينستالير` | `feu.install.installer.BaseInstaller` | دالة |
| `فيو_ينستال_ينستالير_أساس_ينستالير_يكوال` | `feu.install.installer.BaseInstaller.equal` | دالة |
| `فيو_ينستال_ينستالير_أساس_ينستالير_ينستال` | `feu.install.installer.BaseInstaller.install` | دالة |
| `فيو_ينستال_ينستالير_أساس_ينستالير_ينستانتيات_ويث_ارجومينتس` | `feu.install.installer.BaseInstaller.instantiate_with_arguments` | دالة |
| `فيو_جيثوب_ريبوس_TYPE_تشيكينج` | `feu.github.repos.TYPE_CHECKING` | ثابت |
| `فيو_جيثوب_سورتينج_TYPE_تشيكينج` | `feu.github.sorting.TYPE_CHECKING` | ثابت |
| `فيو_فيرسيون_باكاج_TYPE_تشيكينج` | `feu.version.package.TYPE_CHECKING` | ثابت |
| `فيو_فيرسيون_باوند_TYPE_تشيكينج` | `feu.version.bound.TYPE_CHECKING` | ثابت |
| `فيو_فيرسيون_فيلتيرينج_TYPE_تشيكينج` | `feu.version.filtering.TYPE_CHECKING` | ثابت |
| `فيو_فيرسيون_كومباريسون_TYPE_تشيكينج` | `feu.version.comparison.TYPE_CHECKING` | ثابت |
| `فيو_كومبات_ديسكوفيريد_TYPE_تشيكينج` | `feu.compat.discovered.TYPE_CHECKING` | ثابت |
| `فيو_كومبات_ديسكوفيريد_بانداس_PKG_NAME` | `feu.compat.discovered.pandas.PKG_NAME` | ثابت |
| `فيو_كومبات_ديسكوفيريد_بوكيه_PKG_NAME` | `feu.compat.discovered.bokeh.PKG_NAME` | ثابت |
| `فيو_كومبات_ديسكوفيريد_بولارس_PKG_NAME` | `feu.compat.discovered.polars.PKG_NAME` | ثابت |
| `فيو_كومبات_ديسكوفيريد_بيارو_PKG_NAME` | `feu.compat.discovered.pyarrow.PKG_NAME` | ثابت |
| `فيو_كومبات_ديسكوفيريد_بيدانتيك_PKG_NAME` | `feu.compat.discovered.pydantic.PKG_NAME` | ثابت |
| `فيو_كومبات_ديسكوفيريد_تورتش_PKG_NAME` | `feu.compat.discovered.torch.PKG_NAME` | ثابت |
| `فيو_كومبات_ديسكوفيريد_جاكس_PKG_NAME` | `feu.compat.discovered.jax.PKG_NAME` | ثابت |
| `فيو_كومبات_ديسكوفيريد_دوكدب_PKG_NAME` | `feu.compat.discovered.duckdb.PKG_NAME` | ثابت |
| `فيو_كومبات_ديسكوفيريد_ريكويستس_PKG_NAME` | `feu.compat.discovered.requests.PKG_NAME` | ثابت |
| `فيو_كومبات_ديسكوفيريد_سافيتينسورس_PKG_NAME` | `feu.compat.discovered.safetensors.PKG_NAME` | ثابت |
| `فيو_كومبات_ديسكوفيريد_سيبي_PKG_NAME` | `feu.compat.discovered.scipy.PKG_NAME` | ثابت |
| `فيو_كومبات_ديسكوفيريد_سيكيت_ليرن_PKG_NAME` | `feu.compat.discovered.scikit_learn.PKG_NAME` | ثابت |
| `فيو_كومبات_ديسكوفيريد_كساري_PKG_NAME` | `feu.compat.discovered.xarray.PKG_NAME` | ثابت |
| `فيو_كومبات_ديسكوفيريد_كسي_PKG_NAME` | `feu.compat.discovered.xy.PKG_NAME` | ثابت |
| `فيو_كومبات_ديسكوفيريد_كليك_PKG_NAME` | `feu.compat.discovered.click.PKG_NAME` | ثابت |
| `فيو_كومبات_ديسكوفيريد_ماتبلوتليب_PKG_NAME` | `feu.compat.discovered.matplotlib.PKG_NAME` | ثابت |
| `فيو_كومبات_ديسكوفيريد_نومبي_PKG_NAME` | `feu.compat.discovered.numpy.PKG_NAME` | ثابت |
| `فيو_كومبات_ديسكوفيريرس_أساس_TYPE_تشيكينج` | `feu.compat.discoverers.base.TYPE_CHECKING` | ثابت |
| `فيو_كومبات_ديسكوفيريرس_افتراضي_TYPE_تشيكينج` | `feu.compat.discoverers.default.TYPE_CHECKING` | ثابت |
| `فيو_كومبات_ديسكوفيريرس_بولارس_TYPE_تشيكينج` | `feu.compat.discoverers.polars.TYPE_CHECKING` | ثابت |
| `فيو_كومبات_ديسكوفيريرس_بولارس_بولارس_رونتيم_PKG_NAME` | `feu.compat.discoverers.polars.POLARS_RUNTIME_PKG_NAME` | ثابت |
| `فيو_كومبات_ديسكوفيريرس_بيدانتيك_TYPE_تشيكينج` | `feu.compat.discoverers.pydantic.TYPE_CHECKING` | ثابت |
| `فيو_كومبات_ديسكوفيريرس_بيدانتيك_بيدانتيك_CORE_PKG_NAME` | `feu.compat.discoverers.pydantic.PYDANTIC_CORE_PKG_NAME` | ثابت |
| `فيو_كومبات_ديسكوفيريرس_جاكس_TYPE_تشيكينج` | `feu.compat.discoverers.jax.TYPE_CHECKING` | ثابت |
| `فيو_كومبات_ديسكوفيريرس_جاكس_جاكسليب_PKG_NAME` | `feu.compat.discoverers.jax.JAXLIB_PKG_NAME` | ثابت |
| `فيو_كومبات_ديسكوفيريرس_دوكدب_TYPE_تشيكينج` | `feu.compat.discoverers.duckdb.TYPE_CHECKING` | ثابت |
| `فيو_كومبات_ديسكوفيريرس_ريجيستري_TYPE_تشيكينج` | `feu.compat.discoverers.registry.TYPE_CHECKING` | ثابت |
| `فيو_كومبات_ديسكوفيريرس_وتيلس_TYPE_تشيكينج` | `feu.compat.discoverers.utils.TYPE_CHECKING` | ثابت |
| `فيو_كومبات_ديسكوفيريرس_ينتيرفاك_TYPE_تشيكينج` | `feu.compat.discoverers.interface.TYPE_CHECKING` | ثابت |
| `فيو_كومبات_ريجيستري_TYPE_تشيكينج` | `feu.compat.registry.TYPE_CHECKING` | ثابت |
| `فيو_كومبات_ماتريكس_TYPE_تشيكينج` | `feu.compat.matrix.TYPE_CHECKING` | ثابت |
| `فيو_كومبات_ينتيرفاك_TYPE_تشيكينج` | `feu.compat.interface.TYPE_CHECKING` | ثابت |
| `فيو_لوكال_جيت_TYPE_تشيكينج` | `feu.local_git.TYPE_CHECKING` | ثابت |
| `فيو_وتيلس_باكاج_TYPE_تشيكينج` | `feu.utils.package.TYPE_CHECKING` | ثابت |
| `فيو_وتيلس_فالباك_كليك_TYPE_تشيكينج` | `feu.utils.fallback.click.TYPE_CHECKING` | ثابت |
| `فيو_وتيلس_مابينج_TYPE_تشيكينج` | `feu.utils.mapping.TYPE_CHECKING` | ثابت |
| `فيو_وتيلس_هتب_TYPE_تشيكينج` | `feu.utils.http.TYPE_CHECKING` | ثابت |
| `فيو_يمبورتس_جيت_TYPE_تشيكينج` | `feu.imports.git.TYPE_CHECKING` | ثابت |
| `فيو_يمبورتس_ريتش_TYPE_تشيكينج` | `feu.imports.rich.TYPE_CHECKING` | ثابت |
| `فيو_يمبورتس_ريكويستس_TYPE_تشيكينج` | `feu.imports.requests.TYPE_CHECKING` | ثابت |
| `فيو_يمبورتس_كليك_TYPE_تشيكينج` | `feu.imports.click.TYPE_CHECKING` | ثابت |
| `فيو_يمبورتس_ورليب_3_TYPE_تشيكينج` | `feu.imports.urllib3.TYPE_CHECKING` | ثابت |
| `فيو_يمبورتس_ونيفيرسال_TYPE_تشيكينج` | `feu.imports.universal.TYPE_CHECKING` | ثابت |
| `فيو_ينستال_بيب_ريسولفير_TYPE_تشيكينج` | `feu.install.pip.resolver.TYPE_CHECKING` | ثابت |
| `فيو_ينستال_بيب_ينستالير_TYPE_تشيكينج` | `feu.install.pip.installer.TYPE_CHECKING` | ثابت |
| `فيو_ينستال_ريجيستري_TYPE_تشيكينج` | `feu.install.registry.TYPE_CHECKING` | ثابت |
| `فيو_ينستال_وتيلس_TYPE_تشيكينج` | `feu.install.utils.TYPE_CHECKING` | ثابت |
| `فيو_ينستال_ينستالير_TYPE_تشيكينج` | `feu.install.installer.TYPE_CHECKING` | ثابت |
