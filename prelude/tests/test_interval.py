#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3dceb626

# Compiled with Coconut version 3.4.0-post_dev44
# This file was compiled from ../../prelude-source/tests/test_interval.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.Interval and the rest of data-interval, and Data.ExtendedReal, whose cases are the packages' own."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import datetime  #3 (line in Coconut source)
import math  #4 (line in Coconut source)
if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)
from fractions import Fraction  #6 (line in Coconut source)

import pytest  #8 (line in Coconut source)

import prelude.Data.IntegerInterval as II  #10 (line in Coconut source)
import prelude.Data.Interval as I  #11 (line in Coconut source)
import prelude.Data.IntervalMap.Lazy as IntervalMap  #12 (line in Coconut source)
from prelude.Data.IntervalMap import Strict  #13 (line in Coconut source)
from prelude.Data import IntervalSet  #14 (line in Coconut source)
from prelude import Just  #15 (line in Coconut source)
from prelude import Nothing  #15 (line in Coconut source)
from prelude import read  #15 (line in Coconut source)
from prelude import show  #15 (line in Coconut source)
from prelude.base.classes import fmap  #16 (line in Coconut source)
from prelude.base.num import acos  #17 (line in Coconut source)
from prelude.base.num import acosh  #17 (line in Coconut source)
from prelude.base.num import asin  #17 (line in Coconut source)
from prelude.base.num import asinh  #17 (line in Coconut source)
from prelude.base.num import atan  #17 (line in Coconut source)
from prelude.base.num import atanh  #17 (line in Coconut source)
from prelude.base.num import cos  #17 (line in Coconut source)
from prelude.base.num import cosh  #17 (line in Coconut source)
from prelude.base.num import exp  #17 (line in Coconut source)
from prelude.base.num import log  #17 (line in Coconut source)
from prelude.base.num import signum  #17 (line in Coconut source)
from prelude.base.num import sin  #17 (line in Coconut source)
from prelude.base.num import sinh  #17 (line in Coconut source)
from prelude.base.num import sqrt  #17 (line in Coconut source)
from prelude.base.num import tan  #17 (line in Coconut source)
from prelude.base.num import tanh  #17 (line in Coconut source)
from prelude.base.foldable import traverse  #35 (line in Coconut source)
from prelude.Data.ExtendedReal import extended  #36 (line in Coconut source)
from prelude.Data.ExtendedReal import Finite  #36 (line in Coconut source)
from prelude.Data.ExtendedReal import fromRealFloat  #36 (line in Coconut source)
from prelude.Data.ExtendedReal import inf  #36 (line in Coconut source)
from prelude.Data.ExtendedReal import isFinite  #36 (line in Coconut source)
from prelude.Data.ExtendedReal import isInfinite  #36 (line in Coconut source)
from prelude.Data.ExtendedReal import NegInf  #36 (line in Coconut source)
from prelude.Data.ExtendedReal import PosInf  #36 (line in Coconut source)
from prelude.Data.ExtendedReal import toRealFloat  #36 (line in Coconut source)
from prelude.Data.Map import _coconut_op_U21  #47 (line in Coconut source)
from prelude.Data.Map import _coconut_op_U21_U3f  #47 (line in Coconut source)
from prelude.Data.Maybe import isJust  #48 (line in Coconut source)
from prelude.Data.Interval import Closed  #49 (line in Coconut source)
from prelude.Data.Interval import Interval  #49 (line in Coconut source)
from prelude.Data.Interval import Open  #49 (line in Coconut source)
from prelude.Data.Interval import empty  #49 (line in Coconut source)
from prelude.Data.Interval import whole  #49 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U3c_U3d_U2e_U2e_U3c_U3d  #50 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U3c_U3d_U2e_U2e_U3c  #50 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U3c_U2e_U2e_U3c_U3d  #50 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U3c_U2e_U2e_U3c  #50 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U3c_U21  #56 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U3c_U3d_U21  #56 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U3d_U3d_U21  #56 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U2f_U3d_U21  #56 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U3e_U3d_U21  #56 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U3e_U21  #56 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U3c_U3f  #64 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U3c_U3d_U3f  #64 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U3d_U3d_U3f  #64 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U2f_U3d_U3f  #64 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U3e_U3d_U3f  #64 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U3e_U3f  #64 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U3c_U3f_U3f  #72 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U3c_U3d_U3f_U3f  #72 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U3d_U3d_U3f_U3f  #72 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U2f_U3d_U3f_U3f  #72 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U3e_U3d_U3f_U3f  #72 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U3e_U3f_U3f  #72 (line in Coconut source)
from prelude.Data.IntervalRelation import invert  #80 (line in Coconut source)
from prelude.Data.IntervalRelation import JustBefore  #80 (line in Coconut source)
from prelude.Data.IntervalRelation import Starts  #80 (line in Coconut source)
from prelude.Data.IntervalRelation import Before  #80 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckResult  #81 (line in Coconut source)
from prelude.Test.QuickCheck import isSuccess  #81 (line in Coconut source)
from prelude.base.io import unIO  #82 (line in Coconut source)
from prelude.tests.helpers import raised  #83 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def holds(prop: T.Any) -> bool:  #86 (line in Coconut source)
    return _coconut_tail_call_of(isSuccess)(unIO(quickCheckResult(prop)))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(holds)  #86 (line in Coconut source)


if TYPE_CHECKING:  #89 (line in Coconut source)
    Q = _coconut.TypeAliasType("Q", 'Fraction')  # type: _coconut.typing.TypeAlias  #89 (line in Coconut source)
else:  #89 (line in Coconut source)
    Q = _coconut_type_alias('Q', 'Fraction', _coconut.globals())  #89 (line in Coconut source)

q = Fraction  #90 (line in Coconut source)


# Data.ExtendedReal:


def test_extended() -> None:  #96 (line in Coconut source)
    assert NegInf() < Finite(3) < PosInf()  #97 (line in Coconut source)
    assert Finite(3) == 3 and 3 < inf and -inf < 3 and Finite(3) != math.nan  #98 (line in Coconut source)
    assert sorted([inf, Finite(2), -inf, Finite(1)]) == [-inf, 1, 2, inf]  #99 (line in Coconut source)
    assert [inf - 5, 5 - inf, Finite(2) + 3, 2 * inf, -2 * inf, 0 * inf] == [  #100 (line in Coconut source)
        inf, -inf, 5, inf, -inf, 0]  #101 (line in Coconut source)
    assert [Finite(6) / 3, 1 / inf, inf / -2, abs(-inf), signum(-inf)] == [  #103 (line in Coconut source)
        2, 0, -inf, inf, -1]  #104 (line in Coconut source)
    assert (isinstance)(raised(lambda: inf - inf), ArithmeticError)  #106 (line in Coconut source)
    assert (isinstance)(raised(lambda: inf / 0), ZeroDivisionError)  #107 (line in Coconut source)
    assert (isinstance)(raised(lambda: fromRealFloat(math.nan)), ValueError)  #108 (line in Coconut source)
    assert fromRealFloat(-math.inf) == NegInf() and toRealFloat(inf) == math.inf  #109 (line in Coconut source)
    assert isFinite(extended(1.5)) and isInfinite(extended(math.inf))  #110 (line in Coconut source)
    assert hash(Finite(3)) == hash(3)  #111 (line in Coconut source)
    assert show([NegInf(), Finite(-1), PosInf()]) == "[NegInf,Finite (-1),PosInf]"  #112 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and I.Extended[int]  #113 (line in Coconut source)
    assert read("Finite 3", _coconut.Annotated['I.Extended[int]', _coconut_type_expr_0]) == Finite(3)  #113 (line in Coconut source)
    assert fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Finite(1)) == Finite(2) and fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), inf) == inf  #114 (line in Coconut source)


