#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6bbcc1d

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Statistics/Quantile.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Statistics.Quantile (the statistics package): the quantiles of a sample.

    median(medianUnbiased, xs)
    quantile(s, 1, 4, xs)               # the first of four, as R has it

There are several ways to put a quantile between two numbers of a sample,
which a ContParam chooses.
"""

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



import math as _math  #11 (line in Coconut source)
if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.types import error  #14 (line in Coconut source)
from prelude.Data.Vector import Vector  #15 (line in Coconut source)


class ContParam(_coconut.NamedTuple("ContParam", [("alpha", 'float'), ("beta", 'float')])):  #18 (line in Coconut source)
    """
    data ContParam = ContParam Double Double
    """  #21 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('alpha', 'beta')  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        alpha: float  #18 (line in Coconut source)
        beta: float  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (alpha, beta,) = _coconut.data_field_getters(2)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)

    @staticmethod  #22 (line in Coconut source)
    def __def__() -> ContParam:  #23 (line in Coconut source)
        return s  #23 (line in Coconut source)


    #: cadpw, hazen, spss, s, medianUnbiased, normalUnbiased :: ContParam
    #: -- California's Department of Public Works, Hazen's, SPSS's, S's (and R's,
    #: --  and the default), and those that are best if nothing is known about the
    #: --  distribution, or if it's normal

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('alpha', 'beta'))  #23 (line in Coconut source)

cadpw = ContParam(0.0, 1.0)  #30 (line in Coconut source)
hazen = ContParam(0.5, 0.5)  #31 (line in Coconut source)
spss = ContParam(0.0, 0.0)  #32 (line in Coconut source)
s = ContParam(1.0, 1.0)  #33 (line in Coconut source)
medianUnbiased = ContParam(1 / 3, 1 / 3)  #34 (line in Coconut source)
normalUnbiased = ContParam(3 / 8, 3 / 8)  #35 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def _checked(name: str, ks: _coconut.typing.Iterable[int], q: int, xs: _coconut.typing.Sequence[float]) -> T.List[float]:  #38 (line in Coconut source)
    """xs in order."""  #39 (line in Coconut source)
    if q < 2:  #40 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"{name}: At least 2 quantiles is needed")  #41 (line in Coconut source)
    elif any((not 0 <= k <= q for k in ks)):  #42 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"{name}: Wrong quantile number")  #43 (line in Coconut source)
    elif not xs:  #44 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"{name}: Sample is empty")  #45 (line in Coconut source)
    elif any(map(_math.isnan, xs)):  #46 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"{name}: Sample contains NaNs")  #47 (line in Coconut source)
    return sorted(xs)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #38 (line in Coconut source)


def _estimate(p: ContParam, q: int, xs: _coconut.typing.Sequence[float], k: int) -> float:  #51 (line in Coconut source)
    _coconut_where_g_0, _coconut_where_j_0 = _math.modf(p.alpha + k / q * (len(xs) + 1 - p.alpha - p.beta))  #53 (line in Coconut source)
    def _coconut_lambda_0(i: int) -> float:  #54 (line in Coconut source)
        return xs[max(0, min(len(xs) - 1, i))]  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"int": lambda: int, "float": lambda: float})  #54 (line in Coconut source)



    _coconut_where_item_0 = (_coconut_lambda_0)  #54 (line in Coconut source)


    return (1 - _coconut_where_g_0) * _coconut_where_item_0(int(_coconut_where_j_0) - 1) + _coconut_where_g_0 * _coconut_where_item_0(int(_coconut_where_j_0))  #52 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_estimate)  #51 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def weightedAvg(k: int, q: int, xs: _coconut.typing.Sequence[float]) -> float:  #57 (line in Coconut source)
    """
    weightedAvg :: Vector v Double => Int -> Int -> v Double -> Double
    -- quantile s, as many do it
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of(_estimate)(s, q, _checked("weightedAvg", [k,], q, xs), k)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(weightedAvg)  #57 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def quantile(p: ContParam, k: int, q: int, xs: _coconut.typing.Sequence[float]) -> float:  #65 (line in Coconut source)
    """
    quantile :: Vector v Double => ContParam -> Int -> Int -> v Double -> Double
    -- the kth of q
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(_estimate)(p, q, _checked("quantile", [k,], q, xs), k)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quantile)  #65 (line in Coconut source)


continuousBy = quantile  #73 (line in Coconut source)


def quantiles(p: ContParam, ks: T.Any, q: int, xs: _coconut.typing.Sequence[float]) -> T.Any:  #76 (line in Coconut source)
    """
    quantiles :: (Vector v Double, Foldable f, Functor f) => ContParam -> f Int -> Int -> v Double -> f Double
    -- several of them, sorting xs only once
    """  #80 (line in Coconut source)
    return (fmap)(_coconut_partial(_estimate, p, q, _checked("quantiles", ks, q, xs)), ks)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quantiles)  #76 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def quantilesVec(p: ContParam, ks: _coconut.typing.Sequence[int], q: int, xs: _coconut.typing.Sequence[float]) -> Vector[float]:  #84 (line in Coconut source)
    """
    quantilesVec :: (Vector v Double, Vector v Int) => ContParam -> v Int -> Int -> v Double -> v Double
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(quantiles)(p, tuple(ks), q, xs)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quantilesVec)  #84 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def median(p: ContParam, xs: _coconut.typing.Sequence[float]) -> float:  #91 (line in Coconut source)
    """
    median :: Vector v Double => ContParam -> v Double -> Double
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(quantile)(p, 1, 2, xs)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(median)  #91 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def mad(p: ContParam, xs: _coconut.typing.Sequence[float]) -> float:  #98 (line in Coconut source)
    """
    mad :: Vector v Double => ContParam -> v Double -> Double
    -- the median of how far they are from the median
    """  #102 (line in Coconut source)
    _coconut_where_m_0 = median(p, xs)  #104 (line in Coconut source)


    return _coconut_tail_call_of(median)(p, [abs(x - _coconut_where_m_0) for x in xs])  #103 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mad)  #98 (line in Coconut source)


def midspread(p: ContParam, q: int, xs: _coconut.typing.Sequence[float]) -> float:  #107 (line in Coconut source)
    """
    midspread :: Vector v Double => ContParam -> Int -> v Double -> Double
    -- the last quantile minus the first (the interquartile range, if q is 4)
    """  #111 (line in Coconut source)
    _coconut_where_low_0, _coconut_where_high_0 = quantilesVec(p, (1, q - 1), q, xs)  #113 (line in Coconut source)


    return _coconut_where_high_0 - _coconut_where_low_0  #112 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(midspread)  #107 (line in Coconut source)


__all__ = [  #116 (line in Coconut source)
    "ContParam",  #117 (line in Coconut source)
    "cadpw",  #118 (line in Coconut source)
    "hazen",  #119 (line in Coconut source)
    "spss",  #120 (line in Coconut source)
    "s",  #121 (line in Coconut source)
    "medianUnbiased",  #122 (line in Coconut source)
    "normalUnbiased",  #123 (line in Coconut source)
    "weightedAvg",  #124 (line in Coconut source)
    "quantile",  #125 (line in Coconut source)
    "continuousBy",  #126 (line in Coconut source)
    "quantiles",  #127 (line in Coconut source)
    "quantilesVec",  #128 (line in Coconut source)
    "median",  #129 (line in Coconut source)
    "mad",  #130 (line in Coconut source)
    "midspread"]  #131 (line in Coconut source)
