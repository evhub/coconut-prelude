#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb96ca72

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Control/Monad/Bayes/Class.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Bayes.Class: what models are made from.

    @do
    async def sprinkler() -> Measure[bool]:
        rain = await bernoulli(0.3)
        on = await bernoulli(0.1 if rain else 0.4)
        wet = await bernoulli({(True, True): 0.98, (True, False): 0.8, (False, True): 0.9}.get((rain, on), 0))
        await condition(wet)
        return pure(rain)

normal and the others draw from distributions (draw takes any of
Statistics.Distribution's), and factor makes what has happened so far more or
less likely, by a Log, or a number that's turned into one. The modules of
Control.Monad.Bayes find out what such a model means.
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



import math as _math  #18 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #19 (line in Coconut source)

from prelude.base.classes import pure  #21 (line in Coconut source)
from prelude.base.do_notation import do  #22 (line in Coconut source)
from prelude.base.types import Unit  #23 (line in Coconut source)
from prelude.Control.Monad import replicateM  #24 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Choice  #25 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Count  #25 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Draw  #25 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Measure  #25 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Random  #25 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Score  #25 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Distribution  # NOQA (re-exported)  #33 (line in Coconut source)
from prelude.Numeric.Log import product  #34 (line in Coconut source)
from prelude.Numeric.Log import toLog  #34 (line in Coconut source)
from prelude.Numeric.Log import Exp  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Numeric.Log import Log  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Statistics.Distribution import DiscreteDistr  #36 (line in Coconut source)
from prelude.Statistics.Distribution import logDensity  #36 (line in Coconut source)
from prelude.Statistics.Distribution import logProbability  #36 (line in Coconut source)
from prelude.Statistics.Distribution.Beta import betaDistr  #37 (line in Coconut source)
from prelude.Statistics.Distribution.Gamma import gammaDistr  #38 (line in Coconut source)
from prelude.Statistics.Distribution.Geometric import geometric0  #39 (line in Coconut source)
from prelude.Statistics.Distribution.Normal import normalDistr  #40 (line in Coconut source)
from prelude.Statistics.Distribution.Poisson import poisson as _poissonDistr  #41 (line in Coconut source)
from prelude.Statistics.Distribution.Uniform import uniformDistr  #42 (line in Coconut source)
from prelude.Numeric.Histogram import histWeightedValues  #43 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #45 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #45 (line in Coconut source)
if TYPE_CHECKING:  #45 (line in Coconut source)
    Kernel = _coconut.TypeAliasType("Kernel", '_coconut.typing.Callable[[_coconut_typevar_A_0], Measure[_coconut_typevar_B_0]]', type_params=(_coconut_typevar_A_0, _coconut_typevar_B_0,))  # type: _coconut.typing.TypeAlias  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    Kernel = _coconut_type_alias('Kernel', '_coconut.typing.Callable[[_coconut_typevar_A_0], Measure[_coconut_typevar_B_0]]', _coconut.globals(), None, None, (_coconut_typevar_A_0, _coconut_typevar_B_0,))  #45 (line in Coconut source)


#: random :: MonadDistribution m => m Double -- a number between 0 and 1
random: Measure[float] = Measure(Random())  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #48 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def draw(dist: T.Any) -> Measure[T.Any]:  #51 (line in Coconut source)
    """
    draw :: (ContDistr d, MonadDistribution m) => d -> m Double
    -- a number from any of Statistics.Distribution's distributions
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(Measure)((Count if (isinstance)(dist, DiscreteDistr) else Draw)(dist))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw)  #51 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def uniform(low: float, high: float) -> Measure[float]:  #59 (line in Coconut source)
    """
    uniform :: MonadDistribution m => Double -> Double -> m Double
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(draw)(uniformDistr(low, high))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniform)  #59 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def normal(mean: float, deviation: float) -> Measure[float]:  #66 (line in Coconut source)
    """
    normal :: MonadDistribution m => Double -> Double -> m Double
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(draw)(normalDistr(mean, deviation))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normal)  #66 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def gamma(shape: float, scale: float) -> Measure[float]:  #73 (line in Coconut source)
    """
    gamma :: MonadDistribution m => Double -> Double -> m Double
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(draw)(gammaDistr(shape, scale))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gamma)  #73 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def beta(a: float, b: float) -> Measure[float]:  #80 (line in Coconut source)
    """
    beta :: MonadDistribution m => Double -> Double -> m Double
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(draw)(betaDistr(a, b))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(beta)  #80 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def geometric(p: float) -> Measure[int]:  #87 (line in Coconut source)
    """
    geometric :: MonadDistribution m => Double -> m Int
    -- how many times something fails before it works
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(draw)(geometric0(p))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(geometric)  #87 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def poisson(rate: float) -> Measure[int]:  #95 (line in Coconut source)
    """
    poisson :: MonadDistribution m => Double -> m Int
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(draw)(_poissonDistr(rate))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(poisson)  #95 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def discrete(dist: T.Any) -> Measure[int]:  #102 (line in Coconut source)
    """
    discrete :: (DiscreteDistr d, MonadDistribution m) => d -> m Int
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(draw)(dist)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discrete)  #102 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def bernoulli(p: float) -> Measure[bool]:  #109 (line in Coconut source)
    """
    bernoulli :: MonadDistribution m => Double -> m Bool
    -- True with this probability
    """  #113 (line in Coconut source)
    if not 0 <= p <= 1:  #114 (line in Coconut source)
        raise ValueError(f"bernoulli: a probability has to be from 0 to 1, and not {p}")  #115 (line in Coconut source)
    return _coconut_tail_call_of(Measure)(Choice((True, False), (p, 1 - p)))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bernoulli)  #109 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def categorical(ps: _coconut.typing.Sequence[float]) -> Measure[int]:  #119 (line in Coconut source)
    """
    categorical :: (Vector v Double, MonadDistribution m) => v Double -> m Int
    -- the index of one of some weights, which don't have to add up to 1
    """  #123 (line in Coconut source)
    if not ps:  #124 (line in Coconut source)
        raise ValueError("categorical: empty input list")  #125 (line in Coconut source)
    total = _math.fsum(ps)  #126 (line in Coconut source)
    if min(ps) < 0 or not 0 < total < _math.inf:  #127 (line in Coconut source)
        raise ValueError(  #128 (line in Coconut source)
            "categorical: the weights can't be negative, all zero, or infinite")  #129 (line in Coconut source)
    return _coconut_tail_call_of(Measure)(Choice(range(len(ps)), [p / total for p in ps]))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(categorical)  #119 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def logCategorical(ps: _coconut.typing.Sequence[(_coconut.typing.Union[Log, float])]) -> Measure[int]:  #134 (line in Coconut source)
    """
    logCategorical :: (Vector v (Log Double), MonadDistribution m) => v (Log Double) -> m Int
    """  #137 (line in Coconut source)
    lns = [toLog(p).ln for p in ps]  #138 (line in Coconut source)
    most = max(lns, default=0.0)  #139 (line in Coconut source)
    return _coconut_tail_call_of(categorical)([_math.exp(ln - most) for ln in lns])  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logCategorical)  #134 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #143 (line in Coconut source)

