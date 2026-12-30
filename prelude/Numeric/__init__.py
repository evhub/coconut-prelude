#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3d0facc0

# Compiled with Coconut version 3.4.0-post_dev113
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
    _coconut_header_info = ('3.4.0-post_dev113', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        if x >= _Fraction(base)**e:  #108 (line in Coconut source)
            try:  #108 (line in Coconut source)
                _coconut_tre_check_0 = _base_exponent is _coconut_recursive_func_0  #108 (line in Coconut source)
            except _coconut.NameError:  #108 (line in Coconut source)
                _coconut_tre_check_0 = False  #108 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #108 (line in Coconut source)
                (base, x, e,) = (base, x, e + 1,)  #108 (line in Coconut source)
                continue  #108 (line in Coconut source)
            else:  #108 (line in Coconut source)
                return _coconut_tail_call_of(_base_exponent)(base, x, e + 1)  #108 (line in Coconut source)
        if x < _Fraction(base)**(e - 1):  #109 (line in Coconut source)
            try:  #109 (line in Coconut source)
                _coconut_tre_check_0 = _base_exponent is _coconut_recursive_func_0  #109 (line in Coconut source)
            except _coconut.NameError:  #109 (line in Coconut source)
                _coconut_tre_check_0 = False  #109 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #109 (line in Coconut source)
                (base, x, e,) = (base, x, e - 1,)  #109 (line in Coconut source)
                continue  #109 (line in Coconut source)
            else:  #109 (line in Coconut source)
                return _coconut_tail_call_of(_base_exponent)(base, x, e - 1)  #109 (line in Coconut source)
        return e  #107 (line in Coconut source)
        return None  #107 (line in Coconut source)


_coconut_recursive_func_0 = _base_exponent  #107 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_base_exponent)  #107 (line in Coconut source)


def _frac_digits(base: int, x: _Fraction, limit: int) -> list[int]:  #114 (line in Coconut source)
    return ([] if x == 0 or limit == 0  #116 (line in Coconut source)
        else [int(x * base),] + _frac_digits(base, x * base - int(x * base), limit - 1))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_frac_digits)  #114 (line in Coconut source)


if TYPE_CHECKING:  #121 (line in Coconut source)
    def _round_digits(base: int, n: int, even_prev: bool, ds: list[int]) -> (_coconut.typing.Tuple[int, list[int]]):  #121 (line in Coconut source)
        """GHC's roundTo's f: round ds to n digits (after an even digit if even_prev), returning (carry, digits)."""  #121 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((ds,)))  #124 (line in Coconut source)
        if _coconut.isinstance(ds, _coconut.abc.Sequence) and _coconut.len(ds) == 0:  #124 (line in Coconut source)
            return (0, [0,] * n)  #124 (line in Coconut source)
        # round half to even
        _coconut.must_not_be_text(_coconut.matched_text((ds,)))  #126 (line in Coconut source)
        _coconut_case_item_0 = ds  #126 (line in Coconut source)
        if n == 0 and _coconut.bool():  #126 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #126 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 1  #126 (line in Coconut source)
            _coconut_case_x_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #126 (line in Coconut source)
            _coconut_case_rest_0 = _coconut.list(_coconut_case_item_0)[1:]  #130 (line in Coconut source)
            if _coconut_case_x_0 == base // 2 and even_prev and all((r == 0 for r in _coconut_case_rest_0)):  #130 (line in Coconut source)
                return (0, [])  #130 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((ds,)))  #132 (line in Coconut source)
        _coconut_case_item_1 = ds  #132 (line in Coconut source)
        if n == 0 and _coconut.bool():  #132 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #132 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) >= 1  #132 (line in Coconut source)
            _coconut_case_x_1 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #132 (line in Coconut source)
            return (1 if _coconut_case_x_1 >= base // 2 else 0, [])  #132 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((ds,)))  #133 (line in Coconut source)
        if _coconut.isinstance(ds, _coconut.abc.Sequence) and _coconut.len(ds) >= 1:  #133 (line in Coconut source)
            i = ds[0]  # pyright: ignore[reportGeneralTypeIssues]  #133 (line in Coconut source)
            _coconut_case_rest_1 = _coconut.list(ds)[1:]  #133 (line in Coconut source)
            c, rest_digits = _round_digits(base, n - 1, i % 2 == 0, _coconut_case_rest_1)  #134 (line in Coconut source)
            return (1, [0,] + rest_digits) if c + i == base else (0, [c + i,] + rest_digits)  #135 (line in Coconut source)


        raise _coconut.NotImplementedError  #121 (line in Coconut source)
else:  #121 (line in Coconut source)
    @_coconut_match_params('4 base, n, even_prev, ds', {"base": 'int', "n": 'int', "even_prev": 'bool', "ds": 'list[int]', "return": '(_coconut.typing.Tuple[int, list[int]])'})  #121 (line in Coconut source)
    def _round_digits(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #121 (line in Coconut source)
        """GHC's roundTo's f: round ds to n digits (after an even digit if even_prev), returning (carry, digits)."""  #121 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #121 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #121 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #121 (line in Coconut source)
        if not _coconut_match_check_1:  #124 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("n" not in _coconut_match_kwargs):  #124 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[1]  #124 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[3]  #124 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 0):  #124 (line in Coconut source)
                    if not _coconut_match_kwargs:  #124 (line in Coconut source)
                        _coconut_match_check_1 = True  #124 (line in Coconut source)
            if _coconut_match_check_1:  #124 (line in Coconut source)
                n = _coconut_match_set_name_n  #124 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #124 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, n, _, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #124 (line in Coconut source)

                return (0, [0,] * n)  #124 (line in Coconut source)


        if not _coconut_match_check_1:  #126 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("base" not in _coconut_match_kwargs) and ("even_prev" not in _coconut_match_kwargs):  #126 (line in Coconut source)
                if _coconut_match_args[1] == 0:  #126 (line in Coconut source)
                    _coconut_match_set_name_base = _coconut_match_args[0]  #126 (line in Coconut source)
                    _coconut_match_set_name_even_prev = _coconut_match_args[2]  #126 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[3]  #126 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) >= 1):  #126 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #126 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut.list(_coconut_match_temp_5)[1:]  #126 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_6  #126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #126 (line in Coconut source)
                            _coconut_match_check_1 = True  #126 (line in Coconut source)
            if _coconut_match_check_1:  #126 (line in Coconut source)
                base = _coconut_match_set_name_base  #126 (line in Coconut source)
                even_prev = _coconut_match_set_name_even_prev  #126 (line in Coconut source)
                x = _coconut_match_set_name_x  #126 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #126 (line in Coconut source)
                if x == base // 2 and even_prev and all((r == 0 for r in rest)):  #130 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #126 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(base, 0, even_prev, [x] + rest if x == base // 2 and even_prev and all(r == 0 for r in rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #126 (line in Coconut source)

                    return (0, [])  #126 (line in Coconut source)
                else:  #130 (line in Coconut source)
                    _coconut_match_check_1 = False  #126 (line in Coconut source)

        if not _coconut_match_check_1:  #132 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("base" not in _coconut_match_kwargs):  #132 (line in Coconut source)
                if _coconut_match_args[1] == 0:  #132 (line in Coconut source)
                    _coconut_match_set_name_base = _coconut_match_args[0]  #132 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[3]  #132 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) >= 1):  #132 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7[0]  #132 (line in Coconut source)
                        if not _coconut_match_kwargs:  #132 (line in Coconut source)
                            _coconut_match_check_1 = True  #132 (line in Coconut source)
            if _coconut_match_check_1:  #132 (line in Coconut source)
                base = _coconut_match_set_name_base  #132 (line in Coconut source)
                x = _coconut_match_set_name_x  #132 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #132 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(base, 0, _, [x] + _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #132 (line in Coconut source)

                return (1 if x >= base // 2 else 0, [])  #132 (line in Coconut source)

        if not _coconut_match_check_1:  #133 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("base" not in _coconut_match_kwargs) and ("n" not in _coconut_match_kwargs):  #133 (line in Coconut source)
                _coconut_match_set_name_base = _coconut_match_args[0]  #133 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[1]  #133 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[3]  #133 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) >= 1):  #133 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_8[0]  #133 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut.list(_coconut_match_temp_8)[1:]  #133 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_9  #133 (line in Coconut source)
                    if not _coconut_match_kwargs:  #133 (line in Coconut source)
                        _coconut_match_check_1 = True  #133 (line in Coconut source)
            if _coconut_match_check_1:  #133 (line in Coconut source)
                base = _coconut_match_set_name_base  #133 (line in Coconut source)
                n = _coconut_match_set_name_n  #133 (line in Coconut source)
                i = _coconut_match_set_name_i  #133 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #133 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #133 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(base, n, _, [i] + rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #133 (line in Coconut source)

                c, rest_digits = _round_digits(base, n - 1, i % 2 == 0, rest)  #134 (line in Coconut source)
                return (1, [0,] + rest_digits) if c + i == base else (0, [c + i,] + rest_digits)  #135 (line in Coconut source)



        if _coconut_match_check_1 is False:  #121 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _round_digits', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)




def _round_to(base: int, d: int, digits: list[int]) -> (_coconut.typing.Tuple[int, list[int]]):  #138 (line in Coconut source)
    """GHC's roundTo: round digits to d digits, returning (carry, digits)."""  #139 (line in Coconut source)
    _coconut_where_carry_0, _coconut_where_rounded_0 = _round_digits(base, d, True, digits)  #141 (line in Coconut source)


    return (_coconut_where_carry_0, [1,] + _coconut_where_rounded_0 if _coconut_where_carry_0 == 1 else _coconut_where_rounded_0)  #140 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_round_to)  #138 (line in Coconut source)


def _digit_str(ds: _coconut.typing.Iterable[int]) -> str:  #144 (line in Coconut source)
    return "".join(map(intToDigit, ds))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_digit_str)  #144 (line in Coconut source)


def _mk0(s: str) -> str:  #147 (line in Coconut source)
    return s or "0"  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mk0)  #147 (line in Coconut source)


def _is_negative(x: float) -> bool:  #150 (line in Coconut source)
    """Whether x is negative, including -0.0."""  #151 (line in Coconut source)
    return _math.copysign(1.0, x) < 0  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_negative)  #150 (line in Coconut source)


