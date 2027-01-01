#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7c4a6f3b

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../../prelude-source/Numeric/Units/Dimensional/Dynamic.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numeric.Units.Dimensional.Dynamic (the dimensional package): quantities whose
dimensions aren't known until the program runs.

Quantities know their dimensions here, so any Quantity is an AnyQuantity:
promoteQuantity checks that it's one of a type, and turns it into that. A
DynQuantity goes on after a mistake, instead of raising a DimensionError: it's
invalidQuantity from then on.

    promoteQuantity(type Length[float], 3.0 * meter)    # Just(3.0 m)
    promoteQuantity(type Mass[float], 3.0 * meter)      # nothing
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

import prelude.base.num as _num  #16 (line in Coconut source)
from prelude.base.num import FloatingNumber  #17 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DimensionError  #19 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import dynamicDimension  #19 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import DynamicDimension  #19 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import isCompatibleWith  #19 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import NoDimension  #19 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import SomeDimension  #19 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Internal import numberOf  #27 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Internal import Quantity  #27 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Internal import Unit  #27 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.UnitNames import UnitName  #28 (line in Coconut source)
from prelude.typevars import TypeForm  #29 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #31 (line in Coconut source)
if TYPE_CHECKING:  #31 (line in Coconut source)
    AnyQuantity = _coconut.TypeAliasType("AnyQuantity", 'Quantity[T.Any, _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    AnyQuantity = _coconut_type_alias('AnyQuantity', 'Quantity[T.Any, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #31 (line in Coconut source)

if TYPE_CHECKING:  #32 (line in Coconut source)
    AnyUnit = _coconut.TypeAliasType("AnyUnit", 'Unit[T.Any]')  # type: _coconut.typing.TypeAlias  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    AnyUnit = _coconut_type_alias('AnyUnit', 'Unit[T.Any]', _coconut.globals())  #32 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #35 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #85 (line in Coconut source)
class DynQuantity(FloatingNumber, _coconut.typing.Generic[_coconut_typevar_A_1]):  #35 (line in Coconut source)
    """
    data DynQuantity a
    -- a quantity, or None if it's invalid
    """  #39 (line in Coconut source)
    __slots__ = ("quantity",)  #40 (line in Coconut source)
    quantity: _coconut.typing.Optional[Quantity[T.Any, _coconut_typevar_A_1]]  #41 (line in Coconut source)

    def __init__(self, quantity: _coconut.typing.Optional[Quantity[T.Any, _coconut_typevar_A_1]]) -> None:  #43 (line in Coconut source)
        self.quantity = quantity  # NOQA (setting up the new object)  #44 (line in Coconut source)


    @_coconut_tco  #46 (line in Coconut source)
    def __dynamicDimension__(self) -> DynamicDimension:  #46 (line in Coconut source)
        if self.quantity is None:  #47 (line in Coconut source)
            return _coconut_tail_call_of(NoDimension)()  #47 (line in Coconut source)
        return _coconut_tail_call_of(dynamicDimension)(self.quantity)  #47 (line in Coconut source)


    def __repr__(self) -> str:  #49 (line in Coconut source)
        return ("invalidQuantity" if self.quantity is None else repr(self.quantity))  #50 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #53 (line in Coconut source)
        return ((_coconut.isinstance)(other, DynQuantity) and self.quantity == other.quantity)  #54 (line in Coconut source)


    def __hash__(self) -> int:  #57 (line in Coconut source)
        return hash(self.quantity)  #57 (line in Coconut source)


    @_coconut_tco  #59 (line in Coconut source)
    def __add__(self, other: T.Any) -> DynQuantity[_coconut_typevar_A_1]:  #59 (line in Coconut source)
        return _coconut_tail_call_of(_attempted)((_coconut.operator.add), self, other)  #59 (line in Coconut source)


    @_coconut_tco  #61 (line in Coconut source)
    def __radd__(self, other: T.Any) -> DynQuantity[_coconut_typevar_A_1]:  #61 (line in Coconut source)
        return _coconut_tail_call_of(_attempted)((_coconut.operator.add), other, self)  #61 (line in Coconut source)


    @_coconut_tco  #63 (line in Coconut source)
    def __sub__(self, other: T.Any) -> DynQuantity[_coconut_typevar_A_1]:  #63 (line in Coconut source)
        return _coconut_tail_call_of(_attempted)((_coconut_minus), self, other)  #63 (line in Coconut source)


    @_coconut_tco  #65 (line in Coconut source)
    def __rsub__(self, other: T.Any) -> DynQuantity[_coconut_typevar_A_1]:  #65 (line in Coconut source)
        return _coconut_tail_call_of(_attempted)((_coconut_minus), other, self)  #65 (line in Coconut source)


    @_coconut_tco  #67 (line in Coconut source)
    def __mul__(self, other: T.Any) -> DynQuantity[_coconut_typevar_A_1]:  #67 (line in Coconut source)
        return _coconut_tail_call_of(_attempted)((_coconut.operator.mul), self, other)  #67 (line in Coconut source)


    @_coconut_tco  #69 (line in Coconut source)
    def __rmul__(self, other: T.Any) -> DynQuantity[_coconut_typevar_A_1]:  #69 (line in Coconut source)
        return _coconut_tail_call_of(_attempted)((_coconut.operator.mul), other, self)  #69 (line in Coconut source)


    @_coconut_tco  #71 (line in Coconut source)
    def __truediv__(self, other: T.Any) -> DynQuantity[_coconut_typevar_A_1]:  #71 (line in Coconut source)
        return _coconut_tail_call_of(_attempted)((_coconut.operator.truediv), self, other)  #71 (line in Coconut source)


    @_coconut_tco  #73 (line in Coconut source)
    def __rtruediv__(self, other: T.Any) -> DynQuantity[_coconut_typevar_A_1]:  #73 (line in Coconut source)
        return _coconut_tail_call_of(_attempted)((_coconut.operator.truediv), other, self)  #73 (line in Coconut source)


    @_coconut_tco  #75 (line in Coconut source)
    def __pow__(self, other: T.Any) -> DynQuantity[_coconut_typevar_A_1]:  #75 (line in Coconut source)
        return _coconut_tail_call_of(_attempted)((_coconut.operator.pow), self, other)  #75 (line in Coconut source)


    @_coconut_tco  #77 (line in Coconut source)
    def __rpow__(self, other: T.Any) -> DynQuantity[_coconut_typevar_A_1]:  #77 (line in Coconut source)
        return _coconut_tail_call_of(_attempted)((_coconut.operator.pow), other, self)  #77 (line in Coconut source)


    @_coconut_tco  #79 (line in Coconut source)
    def __neg__(self) -> DynQuantity[_coconut_typevar_A_1]:  #79 (line in Coconut source)
        return _coconut_tail_call_of(_attempted)((_coconut_minus), self)  #79 (line in Coconut source)


    @_coconut_tco  #81 (line in Coconut source)
    def __abs__(self) -> DynQuantity[_coconut_typevar_A_1]:  #81 (line in Coconut source)
        return _coconut_tail_call_of(_attempted)(abs, self)  #81 (line in Coconut source)


    @_coconut_tco  #83 (line in Coconut source)
    def __signum__(self) -> DynQuantity[_coconut_typevar_A_1]:  #83 (line in Coconut source)
        return _coconut_tail_call_of(_attempted)(_num.signum, self)  #83 (line in Coconut source)


    def __mappend__(self, other: DynQuantity[_coconut_typevar_B_0]) -> DynQuantity[_coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_0]]:  #85 (line in Coconut source)
        return self * other  #85 (line in Coconut source)


    @staticmethod  #87 (line in Coconut source)
    def __mempty__() -> DynQuantity[T.Any]:  #88 (line in Coconut source)
        return DynQuantity(Quantity(1))  #88 (line in Coconut source)


    @_coconut_tco  #90 (line in Coconut source)
    def __sqrt__(self) -> DynQuantity[_coconut_typevar_A_1]:  #90 (line in Coconut source)
        return _coconut_tail_call_of(_attempted)(_num.sqrt, self)  #90 (line in Coconut source)


    @_coconut_tco  #92 (line in Coconut source)
    def __exp__(self) -> DynQuantity[_coconut_typevar_A_1]:  #92 (line in Coconut source)
        return _coconut_tail_call_of(_attempted)(_num.exp, self)  #92 (line in Coconut source)


    @_coconut_tco  #94 (line in Coconut source)
    def __log__(self) -> DynQuantity[_coconut_typevar_A_1]:  #94 (line in Coconut source)
        return _coconut_tail_call_of(_attempted)(_num.log, self)  #94 (line in Coconut source)


    @_coconut_tco  #96 (line in Coconut source)
    def __sin__(self) -> DynQuantity[_coconut_typevar_A_1]:  #96 (line in Coconut source)
        return _coconut_tail_call_of(_attempted)(_num.sin, self)  #96 (line in Coconut source)


    @_coconut_tco  #98 (line in Coconut source)
    def __cos__(self) -> DynQuantity[_coconut_typevar_A_1]:  #98 (line in Coconut source)
        return _coconut_tail_call_of(_attempted)(_num.cos, self)  #98 (line in Coconut source)


    @_coconut_tco  #100 (line in Coconut source)
    def __tan__(self) -> DynQuantity[_coconut_typevar_A_1]:  #100 (line in Coconut source)
        return _coconut_tail_call_of(_attempted)(_num.tan, self)  #100 (line in Coconut source)


    @_coconut_tco  #102 (line in Coconut source)
    def __asin__(self) -> DynQuantity[_coconut_typevar_A_1]:  #102 (line in Coconut source)
        return _coconut_tail_call_of(_attempted)(_num.asin, self)  #102 (line in Coconut source)


    @_coconut_tco  #104 (line in Coconut source)
    def __acos__(self) -> DynQuantity[_coconut_typevar_A_1]:  #104 (line in Coconut source)
        return _coconut_tail_call_of(_attempted)(_num.acos, self)  #104 (line in Coconut source)


    @_coconut_tco  #106 (line in Coconut source)
    def __atan__(self) -> DynQuantity[_coconut_typevar_A_1]:  #106 (line in Coconut source)
        return _coconut_tail_call_of(_attempted)(_num.atan, self)  #106 (line in Coconut source)


    @_coconut_tco  #108 (line in Coconut source)
    def __sinh__(self) -> DynQuantity[_coconut_typevar_A_1]:  #108 (line in Coconut source)
        return _coconut_tail_call_of(_attempted)(_num.sinh, self)  #108 (line in Coconut source)


    @_coconut_tco  #110 (line in Coconut source)
    def __cosh__(self) -> DynQuantity[_coconut_typevar_A_1]:  #110 (line in Coconut source)
        return _coconut_tail_call_of(_attempted)(_num.cosh, self)  #110 (line in Coconut source)


    @_coconut_tco  #112 (line in Coconut source)
    def __tanh__(self) -> DynQuantity[_coconut_typevar_A_1]:  #112 (line in Coconut source)
        return _coconut_tail_call_of(_attempted)(_num.tanh, self)  #112 (line in Coconut source)


    @_coconut_tco  #114 (line in Coconut source)
    def __asinh__(self) -> DynQuantity[_coconut_typevar_A_1]:  #114 (line in Coconut source)
        return _coconut_tail_call_of(_attempted)(_num.asinh, self)  #114 (line in Coconut source)


    @_coconut_tco  #116 (line in Coconut source)
    def __acosh__(self) -> DynQuantity[_coconut_typevar_A_1]:  #116 (line in Coconut source)
        return _coconut_tail_call_of(_attempted)(_num.acosh, self)  #116 (line in Coconut source)


    @_coconut_tco  #118 (line in Coconut source)
    def __atanh__(self) -> DynQuantity[_coconut_typevar_A_1]:  #118 (line in Coconut source)
        return _coconut_tail_call_of(_attempted)(_num.atanh, self)  #118 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #118 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #118 (line in Coconut source)

def _attempted(func: T.Any, *args: T.Any) -> DynQuantity[T.Any]:  #121 (line in Coconut source)
    """func of these quantities, or an invalid one if there's no such thing."""  #122 (line in Coconut source)
    quantities = [x.quantity if (_coconut.isinstance)(x, DynQuantity) else x for x in args]  #123 (line in Coconut source)
    return invalidQuantity if None in quantities else DynQuantity(  #124 (line in Coconut source)
        safe_call(func, *quantities).handle(DimensionError, lambda _: None).unwrap())  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attempted)  #121 (line in Coconut source)


