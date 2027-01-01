#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4f9ca679

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../prelude-source/tests/test_intervals.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Numeric.Interval and Numeric.Interval.NonEmpty.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



import math  #5 (line in Coconut source)
import random  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
from fractions import Fraction  #8 (line in Coconut source)

import prelude.Numeric.Interval.NonEmpty as NE  #10 (line in Coconut source)
from prelude import acos  #11 (line in Coconut source)
from prelude import acosh  #11 (line in Coconut source)
from prelude import asin  #11 (line in Coconut source)
from prelude import asinh  #11 (line in Coconut source)
from prelude import atan  #11 (line in Coconut source)
from prelude import atanh  #11 (line in Coconut source)
from prelude import cos  #11 (line in Coconut source)
from prelude import cosh  #11 (line in Coconut source)
from prelude import exp  #11 (line in Coconut source)
from prelude import log  #11 (line in Coconut source)
from prelude import signum  #11 (line in Coconut source)
from prelude import sin  #11 (line in Coconut source)
from prelude import sinh  #11 (line in Coconut source)
from prelude import sqrt  #11 (line in Coconut source)
from prelude import tan  #11 (line in Coconut source)
from prelude import tanh  #11 (line in Coconut source)
from prelude.base.classes import mconcat  #29 (line in Coconut source)
from prelude.base.show import show  #30 (line in Coconut source)
from prelude.base.types import Just  #31 (line in Coconut source)
from prelude.base.types import nothing  #31 (line in Coconut source)
from prelude.Control.Exception import DivideByZero  #32 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Numeric.Interval")  # NOQA (all of it is tested)  #33 (line in Coconut source)
from prelude.Numeric.Interval import *  # NOQA (all of it is tested)  #33 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #33 (line in Coconut source)
from prelude.Numeric.Interval import _coconut_op_U2b_U2f_U2d  #34 (line in Coconut source)
from prelude.Numeric.Interval import _coconut_op_U3c_U21  #34 (line in Coconut source)
from prelude.Numeric.Interval import _coconut_op_U3c_U3d_U21  #34 (line in Coconut source)
from prelude.Numeric.Interval import _coconut_op_U3d_U3d_U21  #34 (line in Coconut source)
from prelude.Numeric.Interval import _coconut_op_U2f_U3d_U21  #34 (line in Coconut source)
from prelude.Numeric.Interval import _coconut_op_U3e_U3d_U21  #34 (line in Coconut source)
from prelude.Numeric.Interval import _coconut_op_U3e_U21  #34 (line in Coconut source)
from prelude.Numeric.Interval import _coconut_op_U3c_U3f  #34 (line in Coconut source)
from prelude.Numeric.Interval import _coconut_op_U3c_U3d_U3f  #34 (line in Coconut source)
from prelude.Numeric.Interval import _coconut_op_U3d_U3d_U3f  #34 (line in Coconut source)
from prelude.Numeric.Interval import _coconut_op_U2f_U3d_U3f  #34 (line in Coconut source)
from prelude.Numeric.Interval import _coconut_op_U3e_U3d_U3f  #34 (line in Coconut source)
from prelude.Numeric.Interval import _coconut_op_U3e_U3f  #34 (line in Coconut source)
from prelude.tests.helpers import raised  #49 (line in Coconut source)


def test_making() -> None:  #52 (line in Coconut source)
    assert (through)(1, 3) == I(1, 3) and (through)(3, 1) == empty  #53 (line in Coconut source)
    assert interval(1, 3) == Just(I(1, 3)) and interval(3, 1) == nothing  #54 (line in Coconut source)
    assert (_coconut_op_U2b_U2f_U2d)(10, 2) == I(8, 12) and singleton(5) == I(5, 5)  #55 (line in Coconut source)
    assert symmetric(-2) == I(-2, 2)  #56 (line in Coconut source)
    assert show((through)(1, 3)) == "1 ... 3" and show(empty) == "Empty"  #57 (line in Coconut source)
    assert show(Just((through)(-1, 3))) == "Just (-1 ... 3)"  #58 (line in Coconut source)
    assert empty > I(5, 6) > I(1, 7)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_making)  #52 (line in Coconut source)


