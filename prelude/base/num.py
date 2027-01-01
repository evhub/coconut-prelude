#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1c0cbb5f

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
import builtins as _builtins  #7 (line in Coconut source)
import cmath as _cmath  #8 (line in Coconut source)
import sys as _sys  #9 (line in Coconut source)
import math as _math  #10 (line in Coconut source)
from abc import abstractmethod as _abstractmethod  #11 (line in Coconut source)
from fractions import Fraction as _Fraction  #12 (line in Coconut source)
from numbers import Rational as _Rational  #13 (line in Coconut source)
from math import pi  #14 (line in Coconut source)

from prelude.base.instances import defines  #16 (line in Coconut source)
from prelude.base.instances import method  #16 (line in Coconut source)


# Python's round, before we shadow it
from prelude.util import or_builtin  #20 (line in Coconut source)


_round: T.Any = round  #23 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #23 (line in Coconut source)
_abs: T.Any = abs  #24 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #24 (line in Coconut source)


# Numeric types:

Int = int  #29 (line in Coconut source)
Integer = int  #30 (line in Coconut source)
Word = int  #31 (line in Coconut source)
Float = float  #32 (line in Coconut source)
Double = float  #33 (line in Coconut source)
Rational = _Fraction  #34 (line in Coconut source)


# Numeric type classes:


class ExactNumber(_Rational):  #40 (line in Coconut source)
    """
    The base class of exact number types that aren't Fractions, such as
    Scientific: the functions here take one anywhere they take a Rational.
    """  #44 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)

    @_abstractmethod  #47 (line in Coconut source)
    @_coconut_lazy_annotated_method  #48 (line in Coconut source)
    def __int__(self) -> int:  #48 (line in Coconut source)
        ...  #48 (line in Coconut source)


    @_abstractmethod  #50 (line in Coconut source)
    @_coconut_lazy_annotated_method  #51 (line in Coconut source)
    def __floor__(self) -> int:  #51 (line in Coconut source)
        ...  #51 (line in Coconut source)


    @_abstractmethod  #53 (line in Coconut source)
    @_coconut_lazy_annotated_method  #54 (line in Coconut source)
    def __ceil__(self) -> int:  #54 (line in Coconut source)
        ...  #54 (line in Coconut source)


    @_abstractmethod  #56 (line in Coconut source)
    @_coconut_lazy_annotated_method  # type: ignore[override]  #57 (line in Coconut source)
    def __hash__(self) -> int:  # type: ignore[override]  #57 (line in Coconut source)
        ...  # type: ignore[override]  #57 (line in Coconut source)


    @_abstractmethod  #59 (line in Coconut source)
    @_coconut_lazy_annotated_method  #60 (line in Coconut source)
    def __sub__(self, other: T.Any) -> T.Any:  #60 (line in Coconut source)
        ...  #60 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #60 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #60 (line in Coconut source)

class FloatingNumber():  #63 (line in Coconut source)
    """
    The base class of other types of numbers that exp, sin, and the rest of
    Floating's functions work on, such as Numeric.AD's and Linear's vectors:
    each function's instance is the method with its name (__exp__, __sin__).

    As in Haskell, some have a default. The arithmetic is Python's (__add__, ...).
    """  #70 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)

    def __sqrt__(self) -> T.Any:  # type: ignore[operator]  #73 (line in Coconut source)
        return self**0.5  # type: ignore[operator]  #73 (line in Coconut source)


    def __tan__(self) -> T.Any:  # type: ignore[operator]  #75 (line in Coconut source)
        return sin(self) / cos(self)  # type: ignore[operator]  #75 (line in Coconut source)


    def __tanh__(self) -> T.Any:  # type: ignore[operator]  #77 (line in Coconut source)
        return sinh(self) / cosh(self)  # type: ignore[operator]  #77 (line in Coconut source)


    @_coconut_tco  # type: ignore[operator]  #79 (line in Coconut source)
    def __log1p__(self) -> T.Any:  # type: ignore[operator]  #79 (line in Coconut source)
        return _coconut_tail_call_of(log)(1 + self)  # type: ignore[operator]  #79 (line in Coconut source)


    def __expm1__(self) -> T.Any:  # type: ignore[operator]  #81 (line in Coconut source)
        return exp(self) - 1  # type: ignore[operator]  #81 (line in Coconut source)


    def conjugate(self) -> T.Self:  #83 (line in Coconut source)
        return self  #83 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #83 (line in Coconut source)

if TYPE_CHECKING:  #86 (line in Coconut source)
    Num = _coconut.TypeAliasType("Num", '_coconut.typing.Union[int, float, complex, _Fraction, ExactNumber, FloatingNumber]')  # type: _coconut.typing.TypeAlias  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    Num = _coconut_type_alias('Num', '_coconut.typing.Union[int, float, complex, _Fraction, ExactNumber, FloatingNumber]', _coconut.globals())  #86 (line in Coconut source)

if TYPE_CHECKING:  #87 (line in Coconut source)
    Real = _coconut.TypeAliasType("Real", '_coconut.typing.Union[int, float, _Fraction, ExactNumber]')  # type: _coconut.typing.TypeAlias  #87 (line in Coconut source)
else:  #87 (line in Coconut source)
    Real = _coconut_type_alias('Real', '_coconut.typing.Union[int, float, _Fraction, ExactNumber]', _coconut.globals())  #87 (line in Coconut source)

if TYPE_CHECKING:  #88 (line in Coconut source)
    Integral = _coconut.TypeAliasType("Integral", 'int')  # type: _coconut.typing.TypeAlias  #88 (line in Coconut source)
else:  #88 (line in Coconut source)
    Integral = _coconut_type_alias('Integral', 'int', _coconut.globals())  #88 (line in Coconut source)

if TYPE_CHECKING:  #89 (line in Coconut source)
    Fractional = _coconut.TypeAliasType("Fractional", '_coconut.typing.Union[float, complex, _Fraction, ExactNumber, FloatingNumber]')  # type: _coconut.typing.TypeAlias  #89 (line in Coconut source)
else:  #89 (line in Coconut source)
    Fractional = _coconut_type_alias('Fractional', '_coconut.typing.Union[float, complex, _Fraction, ExactNumber, FloatingNumber]', _coconut.globals())  #89 (line in Coconut source)

if TYPE_CHECKING:  #90 (line in Coconut source)
    Floating = _coconut.TypeAliasType("Floating", '_coconut.typing.Union[float, complex, FloatingNumber]')  # type: _coconut.typing.TypeAlias  #90 (line in Coconut source)
else:  #90 (line in Coconut source)
    Floating = _coconut_type_alias('Floating', '_coconut.typing.Union[float, complex, FloatingNumber]', _coconut.globals())  #90 (line in Coconut source)

