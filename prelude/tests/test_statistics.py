#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5fa541f4

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../prelude-source/tests/test_statistics.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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

import math  #1 (line in Coconut source)
if TYPE_CHECKING:  #2 (line in Coconut source)
    import typing as T  #2 (line in Coconut source)
else:  #2 (line in Coconut source)
    try:  #2 (line in Coconut source)
        T = _coconut.typing  #2 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #2 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #2 (line in Coconut source)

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
from prelude.Statistics.Correlation.Kendall import kendall  #17 (line in Coconut source)
from prelude.Statistics.Distribution import ContDistr  #18 (line in Coconut source)
from prelude.Statistics.Distribution import DiscreteDistr  #18 (line in Coconut source)
from prelude.Statistics.Distribution import complCumulative  #18 (line in Coconut source)
from prelude.Statistics.Distribution import complQuantile  #18 (line in Coconut source)
from prelude.Statistics.Distribution import cumulative  #18 (line in Coconut source)
from prelude.Statistics.Distribution import density  #18 (line in Coconut source)
from prelude.Statistics.Distribution import entropy  #18 (line in Coconut source)
from prelude.Statistics.Distribution import fromSample  #18 (line in Coconut source)
from prelude.Statistics.Distribution import genContVar  #18 (line in Coconut source)
from prelude.Statistics.Distribution import genDiscreteVar  #18 (line in Coconut source)
from prelude.Statistics.Distribution import logDensity  #18 (line in Coconut source)
from prelude.Statistics.Distribution import logProbability  #18 (line in Coconut source)
from prelude.Statistics.Distribution import maybeMean  #18 (line in Coconut source)
from prelude.Statistics.Distribution import maybeVariance  #18 (line in Coconut source)
from prelude.Statistics.Distribution import probability  #18 (line in Coconut source)
from prelude.Statistics.Distribution import quantile  #18 (line in Coconut source)
from prelude.Statistics.Distribution import stdDev  #18 (line in Coconut source)
from prelude.Statistics.Distribution import variance  #18 (line in Coconut source)
from prelude.Statistics.Distribution import mean as meanOf  #36 (line in Coconut source)
from prelude.Statistics.Distribution.Beta import betaDistr  #37 (line in Coconut source)
from prelude.Statistics.Distribution.Beta import improperBetaDistr  #37 (line in Coconut source)
from prelude.Statistics.Distribution.Binomial import binomial  #38 (line in Coconut source)
from prelude.Statistics.Distribution.CauchyLorentz import cauchyDistribution  #39 (line in Coconut source)
from prelude.Statistics.Distribution.ChiSquared import chiSquared  #40 (line in Coconut source)
from prelude.Statistics.Distribution.DiscreteUniform import discreteUniformAB  #41 (line in Coconut source)
from prelude.Statistics.Distribution.Exponential import exponential  #42 (line in Coconut source)
from prelude.Statistics.Distribution.FDistribution import fDistribution  #43 (line in Coconut source)
from prelude.Statistics.Distribution.Gamma import gammaDistr  #44 (line in Coconut source)
from prelude.Statistics.Distribution.Geometric import geometric  #45 (line in Coconut source)
from prelude.Statistics.Distribution.Geometric import geometric0  #45 (line in Coconut source)
from prelude.Statistics.Distribution.Hypergeometric import hypergeometric  #46 (line in Coconut source)
from prelude.Statistics.Distribution.Laplace import laplace  #47 (line in Coconut source)
from prelude.Statistics.Distribution.Lognormal import lognormalDistr  #48 (line in Coconut source)
from prelude.Statistics.Distribution.NegativeBinomial import negativeBinomial  #49 (line in Coconut source)
from prelude.Statistics.Distribution.Normal import normalDistr  #50 (line in Coconut source)
from prelude.Statistics.Distribution.Normal import normalDistrErr  #50 (line in Coconut source)
from prelude.Statistics.Distribution.Normal import standard  #50 (line in Coconut source)
from prelude.Statistics.Distribution.Poisson import poisson  #51 (line in Coconut source)
from prelude.Statistics.Distribution.StudentT import studentT  #52 (line in Coconut source)
from prelude.Statistics.Distribution.StudentT import studentTUnstandardized  #52 (line in Coconut source)
from prelude.Statistics.Distribution.Transform import scaleAround  #53 (line in Coconut source)
from prelude.Statistics.Distribution.Uniform import uniformDistr  #54 (line in Coconut source)
from prelude.Statistics.Distribution.Weibull import weibullDistr  #55 (line in Coconut source)
from prelude.Statistics.Function import minMax  #56 (line in Coconut source)
from prelude.Statistics.Function import nextHighestPowerOfTwo  #56 (line in Coconut source)
from prelude.Statistics.Function import partialSort  #56 (line in Coconut source)
from prelude.Statistics.Matrix import dimension  #57 (line in Coconut source)
from prelude.Statistics.Matrix import fromRows  #57 (line in Coconut source)
from prelude.Statistics.Matrix import multiplyV  #57 (line in Coconut source)
from prelude.Statistics.Matrix import power  #57 (line in Coconut source)
from prelude.Statistics.Matrix import toRowLists  #57 (line in Coconut source)
from prelude.Statistics.Matrix import transpose  #57 (line in Coconut source)
from prelude.Statistics.Matrix.Algorithms import qr  #65 (line in Coconut source)
from prelude.Statistics.Quantile import hazen  #66 (line in Coconut source)
from prelude.Statistics.Quantile import median  #66 (line in Coconut source)
from prelude.Statistics.Quantile import medianUnbiased  #66 (line in Coconut source)
from prelude.Statistics.Quantile import midspread  #66 (line in Coconut source)
from prelude.Statistics.Quantile import quantiles  #66 (line in Coconut source)
from prelude.Statistics.Quantile import s  #66 (line in Coconut source)
from prelude.Statistics.Regression import bootstrapRegress  #74 (line in Coconut source)
from prelude.Statistics.Regression import olsRegress  #74 (line in Coconut source)
from prelude.Statistics.Resampling import Function  #75 (line in Coconut source)
from prelude.Statistics.Resampling import Mean  #75 (line in Coconut source)
from prelude.Statistics.Resampling import StdDev  #75 (line in Coconut source)
from prelude.Statistics.Resampling import Variance  #75 (line in Coconut source)
from prelude.Statistics.Resampling import VarianceUnbiased  #75 (line in Coconut source)
from prelude.Statistics.Resampling import estimate  #75 (line in Coconut source)
from prelude.Statistics.Resampling import jackknife  #75 (line in Coconut source)
from prelude.Statistics.Resampling import resample  #75 (line in Coconut source)
from prelude.Statistics.Resampling.Bootstrap import basicBootstrap  #78 (line in Coconut source)
from prelude.Statistics.Resampling.Bootstrap import bootstrapBCA  #78 (line in Coconut source)
import prelude.Statistics.Sample as S  #79 (line in Coconut source)
from prelude.Statistics.Sample.Histogram import histogram  #80 (line in Coconut source)
from prelude.Statistics.Sample.KernelDensity import kde  #81 (line in Coconut source)
from prelude.Statistics.Sample.KernelDensity.Simple import gaussianPDF  #82 (line in Coconut source)
from prelude.Statistics.Sample.Normalize import standardize  #83 (line in Coconut source)
from prelude.Statistics.Sample.Powers import powers  #84 (line in Coconut source)
from prelude.Statistics.Sample.Powers import variance as powersVariance  #85 (line in Coconut source)
from prelude.Statistics.Test.Bartlett import bartlettTest  #86 (line in Coconut source)
from prelude.Statistics.Test.ChiSquared import chi2test  #87 (line in Coconut source)
from prelude.Statistics.Test.KolmogorovSmirnov import kolmogorovSmirnovTest  #88 (line in Coconut source)
from prelude.Statistics.Test.KolmogorovSmirnov import kolmogorovSmirnovTest2  #88 (line in Coconut source)
from prelude.Statistics.Test.KruskalWallis import kruskalWallisTest  #92 (line in Coconut source)
from prelude.Statistics.Test.Levene import levenesTest  #93 (line in Coconut source)
from prelude.Statistics.Test.Levene import Mean as ByMean  #94 (line in Coconut source)
from prelude.Statistics.Test.Levene import Median as ByMedian  #94 (line in Coconut source)
from prelude.Statistics.Test.Levene import Trimmed  #94 (line in Coconut source)
from prelude.Statistics.Test.MannWhitneyU import mannWhitneyU  #95 (line in Coconut source)
from prelude.Statistics.Test.MannWhitneyU import mannWhitneyUCriticalValue  #95 (line in Coconut source)
from prelude.Statistics.Test.MannWhitneyU import mannWhitneyUtest  #95 (line in Coconut source)
from prelude.Statistics.Test.StudentT import pairedTTest  #100 (line in Coconut source)
from prelude.Statistics.Test.StudentT import studentTTest  #100 (line in Coconut source)
from prelude.Statistics.Test.StudentT import welchTTest  #100 (line in Coconut source)
from prelude.Statistics.Test.Types import AGreater  #101 (line in Coconut source)
from prelude.Statistics.Test.Types import BGreater  #101 (line in Coconut source)
from prelude.Statistics.Test.Types import NotSignificant  #101 (line in Coconut source)
from prelude.Statistics.Test.Types import SamplesDiffer  #101 (line in Coconut source)
from prelude.Statistics.Test.Types import Significant  #101 (line in Coconut source)
from prelude.Statistics.Test.Types import isSignificant  #101 (line in Coconut source)
from prelude.Statistics.Test.WilcoxonT import wilcoxonMatchedPairCriticalValue  #104 (line in Coconut source)
from prelude.Statistics.Test.WilcoxonT import wilcoxonMatchedPairTest  #104 (line in Coconut source)
from prelude.Statistics.Transform import dct  #108 (line in Coconut source)
from prelude.Statistics.Transform import fft  #108 (line in Coconut source)
from prelude.Statistics.Transform import idct  #108 (line in Coconut source)
from prelude.Statistics.Transform import ifft  #108 (line in Coconut source)
from prelude.Statistics.Types import _coconut_op_Ub1  #109 (line in Coconut source)
from prelude.Statistics.Types import Estimate  #110 (line in Coconut source)
from prelude.Statistics.Types import NormalErr  #110 (line in Coconut source)
from prelude.Statistics.Types import cl95  #110 (line in Coconut source)
from prelude.Statistics.Types import confidenceInterval  #110 (line in Coconut source)
from prelude.Statistics.Types import mkPValue  #110 (line in Coconut source)
from prelude.Statistics.Types import pValue  #110 (line in Coconut source)
from prelude.System.Random.MWC import create  #118 (line in Coconut source)

