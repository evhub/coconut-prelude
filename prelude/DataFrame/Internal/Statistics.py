#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x697fb74

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/DataFrame/Internal/Statistics.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
DataFrame.Internal.Statistics: the statistics of lists of numbers.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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


import math as _math  #4 (line in Coconut source)
if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
from prelude.base.types import Just  #6 (line in Coconut source)
from prelude.base.types import Maybe  #6 (line in Coconut source)
from prelude.base.types import nothing  #6 (line in Coconut source)
from prelude.DataFrame.Errors import EmptyDataSetException  #7 (line in Coconut source)
from prelude.DataFrame.Errors import WrongQuantileIndexException  #7 (line in Coconut source)
from prelude.DataFrame.Errors import WrongQuantileNumberException  #7 (line in Coconut source)


def _not_empty(name: str, xs: _coconut.typing.Sequence[T.Any]) -> _coconut.typing.Sequence[T.Any]:  #14 (line in Coconut source)
    if not xs:  #15 (line in Coconut source)
        raise EmptyDataSetException(name)  #16 (line in Coconut source)
    return xs  #17 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_empty)  #14 (line in Coconut source)


def mean(xs: _coconut.typing.Sequence[float]) -> float:  #20 (line in Coconut source)
    """
    mean :: Vector Double -> Double
    """  #23 (line in Coconut source)
    return _math.fsum(_not_empty("mean", xs)) / len(xs)  #24 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mean)  #20 (line in Coconut source)


def median(xs: _coconut.typing.Sequence[float]) -> float:  #27 (line in Coconut source)
    """
    median :: Vector Double -> Double
    """  #30 (line in Coconut source)
    ordered, middle = sorted(_not_empty("median", xs)), len(xs) // 2  #31 (line in Coconut source)
    return float(  #32 (line in Coconut source)
        ordered[middle] if len(xs) % 2 else (ordered[middle - 1] + ordered[middle]) / 2)  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(median)  #27 (line in Coconut source)


