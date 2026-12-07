"""مولّد تلقائياً — مكتبة flynt لـ APL.

مكتبة flynt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flynt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLYNT_FUNCS = {
    "فلينت_ابي_فسترينجيفي": "flynt.api.fstringify",
    "فلينت_ابي_فسترينجيفي_فيليس": "flynt.api.fstringify_files",
    "فلينت_ابي_فسترينجيفي_كود": "flynt.api.fstringify_code",
    "فلينت_ابي_فسترينجيفي_نتيجة": "flynt.api.FstringifyResult",
    "فلينت_ابي_ينكودينج_حسب_بوم": "flynt.api.encoding_by_bom",
    "فلينت_ترانسفورم_بيرسينت_ترانسفورمير_ترانسفورم_بينوب": "flynt.transform.percent_transformer.transform_binop",
    "فلينت_ترانسفورم_بيرسينت_ترانسفورمير_ترانسفورم_جينيريك": "flynt.transform.percent_transformer.transform_generic",
    "فلينت_ترانسفورم_بيرسينت_ترانسفورمير_ترانسفورم_صف": "flynt.transform.percent_transformer.transform_tuple",
    "فلينت_ترانسفورم_بيرسينت_ترانسفورمير_ترانسفورم_قائمة": "flynt.transform.percent_transformer.transform_list",
    "فلينت_ترانسفورم_بيرسينت_ترانسفورمير_ترانسفورم_قاموس": "flynt.transform.percent_transformer.transform_dict",
    "فلينت_ترانسفورم_بيرسينت_ترانسفورمير_فورماتيد_قيمة": "flynt.transform.percent_transformer.formatted_value",
    "فلينت_ترانسفورم_بيرسينت_ترانسفورمير_هل_بيرسينت_سترينجيفي": "flynt.transform.percent_transformer.is_percent_stringify",
    "فلينت_ترانسفورم_ترانسفورم_ترانسفورم_مقطع": "flynt.transform.transform.transform_chunk",
    "فلينت_ترانسفورم_فسترينجيفي_ترانسفورمير_فسترينجيفي_ترانسفورمير": "flynt.transform.FstringifyTransformer.FstringifyTransformer",
    "فلينت_ترانسفورم_فسترينجيفي_ترانسفورمير_فسترينجيفي_ترانسفورمير_فيسيت_استدعاء": "flynt.transform.FstringifyTransformer.FstringifyTransformer.visit_Call",
    "فلينت_ترانسفورم_فسترينجيفي_ترانسفورمير_فسترينجيفي_ترانسفورمير_فيسيت_بين_وب": "flynt.transform.FstringifyTransformer.FstringifyTransformer.visit_BinOp",
    "فلينت_ترانسفورم_فسترينجيفي_ترانسفورمير_فسترينجيفي_نود": "flynt.transform.FstringifyTransformer.fstringify_node",
    "فلينت_ترانسفورم_فورمات_استدعاء_ترانسفورمس_جوينيد_نص": "flynt.transform.format_call_transforms.joined_string",
    "فلينت_ترانسفورم_وتيل_است_إلى_قاموس": "flynt.transform.util.ast_to_dict",
    "فلينت_ترانسفورم_وتيل_ب_است": "flynt.transform.util.pp_ast",
    "فلينت_ترانسفورم_وتيل_ب_كود_است": "flynt.transform.util.pp_code_ast",
    "فلينت_حالة_حالة": "flynt.state.State",
    "فلينت_ستاتيك_اربط_ترانسفورمير_اربط_ترانسفورمير": "flynt.static_join.transformer.JoinTransformer",
    "فلينت_ستاتيك_اربط_ترانسفورمير_اربط_ترانسفورمير_فيسيت_استدعاء": "flynt.static_join.transformer.JoinTransformer.visit_Call",
    "فلينت_ستاتيك_اربط_ترانسفورمير_ترانسفورم_اربط": "flynt.static_join.transformer.transform_join",
    "فلينت_ستاتيك_اربط_كانديداتيس_اربط_كانديداتيس": "flynt.static_join.candidates.join_candidates",
    "فلينت_ستاتيك_اربط_كانديداتيس_اربط_هاوند": "flynt.static_join.candidates.JoinHound",
    "فلينت_ستاتيك_اربط_كانديداتيس_اربط_هاوند_فيسيت_استدعاء": "flynt.static_join.candidates.JoinHound.visit_Call",
    "فلينت_ستاتيك_اربط_وتيلس_جلب_ارجومينتس_فروم_ستاتيك_اربط": "flynt.static_join.utils.get_arguments_from_static_join",
    "فلينت_ستاتيك_اربط_وتيلس_جلب_جوينير_فروم_ستاتيك_اربط": "flynt.static_join.utils.get_joiner_from_static_join",
    "فلينت_ستاتيك_اربط_وتيلس_جلب_ستاتيك_اربط_بيتس": "flynt.static_join.utils.get_static_join_bits",
    "فلينت_كانديداتيس_است_استدعاء_كانديداتيس_استدعاء_فمت_فيندير": "flynt.candidates.ast_call_candidates.CallFmtFinder",
    "فلينت_كانديداتيس_است_استدعاء_كانديداتيس_استدعاء_فمت_فيندير_فيسيت_استدعاء": "flynt.candidates.ast_call_candidates.CallFmtFinder.visit_Call",
    "فلينت_كانديداتيس_است_استدعاء_كانديداتيس_استدعاء_كانديداتيس": "flynt.candidates.ast_call_candidates.call_candidates",
    "فلينت_كانديداتيس_است_استدعاء_كانديداتيس_هل_استدعاء_فورمات": "flynt.candidates.ast_call_candidates.is_call_format",
    "فلينت_كانديداتيس_است_بيرسينت_كانديداتيس_بيرسينت_فمت_فيندير": "flynt.candidates.ast_percent_candidates.PercentFmtFinder",
    "فلينت_كانديداتيس_است_بيرسينت_كانديداتيس_بيرسينت_فمت_فيندير_فيسيت_بين_وب": "flynt.candidates.ast_percent_candidates.PercentFmtFinder.visit_BinOp",
    "فلينت_كانديداتيس_است_بيرسينت_كانديداتيس_بيرسينت_كانديداتيس": "flynt.candidates.ast_percent_candidates.percent_candidates",
    "فلينت_كانديداتيس_است_بيرسينت_كانديداتيس_هل_بيرسينت_فورمات": "flynt.candidates.ast_percent_candidates.is_percent_format",
    "فلينت_كانديداتيس_است_مقطع_است_مقطع": "flynt.candidates.ast_chunk.AstChunk",
    "فلينت_كلي_حالة_فروم_ارجس": "flynt.cli.state_from_args",
    "فلينت_كلي_شغّل_فلينت_كلي": "flynt.cli.run_flynt_cli",
    "فلينت_كلي_مين": "flynt.cli.main",
    "فلينت_كود_يديتور_فسترينج_كانديداتيس": "flynt.code_editor.fstring_candidates",
    "فلينت_كود_يديتور_فسترينجيفي_ستاتيك_جوينس": "flynt.code_editor.fstringify_static_joins",
    "فلينت_كود_يديتور_فسترينجيفي_كود_حسب_سطر": "flynt.code_editor.fstringify_code_by_line",
    "فلينت_كود_يديتور_فسترينجيفي_كونكاتس": "flynt.code_editor.fstringify_concats",
    "فلينت_كود_يديتور_كود_يديتور": "flynt.code_editor.CodeEditor",
    "فلينت_كود_يديتور_كود_يديتور_أضف_ريست": "flynt.code_editor.CodeEditor.add_rest",
    "فلينت_كود_يديتور_كود_يديتور_تري_مقطع": "flynt.code_editor.CodeEditor.try_chunk",
    "فلينت_كود_يديتور_كود_يديتور_فيل_وب_إلى": "flynt.code_editor.CodeEditor.fill_up_to",
    "فلينت_كود_يديتور_كود_يديتور_فيل_وب_إلى_سطر": "flynt.code_editor.CodeEditor.fill_up_to_line",
    "فلينت_كود_يديتور_كود_يديتور_كود_بيتوين": "flynt.code_editor.CodeEditor.code_between",
    "فلينت_كود_يديتور_كود_يديتور_كود_ين_مقطع": "flynt.code_editor.CodeEditor.code_in_chunk",
    "فلينت_كود_يديتور_كود_يديتور_ميب_ريبلاك": "flynt.code_editor.CodeEditor.maybe_replace",
    "فلينت_كود_يديتور_كود_يديتور_يديت": "flynt.code_editor.CodeEditor.edit",
    "فلينت_لينتينج_فستر_لينت_فستر_كانديداتيس": "flynt.linting.fstr_lint.fstr_candidates",
    "فلينت_لينتينج_فستر_لينت_فستر_ينلينير": "flynt.linting.fstr_lint.FstrInliner",
    "فلينت_لينتينج_فستر_لينت_فستر_ينلينير_فيسيت_جوينيد_نص": "flynt.linting.fstr_lint.FstrInliner.visit_JoinedStr",
    "فلينت_لينتينج_فستر_لينت_فسترينج_فيندير": "flynt.linting.fstr_lint.FstringFinder",
    "فلينت_لينتينج_فستر_لينت_فسترينج_فيندير_فيسيت_جوينيد_نص": "flynt.linting.fstr_lint.FstringFinder.visit_JoinedStr",
    "فلينت_نص_كونكات_ترانسفورمير_ترانسفورم_كونكات": "flynt.string_concat.transformer.transform_concat",
    "فلينت_نص_كونكات_ترانسفورمير_كونكات_ترانسفورمير": "flynt.string_concat.transformer.ConcatTransformer",
    "فلينت_نص_كونكات_ترانسفورمير_كونكات_ترانسفورمير_فيسيت_بين_وب": "flynt.string_concat.transformer.ConcatTransformer.visit_BinOp",
    "فلينت_نص_كونكات_ترانسفورمير_ونباك_بينوب": "flynt.string_concat.transformer.unpack_binop",
    "فلينت_نص_كونكات_كانديداتيس_كونكات_كانديداتيس": "flynt.string_concat.candidates.concat_candidates",
    "فلينت_نص_كونكات_كانديداتيس_كونكات_هاوند": "flynt.string_concat.candidates.ConcatHound",
    "فلينت_نص_كونكات_كانديداتيس_كونكات_هاوند_فيسيت_بين_وب": "flynt.string_concat.candidates.ConcatHound.visit_BinOp",
    "فلينت_نص_كونكات_كانديداتيس_هل_نص_كونكات": "flynt.string_concat.candidates.is_string_concat",
    "فلينت_نص_كونكات_نص_ين_نص_تشيك_سنس_ديبث": "flynt.string_concat.string_in_string.check_sns_depth",
    "فلينت_نص_كونكات_نص_ين_نص_سين_S_ديتيكتور": "flynt.string_concat.string_in_string.SinSDetector",
    "فلينت_نص_كونكات_نص_ين_نص_سين_S_ديتيكتور_فيسيت_جوينيد_نص": "flynt.string_concat.string_in_string.SinSDetector.visit_JoinedStr",
    "فلينت_نص_كونكات_نص_ين_نص_سين_S_ديتيكتور_فيسيت_فورماتيد_قيمة": "flynt.string_concat.string_in_string.SinSDetector.visit_FormattedValue",
    "فلينت_وتيلس_بيبروجيكت_فيندير_بارس_بيبروجيكت_تومل": "flynt.utils.pyproject_finder.parse_pyproject_toml",
    "فلينت_وتيلس_بيبروجيكت_فيندير_جد_بيبروجيكت_تومل": "flynt.utils.pyproject_finder.find_pyproject_toml",
    "فلينت_وتيلس_فورمات_احذف_كوتيس": "flynt.utils.format.remove_quotes",
    "فلينت_وتيلس_فورمات_جلب_كوت_نوع": "flynt.utils.format.get_quote_type",
    "فلينت_وتيلس_فورمات_جلب_نص_بريفيكس": "flynt.utils.format.get_string_prefix",
    "فلينت_وتيلس_فورمات_ضبط_كوت_نوع": "flynt.utils.format.set_quote_type",
    "فلينت_وتيلس_فورمات_كوت_أنواع": "flynt.utils.format.QuoteTypes",
    "فلينت_وتيلس_وتيلس_ابلي_ونيكود_يسكاب_طبّق": "flynt.utils.utils.apply_unicode_escape_map",
    "فلينت_وتيلس_وتيلس_است_إلى_نص": "flynt.utils.utils.ast_to_string",
    "فلينت_وتيلس_وتيلس_است_فورماتيد_قيمة": "flynt.utils.utils.ast_formatted_value",
    "فلينت_وتيلس_وتيلس_است_نص_نود": "flynt.utils.utils.ast_string_node",
    "فلينت_وتيلس_وتيلس_جلب_نص_قيمة": "flynt.utils.utils.get_str_value",
    "فلينت_وتيلس_وتيلس_فيكسوب_ترانسفورميد": "flynt.utils.utils.fixup_transformed",
    "فلينت_وتيلس_وتيلس_نص_ين_نص": "flynt.utils.utils.str_in_str",
    "فلينت_وتيلس_وتيلس_نص_ين_نص_فيسيتور": "flynt.utils.utils.StringInStringVisitor",
    "فلينت_وتيلس_وتيلس_نص_ين_نص_فيسيتور_فيسيت_جوينيد_نص": "flynt.utils.utils.StringInStringVisitor.visit_JoinedStr",
    "فلينت_وتيلس_وتيلس_نص_ين_نص_فيسيتور_فيسيت_فورماتيد_قيمة": "flynt.utils.utils.StringInStringVisitor.visit_FormattedValue",
    "فلينت_وتيلس_وتيلس_نص_ين_نص_فيسيتور_فيسيت_كونستانت": "flynt.utils.utils.StringInStringVisitor.visit_Constant",
    "فلينت_وتيلس_وتيلس_نص_ين_نص_فيسيتور_فيسيت_نص": "flynt.utils.utils.StringInStringVisitor.visit_Str",
    "فلينت_وتيلس_وتيلس_هل_نص_كونستانت": "flynt.utils.utils.is_str_constant",
    "فلينت_وتيلس_وتيلس_هل_نص_ليتيرال": "flynt.utils.utils.is_str_literal",
    "فلينت_وتيلس_وتيلس_ونيكود_يسكاب_طبّق": "flynt.utils.utils.unicode_escape_map",
    "فلينت_وتيلس_وتيلس_يحتوي_كومينت": "flynt.utils.utils.contains_comment",
    "فلينت_يكسيبتيونس_فلينت_استثناء": "flynt.exceptions.FlyntException",
    "فلينت_يكسيبتيونس_كونفيرسيون_ريفوسيد": "flynt.exceptions.ConversionRefused",
    "فلينت_يكسيبتيونس_نص_يمبيدينج_تو_ديب": "flynt.exceptions.StringEmbeddingTooDeep",
}

FLYNT_CONSTS = {
    "فلينت_ترانسفورم_بيرسينت_ترانسفورمير_بريفيكس_GROUP": "flynt.transform.percent_transformer.PREFIX_GROUP",
    "فلينت_ترانسفورم_بيرسينت_ترانسفورمير_فورمات_GROUP": "flynt.transform.percent_transformer.FORMAT_GROUP",
    "فلينت_ترانسفورم_بيرسينت_ترانسفورمير_فورمات_GROUP_MATCH": "flynt.transform.percent_transformer.FORMAT_GROUP_MATCH",
    "فلينت_ترانسفورم_بيرسينت_ترانسفورمير_فورماتس": "flynt.transform.percent_transformer.FORMATS",
}

IMPORT_MODULES = ['flynt', 'flynt.api', 'flynt.candidates.ast_call_candidates', 'flynt.candidates.ast_chunk', 'flynt.candidates.ast_percent_candidates', 'flynt.cli', 'flynt.code_editor', 'flynt.exceptions', 'flynt.linting.fstr_lint', 'flynt.state', 'flynt.static_join.candidates', 'flynt.static_join.transformer', 'flynt.static_join.utils', 'flynt.string_concat.candidates', 'flynt.string_concat.string_in_string', 'flynt.string_concat.transformer', 'flynt.transform.FstringifyTransformer', 'flynt.transform.format_call_transforms', 'flynt.transform.percent_transformer', 'flynt.transform.transform', 'flynt.transform.util', 'flynt.utils.format', 'flynt.utils.pyproject_finder', 'flynt.utils.utils']
IMPORT_CHECK = r"(?<![\w.])(?:flynt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLYNT_HELP = [
    "# flynt - مكتبة flynt للغة APL",
]

_FLYNT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flynt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLYNT_CONSTS:
        return FLYNT_CONSTS[word]
    if word in FLYNT_FUNCS:
        return FLYNT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLYNT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLYNT_TOKEN.sub(_flynt_replace, text)
