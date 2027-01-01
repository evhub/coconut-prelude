#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xea4211d5

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
erf = _math.erf  #28 (line in Coconut source)

#: erfc :: Double -> Double
#: -- 1 - erf x, without losing small ones
erfc = _math.erfc  #32 (line in Coconut source)

#: log1p :: Double -> Double
#: -- log (1 + x)
log1p = _math.log1p  #36 (line in Coconut source)

#: expm1 :: Double -> Double
#: -- exp x - 1
expm1 = _math.expm1  #40 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def _exp(x: float) -> float:  #43 (line in Coconut source)
    """exp, which is infinite rather than an error if it's too large, as in Haskell."""  #44 (line in Coconut source)
    if x < 709.782712893384:  #45 (line in Coconut source)
        return _coconut_tail_call_of(_math.exp)(x)  #45 (line in Coconut source)
    return m_pos_inf  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exp)  #43 (line in Coconut source)


def _pow(x: float, y: float) -> float:  #48 (line in Coconut source)
    """x ** y for a positive x, or infinite if it's too large."""  #49 (line in Coconut source)
    _coconut_case_match_to_0 = safe_call((_coconut.operator.pow), x, y)  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_sentinel  #51 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, Expected)  #51 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0:  #51 (line in Coconut source)
        if TYPE_CHECKING:  #51 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #51 (line in Coconut source)
            _coconut_match_set_name_z = _coconut.unmatched  #51 (line in Coconut source)
            z = _coconut.unmatched  #51 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Expected)):  #51 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Expected, 'Expected', 2)  # type: _coconut_matched_fields  #51 (line in Coconut source)
            if (_coconut_match_temp_0 is not None) and (_coconut_match_temp_0[1] is None):  #51 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_match_temp_0[0]  #51 (line in Coconut source)
                _coconut_case_match_check_0 = True  #51 (line in Coconut source)
        if _coconut_case_match_check_0:  #51 (line in Coconut source)
            z = _coconut_match_set_name_z  #51 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #51 (line in Coconut source)
        return z  #52 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #53 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #53 (line in Coconut source)
            if TYPE_CHECKING:  #53 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #53 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Expected)):  #53 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Expected, 'Expected', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #53 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #53 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #53 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #53 (line in Coconut source)
            return m_pos_inf  #54 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #50 (line in Coconut source)
        if TYPE_CHECKING:  #50 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #50 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Expected, 2)[0] or Expected):  #50 (line in Coconut source)
                _coconut.match_already_handled()  #50 (line in Coconut source)
            else:  #50 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #50 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #50 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pow)  #48 (line in Coconut source)


def _guess_inverse(p: float) -> float:  #57 (line in Coconut source)
    """A first guess of invErfc(p) (and of invErf(1 - p))."""  #58 (line in Coconut source)
    _coconut_where_t_0 = _math.sqrt(-2 * _math.log(0.5 * p))  #60 (line in Coconut source)


    return -0.70711 * ((2.30753 + _coconut_where_t_0 * 0.27061) / (1 + _coconut_where_t_0 * (0.99229 + _coconut_where_t_0 * 0.04481)) - _coconut_where_t_0)  #59 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_guess_inverse)  #57 (line in Coconut source)


def _halley(wrong: _coconut.typing.Callable[[float], float], x: float) -> float:  #63 (line in Coconut source)
    _coconut_where_err_0 = wrong(x)  #65 (line in Coconut source)


    return x + _coconut_where_err_0 / (1.12837916709551257 * _math.exp(-x * x) - x * _coconut_where_err_0)  #64 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_halley)  #63 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def invErf(p: float) -> float:  #68 (line in Coconut source)
    """
    invErf :: Double -> Double
    -- of a number from -1 to 1
    """  #72 (line in Coconut source)
    if abs(p) == 1:  #73 (line in Coconut source)
        return p * m_pos_inf  #74 (line in Coconut source)
    elif not abs(p) < 1:  #75 (line in Coconut source)
        return _coconut_tail_call_of(error)("invErf: p must be in [-1,1] range")  #76 (line in Coconut source)
    elif abs(p) < 1e-8:  #77 (line in Coconut source)
        return p * _math.sqrt(_math.pi) / 2  #78 (line in Coconut source)
    improve = _coconut_lambda_partial(_halley, lambda x: abs(p) - erf(x))  #79 (line in Coconut source)
    return _coconut_tail_call_of(_math.copysign)(improve(improve(_guess_inverse(1 - abs(p)))), p)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(invErf)  #68 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def invErfc(p: float) -> float:  #83 (line in Coconut source)
    """
    invErfc :: Double -> Double
    -- of a number from 0 to 2
    """  #87 (line in Coconut source)
    if p == 0:  #88 (line in Coconut source)
        return m_pos_inf  #89 (line in Coconut source)
    elif p == 2:  #90 (line in Coconut source)
        return m_neg_inf  #91 (line in Coconut source)
    elif not 0 < p < 2:  #92 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"invErfc: p must be in [0,2] got {p}")  #93 (line in Coconut source)
    small = min(p, 2 - p)  #94 (line in Coconut source)
    improve = _coconut_lambda_partial(_halley, lambda x: erfc(x) - small)  #95 (line in Coconut source)
    x = improve(improve(_guess_inverse(small)))  #96 (line in Coconut source)
    return x if p <= 1 else -x  #97 (line in Coconut source)


# The gamma function:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(invErfc)  #83 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def logGamma(x: float) -> float:  #103 (line in Coconut source)
    """
    logGamma :: Double -> Double
    -- infinite if x isn't positive
    """  #107 (line in Coconut source)
    if x > 0:  #108 (line in Coconut source)
        return _coconut_tail_call_of(_math.lgamma)(x)  #108 (line in Coconut source)
    return m_pos_inf  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logGamma)  #103 (line in Coconut source)


