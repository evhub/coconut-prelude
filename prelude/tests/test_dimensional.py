#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb36aa916

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_dimensional.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Numeric.Units.Dimensional (the dimensional package), many of which are its own."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



import math  #3 (line in Coconut source)
from fractions import Fraction  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

from prelude import Just  #8 (line in Coconut source)
from prelude import nothing  #8 (line in Coconut source)
from prelude import show  #8 (line in Coconut source)
from prelude.Control.Lens import over  #9 (line in Coconut source)
from prelude.Control.Lens import view  #9 (line in Coconut source)
from prelude.Data.ExactPi import approximateValue  #10 (line in Coconut source)
from prelude.Data.ExactPi import Approximate  #10 (line in Coconut source)
from prelude.Data.ExactPi import areExactlyEqual  #10 (line in Coconut source)
from prelude.Data.ExactPi import asExactPi  #10 (line in Coconut source)
from prelude.Data.ExactPi import Exact  #10 (line in Coconut source)
from prelude.Data.ExactPi import ExactPi  #10 (line in Coconut source)
from prelude.Data.ExactPi import getRationalLimit  #10 (line in Coconut source)
from prelude.Data.ExactPi import isExact  #10 (line in Coconut source)
from prelude.Data.ExactPi import isExactInteger  #10 (line in Coconut source)
from prelude.Data.ExactPi import rationalApproximations  #10 (line in Coconut source)
from prelude.Data.ExactPi import toExactInteger  #10 (line in Coconut source)
from prelude.Data.ExactPi import toExactRational  #10 (line in Coconut source)
from prelude.Linear.V2 import V2  #22 (line in Coconut source)
from prelude.Numeric.Units.Dimensional import _coconut_op_U2a_U7e  #23 (line in Coconut source)
from prelude.Numeric.Units.Dimensional import _coconut_op_U2f_U7e  #23 (line in Coconut source)
from prelude.Numeric.Units.Dimensional import _coconut_op_U2a_U7e_U7e  #23 (line in Coconut source)
from prelude.Numeric.Units.Dimensional import _coconut_op_U2f_U7e_U7e  #23 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import asList  #29 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import Dim  #29 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import dimension  #29 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import dLength  #29 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import dMass  #29 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import fractionalPower  #29 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import matchDimensions  #29 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import NoDimension  #29 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import nroot as dimRoot  #29 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import SomeDimension  #29 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dynamic import AnyQuantity  #41 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dynamic import demoteQuantity  #41 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dynamic import DynQuantity  #41 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dynamic import howMany  #41 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dynamic import invalidQuantity  #41 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dynamic import polydimensionalZero  #41 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dynamic import promoteQuantity  #41 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dynamic import promoteUnit  #41 (line in Coconut source)
import prelude.Numeric.Units.Dimensional.Float as F  #51 (line in Coconut source)
import prelude.Numeric.Units.Dimensional.NonSI as N  #52 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Numeric.Units.Dimensional.Prelude")  #53 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Prelude import *  #53 (line in Coconut source)
_coconut_star_import_0.finish()  #53 (line in Coconut source)
import prelude.Numeric.Units.Dimensional.Quantities as Q  #54 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.UnitNames import atom  #55 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.UnitNames import interchangeName  #55 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.UnitNames import reduce_  #55 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.UnitNames import ucum  #55 (line in Coconut source)
from prelude.tests.helpers import raised  #61 (line in Coconut source)


