#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb433f278

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Statistics/Distribution/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Statistics.Distribution (the statistics package): what probability
distributions have in common. Each one has a module of its own:

    from prelude.Statistics.Distribution import cumulative, quantile, mean
    from prelude.Statistics.Distribution.Normal import normalDistr

    d = normalDistr(100, 15)
    cumulative(d, 130)              # 0.9772...
    quantile(d, 0.5)                # 100.0
    genContVar(d, gen)              # an action, with a generator from
                                    #  System.Random.Stateful or System.Random.MWC

A new distribution is a class with ContDistr or DiscreteDistr as a base, and
some of their methods.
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



import math as _math  #18 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #19 (line in Coconut source)

from prelude.base.instances import method  #21 (line in Coconut source)
from prelude.base.instances import noInstance  #22 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import error  #23 (line in Coconut source)
from prelude.Statistics.Internal import _total  #24 (line in Coconut source)
from prelude.System.Random.Stateful import uniformDouble01M  #25 (line in Coconut source)


# Every method is defined by others, as in a Haskell class with a minimal
#  definition, so a distribution without any of them would go on forever.


class Distribution():  #32 (line in Coconut source)
    """
    class Distribution d where
        cumulative :: d -> Double -> Double
        complCumulative :: d -> Double -> Double
    -- and the methods of MaybeMean, Mean, MaybeVariance, Variance,
    --  MaybeEntropy, and Entropy, which a distribution needn't define
    """  #39 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)

    def __cumulative__(self, x: float) -> float:  #42 (line in Coconut source)
        return 1 - self.__complCumulative__(x)  #42 (line in Coconut source)


    def __complCumulative__(self, x: float) -> float:  #44 (line in Coconut source)
        return 1 - self.__cumulative__(x)  #44 (line in Coconut source)


    @_coconut_tco  #46 (line in Coconut source)
    def __mean__(self) -> float:  #46 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("mean", self)  #46 (line in Coconut source)


    @_coconut_tco  #48 (line in Coconut source)
    def __maybeMean__(self) -> Maybe[float]:  #48 (line in Coconut source)
        return _coconut_tail_call_of(Just)(self.__mean__())  #48 (line in Coconut source)


    @_coconut_tco  #50 (line in Coconut source)
    def __variance__(self) -> float:  #50 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("variance", self)  #50 (line in Coconut source)


    @_coconut_tco  #52 (line in Coconut source)
    def __maybeVariance__(self) -> Maybe[float]:  #52 (line in Coconut source)
        return _coconut_tail_call_of(Just)(self.__variance__())  #52 (line in Coconut source)


    @_coconut_tco  #54 (line in Coconut source)
    def __entropy__(self) -> float:  #54 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("entropy", self)  #54 (line in Coconut source)


    @_coconut_tco  #56 (line in Coconut source)
    def __maybeEntropy__(self) -> Maybe[float]:  #56 (line in Coconut source)
        return _coconut_tail_call_of(Just)(self.__entropy__())  #56 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #56 (line in Coconut source)

class DiscreteDistr(Distribution):  #59 (line in Coconut source)
    """
    class Distribution d => DiscreteDistr d where
        probability :: d -> Int -> Double
        logProbability :: d -> Int -> Double
    """  #64 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)

    @_coconut_tco  #67 (line in Coconut source)
    def __probability__(self, n: int) -> float:  #67 (line in Coconut source)
        return _coconut_tail_call_of(_exp)(self.__logProbability__(n))  #67 (line in Coconut source)


    @_coconut_tco  #69 (line in Coconut source)
    def __logProbability__(self, n: int) -> float:  #69 (line in Coconut source)
        return _coconut_tail_call_of(_log)(self.__probability__(n))  #69 (line in Coconut source)


    @_coconut_tco  #71 (line in Coconut source)
    def __genDiscreteVar__(self, gen: T.Any) -> T.Any:  #71 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)(  #71 (line in Coconut source)
            "genDiscreteVar", self)  #72 (line in Coconut source)


    def __genContVar__(self, gen: T.Any) -> T.Any:  #75 (line in Coconut source)
        return ((fmap)(float, self.__genDiscreteVar__(gen)))  #76 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #75 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #75 (line in Coconut source)