logGammaL = logGamma  #111 (line in Coconut source)


#: Coefficients for logGammaCorrection.
_correction = (  #115 (line in Coconut source)
    0.16663894804518634,  #116 (line in Coconut source)
    -1.384948176067564e-05,  #117 (line in Coconut source)
    9.81082564692473e-09,  #118 (line in Coconut source)
    -1.809129475572494e-11,  #119 (line in Coconut source)
    6.221098041892606e-14, -3.399615005417722e-16, 2.683181998482699e-18)  #120 (line in Coconut source)


def logGammaCorrection(x: float) -> float:  #124 (line in Coconut source)
    """
    logGammaCorrection :: Double -> Double
    -- what Stirling's approximation of logGamma x leaves out, if x is at
    --  least 10
    """  #129 (line in Coconut source)
    return (  #130 (line in Coconut source)
        _math.nan if x < 10  #131 (line in Coconut source)
        else chebyshevBroucke(  #132 (line in Coconut source)
            200 / (x * x) - 1, _correction  #133 (line in Coconut source)
        ) / x if x < 94906265.62425156  #134 (line in Coconut source)
        else 1 / (x * 12))  #135 (line in Coconut source)


#: Coefficients for _uniform_expansion.
if not TYPE_CHECKING: _coconut_lazy_annotate_def(logGammaCorrection)  #124 (line in Coconut source)


_temme = (  #140 (line in Coconut source)
    1.0,  #141 (line in Coconut source)
    -0.33333333333333337,  #142 (line in Coconut source)
    0.08333333333333333,  #143 (line in Coconut source)
    -0.014814814814814815,  #144 (line in Coconut source)
    0.0011574074074074073,  #145 (line in Coconut source)
    0.00035273368606701937,  #146 (line in Coconut source)
    -0.00017875514403292183,  #147 (line in Coconut source)
    3.919263178522438e-05,  #148 (line in Coconut source)
    -2.1854485106799924e-06,  #149 (line in Coconut source)
    -1.85406221071516e-06,  #150 (line in Coconut source)
    8.296711340953085e-07,  #151 (line in Coconut source)
    -1.766595273682608e-07,  #152 (line in Coconut source)
    6.707853543401498e-09,  #153 (line in Coconut source)
    1.0261809784240307e-08,  #154 (line in Coconut source)
    -4.382036018453354e-09,  #155 (line in Coconut source)
    9.14769958223679e-10,  #156 (line in Coconut source)
    -2.551419399494625e-11,  #157 (line in Coconut source)
    -5.830772132550426e-11,  #158 (line in Coconut source)
    2.4361948020667415e-11,  #159 (line in Coconut source)
    -5.027669280114176e-12,  #160 (line in Coconut source)
    1.1004392031956135e-13,  #161 (line in Coconut source)
    3.371763262400985e-13)  #162 (line in Coconut source)


def incompleteGamma(a: float, x: float) -> float:  #166 (line in Coconut source)
    """
    incompleteGamma :: Double -> Double -> Double
    -- the regularized lower incomplete gamma function: from 0 to 1 for x from
    --  0 to infinity
    """  #171 (line in Coconut source)
    _coconut_where_tail_0, _coconut_where_is_upper_0 = _gamma_tail(a, x)  #173 (line in Coconut source)


    return 1 - _coconut_where_tail_0 if _coconut_where_is_upper_0 else _coconut_where_tail_0  #172 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(incompleteGamma)  #166 (line in Coconut source)


def complIncompleteGamma(a: float, x: float) -> float:  #176 (line in Coconut source)
    """
    -- (not in Haskell) 1 - incompleteGamma a x, without losing small ones
    """  #179 (line in Coconut source)
    _coconut_where_tail_1, _coconut_where_is_upper_1 = _gamma_tail(a, x)  #181 (line in Coconut source)


    return _coconut_where_tail_1 if _coconut_where_is_upper_1 else 1 - _coconut_where_tail_1  #180 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(complIncompleteGamma)  #176 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def _gamma_tail(a: float, x: float) -> (_coconut.typing.Tuple[float, bool]):  #184 (line in Coconut source)
    """incompleteGamma, or what it is from 1, and True."""  #185 (line in Coconut source)
    if not a > 0 or not x >= 0:  #186 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"incompleteGamma: Domain error z={a} x={x}")  #187 (line in Coconut source)
    elif x == 0 or x == m_pos_inf:  #188 (line in Coconut source)
        return (0.0, x > 0)  #189 (line in Coconut source)
    elif x < 1.4901161193847656e-8 and a > 1:  #190 (line in Coconut source)
        return (_pow(x, a) / a / _exp(logGamma(a)) * (1 - a * x / (a + 1)), False)  #191 (line in Coconut source)
    elif x < 1.1:  #192 (line in Coconut source)
        least = 0.75 * x if x >= 0.5 else -0.4 / _math.log(x)  #193 (line in Coconut source)
        return (_lower_series(a, x) if least < a else _alternating_series(a, x), False)  #194 (line in Coconut source)
    mu = (x - a) / a  #195 (line in Coconut source)
    if a > 20 and (a > 200 and 20 / a > mu * mu or abs(mu) < 0.4):  #196 (line in Coconut source)
        return (_uniform_expansion(a, mu), mu > 0)  #197 (line in Coconut source)
    elif x - 1 / (3 * x) < a:  #198 (line in Coconut source)
        return (_lower_series(a, x), False)  #199 (line in Coconut source)
    fraction = evalContFractionB(  #200 (line in Coconut source)
        enumSequenceFrom(0).__fmap__(lambda k: (k * (a - k), x - a + 2 * k + 1)))  #201 (line in Coconut source)
    return (_exp(_math.log(x) * a - x - logGamma(a)) / fraction, True)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gamma_tail)  #184 (line in Coconut source)


