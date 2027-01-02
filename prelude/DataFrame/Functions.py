#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xeb2ea778

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/DataFrame/Functions.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
DataFrame.Functions: the functions that expressions are made of.

import prelude.DataFrame as D
import prelude.DataFrame.Functions as F
from prelude.DataFrame.Operators import as_

df = D.fromColumns({"team": ["a", "b", "a"], "score": [3, 5, 4]})
df |> D.derive$("double", F.int("score") * 2)
df |> D.groupBy$(["team"]) |> D.aggregate$([F.mean(F.int("score")) `as_` "mean"])

Most of them have names that Python's builtins have too (sum, min, filter), so
import the module qualified, as above. Functions of text, numbers, and so on leave
out what's missing: of a column of Maybes, they make another one.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, takewhile, dropwhile, tee, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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


import builtins as _builtins  #16 (line in Coconut source)
import math as _math  #17 (line in Coconut source)
import re as _re  #18 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #19 (line in Coconut source)
from functools import reduce as _builtins_reduce  #20 (line in Coconut source)
from prelude.base.classes import bind as _bind  #21 (line in Coconut source)
from prelude.base.show import show  #22 (line in Coconut source)
from prelude.base.types import Either  #23 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import Left  #23 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import Nothing  #23 (line in Coconut source)
from prelude.base.types import Right  #23 (line in Coconut source)
from prelude.base.types import error  #23 (line in Coconut source)
from prelude.base.types import nothing  #23 (line in Coconut source)
from prelude.Data.Char import isAlpha  #24 (line in Coconut source)
from prelude.Data.Char import isDigit  #24 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe as _from_maybe  #25 (line in Coconut source)
from prelude.Data.Maybe import listToMaybe  #25 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #26 (line in Coconut source)
from prelude.Data.Time.Calendar import diffDays  #26 (line in Coconut source)
from prelude.Data.Time.Calendar import fromGregorian  #26 (line in Coconut source)
from prelude.Data.Time.Calendar import toGregorian  #26 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #27 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToDiffTime  #27 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToNominalDiffTime  #27 (line in Coconut source)
from prelude.Data.Time.Format import defaultTimeLocale  #30 (line in Coconut source)
from prelude.Data.Time.Format import formatTime  #30 (line in Coconut source)
from prelude.Data.Time.Clock.POSIX import posixSecondsToUTCTime  #31 (line in Coconut source)
from prelude.Data.Time.Clock.POSIX import utcTimeToPOSIXSeconds  #31 (line in Coconut source)
from prelude.DataFrame.Internal import Statistics as _Statistics  #32 (line in Coconut source)
from prelude.DataFrame.Internal.Column import hashable  #33 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import Agg  #34 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import Aggregation  #34 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import App  #34 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import Binary  #34 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import BinaryOp  #34 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import Cast  #34 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import CastExprWith  #34 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import CastWith  #34 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import Expr  #34 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import NOT  #34 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import Over  #34 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import Prim  #34 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import Unary  #34 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import UnaryOp  #34 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import lam  #34 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import toExpr  #34 (line in Coconut source)
from prelude.DataFrame.Internal.Parsing import readDouble  #52 (line in Coconut source)
from prelude.DataFrame.Internal.Parsing import readInt  #52 (line in Coconut source)
from prelude.DataFrame.Internal.Parsing import readTime  #52 (line in Coconut source)
from prelude.DataFrame.Internal.Types import Type  #57 (line in Coconut source)
from prelude.DataFrame.Internal.Types import baseType  #57 (line in Coconut source)
from prelude.DataFrame.Internal.Types import commonType  #57 (line in Coconut source)
from prelude.DataFrame.Internal.Types import elementType  #57 (line in Coconut source)
from prelude.DataFrame.Internal.Types import isNullable  #57 (line in Coconut source)
from prelude.DataFrame.Internal.Types import listOf  #57 (line in Coconut source)
from prelude.DataFrame.Internal.Types import nullable  #57 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.DataFrame.Operators")  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.DataFrame.Operators import *  # NOQA (re-exported)  #66 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #66 (line in Coconut source)
from prelude.DataFrame.Operators import ifThenElse  #67 (line in Coconut source)
from prelude.DataFrame.Operators import lit  #67 (line in Coconut source)
from prelude.DataFrame.Operators import _coconut_op_U2e_U26_U26_U2e  #68 (line in Coconut source)
from prelude.DataFrame.Operators import _coconut_op_U2e_U7c_U7c_U2e  #69 (line in Coconut source)
from prelude.DataFrame.Operators import _coconut_op_U2e_U3d_U3d_U2e  #70 (line in Coconut source)
from prelude.DataFrame.Operators import _coconut_op_U2e_U3c_U2e  #71 (line in Coconut source)
from prelude.DataFrame.Operators import _coconut_op_U2e_U3e_U2e  #72 (line in Coconut source)
from prelude.DataFrame.Operators import _coconut_op_U2e_U3c_U3d_U2e  #73 (line in Coconut source)
from prelude.DataFrame.Operators import _coconut_op_U2e_U3e_U3d_U2e  #74 (line in Coconut source)


# Functions of one's own:


@_coconut_tco  #80 (line in Coconut source)
def lift(f: _coconut.typing.Callable[[T.Any], T.Any], expr: Expr) -> Expr:  #80 (line in Coconut source)
    """
    lift :: (Columnable a, Columnable b) => (a -> b) -> Expr a -> Expr b
    -- a function on a column's values, which may be Maybes
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(Unary)(UnaryOp("unaryUdf", f, lifted=False), toExpr(expr))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lift)  #80 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def lift2(f: _coconut.typing.Callable[[T.Any, T.Any], T.Any], a: Expr, b: Expr) -> Expr:  #88 (line in Coconut source)
    """
    lift2 :: (c -> b -> a) -> Expr c -> Expr b -> Expr a
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(Binary)(BinaryOp("binaryUdf", f, _unknown2, lifted=False), toExpr(a), toExpr(b))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lift2)  #88 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def nullLift(f: _coconut.typing.Callable[[T.Any], T.Any], expr: Expr) -> Expr:  #95 (line in Coconut source)
    """
    nullLift :: (BaseType a -> r) -> Expr a -> Expr (NullLift1Result a r)
    -- a function on the values that aren't missing
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(Unary)(UnaryOp("unaryUdf", f), toExpr(expr))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullLift)  #95 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def nullLift2(f: _coconut.typing.Callable[[T.Any, T.Any], T.Any], a: Expr, b: Expr) -> Expr:  #103 (line in Coconut source)
    """
    nullLift2
        :: (BaseType a -> BaseType b -> r)
        -> Expr a -> Expr b -> Expr (NullLift2Result a b r)
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(Binary)(BinaryOp("binaryUdf", f, _unknown2), toExpr(a), toExpr(b))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullLift2)  #103 (line in Coconut source)


def _unknown2(_a: Type, _b: Type) -> Type:  #112 (line in Coconut source)
    return None  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unknown2)  #112 (line in Coconut source)


def _gives(tp: Type) -> _coconut.typing.Callable[[Type], Type]:  #115 (line in Coconut source)
    return (lambda _tp: tp)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gives)  #115 (line in Coconut source)


def _same(tp: Type) -> Type:  #118 (line in Coconut source)
    return tp  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_same)  #118 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def _builtin(  #121 (line in Coconut source)
    name: str,  #122 (line in Coconut source)
    f: _coconut.typing.Callable[[T.Any], T.Any],  #123 (line in Coconut source)
    result: _coconut.typing.Callable[[Type], Type],  #124 (line in Coconut source)
    expr: Expr,  #125 (line in Coconut source)
    lifted: _builtins.bool=True  #126 (line in Coconut source)
    ) -> Expr:  #127 (line in Coconut source)
    return _coconut_tail_call_of(Unary)(UnaryOp(name, f, result, lifted), toExpr(expr))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_builtin)  #121 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def _builtin2(  #130 (line in Coconut source)
    name: str,  #131 (line in Coconut source)
    f: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #132 (line in Coconut source)
    result: Type,  #133 (line in Coconut source)
    a: Expr,  #134 (line in Coconut source)
    b: T.Any,  #135 (line in Coconut source)
    symbol: Maybe[str]=nothing,  #136 (line in Coconut source)
    commutative: _builtins.bool=False,  #137 (line in Coconut source)
    precedence: _builtins.int=0  #138 (line in Coconut source)
    ) -> Expr:  #139 (line in Coconut source)
    return _coconut_tail_call_of(Binary)(  #139 (line in Coconut source)
        BinaryOp(name, f, lambda a, _b: (a if result is None else result), symbol, commutative, precedence),  #140 (line in Coconut source)
        toExpr(a),  #141 (line in Coconut source)
        toExpr(b))  #142 (line in Coconut source)


# Casts:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_builtin2)  #130 (line in Coconut source)


def _with_default(default: T.Any) -> _coconut.typing.Callable[[Maybe[T.Any]], T.Any]:  #149 (line in Coconut source)
    return _coconut_partial(_from_maybe, default)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_default)  #149 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def _or_left(x: Maybe[T.Any]) -> Either[str, T.Any]:  #152 (line in Coconut source)
    if (isinstance)(x, Just):  #153 (line in Coconut source)
        return _coconut_tail_call_of(Right)(x.x)  #153 (line in Coconut source)
    return _coconut_tail_call_of(Left)("no parse")  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or_left)  #152 (line in Coconut source)


if TYPE_CHECKING:  #156 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    def _unsafely(x: Maybe[T.Any]) -> T.Any:  #156 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #156 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(x, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #156 (line in Coconut source)
                pass  #156 (line in Coconut source)
            else:  #156 (line in Coconut source)
                _coconut.match_must_be_total(x)  #156 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #158 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #159 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #158 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #158 (line in Coconut source)
            return _coconut_case_x_0  #158 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #159 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #159 (line in Coconut source)
            return error("unsafeCast: unexpected Nothing in column")  #159 (line in Coconut source)


        raise _coconut.NotImplementedError  #156 (line in Coconut source)
else:  #156 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'Maybe[T.Any]', "return": 'T.Any'})  #156 (line in Coconut source)
    def _unsafely(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #156 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #156 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #156 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #156 (line in Coconut source)
        if not _coconut_match_check_0:  #158 (line in Coconut source)
            if _coconut_match_args_len == 1:  #158 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #158 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #158 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #158 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #158 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #158 (line in Coconut source)
                        if not _coconut_match_kwargs:  #158 (line in Coconut source)
                            _coconut_match_check_0 = True  #158 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #158 (line in Coconut source)
                        _coconut_match_check_0 = None  #158 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #158 (line in Coconut source)
            if _coconut_match_check_0:  #158 (line in Coconut source)
                x = _coconut_match_set_name_x  #158 (line in Coconut source)

                return x  #158 (line in Coconut source)

        if not _coconut_match_check_0:  #159 (line in Coconut source)
            if _coconut_match_args_len == 1:  #159 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #159 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #159 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #159 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #159 (line in Coconut source)
                        if not _coconut_match_kwargs:  #159 (line in Coconut source)
                            _coconut_match_check_0 = True  #159 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #159 (line in Coconut source)
                        _coconut_match_check_0 = None  #159 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Nothing, 'Nothing', 0, ())  #159 (line in Coconut source)
            if _coconut_match_check_0:  #159 (line in Coconut source)

                return _coconut_tail_call_of(error)("unsafeCast: unexpected Nothing in column")  #159 (line in Coconut source)



        if not _coconut_match_check_0:  #156 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unsafely', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #156 (line in Coconut source)




@_coconut_tco  #162 (line in Coconut source)
def _cast_maybe(tp: Type) -> Cast:  #162 (line in Coconut source)
    return _coconut_tail_call_of(Cast)("cast", tp, _identity, Maybe[tp])  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cast_maybe)  #162 (line in Coconut source)


