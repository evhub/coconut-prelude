#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb1e32530

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/tests/test_bayes.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Control.Monad.Bayes (the monad-bayes package), many of which are its own."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



import math  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

from prelude import pure  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.io import unIO  #10 (line in Coconut source)
import prelude.Control.Monad.Bayes.Enumerator as E  #11 (line in Coconut source)
import prelude.Control.Monad.Bayes.Integrator as I  #12 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import Bayesian  #13 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import Measure  #13 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import bernoulli  #13 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import beta  #13 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import categorical  #13 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import condition  #13 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import dirichlet  #13 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import discrete  #13 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import draw  #13 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import factor  #13 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import gamma  #13 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import geometric  #13 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import histogram  #13 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import independent  #13 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import logCategorical  #13 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import mvNormal  #13 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import normal  #13 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import normalPdf  #13 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import poisson  #13 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import poissonPdf  #13 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import posterior  #13 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import posteriorPredictive  #13 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import priorPredictive  #13 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import random  #13 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import uniform  #13 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import uniformD  #13 (line in Coconut source)
from prelude.Control.Monad.Bayes.Inference.MCMC import MCMCConfig  #18 (line in Coconut source)
from prelude.Control.Monad.Bayes.Inference.MCMC import mcmc  #18 (line in Coconut source)
from prelude.Control.Monad.Bayes.Inference.MCMC import mcmcP  #18 (line in Coconut source)
from prelude.Control.Monad.Bayes.Inference.PMMH import pmmh  #19 (line in Coconut source)
from prelude.Control.Monad.Bayes.Inference.PMMH import pmmhBayesianModel  #19 (line in Coconut source)
from prelude.Control.Monad.Bayes.Inference.RMSMC import rmsmc  #20 (line in Coconut source)
from prelude.Control.Monad.Bayes.Inference.SMC import SMCConfig  #21 (line in Coconut source)
from prelude.Control.Monad.Bayes.Inference.SMC import smc  #21 (line in Coconut source)
from prelude.Control.Monad.Bayes.Inference.SMC import smcPush  #21 (line in Coconut source)
from prelude.Control.Monad.Bayes.Inference.SMC2 import smc2  #22 (line in Coconut source)
from prelude.Control.Monad.Bayes.Population import collapse  #23 (line in Coconut source)
from prelude.Control.Monad.Bayes.Population import evidence  #23 (line in Coconut source)
from prelude.Control.Monad.Bayes.Population import popAvg  #23 (line in Coconut source)
from prelude.Control.Monad.Bayes.Population import pushEvidence  #23 (line in Coconut source)
from prelude.Control.Monad.Bayes.Population import resampleMultinomial  #23 (line in Coconut source)
from prelude.Control.Monad.Bayes.Population import resampleStratified  #23 (line in Coconut source)
from prelude.Control.Monad.Bayes.Population import resampleSystematic  #23 (line in Coconut source)
from prelude.Control.Monad.Bayes.Population import runPopulationT  #23 (line in Coconut source)
from prelude.Control.Monad.Bayes.Population import spawn  #23 (line in Coconut source)
from prelude.Control.Monad.Bayes.Population import systematic  #23 (line in Coconut source)
from prelude.Control.Monad.Bayes.Population import withParticles  #23 (line in Coconut source)
from prelude.Control.Monad.Bayes.Sampler.Strict import sampleIOfixed  #27 (line in Coconut source)
from prelude.Control.Monad.Bayes.Sampler.Strict import sampleMean  #27 (line in Coconut source)
from prelude.Control.Monad.Bayes.Sampler.Strict import sampler  #27 (line in Coconut source)
from prelude.Control.Monad.Bayes.Sampler.Strict import sampleWith  #27 (line in Coconut source)
from prelude.Control.Monad.Bayes.Sequential.Coroutine import advance  #28 (line in Coconut source)
from prelude.Control.Monad.Bayes.Sequential.Coroutine import finish  #28 (line in Coconut source)
from prelude.Control.Monad.Bayes.Sequential.Coroutine import finished  #28 (line in Coconut source)
from prelude.Control.Monad import replicateM  #29 (line in Coconut source)
from prelude.Control.Monad.Bayes.Traced import replay  #30 (line in Coconut source)
from prelude.Control.Monad.Bayes.Traced import Trace  #30 (line in Coconut source)
from prelude.Control.Monad.Bayes.Weighted import applyWeight  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Weighted import extractWeight  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Weighted import runWeightedT  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Weighted import unweighted  #31 (line in Coconut source)
from prelude.Control.Monad.Bayes.Weighted import weightedT  #31 (line in Coconut source)
from prelude.Control.Monad.State import evalStateT  #32 (line in Coconut source)
from prelude.Control.Monad.State import get  #32 (line in Coconut source)
from prelude.Control.Monad.State import put  #32 (line in Coconut source)
from prelude.Numeric.Log import sum as logSum  #33 (line in Coconut source)
from prelude.Numeric.Log import toLog  #33 (line in Coconut source)
from prelude.Pipes import _coconut_op_U3e_U2d_U3e  #34 (line in Coconut source)
import prelude.Pipes.Prelude as P  #35 (line in Coconut source)
from prelude.Statistics.Distribution import cumulative  #36 (line in Coconut source)
from prelude.Statistics.Distribution.Binomial import binomial  #37 (line in Coconut source)
from prelude.Statistics.Distribution.Exponential import exponential  #38 (line in Coconut source)
from prelude.Statistics.Distribution.Normal import normalDistr  #39 (line in Coconut source)
from prelude.System.Random import mkStdGen  #40 (line in Coconut source)
from prelude.System.Random.Stateful import runStateGen  #41 (line in Coconut source)
from prelude.tests.helpers import raised  #42 (line in Coconut source)