# (the expected numbers are SciPy's)

xs_a = [2.1, 3.4, 1.9, 5.6, 4.4, 3.8]  #122 (line in Coconut source)
xs_b = [4.5, 6.1, 5.0, 7.2, 3.9, 6.6, 5.8]  #123 (line in Coconut source)
xs_c = [1.0, 9.5, 3.2, 7.7, 0.4, 8.8]  #124 (line in Coconut source)
xs_d = [2.0, 3.1, 2.5, 5.0, 4.9, 3.0]  #125 (line in Coconut source)
pairs = list(zip(xs_a, xs_d))  #126 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def near(x, rel=1e-10):  #129 (line in Coconut source)
    return _coconut_tail_call_of(pytest.approx)(x, rel=rel, abs=1e-13)  #129 (line in Coconut source)



continuous = [  #132 (line in Coconut source)
    betaDistr(2, 3),  #133 (line in Coconut source)
    cauchyDistribution(1, 2),  #134 (line in Coconut source)
    chiSquared(5),  #135 (line in Coconut source)
    exponential(2.5),  #136 (line in Coconut source)
    fDistribution(3, 7),  #137 (line in Coconut source)
    gammaDistr(0.3, 2),  #138 (line in Coconut source)
    laplace(1, 2),  #139 (line in Coconut source)
    lognormalDistr(0.5, 0.8),  #140 (line in Coconut source)
    normalDistr(3, 2),  #141 (line in Coconut source)
    studentT(3.5),  #142 (line in Coconut source)
    uniformDistr(-1, 4), weibullDistr(1.5, 2), scaleAround(5, 2, gammaDistr(2, 1)),  #143 (line in Coconut source)
    studentTUnstandardized(4, 1, 2)]  #144 (line in Coconut source)
