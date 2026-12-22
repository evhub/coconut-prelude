#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd7154e87

# Compiled with Coconut version 3.4.0-post_dev17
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
_coconut_header_info = ('3.4.0-post_dev17', '39', True)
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
from abc import abstractmethod as _abstractmethod  #9 (line in Coconut source)
from fractions import Fraction as _Fraction  #10 (line in Coconut source)
from numbers import Rational as _Rational  #11 (line in Coconut source)
from math import pi  # NOQA (re-exported)  #12 (line in Coconut source)
from math import exp  # NOQA (re-exported)  #12 (line in Coconut source)
from math import sqrt  # NOQA (re-exported)  #12 (line in Coconut source)
from math import sin  # NOQA (re-exported)  #12 (line in Coconut source)
from math import cos  # NOQA (re-exported)  #12 (line in Coconut source)
from math import tan  # NOQA (re-exported)  #12 (line in Coconut source)
from math import asin  # NOQA (re-exported)  #12 (line in Coconut source)
from math import acos  # NOQA (re-exported)  #12 (line in Coconut source)
from math import atan  # NOQA (re-exported)  #12 (line in Coconut source)
from math import sinh  # NOQA (re-exported)  #12 (line in Coconut source)
from math import cosh  # NOQA (re-exported)  #12 (line in Coconut source)
from math import tanh  # NOQA (re-exported)  #12 (line in Coconut source)
from math import asinh  # NOQA (re-exported)  #12 (line in Coconut source)
from math import acosh  # NOQA (re-exported)  #12 (line in Coconut source)
from math import atanh  # NOQA (re-exported)  #12 (line in Coconut source)
from math import atan2  # NOQA (re-exported)  #12 (line in Coconut source)
from math import log1p  # NOQA (re-exported)  #12 (line in Coconut source)
from math import expm1  # NOQA (re-exported)  #12 (line in Coconut source)
from math import isnan as isNaN  # NOQA (re-exported)  #12 (line in Coconut source)
from math import isinf as isInfinite  # NOQA (re-exported)  #12 (line in Coconut source)


# Python's round, before we shadow it
_round: T.Any = round  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)


# Numeric types:

Int = int  #42 (line in Coconut source)
Integer = int  #43 (line in Coconut source)
Word = int  #44 (line in Coconut source)
Float = float  #45 (line in Coconut source)
Double = float  #46 (line in Coconut source)
Rational = _Fraction  #47 (line in Coconut source)


# Numeric type classes:


class ExactNumber(_Rational):  #53 (line in Coconut source)
    """
    The base class of exact number types that aren't Fractions, such as
    Scientific: the functions here take one anywhere they take a Rational.
    """  #57 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)

    @_abstractmethod  #60 (line in Coconut source)
    def __int__(self) -> int:  #61 (line in Coconut source)
        ...  #61 (line in Coconut source)


    @_abstractmethod  #63 (line in Coconut source)
    def __floor__(self) -> int:  #64 (line in Coconut source)
        ...  #64 (line in Coconut source)


    @_abstractmethod  #66 (line in Coconut source)
    def __ceil__(self) -> int:  #67 (line in Coconut source)
        ...  #67 (line in Coconut source)


    @_abstractmethod  #69 (line in Coconut source)
    def __hash__(self) -> int:  # type: ignore[override]  #70 (line in Coconut source)
        ...  # type: ignore[override]  #70 (line in Coconut source)


    @_abstractmethod  #72 (line in Coconut source)
    def __sub__(self, other: T.Any) -> T.Any:  #73 (line in Coconut source)
        ...  #73 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #73 (line in Coconut source)

if TYPE_CHECKING:  #76 (line in Coconut source)
    Num: _coconut.typing.TypeAlias = '_coconut.typing.Union[int, float, complex, _Fraction, ExactNumber]'  #76 (line in Coconut source)
else:  #76 (line in Coconut source)
    Num = _coconut_type_alias('Num', '_coconut.typing.Union[int, float, complex, _Fraction, ExactNumber]', _coconut.globals())  #76 (line in Coconut source)

