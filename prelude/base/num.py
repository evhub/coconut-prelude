#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x22d04f03

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/base/num.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Haskell's numeric types and type classes: Num, Real, Integral, Fractional,
Floating, RealFrac, and RealFloat.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)
import builtins as _builtins  #7 (line in Coconut source)
import cmath as _cmath  #8 (line in Coconut source)
import sys as _sys  #9 (line in Coconut source)
import math as _math  #10 (line in Coconut source)
from abc import abstractmethod as _abstractmethod  #11 (line in Coconut source)
from fractions import Fraction as _Fraction  #12 (line in Coconut source)
from numbers import Rational as _Rational  #13 (line in Coconut source)
from math import pi  # NOQA (re-exported)  #14 (line in Coconut source)


# Python's round, before we shadow it
from prelude.util import or_builtin  #18 (line in Coconut source)


_round: T.Any = round  #21 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #21 (line in Coconut source)
_abs: T.Any = abs  #22 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #22 (line in Coconut source)


# Numeric types:

Int = int  #27 (line in Coconut source)
Integer = int  #28 (line in Coconut source)
Word = int  #29 (line in Coconut source)
Float = float  #30 (line in Coconut source)
Double = float  #31 (line in Coconut source)
Rational = _Fraction  #32 (line in Coconut source)


# Numeric type classes:


class ExactNumber(_Rational):  #38 (line in Coconut source)
    """
    The base class of exact number types that aren't Fractions, such as
    Scientific: the functions here take one anywhere they take a Rational.
    """  #42 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)

    @_abstractmethod  #45 (line in Coconut source)
    def __int__(self) -> int:  #46 (line in Coconut source)
        ...  #46 (line in Coconut source)


    @_abstractmethod  #48 (line in Coconut source)
    def __floor__(self) -> int:  #49 (line in Coconut source)
        ...  #49 (line in Coconut source)


    @_abstractmethod  #51 (line in Coconut source)
    def __ceil__(self) -> int:  #52 (line in Coconut source)
        ...  #52 (line in Coconut source)


    @_abstractmethod  #54 (line in Coconut source)
    def __hash__(self) -> int:  # type: ignore[override]  #55 (line in Coconut source)
        ...  # type: ignore[override]  #55 (line in Coconut source)


    @_abstractmethod  #57 (line in Coconut source)
    def __sub__(self, other: T.Any) -> T.Any:  #58 (line in Coconut source)
        ...  #58 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #58 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #58 (line in Coconut source)

class FloatingNumber():  #61 (line in Coconut source)
    """
    The base class of other types of numbers that exp, sin, and the rest of
    Floating's functions work on, such as Numeric.AD's and Linear's vectors:
    each function's instance is the method with its name (__exp__, __sin__).

    As in Haskell, some have a default. The arithmetic is Python's (__add__, ...).
    """  #68 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)

    def __sqrt__(self) -> T.Any:  # type: ignore[operator]  #71 (line in Coconut source)
        return self**0.5  # type: ignore[operator]  #71 (line in Coconut source)


    def __tan__(self) -> T.Any:  # type: ignore[operator]  #73 (line in Coconut source)
        return sin(self) / cos(self)  # type: ignore[operator]  #73 (line in Coconut source)


    def __tanh__(self) -> T.Any:  # type: ignore[operator]  #75 (line in Coconut source)
        return sinh(self) / cosh(self)  # type: ignore[operator]  #75 (line in Coconut source)


    @_coconut_tco  # type: ignore[operator]  #77 (line in Coconut source)
    def __log1p__(self) -> T.Any:  # type: ignore[operator]  #77 (line in Coconut source)
        return _coconut_tail_call_of(log)(1 + self)  # type: ignore[operator]  #77 (line in Coconut source)


    def __expm1__(self) -> T.Any:  # type: ignore[operator]  #79 (line in Coconut source)
        return exp(self) - 1  # type: ignore[operator]  #79 (line in Coconut source)


    def conjugate(self) -> T.Self:  #81 (line in Coconut source)
        return self  #81 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #81 (line in Coconut source)

if TYPE_CHECKING:  #84 (line in Coconut source)
    Num = _coconut.TypeAliasType("Num", '_coconut.typing.Union[int, float, complex, _Fraction, ExactNumber, FloatingNumber]')  # type: _coconut.typing.TypeAlias  #84 (line in Coconut source)
else:  #84 (line in Coconut source)
    Num = _coconut_type_alias('Num', '_coconut.typing.Union[int, float, complex, _Fraction, ExactNumber, FloatingNumber]', _coconut.globals())  #84 (line in Coconut source)

if TYPE_CHECKING:  #85 (line in Coconut source)
    Real = _coconut.TypeAliasType("Real", '_coconut.typing.Union[int, float, _Fraction, ExactNumber]')  # type: _coconut.typing.TypeAlias  #85 (line in Coconut source)
else:  #85 (line in Coconut source)
    Real = _coconut_type_alias('Real', '_coconut.typing.Union[int, float, _Fraction, ExactNumber]', _coconut.globals())  #85 (line in Coconut source)

if TYPE_CHECKING:  #86 (line in Coconut source)
    Integral = _coconut.TypeAliasType("Integral", 'int')  # type: _coconut.typing.TypeAlias  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    Integral = _coconut_type_alias('Integral', 'int', _coconut.globals())  #86 (line in Coconut source)

if TYPE_CHECKING:  #87 (line in Coconut source)
    Fractional = _coconut.TypeAliasType("Fractional", '_coconut.typing.Union[float, complex, _Fraction, ExactNumber, FloatingNumber]')  # type: _coconut.typing.TypeAlias  #87 (line in Coconut source)
else:  #87 (line in Coconut source)
    Fractional = _coconut_type_alias('Fractional', '_coconut.typing.Union[float, complex, _Fraction, ExactNumber, FloatingNumber]', _coconut.globals())  #87 (line in Coconut source)

if TYPE_CHECKING:  #88 (line in Coconut source)
    Floating = _coconut.TypeAliasType("Floating", '_coconut.typing.Union[float, complex, FloatingNumber]')  # type: _coconut.typing.TypeAlias  #88 (line in Coconut source)
else:  #88 (line in Coconut source)
    Floating = _coconut_type_alias('Floating', '_coconut.typing.Union[float, complex, FloatingNumber]', _coconut.globals())  #88 (line in Coconut source)

if TYPE_CHECKING:  #89 (line in Coconut source)
    RealFrac = _coconut.TypeAliasType("RealFrac", '_coconut.typing.Union[float, _Fraction, ExactNumber]')  # type: _coconut.typing.TypeAlias  #89 (line in Coconut source)
