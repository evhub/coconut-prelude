#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd3786e19

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/tests/test_statistics.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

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

import math  #1 (line in Coconut source)
if TYPE_CHECKING:  #2 (line in Coconut source)
    import typing as T  #2 (line in Coconut source)
else:  #2 (line in Coconut source)
    try:  #2 (line in Coconut source)
        T = _coconut.typing  #2 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #2 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #2 (line in Coconut source)

import pytest  #4 (line in Coconut source)

from prelude import Just  #6 (line in Coconut source)
from prelude import Left  #6 (line in Coconut source)
from prelude import Nothing  #6 (line in Coconut source)
from prelude import read  #6 (line in Coconut source)
from prelude import show  #6 (line in Coconut source)
from prelude import unIO  #6 (line in Coconut source)
from prelude.Data.Either import isLeft  #7 (line in Coconut source)
from prelude.Statistics.Autocorrelation import autocorrelation  #8 (line in Coconut source)
from prelude.Statistics.Autocorrelation import autocovariance  #8 (line in Coconut source)
from prelude.Statistics.ConfidenceInt import binomialCI  #9 (line in Coconut source)
from prelude.Statistics.ConfidenceInt import poissonCI  #9 (line in Coconut source)
from prelude.Statistics.Correlation import pearson  #10 (line in Coconut source)
from prelude.Statistics.Correlation import pearson2  #10 (line in Coconut source)
from prelude.Statistics.Correlation import pearsonMatByRow  #10 (line in Coconut source)
from prelude.Statistics.Correlation import spearman  #10 (line in Coconut source)
from prelude.Statistics.Correlation import spearman2  #10 (line in Coconut source)
from prelude.Statistics.Correlation.Kendall import kendall  #11 (line in Coconut source)
from prelude.Statistics.Distribution import ContDistr  #12 (line in Coconut source)
from prelude.Statistics.Distribution import DiscreteDistr  #12 (line in Coconut source)
from prelude.Statistics.Distribution import complCumulative  #12 (line in Coconut source)
from prelude.Statistics.Distribution import complQuantile  #12 (line in Coconut source)
from prelude.Statistics.Distribution import cumulative  #12 (line in Coconut source)
from prelude.Statistics.Distribution import density  #12 (line in Coconut source)
from prelude.Statistics.Distribution import entropy  #12 (line in Coconut source)
from prelude.Statistics.Distribution import fromSample  #12 (line in Coconut source)
from prelude.Statistics.Distribution import genContVar  #12 (line in Coconut source)
from prelude.Statistics.Distribution import genDiscreteVar  #12 (line in Coconut source)
from prelude.Statistics.Distribution import logDensity  #12 (line in Coconut source)
from prelude.Statistics.Distribution import logProbability  #12 (line in Coconut source)
from prelude.Statistics.Distribution import maybeMean  #12 (line in Coconut source)
from prelude.Statistics.Distribution import maybeVariance  #12 (line in Coconut source)
from prelude.Statistics.Distribution import probability  #12 (line in Coconut source)
from prelude.Statistics.Distribution import quantile  #12 (line in Coconut source)
from prelude.Statistics.Distribution import stdDev  #12 (line in Coconut source)
from prelude.Statistics.Distribution import variance  #12 (line in Coconut source)
from prelude.Statistics.Distribution import mean as meanOf  #17 (line in Coconut source)
from prelude.Statistics.Distribution.Beta import betaDistr  #18 (line in Coconut source)
from prelude.Statistics.Distribution.Beta import improperBetaDistr  #18 (line in Coconut source)
from prelude.Statistics.Distribution.Binomial import binomial  #19 (line in Coconut source)
from prelude.Statistics.Distribution.CauchyLorentz import cauchyDistribution  #20 (line in Coconut source)
from prelude.Statistics.Distribution.ChiSquared import chiSquared  #21 (line in Coconut source)
from prelude.Statistics.Distribution.DiscreteUniform import discreteUniformAB  #22 (line in Coconut source)
from prelude.Statistics.Distribution.Exponential import exponential  #23 (line in Coconut source)
from prelude.Statistics.Distribution.FDistribution import fDistribution  #24 (line in Coconut source)
from prelude.Statistics.Distribution.Gamma import gammaDistr  #25 (line in Coconut source)
from prelude.Statistics.Distribution.Geometric import geometric  #26 (line in Coconut source)
from prelude.Statistics.Distribution.Geometric import geometric0  #26 (line in Coconut source)
from prelude.Statistics.Distribution.Hypergeometric import hypergeometric  #27 (line in Coconut source)
from prelude.Statistics.Distribution.Laplace import laplace  #28 (line in Coconut source)
from prelude.Statistics.Distribution.Lognormal import lognormalDistr  #29 (line in Coconut source)
from prelude.Statistics.Distribution.NegativeBinomial import negativeBinomial  #30 (line in Coconut source)
from prelude.Statistics.Distribution.Normal import normalDistr  #31 (line in Coconut source)
from prelude.Statistics.Distribution.Normal import normalDistrErr  #31 (line in Coconut source)
from prelude.Statistics.Distribution.Normal import standard  #31 (line in Coconut source)
from prelude.Statistics.Distribution.Poisson import poisson  #32 (line in Coconut source)
from prelude.Statistics.Distribution.StudentT import studentT  #33 (line in Coconut source)
from prelude.Statistics.Distribution.StudentT import studentTUnstandardized  #33 (line in Coconut source)
from prelude.Statistics.Distribution.Transform import scaleAround  #34 (line in Coconut source)
from prelude.Statistics.Distribution.Uniform import uniformDistr  #35 (line in Coconut source)
from prelude.Statistics.Distribution.Weibull import weibullDistr  #36 (line in Coconut source)
from prelude.Statistics.Function import minMax  #37 (line in Coconut source)
from prelude.Statistics.Function import nextHighestPowerOfTwo  #37 (line in Coconut source)
from prelude.Statistics.Function import partialSort  #37 (line in Coconut source)
from prelude.Statistics.Matrix import dimension  #38 (line in Coconut source)
from prelude.Statistics.Matrix import fromRows  #38 (line in Coconut source)
from prelude.Statistics.Matrix import multiplyV  #38 (line in Coconut source)
from prelude.Statistics.Matrix import power  #38 (line in Coconut source)
from prelude.Statistics.Matrix import toRowLists  #38 (line in Coconut source)
from prelude.Statistics.Matrix import transpose  #38 (line in Coconut source)
from prelude.Statistics.Matrix.Algorithms import qr  #39 (line in Coconut source)
from prelude.Statistics.Quantile import hazen  #40 (line in Coconut source)
from prelude.Statistics.Quantile import median  #40 (line in Coconut source)
from prelude.Statistics.Quantile import medianUnbiased  #40 (line in Coconut source)
from prelude.Statistics.Quantile import midspread  #40 (line in Coconut source)
from prelude.Statistics.Quantile import quantiles  #40 (line in Coconut source)
from prelude.Statistics.Quantile import s  #40 (line in Coconut source)
from prelude.Statistics.Regression import bootstrapRegress  #41 (line in Coconut source)
from prelude.Statistics.Regression import olsRegress  #41 (line in Coconut source)
from prelude.Statistics.Resampling import Function  #42 (line in Coconut source)
from prelude.Statistics.Resampling import Mean  #42 (line in Coconut source)
from prelude.Statistics.Resampling import StdDev  #42 (line in Coconut source)
from prelude.Statistics.Resampling import Variance  #42 (line in Coconut source)
from prelude.Statistics.Resampling import VarianceUnbiased  #42 (line in Coconut source)
from prelude.Statistics.Resampling import estimate  #42 (line in Coconut source)
from prelude.Statistics.Resampling import jackknife  #42 (line in Coconut source)
from prelude.Statistics.Resampling import resample  #42 (line in Coconut source)
from prelude.Statistics.Resampling.Bootstrap import basicBootstrap  #45 (line in Coconut source)
from prelude.Statistics.Resampling.Bootstrap import bootstrapBCA  #45 (line in Coconut source)
import prelude.Statistics.Sample as S  #46 (line in Coconut source)
from prelude.Statistics.Sample.Histogram import histogram  #47 (line in Coconut source)
from prelude.Statistics.Sample.KernelDensity import kde  #48 (line in Coconut source)
from prelude.Statistics.Sample.KernelDensity.Simple import gaussianPDF  #49 (line in Coconut source)
from prelude.Statistics.Sample.Normalize import standardize  #50 (line in Coconut source)
from prelude.Statistics.Sample.Powers import powers  #51 (line in Coconut source)
from prelude.Statistics.Sample.Powers import variance as powersVariance  #52 (line in Coconut source)
from prelude.Statistics.Test.Bartlett import bartlettTest  #53 (line in Coconut source)
from prelude.Statistics.Test.ChiSquared import chi2test  #54 (line in Coconut source)
from prelude.Statistics.Test.KolmogorovSmirnov import kolmogorovSmirnovTest  #55 (line in Coconut source)
from prelude.Statistics.Test.KolmogorovSmirnov import kolmogorovSmirnovTest2  #55 (line in Coconut source)
from prelude.Statistics.Test.KruskalWallis import kruskalWallisTest  #56 (line in Coconut source)
from prelude.Statistics.Test.Levene import levenesTest  #57 (line in Coconut source)
from prelude.Statistics.Test.Levene import Mean as ByMean  #58 (line in Coconut source)
from prelude.Statistics.Test.Levene import Median as ByMedian  #58 (line in Coconut source)
from prelude.Statistics.Test.Levene import Trimmed  #58 (line in Coconut source)
from prelude.Statistics.Test.MannWhitneyU import mannWhitneyU  #59 (line in Coconut source)
from prelude.Statistics.Test.MannWhitneyU import mannWhitneyUCriticalValue  #59 (line in Coconut source)
from prelude.Statistics.Test.MannWhitneyU import mannWhitneyUtest  #59 (line in Coconut source)
from prelude.Statistics.Test.StudentT import pairedTTest  #60 (line in Coconut source)
from prelude.Statistics.Test.StudentT import studentTTest  #60 (line in Coconut source)
from prelude.Statistics.Test.StudentT import welchTTest  #60 (line in Coconut source)
from prelude.Statistics.Test.Types import AGreater  #61 (line in Coconut source)
from prelude.Statistics.Test.Types import BGreater  #61 (line in Coconut source)
from prelude.Statistics.Test.Types import NotSignificant  #61 (line in Coconut source)
from prelude.Statistics.Test.Types import SamplesDiffer  #61 (line in Coconut source)
from prelude.Statistics.Test.Types import Significant  #61 (line in Coconut source)
from prelude.Statistics.Test.Types import isSignificant  #61 (line in Coconut source)
from prelude.Statistics.Test.WilcoxonT import wilcoxonMatchedPairCriticalValue  #64 (line in Coconut source)
from prelude.Statistics.Test.WilcoxonT import wilcoxonMatchedPairTest  #64 (line in Coconut source)
from prelude.Statistics.Transform import dct  #65 (line in Coconut source)
from prelude.Statistics.Transform import fft  #65 (line in Coconut source)
from prelude.Statistics.Transform import idct  #65 (line in Coconut source)
from prelude.Statistics.Transform import ifft  #65 (line in Coconut source)
from prelude.Statistics.Types import _coconut_op_Ub1  #66 (line in Coconut source)
from prelude.Statistics.Types import Estimate  #67 (line in Coconut source)
from prelude.Statistics.Types import NormalErr  #67 (line in Coconut source)
from prelude.Statistics.Types import cl95  #67 (line in Coconut source)
from prelude.Statistics.Types import confidenceInterval  #67 (line in Coconut source)
from prelude.Statistics.Types import mkPValue  #67 (line in Coconut source)
from prelude.Statistics.Types import pValue  #67 (line in Coconut source)
from prelude.System.Random.MWC import create  #68 (line in Coconut source)