# Data.Interval:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_extended)  #96 (line in Coconut source)


def test_making() -> None:  #120 (line in Coconut source)
    assert ((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 0)) == empty == ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(1, 0)) == ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(inf, inf))  #121 (line in Coconut source)
    assert I.null((_coconut_op_U3c_U2e_U2e_U3c_U3d)(0, 0)) and not I.null((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(0, 0))  #122 (line in Coconut source)
    assert I.interval((0, Closed()), (inf, Closed())) == ((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, inf))  #123 (line in Coconut source)
    assert ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(0, math.inf)) == ((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, inf))  #124 (line in Coconut source)
    assert 0 in ((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 1)) and 1 not in ((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 1)) and 0 not in ((_coconut_op_U3c_U2e_U2e_U3c)(0, 1))  #125 (line in Coconut source)
    assert 10**30 in whole and 0 not in empty  #126 (line in Coconut source)
    assert I.extractSingleton(I.singleton(3)) == Just(3)  #127 (line in Coconut source)
    assert I.extractSingleton((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(0, 3)) == Nothing()  #128 (line in Coconut source)
    assert [f((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 3)) for f in (I.lowerBound, I.upperBound)] == [0, 3]  #129 (line in Coconut source)
    assert I.lowerBound_((_coconut_op_U3c_U2e_U2e_U3c)(0, inf)) == (0, Open())  #130 (line in Coconut source)
    assert I.fromUnorderedBounds((3, Closed()), (1, Open())) == ((_coconut_op_U3c_U2e_U2e_U3c_U3d)(1, 3))  #131 (line in Coconut source)
    assert I.intersections([]) == whole and I.hulls([]) == empty  #132 (line in Coconut source)
    assert I.isProperSubsetOf((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(0, 1), (_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(0, 2))  #133 (line in Coconut source)
    assert I.width((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 10)) == 10 and I.width(empty) == 0  #134 (line in Coconut source)
    assert (isinstance)(raised(lambda: I.width((_coconut_op_U3c_U2e_U2e_U3c)(0, inf))), ValueError)  #135 (line in Coconut source)
    assert I.mapMonotonic((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 10)) == ((_coconut_op_U3c_U3d_U2e_U2e_U3c)(1, 11))  #136 (line in Coconut source)
    assert I.mapAntiMonotonic((_coconut_minus), (_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 10)) == ((_coconut_op_U3c_U2e_U2e_U3c_U3d)(-10, 0))  #137 (line in Coconut source)
    assert I.pickup(empty) == Nothing() and isJust(I.pickup(whole))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_making)  #120 (line in Coconut source)


def test_dates() -> None:  #141 (line in Coconut source)
    @_coconut_tco  #142 (line in Coconut source)
    def _coconut_lambda_0(n: int):  #142 (line in Coconut source)
        return _coconut_tail_call_of(datetime.date)(2026, 1, n)  #142 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"int": lambda: int})  #142 (line in Coconut source)



    day = _coconut_lambda_0  #142 (line in Coconut source)
    trip = (_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(day(5), day(9))  #143 (line in Coconut source)
    assert day(9) in trip and day(10) not in trip  #144 (line in Coconut source)
    assert I.width(trip) == datetime.timedelta(days=4)  #145 (line in Coconut source)
    assert trip + datetime.timedelta(days=2) == ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(day(7), day(11)))  #146 (line in Coconut source)
    assert I.pickup(trip) == Just(day(7))  #147 (line in Coconut source)
    assert I.relate(trip, (_coconut_op_U3c_U3d_U2e_U2e_U3c)(day(10), day(12))) == Before()  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dates)  #141 (line in Coconut source)


def test_show_and_read() -> None:  #151 (line in Coconut source)
    shown = {  #152 (line in Coconut source)
        "Finite 0 <=..< PosInf": (_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, inf),  #153 (line in Coconut source)
        "NegInf <..<= Finite (-1)": (_coconut_op_U3c_U2e_U2e_U3c_U3d)(-inf, -1),  #154 (line in Coconut source)
        "Finite (1 % 2) <=..<= Finite (1 % 2)": I.singleton(q(1, 2)),  #155 (line in Coconut source)
        "empty": empty}  #156 (line in Coconut source)
    assert [show(i) for i in shown.values()] == [*shown,]  #158 (line in Coconut source)
    assert [read(s, Interval) for s in shown] == [*shown.values(),]  #159 (line in Coconut source)
    assert read("interval (Finite (0 % 1), Closed) (PosInf, Open)", Interval) == ((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0,  #160 (line in Coconut source)
        inf))  #161 (line in Coconut source)
    assert show(Just((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 1))) == "Just (Finite 0 <=..< Finite 1)"  #163 (line in Coconut source)
    assert read("Just (Finite 0 <=..< Finite 1)") == Just((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 1))  #164 (line in Coconut source)
    assert repr([(_coconut_op_U3c_U2e_U2e_U3c)(-inf, 3), empty]) == "[-inf <..< 3, empty]"  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_show_and_read)  #151 (line in Coconut source)


def test_simplest() -> None:  #168 (line in Coconut source)
    cases = [  #169 (line in Coconut source)
        (empty, Nothing()),  #170 (line in Coconut source)
        ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(-0.5, 0.5), Just(0)),  #171 (line in Coconut source)
        ((_coconut_op_U3c_U2e_U2e_U3c)(2, 3), Just(2.5)),  #172 (line in Coconut source)
        ((_coconut_op_U3c_U2e_U2e_U3c)(-3, -2), Just(-2.5)),  #173 (line in Coconut source)
        ((_coconut_op_U3c_U2e_U2e_U3c)(1.4142135623730951, 1.7320508075688772), Just(1.5)),  #174 (line in Coconut source)
        ((_coconut_op_U3c_U2e_U2e_U3c)(3.14155, 3.14165), Just(q(355, 113))),  #175 (line in Coconut source)
        ((_coconut_op_U3c_U2e_U2e_U3c)(q("1.1e-20"), q("1.2e-20")), Just(q(1, 83333333333333333334))),  #176 (line in Coconut source)
        ((_coconut_op_U3c_U3d_U2e_U2e_U3c)(3, inf), Just(3)),  #177 (line in Coconut source)
        ((_coconut_op_U3c_U2e_U2e_U3c)(0, inf), Just(1)),  #178 (line in Coconut source)
        ((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 1), Just(0))]  #179 (line in Coconut source)
    assert [I.simplestRationalWithin(i) for i, _ in cases] == [x for _, x in cases]  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_simplest)  #168 (line in Coconut source)