@_coconut_tco  #147 (line in Coconut source)
def uniformD(xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> Measure[_coconut_typevar_A_1]:  #143 (line in Coconut source)
    """
    uniformD :: MonadDistribution m => [a] -> m a
    -- one of these, which are all as likely
    """  #147 (line in Coconut source)
    values = tuple(xs)  #148 (line in Coconut source)
    if not values:  #149 (line in Coconut source)
        raise ValueError("uniformD: empty input list")  #150 (line in Coconut source)
    return _coconut_tail_call_of(Measure)(Choice(values, [1 / len(values),] * len(values)))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformD)  #143 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def dirichlet(weights: _coconut.typing.Sequence[float]) -> Measure[T.List[float]]:  #154 (line in Coconut source)
    """
    dirichlet :: (Vector v Double, MonadDistribution m) => v Double -> m (v Double)
    -- numbers that add up to 1
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(_each([gamma(weight, 1) for weight in weights]).__fmap__)(lambda xs: (  #159 (line in Coconut source)
        [x / sum(xs) for x in xs]))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dirichlet)  #154 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #164 (line in Coconut source)

@_coconut_tco  #165 (line in Coconut source)
def _each(ms: _coconut.typing.Sequence[Measure[_coconut_typevar_A_2]], done: T.Any=None) -> Measure[T.List[_coconut_typevar_A_2]]:  #164 (line in Coconut source)
    """The results of several models, one after another."""  #165 (line in Coconut source)
    if ms:  #168 (line in Coconut source)
        return _coconut_tail_call_of(ms[0].__bind__)(lambda x: _each(ms[1:], (x, done)))  #167 (line in Coconut source)
    return _coconut_tail_call_of(pure)([*unfold(ident, done),][::-1])  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each)  #164 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def score(weight: _coconut.typing.Union[Log, float]) -> Measure[Unit]:  #173 (line in Coconut source)
    """
    score :: MonadFactor m => Log Double -> m ()
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(Measure)(Score(toLog(weight)))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(score)  #173 (line in Coconut source)


