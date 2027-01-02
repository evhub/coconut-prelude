#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x913ffdd8

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Language/Python/Version2/Parser.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.Python.Version2.Parser: a parser of Python 2.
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
from prelude.Language.Python.Common.ParserUtils import addTrailer  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import alternatives  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import checkArguments  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import commonAssignments  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import commonComparisons  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import commonProducts  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import commonRules  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import makeComprehension  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import makeDictionary  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import makeExprList  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import makeParser  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import makeSet  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import makeStarParam  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import makeStarStarParam  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import makeTupleOrExpr  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import makeTupleParam  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import operators  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import parseWith  #10 (line in Coconut source)
from prelude.Language.Python.Common.ParserUtils import spans  #10 (line in Coconut source)
from prelude.Language.Python.Common.SrcLocation import SrcSpan  #16 (line in Coconut source)
from prelude.Language.Python.Common.SrcLocation import getSpan  #16 (line in Coconut source)
from prelude.Language.Python.Common.SrcLocation import spanning  #16 (line in Coconut source)
from prelude.Language.Python.Common.Token import Token  #17 (line in Coconut source)
from prelude.Language.Python.Version2.Lexer import version2  #18 (line in Coconut source)
from prelude.Text.Happy import Parser  #19 (line in Coconut source)
from prelude.Text.Happy import Rules  #19 (line in Coconut source)


@_coconut_tco  #22 (line in Coconut source)
def _makePrint(  #22 (line in Coconut source)
    chevron: bool,  #23 (line in Coconut source)
    t: Token,  #24 (line in Coconut source)
    es: _coconut.typing.Sequence[T.Any],  #25 (line in Coconut source)
    comma: _coconut.typing.Optional[Token]  #26 (line in Coconut source)
    ) -> Statement[SrcSpan]:  #27 (line in Coconut source)
    return _coconut_tail_call_of(Print)(  #28 (line in Coconut source)
        chevron, es, comma is not None, spans(t, es, *([] if comma is None else [comma,])))  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_makePrint)  #22 (line in Coconut source)


@_coconut_tco  #33 (line in Coconut source)
def _for(t: Token, xs: _coconut.typing.Sequence[Expr[SrcSpan]], e: Expr[SrcSpan], x: T.Any) -> CompFor[SrcSpan]:  #33 (line in Coconut source)
    return _coconut_tail_call_of(CompFor)(False, xs, e, x, spans(t, e, x))  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_for)  #33 (line in Coconut source)


if TYPE_CHECKING:  #37 (line in Coconut source)
    @_coconut_tco  #37 (line in Coconut source)
    def _tuple_param(opening: Token, xs: _coconut.typing.Sequence[AnyParamTuple[SrcSpan]], comma: _coconut.typing.Optional[Token], closing: Token) -> AnyParamTuple[SrcSpan]:  #37 (line in Coconut source)
        """(a, b) as a parameter, or only a name that's in parentheses."""  #37 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #45 (line in Coconut source)
        _coconut_case_item_0 = xs  #45 (line in Coconut source)
        if comma is None and _coconut.bool():  #45 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #45 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 1  #45 (line in Coconut source)
            x = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #45 (line in Coconut source)
            return x  #45 (line in Coconut source)
        return ParamTuple(xs, spanning(opening, closing))  #46 (line in Coconut source)