# (the expected numbers are SciPy's)

xs_a = [2.1, 3.4, 1.9, 5.6, 4.4, 3.8]  #72 (line in Coconut source)
xs_b = [4.5, 6.1, 5.0, 7.2, 3.9, 6.6, 5.8]  #73 (line in Coconut source)
xs_c = [1.0, 9.5, 3.2, 7.7, 0.4, 8.8]  #74 (line in Coconut source)
xs_d = [2.0, 3.1, 2.5, 5.0, 4.9, 3.0]  #75 (line in Coconut source)
pairs = list(zip(xs_a, xs_d))  #76 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def near(x, rel=1e-10):  #79 (line in Coconut source)
    return _coconut_tail_call_of(pytest.approx)(x, rel=rel, abs=1e-13)  #79 (line in Coconut source)



continuous = [  #82 (line in Coconut source)
    betaDistr(2, 3), cauchyDistribution(1, 2), chiSquared(5), exponential(2.5), fDistribution(3, 7),  #83 (line in Coconut source)
    gammaDistr(0.3, 2), laplace(1, 2), lognormalDistr(0.5, 0.8), normalDistr(3, 2), studentT(3.5),  #84 (line in Coconut source)
    uniformDistr(-1, 4), weibullDistr(1.5, 2), scaleAround(5, 2, gammaDistr(2, 1)),  #85 (line in Coconut source)
    studentTUnstandardized(4, 1, 2)]  #86 (line in Coconut source)
