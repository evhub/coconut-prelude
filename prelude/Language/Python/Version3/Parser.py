#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd785a9bc

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Language/Python/Version3/Parser.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.Python.Version3.Parser: a parser of Python 3.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.types import Either  #7 (line in Coconut source)
from prelude.base.types import Just  #7 (line in Coconut source)
from prelude.base.types import nothing  #7 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Language.Python.Common.AST")  # NOQA (most of it is used)  #8 (line in Coconut source)
from prelude.Language.Python.Common.AST import *  # NOQA (most of it is used)  #8 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (most of it is used)  #8 (line in Coconut source)
from prelude.Language.Python.Common.ParseError import ParseError  #9 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import alternatives  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import addTrailer  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import checkArguments  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import checkParameters  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import commonAssignments  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import commonComparisons  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import commonProducts  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import commonRules  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import makeAnnAssignment  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import makeComprehension  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import makeDictionary  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import makeExprList  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import makeParam  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import makeParser  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import makeSet  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import makeStarParam  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import makeStarStarParam  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import makeTupleOrExpr  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import operators  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import parseWith  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import spans  #10 (line in Coconut source)
from prelude.Language.Python.Common.SrcLocation import SrcSpan  #16 (line in Coconut source)
from prelude.Language.Python.Common.SrcLocation import getSpan  #16 (line in Coconut source)
from prelude.Language.Python.Common.SrcLocation import spanning  #16 (line in Coconut source)
from prelude.Language.Python.Common.Token import Token  #17 (line in Coconut source)
from prelude.Language.Python.Version3.Lexer import version3  #18 (line in Coconut source)
from prelude.Text.Happy import Parser  #19 (line in Coconut source)
from prelude.Text.Happy import Rules  #19 (line in Coconut source)

