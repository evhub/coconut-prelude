#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x46ac3b87

# Compiled with Coconut version 3.4.0-post_dev75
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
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
    if x < 0 and d > 6:  #28 (line in Coconut source)
        return (lambda s: "(-" + show_pos(-x)(")" + s))  #28 (line in Coconut source)
    if x < 0:  #29 (line in Coconut source)
        return (lambda s: "-" + show_pos(-x)(s))  #29 (line in Coconut source)
    return _coconut_tail_call_of(show_pos)(x)  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showSigned)  #21 (line in Coconut source)


if TYPE_CHECKING:  #34 (line in Coconut source)
    def showIntAtBase(base: int, to_chr: _coconut.typing.Callable[[int], str], n: int) -> ShowS:  #34 (line in Coconut source)
        """
    showIntAtBase :: Integral a => a -> (Int -> Char) -> a -> ShowS
    """  #34 (line in Coconut source)

        if base <= 1:  #39 (line in Coconut source)
            raise ValueError(  #40 (line in Coconut source)
                "Numeric.showIntAtBase: applied to unsupported base " + str(base))  #41 (line in Coconut source)
        if n < 0:  #43 (line in Coconut source)
            raise ValueError("Numeric.showIntAtBase: applied to negative number " + str(n))  #44 (line in Coconut source)
        return lambda s: "".join(map(to_chr, _int_digits(base, n))) + s  #45 (line in Coconut source)


else:  #34 (line in Coconut source)
    @_coconut_match_params('0 base, to_chr, n', {"base": 'int', "to_chr": '_coconut.typing.Callable[[int], str]', "n": 'int', "return": 'ShowS'})  #34 (line in Coconut source)
    def showIntAtBase(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #34 (line in Coconut source)
        """
    showIntAtBase :: Integral a => a -> (Int -> Char) -> a -> ShowS
    """  #34 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #34 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #34 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #34 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #34 (line in Coconut source)
        if not _coconut_match_check_0:  #39 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("base" not in _coconut_match_kwargs):  #39 (line in Coconut source)
                _coconut_match_set_name_base = _coconut_match_args[0]  #39 (line in Coconut source)
                if not _coconut_match_kwargs:  #39 (line in Coconut source)
                    _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                base = _coconut_match_set_name_base  #39 (line in Coconut source)
                if base <= 1:  #39 (line in Coconut source)

                    raise ValueError(  #40 (line in Coconut source)
                        "Numeric.showIntAtBase: applied to unsupported base " + str(base))  #41 (line in Coconut source)
                else:  #39 (line in Coconut source)
                    _coconut_match_check_0 = False  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #43 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #43 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("n" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("n")  #43 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_0  #43 (line in Coconut source)
                if not _coconut_match_kwargs:  #43 (line in Coconut source)
                    _coconut_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)
                n = _coconut_match_set_name_n  #43 (line in Coconut source)
                if n < 0:  #43 (line in Coconut source)

                    raise ValueError("Numeric.showIntAtBase: applied to negative number " + str(n))  #44 (line in Coconut source)
                else:  #43 (line in Coconut source)
                    _coconut_match_check_0 = False  #43 (line in Coconut source)

        if not _coconut_match_check_0:  #45 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #45 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("base" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("to_chr" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("n" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("base")  #45 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("to_chr")  #45 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("n")  #45 (line in Coconut source)
                _coconut_match_set_name_base = _coconut_match_temp_1  #45 (line in Coconut source)
                _coconut_match_set_name_to_chr = _coconut_match_temp_2  #45 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_3  #45 (line in Coconut source)
                if not _coconut_match_kwargs:  #45 (line in Coconut source)
                    _coconut_match_check_0 = True  #45 (line in Coconut source)
            if _coconut_match_check_0:  #45 (line in Coconut source)
                base = _coconut_match_set_name_base  #45 (line in Coconut source)
                to_chr = _coconut_match_set_name_to_chr  #45 (line in Coconut source)
                n = _coconut_match_set_name_n  #45 (line in Coconut source)

                return lambda s: "".join(map(to_chr, _int_digits(base, n))) + s  #45 (line in Coconut source)



        if _coconut_match_check_0 is False:  #34 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def showIntAtBase', _coconut_match_args, _coconut_match_kwargs)  #34 (line in Coconut source)




def _int_digits(base: int, n: int) -> list[int]:  #48 (line in Coconut source)
    return [n,] if n < base else _int_digits(base, n // base) + [n % base,]  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_int_digits)  #48 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def showInt(n: int) -> ShowS:  #52 (line in Coconut source)
    """
    showInt :: Integral a => a -> ShowS
    -- for non-negative numbers
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(showIntAtBase)(10, intToDigit, n)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showInt)  #52 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def showHex(n: int) -> ShowS:  #60 (line in Coconut source)
    """
    showHex :: Integral a => a -> ShowS
    -- e.g. showHex(255)("") == "ff"
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(showIntAtBase)(16, intToDigit, n)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showHex)  #60 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def showOct(n: int) -> ShowS:  #68 (line in Coconut source)
    """
    showOct :: Integral a => a -> ShowS
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(showIntAtBase)(8, intToDigit, n)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showOct)  #68 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def showBin(n: int) -> ShowS:  #75 (line in Coconut source)
    """
    showBin :: Integral a => a -> ShowS
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(showIntAtBase)(2, intToDigit, n)  #79 (line in Coconut source)


# Showing floats:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showBin)  #75 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def floatToDigits(base: int, x: _coconut.typing.Union[float, _Fraction, int]) -> (_coconut.typing.Tuple[list[int], int]):  #85 (line in Coconut source)
    """
    floatToDigits :: RealFloat a => Integer -> a -> ([Int], Int)
    -- floatToDigits(base, x) for x >= 0 is (digits, e) such that
    --  x == 0.d1d2...dn * base**e, with the shortest digits that uniquely
    --  identify x (for base 10; other bases give the exact expansion)
    """  #91 (line in Coconut source)
    if x == 0:  #92 (line in Coconut source)
        return ([0,], 0)  #93 (line in Coconut source)
    if base == 10 and (isinstance)(x, float):  #94 (line in Coconut source)
        dec = _Decimal(repr(x)).normalize().as_tuple()  #95 (line in Coconut source)
        digits = list(dec.digits)  #96 (line in Coconut source)
        return (digits, len(digits) + T.cast(int, dec.exponent))  #97 (line in Coconut source)
    return _coconut_tail_call_of(_exact_digits)(base, _Fraction(x))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(floatToDigits)  #85 (line in Coconut source)


