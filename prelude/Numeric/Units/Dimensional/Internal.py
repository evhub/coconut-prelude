#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb8a52a3a

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../../prelude-source/Numeric/Units/Dimensional/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numeric.Units.Dimensional.Internal: quantities and units. Import them from
prelude.Numeric.Units.Dimensional.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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



import math as _math  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)
from fractions import Fraction as _Fraction  #8 (line in Coconut source)

import prelude.base.num as _num  #10 (line in Coconut source)
from prelude.base.num import FloatingNumber  #11 (line in Coconut source)
from prelude.base.show import show  #12 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.Data.ExactPi import approximateValue  #14 (line in Coconut source)
from prelude.Data.ExactPi import asExactPi  #14 (line in Coconut source)
from prelude.Data.ExactPi import Exact  #14 (line in Coconut source)
from prelude.Data.ExactPi import ExactPi  #14 (line in Coconut source)
from prelude.Data.ExactPi import isExactOne  #14 (line in Coconut source)
from prelude.Data.ExactPi import isExactZero  #14 (line in Coconut source)
from prelude.Data.ExactPi import toExactRational  #14 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import AnyDimension  #15 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import Dim  #15 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DimensionError  #15 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DOne  #15 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DynamicDimension  #15 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import fractionalPower  #15 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import SomeDimension  #15 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.UnitNames import baseUnitName  #24 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.UnitNames import MetricAtomic  #24 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.UnitNames import One  #24 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.UnitNames import UnitName  #24 (line in Coconut source)


_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #27 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #27 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #71 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #73 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #75 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #77 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #83 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #87 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #133 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #138 (line in Coconut source)
class Quantity(FloatingNumber, _coconut.typing.Generic[_coconut_typevar_D_0, _coconut_typevar_A_0]):  #27 (line in Coconut source)
    """
    type Quantity = Dimensional DQuantity
    -- a number of units, kept as how many of the SI's it is

    +, -, and comparisons are for quantities of the same dimension, and *, /,
    and ** make quantities of others. A plain number is a dimensionless
    quantity, and 0 has any dimension.
    """  #35 (line in Coconut source)
    __slots__ = ("value", "dim")  #36 (line in Coconut source)
# so that numpy leaves its arrays' operators to these
    __array_ufunc__ = None  #38 (line in Coconut source)

    value: _coconut_typevar_A_0  #40 (line in Coconut source)
    dim: _coconut.typing.Optional[Dim]  #41 (line in Coconut source)

    def __init__(self, value: _coconut_typevar_A_0, dim: _coconut.typing.Optional[Dim]=Dim()) -> None:  #43 (line in Coconut source)
        self.value = value  # NOQA (setting up the new object)  #44 (line in Coconut source)
        self.dim = dim  # NOQA (setting up the new object)  #45 (line in Coconut source)


    @_coconut_tco  #47 (line in Coconut source)
    def __dynamicDimension__(self) -> DynamicDimension:  #47 (line in Coconut source)
        if self.dim is None:  #48 (line in Coconut source)
            return _coconut_tail_call_of(AnyDimension)()  #48 (line in Coconut source)
        return _coconut_tail_call_of(SomeDimension)(self.dim)  #48 (line in Coconut source)

# Showing:


    def __repr__(self) -> str:  #53 (line in Coconut source)
        return f"{self.value!r}{_unit_after(self.dim)}"  #53 (line in Coconut source)


    def __show__(self) -> str:  #55 (line in Coconut source)
        return f"{show(self.value)}{_unit_after(self.dim)}"  #55 (line in Coconut source)


    def __format__(self, spec: str) -> str:  #57 (line in Coconut source)
        return f"{format(self.value, spec)}{_unit_after(self.dim)}"  #57 (line in Coconut source)

# Comparing:


    def __eq__(self, other: T.Any) -> bool:  #61 (line in Coconut source)
        that = _quantity(other)  #62 (line in Coconut source)
        return that is not None and (  #63 (line in Coconut source)
            self.dim == that.dim or self.dim is None or that.dim is None  #64 (line in Coconut source)
            ) and bool(self.value == that.value)  #65 (line in Coconut source)


    def __ne__(self, other: T.Any) -> bool:  #67 (line in Coconut source)
        return not self == other  #67 (line in Coconut source)


    def __hash__(self) -> int:  #69 (line in Coconut source)
        return hash(self.value)  #69 (line in Coconut source)


    def __lt__(self, other: _coconut.typing.Union[Quantity[_coconut_typevar_D_0, _coconut_typevar_B_0], float]) -> bool:  #71 (line in Coconut source)
        return _together("<", (_coconut.operator.lt), self, other)[1]  #71 (line in Coconut source)


    def __le__(self, other: _coconut.typing.Union[Quantity[_coconut_typevar_D_0, _coconut_typevar_B_1], float]) -> bool:  #73 (line in Coconut source)
        return _together("<=", (_coconut.operator.le), self, other)[1]  #73 (line in Coconut source)


    def __gt__(self, other: _coconut.typing.Union[Quantity[_coconut_typevar_D_0, _coconut_typevar_B_2], float]) -> bool:  #75 (line in Coconut source)
        return _together(">", (_coconut.operator.gt), self, other)[1]  #75 (line in Coconut source)


    def __ge__(self, other: _coconut.typing.Union[Quantity[_coconut_typevar_D_0, _coconut_typevar_B_3], float]) -> bool:  #77 (line in Coconut source)
        return _together(">=", (_coconut.operator.ge), self, other)[1]  #77 (line in Coconut source)


    def __bool__(self) -> bool:  #79 (line in Coconut source)
        return bool(self.value)  #79 (line in Coconut source)