_RULES: Rules = {  #21 (line in Coconut source)
    **commonRules,  #22 (line in Coconut source)
    "small_stmt": alternatives(  #23 (line in Coconut source)
        "expr_stmt", "del_stmt", "pass_stmt", "flow_stmt", "import_stmt", "global_stmt",  #24 (line in Coconut source)
        "nonlocal_stmt", "assert_stmt"),  #25 (line in Coconut source)
    "compound_stmt": alternatives(  #27 (line in Coconut source)
        "if_stmt", "while_stmt", "for_stmt", "try_stmt", "with_stmt", "definition",  #28 (line in Coconut source)
        "decorated", "async_stmt"),  #29 (line in Coconut source)
    "definition": alternatives("classdef", "funcdef", "async_funcdef"),  #31 (line in Coconut source)
    "funcdef": [(  #32 (line in Coconut source)
            "def name parameters opt(after(RARROW, test)) 'COLON' suite",  #34 (line in Coconut source)
            lambda t, name, params, result, body: Fun(  #35 (line in Coconut source)
                name, params, result, body, spanning(t, body))),],  #36 (line in Coconut source)
    "async_funcdef": [("async funcdef", lambda t, x: AsyncFun(x, spanning(t, x))),],  #40 (line in Coconut source)
    "async_stmt": [  #41 (line in Coconut source)
        ("async with_stmt", lambda t, x: AsyncWith(x, spanning(t, x))),  #42 (line in Coconut source)
        ("async for_stmt", lambda t, x: AsyncFor(x, spanning(t, x)))],  #43 (line in Coconut source)
    "parameters": [  #45 (line in Coconut source)
        ("'LPAR' 'RPAR'", lambda: []),  #46 (line in Coconut source)
        ("'LPAR' sepOptEndBy(typed_param, COMMA) 'RPAR'", checkParameters)],  #47 (line in Coconut source)
    "typed_param": [  #49 (line in Coconut source)
        ("typed_name optional_default", makeParam),  #50 (line in Coconut source)
        ("STAR opt(typed_name)", makeStarParam),  #51 (line in Coconut source)
        ("DOUBLESTAR typed_name", makeStarStarParam),  #52 (line in Coconut source)
        ("SLASH", lambda t: EndPositionalOnly(getSpan(t)))],  #53 (line in Coconut source)
    "typed_name": [("pair(name, opt(after(COLON, test)))", ident),],  #55 (line in Coconut source)
    "varargs_param": [  #56 (line in Coconut source)
        ("STAR", lambda t: makeStarParam(t, nothing)),  #57 (line in Coconut source)
        ("STAR name", lambda t, x: makeStarParam(t, Just((x, nothing)))),  #58 (line in Coconut source)
        ("DOUBLESTAR name", lambda t, x: makeStarStarParam(t, (x, nothing))),  #59 (line in Coconut source)
        ("name optional_default", lambda x, e: makeParam((x, nothing), e)),  #60 (line in Coconut source)
        ("SLASH", lambda t: EndPositionalOnly(getSpan(t)))],  #61 (line in Coconut source)
    "assigned": alternatives("testlist_star_expr"),  #63 (line in Coconut source)
    "value": alternatives("yield_expr", "testlist_star_expr"),  #64 (line in Coconut source)
    "expr_stmt": [  #65 (line in Coconut source)
        *commonRules["expr_stmt"],  #66 (line in Coconut source)
        ("assigned annassign", makeAnnAssignment)],  #67 (line in Coconut source)
    "annassign": [("'COLON' test opt(after(EQUAL, value))", (_coconut_comma_op)),],  #69 (line in Coconut source)
    "testlist_star_expr": [  #70 (line in Coconut source)
        ("sepBy(one_of(test, star_expr), COMMA) opt_comma", makeTupleOrExpr),],  #71 (line in Coconut source)
    "augassign": operators({**commonAssignments, "ATEQUAL": MatrixMultAssign}),  #73 (line in Coconut source)
    "return_stmt": [  #74 (line in Coconut source)
        ("return opt(testlist_star_expr)", lambda t, e: Return(e, spanning(t, e))),],  #75 (line in Coconut source)
    "raise_stmt": [(  #77 (line in Coconut source)
            "raise opt(pair(test, opt(after(from, test))))",  #79 (line in Coconut source)
            lambda t, e: Raise(RaiseV3(e), spanning(t, e))),],  #80 (line in Coconut source)
    "dots": alternatives("DOT", "ELLIPSIS"),  #83 (line in Coconut source)
    "nonlocal_stmt": [  #84 (line in Coconut source)
        ("nonlocal sepBy(name, COMMA)", lambda t, xs: NonLocal(xs, spanning(t, xs))),],  #85 (line in Coconut source)
    "cond": alternatives("named_test"),  #87 (line in Coconut source)
    "named_test": [  #88 (line in Coconut source)
        ("test", ident),  #89 (line in Coconut source)
        ("name 'COLONEQUAL' test", lambda x, e: NamedExpr(x, e, spanning(x, e)))],  #90 (line in Coconut source)
    "iterated": alternatives("testlist_star_expr"),  #92 (line in Coconut source)
    "except_clause": [(  #93 (line in Coconut source)
            "except opt(pair(test, opt(after(as, test))))",  #95 (line in Coconut source)
            lambda t, e: ExceptClause(e, spanning(t, e))),],  #96 (line in Coconut source)
    "class_arguments": alternatives("opt_paren_arg_list"),  #99 (line in Coconut source)
    "test_no_cond": [  #100 (line in Coconut source)
        *alternatives("or_test", "lambdef_nocond"),  #101 (line in Coconut source)
        ("name 'COLONEQUAL' or_test", lambda x, e: NamedExpr(x, e, spanning(x, e)))],  #102 (line in Coconut source)
    "lambdef_nocond": [(  #104 (line in Coconut source)
            "lambda opt_varargslist 'COLON' test_no_cond",  #106 (line in Coconut source)
            lambda t, params, e: Lambda(params, e, spanning(t, e))),],  #107 (line in Coconut source)
    "comp_op": operators(commonComparisons),  #110 (line in Coconut source)
    "star_expr": [("STAR expr", lambda t, e: Starred(e, spanning(t, e))),],  #111 (line in Coconut source)
    "mult_div_mod_op": operators({**commonProducts, "AT": MatrixMult}),  #112 (line in Coconut source)
    "primary": [  #113 (line in Coconut source)
        ("atom many0(trailer)", addTrailer), (  #114 (line in Coconut source)
            "await atom many0(trailer)",  #116 (line in Coconut source)
            lambda t, e, fs: Await(addTrailer(e, fs), spans(t, addTrailer(e, fs))))],  #117 (line in Coconut source)
    "atom": [  #120 (line in Coconut source)
        *commonRules["atom"],  #121 (line in Coconut source)
        ("ELLIPSIS", lambda t: Ellipsis_(getSpan(t))),  #122 (line in Coconut source)
        ("None", lambda t: None_(getSpan(t))),  #123 (line in Coconut source)
        ("True", lambda t: Bool(True, getSpan(t))),  #124 (line in Coconut source)
        ("False", lambda t: Bool(False, getSpan(t)))],  #125 (line in Coconut source)
    "list_contents": alternatives("testlist_comp"),  #127 (line in Coconut source)
    "testlist_comp": [  #128 (line in Coconut source)
        ("sepBy(one_of(named_test, star_expr), COMMA) opt_comma", makeTupleOrExpr),  #129 (line in Coconut source)
        ("one_of(named_test, star_expr) comp_for", makeComprehension)],  #130 (line in Coconut source)
    "subscript": [  #132 (line in Coconut source)
        ("one_of(named_test, star_expr)", lambda e: SliceExpr(e, getSpan(e))),  #133 (line in Coconut source)
        ("slice", ident)],  #134 (line in Coconut source)
    "exprlist": [("sepBy(one_of(expr, star_expr), COMMA) opt_comma", makeExprList),],  #136 (line in Coconut source)
    "dictorsetmaker": [  #137 (line in Coconut source)
        ("dict_entry dict_rest", makeDictionary),  #138 (line in Coconut source)
        ("one_of(named_test, star_expr) set_rest", makeSet)],  #139 (line in Coconut source)
    "dict_entry": [("dict_mapping", ident), ("'DOUBLESTAR' expr", DictUnpacking)],  #141 (line in Coconut source)
    "dict_rest": [("comp_for", ident), ("more(dict_entry) opt_comma", lambda xs, _: xs)],  #142 (line in Coconut source)
    "set_rest": [  #143 (line in Coconut source)
        ("comp_for", ident),  #144 (line in Coconut source)
        ("more(one_of(named_test, star_expr)) opt_comma", lambda xs, _: xs)],  #145 (line in Coconut source)
    "arglist": [("sepOptEndBy(argument, COMMA)", _coconut_complex_partial(checkArguments, {1: True}, 2, ())),],  #147 (line in Coconut source)
    "comp_for": [(  #148 (line in Coconut source)
            "for exprlist 'in' or_test opt(comp_iter)",  #150 (line in Coconut source)
            lambda t, xs, e, x: CompFor(False, xs, e, x, spans(t, e, x))), (  #151 (line in Coconut source)
            "async 'for' exprlist 'in' or_test opt(comp_iter)",  #154 (line in Coconut source)
            lambda t, xs, e, x: CompFor(True, xs, e, x, spans(t, e, x)))],  #155 (line in Coconut source)
    "yieldarg": [  #158 (line in Coconut source)
        ("from test", lambda t, e: YieldFrom(e, spanning(t, e))),  #159 (line in Coconut source)
        ("testlist_star_expr", YieldExpr)]}  #160 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #21 (line in Coconut source)