def test_comparing() -> None:  #184 (line in Coconut source)
    from_0, after_0, to_0, before_0 = ((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0,  #185 (line in Coconut source)
        inf), (_coconut_op_U3c_U2e_U2e_U3c)(0, inf), (_coconut_op_U3c_U2e_U2e_U3c_U3d)(-inf, 0), (_coconut_op_U3c_U2e_U2e_U3c)(-inf, 0))  #186 (line in Coconut source)
    assert [(_coconut_op_U3c_U21)(  #188 (line in Coconut source)
        to_0, from_0), (_coconut_op_U3c_U21)(before_0, from_0), (_coconut_op_U3c_U21)(to_0, after_0), (_coconut_op_U3c_U21)(from_0, ((_coconut_op_U3c_U3d_U2e_U2e_U3c)(1, inf)))  #189 (line in Coconut source)
        ] == [False, True, True, False]  #190 (line in Coconut source)
    assert not any([(_coconut_op_U3c_U3f)(from_0, to_0), (_coconut_op_U3c_U3f)(after_0, to_0), (_coconut_op_U3c_U3f)(from_0, before_0)])  #191 (line in Coconut source)
    assert [(_coconut_op_U3c_U3d_U3f)(from_0, to_0), (_coconut_op_U3c_U3d_U3f)(after_0, to_0), (_coconut_op_U3c_U3d_U3f)(from_0, before_0)] == [  #192 (line in Coconut source)
        True, False, False]  #193 (line in Coconut source)
    assert (_coconut_op_U3c_U3d_U21)(((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(1, 2)), ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(2, 3))) and (_coconut_op_U3e_U3d_U21)(((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(2, 3)), ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(1, 2)))  #195 (line in Coconut source)
    assert (_coconut_op_U3e_U21)(((_coconut_op_U3c_U2e_U2e_U3c_U3d)(2, 3)), ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(1, 2))) and (_coconut_op_U3d_U3d_U21)(I.singleton(1), 1)  #196 (line in Coconut source)
    assert (_coconut_op_U2f_U3d_U21)(((_coconut_op_U3c_U3d_U2e_U2e_U3c)(1, 2)), ((_coconut_op_U3c_U3d_U2e_U2e_U3c)(2, 3))) and (_coconut_op_U3d_U3d_U3f)(((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(1, 2)), ((_coconut_op_U3c_U3d_U2e_U2e_U3c)(2, 3)))  #197 (line in Coconut source)
    assert (_coconut_op_U2f_U3d_U3f)(((_coconut_op_U3c_U3d_U2e_U2e_U3c)(1, 2)), 1) and not ((_coconut_op_U2f_U3d_U3f)(I.singleton(1), 1))  #198 (line in Coconut source)
    assert (_coconut_op_U3e_U3d_U3f)(((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(1, 2)), 2) and not ((_coconut_op_U3e_U3f)(((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(1, 2)), 2)) and (_coconut_op_U3e_U3d_U3f)(2, ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(1, 2)))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_comparing)  #184 (line in Coconut source)


@pytest.mark.parametrize("find, compare", [  #202 (line in Coconut source)
    ((_coconut_op_U3c_U3f_U3f), (_coconut.operator.lt)),  #203 (line in Coconut source)
    ((_coconut_op_U3c_U3d_U3f_U3f), (_coconut.operator.le)),  #204 (line in Coconut source)
    ((_coconut_op_U3d_U3d_U3f_U3f), (_coconut.operator.eq)),  #205 (line in Coconut source)
    ((_coconut_op_U2f_U3d_U3f_U3f), (_coconut.operator.ne)),  #206 (line in Coconut source)
    ((_coconut_op_U3e_U3d_U3f_U3f), (_coconut.operator.ge)),  #207 (line in Coconut source)
    ((_coconut_op_U3e_U3f_U3f), (_coconut.operator.gt))])  #208 (line in Coconut source)
def test_finding(find: T.Any, compare: T.Any) -> None:  #210 (line in Coconut source)
# (whether there are any is found out by looking at a grid that's finer than the ends)
    @_coconut_tco  #212 (line in Coconut source)
    def right(i: Interval[int], j: Interval[int]) -> bool:  #212 (line in Coconut source)
        grid = [q(n, 4) for n in range(-60, 60)]  #213 (line in Coconut source)
        found = find(i, j)  #214 (line in Coconut source)
        if isJust(found):  #217 (line in Coconut source)
            if not (found.x[0] in i):  #216 (line in Coconut source)
                return False  #216 (line in Coconut source)
            if not (found.x[1] in j):  #216 (line in Coconut source)
                return False  #216 (line in Coconut source)
            return _coconut_tail_call_of(compare)(*found.x)  #216 (line in Coconut source)
        return not any((compare(x, y) for x in grid if x in i for y in grid if y in j))  #218 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(right, None, lambda: {"Interval": lambda: Interval, "int": lambda: int, "bool": lambda: bool})  #212 (line in Coconut source)


    small = [  #221 (line in Coconut source)
        make(x, y)  #222 (line in Coconut source)
        for x, y in ((0, 0), (0, 1), (1, 1), (1, 2), (0, 2), (-inf, 1), (1, inf))  #223 (line in Coconut source)
        for make in ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d), (_coconut_op_U3c_U3d_U2e_U2e_U3c), (_coconut_op_U3c_U2e_U2e_U3c_U3d), (_coconut_op_U3c_U2e_U2e_U3c))]  #224 (line in Coconut source)
    assert all((right(i, j) for i in small for j in small))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_finding)  #202 (line in Coconut source)


def test_finding_in_any() -> None:  #229 (line in Coconut source)
    assert (all)((_coconut_partial(fmap, isJust))(((_coconut_op_U2f_U3d_U3f_U3f)(((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(0, 1)), 1), (_coconut_op_U3c_U3f_U3f)(0, ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(0, 1))))))  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_finding_in_any)  #229 (line in Coconut source)


