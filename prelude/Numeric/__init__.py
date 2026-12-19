#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8a805d75

# Compiled with Coconut version 3.3.1-post_dev10
# This file was compiled from ../../prelude-source/Numeric/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numeric: showing and reading numbers in various formats, ported from
GHC's Numeric module (so that, e.g., showFFloat(Just(2), x)("") formats
exactly as Haskell does).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev10', '39', True)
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)
from decimal import Decimal as _Decimal  #8 (line in Coconut source)
from fractions import Fraction as _Fraction  #9 (line in Coconut source)

from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.show import ShowS  #12 (line in Coconut source)
from prelude.base.show import showFloat as _showFloat_str  #12 (line in Coconut source)
from prelude.base.read import lexDigits  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.base.read import readsPrec  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.Data.Char import intToDigit  #14 (line in Coconut source)
from prelude.Data.Char import digitToInt  #14 (line in Coconut source)
from prelude.Data.Char import isDigit  #14 (line in Coconut source)
from prelude.Data.Char import isOctDigit  #14 (line in Coconut source)
from prelude.Data.Char import isHexDigit  #14 (line in Coconut source)


# Showing integers:


@_coconut_tco  #20 (line in Coconut source)
def showSigned(show_pos: _coconut.typing.Callable[[T.Any], ShowS], d: int, x: T.Any) -> ShowS:  #20 (line in Coconut source)
    """
    showSigned :: Real a => (a -> ShowS) -> Int -> a -> ShowS
    -- shows x with show_pos, adding a minus sign (and parentheses, if
    --  the precedence d is above 6) for negative numbers
    """  #25 (line in Coconut source)
    if x < 0 and d > 6:  #26 (line in Coconut source)
        return (lambda s: "(-" + show_pos(-x)(")" + s))  #26 (line in Coconut source)
    if x < 0:  #26 (line in Coconut source)
        return (lambda s: "-" + show_pos(-x)(s))  #26 (line in Coconut source)
    return _coconut_tail_call(show_pos, x)  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showSigned)  #20 (line in Coconut source)


def showIntAtBase(base: int, to_chr: _coconut.typing.Callable[[int], str], n: int) -> ShowS:  #33 (line in Coconut source)
    """
    showIntAtBase :: Integral a => a -> (Int -> Char) -> a -> ShowS
    """  #36 (line in Coconut source)
    if base <= 1:  #37 (line in Coconut source)
        raise ValueError("Numeric.showIntAtBase: applied to unsupported base " + str(base))  #38 (line in Coconut source)
    if n < 0:  #39 (line in Coconut source)
        raise ValueError("Numeric.showIntAtBase: applied to negative number " + str(n))  #40 (line in Coconut source)
    digits = _int_digits(base, n)  #41 (line in Coconut source)
    return lambda s: "".join(map(to_chr, digits)) + s  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showIntAtBase)  #33 (line in Coconut source)


def _int_digits(base: int, n: int) -> list[int]:  #45 (line in Coconut source)
    return [n,] if n < base else _int_digits(base, n // base) + [n % base,]  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_int_digits)  #45 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def showInt(n: int) -> ShowS:  #49 (line in Coconut source)
    """
    showInt :: Integral a => a -> ShowS
    -- for non-negative numbers
    """  #53 (line in Coconut source)
    return _coconut_tail_call(showIntAtBase, 10, intToDigit, n)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showInt)  #49 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def showHex(n: int) -> ShowS:  #57 (line in Coconut source)
    """
    showHex :: Integral a => a -> ShowS
    -- e.g. showHex(255)("") == "ff"
    """  #61 (line in Coconut source)
    return _coconut_tail_call(showIntAtBase, 16, intToDigit, n)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showHex)  #57 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def showOct(n: int) -> ShowS:  #65 (line in Coconut source)
    """
    showOct :: Integral a => a -> ShowS
    """  #68 (line in Coconut source)
    return _coconut_tail_call(showIntAtBase, 8, intToDigit, n)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showOct)  #65 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def showBin(n: int) -> ShowS:  #72 (line in Coconut source)
    """
    showBin :: Integral a => a -> ShowS
    """  #75 (line in Coconut source)
    return _coconut_tail_call(showIntAtBase, 2, intToDigit, n)  #76 (line in Coconut source)