factor = score  #180 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def condition(b: bool) -> Measure[Unit]:  #183 (line in Coconut source)
    """
    condition :: MonadFactor m => Bool -> m ()
    -- rules out whatever this is False for
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(score)(1 if b else 0)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(condition)  #183 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #191 (line in Coconut source)

@_coconut_tco  #194 (line in Coconut source)
def independent(n: int, m: Measure[_coconut_typevar_A_3]) -> Measure[T.List[_coconut_typevar_A_3]]:  #191 (line in Coconut source)
    """
    independent :: Applicative m => Int -> m a -> m [a]
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(replicateM)(n, m)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(independent)  #191 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def mvNormal(mean: _coconut.typing.Sequence[float], covariance: _coconut.typing.Sequence[_coconut.typing.Sequence[float]]) -> Measure[T.List[float]]:  #198 (line in Coconut source)
    """
    mvNormal :: MonadDistribution m => Vector Double -> Matrix Double -> m (Vector Double)
    -- several numbers that go together, by the rows of a matrix
    """  #202 (line in Coconut source)
    lower = _cholesky(covariance)  #203 (line in Coconut source)
    return _coconut_tail_call_of(replicateM(len(mean), normal(0, 1)).__fmap__)(lambda zs: [  #204 (line in Coconut source)
        m + _math.fsum((x * z for x, z in zip(row, zs))) for m, row in zip(mean, lower)])  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mvNormal)  #198 (line in Coconut source)