discrete = [  #146 (line in Coconut source)
    binomial(10, 0.3),  #147 (line in Coconut source)
    binomial(5, 1),  #148 (line in Coconut source)
    discreteUniformAB(2, 9),  #149 (line in Coconut source)
    geometric(0.3),  #150 (line in Coconut source)
    geometric0(0.3),  #151 (line in Coconut source)
    hypergeometric(5, 20, 7), negativeBinomial(2.5, 0.4), poisson(4)]  #152 (line in Coconut source)


@pytest.mark.parametrize("d", continuous, ids=repr)  #156 (line in Coconut source)
def test_continuous_distributions(d):  #157 (line in Coconut source)
    ps = [0.001, 0.2, 0.5, 0.9]  #158 (line in Coconut source)
    xs = [quantile(d, p) for p in ps]  #159 (line in Coconut source)
    assert [cumulative(d, x) for x in xs] == near(ps)  #160 (line in Coconut source)
    assert [complCumulative(d, x) for x in xs] == near([1 - p for p in ps])  #161 (line in Coconut source)
    assert [complQuantile(d, 1 - p) for p in ps] == near(xs, rel=1e-8)  #162 (line in Coconut source)
    assert [math.log(density(d, x)) for x in xs] == near([logDensity(d, x) for x in xs])  #163 (line in Coconut source)
    # the density is the derivative of the probability
    h = 1e-5  #165 (line in Coconut source)
    slopes = [(cumulative(d, x + h) - cumulative(d, x - h)) / (2 * h) for x in xs[1:]]  #166 (line in Coconut source)
    assert slopes == near([density(d, x) for x in xs[1:]], rel=1e-4)  #167 (line in Coconut source)