discrete = [  #88 (line in Coconut source)
    binomial(10, 0.3), binomial(5, 1), discreteUniformAB(2, 9), geometric(0.3), geometric0(0.3),  #89 (line in Coconut source)
    hypergeometric(5, 20, 7), negativeBinomial(2.5, 0.4), poisson(4)]  #90 (line in Coconut source)


@pytest.mark.parametrize("d", continuous, ids=repr)  #94 (line in Coconut source)
def test_continuous_distributions(d):  #95 (line in Coconut source)
    ps = [0.001, 0.2, 0.5, 0.9]  #96 (line in Coconut source)
    xs = [quantile(d, p) for p in ps]  #97 (line in Coconut source)
    assert [cumulative(d, x) for x in xs] == near(ps)  #98 (line in Coconut source)
    assert [complCumulative(d, x) for x in xs] == near([1 - p for p in ps])  #99 (line in Coconut source)
    assert [complQuantile(d, 1 - p) for p in ps] == near(xs, rel=1e-8)  #100 (line in Coconut source)
    assert [math.log(density(d, x)) for x in xs] == near([logDensity(d, x) for x in xs])  #101 (line in Coconut source)
# the density is the derivative of the probability
    h = 1e-5  #103 (line in Coconut source)
    slopes = [(cumulative(d, x + h) - cumulative(d, x - h)) / (2 * h) for x in xs[1:]]  #104 (line in Coconut source)
    assert slopes == near([density(d, x) for x in xs[1:]], rel=1e-4)  #105 (line in Coconut source)