if TYPE_CHECKING:  #77 (line in Coconut source)
    Real: _coconut.typing.TypeAlias = '_coconut.typing.Union[int, float, _Fraction, ExactNumber]'  #77 (line in Coconut source)
else:  #77 (line in Coconut source)
    Real = _coconut_type_alias('Real', '_coconut.typing.Union[int, float, _Fraction, ExactNumber]', _coconut.globals())  #77 (line in Coconut source)

if TYPE_CHECKING:  #78 (line in Coconut source)
    Integral: _coconut.typing.TypeAlias = 'int'  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    Integral = _coconut_type_alias('Integral', 'int', _coconut.globals())  #78 (line in Coconut source)

if TYPE_CHECKING:  #79 (line in Coconut source)
    Fractional: _coconut.typing.TypeAlias = '_coconut.typing.Union[float, complex, _Fraction, ExactNumber]'  #79 (line in Coconut source)
else:  #79 (line in Coconut source)
    Fractional = _coconut_type_alias('Fractional', '_coconut.typing.Union[float, complex, _Fraction, ExactNumber]', _coconut.globals())  #79 (line in Coconut source)

if TYPE_CHECKING:  #80 (line in Coconut source)
    Floating: _coconut.typing.TypeAlias = '_coconut.typing.Union[float, complex]'  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    Floating = _coconut_type_alias('Floating', '_coconut.typing.Union[float, complex]', _coconut.globals())  #80 (line in Coconut source)

if TYPE_CHECKING:  #81 (line in Coconut source)
    RealFrac: _coconut.typing.TypeAlias = '_coconut.typing.Union[float, _Fraction, ExactNumber]'  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    RealFrac = _coconut_type_alias('RealFrac', '_coconut.typing.Union[float, _Fraction, ExactNumber]', _coconut.globals())  #81 (line in Coconut source)

if TYPE_CHECKING:  #82 (line in Coconut source)
    RealFloat: _coconut.typing.TypeAlias = 'float'  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    RealFloat = _coconut_type_alias('RealFloat', 'float', _coconut.globals())  #82 (line in Coconut source)



@_coconut_tco  #85 (line in Coconut source)
def over(x: int, y: int) -> Rational:  #85 (line in Coconut source)
    """
    import Data.Ratio
    over :: Integral a => a -> a -> Ratio a
    over = (%)
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(_Fraction)(x, y)  #91 (line in Coconut source)


# Num:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(over)  #85 (line in Coconut source)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", bound='Num', infer_variance=True)  #97 (line in Coconut source)

def negate(x: _coconut_typevar_N_0) -> _coconut_typevar_N_0:  #97 (line in Coconut source)
    """
    negate :: Num a => a -> a
    """  #100 (line in Coconut source)
    return -x  # type: ignore  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(negate)  #97 (line in Coconut source)


_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", bound='Num', infer_variance=True)  #104 (line in Coconut source)

def abs(x: _coconut_typevar_N_1) -> _coconut_typevar_N_1:  #104 (line in Coconut source)
    """
    abs :: Num a => a -> a
    """  #107 (line in Coconut source)
    return -x if x < 0 else x  # type: ignore  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(abs)  #104 (line in Coconut source)


_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", bound='Real', infer_variance=True)  #111 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def signum(x: _coconut_typevar_N_2) -> _coconut_typevar_N_2:  #111 (line in Coconut source)
    """
    signum :: Num a => a -> a
    """  #114 (line in Coconut source)
    if not isNaN(x):  # type: ignore  #115 (line in Coconut source)
        return _coconut_tail_call_of(type(x))((x > 0) - (x < 0))  # type: ignore  #115 (line in Coconut source)
    return x  # type: ignore  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signum)  #111 (line in Coconut source)


def fromInteger(x: int) -> int:  #118 (line in Coconut source)
    """
    fromInteger :: Num a => Integer -> a
    """  #121 (line in Coconut source)
    return x  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromInteger)  #118 (line in Coconut source)


_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", bound='Num', infer_variance=True)  #125 (line in Coconut source)

def subtract(x: _coconut_typevar_N_3, y: _coconut_typevar_N_3) -> _coconut_typevar_N_3:  #125 (line in Coconut source)
    """
    subtract :: Num a => a -> a -> a
    -- subtract(x, y) == y - x
    """  #129 (line in Coconut source)
    return y - x  # type: ignore  #130 (line in Coconut source)


# Real:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subtract)  #125 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def toRational(x: Real) -> Rational:  #136 (line in Coconut source)
    """
    toRational :: Real a => a -> Rational
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(_Fraction)(x)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRational)  #136 (line in Coconut source)