else:  #89 (line in Coconut source)
    RealFrac = _coconut_type_alias('RealFrac', '_coconut.typing.Union[float, _Fraction, ExactNumber]', _coconut.globals())  #89 (line in Coconut source)

if TYPE_CHECKING:  #90 (line in Coconut source)
    RealFloat = _coconut.TypeAliasType("RealFloat", 'float')  # type: _coconut.typing.TypeAlias  #90 (line in Coconut source)
else:  #90 (line in Coconut source)
    RealFloat = _coconut_type_alias('RealFloat', 'float', _coconut.globals())  #90 (line in Coconut source)



@_coconut_tco  #93 (line in Coconut source)
def over(x: int, y: int) -> Rational:  #93 (line in Coconut source)
    """
    import Data.Ratio
    over :: Integral a => a -> a -> Ratio a
    over = (%)
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(_Fraction)(x, y)  #99 (line in Coconut source)


# Num:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(over)  #93 (line in Coconut source)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", bound='Num', infer_variance=True)  #105 (line in Coconut source)

def negate(x: _coconut_typevar_N_0) -> _coconut_typevar_N_0:  #105 (line in Coconut source)
    """
    negate :: Num a => a -> a
    """  #108 (line in Coconut source)
    return -x  # type: ignore  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(negate)  #105 (line in Coconut source)


_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", bound='Num', infer_variance=True)  #112 (line in Coconut source)

@_coconut_tco  #112 (line in Coconut source)
def abs(x: _coconut_typevar_N_1) -> _coconut_typevar_N_1:  #112 (line in Coconut source)
    """
    abs :: Num a => a -> a
    -- (Haskell's abs of a complex number is complex too)
    """  #116 (line in Coconut source)
    if (isinstance)(x, complex):  # type: ignore  #117 (line in Coconut source)
        return _coconut_tail_call_of(complex)(_abs(x))  # type: ignore  #117 (line in Coconut source)
    return _coconut_tail_call_of(_abs)(x)  # type: ignore  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(abs)  #112 (line in Coconut source)


if TYPE_CHECKING:  #120 (line in Coconut source)
    _coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", bound='Num', infer_variance=True)  #120 (line in Coconut source)
    @_coconut_tco  #120 (line in Coconut source)
    def signum(x: _coconut_typevar_N_2) -> _coconut_typevar_N_2:  #120 (line in Coconut source)
        """
    signum :: Num a => a -> a
    """  #120 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(complex, _coconut.typing.cast(complex, None))  # type: ignore  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #125 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  # type: ignore  #125 (line in Coconut source)
            _coconut_case_x_0 = x  # type: ignore  #125 (line in Coconut source)
            return _coconut_case_x_0 / _abs(_coconut_case_x_0) if _coconut_case_x_0 else _coconut_case_x_0  # type: ignore  #125 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(FloatingNumber, _coconut.typing.cast(FloatingNumber, None))  # type: ignore[attr-defined]  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #126 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  # type: ignore[attr-defined]  #126 (line in Coconut source)
            _coconut_case_x_1 = x  # type: ignore[attr-defined]  #126 (line in Coconut source)
            return _coconut_case_x_1.__signum__()  # type: ignore[attr-defined]  #126 (line in Coconut source)
        if isNaN(x):  #127 (line in Coconut source)
            return x  #127 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #128 (line in Coconut source)
        return type(_coconut_case_x_2)((_coconut_case_x_2 > 0) - (_coconut_case_x_2 < 0))  #128 (line in Coconut source)


else:  #120 (line in Coconut source)
    @_coconut_tco  #120 (line in Coconut source)
    @_coconut_match_params('0 x')  #123 (line in Coconut source)
    def signum(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #120 (line in Coconut source)
        """
    signum :: Num a => a -> a
    """  #120 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #120 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #120 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #120 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #120 (line in Coconut source)
        if not _coconut_match_check_0:  # type: ignore  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #125 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #125 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #125 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, complex):  # type: ignore  #125 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  # type: ignore  #125 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #125 (line in Coconut source)
                        _coconut_match_check_0 = True  # type: ignore  #125 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #125 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #125 (line in Coconut source)

                return x / _abs(x) if x else x  # type: ignore  #125 (line in Coconut source)

        if not _coconut_match_check_0:  # type: ignore[attr-defined]  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore[attr-defined]  #126 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore[attr-defined]  #126 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore[attr-defined]  #126 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, FloatingNumber):  # type: ignore[attr-defined]  #126 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  # type: ignore[attr-defined]  #126 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore[attr-defined]  #126 (line in Coconut source)
                        _coconut_match_check_0 = True  # type: ignore[attr-defined]  #126 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore[attr-defined]  #126 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore[attr-defined]  #126 (line in Coconut source)

                return _coconut_tail_call_of(x.__signum__)()  # type: ignore[attr-defined]  #126 (line in Coconut source)

        if not _coconut_match_check_0:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #127 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #127 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #127 (line in Coconut source)
                if not _coconut_match_kwargs:  #127 (line in Coconut source)
                    _coconut_match_check_0 = True  #127 (line in Coconut source)
            if _coconut_match_check_0:  #127 (line in Coconut source)
                x = _coconut_match_set_name_x  #127 (line in Coconut source)
                if isNaN(x):  #127 (line in Coconut source)

                    return x  #127 (line in Coconut source)
                else:  #127 (line in Coconut source)
                    _coconut_match_check_0 = False  #127 (line in Coconut source)

        if not _coconut_match_check_0:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #128 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #128 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #128 (line in Coconut source)
                if not _coconut_match_kwargs:  #128 (line in Coconut source)
                    _coconut_match_check_0 = True  #128 (line in Coconut source)
            if _coconut_match_check_0:  #128 (line in Coconut source)
                x = _coconut_match_set_name_x  #128 (line in Coconut source)

                return _coconut_tail_call_of(type(x))((x > 0) - (x < 0))  #128 (line in Coconut source)



        if _coconut_match_check_0 is False:  #120 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def signum[N <: Num]:', _coconut_match_args, _coconut_match_kwargs)  #120 (line in Coconut source)




def fromInteger(x: int) -> int:  #131 (line in Coconut source)
    """
    fromInteger :: Num a => Integer -> a
    """  #134 (line in Coconut source)
    return x  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromInteger)  #131 (line in Coconut source)


_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", bound='Num', infer_variance=True)  #138 (line in Coconut source)

def subtract(x: _coconut_typevar_N_3, y: _coconut_typevar_N_3) -> _coconut_typevar_N_3:  #138 (line in Coconut source)
    """
    subtract :: Num a => a -> a -> a
    -- subtract(x, y) == y - x
    """  #142 (line in Coconut source)
    return y - x  # type: ignore  #143 (line in Coconut source)


# Real:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subtract)  #138 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def toRational(x: Real) -> Rational:  #149 (line in Coconut source)
    """
    toRational :: Real a => a -> Rational
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(_Fraction)(x)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRational)  #149 (line in Coconut source)


