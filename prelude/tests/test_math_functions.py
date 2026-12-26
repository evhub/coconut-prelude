#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9300876d

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_math_functions.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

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

import math  #1 (line in Coconut source)

import pytest  #3 (line in Coconut source)

from prelude import alt  #5 (line in Coconut source)
from prelude import bind  #5 (line in Coconut source)
from prelude import mappend  #5 (line in Coconut source)
from prelude import read  #5 (line in Coconut source)
from prelude import show  #5 (line in Coconut source)
from prelude.Numeric.MathFunctions.Comparison import addUlps  #6 (line in Coconut source)
from prelude.Numeric.MathFunctions.Comparison import eqRelErr  #6 (line in Coconut source)
from prelude.Numeric.MathFunctions.Comparison import relativeError  #6 (line in Coconut source)
from prelude.Numeric.MathFunctions.Comparison import ulpDelta  #6 (line in Coconut source)
from prelude.Numeric.MathFunctions.Comparison import ulpDistance  #6 (line in Coconut source)
from prelude.Numeric.MathFunctions.Comparison import within  #6 (line in Coconut source)
from prelude.Numeric.MathFunctions.Constants import m_epsilon  #14 (line in Coconut source)
from prelude.Numeric.MathFunctions.Constants import m_huge  #14 (line in Coconut source)
from prelude.Numeric.MathFunctions.Constants import m_tiny  #14 (line in Coconut source)
from prelude.Numeric.Polynomial import evaluateEvenPolynomial  #15 (line in Coconut source)
from prelude.Numeric.Polynomial import evaluateOddPolynomial  #15 (line in Coconut source)
from prelude.Numeric.Polynomial import evaluatePolynomial  #15 (line in Coconut source)
from prelude.Numeric.Polynomial.Chebyshev import chebyshev  #20 (line in Coconut source)
from prelude.Numeric.Polynomial.Chebyshev import chebyshevBroucke  #20 (line in Coconut source)
from prelude.Numeric.RootFinding import AbsTol  #21 (line in Coconut source)
from prelude.Numeric.RootFinding import Found  #21 (line in Coconut source)
from prelude.Numeric.RootFinding import NewtonParam  #21 (line in Coconut source)
from prelude.Numeric.RootFinding import NotBracketed  #21 (line in Coconut source)
from prelude.Numeric.RootFinding import RiddersParam  #21 (line in Coconut source)
from prelude.Numeric.RootFinding import SearchFailed  #21 (line in Coconut source)
from prelude.Numeric.RootFinding import fromRoot  #21 (line in Coconut source)
from prelude.Numeric.RootFinding import newtonRaphson  #21 (line in Coconut source)
from prelude.Numeric.RootFinding import ridders  #21 (line in Coconut source)
from prelude.Numeric.Series import enumSequenceFrom  #25 (line in Coconut source)
from prelude.Numeric.Series import evalContFractionB  #25 (line in Coconut source)
from prelude.Numeric.Series import scanSequence  #25 (line in Coconut source)
from prelude.Numeric.Series import sequenceToList  #25 (line in Coconut source)
from prelude.Numeric.Series import sumPowerSeries  #25 (line in Coconut source)
from prelude.Numeric.Series import sumSeries  #25 (line in Coconut source)
from prelude.Numeric.SpecFunctions import choose  #33 (line in Coconut source)
from prelude.Numeric.SpecFunctions import complIncompleteGamma  #33 (line in Coconut source)
from prelude.Numeric.SpecFunctions import digamma  #33 (line in Coconut source)
from prelude.Numeric.SpecFunctions import factorial  #33 (line in Coconut source)
from prelude.Numeric.SpecFunctions import incompleteBeta  #33 (line in Coconut source)
from prelude.Numeric.SpecFunctions import incompleteGamma  #33 (line in Coconut source)
from prelude.Numeric.SpecFunctions import invErf  #33 (line in Coconut source)
from prelude.Numeric.SpecFunctions import invErfc  #33 (line in Coconut source)
from prelude.Numeric.SpecFunctions import invIncompleteBeta  #33 (line in Coconut source)
from prelude.Numeric.SpecFunctions import invIncompleteGamma  #33 (line in Coconut source)
from prelude.Numeric.SpecFunctions import log1pmx  #33 (line in Coconut source)
from prelude.Numeric.SpecFunctions import log2  #33 (line in Coconut source)
from prelude.Numeric.SpecFunctions import logBeta  #33 (line in Coconut source)
from prelude.Numeric.SpecFunctions import logChoose  #33 (line in Coconut source)
from prelude.Numeric.SpecFunctions import logFactorial  #33 (line in Coconut source)
from prelude.Numeric.SpecFunctions import logGamma  #33 (line in Coconut source)
from prelude.Numeric.SpecFunctions import sinc  #33 (line in Coconut source)
from prelude.Numeric.SpecFunctions import stirlingError  #33 (line in Coconut source)
from prelude.Numeric.SpecFunctions.Extra import bd0  #52 (line in Coconut source)
from prelude.Numeric.SpecFunctions.Extra import chooseExact  #52 (line in Coconut source)
from prelude.Numeric.SpecFunctions.Extra import logChooseFast  #52 (line in Coconut source)
from prelude.Numeric.Sum import KBNSum  #53 (line in Coconut source)
from prelude.Numeric.Sum import add  #53 (line in Coconut source)
from prelude.Numeric.Sum import kahan  #53 (line in Coconut source)
from prelude.Numeric.Sum import kb2  #53 (line in Coconut source)
from prelude.Numeric.Sum import kbn  #53 (line in Coconut source)
from prelude.Numeric.Sum import pairwiseSum  #53 (line in Coconut source)
from prelude.Numeric.Sum import sum as sumOf  #53 (line in Coconut source)
from prelude.Numeric.Sum import sumWith  #53 (line in Coconut source)