def _lower_series(a: float, x: float) -> float:  #206 (line in Coconut source)
    _coconut_where_factor_0 = (  #208 (line in Coconut source)
        _pow(x, a) / (_math.exp(x) * _math.exp(logGamma(a + 1))) if a < 10  #209 (line in Coconut source)
        else _pow(x * _math.e / a, a) / _math.exp(x) / _math.sqrt(  #210 (line in Coconut source)
            _math.tau * a  #211 (line in Coconut source)
        ) / _math.exp(logGammaCorrection(a))  #212 (line in Coconut source)
        if a < 700 and x < 700  #213 (line in Coconut source)
        else _pow(x * _math.e / a * _math.exp(-x / a), a)  #214 (line in Coconut source)
        / _math.sqrt(_math.tau * a) / _math.exp(logGammaCorrection(a)))  #215 (line in Coconut source)


    return sumPowerSeries(x, scanSequence((_coconut.operator.truediv), 1.0, enumSequenceFrom(a + 1))) * _coconut_where_factor_0  #207 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lower_series)  #206 (line in Coconut source)


def _alternating_series(a: float, x: float) -> float:  #219 (line in Coconut source)
    return (sumPowerSeries(  #220 (line in Coconut source)
            -x, scanSequence((_coconut.operator.truediv), 1.0, enumSequenceFrom(1)) / enumSequenceFrom(a))  #221 (line in Coconut source)
        * _pow(x, a) / _exp(logGamma(a)))  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alternating_series)  #219 (line in Coconut source)


def _uniform_expansion(a: float, mu: float) -> float:  #227 (line in Coconut source)
    """Whichever tail is smaller, by Temme's expansion, for a large a, and an x near it."""  #228 (line in Coconut source)
    y = -log1pmx(mu)  #229 (line in Coconut source)
    eta = _math.copysign(_math.sqrt(2 * y), mu)  #230 (line in Coconut source)

    # the terms are defined from the last one down, each by the one two after it
    def term(state: (_coconut.typing.Tuple[float, float, float]), i: int) -> (_coconut.typing.Tuple[float, float, float]):  #233 (line in Coconut source)
        before, last, total = state  #234 (line in Coconut source)
        t = _temme[i] + (i + 1) * before / a  #235 (line in Coconut source)
        return (last, t, eta * total + t)  #236 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(term, None, lambda: {"_coconut": lambda: _coconut, "float": lambda: float, "int": lambda: int})  #233 (line in Coconut source)


    total = reduce(term, range(len(_temme) - 3, 0, -1), (_temme[-1], _temme[-2], 0.0))[2]  #238 (line in Coconut source)
    rest = (  #239 (line in Coconut source)
        _math.exp(-(a * y))  #240 (line in Coconut source)
        / _math.sqrt(_math.tau * a)  #241 (line in Coconut source)
        * total  #242 (line in Coconut source)
        / _math.exp(logGammaCorrection(a)))  #243 (line in Coconut source)
    return 0.5 * erfc(abs(eta) * _math.sqrt(a / 2)) + (rest if mu > 0 else -rest)  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_uniform_expansion)  #227 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def invIncompleteGamma(a: float, p: float) -> float:  #248 (line in Coconut source)
    """
    invIncompleteGamma :: Double -> Double -> Double
    -- the x for which incompleteGamma a x is p
    """  #252 (line in Coconut source)
    if not a > 0 or not 0 <= p <= 1:  #253 (line in Coconut source)
        return _coconut_tail_call_of(error)(  #254 (line in Coconut source)
            f"invIncompleteGamma: a must be positive, and p in [0,1] range. a={a} p={p}")  #255 (line in Coconut source)
    elif p == 0 or p == 1:  #257 (line in Coconut source)
        return 0.0 if p == 0 else m_pos_inf  #258 (line in Coconut source)
    return _coconut_tail_call_of(_improve_gamma)(a, p, 0, _guess_gamma(a, p))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(invIncompleteGamma)  #248 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def _guess_gamma(a: float, p: float) -> float:  #262 (line in Coconut source)
    if a > 1:  #263 (line in Coconut source)
        t = _math.sqrt(-2 * _math.log(min(p, 1 - p)))  #264 (line in Coconut source)
        x = (2.30753 + t * 0.27061) / (1 + t * (0.99229 + t * 0.04481)) - t  #265 (line in Coconut source)
        return max(  #266 (line in Coconut source)
            1e-3,  #267 (line in Coconut source)
            a * (1 - 1 / (9 * a) - (-x if p < 0.5 else x) / (3 * _math.sqrt(a)))**3)  #268 (line in Coconut source)
    split = 1 - a * (0.253 + a * 0.12)  #270 (line in Coconut source)
    if p < split:  #273 (line in Coconut source)
        return _coconut_tail_call_of(_pow)(p / split, 1 / a)  #272 (line in Coconut source)
    return 1 - _math.log(1 - (p - split) / (1 - split))  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_guess_gamma)  #262 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def _improve_gamma(a: float, p: float, i: int, x: float) -> float:  #278 (line in Coconut source)
    """Halley's method, up to twelve times."""  #279 (line in Coconut source)
    while True:  #278 (line in Coconut source)
        if x == 0:  #280 (line in Coconut source)
            return 0.0  #281 (line in Coconut source)
        slope = _exp(-x + (a - 1) * _math.log(x) - logGamma(a))  #282 (line in Coconut source)
        if slope == m_pos_inf or slope == 0:  #283 (line in Coconut source)
            return 0.0 if slope else x  #284 (line in Coconut source)
        u = (incompleteGamma(a, x) - p) / slope  #285 (line in Coconut source)
        dx = u / (1 - 0.5 * min(1.0, u * ((a - 1) / x - 1)))  #286 (line in Coconut source)
        new_x = 0.5 * x if x < dx else x - dx  #287 (line in Coconut source)
        if i >= 12 or abs(dx) < 1e-8 * new_x:  #288 (line in Coconut source)
            return new_x  #289 (line in Coconut source)
        try:  #290 (line in Coconut source)
            _coconut_tre_check_0 = _improve_gamma is _coconut_recursive_func_0  #290 (line in Coconut source)
        except _coconut.NameError:  #290 (line in Coconut source)
            _coconut_tre_check_0 = False  #290 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #290 (line in Coconut source)
            (a, p, i, x,) = (a, p, i + 1, new_x,)  #290 (line in Coconut source)
            continue  #290 (line in Coconut source)
        else:  #290 (line in Coconut source)
            return _coconut_tail_call_of(_improve_gamma)(a, p, i + 1, new_x)  #290 (line in Coconut source)
        return None  #278 (line in Coconut source)



