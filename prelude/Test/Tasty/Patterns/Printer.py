#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf767cf5d

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../../prelude-source/Test/Tasty/Patterns/Printer.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Tasty.Patterns.Printer: writing patterns, in awk's syntax.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



from prelude.Test.Tasty.Patterns.Types import Expr  #5 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import IntLit  #5 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import NF  #5 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Add  #5 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Sub  #5 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Neg  #5 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Not  #5 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import And  #5 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import LT  #5 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import GT  #5 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import LE  #5 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import GE  #5 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import EQ  #5 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import NE  #5 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Or  #5 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Concat  #5 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Match  #5 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import NoMatch  #5 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import Field  #5 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import StringLit  #5 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import If  #5 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import ERE  #5 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import ToUpperFn  #5 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import ToLowerFn  #5 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import LengthFn  #5 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import MatchFn  #5 (line in Coconut source)
from prelude.Test.Tasty.Patterns.Types import SubstrFn  #5 (line in Coconut source)


@_coconut_tco  #11 (line in Coconut source)
def printAwkExpr(e: Expr) -> str:  #11 (line in Coconut source)
    """
    printAwkExpr :: Expr -> String
    -- what parseAwkExpr reads
    """  #15 (line in Coconut source)
    return _coconut_tail_call_of(_print)(0, e)  #16 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printAwkExpr)  #11 (line in Coconut source)


def _parens(cond: bool, text: str) -> str:  #19 (line in Coconut source)
    return f"({text})" if cond else text  #19 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parens)  #19 (line in Coconut source)


@_coconut_tco  #22 (line in Coconut source)
def _infix(p: int, level: int, x: Expr, op: str, y: Expr) -> str:  #22 (line in Coconut source)
    return _coconut_tail_call_of(_parens)(p >= level, _print(level, x) + op + _print(level, y))  #23 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_infix)  #22 (line in Coconut source)


def _call(name: str, *args: _coconut.typing.Optional[Expr]) -> str:  #26 (line in Coconut source)
    return f"{name}({','.join((_print(0, x) for x in args if x is not None))})"  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call)  #26 (line in Coconut source)


@_coconut_tco  #29 (line in Coconut source)
def _escaped(end: str, text: str) -> str:  #29 (line in Coconut source)
    return _coconut_tail_call_of(text.replace("\\", "\\\\").replace)(end, "\\" + end)  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_escaped)  #29 (line in Coconut source)


