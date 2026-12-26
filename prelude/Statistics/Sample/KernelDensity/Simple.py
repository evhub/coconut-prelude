#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf35e16ff

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Statistics/Sample/KernelDensity/Simple.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Statistics.Sample.KernelDensity.Simple (the statistics package): simpler
estimates of a density, which are good if it's nearly normal.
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



import math as _math  #6 (line in Coconut source)

from prelude.base.types import error  #8 (line in Coconut source)
from prelude.Data.Vector import Vector  #9 (line in Coconut source)
from prelude.Numeric.MathFunctions.Constants import m_2_sqrt_pi  #10 (line in Coconut source)
from prelude.Numeric.MathFunctions.Constants import m_sqrt_2_pi  #10 (line in Coconut source)
from prelude.Statistics.Function import minMax  #11 (line in Coconut source)
from prelude.Statistics.Sample import stdDev  #12 (line in Coconut source)


class Points(_coconut.NamedTuple("Points", [("fromPoints", 'Vector[float]')])):  #15 (line in Coconut source)
    """
    newtype Points = Points {fromPoints :: Vector Double}
    -- where a density is estimated
    """  #19 (line in Coconut source)


    __slots__ = ()  #15 (line in Coconut source)
    _coconut_is_data = True  #15 (line in Coconut source)
    __match_args__ = ('fromPoints',)  #15 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #15 (line in Coconut source)
    def __eq__(self, other):  #15 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #15 (line in Coconut source)
    def __hash__(self):  #15 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #15 (line in Coconut source)
    if not TYPE_CHECKING:  #15 (line in Coconut source)
        fromPoints: Vector[float]  #15 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #15 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #15 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #15 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #15 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #15 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fromPoints,) = _coconut.data_field_getters(1)  #15 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #15 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fromPoints',))  #15 (line in Coconut source)

if TYPE_CHECKING:  #22 (line in Coconut source)
    Bandwidth = _coconut.TypeAliasType("Bandwidth", 'float')  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    Bandwidth = _coconut_type_alias('Bandwidth', 'float', _coconut.globals())  #22 (line in Coconut source)


#: type Kernel = Double -> Double -> Double -> Double -> Double
#: -- of a scale, a bandwidth, a point to estimate at, and one of the sample
if TYPE_CHECKING:  #26 (line in Coconut source)
    Kernel = _coconut.TypeAliasType("Kernel", '_coconut.typing.Callable[[float, float, float, float], float]')  # type: _coconut.typing.TypeAlias  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    Kernel = _coconut_type_alias('Kernel', '_coconut.typing.Callable[[float, float, float, float], float]', _coconut.globals())  #26 (line in Coconut source)



def epanechnikovBW(n: float) -> float:  #29 (line in Coconut source)
    """
    epanechnikovBW :: Double -> Bandwidth
    """  #32 (line in Coconut source)
    return (80 / (n * m_2_sqrt_pi))**0.2  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(epanechnikovBW)  #29 (line in Coconut source)


def gaussianBW(n: float) -> float:  #36 (line in Coconut source)
    """
    gaussianBW :: Double -> Bandwidth
    """  #39 (line in Coconut source)
    return (4 / (n * 3))**0.2  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gaussianBW)  #36 (line in Coconut source)


def bandwidth(func: _coconut.typing.Callable[[float], float], xs: _coconut.typing.Sequence[float]) -> float:  #43 (line in Coconut source)
    """
    bandwidth :: Vector v Double => (Double -> Bandwidth) -> v Double -> Bandwidth
    """  #46 (line in Coconut source)
    return stdDev(xs) * func(float(len(xs)))  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bandwidth)  #43 (line in Coconut source)


def choosePoints(n: int, h: float, xs: _coconut.typing.Sequence[float]) -> Points:  #50 (line in Coconut source)
    """
    choosePoints :: Vector v Double => Int -> Double -> v Double -> Points
    -- n points, which start h before the least of xs, and end h after the
    --  greatest
    """  #55 (line in Coconut source)
    _coconut_where_low_0, _coconut_where_high_0 = minMax(xs)  #57 (line in Coconut source)
    _coconut_where_step_0 = (_coconut_where_high_0 - _coconut_where_low_0 + 2 * h) / (n - 1)  #58 (line in Coconut source)


    return Points(tuple((_coconut_where_low_0 - h + i * _coconut_where_step_0 for i in range(n))))  #56 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(choosePoints)  #50 (line in Coconut source)