# Showing floats:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showBin)  #72 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def floatToDigits(base: int, x: _coconut.typing.Union[float, _Fraction, int]) -> (_coconut.typing.Tuple[list[int], int]):  #82 (line in Coconut source)
    """
    floatToDigits :: RealFloat a => Integer -> a -> ([Int], Int)
    -- floatToDigits(base, x) for x >= 0 is (digits, e) such that
    --  x == 0.d1d2...dn * base**e, with the shortest digits that uniquely
    --  identify x (for base 10; other bases give the exact expansion)
    """  #88 (line in Coconut source)
    if x == 0:  #89 (line in Coconut source)
        return ([0,], 0)  #90 (line in Coconut source)
    if base == 10 and (isinstance)(x, float):  #91 (line in Coconut source)
        dec = _Decimal(repr(x)).normalize().as_tuple()  #92 (line in Coconut source)
        digits = list(dec.digits)  #93 (line in Coconut source)
        return (digits, len(digits) + T.cast(int, dec.exponent))  #94 (line in Coconut source)
    return _coconut_tail_call(_exact_digits, base, _Fraction(x))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(floatToDigits)  #82 (line in Coconut source)


def _exact_digits(base: int, x: _Fraction) -> (_coconut.typing.Tuple[list[int], int]):  #98 (line in Coconut source)
    e = _base_exponent(base, x, 0)  #99 (line in Coconut source)
    scaled = x / _Fraction(base)**e  # in [1/base, 1)  #100 (line in Coconut source)
    return (_frac_digits(base, scaled, 64), e)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exact_digits)  #98 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def _base_exponent(base: int, x: _Fraction, e: int) -> int:  #104 (line in Coconut source)
    while True:  #104 (line in Coconut source)
        if x >= _Fraction(base)**e:  #105 (line in Coconut source)
            try:  #105 (line in Coconut source)
                _coconut_tre_check_0 = _base_exponent is _coconut_recursive_func_0  #105 (line in Coconut source)
            except _coconut.NameError:  #105 (line in Coconut source)
                _coconut_tre_check_0 = False  #105 (line in Coconut source)
            if _coconut_tre_check_0:  #105 (line in Coconut source)
                (base, x, e,) = (base, x, e + 1,)  #105 (line in Coconut source)
                continue  #105 (line in Coconut source)
            else:  #105 (line in Coconut source)
                return _coconut_tail_call(_base_exponent, base, x, e + 1)  #105 (line in Coconut source)

        if x < _Fraction(base)**(e - 1):  #105 (line in Coconut source)
            try:  #105 (line in Coconut source)
                _coconut_tre_check_0 = _base_exponent is _coconut_recursive_func_0  #105 (line in Coconut source)
            except _coconut.NameError:  #105 (line in Coconut source)
                _coconut_tre_check_0 = False  #105 (line in Coconut source)
            if _coconut_tre_check_0:  #105 (line in Coconut source)
                (base, x, e,) = (base, x, e - 1,)  #105 (line in Coconut source)
                continue  #105 (line in Coconut source)
            else:  #105 (line in Coconut source)
                return _coconut_tail_call(_base_exponent, base, x, e - 1)  #105 (line in Coconut source)

        return e  #105 (line in Coconut source)
        return None  #104 (line in Coconut source)


_coconut_recursive_func_0 = _base_exponent  #104 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_base_exponent)  #104 (line in Coconut source)


def _frac_digits(base: int, x: _Fraction, limit: int) -> list[int]:  #112 (line in Coconut source)
    return [] if x == 0 or limit == 0 else [int(x * base),] + _frac_digits(base, x * base - int(x * base), limit - 1)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_frac_digits)  #112 (line in Coconut source)