def _identity(x: T.Any) -> T.Any:  #165 (line in Coconut source)
    return x  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_identity)  #165 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def _cast_default(tp: Type, default: T.Any) -> Cast:  #168 (line in Coconut source)
    return _coconut_tail_call_of(Cast)("castWithDefault:" + show(default), tp, _with_default(default), tp)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cast_default)  #168 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def _cast_either(tp: Type) -> Cast:  #172 (line in Coconut source)
    return _coconut_tail_call_of(Cast)("castEither", tp, _or_left, T.cast(T.Any, Either)[str, tp])  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cast_either)  #172 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def _cast_unsafe(tp: Type) -> Cast:  #176 (line in Coconut source)
    return _coconut_tail_call_of(Cast)("unsafeCast", tp, _unsafely, tp)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cast_unsafe)  #176 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def cast(tp: Type, name: str) -> Expr:  #179 (line in Coconut source)
    """
    cast :: (Columnable a, Read a) => Text -> Expr (Maybe a)
    -- a column as another type: numbers are converted, and text is read
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(CastWith)(name, _cast_maybe(tp))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cast)  #179 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def castWithDefault(tp: Type, default: T.Any, name: str) -> Expr:  #187 (line in Coconut source)
    """
    castWithDefault :: (Columnable a, Read a) => a -> Text -> Expr a
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(CastWith)(name, _cast_default(tp, default))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(castWithDefault)  #187 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def castEither(tp: Type, name: str) -> Expr:  #194 (line in Coconut source)
    """
    castEither :: (Columnable a, Read a) => Text -> Expr (Either Text a)
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(CastWith)(name, _cast_either(tp))  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(castEither)  #194 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def unsafeCast(tp: Type, name: str) -> Expr:  #201 (line in Coconut source)
    """
    unsafeCast :: (Columnable a, Read a) => Text -> Expr a
    -- an error for what can't be converted
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(CastWith)(name, _cast_unsafe(tp))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeCast)  #201 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def castExpr(tp: Type, expr: Expr) -> Expr:  #209 (line in Coconut source)
    """
    castExpr :: (Columnable b, Columnable src, Read b) => Expr src -> Expr (Maybe b)
    -- and the same for expressions as the others for columns
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(CastExprWith)(_cast_maybe(tp), toExpr(expr))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(castExpr)  #209 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def castExprWithDefault(tp: Type, default: T.Any, expr: Expr) -> Expr:  #217 (line in Coconut source)
    return _coconut_tail_call_of(CastExprWith)(_cast_default(tp, default), toExpr(expr))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(castExprWithDefault)  #217 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def castExprEither(tp: Type, expr: Expr) -> Expr:  #221 (line in Coconut source)
    return _coconut_tail_call_of(CastExprWith)(_cast_either(tp), toExpr(expr))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(castExprEither)  #221 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def unsafeCastExpr(tp: Type, expr: Expr) -> Expr:  #225 (line in Coconut source)
    return _coconut_tail_call_of(CastExprWith)(_cast_unsafe(tp), toExpr(expr))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeCastExpr)  #225 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def toDouble(expr: Expr) -> Expr:  #229 (line in Coconut source)
    """
    toDouble :: (Columnable a, Real a) => Expr a -> Expr Double
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(_builtin)("toDouble", _builtins.float, _gives(_builtins.float), expr)  #233 (line in Coconut source)


# Comparisons and conditions, as functions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toDouble)  #229 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def eq(a: T.Any, b: T.Any) -> Expr:  #239 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2e_U3d_U3d_U2e))(toExpr(a), b)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eq)  #239 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def lt(a: T.Any, b: T.Any) -> Expr:  #242 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2e_U3c_U2e))(toExpr(a), b)  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lt)  #242 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def gt(a: T.Any, b: T.Any) -> Expr:  #245 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2e_U3e_U2e))(toExpr(a), b)  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gt)  #245 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def leq(a: T.Any, b: T.Any) -> Expr:  #248 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2e_U3c_U3d_U2e))(toExpr(a), b)  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leq)  #248 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def geq(a: T.Any, b: T.Any) -> Expr:  #251 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2e_U3e_U3d_U2e))(toExpr(a), b)  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(geq)  #251 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def and_(a: T.Any, b: T.Any) -> Expr:  #254 (line in Coconut source)
    """
    and, or :: Expr Bool -> Expr Bool -> Expr Bool
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2e_U26_U26_U2e))(a, b)  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(and_)  #254 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def or_(a: T.Any, b: T.Any) -> Expr:  #261 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2e_U7c_U7c_U2e))(a, b)  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(or_)  #261 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def not_(a: T.Any) -> Expr:  #264 (line in Coconut source)
    """
    not :: Expr Bool -> Expr Bool
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of(Unary)(NOT, toExpr(a))  #268 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(not_)  #264 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def _coconut_op_U2e_U3d_U3e_U2e(p: T.Any, q: T.Any) -> Expr:  #274 (line in Coconut source)
    """
    (.=>.) :: Expr Bool -> Expr Bool -> Expr Bool
    -- whether the second holds wherever the first does
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(or_)(not_(p), q)  #279 (line in Coconut source)


# Aggregates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U3d_U3e_U2e)  #274 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def _aggregate(  #285 (line in Coconut source)
    name: str,  #286 (line in Coconut source)
    f: _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], T.Any],  #287 (line in Coconut source)
    result: _coconut.typing.Callable[[Type], Type],  #288 (line in Coconut source)
    expr: Expr  #289 (line in Coconut source)
    ) -> Expr:  #290 (line in Coconut source)
    return _coconut_tail_call_of(Agg)(Aggregation(name, f, result), toExpr(expr))  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_aggregate)  #285 (line in Coconut source)


def _present(xs: _coconut.typing.Sequence[T.Any]) -> T.List[T.Any]:  #293 (line in Coconut source)
    """The numbers among a column's elements, which may be Maybes."""  #294 (line in Coconut source)
    return [  #295 (line in Coconut source)
        x.x if (isinstance)(x, Just) else x  #296 (line in Coconut source)
        for x in xs if x is not None and not (isinstance)(x, Nothing)]  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_present)  #293 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def _number(tp: Type) -> Type:  #301 (line in Coconut source)
    return _coconut_tail_call_of(baseType)(tp)  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #301 (line in Coconut source)


@_coconut_tco  #304 (line in Coconut source)
def _double(tp: Type) -> Type:  #304 (line in Coconut source)
    if isNullable(tp):  #305 (line in Coconut source)
        return _coconut_tail_call_of(nullable)(_builtins.float)  #305 (line in Coconut source)
    return _builtins.float  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_double)  #304 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def _statistic(name: str, f: _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], T.Any], expr: Expr) -> Expr:  #308 (line in Coconut source)
    """One whose result is a Maybe if the column's elements are, which are left out."""  #309 (line in Coconut source)
    return _coconut_tail_call_of(_aggregate)(name, _coconut_partial(_maybe_statistic, f), _double, expr)  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_statistic)  #308 (line in Coconut source)


if TYPE_CHECKING:  #313 (line in Coconut source)
    @_coconut_tco  #313 (line in Coconut source)
    def _maybe_statistic(f: _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], T.Any], xs: _coconut.typing.Sequence[T.Any]) -> T.Any:  #313 (line in Coconut source)

        if any(((isinstance)(x, (Just, Nothing)) for x in xs)):  #315 (line in Coconut source)
            present = _present(xs)  #316 (line in Coconut source)
            return Just(f(present)) if present else nothing  #317 (line in Coconut source)
        return f(xs)  #318 (line in Coconut source)


else:  #313 (line in Coconut source)
    @_coconut_tco  #313 (line in Coconut source)
    @_coconut_match_params('0 f, xs', {"f": '_coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], T.Any]', "xs": '_coconut.typing.Sequence[T.Any]', "return": 'T.Any'})  #313 (line in Coconut source)
    def _maybe_statistic(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #313 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #313 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #313 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #313 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #313 (line in Coconut source)
        if not _coconut_match_check_1:  #315 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #315 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #315 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #315 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #315 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_4  #315 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_5  #315 (line in Coconut source)
                if not _coconut_match_kwargs:  #315 (line in Coconut source)
                    _coconut_match_check_1 = True  #315 (line in Coconut source)
            if _coconut_match_check_1:  #315 (line in Coconut source)
                f = _coconut_match_set_name_f  #315 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #315 (line in Coconut source)
                if any(((isinstance)(x, (Just, Nothing)) for x in xs)):  #315 (line in Coconut source)

                    present = _present(xs)  #316 (line in Coconut source)
                    if present:  #317 (line in Coconut source)
                        return _coconut_tail_call_of(Just)(f(present))  #317 (line in Coconut source)
                    return nothing  #317 (line in Coconut source)
                else:  #315 (line in Coconut source)
                    _coconut_match_check_1 = False  #315 (line in Coconut source)

        if not _coconut_match_check_1:  #318 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #318 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #318 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #318 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #318 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_6  #318 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_7  #318 (line in Coconut source)
                if not _coconut_match_kwargs:  #318 (line in Coconut source)
                    _coconut_match_check_1 = True  #318 (line in Coconut source)
            if _coconut_match_check_1:  #318 (line in Coconut source)
                f = _coconut_match_set_name_f  #318 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #318 (line in Coconut source)

                return _coconut_tail_call_of(f)(xs)  #318 (line in Coconut source)



        if _coconut_match_check_1 is False:  #313 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _maybe_statistic', _coconut_match_args, _coconut_match_kwargs)  #313 (line in Coconut source)




@_coconut_tco  #321 (line in Coconut source)
def count(expr: Expr) -> Expr:  #321 (line in Coconut source)
    """
    count :: Columnable a => Expr a -> Expr Int
    """  #324 (line in Coconut source)
    return _coconut_tail_call_of(_aggregate)("count", len, _gives(_builtins.int), expr)  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #321 (line in Coconut source)


@_coconut_tco  #328 (line in Coconut source)
def countDistinct(expr: Expr) -> Expr:  #328 (line in Coconut source)
    """
    countDistinct :: (Columnable a, Ord a) => Expr a -> Expr Int
    """  #331 (line in Coconut source)
    return _coconut_tail_call_of(_aggregate)(  #332 (line in Coconut source)
        "countDistinct",  #333 (line in Coconut source)
        lambda xs: len(_builtins.set(_builtins.map(hashable, xs))),  #334 (line in Coconut source)
        _gives(_builtins.int),  #335 (line in Coconut source)
        expr)  #336 (line in Coconut source)


#: countAll :: Expr Int
#: -- how many rows there are
if not TYPE_CHECKING: _coconut_lazy_annotate_def(countDistinct)  #328 (line in Coconut source)


countAll: Expr = count(lit(0))  #342 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #342 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def collect(expr: Expr) -> Expr:  #345 (line in Coconut source)
    """
    collect :: Columnable a => Expr a -> Expr [a]
    """  #348 (line in Coconut source)
    return _coconut_tail_call_of(_aggregate)("collect", _builtins.list, listOf, expr)  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(collect)  #345 (line in Coconut source)


@_coconut_tco  #352 (line in Coconut source)
def mode(expr: Expr) -> Expr:  #352 (line in Coconut source)
    """
    mode :: (Ord a, Columnable a) => Expr a -> Expr a
    -- the most frequent value, and the greatest of those that are equally frequent
    """  #356 (line in Coconut source)
    return _coconut_tail_call_of(_aggregate)("mode", _mode, _same, expr)  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mode)  #352 (line in Coconut source)


def _mode(xs: _coconut.typing.Sequence[T.Any]) -> T.Any:  #360 (line in Coconut source)
    counts = collectby(ident, xs, lambda _x: 1, reduce_func=(_coconut.operator.add))  #361 (line in Coconut source)
    return _builtins.max(((n, x) for x, n in counts.items()))[1]  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mode)  #360 (line in Coconut source)


@_coconut_tco  #365 (line in Coconut source)
def minimum(expr: Expr) -> Expr:  #365 (line in Coconut source)
    """
    minimum, maximum :: (Columnable a, Ord a) => Expr a -> Expr a
    """  #368 (line in Coconut source)
    return _coconut_tail_call_of(_aggregate)("minimum", _builtins.min, _same, expr)  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum)  #365 (line in Coconut source)


@_coconut_tco  #372 (line in Coconut source)
def maximum(expr: Expr) -> Expr:  #372 (line in Coconut source)
    return _coconut_tail_call_of(_aggregate)("maximum", _builtins.max, _same, expr)  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum)  #372 (line in Coconut source)


@_coconut_tco  #376 (line in Coconut source)
def sum(expr: Expr) -> Expr:  #376 (line in Coconut source)
    """
    sum :: (Columnable a, Num a) => Expr a -> Expr a
    -- of the values that aren't missing
    """  #380 (line in Coconut source)
    return _coconut_tail_call_of(_aggregate)("sum", lambda xs: _builtins.sum(_present(xs)), _number, expr)  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sum)  #376 (line in Coconut source)


@_coconut_tco  #384 (line in Coconut source)
def sumMaybe(expr: Expr) -> Expr:  #384 (line in Coconut source)
    """
    sumMaybe :: (Columnable a, Num a) => Expr (Maybe a) -> Expr a
    """  #387 (line in Coconut source)
    return _coconut_tail_call_of(_aggregate)("sumMaybe", lambda xs: _builtins.sum(_present(xs)), _number, expr)  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sumMaybe)  #384 (line in Coconut source)


@_coconut_tco  #391 (line in Coconut source)
def _mean(xs: _coconut.typing.Sequence[T.Any]) -> _builtins.float:  #391 (line in Coconut source)
    if xs:  #391 (line in Coconut source)
        return _coconut_tail_call_of(_Statistics.mean)(xs)  #391 (line in Coconut source)
    return _math.nan  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mean)  #391 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def mean(expr: Expr) -> Expr:  #394 (line in Coconut source)
    """
    mean :: (Columnable a, Real a) => Expr a -> Expr Double
    -- mean, median, and stddev of Maybes are what meanMaybe, … give
    """  #398 (line in Coconut source)
    return _coconut_tail_call_of(_statistic)("mean", _mean, expr)  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mean)  #394 (line in Coconut source)


def _maybe_of(f: _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], T.Any]) -> _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], Maybe[T.Any]]:  #402 (line in Coconut source)
    return lambda xs: Just(f(present)) if (present := _present(xs)) else nothing  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe_of)  #402 (line in Coconut source)