invalidQuantity: DynQuantity[T.Any] = DynQuantity(None)  #129 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #129 (line in Coconut source)
polydimensionalZero: DynQuantity[T.Any] = DynQuantity(Quantity(0, None))  #130 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #130 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #133 (line in Coconut source)

def demoteQuantity(x: Quantity[T.Any, _coconut_typevar_A_2]) -> DynQuantity[_coconut_typevar_A_2]:  #133 (line in Coconut source)
    """
    demoteQuantity :: (Demotable q, Promotable d) => q a -> d a
    -- as a DynQuantity
    """  #137 (line in Coconut source)
    return DynQuantity(x)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(demoteQuantity)  #133 (line in Coconut source)


_coconut_typevar_Q_0 = _coconut.typing.TypeVar("_coconut_typevar_Q_0", infer_variance=True)  #141 (line in Coconut source)

@_coconut_tco  #148 (line in Coconut source)
def promoteQuantity(  #141 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_Q_0],  #142 (line in Coconut source)
    x: _coconut.typing.Union[Quantity[T.Any, T.Any], DynQuantity[T.Any]]  #143 (line in Coconut source)
    ) -> Maybe[_coconut_typevar_Q_0]:  #144 (line in Coconut source)
    """
    promoteQuantity :: (Promotable q, KnownDimension d) => q a -> Maybe (Quantity d a)
    -- as a quantity of this type, if that's its dimension
    """  #148 (line in Coconut source)
    quantity = x.quantity if (_coconut.isinstance)(x, DynQuantity) else x  #149 (line in Coconut source)
    _coconut_case_match_to_0 = dynamicDimension(tp)  #150 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #151 (line in Coconut source)
    if TYPE_CHECKING:  #151 (line in Coconut source)
        _coconut_match_set_name_dim = _coconut_sentinel  #151 (line in Coconut source)
        dim = _coconut_sentinel  #151 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, SomeDimension if TYPE_CHECKING or _coconut_type(SomeDimension) is _coconut_type else _coconut_checkable(SomeDimension)):  #151 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, SomeDimension, 'SomeDimension', 1)  # type: _coconut_matched_fields  #151 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #151 (line in Coconut source)
            _coconut_match_set_name_dim = _coconut_match_temp_0[0]  #151 (line in Coconut source)
            _coconut_case_match_check_0 = True  #151 (line in Coconut source)
    if _coconut_case_match_check_0:  #151 (line in Coconut source)
        dim = _coconut_match_set_name_dim  #151 (line in Coconut source)
    if _coconut_case_match_check_0 and not ((  #151 (line in Coconut source)
        quantity is not None and (isCompatibleWith)(quantity, dim))):  #152 (line in Coconut source)
        _coconut_case_match_check_0 = False  #151 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #151 (line in Coconut source)
        if TYPE_CHECKING:  #151 (line in Coconut source)
            assert (quantity is not None and (isCompatibleWith)(quantity, dim))  #152 (line in Coconut source)
        return _coconut_tail_call_of(Just)(T.cast(_coconut_typevar_Q_0, Quantity(quantity.value, dim)))  #154 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #155 (line in Coconut source)
        return nothing  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(promoteQuantity)  #141 (line in Coconut source)