def _round_to(base: int, d: int, digits: list[int]) -> (_coconut.typing.Tuple[int, list[int]]):  #116 (line in Coconut source)
    """GHC's roundTo: round digits to d digits, returning (carry, digits)."""  #117 (line in Coconut source)
    half = base // 2  #118 (line in Coconut source)

    def f(n: int, even_prev: bool, ds: list[int]) -> (_coconut.typing.Tuple[int, list[int]]):  #120 (line in Coconut source)
        if not ds:  #121 (line in Coconut source)
            return (0, [0,] * n)  #122 (line in Coconut source)
        if n == 0:  #123 (line in Coconut source)
            x, rest = ds[0], ds[1:]  #124 (line in Coconut source)
            if x == half and even_prev and all((r == 0 for r in rest)):  #125 (line in Coconut source)
                return (0, [])  #126 (line in Coconut source)
            return (1 if x >= half else 0, [])  #127 (line in Coconut source)
        i = ds[0]  #128 (line in Coconut source)
        c, rest_digits = f(n - 1, i % 2 == 0, ds[1:])  #129 (line in Coconut source)
        i2 = c + i  #130 (line in Coconut source)
        return (1, [0,] + rest_digits) if i2 == base else (0, [i2,] + rest_digits)  #131 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(f, None, {"int": lambda: int, "bool": lambda: bool, "list": lambda: list, "_coconut": lambda: _coconut})  #120 (line in Coconut source)


    carry, rounded = f(d, True, digits)  #133 (line in Coconut source)
    return (1, [1,] + rounded) if carry == 1 else (0, rounded)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_round_to)  #116 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def _digit_str(ds: _coconut.typing.Iterable[int]) -> str:  #137 (line in Coconut source)
    return _coconut_tail_call("".join, map(intToDigit, ds))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_digit_str)  #137 (line in Coconut source)


def _mk0(s: str) -> str:  #140 (line in Coconut source)
    return s or "0"  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mk0)  #140 (line in Coconut source)


def _special(x: float) -> _coconut.typing.Optional[str]:  #143 (line in Coconut source)
    return "NaN" if x != x else "Infinity" if x == float("inf") else "-Infinity" if x == float("-inf") else None  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_special)  #143 (line in Coconut source)


def _fmt_exponent(digits: list[int], e: int, decs: _coconut.typing.Optional[int]) -> str:  #147 (line in Coconut source)
    if decs is None:  #148 (line in Coconut source)
        ds = _digit_str(digits)  #149 (line in Coconut source)
        if ds == "0":  #150 (line in Coconut source)
            return "0.0e0"  #151 (line in Coconut source)
        return ds[0] + "." + (ds[1:] or "0") + "e" + str(e - 1)  #152 (line in Coconut source)
    if decs <= 0:  #153 (line in Coconut source)
        if digits == [0,]:  #154 (line in Coconut source)
            return "0e0"  #155 (line in Coconut source)
        ei, rounded = _round_to(10, 1, digits)  #156 (line in Coconut source)
        return _digit_str(rounded[:-1] if ei > 0 else rounded)[0] + "e" + str(e - 1 + ei)  #157 (line in Coconut source)
    dec1 = max(decs, 1)  #158 (line in Coconut source)
    if digits == [0,]:  #159 (line in Coconut source)
        return "0." + "0" * dec1 + "e0"  #160 (line in Coconut source)
    ei1, rounded1 = _round_to(10, dec1 + 1, digits)  #161 (line in Coconut source)
    ds1 = _digit_str(rounded1[:-1] if ei1 > 0 else rounded1)  #162 (line in Coconut source)
    return ds1[0] + "." + ds1[1:] + "e" + str(e - 1 + ei1)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fmt_exponent)  #147 (line in Coconut source)