@pytest.mark.parametrize("d", discrete, ids=repr)  #108 (line in Coconut source)
def test_discrete_distributions(d):  #109 (line in Coconut source)
    ps = [probability(d, k) for k in range(200)]  #110 (line in Coconut source)
    assert sum(ps) == near(1)  #111 (line in Coconut source)
    assert sum((k * p for k, p in enumerate(ps))) == near(meanOf(d))  #112 (line in Coconut source)
    assert sum(((k - meanOf(d))**2 * p for k, p in enumerate(ps))) == near(variance(d), rel=1e-9)  #113 (line in Coconut source)
    assert sum((-p * math.log(p) for p in ps if p > 0)) == near(entropy(d), rel=1e-9)  #114 (line in Coconut source)
    assert [cumulative(d, k) for k in range(20)] == near((list)(_coconut_iter_getitem(scan((_coconut.operator.add), ps), _coconut.slice(None, 20))))  #115 (line in Coconut source)
    assert [cumulative(d, k + 0.5) + complCumulative(d, k + 0.5) for k in range(20)] == near([1,] * 20)  #116 (line in Coconut source)
    assert probability(d, -1) == 0  #117 (line in Coconut source)
    assert [math.exp(logProbability(d, k)) for k in range(10)] == near(ps[:10])  #118 (line in Coconut source)



@pytest.mark.parametrize("d", [*continuous, *discrete], ids=repr)  #121 (line in Coconut source)
def test_show_read_distributions(d):  #122 (line in Coconut source)
    assert read(show(d)) == d  #123 (line in Coconut source)



def test_moments_that_do_not_exist():  #126 (line in Coconut source)
    assert maybeMean(cauchyDistribution(0, 1)) == Nothing()  #127 (line in Coconut source)
    assert maybeMean(studentT(1)) == Nothing()  #128 (line in Coconut source)
    assert maybeVariance(studentT(2)) == Nothing()  #129 (line in Coconut source)
    assert maybeVariance(studentT(3)) == Just(near(3))  #130 (line in Coconut source)
    assert maybeMean(fDistribution(3, 2)) == Nothing()  #131 (line in Coconut source)
    with pytest.raises(Exception, match="mean"):  #132 (line in Coconut source)
        meanOf(studentT(1))  #133 (line in Coconut source)



def test_invalid_parameters():  #136 (line in Coconut source)
    assert isLeft(normalDistrErr(0, -1))  #137 (line in Coconut source)
    with pytest.raises(Exception):  #138 (line in Coconut source)
        betaDistr(-1, 2)  #139 (line in Coconut source)
    assert meanOf(improperBetaDistr(0.5, 0.5)) == 0.5  #140 (line in Coconut source)
    with pytest.raises(Exception):  #141 (line in Coconut source)
        quantile(standard, 1.5)  #142 (line in Coconut source)



def test_tails():  #145 (line in Coconut source)
    assert cumulative(standard, -30) == near(4.906713927148187e-198)  #146 (line in Coconut source)
    assert complCumulative(gammaDistr(1, 1), 50) == near(math.exp(-50))  #147 (line in Coconut source)
    assert complQuantile(standard, 1e-20) == near(9.262340089798408)  #148 (line in Coconut source)



def test_from_sample():  #151 (line in Coconut source)
    assert fromSample(standard, xs_a) == Just(normalDistr(S.mean(xs_a), math.sqrt(S.variance(xs_a))))  #152 (line in Coconut source)
    assert fromSample(exponential(1), xs_a) == Just(exponential(1 / S.mean(xs_a)))  #153 (line in Coconut source)
    assert fromSample(standard, []) == Nothing()  #154 (line in Coconut source)



