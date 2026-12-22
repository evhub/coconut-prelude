#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x881d2eda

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
import builtins as _builtins  #7 (line in Coconut source)
import sys as _sys  #8 (line in Coconut source)
import math as _math  #9 (line in Coconut source)
from abc import abstractmethod as _abstractmethod  #10 (line in Coconut source)
from fractions import Fraction as _Fraction  #11 (line in Coconut source)
from numbers import Rational as _Rational  #12 (line in Coconut source)
from math import pi  # NOQA (re-exported)  #13 (line in Coconut source)
from math import exp  # NOQA (re-exported)  #13 (line in Coconut source)
from math import sqrt  # NOQA (re-exported)  #13 (line in Coconut source)
from math import sin  # NOQA (re-exported)  #13 (line in Coconut source)
from math import cos  # NOQA (re-exported)  #13 (line in Coconut source)
from math import tan  # NOQA (re-exported)  #13 (line in Coconut source)
from math import asin  # NOQA (re-exported)  #13 (line in Coconut source)
from math import acos  # NOQA (re-exported)  #13 (line in Coconut source)
from math import atan  # NOQA (re-exported)  #13 (line in Coconut source)
from math import sinh  # NOQA (re-exported)  #13 (line in Coconut source)
from math import cosh  # NOQA (re-exported)  #13 (line in Coconut source)
from math import tanh  # NOQA (re-exported)  #13 (line in Coconut source)
from math import asinh  # NOQA (re-exported)  #13 (line in Coconut source)
from math import acosh  # NOQA (re-exported)  #13 (line in Coconut source)
from math import atanh  # NOQA (re-exported)  #13 (line in Coconut source)
from math import atan2  # NOQA (re-exported)  #13 (line in Coconut source)
from math import log1p  # NOQA (re-exported)  #13 (line in Coconut source)
from math import expm1  # NOQA (re-exported)  #13 (line in Coconut source)
from math import isnan as isNaN  # NOQA (re-exported)  #13 (line in Coconut source)
from math import isinf as isInfinite  # NOQA (re-exported)  #13 (line in Coconut source)


# Python's round, before we shadow it
from prelude.util import or_builtin  #38 (line in Coconut source)


_round: T.Any = round  #41 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #41 (line in Coconut source)
_abs: T.Any = abs  #42 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #42 (line in Coconut source)


# Numeric types:

Int = int  #47 (line in Coconut source)
Integer = int  #48 (line in Coconut source)
Word = int  #49 (line in Coconut source)
Float = float  #50 (line in Coconut source)
Double = float  #51 (line in Coconut source)
Rational = _Fraction  #52 (line in Coconut source)


# Numeric type classes:


class ExactNumber(_Rational):  #58 (line in Coconut source)
    """
    The base class of exact number types that aren't Fractions, such as
    Scientific: the functions here take one anywhere they take a Rational.
    """  #62 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)

    @_abstractmethod  #65 (line in Coconut source)
    def __int__(self) -> int:  #66 (line in Coconut source)
        ...  #66 (line in Coconut source)


    @_abstractmethod  #68 (line in Coconut source)
    def __floor__(self) -> int:  #69 (line in Coconut source)
        ...  #69 (line in Coconut source)


    @_abstractmethod  #71 (line in Coconut source)
    def __ceil__(self) -> int:  #72 (line in Coconut source)
        ...  #72 (line in Coconut source)


    @_abstractmethod  #74 (line in Coconut source)
    def __hash__(self) -> int:  # type: ignore[override]  #75 (line in Coconut source)
        ...  # type: ignore[override]  #75 (line in Coconut source)


    @_abstractmethod  #77 (line in Coconut source)
    def __sub__(self, other: T.Any) -> T.Any:  #78 (line in Coconut source)
        ...  #78 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #78 (line in Coconut source)

if TYPE_CHECKING:  #81 (line in Coconut source)
    Num: _coconut.typing.TypeAlias = '_coconut.typing.Union[int, float, complex, _Fraction, ExactNumber]'  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    Num = _coconut_type_alias('Num', '_coconut.typing.Union[int, float, complex, _Fraction, ExactNumber]', _coconut.globals())  #81 (line in Coconut source)