def test_exact_pi() -> None:  #64 (line in Coconut source)
    half = Exact(1, Fraction(1, 2))  #65 (line in Coconut source)
    assert (  #66 (line in Coconut source)
        2 * half == Exact(1, Fraction(1))  #67 (line in Coconut source)
        and isExact(half + half)  #68 (line in Coconut source)
        and float(half) == math.pi / 2)  #69 (line in Coconut source)
    assert (  #71 (line in Coconut source)
        half / half == 1  #72 (line in Coconut source)
        and half**2 == Exact(2, Fraction(1, 4))  #73 (line in Coconut source)
        and not isExact(half + 1)  #74 (line in Coconut source)
        and half + 0 == half)  #75 (line in Coconut source)
    assert [repr(x) for x in (asExactPi(0.1), half, half**-2, Approximate(1.5))] == [  #77 (line in Coconut source)
        "Exactly 1/10", "Exactly pi * 1/2", "Exactly pi^-2 * 4", "Approximately 1.5"]  #78 (line in Coconut source)
    assert (  #80 (line in Coconut source)
        0 * Approximate(2.0) == 0  #81 (line in Coconut source)
        and isExact(0 * Approximate(2.0))  #82 (line in Coconut source)
        and half < 2 < half + half  #83 (line in Coconut source)
        and -half < 0 < abs(-half))  #84 (line in Coconut source)
    assert (  #86 (line in Coconut source)
        sin(half) == Approximate(1.0)  #87 (line in Coconut source)
        and (isinstance)(sin(half), ExactPi)  #88 (line in Coconut source)
        and isExact(exp(asExactPi(0))))  #89 (line in Coconut source)
    assert (  #91 (line in Coconut source)
        toExactInteger(asExactPi(3)) == Just(3)  #92 (line in Coconut source)
        and not isExactInteger(half)  #93 (line in Coconut source)
        and toExactRational(half) == nothing)  #94 (line in Coconut source)
    assert areExactlyEqual(Exact(1, Fraction(0)), Exact(0, Fraction(0))) and not areExactlyEqual(  #96 (line in Coconut source)
        Approximate(1.0), Approximate(1.0))  #97 (line in Coconut source)
    near = (list)(_coconut_iter_getitem(rationalApproximations(half), _coconut.slice(None, 4)))  #99 (line in Coconut source)
    assert (  #100 (line in Coconut source)
        float(near[0]) == pytest.approx(math.pi / 2, abs=1e-3)  #101 (line in Coconut source)
        and float(near[3]) == math.pi / 2)  #102 (line in Coconut source)
    assert (  #104 (line in Coconut source)
        [abs(x - near[3]) > abs(y - near[3]) for x, y in zip(near, near[1:])]  #105 (line in Coconut source)
        == [True,] * 3)  #106 (line in Coconut source)
    assert getRationalLimit((_coconut.operator.eq), rationalApproximations(Exact(2, Fraction(3)))) == pytest.approx(  #108 (line in Coconut source)
        approximateValue(Exact(2, Fraction(3))))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exact_pi)  #64 (line in Coconut source)


def test_arithmetic() -> None:  #113 (line in Coconut source)
    assert (  #114 (line in Coconut source)
        ((_coconut_op_U2a_U7e)(3, one))**2 == (_coconut_op_U2a_U7e)(9, one) and ((_coconut_op_U2a_U7e)(12.1231,  #115 (line in Coconut source)
        one))**0 == (_coconut_op_U2a_U7e)(1, one) and ((_coconut_op_U2a_U7e)(2,  #116 (line in Coconut source)
        one))**-2 == (_coconut_op_U2a_U7e)(0.25, one))  #117 (line in Coconut source)
    assert _3**_2 == 9 and _3**(-2.231) == 3**-2.231  #119 (line in Coconut source)
    assert (  #120 (line in Coconut source)
        2 * meter + 3 * meter == 5 * meter == ((_coconut_op_U2a_U7e)(5, meter))  #121 (line in Coconut source)
        and 1 * kilo(meter) - 1 * meter == 999 * meter)  #122 (line in Coconut source)
    assert (  #124 (line in Coconut source)
        90 * kilo(meter) / hour == 25 * meter / second  #125 (line in Coconut source)
        and (_coconut_op_U2f_U7e)(((_coconut_op_U2a_U7e)(90.0, kilo(meter) / hour)), meter / second) == 25)  #126 (line in Coconut source)
    _coconut_where_foot_0, _coconut_where_inch_0 = N.foot, N.inch  #133 (line in Coconut source)
    assert (  #128 (line in Coconut source)
        (_coconut_op_U2f_U7e)(((_coconut_op_U2a_U7e)(5, hour)), minute) == 300  #129 (line in Coconut source)
        and 1000 * gram == 1 * kilo(gram)  #130 (line in Coconut source)
        and ((_coconut_op_U2f_U7e)(((_coconut_op_U2a_U7e)(1, _coconut_where_foot_0)), _coconut_where_inch_0)) == pytest.approx(12))  #131 (line in Coconut source)

    assert (  #134 (line in Coconut source)
        abs(-3 * meter) == 3 * meter  #135 (line in Coconut source)
        and signum(-3 * meter) == -1  #136 (line in Coconut source)
        and -(2 * second) < 0 < 2 * second)  #137 (line in Coconut source)
    assert (  #139 (line in Coconut source)
        max([3 * minute, 170 * second, 0.01 * hour]) == 3 * minute  #140 (line in Coconut source)
        and sorted([2 * gram, 1 * gram])[0] == 1 * gram)  #141 (line in Coconut source)
    assert (  #143 (line in Coconut source)
        5 / second == 5 * hertz  #144 (line in Coconut source)
        and meter * (2 * second) == 2 * meter * second  #145 (line in Coconut source)
        and meter / (2 * second) == 0.5 * meter / second)  #146 (line in Coconut source)
    assert (  #148 (line in Coconut source)
        ((_coconut_op_U2a_U7e)(1, kilo(meter))).__eq__(1 * second) is False  #149 (line in Coconut source)
        and 1 * meter != 1  #150 (line in Coconut source)
        and {1.0 * meter: 3}[0.001 * kilo(meter)] == 3)  #151 (line in Coconut source)
    assert (  #153 (line in Coconut source)
        Fraction(1, 3) * hour == 20 * minute  #154 (line in Coconut source)
        and (isinstance)((_coconut_op_U2f_U7e)(Fraction(1, 3) * hour, minute), Fraction))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_arithmetic)  #113 (line in Coconut source)


