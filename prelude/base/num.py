#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe9964bbe

# Compiled with Coconut version 3.4.0-post_dev13
# This file was compiled from ../../prelude-source/base/num.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Haskell's numeric types and type classes: Num, Real, Integral, Fractional,
Floating, RealFrac, and RealFloat.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev13', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)
import sys as _sys  #7 (line in Coconut source)
import math as _math  #8 (line in Coconut source)
from fractions import Fraction as _Fraction  #9 (line in Coconut source)
from math import pi  # NOQA (re-exported)  #10 (line in Coconut source)
from math import exp  # NOQA (re-exported)  #10 (line in Coconut source)
from math import sqrt  # NOQA (re-exported)  #10 (line in Coconut source)
from math import sin  # NOQA (re-exported)  #10 (line in Coconut source)
from math import cos  # NOQA (re-exported)  #10 (line in Coconut source)
from math import tan  # NOQA (re-exported)  #10 (line in Coconut source)
from math import asin  # NOQA (re-exported)  #10 (line in Coconut source)
from math import acos  # NOQA (re-exported)  #10 (line in Coconut source)
from math import atan  # NOQA (re-exported)  #10 (line in Coconut source)
from math import sinh  # NOQA (re-exported)  #10 (line in Coconut source)
from math import cosh  # NOQA (re-exported)  #10 (line in Coconut source)
from math import tanh  # NOQA (re-exported)  #10 (line in Coconut source)
from math import asinh  # NOQA (re-exported)  #10 (line in Coconut source)
from math import acosh  # NOQA (re-exported)  #10 (line in Coconut source)
from math import atanh  # NOQA (re-exported)  #10 (line in Coconut source)
from math import atan2  # NOQA (re-exported)  #10 (line in Coconut source)
from math import log1p  # NOQA (re-exported)  #10 (line in Coconut source)
from math import expm1  # NOQA (re-exported)  #10 (line in Coconut source)
from math import isnan as isNaN  # NOQA (re-exported)  #10 (line in Coconut source)
from math import isinf as isInfinite  # NOQA (re-exported)  #10 (line in Coconut source)


# Python's round, before we shadow it
_round: T.Any = round  #35 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #35 (line in Coconut source)


# Numeric types:

Int = int  #40 (line in Coconut source)
Integer = int  #41 (line in Coconut source)
Word = int  #42 (line in Coconut source)
Float = float  #43 (line in Coconut source)
Double = float  #44 (line in Coconut source)
Rational = _Fraction  #45 (line in Coconut source)


# Numeric type classes:

if TYPE_CHECKING:  #50 (line in Coconut source)
    Num: _coconut.typing.TypeAlias = '_coconut.typing.Union[int, float, complex, _Fraction]'  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    Num = _coconut_type_alias('Num', '_coconut.typing.Union[int, float, complex, _Fraction]', _coconut.globals())  #50 (line in Coconut source)

if TYPE_CHECKING:  #51 (line in Coconut source)
    Real: _coconut.typing.TypeAlias = '_coconut.typing.Union[int, float, _Fraction]'  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    Real = _coconut_type_alias('Real', '_coconut.typing.Union[int, float, _Fraction]', _coconut.globals())  #51 (line in Coconut source)

if TYPE_CHECKING:  #52 (line in Coconut source)
    Integral: _coconut.typing.TypeAlias = 'int'  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    Integral = _coconut_type_alias('Integral', 'int', _coconut.globals())  #52 (line in Coconut source)

if TYPE_CHECKING:  #53 (line in Coconut source)
    Fractional: _coconut.typing.TypeAlias = '_coconut.typing.Union[float, complex, _Fraction]'  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    Fractional = _coconut_type_alias('Fractional', '_coconut.typing.Union[float, complex, _Fraction]', _coconut.globals())  #53 (line in Coconut source)

if TYPE_CHECKING:  #54 (line in Coconut source)
    Floating: _coconut.typing.TypeAlias = '_coconut.typing.Union[float, complex]'  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    Floating = _coconut_type_alias('Floating', '_coconut.typing.Union[float, complex]', _coconut.globals())  #54 (line in Coconut source)