if TYPE_CHECKING:  #155 (line in Coconut source)
    def _show_special(x: float) -> str:  #155 (line in Coconut source)
        """How Haskell shows a NaN or an infinity."""  #155 (line in Coconut source)

        if x != x:  #158 (line in Coconut source)
            return "NaN"  #158 (line in Coconut source)
        if x > 0:  #159 (line in Coconut source)
            return "Infinity"  #159 (line in Coconut source)
        return "-Infinity"  #160 (line in Coconut source)


else:  #155 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'float', "return": 'str'})  #155 (line in Coconut source)
    def _show_special(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #155 (line in Coconut source)
        """How Haskell shows a NaN or an infinity."""  #155 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #155 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #155 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #155 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #155 (line in Coconut source)
        if not _coconut_match_check_2:  #158 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #158 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #158 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #158 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #158 (line in Coconut source)
                if not _coconut_match_kwargs:  #158 (line in Coconut source)
                    _coconut_match_check_2 = True  #158 (line in Coconut source)
            if _coconut_match_check_2:  #158 (line in Coconut source)
                x = _coconut_match_set_name_x  #158 (line in Coconut source)
                if x != x:  #158 (line in Coconut source)

                    return "NaN"  #158 (line in Coconut source)
                else:  #158 (line in Coconut source)
                    _coconut_match_check_2 = False  #158 (line in Coconut source)

        if not _coconut_match_check_2:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #159 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #159 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11  #159 (line in Coconut source)
                if not _coconut_match_kwargs:  #159 (line in Coconut source)
                    _coconut_match_check_2 = True  #159 (line in Coconut source)
            if _coconut_match_check_2:  #159 (line in Coconut source)
                x = _coconut_match_set_name_x  #159 (line in Coconut source)
                if x > 0:  #159 (line in Coconut source)

                    return "Infinity"  #159 (line in Coconut source)
                else:  #159 (line in Coconut source)
                    _coconut_match_check_2 = False  #159 (line in Coconut source)

        if not _coconut_match_check_2:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #160 (line in Coconut source)
            if _coconut_match_args_len == 1:  #160 (line in Coconut source)
                if not _coconut_match_kwargs:  #160 (line in Coconut source)
                    _coconut_match_check_2 = True  #160 (line in Coconut source)
            if _coconut_match_check_2:  #160 (line in Coconut source)

                return "-Infinity"  #160 (line in Coconut source)



        if _coconut_match_check_2 is False:  #155 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_special', _coconut_match_args, _coconut_match_kwargs)  #155 (line in Coconut source)




if TYPE_CHECKING:  #163 (line in Coconut source)
    def _fmt_exponent(digits: list[int], e: int, decs: Maybe[int]) -> str:  #163 (line in Coconut source)
        """The scientific notation for 0.digits * 10^e, with decs digits after the point (all of them for Nothing)."""  #163 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #163 (line in Coconut source)
            if _coconut.isinstance(digits, _coconut.tuple) and _coconut.len(digits) == 1:  #163 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = digits[0]  #163 (line in Coconut source)
                if _coconut_exhaustiveness_field_0 == 0:  #163 (line in Coconut source)
                    if _coconut.isinstance(decs, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(decs, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #163 (line in Coconut source)
                        pass  #163 (line in Coconut source)
                    else:  #163 (line in Coconut source)
                        _coconut.match_must_be_total(decs)  #163 (line in Coconut source)
                else:  #163 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #163 (line in Coconut source)
                    if _coconut.isinstance(decs, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(decs, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #163 (line in Coconut source)
                        pass  #163 (line in Coconut source)
                    else:  #163 (line in Coconut source)
                        _coconut.match_must_be_total(decs)  #163 (line in Coconut source)
            else:  #163 (line in Coconut source)
                _coconut.match_unhandled(digits)  #163 (line in Coconut source)
                if _coconut.isinstance(decs, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(decs, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #163 (line in Coconut source)
                    pass  #163 (line in Coconut source)
                else:  #163 (line in Coconut source)
                    _coconut.match_must_be_total(decs)  #163 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #166 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #167 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #170 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #171 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #174 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #175 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((digits,)))  #166 (line in Coconut source)
        _coconut_case_item_2 = digits  #166 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #166 (line in Coconut source)
        if _coconut.is_instance(decs, _coconut_case_instance_0) and _coconut.bool():  #166 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence)  #166 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 1  #166 (line in Coconut source)
            _coconut_case_item_3 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #166 (line in Coconut source)
            assert _coconut_case_item_3 == 0  #166 (line in Coconut source)
            return "0.0e0"  #166 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #167 (line in Coconut source)
        if _coconut.is_instance(decs, _coconut_case_instance_1):  #167 (line in Coconut source)
            ds = _digit_str(digits)  #168 (line in Coconut source)
            return ds[0] + "." + (ds[1:] or "0") + "e" + str(e - 1)  #169 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((digits,)))  #170 (line in Coconut source)
        _coconut_case_item_4 = digits  #170 (line in Coconut source)
        if _coconut.isinstance(decs, Just) and _coconut.bool():  #170 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence)  #170 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 1  #170 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #170 (line in Coconut source)
            assert _coconut_case_item_5 == 0  #170 (line in Coconut source)
            _coconut_case_n_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(decs))[0]  #170 (line in Coconut source)
            if _coconut_case_n_0 <= 0:  #170 (line in Coconut source)
                return "0e0"  #170 (line in Coconut source)
        if _coconut.isinstance(decs, Just):  #171 (line in Coconut source)
            _coconut_case_n_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(decs))[0]  #171 (line in Coconut source)
            if _coconut_case_n_1 <= 0:  #171 (line in Coconut source)
                ei, rounded = _round_to(10, 1, digits)  #172 (line in Coconut source)
                return _digit_str(rounded[:-1] if ei > 0 else rounded)[0] + "e" + str(e - 1 + ei)  #173 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((digits,)))  #174 (line in Coconut source)
        _coconut_case_item_6 = digits  #174 (line in Coconut source)
        if _coconut.isinstance(decs, Just) and _coconut.bool():  #174 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence)  #174 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 1  #174 (line in Coconut source)
            _coconut_case_item_7 = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #174 (line in Coconut source)
            assert _coconut_case_item_7 == 0  #174 (line in Coconut source)
            _coconut_case_n_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(decs))[0]  #174 (line in Coconut source)
            return "0." + "0" * _coconut_case_n_2 + "e0"  #174 (line in Coconut source)
        if _coconut.isinstance(decs, Just):  #175 (line in Coconut source)
            _coconut_case_n_3 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(decs))[0]  #175 (line in Coconut source)
            ei1, rounded1 = _round_to(10, _coconut_case_n_3 + 1, digits)  #176 (line in Coconut source)
            ds1 = _digit_str(rounded1[:-1] if ei1 > 0 else rounded1)  #177 (line in Coconut source)
            return ds1[0] + "." + ds1[1:] + "e" + str(e - 1 + ei1)  #178 (line in Coconut source)


        raise _coconut.NotImplementedError  #163 (line in Coconut source)
else:  #163 (line in Coconut source)
    @_coconut_match_params('3 digits, e, decs', {"digits": 'list[int]', "e": 'int', "decs": 'Maybe[int]', "return": 'str'})  #163 (line in Coconut source)
    def _fmt_exponent(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #163 (line in Coconut source)
        """The scientific notation for 0.digits * 10^e, with decs digits after the point (all of them for Nothing)."""  #163 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #163 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #163 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #163 (line in Coconut source)
        if not _coconut_match_check_3:  #166 (line in Coconut source)
            if _coconut_match_args_len == 3:  #166 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #166 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2]  #166 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 1) and (_coconut_match_temp_12[0] == 0) and (_coconut.isinstance(_coconut_match_temp_13, Nothing)):  #166 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #166 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #166 (line in Coconut source)
                        if not _coconut_match_kwargs:  #166 (line in Coconut source)
                            _coconut_match_check_3 = True  #166 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #166 (line in Coconut source)
                        _coconut_match_check_3 = None  #166 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_13, Nothing, 'Nothing', 0, ())  #166 (line in Coconut source)
            if _coconut_match_check_3:  #166 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #166 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([0], _, Nothing())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #166 (line in Coconut source)

                return "0.0e0"  #166 (line in Coconut source)

        if not _coconut_match_check_3:  #167 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("digits" not in _coconut_match_kwargs) and ("e" not in _coconut_match_kwargs):  #167 (line in Coconut source)
                _coconut_match_set_name_digits = _coconut_match_args[0]  #167 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_args[1]  #167 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2]  #167 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Nothing):  #167 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #167 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #167 (line in Coconut source)
                        if not _coconut_match_kwargs:  #167 (line in Coconut source)
                            _coconut_match_check_3 = True  #167 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #167 (line in Coconut source)
                        _coconut_match_check_3 = None  #167 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_15, Nothing, 'Nothing', 0, ())  #167 (line in Coconut source)
            if _coconut_match_check_3:  #167 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #167 (line in Coconut source)
                e = _coconut_match_set_name_e  #167 (line in Coconut source)

                ds = _digit_str(digits)  #168 (line in Coconut source)
                return ds[0] + "." + (ds[1:] or "0") + "e" + str(e - 1)  #169 (line in Coconut source)

        if not _coconut_match_check_3:  #170 (line in Coconut source)
            if _coconut_match_args_len == 3:  #170 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #170 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2]  #170 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 1) and (_coconut_match_temp_17[0] == 0) and (_coconut.isinstance(_coconut_match_temp_18, Just)):  #170 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Just, 'Just', 1)  # type: _coconut_matched_fields  #170 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #170 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_19[0]  #170 (line in Coconut source)
                        if not _coconut_match_kwargs:  #170 (line in Coconut source)
                            _coconut_match_check_3 = True  #170 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #170 (line in Coconut source)
                        _coconut_match_check_3 = None  #170 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_18, Just, 'Just', 1, ())  #170 (line in Coconut source)
            if _coconut_match_check_3:  #170 (line in Coconut source)
                n = _coconut_match_set_name_n  #170 (line in Coconut source)
                if n <= 0:  #170 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #170 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([0], _, Just(n) if n <= 0)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #170 (line in Coconut source)

                    return "0e0"  #170 (line in Coconut source)
                else:  #170 (line in Coconut source)
                    _coconut_match_check_3 = False  #170 (line in Coconut source)

        if not _coconut_match_check_3:  #171 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("digits" not in _coconut_match_kwargs) and ("e" not in _coconut_match_kwargs):  #171 (line in Coconut source)
                _coconut_match_set_name_digits = _coconut_match_args[0]  #171 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_args[1]  #171 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2]  #171 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Just):  #171 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Just, 'Just', 1)  # type: _coconut_matched_fields  #171 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #171 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_21[0]  #171 (line in Coconut source)
                        if not _coconut_match_kwargs:  #171 (line in Coconut source)
                            _coconut_match_check_3 = True  #171 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #171 (line in Coconut source)
                        _coconut_match_check_3 = None  #171 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_20, Just, 'Just', 1, ())  #171 (line in Coconut source)
            if _coconut_match_check_3:  #171 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #171 (line in Coconut source)
                e = _coconut_match_set_name_e  #171 (line in Coconut source)
                n = _coconut_match_set_name_n  #171 (line in Coconut source)
                if n <= 0:  #171 (line in Coconut source)

                    ei, rounded = _round_to(10, 1, digits)  #172 (line in Coconut source)
                    return _digit_str(rounded[:-1] if ei > 0 else rounded)[0] + "e" + str(e - 1 + ei)  #173 (line in Coconut source)
                else:  #171 (line in Coconut source)
                    _coconut_match_check_3 = False  #171 (line in Coconut source)

        if not _coconut_match_check_3:  #174 (line in Coconut source)
            if _coconut_match_args_len == 3:  #174 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #174 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2]  #174 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_22) == 1) and (_coconut_match_temp_22[0] == 0) and (_coconut.isinstance(_coconut_match_temp_23, Just)):  #174 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, Just, 'Just', 1)  # type: _coconut_matched_fields  #174 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #174 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_24[0]  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_3 = True  #174 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #174 (line in Coconut source)
                        _coconut_match_check_3 = None  #174 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_23, Just, 'Just', 1, ())  #174 (line in Coconut source)
            if _coconut_match_check_3:  #174 (line in Coconut source)
                n = _coconut_match_set_name_n  #174 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #174 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([0], _, Just(n))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #174 (line in Coconut source)

                return "0." + "0" * n + "e0"  #174 (line in Coconut source)

        if not _coconut_match_check_3:  #175 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("digits" not in _coconut_match_kwargs) and ("e" not in _coconut_match_kwargs):  #175 (line in Coconut source)
                _coconut_match_set_name_digits = _coconut_match_args[0]  #175 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_args[1]  #175 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2]  #175 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, Just):  #175 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, Just, 'Just', 1)  # type: _coconut_matched_fields  #175 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #175 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_26[0]  #175 (line in Coconut source)
                        if not _coconut_match_kwargs:  #175 (line in Coconut source)
                            _coconut_match_check_3 = True  #175 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #175 (line in Coconut source)
                        _coconut_match_check_3 = None  #175 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_25, Just, 'Just', 1, ())  #175 (line in Coconut source)
            if _coconut_match_check_3:  #175 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #175 (line in Coconut source)
                e = _coconut_match_set_name_e  #175 (line in Coconut source)
                n = _coconut_match_set_name_n  #175 (line in Coconut source)

                ei1, rounded1 = _round_to(10, n + 1, digits)  #176 (line in Coconut source)
                ds1 = _digit_str(rounded1[:-1] if ei1 > 0 else rounded1)  #177 (line in Coconut source)
                return ds1[0] + "." + ds1[1:] + "e" + str(e - 1 + ei1)  #178 (line in Coconut source)



        if not _coconut_match_check_3:  #163 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fmt_exponent', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_0)  #163 (line in Coconut source)




if TYPE_CHECKING:  #181 (line in Coconut source)
    def _fmt_fixed(digits: list[int], e: int, decs: Maybe[int]) -> str:  #181 (line in Coconut source)
        """The fixed notation for 0.digits * 10^e, with decs digits after the point (all of them for Nothing)."""  #181 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #181 (line in Coconut source)
            if _coconut.isinstance(decs, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(decs, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #181 (line in Coconut source)
                pass  #181 (line in Coconut source)
            else:  #181 (line in Coconut source)
                _coconut.match_must_be_total(decs)  #181 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #184 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #185 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #188 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #192 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #184 (line in Coconut source)
        if _coconut.is_instance(decs, _coconut_case_instance_2):  #184 (line in Coconut source)
            if e <= 0:  #184 (line in Coconut source)
                return "0." + "0" * -e + _digit_str(digits)  #184 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #185 (line in Coconut source)
        if _coconut.is_instance(decs, _coconut_case_instance_3):  #185 (line in Coconut source)
            ds = _digit_str(digits)  #186 (line in Coconut source)
            return _mk0(ds[:e].ljust(e, "0")) + "." + _mk0(ds[e:])  #187 (line in Coconut source)
        if _coconut.isinstance(decs, Just):  #188 (line in Coconut source)
            _coconut_case_n_4 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(decs))[0]  #188 (line in Coconut source)
            if e >= 0:  #188 (line in Coconut source)
                ei, rounded = _round_to(10, max(_coconut_case_n_4, 0) + e, digits)  #189 (line in Coconut source)
                ds1 = _digit_str(rounded)  #190 (line in Coconut source)
                return _mk0(ds1[:e + ei]) + ("." + ds1[e + ei:] if ds1[e + ei:] else "")  #191 (line in Coconut source)
        if _coconut.isinstance(decs, Just):  #192 (line in Coconut source)
            _coconut_case_n_5 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(decs))[0]  #192 (line in Coconut source)
            ei2, rounded2 = _round_to(10, max(_coconut_case_n_5, 0), [0,] * -e + digits)  #193 (line in Coconut source)
            ds2 = _digit_str(rounded2 if ei2 > 0 else [0,] + rounded2)  #194 (line in Coconut source)
            return ds2[0] + ("." + ds2[1:] if ds2[1:] else "")  #195 (line in Coconut source)


        raise _coconut.NotImplementedError  #181 (line in Coconut source)
else:  #181 (line in Coconut source)
    @_coconut_match_params('3 digits, e, decs', {"digits": 'list[int]', "e": 'int', "decs": 'Maybe[int]', "return": 'str'})  #181 (line in Coconut source)
    def _fmt_fixed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #181 (line in Coconut source)
        """The fixed notation for 0.digits * 10^e, with decs digits after the point (all of them for Nothing)."""  #181 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #181 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #181 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #181 (line in Coconut source)
        if not _coconut_match_check_4:  #184 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("digits" not in _coconut_match_kwargs) and ("e" not in _coconut_match_kwargs):  #184 (line in Coconut source)
                _coconut_match_set_name_digits = _coconut_match_args[0]  #184 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_args[1]  #184 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[2]  #184 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Nothing):  #184 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #184 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #184 (line in Coconut source)
                        if not _coconut_match_kwargs:  #184 (line in Coconut source)
                            _coconut_match_check_4 = True  #184 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #184 (line in Coconut source)
                        _coconut_match_check_4 = None  #184 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_27, Nothing, 'Nothing', 0, ())  #184 (line in Coconut source)
            if _coconut_match_check_4:  #184 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #184 (line in Coconut source)
                e = _coconut_match_set_name_e  #184 (line in Coconut source)
                if e <= 0:  #184 (line in Coconut source)

                    return "0." + "0" * -e + _digit_str(digits)  #184 (line in Coconut source)
                else:  #184 (line in Coconut source)
                    _coconut_match_check_4 = False  #184 (line in Coconut source)

        if not _coconut_match_check_4:  #185 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("digits" not in _coconut_match_kwargs) and ("e" not in _coconut_match_kwargs):  #185 (line in Coconut source)
                _coconut_match_set_name_digits = _coconut_match_args[0]  #185 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_args[1]  #185 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2]  #185 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Nothing):  #185 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #185 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #185 (line in Coconut source)
                        if not _coconut_match_kwargs:  #185 (line in Coconut source)
                            _coconut_match_check_4 = True  #185 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #185 (line in Coconut source)
                        _coconut_match_check_4 = None  #185 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_29, Nothing, 'Nothing', 0, ())  #185 (line in Coconut source)
            if _coconut_match_check_4:  #185 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #185 (line in Coconut source)
                e = _coconut_match_set_name_e  #185 (line in Coconut source)

                ds = _digit_str(digits)  #186 (line in Coconut source)
                return _mk0(ds[:e].ljust(e, "0")) + "." + _mk0(ds[e:])  #187 (line in Coconut source)

        if not _coconut_match_check_4:  #188 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("digits" not in _coconut_match_kwargs) and ("e" not in _coconut_match_kwargs):  #188 (line in Coconut source)
                _coconut_match_set_name_digits = _coconut_match_args[0]  #188 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_args[1]  #188 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2]  #188 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Just):  #188 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Just, 'Just', 1)  # type: _coconut_matched_fields  #188 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #188 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_32[0]  #188 (line in Coconut source)
                        if not _coconut_match_kwargs:  #188 (line in Coconut source)
                            _coconut_match_check_4 = True  #188 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #188 (line in Coconut source)
                        _coconut_match_check_4 = None  #188 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_31, Just, 'Just', 1, ())  #188 (line in Coconut source)
            if _coconut_match_check_4:  #188 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #188 (line in Coconut source)
                e = _coconut_match_set_name_e  #188 (line in Coconut source)
                n = _coconut_match_set_name_n  #188 (line in Coconut source)
                if e >= 0:  #188 (line in Coconut source)

                    ei, rounded = _round_to(10, max(n, 0) + e, digits)  #189 (line in Coconut source)
                    ds1 = _digit_str(rounded)  #190 (line in Coconut source)
                    return _mk0(ds1[:e + ei]) + ("." + ds1[e + ei:] if ds1[e + ei:] else "")  #191 (line in Coconut source)
                else:  #188 (line in Coconut source)
                    _coconut_match_check_4 = False  #188 (line in Coconut source)

        if not _coconut_match_check_4:  #192 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("digits" not in _coconut_match_kwargs) and ("e" not in _coconut_match_kwargs):  #192 (line in Coconut source)
                _coconut_match_set_name_digits = _coconut_match_args[0]  #192 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_args[1]  #192 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2]  #192 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Just):  #192 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Just, 'Just', 1)  # type: _coconut_matched_fields  #192 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #192 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_34[0]  #192 (line in Coconut source)
                        if not _coconut_match_kwargs:  #192 (line in Coconut source)
                            _coconut_match_check_4 = True  #192 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #192 (line in Coconut source)
                        _coconut_match_check_4 = None  #192 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_33, Just, 'Just', 1, ())  #192 (line in Coconut source)
            if _coconut_match_check_4:  #192 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #192 (line in Coconut source)
                e = _coconut_match_set_name_e  #192 (line in Coconut source)
                n = _coconut_match_set_name_n  #192 (line in Coconut source)

                ei2, rounded2 = _round_to(10, max(n, 0), [0,] * -e + digits)  #193 (line in Coconut source)
                ds2 = _digit_str(rounded2 if ei2 > 0 else [0,] + rounded2)  #194 (line in Coconut source)
                return ds2[0] + ("." + ds2[1:] if ds2[1:] else "")  #195 (line in Coconut source)



        if not _coconut_match_check_4:  #181 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fmt_fixed', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_1)  #181 (line in Coconut source)




if TYPE_CHECKING:  #198 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    def _format_real_float(fmt: str, decs: Maybe[int], alt: bool, x: float) -> str:  #198 (line in Coconut source)
        """Format x in fmt ("exponent", "fixed", or "generic"), with decs digits after the point, and always a point if alt."""  #198 (line in Coconut source)

        if not _math.isfinite(x):  #201 (line in Coconut source)
            return _show_special(x)  #201 (line in Coconut source)
        if _coconut.bool():  #202 (line in Coconut source)
            _coconut_case_x_2 = x  #202 (line in Coconut source)
            return "-" + _format_real_float(fmt, decs, alt, -_coconut_case_x_2)  #202 (line in Coconut source)
        if fmt == "generic":  #203 (line in Coconut source)
            return _format_real_float(  #203 (line in Coconut source)
                "exponent" if x < 0.1 or x >= 10**7 else "fixed", decs, alt, x)  #204 (line in Coconut source)
        if fmt == "exponent":  #206 (line in Coconut source)
            return _fmt_exponent(*floatToDigits(10, x), decs)  #206 (line in Coconut source)
        fixed = _fmt_fixed(*floatToDigits(10, x), decs)  #208 (line in Coconut source)
        return fixed + "." if alt and "." not in fixed else fixed  #209 (line in Coconut source)


else:  #198 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    @_coconut_match_params('0 fmt, decs, alt, x', {"fmt": 'str', "decs": 'Maybe[int]', "alt": 'bool', "x": 'float', "return": 'str'})  #198 (line in Coconut source)
    def _format_real_float(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #198 (line in Coconut source)
        """Format x in fmt ("exponent", "fixed", or "generic"), with decs digits after the point, and always a point if alt."""  #198 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #198 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #198 (line in Coconut source)
        while True:  #198 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #198 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #198 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #198 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #198 (line in Coconut source)
            if not _coconut_match_check_5:  #201 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #201 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #201 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #201 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_35  #201 (line in Coconut source)
                    if not _coconut_match_kwargs:  #201 (line in Coconut source)
                        _coconut_match_check_5 = True  #201 (line in Coconut source)
                if _coconut_match_check_5:  #201 (line in Coconut source)
                    x = _coconut_match_set_name_x  #201 (line in Coconut source)
                    if not _math.isfinite(x):  #201 (line in Coconut source)

                        return _coconut_tail_call_of(_show_special)(x)  #201 (line in Coconut source)
                    else:  #201 (line in Coconut source)
                        _coconut_match_check_5 = False  #201 (line in Coconut source)

            if not _coconut_match_check_5:  #202 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #202 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("decs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("alt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #202 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #202 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("decs")  #202 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("alt")  #202 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #202 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_temp_36  #202 (line in Coconut source)
                    _coconut_match_set_name_decs = _coconut_match_temp_37  #202 (line in Coconut source)
                    _coconut_match_set_name_alt = _coconut_match_temp_38  #202 (line in Coconut source)
                    if (_is_negative)(_coconut_match_temp_39):  #202 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_39  #202 (line in Coconut source)
                        if not _coconut_match_kwargs:  #202 (line in Coconut source)
                            _coconut_match_check_5 = True  #202 (line in Coconut source)
                if _coconut_match_check_5:  #202 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #202 (line in Coconut source)
                    decs = _coconut_match_set_name_decs  #202 (line in Coconut source)
                    alt = _coconut_match_set_name_alt  #202 (line in Coconut source)
                    x = _coconut_match_set_name_x  #202 (line in Coconut source)

                    return "-" + _format_real_float(fmt, decs, alt, -x)  #202 (line in Coconut source)

            if not _coconut_match_check_5:  #203 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #203 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("decs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("alt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #203 (line in Coconut source)
                    if _coconut_match_args[0] == "generic":  #203 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("decs")  #203 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("alt")  #203 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #203 (line in Coconut source)
                        _coconut_match_set_name_decs = _coconut_match_temp_40  #203 (line in Coconut source)
                        _coconut_match_set_name_alt = _coconut_match_temp_41  #203 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_42  #203 (line in Coconut source)
                        if not _coconut_match_kwargs:  #203 (line in Coconut source)
                            _coconut_match_check_5 = True  #203 (line in Coconut source)
                if _coconut_match_check_5:  #203 (line in Coconut source)
                    decs = _coconut_match_set_name_decs  #203 (line in Coconut source)
                    alt = _coconut_match_set_name_alt  #203 (line in Coconut source)
                    x = _coconut_match_set_name_x  #203 (line in Coconut source)

                    try:  #203 (line in Coconut source)
                        _coconut_tre_check_0 = _format_real_float is _coconut_recursive_func_1  #203 (line in Coconut source)
                    except _coconut.NameError:  #203 (line in Coconut source)
                        _coconut_tre_check_0 = False  #203 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #203 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(  #203 (line in Coconut source)
                            "exponent" if x < 0.1 or x >= 10**7 else "fixed", decs, alt, x)  #204 (line in Coconut source)
                        continue  #203 (line in Coconut source)
                    else:  #203 (line in Coconut source)
                        return _coconut_tail_call_of(_format_real_float)(  #203 (line in Coconut source)
                            "exponent" if x < 0.1 or x >= 10**7 else "fixed", decs, alt, x)  #204 (line in Coconut source)


            if not _coconut_match_check_5:  #206 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #206 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("decs" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #206 (line in Coconut source)
                    if _coconut_match_args[0] == "exponent":  #206 (line in Coconut source)
                        _coconut_match_set_name_decs = _coconut_match_args[1]  #206 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #206 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_43  #206 (line in Coconut source)
                        if not _coconut_match_kwargs:  #206 (line in Coconut source)
                            _coconut_match_check_5 = True  #206 (line in Coconut source)
                if _coconut_match_check_5:  #206 (line in Coconut source)
                    decs = _coconut_match_set_name_decs  #206 (line in Coconut source)
                    x = _coconut_match_set_name_x  #206 (line in Coconut source)

                    return _coconut_tail_call_of(_fmt_exponent)(*floatToDigits(10, x), decs)  #206 (line in Coconut source)

            if not _coconut_match_check_5:  #207 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #207 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("decs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("alt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #207 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("decs")  #207 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("alt")  #207 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #207 (line in Coconut source)
                    _coconut_match_set_name_decs = _coconut_match_temp_44  #207 (line in Coconut source)
                    _coconut_match_set_name_alt = _coconut_match_temp_45  #207 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_46  #207 (line in Coconut source)
                    if not _coconut_match_kwargs:  #207 (line in Coconut source)
                        _coconut_match_check_5 = True  #207 (line in Coconut source)
                if _coconut_match_check_5:  #207 (line in Coconut source)
                    decs = _coconut_match_set_name_decs  #207 (line in Coconut source)
                    alt = _coconut_match_set_name_alt  #207 (line in Coconut source)
                    x = _coconut_match_set_name_x  #207 (line in Coconut source)

                    fixed = _fmt_fixed(*floatToDigits(10, x), decs)  #208 (line in Coconut source)
                    return fixed + "." if alt and "." not in fixed else fixed  #209 (line in Coconut source)



            if _coconut_match_check_5 is False:  #198 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _format_real_float', _coconut_match_args, _coconut_match_kwargs)  #198 (line in Coconut source)
            return None  #198 (line in Coconut source)

    _coconut_recursive_func_1 = _format_real_float  #198 (line in Coconut source)



def showEFloat(decs: Maybe[int], x: float) -> ShowS:  #212 (line in Coconut source)
    """
    showEFloat :: RealFloat a => Maybe Int -> a -> ShowS
    -- scientific notation with decs digits after the decimal point (all
    --  needed digits for Nothing); e.g. showEFloat(Just(2), 1234.5)("")
    --  == "1.23e3"
    """  #218 (line in Coconut source)
    return lambda s: _format_real_float("exponent", decs, False, float(x)) + s  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showEFloat)  #212 (line in Coconut source)


def showFFloat(decs: Maybe[int], x: float) -> ShowS:  #222 (line in Coconut source)
    """
    showFFloat :: RealFloat a => Maybe Int -> a -> ShowS
    -- fixed notation with decs digits after the decimal point (all needed
    --  digits for Nothing); e.g. showFFloat(Just(2), 3.14159)("") == "3.14"
    """  #227 (line in Coconut source)
    return lambda s: _format_real_float("fixed", decs, False, float(x)) + s  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showFFloat)  #222 (line in Coconut source)


def showGFloat(decs: Maybe[int], x: float) -> ShowS:  #231 (line in Coconut source)
    """
    showGFloat :: RealFloat a => Maybe Int -> a -> ShowS
    -- fixed notation for 0.1 <= |x| < 10^7, and scientific otherwise
    """  #235 (line in Coconut source)
    return lambda s: _format_real_float("generic", decs, False, float(x)) + s  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showGFloat)  #231 (line in Coconut source)


def showFFloatAlt(decs: Maybe[int], x: float) -> ShowS:  #239 (line in Coconut source)
    """
    showFFloatAlt :: RealFloat a => Maybe Int -> a -> ShowS
    -- like showFFloat, but always includes a decimal point
    """  #243 (line in Coconut source)
    return lambda s: _format_real_float("fixed", decs, True, float(x)) + s  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showFFloatAlt)  #239 (line in Coconut source)


