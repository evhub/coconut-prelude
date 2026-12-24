#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4e82ef07

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Numeric/SpecFunctions/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numeric.SpecFunctions (the math-functions package): the error, gamma, and beta
functions, and others like them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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

from prelude.base.types import error  #8 (line in Coconut source)
from prelude.Numeric.MathFunctions.Constants import m_epsilon  #9 (line in Coconut source)
from prelude.Numeric.MathFunctions.Constants import m_eulerMascheroni  #9 (line in Coconut source)
from prelude.Numeric.MathFunctions.Constants import m_ln_sqrt_2_pi  #9 (line in Coconut source)
from prelude.Numeric.MathFunctions.Constants import m_max_log  #9 (line in Coconut source)
from prelude.Numeric.MathFunctions.Constants import m_min_log  #9 (line in Coconut source)
from prelude.Numeric.MathFunctions.Constants import m_neg_inf  #9 (line in Coconut source)
from prelude.Numeric.MathFunctions.Constants import m_pos_inf  #9 (line in Coconut source)
from prelude.Numeric.MathFunctions.Constants import m_tiny  #9 (line in Coconut source)
from prelude.Numeric.Polynomial import evaluateEvenPolynomial  #13 (line in Coconut source)
from prelude.Numeric.Polynomial import evaluateOddPolynomial  #13 (line in Coconut source)
from prelude.Numeric.Polynomial.Chebyshev import chebyshevBroucke  #14 (line in Coconut source)
from prelude.Numeric.Series import enumSequenceFrom  #15 (line in Coconut source)
from prelude.Numeric.Series import evalContFractionB  #15 (line in Coconut source)
from prelude.Numeric.Series import scanSequence  #15 (line in Coconut source)
from prelude.Numeric.Series import sumPowerSeries  #15 (line in Coconut source)


# (Python's own error functions and logarithm of the gamma function are as
#  accurate as math-functions' are)


#: erf :: Double -> Double
erf = _math.erf  #23 (line in Coconut source)

#: erfc :: Double -> Double
#: -- 1 - erf x, without losing small ones
erfc = _math.erfc  #27 (line in Coconut source)

#: log1p :: Double -> Double
#: -- log (1 + x)
log1p = _math.log1p  #31 (line in Coconut source)

#: expm1 :: Double -> Double
#: -- exp x - 1
expm1 = _math.expm1  #35 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def _exp(x: float) -> float:  #38 (line in Coconut source)
    """exp, which is infinite rather than an error if it's too large, as in Haskell."""  #39 (line in Coconut source)
    if x < 709.782712893384:  #40 (line in Coconut source)
        return _coconut_tail_call_of(_math.exp)(x)  #40 (line in Coconut source)
    return m_pos_inf  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exp)  #38 (line in Coconut source)


def _pow(x: float, y: float) -> float:  #43 (line in Coconut source)
    """x ** y for a positive x, or infinite if it's too large."""  #44 (line in Coconut source)
    _coconut_case_match_to_0 = safe_call((_coconut.operator.pow), x, y)  #45 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #46 (line in Coconut source)
    if TYPE_CHECKING:  #46 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #46 (line in Coconut source)
        _coconut_match_set_name_z = _coconut_sentinel  #46 (line in Coconut source)
        z = _coconut_sentinel  #46 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Expected):  #46 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Expected, 'Expected', 2)  # type: _coconut_matched_fields  #46 (line in Coconut source)
        if (_coconut_match_temp_0 is not None) and (_coconut_match_temp_0[1] is None):  #46 (line in Coconut source)
            _coconut_match_set_name_z = _coconut_match_temp_0[0]  #46 (line in Coconut source)
            _coconut_case_match_check_0 = True  #46 (line in Coconut source)
    if _coconut_case_match_check_0:  #46 (line in Coconut source)
        z = _coconut_match_set_name_z  #46 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #46 (line in Coconut source)
        return z  #47 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #48 (line in Coconut source)
        if TYPE_CHECKING:  #48 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #48 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Expected):  #48 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Expected, 'Expected', 2)  # type: _coconut_matched_fields  #48 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #48 (line in Coconut source)
                _coconut_case_match_check_0 = True  #48 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #48 (line in Coconut source)
            return m_pos_inf  #49 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #45 (line in Coconut source)
        if TYPE_CHECKING:  #45 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #45 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Expected, 2)[0] or Expected):  #45 (line in Coconut source)
                _coconut.match_already_handled()  #45 (line in Coconut source)
            else:  #45 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #45 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #45 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pow)  #43 (line in Coconut source)


def _guess_inverse(p: float) -> float:  #52 (line in Coconut source)
    """A first guess of invErfc(p) (and of invErf(1 - p))."""  #53 (line in Coconut source)
    _coconut_where_t_0 = _math.sqrt(-2 * _math.log(0.5 * p))  #55 (line in Coconut source)


    return -0.70711 * ((2.30753 + _coconut_where_t_0 * 0.27061) / (1 + _coconut_where_t_0 * (0.99229 + _coconut_where_t_0 * 0.04481)) - _coconut_where_t_0)  #54 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_guess_inverse)  #52 (line in Coconut source)


