#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd12e81a0

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



import math as _math  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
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
from prelude.Numeric.Units.Dimensional.Dimensions import AnyDimension  #23 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import Dim  #23 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DimensionError  #23 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DOne  #23 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DynamicDimension  #23 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import fractionalPower  #23 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import SomeDimension  #23 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.UnitNames import baseUnitName  #32 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.UnitNames import MetricAtomic  #32 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.UnitNames import One  #32 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.UnitNames import UnitName  #32 (line in Coconut source)


_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #40 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #40 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #86 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #90 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #94 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #98 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #106 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #113 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #180 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #185 (line in Coconut source)
class Quantity(FloatingNumber, _coconut.typing.Generic[_coconut_typevar_D_0, _coconut_typevar_A_0]):  #40 (line in Coconut source)
    """
    type Quantity = Dimensional DQuantity
    -- a number of units, kept as how many of the SI's it is

    +, -, and comparisons are for quantities of the same dimension, and *, /,
    and ** make quantities of others. A plain number is a dimensionless
    quantity, and 0 has any dimension.
    """  #48 (line in Coconut source)
    __slots__ = ("value", "dim")  #49 (line in Coconut source)
    # so that numpy leaves its arrays' operators to these
    __array_ufunc__ = None  #51 (line in Coconut source)

    value: _coconut_typevar_A_0  #53 (line in Coconut source)
    dim: _coconut.typing.Optional[Dim]  #54 (line in Coconut source)

    def __init__(self, value: _coconut_typevar_A_0, dim: _coconut.typing.Optional[Dim]=Dim()) -> None:  #56 (line in Coconut source)
        self.value = value  # NOQA (setting up the new object)  #57 (line in Coconut source)
        self.dim = dim  # NOQA (setting up the new object)  #58 (line in Coconut source)


    @_coconut_tco  #60 (line in Coconut source)
    def __dynamicDimension__(self) -> DynamicDimension:  #60 (line in Coconut source)
        if self.dim is None:  #61 (line in Coconut source)
            return _coconut_tail_call_of(AnyDimension)()  #61 (line in Coconut source)
        return _coconut_tail_call_of(SomeDimension)(self.dim)  #61 (line in Coconut source)

    # Showing:


    def __repr__(self) -> str:  #66 (line in Coconut source)
        return f"{self.value!r}{_unit_after(self.dim)}"  #66 (line in Coconut source)


    def __show__(self) -> str:  #68 (line in Coconut source)
        return f"{show(self.value)}{_unit_after(self.dim)}"  #68 (line in Coconut source)


    def __format__(self, spec: str) -> str:  #70 (line in Coconut source)
        return (f"{format(self.value, spec)}{_unit_after(self.dim)}")  #71 (line in Coconut source)

    # Comparing:


    def __eq__(self, other: T.Any) -> bool:  #76 (line in Coconut source)
        that = _quantity(other)  #77 (line in Coconut source)
        return that is not None and (  #78 (line in Coconut source)
            self.dim == that.dim or self.dim is None or that.dim is None  #79 (line in Coconut source)
            ) and bool(self.value == that.value)  #80 (line in Coconut source)


    def __ne__(self, other: T.Any) -> bool:  #82 (line in Coconut source)
        return not self == other  #82 (line in Coconut source)


    def __hash__(self) -> int:  #84 (line in Coconut source)
        return hash(self.value)  #84 (line in Coconut source)


    def __lt__(  #86 (line in Coconut source)
        self, other: _coconut.typing.Union[Quantity[_coconut_typevar_D_0, _coconut_typevar_B_0], float]) -> bool:  #87 (line in Coconut source)
        return _together(  #86 (line in Coconut source)
            "<", (_coconut.operator.lt), self, other  #87 (line in Coconut source)
            )[1]  #88 (line in Coconut source)


    def __le__(  #90 (line in Coconut source)
        self, other: _coconut.typing.Union[Quantity[_coconut_typevar_D_0, _coconut_typevar_B_1], float]) -> bool:  #91 (line in Coconut source)
        return _together(  #90 (line in Coconut source)
            "<=", (_coconut.operator.le), self, other  #91 (line in Coconut source)
            )[1]  #92 (line in Coconut source)


    def __gt__(  #94 (line in Coconut source)
        self, other: _coconut.typing.Union[Quantity[_coconut_typevar_D_0, _coconut_typevar_B_2], float]) -> bool:  #95 (line in Coconut source)
        return _together(  #94 (line in Coconut source)
            ">", (_coconut.operator.gt), self, other  #95 (line in Coconut source)
            )[1]  #96 (line in Coconut source)


    def __ge__(  #98 (line in Coconut source)
        self, other: _coconut.typing.Union[Quantity[_coconut_typevar_D_0, _coconut_typevar_B_3], float]) -> bool:  #99 (line in Coconut source)
        return _together(  #98 (line in Coconut source)
            ">=", (_coconut.operator.ge), self, other  #99 (line in Coconut source)
            )[1]  #100 (line in Coconut source)


    def __bool__(self) -> bool:  #102 (line in Coconut source)
        return bool(self.value)  #102 (line in Coconut source)

    # Arithmetic:


    @_coconut_tco  #106 (line in Coconut source)
    def __add__(  #106 (line in Coconut source)
        self, other: _coconut.typing.Union[Quantity[_coconut_typevar_D_0, _coconut_typevar_B_4], float]) -> Quantity[_coconut_typevar_D_0, _coconut_typevar_A_0]:  #109 (line in Coconut source)
        return _coconut_tail_call_of(_combined)("+", (_coconut.operator.add), self, other)  #109 (line in Coconut source)


    @_coconut_tco  #111 (line in Coconut source)
    def __radd__(self, other: float) -> Quantity[_coconut_typevar_D_0, _coconut_typevar_A_0]:  #111 (line in Coconut source)
        return _coconut_tail_call_of(_combined)("+", (_coconut.operator.add), other, self)  #111 (line in Coconut source)


    @_coconut_tco  #113 (line in Coconut source)
    def __sub__(  #113 (line in Coconut source)
        self, other: _coconut.typing.Union[Quantity[_coconut_typevar_D_0, _coconut_typevar_B_5], float]) -> Quantity[_coconut_typevar_D_0, _coconut_typevar_A_0]:  #116 (line in Coconut source)
        return _coconut_tail_call_of(_combined)("-", (_coconut_minus), self, other)  #116 (line in Coconut source)


    @_coconut_tco  #118 (line in Coconut source)
    def __rsub__(self, other: float) -> Quantity[_coconut_typevar_D_0, _coconut_typevar_A_0]:  #118 (line in Coconut source)
        return _coconut_tail_call_of(_combined)("-", (_coconut_minus), other, self)  #118 (line in Coconut source)


    @T.overload  #120 (line in Coconut source)
    def __mul__(  #121 (line in Coconut source)
        self,  #122 (line in Coconut source)
        other: _coconut.typing.Union[Quantity[T.Any, T.Any], Unit[T.Any]]  #123 (line in Coconut source)
        ) -> Quantity[T.Any, _coconut_typevar_A_0]:  #124 (line in Coconut source)
        ...  #121 (line in Coconut source)


    @T.overload  #126 (line in Coconut source)
    def __mul__(self, other: T.Any) -> Quantity[_coconut_typevar_D_0, _coconut_typevar_A_0]:  #127 (line in Coconut source)
        ...  #127 (line in Coconut source)


    def __mul__(self, other: T.Any) -> T.Any:  #129 (line in Coconut source)
        that = _quantity(other)  #130 (line in Coconut source)
        return (  #131 (line in Coconut source)
            NotImplemented  #132 (line in Coconut source)
            if that is None  #133 (line in Coconut source)
            else Quantity(self.value * that.value, _dims((_coconut.operator.mul), self.dim, that.dim)))  #134 (line in Coconut source)


    def __rmul__(self, other: T.Any) -> Quantity[_coconut_typevar_D_0, _coconut_typevar_A_0]:  #137 (line in Coconut source)
        return Quantity(  #137 (line in Coconut source)
            other * self.value, self.dim)  #138 (line in Coconut source)


    @T.overload  #141 (line in Coconut source)
    def __truediv__(  #142 (line in Coconut source)
        self,  #143 (line in Coconut source)
        other: _coconut.typing.Union[Quantity[T.Any, T.Any], Unit[T.Any]]  #144 (line in Coconut source)
        ) -> Quantity[T.Any, _coconut_typevar_A_0]:  #145 (line in Coconut source)
        ...  #142 (line in Coconut source)


    @T.overload  #147 (line in Coconut source)
    def __truediv__(self, other: T.Any) -> Quantity[_coconut_typevar_D_0, _coconut_typevar_A_0]:  #148 (line in Coconut source)
        ...  #148 (line in Coconut source)


    def __truediv__(self, other: T.Any) -> T.Any:  #150 (line in Coconut source)
        that = _quantity(other)  #151 (line in Coconut source)
        return (  #152 (line in Coconut source)
            NotImplemented  #153 (line in Coconut source)
            if that is None  #154 (line in Coconut source)
            else Quantity(self.value / that.value, _dims((_coconut.operator.truediv), self.dim, that.dim)))  #155 (line in Coconut source)


    def __rtruediv__(self, other: T.Any) -> Quantity[T.Any, _coconut_typevar_A_0]:  #158 (line in Coconut source)
        return Quantity(  #158 (line in Coconut source)
            other / self.value, _dims((_coconut.operator.truediv), Dim(), self.dim))  #159 (line in Coconut source)


    def __pow__(self, n: T.Any) -> Quantity[T.Any, _coconut_typevar_A_0]:  #162 (line in Coconut source)
        power = _plain("**", _quantity(n))  #163 (line in Coconut source)
        return Quantity(  #164 (line in Coconut source)
            self.value**power, None if self.dim is None else _raised(self.dim, power))  #165 (line in Coconut source)


    def __rpow__(self, x: T.Any) -> Quantity[DOne, _coconut_typevar_A_0]:  #168 (line in Coconut source)
        return Quantity(x**_plain("**", self))  #168 (line in Coconut source)


    def __neg__(self) -> Quantity[_coconut_typevar_D_0, _coconut_typevar_A_0]:  # type: ignore[operator]  #170 (line in Coconut source)
        return Quantity(-self.value, self.dim)  # type: ignore[operator]  #170 (line in Coconut source)


    def __pos__(self) -> Quantity[_coconut_typevar_D_0, _coconut_typevar_A_0]:  #172 (line in Coconut source)
        return self  #172 (line in Coconut source)


    def __abs__(self) -> Quantity[_coconut_typevar_D_0, _coconut_typevar_A_0]:  # type: ignore[arg-type]  #174 (line in Coconut source)
        return Quantity(abs(self.value), self.dim)  # type: ignore[arg-type]  #174 (line in Coconut source)


    def __signum__(self) -> Quantity[DOne, _coconut_typevar_A_0]:  # type: ignore[type-var]  #176 (line in Coconut source)
        return Quantity(_num.signum(self.value))  # type: ignore[type-var]  #176 (line in Coconut source)


    def __float__(self) -> float:  #178 (line in Coconut source)
        return float(_plain("float", self))  #178 (line in Coconut source)


    def __mappend__(self, other: Quantity[_coconut_typevar_D_0, _coconut_typevar_B_6]) -> Quantity[_coconut_typevar_D_0, _coconut_typevar_A_0]:  #180 (line in Coconut source)
        return self + other  #180 (line in Coconut source)


    @staticmethod  #182 (line in Coconut source)
    def __mempty__() -> Quantity[T.Any, T.Any]:  #183 (line in Coconut source)
        return Quantity(0, None)  #183 (line in Coconut source)


    def __fmap__(  #185 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_7]) -> Quantity[DOne, _coconut_typevar_B_7]:  #186 (line in Coconut source)
        return Quantity(  #185 (line in Coconut source)
            func(_plain("fmap", self)))  #186 (line in Coconut source)


    @_coconut_tco  #189 (line in Coconut source)
    def __isNaN__(self) -> bool:  #189 (line in Coconut source)
        return _coconut_tail_call_of(_num.isNaN)(self.value)  #189 (line in Coconut source)


    @_coconut_tco  #191 (line in Coconut source)
    def __isInfinite__(self) -> bool:  #191 (line in Coconut source)
        return _coconut_tail_call_of(_num.isInfinite)(self.value)  #191 (line in Coconut source)

    # Floating's functions, of plain numbers:


    @_coconut_tco  #195 (line in Coconut source)
    def __sqrt__(self) -> Quantity[T.Any, _coconut_typevar_A_0]:  #195 (line in Coconut source)
        return _coconut_tail_call_of(nroot)(2, self)  #195 (line in Coconut source)


    @_coconut_tco  #197 (line in Coconut source)
    def __exp__(self) -> Quantity[DOne, _coconut_typevar_A_0]:  #197 (line in Coconut source)
        return _coconut_tail_call_of(_applied)("exp", _num.exp, self)  #197 (line in Coconut source)


    @_coconut_tco  #199 (line in Coconut source)
    def __log__(self) -> Quantity[DOne, _coconut_typevar_A_0]:  #199 (line in Coconut source)
        return _coconut_tail_call_of(_applied)("log", _num.log, self)  #199 (line in Coconut source)


    @_coconut_tco  #201 (line in Coconut source)
    def __sin__(self) -> Quantity[DOne, _coconut_typevar_A_0]:  #201 (line in Coconut source)
        return _coconut_tail_call_of(_applied)("sin", _num.sin, self)  #201 (line in Coconut source)


    @_coconut_tco  #203 (line in Coconut source)
    def __cos__(self) -> Quantity[DOne, _coconut_typevar_A_0]:  #203 (line in Coconut source)
        return _coconut_tail_call_of(_applied)("cos", _num.cos, self)  #203 (line in Coconut source)


    @_coconut_tco  #205 (line in Coconut source)
    def __tan__(self) -> Quantity[DOne, _coconut_typevar_A_0]:  #205 (line in Coconut source)
        return _coconut_tail_call_of(_applied)("tan", _num.tan, self)  #205 (line in Coconut source)


    @_coconut_tco  #207 (line in Coconut source)
    def __asin__(self) -> Quantity[DOne, _coconut_typevar_A_0]:  #207 (line in Coconut source)
        return _coconut_tail_call_of(_applied)("asin", _num.asin, self)  #207 (line in Coconut source)


    @_coconut_tco  #209 (line in Coconut source)
    def __acos__(self) -> Quantity[DOne, _coconut_typevar_A_0]:  #209 (line in Coconut source)
        return _coconut_tail_call_of(_applied)("acos", _num.acos, self)  #209 (line in Coconut source)


    @_coconut_tco  #211 (line in Coconut source)
    def __atan__(self) -> Quantity[DOne, _coconut_typevar_A_0]:  #211 (line in Coconut source)
        return _coconut_tail_call_of(_applied)("atan", _num.atan, self)  #211 (line in Coconut source)


    @_coconut_tco  #213 (line in Coconut source)
    def __sinh__(self) -> Quantity[DOne, _coconut_typevar_A_0]:  #213 (line in Coconut source)
        return _coconut_tail_call_of(_applied)("sinh", _num.sinh, self)  #213 (line in Coconut source)


    @_coconut_tco  #215 (line in Coconut source)
    def __cosh__(self) -> Quantity[DOne, _coconut_typevar_A_0]:  #215 (line in Coconut source)
        return _coconut_tail_call_of(_applied)("cosh", _num.cosh, self)  #215 (line in Coconut source)


    @_coconut_tco  #217 (line in Coconut source)
    def __tanh__(self) -> Quantity[DOne, _coconut_typevar_A_0]:  #217 (line in Coconut source)
        return _coconut_tail_call_of(_applied)("tanh", _num.tanh, self)  #217 (line in Coconut source)


    @_coconut_tco  #219 (line in Coconut source)
    def __asinh__(self) -> Quantity[DOne, _coconut_typevar_A_0]:  #219 (line in Coconut source)
        return _coconut_tail_call_of(_applied)("asinh", _num.asinh, self)  #219 (line in Coconut source)


    @_coconut_tco  #221 (line in Coconut source)
    def __acosh__(self) -> Quantity[DOne, _coconut_typevar_A_0]:  #221 (line in Coconut source)
        return _coconut_tail_call_of(_applied)("acosh", _num.acosh, self)  #221 (line in Coconut source)


    @_coconut_tco  #223 (line in Coconut source)
    def __atanh__(self) -> Quantity[DOne, _coconut_typevar_A_0]:  #223 (line in Coconut source)
        return _coconut_tail_call_of(_applied)("atanh", _num.atanh, self)  #223 (line in Coconut source)


    @_coconut_tco  #225 (line in Coconut source)
    def __log1p__(self) -> Quantity[DOne, _coconut_typevar_A_0]:  #225 (line in Coconut source)
        return _coconut_tail_call_of(_applied)("log1p", _num.log1p, self)  #225 (line in Coconut source)


    @_coconut_tco  #227 (line in Coconut source)
    def __expm1__(self) -> Quantity[DOne, _coconut_typevar_A_0]:  #227 (line in Coconut source)
        return _coconut_tail_call_of(_applied)("expm1", _num.expm1, self)  #227 (line in Coconut source)


    def __atan2__(self, x: T.Any) -> Quantity[DOne, _coconut_typevar_A_0]:  #229 (line in Coconut source)
        return Quantity(  #229 (line in Coconut source)
            _together("atan2", _num.atan2, self, x)[1])  #230 (line in Coconut source)


    def __ratan2__(self, y: T.Any) -> Quantity[DOne, _coconut_typevar_A_0]:  #233 (line in Coconut source)
        return Quantity(  #233 (line in Coconut source)
            _together("atan2", _num.atan2, y, self)[1])  #234 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #233 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #233 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #238 (line in Coconut source)
if TYPE_CHECKING:  #238 (line in Coconut source)
    Dimensionless = _coconut.TypeAliasType("Dimensionless", 'Quantity[DOne, _coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #238 (line in Coconut source)
else:  #238 (line in Coconut source)
    Dimensionless = _coconut_type_alias('Dimensionless', 'Quantity[DOne, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #238 (line in Coconut source)



_coconut_typevar_D_1 = _coconut.typing.TypeVar("_coconut_typevar_D_1", infer_variance=True)  #241 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #278 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #291 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #297 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #310 (line in Coconut source)
class Unit(_coconut.typing.Generic[_coconut_typevar_D_1]):  #241 (line in Coconut source)
    """
    type Unit m = Dimensional (DUnit m)
    -- something to measure with: its name, how many of the SI's unit it is,
    --  and its dimension

    3 * meter is a quantity, and meter / second and meter ** 2 are units.
    """  #248 (line in Coconut source)
    __slots__ = ("name", "exactValue", "dim")  #249 (line in Coconut source)
    __array_ufunc__ = None  #250 (line in Coconut source)

    name: UnitName  #252 (line in Coconut source)
    exactValue: ExactPi  #253 (line in Coconut source)
    dim: Dim  #254 (line in Coconut source)

    def __init__(self, name: UnitName, exactValue: ExactPi, dim: Dim) -> None:  #256 (line in Coconut source)
        self.name = name  # NOQA (setting up the new object)  #257 (line in Coconut source)
        self.exactValue = exactValue  # NOQA (setting up the new object)  #258 (line in Coconut source)
        self.dim = dim  # NOQA (setting up the new object)  #259 (line in Coconut source)


    @_coconut_tco  #261 (line in Coconut source)
    def __dynamicDimension__(self) -> DynamicDimension:  #261 (line in Coconut source)
        return _coconut_tail_call_of(SomeDimension)(self.dim)  #261 (line in Coconut source)


    def __repr__(self) -> str:  #263 (line in Coconut source)
        return (f"The unit {show(self.name)}, with value {self.exactValue!r} (or {float(self.exactValue)})")  #264 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #267 (line in Coconut source)
        return (_coconut.isinstance)(other, Unit) and (self.name, self.exactValue, self.dim) == (  #268 (line in Coconut source)
            other.name, other.exactValue, other.dim)  #269 (line in Coconut source)


    def __hash__(self) -> int:  #272 (line in Coconut source)
        return hash((self.exactValue, self.dim))  #272 (line in Coconut source)


    @T.overload  #274 (line in Coconut source)
    def __mul__(self, other: Unit[T.Any]) -> Unit[T.Any]:  #275 (line in Coconut source)
        ...  #275 (line in Coconut source)


    @T.overload  #277 (line in Coconut source)
    def __mul__(self, other: Quantity[T.Any, _coconut_typevar_A_2]) -> Quantity[T.Any, _coconut_typevar_A_2]:  #278 (line in Coconut source)
        ...  #278 (line in Coconut source)


    def __mul__(self, other: T.Any) -> T.Any:  #280 (line in Coconut source)
        if (_coconut.isinstance)(other, Unit):  #281 (line in Coconut source)
            return Unit(  #282 (line in Coconut source)
                self.name * other.name,  #283 (line in Coconut source)
                self.exactValue * other.exactValue,  #284 (line in Coconut source)
                self.dim * other.dim)  #285 (line in Coconut source)
        return (  #287 (line in Coconut source)
            measured(1, self) * other if (_coconut.isinstance)(other, Quantity) else NotImplemented)  #288 (line in Coconut source)


    @_coconut_tco  #291 (line in Coconut source)
    def __rmul__(self, x: _coconut_typevar_A_3) -> Quantity[_coconut_typevar_D_1, _coconut_typevar_A_3]:  #291 (line in Coconut source)
        return _coconut_tail_call_of(measured)(x, self)  #291 (line in Coconut source)


    @T.overload  #293 (line in Coconut source)
    def __truediv__(self, other: Unit[T.Any]) -> Unit[T.Any]:  #294 (line in Coconut source)
        ...  #294 (line in Coconut source)


    @T.overload  #296 (line in Coconut source)
    def __truediv__(self, other: Quantity[T.Any, _coconut_typevar_A_4]) -> Quantity[T.Any, _coconut_typevar_A_4]:  #297 (line in Coconut source)
        ...  #297 (line in Coconut source)


    def __truediv__(self, other: T.Any) -> T.Any:  #299 (line in Coconut source)
        if (_coconut.isinstance)(other, Unit):  #300 (line in Coconut source)
            return Unit(  #301 (line in Coconut source)
                self.name / other.name,  #302 (line in Coconut source)
                self.exactValue / other.exactValue,  #303 (line in Coconut source)
                self.dim / other.dim)  #304 (line in Coconut source)
        return (  #306 (line in Coconut source)
            measured(1, self) / other if (_coconut.isinstance)(other, Quantity) else NotImplemented)  #307 (line in Coconut source)


    @_coconut_tco  #310 (line in Coconut source)
    def __rtruediv__(self, x: _coconut_typevar_A_5) -> Quantity[T.Any, _coconut_typevar_A_5]:  #310 (line in Coconut source)
        return _coconut_tail_call_of(measured)(x, self**-1)  #310 (line in Coconut source)


    def __pow__(self, n: int) -> Unit[T.Any]:  #312 (line in Coconut source)
        return Unit(  #312 (line in Coconut source)
            self.name**n, self.exactValue**n, self.dim**n)  #313 (line in Coconut source)


    def __mappend__(self, other: Unit[T.Any]) -> Unit[T.Any]:  #316 (line in Coconut source)
        return self * other  #316 (line in Coconut source)


    @staticmethod  #318 (line in Coconut source)
    def __mempty__() -> Unit[T.Any]:  #319 (line in Coconut source)
        return one  #319 (line in Coconut source)


    # Numbers and units:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #319 (line in Coconut source)

_coconut_typevar_D_2 = _coconut.typing.TypeVar("_coconut_typevar_D_2", infer_variance=True)  #325 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #325 (line in Coconut source)

def measured(x: _coconut_typevar_A_6, unit: Unit[_coconut_typevar_D_2]) -> Quantity[_coconut_typevar_D_2, _coconut_typevar_A_6]:  #325 (line in Coconut source)
    """
    (*~) :: Num a => a -> Unit m d a -> Quantity d a
    -- this many of a unit
    """  #329 (line in Coconut source)
    return Quantity(_scaled(x, unit.exactValue), unit.dim)  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(measured)  #325 (line in Coconut source)


_coconut_typevar_D_3 = _coconut.typing.TypeVar("_coconut_typevar_D_3", infer_variance=True)  #333 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #333 (line in Coconut source)

@_coconut_tco  #337 (line in Coconut source)
def numberOf(x: Quantity[_coconut_typevar_D_3, _coconut_typevar_A_7], unit: Unit[_coconut_typevar_D_3]) -> _coconut_typevar_A_7:  #333 (line in Coconut source)
    """
    (/~) :: Fractional a => Quantity d a -> Unit m d a -> a
    -- how many of a unit it is
    """  #337 (line in Coconut source)
    return _coconut_tail_call_of(_scaled)(  #338 (line in Coconut source)
        _together("/~", lambda value, _: value, x, Quantity(1, unit.dim))[1],  #339 (line in Coconut source)
        1 / unit.exactValue)  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(numberOf)  #333 (line in Coconut source)


if TYPE_CHECKING:  #344 (line in Coconut source)
    @_coconut_tco  #344 (line in Coconut source)
    def _scaled(x: T.Any, by: ExactPi) -> T.Any:  #344 (line in Coconut source)
        """x times this many, which is exact if it can be."""  #344 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Exact, 'Exact', 2)  # type: _coconut_matched_fields  #352 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Exact, 'Exact', 2)  # type: _coconut_matched_fields  #356 (line in Coconut source)
        _coconut_case_x_0 = x  #347 (line in Coconut source)
        if isExactOne(by):  #347 (line in Coconut source)
            return _coconut_case_x_0  #347 (line in Coconut source)
        _coconut_case_item_0 = x  #348 (line in Coconut source)
        if _coconut.bool():  #348 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #348 (line in Coconut source)
            raise TypeError(f"{_coconut_case_x_1!r} has a unit already")  #349 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(ExactPi, _coconut.typing.cast(ExactPi, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #350 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #350 (line in Coconut source)
            _coconut_case_x_2 = _coconut_case_by_0 = _coconut_sentinel  #350 (line in Coconut source)
            return _coconut_case_x_2 * _coconut_case_by_0  #350 (line in Coconut source)
        if _coconut.isinstance(x, float):  #351 (line in Coconut source)
            _coconut_case_x_3 = _coconut_case_by_1 = _coconut_sentinel  #351 (line in Coconut source)
            return _float_scaled(_coconut_case_x_3, _coconut_case_by_1)  #351 (line in Coconut source)
        _coconut_case_item_1 = x  #352 (line in Coconut source)
        if _coconut.isinstance(by, Exact) and _coconut.bool():  #352 (line in Coconut source)
            _coconut_case_x_4 = _coconut_case_by_2 = _coconut_sentinel  #352 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, int)  #352 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Exact)(by))[0]  #352 (line in Coconut source)
            assert _coconut_case_item_2 == 0  #353 (line in Coconut source)
            _coconut_where_whole_0 = _coconut_case_x_4 * _coconut_case_by_2  #355 (line in Coconut source)
            return (_coconut_where_whole_0.numerator if _coconut_where_whole_0.denominator == 1 else float(_coconut_where_whole_0))  #353 (line in Coconut source)

        if _coconut.isinstance(by, Exact):  #356 (line in Coconut source)
            _coconut_case_x_5 = z = _coconut_case_by_3 = _coconut_sentinel  #356 (line in Coconut source)
            _coconut_where_scaled_0 = _coconut_case_x_5 * _coconut_case_by_3.numerator / _coconut_case_by_3.denominator  #357 (line in Coconut source)
            return _coconut_where_scaled_0 * _math.pi**z if z else _coconut_where_scaled_0  #356 (line in Coconut source)

        _coconut_case_x_6 = _coconut_case_by_4 = _coconut_sentinel  #358 (line in Coconut source)
        return _coconut_case_x_6 * float(_coconut_case_by_4)  #358 (line in Coconut source)


else:  #344 (line in Coconut source)
    @_coconut_tco  #344 (line in Coconut source)
    @_coconut_match_params('0 x, by', {"x": 'T.Any', "by": 'ExactPi', "return": 'T.Any'})  #344 (line in Coconut source)
    def _scaled(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #344 (line in Coconut source)
        """x times this many, which is exact if it can be."""  #344 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #344 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #344 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #344 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #344 (line in Coconut source)
        if not TYPE_CHECKING:  #344 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #344 (line in Coconut source)
        if not _coconut_match_check_0:  #347 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #347 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("by" in _coconut_match_kwargs)):  #347 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #347 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("by")  #347 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #347 (line in Coconut source)
                _coconut_match_set_name_by = _coconut_match_temp_2  #347 (line in Coconut source)
                if not _coconut_match_kwargs:  #347 (line in Coconut source)
                    _coconut_match_check_0 = True  #347 (line in Coconut source)
            if _coconut_match_check_0:  #347 (line in Coconut source)
                x = _coconut_match_set_name_x  #347 (line in Coconut source)
                by = _coconut_match_set_name_by  #347 (line in Coconut source)
                if isExactOne(by):  #347 (line in Coconut source)

                    return x  #347 (line in Coconut source)
                else:  #347 (line in Coconut source)
                    _coconut_match_check_0 = False  #347 (line in Coconut source)

        if not _coconut_match_check_0:  #348 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #348 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #348 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], (Quantity, Unit)):  #348 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #348 (line in Coconut source)
                    if not _coconut_match_kwargs:  #348 (line in Coconut source)
                        _coconut_match_check_0 = True  #348 (line in Coconut source)
            if _coconut_match_check_0:  #348 (line in Coconut source)
                x = _coconut_match_set_name_x  #348 (line in Coconut source)

                raise TypeError(f"{x!r} has a unit already")  #349 (line in Coconut source)

        if not _coconut_match_check_0:  #350 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #350 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("by" in _coconut_match_kwargs)):  #350 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #350 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("by")  #350 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, ExactPi):  #350 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3  #350 (line in Coconut source)
                    _coconut_match_set_name_by = _coconut_match_temp_4  #350 (line in Coconut source)
                    if not _coconut_match_kwargs:  #350 (line in Coconut source)
                        _coconut_match_check_0 = True  #350 (line in Coconut source)
            if _coconut_match_check_0:  #350 (line in Coconut source)
                x = _coconut_match_set_name_x  #350 (line in Coconut source)
                by = _coconut_match_set_name_by  #350 (line in Coconut source)

                return x * by  #350 (line in Coconut source)

        if not _coconut_match_check_0:  #351 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #351 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("by" in _coconut_match_kwargs)):  #351 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #351 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("by")  #351 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_5, float):  #351 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #351 (line in Coconut source)
                    _coconut_match_set_name_by = _coconut_match_temp_6  #351 (line in Coconut source)
                    if not _coconut_match_kwargs:  #351 (line in Coconut source)
                        _coconut_match_check_0 = True  #351 (line in Coconut source)
            if _coconut_match_check_0:  #351 (line in Coconut source)
                x = _coconut_match_set_name_x  #351 (line in Coconut source)
                by = _coconut_match_set_name_by  #351 (line in Coconut source)

                return _coconut_tail_call_of(_float_scaled)(x, by)  #351 (line in Coconut source)

        if not _coconut_match_check_0:  #352 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #352 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #352 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], int):  #352 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #352 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1]  #352 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, Exact if TYPE_CHECKING or _coconut_type(Exact) is _coconut_type else _coconut_checkable(Exact)):  #352 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_7, Exact, 'Exact', 2)  # type: _coconut_matched_fields  #352 (line in Coconut source)
                        if (_coconut_match_temp_0 is not None) and (_coconut_match_temp_0[0] == 0):  #352 (line in Coconut source)
                            _coconut_match_set_name_by = _coconut_match_temp_0[1]  #352 (line in Coconut source)
                            if not _coconut_match_kwargs:  #352 (line in Coconut source)
                                _coconut_match_check_0 = True  #352 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #352 (line in Coconut source)
                            _coconut_match_check_0 = None  #352 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_7, Exact, 'Exact', 2, ())  #352 (line in Coconut source)
            if _coconut_match_check_0:  #352 (line in Coconut source)
                x = _coconut_match_set_name_x  #352 (line in Coconut source)
                by = _coconut_match_set_name_by  #352 (line in Coconut source)

                _coconut_where_whole_0 = x * by  #355 (line in Coconut source)
                return (_coconut_where_whole_0.numerator if _coconut_where_whole_0.denominator == 1 else float(_coconut_where_whole_0))  #353 (line in Coconut source)


        if not _coconut_match_check_0:  #356 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #356 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #356 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #356 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #356 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_match_temp_8 or _coconut.isinstance(_coconut_match_temp_8, Exact if TYPE_CHECKING or _coconut_type(Exact) is _coconut_type else _coconut_checkable(Exact))):  #356 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Exact, 'Exact', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_8 else _coconut_match_temp_8  # type: _coconut_matched_fields  #356 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #356 (line in Coconut source)
                        _coconut_match_set_name_z = _coconut_match_temp_9[0]  #356 (line in Coconut source)
                        _coconut_match_set_name_by = _coconut_match_temp_9[1]  #356 (line in Coconut source)
                        if not _coconut_match_kwargs:  #356 (line in Coconut source)
                            _coconut_match_check_0 = True  #356 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #356 (line in Coconut source)
                        _coconut_match_check_0 = None  #356 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, Exact, 'Exact', 2, ())  #356 (line in Coconut source)
            if _coconut_match_check_0:  #356 (line in Coconut source)
                x = _coconut_match_set_name_x  #356 (line in Coconut source)
                z = _coconut_match_set_name_z  #356 (line in Coconut source)
                by = _coconut_match_set_name_by  #356 (line in Coconut source)

                _coconut_where_scaled_0 = x * by.numerator / by.denominator  #357 (line in Coconut source)
                return _coconut_where_scaled_0 * _math.pi**z if z else _coconut_where_scaled_0  #356 (line in Coconut source)


        if not _coconut_match_check_0:  #358 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #358 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("by" in _coconut_match_kwargs)):  #358 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #358 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("by")  #358 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #358 (line in Coconut source)
                _coconut_match_set_name_by = _coconut_match_temp_11  #358 (line in Coconut source)
                if not _coconut_match_kwargs:  #358 (line in Coconut source)
                    _coconut_match_check_0 = True  #358 (line in Coconut source)
            if _coconut_match_check_0:  #358 (line in Coconut source)
                x = _coconut_match_set_name_x  #358 (line in Coconut source)
                by = _coconut_match_set_name_by  #358 (line in Coconut source)

                return x * float(by)  #358 (line in Coconut source)



        if not _coconut_match_check_0:  #344 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _scaled', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #344 (line in Coconut source)




def _float_scaled(x: float, by: ExactPi) -> float:  #361 (line in Coconut source)
    """Divided if by is less than 1, since a divisor that's a whole number is exact."""  #362 (line in Coconut source)
    inverse = toExactRational(1 / by)  #363 (line in Coconut source)
    _coconut_case_match_to_0 = inverse  #364 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #365 (line in Coconut source)
    if TYPE_CHECKING:  #365 (line in Coconut source)
        _coconut_match_set_name_q = _coconut.unmatched  #365 (line in Coconut source)
        q = _coconut.unmatched  #365 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #365 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #365 (line in Coconut source)
        if _coconut_match_temp_12 is not None:  #365 (line in Coconut source)
            _coconut_match_set_name_q = _coconut_match_temp_12[0]  #365 (line in Coconut source)
            _coconut_case_match_check_0 = True  #365 (line in Coconut source)
    if _coconut_case_match_check_0:  #365 (line in Coconut source)
        q = _coconut_match_set_name_q  #365 (line in Coconut source)
    if _coconut_case_match_check_0 and not (q.denominator == 1):  #365 (line in Coconut source)
        _coconut_case_match_check_0 = False  #365 (line in Coconut source)

    if _coconut_case_match_check_0 is True:  #365 (line in Coconut source)
        if TYPE_CHECKING:  #365 (line in Coconut source)
            assert q.denominator == 1  #365 (line in Coconut source)
        return x / q.numerator  #366 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #367 (line in Coconut source)
        return x * approximateValue(by)  #368 (line in Coconut source)


# Quantities together:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_float_scaled)  #361 (line in Coconut source)


if TYPE_CHECKING:  #374 (line in Coconut source)
    @_coconut_tco  #374 (line in Coconut source)
    def _quantity(x: T.Any) -> _coconut.typing.Optional[Quantity[T.Any, T.Any]]:  #374 (line in Coconut source)
        """x as a quantity: one of a unit, and a plain number, which has any dimension if it's 0."""  #374 (line in Coconut source)

        _coconut_case_instance_1 = _coconut.instance_of(Quantity, _coconut.typing.cast(Quantity, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #377 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #377 (line in Coconut source)
            _coconut_case_x_7 = x  #377 (line in Coconut source)
            return _coconut_case_x_7  #377 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Unit, _coconut.typing.cast(Unit, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #378 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #378 (line in Coconut source)
            _coconut_case_x_8 = x  #378 (line in Coconut source)
            return measured(1, _coconut_case_x_8)  #378 (line in Coconut source)
        _coconut_case_item_3 = x  #379 (line in Coconut source)
        if _coconut.bool():  #379 (line in Coconut source)
            assert _coconut_case_item_3 == 0  #379 (line in Coconut source)
            _coconut_case_x_9 = _coconut_case_item_3  #379 (line in Coconut source)
            if (_coconut.isinstance)(_coconut_case_x_9, int):  #379 (line in Coconut source)
                return Quantity(_coconut_case_x_9, None)  #379 (line in Coconut source)
        _coconut_case_x_10 = _coconut_sentinel  #380 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_x_10, str) or _coconut_case_x_10 is None:  #380 (line in Coconut source)
            return None  #380 (line in Coconut source)
        _coconut_case_x_11 = _coconut_sentinel  #381 (line in Coconut source)
        return Quantity(_coconut_case_x_11)  #381 (line in Coconut source)


else:  #374 (line in Coconut source)
    @_coconut_tco  #374 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": '_coconut.typing.Optional[Quantity[T.Any, T.Any]]'})  #374 (line in Coconut source)
    def _quantity(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #374 (line in Coconut source)
        """x as a quantity: one of a unit, and a plain number, which has any dimension if it's 0."""  #374 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #374 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #374 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #374 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #374 (line in Coconut source)
        if not _coconut_match_check_1:  #377 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #377 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #377 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #377 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_13, Quantity):  #377 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_13  #377 (line in Coconut source)
                    if not _coconut_match_kwargs:  #377 (line in Coconut source)
                        _coconut_match_check_1 = True  #377 (line in Coconut source)
            if _coconut_match_check_1:  #377 (line in Coconut source)
                x = _coconut_match_set_name_x  #377 (line in Coconut source)

                return x  #377 (line in Coconut source)

        if not _coconut_match_check_1:  #378 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #378 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #378 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #378 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_14, Unit):  #378 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14  #378 (line in Coconut source)
                    if not _coconut_match_kwargs:  #378 (line in Coconut source)
                        _coconut_match_check_1 = True  #378 (line in Coconut source)
            if _coconut_match_check_1:  #378 (line in Coconut source)
                x = _coconut_match_set_name_x  #378 (line in Coconut source)

                return _coconut_tail_call_of(measured)(1, x)  #378 (line in Coconut source)

        if not _coconut_match_check_1:  #379 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #379 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #379 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #379 (line in Coconut source)
                if _coconut_match_temp_15 == 0:  #379 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_15  #379 (line in Coconut source)
                    if not _coconut_match_kwargs:  #379 (line in Coconut source)
                        _coconut_match_check_1 = True  #379 (line in Coconut source)
            if _coconut_match_check_1:  #379 (line in Coconut source)
                x = _coconut_match_set_name_x  #379 (line in Coconut source)
                if (_coconut.isinstance)(x, int):  #379 (line in Coconut source)

                    return Quantity(x, None)  #379 (line in Coconut source)
                else:  #379 (line in Coconut source)
                    _coconut_match_check_1 = False  #379 (line in Coconut source)

        if not _coconut_match_check_1:  #380 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #380 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #380 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #380 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_16  #380 (line in Coconut source)
                if not _coconut_match_kwargs:  #380 (line in Coconut source)
                    _coconut_match_check_1 = True  #380 (line in Coconut source)
            if _coconut_match_check_1:  #380 (line in Coconut source)
                x = _coconut_match_set_name_x  #380 (line in Coconut source)
                if (_coconut.isinstance)(x, str) or x is None:  #380 (line in Coconut source)

                    return None  #380 (line in Coconut source)
                else:  #380 (line in Coconut source)
                    _coconut_match_check_1 = False  #380 (line in Coconut source)

        if not _coconut_match_check_1:  #381 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #381 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #381 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #381 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_17  #381 (line in Coconut source)
                if not _coconut_match_kwargs:  #381 (line in Coconut source)
                    _coconut_match_check_1 = True  #381 (line in Coconut source)
            if _coconut_match_check_1:  #381 (line in Coconut source)
                x = _coconut_match_set_name_x  #381 (line in Coconut source)

                return Quantity(x)  #381 (line in Coconut source)



        if _coconut_match_check_1 is False:  #374 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _quantity', _coconut_match_args, _coconut_match_kwargs)  #374 (line in Coconut source)




@_coconut_tco  #384 (line in Coconut source)
def _dims(func: _coconut.typing.Callable[[Dim, Dim], Dim], x: _coconut.typing.Optional[Dim], y: _coconut.typing.Optional[Dim]) -> _coconut.typing.Optional[Dim]:  #384 (line in Coconut source)
    if x is None or y is None:  #385 (line in Coconut source)
        return None  #385 (line in Coconut source)
    return _coconut_tail_call_of(func)(x, y)  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dims)  #384 (line in Coconut source)


def _together(  #388 (line in Coconut source)
    name: str,  #389 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #390 (line in Coconut source)
    x: T.Any,  #391 (line in Coconut source)
    y: T.Any) -> (  #392 (line in Coconut source)
    _coconut.typing.Tuple[_coconut.typing.Optional[Dim], T.Any]):  #393 (line in Coconut source)
    """func of the values of two quantities of the same dimension, and what that is."""  #394 (line in Coconut source)
    first, second = _quantity(x), _quantity(y)  #395 (line in Coconut source)
    if first is None or second is None:  #396 (line in Coconut source)
        raise TypeError(f"{name} needs two quantities, not {x!r} and {y!r}")  #397 (line in Coconut source)
    if first.dim is not None and second.dim is not None and first.dim != second.dim:  #398 (line in Coconut source)
        raise DimensionError(  #399 (line in Coconut source)
            f"{name} needs two of the same dimension, not {_described(first.dim)} and {_described(second.dim)}")  #400 (line in Coconut source)
    return (  #402 (line in Coconut source)
        second.dim if first.dim is None else first.dim, func(first.value, second.value))  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_together)  #388 (line in Coconut source)


def _combined(name: str, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: T.Any, y: T.Any) -> T.Any:  #407 (line in Coconut source)
    _coconut_where_dim_0, _coconut_where_value_0 = _together(name, func, x, y)  #409 (line in Coconut source)


    return Quantity(_coconut_where_value_0, _coconut_where_dim_0)  #408 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_combined)  #407 (line in Coconut source)


_dimension_names = (  #412 (line in Coconut source)
    "length", "mass", "time", "current", "temperature", "amount", "luminosity")  #413 (line in Coconut source)


def _described(dim: Dim) -> str:  #417 (line in Coconut source)
    """Such as "length / time (m s^-1)"."""  #418 (line in Coconut source)

    def shown(powers: T.Any) -> str:  #420 (line in Coconut source)
        return (" * ".join([_coconut_comp_name if _coconut_comp_n == 1 else f"{_coconut_comp_name}^{_coconut_comp_n}" for _coconut_comp_name, _coconut_comp_n in powers]) or "1")  #421 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(shown, None, lambda: {"T": lambda: T, "str": lambda: str})  #420 (line in Coconut source)


    named = [*zip(_dimension_names, dim),]  #424 (line in Coconut source)
    above, below = (  #425 (line in Coconut source)
        [(name, n) for name, n in named if n > 0],  #426 (line in Coconut source)
        [(name, -n) for name, n in named if n < 0])  #427 (line in Coconut source)
    if not above and not below:  #429 (line in Coconut source)
        return "a plain number"  #430 (line in Coconut source)
    return f"{shown(above)}{' / ' if below else ''}{' / '.join([shown([each,]) for each in below])} ({show(baseUnitName(dim))})"  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_described)  #417 (line in Coconut source)


def _plain(name: str, x: T.Any) -> T.Any:  #434 (line in Coconut source)
    """The number that a dimensionless quantity is."""  #435 (line in Coconut source)
    if x is None:  #436 (line in Coconut source)
        raise TypeError(f"{name} needs a number")  #437 (line in Coconut source)
    if x.dim is not None and any(x.dim):  #438 (line in Coconut source)
        raise DimensionError(f"{name} needs a plain number, not {_described(x.dim)}")  #439 (line in Coconut source)
    return x.value  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #434 (line in Coconut source)


def _raised(dim: Dim, n: T.Any) -> Dim:  #443 (line in Coconut source)
    """dim ** n, if that's a dimension."""  #444 (line in Coconut source)
    if not any(dim):  #445 (line in Coconut source)
        return dim  #446 (line in Coconut source)
    _coconut_case_match_to_1 = fractionalPower(dim, n)  #447 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #448 (line in Coconut source)
    if TYPE_CHECKING:  #448 (line in Coconut source)
        _coconut_match_set_name_found = _coconut.unmatched  #448 (line in Coconut source)
        found = _coconut.unmatched  #448 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #448 (line in Coconut source)
        _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #448 (line in Coconut source)
        if _coconut_match_temp_18 is not None:  #448 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_18[0]  #448 (line in Coconut source)
            _coconut_case_match_check_1 = True  #448 (line in Coconut source)
    if _coconut_case_match_check_1:  #448 (line in Coconut source)
        found = _coconut_match_set_name_found  #448 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #448 (line in Coconut source)
        return found  #449 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #450 (line in Coconut source)
        raise DimensionError(  #451 (line in Coconut source)
            f"{_described(dim)} to the power of {n} isn't made of whole powers")  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raised)  #443 (line in Coconut source)


def _applied(  #456 (line in Coconut source)
    name: str,  #457 (line in Coconut source)
    func: T.Any,  #458 (line in Coconut source)
    x: Quantity[T.Any, T.Any]  #459 (line in Coconut source)
    ) -> Quantity[DOne, T.Any]:  #460 (line in Coconut source)
    return Quantity(func(_plain(name, x)))  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_applied)  #456 (line in Coconut source)


def _unit_after(dim: _coconut.typing.Optional[Dim]) -> str:  #463 (line in Coconut source)
    return f"\xa0{show(baseUnitName(dim))}" if dim is not None and any(dim) else ""  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unit_after)  #463 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #467 (line in Coconut source)

def nroot(n: int, x: Quantity[T.Any, _coconut_typevar_A_8]) -> Quantity[T.Any, _coconut_typevar_A_8]:  #467 (line in Coconut source)
    """
    nroot :: Floating a => Proxy n -> Quantity d a -> Quantity (NRoot d n) a
    """  #470 (line in Coconut source)
    return Quantity(_num.sqrt(x.value) if n == 2 else x.value**(1 / n), None if x.dim is None else _raised(x.dim, _Fraction(1, n)))  # type: ignore[operator]  #471 (line in Coconut source)


# Units:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nroot)  #467 (line in Coconut source)


one: Unit[DOne] = Unit(One(), Exact(0, _Fraction(1)), Dim())  #480 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #480 (line in Coconut source)


def siUnit(dim: Dim) -> Unit[T.Any]:  #483 (line in Coconut source)
    """
    siUnit :: (KnownDimension d, Num a) => Unit NonMetric d a
    -- the SI's unit for something of this dimension
    """  #487 (line in Coconut source)
    return Unit(baseUnitName(dim), Exact(0, _Fraction(1)), dim)  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(siUnit)  #483 (line in Coconut source)


_coconut_typevar_D_4 = _coconut.typing.TypeVar("_coconut_typevar_D_4", infer_variance=True)  #491 (line in Coconut source)

def mkUnit(  #491 (line in Coconut source)
    name: UnitName,  #492 (line in Coconut source)
    factor: _coconut.typing.Union[ExactPi, float, _Fraction],  #493 (line in Coconut source)
    unit: Unit[_coconut_typevar_D_4]  #494 (line in Coconut source)
    ) -> Unit[_coconut_typevar_D_4]:  #495 (line in Coconut source)
    """A new unit that's this many of another one."""  #496 (line in Coconut source)
    exact = asExactPi(factor)  #497 (line in Coconut source)
    if isExactZero(exact):  #498 (line in Coconut source)
        raise ValueError("Supplying zero as a conversion factor is not valid.")  #499 (line in Coconut source)
    return Unit(name, exact * unit.exactValue, unit.dim)  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkUnit)  #491 (line in Coconut source)