@do  #45 (line in Coconut source)
async def hard() -> Measure[bool]:  #46 (line in Coconut source)
    rain = await bernoulli(0.3)  #47 (line in Coconut source)
    on = await bernoulli(0.1 if rain else 0.4)  #48 (line in Coconut source)
    wet = await bernoulli({(True, True): 0.98, (True, False): 0.8, (False, True): 0.9}.get((rain, on), 0.0))  #49 (line in Coconut source)
    await condition(not wet)  #50 (line in Coconut source)
    return pure(rain)  #51 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(hard)  #45 (line in Coconut source)


@do  #54 (line in Coconut source)
async def soft() -> Measure[bool]:  #55 (line in Coconut source)
    rain = await bernoulli(0.3)  #56 (line in Coconut source)
    await factor(0.2 if rain else 1)  #57 (line in Coconut source)
    on = await bernoulli(0.1 if rain else 0.4)  #58 (line in Coconut source)
    await factor(0.1 if on else 1)  #59 (line in Coconut source)
    return pure(rain)  #60 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(soft)  #54 (line in Coconut source)


def agree(xs, ys, tolerance=1e-9):  #63 (line in Coconut source)
    return sorted(xs) == [(x, pytest.approx(p, abs=tolerance)) for x, p in sorted(ys)]  #63 (line in Coconut source)



@_coconut_tco  #66 (line in Coconut source)
def run(m):  #66 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(sampleIOfixed(m))  #66 (line in Coconut source)



def test_enumerator() -> None:  #69 (line in Coconut source)
    @do  #70 (line in Coconut source)
    async def total() -> Measure[int]:  #71 (line in Coconut source)
        x = await uniformD([0, 1])  #72 (line in Coconut source)
        y = await uniformD([2, 1])  #73 (line in Coconut source)
        return pure(x + y)  #74 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(total, None, lambda: {"Measure": lambda: Measure, "int": lambda: int})  #70 (line in Coconut source)


    assert E.enumerator(total()) == [(2, 0.5), (1, 0.25), (3, 0.25)]  #76 (line in Coconut source)
    assert float(E.evidence(categorical([0.5, 0.8]))) == pytest.approx(1)  #77 (line in Coconut source)
    assert agree(E.enumerator(soft()), [(True, 0.3 * 0.2 * 0.91 / 0.5026), (False, 0.7 * 0.64 / 0.5026)], 1e-3)  #78 (line in Coconut source)