def test_your_own_distribution():  #157 (line in Coconut source)
# only what's needed: the rest is found from it
    class Triangle(_coconut.collections.namedtuple("Triangle", ()), ContDistr):  #159 (line in Coconut source)
        __slots__ = ()  #159 (line in Coconut source)
        _coconut_is_data = True  #159 (line in Coconut source)
        __match_args__ = ()  #159 (line in Coconut source)
        __add__ = _coconut.data_add  # type: _coconut.typing.Any  #159 (line in Coconut source)
        __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #159 (line in Coconut source)
        __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #159 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #159 (line in Coconut source)
        def __eq__(self, other):  #159 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #159 (line in Coconut source)
        def __hash__(self):  #159 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #159 (line in Coconut source)
        if not TYPE_CHECKING:  #159 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #159 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #159 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #159 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #159 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #159 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #159 (line in Coconut source)

        def __cumulative__(self, x):  #160 (line in Coconut source)
            return min(1.0, max(0.0, x))**2  #160 (line in Coconut source)

        def __density__(self, x):  #161 (line in Coconut source)
            return 2 * x if 0 <= x <= 1 else 0.0  #161 (line in Coconut source)

        @_coconut_tco  #162 (line in Coconut source)
        def __quantile__(self, p):  #162 (line in Coconut source)
            return _coconut_tail_call_of(math.sqrt)(p)  #162 (line in Coconut source)


    class Coin(_coconut.typing.NamedTuple("Coin", [("p", 'float')]), DiscreteDistr):  #164 (line in Coconut source)
        __slots__ = ()  #164 (line in Coconut source)
        _coconut_is_data = True  #164 (line in Coconut source)
        __match_args__ = ('p',)  #164 (line in Coconut source)
        __add__ = _coconut.data_add  # type: _coconut.typing.Any  #164 (line in Coconut source)
        __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #164 (line in Coconut source)
        __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #164 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #164 (line in Coconut source)
        def __eq__(self, other):  #164 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #164 (line in Coconut source)
        def __hash__(self):  #164 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #164 (line in Coconut source)
        if not TYPE_CHECKING:  #164 (line in Coconut source)
            p: float  #164 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #164 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #164 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #164 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #164 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #164 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (p,) = _coconut.data_field_getters(1)  #164 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #164 (line in Coconut source)

        def __probability__(self, k):  #165 (line in Coconut source)
            return [1 - self.p, self.p][k] if k in (0, 1) else 0.0  #165 (line in Coconut source)

        def __cumulative__(self, x):  #166 (line in Coconut source)
            return 0.0 if x < 0 else 1 - self.p if x < 1 else 1.0  #166 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"float": lambda: float}, data_fields=('p',))  #166 (line in Coconut source)

    assert complCumulative(Triangle(), 0.5) == 0.75  #168 (line in Coconut source)
    assert logDensity(Triangle(), 0.5) == 0  #169 (line in Coconut source)
    gen = unIO(create)  #170 (line in Coconut source)
    assert 0 <= unIO(genContVar(Triangle(), gen)) <= 1  #171 (line in Coconut source)
    assert logProbability(Coin(0.25), 1) == near(math.log(0.25))  #172 (line in Coconut source)



def test_samples():  #175 (line in Coconut source)
    assert S.mean(xs_a) == S.welfordMean(xs_a) == near(3.533333333333333)  #176 (line in Coconut source)
    assert S.meanVariance(xs_a) == near((3.533333333333333, 1.6388888888888886))  #177 (line in Coconut source)
    assert S.varianceUnbiased(xs_a) == near(1.9666666666666663)  #178 (line in Coconut source)
    assert S.stdDev(xs_a) == near(math.sqrt(1.9666666666666663))  #179 (line in Coconut source)
    assert S.skewness(xs_a) == near(0.1741618706083807)  #180 (line in Coconut source)
    assert S.kurtosis(xs_a) == near(-1.1291762137316863)  #181 (line in Coconut source)
    assert S.harmonicMean(xs_a) == near(3.052462732998662)  #182 (line in Coconut source)
    assert S.geometricMean(xs_a) == near(3.290884843427439)  #183 (line in Coconut source)
    assert S.fastVariance(xs_a) == near(S.variance(xs_a))  #184 (line in Coconut source)
    assert S.expectation((_coconut_complex_partial(_coconut.operator.pow, {1: 2}, 2, ())), [1.0, 2.0]) == 2.5  #185 (line in Coconut source)
    assert S.meanWeighted([(1.0, 3.0), (5.0, 1.0)]) == 2  #186 (line in Coconut source)
    assert powersVariance(powers(2, xs_a)) == near(S.variance(xs_a))  #187 (line in Coconut source)
    assert S.covariance2(xs_a, xs_d) == near(S.covariance(pairs))  #188 (line in Coconut source)
    assert standardize([1.0, 2.0, 3.0]) == Just(near((-1, 0, 1)))  #189 (line in Coconut source)
    assert standardize([1.0, 1.0]) == Nothing()  #190 (line in Coconut source)