# Arithmetic:


    @_coconut_tco  #83 (line in Coconut source)
    def __add__(self, other: _coconut.typing.Union[Quantity[_coconut_typevar_D_0, _coconut_typevar_B_4], float]) -> Quantity[_coconut_typevar_D_0, _coconut_typevar_A_0]:  #83 (line in Coconut source)
        return _coconut_tail_call_of(_combined)("+", (_coconut.operator.add), self, other)  #83 (line in Coconut source)


    @_coconut_tco  #85 (line in Coconut source)
    def __radd__(self, other: float) -> Quantity[_coconut_typevar_D_0, _coconut_typevar_A_0]:  #85 (line in Coconut source)
        return _coconut_tail_call_of(_combined)("+", (_coconut.operator.add), other, self)  #85 (line in Coconut source)


    @_coconut_tco  #87 (line in Coconut source)
    def __sub__(self, other: _coconut.typing.Union[Quantity[_coconut_typevar_D_0, _coconut_typevar_B_5], float]) -> Quantity[_coconut_typevar_D_0, _coconut_typevar_A_0]:  #87 (line in Coconut source)
        return _coconut_tail_call_of(_combined)("-", (_coconut_minus), self, other)  #87 (line in Coconut source)


    @_coconut_tco  #89 (line in Coconut source)
    def __rsub__(self, other: float) -> Quantity[_coconut_typevar_D_0, _coconut_typevar_A_0]:  #89 (line in Coconut source)
        return _coconut_tail_call_of(_combined)("-", (_coconut_minus), other, self)  #89 (line in Coconut source)


    @T.overload  #91 (line in Coconut source)
    def __mul__(self, other: _coconut.typing.Union[Quantity[T.Any, T.Any], Unit[T.Any]]) -> Quantity[T.Any, _coconut_typevar_A_0]:  #92 (line in Coconut source)
        ...  #92 (line in Coconut source)


    @T.overload  #94 (line in Coconut source)
    def __mul__(self, other: T.Any) -> Quantity[_coconut_typevar_D_0, _coconut_typevar_A_0]:  #95 (line in Coconut source)
        ...  #95 (line in Coconut source)


    def __mul__(self, other: T.Any) -> T.Any:  #97 (line in Coconut source)
        that = _quantity(other)  #98 (line in Coconut source)
        return NotImplemented if that is None else Quantity(self.value * that.value, _dims((_coconut.operator.mul), self.dim, that.dim))  #99 (line in Coconut source)


    def __rmul__(self, other: T.Any) -> Quantity[_coconut_typevar_D_0, _coconut_typevar_A_0]:  #101 (line in Coconut source)
        return Quantity(other * self.value, self.dim)  #101 (line in Coconut source)


    @T.overload  #103 (line in Coconut source)
    def __truediv__(self, other: _coconut.typing.Union[Quantity[T.Any, T.Any], Unit[T.Any]]) -> Quantity[T.Any, _coconut_typevar_A_0]:  #104 (line in Coconut source)
        ...  #104 (line in Coconut source)


    @T.overload  #106 (line in Coconut source)
    def __truediv__(self, other: T.Any) -> Quantity[_coconut_typevar_D_0, _coconut_typevar_A_0]:  #107 (line in Coconut source)
        ...  #107 (line in Coconut source)


    def __truediv__(self, other: T.Any) -> T.Any:  #109 (line in Coconut source)
        that = _quantity(other)  #110 (line in Coconut source)
        return NotImplemented if that is None else Quantity(self.value / that.value, _dims((_coconut.operator.truediv), self.dim, that.dim))  #111 (line in Coconut source)


    def __rtruediv__(self, other: T.Any) -> Quantity[T.Any, _coconut_typevar_A_0]:  #113 (line in Coconut source)
        return Quantity(  #113 (line in Coconut source)
            other / self.value, _dims((_coconut.operator.truediv), Dim(), self.dim))  #114 (line in Coconut source)


    def __pow__(self, n: T.Any) -> Quantity[T.Any, _coconut_typevar_A_0]:  #117 (line in Coconut source)
        power = _plain("**", _quantity(n))  #118 (line in Coconut source)
        return Quantity(self.value**power, None if self.dim is None else _raised(self.dim, power))  #119 (line in Coconut source)


    def __rpow__(self, x: T.Any) -> Quantity[DOne, _coconut_typevar_A_0]:  #121 (line in Coconut source)
        return Quantity(x**_plain("**", self))  #121 (line in Coconut source)


    def __neg__(self) -> Quantity[_coconut_typevar_D_0, _coconut_typevar_A_0]:  # type: ignore[operator]  #123 (line in Coconut source)
        return Quantity(-self.value, self.dim)  # type: ignore[operator]  #123 (line in Coconut source)


    def __pos__(self) -> Quantity[_coconut_typevar_D_0, _coconut_typevar_A_0]:  #125 (line in Coconut source)
        return self  #125 (line in Coconut source)


    def __abs__(self) -> Quantity[_coconut_typevar_D_0, _coconut_typevar_A_0]:  # type: ignore[arg-type]  #127 (line in Coconut source)
        return Quantity(abs(self.value), self.dim)  # type: ignore[arg-type]  #127 (line in Coconut source)


    def __signum__(self) -> Quantity[DOne, _coconut_typevar_A_0]:  # type: ignore[type-var]  #129 (line in Coconut source)
        return Quantity(_num.signum(self.value))  # type: ignore[type-var]  #129 (line in Coconut source)


    def __float__(self) -> float:  #131 (line in Coconut source)
        return float(_plain("float", self))  #131 (line in Coconut source)


    def __mappend__(self, other: Quantity[_coconut_typevar_D_0, _coconut_typevar_B_6]) -> Quantity[_coconut_typevar_D_0, _coconut_typevar_A_0]:  #133 (line in Coconut source)
        return self + other  #133 (line in Coconut source)


    @staticmethod  #135 (line in Coconut source)
    def __mempty__() -> Quantity[T.Any, T.Any]:  #136 (line in Coconut source)
        return Quantity(0, None)  #136 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_7]) -> Quantity[DOne, _coconut_typevar_B_7]:  #138 (line in Coconut source)
        return Quantity(func(_plain("fmap", self)))  #138 (line in Coconut source)


    @_coconut_tco  #140 (line in Coconut source)
    def __isNaN__(self) -> bool:  #140 (line in Coconut source)
        return _coconut_tail_call_of(_num.isNaN)(self.value)  #140 (line in Coconut source)


    @_coconut_tco  #142 (line in Coconut source)
    def __isInfinite__(self) -> bool:  #142 (line in Coconut source)
        return _coconut_tail_call_of(_num.isInfinite)(self.value)  #142 (line in Coconut source)