def epanechnikovKernel(f: float, h: float, p: float, v: float) -> float:  #61 (line in Coconut source)
    """
    epanechnikovKernel :: Kernel
    """  #64 (line in Coconut source)
    _coconut_where_u_0 = (v - p) / (h * 0.75)  #66 (line in Coconut source)


    return f * (1 - _coconut_where_u_0 * _coconut_where_u_0) if abs(_coconut_where_u_0) <= 1 else 0.0  #65 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(epanechnikovKernel)  #61 (line in Coconut source)


def gaussianKernel(f: float, h: float, p: float, v: float) -> float:  #69 (line in Coconut source)
    """
    gaussianKernel :: Kernel
    """  #72 (line in Coconut source)
    _coconut_where_u_1 = (v - p) / h  #74 (line in Coconut source)


    return _math.exp(-0.5 * _coconut_where_u_1 * _coconut_where_u_1) * f / m_sqrt_2_pi  #73 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(gaussianKernel)  #69 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def estimatePDF(kernel: Kernel, h: float, xs: _coconut.typing.Sequence[float], points: Points) -> Vector[float]:  #77 (line in Coconut source)
    """
    estimatePDF :: Vector v Double => Kernel -> Bandwidth -> v Double -> Points -> Vector Double
    """  #80 (line in Coconut source)
    _coconut_where_f_0 = 1 / (h * len(xs)) if xs and h else _math.inf  #86 (line in Coconut source)


    if len(xs) > 1:  #83 (line in Coconut source)
        return tuple((sum((kernel(_coconut_where_f_0, h, p, x) for x in xs)) for p in points.fromPoints))  #82 (line in Coconut source)
    return _coconut_tail_call_of(error)("estimatePDF: at least two points required")  #84 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(estimatePDF)  #77 (line in Coconut source)


def simplePDF(  #89 (line in Coconut source)
    func: _coconut.typing.Callable[[float], float],  #90 (line in Coconut source)
    kernel: Kernel,  #91 (line in Coconut source)
    k: float,  #92 (line in Coconut source)
    n: int,  #93 (line in Coconut source)
    xs: _coconut.typing.Sequence[float]) -> (  #94 (line in Coconut source)
    _coconut.typing.Tuple[Points, Vector[float]]):  #95 (line in Coconut source)
    """
    simplePDF :: Vector v Double => (Double -> Double) -> Kernel -> Double -> Int -> v Double -> (Points, Vector Double)
    -- given a bandwidth's function, a kernel, how many bandwidths to go on
    --  for past the sample, and how many points to estimate at
    """  #100 (line in Coconut source)
    _coconut_where_h_0 = bandwidth(func, xs)  #102 (line in Coconut source)
    _coconut_where_points_0 = choosePoints(n, _coconut_where_h_0 * k, xs)  #103 (line in Coconut source)


    return (_coconut_where_points_0, estimatePDF(kernel, _coconut_where_h_0, xs, _coconut_where_points_0))  #101 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(simplePDF)  #89 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def epanechnikovPDF(n: int, xs: _coconut.typing.Sequence[float]) -> (_coconut.typing.Tuple[Points, Vector[float]]):  #106 (line in Coconut source)
    """
    epanechnikovPDF :: Vector v Double => Int -> v Double -> (Points, Vector Double)
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(simplePDF)(epanechnikovBW, epanechnikovKernel, 1, n, xs)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(epanechnikovPDF)  #106 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def gaussianPDF(n: int, xs: _coconut.typing.Sequence[float]) -> (_coconut.typing.Tuple[Points, Vector[float]]):  #113 (line in Coconut source)
    """
    gaussianPDF :: Vector v Double => Int -> v Double -> (Points, Vector Double)
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(simplePDF)(gaussianBW, gaussianKernel, 3, n, xs)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gaussianPDF)  #113 (line in Coconut source)


__all__ = [  #120 (line in Coconut source)
    "Points",  #121 (line in Coconut source)
    "epanechnikovBW",  #122 (line in Coconut source)
    "gaussianBW",  #123 (line in Coconut source)
    "bandwidth",  #124 (line in Coconut source)
    "choosePoints",  #125 (line in Coconut source)
    "epanechnikovKernel",  #126 (line in Coconut source)
    "gaussianKernel",  #127 (line in Coconut source)
    "estimatePDF",  #128 (line in Coconut source)
    "simplePDF",  #129 (line in Coconut source)
    "epanechnikovPDF",  #130 (line in Coconut source)
    "gaussianPDF",  #131 (line in Coconut source)
    "Bandwidth",  #132 (line in Coconut source)
    "Kernel"]  #133 (line in Coconut source)