@_coconut_tco  #406 (line in Coconut source)
def meanMaybe(expr: Expr) -> Expr:  #406 (line in Coconut source)
    """
    meanMaybe, medianMaybe, stddevMaybe
        :: (Columnable a, Real a) => Expr (Maybe a) -> Expr (Maybe Double)
    """  #410 (line in Coconut source)
    return _coconut_tail_call_of(_aggregate)("meanMaybe", _maybe_of(_mean), _gives(Maybe[_builtins.float]), expr)  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(meanMaybe)  #406 (line in Coconut source)


@_coconut_tco  #414 (line in Coconut source)
def topK(k: _builtins.int, expr: Expr) -> Expr:  #414 (line in Coconut source)
    """
    topK, bottomK :: (Columnable a, Ord a) => Int -> Expr a -> Expr [a]
    -- the greatest values, or the least, in order
    """  #418 (line in Coconut source)
    return _coconut_tail_call_of(_aggregate)(  #419 (line in Coconut source)
        f"topK_{k}",  #420 (line in Coconut source)
        lambda xs: _builtins.sorted([x for x in xs if x == x], reverse=True)[:k],  #421 (line in Coconut source)
        listOf,  #422 (line in Coconut source)
        expr)  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(topK)  #414 (line in Coconut source)


@_coconut_tco  #427 (line in Coconut source)
def bottomK(k: _builtins.int, expr: Expr) -> Expr:  #427 (line in Coconut source)
    return _coconut_tail_call_of(_aggregate)(  #427 (line in Coconut source)
        f"bottomK_{k}", lambda xs: _builtins.sorted([x for x in xs if x == x])[:k], listOf, expr)  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bottomK)  #427 (line in Coconut source)


@_coconut_tco  #432 (line in Coconut source)
def variance(expr: Expr) -> Expr:  #432 (line in Coconut source)
    """
    variance, median, stddev :: (Columnable a, Real a) => Expr a -> Expr Double
    """  #435 (line in Coconut source)
    return _coconut_tail_call_of(_statistic)("variance", _Statistics.variance, expr)  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(variance)  #432 (line in Coconut source)


@_coconut_tco  #439 (line in Coconut source)
def median(expr: Expr) -> Expr:  #439 (line in Coconut source)
    return _coconut_tail_call_of(_statistic)("median", _Statistics.median, expr)  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(median)  #439 (line in Coconut source)


@_coconut_tco  #442 (line in Coconut source)
def stddev(expr: Expr) -> Expr:  #442 (line in Coconut source)
    return _coconut_tail_call_of(_statistic)("stddev", _Statistics.standardDeviation, expr)  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stddev)  #442 (line in Coconut source)


@_coconut_tco  #446 (line in Coconut source)
def medianMaybe(expr: Expr) -> Expr:  #446 (line in Coconut source)
    return _coconut_tail_call_of(_aggregate)(  #446 (line in Coconut source)
        "medianMaybe",  #447 (line in Coconut source)
        _maybe_of(_Statistics.median),  #448 (line in Coconut source)
        _gives(Maybe[_builtins.float]),  #449 (line in Coconut source)
        expr)  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(medianMaybe)  #446 (line in Coconut source)


@_coconut_tco  #454 (line in Coconut source)
def stddevMaybe(expr: Expr) -> Expr:  #454 (line in Coconut source)
    return _coconut_tail_call_of(_aggregate)(  #454 (line in Coconut source)
        "stddevMaybe",  #455 (line in Coconut source)
        _maybe_of(_Statistics.standardDeviation),  #456 (line in Coconut source)
        _gives(Maybe[_builtins.float]),  #457 (line in Coconut source)
        expr)  #458 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stddevMaybe)  #454 (line in Coconut source)


@_coconut_tco  #462 (line in Coconut source)
def percentile(n: _builtins.int, expr: Expr) -> Expr:  #462 (line in Coconut source)
    """
    percentile :: Int -> Expr Double -> Expr Double
    """  #465 (line in Coconut source)
    return _coconut_tail_call_of(_statistic)(f"percentile {n}", _coconut_partial(_Statistics.percentile, n), expr)  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(percentile)  #462 (line in Coconut source)


def zScore(expr: Expr) -> Expr:  #469 (line in Coconut source)
    """
    zScore :: Expr Double -> Expr Double
    -- how many standard deviations each value is from the mean
    """  #473 (line in Coconut source)
    return (expr - mean(expr)) / stddev(expr)  #474 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zScore)  #469 (line in Coconut source)


@_coconut_tco  #477 (line in Coconut source)
def reduce(expr: Expr, start: T.Any, f: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> Expr:  #477 (line in Coconut source)
    """
    reduce :: (Columnable a, Columnable b) => Expr b -> a -> (a -> b -> a) -> Expr a
    """  #480 (line in Coconut source)
    return _coconut_tail_call_of(_aggregate)("foldUdf", _coconut_partial(_fold, f, start), _gives(None), expr)  #481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reduce)  #477 (line in Coconut source)


@_coconut_tco  #484 (line in Coconut source)
def _fold(f: _coconut.typing.Callable[[T.Any, T.Any], T.Any], start: T.Any, xs: _coconut.typing.Sequence[T.Any]) -> T.Any:  #484 (line in Coconut source)
    return _coconut_tail_call_of(_builtins_reduce)(f, xs, start)  #485 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fold)  #484 (line in Coconut source)


@_coconut_tco  #488 (line in Coconut source)
def over(keys: _coconut.typing.Sequence[str], expr: Expr) -> Expr:  #488 (line in Coconut source)
    """
    over :: Columnable a => [Text] -> Expr a -> Expr a
    -- an expression's value in the rows that have the same values of these columns
    """  #492 (line in Coconut source)
    return _coconut_tail_call_of(Over)(tuple(keys), toExpr(expr))  #493 (line in Coconut source)


# Numbers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(over)  #488 (line in Coconut source)


def add(a: Expr, b: Expr) -> Expr:  #499 (line in Coconut source)
    """
    add, sub, mult, divide :: Expr a -> Expr a -> Expr a
    -- the same as +, -, *, and /
    """  #503 (line in Coconut source)
    return a + b  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(add)  #499 (line in Coconut source)


def sub(a: Expr, b: Expr) -> Expr:  #507 (line in Coconut source)
    return a - b  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sub)  #507 (line in Coconut source)


def mult(a: Expr, b: Expr) -> Expr:  #510 (line in Coconut source)
    return a * b  #510 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mult)  #510 (line in Coconut source)


def divide(a: Expr, b: Expr) -> Expr:  #513 (line in Coconut source)
    return a / b  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(divide)  #513 (line in Coconut source)


@_coconut_tco  #516 (line in Coconut source)
def pow(expr: Expr, n: _builtins.int) -> Expr:  #516 (line in Coconut source)
    """
    pow :: (Columnable a, Num a) => Expr a -> Int -> Expr a
    """  #519 (line in Coconut source)
    return _coconut_tail_call_of(_builtin2)("pow", (_coconut.operator.pow), None, expr, n, Just("^"), False, 8)  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pow)  #516 (line in Coconut source)


def div(a: Expr, b: T.Any) -> Expr:  #523 (line in Coconut source)
    """
    div, mod :: (Integral a, Columnable a) => Expr a -> Expr a -> Expr a
    """  #526 (line in Coconut source)
    return a // b  #527 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(div)  #523 (line in Coconut source)


def mod(a: Expr, b: T.Any) -> Expr:  #530 (line in Coconut source)
    return a % b  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mod)  #530 (line in Coconut source)


@_coconut_tco  #533 (line in Coconut source)
def relu(expr: Expr) -> Expr:  #533 (line in Coconut source)
    """
    relu :: (Columnable a, Num a, Ord a) => Expr a -> Expr a
    """  #536 (line in Coconut source)
    return _coconut_tail_call_of(_builtin)("relu", lambda x: _builtins.max(type(x)(0), x), _same, expr)  #537 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(relu)  #533 (line in Coconut source)


@_coconut_tco  #540 (line in Coconut source)
def min(a: Expr, b: T.Any) -> Expr:  #540 (line in Coconut source)
    """
    min, max :: (Columnable a, Ord a) => Expr a -> Expr a -> Expr a
    """  #543 (line in Coconut source)
    return _coconut_tail_call_of(_builtin2)("min", _builtins.min, None, a, b, nothing, True, 1)  #544 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(min)  #540 (line in Coconut source)


@_coconut_tco  #547 (line in Coconut source)
def max(a: Expr, b: T.Any) -> Expr:  #547 (line in Coconut source)
    return _coconut_tail_call_of(_builtin2)("max", _builtins.max, None, a, b, nothing, True, 1)  #548 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(max)  #547 (line in Coconut source)


@_coconut_tco  #551 (line in Coconut source)
def bitAnd(a: Expr, b: T.Any) -> Expr:  #551 (line in Coconut source)
    """
    bitAnd, bitOr, bitXor :: (Columnable w, Bits w) => Expr w -> Expr w -> Expr w
    """  #554 (line in Coconut source)
    return _coconut_tail_call_of(_builtin2)("bitAnd", (_coconut.operator.and_), None, a, b, Just("&"), True, 7)  #555 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bitAnd)  #551 (line in Coconut source)


@_coconut_tco  #558 (line in Coconut source)
def bitOr(a: Expr, b: T.Any) -> Expr:  #558 (line in Coconut source)
    return _coconut_tail_call_of(_builtin2)("bitOr", (_coconut.operator.or_), None, a, b, Just("|"), True, 5)  #559 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bitOr)  #558 (line in Coconut source)


@_coconut_tco  #562 (line in Coconut source)
def bitXor(a: Expr, b: T.Any) -> Expr:  #562 (line in Coconut source)
    return _coconut_tail_call_of(_builtin2)("bitXor", (_coconut.operator.xor), None, a, b, Just("^"), True, 6)  #563 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bitXor)  #562 (line in Coconut source)


@_coconut_tco  #566 (line in Coconut source)
def complement(a: Expr) -> Expr:  #566 (line in Coconut source)
    """
    complement :: (Columnable w, Bits w) => Expr w -> Expr w
    """  #569 (line in Coconut source)
    return _coconut_tail_call_of(_builtin)("complement", (_coconut.operator.inv), _same, a)  #570 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(complement)  #566 (line in Coconut source)


@_coconut_tco  #573 (line in Coconut source)
def shiftL(a: Expr, b: T.Any) -> Expr:  #573 (line in Coconut source)
    """
    shiftL, shiftR :: (Columnable w, Bits w) => Expr w -> Expr Int -> Expr w
    """  #576 (line in Coconut source)
    return _coconut_tail_call_of(_builtin2)("shiftL", (_coconut.operator.lshift), None, a, b, Just("<<"), False, 8)  #577 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shiftL)  #573 (line in Coconut source)


@_coconut_tco  #580 (line in Coconut source)
def shiftR(a: Expr, b: T.Any) -> Expr:  #580 (line in Coconut source)
    return _coconut_tail_call_of(_builtin2)("shiftR", (_coconut.operator.rshift), None, a, b, Just(">>"), False, 8)  #581 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shiftR)  #580 (line in Coconut source)


@_coconut_tco  #584 (line in Coconut source)
def roundNumber(  #584 (line in Coconut source)
    offset: _builtins.float,  #585 (line in Coconut source)
    step: _builtins.float,  #586 (line in Coconut source)
    mode: str,  #587 (line in Coconut source)
    expr: Expr  #588 (line in Coconut source)
    ) -> Expr:  #589 (line in Coconut source)
    """
    roundNumber :: Double -> Double -> Text -> Expr Double -> Expr Double
    -- to a multiple of step, from offset; mode is "floor", "ceil", or "nearest"
    """  #593 (line in Coconut source)
    return _coconut_tail_call_of(_builtin)(  #594 (line in Coconut source)
        f"roundNumber {show(offset)} {show(step)} {show(mode)}",  #595 (line in Coconut source)
        lambda x: _rounded(offset, step, mode, x),  #596 (line in Coconut source)
        _gives(_builtins.float),  #597 (line in Coconut source)
        expr)  #598 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(roundNumber)  #584 (line in Coconut source)


def _rounded(  #602 (line in Coconut source)
    offset: _builtins.float,  #603 (line in Coconut source)
    step: _builtins.float,  #604 (line in Coconut source)
    mode: str,  #605 (line in Coconut source)
    x: _builtins.float  #606 (line in Coconut source)
    ) -> _builtins.float:  #607 (line in Coconut source)
    if step <= 0 or not _math.isfinite(x):  #608 (line in Coconut source)
        return x  #609 (line in Coconut source)
    q = (x - offset) / step  #610 (line in Coconut source)
    steps = (  #611 (line in Coconut source)
        _math.floor(q + 1e-12) if mode == "floor"  #612 (line in Coconut source)
        else _math.ceil(q - 1e-12) if mode == "ceil"  #613 (line in Coconut source)
        else _math.floor(q + 1e-12) + 1 if mode in ("next", "next-1")  #614 (line in Coconut source)
        else _math.floor(q + 0.5 + 1e-12) if q >= 0  #615 (line in Coconut source)
        else _math.ceil(q - 0.5 - 1e-12))  #616 (line in Coconut source)
    result = offset + step * steps - (1.0 if mode == "next-1" else 0.0)  #618 (line in Coconut source)
    return 0.0 if abs(result) < 1e-12 else result  #619 (line in Coconut source)


# Missing values:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rounded)  #602 (line in Coconut source)