if TYPE_CHECKING:  #91 (line in Coconut source)
    RealFrac = _coconut.TypeAliasType("RealFrac", '_coconut.typing.Union[float, _Fraction, ExactNumber]')  # type: _coconut.typing.TypeAlias  #91 (line in Coconut source)
else:  #91 (line in Coconut source)
    RealFrac = _coconut_type_alias('RealFrac', '_coconut.typing.Union[float, _Fraction, ExactNumber]', _coconut.globals())  #91 (line in Coconut source)

if TYPE_CHECKING:  #92 (line in Coconut source)
    RealFloat = _coconut.TypeAliasType("RealFloat", 'float')  # type: _coconut.typing.TypeAlias  #92 (line in Coconut source)
else:  #92 (line in Coconut source)
    RealFloat = _coconut_type_alias('RealFloat', 'float', _coconut.globals())  #92 (line in Coconut source)



@_coconut_tco  #95 (line in Coconut source)
def over(x: int, y: int) -> Rational:  #95 (line in Coconut source)
    """
    import Data.Ratio
    over :: Integral a => a -> a -> Ratio a
    over = (%)
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(_Fraction)(x, y)  #101 (line in Coconut source)


# Num:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(over)  #95 (line in Coconut source)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", bound='Num', infer_variance=True)  #107 (line in Coconut source)

def negate(x: _coconut_typevar_N_0) -> _coconut_typevar_N_0:  #107 (line in Coconut source)
    """
    negate :: Num a => a -> a
    """  #110 (line in Coconut source)
    return -x  # type: ignore  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(negate)  #107 (line in Coconut source)


_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", bound='Num', infer_variance=True)  #114 (line in Coconut source)

@_coconut_tco  #118 (line in Coconut source)
def abs(x: _coconut_typevar_N_1) -> _coconut_typevar_N_1:  #114 (line in Coconut source)
    """
    abs :: Num a => a -> a
    -- (Haskell's abs of a complex number is complex too)
    """  #118 (line in Coconut source)
    if (_coconut.isinstance)(x, complex):  # type: ignore  #119 (line in Coconut source)
        return _coconut_tail_call_of(complex)(_abs(x))  # type: ignore  #119 (line in Coconut source)
    return _coconut_tail_call_of(_abs)(x)  # type: ignore  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(abs)  #114 (line in Coconut source)


if TYPE_CHECKING:  #122 (line in Coconut source)
    _coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", bound='Num', infer_variance=True)  #122 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    def signum(x: _coconut_typevar_N_2) -> _coconut_typevar_N_2:  #122 (line in Coconut source)
        """
    signum :: Num a => a -> a
    """  #122 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(complex, _coconut.typing.cast(complex, None))  # type: ignore  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #127 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  # type: ignore  #127 (line in Coconut source)
            _coconut_case_x_0 = x  # type: ignore  #127 (line in Coconut source)
            return _coconut_case_x_0 / _abs(_coconut_case_x_0) if _coconut_case_x_0 else _coconut_case_x_0  # type: ignore  #127 (line in Coconut source)
        if (defines)(x, "__signum__"):  #128 (line in Coconut source)
            return method(x, "__signum__")()  #128 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #129 (line in Coconut source)
        if isNaN(_coconut_case_x_1):  #129 (line in Coconut source)
            return _coconut_case_x_1  #129 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #130 (line in Coconut source)
        return type(_coconut_case_x_2)((_coconut_case_x_2 > 0) - (_coconut_case_x_2 < 0))  #130 (line in Coconut source)


else:  #122 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    @_coconut_match_params('0 x')  #122 (line in Coconut source)
    def signum(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #122 (line in Coconut source)
        """
    signum :: Num a => a -> a
    """  #122 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #122 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #122 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #122 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #122 (line in Coconut source)
        if not _coconut_match_check_0:  # type: ignore  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #127 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #127 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #127 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, complex):  # type: ignore  #127 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  # type: ignore  #127 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #127 (line in Coconut source)
                        _coconut_match_check_0 = True  # type: ignore  #127 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #127 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #127 (line in Coconut source)

                return x / _abs(x) if x else x  # type: ignore  #127 (line in Coconut source)

        if not _coconut_match_check_0:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #128 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #128 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #128 (line in Coconut source)
                if not _coconut_match_kwargs:  #128 (line in Coconut source)
                    _coconut_match_check_0 = True  #128 (line in Coconut source)
            if _coconut_match_check_0:  #128 (line in Coconut source)
                x = _coconut_match_set_name_x  #128 (line in Coconut source)
                if (defines)(x, "__signum__"):  #128 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__signum__"))()  #128 (line in Coconut source)
                else:  #128 (line in Coconut source)
                    _coconut_match_check_0 = False  #128 (line in Coconut source)

        if not _coconut_match_check_0:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #129 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #129 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #129 (line in Coconut source)
                if not _coconut_match_kwargs:  #129 (line in Coconut source)
                    _coconut_match_check_0 = True  #129 (line in Coconut source)
            if _coconut_match_check_0:  #129 (line in Coconut source)
                x = _coconut_match_set_name_x  #129 (line in Coconut source)
                if isNaN(x):  #129 (line in Coconut source)

                    return x  #129 (line in Coconut source)
                else:  #129 (line in Coconut source)
                    _coconut_match_check_0 = False  #129 (line in Coconut source)

        if not _coconut_match_check_0:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #130 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #130 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #130 (line in Coconut source)
                if not _coconut_match_kwargs:  #130 (line in Coconut source)
                    _coconut_match_check_0 = True  #130 (line in Coconut source)
            if _coconut_match_check_0:  #130 (line in Coconut source)
                x = _coconut_match_set_name_x  #130 (line in Coconut source)

                return _coconut_tail_call_of(type(x))((x > 0) - (x < 0))  #130 (line in Coconut source)



        if _coconut_match_check_0 is False:  #122 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def signum[N <: Num]', _coconut_match_args, _coconut_match_kwargs)  #122 (line in Coconut source)




def fromInteger(x: int) -> int:  #133 (line in Coconut source)
    """
    fromInteger :: Num a => Integer -> a
    """  #136 (line in Coconut source)
    return x  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromInteger)  #133 (line in Coconut source)


_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", bound='Num', infer_variance=True)  #140 (line in Coconut source)

def subtract(x: _coconut_typevar_N_3, y: _coconut_typevar_N_3) -> _coconut_typevar_N_3:  #140 (line in Coconut source)
    """
    subtract :: Num a => a -> a -> a
    -- subtract(x, y) == y - x
    """  #144 (line in Coconut source)
    return y - x  # type: ignore  #145 (line in Coconut source)


# Real:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subtract)  #140 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def toRational(x: Real) -> Rational:  #151 (line in Coconut source)
    """
    toRational :: Real a => a -> Rational
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(_Fraction)(x)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRational)  #151 (line in Coconut source)