def _halley(wrong: _coconut.typing.Callable[[float], float], x: float) -> float:  #58 (line in Coconut source)
    _coconut_where_err_0 = wrong(x)  #60 (line in Coconut source)


    return x + _coconut_where_err_0 / (1.12837916709551257 * _math.exp(-x * x) - x * _coconut_where_err_0)  #59 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_halley)  #58 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def invErf(p: float) -> float:  #63 (line in Coconut source)
    """
    invErf :: Double -> Double
    -- of a number from -1 to 1
    """  #67 (line in Coconut source)
    if abs(p) == 1:  #68 (line in Coconut source)
        return p * m_pos_inf  #69 (line in Coconut source)
    elif not abs(p) < 1:  #70 (line in Coconut source)
        return _coconut_tail_call_of(error)("invErf: p must be in [-1,1] range")  #71 (line in Coconut source)
    elif abs(p) < 1e-8:  #72 (line in Coconut source)
        return p * _math.sqrt(_math.pi) / 2  #73 (line in Coconut source)
    improve = _coconut_lambda_partial(_halley, lambda x: abs(p) - erf(x))  #74 (line in Coconut source)
    return _coconut_tail_call_of(_math.copysign)(improve(improve(_guess_inverse(1 - abs(p)))), p)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(invErf)  #63 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def invErfc(p: float) -> float:  #78 (line in Coconut source)
    """
    invErfc :: Double -> Double
    -- of a number from 0 to 2
    """  #82 (line in Coconut source)
    if p == 0:  #83 (line in Coconut source)
        return m_pos_inf  #84 (line in Coconut source)
    elif p == 2:  #85 (line in Coconut source)
        return m_neg_inf  #86 (line in Coconut source)
    elif not 0 < p < 2:  #87 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"invErfc: p must be in [0,2] got {p}")  #88 (line in Coconut source)
    small = min(p, 2 - p)  #89 (line in Coconut source)
    improve = _coconut_lambda_partial(_halley, lambda x: erfc(x) - small)  #90 (line in Coconut source)
    x = improve(improve(_guess_inverse(small)))  #91 (line in Coconut source)
    return x if p <= 1 else -x  #92 (line in Coconut source)


# The gamma function:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(invErfc)  #78 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def logGamma(x: float) -> float:  #98 (line in Coconut source)
    """
    logGamma :: Double -> Double
    -- infinite if x isn't positive
    """  #102 (line in Coconut source)
    if x > 0:  #103 (line in Coconut source)
        return _coconut_tail_call_of(_math.lgamma)(x)  #103 (line in Coconut source)
    return m_pos_inf  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logGamma)  #98 (line in Coconut source)


logGammaL = logGamma  #106 (line in Coconut source)


#: Coefficients for logGammaCorrection.
_correction = (  #110 (line in Coconut source)
    0.16663894804518634, -1.384948176067564e-05, 9.81082564692473e-09, -1.809129475572494e-11,  #111 (line in Coconut source)
    6.221098041892606e-14, -3.399615005417722e-16, 2.683181998482699e-18)  #112 (line in Coconut source)


def logGammaCorrection(x: float) -> float:  #116 (line in Coconut source)
    """
    logGammaCorrection :: Double -> Double
    -- what Stirling's approximation of logGamma x leaves out, if x is at
    --  least 10
    """  #121 (line in Coconut source)
    return (  #122 (line in Coconut source)
        _math.nan if x < 10  #123 (line in Coconut source)
        else chebyshevBroucke(200 / (x * x) - 1, _correction) / x if x < 94906265.62425156  #124 (line in Coconut source)
        else 1 / (x * 12))  #125 (line in Coconut source)


#: Coefficients for _uniform_expansion.
if not TYPE_CHECKING: _coconut_lazy_annotate_def(logGammaCorrection)  #116 (line in Coconut source)


_temme = (  #130 (line in Coconut source)
    1.0, -0.33333333333333337, 0.08333333333333333, -0.014814814814814815, 0.0011574074074074073,  #131 (line in Coconut source)
    0.00035273368606701937, -0.00017875514403292183, 3.919263178522438e-05, -2.1854485106799924e-06,  #132 (line in Coconut source)
    -1.85406221071516e-06, 8.296711340953085e-07, -1.766595273682608e-07, 6.707853543401498e-09,  #133 (line in Coconut source)
    1.0261809784240307e-08, -4.382036018453354e-09, 9.14769958223679e-10, -2.551419399494625e-11,  #134 (line in Coconut source)
    -5.830772132550426e-11, 2.4361948020667415e-11, -5.027669280114176e-12, 1.1004392031956135e-13,  #135 (line in Coconut source)
    3.371763262400985e-13)  #136 (line in Coconut source)


def incompleteGamma(a: float, x: float) -> float:  #140 (line in Coconut source)
    """
    incompleteGamma :: Double -> Double -> Double
    -- the regularized lower incomplete gamma function: from 0 to 1 for x from
    --  0 to infinity
    """  #145 (line in Coconut source)
    _coconut_where_tail_0, _coconut_where_is_upper_0 = _gamma_tail(a, x)  #147 (line in Coconut source)


    return 1 - _coconut_where_tail_0 if _coconut_where_is_upper_0 else _coconut_where_tail_0  #146 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(incompleteGamma)  #140 (line in Coconut source)