if TYPE_CHECKING:  #55 (line in Coconut source)
    RealFrac: _coconut.typing.TypeAlias = '_coconut.typing.Union[float, _Fraction]'  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    RealFrac = _coconut_type_alias('RealFrac', '_coconut.typing.Union[float, _Fraction]', _coconut.globals())  #55 (line in Coconut source)

if TYPE_CHECKING:  #56 (line in Coconut source)
    RealFloat: _coconut.typing.TypeAlias = 'float'  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    RealFloat = _coconut_type_alias('RealFloat', 'float', _coconut.globals())  #56 (line in Coconut source)



@_coconut_tco  #59 (line in Coconut source)
def over(x: int, y: int) -> Rational:  #59 (line in Coconut source)
    """
    import Data.Ratio
    over :: Integral a => a -> a -> Ratio a
    over = (%)
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(_Fraction)(x, y)  #65 (line in Coconut source)


# Num:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(over)  #59 (line in Coconut source)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", bound='Num', infer_variance=True)  #71 (line in Coconut source)

def negate(x: _coconut_typevar_N_0) -> _coconut_typevar_N_0:  #71 (line in Coconut source)
    """
    negate :: Num a => a -> a
    """  #74 (line in Coconut source)
    return -x  # type: ignore  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(negate)  #71 (line in Coconut source)


_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", bound='Num', infer_variance=True)  #78 (line in Coconut source)

def abs(x: _coconut_typevar_N_1) -> _coconut_typevar_N_1:  #78 (line in Coconut source)
    """
    abs :: Num a => a -> a
    """  #81 (line in Coconut source)
    return -x if x < 0 else x  # type: ignore  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(abs)  #78 (line in Coconut source)


_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", bound='Real', infer_variance=True)  #85 (line in Coconut source)

@_coconut_tco  #85 (line in Coconut source)
def signum(x: _coconut_typevar_N_2) -> _coconut_typevar_N_2:  #85 (line in Coconut source)
    """
    signum :: Num a => a -> a
    """  #88 (line in Coconut source)
    if not isNaN(x):  # type: ignore  #89 (line in Coconut source)
        return _coconut_tail_call_of(type(x))((x > 0) - (x < 0))  # type: ignore  #89 (line in Coconut source)
    return x  # type: ignore  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signum)  #85 (line in Coconut source)


def fromInteger(x: int) -> int:  #92 (line in Coconut source)
    """
    fromInteger :: Num a => Integer -> a
    """  #95 (line in Coconut source)
    return x  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromInteger)  #92 (line in Coconut source)


_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", bound='Num', infer_variance=True)  #99 (line in Coconut source)

def subtract(x: _coconut_typevar_N_3, y: _coconut_typevar_N_3) -> _coconut_typevar_N_3:  #99 (line in Coconut source)
    """
    subtract :: Num a => a -> a -> a
    -- subtract(x, y) == y - x
    """  #103 (line in Coconut source)
    return y - x  # type: ignore  #104 (line in Coconut source)


# Real:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subtract)  #99 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def toRational(x: Real) -> Rational:  #110 (line in Coconut source)
    """
    toRational :: Real a => a -> Rational
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(_Fraction)(x)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRational)  #110 (line in Coconut source)


def realToFrac(x: Real) -> float:  #117 (line in Coconut source)
    """
    realToFrac :: (Real a, Fractional b) => a -> b
    """  #120 (line in Coconut source)
    return float(x)  #121 (line in Coconut source)


# Integral:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(realToFrac)  #117 (line in Coconut source)


def _check_zero(y: int) -> None:  #127 (line in Coconut source)
    if y == 0:  #128 (line in Coconut source)
        raise ZeroDivisionError("divide by zero")  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_zero)  #127 (line in Coconut source)


def quot(x: int, y: int) -> int:  #132 (line in Coconut source)
    """
    quot :: Integral a => a -> a -> a
    -- integer division truncated toward zero
    """  #136 (line in Coconut source)
    _check_zero(y)  #137 (line in Coconut source)
    q = abs(x) // abs(y)  #138 (line in Coconut source)
    return q if (x >= 0) == (y >= 0) else -q  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quot)  #132 (line in Coconut source)


