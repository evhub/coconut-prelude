#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe105a350

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_generic_types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for generic data types and unions as the types to generate, encode, and decode."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import random  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)

import prelude.Data.Binary as B  #6 (line in Coconut source)
import prelude.Test.QuickCheck as Q  #7 (line in Coconut source)
from prelude import fmap  #8 (line in Coconut source)
from prelude import Just  #8 (line in Coconut source)
from prelude import Maybe  #8 (line in Coconut source)
from prelude import nothing  #8 (line in Coconut source)
from prelude import show  #8 (line in Coconut source)
from prelude import toList  #8 (line in Coconut source)
from prelude import unIO  #8 (line in Coconut source)
from prelude.Data.Typeable import typeOf  #9 (line in Coconut source)
from prelude.base.deriving import deriving  #10 (line in Coconut source)
from prelude.base.deriving import Foldable  #10 (line in Coconut source)
from prelude.base.deriving import Functor  #10 (line in Coconut source)
from prelude.util import field_types  #11 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #14 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    class _coconut_data_fields_Box(_coconut.typing.Tuple['_coconut_typevar_A_0', 'list[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #14 (line in Coconut source)
        __match_args__ = ('x', 'ys')  #14 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0', ys: 'list[_coconut_typevar_A_0]'):  #14 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #14 (line in Coconut source)
        @_coconut.property  #14 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #14 (line in Coconut source)
            raise _coconut.NotImplementedError()  #14 (line in Coconut source)
        @_coconut.property  #14 (line in Coconut source)
        def ys(self) -> 'list[_coconut_typevar_A_0]':  #14 (line in Coconut source)
            raise _coconut.NotImplementedError()  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    class _coconut_data_fields_Box(_coconut.NamedTuple("Box", [("x", '_coconut_typevar_A_0'), ("ys", 'list[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #14 (line in Coconut source)
        __slots__ = ()  #14 (line in Coconut source)
class Box(_coconut_data_fields_Box[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #14 (line in Coconut source)
    __slots__ = ()  #14 (line in Coconut source)
    _coconut_is_data = True  #14 (line in Coconut source)
    __match_args__ = ('x', 'ys')  #14 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #14 (line in Coconut source)
    def __eq__(self, other):  #14 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #14 (line in Coconut source)
    def __hash__(self):  #14 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #14 (line in Coconut source)
    if not TYPE_CHECKING:  #14 (line in Coconut source)
        x: _coconut_typevar_A_0  #14 (line in Coconut source)
        ys: list[_coconut_typevar_A_0]  #14 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #14 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #14 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #14 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #14 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #14 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #14 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, ys,) = _coconut.data_field_getters(2)  #14 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #14 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'ys'))  #14 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #17 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #17 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    class _coconut_type_first_Tree(_coconut.type_first['Tree']): pass  # pyright: ignore[reportMissingTypeArgument]  #17 (line in Coconut source)
class _coconut_union_Tree(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_0]):  #17 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    if TYPE_CHECKING:  #17 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Tree[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #17 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Tree[_coconut.typing.Any, _coconut.typing.Any]]]'  #17 (line in Coconut source)
    else:  #17 (line in Coconut source)
        _coconut_union_variants = ('Leaf', 'Fork', 'Tip')  #17 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Tree = _coconut.class_named(_coconut_py_str('Tree'))(_coconut_union_Tree)  #17 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    class _coconut_data_tuple_Leaf(_coconut.typing.Tuple['_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_0]):  #18 (line in Coconut source)
        pass  #18 (line in Coconut source)
    class _coconut_data_fields_Leaf(_coconut_type_first_Tree, _coconut_data_tuple_Leaf[_coconut_typevar_A_1, _coconut_typevar_B_0], _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_0]):  #18 (line in Coconut source)
        __match_args__ = ('value',)  #18 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_1') -> 'Leaf[_coconut_typevar_A_1, _coconut.typing.Any]':  #18 (line in Coconut source)
            raise _coconut.NotImplementedError()  #18 (line in Coconut source)
        @_coconut.property  #18 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_1':  #18 (line in Coconut source)
            raise _coconut.NotImplementedError()  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    class _coconut_data_fields_Leaf(_coconut.NamedTuple("Leaf", [("value", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_0]):  #18 (line in Coconut source)
        __slots__ = ()  #18 (line in Coconut source)
class Leaf(_coconut_union_Tree[_coconut_typevar_A_1, _coconut_typevar_B_0], _coconut_data_fields_Leaf[_coconut_typevar_A_1, _coconut_typevar_B_0], _coconut.union_variant):  #18 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('value',)  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        value: _coconut_typevar_A_1  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #18 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    class _coconut_data_tuple_Fork(_coconut.typing.Tuple['Tree[_coconut_typevar_A_1, _coconut_typevar_B_0]', '_coconut_typevar_B_0', 'Tree[_coconut_typevar_A_1, _coconut_typevar_B_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_0]):  #19 (line in Coconut source)
        pass  #19 (line in Coconut source)
    class _coconut_data_fields_Fork(_coconut_type_first_Tree, _coconut_data_tuple_Fork[_coconut_typevar_A_1, _coconut_typevar_B_0], _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_0]):  #19 (line in Coconut source)
        __match_args__ = ('left', 'label', 'right')  #19 (line in Coconut source)
        def __new__(cls, left: 'Tree[_coconut_typevar_A_1, _coconut_typevar_B_0]', label: '_coconut_typevar_B_0', right: 'Tree[_coconut_typevar_A_1, _coconut_typevar_B_0]'):  #19 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #19 (line in Coconut source)
        @_coconut.property  #19 (line in Coconut source)
        def left(self) -> 'Tree[_coconut_typevar_A_1, _coconut_typevar_B_0]':  #19 (line in Coconut source)
            raise _coconut.NotImplementedError()  #19 (line in Coconut source)
        @_coconut.property  #19 (line in Coconut source)
        def label(self) -> '_coconut_typevar_B_0':  #19 (line in Coconut source)
            raise _coconut.NotImplementedError()  #19 (line in Coconut source)
        @_coconut.property  #19 (line in Coconut source)
        def right(self) -> 'Tree[_coconut_typevar_A_1, _coconut_typevar_B_0]':  #19 (line in Coconut source)
            raise _coconut.NotImplementedError()  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    class _coconut_data_fields_Fork(_coconut.NamedTuple("Fork", [("left", 'Tree[_coconut_typevar_A_1, _coconut_typevar_B_0]'), ("label", '_coconut_typevar_B_0'), ("right", 'Tree[_coconut_typevar_A_1, _coconut_typevar_B_0]')]), _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_0]):  #19 (line in Coconut source)
        __slots__ = ()  #19 (line in Coconut source)
class Fork(_coconut_union_Tree[_coconut_typevar_A_1, _coconut_typevar_B_0], _coconut_data_fields_Fork[_coconut_typevar_A_1, _coconut_typevar_B_0], _coconut.union_variant):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('left', 'label', 'right')  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        left: Tree[_coconut_typevar_A_1, _coconut_typevar_B_0]  #19 (line in Coconut source)
        label: _coconut_typevar_B_0  #19 (line in Coconut source)
        right: Tree[_coconut_typevar_A_1, _coconut_typevar_B_0]  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, label, right,) = _coconut.data_field_getters(3)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'label', 'right'))  #19 (line in Coconut source)
class Tip(_coconut_union_Tree[_coconut_typevar_A_1, _coconut_typevar_B_0], _coconut.collections.namedtuple("Tip", ()), _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ()  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)



if TYPE_CHECKING:  #17 (line in Coconut source)
    _coconut_never_type_Tree: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_Leaf[_coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_Fork[_coconut.typing.Any, _coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #17 (line in Coconut source)
    Tree: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_Tree, Leaf[_coconut_typevar_A_1, _coconut_typevar_B_0], Fork[_coconut_typevar_A_1, _coconut_typevar_B_0], Tip[_coconut_typevar_A_1, _coconut_typevar_B_0]]  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    _coconut_union_Tree.__union_variants__ = (Leaf, Fork, Tip)  #17 (line in Coconut source)
    _coconut_union_Tree.__union__ = _coconut_union_Tree  #17 (line in Coconut source)
    Tree = _coconut_union_Tree  #17 (line in Coconut source)

if TYPE_CHECKING:  #23 (line in Coconut source)
    IntTree = _coconut.TypeAliasType("IntTree", 'Tree[int, str]')  # type: _coconut.typing.TypeAlias  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    IntTree = _coconut_type_alias('IntTree', 'Tree[int, str]', _coconut.globals())  #23 (line in Coconut source)



def samples(tp: T.Any) -> T.List[T.Any]:  #26 (line in Coconut source)
    return [Q.arbitrary(tp).run(n, random.Random(n)) for n in range(40)]  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(samples)  #26 (line in Coconut source)


def test_field_types() -> None:  #31 (line in Coconut source)
    assert field_types(Box, (int,)) == {"x": int, "ys": list[int]}  #32 (line in Coconut source)
    assert field_types(Box) == {"x": T.Any, "ys": list[T.Any]}  #33 (line in Coconut source)
    assert field_types(Leaf, (int, str), Tree) == {"value": int}  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_field_types)  #31 (line in Coconut source)


def test_arbitrary_generic() -> None:  #37 (line in Coconut source)
    assert all(((_coconut.isinstance)(  #38 (line in Coconut source)
        b.x, str) and all(((_coconut.isinstance)(y, str) for y in b.ys))  #39 (line in Coconut source)
        for b in samples(Box[str])))  #40 (line in Coconut source)
    trees = samples(IntTree)  #42 (line in Coconut source)
    assert set(_coconut.map(type, trees)) == {Leaf, Fork, Tip}  #43 (line in Coconut source)
    assert all(((_coconut.isinstance)(t.value, int) for t in trees if (_coconut.isinstance)(t, Leaf)))  #44 (line in Coconut source)
    assert all(((_coconut.isinstance)(t.label, str) for t in trees if (_coconut.isinstance)(t, Fork)))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_arbitrary_generic)  #37 (line in Coconut source)


