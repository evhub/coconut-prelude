#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1b1013d2

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Statistics/Distribution/Lognormal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Statistics.Distribution.Lognormal (the statistics package): the lognormal
distribution, of a number whose logarithm is normal.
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



import math as _math  #6 (line in Coconut source)

from prelude.base.show import ShowS  #8 (line in Coconut source)
from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import error  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.util import readable_function  #10 (line in Coconut source)
from prelude.Data.Either import either  #11 (line in Coconut source)
from prelude.Numeric.MathFunctions.Constants import m_max_log  #12 (line in Coconut source)
from prelude.Numeric.SpecFunctions import expm1  #13 (line in Coconut source)
from prelude.Numeric.SpecFunctions import log1p  #13 (line in Coconut source)
from prelude.Statistics.Distribution.Normal import NormalDistribution  #14 (line in Coconut source)
from prelude.Statistics.Distribution.Normal import normalDistrErr  #14 (line in Coconut source)
from prelude.Statistics.Distribution.Normal import standard  #14 (line in Coconut source)
from prelude.Statistics.Distribution import ContDistr  #19 (line in Coconut source)
from prelude.Statistics.Distribution import complCumulative  #19 (line in Coconut source)
from prelude.Statistics.Distribution import cumulative  #19 (line in Coconut source)
from prelude.Statistics.Distribution import complQuantile  #19 (line in Coconut source)
from prelude.Statistics.Distribution import entropy  #19 (line in Coconut source)
from prelude.Statistics.Distribution import logDensity  #19 (line in Coconut source)
from prelude.Statistics.Distribution import mean  #19 (line in Coconut source)
from prelude.Statistics.Distribution import quantile  #19 (line in Coconut source)
from prelude.Statistics.Distribution import variance  #19 (line in Coconut source)
from prelude.Statistics.Internal import shown  #30 (line in Coconut source)


class LognormalDistribution(_coconut.NamedTuple("LognormalDistribution", [("logarithm", 'NormalDistribution')]), ContDistr):  #33 (line in Coconut source)
    """
    newtype LognormalDistribution = LND NormalDistribution
    """  #36 (line in Coconut source)

    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('logarithm',)  #33 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #33 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #33 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        logarithm: NormalDistribution  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (logarithm,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

    @_coconut_tco  #38 (line in Coconut source)
    def __cumulative__(self, x: float) -> float:  #38 (line in Coconut source)
        if x > 0:  #39 (line in Coconut source)
            return _coconut_tail_call_of(cumulative)(self.logarithm, _math.log(x))  #39 (line in Coconut source)
        return 0.0  #39 (line in Coconut source)


    @_coconut_tco  #42 (line in Coconut source)
    def __complCumulative__(self, x: float) -> float:  #42 (line in Coconut source)
        if x > 0:  #43 (line in Coconut source)
            return _coconut_tail_call_of(complCumulative)(self.logarithm, _math.log(x))  #43 (line in Coconut source)
        return 1.0  #43 (line in Coconut source)


    def __logDensity__(self, x: float) -> float:  #46 (line in Coconut source)
        return logDensity(self.logarithm, _math.log(x)) - _math.log(x) if x > 0 else -_math.inf  #47 (line in Coconut source)


    @_coconut_tco  #49 (line in Coconut source)
    def __quantile__(self, p: float) -> float:  #49 (line in Coconut source)
        if p < 1:  #50 (line in Coconut source)
            return _coconut_tail_call_of(_math.exp)(quantile(self.logarithm, p))  #50 (line in Coconut source)
        return _math.inf  #50 (line in Coconut source)


    @_coconut_tco  #53 (line in Coconut source)
    def __complQuantile__(self, p: float) -> float:  #53 (line in Coconut source)
        if p > 0:  #54 (line in Coconut source)
            return _coconut_tail_call_of(_math.exp)(complQuantile(self.logarithm, p))  #54 (line in Coconut source)
        return _math.inf  #54 (line in Coconut source)


    @_coconut_tco  #57 (line in Coconut source)
    def __mean__(self) -> float:  #57 (line in Coconut source)
        return _coconut_tail_call_of(_math.exp)(  #57 (line in Coconut source)
            mean(self.logarithm) + variance(self.logarithm) / 2)  #58 (line in Coconut source)


    def __variance__(self) -> float:  #61 (line in Coconut source)
        _coconut_where_v_0 = variance(self.logarithm)  #64 (line in Coconut source)

        return expm1(_coconut_where_v_0) * _math.exp(  #61 (line in Coconut source)
            2 * mean(self.logarithm) + _coconut_where_v_0)  #62 (line in Coconut source)


    def __entropy__(self) -> float:  #66 (line in Coconut source)
        return entropy(self.logarithm) + mean(self.logarithm)  #66 (line in Coconut source)


    @staticmethod  #68 (line in Coconut source)
    def __fromSample__(xs: _coconut.typing.Sequence[float]) -> Maybe[LognormalDistribution]:  #69 (line in Coconut source)
        return (  #70 (line in Coconut source)
            nothing if any((x <= 0 for x in xs)) else  #71 (line in Coconut source)
            (fmap)(  #72 (line in Coconut source)
                LognormalDistribution,  #73 (line in Coconut source)
            NormalDistribution.__fromSample__(list(map(_math.log, xs)))))  #72 (line in Coconut source)


    @_coconut_tco  #77 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #77 (line in Coconut source)
        return _coconut_tail_call_of(shown("lognormalDistr", *self.logarithm))(  #77 (line in Coconut source)
            d)  #78 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('logarithm',))  #77 (line in Coconut source)

