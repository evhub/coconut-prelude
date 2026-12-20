#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xed98cc73

# Compiled with Coconut version 3.3.1-post_dev14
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
_coconut_header_info = ('3.3.1-post_dev14', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
import math as _math  #8 (line in Coconut source)
from decimal import Decimal as _Decimal  #9 (line in Coconut source)
from fractions import Fraction as _Fraction  #10 (line in Coconut source)

from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Nothing  #12 (line in Coconut source)
from prelude.base.show import ShowS  #13 (line in Coconut source)
from prelude.base.show import showFloat as _showFloat_str  #13 (line in Coconut source)
from prelude.base.read import lexDigits  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.base.read import readsPrec  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Char import intToDigit  #15 (line in Coconut source)
from prelude.Data.Char import digitToInt  #15 (line in Coconut source)
from prelude.Data.Char import isDigit  #15 (line in Coconut source)
from prelude.Data.Char import isOctDigit  #15 (line in Coconut source)
from prelude.Data.Char import isHexDigit  #15 (line in Coconut source)


# Showing integers:


@_coconut_tco  #21 (line in Coconut source)
def showSigned(show_pos: _coconut.typing.Callable[[T.Any], ShowS], d: int, x: T.Any) -> ShowS:  #21 (line in Coconut source)
    """
    showSigned :: Real a => (a -> ShowS) -> Int -> a -> ShowS
    -- shows x with show_pos, adding a minus sign (and parentheses, if
    --  the precedence d is above 6) for negative numbers
    """  #26 (line in Coconut source)
    if x < 0 and d > 6:  #27 (line in Coconut source)
        return (lambda s: "(-" + show_pos(-x)(")" + s))  #27 (line in Coconut source)
    if x < 0:  #27 (line in Coconut source)
        return (lambda s: "-" + show_pos(-x)(s))  #27 (line in Coconut source)
    return _coconut_tail_call_of(show_pos)(x)  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showSigned)  #21 (line in Coconut source)


if TYPE_CHECKING:  #34 (line in Coconut source)
    def showIntAtBase(base: int, to_chr: _coconut.typing.Callable[[int], str], n: int) -> ShowS:  #34 (line in Coconut source)
        """
    showIntAtBase :: Integral a => a -> (Int -> Char) -> a -> ShowS
    """  #34 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    @_coconut_mark_as_match  #34 (line in Coconut source)
    def showIntAtBase(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #34 (line in Coconut source)
        """
    showIntAtBase :: Integral a => a -> (Int -> Char) -> a -> ShowS
    """  #34 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #34 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #34 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #34 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #34 (line in Coconut source)
        if TYPE_CHECKING:  #34 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #34 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #34 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #34 (line in Coconut source)
        if not _coconut_match_check_0:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #39 (line in Coconut source)
            _coconut_match_set_name_base = _coconut_sentinel  #39 (line in Coconut source)
            if TYPE_CHECKING:  #39 (line in Coconut source)
                base = _coconut_sentinel  #39 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("base" not in _coconut_match_kwargs):  #39 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("base")  #39 (line in Coconut source)
                _coconut_match_set_name_base = _coconut_match_temp_0  #39 (line in Coconut source)
                if not _coconut_match_kwargs:  #39 (line in Coconut source)
                    _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                if _coconut_match_set_name_base is not _coconut_sentinel:  #39 (line in Coconut source)
                    base = _coconut_match_set_name_base  #39 (line in Coconut source)
            if _coconut_match_check_0 and not (base <= 1):  #39 (line in Coconut source)
                _coconut_match_check_0 = False  #39 (line in Coconut source)

            if _coconut_match_check_0:  #39 (line in Coconut source)

                    if TYPE_CHECKING:  #39 (line in Coconut source)
                        assert base <= 1  #39 (line in Coconut source)
                    raise ValueError("Numeric.showIntAtBase: applied to unsupported base " + str(base))  #40 (line in Coconut source)

        if not _coconut_match_check_0:  #41 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #41 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #41 (line in Coconut source)
            if TYPE_CHECKING:  #41 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #41 (line in Coconut source)
                n = _coconut_sentinel  #41 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("n" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("n")  #41 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_1  #41 (line in Coconut source)
                if not _coconut_match_kwargs:  #41 (line in Coconut source)
                    _coconut_match_check_0 = True  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)
                if _coconut_match_set_name_n is not _coconut_sentinel:  #41 (line in Coconut source)
                    n = _coconut_match_set_name_n  #41 (line in Coconut source)
            if _coconut_match_check_0 and not (n < 0):  #41 (line in Coconut source)
                _coconut_match_check_0 = False  #41 (line in Coconut source)

            if _coconut_match_check_0:  #41 (line in Coconut source)

                    if TYPE_CHECKING:  #41 (line in Coconut source)
                        assert n < 0  #41 (line in Coconut source)
                    raise ValueError("Numeric.showIntAtBase: applied to negative number " + str(n))  #42 (line in Coconut source)

        if not _coconut_match_check_0:  #43 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #43 (line in Coconut source)
            _coconut_match_set_name_base = _coconut_sentinel  #43 (line in Coconut source)
            _coconut_match_set_name_to_chr = _coconut_sentinel  #43 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #43 (line in Coconut source)
            if TYPE_CHECKING:  #43 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #43 (line in Coconut source)
                base = _coconut_sentinel  #43 (line in Coconut source)
                to_chr = _coconut_sentinel  #43 (line in Coconut source)
                n = _coconut_sentinel  #43 (line in Coconut source)
            if (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("base" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("to_chr" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("n" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("base")  #43 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("to_chr")  #43 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("n")  #43 (line in Coconut source)
                _coconut_match_set_name_base = _coconut_match_temp_2  #43 (line in Coconut source)
                _coconut_match_set_name_to_chr = _coconut_match_temp_3  #43 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_4  #43 (line in Coconut source)
                if not _coconut_match_kwargs:  #43 (line in Coconut source)
                    _coconut_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)
                if _coconut_match_set_name_base is not _coconut_sentinel:  #43 (line in Coconut source)
                    base = _coconut_match_set_name_base  #43 (line in Coconut source)
                if _coconut_match_set_name_to_chr is not _coconut_sentinel:  #43 (line in Coconut source)
                    to_chr = _coconut_match_set_name_to_chr  #43 (line in Coconut source)
                if _coconut_match_set_name_n is not _coconut_sentinel:  #43 (line in Coconut source)
                    n = _coconut_match_set_name_n  #43 (line in Coconut source)

            if _coconut_match_check_0:  #43 (line in Coconut source)

                    return lambda s: "".join(map(to_chr, _int_digits(base, n))) + s  #43 (line in Coconut source)



        if _coconut_match_check_0 is False:  #34 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def showIntAtBase:', _coconut_match_args)  #34 (line in Coconut source)




def _int_digits(base: int, n: int) -> list[int]:  #46 (line in Coconut source)
    return [n,] if n < base else _int_digits(base, n // base) + [n % base,]  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_int_digits)  #46 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def showInt(n: int) -> ShowS:  #50 (line in Coconut source)
    """
    showInt :: Integral a => a -> ShowS
    -- for non-negative numbers
    """  #54 (line in Coconut source)
    return _coconut_tail_call_of(showIntAtBase)(10, intToDigit, n)  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showInt)  #50 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def showHex(n: int) -> ShowS:  #58 (line in Coconut source)
    """
    showHex :: Integral a => a -> ShowS
    -- e.g. showHex(255)("") == "ff"
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(showIntAtBase)(16, intToDigit, n)  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showHex)  #58 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def showOct(n: int) -> ShowS:  #66 (line in Coconut source)
    """
    showOct :: Integral a => a -> ShowS
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(showIntAtBase)(8, intToDigit, n)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showOct)  #66 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def showBin(n: int) -> ShowS:  #73 (line in Coconut source)
    """
    showBin :: Integral a => a -> ShowS
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(showIntAtBase)(2, intToDigit, n)  #77 (line in Coconut source)


# Showing floats:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showBin)  #73 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def floatToDigits(base: int, x: _coconut.typing.Union[float, _Fraction, int]) -> (_coconut.typing.Tuple[list[int], int]):  #83 (line in Coconut source)
    """
    floatToDigits :: RealFloat a => Integer -> a -> ([Int], Int)
    -- floatToDigits(base, x) for x >= 0 is (digits, e) such that
    --  x == 0.d1d2...dn * base**e, with the shortest digits that uniquely
    --  identify x (for base 10; other bases give the exact expansion)
    """  #89 (line in Coconut source)
    if x == 0:  #90 (line in Coconut source)
        return ([0,], 0)  #91 (line in Coconut source)
    if base == 10 and (isinstance)(x, float):  #92 (line in Coconut source)
        dec = _Decimal(repr(x)).normalize().as_tuple()  #93 (line in Coconut source)
        digits = list(dec.digits)  #94 (line in Coconut source)
        return (digits, len(digits) + T.cast(int, dec.exponent))  #95 (line in Coconut source)
    return _coconut_tail_call_of(_exact_digits)(base, _Fraction(x))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(floatToDigits)  #83 (line in Coconut source)


def _exact_digits(base: int, x: _Fraction) -> (_coconut.typing.Tuple[list[int], int]):  #99 (line in Coconut source)
    e = _base_exponent(base, x, 0)  #100 (line in Coconut source)
    scaled = x / _Fraction(base)**e  # in [1/base, 1)  #101 (line in Coconut source)
    return (_frac_digits(base, scaled, 64), e)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exact_digits)  #99 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def _base_exponent(base: int, x: _Fraction, e: int) -> int:  #105 (line in Coconut source)
    while True:  #105 (line in Coconut source)
        if x >= _Fraction(base)**e:  #106 (line in Coconut source)
            try:  #106 (line in Coconut source)
                _coconut_tre_check_0 = _base_exponent is _coconut_recursive_func_0  #106 (line in Coconut source)
            except _coconut.NameError:  #106 (line in Coconut source)
                _coconut_tre_check_0 = False  #106 (line in Coconut source)
            if _coconut_tre_check_0:  #106 (line in Coconut source)
                (base, x, e,) = (base, x, e + 1,)  #106 (line in Coconut source)
                continue  #106 (line in Coconut source)
            else:  #106 (line in Coconut source)
                return _coconut_tail_call_of(_base_exponent)(base, x, e + 1)  #106 (line in Coconut source)

        if x < _Fraction(base)**(e - 1):  #106 (line in Coconut source)
            try:  #106 (line in Coconut source)
                _coconut_tre_check_0 = _base_exponent is _coconut_recursive_func_0  #106 (line in Coconut source)
            except _coconut.NameError:  #106 (line in Coconut source)
                _coconut_tre_check_0 = False  #106 (line in Coconut source)
            if _coconut_tre_check_0:  #106 (line in Coconut source)
                (base, x, e,) = (base, x, e - 1,)  #106 (line in Coconut source)
                continue  #106 (line in Coconut source)
            else:  #106 (line in Coconut source)
                return _coconut_tail_call_of(_base_exponent)(base, x, e - 1)  #106 (line in Coconut source)

        return e  #106 (line in Coconut source)
        return None  #105 (line in Coconut source)


_coconut_recursive_func_0 = _base_exponent  #105 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_base_exponent)  #105 (line in Coconut source)


def _frac_digits(base: int, x: _Fraction, limit: int) -> list[int]:  #113 (line in Coconut source)
    return [] if x == 0 or limit == 0 else [int(x * base),] + _frac_digits(base, x * base - int(x * base), limit - 1)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_frac_digits)  #113 (line in Coconut source)


if TYPE_CHECKING:  #117 (line in Coconut source)
    def _round_digits(base: int, n: int, even_prev: bool, ds: list[int]) -> (_coconut.typing.Tuple[int, list[int]]):  #117 (line in Coconut source)
        """GHC's roundTo's f: round ds to n digits (after an even digit if even_prev), returning (carry, digits)."""  #117 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #117 (line in Coconut source)
else:  #117 (line in Coconut source)
    @_coconut_mark_as_match  #117 (line in Coconut source)
    def _round_digits(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #117 (line in Coconut source)
        """GHC's roundTo's f: round ds to n digits (after an even digit if even_prev), returning (carry, digits)."""  #117 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #117 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #117 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #117 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #117 (line in Coconut source)
        if TYPE_CHECKING:  #117 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #117 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #117 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #117 (line in Coconut source)
        if not _coconut_match_check_1:  #120 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #120 (line in Coconut source)
            _coconut_match_temp_5 = False  #120 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #120 (line in Coconut source)
            if TYPE_CHECKING:  #120 (line in Coconut source)
                n = _coconut_sentinel  #120 (line in Coconut source)
            if (_coconut_match_args_len == 4) and ("n" not in _coconut_match_kwargs):  #120 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #120 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[3]  #120 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_7, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 0):  #120 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_6  #120 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)  #120 (line in Coconut source)
                    if not _coconut_match_kwargs:  #120 (line in Coconut source)
                        _coconut_match_check_1 = True  #120 (line in Coconut source)
            if _coconut_match_check_1:  #120 (line in Coconut source)
                if _coconut_match_set_name_n is not _coconut_sentinel:  #120 (line in Coconut source)
                    n = _coconut_match_set_name_n  #120 (line in Coconut source)
            if _coconut_match_check_1 and (_coconut_match_temp_5):  #120 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _round_digits:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #120 (line in Coconut source)
# round half to even
            if _coconut_match_check_1:  #120 (line in Coconut source)

                    return (0, [0,] * n)  #120 (line in Coconut source)


        if not _coconut_match_check_1:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #122 (line in Coconut source)
            _coconut_match_temp_8 = False  #122 (line in Coconut source)
            _coconut_match_set_name_base = _coconut_sentinel  #122 (line in Coconut source)
            _coconut_match_set_name_even_prev = _coconut_sentinel  #122 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #122 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #122 (line in Coconut source)
            if TYPE_CHECKING:  #122 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #122 (line in Coconut source)
                base = _coconut_sentinel  #122 (line in Coconut source)
                even_prev = _coconut_sentinel  #122 (line in Coconut source)
                x = _coconut_sentinel  #122 (line in Coconut source)
                rest = _coconut_sentinel  #122 (line in Coconut source)
            if (_coconut_match_args_len == 4) and ("base" not in _coconut_match_kwargs) and ("even_prev" not in _coconut_match_kwargs):  #122 (line in Coconut source)
                if _coconut_match_args[1] == 0:  #122 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("base")  #122 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("even_prev")  #122 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[3]  #122 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) >= 1):  #122 (line in Coconut source)
                        _coconut_match_set_name_base = _coconut_match_temp_9  #122 (line in Coconut source)
                        _coconut_match_set_name_even_prev = _coconut_match_temp_10  #122 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)  #122 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11[0]  #122 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut.list(_coconut_match_temp_11[1:])  #122 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_12  #122 (line in Coconut source)
                        if not _coconut_match_kwargs:  #122 (line in Coconut source)
                            _coconut_match_check_1 = True  #122 (line in Coconut source)
            if _coconut_match_check_1:  #122 (line in Coconut source)
                if _coconut_match_set_name_base is not _coconut_sentinel:  #122 (line in Coconut source)
                    base = _coconut_match_set_name_base  #122 (line in Coconut source)
                if _coconut_match_set_name_even_prev is not _coconut_sentinel:  #122 (line in Coconut source)
                    even_prev = _coconut_match_set_name_even_prev  #122 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #122 (line in Coconut source)
                    x = _coconut_match_set_name_x  #122 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #122 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #122 (line in Coconut source)
            if _coconut_match_check_1 and not (x == base // 2 and even_prev and all((r == 0 for r in rest))):  #122 (line in Coconut source)
                _coconut_match_check_1 = False  #122 (line in Coconut source)
            if _coconut_match_check_1 and (_coconut_match_temp_8):  #122 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _round_digits:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #122 (line in Coconut source)

            if _coconut_match_check_1:  #122 (line in Coconut source)

                    if TYPE_CHECKING:  #122 (line in Coconut source)
                        assert x == base // 2 and even_prev and all((r == 0 for r in rest))  #122 (line in Coconut source)
                    return (0, [])  #122 (line in Coconut source)

        if not _coconut_match_check_1:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #123 (line in Coconut source)
            _coconut_match_temp_13 = False  #123 (line in Coconut source)
            _coconut_match_set_name_base = _coconut_sentinel  #123 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #123 (line in Coconut source)
            if TYPE_CHECKING:  #123 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #123 (line in Coconut source)
                base = _coconut_sentinel  #123 (line in Coconut source)
                x = _coconut_sentinel  #123 (line in Coconut source)
            if (_coconut_match_args_len == 4) and ("base" not in _coconut_match_kwargs):  #123 (line in Coconut source)
                if _coconut_match_args[1] == 0:  #123 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("base")  #123 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[3]  #123 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_15, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_15) >= 1):  #123 (line in Coconut source)
                        _coconut_match_set_name_base = _coconut_match_temp_14  #123 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)  #123 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15[0]  #123 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut.list(_coconut_match_temp_15[1:])  #123 (line in Coconut source)
                        if not _coconut_match_kwargs:  #123 (line in Coconut source)
                            _coconut_match_check_1 = True  #123 (line in Coconut source)
            if _coconut_match_check_1:  #123 (line in Coconut source)
                if _coconut_match_set_name_base is not _coconut_sentinel:  #123 (line in Coconut source)
                    base = _coconut_match_set_name_base  #123 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #123 (line in Coconut source)
                    x = _coconut_match_set_name_x  #123 (line in Coconut source)
            if _coconut_match_check_1 and (_coconut_match_temp_13):  #123 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _round_digits:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #123 (line in Coconut source)

            if _coconut_match_check_1:  #123 (line in Coconut source)

                    return (1 if x >= base // 2 else 0, [])  #123 (line in Coconut source)

        if not _coconut_match_check_1:  #124 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 4) and ("base" not in _coconut_match_kwargs_store) and ("n" not in _coconut_match_kwargs_store)) and ((_coconut.isinstance(_coconut_match_args[3], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[3], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[3]) >= 1):  #124 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #124 (line in Coconut source)
                _coconut_match_temp_17 = False  #124 (line in Coconut source)
                _coconut_match_set_name_base = _coconut_sentinel  #124 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #124 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #124 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #124 (line in Coconut source)
                if TYPE_CHECKING:  #124 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #124 (line in Coconut source)
                    base = _coconut_sentinel  #124 (line in Coconut source)
                    n = _coconut_sentinel  #124 (line in Coconut source)
                    i = _coconut_sentinel  #124 (line in Coconut source)
                    rest = _coconut_sentinel  #124 (line in Coconut source)
                if (_coconut_match_args_len == 4) and ("base" not in _coconut_match_kwargs) and ("n" not in _coconut_match_kwargs):  #124 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("base")  #124 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #124 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[3]  #124 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_20, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) >= 1):  #124 (line in Coconut source)
                        _coconut_match_set_name_base = _coconut_match_temp_18  #124 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_19  #124 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)  #124 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_20[0]  #124 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut.list(_coconut_match_temp_20[1:])  #124 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_21  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_1 = True  #124 (line in Coconut source)
                if _coconut_match_check_1:  #124 (line in Coconut source)
                    if _coconut_match_set_name_base is not _coconut_sentinel:  #124 (line in Coconut source)
                        base = _coconut_match_set_name_base  #124 (line in Coconut source)
                    if _coconut_match_set_name_n is not _coconut_sentinel:  #124 (line in Coconut source)
                        n = _coconut_match_set_name_n  #124 (line in Coconut source)
                    if _coconut_match_set_name_i is not _coconut_sentinel:  #124 (line in Coconut source)
                        i = _coconut_match_set_name_i  #124 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #124 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #124 (line in Coconut source)
                if _coconut_match_check_1 and (_coconut_match_temp_17):  #124 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _round_digits:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #124 (line in Coconut source)

            if _coconut_match_check_1:  #124 (line in Coconut source)

                    c, rest_digits = _round_digits(base, n - 1, i % 2 == 0, rest)  #125 (line in Coconut source)
                    return (1, [0,] + rest_digits) if c + i == base else (0, [c + i,] + rest_digits)  #126 (line in Coconut source)



        if _coconut_match_check_1 is False:  #117 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _round_digits:', _coconut_match_args)  #117 (line in Coconut source)




def _round_to(base: int, d: int, digits: list[int]) -> (_coconut.typing.Tuple[int, list[int]]):  #129 (line in Coconut source)
    """GHC's roundTo: round digits to d digits, returning (carry, digits)."""  #130 (line in Coconut source)
    _coconut_where_carry_0, _coconut_where_rounded_0 = _round_digits(base, d, True, digits)  #132 (line in Coconut source)


    return (_coconut_where_carry_0, [1,] + _coconut_where_rounded_0 if _coconut_where_carry_0 == 1 else _coconut_where_rounded_0)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_round_to)  #129 (line in Coconut source)


def _digit_str(ds: _coconut.typing.Iterable[int]) -> str:  #131 (line in Coconut source)
    return "".join(map(intToDigit, ds))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_digit_str)  #135 (line in Coconut source)