def test_parts() -> None:  #62 (line in Coconut source)
    x = (through)(1, 4)  #63 (line in Coconut source)
    assert (inf(x), sup(x), width(x), midpoint(x)) == (1, 4, 3, 2.5)  #64 (line in Coconut source)
    assert (null(x), null(empty), width(empty)) == (False, True, 0)  #65 (line in Coconut source)
    assert (singular(x), singular(singleton(2)), singular(empty)) == (False, True, False)  #66 (line in Coconut source)
    assert [(member)(n, x) for n in range(6)] == [False, True, True, True, True, False]  #67 (line in Coconut source)
    assert (notMember)(1, empty)  #68 (line in Coconut source)
    excs = [  #69 (line in Coconut source)
        raised(lambda: inf(empty)),  #70 (line in Coconut source)
        raised(lambda: sup(empty)),  #71 (line in Coconut source)
        raised(lambda: midpoint(empty))]  #72 (line in Coconut source)
    assert [type(exc) for exc in excs] == [EmptyInterval,] * 3  #74 (line in Coconut source)
    assert magnitude((through)(-5, 3)) == 5 and mignitude((through)(-5, 3)) == 0  #75 (line in Coconut source)
    assert mignitude((through)(-5, -3)) == 3  #76 (line in Coconut source)
    assert (  #77 (line in Coconut source)
        distance((through)(1, 2), (through)(5, 9))  #78 (line in Coconut source)
        == 3  #79 (line in Coconut source)
        == distance((through)(5, 9), (through)(1, 2)))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parts)  #62 (line in Coconut source)


def test_making_others() -> None:  #84 (line in Coconut source)
    x = (through)(0, 10)  #85 (line in Coconut source)
    assert bisect(x) == (I(0, 5), I(5, 10)) and bisect(empty) == (empty, empty)  #86 (line in Coconut source)
    assert bisectIntegral((through)(0, 5)) == (I(0, 2), I(2, 5))  #87 (line in Coconut source)
    assert bisectIntegral((through)(4, 5)) == (I(4, 4), I(5, 5))  #88 (line in Coconut source)
    assert intersection(x, (through)(5, 15)) == I(5, 10)  #89 (line in Coconut source)
    assert intersection(x, (through)(11, 15)) == empty == intersection(x, empty)  #90 (line in Coconut source)
    assert hull(x, (through)(15, 20)) == I(0, 20) and hull(empty, x) == x == hull(x, empty)  #91 (line in Coconut source)
    assert mconcat([x, I(-1, 0), empty]) == I(-1, 10)  #92 (line in Coconut source)
    assert inflate(3, (through)(-1, 7)) == I(-4, 10) and inflate(-2, I(0, 4)) == I(-2, 6)  #93 (line in Coconut source)
    assert deflate(3.0, (through)(-4.0, 10.0)) == I(-1.0, 7.0)  #94 (line in Coconut source)
    assert deflate(2.0, (through)(-1.0, 1.0)) == empty  #95 (line in Coconut source)
    assert scale(1.1, (through)(-6.0, 4.0)) == I(-6.5, 4.5) and scale(2, empty) == empty  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_making_others)  #84 (line in Coconut source)


