#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd53c8f2a

# Compiled with Coconut version 3.4.0-post_dev75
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
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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


@_coconut_tco  #29 (line in Coconut source)
def printAwkExpr(e: Expr) -> str:  #29 (line in Coconut source)
    """
    printAwkExpr :: Expr -> String
    -- what parseAwkExpr reads
    """  #33 (line in Coconut source)
    return _coconut_tail_call_of(_print)(0, e)  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printAwkExpr)  #29 (line in Coconut source)


def _parens(cond: bool, text: str) -> str:  #37 (line in Coconut source)
    return f"({text})" if cond else text  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parens)  #37 (line in Coconut source)


@_coconut_tco  #40 (line in Coconut source)
def _infix(p: int, level: int, x: Expr, op: str, y: Expr) -> str:  #40 (line in Coconut source)
    return _coconut_tail_call_of(_parens)(p >= level, _print(level, x) + op + _print(level, y))  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_infix)  #40 (line in Coconut source)


def _call(name: str, *args: _coconut.typing.Optional[Expr]) -> str:  #44 (line in Coconut source)
    return (f"{name}({','.join((_print(0, x) for x in args if x is not None))})")  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call)  #44 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def _escaped(end: str, text: str) -> str:  #49 (line in Coconut source)
    return _coconut_tail_call_of(text.replace("\\", "\\\\").replace)(  #49 (line in Coconut source)
        end, "\\" + end)  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_escaped)  #49 (line in Coconut source)