def variance(xs: _coconut.typing.Sequence[float]) -> float:  #37 (line in Coconut source)
    """
    variance :: Vector Double -> Double
    -- of a sample, and 0 if there are less than two values
    """  #41 (line in Coconut source)
    if len(xs) < 2:  #42 (line in Coconut source)
        return 0.0  #43 (line in Coconut source)
    middle = mean(xs)  #44 (line in Coconut source)
    return _math.fsum(((x - middle)**2 for x in xs)) / (len(xs) - 1)  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(variance)  #37 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def standardDeviation(xs: _coconut.typing.Sequence[float]) -> float:  #48 (line in Coconut source)
    """
    standardDeviation :: Vector Double -> Double
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of(_math.sqrt)(variance(xs))  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(standardDeviation)  #48 (line in Coconut source)


def skewness(xs: _coconut.typing.Sequence[float]) -> float:  #55 (line in Coconut source)
    """
    skewness :: Vector Double -> Double
    -- 0 if there are less than three values
    """  #59 (line in Coconut source)
    if len(xs) < 3:  #60 (line in Coconut source)
        return 0.0  #61 (line in Coconut source)
    middle = mean(xs)  #62 (line in Coconut source)
    m2, m3 = (_math.fsum(((x - middle)**k for x in xs)) for k in (2, 3))  #63 (line in Coconut source)
    return _math.sqrt(len(xs)) * m3 / _math.sqrt(m2**3) if m2 else _math.nan  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skewness)  #55 (line in Coconut source)


def quantiles(indexes: _coconut.typing.Sequence[int], q: int, xs: _coconut.typing.Sequence[float]) -> T.List[float]:  #67 (line in Coconut source)
    """
    quantiles :: Vector Int -> Int -> Vector Double -> Vector Double
    -- between two values, as far from either as their ranks are
    """  #71 (line in Coconut source)
    places = _places("quantiles", indexes, q, xs)  #72 (line in Coconut source)
    ordered = sorted(xs)  #73 (line in Coconut source)
    return [  #74 (line in Coconut source)
        float(ordered[i]) if not rest  #75 (line in Coconut source)
        else (1 - rest) * ordered[i] + rest * ordered[i + 1]  #76 (line in Coconut source)
        for i, rest in places]  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quantiles)  #67 (line in Coconut source)


def _places(name: str, indexes: _coconut.typing.Sequence[int], q: int, xs: _coconut.typing.Sequence[T.Any]) -> T.List[(_coconut.typing.Tuple[int, float])]:  #81 (line in Coconut source)
    _not_empty(name, xs)  #82 (line in Coconut source)
    if q < 2:  #83 (line in Coconut source)
        raise WrongQuantileNumberException(q)  #84 (line in Coconut source)
    if any((not 0 <= i <= q for i in indexes)):  #85 (line in Coconut source)
        raise WrongQuantileIndexException(indexes, q)  #86 (line in Coconut source)
    return [  #87 (line in Coconut source)
        (_math.floor(place), place - _math.floor(place))  #88 (line in Coconut source)
        for place in (i / q * (len(xs) - 1) for i in indexes)]  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_places)  #81 (line in Coconut source)


def percentile(n: int, xs: _coconut.typing.Sequence[float]) -> float:  #93 (line in Coconut source)
    """
    percentile :: Int -> Vector Double -> Double
    """  #96 (line in Coconut source)
    return quantiles([n,], 100, xs)[0]  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(percentile)  #93 (line in Coconut source)


def percentileOrd(n: int, xs: _coconut.typing.Sequence[T.Any]) -> T.Any:  #100 (line in Coconut source)
    """
    percentileOrd :: Ord a => Int -> Vector a -> a
    -- one of the values themselves, of any type that has an order
    """  #104 (line in Coconut source)
    return sorted(xs)[_places("quantiles", [n,], 100, xs)[0][0]]  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(percentileOrd)  #100 (line in Coconut source)


def interQuartileRange(xs: _coconut.typing.Sequence[float]) -> float:  #108 (line in Coconut source)
    """
    interQuartileRange :: Vector Double -> Double
    """  #111 (line in Coconut source)
    low, high = quantiles([1, 3], 4, xs)  #112 (line in Coconut source)
    return high - low  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interQuartileRange)  #108 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def correlation(xs: _coconut.typing.Sequence[float], ys: _coconut.typing.Sequence[float]) -> Maybe[float]:  #116 (line in Coconut source)
    """
    correlation :: Vector Double -> Vector Double -> Maybe Double
    """  #119 (line in Coconut source)
    n = len(xs)  #120 (line in Coconut source)
    if n < 2 or len(ys) != n:  #121 (line in Coconut source)
        return nothing  #122 (line in Coconut source)
    sum_x, sum_y = map(_math.fsum, (xs, ys))  #123 (line in Coconut source)
    product, square_x, square_y = (  #124 (line in Coconut source)
        n * _math.fsum((a * b for a, b in zip(us, vs)))  #125 (line in Coconut source)
        for us, vs in ((xs, ys), (xs, xs), (ys, ys)))  #126 (line in Coconut source)
    scale = _math.sqrt(  #128 (line in Coconut source)
        max(0.0, (square_x - sum_x * sum_x) * (square_y - sum_y * sum_y)))  #129 (line in Coconut source)
    return _coconut_tail_call_of(Just)((product - sum_x * sum_y) / scale if scale else _math.nan)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(correlation)  #116 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def meanSquaredError(target: _coconut.typing.Sequence[float], prediction: _coconut.typing.Sequence[float]) -> Maybe[float]:  #134 (line in Coconut source)
    """
    meanSquaredError :: Vector Double -> Vector Double -> Maybe Double
    """  #137 (line in Coconut source)
    if not target or len(target) != len(prediction):  #139 (line in Coconut source)
        return nothing  #139 (line in Coconut source)
    return _coconut_tail_call_of(Just)(mean([(p - t)**2 for t, p in zip(target, prediction)]))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(meanSquaredError)  #134 (line in Coconut source)


__all__ = [  #144 (line in Coconut source)
    "correlation",  #145 (line in Coconut source)
    "interQuartileRange",  #146 (line in Coconut source)
    "mean",  #147 (line in Coconut source)
    "meanSquaredError",  #148 (line in Coconut source)
    "median",  #149 (line in Coconut source)
    "percentile",  #150 (line in Coconut source)
    "percentileOrd",  #151 (line in Coconut source)
    "quantiles",  #152 (line in Coconut source)
    "skewness",  #153 (line in Coconut source)
    "standardDeviation",  #154 (line in Coconut source)
    "variance"]  #155 (line in Coconut source)
