#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x86ab3ecf

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Statistics/Distribution/FDistribution.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Statistics.Distribution.FDistribution (the statistics package): Fisher's F
distribution, of the ratio of two variances.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



import math as _math  #6 (line in Coconut source)

from prelude.base.show import ShowS  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.util import readable_function  #10 (line in Coconut source)
from prelude.Numeric.SpecFunctions import digamma  #11 (line in Coconut source)
from prelude.Numeric.SpecFunctions import incompleteBeta  #11 (line in Coconut source)
from prelude.Numeric.SpecFunctions import invIncompleteBeta  #11 (line in Coconut source)
from prelude.Numeric.SpecFunctions import logBeta  #11 (line in Coconut source)
from prelude.Statistics.Distribution import ContDistr  #17 (line in Coconut source)
from prelude.Statistics.Internal import required  #18 (line in Coconut source)
from prelude.Statistics.Internal import shown  #18 (line in Coconut source)


class FDistribution(_coconut.NamedTuple("FDistribution", [("fDistributionNDF1", 'float'), ("fDistributionNDF2", 'float')]), ContDistr):  #21 (line in Coconut source)
    """
    data FDistribution = F {fDistributionNDF1 :: Double, fDistributionNDF2 :: Double}
    """  #24 (line in Coconut source)

    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('fDistributionNDF1', 'fDistributionNDF2')  #21 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        fDistributionNDF1: float  #21 (line in Coconut source)
        fDistributionNDF2: float  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fDistributionNDF1, fDistributionNDF2,) = _coconut.data_field_getters(2)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #21 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #21 (line in Coconut source)
        __iter_getitem__ = None  #21 (line in Coconut source)

    @_coconut_tco  #26 (line in Coconut source)
    def __cumulative__(self, x: float) -> float:  #26 (line in Coconut source)
        _coconut_where_n_0, _coconut_where_m_0 = self.fDistributionNDF1, self.fDistributionNDF2  #32 (line in Coconut source)

        if x <= 0:  #27 (line in Coconut source)
            return 0.0  #27 (line in Coconut source)
        if x == _math.inf:  #28 (line in Coconut source)
            return 1.0  #28 (line in Coconut source)
        if _coconut_where_n_0 * x < _coconut_where_m_0:  #30 (line in Coconut source)
            return _coconut_tail_call_of(incompleteBeta)(_coconut_where_n_0 / 2, _coconut_where_m_0 / 2, _coconut_where_n_0 * x / (_coconut_where_m_0 + _coconut_where_n_0 * x))  #30 (line in Coconut source)
        return 1 - incompleteBeta(_coconut_where_m_0 / 2, _coconut_where_n_0 / 2, _coconut_where_m_0 / (_coconut_where_m_0 + _coconut_where_n_0 * x))  #30 (line in Coconut source)


    @_coconut_tco  #34 (line in Coconut source)
    def __complCumulative__(self, x: float) -> float:  #34 (line in Coconut source)
        _coconut_where_n_1, _coconut_where_m_1 = self.fDistributionNDF1, self.fDistributionNDF2  #40 (line in Coconut source)

        if x <= 0:  #35 (line in Coconut source)
            return 1.0  #35 (line in Coconut source)
        if x == _math.inf:  #36 (line in Coconut source)
            return 0.0  #36 (line in Coconut source)
        if _coconut_where_n_1 * x < _coconut_where_m_1:  #37 (line in Coconut source)
            return 1 - incompleteBeta(_coconut_where_n_1 / 2, _coconut_where_m_1 / 2, _coconut_where_n_1 * x / (_coconut_where_m_1 + _coconut_where_n_1 * x))  #37 (line in Coconut source)
        return _coconut_tail_call_of(incompleteBeta)(_coconut_where_m_1 / 2, _coconut_where_n_1 / 2, _coconut_where_m_1 / (_coconut_where_m_1 + _coconut_where_n_1 * x))  #37 (line in Coconut source)


    def __logDensity__(self, x: float) -> float:  #42 (line in Coconut source)
        _coconut_where_n_2, _coconut_where_m_2 = self.fDistributionNDF1, self.fDistributionNDF2  #49 (line in Coconut source)

        return (-_math.inf if x <= 0  #43 (line in Coconut source)
            else (  #44 (line in Coconut source)
                0.5 * (_math.log(_coconut_where_m_2) * _coconut_where_m_2 + _math.log(_coconut_where_n_2) * _coconut_where_n_2) - logBeta(0.5 * _coconut_where_n_2, 0.5 * _coconut_where_m_2) +  #45 (line in Coconut source)
                _math.log(x) * (0.5 * _coconut_where_n_2 - 1) - _math.log(_coconut_where_m_2 + _coconut_where_n_2 * x) * 0.5 * (_coconut_where_n_2 + _coconut_where_m_2)))  #46 (line in Coconut source)


    @_coconut_tco  #51 (line in Coconut source)
    def __quantile__(self, p: float) -> float:  #51 (line in Coconut source)
        _coconut_where_n_3, _coconut_where_m_3 = self.fDistributionNDF1, self.fDistributionNDF2  #53 (line in Coconut source)
        _coconut_where_x_0 = invIncompleteBeta(0.5 * _coconut_where_n_3, 0.5 * _coconut_where_m_3, p) if p <= 0.5 else 0.0  #54 (line in Coconut source)

        if p > 0.5:  #52 (line in Coconut source)
            return _coconut_tail_call_of(self.__complQuantile__)(1 - p)  #52 (line in Coconut source)
        return _coconut_where_m_3 * _coconut_where_x_0 / (_coconut_where_n_3 * (1 - _coconut_where_x_0))  #52 (line in Coconut source)


    @_coconut_tco  #56 (line in Coconut source)
    def __complQuantile__(self, p: float) -> float:  #56 (line in Coconut source)
        _coconut_where_n_4, _coconut_where_m_4 = self.fDistributionNDF1, self.fDistributionNDF2  #63 (line in Coconut source)
        _coconut_where_x_1 = invIncompleteBeta(0.5 * _coconut_where_m_4, 0.5 * _coconut_where_n_4, p) if p <= 0.5 else 0.0  #64 (line in Coconut source)

        if p > 0.5:  #58 (line in Coconut source)
            return _coconut_tail_call_of(self.__quantile__)(1 - p)  #57 (line in Coconut source)
        return _coconut_where_m_4 * (1 - _coconut_where_x_1) / (_coconut_where_n_4 * _coconut_where_x_1) if _coconut_where_x_1 > 0 else _math.inf  #61 (line in Coconut source)


    @_coconut_tco  #66 (line in Coconut source)
    def __mean__(self) -> float:  #66 (line in Coconut source)
        return _coconut_tail_call_of(required)(  #66 (line in Coconut source)
            "mean: FDistribution doesn't have one", self.__maybeMean__())  #67 (line in Coconut source)


    @_coconut_tco  #70 (line in Coconut source)
    def __maybeMean__(self) -> Maybe[float]:  #70 (line in Coconut source)
        _coconut_where_m_5 = self.fDistributionNDF2  #72 (line in Coconut source)

        if _coconut_where_m_5 > 2:  #71 (line in Coconut source)
            return _coconut_tail_call_of(Just)(_coconut_where_m_5 / (_coconut_where_m_5 - 2))  #71 (line in Coconut source)
        return nothing  #71 (line in Coconut source)


    @_coconut_tco  #74 (line in Coconut source)
    def __variance__(self) -> float:  #74 (line in Coconut source)
        return _coconut_tail_call_of(required)(  #74 (line in Coconut source)
            "variance: FDistribution doesn't have one", self.__maybeVariance__())  #75 (line in Coconut source)


    @_coconut_tco  #78 (line in Coconut source)
    def __maybeVariance__(self) -> Maybe[float]:  #78 (line in Coconut source)
        _coconut_where_n_5, _coconut_where_m_6 = self.fDistributionNDF1, self.fDistributionNDF2  #83 (line in Coconut source)

        if _coconut_where_m_6 > 4:  #79 (line in Coconut source)
            return _coconut_tail_call_of(Just)(2 * _coconut_where_m_6**2 * (_coconut_where_m_6 + _coconut_where_n_5 - 2) / (_coconut_where_n_5 * (_coconut_where_m_6 - 2)**2 * (_coconut_where_m_6 - 4)))  #79 (line in Coconut source)
        return nothing  #81 (line in Coconut source)


    def __entropy__(self) -> float:  #85 (line in Coconut source)
        _coconut_where_a_0, _coconut_where_b_0 = 0.5 * self.fDistributionNDF1, 0.5 * self.fDistributionNDF2  #92 (line in Coconut source)

        return (_math.log(_coconut_where_b_0 / _coconut_where_a_0)  #86 (line in Coconut source)
            + logBeta(_coconut_where_a_0, _coconut_where_b_0) + (1 -  #87 (line in Coconut source)
            _coconut_where_a_0) * digamma(_coconut_where_a_0) - (1 +  #88 (line in Coconut source)
            _coconut_where_b_0) * digamma(_coconut_where_b_0) +  #89 (line in Coconut source)
            (_coconut_where_a_0 + _coconut_where_b_0) * digamma(_coconut_where_a_0 + _coconut_where_b_0))  #90 (line in Coconut source)


    @_coconut_tco  #94 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #94 (line in Coconut source)
        return _coconut_tail_call_of(shown("fDistributionReal", *self))(d)  #94 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fDistributionNDF1', 'fDistributionNDF2'))  #94 (line in Coconut source)