def _fmt_fixed(digits: list[int], e: int, decs: _coconut.typing.Optional[int]) -> str:  #166 (line in Coconut source)
    if decs is None:  #167 (line in Coconut source)
        ds = _digit_str(digits)  #168 (line in Coconut source)
        if e <= 0:  #169 (line in Coconut source)
            return "0." + "0" * -e + ds  #170 (line in Coconut source)
        int_part = ds[:e].ljust(e, "0")  #171 (line in Coconut source)
        return _mk0(int_part) + "." + _mk0(ds[e:])  #172 (line in Coconut source)
    dec0 = max(decs, 0)  #173 (line in Coconut source)
    if e >= 0:  #174 (line in Coconut source)
        ei, rounded = _round_to(10, dec0 + e, digits)  #175 (line in Coconut source)
        ds1 = _digit_str(rounded)  #176 (line in Coconut source)
        ls, rs = ds1[:e + ei], ds1[e + ei:]  #177 (line in Coconut source)
        return _mk0(ls) + ("." + rs if rs else "")  #178 (line in Coconut source)
    ei2, rounded2 = _round_to(10, dec0, [0,] * -e + digits)  #179 (line in Coconut source)
    ds2 = _digit_str(rounded2 if ei2 > 0 else [0,] + rounded2)  #180 (line in Coconut source)
    return ds2[0] + ("." + ds2[1:] if ds2[1:] else "")  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fmt_fixed)  #166 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def _format_real_float(fmt: str, decs: _coconut.typing.Optional[int], alt: bool, x: float) -> str:  #184 (line in Coconut source)
    while True:  #184 (line in Coconut source)
        special = _special(x)  #185 (line in Coconut source)
        if special is not None:  #186 (line in Coconut source)
            return special  #187 (line in Coconut source)
        if x < 0 or (x == 0 and str(x).startswith("-")):  #188 (line in Coconut source)
            return "-" + _format_real_float(fmt, decs, alt, -x)  #189 (line in Coconut source)
        digits, e = floatToDigits(10, x)  #190 (line in Coconut source)
        if fmt == "generic":  #191 (line in Coconut source)
            try:  #192 (line in Coconut source)
                _coconut_tre_check_0 = _format_real_float is _coconut_recursive_func_1  #192 (line in Coconut source)
            except _coconut.NameError:  #192 (line in Coconut source)
                _coconut_tre_check_0 = False  #192 (line in Coconut source)
            if _coconut_tre_check_0:  #192 (line in Coconut source)
                (fmt, decs, alt, x,) = ("exponent" if x < 0.1 or x >= 10**7 else "fixed", decs, alt, x,)  #192 (line in Coconut source)
                continue  #192 (line in Coconut source)
            else:  #192 (line in Coconut source)
                return _coconut_tail_call(_format_real_float, "exponent" if x < 0.1 or x >= 10**7 else "fixed", decs, alt, x)  #192 (line in Coconut source)

        if fmt == "exponent":  #193 (line in Coconut source)
            return _coconut_tail_call(_fmt_exponent, digits, e, decs)  #194 (line in Coconut source)
        fixed = _fmt_fixed(digits, e, decs)  #195 (line in Coconut source)
        return fixed + "." if alt and "." not in fixed else fixed  #196 (line in Coconut source)
        return None  #184 (line in Coconut source)


_coconut_recursive_func_1 = _format_real_float  #184 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format_real_float)  #184 (line in Coconut source)


if TYPE_CHECKING:  #199 (line in Coconut source)
    def _decs_of(decs: Maybe[int]) -> _coconut.typing.Optional[int]:  #199 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #199 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(decs: Maybe[int]) -> None:  #199 (line in Coconut source)
        if _coconut.isinstance(decs, Just):  #199 (line in Coconut source)
            pass  #199 (line in Coconut source)
        elif _coconut.isinstance(decs, Nothing):  #199 (line in Coconut source)
            pass  #199 (line in Coconut source)
        else:  #199 (line in Coconut source)
            _coconut.match_must_be_total(decs)  #199 (line in Coconut source)

