#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa1610262

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../prelude-source/tests/test_generic_types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for generic data types and unions as the types to generate, encode, and decode."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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



import random  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #4 (line in Coconut source)

import prelude.Data.Binary as B  #6 (line in Coconut source)
import prelude.Test.QuickCheck as Q  #7 (line in Coconut source)
from prelude import Maybe  #8 (line in Coconut source)
from prelude import Just  #8 (line in Coconut source)
from prelude import nothing  #8 (line in Coconut source)
from prelude import unIO  #8 (line in Coconut source)
from prelude.util import field_types  #9 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #12 (line in Coconut source)
if TYPE_CHECKING:  #12 (line in Coconut source)
    class _coconut_data_fields_Box(_coconut.typing.Tuple['_coconut_typevar_A_0', 'list[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #12 (line in Coconut source)
        __match_args__ = ('x', 'ys')  #12 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0', ys: 'list[_coconut_typevar_A_0]'):  #12 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #12 (line in Coconut source)
        @_coconut.property  #12 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #12 (line in Coconut source)
            raise _coconut.NotImplementedError()  #12 (line in Coconut source)
        @_coconut.property  #12 (line in Coconut source)
        def ys(self) -> 'list[_coconut_typevar_A_0]':  #12 (line in Coconut source)
            raise _coconut.NotImplementedError()  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    class _coconut_data_fields_Box(_coconut.typing.NamedTuple("Box", [("x", '_coconut_typevar_A_0'), ("ys", 'list[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #12 (line in Coconut source)
        __slots__ = ()  #12 (line in Coconut source)
class Box(_coconut_data_fields_Box[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #12 (line in Coconut source)
    __slots__ = ()  #12 (line in Coconut source)
    _coconut_is_data = True  #12 (line in Coconut source)
    __match_args__ = ('x', 'ys')  #12 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #12 (line in Coconut source)
    def __eq__(self, other):  #12 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #12 (line in Coconut source)
    def __hash__(self):  #12 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #12 (line in Coconut source)
    if not TYPE_CHECKING:  #12 (line in Coconut source)
        x: _coconut_typevar_A_0  #12 (line in Coconut source)
        ys: list[_coconut_typevar_A_0]  #12 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #12 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #12 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #12 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #12 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #12 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, ys,) = _coconut.data_field_getters(2)  #12 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #12 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'ys'))  #12 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #15 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #15 (line in Coconut source)
class _coconut_union_Tree(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_0]):  #15 (line in Coconut source)
    __slots__ = ()  #15 (line in Coconut source)
    if TYPE_CHECKING:  #15 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Tree[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #15 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Tree[_coconut.typing.Any, _coconut.typing.Any]]]'  #15 (line in Coconut source)
    else:  #15 (line in Coconut source)
        _coconut_union_variants = ('Leaf', 'Fork', 'Tip')  #15 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Tree'))(_coconut_union_Tree)  #15 (line in Coconut source)
if TYPE_CHECKING:  #16 (line in Coconut source)
    class _coconut_data_fields_Leaf(_coconut.typing.Tuple['_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_0]):  #16 (line in Coconut source)
        __match_args__ = ('value',)  #16 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_1') -> 'Leaf[_coconut_typevar_A_1, _coconut.typing.Any]':  #16 (line in Coconut source)
            raise _coconut.NotImplementedError()  #16 (line in Coconut source)
        @_coconut.property  #16 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_1':  #16 (line in Coconut source)
            raise _coconut.NotImplementedError()  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    class _coconut_data_fields_Leaf(_coconut.typing.NamedTuple("Leaf", [("value", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_0]):  #16 (line in Coconut source)
        __slots__ = ()  #16 (line in Coconut source)
class Leaf(_coconut_union_Tree[_coconut_typevar_A_1, _coconut_typevar_B_0], _coconut_data_fields_Leaf[_coconut_typevar_A_1, _coconut_typevar_B_0], _coconut.union_variant):  #16 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ('value',)  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        value: _coconut_typevar_A_1  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #16 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    class _coconut_data_fields_Fork(_coconut.typing.Tuple['Tree[_coconut_typevar_A_1, _coconut_typevar_B_0]', '_coconut_typevar_B_0', 'Tree[_coconut_typevar_A_1, _coconut_typevar_B_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_0]):  #17 (line in Coconut source)
        __match_args__ = ('left', 'label', 'right')  #17 (line in Coconut source)
        def __new__(cls, left: 'Tree[_coconut_typevar_A_1, _coconut_typevar_B_0]', label: '_coconut_typevar_B_0', right: 'Tree[_coconut_typevar_A_1, _coconut_typevar_B_0]'):  #17 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #17 (line in Coconut source)
        @_coconut.property  #17 (line in Coconut source)
        def left(self) -> 'Tree[_coconut_typevar_A_1, _coconut_typevar_B_0]':  #17 (line in Coconut source)
            raise _coconut.NotImplementedError()  #17 (line in Coconut source)
        @_coconut.property  #17 (line in Coconut source)
        def label(self) -> '_coconut_typevar_B_0':  #17 (line in Coconut source)
            raise _coconut.NotImplementedError()  #17 (line in Coconut source)
        @_coconut.property  #17 (line in Coconut source)
        def right(self) -> 'Tree[_coconut_typevar_A_1, _coconut_typevar_B_0]':  #17 (line in Coconut source)
            raise _coconut.NotImplementedError()  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    class _coconut_data_fields_Fork(_coconut.typing.NamedTuple("Fork", [("left", 'Tree[_coconut_typevar_A_1, _coconut_typevar_B_0]'), ("label", '_coconut_typevar_B_0'), ("right", 'Tree[_coconut_typevar_A_1, _coconut_typevar_B_0]')]), _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_0]):  #17 (line in Coconut source)
        __slots__ = ()  #17 (line in Coconut source)
class Fork(_coconut_union_Tree[_coconut_typevar_A_1, _coconut_typevar_B_0], _coconut_data_fields_Fork[_coconut_typevar_A_1, _coconut_typevar_B_0], _coconut.union_variant):  #17 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('left', 'label', 'right')  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        left: Tree[_coconut_typevar_A_1, _coconut_typevar_B_0]  #17 (line in Coconut source)
        label: _coconut_typevar_B_0  #17 (line in Coconut source)
        right: Tree[_coconut_typevar_A_1, _coconut_typevar_B_0]  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, label, right,) = _coconut.data_field_getters(3)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'label', 'right'))  #17 (line in Coconut source)
class Tip(_coconut_union_Tree[_coconut_typevar_A_1, _coconut_typevar_B_0], _coconut.collections.namedtuple("Tip", ()), _coconut.union_variant):  #18 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ()  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)



if TYPE_CHECKING:  #15 (line in Coconut source)
    Tree = _coconut.typing.Union[Leaf[_coconut_typevar_A_1, _coconut_typevar_B_0], Fork[_coconut_typevar_A_1, _coconut_typevar_B_0], Tip[_coconut_typevar_A_1, _coconut_typevar_B_0]]  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    _coconut_union_Tree.__union_variants__ = (Leaf, Fork, Tip)  #15 (line in Coconut source)
    _coconut_union_Tree.__union__ = _coconut_union_Tree  #15 (line in Coconut source)
    Tree = _coconut_union_Tree  #15 (line in Coconut source)

if TYPE_CHECKING:  #21 (line in Coconut source)
    IntTree = _coconut.TypeAliasType("IntTree", 'Tree[int, str]')  # type: _coconut.typing.TypeAlias  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    IntTree = _coconut_type_alias('IntTree', 'Tree[int, str]', _coconut.globals())  #21 (line in Coconut source)



def samples(tp: T.Any) -> T.List[T.Any]:  #24 (line in Coconut source)
    return [Q.arbitrary(tp).run(n, random.Random(n)) for n in range(40)]  #24 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(samples)  #24 (line in Coconut source)


def test_field_types() -> None:  #27 (line in Coconut source)
    assert field_types(Box, (int,)) == {"x": int, "ys": list[int]}  #28 (line in Coconut source)
    assert field_types(Box) == {"x": T.Any, "ys": list[T.Any]}  #29 (line in Coconut source)
    assert field_types(Leaf, (int, str), Tree) == {"value": int}  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_field_types)  #27 (line in Coconut source)


def test_arbitrary_generic() -> None:  #33 (line in Coconut source)
    assert all(((isinstance)(b.x, str) and all(((isinstance)(y, str) for y in b.ys)) for b in samples(Box[str])))  #34 (line in Coconut source)
    trees = samples(IntTree)  #35 (line in Coconut source)
    assert set(map(type, trees)) == {Leaf, Fork, Tip}  #36 (line in Coconut source)
    assert all(((isinstance)(t.value, int) for t in trees if (isinstance)(t, Leaf)))  #37 (line in Coconut source)
    assert all(((isinstance)(t.label, str) for t in trees if (isinstance)(t, Fork)))  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_arbitrary_generic)  #33 (line in Coconut source)


if TYPE_CHECKING:  #41 (line in Coconut source)
    def forks(t: IntTree) -> int:  #41 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    @_coconut_match_params('1 t', {"t": 'IntTree', "return": 'int'})  #41 (line in Coconut source)
    def forks(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #41 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #41 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #41 (line in Coconut source)

        if TYPE_CHECKING:  #41 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #41 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #41 (line in Coconut source)
        if not _coconut_match_check_0:  #43 (line in Coconut source)
            if TYPE_CHECKING:  #43 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_sentinel  #43 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_sentinel  #43 (line in Coconut source)
                l = _coconut_sentinel  #43 (line in Coconut source)
                r = _coconut_sentinel  #43 (line in Coconut source)
            if _coconut_match_args_len == 1:  #43 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #43 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Fork):  #43 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Fork and _coconut.len(_coconut_match_temp_0) == 3 else _coconut_match_data_fields(_coconut_match_temp_0, Fork, 'Fork', 3)  #43 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #43 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_1[0]  #43 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_1[2]  #43 (line in Coconut source)
                        if not _coconut_match_kwargs:  #43 (line in Coconut source)
                            _coconut_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)
                l = _coconut_match_set_name_l  #43 (line in Coconut source)
                r = _coconut_match_set_name_r  #43 (line in Coconut source)

                return 1 + forks(l) + forks(r)  #43 (line in Coconut source)

        if not _coconut_match_check_0:  #44 (line in Coconut source)
            if TYPE_CHECKING:  #44 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #44 (line in Coconut source)
            if _coconut_match_args_len == 1:  #44 (line in Coconut source)
                if not _coconut_match_kwargs:  #44 (line in Coconut source)
                    _coconut_match_check_0 = True  #44 (line in Coconut source)
            if _coconut_match_check_0:  #44 (line in Coconut source)

                return 0  #44 (line in Coconut source)



        if _coconut_match_check_0 is False:  #41 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def forks:', _coconut_match_args, _coconut_match_kwargs)  #41 (line in Coconut source)




def test_shrink_union() -> None:  #47 (line in Coconut source)
    result = unIO(Q.quickCheckWithResult(  #48 (line in Coconut source)
        Q.stdArgs._replace(chatty=False, seed=1),  #49 (line in Coconut source)
        Q.forAllShrink(Q.arbitrary(IntTree), _coconut_partial(Q.shrink, IntTree), lambda t: forks(t) < 2)))  #50 (line in Coconut source)
    assert (isinstance)(result, Q.Failure)  #52 (line in Coconut source)
    assert result.failingTestCase[0].count("Fork") == 2  #53 (line in Coconut source)
    assert result.failingTestCase[0].count('""') == 2  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_shrink_union)  #47 (line in Coconut source)


def test_binary_generic() -> None:  #57 (line in Coconut source)
    boxes = samples(Box[Maybe[int]])  #58 (line in Coconut source)
    assert [B.decode(Box[Maybe[int]], B.encode(b, Box[Maybe[int]])) for b in boxes] == boxes  #59 (line in Coconut source)
    assert B.decode(Box[Maybe[int]], B.encode(Box(Just(1), [nothing,]))) == Box(Just(1), [nothing,])  #60 (line in Coconut source)
    trees = samples(IntTree)  #61 (line in Coconut source)
    assert [B.decode(IntTree, B.encode(t, IntTree)) for t in trees] == trees  #62 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_binary_generic)  #57 (line in Coconut source)