def test_showing() -> None:  #159 (line in Coconut source)
    assert [show(x) for x in ((_coconut_op_U2a_U7e)(1.0, one), (_coconut_op_U2a_U7e)(2.0, meter), (_coconut_op_U2a_U7e)(2.0, meter / second), (_coconut_op_U2a_U7e)(2.0, meter**2 / second**2))] == [  #160 (line in Coconut source)
        "1.0", "2.0\xa0m", "2.0\xa0m\xa0s^-1", "2.0\xa0m^2\xa0s^-2"]  #161 (line in Coconut source)
    assert (  #163 (line in Coconut source)
        repr(2 * kilo(newton)) == "2000\xa0m\xa0kg\xa0s^-2"  #164 (line in Coconut source)
        and f"{2 * meter / 3:.2f}" == "0.67\xa0m")  #165 (line in Coconut source)
    speed = 25 * meter / second  #167 (line in Coconut source)
    assert (  #168 (line in Coconut source)
        showIn(kilo(meter) / hour, speed) == "90.0\xa0km\xa0/\xa0h"  #169 (line in Coconut source)
        and showIn(one, _2) == "2")  #170 (line in Coconut source)
    assert showIn((meter / second)**2, speed * speed) == "625.0\xa0(m\xa0/\xa0s)^2"  #172 (line in Coconut source)
    assert (  #173 (line in Coconut source)
        repr(degree)  #174 (line in Coconut source)
        == "The unit °, with value Exactly pi * 1/180 (or 0.017453292519943295)")  #175 (line in Coconut source)
    assert showIn(milli(liter), 1 * cubic(centi(meter))) == "1.0\xa0mL"  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_showing)  #159 (line in Coconut source)


def test_checking() -> None:  #180 (line in Coconut source)
    messages = [str(raised(f)) for f in (lambda: 1 * meter + 1 * second, lambda: 1 * meter < 1 * newton, lambda: sin(2 * meter), lambda: sqrt(2 * meter), lambda: (_coconut_op_U2f_U7e)(((_coconut_op_U2a_U7e)(1, meter)), second), lambda: 1 + 1 * meter, lambda: kilo(kilo(meter)), lambda: 2**(2 * meter))]  # type: ignore[operator]  #181 (line in Coconut source)
    assert messages == [  #191 (line in Coconut source)
        "+ needs two of the same dimension, not length (m) and time (s)",  #192 (line in Coconut source)
        "< needs two of the same dimension, not length (m) and length * mass / time^2 (m\xa0kg\xa0s^-2)",  #193 (line in Coconut source)
        "sin needs a plain number, not length (m)",  #194 (line in Coconut source)
        "length (m) to the power of 1/2 isn't made of whole powers",  #195 (line in Coconut source)
        "/~ needs two of the same dimension, not length (m) and time (s)",  #196 (line in Coconut source)
        "+ needs two of the same dimension, not a plain number and length (m)",  #197 (line in Coconut source)
        "km can't have a prefix, such as kilo",  #198 (line in Coconut source)
        "** needs a plain number, not length (m)"]  #199 (line in Coconut source)
    assert (isinstance)(raised(lambda: 1 * meter + 1 * second), DimensionError)  # type: ignore[operator]  #201 (line in Coconut source)
    assert (  #202 (line in Coconut source)
        _0 + 2 * meter == 2 * meter  #203 (line in Coconut source)
        and _0 == 0 * second  #204 (line in Coconut source)
        and 0 * meter != 0 * second  #205 (line in Coconut source)
        and 0 < 1 * second)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_checking)  #180 (line in Coconut source)


