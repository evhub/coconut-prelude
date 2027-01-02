#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x67b4f445

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/DataFrame/Operators.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
DataFrame.Operators: columns in expressions, and the operators on them.

An expression's operators come in two kinds, as in Haskell: those with a dot on
both sides (.==., .<., .&&.) compare Maybes as they are, where nothing is less
than any Just; and those with a dot before them (.==, .<, .+) give nothing if
either side is missing. Python's +, <, and so on are the second kind.

import prelude.DataFrame.Functions as F
F.double("price") * F.int("quantity") .>. F.lit(100.0)

Custom operators all have the same precedence, after +, so put parentheses around
comparisons that are joined by .&&. or .||.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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


import builtins as _builtins  #15 (line in Coconut source)
if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import AND  #18 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import Binary  #18 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import Col  #18 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import EQ  #18 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import EXPONENTIATE  #18 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import Expr  #18 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import GEQ  #18 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import GT  #18 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import If  #18 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import LEQ  #18 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import LT  #18 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import Lit  #18 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import NEQ  #18 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import NULL_ADD  #18 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import NULL_AND  #18 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import NULL_DIV  #18 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import NULL_EQ  #18 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import NULL_GEQ  #18 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import NULL_GT  #18 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import NULL_LEQ  #18 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import NULL_LT  #18 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import NULL_MUL  #18 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import NULL_NEQ  #18 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import NULL_OR  #18 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import NULL_SUB  #18 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import NamedExpr  #18 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import OR  #18 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import columnOf  #18 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import toExpr  #18 (line in Coconut source)
from prelude.DataFrame.Internal.Types import Type  #49 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def col(name: str, tp: Type=T.Any) -> Expr:  #52 (line in Coconut source)
    """
    col :: Columnable a => Text -> Expr a
    -- a column, which has to be of a type if one is given
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(Col)(name, tp)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(col)  #52 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def int(name: str) -> Expr:  #60 (line in Coconut source)
    """
    int, double, text, bool :: Text -> Expr a
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(Col)(name, _builtins.int)  #64 (line in Coconut source)


#: integer :: Text -> Expr Integer
if not TYPE_CHECKING: _coconut_lazy_annotate_def(int)  #60 (line in Coconut source)


integer = int  #68 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def double(name: str) -> Expr:  #71 (line in Coconut source)
    return _coconut_tail_call_of(Col)(name, _builtins.float)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(double)  #71 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def text(name: str) -> Expr:  #74 (line in Coconut source)
    return _coconut_tail_call_of(Col)(name, str)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(text)  #74 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def bool(name: str) -> Expr:  #77 (line in Coconut source)
    return _coconut_tail_call_of(Col)(name, _builtins.bool)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bool)  #77 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def maybeInt(name: str) -> Expr:  #80 (line in Coconut source)
    """
    maybeInt, maybeDouble, maybeText, maybeBool :: Text -> Expr (Maybe a)
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(Col)(name, Maybe[_builtins.int])  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeInt)  #80 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def maybeDouble(name: str) -> Expr:  #87 (line in Coconut source)
    return _coconut_tail_call_of(Col)(name, Maybe[_builtins.float])  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeDouble)  #87 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def maybeText(name: str) -> Expr:  #90 (line in Coconut source)
    return _coconut_tail_call_of(Col)(name, Maybe[str])  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeText)  #90 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def maybeBool(name: str) -> Expr:  #93 (line in Coconut source)
    return _coconut_tail_call_of(Col)(name, Maybe[_builtins.bool])  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeBool)  #93 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def lit(x: T.Any) -> Expr:  #96 (line in Coconut source)
    """
    lit :: Columnable a => a -> Expr a
    -- a value; what's next to an operator, or a function's argument, needn't say so
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(Lit)(x)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lit)  #96 (line in Coconut source)