# Floating's functions, of plain numbers:


    @_coconut_tco  #146 (line in Coconut source)
    def __sqrt__(self) -> Quantity[T.Any, _coconut_typevar_A_0]:  #146 (line in Coconut source)
        return _coconut_tail_call_of(nroot)(2, self)  #146 (line in Coconut source)


    @_coconut_tco  #148 (line in Coconut source)
    def __exp__(self) -> Quantity[DOne, _coconut_typevar_A_0]:  #148 (line in Coconut source)
        return _coconut_tail_call_of(_applied)("exp", _num.exp, self)  #148 (line in Coconut source)


    @_coconut_tco  #150 (line in Coconut source)
    def __log__(self) -> Quantity[DOne, _coconut_typevar_A_0]:  #150 (line in Coconut source)
        return _coconut_tail_call_of(_applied)("log", _num.log, self)  #150 (line in Coconut source)


    @_coconut_tco  #152 (line in Coconut source)
    def __sin__(self) -> Quantity[DOne, _coconut_typevar_A_0]:  #152 (line in Coconut source)
        return _coconut_tail_call_of(_applied)("sin", _num.sin, self)  #152 (line in Coconut source)


    @_coconut_tco  #154 (line in Coconut source)
    def __cos__(self) -> Quantity[DOne, _coconut_typevar_A_0]:  #154 (line in Coconut source)
        return _coconut_tail_call_of(_applied)("cos", _num.cos, self)  #154 (line in Coconut source)


    @_coconut_tco  #156 (line in Coconut source)
    def __tan__(self) -> Quantity[DOne, _coconut_typevar_A_0]:  #156 (line in Coconut source)
        return _coconut_tail_call_of(_applied)("tan", _num.tan, self)  #156 (line in Coconut source)


    @_coconut_tco  #158 (line in Coconut source)
    def __asin__(self) -> Quantity[DOne, _coconut_typevar_A_0]:  #158 (line in Coconut source)
        return _coconut_tail_call_of(_applied)("asin", _num.asin, self)  #158 (line in Coconut source)


    @_coconut_tco  #160 (line in Coconut source)
    def __acos__(self) -> Quantity[DOne, _coconut_typevar_A_0]:  #160 (line in Coconut source)
        return _coconut_tail_call_of(_applied)("acos", _num.acos, self)  #160 (line in Coconut source)


    @_coconut_tco  #162 (line in Coconut source)
    def __atan__(self) -> Quantity[DOne, _coconut_typevar_A_0]:  #162 (line in Coconut source)
        return _coconut_tail_call_of(_applied)("atan", _num.atan, self)  #162 (line in Coconut source)


    @_coconut_tco  #164 (line in Coconut source)
    def __sinh__(self) -> Quantity[DOne, _coconut_typevar_A_0]:  #164 (line in Coconut source)
        return _coconut_tail_call_of(_applied)("sinh", _num.sinh, self)  #164 (line in Coconut source)


    @_coconut_tco  #166 (line in Coconut source)
    def __cosh__(self) -> Quantity[DOne, _coconut_typevar_A_0]:  #166 (line in Coconut source)
        return _coconut_tail_call_of(_applied)("cosh", _num.cosh, self)  #166 (line in Coconut source)


    @_coconut_tco  #168 (line in Coconut source)
    def __tanh__(self) -> Quantity[DOne, _coconut_typevar_A_0]:  #168 (line in Coconut source)
        return _coconut_tail_call_of(_applied)("tanh", _num.tanh, self)  #168 (line in Coconut source)


    @_coconut_tco  #170 (line in Coconut source)
    def __asinh__(self) -> Quantity[DOne, _coconut_typevar_A_0]:  #170 (line in Coconut source)
        return _coconut_tail_call_of(_applied)("asinh", _num.asinh, self)  #170 (line in Coconut source)


    @_coconut_tco  #172 (line in Coconut source)
    def __acosh__(self) -> Quantity[DOne, _coconut_typevar_A_0]:  #172 (line in Coconut source)
        return _coconut_tail_call_of(_applied)("acosh", _num.acosh, self)  #172 (line in Coconut source)


    @_coconut_tco  #174 (line in Coconut source)
    def __atanh__(self) -> Quantity[DOne, _coconut_typevar_A_0]:  #174 (line in Coconut source)
        return _coconut_tail_call_of(_applied)("atanh", _num.atanh, self)  #174 (line in Coconut source)


    @_coconut_tco  #176 (line in Coconut source)
    def __log1p__(self) -> Quantity[DOne, _coconut_typevar_A_0]:  #176 (line in Coconut source)
        return _coconut_tail_call_of(_applied)("log1p", _num.log1p, self)  #176 (line in Coconut source)


    @_coconut_tco  #178 (line in Coconut source)
    def __expm1__(self) -> Quantity[DOne, _coconut_typevar_A_0]:  #178 (line in Coconut source)
        return _coconut_tail_call_of(_applied)("expm1", _num.expm1, self)  #178 (line in Coconut source)


    def __atan2__(self, x: T.Any) -> Quantity[DOne, _coconut_typevar_A_0]:  #180 (line in Coconut source)
        return Quantity(_together("atan2", _num.atan2, self, x)[1])  #180 (line in Coconut source)


    def __ratan2__(self, y: T.Any) -> Quantity[DOne, _coconut_typevar_A_0]:  #182 (line in Coconut source)
        return Quantity(_together("atan2", _num.atan2, y, self)[1])  #182 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #182 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #182 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #185 (line in Coconut source)