_coconut_typevar_D_5 = _coconut.typing.TypeVar("_coconut_typevar_D_5", infer_variance=True)  #503 (line in Coconut source)

@_coconut_tco  #512 (line in Coconut source)
def mkUnitR(  #503 (line in Coconut source)
    name: UnitName,  #504 (line in Coconut source)
    factor: _coconut.typing.Union[ExactPi, float, _Fraction],  #505 (line in Coconut source)
    unit: Unit[_coconut_typevar_D_5]  #506 (line in Coconut source)
    ) -> Unit[_coconut_typevar_D_5]:  #507 (line in Coconut source)
    """
    mkUnitR :: Floating a => UnitName m -> ExactPi -> Unit m1 d a -> Unit m d a
    -- a new unit that's this many of another one. A float is the number that
    --  it's written as, and Data.ExactPi has multiples of pi
    """  #512 (line in Coconut source)
    return _coconut_tail_call_of(mkUnit)(name, factor, unit)  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkUnitR)  #503 (line in Coconut source)


_coconut_typevar_D_6 = _coconut.typing.TypeVar("_coconut_typevar_D_6", infer_variance=True)  #516 (line in Coconut source)

@_coconut_tco  #519 (line in Coconut source)
def mkUnitQ(name: UnitName, factor: _coconut.typing.Union[float, _Fraction], unit: Unit[_coconut_typevar_D_6]) -> Unit[_coconut_typevar_D_6]:  #516 (line in Coconut source)
    """
    mkUnitQ :: Fractional a => UnitName m -> Rational -> Unit m1 d a -> Unit m d a
    """  #519 (line in Coconut source)
    return _coconut_tail_call_of(mkUnit)(name, factor, unit)  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkUnitQ)  #516 (line in Coconut source)