def complIncompleteGamma(a: float, x: float) -> float:  #150 (line in Coconut source)
    """
    -- (not in Haskell) 1 - incompleteGamma a x, without losing small ones
    """  #153 (line in Coconut source)
    _coconut_where_tail_1, _coconut_where_is_upper_1 = _gamma_tail(a, x)  #155 (line in Coconut source)


    return _coconut_where_tail_1 if _coconut_where_is_upper_1 else 1 - _coconut_where_tail_1  #154 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(complIncompleteGamma)  #150 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def _gamma_tail(a: float, x: float) -> (_coconut.typing.Tuple[float, bool]):  #158 (line in Coconut source)
    """incompleteGamma, or what it is from 1, and True."""  #159 (line in Coconut source)
    if not a > 0 or not x >= 0:  #160 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"incompleteGamma: Domain error z={a} x={x}")  #161 (line in Coconut source)
    elif x == 0 or x == m_pos_inf:  #162 (line in Coconut source)
        return (0.0, x > 0)  #163 (line in Coconut source)
    elif x < 1.4901161193847656e-8 and a > 1:  #164 (line in Coconut source)
        return (_pow(x, a) / a / _exp(logGamma(a)) * (1 - a * x / (a + 1)), False)  #165 (line in Coconut source)
    elif x < 1.1:  #166 (line in Coconut source)
        least = 0.75 * x if x >= 0.5 else -0.4 / _math.log(x)  #167 (line in Coconut source)
        return (_lower_series(a, x) if least < a else _alternating_series(a, x), False)  #168 (line in Coconut source)
    mu = (x - a) / a  #169 (line in Coconut source)
    if a > 20 and (a > 200 and 20 / a > mu * mu or abs(mu) < 0.4):  #170 (line in Coconut source)
        return (_uniform_expansion(a, mu), mu > 0)  #171 (line in Coconut source)
    elif x - 1 / (3 * x) < a:  #172 (line in Coconut source)
        return (_lower_series(a, x), False)  #173 (line in Coconut source)
    fraction = evalContFractionB(enumSequenceFrom(0).__fmap__(lambda k: (k * (a - k), x - a + 2 * k + 1)))  #174 (line in Coconut source)
    return (_exp(_math.log(x) * a - x - logGamma(a)) / fraction, True)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gamma_tail)  #158 (line in Coconut source)


def _lower_series(a: float, x: float) -> float:  #178 (line in Coconut source)
    _coconut_where_factor_0 = (  #180 (line in Coconut source)
        _pow(x, a) / (_math.exp(x) * _math.exp(logGamma(a + 1))) if a < 10  #181 (line in Coconut source)
        else _pow(x * _math.e / a, a) / _math.exp(x) / _math.sqrt(_math.tau * a) / _math.exp(logGammaCorrection(a))  #182 (line in Coconut source)
        if a < 700 and x < 700  #183 (line in Coconut source)
        else _pow(x * _math.e / a * _math.exp(-x / a), a)  #184 (line in Coconut source)
        / _math.sqrt(_math.tau * a) / _math.exp(logGammaCorrection(a)))  #185 (line in Coconut source)


    return sumPowerSeries(x, scanSequence((_coconut.operator.truediv), 1.0, enumSequenceFrom(a + 1))) * _coconut_where_factor_0  #179 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lower_series)  #178 (line in Coconut source)


def _alternating_series(a: float, x: float) -> float:  #189 (line in Coconut source)
    return (  #190 (line in Coconut source)
        sumPowerSeries(-x, scanSequence((_coconut.operator.truediv), 1.0, enumSequenceFrom(1)) / enumSequenceFrom(a))  #191 (line in Coconut source)
        * _pow(x, a) / _exp(logGamma(a)))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alternating_series)  #189 (line in Coconut source)


def _uniform_expansion(a: float, mu: float) -> float:  #196 (line in Coconut source)
    """Whichever tail is smaller, by Temme's expansion, for a large a, and an x near it."""  #197 (line in Coconut source)
    y = -log1pmx(mu)  #198 (line in Coconut source)
    eta = _math.copysign(_math.sqrt(2 * y), mu)  #199 (line in Coconut source)