if TYPE_CHECKING:  #48 (line in Coconut source)
    def forks(t: IntTree) -> int:  #48 (line in Coconut source)

        if _coconut.isinstance(t, Fork):  #50 (line in Coconut source)
            l = t.left  #50 (line in Coconut source)
            r = t.right  #50 (line in Coconut source)
            return 1 + forks(l) + forks(r)  #50 (line in Coconut source)
        return 0  #51 (line in Coconut source)


else:  #48 (line in Coconut source)
    @_coconut_match_params('1 t', {"t": 'IntTree', "return": 'int'})  #48 (line in Coconut source)
    def forks(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #48 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #48 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #48 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #48 (line in Coconut source)
        if not _coconut_match_check_0:  #50 (line in Coconut source)
            if _coconut_match_args_len == 1:  #50 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #50 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Fork):  #50 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Fork and _coconut.len(_coconut_match_temp_0) == 3 else _coconut_match_data_fields(_coconut_match_temp_0, Fork, 'Fork', 3)  #50 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #50 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_1[0]  #50 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_1[2]  #50 (line in Coconut source)
                        if not _coconut_match_kwargs:  #50 (line in Coconut source)
                            _coconut_match_check_0 = True  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)
                l = _coconut_match_set_name_l  #50 (line in Coconut source)
                r = _coconut_match_set_name_r  #50 (line in Coconut source)

                return 1 + forks(l) + forks(r)  #50 (line in Coconut source)

        if not _coconut_match_check_0:  #51 (line in Coconut source)
            if _coconut_match_args_len == 1:  #51 (line in Coconut source)
                if not _coconut_match_kwargs:  #51 (line in Coconut source)
                    _coconut_match_check_0 = True  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)

                return 0  #51 (line in Coconut source)



        if _coconut_match_check_0 is False:  #48 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def forks', _coconut_match_args, _coconut_match_kwargs)  #48 (line in Coconut source)