def _cholesky(rows: _coconut.typing.Sequence[_coconut.typing.Sequence[float]]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[float]]:  #209 (line in Coconut source)
    """The triangular matrix that a symmetric one is the square of."""  #210 (line in Coconut source)

    def row(done: T.List[T.List[float]], xs: _coconut.typing.Sequence[float]) -> T.List[T.List[float]]:  #212 (line in Coconut source)
        start = reduce(lambda found, other: [  #213 (line in Coconut source)
            *found,  #214 (line in Coconut source)
            (xs[len(found)] - _math.fsum((a * b for a, b in zip(found, other)))) / other[  #215 (line in Coconut source)
                len(found)]]  #216 (line in Coconut source)
            , done, [])  #218 (line in Coconut source)
        return [  #219 (line in Coconut source)
            *done,  #220 (line in Coconut source)
            [*start, _math.sqrt(xs[len(start)] - _math.fsum((x * x for x in start)))]]  #221 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(row, None, lambda: {"T": lambda: T, "float": lambda: float, "_coconut": lambda: _coconut})  #212 (line in Coconut source)


    return reduce(row, rows, [])  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cholesky)  #209 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def normalPdf(mean: float, deviation: float, x: float) -> Log:  #227 (line in Coconut source)
    """
    normalPdf :: Double -> Double -> Double -> Log Double
    -- how likely a number is for a normal distribution
    """  #231 (line in Coconut source)
    return _coconut_tail_call_of(Exp)(logDensity(normalDistr(mean, deviation), x))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalPdf)  #227 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def poissonPdf(rate: float, n: int) -> Log:  #235 (line in Coconut source)
    """
    poissonPdf :: Double -> Integer -> Log Double
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(Exp)(logProbability(_poissonDistr(rate), n))  #239 (line in Coconut source)


# Models with a prior and a likelihood:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(poissonPdf)  #235 (line in Coconut source)


_coconut_typevar_Z_0 = _coconut.typing.TypeVar("_coconut_typevar_Z_0", infer_variance=True)  #245 (line in Coconut source)
_coconut_typevar_O_0 = _coconut.typing.TypeVar("_coconut_typevar_O_0", infer_variance=True)  #245 (line in Coconut source)
if TYPE_CHECKING:  #245 (line in Coconut source)
    class _coconut_data_fields_Bayesian(_coconut.typing.Tuple['Measure[_coconut_typevar_Z_0]', '_coconut.typing.Callable[[_coconut_typevar_Z_0], Measure[_coconut_typevar_O_0]]', '_coconut.typing.Callable[[_coconut_typevar_Z_0, _coconut_typevar_O_0], _coconut.typing.Union[Log, float]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Z_0, _coconut_typevar_O_0]):  #245 (line in Coconut source)
        __match_args__ = ('prior', 'generative', 'likelihood')  #245 (line in Coconut source)
        def __new__(cls,  #245 (line in Coconut source)
            prior: 'Measure[_coconut_typevar_Z_0]',  #246 (line in Coconut source)
            generative: '_coconut.typing.Callable[[_coconut_typevar_Z_0], Measure[_coconut_typevar_O_0]]',  #247 (line in Coconut source)
            likelihood: '_coconut.typing.Callable[[_coconut_typevar_Z_0, _coconut_typevar_O_0], _coconut.typing.Union[Log, float]]'):  #248 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #245 (line in Coconut source)
        @_coconut.property  #245 (line in Coconut source)
        def prior(self) -> 'Measure[_coconut_typevar_Z_0]':  #245 (line in Coconut source)
            raise _coconut.NotImplementedError()  #245 (line in Coconut source)
        @_coconut.property  #245 (line in Coconut source)
        def generative(self) -> '_coconut.typing.Callable[[_coconut_typevar_Z_0], Measure[_coconut_typevar_O_0]]':  #245 (line in Coconut source)
            raise _coconut.NotImplementedError()  #245 (line in Coconut source)
        @_coconut.property  #245 (line in Coconut source)
        def likelihood(self) -> '_coconut.typing.Callable[[_coconut_typevar_Z_0, _coconut_typevar_O_0], _coconut.typing.Union[Log, float]]':  #245 (line in Coconut source)
            raise _coconut.NotImplementedError()  #245 (line in Coconut source)
else:  #245 (line in Coconut source)
    class _coconut_data_fields_Bayesian(_coconut.NamedTuple("Bayesian", [("prior", 'Measure[_coconut_typevar_Z_0]'), ("generative", '_coconut.typing.Callable[[_coconut_typevar_Z_0], Measure[_coconut_typevar_O_0]]'), ("likelihood", '_coconut.typing.Callable[[_coconut_typevar_Z_0, _coconut_typevar_O_0], _coconut.typing.Union[Log, float]]')]), _coconut.typing.Generic[_coconut_typevar_Z_0, _coconut_typevar_O_0]):  #245 (line in Coconut source)
        __slots__ = ()  #245 (line in Coconut source)
class Bayesian(_coconut_data_fields_Bayesian[_coconut_typevar_Z_0, _coconut_typevar_O_0], _coconut.typing.Generic[_coconut_typevar_Z_0, _coconut_typevar_O_0]):  #245 (line in Coconut source)
    """
    data Bayesian m z o = Bayesian
        { prior :: m z, generative :: z -> m o, likelihood :: z -> o -> Log Double }
    -- what's believed before anything is seen, how it makes what's seen, and
    --  how likely that is
    """  #255 (line in Coconut source)


    __slots__ = ()  #245 (line in Coconut source)
    _coconut_is_data = True  #245 (line in Coconut source)
    __match_args__ = ('prior', 'generative', 'likelihood')  #245 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #245 (line in Coconut source)
    def __eq__(self, other):  #245 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #245 (line in Coconut source)
    def __hash__(self):  #245 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #245 (line in Coconut source)
    if not TYPE_CHECKING:  #245 (line in Coconut source)
        prior: Measure[_coconut_typevar_Z_0]  #245 (line in Coconut source)
        generative: _coconut.typing.Callable[[_coconut_typevar_Z_0], Measure[_coconut_typevar_O_0]]  #245 (line in Coconut source)
        likelihood: _coconut.typing.Callable[[_coconut_typevar_Z_0, _coconut_typevar_O_0], _coconut.typing.Union[Log, float]]  #245 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #245 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #245 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #245 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #245 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #245 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prior, generative, likelihood,) = _coconut.data_field_getters(3)  #245 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #245 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prior', 'generative', 'likelihood'))  #245 (line in Coconut source)

_coconut_typevar_Z_1 = _coconut.typing.TypeVar("_coconut_typevar_Z_1", infer_variance=True)  #259 (line in Coconut source)
_coconut_typevar_O_1 = _coconut.typing.TypeVar("_coconut_typevar_O_1", infer_variance=True)  #259 (line in Coconut source)

@do  #258 (line in Coconut source)
async def posterior(model: Bayesian[_coconut_typevar_Z_1, _coconut_typevar_O_1], observations: _coconut.typing.Iterable[_coconut_typevar_O_1]) -> Measure[_coconut_typevar_Z_1]:  #259 (line in Coconut source)
    """
    posterior :: (MonadMeasure m, Foldable f, Functor f) => Bayesian m z o -> f o -> m z
    -- what's believed after seeing these
    """  #263 (line in Coconut source)
    z = await model.prior  #264 (line in Coconut source)
    await factor(product((model.likelihood(z, o) for o in observations)))  #265 (line in Coconut source)
    return pure(z)  #266 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(posterior)  #258 (line in Coconut source)


_coconut_typevar_Z_2 = _coconut.typing.TypeVar("_coconut_typevar_Z_2", infer_variance=True)  #269 (line in Coconut source)
_coconut_typevar_O_2 = _coconut.typing.TypeVar("_coconut_typevar_O_2", infer_variance=True)  #269 (line in Coconut source)

@_coconut_tco  #272 (line in Coconut source)
def priorPredictive(model: Bayesian[_coconut_typevar_Z_2, _coconut_typevar_O_2]) -> Measure[_coconut_typevar_O_2]:  #269 (line in Coconut source)
    """
    priorPredictive :: Monad m => Bayesian m a b -> m b
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(model.prior.__bind__)(model.generative)  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(priorPredictive)  #269 (line in Coconut source)