def test_arithmetic() -> None:  #99 (line in Coconut source)
    x, y = (through)(1, 2), (through)(-3, 4)  #100 (line in Coconut source)
    assert (x + y, x - y, x * y, -y, abs(y)) == (  #101 (line in Coconut source)
        I(-2, 6),  #102 (line in Coconut source)
        I(-3, 5),  #103 (line in Coconut source)
        I(-6, 8),  #104 (line in Coconut source)
        I(-4, 3),  #105 (line in Coconut source)
        I(0, 4))  #106 (line in Coconut source)
    assert (x + 1, 1 + x, 1 - x, x * -2, -2 * x) == (  #108 (line in Coconut source)
        I(2, 3),  #109 (line in Coconut source)
        I(2, 3),  #110 (line in Coconut source)
        I(-1, 0),  #111 (line in Coconut source)
        I(-4, -2),  #112 (line in Coconut source)
        I(-4, -2))  #113 (line in Coconut source)
    assert (y**2, y**3, x**0, x**-1) == (I(0, 16), I(-27, 64), I(1, 1), I(0.5, 1))  #115 (line in Coconut source)
    assert abs(I(-3, -2)) == I(2, 3) and signum(y) == I(-1, 1)  #116 (line in Coconut source)
    assert (x + empty, empty + x, empty * 2, 2 * empty, -empty) == (empty,) * 5  #117 (line in Coconut source)
    assert whole * 0 == I(0, 0) and whole + whole == whole  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_arithmetic)  #99 (line in Coconut source)


def test_division() -> None:  #121 (line in Coconut source)
    inf_ = math.inf  #122 (line in Coconut source)
    x = (through)(1, 2)  #123 (line in Coconut source)
    assert x / ((through)(4, 8)) == I(0.125, 0.5) and x / 2 == I(0.5, 1)  #124 (line in Coconut source)
    assert 1 / ((through)(0, 4)) == I(0.25, inf_)  #125 (line in Coconut source)
    assert x / ((through)(-4, 0)) == I(-inf_, -0.25)  #126 (line in Coconut source)
    assert -x / ((through)(0, 4)) == I(-inf_, -0.25)  #127 (line in Coconut source)
    assert -x / ((through)(-4, 0)) == I(0.25, inf_)  #128 (line in Coconut source)
    assert x / ((through)(-1, 1)) == whole and I(-1, 1) / I(0, 1) == whole  #129 (line in Coconut source)
    assert I(0, 0) / I(-1, 1) == I(0, 0)  #130 (line in Coconut source)
    assert x / 0 == empty and x / empty == empty  #131 (line in Coconut source)
    assert I(Fraction(1), Fraction(2)) / 3 == I(Fraction(1, 3), Fraction(2, 3))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_division)  #121 (line in Coconut source)


def test_rounding() -> None:  #135 (line in Coconut source)
    x = (through)(1.2, 3.9)  #136 (line in Coconut source)
    assert (math.floor(x), math.ceil(x), round(x), math.trunc(x)) == (1, 4, 3, 2)  #137 (line in Coconut source)
    assert float(I(1, 2)) == 1.5  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rounding)  #135 (line in Coconut source)


_functions = {  #141 (line in Coconut source)
    "exp": exp,  #142 (line in Coconut source)
    "log": log,  #143 (line in Coconut source)
    "sin": sin,  #144 (line in Coconut source)
    "cos": cos,  #145 (line in Coconut source)
    "tan": tan,  #146 (line in Coconut source)
    "asin": asin,  #147 (line in Coconut source)
    "acos": acos,  #148 (line in Coconut source)
    "atan": atan,  #149 (line in Coconut source)
    "sinh": sinh,  #150 (line in Coconut source)
    "cosh": cosh,  #151 (line in Coconut source)
    "tanh": tanh,  #152 (line in Coconut source)
    "asinh": asinh,  #153 (line in Coconut source)
    "acosh": acosh,  #154 (line in Coconut source)
    "atanh": atanh,  #155 (line in Coconut source)
    "cube": (_coconut_complex_partial(_coconut.operator.pow, {1: 3}, 2, ())),  #156 (line in Coconut source)
    "square": (_coconut_complex_partial(_coconut.operator.pow, {1: 2}, 2, ())),  #157 (line in Coconut source)
    "root": sqrt,  #158 (line in Coconut source)
    "fourth": (_coconut_complex_partial(_coconut.operator.pow, {1: -4}, 2, ()))}  #159 (line in Coconut source)