def test_shrink_union() -> None:  #54 (line in Coconut source)
    result = unIO(Q.quickCheckWithResult(  #55 (line in Coconut source)
        Q.stdArgs._replace(chatty=False, seed=1),  #56 (line in Coconut source)
        Q.forAllShrink(Q.arbitrary(IntTree), _coconut_partial(Q.shrink, IntTree), lambda t: forks(t) < 2)))  #57 (line in Coconut source)
    assert (isinstance)(result, Q.Failure)  #59 (line in Coconut source)
    assert result.failingTestCase[0].count("Fork") == 2  #60 (line in Coconut source)
    assert result.failingTestCase[0].count('""') == 2  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_shrink_union)  #54 (line in Coconut source)


def test_binary_generic() -> None:  #64 (line in Coconut source)
    boxes = samples(Box[Maybe[int]])  #65 (line in Coconut source)
    assert (  #66 (line in Coconut source)
        [B.decode(Box[Maybe[int]], B.encode(b, Box[Maybe[int]])) for b in boxes] == boxes)  #67 (line in Coconut source)
    assert B.decode(Box[Maybe[int]], B.encode(Box(Just(1), [nothing,]))) == Box(  #69 (line in Coconut source)
        Just(1), [nothing,])  #70 (line in Coconut source)
    trees = samples(IntTree)  #72 (line in Coconut source)
    assert [B.decode(IntTree, B.encode(t, IntTree)) for t in trees] == trees  #73 (line in Coconut source)