_coconut_recursive_func_0 = _improve_gamma  #278 (line in Coconut source)
#: Stirling's error for 0, 0.5, 1, ..., 15.
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_improve_gamma)  #278 (line in Coconut source)


_stirling_errors = (  #294 (line in Coconut source)
    0.0,  #295 (line in Coconut source)
    0.15342640972002736,  #296 (line in Coconut source)
    0.08106146679532726,  #297 (line in Coconut source)
    0.05481412105191765,  #298 (line in Coconut source)
    0.0413406959554093,  #299 (line in Coconut source)
    0.03316287351993629,  #300 (line in Coconut source)
    0.02767792568499834,  #301 (line in Coconut source)
    0.023746163656297496,  #302 (line in Coconut source)
    0.020790672103765093,  #303 (line in Coconut source)
    0.018488450532673187,  #304 (line in Coconut source)
    0.016644691189821193,  #305 (line in Coconut source)
    0.015134973221917378,  #306 (line in Coconut source)
    0.013876128823070748,  #307 (line in Coconut source)
    0.012810465242920227,  #308 (line in Coconut source)
    0.01189670994589177,  #309 (line in Coconut source)
    0.011104559758206917,  #310 (line in Coconut source)
    0.010411265261972096,  #311 (line in Coconut source)
    0.009799416126158804,  #312 (line in Coconut source)
    0.009255462182712733,  #313 (line in Coconut source)
    0.008768700134139386,  #314 (line in Coconut source)
    0.00833056343336287,  #315 (line in Coconut source)
    0.00793411456431402,  #316 (line in Coconut source)
    0.007573675487951841,  #317 (line in Coconut source)
    0.007244554301320383,  #318 (line in Coconut source)
    0.00694284010720953,  #319 (line in Coconut source)
    0.006665247032707682,  #320 (line in Coconut source)
    0.006408994188004207,  #321 (line in Coconut source)
    0.006171712263039458,  #322 (line in Coconut source)
    0.0059513701127588475,  #323 (line in Coconut source)
    0.0057462165130101155,  #324 (line in Coconut source)
    0.005554733551962801)  #325 (line in Coconut source)
_stirling = (1 / 12, -1 / 360, 1 / 1260, -1 / 1680, 1 / 1188)  #327 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def stirlingError(n: float) -> float:  #330 (line in Coconut source)
    """
    stirlingError :: Double -> Double
    -- log(n!) - log(sqrt(2 * pi * n) * (n / e)^n)
    """  #334 (line in Coconut source)
    if n <= 15 and n + n == int(n + n):  #336 (line in Coconut source)
        return _stirling_errors[int(n + n)]  #336 (line in Coconut source)
    if n <= 15:  #337 (line in Coconut source)
        return logGamma(n + 1) - (n + 0.5) * _math.log(n) + n - m_ln_sqrt_2_pi  #337 (line in Coconut source)
    return _coconut_tail_call_of(evaluateOddPolynomial)(  #338 (line in Coconut source)
            1 / n, _stirling[:2 if n > 500 else 3 if n > 80 else 4 if n > 35 else 5])  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stirlingError)  #330 (line in Coconut source)


@_coconut_tco  #344 (line in Coconut source)
def digamma(x: float) -> float:  #344 (line in Coconut source)
    """
    digamma :: Double -> Double
    -- the derivative of logGamma
    """  #348 (line in Coconut source)
    if not _math.isfinite(x):  #349 (line in Coconut source)
        return _math.nan  #350 (line in Coconut source)
    elif x <= 0 and x == int(x):  #351 (line in Coconut source)
        return m_neg_inf  #352 (line in Coconut source)
    elif x < 0:  #353 (line in Coconut source)
        return digamma(1 - x) + _math.pi / _math.tan(-_math.pi * x)  #354 (line in Coconut source)
    elif x <= 1e-6:  #355 (line in Coconut source)
        return -m_eulerMascheroni - 1 / x + 1.6449340668482264365 * x  #356 (line in Coconut source)
    # digamma(x) is digamma(x + 1) - 1 / x
    steps = max(0, _math.ceil(12 - x))  #358 (line in Coconut source)
    y = x + steps  #359 (line in Coconut source)
    r = reduce(lambda total, i: total - 1 / (x + i), range(steps), 0.0)  #360 (line in Coconut source)
    return _coconut_tail_call_of(evaluateEvenPolynomial)(  #361 (line in Coconut source)
        1 / y, (  #362 (line in Coconut source)
            r + _math.log(y) - 0.5 / y,  #364 (line in Coconut source)
            -1 / 12,  #365 (line in Coconut source)
            1 / 120,  #366 (line in Coconut source)
            -1 / 252,  #367 (line in Coconut source)
            1 / 240,  #368 (line in Coconut source)
            -1 / 132,  #369 (line in Coconut source)
            391 / 32760))  #370 (line in Coconut source)