def test_functions() -> None:  #210 (line in Coconut source)
    assert (  #211 (line in Coconut source)
        sqrt(9 * square(meter)) == 3 * meter  #212 (line in Coconut source)
        and cbrt(8.0 * cubic(meter)) == 2 * meter  #213 (line in Coconut source)
        and (4 * square(meter))**0.5 == 2 * meter)  #214 (line in Coconut source)
    assert (  #216 (line in Coconut source)
        sin(30.0 * degree) == pytest.approx(0.5)  #217 (line in Coconut source)
        and atan2(1 * meter, 1 * meter) == pytest.approx(math.pi / 4))  #218 (line in Coconut source)
    assert exp(_1).value == math.e and log(_1) == 0 and recip(4 * second) == 0.25 * hertz  #220 (line in Coconut source)
    assert (  #221 (line in Coconut source)
        sum([1 * meter, 2 * meter]) == 3 * meter  #222 (line in Coconut source)
        and sum([]) == 0 * second  #223 (line in Coconut source)
        and mean([1 * gram, 3 * gram]) == 2 * gram)  #224 (line in Coconut source)
    assert (  #226 (line in Coconut source)
        product([_2, _3]) == 6  #227 (line in Coconut source)
        and dimensionlessLength("abc") == 3  #228 (line in Coconut source)
        and reduce((_coconut.operator.add), [1 * meter,] * 3, 0) == 3 * meter)  #229 (line in Coconut source)
    assert (  #231 (line in Coconut source)
        ((_coconut_op_U2a_U7e_U7e)([60, 30], minute)) == [1 * hour, 0.5 * hour]  #232 (line in Coconut source)
        and ((_coconut_op_U2f_U7e_U7e)([1 * hour,], minute)) == [60,])  #233 (line in Coconut source)
    cases = [  #235 (line in Coconut source)
        (1, 6, 0, [1, 6]),  #236 (line in Coconut source)
        (1, 6, -1, [1, 6]),  #237 (line in Coconut source)
        (1, 6, 4, [1, 2, 3, 4, 5, 6]),  #238 (line in Coconut source)
        (0, 6, 2, [0, 2, 4, 6]),  #239 (line in Coconut source)
        (6, 0, 2, [6, 4, 2, 0])]  #240 (line in Coconut source)
    assert [(_coconut_op_U2f_U7e_U7e)(nFromTo(a * meter, b * meter, n), meter) for a, b, n, _ in cases] == [  #242 (line in Coconut source)
        pytest.approx(e) for _, _, _, e in cases]  #243 (line in Coconut source)
    assert nFromTo(_0, _0, 2) == [0, 0, 0, 0]  #245 (line in Coconut source)
    assert (  #246 (line in Coconut source)
        over(asLens(minute), (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), 1 * hour) == 61 * minute  #247 (line in Coconut source)
        and view(asLens(gram), 1 * kilo(gram)) == 1000)  #248 (line in Coconut source)
    assert (isinstance)(changeRep(Fraction, 0.5 * meter).value, Fraction)  #250 (line in Coconut source)
    # numbers can be vectors
    assert (_coconut_op_U2a_U7e)(V2(3, 4), kilo(meter)) == Quantity(V2(3000, 4000), dimension(meter))  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_functions)  #210 (line in Coconut source)