# Code that's compiled for Python 3.12 or later has type parameters of its own
# for each of a union's constructors, which are only the same by name:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_binary_generic)  #64 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #81 (line in Coconut source)
if TYPE_CHECKING:  #81 (line in Coconut source)
    class _coconut_type_first_Grove(_coconut.type_first['Grove']): pass  # pyright: ignore[reportMissingTypeArgument]  #81 (line in Coconut source)
@deriving(Functor, Foldable)  #80 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Grove'))  #81 (line in Coconut source)
class _coconut_union_Grove(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_2]):  #81 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    if TYPE_CHECKING:  #81 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Grove[_coconut.typing.Any]], ...]]'  #81 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Grove[_coconut.typing.Any]]]'  #81 (line in Coconut source)
    else:  #81 (line in Coconut source)
        _coconut_union_variants = ('Bare', 'Branch')  #81 (line in Coconut source)
class Bare(_coconut_union_Grove[_coconut_typevar_A_2], _coconut.collections.namedtuple("Bare", ()), _coconut.union_variant):  #82 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ()  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)

if TYPE_CHECKING:  #83 (line in Coconut source)
    class _coconut_data_tuple_Branch(_coconut.typing.Tuple['Grove[_coconut_typevar_A_2]', '_coconut_typevar_A_2', 'Grove[_coconut_typevar_A_2]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #83 (line in Coconut source)
        pass  #83 (line in Coconut source)
    class _coconut_data_fields_Branch(_coconut_type_first_Grove, _coconut_data_tuple_Branch[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #83 (line in Coconut source)
        __match_args__ = ('left', 'value', 'right')  #83 (line in Coconut source)
        def __new__(cls, left: 'Grove[_coconut_typevar_A_2]', value: '_coconut_typevar_A_2', right: 'Grove[_coconut_typevar_A_2]'):  #83 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #83 (line in Coconut source)
        @_coconut.property  #83 (line in Coconut source)
        def left(self) -> 'Grove[_coconut_typevar_A_2]':  #83 (line in Coconut source)
            raise _coconut.NotImplementedError()  #83 (line in Coconut source)
        @_coconut.property  #83 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_2':  #83 (line in Coconut source)
            raise _coconut.NotImplementedError()  #83 (line in Coconut source)
        @_coconut.property  #83 (line in Coconut source)
        def right(self) -> 'Grove[_coconut_typevar_A_2]':  #83 (line in Coconut source)
            raise _coconut.NotImplementedError()  #83 (line in Coconut source)
else:  #83 (line in Coconut source)
    class _coconut_data_fields_Branch(_coconut.NamedTuple("Branch", [("left", 'Grove[_coconut_typevar_A_2]'), ("value", '_coconut_typevar_A_2'), ("right", 'Grove[_coconut_typevar_A_2]')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #83 (line in Coconut source)
        __slots__ = ()  #83 (line in Coconut source)
class Branch(_coconut_union_Grove[_coconut_typevar_A_2], _coconut_data_fields_Branch[_coconut_typevar_A_2], _coconut.union_variant):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ('left', 'value', 'right')  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        left: Grove[_coconut_typevar_A_2]  #83 (line in Coconut source)
        value: _coconut_typevar_A_2  #83 (line in Coconut source)
        right: Grove[_coconut_typevar_A_2]  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #83 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, value, right,) = _coconut.data_field_getters(3)  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'value', 'right'))  #83 (line in Coconut source)


if TYPE_CHECKING:  #81 (line in Coconut source)
    _coconut_never_type_Grove: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_Branch[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #81 (line in Coconut source)
    Grove: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_Grove, Bare[_coconut_typevar_A_2], Branch[_coconut_typevar_A_2]]  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    _coconut_union_Grove.__union_variants__ = (Bare, Branch)  #81 (line in Coconut source)
    _coconut_union_Grove.__union__ = _coconut_union_Grove  #81 (line in Coconut source)
    Grove = _coconut_union_Grove  #81 (line in Coconut source)

Branch.__annotations__["value"] = T.TypeVar(Grove.__parameters__[0].__name__)  # type: ignore  # NOQA (as it would be)  #86 (line in Coconut source)


def test_type_parameters_are_the_same_by_name() -> None:  #89 (line in Coconut source)
    assert field_types(Branch, (int,), Grove)["value"] is int  #90 (line in Coconut source)
    assert fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Branch(Bare(), 1, Bare())) == Branch(Bare(), 2, Bare())  #91 (line in Coconut source)
    assert list(toList(Branch(Branch(Bare(), 1, Bare()), 2, Bare()))) == [1, 2]  #92 (line in Coconut source)
    assert show(typeOf(Branch(Bare(), 1, Bare()))) == "Grove Integer"  #93 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_type_parameters_are_the_same_by_name)  #89 (line in Coconut source)
