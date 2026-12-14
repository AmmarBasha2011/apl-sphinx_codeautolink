"""مولّد تلقائياً — مكتبة sphinx_codeautolink لـ APL.

مكتبة sphinx_codeautolink للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sphinx_codeautolink، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPHINX_CODEAUTOLINK_FUNCS = {
    "سفينكس_كوديوتولينك_بارس_اسم": "sphinx_codeautolink.parse.Name",
    "سفينكس_كوديوتولينك_بارس_اسم_بريك": "sphinx_codeautolink.parse.NameBreak",
    "سفينكس_كوديوتولينك_بارس_اسيجنمينت": "sphinx_codeautolink.parse.Assignment",
    "سفينكس_كوديوتولينك_بارس_اكسيس": "sphinx_codeautolink.parse.Access",
    "سفينكس_كوديوتولينك_بارس_اكسيس_إلى_اسم": "sphinx_codeautolink.parse.Access.to_name",
    "سفينكس_كوديوتولينك_بارس_بارس_ناميس": "sphinx_codeautolink.parse.parse_names",
    "سفينكس_كوديوتولينك_بارس_بيندينج_اكسيس": "sphinx_codeautolink.parse.PendingAccess",
    "سفينكس_كوديوتولينك_بارس_كومبونينت": "sphinx_codeautolink.parse.Component",
    "سفينكس_كوديوتولينك_بارس_كومبونينت_فروم_است": "sphinx_codeautolink.parse.Component.from_ast",
    "سفينكس_كوديوتولينك_بارس_لينك_كونتيكست": "sphinx_codeautolink.parse.LinkContext",
    "سفينكس_كوديوتولينك_بارس_لينينوس": "sphinx_codeautolink.parse.linenos",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور": "sphinx_codeautolink.parse.ImportTrackerVisitor",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_إنشاء_سيمبل_اكسيس": "sphinx_codeautolink.parse.ImportTrackerVisitor.create_simple_access",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_اسيجن_اسم": "sphinx_codeautolink.parse.ImportTrackerVisitor.assign_name",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_بيند_تكرار_تارجيت": "sphinx_codeautolink.parse.ImportTrackerVisitor.bind_iter_target",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_ريسولف_اسيجنمينت": "sphinx_codeautolink.parse.ImportTrackerVisitor.resolve_assignment",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_ريسولف_بيندينج_اكسيس": "sphinx_codeautolink.parse.ImportTrackerVisitor.resolve_pending_access",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_ريسولف_سينجل_اسيجن_تارجيت": "sphinx_codeautolink.parse.ImportTrackerVisitor.resolve_single_assign_target",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_ساف_اكسيسيد_ناميس": "sphinx_codeautolink.parse.ImportTrackerVisitor.save_accessed_names",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت": "sphinx_codeautolink.parse.ImportTrackerVisitor.visit",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_اتريبوت": "sphinx_codeautolink.parse.ImportTrackerVisitor.visit_Attribute",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_ارج": "sphinx_codeautolink.parse.ImportTrackerVisitor.visit_arg",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_استدعاء": "sphinx_codeautolink.parse.ImportTrackerVisitor.visit_Call",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_اسم": "sphinx_codeautolink.parse.ImportTrackerVisitor.visit_Name",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_اسيجن": "sphinx_codeautolink.parse.ImportTrackerVisitor.visit_Assign",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_اسينك_فور": "sphinx_codeautolink.parse.ImportTrackerVisitor.visit_AsyncFor",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_اسينك_فونكتيون_ديف": "sphinx_codeautolink.parse.ImportTrackerVisitor.visit_AsyncFunctionDef",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_ان_اسيجن": "sphinx_codeautolink.parse.ImportTrackerVisitor.visit_AnnAssign",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_اوج_اسيجن": "sphinx_codeautolink.parse.ImportTrackerVisitor.visit_AugAssign",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_جلوبال": "sphinx_codeautolink.parse.ImportTrackerVisitor.visit_Global",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_جينيراتور_يكسب": "sphinx_codeautolink.parse.ImportTrackerVisitor.visit_GeneratorExp",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_جينيريك_كومب": "sphinx_codeautolink.parse.ImportTrackerVisitor.visit_generic_comp",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_صف": "sphinx_codeautolink.parse.ImportTrackerVisitor.visit_Tuple",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_ضبط_كومب": "sphinx_codeautolink.parse.ImportTrackerVisitor.visit_SetComp",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_طابق_اس": "sphinx_codeautolink.parse.ImportTrackerVisitor.visit_MatchAs",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_طابق_كلاس": "sphinx_codeautolink.parse.ImportTrackerVisitor.visit_MatchClass",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_فور": "sphinx_codeautolink.parse.ImportTrackerVisitor.visit_For",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_فونكتيون_ديف": "sphinx_codeautolink.parse.ImportTrackerVisitor.visit_FunctionDef",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_قائمة_كومب": "sphinx_codeautolink.parse.ImportTrackerVisitor.visit_ListComp",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_قاموس_كومب": "sphinx_codeautolink.parse.ImportTrackerVisitor.visit_DictComp",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_كلاس_ديف": "sphinx_codeautolink.parse.ImportTrackerVisitor.visit_ClassDef",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_كومبريهينسيون": "sphinx_codeautolink.parse.ImportTrackerVisitor.visit_comprehension",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_لامبدا": "sphinx_codeautolink.parse.ImportTrackerVisitor.visit_Lambda",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_ناميد_يكسبر": "sphinx_codeautolink.parse.ImportTrackerVisitor.visit_NamedExpr",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_نوع_الياس": "sphinx_codeautolink.parse.ImportTrackerVisitor.visit_TypeAlias",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_نوع_بارامس": "sphinx_codeautolink.parse.ImportTrackerVisitor.visit_type_params",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_نونلوكال": "sphinx_codeautolink.parse.ImportTrackerVisitor.visit_Nonlocal",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_يمبورت": "sphinx_codeautolink.parse.ImportTrackerVisitor.visit_Import",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_يمبورت_فروم": "sphinx_codeautolink.parse.ImportTrackerVisitor.visit_ImportFrom",
    "سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_وفيروريت_اسم": "sphinx_codeautolink.parse.ImportTrackerVisitor.overwrite_name",
    "سفينكس_كوديوتولينك_سيتوب": "sphinx_codeautolink.setup",
    "سفينكس_كوديوتولينك_يكستينسيون_باكريف_ديبارت_ديتيلس": "sphinx_codeautolink.extension.backref.depart_details",
    "سفينكس_كوديوتولينك_يكستينسيون_باكريف_ديبارت_سوماري": "sphinx_codeautolink.extension.backref.depart_summary",
    "سفينكس_كوديوتولينك_يكستينسيون_باكريف_ديتيلس_نود": "sphinx_codeautolink.extension.backref.DetailsNode",
    "سفينكس_كوديوتولينك_يكستينسيون_باكريف_ديتيلس_نود_انسخ": "sphinx_codeautolink.extension.backref.DetailsNode.copy",
    "سفينكس_كوديوتولينك_يكستينسيون_باكريف_سوماري_نود": "sphinx_codeautolink.extension.backref.SummaryNode",
    "سفينكس_كوديوتولينك_يكستينسيون_باكريف_سوماري_نود_انسخ": "sphinx_codeautolink.extension.backref.SummaryNode.copy",
    "سفينكس_كوديوتولينك_يكستينسيون_باكريف_فيسيت_ديتيلس": "sphinx_codeautolink.extension.backref.visit_details",
    "سفينكس_كوديوتولينك_يكستينسيون_باكريف_فيسيت_سوماري": "sphinx_codeautolink.extension.backref.visit_summary",
    "سفينكس_كوديوتولينك_يكستينسيون_باكريف_كود_ريفس_فيسيتور": "sphinx_codeautolink.extension.backref.CodeRefsVisitor",
    "سفينكس_كوديوتولينك_يكستينسيون_باكريف_كود_ريفس_فيسيتور_ونكنون_ديبارتور": "sphinx_codeautolink.extension.backref.CodeRefsVisitor.unknown_departure",
    "سفينكس_كوديوتولينك_يكستينسيون_باكريف_كود_ريفس_فيسيتور_ونكنون_فيسيت": "sphinx_codeautolink.extension.backref.CodeRefsVisitor.unknown_visit",
    "سفينكس_كوديوتولينك_يكستينسيون_باكريف_كود_يكسامبل": "sphinx_codeautolink.extension.backref.CodeExample",
    "سفينكس_كوديوتولينك_يكستينسيون_بدّل_ينفينتوري": "sphinx_codeautolink.extension.transpose_inventory",
    "سفينكس_كوديوتولينك_يكستينسيون_برينت_يكسيبتيونس": "sphinx_codeautolink.extension.print_exceptions",
    "سفينكس_كوديوتولينك_يكستينسيون_بلوك_ساورك_ترانسفورم": "sphinx_codeautolink.extension.block.SourceTransform",
    "سفينكس_كوديوتولينك_يكستينسيون_بلوك_فورمات_تيتل": "sphinx_codeautolink.extension.block.format_title",
    "سفينكس_كوديوتولينك_يكستينسيون_بلوك_كلين_بيكون": "sphinx_codeautolink.extension.block.clean_pycon",
    "سفينكس_كوديوتولينك_يكستينسيون_بلوك_كلين_يبيثون": "sphinx_codeautolink.extension.block.clean_ipython",
    "سفينكس_كوديوتولينك_يكستينسيون_بلوك_كود_بلوك_اناليسير": "sphinx_codeautolink.extension.block.CodeBlockAnalyser",
    "سفينكس_كوديوتولينك_يكستينسيون_بلوك_كود_بلوك_اناليسير_بارس_ساورك": "sphinx_codeautolink.extension.block.CodeBlockAnalyser.parse_source",
    "سفينكس_كوديوتولينك_يكستينسيون_بلوك_كود_بلوك_اناليسير_ديبارت_سيكتيون": "sphinx_codeautolink.extension.block.CodeBlockAnalyser.depart_section",
    "سفينكس_كوديوتولينك_يكستينسيون_بلوك_كود_بلوك_اناليسير_فيسيت_تيتل": "sphinx_codeautolink.extension.block.CodeBlockAnalyser.visit_title",
    "سفينكس_كوديوتولينك_يكستينسيون_بلوك_كود_بلوك_اناليسير_فيسيت_دوكتيست_بلوك": "sphinx_codeautolink.extension.block.CodeBlockAnalyser.visit_doctest_block",
    "سفينكس_كوديوتولينك_يكستينسيون_بلوك_كود_بلوك_اناليسير_فيسيت_سيكتيون": "sphinx_codeautolink.extension.block.CodeBlockAnalyser.visit_section",
    "سفينكس_كوديوتولينك_يكستينسيون_بلوك_كود_بلوك_اناليسير_فيسيت_كومينت": "sphinx_codeautolink.extension.block.CodeBlockAnalyser.visit_comment",
    "سفينكس_كوديوتولينك_يكستينسيون_بلوك_كود_بلوك_اناليسير_فيسيت_ليتيرال_بلوك": "sphinx_codeautolink.extension.block.CodeBlockAnalyser.visit_literal_block",
    "سفينكس_كوديوتولينك_يكستينسيون_بلوك_كود_بلوك_اناليسير_فيسيت_هيغليغتلانج": "sphinx_codeautolink.extension.block.CodeBlockAnalyser.visit_highlightlang",
    "سفينكس_كوديوتولينك_يكستينسيون_بلوك_كود_بلوك_اناليسير_ونكنون_ديبارتور": "sphinx_codeautolink.extension.block.CodeBlockAnalyser.unknown_departure",
    "سفينكس_كوديوتولينك_يكستينسيون_بلوك_كود_بلوك_اناليسير_ونكنون_فيسيت": "sphinx_codeautolink.extension.block.CodeBlockAnalyser.unknown_visit",
    "سفينكس_كوديوتولينك_يكستينسيون_بلوك_كونستروكت_اسم_باتيرن": "sphinx_codeautolink.extension.block.construct_name_pattern",
    "سفينكس_كوديوتولينك_يكستينسيون_بلوك_لينك_هتمل": "sphinx_codeautolink.extension.block.link_html",
    "سفينكس_كوديوتولينك_يكستينسيون_دوكومينتيد_وبجيكت": "sphinx_codeautolink.extension.DocumentedObject",
    "سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_احذف_يكستينسيون_فيسيتور": "sphinx_codeautolink.extension.directive.RemoveExtensionVisitor",
    "سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_احذف_يكستينسيون_فيسيتور_ونكنون_ديبارتور": "sphinx_codeautolink.extension.directive.RemoveExtensionVisitor.unknown_departure",
    "سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_احذف_يكستينسيون_فيسيتور_ونكنون_فيسيت": "sphinx_codeautolink.extension.directive.RemoveExtensionVisitor.unknown_visit",
    "سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_بريفاك": "sphinx_codeautolink.extension.directive.Preface",
    "سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_بريفاك_شغّل": "sphinx_codeautolink.extension.directive.Preface.run",
    "سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_بريفاك_ماركير": "sphinx_codeautolink.extension.directive.PrefaceMarker",
    "سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_بريفاك_ماركير_انسخ": "sphinx_codeautolink.extension.directive.PrefaceMarker.copy",
    "سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_ديفيريد_يكسامبليس": "sphinx_codeautolink.extension.directive.DeferredExamples",
    "سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_ديفيريد_يكسامبليس_انسخ": "sphinx_codeautolink.extension.directive.DeferredExamples.copy",
    "سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_سكيب": "sphinx_codeautolink.extension.directive.Skip",
    "سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_سكيب_شغّل": "sphinx_codeautolink.extension.directive.Skip.run",
    "سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_سكيب_ماركير": "sphinx_codeautolink.extension.directive.SkipMarker",
    "سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_سكيب_ماركير_انسخ": "sphinx_codeautolink.extension.directive.SkipMarker.copy",
    "سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_كونكات": "sphinx_codeautolink.extension.directive.Concat",
    "سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_كونكات_شغّل": "sphinx_codeautolink.extension.directive.Concat.run",
    "سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_كونكات_ماركير": "sphinx_codeautolink.extension.directive.ConcatMarker",
    "سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_كونكات_ماركير_انسخ": "sphinx_codeautolink.extension.directive.ConcatMarker.copy",
    "سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_يكسامبليس": "sphinx_codeautolink.extension.directive.Examples",
    "سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_يكسامبليس_شغّل": "sphinx_codeautolink.extension.directive.Examples.run",
    "سفينكس_كوديوتولينك_يكستينسيون_ذاكرة_مؤقتة_بيانات_ذاكرة_مؤقتة": "sphinx_codeautolink.extension.cache.DataCache",
    "سفينكس_كوديوتولينك_يكستينسيون_ذاكرة_مؤقتة_بيانات_ذاكرة_مؤقتة_اقرأ": "sphinx_codeautolink.extension.cache.DataCache.read",
    "سفينكس_كوديوتولينك_يكستينسيون_ذاكرة_مؤقتة_بيانات_ذاكرة_مؤقتة_اكتب": "sphinx_codeautolink.extension.cache.DataCache.write",
    "سفينكس_كوديوتولينك_يكستينسيون_ريسولف_استدعاء_قيمة": "sphinx_codeautolink.extension.resolve.call_value",
    "سفينكس_كوديوتولينك_يكستينسيون_ريسولف_بوبولات_نوع_تشيكينج": "sphinx_codeautolink.extension.resolve.populate_type_checking",
    "سفينكس_كوديوتولينك_يكستينسيون_ريسولف_تكرار_قيمة": "sphinx_codeautolink.extension.resolve.iter_value",
    "سفينكس_كوديوتولينك_يكستينسيون_ريسولف_جلب_اسم_فور_ديبوجينج": "sphinx_codeautolink.extension.resolve.get_name_for_debugging",
    "سفينكس_كوديوتولينك_يكستينسيون_ريسولف_جلب_ريتورن_انوتاتيون": "sphinx_codeautolink.extension.resolve.get_return_annotation",
    "سفينكس_كوديوتولينك_يكستينسيون_ريسولف_ريسولف_لوكاتيون": "sphinx_codeautolink.extension.resolve.resolve_location",
    "سفينكس_كوديوتولينك_يكستينسيون_ريسولف_ستريب_وبتيونال": "sphinx_codeautolink.extension.resolve.strip_optional",
    "سفينكس_كوديوتولينك_يكستينسيون_ريسولف_فولي_كواليفيد_اسم": "sphinx_codeautolink.extension.resolve.fully_qualified_name",
    "سفينكس_كوديوتولينك_يكستينسيون_ريسولف_كاولد_نوت_ريسولف": "sphinx_codeautolink.extension.resolve.CouldNotResolve",
    "سفينكس_كوديوتولينك_يكستينسيون_ريسولف_كورسور": "sphinx_codeautolink.extension.resolve.Cursor",
    "سفينكس_كوديوتولينك_يكستينسيون_ريسولف_كوليكت_نوع_تشيكينج_الياسيس": "sphinx_codeautolink.extension.resolve.collect_type_checking_aliases",
    "سفينكس_كوديوتولينك_يكستينسيون_ريسولف_لوكات_نوع": "sphinx_codeautolink.extension.resolve.locate_type",
    "سفينكس_كوديوتولينك_يكستينسيون_ريسولف_ماك_كورسور": "sphinx_codeautolink.extension.resolve.make_cursor",
    "سفينكس_كوديوتولينك_يكستينسيون_ريسولف_هل_نوع_تشيكينج_تيست": "sphinx_codeautolink.extension.resolve.is_type_checking_test",
    "سفينكس_كوديوتولينك_يكستينسيون_ريسولف_وريجين_نوع": "sphinx_codeautolink.extension.resolve.origin_type",
    "سفينكس_كوديوتولينك_يكستينسيون_ريسولف_ونوراب_يتيرابل": "sphinx_codeautolink.extension.resolve.unwrap_iterable",
    "سفينكس_كوديوتولينك_يكستينسيون_سفينكس_كود_اوتو_لينك": "sphinx_codeautolink.extension.SphinxCodeAutoLink",
    "سفينكس_كوديوتولينك_يكستينسيون_سفينكس_كود_اوتو_لينك_إنشاء_ريفيرينسيس": "sphinx_codeautolink.extension.SphinxCodeAutoLink.create_references",
    "سفينكس_كوديوتولينك_يكستينسيون_سفينكس_كود_اوتو_لينك_ابلي_لينكس": "sphinx_codeautolink.extension.SphinxCodeAutoLink.apply_links",
    "سفينكس_كوديوتولينك_يكستينسيون_سفينكس_كود_اوتو_لينك_اكتب_ذاكرة_مؤقتة": "sphinx_codeautolink.extension.SphinxCodeAutoLink.write_cache",
    "سفينكس_كوديوتولينك_يكستينسيون_سفينكس_كود_اوتو_لينك_اوتودوك_بروسيس_دوكسترينج": "sphinx_codeautolink.extension.SphinxCodeAutoLink.autodoc_process_docstring",
    "سفينكس_كوديوتولينك_يكستينسيون_سفينكس_كود_اوتو_لينك_بارس_بلوكس": "sphinx_codeautolink.extension.SphinxCodeAutoLink.parse_blocks",
    "سفينكس_كوديوتولينك_يكستينسيون_سفينكس_كود_اوتو_لينك_بورج_دوك_فروم_ينفيرونمينت": "sphinx_codeautolink.extension.SphinxCodeAutoLink.purge_doc_from_environment",
    "سفينكس_كوديوتولينك_يكستينسيون_سفينكس_كود_اوتو_لينك_بويلد_ينيتيد": "sphinx_codeautolink.extension.SphinxCodeAutoLink.build_inited",
    "سفينكس_كوديوتولينك_يكستينسيون_سفينكس_كود_اوتو_لينك_جينيرات_باكريف_تابليس": "sphinx_codeautolink.extension.SphinxCodeAutoLink.generate_backref_tables",
    "سفينكس_كوديوتولينك_يكستينسيون_سفينكس_كود_اوتو_لينك_صفّي_اند_ريسولف": "sphinx_codeautolink.extension.SphinxCodeAutoLink.filter_and_resolve",
    "سفينكس_كوديوتولينك_يكستينسيون_سفينكس_كود_اوتو_لينك_ماك_ينفينتوري": "sphinx_codeautolink.extension.SphinxCodeAutoLink.make_inventory",
    "سفينكس_كوديوتولينك_يكستينسيون_سفينكس_كود_اوتو_لينك_ميرج_ينفيرونمينتس": "sphinx_codeautolink.extension.SphinxCodeAutoLink.merge_environments",
}

SPHINX_CODEAUTOLINK_CONSTS = {
    "سفينكس_كوديوتولينك_بارس_HAS_MATCH": "sphinx_codeautolink.parse.HAS_MATCH",
    "سفينكس_كوديوتولينك_ميساج_كاتالوج_NAME": "sphinx_codeautolink.MESSAGE_CATALOG_NAME",
    "سفينكس_كوديوتولينك_يكستينسيون_ترجمة_ميساج_كاتالوج_NAME": "sphinx_codeautolink.extension.translation.MESSAGE_CATALOG_NAME",
}

IMPORT_MODULES = ['sphinx_codeautolink', 'sphinx_codeautolink.extension', 'sphinx_codeautolink.extension.backref', 'sphinx_codeautolink.extension.block', 'sphinx_codeautolink.extension.cache', 'sphinx_codeautolink.extension.directive', 'sphinx_codeautolink.extension.resolve', 'sphinx_codeautolink.extension.translation', 'sphinx_codeautolink.parse']
IMPORT_CHECK = r"(?<![\w.])(?:sphinx_codeautolink)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPHINX_CODEAUTOLINK_HELP = [
    "# sphinx_codeautolink - مكتبة sphinx_codeautolink للغة APL",
]

_SPHINX_CODEAUTOLINK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sphinx_codeautolink_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPHINX_CODEAUTOLINK_CONSTS:
        return SPHINX_CODEAUTOLINK_CONSTS[word]
    if word in SPHINX_CODEAUTOLINK_FUNCS:
        return SPHINX_CODEAUTOLINK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPHINX_CODEAUTOLINK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPHINX_CODEAUTOLINK_TOKEN.sub(_sphinx_codeautolink_replace, text)
