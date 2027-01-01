#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6ee316b1

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../../prelude-source/Data/Graph/Inductive/Internal/Heap.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Graph.Inductive.Internal.Heap: pairing heaps, from keys to values.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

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
if not TYPE_CHECKING: _coconut_union_Heap = _coconut.class_named(_coconut_py_str('Heap'))(_coconut_union_Heap)  #10 (line in Coconut source)
class Empty(_coconut_union_Heap[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.collections.namedtuple("Empty", ()), _coconut.union_variant):  #16 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ()  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #16 (line in Coconut source)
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
    class _coconut_data_fields_Node(_coconut.NamedTuple("Node", [("key", '_coconut_typevar_A_0'), ("val", '_coconut_typevar_B_0'), ("heaps", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #17 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        key: _coconut_typevar_A_0  #17 (line in Coconut source)
        val: _coconut_typevar_B_0  #17 (line in Coconut source)
        heaps: T.Any  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, val, heaps,) = _coconut.data_field_getters(3)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'val', 'heaps'))  #17 (line in Coconut source)


#: empty :: Heap a b
if TYPE_CHECKING:  #10 (line in Coconut source)
    Heap: _coconut.typing.TypeAlias = _coconut.typing.Union[Empty[_coconut_typevar_A_0, _coconut_typevar_B_0], Node[_coconut_typevar_A_0, _coconut_typevar_B_0]]  #10 (line in Coconut source)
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

@_coconut_tco  #34 (line in Coconut source)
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

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #38 (line in Coconut source)
            if _coconut.isinstance(i, Empty) or _coconut.isinstance(i, Node):  #38 (line in Coconut source)
                pass  #38 (line in Coconut source)
            else:  #38 (line in Coconut source)
                _coconut.match_unhandled(i)  #38 (line in Coconut source)
                if _coconut.isinstance(h, Empty):  #38 (line in Coconut source)
                    pass  #38 (line in Coconut source)
                else:  #38 (line in Coconut source)
                    _coconut.match_must_be_total(h)  #38 (line in Coconut source)
        if _coconut.isinstance(i, Empty):  #44 (line in Coconut source)
            return h  #44 (line in Coconut source)
        if _coconut.isinstance(h, Empty):  #45 (line in Coconut source)
            return i  #45 (line in Coconut source)
        if _coconut.isinstance(h, Node) and _coconut.isinstance(i, Node):  # type: ignore  #46 (line in Coconut source)
            k = h.key  # type: ignore  #46 (line in Coconut source)
            x = h.val  # type: ignore  #46 (line in Coconut source)
            hs = h.heaps  # type: ignore  #46 (line in Coconut source)
            _coconut_case_j_0 = i.key  # type: ignore  #46 (line in Coconut source)
            _coconut_case_i_0 = i  # type: ignore  #46 (line in Coconut source)
            if k < _coconut_case_j_0:  # type: ignore  #46 (line in Coconut source)
                return Node(k, x, (_coconut_case_i_0, hs))  # type: ignore  #46 (line in Coconut source)
        if _coconut.isinstance(i, Node):  #47 (line in Coconut source)
            _coconut_case_j_1 = i.key  #47 (line in Coconut source)
            y = i.val  #47 (line in Coconut source)
            is_ = i.heaps  #47 (line in Coconut source)
            return Node(_coconut_case_j_1, y, (h, is_))  #47 (line in Coconut source)


        raise _coconut.NotImplementedError  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    @_coconut_match_params('0 h, i')  #38 (line in Coconut source)
    def merge(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #38 (line in Coconut source)
        """
    merge :: Ord a => Heap a b -> Heap a b -> Heap a b
    -- for equal keys, that of the second heap comes first
    """  #38 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #38 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #38 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #38 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #38 (line in Coconut source)
        if not _coconut_match_check_0:  #44 (line in Coconut source)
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

        if not _coconut_match_check_0:  # type: ignore  #46 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #46 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)):  # type: ignore  #46 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  # type: ignore  #46 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  # type: ignore  #46 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_5, Node)) and (_coconut.isinstance(_coconut_match_temp_6, Node)):  # type: ignore  #46 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is Node and _coconut.len(_coconut_match_temp_5) == 3 else _coconut_match_data_fields(_coconut_match_temp_5, Node, 'Node', 3)  # type: ignore  #46 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_6  # type: ignore  #46 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Node and _coconut.len(_coconut_match_temp_6) == 3 else _coconut_match_data_fields(_coconut_match_temp_6, Node, 'Node', 3)  # type: ignore  #46 (line in Coconut source)
                    if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_8 is not None):  # type: ignore  #46 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_7[0]  # type: ignore  #46 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7[1]  # type: ignore  #46 (line in Coconut source)
                        _coconut_match_set_name_hs = _coconut_match_temp_7[2]  # type: ignore  #46 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_match_temp_8[0]  # type: ignore  #46 (line in Coconut source)
                        if not _coconut_match_kwargs:  # type: ignore  #46 (line in Coconut source)
                            _coconut_match_check_0 = True  # type: ignore  #46 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #46 (line in Coconut source)
                k = _coconut_match_set_name_k  # type: ignore  #46 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #46 (line in Coconut source)
                hs = _coconut_match_set_name_hs  # type: ignore  #46 (line in Coconut source)
                i = _coconut_match_set_name_i  # type: ignore  #46 (line in Coconut source)
                j = _coconut_match_set_name_j  # type: ignore  #46 (line in Coconut source)
                if k < j:  # type: ignore  #46 (line in Coconut source)

                    return Node(k, x, (i, hs))  # type: ignore  #46 (line in Coconut source)
                else:  # type: ignore  #46 (line in Coconut source)
                    _coconut_match_check_0 = False  # type: ignore  #46 (line in Coconut source)

        if not _coconut_match_check_0:  #47 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #47 (line in Coconut source)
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
            raise _coconut_FunctionMatchError('case def merge[A, B]', _coconut_match_args, _coconut_match_kwargs)  #38 (line in Coconut source)




_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #50 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #50 (line in Coconut source)

def mergeAll(heaps: _coconut.typing.Iterable[Heap[_coconut_typevar_A_4, _coconut_typevar_B_4]]) -> Heap[_coconut_typevar_A_4, _coconut_typevar_B_4]:  #50 (line in Coconut source)
    """
    mergeAll :: Ord a => [Heap a b] -> Heap a b
    -- merges them in pairs, and then the results from the last to the first
    """  #54 (line in Coconut source)
    _coconut_where_hs_0 = tuple(heaps)  #56 (line in Coconut source)
    _coconut_where_pairs_0 = [merge(h, i) for h, i in zip(_coconut_where_hs_0[::2], _coconut_where_hs_0[1::2])] + (  #57 (line in Coconut source)
        [_coconut_where_hs_0[-1],] if len(_coconut_where_hs_0) % 2 else [])  #58 (line in Coconut source)


    return reduce(lambda rest, h: merge(h, rest), _coconut_where_pairs_0[::-1], empty)  #55 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeAll)  #50 (line in Coconut source)


def isEmpty(heap: Heap[T.Any, T.Any]) -> bool:  #62 (line in Coconut source)
    """
    isEmpty :: Heap a b -> Bool
    """  #65 (line in Coconut source)
    return (_coconut.isinstance)(heap, Empty)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmpty)  #62 (line in Coconut source)


if TYPE_CHECKING:  #69 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #69 (line in Coconut source)
    _coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #69 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    def findMin(heap: Heap[_coconut_typevar_A_5, _coconut_typevar_B_5]) -> (_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut_typevar_B_5]):  #69 (line in Coconut source)
        """
    findMin :: Heap a b -> (a, b)
    """  #69 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #69 (line in Coconut source)
            if _coconut.isinstance(heap, Empty) or _coconut.isinstance(heap, Node):  #69 (line in Coconut source)
                pass  #69 (line in Coconut source)
            else:  #69 (line in Coconut source)
                _coconut.match_must_be_total(heap)  #69 (line in Coconut source)
        if _coconut.isinstance(heap, Empty):  #74 (line in Coconut source)
            return error("Heap.findMin: empty heap")  #74 (line in Coconut source)
        if _coconut.isinstance(heap, Node):  #75 (line in Coconut source)
            k = heap.key  #75 (line in Coconut source)
            x = heap.val  #75 (line in Coconut source)
            return (k, x)  #75 (line in Coconut source)


        raise _coconut.NotImplementedError  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    @_coconut_match_params('1 heap')  #69 (line in Coconut source)
    def findMin(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #69 (line in Coconut source)
        """
    findMin :: Heap a b -> (a, b)
    """  #69 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #69 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #69 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #69 (line in Coconut source)
        if not _coconut_match_check_1:  #74 (line in Coconut source)
            if _coconut_match_args_len == 1:  #74 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #74 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Empty):  #74 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is Empty and _coconut.len(_coconut_match_temp_11) == 0 else _coconut_match_data_fields(_coconut_match_temp_11, Empty, 'Empty', 0)  #74 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #74 (line in Coconut source)
                        if not _coconut_match_kwargs:  #74 (line in Coconut source)
                            _coconut_match_check_1 = True  #74 (line in Coconut source)
            if _coconut_match_check_1:  #74 (line in Coconut source)

                return _coconut_tail_call_of(error)("Heap.findMin: empty heap")  #74 (line in Coconut source)

        if not _coconut_match_check_1:  #75 (line in Coconut source)
            if _coconut_match_args_len == 1:  #75 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #75 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Node):  #75 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is Node and _coconut.len(_coconut_match_temp_13) == 3 else _coconut_match_data_fields(_coconut_match_temp_13, Node, 'Node', 3)  #75 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #75 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_14[0]  #75 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_14[1]  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_1 = True  #75 (line in Coconut source)
            if _coconut_match_check_1:  #75 (line in Coconut source)
                k = _coconut_match_set_name_k  #75 (line in Coconut source)
                x = _coconut_match_set_name_x  #75 (line in Coconut source)

                return (k, x)  #75 (line in Coconut source)



        if _coconut_match_check_1 is False:  #69 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def findMin[A, B]', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)




if TYPE_CHECKING:  #78 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #78 (line in Coconut source)
    _coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #78 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    def deleteMin(heap: Heap[_coconut_typevar_A_6, _coconut_typevar_B_6]) -> Heap[_coconut_typevar_A_6, _coconut_typevar_B_6]:  #78 (line in Coconut source)
        """
    deleteMin :: Ord a => Heap a b -> Heap a b
    """  #78 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #78 (line in Coconut source)
            if _coconut.isinstance(heap, Empty) or _coconut.isinstance(heap, Node):  #78 (line in Coconut source)
                pass  #78 (line in Coconut source)
            else:  #78 (line in Coconut source)
                _coconut.match_must_be_total(heap)  #78 (line in Coconut source)
        if _coconut.isinstance(heap, Empty):  #83 (line in Coconut source)
            return empty  #83 (line in Coconut source)
        if _coconut.isinstance(heap, Node):  #84 (line in Coconut source)
            hs = heap.heaps  #84 (line in Coconut source)
            return mergeAll(unfold(ident, hs))  #84 (line in Coconut source)


        raise _coconut.NotImplementedError  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    @_coconut_match_params('1 heap')  #78 (line in Coconut source)
    def deleteMin(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #78 (line in Coconut source)
        """
    deleteMin :: Ord a => Heap a b -> Heap a b
    """  #78 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #78 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #78 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
        if not _coconut_match_check_2:  #83 (line in Coconut source)
            if _coconut_match_args_len == 1:  #83 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #83 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Empty):  #83 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is Empty and _coconut.len(_coconut_match_temp_15) == 0 else _coconut_match_data_fields(_coconut_match_temp_15, Empty, 'Empty', 0)  #83 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_2 = True  #83 (line in Coconut source)
            if _coconut_match_check_2:  #83 (line in Coconut source)

                return empty  #83 (line in Coconut source)

        if not _coconut_match_check_2:  #84 (line in Coconut source)
            if _coconut_match_args_len == 1:  #84 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #84 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Node):  #84 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is Node and _coconut.len(_coconut_match_temp_17) == 3 else _coconut_match_data_fields(_coconut_match_temp_17, Node, 'Node', 3)  #84 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #84 (line in Coconut source)
                        _coconut_match_set_name_hs = _coconut_match_temp_18[2]  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_2 = True  #84 (line in Coconut source)
            if _coconut_match_check_2:  #84 (line in Coconut source)
                hs = _coconut_match_set_name_hs  #84 (line in Coconut source)

                return _coconut_tail_call_of(mergeAll)(unfold(ident, hs))  #84 (line in Coconut source)



        if _coconut_match_check_2 is False:  #78 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def deleteMin[A, B]', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)




_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #87 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #87 (line in Coconut source)

def splitMin(heap: Heap[_coconut_typevar_A_7, _coconut_typevar_B_7]) -> (_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut_typevar_B_7, Heap[_coconut_typevar_A_7, _coconut_typevar_B_7]]):  #87 (line in Coconut source)
    """
    splitMin :: Ord a => Heap a b -> (a, b, Heap a b)
    """  #90 (line in Coconut source)
    return (*findMin(heap), deleteMin(heap))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitMin)  #87 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #94 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #94 (line in Coconut source)

def build(items: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_8, _coconut_typevar_B_8])]) -> Heap[_coconut_typevar_A_8, _coconut_typevar_B_8]:  #94 (line in Coconut source)
    """
    build :: Ord a => [(a, b)] -> Heap a b
    """  #97 (line in Coconut source)
    return reduce(lambda heap, item: insert(item, heap), items[::-1], empty)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(build)  #94 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #101 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #101 (line in Coconut source)