@_coconut_tco  #97 (line in Coconut source)
def fDistribution(n: int, m: int) -> FDistribution:  #97 (line in Coconut source)
    """
    fDistribution :: Int -> Int -> FDistribution
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(required)(  #101 (line in Coconut source)
        "fDistribution: non-positive number of degrees of freedom", fDistributionE(n, m))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fDistribution)  #97 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def fDistributionE(n: int, m: int) -> Maybe[FDistribution]:  #106 (line in Coconut source)
    """
    fDistributionE :: Int -> Int -> Maybe FDistribution
    """  #109 (line in Coconut source)
    if n > 0 and m > 0:  #110 (line in Coconut source)
        return _coconut_tail_call_of(Just)(FDistribution(float(n), float(m)))  #110 (line in Coconut source)
    return nothing  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fDistributionE)  #106 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def fDistributionReal(n: float, m: float) -> FDistribution:  #113 (line in Coconut source)
    """
    fDistributionReal :: Double -> Double -> FDistribution
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(required)(  #117 (line in Coconut source)
        "fDistribution: non-positive number of degrees of freedom",  #118 (line in Coconut source)
        fDistributionRealE(n, m))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fDistributionReal)  #113 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def fDistributionRealE(n: float, m: float) -> Maybe[FDistribution]:  #123 (line in Coconut source)
    """
    fDistributionRealE :: Double -> Double -> Maybe FDistribution
    """  #126 (line in Coconut source)
    if n > 0 and m > 0:  #127 (line in Coconut source)
        return _coconut_tail_call_of(Just)(FDistribution(float(n), float(m)))  #127 (line in Coconut source)
    return nothing  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fDistributionRealE)  #123 (line in Coconut source)


readable_function(fDistributionReal, 2)  #130 (line in Coconut source)


__all__ = [  #133 (line in Coconut source)
    "FDistribution",  #134 (line in Coconut source)
    "fDistribution",  #135 (line in Coconut source)
    "fDistributionE",  #136 (line in Coconut source)
    "fDistributionReal",  #137 (line in Coconut source)
    "fDistributionRealE"]  #138 (line in Coconut source)