def realToFrac(x: Real) -> float:  #158 (line in Coconut source)
    """
    realToFrac :: (Real a, Fractional b) => a -> b
    """  #161 (line in Coconut source)
    return float(x)  #162 (line in Coconut source)


# Integral:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(realToFrac)  #158 (line in Coconut source)


def _check_zero(y: int) -> None:  #168 (line in Coconut source)
    if y == 0:  #169 (line in Coconut source)
        raise ZeroDivisionError("divide by zero")  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_zero)  #168 (line in Coconut source)


def quot(x: int, y: int) -> int:  #173 (line in Coconut source)
    """
    quot :: Integral a => a -> a -> a
    -- integer division truncated toward zero
    """  #177 (line in Coconut source)
    _check_zero(y)  #178 (line in Coconut source)
    q = abs(x) // abs(y)  #179 (line in Coconut source)
    return q if (x >= 0) == (y >= 0) else -q  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quot)  #173 (line in Coconut source)


def rem(x: int, y: int) -> int:  #183 (line in Coconut source)
    """
    rem :: Integral a => a -> a -> a
    -- quot(x, y) * y + rem(x, y) == x
    """  #187 (line in Coconut source)
    return x - quot(x, y) * y  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rem)  #183 (line in Coconut source)


def div(x: int, y: int) -> int:  #191 (line in Coconut source)
    """
    div :: Integral a => a -> a -> a
    -- integer division truncated toward negative infinity
    """  #195 (line in Coconut source)
    return x // y  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(div)  #191 (line in Coconut source)


def mod(x: int, y: int) -> int:  #199 (line in Coconut source)
    """
    mod :: Integral a => a -> a -> a
    -- div(x, y) * y + mod(x, y) == x
    """  #203 (line in Coconut source)
    return x % y  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mod)  #199 (line in Coconut source)


def quotRem(x: int, y: int) -> (_coconut.typing.Tuple[int, int]):  #207 (line in Coconut source)
    """
    quotRem :: Integral a => a -> a -> (a, a)
    """  #210 (line in Coconut source)
    return (quot(x, y), rem(x, y))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quotRem)  #207 (line in Coconut source)


def divMod(x: int, y: int) -> (_coconut.typing.Tuple[int, int]):  #214 (line in Coconut source)
    """
    divMod :: Integral a => a -> a -> (a, a)
    """  #217 (line in Coconut source)
    return divmod(x, y)  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(divMod)  #214 (line in Coconut source)


def toInteger(x: int) -> int:  #221 (line in Coconut source)
    """
    toInteger :: Integral a => a -> Integer
    """  #224 (line in Coconut source)
    return int(x)  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toInteger)  #221 (line in Coconut source)


def fromIntegral(x: int) -> int:  #228 (line in Coconut source)
    """
    fromIntegral :: (Integral a, Num b) => a -> b
    """  #231 (line in Coconut source)
    return x  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromIntegral)  #228 (line in Coconut source)


def even(x: int) -> bool:  #235 (line in Coconut source)
    """
    even :: Integral a => a -> Bool
    """  #238 (line in Coconut source)
    return x % 2 == 0  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(even)  #235 (line in Coconut source)