def _exact_digits(base: int, x: _Fraction) -> (_coconut.typing.Tuple[list[int], int]):  #101 (line in Coconut source)
    e = _base_exponent(base, x, 0)  #102 (line in Coconut source)
    scaled = x / _Fraction(base)**e  # in [1/base, 1)  #103 (line in Coconut source)
    return (_frac_digits(base, scaled, 64), e)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exact_digits)  #101 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def _base_exponent(base: int, x: _Fraction, e: int) -> int:  #107 (line in Coconut source)
    while True:  #107 (line in Coconut source)
        if x >= _Fraction(base)**e:  #109 (line in Coconut source)
            try:  #109 (line in Coconut source)
                _coconut_tre_check_0 = _base_exponent is _coconut_recursive_func_0  #109 (line in Coconut source)
            except _coconut.NameError:  #109 (line in Coconut source)
                _coconut_tre_check_0 = False  #109 (line in Coconut source)
            if _coconut_tre_check_0:  #109 (line in Coconut source)
                (base, x, e,) = (base, x, e + 1,)  #109 (line in Coconut source)
                continue  #109 (line in Coconut source)
            else:  #109 (line in Coconut source)
                return _coconut_tail_call_of(_base_exponent)(base, x, e + 1)  #109 (line in Coconut source)
        if x < _Fraction(base)**(e - 1):  #110 (line in Coconut source)
            try:  #110 (line in Coconut source)
                _coconut_tre_check_0 = _base_exponent is _coconut_recursive_func_0  #110 (line in Coconut source)
            except _coconut.NameError:  #110 (line in Coconut source)
                _coconut_tre_check_0 = False  #110 (line in Coconut source)
            if _coconut_tre_check_0:  #110 (line in Coconut source)
                (base, x, e,) = (base, x, e - 1,)  #110 (line in Coconut source)
                continue  #110 (line in Coconut source)
            else:  #110 (line in Coconut source)
                return _coconut_tail_call_of(_base_exponent)(base, x, e - 1)  #110 (line in Coconut source)
        return e  #110 (line in Coconut source)
        return None  #107 (line in Coconut source)


_coconut_recursive_func_0 = _base_exponent  #107 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_base_exponent)  #107 (line in Coconut source)


def _frac_digits(base: int, x: _Fraction, limit: int) -> list[int]:  #115 (line in Coconut source)
    return ([]  #116 (line in Coconut source)
        if x == 0 or limit == 0  #118 (line in Coconut source)
        else [int(x * base),] + _frac_digits(base, x * base - int(x * base), limit - 1))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_frac_digits)  #115 (line in Coconut source)


if TYPE_CHECKING:  #123 (line in Coconut source)
    def _round_digits(base: int, n: int, even_prev: bool, ds: list[int]) -> (_coconut.typing.Tuple[int, list[int]]):  #123 (line in Coconut source)
        """GHC's roundTo's f: round ds to n digits (after an even digit if even_prev), returning (carry, digits)."""  #123 (line in Coconut source)

        if _coconut.isinstance(ds, _coconut.abc.Sequence) and _coconut.len(ds) == 0:  #126 (line in Coconut source)
            return (0, [0,] * n)  #126 (line in Coconut source)
        # round half to even
        _coconut_case_item_0 = ds  #128 (line in Coconut source)
        if n == 0 and _coconut.bool():  #128 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #128 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 1  #128 (line in Coconut source)
            _coconut_case_x_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #128 (line in Coconut source)
            _coconut_case_rest_0 = _coconut.list(_coconut_case_item_0)[1:]  #132 (line in Coconut source)
            if _coconut_case_x_0 == base // 2 and even_prev and all((r == 0 for r in _coconut_case_rest_0)):  #132 (line in Coconut source)
                return (0, [])  #132 (line in Coconut source)
        _coconut_case_item_1 = ds  #134 (line in Coconut source)
        if n == 0 and _coconut.bool():  #134 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #134 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) >= 1  #134 (line in Coconut source)
            _coconut_case_x_1 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #134 (line in Coconut source)
            return (1 if _coconut_case_x_1 >= base // 2 else 0, [])  #134 (line in Coconut source)
        if _coconut.isinstance(ds, _coconut.abc.Sequence) and _coconut.len(ds) >= 1:  #135 (line in Coconut source)
            i = ds[0]  # pyright: ignore[reportGeneralTypeIssues]  #135 (line in Coconut source)
            _coconut_case_rest_1 = _coconut.list(ds)[1:]  #135 (line in Coconut source)
            c, rest_digits = _round_digits(base, n - 1, i % 2 == 0, _coconut_case_rest_1)  #136 (line in Coconut source)
            return (1, [0,] + rest_digits) if c + i == base else (0, [c + i,] + rest_digits)  #137 (line in Coconut source)


        raise _coconut.NotImplementedError  #123 (line in Coconut source)
else:  #123 (line in Coconut source)
    @_coconut_match_params('4 base, n, even_prev, ds', {"base": 'int', "n": 'int', "even_prev": 'bool', "ds": 'list[int]', "return": '(_coconut.typing.Tuple[int, list[int]])'})  #123 (line in Coconut source)
    def _round_digits(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #123 (line in Coconut source)
        """GHC's roundTo's f: round ds to n digits (after an even digit if even_prev), returning (carry, digits)."""  #123 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #123 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #123 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #123 (line in Coconut source)
        if not _coconut_match_check_1:  #126 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("n" not in _coconut_match_kwargs):  #126 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[1]  #126 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[3]  #126 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 0):  #126 (line in Coconut source)
                    if not _coconut_match_kwargs:  #126 (line in Coconut source)
                        _coconut_match_check_1 = True  #126 (line in Coconut source)
            if _coconut_match_check_1:  #126 (line in Coconut source)
                n = _coconut_match_set_name_n  #126 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #126 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, n, _, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #126 (line in Coconut source)

                return (0, [0,] * n)  #126 (line in Coconut source)


        if not _coconut_match_check_1:  #128 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("base" not in _coconut_match_kwargs) and ("even_prev" not in _coconut_match_kwargs):  #128 (line in Coconut source)
                if _coconut_match_args[1] == 0:  #128 (line in Coconut source)
                    _coconut_match_set_name_base = _coconut_match_args[0]  #128 (line in Coconut source)
                    _coconut_match_set_name_even_prev = _coconut_match_args[2]  #128 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[3]  #128 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) >= 1):  #128 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #128 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut.list(_coconut_match_temp_5)[1:]  #128 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_6  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_1 = True  #128 (line in Coconut source)
            if _coconut_match_check_1:  #128 (line in Coconut source)
                base = _coconut_match_set_name_base  #128 (line in Coconut source)
                even_prev = _coconut_match_set_name_even_prev  #128 (line in Coconut source)
                x = _coconut_match_set_name_x  #128 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #128 (line in Coconut source)
                if x == base // 2 and even_prev and all((r == 0 for r in rest)):  #132 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #128 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(base, 0, even_prev, [x] + rest if x == base // 2 and even_prev and all(r == 0 for r in rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #128 (line in Coconut source)

                    return (0, [])  #128 (line in Coconut source)
                else:  #132 (line in Coconut source)
                    _coconut_match_check_1 = False  #128 (line in Coconut source)

        if not _coconut_match_check_1:  #134 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("base" not in _coconut_match_kwargs):  #134 (line in Coconut source)
                if _coconut_match_args[1] == 0:  #134 (line in Coconut source)
                    _coconut_match_set_name_base = _coconut_match_args[0]  #134 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[3]  #134 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) >= 1):  #134 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7[0]  #134 (line in Coconut source)
                        if not _coconut_match_kwargs:  #134 (line in Coconut source)
                            _coconut_match_check_1 = True  #134 (line in Coconut source)
            if _coconut_match_check_1:  #134 (line in Coconut source)
                base = _coconut_match_set_name_base  #134 (line in Coconut source)
                x = _coconut_match_set_name_x  #134 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #134 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(base, 0, _, [x] + _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #134 (line in Coconut source)

                return (1 if x >= base // 2 else 0, [])  #134 (line in Coconut source)

        if not _coconut_match_check_1:  #135 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("base" not in _coconut_match_kwargs) and ("n" not in _coconut_match_kwargs):  #135 (line in Coconut source)
                _coconut_match_set_name_base = _coconut_match_args[0]  #135 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[1]  #135 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[3]  #135 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) >= 1):  #135 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_8[0]  #135 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut.list(_coconut_match_temp_8)[1:]  #135 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_9  #135 (line in Coconut source)
                    if not _coconut_match_kwargs:  #135 (line in Coconut source)
                        _coconut_match_check_1 = True  #135 (line in Coconut source)
            if _coconut_match_check_1:  #135 (line in Coconut source)
                base = _coconut_match_set_name_base  #135 (line in Coconut source)
                n = _coconut_match_set_name_n  #135 (line in Coconut source)
                i = _coconut_match_set_name_i  #135 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #135 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #135 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(base, n, _, [i] + rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #135 (line in Coconut source)

                c, rest_digits = _round_digits(base, n - 1, i % 2 == 0, rest)  #136 (line in Coconut source)
                return (1, [0,] + rest_digits) if c + i == base else (0, [c + i,] + rest_digits)  #137 (line in Coconut source)



        if _coconut_match_check_1 is False:  #123 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _round_digits', _coconut_match_args, _coconut_match_kwargs)  #123 (line in Coconut source)




def _round_to(base: int, d: int, digits: list[int]) -> (_coconut.typing.Tuple[int, list[int]]):  #140 (line in Coconut source)
    """GHC's roundTo: round digits to d digits, returning (carry, digits)."""  #141 (line in Coconut source)
    _coconut_where_carry_0, _coconut_where_rounded_0 = _round_digits(base, d, True, digits)  #143 (line in Coconut source)


    return (_coconut_where_carry_0, [1,] + _coconut_where_rounded_0 if _coconut_where_carry_0 == 1 else _coconut_where_rounded_0)  #142 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_round_to)  #140 (line in Coconut source)


def _digit_str(ds: _coconut.typing.Iterable[int]) -> str:  #146 (line in Coconut source)
    return "".join(map(intToDigit, ds))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_digit_str)  #146 (line in Coconut source)


def _mk0(s: str) -> str:  #149 (line in Coconut source)
    return s or "0"  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mk0)  #149 (line in Coconut source)


def _is_negative(x: float) -> bool:  #152 (line in Coconut source)
    """Whether x is negative, including -0.0."""  #153 (line in Coconut source)
    return _math.copysign(1.0, x) < 0  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_negative)  #152 (line in Coconut source)