@_coconut_tco  #625 (line in Coconut source)
def toMaybe(expr: Expr) -> Expr:  #625 (line in Coconut source)
    """
    toMaybe :: Columnable a => Expr a -> Expr (Maybe a)
    """  #628 (line in Coconut source)
    return _coconut_tail_call_of(_builtin)("toMaybe", Just, nullable, expr, False)  #629 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toMaybe)  #625 (line in Coconut source)


@_coconut_tco  #632 (line in Coconut source)
def fromMaybe(default: T.Any, expr: Expr) -> Expr:  #632 (line in Coconut source)
    """
    fromMaybe :: Columnable a => a -> Expr (Maybe a) -> Expr a
    """  #635 (line in Coconut source)
    return _coconut_tail_call_of(_builtin)(  #636 (line in Coconut source)
        "fromMaybe " + show(default),  #637 (line in Coconut source)
        lambda x: _from_maybe(default, x) if (isinstance)(x, (Just, Nothing)) else x,  #638 (line in Coconut source)
        baseType,  #639 (line in Coconut source)
        expr,  #640 (line in Coconut source)
        False)  #641 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromMaybe)  #632 (line in Coconut source)


@_coconut_tco  #645 (line in Coconut source)
def isJust(expr: Expr) -> Expr:  #645 (line in Coconut source)
    """
    isJust, isNothing, isNotNull, isNull
        :: Columnable a => Expr (Maybe a) -> Expr Bool
    """  #649 (line in Coconut source)
    return _coconut_tail_call_of(_builtin)(  #650 (line in Coconut source)
        "isJust", lambda x: not (isinstance)(x, Nothing), _gives(_builtins.bool), expr, False)  #651 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isJust)  #645 (line in Coconut source)


@_coconut_tco  #655 (line in Coconut source)
def isNothing(expr: Expr) -> Expr:  #655 (line in Coconut source)
    return _coconut_tail_call_of(_builtin)(  #655 (line in Coconut source)
        "isNothing", lambda x: (isinstance)(x, Nothing), _gives(_builtins.bool), expr, False)  #656 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNothing)  #655 (line in Coconut source)


isNotNull = isJust  #660 (line in Coconut source)
isNull = isNothing  #661 (line in Coconut source)


@_coconut_tco  #664 (line in Coconut source)
def fromJust(expr: Expr) -> Expr:  #664 (line in Coconut source)
    """
    fromJust :: Columnable a => Expr (Maybe a) -> Expr a
    """  #667 (line in Coconut source)
    return _coconut_tail_call_of(_builtin)("fromJust", _unsafely, baseType, expr, False)  #668 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromJust)  #664 (line in Coconut source)


@_coconut_tco  #671 (line in Coconut source)
def whenPresent(f: _coconut.typing.Callable[[T.Any], T.Any], expr: Expr) -> Expr:  #671 (line in Coconut source)
    """
    whenPresent
        :: (Columnable a, Columnable b) => (a -> b) -> Expr (Maybe a) -> Expr (Maybe b)
    """  #675 (line in Coconut source)
    return _coconut_tail_call_of(Unary)(UnaryOp("whenPresent", f), toExpr(expr))  #676 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenPresent)  #671 (line in Coconut source)


@_coconut_tco  #679 (line in Coconut source)
def whenBothPresent(f: _coconut.typing.Callable[[T.Any, T.Any], T.Any], a: Expr, b: Expr) -> Expr:  #679 (line in Coconut source)
    """
    whenBothPresent
        :: (a -> b -> c) -> Expr (Maybe a) -> Expr (Maybe b) -> Expr (Maybe c)
    """  #683 (line in Coconut source)
    return _coconut_tail_call_of(nullLift2)(f, a, b)  #684 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenBothPresent)  #679 (line in Coconut source)


@_coconut_tco  #687 (line in Coconut source)
def bind(f: _coconut.typing.Callable[[T.Any], T.Any], expr: Expr) -> Expr:  #687 (line in Coconut source)
    """
    bind :: Monad m => (a -> m b) -> Expr (m a) -> Expr (m b)
    """  #690 (line in Coconut source)
    return _coconut_tail_call_of(lift)(lambda x: (_bind)(x, f), expr)  #691 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bind)  #687 (line in Coconut source)


@_coconut_tco  #694 (line in Coconut source)
def recode(mapping: _coconut.typing.Union[T.Mapping[T.Any, T.Any], _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, T.Any])]], expr: Expr) -> Expr:  #694 (line in Coconut source)
    """
    recode
        :: (Columnable a, Columnable b) => [(a, b)] -> Expr a -> Expr (Maybe b)
    -- each value's counterpart in the mapping, if there is one
    """  #699 (line in Coconut source)
    return _coconut_tail_call_of(_builtin)(  #700 (line in Coconut source)
        "recode " + show(_pairs(mapping)),  #701 (line in Coconut source)
        lambda x: _lookup(_pairs(mapping), x),  #702 (line in Coconut source)
        _gives(nullable(commonType([y for _, y in _pairs(mapping)]))),  #703 (line in Coconut source)
        expr)  #704 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recode)  #694 (line in Coconut source)


@_coconut_tco  #708 (line in Coconut source)
def recodeWithDefault(  #708 (line in Coconut source)
    default: T.Any,  #709 (line in Coconut source)
    mapping: _coconut.typing.Union[T.Mapping[T.Any, T.Any], _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, T.Any])]],  #710 (line in Coconut source)
    expr: Expr  #711 (line in Coconut source)
    ) -> Expr:  #712 (line in Coconut source)
    """
    recodeWithDefault
        :: (Columnable a, Columnable b) => b -> [(a, b)] -> Expr a -> Expr b
    """  #716 (line in Coconut source)
    return _coconut_tail_call_of(_builtin)(  #717 (line in Coconut source)
        f"recodeWithDefault {show(default)} {show(_pairs(mapping))}",  #718 (line in Coconut source)
        lambda x: _from_maybe(default, _lookup(_pairs(mapping), x)),  #719 (line in Coconut source)
        _gives(commonType([default,] + [y for _, y in _pairs(mapping)])),  #720 (line in Coconut source)
        expr)  #721 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recodeWithDefault)  #708 (line in Coconut source)


@_coconut_tco  #725 (line in Coconut source)
def _pairs(  #725 (line in Coconut source)
    mapping: _coconut.typing.Union[T.Mapping[T.Any, T.Any], _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, T.Any])]]  #726 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[T.Any, T.Any])]:  #727 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.list)(mapping.items() if (isinstance)(mapping, T.Mapping) else mapping)  #728 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pairs)  #725 (line in Coconut source)


@_coconut_tco  #731 (line in Coconut source)
def _lookup(pairs: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, T.Any])], x: T.Any) -> Maybe[T.Any]:  #731 (line in Coconut source)
    return _coconut_tail_call_of(listToMaybe)([value for key, value in pairs if key == x])  #732 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lookup)  #731 (line in Coconut source)


@_coconut_tco  #735 (line in Coconut source)
def recodeWithCondition(  #735 (line in Coconut source)
    fallback: T.Any,  #736 (line in Coconut source)
    cases: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Callable[[Expr], Expr], T.Any])],  #737 (line in Coconut source)
    expr: Expr  #738 (line in Coconut source)
    ) -> Expr:  #739 (line in Coconut source)
    """
    recodeWithCondition
        :: Expr b -> [(Expr a -> Expr Bool, b)] -> Expr a -> Expr b
    -- the value of the first condition that holds
    """  #744 (line in Coconut source)
    return _coconut_tail_call_of(_builtins_reduce)(  #745 (line in Coconut source)
        lambda rest, pair: ifThenElse(pair[0](expr), pair[1], rest),  #746 (line in Coconut source)
        _builtins.reversed(cases),  #747 (line in Coconut source)
        toExpr(fallback))  #748 (line in Coconut source)


# Text:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recodeWithCondition)  #735 (line in Coconut source)


@_coconut_tco  #755 (line in Coconut source)
def _text(name: str, f: _coconut.typing.Callable[[str], str], expr: Expr) -> Expr:  #755 (line in Coconut source)
    return _coconut_tail_call_of(_builtin)(  #755 (line in Coconut source)
        name, f, _gives(str), expr)  #756 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text)  #755 (line in Coconut source)


@_coconut_tco  #760 (line in Coconut source)
def contains(needle: str, expr: Expr) -> Expr:  #760 (line in Coconut source)
    """
    contains :: Text -> Expr Text -> Expr Bool
    """  #763 (line in Coconut source)
    return _coconut_tail_call_of(_builtin2)("contains", lambda x, y: y in x, _builtins.bool, expr, needle, precedence=4)  #764 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contains)  #760 (line in Coconut source)


@_coconut_tco  #767 (line in Coconut source)
def length(expr: Expr) -> Expr:  #767 (line in Coconut source)
    """
    length, textLength :: Expr Text -> Expr Int
    """  #770 (line in Coconut source)
    return _coconut_tail_call_of(_builtin)("textLength", len, _gives(_builtins.int), expr)  #771 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #767 (line in Coconut source)


textLength = length  #774 (line in Coconut source)


@_coconut_tco  #777 (line in Coconut source)
def splitOn(separator: str, expr: Expr) -> Expr:  #777 (line in Coconut source)
    """
    splitOn :: Text -> Expr Text -> Expr [Text]
    """  #780 (line in Coconut source)
    return _coconut_tail_call_of(_builtin)("splitOn", _coconut.operator.methodcaller("split", separator), _gives(listOf(str)), expr)  #781 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitOn)  #777 (line in Coconut source)


@_coconut_tco  #784 (line in Coconut source)
def match(regex: str, expr: Expr) -> Expr:  #784 (line in Coconut source)
    """
    match :: Text -> Expr Text -> Expr (Maybe Text)
    -- what matches a regular expression first, in Python's syntax
    """  #788 (line in Coconut source)
    return _coconut_tail_call_of(_builtin)(  #789 (line in Coconut source)
        f"match {show(regex)}",  #790 (line in Coconut source)
        lambda x: Just(found[0]) if (found := _re.search(regex, x)) else nothing,  #791 (line in Coconut source)
        _gives(Maybe[str]),  #792 (line in Coconut source)
        expr)  #793 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(match)  #784 (line in Coconut source)


@_coconut_tco  #797 (line in Coconut source)
def matchAll(regex: str, expr: Expr) -> Expr:  #797 (line in Coconut source)
    """
    matchAll :: Text -> Expr Text -> Expr [Text]
    """  #800 (line in Coconut source)
    return _coconut_tail_call_of(_builtin)(  #801 (line in Coconut source)
        f"matchAll {show(regex)}",  #802 (line in Coconut source)
        lambda x: [found[0] for found in _re.finditer(regex, x)],  #803 (line in Coconut source)
        _gives(listOf(str)),  #804 (line in Coconut source)
        expr)  #805 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchAll)  #797 (line in Coconut source)


@_coconut_tco  #809 (line in Coconut source)
def regexReplace(regex: str, replacement: str, expr: Expr) -> Expr:  #809 (line in Coconut source)
    """
    regexReplace :: Text -> Text -> Expr Text -> Expr Text
    """  #812 (line in Coconut source)
    return _coconut_tail_call_of(_text)(  #813 (line in Coconut source)
        f"regexReplace {show(regex)} {show(replacement)}",  #814 (line in Coconut source)
        lambda x: _re.sub(regex, replacement, x),  #815 (line in Coconut source)
        expr)  #816 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(regexReplace)  #809 (line in Coconut source)


class _coconut_union_Occurrence(_coconut.union_base):  #820 (line in Coconut source)
    """
    data Occurrence = First | Last | Nth Int
    """  #823 (line in Coconut source)
    __slots__ = ()  #820 (line in Coconut source)
    if TYPE_CHECKING:  #820 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[First], _coconut.typing.Type[Last], _coconut.typing.Type[Nth]], ...]]'  #820 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Occurrence]]'  #820 (line in Coconut source)
    else:  #820 (line in Coconut source)
        _coconut_union_variants = ('First', 'Last', 'Nth')  #820 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Occurrence = _coconut.class_named(_coconut_py_str('Occurrence'))(_coconut_union_Occurrence)  #820 (line in Coconut source)
class First(_coconut_union_Occurrence, _coconut.collections.namedtuple("First", ()), _coconut.union_variant):  #824 (line in Coconut source)
    __slots__ = ()  #824 (line in Coconut source)
    _coconut_is_data = True  #824 (line in Coconut source)
    __match_args__ = ()  #824 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #824 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #824 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #824 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #824 (line in Coconut source)
    def __eq__(self, other):  #824 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #824 (line in Coconut source)
    def __hash__(self):  #824 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #824 (line in Coconut source)
    if not TYPE_CHECKING:  #824 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #824 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #824 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #824 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #824 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #824 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #824 (line in Coconut source)

class Last(_coconut_union_Occurrence, _coconut.collections.namedtuple("Last", ()), _coconut.union_variant):  #825 (line in Coconut source)
    __slots__ = ()  #825 (line in Coconut source)
    _coconut_is_data = True  #825 (line in Coconut source)
    __match_args__ = ()  #825 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #825 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #825 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #825 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #825 (line in Coconut source)
    def __eq__(self, other):  #825 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #825 (line in Coconut source)
    def __hash__(self):  #825 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #825 (line in Coconut source)
    if not TYPE_CHECKING:  #825 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #825 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #825 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #825 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #825 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #825 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #825 (line in Coconut source)

