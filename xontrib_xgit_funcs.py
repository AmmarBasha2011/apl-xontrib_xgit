"""مولّد تلقائياً — مكتبة xontrib_xgit لـ APL.

مكتبة xontrib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية xontrib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

XONTRIB_XGIT_FUNCS = {
    "كسونتريب_كسجيت_أنواع_جيت_استثناء": "xontrib.xgit.types.GitException",
    "كسونتريب_كسجيت_أنواع_جيت_خطأ": "xontrib.xgit.types.GitError",
    "كسونتريب_كسجيت_أنواع_جيت_دير_نوت_فاوند_خطأ": "xontrib.xgit.types.GitDirNotFoundError",
    "كسونتريب_كسجيت_أنواع_جيت_قيمة_خطأ": "xontrib.xgit.types.GitValueError",
    "كسونتريب_كسجيت_أنواع_جيت_نو_برانتش_استثناء": "xontrib.xgit.types.GitNoBranchException",
    "كسونتريب_كسجيت_أنواع_جيت_نو_تشيكاوت_استثناء": "xontrib.xgit.types.GitNoCheckoutException",
    "كسونتريب_كسجيت_أنواع_جيت_نو_ريبوسيتوري_استثناء": "xontrib.xgit.types.GitNoRepositoryException",
    "كسونتريب_كسجيت_أنواع_جيت_نو_سيسيون_استثناء": "xontrib.xgit.types.GitNoSessionException",
    "كسونتريب_كسجيت_أنواع_جيت_نو_وركتري_استثناء": "xontrib.xgit.types.GitNoWorktreeException",
    "كسونتريب_كسجيت_أنواع_ريبوسيتوري_نوت_فاوند_خطأ": "xontrib.xgit.types.RepositoryNotFoundError",
    "كسونتريب_كسجيت_أنواع_قيمة_هاندلير": "xontrib.xgit.types.ValueHandler",
    "كسونتريب_كسجيت_أنواع_وركتري_نوت_فاوند_خطأ": "xontrib.xgit.types.WorktreeNotFoundError",
    "كسونتريب_كسجيت_أنواع_ينيت_فن": "xontrib.xgit.types.InitFn",
    "كسونتريب_كسجيت_بيرسون_بيرسون": "xontrib.xgit.person.Person",
    "كسونتريب_كسجيت_بيرسون_كوميتيد_حسب": "xontrib.xgit.person.CommittedBy",
    "كسونتريب_كسجيت_جيت_كمد_جيت_كمد": "xontrib.xgit.git_cmd.GitCmd",
    "كسونتريب_كسجيت_جيت_كمد_جيت_كمد_جيت_أسطر": "xontrib.xgit.git_cmd.GitCmd.git_lines",
    "كسونتريب_كسجيت_جيت_كمد_جيت_كمد_جيت_بيناري": "xontrib.xgit.git_cmd.GitCmd.git_binary",
    "كسونتريب_كسجيت_جيت_كمد_جيت_كمد_جيت_تدفق": "xontrib.xgit.git_cmd.GitCmd.git_stream",
    "كسونتريب_كسجيت_جيت_كمد_جيت_كمد_جيت_قائمة": "xontrib.xgit.git_cmd.GitCmd.git_list",
    "كسونتريب_كسجيت_جيت_كمد_جيت_كمد_جيت_نص": "xontrib.xgit.git_cmd.GitCmd.git_string",
    "كسونتريب_كسجيت_جيت_كمد_جيت_كمد_ريف_بارس": "xontrib.xgit.git_cmd.GitCmd.rev_parse",
    "كسونتريب_كسجيت_جيت_كمد_جيت_كمد_ريف_بارس_ن": "xontrib.xgit.git_cmd.GitCmd.rev_parse_n",
    "كسونتريب_كسجيت_جيت_كمد_جيت_كمد_سيمبوليك_ريف": "xontrib.xgit.git_cmd.GitCmd.symbolic_ref",
    "كسونتريب_كسجيت_جيت_كمد_جيت_كمد_شغّل": "xontrib.xgit.git_cmd.GitCmd.run",
    "كسونتريب_كسجيت_جيت_كمد_جيت_كمد_شغّل_أسطر": "xontrib.xgit.git_cmd.GitCmd.run_lines",
    "كسونتريب_كسجيت_جيت_كمد_جيت_كمد_شغّل_تدفق": "xontrib.xgit.git_cmd.GitCmd.run_stream",
    "كسونتريب_كسجيت_جيت_كمد_جيت_كمد_شغّل_قائمة": "xontrib.xgit.git_cmd.GitCmd.run_list",
    "كسونتريب_كسجيت_جيت_كمد_جيت_كمد_شغّل_نص": "xontrib.xgit.git_cmd.GitCmd.run_string",
    "كسونتريب_كسجيت_جيت_كمد_جيت_كمد_وركتري_لوكاتيونس": "xontrib.xgit.git_cmd.GitCmd.worktree_locations",
    "كسونتريب_كسجيت_جيت_مسار_جيت_مسار": "xontrib.xgit.git_path.GitPath",
    "كسونتريب_كسجيت_جيت_مسار_مسار_أساس": "xontrib.xgit.git_path.PathBase",
    "كسونتريب_كسجيت_ديكوراتورس_بريفيكس_كوماند": "xontrib.xgit.decorators.prefix_command",
    "كسونتريب_كسجيت_ديكوراتورس_سيسيون": "xontrib.xgit.decorators.session",
    "كسونتريب_كسجيت_ديكوراتورس_كمد_خطأ": "xontrib.xgit.decorators.CmdError",
    "كسونتريب_كسجيت_ديكوراتورس_كوماند": "xontrib.xgit.decorators.command",
    "كسونتريب_كسجيت_ديكوراتورس_كوماند_معلومات": "xontrib.xgit.decorators.CommandInfo",
    "كسونتريب_كسجيت_ديكوراتورس_كومبليت_دير": "xontrib.xgit.decorators.complete_dir",
    "كسونتريب_كسجيت_ديكوراتورس_كومبليت_ريف": "xontrib.xgit.decorators.complete_ref",
    "كسونتريب_كسجيت_ديكوراتورس_كونتيكست": "xontrib.xgit.decorators.context",
    "كسونتريب_كسجيت_ديكوراتورس_كونفيرت": "xontrib.xgit.decorators.convert",
    "كسونتريب_كسجيت_ديكوراتورس_نارجس": "xontrib.xgit.decorators.nargs",
    "كسونتريب_كسجيت_ديكوراتورس_يفينت_هاندلير": "xontrib.xgit.decorators.event_handler",
    "كسونتريب_كسجيت_ديكوراتورس_ينفوكاتيون_معلومات": "xontrib.xgit.decorators.InvocationInfo",
    "كسونتريب_كسجيت_رونيرس_أساس_سيسيون_رونير": "xontrib.xgit.runners.BaseSessionRunner",
    "كسونتريب_كسجيت_رونيرس_بريفيكس_كوماند": "xontrib.xgit.runners.PrefixCommand",
    "كسونتريب_كسجيت_رونيرس_رونير": "xontrib.xgit.runners.Runner",
    "كسونتريب_كسجيت_رونيرس_رونير_بير_سيسيون_رونير": "xontrib.xgit.runners.RunnerPerSessionRunner",
    "كسونتريب_كسجيت_رونيرس_رونير_بير_سيسيون_رونير_ونينجيكت": "xontrib.xgit.runners.RunnerPerSessionRunner.uninject",
    "كسونتريب_كسجيت_رونيرس_رونير_بير_سيسيون_رونير_ينجيكت": "xontrib.xgit.runners.RunnerPerSessionRunner.inject",
    "كسونتريب_كسجيت_رونيرس_رونير_ونينجيكت": "xontrib.xgit.runners.Runner.uninject",
    "كسونتريب_كسجيت_رونيرس_رونير_ينجيكت": "xontrib.xgit.runners.Runner.inject",
    "كسونتريب_كسجيت_رونيرس_شاريد_سيسيون_رونير": "xontrib.xgit.runners.SharedSessionRunner",
    "كسونتريب_كسجيت_رونيرس_كوماند": "xontrib.xgit.runners.Command",
    "كسونتريب_كسجيت_رونيرس_كوماند_ينجيكت": "xontrib.xgit.runners.Command.inject",
    "كسونتريب_كسجيت_رونيرس_يفينت_رونير": "xontrib.xgit.runners.EventRunner",
    "كسونتريب_كسجيت_رونيرس_يفينت_رونير_ونينجيكت": "xontrib.xgit.runners.EventRunner.uninject",
    "كسونتريب_كسجيت_ريف_أنواع_برانتش": "xontrib.xgit.ref_types.Branch",
    "كسونتريب_كسجيت_ريف_أنواع_برانتش_برانتش_اسم": "xontrib.xgit.ref_types.Branch.branch_name",
    "كسونتريب_كسجيت_ريف_أنواع_تاج": "xontrib.xgit.ref_types.Tag",
    "كسونتريب_كسجيت_ريف_أنواع_تاج_تاج_اسم": "xontrib.xgit.ref_types.Tag.tag_name",
    "كسونتريب_كسجيت_ريف_أنواع_جيت_ريف": "xontrib.xgit.ref_types.GitRef",
    "كسونتريب_كسجيت_ريف_أنواع_ريبلاسيمينت": "xontrib.xgit.ref_types.Replacement",
    "كسونتريب_كسجيت_ريف_أنواع_ريموت_برانتش": "xontrib.xgit.ref_types.RemoteBranch",
    "كسونتريب_كسجيت_ريف_أنواع_ريموت_برانتش_ريموت_برانتش_اسم": "xontrib.xgit.ref_types.RemoteBranch.remote_branch_name",
    "كسونتريب_كسجيت_ريف_أنواع_نوت": "xontrib.xgit.ref_types.Note",
    "كسونتريب_كسجيت_عروض_إلى_جسون_إلى_جسون": "xontrib.xgit.views.to_json.to_json",
    "كسونتريب_كسجيت_عروض_إلى_جسون_جسون_نوع": "xontrib.xgit.views.to_json.json_type",
    "كسونتريب_كسجيت_عروض_إلى_جسون_ريماب_خطأ": "xontrib.xgit.views.to_json.RemapError",
    "كسونتريب_كسجيت_عروض_إلى_جسون_ريماب_يدس": "xontrib.xgit.views.to_json.remap_ids",
    "كسونتريب_كسجيت_عروض_إلى_جسون_فروم_جسون": "xontrib.xgit.views.to_json.from_json",
    "كسونتريب_كسجيت_عروض_إلى_جسون_هل_تسلسل": "xontrib.xgit.views.to_json.is_sequence",
    "كسونتريب_كسجيت_عروض_إلى_جسون_هل_مابينج": "xontrib.xgit.views.to_json.is_mapping",
    "كسونتريب_كسجيت_عروض_تابل_تابل_عرض": "xontrib.xgit.views.table.TableView",
    "كسونتريب_كسجيت_عروض_تابل_كولومن": "xontrib.xgit.views.table.Column",
    "كسونتريب_كسجيت_عروض_تابل_كولومن_ريسيت": "xontrib.xgit.views.table.Column.reset",
    "كسونتريب_كسجيت_عروض_تابل_يكستراكتور_فن_مولتي": "xontrib.xgit.views.table.ExtractorFnMulti",
    "كسونتريب_كسجيت_عروض_جسون_أنواع_أقصى_ديبث_جسون": "xontrib.xgit.views.json_types.MaxDepthJson",
    "كسونتريب_كسجيت_عروض_جسون_أنواع_إلى_جسون_وفيريد": "xontrib.xgit.views.json_types.ToJsonOverride",
    "كسونتريب_كسجيت_عروض_جسون_أنواع_تسلسل_جسون": "xontrib.xgit.views.json_types.SequenceJson",
    "كسونتريب_كسجيت_عروض_جسون_أنواع_جسون_جسون": "xontrib.xgit.views.json_types.JsonJson",
    "كسونتريب_كسجيت_عروض_جسون_أنواع_جسون_ديسكريبير": "xontrib.xgit.views.json_types.JsonDescriber",
    "كسونتريب_كسجيت_عروض_جسون_أنواع_جسون_ديسكريبير_إلى_جسون": "xontrib.xgit.views.json_types.JsonDescriber.to_json",
    "كسونتريب_كسجيت_عروض_جسون_أنواع_جسون_ديسكريبير_فروم_جسون": "xontrib.xgit.views.json_types.JsonDescriber.from_json",
    "كسونتريب_كسجيت_عروض_جسون_أنواع_جسون_ريبريسينتاتيون": "xontrib.xgit.views.json_types.JsonRepresentation",
    "كسونتريب_كسجيت_عروض_جسون_أنواع_جسون_هاندلير": "xontrib.xgit.views.json_types.JsonHandler",
    "كسونتريب_كسجيت_عروض_جسون_أنواع_جسونابل": "xontrib.xgit.views.json_types.Jsonable",
    "كسونتريب_كسجيت_عروض_جسون_أنواع_جسونابل_إلى_جسون": "xontrib.xgit.views.json_types.Jsonable.to_json",
    "كسونتريب_كسجيت_عروض_جسون_أنواع_خطأ_جسون": "xontrib.xgit.views.json_types.ErrorJson",
    "كسونتريب_كسجيت_عروض_جسون_أنواع_خطأ_ميساج_جسون": "xontrib.xgit.views.json_types.ErrorMessageJson",
    "كسونتريب_كسجيت_عروض_جسون_أنواع_سيركولار_ريف_جسون": "xontrib.xgit.views.json_types.CircularRefJson",
    "كسونتريب_كسجيت_عروض_جسون_أنواع_فروم_جسون_وفيريد": "xontrib.xgit.views.json_types.FromJsonOverride",
    "كسونتريب_كسجيت_عروض_جسون_أنواع_كونتينير_جسون": "xontrib.xgit.views.json_types.ContainerJson",
    "كسونتريب_كسجيت_عروض_جسون_أنواع_مابينج_جسون": "xontrib.xgit.views.json_types.MappingJson",
    "كسونتريب_كسجيت_عروض_جسون_أنواع_نوع_جسون": "xontrib.xgit.views.json_types.TypeJson",
    "كسونتريب_كسجيت_عروض_جسون_أنواع_ينستانك_جسون": "xontrib.xgit.views.json_types.InstanceJson",
    "كسونتريب_كسجيت_عروض_عرض_بريتي_فن": "xontrib.xgit.views.view.PrettyFn",
    "كسونتريب_كسجيت_عروض_عرض_ديسبلي_فن": "xontrib.xgit.views.view.DisplayFn",
    "كسونتريب_كسجيت_عروض_عرض_عرض": "xontrib.xgit.views.view.View",
    "كسونتريب_كسجيت_عروض_عرض_عرض_إعداد": "xontrib.xgit.views.view.View.config",
    "كسونتريب_كسجيت_عروض_عرض_عرض_إعداد_2": "xontrib.xgit.views.view.ViewConfig",
    "كسونتريب_كسجيت_عروض_عرض_كونفيرتير_فن": "xontrib.xgit.views.view.ConverterFn",
    "كسونتريب_كسجيت_عروض_مولتيفيو_افتراضي_يكستراكتور": "xontrib.xgit.views.multiview.default_extractor",
    "كسونتريب_كسجيت_عروض_مولتيفيو_بريتي_فن_مولتي": "xontrib.xgit.views.multiview.PrettyFnMulti",
    "كسونتريب_كسجيت_عروض_مولتيفيو_ديسبلي_فن_مولتي": "xontrib.xgit.views.multiview.DisplayFnMulti",
    "كسونتريب_كسجيت_عروض_مولتيفيو_رتّب_فن_مولتي": "xontrib.xgit.views.multiview.SortFnMulti",
    "كسونتريب_كسجيت_عروض_مولتيفيو_صفّي_فن_مولتي": "xontrib.xgit.views.multiview.FilterFnMulti",
    "كسونتريب_كسجيت_عروض_مولتيفيو_كونفيرتير_فن_مولتي": "xontrib.xgit.views.multiview.ConverterFnMulti",
    "كسونتريب_كسجيت_عروض_مولتيفيو_مولتي_عرض": "xontrib.xgit.views.multiview.MultiView",
    "كسونتريب_كسجيت_عروض_مولتيفيو_مولتي_عرض_إعداد": "xontrib.xgit.views.multiview.MultiViewConfig",
    "كسونتريب_كسجيت_عروض_مولتيفيو_يكستراكتور_فن_مولتي": "xontrib.xgit.views.multiview.ExtractorFnMulti",
    "كسونتريب_كسجيت_كونتيكست_أنواع_جيت_ريبوسيتوري": "xontrib.xgit.context_types.GitRepository",
    "كسونتريب_كسجيت_كونتيكست_أنواع_جيت_ريبوسيتوري_أضف_ريفيرينك": "xontrib.xgit.context_types.GitRepository.add_reference",
    "كسونتريب_كسجيت_كونتيكست_أنواع_جيت_ريبوسيتوري_افتح_وركتري": "xontrib.xgit.context_types.GitRepository.open_worktree",
    "كسونتريب_كسجيت_كونتيكست_أنواع_جيت_ريبوسيتوري_جلب_ريف": "xontrib.xgit.context_types.GitRepository.get_ref",
    "كسونتريب_كسجيت_كونتيكست_أنواع_جيت_ريبوسيتوري_جلب_وبجيكت": "xontrib.xgit.context_types.GitRepository.get_object",
    "كسونتريب_كسجيت_كونتيكست_أنواع_جيت_ريبوسيتوري_جلب_وركتري": "xontrib.xgit.context_types.GitRepository.get_worktree",
    "كسونتريب_كسجيت_كونتيكست_أنواع_جيت_كونتيكست": "xontrib.xgit.context_types.GitContext",
    "كسونتريب_كسجيت_كونتيكست_أنواع_جيت_كونتيكست_أضف_ريفيرينك": "xontrib.xgit.context_types.GitContext.add_reference",
    "كسونتريب_كسجيت_كونتيكست_أنواع_جيت_كونتيكست_افتح_ريبوسيتوري": "xontrib.xgit.context_types.GitContext.open_repository",
    "كسونتريب_كسجيت_كونتيكست_أنواع_جيت_كونتيكست_افتح_وركتري": "xontrib.xgit.context_types.GitContext.open_worktree",
    "كسونتريب_كسجيت_كونتيكست_أنواع_جيت_كونتيكست_جلب": "xontrib.xgit.context_types.GitContext.get",
    "كسونتريب_كسجيت_كونتيكست_أنواع_جيت_وركتري": "xontrib.xgit.context_types.GitWorktree",
    "كسونتريب_كسجيت_كونفيرسيون_مجر_ارج_ترانسفورم": "xontrib.xgit.conversion_mgr.ArgTransform",
    "كسونتريب_كسجيت_كونفيرسيون_مجر_كونفيرسيون_ماناجير": "xontrib.xgit.conversion_mgr.ConversionManager",
    "كسونتريب_كسجيت_كونفيرسيون_مجر_كونفيرسيون_ماناجير_كونفيرت": "xontrib.xgit.conversion_mgr.ConversionManager.convert",
    "كسونتريب_كسجيت_كونفيرسيون_مجر_نوع_ترانسفورم": "xontrib.xgit.conversion_mgr.TypeTransform",
    "كسونتريب_كسجيت_مين_كسجيت_فيرسيون": "xontrib.xgit.main.xgit_version",
    "كسونتريب_كسجيت_نوع_الياسيس_310_ت_نوع_من": "xontrib.xgit.type_aliases_310.t_type_of",
    "كسونتريب_كسجيت_وبجيكت_أنواع_جيت_بلوب": "xontrib.xgit.object_types.GitBlob",
    "كسونتريب_كسجيت_وبجيكت_أنواع_جيت_تاج_وبجيكت": "xontrib.xgit.object_types.GitTagObject",
    "كسونتريب_كسجيت_وبجيكت_أنواع_جيت_تري": "xontrib.xgit.object_types.GitTree",
    "كسونتريب_كسجيت_وبجيكت_أنواع_جيت_تري_جلب": "xontrib.xgit.object_types.GitTree.get",
    "كسونتريب_كسجيت_وبجيكت_أنواع_جيت_كوميت": "xontrib.xgit.object_types.GitCommit",
    "كسونتريب_كسجيت_وبجيكت_أنواع_جيت_وبجيكت": "xontrib.xgit.object_types.GitObject",
    "كسونتريب_كسجيت_وبجيكت_أنواع_جيت_وبجيكت_اس": "xontrib.xgit.object_types.GitObject.as_",
    "كسونتريب_كسجيت_وبجيكت_أنواع_جيت_يد": "xontrib.xgit.object_types.GitId",
    "كسونتريب_كسجيت_وتيلس_بر": "xontrib.xgit.utils.pre",
    "كسونتريب_كسجيت_وتيلس_بريبوست": "xontrib.xgit.utils.prepost",
    "كسونتريب_كسجيت_وتيلس_برينت_يف": "xontrib.xgit.utils.print_if",
    "كسونتريب_كسجيت_وتيلس_بوست": "xontrib.xgit.utils.post",
    "كسونتريب_كسجيت_وتيلس_ريلاتيف_إلى_هوم": "xontrib.xgit.utils.relative_to_home",
    "كسونتريب_كسجيت_وتيلس_شورتين_برانتش": "xontrib.xgit.utils.shorten_branch",
    "كسونتريب_كسجيت_وتيلس_مسار_اند_بارينتس": "xontrib.xgit.utils.path_and_parents",
    "كسونتريب_كسجيت_يدينتيتي_ضبط_يدينتيتي_ضبط": "xontrib.xgit.identity_set.IdentitySet",
    "كسونتريب_كسجيت_يدينتيتي_ضبط_يدينتيتي_ضبط_أضف": "xontrib.xgit.identity_set.IdentitySet.add",
    "كسونتريب_كسجيت_يدينتيتي_ضبط_يدينتيتي_ضبط_تجاهل": "xontrib.xgit.identity_set.IdentitySet.discard",
    "كسونتريب_كسجيت_ينتري_أنواع_جيت_ينتري": "xontrib.xgit.entry_types.GitEntry",
    "كسونتريب_كسجيت_ينتري_أنواع_جيت_ينتري_بلوب": "xontrib.xgit.entry_types.GitEntryBlob",
    "كسونتريب_كسجيت_ينتري_أنواع_جيت_ينتري_تري": "xontrib.xgit.entry_types.GitEntryTree",
    "كسونتريب_كسجيت_ينتري_أنواع_جيت_ينتري_كوميت": "xontrib.xgit.entry_types.GitEntryCommit",
    "كسونتريب_كسجيت_ينفوكير_أساس_سيسيون_ينفوكير": "xontrib.xgit.invoker.BaseSessionInvoker",
    "كسونتريب_كسجيت_ينفوكير_أساس_سيسيون_ينفوكير_إنشاء_رونير": "xontrib.xgit.invoker.BaseSessionInvoker.create_runner",
    "كسونتريب_كسجيت_ينفوكير_ارج_قسّم": "xontrib.xgit.invoker.ArgSplit",
    "كسونتريب_كسجيت_ينفوكير_ارجومينت_خطأ": "xontrib.xgit.invoker.ArgumentError",
    "كسونتريب_كسجيت_ينفوكير_بريفيكس_كوماند_ينفوكير": "xontrib.xgit.invoker.PrefixCommandInvoker",
    "كسونتريب_كسجيت_ينفوكير_بريفيكس_كوماند_ينفوكير_أضف_سوبكوماند": "xontrib.xgit.invoker.PrefixCommandInvoker.add_subcommand",
    "كسونتريب_كسجيت_ينفوكير_بريفيكس_كوماند_ينفوكير_إنشاء_رونير": "xontrib.xgit.invoker.PrefixCommandInvoker.create_runner",
    "كسونتريب_كسجيت_ينفوكير_رونير_بير_سيسيون_ينفوكير": "xontrib.xgit.invoker.RunnerPerSessionInvoker",
    "كسونتريب_كسجيت_ينفوكير_رونير_بير_سيسيون_ينفوكير_ينجيكت": "xontrib.xgit.invoker.RunnerPerSessionInvoker.inject",
    "كسونتريب_كسجيت_ينفوكير_شاريد_سيسيون_ينفوكير": "xontrib.xgit.invoker.SharedSessionInvoker",
    "كسونتريب_كسجيت_ينفوكير_شاريد_سيسيون_ينفوكير_إنشاء_رونير": "xontrib.xgit.invoker.SharedSessionInvoker.create_runner",
    "كسونتريب_كسجيت_ينفوكير_كوماند_ينفوكير": "xontrib.xgit.invoker.CommandInvoker",
    "كسونتريب_كسجيت_ينفوكير_كوماند_ينفوكير_إنشاء_رونير": "xontrib.xgit.invoker.CommandInvoker.create_runner",
    "كسونتريب_كسجيت_ينفوكير_كوماند_ينفوكير_يكستراكت_كيوردس": "xontrib.xgit.invoker.CommandInvoker.extract_keywords",
    "كسونتريب_كسجيت_ينفوكير_يفينت_ينفوكير": "xontrib.xgit.invoker.EventInvoker",
    "كسونتريب_كسجيت_ينفوكير_يفينت_ينفوكير_إنشاء_رونير": "xontrib.xgit.invoker.EventInvoker.create_runner",
    "كسونتريب_كسجيت_ينفوكير_ينفوكير": "xontrib.xgit.invoker.Invoker",
}

XONTRIB_XGIT_CONSTS = {
    "كسونتريب_كسجيت_بيرسون_TYPE_تشيكينج": "xontrib.xgit.person.TYPE_CHECKING",
    "كسونتريب_كسجيت_جيت_كمد_PIPE": "xontrib.xgit.git_cmd.PIPE",
    "كسونتريب_كسجيت_جيت_كمد_TYPE_تشيكينج": "xontrib.xgit.git_cmd.TYPE_CHECKING",
    "كسونتريب_كسجيت_رونيرس_TYPE_تشيكينج": "xontrib.xgit.runners.TYPE_CHECKING",
    "كسونتريب_كسجيت_ريف_أنواع_TYPE_تشيكينج": "xontrib.xgit.ref_types.TYPE_CHECKING",
    "كسونتريب_كسجيت_عروض_جسون_أنواع_TYPE_تشيكينج": "xontrib.xgit.views.json_types.TYPE_CHECKING",
    "كسونتريب_كسجيت_كونتيكست_أنواع_TYPE_تشيكينج": "xontrib.xgit.context_types.TYPE_CHECKING",
    "كسونتريب_كسجيت_ينتري_أنواع_TYPE_تشيكينج": "xontrib.xgit.entry_types.TYPE_CHECKING",
}

IMPORT_MODULES = ['xontrib', 'xontrib.xgit.context_types', 'xontrib.xgit.conversion_mgr', 'xontrib.xgit.decorators', 'xontrib.xgit.entry_types', 'xontrib.xgit.git_cmd', 'xontrib.xgit.git_path', 'xontrib.xgit.identity_set', 'xontrib.xgit.invoker', 'xontrib.xgit.main', 'xontrib.xgit.object_types', 'xontrib.xgit.person', 'xontrib.xgit.ref_types', 'xontrib.xgit.runners', 'xontrib.xgit.type_aliases_310', 'xontrib.xgit.types', 'xontrib.xgit.utils', 'xontrib.xgit.views.json_types', 'xontrib.xgit.views.multiview', 'xontrib.xgit.views.table', 'xontrib.xgit.views.to_json', 'xontrib.xgit.views.view']
IMPORT_CHECK = r"(?<![\w.])(?:xontrib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

XONTRIB_XGIT_HELP = [
    "# xontrib_xgit - مكتبة xontrib للغة APL",
]

_XONTRIB_XGIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _xontrib_xgit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in XONTRIB_XGIT_CONSTS:
        return XONTRIB_XGIT_CONSTS[word]
    if word in XONTRIB_XGIT_FUNCS:
        return XONTRIB_XGIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def XONTRIB_XGIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _XONTRIB_XGIT_TOKEN.sub(_xontrib_xgit_replace, text)