# (this one is without 0.2 and 0.1's roundings)
    dry = 0.3 * (0.1 * 0.02 + 0.9 * 0.2)  #80 (line in Coconut source)
    assert agree(E.enumerator(hard()), [(True, dry / (dry + 0.7 * 0.64)), (False, 0.7 * 0.64 / (dry + 0.7 * 0.64))])  #81 (line in Coconut source)
    assert E.expectation((_coconut_complex_partial(_coconut.operator.pow, {1: 2}, 2, ())), categorical([0.5, 0.5]).__fmap__((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))) == pytest.approx(2.5)  #82 (line in Coconut source)
    assert E.mass(hard(), 3) == 0 and [w for _, w in E.explicit(factor(3))] == [pytest.approx(3),]  #83 (line in Coconut source)
    poissons = E.enumerator(poisson(2))  #84 (line in Coconut source)
    assert poissons[0][1] == pytest.approx(2 * math.exp(-2)) and math.fsum((p for _, p in poissons)) == pytest.approx(1)  #85 (line in Coconut source)
    assert E.expectation(ident, geometric(0.25)) == pytest.approx(3)  #86 (line in Coconut source)
    assert E.toEmpirical("abca") == [("a", 0.5), ("b", 0.25), ("c", 0.25)]  #87 (line in Coconut source)
    assert agree(E.toEmpiricalWeighted([(1, 1), (2, 4), (1, 3)]), [(1, 0.5), (2, 0.5)])  #88 (line in Coconut source)
    assert agree(E.normalForm(E.fromList([(1, 0.5), (2, 3), (3, 0), (1, 1)])), [(1, 1.5), (2, 3)])  #89 (line in Coconut source)
    assert agree(E.enumerator(E.enumerateToDistribution(hard())), E.enumerator(hard()))  #90 (line in Coconut source)
    assert len(E.logExplicit(E.removeZeros(hard()))) < len(E.logExplicit(hard()))  #91 (line in Coconut source)
    assert (isinstance)(raised(lambda: E.enumerator(random)), ValueError)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_enumerator)  #69 (line in Coconut source)


def test_integrator() -> None:  #95 (line in Coconut source)
    assert I.expectation(normal(1, 2)) == pytest.approx(1, abs=1e-6) and I.variance(normal(1, 2)) == pytest.approx(  #96 (line in Coconut source)
        4, abs=1e-5)  #97 (line in Coconut source)
    assert I.volume(uniformD([1, 2])) == pytest.approx(1) and I.volume(gamma(2, 3)) == pytest.approx(1)  #99 (line in Coconut source)
    assert I.enumeratorWith([0, 1], I.empirical([0, 1, 1, 1])) == [(0, 0.25), (1, 0.75)]  #100 (line in Coconut source)
    assert agree(I.enumeratorWith([True, False], I.normalize(hard())), E.enumerator(hard()))  #101 (line in Coconut source)
    assert I.cdf(normal(0, 1), 3) == pytest.approx(cumulative(normalDistr(0, 1), 3), abs=1e-3)  #102 (line in Coconut source)
    assert I.probability((1, 1000), normal(1, 10)) == pytest.approx(0.5, abs=5e-3)  #103 (line in Coconut source)
    assert I.expectation(discrete(binomial(10, 0.3))) == pytest.approx(3)  #104 (line in Coconut source)

    @do  #106 (line in Coconut source)
    async def curved() -> Measure[float]:  #107 (line in Coconut source)
        x = await gamma(2, 3)  #108 (line in Coconut source)
        await factor(normalPdf(0, 1, x))  #109 (line in Coconut source)
        return pure(x)  #110 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(curved, None, lambda: {"Measure": lambda: Measure, "float": lambda: float})  #106 (line in Coconut source)


    assert I.volume(I.normalize(curved())) == pytest.approx(1)  #112 (line in Coconut source)