@_coconut_tco  #64 (line in Coconut source)
def near(x, rel=1e-12):  #64 (line in Coconut source)
    return _coconut_tail_call_of(pytest.approx)(x, rel=rel, abs=1e-300)  #64 (line in Coconut source)



def test_constants():  #67 (line in Coconut source)
    import sys  #68 (line in Coconut source)
    assert (m_epsilon, m_huge, m_tiny) == (  #69 (line in Coconut source)
        sys.float_info.epsilon, sys.float_info.max, sys.float_info.min)  #70 (line in Coconut source)



def test_comparison():  #74 (line in Coconut source)
    assert relativeError(1.0, 1.0) == 0  #75 (line in Coconut source)
    assert relativeError(1.0, 2.0) == 0.5  #76 (line in Coconut source)
    assert eqRelErr(1e-9, 1.0, 1 + 1e-10)  #77 (line in Coconut source)
    assert not eqRelErr(1e-9, 1.0, 1.1)  #78 (line in Coconut source)
    assert addUlps(1, 1.0) == 1 + m_epsilon  #79 (line in Coconut source)
    assert ulpDistance(1.0, 1 + 2 * m_epsilon) == 2  #80 (line in Coconut source)
    assert ulpDelta(1 + 2 * m_epsilon, 1.0) == -2  #81 (line in Coconut source)
    # (-0 and 0 are different here, as in Haskell)
    assert ulpDistance(-5e-324, 5e-324) == 3  #83 (line in Coconut source)
    assert within(2, 1.0, 1 + 2 * m_epsilon)  #84 (line in Coconut source)
    assert not within(1, 1.0, 1 + 2 * m_epsilon)  #85 (line in Coconut source)



def test_polynomials():  #88 (line in Coconut source)
    assert evaluatePolynomial(2, [1, 2, 3]) == 17  #89 (line in Coconut source)
    assert evaluateEvenPolynomial(2, [1, 2, 3]) == 57  #90 (line in Coconut source)
    assert evaluateOddPolynomial(2, [1, 2, 3]) == 114  #91 (line in Coconut source)
    assert evaluatePolynomial(2, []) == 0  #92 (line in Coconut source)
    # T0 + 2 T1 + 3 T2, where T2(x) = 2x^2 - 1
    assert chebyshev(0.5, [1, 2, 3]) == near(1 + 1 - 1.5)  #94 (line in Coconut source)
    assert chebyshevBroucke(0.5, [1, 2, 3]) == near(0.5 + 1 - 1.5)  #95 (line in Coconut source)



def test_sums():  #98 (line in Coconut source)
    hard = [1.0, 1e100, 1.0, -1e100] * 100  #99 (line in Coconut source)
    assert sumOf(kbn, hard) == sumOf(kb2, hard) == 200  #100 (line in Coconut source)
    assert sumOf(kahan, [0.1,] * 10) == 1  #101 (line in Coconut source)
    assert sumWith(KBNSum(), lambda s: s.total, [1.0, 2.0]) == 3  #102 (line in Coconut source)
    assert kbn(add(KBNSum(), 2.5)) == 2.5  #103 (line in Coconut source)
    assert (  #104 (line in Coconut source)
        kbn((mappend)(add(add(KBNSum(), 1.0), 1e100), add(add(KBNSum(), 1.0), -1e100)))  #105 (line in Coconut source)
        == 2)  #106 (line in Coconut source)
    assert pairwiseSum([0.1,] * 1000) == near(100)  #108 (line in Coconut source)