else:  #199 (line in Coconut source)
    @_coconut_mark_as_match  #199 (line in Coconut source)
    def _decs_of(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #199 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #199 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #199 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #199 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #199 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #199 (line in Coconut source)
        if not _coconut_match_check_0:  #201 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #201 (line in Coconut source)
            if TYPE_CHECKING:  #201 (line in Coconut source)
                n = _coconut_sentinel  #201 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 1:  #201 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #201 (line in Coconut source)
                _coconut_match_temp_1 = Just  #201 (line in Coconut source)
                _coconut_match_temp_2 = _coconut.getattr(_coconut_match_temp_1, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_1)  #201 (line in Coconut source)
                if not _coconut_match_kwargs:  #201 (line in Coconut source)
                    _coconut_match_check_0 = True  #201 (line in Coconut source)
            if _coconut_match_check_0:  #201 (line in Coconut source)
                _coconut_match_check_0 = False  #201 (line in Coconut source)
                if not _coconut_match_check_0 and not TYPE_CHECKING:  #201 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_sentinel  #201 (line in Coconut source)
                    if (_coconut_match_temp_2) and (_coconut.isinstance(_coconut_match_temp_0, Just)):  #201 (line in Coconut source)
                        if TYPE_CHECKING:  #201 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_0  #201 (line in Coconut source)
                        else:  #201 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_tuple_getitem(_coconut_match_temp_0, _coconut_all_fields)  #201 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_3) >= 1:  #201 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_3[0]  #201 (line in Coconut source)
                            _coconut_match_temp_4 = (_coconut.len(_coconut_match_temp_3) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_3) <= _coconut.len(_coconut.getattr(_coconut_match_temp_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_0, "_coconut_data_defaults", {}) and _coconut_match_temp_3[i] == _coconut.getattr(_coconut_match_temp_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_0, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_0, "__match_args__") else _coconut.len(_coconut_match_temp_3) == 1  #201 (line in Coconut source)
                            if _coconut_match_temp_4:  #201 (line in Coconut source)
                                _coconut_match_check_0 = True  #201 (line in Coconut source)
                    if _coconut_match_check_0:  #201 (line in Coconut source)
                        if _coconut_match_set_name_n is not _coconut_sentinel:  #201 (line in Coconut source)
                            n = _coconut_match_set_name_n  #201 (line in Coconut source)

                if not _coconut_match_check_0:  #201 (line in Coconut source)
                    if (not _coconut_match_temp_2) and (_coconut.isinstance(_coconut_match_temp_0, Just)):  #201 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_self_match(Just, _coconut_match_temp_0)  # type: _coconut.bool  #201 (line in Coconut source)
                        _coconut_match_check_0 = True  #201 (line in Coconut source)
                    if _coconut_match_check_0:  #201 (line in Coconut source)
                        _coconut_match_check_0 = False  #201 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #201 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_sentinel  #201 (line in Coconut source)
                            if _coconut_match_temp_5:  #201 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_match_temp_0  #201 (line in Coconut source)
                                _coconut_match_check_0 = True  #201 (line in Coconut source)
                            if _coconut_match_check_0:  #201 (line in Coconut source)
                                if _coconut_match_set_name_n is not _coconut_sentinel:  #201 (line in Coconut source)
                                    n = _coconut_match_set_name_n  #201 (line in Coconut source)

                        if not _coconut_match_check_0:  #201 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_sentinel  #201 (line in Coconut source)
                            if not _coconut_match_temp_5:  #201 (line in Coconut source)
                                _coconut_match_temp_6 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #201 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_6, _coconut.tuple):  #201 (line in Coconut source)
                                    raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #201 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_6) < 1:  #201 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_6),))  #201 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut.getattr(_coconut_match_temp_0, _coconut_match_temp_6[0], _coconut_sentinel)  #201 (line in Coconut source)
                                if _coconut_match_temp_7 is not _coconut_sentinel:  #201 (line in Coconut source)
                                    _coconut_match_set_name_n = _coconut_match_temp_7  #201 (line in Coconut source)
                                    _coconut_match_check_0 = True  #201 (line in Coconut source)
                            if _coconut_match_check_0:  #201 (line in Coconut source)
                                if _coconut_match_set_name_n is not _coconut_sentinel:  #201 (line in Coconut source)
                                    n = _coconut_match_set_name_n  #201 (line in Coconut source)





            if _coconut_match_check_0:  #201 (line in Coconut source)

                    return n  #201 (line in Coconut source)

        if not _coconut_match_check_0:  #202 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #202 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 1:  #202 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #202 (line in Coconut source)
                _coconut_match_temp_9 = Nothing  #202 (line in Coconut source)
                _coconut_match_temp_10 = _coconut.getattr(_coconut_match_temp_9, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_9)  #202 (line in Coconut source)
                if not _coconut_match_kwargs:  #202 (line in Coconut source)
                    _coconut_match_check_0 = True  #202 (line in Coconut source)
            if _coconut_match_check_0:  #202 (line in Coconut source)
                _coconut_match_check_0 = False  #202 (line in Coconut source)
                if not _coconut_match_check_0 and not TYPE_CHECKING:  #202 (line in Coconut source)
                    if (_coconut_match_temp_10) and (_coconut.isinstance(_coconut_match_temp_8, Nothing)):  #202 (line in Coconut source)
                        _coconut_match_temp_11 = (_coconut_tuple_len(_coconut_match_temp_8) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_8, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_8) <= _coconut.len(_coconut.getattr(_coconut_match_temp_8, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_8, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_8, i) == _coconut.getattr(_coconut_match_temp_8, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_8, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_8, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_8) == 0  #202 (line in Coconut source)
                        if _coconut_match_temp_11:  #202 (line in Coconut source)
                            _coconut_match_check_0 = True  #202 (line in Coconut source)

                if not _coconut_match_check_0:  #202 (line in Coconut source)
                    if (not _coconut_match_temp_10) and (_coconut.isinstance(_coconut_match_temp_8, Nothing)):  #202 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_self_match(Nothing, _coconut_match_temp_8)  # type: _coconut.bool  #202 (line in Coconut source)
                        _coconut_match_check_0 = True  #202 (line in Coconut source)
                    if _coconut_match_check_0:  #202 (line in Coconut source)
                        _coconut_match_check_0 = False  #202 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #202 (line in Coconut source)
                            if _coconut_match_temp_12:  #202 (line in Coconut source)
                                _coconut_match_check_0 = True  #202 (line in Coconut source)

                        if not _coconut_match_check_0:  #202 (line in Coconut source)
                            if not _coconut_match_temp_12:  #202 (line in Coconut source)
                                _coconut_match_temp_13 = _coconut.getattr(Nothing, '__match_args__', ())  # type: _coconut.typing.Any  #202 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_13, _coconut.tuple):  #202 (line in Coconut source)
                                    raise _coconut.TypeError("Nothing.__match_args__ must be a tuple")  #202 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_13) < 0:  #202 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'Nothing' only supports %s)" % (_coconut.len(_coconut_match_temp_13),))  #202 (line in Coconut source)
                                _coconut_match_check_0 = True  #202 (line in Coconut source)





            if _coconut_match_check_0:  #202 (line in Coconut source)

                    return None  #202 (line in Coconut source)



        if _coconut_match_check_0 is False:  #199 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _decs_of:', _coconut_match_args)  #199 (line in Coconut source)




def showEFloat(decs: Maybe[int], x: float) -> ShowS:  #205 (line in Coconut source)
    """
    showEFloat :: RealFloat a => Maybe Int -> a -> ShowS
    -- scientific notation with decs digits after the decimal point (all
    --  needed digits for Nothing); e.g. showEFloat(Just(2), 1234.5)("")
    --  == "1.23e3"
    """  #211 (line in Coconut source)
    return lambda s: _format_real_float("exponent", _decs_of(decs), False, float(x)) + s  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showEFloat)  #205 (line in Coconut source)


def showFFloat(decs: Maybe[int], x: float) -> ShowS:  #215 (line in Coconut source)
    """
    showFFloat :: RealFloat a => Maybe Int -> a -> ShowS
    -- fixed notation with decs digits after the decimal point (all needed
    --  digits for Nothing); e.g. showFFloat(Just(2), 3.14159)("") == "3.14"
    """  #220 (line in Coconut source)
    return lambda s: _format_real_float("fixed", _decs_of(decs), False, float(x)) + s  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showFFloat)  #215 (line in Coconut source)


def showGFloat(decs: Maybe[int], x: float) -> ShowS:  #224 (line in Coconut source)
    """
    showGFloat :: RealFloat a => Maybe Int -> a -> ShowS
    -- fixed notation for 0.1 <= |x| < 10^7, and scientific otherwise
    """  #228 (line in Coconut source)
    return lambda s: _format_real_float("generic", _decs_of(decs), False, float(x)) + s  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showGFloat)  #224 (line in Coconut source)