def realToFrac(x: Real) -> float:  #156 (line in Coconut source)
    """
    realToFrac :: (Real a, Fractional b) => a -> b
    """  #159 (line in Coconut source)
    return float(x)  #160 (line in Coconut source)


# Integral:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(realToFrac)  #156 (line in Coconut source)


def _check_zero(y: int) -> None:  #166 (line in Coconut source)
    if y == 0:  #167 (line in Coconut source)
        raise ZeroDivisionError("divide by zero")  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_zero)  #166 (line in Coconut source)


def quot(x: int, y: int) -> int:  #171 (line in Coconut source)
    """
    quot :: Integral a => a -> a -> a
    -- integer division truncated toward zero
    """  #175 (line in Coconut source)
    _check_zero(y)  #176 (line in Coconut source)
    q = abs(x) // abs(y)  #177 (line in Coconut source)
    return q if (x >= 0) == (y >= 0) else -q  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quot)  #171 (line in Coconut source)


def rem(x: int, y: int) -> int:  #181 (line in Coconut source)
    """
    rem :: Integral a => a -> a -> a
    -- quot(x, y) * y + rem(x, y) == x
    """  #185 (line in Coconut source)
    return x - quot(x, y) * y  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rem)  #181 (line in Coconut source)


def div(x: int, y: int) -> int:  #189 (line in Coconut source)
    """
    div :: Integral a => a -> a -> a
    -- integer division truncated toward negative infinity
    """  #193 (line in Coconut source)
    return x // y  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(div)  #189 (line in Coconut source)


def mod(x: int, y: int) -> int:  #197 (line in Coconut source)
    """
    mod :: Integral a => a -> a -> a
    -- div(x, y) * y + mod(x, y) == x
    """  #201 (line in Coconut source)
    return x % y  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mod)  #197 (line in Coconut source)


def quotRem(x: int, y: int) -> (_coconut.typing.Tuple[int, int]):  #205 (line in Coconut source)
    """
    quotRem :: Integral a => a -> a -> (a, a)
    """  #208 (line in Coconut source)
    return (quot(x, y), rem(x, y))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quotRem)  #205 (line in Coconut source)


def divMod(x: int, y: int) -> (_coconut.typing.Tuple[int, int]):  #212 (line in Coconut source)
    """
    divMod :: Integral a => a -> a -> (a, a)
    """  #215 (line in Coconut source)
    return divmod(x, y)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(divMod)  #212 (line in Coconut source)


def toInteger(x: int) -> int:  #219 (line in Coconut source)
    """
    toInteger :: Integral a => a -> Integer
    """  #222 (line in Coconut source)
    return int(x)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toInteger)  #219 (line in Coconut source)


def fromIntegral(x: int) -> int:  #226 (line in Coconut source)
    """
    fromIntegral :: (Integral a, Num b) => a -> b
    """  #229 (line in Coconut source)
    return x  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromIntegral)  #226 (line in Coconut source)


def even(x: int) -> bool:  #233 (line in Coconut source)
    """
    even :: Integral a => a -> Bool
    """  #236 (line in Coconut source)
    return x % 2 == 0  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(even)  #233 (line in Coconut source)


