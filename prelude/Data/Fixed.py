#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf5246394

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../prelude-source/Data/Fixed.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Fixed: generalized div and mod (for any Real numbers), and
fixed-precision decimal numbers.

Uni, Deci, Centi, Milli, Micro, Nano, and Pico are the fixed-precision
types, with 0, 1, 2, 3, 6, 9, and 12 decimal places:

    Centi(3.14) * 2 == Centi(6.28)
    Centi(10) / 3 == Centi(3.33)

They're exact Rationals (so everything that works on a Rational works on
them) whose arithmetic rounds down to the type's precision, as Haskell's
does. Define another precision with a subclass of Fixed:

    class Dozenths(Fixed):
        __resolution__ = 12
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #19 (line in Coconut source)
import math as _math  #20 (line in Coconut source)
from fractions import Fraction as _Fraction  #21 (line in Coconut source)
from decimal import Decimal as _Decimal  #22 (line in Coconut source)

from prelude.base.num import RealFrac  #24 (line in Coconut source)
from prelude.base.show import showParen  #25 (line in Coconut source)
from prelude.base.show import showString  #25 (line in Coconut source)
from prelude.base.show import ShowS  #25 (line in Coconut source)


@_coconut_tco  #28 (line in Coconut source)
def div_(x: RealFrac, y: RealFrac) -> int:  #28 (line in Coconut source)
    """
    div' :: (Real a, Integral b) => a -> a -> b
    -- floor division for any Real numbers
    """  #32 (line in Coconut source)
    return _coconut_tail_call_of(_math.floor)(_Fraction(x) / _Fraction(y))  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(div_)  #28 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", bound='RealFrac', infer_variance=True)  #36 (line in Coconut source)