if TYPE_CHECKING:  #54 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    def _print(p: int, e: Expr) -> str:  #54 (line in Coconut source)
        """An expression, in parentheses if it binds no tighter than p."""  #54 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #54 (line in Coconut source)
            if _coconut.isinstance(e, _coconut.unhandled_data_type(NF, 0)[0] or NF) or _coconut.isinstance(e, _coconut.unhandled_data_type(IntLit, 1)[0] or IntLit) or _coconut.isinstance(e, _coconut.unhandled_data_type(StringLit, 1)[0] or StringLit) or _coconut.isinstance(e, _coconut.unhandled_data_type(ERE, 1)[0] or ERE) or _coconut.isinstance(e, _coconut.unhandled_data_type(Field, 1)[0] or Field) or _coconut.isinstance(e, _coconut.unhandled_data_type(Neg, 1)[0] or Neg) or _coconut.isinstance(e, _coconut.unhandled_data_type(Not, 1)[0] or Not) or _coconut.isinstance(e, _coconut.unhandled_data_type(Add, 2)[0] or Add) or _coconut.isinstance(e, _coconut.unhandled_data_type(Sub, 2)[0] or Sub) or _coconut.isinstance(e, _coconut.unhandled_data_type(Concat, 2)[0] or Concat) or _coconut.isinstance(e, _coconut.unhandled_data_type(LT, 2)[0] or LT) or _coconut.isinstance(e, _coconut.unhandled_data_type(LE, 2)[0] or LE) or _coconut.isinstance(e, _coconut.unhandled_data_type(GT, 2)[0] or GT) or _coconut.isinstance(e, _coconut.unhandled_data_type(GE, 2)[0] or GE) or _coconut.isinstance(e, _coconut.unhandled_data_type(EQ, 2)[0] or EQ) or _coconut.isinstance(e, _coconut.unhandled_data_type(NE, 2)[0] or NE) or _coconut.isinstance(e, _coconut.unhandled_data_type(Match, 2)[0] or Match) or _coconut.isinstance(e, _coconut.unhandled_data_type(NoMatch, 2)[0] or NoMatch) or _coconut.isinstance(e, _coconut.unhandled_data_type(And, 2)[0] or And) or _coconut.isinstance(e, _coconut.unhandled_data_type(Or, 2)[0] or Or) or _coconut.isinstance(e, _coconut.unhandled_data_type(If, 3)[0] or If) or _coconut.isinstance(e, _coconut.unhandled_data_type(ToUpperFn, 1)[0] or ToUpperFn) or _coconut.isinstance(e, _coconut.unhandled_data_type(ToLowerFn, 1)[0] or ToLowerFn) or _coconut.isinstance(e, _coconut.unhandled_data_type(LengthFn, 1)[0] or LengthFn) or _coconut.isinstance(e, _coconut.unhandled_data_type(MatchFn, 2)[0] or MatchFn) or _coconut.isinstance(e, _coconut.unhandled_data_type(SubstrFn, 3)[0] or SubstrFn):  #54 (line in Coconut source)
                pass  #54 (line in Coconut source)
            else:  #54 (line in Coconut source)
                _coconut.match_must_be_total(e)  #54 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, NF, 'NF', 0)  # type: _coconut_matched_fields  #57 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, IntLit, 'IntLit', 1)  # type: _coconut_matched_fields  #58 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, StringLit, 'StringLit', 1)  # type: _coconut_matched_fields  #59 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, ERE, 'ERE', 1)  # type: _coconut_matched_fields  #60 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Field, 'Field', 1)  # type: _coconut_matched_fields  #61 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Neg, 'Neg', 1)  # type: _coconut_matched_fields  #62 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Not, 'Not', 1)  # type: _coconut_matched_fields  #63 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Add, 'Add', 2)  # type: _coconut_matched_fields  #64 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Sub, 'Sub', 2)  # type: _coconut_matched_fields  #65 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Concat, 'Concat', 2)  # type: _coconut_matched_fields  #66 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, LT, 'LT', 2)  # type: _coconut_matched_fields  #67 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, LE, 'LE', 2)  # type: _coconut_matched_fields  #68 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, GT, 'GT', 2)  # type: _coconut_matched_fields  #69 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, GE, 'GE', 2)  # type: _coconut_matched_fields  #70 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, EQ, 'EQ', 2)  # type: _coconut_matched_fields  #71 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, NE, 'NE', 2)  # type: _coconut_matched_fields  #72 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, Match, 'Match', 2)  # type: _coconut_matched_fields  #73 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, NoMatch, 'NoMatch', 2)  # type: _coconut_matched_fields  #74 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, And, 'And', 2)  # type: _coconut_matched_fields  #75 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, Or, 'Or', 2)  # type: _coconut_matched_fields  #76 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, If, 'If', 3)  # type: _coconut_matched_fields  #77 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, ToUpperFn, 'ToUpperFn', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, ToLowerFn, 'ToLowerFn', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, LengthFn, 'LengthFn', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, MatchFn, 'MatchFn', 2)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, SubstrFn, 'SubstrFn', 3)  # type: _coconut_matched_fields  #82 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(NF, _coconut.typing.cast(NF, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #57 (line in Coconut source)
        if _coconut.is_instance(e, _coconut_case_instance_0):  #57 (line in Coconut source)
            return "NF"  #57 (line in Coconut source)
        if _coconut.isinstance(e, IntLit):  #58 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(IntLit)(e))[0]  #58 (line in Coconut source)
            return str(n)  #58 (line in Coconut source)
        if _coconut.isinstance(e, StringLit):  #59 (line in Coconut source)
            s = _coconut.data_fields_tuple(_coconut.fields_of(StringLit)(e))[0]  #59 (line in Coconut source)
            return '"' + _escaped('"', s) + '"'  #59 (line in Coconut source)
        if _coconut.isinstance(e, ERE):  #60 (line in Coconut source)
            _coconut_case_pattern_0 = _coconut.data_fields_tuple(_coconut.fields_of(ERE)(e))[0]  #60 (line in Coconut source)
            return "/" + _escaped("/", _coconut_case_pattern_0) + "/"  #60 (line in Coconut source)
        if _coconut.isinstance(e, Field):  #61 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Field)(e))[0]  #61 (line in Coconut source)
            return _parens(p >= 9, "$" + _print(9, _coconut_case_x_0))  #61 (line in Coconut source)
        if _coconut.isinstance(e, Neg):  #62 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Neg)(e))[0]  #62 (line in Coconut source)
            return _parens(p >= 6, "-" + _print(8, _coconut_case_x_1))  #62 (line in Coconut source)
        if _coconut.isinstance(e, Not):  #63 (line in Coconut source)
            _coconut_case_x_2 = _coconut.data_fields_tuple(_coconut.fields_of(Not)(e))[0]  #63 (line in Coconut source)
            return _parens(p >= 8, "!" + _print(8, _coconut_case_x_2))  #63 (line in Coconut source)
        if _coconut.isinstance(e, Add):  #64 (line in Coconut source)
            _coconut_case_x_3 = _coconut.data_fields_tuple(_coconut.fields_of(Add)(e))[0]  #64 (line in Coconut source)
            _coconut_case_y_0 = _coconut.data_fields_tuple(_coconut.fields_of(Add)(e))[1]  #64 (line in Coconut source)
            return _infix(p, 7, _coconut_case_x_3, "+", _coconut_case_y_0)  #64 (line in Coconut source)
        if _coconut.isinstance(e, Sub):  #65 (line in Coconut source)
            _coconut_case_x_4 = _coconut.data_fields_tuple(_coconut.fields_of(Sub)(e))[0]  #65 (line in Coconut source)
            _coconut_case_y_1 = _coconut.data_fields_tuple(_coconut.fields_of(Sub)(e))[1]  #65 (line in Coconut source)
            return _infix(p, 7, _coconut_case_x_4, "-", _coconut_case_y_1)  #65 (line in Coconut source)
        if _coconut.isinstance(e, Concat):  #66 (line in Coconut source)
            _coconut_case_x_5 = _coconut.data_fields_tuple(_coconut.fields_of(Concat)(e))[0]  #66 (line in Coconut source)
            _coconut_case_y_2 = _coconut.data_fields_tuple(_coconut.fields_of(Concat)(e))[1]  #66 (line in Coconut source)
            return _infix(p, 6, _coconut_case_x_5, " ", _coconut_case_y_2)  #66 (line in Coconut source)
        if _coconut.isinstance(e, LT):  #67 (line in Coconut source)
            _coconut_case_x_6 = _coconut.data_fields_tuple(_coconut.fields_of(LT)(e))[0]  #67 (line in Coconut source)
            _coconut_case_y_3 = _coconut.data_fields_tuple(_coconut.fields_of(LT)(e))[1]  #67 (line in Coconut source)
            return _infix(p, 5, _coconut_case_x_6, "<", _coconut_case_y_3)  #67 (line in Coconut source)
        if _coconut.isinstance(e, LE):  #68 (line in Coconut source)
            _coconut_case_x_7 = _coconut.data_fields_tuple(_coconut.fields_of(LE)(e))[0]  #68 (line in Coconut source)
            _coconut_case_y_4 = _coconut.data_fields_tuple(_coconut.fields_of(LE)(e))[1]  #68 (line in Coconut source)
            return _infix(p, 5, _coconut_case_x_7, "<=", _coconut_case_y_4)  #68 (line in Coconut source)
        if _coconut.isinstance(e, GT):  #69 (line in Coconut source)
            _coconut_case_x_8 = _coconut.data_fields_tuple(_coconut.fields_of(GT)(e))[0]  #69 (line in Coconut source)
            _coconut_case_y_5 = _coconut.data_fields_tuple(_coconut.fields_of(GT)(e))[1]  #69 (line in Coconut source)
            return _infix(p, 5, _coconut_case_x_8, ">", _coconut_case_y_5)  #69 (line in Coconut source)
        if _coconut.isinstance(e, GE):  #70 (line in Coconut source)
            _coconut_case_x_9 = _coconut.data_fields_tuple(_coconut.fields_of(GE)(e))[0]  #70 (line in Coconut source)
            _coconut_case_y_6 = _coconut.data_fields_tuple(_coconut.fields_of(GE)(e))[1]  #70 (line in Coconut source)
            return _infix(p, 5, _coconut_case_x_9, ">=", _coconut_case_y_6)  #70 (line in Coconut source)
        if _coconut.isinstance(e, EQ):  #71 (line in Coconut source)
            _coconut_case_x_10 = _coconut.data_fields_tuple(_coconut.fields_of(EQ)(e))[0]  #71 (line in Coconut source)
            _coconut_case_y_7 = _coconut.data_fields_tuple(_coconut.fields_of(EQ)(e))[1]  #71 (line in Coconut source)
            return _infix(p, 5, _coconut_case_x_10, "==", _coconut_case_y_7)  #71 (line in Coconut source)
        if _coconut.isinstance(e, NE):  #72 (line in Coconut source)
            _coconut_case_x_11 = _coconut.data_fields_tuple(_coconut.fields_of(NE)(e))[0]  #72 (line in Coconut source)
            _coconut_case_y_8 = _coconut.data_fields_tuple(_coconut.fields_of(NE)(e))[1]  #72 (line in Coconut source)
            return _infix(p, 5, _coconut_case_x_11, "!=", _coconut_case_y_8)  #72 (line in Coconut source)
        if _coconut.isinstance(e, Match):  #73 (line in Coconut source)
            _coconut_case_x_12 = _coconut.data_fields_tuple(_coconut.fields_of(Match)(e))[0]  #73 (line in Coconut source)
            _coconut_case_pattern_1 = _coconut.data_fields_tuple(_coconut.fields_of(Match)(e))[1]  #73 (line in Coconut source)
            return _infix(p, 4, _coconut_case_x_12, "~", ERE(_coconut_case_pattern_1))  #73 (line in Coconut source)
        if _coconut.isinstance(e, NoMatch):  #74 (line in Coconut source)
            _coconut_case_x_13 = _coconut.data_fields_tuple(_coconut.fields_of(NoMatch)(e))[0]  #74 (line in Coconut source)
            _coconut_case_pattern_2 = _coconut.data_fields_tuple(_coconut.fields_of(NoMatch)(e))[1]  #74 (line in Coconut source)
            return _infix(p, 4, _coconut_case_x_13, "!~", ERE(_coconut_case_pattern_2))  #74 (line in Coconut source)
        if _coconut.isinstance(e, And):  #75 (line in Coconut source)
            _coconut_case_x_14 = _coconut.data_fields_tuple(_coconut.fields_of(And)(e))[0]  #75 (line in Coconut source)
            _coconut_case_y_9 = _coconut.data_fields_tuple(_coconut.fields_of(And)(e))[1]  #75 (line in Coconut source)
            return _infix(p, 2, _coconut_case_x_14, "&&", _coconut_case_y_9)  #75 (line in Coconut source)
        if _coconut.isinstance(e, Or):  #76 (line in Coconut source)
            _coconut_case_x_15 = _coconut.data_fields_tuple(_coconut.fields_of(Or)(e))[0]  #76 (line in Coconut source)
            _coconut_case_y_10 = _coconut.data_fields_tuple(_coconut.fields_of(Or)(e))[1]  #76 (line in Coconut source)
            return _infix(p, 1, _coconut_case_x_15, "||", _coconut_case_y_10)  #76 (line in Coconut source)
        if _coconut.isinstance(e, If):  #77 (line in Coconut source)
            cond = _coconut.data_fields_tuple(_coconut.fields_of(If)(e))[0]  #77 (line in Coconut source)
            _coconut_case_x_16 = _coconut.data_fields_tuple(_coconut.fields_of(If)(e))[1]  #77 (line in Coconut source)
            _coconut_case_y_11 = _coconut.data_fields_tuple(_coconut.fields_of(If)(e))[2]  #77 (line in Coconut source)
            return f"({_print(0, cond)}?{_print(0, _coconut_case_x_16)}:{_print(0, _coconut_case_y_11)})"  #77 (line in Coconut source)
        if _coconut.isinstance(e, ToUpperFn):  #78 (line in Coconut source)
            _coconut_case_x_17 = _coconut.data_fields_tuple(_coconut.fields_of(ToUpperFn)(e))[0]  #78 (line in Coconut source)
            return _call("toupper", _coconut_case_x_17)  #78 (line in Coconut source)
        if _coconut.isinstance(e, ToLowerFn):  #79 (line in Coconut source)
            _coconut_case_x_18 = _coconut.data_fields_tuple(_coconut.fields_of(ToLowerFn)(e))[0]  #79 (line in Coconut source)
            return _call("tolower", _coconut_case_x_18)  #79 (line in Coconut source)
        if _coconut.isinstance(e, LengthFn):  #80 (line in Coconut source)
            _coconut_case_x_19 = _coconut.data_fields_tuple(_coconut.fields_of(LengthFn)(e))[0]  #80 (line in Coconut source)
            return _call("length", _coconut_case_x_19)  #80 (line in Coconut source)
        if _coconut.isinstance(e, MatchFn):  #81 (line in Coconut source)
            _coconut_case_x_20 = _coconut.data_fields_tuple(_coconut.fields_of(MatchFn)(e))[0]  #81 (line in Coconut source)
            _coconut_case_pattern_3 = _coconut.data_fields_tuple(_coconut.fields_of(MatchFn)(e))[1]  #81 (line in Coconut source)
            return _call("match", _coconut_case_x_20, ERE(_coconut_case_pattern_3))  #81 (line in Coconut source)
        if _coconut.isinstance(e, SubstrFn):  #82 (line in Coconut source)
            _coconut_case_x_21 = _coconut.data_fields_tuple(_coconut.fields_of(SubstrFn)(e))[0]  #82 (line in Coconut source)
            start = _coconut.data_fields_tuple(_coconut.fields_of(SubstrFn)(e))[1]  #82 (line in Coconut source)
            length = _coconut.data_fields_tuple(_coconut.fields_of(SubstrFn)(e))[2]  #82 (line in Coconut source)
            return _call("substr", _coconut_case_x_21, start, length)  #82 (line in Coconut source)


        raise _coconut.NotImplementedError  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    @_coconut_match_params('2 p, e', {"p": 'int', "e": 'Expr', "return": 'str'})  #54 (line in Coconut source)
    def _print(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #54 (line in Coconut source)
        """An expression, in parentheses if it binds no tighter than p."""  #54 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #54 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #54 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #54 (line in Coconut source)
        if not _coconut_match_check_0:  #57 (line in Coconut source)
            if _coconut_match_args_len == 2:  #57 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #57 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, NF):  #57 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, NF, 'NF', 0)  # type: _coconut_matched_fields  #57 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #57 (line in Coconut source)
                        if not _coconut_match_kwargs:  #57 (line in Coconut source)
                            _coconut_match_check_0 = True  #57 (line in Coconut source)
            if _coconut_match_check_0:  #57 (line in Coconut source)

                return "NF"  #57 (line in Coconut source)

        if not _coconut_match_check_0:  #58 (line in Coconut source)
            if _coconut_match_args_len == 2:  #58 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #58 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, IntLit):  #58 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, IntLit, 'IntLit', 1)  # type: _coconut_matched_fields  #58 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #58 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_3[0]  #58 (line in Coconut source)
                        if not _coconut_match_kwargs:  #58 (line in Coconut source)
                            _coconut_match_check_0 = True  #58 (line in Coconut source)
            if _coconut_match_check_0:  #58 (line in Coconut source)
                n = _coconut_match_set_name_n  #58 (line in Coconut source)

                return str(n)  #58 (line in Coconut source)

        if not _coconut_match_check_0:  #59 (line in Coconut source)
            if _coconut_match_args_len == 2:  #59 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #59 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, StringLit):  #59 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, StringLit, 'StringLit', 1)  # type: _coconut_matched_fields  #59 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #59 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_5[0]  #59 (line in Coconut source)
                        if not _coconut_match_kwargs:  #59 (line in Coconut source)
                            _coconut_match_check_0 = True  #59 (line in Coconut source)
            if _coconut_match_check_0:  #59 (line in Coconut source)
                s = _coconut_match_set_name_s  #59 (line in Coconut source)

                return '"' + _escaped('"', s) + '"'  #59 (line in Coconut source)

        if not _coconut_match_check_0:  #60 (line in Coconut source)
            if _coconut_match_args_len == 2:  #60 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #60 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, ERE):  #60 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, ERE, 'ERE', 1)  # type: _coconut_matched_fields  #60 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #60 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_7[0]  #60 (line in Coconut source)
                        if not _coconut_match_kwargs:  #60 (line in Coconut source)
                            _coconut_match_check_0 = True  #60 (line in Coconut source)
            if _coconut_match_check_0:  #60 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #60 (line in Coconut source)

                return "/" + _escaped("/", pattern) + "/"  #60 (line in Coconut source)

        if not _coconut_match_check_0:  #61 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #61 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #61 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #61 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Field):  #61 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Field, 'Field', 1)  # type: _coconut_matched_fields  #61 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #61 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9[0]  #61 (line in Coconut source)
                        if not _coconut_match_kwargs:  #61 (line in Coconut source)
                            _coconut_match_check_0 = True  #61 (line in Coconut source)
            if _coconut_match_check_0:  #61 (line in Coconut source)
                p = _coconut_match_set_name_p  #61 (line in Coconut source)
                x = _coconut_match_set_name_x  #61 (line in Coconut source)

                return _coconut_tail_call_of(_parens)(p >= 9, "$" + _print(9, x))  #61 (line in Coconut source)

        if not _coconut_match_check_0:  #62 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #62 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #62 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #62 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Neg):  #62 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Neg, 'Neg', 1)  # type: _coconut_matched_fields  #62 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #62 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11[0]  #62 (line in Coconut source)
                        if not _coconut_match_kwargs:  #62 (line in Coconut source)
                            _coconut_match_check_0 = True  #62 (line in Coconut source)
            if _coconut_match_check_0:  #62 (line in Coconut source)
                p = _coconut_match_set_name_p  #62 (line in Coconut source)
                x = _coconut_match_set_name_x  #62 (line in Coconut source)

                return _coconut_tail_call_of(_parens)(p >= 6, "-" + _print(8, x))  #62 (line in Coconut source)

        if not _coconut_match_check_0:  #63 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #63 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #63 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Not):  #63 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Not, 'Not', 1)  # type: _coconut_matched_fields  #63 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #63 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_13[0]  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)
                p = _coconut_match_set_name_p  #63 (line in Coconut source)
                x = _coconut_match_set_name_x  #63 (line in Coconut source)

                return _coconut_tail_call_of(_parens)(p >= 8, "!" + _print(8, x))  #63 (line in Coconut source)

        if not _coconut_match_check_0:  #64 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #64 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #64 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #64 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Add):  #64 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Add, 'Add', 2)  # type: _coconut_matched_fields  #64 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #64 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15[0]  #64 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_15[1]  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_0 = True  #64 (line in Coconut source)
            if _coconut_match_check_0:  #64 (line in Coconut source)
                p = _coconut_match_set_name_p  #64 (line in Coconut source)
                x = _coconut_match_set_name_x  #64 (line in Coconut source)
                y = _coconut_match_set_name_y  #64 (line in Coconut source)

                return _coconut_tail_call_of(_infix)(p, 7, x, "+", y)  #64 (line in Coconut source)

        if not _coconut_match_check_0:  #65 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #65 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #65 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #65 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Sub):  #65 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Sub, 'Sub', 2)  # type: _coconut_matched_fields  #65 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #65 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_17[0]  #65 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_17[1]  #65 (line in Coconut source)
                        if not _coconut_match_kwargs:  #65 (line in Coconut source)
                            _coconut_match_check_0 = True  #65 (line in Coconut source)
            if _coconut_match_check_0:  #65 (line in Coconut source)
                p = _coconut_match_set_name_p  #65 (line in Coconut source)
                x = _coconut_match_set_name_x  #65 (line in Coconut source)
                y = _coconut_match_set_name_y  #65 (line in Coconut source)

                return _coconut_tail_call_of(_infix)(p, 7, x, "-", y)  #65 (line in Coconut source)

        if not _coconut_match_check_0:  #66 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #66 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #66 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #66 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Concat):  #66 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Concat, 'Concat', 2)  # type: _coconut_matched_fields  #66 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #66 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_19[0]  #66 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_19[1]  #66 (line in Coconut source)
                        if not _coconut_match_kwargs:  #66 (line in Coconut source)
                            _coconut_match_check_0 = True  #66 (line in Coconut source)
            if _coconut_match_check_0:  #66 (line in Coconut source)
                p = _coconut_match_set_name_p  #66 (line in Coconut source)
                x = _coconut_match_set_name_x  #66 (line in Coconut source)
                y = _coconut_match_set_name_y  #66 (line in Coconut source)

                return _coconut_tail_call_of(_infix)(p, 6, x, " ", y)  #66 (line in Coconut source)

        if not _coconut_match_check_0:  #67 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #67 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #67 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #67 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, LT):  #67 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, LT, 'LT', 2)  # type: _coconut_matched_fields  #67 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #67 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_21[0]  #67 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_21[1]  #67 (line in Coconut source)
                        if not _coconut_match_kwargs:  #67 (line in Coconut source)
                            _coconut_match_check_0 = True  #67 (line in Coconut source)
            if _coconut_match_check_0:  #67 (line in Coconut source)
                p = _coconut_match_set_name_p  #67 (line in Coconut source)
                x = _coconut_match_set_name_x  #67 (line in Coconut source)
                y = _coconut_match_set_name_y  #67 (line in Coconut source)

                return _coconut_tail_call_of(_infix)(p, 5, x, "<", y)  #67 (line in Coconut source)

        if not _coconut_match_check_0:  #68 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #68 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #68 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #68 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, LE):  #68 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, LE, 'LE', 2)  # type: _coconut_matched_fields  #68 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #68 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_23[0]  #68 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_23[1]  #68 (line in Coconut source)
                        if not _coconut_match_kwargs:  #68 (line in Coconut source)
                            _coconut_match_check_0 = True  #68 (line in Coconut source)
            if _coconut_match_check_0:  #68 (line in Coconut source)
                p = _coconut_match_set_name_p  #68 (line in Coconut source)
                x = _coconut_match_set_name_x  #68 (line in Coconut source)
                y = _coconut_match_set_name_y  #68 (line in Coconut source)

                return _coconut_tail_call_of(_infix)(p, 5, x, "<=", y)  #68 (line in Coconut source)

        if not _coconut_match_check_0:  #69 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #69 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #69 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1]  #69 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, GT):  #69 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, GT, 'GT', 2)  # type: _coconut_matched_fields  #69 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #69 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_25[0]  #69 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_25[1]  #69 (line in Coconut source)
                        if not _coconut_match_kwargs:  #69 (line in Coconut source)
                            _coconut_match_check_0 = True  #69 (line in Coconut source)
            if _coconut_match_check_0:  #69 (line in Coconut source)
                p = _coconut_match_set_name_p  #69 (line in Coconut source)
                x = _coconut_match_set_name_x  #69 (line in Coconut source)
                y = _coconut_match_set_name_y  #69 (line in Coconut source)

                return _coconut_tail_call_of(_infix)(p, 5, x, ">", y)  #69 (line in Coconut source)

        if not _coconut_match_check_0:  #70 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #70 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #70 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1]  #70 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, GE):  #70 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, GE, 'GE', 2)  # type: _coconut_matched_fields  #70 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #70 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_27[0]  #70 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_27[1]  #70 (line in Coconut source)
                        if not _coconut_match_kwargs:  #70 (line in Coconut source)
                            _coconut_match_check_0 = True  #70 (line in Coconut source)
            if _coconut_match_check_0:  #70 (line in Coconut source)
                p = _coconut_match_set_name_p  #70 (line in Coconut source)
                x = _coconut_match_set_name_x  #70 (line in Coconut source)
                y = _coconut_match_set_name_y  #70 (line in Coconut source)

                return _coconut_tail_call_of(_infix)(p, 5, x, ">=", y)  #70 (line in Coconut source)

        if not _coconut_match_check_0:  #71 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #71 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #71 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #71 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, EQ):  #71 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, EQ, 'EQ', 2)  # type: _coconut_matched_fields  #71 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #71 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_29[0]  #71 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_29[1]  #71 (line in Coconut source)
                        if not _coconut_match_kwargs:  #71 (line in Coconut source)
                            _coconut_match_check_0 = True  #71 (line in Coconut source)
            if _coconut_match_check_0:  #71 (line in Coconut source)
                p = _coconut_match_set_name_p  #71 (line in Coconut source)
                x = _coconut_match_set_name_x  #71 (line in Coconut source)
                y = _coconut_match_set_name_y  #71 (line in Coconut source)

                return _coconut_tail_call_of(_infix)(p, 5, x, "==", y)  #71 (line in Coconut source)

        if not _coconut_match_check_0:  #72 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #72 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #72 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1]  #72 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, NE):  #72 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, NE, 'NE', 2)  # type: _coconut_matched_fields  #72 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #72 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_31[0]  #72 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_31[1]  #72 (line in Coconut source)
                        if not _coconut_match_kwargs:  #72 (line in Coconut source)
                            _coconut_match_check_0 = True  #72 (line in Coconut source)
            if _coconut_match_check_0:  #72 (line in Coconut source)
                p = _coconut_match_set_name_p  #72 (line in Coconut source)
                x = _coconut_match_set_name_x  #72 (line in Coconut source)
                y = _coconut_match_set_name_y  #72 (line in Coconut source)

                return _coconut_tail_call_of(_infix)(p, 5, x, "!=", y)  #72 (line in Coconut source)

        if not _coconut_match_check_0:  #73 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #73 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #73 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1]  #73 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Match):  #73 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, Match, 'Match', 2)  # type: _coconut_matched_fields  #73 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #73 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_33[0]  #73 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_33[1]  #73 (line in Coconut source)
                        if not _coconut_match_kwargs:  #73 (line in Coconut source)
                            _coconut_match_check_0 = True  #73 (line in Coconut source)
            if _coconut_match_check_0:  #73 (line in Coconut source)
                p = _coconut_match_set_name_p  #73 (line in Coconut source)
                x = _coconut_match_set_name_x  #73 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #73 (line in Coconut source)

                return _coconut_tail_call_of(_infix)(p, 4, x, "~", ERE(pattern))  #73 (line in Coconut source)

        if not _coconut_match_check_0:  #74 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #74 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #74 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1]  #74 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, NoMatch):  #74 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, NoMatch, 'NoMatch', 2)  # type: _coconut_matched_fields  #74 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #74 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_35[0]  #74 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_35[1]  #74 (line in Coconut source)
                        if not _coconut_match_kwargs:  #74 (line in Coconut source)
                            _coconut_match_check_0 = True  #74 (line in Coconut source)
            if _coconut_match_check_0:  #74 (line in Coconut source)
                p = _coconut_match_set_name_p  #74 (line in Coconut source)
                x = _coconut_match_set_name_x  #74 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #74 (line in Coconut source)

                return _coconut_tail_call_of(_infix)(p, 4, x, "!~", ERE(pattern))  #74 (line in Coconut source)

        if not _coconut_match_check_0:  #75 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #75 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #75 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1]  #75 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, And):  #75 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, And, 'And', 2)  # type: _coconut_matched_fields  #75 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #75 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_37[0]  #75 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_37[1]  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_0 = True  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)
                p = _coconut_match_set_name_p  #75 (line in Coconut source)
                x = _coconut_match_set_name_x  #75 (line in Coconut source)
                y = _coconut_match_set_name_y  #75 (line in Coconut source)

                return _coconut_tail_call_of(_infix)(p, 2, x, "&&", y)  #75 (line in Coconut source)

        if not _coconut_match_check_0:  #76 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #76 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #76 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1]  #76 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, Or):  #76 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, Or, 'Or', 2)  # type: _coconut_matched_fields  #76 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #76 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_39[0]  #76 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_39[1]  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_0 = True  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)
                p = _coconut_match_set_name_p  #76 (line in Coconut source)
                x = _coconut_match_set_name_x  #76 (line in Coconut source)
                y = _coconut_match_set_name_y  #76 (line in Coconut source)

                return _coconut_tail_call_of(_infix)(p, 1, x, "||", y)  #76 (line in Coconut source)

        if not _coconut_match_check_0:  #77 (line in Coconut source)
            if _coconut_match_args_len == 2:  #77 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1]  #77 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, If):  #77 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, If, 'If', 3)  # type: _coconut_matched_fields  #77 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #77 (line in Coconut source)
                        _coconut_match_set_name_cond = _coconut_match_temp_41[0]  #77 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_41[1]  #77 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_41[2]  #77 (line in Coconut source)
                        if not _coconut_match_kwargs:  #77 (line in Coconut source)
                            _coconut_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)
                cond = _coconut_match_set_name_cond  #77 (line in Coconut source)
                x = _coconut_match_set_name_x  #77 (line in Coconut source)
                y = _coconut_match_set_name_y  #77 (line in Coconut source)

                return f"({_print(0, cond)}?{_print(0, x)}:{_print(0, y)})"  #77 (line in Coconut source)

        if not _coconut_match_check_0:  #78 (line in Coconut source)
            if _coconut_match_args_len == 2:  #78 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1]  #78 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, ToUpperFn):  #78 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_42, ToUpperFn, 'ToUpperFn', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #78 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_43[0]  #78 (line in Coconut source)
                        if not _coconut_match_kwargs:  #78 (line in Coconut source)
                            _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                x = _coconut_match_set_name_x  #78 (line in Coconut source)

                return _coconut_tail_call_of(_call)("toupper", x)  #78 (line in Coconut source)

        if not _coconut_match_check_0:  #79 (line in Coconut source)
            if _coconut_match_args_len == 2:  #79 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1]  #79 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, ToLowerFn):  #79 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, ToLowerFn, 'ToLowerFn', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #79 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_45[0]  #79 (line in Coconut source)
                        if not _coconut_match_kwargs:  #79 (line in Coconut source)
                            _coconut_match_check_0 = True  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)
                x = _coconut_match_set_name_x  #79 (line in Coconut source)

                return _coconut_tail_call_of(_call)("tolower", x)  #79 (line in Coconut source)

        if not _coconut_match_check_0:  #80 (line in Coconut source)
            if _coconut_match_args_len == 2:  #80 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1]  #80 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, LengthFn):  #80 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_46, LengthFn, 'LengthFn', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #80 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_47[0]  #80 (line in Coconut source)
                        if not _coconut_match_kwargs:  #80 (line in Coconut source)
                            _coconut_match_check_0 = True  #80 (line in Coconut source)
            if _coconut_match_check_0:  #80 (line in Coconut source)
                x = _coconut_match_set_name_x  #80 (line in Coconut source)

                return _coconut_tail_call_of(_call)("length", x)  #80 (line in Coconut source)

        if not _coconut_match_check_0:  #81 (line in Coconut source)
            if _coconut_match_args_len == 2:  #81 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1]  #81 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, MatchFn):  #81 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_48, MatchFn, 'MatchFn', 2)  # type: _coconut_matched_fields  #81 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #81 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_49[0]  #81 (line in Coconut source)
                        _coconut_match_set_name_pattern = _coconut_match_temp_49[1]  #81 (line in Coconut source)
                        if not _coconut_match_kwargs:  #81 (line in Coconut source)
                            _coconut_match_check_0 = True  #81 (line in Coconut source)
            if _coconut_match_check_0:  #81 (line in Coconut source)
                x = _coconut_match_set_name_x  #81 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #81 (line in Coconut source)

                return _coconut_tail_call_of(_call)("match", x, ERE(pattern))  #81 (line in Coconut source)

        if not _coconut_match_check_0:  #82 (line in Coconut source)
            if _coconut_match_args_len == 2:  #82 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1]  #82 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, SubstrFn):  #82 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_50, SubstrFn, 'SubstrFn', 3)  # type: _coconut_matched_fields  #82 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #82 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_51[0]  #82 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_51[1]  #82 (line in Coconut source)
                        _coconut_match_set_name_length = _coconut_match_temp_51[2]  #82 (line in Coconut source)
                        if not _coconut_match_kwargs:  #82 (line in Coconut source)
                            _coconut_match_check_0 = True  #82 (line in Coconut source)
            if _coconut_match_check_0:  #82 (line in Coconut source)
                x = _coconut_match_set_name_x  #82 (line in Coconut source)
                start = _coconut_match_set_name_start  #82 (line in Coconut source)
                length = _coconut_match_set_name_length  #82 (line in Coconut source)

                return _coconut_tail_call_of(_call)("substr", x, start, length)  #82 (line in Coconut source)



        if _coconut_match_check_0 is False:  #54 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _print', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)




__all__ = [  #85 (line in Coconut source)
    "printAwkExpr",]  #86 (line in Coconut source)