def showFFloatAlt(decs: Maybe[int], x: float) -> ShowS:  #232 (line in Coconut source)
    """
    showFFloatAlt :: RealFloat a => Maybe Int -> a -> ShowS
    -- like showFFloat, but always includes a decimal point
    """  #236 (line in Coconut source)
    return lambda s: _format_real_float("fixed", _decs_of(decs), True, float(x)) + s  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showFFloatAlt)  #232 (line in Coconut source)


def showGFloatAlt(decs: Maybe[int], x: float) -> ShowS:  #240 (line in Coconut source)
    """
    showGFloatAlt :: RealFloat a => Maybe Int -> a -> ShowS
    -- like showGFloat, but always includes a decimal point
    """  #244 (line in Coconut source)
    return lambda s: _format_real_float("generic", _decs_of(decs), True, float(x)) + s  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showGFloatAlt)  #240 (line in Coconut source)


def showFloat(x: float) -> ShowS:  #248 (line in Coconut source)
    """
    showFloat :: RealFloat a => a -> ShowS
    -- the same format as show (but without parentheses for negatives)
    """  #252 (line in Coconut source)
    return lambda s: _showFloat_str(float(x)) + s  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showFloat)  #248 (line in Coconut source)


def showHFloat(x: float) -> ShowS:  #256 (line in Coconut source)
    """
    showHFloat :: RealFloat a => a -> ShowS
    -- hexadecimal floating point (e.g. showHFloat(-0.5)("") == "-0x1p-1")
    """  #260 (line in Coconut source)
    return lambda s: _hfloat(float(x)) + s  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showHFloat)  #256 (line in Coconut source)


