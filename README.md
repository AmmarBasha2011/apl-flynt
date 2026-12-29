Last updated: 2026-12-07

# مكتبة flynt للغة APL

مكتبة flynt للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `flynt`.

## التثبيت

```
عمار مكتبة تحميل flynt
```

أو من داخل مشروعك:

```apl
استورد flynt
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `flynt`، فلازم تكون متسطبة:

```
pip install flynt
```

## الكلمات اللي بتضيفها

**103 عنصراً عربياً** (الدوال: 99، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فلينت_ابي_فسترينجيفي` | `flynt.api.fstringify` | دالة |
| `فلينت_ابي_فسترينجيفي_فيليس` | `flynt.api.fstringify_files` | دالة |
| `فلينت_ابي_فسترينجيفي_كود` | `flynt.api.fstringify_code` | دالة |
| `فلينت_ابي_فسترينجيفي_نتيجة` | `flynt.api.FstringifyResult` | دالة |
| `فلينت_ابي_ينكودينج_حسب_بوم` | `flynt.api.encoding_by_bom` | دالة |
| `فلينت_ترانسفورم_بيرسينت_ترانسفورمير_ترانسفورم_بينوب` | `flynt.transform.percent_transformer.transform_binop` | دالة |
| `فلينت_ترانسفورم_بيرسينت_ترانسفورمير_ترانسفورم_جينيريك` | `flynt.transform.percent_transformer.transform_generic` | دالة |
| `فلينت_ترانسفورم_بيرسينت_ترانسفورمير_ترانسفورم_صف` | `flynt.transform.percent_transformer.transform_tuple` | دالة |
| `فلينت_ترانسفورم_بيرسينت_ترانسفورمير_ترانسفورم_قائمة` | `flynt.transform.percent_transformer.transform_list` | دالة |
| `فلينت_ترانسفورم_بيرسينت_ترانسفورمير_ترانسفورم_قاموس` | `flynt.transform.percent_transformer.transform_dict` | دالة |
| `فلينت_ترانسفورم_بيرسينت_ترانسفورمير_فورماتيد_قيمة` | `flynt.transform.percent_transformer.formatted_value` | دالة |
| `فلينت_ترانسفورم_بيرسينت_ترانسفورمير_هل_بيرسينت_سترينجيفي` | `flynt.transform.percent_transformer.is_percent_stringify` | دالة |
| `فلينت_ترانسفورم_ترانسفورم_ترانسفورم_مقطع` | `flynt.transform.transform.transform_chunk` | دالة |
| `فلينت_ترانسفورم_فسترينجيفي_ترانسفورمير_فسترينجيفي_ترانسفورمير` | `flynt.transform.FstringifyTransformer.FstringifyTransformer` | دالة |
| `فلينت_ترانسفورم_فسترينجيفي_ترانسفورمير_فسترينجيفي_ترانسفورمير_فيسيت_استدعاء` | `flynt.transform.FstringifyTransformer.FstringifyTransformer.visit_Call` | دالة |
| `فلينت_ترانسفورم_فسترينجيفي_ترانسفورمير_فسترينجيفي_ترانسفورمير_فيسيت_بين_وب` | `flynt.transform.FstringifyTransformer.FstringifyTransformer.visit_BinOp` | دالة |
| `فلينت_ترانسفورم_فسترينجيفي_ترانسفورمير_فسترينجيفي_نود` | `flynt.transform.FstringifyTransformer.fstringify_node` | دالة |
| `فلينت_ترانسفورم_فورمات_استدعاء_ترانسفورمس_جوينيد_نص` | `flynt.transform.format_call_transforms.joined_string` | دالة |
| `فلينت_ترانسفورم_وتيل_است_إلى_قاموس` | `flynt.transform.util.ast_to_dict` | دالة |
| `فلينت_ترانسفورم_وتيل_ب_است` | `flynt.transform.util.pp_ast` | دالة |
| `فلينت_ترانسفورم_وتيل_ب_كود_است` | `flynt.transform.util.pp_code_ast` | دالة |
| `فلينت_حالة_حالة` | `flynt.state.State` | دالة |
| `فلينت_ستاتيك_اربط_ترانسفورمير_اربط_ترانسفورمير` | `flynt.static_join.transformer.JoinTransformer` | دالة |
| `فلينت_ستاتيك_اربط_ترانسفورمير_اربط_ترانسفورمير_فيسيت_استدعاء` | `flynt.static_join.transformer.JoinTransformer.visit_Call` | دالة |
| `فلينت_ستاتيك_اربط_ترانسفورمير_ترانسفورم_اربط` | `flynt.static_join.transformer.transform_join` | دالة |
| `فلينت_ستاتيك_اربط_كانديداتيس_اربط_كانديداتيس` | `flynt.static_join.candidates.join_candidates` | دالة |
| `فلينت_ستاتيك_اربط_كانديداتيس_اربط_هاوند` | `flynt.static_join.candidates.JoinHound` | دالة |
| `فلينت_ستاتيك_اربط_كانديداتيس_اربط_هاوند_فيسيت_استدعاء` | `flynt.static_join.candidates.JoinHound.visit_Call` | دالة |
| `فلينت_ستاتيك_اربط_وتيلس_جلب_ارجومينتس_فروم_ستاتيك_اربط` | `flynt.static_join.utils.get_arguments_from_static_join` | دالة |
| `فلينت_ستاتيك_اربط_وتيلس_جلب_جوينير_فروم_ستاتيك_اربط` | `flynt.static_join.utils.get_joiner_from_static_join` | دالة |
| `فلينت_ستاتيك_اربط_وتيلس_جلب_ستاتيك_اربط_بيتس` | `flynt.static_join.utils.get_static_join_bits` | دالة |
| `فلينت_كانديداتيس_است_استدعاء_كانديداتيس_استدعاء_فمت_فيندير` | `flynt.candidates.ast_call_candidates.CallFmtFinder` | دالة |
| `فلينت_كانديداتيس_است_استدعاء_كانديداتيس_استدعاء_فمت_فيندير_فيسيت_استدعاء` | `flynt.candidates.ast_call_candidates.CallFmtFinder.visit_Call` | دالة |
| `فلينت_كانديداتيس_است_استدعاء_كانديداتيس_استدعاء_كانديداتيس` | `flynt.candidates.ast_call_candidates.call_candidates` | دالة |
| `فلينت_كانديداتيس_است_استدعاء_كانديداتيس_هل_استدعاء_فورمات` | `flynt.candidates.ast_call_candidates.is_call_format` | دالة |
| `فلينت_كانديداتيس_است_بيرسينت_كانديداتيس_بيرسينت_فمت_فيندير` | `flynt.candidates.ast_percent_candidates.PercentFmtFinder` | دالة |
| `فلينت_كانديداتيس_است_بيرسينت_كانديداتيس_بيرسينت_فمت_فيندير_فيسيت_بين_وب` | `flynt.candidates.ast_percent_candidates.PercentFmtFinder.visit_BinOp` | دالة |
| `فلينت_كانديداتيس_است_بيرسينت_كانديداتيس_بيرسينت_كانديداتيس` | `flynt.candidates.ast_percent_candidates.percent_candidates` | دالة |
| `فلينت_كانديداتيس_است_بيرسينت_كانديداتيس_هل_بيرسينت_فورمات` | `flynt.candidates.ast_percent_candidates.is_percent_format` | دالة |
| `فلينت_كانديداتيس_است_مقطع_است_مقطع` | `flynt.candidates.ast_chunk.AstChunk` | دالة |
| `فلينت_كلي_حالة_فروم_ارجس` | `flynt.cli.state_from_args` | دالة |
| `فلينت_كلي_شغّل_فلينت_كلي` | `flynt.cli.run_flynt_cli` | دالة |
| `فلينت_كلي_مين` | `flynt.cli.main` | دالة |
| `فلينت_كود_يديتور_فسترينج_كانديداتيس` | `flynt.code_editor.fstring_candidates` | دالة |
| `فلينت_كود_يديتور_فسترينجيفي_ستاتيك_جوينس` | `flynt.code_editor.fstringify_static_joins` | دالة |
| `فلينت_كود_يديتور_فسترينجيفي_كود_حسب_سطر` | `flynt.code_editor.fstringify_code_by_line` | دالة |
| `فلينت_كود_يديتور_فسترينجيفي_كونكاتس` | `flynt.code_editor.fstringify_concats` | دالة |
| `فلينت_كود_يديتور_كود_يديتور` | `flynt.code_editor.CodeEditor` | دالة |
| `فلينت_كود_يديتور_كود_يديتور_أضف_ريست` | `flynt.code_editor.CodeEditor.add_rest` | دالة |
| `فلينت_كود_يديتور_كود_يديتور_تري_مقطع` | `flynt.code_editor.CodeEditor.try_chunk` | دالة |
| `فلينت_كود_يديتور_كود_يديتور_فيل_وب_إلى` | `flynt.code_editor.CodeEditor.fill_up_to` | دالة |
| `فلينت_كود_يديتور_كود_يديتور_فيل_وب_إلى_سطر` | `flynt.code_editor.CodeEditor.fill_up_to_line` | دالة |
| `فلينت_كود_يديتور_كود_يديتور_كود_بيتوين` | `flynt.code_editor.CodeEditor.code_between` | دالة |
| `فلينت_كود_يديتور_كود_يديتور_كود_ين_مقطع` | `flynt.code_editor.CodeEditor.code_in_chunk` | دالة |
| `فلينت_كود_يديتور_كود_يديتور_ميب_ريبلاك` | `flynt.code_editor.CodeEditor.maybe_replace` | دالة |
| `فلينت_كود_يديتور_كود_يديتور_يديت` | `flynt.code_editor.CodeEditor.edit` | دالة |
| `فلينت_لينتينج_فستر_لينت_فستر_كانديداتيس` | `flynt.linting.fstr_lint.fstr_candidates` | دالة |
| `فلينت_لينتينج_فستر_لينت_فستر_ينلينير` | `flynt.linting.fstr_lint.FstrInliner` | دالة |
| `فلينت_لينتينج_فستر_لينت_فستر_ينلينير_فيسيت_جوينيد_نص` | `flynt.linting.fstr_lint.FstrInliner.visit_JoinedStr` | دالة |
| `فلينت_لينتينج_فستر_لينت_فسترينج_فيندير` | `flynt.linting.fstr_lint.FstringFinder` | دالة |
| `فلينت_لينتينج_فستر_لينت_فسترينج_فيندير_فيسيت_جوينيد_نص` | `flynt.linting.fstr_lint.FstringFinder.visit_JoinedStr` | دالة |
| `فلينت_نص_كونكات_ترانسفورمير_ترانسفورم_كونكات` | `flynt.string_concat.transformer.transform_concat` | دالة |
| `فلينت_نص_كونكات_ترانسفورمير_كونكات_ترانسفورمير` | `flynt.string_concat.transformer.ConcatTransformer` | دالة |
| `فلينت_نص_كونكات_ترانسفورمير_كونكات_ترانسفورمير_فيسيت_بين_وب` | `flynt.string_concat.transformer.ConcatTransformer.visit_BinOp` | دالة |
| `فلينت_نص_كونكات_ترانسفورمير_ونباك_بينوب` | `flynt.string_concat.transformer.unpack_binop` | دالة |
| `فلينت_نص_كونكات_كانديداتيس_كونكات_كانديداتيس` | `flynt.string_concat.candidates.concat_candidates` | دالة |
| `فلينت_نص_كونكات_كانديداتيس_كونكات_هاوند` | `flynt.string_concat.candidates.ConcatHound` | دالة |
| `فلينت_نص_كونكات_كانديداتيس_كونكات_هاوند_فيسيت_بين_وب` | `flynt.string_concat.candidates.ConcatHound.visit_BinOp` | دالة |
| `فلينت_نص_كونكات_كانديداتيس_هل_نص_كونكات` | `flynt.string_concat.candidates.is_string_concat` | دالة |
| `فلينت_نص_كونكات_نص_ين_نص_تشيك_سنس_ديبث` | `flynt.string_concat.string_in_string.check_sns_depth` | دالة |
| `فلينت_نص_كونكات_نص_ين_نص_سين_S_ديتيكتور` | `flynt.string_concat.string_in_string.SinSDetector` | دالة |
| `فلينت_نص_كونكات_نص_ين_نص_سين_S_ديتيكتور_فيسيت_جوينيد_نص` | `flynt.string_concat.string_in_string.SinSDetector.visit_JoinedStr` | دالة |
| `فلينت_نص_كونكات_نص_ين_نص_سين_S_ديتيكتور_فيسيت_فورماتيد_قيمة` | `flynt.string_concat.string_in_string.SinSDetector.visit_FormattedValue` | دالة |
| `فلينت_وتيلس_بيبروجيكت_فيندير_بارس_بيبروجيكت_تومل` | `flynt.utils.pyproject_finder.parse_pyproject_toml` | دالة |
| `فلينت_وتيلس_بيبروجيكت_فيندير_جد_بيبروجيكت_تومل` | `flynt.utils.pyproject_finder.find_pyproject_toml` | دالة |
| `فلينت_وتيلس_فورمات_احذف_كوتيس` | `flynt.utils.format.remove_quotes` | دالة |
| `فلينت_وتيلس_فورمات_جلب_كوت_نوع` | `flynt.utils.format.get_quote_type` | دالة |
| `فلينت_وتيلس_فورمات_جلب_نص_بريفيكس` | `flynt.utils.format.get_string_prefix` | دالة |
| `فلينت_وتيلس_فورمات_ضبط_كوت_نوع` | `flynt.utils.format.set_quote_type` | دالة |
| `فلينت_وتيلس_فورمات_كوت_أنواع` | `flynt.utils.format.QuoteTypes` | دالة |
| `فلينت_وتيلس_وتيلس_ابلي_ونيكود_يسكاب_طبّق` | `flynt.utils.utils.apply_unicode_escape_map` | دالة |
| `فلينت_وتيلس_وتيلس_است_إلى_نص` | `flynt.utils.utils.ast_to_string` | دالة |
| `فلينت_وتيلس_وتيلس_است_فورماتيد_قيمة` | `flynt.utils.utils.ast_formatted_value` | دالة |
| `فلينت_وتيلس_وتيلس_است_نص_نود` | `flynt.utils.utils.ast_string_node` | دالة |
| `فلينت_وتيلس_وتيلس_جلب_نص_قيمة` | `flynt.utils.utils.get_str_value` | دالة |
| `فلينت_وتيلس_وتيلس_فيكسوب_ترانسفورميد` | `flynt.utils.utils.fixup_transformed` | دالة |
| `فلينت_وتيلس_وتيلس_نص_ين_نص` | `flynt.utils.utils.str_in_str` | دالة |
| `فلينت_وتيلس_وتيلس_نص_ين_نص_فيسيتور` | `flynt.utils.utils.StringInStringVisitor` | دالة |
| `فلينت_وتيلس_وتيلس_نص_ين_نص_فيسيتور_فيسيت_جوينيد_نص` | `flynt.utils.utils.StringInStringVisitor.visit_JoinedStr` | دالة |
| `فلينت_وتيلس_وتيلس_نص_ين_نص_فيسيتور_فيسيت_فورماتيد_قيمة` | `flynt.utils.utils.StringInStringVisitor.visit_FormattedValue` | دالة |
| `فلينت_وتيلس_وتيلس_نص_ين_نص_فيسيتور_فيسيت_كونستانت` | `flynt.utils.utils.StringInStringVisitor.visit_Constant` | دالة |
| `فلينت_وتيلس_وتيلس_نص_ين_نص_فيسيتور_فيسيت_نص` | `flynt.utils.utils.StringInStringVisitor.visit_Str` | دالة |
| `فلينت_وتيلس_وتيلس_هل_نص_كونستانت` | `flynt.utils.utils.is_str_constant` | دالة |
| `فلينت_وتيلس_وتيلس_هل_نص_ليتيرال` | `flynt.utils.utils.is_str_literal` | دالة |
| `فلينت_وتيلس_وتيلس_ونيكود_يسكاب_طبّق` | `flynt.utils.utils.unicode_escape_map` | دالة |
| `فلينت_وتيلس_وتيلس_يحتوي_كومينت` | `flynt.utils.utils.contains_comment` | دالة |
| `فلينت_يكسيبتيونس_فلينت_استثناء` | `flynt.exceptions.FlyntException` | دالة |
| `فلينت_يكسيبتيونس_كونفيرسيون_ريفوسيد` | `flynt.exceptions.ConversionRefused` | دالة |
| `فلينت_يكسيبتيونس_نص_يمبيدينج_تو_ديب` | `flynt.exceptions.StringEmbeddingTooDeep` | دالة |
| `فلينت_ترانسفورم_بيرسينت_ترانسفورمير_بريفيكس_GROUP` | `flynt.transform.percent_transformer.PREFIX_GROUP` | ثابت |
| `فلينت_ترانسفورم_بيرسينت_ترانسفورمير_فورمات_GROUP` | `flynt.transform.percent_transformer.FORMAT_GROUP` | ثابت |
| `فلينت_ترانسفورم_بيرسينت_ترانسفورمير_فورمات_GROUP_MATCH` | `flynt.transform.percent_transformer.FORMAT_GROUP_MATCH` | ثابت |
| `فلينت_ترانسفورم_بيرسينت_ترانسفورمير_فورماتس` | `flynt.transform.percent_transformer.FORMATS` | ثابت |