def rem(x: int, y: int) -> int:  #142 (line in Coconut source)
    """
    rem :: Integral a => a -> a -> a
    -- quot(x, y) * y + rem(x, y) == x
    """  #146 (line in Coconut source)
    return x - quot(x, y) * y  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rem)  #142 (line in Coconut source)


def div(x: int, y: int) -> int:  #150 (line in Coconut source)
    """
    div :: Integral a => a -> a -> a
    -- integer division truncated toward negative infinity
    """  #154 (line in Coconut source)
    return x // y  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(div)  #150 (line in Coconut source)


def mod(x: int, y: int) -> int:  #158 (line in Coconut source)
    """
    mod :: Integral a => a -> a -> a
    -- div(x, y) * y + mod(x, y) == x
    """  #162 (line in Coconut source)
    return x % y  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mod)  #158 (line in Coconut source)


def quotRem(x: int, y: int) -> (_coconut.typing.Tuple[int, int]):  #166 (line in Coconut source)
    """
    quotRem :: Integral a => a -> a -> (a, a)
    """  #169 (line in Coconut source)
    return (quot(x, y), rem(x, y))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quotRem)  #166 (line in Coconut source)


def divMod(x: int, y: int) -> (_coconut.typing.Tuple[int, int]):  #173 (line in Coconut source)
    """
    divMod :: Integral a => a -> a -> (a, a)
    """  #176 (line in Coconut source)
    return divmod(x, y)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(divMod)  #173 (line in Coconut source)


def toInteger(x: int) -> int:  #180 (line in Coconut source)
    """
    toInteger :: Integral a => a -> Integer
    """  #183 (line in Coconut source)
    return int(x)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toInteger)  #180 (line in Coconut source)


def fromIntegral(x: int) -> int:  #187 (line in Coconut source)
    """
    fromIntegral :: (Integral a, Num b) => a -> b
    """  #190 (line in Coconut source)
    return x  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromIntegral)  #187 (line in Coconut source)


def even(x: int) -> bool:  #194 (line in Coconut source)
    """
    even :: Integral a => a -> Bool
    """  #197 (line in Coconut source)
    return x % 2 == 0  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(even)  #194 (line in Coconut source)


def odd(x: int) -> bool:  #201 (line in Coconut source)
    """
    odd :: Integral a => a -> Bool
    """  #204 (line in Coconut source)
    return x % 2 == 1  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(odd)  #201 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def gcd(x: int, y: int) -> int:  #208 (line in Coconut source)
    """
    gcd :: Integral a => a -> a -> a
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(_math.gcd)(x, y)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gcd)  #208 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def lcm(x: int, y: int) -> int:  #215 (line in Coconut source)
    """
    lcm :: Integral a => a -> a -> a
    """  #218 (line in Coconut source)
    if x == 0 or y == 0:  #219 (line in Coconut source)
        return 0  #219 (line in Coconut source)
    return _coconut_tail_call_of(abs)(x // gcd(x, y) * y)  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lcm)  #215 (line in Coconut source)


_coconut_typevar_N_4 = _coconut.typing.TypeVar("_coconut_typevar_N_4", bound='Num', infer_variance=True)  #222 (line in Coconut source)

def power(x: _coconut_typevar_N_4, n: int) -> _coconut_typevar_N_4:  #222 (line in Coconut source)
    """
    power :: (Num a, Integral b) => a -> b -> a
    power = (^)
    """  #226 (line in Coconut source)
    if n < 0:  #227 (line in Coconut source)
        raise ValueError("Negative exponent")  #228 (line in Coconut source)
    return x**n  # type: ignore  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(power)  #222 (line in Coconut source)


_coconut_typevar_N_5 = _coconut.typing.TypeVar("_coconut_typevar_N_5", bound='Fractional', infer_variance=True)  #232 (line in Coconut source)

def fracPower(x: _coconut_typevar_N_5, n: int) -> _coconut_typevar_N_5:  #232 (line in Coconut source)
    """
    fracPower :: (Fractional a, Integral b) => a -> b -> a
    fracPower = (^^)
    """  #236 (line in Coconut source)
    return x**n  # type: ignore  #237 (line in Coconut source)


# Fractional:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fracPower)  #232 (line in Coconut source)


_coconut_typevar_N_6 = _coconut.typing.TypeVar("_coconut_typevar_N_6", bound='Fractional', infer_variance=True)  #243 (line in Coconut source)

def recip(x: _coconut_typevar_N_6) -> _coconut_typevar_N_6:  #243 (line in Coconut source)
    """
    recip :: Fractional a => a -> a
    """  #246 (line in Coconut source)
    return 1 / x  # type: ignore  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recip)  #243 (line in Coconut source)


def fromRational(x: Rational) -> Rational:  #250 (line in Coconut source)
    """
    fromRational :: Fractional a => Rational -> a
    """  #253 (line in Coconut source)
    return x  #254 (line in Coconut source)


# Floating:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRational)  #250 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def log(x: float) -> float:  #260 (line in Coconut source)
    """
    log :: Floating a => a -> a
    -- the natural logarithm
    """  #264 (line in Coconut source)
    return _coconut_tail_call_of(_math.log)(x)  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(log)  #260 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def logBase(base: float, x: float) -> float:  #268 (line in Coconut source)
    """
    logBase :: Floating a => a -> a -> a
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(_math.log)(x, base)  #272 (line in Coconut source)