# the terms are defined from the last one down, each by the one two after it
    def term(state: (_coconut.typing.Tuple[float, float, float]), i: int) -> (_coconut.typing.Tuple[float, float, float]):  #202 (line in Coconut source)
        before, last, total = state  #203 (line in Coconut source)
        t = _temme[i] + (i + 1) * before / a  #204 (line in Coconut source)
        return (last, t, eta * total + t)  #205 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(term, None, lambda: {"_coconut": lambda: _coconut, "float": lambda: float, "int": lambda: int})  #202 (line in Coconut source)


    total = reduce(term, range(len(_temme) - 3, 0, -1), (_temme[-1], _temme[-2], 0.0))[2]  #207 (line in Coconut source)
    rest = _math.exp(-(a * y)) / _math.sqrt(_math.tau * a) * total / _math.exp(logGammaCorrection(a))  #208 (line in Coconut source)
    return 0.5 * erfc(abs(eta) * _math.sqrt(a / 2)) + (rest if mu > 0 else -rest)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_uniform_expansion)  #196 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def invIncompleteGamma(a: float, p: float) -> float:  #212 (line in Coconut source)
    """
    invIncompleteGamma :: Double -> Double -> Double
    -- the x for which incompleteGamma a x is p
    """  #216 (line in Coconut source)
    if not a > 0 or not 0 <= p <= 1:  #217 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"invIncompleteGamma: a must be positive, and p in [0,1] range. a={a} p={p}")  #218 (line in Coconut source)
    elif p == 0 or p == 1:  #219 (line in Coconut source)
        return 0.0 if p == 0 else m_pos_inf  #220 (line in Coconut source)
    return _coconut_tail_call_of(_improve_gamma)(a, p, 0, _guess_gamma(a, p))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(invIncompleteGamma)  #212 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def _guess_gamma(a: float, p: float) -> float:  #224 (line in Coconut source)
    if a > 1:  #225 (line in Coconut source)
        t = _math.sqrt(-2 * _math.log(min(p, 1 - p)))  #226 (line in Coconut source)
        x = (2.30753 + t * 0.27061) / (1 + t * (0.99229 + t * 0.04481)) - t  #227 (line in Coconut source)
        return max(1e-3, a * (1 - 1 / (9 * a) - (-x if p < 0.5 else x) / (3 * _math.sqrt(a)))**3)  #228 (line in Coconut source)
    split = 1 - a * (0.253 + a * 0.12)  #229 (line in Coconut source)
    if p < split:  #230 (line in Coconut source)
        return _coconut_tail_call_of(_pow)(p / split, 1 / a)  #230 (line in Coconut source)
    return 1 - _math.log(1 - (p - split) / (1 - split))  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_guess_gamma)  #224 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def _improve_gamma(a: float, p: float, i: int, x: float) -> float:  #233 (line in Coconut source)
    """Halley's method, up to twelve times."""  #234 (line in Coconut source)
    while True:  #233 (line in Coconut source)
        if x == 0:  #235 (line in Coconut source)
            return 0.0  #236 (line in Coconut source)
        slope = _exp(-x + (a - 1) * _math.log(x) - logGamma(a))  #237 (line in Coconut source)
        if slope == m_pos_inf or slope == 0:  #238 (line in Coconut source)
            return 0.0 if slope else x  #239 (line in Coconut source)
        u = (incompleteGamma(a, x) - p) / slope  #240 (line in Coconut source)
        dx = u / (1 - 0.5 * min(1.0, u * ((a - 1) / x - 1)))  #241 (line in Coconut source)
        new_x = 0.5 * x if x < dx else x - dx  #242 (line in Coconut source)
        if i >= 12 or abs(dx) < 1e-8 * new_x:  #243 (line in Coconut source)
            return new_x  #244 (line in Coconut source)
        try:  #245 (line in Coconut source)
            _coconut_tre_check_0 = _improve_gamma is _coconut_recursive_func_0  #245 (line in Coconut source)
        except _coconut.NameError:  #245 (line in Coconut source)
            _coconut_tre_check_0 = False  #245 (line in Coconut source)
        if _coconut_tre_check_0:  #245 (line in Coconut source)
            (a, p, i, x,) = (a, p, i + 1, new_x,)  #245 (line in Coconut source)
            continue  #245 (line in Coconut source)
        else:  #245 (line in Coconut source)
            return _coconut_tail_call_of(_improve_gamma)(a, p, i + 1, new_x)  #245 (line in Coconut source)
        return None  #233 (line in Coconut source)



_coconut_recursive_func_0 = _improve_gamma  #233 (line in Coconut source)
#: Stirling's error for 0, 0.5, 1, ..., 15.
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_improve_gamma)  #233 (line in Coconut source)


_stirling_errors = (  #249 (line in Coconut source)
    0.0, 0.15342640972002736, 0.08106146679532726, 0.05481412105191765, 0.0413406959554093, 0.03316287351993629,  #250 (line in Coconut source)
    0.02767792568499834, 0.023746163656297496, 0.020790672103765093, 0.018488450532673187, 0.016644691189821193,  #251 (line in Coconut source)
    0.015134973221917378, 0.013876128823070748, 0.012810465242920227, 0.01189670994589177, 0.011104559758206917,  #252 (line in Coconut source)
    0.010411265261972096, 0.009799416126158804, 0.009255462182712733, 0.008768700134139386, 0.00833056343336287,  #253 (line in Coconut source)
    0.00793411456431402, 0.007573675487951841, 0.007244554301320383, 0.00694284010720953, 0.006665247032707682,  #254 (line in Coconut source)
    0.006408994188004207, 0.006171712263039458, 0.0059513701127588475, 0.0057462165130101155, 0.005554733551962801)  #255 (line in Coconut source)
_stirling = (1 / 12, -1 / 360, 1 / 1260, -1 / 1680, 1 / 1188)  #257 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def stirlingError(n: float) -> float:  #260 (line in Coconut source)
    """
    stirlingError :: Double -> Double
    -- log(n!) - log(sqrt(2 * pi * n) * (n / e)^n)
    """  #264 (line in Coconut source)
    if n <= 15 and n + n == int(n + n):  #266 (line in Coconut source)
        return _stirling_errors[int(n + n)]  #266 (line in Coconut source)
    if n <= 15:  #267 (line in Coconut source)
        return logGamma(n + 1) - (n + 0.5) * _math.log(n) + n - m_ln_sqrt_2_pi  #267 (line in Coconut source)
    return _coconut_tail_call_of(evaluateOddPolynomial)(1 / n, _stirling[:2 if n > 500 else 3 if n > 80 else 4 if n > 35 else 5])  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stirlingError)  #260 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def digamma(x: float) -> float:  #272 (line in Coconut source)
    """
    digamma :: Double -> Double
    -- the derivative of logGamma
    """  #276 (line in Coconut source)
    if not _math.isfinite(x):  #277 (line in Coconut source)
        return _math.nan  #278 (line in Coconut source)
    elif x <= 0 and x == int(x):  #279 (line in Coconut source)
        return m_neg_inf  #280 (line in Coconut source)
    elif x < 0:  #281 (line in Coconut source)
        return digamma(1 - x) + _math.pi / _math.tan(-_math.pi * x)  #282 (line in Coconut source)
    elif x <= 1e-6:  #283 (line in Coconut source)
        return -m_eulerMascheroni - 1 / x + 1.6449340668482264365 * x  #284 (line in Coconut source)