@pytest.mark.parametrize("d", discrete, ids=repr)  #170 (line in Coconut source)
def test_discrete_distributions(d):  #171 (line in Coconut source)
    ps = [probability(d, k) for k in range(200)]  #172 (line in Coconut source)
    assert sum(ps) == near(1)  #173 (line in Coconut source)
    assert sum((k * p for k, p in enumerate(ps))) == near(meanOf(d))  #174 (line in Coconut source)
    assert sum(((k - meanOf(d))**2 * p for k, p in enumerate(ps))) == near(  #175 (line in Coconut source)
        variance(d), rel=1e-9)  #176 (line in Coconut source)
    assert sum((-p * math.log(p) for p in ps if p > 0)) == near(entropy(d), rel=1e-9)  #178 (line in Coconut source)
    assert [cumulative(d, k) for k in range(20)] == near((list)(_coconut_iter_getitem(scan((_coconut.operator.add), ps), _coconut.slice(None, 20))))  #179 (line in Coconut source)
    assert (  #180 (line in Coconut source)
        [cumulative(d, k + 0.5) + complCumulative(d, k + 0.5) for k in range(20)]  #181 (line in Coconut source)
        == near([1,] * 20))  #182 (line in Coconut source)
    assert probability(d, -1) == 0  #184 (line in Coconut source)
    assert [math.exp(logProbability(d, k)) for k in range(10)] == near(ps[:10])  #185 (line in Coconut source)



@pytest.mark.parametrize("d", [*continuous, *discrete], ids=repr)  #188 (line in Coconut source)
def test_show_read_distributions(d):  #189 (line in Coconut source)
    assert read(show(d)) == d  #190 (line in Coconut source)



def test_moments_that_do_not_exist():  #193 (line in Coconut source)
    assert maybeMean(cauchyDistribution(0, 1)) == Nothing()  #194 (line in Coconut source)
    assert maybeMean(studentT(1)) == Nothing()  #195 (line in Coconut source)
    assert maybeVariance(studentT(2)) == Nothing()  #196 (line in Coconut source)
    assert maybeVariance(studentT(3)) == Just(near(3))  #197 (line in Coconut source)
    assert maybeMean(fDistribution(3, 2)) == Nothing()  #198 (line in Coconut source)
    with pytest.raises(Exception, match="mean"):  #199 (line in Coconut source)
        meanOf(studentT(1))  #200 (line in Coconut source)



def test_invalid_parameters():  #203 (line in Coconut source)
    assert isLeft(normalDistrErr(0, -1))  #204 (line in Coconut source)
    with pytest.raises(Exception):  #205 (line in Coconut source)
        betaDistr(-1, 2)  #206 (line in Coconut source)
    assert meanOf(improperBetaDistr(0.5, 0.5)) == 0.5  #207 (line in Coconut source)
    with pytest.raises(Exception):  #208 (line in Coconut source)
        quantile(standard, 1.5)  #209 (line in Coconut source)



def test_tails():  #212 (line in Coconut source)
    assert cumulative(standard, -30) == near(4.906713927148187e-198)  #213 (line in Coconut source)
    assert complCumulative(gammaDistr(1, 1), 50) == near(math.exp(-50))  #214 (line in Coconut source)
    assert complQuantile(standard, 1e-20) == near(9.262340089798408)  #215 (line in Coconut source)



def test_from_sample():  #218 (line in Coconut source)
    assert fromSample(standard, xs_a) == Just(  #219 (line in Coconut source)
        normalDistr(S.mean(xs_a), math.sqrt(S.variance(xs_a))))  #220 (line in Coconut source)
    assert fromSample(exponential(1), xs_a) == Just(exponential(1 / S.mean(xs_a)))  #222 (line in Coconut source)
    assert fromSample(standard, []) == Nothing()  #223 (line in Coconut source)



