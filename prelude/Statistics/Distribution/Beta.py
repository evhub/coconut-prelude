#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5c14d952

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Statistics/Distribution/Beta.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Statistics.Distribution.Beta (the statistics package): the beta distribution,
of a number from 0 to 1.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
from prelude.Numeric.SpecFunctions import log1p  #11 (line in Coconut source)
from prelude.Numeric.SpecFunctions import logBeta  #11 (line in Coconut source)
from prelude.Statistics.Distribution import ContDistr  #18 (line in Coconut source)
from prelude.Statistics.Internal import required  #19 (line in Coconut source)
from prelude.Statistics.Internal import shown  #19 (line in Coconut source)


class BetaDistribution(_coconut.NamedTuple("BetaDistribution", [("bdAlpha", 'float'), ("bdBeta", 'float')]), ContDistr):  #22 (line in Coconut source)
    """
    data BetaDistribution = BD {bdAlpha :: Double, bdBeta :: Double}
    """  #25 (line in Coconut source)

    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('bdAlpha', 'bdBeta')  #22 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #22 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #22 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        bdAlpha: float  #22 (line in Coconut source)
        bdBeta: float  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bdAlpha, bdBeta,) = _coconut.data_field_getters(2)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #22 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #22 (line in Coconut source)
        __iter_getitem__ = None  #22 (line in Coconut source)

    @_coconut_tco  #27 (line in Coconut source)
    def __cumulative__(self, x: float) -> float:  #27 (line in Coconut source)
        if x <= 0:  #29 (line in Coconut source)
            return 0.0  #29 (line in Coconut source)
        if x >= 1:  #31 (line in Coconut source)
            return 1.0  #31 (line in Coconut source)
        return _coconut_tail_call_of(incompleteBeta)(self.bdAlpha, self.bdBeta, x)  #32 (line in Coconut source)


    @_coconut_tco  #35 (line in Coconut source)
    def __complCumulative__(self, x: float) -> float:  #35 (line in Coconut source)
        if x <= 0:  #37 (line in Coconut source)
            return 1.0  #37 (line in Coconut source)
        if x >= 1:  #39 (line in Coconut source)
            return 0.0  #39 (line in Coconut source)
        return _coconut_tail_call_of(incompleteBeta)(self.bdBeta, self.bdAlpha, 1 - x)  #40 (line in Coconut source)


    def __logDensity__(self, x: float) -> float:  #43 (line in Coconut source)
        _coconut_where_a_0, _coconut_where_b_0 = self.bdAlpha, self.bdBeta  #50 (line in Coconut source)

        return (_math.nan if _coconut_where_a_0 <= 0 or _coconut_where_b_0 <= 0  #44 (line in Coconut source)
            else (_coconut_where_a_0 - 1) * _math.log(x) + (_coconut_where_b_0 - 1) * log1p(-x) - logBeta(  #45 (line in Coconut source)
            _coconut_where_a_0, _coconut_where_b_0) if 0 < x < 1  #47 (line in Coconut source)
            else -_math.inf)  #48 (line in Coconut source)


    @_coconut_tco  #52 (line in Coconut source)
    def __quantile__(self, p: float) -> float:  #52 (line in Coconut source)
        return _coconut_tail_call_of(invIncompleteBeta)(  #52 (line in Coconut source)
            self.bdAlpha, self.bdBeta, p)  #53 (line in Coconut source)


    def __complQuantile__(self, p: float) -> float:  #56 (line in Coconut source)
        return 1 - invIncompleteBeta(  #56 (line in Coconut source)
            self.bdBeta, self.bdAlpha, p)  #57 (line in Coconut source)


    def __mean__(self) -> float:  #60 (line in Coconut source)
        return self.bdAlpha / (self.bdAlpha + self.bdBeta)  #60 (line in Coconut source)


    def __variance__(self) -> float:  #62 (line in Coconut source)
        _coconut_where_total_0 = self.bdAlpha + self.bdBeta  #64 (line in Coconut source)

        return self.bdAlpha * self.bdBeta / (_coconut_where_total_0 * _coconut_where_total_0 * (_coconut_where_total_0 + 1))  #63 (line in Coconut source)


    def __entropy__(self) -> float:  #66 (line in Coconut source)
        _coconut_where_a_1, _coconut_where_b_1 = self.bdAlpha, self.bdBeta  #72 (line in Coconut source)

        return (logBeta(_coconut_where_a_1, _coconut_where_b_1) -  #67 (line in Coconut source)
            (_coconut_where_a_1 - 1) * digamma(_coconut_where_a_1) -  #68 (line in Coconut source)
            (_coconut_where_b_1 - 1) * digamma(_coconut_where_b_1) +  #69 (line in Coconut source)
            (_coconut_where_a_1 + _coconut_where_b_1 - 2) * digamma(_coconut_where_a_1 + _coconut_where_b_1))  #70 (line in Coconut source)


    @_coconut_tco  #74 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #74 (line in Coconut source)
        return _coconut_tail_call_of(shown("improperBetaDistr", *self))(d)  #74 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bdAlpha', 'bdBeta'))  #74 (line in Coconut source)

@_coconut_tco  #77 (line in Coconut source)
def betaDistr(a: float, b: float) -> BetaDistribution:  #77 (line in Coconut source)
    """
    betaDistr :: Double -> Double -> BetaDistribution
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(required)(  #81 (line in Coconut source)
        f"betaDistr: shape parameters must be positive. Got a = {a} b = {b}",  #82 (line in Coconut source)
        betaDistrE(a, b))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(betaDistr)  #77 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def betaDistrE(a: float, b: float) -> Maybe[BetaDistribution]:  #87 (line in Coconut source)
    """
    betaDistrE :: Double -> Double -> Maybe BetaDistribution
    """  #90 (line in Coconut source)
    if a > 0 and b > 0:  #91 (line in Coconut source)
        return _coconut_tail_call_of(Just)(BetaDistribution(float(a), float(b)))  #91 (line in Coconut source)
    return nothing  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(betaDistrE)  #87 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def improperBetaDistr(a: float, b: float) -> BetaDistribution:  #94 (line in Coconut source)
    """
    improperBetaDistr :: Double -> Double -> BetaDistribution
    -- the parameters can also be 0
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(required)(  #99 (line in Coconut source)
        f"betaDistr: shape parameters must be non-negative. Got a = {a} b = {b}",  #100 (line in Coconut source)
        improperBetaDistrE(a, b))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(improperBetaDistr)  #94 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def improperBetaDistrE(a: float, b: float) -> Maybe[BetaDistribution]:  #105 (line in Coconut source)
    """
    improperBetaDistrE :: Double -> Double -> Maybe BetaDistribution
    """  #108 (line in Coconut source)
    if a >= 0 and b >= 0:  #109 (line in Coconut source)
        return _coconut_tail_call_of(Just)(BetaDistribution(float(a), float(b)))  #109 (line in Coconut source)
    return nothing  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(improperBetaDistrE)  #105 (line in Coconut source)


readable_function(improperBetaDistr, 2)  #112 (line in Coconut source)


__all__ = [  #115 (line in Coconut source)
    "BetaDistribution",  #116 (line in Coconut source)
    "betaDistr",  #117 (line in Coconut source)
    "betaDistrE",  #118 (line in Coconut source)
    "improperBetaDistr",  #119 (line in Coconut source)
    "improperBetaDistrE"]  #120 (line in Coconut source)