if TYPE_CHECKING:  #82 (line in Coconut source)
    Real: _coconut.typing.TypeAlias = '_coconut.typing.Union[int, float, _Fraction, ExactNumber]'  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    Real = _coconut_type_alias('Real', '_coconut.typing.Union[int, float, _Fraction, ExactNumber]', _coconut.globals())  #82 (line in Coconut source)

if TYPE_CHECKING:  #83 (line in Coconut source)
    Integral: _coconut.typing.TypeAlias = 'int'  #83 (line in Coconut source)
else:  #83 (line in Coconut source)
    Integral = _coconut_type_alias('Integral', 'int', _coconut.globals())  #83 (line in Coconut source)

if TYPE_CHECKING:  #84 (line in Coconut source)
    Fractional: _coconut.typing.TypeAlias = '_coconut.typing.Union[float, complex, _Fraction, ExactNumber]'  #84 (line in Coconut source)
else:  #84 (line in Coconut source)
    Fractional = _coconut_type_alias('Fractional', '_coconut.typing.Union[float, complex, _Fraction, ExactNumber]', _coconut.globals())  #84 (line in Coconut source)

if TYPE_CHECKING:  #85 (line in Coconut source)
    Floating: _coconut.typing.TypeAlias = '_coconut.typing.Union[float, complex]'  #85 (line in Coconut source)
else:  #85 (line in Coconut source)
    Floating = _coconut_type_alias('Floating', '_coconut.typing.Union[float, complex]', _coconut.globals())  #85 (line in Coconut source)

if TYPE_CHECKING:  #86 (line in Coconut source)
    RealFrac: _coconut.typing.TypeAlias = '_coconut.typing.Union[float, _Fraction, ExactNumber]'  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    RealFrac = _coconut_type_alias('RealFrac', '_coconut.typing.Union[float, _Fraction, ExactNumber]', _coconut.globals())  #86 (line in Coconut source)

if TYPE_CHECKING:  #87 (line in Coconut source)
    RealFloat: _coconut.typing.TypeAlias = 'float'  #87 (line in Coconut source)
else:  #87 (line in Coconut source)
    RealFloat = _coconut_type_alias('RealFloat', 'float', _coconut.globals())  #87 (line in Coconut source)



@_coconut_tco  #90 (line in Coconut source)
def over(x: int, y: int) -> Rational:  #90 (line in Coconut source)
    """
    import Data.Ratio
    over :: Integral a => a -> a -> Ratio a
    over = (%)
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(_Fraction)(x, y)  #96 (line in Coconut source)


# Num:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(over)  #90 (line in Coconut source)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", bound='Num', infer_variance=True)  #102 (line in Coconut source)

def negate(x: _coconut_typevar_N_0) -> _coconut_typevar_N_0:  #102 (line in Coconut source)
    """
    negate :: Num a => a -> a
    """  #105 (line in Coconut source)
    return -x  # type: ignore  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(negate)  #102 (line in Coconut source)


_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", bound='Num', infer_variance=True)  #109 (line in Coconut source)

@_coconut_tco  #109 (line in Coconut source)
def abs(x: _coconut_typevar_N_1) -> _coconut_typevar_N_1:  #109 (line in Coconut source)
    """
    abs :: Num a => a -> a
    -- (Haskell's abs of a complex number is complex too)
    """  #113 (line in Coconut source)
    if (isinstance)(x, complex):  # type: ignore  #114 (line in Coconut source)
        return _coconut_tail_call_of(complex)(_abs(x))  # type: ignore  #114 (line in Coconut source)
    return -x if x < 0 else x  # type: ignore  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(abs)  #109 (line in Coconut source)


_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", bound='Real', infer_variance=True)  #117 (line in Coconut source)

@_coconut_tco  #117 (line in Coconut source)
def signum(x: _coconut_typevar_N_2) -> _coconut_typevar_N_2:  #117 (line in Coconut source)
    """
    signum :: Num a => a -> a
    """  #120 (line in Coconut source)
    if (isinstance)(x, complex):  # type: ignore  #121 (line in Coconut source)
        return (x / _abs(x) if x else x)  # type: ignore  #121 (line in Coconut source)
    if not isNaN(x):  # type: ignore  #121 (line in Coconut source)
        return _coconut_tail_call_of(type(x))((x > 0) - (x < 0))  # type: ignore  #121 (line in Coconut source)
    return x  # type: ignore  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signum)  #117 (line in Coconut source)


def fromInteger(x: int) -> int:  #124 (line in Coconut source)
    """
    fromInteger :: Num a => Integer -> a
    """  #127 (line in Coconut source)
    return x  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromInteger)  #124 (line in Coconut source)


_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", bound='Num', infer_variance=True)  #131 (line in Coconut source)

def subtract(x: _coconut_typevar_N_3, y: _coconut_typevar_N_3) -> _coconut_typevar_N_3:  #131 (line in Coconut source)
    """
    subtract :: Num a => a -> a -> a
    -- subtract(x, y) == y - x
    """  #135 (line in Coconut source)
    return y - x  # type: ignore  #136 (line in Coconut source)


# Real:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subtract)  #131 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def toRational(x: Real) -> Rational:  #142 (line in Coconut source)
    """
    toRational :: Real a => a -> Rational
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(_Fraction)(x)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRational)  #142 (line in Coconut source)


