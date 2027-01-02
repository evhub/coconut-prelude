#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd65c4606

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/DataFrame/Operations/Statistics.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
DataFrame.Operations.Statistics: numbers that describe columns.

Unlike the functions of DataFrame.Functions, which make expressions, these give
the numbers themselves.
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


import builtins as _builtins  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)
from prelude.base.show import show  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.DataFrame.Internal import Statistics as _Statistics  #11 (line in Coconut source)
from prelude.DataFrame.Internal.Column import Column  #12 (line in Coconut source)
from prelude.DataFrame.Internal.Column import fromList  #12 (line in Coconut source)
from prelude.DataFrame.Internal.Column import isNumeric  #12 (line in Coconut source)
from prelude.DataFrame.Internal.Column import numElements  #12 (line in Coconut source)
from prelude.DataFrame.Internal.Column import presentValues  #12 (line in Coconut source)
from prelude.DataFrame.Internal.DataFrame import DataFrame  #19 (line in Coconut source)
from prelude.DataFrame.Internal.DataFrame import fromColumns  #19 (line in Coconut source)
from prelude.DataFrame.Internal.DataFrame import insertColumn  #19 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import Col  #24 (line in Coconut source)
from prelude.DataFrame.Internal.Expression import Expr  #24 (line in Coconut source)
from prelude.DataFrame.Internal.Interpreter import interpret  #25 (line in Coconut source)
from prelude.DataFrame.Operations.Core import valueCounts  #26 (line in Coconut source)
from prelude.DataFrame.Operations.Subset import filterJust  #27 (line in Coconut source)


@_coconut_tco  #30 (line in Coconut source)
def _statistic(f: _coconut.typing.Callable[[_coconut.typing.Sequence[float]], T.Any], expr: Expr, df: DataFrame) -> T.Any:  #30 (line in Coconut source)
    return _coconut_tail_call_of(f)(presentValues(interpret(df, expr)))  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_statistic)  #30 (line in Coconut source)


@_coconut_tco  #34 (line in Coconut source)
def mean(expr: Expr, df: DataFrame) -> float:  #34 (line in Coconut source)
    """
    mean, median, standardDeviation, skewness, variance, interQuartileRange
        :: (Columnable a, Real a) => Expr a -> DataFrame -> Double
    -- of the values that aren't missing
    """  #39 (line in Coconut source)
    return _coconut_tail_call_of(_statistic)(_Statistics.mean, expr, df)  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mean)  #34 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def median(expr: Expr, df: DataFrame) -> float:  #43 (line in Coconut source)
    return _coconut_tail_call_of(_statistic)(_Statistics.median, expr, df)  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(median)  #43 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def standardDeviation(expr: Expr, df: DataFrame) -> float:  #47 (line in Coconut source)
    return _coconut_tail_call_of(_statistic)(_Statistics.standardDeviation, expr, df)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(standardDeviation)  #47 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def skewness(expr: Expr, df: DataFrame) -> float:  #51 (line in Coconut source)
    return _coconut_tail_call_of(_statistic)(_Statistics.skewness, expr, df)  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skewness)  #51 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def variance(expr: Expr, df: DataFrame) -> float:  #55 (line in Coconut source)
    return _coconut_tail_call_of(_statistic)(_Statistics.variance, expr, df)  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(variance)  #55 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def interQuartileRange(expr: Expr, df: DataFrame) -> float:  #59 (line in Coconut source)
    return _coconut_tail_call_of(_statistic)(_Statistics.interQuartileRange, expr, df)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interQuartileRange)  #59 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def meanMaybe(expr: Expr, df: DataFrame) -> Maybe[float]:  #63 (line in Coconut source)
    """
    meanMaybe, medianMaybe
        :: (Columnable a, Real a) => Expr (Maybe a) -> DataFrame -> Maybe Double
    -- nothing if all of the values are missing
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(_statistic)(lambda xs: Just(_Statistics.mean(xs)) if xs else nothing, expr, df)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(meanMaybe)  #63 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def medianMaybe(expr: Expr, df: DataFrame) -> Maybe[float]:  #72 (line in Coconut source)
    return _coconut_tail_call_of(_statistic)(lambda xs: Just(_Statistics.median(xs)) if xs else nothing, expr, df)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(medianMaybe)  #72 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def percentile(n: int, expr: Expr, df: DataFrame) -> float:  #76 (line in Coconut source)
    """
    percentile :: (Columnable a, Real a) => Int -> Expr a -> DataFrame -> Double
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(_statistic)(_coconut_partial(_Statistics.percentile, n), expr, df)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(percentile)  #76 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def genericPercentile(n: int, expr: Expr, df: DataFrame) -> T.Any:  #83 (line in Coconut source)
    """
    genericPercentile :: (Columnable a, Ord a) => Int -> Expr a -> DataFrame -> a
    -- one of the values themselves
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(_Statistics.percentileOrd)(n, interpret(df, expr).values)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericPercentile)  #83 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def sum(expr: Expr, df: DataFrame) -> T.Any:  #91 (line in Coconut source)
    """
    sum :: (Columnable a, Num a) => Expr a -> DataFrame -> a
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(_statistic)(_builtins.sum, expr, df)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sum)  #91 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def correlation(a: str, b: str, df: DataFrame) -> Maybe[float]:  #98 (line in Coconut source)
    """
    correlation :: Text -> Text -> DataFrame -> Maybe Double
    -- of two columns, in the rows that have both
    """  #102 (line in Coconut source)
    found = reduce(lambda d, name: filterJust(name, d), [a, b], df)  #103 (line in Coconut source)
    return _coconut_tail_call_of(_Statistics.correlation)(  #104 (line in Coconut source)
        *[presentValues(interpret(found, Col(name))) for name in (a, b)])  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(correlation)  #98 (line in Coconut source)