# the integral of x^2 exp(-x/3 - x^2/2), over that of x exp(-x/3 - x^2/2)
    assert I.expectation(I.normalize(curved())) == pytest.approx(1.11981, abs=1e-3)  #114 (line in Coconut source)
    mgf = I.momentGeneratingFunction(normal(1, 2), 0.5)  #115 (line in Coconut source)
    assert mgf == pytest.approx(math.exp(0.5 + 4 * 0.25 / 2), rel=1e-5)  #116 (line in Coconut source)
    assert I.cumulantGeneratingFunction(normal(1, 2), 0.5) == pytest.approx(1, abs=1e-5)  #117 (line in Coconut source)
    bins = I.histogram(4, 1, uniform(0, 1))  #118 (line in Coconut source)
    assert [low for low, _ in bins] == [-1, 0, 1, 2] and [p for _, p in bins] == pytest.approx([0, 1, 0, 0], abs=5e-3)  #119 (line in Coconut source)
    assert [y for _, y in I.plotCdf(4, 0.5, 0, uniform(0, 1))] == pytest.approx([0, 0, 0.5, 1], abs=5e-3)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_integrator)  #95 (line in Coconut source)


def test_sampler() -> None:  #123 (line in Coconut source)
    xs = run(replicateM(20000, normal(2, 4)))  #124 (line in Coconut source)
    mean = math.fsum(xs) / len(xs)  #125 (line in Coconut source)
    assert mean == pytest.approx(2, abs=0.1) and math.fsum(((x - mean)**2 for x in xs)) / len(xs) == pytest.approx(  #126 (line in Coconut source)
        16, abs=0.6)  #127 (line in Coconut source)
    assert xs == run(replicateM(20000, normal(2, 4))) and xs[:5] != unIO(sampler(replicateM(5, normal(2, 4))))  #129 (line in Coconut source)
    def average(m, n=2000):  #130 (line in Coconut source)
        return math.fsum(run(replicateM(n, m))) / n  #130 (line in Coconut source)

    assert average(gamma(2, 3)) == pytest.approx(6, abs=0.5) and average(beta(2, 6)) == pytest.approx(0.25, abs=0.02)  #131 (line in Coconut source)
    assert average(poisson(3)) == pytest.approx(3, abs=0.2) and average(geometric(0.5)) == pytest.approx(1, abs=0.15)  #132 (line in Coconut source)
    assert average(bernoulli(0.2)) == pytest.approx(0.2, abs=0.03) and average(uniform(2, 4)) == pytest.approx(  #133 (line in Coconut source)
        3, abs=0.05)  #134 (line in Coconut source)
    assert average(draw(exponential(4))) == pytest.approx(0.25, abs=0.02)  #136 (line in Coconut source)
    assert average(logCategorical([toLog(1), toLog(3)])) == pytest.approx(0.75, abs=0.03)  #137 (line in Coconut source)
    ps = run(dirichlet([1, 2, 3]))  #138 (line in Coconut source)
    assert len(ps) == 3 and math.fsum(ps) == pytest.approx(1)  #139 (line in Coconut source)
    x, _ = runStateGen(mkStdGen(3), lambda g: sampleWith(independent(3, random), g))  #140 (line in Coconut source)
    y, _ = runStateGen(mkStdGen(3), lambda g: sampleWith(independent(3, random), g))  #141 (line in Coconut source)
    assert x == y and len({*x}) == 3  #142 (line in Coconut source)
    assert "runWeightedT" in str(raised(lambda: run(hard())))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sampler)  #123 (line in Coconut source)


def test_multivariate() -> None:  #146 (line in Coconut source)
    pairs = run(replicateM(5000, mvNormal([1, 0], [[2, 1], [1, 2]])))  #147 (line in Coconut source)
    n = len(pairs)  #148 (line in Coconut source)
    x, y = math.fsum((a for a, _ in pairs)) / n, math.fsum((b for _, b in pairs)) / n  #149 (line in Coconut source)
    assert (x, y) == (pytest.approx(1, abs=0.1), pytest.approx(0, abs=0.1))  #150 (line in Coconut source)
    assert math.fsum(((a - x) * (b - y) for a, b in pairs)) / n == pytest.approx(1, abs=0.15)  #151 (line in Coconut source)
    assert math.fsum(((b - y)**2 for _, b in pairs)) / n == pytest.approx(2, abs=0.2)  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_multivariate)  #146 (line in Coconut source)