def realToFrac(x: Real) -> float:  #149 (line in Coconut source)
    """
    realToFrac :: (Real a, Fractional b) => a -> b
    """  #152 (line in Coconut source)
    return float(x)  #153 (line in Coconut source)


# Integral:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(realToFrac)  #149 (line in Coconut source)


def _check_zero(y: int) -> None:  #159 (line in Coconut source)
    if y == 0:  #160 (line in Coconut source)
        raise ZeroDivisionError("divide by zero")  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_zero)  #159 (line in Coconut source)


def quot(x: int, y: int) -> int:  #164 (line in Coconut source)
    """
    quot :: Integral a => a -> a -> a
    -- integer division truncated toward zero
    """  #168 (line in Coconut source)
    _check_zero(y)  #169 (line in Coconut source)
    q = abs(x) // abs(y)  #170 (line in Coconut source)
    return q if (x >= 0) == (y >= 0) else -q  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quot)  #164 (line in Coconut source)


def rem(x: int, y: int) -> int:  #174 (line in Coconut source)
    """
    rem :: Integral a => a -> a -> a
    -- quot(x, y) * y + rem(x, y) == x
    """  #178 (line in Coconut source)
    return x - quot(x, y) * y  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rem)  #174 (line in Coconut source)


def div(x: int, y: int) -> int:  #182 (line in Coconut source)
    """
    div :: Integral a => a -> a -> a
    -- integer division truncated toward negative infinity
    """  #186 (line in Coconut source)
    return x // y  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(div)  #182 (line in Coconut source)


def mod(x: int, y: int) -> int:  #190 (line in Coconut source)
    """
    mod :: Integral a => a -> a -> a
    -- div(x, y) * y + mod(x, y) == x
    """  #194 (line in Coconut source)
    return x % y  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mod)  #190 (line in Coconut source)


def quotRem(x: int, y: int) -> (_coconut.typing.Tuple[int, int]):  #198 (line in Coconut source)
    """
    quotRem :: Integral a => a -> a -> (a, a)
    """  #201 (line in Coconut source)
    return (quot(x, y), rem(x, y))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quotRem)  #198 (line in Coconut source)


def divMod(x: int, y: int) -> (_coconut.typing.Tuple[int, int]):  #205 (line in Coconut source)
    """
    divMod :: Integral a => a -> a -> (a, a)
    """  #208 (line in Coconut source)
    return divmod(x, y)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(divMod)  #205 (line in Coconut source)


def toInteger(x: int) -> int:  #212 (line in Coconut source)
    """
    toInteger :: Integral a => a -> Integer
    """  #215 (line in Coconut source)
    return int(x)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toInteger)  #212 (line in Coconut source)


def fromIntegral(x: int) -> int:  #219 (line in Coconut source)
    """
    fromIntegral :: (Integral a, Num b) => a -> b
    """  #222 (line in Coconut source)
    return x  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromIntegral)  #219 (line in Coconut source)


def even(x: int) -> bool:  #226 (line in Coconut source)
    """
    even :: Integral a => a -> Bool
    """  #229 (line in Coconut source)
    return x % 2 == 0  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(even)  #226 (line in Coconut source)