class Nth(_coconut_union_Occurrence, _coconut.NamedTuple("Nth", [("n", '_builtins.int')]), _coconut.union_variant):  #826 (line in Coconut source)
    __slots__ = ()  #826 (line in Coconut source)
    _coconut_is_data = True  #826 (line in Coconut source)
    __match_args__ = ('n',)  #826 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #826 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #826 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #826 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #826 (line in Coconut source)
    def __eq__(self, other):  #826 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #826 (line in Coconut source)
    def __hash__(self):  #826 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #826 (line in Coconut source)
    if not TYPE_CHECKING:  #826 (line in Coconut source)
        n: _builtins.int  #826 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #826 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #826 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #826 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #826 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #826 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #826 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #826 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #826 (line in Coconut source)


if TYPE_CHECKING:  #820 (line in Coconut source)
    Occurrence: _coconut.typing.TypeAlias = First | Last | Nth  #820 (line in Coconut source)
else:  #820 (line in Coconut source)
    _coconut_union_Occurrence.__union_variants__ = (First, Last, Nth)  #820 (line in Coconut source)
    _coconut_union_Occurrence.__union__ = _coconut_union_Occurrence  #820 (line in Coconut source)
    Occurrence = _coconut_union_Occurrence  #820 (line in Coconut source)

class _coconut_union_MatchBoundary(_coconut.union_base):  #829 (line in Coconut source)
    """
    data MatchBoundary = BeforeMatch | AfterMatch
    """  #832 (line in Coconut source)
    __slots__ = ()  #829 (line in Coconut source)
    if TYPE_CHECKING:  #829 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[BeforeMatch], _coconut.typing.Type[AfterMatch]], ...]]'  #829 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_MatchBoundary]]'  #829 (line in Coconut source)
    else:  #829 (line in Coconut source)
        _coconut_union_variants = ('BeforeMatch', 'AfterMatch')  #829 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_MatchBoundary = _coconut.class_named(_coconut_py_str('MatchBoundary'))(_coconut_union_MatchBoundary)  #829 (line in Coconut source)
class BeforeMatch(_coconut_union_MatchBoundary, _coconut.collections.namedtuple("BeforeMatch", ()), _coconut.union_variant):  #833 (line in Coconut source)
    __slots__ = ()  #833 (line in Coconut source)
    _coconut_is_data = True  #833 (line in Coconut source)
    __match_args__ = ()  #833 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #833 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #833 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #833 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #833 (line in Coconut source)
    def __eq__(self, other):  #833 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #833 (line in Coconut source)
    def __hash__(self):  #833 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #833 (line in Coconut source)
    if not TYPE_CHECKING:  #833 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #833 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #833 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #833 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #833 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #833 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #833 (line in Coconut source)

class AfterMatch(_coconut_union_MatchBoundary, _coconut.collections.namedtuple("AfterMatch", ()), _coconut.union_variant):  #834 (line in Coconut source)
    __slots__ = ()  #834 (line in Coconut source)
    _coconut_is_data = True  #834 (line in Coconut source)
    __match_args__ = ()  #834 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #834 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #834 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #834 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #834 (line in Coconut source)
    def __eq__(self, other):  #834 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #834 (line in Coconut source)
    def __hash__(self):  #834 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #834 (line in Coconut source)
    if not TYPE_CHECKING:  #834 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #834 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #834 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #834 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #834 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #834 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #834 (line in Coconut source)



if TYPE_CHECKING:  #829 (line in Coconut source)
    MatchBoundary: _coconut.typing.TypeAlias = BeforeMatch | AfterMatch  #829 (line in Coconut source)
else:  #829 (line in Coconut source)
    _coconut_union_MatchBoundary.__union_variants__ = (BeforeMatch, AfterMatch)  #829 (line in Coconut source)
    _coconut_union_MatchBoundary.__union__ = _coconut_union_MatchBoundary  #829 (line in Coconut source)
    MatchBoundary = _coconut_union_MatchBoundary  #829 (line in Coconut source)

@_coconut_tco  #837 (line in Coconut source)
def positionOf(  #837 (line in Coconut source)
    occurrence: Occurrence,  #838 (line in Coconut source)
    regex: str,  #839 (line in Coconut source)
    boundary: MatchBoundary,  #840 (line in Coconut source)
    expr: Expr  #841 (line in Coconut source)
    ) -> Expr:  #842 (line in Coconut source)
    """
    positionOf :: Occurrence -> Text -> MatchBoundary -> Expr Text -> Expr Int
    -- where a match of a regular expression starts or ends, or the text's length
    """  #846 (line in Coconut source)
    return _coconut_tail_call_of(_builtin)(  #847 (line in Coconut source)
        ("positionAfter " if (isinstance)(boundary, AfterMatch) else "positionBefore ")  #848 (line in Coconut source)
        + f"{show(occurrence)} {show(regex)}",  #849 (line in Coconut source)
        lambda x: _position(occurrence, _builtins.list(_re.finditer(regex, x)), boundary, x),  #850 (line in Coconut source)
        _gives(_builtins.int),  #851 (line in Coconut source)
        expr)  #852 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(positionOf)  #837 (line in Coconut source)


if TYPE_CHECKING:  #856 (line in Coconut source)
    @_coconut_tco  #856 (line in Coconut source)
    def _position(occurrence: Occurrence, found: _coconut.typing.Sequence[T.Any], boundary: MatchBoundary, text: str) -> _builtins.int:  #856 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #856 (line in Coconut source)
            if _coconut.isinstance(occurrence, First) or _coconut.isinstance(occurrence, Last) or _coconut.isinstance(occurrence, Nth):  #856 (line in Coconut source)
                pass  #856 (line in Coconut source)
            else:  #856 (line in Coconut source)
                _coconut.match_must_be_total(occurrence)  #856 (line in Coconut source)
        if not found:  #863 (line in Coconut source)
            return len(text)  #863 (line in Coconut source)
        if _coconut.isinstance(occurrence, First):  #864 (line in Coconut source)
            return _boundary(found[0], boundary)  #864 (line in Coconut source)
        if _coconut.isinstance(occurrence, Last):  #865 (line in Coconut source)
            return _boundary(found[-1], boundary)  #865 (line in Coconut source)
        if _coconut.isinstance(occurrence, Nth):  #866 (line in Coconut source)
            n = occurrence.n  #866 (line in Coconut source)
            return _boundary(found[n], boundary) if 0 <= n < len(found) else len(text)  #867 (line in Coconut source)


        raise _coconut.NotImplementedError  #856 (line in Coconut source)
