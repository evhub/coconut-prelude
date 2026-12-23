#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7b07b164

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Statistics/Distribution/Gamma.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Statistics.Distribution.Gamma (the statistics package): the gamma
distribution, of how long it takes until something happens several times.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



import math as _math  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

from prelude.base.show import ShowS  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.util import readable_function  #11 (line in Coconut source)
from prelude.Numeric.SpecFunctions import complIncompleteGamma  #12 (line in Coconut source)
from prelude.Numeric.SpecFunctions import digamma  #12 (line in Coconut source)
from prelude.Numeric.SpecFunctions import incompleteGamma  #12 (line in Coconut source)
from prelude.Numeric.SpecFunctions import invIncompleteGamma  #12 (line in Coconut source)
from prelude.Numeric.SpecFunctions import logGamma  #12 (line in Coconut source)
from prelude.Statistics.Distribution import ContDistr  #13 (line in Coconut source)
from prelude.Statistics.Internal import required  #14 (line in Coconut source)
from prelude.Statistics.Internal import shown  #14 (line in Coconut source)
from prelude.System.Random.MWC.Distributions import gamma as _gamma  #15 (line in Coconut source)


class GammaDistribution(_coconut.typing.NamedTuple("GammaDistribution", [("gdShape", 'float'), ("gdScale", 'float')]), ContDistr):  #18 (line in Coconut source)
    """
    data GammaDistribution = GD {gdShape :: Double, gdScale :: Double}
    """  #21 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('gdShape', 'gdScale')  #18 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #18 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #18 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        gdShape: float  #18 (line in Coconut source)
        gdScale: float  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (gdShape, gdScale,) = _coconut.data_field_getters(2)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)

    @_coconut_tco  #22 (line in Coconut source)
    def __cumulative__(self, x: float) -> float:  #22 (line in Coconut source)
        if x <= 0:  #22 (line in Coconut source)
            return 0.0  #22 (line in Coconut source)
        return _coconut_tail_call_of(incompleteGamma)(self.gdShape, x / self.gdScale)  #22 (line in Coconut source)


    @_coconut_tco  #24 (line in Coconut source)
    def __complCumulative__(self, x: float) -> float:  #24 (line in Coconut source)
        if x <= 0:  #25 (line in Coconut source)
            return 1.0  #25 (line in Coconut source)
        return _coconut_tail_call_of(complIncompleteGamma)(self.gdShape, x / self.gdScale)  #25 (line in Coconut source)


    def __logDensity__(self, x: float) -> float:  #27 (line in Coconut source)
        _coconut_where_k_0, _coconut_where_scale_0 = self.gdShape, self.gdScale  #33 (line in Coconut source)

        return (  #28 (line in Coconut source)
            _math.nan if _coconut_where_scale_0 <= 0  #29 (line in Coconut source)
            else -_math.inf if x <= 0  #30 (line in Coconut source)
            else _math.log(x) * (_coconut_where_k_0 - 1) - x / _coconut_where_scale_0 - logGamma(_coconut_where_k_0) - _math.log(_coconut_where_scale_0) * _coconut_where_k_0)  #31 (line in Coconut source)


    def __quantile__(self, p: float) -> float:  #35 (line in Coconut source)
        return self.gdScale * invIncompleteGamma(self.gdShape, p)  #35 (line in Coconut source)


    def __mean__(self) -> float:  #37 (line in Coconut source)
        return self.gdShape * self.gdScale  #37 (line in Coconut source)


    def __variance__(self) -> float:  #39 (line in Coconut source)
        return self.gdShape * self.gdScale**2  #39 (line in Coconut source)


    @_coconut_tco  #41 (line in Coconut source)
    def __entropy__(self) -> float:  #41 (line in Coconut source)
        return _coconut_tail_call_of(required)("entropy: an improper distribution", self.__maybeEntropy__())  #41 (line in Coconut source)


    @_coconut_tco  #43 (line in Coconut source)
    def __maybeEntropy__(self) -> Maybe[float]:  #43 (line in Coconut source)
        _coconut_where_k_1, _coconut_where_scale_1 = self.gdShape, self.gdScale  #45 (line in Coconut source)

        if _coconut_where_k_1 > 0 and _coconut_where_scale_1 > 0:  #44 (line in Coconut source)
            return _coconut_tail_call_of(Just)(_coconut_where_k_1 + _math.log(_coconut_where_scale_1) + logGamma(_coconut_where_k_1) + (1 - _coconut_where_k_1) * digamma(_coconut_where_k_1))  #44 (line in Coconut source)
        return nothing  #44 (line in Coconut source)


    @_coconut_tco  #47 (line in Coconut source)
    def __genContVar__(self, gen: T.Any) -> T.Any:  #47 (line in Coconut source)
        return _coconut_tail_call_of(_gamma)(self.gdShape, self.gdScale, gen)  #47 (line in Coconut source)


    @_coconut_tco  #49 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #49 (line in Coconut source)
        return _coconut_tail_call_of(shown("improperGammaDistr", *self))(d)  #49 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('gdShape', 'gdScale'))  #49 (line in Coconut source)

@_coconut_tco  #52 (line in Coconut source)
def gammaDistr(k: float, scale: float) -> GammaDistribution:  #52 (line in Coconut source)
    """
    gammaDistr :: Double -> Double -> GammaDistribution
    -- its shape and scale
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(required)(f"gammaDistr: k={k} theta={scale} but must be positive", gammaDistrE(k, scale))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gammaDistr)  #52 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def gammaDistrE(k: float, scale: float) -> Maybe[GammaDistribution]:  #60 (line in Coconut source)
    """
    gammaDistrE :: Double -> Double -> Maybe GammaDistribution
    """  #63 (line in Coconut source)
    if k > 0 and scale > 0:  #64 (line in Coconut source)
        return _coconut_tail_call_of(Just)(GammaDistribution(float(k), float(scale)))  #64 (line in Coconut source)
    return nothing  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gammaDistrE)  #60 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def improperGammaDistr(k: float, scale: float) -> GammaDistribution:  #67 (line in Coconut source)
    """
    improperGammaDistr :: Double -> Double -> GammaDistribution
    -- the parameters can also be 0
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(required)(f"gammaDistr: k={k} theta={scale} but must be non-negative", improperGammaDistrE(k, scale))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(improperGammaDistr)  #67 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def improperGammaDistrE(k: float, scale: float) -> Maybe[GammaDistribution]:  #75 (line in Coconut source)
    """
    improperGammaDistrE :: Double -> Double -> Maybe GammaDistribution
    """  #78 (line in Coconut source)
    if k >= 0 and scale >= 0:  #79 (line in Coconut source)
        return _coconut_tail_call_of(Just)(GammaDistribution(float(k), float(scale)))  #79 (line in Coconut source)
    return nothing  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(improperGammaDistrE)  #75 (line in Coconut source)


readable_function(improperGammaDistr, 2)  #82 (line in Coconut source)


__all__ = [  #85 (line in Coconut source)
    "GammaDistribution",  #86 (line in Coconut source)
    "gammaDistr",  #87 (line in Coconut source)
    "gammaDistrE",  #88 (line in Coconut source)
    "improperGammaDistr",  #89 (line in Coconut source)
    "improperGammaDistrE"]  #90 (line in Coconut source)