# digamma(x) is digamma(x + 1) - 1 / x
    steps = max(0, _math.ceil(12 - x))  #286 (line in Coconut source)
    y = x + steps  #287 (line in Coconut source)
    r = reduce(lambda total, i: total - 1 / (x + i), range(steps), 0.0)  #288 (line in Coconut source)
    return _coconut_tail_call_of(evaluateEvenPolynomial)(  #289 (line in Coconut source)
        1 / y, (r + _math.log(y) - 0.5 / y, -1 / 12, 1 / 120, -1 / 252, 1 / 240, -1 / 132, 391 / 32760))  #290 (line in Coconut source)


# The beta function:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(digamma)  #272 (line in Coconut source)


def logBeta(a: float, b: float) -> float:  #297 (line in Coconut source)
    """
    logBeta :: Double -> Double -> Double
    -- -inf if one is negative, and inf if one is 0
    """  #301 (line in Coconut source)
    p, q = min(a, b), max(a, b)  #302 (line in Coconut source)
    if p < 0:  #303 (line in Coconut source)
        return m_neg_inf  #304 (line in Coconut source)
    elif p == 0:  #305 (line in Coconut source)
        return m_pos_inf  #306 (line in Coconut source)
    elif q < 10:  #307 (line in Coconut source)
        return logGamma(p) + logGamma(q) - logGamma(p + q)  #308 (line in Coconut source)
    c = logGammaCorrection(q) - logGammaCorrection(p + q)  #309 (line in Coconut source)
    if p >= 10:  #310 (line in Coconut source)
        return (  #311 (line in Coconut source)
            _math.log(q) * -0.5 + m_ln_sqrt_2_pi + logGammaCorrection(p) + c  #312 (line in Coconut source)
            + (p - 0.5) * _math.log(p / (p + q)) + q * log1p(-(p / (p + q))))  #313 (line in Coconut source)
    return logGamma(p) + c + p - p * _math.log(p + q) + (q - 0.5) * log1p(-(p / (p + q)))  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logBeta)  #297 (line in Coconut source)


@_coconut_tco  #318 (line in Coconut source)
def bd0(x: float, np: float) -> float:  #318 (line in Coconut source)
    """
    bd0 :: Double -> Double -> Double
    -- x * log (x / np) + np - x, without losing small ones
    """  #322 (line in Coconut source)
    if not _math.isfinite(x) or not _math.isfinite(np) or np == 0:  #323 (line in Coconut source)
        return _math.nan  #324 (line in Coconut source)
    elif abs(x - np) >= 0.1 * (x + np):  #325 (line in Coconut source)
        return x * _math.log(x / np) + np - x  #326 (line in Coconut source)
    v = (x - np) / (x + np)  #327 (line in Coconut source)
    return _coconut_tail_call_of(_bd0_series)(1, 2 * x * v * v * v, v * v, (x - np) * v)  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bd0)  #318 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def _bd0_series(j: int, term: float, vv: float, total: float) -> float:  #331 (line in Coconut source)
    while True:  #331 (line in Coconut source)
        new_total = total + term / (2 * j + 1)  #332 (line in Coconut source)
        if new_total == total:  #333 (line in Coconut source)
            return total  #334 (line in Coconut source)
        try:  #335 (line in Coconut source)
            _coconut_tre_check_0 = _bd0_series is _coconut_recursive_func_1  #335 (line in Coconut source)
        except _coconut.NameError:  #335 (line in Coconut source)
            _coconut_tre_check_0 = False  #335 (line in Coconut source)
        if _coconut_tre_check_0:  #335 (line in Coconut source)
            (j, term, vv, total,) = (j + 1, term * vv, vv, new_total,)  #335 (line in Coconut source)
            continue  #335 (line in Coconut source)
        else:  #335 (line in Coconut source)
            return _coconut_tail_call_of(_bd0_series)(j + 1, term * vv, vv, new_total)  #335 (line in Coconut source)
        return None  #331 (line in Coconut source)


_coconut_recursive_func_1 = _bd0_series  #331 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bd0_series)  #331 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def incompleteBeta(a: float, b: float, x: float) -> float:  #338 (line in Coconut source)
    """
    incompleteBeta :: Double -> Double -> Double -> Double
    -- the regularized incomplete beta function: from 0 to 1 for x from 0 to 1
    """  #342 (line in Coconut source)
    return _coconut_tail_call_of(incompleteBeta_)(logBeta(a, b), a, b, x)  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(incompleteBeta)  #338 (line in Coconut source)