@_coconut_tco  #82 (line in Coconut source)
def lognormalDistr(mu: float, sigma: float) -> LognormalDistribution:  #82 (line in Coconut source)
    """
    lognormalDistr :: Double -> Double -> LognormalDistribution
    -- the mean and standard deviation of its logarithm
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(either)(error, ident, lognormalDistrErr(mu, sigma))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lognormalDistr)  #82 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def lognormalDistrErr(mu: float, sigma: float) -> Either[str, LognormalDistribution]:  #90 (line in Coconut source)
    """
    lognormalDistrErr :: Double -> Double -> Either String LognormalDistribution
    """  #93 (line in Coconut source)
    _coconut_where_limit_0 = _math.sqrt(max(0.0, m_max_log - 2 * mu))  #99 (line in Coconut source)


    if sigma >= _coconut_where_limit_0:  #96 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"lognormalDistr: sigma must be > 0 && < {_coconut_where_limit_0}. Got {sigma}")  #95 (line in Coconut source)
    return (fmap)(LognormalDistribution, normalDistrErr(mu, sigma))  #97 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lognormalDistrErr)  #90 (line in Coconut source)


def lognormalDistrMeanStddevErr(  #102 (line in Coconut source)
    m: float,  #103 (line in Coconut source)
    s: float  #104 (line in Coconut source)
    ) -> Either[str, LognormalDistribution]:  #105 (line in Coconut source)
    """
    lognormalDistrMeanStddevErr :: Double -> Double -> Either String LognormalDistribution
    -- given its own mean and standard deviation
    """  #109 (line in Coconut source)
    _coconut_where_v_1 = log1p((s / m)**2)  #113 (line in Coconut source)


    return (fmap)(  #110 (line in Coconut source)
        LognormalDistribution,  #111 (line in Coconut source)
        normalDistrErr(_math.log(m) - _coconut_where_v_1 / 2, _math.sqrt(_coconut_where_v_1)))  #110 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lognormalDistrMeanStddevErr)  #102 (line in Coconut source)


readable_function(lognormalDistr, 2)  #116 (line in Coconut source)


#: lognormalStandard :: LognormalDistribution
lognormalStandard = LognormalDistribution(standard)  #120 (line in Coconut source)


__all__ = [  #123 (line in Coconut source)
    "LognormalDistribution",  #124 (line in Coconut source)
    "lognormalDistr",  #125 (line in Coconut source)
    "lognormalDistrErr",  #126 (line in Coconut source)
    "lognormalDistrMeanStddevErr",  #127 (line in Coconut source)
    "lognormalStandard"]  #128 (line in Coconut source)