def test_functions():  #193 (line in Coconut source)
    assert minMax(xs_a) == (1.9, 5.6)  #194 (line in Coconut source)
    assert list(map(nextHighestPowerOfTwo, [1, 5, 8, 1000])) == [1, 8, 8, 1024]  #195 (line in Coconut source)
    assert sorted(partialSort(2, xs_a)[:2]) == [1.9, 2.1]  #196 (line in Coconut source)
    assert histogram(5, [1.0, 2.0, 3.0, 4.0, 5.0, 5.0])[1] == (1, 1, 1, 1, 2)  #197 (line in Coconut source)



def test_quantiles():  #200 (line in Coconut source)
    assert quantiles(s, [1, 2, 3], 4, xs_a) == near((2.425, 3.6, 4.25))  #201 (line in Coconut source)
    assert quantiles(medianUnbiased, [1,], 4, xs_a) == near((2.0833333333333335,))  #202 (line in Coconut source)
    assert median(hazen, xs_a) == near(3.6)  #203 (line in Coconut source)
    assert midspread(s, 4, xs_a) == near(1.825)  #204 (line in Coconut source)



def test_correlation():  #207 (line in Coconut source)
    assert pearson(pairs) == pearson2(xs_a, xs_d) == near(0.9137108677193027)  #208 (line in Coconut source)
    assert spearman(pairs) == spearman2(xs_a, xs_d) == near(0.8857142857142858)  #209 (line in Coconut source)
    assert kendall(pairs) == near(0.7333333333333333)  #210 (line in Coconut source)
    assert kendall([(1, 2), (1, 3), (2, 2), (3, 5), (3, 5), (4, 1)]) == near(0)  #211 (line in Coconut source)
    r = 0.9137108677193027  #212 (line in Coconut source)
    assert toRowLists(pearsonMatByRow(fromRows([xs_a, xs_d]))) == [near([1, r]), near([r, 1])]  #213 (line in Coconut source)



def test_autocorrelation():  #216 (line in Coconut source)
    assert autocovariance([1.0, 2.0, 3.0, 4.0]) == near((1.25, 0.3125, -0.375))  #217 (line in Coconut source)
    assert autocorrelation([1.0, 2.0, 3.0, 4.0])[0] == near((1, 0.25, -0.3))  #218 (line in Coconut source)



def test_transforms():  #221 (line in Coconut source)
    xs = [1.0, 2.0, 3.0, 5.0]  #222 (line in Coconut source)
    assert fft(xs) == near((11, -2 + 3j, -3, -2 - 3j))  #223 (line in Coconut source)
    assert ifft(fft(xs)) == near(tuple(xs))  #224 (line in Coconut source)
# idct(dct(xs)) is 2n * xs, as in Haskell
    assert idct(dct(xs)) == near(tuple((8 * x for x in xs)))  #226 (line in Coconut source)
    with pytest.raises(Exception):  #227 (line in Coconut source)
        fft([1.0, 2.0, 3.0])  #228 (line in Coconut source)



def test_matrices():  #231 (line in Coconut source)
    m = fromRows([[1.0, 2.0], [3.0, 4.0], [5.0, 7.0]])  #232 (line in Coconut source)
    q, r = qr(m)  #233 (line in Coconut source)
    assert dimension(m) == (3, 2)  #234 (line in Coconut source)
    assert toRowLists(q @ r) == [near([1, 2]), near([3, 4]), near([5, 7])]  #235 (line in Coconut source)
    assert toRowLists(transpose(q) @ q) == [near([1, 0]), near([0, 1])]  #236 (line in Coconut source)
    assert multiplyV(m, [1.0, -1.0]) == (-1, -1, -2)  #237 (line in Coconut source)
    assert toRowLists(power(fromRows([[1.0, 1.0], [1.0, 0.0]]), 10)) == [[89, 55], [55, 34]]  #238 (line in Coconut source)



def test_t_tests():  #241 (line in Coconut source)
    result = lambda t: (t.x.testStatistics, pValue(t.x.testSignificance))  #242 (line in Coconut source)
    assert result(studentTTest(SamplesDiffer(), xs_a, xs_b)) == near((-2.8725384175373647, 0.015172466566304877))  #243 (line in Coconut source)
    welch = T.cast(T.Any, welchTTest(SamplesDiffer(), xs_a, xs_b))  #244 (line in Coconut source)
    assert result(welch) == near((-2.830935160400806, 0.01805367523669513))  #245 (line in Coconut source)
    assert welch.x.testDistribution.studentTndf == near(9.862779396763242)  #246 (line in Coconut source)
    assert result(pairedTTest(AGreater(), pairs)) == near((0.500767067697219, 0.3188979552523284))  #247 (line in Coconut source)
    assert studentTTest(SamplesDiffer(), [1.0,], xs_b) == Nothing()  #248 (line in Coconut source)
    assert [isSignificant(mkPValue(p), welch.x) for p in (0.05, 0.01)] == [Significant(), NotSignificant()]  #249 (line in Coconut source)