if TYPE_CHECKING:  #157 (line in Coconut source)
    def _show_special(x: float) -> str:  #157 (line in Coconut source)
        """How Haskell shows a NaN or an infinity."""  #157 (line in Coconut source)

        if x != x:  #160 (line in Coconut source)
            return "NaN"  #160 (line in Coconut source)
        if x > 0:  #161 (line in Coconut source)
            return "Infinity"  #161 (line in Coconut source)
        return "-Infinity"  #162 (line in Coconut source)


else:  #157 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'float', "return": 'str'})  #157 (line in Coconut source)
    def _show_special(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #157 (line in Coconut source)
        """How Haskell shows a NaN or an infinity."""  #157 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #157 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #157 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #157 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #157 (line in Coconut source)
        if not _coconut_match_check_2:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #160 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #160 (line in Coconut source)
                if not _coconut_match_kwargs:  #160 (line in Coconut source)
                    _coconut_match_check_2 = True  #160 (line in Coconut source)
            if _coconut_match_check_2:  #160 (line in Coconut source)
                x = _coconut_match_set_name_x  #160 (line in Coconut source)
                if x != x:  #160 (line in Coconut source)

                    return "NaN"  #160 (line in Coconut source)
                else:  #160 (line in Coconut source)
                    _coconut_match_check_2 = False  #160 (line in Coconut source)

        if not _coconut_match_check_2:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #161 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #161 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11  #161 (line in Coconut source)
                if not _coconut_match_kwargs:  #161 (line in Coconut source)
                    _coconut_match_check_2 = True  #161 (line in Coconut source)
            if _coconut_match_check_2:  #161 (line in Coconut source)
                x = _coconut_match_set_name_x  #161 (line in Coconut source)
                if x > 0:  #161 (line in Coconut source)

                    return "Infinity"  #161 (line in Coconut source)
                else:  #161 (line in Coconut source)
                    _coconut_match_check_2 = False  #161 (line in Coconut source)

        if not _coconut_match_check_2:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #162 (line in Coconut source)
            if _coconut_match_args_len == 1:  #162 (line in Coconut source)
                if not _coconut_match_kwargs:  #162 (line in Coconut source)
                    _coconut_match_check_2 = True  #162 (line in Coconut source)
            if _coconut_match_check_2:  #162 (line in Coconut source)

                return "-Infinity"  #162 (line in Coconut source)



        if _coconut_match_check_2 is False:  #157 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_special', _coconut_match_args, _coconut_match_kwargs)  #157 (line in Coconut source)




if TYPE_CHECKING:  #165 (line in Coconut source)
    def _fmt_exponent(digits: list[int], e: int, decs: Maybe[int]) -> str:  #165 (line in Coconut source)
        """The scientific notation for 0.digits * 10^e, with decs digits after the point (all of them for Nothing)."""  #165 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #165 (line in Coconut source)
            if _coconut.isinstance(digits, _coconut.tuple) and _coconut.len(digits) == 1:  #165 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = digits[0]  #165 (line in Coconut source)
                if _coconut_exhaustiveness_field_0 == 0:  #165 (line in Coconut source)
                    if _coconut.isinstance(decs, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(decs, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #165 (line in Coconut source)
                        pass  #165 (line in Coconut source)
                    else:  #165 (line in Coconut source)
                        _coconut.match_must_be_total(decs)  #165 (line in Coconut source)
                else:  #165 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #165 (line in Coconut source)
                    if _coconut.isinstance(decs, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(decs, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #165 (line in Coconut source)
                        pass  #165 (line in Coconut source)
                    else:  #165 (line in Coconut source)
                        _coconut.match_must_be_total(decs)  #165 (line in Coconut source)
            else:  #165 (line in Coconut source)
                _coconut.match_unhandled(digits)  #165 (line in Coconut source)
                if _coconut.isinstance(decs, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(decs, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #165 (line in Coconut source)
                    pass  #165 (line in Coconut source)
                else:  #165 (line in Coconut source)
                    _coconut.match_must_be_total(decs)  #165 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #168 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #169 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #172 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #173 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #176 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #177 (line in Coconut source)
        _coconut_case_item_2 = digits  #168 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #168 (line in Coconut source)
        if _coconut.is_instance(decs, _coconut_case_instance_0) and _coconut.bool():  #168 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence)  #168 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 1  #168 (line in Coconut source)
            _coconut_case_item_3 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #168 (line in Coconut source)
            assert _coconut_case_item_3 == 0  #168 (line in Coconut source)
            return "0.0e0"  #168 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #169 (line in Coconut source)
        if _coconut.is_instance(decs, _coconut_case_instance_1):  #169 (line in Coconut source)
            ds = _digit_str(digits)  #170 (line in Coconut source)
            return ds[0] + "." + (ds[1:] or "0") + "e" + str(e - 1)  #171 (line in Coconut source)
        _coconut_case_item_4 = digits  #172 (line in Coconut source)
        if _coconut.isinstance(decs, Just) and _coconut.bool():  #172 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence)  #172 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 1  #172 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #172 (line in Coconut source)
            assert _coconut_case_item_5 == 0  #172 (line in Coconut source)
            _coconut_case_n_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(decs))[0]  #172 (line in Coconut source)
            if _coconut_case_n_0 <= 0:  #172 (line in Coconut source)
                return "0e0"  #172 (line in Coconut source)
        if _coconut.isinstance(decs, Just):  #173 (line in Coconut source)
            _coconut_case_n_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(decs))[0]  #173 (line in Coconut source)
            if _coconut_case_n_1 <= 0:  #173 (line in Coconut source)
                ei, rounded = _round_to(10, 1, digits)  #174 (line in Coconut source)
                return _digit_str(rounded[:-1] if ei > 0 else rounded)[0] + "e" + str(e - 1 + ei)  #175 (line in Coconut source)
        _coconut_case_item_6 = digits  #176 (line in Coconut source)
        if _coconut.isinstance(decs, Just) and _coconut.bool():  #176 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence)  #176 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 1  #176 (line in Coconut source)
            _coconut_case_item_7 = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #176 (line in Coconut source)
            assert _coconut_case_item_7 == 0  #176 (line in Coconut source)
            _coconut_case_n_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(decs))[0]  #176 (line in Coconut source)
            return "0." + "0" * _coconut_case_n_2 + "e0"  #176 (line in Coconut source)
        if _coconut.isinstance(decs, Just):  #177 (line in Coconut source)
            _coconut_case_n_3 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(decs))[0]  #177 (line in Coconut source)
            ei1, rounded1 = _round_to(10, _coconut_case_n_3 + 1, digits)  #178 (line in Coconut source)
            ds1 = _digit_str(rounded1[:-1] if ei1 > 0 else rounded1)  #179 (line in Coconut source)
            return ds1[0] + "." + ds1[1:] + "e" + str(e - 1 + ei1)  #180 (line in Coconut source)


        raise _coconut.NotImplementedError  #165 (line in Coconut source)
else:  #165 (line in Coconut source)
    @_coconut_match_params('3 digits, e, decs', {"digits": 'list[int]', "e": 'int', "decs": 'Maybe[int]', "return": 'str'})  #165 (line in Coconut source)
    def _fmt_exponent(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #165 (line in Coconut source)
        """The scientific notation for 0.digits * 10^e, with decs digits after the point (all of them for Nothing)."""  #165 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #165 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #165 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #165 (line in Coconut source)
        if not _coconut_match_check_3:  #168 (line in Coconut source)
            if _coconut_match_args_len == 3:  #168 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #168 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2]  #168 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 1) and (_coconut_match_temp_12[0] == 0) and (_coconut.isinstance(_coconut_match_temp_13, Nothing)):  #168 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #168 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #168 (line in Coconut source)
                        if not _coconut_match_kwargs:  #168 (line in Coconut source)
                            _coconut_match_check_3 = True  #168 (line in Coconut source)
            if _coconut_match_check_3:  #168 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #168 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([0], _, Nothing())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #168 (line in Coconut source)

                return "0.0e0"  #168 (line in Coconut source)

        if not _coconut_match_check_3:  #169 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("digits" not in _coconut_match_kwargs) and ("e" not in _coconut_match_kwargs):  #169 (line in Coconut source)
                _coconut_match_set_name_digits = _coconut_match_args[0]  #169 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_args[1]  #169 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2]  #169 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Nothing):  #169 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #169 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #169 (line in Coconut source)
                        if not _coconut_match_kwargs:  #169 (line in Coconut source)
                            _coconut_match_check_3 = True  #169 (line in Coconut source)
            if _coconut_match_check_3:  #169 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #169 (line in Coconut source)
                e = _coconut_match_set_name_e  #169 (line in Coconut source)

                ds = _digit_str(digits)  #170 (line in Coconut source)
                return ds[0] + "." + (ds[1:] or "0") + "e" + str(e - 1)  #171 (line in Coconut source)

        if not _coconut_match_check_3:  #172 (line in Coconut source)
            if _coconut_match_args_len == 3:  #172 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #172 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2]  #172 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 1) and (_coconut_match_temp_17[0] == 0) and (_coconut.isinstance(_coconut_match_temp_18, Just)):  #172 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Just, 'Just', 1)  # type: _coconut_matched_fields  #172 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #172 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_19[0]  #172 (line in Coconut source)
                        if not _coconut_match_kwargs:  #172 (line in Coconut source)
                            _coconut_match_check_3 = True  #172 (line in Coconut source)
            if _coconut_match_check_3:  #172 (line in Coconut source)
                n = _coconut_match_set_name_n  #172 (line in Coconut source)
                if n <= 0:  #172 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #172 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([0], _, Just(n) if n <= 0)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #172 (line in Coconut source)

                    return "0e0"  #172 (line in Coconut source)
                else:  #172 (line in Coconut source)
                    _coconut_match_check_3 = False  #172 (line in Coconut source)

        if not _coconut_match_check_3:  #173 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("digits" not in _coconut_match_kwargs) and ("e" not in _coconut_match_kwargs):  #173 (line in Coconut source)
                _coconut_match_set_name_digits = _coconut_match_args[0]  #173 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_args[1]  #173 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2]  #173 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Just):  #173 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Just, 'Just', 1)  # type: _coconut_matched_fields  #173 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #173 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_21[0]  #173 (line in Coconut source)
                        if not _coconut_match_kwargs:  #173 (line in Coconut source)
                            _coconut_match_check_3 = True  #173 (line in Coconut source)
            if _coconut_match_check_3:  #173 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #173 (line in Coconut source)
                e = _coconut_match_set_name_e  #173 (line in Coconut source)
                n = _coconut_match_set_name_n  #173 (line in Coconut source)
                if n <= 0:  #173 (line in Coconut source)

                    ei, rounded = _round_to(10, 1, digits)  #174 (line in Coconut source)
                    return _digit_str(rounded[:-1] if ei > 0 else rounded)[0] + "e" + str(e - 1 + ei)  #175 (line in Coconut source)
                else:  #173 (line in Coconut source)
                    _coconut_match_check_3 = False  #173 (line in Coconut source)

        if not _coconut_match_check_3:  #176 (line in Coconut source)
            if _coconut_match_args_len == 3:  #176 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #176 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2]  #176 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_22) == 1) and (_coconut_match_temp_22[0] == 0) and (_coconut.isinstance(_coconut_match_temp_23, Just)):  #176 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, Just, 'Just', 1)  # type: _coconut_matched_fields  #176 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #176 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_24[0]  #176 (line in Coconut source)
                        if not _coconut_match_kwargs:  #176 (line in Coconut source)
                            _coconut_match_check_3 = True  #176 (line in Coconut source)
            if _coconut_match_check_3:  #176 (line in Coconut source)
                n = _coconut_match_set_name_n  #176 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #176 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([0], _, Just(n))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #176 (line in Coconut source)

                return "0." + "0" * n + "e0"  #176 (line in Coconut source)

        if not _coconut_match_check_3:  #177 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("digits" not in _coconut_match_kwargs) and ("e" not in _coconut_match_kwargs):  #177 (line in Coconut source)
                _coconut_match_set_name_digits = _coconut_match_args[0]  #177 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_args[1]  #177 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2]  #177 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, Just):  #177 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, Just, 'Just', 1)  # type: _coconut_matched_fields  #177 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #177 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_26[0]  #177 (line in Coconut source)
                        if not _coconut_match_kwargs:  #177 (line in Coconut source)
                            _coconut_match_check_3 = True  #177 (line in Coconut source)
            if _coconut_match_check_3:  #177 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #177 (line in Coconut source)
                e = _coconut_match_set_name_e  #177 (line in Coconut source)
                n = _coconut_match_set_name_n  #177 (line in Coconut source)

                ei1, rounded1 = _round_to(10, n + 1, digits)  #178 (line in Coconut source)
                ds1 = _digit_str(rounded1[:-1] if ei1 > 0 else rounded1)  #179 (line in Coconut source)
                return ds1[0] + "." + ds1[1:] + "e" + str(e - 1 + ei1)  #180 (line in Coconut source)



        if _coconut_match_check_3 is False:  #165 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fmt_exponent', _coconut_match_args, _coconut_match_kwargs)  #165 (line in Coconut source)




if TYPE_CHECKING:  #183 (line in Coconut source)
    def _fmt_fixed(digits: list[int], e: int, decs: Maybe[int]) -> str:  #183 (line in Coconut source)
        """The fixed notation for 0.digits * 10^e, with decs digits after the point (all of them for Nothing)."""  #183 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #183 (line in Coconut source)
            if _coconut.isinstance(decs, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(decs, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #183 (line in Coconut source)
                pass  #183 (line in Coconut source)
            else:  #183 (line in Coconut source)
                _coconut.match_must_be_total(decs)  #183 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #186 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #187 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #190 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #194 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #186 (line in Coconut source)
        if _coconut.is_instance(decs, _coconut_case_instance_2):  #186 (line in Coconut source)
            if e <= 0:  #186 (line in Coconut source)
                return "0." + "0" * -e + _digit_str(digits)  #186 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #187 (line in Coconut source)
        if _coconut.is_instance(decs, _coconut_case_instance_3):  #187 (line in Coconut source)
            ds = _digit_str(digits)  #188 (line in Coconut source)
            return _mk0(ds[:e].ljust(e, "0")) + "." + _mk0(ds[e:])  #189 (line in Coconut source)
        if _coconut.isinstance(decs, Just):  #190 (line in Coconut source)
            _coconut_case_n_4 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(decs))[0]  #190 (line in Coconut source)
            if e >= 0:  #190 (line in Coconut source)
                ei, rounded = _round_to(10, max(_coconut_case_n_4, 0) + e, digits)  #191 (line in Coconut source)
                ds1 = _digit_str(rounded)  #192 (line in Coconut source)
                return _mk0(ds1[:e + ei]) + ("." + ds1[e + ei:] if ds1[e + ei:] else "")  #193 (line in Coconut source)
        if _coconut.isinstance(decs, Just):  #194 (line in Coconut source)
            _coconut_case_n_5 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(decs))[0]  #194 (line in Coconut source)
            ei2, rounded2 = _round_to(10, max(_coconut_case_n_5, 0), [0,] * -e + digits)  #195 (line in Coconut source)
            ds2 = _digit_str(rounded2 if ei2 > 0 else [0,] + rounded2)  #196 (line in Coconut source)
            return ds2[0] + ("." + ds2[1:] if ds2[1:] else "")  #197 (line in Coconut source)


        raise _coconut.NotImplementedError  #183 (line in Coconut source)
else:  #183 (line in Coconut source)
    @_coconut_match_params('3 digits, e, decs', {"digits": 'list[int]', "e": 'int', "decs": 'Maybe[int]', "return": 'str'})  #183 (line in Coconut source)
    def _fmt_fixed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #183 (line in Coconut source)
        """The fixed notation for 0.digits * 10^e, with decs digits after the point (all of them for Nothing)."""  #183 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #183 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #183 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #183 (line in Coconut source)
        if not _coconut_match_check_4:  #186 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("digits" not in _coconut_match_kwargs) and ("e" not in _coconut_match_kwargs):  #186 (line in Coconut source)
                _coconut_match_set_name_digits = _coconut_match_args[0]  #186 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_args[1]  #186 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[2]  #186 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Nothing):  #186 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #186 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #186 (line in Coconut source)
                        if not _coconut_match_kwargs:  #186 (line in Coconut source)
                            _coconut_match_check_4 = True  #186 (line in Coconut source)
            if _coconut_match_check_4:  #186 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #186 (line in Coconut source)
                e = _coconut_match_set_name_e  #186 (line in Coconut source)
                if e <= 0:  #186 (line in Coconut source)

                    return "0." + "0" * -e + _digit_str(digits)  #186 (line in Coconut source)
                else:  #186 (line in Coconut source)
                    _coconut_match_check_4 = False  #186 (line in Coconut source)

        if not _coconut_match_check_4:  #187 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("digits" not in _coconut_match_kwargs) and ("e" not in _coconut_match_kwargs):  #187 (line in Coconut source)
                _coconut_match_set_name_digits = _coconut_match_args[0]  #187 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_args[1]  #187 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2]  #187 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Nothing):  #187 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #187 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #187 (line in Coconut source)
                        if not _coconut_match_kwargs:  #187 (line in Coconut source)
                            _coconut_match_check_4 = True  #187 (line in Coconut source)
            if _coconut_match_check_4:  #187 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #187 (line in Coconut source)
                e = _coconut_match_set_name_e  #187 (line in Coconut source)

                ds = _digit_str(digits)  #188 (line in Coconut source)
                return _mk0(ds[:e].ljust(e, "0")) + "." + _mk0(ds[e:])  #189 (line in Coconut source)

        if not _coconut_match_check_4:  #190 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("digits" not in _coconut_match_kwargs) and ("e" not in _coconut_match_kwargs):  #190 (line in Coconut source)
                _coconut_match_set_name_digits = _coconut_match_args[0]  #190 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_args[1]  #190 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2]  #190 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Just):  #190 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Just, 'Just', 1)  # type: _coconut_matched_fields  #190 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #190 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_32[0]  #190 (line in Coconut source)
                        if not _coconut_match_kwargs:  #190 (line in Coconut source)
                            _coconut_match_check_4 = True  #190 (line in Coconut source)
            if _coconut_match_check_4:  #190 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #190 (line in Coconut source)
                e = _coconut_match_set_name_e  #190 (line in Coconut source)
                n = _coconut_match_set_name_n  #190 (line in Coconut source)
                if e >= 0:  #190 (line in Coconut source)

                    ei, rounded = _round_to(10, max(n, 0) + e, digits)  #191 (line in Coconut source)
                    ds1 = _digit_str(rounded)  #192 (line in Coconut source)
                    return _mk0(ds1[:e + ei]) + ("." + ds1[e + ei:] if ds1[e + ei:] else "")  #193 (line in Coconut source)
                else:  #190 (line in Coconut source)
                    _coconut_match_check_4 = False  #190 (line in Coconut source)

        if not _coconut_match_check_4:  #194 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("digits" not in _coconut_match_kwargs) and ("e" not in _coconut_match_kwargs):  #194 (line in Coconut source)
                _coconut_match_set_name_digits = _coconut_match_args[0]  #194 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_args[1]  #194 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2]  #194 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Just):  #194 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Just, 'Just', 1)  # type: _coconut_matched_fields  #194 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #194 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_34[0]  #194 (line in Coconut source)
                        if not _coconut_match_kwargs:  #194 (line in Coconut source)
                            _coconut_match_check_4 = True  #194 (line in Coconut source)
            if _coconut_match_check_4:  #194 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #194 (line in Coconut source)
                e = _coconut_match_set_name_e  #194 (line in Coconut source)
                n = _coconut_match_set_name_n  #194 (line in Coconut source)

                ei2, rounded2 = _round_to(10, max(n, 0), [0,] * -e + digits)  #195 (line in Coconut source)
                ds2 = _digit_str(rounded2 if ei2 > 0 else [0,] + rounded2)  #196 (line in Coconut source)
                return ds2[0] + ("." + ds2[1:] if ds2[1:] else "")  #197 (line in Coconut source)



        if _coconut_match_check_4 is False:  #183 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fmt_fixed', _coconut_match_args, _coconut_match_kwargs)  #183 (line in Coconut source)




if TYPE_CHECKING:  #200 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    def _format_real_float(fmt: str, decs: Maybe[int], alt: bool, x: float) -> str:  #200 (line in Coconut source)
        """Format x in fmt ("exponent", "fixed", or "generic"), with decs digits after the point, and always a point if alt."""  #200 (line in Coconut source)

        if not _math.isfinite(x):  #203 (line in Coconut source)
            return _show_special(x)  #203 (line in Coconut source)
        if _coconut.bool():  #204 (line in Coconut source)
            _coconut_case_x_2 = x  #204 (line in Coconut source)
            return "-" + _format_real_float(fmt, decs, alt, -_coconut_case_x_2)  #204 (line in Coconut source)
        if fmt == "generic":  #205 (line in Coconut source)
            return _format_real_float(  #205 (line in Coconut source)
                "exponent" if x < 0.1 or x >= 10**7 else "fixed", decs, alt, x)  #206 (line in Coconut source)
        if fmt == "exponent":  #208 (line in Coconut source)
            return _fmt_exponent(*floatToDigits(10, x), decs)  #208 (line in Coconut source)
        fixed = _fmt_fixed(*floatToDigits(10, x), decs)  #210 (line in Coconut source)
        return fixed + "." if alt and "." not in fixed else fixed  #211 (line in Coconut source)


else:  #200 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    @_coconut_match_params('0 fmt, decs, alt, x', {"fmt": 'str', "decs": 'Maybe[int]', "alt": 'bool', "x": 'float', "return": 'str'})  #200 (line in Coconut source)
    def _format_real_float(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #200 (line in Coconut source)
        """Format x in fmt ("exponent", "fixed", or "generic"), with decs digits after the point, and always a point if alt."""  #200 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #200 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #200 (line in Coconut source)
        while True:  #200 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #200 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #200 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #200 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #200 (line in Coconut source)
            if not _coconut_match_check_5:  #203 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #203 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #203 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #203 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_35  #203 (line in Coconut source)
                    if not _coconut_match_kwargs:  #203 (line in Coconut source)
                        _coconut_match_check_5 = True  #203 (line in Coconut source)
                if _coconut_match_check_5:  #203 (line in Coconut source)
                    x = _coconut_match_set_name_x  #203 (line in Coconut source)
                    if not _math.isfinite(x):  #203 (line in Coconut source)

                        return _coconut_tail_call_of(_show_special)(x)  #203 (line in Coconut source)
                    else:  #203 (line in Coconut source)
                        _coconut_match_check_5 = False  #203 (line in Coconut source)

            if not _coconut_match_check_5:  #204 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #204 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("decs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("alt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #204 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #204 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("decs")  #204 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("alt")  #204 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #204 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_temp_36  #204 (line in Coconut source)
                    _coconut_match_set_name_decs = _coconut_match_temp_37  #204 (line in Coconut source)
                    _coconut_match_set_name_alt = _coconut_match_temp_38  #204 (line in Coconut source)
                    if (_is_negative)(_coconut_match_temp_39):  #204 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_39  #204 (line in Coconut source)
                        if not _coconut_match_kwargs:  #204 (line in Coconut source)
                            _coconut_match_check_5 = True  #204 (line in Coconut source)
                if _coconut_match_check_5:  #204 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #204 (line in Coconut source)
                    decs = _coconut_match_set_name_decs  #204 (line in Coconut source)
                    alt = _coconut_match_set_name_alt  #204 (line in Coconut source)
                    x = _coconut_match_set_name_x  #204 (line in Coconut source)

                    return "-" + _format_real_float(fmt, decs, alt, -x)  #204 (line in Coconut source)

            if not _coconut_match_check_5:  #205 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #205 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("decs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("alt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #205 (line in Coconut source)
                    if _coconut_match_args[0] == "generic":  #205 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("decs")  #205 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("alt")  #205 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #205 (line in Coconut source)
                        _coconut_match_set_name_decs = _coconut_match_temp_40  #205 (line in Coconut source)
                        _coconut_match_set_name_alt = _coconut_match_temp_41  #205 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_42  #205 (line in Coconut source)
                        if not _coconut_match_kwargs:  #205 (line in Coconut source)
                            _coconut_match_check_5 = True  #205 (line in Coconut source)
                if _coconut_match_check_5:  #205 (line in Coconut source)
                    decs = _coconut_match_set_name_decs  #205 (line in Coconut source)
                    alt = _coconut_match_set_name_alt  #205 (line in Coconut source)
                    x = _coconut_match_set_name_x  #205 (line in Coconut source)

                    try:  #205 (line in Coconut source)
                        _coconut_tre_check_0 = _format_real_float is _coconut_recursive_func_1  #205 (line in Coconut source)
                    except _coconut.NameError:  #205 (line in Coconut source)
                        _coconut_tre_check_0 = False  #205 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #205 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(  #205 (line in Coconut source)
                            "exponent" if x < 0.1 or x >= 10**7 else "fixed", decs, alt, x)  #206 (line in Coconut source)
                        continue  #205 (line in Coconut source)
                    else:  #205 (line in Coconut source)
                        return _coconut_tail_call_of(_format_real_float)(  #205 (line in Coconut source)
                            "exponent" if x < 0.1 or x >= 10**7 else "fixed", decs, alt, x)  #206 (line in Coconut source)


            if not _coconut_match_check_5:  #208 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #208 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("decs" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                    if _coconut_match_args[0] == "exponent":  #208 (line in Coconut source)
                        _coconut_match_set_name_decs = _coconut_match_args[1]  #208 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #208 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_43  #208 (line in Coconut source)
                        if not _coconut_match_kwargs:  #208 (line in Coconut source)
                            _coconut_match_check_5 = True  #208 (line in Coconut source)
                if _coconut_match_check_5:  #208 (line in Coconut source)
                    decs = _coconut_match_set_name_decs  #208 (line in Coconut source)
                    x = _coconut_match_set_name_x  #208 (line in Coconut source)

                    return _coconut_tail_call_of(_fmt_exponent)(*floatToDigits(10, x), decs)  #208 (line in Coconut source)

            if not _coconut_match_check_5:  #209 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #209 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("decs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("alt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("decs")  #209 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("alt")  #209 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #209 (line in Coconut source)
                    _coconut_match_set_name_decs = _coconut_match_temp_44  #209 (line in Coconut source)
                    _coconut_match_set_name_alt = _coconut_match_temp_45  #209 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_46  #209 (line in Coconut source)
                    if not _coconut_match_kwargs:  #209 (line in Coconut source)
                        _coconut_match_check_5 = True  #209 (line in Coconut source)
                if _coconut_match_check_5:  #209 (line in Coconut source)
                    decs = _coconut_match_set_name_decs  #209 (line in Coconut source)
                    alt = _coconut_match_set_name_alt  #209 (line in Coconut source)
                    x = _coconut_match_set_name_x  #209 (line in Coconut source)

                    fixed = _fmt_fixed(*floatToDigits(10, x), decs)  #210 (line in Coconut source)
                    return fixed + "." if alt and "." not in fixed else fixed  #211 (line in Coconut source)



            if _coconut_match_check_5 is False:  #200 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _format_real_float', _coconut_match_args, _coconut_match_kwargs)  #200 (line in Coconut source)
            return None  #200 (line in Coconut source)

    _coconut_recursive_func_1 = _format_real_float  #200 (line in Coconut source)



def showEFloat(decs: Maybe[int], x: float) -> ShowS:  #214 (line in Coconut source)
    """
    showEFloat :: RealFloat a => Maybe Int -> a -> ShowS
    -- scientific notation with decs digits after the decimal point (all
    --  needed digits for Nothing); e.g. showEFloat(Just(2), 1234.5)("")
    --  == "1.23e3"
    """  #220 (line in Coconut source)
    return lambda s: _format_real_float("exponent", decs, False, float(x)) + s  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showEFloat)  #214 (line in Coconut source)


def showFFloat(decs: Maybe[int], x: float) -> ShowS:  #224 (line in Coconut source)
    """
    showFFloat :: RealFloat a => Maybe Int -> a -> ShowS
    -- fixed notation with decs digits after the decimal point (all needed
    --  digits for Nothing); e.g. showFFloat(Just(2), 3.14159)("") == "3.14"
    """  #229 (line in Coconut source)
    return lambda s: _format_real_float("fixed", decs, False, float(x)) + s  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showFFloat)  #224 (line in Coconut source)


def showGFloat(decs: Maybe[int], x: float) -> ShowS:  #233 (line in Coconut source)
    """
    showGFloat :: RealFloat a => Maybe Int -> a -> ShowS
    -- fixed notation for 0.1 <= |x| < 10^7, and scientific otherwise
    """  #237 (line in Coconut source)
    return lambda s: _format_real_float("generic", decs, False, float(x)) + s  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showGFloat)  #233 (line in Coconut source)


def showFFloatAlt(decs: Maybe[int], x: float) -> ShowS:  #241 (line in Coconut source)
    """
    showFFloatAlt :: RealFloat a => Maybe Int -> a -> ShowS
    -- like showFFloat, but always includes a decimal point
    """  #245 (line in Coconut source)
    return lambda s: _format_real_float("fixed", decs, True, float(x)) + s  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showFFloatAlt)  #241 (line in Coconut source)