def showGFloatAlt(decs: Maybe[int], x: float) -> ShowS:  #247 (line in Coconut source)
    """
    showGFloatAlt :: RealFloat a => Maybe Int -> a -> ShowS
    -- like showGFloat, but always includes a decimal point
    """  #251 (line in Coconut source)
    return lambda s: _format_real_float("generic", decs, True, float(x)) + s  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showGFloatAlt)  #247 (line in Coconut source)


def showFloat(x: float) -> ShowS:  #255 (line in Coconut source)
    """
    showFloat :: RealFloat a => a -> ShowS
    -- the same format as show (but without parentheses for negatives)
    """  #259 (line in Coconut source)
    return lambda s: _showFloat_str(float(x)) + s  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showFloat)  #255 (line in Coconut source)


def showHFloat(x: float) -> ShowS:  #263 (line in Coconut source)
    """
    showHFloat :: RealFloat a => a -> ShowS
    -- hexadecimal floating point (e.g. showHFloat(-0.5)("") == "-0x1p-1")
    """  #267 (line in Coconut source)
    return lambda s: _hfloat(float(x)) + s  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showHFloat)  #263 (line in Coconut source)


if TYPE_CHECKING:  #271 (line in Coconut source)
    @_coconut_tco  #271 (line in Coconut source)
    def _hfloat(x: float) -> str:  #271 (line in Coconut source)

        if not _math.isfinite(x):  #273 (line in Coconut source)
            return _show_special(x)  #273 (line in Coconut source)
        if _coconut.bool():  #274 (line in Coconut source)
            _coconut_case_x_3 = x  #274 (line in Coconut source)
            return "-" + _hfloat(-_coconut_case_x_3)  #274 (line in Coconut source)
        if x == 0:  #275 (line in Coconut source)
            return "0x0p+0"  #275 (line in Coconut source)
        mant, exp = x.hex()[2:].split("p")  # e.g. "1.8000000000000p+1"  #277 (line in Coconut source)
        lead, _, frac = mant.partition(".")  #278 (line in Coconut source)
        frac_stripped = frac.rstrip("0")  #279 (line in Coconut source)
        return (  #280 (line in Coconut source)
            "0x"  #281 (line in Coconut source)
            + lead  #282 (line in Coconut source)
            + ("." + frac_stripped if frac_stripped else "")  #283 (line in Coconut source)
            + "p"  #284 (line in Coconut source)
            + str(int(exp)))  #285 (line in Coconut source)