def _hfloat(x: float) -> str:  #264 (line in Coconut source)
    special = _special(x)  #265 (line in Coconut source)
    if special is not None:  #266 (line in Coconut source)
        return special  #267 (line in Coconut source)
    if x < 0 or (x == 0 and str(x).startswith("-")):  #268 (line in Coconut source)
        return "-" + _hfloat(-x)  #269 (line in Coconut source)
    if x == 0:  #270 (line in Coconut source)
        return "0x0p+0"  #271 (line in Coconut source)
    mant, exp = x.hex()[2:].split("p")  # e.g. "1.8000000000000p+1"  #272 (line in Coconut source)
    lead, _, frac = mant.partition(".")  #273 (line in Coconut source)
    frac_stripped = frac.rstrip("0")  #274 (line in Coconut source)
    return "0x" + lead + ("." + frac_stripped if frac_stripped else "") + "p" + str(int(exp))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hfloat)  #264 (line in Coconut source)


def fromRat(x: _Fraction) -> float:  #278 (line in Coconut source)
    """
    fromRat :: RealFloat a => Rational -> a
    """  #281 (line in Coconut source)
    return float(x)  #282 (line in Coconut source)


# Reading numbers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRat)  #278 (line in Coconut source)


def readInt(base: int, is_digit: _coconut.typing.Callable[[str], bool], digit_value: _coconut.typing.Callable[[str], int], s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[int, str])]:  #288 (line in Coconut source)
    """
    readInt :: Num a => a -> (Char -> Bool) -> (Char -> Int) -> ReadS a
    """  #291 (line in Coconut source)
    n = next((i for i, c in enumerate(s) if not is_digit(c)), len(s))  #292 (line in Coconut source)
    if n == 0:  #293 (line in Coconut source)
        return []  #294 (line in Coconut source)
    return [((_coconut_complex_partial(reduce, {0: lambda acc, c: acc * base + digit_value(c), 2: 0}, 3, ()))(s[:n]), s[n:]),]  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readInt)  #288 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def readDec(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[int, str])]:  #298 (line in Coconut source)
    """
    readDec :: (Eq a, Num a) => ReadS a
    """  #301 (line in Coconut source)
    return _coconut_tail_call(readInt, 10, isDigit, digitToInt, s)  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readDec)  #298 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def readOct(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[int, str])]:  #305 (line in Coconut source)
    """
    readOct :: (Eq a, Num a) => ReadS a
    """  #308 (line in Coconut source)
    return _coconut_tail_call(readInt, 8, isOctDigit, digitToInt, s)  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readOct)  #305 (line in Coconut source)