# The beta function:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(digamma)  #344 (line in Coconut source)


def logBeta(a: float, b: float) -> float:  #378 (line in Coconut source)
    """
    logBeta :: Double -> Double -> Double
    -- -inf if one is negative, and inf if one is 0
    """  #382 (line in Coconut source)
    p, q = min(a, b), max(a, b)  #383 (line in Coconut source)
    if p < 0:  #384 (line in Coconut source)
        return m_neg_inf  #385 (line in Coconut source)
    elif p == 0:  #386 (line in Coconut source)
        return m_pos_inf  #387 (line in Coconut source)
    elif q < 10:  #388 (line in Coconut source)
        return logGamma(p) + logGamma(q) - logGamma(p + q)  #389 (line in Coconut source)
    c = logGammaCorrection(q) - logGammaCorrection(p + q)  #390 (line in Coconut source)
    if p >= 10:  #391 (line in Coconut source)
        return (  #392 (line in Coconut source)
            _math.log(q) * -0.5 + m_ln_sqrt_2_pi + logGammaCorrection(p) + c  #393 (line in Coconut source)
            + (p - 0.5) * _math.log(p / (p + q)) + q * log1p(-(p / (p + q))))  #394 (line in Coconut source)
    return logGamma(p) + c + p - p * _math.log(p + q) + (q - 0.5) * log1p(-(p / (p + q)))  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logBeta)  #378 (line in Coconut source)


@_coconut_tco  #399 (line in Coconut source)
def bd0(x: float, np: float) -> float:  #399 (line in Coconut source)
    """
    bd0 :: Double -> Double -> Double
    -- x * log (x / np) + np - x, without losing small ones
    """  #403 (line in Coconut source)
    if not _math.isfinite(x) or not _math.isfinite(np) or np == 0:  #404 (line in Coconut source)
        return _math.nan  #405 (line in Coconut source)
    elif abs(x - np) >= 0.1 * (x + np):  #406 (line in Coconut source)
        return x * _math.log(x / np) + np - x  #407 (line in Coconut source)
    v = (x - np) / (x + np)  #408 (line in Coconut source)
    return _coconut_tail_call_of(_bd0_series)(1, 2 * x * v * v * v, v * v, (x - np) * v)  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bd0)  #399 (line in Coconut source)


@_coconut_tco  #412 (line in Coconut source)
def _bd0_series(j: int, term: float, vv: float, total: float) -> float:  #412 (line in Coconut source)
    while True:  #412 (line in Coconut source)
        new_total = total + term / (2 * j + 1)  #413 (line in Coconut source)
        if new_total == total:  #414 (line in Coconut source)
            return total  #415 (line in Coconut source)
        try:  #416 (line in Coconut source)
            _coconut_tre_check_0 = _bd0_series is _coconut_recursive_func_1  #416 (line in Coconut source)
        except _coconut.NameError:  #416 (line in Coconut source)
            _coconut_tre_check_0 = False  #416 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #416 (line in Coconut source)
            (j, term, vv, total,) = (j + 1, term * vv, vv, new_total,)  #416 (line in Coconut source)
            continue  #416 (line in Coconut source)
        else:  #416 (line in Coconut source)
            return _coconut_tail_call_of(_bd0_series)(j + 1, term * vv, vv, new_total)  #416 (line in Coconut source)
        return None  #412 (line in Coconut source)


_coconut_recursive_func_1 = _bd0_series  #412 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bd0_series)  #412 (line in Coconut source)


@_coconut_tco  #419 (line in Coconut source)
def incompleteBeta(a: float, b: float, x: float) -> float:  #419 (line in Coconut source)
    """
    incompleteBeta :: Double -> Double -> Double -> Double
    -- the regularized incomplete beta function: from 0 to 1 for x from 0 to 1
    """  #423 (line in Coconut source)
    return _coconut_tail_call_of(incompleteBeta_)(logBeta(a, b), a, b, x)  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(incompleteBeta)  #419 (line in Coconut source)


@_coconut_tco  #427 (line in Coconut source)
def incompleteBeta_(beta: float, a: float, b: float, x: float) -> float:  #427 (line in Coconut source)
    """
    incompleteBeta_ :: Double -> Double -> Double -> Double -> Double
    -- incompleteBeta, given logBeta a b
    """  #431 (line in Coconut source)
    if not (a > 0 and b > 0):  #434 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"incompleteBeta_: a <= 0 || b <= 0. a={a} b={b} x={x}")  #433 (line in Coconut source)
    if not 0 <= x <= 1:  #437 (line in Coconut source)
        return _coconut_tail_call_of(error)(  #435 (line in Coconut source)
                f"incompleteBeta_: x out of [0,1] range. a={a} b={b} x={x}")  #436 (line in Coconut source)
    if x == 0 or x == 1:  #438 (line in Coconut source)
        return float(x)  #438 (line in Coconut source)
    if a >= (a + b) * x:  #439 (line in Coconut source)
        return _coconut_tail_call_of(_lower_beta)(beta, a, b, x, 1 - x)  #439 (line in Coconut source)
    return 1 - _lower_beta(beta, b, a, 1 - x, x)  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(incompleteBeta_)  #427 (line in Coconut source)