def test_your_own_distribution():  #226 (line in Coconut source)
    # only what's needed: the rest is found from it
    class Triangle(_coconut.collections.namedtuple("Triangle", ()), ContDistr):  #228 (line in Coconut source)
        __slots__ = ()  #228 (line in Coconut source)
        _coconut_is_data = True  #228 (line in Coconut source)
        __match_args__ = ()  #228 (line in Coconut source)
        __add__ = _coconut.data_add  # type: _coconut.typing.Any  #228 (line in Coconut source)
        __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #228 (line in Coconut source)
        __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #228 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #228 (line in Coconut source)
        def __eq__(self, other):  #228 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #228 (line in Coconut source)
        def __hash__(self):  #228 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #228 (line in Coconut source)
        if not TYPE_CHECKING:  #228 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #228 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #228 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #228 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #228 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #228 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #228 (line in Coconut source)
            __reduce_ex__ = _coconut.object.__reduce_ex__  #228 (line in Coconut source)
            __reversed__ = _coconut.data_reversed  #228 (line in Coconut source)
            __iter_getitem__ = None  #228 (line in Coconut source)

        def __cumulative__(self, x):  #229 (line in Coconut source)
            return min(1.0, max(0.0, x))**2  #229 (line in Coconut source)

        def __density__(self, x):  #230 (line in Coconut source)
            return 2 * x if 0 <= x <= 1 else 0.0  #230 (line in Coconut source)

        @_coconut_tco  #231 (line in Coconut source)
        def __quantile__(self, p):  #231 (line in Coconut source)
            return _coconut_tail_call_of(math.sqrt)(p)  #231 (line in Coconut source)


    class Coin(_coconut.NamedTuple("Coin", [("p", 'float')]), DiscreteDistr):  #233 (line in Coconut source)
        __slots__ = ()  #233 (line in Coconut source)
        _coconut_is_data = True  #233 (line in Coconut source)
        __match_args__ = ('p',)  #233 (line in Coconut source)
        __add__ = _coconut.data_add  # type: _coconut.typing.Any  #233 (line in Coconut source)
        __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #233 (line in Coconut source)
        __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #233 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #233 (line in Coconut source)
        def __eq__(self, other):  #233 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #233 (line in Coconut source)
        def __hash__(self):  #233 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #233 (line in Coconut source)
        if not TYPE_CHECKING:  #233 (line in Coconut source)
            p: float  #233 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #233 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #233 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #233 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #233 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #233 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (p,) = _coconut.data_field_getters(1)  #233 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #233 (line in Coconut source)
            __reduce_ex__ = _coconut.object.__reduce_ex__  #233 (line in Coconut source)
            __reversed__ = _coconut.data_reversed  #233 (line in Coconut source)
            __iter_getitem__ = None  #233 (line in Coconut source)

        def __probability__(self, k):  #234 (line in Coconut source)
            return [1 - self.p, self.p][k] if k in (0, 1) else 0.0  #234 (line in Coconut source)

        def __cumulative__(self, x):  #235 (line in Coconut source)
            return 0.0 if x < 0 else 1 - self.p if x < 1 else 1.0  #235 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"float": lambda: float}, data_fields=('p',))  #235 (line in Coconut source)

    assert complCumulative(Triangle(), 0.5) == 0.75  #237 (line in Coconut source)
    assert logDensity(Triangle(), 0.5) == 0  #238 (line in Coconut source)
    gen = unIO(create)  #239 (line in Coconut source)
    assert 0 <= unIO(genContVar(Triangle(), gen)) <= 1  #240 (line in Coconut source)
    assert logProbability(Coin(0.25), 1) == near(math.log(0.25))  #241 (line in Coconut source)



def test_samples():  #244 (line in Coconut source)
    assert S.mean(xs_a) == S.welfordMean(xs_a) == near(3.533333333333333)  #245 (line in Coconut source)
    assert S.meanVariance(xs_a) == near((3.533333333333333, 1.6388888888888886))  #246 (line in Coconut source)
    assert S.varianceUnbiased(xs_a) == near(1.9666666666666663)  #247 (line in Coconut source)
    assert S.stdDev(xs_a) == near(math.sqrt(1.9666666666666663))  #248 (line in Coconut source)
    assert S.skewness(xs_a) == near(0.1741618706083807)  #249 (line in Coconut source)
    assert S.kurtosis(xs_a) == near(-1.1291762137316863)  #250 (line in Coconut source)
    assert S.harmonicMean(xs_a) == near(3.052462732998662)  #251 (line in Coconut source)
    assert S.geometricMean(xs_a) == near(3.290884843427439)  #252 (line in Coconut source)
    assert S.fastVariance(xs_a) == near(S.variance(xs_a))  #253 (line in Coconut source)
    assert S.expectation((_coconut_complex_partial(_coconut.operator.pow, {1: 2}, 2, ())), [1.0, 2.0]) == 2.5  #254 (line in Coconut source)
    assert S.meanWeighted([(1.0, 3.0), (5.0, 1.0)]) == 2  #255 (line in Coconut source)
    assert powersVariance(powers(2, xs_a)) == near(S.variance(xs_a))  #256 (line in Coconut source)
    assert S.covariance2(xs_a, xs_d) == near(S.covariance(pairs))  #257 (line in Coconut source)
    assert standardize([1.0, 2.0, 3.0]) == Just(near((-1, 0, 1)))  #258 (line in Coconut source)
    assert standardize([1.0, 1.0]) == Nothing()  #259 (line in Coconut source)



def test_functions():  #262 (line in Coconut source)
    assert minMax(xs_a) == (1.9, 5.6)  #263 (line in Coconut source)
    assert list(map(nextHighestPowerOfTwo, [1, 5, 8, 1000])) == [1, 8, 8, 1024]  #264 (line in Coconut source)
    assert sorted(partialSort(2, xs_a)[:2]) == [1.9, 2.1]  #265 (line in Coconut source)
    assert histogram(5, [1.0, 2.0, 3.0, 4.0, 5.0, 5.0])[1] == (1, 1, 1, 1, 2)  #266 (line in Coconut source)