def odd(x: int) -> bool:  #233 (line in Coconut source)
    """
    odd :: Integral a => a -> Bool
    """  #236 (line in Coconut source)
    return x % 2 == 1  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(odd)  #233 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def gcd(x: int, y: int) -> int:  #240 (line in Coconut source)
    """
    gcd :: Integral a => a -> a -> a
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of(_math.gcd)(x, y)  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gcd)  #240 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def lcm(x: int, y: int) -> int:  #247 (line in Coconut source)
    """
    lcm :: Integral a => a -> a -> a
    """  #250 (line in Coconut source)
    if x == 0 or y == 0:  #251 (line in Coconut source)
        return 0  #251 (line in Coconut source)
    return _coconut_tail_call_of(abs)(x // gcd(x, y) * y)  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lcm)  #247 (line in Coconut source)


_coconut_typevar_N_4 = _coconut.typing.TypeVar("_coconut_typevar_N_4", bound='Num', infer_variance=True)  #254 (line in Coconut source)

def power(x: _coconut_typevar_N_4, n: int) -> _coconut_typevar_N_4:  #254 (line in Coconut source)
    """
    power :: (Num a, Integral b) => a -> b -> a
    power = (^)
    """  #258 (line in Coconut source)
    if n < 0:  #259 (line in Coconut source)
        raise ValueError("Negative exponent")  #260 (line in Coconut source)
    return x**n  # type: ignore  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(power)  #254 (line in Coconut source)


_coconut_typevar_N_5 = _coconut.typing.TypeVar("_coconut_typevar_N_5", bound='Fractional', infer_variance=True)  #264 (line in Coconut source)

def fracPower(x: _coconut_typevar_N_5, n: int) -> _coconut_typevar_N_5:  #264 (line in Coconut source)
    """
    fracPower :: (Fractional a, Integral b) => a -> b -> a
    fracPower = (^^)
    """  #268 (line in Coconut source)
    return x**n  # type: ignore  #269 (line in Coconut source)


# Fractional:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fracPower)  #264 (line in Coconut source)


_coconut_typevar_N_6 = _coconut.typing.TypeVar("_coconut_typevar_N_6", bound='Fractional', infer_variance=True)  #275 (line in Coconut source)

def recip(x: _coconut_typevar_N_6) -> _coconut_typevar_N_6:  #275 (line in Coconut source)
    """
    recip :: Fractional a => a -> a
    """  #278 (line in Coconut source)
    return 1 / x  # type: ignore  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recip)  #275 (line in Coconut source)


def fromRational(x: Rational) -> Rational:  #282 (line in Coconut source)
    """
    fromRational :: Fractional a => Rational -> a
    """  #285 (line in Coconut source)
    return x  #286 (line in Coconut source)


# Floating:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRational)  #282 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def log(x: float) -> float:  #292 (line in Coconut source)
    """
    log :: Floating a => a -> a
    -- the natural logarithm
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of(_math.log)(x)  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(log)  #292 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def logBase(base: float, x: float) -> float:  #300 (line in Coconut source)
    """
    logBase :: Floating a => a -> a -> a
    """  #303 (line in Coconut source)
    return _coconut_tail_call_of(_math.log)(x, base)  #304 (line in Coconut source)


# RealFrac:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logBase)  #300 (line in Coconut source)


def truncate(x: RealFrac) -> int:  #310 (line in Coconut source)
    """
    truncate :: (RealFrac a, Integral b) => a -> b
    -- truncate toward zero
    """  #314 (line in Coconut source)
    return int(x)  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(truncate)  #310 (line in Coconut source)


def properFraction(x: RealFrac) -> (_coconut.typing.Tuple[int, RealFrac]):  #318 (line in Coconut source)
    """
    properFraction :: (RealFrac a, Integral b) => a -> (b, a)
    -- properFraction(x) == (n, f) where x == n + f, n is x truncated
    --  toward zero, and f has the same sign as x
    """  #323 (line in Coconut source)
    _coconut_where_n_0 = truncate(x)  #325 (line in Coconut source)


    return (_coconut_where_n_0, x - _coconut_where_n_0)  #324 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(properFraction)  #318 (line in Coconut source)