def test_weighted() -> None:  #155 (line in Coconut source)
    @do  #156 (line in Coconut source)
    async def model() -> Measure[(_coconut.typing.Tuple[int, float])]:  #157 (line in Coconut source)
        n = await uniformD([0, 1, 2])  #158 (line in Coconut source)
        await factor(1 if n == 0 else 0.5)  #159 (line in Coconut source)
        x = await (pure(1) if n == 0 else normal(0, 1))  #160 (line in Coconut source)
        await factor(x * x if n == 2 else 1)  #161 (line in Coconut source)
        return pure((n, x))  #162 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(model, None, lambda: {"Measure": lambda: Measure, "_coconut": lambda: _coconut, "int": lambda: int, "float": lambda: float})  #156 (line in Coconut source)


    for_each = run(replicateM(50, runWeightedT(model())))  #164 (line in Coconut source)
    expected = {0: lambda x: 1, 1: lambda x: 0.5, 2: lambda x: 0.5 * x * x}  #165 (line in Coconut source)
    assert (  #166 (line in Coconut source)
        all((float(w) == pytest.approx(expected[n](x)) for (n, x), w in for_each))  #167 (line in Coconut source)
        and {n for (n, _), _ in for_each} == {0, 1, 2})  #168 (line in Coconut source)
    assert agree(E.enumerator(unweighted(hard())), [(True, 0.3), (False, 0.7)])  #170 (line in Coconut source)
    assert agree(E.enumerator(applyWeight(hard())), E.enumerator(hard()))  #171 (line in Coconut source)
    assert agree(E.enumerator(weightedT(runWeightedT(hard()))), E.enumerator(hard()))  #172 (line in Coconut source)
    assert E.expectation(float, extractWeight(hard())) == pytest.approx(float(E.evidence(hard())))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_weighted)  #155 (line in Coconut source)


def test_population() -> None:  #176 (line in Coconut source)
    exact = E.enumerator(soft())  #177 (line in Coconut source)
    assert len(run(runPopulationT(withParticles(5, soft())))) == 5  #178 (line in Coconut source)
    assert len(run(runPopulationT(spawn(5).__bind__(lambda _: soft()).__bind__(lambda _: spawn(3))))) == 15  #179 (line in Coconut source)
    assert agree(E.enumerator(collapse(soft())), exact) and agree(  #180 (line in Coconut source)
        E.enumerator(collapse(withParticles(2, soft()))), exact)  #181 (line in Coconut source)
    for_each = [E.enumerator(collapse(f(withParticles(2, soft())))) for f in (resampleMultinomial, pushEvidence)]  #183 (line in Coconut source)
    assert all((agree(found, exact) for found in for_each))  #184 (line in Coconut source)
    value = lambda x: 10 if x else 4  #185 (line in Coconut source)
    assert E.expectation(value, soft()) == pytest.approx(E.expectation(ident, popAvg(value, pushEvidence(soft()))))  #186 (line in Coconut source)
    assert E.expectation(float, evidence(withParticles(2, soft()))) == pytest.approx(float(E.evidence(soft())))  #187 (line in Coconut source)
    assert systematic(0.5, [0.25, 0.25, 0.5]) == [0, 2, 2] and systematic(0.1, [0, 0.5, 0.5]) == [1, 1, 2]  #188 (line in Coconut source)

