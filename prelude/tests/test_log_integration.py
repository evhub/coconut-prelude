#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc02bea34

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/tests/test_log_integration.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Numeric.Log (log-domain) and Numeric.Integration.TanhSinh (integration)."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



import math  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)

from prelude import cosh  #7 (line in Coconut source)
from prelude import exp  #7 (line in Coconut source)
from prelude import fmap  #7 (line in Coconut source)
from prelude import log  #7 (line in Coconut source)
from prelude import mappend  #7 (line in Coconut source)
from prelude import mempty  #7 (line in Coconut source)
from prelude import read  #7 (line in Coconut source)
from prelude import show  #7 (line in Coconut source)
from prelude import signum  #7 (line in Coconut source)
from prelude import sin  #7 (line in Coconut source)
from prelude import sqrt  #7 (line in Coconut source)
from prelude.Numeric.Integration.TanhSinh import absolute  #8 (line in Coconut source)
from prelude.Numeric.Integration.TanhSinh import confidence  #8 (line in Coconut source)
from prelude.Numeric.Integration.TanhSinh import everywhere  #8 (line in Coconut source)
from prelude.Numeric.Integration.TanhSinh import nonNegative  #8 (line in Coconut source)
from prelude.Numeric.Integration.TanhSinh import relative  #8 (line in Coconut source)
from prelude.Numeric.Integration.TanhSinh import Result  #8 (line in Coconut source)
from prelude.Numeric.Integration.TanhSinh import simpson  #8 (line in Coconut source)
from prelude.Numeric.Integration.TanhSinh import trap  #8 (line in Coconut source)
from prelude.Numeric.Log import Exp  #11 (line in Coconut source)
from prelude.Numeric.Log import Log  #11 (line in Coconut source)
from prelude.Numeric.Log import product  #11 (line in Coconut source)
from prelude.Numeric.Log import toLog  #11 (line in Coconut source)
from prelude.Numeric.Log import sum as logSum  #12 (line in Coconut source)
from prelude.Numeric.Log.Signed import SignedLog  #13 (line in Coconut source)
from prelude.Numeric.Log.Signed import SLExp  #13 (line in Coconut source)
from prelude.Numeric.Log.Signed import toSignedLog  #13 (line in Coconut source)
from prelude.tests.helpers import raised  #14 (line in Coconut source)


def close(x, y):  #17 (line in Coconut source)
    return float(x) == pytest.approx(y)  #17 (line in Coconut source)



def test_arithmetic() -> None:  #20 (line in Coconut source)
    a, b = toLog(0.3), toLog(0.2)  #21 (line in Coconut source)
    assert close(a * b, 0.06) and close(a + b, 0.5) and close(a - b, 0.1) and close(a / b, 1.5) and close(a**2, 0.09)  #22 (line in Coconut source)
    assert close(1 - a, 0.7) and close(2 * a, 0.6) and close(1 / b, 5) and close(0.5 + a, 0.8)  #23 (line in Coconut source)
    assert a > b and b < a and a >= a and toLog(0.5) == 0.5 and toLog(1) == 1 and a != -1 and a != "x" and 0.25 < a  #24 (line in Coconut source)
    assert a - a == 0 and math.isnan((b - a).ln) and not toLog(0) and a  #25 (line in Coconut source)
    assert toLog(0) + 0 == 0 and toLog(0) * 5 == 0 and toLog(0)**0 == 1 and a + 0 == a  #26 (line in Coconut source)
    assert (isinstance)(raised(lambda: toLog(-1)), ValueError)  #27 (line in Coconut source)
    tiny = toLog(0.5)**5000  #28 (line in Coconut source)
    assert float(tiny) == 0 and tiny.ln == pytest.approx(5000 * math.log(0.5)) and close(tiny / tiny, 1)  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_arithmetic)  #20 (line in Coconut source)


def test_sums() -> None:  #32 (line in Coconut source)
    assert close(logSum([0.1, toLog(0.2), 0.3]), 0.6) and logSum([]) == 0 and logSum([0, 0]) == 0  #33 (line in Coconut source)
    assert logSum([Exp(-10000),] * 4).ln == pytest.approx(-10000 + math.log(4))  #34 (line in Coconut source)
    assert close(product([0.5, 0.5, 4]), 1) and product([]) == 1  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sums)  #32 (line in Coconut source)


def test_classes() -> None:  #38 (line in Coconut source)
    a = toLog(0.25)  #39 (line in Coconut source)
    assert show(a) == "0.25" and read(show(a)) == 0.25 and repr(Exp(-1.0)) == "Exp(-1.0)" and read("0.25", Log) == a  #40 (line in Coconut source)
    assert (  #41 (line in Coconut source)
        close(exp(a), math.exp(0.25)) and close(sqrt(a), 0.5) and close(log(toLog(5)), math.log(5)) and signum(a) == 1)  #42 (line in Coconut source)
    assert fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Exp(1)) == Exp(2) and mappend(a, a) == 0.5 and (mappend)(a, mempty) == a  #44 (line in Coconut source)
    assert hash(toLog(1)) == hash(Exp(0.0)) and round(toLog(2.6)) == 3 and math.floor(toLog(2.6)) == 2  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_classes)  #38 (line in Coconut source)