def _value(func: T.Any, x: float) -> _coconut.typing.Optional[float]:  #163 (line in Coconut source)
    try:  #164 (line in Coconut source)
        return func(x)  #165 (line in Coconut source)
    except (ValueError, ZeroDivisionError):  #166 (line in Coconut source)
        return None  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value)  #163 (line in Coconut source)


def _missed(func: T.Any, xs: T.Any) -> T.Any:  #170 (line in Coconut source)
    """The numbers in an interval whose results aren't in the interval's."""  #171 (line in Coconut source)
    return [  #172 (line in Coconut source)
        (x, y)  #173 (line in Coconut source)
        for n in range(41)  #174 (line in Coconut source)
        for x in (inf(xs) + width(xs) * n / 40,)  #175 (line in Coconut source)
        for y in (_value(func, x),)  #176 (line in Coconut source)
        if y is not None and not (member)(y, NE.inflate(1e-9, func(xs)))]  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_missed)  #170 (line in Coconut source)


def _random_intervals() -> T.List[(_coconut.typing.Tuple[float, float])]:  #181 (line in Coconut source)
    _coconut_where_rng_0 = random.Random(7)  #187 (line in Coconut source)


    return [  #182 (line in Coconut source)
        (low, low + _coconut_where_rng_0.choice([0, 0.1, 1, 3, 7]) * _coconut_where_rng_0.random())  #183 (line in Coconut source)
        for _ in range(150)  #184 (line in Coconut source)
        for low in (_coconut_where_rng_0.uniform(-8, 8),)]  #185 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_random_intervals)  #181 (line in Coconut source)


def test_functions_enclose() -> None:  #190 (line in Coconut source)
    cases = _random_intervals()  #191 (line in Coconut source)
    assert {  #192 (line in Coconut source)
        name: [pair for pair in cases if not null(func(I(*pair))) and _missed(func, I(*pair))]  #193 (line in Coconut source)
        for name, func in _functions.items()  #194 (line in Coconut source)
        } == {name: [] for name in _functions}  #195 (line in Coconut source)
    assert {  #196 (line in Coconut source)
        name: [pair for pair in cases if _missed(func, NE.Interval(*pair))]  #197 (line in Coconut source)
        for name, func in _functions.items()  #198 (line in Coconut source)
        } == {name: [] for name in _functions}  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_functions_enclose)  #190 (line in Coconut source)


def test_functions_are_tight() -> None:  #202 (line in Coconut source)
    assert sin((through)(0.0, 1.0)) == I(0.0, math.sin(1))  #203 (line in Coconut source)
    assert sin((through)(0.0, 2.0)) == I(0.0, 1) and cos((through)(1.0, 2.0)) == I(  #204 (line in Coconut source)
        math.cos(2), math.cos(1))  #205 (line in Coconut source)
    assert cos((through)(3.0, 4.0)) == I(-1, math.cos(4))  #207 (line in Coconut source)
    assert sin((through)(0.0, 7.0)) == I(-1, 1) and sin((through)(1.0, 6.0)) == I(-1, 1)  #208 (line in Coconut source)
    assert (  #209 (line in Coconut source)
        tan((through)(0.0, 1.0)) == I(0.0, math.tan(1)) and tan((through)(1.0, 2.0)) == whole)  #210 (line in Coconut source)
    assert exp((through)(0.0, 1000.0)) == I(1.0, math.inf) and exp(empty) == empty  #212 (line in Coconut source)
    assert log((through)(0, 1)) == I(-math.inf, 0.0) and log((through)(-2, -1)) == empty  #213 (line in Coconut source)
    assert asin((through)(2, 3)) == empty and acos((through)(-3, 0)) == I(  #214 (line in Coconut source)
        math.pi / 2, math.pi)  #215 (line in Coconut source)
    assert atanh((through)(0, 5)) == I(0.0, math.inf) and acosh((through)(0, 1)) == I(  #217 (line in Coconut source)
        0.0, 0.0)  #218 (line in Coconut source)
    assert cosh((through)(-1.0, 2.0)) == I(1.0, math.cosh(2)) and cosh(empty) == empty  #220 (line in Coconut source)
    assert asin(NE.Interval(2, 3)) == NE.singleton(math.pi / 2)  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_functions_are_tight)  #202 (line in Coconut source)