@_coconut_tco  #346 (line in Coconut source)
def incompleteBeta_(beta: float, a: float, b: float, x: float) -> float:  #346 (line in Coconut source)
    """
    incompleteBeta_ :: Double -> Double -> Double -> Double -> Double
    -- incompleteBeta, given logBeta a b
    """  #350 (line in Coconut source)
    if not (a > 0 and b > 0):  #352 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"incompleteBeta_: a <= 0 || b <= 0. a={a} b={b} x={x}")  #352 (line in Coconut source)
    if not 0 <= x <= 1:  #353 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"incompleteBeta_: x out of [0,1] range. a={a} b={b} x={x}")  #353 (line in Coconut source)
    if x == 0 or x == 1:  #354 (line in Coconut source)
        return float(x)  #354 (line in Coconut source)
    if a >= (a + b) * x:  #355 (line in Coconut source)
        return _coconut_tail_call_of(_lower_beta)(beta, a, b, x, 1 - x)  #355 (line in Coconut source)
    return 1 - _lower_beta(beta, b, a, 1 - x, x)  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(incompleteBeta_)  #346 (line in Coconut source)


def _lower_beta(beta: float, p: float, q: float, x: float, cx: float) -> float:  #360 (line in Coconut source)
    """incompleteBeta, for an x up to the mean, by its continued fraction (Haskell's adds up a series)."""  #361 (line in Coconut source)
    _coconut_where_d_0 = 1 / _nonzero(1 - (p + q) * x / (p + 1))  #363 (line in Coconut source)


    return _beta_factor(beta, p, q, x, cx) / p * _beta_fraction(p, q, x, 1, 1.0, _coconut_where_d_0, _coconut_where_d_0)  #362 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lower_beta)  #360 (line in Coconut source)


@_coconut_tco  #366 (line in Coconut source)
def _beta_factor(beta: float, p: float, q: float, x: float, cx: float) -> float:  #366 (line in Coconut source)
    """x^p * cx^q / exp(beta)"""  #367 (line in Coconut source)
    if min(p, q) >= 10:  #368 (line in Coconut source)
# (what the large numbers have in common is left out)
        n = p + q  #370 (line in Coconut source)
        correction = logGammaCorrection(n) - logGammaCorrection(p) - logGammaCorrection(q)  #371 (line in Coconut source)
        return _math.sqrt(p / n * q / _math.tau) * _exp(correction - bd0(p, n * x) - bd0(q, n * cx))  #372 (line in Coconut source)
    prod = _pow(x, p) * _pow(cx, q)  #373 (line in Coconut source)
    if m_min_log < beta < m_max_log and m_tiny <= prod < m_pos_inf:  #375 (line in Coconut source)
        return prod / _math.exp(beta)  #375 (line in Coconut source)
    return _coconut_tail_call_of(_exp)(p * _math.log(x) + q * _math.log(cx) - beta)  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_beta_factor)  #366 (line in Coconut source)


def _nonzero(x: float) -> float:  #380 (line in Coconut source)
    return x if abs(x) >= 1e-300 else 1e-300  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonzero)  #380 (line in Coconut source)


@_coconut_tco  #383 (line in Coconut source)
def _beta_fraction(p: float, q: float, x: float, m: int, c: float, d: float, total: float) -> float:  #383 (line in Coconut source)
    """Lentz's method, by two terms at a time."""  #384 (line in Coconut source)
    while True:  #383 (line in Coconut source)
        even = m * (q - m) * x / ((p + 2 * m - 1) * (p + 2 * m))  #385 (line in Coconut source)
        d1, c1 = 1 / _nonzero(1 + even * d), _nonzero(1 + even / c)  #386 (line in Coconut source)
        odd = -(p + m) * (p + q + m) * x / ((p + 2 * m) * (p + 2 * m + 1))  #387 (line in Coconut source)
        d2, c2 = 1 / _nonzero(1 + odd * d1), _nonzero(1 + odd / c1)  #388 (line in Coconut source)
        new_total = total * d1 * c1 * d2 * c2  #389 (line in Coconut source)
        if abs(d2 * c2 - 1) <= m_epsilon or m > 100000:  #390 (line in Coconut source)
            return new_total  #391 (line in Coconut source)
        try:  #392 (line in Coconut source)
            _coconut_tre_check_0 = _beta_fraction is _coconut_recursive_func_2  #392 (line in Coconut source)
        except _coconut.NameError:  #392 (line in Coconut source)
            _coconut_tre_check_0 = False  #392 (line in Coconut source)
        if _coconut_tre_check_0:  #392 (line in Coconut source)
            (p, q, x, m, c, d, total,) = (p, q, x, m + 1, c2, d2, new_total,)  #392 (line in Coconut source)
            continue  #392 (line in Coconut source)
        else:  #392 (line in Coconut source)
            return _coconut_tail_call_of(_beta_fraction)(p, q, x, m + 1, c2, d2, new_total)  #392 (line in Coconut source)
        return None  #383 (line in Coconut source)


_coconut_recursive_func_2 = _beta_fraction  #383 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_beta_fraction)  #383 (line in Coconut source)


@_coconut_tco  #395 (line in Coconut source)
def _inverse_beta(a: float, b: float, p: float) -> float:  #395 (line in Coconut source)
    """
    invIncompleteBeta, for an x up to the mean, by Newton's method on the
    logarithms, which bisects where it would go too far. (math-functions has
    Halley's method, from more first guesses.)
    """  #400 (line in Coconut source)
    beta = logBeta(a, b)  #401 (line in Coconut source)
    high = _math.log(a / (a + b))  #402 (line in Coconut source)