def _lower_beta(beta: float, p: float, q: float, x: float, cx: float) -> float:  #444 (line in Coconut source)
    """incompleteBeta, for an x up to the mean, by its continued fraction (Haskell's adds up a series)."""  #445 (line in Coconut source)
    _coconut_where_d_0 = 1 / _nonzero(1 - (p + q) * x / (p + 1))  #447 (line in Coconut source)


    return _beta_factor(beta, p, q, x, cx) / p * _beta_fraction(p, q, x, 1, 1.0, _coconut_where_d_0, _coconut_where_d_0)  #446 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lower_beta)  #444 (line in Coconut source)


@_coconut_tco  #450 (line in Coconut source)
def _beta_factor(beta: float, p: float, q: float, x: float, cx: float) -> float:  #450 (line in Coconut source)
    """x^p * cx^q / exp(beta)"""  #451 (line in Coconut source)
    if min(p, q) >= 10:  #452 (line in Coconut source)
        # (what the large numbers have in common is left out)
        n = p + q  #454 (line in Coconut source)
        correction = (  #455 (line in Coconut source)
            logGammaCorrection(n) - logGammaCorrection(p) - logGammaCorrection(q))  #456 (line in Coconut source)
        return _math.sqrt(p / n * q / _math.tau) * _exp(  #458 (line in Coconut source)
            correction - bd0(p, n * x) - bd0(q, n * cx))  #459 (line in Coconut source)
    prod = _pow(x, p) * _pow(cx, q)  #461 (line in Coconut source)
    if m_min_log < beta < m_max_log and m_tiny <= prod < m_pos_inf:  #464 (line in Coconut source)
        return prod / _math.exp(beta)  #463 (line in Coconut source)
    return _coconut_tail_call_of(_exp)(p * _math.log(x) + q * _math.log(cx) - beta)  #465 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_beta_factor)  #450 (line in Coconut source)


def _nonzero(x: float) -> float:  #469 (line in Coconut source)
    return x if abs(x) >= 1e-300 else 1e-300  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonzero)  #469 (line in Coconut source)


@_coconut_tco  #472 (line in Coconut source)
def _beta_fraction(  #472 (line in Coconut source)
    p: float,  #473 (line in Coconut source)
    q: float,  #474 (line in Coconut source)
    x: float,  #475 (line in Coconut source)
    m: int,  #476 (line in Coconut source)
    c: float,  #477 (line in Coconut source)
    d: float,  #478 (line in Coconut source)
    total: float  #479 (line in Coconut source)
    ) -> float:  #480 (line in Coconut source)
    """Lentz's method, by two terms at a time."""  #481 (line in Coconut source)
    while True:  #472 (line in Coconut source)
        even = m * (q - m) * x / ((p + 2 * m - 1) * (p + 2 * m))  #482 (line in Coconut source)
        d1, c1 = 1 / _nonzero(1 + even * d), _nonzero(1 + even / c)  #483 (line in Coconut source)
        odd = -(p + m) * (p + q + m) * x / ((p + 2 * m) * (p + 2 * m + 1))  #484 (line in Coconut source)
        d2, c2 = 1 / _nonzero(1 + odd * d1), _nonzero(1 + odd / c1)  #485 (line in Coconut source)
        new_total = total * d1 * c1 * d2 * c2  #486 (line in Coconut source)
        if abs(d2 * c2 - 1) <= m_epsilon or m > 100000:  #487 (line in Coconut source)
            return new_total  #488 (line in Coconut source)
        try:  #489 (line in Coconut source)
            _coconut_tre_check_0 = _beta_fraction is _coconut_recursive_func_2  #489 (line in Coconut source)
        except _coconut.NameError:  #489 (line in Coconut source)
            _coconut_tre_check_0 = False  #489 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #489 (line in Coconut source)
            (p, q, x, m, c, d, total,) = (p, q, x, m + 1, c2, d2, new_total,)  #489 (line in Coconut source)
            continue  #489 (line in Coconut source)
        else:  #489 (line in Coconut source)
            return _coconut_tail_call_of(_beta_fraction)(p, q, x, m + 1, c2, d2, new_total)  #489 (line in Coconut source)
        return None  #472 (line in Coconut source)


_coconut_recursive_func_2 = _beta_fraction  #472 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_beta_fraction)  #472 (line in Coconut source)


@_coconut_tco  #492 (line in Coconut source)
def _inverse_beta(a: float, b: float, p: float) -> float:  #492 (line in Coconut source)
    """
    invIncompleteBeta, for an x up to the mean, by Newton's method on the
    logarithms, which bisects where it would go too far. (math-functions has
    Halley's method, from more first guesses.)
    """  #497 (line in Coconut source)
    beta = logBeta(a, b)  #498 (line in Coconut source)
    high = _math.log(a / (a + b))  #499 (line in Coconut source)
    # incompleteBeta(a, b, x) is x^a / (a * exp(beta)), except for a factor
    #  between 1 and (1 - x)^(b - 1)
    guess = (_math.log(p) + _math.log(a) + beta) / a  #502 (line in Coconut source)
    low = guess - max(0.0, (b - 1) * log1p(-a / (a + b))) / a - 1e-6  #503 (line in Coconut source)

    def error_at(y: float) -> (_coconut.typing.Tuple[float, float]):  #505 (line in Coconut source)
        x = _math.exp(y)  #506 (line in Coconut source)
        height = incompleteBeta_(beta, a, b, x) if x < 1 else 1.0  #507 (line in Coconut source)
        return (  #508 (line in Coconut source)
            (_math.log(height / p), _exp(a * y + (b - 1) * log1p(-x) - beta) / height)  #509 (line in Coconut source)
            if height > 0  #510 (line in Coconut source)
            else (m_neg_inf, 0.0))  #511 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(error_at, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut})  #505 (line in Coconut source)


    if guess < -700:  #516 (line in Coconut source)
        return _coconut_tail_call_of(_exp)(guess)  #515 (line in Coconut source)
    return _coconut_tail_call_of(_math.exp)(_newton(error_at, low, min(guess, high), high, 200))  #517 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inverse_beta)  #492 (line in Coconut source)