@or_builtin(_builtins.round)  #328 (line in Coconut source)
@_coconut_tco  #329 (line in Coconut source)
def round(x: RealFrac) -> int:  #329 (line in Coconut source)
    """
    round :: (RealFrac a, Integral b) => a -> b
    -- round to the nearest integer, rounding halves to even, as in Haskell
    --  (given a number of digits as well, this is Python's round)
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of(_round)(x)  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(round)  #328 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def ceiling(x: RealFrac) -> int:  #338 (line in Coconut source)
    """
    ceiling :: (RealFrac a, Integral b) => a -> b
    """  #341 (line in Coconut source)
    return _coconut_tail_call_of(_math.ceil)(x)  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ceiling)  #338 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def floor(x: RealFrac) -> int:  #345 (line in Coconut source)
    """
    floor :: (RealFrac a, Integral b) => a -> b
    """  #348 (line in Coconut source)
    return _coconut_tail_call_of(_math.floor)(x)  #349 (line in Coconut source)


# RealFloat:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(floor)  #345 (line in Coconut source)


def floatRadix(x: float) -> int:  #355 (line in Coconut source)
    """
    floatRadix :: RealFloat a => a -> Integer
    """  #358 (line in Coconut source)
    return _sys.float_info.radix  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(floatRadix)  #355 (line in Coconut source)


def floatDigits(x: float) -> int:  #362 (line in Coconut source)
    """
    floatDigits :: RealFloat a => a -> Int
    """  #365 (line in Coconut source)
    return _sys.float_info.mant_dig  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(floatDigits)  #362 (line in Coconut source)


def floatRange(x: float) -> (_coconut.typing.Tuple[int, int]):  #369 (line in Coconut source)
    """
    floatRange :: RealFloat a => a -> (Int, Int)
    """  #372 (line in Coconut source)
    return (_sys.float_info.min_exp, _sys.float_info.max_exp)  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(floatRange)  #369 (line in Coconut source)


def decodeFloat(x: float) -> (_coconut.typing.Tuple[int, int]):  #376 (line in Coconut source)
    """
    decodeFloat :: RealFloat a => a -> (Integer, Int)
    -- decodeFloat(x) == (m, e) such that x == m * 2**e, where m has
    --  exactly floatDigits(x) binary digits (or is zero)
    """  #381 (line in Coconut source)
    if x == 0:  #382 (line in Coconut source)
        return (0, 0)  #383 (line in Coconut source)
    mantissa, exponent_ = _math.frexp(x)  #384 (line in Coconut source)
    digits = floatDigits(x)  #385 (line in Coconut source)
    return (int(mantissa * 2**digits), exponent_ - digits)  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFloat)  #376 (line in Coconut source)


@_coconut_tco  #389 (line in Coconut source)
def encodeFloat(m: int, e: int) -> float:  #389 (line in Coconut source)
    """
    encodeFloat :: RealFloat a => Integer -> Int -> a
    """  #392 (line in Coconut source)
    return _coconut_tail_call_of(_math.ldexp)(float(m), e)  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFloat)  #389 (line in Coconut source)


def exponent(x: float) -> int:  #396 (line in Coconut source)
    """
    exponent :: RealFloat a => a -> Int
    """  #399 (line in Coconut source)
    return 0 if x == 0 else decodeFloat(x)[1] + floatDigits(x)  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exponent)  #396 (line in Coconut source)


def significand(x: float) -> float:  #403 (line in Coconut source)
    """
    significand :: RealFloat a => a -> a
    """  #406 (line in Coconut source)
    return _math.frexp(x)[0]  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(significand)  #403 (line in Coconut source)


@_coconut_tco  #410 (line in Coconut source)
def scaleFloat(n: int, x: float) -> float:  #410 (line in Coconut source)
    """
    scaleFloat :: RealFloat a => Int -> a -> a
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of(_math.ldexp)(x, n)  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaleFloat)  #410 (line in Coconut source)


def isDenormalized(x: float) -> bool:  #417 (line in Coconut source)
    """
    isDenormalized :: RealFloat a => a -> Bool
    """  #420 (line in Coconut source)
    return x != 0 and abs(x) < _sys.float_info.min  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isDenormalized)  #417 (line in Coconut source)