# RealFrac:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logBase)  #268 (line in Coconut source)


def truncate(x: RealFrac) -> int:  #278 (line in Coconut source)
    """
    truncate :: (RealFrac a, Integral b) => a -> b
    -- truncate toward zero
    """  #282 (line in Coconut source)
    return int(x)  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(truncate)  #278 (line in Coconut source)


def properFraction(x: RealFrac) -> (_coconut.typing.Tuple[int, RealFrac]):  #286 (line in Coconut source)
    """
    properFraction :: (RealFrac a, Integral b) => a -> (b, a)
    -- properFraction(x) == (n, f) where x == n + f, n is x truncated
    --  toward zero, and f has the same sign as x
    """  #291 (line in Coconut source)
    _coconut_where_n_0 = truncate(x)  #293 (line in Coconut source)


    return (_coconut_where_n_0, x - _coconut_where_n_0)  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(properFraction)  #286 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def round(x: RealFrac) -> int:  #296 (line in Coconut source)
    """
    round :: (RealFrac a, Integral b) => a -> b
    -- round to the nearest integer, rounding halves to even, as in Haskell
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(_round)(x)  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(round)  #296 (line in Coconut source)


@_coconut_tco  #304 (line in Coconut source)
def ceiling(x: RealFrac) -> int:  #304 (line in Coconut source)
    """
    ceiling :: (RealFrac a, Integral b) => a -> b
    """  #307 (line in Coconut source)
    return _coconut_tail_call_of(_math.ceil)(x)  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ceiling)  #304 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def floor(x: RealFrac) -> int:  #311 (line in Coconut source)
    """
    floor :: (RealFrac a, Integral b) => a -> b
    """  #314 (line in Coconut source)
    return _coconut_tail_call_of(_math.floor)(x)  #315 (line in Coconut source)


# RealFloat:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(floor)  #311 (line in Coconut source)


def floatRadix(x: float) -> int:  #321 (line in Coconut source)
    """
    floatRadix :: RealFloat a => a -> Integer
    """  #324 (line in Coconut source)
    return _sys.float_info.radix  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(floatRadix)  #321 (line in Coconut source)


def floatDigits(x: float) -> int:  #328 (line in Coconut source)
    """
    floatDigits :: RealFloat a => a -> Int
    """  #331 (line in Coconut source)
    return _sys.float_info.mant_dig  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(floatDigits)  #328 (line in Coconut source)


def floatRange(x: float) -> (_coconut.typing.Tuple[int, int]):  #335 (line in Coconut source)
    """
    floatRange :: RealFloat a => a -> (Int, Int)
    """  #338 (line in Coconut source)
    return (_sys.float_info.min_exp, _sys.float_info.max_exp)  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(floatRange)  #335 (line in Coconut source)


def decodeFloat(x: float) -> (_coconut.typing.Tuple[int, int]):  #342 (line in Coconut source)
    """
    decodeFloat :: RealFloat a => a -> (Integer, Int)
    -- decodeFloat(x) == (m, e) such that x == m * 2**e, where m has
    --  exactly floatDigits(x) binary digits (or is zero)
    """  #347 (line in Coconut source)
    if x == 0:  #348 (line in Coconut source)
        return (0, 0)  #349 (line in Coconut source)
    mantissa, exponent_ = _math.frexp(x)  #350 (line in Coconut source)
    digits = floatDigits(x)  #351 (line in Coconut source)
    return (int(mantissa * 2**digits), exponent_ - digits)  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFloat)  #342 (line in Coconut source)


@_coconut_tco  #355 (line in Coconut source)
def encodeFloat(m: int, e: int) -> float:  #355 (line in Coconut source)
    """
    encodeFloat :: RealFloat a => Integer -> Int -> a
    """  #358 (line in Coconut source)
    return _coconut_tail_call_of(_math.ldexp)(float(m), e)  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFloat)  #355 (line in Coconut source)


def exponent(x: float) -> int:  #362 (line in Coconut source)
    """
    exponent :: RealFloat a => a -> Int
    """  #365 (line in Coconut source)
    return 0 if x == 0 else decodeFloat(x)[1] + floatDigits(x)  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exponent)  #362 (line in Coconut source)


def significand(x: float) -> float:  #369 (line in Coconut source)
    """
    significand :: RealFloat a => a -> a
    """  #372 (line in Coconut source)
    return _math.frexp(x)[0]  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(significand)  #369 (line in Coconut source)


@_coconut_tco  #376 (line in Coconut source)
def scaleFloat(n: int, x: float) -> float:  #376 (line in Coconut source)
    """
    scaleFloat :: RealFloat a => Int -> a -> a
    """  #379 (line in Coconut source)
    return _coconut_tail_call_of(_math.ldexp)(x, n)  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaleFloat)  #376 (line in Coconut source)


def isDenormalized(x: float) -> bool:  #383 (line in Coconut source)
    """
    isDenormalized :: RealFloat a => a -> Bool
    """  #386 (line in Coconut source)
    return x != 0 and abs(x) < _sys.float_info.min  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isDenormalized)  #383 (line in Coconut source)


def isNegativeZero(x: float) -> bool:  #390 (line in Coconut source)
    """
    isNegativeZero :: RealFloat a => a -> Bool
    """  #393 (line in Coconut source)
    return x == 0 and _math.copysign(1, x) < 0  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNegativeZero)  #390 (line in Coconut source)


def isIEEE(x: float) -> bool:  #397 (line in Coconut source)
    """
    isIEEE :: RealFloat a => a -> Bool
    """  #400 (line in Coconut source)
    return True  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isIEEE)  #397 (line in Coconut source)


__all__ = ["Int", "Integer", "Word", "Float", "Double", "Rational", "over", "Num", "Real", "Integral", "Fractional", "Floating", "RealFrac", "RealFloat", "negate", "abs", "signum", "fromInteger", "subtract", "toRational", "realToFrac", "quot", "rem", "div", "mod", "quotRem", "divMod", "toInteger", "fromIntegral", "even", "odd", "gcd", "lcm", "power", "fracPower", "recip", "fromRational", "pi", "exp", "log", "sqrt", "logBase", "sin", "cos", "tan", "asin", "acos", "atan", "sinh", "cosh", "tanh", "asinh", "acosh", "atanh", "log1p", "expm1", "truncate", "properFraction", "round", "ceiling", "floor", "floatRadix", "floatDigits", "floatRange", "decodeFloat", "encodeFloat", "exponent", "significand", "scaleFloat", "isNaN", "isInfinite", "isDenormalized", "isNegativeZero", "isIEEE", "atan2"]  #404 (line in Coconut source)