def test_escape_velocity() -> None:  #255 (line in Coconut source)
    @_coconut_tco  #256 (line in Coconut source)
    def escapeVelocity(m: Mass[float], r: Length[float]) -> Velocity[float]:  #256 (line in Coconut source)
        g = 6.6720e-11 * newton * meter**2 / kilo(gram)**2  #257 (line in Coconut source)
        return _coconut_tail_call_of(sqrt)(2 * g * m / r)  #258 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(escapeVelocity, None, lambda: {"Mass": lambda: Mass, "float": lambda: float, "Length": lambda: Length, "Velocity": lambda: Velocity})  #256 (line in Coconut source)


    assert (_coconut_op_U2f_U7e)(escapeVelocity(5.97e24 * kilo(gram), 6371.0 * kilo(meter)), kilo(meter) / second) == pytest.approx(  #260 (line in Coconut source)
        11.182, abs=1e-3)  #261 (line in Coconut source)
    journey = sum([1 * N.mile / v for v in (_coconut_op_U2a_U7e_U7e)([60, 50, 40, 30], kilo(meter) / hour)])  #263 (line in Coconut source)
    assert showIn(minute, journey)[:6] == "9.1732" and (_coconut_op_U2f_U7e)((4 * N.mile / journey), N.mile / hour) == pytest.approx(  #264 (line in Coconut source)
        26.163, abs=1e-3)  #265 (line in Coconut source)


# Each unit beside one that has to have the same dimension:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_escape_velocity)  #255 (line in Coconut source)


SYNONYMS = {  #271 (line in Coconut source)
    "Area": meter**2,  #272 (line in Coconut source)
    "Volume": meter**3,  #273 (line in Coconut source)
    "Velocity": meter / second,  #274 (line in Coconut source)
    "Acceleration": meter / second**2,  #275 (line in Coconut source)
    "WaveNumber": meter**-1,  #276 (line in Coconut source)
    "Density": kilo(gram) / meter**3,  #277 (line in Coconut source)
    "SpecificVolume": meter**3 / kilo(gram),  #278 (line in Coconut source)
    "CurrentDensity": ampere / meter**2,  #279 (line in Coconut source)
    "MagneticFieldStrength": ampere / meter,  #280 (line in Coconut source)
    "Concentration": mole / meter**3,  #281 (line in Coconut source)
    "Luminance": candela / meter**2,  #282 (line in Coconut source)
    "PlaneAngle": meter / meter,  #283 (line in Coconut source)
    "SolidAngle": meter**2 / meter**2,  #284 (line in Coconut source)
    "Frequency": one / second,  #285 (line in Coconut source)
    "Force": meter * kilo(gram) / second**2,  #286 (line in Coconut source)
    "Pressure": newton / meter**2,  #287 (line in Coconut source)
    "Energy": newton * meter, "Power": joule / second, "ElectricCharge": second * ampere,  #288 (line in Coconut source)
    "ElectricPotential": watt / ampere,  #289 (line in Coconut source)
    "Capacitance": coulomb / volt,  #290 (line in Coconut source)
    "ElectricResistance": volt / ampere,  #291 (line in Coconut source)
    "ElectricConductance": ampere / volt,  #292 (line in Coconut source)
    "MagneticFlux": volt * second,  #293 (line in Coconut source)
    "MagneticFluxDensity": weber / meter**2,  #294 (line in Coconut source)
    "Inductance": weber / ampere,  #295 (line in Coconut source)
    "LuminousFlux": candela * steradian,  #296 (line in Coconut source)
    "Illuminance": lumen / meter**2,  #297 (line in Coconut source)
    "Activity": one / second,  #298 (line in Coconut source)
    "AbsorbedDose": joule / kilo(gram),  #299 (line in Coconut source)
    "DoseEquivalent": joule / kilo(gram),  #300 (line in Coconut source)
    "CatalyticActivity": mole / second,  #301 (line in Coconut source)
    "AngularVelocity": radian / second,  #302 (line in Coconut source)
    "AngularAcceleration": radian / second**2,  #303 (line in Coconut source)
    "DynamicViscosity": pascal * second,  #304 (line in Coconut source)
    "MomentOfForce": newton * meter,  #305 (line in Coconut source)
    "SurfaceTension": newton / meter,  #306 (line in Coconut source)
    "HeatFluxDensity": watt / meter**2,  #307 (line in Coconut source)
    "RadiantIntensity": watt / steradian,  #308 (line in Coconut source)
    "Radiance": watt / (meter**2 * steradian),  #309 (line in Coconut source)
    "HeatCapacity": joule / kelvin,  #310 (line in Coconut source)
    "SpecificHeatCapacity": joule / (kilo(gram) * kelvin),  #311 (line in Coconut source)
    "ThermalConductivity": watt / (meter * kelvin),  #312 (line in Coconut source)
    "EnergyDensity": joule / meter**3,  #313 (line in Coconut source)
    "ElectricFieldStrength": volt / meter,  #314 (line in Coconut source)
    "ElectricChargeDensity": coulomb / meter**3,  #315 (line in Coconut source)
    "ElectricFluxDensity": coulomb / meter**2,  #316 (line in Coconut source)
    "Permittivity": farad / meter,  #317 (line in Coconut source)
    "Permeability": henry / meter,  #318 (line in Coconut source)
    "MolarEnergy": joule / mole,  #319 (line in Coconut source)
    "MolarEntropy": joule / (mole * kelvin),  #320 (line in Coconut source)
    "Exposure": coulomb / kilo(gram),  #321 (line in Coconut source)
    "AbsorbedDoseRate": gray / second,  #322 (line in Coconut source)
    "GravitationalParameter": kilo(meter)**3 / second**2}  #323 (line in Coconut source)