def isNegativeZero(x: float) -> bool:  #424 (line in Coconut source)
    """
    isNegativeZero :: RealFloat a => a -> Bool
    """  #427 (line in Coconut source)
    return x == 0 and _math.copysign(1, x) < 0  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNegativeZero)  #424 (line in Coconut source)


def isIEEE(x: float) -> bool:  #431 (line in Coconut source)
    """
    isIEEE :: RealFloat a => a -> Bool
    """  #434 (line in Coconut source)
    return True  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isIEEE)  #431 (line in Coconut source)


__all__ = [  #438 (line in Coconut source)
    "Int",  #439 (line in Coconut source)
    "Integer",  #440 (line in Coconut source)
    "Word",  #441 (line in Coconut source)
    "Float",  #442 (line in Coconut source)
    "Double",  #443 (line in Coconut source)
    "Rational",  #444 (line in Coconut source)
    "over",  #445 (line in Coconut source)
    "Num",  #446 (line in Coconut source)
    "Real",  #447 (line in Coconut source)
    "Integral",  #448 (line in Coconut source)
    "Fractional",  #449 (line in Coconut source)
    "Floating",  #450 (line in Coconut source)
    "RealFrac",  #451 (line in Coconut source)
    "RealFloat",  #452 (line in Coconut source)
    "negate",  #453 (line in Coconut source)
    "abs",  #454 (line in Coconut source)
    "signum",  #455 (line in Coconut source)
    "fromInteger",  #456 (line in Coconut source)
    "subtract",  #457 (line in Coconut source)
    "toRational",  #458 (line in Coconut source)
    "realToFrac",  #459 (line in Coconut source)
    "quot",  #460 (line in Coconut source)
    "rem",  #461 (line in Coconut source)
    "div",  #462 (line in Coconut source)
    "mod",  #463 (line in Coconut source)
    "quotRem",  #464 (line in Coconut source)
    "divMod",  #465 (line in Coconut source)
    "toInteger",  #466 (line in Coconut source)
    "fromIntegral",  #467 (line in Coconut source)
    "even",  #468 (line in Coconut source)
    "odd",  #469 (line in Coconut source)
    "gcd",  #470 (line in Coconut source)
    "lcm",  #471 (line in Coconut source)
    "power",  #472 (line in Coconut source)
    "fracPower",  #473 (line in Coconut source)
    "recip",  #474 (line in Coconut source)
    "fromRational",  #475 (line in Coconut source)
    "pi",  #476 (line in Coconut source)
    "exp",  #477 (line in Coconut source)
    "log",  #478 (line in Coconut source)
    "sqrt",  #479 (line in Coconut source)
    "logBase",  #480 (line in Coconut source)
    "sin",  #481 (line in Coconut source)
    "cos",  #482 (line in Coconut source)
    "tan",  #483 (line in Coconut source)
    "asin",  #484 (line in Coconut source)
    "acos",  #485 (line in Coconut source)
    "atan",  #486 (line in Coconut source)
    "sinh",  #487 (line in Coconut source)
    "cosh",  #488 (line in Coconut source)
    "tanh",  #489 (line in Coconut source)
    "asinh",  #490 (line in Coconut source)
    "acosh",  #491 (line in Coconut source)
    "atanh",  #492 (line in Coconut source)
    "log1p",  #493 (line in Coconut source)
    "expm1",  #494 (line in Coconut source)
    "truncate",  #495 (line in Coconut source)
    "properFraction",  #496 (line in Coconut source)
    "round",  #497 (line in Coconut source)
    "ceiling",  #498 (line in Coconut source)
    "floor",  #499 (line in Coconut source)
    "floatRadix",  #500 (line in Coconut source)
    "floatDigits",  #501 (line in Coconut source)
    "floatRange",  #502 (line in Coconut source)
    "decodeFloat",  #503 (line in Coconut source)
    "encodeFloat",  #504 (line in Coconut source)
    "exponent",  #505 (line in Coconut source)
    "significand",  #506 (line in Coconut source)
    "scaleFloat",  #507 (line in Coconut source)
    "isNaN",  #508 (line in Coconut source)
    "isInfinite",  #509 (line in Coconut source)
    "isDenormalized",  #510 (line in Coconut source)
    "isNegativeZero",  #511 (line in Coconut source)
    "isIEEE",  #512 (line in Coconut source)
    "atan2"]  #513 (line in Coconut source)