def test_rank_tests():  #252 (line in Coconut source)
    wilcoxon = lambda test: pValue(wilcoxonMatchedPairTest(test, pairs).testSignificance)  #253 (line in Coconut source)
    assert [wilcoxon(SamplesDiffer()), wilcoxon(AGreater())] == near([0.6875, 0.34375])  #254 (line in Coconut source)
    assert mannWhitneyU(xs_a, xs_b) == (4, 38)  #255 (line in Coconut source)
# its p-values are 0.014, for either way, and 0.007, for b's being greater
    found = [mannWhitneyUtest(t, mkPValue(p), xs_a, xs_b) for t, p in [  #257 (line in Coconut source)
        (SamplesDiffer(), 0.02), (SamplesDiffer(), 0.01), (BGreater(), 0.01), (AGreater(), 0.5)]]  #258 (line in Coconut source)
    assert found == [Just(Significant()), Just(NotSignificant()), Just(Significant()), Just(NotSignificant())]  #260 (line in Coconut source)
# (from tables)
    critical = [  #262 (line in Coconut source)
        mannWhitneyUCriticalValue(sizes, mkPValue(p))  #263 (line in Coconut source)
        for sizes, p in [((20, 20), 0.05), ((5, 5), 0.025), ((2, 2), 0.05)]]  #264 (line in Coconut source)
    assert critical == [Just(138), Just(2), Nothing()]  #266 (line in Coconut source)
    assert [wilcoxonMatchedPairCriticalValue(n, mkPValue(0.05)) for n in (4, 5, 10, 20)] == [  #267 (line in Coconut source)
        Nothing(), Just(0), Just(10), Just(60)]  #268 (line in Coconut source)
    kruskal = T.cast(T.Any, kruskalWallisTest([xs_a, xs_b, xs_c])).x  #270 (line in Coconut source)
    assert (kruskal.testStatistics, pValue(kruskal.testSignificance)) == near((3.224812030075192, 0.19940725957165722))  #271 (line in Coconut source)



def test_other_tests():  #274 (line in Coconut source)
    result = lambda t: (t.x.testStatistics, pValue(t.x.testSignificance))  #275 (line in Coconut source)
    assert result(chi2test(0, [(10, 15.0), (20, 25.0), (30, 25.0), (40, 35.0)])) == near(  #276 (line in Coconut source)
        (4.380952380952381, 0.2231580559564996))  #277 (line in Coconut source)
    assert result(kolmogorovSmirnovTest(normalDistr(4, 1.5), xs_a)) == near(  #279 (line in Coconut source)
        (0.23069608150119753, 0.8429372996555707), rel=1e-6)  #280 (line in Coconut source)
    same = T.cast(T.Any, kolmogorovSmirnovTest2(xs_a, xs_a))  #282 (line in Coconut source)
    assert pValue(same.x.testSignificance) == 1  #283 (line in Coconut source)
    def _coconut_lambda_0(t: T.Any):  #284 (line in Coconut source)
        return (t.x.testStatistics, pValue(t.x.testSignificance))  #284 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"T": lambda: T})  #284 (line in Coconut source)



    right = _coconut_lambda_0  #284 (line in Coconut source)
    assert right(bartlettTest([xs_a, xs_b, xs_c])) == near((9.274935320514093, 0.009682185191394962))  #285 (line in Coconut source)
    assert right(levenesTest(ByMedian(), [xs_a, xs_b, xs_c])) == near((17.65531006435059, 8.939263796940396e-05))  #286 (line in Coconut source)
    assert right(levenesTest(ByMean(), [xs_a, xs_b, xs_c])) == near((19.798382281296615, 4.7050442455877084e-05))  #287 (line in Coconut source)
    assert not isLeft(levenesTest(Trimmed(0.1), [xs_a, xs_b, xs_c]))  #288 (line in Coconut source)
    assert bartlettTest([xs_a,]) == Left("At least two groups are required for Bartlett's test.")  #289 (line in Coconut source)
    assert isLeft(levenesTest(ByMean(), [[1.0, 1.0], [2.0, 2.0]]))  #290 (line in Coconut source)



def test_confidence_intervals():  #293 (line in Coconut source)
    assert (_coconut_op_Ub1)(2.0, 0.1) == Estimate(2.0, NormalErr(0.1))  #294 (line in Coconut source)
    assert read(show((_coconut_op_Ub1)(2.0, 0.1)), Estimate) == (_coconut_op_Ub1)(2.0, 0.1)  #295 (line in Coconut source)
    assert confidenceInterval(poissonCI(cl95, 10)) == near((4.795388696132436, 18.390356042017775), rel=1e-6)  #296 (line in Coconut source)
    assert confidenceInterval(binomialCI(cl95, 10, 3)) == near((0.06673951117773448, 0.6524528500599972))  #297 (line in Coconut source)