def test_relate() -> None:  #233 (line in Coconut source)
    assert I.relate((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(1, 2), (_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(1, 5)) == Starts()  #234 (line in Coconut source)
    assert I.relate((_coconut_op_U3c_U3d_U2e_U2e_U3c)(1, 2), (_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(2, 5)) == JustBefore()  #235 (line in Coconut source)
    def _coconut_lambda_1(i: Interval[int], j: Interval[int]):  #237 (line in Coconut source)
        return I.null(i) or I.null(j) or I.relate(  #237 (line in Coconut source)
                i, j  #238 (line in Coconut source)
            ) == invert(I.relate(j, i))  #239 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #236 (line in Coconut source)
        lambda: {"Interval": lambda: Interval, "int": lambda: int})  #237 (line in Coconut source)



    assert holds(_coconut_lambda_1)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_relate)  #233 (line in Coconut source)


def test_arithmetic() -> None:  #243 (line in Coconut source)
    cases = [  #244 (line in Coconut source)
        (((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(1, 2)) * ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(1, 2)), (_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(1, 4)), (((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(1, 2)) * ((_coconut_op_U3c_U2e_U2e_U3c)(1, 2)), (_coconut_op_U3c_U2e_U2e_U3c)(1, 4)), (((_coconut_op_U3c_U2e_U2e_U3c)(1, 2)) * ((_coconut_op_U3c_U2e_U2e_U3c)(1, 2)), (_coconut_op_U3c_U2e_U2e_U3c)(1, 4)), (((_coconut_op_U3c_U2e_U2e_U3c)(2,  #245 (line in Coconut source)
        inf)) * ((_coconut_op_U3c_U2e_U2e_U3c)(3, inf)), (_coconut_op_U3c_U2e_U2e_U3c)(6, inf)),  #248 (line in Coconut source)
        (((_coconut_op_U3c_U2e_U2e_U3c)(-inf, -3)) * ((_coconut_op_U3c_U2e_U2e_U3c)(-inf, -2)), (_coconut_op_U3c_U2e_U2e_U3c)(6, inf)),  #249 (line in Coconut source)
        (((_coconut_op_U3c_U2e_U2e_U3c)(2, inf)) * ((_coconut_op_U3c_U2e_U2e_U3c)(-inf, -2)), (_coconut_op_U3c_U2e_U2e_U3c)(-inf, -4)),  #250 (line in Coconut source)
        (I.singleton(0) * whole, I.singleton(0)),  #251 (line in Coconut source)
        (((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(1, 2)) * ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(-1, 3)) + 1, (_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(-1, 7)), (((_coconut_op_U3c_U3d_U2e_U2e_U3c)(1, 2)) + ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(1, 2)), (_coconut_op_U3c_U3d_U2e_U2e_U3c)(2, 4)), (((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 1)) - ((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 1)), (_coconut_op_U3c_U2e_U2e_U3c)(-1, 1)), (3 - ((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0,  #252 (line in Coconut source)
        inf)), (_coconut_op_U3c_U2e_U2e_U3c_U3d)(-inf, 3)),  #255 (line in Coconut source)
        (empty + 1, empty),  #256 (line in Coconut source)
        (-empty, empty),  #257 (line in Coconut source)
        (abs((_coconut_op_U3c_U2e_U2e_U3c_U3d)(-3, 2)), (_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 3)),  #258 (line in Coconut source)
        (signum((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(0, 5)), (_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(0, 1)),  #259 (line in Coconut source)
        (signum(empty), empty),  #260 (line in Coconut source)
        (whole - whole, whole)]  #261 (line in Coconut source)
    assert [x for x, _ in cases] == [y for _, y in cases]  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_arithmetic)  #243 (line in Coconut source)


def test_recip() -> None:  #266 (line in Coconut source)
    one = q(1)  #267 (line in Coconut source)
    cases = [  #268 (line in Coconut source)
        (empty, empty),  #269 (line in Coconut source)
        ((_coconut_op_U3c_U3d_U2e_U2e_U3c)(one, inf), (_coconut_op_U3c_U2e_U2e_U3c_U3d)(0, 1)), ((_coconut_op_U3c_U3d_U2e_U2e_U3c)(2,  #270 (line in Coconut source)
        inf), (_coconut_op_U3c_U2e_U2e_U3c_U3d)(0, one / 2)),  #271 (line in Coconut source)
        ((_coconut_op_U3c_U2e_U2e_U3c_U3d)(0, 10), (_coconut_op_U3c_U3d_U2e_U2e_U3c)(one / 10, inf)),  #272 (line in Coconut source)
        ((_coconut_op_U3c_U3d_U2e_U2e_U3c)(-10, 0), (_coconut_op_U3c_U2e_U2e_U3c_U3d)(-inf, -one / 10)),  #273 (line in Coconut source)
        ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(0, 10), (_coconut_op_U3c_U3d_U2e_U2e_U3c)(one / 10, inf)),  #274 (line in Coconut source)
        ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(-10, 0), (_coconut_op_U3c_U2e_U2e_U3c_U3d)(-inf, -one / 10)),  #275 (line in Coconut source)
        ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(0, 0), empty),  #276 (line in Coconut source)
        ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(-1, 1), whole),  #277 (line in Coconut source)
        ((_coconut_op_U3c_U2e_U2e_U3c_U3d)(-inf, -1), (_coconut_op_U3c_U3d_U2e_U2e_U3c)(-1, 0)), ((_coconut_op_U3c_U2e_U2e_U3c)(0,  #278 (line in Coconut source)
        inf), (_coconut_op_U3c_U2e_U2e_U3c)(0, inf))]  #279 (line in Coconut source)
    assert [one / i for i, _ in cases] == [j for _, j in cases]  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_recip)  #266 (line in Coconut source)


def test_powers() -> None:  #284 (line in Coconut source)
    assert ((_coconut_op_U3c_U3d_U2e_U2e_U3c)(-1, 2))**2 == ((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 4))  #285 (line in Coconut source)
    assert ((_coconut_op_U3c_U3d_U2e_U2e_U3c)(-3, 2))**2 == ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(0, 9))  #286 (line in Coconut source)
    assert ((_coconut_op_U3c_U3d_U2e_U2e_U3c)(-3, 2))**3 == ((_coconut_op_U3c_U3d_U2e_U2e_U3c)(-27, 8))  #287 (line in Coconut source)
    assert ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(1, q(2)))**-1 == ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(q(1, 2), 1))  #288 (line in Coconut source)
    assert whole**2 == ((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, inf)) and whole**0 == I.singleton(1)  #289 (line in Coconut source)
    assert empty**2 == empty == empty**0.5 == ((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 1))**empty  #290 (line in Coconut source)
    assert (close)((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(2, 3), ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(4, 9))**0.5)  #291 (line in Coconut source)
    assert (close)((_coconut_op_U3c_U3d_U2e_U2e_U3c)(2, 8), 2**((_coconut_op_U3c_U3d_U2e_U2e_U3c)(1, 3)))  #292 (line in Coconut source)
    assert (close)((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(-2, 4), ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(-2, -1))**((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(1, 2)))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_powers)  #284 (line in Coconut source)


def close(i: Interval[float], j: Interval[float]) -> bool:  #296 (line in Coconut source)
    return all(  #297 (line in Coconut source)
        (in1 == in2 and (x == y or abs(toRealFloat(x) - toRealFloat(y)) < 1e-9)  #298 (line in Coconut source)
        for (x, in1), (y, in2) in ((i.lower, j.lower), (i.upper, j.upper))))  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(close)  #296 (line in Coconut source)


