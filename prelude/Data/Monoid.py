#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4637e89a

# Compiled with Coconut version 3.4.0-post_dev6
# This file was compiled from ../../prelude-source/Data/Monoid.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Monoid: the Monoid class and its standard newtype instances.

Each newtype is a one-field data type whose field has the Haskell
accessor's name (e.g. Sum(3).getSum == 3) and is shown in record syntax
(show(Sum(3)) == "Sum {getSum = 3}"). All of them are Functors and Monads
except for Any, All, and Endo.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev6', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #10 (line in Coconut source)

from prelude.base.classes import mempty  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.base.classes import mappend  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.base.classes import mconcat  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.base.classes import pure  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.base.classes import asTypeOf  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import nothing  #19 (line in Coconut source)
from prelude.base.enum import minBound  #20 (line in Coconut source)
from prelude.base.enum import maxBound  #20 (line in Coconut source)
from prelude.util import deriving  #21 (line in Coconut source)
from prelude.base.newtype import Newtype  # NOQA (re-exported)  #22 (line in Coconut source)


# Numeric monoids:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #28 (line in Coconut source)
if TYPE_CHECKING:  #28 (line in Coconut source)
    class _coconut_data_fields_Sum(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
        __match_args__ = ('getSum',)  #28 (line in Coconut source)
        def __new__(cls, getSum: '_coconut_typevar_A_0'):  #28 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #28 (line in Coconut source)
        @_coconut.property  #28 (line in Coconut source)
        def getSum(self) -> '_coconut_typevar_A_0':  #28 (line in Coconut source)
            raise _coconut.NotImplementedError()  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    class _coconut_data_fields_Sum(_coconut.typing.NamedTuple("Sum", [("getSum", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
        __slots__ = ()  #28 (line in Coconut source)
class Sum(_coconut_data_fields_Sum[_coconut_typevar_A_0], Newtype, _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
    """
    newtype Sum a = Sum {getSum :: a}
    -- the Monoid under addition
    """  #32 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('getSum',)  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getSum,) = _coconut.data_field_getters(1)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)

    @_coconut_tco  # type: ignore  #33 (line in Coconut source)
    def __mappend__(self, other: Sum[_coconut_typevar_A_0]) -> Sum[_coconut_typevar_A_0]:  # type: ignore  #33 (line in Coconut source)
        return _coconut_tail_call_of(Sum)(self.getSum + other.getSum)  # type: ignore  #33 (line in Coconut source)


    @staticmethod  #35 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    def __mempty__() -> Sum[T.Any]:  #36 (line in Coconut source)
        return _coconut_tail_call_of(Sum)(0)  #36 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #39 (line in Coconut source)
if TYPE_CHECKING:  #39 (line in Coconut source)
    class _coconut_data_fields_Product(_coconut.typing.Tuple['_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #39 (line in Coconut source)
        __match_args__ = ('getProduct',)  #39 (line in Coconut source)
        def __new__(cls, getProduct: '_coconut_typevar_A_1'):  #39 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def getProduct(self) -> '_coconut_typevar_A_1':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    class _coconut_data_fields_Product(_coconut.typing.NamedTuple("Product", [("getProduct", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #39 (line in Coconut source)
        __slots__ = ()  #39 (line in Coconut source)
class Product(_coconut_data_fields_Product[_coconut_typevar_A_1], Newtype, _coconut.typing.Generic[_coconut_typevar_A_1]):  #39 (line in Coconut source)
    """
    newtype Product a = Product {getProduct :: a}
    -- the Monoid under multiplication
    """  #43 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('getProduct',)  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getProduct,) = _coconut.data_field_getters(1)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)

    @_coconut_tco  # type: ignore  #44 (line in Coconut source)
    def __mappend__(self, other: Product[_coconut_typevar_A_1]) -> Product[_coconut_typevar_A_1]:  # type: ignore  #44 (line in Coconut source)
        return _coconut_tail_call_of(Product)(self.getProduct * other.getProduct)  # type: ignore  #44 (line in Coconut source)


    @staticmethod  #46 (line in Coconut source)
    @_coconut_tco  #47 (line in Coconut source)
    def __mempty__() -> Product[T.Any]:  #47 (line in Coconut source)
        return _coconut_tail_call_of(Product)(1)  #47 (line in Coconut source)



_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #50 (line in Coconut source)
if TYPE_CHECKING:  #50 (line in Coconut source)
    class _coconut_data_fields_Min(_coconut.typing.Tuple['_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #50 (line in Coconut source)
        __match_args__ = ('getMin',)  #50 (line in Coconut source)
        def __new__(cls, getMin: '_coconut_typevar_A_2'):  #50 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #50 (line in Coconut source)
        @_coconut.property  #50 (line in Coconut source)
        def getMin(self) -> '_coconut_typevar_A_2':  #50 (line in Coconut source)
            raise _coconut.NotImplementedError()  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    class _coconut_data_fields_Min(_coconut.typing.NamedTuple("Min", [("getMin", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #50 (line in Coconut source)
        __slots__ = ()  #50 (line in Coconut source)
class Min(_coconut_data_fields_Min[_coconut_typevar_A_2], Newtype, _coconut.typing.Generic[_coconut_typevar_A_2]):  #50 (line in Coconut source)
    """
    newtype Min a = Min {getMin :: a}
    -- the Semigroup under min (and Monoid, for Bounded types)
    """  #54 (line in Coconut source)

    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('getMin',)  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getMin,) = _coconut.data_field_getters(1)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)

    def __mappend__(self, other: Min[_coconut_typevar_A_2]) -> Min[_coconut_typevar_A_2]:  #56 (line in Coconut source)
        return self if self.getMin <= other.getMin else other  # type: ignore  #57 (line in Coconut source)


    @_coconut_tco  #59 (line in Coconut source)
    def __mempty__(self) -> Min[_coconut_typevar_A_2]:  #59 (line in Coconut source)
        return _coconut_tail_call_of(Min)(maxBound(self.getMin))  #59 (line in Coconut source)



_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #62 (line in Coconut source)
if TYPE_CHECKING:  #62 (line in Coconut source)
    class _coconut_data_fields_Max(_coconut.typing.Tuple['_coconut_typevar_A_3'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #62 (line in Coconut source)
        __match_args__ = ('getMax',)  #62 (line in Coconut source)
        def __new__(cls, getMax: '_coconut_typevar_A_3'):  #62 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #62 (line in Coconut source)
        @_coconut.property  #62 (line in Coconut source)
        def getMax(self) -> '_coconut_typevar_A_3':  #62 (line in Coconut source)
            raise _coconut.NotImplementedError()  #62 (line in Coconut source)
else:  #62 (line in Coconut source)
    class _coconut_data_fields_Max(_coconut.typing.NamedTuple("Max", [("getMax", '_coconut_typevar_A_3')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #62 (line in Coconut source)
        __slots__ = ()  #62 (line in Coconut source)
class Max(_coconut_data_fields_Max[_coconut_typevar_A_3], Newtype, _coconut.typing.Generic[_coconut_typevar_A_3]):  #62 (line in Coconut source)
    """
    newtype Max a = Max {getMax :: a}
    -- the Semigroup under max (and Monoid, for Bounded types)
    """  #66 (line in Coconut source)

    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('getMax',)  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getMax,) = _coconut.data_field_getters(1)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)

    def __mappend__(self, other: Max[_coconut_typevar_A_3]) -> Max[_coconut_typevar_A_3]:  #68 (line in Coconut source)
        return self if self.getMax >= other.getMax else other  # type: ignore  #69 (line in Coconut source)


    @_coconut_tco  #71 (line in Coconut source)
    def __mempty__(self) -> Max[_coconut_typevar_A_3]:  #71 (line in Coconut source)
        return _coconut_tail_call_of(Max)(minBound(self.getMax))  #71 (line in Coconut source)


# Boolean monoids:



class Any(_coconut.typing.NamedTuple("Any", [("getAny", 'bool')]), Newtype):  #77 (line in Coconut source)
    """
    newtype Any = Any {getAny :: Bool}
    -- the Monoid under (||)
    """  #81 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ('getAny',)  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getAny,) = _coconut.data_field_getters(1)  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)

    @_coconut_tco  #82 (line in Coconut source)
    def __mappend__(self, other: Any) -> Any:  #82 (line in Coconut source)
        return _coconut_tail_call_of(Any)(self.getAny or other.getAny)  #82 (line in Coconut source)


    @staticmethod  #84 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    def __mempty__() -> Any:  #85 (line in Coconut source)
        return _coconut_tail_call_of(Any)(False)  #85 (line in Coconut source)



class All(_coconut.typing.NamedTuple("All", [("getAll", 'bool')]), Newtype):  #88 (line in Coconut source)
    """
    newtype All = All {getAll :: Bool}
    -- the Monoid under (&&)
    """  #92 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('getAll',)  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getAll,) = _coconut.data_field_getters(1)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)

    @_coconut_tco  #93 (line in Coconut source)
    def __mappend__(self, other: All) -> All:  #93 (line in Coconut source)
        return _coconut_tail_call_of(All)(self.getAll and other.getAll)  #93 (line in Coconut source)


    @staticmethod  #95 (line in Coconut source)
    @_coconut_tco  #96 (line in Coconut source)
    def __mempty__() -> All:  #96 (line in Coconut source)
        return _coconut_tail_call_of(All)(True)  #96 (line in Coconut source)


# Maybe monoids:



_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #102 (line in Coconut source)
if TYPE_CHECKING:  #102 (line in Coconut source)
    class _coconut_data_fields_First(_coconut.typing.Tuple['Maybe[_coconut_typevar_A_4]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_4]):  #102 (line in Coconut source)
        __match_args__ = ('getFirst',)  #102 (line in Coconut source)
        def __new__(cls, getFirst: 'Maybe[_coconut_typevar_A_4]'):  #102 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #102 (line in Coconut source)
        @_coconut.property  #102 (line in Coconut source)
        def getFirst(self) -> 'Maybe[_coconut_typevar_A_4]':  #102 (line in Coconut source)
            raise _coconut.NotImplementedError()  #102 (line in Coconut source)
else:  #102 (line in Coconut source)
    class _coconut_data_fields_First(_coconut.typing.NamedTuple("First", [("getFirst", 'Maybe[_coconut_typevar_A_4]')]), _coconut.typing.Generic[_coconut_typevar_A_4]):  #102 (line in Coconut source)
        __slots__ = ()  #102 (line in Coconut source)
class First(_coconut_data_fields_First[_coconut_typevar_A_4], Newtype, _coconut.typing.Generic[_coconut_typevar_A_4]):  #102 (line in Coconut source)
    """
    newtype First a = First {getFirst :: Maybe a}
    -- the leftmost Just
    """  #106 (line in Coconut source)

    __slots__ = ()  #102 (line in Coconut source)
    _coconut_is_data = True  #102 (line in Coconut source)
    __match_args__ = ('getFirst',)  #102 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #102 (line in Coconut source)
    def __eq__(self, other):  #102 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #102 (line in Coconut source)
    def __hash__(self):  #102 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #102 (line in Coconut source)
    if not TYPE_CHECKING:  #102 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #102 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #102 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #102 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #102 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getFirst,) = _coconut.data_field_getters(1)  #102 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #102 (line in Coconut source)

    def __mappend__(self, other: First[_coconut_typevar_A_4]) -> First[_coconut_typevar_A_4]:  #108 (line in Coconut source)
        return self if (isinstance)(self.getFirst, Just) else other  #109 (line in Coconut source)


    @staticmethod  #111 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    def __mempty__() -> First[T.Any]:  #112 (line in Coconut source)
        return _coconut_tail_call_of(First)(nothing)  #112 (line in Coconut source)


    @_coconut_tco  #114 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #114 (line in Coconut source)
        return _coconut_tail_call_of(First)(self.getFirst.__fmap__(func))  #114 (line in Coconut source)


    @classmethod  #116 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    def __pure__(cls, x: T.Any) -> T.Any:  #117 (line in Coconut source)
        return _coconut_tail_call_of(First)(Just(x))  #117 (line in Coconut source)


    @_coconut_tco  #119 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #119 (line in Coconut source)
        _coconut_case_match_to_0 = self.getFirst  #119 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #120 (line in Coconut source)
        if TYPE_CHECKING:  #120 (line in Coconut source)
            _coconut_match_temp_0 = False  # type: _coconut.bool  #120 (line in Coconut source)
            x = _coconut_sentinel  #120 (line in Coconut source)
        _coconut_match_temp_1 = Just  #120 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_1)):  #120 (line in Coconut source)
            _coconut_match_temp_2 = _coconut.getattr(_coconut_match_temp_1, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_1)  #120 (line in Coconut source)
            _coconut_case_match_check_0 = True  #120 (line in Coconut source)
        if _coconut_case_match_check_0:  #120 (line in Coconut source)
            _coconut_case_match_check_0 = False  #120 (line in Coconut source)
            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #120 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #120 (line in Coconut source)
                if _coconut_match_temp_2:  #120 (line in Coconut source)
                    if TYPE_CHECKING:  #120 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_case_match_to_0  #120 (line in Coconut source)
                    else:  #120 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #120 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_3) >= 1:  #120 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #120 (line in Coconut source)
                        _coconut_match_temp_4 = (_coconut.len(_coconut_match_temp_3) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_3) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_3[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_3) == 1  #120 (line in Coconut source)
                        if _coconut_match_temp_4:  #120 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #120 (line in Coconut source)
                if _coconut_case_match_check_0:  #120 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #120 (line in Coconut source)
                        x = _coconut_match_set_name_x  #120 (line in Coconut source)

            if not _coconut_case_match_check_0:  #120 (line in Coconut source)
                if not _coconut_match_temp_2:  #120 (line in Coconut source)
                    if TYPE_CHECKING:  #120 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_0, Just)  #120 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_self_match(Just, _coconut_case_match_to_0)  #120 (line in Coconut source)
                    else:  #120 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_self_match(Just, _coconut_case_match_to_0)  #120 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #120 (line in Coconut source)
                if _coconut_case_match_check_0:  #120 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #120 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #120 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #120 (line in Coconut source)
                        if _coconut_match_temp_0:  #120 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_case_match_to_0  #120 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #120 (line in Coconut source)
                        if _coconut_case_match_check_0:  #120 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #120 (line in Coconut source)
                                x = _coconut_match_set_name_x  #120 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #120 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #120 (line in Coconut source)
                        if not _coconut_match_temp_0:  #120 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #120 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_5) is not _coconut.tuple:  #120 (line in Coconut source)
                                raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #120 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_5) < 1:  #120 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_5),))  #120 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_5[0], _coconut_sentinel)  #120 (line in Coconut source)
                            if _coconut_match_temp_6 is not _coconut_sentinel:  #120 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_6  #120 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #120 (line in Coconut source)
                        if _coconut_case_match_check_0:  #120 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #120 (line in Coconut source)
                                x = _coconut_match_set_name_x  #120 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #120 (line in Coconut source)
            return _coconut_tail_call_of((asTypeOf))(func(x), self)  #120 (line in Coconut source)
        return self  #121 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #123 (line in Coconut source)
        return tuple(self.getFirst)  #123 (line in Coconut source)



_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #126 (line in Coconut source)
if TYPE_CHECKING:  #126 (line in Coconut source)
    class _coconut_data_fields_Last(_coconut.typing.Tuple['Maybe[_coconut_typevar_A_5]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_5]):  #126 (line in Coconut source)
        __match_args__ = ('getLast',)  #126 (line in Coconut source)
        def __new__(cls, getLast: 'Maybe[_coconut_typevar_A_5]'):  #126 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #126 (line in Coconut source)
        @_coconut.property  #126 (line in Coconut source)
        def getLast(self) -> 'Maybe[_coconut_typevar_A_5]':  #126 (line in Coconut source)
            raise _coconut.NotImplementedError()  #126 (line in Coconut source)
else:  #126 (line in Coconut source)
    class _coconut_data_fields_Last(_coconut.typing.NamedTuple("Last", [("getLast", 'Maybe[_coconut_typevar_A_5]')]), _coconut.typing.Generic[_coconut_typevar_A_5]):  #126 (line in Coconut source)
        __slots__ = ()  #126 (line in Coconut source)
class Last(_coconut_data_fields_Last[_coconut_typevar_A_5], Newtype, _coconut.typing.Generic[_coconut_typevar_A_5]):  #126 (line in Coconut source)
    """
    newtype Last a = Last {getLast :: Maybe a}
    -- the rightmost Just
    """  #130 (line in Coconut source)

    __slots__ = ()  #126 (line in Coconut source)
    _coconut_is_data = True  #126 (line in Coconut source)
    __match_args__ = ('getLast',)  #126 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #126 (line in Coconut source)
    def __eq__(self, other):  #126 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #126 (line in Coconut source)
    def __hash__(self):  #126 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #126 (line in Coconut source)
    if not TYPE_CHECKING:  #126 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #126 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #126 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #126 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #126 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getLast,) = _coconut.data_field_getters(1)  #126 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #126 (line in Coconut source)

    def __mappend__(self, other: Last[_coconut_typevar_A_5]) -> Last[_coconut_typevar_A_5]:  #132 (line in Coconut source)
        return other if (isinstance)(other.getLast, Just) else self  #133 (line in Coconut source)


    @staticmethod  #135 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    def __mempty__() -> Last[T.Any]:  #136 (line in Coconut source)
        return _coconut_tail_call_of(Last)(nothing)  #136 (line in Coconut source)


    @_coconut_tco  #138 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #138 (line in Coconut source)
        return _coconut_tail_call_of(Last)(self.getLast.__fmap__(func))  #138 (line in Coconut source)


    @classmethod  #140 (line in Coconut source)
    @_coconut_tco  #141 (line in Coconut source)
    def __pure__(cls, x: T.Any) -> T.Any:  #141 (line in Coconut source)
        return _coconut_tail_call_of(Last)(Just(x))  #141 (line in Coconut source)


    @_coconut_tco  #143 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #143 (line in Coconut source)
        _coconut_case_match_to_1 = self.getLast  #143 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #144 (line in Coconut source)
        if TYPE_CHECKING:  #144 (line in Coconut source)
            _coconut_match_temp_7 = False  # type: _coconut.bool  #144 (line in Coconut source)
            x = _coconut_sentinel  #144 (line in Coconut source)
        _coconut_match_temp_8 = Just  #144 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, _coconut_match_temp_8)):  #144 (line in Coconut source)
            _coconut_match_temp_9 = _coconut.getattr(_coconut_match_temp_8, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_8)  #144 (line in Coconut source)
            _coconut_case_match_check_1 = True  #144 (line in Coconut source)
        if _coconut_case_match_check_1:  #144 (line in Coconut source)
            _coconut_case_match_check_1 = False  #144 (line in Coconut source)
            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #144 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #144 (line in Coconut source)
                if _coconut_match_temp_9:  #144 (line in Coconut source)
                    if TYPE_CHECKING:  #144 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_case_match_to_1  #144 (line in Coconut source)
                    else:  #144 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #144 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_10) >= 1:  #144 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10[0]  #144 (line in Coconut source)
                        _coconut_match_temp_11 = (_coconut.len(_coconut_match_temp_10) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_10) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_10[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_10) == 1  #144 (line in Coconut source)
                        if _coconut_match_temp_11:  #144 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #144 (line in Coconut source)
                if _coconut_case_match_check_1:  #144 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #144 (line in Coconut source)
                        x = _coconut_match_set_name_x  #144 (line in Coconut source)

            if not _coconut_case_match_check_1:  #144 (line in Coconut source)
                if not _coconut_match_temp_9:  #144 (line in Coconut source)
                    if TYPE_CHECKING:  #144 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_1, Just)  #144 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_self_match(Just, _coconut_case_match_to_1)  #144 (line in Coconut source)
                    else:  #144 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_self_match(Just, _coconut_case_match_to_1)  #144 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #144 (line in Coconut source)
                if _coconut_case_match_check_1:  #144 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #144 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #144 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #144 (line in Coconut source)
                        if _coconut_match_temp_7:  #144 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_case_match_to_1  #144 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #144 (line in Coconut source)
                        if _coconut_case_match_check_1:  #144 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #144 (line in Coconut source)
                                x = _coconut_match_set_name_x  #144 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #144 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #144 (line in Coconut source)
                        if not _coconut_match_temp_7:  #144 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #144 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_12) is not _coconut.tuple:  #144 (line in Coconut source)
                                raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #144 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_12) < 1:  #144 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_12),))  #144 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_12[0], _coconut_sentinel)  #144 (line in Coconut source)
                            if _coconut_match_temp_13 is not _coconut_sentinel:  #144 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_13  #144 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #144 (line in Coconut source)
                        if _coconut_case_match_check_1:  #144 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #144 (line in Coconut source)
                                x = _coconut_match_set_name_x  #144 (line in Coconut source)




        if _coconut_case_match_check_1 is True:  #144 (line in Coconut source)
            return _coconut_tail_call_of((asTypeOf))(func(x), self)  #144 (line in Coconut source)
        return self  #145 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #147 (line in Coconut source)
        return tuple(self.getLast)  #147 (line in Coconut source)


# Function and wrapper monoids:



_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #153 (line in Coconut source)
if TYPE_CHECKING:  #153 (line in Coconut source)
    class _coconut_data_fields_Endo(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_A_6]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_6]):  #153 (line in Coconut source)
        __match_args__ = ('appEndo',)  #153 (line in Coconut source)
        def __new__(cls, appEndo: '_coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_A_6]'):  #153 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #153 (line in Coconut source)
        @_coconut.property  #153 (line in Coconut source)
        def appEndo(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_A_6]':  #153 (line in Coconut source)
            raise _coconut.NotImplementedError()  #153 (line in Coconut source)
else:  #153 (line in Coconut source)
    class _coconut_data_fields_Endo(_coconut.typing.NamedTuple("Endo", [("appEndo", '_coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_A_6]')]), _coconut.typing.Generic[_coconut_typevar_A_6]):  #153 (line in Coconut source)
        __slots__ = ()  #153 (line in Coconut source)
class Endo(_coconut_data_fields_Endo[_coconut_typevar_A_6], Newtype, _coconut.typing.Generic[_coconut_typevar_A_6]):  #153 (line in Coconut source)
    """
    newtype Endo a = Endo {appEndo :: a -> a}
    -- the Monoid of endomorphisms under composition
    """  #157 (line in Coconut source)
    __slots__ = ()  #153 (line in Coconut source)
    _coconut_is_data = True  #153 (line in Coconut source)
    __match_args__ = ('appEndo',)  #153 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #153 (line in Coconut source)
    def __eq__(self, other):  #153 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #153 (line in Coconut source)
    def __hash__(self):  #153 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #153 (line in Coconut source)
    if not TYPE_CHECKING:  #153 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #153 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #153 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #153 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #153 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (appEndo,) = _coconut.data_field_getters(1)  #153 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #153 (line in Coconut source)

    @_coconut_tco  #158 (line in Coconut source)
    def __mappend__(self, other: Endo[_coconut_typevar_A_6]) -> Endo[_coconut_typevar_A_6]:  #158 (line in Coconut source)
        return _coconut_tail_call_of(Endo)(_coconut_forward_compose(other.appEndo, self.appEndo))  #158 (line in Coconut source)


    @staticmethod  #160 (line in Coconut source)
    @_coconut_tco  #161 (line in Coconut source)
    def __mempty__() -> Endo[T.Any]:  #161 (line in Coconut source)
        return _coconut_tail_call_of(Endo)(lambda x: x)  #161 (line in Coconut source)


    @_coconut_tco  #163 (line in Coconut source)
    def __call__(self, x: _coconut_typevar_A_6) -> _coconut_typevar_A_6:  #163 (line in Coconut source)
        return _coconut_tail_call_of(self.appEndo)(x)  #163 (line in Coconut source)



_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #166 (line in Coconut source)
if TYPE_CHECKING:  #166 (line in Coconut source)
    class _coconut_data_fields_Dual(_coconut.typing.Tuple['_coconut_typevar_A_7'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_7]):  #166 (line in Coconut source)
        __match_args__ = ('getDual',)  #166 (line in Coconut source)
        def __new__(cls, getDual: '_coconut_typevar_A_7'):  #166 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #166 (line in Coconut source)
        @_coconut.property  #166 (line in Coconut source)
        def getDual(self) -> '_coconut_typevar_A_7':  #166 (line in Coconut source)
            raise _coconut.NotImplementedError()  #166 (line in Coconut source)
else:  #166 (line in Coconut source)
    class _coconut_data_fields_Dual(_coconut.typing.NamedTuple("Dual", [("getDual", '_coconut_typevar_A_7')]), _coconut.typing.Generic[_coconut_typevar_A_7]):  #166 (line in Coconut source)
        __slots__ = ()  #166 (line in Coconut source)
class Dual(_coconut_data_fields_Dual[_coconut_typevar_A_7], Newtype, _coconut.typing.Generic[_coconut_typevar_A_7]):  #166 (line in Coconut source)
    """
    newtype Dual a = Dual {getDual :: a}
    -- the dual Monoid, with mappend's arguments flipped
    """  #170 (line in Coconut source)
    __slots__ = ()  #166 (line in Coconut source)
    _coconut_is_data = True  #166 (line in Coconut source)
    __match_args__ = ('getDual',)  #166 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #166 (line in Coconut source)
    def __eq__(self, other):  #166 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #166 (line in Coconut source)
    def __hash__(self):  #166 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #166 (line in Coconut source)
    if not TYPE_CHECKING:  #166 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #166 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #166 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #166 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #166 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getDual,) = _coconut.data_field_getters(1)  #166 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #166 (line in Coconut source)

    @_coconut_tco  #171 (line in Coconut source)
    def __mappend__(self, other: Dual[_coconut_typevar_A_7]) -> Dual[_coconut_typevar_A_7]:  #171 (line in Coconut source)
        return _coconut_tail_call_of(Dual)(mappend(other.getDual, self.getDual))  #171 (line in Coconut source)


    @staticmethod  #173 (line in Coconut source)
    @_coconut_tco  #174 (line in Coconut source)
    def __mempty__() -> Dual[T.Any]:  #174 (line in Coconut source)
        return _coconut_tail_call_of(Dual)(mempty)  #174 (line in Coconut source)



class Ap(_coconut.typing.NamedTuple("Ap", [("getAp", 'T.Any')]), Newtype):  #177 (line in Coconut source)
    """
    newtype Ap f a = Ap {getAp :: f a}
    -- the Monoid lifted through an Applicative: Ap(x) <> Ap(y) ==
    --  Ap(liftA2(mappend, x, y))
    """  #182 (line in Coconut source)

    __slots__ = ()  #177 (line in Coconut source)
    _coconut_is_data = True  #177 (line in Coconut source)
    __match_args__ = ('getAp',)  #177 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #177 (line in Coconut source)
    def __eq__(self, other):  #177 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #177 (line in Coconut source)
    def __hash__(self):  #177 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #177 (line in Coconut source)
    if not TYPE_CHECKING:  #177 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #177 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #177 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #177 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #177 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getAp,) = _coconut.data_field_getters(1)  #177 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #177 (line in Coconut source)

    @_coconut_tco  #184 (line in Coconut source)
    def __mappend__(self, other: Ap) -> Ap:  #184 (line in Coconut source)
        from prelude.base.classes import liftA2  #185 (line in Coconut source)
        return _coconut_tail_call_of(Ap)(liftA2(mappend, self.getAp, other.getAp))  #186 (line in Coconut source)


    @staticmethod  #188 (line in Coconut source)
    @_coconut_tco  #189 (line in Coconut source)
    def __mempty__() -> Ap:  #189 (line in Coconut source)
        return _coconut_tail_call_of(Ap)(pure(mempty))  #189 (line in Coconut source)



class Alt(_coconut.typing.NamedTuple("Alt", [("getAlt", 'T.Any')]), Newtype):  #192 (line in Coconut source)
    """
    newtype Alt f a = Alt {getAlt :: f a}
    -- the Monoid under (<|>)
    """  #196 (line in Coconut source)

    __slots__ = ()  #192 (line in Coconut source)
    _coconut_is_data = True  #192 (line in Coconut source)
    __match_args__ = ('getAlt',)  #192 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #192 (line in Coconut source)
    def __eq__(self, other):  #192 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #192 (line in Coconut source)
    def __hash__(self):  #192 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #192 (line in Coconut source)
    if not TYPE_CHECKING:  #192 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #192 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #192 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #192 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #192 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getAlt,) = _coconut.data_field_getters(1)  #192 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #192 (line in Coconut source)

    @_coconut_tco  #198 (line in Coconut source)
    def __mappend__(self, other: Alt) -> Alt:  #198 (line in Coconut source)
        from prelude.base.classes import alt  #199 (line in Coconut source)
        return _coconut_tail_call_of(Alt)(alt(self.getAlt, other.getAlt))  #200 (line in Coconut source)


    @staticmethod  #202 (line in Coconut source)
    @_coconut_tco  #203 (line in Coconut source)
    def __mempty__() -> Alt:  #203 (line in Coconut source)
        from prelude.base.classes import empty  #204 (line in Coconut source)
        return _coconut_tail_call_of(Alt)(empty)  #205 (line in Coconut source)



deriving("Read")(Sum, Product, Min, Max, Any, All, First, Last, Dual)  #208 (line in Coconut source)


# Accessor functions (for use in pipelines, e.g. xs |> foldMap$(Sum) |> getSum):

getSum = ((lambda _coconut_obj: _coconut_obj.getSum) if TYPE_CHECKING else _coconut.operator.attrgetter("getSum"))  #213 (line in Coconut source)
getProduct = ((lambda _coconut_obj: _coconut_obj.getProduct) if TYPE_CHECKING else _coconut.operator.attrgetter("getProduct"))  #214 (line in Coconut source)
getMin = ((lambda _coconut_obj: _coconut_obj.getMin) if TYPE_CHECKING else _coconut.operator.attrgetter("getMin"))  #215 (line in Coconut source)
getMax = ((lambda _coconut_obj: _coconut_obj.getMax) if TYPE_CHECKING else _coconut.operator.attrgetter("getMax"))  #216 (line in Coconut source)
getAny = ((lambda _coconut_obj: _coconut_obj.getAny) if TYPE_CHECKING else _coconut.operator.attrgetter("getAny"))  #217 (line in Coconut source)
getAll = ((lambda _coconut_obj: _coconut_obj.getAll) if TYPE_CHECKING else _coconut.operator.attrgetter("getAll"))  #218 (line in Coconut source)
getFirst = ((lambda _coconut_obj: _coconut_obj.getFirst) if TYPE_CHECKING else _coconut.operator.attrgetter("getFirst"))  #219 (line in Coconut source)
getLast = ((lambda _coconut_obj: _coconut_obj.getLast) if TYPE_CHECKING else _coconut.operator.attrgetter("getLast"))  #220 (line in Coconut source)
appEndo = ((lambda _coconut_obj: _coconut_obj.appEndo) if TYPE_CHECKING else _coconut.operator.attrgetter("appEndo"))  #221 (line in Coconut source)
getDual = ((lambda _coconut_obj: _coconut_obj.getDual) if TYPE_CHECKING else _coconut.operator.attrgetter("getDual"))  #222 (line in Coconut source)
getAp = ((lambda _coconut_obj: _coconut_obj.getAp) if TYPE_CHECKING else _coconut.operator.attrgetter("getAp"))  #223 (line in Coconut source)
getAlt = ((lambda _coconut_obj: _coconut_obj.getAlt) if TYPE_CHECKING else _coconut.operator.attrgetter("getAlt"))  #224 (line in Coconut source)


__all__ = ["mempty", "mappend", "mconcat", "Newtype", "Sum", "Product", "Min", "Max", "Any", "All", "First", "Last", "Endo", "Dual", "Ap", "Alt", "getSum", "getProduct", "getMin", "getMax", "getAny", "getAll", "getFirst", "getLast", "appEndo", "getDual", "getAp", "getAlt"]  #227 (line in Coconut source)