def showGFloatAlt(decs: Maybe[int], x: float) -> ShowS:  #249 (line in Coconut source)
    """
    showGFloatAlt :: RealFloat a => Maybe Int -> a -> ShowS
    -- like showGFloat, but always includes a decimal point
    """  #253 (line in Coconut source)
    return lambda s: _format_real_float("generic", decs, True, float(x)) + s  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showGFloatAlt)  #249 (line in Coconut source)


def showFloat(x: float) -> ShowS:  #257 (line in Coconut source)
    """
    showFloat :: RealFloat a => a -> ShowS
    -- the same format as show (but without parentheses for negatives)
    """  #261 (line in Coconut source)
    return lambda s: _showFloat_str(float(x)) + s  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showFloat)  #257 (line in Coconut source)


def showHFloat(x: float) -> ShowS:  #265 (line in Coconut source)
    """
    showHFloat :: RealFloat a => a -> ShowS
    -- hexadecimal floating point (e.g. showHFloat(-0.5)("") == "-0x1p-1")
    """  #269 (line in Coconut source)
    return lambda s: _hfloat(float(x)) + s  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showHFloat)  #265 (line in Coconut source)


if TYPE_CHECKING:  #273 (line in Coconut source)
    @_coconut_tco  #273 (line in Coconut source)
    def _hfloat(x: float) -> str:  #273 (line in Coconut source)

        if not _math.isfinite(x):  #275 (line in Coconut source)
            return _show_special(x)  #275 (line in Coconut source)
        if _coconut.bool():  #276 (line in Coconut source)
            _coconut_case_x_3 = x  #276 (line in Coconut source)
            return "-" + _hfloat(-_coconut_case_x_3)  #276 (line in Coconut source)
        if x == 0:  #277 (line in Coconut source)
            return "0x0p+0"  #277 (line in Coconut source)
        mant, exp = x.hex()[2:].split("p")  # e.g. "1.8000000000000p+1"  #279 (line in Coconut source)
        lead, _, frac = mant.partition(".")  #280 (line in Coconut source)
        frac_stripped = frac.rstrip("0")  #281 (line in Coconut source)
        return (  #282 (line in Coconut source)
            "0x"  #283 (line in Coconut source)
            + lead  #284 (line in Coconut source)
            + ("." + frac_stripped if frac_stripped else "")  #285 (line in Coconut source)
            + "p"  #286 (line in Coconut source)
            + str(int(exp)))  #287 (line in Coconut source)