else:  #271 (line in Coconut source)
    @_coconut_tco  #271 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'float', "return": 'str'})  #271 (line in Coconut source)
    def _hfloat(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #271 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #271 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #271 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #271 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #271 (line in Coconut source)
        if not _coconut_match_check_6:  #273 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #273 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #273 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #273 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_47  #273 (line in Coconut source)
                if not _coconut_match_kwargs:  #273 (line in Coconut source)
                    _coconut_match_check_6 = True  #273 (line in Coconut source)
            if _coconut_match_check_6:  #273 (line in Coconut source)
                x = _coconut_match_set_name_x  #273 (line in Coconut source)
                if not _math.isfinite(x):  #273 (line in Coconut source)

                    return _coconut_tail_call_of(_show_special)(x)  #273 (line in Coconut source)
                else:  #273 (line in Coconut source)
                    _coconut_match_check_6 = False  #273 (line in Coconut source)

        if not _coconut_match_check_6:  #274 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #274 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #274 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #274 (line in Coconut source)
                if (_is_negative)(_coconut_match_temp_48):  #274 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_48  #274 (line in Coconut source)
                    if not _coconut_match_kwargs:  #274 (line in Coconut source)
                        _coconut_match_check_6 = True  #274 (line in Coconut source)
            if _coconut_match_check_6:  #274 (line in Coconut source)
                x = _coconut_match_set_name_x  #274 (line in Coconut source)

                return "-" + _hfloat(-x)  #274 (line in Coconut source)

        if not _coconut_match_check_6:  #275 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #275 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #275 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #275 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_49  #275 (line in Coconut source)
                if not _coconut_match_kwargs:  #275 (line in Coconut source)
                    _coconut_match_check_6 = True  #275 (line in Coconut source)
            if _coconut_match_check_6:  #275 (line in Coconut source)
                x = _coconut_match_set_name_x  #275 (line in Coconut source)
                if x == 0:  #275 (line in Coconut source)

                    return "0x0p+0"  #275 (line in Coconut source)
                else:  #275 (line in Coconut source)
                    _coconut_match_check_6 = False  #275 (line in Coconut source)

        if not _coconut_match_check_6:  #276 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #276 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #276 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #276 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_50  #276 (line in Coconut source)
                if not _coconut_match_kwargs:  #276 (line in Coconut source)
                    _coconut_match_check_6 = True  #276 (line in Coconut source)
            if _coconut_match_check_6:  #276 (line in Coconut source)
                x = _coconut_match_set_name_x  #276 (line in Coconut source)

                mant, exp = x.hex()[2:].split("p")  # e.g. "1.8000000000000p+1"  #277 (line in Coconut source)
                lead, _, frac = mant.partition(".")  #278 (line in Coconut source)
                frac_stripped = frac.rstrip("0")  #279 (line in Coconut source)
                return ("0x"  #281 (line in Coconut source)
                    + lead  #282 (line in Coconut source)
                    + ("." + frac_stripped if frac_stripped else "")  #283 (line in Coconut source)
                    + "p"  #284 (line in Coconut source)
                    + str(int(exp)))  #285 (line in Coconut source)



        if _coconut_match_check_6 is False:  #271 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _hfloat', _coconut_match_args, _coconut_match_kwargs)  #271 (line in Coconut source)




def fromRat(x: _Fraction) -> float:  #289 (line in Coconut source)
    """
    fromRat :: RealFloat a => Rational -> a
    """  #292 (line in Coconut source)
    return float(x)  #293 (line in Coconut source)


# Reading numbers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRat)  #289 (line in Coconut source)


def readInt(  #299 (line in Coconut source)
    base: int,  #300 (line in Coconut source)
    is_digit: _coconut.typing.Callable[[str], bool],  #301 (line in Coconut source)
    digit_value: _coconut.typing.Callable[[str], int],  #302 (line in Coconut source)
    s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[int, str])]:  #303 (line in Coconut source)
    """
    readInt :: Num a => a -> (Char -> Bool) -> (Char -> Int) -> ReadS a
    """  #307 (line in Coconut source)
    n = next((i for i, c in enumerate(s) if not is_digit(c)), len(s))  #308 (line in Coconut source)
    if n == 0:  #309 (line in Coconut source)
        return []  #310 (line in Coconut source)
    return [((reduce)(lambda acc, c: acc * base + digit_value(c), s[:n], 0), s[n:]),]  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readInt)  #299 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def readDec(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[int, str])]:  #314 (line in Coconut source)
    """
    readDec :: (Eq a, Num a) => ReadS a
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of(readInt)(10, isDigit, digitToInt, s)  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readDec)  #314 (line in Coconut source)


@_coconut_tco  #321 (line in Coconut source)
def readOct(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[int, str])]:  #321 (line in Coconut source)
    """
    readOct :: (Eq a, Num a) => ReadS a
    """  #324 (line in Coconut source)
    return _coconut_tail_call_of(readInt)(8, isOctDigit, digitToInt, s)  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readOct)  #321 (line in Coconut source)


@_coconut_tco  #328 (line in Coconut source)
def readHex(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[int, str])]:  #328 (line in Coconut source)
    """
    readHex :: (Eq a, Num a) => ReadS a
    -- e.g. readHex("ff rest") == [(255, " rest")]
    """  #332 (line in Coconut source)
    return _coconut_tail_call_of(readInt)(16, isHexDigit, digitToInt, s)  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readHex)  #328 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def readBin(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[int, str])]:  #336 (line in Coconut source)
    """
    readBin :: (Eq a, Num a) => ReadS a
    """  #339 (line in Coconut source)
    return _coconut_tail_call_of(readInt)(2, lambda c: c in "01", digitToInt, s)  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readBin)  #336 (line in Coconut source)


def readSigned(read_pos: _coconut.typing.Callable[[str], _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]]) -> _coconut.typing.Callable[[str], _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]]:  #343 (line in Coconut source)
    """
    readSigned :: Real a => ReadS a -> ReadS a
    """  #346 (line in Coconut source)

    @_coconut_tco  #348 (line in Coconut source)
    def go(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #348 (line in Coconut source)
        stripped = s.lstrip()  #349 (line in Coconut source)
        if stripped.startswith("-"):  #350 (line in Coconut source)
            return [(-x, t) for x, t in read_pos(stripped[1:].lstrip())]  #351 (line in Coconut source)
        return _coconut_tail_call_of(read_pos)(stripped)  #352 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "T": lambda: T})  #348 (line in Coconut source)


    return go  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readSigned)  #343 (line in Coconut source)


def readFloat(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[float, str])]:  #357 (line in Coconut source)
    """
    readFloat :: RealFrac a => ReadS a
    -- reads an unsigned decimal number (or NaN/Infinity) as a float
    """  #361 (line in Coconut source)
    return [  #362 (line in Coconut source)
        (float(x), t)  #363 (line in Coconut source)
        for x, t in readsPrec(11, s)  #364 (line in Coconut source)
        if (isinstance)(x, (int, float)) and not (isinstance)(x, bool) and x >= 0]  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFloat)  #357 (line in Coconut source)


@_coconut_tco  #369 (line in Coconut source)
def log1p(x: float) -> float:  #369 (line in Coconut source)
    """
    log1p :: Floating a => a -> a
    -- log(1 + x), accurate for x near 0
    """  #373 (line in Coconut source)
    return _coconut_tail_call_of(_math.log1p)(x)  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(log1p)  #369 (line in Coconut source)


@_coconut_tco  #377 (line in Coconut source)
def expm1(x: float) -> float:  #377 (line in Coconut source)
    """
    expm1 :: Floating a => a -> a
    -- exp(x) - 1, accurate for x near 0
    """  #381 (line in Coconut source)
    return _coconut_tail_call_of(_math.expm1)(x)  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expm1)  #377 (line in Coconut source)


@_coconut_tco  #385 (line in Coconut source)
def log1pexp(x: float) -> float:  #385 (line in Coconut source)
    """
    log1pexp :: Floating a => a -> a
    -- log(1 + exp(x))
    """  #389 (line in Coconut source)
    if x <= 0:  #390 (line in Coconut source)
        return _coconut_tail_call_of(_math.log1p)(_math.exp(x))  #390 (line in Coconut source)
    return x + _math.log1p(_math.exp(-x))  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(log1pexp)  #385 (line in Coconut source)


@_coconut_tco  #393 (line in Coconut source)
def log1mexp(x: float) -> float:  #393 (line in Coconut source)
    """
    log1mexp :: Floating a => a -> a
    -- log(1 - exp(x)), for x < 0
    """  #397 (line in Coconut source)
    if x > -_math.log(2):  #398 (line in Coconut source)
        return _coconut_tail_call_of(_math.log)(-_math.expm1(x))  #398 (line in Coconut source)
    return _coconut_tail_call_of(_math.log1p)(-_math.exp(x))  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(log1mexp)  #393 (line in Coconut source)


__all__ = [  #401 (line in Coconut source)
    "showSigned",  #402 (line in Coconut source)
    "showIntAtBase",  #403 (line in Coconut source)
    "showInt",  #404 (line in Coconut source)
    "showHex",  #405 (line in Coconut source)
    "showOct",  #406 (line in Coconut source)
    "showBin",  #407 (line in Coconut source)
    "floatToDigits",  #408 (line in Coconut source)
    "showEFloat",  #409 (line in Coconut source)
    "showFFloat",  #410 (line in Coconut source)
    "showGFloat",  #411 (line in Coconut source)
    "showFFloatAlt",  #412 (line in Coconut source)
    "showGFloatAlt",  #413 (line in Coconut source)
    "showFloat",  #414 (line in Coconut source)
    "showHFloat",  #415 (line in Coconut source)
    "fromRat",  #416 (line in Coconut source)
    "readInt",  #417 (line in Coconut source)
    "readDec",  #418 (line in Coconut source)
    "readOct",  #419 (line in Coconut source)
    "readHex",  #420 (line in Coconut source)
    "readBin",  #421 (line in Coconut source)
    "readSigned",  #422 (line in Coconut source)
    "readFloat",  #423 (line in Coconut source)
    "lexDigits",  #424 (line in Coconut source)
    "log1p",  #425 (line in Coconut source)
    "expm1",  #426 (line in Coconut source)
    "log1pexp",  #427 (line in Coconut source)
    "log1mexp"]  #428 (line in Coconut source)