def test_quantiles():  #269 (line in Coconut source)
    assert quantiles(s, [1, 2, 3], 4, xs_a) == near((2.425, 3.6, 4.25))  #270 (line in Coconut source)
    assert quantiles(medianUnbiased, [1,], 4, xs_a) == near((2.0833333333333335,))  #271 (line in Coconut source)
    assert median(hazen, xs_a) == near(3.6)  #272 (line in Coconut source)
    assert midspread(s, 4, xs_a) == near(1.825)  #273 (line in Coconut source)



def test_correlation():  #276 (line in Coconut source)
    assert pearson(pairs) == pearson2(xs_a, xs_d) == near(0.9137108677193027)  #277 (line in Coconut source)
    assert spearman(pairs) == spearman2(xs_a, xs_d) == near(0.8857142857142858)  #278 (line in Coconut source)
    assert kendall(pairs) == near(0.7333333333333333)  #279 (line in Coconut source)
    assert kendall([(1, 2), (1, 3), (2, 2), (3, 5), (3, 5), (4, 1)]) == near(0)  #280 (line in Coconut source)
    r = 0.9137108677193027  #281 (line in Coconut source)
    assert toRowLists(pearsonMatByRow(fromRows([xs_a, xs_d]))) == [  #282 (line in Coconut source)
        near([1, r]), near([r, 1])]  #283 (line in Coconut source)



def test_autocorrelation():  #287 (line in Coconut source)
    assert autocovariance([1.0, 2.0, 3.0, 4.0]) == near((1.25, 0.3125, -0.375))  #288 (line in Coconut source)
    assert autocorrelation([1.0, 2.0, 3.0, 4.0])[0] == near((1, 0.25, -0.3))  #289 (line in Coconut source)



def test_transforms():  #292 (line in Coconut source)
    xs = [1.0, 2.0, 3.0, 5.0]  #293 (line in Coconut source)
    assert fft(xs) == near((11, -2 + 3j, -3, -2 - 3j))  #294 (line in Coconut source)
    assert ifft(fft(xs)) == near(tuple(xs))  #295 (line in Coconut source)
    # idct(dct(xs)) is 2n * xs, as in Haskell
    assert idct(dct(xs)) == near(tuple((8 * x for x in xs)))  #297 (line in Coconut source)
    with pytest.raises(Exception):  #298 (line in Coconut source)
        fft([1.0, 2.0, 3.0])  #299 (line in Coconut source)



def test_matrices():  #302 (line in Coconut source)
    m = fromRows([[1.0, 2.0], [3.0, 4.0], [5.0, 7.0]])  #303 (line in Coconut source)
    q, r = qr(m)  #304 (line in Coconut source)
    assert dimension(m) == (3, 2)  #305 (line in Coconut source)
    assert toRowLists(q @ r) == [near([1, 2]), near([3, 4]), near([5, 7])]  #306 (line in Coconut source)
    assert toRowLists(transpose(q) @ q) == [near([1, 0]), near([0, 1])]  #307 (line in Coconut source)
    assert multiplyV(m, [1.0, -1.0]) == (-1, -1, -2)  #308 (line in Coconut source)
    assert toRowLists(power(fromRows([[1.0, 1.0], [1.0, 0.0]]), 10)) == [  #309 (line in Coconut source)
        [89, 55], [55, 34]]  #310 (line in Coconut source)



def test_t_tests():  #314 (line in Coconut source)
    result = lambda t: (t.x.testStatistics, pValue(t.x.testSignificance))  #315 (line in Coconut source)
    assert result(studentTTest(SamplesDiffer(), xs_a, xs_b)) == near(  #316 (line in Coconut source)
        (-2.8725384175373647, 0.015172466566304877))  #317 (line in Coconut source)
    welch = T.cast(T.Any, welchTTest(SamplesDiffer(), xs_a, xs_b))  #319 (line in Coconut source)
    assert result(welch) == near((-2.830935160400806, 0.01805367523669513))  #320 (line in Coconut source)
    assert welch.x.testDistribution.studentTndf == near(9.862779396763242)  #321 (line in Coconut source)
    assert result(pairedTTest(AGreater(), pairs)) == near(  #322 (line in Coconut source)
        (0.500767067697219, 0.3188979552523284))  #323 (line in Coconut source)
    assert studentTTest(SamplesDiffer(), [1.0,], xs_b) == Nothing()  #325 (line in Coconut source)
    assert [isSignificant(mkPValue(p), welch.x) for p in (0.05, 0.01)] == [  #326 (line in Coconut source)
        Significant(), NotSignificant()]  #327 (line in Coconut source)