def test_floating() -> None:  #303 (line in Coconut source)
    pi = math.pi  #304 (line in Coconut source)
    cases = _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: [  #305 (line in Coconut source)
        (exp(whole), (_coconut_op_U3c_U2e_U2e_U3c)(0, inf)),  #306 (line in Coconut source)
        (exp((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(0, 5000)), (_coconut_op_U3c_U3d_U2e_U2e_U3c)(1, inf)),  #307 (line in Coconut source)
        (log(whole), whole),  #308 (line in Coconut source)
        (log((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, inf)), whole),  #309 (line in Coconut source)
        (log((_coconut_op_U3c_U3d_U2e_U2e_U3c)(1, inf)), (_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, inf)),  #310 (line in Coconut source)
        (log(I.singleton(0)), empty),  #311 (line in Coconut source)
        (sqrt(whole), (_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, inf)),  #312 (line in Coconut source)
        (sqrt((_coconut_op_U3c_U3d_U2e_U2e_U3c)(-4, 9)), (_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 3)),  #313 (line in Coconut source)
        (sin(whole), (_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(-1, 1)),  #314 (line in Coconut source)
        (sin((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, pi / 2)), (_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 1)),  #315 (line in Coconut source)
        (asin(whole), (_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(-pi / 2, pi / 2)),  #316 (line in Coconut source)
        (cos(whole), (_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(-1, 1)),  #317 (line in Coconut source)
        (cos((_coconut_op_U3c_U2e_U2e_U3c_U3d)(0, pi)), (_coconut_op_U3c_U3d_U2e_U2e_U3c)(-1, 1)),  #318 (line in Coconut source)
        (cos((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(pi / 2, 3 * pi / 2)), (_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(-1, 0)),  #319 (line in Coconut source)
        (cos((_coconut_op_U3c_U2e_U2e_U3c)(0, 2 * pi)), (_coconut_op_U3c_U3d_U2e_U2e_U3c)(-1, 1)),  #320 (line in Coconut source)
        (cos((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(0, 9)), (_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(-1, 1)),  #321 (line in Coconut source)
        (cos((_coconut_op_U3c_U2e_U2e_U3c)(-pi / 2, pi / 2)), (_coconut_op_U3c_U2e_U2e_U3c_U3d)(0, 1)),  #322 (line in Coconut source)
        (acos(whole), (_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(0, pi)),  #323 (line in Coconut source)
        (tan(whole), whole),  #324 (line in Coconut source)
        (tan((_coconut_op_U3c_U3d_U2e_U2e_U3c)(-pi / 4, pi / 4)), (_coconut_op_U3c_U3d_U2e_U2e_U3c)(-1, 1)),  #325 (line in Coconut source)
        (tan((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(0, 2)), whole),  #326 (line in Coconut source)
        (atan(whole), (_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(-pi / 2, pi / 2)),  #327 (line in Coconut source)
        (atan((_coconut_op_U3c_U2e_U2e_U3c)(1, inf)), (_coconut_op_U3c_U2e_U2e_U3c_U3d)(pi / 4, pi / 2)),  #328 (line in Coconut source)
        (sinh(whole), whole),  #329 (line in Coconut source)
        (asinh(whole), whole),  #330 (line in Coconut source)
        (cosh(whole), (_coconut_op_U3c_U3d_U2e_U2e_U3c)(1, inf)),  #331 (line in Coconut source)
        (cosh((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(-5000, 1)), (_coconut_op_U3c_U3d_U2e_U2e_U3c)(1, inf)),  #332 (line in Coconut source)
        (acosh(whole), (_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, inf)),  #333 (line in Coconut source)
        (tanh(whole), (_coconut_op_U3c_U2e_U2e_U3c)(-1, 1)),  #334 (line in Coconut source)
        (atanh(whole), whole),  #335 (line in Coconut source)
        (atanh(I.singleton(1)), empty)],  #336 (line in Coconut source)
        lambda: (  #337 (line in Coconut source)
        (f(empty), empty)  #338 (line in Coconut source)
        for f in (exp, log, sqrt, sin, asin, cos, acos, tan, atan, sinh, asinh, cosh, acosh, tanh, atanh)))))  #339 (line in Coconut source)
    assert [(i, j) for i, j in cases if not close(i, j)] == []  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_floating)  #303 (line in Coconut source)


def test_laws() -> None:  #344 (line in Coconut source)
    grid = [q(n, 2) for n in range(-12, 13)]  #345 (line in Coconut source)
# what an operation gives has each result for things that are in what it's given
    @_coconut_tco  #347 (line in Coconut source)
    def sound(op: T.Any) -> bool:  #347 (line in Coconut source)
        def _coconut_lambda_2(i: Interval[int], j: Interval[int]):  #347 (line in Coconut source)
            return all(  #347 (line in Coconut source)
                (op(x, y) in op(i, j) for x in grid if x in i for y in grid if y in j))  #348 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"Interval": lambda: Interval, "int": lambda: int})  #347 (line in Coconut source)



        return _coconut_tail_call_of(holds)(_coconut_lambda_2)  #347 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(sound, None, lambda: {"T": lambda: T, "bool": lambda: bool})  #347 (line in Coconut source)


    assert all((sound(op) for op in ((_coconut.operator.add), (_coconut_minus), (_coconut.operator.mul))))  #351 (line in Coconut source)
    def _coconut_lambda_3(i: Interval[int], j: Interval[int]):  #352 (line in Coconut source)
        return all(  #352 (line in Coconut source)
            (((x in (i & j)) == (x in i and x in j)) and (  #353 (line in Coconut source)
                x in (i | j) or not (x in i or x in j))  #354 (line in Coconut source)
            for x in grid))  #356 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None, lambda: {"Interval": lambda: Interval, "int": lambda: int})  #352 (line in Coconut source)



    assert holds(_coconut_lambda_3)  #352 (line in Coconut source)
    @_coconut_tco  #358 (line in Coconut source)
    def _coconut_lambda_4(i: Interval[int], j: Interval[int]):  #359 (line in Coconut source)
        if TYPE_CHECKING:  #358 (line in Coconut source)
            return I.isSubsetOf(  #359 (line in Coconut source)
                    i & j, i  #360 (line in Coconut source)
                ) and I.isSubsetOf(i, i | j)  #361 (line in Coconut source)
        else:  #359 (line in Coconut source)
            _coconut_tail_operand_0 = I.isSubsetOf(  #359 (line in Coconut source)
                    i & j, i)  #360 (line in Coconut source)
            if not _coconut_tail_operand_0:  #361 (line in Coconut source)
                return _coconut_tail_operand_0  #361 (line in Coconut source)
            return _coconut_tail_call_of(I.isSubsetOf)(i, i | j)  #361 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4, None,  #358 (line in Coconut source)
        lambda: {"Interval": lambda: Interval, "int": lambda: int})  #359 (line in Coconut source)



    assert holds(_coconut_lambda_4)  #358 (line in Coconut source)
    def _coconut_lambda_5(i: Interval[int], j: Interval[int]):  #363 (line in Coconut source)
        return (I.null(i) or I.null(j) or I.isConnected(i, j) == (  #364 (line in Coconut source)
                len(IntervalSet.toList(IntervalSet.fromList([i, j]))) == 1))  #365 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_5, None, lambda: {"Interval": lambda: Interval, "int": lambda: int})  #363 (line in Coconut source)



    assert holds(_coconut_lambda_5)  #363 (line in Coconut source)
    def _coconut_lambda_6(i: Interval[int]):  #368 (line in Coconut source)
        return -(-i) == i and read(show(i), Interval) == i  #368 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_6, None, lambda: {"Interval": lambda: Interval, "int": lambda: int})  #368 (line in Coconut source)



    assert holds(_coconut_lambda_6)  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_laws)  #344 (line in Coconut source)


def test_maps_and_sets() -> None:  #371 (line in Coconut source)
    m = {1: "a", 2: "b", 3: "c"}  #372 (line in Coconut source)
    assert I.restrictMapKeysToInterval(m, (_coconut_op_U3c_U2e_U2e_U3c_U3d)(1, 3)) == {2: "b", 3: "c"}  #373 (line in Coconut source)
    assert I.withoutMapKeysFromInterval((_coconut_op_U3c_U2e_U2e_U3c_U3d)(1, 3), m) == {1: "a"}  #374 (line in Coconut source)
    assert I.intersectionSetAndInterval({1, 2, 3}, (_coconut_op_U3c_U2e_U2e_U3c_U3d)(1, 3)) == {2, 3}  #375 (line in Coconut source)
    assert I.differenceSetAndInterval({1, 2, 3}, (_coconut_op_U3c_U2e_U2e_U3c_U3d)(1, 3)) == {1}  #376 (line in Coconut source)


# Data.IntegerInterval:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_maps_and_sets)  #371 (line in Coconut source)


def test_integer_intervals() -> None:  #382 (line in Coconut source)
    assert II.open(0, 5) == II.closed(1, 4) == II.openClosed(0, 4) == II.closedOpen(1, 5)  #383 (line in Coconut source)
    assert II.open(1, 2) == II.empty and II.null(II.closed(1, 0))  #384 (line in Coconut source)
    assert show(II.closedOpen(0, 10)) == "Finite 0 <=..<= Finite 9"  #385 (line in Coconut source)
    assert II.width(II.closedOpen(0, 10)) == 9  #386 (line in Coconut source)
    assert [II.memberCount(i) for i in (II.empty, II.closedOpen(0, 10), II.whole)] == [  #387 (line in Coconut source)
        Just(0), Just(10), Nothing()]  #388 (line in Coconut source)
    assert II.isConnected(II.closed(1, 2), II.closed(3, 4))  #390 (line in Coconut source)
    assert not II.isConnected(II.closed(1, 2), II.closed(4, 5))  #391 (line in Coconut source)
    assert II.relate(II.closed(1, 2), II.closed(3, 4)) == JustBefore()  #392 (line in Coconut source)
    assert II.pickup(II.whole) == Just(0) and II.pickup(II.open(-inf, 3)) == Just(2)  #393 (line in Coconut source)
    assert [  #394 (line in Coconut source)
        II.simplestIntegerWithin(i)  #395 (line in Coconut source)
        for i in (II.empty, II.closed(3, 5), II.closed(-5, -3), II.whole)  #396 (line in Coconut source)
        ] == [Nothing(), Just(3), Just(-3), Just(0)]  #397 (line in Coconut source)
    assert (  #398 (line in Coconut source)
        read("interval (Finite 0, Closed) (PosInf, Open)", II.IntegerInterval)  #399 (line in Coconut source)
        == II.closed(0, inf))  #400 (line in Coconut source)
    assert II.closed(1, 2) * II.closed(-1, 3) + 1 == II.closed(-1, 7)  #402 (line in Coconut source)
    assert II.closed(1, 2) + 0.5 == ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(1.5, 2.5))  #403 (line in Coconut source)
    assert q(1) / II.closed(1, 2) == ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(q(1, 2), 1))  #404 (line in Coconut source)
    assert -II.closed(1, 2) == II.closed(-2, -1) and abs(II.closed(-3, 2)) == II.closed(  #405 (line in Coconut source)
        0, 3)  #406 (line in Coconut source)
    assert II.intersections([]) == II.whole and II.hulls([]) == II.empty  #408 (line in Coconut source)
    assert (_coconut_op_U3c_U3f_U3f)(II.closed(1, 2), II.closed(1, 1)) == Nothing()  #409 (line in Coconut source)
    assert (_coconut_op_U3c_U3f_U3f)(II.closed(1, 2), II.closed(2, 2)) == Just((1, 2))  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_integer_intervals)  #382 (line in Coconut source)


def test_integer_conversions() -> None:  #413 (line in Coconut source)
    assert II.toInterval(II.closed(1, 3)) == ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(1, 3))  #414 (line in Coconut source)
    assert II.fromInterval((_coconut_op_U3c_U2e_U2e_U3c)(1, 3)) == II.singleton(2)  #415 (line in Coconut source)
    assert II.fromIntervalOver((_coconut_op_U3c_U2e_U2e_U3c)(0.5, 2.5)) == II.closed(0, 3)  #416 (line in Coconut source)
    assert II.fromIntervalUnder((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(0.5, 1.5)) == II.singleton(1)  #417 (line in Coconut source)
    assert II.fromIntervalUnder((_coconut_op_U3c_U2e_U2e_U3c)(0, 2)) == II.singleton(1)  #418 (line in Coconut source)
    assert II.fromIntervalUnder(empty) == II.empty == II.fromIntervalOver(empty)  #419 (line in Coconut source)
    def _coconut_lambda_7(i: II.IntegerInterval, j: II.IntegerInterval):  #420 (line in Coconut source)
        return all(  #420 (line in Coconut source)
            (((n in (i & j)) == (n in i and n in j))  #421 (line in Coconut source)
            and ((  #422 (line in Coconut source)
                    n  #424 (line in Coconut source)
                    in II.fromIntervalUnder(  #425 (line in Coconut source)
                        I.mapMonotonic((lambda x: q(x) / 2), II.toInterval(i))))  #426 (line in Coconut source)
                == (2 * n in i))  #429 (line in Coconut source)
            for n in range(-15, 15)))  #431 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_7, None, lambda: {"II": lambda: II})  #420 (line in Coconut source)



    assert holds(_coconut_lambda_7)  #420 (line in Coconut source)


# Data.IntervalSet:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_integer_conversions)  #413 (line in Coconut source)


def grid_of(xs: T.Any) -> T.List[bool]:  #438 (line in Coconut source)
    return [q(n, 2) in xs for n in range(-30, 31)]  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(grid_of)  #438 (line in Coconut source)


def test_interval_sets() -> None:  #441 (line in Coconut source)
    @_coconut_tco  #442 (line in Coconut source)
    def _coconut_lambda_8(*intervals: T.Any):  #442 (line in Coconut source)
        return _coconut_tail_call_of(IntervalSet.fromList)(intervals)  #442 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_8, None, lambda: {"T": lambda: T})  #442 (line in Coconut source)



    of = _coconut_lambda_8  #442 (line in Coconut source)
    assert (show)(of((_coconut_op_U3c_U2e_U2e_U3c)(-1, 0), (_coconut_op_U3c_U2e_U2e_U3c)(0, 1))) == (  #443 (line in Coconut source)
        "fromList [Finite (-1) <..< Finite 0,Finite 0 <..< Finite 1]")  #444 (line in Coconut source)
    assert of((_coconut_op_U3c_U3d_U2e_U2e_U3c)(1, 2), (_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 1)) == of((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 2))  #446 (line in Coconut source)
    assert of((_coconut_op_U3c_U3d_U2e_U2e_U3c)(1, 2), (_coconut_op_U3c_U2e_U2e_U3c)(0, 1), (_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(5, 6), (_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(0, 9)) == of((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(0, 9))  #447 (line in Coconut source)
    assert IntervalSet.insert((_coconut_op_U3c_U3d_U2e_U2e_U3c)(1, 2), of((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 1), (_coconut_op_U3c_U3d_U2e_U2e_U3c)(2, 3))) == of((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 3))  #448 (line in Coconut source)
    zero = I.singleton(0)  #449 (line in Coconut source)
    assert IntervalSet.insert(zero, ~of(zero)) == IntervalSet.whole  #450 (line in Coconut source)
    assert IntervalSet.insert(zero, of((_coconut_op_U3c_U2e_U2e_U3c)(-inf, 0))) == of((_coconut_op_U3c_U2e_U2e_U3c_U3d)(-inf, 0))  #451 (line in Coconut source)
    assert IntervalSet.delete((_coconut_op_U3c_U3d_U2e_U2e_U3c)(1, 2), of((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 3))) == of((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 1), (_coconut_op_U3c_U3d_U2e_U2e_U3c)(2, 3))  #452 (line in Coconut source)
    assert (  #453 (line in Coconut source)
        IntervalSet.span(~of(zero)) == whole  #454 (line in Coconut source)
        and IntervalSet.span(IntervalSet.empty) == empty)  #455 (line in Coconut source)
    assert IntervalSet.span(of((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 10), (_coconut_op_U3c_U2e_U2e_U3c)(20, inf))) == ((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, inf))  #457 (line in Coconut source)
    assert of((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 1), (_coconut_op_U3c_U3d_U2e_U2e_U3c)(2, 3)) + of((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(0, 1)) == of((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 4))  #458 (line in Coconut source)
    assert -of((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 1)) * 2 == of((_coconut_op_U3c_U2e_U2e_U3c_U3d)(-2, 0)) and 1 - of((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 1)) == of((_coconut_op_U3c_U2e_U2e_U3c_U3d)(0, 1))  #459 (line in Coconut source)
    assert q(1) / of((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(-1, 1)) == of((_coconut_op_U3c_U2e_U2e_U3c_U3d)(-inf, -1), (_coconut_op_U3c_U3d_U2e_U2e_U3c)(1, inf))  #460 (line in Coconut source)
    assert signum(of((_coconut_op_U3c_U3d_U2e_U2e_U3c)(-3, 5))) == of(*map(I.singleton, (-1, 0, 1)))  #461 (line in Coconut source)
    assert IntervalSet.foldr(lambda i, n: I.width(i) + n, 0, of((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 1), (_coconut_op_U3c_U3d_U2e_U2e_U3c)(4, 6))) == 3  #462 (line in Coconut source)
    assert IntervalSet.foldMap((lambda i: [I.width(i),]), of((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 1), (_coconut_op_U3c_U3d_U2e_U2e_U3c)(4, 6))) == [1, 2]  #463 (line in Coconut source)
    assert IntervalSet.toDescList(of((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 1), (_coconut_op_U3c_U3d_U2e_U2e_U3c)(4, 6))) == [(_coconut_op_U3c_U3d_U2e_U2e_U3c)(4, 6), (_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 1)]  #464 (line in Coconut source)
    assert IntervalSet.isSubsetOf(of((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(14, 16)), of((_coconut_op_U3c_U3d_U2e_U2e_U3c)(-8, inf)))  #465 (line in Coconut source)
    assert not IntervalSet.isSubsetOf(of((_coconut_op_U3c_U2e_U2e_U3c_U3d)(0, 1)), of((_coconut_op_U3c_U2e_U2e_U3c_U3d)(-inf, 0), (_coconut_op_U3c_U3d_U2e_U2e_U3c)(1, inf)))  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_interval_sets)  #441 (line in Coconut source)


def test_interval_set_laws() -> None:  #469 (line in Coconut source)
    @_coconut_tco  #470 (line in Coconut source)
    def pointwise(op: T.Any, on_bools: T.Any) -> bool:  #470 (line in Coconut source)
        def _coconut_lambda_9(xs: IntervalSet.IntervalSet[int], ys: IntervalSet.IntervalSet[int]):  #471 (line in Coconut source)
            return (grid_of(op(xs, ys)) == [*map(on_bools, grid_of(xs), grid_of(ys)),])  #472 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_9, None,  #470 (line in Coconut source)
            lambda: {"IntervalSet": lambda: IntervalSet, "int": lambda: int})  #471 (line in Coconut source)



        return _coconut_tail_call_of(holds)(_coconut_lambda_9)  #470 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(pointwise, None, lambda: {"T": lambda: T, "bool": lambda: bool})  #470 (line in Coconut source)


    assert pointwise(IntervalSet.union, lambda a, b: a or b)  #476 (line in Coconut source)
    assert pointwise(IntervalSet.intersection, lambda a, b: a and b)  #477 (line in Coconut source)
    assert pointwise(IntervalSet.difference, lambda a, b: a and not b)  #478 (line in Coconut source)
    def _coconut_lambda_10(xs: IntervalSet.IntervalSet[int]):  #479 (line in Coconut source)
        return (~~xs == xs  #480 (line in Coconut source)
            and xs | ~xs == IntervalSet.whole  #481 (line in Coconut source)
            and IntervalSet.fromList(reversed(IntervalSet.toList(xs))) == xs  #482 (line in Coconut source)
            and read(show(xs), IntervalSet.IntervalSet) == xs)  #483 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_10, None, lambda: {"IntervalSet": lambda: IntervalSet, "int": lambda: int})  #479 (line in Coconut source)



    assert holds(_coconut_lambda_10)  #479 (line in Coconut source)
    def _coconut_lambda_11(xs: IntervalSet.IntervalSet[int], ys: IntervalSet.IntervalSet[int]):  #485 (line in Coconut source)
        return (IntervalSet.isSubsetOf(xs, ys) == (xs & ys == xs) == (xs | ys == ys))  #486 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_11, None, lambda: {"IntervalSet": lambda: IntervalSet, "int": lambda: int})  #485 (line in Coconut source)



    assert holds(_coconut_lambda_11)  #485 (line in Coconut source)


# Data.IntervalMap:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_interval_set_laws)  #469 (line in Coconut source)


letters = IntervalMap.fromList([  #493 (line in Coconut source)
    ((_coconut_op_U3c_U2e_U2e_U3c_U3d)(2, 10), "A"), ((_coconut_op_U3c_U2e_U2e_U3c_U3d)(10, 20), "B"), ((_coconut_op_U3c_U2e_U2e_U3c_U3d)(20, 30), "C")])  #494 (line in Coconut source)


def test_interval_maps() -> None:  #498 (line in Coconut source)
    @_coconut_tco  #499 (line in Coconut source)
    def _coconut_lambda_12(*entries: T.Any):  #499 (line in Coconut source)
        return _coconut_tail_call_of(IntervalMap.fromList)(entries)  #499 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_12, None, lambda: {"T": lambda: T})  #499 (line in Coconut source)



    of = _coconut_lambda_12  #499 (line in Coconut source)
    assert of(((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 10), 1), ((_coconut_op_U3c_U2e_U2e_U3c_U3d)(5, 15), 2)) == of(((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(0, 5), 1), ((_coconut_op_U3c_U2e_U2e_U3c_U3d)(5, 15), 2))  #500 (line in Coconut source)
    assert IntervalMap.fromListWith((_coconut.operator.add), [((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 10), 1), ((_coconut_op_U3c_U2e_U2e_U3c_U3d)(5, 15), 2)]) == of(  #501 (line in Coconut source)
        ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(0, 5), 1), ((_coconut_op_U3c_U2e_U2e_U3c)(5, 10), 3), ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(10, 15), 2))  #502 (line in Coconut source)
    assert IntervalMap.filter((_coconut_complex_partial(_coconut.operator.eq, {1: "B"}, 2, ())), letters) == of(((_coconut_op_U3c_U2e_U2e_U3c_U3d)(10, 20), "B"))  #504 (line in Coconut source)
    assert [IntervalMap.lookup(k, letters) for k in (2, 5, 10, 11, 31)] == [  #505 (line in Coconut source)
        Nothing(), Just("A"), Just("A"), Just("B"), Nothing()]  #506 (line in Coconut source)
    assert IntervalMap.findWithDefault("?", 2, letters) == "?" and 3 in letters  #508 (line in Coconut source)
    assert (_coconut_op_U21)(letters, 3) == "A" and (_coconut_op_U21_U3f)(letters, 1) == Nothing() and raised(lambda: (_coconut_op_U21)(letters, 1))  #509 (line in Coconut source)
    assert IntervalMap.split((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(5, 9), letters) == (  #510 (line in Coconut source)
        of(((_coconut_op_U3c_U2e_U2e_U3c)(2, 5), "A")),  #511 (line in Coconut source)
        of(((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(5, 9), "A")),  #512 (line in Coconut source)
        of(((_coconut_op_U3c_U2e_U2e_U3c_U3d)(9, 10), "A"), ((_coconut_op_U3c_U2e_U2e_U3c_U3d)(10, 20), "B"), ((_coconut_op_U3c_U2e_U2e_U3c_U3d)(20, 30), "C")))  #513 (line in Coconut source)
    assert IntervalMap.split((_coconut_op_U3c_U3d_U2e_U2e_U3c)(5, 10), letters)[2] == of(  #515 (line in Coconut source)
        ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(10, 10), "A"), ((_coconut_op_U3c_U2e_U2e_U3c_U3d)(10, 20), "B"), ((_coconut_op_U3c_U2e_U2e_U3c_U3d)(20, 30), "C"))  #516 (line in Coconut source)
    assert IntervalMap.insert((_coconut_op_U3c_U3d_U2e_U2e_U3c)(5, 15), "D", letters) == of(  #518 (line in Coconut source)
        ((_coconut_op_U3c_U2e_U2e_U3c)(2, 5), "A"), ((_coconut_op_U3c_U3d_U2e_U2e_U3c)(5, 15), "D"), ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(15, 20), "B"), ((_coconut_op_U3c_U2e_U2e_U3c_U3d)(20, 30), "C"))  #519 (line in Coconut source)
    assert IntervalMap.adjust(((lambda _coconut_obj: _coconut_obj.lower()) if TYPE_CHECKING else _coconut.operator.methodcaller("lower")), (_coconut_op_U3c_U3d_U2e_U2e_U3c)(5, 15), letters) == of(  #521 (line in Coconut source)
        ((_coconut_op_U3c_U2e_U2e_U3c)(2, 5), "A"),  #522 (line in Coconut source)
        ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(5, 10), "a"),  #523 (line in Coconut source)
        ((_coconut_op_U3c_U2e_U2e_U3c)(10, 15), "b"),  #524 (line in Coconut source)
        ((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d)(15, 20), "B"),  #525 (line in Coconut source)
        ((_coconut_op_U3c_U2e_U2e_U3c_U3d)(20, 30), "C"))  #526 (line in Coconut source)
    assert IntervalMap.delete(whole, letters) == IntervalMap.empty  #528 (line in Coconut source)
    assert IntervalMap.span(letters) == ((_coconut_op_U3c_U2e_U2e_U3c_U3d)(2, 30))  #529 (line in Coconut source)
    assert IntervalMap.mapKeysMonotonic((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), of(((_coconut_op_U3c_U3d_U2e_U2e_U3c)(0, 1), 1))) == of(((_coconut_op_U3c_U3d_U2e_U2e_U3c)(1, 2), 1))  #530 (line in Coconut source)
    assert (IntervalMap.elems)(fmap(((lambda _coconut_obj: _coconut_obj.lower()) if TYPE_CHECKING else _coconut.operator.methodcaller("lower")), letters)) == ["a", "b", "c"]  #531 (line in Coconut source)
    assert traverse(lambda x: Just(x + x), letters) == Just(fmap(lambda x: x + x, letters))  #532 (line in Coconut source)
    assert read(show(letters), IntervalMap.IntervalMap) == letters  #533 (line in Coconut source)
    assert IntervalMap.isSubmapOf(of(((_coconut_op_U3c_U3d_U2e_U2e_U3c)(3, 4), "A")), letters)  #534 (line in Coconut source)
    assert not IntervalMap.isSubmapOf(of(((_coconut_op_U3c_U3d_U2e_U2e_U3c)(9, 11), "A")), letters)  #535 (line in Coconut source)
    assert not IntervalMap.isProperSubmapOf(letters, letters)  #536 (line in Coconut source)
    assert Strict.lookup(5, letters) == Just("A")  #537 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_interval_maps)  #498 (line in Coconut source)


if TYPE_CHECKING:  #540 (line in Coconut source)
    M = _coconut.TypeAliasType("M", 'IntervalMap.IntervalMap[int, int]')  # type: _coconut.typing.TypeAlias  #540 (line in Coconut source)
else:  #540 (line in Coconut source)
    M = _coconut_type_alias('M', 'IntervalMap.IntervalMap[int, int]', _coconut.globals())  #540 (line in Coconut source)



def test_interval_map_laws() -> None:  #543 (line in Coconut source)
    def _coconut_lambda_13(m: T.Any):  #544 (line in Coconut source)
        return [IntervalMap.lookup(q(n, 2), m) for n in range(-30, 31)]  #544 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_13, None, lambda: {"T": lambda: T})  #544 (line in Coconut source)



    look = _coconut_lambda_13  #544 (line in Coconut source)
    nothing = Nothing()  #545 (line in Coconut source)

    def _coconut_lambda_14(m1: M, m2: M):  #547 (line in Coconut source)
        return look(IntervalMap.union(m1, m2)) == [  #547 (line in Coconut source)
            y if x == nothing else x for x, y in zip(look(m1), look(m2))]  #548 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_14, None, lambda: {"M": lambda: M})  #547 (line in Coconut source)



    assert holds(_coconut_lambda_14)  #547 (line in Coconut source)
    def _coconut_lambda_15(m1: M, m2: M):  # type: ignore  #550 (line in Coconut source)
        return look(IntervalMap.intersectionWith((_coconut_comma_op), m1, m2)) == [Just((x.x, y.x)) if nothing not in (x, y) else nothing for x, y in zip(look(m1), look(m2))]  # type: ignore  #550 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_15, None, lambda: {"M": lambda: M})  # type: ignore  #550 (line in Coconut source)



    assert holds(_coconut_lambda_15)  # type: ignore  #550 (line in Coconut source)
    def _coconut_lambda_16(m1: M, m2: M):  # type: ignore  #554 (line in Coconut source)
        return look(IntervalMap.unionWith((_coconut_minus), m1, m2)) == [x if y == nothing else y if x == nothing else Just(x.x - y.x) for x, y in zip(look(m1), look(m2))]  # type: ignore  #554 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_16, None, lambda: {"M": lambda: M})  # type: ignore  #554 (line in Coconut source)



    assert holds(_coconut_lambda_16)  # type: ignore  #554 (line in Coconut source)
    def _coconut_lambda_17(m1: M, m2: M):  #558 (line in Coconut source)
        return look(IntervalMap.difference(m1, m2)) == [  #558 (line in Coconut source)
            x if y == nothing else nothing for x, y in zip(look(m1), look(m2))]  #559 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_17, None, lambda: {"M": lambda: M})  #558 (line in Coconut source)



    assert holds(_coconut_lambda_17)  #558 (line in Coconut source)

    def splits(m: M, i: Interval[int]) -> bool:  #562 (line in Coconut source)
        before, inside, after = IntervalMap.split(i, m)  #563 (line in Coconut source)
        return I.null(i) or (  #564 (line in Coconut source)
            all((I.allLT(j, i) for j in IntervalMap.keys(before)))  #565 (line in Coconut source)
            and all((I.isSubsetOf(j, i) for j in IntervalMap.keys(inside)))  #566 (line in Coconut source)
            and all((I.allLT(i, j) for j in IntervalMap.keys(after))))  #567 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(splits, None, lambda: {"M": lambda: M, "Interval": lambda: Interval, "int": lambda: int, "bool": lambda: bool})  #562 (line in Coconut source)


    assert holds(splits)  #570 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_interval_map_laws)  #543 (line in Coconut source)