if TYPE_CHECKING:  #32 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    def _print(p: int, e: Expr) -> str:  #32 (line in Coconut source)
        """An expression, in parentheses if it binds no tighter than p."""  #32 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #32 (line in Coconut source)
            if _coconut.isinstance(e, _coconut.unhandled_data_type(NF, 0)[0] or NF) or _coconut.isinstance(e, _coconut.unhandled_data_type(IntLit, 1)[0] or IntLit) or _coconut.isinstance(e, _coconut.unhandled_data_type(StringLit, 1)[0] or StringLit) or _coconut.isinstance(e, _coconut.unhandled_data_type(ERE, 1)[0] or ERE) or _coconut.isinstance(e, _coconut.unhandled_data_type(Field, 1)[0] or Field) or _coconut.isinstance(e, _coconut.unhandled_data_type(Neg, 1)[0] or Neg) or _coconut.isinstance(e, _coconut.unhandled_data_type(Not, 1)[0] or Not) or _coconut.isinstance(e, _coconut.unhandled_data_type(Add, 2)[0] or Add) or _coconut.isinstance(e, _coconut.unhandled_data_type(Sub, 2)[0] or Sub) or _coconut.isinstance(e, _coconut.unhandled_data_type(Concat, 2)[0] or Concat) or _coconut.isinstance(e, _coconut.unhandled_data_type(LT, 2)[0] or LT) or _coconut.isinstance(e, _coconut.unhandled_data_type(LE, 2)[0] or LE) or _coconut.isinstance(e, _coconut.unhandled_data_type(GT, 2)[0] or GT) or _coconut.isinstance(e, _coconut.unhandled_data_type(GE, 2)[0] or GE) or _coconut.isinstance(e, _coconut.unhandled_data_type(EQ, 2)[0] or EQ) or _coconut.isinstance(e, _coconut.unhandled_data_type(NE, 2)[0] or NE) or _coconut.isinstance(e, _coconut.unhandled_data_type(Match, 2)[0] or Match) or _coconut.isinstance(e, _coconut.unhandled_data_type(NoMatch, 2)[0] or NoMatch) or _coconut.isinstance(e, _coconut.unhandled_data_type(And, 2)[0] or And) or _coconut.isinstance(e, _coconut.unhandled_data_type(Or, 2)[0] or Or) or _coconut.isinstance(e, _coconut.unhandled_data_type(If, 3)[0] or If) or _coconut.isinstance(e, _coconut.unhandled_data_type(ToUpperFn, 1)[0] or ToUpperFn) or _coconut.isinstance(e, _coconut.unhandled_data_type(ToLowerFn, 1)[0] or ToLowerFn) or _coconut.isinstance(e, _coconut.unhandled_data_type(LengthFn, 1)[0] or LengthFn) or _coconut.isinstance(e, _coconut.unhandled_data_type(MatchFn, 2)[0] or MatchFn) or _coconut.isinstance(e, _coconut.unhandled_data_type(SubstrFn, 3)[0] or SubstrFn):  #32 (line in Coconut source)
                pass  #32 (line in Coconut source)
            else:  #32 (line in Coconut source)
                _coconut.match_must_be_total(e)  #32 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, NF, 'NF', 0)  # type: _coconut_matched_fields  #35 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, IntLit, 'IntLit', 1)  # type: _coconut_matched_fields  #36 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, StringLit, 'StringLit', 1)  # type: _coconut_matched_fields  #37 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, ERE, 'ERE', 1)  # type: _coconut_matched_fields  #38 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Field, 'Field', 1)  # type: _coconut_matched_fields  #39 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Neg, 'Neg', 1)  # type: _coconut_matched_fields  #40 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Not, 'Not', 1)  # type: _coconut_matched_fields  #41 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Add, 'Add', 2)  # type: _coconut_matched_fields  #42 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Sub, 'Sub', 2)  # type: _coconut_matched_fields  #43 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Concat, 'Concat', 2)  # type: _coconut_matched_fields  #44 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, LT, 'LT', 2)  # type: _coconut_matched_fields  #45 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, LE, 'LE', 2)  # type: _coconut_matched_fields  #46 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, GT, 'GT', 2)  # type: _coconut_matched_fields  #47 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, GE, 'GE', 2)  # type: _coconut_matched_fields  #48 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, EQ, 'EQ', 2)  # type: _coconut_matched_fields  #49 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, NE, 'NE', 2)  # type: _coconut_matched_fields  #50 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, Match, 'Match', 2)  # type: _coconut_matched_fields  #51 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, NoMatch, 'NoMatch', 2)  # type: _coconut_matched_fields  #52 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, And, 'And', 2)  # type: _coconut_matched_fields  #53 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, Or, 'Or', 2)  # type: _coconut_matched_fields  #54 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, If, 'If', 3)  # type: _coconut_matched_fields  #55 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, ToUpperFn, 'ToUpperFn', 1)  # type: _coconut_matched_fields  #56 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, ToLowerFn, 'ToLowerFn', 1)  # type: _coconut_matched_fields  #57 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, LengthFn, 'LengthFn', 1)  # type: _coconut_matched_fields  #58 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, MatchFn, 'MatchFn', 2)  # type: _coconut_matched_fields  #59 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, SubstrFn, 'SubstrFn', 3)  # type: _coconut_matched_fields  #60 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(NF, _coconut.typing.cast(NF, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #35 (line in Coconut source)
        if _coconut.is_instance(e, _coconut_case_instance_0):  #35 (line in Coconut source)
            return "NF"  #35 (line in Coconut source)
        if _coconut.isinstance(e, IntLit):  #36 (line in Coconut source)
            n = _coconut.fields_of(IntLit)(e)[0]  #36 (line in Coconut source)
            return str(n)  #36 (line in Coconut source)
        if _coconut.isinstance(e, StringLit):  #37 (line in Coconut source)
            s = _coconut.fields_of(StringLit)(e)[0]  #37 (line in Coconut source)
            return '"' + _escaped('"', s) + '"'  #37 (line in Coconut source)
        if _coconut.isinstance(e, ERE):  #38 (line in Coconut source)
            _coconut_case_pattern_0 = _coconut.fields_of(ERE)(e)[0]  #38 (line in Coconut source)
            return "/" + _escaped("/", _coconut_case_pattern_0) + "/"  #38 (line in Coconut source)
        if _coconut.isinstance(e, Field):  #39 (line in Coconut source)
            _coconut_case_x_0 = _coconut.fields_of(Field)(e)[0]  #39 (line in Coconut source)
            return _parens(p >= 9, "$" + _print(9, _coconut_case_x_0))  #39 (line in Coconut source)
        if _coconut.isinstance(e, Neg):  #40 (line in Coconut source)
            _coconut_case_x_1 = _coconut.fields_of(Neg)(e)[0]  #40 (line in Coconut source)
            return _parens(p >= 6, "-" + _print(8, _coconut_case_x_1))  #40 (line in Coconut source)
        if _coconut.isinstance(e, Not):  #41 (line in Coconut source)
            _coconut_case_x_2 = _coconut.fields_of(Not)(e)[0]  #41 (line in Coconut source)
            return _parens(p >= 8, "!" + _print(8, _coconut_case_x_2))  #41 (line in Coconut source)
        if _coconut.isinstance(e, Add):  #42 (line in Coconut source)
            _coconut_case_x_3 = _coconut.fields_of(Add)(e)[0]  #42 (line in Coconut source)
            _coconut_case_y_0 = _coconut.fields_of(Add)(e)[1]  #42 (line in Coconut source)
            return _infix(p, 7, _coconut_case_x_3, "+", _coconut_case_y_0)  #42 (line in Coconut source)
        if _coconut.isinstance(e, Sub):  #43 (line in Coconut source)
            _coconut_case_x_4 = _coconut.fields_of(Sub)(e)[0]  #43 (line in Coconut source)
            _coconut_case_y_1 = _coconut.fields_of(Sub)(e)[1]  #43 (line in Coconut source)
            return _infix(p, 7, _coconut_case_x_4, "-", _coconut_case_y_1)  #43 (line in Coconut source)
        if _coconut.isinstance(e, Concat):  #44 (line in Coconut source)
            _coconut_case_x_5 = _coconut.fields_of(Concat)(e)[0]  #44 (line in Coconut source)
            _coconut_case_y_2 = _coconut.fields_of(Concat)(e)[1]  #44 (line in Coconut source)
            return _infix(p, 6, _coconut_case_x_5, " ", _coconut_case_y_2)  #44 (line in Coconut source)
        if _coconut.isinstance(e, LT):  #45 (line in Coconut source)
            _coconut_case_x_6 = _coconut.fields_of(LT)(e)[0]  #45 (line in Coconut source)
            _coconut_case_y_3 = _coconut.fields_of(LT)(e)[1]  #45 (line in Coconut source)
            return _infix(p, 5, _coconut_case_x_6, "<", _coconut_case_y_3)  #45 (line in Coconut source)
        if _coconut.isinstance(e, LE):  #46 (line in Coconut source)
            _coconut_case_x_7 = _coconut.fields_of(LE)(e)[0]  #46 (line in Coconut source)
            _coconut_case_y_4 = _coconut.fields_of(LE)(e)[1]  #46 (line in Coconut source)
            return _infix(p, 5, _coconut_case_x_7, "<=", _coconut_case_y_4)  #46 (line in Coconut source)
        if _coconut.isinstance(e, GT):  #47 (line in Coconut source)
            _coconut_case_x_8 = _coconut.fields_of(GT)(e)[0]  #47 (line in Coconut source)
            _coconut_case_y_5 = _coconut.fields_of(GT)(e)[1]  #47 (line in Coconut source)
            return _infix(p, 5, _coconut_case_x_8, ">", _coconut_case_y_5)  #47 (line in Coconut source)
        if _coconut.isinstance(e, GE):  #48 (line in Coconut source)
            _coconut_case_x_9 = _coconut.fields_of(GE)(e)[0]  #48 (line in Coconut source)
            _coconut_case_y_6 = _coconut.fields_of(GE)(e)[1]  #48 (line in Coconut source)
            return _infix(p, 5, _coconut_case_x_9, ">=", _coconut_case_y_6)  #48 (line in Coconut source)
        if _coconut.isinstance(e, EQ):  #49 (line in Coconut source)
            _coconut_case_x_10 = _coconut.fields_of(EQ)(e)[0]  #49 (line in Coconut source)
            _coconut_case_y_7 = _coconut.fields_of(EQ)(e)[1]  #49 (line in Coconut source)
            return _infix(p, 5, _coconut_case_x_10, "==", _coconut_case_y_7)  #49 (line in Coconut source)
        if _coconut.isinstance(e, NE):  #50 (line in Coconut source)
            _coconut_case_x_11 = _coconut.fields_of(NE)(e)[0]  #50 (line in Coconut source)
            _coconut_case_y_8 = _coconut.fields_of(NE)(e)[1]  #50 (line in Coconut source)
            return _infix(p, 5, _coconut_case_x_11, "!=", _coconut_case_y_8)  #50 (line in Coconut source)
        if _coconut.isinstance(e, Match):  #51 (line in Coconut source)
            _coconut_case_x_12 = _coconut.fields_of(Match)(e)[0]  #51 (line in Coconut source)
            _coconut_case_pattern_1 = _coconut.fields_of(Match)(e)[1]  #51 (line in Coconut source)
            return _infix(p, 4, _coconut_case_x_12, "~", ERE(_coconut_case_pattern_1))  #51 (line in Coconut source)
        if _coconut.isinstance(e, NoMatch):  #52 (line in Coconut source)
            _coconut_case_x_13 = _coconut.fields_of(NoMatch)(e)[0]  #52 (line in Coconut source)
            _coconut_case_pattern_2 = _coconut.fields_of(NoMatch)(e)[1]  #52 (line in Coconut source)
            return _infix(p, 4, _coconut_case_x_13, "!~", ERE(_coconut_case_pattern_2))  #52 (line in Coconut source)
        if _coconut.isinstance(e, And):  #53 (line in Coconut source)
            _coconut_case_x_14 = _coconut.fields_of(And)(e)[0]  #53 (line in Coconut source)
            _coconut_case_y_9 = _coconut.fields_of(And)(e)[1]  #53 (line in Coconut source)
            return _infix(p, 2, _coconut_case_x_14, "&&", _coconut_case_y_9)  #53 (line in Coconut source)
        if _coconut.isinstance(e, Or):  #54 (line in Coconut source)
            _coconut_case_x_15 = _coconut.fields_of(Or)(e)[0]  #54 (line in Coconut source)
            _coconut_case_y_10 = _coconut.fields_of(Or)(e)[1]  #54 (line in Coconut source)
            return _infix(p, 1, _coconut_case_x_15, "||", _coconut_case_y_10)  #54 (line in Coconut source)
        if _coconut.isinstance(e, If):  #55 (line in Coconut source)
            cond = _coconut.fields_of(If)(e)[0]  #55 (line in Coconut source)
            _coconut_case_x_16 = _coconut.fields_of(If)(e)[1]  #55 (line in Coconut source)
            _coconut_case_y_11 = _coconut.fields_of(If)(e)[2]  #55 (line in Coconut source)
            return f"({_print(0, cond)}?{_print(0, _coconut_case_x_16)}:{_print(0, _coconut_case_y_11)})"  #55 (line in Coconut source)
        if _coconut.isinstance(e, ToUpperFn):  #56 (line in Coconut source)
            _coconut_case_x_17 = _coconut.fields_of(ToUpperFn)(e)[0]  #56 (line in Coconut source)
            return _call("toupper", _coconut_case_x_17)  #56 (line in Coconut source)
        if _coconut.isinstance(e, ToLowerFn):  #57 (line in Coconut source)
            _coconut_case_x_18 = _coconut.fields_of(ToLowerFn)(e)[0]  #57 (line in Coconut source)
            return _call("tolower", _coconut_case_x_18)  #57 (line in Coconut source)
        if _coconut.isinstance(e, LengthFn):  #58 (line in Coconut source)
            _coconut_case_x_19 = _coconut.fields_of(LengthFn)(e)[0]  #58 (line in Coconut source)
            return _call("length", _coconut_case_x_19)  #58 (line in Coconut source)
        if _coconut.isinstance(e, MatchFn):  #59 (line in Coconut source)
            _coconut_case_x_20 = _coconut.fields_of(MatchFn)(e)[0]  #59 (line in Coconut source)
            _coconut_case_pattern_3 = _coconut.fields_of(MatchFn)(e)[1]  #59 (line in Coconut source)
            return _call("match", _coconut_case_x_20, ERE(_coconut_case_pattern_3))  #59 (line in Coconut source)
        if _coconut.isinstance(e, SubstrFn):  #60 (line in Coconut source)
            _coconut_case_x_21 = _coconut.fields_of(SubstrFn)(e)[0]  #60 (line in Coconut source)
            start = _coconut.fields_of(SubstrFn)(e)[1]  #60 (line in Coconut source)
            length = _coconut.fields_of(SubstrFn)(e)[2]  #60 (line in Coconut source)
            return _call("substr", _coconut_case_x_21, start, length)  #60 (line in Coconut source)


        raise _coconut.NotImplementedError  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    @_coconut_match_params('2 p, e', {"p": 'int', "e": 'Expr', "return": 'str'})  #33 (line in Coconut source)
    def _print(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #32 (line in Coconut source)
        """An expression, in parentheses if it binds no tighter than p."""  #32 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #32 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #32 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #32 (line in Coconut source)
        if not _coconut_match_check_0:  #35 (line in Coconut source)
            if _coconut_match_args_len == 2:  #35 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #35 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, NF):  #35 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, NF, 'NF', 0)  # type: _coconut_matched_fields  #35 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #35 (line in Coconut source)
                        if not _coconut_match_kwargs:  #35 (line in Coconut source)
                            _coconut_match_check_0 = True  #35 (line in Coconut source)
            if _coconut_match_check_0:  #35 (line in Coconut source)

                return "NF"  #35 (line in Coconut source)

        if not _coconut_match_check_0:  #36 (line in Coconut source)
            if _coconut_match_args_len == 2:  #36 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #36 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, IntLit):  #36 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, IntLit, 'IntLit', 1)  # type: _coconut_matched_fields  #36 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #36 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_3[0]  #36 (line in Coconut source)
                        if not _coconut_match_kwargs:  #36 (line in Coconut source)
                            _coconut_match_check_0 = True  #36 (line in Coconut source)
            if _coconut_match_check_0:  #36 (line in Coconut source)
                n = _coconut_match_set_name_n  #36 (line in Coconut source)

                return str(n)  #36 (line in Coconut source)

        if not _coconut_match_check_0:  #37 (line in Coconut source)
            if _coconut_match_args_len == 2:  #37 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #37 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, StringLit):  #37 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, StringLit, 'StringLit', 1)  # type: _coconut_matched_fields  #37 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #37 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_5[0]  #37 (line in Coconut source)
                        if not _coconut_match_kwargs:  #37 (line in Coconut source)
                            _coconut_match_check_0 = True  #37 (line in Coconut source)
            if _coconut_match_check_0:  #37 (line in Coconut source)
                s = _coconut_match_set_name_s  #37 (line in Coconut source)

                return '"' + _escaped('"', s) + '"'  #37 (line in Coconut source)

        if not _coconut_match_check_0:  #38 (line in Coconut source)
            if _coconut_match_args_len == 2:  #38 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #38 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, ERE):  #38 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, ERE, 'ERE', 1)  # type: _coconut_matched_fields  #38 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #38 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_7[0]  #38 (line in Coconut source)
                        if not _coconut_match_kwargs:  #38 (line in Coconut source)
                            _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #38 (line in Coconut source)

                return "/" + _escaped("/", pattern) + "/"  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #39 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #39 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #39 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Field):  #39 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Field, 'Field', 1)  # type: _coconut_matched_fields  #39 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #39 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9[0]  #39 (line in Coconut source)
                        if not _coconut_match_kwargs:  #39 (line in Coconut source)
                            _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                p = _coconut_match_set_name_p  #39 (line in Coconut source)
                x = _coconut_match_set_name_x  #39 (line in Coconut source)

                return _coconut_tail_call_of(_parens)(p >= 9, "$" + _print(9, x))  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #40 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #40 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #40 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Neg):  #40 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Neg, 'Neg', 1)  # type: _coconut_matched_fields  #40 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #40 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11[0]  #40 (line in Coconut source)
                        if not _coconut_match_kwargs:  #40 (line in Coconut source)
                            _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                p = _coconut_match_set_name_p  #40 (line in Coconut source)
                x = _coconut_match_set_name_x  #40 (line in Coconut source)

                return _coconut_tail_call_of(_parens)(p >= 6, "-" + _print(8, x))  #40 (line in Coconut source)

        if not _coconut_match_check_0:  #41 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #41 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #41 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #41 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Not):  #41 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Not, 'Not', 1)  # type: _coconut_matched_fields  #41 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #41 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_13[0]  #41 (line in Coconut source)
                        if not _coconut_match_kwargs:  #41 (line in Coconut source)
                            _coconut_match_check_0 = True  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)
                p = _coconut_match_set_name_p  #41 (line in Coconut source)
                x = _coconut_match_set_name_x  #41 (line in Coconut source)

                return _coconut_tail_call_of(_parens)(p >= 8, "!" + _print(8, x))  #41 (line in Coconut source)

        if not _coconut_match_check_0:  #42 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #42 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #42 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #42 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Add):  #42 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Add, 'Add', 2)  # type: _coconut_matched_fields  #42 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #42 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15[0]  #42 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_15[1]  #42 (line in Coconut source)
                        if not _coconut_match_kwargs:  #42 (line in Coconut source)
                            _coconut_match_check_0 = True  #42 (line in Coconut source)
            if _coconut_match_check_0:  #42 (line in Coconut source)
                p = _coconut_match_set_name_p  #42 (line in Coconut source)
                x = _coconut_match_set_name_x  #42 (line in Coconut source)
                y = _coconut_match_set_name_y  #42 (line in Coconut source)

                return _coconut_tail_call_of(_infix)(p, 7, x, "+", y)  #42 (line in Coconut source)

        if not _coconut_match_check_0:  #43 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #43 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #43 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #43 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Sub):  #43 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Sub, 'Sub', 2)  # type: _coconut_matched_fields  #43 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #43 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_17[0]  #43 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_17[1]  #43 (line in Coconut source)
                        if not _coconut_match_kwargs:  #43 (line in Coconut source)
                            _coconut_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)
                p = _coconut_match_set_name_p  #43 (line in Coconut source)
                x = _coconut_match_set_name_x  #43 (line in Coconut source)
                y = _coconut_match_set_name_y  #43 (line in Coconut source)

                return _coconut_tail_call_of(_infix)(p, 7, x, "-", y)  #43 (line in Coconut source)

        if not _coconut_match_check_0:  #44 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #44 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #44 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #44 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Concat):  #44 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Concat, 'Concat', 2)  # type: _coconut_matched_fields  #44 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #44 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_19[0]  #44 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_19[1]  #44 (line in Coconut source)
                        if not _coconut_match_kwargs:  #44 (line in Coconut source)
                            _coconut_match_check_0 = True  #44 (line in Coconut source)
            if _coconut_match_check_0:  #44 (line in Coconut source)
                p = _coconut_match_set_name_p  #44 (line in Coconut source)
                x = _coconut_match_set_name_x  #44 (line in Coconut source)
                y = _coconut_match_set_name_y  #44 (line in Coconut source)

                return _coconut_tail_call_of(_infix)(p, 6, x, " ", y)  #44 (line in Coconut source)

        if not _coconut_match_check_0:  #45 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #45 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #45 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #45 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, LT):  #45 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, LT, 'LT', 2)  # type: _coconut_matched_fields  #45 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #45 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_21[0]  #45 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_21[1]  #45 (line in Coconut source)
                        if not _coconut_match_kwargs:  #45 (line in Coconut source)
                            _coconut_match_check_0 = True  #45 (line in Coconut source)
            if _coconut_match_check_0:  #45 (line in Coconut source)
                p = _coconut_match_set_name_p  #45 (line in Coconut source)
                x = _coconut_match_set_name_x  #45 (line in Coconut source)
                y = _coconut_match_set_name_y  #45 (line in Coconut source)

                return _coconut_tail_call_of(_infix)(p, 5, x, "<", y)  #45 (line in Coconut source)

        if not _coconut_match_check_0:  #46 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #46 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #46 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #46 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, LE):  #46 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, LE, 'LE', 2)  # type: _coconut_matched_fields  #46 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #46 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_23[0]  #46 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_23[1]  #46 (line in Coconut source)
                        if not _coconut_match_kwargs:  #46 (line in Coconut source)
                            _coconut_match_check_0 = True  #46 (line in Coconut source)
            if _coconut_match_check_0:  #46 (line in Coconut source)
                p = _coconut_match_set_name_p  #46 (line in Coconut source)
                x = _coconut_match_set_name_x  #46 (line in Coconut source)
                y = _coconut_match_set_name_y  #46 (line in Coconut source)

                return _coconut_tail_call_of(_infix)(p, 5, x, "<=", y)  #46 (line in Coconut source)

        if not _coconut_match_check_0:  #47 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #47 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #47 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1]  #47 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, GT):  #47 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, GT, 'GT', 2)  # type: _coconut_matched_fields  #47 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #47 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_25[0]  #47 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_25[1]  #47 (line in Coconut source)
                        if not _coconut_match_kwargs:  #47 (line in Coconut source)
                            _coconut_match_check_0 = True  #47 (line in Coconut source)
            if _coconut_match_check_0:  #47 (line in Coconut source)
                p = _coconut_match_set_name_p  #47 (line in Coconut source)
                x = _coconut_match_set_name_x  #47 (line in Coconut source)
                y = _coconut_match_set_name_y  #47 (line in Coconut source)

                return _coconut_tail_call_of(_infix)(p, 5, x, ">", y)  #47 (line in Coconut source)

        if not _coconut_match_check_0:  #48 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #48 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #48 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1]  #48 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, GE):  #48 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, GE, 'GE', 2)  # type: _coconut_matched_fields  #48 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #48 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_27[0]  #48 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_27[1]  #48 (line in Coconut source)
                        if not _coconut_match_kwargs:  #48 (line in Coconut source)
                            _coconut_match_check_0 = True  #48 (line in Coconut source)
            if _coconut_match_check_0:  #48 (line in Coconut source)
                p = _coconut_match_set_name_p  #48 (line in Coconut source)
                x = _coconut_match_set_name_x  #48 (line in Coconut source)
                y = _coconut_match_set_name_y  #48 (line in Coconut source)

                return _coconut_tail_call_of(_infix)(p, 5, x, ">=", y)  #48 (line in Coconut source)

        if not _coconut_match_check_0:  #49 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #49 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #49 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #49 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, EQ):  #49 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, EQ, 'EQ', 2)  # type: _coconut_matched_fields  #49 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #49 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_29[0]  #49 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_29[1]  #49 (line in Coconut source)
                        if not _coconut_match_kwargs:  #49 (line in Coconut source)
                            _coconut_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                p = _coconut_match_set_name_p  #49 (line in Coconut source)
                x = _coconut_match_set_name_x  #49 (line in Coconut source)
                y = _coconut_match_set_name_y  #49 (line in Coconut source)

                return _coconut_tail_call_of(_infix)(p, 5, x, "==", y)  #49 (line in Coconut source)

        if not _coconut_match_check_0:  #50 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #50 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #50 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1]  #50 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, NE):  #50 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, NE, 'NE', 2)  # type: _coconut_matched_fields  #50 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #50 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_31[0]  #50 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_31[1]  #50 (line in Coconut source)
                        if not _coconut_match_kwargs:  #50 (line in Coconut source)
                            _coconut_match_check_0 = True  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)
                p = _coconut_match_set_name_p  #50 (line in Coconut source)
                x = _coconut_match_set_name_x  #50 (line in Coconut source)
                y = _coconut_match_set_name_y  #50 (line in Coconut source)

                return _coconut_tail_call_of(_infix)(p, 5, x, "!=", y)  #50 (line in Coconut source)

        if not _coconut_match_check_0:  #51 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #51 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #51 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1]  #51 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Match):  #51 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, Match, 'Match', 2)  # type: _coconut_matched_fields  #51 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #51 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_33[0]  #51 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_33[1]  #51 (line in Coconut source)
                        if not _coconut_match_kwargs:  #51 (line in Coconut source)
                            _coconut_match_check_0 = True  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)
                p = _coconut_match_set_name_p  #51 (line in Coconut source)
                x = _coconut_match_set_name_x  #51 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #51 (line in Coconut source)

                return _coconut_tail_call_of(_infix)(p, 4, x, "~", ERE(pattern))  #51 (line in Coconut source)

        if not _coconut_match_check_0:  #52 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #52 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #52 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1]  #52 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, NoMatch):  #52 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, NoMatch, 'NoMatch', 2)  # type: _coconut_matched_fields  #52 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #52 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_35[0]  #52 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_35[1]  #52 (line in Coconut source)
                        if not _coconut_match_kwargs:  #52 (line in Coconut source)
                            _coconut_match_check_0 = True  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)
                p = _coconut_match_set_name_p  #52 (line in Coconut source)
                x = _coconut_match_set_name_x  #52 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #52 (line in Coconut source)

                return _coconut_tail_call_of(_infix)(p, 4, x, "!~", ERE(pattern))  #52 (line in Coconut source)

        if not _coconut_match_check_0:  #53 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #53 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #53 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1]  #53 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, And):  #53 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, And, 'And', 2)  # type: _coconut_matched_fields  #53 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #53 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_37[0]  #53 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_37[1]  #53 (line in Coconut source)
                        if not _coconut_match_kwargs:  #53 (line in Coconut source)
                            _coconut_match_check_0 = True  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)
                p = _coconut_match_set_name_p  #53 (line in Coconut source)
                x = _coconut_match_set_name_x  #53 (line in Coconut source)
                y = _coconut_match_set_name_y  #53 (line in Coconut source)

                return _coconut_tail_call_of(_infix)(p, 2, x, "&&", y)  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #54 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #54 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #54 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1]  #54 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, Or):  #54 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, Or, 'Or', 2)  # type: _coconut_matched_fields  #54 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #54 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_39[0]  #54 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_39[1]  #54 (line in Coconut source)
                        if not _coconut_match_kwargs:  #54 (line in Coconut source)
                            _coconut_match_check_0 = True  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)
                p = _coconut_match_set_name_p  #54 (line in Coconut source)
                x = _coconut_match_set_name_x  #54 (line in Coconut source)
                y = _coconut_match_set_name_y  #54 (line in Coconut source)

                return _coconut_tail_call_of(_infix)(p, 1, x, "||", y)  #54 (line in Coconut source)

        if not _coconut_match_check_0:  #55 (line in Coconut source)
            if _coconut_match_args_len == 2:  #55 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1]  #55 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, If):  #55 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, If, 'If', 3)  # type: _coconut_matched_fields  #55 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #55 (line in Coconut source)
                        _coconut_match_set_name_cond = _coconut_match_temp_41[0]  #55 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_41[1]  #55 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_41[2]  #55 (line in Coconut source)
                        if not _coconut_match_kwargs:  #55 (line in Coconut source)
                            _coconut_match_check_0 = True  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)
                cond = _coconut_match_set_name_cond  #55 (line in Coconut source)
                x = _coconut_match_set_name_x  #55 (line in Coconut source)
                y = _coconut_match_set_name_y  #55 (line in Coconut source)

                return f"({_print(0, cond)}?{_print(0, x)}:{_print(0, y)})"  #55 (line in Coconut source)

        if not _coconut_match_check_0:  #56 (line in Coconut source)
            if _coconut_match_args_len == 2:  #56 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1]  #56 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, ToUpperFn):  #56 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_42, ToUpperFn, 'ToUpperFn', 1)  # type: _coconut_matched_fields  #56 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #56 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_43[0]  #56 (line in Coconut source)
                        if not _coconut_match_kwargs:  #56 (line in Coconut source)
                            _coconut_match_check_0 = True  #56 (line in Coconut source)
            if _coconut_match_check_0:  #56 (line in Coconut source)
                x = _coconut_match_set_name_x  #56 (line in Coconut source)

                return _coconut_tail_call_of(_call)("toupper", x)  #56 (line in Coconut source)

        if not _coconut_match_check_0:  #57 (line in Coconut source)
            if _coconut_match_args_len == 2:  #57 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1]  #57 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, ToLowerFn):  #57 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, ToLowerFn, 'ToLowerFn', 1)  # type: _coconut_matched_fields  #57 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #57 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_45[0]  #57 (line in Coconut source)
                        if not _coconut_match_kwargs:  #57 (line in Coconut source)
                            _coconut_match_check_0 = True  #57 (line in Coconut source)
            if _coconut_match_check_0:  #57 (line in Coconut source)
                x = _coconut_match_set_name_x  #57 (line in Coconut source)

                return _coconut_tail_call_of(_call)("tolower", x)  #57 (line in Coconut source)

        if not _coconut_match_check_0:  #58 (line in Coconut source)
            if _coconut_match_args_len == 2:  #58 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1]  #58 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, LengthFn):  #58 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_46, LengthFn, 'LengthFn', 1)  # type: _coconut_matched_fields  #58 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #58 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_47[0]  #58 (line in Coconut source)
                        if not _coconut_match_kwargs:  #58 (line in Coconut source)
                            _coconut_match_check_0 = True  #58 (line in Coconut source)
            if _coconut_match_check_0:  #58 (line in Coconut source)
                x = _coconut_match_set_name_x  #58 (line in Coconut source)

                return _coconut_tail_call_of(_call)("length", x)  #58 (line in Coconut source)

        if not _coconut_match_check_0:  #59 (line in Coconut source)
            if _coconut_match_args_len == 2:  #59 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1]  #59 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, MatchFn):  #59 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_48, MatchFn, 'MatchFn', 2)  # type: _coconut_matched_fields  #59 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #59 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_49[0]  #59 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_49[1]  #59 (line in Coconut source)
                        if not _coconut_match_kwargs:  #59 (line in Coconut source)
                            _coconut_match_check_0 = True  #59 (line in Coconut source)
            if _coconut_match_check_0:  #59 (line in Coconut source)
                x = _coconut_match_set_name_x  #59 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #59 (line in Coconut source)

                return _coconut_tail_call_of(_call)("match", x, ERE(pattern))  #59 (line in Coconut source)

        if not _coconut_match_check_0:  #60 (line in Coconut source)
            if _coconut_match_args_len == 2:  #60 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1]  #60 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, SubstrFn):  #60 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_50, SubstrFn, 'SubstrFn', 3)  # type: _coconut_matched_fields  #60 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #60 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_51[0]  #60 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_51[1]  #60 (line in Coconut source)
                        _coconut_match_set_name_length = _coconut_match_temp_51[2]  #60 (line in Coconut source)
                        if not _coconut_match_kwargs:  #60 (line in Coconut source)
                            _coconut_match_check_0 = True  #60 (line in Coconut source)
            if _coconut_match_check_0:  #60 (line in Coconut source)
                x = _coconut_match_set_name_x  #60 (line in Coconut source)
                start = _coconut_match_set_name_start  #60 (line in Coconut source)
                length = _coconut_match_set_name_length  #60 (line in Coconut source)

                return _coconut_tail_call_of(_call)("substr", x, start, length)  #60 (line in Coconut source)



        if _coconut_match_check_0 is False:  #32 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _print:', _coconut_match_args, _coconut_match_kwargs)  #32 (line in Coconut source)




__all__ = [  #63 (line in Coconut source)
    "printAwkExpr",]  #64 (line in Coconut source)
