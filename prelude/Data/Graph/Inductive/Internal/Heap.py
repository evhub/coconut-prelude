#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdb2762fa

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../../../prelude-source/Data/Graph/Inductive/Internal/Heap.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Graph.Inductive.Internal.Heap: pairing heaps, from keys to values.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

from prelude.base.types import error  #7 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #10 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #10 (line in Coconut source)
class _coconut_union_Heap(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #10 (line in Coconut source)
    """
    data Heap a b = Empty | Node a b [Heap a b]
    -- the least key is at the top. The heaps under it are nested pairs
    --  (heap, (heap, None)), so that merging two heaps takes constant time
    """  #15 (line in Coconut source)
    __slots__ = ()  #10 (line in Coconut source)
    if TYPE_CHECKING:  #10 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Heap[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #10 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Heap[_coconut.typing.Any, _coconut.typing.Any]]]'  #10 (line in Coconut source)
    else:  #10 (line in Coconut source)
        _coconut_union_variants = ('Empty', 'Node')  #10 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Heap'))(_coconut_union_Heap)  #10 (line in Coconut source)
class Empty(_coconut_union_Heap[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.collections.namedtuple("Empty", ()), _coconut.union_variant):  #16 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ()  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)

if TYPE_CHECKING:  #17 (line in Coconut source)
    class _coconut_data_fields_Node(_coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut_typevar_B_0', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #17 (line in Coconut source)
        __match_args__ = ('key', 'val', 'heaps')  #17 (line in Coconut source)
        def __new__(cls, key: '_coconut_typevar_A_0', val: '_coconut_typevar_B_0', heaps: 'T.Any'):  #17 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #17 (line in Coconut source)
        @_coconut.property  #17 (line in Coconut source)
        def key(self) -> '_coconut_typevar_A_0':  #17 (line in Coconut source)
            raise _coconut.NotImplementedError()  #17 (line in Coconut source)
        @_coconut.property  #17 (line in Coconut source)
        def val(self) -> '_coconut_typevar_B_0':  #17 (line in Coconut source)
            raise _coconut.NotImplementedError()  #17 (line in Coconut source)
        @_coconut.property  #17 (line in Coconut source)
        def heaps(self) -> 'T.Any':  #17 (line in Coconut source)
            raise _coconut.NotImplementedError()  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    class _coconut_data_fields_Node(_coconut.typing.NamedTuple("Node", [("key", '_coconut_typevar_A_0'), ("val", '_coconut_typevar_B_0'), ("heaps", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #17 (line in Coconut source)
        __slots__ = ()  #17 (line in Coconut source)
class Node(_coconut_union_Heap[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut_data_fields_Node[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.union_variant):  #17 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('key', 'val', 'heaps')  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        key: _coconut_typevar_A_0  #17 (line in Coconut source)
        val: _coconut_typevar_B_0  #17 (line in Coconut source)
        heaps: T.Any  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, val, heaps,) = _coconut.data_field_getters(3)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'val', 'heaps'))  #17 (line in Coconut source)


#: empty :: Heap a b
if TYPE_CHECKING:  #10 (line in Coconut source)
    Heap = _coconut.typing.Union[Empty[_coconut_typevar_A_0, _coconut_typevar_B_0], Node[_coconut_typevar_A_0, _coconut_typevar_B_0]]  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    _coconut_union_Heap.__union_variants__ = (Empty, Node)  #10 (line in Coconut source)
    _coconut_union_Heap.__union__ = _coconut_union_Heap  #10 (line in Coconut source)
    Heap = _coconut_union_Heap  #10 (line in Coconut source)

empty: Heap[T.Any, T.Any] = Empty()  #21 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #21 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #24 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #24 (line in Coconut source)

def unit(key: _coconut_typevar_A_1, val: _coconut_typevar_B_1) -> Heap[_coconut_typevar_A_1, _coconut_typevar_B_1]:  #24 (line in Coconut source)
    """
    unit :: a -> b -> Heap a b
    """  #27 (line in Coconut source)
    return Node(key, val, None)  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unit)  #24 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #31 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #31 (line in Coconut source)

@_coconut_tco  #31 (line in Coconut source)
def insert(item: (_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_B_2]), heap: Heap[_coconut_typevar_A_2, _coconut_typevar_B_2]) -> Heap[_coconut_typevar_A_2, _coconut_typevar_B_2]:  #31 (line in Coconut source)
    """
    insert :: Ord a => (a, b) -> Heap a b -> Heap a b
    """  #34 (line in Coconut source)
    return _coconut_tail_call_of(merge)(unit(*item), heap)  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #31 (line in Coconut source)


if TYPE_CHECKING:  #38 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #38 (line in Coconut source)
    _coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #38 (line in Coconut source)
    def merge(h: Heap[_coconut_typevar_A_3, _coconut_typevar_B_3], i: Heap[_coconut_typevar_A_3, _coconut_typevar_B_3]) -> Heap[_coconut_typevar_A_3, _coconut_typevar_B_3]:  #38 (line in Coconut source)
        """
    merge :: Ord a => Heap a b -> Heap a b -> Heap a b
    -- for equal keys, that of the second heap comes first
    """  #38 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #38 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(h: Heap[_coconut_typevar_A_3, _coconut_typevar_B_3], i: Heap[_coconut_typevar_A_3, _coconut_typevar_B_3]) -> None:  #38 (line in Coconut source)
        if _coconut.isinstance(i, Empty) or _coconut.isinstance(i, Node):  #38 (line in Coconut source)
            pass  #38 (line in Coconut source)
        else:  #38 (line in Coconut source)
            _coconut.match_unhandled(i)  #38 (line in Coconut source)
            if _coconut.isinstance(h, Empty):  #38 (line in Coconut source)
                pass  #38 (line in Coconut source)
            else:  #38 (line in Coconut source)
                _coconut.match_must_be_total(h)  #38 (line in Coconut source)

else:  #38 (line in Coconut source)
    @_coconut_match_params('0 h, i')  #38 (line in Coconut source)
    def merge(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #38 (line in Coconut source)
        """
    merge :: Ord a => Heap a b -> Heap a b -> Heap a b
    -- for equal keys, that of the second heap comes first
    """  #38 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #38 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #38 (line in Coconut source)

        if TYPE_CHECKING:  #38 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #38 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #38 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #38 (line in Coconut source)
        if not _coconut_match_check_0:  #44 (line in Coconut source)
            if TYPE_CHECKING:  #44 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_sentinel  #44 (line in Coconut source)
                h = _coconut_sentinel  #44 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("h" not in _coconut_match_kwargs):  #44 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_match_args[0]  #44 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #44 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Empty):  #44 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Empty and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, Empty, 'Empty', 0)  #44 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #44 (line in Coconut source)
                        if not _coconut_match_kwargs:  #44 (line in Coconut source)
                            _coconut_match_check_0 = True  #44 (line in Coconut source)
            if _coconut_match_check_0:  #44 (line in Coconut source)
                h = _coconut_match_set_name_h  #44 (line in Coconut source)

                return h  #44 (line in Coconut source)

        if not _coconut_match_check_0:  #45 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #45 (line in Coconut source)
            if TYPE_CHECKING:  #45 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #45 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #45 (line in Coconut source)
                i = _coconut_sentinel  #45 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #45 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #45 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Empty):  #45 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Empty and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, Empty, 'Empty', 0)  #45 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_3  #45 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #45 (line in Coconut source)
                        if not _coconut_match_kwargs:  #45 (line in Coconut source)
                            _coconut_match_check_0 = True  #45 (line in Coconut source)
            if _coconut_match_check_0:  #45 (line in Coconut source)
                i = _coconut_match_set_name_i  #45 (line in Coconut source)

                return i  #45 (line in Coconut source)

        if not _coconut_match_check_0:  #46 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #46 (line in Coconut source)
            if TYPE_CHECKING:  #46 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #46 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #46 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #46 (line in Coconut source)
                _coconut_match_set_name_hs = _coconut_sentinel  #46 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #46 (line in Coconut source)
                _coconut_match_set_name_j = _coconut_sentinel  #46 (line in Coconut source)
                k = _coconut_sentinel  #46 (line in Coconut source)
                x = _coconut_sentinel  #46 (line in Coconut source)
                hs = _coconut_sentinel  #46 (line in Coconut source)
                i = _coconut_sentinel  #46 (line in Coconut source)
                j = _coconut_sentinel  #46 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)):  #46 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #46 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #46 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_5, Node)) and (_coconut.isinstance(_coconut_match_temp_6, Node)):  #46 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is Node and _coconut.len(_coconut_match_temp_5) == 3 else _coconut_match_data_fields(_coconut_match_temp_5, Node, 'Node', 3)  #46 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_6  #46 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Node and _coconut.len(_coconut_match_temp_6) == 3 else _coconut_match_data_fields(_coconut_match_temp_6, Node, 'Node', 3)  #46 (line in Coconut source)
                    if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_8 is not None):  #46 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_7[0]  #46 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7[1]  #46 (line in Coconut source)
                        _coconut_match_set_name_hs = _coconut_match_temp_7[2]  #46 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_match_temp_8[0]  #46 (line in Coconut source)
                        if not _coconut_match_kwargs:  #46 (line in Coconut source)
                            _coconut_match_check_0 = True  #46 (line in Coconut source)
            if _coconut_match_check_0:  #46 (line in Coconut source)
                k = _coconut_match_set_name_k  #46 (line in Coconut source)
                x = _coconut_match_set_name_x  #46 (line in Coconut source)
                hs = _coconut_match_set_name_hs  #46 (line in Coconut source)
                i = _coconut_match_set_name_i  #46 (line in Coconut source)
                j = _coconut_match_set_name_j  #46 (line in Coconut source)
                if k < j:  #46 (line in Coconut source)

                    return Node(k, x, (i, hs))  #46 (line in Coconut source)
                else:  #46 (line in Coconut source)
                    _coconut_match_check_0 = False  #46 (line in Coconut source)

        if not _coconut_match_check_0:  #47 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #47 (line in Coconut source)
            if TYPE_CHECKING:  #47 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #47 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_sentinel  #47 (line in Coconut source)
                _coconut_match_set_name_j = _coconut_sentinel  #47 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #47 (line in Coconut source)
                _coconut_match_set_name_is_ = _coconut_sentinel  #47 (line in Coconut source)
                h = _coconut_sentinel  #47 (line in Coconut source)
                j = _coconut_sentinel  #47 (line in Coconut source)
                y = _coconut_sentinel  #47 (line in Coconut source)
                is_ = _coconut_sentinel  #47 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("h" not in _coconut_match_kwargs):  #47 (line in Coconut source)
                _coconut_match_set_name_h = _coconut_match_args[0]  #47 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #47 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Node):  #47 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Node and _coconut.len(_coconut_match_temp_9) == 3 else _coconut_match_data_fields(_coconut_match_temp_9, Node, 'Node', 3)  #47 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #47 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_match_temp_10[0]  #47 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_10[1]  #47 (line in Coconut source)
                        _coconut_match_set_name_is_ = _coconut_match_temp_10[2]  #47 (line in Coconut source)
                        if not _coconut_match_kwargs:  #47 (line in Coconut source)
                            _coconut_match_check_0 = True  #47 (line in Coconut source)
            if _coconut_match_check_0:  #47 (line in Coconut source)
                h = _coconut_match_set_name_h  #47 (line in Coconut source)
                j = _coconut_match_set_name_j  #47 (line in Coconut source)
                y = _coconut_match_set_name_y  #47 (line in Coconut source)
                is_ = _coconut_match_set_name_is_  #47 (line in Coconut source)

                return Node(j, y, (h, is_))  #47 (line in Coconut source)



        if _coconut_match_check_0 is False:  #38 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def merge[A, B]:', _coconut_match_args, _coconut_match_kwargs)  #38 (line in Coconut source)




_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #50 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #50 (line in Coconut source)

def mergeAll(heaps: _coconut.typing.Iterable[Heap[_coconut_typevar_A_4, _coconut_typevar_B_4]]) -> Heap[_coconut_typevar_A_4, _coconut_typevar_B_4]:  #50 (line in Coconut source)
    """
    mergeAll :: Ord a => [Heap a b] -> Heap a b
    -- merges them in pairs, and then the results from the last to the first
    """  #54 (line in Coconut source)
    _coconut_where_hs_0 = tuple(heaps)  #56 (line in Coconut source)
    _coconut_where_pairs_0 = [merge(h, i) for h, i in zip(_coconut_where_hs_0[::2], _coconut_where_hs_0[1::2])] + ([_coconut_where_hs_0[-1],] if len(_coconut_where_hs_0) % 2 else [])  #57 (line in Coconut source)


    return reduce(lambda rest, h: merge(h, rest), _coconut_where_pairs_0[::-1], empty)  #55 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeAll)  #50 (line in Coconut source)


def isEmpty(heap: Heap[T.Any, T.Any]) -> bool:  #60 (line in Coconut source)
    """
    isEmpty :: Heap a b -> Bool
    """  #63 (line in Coconut source)
    return (isinstance)(heap, Empty)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmpty)  #60 (line in Coconut source)


if TYPE_CHECKING:  #67 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #67 (line in Coconut source)
    _coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #67 (line in Coconut source)
    @_coconut_tco  #67 (line in Coconut source)
    def findMin(heap: Heap[_coconut_typevar_A_5, _coconut_typevar_B_5]) -> (_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut_typevar_B_5]):  #67 (line in Coconut source)
        """
    findMin :: Heap a b -> (a, b)
    """  #67 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #67 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(heap: Heap[_coconut_typevar_A_5, _coconut_typevar_B_5]) -> None:  #67 (line in Coconut source)
        if _coconut.isinstance(heap, Empty) or _coconut.isinstance(heap, Node):  #67 (line in Coconut source)
            pass  #67 (line in Coconut source)
        else:  #67 (line in Coconut source)
            _coconut.match_must_be_total(heap)  #67 (line in Coconut source)

else:  #67 (line in Coconut source)
    @_coconut_tco  #67 (line in Coconut source)
    @_coconut_match_params('1 heap')  #70 (line in Coconut source)
    def findMin(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #67 (line in Coconut source)
        """
    findMin :: Heap a b -> (a, b)
    """  #67 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #67 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #67 (line in Coconut source)

        if TYPE_CHECKING:  #67 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #67 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #67 (line in Coconut source)
        if not _coconut_match_check_1:  #72 (line in Coconut source)
            if _coconut_match_args_len == 1:  #72 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #72 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Empty):  #72 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is Empty and _coconut.len(_coconut_match_temp_11) == 0 else _coconut_match_data_fields(_coconut_match_temp_11, Empty, 'Empty', 0)  #72 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #72 (line in Coconut source)
                        if not _coconut_match_kwargs:  #72 (line in Coconut source)
                            _coconut_match_check_1 = True  #72 (line in Coconut source)
            if _coconut_match_check_1:  #72 (line in Coconut source)

                return _coconut_tail_call_of(error)("Heap.findMin: empty heap")  #72 (line in Coconut source)

        if not _coconut_match_check_1:  #73 (line in Coconut source)
            if TYPE_CHECKING:  #73 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #73 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #73 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #73 (line in Coconut source)
                k = _coconut_sentinel  #73 (line in Coconut source)
                x = _coconut_sentinel  #73 (line in Coconut source)
            if _coconut_match_args_len == 1:  #73 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #73 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Node):  #73 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is Node and _coconut.len(_coconut_match_temp_13) == 3 else _coconut_match_data_fields(_coconut_match_temp_13, Node, 'Node', 3)  #73 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #73 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_14[0]  #73 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_14[1]  #73 (line in Coconut source)
                        if not _coconut_match_kwargs:  #73 (line in Coconut source)
                            _coconut_match_check_1 = True  #73 (line in Coconut source)
            if _coconut_match_check_1:  #73 (line in Coconut source)
                k = _coconut_match_set_name_k  #73 (line in Coconut source)
                x = _coconut_match_set_name_x  #73 (line in Coconut source)

                return (k, x)  #73 (line in Coconut source)



        if _coconut_match_check_1 is False:  #67 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def findMin[A, B]:', _coconut_match_args, _coconut_match_kwargs)  #67 (line in Coconut source)




if TYPE_CHECKING:  #76 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #76 (line in Coconut source)
    _coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #76 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    def deleteMin(heap: Heap[_coconut_typevar_A_6, _coconut_typevar_B_6]) -> Heap[_coconut_typevar_A_6, _coconut_typevar_B_6]:  #76 (line in Coconut source)
        """
    deleteMin :: Ord a => Heap a b -> Heap a b
    """  #76 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #76 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(heap: Heap[_coconut_typevar_A_6, _coconut_typevar_B_6]) -> None:  #76 (line in Coconut source)
        if _coconut.isinstance(heap, Empty) or _coconut.isinstance(heap, Node):  #76 (line in Coconut source)
            pass  #76 (line in Coconut source)
        else:  #76 (line in Coconut source)
            _coconut.match_must_be_total(heap)  #76 (line in Coconut source)

else:  #76 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    @_coconut_match_params('1 heap')  #79 (line in Coconut source)
    def deleteMin(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #76 (line in Coconut source)
        """
    deleteMin :: Ord a => Heap a b -> Heap a b
    """  #76 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #76 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #76 (line in Coconut source)

        if TYPE_CHECKING:  #76 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #76 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #76 (line in Coconut source)
        if not _coconut_match_check_2:  #81 (line in Coconut source)
            if _coconut_match_args_len == 1:  #81 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #81 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Empty):  #81 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is Empty and _coconut.len(_coconut_match_temp_15) == 0 else _coconut_match_data_fields(_coconut_match_temp_15, Empty, 'Empty', 0)  #81 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #81 (line in Coconut source)
                        if not _coconut_match_kwargs:  #81 (line in Coconut source)
                            _coconut_match_check_2 = True  #81 (line in Coconut source)
            if _coconut_match_check_2:  #81 (line in Coconut source)

                return empty  #81 (line in Coconut source)

        if not _coconut_match_check_2:  #82 (line in Coconut source)
            if TYPE_CHECKING:  #82 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #82 (line in Coconut source)
                _coconut_match_set_name_hs = _coconut_sentinel  #82 (line in Coconut source)
                hs = _coconut_sentinel  #82 (line in Coconut source)
            if _coconut_match_args_len == 1:  #82 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #82 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Node):  #82 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is Node and _coconut.len(_coconut_match_temp_17) == 3 else _coconut_match_data_fields(_coconut_match_temp_17, Node, 'Node', 3)  #82 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #82 (line in Coconut source)
                        _coconut_match_set_name_hs = _coconut_match_temp_18[2]  #82 (line in Coconut source)
                        if not _coconut_match_kwargs:  #82 (line in Coconut source)
                            _coconut_match_check_2 = True  #82 (line in Coconut source)
            if _coconut_match_check_2:  #82 (line in Coconut source)
                hs = _coconut_match_set_name_hs  #82 (line in Coconut source)

                return _coconut_tail_call_of(mergeAll)(unfold(ident, hs))  #82 (line in Coconut source)



        if _coconut_match_check_2 is False:  #76 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def deleteMin[A, B]:', _coconut_match_args, _coconut_match_kwargs)  #76 (line in Coconut source)




_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #85 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #85 (line in Coconut source)

def splitMin(heap: Heap[_coconut_typevar_A_7, _coconut_typevar_B_7]) -> (_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut_typevar_B_7, Heap[_coconut_typevar_A_7, _coconut_typevar_B_7]]):  #85 (line in Coconut source)
    """
    splitMin :: Ord a => Heap a b -> (a, b, Heap a b)
    """  #88 (line in Coconut source)
    return (*findMin(heap), deleteMin(heap))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitMin)  #85 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #92 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #92 (line in Coconut source)

def build(items: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_8, _coconut_typevar_B_8])]) -> Heap[_coconut_typevar_A_8, _coconut_typevar_B_8]:  #92 (line in Coconut source)
    """
    build :: Ord a => [(a, b)] -> Heap a b
    """  #95 (line in Coconut source)
    return reduce(lambda heap, item: insert(item, heap), items[::-1], empty)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(build)  #92 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #99 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #99 (line in Coconut source)