@_coconut_tco  #521 (line in Coconut source)
def _newton(  #521 (line in Coconut source)
    func: _coconut.typing.Callable[[float], (_coconut.typing.Tuple[float, float])],  #522 (line in Coconut source)
    low: float,  #523 (line in Coconut source)
    x: float,  #524 (line in Coconut source)
    high: float,  #525 (line in Coconut source)
    steps: int  #526 (line in Coconut source)
    ) -> float:  #527 (line in Coconut source)
    while True:  #521 (line in Coconut source)
        err, slope = func(x)  #528 (line in Coconut source)
        new_low, new_high = (low, x) if err > 0 else (x, high)  #529 (line in Coconut source)
        y = x - err / slope if slope > 0 else m_neg_inf  #530 (line in Coconut source)
        new_x = y if new_low <= y <= new_high else (new_low + new_high) / 2  #531 (line in Coconut source)
        if err == 0 or steps == 0 or abs(new_x - x) <= 2 * m_epsilon * abs(x):  #532 (line in Coconut source)
            return new_x  #533 (line in Coconut source)
        try:  #534 (line in Coconut source)
            _coconut_tre_check_0 = _newton is _coconut_recursive_func_3  #534 (line in Coconut source)
        except _coconut.NameError:  #534 (line in Coconut source)
            _coconut_tre_check_0 = False  #534 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #534 (line in Coconut source)
            (func, low, x, high, steps,) = (func, new_low, new_x, new_high, steps - 1,)  #534 (line in Coconut source)
            continue  #534 (line in Coconut source)
        else:  #534 (line in Coconut source)
            return _coconut_tail_call_of(_newton)(func, new_low, new_x, new_high, steps - 1)  #534 (line in Coconut source)
        return None  #521 (line in Coconut source)


_coconut_recursive_func_3 = _newton  #521 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_newton)  #521 (line in Coconut source)


@_coconut_tco  #537 (line in Coconut source)
def invIncompleteBeta(a: float, b: float, p: float) -> float:  #537 (line in Coconut source)
    """
    invIncompleteBeta :: Double -> Double -> Double -> Double
    -- the x for which incompleteBeta a b x is p
    """  #541 (line in Coconut source)
    if not (a > 0 and b > 0) or not 0 <= p <= 1:  #542 (line in Coconut source)
        return _coconut_tail_call_of(error)(  #543 (line in Coconut source)
            f"invIncompleteBeta: a and b must be positive, and p in [0,1] range. a={a} b={b} p={p}")  #544 (line in Coconut source)
    elif p == 0 or p == 1:  #546 (line in Coconut source)
        return float(p)  #547 (line in Coconut source)
    # by whichever end it's nearer to
    elif incompleteBeta(a, b, a / (a + b)) < p:  #549 (line in Coconut source)
        return 1 - _inverse_beta(b, a, 1 - p)  #550 (line in Coconut source)
    return _coconut_tail_call_of(_inverse_beta)(a, b, p)  #551 (line in Coconut source)


# Others:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(invIncompleteBeta)  #537 (line in Coconut source)


def sinc(x: float) -> float:  #557 (line in Coconut source)
    """
    sinc :: Double -> Double
    -- sin(x) / x
    """  #561 (line in Coconut source)
    x2 = x * x  #562 (line in Coconut source)
    if abs(x) < 1.8250120749944284e-8:  #563 (line in Coconut source)
        return 1.0  #564 (line in Coconut source)
    elif abs(x) < 1.4284346431400855e-4:  #565 (line in Coconut source)
        return 1 - x2 / 6  #566 (line in Coconut source)
    elif abs(x) < 4.043633626430947e-3:  #567 (line in Coconut source)
        return 1 - x2 / 6 + x2 * x2 / 120  #568 (line in Coconut source)
    return _math.sin(x) / x  #569 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinc)  #557 (line in Coconut source)


@_coconut_tco  #572 (line in Coconut source)
def log1pmx(x: float) -> float:  #572 (line in Coconut source)
    """
    log1pmx :: Double -> Double
    -- log (1 + x) - x
    """  #576 (line in Coconut source)
    if x < -1:  #577 (line in Coconut source)
        return _coconut_tail_call_of(error)("log1pmx: x is less than -1")  #578 (line in Coconut source)
    elif x == -1:  #579 (line in Coconut source)
        return m_neg_inf  #580 (line in Coconut source)
    elif abs(x) > 0.95:  #581 (line in Coconut source)
        return _math.log(1 + x) - x  #582 (line in Coconut source)
    elif abs(x) < m_epsilon:  #583 (line in Coconut source)
        return -(x * x) / 2  #584 (line in Coconut source)
    return -x * x * sumPowerSeries(-x, 1 / enumSequenceFrom(2))  #585 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(log1pmx)  #572 (line in Coconut source)