def test_regression():  #300 (line in Coconut source)
    xs, ys = [1.0, 2.0, 3.0, 4.0], [0.0, 1.0, 1.0, 3.0]  #301 (line in Coconut source)
    coefficients, r2 = olsRegress([xs, ys], [2 * x - 3 * y + 5 for x, y in zip(xs, ys)])  #302 (line in Coconut source)
    assert coefficients == near((2, -3, 5))  #303 (line in Coconut source)
    assert r2 == near(1)  #304 (line in Coconut source)
# (there's no variance to account for)
    assert olsRegress([xs,], [2, 2, 2, 2])[1] != olsRegress([xs,], [2, 2, 2, 2])[1]  #306 (line in Coconut source)
    gen = unIO(create)  #307 (line in Coconut source)
    estimates, _ = unIO(bootstrapRegress(gen, 50, cl95, olsRegress, [xs_b,], [3 * x for x in xs_b]))  #308 (line in Coconut source)
    assert [e.estPoint for e in estimates] == pytest.approx([3, 0], abs=1e-9)  #309 (line in Coconut source)
    low, high = confidenceInterval(estimates[0])  #310 (line in Coconut source)
    assert (low, high) == pytest.approx((3, 3), abs=1e-6)  #311 (line in Coconut source)
    with pytest.raises(Exception, match="mismatch"):  #312 (line in Coconut source)
        olsRegress([[1.0,],], [1.0, 2.0])  #313 (line in Coconut source)



def test_resampling():  #316 (line in Coconut source)
    without = [[*xs_a[:i], *xs_a[i + 1:]] for i in range(6)]  #317 (line in Coconut source)
    ests = [Mean(), Variance(), VarianceUnbiased(), StdDev(), Function(max)]  #318 (line in Coconut source)
    assert [jackknife(e, xs_a) for e in ests] == [near(tuple((estimate(e, xs) for xs in without))) for e in ests]  #319 (line in Coconut source)
    results = unIO(resample(unIO(create), [Mean(), StdDev()], 500, xs_a))  #320 (line in Coconut source)
    assert [len(b.resamples) for _, b in results] == [500, 500]  #321 (line in Coconut source)
    bca = bootstrapBCA(cl95, xs_a, results)[0]  #322 (line in Coconut source)
    low, high = confidenceInterval(bca)  #323 (line in Coconut source)
    assert bca.estPoint == S.mean(xs_a)  #324 (line in Coconut source)
    assert 2.2 < low < 3 < 4 < high < 4.9  #325 (line in Coconut source)
    low1, high1 = confidenceInterval(basicBootstrap(cl95, results[0][1]))  #326 (line in Coconut source)
    assert 2.2 < low1 < 3 < 4 < high1 < 4.9  #327 (line in Coconut source)



def test_density_estimates():  #330 (line in Coconut source)
    gen = unIO(create)  #331 (line in Coconut source)
    xs = [unIO(genContVar(standard, gen)) for _ in range(500)]  #332 (line in Coconut source)
    points, heights = kde(64, xs)  #333 (line in Coconut source)
    step = points[1] - points[0]  #334 (line in Coconut source)
    assert len(points) == len(heights) == 64  #335 (line in Coconut source)
    assert sum(heights) * step == near(1, rel=0.05)  #336 (line in Coconut source)
    assert max(heights) == near(density(standard, 0), rel=0.2)  #337 (line in Coconut source)
    points1, heights1 = gaussianPDF(50, xs)  #338 (line in Coconut source)
    assert sum(heights1) * (points1.fromPoints[1] - points1.fromPoints[0]) == near(1, rel=0.01)  #339 (line in Coconut source)



def test_generating():  #342 (line in Coconut source)
    gen = unIO(create)  #343 (line in Coconut source)
    mean_of = lambda act: S.mean([unIO(act) for _ in range(2000)])  #344 (line in Coconut source)
    assert [mean_of(genDiscreteVar(d, gen)) for d in (poisson(3), poisson(40), negativeBinomial(3, 0.4), binomial(9, 0.4))] == near(  #345 (line in Coconut source)
        [3, 40, 4.5, 3.6], rel=0.1)  #346 (line in Coconut source)
    d = gammaDistr(2, 3)  #348 (line in Coconut source)
    assert mean_of(genContVar(d, gen)) == near(6, rel=0.1)  #349 (line in Coconut source)
    assert stdDev(d) == near(math.sqrt(18))  #350 (line in Coconut source)