def test_rank_tests():  #331 (line in Coconut source)
    wilcoxon = lambda test: pValue(wilcoxonMatchedPairTest(test, pairs).testSignificance)  #332 (line in Coconut source)
    assert [wilcoxon(SamplesDiffer()), wilcoxon(AGreater())] == near([0.6875, 0.34375])  #333 (line in Coconut source)
    assert mannWhitneyU(xs_a, xs_b) == (4, 38)  #334 (line in Coconut source)
    # its p-values are 0.014, for either way, and 0.007, for b's being greater
    found = [mannWhitneyUtest(t, mkPValue(p), xs_a, xs_b) for t, p in [  #336 (line in Coconut source)
        (SamplesDiffer(), 0.02),  #337 (line in Coconut source)
        (SamplesDiffer(), 0.01),  #338 (line in Coconut source)
        (BGreater(), 0.01),  #339 (line in Coconut source)
        (AGreater(), 0.5)]]  #340 (line in Coconut source)
    assert found == [  #342 (line in Coconut source)
        Just(Significant()),  #343 (line in Coconut source)
        Just(NotSignificant()),  #344 (line in Coconut source)
        Just(Significant()),  #345 (line in Coconut source)
        Just(NotSignificant())]  #346 (line in Coconut source)
    # (from tables)
    critical = [  #349 (line in Coconut source)
        mannWhitneyUCriticalValue(sizes, mkPValue(p))  #350 (line in Coconut source)
        for sizes, p in [((20, 20), 0.05), ((5, 5), 0.025), ((2, 2), 0.05)]]  #351 (line in Coconut source)
    assert critical == [Just(138), Just(2), Nothing()]  #353 (line in Coconut source)
    assert [wilcoxonMatchedPairCriticalValue(n, mkPValue(0.05)) for n in (4, 5, 10, 20)] == [  #354 (line in Coconut source)
        Nothing(), Just(0), Just(10), Just(60)]  #355 (line in Coconut source)
    kruskal = T.cast(T.Any, kruskalWallisTest([xs_a, xs_b, xs_c])).x  #357 (line in Coconut source)
    assert (kruskal.testStatistics, pValue(kruskal.testSignificance)) == near(  #358 (line in Coconut source)
        (3.224812030075192, 0.19940725957165722))  #359 (line in Coconut source)



def test_other_tests():  #363 (line in Coconut source)
    result = lambda t: (t.x.testStatistics, pValue(t.x.testSignificance))  #364 (line in Coconut source)
    assert result(chi2test(0, [(10, 15.0), (20, 25.0), (30, 25.0), (40, 35.0)])) == near(  #365 (line in Coconut source)
        (4.380952380952381, 0.2231580559564996))  #366 (line in Coconut source)
    assert result(kolmogorovSmirnovTest(normalDistr(4, 1.5), xs_a)) == near(  #368 (line in Coconut source)
        (0.23069608150119753, 0.8429372996555707), rel=1e-6)  #369 (line in Coconut source)
    same = T.cast(T.Any, kolmogorovSmirnovTest2(xs_a, xs_a))  #371 (line in Coconut source)
    assert pValue(same.x.testSignificance) == 1  #372 (line in Coconut source)
    def _coconut_lambda_0(t: T.Any):  #373 (line in Coconut source)
        return (t.x.testStatistics, pValue(t.x.testSignificance))  #373 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"T": lambda: T})  #373 (line in Coconut source)



    right = _coconut_lambda_0  #373 (line in Coconut source)
    assert right(bartlettTest([xs_a, xs_b, xs_c])) == near(  #374 (line in Coconut source)
        (9.274935320514093, 0.009682185191394962))  #375 (line in Coconut source)
    assert right(levenesTest(ByMedian(), [xs_a, xs_b, xs_c])) == near(  #377 (line in Coconut source)
        (17.65531006435059, 8.939263796940396e-05))  #378 (line in Coconut source)
    assert right(levenesTest(ByMean(), [xs_a, xs_b, xs_c])) == near(  #380 (line in Coconut source)
        (19.798382281296615, 4.7050442455877084e-05))  #381 (line in Coconut source)
    assert not isLeft(levenesTest(Trimmed(0.1), [xs_a, xs_b, xs_c]))  #383 (line in Coconut source)
    assert bartlettTest([xs_a,]) == Left(  #384 (line in Coconut source)
        "At least two groups are required for Bartlett's test.")  #385 (line in Coconut source)
    assert isLeft(levenesTest(ByMean(), [[1.0, 1.0], [2.0, 2.0]]))  #387 (line in Coconut source)



def test_confidence_intervals():  #390 (line in Coconut source)
    assert (_coconut_op_Ub1)(2.0, 0.1) == Estimate(2.0, NormalErr(0.1))  #391 (line in Coconut source)
    assert read(show((_coconut_op_Ub1)(2.0, 0.1)), Estimate) == (_coconut_op_Ub1)(2.0, 0.1)  #392 (line in Coconut source)
    assert confidenceInterval(poissonCI(cl95, 10)) == near(  #393 (line in Coconut source)
        (4.795388696132436, 18.390356042017775), rel=1e-6)  #394 (line in Coconut source)
    assert confidenceInterval(binomialCI(cl95, 10, 3)) == near(  #396 (line in Coconut source)
        (0.06673951117773448, 0.6524528500599972))  #397 (line in Coconut source)