class ContDistr(Distribution):  #80 (line in Coconut source)
    """
    class Distribution d => ContDistr d where
        density :: d -> Double -> Double
        logDensity :: d -> Double -> Double
        quantile :: d -> Double -> Double
        complQuantile :: d -> Double -> Double
    """  #87 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)

    @_coconut_tco  #90 (line in Coconut source)
    def __density__(self, x: float) -> float:  #90 (line in Coconut source)
        return _coconut_tail_call_of(_exp)(self.__logDensity__(x))  #90 (line in Coconut source)


    @_coconut_tco  #92 (line in Coconut source)
    def __logDensity__(self, x: float) -> float:  #92 (line in Coconut source)
        return _coconut_tail_call_of(_log)(self.__density__(x))  #92 (line in Coconut source)


    @_coconut_tco  #94 (line in Coconut source)
    def __quantile__(self, p: float) -> float:  #94 (line in Coconut source)
        return _coconut_tail_call_of(self.__complQuantile__)(1 - p)  #94 (line in Coconut source)


    @_coconut_tco  #96 (line in Coconut source)
    def __complQuantile__(self, p: float) -> float:  #96 (line in Coconut source)
        return _coconut_tail_call_of(self.__quantile__)(1 - p)  #96 (line in Coconut source)


    @_coconut_tco  #98 (line in Coconut source)
    def __genContVar__(self, gen: T.Any) -> T.Any:  #98 (line in Coconut source)
        return _coconut_tail_call_of(genContinuous)(self, gen)  #98 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #98 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #98 (line in Coconut source)

@_coconut_tco  #101 (line in Coconut source)
def _exp(x: float) -> float:  #101 (line in Coconut source)
    if x < 709:  #101 (line in Coconut source)
        return _coconut_tail_call_of(_math.exp)(x)  #101 (line in Coconut source)
    return _math.inf  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exp)  #101 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def _log(x: float) -> float:  #104 (line in Coconut source)
    if x > 0:  #104 (line in Coconut source)
        return _coconut_tail_call_of(_math.log)(x)  #104 (line in Coconut source)
    return -_math.inf  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_log)  #104 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def cumulative(d: T.Any, x: float) -> float:  #107 (line in Coconut source)
    """
    cumulative :: Distribution d => d -> Double -> Double
    -- the probability of at most x
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(method(d, "__cumulative__"))(x)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cumulative)  #107 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def complCumulative(d: T.Any, x: float) -> float:  #115 (line in Coconut source)
    """
    complCumulative :: Distribution d => d -> Double -> Double
    -- the probability of more than x, which is more precise than 1 - cumulative
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(method(d, "__complCumulative__"))(x)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(complCumulative)  #115 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def probability(d: T.Any, n: int) -> float:  #123 (line in Coconut source)
    """
    probability :: DiscreteDistr d => d -> Int -> Double
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(method(d, "__probability__"))(n)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(probability)  #123 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def logProbability(d: T.Any, n: int) -> float:  #130 (line in Coconut source)
    """
    logProbability :: DiscreteDistr d => d -> Int -> Double
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(method(d, "__logProbability__"))(n)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logProbability)  #130 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def density(d: T.Any, x: float) -> float:  #137 (line in Coconut source)
    """
    density :: ContDistr d => d -> Double -> Double
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(method(d, "__density__"))(x)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(density)  #137 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def logDensity(d: T.Any, x: float) -> float:  #144 (line in Coconut source)
    """
    logDensity :: ContDistr d => d -> Double -> Double
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(method(d, "__logDensity__"))(x)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logDensity)  #144 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def _checked(name: str, p: float) -> float:  #151 (line in Coconut source)
    if 0 <= p <= 1:  #152 (line in Coconut source)
        return p  #152 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"{name}: p must be in [0,1] range. Got: {p}")  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #151 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def quantile(d: T.Any, p: float) -> float:  #155 (line in Coconut source)
    """
    quantile :: ContDistr d => d -> Double -> Double
    -- the x that the probability of at most x is p for
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(method(d, "__quantile__"))(_checked("quantile", p))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quantile)  #155 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def complQuantile(d: T.Any, p: float) -> float:  #163 (line in Coconut source)
    """
    complQuantile :: ContDistr d => d -> Double -> Double
    -- the x that the probability of more than x is p for
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(method(d, "__complQuantile__"))(_checked("complQuantile", p))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(complQuantile)  #163 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def mean(d: T.Any) -> float:  #171 (line in Coconut source)
    """
    mean :: Mean d => d -> Double
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(method(d, "__mean__"))()  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mean)  #171 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def maybeMean(d: T.Any) -> Maybe[float]:  #178 (line in Coconut source)
    """
    maybeMean :: MaybeMean d => d -> Maybe Double
    -- Nothing if it's undefined for these parameters
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(method(d, "__maybeMean__"))()  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeMean)  #178 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def variance(d: T.Any) -> float:  #186 (line in Coconut source)
    """
    variance :: Variance d => d -> Double
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(method(d, "__variance__"))()  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(variance)  #186 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def maybeVariance(d: T.Any) -> Maybe[float]:  #193 (line in Coconut source)
    """
    maybeVariance :: MaybeVariance d => d -> Maybe Double
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(method(d, "__maybeVariance__"))()  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeVariance)  #193 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def stdDev(d: T.Any) -> float:  #200 (line in Coconut source)
    """
    stdDev :: Variance d => d -> Double
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(_math.sqrt)(variance(d))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stdDev)  #200 (line in Coconut source)


def maybeStdDev(d: T.Any) -> Maybe[float]:  #207 (line in Coconut source)
    """
    maybeStdDev :: MaybeVariance d => d -> Maybe Double
    """  #210 (line in Coconut source)
    return (fmap)(_math.sqrt, maybeVariance(d))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeStdDev)  #207 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def entropy(d: T.Any) -> float:  #214 (line in Coconut source)
    """
    entropy :: Entropy d => d -> Double
    -- in nats
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(method(d, "__entropy__"))()  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(entropy)  #214 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def maybeEntropy(d: T.Any) -> Maybe[float]:  #222 (line in Coconut source)
    """
    maybeEntropy :: MaybeEntropy d => d -> Maybe Double
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(method(d, "__maybeEntropy__"))()  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeEntropy)  #222 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #229 (line in Coconut source)

@_coconut_tco  #234 (line in Coconut source)
def fromSample(tp: _coconut.typing.Union[_coconut_typevar_A_0, type[_coconut_typevar_A_0]], xs: _coconut.typing.Sequence[float]) -> Maybe[_coconut_typevar_A_0]:  #229 (line in Coconut source)
    """
    fromSample :: (FromSample d a, Vector v a) => v a -> Maybe d
    -- the distribution of type tp that fits a sample, if there is one, from
    --  the static method __fromSample__
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(method(tp, "__fromSample__"))(xs)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSample)  #229 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def genContVar(d: T.Any, gen: T.Any) -> T.Any:  #238 (line in Coconut source)
    """
    genContVar :: (ContGen d, StatefulGen g m) => d -> g -> m Double
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(method(d, "__genContVar__"))(gen)  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genContVar)  #238 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def genDiscreteVar(d: T.Any, gen: T.Any) -> T.Any:  #245 (line in Coconut source)
    """
    genDiscreteVar :: (DiscreteGen d, StatefulGen g m) => d -> g -> m Int
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of(method(d, "__genDiscreteVar__"))(gen)  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genDiscreteVar)  #245 (line in Coconut source)