def mod_(x: _coconut_typevar_A_0, y: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #36 (line in Coconut source)
    """
    mod' :: Real a => a -> a -> a
    -- the remainder of div_, with the sign of y; e.g. mod_(5.5, 2) == 1.5
    """  #40 (line in Coconut source)
    return x - y * div_(x, y)  # type: ignore  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mod_)  #36 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", bound='RealFrac', infer_variance=True)  #44 (line in Coconut source)

def divMod_(x: _coconut_typevar_A_1, y: _coconut_typevar_A_1) -> (_coconut.typing.Tuple[int, _coconut_typevar_A_1]):  #44 (line in Coconut source)
    """
    divMod' :: (Real a, Integral b) => a -> a -> (b, a)
    """  #47 (line in Coconut source)
    return (div_(x, y), mod_(x, y))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(divMod_)  #44 (line in Coconut source)


if TYPE_CHECKING:  #51 (line in Coconut source)
    _Number: _coconut.typing.TypeAlias = '_coconut.typing.Union[_Decimal, _Fraction, float, int, str]'  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    _Number = _coconut_type_alias('_Number', '_coconut.typing.Union[_Decimal, _Fraction, float, int, str]', _coconut.globals())  #51 (line in Coconut source)



if TYPE_CHECKING:  #54 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    def _exactly(x: _Number) -> _Fraction:  #54 (line in Coconut source)
        """The number that x is written as (0.29 is 29/100, though the float is slightly less)."""  #54 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": '_Number', "return": '_Fraction'})  #55 (line in Coconut source)
    def _exactly(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #54 (line in Coconut source)
        """The number that x is written as (0.29 is 29/100, though the float is slightly less)."""  #54 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #54 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #54 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #54 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #54 (line in Coconut source)
        if TYPE_CHECKING:  #54 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #54 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #54 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #54 (line in Coconut source)
        if not _coconut_match_check_0:  #57 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #57 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #57 (line in Coconut source)
            if TYPE_CHECKING:  #57 (line in Coconut source)
                x = _coconut_sentinel  #57 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #57 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, float):  #57 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #57 (line in Coconut source)
                    if not _coconut_match_kwargs:  #57 (line in Coconut source)
                        _coconut_match_check_0 = True  #57 (line in Coconut source)
            if _coconut_match_check_0:  #57 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #57 (line in Coconut source)
                    x = _coconut_match_set_name_x  #57 (line in Coconut source)

            if _coconut_match_check_0:  #57 (line in Coconut source)

                    return _coconut_tail_call_of(_Fraction)(repr(x))  #57 (line in Coconut source)

        if not _coconut_match_check_0:  #58 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #58 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #58 (line in Coconut source)
            if TYPE_CHECKING:  #58 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #58 (line in Coconut source)
                x = _coconut_sentinel  #58 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #58 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #58 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #58 (line in Coconut source)
                if not _coconut_match_kwargs:  #58 (line in Coconut source)
                    _coconut_match_check_0 = True  #58 (line in Coconut source)
            if _coconut_match_check_0:  #58 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #58 (line in Coconut source)
                    x = _coconut_match_set_name_x  #58 (line in Coconut source)

            if _coconut_match_check_0:  #58 (line in Coconut source)

                    return _coconut_tail_call_of(_Fraction)(x)  #58 (line in Coconut source)



        if _coconut_match_check_0 is False:  #54 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _exactly:', _coconut_match_args)  #54 (line in Coconut source)




class Fixed(_Fraction):  #61 (line in Coconut source)
    """
    newtype Fixed a = MkFixed Integer
    -- numbers with a fixed precision, stored as multiples of
    --  1/__resolution__; use one of the subclasses (Centi, Milli, ...).
    --  Centi(x) is x rounded down to a multiple of 0.01, and
    --  Centi.MkFixed(n) is n of them
    """  #68 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    __resolution__: T.ClassVar[int] = 1  #70 (line in Coconut source)

    @_coconut_tco  #72 (line in Coconut source)
    def __new__(cls, x: _Number=0) -> T.Self:  #72 (line in Coconut source)
        return _coconut_tail_call_of(cls._floored)(_exactly(x))  #73 (line in Coconut source)


    @classmethod  #75 (line in Coconut source)
    def _floored(cls, x: _coconut.typing.Union[_Fraction, int]) -> T.Self:  #76 (line in Coconut source)
        return super().__new__(cls, _math.floor(x * cls.__resolution__), cls.__resolution__)  #77 (line in Coconut source)


    @classmethod  #79 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    def MkFixed(cls, n: int) -> T.Self:  #80 (line in Coconut source)
        """The number that's n multiples of the type's resolution."""  #81 (line in Coconut source)
        return _coconut_tail_call_of(cls._floored)(_Fraction(n, cls.__resolution__))  #82 (line in Coconut source)


    @classmethod  #84 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    def __fromRational__(cls, x: _Fraction) -> T.Self:  #85 (line in Coconut source)
        return _coconut_tail_call_of(cls._floored)(x)  #85 (line in Coconut source)


    @_coconut_tco  #87 (line in Coconut source)
    def __fromEnum__(self) -> int:  #87 (line in Coconut source)
        return _coconut_tail_call_of(_math.floor)(self * _Fraction(self.__resolution__))  #87 (line in Coconut source)


    @classmethod  #89 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    def __toEnum__(cls, n: int) -> T.Self:  #90 (line in Coconut source)
        return _coconut_tail_call_of(cls.MkFixed)(n)  #90 (line in Coconut source)


    @_coconut_tco  #92 (line in Coconut source)
    def _with(self, op: _coconut.typing.Callable[[_Fraction, _Fraction], T.Any], other: T.Any, swapped: bool=False) -> T.Any:  #92 (line in Coconut source)
        """op(self, other), at self's precision; as in Haskell, two different precisions don't mix."""  #93 (line in Coconut source)
        if (not (isinstance)(other, (int, float, _Fraction)) or (isinstance)(other, Fixed) and type(other) is not type(self)):  #94 (line in Coconut source)
            return NotImplemented  #99 (line in Coconut source)
        x, y = _Fraction(self), _exactly(other)  #100 (line in Coconut source)
        return _coconut_tail_call_of(type(self)._floored)(op(y, x) if swapped else op(x, y))  #101 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #103 (line in Coconut source)
    def __add__(self, other: T.Any) -> T.Self:  # type: ignore[override]  #103 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.add), other)  # type: ignore[override]  #103 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #105 (line in Coconut source)
    def __radd__(self, other: T.Any) -> T.Self:  # type: ignore[override]  #105 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.add), other, True)  # type: ignore[override]  #105 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #107 (line in Coconut source)
    def __sub__(self, other: T.Any) -> T.Self:  # type: ignore[override]  #107 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut_minus), other)  # type: ignore[override]  #107 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #109 (line in Coconut source)
    def __rsub__(self, other: T.Any) -> T.Self:  # type: ignore[override]  #109 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut_minus), other, True)  # type: ignore[override]  #109 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #111 (line in Coconut source)
    def __mul__(self, other: T.Any) -> T.Self:  # type: ignore[override]  #111 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.mul), other)  # type: ignore[override]  #111 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #113 (line in Coconut source)
    def __rmul__(self, other: T.Any) -> T.Self:  # type: ignore[override]  #113 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.mul), other, True)  # type: ignore[override]  #113 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #115 (line in Coconut source)
    def __truediv__(self, other: T.Any) -> T.Self:  # type: ignore[override]  #115 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.truediv), other)  # type: ignore[override]  #115 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #117 (line in Coconut source)
    def __rtruediv__(self, other: T.Any) -> T.Self:  # type: ignore[override]  #117 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.truediv), other, True)  # type: ignore[override]  #117 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #119 (line in Coconut source)
    def __mod__(self, other: T.Any) -> T.Self:  # type: ignore[override]  #119 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.mod), other)  # type: ignore[override]  #119 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #121 (line in Coconut source)
    def __rmod__(self, other: T.Any) -> T.Self:  # type: ignore[override]  #121 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((_coconut.operator.mod), other, True)  # type: ignore[override]  #121 (line in Coconut source)


    def __neg__(self) -> T.Self:  #123 (line in Coconut source)
        return self * -1  #123 (line in Coconut source)


    def __pos__(self) -> T.Self:  #125 (line in Coconut source)
        return self  #125 (line in Coconut source)


    def __abs__(self) -> T.Self:  #127 (line in Coconut source)
        return -self if self < 0 else self  #127 (line in Coconut source)


    @_coconut_tco  #129 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #129 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(d > 6 and self < 0, showString(str(self)))  #129 (line in Coconut source)


    @_coconut_tco  #131 (line in Coconut source)
    def __str__(self) -> str:  #131 (line in Coconut source)
        return _coconut_tail_call_of(showFixed)(False, self)  #131 (line in Coconut source)


    def __format__(self, spec: str) -> str:  #133 (line in Coconut source)
        return super().__format__(spec) if spec else str(self)  #133 (line in Coconut source)


    def __repr__(self) -> str:  #135 (line in Coconut source)
        return "{_coconut_format_0}({_coconut_format_1})".format(_coconut_format_0=(type(self).__name__), _coconut_format_1=(self))  #135 (line in Coconut source)


    def __reduce__(self) -> T.Any:  #137 (line in Coconut source)
        return (type(self), (str(self),))  #137 (line in Coconut source)


    def __copy__(self) -> T.Self:  #139 (line in Coconut source)
        return self  #139 (line in Coconut source)


    def __deepcopy__(self, memo: T.Any) -> T.Self:  #141 (line in Coconut source)
        return self  #141 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #141 (line in Coconut source)

class Uni(Fixed):  #144 (line in Coconut source)
    """Fixed-precision numbers with no decimal places."""  #145 (line in Coconut source)
    __slots__ = ()  #146 (line in Coconut source)


class Deci(Fixed):  #149 (line in Coconut source)
    """Fixed-precision numbers with 1 decimal place."""  #150 (line in Coconut source)
    __slots__ = ()  #151 (line in Coconut source)
    __resolution__ = 10  #152 (line in Coconut source)


class Centi(Fixed):  #155 (line in Coconut source)
    """Fixed-precision numbers with 2 decimal places, as for money."""  #156 (line in Coconut source)
    __slots__ = ()  #157 (line in Coconut source)
    __resolution__ = 100  #158 (line in Coconut source)


class Milli(Fixed):  #161 (line in Coconut source)
    """Fixed-precision numbers with 3 decimal places."""  #162 (line in Coconut source)
    __slots__ = ()  #163 (line in Coconut source)
    __resolution__ = 10**3  #164 (line in Coconut source)


class Micro(Fixed):  #167 (line in Coconut source)
    """Fixed-precision numbers with 6 decimal places."""  #168 (line in Coconut source)
    __slots__ = ()  #169 (line in Coconut source)
    __resolution__ = 10**6  #170 (line in Coconut source)


class Nano(Fixed):  #173 (line in Coconut source)
    """Fixed-precision numbers with 9 decimal places."""  #174 (line in Coconut source)
    __slots__ = ()  #175 (line in Coconut source)
    __resolution__ = 10**9  #176 (line in Coconut source)


class Pico(Fixed):  #179 (line in Coconut source)
    """Fixed-precision numbers with 12 decimal places."""  #180 (line in Coconut source)
    __slots__ = ()  #181 (line in Coconut source)
    __resolution__ = 10**12  #182 (line in Coconut source)


def resolution(tp: T.Any) -> int:  #185 (line in Coconut source)
    """
    resolution :: HasResolution a => p a -> Integer
    -- of a Fixed type, or of a number of that type
    """  #189 (line in Coconut source)
    return tp.__resolution__  #190 (line in Coconut source)


#: the resolutions of the Fixed types, by name
if not TYPE_CHECKING: _coconut_lazy_annotate_def(resolution)  #185 (line in Coconut source)


resolutions: T.Dict[str, int] = {tp.__name__: tp.__resolution__ for tp in (Uni, Deci, Centi, Milli, Micro, Nano, Pico)}  #194 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #194 (line in Coconut source)


if TYPE_CHECKING:  #199 (line in Coconut source)
    def _resolution_of(x: T.Any, given: _coconut.typing.Optional[int]) -> int:  #199 (line in Coconut source)
        """The resolution to show x with: the given one, or x's own if it's Fixed, or Pico's."""  #199 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #199 (line in Coconut source)
else:  #199 (line in Coconut source)
    @_coconut_match_params('0 x, given', {"x": 'T.Any', "given": '_coconut.typing.Optional[int]', "return": 'int'})  #199 (line in Coconut source)
    def _resolution_of(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #199 (line in Coconut source)
        """The resolution to show x with: the given one, or x's own if it's Fixed, or Pico's."""  #199 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #199 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #199 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #199 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #199 (line in Coconut source)
        if TYPE_CHECKING:  #199 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #199 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #199 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #199 (line in Coconut source)
        if not _coconut_match_check_1:  #202 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #202 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #202 (line in Coconut source)
            if TYPE_CHECKING:  #202 (line in Coconut source)
                x = _coconut_sentinel  #202 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #202 (line in Coconut source)
                if ((isinstance)(_coconut_match_args[0], Fixed)) and (_coconut_match_args[1] is None):  #202 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #202 (line in Coconut source)
                    if not _coconut_match_kwargs:  #202 (line in Coconut source)
                        _coconut_match_check_1 = True  #202 (line in Coconut source)
            if _coconut_match_check_1:  #202 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #202 (line in Coconut source)
                    x = _coconut_match_set_name_x  #202 (line in Coconut source)

            if _coconut_match_check_1:  #202 (line in Coconut source)

                    return x.__resolution__  #202 (line in Coconut source)

        if not _coconut_match_check_1:  #203 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #203 (line in Coconut source)
            if TYPE_CHECKING:  #203 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #203 (line in Coconut source)
            if _coconut_match_args_len == 2:  #203 (line in Coconut source)
                if _coconut_match_args[1] is None:  #203 (line in Coconut source)
                    if not _coconut_match_kwargs:  #203 (line in Coconut source)
                        _coconut_match_check_1 = True  #203 (line in Coconut source)

            if _coconut_match_check_1:  #203 (line in Coconut source)

                    return Pico.__resolution__  #203 (line in Coconut source)

        if not _coconut_match_check_1:  #204 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #204 (line in Coconut source)
            _coconut_match_set_name_given = _coconut_sentinel  #204 (line in Coconut source)
            if TYPE_CHECKING:  #204 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #204 (line in Coconut source)
                given = _coconut_sentinel  #204 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("given" in _coconut_match_kwargs)):  #204 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("given")  #204 (line in Coconut source)
                _coconut_match_set_name_given = _coconut_match_temp_2  #204 (line in Coconut source)
                if not _coconut_match_kwargs:  #204 (line in Coconut source)
                    _coconut_match_check_1 = True  #204 (line in Coconut source)
            if _coconut_match_check_1:  #204 (line in Coconut source)
                if _coconut_match_set_name_given is not _coconut_sentinel:  #204 (line in Coconut source)
                    given = _coconut_match_set_name_given  #204 (line in Coconut source)

            if _coconut_match_check_1:  #204 (line in Coconut source)

                    return given  #204 (line in Coconut source)



        if _coconut_match_check_1 is False:  #199 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _resolution_of:', _coconut_match_args)  #199 (line in Coconut source)




def showFixed(chop_zeros: bool, x: _coconut.typing.Union[_Decimal, _Fraction, float, int], resolution: _coconut.typing.Optional[int]=None) -> str:  #207 (line in Coconut source)
    """
    showFixed :: HasResolution a => Bool -> Fixed a -> String
    -- shows x with the number of decimal places that its type's resolution
    --  needs, dropping trailing zeros if chop_zeros; numbers of other types
    --  are truncated toward negative infinity to the given resolution (or to
    --  Pico's)
    """  #214 (line in Coconut source)
    res = _resolution_of(x, resolution)  #215 (line in Coconut source)
    scaled = _math.floor(_Fraction(x) * res)  #216 (line in Coconut source)
    sign = "-" if scaled < 0 else ""  #217 (line in Coconut source)
    int_part, frac_part = divmod(abs(scaled), res)  #218 (line in Coconut source)
# as in base, a resolution that isn't a power of 10 rounds its digits up
    places = len(str(res - 1)) if res > 1 else 0  #220 (line in Coconut source)
    digits = -(-frac_part * 10**places // res)  #221 (line in Coconut source)
    frac_digits = str(digits).rjust(places, "0") if places else ""  #222 (line in Coconut source)
    shown_frac = frac_digits.rstrip("0") if chop_zeros else frac_digits  #223 (line in Coconut source)
    return sign + str(int_part) + ("." + shown_frac if shown_frac else "")  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showFixed)  #207 (line in Coconut source)


__all__ = ["div_", "mod_", "divMod_", "Fixed", "Uni", "Deci", "Centi", "Milli", "Micro", "Nano", "Pico", "resolution", "resolutions", "showFixed"]  #227 (line in Coconut source)