# the others keep the mean too
    @_coconut_tco  #191 (line in Coconut source)
    def mean_of(f):  #191 (line in Coconut source)
        return _coconut_tail_call_of(run)(replicateM(200, popAvg(ident, f(withParticles(20, weighed())))))  #191 (line in Coconut source)


    @do  #193 (line in Coconut source)
    async def weighed() -> Measure[float]:  #194 (line in Coconut source)
        x = await random  #195 (line in Coconut source)
        await factor(x)  #196 (line in Coconut source)
        return pure(x)  #197 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(weighed, None, lambda: {"Measure": lambda: Measure, "float": lambda: float})  #193 (line in Coconut source)


    means = [math.fsum(mean_of(f)) / 200 for f in (resampleMultinomial, resampleStratified, resampleSystematic)]  #199 (line in Coconut source)
    assert means == pytest.approx([1 / 3,] * 3, abs=0.02)  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_population)  #176 (line in Coconut source)


def test_sequential() -> None:  #203 (line in Coconut source)
    @do  #204 (line in Coconut source)
    async def two() -> Measure[int]:  #205 (line in Coconut source)
        x = await uniformD([0, 1])  #206 (line in Coconut source)
        await factor(x)  #207 (line in Coconut source)
        y = await uniformD([0, 1])  #208 (line in Coconut source)
        await factor(y)  #209 (line in Coconut source)
        return pure(x + y)  #210 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(two, None, lambda: {"Measure": lambda: Measure, "int": lambda: int})  #204 (line in Coconut source)


    def after(n, m):  #212 (line in Coconut source)
        return reduce(lambda so_far, _: advance(so_far), range(n), m)  #212 (line in Coconut source)


    assert E.mass(finished(two()), False) == 1 and E.mass(finished(after(1, two())), False) == 1  #214 (line in Coconut source)
    assert E.mass(finished(after(2, two())), True) == 1  #215 (line in Coconut source)
    assert agree(E.enumerator(finish(soft())), E.enumerator(soft()))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sequential)  #203 (line in Coconut source)


def close(expected, particles, tolerance=0.03):  #219 (line in Coconut source)
    return sampleMean(particles) == pytest.approx(expected, abs=tolerance)  #219 (line in Coconut source)



def test_smc() -> None:  #222 (line in Coconut source)
    config = SMCConfig(resampleMultinomial, numSteps=2, numParticles=2)  #223 (line in Coconut source)
    assert agree(E.enumerator(collapse(smc(config, soft()))), E.enumerator(soft()))  #224 (line in Coconut source)
    assert agree(E.enumerator(collapse(smcPush(config, soft()))), E.enumerator(soft()))  #225 (line in Coconut source)
    for_each = [  #226 (line in Coconut source)
        run(runPopulationT(smc(SMCConfig(f, numSteps=2, numParticles=7), soft())))  #227 (line in Coconut source)
        for f in (resampleMultinomial, resampleStratified, resampleSystematic)]  #228 (line in Coconut source)
    assert [len(found) for found in for_each] == [7,] * 3  #230 (line in Coconut source)
    assert close(0.5, run(runPopulationT(smc(SMCConfig(numSteps=0, numParticles=2000), random))))  #231 (line in Coconut source)
    assert close(0.5, run(runPopulationT(rmsmc(MCMCConfig(), SMCConfig(numSteps=0, numParticles=2000), random))))  #232 (line in Coconut source)


# A hidden Markov model:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_smc)  #222 (line in Coconut source)


observed = [0.9, 0.8, 0.7, 0, -0.025, -5, -2, -0.1]  #237 (line in Coconut source)
_changes = ([0.1, 0.4, 0.5], [0.2, 0.6, 0.2], [0.15, 0.7, 0.15])  #238 (line in Coconut source)


def hmm(ys) -> Measure[int]:  #241 (line in Coconut source)
    """The last state after these observations."""  #242 (line in Coconut source)

    @do  #244 (line in Coconut source)
    async def expand(state: Measure[int], y: float) -> Measure[int]:  #245 (line in Coconut source)
        x = await state  #246 (line in Coconut source)
        new = await categorical(_changes[x])  #247 (line in Coconut source)
        await factor(normalPdf((-1, 1, 0)[new], 1, y))  #248 (line in Coconut source)
        return pure(new)  #249 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(expand, None, lambda: {"Measure": lambda: Measure, "int": lambda: int, "float": lambda: float})  #244 (line in Coconut source)


    return reduce(expand, ys, uniformD([0, 1, 2]))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hmm)  #241 (line in Coconut source)