_coconut_typevar_Z_3 = _coconut.typing.TypeVar("_coconut_typevar_Z_3", infer_variance=True)  #276 (line in Coconut source)
_coconut_typevar_O_3 = _coconut.typing.TypeVar("_coconut_typevar_O_3", infer_variance=True)  #276 (line in Coconut source)

@_coconut_tco  #280 (line in Coconut source)
def posteriorPredictive(model: Bayesian[_coconut_typevar_Z_3, _coconut_typevar_O_3], observations: _coconut.typing.Iterable[_coconut_typevar_O_3]) -> Measure[_coconut_typevar_O_3]:  #276 (line in Coconut source)
    """
    posteriorPredictive :: (MonadMeasure m, Foldable f, Functor f) => Bayesian m a b -> f b -> m b
    -- what else might be seen, after seeing these
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of(posterior(model, observations).__bind__)(model.generative)  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(posteriorPredictive)  #276 (line in Coconut source)


def histogram(n: int, weighted: _coconut.typing.Iterable[(_coconut.typing.Tuple[float, _coconut.typing.Union[Log, float]])]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]:  #284 (line in Coconut source)
    """
    histogram :: Int -> [(Double, Log Double)] -> [(Double, Double)]
    -- the middles of n ranges, and how much of the weight is in each (this is
    --  Haskell's histogramToList of its Histogram)
    """  #289 (line in Coconut source)
    found = [(x, float(w)) for x, w in weighted]  #290 (line in Coconut source)
    xs = [x for x, _ in found]  #291 (line in Coconut source)
    return [  #292 (line in Coconut source)
        ((low + high) / 2, w)  #293 (line in Coconut source)
        for (low, high),  #294 (line in Coconut source)
        w in histWeightedValues(min(xs), max(xs), n, [(w, x) for x, w in found])]  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(histogram)  #284 (line in Coconut source)


__all__ = [  #299 (line in Coconut source)
    "Measure",  #300 (line in Coconut source)
    "Distribution",  #301 (line in Coconut source)
    "Log",  #302 (line in Coconut source)
    "Exp",  #303 (line in Coconut source)
    "Kernel",  #304 (line in Coconut source)
    "random",  #305 (line in Coconut source)
    "draw",  #306 (line in Coconut source)
    "uniform",  #307 (line in Coconut source)
    "normal",  #308 (line in Coconut source)
    "gamma",  #309 (line in Coconut source)
    "beta",  #310 (line in Coconut source)
    "geometric",  #311 (line in Coconut source)
    "poisson",  #312 (line in Coconut source)
    "discrete",  #313 (line in Coconut source)
    "bernoulli",  #314 (line in Coconut source)
    "categorical",  #315 (line in Coconut source)
    "logCategorical",  #316 (line in Coconut source)
    "uniformD",  #317 (line in Coconut source)
    "dirichlet",  #318 (line in Coconut source)
    "score",  #319 (line in Coconut source)
    "factor",  #320 (line in Coconut source)
    "condition",  #321 (line in Coconut source)
    "independent",  #322 (line in Coconut source)
    "mvNormal",  #323 (line in Coconut source)
    "normalPdf",  #324 (line in Coconut source)
    "poissonPdf",  #325 (line in Coconut source)
    "Bayesian",  #326 (line in Coconut source)
    "posterior",  #327 (line in Coconut source)
    "priorPredictive",  #328 (line in Coconut source)
    "posteriorPredictive",  #329 (line in Coconut source)
    "histogram"]  #330 (line in Coconut source)