@memoize()  #165 (line in Coconut source)
@_coconut_tco  #166 (line in Coconut source)
@_coconut_lazy_annotated  #166 (line in Coconut source)
def _parser() -> Parser[T.Any]:  #166 (line in Coconut source)
    """The parser, which takes a moment to make, so only when it's needed."""  #167 (line in Coconut source)
    return _coconut_tail_call_of(makeParser)(_RULES)  #168 (line in Coconut source)



@_coconut_tco  #171 (line in Coconut source)
def _parse(  #171 (line in Coconut source)
    start: str,  #172 (line in Coconut source)
    source: str,  #173 (line in Coconut source)
    srcName: str  #174 (line in Coconut source)
    ) -> Either[ParseError, (_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[Token]])]:  #175 (line in Coconut source)
    return _coconut_tail_call_of(parseWith)(version3, _parser(), start, source, srcName)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #171 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def parseModule(  #179 (line in Coconut source)
    source: str,  #180 (line in Coconut source)
    srcName: str  #181 (line in Coconut source)
    ) -> Either[ParseError, (_coconut.typing.Tuple[Module[SrcSpan], _coconut.typing.Sequence[Token]])]:  #182 (line in Coconut source)
    """
    parseModule :: String -> String -> Either ParseError (ModuleSpan, [Token])
    -- a whole file, from its source and what it's called, with its comments
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(_parse)("file_input", source, srcName)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseModule)  #179 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def parseStmt(  #190 (line in Coconut source)
    source: str,  #191 (line in Coconut source)
    srcName: str  #192 (line in Coconut source)
    ) -> Either[ParseError, (_coconut.typing.Tuple[_coconut.typing.Sequence[Statement[SrcSpan]], _coconut.typing.Sequence[Token]])]:  #193 (line in Coconut source)
    """
    parseStmt :: String -> String -> Either ParseError ([StatementSpan], [Token])
    -- a line of statements, or one with others in it
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(_parse)("single_input", source, srcName)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseStmt)  #190 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def parseExpr(  #201 (line in Coconut source)
    source: str,  #202 (line in Coconut source)
    srcName: str  #203 (line in Coconut source)
    ) -> Either[ParseError, (_coconut.typing.Tuple[Expr[SrcSpan], _coconut.typing.Sequence[Token]])]:  #204 (line in Coconut source)
    """
    parseExpr :: String -> String -> Either ParseError (ExprSpan, [Token])
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(_parse)("eval_input", source, srcName)  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseExpr)  #201 (line in Coconut source)


__all__ = ["parseExpr", "parseModule", "parseStmt"]  #211 (line in Coconut source)