def _mk0(s: str) -> str:  #138 (line in Coconut source)
    return s or "0"  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mk0)  #138 (line in Coconut source)


def _is_negative(x: float) -> bool:  #141 (line in Coconut source)
    """Whether x is negative, including -0.0."""  #142 (line in Coconut source)
    return _math.copysign(1.0, x) < 0  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_negative)  #141 (line in Coconut source)


if TYPE_CHECKING:  #146 (line in Coconut source)
    def _show_special(x: float) -> str:  #146 (line in Coconut source)
        """How Haskell shows a NaN or an infinity."""  #146 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #146 (line in Coconut source)
else:  #146 (line in Coconut source)
    @_coconut_mark_as_match  #146 (line in Coconut source)
    def _show_special(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #146 (line in Coconut source)
        """How Haskell shows a NaN or an infinity."""  #146 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #146 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #146 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #146 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #146 (line in Coconut source)
        if TYPE_CHECKING:  #146 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #146 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #146 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #146 (line in Coconut source)
        if not _coconut_match_check_2:  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #149 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #149 (line in Coconut source)
            if TYPE_CHECKING:  #149 (line in Coconut source)
                x = _coconut_sentinel  #149 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #149 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_22  #149 (line in Coconut source)
                if not _coconut_match_kwargs:  #149 (line in Coconut source)
                    _coconut_match_check_2 = True  #149 (line in Coconut source)
            if _coconut_match_check_2:  #149 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #149 (line in Coconut source)
                    x = _coconut_match_set_name_x  #149 (line in Coconut source)
            if _coconut_match_check_2 and not (x != x):  #149 (line in Coconut source)
                _coconut_match_check_2 = False  #149 (line in Coconut source)

            if _coconut_match_check_2:  #149 (line in Coconut source)

                    if TYPE_CHECKING:  #149 (line in Coconut source)
                        assert x != x  #149 (line in Coconut source)
                    return "NaN"  #149 (line in Coconut source)

        if not _coconut_match_check_2:  #150 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #150 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #150 (line in Coconut source)
            if TYPE_CHECKING:  #150 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #150 (line in Coconut source)
                x = _coconut_sentinel  #150 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #150 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #150 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_23  #150 (line in Coconut source)
                if not _coconut_match_kwargs:  #150 (line in Coconut source)
                    _coconut_match_check_2 = True  #150 (line in Coconut source)
            if _coconut_match_check_2:  #150 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #150 (line in Coconut source)
                    x = _coconut_match_set_name_x  #150 (line in Coconut source)
            if _coconut_match_check_2 and not (x > 0):  #150 (line in Coconut source)
                _coconut_match_check_2 = False  #150 (line in Coconut source)

            if _coconut_match_check_2:  #150 (line in Coconut source)

                    if TYPE_CHECKING:  #150 (line in Coconut source)
                        assert x > 0  #150 (line in Coconut source)
                    return "Infinity"  #150 (line in Coconut source)

        if not _coconut_match_check_2:  #151 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #151 (line in Coconut source)
            if TYPE_CHECKING:  #151 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #151 (line in Coconut source)
            if _coconut_match_args_len == 1:  #151 (line in Coconut source)
                if not _coconut_match_kwargs:  #151 (line in Coconut source)
                    _coconut_match_check_2 = True  #151 (line in Coconut source)

            if _coconut_match_check_2:  #151 (line in Coconut source)

                    return "-Infinity"  #151 (line in Coconut source)



        if _coconut_match_check_2 is False:  #146 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_special:', _coconut_match_args)  #146 (line in Coconut source)




if TYPE_CHECKING:  #154 (line in Coconut source)
    def _fmt_exponent(digits: list[int], e: int, decs: Maybe[int]) -> str:  #154 (line in Coconut source)
        """The scientific notation for 0.digits * 10^e, with decs digits after the point (all of them for Nothing)."""  #154 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #154 (line in Coconut source)
else:  #154 (line in Coconut source)
    @_coconut_mark_as_match  #154 (line in Coconut source)
    def _fmt_exponent(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #154 (line in Coconut source)
        """The scientific notation for 0.digits * 10^e, with decs digits after the point (all of them for Nothing)."""  #154 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #154 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #154 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #154 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #154 (line in Coconut source)
        if TYPE_CHECKING:  #154 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #154 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #154 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #154 (line in Coconut source)
        if not _coconut_match_check_3:  #157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #157 (line in Coconut source)
            _coconut_match_temp_24 = False  #157 (line in Coconut source)
            if TYPE_CHECKING:  #157 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_sentinel  #157 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_sentinel  #157 (line in Coconut source)
                _coconut_match_temp_27 = False  # type: _coconut.bool  #157 (line in Coconut source)
            if _coconut_match_args_len == 3:  #157 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #157 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2]  #157 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_28, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_28) == 1) and (_coconut_match_temp_28[0] == 0):  #157 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)  #157 (line in Coconut source)
                    _coconut_match_temp_29 = Nothing  #157 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_25, _coconut_match_temp_29)):  #157 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut.getattr(_coconut_match_temp_29, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_29)  #157 (line in Coconut source)
                        if not _coconut_match_kwargs:  #157 (line in Coconut source)
                            _coconut_match_check_3 = True  #157 (line in Coconut source)
            if _coconut_match_check_3:  #157 (line in Coconut source)
                _coconut_match_check_3 = False  #157 (line in Coconut source)
                if not _coconut_match_check_3 and not TYPE_CHECKING:  #157 (line in Coconut source)
                    if _coconut_match_temp_26:  #157 (line in Coconut source)
                        _coconut_match_temp_30 = (_coconut_tuple_len(_coconut_match_temp_25) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_25, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_25) <= _coconut.len(_coconut.getattr(_coconut_match_temp_25, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_25, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_25, i) == _coconut.getattr(_coconut_match_temp_25, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_25, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_25, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_25) == 0  #157 (line in Coconut source)
                        if _coconut_match_temp_30:  #157 (line in Coconut source)
                            _coconut_match_check_3 = True  #157 (line in Coconut source)

                if not _coconut_match_check_3:  #157 (line in Coconut source)
                    if not _coconut_match_temp_26:  #157 (line in Coconut source)
                        if TYPE_CHECKING:  #157 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_25, Nothing)  #157 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut_self_match(Nothing, _coconut_match_temp_25)  #157 (line in Coconut source)
                        else:  #157 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut_self_match(Nothing, _coconut_match_temp_25)  #157 (line in Coconut source)
                        _coconut_match_check_3 = True  #157 (line in Coconut source)
                    if _coconut_match_check_3:  #157 (line in Coconut source)
                        _coconut_match_check_3 = False  #157 (line in Coconut source)
                        if not _coconut_match_check_3 and not TYPE_CHECKING:  #157 (line in Coconut source)
                            if _coconut_match_temp_27:  #157 (line in Coconut source)
                                _coconut_match_check_3 = True  #157 (line in Coconut source)

                        if not _coconut_match_check_3:  #157 (line in Coconut source)
                            if not _coconut_match_temp_27:  #157 (line in Coconut source)
                                _coconut_match_check_3 = True  #157 (line in Coconut source)




            if _coconut_match_check_3 and (_coconut_match_temp_24):  #157 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _fmt_exponent:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #157 (line in Coconut source)

            if _coconut_match_check_3:  #157 (line in Coconut source)

                    return "0.0e0"  #157 (line in Coconut source)

        if not _coconut_match_check_3:  #158 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 3) and ("digits" not in _coconut_match_kwargs_store) and ("e" not in _coconut_match_kwargs_store)) and (_coconut.isinstance(_coconut_match_args[2], Nothing)):  #158 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #158 (line in Coconut source)
                _coconut_match_set_name_digits = _coconut_sentinel  #158 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #158 (line in Coconut source)
                if TYPE_CHECKING:  #158 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #158 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_sentinel  #158 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_sentinel  #158 (line in Coconut source)
                    _coconut_match_temp_33 = False  # type: _coconut.bool  #158 (line in Coconut source)
                    digits = _coconut_sentinel  #158 (line in Coconut source)
                    e = _coconut_sentinel  #158 (line in Coconut source)
                if (_coconut_match_args_len == 3) and ("digits" not in _coconut_match_kwargs) and ("e" not in _coconut_match_kwargs):  #158 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("digits")  #158 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #158 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[2]  #158 (line in Coconut source)
                    _coconut_match_set_name_digits = _coconut_match_temp_34  #158 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_35  #158 (line in Coconut source)
                    _coconut_match_temp_36 = Nothing  #158 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_31, _coconut_match_temp_36)):  #158 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut.getattr(_coconut_match_temp_36, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_36)  #158 (line in Coconut source)
                        if not _coconut_match_kwargs:  #158 (line in Coconut source)
                            _coconut_match_check_3 = True  #158 (line in Coconut source)
                if _coconut_match_check_3:  #158 (line in Coconut source)
                    _coconut_match_check_3 = False  #158 (line in Coconut source)
                    if not _coconut_match_check_3 and not TYPE_CHECKING:  #158 (line in Coconut source)
                        if _coconut_match_temp_32:  #158 (line in Coconut source)
                            _coconut_match_temp_37 = (_coconut_tuple_len(_coconut_match_temp_31) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_31, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_31) <= _coconut.len(_coconut.getattr(_coconut_match_temp_31, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_31, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_31, i) == _coconut.getattr(_coconut_match_temp_31, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_31, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_31, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_31) == 0  #158 (line in Coconut source)
                            if _coconut_match_temp_37:  #158 (line in Coconut source)
                                _coconut_match_check_3 = True  #158 (line in Coconut source)

                    if not _coconut_match_check_3:  #158 (line in Coconut source)
                        if not _coconut_match_temp_32:  #158 (line in Coconut source)
                            if TYPE_CHECKING:  #158 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_31, Nothing)  #158 (line in Coconut source)
                                _coconut_match_temp_33 = _coconut_self_match(Nothing, _coconut_match_temp_31)  #158 (line in Coconut source)
                            else:  #158 (line in Coconut source)
                                _coconut_match_temp_33 = _coconut_self_match(Nothing, _coconut_match_temp_31)  #158 (line in Coconut source)
                            _coconut_match_check_3 = True  #158 (line in Coconut source)
                        if _coconut_match_check_3:  #158 (line in Coconut source)
                            _coconut_match_check_3 = False  #158 (line in Coconut source)
                            if not _coconut_match_check_3 and not TYPE_CHECKING:  #158 (line in Coconut source)
                                if _coconut_match_temp_33:  #158 (line in Coconut source)
                                    _coconut_match_check_3 = True  #158 (line in Coconut source)

                            if not _coconut_match_check_3:  #158 (line in Coconut source)
                                if not _coconut_match_temp_33:  #158 (line in Coconut source)
                                    _coconut_match_check_3 = True  #158 (line in Coconut source)




                if _coconut_match_check_3:  #158 (line in Coconut source)
                    if _coconut_match_set_name_digits is not _coconut_sentinel:  #158 (line in Coconut source)
                        digits = _coconut_match_set_name_digits  #158 (line in Coconut source)
                    if _coconut_match_set_name_e is not _coconut_sentinel:  #158 (line in Coconut source)
                        e = _coconut_match_set_name_e  #158 (line in Coconut source)

            if _coconut_match_check_3:  #158 (line in Coconut source)

                    ds = _digit_str(digits)  #159 (line in Coconut source)
                    return ds[0] + "." + (ds[1:] or "0") + "e" + str(e - 1)  #160 (line in Coconut source)

        if not _coconut_match_check_3:  #161 (line in Coconut source)
            if not TYPE_CHECKING:  #161 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut_match_args_len == 3)  #161 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) == 1):  #161 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #161 (line in Coconut source)
                _coconut_match_temp_38 = False  #161 (line in Coconut source)
                if TYPE_CHECKING:  #161 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #161 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_sentinel  #161 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_sentinel  #161 (line in Coconut source)
                    _coconut_match_temp_41 = False  # type: _coconut.bool  #161 (line in Coconut source)
                    n = _coconut_sentinel  #161 (line in Coconut source)
                if _coconut_match_args_len == 3:  #161 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[0]  #161 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[2]  #161 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_42, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_42, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_42) == 1) and (_coconut_match_temp_42[0] == 0):  #161 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut.isinstance(_coconut_match_temp_42, _coconut.str_like_types)  #161 (line in Coconut source)
                        _coconut_match_temp_43 = Just  #161 (line in Coconut source)
                        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_39, _coconut_match_temp_43)):  #161 (line in Coconut source)
                            _coconut_match_temp_40 = _coconut.getattr(_coconut_match_temp_43, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_43)  #161 (line in Coconut source)
                            if not _coconut_match_kwargs:  #161 (line in Coconut source)
                                _coconut_match_check_3 = True  #161 (line in Coconut source)
                if _coconut_match_check_3:  #161 (line in Coconut source)
                    _coconut_match_check_3 = False  #161 (line in Coconut source)
                    if not _coconut_match_check_3 and not TYPE_CHECKING:  #161 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_sentinel  #161 (line in Coconut source)
                        if _coconut_match_temp_40:  #161 (line in Coconut source)
                            if TYPE_CHECKING:  #161 (line in Coconut source)
                                _coconut_match_temp_44 = _coconut_match_temp_39  #161 (line in Coconut source)
                            else:  #161 (line in Coconut source)
                                _coconut_match_temp_44 = _coconut_tuple_getitem(_coconut_match_temp_39, _coconut_all_fields)  #161 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_44) >= 1:  #161 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_match_temp_44[0]  #161 (line in Coconut source)
                                _coconut_match_temp_45 = (_coconut.len(_coconut_match_temp_44) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_39, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_44) <= _coconut.len(_coconut.getattr(_coconut_match_temp_39, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_39, "_coconut_data_defaults", {}) and _coconut_match_temp_44[i] == _coconut.getattr(_coconut_match_temp_39, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_39, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_39, "__match_args__") else _coconut.len(_coconut_match_temp_44) == 1  #161 (line in Coconut source)
                                if _coconut_match_temp_45:  #161 (line in Coconut source)
                                    _coconut_match_check_3 = True  #161 (line in Coconut source)
                        if _coconut_match_check_3:  #161 (line in Coconut source)
                            if _coconut_match_set_name_n is not _coconut_sentinel:  #161 (line in Coconut source)
                                n = _coconut_match_set_name_n  #161 (line in Coconut source)

                    if not _coconut_match_check_3:  #161 (line in Coconut source)
                        if not _coconut_match_temp_40:  #161 (line in Coconut source)
                            if TYPE_CHECKING:  #161 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_39, Just)  #161 (line in Coconut source)
                                _coconut_match_temp_41 = _coconut_self_match(Just, _coconut_match_temp_39)  #161 (line in Coconut source)
                            else:  #161 (line in Coconut source)
                                _coconut_match_temp_41 = _coconut_self_match(Just, _coconut_match_temp_39)  #161 (line in Coconut source)
                            _coconut_match_check_3 = True  #161 (line in Coconut source)
                        if _coconut_match_check_3:  #161 (line in Coconut source)
                            _coconut_match_check_3 = False  #161 (line in Coconut source)
                            if not _coconut_match_check_3 and not TYPE_CHECKING:  #161 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_sentinel  #161 (line in Coconut source)
                                if _coconut_match_temp_41:  #161 (line in Coconut source)
                                    _coconut_match_set_name_n = _coconut_match_temp_39  #161 (line in Coconut source)
                                    _coconut_match_check_3 = True  #161 (line in Coconut source)
                                if _coconut_match_check_3:  #161 (line in Coconut source)
                                    if _coconut_match_set_name_n is not _coconut_sentinel:  #161 (line in Coconut source)
                                        n = _coconut_match_set_name_n  #161 (line in Coconut source)

                            if not _coconut_match_check_3:  #161 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_sentinel  #161 (line in Coconut source)
                                if not _coconut_match_temp_41:  #161 (line in Coconut source)
                                    _coconut_match_temp_46 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #161 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_46) is not _coconut.tuple:  #161 (line in Coconut source)
                                        raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #161 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_46) < 1:  #161 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_46),))  #161 (line in Coconut source)
                                    _coconut_match_temp_47 = _coconut.getattr(_coconut_match_temp_39, _coconut_match_temp_46[0], _coconut_sentinel)  #161 (line in Coconut source)
                                    if _coconut_match_temp_47 is not _coconut_sentinel:  #161 (line in Coconut source)
                                        _coconut_match_set_name_n = _coconut_match_temp_47  #161 (line in Coconut source)
                                        _coconut_match_check_3 = True  #161 (line in Coconut source)
                                if _coconut_match_check_3:  #161 (line in Coconut source)
                                    if _coconut_match_set_name_n is not _coconut_sentinel:  #161 (line in Coconut source)
                                        n = _coconut_match_set_name_n  #161 (line in Coconut source)




                if _coconut_match_check_3 and not (n <= 0):  #161 (line in Coconut source)
                    _coconut_match_check_3 = False  #161 (line in Coconut source)
                if _coconut_match_check_3 and (_coconut_match_temp_38):  #161 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _fmt_exponent:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #161 (line in Coconut source)

            if _coconut_match_check_3:  #161 (line in Coconut source)

                    if TYPE_CHECKING:  #161 (line in Coconut source)
                        assert n <= 0  #161 (line in Coconut source)
                    return "0e0"  #161 (line in Coconut source)

        if not _coconut_match_check_3:  #162 (line in Coconut source)
            if not TYPE_CHECKING:  #162 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut_match_args_len == 3) and ("digits" not in _coconut_match_kwargs_store) and ("e" not in _coconut_match_kwargs_store)  #162 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 and (_coconut.isinstance(_coconut_match_args[2], Just)):  #162 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #162 (line in Coconut source)
                _coconut_match_set_name_digits = _coconut_sentinel  #162 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #162 (line in Coconut source)
                if TYPE_CHECKING:  #162 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #162 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_sentinel  #162 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_sentinel  #162 (line in Coconut source)
                    _coconut_match_temp_50 = False  # type: _coconut.bool  #162 (line in Coconut source)
                    digits = _coconut_sentinel  #162 (line in Coconut source)
                    e = _coconut_sentinel  #162 (line in Coconut source)
                    n = _coconut_sentinel  #162 (line in Coconut source)
                if (_coconut_match_args_len == 3) and ("digits" not in _coconut_match_kwargs) and ("e" not in _coconut_match_kwargs):  #162 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("digits")  #162 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #162 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[2]  #162 (line in Coconut source)
                    _coconut_match_set_name_digits = _coconut_match_temp_51  #162 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_52  #162 (line in Coconut source)
                    _coconut_match_temp_53 = Just  #162 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_48, _coconut_match_temp_53)):  #162 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut.getattr(_coconut_match_temp_53, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_53)  #162 (line in Coconut source)
                        if not _coconut_match_kwargs:  #162 (line in Coconut source)
                            _coconut_match_check_3 = True  #162 (line in Coconut source)
                if _coconut_match_check_3:  #162 (line in Coconut source)
                    _coconut_match_check_3 = False  #162 (line in Coconut source)
                    if not _coconut_match_check_3 and not TYPE_CHECKING:  #162 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_sentinel  #162 (line in Coconut source)
                        if _coconut_match_temp_49:  #162 (line in Coconut source)
                            if TYPE_CHECKING:  #162 (line in Coconut source)
                                _coconut_match_temp_54 = _coconut_match_temp_48  #162 (line in Coconut source)
                            else:  #162 (line in Coconut source)
                                _coconut_match_temp_54 = _coconut_tuple_getitem(_coconut_match_temp_48, _coconut_all_fields)  #162 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_54) >= 1:  #162 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_match_temp_54[0]  #162 (line in Coconut source)
                                _coconut_match_temp_55 = (_coconut.len(_coconut_match_temp_54) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_48, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_54) <= _coconut.len(_coconut.getattr(_coconut_match_temp_48, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_48, "_coconut_data_defaults", {}) and _coconut_match_temp_54[i] == _coconut.getattr(_coconut_match_temp_48, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_48, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_48, "__match_args__") else _coconut.len(_coconut_match_temp_54) == 1  #162 (line in Coconut source)
                                if _coconut_match_temp_55:  #162 (line in Coconut source)
                                    _coconut_match_check_3 = True  #162 (line in Coconut source)
                        if _coconut_match_check_3:  #162 (line in Coconut source)
                            if _coconut_match_set_name_n is not _coconut_sentinel:  #162 (line in Coconut source)
                                n = _coconut_match_set_name_n  #162 (line in Coconut source)

                    if not _coconut_match_check_3:  #162 (line in Coconut source)
                        if not _coconut_match_temp_49:  #162 (line in Coconut source)
                            if TYPE_CHECKING:  #162 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_48, Just)  #162 (line in Coconut source)
                                _coconut_match_temp_50 = _coconut_self_match(Just, _coconut_match_temp_48)  #162 (line in Coconut source)
                            else:  #162 (line in Coconut source)
                                _coconut_match_temp_50 = _coconut_self_match(Just, _coconut_match_temp_48)  #162 (line in Coconut source)
                            _coconut_match_check_3 = True  #162 (line in Coconut source)
                        if _coconut_match_check_3:  #162 (line in Coconut source)
                            _coconut_match_check_3 = False  #162 (line in Coconut source)
                            if not _coconut_match_check_3 and not TYPE_CHECKING:  #162 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_sentinel  #162 (line in Coconut source)
                                if _coconut_match_temp_50:  #162 (line in Coconut source)
                                    _coconut_match_set_name_n = _coconut_match_temp_48  #162 (line in Coconut source)
                                    _coconut_match_check_3 = True  #162 (line in Coconut source)
                                if _coconut_match_check_3:  #162 (line in Coconut source)
                                    if _coconut_match_set_name_n is not _coconut_sentinel:  #162 (line in Coconut source)
                                        n = _coconut_match_set_name_n  #162 (line in Coconut source)

                            if not _coconut_match_check_3:  #162 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_sentinel  #162 (line in Coconut source)
                                if not _coconut_match_temp_50:  #162 (line in Coconut source)
                                    _coconut_match_temp_56 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #162 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_56) is not _coconut.tuple:  #162 (line in Coconut source)
                                        raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #162 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_56) < 1:  #162 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_56),))  #162 (line in Coconut source)
                                    _coconut_match_temp_57 = _coconut.getattr(_coconut_match_temp_48, _coconut_match_temp_56[0], _coconut_sentinel)  #162 (line in Coconut source)
                                    if _coconut_match_temp_57 is not _coconut_sentinel:  #162 (line in Coconut source)
                                        _coconut_match_set_name_n = _coconut_match_temp_57  #162 (line in Coconut source)
                                        _coconut_match_check_3 = True  #162 (line in Coconut source)
                                if _coconut_match_check_3:  #162 (line in Coconut source)
                                    if _coconut_match_set_name_n is not _coconut_sentinel:  #162 (line in Coconut source)
                                        n = _coconut_match_set_name_n  #162 (line in Coconut source)




                if _coconut_match_check_3:  #162 (line in Coconut source)
                    if _coconut_match_set_name_digits is not _coconut_sentinel:  #162 (line in Coconut source)
                        digits = _coconut_match_set_name_digits  #162 (line in Coconut source)
                    if _coconut_match_set_name_e is not _coconut_sentinel:  #162 (line in Coconut source)
                        e = _coconut_match_set_name_e  #162 (line in Coconut source)
                if _coconut_match_check_3 and not (n <= 0):  #162 (line in Coconut source)
                    _coconut_match_check_3 = False  #162 (line in Coconut source)

            if _coconut_match_check_3:  #162 (line in Coconut source)

                    if TYPE_CHECKING:  #162 (line in Coconut source)
                        assert n <= 0  #162 (line in Coconut source)
                    ei, rounded = _round_to(10, 1, digits)  #163 (line in Coconut source)
                    return _digit_str(rounded[:-1] if ei > 0 else rounded)[0] + "e" + str(e - 1 + ei)  #164 (line in Coconut source)

        if not _coconut_match_check_3:  #165 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) == 1):  #165 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #165 (line in Coconut source)
                _coconut_match_temp_58 = False  #165 (line in Coconut source)
                if TYPE_CHECKING:  #165 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #165 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_sentinel  #165 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_sentinel  #165 (line in Coconut source)
                    _coconut_match_temp_61 = False  # type: _coconut.bool  #165 (line in Coconut source)
                    n = _coconut_sentinel  #165 (line in Coconut source)
                if _coconut_match_args_len == 3:  #165 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[0]  #165 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[2]  #165 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_62, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_62, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_62) == 1) and (_coconut_match_temp_62[0] == 0):  #165 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut.isinstance(_coconut_match_temp_62, _coconut.str_like_types)  #165 (line in Coconut source)
                        _coconut_match_temp_63 = Just  #165 (line in Coconut source)
                        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_59, _coconut_match_temp_63)):  #165 (line in Coconut source)
                            _coconut_match_temp_60 = _coconut.getattr(_coconut_match_temp_63, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_63, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_63)  #165 (line in Coconut source)
                            if not _coconut_match_kwargs:  #165 (line in Coconut source)
                                _coconut_match_check_3 = True  #165 (line in Coconut source)
                if _coconut_match_check_3:  #165 (line in Coconut source)
                    _coconut_match_check_3 = False  #165 (line in Coconut source)
                    if not _coconut_match_check_3 and not TYPE_CHECKING:  #165 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_sentinel  #165 (line in Coconut source)
                        if _coconut_match_temp_60:  #165 (line in Coconut source)
                            if TYPE_CHECKING:  #165 (line in Coconut source)
                                _coconut_match_temp_64 = _coconut_match_temp_59  #165 (line in Coconut source)
                            else:  #165 (line in Coconut source)
                                _coconut_match_temp_64 = _coconut_tuple_getitem(_coconut_match_temp_59, _coconut_all_fields)  #165 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_64) >= 1:  #165 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_match_temp_64[0]  #165 (line in Coconut source)
                                _coconut_match_temp_65 = (_coconut.len(_coconut_match_temp_64) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_59, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_64) <= _coconut.len(_coconut.getattr(_coconut_match_temp_59, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_59, "_coconut_data_defaults", {}) and _coconut_match_temp_64[i] == _coconut.getattr(_coconut_match_temp_59, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_59, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_59, "__match_args__") else _coconut.len(_coconut_match_temp_64) == 1  #165 (line in Coconut source)
                                if _coconut_match_temp_65:  #165 (line in Coconut source)
                                    _coconut_match_check_3 = True  #165 (line in Coconut source)
                        if _coconut_match_check_3:  #165 (line in Coconut source)
                            if _coconut_match_set_name_n is not _coconut_sentinel:  #165 (line in Coconut source)
                                n = _coconut_match_set_name_n  #165 (line in Coconut source)

                    if not _coconut_match_check_3:  #165 (line in Coconut source)
                        if not _coconut_match_temp_60:  #165 (line in Coconut source)
                            if TYPE_CHECKING:  #165 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_59, Just)  #165 (line in Coconut source)
                                _coconut_match_temp_61 = _coconut_self_match(Just, _coconut_match_temp_59)  #165 (line in Coconut source)
                            else:  #165 (line in Coconut source)
                                _coconut_match_temp_61 = _coconut_self_match(Just, _coconut_match_temp_59)  #165 (line in Coconut source)
                            _coconut_match_check_3 = True  #165 (line in Coconut source)
                        if _coconut_match_check_3:  #165 (line in Coconut source)
                            _coconut_match_check_3 = False  #165 (line in Coconut source)
                            if not _coconut_match_check_3 and not TYPE_CHECKING:  #165 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_sentinel  #165 (line in Coconut source)
                                if _coconut_match_temp_61:  #165 (line in Coconut source)
                                    _coconut_match_set_name_n = _coconut_match_temp_59  #165 (line in Coconut source)
                                    _coconut_match_check_3 = True  #165 (line in Coconut source)
                                if _coconut_match_check_3:  #165 (line in Coconut source)
                                    if _coconut_match_set_name_n is not _coconut_sentinel:  #165 (line in Coconut source)
                                        n = _coconut_match_set_name_n  #165 (line in Coconut source)

                            if not _coconut_match_check_3:  #165 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_sentinel  #165 (line in Coconut source)
                                if not _coconut_match_temp_61:  #165 (line in Coconut source)
                                    _coconut_match_temp_66 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #165 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_66) is not _coconut.tuple:  #165 (line in Coconut source)
                                        raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #165 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_66) < 1:  #165 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_66),))  #165 (line in Coconut source)
                                    _coconut_match_temp_67 = _coconut.getattr(_coconut_match_temp_59, _coconut_match_temp_66[0], _coconut_sentinel)  #165 (line in Coconut source)
                                    if _coconut_match_temp_67 is not _coconut_sentinel:  #165 (line in Coconut source)
                                        _coconut_match_set_name_n = _coconut_match_temp_67  #165 (line in Coconut source)
                                        _coconut_match_check_3 = True  #165 (line in Coconut source)
                                if _coconut_match_check_3:  #165 (line in Coconut source)
                                    if _coconut_match_set_name_n is not _coconut_sentinel:  #165 (line in Coconut source)
                                        n = _coconut_match_set_name_n  #165 (line in Coconut source)




                if _coconut_match_check_3 and (_coconut_match_temp_58):  #165 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _fmt_exponent:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #165 (line in Coconut source)

            if _coconut_match_check_3:  #165 (line in Coconut source)

                    return "0." + "0" * n + "e0"  #165 (line in Coconut source)

        if not _coconut_match_check_3:  #166 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 and (_coconut.isinstance(_coconut_match_args[2], Just)):  #166 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #166 (line in Coconut source)
                _coconut_match_set_name_digits = _coconut_sentinel  #166 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #166 (line in Coconut source)
                if TYPE_CHECKING:  #166 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #166 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_sentinel  #166 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_sentinel  #166 (line in Coconut source)
                    _coconut_match_temp_70 = False  # type: _coconut.bool  #166 (line in Coconut source)
                    digits = _coconut_sentinel  #166 (line in Coconut source)
                    e = _coconut_sentinel  #166 (line in Coconut source)
                    n = _coconut_sentinel  #166 (line in Coconut source)
                if (_coconut_match_args_len == 3) and ("digits" not in _coconut_match_kwargs) and ("e" not in _coconut_match_kwargs):  #166 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("digits")  #166 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #166 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[2]  #166 (line in Coconut source)
                    _coconut_match_set_name_digits = _coconut_match_temp_71  #166 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_72  #166 (line in Coconut source)
                    _coconut_match_temp_73 = Just  #166 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_68, _coconut_match_temp_73)):  #166 (line in Coconut source)
                        _coconut_match_temp_69 = _coconut.getattr(_coconut_match_temp_73, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_73, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_73)  #166 (line in Coconut source)
                        if not _coconut_match_kwargs:  #166 (line in Coconut source)
                            _coconut_match_check_3 = True  #166 (line in Coconut source)
                if _coconut_match_check_3:  #166 (line in Coconut source)
                    _coconut_match_check_3 = False  #166 (line in Coconut source)
                    if not _coconut_match_check_3 and not TYPE_CHECKING:  #166 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_sentinel  #166 (line in Coconut source)
                        if _coconut_match_temp_69:  #166 (line in Coconut source)
                            if TYPE_CHECKING:  #166 (line in Coconut source)
                                _coconut_match_temp_74 = _coconut_match_temp_68  #166 (line in Coconut source)
                            else:  #166 (line in Coconut source)
                                _coconut_match_temp_74 = _coconut_tuple_getitem(_coconut_match_temp_68, _coconut_all_fields)  #166 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_74) >= 1:  #166 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_match_temp_74[0]  #166 (line in Coconut source)
                                _coconut_match_temp_75 = (_coconut.len(_coconut_match_temp_74) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_68, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_74) <= _coconut.len(_coconut.getattr(_coconut_match_temp_68, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_68, "_coconut_data_defaults", {}) and _coconut_match_temp_74[i] == _coconut.getattr(_coconut_match_temp_68, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_68, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_68, "__match_args__") else _coconut.len(_coconut_match_temp_74) == 1  #166 (line in Coconut source)
                                if _coconut_match_temp_75:  #166 (line in Coconut source)
                                    _coconut_match_check_3 = True  #166 (line in Coconut source)
                        if _coconut_match_check_3:  #166 (line in Coconut source)
                            if _coconut_match_set_name_n is not _coconut_sentinel:  #166 (line in Coconut source)
                                n = _coconut_match_set_name_n  #166 (line in Coconut source)

                    if not _coconut_match_check_3:  #166 (line in Coconut source)
                        if not _coconut_match_temp_69:  #166 (line in Coconut source)
                            if TYPE_CHECKING:  #166 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_68, Just)  #166 (line in Coconut source)
                                _coconut_match_temp_70 = _coconut_self_match(Just, _coconut_match_temp_68)  #166 (line in Coconut source)
                            else:  #166 (line in Coconut source)
                                _coconut_match_temp_70 = _coconut_self_match(Just, _coconut_match_temp_68)  #166 (line in Coconut source)
                            _coconut_match_check_3 = True  #166 (line in Coconut source)
                        if _coconut_match_check_3:  #166 (line in Coconut source)
                            _coconut_match_check_3 = False  #166 (line in Coconut source)
                            if not _coconut_match_check_3 and not TYPE_CHECKING:  #166 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_sentinel  #166 (line in Coconut source)
                                if _coconut_match_temp_70:  #166 (line in Coconut source)
                                    _coconut_match_set_name_n = _coconut_match_temp_68  #166 (line in Coconut source)
                                    _coconut_match_check_3 = True  #166 (line in Coconut source)
                                if _coconut_match_check_3:  #166 (line in Coconut source)
                                    if _coconut_match_set_name_n is not _coconut_sentinel:  #166 (line in Coconut source)
                                        n = _coconut_match_set_name_n  #166 (line in Coconut source)

                            if not _coconut_match_check_3:  #166 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_sentinel  #166 (line in Coconut source)
                                if not _coconut_match_temp_70:  #166 (line in Coconut source)
                                    _coconut_match_temp_76 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #166 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_76) is not _coconut.tuple:  #166 (line in Coconut source)
                                        raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #166 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_76) < 1:  #166 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_76),))  #166 (line in Coconut source)
                                    _coconut_match_temp_77 = _coconut.getattr(_coconut_match_temp_68, _coconut_match_temp_76[0], _coconut_sentinel)  #166 (line in Coconut source)
                                    if _coconut_match_temp_77 is not _coconut_sentinel:  #166 (line in Coconut source)
                                        _coconut_match_set_name_n = _coconut_match_temp_77  #166 (line in Coconut source)
                                        _coconut_match_check_3 = True  #166 (line in Coconut source)
                                if _coconut_match_check_3:  #166 (line in Coconut source)
                                    if _coconut_match_set_name_n is not _coconut_sentinel:  #166 (line in Coconut source)
                                        n = _coconut_match_set_name_n  #166 (line in Coconut source)




                if _coconut_match_check_3:  #166 (line in Coconut source)
                    if _coconut_match_set_name_digits is not _coconut_sentinel:  #166 (line in Coconut source)
                        digits = _coconut_match_set_name_digits  #166 (line in Coconut source)
                    if _coconut_match_set_name_e is not _coconut_sentinel:  #166 (line in Coconut source)
                        e = _coconut_match_set_name_e  #166 (line in Coconut source)

            if _coconut_match_check_3:  #166 (line in Coconut source)

                    ei1, rounded1 = _round_to(10, n + 1, digits)  #167 (line in Coconut source)
                    ds1 = _digit_str(rounded1[:-1] if ei1 > 0 else rounded1)  #168 (line in Coconut source)
                    return ds1[0] + "." + ds1[1:] + "e" + str(e - 1 + ei1)  #169 (line in Coconut source)



        if _coconut_match_check_3 is False:  #154 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fmt_exponent:', _coconut_match_args)  #154 (line in Coconut source)




if TYPE_CHECKING:  #172 (line in Coconut source)
    def _fmt_fixed(digits: list[int], e: int, decs: Maybe[int]) -> str:  #172 (line in Coconut source)
        """The fixed notation for 0.digits * 10^e, with decs digits after the point (all of them for Nothing)."""  #172 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #172 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(digits: list[int], e: int, decs: Maybe[int]) -> None:  #172 (line in Coconut source)
        if _coconut.isinstance(decs, Nothing):  #172 (line in Coconut source)
            pass  #172 (line in Coconut source)
        elif _coconut.isinstance(decs, Just):  #172 (line in Coconut source)
            pass  #172 (line in Coconut source)
        else:  #172 (line in Coconut source)
            _coconut.match_must_be_total(decs)  #172 (line in Coconut source)

else:  #172 (line in Coconut source)
    @_coconut_mark_as_match  #172 (line in Coconut source)
    def _fmt_fixed(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #172 (line in Coconut source)
        """The fixed notation for 0.digits * 10^e, with decs digits after the point (all of them for Nothing)."""  #172 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #172 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #172 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #172 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #172 (line in Coconut source)
        if TYPE_CHECKING:  #172 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #172 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #172 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #172 (line in Coconut source)
        if not _coconut_match_check_4:  #175 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #175 (line in Coconut source)
            _coconut_match_set_name_digits = _coconut_sentinel  #175 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_sentinel  #175 (line in Coconut source)
            if TYPE_CHECKING:  #175 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_sentinel  #175 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_sentinel  #175 (line in Coconut source)
                _coconut_match_temp_80 = False  # type: _coconut.bool  #175 (line in Coconut source)
                digits = _coconut_sentinel  #175 (line in Coconut source)
                e = _coconut_sentinel  #175 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("digits" not in _coconut_match_kwargs) and ("e" not in _coconut_match_kwargs):  #175 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("digits")  #175 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #175 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[2]  #175 (line in Coconut source)
                _coconut_match_set_name_digits = _coconut_match_temp_81  #175 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_82  #175 (line in Coconut source)
                _coconut_match_temp_83 = Nothing  #175 (line in Coconut source)
                if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_78, _coconut_match_temp_83)):  #175 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut.getattr(_coconut_match_temp_83, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_83, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_83)  #175 (line in Coconut source)
                    if not _coconut_match_kwargs:  #175 (line in Coconut source)
                        _coconut_match_check_4 = True  #175 (line in Coconut source)
            if _coconut_match_check_4:  #175 (line in Coconut source)
                _coconut_match_check_4 = False  #175 (line in Coconut source)
                if not _coconut_match_check_4 and not TYPE_CHECKING:  #175 (line in Coconut source)
                    if _coconut_match_temp_79:  #175 (line in Coconut source)
                        _coconut_match_temp_84 = (_coconut_tuple_len(_coconut_match_temp_78) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_78, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_78) <= _coconut.len(_coconut.getattr(_coconut_match_temp_78, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_78, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_78, i) == _coconut.getattr(_coconut_match_temp_78, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_78, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_78, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_78) == 0  #175 (line in Coconut source)
                        if _coconut_match_temp_84:  #175 (line in Coconut source)
                            _coconut_match_check_4 = True  #175 (line in Coconut source)

                if not _coconut_match_check_4:  #175 (line in Coconut source)
                    if not _coconut_match_temp_79:  #175 (line in Coconut source)
                        if TYPE_CHECKING:  #175 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_78, Nothing)  #175 (line in Coconut source)
                            _coconut_match_temp_80 = _coconut_self_match(Nothing, _coconut_match_temp_78)  #175 (line in Coconut source)
                        else:  #175 (line in Coconut source)
                            _coconut_match_temp_80 = _coconut_self_match(Nothing, _coconut_match_temp_78)  #175 (line in Coconut source)
                        _coconut_match_check_4 = True  #175 (line in Coconut source)
                    if _coconut_match_check_4:  #175 (line in Coconut source)
                        _coconut_match_check_4 = False  #175 (line in Coconut source)
                        if not _coconut_match_check_4 and not TYPE_CHECKING:  #175 (line in Coconut source)
                            if _coconut_match_temp_80:  #175 (line in Coconut source)
                                _coconut_match_check_4 = True  #175 (line in Coconut source)

                        if not _coconut_match_check_4:  #175 (line in Coconut source)
                            if not _coconut_match_temp_80:  #175 (line in Coconut source)
                                _coconut_match_check_4 = True  #175 (line in Coconut source)




            if _coconut_match_check_4:  #175 (line in Coconut source)
                if _coconut_match_set_name_digits is not _coconut_sentinel:  #175 (line in Coconut source)
                    digits = _coconut_match_set_name_digits  #175 (line in Coconut source)
                if _coconut_match_set_name_e is not _coconut_sentinel:  #175 (line in Coconut source)
                    e = _coconut_match_set_name_e  #175 (line in Coconut source)
            if _coconut_match_check_4 and not (e <= 0):  #175 (line in Coconut source)
                _coconut_match_check_4 = False  #175 (line in Coconut source)

            if _coconut_match_check_4:  #175 (line in Coconut source)

                    if TYPE_CHECKING:  #175 (line in Coconut source)
                        assert e <= 0  #175 (line in Coconut source)
                    return "0." + "0" * -e + _digit_str(digits)  #175 (line in Coconut source)

        if not _coconut_match_check_4:  #176 (line in Coconut source)
            if not TYPE_CHECKING:  #176 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut_match_args_len == 3) and ("digits" not in _coconut_match_kwargs_store) and ("e" not in _coconut_match_kwargs_store)  #176 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 and (_coconut.isinstance(_coconut_match_args[2], Nothing)):  #176 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #176 (line in Coconut source)
                _coconut_match_set_name_digits = _coconut_sentinel  #176 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #176 (line in Coconut source)
                if TYPE_CHECKING:  #176 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #176 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_sentinel  #176 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut_sentinel  #176 (line in Coconut source)
                    _coconut_match_temp_87 = False  # type: _coconut.bool  #176 (line in Coconut source)
                    digits = _coconut_sentinel  #176 (line in Coconut source)
                    e = _coconut_sentinel  #176 (line in Coconut source)
                if (_coconut_match_args_len == 3) and ("digits" not in _coconut_match_kwargs) and ("e" not in _coconut_match_kwargs):  #176 (line in Coconut source)
                    _coconut_match_temp_88 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("digits")  #176 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #176 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_args[2]  #176 (line in Coconut source)
                    _coconut_match_set_name_digits = _coconut_match_temp_88  #176 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_89  #176 (line in Coconut source)
                    _coconut_match_temp_90 = Nothing  #176 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_85, _coconut_match_temp_90)):  #176 (line in Coconut source)
                        _coconut_match_temp_86 = _coconut.getattr(_coconut_match_temp_90, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_90, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_90)  #176 (line in Coconut source)
                        if not _coconut_match_kwargs:  #176 (line in Coconut source)
                            _coconut_match_check_4 = True  #176 (line in Coconut source)
                if _coconut_match_check_4:  #176 (line in Coconut source)
                    _coconut_match_check_4 = False  #176 (line in Coconut source)
                    if not _coconut_match_check_4 and not TYPE_CHECKING:  #176 (line in Coconut source)
                        if _coconut_match_temp_86:  #176 (line in Coconut source)
                            _coconut_match_temp_91 = (_coconut_tuple_len(_coconut_match_temp_85) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_85, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_85) <= _coconut.len(_coconut.getattr(_coconut_match_temp_85, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_85, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_85, i) == _coconut.getattr(_coconut_match_temp_85, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_85, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_85, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_85) == 0  #176 (line in Coconut source)
                            if _coconut_match_temp_91:  #176 (line in Coconut source)
                                _coconut_match_check_4 = True  #176 (line in Coconut source)

                    if not _coconut_match_check_4:  #176 (line in Coconut source)
                        if not _coconut_match_temp_86:  #176 (line in Coconut source)
                            if TYPE_CHECKING:  #176 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_85, Nothing)  #176 (line in Coconut source)
                                _coconut_match_temp_87 = _coconut_self_match(Nothing, _coconut_match_temp_85)  #176 (line in Coconut source)
                            else:  #176 (line in Coconut source)
                                _coconut_match_temp_87 = _coconut_self_match(Nothing, _coconut_match_temp_85)  #176 (line in Coconut source)
                            _coconut_match_check_4 = True  #176 (line in Coconut source)
                        if _coconut_match_check_4:  #176 (line in Coconut source)
                            _coconut_match_check_4 = False  #176 (line in Coconut source)
                            if not _coconut_match_check_4 and not TYPE_CHECKING:  #176 (line in Coconut source)
                                if _coconut_match_temp_87:  #176 (line in Coconut source)
                                    _coconut_match_check_4 = True  #176 (line in Coconut source)

                            if not _coconut_match_check_4:  #176 (line in Coconut source)
                                if not _coconut_match_temp_87:  #176 (line in Coconut source)
                                    _coconut_match_check_4 = True  #176 (line in Coconut source)




                if _coconut_match_check_4:  #176 (line in Coconut source)
                    if _coconut_match_set_name_digits is not _coconut_sentinel:  #176 (line in Coconut source)
                        digits = _coconut_match_set_name_digits  #176 (line in Coconut source)
                    if _coconut_match_set_name_e is not _coconut_sentinel:  #176 (line in Coconut source)
                        e = _coconut_match_set_name_e  #176 (line in Coconut source)

            if _coconut_match_check_4:  #176 (line in Coconut source)

                    ds = _digit_str(digits)  #177 (line in Coconut source)
                    return _mk0(ds[:e].ljust(e, "0")) + "." + _mk0(ds[e:])  #178 (line in Coconut source)

        if not _coconut_match_check_4:  #179 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 and (_coconut.isinstance(_coconut_match_args[2], Just)):  #179 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #179 (line in Coconut source)
                _coconut_match_set_name_digits = _coconut_sentinel  #179 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #179 (line in Coconut source)
                if TYPE_CHECKING:  #179 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #179 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_sentinel  #179 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_sentinel  #179 (line in Coconut source)
                    _coconut_match_temp_94 = False  # type: _coconut.bool  #179 (line in Coconut source)
                    digits = _coconut_sentinel  #179 (line in Coconut source)
                    e = _coconut_sentinel  #179 (line in Coconut source)
                    n = _coconut_sentinel  #179 (line in Coconut source)
                if (_coconut_match_args_len == 3) and ("digits" not in _coconut_match_kwargs) and ("e" not in _coconut_match_kwargs):  #179 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("digits")  #179 (line in Coconut source)
                    _coconut_match_temp_96 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #179 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_args[2]  #179 (line in Coconut source)
                    _coconut_match_set_name_digits = _coconut_match_temp_95  #179 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_96  #179 (line in Coconut source)
                    _coconut_match_temp_97 = Just  #179 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_92, _coconut_match_temp_97)):  #179 (line in Coconut source)
                        _coconut_match_temp_93 = _coconut.getattr(_coconut_match_temp_97, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_97, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_97)  #179 (line in Coconut source)
                        if not _coconut_match_kwargs:  #179 (line in Coconut source)
                            _coconut_match_check_4 = True  #179 (line in Coconut source)
                if _coconut_match_check_4:  #179 (line in Coconut source)
                    _coconut_match_check_4 = False  #179 (line in Coconut source)
                    if not _coconut_match_check_4 and not TYPE_CHECKING:  #179 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_sentinel  #179 (line in Coconut source)
                        if _coconut_match_temp_93:  #179 (line in Coconut source)
                            if TYPE_CHECKING:  #179 (line in Coconut source)
                                _coconut_match_temp_98 = _coconut_match_temp_92  #179 (line in Coconut source)
                            else:  #179 (line in Coconut source)
                                _coconut_match_temp_98 = _coconut_tuple_getitem(_coconut_match_temp_92, _coconut_all_fields)  #179 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_98) >= 1:  #179 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_match_temp_98[0]  #179 (line in Coconut source)
                                _coconut_match_temp_99 = (_coconut.len(_coconut_match_temp_98) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_92, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_98) <= _coconut.len(_coconut.getattr(_coconut_match_temp_92, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_92, "_coconut_data_defaults", {}) and _coconut_match_temp_98[i] == _coconut.getattr(_coconut_match_temp_92, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_92, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_92, "__match_args__") else _coconut.len(_coconut_match_temp_98) == 1  #179 (line in Coconut source)
                                if _coconut_match_temp_99:  #179 (line in Coconut source)
                                    _coconut_match_check_4 = True  #179 (line in Coconut source)
                        if _coconut_match_check_4:  #179 (line in Coconut source)
                            if _coconut_match_set_name_n is not _coconut_sentinel:  #179 (line in Coconut source)
                                n = _coconut_match_set_name_n  #179 (line in Coconut source)

                    if not _coconut_match_check_4:  #179 (line in Coconut source)
                        if not _coconut_match_temp_93:  #179 (line in Coconut source)
                            if TYPE_CHECKING:  #179 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_92, Just)  #179 (line in Coconut source)
                                _coconut_match_temp_94 = _coconut_self_match(Just, _coconut_match_temp_92)  #179 (line in Coconut source)
                            else:  #179 (line in Coconut source)
                                _coconut_match_temp_94 = _coconut_self_match(Just, _coconut_match_temp_92)  #179 (line in Coconut source)
                            _coconut_match_check_4 = True  #179 (line in Coconut source)
                        if _coconut_match_check_4:  #179 (line in Coconut source)
                            _coconut_match_check_4 = False  #179 (line in Coconut source)
                            if not _coconut_match_check_4 and not TYPE_CHECKING:  #179 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_sentinel  #179 (line in Coconut source)
                                if _coconut_match_temp_94:  #179 (line in Coconut source)
                                    _coconut_match_set_name_n = _coconut_match_temp_92  #179 (line in Coconut source)
                                    _coconut_match_check_4 = True  #179 (line in Coconut source)
                                if _coconut_match_check_4:  #179 (line in Coconut source)
                                    if _coconut_match_set_name_n is not _coconut_sentinel:  #179 (line in Coconut source)
                                        n = _coconut_match_set_name_n  #179 (line in Coconut source)

                            if not _coconut_match_check_4:  #179 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_sentinel  #179 (line in Coconut source)
                                if not _coconut_match_temp_94:  #179 (line in Coconut source)
                                    _coconut_match_temp_100 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #179 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_100) is not _coconut.tuple:  #179 (line in Coconut source)
                                        raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #179 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_100) < 1:  #179 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_100),))  #179 (line in Coconut source)
                                    _coconut_match_temp_101 = _coconut.getattr(_coconut_match_temp_92, _coconut_match_temp_100[0], _coconut_sentinel)  #179 (line in Coconut source)
                                    if _coconut_match_temp_101 is not _coconut_sentinel:  #179 (line in Coconut source)
                                        _coconut_match_set_name_n = _coconut_match_temp_101  #179 (line in Coconut source)
                                        _coconut_match_check_4 = True  #179 (line in Coconut source)
                                if _coconut_match_check_4:  #179 (line in Coconut source)
                                    if _coconut_match_set_name_n is not _coconut_sentinel:  #179 (line in Coconut source)
                                        n = _coconut_match_set_name_n  #179 (line in Coconut source)




                if _coconut_match_check_4:  #179 (line in Coconut source)
                    if _coconut_match_set_name_digits is not _coconut_sentinel:  #179 (line in Coconut source)
                        digits = _coconut_match_set_name_digits  #179 (line in Coconut source)
                    if _coconut_match_set_name_e is not _coconut_sentinel:  #179 (line in Coconut source)
                        e = _coconut_match_set_name_e  #179 (line in Coconut source)
                if _coconut_match_check_4 and not (e >= 0):  #179 (line in Coconut source)
                    _coconut_match_check_4 = False  #179 (line in Coconut source)

            if _coconut_match_check_4:  #179 (line in Coconut source)

                    if TYPE_CHECKING:  #179 (line in Coconut source)
                        assert e >= 0  #179 (line in Coconut source)
                    ei, rounded = _round_to(10, max(n, 0) + e, digits)  #180 (line in Coconut source)
                    ds1 = _digit_str(rounded)  #181 (line in Coconut source)
                    return _mk0(ds1[:e + ei]) + ("." + ds1[e + ei:] if ds1[e + ei:] else "")  #182 (line in Coconut source)

        if not _coconut_match_check_4:  #183 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 and (_coconut.isinstance(_coconut_match_args[2], Just)):  #183 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #183 (line in Coconut source)
                _coconut_match_set_name_digits = _coconut_sentinel  #183 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #183 (line in Coconut source)
                if TYPE_CHECKING:  #183 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #183 (line in Coconut source)
                    _coconut_match_temp_102 = _coconut_sentinel  #183 (line in Coconut source)
                    _coconut_match_temp_103 = _coconut_sentinel  #183 (line in Coconut source)
                    _coconut_match_temp_104 = False  # type: _coconut.bool  #183 (line in Coconut source)
                    digits = _coconut_sentinel  #183 (line in Coconut source)
                    e = _coconut_sentinel  #183 (line in Coconut source)
                    n = _coconut_sentinel  #183 (line in Coconut source)
                if (_coconut_match_args_len == 3) and ("digits" not in _coconut_match_kwargs) and ("e" not in _coconut_match_kwargs):  #183 (line in Coconut source)
                    _coconut_match_temp_105 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("digits")  #183 (line in Coconut source)
                    _coconut_match_temp_106 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #183 (line in Coconut source)
                    _coconut_match_temp_102 = _coconut_match_args[2]  #183 (line in Coconut source)
                    _coconut_match_set_name_digits = _coconut_match_temp_105  #183 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_106  #183 (line in Coconut source)
                    _coconut_match_temp_107 = Just  #183 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_102, _coconut_match_temp_107)):  #183 (line in Coconut source)
                        _coconut_match_temp_103 = _coconut.getattr(_coconut_match_temp_107, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_107, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_107)  #183 (line in Coconut source)
                        if not _coconut_match_kwargs:  #183 (line in Coconut source)
                            _coconut_match_check_4 = True  #183 (line in Coconut source)
                if _coconut_match_check_4:  #183 (line in Coconut source)
                    _coconut_match_check_4 = False  #183 (line in Coconut source)
                    if not _coconut_match_check_4 and not TYPE_CHECKING:  #183 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_sentinel  #183 (line in Coconut source)
                        if _coconut_match_temp_103:  #183 (line in Coconut source)
                            if TYPE_CHECKING:  #183 (line in Coconut source)
                                _coconut_match_temp_108 = _coconut_match_temp_102  #183 (line in Coconut source)
                            else:  #183 (line in Coconut source)
                                _coconut_match_temp_108 = _coconut_tuple_getitem(_coconut_match_temp_102, _coconut_all_fields)  #183 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_108) >= 1:  #183 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_match_temp_108[0]  #183 (line in Coconut source)
                                _coconut_match_temp_109 = (_coconut.len(_coconut_match_temp_108) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_102, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_108) <= _coconut.len(_coconut.getattr(_coconut_match_temp_102, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_102, "_coconut_data_defaults", {}) and _coconut_match_temp_108[i] == _coconut.getattr(_coconut_match_temp_102, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_102, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_102, "__match_args__") else _coconut.len(_coconut_match_temp_108) == 1  #183 (line in Coconut source)
                                if _coconut_match_temp_109:  #183 (line in Coconut source)
                                    _coconut_match_check_4 = True  #183 (line in Coconut source)
                        if _coconut_match_check_4:  #183 (line in Coconut source)
                            if _coconut_match_set_name_n is not _coconut_sentinel:  #183 (line in Coconut source)
                                n = _coconut_match_set_name_n  #183 (line in Coconut source)

                    if not _coconut_match_check_4:  #183 (line in Coconut source)
                        if not _coconut_match_temp_103:  #183 (line in Coconut source)
                            if TYPE_CHECKING:  #183 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_102, Just)  #183 (line in Coconut source)
                                _coconut_match_temp_104 = _coconut_self_match(Just, _coconut_match_temp_102)  #183 (line in Coconut source)
                            else:  #183 (line in Coconut source)
                                _coconut_match_temp_104 = _coconut_self_match(Just, _coconut_match_temp_102)  #183 (line in Coconut source)
                            _coconut_match_check_4 = True  #183 (line in Coconut source)
                        if _coconut_match_check_4:  #183 (line in Coconut source)
                            _coconut_match_check_4 = False  #183 (line in Coconut source)
                            if not _coconut_match_check_4 and not TYPE_CHECKING:  #183 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_sentinel  #183 (line in Coconut source)
                                if _coconut_match_temp_104:  #183 (line in Coconut source)
                                    _coconut_match_set_name_n = _coconut_match_temp_102  #183 (line in Coconut source)
                                    _coconut_match_check_4 = True  #183 (line in Coconut source)
                                if _coconut_match_check_4:  #183 (line in Coconut source)
                                    if _coconut_match_set_name_n is not _coconut_sentinel:  #183 (line in Coconut source)
                                        n = _coconut_match_set_name_n  #183 (line in Coconut source)

                            if not _coconut_match_check_4:  #183 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_sentinel  #183 (line in Coconut source)
                                if not _coconut_match_temp_104:  #183 (line in Coconut source)
                                    _coconut_match_temp_110 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #183 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_110) is not _coconut.tuple:  #183 (line in Coconut source)
                                        raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #183 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_110) < 1:  #183 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_110),))  #183 (line in Coconut source)
                                    _coconut_match_temp_111 = _coconut.getattr(_coconut_match_temp_102, _coconut_match_temp_110[0], _coconut_sentinel)  #183 (line in Coconut source)
                                    if _coconut_match_temp_111 is not _coconut_sentinel:  #183 (line in Coconut source)
                                        _coconut_match_set_name_n = _coconut_match_temp_111  #183 (line in Coconut source)
                                        _coconut_match_check_4 = True  #183 (line in Coconut source)
                                if _coconut_match_check_4:  #183 (line in Coconut source)
                                    if _coconut_match_set_name_n is not _coconut_sentinel:  #183 (line in Coconut source)
                                        n = _coconut_match_set_name_n  #183 (line in Coconut source)




                if _coconut_match_check_4:  #183 (line in Coconut source)
                    if _coconut_match_set_name_digits is not _coconut_sentinel:  #183 (line in Coconut source)
                        digits = _coconut_match_set_name_digits  #183 (line in Coconut source)
                    if _coconut_match_set_name_e is not _coconut_sentinel:  #183 (line in Coconut source)
                        e = _coconut_match_set_name_e  #183 (line in Coconut source)

            if _coconut_match_check_4:  #183 (line in Coconut source)

                    ei2, rounded2 = _round_to(10, max(n, 0), [0,] * -e + digits)  #184 (line in Coconut source)
                    ds2 = _digit_str(rounded2 if ei2 > 0 else [0,] + rounded2)  #185 (line in Coconut source)
                    return ds2[0] + ("." + ds2[1:] if ds2[1:] else "")  #186 (line in Coconut source)



        if _coconut_match_check_4 is False:  #172 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fmt_fixed:', _coconut_match_args)  #172 (line in Coconut source)




if TYPE_CHECKING:  #189 (line in Coconut source)
    @_coconut_tco  #189 (line in Coconut source)
    def _format_real_float(fmt: str, decs: Maybe[int], alt: bool, x: float) -> str:  #189 (line in Coconut source)
        """Format x in fmt ("exponent", "fixed", or "generic"), with decs digits after the point, and always a point if alt."""  #189 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #189 (line in Coconut source)
else:  #189 (line in Coconut source)
    @_coconut_tco  #189 (line in Coconut source)
    @_coconut_mark_as_match  #190 (line in Coconut source)
    def _format_real_float(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #189 (line in Coconut source)
        """Format x in fmt ("exponent", "fixed", or "generic"), with decs digits after the point, and always a point if alt."""  #189 (line in Coconut source)
        def _coconut_mock_0(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #189 (line in Coconut source)
            if _coconut_match_first_arg is _coconut_sentinel: _coconut_match_first_arg = _coconut_recursive_func_1._coconut_tco_func.__defaults__[0]  # type: ignore  #189 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #189 (line in Coconut source)
        while True:  #189 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #189 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #189 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #189 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #189 (line in Coconut source)
            if TYPE_CHECKING:  #189 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #189 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #189 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #189 (line in Coconut source)
            if not _coconut_match_check_5:  #192 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #192 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #192 (line in Coconut source)
                if TYPE_CHECKING:  #192 (line in Coconut source)
                    x = _coconut_sentinel  #192 (line in Coconut source)
                if (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #192 (line in Coconut source)
                    _coconut_match_temp_112 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #192 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_112  #192 (line in Coconut source)
                    if not _coconut_match_kwargs:  #192 (line in Coconut source)
                        _coconut_match_check_5 = True  #192 (line in Coconut source)
                if _coconut_match_check_5:  #192 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #192 (line in Coconut source)
                        x = _coconut_match_set_name_x  #192 (line in Coconut source)
                if _coconut_match_check_5 and not (not _math.isfinite(x)):  #192 (line in Coconut source)
                    _coconut_match_check_5 = False  #192 (line in Coconut source)

                if _coconut_match_check_5:  #192 (line in Coconut source)

                        if TYPE_CHECKING:  #192 (line in Coconut source)
                            assert not _math.isfinite(x)  #192 (line in Coconut source)
                        return _coconut_tail_call_of(_show_special)(x)  #192 (line in Coconut source)

            if not _coconut_match_check_5:  #193 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #193 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #193 (line in Coconut source)
                _coconut_match_set_name_decs = _coconut_sentinel  #193 (line in Coconut source)
                _coconut_match_set_name_alt = _coconut_sentinel  #193 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #193 (line in Coconut source)
                if TYPE_CHECKING:  #193 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #193 (line in Coconut source)
                    fmt = _coconut_sentinel  #193 (line in Coconut source)
                    decs = _coconut_sentinel  #193 (line in Coconut source)
                    alt = _coconut_sentinel  #193 (line in Coconut source)
                    x = _coconut_sentinel  #193 (line in Coconut source)
                if (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("decs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("alt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #193 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #193 (line in Coconut source)
                    _coconut_match_temp_114 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("decs")  #193 (line in Coconut source)
                    _coconut_match_temp_115 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("alt")  #193 (line in Coconut source)
                    _coconut_match_temp_116 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #193 (line in Coconut source)
                    if (_is_negative)(_coconut_match_temp_116):  #193 (line in Coconut source)
                        _coconut_match_set_name_fmt = _coconut_match_temp_113  #193 (line in Coconut source)
                        _coconut_match_set_name_decs = _coconut_match_temp_114  #193 (line in Coconut source)
                        _coconut_match_set_name_alt = _coconut_match_temp_115  #193 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_116  #193 (line in Coconut source)
                        if not _coconut_match_kwargs:  #193 (line in Coconut source)
                            _coconut_match_check_5 = True  #193 (line in Coconut source)
                if _coconut_match_check_5:  #193 (line in Coconut source)
                    if _coconut_match_set_name_fmt is not _coconut_sentinel:  #193 (line in Coconut source)
                        fmt = _coconut_match_set_name_fmt  #193 (line in Coconut source)
                    if _coconut_match_set_name_decs is not _coconut_sentinel:  #193 (line in Coconut source)
                        decs = _coconut_match_set_name_decs  #193 (line in Coconut source)
                    if _coconut_match_set_name_alt is not _coconut_sentinel:  #193 (line in Coconut source)
                        alt = _coconut_match_set_name_alt  #193 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #193 (line in Coconut source)
                        x = _coconut_match_set_name_x  #193 (line in Coconut source)

                if _coconut_match_check_5:  #193 (line in Coconut source)

                        return "-" + _format_real_float(fmt, decs, alt, -x)  #193 (line in Coconut source)

            if not _coconut_match_check_5:  #194 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #194 (line in Coconut source)
                _coconut_match_set_name_decs = _coconut_sentinel  #194 (line in Coconut source)
                _coconut_match_set_name_alt = _coconut_sentinel  #194 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #194 (line in Coconut source)
                if TYPE_CHECKING:  #194 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #194 (line in Coconut source)
                    decs = _coconut_sentinel  #194 (line in Coconut source)
                    alt = _coconut_sentinel  #194 (line in Coconut source)
                    x = _coconut_sentinel  #194 (line in Coconut source)
                if (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("decs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("alt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #194 (line in Coconut source)
                    if _coconut_match_args[0] == "generic":  #194 (line in Coconut source)
                        _coconut_match_temp_117 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("decs")  #194 (line in Coconut source)
                        _coconut_match_temp_118 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("alt")  #194 (line in Coconut source)
                        _coconut_match_temp_119 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #194 (line in Coconut source)
                        _coconut_match_set_name_decs = _coconut_match_temp_117  #194 (line in Coconut source)
                        _coconut_match_set_name_alt = _coconut_match_temp_118  #194 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_119  #194 (line in Coconut source)
                        if not _coconut_match_kwargs:  #194 (line in Coconut source)
                            _coconut_match_check_5 = True  #194 (line in Coconut source)
                if _coconut_match_check_5:  #194 (line in Coconut source)
                    if _coconut_match_set_name_decs is not _coconut_sentinel:  #194 (line in Coconut source)
                        decs = _coconut_match_set_name_decs  #194 (line in Coconut source)
                    if _coconut_match_set_name_alt is not _coconut_sentinel:  #194 (line in Coconut source)
                        alt = _coconut_match_set_name_alt  #194 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #194 (line in Coconut source)
                        x = _coconut_match_set_name_x  #194 (line in Coconut source)

                if _coconut_match_check_5:  #194 (line in Coconut source)

                        try:  #194 (line in Coconut source)
                            _coconut_tre_check_0 = _format_real_float is _coconut_recursive_func_1  #194 (line in Coconut source)
                        except _coconut.NameError:  #194 (line in Coconut source)
                            _coconut_tre_check_0 = False  #194 (line in Coconut source)
                        if _coconut_tre_check_0:  #194 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0("exponent" if x < 0.1 or x >= 10**7 else "fixed", decs, alt, x)  #194 (line in Coconut source)
                            continue  #194 (line in Coconut source)
                        else:  #194 (line in Coconut source)
                            return _coconut_tail_call_of(_format_real_float)("exponent" if x < 0.1 or x >= 10**7 else "fixed", decs, alt, x)  #194 (line in Coconut source)


            if not _coconut_match_check_5:  #195 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #195 (line in Coconut source)
                _coconut_match_set_name_decs = _coconut_sentinel  #195 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #195 (line in Coconut source)
                if TYPE_CHECKING:  #195 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #195 (line in Coconut source)
                    decs = _coconut_sentinel  #195 (line in Coconut source)
                    x = _coconut_sentinel  #195 (line in Coconut source)
                if (3 <= _coconut_match_args_len <= 4) and ("decs" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #195 (line in Coconut source)
                    if _coconut_match_args[0] == "exponent":  #195 (line in Coconut source)
                        _coconut_match_temp_120 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("decs")  #195 (line in Coconut source)
                        _coconut_match_temp_121 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #195 (line in Coconut source)
                        _coconut_match_set_name_decs = _coconut_match_temp_120  #195 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_121  #195 (line in Coconut source)
                        if not _coconut_match_kwargs:  #195 (line in Coconut source)
                            _coconut_match_check_5 = True  #195 (line in Coconut source)
                if _coconut_match_check_5:  #195 (line in Coconut source)
                    if _coconut_match_set_name_decs is not _coconut_sentinel:  #195 (line in Coconut source)
                        decs = _coconut_match_set_name_decs  #195 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #195 (line in Coconut source)
                        x = _coconut_match_set_name_x  #195 (line in Coconut source)

                if _coconut_match_check_5:  #195 (line in Coconut source)

                        return _coconut_tail_call_of(_fmt_exponent)(*floatToDigits(10, x), decs)  #195 (line in Coconut source)

            if not _coconut_match_check_5:  #196 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #196 (line in Coconut source)
                _coconut_match_set_name_decs = _coconut_sentinel  #196 (line in Coconut source)
                _coconut_match_set_name_alt = _coconut_sentinel  #196 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #196 (line in Coconut source)
                if TYPE_CHECKING:  #196 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #196 (line in Coconut source)
                    decs = _coconut_sentinel  #196 (line in Coconut source)
                    alt = _coconut_sentinel  #196 (line in Coconut source)
                    x = _coconut_sentinel  #196 (line in Coconut source)
                if (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("decs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("alt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #196 (line in Coconut source)
                    _coconut_match_temp_122 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("decs")  #196 (line in Coconut source)
                    _coconut_match_temp_123 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("alt")  #196 (line in Coconut source)
                    _coconut_match_temp_124 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #196 (line in Coconut source)
                    _coconut_match_set_name_decs = _coconut_match_temp_122  #196 (line in Coconut source)
                    _coconut_match_set_name_alt = _coconut_match_temp_123  #196 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_124  #196 (line in Coconut source)
                    if not _coconut_match_kwargs:  #196 (line in Coconut source)
                        _coconut_match_check_5 = True  #196 (line in Coconut source)
                if _coconut_match_check_5:  #196 (line in Coconut source)
                    if _coconut_match_set_name_decs is not _coconut_sentinel:  #196 (line in Coconut source)
                        decs = _coconut_match_set_name_decs  #196 (line in Coconut source)
                    if _coconut_match_set_name_alt is not _coconut_sentinel:  #196 (line in Coconut source)
                        alt = _coconut_match_set_name_alt  #196 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #196 (line in Coconut source)
                        x = _coconut_match_set_name_x  #196 (line in Coconut source)

                if _coconut_match_check_5:  #196 (line in Coconut source)

                        fixed = _fmt_fixed(*floatToDigits(10, x), decs)  #197 (line in Coconut source)
                        return fixed + "." if alt and "." not in fixed else fixed  #198 (line in Coconut source)



            if _coconut_match_check_5 is False:  #189 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _format_real_float:', _coconut_match_args)  #189 (line in Coconut source)
            return None  #189 (line in Coconut source)

    _coconut_recursive_func_1 = _format_real_float  #189 (line in Coconut source)



def showEFloat(decs: Maybe[int], x: float) -> ShowS:  #201 (line in Coconut source)
    """
    showEFloat :: RealFloat a => Maybe Int -> a -> ShowS
    -- scientific notation with decs digits after the decimal point (all
    --  needed digits for Nothing); e.g. showEFloat(Just(2), 1234.5)("")
    --  == "1.23e3"
    """  #207 (line in Coconut source)
    return lambda s: _format_real_float("exponent", decs, False, float(x)) + s  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showEFloat)  #201 (line in Coconut source)


def showFFloat(decs: Maybe[int], x: float) -> ShowS:  #211 (line in Coconut source)
    """
    showFFloat :: RealFloat a => Maybe Int -> a -> ShowS
    -- fixed notation with decs digits after the decimal point (all needed
    --  digits for Nothing); e.g. showFFloat(Just(2), 3.14159)("") == "3.14"
    """  #216 (line in Coconut source)
    return lambda s: _format_real_float("fixed", decs, False, float(x)) + s  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showFFloat)  #211 (line in Coconut source)


def showGFloat(decs: Maybe[int], x: float) -> ShowS:  #220 (line in Coconut source)
    """
    showGFloat :: RealFloat a => Maybe Int -> a -> ShowS
    -- fixed notation for 0.1 <= |x| < 10^7, and scientific otherwise
    """  #224 (line in Coconut source)
    return lambda s: _format_real_float("generic", decs, False, float(x)) + s  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showGFloat)  #220 (line in Coconut source)


def showFFloatAlt(decs: Maybe[int], x: float) -> ShowS:  #228 (line in Coconut source)
    """
    showFFloatAlt :: RealFloat a => Maybe Int -> a -> ShowS
    -- like showFFloat, but always includes a decimal point
    """  #232 (line in Coconut source)
    return lambda s: _format_real_float("fixed", decs, True, float(x)) + s  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showFFloatAlt)  #228 (line in Coconut source)


def showGFloatAlt(decs: Maybe[int], x: float) -> ShowS:  #236 (line in Coconut source)
    """
    showGFloatAlt :: RealFloat a => Maybe Int -> a -> ShowS
    -- like showGFloat, but always includes a decimal point
    """  #240 (line in Coconut source)
    return lambda s: _format_real_float("generic", decs, True, float(x)) + s  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showGFloatAlt)  #236 (line in Coconut source)


def showFloat(x: float) -> ShowS:  #244 (line in Coconut source)
    """
    showFloat :: RealFloat a => a -> ShowS
    -- the same format as show (but without parentheses for negatives)
    """  #248 (line in Coconut source)
    return lambda s: _showFloat_str(float(x)) + s  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showFloat)  #244 (line in Coconut source)


def showHFloat(x: float) -> ShowS:  #252 (line in Coconut source)
    """
    showHFloat :: RealFloat a => a -> ShowS
    -- hexadecimal floating point (e.g. showHFloat(-0.5)("") == "-0x1p-1")
    """  #256 (line in Coconut source)
    return lambda s: _hfloat(float(x)) + s  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showHFloat)  #252 (line in Coconut source)


if TYPE_CHECKING:  #260 (line in Coconut source)
    @_coconut_tco  #260 (line in Coconut source)
    def _hfloat(x: float) -> str:  #260 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #260 (line in Coconut source)
else:  #260 (line in Coconut source)
    @_coconut_tco  #260 (line in Coconut source)
    @_coconut_mark_as_match  #261 (line in Coconut source)
    def _hfloat(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #260 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #260 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #260 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #260 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #260 (line in Coconut source)
        if TYPE_CHECKING:  #260 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #260 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #260 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #260 (line in Coconut source)
        if not _coconut_match_check_6:  #262 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #262 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #262 (line in Coconut source)
            if TYPE_CHECKING:  #262 (line in Coconut source)
                x = _coconut_sentinel  #262 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #262 (line in Coconut source)
                _coconut_match_temp_125 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #262 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_125  #262 (line in Coconut source)
                if not _coconut_match_kwargs:  #262 (line in Coconut source)
                    _coconut_match_check_6 = True  #262 (line in Coconut source)
            if _coconut_match_check_6:  #262 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #262 (line in Coconut source)
                    x = _coconut_match_set_name_x  #262 (line in Coconut source)
            if _coconut_match_check_6 and not (not _math.isfinite(x)):  #262 (line in Coconut source)
                _coconut_match_check_6 = False  #262 (line in Coconut source)

            if _coconut_match_check_6:  #262 (line in Coconut source)

                    if TYPE_CHECKING:  #262 (line in Coconut source)
                        assert not _math.isfinite(x)  #262 (line in Coconut source)
                    return _coconut_tail_call_of(_show_special)(x)  #262 (line in Coconut source)

        if not _coconut_match_check_6:  #263 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #263 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #263 (line in Coconut source)
            if TYPE_CHECKING:  #263 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #263 (line in Coconut source)
                x = _coconut_sentinel  #263 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #263 (line in Coconut source)
                _coconut_match_temp_126 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #263 (line in Coconut source)
                if (_is_negative)(_coconut_match_temp_126):  #263 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_126  #263 (line in Coconut source)
                    if not _coconut_match_kwargs:  #263 (line in Coconut source)
                        _coconut_match_check_6 = True  #263 (line in Coconut source)
            if _coconut_match_check_6:  #263 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #263 (line in Coconut source)
                    x = _coconut_match_set_name_x  #263 (line in Coconut source)

            if _coconut_match_check_6:  #263 (line in Coconut source)

                    return "-" + _hfloat(-x)  #263 (line in Coconut source)

        if not _coconut_match_check_6:  #264 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #264 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #264 (line in Coconut source)
            if TYPE_CHECKING:  #264 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #264 (line in Coconut source)
                x = _coconut_sentinel  #264 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #264 (line in Coconut source)
                _coconut_match_temp_127 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #264 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_127  #264 (line in Coconut source)
                if not _coconut_match_kwargs:  #264 (line in Coconut source)
                    _coconut_match_check_6 = True  #264 (line in Coconut source)
            if _coconut_match_check_6:  #264 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #264 (line in Coconut source)
                    x = _coconut_match_set_name_x  #264 (line in Coconut source)
            if _coconut_match_check_6 and not (x == 0):  #264 (line in Coconut source)
                _coconut_match_check_6 = False  #264 (line in Coconut source)

            if _coconut_match_check_6:  #264 (line in Coconut source)

                    if TYPE_CHECKING:  #264 (line in Coconut source)
                        assert x == 0  #264 (line in Coconut source)
                    return "0x0p+0"  #264 (line in Coconut source)

        if not _coconut_match_check_6:  #265 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #265 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #265 (line in Coconut source)
            if TYPE_CHECKING:  #265 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #265 (line in Coconut source)
                x = _coconut_sentinel  #265 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #265 (line in Coconut source)
                _coconut_match_temp_128 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #265 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_128  #265 (line in Coconut source)
                if not _coconut_match_kwargs:  #265 (line in Coconut source)
                    _coconut_match_check_6 = True  #265 (line in Coconut source)
            if _coconut_match_check_6:  #265 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #265 (line in Coconut source)
                    x = _coconut_match_set_name_x  #265 (line in Coconut source)

            if _coconut_match_check_6:  #265 (line in Coconut source)

                    mant, exp = x.hex()[2:].split("p")  # e.g. "1.8000000000000p+1"  #266 (line in Coconut source)
                    lead, _, frac = mant.partition(".")  #267 (line in Coconut source)
                    frac_stripped = frac.rstrip("0")  #268 (line in Coconut source)
                    return "0x" + lead + ("." + frac_stripped if frac_stripped else "") + "p" + str(int(exp))  #269 (line in Coconut source)



        if _coconut_match_check_6 is False:  #260 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _hfloat:', _coconut_match_args)  #260 (line in Coconut source)




def fromRat(x: _Fraction) -> float:  #272 (line in Coconut source)
    """
    fromRat :: RealFloat a => Rational -> a
    """  #275 (line in Coconut source)
    return float(x)  #276 (line in Coconut source)


# Reading numbers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRat)  #272 (line in Coconut source)


def readInt(base: int, is_digit: _coconut.typing.Callable[[str], bool], digit_value: _coconut.typing.Callable[[str], int], s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[int, str])]:  #282 (line in Coconut source)
    """
    readInt :: Num a => a -> (Char -> Bool) -> (Char -> Int) -> ReadS a
    """  #285 (line in Coconut source)
    n = next((i for i, c in enumerate(s) if not is_digit(c)), len(s))  #286 (line in Coconut source)
    if n == 0:  #287 (line in Coconut source)
        return []  #288 (line in Coconut source)
    return [((_coconut_complex_partial(reduce, {0: lambda acc, c: acc * base + digit_value(c), 2: 0}, 3, ()))(s[:n]), s[n:]),]  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readInt)  #282 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def readDec(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[int, str])]:  #292 (line in Coconut source)
    """
    readDec :: (Eq a, Num a) => ReadS a
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(readInt)(10, isDigit, digitToInt, s)  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readDec)  #292 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def readOct(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[int, str])]:  #299 (line in Coconut source)
    """
    readOct :: (Eq a, Num a) => ReadS a
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(readInt)(8, isOctDigit, digitToInt, s)  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readOct)  #299 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def readHex(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[int, str])]:  #306 (line in Coconut source)
    """
    readHex :: (Eq a, Num a) => ReadS a
    -- e.g. readHex("ff rest") == [(255, " rest")]
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(readInt)(16, isHexDigit, digitToInt, s)  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readHex)  #306 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def readBin(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[int, str])]:  #314 (line in Coconut source)
    """
    readBin :: (Eq a, Num a) => ReadS a
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of(readInt)(2, lambda c: c in "01", digitToInt, s)  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readBin)  #314 (line in Coconut source)


def readSigned(read_pos: _coconut.typing.Callable[[str], _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]]) -> _coconut.typing.Callable[[str], _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]]:  #321 (line in Coconut source)
    """
    readSigned :: Real a => ReadS a -> ReadS a
    """  #324 (line in Coconut source)

    @_coconut_tco  #326 (line in Coconut source)
    def go(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #326 (line in Coconut source)
        stripped = s.lstrip()  #327 (line in Coconut source)
        if stripped.startswith("-"):  #328 (line in Coconut source)
            return [(-x, t) for x, t in read_pos(stripped[1:].lstrip())]  #329 (line in Coconut source)
        return _coconut_tail_call_of(read_pos)(stripped)  #330 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, {"str": lambda: str, "_coconut": lambda: _coconut, "T": lambda: T})  #326 (line in Coconut source)


    return go  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readSigned)  #321 (line in Coconut source)


def readFloat(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[float, str])]:  #335 (line in Coconut source)
    """
    readFloat :: RealFrac a => ReadS a
    -- reads an unsigned decimal number (or NaN/Infinity) as a float
    """  #339 (line in Coconut source)
    return [(float(x), t) for x, t in readsPrec(11, s) if (isinstance)(x, (int, float)) and not (isinstance)(x, bool) and x >= 0]  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFloat)  #335 (line in Coconut source)


__all__ = ["showSigned", "showIntAtBase", "showInt", "showHex", "showOct", "showBin", "floatToDigits", "showEFloat", "showFFloat", "showGFloat", "showFFloatAlt", "showGFloatAlt", "showFloat", "showHFloat", "fromRat", "readInt", "readDec", "readOct", "readHex", "readBin", "readSigned", "readFloat", "lexDigits"]  #343 (line in Coconut source)