def toList(heap: Heap[_coconut_typevar_A_9, _coconut_typevar_B_9]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_9, _coconut_typevar_B_9])]:  #99 (line in Coconut source)
    """
    toList :: Ord a => Heap a b -> [(a, b)]
    -- in order
    """  #103 (line in Coconut source)
    return (list)(unfold((lambda h: None if isEmpty(h) else (findMin(h), deleteMin(h))), heap))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #99 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #107 (line in Coconut source)

def heapsort(xs: _coconut.typing.Sequence[_coconut_typevar_A_10]) -> T.List[_coconut_typevar_A_10]:  #107 (line in Coconut source)
    """
    heapsort :: Ord a => [a] -> [a]
    """  #110 (line in Coconut source)
    return [k for k, _ in toList(build([(x, x) for x in xs]))]  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(heapsort)  #107 (line in Coconut source)


__all__ = [  #114 (line in Coconut source)
    "Empty",  #115 (line in Coconut source)
    "Node",  #116 (line in Coconut source)
    "Heap",  #117 (line in Coconut source)
    "empty",  #118 (line in Coconut source)
    "unit",  #119 (line in Coconut source)
    "insert",  #120 (line in Coconut source)
    "merge",  #121 (line in Coconut source)
    "mergeAll",  #122 (line in Coconut source)
    "isEmpty",  #123 (line in Coconut source)
    "findMin",  #124 (line in Coconut source)
    "deleteMin",  #125 (line in Coconut source)
    "splitMin",  #126 (line in Coconut source)
    "build",  #127 (line in Coconut source)
    "toList",  #128 (line in Coconut source)
    "heapsort"]  #129 (line in Coconut source)