NAMED = {  #325 (line in Coconut source)
    hertz: "Frequency",  #326 (line in Coconut source)
    newton: "Force",  #327 (line in Coconut source)
    pascal: "Pressure",  #328 (line in Coconut source)
    joule: "Energy",  #329 (line in Coconut source)
    watt: "Power",  #330 (line in Coconut source)
    coulomb: "ElectricCharge",  #331 (line in Coconut source)
    volt: "ElectricPotential",  #332 (line in Coconut source)
    farad: "Capacitance",  #333 (line in Coconut source)
    ohm: "ElectricResistance",  #334 (line in Coconut source)
    siemens: "ElectricConductance",  #335 (line in Coconut source)
    weber: "MagneticFlux",  #336 (line in Coconut source)
    tesla: "MagneticFluxDensity",  #337 (line in Coconut source)
    henry: "Inductance",  #338 (line in Coconut source)
    lux: "Illuminance",  #339 (line in Coconut source)
    katal: "CatalyticActivity",  #340 (line in Coconut source)
    N.psi: "Pressure",  #341 (line in Coconut source)
    N.horsepower: "Power",  #342 (line in Coconut source)
    N.slug: "Mass",  #343 (line in Coconut source)
    N.knot: "Velocity",  #344 (line in Coconut source)
    N.gee: "Acceleration",  #345 (line in Coconut source)
    N.stokes: "KinematicViscosity",  #346 (line in Coconut source)
    N.btu: "Energy",  #347 (line in Coconut source)
    N.usGallon: "Volume",  #348 (line in Coconut source)
    N.acre: "Area",  #349 (line in Coconut source)
    N.inHg: "Pressure",  #350 (line in Coconut source)
    N.technicalAtmosphere: "Pressure",  #351 (line in Coconut source)
    hectare: "Area"}  #352 (line in Coconut source)


def test_synonyms() -> None:  #356 (line in Coconut source)
    quantities = {**vars(Q), "Mass": Mass}  #357 (line in Coconut source)
    assert ([  #358 (line in Coconut source)
            name  #360 (line in Coconut source)
            for name, unit in SYNONYMS.items()  #361 (line in Coconut source)
            if promoteQuantity(quantities[name], (_coconut_op_U2a_U7e)(1.0, unit)) == nothing]  #362 (line in Coconut source)
        == [])  #364 (line in Coconut source)
    assert ([  #366 (line in Coconut source)
            name  #368 (line in Coconut source)
            for unit, name in NAMED.items()  #369 (line in Coconut source)
            if promoteQuantity(quantities[name], (_coconut_op_U2a_U7e)(1.0, unit)) == nothing]  #370 (line in Coconut source)
        == [])  #372 (line in Coconut source)
    assert [dimension(vars(Q)["D" + name]) == dimension(unit) for name, unit in SYNONYMS.items()] == [True,] * len(  #374 (line in Coconut source)
        SYNONYMS)  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_synonyms)  #356 (line in Coconut source)