def applyStatisticTo(f: _coconut.typing.Callable[[Expr], Expr], name: str, df: DataFrame) -> T.Any:  #109 (line in Coconut source)
    """An aggregate of the values that a column has."""  #110 (line in Coconut source)
    return interpret(filterJust(name, df), f(Col(name))).values[0]  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyStatisticTo)  #109 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def frequencies(expr: Expr, df: DataFrame) -> DataFrame:  #114 (line in Coconut source)
    """
    frequencies :: (Columnable a, Ord a) => Expr a -> DataFrame -> DataFrame
    -- a column for each value, with how often it's there
    """  #118 (line in Coconut source)
    counts = valueCounts(expr, df)  #119 (line in Coconut source)
    total = _builtins.sum((n for _, n in counts))  #120 (line in Coconut source)
    return _coconut_tail_call_of(fromColumns)([  #121 (line in Coconut source)
        ("Statistic", fromList(["Count", "Percentage (%)"])), *[(  #122 (line in Coconut source)
                x if (_coconut.isinstance)(x, str) else show(x),  #125 (line in Coconut source)
                fromList([n, _percentage(n / total)], T.Any))  #126 (line in Coconut source)
            for x, n in counts]])  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(frequencies)  #114 (line in Coconut source)


def _percentage(x: float) -> str:  #133 (line in Coconut source)
    return "<0.01%" if x < 0.00005 else f"{x * 100:.2f}%"  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_percentage)  #133 (line in Coconut source)


def summarize(df: DataFrame) -> DataFrame:  #136 (line in Coconut source)
    """
    summarize :: DataFrame -> DataFrame
    -- the usual statistics of every column with numbers
    """  #140 (line in Coconut source)
    return reduce(  #141 (line in Coconut source)
        lambda found, named: insertColumn(named[0], _summary(named[1]), found), [  #142 (line in Coconut source)
            (name, c) for name, c in df.columns.items()  #144 (line in Coconut source)
            if isNumeric(c) and numElements(c)],  #145 (line in Coconut source)
        fromColumns([(  #147 (line in Coconut source)
            "Statistic",  #148 (line in Coconut source)
            fromList([  #149 (line in Coconut source)
                "Count", "Mean", "Minimum", "25%", "Median", "75%", "Max", "StdDev",  #150 (line in Coconut source)
                "IQR", "Skewness"])),]))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(summarize)  #136 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def _summary(column: Column) -> Column:  #157 (line in Coconut source)
    xs = presentValues(column)  #158 (line in Coconut source)
    least, low, middle, high, greatest = _Statistics.quantiles([0, 1, 2, 3, 4], 4, xs)  #159 (line in Coconut source)
    return _coconut_tail_call_of(fromList)([  #160 (line in Coconut source)
        round(float(x), 2) for x in (  #161 (line in Coconut source)
            len(xs),  #162 (line in Coconut source)
            _Statistics.mean(xs),  #163 (line in Coconut source)
            least,  #164 (line in Coconut source)
            low,  #165 (line in Coconut source)
            middle,  #166 (line in Coconut source)
            high,  #167 (line in Coconut source)
            greatest,  #168 (line in Coconut source)
            _Statistics.standardDeviation(xs),  #169 (line in Coconut source)
            high - low,  #170 (line in Coconut source)
            _Statistics.skewness(xs))])  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_summary)  #157 (line in Coconut source)


__all__ = [  #176 (line in Coconut source)
    "applyStatisticTo",  #177 (line in Coconut source)
    "correlation",  #178 (line in Coconut source)
    "frequencies",  #179 (line in Coconut source)
    "genericPercentile",  #180 (line in Coconut source)
    "interQuartileRange",  #181 (line in Coconut source)
    "mean",  #182 (line in Coconut source)
    "meanMaybe",  #183 (line in Coconut source)
    "median",  #184 (line in Coconut source)
    "medianMaybe",  #185 (line in Coconut source)
    "percentile",  #186 (line in Coconut source)
    "skewness",  #187 (line in Coconut source)
    "standardDeviation",  #188 (line in Coconut source)
    "sum",  #189 (line in Coconut source)
    "summarize",  #190 (line in Coconut source)
    "variance"]  #191 (line in Coconut source)