def test_series():  #111 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(sequenceToList(enumSequenceFrom(1) * 2), _coconut.slice(None, 3))) == [2, 4, 6]  #112 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(sequenceToList(scanSequence((_coconut.operator.add), 0, enumSequenceFrom(1))), _coconut.slice(None, 5))) == [  #113 (line in Coconut source)
        0, 1, 3, 6, 10]  #114 (line in Coconut source)
    # the sum of 1 / 2^n, and of x^n / n!
    assert sumSeries(1 / scanSequence((_coconut.operator.mul), 1.0, enumSequenceFrom(1) * 0 + 2)) == near(2)  #117 (line in Coconut source)
    assert sumPowerSeries(1.5, scanSequence((_coconut.operator.truediv), 1.0, enumSequenceFrom(1))) == near(  #118 (line in Coconut source)
        math.exp(1.5))  #119 (line in Coconut source)
    # the golden ratio: 1 + 1 / (1 + 1 / ...)
    golden = evalContFractionB((fmap)(const((1.0, 1.0)), enumSequenceFrom(0)))  #122 (line in Coconut source)
    assert golden == near((1 + math.sqrt(5)) / 2)  #123 (line in Coconut source)



def test_ridders():  #126 (line in Coconut source)
    assert ridders(RiddersParam(), (0, 3), lambda x: x * x - 2) == Found(near(math.sqrt(2)))  #127 (line in Coconut source)
    assert ridders(RiddersParam(), (2, 3), lambda x: x * x - 2) == NotBracketed()  #128 (line in Coconut source)
    assert (  #129 (line in Coconut source)
        ridders(RiddersParam(riddersMaxIter=1), (0, 3), lambda x: x**3 - 2) == SearchFailed())  #130 (line in Coconut source)
    roughly = ridders(RiddersParam(riddersTol=AbsTol(1e-3)), (0, 3), lambda x: x * x - 2)  #132 (line in Coconut source)
    assert fromRoot(0, roughly) == pytest.approx(math.sqrt(2), abs=1e-3)  #133 (line in Coconut source)
    assert fromRoot(7, NotBracketed()) == 7  #134 (line in Coconut source)



def test_newton():  #137 (line in Coconut source)
    assert newtonRaphson(NewtonParam(), (0, 1, 3), lambda x: (x * x - 2, 2 * x)) == Found(  #138 (line in Coconut source)
        near(math.sqrt(2)))  #139 (line in Coconut source)
    assert (  #141 (line in Coconut source)
        newtonRaphson(NewtonParam(), (2, 2.5, 3), lambda x: (x * x - 2, 2 * x))  #142 (line in Coconut source)
        == NotBracketed())  #143 (line in Coconut source)



def test_root_is_a_monad():  #147 (line in Coconut source)
    assert ((bind)(Found(2), (lambda x: Found(x + 1)))) == Found(3)  #148 (line in Coconut source)
    assert ((bind)(Found(2), const(NotBracketed()))) == NotBracketed()  #149 (line in Coconut source)
    assert ((alt)(NotBracketed(), Found(1))) == Found(1)  #150 (line in Coconut source)
    assert ((fmap)(_coconut_complex_partial(_coconut.operator.mul, {1: 3}, 2, ()), Found(2))) == Found(6)  #151 (line in Coconut source)



def test_gamma():  #154 (line in Coconut source)
    assert logGamma(10) == near(math.log(362880))  #155 (line in Coconut source)
    assert digamma(1) == near(-0.5772156649015329)  #156 (line in Coconut source)
    assert digamma(0.5) == near(-1.9635100260214235)  #157 (line in Coconut source)
    assert [incompleteGamma(a, x) for a, x in [(1, 1), (0.5, 2), (3, 0.1), (30, 25), (1000, 1010)]] == near([  #158 (line in Coconut source)
        0.6321205588285577,  #159 (line in Coconut source)
        0.9544997361036416,  #160 (line in Coconut source)
        0.0001546530702646717,  #161 (line in Coconut source)
        0.1821039159774551,  #162 (line in Coconut source)
        0.627678944736995])  #163 (line in Coconut source)
    # far out, where 1 - incompleteGamma is only 0
    assert complIncompleteGamma(1, 50) == near(math.exp(-50))  #166 (line in Coconut source)
    assert incompleteGamma(1, 50) == 1  #167 (line in Coconut source)
    assert incompleteGamma(2, math.inf) == 1  #168 (line in Coconut source)
    cases = [(a, p) for a in (0.3, 1, 5, 250) for p in (1e-5, 0.2, 0.7, 0.999)]  #169 (line in Coconut source)
    assert [incompleteGamma(a, invIncompleteGamma(a, p)) for a, p in cases] == near(  #170 (line in Coconut source)
        [p for _, p in cases])  #171 (line in Coconut source)
    with pytest.raises(Exception, match="Domain error"):  #173 (line in Coconut source)
        incompleteGamma(-1, 2)  #174 (line in Coconut source)