def genContinuous(d: T.Any, gen: T.Any) -> T.Any:  #252 (line in Coconut source)
    """
    genContinuous :: (ContDistr d, StatefulGen g m) => d -> g -> m Double
    -- the quantile of a random number, for any continuous distribution
    """  #256 (line in Coconut source)
    return (fmap)(_coconut_partial(quantile, d), uniformDouble01M(gen))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genContinuous)  #252 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def findRoot(d: T.Any, p: float, guess: float, low: float, high: float) -> float:  #260 (line in Coconut source)
    """
    findRoot :: ContDistr d => d -> Double -> Double -> Double -> Double -> Double
    -- the quantile of p, by Newton's method from a guess, between two bounds
    """  #264 (line in Coconut source)
    return _coconut_tail_call_of(_find_root)(d, p, 150, 1.0, guess, low, high)  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findRoot)  #260 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def _find_root(  #268 (line in Coconut source)
    d: T.Any,  #269 (line in Coconut source)
    p: float,  #270 (line in Coconut source)
    steps: int,  #271 (line in Coconut source)
    dx: float,  #272 (line in Coconut source)
    x: float,  #273 (line in Coconut source)
    low: float,  #274 (line in Coconut source)
    high: float  #275 (line in Coconut source)
    ) -> float:  #276 (line in Coconut source)
    while True:  #268 (line in Coconut source)
        if abs(dx) <= 1e-15 or steps == 0:  #277 (line in Coconut source)
            return x  #278 (line in Coconut source)
        err = cumulative(d, x) - p  #279 (line in Coconut source)
        new_low, new_high = (x, high) if err < 0 else (low, x)  #280 (line in Coconut source)
        slope = density(d, x)  #281 (line in Coconut source)
        new_x = x - err / slope if slope != 0 else _math.nan  #282 (line in Coconut source)
        y = new_x if new_low <= new_x <= new_high else (new_low + new_high) / 2  #283 (line in Coconut source)
        try:  #284 (line in Coconut source)
            _coconut_tre_check_0 = _find_root is _coconut_recursive_func_0  #284 (line in Coconut source)
        except _coconut.NameError:  #284 (line in Coconut source)
            _coconut_tre_check_0 = False  #284 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #284 (line in Coconut source)
            (d, p, steps, dx, x, low, high,) = (d, p, steps - 1, y - x, y, new_low, new_high,)  #284 (line in Coconut source)
            continue  #284 (line in Coconut source)
        else:  #284 (line in Coconut source)
            return _coconut_tail_call_of(_find_root)(d, p, steps - 1, y - x, y, new_low, new_high)  #284 (line in Coconut source)
        return None  #268 (line in Coconut source)