# incompleteBeta(a, b, x) is x^a / (a * exp(beta)), except for a factor
#  between 1 and (1 - x)^(b - 1)
    guess = (_math.log(p) + _math.log(a) + beta) / a  #405 (line in Coconut source)
    low = guess - max(0.0, (b - 1) * log1p(-a / (a + b))) / a - 1e-6  #406 (line in Coconut source)

    def error_at(y: float) -> (_coconut.typing.Tuple[float, float]):  #408 (line in Coconut source)
        x = _math.exp(y)  #409 (line in Coconut source)
        height = incompleteBeta_(beta, a, b, x) if x < 1 else 1.0  #410 (line in Coconut source)
        return (  #411 (line in Coconut source)
            (_math.log(height / p), _exp(a * y + (b - 1) * log1p(-x) - beta) / height) if height > 0  #412 (line in Coconut source)
            else (m_neg_inf, 0.0))  #413 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(error_at, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut})  #408 (line in Coconut source)


    if guess < -700:  #416 (line in Coconut source)
        return _coconut_tail_call_of(_exp)(guess)  #416 (line in Coconut source)
    return _coconut_tail_call_of(_math.exp)(_newton(error_at, low, min(guess, high), high, 200))  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inverse_beta)  #395 (line in Coconut source)


@_coconut_tco  #419 (line in Coconut source)
def _newton(func: _coconut.typing.Callable[[float], (_coconut.typing.Tuple[float, float])], low: float, x: float, high: float, steps: int) -> float:  #419 (line in Coconut source)
    while True:  #419 (line in Coconut source)
        err, slope = func(x)  #420 (line in Coconut source)
        new_low, new_high = (low, x) if err > 0 else (x, high)  #421 (line in Coconut source)
        y = x - err / slope if slope > 0 else m_neg_inf  #422 (line in Coconut source)
        new_x = y if new_low <= y <= new_high else (new_low + new_high) / 2  #423 (line in Coconut source)
        if err == 0 or steps == 0 or abs(new_x - x) <= 2 * m_epsilon * abs(x):  #424 (line in Coconut source)
            return new_x  #425 (line in Coconut source)
        try:  #426 (line in Coconut source)
            _coconut_tre_check_0 = _newton is _coconut_recursive_func_3  #426 (line in Coconut source)
        except _coconut.NameError:  #426 (line in Coconut source)
            _coconut_tre_check_0 = False  #426 (line in Coconut source)
        if _coconut_tre_check_0:  #426 (line in Coconut source)
            (func, low, x, high, steps,) = (func, new_low, new_x, new_high, steps - 1,)  #426 (line in Coconut source)
            continue  #426 (line in Coconut source)
        else:  #426 (line in Coconut source)
            return _coconut_tail_call_of(_newton)(func, new_low, new_x, new_high, steps - 1)  #426 (line in Coconut source)
        return None  #419 (line in Coconut source)


_coconut_recursive_func_3 = _newton  #419 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_newton)  #419 (line in Coconut source)


@_coconut_tco  #429 (line in Coconut source)
def invIncompleteBeta(a: float, b: float, p: float) -> float:  #429 (line in Coconut source)
    """
    invIncompleteBeta :: Double -> Double -> Double -> Double
    -- the x for which incompleteBeta a b x is p
    """  #433 (line in Coconut source)
    if not (a > 0 and b > 0) or not 0 <= p <= 1:  #434 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"invIncompleteBeta: a and b must be positive, and p in [0,1] range. a={a} b={b} p={p}")  #435 (line in Coconut source)
    elif p == 0 or p == 1:  #436 (line in Coconut source)
        return float(p)  #437 (line in Coconut source)
# by whichever end it's nearer to
    elif incompleteBeta(a, b, a / (a + b)) < p:  #439 (line in Coconut source)
        return 1 - _inverse_beta(b, a, 1 - p)  #440 (line in Coconut source)
    return _coconut_tail_call_of(_inverse_beta)(a, b, p)  #441 (line in Coconut source)


# Others:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(invIncompleteBeta)  #429 (line in Coconut source)


def sinc(x: float) -> float:  #447 (line in Coconut source)
    """
    sinc :: Double -> Double
    -- sin(x) / x
    """  #451 (line in Coconut source)
    x2 = x * x  #452 (line in Coconut source)
    if abs(x) < 1.8250120749944284e-8:  #453 (line in Coconut source)
        return 1.0  #454 (line in Coconut source)
    elif abs(x) < 1.4284346431400855e-4:  #455 (line in Coconut source)
        return 1 - x2 / 6  #456 (line in Coconut source)
    elif abs(x) < 4.043633626430947e-3:  #457 (line in Coconut source)
        return 1 - x2 / 6 + x2 * x2 / 120  #458 (line in Coconut source)
    return _math.sin(x) / x  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinc)  #447 (line in Coconut source)


@_coconut_tco  #462 (line in Coconut source)
def log1pmx(x: float) -> float:  #462 (line in Coconut source)
    """
    log1pmx :: Double -> Double
    -- log (1 + x) - x
    """  #466 (line in Coconut source)
    if x < -1:  #467 (line in Coconut source)
        return _coconut_tail_call_of(error)("log1pmx: x is less than -1")  #468 (line in Coconut source)
    elif x == -1:  #469 (line in Coconut source)
        return m_neg_inf  #470 (line in Coconut source)
    elif abs(x) > 0.95:  #471 (line in Coconut source)
        return _math.log(1 + x) - x  #472 (line in Coconut source)
    elif abs(x) < m_epsilon:  #473 (line in Coconut source)
        return -(x * x) / 2  #474 (line in Coconut source)
    return -x * x * sumPowerSeries(-x, 1 / enumSequenceFrom(2))  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(log1pmx)  #462 (line in Coconut source)


