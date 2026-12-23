#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x914c7fa4

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Data/Monoid/__init__.coco by the Coconut compiler; edit that file rather than this one.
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
from prelude.base.classes import fmap  #19 (line in Coconut source)
from prelude.base.classes import ap  #19 (line in Coconut source)
from prelude.base.classes import liftA2  #19 (line in Coconut source)
from prelude.base.classes import bind  #19 (line in Coconut source)
from prelude.base.classes import alt  #19 (line in Coconut source)
from prelude.base.classes import empty  #19 (line in Coconut source)
from prelude.base.arithmetic import LiftedNum  #20 (line in Coconut source)
from prelude.base.types import Maybe  #21 (line in Coconut source)
from prelude.base.types import Just  #21 (line in Coconut source)
from prelude.base.types import nothing  #21 (line in Coconut source)
from prelude.base.enum import minBound  #22 (line in Coconut source)
from prelude.base.enum import maxBound  #22 (line in Coconut source)
from prelude.util import deriving  #23 (line in Coconut source)
from prelude.base.newtype import Wrapper  #24 (line in Coconut source)
from prelude.base.newtype import Newtype  # NOQA (re-exported)  #25 (line in Coconut source)


# Numeric monoids:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #31 (line in Coconut source)
if TYPE_CHECKING:  #31 (line in Coconut source)
    class _coconut_data_fields_Sum(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
        __match_args__ = ('getSum',)  #31 (line in Coconut source)
        def __new__(cls, getSum: '_coconut_typevar_A_0'):  #31 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def getSum(self) -> '_coconut_typevar_A_0':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    class _coconut_data_fields_Sum(_coconut.typing.NamedTuple("Sum", [("getSum", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
        __slots__ = ()  #31 (line in Coconut source)
class Sum(_coconut_data_fields_Sum[_coconut_typevar_A_0], Newtype, _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
    """
    newtype Sum a = Sum {getSum :: a}
    -- the Monoid under addition
    """  #35 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('getSum',)  #31 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #31 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #31 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        getSum: _coconut_typevar_A_0  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getSum,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)

    def __mappend__(self, other: Sum[_coconut_typevar_A_0]) -> Sum[_coconut_typevar_A_0]:  # type: ignore  #36 (line in Coconut source)
        return Sum(self.getSum + other.getSum)  # type: ignore  #36 (line in Coconut source)


    @staticmethod  #38 (line in Coconut source)
    def __mempty__() -> Sum[T.Any]:  #39 (line in Coconut source)
        return Sum(0)  #39 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getSum',))  #39 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #42 (line in Coconut source)
if TYPE_CHECKING:  #42 (line in Coconut source)
    class _coconut_data_fields_Product(_coconut.typing.Tuple['_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #42 (line in Coconut source)
        __match_args__ = ('getProduct',)  #42 (line in Coconut source)
        def __new__(cls, getProduct: '_coconut_typevar_A_1'):  #42 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #42 (line in Coconut source)
        @_coconut.property  #42 (line in Coconut source)
        def getProduct(self) -> '_coconut_typevar_A_1':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    class _coconut_data_fields_Product(_coconut.typing.NamedTuple("Product", [("getProduct", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #42 (line in Coconut source)
        __slots__ = ()  #42 (line in Coconut source)
class Product(_coconut_data_fields_Product[_coconut_typevar_A_1], Newtype, _coconut.typing.Generic[_coconut_typevar_A_1]):  #42 (line in Coconut source)
    """
    newtype Product a = Product {getProduct :: a}
    -- the Monoid under multiplication
    """  #46 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('getProduct',)  #42 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #42 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #42 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        getProduct: _coconut_typevar_A_1  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getProduct,) = _coconut.data_field_getters(1)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)

    def __mappend__(self, other: Product[_coconut_typevar_A_1]) -> Product[_coconut_typevar_A_1]:  # type: ignore  #47 (line in Coconut source)
        return Product(self.getProduct * other.getProduct)  # type: ignore  #47 (line in Coconut source)


    @staticmethod  #49 (line in Coconut source)
    def __mempty__() -> Product[T.Any]:  #50 (line in Coconut source)
        return Product(1)  #50 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getProduct',))  #50 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #53 (line in Coconut source)
if TYPE_CHECKING:  #53 (line in Coconut source)
    class _coconut_data_fields_Min(_coconut.typing.Tuple['_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #53 (line in Coconut source)
        __match_args__ = ('getMin',)  #53 (line in Coconut source)
        def __new__(cls, getMin: '_coconut_typevar_A_2'):  #53 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #53 (line in Coconut source)
        @_coconut.property  #53 (line in Coconut source)
        def getMin(self) -> '_coconut_typevar_A_2':  #53 (line in Coconut source)
            raise _coconut.NotImplementedError()  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    class _coconut_data_fields_Min(_coconut.typing.NamedTuple("Min", [("getMin", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #53 (line in Coconut source)
        __slots__ = ()  #53 (line in Coconut source)
class Min(_coconut_data_fields_Min[_coconut_typevar_A_2], Newtype, _coconut.typing.Generic[_coconut_typevar_A_2]):  #53 (line in Coconut source)
    """
    newtype Min a = Min {getMin :: a}
    -- the Semigroup under min (and Monoid, for Bounded types)
    """  #57 (line in Coconut source)

    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('getMin',)  #53 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #53 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #53 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        getMin: _coconut_typevar_A_2  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getMin,) = _coconut.data_field_getters(1)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)

    def __mappend__(self, other: Min[_coconut_typevar_A_2]) -> Min[_coconut_typevar_A_2]:  #59 (line in Coconut source)
        return self if self.getMin <= other.getMin else other  # type: ignore  #60 (line in Coconut source)


    def __mempty__(self) -> Min[_coconut_typevar_A_2]:  #62 (line in Coconut source)
        return Min(maxBound(self.getMin))  #62 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getMin',))  #62 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #65 (line in Coconut source)
if TYPE_CHECKING:  #65 (line in Coconut source)
    class _coconut_data_fields_Max(_coconut.typing.Tuple['_coconut_typevar_A_3'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #65 (line in Coconut source)
        __match_args__ = ('getMax',)  #65 (line in Coconut source)
        def __new__(cls, getMax: '_coconut_typevar_A_3'):  #65 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #65 (line in Coconut source)
        @_coconut.property  #65 (line in Coconut source)
        def getMax(self) -> '_coconut_typevar_A_3':  #65 (line in Coconut source)
            raise _coconut.NotImplementedError()  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    class _coconut_data_fields_Max(_coconut.typing.NamedTuple("Max", [("getMax", '_coconut_typevar_A_3')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #65 (line in Coconut source)
        __slots__ = ()  #65 (line in Coconut source)
class Max(_coconut_data_fields_Max[_coconut_typevar_A_3], Newtype, _coconut.typing.Generic[_coconut_typevar_A_3]):  #65 (line in Coconut source)
    """
    newtype Max a = Max {getMax :: a}
    -- the Semigroup under max (and Monoid, for Bounded types)
    """  #69 (line in Coconut source)

    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('getMax',)  #65 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #65 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #65 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        getMax: _coconut_typevar_A_3  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getMax,) = _coconut.data_field_getters(1)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)

    def __mappend__(self, other: Max[_coconut_typevar_A_3]) -> Max[_coconut_typevar_A_3]:  #71 (line in Coconut source)
        return self if self.getMax >= other.getMax else other  # type: ignore  #72 (line in Coconut source)


    def __mempty__(self) -> Max[_coconut_typevar_A_3]:  #74 (line in Coconut source)
        return Max(minBound(self.getMax))  #74 (line in Coconut source)


# Boolean monoids:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getMax',))  #74 (line in Coconut source)

class Any(_coconut.typing.NamedTuple("Any", [("getAny", 'bool')]), Newtype):  #80 (line in Coconut source)
    """
    newtype Any = Any {getAny :: Bool}
    -- the Monoid under (||)
    """  #84 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('getAny',)  #80 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #80 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #80 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        getAny: bool  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getAny,) = _coconut.data_field_getters(1)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)

    def __mappend__(self, other: Any) -> Any:  #85 (line in Coconut source)
        return Any(self.getAny or other.getAny)  #85 (line in Coconut source)


    @staticmethod  #87 (line in Coconut source)
    def __mempty__() -> Any:  #88 (line in Coconut source)
        return Any(False)  #88 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getAny',))  #88 (line in Coconut source)

class All(_coconut.typing.NamedTuple("All", [("getAll", 'bool')]), Newtype):  #91 (line in Coconut source)
    """
    newtype All = All {getAll :: Bool}
    -- the Monoid under (&&)
    """  #95 (line in Coconut source)
    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('getAll',)  #91 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #91 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #91 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        getAll: bool  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getAll,) = _coconut.data_field_getters(1)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)

    def __mappend__(self, other: All) -> All:  #96 (line in Coconut source)
        return All(self.getAll and other.getAll)  #96 (line in Coconut source)


    @staticmethod  #98 (line in Coconut source)
    def __mempty__() -> All:  #99 (line in Coconut source)
        return All(True)  #99 (line in Coconut source)


# Maybe monoids:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getAll',))  #99 (line in Coconut source)

_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #105 (line in Coconut source)
if TYPE_CHECKING:  #105 (line in Coconut source)
    class _coconut_data_fields_First(_coconut.typing.Tuple['Maybe[_coconut_typevar_A_4]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_4]):  #105 (line in Coconut source)
        __match_args__ = ('getFirst',)  #105 (line in Coconut source)
        def __new__(cls, getFirst: 'Maybe[_coconut_typevar_A_4]'):  #105 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #105 (line in Coconut source)
        @_coconut.property  #105 (line in Coconut source)
        def getFirst(self) -> 'Maybe[_coconut_typevar_A_4]':  #105 (line in Coconut source)
            raise _coconut.NotImplementedError()  #105 (line in Coconut source)
else:  #105 (line in Coconut source)
    class _coconut_data_fields_First(_coconut.typing.NamedTuple("First", [("getFirst", 'Maybe[_coconut_typevar_A_4]')]), _coconut.typing.Generic[_coconut_typevar_A_4]):  #105 (line in Coconut source)
        __slots__ = ()  #105 (line in Coconut source)
class First(_coconut_data_fields_First[_coconut_typevar_A_4], Newtype, _coconut.typing.Generic[_coconut_typevar_A_4]):  #105 (line in Coconut source)
    """
    newtype First a = First {getFirst :: Maybe a}
    -- the leftmost Just
    """  #109 (line in Coconut source)

    __slots__ = ()  #105 (line in Coconut source)
    _coconut_is_data = True  #105 (line in Coconut source)
    __match_args__ = ('getFirst',)  #105 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #105 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #105 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #105 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #105 (line in Coconut source)
    def __eq__(self, other):  #105 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #105 (line in Coconut source)
    def __hash__(self):  #105 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #105 (line in Coconut source)
    if not TYPE_CHECKING:  #105 (line in Coconut source)
        getFirst: Maybe[_coconut_typevar_A_4]  #105 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #105 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #105 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #105 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #105 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #105 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getFirst,) = _coconut.data_field_getters(1)  #105 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #105 (line in Coconut source)

    def __mappend__(self, other: First[_coconut_typevar_A_4]) -> First[_coconut_typevar_A_4]:  #111 (line in Coconut source)
        return self if (isinstance)(self.getFirst, Just) else other  #112 (line in Coconut source)


    @staticmethod  #114 (line in Coconut source)
    def __mempty__() -> First[T.Any]:  #115 (line in Coconut source)
        return First(nothing)  #115 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #117 (line in Coconut source)
        return First(self.getFirst.__fmap__(func))  #117 (line in Coconut source)


    @classmethod  #119 (line in Coconut source)
    def __pure__(cls, x: T.Any) -> T.Any:  #120 (line in Coconut source)
        return First(Just(x))  #120 (line in Coconut source)


    @_coconut_tco  #122 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #122 (line in Coconut source)
        _coconut_case_match_to_0 = self.getFirst  #122 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #123 (line in Coconut source)
        if TYPE_CHECKING:  #123 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #123 (line in Coconut source)
            x = _coconut_sentinel  #123 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #123 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #123 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #123 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[0]  #123 (line in Coconut source)
                _coconut_case_match_check_0 = True  #123 (line in Coconut source)
        if _coconut_case_match_check_0:  #123 (line in Coconut source)
            x = _coconut_match_set_name_x  #123 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #123 (line in Coconut source)
            return _coconut_tail_call_of((asTypeOf))(func(x), self)  #123 (line in Coconut source)
        return self  #124 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #126 (line in Coconut source)
        return list(self.getFirst)  #126 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getFirst',))  #126 (line in Coconut source)

_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #129 (line in Coconut source)
if TYPE_CHECKING:  #129 (line in Coconut source)
    class _coconut_data_fields_Last(_coconut.typing.Tuple['Maybe[_coconut_typevar_A_5]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_5]):  #129 (line in Coconut source)
        __match_args__ = ('getLast',)  #129 (line in Coconut source)
        def __new__(cls, getLast: 'Maybe[_coconut_typevar_A_5]'):  #129 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #129 (line in Coconut source)
        @_coconut.property  #129 (line in Coconut source)
        def getLast(self) -> 'Maybe[_coconut_typevar_A_5]':  #129 (line in Coconut source)
            raise _coconut.NotImplementedError()  #129 (line in Coconut source)
else:  #129 (line in Coconut source)
    class _coconut_data_fields_Last(_coconut.typing.NamedTuple("Last", [("getLast", 'Maybe[_coconut_typevar_A_5]')]), _coconut.typing.Generic[_coconut_typevar_A_5]):  #129 (line in Coconut source)
        __slots__ = ()  #129 (line in Coconut source)
class Last(_coconut_data_fields_Last[_coconut_typevar_A_5], Newtype, _coconut.typing.Generic[_coconut_typevar_A_5]):  #129 (line in Coconut source)
    """
    newtype Last a = Last {getLast :: Maybe a}
    -- the rightmost Just
    """  #133 (line in Coconut source)

    __slots__ = ()  #129 (line in Coconut source)
    _coconut_is_data = True  #129 (line in Coconut source)
    __match_args__ = ('getLast',)  #129 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #129 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #129 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #129 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #129 (line in Coconut source)
    def __eq__(self, other):  #129 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #129 (line in Coconut source)
    def __hash__(self):  #129 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #129 (line in Coconut source)
    if not TYPE_CHECKING:  #129 (line in Coconut source)
        getLast: Maybe[_coconut_typevar_A_5]  #129 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #129 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #129 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #129 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #129 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #129 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getLast,) = _coconut.data_field_getters(1)  #129 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #129 (line in Coconut source)

    def __mappend__(self, other: Last[_coconut_typevar_A_5]) -> Last[_coconut_typevar_A_5]:  #135 (line in Coconut source)
        return other if (isinstance)(other.getLast, Just) else self  #136 (line in Coconut source)


    @staticmethod  #138 (line in Coconut source)
    def __mempty__() -> Last[T.Any]:  #139 (line in Coconut source)
        return Last(nothing)  #139 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #141 (line in Coconut source)
        return Last(self.getLast.__fmap__(func))  #141 (line in Coconut source)


    @classmethod  #143 (line in Coconut source)
    def __pure__(cls, x: T.Any) -> T.Any:  #144 (line in Coconut source)
        return Last(Just(x))  #144 (line in Coconut source)


    @_coconut_tco  #146 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #146 (line in Coconut source)
        _coconut_case_match_to_1 = self.getLast  #146 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #147 (line in Coconut source)
        if TYPE_CHECKING:  #147 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #147 (line in Coconut source)
            x = _coconut_sentinel  #147 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just):  #147 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #147 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #147 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1[0]  #147 (line in Coconut source)
                _coconut_case_match_check_1 = True  #147 (line in Coconut source)
        if _coconut_case_match_check_1:  #147 (line in Coconut source)
            x = _coconut_match_set_name_x  #147 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #147 (line in Coconut source)
            return _coconut_tail_call_of((asTypeOf))(func(x), self)  #147 (line in Coconut source)
        return self  #148 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #150 (line in Coconut source)
        return list(self.getLast)  #150 (line in Coconut source)


# Function and wrapper monoids:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getLast',))  #150 (line in Coconut source)

_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #156 (line in Coconut source)
if TYPE_CHECKING:  #156 (line in Coconut source)
    class _coconut_data_fields_Endo(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_A_6]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_6]):  #156 (line in Coconut source)
        __match_args__ = ('appEndo',)  #156 (line in Coconut source)
        def __new__(cls, appEndo: '_coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_A_6]'):  #156 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #156 (line in Coconut source)
        @_coconut.property  #156 (line in Coconut source)
        def appEndo(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_A_6]':  #156 (line in Coconut source)
            raise _coconut.NotImplementedError()  #156 (line in Coconut source)
else:  #156 (line in Coconut source)
    class _coconut_data_fields_Endo(_coconut.typing.NamedTuple("Endo", [("appEndo", '_coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_A_6]')]), _coconut.typing.Generic[_coconut_typevar_A_6]):  #156 (line in Coconut source)
        __slots__ = ()  #156 (line in Coconut source)
class Endo(_coconut_data_fields_Endo[_coconut_typevar_A_6], Newtype, _coconut.typing.Generic[_coconut_typevar_A_6]):  #156 (line in Coconut source)
    """
    newtype Endo a = Endo {appEndo :: a -> a}
    -- the Monoid of endomorphisms under composition
    """  #160 (line in Coconut source)
    __slots__ = ()  #156 (line in Coconut source)
    _coconut_is_data = True  #156 (line in Coconut source)
    __match_args__ = ('appEndo',)  #156 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #156 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #156 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #156 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #156 (line in Coconut source)
    def __eq__(self, other):  #156 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #156 (line in Coconut source)
    def __hash__(self):  #156 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #156 (line in Coconut source)
    if not TYPE_CHECKING:  #156 (line in Coconut source)
        appEndo: _coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_A_6]  #156 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #156 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #156 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #156 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #156 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #156 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (appEndo,) = _coconut.data_field_getters(1)  #156 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #156 (line in Coconut source)

    def __mappend__(self, other: Endo[_coconut_typevar_A_6]) -> Endo[_coconut_typevar_A_6]:  #161 (line in Coconut source)
        return Endo(_coconut_forward_compose(other.appEndo, self.appEndo))  #161 (line in Coconut source)


    @staticmethod  #163 (line in Coconut source)
    def __mempty__() -> Endo[T.Any]:  #164 (line in Coconut source)
        return Endo(lambda x: x)  #164 (line in Coconut source)


    @_coconut_tco  #166 (line in Coconut source)
    def __call__(self, x: _coconut_typevar_A_6) -> _coconut_typevar_A_6:  #166 (line in Coconut source)
        return _coconut_tail_call_of(self.appEndo)(x)  #166 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('appEndo',))  #166 (line in Coconut source)

_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #169 (line in Coconut source)
if TYPE_CHECKING:  #169 (line in Coconut source)
    class _coconut_data_fields_Dual(_coconut.typing.Tuple['_coconut_typevar_A_7'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_7]):  #169 (line in Coconut source)
        __match_args__ = ('getDual',)  #169 (line in Coconut source)
        def __new__(cls, getDual: '_coconut_typevar_A_7'):  #169 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #169 (line in Coconut source)
        @_coconut.property  #169 (line in Coconut source)
        def getDual(self) -> '_coconut_typevar_A_7':  #169 (line in Coconut source)
            raise _coconut.NotImplementedError()  #169 (line in Coconut source)
else:  #169 (line in Coconut source)
    class _coconut_data_fields_Dual(_coconut.typing.NamedTuple("Dual", [("getDual", '_coconut_typevar_A_7')]), _coconut.typing.Generic[_coconut_typevar_A_7]):  #169 (line in Coconut source)
        __slots__ = ()  #169 (line in Coconut source)
class Dual(_coconut_data_fields_Dual[_coconut_typevar_A_7], Newtype, _coconut.typing.Generic[_coconut_typevar_A_7]):  #169 (line in Coconut source)
    """
    newtype Dual a = Dual {getDual :: a}
    -- the dual Monoid, with mappend's arguments flipped
    """  #173 (line in Coconut source)
    __slots__ = ()  #169 (line in Coconut source)
    _coconut_is_data = True  #169 (line in Coconut source)
    __match_args__ = ('getDual',)  #169 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #169 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #169 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #169 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #169 (line in Coconut source)
    def __eq__(self, other):  #169 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #169 (line in Coconut source)
    def __hash__(self):  #169 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #169 (line in Coconut source)
    if not TYPE_CHECKING:  #169 (line in Coconut source)
        getDual: _coconut_typevar_A_7  #169 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #169 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #169 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #169 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #169 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #169 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getDual,) = _coconut.data_field_getters(1)  #169 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #169 (line in Coconut source)

    def __mappend__(self, other: Dual[_coconut_typevar_A_7]) -> Dual[_coconut_typevar_A_7]:  #174 (line in Coconut source)
        return Dual(mappend(other.getDual, self.getDual))  #174 (line in Coconut source)


    @staticmethod  #176 (line in Coconut source)
    def __mempty__() -> Dual[T.Any]:  #177 (line in Coconut source)
        return Dual(mempty)  #177 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getDual',))  #177 (line in Coconut source)

class _InFunctor(Wrapper):  #180 (line in Coconut source)
    """
    A newtype around a functor's value, f a, which is a Functor, Applicative,
    Monad, Alternative, Foldable, and Traversable in the same way as f.
    """  #184 (line in Coconut source)
    __slots__ = ()  #185 (line in Coconut source)

    @_coconut_tco  # type: ignore  #187 (line in Coconut source)
    def _of(self, x: T.Any) -> T.Any:  # type: ignore  #187 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(x)  # type: ignore  #187 (line in Coconut source)


    @_coconut_tco  #189 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #189 (line in Coconut source)
        return _coconut_tail_call_of(self._of)(fmap(func, self.unwrap()))  #189 (line in Coconut source)


    @classmethod  #191 (line in Coconut source)
    @_coconut_tco  # type: ignore  #192 (line in Coconut source)
    def __pure__(cls, x: T.Any) -> T.Any:  # type: ignore  #192 (line in Coconut source)
        return _coconut_tail_call_of(cls)(pure(x))  # type: ignore  #192 (line in Coconut source)


    @_coconut_tco  #194 (line in Coconut source)
    def __ap__(self, other: T.Any) -> T.Any:  #194 (line in Coconut source)
        return _coconut_tail_call_of(self._of)(ap(self.unwrap(), other.unwrap()))  #194 (line in Coconut source)


    @_coconut_tco  #196 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #196 (line in Coconut source)
        return _coconut_tail_call_of(self._of)((bind)(self.unwrap(), (lambda x: ((asTypeOf)(func(x), self)).unwrap())))  #197 (line in Coconut source)


    @_coconut_tco  #199 (line in Coconut source)
    def __alt__(self, other: T.Any) -> T.Any:  #199 (line in Coconut source)
        return _coconut_tail_call_of(self._of)(alt(self.unwrap(), other.unwrap()))  #199 (line in Coconut source)


    @classmethod  #201 (line in Coconut source)
    @_coconut_tco  # type: ignore  #202 (line in Coconut source)
    def __empty__(cls) -> T.Any:  # type: ignore  #202 (line in Coconut source)
        return _coconut_tail_call_of(cls)(empty)  # type: ignore  #202 (line in Coconut source)


    @_coconut_tco  #204 (line in Coconut source)
    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #204 (line in Coconut source)
        from prelude.base.foldable import toList  #205 (line in Coconut source)
        return _coconut_tail_call_of(toList)(self.unwrap())  #206 (line in Coconut source)


    @_coconut_tco  #208 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #208 (line in Coconut source)
        from prelude.base.foldable import traverse  #209 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(self._of, traverse(func, self.unwrap()))  #210 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #210 (line in Coconut source)

class Ap(_coconut.typing.NamedTuple("Ap", [("getAp", 'T.Any')]), _InFunctor, LiftedNum):  #213 (line in Coconut source)
    """
    newtype Ap f a = Ap {getAp :: f a}
    -- the Monoid lifted through an Applicative: Ap(x) <> Ap(y) ==
    --  Ap(liftA2(mappend, x, y)), and arithmetic lifted in the same way:
    --  Ap([10, 20]) + Ap([1, 2]) == Ap([11, 12, 21, 22])
    """  #219 (line in Coconut source)

    __slots__ = ()  #213 (line in Coconut source)
    _coconut_is_data = True  #213 (line in Coconut source)
    __match_args__ = ('getAp',)  #213 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #213 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #213 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #213 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #213 (line in Coconut source)
    def __eq__(self, other):  #213 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #213 (line in Coconut source)
    def __hash__(self):  #213 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #213 (line in Coconut source)
    if not TYPE_CHECKING:  #213 (line in Coconut source)
        getAp: T.Any  #213 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #213 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #213 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #213 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #213 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #213 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getAp,) = _coconut.data_field_getters(1)  #213 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #213 (line in Coconut source)

    def __mappend__(self, other: Ap) -> Ap:  #221 (line in Coconut source)
        return Ap(liftA2(mappend, self.getAp, other.getAp))  #221 (line in Coconut source)


    @staticmethod  #223 (line in Coconut source)
    def __mempty__() -> Ap:  #224 (line in Coconut source)
        return Ap(pure(mempty))  #224 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getAp',))  #224 (line in Coconut source)

class Alt(_coconut.typing.NamedTuple("Alt", [("getAlt", 'T.Any')]), _InFunctor):  #227 (line in Coconut source)
    """
    newtype Alt f a = Alt {getAlt :: f a}
    -- the Monoid under (<|>)
    """  #231 (line in Coconut source)

    __slots__ = ()  #227 (line in Coconut source)
    _coconut_is_data = True  #227 (line in Coconut source)
    __match_args__ = ('getAlt',)  #227 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #227 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #227 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #227 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #227 (line in Coconut source)
    def __eq__(self, other):  #227 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #227 (line in Coconut source)
    def __hash__(self):  #227 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #227 (line in Coconut source)
    if not TYPE_CHECKING:  #227 (line in Coconut source)
        getAlt: T.Any  #227 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #227 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #227 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #227 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #227 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #227 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getAlt,) = _coconut.data_field_getters(1)  #227 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #227 (line in Coconut source)

    def __mappend__(self, other: Alt) -> Alt:  #233 (line in Coconut source)
        return Alt(alt(self.getAlt, other.getAlt))  #233 (line in Coconut source)


    @staticmethod  #235 (line in Coconut source)
    def __mempty__() -> Alt:  #236 (line in Coconut source)
        return Alt(empty)  #236 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getAlt',))  #236 (line in Coconut source)

deriving("Read")(Sum, Product, Min, Max, Any, All, First, Last, Dual)  #239 (line in Coconut source)


# Accessor functions (for use in pipelines, e.g. xs |> foldMap$(Sum) |> getSum):

getSum = ((lambda _coconut_obj: _coconut_obj.getSum) if TYPE_CHECKING else _coconut.operator.attrgetter("getSum"))  #244 (line in Coconut source)
getProduct = ((lambda _coconut_obj: _coconut_obj.getProduct) if TYPE_CHECKING else _coconut.operator.attrgetter("getProduct"))  #245 (line in Coconut source)
getMin = ((lambda _coconut_obj: _coconut_obj.getMin) if TYPE_CHECKING else _coconut.operator.attrgetter("getMin"))  #246 (line in Coconut source)
getMax = ((lambda _coconut_obj: _coconut_obj.getMax) if TYPE_CHECKING else _coconut.operator.attrgetter("getMax"))  #247 (line in Coconut source)
getAny = ((lambda _coconut_obj: _coconut_obj.getAny) if TYPE_CHECKING else _coconut.operator.attrgetter("getAny"))  #248 (line in Coconut source)
getAll = ((lambda _coconut_obj: _coconut_obj.getAll) if TYPE_CHECKING else _coconut.operator.attrgetter("getAll"))  #249 (line in Coconut source)
getFirst = ((lambda _coconut_obj: _coconut_obj.getFirst) if TYPE_CHECKING else _coconut.operator.attrgetter("getFirst"))  #250 (line in Coconut source)
getLast = ((lambda _coconut_obj: _coconut_obj.getLast) if TYPE_CHECKING else _coconut.operator.attrgetter("getLast"))  #251 (line in Coconut source)
appEndo = ((lambda _coconut_obj: _coconut_obj.appEndo) if TYPE_CHECKING else _coconut.operator.attrgetter("appEndo"))  #252 (line in Coconut source)
getDual = ((lambda _coconut_obj: _coconut_obj.getDual) if TYPE_CHECKING else _coconut.operator.attrgetter("getDual"))  #253 (line in Coconut source)
getAp = ((lambda _coconut_obj: _coconut_obj.getAp) if TYPE_CHECKING else _coconut.operator.attrgetter("getAp"))  #254 (line in Coconut source)
getAlt = ((lambda _coconut_obj: _coconut_obj.getAlt) if TYPE_CHECKING else _coconut.operator.attrgetter("getAlt"))  #255 (line in Coconut source)


__all__ = [  #258 (line in Coconut source)
    "mempty",  #259 (line in Coconut source)
    "mappend",  #260 (line in Coconut source)
    "mconcat",  #261 (line in Coconut source)
    "Newtype",  #262 (line in Coconut source)
    "Sum",  #263 (line in Coconut source)
    "Product",  #264 (line in Coconut source)
    "Min",  #265 (line in Coconut source)
    "Max",  #266 (line in Coconut source)
    "Any",  #267 (line in Coconut source)
    "All",  #268 (line in Coconut source)
    "First",  #269 (line in Coconut source)
    "Last",  #270 (line in Coconut source)
    "Endo",  #271 (line in Coconut source)
    "Dual",  #272 (line in Coconut source)
    "Ap",  #273 (line in Coconut source)
    "Alt",  #274 (line in Coconut source)
    "getSum",  #275 (line in Coconut source)
    "getProduct",  #276 (line in Coconut source)
    "getMin",  #277 (line in Coconut source)
    "getMax",  #278 (line in Coconut source)
    "getAny",  #279 (line in Coconut source)
    "getAll",  #280 (line in Coconut source)
    "getFirst",  #281 (line in Coconut source)
    "getLast",  #282 (line in Coconut source)
    "appEndo",  #283 (line in Coconut source)
    "getDual",  #284 (line in Coconut source)
    "getAp",  #285 (line in Coconut source)
    "getAlt"]  #286 (line in Coconut source)