else:  #37 (line in Coconut source)
    @_coconut_tco  #37 (line in Coconut source)
    @_coconut_match_params('3 opening, xs, comma, closing', {"opening": 'Token', "xs": '_coconut.typing.Sequence[AnyParamTuple[SrcSpan]]', "comma": '_coconut.typing.Optional[Token]', "closing": 'Token', "return": 'AnyParamTuple[SrcSpan]'})  #37 (line in Coconut source)
    def _tuple_param(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #37 (line in Coconut source)
        """(a, b) as a parameter, or only a name that's in parentheses."""  #37 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #37 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #37 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #37 (line in Coconut source)
        if not _coconut_match_check_0:  #45 (line in Coconut source)
            if _coconut_match_args_len == 4:  #45 (line in Coconut source)
                if _coconut_match_args[2] is None:  #45 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #45 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 1):  #45 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_0[0]  #45 (line in Coconut source)
                        if not _coconut_match_kwargs:  #45 (line in Coconut source)
                            _coconut_match_check_0 = True  #45 (line in Coconut source)
            if _coconut_match_check_0:  #45 (line in Coconut source)
                x = _coconut_match_set_name_x  #45 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #45 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [x], None, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #45 (line in Coconut source)

                return x  #45 (line in Coconut source)

        if not _coconut_match_check_0:  #46 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("opening" not in _coconut_match_kwargs) and ("xs" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("closing" in _coconut_match_kwargs)):  #46 (line in Coconut source)
                _coconut_match_set_name_opening = _coconut_match_args[0]  #46 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_args[1]  #46 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("closing")  #46 (line in Coconut source)
                _coconut_match_set_name_closing = _coconut_match_temp_1  #46 (line in Coconut source)
                if not _coconut_match_kwargs:  #46 (line in Coconut source)
                    _coconut_match_check_0 = True  #46 (line in Coconut source)
            if _coconut_match_check_0:  #46 (line in Coconut source)
                opening = _coconut_match_set_name_opening  #46 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #46 (line in Coconut source)
                closing = _coconut_match_set_name_closing  #46 (line in Coconut source)

                return _coconut_tail_call_of(ParamTuple)(xs, spanning(opening, closing))  #46 (line in Coconut source)



        if _coconut_match_check_0 is False:  #37 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tuple_param', _coconut_match_args, _coconut_match_kwargs)  #37 (line in Coconut source)




_RULES: Rules = {  #49 (line in Coconut source)
    **commonRules,  #50 (line in Coconut source)
    "small_stmt": alternatives(  #51 (line in Coconut source)
        "expr_stmt", "print_stmt", "del_stmt", "pass_stmt", "flow_stmt", "import_stmt",  #52 (line in Coconut source)
        "global_stmt", "exec_stmt", "assert_stmt"),  #53 (line in Coconut source)
    "compound_stmt": alternatives(  #55 (line in Coconut source)
        "if_stmt",  #56 (line in Coconut source)
        "while_stmt",  #57 (line in Coconut source)
        "for_stmt",  #58 (line in Coconut source)
        "try_stmt",  #59 (line in Coconut source)
        "with_stmt",  #60 (line in Coconut source)
        "definition",  #61 (line in Coconut source)
        "decorated"),  #62 (line in Coconut source)
    "definition": alternatives("classdef", "funcdef"),  #64 (line in Coconut source)
    "funcdef": [(  #65 (line in Coconut source)
            "def name 'LPAR' opt_varargslist 'RPAR' 'COLON' suite",  #67 (line in Coconut source)
            lambda t, name, params, body: Fun(  #68 (line in Coconut source)
                name, params, nothing, body, spanning(t, body))),],  #69 (line in Coconut source)
    "varargs_param": [  #73 (line in Coconut source)
        ("STAR name", lambda t, x: makeStarParam(t, Just((x, nothing)))),  #74 (line in Coconut source)
        ("DOUBLESTAR name", lambda t, x: makeStarStarParam(t, (x, nothing))),  #75 (line in Coconut source)
        ("tuple_param optional_default", makeTupleParam)],  #76 (line in Coconut source)
    "tuple_param": [  #78 (line in Coconut source)
        ("name", lambda x: ParamTupleName(x, getSpan(x))),  #79 (line in Coconut source)
        ("LPAR sepBy(tuple_param, COMMA) opt_comma RPAR", _tuple_param)],  #80 (line in Coconut source)
    "assigned": alternatives("testlist"),  #82 (line in Coconut source)
    "value": alternatives("yield_or_test_list"),  #83 (line in Coconut source)
    "augassign": operators(commonAssignments),  #84 (line in Coconut source)
    "print_stmt": [  #85 (line in Coconut source)
        ("print", lambda t: _makePrint(False, t, [], None)),  #86 (line in Coconut source)
        ("print sepBy(test, COMMA) opt_comma", _coconut_partial(_makePrint, False)),  #87 (line in Coconut source)
        ("print 'RIGHTSHIFT' sepBy(test, COMMA) opt_comma", _coconut_partial(_makePrint, True))],  #88 (line in Coconut source)
    "return_stmt": [("return opt(testlist)", lambda t, e: Return(e, spanning(t, e))),],  #90 (line in Coconut source)
    "raise_stmt": [(  #91 (line in Coconut source)
            "raise opt(pair(test, opt(pair(after(COMMA, test), opt(after(COMMA, test))))))",  #93 (line in Coconut source)
            lambda t, e: Raise(RaiseV2(e), spanning(t, e))),],  #94 (line in Coconut source)
    "dots": alternatives("DOT"),  #97 (line in Coconut source)
    "exec_stmt": [(  #98 (line in Coconut source)
            "exec expr opt(after(in, pair(test, opt(after(COMMA, test)))))",  #100 (line in Coconut source)
            lambda t, e, scopes: Exec(e, scopes, spans(t, e, scopes))),],  #101 (line in Coconut source)
    "cond": alternatives("test"),  #104 (line in Coconut source)
    "named_test": alternatives("test"),  #105 (line in Coconut source)
    "iterated": alternatives("testlist"),  #106 (line in Coconut source)
    "except_clause": [(  #107 (line in Coconut source)
            "except opt(pair(test, opt(after(one_of(as, COMMA), test))))",  #109 (line in Coconut source)
            lambda t, e: ExceptClause(e, spanning(t, e))),],  #110 (line in Coconut source)
    "class_arguments": [  #113 (line in Coconut source)
        ("", lambda: []),  #114 (line in Coconut source)
        ("'LPAR' 'RPAR'", lambda: []), (  #115 (line in Coconut source)
            "'LPAR' sepOptEndBy(test, COMMA) 'RPAR'",  #117 (line in Coconut source)
            lambda es: [ArgExpr(e, getSpan(e)) for e in es])],  #118 (line in Coconut source)
    "test_no_cond": alternatives("or_test", "old_lambdef"),  #121 (line in Coconut source)
    "old_lambdef": [(  #122 (line in Coconut source)
            "lambda opt_varargslist 'COLON' test_no_cond",  #124 (line in Coconut source)
            lambda t, params, e: Lambda(params, e, spanning(t, e))),],  #125 (line in Coconut source)
    # What a list comprehension goes through can be a few things with commas
    # between them, but not only one with a comma after it:
    "testlist_safe": [  #130 (line in Coconut source)
        ("test_no_cond", ident), (  #131 (line in Coconut source)
            "test_no_cond 'COMMA' test_no_cond more(test_no_cond) opt_comma",  #133 (line in Coconut source)
            lambda e1, e2, es, comma: makeTupleOrExpr([e1, e2, *es], comma))],  #134 (line in Coconut source)
    "comp_op": operators({**commonComparisons, "NOTEQUALV2": NotEqualsV2}),  #137 (line in Coconut source)
    "mult_div_mod_op": operators(commonProducts),  #138 (line in Coconut source)
    "primary": [("atom many0(trailer)", addTrailer),],  #139 (line in Coconut source)
    "atom": [  #140 (line in Coconut source)
        *commonRules["atom"],  #141 (line in Coconut source)
        ("LONGINTEGER", lambda t: LongInt(t.token_integer, t.token_literal, getSpan(t))), (  #142 (line in Coconut source)
            "BACKQUOTE sepBy(test, COMMA) BACKQUOTE",  #144 (line in Coconut source)
            lambda t1, es, t2: StringConversion(  #145 (line in Coconut source)
                makeTupleOrExpr(es, None), spanning(t1, t2)))],  #146 (line in Coconut source)
    "list_contents": [("testlist", ident), ("test list_for", makeComprehension)],  #150 (line in Coconut source)
    "testlist_comp": [("testlist", ident), ("test comp_for", makeComprehension)],  #151 (line in Coconut source)
    "subscript": [  #152 (line in Coconut source)
        ("ELLIPSIS", lambda t: SliceEllipsis(getSpan(t))),  #153 (line in Coconut source)
        ("test", lambda e: SliceExpr(e, getSpan(e))),  #154 (line in Coconut source)
        ("slice", ident)],  #155 (line in Coconut source)
    "exprlist": [("sepBy(expr, COMMA) opt_comma", makeExprList),],  #157 (line in Coconut source)
    "dictorsetmaker": [  #158 (line in Coconut source)
        ("dict_mapping dict_rest", makeDictionary),  #159 (line in Coconut source)
        ("test set_rest", makeSet)],  #160 (line in Coconut source)
    "dict_rest": [  #162 (line in Coconut source)
        ("comp_for", ident),  #163 (line in Coconut source)
        ("more(dict_mapping) opt_comma", lambda xs, _: xs)],  #164 (line in Coconut source)
    "set_rest": [  #166 (line in Coconut source)
        ("comp_for", ident),  #167 (line in Coconut source)
        ("more(test) opt_comma", lambda xs, _: xs)],  #168 (line in Coconut source)
    "arglist": [("sepOptEndBy(argument, COMMA)", _coconut_complex_partial(checkArguments, {1: False}, 2, ())),],  #170 (line in Coconut source)
    "comp_for": [("for exprlist 'in' or_test opt(comp_iter)", _for),],  #171 (line in Coconut source)
    "list_for": [("for exprlist 'in' testlist_safe opt(list_iter)", _for),],  #172 (line in Coconut source)
    "list_iter": [  #173 (line in Coconut source)
        ("list_for", lambda x: IterFor(x, getSpan(x))),  #174 (line in Coconut source)
        ("list_if", lambda x: IterIf(x, getSpan(x)))],  #175 (line in Coconut source)
    "list_if": [  #177 (line in Coconut source)
        ("if test_no_cond opt(list_iter)", lambda t, e, x: CompIf(e, x, spans(t, e, x))),],  #178 (line in Coconut source)
    "yieldarg": [("testlist", YieldExpr),]}  #180 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)


@memoize()  #184 (line in Coconut source)
@_coconut_tco  #185 (line in Coconut source)
@_coconut_lazy_annotated  #185 (line in Coconut source)
def _parser() -> Parser[T.Any]:  #185 (line in Coconut source)
    """The parser, which takes a moment to make, so only when it's needed."""  #186 (line in Coconut source)
    return _coconut_tail_call_of(makeParser)(_RULES)  #187 (line in Coconut source)



@_coconut_tco  #190 (line in Coconut source)
def _parse(  #190 (line in Coconut source)
    start: str,  #191 (line in Coconut source)
    source: str,  #192 (line in Coconut source)
    srcName: str  #193 (line in Coconut source)
    ) -> Either[ParseError, (_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[Token]])]:  #194 (line in Coconut source)
    return _coconut_tail_call_of(parseWith)(version2, _parser(), start, source, srcName)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #190 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def parseModule(  #198 (line in Coconut source)
    source: str,  #199 (line in Coconut source)
    srcName: str  #200 (line in Coconut source)
    ) -> Either[ParseError, (_coconut.typing.Tuple[Module[SrcSpan], _coconut.typing.Sequence[Token]])]:  #201 (line in Coconut source)
    """
    parseModule :: String -> String -> Either ParseError (ModuleSpan, [Token])
    -- a whole file, from its source and what it's called, with its comments
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(_parse)("file_input", source, srcName)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseModule)  #198 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def parseStmt(  #209 (line in Coconut source)
    source: str,  #210 (line in Coconut source)
    srcName: str  #211 (line in Coconut source)
    ) -> Either[ParseError, (_coconut.typing.Tuple[_coconut.typing.Sequence[Statement[SrcSpan]], _coconut.typing.Sequence[Token]])]:  #212 (line in Coconut source)
    """
    parseStmt :: String -> String -> Either ParseError ([StatementSpan], [Token])
    -- a line of statements, or one with others in it
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(_parse)("single_input", source, srcName)  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseStmt)  #209 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def parseExpr(  #220 (line in Coconut source)
    source: str,  #221 (line in Coconut source)
    srcName: str  #222 (line in Coconut source)
    ) -> Either[ParseError, (_coconut.typing.Tuple[Expr[SrcSpan], _coconut.typing.Sequence[Token]])]:  #223 (line in Coconut source)
    """
    parseExpr :: String -> String -> Either ParseError (ExprSpan, [Token])
    """  #226 (line in Coconut source)
    return _coconut_tail_call_of(_parse)("eval_input", source, srcName)  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseExpr)  #220 (line in Coconut source)


__all__ = ["parseExpr", "parseModule", "parseStmt"]  #230 (line in Coconut source)