def test_signed() -> None:  #48 (line in Coconut source)
    values = [-3, -2, -0.5, 0, 0.5, 2, 3]  #49 (line in Coconut source)
    signs = [*map(toSignedLog, values),]  #50 (line in Coconut source)
    pairs = [*cartesian_product(values, repeat=2),]  #51 (line in Coconut source)
    def _coconut_lambda_0(op):  #52 (line in Coconut source)
        return [op(toSignedLog(x), toSignedLog(y)) for x, y in pairs]  #52 (line in Coconut source)

    for_both = _coconut_lambda_0  #52 (line in Coconut source)
    assert [close(z, x + y) for z, (x, y) in zip(for_both((_coconut.operator.add)), pairs)] == [True,] * 49  #53 (line in Coconut source)
    assert [close(z, x * y) for z, (x, y) in zip(for_both((_coconut.operator.mul)), pairs)] == [True,] * 49  #54 (line in Coconut source)
    assert [close(z, x - y) for z, (x, y) in zip(for_both((_coconut_minus)), pairs)] == [True,] * 49  #55 (line in Coconut source)
    assert for_both((_coconut.operator.lt)) == [x < y for x, y in pairs] and for_both((_coconut.operator.eq)) == [x == y for x, y in pairs]  #56 (line in Coconut source)
    assert sorted(reversed(signs)) == signs and [float(signum(x)) for x in signs] == [-1, -1, -1, 0, 1, 1, 1]  #57 (line in Coconut source)
    a = toSignedLog(-2)  #58 (line in Coconut source)
    assert (  #59 (line in Coconut source)
        close(a**3, -8)  #60 (line in Coconut source)
        and close(a**2, 4)  #61 (line in Coconut source)
        and close(a**-1, -0.5)  #62 (line in Coconut source)
        and a**0 == 1  #63 (line in Coconut source)
        and close(1 / a, -0.5)  #64 (line in Coconut source)
        and close(1 - a, 3))  #65 (line in Coconut source)
    assert (  #67 (line in Coconut source)
        math.isnan(float(a**0.5))  #68 (line in Coconut source)
        and math.isnan(float(sqrt(a)))  #69 (line in Coconut source)
        and close(sin(a), math.sin(-2))  #70 (line in Coconut source)
        and close(cosh(a), math.cosh(2)))  #71 (line in Coconut source)
    assert (  #73 (line in Coconut source)
        SLExp(False, 0.0) == -1 and repr(SLExp(False, 0.0)) == "SLExp(False, 0.0)" and show(toSignedLog(-1)) == "-1.0")  #74 (line in Coconut source)
    assert (  #76 (line in Coconut source)
        read("-1.0", SignedLog) == -1  #77 (line in Coconut source)
        and toSignedLog(toLog(1)) == 1  #78 (line in Coconut source)
        and a != "x"  #79 (line in Coconut source)
        and mappend(a, -a) == 0 == -toSignedLog(0))  #80 (line in Coconut source)
    assert close((a**5001 + a**5000) / a**5000, -1)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_signed)  #48 (line in Coconut source)


def test_integration() -> None:  #85 (line in Coconut source)
    result = absolute(1e-6, trap(math.sin, math.pi / 2, math.pi))  #86 (line in Coconut source)
    assert result.result == pytest.approx(1, abs=1e-9) and result.evaluations == 49 and result.errorEstimate < 1e-7  #87 (line in Coconut source)
    assert absolute(1e-6, simpson(math.sin, 0, math.pi)).result == pytest.approx(2, abs=1e-7)  #88 (line in Coconut source)
    assert absolute(1e-6, trap(math.sin, math.pi, 0)).result == pytest.approx(-2, abs=1e-7)  #89 (line in Coconut source)
# with a singularity at one end
    assert absolute(1e-6, trap(lambda x: 1 / math.sqrt(math.sin(x)), 0, 1)).result == pytest.approx(  #91 (line in Coconut source)
        2.03480500404275, abs=1e-6)  #92 (line in Coconut source)
    assert relative(1e-9, everywhere(trap, lambda x: math.exp(-x * x))).result == pytest.approx(  #94 (line in Coconut source)
        math.sqrt(math.pi), abs=1e-9)  #95 (line in Coconut source)
    assert relative(1e-9, nonNegative(trap, lambda x: math.exp(-x))).result == pytest.approx(1, abs=1e-9)  #97 (line in Coconut source)
    low, high = confidence(absolute(1e-3, trap(lambda x: x**3, 0, 1)))  #98 (line in Coconut source)
    assert low < 0.25 < high  #99 (line in Coconut source)
    everything = list(trap(math.exp, 0, 1))  #100 (line in Coconut source)
    assert [r.evaluations for r in everything] == [13, 25, 49, 97, 193, 385, 769]  #101 (line in Coconut source)
    assert everything[-1].result == pytest.approx(math.e - 1, abs=1e-12)  #102 (line in Coconut source)
# what never gets as good as it should
    assert relative(1e-12, trap(lambda x: float(x > 0.3), 0, 1)).result == pytest.approx(0.7, abs=5e-3)  #104 (line in Coconut source)
    assert read(show(Result(1.0, 0.5, 3)), Result) == Result(1.0, 0.5, 3)  #105 (line in Coconut source)
    assert show(Result(1.0, 0.5, 3)) == "Result {result = 1.0, errorEstimate = 0.5, evaluations = 3}"  #106 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_integration)  #85 (line in Coconut source)