@_coconut_tco  #478 (line in Coconut source)
def log2(n: int) -> int:  #478 (line in Coconut source)
    """
    log2 :: Int -> Int
    -- rounded down
    """  #482 (line in Coconut source)
    if n > 0:  #483 (line in Coconut source)
        return n.bit_length() - 1  #483 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"log2: nonpositive input, got {n}")  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(log2)  #478 (line in Coconut source)


@_coconut_tco  #486 (line in Coconut source)
def factorial(n: int) -> float:  #486 (line in Coconut source)
    """
    factorial :: Int -> Double
    -- infinite if n is more than 170
    """  #490 (line in Coconut source)
    if n < 0:  #492 (line in Coconut source)
        return _coconut_tail_call_of(error)("factorial: negative input")  #492 (line in Coconut source)
    return m_pos_inf if n > 170 else float(_math.factorial(n))  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(factorial)  #486 (line in Coconut source)


@_coconut_tco  #498 (line in Coconut source)
def logFactorial(n: int) -> float:  #498 (line in Coconut source)
    """
    logFactorial :: Integral a => a -> Double
    """  #501 (line in Coconut source)
    if n >= 0:  #502 (line in Coconut source)
        return _coconut_tail_call_of(logGamma)(n + 1)  #502 (line in Coconut source)
    return _coconut_tail_call_of(error)("logFactorial: negative input")  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logFactorial)  #498 (line in Coconut source)


@_coconut_tco  #505 (line in Coconut source)
def choose(n: int, k: int) -> float:  #505 (line in Coconut source)
    """
    choose :: Int -> Int -> Double
    -- how many ways there are to choose k of n things
    """  #509 (line in Coconut source)
    if not 0 <= k <= n:  #510 (line in Coconut source)
        return 0.0  #511 (line in Coconut source)
    elif min(k, n - k) > 1000:  #512 (line in Coconut source)
        return _coconut_tail_call_of(_exp)(logChoose(n, k))  #513 (line in Coconut source)
    _coconut_case_match_to_1 = safe_call(float, _math.comb(n, k))  #514 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #515 (line in Coconut source)
    if TYPE_CHECKING:  #515 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #515 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #515 (line in Coconut source)
        x = _coconut_sentinel  #515 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Expected):  #515 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Expected, 'Expected', 2)  # type: _coconut_matched_fields  #515 (line in Coconut source)
        if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_2[1] is None):  #515 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #515 (line in Coconut source)
            _coconut_case_match_check_1 = True  #515 (line in Coconut source)
    if _coconut_case_match_check_1:  #515 (line in Coconut source)
        x = _coconut_match_set_name_x  #515 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #515 (line in Coconut source)
        return x  #516 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #517 (line in Coconut source)
        if TYPE_CHECKING:  #517 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #517 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Expected):  #517 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Expected, 'Expected', 2)  # type: _coconut_matched_fields  #517 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #517 (line in Coconut source)
                _coconut_case_match_check_1 = True  #517 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #517 (line in Coconut source)
            return m_pos_inf  #518 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #514 (line in Coconut source)
        if TYPE_CHECKING:  #514 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #514 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Expected, 2)[0] or Expected):  #514 (line in Coconut source)
                _coconut.match_already_handled()  #514 (line in Coconut source)
            else:  #514 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #514 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #514 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(choose)  #505 (line in Coconut source)


@_coconut_tco  #521 (line in Coconut source)
def logChoose(n: int, k: int) -> float:  #521 (line in Coconut source)
    """
    logChoose :: Int -> Int -> Double
    """  #524 (line in Coconut source)
    if not 0 <= k <= n:  #526 (line in Coconut source)
        return m_neg_inf  #526 (line in Coconut source)
    if min(k, n - k) < 50:  #527 (line in Coconut source)
        return _coconut_tail_call_of(_math.log)(_math.comb(n, k))  #527 (line in Coconut source)
    return -_math.log(n + 1) - logBeta(n - k + 1, k + 1)  #528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logChoose)  #521 (line in Coconut source)


__all__ = [  #532 (line in Coconut source)
    "erf",  #533 (line in Coconut source)
    "erfc",  #534 (line in Coconut source)
    "log1p",  #535 (line in Coconut source)
    "expm1",  #536 (line in Coconut source)
    "invErf",  #537 (line in Coconut source)
    "invErfc",  #538 (line in Coconut source)
    "logGamma",  #539 (line in Coconut source)
    "logGammaL",  #540 (line in Coconut source)
    "logGammaCorrection",  #541 (line in Coconut source)
    "incompleteGamma",  #542 (line in Coconut source)
    "complIncompleteGamma",  #543 (line in Coconut source)
    "invIncompleteGamma",  #544 (line in Coconut source)
    "stirlingError",  #545 (line in Coconut source)
    "digamma",  #546 (line in Coconut source)
    "logBeta",  #547 (line in Coconut source)
    "incompleteBeta",  #548 (line in Coconut source)
    "incompleteBeta_",  #549 (line in Coconut source)
    "invIncompleteBeta",  #550 (line in Coconut source)
    "sinc",  #551 (line in Coconut source)
    "log1pmx",  #552 (line in Coconut source)
    "log2",  #553 (line in Coconut source)
    "factorial",  #554 (line in Coconut source)
    "logFactorial",  #555 (line in Coconut source)
    "choose",  #556 (line in Coconut source)
    "logChoose"]  #557 (line in Coconut source)
