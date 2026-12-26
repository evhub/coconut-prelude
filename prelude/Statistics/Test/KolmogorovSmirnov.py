#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x52d27153

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Statistics/Test/KolmogorovSmirnov.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Statistics.Test.KolmogorovSmirnov (the statistics package): whether a sample is
from a distribution, or two are from the same one, by how far apart their
cumulative distributions are at most.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



import math as _math  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from bisect import bisect_right as _bisect_right  #10 (line in Coconut source)

from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Statistics.Distribution import cumulative  #13 (line in Coconut source)
from prelude.Statistics.Matrix import Matrix  #14 (line in Coconut source)
from prelude.Statistics.Matrix import center  #14 (line in Coconut source)
from prelude.Statistics.Matrix import generate  #14 (line in Coconut source)
from prelude.Statistics.Matrix import map as _map  #14 (line in Coconut source)
from prelude.Statistics.Types import mkPValue  #15 (line in Coconut source)
from prelude.Statistics.Test.Types import AGreater  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Statistics.Test.Types import BGreater  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Statistics.Test.Types import NotSignificant  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Statistics.Test.Types import PositionTest  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Statistics.Test.Types import SamplesDiffer  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Statistics.Test.Types import Significant  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Statistics.Test.Types import Test  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Statistics.Test.Types import TestResult  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Statistics.Test.Types import isSignificant  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Statistics.Test.Types import significant  # NOQA (re-exported)  #16 (line in Coconut source)


@_coconut_tco  #22 (line in Coconut source)
def _tested(probability: float, d: float) -> Maybe[Test[Unit]]:  #22 (line in Coconut source)
    return _coconut_tail_call_of(Just)(Test(mkPValue(min(1.0, max(0.0, 1 - probability))), d, ()))  #23 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tested)  #22 (line in Coconut source)


@_coconut_tco  #26 (line in Coconut source)
def kolmogorovSmirnovTest(d: T.Any, xs: _coconut.typing.Sequence[float]) -> Maybe[Test[Unit]]:  #26 (line in Coconut source)
    """
    kolmogorovSmirnovTest :: (Distribution d, Vector v Double) => d -> v Double -> Maybe (Test ())
    -- whose parameters weren't found from the sample
    """  #30 (line in Coconut source)
    return _coconut_tail_call_of(kolmogorovSmirnovTestCdf)(_coconut_partial(cumulative, d), xs)  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kolmogorovSmirnovTest)  #26 (line in Coconut source)


@_coconut_tco  #34 (line in Coconut source)
def kolmogorovSmirnovTestCdf(cdf: _coconut.typing.Callable[[float], float], xs: _coconut.typing.Sequence[float]) -> Maybe[Test[Unit]]:  #34 (line in Coconut source)
    """
    kolmogorovSmirnovTestCdf :: Vector v Double => (Double -> Double) -> v Double -> Maybe (Test ())
    """  #37 (line in Coconut source)
    _coconut_where_d_0 = kolmogorovSmirnovCdfD(cdf, xs)  #39 (line in Coconut source)


    if xs:  #38 (line in Coconut source)
        return _coconut_tail_call_of(_tested)(kolmogorovSmirnovProbability(len(xs), _coconut_where_d_0), _coconut_where_d_0)  #38 (line in Coconut source)
    return nothing  #38 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(kolmogorovSmirnovTestCdf)  #34 (line in Coconut source)


@_coconut_tco  #42 (line in Coconut source)
def kolmogorovSmirnovTest2(xs: _coconut.typing.Sequence[float], ys: _coconut.typing.Sequence[float]) -> Maybe[Test[Unit]]:  #42 (line in Coconut source)
    """
    kolmogorovSmirnovTest2 :: Vector v Double => v Double -> v Double -> Maybe (Test ())
    -- of two samples, approximately
    """  #46 (line in Coconut source)
    _coconut_where_n_0 = _math.sqrt(len(xs) * len(ys) / (len(xs) + len(ys))) if xs and ys else 1.0  #48 (line in Coconut source)
    _coconut_where_z_0 = kolmogorovSmirnov2D(xs, ys) * (_coconut_where_n_0 + 0.12 + 0.11 / _coconut_where_n_0)  #49 (line in Coconut source)


    if xs and ys:  #47 (line in Coconut source)
        return _coconut_tail_call_of(_tested)(_limit(_coconut_where_z_0), _coconut_where_z_0)  #47 (line in Coconut source)
    return nothing  #47 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(kolmogorovSmirnovTest2)  #42 (line in Coconut source)