def realToFrac(x: Real) -> float:  #143 (line in Coconut source)
    """
    realToFrac :: (Real a, Fractional b) => a -> b
    """  #146 (line in Coconut source)
    return float(x)  #147 (line in Coconut source)


# Integral:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(realToFrac)  #143 (line in Coconut source)


def _check_zero(y: int) -> None:  #153 (line in Coconut source)
    if y == 0:  #154 (line in Coconut source)
        raise ZeroDivisionError("divide by zero")  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_zero)  #153 (line in Coconut source)


def quot(x: int, y: int) -> int:  #158 (line in Coconut source)
    """
    quot :: Integral a => a -> a -> a
    -- integer division truncated toward zero
    """  #162 (line in Coconut source)
    _check_zero(y)  #163 (line in Coconut source)
    q = abs(x) // abs(y)  #164 (line in Coconut source)
    return q if (x >= 0) == (y >= 0) else -q  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quot)  #158 (line in Coconut source)


def rem(x: int, y: int) -> int:  #168 (line in Coconut source)
    """
    rem :: Integral a => a -> a -> a
    -- quot(x, y) * y + rem(x, y) == x
    """  #172 (line in Coconut source)
    return x - quot(x, y) * y  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rem)  #168 (line in Coconut source)


def div(x: int, y: int) -> int:  #176 (line in Coconut source)
    """
    div :: Integral a => a -> a -> a
    -- integer division truncated toward negative infinity
    """  #180 (line in Coconut source)
    return x // y  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(div)  #176 (line in Coconut source)


def mod(x: int, y: int) -> int:  #184 (line in Coconut source)
    """
    mod :: Integral a => a -> a -> a
    -- div(x, y) * y + mod(x, y) == x
    """  #188 (line in Coconut source)
    return x % y  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mod)  #184 (line in Coconut source)


def quotRem(x: int, y: int) -> (_coconut.typing.Tuple[int, int]):  #192 (line in Coconut source)
    """
    quotRem :: Integral a => a -> a -> (a, a)
    """  #195 (line in Coconut source)
    return (quot(x, y), rem(x, y))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quotRem)  #192 (line in Coconut source)


def divMod(x: int, y: int) -> (_coconut.typing.Tuple[int, int]):  #199 (line in Coconut source)
    """
    divMod :: Integral a => a -> a -> (a, a)
    """  #202 (line in Coconut source)
    return divmod(x, y)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(divMod)  #199 (line in Coconut source)


def toInteger(x: int) -> int:  #206 (line in Coconut source)
    """
    toInteger :: Integral a => a -> Integer
    """  #209 (line in Coconut source)
    return int(x)  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toInteger)  #206 (line in Coconut source)


def fromIntegral(x: int) -> int:  #213 (line in Coconut source)
    """
    fromIntegral :: (Integral a, Num b) => a -> b
    """  #216 (line in Coconut source)
    return x  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromIntegral)  #213 (line in Coconut source)


def even(x: int) -> bool:  #220 (line in Coconut source)
    """
    even :: Integral a => a -> Bool
    """  #223 (line in Coconut source)
    return x % 2 == 0  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(even)  #220 (line in Coconut source)


