Last updated: 2026-12-08

# مكتبة xontrib_xgit للغة APL

مكتبة xontrib للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `xontrib`.

## التثبيت

```
عمار مكتبة تحميل xontrib_xgit
```

أو من داخل مشروعك:

```apl
استورد xontrib
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `xontrib`، فلازم تكون متسطبة:

```
pip install xontrib-xgit
```

## الكلمات اللي بتضيفها

**176 عنصراً عربياً** (الدوال: 168، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كسونتريب_كسجيت_أنواع_جيت_استثناء` | `xontrib.xgit.types.GitException` | دالة |
| `كسونتريب_كسجيت_أنواع_جيت_خطأ` | `xontrib.xgit.types.GitError` | دالة |
| `كسونتريب_كسجيت_أنواع_جيت_دير_نوت_فاوند_خطأ` | `xontrib.xgit.types.GitDirNotFoundError` | دالة |
| `كسونتريب_كسجيت_أنواع_جيت_قيمة_خطأ` | `xontrib.xgit.types.GitValueError` | دالة |
| `كسونتريب_كسجيت_أنواع_جيت_نو_برانتش_استثناء` | `xontrib.xgit.types.GitNoBranchException` | دالة |
| `كسونتريب_كسجيت_أنواع_جيت_نو_تشيكاوت_استثناء` | `xontrib.xgit.types.GitNoCheckoutException` | دالة |
| `كسونتريب_كسجيت_أنواع_جيت_نو_ريبوسيتوري_استثناء` | `xontrib.xgit.types.GitNoRepositoryException` | دالة |
| `كسونتريب_كسجيت_أنواع_جيت_نو_سيسيون_استثناء` | `xontrib.xgit.types.GitNoSessionException` | دالة |
| `كسونتريب_كسجيت_أنواع_جيت_نو_وركتري_استثناء` | `xontrib.xgit.types.GitNoWorktreeException` | دالة |
| `كسونتريب_كسجيت_أنواع_ريبوسيتوري_نوت_فاوند_خطأ` | `xontrib.xgit.types.RepositoryNotFoundError` | دالة |
| `كسونتريب_كسجيت_أنواع_قيمة_هاندلير` | `xontrib.xgit.types.ValueHandler` | دالة |
| `كسونتريب_كسجيت_أنواع_وركتري_نوت_فاوند_خطأ` | `xontrib.xgit.types.WorktreeNotFoundError` | دالة |
| `كسونتريب_كسجيت_أنواع_ينيت_فن` | `xontrib.xgit.types.InitFn` | دالة |
| `كسونتريب_كسجيت_بيرسون_بيرسون` | `xontrib.xgit.person.Person` | دالة |
| `كسونتريب_كسجيت_بيرسون_كوميتيد_حسب` | `xontrib.xgit.person.CommittedBy` | دالة |
| `كسونتريب_كسجيت_جيت_كمد_جيت_كمد` | `xontrib.xgit.git_cmd.GitCmd` | دالة |
| `كسونتريب_كسجيت_جيت_كمد_جيت_كمد_جيت_أسطر` | `xontrib.xgit.git_cmd.GitCmd.git_lines` | دالة |
| `كسونتريب_كسجيت_جيت_كمد_جيت_كمد_جيت_بيناري` | `xontrib.xgit.git_cmd.GitCmd.git_binary` | دالة |
| `كسونتريب_كسجيت_جيت_كمد_جيت_كمد_جيت_تدفق` | `xontrib.xgit.git_cmd.GitCmd.git_stream` | دالة |
| `كسونتريب_كسجيت_جيت_كمد_جيت_كمد_جيت_قائمة` | `xontrib.xgit.git_cmd.GitCmd.git_list` | دالة |
| `كسونتريب_كسجيت_جيت_كمد_جيت_كمد_جيت_نص` | `xontrib.xgit.git_cmd.GitCmd.git_string` | دالة |
| `كسونتريب_كسجيت_جيت_كمد_جيت_كمد_ريف_بارس` | `xontrib.xgit.git_cmd.GitCmd.rev_parse` | دالة |
| `كسونتريب_كسجيت_جيت_كمد_جيت_كمد_ريف_بارس_ن` | `xontrib.xgit.git_cmd.GitCmd.rev_parse_n` | دالة |
| `كسونتريب_كسجيت_جيت_كمد_جيت_كمد_سيمبوليك_ريف` | `xontrib.xgit.git_cmd.GitCmd.symbolic_ref` | دالة |
| `كسونتريب_كسجيت_جيت_كمد_جيت_كمد_شغّل` | `xontrib.xgit.git_cmd.GitCmd.run` | دالة |
| `كسونتريب_كسجيت_جيت_كمد_جيت_كمد_شغّل_أسطر` | `xontrib.xgit.git_cmd.GitCmd.run_lines` | دالة |
| `كسونتريب_كسجيت_جيت_كمد_جيت_كمد_شغّل_تدفق` | `xontrib.xgit.git_cmd.GitCmd.run_stream` | دالة |
| `كسونتريب_كسجيت_جيت_كمد_جيت_كمد_شغّل_قائمة` | `xontrib.xgit.git_cmd.GitCmd.run_list` | دالة |
| `كسونتريب_كسجيت_جيت_كمد_جيت_كمد_شغّل_نص` | `xontrib.xgit.git_cmd.GitCmd.run_string` | دالة |
| `كسونتريب_كسجيت_جيت_كمد_جيت_كمد_وركتري_لوكاتيونس` | `xontrib.xgit.git_cmd.GitCmd.worktree_locations` | دالة |
| `كسونتريب_كسجيت_جيت_مسار_جيت_مسار` | `xontrib.xgit.git_path.GitPath` | دالة |
| `كسونتريب_كسجيت_جيت_مسار_مسار_أساس` | `xontrib.xgit.git_path.PathBase` | دالة |
| `كسونتريب_كسجيت_ديكوراتورس_بريفيكس_كوماند` | `xontrib.xgit.decorators.prefix_command` | دالة |
| `كسونتريب_كسجيت_ديكوراتورس_سيسيون` | `xontrib.xgit.decorators.session` | دالة |
| `كسونتريب_كسجيت_ديكوراتورس_كمد_خطأ` | `xontrib.xgit.decorators.CmdError` | دالة |
| `كسونتريب_كسجيت_ديكوراتورس_كوماند` | `xontrib.xgit.decorators.command` | دالة |
| `كسونتريب_كسجيت_ديكوراتورس_كوماند_معلومات` | `xontrib.xgit.decorators.CommandInfo` | دالة |
| `كسونتريب_كسجيت_ديكوراتورس_كومبليت_دير` | `xontrib.xgit.decorators.complete_dir` | دالة |
| `كسونتريب_كسجيت_ديكوراتورس_كومبليت_ريف` | `xontrib.xgit.decorators.complete_ref` | دالة |
| `كسونتريب_كسجيت_ديكوراتورس_كونتيكست` | `xontrib.xgit.decorators.context` | دالة |
| `كسونتريب_كسجيت_ديكوراتورس_كونفيرت` | `xontrib.xgit.decorators.convert` | دالة |
| `كسونتريب_كسجيت_ديكوراتورس_نارجس` | `xontrib.xgit.decorators.nargs` | دالة |
| `كسونتريب_كسجيت_ديكوراتورس_يفينت_هاندلير` | `xontrib.xgit.decorators.event_handler` | دالة |
| `كسونتريب_كسجيت_ديكوراتورس_ينفوكاتيون_معلومات` | `xontrib.xgit.decorators.InvocationInfo` | دالة |
| `كسونتريب_كسجيت_رونيرس_أساس_سيسيون_رونير` | `xontrib.xgit.runners.BaseSessionRunner` | دالة |
| `كسونتريب_كسجيت_رونيرس_بريفيكس_كوماند` | `xontrib.xgit.runners.PrefixCommand` | دالة |
| `كسونتريب_كسجيت_رونيرس_رونير` | `xontrib.xgit.runners.Runner` | دالة |
| `كسونتريب_كسجيت_رونيرس_رونير_بير_سيسيون_رونير` | `xontrib.xgit.runners.RunnerPerSessionRunner` | دالة |
| `كسونتريب_كسجيت_رونيرس_رونير_بير_سيسيون_رونير_ونينجيكت` | `xontrib.xgit.runners.RunnerPerSessionRunner.uninject` | دالة |
| `كسونتريب_كسجيت_رونيرس_رونير_بير_سيسيون_رونير_ينجيكت` | `xontrib.xgit.runners.RunnerPerSessionRunner.inject` | دالة |
| `كسونتريب_كسجيت_رونيرس_رونير_ونينجيكت` | `xontrib.xgit.runners.Runner.uninject` | دالة |
| `كسونتريب_كسجيت_رونيرس_رونير_ينجيكت` | `xontrib.xgit.runners.Runner.inject` | دالة |
| `كسونتريب_كسجيت_رونيرس_شاريد_سيسيون_رونير` | `xontrib.xgit.runners.SharedSessionRunner` | دالة |
| `كسونتريب_كسجيت_رونيرس_كوماند` | `xontrib.xgit.runners.Command` | دالة |
| `كسونتريب_كسجيت_رونيرس_كوماند_ينجيكت` | `xontrib.xgit.runners.Command.inject` | دالة |
| `كسونتريب_كسجيت_رونيرس_يفينت_رونير` | `xontrib.xgit.runners.EventRunner` | دالة |
| `كسونتريب_كسجيت_رونيرس_يفينت_رونير_ونينجيكت` | `xontrib.xgit.runners.EventRunner.uninject` | دالة |
| `كسونتريب_كسجيت_ريف_أنواع_برانتش` | `xontrib.xgit.ref_types.Branch` | دالة |
| `كسونتريب_كسجيت_ريف_أنواع_برانتش_برانتش_اسم` | `xontrib.xgit.ref_types.Branch.branch_name` | دالة |
| `كسونتريب_كسجيت_ريف_أنواع_تاج` | `xontrib.xgit.ref_types.Tag` | دالة |
| `كسونتريب_كسجيت_ريف_أنواع_تاج_تاج_اسم` | `xontrib.xgit.ref_types.Tag.tag_name` | دالة |
| `كسونتريب_كسجيت_ريف_أنواع_جيت_ريف` | `xontrib.xgit.ref_types.GitRef` | دالة |
| `كسونتريب_كسجيت_ريف_أنواع_ريبلاسيمينت` | `xontrib.xgit.ref_types.Replacement` | دالة |
| `كسونتريب_كسجيت_ريف_أنواع_ريموت_برانتش` | `xontrib.xgit.ref_types.RemoteBranch` | دالة |
| `كسونتريب_كسجيت_ريف_أنواع_ريموت_برانتش_ريموت_برانتش_اسم` | `xontrib.xgit.ref_types.RemoteBranch.remote_branch_name` | دالة |
| `كسونتريب_كسجيت_ريف_أنواع_نوت` | `xontrib.xgit.ref_types.Note` | دالة |
| `كسونتريب_كسجيت_عروض_إلى_جسون_إلى_جسون` | `xontrib.xgit.views.to_json.to_json` | دالة |
| `كسونتريب_كسجيت_عروض_إلى_جسون_جسون_نوع` | `xontrib.xgit.views.to_json.json_type` | دالة |
| `كسونتريب_كسجيت_عروض_إلى_جسون_ريماب_خطأ` | `xontrib.xgit.views.to_json.RemapError` | دالة |
| `كسونتريب_كسجيت_عروض_إلى_جسون_ريماب_يدس` | `xontrib.xgit.views.to_json.remap_ids` | دالة |
| `كسونتريب_كسجيت_عروض_إلى_جسون_فروم_جسون` | `xontrib.xgit.views.to_json.from_json` | دالة |
| `كسونتريب_كسجيت_عروض_إلى_جسون_هل_تسلسل` | `xontrib.xgit.views.to_json.is_sequence` | دالة |
| `كسونتريب_كسجيت_عروض_إلى_جسون_هل_مابينج` | `xontrib.xgit.views.to_json.is_mapping` | دالة |
| `كسونتريب_كسجيت_عروض_تابل_تابل_عرض` | `xontrib.xgit.views.table.TableView` | دالة |
| `كسونتريب_كسجيت_عروض_تابل_كولومن` | `xontrib.xgit.views.table.Column` | دالة |
| `كسونتريب_كسجيت_عروض_تابل_كولومن_ريسيت` | `xontrib.xgit.views.table.Column.reset` | دالة |
| `كسونتريب_كسجيت_عروض_تابل_يكستراكتور_فن_مولتي` | `xontrib.xgit.views.table.ExtractorFnMulti` | دالة |
| `كسونتريب_كسجيت_عروض_جسون_أنواع_أقصى_ديبث_جسون` | `xontrib.xgit.views.json_types.MaxDepthJson` | دالة |
| `كسونتريب_كسجيت_عروض_جسون_أنواع_إلى_جسون_وفيريد` | `xontrib.xgit.views.json_types.ToJsonOverride` | دالة |
| `كسونتريب_كسجيت_عروض_جسون_أنواع_تسلسل_جسون` | `xontrib.xgit.views.json_types.SequenceJson` | دالة |
| `كسونتريب_كسجيت_عروض_جسون_أنواع_جسون_جسون` | `xontrib.xgit.views.json_types.JsonJson` | دالة |
| `كسونتريب_كسجيت_عروض_جسون_أنواع_جسون_ديسكريبير` | `xontrib.xgit.views.json_types.JsonDescriber` | دالة |
| `كسونتريب_كسجيت_عروض_جسون_أنواع_جسون_ديسكريبير_إلى_جسون` | `xontrib.xgit.views.json_types.JsonDescriber.to_json` | دالة |
| `كسونتريب_كسجيت_عروض_جسون_أنواع_جسون_ديسكريبير_فروم_جسون` | `xontrib.xgit.views.json_types.JsonDescriber.from_json` | دالة |
| `كسونتريب_كسجيت_عروض_جسون_أنواع_جسون_ريبريسينتاتيون` | `xontrib.xgit.views.json_types.JsonRepresentation` | دالة |
| `كسونتريب_كسجيت_عروض_جسون_أنواع_جسون_هاندلير` | `xontrib.xgit.views.json_types.JsonHandler` | دالة |
| `كسونتريب_كسجيت_عروض_جسون_أنواع_جسونابل` | `xontrib.xgit.views.json_types.Jsonable` | دالة |
| `كسونتريب_كسجيت_عروض_جسون_أنواع_جسونابل_إلى_جسون` | `xontrib.xgit.views.json_types.Jsonable.to_json` | دالة |
| `كسونتريب_كسجيت_عروض_جسون_أنواع_خطأ_جسون` | `xontrib.xgit.views.json_types.ErrorJson` | دالة |
| `كسونتريب_كسجيت_عروض_جسون_أنواع_خطأ_ميساج_جسون` | `xontrib.xgit.views.json_types.ErrorMessageJson` | دالة |
| `كسونتريب_كسجيت_عروض_جسون_أنواع_سيركولار_ريف_جسون` | `xontrib.xgit.views.json_types.CircularRefJson` | دالة |
| `كسونتريب_كسجيت_عروض_جسون_أنواع_فروم_جسون_وفيريد` | `xontrib.xgit.views.json_types.FromJsonOverride` | دالة |
| `كسونتريب_كسجيت_عروض_جسون_أنواع_كونتينير_جسون` | `xontrib.xgit.views.json_types.ContainerJson` | دالة |
| `كسونتريب_كسجيت_عروض_جسون_أنواع_مابينج_جسون` | `xontrib.xgit.views.json_types.MappingJson` | دالة |
| `كسونتريب_كسجيت_عروض_جسون_أنواع_نوع_جسون` | `xontrib.xgit.views.json_types.TypeJson` | دالة |
| `كسونتريب_كسجيت_عروض_جسون_أنواع_ينستانك_جسون` | `xontrib.xgit.views.json_types.InstanceJson` | دالة |
| `كسونتريب_كسجيت_عروض_عرض_بريتي_فن` | `xontrib.xgit.views.view.PrettyFn` | دالة |
| `كسونتريب_كسجيت_عروض_عرض_ديسبلي_فن` | `xontrib.xgit.views.view.DisplayFn` | دالة |
| `كسونتريب_كسجيت_عروض_عرض_عرض` | `xontrib.xgit.views.view.View` | دالة |
| `كسونتريب_كسجيت_عروض_عرض_عرض_إعداد` | `xontrib.xgit.views.view.View.config` | دالة |
| `كسونتريب_كسجيت_عروض_عرض_عرض_إعداد_2` | `xontrib.xgit.views.view.ViewConfig` | دالة |
| `كسونتريب_كسجيت_عروض_عرض_كونفيرتير_فن` | `xontrib.xgit.views.view.ConverterFn` | دالة |
| `كسونتريب_كسجيت_عروض_مولتيفيو_افتراضي_يكستراكتور` | `xontrib.xgit.views.multiview.default_extractor` | دالة |
| `كسونتريب_كسجيت_عروض_مولتيفيو_بريتي_فن_مولتي` | `xontrib.xgit.views.multiview.PrettyFnMulti` | دالة |
| `كسونتريب_كسجيت_عروض_مولتيفيو_ديسبلي_فن_مولتي` | `xontrib.xgit.views.multiview.DisplayFnMulti` | دالة |
| `كسونتريب_كسجيت_عروض_مولتيفيو_رتّب_فن_مولتي` | `xontrib.xgit.views.multiview.SortFnMulti` | دالة |
| `كسونتريب_كسجيت_عروض_مولتيفيو_صفّي_فن_مولتي` | `xontrib.xgit.views.multiview.FilterFnMulti` | دالة |
| `كسونتريب_كسجيت_عروض_مولتيفيو_كونفيرتير_فن_مولتي` | `xontrib.xgit.views.multiview.ConverterFnMulti` | دالة |
| `كسونتريب_كسجيت_عروض_مولتيفيو_مولتي_عرض` | `xontrib.xgit.views.multiview.MultiView` | دالة |
| `كسونتريب_كسجيت_عروض_مولتيفيو_مولتي_عرض_إعداد` | `xontrib.xgit.views.multiview.MultiViewConfig` | دالة |
| `كسونتريب_كسجيت_عروض_مولتيفيو_يكستراكتور_فن_مولتي` | `xontrib.xgit.views.multiview.ExtractorFnMulti` | دالة |
| `كسونتريب_كسجيت_كونتيكست_أنواع_جيت_ريبوسيتوري` | `xontrib.xgit.context_types.GitRepository` | دالة |
| `كسونتريب_كسجيت_كونتيكست_أنواع_جيت_ريبوسيتوري_أضف_ريفيرينك` | `xontrib.xgit.context_types.GitRepository.add_reference` | دالة |
| `كسونتريب_كسجيت_كونتيكست_أنواع_جيت_ريبوسيتوري_افتح_وركتري` | `xontrib.xgit.context_types.GitRepository.open_worktree` | دالة |
| `كسونتريب_كسجيت_كونتيكست_أنواع_جيت_ريبوسيتوري_جلب_ريف` | `xontrib.xgit.context_types.GitRepository.get_ref` | دالة |
| `كسونتريب_كسجيت_كونتيكست_أنواع_جيت_ريبوسيتوري_جلب_وبجيكت` | `xontrib.xgit.context_types.GitRepository.get_object` | دالة |
| `كسونتريب_كسجيت_كونتيكست_أنواع_جيت_ريبوسيتوري_جلب_وركتري` | `xontrib.xgit.context_types.GitRepository.get_worktree` | دالة |
| `كسونتريب_كسجيت_كونتيكست_أنواع_جيت_كونتيكست` | `xontrib.xgit.context_types.GitContext` | دالة |
| `كسونتريب_كسجيت_كونتيكست_أنواع_جيت_كونتيكست_أضف_ريفيرينك` | `xontrib.xgit.context_types.GitContext.add_reference` | دالة |
| `كسونتريب_كسجيت_كونتيكست_أنواع_جيت_كونتيكست_افتح_ريبوسيتوري` | `xontrib.xgit.context_types.GitContext.open_repository` | دالة |
| `كسونتريب_كسجيت_كونتيكست_أنواع_جيت_كونتيكست_افتح_وركتري` | `xontrib.xgit.context_types.GitContext.open_worktree` | دالة |
| `كسونتريب_كسجيت_كونتيكست_أنواع_جيت_كونتيكست_جلب` | `xontrib.xgit.context_types.GitContext.get` | دالة |
| `كسونتريب_كسجيت_كونتيكست_أنواع_جيت_وركتري` | `xontrib.xgit.context_types.GitWorktree` | دالة |
| `كسونتريب_كسجيت_كونفيرسيون_مجر_ارج_ترانسفورم` | `xontrib.xgit.conversion_mgr.ArgTransform` | دالة |
| `كسونتريب_كسجيت_كونفيرسيون_مجر_كونفيرسيون_ماناجير` | `xontrib.xgit.conversion_mgr.ConversionManager` | دالة |
| `كسونتريب_كسجيت_كونفيرسيون_مجر_كونفيرسيون_ماناجير_كونفيرت` | `xontrib.xgit.conversion_mgr.ConversionManager.convert` | دالة |
| `كسونتريب_كسجيت_كونفيرسيون_مجر_نوع_ترانسفورم` | `xontrib.xgit.conversion_mgr.TypeTransform` | دالة |
| `كسونتريب_كسجيت_مين_كسجيت_فيرسيون` | `xontrib.xgit.main.xgit_version` | دالة |
| `كسونتريب_كسجيت_نوع_الياسيس_310_ت_نوع_من` | `xontrib.xgit.type_aliases_310.t_type_of` | دالة |
| `كسونتريب_كسجيت_وبجيكت_أنواع_جيت_بلوب` | `xontrib.xgit.object_types.GitBlob` | دالة |
| `كسونتريب_كسجيت_وبجيكت_أنواع_جيت_تاج_وبجيكت` | `xontrib.xgit.object_types.GitTagObject` | دالة |
| `كسونتريب_كسجيت_وبجيكت_أنواع_جيت_تري` | `xontrib.xgit.object_types.GitTree` | دالة |
| `كسونتريب_كسجيت_وبجيكت_أنواع_جيت_تري_جلب` | `xontrib.xgit.object_types.GitTree.get` | دالة |
| `كسونتريب_كسجيت_وبجيكت_أنواع_جيت_كوميت` | `xontrib.xgit.object_types.GitCommit` | دالة |
| `كسونتريب_كسجيت_وبجيكت_أنواع_جيت_وبجيكت` | `xontrib.xgit.object_types.GitObject` | دالة |
| `كسونتريب_كسجيت_وبجيكت_أنواع_جيت_وبجيكت_اس` | `xontrib.xgit.object_types.GitObject.as_` | دالة |
| `كسونتريب_كسجيت_وبجيكت_أنواع_جيت_يد` | `xontrib.xgit.object_types.GitId` | دالة |
| `كسونتريب_كسجيت_وتيلس_بر` | `xontrib.xgit.utils.pre` | دالة |
| `كسونتريب_كسجيت_وتيلس_بريبوست` | `xontrib.xgit.utils.prepost` | دالة |
| `كسونتريب_كسجيت_وتيلس_برينت_يف` | `xontrib.xgit.utils.print_if` | دالة |
| `كسونتريب_كسجيت_وتيلس_بوست` | `xontrib.xgit.utils.post` | دالة |
| `كسونتريب_كسجيت_وتيلس_ريلاتيف_إلى_هوم` | `xontrib.xgit.utils.relative_to_home` | دالة |
| `كسونتريب_كسجيت_وتيلس_شورتين_برانتش` | `xontrib.xgit.utils.shorten_branch` | دالة |
| `كسونتريب_كسجيت_وتيلس_مسار_اند_بارينتس` | `xontrib.xgit.utils.path_and_parents` | دالة |
| `كسونتريب_كسجيت_يدينتيتي_ضبط_يدينتيتي_ضبط` | `xontrib.xgit.identity_set.IdentitySet` | دالة |
| `كسونتريب_كسجيت_يدينتيتي_ضبط_يدينتيتي_ضبط_أضف` | `xontrib.xgit.identity_set.IdentitySet.add` | دالة |
| `كسونتريب_كسجيت_يدينتيتي_ضبط_يدينتيتي_ضبط_تجاهل` | `xontrib.xgit.identity_set.IdentitySet.discard` | دالة |
| `كسونتريب_كسجيت_ينتري_أنواع_جيت_ينتري` | `xontrib.xgit.entry_types.GitEntry` | دالة |
| `كسونتريب_كسجيت_ينتري_أنواع_جيت_ينتري_بلوب` | `xontrib.xgit.entry_types.GitEntryBlob` | دالة |
| `كسونتريب_كسجيت_ينتري_أنواع_جيت_ينتري_تري` | `xontrib.xgit.entry_types.GitEntryTree` | دالة |
| `كسونتريب_كسجيت_ينتري_أنواع_جيت_ينتري_كوميت` | `xontrib.xgit.entry_types.GitEntryCommit` | دالة |
| `كسونتريب_كسجيت_ينفوكير_أساس_سيسيون_ينفوكير` | `xontrib.xgit.invoker.BaseSessionInvoker` | دالة |
| `كسونتريب_كسجيت_ينفوكير_أساس_سيسيون_ينفوكير_إنشاء_رونير` | `xontrib.xgit.invoker.BaseSessionInvoker.create_runner` | دالة |
| `كسونتريب_كسجيت_ينفوكير_ارج_قسّم` | `xontrib.xgit.invoker.ArgSplit` | دالة |
| `كسونتريب_كسجيت_ينفوكير_ارجومينت_خطأ` | `xontrib.xgit.invoker.ArgumentError` | دالة |
| `كسونتريب_كسجيت_ينفوكير_بريفيكس_كوماند_ينفوكير` | `xontrib.xgit.invoker.PrefixCommandInvoker` | دالة |
| `كسونتريب_كسجيت_ينفوكير_بريفيكس_كوماند_ينفوكير_أضف_سوبكوماند` | `xontrib.xgit.invoker.PrefixCommandInvoker.add_subcommand` | دالة |
| `كسونتريب_كسجيت_ينفوكير_بريفيكس_كوماند_ينفوكير_إنشاء_رونير` | `xontrib.xgit.invoker.PrefixCommandInvoker.create_runner` | دالة |
| `كسونتريب_كسجيت_ينفوكير_رونير_بير_سيسيون_ينفوكير` | `xontrib.xgit.invoker.RunnerPerSessionInvoker` | دالة |
| `كسونتريب_كسجيت_ينفوكير_رونير_بير_سيسيون_ينفوكير_ينجيكت` | `xontrib.xgit.invoker.RunnerPerSessionInvoker.inject` | دالة |
| `كسونتريب_كسجيت_ينفوكير_شاريد_سيسيون_ينفوكير` | `xontrib.xgit.invoker.SharedSessionInvoker` | دالة |
| `كسونتريب_كسجيت_ينفوكير_شاريد_سيسيون_ينفوكير_إنشاء_رونير` | `xontrib.xgit.invoker.SharedSessionInvoker.create_runner` | دالة |
| `كسونتريب_كسجيت_ينفوكير_كوماند_ينفوكير` | `xontrib.xgit.invoker.CommandInvoker` | دالة |
| `كسونتريب_كسجيت_ينفوكير_كوماند_ينفوكير_إنشاء_رونير` | `xontrib.xgit.invoker.CommandInvoker.create_runner` | دالة |
| `كسونتريب_كسجيت_ينفوكير_كوماند_ينفوكير_يكستراكت_كيوردس` | `xontrib.xgit.invoker.CommandInvoker.extract_keywords` | دالة |
| `كسونتريب_كسجيت_ينفوكير_يفينت_ينفوكير` | `xontrib.xgit.invoker.EventInvoker` | دالة |
| `كسونتريب_كسجيت_ينفوكير_يفينت_ينفوكير_إنشاء_رونير` | `xontrib.xgit.invoker.EventInvoker.create_runner` | دالة |
| `كسونتريب_كسجيت_ينفوكير_ينفوكير` | `xontrib.xgit.invoker.Invoker` | دالة |
| `كسونتريب_كسجيت_بيرسون_TYPE_تشيكينج` | `xontrib.xgit.person.TYPE_CHECKING` | ثابت |
| `كسونتريب_كسجيت_جيت_كمد_PIPE` | `xontrib.xgit.git_cmd.PIPE` | ثابت |
| `كسونتريب_كسجيت_جيت_كمد_TYPE_تشيكينج` | `xontrib.xgit.git_cmd.TYPE_CHECKING` | ثابت |
| `كسونتريب_كسجيت_رونيرس_TYPE_تشيكينج` | `xontrib.xgit.runners.TYPE_CHECKING` | ثابت |
| `كسونتريب_كسجيت_ريف_أنواع_TYPE_تشيكينج` | `xontrib.xgit.ref_types.TYPE_CHECKING` | ثابت |
| `كسونتريب_كسجيت_عروض_جسون_أنواع_TYPE_تشيكينج` | `xontrib.xgit.views.json_types.TYPE_CHECKING` | ثابت |
| `كسونتريب_كسجيت_كونتيكست_أنواع_TYPE_تشيكينج` | `xontrib.xgit.context_types.TYPE_CHECKING` | ثابت |
| `كسونتريب_كسجيت_ينتري_أنواع_TYPE_تشيكينج` | `xontrib.xgit.entry_types.TYPE_CHECKING` | ثابت |