else:  #856 (line in Coconut source)
    @_coconut_tco  #856 (line in Coconut source)
    @_coconut_match_params('1 occurrence, found, boundary, text', {"occurrence": 'Occurrence', "found": '_coconut.typing.Sequence[T.Any]', "boundary": 'MatchBoundary', "text": 'str', "return": '_builtins.int'})  #856 (line in Coconut source)
    def _position(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #856 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #856 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #856 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #856 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #856 (line in Coconut source)
        if not _coconut_match_check_2:  #863 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #863 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("found" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("text" in _coconut_match_kwargs)):  #863 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_args[1]  #863 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("text")  #863 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_8  #863 (line in Coconut source)
                if not _coconut_match_kwargs:  #863 (line in Coconut source)
                    _coconut_match_check_2 = True  #863 (line in Coconut source)
            if _coconut_match_check_2:  #863 (line in Coconut source)
                found = _coconut_match_set_name_found  #863 (line in Coconut source)
                text = _coconut_match_set_name_text  #863 (line in Coconut source)
                if not found:  #863 (line in Coconut source)

                    return _coconut_tail_call_of(len)(text)  #863 (line in Coconut source)
                else:  #863 (line in Coconut source)
                    _coconut_match_check_2 = False  #863 (line in Coconut source)

        if not _coconut_match_check_2:  #864 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #864 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("found" not in _coconut_match_kwargs) and ("boundary" not in _coconut_match_kwargs):  #864 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #864 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_args[1]  #864 (line in Coconut source)
                _coconut_match_set_name_boundary = _coconut_match_args[2]  #864 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, First if TYPE_CHECKING or _coconut_type(First) is _coconut_type else _coconut_checkable(First)):  #864 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is First and _coconut.len(_coconut_match_temp_9) == 0 else _coconut_match_data_fields(_coconut_match_temp_9, First, 'First', 0)  #864 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #864 (line in Coconut source)
                        if not _coconut_match_kwargs:  #864 (line in Coconut source)
                            _coconut_match_check_2 = True  #864 (line in Coconut source)
            if _coconut_match_check_2:  #864 (line in Coconut source)
                found = _coconut_match_set_name_found  #864 (line in Coconut source)
                boundary = _coconut_match_set_name_boundary  #864 (line in Coconut source)

                return _coconut_tail_call_of(_boundary)(found[0], boundary)  #864 (line in Coconut source)

        if not _coconut_match_check_2:  #865 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #865 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("found" not in _coconut_match_kwargs) and ("boundary" not in _coconut_match_kwargs):  #865 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #865 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_args[1]  #865 (line in Coconut source)
                _coconut_match_set_name_boundary = _coconut_match_args[2]  #865 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Last if TYPE_CHECKING or _coconut_type(Last) is _coconut_type else _coconut_checkable(Last)):  #865 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is Last and _coconut.len(_coconut_match_temp_11) == 0 else _coconut_match_data_fields(_coconut_match_temp_11, Last, 'Last', 0)  #865 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #865 (line in Coconut source)
                        if not _coconut_match_kwargs:  #865 (line in Coconut source)
                            _coconut_match_check_2 = True  #865 (line in Coconut source)
            if _coconut_match_check_2:  #865 (line in Coconut source)
                found = _coconut_match_set_name_found  #865 (line in Coconut source)
                boundary = _coconut_match_set_name_boundary  #865 (line in Coconut source)

                return _coconut_tail_call_of(_boundary)(found[-1], boundary)  #865 (line in Coconut source)

        if not _coconut_match_check_2:  #866 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #866 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("found" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("boundary" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("text" in _coconut_match_kwargs)):  #866 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #866 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("found")  #866 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("boundary")  #866 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("text")  #866 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Nth if TYPE_CHECKING or _coconut_type(Nth) is _coconut_type else _coconut_checkable(Nth)):  #866 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is Nth and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, Nth, 'Nth', 1)  #866 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_14  #866 (line in Coconut source)
                    _coconut_match_set_name_boundary = _coconut_match_temp_15  #866 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_16  #866 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #866 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_17[0]  #866 (line in Coconut source)
                        if not _coconut_match_kwargs:  #866 (line in Coconut source)
                            _coconut_match_check_2 = True  #866 (line in Coconut source)
            if _coconut_match_check_2:  #866 (line in Coconut source)
                n = _coconut_match_set_name_n  #866 (line in Coconut source)
                found = _coconut_match_set_name_found  #866 (line in Coconut source)
                boundary = _coconut_match_set_name_boundary  #866 (line in Coconut source)
                text = _coconut_match_set_name_text  #866 (line in Coconut source)

                if 0 <= n < len(found):  #867 (line in Coconut source)
                    return _coconut_tail_call_of(_boundary)(found[n], boundary)  #867 (line in Coconut source)
                return _coconut_tail_call_of(len)(text)  #867 (line in Coconut source)



        if _coconut_match_check_2 is False:  #856 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _position', _coconut_match_args, _coconut_match_kwargs)  #856 (line in Coconut source)




@_coconut_tco  #870 (line in Coconut source)
def _boundary(found: T.Any, boundary: MatchBoundary) -> _builtins.int:  #870 (line in Coconut source)
    if (isinstance)(boundary, AfterMatch):  #871 (line in Coconut source)
        return _coconut_tail_call_of(found.end)()  #871 (line in Coconut source)
    return _coconut_tail_call_of(found.start)()  #871 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_boundary)  #870 (line in Coconut source)


@_coconut_tco  #874 (line in Coconut source)
def substring(start: T.Any, end: T.Any, expr: Expr) -> Expr:  #874 (line in Coconut source)
    """
    substring :: Expr Int -> Expr Int -> Expr Text -> Expr Text
    -- the characters from one place up to another
    """  #878 (line in Coconut source)
    return _coconut_tail_call_of(App)(  #879 (line in Coconut source)
        App(App(Prim("substring", _substring), toExpr(start)), toExpr(end)), toExpr(expr))  #880 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(substring)  #874 (line in Coconut source)


def _substring(start: _builtins.int) -> T.Any:  #884 (line in Coconut source)
    return lambda end: lambda text: text[_builtins.max(0, start):_builtins.max(0, end)]  #885 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_substring)  #884 (line in Coconut source)


@_coconut_tco  #888 (line in Coconut source)
def appendText(a: T.Any, b: T.Any) -> Expr:  #888 (line in Coconut source)
    """
    appendText :: Expr Text -> Expr Text -> Expr Text
    """  #891 (line in Coconut source)
    return _coconut_tail_call_of(_builtin2)("concat", (_coconut.operator.add), str, a, b, Just("++"), False, 5)  #892 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appendText)  #888 (line in Coconut source)


@_coconut_tco  #895 (line in Coconut source)
def concatText(parts: _coconut.typing.Sequence[Expr]) -> Expr:  #895 (line in Coconut source)
    """
    concatText :: [Expr Text] -> Expr Text
    """  #898 (line in Coconut source)
    if parts:  #903 (line in Coconut source)
        return _coconut_tail_call_of(_builtins_reduce)(  #900 (line in Coconut source)
                lambda rest, part: appendText(part, rest), parts[-2::-1], parts[-1])  #901 (line in Coconut source)
    return _coconut_tail_call_of(lit)("")  #903 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatText)  #895 (line in Coconut source)


@_coconut_tco  #907 (line in Coconut source)
def toLower(expr: Expr) -> Expr:  #907 (line in Coconut source)
    """
    toLower, toUpper, toTitle, strip, collapseSpaces, digits, letters
        :: Expr Text -> Expr Text
    """  #911 (line in Coconut source)
    return _coconut_tail_call_of(_text)("toLower", ((lambda _coconut_obj: _coconut_obj.lower()) if TYPE_CHECKING else _coconut.operator.methodcaller("lower")), expr)  #912 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toLower)  #907 (line in Coconut source)


@_coconut_tco  #915 (line in Coconut source)
def toUpper(expr: Expr) -> Expr:  #915 (line in Coconut source)
    return _coconut_tail_call_of(_text)("toUpper", ((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")), expr)  #915 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toUpper)  #915 (line in Coconut source)


@_coconut_tco  #918 (line in Coconut source)
def toTitle(expr: Expr) -> Expr:  #918 (line in Coconut source)
    return _coconut_tail_call_of(_text)("toTitle", ((lambda _coconut_obj: _coconut_obj.title()) if TYPE_CHECKING else _coconut.operator.methodcaller("title")), expr)  #918 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toTitle)  #918 (line in Coconut source)


@_coconut_tco  #921 (line in Coconut source)
def strip(expr: Expr) -> Expr:  #921 (line in Coconut source)
    return _coconut_tail_call_of(_text)("strip", ((lambda _coconut_obj: _coconut_obj.strip()) if TYPE_CHECKING else _coconut.operator.methodcaller("strip")), expr)  #921 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strip)  #921 (line in Coconut source)


@_coconut_tco  #924 (line in Coconut source)
def collapseSpaces(expr: Expr) -> Expr:  #924 (line in Coconut source)
    return _coconut_tail_call_of(_text)("collapseSpaces", lambda x: _re.sub(r"\s+", " ", x), expr)  #925 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(collapseSpaces)  #924 (line in Coconut source)


@_coconut_tco  #928 (line in Coconut source)
def digits(expr: Expr) -> Expr:  #928 (line in Coconut source)
    return _coconut_tail_call_of(_text)("digits", lambda x: "".join(_builtins.filter(isDigit, x)), expr)  #929 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(digits)  #928 (line in Coconut source)


@_coconut_tco  #932 (line in Coconut source)
def letters(expr: Expr) -> Expr:  #932 (line in Coconut source)
    return _coconut_tail_call_of(_text)("letters", lambda x: "".join(_builtins.filter(isAlpha, x)), expr)  #933 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(letters)  #932 (line in Coconut source)


@_coconut_tco  #936 (line in Coconut source)
def charShape(expr: Expr) -> Expr:  #936 (line in Coconut source)
    """
    charShape :: Expr Text -> Expr Text
    -- what text looks like: a for letters, 9 for digits, so "AB-123" is "a-9"
    """  #940 (line in Coconut source)
    return _coconut_tail_call_of(_text)("charShape", _shape, expr)  #941 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(charShape)  #936 (line in Coconut source)


def _shape(text: str) -> str:  #944 (line in Coconut source)
    classes = "".join(["a" if isAlpha(c) else "9" if isDigit(c) else c for c in text])  #945 (line in Coconut source)
    return "".join([c for i, c in enumerate(classes) if classes[i + 1:i + 2] != c])  #946 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shape)  #944 (line in Coconut source)


@_coconut_tco  #949 (line in Coconut source)
def removeChars(chars: str, expr: Expr) -> Expr:  #949 (line in Coconut source)
    """
    removeChars :: Text -> Expr Text -> Expr Text
    """  #952 (line in Coconut source)
    return _coconut_tail_call_of(_text)(  #953 (line in Coconut source)
        f"removeChars {show(chars)}", lambda x: "".join([c for c in x if c not in chars]), expr)  #954 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeChars)  #949 (line in Coconut source)


@_coconut_tco  #958 (line in Coconut source)
def splitIndex(separator: str, i: _builtins.int, expr: Expr) -> Expr:  #958 (line in Coconut source)
    """
    splitIndex :: Text -> Int -> Expr Text -> Expr Text
    -- the part of the text with this index, or none of it
    """  #962 (line in Coconut source)
    return _coconut_tail_call_of(_text)(  #963 (line in Coconut source)
        f"splitIndex {show(separator)} {i}",  #964 (line in Coconut source)
        lambda x: "" if not separator or i < 0 else "".join(x.split(separator)[i:i + 1]),  #965 (line in Coconut source)
        expr)  #966 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitIndex)  #958 (line in Coconut source)


@_coconut_tco  #970 (line in Coconut source)
def readIntMaybe(expr: Expr) -> Expr:  #970 (line in Coconut source)
    """
    readIntMaybe :: Expr Text -> Expr (Maybe Int)
    """  #973 (line in Coconut source)
    return _coconut_tail_call_of(_builtin)("readIntMaybe", readInt, _gives(Maybe[_builtins.int]), expr)  #974 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readIntMaybe)  #970 (line in Coconut source)


@_coconut_tco  #977 (line in Coconut source)
def readIntOr(default: _builtins.int, expr: Expr) -> Expr:  #977 (line in Coconut source)
    """
    readIntOr :: Int -> Expr Text -> Expr Int
    """  #980 (line in Coconut source)
    return _coconut_tail_call_of(_builtin)(  #981 (line in Coconut source)
        f"readIntOr {default}",  #982 (line in Coconut source)
        _coconut_base_compose(readInt, (_with_default(default), 0, False)),  #983 (line in Coconut source)
        _gives(_builtins.int),  #984 (line in Coconut source)
        expr)  #985 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readIntOr)  #977 (line in Coconut source)


@_coconut_tco  #989 (line in Coconut source)
def parseNumber(expr: Expr) -> Expr:  #989 (line in Coconut source)
    """
    parseNumber :: Expr Text -> Expr Double
    -- "$1,234.50", "1.234,50", and the like, or NaN
    """  #993 (line in Coconut source)
    return _coconut_tail_call_of(_builtin)(  #994 (line in Coconut source)
        "parseNumber",  #995 (line in Coconut source)
        _coconut_base_compose(parseNumberText, (_with_default(_math.nan), 0, False)),  #996 (line in Coconut source)
        _gives(_builtins.float),  #997 (line in Coconut source)
        expr)  #998 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseNumber)  #989 (line in Coconut source)


@_coconut_tco  #1002 (line in Coconut source)
def parseNumberText(raw: str) -> Maybe[_builtins.float]:  #1002 (line in Coconut source)
    """
    parseNumberText :: Text -> Maybe Double
    """  #1005 (line in Coconut source)
    found = _re.fullmatch(  #1006 (line in Coconut source)
        r"([-+]?)\s*[$€£¥₹ ]*(-?)\s*([0-9.,]+(?:[eE][-+]?[0-9]+)?)", raw.strip())  #1007 (line in Coconut source)
    if found is None:  #1009 (line in Coconut source)
        return nothing  #1010 (line in Coconut source)
    sign, sign2, number = found.groups()  #1011 (line in Coconut source)
    decimal_comma = (  #1012 (line in Coconut source)
        number.rindex(",") > number.rindex(".") if "," in number and "." in number  #1013 (line in Coconut source)
        else number.count(",") == 1 and len(number.split(",")[1]) != 3)  #1014 (line in Coconut source)
    plain = (  #1016 (line in Coconut source)
        number.replace(".", "").replace(",", ".") if decimal_comma  #1017 (line in Coconut source)
        else number.replace(",", ""))  #1018 (line in Coconut source)
    return _coconut_tail_call_of(readDouble(plain).__fmap__)(  #1020 (line in Coconut source)
        lambda x: -x if (sign == "-") != (sign2 == "-") else x)  #1021 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseNumberText)  #1002 (line in Coconut source)


@_coconut_tco  #1025 (line in Coconut source)
def formatNumber(description: str, expr: Expr) -> Expr:  #1025 (line in Coconut source)
    """
    formatNumber :: Text -> Expr Double -> Expr Text
    -- described by f2 for two decimals, g2 for at most two, or m2 for at least
    --  two; after ",:" for thousands' separators ("eu:" for 1.234,5 and "in:" for
    --  12,34,567), z5: for zeros up to five digits, and before those s-3: for
    --  a power of ten that it's multiplied by
    """  #1032 (line in Coconut source)
    return _coconut_tail_call_of(_text)(  #1033 (line in Coconut source)
        f"formatNumber {show(description)}",  #1034 (line in Coconut source)
        lambda x: _format_number(description, _builtins.float(x)),  #1035 (line in Coconut source)
        expr)  #1036 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatNumber)  #1025 (line in Coconut source)


@_coconut_tco  #1040 (line in Coconut source)
def _format_number(description: str, x0: _builtins.float) -> str:  #1040 (line in Coconut source)
    parts = _re.fullmatch(  #1041 (line in Coconut source)
        r"(?:s(-?\d+):?)?(?:(eu|in|,):)?(?:z(\d+):?)?(.*)", description)  #1042 (line in Coconut source)
    if parts is None or not _math.isfinite(x0):  #1044 (line in Coconut source)
        return _coconut_tail_call_of(show)(x0)  #1045 (line in Coconut source)
    scale, grouping, width, core = parts.groups()  #1046 (line in Coconut source)
    scaled = x0 * 10.0**_builtins.int((0 if scale is None else scale))  #1047 (line in Coconut source)
    x = 0.0 if abs(scaled) < 1e-12 else scaled  #1048 (line in Coconut source)
    whole, _, decimals = _number_text(core, abs(x)).partition(".")  #1049 (line in Coconut source)
    grouped = _grouped(grouping, whole.rjust(_builtins.int((0 if width is None else width)), "0"))  #1050 (line in Coconut source)
    return (  #1051 (line in Coconut source)
        "-" * (x < 0)  #1052 (line in Coconut source)
        + grouped  #1053 (line in Coconut source)
        + (("," if grouping == "eu" else ".") + decimals if decimals else ""))  #1054 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format_number)  #1040 (line in Coconut source)


if TYPE_CHECKING:  #1058 (line in Coconut source)
    @_coconut_tco  #1058 (line in Coconut source)
    def _number_text(core: str, x: _builtins.float) -> str:  #1058 (line in Coconut source)

        _coconut_case_item_0 = core  #1060 (line in Coconut source)
        if _coconut.bool():  #1060 (line in Coconut source)
            _coconut_case_n_0 = _coconut_sentinel  #1060 (line in Coconut source)
            if _coconut_case_n_0.isdigit():  #1060 (line in Coconut source)
                return f"{x:.{_coconut_case_n_0}f}"  #1060 (line in Coconut source)
        _coconut_case_item_1 = core  #1061 (line in Coconut source)
        if _coconut.bool():  #1061 (line in Coconut source)
            _coconut_case_n_1 = _coconut_sentinel  #1061 (line in Coconut source)
            if _coconut_case_n_1.isdigit():  #1061 (line in Coconut source)
                return _without_zeros(f"{x:.{_coconut_case_n_1}f}")  #1061 (line in Coconut source)
        _coconut_case_item_2 = core  #1062 (line in Coconut source)
        if _coconut.bool():  #1062 (line in Coconut source)
            _coconut_case_n_2 = _coconut_sentinel  #1062 (line in Coconut source)
            if _coconut_case_n_2.isdigit():  #1062 (line in Coconut source)
                whole, _, decimals = _without_zeros(f"{x:.7f}").partition(".")  #1063 (line in Coconut source)
                filled = decimals.ljust(_builtins.int(_coconut_case_n_2), "0")  #1064 (line in Coconut source)
                return whole + ("." + filled if filled else "")  #1065 (line in Coconut source)
        return _without_zeros(f"{x:.7f}")  #1066 (line in Coconut source)


else:  #1058 (line in Coconut source)
    @_coconut_tco  #1058 (line in Coconut source)
    @_coconut_match_params('1 core, x', {"core": 'str', "x": '_builtins.float', "return": 'str'})  #1058 (line in Coconut source)
    def _number_text(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1058 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #1058 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1058 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1058 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1058 (line in Coconut source)
        if not _coconut_match_check_3:  #1060 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1060 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #1060 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("f")):  #1060 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #1060 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0][1:]  #1060 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_18  #1060 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_19  #1060 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1060 (line in Coconut source)
                        _coconut_match_check_3 = True  #1060 (line in Coconut source)
            if _coconut_match_check_3:  #1060 (line in Coconut source)
                n = _coconut_match_set_name_n  #1060 (line in Coconut source)
                x = _coconut_match_set_name_x  #1060 (line in Coconut source)
                if n.isdigit():  #1060 (line in Coconut source)

                    return f"{x:.{n}f}"  #1060 (line in Coconut source)
                else:  #1060 (line in Coconut source)
                    _coconut_match_check_3 = False  #1060 (line in Coconut source)

        if not _coconut_match_check_3:  #1061 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1061 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #1061 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("g")):  #1061 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #1061 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0][1:]  #1061 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20  #1061 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_21  #1061 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1061 (line in Coconut source)
                        _coconut_match_check_3 = True  #1061 (line in Coconut source)
            if _coconut_match_check_3:  #1061 (line in Coconut source)
                n = _coconut_match_set_name_n  #1061 (line in Coconut source)
                x = _coconut_match_set_name_x  #1061 (line in Coconut source)
                if n.isdigit():  #1061 (line in Coconut source)

                    return _coconut_tail_call_of(_without_zeros)(f"{x:.{n}f}")  #1061 (line in Coconut source)
                else:  #1061 (line in Coconut source)
                    _coconut_match_check_3 = False  #1061 (line in Coconut source)

        if not _coconut_match_check_3:  #1062 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1062 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #1062 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("m")):  #1062 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #1062 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0][1:]  #1062 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_22  #1062 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_23  #1062 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1062 (line in Coconut source)
                        _coconut_match_check_3 = True  #1062 (line in Coconut source)
            if _coconut_match_check_3:  #1062 (line in Coconut source)
                n = _coconut_match_set_name_n  #1062 (line in Coconut source)
                x = _coconut_match_set_name_x  #1062 (line in Coconut source)
                if n.isdigit():  #1062 (line in Coconut source)

                    whole, _, decimals = _without_zeros(f"{x:.7f}").partition(".")  #1063 (line in Coconut source)
                    filled = decimals.ljust(_builtins.int(n), "0")  #1064 (line in Coconut source)
                    return whole + ("." + filled if filled else "")  #1065 (line in Coconut source)
                else:  #1062 (line in Coconut source)
                    _coconut_match_check_3 = False  #1062 (line in Coconut source)

        if not _coconut_match_check_3:  #1066 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1066 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #1066 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #1066 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_24  #1066 (line in Coconut source)
                if not _coconut_match_kwargs:  #1066 (line in Coconut source)
                    _coconut_match_check_3 = True  #1066 (line in Coconut source)
            if _coconut_match_check_3:  #1066 (line in Coconut source)
                x = _coconut_match_set_name_x  #1066 (line in Coconut source)

                return _coconut_tail_call_of(_without_zeros)(f"{x:.7f}")  #1066 (line in Coconut source)



        if _coconut_match_check_3 is False:  #1058 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _number_text', _coconut_match_args, _coconut_match_kwargs)  #1058 (line in Coconut source)




@_coconut_tco  #1069 (line in Coconut source)
def _without_zeros(text: str) -> str:  #1069 (line in Coconut source)
    if "." in text:  #1070 (line in Coconut source)
        return _coconut_tail_call_of(text.rstrip("0").removesuffix)(".")  #1070 (line in Coconut source)
    return text  #1070 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_zeros)  #1069 (line in Coconut source)


if TYPE_CHECKING:  #1073 (line in Coconut source)
    @_coconut_tco  #1073 (line in Coconut source)
    def _grouped(grouping: _coconut.typing.Optional[str], digits: str) -> str:  #1073 (line in Coconut source)

        if grouping == ",":  #1075 (line in Coconut source)
            return _in_groups(3, ",", digits)  #1075 (line in Coconut source)
        if grouping == "eu":  #1076 (line in Coconut source)
            return _in_groups(3, ".", digits)  #1076 (line in Coconut source)
        if grouping == "in":  #1077 (line in Coconut source)
            if len(digits) > 3:  #1077 (line in Coconut source)
                return _in_groups(2, ",", digits[:-3]) + "," + digits[-3:]  #1078 (line in Coconut source)
        return digits  #1079 (line in Coconut source)


else:  #1073 (line in Coconut source)
    @_coconut_tco  #1073 (line in Coconut source)
    @_coconut_match_params('1 grouping, digits', {"grouping": '_coconut.typing.Optional[str]', "digits": 'str', "return": 'str'})  #1073 (line in Coconut source)
    def _grouped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1073 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #1073 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1073 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1073 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1073 (line in Coconut source)
        if not _coconut_match_check_4:  #1075 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1075 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("digits" in _coconut_match_kwargs)):  #1075 (line in Coconut source)
                if _coconut_match_args[0] == ",":  #1075 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("digits")  #1075 (line in Coconut source)
                    _coconut_match_set_name_digits = _coconut_match_temp_25  #1075 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1075 (line in Coconut source)
                        _coconut_match_check_4 = True  #1075 (line in Coconut source)
            if _coconut_match_check_4:  #1075 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #1075 (line in Coconut source)

                return _coconut_tail_call_of(_in_groups)(3, ",", digits)  #1075 (line in Coconut source)

        if not _coconut_match_check_4:  #1076 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1076 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("digits" in _coconut_match_kwargs)):  #1076 (line in Coconut source)
                if _coconut_match_args[0] == "eu":  #1076 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("digits")  #1076 (line in Coconut source)
                    _coconut_match_set_name_digits = _coconut_match_temp_26  #1076 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1076 (line in Coconut source)
                        _coconut_match_check_4 = True  #1076 (line in Coconut source)
            if _coconut_match_check_4:  #1076 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #1076 (line in Coconut source)

                return _coconut_tail_call_of(_in_groups)(3, ".", digits)  #1076 (line in Coconut source)

        if not _coconut_match_check_4:  #1077 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1077 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("digits" in _coconut_match_kwargs)):  #1077 (line in Coconut source)
                if _coconut_match_args[0] == "in":  #1077 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("digits")  #1077 (line in Coconut source)
                    _coconut_match_set_name_digits = _coconut_match_temp_27  #1077 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1077 (line in Coconut source)
                        _coconut_match_check_4 = True  #1077 (line in Coconut source)
            if _coconut_match_check_4:  #1077 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #1077 (line in Coconut source)
                if len(digits) > 3:  #1077 (line in Coconut source)

                    return _in_groups(2, ",", digits[:-3]) + "," + digits[-3:]  #1078 (line in Coconut source)
                else:  #1077 (line in Coconut source)
                    _coconut_match_check_4 = False  #1077 (line in Coconut source)

        if not _coconut_match_check_4:  #1079 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1079 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("digits" in _coconut_match_kwargs)):  #1079 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("digits")  #1079 (line in Coconut source)
                _coconut_match_set_name_digits = _coconut_match_temp_28  #1079 (line in Coconut source)
                if not _coconut_match_kwargs:  #1079 (line in Coconut source)
                    _coconut_match_check_4 = True  #1079 (line in Coconut source)
            if _coconut_match_check_4:  #1079 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #1079 (line in Coconut source)

                return digits  #1079 (line in Coconut source)



        if _coconut_match_check_4 is False:  #1073 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _grouped', _coconut_match_args, _coconut_match_kwargs)  #1073 (line in Coconut source)




@_coconut_tco  #1082 (line in Coconut source)
def _in_groups(n: _builtins.int, separator: str, digits: str) -> str:  #1082 (line in Coconut source)
    return _coconut_tail_call_of(separator.join)(  #1083 (line in Coconut source)
        (digits[_builtins.max(0, i - n):i]  #1084 (line in Coconut source)
        for i in reversed(range(len(digits), 0, -n))))  #1085 (line in Coconut source)


# Times:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_groups)  #1082 (line in Coconut source)


@_coconut_tco  #1092 (line in Coconut source)
def parseDate(dateFormat: str, expr: Expr, tp: Type=Day) -> Expr:  #1092 (line in Coconut source)
    """
    parseDate
        :: (ParseTime t, Columnable t) => Text -> Expr Text -> Expr (Maybe t)
    """  #1096 (line in Coconut source)
    return _coconut_tail_call_of(_builtin)(  #1097 (line in Coconut source)
        f"parseDate {dateFormat}",  #1098 (line in Coconut source)
        lambda x: readTime(tp, dateFormat, x),  #1099 (line in Coconut source)
        _gives(Maybe[tp]),  #1100 (line in Coconut source)
        expr)  #1101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseDate)  #1092 (line in Coconut source)


@_coconut_tco  #1105 (line in Coconut source)
def daysBetween(a: Expr, b: T.Any) -> Expr:  #1105 (line in Coconut source)
    """
    daysBetween :: Expr Day -> Expr Day -> Expr Int
    """  #1108 (line in Coconut source)
    return _coconut_tail_call_of(_builtin2)("daysBetween", diffDays, _builtins.int, a, b, precedence=2)  #1109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(daysBetween)  #1105 (line in Coconut source)


@_coconut_tco  #1112 (line in Coconut source)
def reformatDate(from_: str, to: str, expr: Expr) -> Expr:  #1112 (line in Coconut source)
    """
    reformatDate :: Text -> Text -> Expr Text -> Expr Text
    -- a date in another format, or the text as it is if it isn't one
    """  #1116 (line in Coconut source)
    return _coconut_tail_call_of(_text)(  #1117 (line in Coconut source)
        f"reformatDate {show(from_)} {show(to)}",  #1118 (line in Coconut source)
        lambda x: (  #1119 (line in Coconut source)
            formatTime(defaultTimeLocale, to, day.x)  #1120 (line in Coconut source)
            if (isinstance)((day := readTime(Day, from_, x)), Just) else x),  #1121 (line in Coconut source)
        expr)  #1123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reformatDate)  #1112 (line in Coconut source)


_DATE_TIMES: T.Tuple[str, ...] = (  #1127 (line in Coconut source)
    "%Y-%m-%dT%H:%M:%SZ", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M",  #1128 (line in Coconut source)
    "%m/%d/%Y %H:%M:%S", "%m/%d/%Y %H:%M", "%d/%m/%Y %H:%M:%S", "%d/%m/%Y %H:%M",  #1129 (line in Coconut source)
    "%d-%b-%Y %H:%M:%S", "%d-%b-%Y %H:%M", "%b %d, %Y %H:%M:%S",  #1130 (line in Coconut source)
    "%m/%d/%Y %I:%M:%S %p", "%m/%d/%Y %I:%M %p", "%H:%M:%S", "%H:%M", "%H.%M",  #1131 (line in Coconut source)
    "%I:%M:%S%p", "%I:%M%p", "%I:%M %p", "%I%p", "%I %p")  #1132 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1127 (line in Coconut source)

_DATES: T.Tuple[str, ...] = (  #1135 (line in Coconut source)
    "%Y-%m-%d", "%Y/%m/%d", "%m/%d/%Y", "%d/%m/%Y", "%d.%m.%Y", "%m.%d.%Y",  #1136 (line in Coconut source)
    "%d-%m-%Y", "%m-%d-%Y", "%Y%m%d", "%d %b %Y", "%d %B %Y", "%b %d %Y", "%B %d %Y",  #1137 (line in Coconut source)
    "%b %d, %Y", "%B %d, %Y", "%d-%b-%Y", "%Y %j", "%d/%m", "%m/%d")  #1138 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1135 (line in Coconut source)


@_coconut_tco  #1142 (line in Coconut source)
def parseDateTime(expr: Expr) -> Expr:  #1142 (line in Coconut source)
    """
    parseDateTime :: Expr Text -> Expr UTCTime
    -- in any of the usual formats
    """  #1146 (line in Coconut source)
    return _coconut_tail_call_of(_builtin)(  #1147 (line in Coconut source)
        "parseDateTime", _coconut_base_compose(parseDateTimeText, (_a_time, 0, False)), _gives(UTCTime), expr)  #1148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseDateTime)  #1142 (line in Coconut source)


if TYPE_CHECKING:  #1152 (line in Coconut source)
    @_coconut_tco  #1152 (line in Coconut source)
    def _a_time(x: Maybe[UTCTime]) -> UTCTime:  #1152 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #1152 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(x, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1152 (line in Coconut source)
                pass  #1152 (line in Coconut source)
            else:  #1152 (line in Coconut source)
                _coconut.match_must_be_total(x)  #1152 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #1154 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1155 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #1154 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #1154 (line in Coconut source)
            return _coconut_case_x_1  #1154 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1155 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #1155 (line in Coconut source)
            return error("parseDateTime: unparseable")  #1155 (line in Coconut source)


        raise _coconut.NotImplementedError  #1152 (line in Coconut source)
else:  #1152 (line in Coconut source)
    @_coconut_tco  #1152 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'Maybe[UTCTime]', "return": 'UTCTime'})  #1152 (line in Coconut source)
    def _a_time(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1152 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #1152 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1152 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1152 (line in Coconut source)
        if not _coconut_match_check_5:  #1154 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1154 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #1154 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #1154 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, Just, 'Just', 1)  # type: _coconut_matched_fields  #1154 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #1154 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_30[0]  #1154 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1154 (line in Coconut source)
                            _coconut_match_check_5 = True  #1154 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #1154 (line in Coconut source)
                        _coconut_match_check_5 = None  #1154 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_29, Just, 'Just', 1, ())  #1154 (line in Coconut source)
            if _coconut_match_check_5:  #1154 (line in Coconut source)
                x = _coconut_match_set_name_x  #1154 (line in Coconut source)

                return x  #1154 (line in Coconut source)

        if not _coconut_match_check_5:  #1155 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1155 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #1155 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #1155 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1155 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #1155 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1155 (line in Coconut source)
                            _coconut_match_check_5 = True  #1155 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #1155 (line in Coconut source)
                        _coconut_match_check_5 = None  #1155 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_31, Nothing, 'Nothing', 0, ())  #1155 (line in Coconut source)
            if _coconut_match_check_5:  #1155 (line in Coconut source)

                return _coconut_tail_call_of(error)("parseDateTime: unparseable")  #1155 (line in Coconut source)



        if not _coconut_match_check_5:  #1152 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _a_time', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_1)  #1152 (line in Coconut source)




@_coconut_tco  #1158 (line in Coconut source)
def parseDateTimeText(raw: str) -> Maybe[UTCTime]:  #1158 (line in Coconut source)
    """
    parseDateTimeText :: Text -> Maybe UTCTime
    """  #1161 (line in Coconut source)
    text = raw.strip().replace("--", "-")  #1162 (line in Coconut source)
    compact = _re.fullmatch(r"([01]?\d|2[0-3])([0-5]\d)", text)  #1163 (line in Coconut source)
    times = (readTime(UTCTime, fmt, text) for fmt in _DATE_TIMES)  #1164 (line in Coconut source)
    days = (  #1165 (line in Coconut source)
        readTime(Day, fmt, text).__fmap__(lambda d: UTCTime(d, secondsToDiffTime(0)))  #1166 (line in Coconut source)
        for fmt in _DATES)  #1167 (line in Coconut source)
    return _coconut_tail_call_of(next)(  #1169 (line in Coconut source)
        (found for found in _coconut.itertools.chain.from_iterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: times), _coconut_eager_thunk(lambda: days))) if (isinstance)(found, Just)),  #1170 (line in Coconut source)
        nothing if compact is None else Just(  #1171 (line in Coconut source)
            UTCTime(  #1172 (line in Coconut source)
                fromGregorian(1970, 1, 1),  #1173 (line in Coconut source)
                secondsToDiffTime(  #1174 (line in Coconut source)
                    _builtins.int(compact[1]) * 3600 + _builtins.int(compact[2]) * 60))))  #1175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseDateTimeText)  #1158 (line in Coconut source)


@_coconut_tco  #1182 (line in Coconut source)
def roundDateTime(  #1182 (line in Coconut source)
    offset: _builtins.int,  #1183 (line in Coconut source)
    step: _builtins.int,  #1184 (line in Coconut source)
    mode: str,  #1185 (line in Coconut source)
    expr: Expr  #1186 (line in Coconut source)
    ) -> Expr:  #1187 (line in Coconut source)
    """
    roundDateTime :: Int -> Int -> Text -> Expr UTCTime -> Expr UTCTime
    -- to a multiple of step seconds from offset, as roundNumber rounds numbers
    """  #1191 (line in Coconut source)
    return _coconut_tail_call_of(_builtin)(  #1192 (line in Coconut source)
        f"roundDateTime {offset} {step} {show(mode)}",  #1193 (line in Coconut source)
        lambda x: _rounded_time(offset, step, mode, x),  #1194 (line in Coconut source)
        _gives(UTCTime),  #1195 (line in Coconut source)
        expr)  #1196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(roundDateTime)  #1182 (line in Coconut source)


@_coconut_tco  #1200 (line in Coconut source)
def _rounded_time(  #1200 (line in Coconut source)
    offset: _builtins.int,  #1201 (line in Coconut source)
    step: _builtins.int,  #1202 (line in Coconut source)
    mode: str,  #1203 (line in Coconut source)
    x: UTCTime  #1204 (line in Coconut source)
    ) -> UTCTime:  #1205 (line in Coconut source)
    if step <= 0:  #1206 (line in Coconut source)
        return x  #1207 (line in Coconut source)
    since = _math.floor(utcTimeToPOSIXSeconds(x)) - offset  #1208 (line in Coconut source)
    steps = (  #1209 (line in Coconut source)
        since // step if mode == "floor"  #1210 (line in Coconut source)
        else (since + step - 1) // step if mode == "ceil"  #1211 (line in Coconut source)
        else since // step + 1 if mode.startswith("next")  #1212 (line in Coconut source)
        else (since + step // 2) // step)  #1213 (line in Coconut source)
    less = {"next-60": 60, "next-1": 1}.get(mode, 0)  #1215 (line in Coconut source)
    return _coconut_tail_call_of(posixSecondsToUTCTime)(  #1216 (line in Coconut source)
        secondsToNominalDiffTime(offset + steps * step - less))  #1217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rounded_time)  #1200 (line in Coconut source)


@_coconut_tco  #1221 (line in Coconut source)
def formatDateTime(fmt: str, expr: Expr) -> Expr:  #1221 (line in Coconut source)
    """
    formatDateTime :: Text -> Expr UTCTime -> Expr Text
    -- in strftime's format, where %#W is the week of the month
    """  #1225 (line in Coconut source)
    return _coconut_tail_call_of(_text)(f"formatDateTime {show(fmt)}", lambda x: _format_time(fmt, x), expr)  #1226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatDateTime)  #1221 (line in Coconut source)


@_coconut_tco  #1229 (line in Coconut source)
def _format_time(fmt: str, x: T.Any) -> str:  #1229 (line in Coconut source)
    _, _, day = toGregorian(x.utctDay)  #1230 (line in Coconut source)
    return _coconut_tail_call_of(formatTime)(  #1231 (line in Coconut source)
        defaultTimeLocale, fmt.replace("%#W", str((day - 1) // 7 + 1)), x)  #1232 (line in Coconut source)


# Lists:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format_time)  #1229 (line in Coconut source)


@_coconut_tco  #1239 (line in Coconut source)
def _list_maybe(tp: Type) -> Type:  #1239 (line in Coconut source)
    return _coconut_tail_call_of(nullable)(elementType(tp))  #1239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_list_maybe)  #1239 (line in Coconut source)


@_coconut_tco  #1242 (line in Coconut source)
def firstOrNothing(expr: Expr) -> Expr:  #1242 (line in Coconut source)
    """
    firstOrNothing, lastOrNothing, listMaximumMaybe
        :: Columnable a => Expr [a] -> Expr (Maybe a)
    """  #1246 (line in Coconut source)
    return _coconut_tail_call_of(_builtin)("firstOrNothing", listToMaybe, _list_maybe, expr)  #1247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(firstOrNothing)  #1242 (line in Coconut source)


@_coconut_tco  #1250 (line in Coconut source)
def lastOrNothing(expr: Expr) -> Expr:  #1250 (line in Coconut source)
    return _coconut_tail_call_of(_builtin)("lastOrNothing", lambda xs: listToMaybe(xs[-1:]), _list_maybe, expr)  #1251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lastOrNothing)  #1250 (line in Coconut source)


@_coconut_tco  #1254 (line in Coconut source)
def listMaximumMaybe(expr: Expr) -> Expr:  #1254 (line in Coconut source)
    return _coconut_tail_call_of(_builtin)(  #1254 (line in Coconut source)
        "listMaximumMaybe",  #1255 (line in Coconut source)
        lambda xs: Just(_builtins.max(xs)) if xs else nothing,  #1256 (line in Coconut source)
        _list_maybe,  #1257 (line in Coconut source)
        expr)  #1258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listMaximumMaybe)  #1254 (line in Coconut source)


@_coconut_tco  #1262 (line in Coconut source)
def listMaximumOr(default: T.Any, expr: Expr) -> Expr:  #1262 (line in Coconut source)
    """
    listMaximumOr :: (Columnable a, Ord a) => a -> Expr [a] -> Expr a
    """  #1265 (line in Coconut source)
    return _coconut_tail_call_of(_builtin)(  #1266 (line in Coconut source)
        f"listMaximumOr {show(default)}",  #1267 (line in Coconut source)
        lambda xs: _builtins.max(xs, default=default),  #1268 (line in Coconut source)
        elementType,  #1269 (line in Coconut source)
        expr)  #1270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listMaximumOr)  #1262 (line in Coconut source)


@_coconut_tco  #1274 (line in Coconut source)
def listSum(expr: Expr) -> Expr:  #1274 (line in Coconut source)
    """
    listSum :: (Columnable a, Num a) => Expr [a] -> Expr a
    """  #1277 (line in Coconut source)
    return _coconut_tail_call_of(_builtin)("listSum", _builtins.sum, elementType, expr)  #1278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listSum)  #1274 (line in Coconut source)


@_coconut_tco  #1281 (line in Coconut source)
def listReverse(expr: Expr) -> Expr:  #1281 (line in Coconut source)
    """
    listReverse, listNub :: Columnable a => Expr [a] -> Expr [a]
    """  #1284 (line in Coconut source)
    return _coconut_tail_call_of(_builtin)("listReverse", lambda xs: xs[::-1], _same, expr)  #1285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listReverse)  #1281 (line in Coconut source)


@_coconut_tco  #1288 (line in Coconut source)
def listNub(expr: Expr) -> Expr:  #1288 (line in Coconut source)
    return _coconut_tail_call_of(_builtin)(  #1288 (line in Coconut source)
        "listNub", lambda xs: _builtins.list({hashable(x): x for x in xs}.values()), _same, expr)  #1289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listNub)  #1288 (line in Coconut source)


@_coconut_tco  #1293 (line in Coconut source)
def listLength(expr: Expr) -> Expr:  #1293 (line in Coconut source)
    """
    listLength :: Columnable a => Expr [a] -> Expr Int
    """  #1296 (line in Coconut source)
    return _coconut_tail_call_of(_builtin)("listLength", len, _gives(_builtins.int), expr)  #1297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listLength)  #1293 (line in Coconut source)


@_coconut_tco  #1300 (line in Coconut source)
def listFilter(predicate: _coconut.typing.Callable[[Expr], Expr], expr: Expr) -> Expr:  #1300 (line in Coconut source)
    """
    listFilter
        :: Columnable a => (Expr a -> Expr Bool) -> Expr [a] -> Expr [a]
    """  #1304 (line in Coconut source)
    return _coconut_tail_call_of(App)(  #1305 (line in Coconut source)
        App(  #1306 (line in Coconut source)
            Prim(  #1307 (line in Coconut source)
                "filter",  #1308 (line in Coconut source)
                (lambda f: lambda xs: [x for x in xs if f(x) in (True, Just(True))])),  #1309 (line in Coconut source)
            lam(predicate)),  #1311 (line in Coconut source)
        toExpr(expr))  #1313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listFilter)  #1300 (line in Coconut source)


@_coconut_tco  #1317 (line in Coconut source)
def listMap(f: _coconut.typing.Callable[[Expr], Expr], expr: Expr) -> Expr:  #1317 (line in Coconut source)
    """
    listMap
        :: (Columnable a, Columnable b) => (Expr a -> Expr b) -> Expr [a] -> Expr [b]
    """  #1321 (line in Coconut source)
    return _coconut_tail_call_of(App)(  #1322 (line in Coconut source)
        App(Prim("map", (lambda g: lambda xs: [g(x) for x in xs])), lam(f)),  #1323 (line in Coconut source)
        toExpr(expr))  #1324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listMap)  #1317 (line in Coconut source)


@_coconut_tco  #1328 (line in Coconut source)
def listFold(f: _coconut.typing.Callable[[Expr, Expr], Expr], start: T.Any, expr: Expr) -> Expr:  #1328 (line in Coconut source)
    """
    listFold :: (Expr b -> Expr a -> Expr b) -> Expr b -> Expr [a] -> Expr b
    """  #1331 (line in Coconut source)
    return _coconut_tail_call_of(App)(  #1332 (line in Coconut source)
        App(  #1333 (line in Coconut source)
            App(Prim("foldl", _fold_curried), lam(lambda acc: lam(lambda x: f(acc, x)))),  #1334 (line in Coconut source)
            toExpr(start)),  #1335 (line in Coconut source)
        toExpr(expr))  #1337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listFold)  #1328 (line in Coconut source)


def _fold_curried(f: T.Any) -> T.Any:  #1341 (line in Coconut source)
    return lambda start: lambda xs: _builtins_reduce(lambda acc, x: f(acc)(x), xs, start)  #1342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fold_curried)  #1341 (line in Coconut source)


@_coconut_tco  #1345 (line in Coconut source)
def listCount(predicate: _coconut.typing.Callable[[Expr], Expr], expr: Expr) -> Expr:  #1345 (line in Coconut source)
    """
    listCount :: Columnable a => (Expr a -> Expr Bool) -> Expr [a] -> Expr Int
    """  #1348 (line in Coconut source)
    return _coconut_tail_call_of(listLength)(listFilter(predicate, expr))  #1349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listCount)  #1345 (line in Coconut source)


@_coconut_tco  #1352 (line in Coconut source)
def flatten(expr: Expr) -> Expr:  #1352 (line in Coconut source)
    """
    flatten :: Columnable a => Expr [[a]] -> Expr [a]
    """  #1355 (line in Coconut source)
    return _coconut_tail_call_of(_builtin)("flatten", lambda xs: [x for ys in xs for x in ys], elementType, expr)  #1356 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(flatten)  #1352 (line in Coconut source)