def odd(x: int) -> bool:  #240 (line in Coconut source)
    """
    odd :: Integral a => a -> Bool
    """  #243 (line in Coconut source)
    return x % 2 == 1  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(odd)  #240 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def gcd(x: int, y: int) -> int:  #247 (line in Coconut source)
    """
    gcd :: Integral a => a -> a -> a
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(_math.gcd)(x, y)  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gcd)  #247 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def lcm(x: int, y: int) -> int:  #254 (line in Coconut source)
    """
    lcm :: Integral a => a -> a -> a
    """  #257 (line in Coconut source)
    if x == 0 or y == 0:  #258 (line in Coconut source)
        return 0  #258 (line in Coconut source)
    return _coconut_tail_call_of(abs)(x // gcd(x, y) * y)  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lcm)  #254 (line in Coconut source)


_coconut_typevar_N_4 = _coconut.typing.TypeVar("_coconut_typevar_N_4", bound='Num', infer_variance=True)  #261 (line in Coconut source)

def power(x: _coconut_typevar_N_4, n: int) -> _coconut_typevar_N_4:  #261 (line in Coconut source)
    """
    power :: (Num a, Integral b) => a -> b -> a
    power = (^)
    """  #265 (line in Coconut source)
    if n < 0:  #266 (line in Coconut source)
        raise ValueError("Negative exponent")  #267 (line in Coconut source)
    return x**n  # type: ignore  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(power)  #261 (line in Coconut source)


_coconut_typevar_N_5 = _coconut.typing.TypeVar("_coconut_typevar_N_5", bound='Fractional', infer_variance=True)  #271 (line in Coconut source)

def fracPower(x: _coconut_typevar_N_5, n: int) -> _coconut_typevar_N_5:  #271 (line in Coconut source)
    """
    fracPower :: (Fractional a, Integral b) => a -> b -> a
    fracPower = (^^)
    """  #275 (line in Coconut source)
    return x**n  # type: ignore  #276 (line in Coconut source)


# Fractional:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fracPower)  #271 (line in Coconut source)


_coconut_typevar_N_6 = _coconut.typing.TypeVar("_coconut_typevar_N_6", bound='Fractional', infer_variance=True)  #282 (line in Coconut source)

def recip(x: _coconut_typevar_N_6) -> _coconut_typevar_N_6:  #282 (line in Coconut source)
    """
    recip :: Fractional a => a -> a
    """  #285 (line in Coconut source)
    return 1 / x  # type: ignore  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recip)  #282 (line in Coconut source)


def fromRational(x: Rational) -> Rational:  #289 (line in Coconut source)
    """
    fromRational :: Fractional a => Rational -> a
    """  #292 (line in Coconut source)
    return x  #293 (line in Coconut source)


# Floating:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRational)  #289 (line in Coconut source)


_coconut_typevar_N_7 = _coconut.typing.TypeVar("_coconut_typevar_N_7", bound='FloatingNumber', infer_variance=True)  #301 (line in Coconut source)
class _FloatingFunction(T.Protocol):  #299 (line in Coconut source)
    @T.overload  #300 (line in Coconut source)
    def __call__(self, x: _coconut_typevar_N_7, /) -> _coconut_typevar_N_7:  #301 (line in Coconut source)
        ...  #301 (line in Coconut source)


    @T.overload  #303 (line in Coconut source)
    def __call__(self, x: _coconut.typing.Union[T.SupportsFloat, T.SupportsIndex], /) -> float:  #304 (line in Coconut source)
        ...  #304 (line in Coconut source)


    @T.overload  #306 (line in Coconut source)
    def __call__(self, x: complex, /) -> complex:  #307 (line in Coconut source)
        ...  #307 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #307 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #307 (line in Coconut source)

@_coconut_tco  #310 (line in Coconut source)
def _floating(name: str, for_float: _coconut.typing.Callable[..., T.Any], for_complex: _coconut.typing.Callable[[complex], complex]) -> _FloatingFunction:  #310 (line in Coconut source)
    """A method of Floating, which is quick for a float, since that's what's checked first."""  #311 (line in Coconut source)
    method_name = f"__{name}__"  #312 (line in Coconut source)

    @_coconut_tco  #314 (line in Coconut source)
    def func(x: T.Any) -> T.Any:  #314 (line in Coconut source)
        if type(x) is float:  #315 (line in Coconut source)
            return _coconut_tail_call_of(for_float)(x)  #315 (line in Coconut source)
        return _coconut_tail_call_of(_by_type)(x)  #315 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(func, None, lambda: {"T": lambda: T})  #314 (line in Coconut source)


    if TYPE_CHECKING:  #317 (line in Coconut source)
        @_coconut_tco  #317 (line in Coconut source)
        def _by_type(x: T.Any) -> T.Any:  #317 (line in Coconut source)

            _coconut_case_instance_2 = _coconut.instance_of(complex, _coconut.typing.cast(complex, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #319 (line in Coconut source)
            if _coconut.is_instance(x, _coconut_case_instance_2):  #319 (line in Coconut source)
                _coconut_case_x_3 = x  #319 (line in Coconut source)
                return for_complex(_coconut_case_x_3)  #319 (line in Coconut source)
# (even if it can be turned into a float)
            _coconut_case_x_4 = x  #321 (line in Coconut source)
            if (hasattr)(_coconut_case_x_4, method_name):  #321 (line in Coconut source)
                return getattr(_coconut_case_x_4, method_name)()  #321 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #322 (line in Coconut source)
            if (hasattr)(_coconut_case_x_5, "__float__") or (hasattr)(_coconut_case_x_5, "__index__"):  #322 (line in Coconut source)
                return for_float(_coconut_case_x_5)  #322 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #323 (line in Coconut source)
            raise TypeError(f"no Floating instance for {type(_coconut_case_x_6)}, to find the {name} of {_coconut_case_x_6!r}")  #324 (line in Coconut source)

    else:  #317 (line in Coconut source)
        @_coconut_tco  #317 (line in Coconut source)
        @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'}, closure={"T": lambda: T})  #318 (line in Coconut source)
        def _by_type(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #317 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #317 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #317 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #317 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #317 (line in Coconut source)
            if not _coconut_match_check_1:  #319 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #319 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #319 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #319 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_4, complex):  #319 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4  #319 (line in Coconut source)
                        if not _coconut_match_kwargs:  #319 (line in Coconut source)
                            _coconut_match_check_1 = True  #319 (line in Coconut source)
                if _coconut_match_check_1:  #319 (line in Coconut source)
                    x = _coconut_match_set_name_x  #319 (line in Coconut source)

                    return _coconut_tail_call_of(for_complex)(x)  #319 (line in Coconut source)


            if not _coconut_match_check_1:  #321 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #321 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #321 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #321 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #321 (line in Coconut source)
                    if not _coconut_match_kwargs:  #321 (line in Coconut source)
                        _coconut_match_check_1 = True  #321 (line in Coconut source)
                if _coconut_match_check_1:  #321 (line in Coconut source)
                    x = _coconut_match_set_name_x  #321 (line in Coconut source)
                    if (hasattr)(x, method_name):  #321 (line in Coconut source)

                        return _coconut_tail_call_of(getattr(x, method_name))()  #321 (line in Coconut source)
                    else:  #321 (line in Coconut source)
                        _coconut_match_check_1 = False  #321 (line in Coconut source)

            if not _coconut_match_check_1:  #322 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #322 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #322 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #322 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #322 (line in Coconut source)
                    if not _coconut_match_kwargs:  #322 (line in Coconut source)
                        _coconut_match_check_1 = True  #322 (line in Coconut source)
                if _coconut_match_check_1:  #322 (line in Coconut source)
                    x = _coconut_match_set_name_x  #322 (line in Coconut source)
                    if (hasattr)(x, "__float__") or (hasattr)(x, "__index__"):  #322 (line in Coconut source)

                        return _coconut_tail_call_of(for_float)(x)  #322 (line in Coconut source)
                    else:  #322 (line in Coconut source)
                        _coconut_match_check_1 = False  #322 (line in Coconut source)

            if not _coconut_match_check_1:  #323 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #323 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #323 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #323 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #323 (line in Coconut source)
                    if not _coconut_match_kwargs:  #323 (line in Coconut source)
                        _coconut_match_check_1 = True  #323 (line in Coconut source)
                if _coconut_match_check_1:  #323 (line in Coconut source)
                    x = _coconut_match_set_name_x  #323 (line in Coconut source)

                    raise TypeError(f"no Floating instance for {type(x)}, to find the {name} of {x!r}")  #324 (line in Coconut source)


            if _coconut_match_check_1 is False:  #317 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _by_type:', _coconut_match_args, _coconut_match_kwargs)  #317 (line in Coconut source)




    func.__name__ = func.__qualname__ = name  # NOQA (naming a new function)  #326 (line in Coconut source)
    func.__doc__ = f"{name} :: Floating a => a -> a"  # NOQA (documenting a new function)  #327 (line in Coconut source)
    return _coconut_tail_call_of(T.cast)(_FloatingFunction, func)  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_floating)  #310 (line in Coconut source)


exp = _floating("exp", _math.exp, _cmath.exp)  #331 (line in Coconut source)
log = _floating("log", _math.log, _cmath.log)  #332 (line in Coconut source)
sqrt = _floating("sqrt", _math.sqrt, _cmath.sqrt)  #333 (line in Coconut source)
sin = _floating("sin", _math.sin, _cmath.sin)  #334 (line in Coconut source)
cos = _floating("cos", _math.cos, _cmath.cos)  #335 (line in Coconut source)
tan = _floating("tan", _math.tan, _cmath.tan)  #336 (line in Coconut source)
asin = _floating("asin", _math.asin, _cmath.asin)  #337 (line in Coconut source)
acos = _floating("acos", _math.acos, _cmath.acos)  #338 (line in Coconut source)
atan = _floating("atan", _math.atan, _cmath.atan)  #339 (line in Coconut source)
sinh = _floating("sinh", _math.sinh, _cmath.sinh)  #340 (line in Coconut source)
cosh = _floating("cosh", _math.cosh, _cmath.cosh)  #341 (line in Coconut source)
tanh = _floating("tanh", _math.tanh, _cmath.tanh)  #342 (line in Coconut source)
asinh = _floating("asinh", _math.asinh, _cmath.asinh)  #343 (line in Coconut source)
acosh = _floating("acosh", _math.acosh, _cmath.acosh)  #344 (line in Coconut source)
atanh = _floating("atanh", _math.atanh, _cmath.atanh)  #345 (line in Coconut source)
log1p = _floating("log1p", _math.log1p, lambda z: _cmath.log(1 + z))  #346 (line in Coconut source)
expm1 = _floating("expm1", _math.expm1, lambda z: _cmath.exp(z) - 1)  #347 (line in Coconut source)


if TYPE_CHECKING:  #350 (line in Coconut source)
    @_coconut.typing.overload  #350 (line in Coconut source)
    @_coconut_tco  #350 (line in Coconut source)
    def logBase(base: float, x: float) -> float:  #350 (line in Coconut source)
        """
    logBase :: Floating a => a -> a -> a
    """  #350 (line in Coconut source)

        if _coconut.bool():  #356 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(float, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(float, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(float, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(float, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #356 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(float, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(float, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(float, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(float, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #356 (line in Coconut source)
            _coconut_case_base_0 = base  #356 (line in Coconut source)
            _coconut_case_x_7 = x  #356 (line in Coconut source)
            return _math.log(_coconut_case_x_7, _coconut_case_base_0)  #356 (line in Coconut source)
        return log(x) / log(base)  #357 (line in Coconut source)


    @_coconut.typing.overload  #350 (line in Coconut source)
    @_coconut_tco  #350 (line in Coconut source)
    def logBase(base: T.Any, x: T.Any) -> T.Any:  #350 (line in Coconut source)
        """
    logBase :: Floating a => a -> a -> a
    """  #350 (line in Coconut source)

        _coconut_case_item_0 = base  #356 (line in Coconut source)
        _coconut_case_item_1 = x  #356 (line in Coconut source)
        if _coconut.bool():  #356 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #356 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #356 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(float, None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(float, None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(int, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #356 (line in Coconut source)
            _coconut_case_base_0 = _coconut_case_x_7 = _coconut_sentinel  #356 (line in Coconut source)
            return _math.log(_coconut_case_x_7, _coconut_case_base_0)  #356 (line in Coconut source)
        return log(x) / log(base)  #357 (line in Coconut source)


    @_coconut_tco  #350 (line in Coconut source)
    def logBase(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #350 (line in Coconut source)
        """
    logBase :: Floating a => a -> a -> a
    """  #350 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #350 (line in Coconut source)
else:  #350 (line in Coconut source)
    @_coconut_tco  #350 (line in Coconut source)
    @_coconut_match_params('0 base, x')  #353 (line in Coconut source)
    def logBase(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #350 (line in Coconut source)
        """
    logBase :: Floating a => a -> a -> a
    """  #350 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #350 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #350 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #350 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #350 (line in Coconut source)
        if not _coconut_match_check_2:  #356 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #356 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("base" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #356 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("base")  #356 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #356 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_8, (int, float)):  #356 (line in Coconut source)
                    _coconut_match_set_name_base = _coconut_match_temp_8  #356 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_9, (int, float)):  #356 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9  #356 (line in Coconut source)
                        if not _coconut_match_kwargs:  #356 (line in Coconut source)
                            _coconut_match_check_2 = True  #356 (line in Coconut source)
            if _coconut_match_check_2:  #356 (line in Coconut source)
                base = _coconut_match_set_name_base  #356 (line in Coconut source)
                x = _coconut_match_set_name_x  #356 (line in Coconut source)

                return _coconut_tail_call_of(_math.log)(x, base)  #356 (line in Coconut source)

        if not _coconut_match_check_2:  #357 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #357 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("base" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #357 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("base")  #357 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #357 (line in Coconut source)
                _coconut_match_set_name_base = _coconut_match_temp_10  #357 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11  #357 (line in Coconut source)
                if not _coconut_match_kwargs:  #357 (line in Coconut source)
                    _coconut_match_check_2 = True  #357 (line in Coconut source)
            if _coconut_match_check_2:  #357 (line in Coconut source)
                base = _coconut_match_set_name_base  #357 (line in Coconut source)
                x = _coconut_match_set_name_x  #357 (line in Coconut source)

                return log(x) / log(base)  #357 (line in Coconut source)



        if _coconut_match_check_2 is False:  #350 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def logBase:', _coconut_match_args, _coconut_match_kwargs)  #350 (line in Coconut source)




if TYPE_CHECKING:  #360 (line in Coconut source)
    @_coconut.typing.overload  #360 (line in Coconut source)
    @_coconut_tco  #360 (line in Coconut source)
    def atan2(y: T.SupportsFloat, x: T.SupportsFloat) -> float:  #360 (line in Coconut source)
        """
    atan2 :: RealFloat a => a -> a -> a
    -- atan2(y, x) is the angle of the point (x, y)
    """  #360 (line in Coconut source)

        _coconut_case_instance_3 = _coconut.instance_of(FloatingNumber, _coconut.typing.cast(FloatingNumber, None))  # type: ignore[attr-defined]  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #367 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_3):  # type: ignore[attr-defined]  #367 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.SupportsFloat, None)), FloatingNumber) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(FloatingNumber, _coconut.typing.cast(FloatingNumber, None))), _coconut.typing.cast(T.SupportsFloat, None)))  # type: ignore[attr-defined]  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #367 (line in Coconut source)
            _coconut_case_y_0 = y  # type: ignore[attr-defined]  #367 (line in Coconut source)
            return _coconut_case_y_0.__atan2__(x)  # type: ignore[attr-defined]  #367 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(FloatingNumber, _coconut.typing.cast(FloatingNumber, None))  # type: ignore[attr-defined]  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #368 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_4):  # type: ignore[attr-defined]  #368 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.SupportsFloat, None)), FloatingNumber) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(FloatingNumber, _coconut.typing.cast(FloatingNumber, None))), _coconut.typing.cast(T.SupportsFloat, None)))  # type: ignore[attr-defined]  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #368 (line in Coconut source)
            _coconut_case_x_8 = x  # type: ignore[attr-defined]  #368 (line in Coconut source)
            return _coconut_case_x_8.__ratan2__(y)  # type: ignore[attr-defined]  #368 (line in Coconut source)
        return _math.atan2(y, x)  #369 (line in Coconut source)


# RealFrac:


    @_coconut.typing.overload  #360 (line in Coconut source)
    @_coconut_tco  #360 (line in Coconut source)
    def atan2(y: T.Any, x: T.Any) -> T.Any:  #360 (line in Coconut source)
        """
    atan2 :: RealFloat a => a -> a -> a
    -- atan2(y, x) is the angle of the point (x, y)
    """  #360 (line in Coconut source)

        _coconut_case_instance_5 = _coconut.instance_of(FloatingNumber, _coconut.typing.cast(FloatingNumber, None))  # type: ignore[attr-defined]  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #367 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_5):  # type: ignore[attr-defined]  #367 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), FloatingNumber) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(FloatingNumber, _coconut.typing.cast(FloatingNumber, None))), _coconut.typing.cast(T.Any, None)))  # type: ignore[attr-defined]  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #367 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.SupportsFloat, None)), FloatingNumber) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.SupportsFloat, None)), _coconut.instance_of(FloatingNumber, _coconut.typing.cast(FloatingNumber, None)))))  # type: ignore[attr-defined]  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #367 (line in Coconut source)
            _coconut_case_y_0 = y  # type: ignore[attr-defined]  #367 (line in Coconut source)
            return _coconut_case_y_0.__atan2__(x)  # type: ignore[attr-defined]  #367 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(FloatingNumber, _coconut.typing.cast(FloatingNumber, None))  # type: ignore[attr-defined]  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #368 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_6):  # type: ignore[attr-defined]  #368 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), FloatingNumber) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(FloatingNumber, _coconut.typing.cast(FloatingNumber, None))), _coconut.typing.cast(T.Any, None)))  # type: ignore[attr-defined]  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #368 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.SupportsFloat, None)), FloatingNumber) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.SupportsFloat, None)), _coconut.instance_of(FloatingNumber, _coconut.typing.cast(FloatingNumber, None)))))  # type: ignore[attr-defined]  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #368 (line in Coconut source)
            _coconut_case_x_8 = x  # type: ignore[attr-defined]  #368 (line in Coconut source)
            return _coconut_case_x_8.__ratan2__(y)  # type: ignore[attr-defined]  #368 (line in Coconut source)
        return _math.atan2(y, x)  #369 (line in Coconut source)





    @_coconut_tco  #360 (line in Coconut source)
    def atan2(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #360 (line in Coconut source)
        """
    atan2 :: RealFloat a => a -> a -> a
    -- atan2(y, x) is the angle of the point (x, y)
    """  #360 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #360 (line in Coconut source)
else:  #360 (line in Coconut source)
    @_coconut_tco  #360 (line in Coconut source)
    @_coconut_match_params('0 y, x')  #364 (line in Coconut source)
    def atan2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #360 (line in Coconut source)
        """
    atan2 :: RealFloat a => a -> a -> a
    -- atan2(y, x) is the angle of the point (x, y)
    """  #360 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #360 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #360 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #360 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #360 (line in Coconut source)
        if not _coconut_match_check_3:  # type: ignore[attr-defined]  #367 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore[attr-defined]  #367 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("y" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  # type: ignore[attr-defined]  #367 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("y")  # type: ignore[attr-defined]  #367 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  # type: ignore[attr-defined]  #367 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_12, FloatingNumber):  # type: ignore[attr-defined]  #367 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_12  # type: ignore[attr-defined]  #367 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_13  # type: ignore[attr-defined]  #367 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore[attr-defined]  #367 (line in Coconut source)
                        _coconut_match_check_3 = True  # type: ignore[attr-defined]  #367 (line in Coconut source)
            if _coconut_match_check_3:  # type: ignore[attr-defined]  #367 (line in Coconut source)
                y = _coconut_match_set_name_y  # type: ignore[attr-defined]  #367 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore[attr-defined]  #367 (line in Coconut source)

                return _coconut_tail_call_of(y.__atan2__)(x)  # type: ignore[attr-defined]  #367 (line in Coconut source)

        if not _coconut_match_check_3:  # type: ignore[attr-defined]  #368 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore[attr-defined]  #368 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("y" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  # type: ignore[attr-defined]  #368 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("y")  # type: ignore[attr-defined]  #368 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  # type: ignore[attr-defined]  #368 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_14  # type: ignore[attr-defined]  #368 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_15, FloatingNumber):  # type: ignore[attr-defined]  #368 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_15  # type: ignore[attr-defined]  #368 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore[attr-defined]  #368 (line in Coconut source)
                        _coconut_match_check_3 = True  # type: ignore[attr-defined]  #368 (line in Coconut source)
            if _coconut_match_check_3:  # type: ignore[attr-defined]  #368 (line in Coconut source)
                y = _coconut_match_set_name_y  # type: ignore[attr-defined]  #368 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore[attr-defined]  #368 (line in Coconut source)

                return _coconut_tail_call_of(x.__ratan2__)(y)  # type: ignore[attr-defined]  #368 (line in Coconut source)

        if not _coconut_match_check_3:  #369 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #369 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("y" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #369 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("y")  #369 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #369 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_16  #369 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_17  #369 (line in Coconut source)
                if not _coconut_match_kwargs:  #369 (line in Coconut source)
                    _coconut_match_check_3 = True  #369 (line in Coconut source)
            if _coconut_match_check_3:  #369 (line in Coconut source)
                y = _coconut_match_set_name_y  #369 (line in Coconut source)
                x = _coconut_match_set_name_x  #369 (line in Coconut source)

                return _coconut_tail_call_of(_math.atan2)(y, x)  #369 (line in Coconut source)






        if _coconut_match_check_3 is False:  #360 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def atan2:', _coconut_match_args, _coconut_match_kwargs)  #360 (line in Coconut source)




def truncate(x: RealFrac) -> int:  #375 (line in Coconut source)
    """
    truncate :: (RealFrac a, Integral b) => a -> b
    -- truncate toward zero
    """  #379 (line in Coconut source)
    return int(x)  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(truncate)  #375 (line in Coconut source)


def properFraction(x: RealFrac) -> (_coconut.typing.Tuple[int, RealFrac]):  #383 (line in Coconut source)
    """
    properFraction :: (RealFrac a, Integral b) => a -> (b, a)
    -- properFraction(x) == (n, f) where x == n + f, n is x truncated
    --  toward zero, and f has the same sign as x
    """  #388 (line in Coconut source)
    _coconut_where_n_0 = truncate(x)  #390 (line in Coconut source)


    return (_coconut_where_n_0, x - _coconut_where_n_0)  #389 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(properFraction)  #383 (line in Coconut source)


@or_builtin(_builtins.round)  #393 (line in Coconut source)
@_coconut_tco  #394 (line in Coconut source)
def round(x: RealFrac) -> int:  #394 (line in Coconut source)
    """
    round :: (RealFrac a, Integral b) => a -> b
    -- round to the nearest integer, rounding halves to even, as in Haskell
    --  (given a number of digits as well, this is Python's round)
    """  #399 (line in Coconut source)
    return _coconut_tail_call_of(_round)(x)  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(round)  #393 (line in Coconut source)


@_coconut_tco  #403 (line in Coconut source)
def ceiling(x: RealFrac) -> int:  #403 (line in Coconut source)
    """
    ceiling :: (RealFrac a, Integral b) => a -> b
    """  #406 (line in Coconut source)
    return _coconut_tail_call_of(_math.ceil)(x)  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ceiling)  #403 (line in Coconut source)


@_coconut_tco  #410 (line in Coconut source)
def floor(x: RealFrac) -> int:  #410 (line in Coconut source)
    """
    floor :: (RealFrac a, Integral b) => a -> b
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of(_math.floor)(x)  #414 (line in Coconut source)


# RealFloat:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(floor)  #410 (line in Coconut source)


if TYPE_CHECKING:  #420 (line in Coconut source)
    @_coconut_tco  #420 (line in Coconut source)
    def isNaN(x: T.Any) -> bool:  #420 (line in Coconut source)
        """
    isNaN :: RealFloat a => a -> Bool
    """  #420 (line in Coconut source)

        _coconut_case_instance_7 = _coconut.instance_of(FloatingNumber, _coconut.typing.cast(FloatingNumber, None))  # type: ignore[attr-defined]  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #425 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_7):  # type: ignore[attr-defined]  #425 (line in Coconut source)
            _coconut_case_x_9 = x  # type: ignore[attr-defined]  #425 (line in Coconut source)
            return _coconut_case_x_9.__isNaN__()  # type: ignore[attr-defined]  #425 (line in Coconut source)
        return _math.isnan(x)  #426 (line in Coconut source)


else:  #420 (line in Coconut source)
    @_coconut_tco  #420 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'bool'})  #423 (line in Coconut source)
    def isNaN(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #420 (line in Coconut source)
        """
    isNaN :: RealFloat a => a -> Bool
    """  #420 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #420 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #420 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #420 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #420 (line in Coconut source)
        if not _coconut_match_check_4:  # type: ignore[attr-defined]  #425 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore[attr-defined]  #425 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore[attr-defined]  #425 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore[attr-defined]  #425 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_18, FloatingNumber):  # type: ignore[attr-defined]  #425 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_18  # type: ignore[attr-defined]  #425 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore[attr-defined]  #425 (line in Coconut source)
                        _coconut_match_check_4 = True  # type: ignore[attr-defined]  #425 (line in Coconut source)
            if _coconut_match_check_4:  # type: ignore[attr-defined]  #425 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore[attr-defined]  #425 (line in Coconut source)

                return _coconut_tail_call_of(x.__isNaN__)()  # type: ignore[attr-defined]  #425 (line in Coconut source)

        if not _coconut_match_check_4:  #426 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #426 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #426 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #426 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_19  #426 (line in Coconut source)
                if not _coconut_match_kwargs:  #426 (line in Coconut source)
                    _coconut_match_check_4 = True  #426 (line in Coconut source)
            if _coconut_match_check_4:  #426 (line in Coconut source)
                x = _coconut_match_set_name_x  #426 (line in Coconut source)

                return _coconut_tail_call_of(_math.isnan)(x)  #426 (line in Coconut source)



        if _coconut_match_check_4 is False:  #420 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def isNaN:', _coconut_match_args, _coconut_match_kwargs)  #420 (line in Coconut source)




if TYPE_CHECKING:  #429 (line in Coconut source)
    @_coconut_tco  #429 (line in Coconut source)
    def isInfinite(x: T.Any) -> bool:  #429 (line in Coconut source)
        """
    isInfinite :: RealFloat a => a -> Bool
    """  #429 (line in Coconut source)

        _coconut_case_instance_8 = _coconut.instance_of(FloatingNumber, _coconut.typing.cast(FloatingNumber, None))  # type: ignore[attr-defined]  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #434 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_8):  # type: ignore[attr-defined]  #434 (line in Coconut source)
            _coconut_case_x_10 = x  # type: ignore[attr-defined]  #434 (line in Coconut source)
            return _coconut_case_x_10.__isInfinite__()  # type: ignore[attr-defined]  #434 (line in Coconut source)
        return _math.isinf(x)  #435 (line in Coconut source)


else:  #429 (line in Coconut source)
    @_coconut_tco  #429 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'bool'})  #432 (line in Coconut source)
    def isInfinite(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #429 (line in Coconut source)
        """
    isInfinite :: RealFloat a => a -> Bool
    """  #429 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #429 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #429 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #429 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #429 (line in Coconut source)
        if not _coconut_match_check_5:  # type: ignore[attr-defined]  #434 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore[attr-defined]  #434 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore[attr-defined]  #434 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore[attr-defined]  #434 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_20, FloatingNumber):  # type: ignore[attr-defined]  #434 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20  # type: ignore[attr-defined]  #434 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore[attr-defined]  #434 (line in Coconut source)
                        _coconut_match_check_5 = True  # type: ignore[attr-defined]  #434 (line in Coconut source)
            if _coconut_match_check_5:  # type: ignore[attr-defined]  #434 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore[attr-defined]  #434 (line in Coconut source)

                return _coconut_tail_call_of(x.__isInfinite__)()  # type: ignore[attr-defined]  #434 (line in Coconut source)

        if not _coconut_match_check_5:  #435 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #435 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #435 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #435 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_21  #435 (line in Coconut source)
                if not _coconut_match_kwargs:  #435 (line in Coconut source)
                    _coconut_match_check_5 = True  #435 (line in Coconut source)
            if _coconut_match_check_5:  #435 (line in Coconut source)
                x = _coconut_match_set_name_x  #435 (line in Coconut source)

                return _coconut_tail_call_of(_math.isinf)(x)  #435 (line in Coconut source)



        if _coconut_match_check_5 is False:  #429 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def isInfinite:', _coconut_match_args, _coconut_match_kwargs)  #429 (line in Coconut source)




def floatRadix(x: float) -> int:  #438 (line in Coconut source)
    """
    floatRadix :: RealFloat a => a -> Integer
    """  #441 (line in Coconut source)
    return _sys.float_info.radix  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(floatRadix)  #438 (line in Coconut source)


def floatDigits(x: float) -> int:  #445 (line in Coconut source)
    """
    floatDigits :: RealFloat a => a -> Int
    """  #448 (line in Coconut source)
    return _sys.float_info.mant_dig  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(floatDigits)  #445 (line in Coconut source)


def floatRange(x: float) -> (_coconut.typing.Tuple[int, int]):  #452 (line in Coconut source)
    """
    floatRange :: RealFloat a => a -> (Int, Int)
    """  #455 (line in Coconut source)
    return (_sys.float_info.min_exp, _sys.float_info.max_exp)  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(floatRange)  #452 (line in Coconut source)


def decodeFloat(x: float) -> (_coconut.typing.Tuple[int, int]):  #459 (line in Coconut source)
    """
    decodeFloat :: RealFloat a => a -> (Integer, Int)
    -- decodeFloat(x) == (m, e) such that x == m * 2**e, where m has
    --  exactly floatDigits(x) binary digits (or is zero)
    """  #464 (line in Coconut source)
    if x == 0:  #465 (line in Coconut source)
        return (0, 0)  #466 (line in Coconut source)
    mantissa, exponent_ = _math.frexp(x)  #467 (line in Coconut source)
    digits = floatDigits(x)  #468 (line in Coconut source)
    return (int(mantissa * 2**digits), exponent_ - digits)  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFloat)  #459 (line in Coconut source)


@_coconut_tco  #472 (line in Coconut source)
def encodeFloat(m: int, e: int) -> float:  #472 (line in Coconut source)
    """
    encodeFloat :: RealFloat a => Integer -> Int -> a
    """  #475 (line in Coconut source)
    return _coconut_tail_call_of(_math.ldexp)(float(m), e)  #476 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFloat)  #472 (line in Coconut source)


def exponent(x: float) -> int:  #479 (line in Coconut source)
    """
    exponent :: RealFloat a => a -> Int
    """  #482 (line in Coconut source)
    return 0 if x == 0 else decodeFloat(x)[1] + floatDigits(x)  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exponent)  #479 (line in Coconut source)


def significand(x: float) -> float:  #486 (line in Coconut source)
    """
    significand :: RealFloat a => a -> a
    """  #489 (line in Coconut source)
    return _math.frexp(x)[0]  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(significand)  #486 (line in Coconut source)


@_coconut_tco  #493 (line in Coconut source)
def scaleFloat(n: int, x: float) -> float:  #493 (line in Coconut source)
    """
    scaleFloat :: RealFloat a => Int -> a -> a
    """  #496 (line in Coconut source)
    return _coconut_tail_call_of(_math.ldexp)(x, n)  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaleFloat)  #493 (line in Coconut source)