def test_units() -> None:  #379 (line in Coconut source)
    values = [(_coconut_op_U2f_U7e)(((_coconut_op_U2a_U7e)(x, u)), v) for x, u, v in [  #380 (line in Coconut source)
        (1.0, N.mile, kilo(meter)),  #381 (line in Coconut source)
        (1.0, N.poundForce, newton),  #382 (line in Coconut source)
        (1.0, N.horsepower, watt),  #383 (line in Coconut source)
        (1.0, N.psi, pascal),  #384 (line in Coconut source)
        (1.0, N.usGallon, liter),  #385 (line in Coconut source)
        (180.0, degree, radian),  #386 (line in Coconut source)
        (1.0, N.revolution, degree),  #387 (line in Coconut source)
        (1.0, N.year, day),  #388 (line in Coconut source)
        (1.0, N.atmosphere, N.mmHg),  #389 (line in Coconut source)
        (100.0, N.knot, kilo(meter) / hour),  #390 (line in Coconut source)
        (1.0, N.electronVolt, joule),  #391 (line in Coconut source)
        (1.0, N.acre, square(meter))]]  #392 (line in Coconut source)
    assert values == pytest.approx([  #394 (line in Coconut source)
        1.609344,  #395 (line in Coconut source)
        4.4482216152605,  #396 (line in Coconut source)
        745.6998715822702,  #397 (line in Coconut source)
        6894.757293168,  #398 (line in Coconut source)
        3.785411784,  #399 (line in Coconut source)
        math.pi,  #400 (line in Coconut source)
        360,  #401 (line in Coconut source)
        365.25,  #402 (line in Coconut source)
        760.0021,  #403 (line in Coconut source)
        185.2, 1.60217733e-19, 4046.8564224],  #404 (line in Coconut source)
        rel=1e-7)  #405 (line in Coconut source)
    assert fromDegreeCelsiusAbsolute(20) == 293.15 * kelvin and toDegreeCelsiusAbsolute(300 * kelvin) == pytest.approx(  #406 (line in Coconut source)
        26.85)  #407 (line in Coconut source)
    assert (  #409 (line in Coconut source)
        interchangeName(kilo(gram) * meter / second**2).name == "kg.m/s2"  #410 (line in Coconut source)
        and show(interchangeName(N.slug)) == "slug (Issued by DimensionalLibrary)")  #411 (line in Coconut source)
    smoot = mkUnitQ(atom("smoot", "sm", "smoot"), 1.7018, meter)  #413 (line in Coconut source)
    assert (  #414 (line in Coconut source)
        showIn(smoot, 620.09 * meter)[:6] == "364.37"  #415 (line in Coconut source)
        and (isinstance)(raised(lambda: mkUnitZ(ucum("x", "x", "x"), 0, meter)), ValueError))  #416 (line in Coconut source)
    assert (  #418 (line in Coconut source)
        show(reduce_((kilo(meter) / one * one).name)) == "km"  #419 (line in Coconut source)
        and show(reduce_(((meter**2)**3).name)) == "m^6")  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_units)  #379 (line in Coconut source)


def test_dimensions() -> None:  #424 (line in Coconut source)
    assert (  #425 (line in Coconut source)
        dLength * dMass / dLength == dMass  #426 (line in Coconut source)
        and asList(dLength**2) == [2, 0, 0, 0, 0, 0, 0]  #427 (line in Coconut source)
        and dLength**0 == Dim())  #428 (line in Coconut source)
    assert (  #430 (line in Coconut source)
        dimRoot(2, dLength**4) == Just(dLength**2)  #431 (line in Coconut source)
        and dimRoot(2, dLength) == nothing == dimRoot(0, dLength))  #432 (line in Coconut source)
    assert fractionalPower(dLength**3, 1 / 3) == Just(dLength)  #434 (line in Coconut source)
    assert matchDimensions(SomeDimension(dLength), SomeDimension(dMass)) == NoDimension()  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dimensions)  #424 (line in Coconut source)