if TYPE_CHECKING:  #185 (line in Coconut source)
    Dimensionless = _coconut.TypeAliasType("Dimensionless", 'Quantity[DOne, _coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #185 (line in Coconut source)
else:  #185 (line in Coconut source)
    Dimensionless = _coconut_type_alias('Dimensionless', 'Quantity[DOne, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #185 (line in Coconut source)



_coconut_typevar_D_1 = _coconut.typing.TypeVar("_coconut_typevar_D_1", infer_variance=True)  #188 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #223 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #230 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #236 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #243 (line in Coconut source)
class Unit(_coconut.typing.Generic[_coconut_typevar_D_1]):  #188 (line in Coconut source)
    """
    type Unit m = Dimensional (DUnit m)
    -- something to measure with: its name, how many of the SI's unit it is,
    --  and its dimension

    3 * meter is a quantity, and meter / second and meter ** 2 are units.
    """  #195 (line in Coconut source)
    __slots__ = ("name", "exactValue", "dim")  #196 (line in Coconut source)
    __array_ufunc__ = None  #197 (line in Coconut source)

    name: UnitName  #199 (line in Coconut source)
    exactValue: ExactPi  #200 (line in Coconut source)
    dim: Dim  #201 (line in Coconut source)

    def __init__(self, name: UnitName, exactValue: ExactPi, dim: Dim) -> None:  #203 (line in Coconut source)
        self.name = name  # NOQA (setting up the new object)  #204 (line in Coconut source)
        self.exactValue = exactValue  # NOQA (setting up the new object)  #205 (line in Coconut source)
        self.dim = dim  # NOQA (setting up the new object)  #206 (line in Coconut source)


    @_coconut_tco  #208 (line in Coconut source)
    def __dynamicDimension__(self) -> DynamicDimension:  #208 (line in Coconut source)
        return _coconut_tail_call_of(SomeDimension)(self.dim)  #208 (line in Coconut source)


    def __repr__(self) -> str:  #210 (line in Coconut source)
        return (f"The unit {show(self.name)}, with value {self.exactValue!r} (or {float(self.exactValue)})")  #211 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #214 (line in Coconut source)
        return (isinstance)(other, Unit) and (self.name, self.exactValue, self.dim) == (other.name, other.exactValue, other.dim)  #215 (line in Coconut source)


    def __hash__(self) -> int:  #217 (line in Coconut source)
        return hash((self.exactValue, self.dim))  #217 (line in Coconut source)


    @T.overload  #219 (line in Coconut source)
    def __mul__(self, other: Unit[T.Any]) -> Unit[T.Any]:  #220 (line in Coconut source)
        ...  #220 (line in Coconut source)


    @T.overload  #222 (line in Coconut source)
    def __mul__(self, other: Quantity[T.Any, _coconut_typevar_A_2]) -> Quantity[T.Any, _coconut_typevar_A_2]:  #223 (line in Coconut source)
        ...  #223 (line in Coconut source)


    def __mul__(self, other: T.Any) -> T.Any:  #225 (line in Coconut source)
        if (isinstance)(other, Unit):  #226 (line in Coconut source)
            return Unit(self.name * other.name, self.exactValue * other.exactValue, self.dim * other.dim)  #227 (line in Coconut source)
        return measured(1, self) * other if (isinstance)(other, Quantity) else NotImplemented  #228 (line in Coconut source)


    @_coconut_tco  #230 (line in Coconut source)
    def __rmul__(self, x: _coconut_typevar_A_3) -> Quantity[_coconut_typevar_D_1, _coconut_typevar_A_3]:  #230 (line in Coconut source)
        return _coconut_tail_call_of(measured)(x, self)  #230 (line in Coconut source)


    @T.overload  #232 (line in Coconut source)
    def __truediv__(self, other: Unit[T.Any]) -> Unit[T.Any]:  #233 (line in Coconut source)
        ...  #233 (line in Coconut source)


    @T.overload  #235 (line in Coconut source)
    def __truediv__(self, other: Quantity[T.Any, _coconut_typevar_A_4]) -> Quantity[T.Any, _coconut_typevar_A_4]:  #236 (line in Coconut source)
        ...  #236 (line in Coconut source)


    def __truediv__(self, other: T.Any) -> T.Any:  #238 (line in Coconut source)
        if (isinstance)(other, Unit):  #239 (line in Coconut source)
            return Unit(self.name / other.name, self.exactValue / other.exactValue, self.dim / other.dim)  #240 (line in Coconut source)
        return measured(1, self) / other if (isinstance)(other, Quantity) else NotImplemented  #241 (line in Coconut source)


    @_coconut_tco  #243 (line in Coconut source)
    def __rtruediv__(self, x: _coconut_typevar_A_5) -> Quantity[T.Any, _coconut_typevar_A_5]:  #243 (line in Coconut source)
        return _coconut_tail_call_of(measured)(x, self**-1)  #243 (line in Coconut source)


    def __pow__(self, n: int) -> Unit[T.Any]:  #245 (line in Coconut source)
        return Unit(self.name**n, self.exactValue**n, self.dim**n)  #245 (line in Coconut source)


    def __mappend__(self, other: Unit[T.Any]) -> Unit[T.Any]:  #247 (line in Coconut source)
        return self * other  #247 (line in Coconut source)


    @staticmethod  #249 (line in Coconut source)
    def __mempty__() -> Unit[T.Any]:  #250 (line in Coconut source)
        return one  #250 (line in Coconut source)


# Numbers and units:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #250 (line in Coconut source)

_coconut_typevar_D_2 = _coconut.typing.TypeVar("_coconut_typevar_D_2", infer_variance=True)  #256 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #256 (line in Coconut source)

def measured(x: _coconut_typevar_A_6, unit: Unit[_coconut_typevar_D_2]) -> Quantity[_coconut_typevar_D_2, _coconut_typevar_A_6]:  #256 (line in Coconut source)
    """
    (*~) :: Num a => a -> Unit m d a -> Quantity d a
    -- this many of a unit
    """  #260 (line in Coconut source)
    return Quantity(_scaled(x, unit.exactValue), unit.dim)  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(measured)  #256 (line in Coconut source)


_coconut_typevar_D_3 = _coconut.typing.TypeVar("_coconut_typevar_D_3", infer_variance=True)  #264 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #264 (line in Coconut source)

@_coconut_tco  #264 (line in Coconut source)
def numberOf(x: Quantity[_coconut_typevar_D_3, _coconut_typevar_A_7], unit: Unit[_coconut_typevar_D_3]) -> _coconut_typevar_A_7:  #264 (line in Coconut source)
    """
    (/~) :: Fractional a => Quantity d a -> Unit m d a -> a
    -- how many of a unit it is
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(_scaled)(_together("/~", lambda value, _: value, x, Quantity(1, unit.dim))[1], 1 / unit.exactValue)  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(numberOf)  #264 (line in Coconut source)


if TYPE_CHECKING:  #272 (line in Coconut source)
    @_coconut_tco  #272 (line in Coconut source)
    def _scaled(x: T.Any, by: ExactPi) -> T.Any:  #272 (line in Coconut source)
        """x times this many, which is exact if it can be."""  #272 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Exact, 'Exact', 2)  # type: _coconut_matched_fields  #280 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Exact, 'Exact', 2)  # type: _coconut_matched_fields  #282 (line in Coconut source)
        _coconut_case_x_0 = x  #275 (line in Coconut source)
        if isExactOne(by):  #275 (line in Coconut source)
            return _coconut_case_x_0  #275 (line in Coconut source)
        _coconut_case_item_0 = x  #276 (line in Coconut source)
        if _coconut.bool():  #276 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #276 (line in Coconut source)
            raise TypeError(f"{_coconut_case_x_1!r} has a unit already")  #277 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(ExactPi, _coconut.typing.cast(ExactPi, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #278 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #278 (line in Coconut source)
            _coconut_case_x_2 = _coconut_case_by_0 = _coconut_sentinel  #278 (line in Coconut source)
            return _coconut_case_x_2 * _coconut_case_by_0  #278 (line in Coconut source)
        if _coconut.isinstance(x, float):  #279 (line in Coconut source)
            _coconut_case_x_3 = _coconut_case_by_1 = _coconut_sentinel  #279 (line in Coconut source)
            return _float_scaled(_coconut_case_x_3, _coconut_case_by_1)  #279 (line in Coconut source)
        _coconut_case_item_1 = x  #280 (line in Coconut source)
        if _coconut.isinstance(by, Exact) and _coconut.bool():  #280 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #280 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, int)  #280 (line in Coconut source)
            _coconut_case_item_2 = _coconut.fields_of(Exact)(by)[0]  #280 (line in Coconut source)
            assert _coconut_case_item_2 == 0  #280 (line in Coconut source)
            _coconut_case_by_2 = _coconut.fields_of(Exact)(by)[1]  #280 (line in Coconut source)
            _coconut_where_whole_0 = _coconut_case_x_4 * _coconut_case_by_2  #281 (line in Coconut source)
            return _coconut_where_whole_0.numerator if _coconut_where_whole_0.denominator == 1 else float(_coconut_where_whole_0)  #280 (line in Coconut source)

        if _coconut.isinstance(by, Exact):  #282 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #282 (line in Coconut source)
            z = _coconut.fields_of(Exact)(by)[0]  #282 (line in Coconut source)
            _coconut_case_by_3 = _coconut.fields_of(Exact)(by)[1]  #282 (line in Coconut source)
            _coconut_where_scaled_0 = _coconut_case_x_5 * _coconut_case_by_3.numerator / _coconut_case_by_3.denominator  #283 (line in Coconut source)
            return _coconut_where_scaled_0 * _math.pi**z if z else _coconut_where_scaled_0  #282 (line in Coconut source)

        _coconut_case_x_6 = _coconut_case_by_4 = _coconut_sentinel  #284 (line in Coconut source)
        return _coconut_case_x_6 * float(_coconut_case_by_4)  #284 (line in Coconut source)


else:  #272 (line in Coconut source)
    @_coconut_tco  #272 (line in Coconut source)
    @_coconut_match_params('0 x, by', {"x": 'T.Any', "by": 'ExactPi', "return": 'T.Any'})  #273 (line in Coconut source)
    def _scaled(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #272 (line in Coconut source)
        """x times this many, which is exact if it can be."""  #272 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #272 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #272 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #272 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #272 (line in Coconut source)
        if not _coconut_match_check_0:  #275 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #275 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("by" in _coconut_match_kwargs)):  #275 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #275 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("by")  #275 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #275 (line in Coconut source)
                _coconut_match_set_name_by = _coconut_match_temp_1  #275 (line in Coconut source)
                if not _coconut_match_kwargs:  #275 (line in Coconut source)
                    _coconut_match_check_0 = True  #275 (line in Coconut source)
            if _coconut_match_check_0:  #275 (line in Coconut source)
                x = _coconut_match_set_name_x  #275 (line in Coconut source)
                by = _coconut_match_set_name_by  #275 (line in Coconut source)
                if isExactOne(by):  #275 (line in Coconut source)

                    return x  #275 (line in Coconut source)
                else:  #275 (line in Coconut source)
                    _coconut_match_check_0 = False  #275 (line in Coconut source)

        if not _coconut_match_check_0:  #276 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #276 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #276 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (Quantity, Unit)):  #276 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #276 (line in Coconut source)
                    if not _coconut_match_kwargs:  #276 (line in Coconut source)
                        _coconut_match_check_0 = True  #276 (line in Coconut source)
            if _coconut_match_check_0:  #276 (line in Coconut source)
                x = _coconut_match_set_name_x  #276 (line in Coconut source)

                raise TypeError(f"{x!r} has a unit already")  #277 (line in Coconut source)

        if not _coconut_match_check_0:  #278 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #278 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("by" in _coconut_match_kwargs)):  #278 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #278 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("by")  #278 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, ExactPi):  #278 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #278 (line in Coconut source)
                    _coconut_match_set_name_by = _coconut_match_temp_3  #278 (line in Coconut source)
                    if not _coconut_match_kwargs:  #278 (line in Coconut source)
                        _coconut_match_check_0 = True  #278 (line in Coconut source)
            if _coconut_match_check_0:  #278 (line in Coconut source)
                x = _coconut_match_set_name_x  #278 (line in Coconut source)
                by = _coconut_match_set_name_by  #278 (line in Coconut source)

                return x * by  #278 (line in Coconut source)

        if not _coconut_match_check_0:  #279 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #279 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("by" in _coconut_match_kwargs)):  #279 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #279 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("by")  #279 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, float):  #279 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4  #279 (line in Coconut source)
                    _coconut_match_set_name_by = _coconut_match_temp_5  #279 (line in Coconut source)
                    if not _coconut_match_kwargs:  #279 (line in Coconut source)
                        _coconut_match_check_0 = True  #279 (line in Coconut source)
            if _coconut_match_check_0:  #279 (line in Coconut source)
                x = _coconut_match_set_name_x  #279 (line in Coconut source)
                by = _coconut_match_set_name_by  #279 (line in Coconut source)

                return _coconut_tail_call_of(_float_scaled)(x, by)  #279 (line in Coconut source)

        if not _coconut_match_check_0:  #280 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #280 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #280 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], int):  #280 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #280 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #280 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Exact):  #280 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Exact, 'Exact', 2)  # type: _coconut_matched_fields  #280 (line in Coconut source)
                        if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_7[0] == 0):  #280 (line in Coconut source)
                            _coconut_match_set_name_by = _coconut_match_temp_7[1]  #280 (line in Coconut source)
                            if not _coconut_match_kwargs:  #280 (line in Coconut source)
                                _coconut_match_check_0 = True  #280 (line in Coconut source)
            if _coconut_match_check_0:  #280 (line in Coconut source)
                x = _coconut_match_set_name_x  #280 (line in Coconut source)
                by = _coconut_match_set_name_by  #280 (line in Coconut source)

                _coconut_where_whole_0 = x * by  #281 (line in Coconut source)
                return _coconut_where_whole_0.numerator if _coconut_where_whole_0.denominator == 1 else float(_coconut_where_whole_0)  #280 (line in Coconut source)


        if not _coconut_match_check_0:  #282 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #282 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #282 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #282 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #282 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Exact):  #282 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Exact, 'Exact', 2)  # type: _coconut_matched_fields  #282 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #282 (line in Coconut source)
                        _coconut_match_set_name_z = _coconut_match_temp_9[0]  #282 (line in Coconut source)
                        _coconut_match_set_name_by = _coconut_match_temp_9[1]  #282 (line in Coconut source)
                        if not _coconut_match_kwargs:  #282 (line in Coconut source)
                            _coconut_match_check_0 = True  #282 (line in Coconut source)
            if _coconut_match_check_0:  #282 (line in Coconut source)
                x = _coconut_match_set_name_x  #282 (line in Coconut source)
                z = _coconut_match_set_name_z  #282 (line in Coconut source)
                by = _coconut_match_set_name_by  #282 (line in Coconut source)

                _coconut_where_scaled_0 = x * by.numerator / by.denominator  #283 (line in Coconut source)
                return _coconut_where_scaled_0 * _math.pi**z if z else _coconut_where_scaled_0  #282 (line in Coconut source)


        if not _coconut_match_check_0:  #284 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #284 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("by" in _coconut_match_kwargs)):  #284 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #284 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("by")  #284 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #284 (line in Coconut source)
                _coconut_match_set_name_by = _coconut_match_temp_11  #284 (line in Coconut source)
                if not _coconut_match_kwargs:  #284 (line in Coconut source)
                    _coconut_match_check_0 = True  #284 (line in Coconut source)
            if _coconut_match_check_0:  #284 (line in Coconut source)
                x = _coconut_match_set_name_x  #284 (line in Coconut source)
                by = _coconut_match_set_name_by  #284 (line in Coconut source)

                return x * float(by)  #284 (line in Coconut source)



        if _coconut_match_check_0 is False:  #272 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _scaled:', _coconut_match_args, _coconut_match_kwargs)  #272 (line in Coconut source)




def _float_scaled(x: float, by: ExactPi) -> float:  #287 (line in Coconut source)
    """Divided if by is less than 1, since a divisor that's a whole number is exact."""  #288 (line in Coconut source)
    inverse = toExactRational(1 / by)  #289 (line in Coconut source)
    _coconut_case_match_to_0 = inverse  #290 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #291 (line in Coconut source)
    if TYPE_CHECKING:  #291 (line in Coconut source)
        _coconut_match_set_name_q = _coconut_sentinel  #291 (line in Coconut source)
        q = _coconut_sentinel  #291 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #291 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #291 (line in Coconut source)
        if _coconut_match_temp_12 is not None:  #291 (line in Coconut source)
            _coconut_match_set_name_q = _coconut_match_temp_12[0]  #291 (line in Coconut source)
            _coconut_case_match_check_0 = True  #291 (line in Coconut source)
    if _coconut_case_match_check_0:  #291 (line in Coconut source)
        q = _coconut_match_set_name_q  #291 (line in Coconut source)
    if _coconut_case_match_check_0 and not (q.denominator == 1):  #291 (line in Coconut source)
        _coconut_case_match_check_0 = False  #291 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #291 (line in Coconut source)
        if TYPE_CHECKING:  #291 (line in Coconut source)
            assert q.denominator == 1  #291 (line in Coconut source)
        return x / q.numerator  #292 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #293 (line in Coconut source)
        return x * approximateValue(by)  #294 (line in Coconut source)


# Quantities together:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_float_scaled)  #287 (line in Coconut source)


if TYPE_CHECKING:  #300 (line in Coconut source)
    @_coconut_tco  #300 (line in Coconut source)
    def _quantity(x: T.Any) -> _coconut.typing.Optional[Quantity[T.Any, T.Any]]:  #300 (line in Coconut source)
        """x as a quantity: one of a unit, and a plain number, which has any dimension if it's 0."""  #300 (line in Coconut source)

        _coconut_case_instance_1 = _coconut.instance_of(Quantity, _coconut.typing.cast(Quantity, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #303 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #303 (line in Coconut source)
            _coconut_case_x_7 = x  #303 (line in Coconut source)
            return _coconut_case_x_7  #303 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Unit, _coconut.typing.cast(Unit, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #304 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #304 (line in Coconut source)
            _coconut_case_x_8 = x  #304 (line in Coconut source)
            return measured(1, _coconut_case_x_8)  #304 (line in Coconut source)
        _coconut_case_item_3 = x  #305 (line in Coconut source)
        if _coconut.bool():  #305 (line in Coconut source)
            _coconut_case_x_9 = _coconut_sentinel  #305 (line in Coconut source)
            assert _coconut_case_item_3 == 0  #305 (line in Coconut source)
            if (isinstance)(_coconut_case_x_9, int):  #305 (line in Coconut source)
                return Quantity(_coconut_case_x_9, None)  #305 (line in Coconut source)
        _coconut_case_x_10 = _coconut_sentinel  #306 (line in Coconut source)
        if (isinstance)(_coconut_case_x_10, str) or _coconut_case_x_10 is None:  #306 (line in Coconut source)
            return None  #306 (line in Coconut source)
        _coconut_case_x_11 = _coconut_sentinel  #307 (line in Coconut source)
        return Quantity(_coconut_case_x_11)  #307 (line in Coconut source)


else:  #300 (line in Coconut source)
    @_coconut_tco  #300 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": '_coconut.typing.Optional[Quantity[T.Any, T.Any]]'})  #301 (line in Coconut source)
    def _quantity(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #300 (line in Coconut source)
        """x as a quantity: one of a unit, and a plain number, which has any dimension if it's 0."""  #300 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #300 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #300 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #300 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #300 (line in Coconut source)
        if not _coconut_match_check_1:  #303 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #303 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #303 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #303 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_13, Quantity):  #303 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_13  #303 (line in Coconut source)
                    if not _coconut_match_kwargs:  #303 (line in Coconut source)
                        _coconut_match_check_1 = True  #303 (line in Coconut source)
            if _coconut_match_check_1:  #303 (line in Coconut source)
                x = _coconut_match_set_name_x  #303 (line in Coconut source)

                return x  #303 (line in Coconut source)

        if not _coconut_match_check_1:  #304 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #304 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #304 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #304 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_14, Unit):  #304 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14  #304 (line in Coconut source)
                    if not _coconut_match_kwargs:  #304 (line in Coconut source)
                        _coconut_match_check_1 = True  #304 (line in Coconut source)
            if _coconut_match_check_1:  #304 (line in Coconut source)
                x = _coconut_match_set_name_x  #304 (line in Coconut source)

                return _coconut_tail_call_of(measured)(1, x)  #304 (line in Coconut source)

        if not _coconut_match_check_1:  #305 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #305 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #305 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #305 (line in Coconut source)
                if _coconut_match_temp_15 == 0:  #305 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_15  #305 (line in Coconut source)
                    if not _coconut_match_kwargs:  #305 (line in Coconut source)
                        _coconut_match_check_1 = True  #305 (line in Coconut source)
            if _coconut_match_check_1:  #305 (line in Coconut source)
                x = _coconut_match_set_name_x  #305 (line in Coconut source)
                if (isinstance)(x, int):  #305 (line in Coconut source)

                    return Quantity(x, None)  #305 (line in Coconut source)
                else:  #305 (line in Coconut source)
                    _coconut_match_check_1 = False  #305 (line in Coconut source)

        if not _coconut_match_check_1:  #306 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #306 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #306 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #306 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_16  #306 (line in Coconut source)
                if not _coconut_match_kwargs:  #306 (line in Coconut source)
                    _coconut_match_check_1 = True  #306 (line in Coconut source)
            if _coconut_match_check_1:  #306 (line in Coconut source)
                x = _coconut_match_set_name_x  #306 (line in Coconut source)
                if (isinstance)(x, str) or x is None:  #306 (line in Coconut source)

                    return None  #306 (line in Coconut source)
                else:  #306 (line in Coconut source)
                    _coconut_match_check_1 = False  #306 (line in Coconut source)

        if not _coconut_match_check_1:  #307 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #307 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #307 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #307 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_17  #307 (line in Coconut source)
                if not _coconut_match_kwargs:  #307 (line in Coconut source)
                    _coconut_match_check_1 = True  #307 (line in Coconut source)
            if _coconut_match_check_1:  #307 (line in Coconut source)
                x = _coconut_match_set_name_x  #307 (line in Coconut source)

                return Quantity(x)  #307 (line in Coconut source)



        if _coconut_match_check_1 is False:  #300 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _quantity:', _coconut_match_args, _coconut_match_kwargs)  #300 (line in Coconut source)




@_coconut_tco  #310 (line in Coconut source)
def _dims(func: _coconut.typing.Callable[[Dim, Dim], Dim], x: _coconut.typing.Optional[Dim], y: _coconut.typing.Optional[Dim]) -> _coconut.typing.Optional[Dim]:  #310 (line in Coconut source)
    if x is None or y is None:  #311 (line in Coconut source)
        return None  #311 (line in Coconut source)
    return _coconut_tail_call_of(func)(x, y)  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dims)  #310 (line in Coconut source)


def _together(name: str, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: T.Any, y: T.Any) -> (_coconut.typing.Tuple[_coconut.typing.Optional[Dim], T.Any]):  #314 (line in Coconut source)
    """func of the values of two quantities of the same dimension, and what that is."""  #315 (line in Coconut source)
    first, second = _quantity(x), _quantity(y)  #316 (line in Coconut source)
    if first is None or second is None:  #317 (line in Coconut source)
        raise TypeError(f"{name} needs two quantities, not {x!r} and {y!r}")  #318 (line in Coconut source)
    if first.dim is not None and second.dim is not None and first.dim != second.dim:  #319 (line in Coconut source)
        raise DimensionError(  #320 (line in Coconut source)
            f"{name} needs two of the same dimension, not {_described(first.dim)} and {_described(second.dim)}")  #321 (line in Coconut source)
    return (second.dim if first.dim is None else first.dim, func(first.value, second.value))  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_together)  #314 (line in Coconut source)


def _combined(name: str, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: T.Any, y: T.Any) -> T.Any:  #326 (line in Coconut source)
    _coconut_where_dim_0, _coconut_where_value_0 = _together(name, func, x, y)  #328 (line in Coconut source)


    return Quantity(_coconut_where_value_0, _coconut_where_dim_0)  #327 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_combined)  #326 (line in Coconut source)


_dimension_names = ("length", "mass", "time", "current", "temperature", "amount", "luminosity")  #331 (line in Coconut source)


def _described(dim: Dim) -> str:  #334 (line in Coconut source)
    """Such as "length / time (m s^-1)"."""  #335 (line in Coconut source)
    def shown(powers: T.Any) -> str:  #336 (line in Coconut source)
        return " * ".join((name if n == 1 else f"{name}^{n}" for name, n in powers)) or "1"  #336 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(shown, None, lambda: {"T": lambda: T, "str": lambda: str})  #336 (line in Coconut source)


    named = [*zip(_dimension_names, dim),]  #338 (line in Coconut source)
    above, below = [(name, n) for name, n in named if n > 0], [(name, -n) for name, n in named if n < 0]  #339 (line in Coconut source)
    if not above and not below:  #340 (line in Coconut source)
        return "a plain number"  #341 (line in Coconut source)
    return f"{shown(above)}{' / ' if below else ''}{' / '.join((shown([each,]) for each in below))} ({show(baseUnitName(dim))})"  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_described)  #334 (line in Coconut source)


def _plain(name: str, x: T.Any) -> T.Any:  #345 (line in Coconut source)
    """The number that a dimensionless quantity is."""  #346 (line in Coconut source)
    if x is None:  #347 (line in Coconut source)
        raise TypeError(f"{name} needs a number")  #348 (line in Coconut source)
    if x.dim is not None and any(x.dim):  #349 (line in Coconut source)
        raise DimensionError(f"{name} needs a plain number, not {_described(x.dim)}")  #350 (line in Coconut source)
    return x.value  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #345 (line in Coconut source)


def _raised(dim: Dim, n: T.Any) -> Dim:  #354 (line in Coconut source)
    """dim ** n, if that's a dimension."""  #355 (line in Coconut source)
    if not any(dim):  #356 (line in Coconut source)
        return dim  #357 (line in Coconut source)
    _coconut_case_match_to_1 = fractionalPower(dim, n)  #358 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #359 (line in Coconut source)
    if TYPE_CHECKING:  #359 (line in Coconut source)
        _coconut_match_set_name_found = _coconut_sentinel  #359 (line in Coconut source)
        found = _coconut_sentinel  #359 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #359 (line in Coconut source)
        _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #359 (line in Coconut source)
        if _coconut_match_temp_18 is not None:  #359 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_18[0]  #359 (line in Coconut source)
            _coconut_case_match_check_1 = True  #359 (line in Coconut source)
    if _coconut_case_match_check_1:  #359 (line in Coconut source)
        found = _coconut_match_set_name_found  #359 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #359 (line in Coconut source)
        return found  #360 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #361 (line in Coconut source)
        raise DimensionError(f"{_described(dim)} to the power of {n} isn't made of whole powers")  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raised)  #354 (line in Coconut source)


def _applied(  #365 (line in Coconut source)
    name: str, func: T.Any, x: Quantity[T.Any, T.Any]  #366 (line in Coconut source)
    ) -> Quantity[DOne, T.Any]:  #367 (line in Coconut source)
    return Quantity(func(_plain(name, x)))  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_applied)  #365 (line in Coconut source)