def odd(x: int) -> bool:  #227 (line in Coconut source)
    """
    odd :: Integral a => a -> Bool
    """  #230 (line in Coconut source)
    return x % 2 == 1  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(odd)  #227 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def gcd(x: int, y: int) -> int:  #234 (line in Coconut source)
    """
    gcd :: Integral a => a -> a -> a
    """  #237 (line in Coconut source)
    return _coconut_tail_call_of(_math.gcd)(x, y)  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gcd)  #234 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def lcm(x: int, y: int) -> int:  #241 (line in Coconut source)
    """
    lcm :: Integral a => a -> a -> a
    """  #244 (line in Coconut source)
    if x == 0 or y == 0:  #245 (line in Coconut source)
        return 0  #245 (line in Coconut source)
    return _coconut_tail_call_of(abs)(x // gcd(x, y) * y)  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lcm)  #241 (line in Coconut source)


_coconut_typevar_N_4 = _coconut.typing.TypeVar("_coconut_typevar_N_4", bound='Num', infer_variance=True)  #248 (line in Coconut source)

def power(x: _coconut_typevar_N_4, n: int) -> _coconut_typevar_N_4:  #248 (line in Coconut source)
    """
    power :: (Num a, Integral b) => a -> b -> a
    power = (^)
    """  #252 (line in Coconut source)
    if n < 0:  #253 (line in Coconut source)
        raise ValueError("Negative exponent")  #254 (line in Coconut source)
    return x**n  # type: ignore  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(power)  #248 (line in Coconut source)


_coconut_typevar_N_5 = _coconut.typing.TypeVar("_coconut_typevar_N_5", bound='Fractional', infer_variance=True)  #258 (line in Coconut source)

def fracPower(x: _coconut_typevar_N_5, n: int) -> _coconut_typevar_N_5:  #258 (line in Coconut source)
    """
    fracPower :: (Fractional a, Integral b) => a -> b -> a
    fracPower = (^^)
    """  #262 (line in Coconut source)
    return x**n  # type: ignore  #263 (line in Coconut source)


# Fractional:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fracPower)  #258 (line in Coconut source)


_coconut_typevar_N_6 = _coconut.typing.TypeVar("_coconut_typevar_N_6", bound='Fractional', infer_variance=True)  #269 (line in Coconut source)

def recip(x: _coconut_typevar_N_6) -> _coconut_typevar_N_6:  #269 (line in Coconut source)
    """
    recip :: Fractional a => a -> a
    """  #272 (line in Coconut source)
    return 1 / x  # type: ignore  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recip)  #269 (line in Coconut source)


def fromRational(x: Rational) -> Rational:  #276 (line in Coconut source)
    """
    fromRational :: Fractional a => Rational -> a
    """  #279 (line in Coconut source)
    return x  #280 (line in Coconut source)


# Floating:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRational)  #276 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def log(x: float) -> float:  #286 (line in Coconut source)
    """
    log :: Floating a => a -> a
    -- the natural logarithm
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(_math.log)(x)  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(log)  #286 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def logBase(base: float, x: float) -> float:  #294 (line in Coconut source)
    """
    logBase :: Floating a => a -> a -> a
    """  #297 (line in Coconut source)
    return _coconut_tail_call_of(_math.log)(x, base)  #298 (line in Coconut source)


# RealFrac:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logBase)  #294 (line in Coconut source)


def truncate(x: RealFrac) -> int:  #304 (line in Coconut source)
    """
    truncate :: (RealFrac a, Integral b) => a -> b
    -- truncate toward zero
    """  #308 (line in Coconut source)
    return int(x)  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(truncate)  #304 (line in Coconut source)


def properFraction(x: RealFrac) -> (_coconut.typing.Tuple[int, RealFrac]):  #312 (line in Coconut source)
    """
    properFraction :: (RealFrac a, Integral b) => a -> (b, a)
    -- properFraction(x) == (n, f) where x == n + f, n is x truncated
    --  toward zero, and f has the same sign as x
    """  #317 (line in Coconut source)
    _coconut_where_n_0 = truncate(x)  #319 (line in Coconut source)


    return (_coconut_where_n_0, x - _coconut_where_n_0)  #318 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(properFraction)  #312 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def round(x: RealFrac) -> int:  #322 (line in Coconut source)
    """
    round :: (RealFrac a, Integral b) => a -> b
    -- round to the nearest integer, rounding halves to even, as in Haskell
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(_round)(x)  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(round)  #322 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def ceiling(x: RealFrac) -> int:  #330 (line in Coconut source)
    """
    ceiling :: (RealFrac a, Integral b) => a -> b
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of(_math.ceil)(x)  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ceiling)  #330 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def floor(x: RealFrac) -> int:  #337 (line in Coconut source)
    """
    floor :: (RealFrac a, Integral b) => a -> b
    """  #340 (line in Coconut source)
    return _coconut_tail_call_of(_math.floor)(x)  #341 (line in Coconut source)


# RealFloat:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(floor)  #337 (line in Coconut source)


def floatRadix(x: float) -> int:  #347 (line in Coconut source)
    """
    floatRadix :: RealFloat a => a -> Integer
    """  #350 (line in Coconut source)
    return _sys.float_info.radix  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(floatRadix)  #347 (line in Coconut source)


def floatDigits(x: float) -> int:  #354 (line in Coconut source)
    """
    floatDigits :: RealFloat a => a -> Int
    """  #357 (line in Coconut source)
    return _sys.float_info.mant_dig  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(floatDigits)  #354 (line in Coconut source)


def floatRange(x: float) -> (_coconut.typing.Tuple[int, int]):  #361 (line in Coconut source)
    """
    floatRange :: RealFloat a => a -> (Int, Int)
    """  #364 (line in Coconut source)
    return (_sys.float_info.min_exp, _sys.float_info.max_exp)  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(floatRange)  #361 (line in Coconut source)


def decodeFloat(x: float) -> (_coconut.typing.Tuple[int, int]):  #368 (line in Coconut source)
    """
    decodeFloat :: RealFloat a => a -> (Integer, Int)
    -- decodeFloat(x) == (m, e) such that x == m * 2**e, where m has
    --  exactly floatDigits(x) binary digits (or is zero)
    """  #373 (line in Coconut source)
    if x == 0:  #374 (line in Coconut source)
        return (0, 0)  #375 (line in Coconut source)
    mantissa, exponent_ = _math.frexp(x)  #376 (line in Coconut source)
    digits = floatDigits(x)  #377 (line in Coconut source)
    return (int(mantissa * 2**digits), exponent_ - digits)  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFloat)  #368 (line in Coconut source)


@_coconut_tco  #381 (line in Coconut source)
def encodeFloat(m: int, e: int) -> float:  #381 (line in Coconut source)
    """
    encodeFloat :: RealFloat a => Integer -> Int -> a
    """  #384 (line in Coconut source)
    return _coconut_tail_call_of(_math.ldexp)(float(m), e)  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFloat)  #381 (line in Coconut source)


def exponent(x: float) -> int:  #388 (line in Coconut source)
    """
    exponent :: RealFloat a => a -> Int
    """  #391 (line in Coconut source)
    return 0 if x == 0 else decodeFloat(x)[1] + floatDigits(x)  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exponent)  #388 (line in Coconut source)


def significand(x: float) -> float:  #395 (line in Coconut source)
    """
    significand :: RealFloat a => a -> a
    """  #398 (line in Coconut source)
    return _math.frexp(x)[0]  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(significand)  #395 (line in Coconut source)


@_coconut_tco  #402 (line in Coconut source)
def scaleFloat(n: int, x: float) -> float:  #402 (line in Coconut source)
    """
    scaleFloat :: RealFloat a => Int -> a -> a
    """  #405 (line in Coconut source)
    return _coconut_tail_call_of(_math.ldexp)(x, n)  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaleFloat)  #402 (line in Coconut source)


def isDenormalized(x: float) -> bool:  #409 (line in Coconut source)
    """
    isDenormalized :: RealFloat a => a -> Bool
    """  #412 (line in Coconut source)
    return x != 0 and abs(x) < _sys.float_info.min  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isDenormalized)  #409 (line in Coconut source)


def isNegativeZero(x: float) -> bool:  #416 (line in Coconut source)
    """
    isNegativeZero :: RealFloat a => a -> Bool
    """  #419 (line in Coconut source)
    return x == 0 and _math.copysign(1, x) < 0  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNegativeZero)  #416 (line in Coconut source)


def isIEEE(x: float) -> bool:  #423 (line in Coconut source)
    """
    isIEEE :: RealFloat a => a -> Bool
    """  #426 (line in Coconut source)
    return True  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isIEEE)  #423 (line in Coconut source)


__all__ = [  #430 (line in Coconut source)
    "Int",  #431 (line in Coconut source)
    "Integer",  #432 (line in Coconut source)
    "Word",  #433 (line in Coconut source)
    "Float",  #434 (line in Coconut source)
    "Double",  #435 (line in Coconut source)
    "Rational",  #436 (line in Coconut source)
    "over",  #437 (line in Coconut source)
    "Num",  #438 (line in Coconut source)
    "Real",  #439 (line in Coconut source)
    "Integral",  #440 (line in Coconut source)
    "Fractional",  #441 (line in Coconut source)
    "Floating",  #442 (line in Coconut source)
    "RealFrac",  #443 (line in Coconut source)
    "RealFloat",  #444 (line in Coconut source)
    "negate",  #445 (line in Coconut source)
    "abs",  #446 (line in Coconut source)
    "signum",  #447 (line in Coconut source)
    "fromInteger",  #448 (line in Coconut source)
    "subtract",  #449 (line in Coconut source)
    "toRational",  #450 (line in Coconut source)
    "realToFrac",  #451 (line in Coconut source)
    "quot",  #452 (line in Coconut source)
    "rem",  #453 (line in Coconut source)
    "div",  #454 (line in Coconut source)
    "mod",  #455 (line in Coconut source)
    "quotRem",  #456 (line in Coconut source)
    "divMod",  #457 (line in Coconut source)
    "toInteger",  #458 (line in Coconut source)
    "fromIntegral",  #459 (line in Coconut source)
    "even",  #460 (line in Coconut source)
    "odd",  #461 (line in Coconut source)
    "gcd",  #462 (line in Coconut source)
    "lcm",  #463 (line in Coconut source)
    "power",  #464 (line in Coconut source)
    "fracPower",  #465 (line in Coconut source)
    "recip",  #466 (line in Coconut source)
    "fromRational",  #467 (line in Coconut source)
    "pi",  #468 (line in Coconut source)
    "exp",  #469 (line in Coconut source)
    "log",  #470 (line in Coconut source)
    "sqrt",  #471 (line in Coconut source)
    "logBase",  #472 (line in Coconut source)
    "sin",  #473 (line in Coconut source)
    "cos",  #474 (line in Coconut source)
    "tan",  #475 (line in Coconut source)
    "asin",  #476 (line in Coconut source)
    "acos",  #477 (line in Coconut source)
    "atan",  #478 (line in Coconut source)
    "sinh",  #479 (line in Coconut source)
    "cosh",  #480 (line in Coconut source)
    "tanh",  #481 (line in Coconut source)
    "asinh",  #482 (line in Coconut source)
    "acosh",  #483 (line in Coconut source)
    "atanh",  #484 (line in Coconut source)
    "log1p",  #485 (line in Coconut source)
    "expm1",  #486 (line in Coconut source)
    "truncate",  #487 (line in Coconut source)
    "properFraction",  #488 (line in Coconut source)
    "round",  #489 (line in Coconut source)
    "ceiling",  #490 (line in Coconut source)
    "floor",  #491 (line in Coconut source)
    "floatRadix",  #492 (line in Coconut source)
    "floatDigits",  #493 (line in Coconut source)
    "floatRange",  #494 (line in Coconut source)
    "decodeFloat",  #495 (line in Coconut source)
    "encodeFloat",  #496 (line in Coconut source)
    "exponent",  #497 (line in Coconut source)
    "significand",  #498 (line in Coconut source)
    "scaleFloat",  #499 (line in Coconut source)
    "isNaN",  #500 (line in Coconut source)
    "isInfinite",  #501 (line in Coconut source)
    "isDenormalized",  #502 (line in Coconut source)
    "isNegativeZero",  #503 (line in Coconut source)
    "isIEEE",  #504 (line in Coconut source)
    "atan2"]  #505 (line in Coconut source)