def test_filtering() -> None:  #254 (line in Coconut source)
    exact = E.expectation(ident, hmm(observed))  #255 (line in Coconut source)
    particles = run(  #256 (line in Coconut source)
        runPopulationT(smc(SMCConfig(resampleSystematic, numSteps=len(observed), numParticles=600), hmm(observed))))  #257 (line in Coconut source)
    assert close(exact, particles, 0.12)  #259 (line in Coconut source)
    moved = run(runPopulationT(rmsmc(  #260 (line in Coconut source)
        MCMCConfig(numMCMCSteps=1), SMCConfig(resampleSystematic, numSteps=4, numParticles=100), hmm(observed[:4]))))  #261 (line in Coconut source)
    assert close(E.expectation(ident, hmm(observed[:4])), moved, 0.25)  #263 (line in Coconut source)
    total = logSum((w for _, w in particles))  #264 (line in Coconut source)
    assert total.ln == pytest.approx(E.evidence(hmm(observed)).ln, abs=0.3)  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_filtering)  #254 (line in Coconut source)


def test_mcmc() -> None:  #268 (line in Coconut source)
    xs = run(mcmc(MCMCConfig(numMCMCSteps=6000, numBurnIn=1000), hard()))  #269 (line in Coconut source)
    assert len(xs) == 5001 and sum(xs) / len(xs) == pytest.approx(E.mass(hard(), True), abs=0.04)  #270 (line in Coconut source)

    model = Bayesian(normal(1, 10), lambda z: normal(z, 1), lambda z, x: normalPdf(z, 1, x))  #272 (line in Coconut source)
    data_ = [2.0, 3.0, 2.5, 1.5]  #273 (line in Coconut source)
    after = 1 / (1 / 100 + 4), (1 / 100 + sum(data_)) / (1 / 100 + 4)  #274 (line in Coconut source)
    ys = run(mcmc(MCMCConfig(numMCMCSteps=8000, numBurnIn=2000), posterior(model, data_)))  #275 (line in Coconut source)
    assert sum(ys) / len(ys) == pytest.approx(after[1], abs=0.15)  #276 (line in Coconut source)
    assert I.expectation(I.normalize(posterior(model, data_))) == pytest.approx(after[1], abs=1e-3)  #277 (line in Coconut source)
    assert I.expectation(priorPredictive(model)) == pytest.approx(1, abs=1e-4)  #278 (line in Coconut source)
    assert I.expectation(I.normalize(posteriorPredictive(model, data_))) == pytest.approx(after[1], abs=1e-3)  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mcmc)  #268 (line in Coconut source)


def test_traces() -> None:  #282 (line in Coconut source)
    t = run(replay([0.1, 0.9], hard()))  #283 (line in Coconut source)
    assert t.variables[:2] == (0.1, 0.9) and len(t.variables) == 3 and t.output is True  #284 (line in Coconut source)
    assert t.__bind__(lambda x: Trace((0.5,), x, toLog(0.5))).variables == (*t.variables, 0.5)  #285 (line in Coconut source)
# it's one of the values that are possible, once there has been one
    walked = unIO(  #287 (line in Coconut source)
        sampleIOfixed(  #288 (line in Coconut source)
            mcmc(MCMCConfig(numMCMCSteps=200), uniformD(range(10)).__bind__(lambda x: condition(x > 7).__fmap__(lambda _: x)))))  #289 (line in Coconut source)
    assert {*walked[:100]} <= {8, 9}  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_traces)  #282 (line in Coconut source)


def test_streaming() -> None:  #295 (line in Coconut source)
    steps = mcmcP(MCMCConfig(numBurnIn=10), hard())  #296 (line in Coconut source)
    found = run(P.toListM((_coconut_op_U3e_U2d_U3e)(steps, P.take(500))))  #297 (line in Coconut source)
    assert (  #298 (line in Coconut source)
        len(found) == 500  #299 (line in Coconut source)
        and {r.success for r in found} == {True, False}  #300 (line in Coconut source)
        and all((r.trace.probDensity == 1 for r in found)))  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_streaming)  #295 (line in Coconut source)