def _unit_after(dim: _coconut.typing.Optional[Dim]) -> str:  #370 (line in Coconut source)
    return f"\xa0{show(baseUnitName(dim))}" if dim is not None and any(dim) else ""  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unit_after)  #370 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #374 (line in Coconut source)

def nroot(n: int, x: Quantity[T.Any, _coconut_typevar_A_8]) -> Quantity[T.Any, _coconut_typevar_A_8]:  #374 (line in Coconut source)
    """
    nroot :: Floating a => Proxy n -> Quantity d a -> Quantity (NRoot d n) a
    """  #377 (line in Coconut source)
    return Quantity(_num.sqrt(x.value) if n == 2 else x.value**(1 / n), None if x.dim is None else _raised(x.dim, _Fraction(1, n)))  # type: ignore[operator]  #378 (line in Coconut source)


# Units:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nroot)  #374 (line in Coconut source)


one: Unit[DOne] = Unit(One(), Exact(0, _Fraction(1)), Dim())  #387 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #387 (line in Coconut source)


def siUnit(dim: Dim) -> Unit[T.Any]:  #390 (line in Coconut source)
    """
    siUnit :: (KnownDimension d, Num a) => Unit NonMetric d a
    -- the SI's unit for something of this dimension
    """  #394 (line in Coconut source)
    return Unit(baseUnitName(dim), Exact(0, _Fraction(1)), dim)  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(siUnit)  #390 (line in Coconut source)


