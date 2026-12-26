#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2b729e4

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_bayes.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Control.Monad.Bayes (the monad-bayes package), many of which are its own."""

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



import math  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)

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
from prelude.Control.Monad.Bayes.Inference.MCMC import MCMCConfig  #37 (line in Coconut source)
from prelude.Control.Monad.Bayes.Inference.MCMC import mcmc  #37 (line in Coconut source)
from prelude.Control.Monad.Bayes.Inference.MCMC import mcmcP  #37 (line in Coconut source)
from prelude.Control.Monad.Bayes.Inference.PMMH import pmmh  #38 (line in Coconut source)
from prelude.Control.Monad.Bayes.Inference.PMMH import pmmhBayesianModel  #38 (line in Coconut source)
from prelude.Control.Monad.Bayes.Inference.RMSMC import rmsmc  #39 (line in Coconut source)
from prelude.Control.Monad.Bayes.Inference.SMC import SMCConfig  #40 (line in Coconut source)
from prelude.Control.Monad.Bayes.Inference.SMC import smc  #40 (line in Coconut source)
from prelude.Control.Monad.Bayes.Inference.SMC import smcPush  #40 (line in Coconut source)
from prelude.Control.Monad.Bayes.Inference.SMC2 import smc2  #41 (line in Coconut source)
from prelude.Control.Monad.Bayes.Population import collapse  #42 (line in Coconut source)
from prelude.Control.Monad.Bayes.Population import evidence  #42 (line in Coconut source)
from prelude.Control.Monad.Bayes.Population import popAvg  #42 (line in Coconut source)
from prelude.Control.Monad.Bayes.Population import pushEvidence  #42 (line in Coconut source)
from prelude.Control.Monad.Bayes.Population import resampleMultinomial  #42 (line in Coconut source)
from prelude.Control.Monad.Bayes.Population import resampleStratified  #42 (line in Coconut source)
from prelude.Control.Monad.Bayes.Population import resampleSystematic  #42 (line in Coconut source)
from prelude.Control.Monad.Bayes.Population import runPopulationT  #42 (line in Coconut source)
from prelude.Control.Monad.Bayes.Population import spawn  #42 (line in Coconut source)
from prelude.Control.Monad.Bayes.Population import systematic  #42 (line in Coconut source)
from prelude.Control.Monad.Bayes.Population import withParticles  #42 (line in Coconut source)
from prelude.Control.Monad.Bayes.Sampler.Strict import sampleIOfixed  #52 (line in Coconut source)
from prelude.Control.Monad.Bayes.Sampler.Strict import sampleMean  #52 (line in Coconut source)
from prelude.Control.Monad.Bayes.Sampler.Strict import sampler  #52 (line in Coconut source)
from prelude.Control.Monad.Bayes.Sampler.Strict import sampleWith  #52 (line in Coconut source)
from prelude.Control.Monad.Bayes.Sequential.Coroutine import advance  #58 (line in Coconut source)
from prelude.Control.Monad.Bayes.Sequential.Coroutine import finish  #58 (line in Coconut source)
from prelude.Control.Monad.Bayes.Sequential.Coroutine import finished  #58 (line in Coconut source)
from prelude.Control.Monad import replicateM  #59 (line in Coconut source)
from prelude.Control.Monad.Bayes.Traced import replay  #60 (line in Coconut source)
from prelude.Control.Monad.Bayes.Traced import Trace  #60 (line in Coconut source)
from prelude.Control.Monad.Bayes.Weighted import applyWeight  #61 (line in Coconut source)
from prelude.Control.Monad.Bayes.Weighted import extractWeight  #61 (line in Coconut source)
from prelude.Control.Monad.Bayes.Weighted import runWeightedT  #61 (line in Coconut source)
from prelude.Control.Monad.Bayes.Weighted import unweighted  #61 (line in Coconut source)
from prelude.Control.Monad.Bayes.Weighted import weightedT  #61 (line in Coconut source)
from prelude.Control.Monad.State import evalStateT  #68 (line in Coconut source)
from prelude.Control.Monad.State import get  #68 (line in Coconut source)
from prelude.Control.Monad.State import put  #68 (line in Coconut source)
from prelude.Numeric.Log import sum as logSum  #69 (line in Coconut source)
from prelude.Numeric.Log import toLog  #69 (line in Coconut source)
from prelude.Pipes import _coconut_op_U3e_U2d_U3e  #70 (line in Coconut source)
import prelude.Pipes.Prelude as P  #71 (line in Coconut source)
from prelude.Statistics.Distribution import cumulative  #72 (line in Coconut source)
from prelude.Statistics.Distribution.Binomial import binomial  #73 (line in Coconut source)
from prelude.Statistics.Distribution.Exponential import exponential  #74 (line in Coconut source)
from prelude.Statistics.Distribution.Normal import normalDistr  #75 (line in Coconut source)
from prelude.System.Random import mkStdGen  #76 (line in Coconut source)
from prelude.System.Random.Stateful import runStateGen  #77 (line in Coconut source)
from prelude.tests.helpers import raised  #78 (line in Coconut source)


@do  #81 (line in Coconut source)
async def hard() -> Measure[bool]:  #82 (line in Coconut source)
    rain = await bernoulli(0.3)  #83 (line in Coconut source)
    on = await bernoulli(0.1 if rain else 0.4)  #84 (line in Coconut source)
    wet = await bernoulli(  #85 (line in Coconut source)
        {(True, True): 0.98, (True, False): 0.8, (False, True): 0.9}.get((rain, on), 0.0))  #86 (line in Coconut source)
    await condition(not wet)  #88 (line in Coconut source)
    return pure(rain)  #89 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(hard)  #81 (line in Coconut source)


@do  #92 (line in Coconut source)
async def soft() -> Measure[bool]:  #93 (line in Coconut source)
    rain = await bernoulli(0.3)  #94 (line in Coconut source)
    await factor(0.2 if rain else 1)  #95 (line in Coconut source)
    on = await bernoulli(0.1 if rain else 0.4)  #96 (line in Coconut source)
    await factor(0.1 if on else 1)  #97 (line in Coconut source)
    return pure(rain)  #98 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(soft)  #92 (line in Coconut source)


def agree(xs, ys, tolerance=1e-9):  #101 (line in Coconut source)
    return sorted(xs) == [  #101 (line in Coconut source)
        (x, pytest.approx(p, abs=tolerance)) for x, p in sorted(ys)]  #102 (line in Coconut source)



@_coconut_tco  #106 (line in Coconut source)
def run(m):  #106 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(sampleIOfixed(m))  #106 (line in Coconut source)



def test_enumerator() -> None:  #109 (line in Coconut source)
    @do  #110 (line in Coconut source)
    async def total() -> Measure[int]:  #111 (line in Coconut source)
        x = await uniformD([0, 1])  #112 (line in Coconut source)
        y = await uniformD([2, 1])  #113 (line in Coconut source)
        return pure(x + y)  #114 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(total, None, lambda: {"Measure": lambda: Measure, "int": lambda: int})  #110 (line in Coconut source)


    assert E.enumerator(total()) == [(2, 0.5), (1, 0.25), (3, 0.25)]  #116 (line in Coconut source)
    assert float(E.evidence(categorical([0.5, 0.8]))) == pytest.approx(1)  #117 (line in Coconut source)
    assert agree(  #118 (line in Coconut source)
        E.enumerator(soft()),  #119 (line in Coconut source)
        [(True, 0.3 * 0.2 * 0.91 / 0.5026), (False, 0.7 * 0.64 / 0.5026)],  #120 (line in Coconut source)
        1e-3)  #121 (line in Coconut source)
    # (this one is without 0.2 and 0.1's roundings)
    dry = 0.3 * (0.1 * 0.02 + 0.9 * 0.2)  #124 (line in Coconut source)
    assert agree(  #125 (line in Coconut source)
        E.enumerator(hard()),  #126 (line in Coconut source)
        [(True, dry / (dry + 0.7 * 0.64)), (False, 0.7 * 0.64 / (dry + 0.7 * 0.64))])  #127 (line in Coconut source)
    assert (  #129 (line in Coconut source)
        E.expectation((_coconut_complex_partial(_coconut.operator.pow, {1: 2}, 2, ())), categorical([0.5, 0.5]).__fmap__((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))  #130 (line in Coconut source)
        == pytest.approx(2.5))  #131 (line in Coconut source)
    assert E.mass(hard(), 3) == 0 and [w for _, w in E.explicit(factor(3))] == [  #133 (line in Coconut source)
        pytest.approx(3),]  #134 (line in Coconut source)
    poissons = E.enumerator(poisson(2))  #136 (line in Coconut source)
    assert (  #137 (line in Coconut source)
        poissons[0][1] == pytest.approx(2 * math.exp(-2))  #138 (line in Coconut source)
        and math.fsum((p for _, p in poissons)) == pytest.approx(1))  #139 (line in Coconut source)
    assert E.expectation(ident, geometric(0.25)) == pytest.approx(3)  #141 (line in Coconut source)
    assert E.toEmpirical("abca") == [("a", 0.5), ("b", 0.25), ("c", 0.25)]  #142 (line in Coconut source)
    assert agree(E.toEmpiricalWeighted([(1, 1), (2, 4), (1, 3)]), [(1, 0.5), (2, 0.5)])  #143 (line in Coconut source)
    assert agree(  #144 (line in Coconut source)
        E.normalForm(E.fromList([(1, 0.5), (2, 3), (3, 0), (1, 1)])), [(1, 1.5), (2, 3)])  #145 (line in Coconut source)
    assert agree(E.enumerator(E.enumerateToDistribution(hard())), E.enumerator(hard()))  #147 (line in Coconut source)
    assert len(E.logExplicit(E.removeZeros(hard()))) < len(E.logExplicit(hard()))  #148 (line in Coconut source)
    assert (isinstance)(raised(lambda: E.enumerator(random)), ValueError)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_enumerator)  #109 (line in Coconut source)


def test_integrator() -> None:  #152 (line in Coconut source)
    assert I.expectation(normal(1, 2)) == pytest.approx(1, abs=1e-6) and I.variance(normal(1, 2)) == pytest.approx(  #153 (line in Coconut source)
        4, abs=1e-5)  #154 (line in Coconut source)
    assert (  #156 (line in Coconut source)
        I.volume(uniformD([1, 2])) == pytest.approx(1)  #157 (line in Coconut source)
        and I.volume(gamma(2, 3)) == pytest.approx(1))  #158 (line in Coconut source)
    assert I.enumeratorWith([0, 1], I.empirical([0, 1, 1, 1])) == [(0, 0.25), (1, 0.75)]  #160 (line in Coconut source)
    assert agree(  #161 (line in Coconut source)
        I.enumeratorWith([True, False], I.normalize(hard())), E.enumerator(hard()))  #162 (line in Coconut source)
    assert I.cdf(normal(0, 1), 3) == pytest.approx(  #164 (line in Coconut source)
        cumulative(normalDistr(0, 1), 3), abs=1e-3)  #165 (line in Coconut source)
    assert I.probability((1, 1000), normal(1, 10)) == pytest.approx(0.5, abs=5e-3)  #167 (line in Coconut source)
    assert I.expectation(discrete(binomial(10, 0.3))) == pytest.approx(3)  #168 (line in Coconut source)

    @do  #170 (line in Coconut source)
    async def curved() -> Measure[float]:  #171 (line in Coconut source)
        x = await gamma(2, 3)  #172 (line in Coconut source)
        await factor(normalPdf(0, 1, x))  #173 (line in Coconut source)
        return pure(x)  #174 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(curved, None, lambda: {"Measure": lambda: Measure, "float": lambda: float})  #170 (line in Coconut source)


    assert I.volume(I.normalize(curved())) == pytest.approx(1)  #176 (line in Coconut source)
    # the integral of x^2 exp(-x/3 - x^2/2), over that of x exp(-x/3 - x^2/2)
    assert I.expectation(I.normalize(curved())) == pytest.approx(1.11981, abs=1e-3)  #178 (line in Coconut source)
    mgf = I.momentGeneratingFunction(normal(1, 2), 0.5)  #179 (line in Coconut source)
    assert mgf == pytest.approx(math.exp(0.5 + 4 * 0.25 / 2), rel=1e-5)  #180 (line in Coconut source)
    assert I.cumulantGeneratingFunction(normal(1, 2), 0.5) == pytest.approx(1, abs=1e-5)  #181 (line in Coconut source)
    bins = I.histogram(4, 1, uniform(0, 1))  #182 (line in Coconut source)
    assert (  #183 (line in Coconut source)
        [low for low, _ in bins] == [-1, 0, 1, 2]  #184 (line in Coconut source)
        and [p for _, p in bins] == pytest.approx([0, 1, 0, 0], abs=5e-3))  #185 (line in Coconut source)
    assert [y for _, y in I.plotCdf(4, 0.5, 0, uniform(0, 1))] == pytest.approx(  #187 (line in Coconut source)
        [0, 0, 0.5, 1], abs=5e-3)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_integrator)  #152 (line in Coconut source)


def test_sampler() -> None:  #192 (line in Coconut source)
    xs = run(replicateM(20000, normal(2, 4)))  #193 (line in Coconut source)
    mean = math.fsum(xs) / len(xs)  #194 (line in Coconut source)
    assert mean == pytest.approx(2, abs=0.1) and math.fsum(((x - mean)**2 for x in xs)) / len(xs) == pytest.approx(  #195 (line in Coconut source)
        16, abs=0.6)  #196 (line in Coconut source)
    assert xs == run(replicateM(20000, normal(2, 4))) and xs[:5] != unIO(  #198 (line in Coconut source)
        sampler(replicateM(5, normal(2, 4))))  #199 (line in Coconut source)
    def average(m, n=2000):  #201 (line in Coconut source)
        return math.fsum(run(replicateM(n, m))) / n  #201 (line in Coconut source)

    assert (  #202 (line in Coconut source)
        average(gamma(2, 3)) == pytest.approx(6, abs=0.5)  #203 (line in Coconut source)
        and average(beta(2, 6)) == pytest.approx(0.25, abs=0.02))  #204 (line in Coconut source)
    assert (  #206 (line in Coconut source)
        average(poisson(3)) == pytest.approx(3, abs=0.2)  #207 (line in Coconut source)
        and average(geometric(0.5)) == pytest.approx(1, abs=0.15))  #208 (line in Coconut source)
    assert average(bernoulli(0.2)) == pytest.approx(0.2, abs=0.03) and average(uniform(2, 4)) == pytest.approx(  #210 (line in Coconut source)
        3, abs=0.05)  #211 (line in Coconut source)
    assert average(draw(exponential(4))) == pytest.approx(0.25, abs=0.02)  #213 (line in Coconut source)
    assert average(logCategorical([toLog(1), toLog(3)])) == pytest.approx(0.75, abs=0.03)  #214 (line in Coconut source)
    ps = run(dirichlet([1, 2, 3]))  #215 (line in Coconut source)
    assert len(ps) == 3 and math.fsum(ps) == pytest.approx(1)  #216 (line in Coconut source)
    x, _ = runStateGen(mkStdGen(3), lambda g: sampleWith(independent(3, random), g))  #217 (line in Coconut source)
    y, _ = runStateGen(mkStdGen(3), lambda g: sampleWith(independent(3, random), g))  #218 (line in Coconut source)
    assert x == y and len({*x}) == 3  #219 (line in Coconut source)
    assert "runWeightedT" in str(raised(lambda: run(hard())))  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sampler)  #192 (line in Coconut source)


def test_multivariate() -> None:  #223 (line in Coconut source)
    pairs = run(replicateM(5000, mvNormal([1, 0], [[2, 1], [1, 2]])))  #224 (line in Coconut source)
    n = len(pairs)  #225 (line in Coconut source)
    x, y = math.fsum((a for a, _ in pairs)) / n, math.fsum((b for _, b in pairs)) / n  #226 (line in Coconut source)
    assert (x, y) == (pytest.approx(1, abs=0.1), pytest.approx(0, abs=0.1))  #227 (line in Coconut source)
    assert math.fsum(((a - x) * (b - y) for a, b in pairs)) / n == pytest.approx(  #228 (line in Coconut source)
        1, abs=0.15)  #229 (line in Coconut source)
    assert math.fsum(((b - y)**2 for _, b in pairs)) / n == pytest.approx(2, abs=0.2)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_multivariate)  #223 (line in Coconut source)


def test_weighted() -> None:  #234 (line in Coconut source)
    @do  #235 (line in Coconut source)
    async def model() -> Measure[(_coconut.typing.Tuple[int, float])]:  #236 (line in Coconut source)
        n = await uniformD([0, 1, 2])  #237 (line in Coconut source)
        await factor(1 if n == 0 else 0.5)  #238 (line in Coconut source)
        x = await (pure(1) if n == 0 else normal(0, 1))  #239 (line in Coconut source)
        await factor(x * x if n == 2 else 1)  #240 (line in Coconut source)
        return pure((n, x))  #241 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(model, None, lambda: {"Measure": lambda: Measure, "_coconut": lambda: _coconut, "int": lambda: int, "float": lambda: float})  #235 (line in Coconut source)


    for_each = run(replicateM(50, runWeightedT(model())))  #243 (line in Coconut source)
    expected = {0: lambda x: 1, 1: lambda x: 0.5, 2: lambda x: 0.5 * x * x}  #244 (line in Coconut source)
    assert (  #245 (line in Coconut source)
        all((float(w) == pytest.approx(expected[n](x)) for (n, x), w in for_each))  #246 (line in Coconut source)
        and {n for (n, _), _ in for_each} == {0, 1, 2})  #247 (line in Coconut source)
    assert agree(E.enumerator(unweighted(hard())), [(True, 0.3), (False, 0.7)])  #249 (line in Coconut source)
    assert agree(E.enumerator(applyWeight(hard())), E.enumerator(hard()))  #250 (line in Coconut source)
    assert agree(E.enumerator(weightedT(runWeightedT(hard()))), E.enumerator(hard()))  #251 (line in Coconut source)
    assert E.expectation(float, extractWeight(hard())) == pytest.approx(  #252 (line in Coconut source)
        float(E.evidence(hard())))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_weighted)  #234 (line in Coconut source)


def test_population() -> None:  #257 (line in Coconut source)
    exact = E.enumerator(soft())  #258 (line in Coconut source)
    assert len(run(runPopulationT(withParticles(5, soft())))) == 5  #259 (line in Coconut source)
    assert (  #260 (line in Coconut source)
        len(run(runPopulationT(spawn(5).__bind__(lambda _: soft()).__bind__(lambda _: spawn(3)))))  #261 (line in Coconut source)
        == 15)  #262 (line in Coconut source)
    assert agree(E.enumerator(collapse(soft())), exact) and agree(  #264 (line in Coconut source)
        E.enumerator(collapse(withParticles(2, soft()))), exact)  #265 (line in Coconut source)
    for_each = [  #267 (line in Coconut source)
        E.enumerator(collapse(f(withParticles(2, soft()))))  #268 (line in Coconut source)
        for f in (resampleMultinomial, pushEvidence)]  #269 (line in Coconut source)
    assert all((agree(found, exact) for found in for_each))  #271 (line in Coconut source)
    value = lambda x: 10 if x else 4  #272 (line in Coconut source)
    assert E.expectation(value, soft()) == pytest.approx(  #273 (line in Coconut source)
        E.expectation(ident, popAvg(value, pushEvidence(soft()))))  #274 (line in Coconut source)
    assert E.expectation(float, evidence(withParticles(2, soft()))) == pytest.approx(  #276 (line in Coconut source)
        float(E.evidence(soft())))  #277 (line in Coconut source)
    assert (  #279 (line in Coconut source)
        systematic(0.5, [0.25, 0.25, 0.5]) == [0, 2, 2]  #280 (line in Coconut source)
        and systematic(0.1, [0, 0.5, 0.5]) == [1, 1, 2])  #281 (line in Coconut source)

    # the others keep the mean too
    @_coconut_tco  #285 (line in Coconut source)
    def mean_of(f):  #285 (line in Coconut source)
        return _coconut_tail_call_of(run)(replicateM(200, popAvg(ident, f(withParticles(20, weighed())))))  #285 (line in Coconut source)


    @do  #287 (line in Coconut source)
    async def weighed() -> Measure[float]:  #288 (line in Coconut source)
        x = await random  #289 (line in Coconut source)
        await factor(x)  #290 (line in Coconut source)
        return pure(x)  #291 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(weighed, None, lambda: {"Measure": lambda: Measure, "float": lambda: float})  #287 (line in Coconut source)


    means = [  #293 (line in Coconut source)
        math.fsum(mean_of(f)) / 200  #294 (line in Coconut source)
        for f in (resampleMultinomial, resampleStratified, resampleSystematic)]  #295 (line in Coconut source)
    assert means == pytest.approx([1 / 3,] * 3, abs=0.02)  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_population)  #257 (line in Coconut source)


def test_sequential() -> None:  #300 (line in Coconut source)
    @do  #301 (line in Coconut source)
    async def two() -> Measure[int]:  #302 (line in Coconut source)
        x = await uniformD([0, 1])  #303 (line in Coconut source)
        await factor(x)  #304 (line in Coconut source)
        y = await uniformD([0, 1])  #305 (line in Coconut source)
        await factor(y)  #306 (line in Coconut source)
        return pure(x + y)  #307 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(two, None, lambda: {"Measure": lambda: Measure, "int": lambda: int})  #301 (line in Coconut source)


    def after(n, m):  #309 (line in Coconut source)
        return reduce(lambda so_far, _: advance(so_far), range(n), m)  #309 (line in Coconut source)


    assert (  #311 (line in Coconut source)
        E.mass(finished(two()), False) == 1  #312 (line in Coconut source)
        and E.mass(finished(after(1, two())), False) == 1)  #313 (line in Coconut source)
    assert E.mass(finished(after(2, two())), True) == 1  #315 (line in Coconut source)
    assert agree(E.enumerator(finish(soft())), E.enumerator(soft()))  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sequential)  #300 (line in Coconut source)


def close(expected, particles, tolerance=0.03):  #319 (line in Coconut source)
    return sampleMean(particles) == pytest.approx(  #319 (line in Coconut source)
        expected, abs=tolerance)  #320 (line in Coconut source)



def test_smc() -> None:  #324 (line in Coconut source)
    config = SMCConfig(resampleMultinomial, numSteps=2, numParticles=2)  #325 (line in Coconut source)
    assert agree(E.enumerator(collapse(smc(config, soft()))), E.enumerator(soft()))  #326 (line in Coconut source)
    assert agree(E.enumerator(collapse(smcPush(config, soft()))), E.enumerator(soft()))  #327 (line in Coconut source)
    for_each = [  #328 (line in Coconut source)
        run(runPopulationT(smc(SMCConfig(f, numSteps=2, numParticles=7), soft())))  #329 (line in Coconut source)
        for f in (resampleMultinomial, resampleStratified, resampleSystematic)]  #330 (line in Coconut source)
    assert [len(found) for found in for_each] == [7,] * 3  #332 (line in Coconut source)
    assert close(  #333 (line in Coconut source)
        0.5, run(runPopulationT(smc(SMCConfig(numSteps=0, numParticles=2000), random))))  #334 (line in Coconut source)
    assert close(  #336 (line in Coconut source)
        0.5,  #337 (line in Coconut source)
        run(  #338 (line in Coconut source)
            runPopulationT(  #339 (line in Coconut source)
                rmsmc(MCMCConfig(), SMCConfig(numSteps=0, numParticles=2000), random))))  #340 (line in Coconut source)


# A hidden Markov model:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_smc)  #324 (line in Coconut source)


observed = [0.9, 0.8, 0.7, 0, -0.025, -5, -2, -0.1]  #348 (line in Coconut source)
_changes = ([0.1, 0.4, 0.5], [0.2, 0.6, 0.2], [0.15, 0.7, 0.15])  #349 (line in Coconut source)


def hmm(ys) -> Measure[int]:  #352 (line in Coconut source)
    """The last state after these observations."""  #353 (line in Coconut source)

    @do  #355 (line in Coconut source)
    async def expand(state: Measure[int], y: float) -> Measure[int]:  #356 (line in Coconut source)
        x = await state  #357 (line in Coconut source)
        new = await categorical(_changes[x])  #358 (line in Coconut source)
        await factor(normalPdf((-1, 1, 0)[new], 1, y))  #359 (line in Coconut source)
        return pure(new)  #360 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(expand, None, lambda: {"Measure": lambda: Measure, "int": lambda: int, "float": lambda: float})  #355 (line in Coconut source)


    return reduce(expand, ys, uniformD([0, 1, 2]))  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hmm)  #352 (line in Coconut source)


def test_filtering() -> None:  #365 (line in Coconut source)
    exact = E.expectation(ident, hmm(observed))  #366 (line in Coconut source)
    particles = run(  #367 (line in Coconut source)
        runPopulationT(  #368 (line in Coconut source)
            smc(  #369 (line in Coconut source)
                SMCConfig(resampleSystematic, numSteps=len(observed), numParticles=600),  #370 (line in Coconut source)
                hmm(observed))))  #371 (line in Coconut source)
    assert close(exact, particles, 0.12)  #375 (line in Coconut source)
    moved = run(runPopulationT(rmsmc(  #376 (line in Coconut source)
        MCMCConfig(numMCMCSteps=1),  #377 (line in Coconut source)
        SMCConfig(resampleSystematic, numSteps=4, numParticles=100),  #378 (line in Coconut source)
        hmm(observed[:4]))))  #379 (line in Coconut source)
    assert close(E.expectation(ident, hmm(observed[:4])), moved, 0.25)  #381 (line in Coconut source)
    total = logSum((w for _, w in particles))  #382 (line in Coconut source)
    assert total.ln == pytest.approx(E.evidence(hmm(observed)).ln, abs=0.3)  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_filtering)  #365 (line in Coconut source)


def test_mcmc() -> None:  #386 (line in Coconut source)
    xs = run(mcmc(MCMCConfig(numMCMCSteps=6000, numBurnIn=1000), hard()))  #387 (line in Coconut source)
    assert len(xs) == 5001 and sum(xs) / len(xs) == pytest.approx(  #388 (line in Coconut source)
        E.mass(hard(), True), abs=0.04)  #389 (line in Coconut source)

    model = Bayesian(normal(1, 10), lambda z: normal(z, 1), lambda z, x: normalPdf(z, 1, x))  #392 (line in Coconut source)
    data_ = [2.0, 3.0, 2.5, 1.5]  #393 (line in Coconut source)
    after = 1 / (1 / 100 + 4), (1 / 100 + sum(data_)) / (1 / 100 + 4)  #394 (line in Coconut source)
    ys = run(  #395 (line in Coconut source)
        mcmc(MCMCConfig(numMCMCSteps=8000, numBurnIn=2000), posterior(model, data_)))  #396 (line in Coconut source)
    assert sum(ys) / len(ys) == pytest.approx(after[1], abs=0.15)  #398 (line in Coconut source)
    assert I.expectation(I.normalize(posterior(model, data_))) == pytest.approx(  #399 (line in Coconut source)
        after[1], abs=1e-3)  #400 (line in Coconut source)
    assert I.expectation(priorPredictive(model)) == pytest.approx(1, abs=1e-4)  #402 (line in Coconut source)
    assert (  #403 (line in Coconut source)
        I.expectation(I.normalize(posteriorPredictive(model, data_)))  #404 (line in Coconut source)
        == pytest.approx(after[1], abs=1e-3))  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mcmc)  #386 (line in Coconut source)


def test_traces() -> None:  #409 (line in Coconut source)
    t = run(replay([0.1, 0.9], hard()))  #410 (line in Coconut source)
    assert t.variables[:2] == (0.1, 0.9) and len(t.variables) == 3 and t.output is True  #411 (line in Coconut source)
    assert t.__bind__(lambda x: Trace((0.5,), x, toLog(0.5))).variables == (*t.variables, 0.5)  #412 (line in Coconut source)
    # it's one of the values that are possible, once there has been one
    walked = unIO(  #414 (line in Coconut source)
        sampleIOfixed(  #415 (line in Coconut source)
            mcmc(  #416 (line in Coconut source)
                MCMCConfig(numMCMCSteps=200),  #417 (line in Coconut source)
                uniformD(range(10)).__bind__(lambda x: condition(x > 7).__fmap__(lambda _: x)))))  #418 (line in Coconut source)
    assert {*walked[:100]} <= {8, 9}  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_traces)  #409 (line in Coconut source)


def test_streaming() -> None:  #425 (line in Coconut source)
    steps = mcmcP(MCMCConfig(numBurnIn=10), hard())  #426 (line in Coconut source)
    found = run(P.toListM((_coconut_op_U3e_U2d_U3e)(steps, P.take(500))))  #427 (line in Coconut source)
    assert (  #428 (line in Coconut source)
        len(found) == 500  #429 (line in Coconut source)
        and {r.success for r in found} == {True, False}  #430 (line in Coconut source)
        and all((r.trace.probDensity == 1 for r in found)))  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_streaming)  #425 (line in Coconut source)


def test_nested() -> None:  #435 (line in Coconut source)
    quick = MCMCConfig(numMCMCSteps=150), SMCConfig(numSteps=0, numParticles=10)  #436 (line in Coconut source)
    results = run(pmmh(*quick, random, _coconut_complex_partial(normal, {1: 1}, 2, ())))  #437 (line in Coconut source)
    assert len(results) == 151 and close(0.5, [p for step in results for p in step], 0.1)  #438 (line in Coconut source)

    # what's known about where a walk goes, from where it has been
    @do  #441 (line in Coconut source)
    async def step_from(speed: float, at: float, ys: T.Any) -> Measure[float]:  #442 (line in Coconut source)
        if not ys:  #443 (line in Coconut source)
            return pure(speed)  #444 (line in Coconut source)
        there = await normal(at + speed, 0.5)  #445 (line in Coconut source)
        await factor(normalPdf(there, 0.5, ys[0]))  #446 (line in Coconut source)
        return step_from(speed, there, ys[1:])  #447 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step_from, None, lambda: {"float": lambda: float, "T": lambda: T, "Measure": lambda: Measure})  #441 (line in Coconut source)


    @_coconut_tco  #449 (line in Coconut source)
    def walk(speed):  #449 (line in Coconut source)
        return _coconut_tail_call_of(step_from)(speed, 0.0, (1.0, 2.0, 3.0))  #449 (line in Coconut source)


    model = Bayesian(uniformD([0, 1]), walk, lambda _z, _o: 1)  #451 (line in Coconut source)
    likely = run(  #452 (line in Coconut source)
        pmmhBayesianModel(  #453 (line in Coconut source)
            MCMCConfig(numMCMCSteps=100, numBurnIn=20),  #454 (line in Coconut source)
            SMCConfig(numSteps=3, numParticles=15),  #455 (line in Coconut source)
            model))  #456 (line in Coconut source)
    speeds = [group[0][0] for group in likely]  #459 (line in Coconut source)
    assert sum(speeds) / len(speeds) > 0.8  #460 (line in Coconut source)
    pairs = run(runPopulationT(smc2(3, 8, 12, 1, uniformD([0, 1]), walk)))  #461 (line in Coconut source)
    assert close(1, [(group[0][0], w) for group, w in pairs], 0.25)  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nested)  #435 (line in Coconut source)


def test_transformers() -> None:  #465 (line in Coconut source)
    @do  #466 (line in Coconut source)
    async def urn(n: int) -> T.Any:  #467 (line in Coconut source)
        a, b = await get  #468 (line in Coconut source)
        found = await bernoulli(a / (a + b))  #469 (line in Coconut source)
        await put((a + 1, b) if found else (a, b + 1))  #470 (line in Coconut source)
        return pure([found,]) if n == 1 else urn(n - 1).__fmap__(lambda rest: [found, *rest])  #471 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(urn, None, lambda: {"int": lambda: int, "T": lambda: T})  #466 (line in Coconut source)


    @_coconut_tco  #473 (line in Coconut source)
    def latent(n):  #473 (line in Coconut source)
        return _coconut_tail_call_of(uniform(0, 1).__bind__)(lambda p: replicateM(n, bernoulli(p)))  #473 (line in Coconut source)


    counted = E.enumerator(evalStateT(urn(3), (1, 1)).__fmap__(sum))  #475 (line in Coconut source)
    assert agree(counted, [(i, 0.25) for i in range(4)])  #476 (line in Coconut source)
    assert I.probability((0, 1), latent(3).__fmap__(sum)) == pytest.approx(  #477 (line in Coconut source)
        0.25, abs=1e-6)  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_transformers)  #465 (line in Coconut source)


def test_histogram() -> None:  #482 (line in Coconut source)
    assert histogram(2, [(0, 1), (1, toLog(2)), (4, 3)]) == [  #483 (line in Coconut source)
        (1.0, pytest.approx(3)), (3.0, pytest.approx(3))]  #484 (line in Coconut source)
    assert float(poissonPdf(2, 3)) == pytest.approx(8 / 6 * math.exp(-2))  #486 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_histogram)  #482 (line in Coconut source)