def demoteUnit(unit: Unit[T.Any]) -> AnyUnit:  #159 (line in Coconut source)
    """
    demoteUnit :: KnownDimension d => Unit m d a -> AnyUnit
    """  #162 (line in Coconut source)
    return unit  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(demoteUnit)  #159 (line in Coconut source)


_coconut_typevar_U_0 = _coconut.typing.TypeVar("_coconut_typevar_U_0", infer_variance=True)  #166 (line in Coconut source)

@_coconut_tco  #170 (line in Coconut source)
def promoteUnit(tp: TypeForm[_coconut_typevar_U_0], unit: AnyUnit) -> Maybe[_coconut_typevar_U_0]:  #166 (line in Coconut source)
    """
    promoteUnit :: KnownDimension d => AnyUnit -> Maybe (Unit NonMetric d ExactPi)
    -- as a unit of this type (such as Unit[DLength]), if that's its dimension
    """  #170 (line in Coconut source)
    if dynamicDimension(tp) == dynamicDimension(unit):  #171 (line in Coconut source)
        return _coconut_tail_call_of(Just)(T.cast(_coconut_typevar_U_0, unit))  #171 (line in Coconut source)
    return nothing  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(promoteUnit)  #166 (line in Coconut source)


def anyUnitName(unit: AnyUnit) -> UnitName:  #174 (line in Coconut source)
    """
    anyUnitName :: AnyUnit -> UnitName NonMetric
    """  #177 (line in Coconut source)
    return unit.name  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anyUnitName)  #174 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #181 (line in Coconut source)