def test_beta():  #177 (line in Coconut source)
    assert logBeta(2, 3) == near(math.log(1 / 12))  #178 (line in Coconut source)
    assert (logBeta(0, 3), logBeta(-1, 3)) == (math.inf, -math.inf)  #179 (line in Coconut source)
    assert incompleteBeta(2, 3, 0.4) == near(0.5248)  #180 (line in Coconut source)
    assert incompleteBeta(5000, 4000, 0.55) == near(0.14444343162632712, rel=1e-10)  #181 (line in Coconut source)
    # (Haskell's goes on for a very long time)
    assert incompleteBeta(5000, 0.001, 0.9999998) == near(  #183 (line in Coconut source)
        0.0063124523654141969, rel=1e-9)  #184 (line in Coconut source)
    cases = [  #186 (line in Coconut source)
        (a, b, p) for a in (0.2, 1, 40) for b in (0.7, 6, 3000) for p in (1e-6, 0.3, 0.9)]  #187 (line in Coconut source)
    assert [incompleteBeta(a, b, invIncompleteBeta(a, b, p)) for a, b, p in cases] == pytest.approx(  #189 (line in Coconut source)
        [p for _, _, p in cases], rel=1e-10)  #190 (line in Coconut source)
    assert (invIncompleteBeta(2, 3, 0), invIncompleteBeta(2, 3, 1)) == (0, 1)  #192 (line in Coconut source)



def test_error_functions():  #195 (line in Coconut source)
    ps = [-0.99, -0.3, 1e-300, 1e-9, 0.2, 0.999]  #196 (line in Coconut source)
    assert [math.erf(invErf(p)) for p in ps] == near(ps)  #197 (line in Coconut source)
    qs = [1e-300, 1e-20, 0.01, 0.7, 1.9]  #198 (line in Coconut source)
    assert [math.erfc(invErfc(q)) for q in qs] == pytest.approx(qs, rel=1e-10)  #199 (line in Coconut source)
    assert (invErf(1), invErfc(2), invErfc(0)) == (math.inf, -math.inf, math.inf)  #200 (line in Coconut source)



def test_factorials():  #203 (line in Coconut source)
    assert factorial(20) == 2432902008176640000  #204 (line in Coconut source)
    assert factorial(171) == math.inf  #205 (line in Coconut source)
    assert logFactorial(500) == near(math.lgamma(501))  #206 (line in Coconut source)
    assert choose(5, 2) == 10  #207 (line in Coconut source)
    assert (choose(5, 6), chooseExact(100, 50)) == (0, float(math.comb(100, 50)))  #208 (line in Coconut source)
    assert choose(300, 150) == near(math.comb(300, 150), rel=1e-11)  #209 (line in Coconut source)
    assert logChoose(300, 150) == near(math.log(math.comb(300, 150)))  #210 (line in Coconut source)
    assert logChooseFast(10, 3) == near(math.log(120))  #211 (line in Coconut source)
    assert stirlingError(1) == near(1 - math.log(math.sqrt(2 * math.pi)))  #212 (line in Coconut source)



def test_small_functions():  #215 (line in Coconut source)
    assert (sinc(0), sinc(math.pi / 2)) == (1, near(2 / math.pi))  #216 (line in Coconut source)
    assert log1pmx(1e-9) == near(-5e-19, rel=1e-8)  #217 (line in Coconut source)
    assert [log2(n) for n in (1, 2, 1023, 1024)] == [0, 1, 9, 10]  #218 (line in Coconut source)
    assert bd0(3, 2) == near(3 * math.log(1.5) - 1)  #219 (line in Coconut source)
    assert bd0(1e10 + 1, 1e10) == near(5e-11, rel=1e-8)  #220 (line in Coconut source)



def test_show_read():  #223 (line in Coconut source)
    assert show(Found(1.5)) == "Found 1.5"  #224 (line in Coconut source)
    assert read("NotBracketed") == NotBracketed()  #225 (line in Coconut source)
    assert read("Found 1.5") == Found(1.5)  #226 (line in Coconut source)