_coconut_recursive_func_0 = _find_root  #268 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find_root)  #268 (line in Coconut source)


def sumProbabilities(d: T.Any, low: int, high: int) -> float:  #287 (line in Coconut source)
    """
    sumProbabilities :: DiscreteDistr d => d -> Int -> Int -> Double
    """  #290 (line in Coconut source)
    return min(1.0, _total(map(_coconut_partial(probability, d), range(low, high + 1))))  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sumProbabilities)  #287 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def summedEntropy(d: DiscreteDistr, low: int, high: float) -> float:  #294 (line in Coconut source)
    """
    The entropy of a discrete distribution between two numbers, by adding up
    the terms of all of those it's at all likely to be.
    """  #298 (line in Coconut source)
    _coconut_where_spread_0 = 40 * stdDev(d)  #300 (line in Coconut source)
    _coconut_where_start_0, _coconut_where_end_0 = _math.floor(mean(d) - _coconut_where_spread_0), mean(d) + _coconut_where_spread_0 + 60  #301 (line in Coconut source)
    def _coconut_lambda_0(n: int) -> float:  #303 (line in Coconut source)
        return (lambda p: -p * _math.log(p) if p > 0 else 0.0)(  #303 (line in Coconut source)
                probability(d, n))  #304 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #302 (line in Coconut source)
        lambda: {"int": lambda: int, "float": lambda: float})  #303 (line in Coconut source)



    _coconut_where_term_0 = (_coconut_lambda_0)  #302 (line in Coconut source)


    return _coconut_tail_call_of(_total)(map(_coconut_where_term_0, range(max(low, _coconut_where_start_0), int(min(high, _coconut_where_end_0)) + 1)))  #299 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(summedEntropy)  #294 (line in Coconut source)


__all__ = [  #309 (line in Coconut source)
    "Distribution",  #310 (line in Coconut source)
    "DiscreteDistr",  #311 (line in Coconut source)
    "ContDistr",  #312 (line in Coconut source)
    "cumulative",  #313 (line in Coconut source)
    "complCumulative",  #314 (line in Coconut source)
    "probability",  #315 (line in Coconut source)
    "logProbability",  #316 (line in Coconut source)
    "density",  #317 (line in Coconut source)
    "logDensity",  #318 (line in Coconut source)
    "quantile",  #319 (line in Coconut source)
    "complQuantile",  #320 (line in Coconut source)
    "mean",  #321 (line in Coconut source)
    "maybeMean",  #322 (line in Coconut source)
    "variance",  #323 (line in Coconut source)
    "maybeVariance",  #324 (line in Coconut source)
    "stdDev",  #325 (line in Coconut source)
    "maybeStdDev",  #326 (line in Coconut source)
    "entropy",  #327 (line in Coconut source)
    "maybeEntropy",  #328 (line in Coconut source)
    "fromSample",  #329 (line in Coconut source)
    "genContVar",  #330 (line in Coconut source)
    "genDiscreteVar",  #331 (line in Coconut source)
    "genContinuous",  #332 (line in Coconut source)
    "findRoot",  #333 (line in Coconut source)
    "sumProbabilities",  #334 (line in Coconut source)
    "summedEntropy"]  #335 (line in Coconut source)
