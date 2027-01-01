#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa5caf3c4

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.classes import mempty  #12 (line in Coconut source)
from prelude.base.classes import mappend  #12 (line in Coconut source)
from prelude.base.classes import mconcat  #12 (line in Coconut source)
from prelude.base.classes import pure  #12 (line in Coconut source)
from prelude.base.classes import asTypeOf  #12 (line in Coconut source)
from prelude.base.classes import fmap  #19 (line in Coconut source)
from prelude.base.classes import ap  #19 (line in Coconut source)
from prelude.base.classes import liftA2  #19 (line in Coconut source)
from prelude.base.classes import bind  #19 (line in Coconut source)
from prelude.base.classes import alt  #19 (line in Coconut source)
from prelude.base.classes import empty  #19 (line in Coconut source)
from prelude.base.arithmetic import LiftedNum  #20 (line in Coconut source)
from prelude.base.deriving import deriving  #21 (line in Coconut source)
from prelude.base.deriving import Read  #21 (line in Coconut source)
from prelude.base.foldable import traverse  #22 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import nothing  #23 (line in Coconut source)
from prelude.base.enum import minBound  #24 (line in Coconut source)
from prelude.base.enum import maxBound  #24 (line in Coconut source)
from prelude.base.newtype import Wrapper  #25 (line in Coconut source)
from prelude.base.newtype import Newtype  #26 (line in Coconut source)


# Numeric monoids:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  # type: ignore  #38 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    class _coconut_data_fields_Sum(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
        __match_args__ = ('getSum',)  #33 (line in Coconut source)
        def __new__(cls, getSum: '_coconut_typevar_A_0'):  #33 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def getSum(self) -> '_coconut_typevar_A_0':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    class _coconut_data_fields_Sum(_coconut.NamedTuple("Sum", [("getSum", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
        __slots__ = ()  #33 (line in Coconut source)
@deriving(Read)  #32 (line in Coconut source)
class Sum(_coconut_data_fields_Sum[_coconut_typevar_A_0], Newtype, _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
    """
    newtype Sum a = Sum {getSum :: a}
    -- the Monoid under addition
    """  #37 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('getSum',)  #33 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #33 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #33 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        getSum: _coconut_typevar_A_0  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getSum,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #33 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #33 (line in Coconut source)
        __iter_getitem__ = None  #33 (line in Coconut source)

    @_coconut_tco  # type: ignore  #38 (line in Coconut source)
    def __mappend__(self, other: Sum[_coconut_typevar_B_0]) -> Sum[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_0]]:  # type: ignore  #38 (line in Coconut source)
        return _coconut_tail_call_of(Sum)(self.getSum + other.getSum)  # type: ignore  #38 (line in Coconut source)


    @staticmethod  #40 (line in Coconut source)
    @_coconut_tco  #41 (line in Coconut source)
    def __mempty__() -> Sum[T.Any]:  #41 (line in Coconut source)
        return _coconut_tail_call_of(Sum)(0)  #41 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getSum',))  #41 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #45 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  # type: ignore  #50 (line in Coconut source)