def as_(expr: Expr, name: str) -> NamedExpr:  #104 (line in Coconut source)
    """
    as :: Columnable a => Expr a -> Text -> NamedExpr
    """  #107 (line in Coconut source)
    return (name, expr)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(as_)  #104 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def name(expr: Expr) -> str:  #111 (line in Coconut source)
    """
    name :: Expr a -> Text
    -- the name of the column that an expression is
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(columnOf)(expr)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(name)  #111 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def ifThenElse(condition: Expr, yes: T.Any, no: T.Any) -> Expr:  #119 (line in Coconut source)
    """
    ifThenElse, caseWhen :: Columnable a => Expr Bool -> Expr a -> Expr a -> Expr a
    -- caseWhen(c1, x, caseWhen(c2, y, orElse(z))) reads like a list of cases
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(If)(toExpr(condition), toExpr(yes), toExpr(no))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifThenElse)  #119 (line in Coconut source)


caseWhen = ifThenElse  #127 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def orElse(expr: T.Any) -> Expr:  #130 (line in Coconut source)
    """
    orElse :: Expr a -> Expr a
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(toExpr)(expr)  #134 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(orElse)  #130 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def _coconut_op_U2e_U3d_U3d_U2e(x: T.Any, y: T.Any) -> Expr:  #160 (line in Coconut source)
    return _coconut_tail_call_of(Binary)(EQ, toExpr(x), toExpr(y))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U3d_U3d_U2e)  #160 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def _coconut_op_U2e_U2f_U3d_U2e(x: T.Any, y: T.Any) -> Expr:  #163 (line in Coconut source)
    return _coconut_tail_call_of(Binary)(NEQ, toExpr(x), toExpr(y))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U2f_U3d_U2e)  #163 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def _coconut_op_U2e_U3c_U2e(x: T.Any, y: T.Any) -> Expr:  #166 (line in Coconut source)
    return _coconut_tail_call_of(Binary)(LT, toExpr(x), toExpr(y))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U3c_U2e)  #166 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def _coconut_op_U2e_U3c_U3d_U2e(x: T.Any, y: T.Any) -> Expr:  #169 (line in Coconut source)
    return _coconut_tail_call_of(Binary)(LEQ, toExpr(x), toExpr(y))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U3c_U3d_U2e)  #169 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def _coconut_op_U2e_U3e_U2e(x: T.Any, y: T.Any) -> Expr:  #172 (line in Coconut source)
    return _coconut_tail_call_of(Binary)(GT, toExpr(x), toExpr(y))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U3e_U2e)  #172 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def _coconut_op_U2e_U3e_U3d_U2e(x: T.Any, y: T.Any) -> Expr:  #175 (line in Coconut source)
    return _coconut_tail_call_of(Binary)(GEQ, toExpr(x), toExpr(y))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U3e_U3d_U2e)  #175 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def _coconut_op_U2e_U26_U26_U2e(x: T.Any, y: T.Any) -> Expr:  #178 (line in Coconut source)
    return _coconut_tail_call_of(Binary)(AND, toExpr(x), toExpr(y))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U26_U26_U2e)  #178 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def _coconut_op_U2e_U7c_U7c_U2e(x: T.Any, y: T.Any) -> Expr:  #181 (line in Coconut source)
    return _coconut_tail_call_of(Binary)(OR, toExpr(x), toExpr(y))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U7c_U7c_U2e)  #181 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def _coconut_op_U2e_U3d_U3d(x: T.Any, y: T.Any) -> Expr:  #184 (line in Coconut source)
    return _coconut_tail_call_of(Binary)(NULL_EQ, toExpr(x), toExpr(y))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U3d_U3d)  #184 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def _coconut_op_U2e_U2f_U3d(x: T.Any, y: T.Any) -> Expr:  #187 (line in Coconut source)
    return _coconut_tail_call_of(Binary)(NULL_NEQ, toExpr(x), toExpr(y))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U2f_U3d)  #187 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def _coconut_op_U2e_U3c(x: T.Any, y: T.Any) -> Expr:  #190 (line in Coconut source)
    return _coconut_tail_call_of(Binary)(NULL_LT, toExpr(x), toExpr(y))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U3c)  #190 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def _coconut_op_U2e_U3c_U3d(x: T.Any, y: T.Any) -> Expr:  #193 (line in Coconut source)
    return _coconut_tail_call_of(Binary)(NULL_LEQ, toExpr(x), toExpr(y))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U3c_U3d)  #193 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def _coconut_op_U2e_U3e(x: T.Any, y: T.Any) -> Expr:  #196 (line in Coconut source)
    return _coconut_tail_call_of(Binary)(NULL_GT, toExpr(x), toExpr(y))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U3e)  #196 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def _coconut_op_U2e_U3e_U3d(x: T.Any, y: T.Any) -> Expr:  #199 (line in Coconut source)
    return _coconut_tail_call_of(Binary)(NULL_GEQ, toExpr(x), toExpr(y))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U3e_U3d)  #199 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def _coconut_op_U2e_U26_U26(x: T.Any, y: T.Any) -> Expr:  #202 (line in Coconut source)
    return _coconut_tail_call_of(Binary)(NULL_AND, toExpr(x), toExpr(y))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U26_U26)  #202 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def _coconut_op_U2e_U7c_U7c(x: T.Any, y: T.Any) -> Expr:  #205 (line in Coconut source)
    return _coconut_tail_call_of(Binary)(NULL_OR, toExpr(x), toExpr(y))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U7c_U7c)  #205 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def _coconut_op_U2e_U2b(x: T.Any, y: T.Any) -> Expr:  #208 (line in Coconut source)
    return _coconut_tail_call_of(Binary)(NULL_ADD, toExpr(x), toExpr(y))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U2b)  #208 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def _coconut_op_U2e_U2d(x: T.Any, y: T.Any) -> Expr:  #211 (line in Coconut source)
    return _coconut_tail_call_of(Binary)(NULL_SUB, toExpr(x), toExpr(y))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U2d)  #211 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def _coconut_op_U2e_U2a(x: T.Any, y: T.Any) -> Expr:  #214 (line in Coconut source)
    return _coconut_tail_call_of(Binary)(NULL_MUL, toExpr(x), toExpr(y))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U2a)  #214 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def _coconut_op_U2e_U2f(x: T.Any, y: T.Any) -> Expr:  #217 (line in Coconut source)
    return _coconut_tail_call_of(Binary)(NULL_DIV, toExpr(x), toExpr(y))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U2f)  #217 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def _coconut_op_U2e_U5e(x: T.Any, y: T.Any) -> Expr:  #220 (line in Coconut source)
    return _coconut_tail_call_of(Binary)(EXPONENTIATE, toExpr(x), toExpr(y))  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U5e)  #220 (line in Coconut source)


__all__ = [  #223 (line in Coconut source)
    "as_",  #224 (line in Coconut source)
    "bool",  #225 (line in Coconut source)
    "caseWhen",  #226 (line in Coconut source)
    "col",  #227 (line in Coconut source)
    "double",  #228 (line in Coconut source)
    "ifThenElse",  #229 (line in Coconut source)
    "int",  #230 (line in Coconut source)
    "integer",  #231 (line in Coconut source)
    "lit",  #232 (line in Coconut source)
    "maybeBool",  #233 (line in Coconut source)
    "maybeDouble",  #234 (line in Coconut source)
    "maybeInt",  #235 (line in Coconut source)
    "maybeText",  #236 (line in Coconut source)
    "name",  #237 (line in Coconut source)
    "orElse",  #238 (line in Coconut source)
    "text", "_coconut_op_U2e_U3d_U3d_U2e", "_coconut_op_U2e_U2f_U3d_U2e", "_coconut_op_U2e_U3c_U2e", "_coconut_op_U2e_U3c_U3d_U2e", "_coconut_op_U2e_U3e_U2e", "_coconut_op_U2e_U3e_U3d_U2e", "_coconut_op_U2e_U26_U26_U2e", "_coconut_op_U2e_U7c_U7c_U2e", "_coconut_op_U2e_U3d_U3d", "_coconut_op_U2e_U2f_U3d", "_coconut_op_U2e_U3c", "_coconut_op_U2e_U3c_U3d", "_coconut_op_U2e_U3e", "_coconut_op_U2e_U3e_U3d", "_coconut_op_U2e_U26_U26", "_coconut_op_U2e_U7c_U7c", "_coconut_op_U2e_U2b", "_coconut_op_U2e_U2d", "_coconut_op_U2e_U2a", "_coconut_op_U2e_U2f", "_coconut_op_U2e_U5e"]  #239 (line in Coconut source)