@_coconut_tco  #588 (line in Coconut source)
def log2(n: int) -> int:  #588 (line in Coconut source)
    """
    log2 :: Int -> Int
    -- rounded down
    """  #592 (line in Coconut source)
    if n > 0:  #593 (line in Coconut source)
        return n.bit_length() - 1  #593 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"log2: nonpositive input, got {n}")  #593 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(log2)  #588 (line in Coconut source)


@_coconut_tco  #596 (line in Coconut source)
def factorial(n: int) -> float:  #596 (line in Coconut source)
    """
    factorial :: Int -> Double
    -- infinite if n is more than 170
    """  #600 (line in Coconut source)
    if n < 0:  #602 (line in Coconut source)
        return _coconut_tail_call_of(error)("factorial: negative input")  #602 (line in Coconut source)
    return m_pos_inf if n > 170 else float(_math.factorial(n))  #603 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(factorial)  #596 (line in Coconut source)


@_coconut_tco  #608 (line in Coconut source)
def logFactorial(n: int) -> float:  #608 (line in Coconut source)
    """
    logFactorial :: Integral a => a -> Double
    """  #611 (line in Coconut source)
    if n >= 0:  #612 (line in Coconut source)
        return _coconut_tail_call_of(logGamma)(n + 1)  #612 (line in Coconut source)
    return _coconut_tail_call_of(error)("logFactorial: negative input")  #612 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logFactorial)  #608 (line in Coconut source)


@_coconut_tco  #615 (line in Coconut source)
def choose(n: int, k: int) -> float:  #615 (line in Coconut source)
    """
    choose :: Int -> Int -> Double
    -- how many ways there are to choose k of n things
    """  #619 (line in Coconut source)
    if not 0 <= k <= n:  #620 (line in Coconut source)
        return 0.0  #621 (line in Coconut source)
    elif min(k, n - k) > 1000:  #622 (line in Coconut source)
        return _coconut_tail_call_of(_exp)(logChoose(n, k))  #623 (line in Coconut source)
    _coconut_case_match_to_1 = safe_call(float, _math.comb(n, k))  #624 (line in Coconut source)
    if not TYPE_CHECKING:  #625 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_sentinel  #625 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #625 (line in Coconut source)
    if not TYPE_CHECKING:  #625 (line in Coconut source)
        _coconut_case_fact_1 = _coconut.isinstance(_coconut_case_match_to_1, Expected)  #625 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_1:  #625 (line in Coconut source)
        if TYPE_CHECKING:  #625 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #625 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #625 (line in Coconut source)
            x = _coconut.unmatched  #625 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Expected)):  #625 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Expected, 'Expected', 2)  # type: _coconut_matched_fields  #625 (line in Coconut source)
            if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_2[1] is None):  #625 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2[0]  #625 (line in Coconut source)
                _coconut_case_match_check_1 = True  #625 (line in Coconut source)
        if _coconut_case_match_check_1:  #625 (line in Coconut source)
            x = _coconut_match_set_name_x  #625 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #625 (line in Coconut source)
        return x  #626 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #627 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #627 (line in Coconut source)
            if TYPE_CHECKING:  #627 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #627 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Expected)):  #627 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Expected, 'Expected', 2) if TYPE_CHECKING or _coconut_match_temp_2 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #627 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #627 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #627 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #627 (line in Coconut source)
            return m_pos_inf  #628 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #624 (line in Coconut source)
        if TYPE_CHECKING:  #624 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #624 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Expected, 2)[0] or Expected):  #624 (line in Coconut source)
                _coconut.match_already_handled()  #624 (line in Coconut source)
            else:  #624 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #624 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #624 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(choose)  #615 (line in Coconut source)


@_coconut_tco  #631 (line in Coconut source)
def logChoose(n: int, k: int) -> float:  #631 (line in Coconut source)
    """
    logChoose :: Int -> Int -> Double
    """  #634 (line in Coconut source)
    if not 0 <= k <= n:  #636 (line in Coconut source)
        return m_neg_inf  #636 (line in Coconut source)
    if min(k, n - k) < 50:  #637 (line in Coconut source)
        return _coconut_tail_call_of(_math.log)(_math.comb(n, k))  #637 (line in Coconut source)
    return -_math.log(n + 1) - logBeta(n - k + 1, k + 1)  #638 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logChoose)  #631 (line in Coconut source)


__all__ = [  #642 (line in Coconut source)
    "erf",  #643 (line in Coconut source)
    "erfc",  #644 (line in Coconut source)
    "log1p",  #645 (line in Coconut source)
    "expm1",  #646 (line in Coconut source)
    "invErf",  #647 (line in Coconut source)
    "invErfc",  #648 (line in Coconut source)
    "logGamma",  #649 (line in Coconut source)
    "logGammaL",  #650 (line in Coconut source)
    "logGammaCorrection",  #651 (line in Coconut source)
    "incompleteGamma",  #652 (line in Coconut source)
    "complIncompleteGamma",  #653 (line in Coconut source)
    "invIncompleteGamma",  #654 (line in Coconut source)
    "stirlingError",  #655 (line in Coconut source)
    "digamma",  #656 (line in Coconut source)
    "logBeta",  #657 (line in Coconut source)
    "incompleteBeta",  #658 (line in Coconut source)
    "incompleteBeta_",  #659 (line in Coconut source)
    "invIncompleteBeta",  #660 (line in Coconut source)
    "sinc",  #661 (line in Coconut source)
    "log1pmx",  #662 (line in Coconut source)
    "log2",  #663 (line in Coconut source)
    "factorial",  #664 (line in Coconut source)
    "logFactorial",  #665 (line in Coconut source)
    "choose",  #666 (line in Coconut source)
    "logChoose"]  #667 (line in Coconut source)