else:  #273 (line in Coconut source)
    @_coconut_tco  #273 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'float', "return": 'str'})  #273 (line in Coconut source)
    def _hfloat(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #273 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #273 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #273 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #273 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #273 (line in Coconut source)
        if not _coconut_match_check_6:  #275 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #275 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #275 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #275 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_47  #275 (line in Coconut source)
                if not _coconut_match_kwargs:  #275 (line in Coconut source)
                    _coconut_match_check_6 = True  #275 (line in Coconut source)
            if _coconut_match_check_6:  #275 (line in Coconut source)
                x = _coconut_match_set_name_x  #275 (line in Coconut source)
                if not _math.isfinite(x):  #275 (line in Coconut source)

                    return _coconut_tail_call_of(_show_special)(x)  #275 (line in Coconut source)
                else:  #275 (line in Coconut source)
                    _coconut_match_check_6 = False  #275 (line in Coconut source)

        if not _coconut_match_check_6:  #276 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #276 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #276 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #276 (line in Coconut source)
                if (_is_negative)(_coconut_match_temp_48):  #276 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_48  #276 (line in Coconut source)
                    if not _coconut_match_kwargs:  #276 (line in Coconut source)
                        _coconut_match_check_6 = True  #276 (line in Coconut source)
            if _coconut_match_check_6:  #276 (line in Coconut source)
                x = _coconut_match_set_name_x  #276 (line in Coconut source)

                return "-" + _hfloat(-x)  #276 (line in Coconut source)

        if not _coconut_match_check_6:  #277 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #277 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #277 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #277 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_49  #277 (line in Coconut source)
                if not _coconut_match_kwargs:  #277 (line in Coconut source)
                    _coconut_match_check_6 = True  #277 (line in Coconut source)
            if _coconut_match_check_6:  #277 (line in Coconut source)
                x = _coconut_match_set_name_x  #277 (line in Coconut source)
                if x == 0:  #277 (line in Coconut source)

                    return "0x0p+0"  #277 (line in Coconut source)
                else:  #277 (line in Coconut source)
                    _coconut_match_check_6 = False  #277 (line in Coconut source)

        if not _coconut_match_check_6:  #278 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #278 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #278 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #278 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_50  #278 (line in Coconut source)
                if not _coconut_match_kwargs:  #278 (line in Coconut source)
                    _coconut_match_check_6 = True  #278 (line in Coconut source)
            if _coconut_match_check_6:  #278 (line in Coconut source)
                x = _coconut_match_set_name_x  #278 (line in Coconut source)

                mant, exp = x.hex()[2:].split("p")  # e.g. "1.8000000000000p+1"  #279 (line in Coconut source)
                lead, _, frac = mant.partition(".")  #280 (line in Coconut source)
                frac_stripped = frac.rstrip("0")  #281 (line in Coconut source)
                return ("0x"  #283 (line in Coconut source)
                    + lead  #284 (line in Coconut source)
                    + ("." + frac_stripped if frac_stripped else "")  #285 (line in Coconut source)
                    + "p"  #286 (line in Coconut source)
                    + str(int(exp)))  #287 (line in Coconut source)



        if _coconut_match_check_6 is False:  #273 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _hfloat', _coconut_match_args, _coconut_match_kwargs)  #273 (line in Coconut source)




def fromRat(x: _Fraction) -> float:  #291 (line in Coconut source)
    """
    fromRat :: RealFloat a => Rational -> a
    """  #294 (line in Coconut source)
    return float(x)  #295 (line in Coconut source)


# Reading numbers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRat)  #291 (line in Coconut source)


def readInt(  #301 (line in Coconut source)
    base: int,  #302 (line in Coconut source)
    is_digit: _coconut.typing.Callable[[str], bool],  #303 (line in Coconut source)
    digit_value: _coconut.typing.Callable[[str], int],  #304 (line in Coconut source)
    s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[int, str])]:  #305 (line in Coconut source)
    """
    readInt :: Num a => a -> (Char -> Bool) -> (Char -> Int) -> ReadS a
    """  #309 (line in Coconut source)
    n = next((i for i, c in enumerate(s) if not is_digit(c)), len(s))  #310 (line in Coconut source)
    if n == 0:  #311 (line in Coconut source)
        return []  #312 (line in Coconut source)
    return [((reduce)(lambda acc, c: acc * base + digit_value(c), s[:n], 0), s[n:]),]  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readInt)  #301 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def readDec(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[int, str])]:  #316 (line in Coconut source)
    """
    readDec :: (Eq a, Num a) => ReadS a
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(readInt)(10, isDigit, digitToInt, s)  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readDec)  #316 (line in Coconut source)


@_coconut_tco  #323 (line in Coconut source)
def readOct(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[int, str])]:  #323 (line in Coconut source)
    """
    readOct :: (Eq a, Num a) => ReadS a
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(readInt)(8, isOctDigit, digitToInt, s)  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readOct)  #323 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def readHex(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[int, str])]:  #330 (line in Coconut source)
    """
    readHex :: (Eq a, Num a) => ReadS a
    -- e.g. readHex("ff rest") == [(255, " rest")]
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of(readInt)(16, isHexDigit, digitToInt, s)  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readHex)  #330 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def readBin(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[int, str])]:  #338 (line in Coconut source)
    """
    readBin :: (Eq a, Num a) => ReadS a
    """  #341 (line in Coconut source)
    return _coconut_tail_call_of(readInt)(2, lambda c: c in "01", digitToInt, s)  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readBin)  #338 (line in Coconut source)


def readSigned(read_pos: _coconut.typing.Callable[[str], _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]]) -> _coconut.typing.Callable[[str], _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]]:  #345 (line in Coconut source)
    """
    readSigned :: Real a => ReadS a -> ReadS a
    """  #348 (line in Coconut source)

    @_coconut_tco  #350 (line in Coconut source)
    def go(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #350 (line in Coconut source)
        stripped = s.lstrip()  #351 (line in Coconut source)
        if stripped.startswith("-"):  #352 (line in Coconut source)
            return [(-x, t) for x, t in read_pos(stripped[1:].lstrip())]  #353 (line in Coconut source)
        return _coconut_tail_call_of(read_pos)(stripped)  #354 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "T": lambda: T})  #350 (line in Coconut source)


    return go  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readSigned)  #345 (line in Coconut source)


def readFloat(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[float, str])]:  #359 (line in Coconut source)
    """
    readFloat :: RealFrac a => ReadS a
    -- reads an unsigned decimal number (or NaN/Infinity) as a float
    """  #363 (line in Coconut source)
    return [  #364 (line in Coconut source)
        (float(x), t)  #365 (line in Coconut source)
        for x, t in readsPrec(11, s)  #366 (line in Coconut source)
        if (isinstance)(x, (int, float)) and not (isinstance)(x, bool) and x >= 0]  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFloat)  #359 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def log1p(x: float) -> float:  #371 (line in Coconut source)
    """
    log1p :: Floating a => a -> a
    -- log(1 + x), accurate for x near 0
    """  #375 (line in Coconut source)
    return _coconut_tail_call_of(_math.log1p)(x)  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(log1p)  #371 (line in Coconut source)


@_coconut_tco  #379 (line in Coconut source)
def expm1(x: float) -> float:  #379 (line in Coconut source)
    """
    expm1 :: Floating a => a -> a
    -- exp(x) - 1, accurate for x near 0
    """  #383 (line in Coconut source)
    return _coconut_tail_call_of(_math.expm1)(x)  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expm1)  #379 (line in Coconut source)


@_coconut_tco  #387 (line in Coconut source)
def log1pexp(x: float) -> float:  #387 (line in Coconut source)
    """
    log1pexp :: Floating a => a -> a
    -- log(1 + exp(x))
    """  #391 (line in Coconut source)
    if x <= 0:  #392 (line in Coconut source)
        return _coconut_tail_call_of(_math.log1p)(_math.exp(x))  #392 (line in Coconut source)
    return x + _math.log1p(_math.exp(-x))  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(log1pexp)  #387 (line in Coconut source)


@_coconut_tco  #395 (line in Coconut source)
def log1mexp(x: float) -> float:  #395 (line in Coconut source)
    """
    log1mexp :: Floating a => a -> a
    -- log(1 - exp(x)), for x < 0
    """  #399 (line in Coconut source)
    if x > -_math.log(2):  #400 (line in Coconut source)
        return _coconut_tail_call_of(_math.log)(-_math.expm1(x))  #400 (line in Coconut source)
    return _coconut_tail_call_of(_math.log1p)(-_math.exp(x))  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(log1mexp)  #395 (line in Coconut source)


__all__ = [  #403 (line in Coconut source)
    "showSigned",  #404 (line in Coconut source)
    "showIntAtBase",  #405 (line in Coconut source)
    "showInt",  #406 (line in Coconut source)
    "showHex",  #407 (line in Coconut source)
    "showOct",  #408 (line in Coconut source)
    "showBin",  #409 (line in Coconut source)
    "floatToDigits",  #410 (line in Coconut source)
    "showEFloat",  #411 (line in Coconut source)
    "showFFloat",  #412 (line in Coconut source)
    "showGFloat",  #413 (line in Coconut source)
    "showFFloatAlt",  #414 (line in Coconut source)
    "showGFloatAlt",  #415 (line in Coconut source)
    "showFloat",  #416 (line in Coconut source)
    "showHFloat",  #417 (line in Coconut source)
    "fromRat",  #418 (line in Coconut source)
    "readInt",  #419 (line in Coconut source)
    "readDec",  #420 (line in Coconut source)
    "readOct",  #421 (line in Coconut source)
    "readHex",  #422 (line in Coconut source)
    "readBin",  #423 (line in Coconut source)
    "readSigned",  #424 (line in Coconut source)
    "readFloat",  #425 (line in Coconut source)
    "lexDigits",  #426 (line in Coconut source)
    "log1p",  #427 (line in Coconut source)
    "expm1",  #428 (line in Coconut source)
    "log1pexp",  #429 (line in Coconut source)
    "log1mexp"]  #430 (line in Coconut source)
