#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf2c356a5

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Statistics/Sample/KernelDensity/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Statistics.Sample.KernelDensity (the statistics package): an estimate of the
density of the distribution that a sample is from, by Botev's method, which
doesn't assume that it's nearly normal.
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



import math as _math  #7 (line in Coconut source)

from prelude.base.types import error  #9 (line in Coconut source)
from prelude.Data.Vector import Vector  #10 (line in Coconut source)
from prelude.Numeric.MathFunctions.Constants import m_sqrt_2_pi  #11 (line in Coconut source)
from prelude.Numeric.RootFinding import AbsTol  #12 (line in Coconut source)
from prelude.Numeric.RootFinding import RiddersParam  #12 (line in Coconut source)
from prelude.Numeric.RootFinding import fromRoot  #12 (line in Coconut source)
from prelude.Numeric.RootFinding import ridders  #12 (line in Coconut source)
from prelude.Statistics.Function import minMax  #13 (line in Coconut source)
from prelude.Statistics.Function import nextHighestPowerOfTwo  #13 (line in Coconut source)
from prelude.Statistics.Sample.Histogram import histogram_  #14 (line in Coconut source)
from prelude.Statistics.Transform import dct  #15 (line in Coconut source)
from prelude.Statistics.Transform import idct  #15 (line in Coconut source)


@_coconut_tco  #18 (line in Coconut source)
def kde(points: int, xs: _coconut.typing.Sequence[float]) -> (_coconut.typing.Tuple[Vector[float], Vector[float]]):  #18 (line in Coconut source)
    """
    kde :: (Vector v CD, Vector v Double, Vector v Int) => Int -> v Double -> (v Double, v Double)
    -- some points, whose number is rounded up to a power of two, and the
    --  density at each
    """  #23 (line in Coconut source)
    _coconut_where_low_0, _coconut_where_high_0 = minMax(xs) if xs else (0.0, 0.0)  #25 (line in Coconut source)
    _coconut_where_size_0 = _coconut_where_high_0 - _coconut_where_low_0 if _coconut_where_high_0 > _coconut_where_low_0 else 1.0  #26 (line in Coconut source)


    return _coconut_tail_call_of(kde_)(points, _coconut_where_low_0 - _coconut_where_size_0 / 10, _coconut_where_high_0 + _coconut_where_size_0 / 10, xs)  #24 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(kde)  #18 (line in Coconut source)


@_coconut_tco  #29 (line in Coconut source)
def kde_(  #29 (line in Coconut source)
    points: int,  #30 (line in Coconut source)
    low: float,  #31 (line in Coconut source)
    high: float,  #32 (line in Coconut source)
    xs: _coconut.typing.Sequence[float]) -> (  #33 (line in Coconut source)
    _coconut.typing.Tuple[Vector[float], Vector[float]]):  #34 (line in Coconut source)
    """
    kde_ :: (Vector v CD, Vector v Double, Vector v Int) => Int -> Double -> Double -> v Double -> (v Double, v Double)
    -- between two bounds
    """  #38 (line in Coconut source)
    if not xs:  #39 (line in Coconut source)
        return _coconut_tail_call_of(error)("kde: empty sample")  #40 (line in Coconut source)
    elif points <= 1:  #41 (line in Coconut source)
        return _coconut_tail_call_of(error)("kde: invalid number of points")  #42 (line in Coconut source)
    n = nextHighestPowerOfTwo(points)  #43 (line in Coconut source)
    size = high - low  #44 (line in Coconut source)
    waves = dct([c / len(xs) for c in histogram_(n, low, high, xs)])  #45 (line in Coconut source)
    t = _bandwidth(len(xs), waves)  #46 (line in Coconut source)
    smooth = [a * _math.exp(-0.5 * (k * _math.pi)**2 * t) for k, a in enumerate(waves)]  #47 (line in Coconut source)
    return (  #48 (line in Coconut source)
        tuple((low + size / (n - 1) * i for i in range(n))),  #49 (line in Coconut source)
        tuple((y / (2 * size) for y in idct(smooth))))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kde_)  #29 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def _bandwidth(count_: int, waves: _coconut.typing.Sequence[float]) -> float:  #54 (line in Coconut source)
    """The square of the best width of the Gaussians to smooth it with, as a part of the range."""  #55 (line in Coconut source)
    squares = [(k * k, (a / 2)**2) for k, a in enumerate(waves) if k > 0]  #56 (line in Coconut source)

    def roughness(q: int, t: float) -> float:  #58 (line in Coconut source)
        """The norm of the density's qth derivative, once it's smoothed."""  #59 (line in Coconut source)
        return (  #60 (line in Coconut source)
            2  #61 (line in Coconut source)
            * _math.pi**(2 * q)  #62 (line in Coconut source)
            * sum((i**q * a2 * _math.exp(-i * _math.pi**2 * t) for i, a2 in squares)))  #63 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(roughness, None, lambda: {"int": lambda: int, "float": lambda: float})  #58 (line in Coconut source)


    @_coconut_tco  #66 (line in Coconut source)
    def next_roughness(h: float, s: int) -> float:  #66 (line in Coconut source)
        _coconut_where_c_0 = (1 + 0.5**(s + 0.5)) / 3  #68 (line in Coconut source)
        _coconut_where_k0_0 = _math.prod(range(1, 2 * s, 2)) / m_sqrt_2_pi  #69 (line in Coconut source)

        return _coconut_tail_call_of(roughness)(s, (2 * _coconut_where_c_0 * _coconut_where_k0_0 / count_ / h)**(2 / (3 + 2 * s)))  #67 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_roughness, None, lambda: {"float": lambda: float, "int": lambda: int})  #66 (line in Coconut source)


    def error_at(t: float) -> float:  #71 (line in Coconut source)
        _coconut_where_h_0 = reduce(  #77 (line in Coconut source)
            lambda h1, s: next_roughness(h1, s) if h1 > 0 else 0.0,  #78 (line in Coconut source)
            range(6, 1, -1),  #79 (line in Coconut source)
            roughness(7, t))  #80 (line in Coconut source)

        return (  #72 (line in Coconut source)
            t - (count_ * 2 * _math.sqrt(_math.pi) * _coconut_where_h_0)**(-0.4)  #73 (line in Coconut source)
            if _coconut_where_h_0 > 0  #74 (line in Coconut source)
            else -_math.inf)  #75 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(error_at, None, lambda: {"float": lambda: float})  #71 (line in Coconut source)


    return _coconut_tail_call_of(fromRoot)(  #83 (line in Coconut source)
        0.28 * count_**(-0.4),  #84 (line in Coconut source)
        ridders(RiddersParam(riddersTol=AbsTol(1e-14)), (0, 0.1), error_at))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bandwidth)  #54 (line in Coconut source)


__all__ = [  #89 (line in Coconut source)
    "kde",  #90 (line in Coconut source)
    "kde_"]  #91 (line in Coconut source)