_coconut_typevar_D_7 = _coconut.typing.TypeVar("_coconut_typevar_D_7", infer_variance=True)  #523 (line in Coconut source)

@_coconut_tco  #526 (line in Coconut source)
def mkUnitZ(name: UnitName, factor: float, unit: Unit[_coconut_typevar_D_7]) -> Unit[_coconut_typevar_D_7]:  #523 (line in Coconut source)
    """
    mkUnitZ :: Num a => UnitName m -> Integer -> Unit m1 d a -> Unit m d a
    """  #526 (line in Coconut source)
    return _coconut_tail_call_of(mkUnit)(name, factor, unit)  #527 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkUnitZ)  #523 (line in Coconut source)


_coconut_typevar_D_8 = _coconut.typing.TypeVar("_coconut_typevar_D_8", infer_variance=True)  #530 (line in Coconut source)
_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #530 (line in Coconut source)

def showIn(unit: Unit[_coconut_typevar_D_8], x: Quantity[_coconut_typevar_D_8, _coconut_typevar_A_9]) -> str:  #530 (line in Coconut source)
    """
    showIn :: (Show a, Fractional a) => Unit m d a -> Quantity d a -> String
    """  #533 (line in Coconut source)
    after = "" if unit.name == One() else f"\xa0{show(unit.name)}"  #534 (line in Coconut source)
    return show(numberOf(x, unit)) + after  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showIn)  #530 (line in Coconut source)