if TYPE_CHECKING:  #45 (line in Coconut source)
    class _coconut_data_fields_Product(_coconut.typing.Tuple['_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #45 (line in Coconut source)
        __match_args__ = ('getProduct',)  #45 (line in Coconut source)
        def __new__(cls, getProduct: '_coconut_typevar_A_1'):  #45 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def getProduct(self) -> '_coconut_typevar_A_1':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    class _coconut_data_fields_Product(_coconut.NamedTuple("Product", [("getProduct", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #45 (line in Coconut source)
        __slots__ = ()  #45 (line in Coconut source)
@deriving(Read)  #44 (line in Coconut source)
class Product(_coconut_data_fields_Product[_coconut_typevar_A_1], Newtype, _coconut.typing.Generic[_coconut_typevar_A_1]):  #45 (line in Coconut source)
    """
    newtype Product a = Product {getProduct :: a}
    -- the Monoid under multiplication
    """  #49 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('getProduct',)  #45 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #45 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #45 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        getProduct: _coconut_typevar_A_1  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getProduct,) = _coconut.data_field_getters(1)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #45 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #45 (line in Coconut source)
        __iter_getitem__ = None  #45 (line in Coconut source)

    @_coconut_tco  # type: ignore  #50 (line in Coconut source)
    def __mappend__(self, other: Product[_coconut_typevar_B_1]) -> Product[_coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_1]]:  # type: ignore  #50 (line in Coconut source)
        return _coconut_tail_call_of(Product)(self.getProduct * other.getProduct)  # type: ignore  #50 (line in Coconut source)


    @staticmethod  #52 (line in Coconut source)
    @_coconut_tco  #53 (line in Coconut source)
    def __mempty__() -> Product[T.Any]:  #53 (line in Coconut source)
        return _coconut_tail_call_of(Product)(1)  #53 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getProduct',))  #53 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #57 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #63 (line in Coconut source)
if TYPE_CHECKING:  #57 (line in Coconut source)
    class _coconut_data_fields_Min(_coconut.typing.Tuple['_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #57 (line in Coconut source)
        __match_args__ = ('getMin',)  #57 (line in Coconut source)
        def __new__(cls, getMin: '_coconut_typevar_A_2'):  #57 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #57 (line in Coconut source)
        @_coconut.property  #57 (line in Coconut source)
        def getMin(self) -> '_coconut_typevar_A_2':  #57 (line in Coconut source)
            raise _coconut.NotImplementedError()  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    class _coconut_data_fields_Min(_coconut.NamedTuple("Min", [("getMin", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #57 (line in Coconut source)
        __slots__ = ()  #57 (line in Coconut source)
@deriving(Read)  #56 (line in Coconut source)
class Min(_coconut_data_fields_Min[_coconut_typevar_A_2], Newtype, _coconut.typing.Generic[_coconut_typevar_A_2]):  #57 (line in Coconut source)
    """
    newtype Min a = Min {getMin :: a}
    -- the Semigroup under min (and Monoid, for Bounded types)
    """  #61 (line in Coconut source)

    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('getMin',)  #57 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #57 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #57 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        getMin: _coconut_typevar_A_2  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getMin,) = _coconut.data_field_getters(1)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #57 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #57 (line in Coconut source)
        __iter_getitem__ = None  #57 (line in Coconut source)

    def __mappend__(self, other: Min[_coconut_typevar_B_2]) -> Min[_coconut.Union[_coconut_typevar_A_2, _coconut_typevar_B_2]]:  #63 (line in Coconut source)
        return self if self.getMin <= other.getMin else other  # type: ignore  #64 (line in Coconut source)


    @_coconut_tco  #66 (line in Coconut source)
    def __mempty__(self) -> Min[_coconut_typevar_A_2]:  #66 (line in Coconut source)
        return _coconut_tail_call_of(Min)(maxBound(self.getMin))  #66 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getMin',))  #66 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #70 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #76 (line in Coconut source)
if TYPE_CHECKING:  #70 (line in Coconut source)
    class _coconut_data_fields_Max(_coconut.typing.Tuple['_coconut_typevar_A_3'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #70 (line in Coconut source)
        __match_args__ = ('getMax',)  #70 (line in Coconut source)
        def __new__(cls, getMax: '_coconut_typevar_A_3'):  #70 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #70 (line in Coconut source)
        @_coconut.property  #70 (line in Coconut source)
        def getMax(self) -> '_coconut_typevar_A_3':  #70 (line in Coconut source)
            raise _coconut.NotImplementedError()  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    class _coconut_data_fields_Max(_coconut.NamedTuple("Max", [("getMax", '_coconut_typevar_A_3')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #70 (line in Coconut source)
        __slots__ = ()  #70 (line in Coconut source)
@deriving(Read)  #69 (line in Coconut source)
class Max(_coconut_data_fields_Max[_coconut_typevar_A_3], Newtype, _coconut.typing.Generic[_coconut_typevar_A_3]):  #70 (line in Coconut source)
    """
    newtype Max a = Max {getMax :: a}
    -- the Semigroup under max (and Monoid, for Bounded types)
    """  #74 (line in Coconut source)

    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('getMax',)  #70 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #70 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #70 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        getMax: _coconut_typevar_A_3  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getMax,) = _coconut.data_field_getters(1)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #70 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #70 (line in Coconut source)
        __iter_getitem__ = None  #70 (line in Coconut source)

    def __mappend__(self, other: Max[_coconut_typevar_B_3]) -> Max[_coconut.Union[_coconut_typevar_A_3, _coconut_typevar_B_3]]:  #76 (line in Coconut source)
        return self if self.getMax >= other.getMax else other  # type: ignore  #77 (line in Coconut source)


    @_coconut_tco  #79 (line in Coconut source)
    def __mempty__(self) -> Max[_coconut_typevar_A_3]:  #79 (line in Coconut source)
        return _coconut_tail_call_of(Max)(minBound(self.getMax))  #79 (line in Coconut source)


    # Boolean monoids:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getMax',))  #79 (line in Coconut source)

@deriving(Read)  #85 (line in Coconut source)
class Any(_coconut.NamedTuple("Any", [("getAny", 'bool')]), Newtype):  #86 (line in Coconut source)
    """
    newtype Any = Any {getAny :: Bool}
    -- the Monoid under (||)
    """  #90 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ('getAny',)  #86 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #86 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #86 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        getAny: bool  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getAny,) = _coconut.data_field_getters(1)  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #86 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #86 (line in Coconut source)
        __iter_getitem__ = None  #86 (line in Coconut source)

    @_coconut_tco  #91 (line in Coconut source)
    def __mappend__(self, other: Any) -> Any:  #91 (line in Coconut source)
        return _coconut_tail_call_of(Any)(self.getAny or other.getAny)  #91 (line in Coconut source)


    @staticmethod  #93 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    def __mempty__() -> Any:  #94 (line in Coconut source)
        return _coconut_tail_call_of(Any)(False)  #94 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getAny',))  #94 (line in Coconut source)

@deriving(Read)  #97 (line in Coconut source)
class All(_coconut.NamedTuple("All", [("getAll", 'bool')]), Newtype):  #98 (line in Coconut source)
    """
    newtype All = All {getAll :: Bool}
    -- the Monoid under (&&)
    """  #102 (line in Coconut source)
    __slots__ = ()  #98 (line in Coconut source)
    _coconut_is_data = True  #98 (line in Coconut source)
    __match_args__ = ('getAll',)  #98 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #98 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #98 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #98 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #98 (line in Coconut source)
    def __eq__(self, other):  #98 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #98 (line in Coconut source)
    def __hash__(self):  #98 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #98 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        getAll: bool  #98 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #98 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #98 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #98 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #98 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #98 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getAll,) = _coconut.data_field_getters(1)  #98 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #98 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #98 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #98 (line in Coconut source)
        __iter_getitem__ = None  #98 (line in Coconut source)

    @_coconut_tco  #103 (line in Coconut source)
    def __mappend__(self, other: All) -> All:  #103 (line in Coconut source)
        return _coconut_tail_call_of(All)(self.getAll and other.getAll)  #103 (line in Coconut source)


    @staticmethod  #105 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    def __mempty__() -> All:  #106 (line in Coconut source)
        return _coconut_tail_call_of(All)(True)  #106 (line in Coconut source)


    # Maybe monoids:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getAll',))  #106 (line in Coconut source)

_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #113 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #119 (line in Coconut source)
if TYPE_CHECKING:  #113 (line in Coconut source)
    class _coconut_data_fields_First(_coconut.typing.Tuple['Maybe[_coconut_typevar_A_4]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_4]):  #113 (line in Coconut source)
        __match_args__ = ('getFirst',)  #113 (line in Coconut source)
        def __new__(cls, getFirst: 'Maybe[_coconut_typevar_A_4]'):  #113 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #113 (line in Coconut source)
        @_coconut.property  #113 (line in Coconut source)
        def getFirst(self) -> 'Maybe[_coconut_typevar_A_4]':  #113 (line in Coconut source)
            raise _coconut.NotImplementedError()  #113 (line in Coconut source)
else:  #113 (line in Coconut source)
    class _coconut_data_fields_First(_coconut.NamedTuple("First", [("getFirst", 'Maybe[_coconut_typevar_A_4]')]), _coconut.typing.Generic[_coconut_typevar_A_4]):  #113 (line in Coconut source)
        __slots__ = ()  #113 (line in Coconut source)
@deriving(Read)  #112 (line in Coconut source)
class First(_coconut_data_fields_First[_coconut_typevar_A_4], Newtype, _coconut.typing.Generic[_coconut_typevar_A_4]):  #113 (line in Coconut source)
    """
    newtype First a = First {getFirst :: Maybe a}
    -- the leftmost Just
    """  #117 (line in Coconut source)

    __slots__ = ()  #113 (line in Coconut source)
    _coconut_is_data = True  #113 (line in Coconut source)
    __match_args__ = ('getFirst',)  #113 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #113 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #113 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #113 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #113 (line in Coconut source)
    def __eq__(self, other):  #113 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #113 (line in Coconut source)
    def __hash__(self):  #113 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        getFirst: Maybe[_coconut_typevar_A_4]  #113 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #113 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #113 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #113 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #113 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #113 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #113 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getFirst,) = _coconut.data_field_getters(1)  #113 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #113 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #113 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #113 (line in Coconut source)
        __iter_getitem__ = None  #113 (line in Coconut source)

    def __mappend__(self, other: First[_coconut_typevar_B_4]) -> First[_coconut.Union[_coconut_typevar_A_4, _coconut_typevar_B_4]]:  #119 (line in Coconut source)
        return self if (isinstance)(self.getFirst, Just) else other  #120 (line in Coconut source)


    @staticmethod  #122 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    def __mempty__() -> First[T.Any]:  #123 (line in Coconut source)
        return _coconut_tail_call_of(First)(nothing)  #123 (line in Coconut source)


    @_coconut_tco  #125 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #125 (line in Coconut source)
        return _coconut_tail_call_of(First)(self.getFirst.__fmap__(func))  #125 (line in Coconut source)


    @classmethod  #127 (line in Coconut source)
    @_coconut_tco  #128 (line in Coconut source)
    def __pure__(cls, x: T.Any) -> T.Any:  #128 (line in Coconut source)
        return _coconut_tail_call_of(First)(Just(x))  #128 (line in Coconut source)


    @_coconut_tco  #130 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #130 (line in Coconut source)
        _coconut_case_match_to_0 = self.getFirst  #130 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #131 (line in Coconut source)
        if TYPE_CHECKING:  #131 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #131 (line in Coconut source)
            x = _coconut.unmatched  #131 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #131 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #131 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[0]  #131 (line in Coconut source)
                _coconut_case_match_check_0 = True  #131 (line in Coconut source)
        if _coconut_case_match_check_0:  #131 (line in Coconut source)
            x = _coconut_match_set_name_x  #131 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #131 (line in Coconut source)
            return _coconut_tail_call_of((asTypeOf))(func(x), self)  #131 (line in Coconut source)
        return self  #132 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #134 (line in Coconut source)
        return list(self.getFirst)  #134 (line in Coconut source)


    @_coconut_tco  #136 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #136 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(  #136 (line in Coconut source)
            First, traverse(func, self.getFirst))  #137 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getFirst',))  #136 (line in Coconut source)

_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #142 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #148 (line in Coconut source)
if TYPE_CHECKING:  #142 (line in Coconut source)
    class _coconut_data_fields_Last(_coconut.typing.Tuple['Maybe[_coconut_typevar_A_5]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_5]):  #142 (line in Coconut source)
        __match_args__ = ('getLast',)  #142 (line in Coconut source)
        def __new__(cls, getLast: 'Maybe[_coconut_typevar_A_5]'):  #142 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #142 (line in Coconut source)
        @_coconut.property  #142 (line in Coconut source)
        def getLast(self) -> 'Maybe[_coconut_typevar_A_5]':  #142 (line in Coconut source)
            raise _coconut.NotImplementedError()  #142 (line in Coconut source)
else:  #142 (line in Coconut source)
    class _coconut_data_fields_Last(_coconut.NamedTuple("Last", [("getLast", 'Maybe[_coconut_typevar_A_5]')]), _coconut.typing.Generic[_coconut_typevar_A_5]):  #142 (line in Coconut source)
        __slots__ = ()  #142 (line in Coconut source)
@deriving(Read)  #141 (line in Coconut source)
class Last(_coconut_data_fields_Last[_coconut_typevar_A_5], Newtype, _coconut.typing.Generic[_coconut_typevar_A_5]):  #142 (line in Coconut source)
    """
    newtype Last a = Last {getLast :: Maybe a}
    -- the rightmost Just
    """  #146 (line in Coconut source)

    __slots__ = ()  #142 (line in Coconut source)
    _coconut_is_data = True  #142 (line in Coconut source)
    __match_args__ = ('getLast',)  #142 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #142 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #142 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #142 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #142 (line in Coconut source)
    def __eq__(self, other):  #142 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #142 (line in Coconut source)
    def __hash__(self):  #142 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #142 (line in Coconut source)
    if not TYPE_CHECKING:  #142 (line in Coconut source)
        getLast: Maybe[_coconut_typevar_A_5]  #142 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #142 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #142 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #142 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #142 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #142 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #142 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getLast,) = _coconut.data_field_getters(1)  #142 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #142 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #142 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #142 (line in Coconut source)
        __iter_getitem__ = None  #142 (line in Coconut source)

    def __mappend__(self, other: Last[_coconut_typevar_B_5]) -> Last[_coconut.Union[_coconut_typevar_A_5, _coconut_typevar_B_5]]:  #148 (line in Coconut source)
        return other if (isinstance)(other.getLast, Just) else self  #149 (line in Coconut source)


    @staticmethod  #151 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    def __mempty__() -> Last[T.Any]:  #152 (line in Coconut source)
        return _coconut_tail_call_of(Last)(nothing)  #152 (line in Coconut source)


    @_coconut_tco  #154 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #154 (line in Coconut source)
        return _coconut_tail_call_of(Last)(self.getLast.__fmap__(func))  #154 (line in Coconut source)


    @classmethod  #156 (line in Coconut source)
    @_coconut_tco  #157 (line in Coconut source)
    def __pure__(cls, x: T.Any) -> T.Any:  #157 (line in Coconut source)
        return _coconut_tail_call_of(Last)(Just(x))  #157 (line in Coconut source)


    @_coconut_tco  #159 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #159 (line in Coconut source)
        _coconut_case_match_to_1 = self.getLast  #159 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #160 (line in Coconut source)
        if TYPE_CHECKING:  #160 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #160 (line in Coconut source)
            x = _coconut.unmatched  #160 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #160 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #160 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #160 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1[0]  #160 (line in Coconut source)
                _coconut_case_match_check_1 = True  #160 (line in Coconut source)
        if _coconut_case_match_check_1:  #160 (line in Coconut source)
            x = _coconut_match_set_name_x  #160 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #160 (line in Coconut source)
            return _coconut_tail_call_of((asTypeOf))(func(x), self)  #160 (line in Coconut source)
        return self  #161 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #163 (line in Coconut source)
        return list(self.getLast)  #163 (line in Coconut source)


    @_coconut_tco  #165 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #165 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(  #165 (line in Coconut source)
            Last, traverse(func, self.getLast))  #166 (line in Coconut source)


    # Function and wrapper monoids:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getLast',))  #165 (line in Coconut source)

_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #173 (line in Coconut source)
if TYPE_CHECKING:  #173 (line in Coconut source)
    class _coconut_data_fields_Endo(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_A_6]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_6]):  #173 (line in Coconut source)
        __match_args__ = ('appEndo',)  #173 (line in Coconut source)
        def __new__(cls, appEndo: '_coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_A_6]'):  #173 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #173 (line in Coconut source)
        @_coconut.property  #173 (line in Coconut source)
        def appEndo(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_A_6]':  #173 (line in Coconut source)
            raise _coconut.NotImplementedError()  #173 (line in Coconut source)
else:  #173 (line in Coconut source)
    class _coconut_data_fields_Endo(_coconut.NamedTuple("Endo", [("appEndo", '_coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_A_6]')]), _coconut.typing.Generic[_coconut_typevar_A_6]):  #173 (line in Coconut source)
        __slots__ = ()  #173 (line in Coconut source)
class Endo(_coconut_data_fields_Endo[_coconut_typevar_A_6], Newtype, _coconut.typing.Generic[_coconut_typevar_A_6]):  #173 (line in Coconut source)
    """
    newtype Endo a = Endo {appEndo :: a -> a}
    -- the Monoid of endomorphisms under composition
    """  #177 (line in Coconut source)

    __slots__ = ()  #173 (line in Coconut source)
    _coconut_is_data = True  #173 (line in Coconut source)
    __match_args__ = ('appEndo',)  #173 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #173 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #173 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #173 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #173 (line in Coconut source)
    def __eq__(self, other):  #173 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #173 (line in Coconut source)
    def __hash__(self):  #173 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #173 (line in Coconut source)
    if not TYPE_CHECKING:  #173 (line in Coconut source)
        appEndo: _coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_A_6]  #173 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #173 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #173 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #173 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #173 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #173 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #173 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (appEndo,) = _coconut.data_field_getters(1)  #173 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #173 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #173 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #173 (line in Coconut source)
        __iter_getitem__ = None  #173 (line in Coconut source)

    def __mappend__(self, other: Endo[T.Any]) -> Endo[_coconut_typevar_A_6]:  #179 (line in Coconut source)
        return Endo(  #179 (line in Coconut source)
            _coconut_forward_compose(other.appEndo, self.appEndo))  #180 (line in Coconut source)


    @staticmethod  #183 (line in Coconut source)
    def __mempty__() -> Endo[T.Any]:  #184 (line in Coconut source)
        return Endo(lambda x: x)  #184 (line in Coconut source)


    @_coconut_tco  #186 (line in Coconut source)
    def __call__(self, x: _coconut_typevar_A_6) -> _coconut_typevar_A_6:  #186 (line in Coconut source)
        return _coconut_tail_call_of(self.appEndo)(x)  #186 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('appEndo',))  #186 (line in Coconut source)

_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #190 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #196 (line in Coconut source)
if TYPE_CHECKING:  #190 (line in Coconut source)
    class _coconut_data_fields_Dual(_coconut.typing.Tuple['_coconut_typevar_A_7'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_7]):  #190 (line in Coconut source)
        __match_args__ = ('getDual',)  #190 (line in Coconut source)
        def __new__(cls, getDual: '_coconut_typevar_A_7'):  #190 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #190 (line in Coconut source)
        @_coconut.property  #190 (line in Coconut source)
        def getDual(self) -> '_coconut_typevar_A_7':  #190 (line in Coconut source)
            raise _coconut.NotImplementedError()  #190 (line in Coconut source)
else:  #190 (line in Coconut source)
    class _coconut_data_fields_Dual(_coconut.NamedTuple("Dual", [("getDual", '_coconut_typevar_A_7')]), _coconut.typing.Generic[_coconut_typevar_A_7]):  #190 (line in Coconut source)
        __slots__ = ()  #190 (line in Coconut source)
@deriving(Read)  #189 (line in Coconut source)
class Dual(_coconut_data_fields_Dual[_coconut_typevar_A_7], Newtype, _coconut.typing.Generic[_coconut_typevar_A_7]):  #190 (line in Coconut source)
    """
    newtype Dual a = Dual {getDual :: a}
    -- the dual Monoid, with mappend's arguments flipped
    """  #194 (line in Coconut source)

    __slots__ = ()  #190 (line in Coconut source)
    _coconut_is_data = True  #190 (line in Coconut source)
    __match_args__ = ('getDual',)  #190 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #190 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #190 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #190 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #190 (line in Coconut source)
    def __eq__(self, other):  #190 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #190 (line in Coconut source)
    def __hash__(self):  #190 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #190 (line in Coconut source)
    if not TYPE_CHECKING:  #190 (line in Coconut source)
        getDual: _coconut_typevar_A_7  #190 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #190 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #190 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #190 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #190 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #190 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #190 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getDual,) = _coconut.data_field_getters(1)  #190 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #190 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #190 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #190 (line in Coconut source)
        __iter_getitem__ = None  #190 (line in Coconut source)

    @_coconut_tco  #196 (line in Coconut source)
    def __mappend__(  #196 (line in Coconut source)
        self, other:  #197 (line in Coconut source)
        Dual[_coconut_typevar_B_6]) -> Dual[_coconut.Union[_coconut_typevar_A_7, _coconut_typevar_B_6]]:  #196 (line in Coconut source)
        return _coconut_tail_call_of(Dual)(  #196 (line in Coconut source)
            mappend(other.getDual, self.getDual))  #197 (line in Coconut source)


    @staticmethod  #200 (line in Coconut source)
    @_coconut_tco  #201 (line in Coconut source)
    def __mempty__() -> Dual[T.Any]:  #201 (line in Coconut source)
        return _coconut_tail_call_of(Dual)(mempty)  #201 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getDual',))  #201 (line in Coconut source)

class _InFunctor(Wrapper):  #204 (line in Coconut source)
    """
    A newtype around a functor's value, f a, which is a Functor, Applicative,
    Monad, Alternative, Foldable, and Traversable in the same way as f.
    """  #208 (line in Coconut source)
    __slots__ = ()  #209 (line in Coconut source)

    @_coconut_tco  # type: ignore  #211 (line in Coconut source)
    def _of(self, x: T.Any) -> T.Any:  # type: ignore  #211 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(x)  # type: ignore  #211 (line in Coconut source)


    @_coconut_tco  #213 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #213 (line in Coconut source)
        return _coconut_tail_call_of(self._of)(fmap(func, self.unwrap()))  #213 (line in Coconut source)


    @classmethod  #215 (line in Coconut source)
    @_coconut_tco  # type: ignore  #216 (line in Coconut source)
    def __pure__(cls, x: T.Any) -> T.Any:  # type: ignore  #216 (line in Coconut source)
        return _coconut_tail_call_of(cls)(pure(x))  # type: ignore  #216 (line in Coconut source)


    @_coconut_tco  #218 (line in Coconut source)
    def __ap__(self, other: T.Any) -> T.Any:  #218 (line in Coconut source)
        return _coconut_tail_call_of(self._of)(ap(self.unwrap(), other.unwrap()))  #218 (line in Coconut source)


    @_coconut_tco  #220 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #220 (line in Coconut source)
        return _coconut_tail_call_of(self._of)((bind)(self.unwrap(), (lambda x: ((asTypeOf)(func(x), self)).unwrap())))  #221 (line in Coconut source)


    @_coconut_tco  #223 (line in Coconut source)
    def __alt__(self, other: T.Any) -> T.Any:  #223 (line in Coconut source)
        return _coconut_tail_call_of(self._of)(  #223 (line in Coconut source)
            alt(self.unwrap(), other.unwrap()))  #224 (line in Coconut source)


    @classmethod  #227 (line in Coconut source)
    @_coconut_tco  # type: ignore  #228 (line in Coconut source)
    def __empty__(cls) -> T.Any:  # type: ignore  #228 (line in Coconut source)
        return _coconut_tail_call_of(cls)(empty)  # type: ignore  #228 (line in Coconut source)


    @_coconut_tco  #230 (line in Coconut source)
    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #230 (line in Coconut source)
        from prelude.base.foldable import toList  #231 (line in Coconut source)
        return _coconut_tail_call_of(toList)(self.unwrap())  #232 (line in Coconut source)


    @_coconut_tco  #234 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #234 (line in Coconut source)
        from prelude.base.foldable import traverse  #235 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(self._of, traverse(func, self.unwrap()))  #236 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #236 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #236 (line in Coconut source)

class Ap(_coconut.NamedTuple("Ap", [("getAp", 'T.Any')]), _InFunctor, LiftedNum):  #239 (line in Coconut source)
    """
    newtype Ap f a = Ap {getAp :: f a}
    -- the Monoid lifted through an Applicative: Ap(x) <> Ap(y) ==
    --  Ap(liftA2(mappend, x, y)), and arithmetic lifted in the same way:
    --  Ap([10, 20]) + Ap([1, 2]) == Ap([11, 12, 21, 22])
    """  #245 (line in Coconut source)

    __slots__ = ()  #239 (line in Coconut source)
    _coconut_is_data = True  #239 (line in Coconut source)
    __match_args__ = ('getAp',)  #239 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #239 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #239 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #239 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #239 (line in Coconut source)
    def __eq__(self, other):  #239 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #239 (line in Coconut source)
    def __hash__(self):  #239 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #239 (line in Coconut source)
    if not TYPE_CHECKING:  #239 (line in Coconut source)
        getAp: T.Any  #239 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #239 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #239 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #239 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #239 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #239 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getAp,) = _coconut.data_field_getters(1)  #239 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #239 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #239 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #239 (line in Coconut source)
        __iter_getitem__ = None  #239 (line in Coconut source)

    def __mappend__(self, other: Ap) -> Ap:  #247 (line in Coconut source)
        return Ap(liftA2(mappend, self.getAp, other.getAp))  #247 (line in Coconut source)


    @staticmethod  #249 (line in Coconut source)
    def __mempty__() -> Ap:  #250 (line in Coconut source)
        return Ap(pure(mempty))  #250 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getAp',))  #250 (line in Coconut source)

class Alt(_coconut.NamedTuple("Alt", [("getAlt", 'T.Any')]), _InFunctor):  #253 (line in Coconut source)
    """
    newtype Alt f a = Alt {getAlt :: f a}
    -- the Monoid under (<|>)
    """  #257 (line in Coconut source)

    __slots__ = ()  #253 (line in Coconut source)
    _coconut_is_data = True  #253 (line in Coconut source)
    __match_args__ = ('getAlt',)  #253 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #253 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #253 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #253 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #253 (line in Coconut source)
    def __eq__(self, other):  #253 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #253 (line in Coconut source)
    def __hash__(self):  #253 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #253 (line in Coconut source)
    if not TYPE_CHECKING:  #253 (line in Coconut source)
        getAlt: T.Any  #253 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #253 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #253 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #253 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #253 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #253 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getAlt,) = _coconut.data_field_getters(1)  #253 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #253 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #253 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #253 (line in Coconut source)
        __iter_getitem__ = None  #253 (line in Coconut source)

    def __mappend__(self, other: Alt) -> Alt:  #259 (line in Coconut source)
        return Alt(alt(self.getAlt, other.getAlt))  #259 (line in Coconut source)


    @staticmethod  #261 (line in Coconut source)
    def __mempty__() -> Alt:  #262 (line in Coconut source)
        return Alt(empty)  #262 (line in Coconut source)


    # Accessor functions (for use in pipelines, e.g. xs |> foldMap$(Sum) |> getSum):


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getAlt',))  #262 (line in Coconut source)

getSum = ((lambda _coconut_obj: _coconut_obj.getSum) if TYPE_CHECKING else _coconut.operator.attrgetter("getSum"))  #267 (line in Coconut source)
getProduct = ((lambda _coconut_obj: _coconut_obj.getProduct) if TYPE_CHECKING else _coconut.operator.attrgetter("getProduct"))  #268 (line in Coconut source)
getMin = ((lambda _coconut_obj: _coconut_obj.getMin) if TYPE_CHECKING else _coconut.operator.attrgetter("getMin"))  #269 (line in Coconut source)
getMax = ((lambda _coconut_obj: _coconut_obj.getMax) if TYPE_CHECKING else _coconut.operator.attrgetter("getMax"))  #270 (line in Coconut source)
getAny = ((lambda _coconut_obj: _coconut_obj.getAny) if TYPE_CHECKING else _coconut.operator.attrgetter("getAny"))  #271 (line in Coconut source)
getAll = ((lambda _coconut_obj: _coconut_obj.getAll) if TYPE_CHECKING else _coconut.operator.attrgetter("getAll"))  #272 (line in Coconut source)
getFirst = ((lambda _coconut_obj: _coconut_obj.getFirst) if TYPE_CHECKING else _coconut.operator.attrgetter("getFirst"))  #273 (line in Coconut source)
getLast = ((lambda _coconut_obj: _coconut_obj.getLast) if TYPE_CHECKING else _coconut.operator.attrgetter("getLast"))  #274 (line in Coconut source)
appEndo = ((lambda _coconut_obj: _coconut_obj.appEndo) if TYPE_CHECKING else _coconut.operator.attrgetter("appEndo"))  #275 (line in Coconut source)
getDual = ((lambda _coconut_obj: _coconut_obj.getDual) if TYPE_CHECKING else _coconut.operator.attrgetter("getDual"))  #276 (line in Coconut source)
getAp = ((lambda _coconut_obj: _coconut_obj.getAp) if TYPE_CHECKING else _coconut.operator.attrgetter("getAp"))  #277 (line in Coconut source)
getAlt = ((lambda _coconut_obj: _coconut_obj.getAlt) if TYPE_CHECKING else _coconut.operator.attrgetter("getAlt"))  #278 (line in Coconut source)


__all__ = [  #281 (line in Coconut source)
    "mempty",  #282 (line in Coconut source)
    "mappend",  #283 (line in Coconut source)
    "mconcat",  #284 (line in Coconut source)
    "Newtype",  #285 (line in Coconut source)
    "Sum",  #286 (line in Coconut source)
    "Product",  #287 (line in Coconut source)
    "Min",  #288 (line in Coconut source)
    "Max",  #289 (line in Coconut source)
    "Any",  #290 (line in Coconut source)
    "All",  #291 (line in Coconut source)
    "First",  #292 (line in Coconut source)
    "Last",  #293 (line in Coconut source)
    "Endo",  #294 (line in Coconut source)
    "Dual",  #295 (line in Coconut source)
    "Ap",  #296 (line in Coconut source)
    "Alt",  #297 (line in Coconut source)
    "getSum",  #298 (line in Coconut source)
    "getProduct",  #299 (line in Coconut source)
    "getMin",  #300 (line in Coconut source)
    "getMax",  #301 (line in Coconut source)
    "getAny",  #302 (line in Coconut source)
    "getAll",  #303 (line in Coconut source)
    "getFirst",  #304 (line in Coconut source)
    "getLast",  #305 (line in Coconut source)
    "appEndo",  #306 (line in Coconut source)
    "getDual",  #307 (line in Coconut source)
    "getAp",  #308 (line in Coconut source)
    "getAlt"]  #309 (line in Coconut source)