@_coconut_tco  #185 (line in Coconut source)
def howMany(x: _coconut.typing.Union[Quantity[T.Any, _coconut_typevar_A_3], DynQuantity[_coconut_typevar_A_3]], unit: AnyUnit) -> Maybe[_coconut_typevar_A_3]:  #181 (line in Coconut source)
    """
    (/~) :: (Floating a, Promotable q) => q a -> AnyUnit -> Maybe a
    -- how many of the unit it is, if they have the same dimension
    """  #185 (line in Coconut source)
    quantity = x.quantity if (_coconut.isinstance)(x, DynQuantity) else x  #186 (line in Coconut source)
    if quantity is not None and (isCompatibleWith)(quantity, unit.dim):  #189 (line in Coconut source)
        return _coconut_tail_call_of(Just)(numberOf(quantity, unit))  #188 (line in Coconut source)
    return nothing  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(howMany)  #181 (line in Coconut source)


__all__ = [  #194 (line in Coconut source)
    "AnyQuantity",  #195 (line in Coconut source)
    "AnyUnit",  #196 (line in Coconut source)
    "DynQuantity",  #197 (line in Coconut source)
    "invalidQuantity",  #198 (line in Coconut source)
    "polydimensionalZero",  #199 (line in Coconut source)
    "demoteQuantity",  #200 (line in Coconut source)
    "promoteQuantity",  #201 (line in Coconut source)
    "demoteUnit",  #202 (line in Coconut source)
    "promoteUnit",  #203 (line in Coconut source)
    "anyUnitName",  #204 (line in Coconut source)
    "howMany"]  #205 (line in Coconut source)