_coconut_typevar_D_4 = _coconut.typing.TypeVar("_coconut_typevar_D_4", infer_variance=True)  #398 (line in Coconut source)

def mkUnit(name: UnitName, factor: _coconut.typing.Union[ExactPi, float, _Fraction], unit: Unit[_coconut_typevar_D_4]) -> Unit[_coconut_typevar_D_4]:  #398 (line in Coconut source)
    """A new unit that's this many of another one."""  #399 (line in Coconut source)
    exact = asExactPi(factor)  #400 (line in Coconut source)
    if isExactZero(exact):  #401 (line in Coconut source)
        raise ValueError("Supplying zero as a conversion factor is not valid.")  #402 (line in Coconut source)
    return Unit(name, exact * unit.exactValue, unit.dim)  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkUnit)  #398 (line in Coconut source)


_coconut_typevar_D_5 = _coconut.typing.TypeVar("_coconut_typevar_D_5", infer_variance=True)  #406 (line in Coconut source)

@_coconut_tco  #406 (line in Coconut source)
def mkUnitR(name: UnitName, factor: _coconut.typing.Union[ExactPi, float, _Fraction], unit: Unit[_coconut_typevar_D_5]) -> Unit[_coconut_typevar_D_5]:  #406 (line in Coconut source)
    """
    mkUnitR :: Floating a => UnitName m -> ExactPi -> Unit m1 d a -> Unit m d a
    -- a new unit that's this many of another one. A float is the number that
    --  it's written as, and Data.ExactPi has multiples of pi
    """  #411 (line in Coconut source)
    return _coconut_tail_call_of(mkUnit)(name, factor, unit)  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkUnitR)  #406 (line in Coconut source)