def test_dynamic() -> None:  #438 (line in Coconut source)
    x: AnyQuantity[float] = (_coconut_op_U2a_U7e)(12.3, meter)  #439 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and Length[float]  #440 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and Mass[float]  #440 (line in Coconut source)
    assert (  #440 (line in Coconut source)
        promoteQuantity(_coconut.Annotated['Length[float]', _coconut_type_expr_0], x) == Just(12.3 * meter)  #441 (line in Coconut source)
        and promoteQuantity(_coconut.Annotated['Mass[float]', _coconut_type_expr_1], x) == nothing)  #442 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and Length[float]  #444 (line in Coconut source)
    assert (  #444 (line in Coconut source)
        promoteQuantity(_coconut.Annotated['Length[float]', _coconut_type_expr_2], invalidQuantity)  #445 (line in Coconut source)
        == nothing  #446 (line in Coconut source)
        == howMany(x, second))  #447 (line in Coconut source)
    assert howMany(x, centi(meter)) == Just(pytest.approx(1230))  #449 (line in Coconut source)
    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and Unit[Q.DForce]  #450 (line in Coconut source)
    _coconut_type_expr_4 = lambda: not TYPE_CHECKING and Unit[Q.DForce]  #450 (line in Coconut source)
    assert (  #450 (line in Coconut source)
        promoteUnit(_coconut.Annotated['Unit[Q.DForce]', _coconut_type_expr_3], newton) == Just(newton)  #451 (line in Coconut source)
        and promoteUnit(_coconut.Annotated['Unit[Q.DForce]', _coconut_type_expr_4], meter) == nothing)  #452 (line in Coconut source)
    a, b, t = (  #454 (line in Coconut source)
        demoteQuantity(x), demoteQuantity((_coconut_op_U2a_U7e)(-7.9, meter)), demoteQuantity((_coconut_op_U2a_U7e)(14.9, second)))  #455 (line in Coconut source)
    assert (  #457 (line in Coconut source)
        a + b == demoteQuantity(12.3 * meter + -7.9 * meter)  #458 (line in Coconut source)
        and a + t == invalidQuantity == (a + t) * a  #459 (line in Coconut source)
        and a * t == t * a)  #460 (line in Coconut source)
    assert (  #462 (line in Coconut source)
        t + polydimensionalZero == t == polydimensionalZero + t  #463 (line in Coconut source)
        and t * polydimensionalZero == polydimensionalZero)  #464 (line in Coconut source)
    assert (  #466 (line in Coconut source)
        sqrt(a) == invalidQuantity == sin(a)  #467 (line in Coconut source)
        and sqrt(a * a) == a  #468 (line in Coconut source)
        and -abs(b) == b  #469 (line in Coconut source)
        and signum(b) == DynQuantity(Quantity(-1.0)))  #470 (line in Coconut source)
    assert (  #472 (line in Coconut source)
        repr(a / t)[:4] == "0.82"  #473 (line in Coconut source)
        and repr(a + t) == "invalidQuantity"  #474 (line in Coconut source)
        and (isinstance)(raised(lambda: a / DynQuantity(0 * second)), ZeroDivisionError))  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dynamic)  #438 (line in Coconut source)


def test_float() -> None:  #479 (line in Coconut source)
    assert (  #480 (line in Coconut source)
        F.isInfinite(1 / (F.infinity * 0 + 1 * second)) is False  #481 (line in Coconut source)
        and F.isNaN(F.nan + 1 * meter)  #482 (line in Coconut source)
        and F.infinity > 3 * meter)  #483 (line in Coconut source)
    assert F.isNegativeZero(F.copySign(0.0 * meter, -1.0 * meter)) and F.identicalIEEE(  #485 (line in Coconut source)
        F.nan, F.nan)  #486 (line in Coconut source)
    assert (  #488 (line in Coconut source)
        F.scaleFloat(3, 1.0 * meter) == 8 * meter  #489 (line in Coconut source)
        and F.isDenormalized(F.minNormal / 2)  #490 (line in Coconut source)
        and not F.isFiniteNumber(F.maxFinite * 2))  #491 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_float)  #479 (line in Coconut source)