def test_regression():  #401 (line in Coconut source)
    xs, ys = [1.0, 2.0, 3.0, 4.0], [0.0, 1.0, 1.0, 3.0]  #402 (line in Coconut source)
    coefficients, r2 = olsRegress([xs, ys], [2 * x - 3 * y + 5 for x, y in zip(xs, ys)])  #403 (line in Coconut source)
    assert coefficients == near((2, -3, 5))  #404 (line in Coconut source)
    assert r2 == near(1)  #405 (line in Coconut source)
    # (there's no variance to account for)
    assert olsRegress([xs,], [2, 2, 2, 2])[1] != olsRegress([xs,], [2, 2, 2, 2])[1]  #407 (line in Coconut source)
    gen = unIO(create)  #408 (line in Coconut source)
    estimates, _ = unIO(  #409 (line in Coconut source)
        bootstrapRegress(gen, 50, cl95, olsRegress, [xs_b,], [3 * x for x in xs_b]))  #410 (line in Coconut source)
    assert [e.estPoint for e in estimates] == pytest.approx([3, 0], abs=1e-9)  #412 (line in Coconut source)
    low, high = confidenceInterval(estimates[0])  #413 (line in Coconut source)
    assert (low, high) == pytest.approx((3, 3), abs=1e-6)  #414 (line in Coconut source)
    with pytest.raises(Exception, match="mismatch"):  #415 (line in Coconut source)
        olsRegress([[1.0,],], [1.0, 2.0])  #416 (line in Coconut source)



def test_resampling():  #419 (line in Coconut source)
    without = [[*xs_a[:i], *xs_a[i + 1:]] for i in range(6)]  #420 (line in Coconut source)
    ests = [Mean(), Variance(), VarianceUnbiased(), StdDev(), Function(max)]  #421 (line in Coconut source)
    assert [jackknife(e, xs_a) for e in ests] == [  #422 (line in Coconut source)
        near(tuple((estimate(e, xs) for xs in without))) for e in ests]  #423 (line in Coconut source)
    results = unIO(resample(unIO(create), [Mean(), StdDev()], 500, xs_a))  #425 (line in Coconut source)
    assert [len(b.resamples) for _, b in results] == [500, 500]  #426 (line in Coconut source)
    bca = bootstrapBCA(cl95, xs_a, results)[0]  #427 (line in Coconut source)
    low, high = confidenceInterval(bca)  #428 (line in Coconut source)
    assert bca.estPoint == S.mean(xs_a)  #429 (line in Coconut source)
    assert 2.2 < low < 3 < 4 < high < 4.9  #430 (line in Coconut source)
    low1, high1 = confidenceInterval(basicBootstrap(cl95, results[0][1]))  #431 (line in Coconut source)
    assert 2.2 < low1 < 3 < 4 < high1 < 4.9  #432 (line in Coconut source)



def test_density_estimates():  #435 (line in Coconut source)
    gen = unIO(create)  #436 (line in Coconut source)
    xs = [unIO(genContVar(standard, gen)) for _ in range(500)]  #437 (line in Coconut source)
    points, heights = kde(64, xs)  #438 (line in Coconut source)
    step = points[1] - points[0]  #439 (line in Coconut source)
    assert len(points) == len(heights) == 64  #440 (line in Coconut source)
    assert sum(heights) * step == near(1, rel=0.05)  #441 (line in Coconut source)
    assert max(heights) == near(density(standard, 0), rel=0.2)  #442 (line in Coconut source)
    points1, heights1 = gaussianPDF(50, xs)  #443 (line in Coconut source)
    assert sum(heights1) * (points1.fromPoints[1] - points1.fromPoints[0]) == near(  #444 (line in Coconut source)
        1, rel=0.01)  #445 (line in Coconut source)



def test_generating():  #449 (line in Coconut source)
    gen = unIO(create)  #450 (line in Coconut source)
    mean_of = lambda act: S.mean([unIO(act) for _ in range(2000)])  #451 (line in Coconut source)
    assert [mean_of(genDiscreteVar(d, gen)) for d in (poisson(3), poisson(40), negativeBinomial(3, 0.4), binomial(9, 0.4))] == near(  #452 (line in Coconut source)
        [3, 40, 4.5, 3.6], rel=0.1)  #453 (line in Coconut source)
    d = gammaDistr(2, 3)  #455 (line in Coconut source)
    assert mean_of(genContVar(d, gen)) == near(6, rel=0.1)  #456 (line in Coconut source)
    assert stdDev(d) == near(math.sqrt(18))  #457 (line in Coconut source)