def test_comparisons() -> None:  #224 (line in Coconut source)
    x, y, z = (through)(5, 10), (through)(20, 30), (through)(5, 20)  #225 (line in Coconut source)
    assert ((_coconut_op_U3c_U21)(x, y), (_coconut_op_U3c_U21)(z, y), (_coconut_op_U3e_U21)(y, x), (_coconut_op_U3e_U21)(y, z)) == (True, False, True, False)  #226 (line in Coconut source)
    assert ((_coconut_op_U3c_U3d_U21)(z, y), (_coconut_op_U3e_U3d_U21)(y, z), (_coconut_op_U3c_U3d_U21)(x, z)) == (True, True, False)  #227 (line in Coconut source)
    assert ((_coconut_op_U3d_U3d_U21)(singleton(5), singleton(5)), (_coconut_op_U3d_U3d_U21)(x, x)) == (True, False)  #228 (line in Coconut source)
    assert ((_coconut_op_U2f_U3d_U21)(x, y), (_coconut_op_U2f_U3d_U21)(z, y)) == (True, False)  #229 (line in Coconut source)
    assert ((_coconut_op_U3c_U3f)(x, z), (_coconut_op_U3c_U3f)(y, x), (_coconut_op_U3e_U3f)(z, x), (_coconut_op_U3e_U3f)(x, y)) == (True, False, True, False)  #230 (line in Coconut source)
    assert ((_coconut_op_U3e_U3d_U3f)(z, y), (_coconut_op_U3e_U3d_U3f)(x, y), (_coconut_op_U3c_U3d_U3f)(y, z)) == (True, False, True)  #231 (line in Coconut source)
    assert ((_coconut_op_U3d_U3d_U3f)(x, z), (_coconut_op_U3d_U3d_U3f)(x, y), (_coconut_op_U2f_U3d_U3f)(x, x), (_coconut_op_U2f_U3d_U3f)(singleton(1), singleton(1))) == (  #232 (line in Coconut source)
        True,  #233 (line in Coconut source)
        False,  #234 (line in Coconut source)
        True,  #235 (line in Coconut source)
        False)  #236 (line in Coconut source)
    assert ((_coconut_op_U3c_U21)(empty, x), (_coconut_op_U3c_U3f)(empty, x)) == (True, False)  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_comparisons)  #224 (line in Coconut source)


def test_any_comparison() -> None:  #241 (line in Coconut source)
    ops = [(_coconut.operator.lt), (_coconut.operator.le), (_coconut.operator.eq), (_coconut.operator.ne), (_coconut.operator.ge), (_coconut.operator.gt), lambda x, y: True, lambda x, y: False]  #242 (line in Coconut source)
    pairs = [  #243 (line in Coconut source)
        ((through)(5, 10), (through)(20, 30)),  #244 (line in Coconut source)
        (singleton(3), singleton(3)),  #245 (line in Coconut source)
        (I(1, 3), I(2, 4))]  #246 (line in Coconut source)
    assert [[certainly(op, x, y) for op in ops] for x, y in pairs] == [  #248 (line in Coconut source)
        [True, True, False, True, False, False, True, False],  #249 (line in Coconut source)
        [False, True, True, False, True, False, True, False],  #250 (line in Coconut source)
        [False, False, False, False, False, False, True, False]]  #251 (line in Coconut source)
    assert [[possibly(op, x, y) for op in ops] for x, y in pairs] == [  #253 (line in Coconut source)
        [True, True, False, True, False, False, True, False],  #254 (line in Coconut source)
        [False, True, True, False, True, False, True, False],  #255 (line in Coconut source)
        [True, True, True, True, True, True, True, False]]  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_any_comparison)  #241 (line in Coconut source)