def test_nested() -> None:  #305 (line in Coconut source)
    quick = MCMCConfig(numMCMCSteps=150), SMCConfig(numSteps=0, numParticles=10)  #306 (line in Coconut source)
    results = run(pmmh(*quick, random, _coconut_complex_partial(normal, {1: 1}, 2, ())))  #307 (line in Coconut source)
    assert len(results) == 151 and close(0.5, [p for step in results for p in step], 0.1)  #308 (line in Coconut source)

# what's known about where a walk goes, from where it has been
    @do  #311 (line in Coconut source)
    async def step_from(speed: float, at: float, ys: T.Any) -> Measure[float]:  #312 (line in Coconut source)
        if not ys:  #313 (line in Coconut source)
            return pure(speed)  #314 (line in Coconut source)
        there = await normal(at + speed, 0.5)  #315 (line in Coconut source)
        await factor(normalPdf(there, 0.5, ys[0]))  #316 (line in Coconut source)
        return step_from(speed, there, ys[1:])  #317 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step_from, None, lambda: {"float": lambda: float, "T": lambda: T, "Measure": lambda: Measure})  #311 (line in Coconut source)


    @_coconut_tco  #319 (line in Coconut source)
    def walk(speed):  #319 (line in Coconut source)
        return _coconut_tail_call_of(step_from)(speed, 0.0, (1.0, 2.0, 3.0))  #319 (line in Coconut source)


    model = Bayesian(uniformD([0, 1]), walk, lambda _z, _o: 1)  #321 (line in Coconut source)
    likely = run(  #322 (line in Coconut source)
        pmmhBayesianModel(MCMCConfig(numMCMCSteps=100, numBurnIn=20), SMCConfig(numSteps=3, numParticles=15), model))  #323 (line in Coconut source)
    speeds = [group[0][0] for group in likely]  #325 (line in Coconut source)
    assert sum(speeds) / len(speeds) > 0.8  #326 (line in Coconut source)
    pairs = run(runPopulationT(smc2(3, 8, 12, 1, uniformD([0, 1]), walk)))  #327 (line in Coconut source)
    assert close(1, [(group[0][0], w) for group, w in pairs], 0.25)  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nested)  #305 (line in Coconut source)


def test_transformers() -> None:  #331 (line in Coconut source)
    @do  #332 (line in Coconut source)
    async def urn(n: int) -> T.Any:  #333 (line in Coconut source)
        a, b = await get  #334 (line in Coconut source)
        found = await bernoulli(a / (a + b))  #335 (line in Coconut source)
        await put((a + 1, b) if found else (a, b + 1))  #336 (line in Coconut source)
        return pure([found,]) if n == 1 else urn(n - 1).__fmap__(lambda rest: [found, *rest])  #337 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(urn, None, lambda: {"int": lambda: int, "T": lambda: T})  #332 (line in Coconut source)


    @_coconut_tco  #339 (line in Coconut source)
    def latent(n):  #339 (line in Coconut source)
        return _coconut_tail_call_of(uniform(0, 1).__bind__)(lambda p: replicateM(n, bernoulli(p)))  #339 (line in Coconut source)


    counted = E.enumerator(evalStateT(urn(3), (1, 1)).__fmap__(sum))  #341 (line in Coconut source)
    assert agree(counted, [(i, 0.25) for i in range(4)])  #342 (line in Coconut source)
    assert I.probability((0, 1), latent(3).__fmap__(sum)) == pytest.approx(0.25, abs=1e-6)  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_transformers)  #331 (line in Coconut source)


def test_histogram() -> None:  #346 (line in Coconut source)
    assert histogram(2, [(0, 1), (1, toLog(2)), (4, 3)]) == [(1.0, pytest.approx(3)), (3.0, pytest.approx(3))]  #347 (line in Coconut source)
    assert float(poissonPdf(2, 3)) == pytest.approx(8 / 6 * math.exp(-2))  #348 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_histogram)  #346 (line in Coconut source)