def isDenormalized(x: float) -> bool:  #500 (line in Coconut source)
    """
    isDenormalized :: RealFloat a => a -> Bool
    """  #503 (line in Coconut source)
    return x != 0 and abs(x) < _sys.float_info.min  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isDenormalized)  #500 (line in Coconut source)


def isNegativeZero(x: float) -> bool:  #507 (line in Coconut source)
    """
    isNegativeZero :: RealFloat a => a -> Bool
    """  #510 (line in Coconut source)
    return x == 0 and _math.copysign(1, x) < 0  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNegativeZero)  #507 (line in Coconut source)


def isIEEE(x: float) -> bool:  #514 (line in Coconut source)
    """
    isIEEE :: RealFloat a => a -> Bool
    """  #517 (line in Coconut source)
    return True  #518 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isIEEE)  #514 (line in Coconut source)


__all__ = [  #521 (line in Coconut source)
    "Int",  #522 (line in Coconut source)
    "Integer",  #523 (line in Coconut source)
    "Word",  #524 (line in Coconut source)
    "Float",  #525 (line in Coconut source)
    "Double",  #526 (line in Coconut source)
    "Rational",  #527 (line in Coconut source)
    "over",  #528 (line in Coconut source)
    "Num",  #529 (line in Coconut source)
    "Real",  #530 (line in Coconut source)
    "Integral",  #531 (line in Coconut source)
    "Fractional",  #532 (line in Coconut source)
    "Floating",  #533 (line in Coconut source)
    "RealFrac",  #534 (line in Coconut source)
    "RealFloat",  #535 (line in Coconut source)
    "negate",  #536 (line in Coconut source)
    "abs",  #537 (line in Coconut source)
    "signum",  #538 (line in Coconut source)
    "fromInteger",  #539 (line in Coconut source)
    "subtract",  #540 (line in Coconut source)
    "toRational",  #541 (line in Coconut source)
    "realToFrac",  #542 (line in Coconut source)
    "quot",  #543 (line in Coconut source)
    "rem",  #544 (line in Coconut source)
    "div",  #545 (line in Coconut source)
    "mod",  #546 (line in Coconut source)
    "quotRem",  #547 (line in Coconut source)
    "divMod",  #548 (line in Coconut source)
    "toInteger",  #549 (line in Coconut source)
    "fromIntegral",  #550 (line in Coconut source)
    "even",  #551 (line in Coconut source)
    "odd",  #552 (line in Coconut source)
    "gcd",  #553 (line in Coconut source)
    "lcm",  #554 (line in Coconut source)
    "power",  #555 (line in Coconut source)
    "fracPower",  #556 (line in Coconut source)
    "recip",  #557 (line in Coconut source)
    "fromRational",  #558 (line in Coconut source)
    "pi",  #559 (line in Coconut source)
    "exp",  #560 (line in Coconut source)
    "log",  #561 (line in Coconut source)
    "sqrt",  #562 (line in Coconut source)
    "logBase",  #563 (line in Coconut source)
    "sin",  #564 (line in Coconut source)
    "cos",  #565 (line in Coconut source)
    "tan",  #566 (line in Coconut source)
    "asin",  #567 (line in Coconut source)
    "acos",  #568 (line in Coconut source)
    "atan",  #569 (line in Coconut source)
    "sinh",  #570 (line in Coconut source)
    "cosh",  #571 (line in Coconut source)
    "tanh",  #572 (line in Coconut source)
    "asinh",  #573 (line in Coconut source)
    "acosh",  #574 (line in Coconut source)
    "atanh",  #575 (line in Coconut source)
    "log1p",  #576 (line in Coconut source)
    "expm1",  #577 (line in Coconut source)
    "truncate",  #578 (line in Coconut source)
    "properFraction",  #579 (line in Coconut source)
    "round",  #580 (line in Coconut source)
    "ceiling",  #581 (line in Coconut source)
    "floor",  #582 (line in Coconut source)
    "floatRadix",  #583 (line in Coconut source)
    "floatDigits",  #584 (line in Coconut source)
    "floatRange",  #585 (line in Coconut source)
    "decodeFloat",  #586 (line in Coconut source)
    "encodeFloat",  #587 (line in Coconut source)
    "exponent",  #588 (line in Coconut source)
    "significand",  #589 (line in Coconut source)
    "scaleFloat",  #590 (line in Coconut source)
    "isNaN",  #591 (line in Coconut source)
    "isInfinite",  #592 (line in Coconut source)
    "isDenormalized",  #593 (line in Coconut source)
    "isNegativeZero",  #594 (line in Coconut source)
    "isIEEE",  #595 (line in Coconut source)
    "atan2"]  #596 (line in Coconut source)