def _limit(z: float) -> float:  #52 (line in Coconut source)
    """The distribution for large samples."""  #53 (line in Coconut source)
    _coconut_where_y_0 = _math.exp(-_math.pi**2 / (8 * max(z, 0.05)**2))  #61 (line in Coconut source)
    _coconut_where_x_0 = _math.exp(-2 * z * z)  #62 (line in Coconut source)


    return (  #54 (line in Coconut source)
        0.0 if z < 0.05  #55 (line in Coconut source)
        else _math.sqrt(2 * _math.pi) / z * sum(  #56 (line in Coconut source)
            (_coconut_where_y_0**(k * k) for k in (1, 3, 5, 7)))  #57 (line in Coconut source)
        if z < 1.18  #58 (line in Coconut source)
        else 1 - 2 * (_coconut_where_x_0 - _coconut_where_x_0**4 + _coconut_where_x_0**9))  #59 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_limit)  #52 (line in Coconut source)


def kolmogorovSmirnovCdfD(cdf: _coconut.typing.Callable[[float], float], xs: _coconut.typing.Sequence[float]) -> float:  #65 (line in Coconut source)
    """
    kolmogorovSmirnovCdfD :: Vector v Double => (Double -> Double) -> v Double -> Double
    """  #68 (line in Coconut source)
    return max((  #69 (line in Coconut source)
        max(abs(p - i / len(xs)), abs(p - (i + 1) / len(xs)))  #70 (line in Coconut source)
        for i, p in enumerate(map(cdf, sorted(xs))))  #71 (line in Coconut source)
        , default=0.0)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kolmogorovSmirnovCdfD)  #65 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def kolmogorovSmirnovD(d: T.Any, xs: _coconut.typing.Sequence[float]) -> float:  #75 (line in Coconut source)
    """
    kolmogorovSmirnovD :: (Distribution d, Vector v Double) => d -> v Double -> Double
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(kolmogorovSmirnovCdfD)(_coconut_partial(cumulative, d), xs)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kolmogorovSmirnovD)  #75 (line in Coconut source)


def kolmogorovSmirnov2D(xs: _coconut.typing.Sequence[float], ys: _coconut.typing.Sequence[float]) -> float:  #82 (line in Coconut source)
    """
    kolmogorovSmirnov2D :: Vector v Double => v Double -> v Double -> Double
    """  #85 (line in Coconut source)
    _coconut_where_xs1_0, _coconut_where_ys1_0 = sorted(xs), sorted(ys)  #91 (line in Coconut source)
    _coconut_where_below_0 = lambda zs, z: _bisect_right(zs, z) / len(zs)  #92 (line in Coconut source)


    # A matrix times a power of ten, since its elements would overflow:
    return (  #86 (line in Coconut source)
        max((abs(_coconut_where_below_0(_coconut_where_xs1_0, z) - _coconut_where_below_0(_coconut_where_ys1_0, z)) for z in [*xs, *ys]), default=0.0)  #87 (line in Coconut source)
        if xs and ys  #88 (line in Coconut source)
        else 0.0)  #89 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(kolmogorovSmirnov2D)  #82 (line in Coconut source)


if TYPE_CHECKING:  #96 (line in Coconut source)
    _Scaled = _coconut.TypeAliasType("_Scaled", '(_coconut.typing.Tuple[int, Matrix])')  # type: _coconut.typing.TypeAlias  #96 (line in Coconut source)
else:  #96 (line in Coconut source)
    _Scaled = _coconut_type_alias('_Scaled', '(_coconut.typing.Tuple[int, Matrix])', _coconut.globals())  #96 (line in Coconut source)



def kolmogorovSmirnovProbability(n: int, d: float) -> float:  #99 (line in Coconut source)
    """
    kolmogorovSmirnovProbability :: Int -> Double -> Double
    -- that the distance of a sample of n numbers from its own distribution is
    --  less than d, by Marsaglia, Tsang, and Wang's method
    """  #104 (line in Coconut source)
    s = n * d * d  #105 (line in Coconut source)
    if s > 7.24 or s > 3.76 and n > 99:  #106 (line in Coconut source)
        return 1 - 2 * _math.exp(-(2.000071 + 0.331 / _math.sqrt(n) + 1.409 / n) * s)  #107 (line in Coconut source)
    k = int(n * d) + 1  #108 (line in Coconut source)
    exponent, m = _power((0, _durbin(2 * k - 1, k - n * d)), n)  #109 (line in Coconut source)
    result, e = reduce(_coconut_partial(_times, n), range(1, n + 1), (center(m), exponent))  #110 (line in Coconut source)
    return result * 10.0**e  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kolmogorovSmirnovProbability)  #99 (line in Coconut source)


def _times(n: int, acc: (_coconut.typing.Tuple[float, int]), i: int) -> (_coconut.typing.Tuple[float, int]):  #114 (line in Coconut source)
    _coconut_where_x_1, _coconut_where_e_0 = acc[0] * i / n, acc[1]  #116 (line in Coconut source)


    return (_coconut_where_x_1 * 1e140, _coconut_where_e_0 - 140) if _coconut_where_x_1 < 1e-140 else (_coconut_where_x_1, _coconut_where_e_0)  #115 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_times)  #114 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def _durbin(size: int, h: float) -> Matrix:  #119 (line in Coconut source)
    _coconut_where_corner_0 = (2 * h - 1)**size if 2 * h > 1 else 0.0  #121 (line in Coconut source)

    def _coconut_where_element_0(i, j):  #123 (line in Coconut source)
        if i - j + 1 < 0:  #124 (line in Coconut source)
            return 0.0  #125 (line in Coconut source)
        taken = (  #126 (line in Coconut source)
            (h**(i + 1) if j == 0 else 0.0)  #127 (line in Coconut source)
            + (h**(size - j) if i == size - 1 else 0.0)  #128 (line in Coconut source)
            - (_coconut_where_corner_0 if i == size - 1 and j == 0 else 0.0))  #129 (line in Coconut source)
        return (1.0 - taken) / _math.factorial(i - j + 1)  #131 (line in Coconut source)



    return _coconut_tail_call_of(generate)(size, size, _coconut_where_element_0)  #120 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_durbin)  #119 (line in Coconut source)


def _multiply(m1: _Scaled, m2: _Scaled) -> _Scaled:  #134 (line in Coconut source)
    _coconut_where_e_1, _coconut_where_product_0 = m1[0] + m2[0], m1[1] @ m2[1]  #138 (line in Coconut source)


    return (  #135 (line in Coconut source)
        (_coconut_where_e_1 + 140, _map((_coconut_complex_partial(_coconut.operator.mul, {1: 1e-140}, 2, ())), _coconut_where_product_0)) if center(_coconut_where_product_0) > 1e140 else (_coconut_where_e_1, _coconut_where_product_0))  #136 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_multiply)  #134 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def _power(m: _Scaled, n: int) -> _Scaled:  #141 (line in Coconut source)
    if n == 1:  #142 (line in Coconut source)
        return m  #143 (line in Coconut source)
    half = _power(m, n // 2)  #144 (line in Coconut source)
    whole = _multiply(half, half)  #145 (line in Coconut source)
    if n % 2:  #146 (line in Coconut source)
        return _coconut_tail_call_of(_multiply)(whole, m)  #146 (line in Coconut source)
    return whole  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_power)  #141 (line in Coconut source)


__all__ = [  #149 (line in Coconut source)
    "kolmogorovSmirnovTest",  #150 (line in Coconut source)
    "kolmogorovSmirnovTestCdf",  #151 (line in Coconut source)
    "kolmogorovSmirnovTest2",  #152 (line in Coconut source)
    "kolmogorovSmirnovCdfD",  #153 (line in Coconut source)
    "kolmogorovSmirnovD",  #154 (line in Coconut source)
    "kolmogorovSmirnov2D",  #155 (line in Coconut source)
    "kolmogorovSmirnovProbability",  #156 (line in Coconut source)
    "AGreater",  #157 (line in Coconut source)
    "BGreater",  #158 (line in Coconut source)
    "NotSignificant",  #159 (line in Coconut source)
    "PositionTest",  #160 (line in Coconut source)
    "SamplesDiffer",  #161 (line in Coconut source)
    "Significant",  #162 (line in Coconut source)
    "Test",  #163 (line in Coconut source)
    "TestResult",  #164 (line in Coconut source)
    "isSignificant",  #165 (line in Coconut source)
    "significant"]  #166 (line in Coconut source)