@_coconut_tco  #312 (line in Coconut source)
def readHex(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[int, str])]:  #312 (line in Coconut source)
    """
    readHex :: (Eq a, Num a) => ReadS a
    -- e.g. readHex("ff rest") == [(255, " rest")]
    """  #316 (line in Coconut source)
    return _coconut_tail_call(readInt, 16, isHexDigit, digitToInt, s)  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readHex)  #312 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def readBin(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[int, str])]:  #320 (line in Coconut source)
    """
    readBin :: (Eq a, Num a) => ReadS a
    """  #323 (line in Coconut source)
    return _coconut_tail_call(readInt, 2, lambda c: c in "01", digitToInt, s)  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readBin)  #320 (line in Coconut source)


def readSigned(read_pos: _coconut.typing.Callable[[str], _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]]) -> _coconut.typing.Callable[[str], _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]]:  #327 (line in Coconut source)
    """
    readSigned :: Real a => ReadS a -> ReadS a
    """  #330 (line in Coconut source)

    @_coconut_tco  #332 (line in Coconut source)
    def go(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #332 (line in Coconut source)
        stripped = s.lstrip()  #333 (line in Coconut source)
        if stripped.startswith("-"):  #334 (line in Coconut source)
            return [(-x, t) for x, t in read_pos(stripped[1:].lstrip())]  #335 (line in Coconut source)
        return _coconut_tail_call(read_pos, stripped)  #336 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, {"str": lambda: str, "_coconut": lambda: _coconut, "T": lambda: T})  #332 (line in Coconut source)


    return go  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readSigned)  #327 (line in Coconut source)


def readFloat(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[float, str])]:  #341 (line in Coconut source)
    """
    readFloat :: RealFrac a => ReadS a
    -- reads an unsigned decimal number (or NaN/Infinity) as a float
    """  #345 (line in Coconut source)
    return [(float(x), t) for x, t in readsPrec(11, s) if (isinstance)(x, (int, float)) and not (isinstance)(x, bool) and x >= 0]  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFloat)  #341 (line in Coconut source)


__all__ = ["showSigned", "showIntAtBase", "showInt", "showHex", "showOct", "showBin", "floatToDigits", "showEFloat", "showFFloat", "showGFloat", "showFFloatAlt", "showGFloatAlt", "showFloat", "showHFloat", "fromRat", "readInt", "readDec", "readOct", "readHex", "readBin", "readSigned", "readFloat", "lexDigits"]  #349 (line in Coconut source)