def toList(heap: Heap[_coconut_typevar_A_9, _coconut_typevar_B_9]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_9, _coconut_typevar_B_9])]:  #101 (line in Coconut source)
    """
    toList :: Ord a => Heap a b -> [(a, b)]
    -- in order
    """  #105 (line in Coconut source)
    return (list)(unfold((lambda h: None if isEmpty(h) else (findMin(h), deleteMin(h))), heap))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #101 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #109 (line in Coconut source)

def heapsort(xs: _coconut.typing.Sequence[_coconut_typevar_A_10]) -> T.List[_coconut_typevar_A_10]:  #109 (line in Coconut source)
    """
    heapsort :: Ord a => [a] -> [a]
    """  #112 (line in Coconut source)
    return [k for k, _ in toList(build([(x, x) for x in xs]))]  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(heapsort)  #109 (line in Coconut source)


__all__ = [  #116 (line in Coconut source)
    "Empty",  #117 (line in Coconut source)
    "Node",  #118 (line in Coconut source)
    "Heap",  #119 (line in Coconut source)
    "empty",  #120 (line in Coconut source)
    "unit",  #121 (line in Coconut source)
    "insert",  #122 (line in Coconut source)
    "merge",  #123 (line in Coconut source)
    "mergeAll",  #124 (line in Coconut source)
    "isEmpty",  #125 (line in Coconut source)
    "findMin",  #126 (line in Coconut source)
    "deleteMin",  #127 (line in Coconut source)
    "splitMin",  #128 (line in Coconut source)
    "build",  #129 (line in Coconut source)
    "toList",  #130 (line in Coconut source)
    "heapsort"]  #131 (line in Coconut source)