def odd(x: int) -> bool:  #242 (line in Coconut source)
    """
    odd :: Integral a => a -> Bool
    """  #245 (line in Coconut source)
    return x % 2 == 1  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(odd)  #242 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def gcd(x: int, y: int) -> int:  #249 (line in Coconut source)
    """
    gcd :: Integral a => a -> a -> a
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of(_math.gcd)(x, y)  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gcd)  #249 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def lcm(x: int, y: int) -> int:  #256 (line in Coconut source)
    """
    lcm :: Integral a => a -> a -> a
    """  #259 (line in Coconut source)
    if x == 0 or y == 0:  #260 (line in Coconut source)
        return 0  #260 (line in Coconut source)
    return _coconut_tail_call_of(abs)(x // gcd(x, y) * y)  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lcm)  #256 (line in Coconut source)


_coconut_typevar_N_4 = _coconut.typing.TypeVar("_coconut_typevar_N_4", bound='Num', infer_variance=True)  #263 (line in Coconut source)

def power(x: _coconut_typevar_N_4, n: int) -> _coconut_typevar_N_4:  #263 (line in Coconut source)
    """
    power :: (Num a, Integral b) => a -> b -> a
    power = (^)
    """  #267 (line in Coconut source)
    if n < 0:  #268 (line in Coconut source)
        raise ValueError("Negative exponent")  #269 (line in Coconut source)
    return x**n  # type: ignore  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(power)  #263 (line in Coconut source)


_coconut_typevar_N_5 = _coconut.typing.TypeVar("_coconut_typevar_N_5", bound='Fractional', infer_variance=True)  #273 (line in Coconut source)

def fracPower(x: _coconut_typevar_N_5, n: int) -> _coconut_typevar_N_5:  #273 (line in Coconut source)
    """
    fracPower :: (Fractional a, Integral b) => a -> b -> a
    fracPower = (^^)
    """  #277 (line in Coconut source)
    return x**n  # type: ignore  #278 (line in Coconut source)


# Fractional:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fracPower)  #273 (line in Coconut source)


_coconut_typevar_N_6 = _coconut.typing.TypeVar("_coconut_typevar_N_6", bound='Fractional', infer_variance=True)  #284 (line in Coconut source)

def recip(x: _coconut_typevar_N_6) -> _coconut_typevar_N_6:  #284 (line in Coconut source)
    """
    recip :: Fractional a => a -> a
    """  #287 (line in Coconut source)
    return 1 / x  # type: ignore  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recip)  #284 (line in Coconut source)


def fromRational(x: Rational) -> Rational:  #291 (line in Coconut source)
    """
    fromRational :: Fractional a => Rational -> a
    """  #294 (line in Coconut source)
    return x  #295 (line in Coconut source)


# Floating:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRational)  #291 (line in Coconut source)


_coconut_typevar_N_7 = _coconut.typing.TypeVar("_coconut_typevar_N_7", bound='FloatingNumber', infer_variance=True)  #303 (line in Coconut source)
class _FloatingFunction(T.Protocol):  #301 (line in Coconut source)
    @T.overload  #302 (line in Coconut source)
    def __call__(self, x: _coconut_typevar_N_7, /) -> _coconut_typevar_N_7:  #303 (line in Coconut source)
        ...  #303 (line in Coconut source)


    @T.overload  #305 (line in Coconut source)
    def __call__(self, x: _coconut.typing.Union[T.SupportsFloat, T.SupportsIndex], /) -> float:  #306 (line in Coconut source)
        ...  #306 (line in Coconut source)


    @T.overload  #308 (line in Coconut source)
    def __call__(self, x: complex, /) -> complex:  #309 (line in Coconut source)
        ...  #309 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #309 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #309 (line in Coconut source)

def _floating(  #312 (line in Coconut source)
    name: str,  #313 (line in Coconut source)
    for_float: _coconut.typing.Callable[..., T.Any],  #314 (line in Coconut source)
    for_complex: _coconut.typing.Callable[[complex], complex]  #315 (line in Coconut source)
    ) -> _FloatingFunction:  #316 (line in Coconut source)
    """A method of Floating, which is quick for a float, since that's what's checked first."""  #317 (line in Coconut source)
    method_name = f"__{name}__"  #318 (line in Coconut source)

    @_coconut_tco  #320 (line in Coconut source)
    def func(x: T.Any) -> T.Any:  #320 (line in Coconut source)
        if type(x) is float:  #321 (line in Coconut source)
            return _coconut_tail_call_of(for_float)(x)  #321 (line in Coconut source)
        return _coconut_tail_call_of(_by_type)(x)  #321 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(func, None, lambda: {"T": lambda: T})  #320 (line in Coconut source)


    if TYPE_CHECKING:  #323 (line in Coconut source)
        @_coconut_tco  #323 (line in Coconut source)
        def _by_type(x: T.Any) -> T.Any:  #323 (line in Coconut source)

            _coconut_case_instance_1 = _coconut.instance_of(complex, _coconut.typing.cast(complex, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #325 (line in Coconut source)
            if _coconut.is_instance(x, _coconut_case_instance_1):  #325 (line in Coconut source)
                _coconut_case_x_3 = x  #325 (line in Coconut source)
                return for_complex(_coconut_case_x_3)  #325 (line in Coconut source)
            # (even if it can be turned into a float)
            _coconut_case_x_4 = x  #327 (line in Coconut source)
            if (hasattr)(_coconut_case_x_4, method_name):  #327 (line in Coconut source)
                return getattr(_coconut_case_x_4, method_name)()  #327 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #328 (line in Coconut source)
            if (hasattr)(_coconut_case_x_5, "__float__") or (hasattr)(_coconut_case_x_5, "__index__"):  #328 (line in Coconut source)
                return for_float(_coconut_case_x_5)  #328 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #329 (line in Coconut source)
            raise TypeError(  #330 (line in Coconut source)
                f"no Floating instance for {type(_coconut_case_x_6)}, to find the {name} of {_coconut_case_x_6!r}")  #331 (line in Coconut source)

    else:  #323 (line in Coconut source)
        @_coconut_tco  #323 (line in Coconut source)
        @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'}, closure={"T": lambda: T})  #323 (line in Coconut source)
        def _by_type(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #323 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #323 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #323 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #323 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #323 (line in Coconut source)
            if not _coconut_match_check_1:  #325 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #325 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #325 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #325 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_4, complex):  #325 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4  #325 (line in Coconut source)
                        if not _coconut_match_kwargs:  #325 (line in Coconut source)
                            _coconut_match_check_1 = True  #325 (line in Coconut source)
                if _coconut_match_check_1:  #325 (line in Coconut source)
                    x = _coconut_match_set_name_x  #325 (line in Coconut source)

                    return _coconut_tail_call_of(for_complex)(x)  #325 (line in Coconut source)


            if not _coconut_match_check_1:  #327 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #327 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #327 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #327 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #327 (line in Coconut source)
                    if not _coconut_match_kwargs:  #327 (line in Coconut source)
                        _coconut_match_check_1 = True  #327 (line in Coconut source)
                if _coconut_match_check_1:  #327 (line in Coconut source)
                    x = _coconut_match_set_name_x  #327 (line in Coconut source)
                    if (hasattr)(x, method_name):  #327 (line in Coconut source)

                        return _coconut_tail_call_of(getattr(x, method_name))()  #327 (line in Coconut source)
                    else:  #327 (line in Coconut source)
                        _coconut_match_check_1 = False  #327 (line in Coconut source)

            if not _coconut_match_check_1:  #328 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #328 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #328 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #328 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #328 (line in Coconut source)
                    if not _coconut_match_kwargs:  #328 (line in Coconut source)
                        _coconut_match_check_1 = True  #328 (line in Coconut source)
                if _coconut_match_check_1:  #328 (line in Coconut source)
                    x = _coconut_match_set_name_x  #328 (line in Coconut source)
                    if (hasattr)(x, "__float__") or (hasattr)(x, "__index__"):  #328 (line in Coconut source)

                        return _coconut_tail_call_of(for_float)(x)  #328 (line in Coconut source)
                    else:  #328 (line in Coconut source)
                        _coconut_match_check_1 = False  #328 (line in Coconut source)

            if not _coconut_match_check_1:  #329 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #329 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #329 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #329 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #329 (line in Coconut source)
                    if not _coconut_match_kwargs:  #329 (line in Coconut source)
                        _coconut_match_check_1 = True  #329 (line in Coconut source)
                if _coconut_match_check_1:  #329 (line in Coconut source)
                    x = _coconut_match_set_name_x  #329 (line in Coconut source)

                    raise TypeError(  #330 (line in Coconut source)
                        f"no Floating instance for {type(x)}, to find the {name} of {x!r}")  #331 (line in Coconut source)


            if _coconut_match_check_1 is False:  #323 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _by_type', _coconut_match_args, _coconut_match_kwargs)  #323 (line in Coconut source)




    func.__name__ = func.__qualname__ = name  # NOQA (naming a new function)  #334 (line in Coconut source)
    func.__doc__ = f"{name} :: Floating a => a -> a"  # NOQA (documenting a new function)  #335 (line in Coconut source)
    return T.cast(_FloatingFunction, func)  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_floating)  #312 (line in Coconut source)


exp = _floating("exp", _math.exp, _cmath.exp)  #339 (line in Coconut source)
log = _floating("log", _math.log, _cmath.log)  #340 (line in Coconut source)
sqrt = _floating("sqrt", _math.sqrt, _cmath.sqrt)  #341 (line in Coconut source)
sin = _floating("sin", _math.sin, _cmath.sin)  #342 (line in Coconut source)
cos = _floating("cos", _math.cos, _cmath.cos)  #343 (line in Coconut source)
tan = _floating("tan", _math.tan, _cmath.tan)  #344 (line in Coconut source)
asin = _floating("asin", _math.asin, _cmath.asin)  #345 (line in Coconut source)
acos = _floating("acos", _math.acos, _cmath.acos)  #346 (line in Coconut source)
atan = _floating("atan", _math.atan, _cmath.atan)  #347 (line in Coconut source)
sinh = _floating("sinh", _math.sinh, _cmath.sinh)  #348 (line in Coconut source)
cosh = _floating("cosh", _math.cosh, _cmath.cosh)  #349 (line in Coconut source)
tanh = _floating("tanh", _math.tanh, _cmath.tanh)  #350 (line in Coconut source)
asinh = _floating("asinh", _math.asinh, _cmath.asinh)  #351 (line in Coconut source)
acosh = _floating("acosh", _math.acosh, _cmath.acosh)  #352 (line in Coconut source)
atanh = _floating("atanh", _math.atanh, _cmath.atanh)  #353 (line in Coconut source)
log1p = _floating("log1p", _math.log1p, lambda z: _cmath.log(1 + z))  #354 (line in Coconut source)
expm1 = _floating("expm1", _math.expm1, lambda z: _cmath.exp(z) - 1)  #355 (line in Coconut source)


if TYPE_CHECKING:  #358 (line in Coconut source)
    @_coconut.typing.overload  #358 (line in Coconut source)
    @_coconut_tco  #358 (line in Coconut source)
    def logBase(base: float, x: float) -> float:  #358 (line in Coconut source)
        """
    logBase :: Floating a => a -> a -> a
    """  #358 (line in Coconut source)

        if _coconut.bool():  #364 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(float, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(float, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(float, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(float, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #364 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(float, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(float, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(float, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(float, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #364 (line in Coconut source)
            _coconut_case_base_0 = base  #367 (line in Coconut source)
            _coconut_case_x_7 = x  #367 (line in Coconut source)
            return _math.log(_coconut_case_x_7, _coconut_case_base_0)  #367 (line in Coconut source)
        raise _coconut.NotImplementedError  #368 (line in Coconut source)
    @_coconut.typing.overload  #358 (line in Coconut source)
    @_coconut_tco  #358 (line in Coconut source)
    def logBase(base: T.Any, x: T.Any) -> T.Any:  #358 (line in Coconut source)
        """
    logBase :: Floating a => a -> a -> a
    """  #358 (line in Coconut source)

        _coconut_case_item_0 = base  #364 (line in Coconut source)
        _coconut_case_item_1 = x  #364 (line in Coconut source)
        if _coconut.bool():  #364 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #364 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #364 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(float, None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(float, None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(int, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #364 (line in Coconut source)
            _coconut_case_base_0 = _coconut_case_x_7 = _coconut_sentinel  #364 (line in Coconut source)
            return _math.log(_coconut_case_x_7, _coconut_case_base_0)  #367 (line in Coconut source)
        raise _coconut.NotImplementedError  #368 (line in Coconut source)
    @_coconut_tco  #358 (line in Coconut source)
    def logBase(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #358 (line in Coconut source)
        """
    logBase :: Floating a => a -> a -> a
    """  #358 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #358 (line in Coconut source)
else:  #358 (line in Coconut source)
    @_coconut_tco  #358 (line in Coconut source)
    @_coconut_match_params('0 base, x')  #358 (line in Coconut source)
    def logBase(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #358 (line in Coconut source)
        """
    logBase :: Floating a => a -> a -> a
    """  #358 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #358 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #358 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #358 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #358 (line in Coconut source)
        if not _coconut_match_check_2:  #364 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #364 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("base" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #364 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("base")  #364 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #364 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_8, (int, float)):  #364 (line in Coconut source)
                    _coconut_match_set_name_base = _coconut_match_temp_8  #364 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_9, (int, float)):  #364 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9  #364 (line in Coconut source)
                        if not _coconut_match_kwargs:  #364 (line in Coconut source)
                            _coconut_match_check_2 = True  #364 (line in Coconut source)
            if _coconut_match_check_2:  #364 (line in Coconut source)
                base = _coconut_match_set_name_base  #364 (line in Coconut source)
                x = _coconut_match_set_name_x  #364 (line in Coconut source)

                return _coconut_tail_call_of(_math.log)(x, base)  #367 (line in Coconut source)

        if not _coconut_match_check_2:  #368 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #368 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("base" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #368 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("base")  #368 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #368 (line in Coconut source)
                _coconut_match_set_name_base = _coconut_match_temp_10  #368 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11  #368 (line in Coconut source)
                if not _coconut_match_kwargs:  #368 (line in Coconut source)
                    _coconut_match_check_2 = True  #368 (line in Coconut source)
            if _coconut_match_check_2:  #368 (line in Coconut source)
                base = _coconut_match_set_name_base  #368 (line in Coconut source)
                x = _coconut_match_set_name_x  #368 (line in Coconut source)

                return log(x) / log(base)  #368 (line in Coconut source)



        if _coconut_match_check_2 is False:  #358 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def logBase', _coconut_match_args, _coconut_match_kwargs)  #358 (line in Coconut source)




if TYPE_CHECKING:  #371 (line in Coconut source)
    @_coconut.typing.overload  #371 (line in Coconut source)
    @_coconut_tco  #371 (line in Coconut source)
    def atan2(y: T.SupportsFloat, x: T.SupportsFloat) -> float:  #371 (line in Coconut source)
        """
    atan2 :: RealFloat a => a -> a -> a
    -- atan2(y, x) is the angle of the point (x, y)
    """  #371 (line in Coconut source)

        _coconut_case_instance_2 = _coconut.instance_of(FloatingNumber, _coconut.typing.cast(FloatingNumber, None))  # type: ignore[attr-defined]  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #378 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_2):  # type: ignore[attr-defined]  #378 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.SupportsFloat, None)), FloatingNumber) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(FloatingNumber, _coconut.typing.cast(FloatingNumber, None))), _coconut.typing.cast(T.SupportsFloat, None)))  # type: ignore[attr-defined]  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #378 (line in Coconut source)
            _coconut_case_y_0 = y  # type: ignore[attr-defined]  #378 (line in Coconut source)
            return _coconut_case_y_0.__atan2__(x)  # type: ignore[attr-defined]  #378 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(FloatingNumber, _coconut.typing.cast(FloatingNumber, None))  # type: ignore[attr-defined]  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #379 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_3):  # type: ignore[attr-defined]  #379 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.SupportsFloat, None)), FloatingNumber) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(FloatingNumber, _coconut.typing.cast(FloatingNumber, None))), _coconut.typing.cast(T.SupportsFloat, None)))  # type: ignore[attr-defined]  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #379 (line in Coconut source)
            _coconut_case_x_8 = x  # type: ignore[attr-defined]  #379 (line in Coconut source)
            return _coconut_case_x_8.__ratan2__(y)  # type: ignore[attr-defined]  #379 (line in Coconut source)
        return _math.atan2(y, x)  #380 (line in Coconut source)


    # RealFrac:


    @_coconut.typing.overload  #371 (line in Coconut source)
    @_coconut_tco  #371 (line in Coconut source)
    def atan2(y: T.Any, x: T.Any) -> T.Any:  #371 (line in Coconut source)
        """
    atan2 :: RealFloat a => a -> a -> a
    -- atan2(y, x) is the angle of the point (x, y)
    """  #371 (line in Coconut source)

        _coconut_case_instance_4 = _coconut.instance_of(FloatingNumber, _coconut.typing.cast(FloatingNumber, None))  # type: ignore[attr-defined]  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #378 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_4):  # type: ignore[attr-defined]  #378 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), FloatingNumber) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(FloatingNumber, _coconut.typing.cast(FloatingNumber, None))), _coconut.typing.cast(T.Any, None)))  # type: ignore[attr-defined]  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #378 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.SupportsFloat, None)), FloatingNumber) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.SupportsFloat, None)), _coconut.instance_of(FloatingNumber, _coconut.typing.cast(FloatingNumber, None)))))  # type: ignore[attr-defined]  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #378 (line in Coconut source)
            _coconut_case_y_0 = y  # type: ignore[attr-defined]  #378 (line in Coconut source)
            return _coconut_case_y_0.__atan2__(x)  # type: ignore[attr-defined]  #378 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(FloatingNumber, _coconut.typing.cast(FloatingNumber, None))  # type: ignore[attr-defined]  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #379 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_5):  # type: ignore[attr-defined]  #379 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), FloatingNumber) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(FloatingNumber, _coconut.typing.cast(FloatingNumber, None))), _coconut.typing.cast(T.Any, None)))  # type: ignore[attr-defined]  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #379 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.SupportsFloat, None)), FloatingNumber) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.SupportsFloat, None)), _coconut.instance_of(FloatingNumber, _coconut.typing.cast(FloatingNumber, None)))))  # type: ignore[attr-defined]  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #379 (line in Coconut source)
            _coconut_case_x_8 = x  # type: ignore[attr-defined]  #379 (line in Coconut source)
            return _coconut_case_x_8.__ratan2__(y)  # type: ignore[attr-defined]  #379 (line in Coconut source)
        return _math.atan2(y, x)  #380 (line in Coconut source)





    @_coconut_tco  #371 (line in Coconut source)
    def atan2(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #371 (line in Coconut source)
        """
    atan2 :: RealFloat a => a -> a -> a
    -- atan2(y, x) is the angle of the point (x, y)
    """  #371 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #371 (line in Coconut source)
else:  #371 (line in Coconut source)
    @_coconut_tco  #371 (line in Coconut source)
    @_coconut_match_params('0 y, x')  #371 (line in Coconut source)
    def atan2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #371 (line in Coconut source)
        """
    atan2 :: RealFloat a => a -> a -> a
    -- atan2(y, x) is the angle of the point (x, y)
    """  #371 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #371 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #371 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #371 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #371 (line in Coconut source)
        if not _coconut_match_check_3:  # type: ignore[attr-defined]  #378 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore[attr-defined]  #378 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("y" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  # type: ignore[attr-defined]  #378 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("y")  # type: ignore[attr-defined]  #378 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  # type: ignore[attr-defined]  #378 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_12, FloatingNumber):  # type: ignore[attr-defined]  #378 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_12  # type: ignore[attr-defined]  #378 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_13  # type: ignore[attr-defined]  #378 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore[attr-defined]  #378 (line in Coconut source)
                        _coconut_match_check_3 = True  # type: ignore[attr-defined]  #378 (line in Coconut source)
            if _coconut_match_check_3:  # type: ignore[attr-defined]  #378 (line in Coconut source)
                y = _coconut_match_set_name_y  # type: ignore[attr-defined]  #378 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore[attr-defined]  #378 (line in Coconut source)

                return _coconut_tail_call_of(y.__atan2__)(x)  # type: ignore[attr-defined]  #378 (line in Coconut source)

        if not _coconut_match_check_3:  # type: ignore[attr-defined]  #379 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore[attr-defined]  #379 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("y" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  # type: ignore[attr-defined]  #379 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("y")  # type: ignore[attr-defined]  #379 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  # type: ignore[attr-defined]  #379 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_14  # type: ignore[attr-defined]  #379 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_15, FloatingNumber):  # type: ignore[attr-defined]  #379 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_15  # type: ignore[attr-defined]  #379 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore[attr-defined]  #379 (line in Coconut source)
                        _coconut_match_check_3 = True  # type: ignore[attr-defined]  #379 (line in Coconut source)
            if _coconut_match_check_3:  # type: ignore[attr-defined]  #379 (line in Coconut source)
                y = _coconut_match_set_name_y  # type: ignore[attr-defined]  #379 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore[attr-defined]  #379 (line in Coconut source)

                return _coconut_tail_call_of(x.__ratan2__)(y)  # type: ignore[attr-defined]  #379 (line in Coconut source)

        if not _coconut_match_check_3:  #380 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #380 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("y" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #380 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("y")  #380 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #380 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_16  #380 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_17  #380 (line in Coconut source)
                if not _coconut_match_kwargs:  #380 (line in Coconut source)
                    _coconut_match_check_3 = True  #380 (line in Coconut source)
            if _coconut_match_check_3:  #380 (line in Coconut source)
                y = _coconut_match_set_name_y  #380 (line in Coconut source)
                x = _coconut_match_set_name_x  #380 (line in Coconut source)

                return _coconut_tail_call_of(_math.atan2)(y, x)  #380 (line in Coconut source)






        if _coconut_match_check_3 is False:  #371 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def atan2', _coconut_match_args, _coconut_match_kwargs)  #371 (line in Coconut source)




def truncate(x: RealFrac) -> int:  #386 (line in Coconut source)
    """
    truncate :: (RealFrac a, Integral b) => a -> b
    -- truncate toward zero
    """  #390 (line in Coconut source)
    return int(x)  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(truncate)  #386 (line in Coconut source)


def properFraction(x: RealFrac) -> (_coconut.typing.Tuple[int, RealFrac]):  #394 (line in Coconut source)
    """
    properFraction :: (RealFrac a, Integral b) => a -> (b, a)
    -- properFraction(x) == (n, f) where x == n + f, n is x truncated
    --  toward zero, and f has the same sign as x
    """  #399 (line in Coconut source)
    _coconut_where_n_0 = truncate(x)  #401 (line in Coconut source)


    return (_coconut_where_n_0, x - _coconut_where_n_0)  #400 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(properFraction)  #394 (line in Coconut source)


@or_builtin(_builtins.round)  #404 (line in Coconut source)
@_coconut_tco  #405 (line in Coconut source)
@_coconut_lazy_annotated  #405 (line in Coconut source)
def round(x: RealFrac) -> int:  #405 (line in Coconut source)
    """
    round :: (RealFrac a, Integral b) => a -> b
    -- round to the nearest integer, rounding halves to even, as in Haskell
    --  (given a number of digits as well, this is Python's round)
    """  #410 (line in Coconut source)
    return _coconut_tail_call_of(_round)(x)  #411 (line in Coconut source)



@_coconut_tco  #414 (line in Coconut source)
def ceiling(x: RealFrac) -> int:  #414 (line in Coconut source)
    """
    ceiling :: (RealFrac a, Integral b) => a -> b
    """  #417 (line in Coconut source)
    return _coconut_tail_call_of(_math.ceil)(x)  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ceiling)  #414 (line in Coconut source)


@_coconut_tco  #421 (line in Coconut source)
def floor(x: RealFrac) -> int:  #421 (line in Coconut source)
    """
    floor :: (RealFrac a, Integral b) => a -> b
    """  #424 (line in Coconut source)
    return _coconut_tail_call_of(_math.floor)(x)  #425 (line in Coconut source)


# RealFloat:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(floor)  #421 (line in Coconut source)


if TYPE_CHECKING:  #431 (line in Coconut source)
    @_coconut_tco  #431 (line in Coconut source)
    def isNaN(x: T.Any) -> bool:  #431 (line in Coconut source)
        """
    isNaN :: RealFloat a => a -> Bool
    """  #431 (line in Coconut source)

        _coconut_case_instance_6 = _coconut.instance_of(FloatingNumber, _coconut.typing.cast(FloatingNumber, None))  # type: ignore[attr-defined]  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #436 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_6):  # type: ignore[attr-defined]  #436 (line in Coconut source)
            _coconut_case_x_9 = x  # type: ignore[attr-defined]  #436 (line in Coconut source)
            return _coconut_case_x_9.__isNaN__()  # type: ignore[attr-defined]  #436 (line in Coconut source)
        return _math.isnan(x)  #437 (line in Coconut source)


else:  #431 (line in Coconut source)
    @_coconut_tco  #431 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'bool'})  #431 (line in Coconut source)
    def isNaN(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #431 (line in Coconut source)
        """
    isNaN :: RealFloat a => a -> Bool
    """  #431 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #431 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #431 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #431 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #431 (line in Coconut source)
        if not _coconut_match_check_4:  # type: ignore[attr-defined]  #436 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore[attr-defined]  #436 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore[attr-defined]  #436 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore[attr-defined]  #436 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_18, FloatingNumber):  # type: ignore[attr-defined]  #436 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_18  # type: ignore[attr-defined]  #436 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore[attr-defined]  #436 (line in Coconut source)
                        _coconut_match_check_4 = True  # type: ignore[attr-defined]  #436 (line in Coconut source)
            if _coconut_match_check_4:  # type: ignore[attr-defined]  #436 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore[attr-defined]  #436 (line in Coconut source)

                return _coconut_tail_call_of(x.__isNaN__)()  # type: ignore[attr-defined]  #436 (line in Coconut source)

        if not _coconut_match_check_4:  #437 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #437 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #437 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #437 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_19  #437 (line in Coconut source)
                if not _coconut_match_kwargs:  #437 (line in Coconut source)
                    _coconut_match_check_4 = True  #437 (line in Coconut source)
            if _coconut_match_check_4:  #437 (line in Coconut source)
                x = _coconut_match_set_name_x  #437 (line in Coconut source)

                return _coconut_tail_call_of(_math.isnan)(x)  #437 (line in Coconut source)



        if _coconut_match_check_4 is False:  #431 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def isNaN', _coconut_match_args, _coconut_match_kwargs)  #431 (line in Coconut source)




if TYPE_CHECKING:  #440 (line in Coconut source)
    @_coconut_tco  #440 (line in Coconut source)
    def isInfinite(x: T.Any) -> bool:  #440 (line in Coconut source)
        """
    isInfinite :: RealFloat a => a -> Bool
    """  #440 (line in Coconut source)

        _coconut_case_instance_7 = _coconut.instance_of(FloatingNumber, _coconut.typing.cast(FloatingNumber, None))  # type: ignore[attr-defined]  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #445 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_7):  # type: ignore[attr-defined]  #445 (line in Coconut source)
            _coconut_case_x_10 = x  # type: ignore[attr-defined]  #445 (line in Coconut source)
            return _coconut_case_x_10.__isInfinite__()  # type: ignore[attr-defined]  #445 (line in Coconut source)
        return _math.isinf(x)  #446 (line in Coconut source)


else:  #440 (line in Coconut source)
    @_coconut_tco  #440 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'bool'})  #440 (line in Coconut source)
    def isInfinite(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #440 (line in Coconut source)
        """
    isInfinite :: RealFloat a => a -> Bool
    """  #440 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #440 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #440 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #440 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #440 (line in Coconut source)
        if not _coconut_match_check_5:  # type: ignore[attr-defined]  #445 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore[attr-defined]  #445 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore[attr-defined]  #445 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore[attr-defined]  #445 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_20, FloatingNumber):  # type: ignore[attr-defined]  #445 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20  # type: ignore[attr-defined]  #445 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore[attr-defined]  #445 (line in Coconut source)
                        _coconut_match_check_5 = True  # type: ignore[attr-defined]  #445 (line in Coconut source)
            if _coconut_match_check_5:  # type: ignore[attr-defined]  #445 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore[attr-defined]  #445 (line in Coconut source)

                return _coconut_tail_call_of(x.__isInfinite__)()  # type: ignore[attr-defined]  #445 (line in Coconut source)

        if not _coconut_match_check_5:  #446 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #446 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #446 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #446 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_21  #446 (line in Coconut source)
                if not _coconut_match_kwargs:  #446 (line in Coconut source)
                    _coconut_match_check_5 = True  #446 (line in Coconut source)
            if _coconut_match_check_5:  #446 (line in Coconut source)
                x = _coconut_match_set_name_x  #446 (line in Coconut source)

                return _coconut_tail_call_of(_math.isinf)(x)  #446 (line in Coconut source)



        if _coconut_match_check_5 is False:  #440 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def isInfinite', _coconut_match_args, _coconut_match_kwargs)  #440 (line in Coconut source)




def floatRadix(x: float) -> int:  #449 (line in Coconut source)
    """
    floatRadix :: RealFloat a => a -> Integer
    """  #452 (line in Coconut source)
    return _sys.float_info.radix  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(floatRadix)  #449 (line in Coconut source)


def floatDigits(x: float) -> int:  #456 (line in Coconut source)
    """
    floatDigits :: RealFloat a => a -> Int
    """  #459 (line in Coconut source)
    return _sys.float_info.mant_dig  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(floatDigits)  #456 (line in Coconut source)


def floatRange(x: float) -> (_coconut.typing.Tuple[int, int]):  #463 (line in Coconut source)
    """
    floatRange :: RealFloat a => a -> (Int, Int)
    """  #466 (line in Coconut source)
    return (_sys.float_info.min_exp, _sys.float_info.max_exp)  #467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(floatRange)  #463 (line in Coconut source)


def decodeFloat(x: float) -> (_coconut.typing.Tuple[int, int]):  #470 (line in Coconut source)
    """
    decodeFloat :: RealFloat a => a -> (Integer, Int)
    -- decodeFloat(x) == (m, e) such that x == m * 2**e, where m has
    --  exactly floatDigits(x) binary digits (or is zero)
    """  #475 (line in Coconut source)
    if x == 0:  #476 (line in Coconut source)
        return (0, 0)  #477 (line in Coconut source)
    mantissa, exponent_ = _math.frexp(x)  #478 (line in Coconut source)
    digits = floatDigits(x)  #479 (line in Coconut source)
    return (int(mantissa * 2**digits), exponent_ - digits)  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFloat)  #470 (line in Coconut source)


@_coconut_tco  #483 (line in Coconut source)
def encodeFloat(m: int, e: int) -> float:  #483 (line in Coconut source)
    """
    encodeFloat :: RealFloat a => Integer -> Int -> a
    """  #486 (line in Coconut source)
    return _coconut_tail_call_of(_math.ldexp)(float(m), e)  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFloat)  #483 (line in Coconut source)


def exponent(x: float) -> int:  #490 (line in Coconut source)
    """
    exponent :: RealFloat a => a -> Int
    """  #493 (line in Coconut source)
    return 0 if x == 0 else decodeFloat(x)[1] + floatDigits(x)  #494 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exponent)  #490 (line in Coconut source)


def significand(x: float) -> float:  #497 (line in Coconut source)
    """
    significand :: RealFloat a => a -> a
    """  #500 (line in Coconut source)
    return _math.frexp(x)[0]  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(significand)  #497 (line in Coconut source)


@_coconut_tco  #504 (line in Coconut source)
def scaleFloat(n: int, x: float) -> float:  #504 (line in Coconut source)
    """
    scaleFloat :: RealFloat a => Int -> a -> a
    """  #507 (line in Coconut source)
    return _coconut_tail_call_of(_math.ldexp)(x, n)  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaleFloat)  #504 (line in Coconut source)


def isDenormalized(x: float) -> bool:  #511 (line in Coconut source)
    """
    isDenormalized :: RealFloat a => a -> Bool
    """  #514 (line in Coconut source)
    return x != 0 and abs(x) < _sys.float_info.min  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isDenormalized)  #511 (line in Coconut source)


def isNegativeZero(x: float) -> bool:  #518 (line in Coconut source)
    """
    isNegativeZero :: RealFloat a => a -> Bool
    """  #521 (line in Coconut source)
    return x == 0 and _math.copysign(1, x) < 0  #522 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNegativeZero)  #518 (line in Coconut source)


def isIEEE(x: float) -> bool:  #525 (line in Coconut source)
    """
    isIEEE :: RealFloat a => a -> Bool
    """  #528 (line in Coconut source)
    return True  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isIEEE)  #525 (line in Coconut source)


__all__ = [  #532 (line in Coconut source)
    "Int",  #533 (line in Coconut source)
    "Integer",  #534 (line in Coconut source)
    "Word",  #535 (line in Coconut source)
    "Float",  #536 (line in Coconut source)
    "Double",  #537 (line in Coconut source)
    "Rational",  #538 (line in Coconut source)
    "over",  #539 (line in Coconut source)
    "Num",  #540 (line in Coconut source)
    "Real",  #541 (line in Coconut source)
    "Integral",  #542 (line in Coconut source)
    "Fractional",  #543 (line in Coconut source)
    "Floating",  #544 (line in Coconut source)
    "RealFrac",  #545 (line in Coconut source)
    "RealFloat",  #546 (line in Coconut source)
    "negate",  #547 (line in Coconut source)
    "abs",  #548 (line in Coconut source)
    "signum",  #549 (line in Coconut source)
    "fromInteger",  #550 (line in Coconut source)
    "subtract",  #551 (line in Coconut source)
    "toRational",  #552 (line in Coconut source)
    "realToFrac",  #553 (line in Coconut source)
    "quot",  #554 (line in Coconut source)
    "rem",  #555 (line in Coconut source)
    "div",  #556 (line in Coconut source)
    "mod",  #557 (line in Coconut source)
    "quotRem",  #558 (line in Coconut source)
    "divMod",  #559 (line in Coconut source)
    "toInteger",  #560 (line in Coconut source)
    "fromIntegral",  #561 (line in Coconut source)
    "even",  #562 (line in Coconut source)
    "odd",  #563 (line in Coconut source)
    "gcd",  #564 (line in Coconut source)
    "lcm",  #565 (line in Coconut source)
    "power",  #566 (line in Coconut source)
    "fracPower",  #567 (line in Coconut source)
    "recip",  #568 (line in Coconut source)
    "fromRational",  #569 (line in Coconut source)
    "pi",  #570 (line in Coconut source)
    "exp",  #571 (line in Coconut source)
    "log",  #572 (line in Coconut source)
    "sqrt",  #573 (line in Coconut source)
    "logBase",  #574 (line in Coconut source)
    "sin",  #575 (line in Coconut source)
    "cos",  #576 (line in Coconut source)
    "tan",  #577 (line in Coconut source)
    "asin",  #578 (line in Coconut source)
    "acos",  #579 (line in Coconut source)
    "atan",  #580 (line in Coconut source)
    "sinh",  #581 (line in Coconut source)
    "cosh",  #582 (line in Coconut source)
    "tanh",  #583 (line in Coconut source)
    "asinh",  #584 (line in Coconut source)
    "acosh",  #585 (line in Coconut source)
    "atanh",  #586 (line in Coconut source)
    "log1p",  #587 (line in Coconut source)
    "expm1",  #588 (line in Coconut source)
    "truncate",  #589 (line in Coconut source)
    "properFraction",  #590 (line in Coconut source)
    "round",  #591 (line in Coconut source)
    "ceiling",  #592 (line in Coconut source)
    "floor",  #593 (line in Coconut source)
    "floatRadix",  #594 (line in Coconut source)
    "floatDigits",  #595 (line in Coconut source)
    "floatRange",  #596 (line in Coconut source)
    "decodeFloat",  #597 (line in Coconut source)
    "encodeFloat",  #598 (line in Coconut source)
    "exponent",  #599 (line in Coconut source)
    "significand",  #600 (line in Coconut source)
    "scaleFloat",  #601 (line in Coconut source)
    "isNaN",  #602 (line in Coconut source)
    "isInfinite",  #603 (line in Coconut source)
    "isDenormalized",  #604 (line in Coconut source)
    "isNegativeZero",  #605 (line in Coconut source)
    "isIEEE",  #606 (line in Coconut source)
    "atan2"]  #607 (line in Coconut source)