_coconut_typevar_D_9 = _coconut.typing.TypeVar("_coconut_typevar_D_9", infer_variance=True)  #538 (line in Coconut source)

@_coconut_tco  #542 (line in Coconut source)
def strengthen(unit: Unit[_coconut_typevar_D_9]) -> Maybe[Unit[_coconut_typevar_D_9]]:  #538 (line in Coconut source)
    """
    strengthen :: Unit m d a -> Maybe (Unit Metric d a)
    -- the unit, if it can have a prefix
    """  #542 (line in Coconut source)
    if (isinstance)(unit.name, MetricAtomic):  #543 (line in Coconut source)
        return _coconut_tail_call_of(Just)(unit)  #543 (line in Coconut source)
    return nothing  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strengthen)  #538 (line in Coconut source)


__all__ = [  #546 (line in Coconut source)
    "Quantity",  #547 (line in Coconut source)
    "Dimensionless",  #548 (line in Coconut source)
    "Unit",  #549 (line in Coconut source)
    "measured",  #550 (line in Coconut source)
    "numberOf",  #551 (line in Coconut source)
    "nroot",  #552 (line in Coconut source)
    "one",  #553 (line in Coconut source)
    "siUnit",  #554 (line in Coconut source)
    "mkUnit",  #555 (line in Coconut source)
    "mkUnitR",  #556 (line in Coconut source)
    "mkUnitQ",  #557 (line in Coconut source)
    "mkUnitZ",  #558 (line in Coconut source)
    "showIn",  #559 (line in Coconut source)
    "strengthen"]  #560 (line in Coconut source)