def test_subsets() -> None:  #260 (line in Coconut source)
    assert contains((through)(20, 40), (through)(25, 35)) and not contains(  #261 (line in Coconut source)
        I(20, 40), I(15, 35))  #262 (line in Coconut source)
    assert (  #264 (line in Coconut source)
        contains(empty, empty)  #265 (line in Coconut source)
        and contains(I(1, 2), empty)  #266 (line in Coconut source)
        and not contains(empty, I(1, 2)))  #267 (line in Coconut source)
    assert (isSubsetOf)(((through)(25, 35)), ((through)(20, 40)))  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_subsets)  #260 (line in Coconut source)


def test_integer_division() -> None:  #272 (line in Coconut source)
    ints = [I(a, b) for a in range(-7, 8, 2) for b in range(a, 8, 3)]  #273 (line in Coconut source)
    divisors = [  #274 (line in Coconut source)
        I(c, d) for c in (-5, -3, -1, 1, 2, 4) for d in range(c, c + 3) if c * d > 0]  #275 (line in Coconut source)
    ops = [  #277 (line in Coconut source)
        (iquot, lambda a, b: int(a / b)),  #278 (line in Coconut source)
        (irem, math.fmod),  #279 (line in Coconut source)
        (idiv, (_coconut.operator.floordiv)),  #280 (line in Coconut source)
        (imod, (_coconut.operator.mod))]  #281 (line in Coconut source)
    assert [  #283 (line in Coconut source)
        (x, y, m, n)  #284 (line in Coconut source)
        for enclosed, op in ops  #285 (line in Coconut source)
        for x in ints  #286 (line in Coconut source)
        for y in divisors  #287 (line in Coconut source)
        for m in range(inf(x), sup(x) + 1)  #288 (line in Coconut source)
        for n in range(inf(y), sup(y) + 1)  #289 (line in Coconut source)
        if not (member)(op(m, n), enclosed(x, y))  #290 (line in Coconut source)
        ] == []  #291 (line in Coconut source)
    assert idiv(I(-7, 7), I(2, 3)) == I(-4, 3) and iquot(I(-7, 7), 2) == I(-3, 3)  #292 (line in Coconut source)
    assert (isinstance)(raised(lambda: idiv(I(1, 2), I(-1, 1))), DivideByZero)  #293 (line in Coconut source)
    assert idiv(empty, 2) == empty  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_integer_division)  #272 (line in Coconut source)


def test_nonempty() -> None:  #297 (line in Coconut source)
    assert NE.through(3, 1) == NE.Interval(1, 3) == NE.symmetric(1) + 2  #298 (line in Coconut source)
    assert NE.interval(3, 1) == nothing  #299 (line in Coconut source)
    assert NE.intersection(NE.Interval(1, 3), NE.Interval(2, 5)) == Just(  #300 (line in Coconut source)
        NE.Interval(2, 3))  #301 (line in Coconut source)
    assert NE.intersection(NE.Interval(1, 3), NE.Interval(4, 5)) == nothing  #303 (line in Coconut source)
    assert NE.deflate(2.0, NE.Interval(-1.0, 1.0)) == NE.singleton(0.0)  #304 (line in Coconut source)
    assert [NE.clamp(NE.Interval(-10, 5), n) for n in (-12, -4, 11)] == [-10, -4, 5]  #305 (line in Coconut source)
    assert (isinstance)(raised(lambda: NE.Interval(1, 2) / 0), DivideByZero)  #306 (line in Coconut source)
    assert log(NE.Interval(-2, -1)) == NE.singleton(-math.inf)  #307 (line in Coconut source)
    assert show(NE.plusMinus(5, 2)) == "3 ... 7"  #308 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nonempty)  #297 (line in Coconut source)
