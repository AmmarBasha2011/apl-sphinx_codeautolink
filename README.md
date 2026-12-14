# مكتبة sphinx_codeautolink للغة APL

مكتبة sphinx_codeautolink للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sphinx_codeautolink`.

## التثبيت

```
عمار مكتبة تحميل sphinx_codeautolink
```

أو من داخل مشروعك:

```apl
استورد sphinx_codeautolink
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sphinx_codeautolink`، فلازم تكون متسطبة:

```
pip install sphinx-codeautolink
```

## الكلمات اللي بتضيفها

**136 عنصراً عربياً** (الدوال: 133، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سفينكس_كوديوتولينك_بارس_اسم` | `sphinx_codeautolink.parse.Name` | دالة |
| `سفينكس_كوديوتولينك_بارس_اسم_بريك` | `sphinx_codeautolink.parse.NameBreak` | دالة |
| `سفينكس_كوديوتولينك_بارس_اسيجنمينت` | `sphinx_codeautolink.parse.Assignment` | دالة |
| `سفينكس_كوديوتولينك_بارس_اكسيس` | `sphinx_codeautolink.parse.Access` | دالة |
| `سفينكس_كوديوتولينك_بارس_اكسيس_إلى_اسم` | `sphinx_codeautolink.parse.Access.to_name` | دالة |
| `سفينكس_كوديوتولينك_بارس_بارس_ناميس` | `sphinx_codeautolink.parse.parse_names` | دالة |
| `سفينكس_كوديوتولينك_بارس_بيندينج_اكسيس` | `sphinx_codeautolink.parse.PendingAccess` | دالة |
| `سفينكس_كوديوتولينك_بارس_كومبونينت` | `sphinx_codeautolink.parse.Component` | دالة |
| `سفينكس_كوديوتولينك_بارس_كومبونينت_فروم_است` | `sphinx_codeautolink.parse.Component.from_ast` | دالة |
| `سفينكس_كوديوتولينك_بارس_لينك_كونتيكست` | `sphinx_codeautolink.parse.LinkContext` | دالة |
| `سفينكس_كوديوتولينك_بارس_لينينوس` | `sphinx_codeautolink.parse.linenos` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور` | `sphinx_codeautolink.parse.ImportTrackerVisitor` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_إنشاء_سيمبل_اكسيس` | `sphinx_codeautolink.parse.ImportTrackerVisitor.create_simple_access` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_اسيجن_اسم` | `sphinx_codeautolink.parse.ImportTrackerVisitor.assign_name` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_بيند_تكرار_تارجيت` | `sphinx_codeautolink.parse.ImportTrackerVisitor.bind_iter_target` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_ريسولف_اسيجنمينت` | `sphinx_codeautolink.parse.ImportTrackerVisitor.resolve_assignment` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_ريسولف_بيندينج_اكسيس` | `sphinx_codeautolink.parse.ImportTrackerVisitor.resolve_pending_access` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_ريسولف_سينجل_اسيجن_تارجيت` | `sphinx_codeautolink.parse.ImportTrackerVisitor.resolve_single_assign_target` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_ساف_اكسيسيد_ناميس` | `sphinx_codeautolink.parse.ImportTrackerVisitor.save_accessed_names` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت` | `sphinx_codeautolink.parse.ImportTrackerVisitor.visit` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_اتريبوت` | `sphinx_codeautolink.parse.ImportTrackerVisitor.visit_Attribute` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_ارج` | `sphinx_codeautolink.parse.ImportTrackerVisitor.visit_arg` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_استدعاء` | `sphinx_codeautolink.parse.ImportTrackerVisitor.visit_Call` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_اسم` | `sphinx_codeautolink.parse.ImportTrackerVisitor.visit_Name` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_اسيجن` | `sphinx_codeautolink.parse.ImportTrackerVisitor.visit_Assign` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_اسينك_فور` | `sphinx_codeautolink.parse.ImportTrackerVisitor.visit_AsyncFor` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_اسينك_فونكتيون_ديف` | `sphinx_codeautolink.parse.ImportTrackerVisitor.visit_AsyncFunctionDef` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_ان_اسيجن` | `sphinx_codeautolink.parse.ImportTrackerVisitor.visit_AnnAssign` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_اوج_اسيجن` | `sphinx_codeautolink.parse.ImportTrackerVisitor.visit_AugAssign` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_جلوبال` | `sphinx_codeautolink.parse.ImportTrackerVisitor.visit_Global` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_جينيراتور_يكسب` | `sphinx_codeautolink.parse.ImportTrackerVisitor.visit_GeneratorExp` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_جينيريك_كومب` | `sphinx_codeautolink.parse.ImportTrackerVisitor.visit_generic_comp` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_صف` | `sphinx_codeautolink.parse.ImportTrackerVisitor.visit_Tuple` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_ضبط_كومب` | `sphinx_codeautolink.parse.ImportTrackerVisitor.visit_SetComp` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_طابق_اس` | `sphinx_codeautolink.parse.ImportTrackerVisitor.visit_MatchAs` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_طابق_كلاس` | `sphinx_codeautolink.parse.ImportTrackerVisitor.visit_MatchClass` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_فور` | `sphinx_codeautolink.parse.ImportTrackerVisitor.visit_For` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_فونكتيون_ديف` | `sphinx_codeautolink.parse.ImportTrackerVisitor.visit_FunctionDef` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_قائمة_كومب` | `sphinx_codeautolink.parse.ImportTrackerVisitor.visit_ListComp` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_قاموس_كومب` | `sphinx_codeautolink.parse.ImportTrackerVisitor.visit_DictComp` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_كلاس_ديف` | `sphinx_codeautolink.parse.ImportTrackerVisitor.visit_ClassDef` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_كومبريهينسيون` | `sphinx_codeautolink.parse.ImportTrackerVisitor.visit_comprehension` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_لامبدا` | `sphinx_codeautolink.parse.ImportTrackerVisitor.visit_Lambda` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_ناميد_يكسبر` | `sphinx_codeautolink.parse.ImportTrackerVisitor.visit_NamedExpr` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_نوع_الياس` | `sphinx_codeautolink.parse.ImportTrackerVisitor.visit_TypeAlias` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_نوع_بارامس` | `sphinx_codeautolink.parse.ImportTrackerVisitor.visit_type_params` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_نونلوكال` | `sphinx_codeautolink.parse.ImportTrackerVisitor.visit_Nonlocal` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_يمبورت` | `sphinx_codeautolink.parse.ImportTrackerVisitor.visit_Import` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_فيسيت_يمبورت_فروم` | `sphinx_codeautolink.parse.ImportTrackerVisitor.visit_ImportFrom` | دالة |
| `سفينكس_كوديوتولينك_بارس_يمبورت_تراكير_فيسيتور_وفيروريت_اسم` | `sphinx_codeautolink.parse.ImportTrackerVisitor.overwrite_name` | دالة |
| `سفينكس_كوديوتولينك_سيتوب` | `sphinx_codeautolink.setup` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_باكريف_ديبارت_ديتيلس` | `sphinx_codeautolink.extension.backref.depart_details` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_باكريف_ديبارت_سوماري` | `sphinx_codeautolink.extension.backref.depart_summary` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_باكريف_ديتيلس_نود` | `sphinx_codeautolink.extension.backref.DetailsNode` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_باكريف_ديتيلس_نود_انسخ` | `sphinx_codeautolink.extension.backref.DetailsNode.copy` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_باكريف_سوماري_نود` | `sphinx_codeautolink.extension.backref.SummaryNode` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_باكريف_سوماري_نود_انسخ` | `sphinx_codeautolink.extension.backref.SummaryNode.copy` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_باكريف_فيسيت_ديتيلس` | `sphinx_codeautolink.extension.backref.visit_details` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_باكريف_فيسيت_سوماري` | `sphinx_codeautolink.extension.backref.visit_summary` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_باكريف_كود_ريفس_فيسيتور` | `sphinx_codeautolink.extension.backref.CodeRefsVisitor` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_باكريف_كود_ريفس_فيسيتور_ونكنون_ديبارتور` | `sphinx_codeautolink.extension.backref.CodeRefsVisitor.unknown_departure` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_باكريف_كود_ريفس_فيسيتور_ونكنون_فيسيت` | `sphinx_codeautolink.extension.backref.CodeRefsVisitor.unknown_visit` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_باكريف_كود_يكسامبل` | `sphinx_codeautolink.extension.backref.CodeExample` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_بدّل_ينفينتوري` | `sphinx_codeautolink.extension.transpose_inventory` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_برينت_يكسيبتيونس` | `sphinx_codeautolink.extension.print_exceptions` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_بلوك_ساورك_ترانسفورم` | `sphinx_codeautolink.extension.block.SourceTransform` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_بلوك_فورمات_تيتل` | `sphinx_codeautolink.extension.block.format_title` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_بلوك_كلين_بيكون` | `sphinx_codeautolink.extension.block.clean_pycon` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_بلوك_كلين_يبيثون` | `sphinx_codeautolink.extension.block.clean_ipython` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_بلوك_كود_بلوك_اناليسير` | `sphinx_codeautolink.extension.block.CodeBlockAnalyser` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_بلوك_كود_بلوك_اناليسير_بارس_ساورك` | `sphinx_codeautolink.extension.block.CodeBlockAnalyser.parse_source` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_بلوك_كود_بلوك_اناليسير_ديبارت_سيكتيون` | `sphinx_codeautolink.extension.block.CodeBlockAnalyser.depart_section` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_بلوك_كود_بلوك_اناليسير_فيسيت_تيتل` | `sphinx_codeautolink.extension.block.CodeBlockAnalyser.visit_title` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_بلوك_كود_بلوك_اناليسير_فيسيت_دوكتيست_بلوك` | `sphinx_codeautolink.extension.block.CodeBlockAnalyser.visit_doctest_block` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_بلوك_كود_بلوك_اناليسير_فيسيت_سيكتيون` | `sphinx_codeautolink.extension.block.CodeBlockAnalyser.visit_section` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_بلوك_كود_بلوك_اناليسير_فيسيت_كومينت` | `sphinx_codeautolink.extension.block.CodeBlockAnalyser.visit_comment` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_بلوك_كود_بلوك_اناليسير_فيسيت_ليتيرال_بلوك` | `sphinx_codeautolink.extension.block.CodeBlockAnalyser.visit_literal_block` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_بلوك_كود_بلوك_اناليسير_فيسيت_هيغليغتلانج` | `sphinx_codeautolink.extension.block.CodeBlockAnalyser.visit_highlightlang` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_بلوك_كود_بلوك_اناليسير_ونكنون_ديبارتور` | `sphinx_codeautolink.extension.block.CodeBlockAnalyser.unknown_departure` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_بلوك_كود_بلوك_اناليسير_ونكنون_فيسيت` | `sphinx_codeautolink.extension.block.CodeBlockAnalyser.unknown_visit` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_بلوك_كونستروكت_اسم_باتيرن` | `sphinx_codeautolink.extension.block.construct_name_pattern` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_بلوك_لينك_هتمل` | `sphinx_codeautolink.extension.block.link_html` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_دوكومينتيد_وبجيكت` | `sphinx_codeautolink.extension.DocumentedObject` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_احذف_يكستينسيون_فيسيتور` | `sphinx_codeautolink.extension.directive.RemoveExtensionVisitor` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_احذف_يكستينسيون_فيسيتور_ونكنون_ديبارتور` | `sphinx_codeautolink.extension.directive.RemoveExtensionVisitor.unknown_departure` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_احذف_يكستينسيون_فيسيتور_ونكنون_فيسيت` | `sphinx_codeautolink.extension.directive.RemoveExtensionVisitor.unknown_visit` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_بريفاك` | `sphinx_codeautolink.extension.directive.Preface` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_بريفاك_شغّل` | `sphinx_codeautolink.extension.directive.Preface.run` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_بريفاك_ماركير` | `sphinx_codeautolink.extension.directive.PrefaceMarker` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_بريفاك_ماركير_انسخ` | `sphinx_codeautolink.extension.directive.PrefaceMarker.copy` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_ديفيريد_يكسامبليس` | `sphinx_codeautolink.extension.directive.DeferredExamples` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_ديفيريد_يكسامبليس_انسخ` | `sphinx_codeautolink.extension.directive.DeferredExamples.copy` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_سكيب` | `sphinx_codeautolink.extension.directive.Skip` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_سكيب_شغّل` | `sphinx_codeautolink.extension.directive.Skip.run` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_سكيب_ماركير` | `sphinx_codeautolink.extension.directive.SkipMarker` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_سكيب_ماركير_انسخ` | `sphinx_codeautolink.extension.directive.SkipMarker.copy` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_كونكات` | `sphinx_codeautolink.extension.directive.Concat` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_كونكات_شغّل` | `sphinx_codeautolink.extension.directive.Concat.run` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_كونكات_ماركير` | `sphinx_codeautolink.extension.directive.ConcatMarker` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_كونكات_ماركير_انسخ` | `sphinx_codeautolink.extension.directive.ConcatMarker.copy` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_يكسامبليس` | `sphinx_codeautolink.extension.directive.Examples` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ديريكتيف_يكسامبليس_شغّل` | `sphinx_codeautolink.extension.directive.Examples.run` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ذاكرة_مؤقتة_بيانات_ذاكرة_مؤقتة` | `sphinx_codeautolink.extension.cache.DataCache` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ذاكرة_مؤقتة_بيانات_ذاكرة_مؤقتة_اقرأ` | `sphinx_codeautolink.extension.cache.DataCache.read` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ذاكرة_مؤقتة_بيانات_ذاكرة_مؤقتة_اكتب` | `sphinx_codeautolink.extension.cache.DataCache.write` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ريسولف_استدعاء_قيمة` | `sphinx_codeautolink.extension.resolve.call_value` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ريسولف_بوبولات_نوع_تشيكينج` | `sphinx_codeautolink.extension.resolve.populate_type_checking` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ريسولف_تكرار_قيمة` | `sphinx_codeautolink.extension.resolve.iter_value` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ريسولف_جلب_اسم_فور_ديبوجينج` | `sphinx_codeautolink.extension.resolve.get_name_for_debugging` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ريسولف_جلب_ريتورن_انوتاتيون` | `sphinx_codeautolink.extension.resolve.get_return_annotation` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ريسولف_ريسولف_لوكاتيون` | `sphinx_codeautolink.extension.resolve.resolve_location` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ريسولف_ستريب_وبتيونال` | `sphinx_codeautolink.extension.resolve.strip_optional` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ريسولف_فولي_كواليفيد_اسم` | `sphinx_codeautolink.extension.resolve.fully_qualified_name` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ريسولف_كاولد_نوت_ريسولف` | `sphinx_codeautolink.extension.resolve.CouldNotResolve` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ريسولف_كورسور` | `sphinx_codeautolink.extension.resolve.Cursor` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ريسولف_كوليكت_نوع_تشيكينج_الياسيس` | `sphinx_codeautolink.extension.resolve.collect_type_checking_aliases` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ريسولف_لوكات_نوع` | `sphinx_codeautolink.extension.resolve.locate_type` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ريسولف_ماك_كورسور` | `sphinx_codeautolink.extension.resolve.make_cursor` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ريسولف_هل_نوع_تشيكينج_تيست` | `sphinx_codeautolink.extension.resolve.is_type_checking_test` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ريسولف_وريجين_نوع` | `sphinx_codeautolink.extension.resolve.origin_type` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_ريسولف_ونوراب_يتيرابل` | `sphinx_codeautolink.extension.resolve.unwrap_iterable` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_سفينكس_كود_اوتو_لينك` | `sphinx_codeautolink.extension.SphinxCodeAutoLink` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_سفينكس_كود_اوتو_لينك_إنشاء_ريفيرينسيس` | `sphinx_codeautolink.extension.SphinxCodeAutoLink.create_references` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_سفينكس_كود_اوتو_لينك_ابلي_لينكس` | `sphinx_codeautolink.extension.SphinxCodeAutoLink.apply_links` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_سفينكس_كود_اوتو_لينك_اكتب_ذاكرة_مؤقتة` | `sphinx_codeautolink.extension.SphinxCodeAutoLink.write_cache` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_سفينكس_كود_اوتو_لينك_اوتودوك_بروسيس_دوكسترينج` | `sphinx_codeautolink.extension.SphinxCodeAutoLink.autodoc_process_docstring` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_سفينكس_كود_اوتو_لينك_بارس_بلوكس` | `sphinx_codeautolink.extension.SphinxCodeAutoLink.parse_blocks` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_سفينكس_كود_اوتو_لينك_بورج_دوك_فروم_ينفيرونمينت` | `sphinx_codeautolink.extension.SphinxCodeAutoLink.purge_doc_from_environment` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_سفينكس_كود_اوتو_لينك_بويلد_ينيتيد` | `sphinx_codeautolink.extension.SphinxCodeAutoLink.build_inited` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_سفينكس_كود_اوتو_لينك_جينيرات_باكريف_تابليس` | `sphinx_codeautolink.extension.SphinxCodeAutoLink.generate_backref_tables` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_سفينكس_كود_اوتو_لينك_صفّي_اند_ريسولف` | `sphinx_codeautolink.extension.SphinxCodeAutoLink.filter_and_resolve` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_سفينكس_كود_اوتو_لينك_ماك_ينفينتوري` | `sphinx_codeautolink.extension.SphinxCodeAutoLink.make_inventory` | دالة |
| `سفينكس_كوديوتولينك_يكستينسيون_سفينكس_كود_اوتو_لينك_ميرج_ينفيرونمينتس` | `sphinx_codeautolink.extension.SphinxCodeAutoLink.merge_environments` | دالة |
| `سفينكس_كوديوتولينك_بارس_HAS_MATCH` | `sphinx_codeautolink.parse.HAS_MATCH` | ثابت |
| `سفينكس_كوديوتولينك_ميساج_كاتالوج_NAME` | `sphinx_codeautolink.MESSAGE_CATALOG_NAME` | ثابت |
| `سفينكس_كوديوتولينك_يكستينسيون_ترجمة_ميساج_كاتالوج_NAME` | `sphinx_codeautolink.extension.translation.MESSAGE_CATALOG_NAME` | ثابت |