_coconut_typevar_D_6 = _coconut.typing.TypeVar("_coconut_typevar_D_6", infer_variance=True)  #415 (line in Coconut source)

@_coconut_tco  #415 (line in Coconut source)
def mkUnitQ(name: UnitName, factor: _coconut.typing.Union[float, _Fraction], unit: Unit[_coconut_typevar_D_6]) -> Unit[_coconut_typevar_D_6]:  #415 (line in Coconut source)
    """
    mkUnitQ :: Fractional a => UnitName m -> Rational -> Unit m1 d a -> Unit m d a
    """  #418 (line in Coconut source)
    return _coconut_tail_call_of(mkUnit)(name, factor, unit)  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkUnitQ)  #415 (line in Coconut source)


_coconut_typevar_D_7 = _coconut.typing.TypeVar("_coconut_typevar_D_7", infer_variance=True)  #422 (line in Coconut source)

@_coconut_tco  #422 (line in Coconut source)
def mkUnitZ(name: UnitName, factor: float, unit: Unit[_coconut_typevar_D_7]) -> Unit[_coconut_typevar_D_7]:  #422 (line in Coconut source)
    """
    mkUnitZ :: Num a => UnitName m -> Integer -> Unit m1 d a -> Unit m d a
    """  #425 (line in Coconut source)
    return _coconut_tail_call_of(mkUnit)(name, factor, unit)  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkUnitZ)  #422 (line in Coconut source)


_coconut_typevar_D_8 = _coconut.typing.TypeVar("_coconut_typevar_D_8", infer_variance=True)  #429 (line in Coconut source)
_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #429 (line in Coconut source)

def showIn(unit: Unit[_coconut_typevar_D_8], x: Quantity[_coconut_typevar_D_8, _coconut_typevar_A_9]) -> str:  #429 (line in Coconut source)
    """
    showIn :: (Show a, Fractional a) => Unit m d a -> Quantity d a -> String
    """  #432 (line in Coconut source)
    after = "" if unit.name == One() else f"\xa0{show(unit.name)}"  #433 (line in Coconut source)
    return show(numberOf(x, unit)) + after  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showIn)  #429 (line in Coconut source)


_coconut_typevar_D_9 = _coconut.typing.TypeVar("_coconut_typevar_D_9", infer_variance=True)  #437 (line in Coconut source)

@_coconut_tco  #437 (line in Coconut source)
def strengthen(unit: Unit[_coconut_typevar_D_9]) -> Maybe[Unit[_coconut_typevar_D_9]]:  #437 (line in Coconut source)
    """
    strengthen :: Unit m d a -> Maybe (Unit Metric d a)
    -- the unit, if it can have a prefix
    """  #441 (line in Coconut source)
    if (isinstance)(unit.name, MetricAtomic):  #442 (line in Coconut source)
        return _coconut_tail_call_of(Just)(unit)  #442 (line in Coconut source)
    return nothing  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strengthen)  #437 (line in Coconut source)


__all__ = [  #445 (line in Coconut source)
    "Quantity",  #446 (line in Coconut source)
    "Dimensionless",  #447 (line in Coconut source)
    "Unit",  #448 (line in Coconut source)
    "measured",  #449 (line in Coconut source)
    "numberOf",  #450 (line in Coconut source)
    "nroot",  #451 (line in Coconut source)
    "one",  #452 (line in Coconut source)
    "siUnit",  #453 (line in Coconut source)
    "mkUnit",  #454 (line in Coconut source)
    "mkUnitR",  #455 (line in Coconut source)
    "mkUnitQ",  #456 (line in Coconut source)
    "mkUnitZ",  #457 (line in Coconut source)
    "showIn",  #458 (line in Coconut source)
    "strengthen"]  #459 (line in Coconut source)
