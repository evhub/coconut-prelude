#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1baef4e3

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Network/Control/LRUCache.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Control.LRUCache (the network-control package): a cache of so many
things, which forgets whatever was used the longest ago. Import it qualified.

    (
        LRUCache.empty(2)
        |> LRUCache.insert$("a", 1)
        |> LRUCache.insert$("b", 2)
        |> LRUCache.insert$("c", 3)
        |> LRUCache.lookup$("a")
    ) == nothing
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



from prelude.base.do_notation import do  #14 (line in Coconut source)
from prelude.base.io import IO  #15 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Nothing  #16 (line in Coconut source)
from prelude.base.types import Unit  #16 (line in Coconut source)
from prelude.base.types import maybe  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.Data import OrdPSQ as _PSQ  #17 (line in Coconut source)
from prelude.Data.IORef import IORef  #18 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #18 (line in Coconut source)
from prelude.Data.IORef import newIORef  #18 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #21 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #21 (line in Coconut source)
if TYPE_CHECKING:  #21 (line in Coconut source)
    class _coconut_data_fields_LRUCache(_coconut.typing.Tuple['int', 'int', '_PSQ.OrdPSQ[_coconut_typevar_K_0, int, _coconut_typevar_V_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_V_0]):  #21 (line in Coconut source)
        __match_args__ = ('lcLimit', 'lcTick', 'lcQueue')  #21 (line in Coconut source)
        def __new__(cls,  #21 (line in Coconut source)
            lcLimit: 'int',  #22 (line in Coconut source)
            lcTick: 'int',  #23 (line in Coconut source)
            lcQueue: '_PSQ.OrdPSQ[_coconut_typevar_K_0, int, _coconut_typevar_V_0]'):  #24 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def lcLimit(self) -> 'int':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def lcTick(self) -> 'int':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def lcQueue(self) -> '_PSQ.OrdPSQ[_coconut_typevar_K_0, int, _coconut_typevar_V_0]':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    class _coconut_data_fields_LRUCache(_coconut.NamedTuple("LRUCache", [("lcLimit", 'int'), ("lcTick", 'int'), ("lcQueue", '_PSQ.OrdPSQ[_coconut_typevar_K_0, int, _coconut_typevar_V_0]')]), _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_V_0]):  #21 (line in Coconut source)
        __slots__ = ()  #21 (line in Coconut source)
class LRUCache(_coconut_data_fields_LRUCache[_coconut_typevar_K_0, _coconut_typevar_V_0], _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_V_0]):  #21 (line in Coconut source)
    """
    data LRUCache k v
    """  #28 (line in Coconut source)


    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('lcLimit', 'lcTick', 'lcQueue')  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        lcLimit: int  #21 (line in Coconut source)
        lcTick: int  #21 (line in Coconut source)
        lcQueue: _PSQ.OrdPSQ[_coconut_typevar_K_0, int, _coconut_typevar_V_0]  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lcLimit, lcTick, lcQueue,) = _coconut.data_field_getters(3)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lcLimit', 'lcTick', 'lcQueue'))  #21 (line in Coconut source)

def empty(capacity: int) -> LRUCache:  #31 (line in Coconut source)
    """
    empty :: Int -> LRUCache k v
    """  #34 (line in Coconut source)
    return LRUCache(capacity, 0, _PSQ.empty)  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(empty)  #31 (line in Coconut source)


_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #38 (line in Coconut source)
_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #38 (line in Coconut source)

@_coconut_tco  #38 (line in Coconut source)
def _trimmed(cache: LRUCache[_coconut_typevar_K_1, _coconut_typevar_V_1]) -> LRUCache[_coconut_typevar_K_1, _coconut_typevar_V_1]:  #38 (line in Coconut source)
    if _PSQ.size(cache.lcQueue) > cache.lcLimit:  #40 (line in Coconut source)
        return _coconut_tail_call_of(cache._replace)(lcQueue=_PSQ.deleteMin(cache.lcQueue))  #39 (line in Coconut source)
    return cache  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_trimmed)  #38 (line in Coconut source)


_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #45 (line in Coconut source)
_coconut_typevar_V_2 = _coconut.typing.TypeVar("_coconut_typevar_V_2", infer_variance=True)  #45 (line in Coconut source)

@_coconut_tco  #48 (line in Coconut source)
def insert(key: _coconut_typevar_K_2, x: _coconut_typevar_V_2, cache: LRUCache[_coconut_typevar_K_2, _coconut_typevar_V_2]) -> LRUCache[_coconut_typevar_K_2, _coconut_typevar_V_2]:  #45 (line in Coconut source)
    """
    insert :: Ord k => k -> v -> LRUCache k v -> LRUCache k v
    """  #48 (line in Coconut source)
    return _coconut_tail_call_of(_trimmed)(cache._replace(  #49 (line in Coconut source)
        lcTick=cache.lcTick + 1, lcQueue=_PSQ.insert(key, cache.lcTick, x, cache.lcQueue)))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #45 (line in Coconut source)


_coconut_typevar_K_3 = _coconut.typing.TypeVar("_coconut_typevar_K_3", infer_variance=True)  #54 (line in Coconut source)
_coconut_typevar_V_3 = _coconut.typing.TypeVar("_coconut_typevar_V_3", infer_variance=True)  #54 (line in Coconut source)

@_coconut_tco  #57 (line in Coconut source)
def delete(key: _coconut_typevar_K_3, cache: LRUCache[_coconut_typevar_K_3, _coconut_typevar_V_3]) -> LRUCache[_coconut_typevar_K_3, _coconut_typevar_V_3]:  #54 (line in Coconut source)
    """
    delete :: Ord k => k -> LRUCache k v -> LRUCache k v
    """  #57 (line in Coconut source)
    return _coconut_tail_call_of(cache._replace)(lcQueue=_PSQ.delete(key, cache.lcQueue))  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #54 (line in Coconut source)


_coconut_typevar_K_4 = _coconut.typing.TypeVar("_coconut_typevar_K_4", infer_variance=True)  #61 (line in Coconut source)
_coconut_typevar_V_4 = _coconut.typing.TypeVar("_coconut_typevar_V_4", infer_variance=True)  #61 (line in Coconut source)

@_coconut_tco  #65 (line in Coconut source)
def lookup(key: _coconut_typevar_K_4, cache: LRUCache[_coconut_typevar_K_4, _coconut_typevar_V_4]) -> Maybe[_coconut_typevar_V_4]:  #61 (line in Coconut source)
    """
    lookup :: Ord k => k -> LRUCache k v -> Maybe v
    -- without counting as using it
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(_PSQ.lookup(key, cache.lcQueue).__fmap__)(_coconut.operator.itemgetter((1)))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #61 (line in Coconut source)


_coconut_typevar_K_5 = _coconut.typing.TypeVar("_coconut_typevar_K_5", infer_variance=True)  #69 (line in Coconut source)
_coconut_typevar_V_5 = _coconut.typing.TypeVar("_coconut_typevar_V_5", infer_variance=True)  #69 (line in Coconut source)

@_coconut_tco  #72 (line in Coconut source)
def lookup_(key: _coconut_typevar_K_5, cache: LRUCache[_coconut_typevar_K_5, _coconut_typevar_V_5]) -> Maybe[(_coconut.typing.Tuple[_coconut_typevar_V_5, LRUCache[_coconut_typevar_K_5, _coconut_typevar_V_5]])]:  #69 (line in Coconut source)
    """
    lookup' :: Ord k => k -> LRUCache k v -> Maybe (v, LRUCache k v)
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(lookup(key, cache).__fmap__)(lambda x: (x, insert(key, x, cache)))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup_)  #69 (line in Coconut source)


_coconut_typevar_K_6 = _coconut.typing.TypeVar("_coconut_typevar_K_6", infer_variance=True)  #76 (line in Coconut source)
_coconut_typevar_V_6 = _coconut.typing.TypeVar("_coconut_typevar_V_6", infer_variance=True)  #76 (line in Coconut source)
if TYPE_CHECKING:  #76 (line in Coconut source)
    class _coconut_data_fields_LRUCacheRef(_coconut.typing.Tuple['IORef[LRUCache[_coconut_typevar_K_6, _coconut_typevar_V_6]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_6, _coconut_typevar_V_6]):  #76 (line in Coconut source)
        __match_args__ = ('ref',)  #76 (line in Coconut source)
        def __new__(cls, ref: 'IORef[LRUCache[_coconut_typevar_K_6, _coconut_typevar_V_6]]'):  #76 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #76 (line in Coconut source)
        @_coconut.property  #76 (line in Coconut source)
        def ref(self) -> 'IORef[LRUCache[_coconut_typevar_K_6, _coconut_typevar_V_6]]':  #76 (line in Coconut source)
            raise _coconut.NotImplementedError()  #76 (line in Coconut source)
else:  #76 (line in Coconut source)
    class _coconut_data_fields_LRUCacheRef(_coconut.NamedTuple("LRUCacheRef", [("ref", 'IORef[LRUCache[_coconut_typevar_K_6, _coconut_typevar_V_6]]')]), _coconut.typing.Generic[_coconut_typevar_K_6, _coconut_typevar_V_6]):  #76 (line in Coconut source)
        __slots__ = ()  #76 (line in Coconut source)
class LRUCacheRef(_coconut_data_fields_LRUCacheRef[_coconut_typevar_K_6, _coconut_typevar_V_6], _coconut.typing.Generic[_coconut_typevar_K_6, _coconut_typevar_V_6]):  #76 (line in Coconut source)
    """
    newtype LRUCacheRef k v
    """  #79 (line in Coconut source)


    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('ref',)  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        ref: IORef[LRUCache[_coconut_typevar_K_6, _coconut_typevar_V_6]]  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref,) = _coconut.data_field_getters(1)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref',))  #76 (line in Coconut source)

@_coconut_tco  #82 (line in Coconut source)
def newLRUCacheRef(capacity: int) -> IO[LRUCacheRef]:  #82 (line in Coconut source)
    """
    newLRUCacheRef :: Int -> IO (LRUCacheRef k v)
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(newIORef(empty(capacity)).__fmap__)(LRUCacheRef)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newLRUCacheRef)  #82 (line in Coconut source)


_coconut_typevar_K_7 = _coconut.typing.TypeVar("_coconut_typevar_K_7", infer_variance=True)  #90 (line in Coconut source)
_coconut_typevar_V_7 = _coconut.typing.TypeVar("_coconut_typevar_V_7", infer_variance=True)  #90 (line in Coconut source)

@do  #89 (line in Coconut source)
@_coconut_lazy_annotated  #90 (line in Coconut source)
async def cached(cache: LRUCacheRef[_coconut_typevar_K_7, _coconut_typevar_V_7], key: _coconut_typevar_K_7, action: IO[_coconut_typevar_V_7]) -> IO[(_coconut.typing.Tuple[_coconut_typevar_V_7, bool])]:  #90 (line in Coconut source)
    """
    cached :: Ord k => LRUCacheRef k v -> k -> IO v -> IO (v, Bool)
    -- with whether it was there already
    """  #94 (line in Coconut source)
    found = await cached_(cache, key)  #95 (line in Coconut source)
    _coconut_case_match_to_0 = found  #96 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #97 (line in Coconut source)
    if TYPE_CHECKING:  #97 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #97 (line in Coconut source)
        _coconut_match_set_name_known = _coconut.unmatched  #97 (line in Coconut source)
        known = _coconut.unmatched  #97 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #97 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #97 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #97 (line in Coconut source)
            _coconut_match_set_name_known = _coconut_match_temp_0[0]  #97 (line in Coconut source)
            _coconut_case_match_check_0 = True  #97 (line in Coconut source)
    if _coconut_case_match_check_0:  #97 (line in Coconut source)
        known = _coconut_match_set_name_known  #97 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #97 (line in Coconut source)
        return IO.__pure__((known, True))  #98 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #99 (line in Coconut source)
        if TYPE_CHECKING:  #99 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #99 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #99 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #99 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #99 (line in Coconut source)
                _coconut_case_match_check_0 = True  #99 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #99 (line in Coconut source)
            x = await action  #100 (line in Coconut source)
            await atomicModifyIORef(cache.ref, lambda now: (insert(key, x, now), ()))  #101 (line in Coconut source)
            return IO.__pure__((x, False))  #102 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #96 (line in Coconut source)
        if TYPE_CHECKING:  #96 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #96 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #96 (line in Coconut source)
                _coconut.match_already_handled()  #96 (line in Coconut source)
            else:  #96 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #96 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #96 (line in Coconut source)
            assert not _coconut.isinstance(found, (_coconut.unhandled_data_type(Just, 1)[0] or Just, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing))  #96 (line in Coconut source)


_coconut_typevar_K_8 = _coconut.typing.TypeVar("_coconut_typevar_K_8", infer_variance=True)  #105 (line in Coconut source)
_coconut_typevar_V_8 = _coconut.typing.TypeVar("_coconut_typevar_V_8", infer_variance=True)  #105 (line in Coconut source)

@_coconut_tco  #108 (line in Coconut source)
def cached_(cache: LRUCacheRef[_coconut_typevar_K_8, _coconut_typevar_V_8], key: _coconut_typevar_K_8) -> IO[Maybe[_coconut_typevar_V_8]]:  #105 (line in Coconut source)
    """
    cached' :: Ord k => LRUCacheRef k v -> k -> IO (Maybe v)
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(atomicModifyIORef)(cache.ref, _coconut_partial(_looked_up, key))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cached_)  #105 (line in Coconut source)


_coconut_typevar_K_9 = _coconut.typing.TypeVar("_coconut_typevar_K_9", infer_variance=True)  #112 (line in Coconut source)
_coconut_typevar_V_9 = _coconut.typing.TypeVar("_coconut_typevar_V_9", infer_variance=True)  #112 (line in Coconut source)

@_coconut_tco  #113 (line in Coconut source)
def _looked_up(key: _coconut_typevar_K_9, cache: LRUCache[_coconut_typevar_K_9, _coconut_typevar_V_9]) -> (_coconut.typing.Tuple[LRUCache[_coconut_typevar_K_9, _coconut_typevar_V_9], Maybe[_coconut_typevar_V_9]]):  #112 (line in Coconut source)
    if TYPE_CHECKING:  #113 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((used, Just(x))) for [x, used] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #113 (line in Coconut source)
    else:  #113 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #113 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #113 (line in Coconut source)
            if TYPE_CHECKING:  #113 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #113 (line in Coconut source)
                _coconut_match_set_name_used = _coconut.unmatched  #113 (line in Coconut source)
                x = _coconut.unmatched  #113 (line in Coconut source)
                used = _coconut.unmatched  #113 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #113 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #113 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #113 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, used))', _coconut_match_args, _coconut_match_kwargs)  #113 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[0]  #113 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #113 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, used))', _coconut_match_args, _coconut_match_kwargs)  #113 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #113 (line in Coconut source)
            _coconut_match_set_name_used = _coconut_match_temp_2[1]  #113 (line in Coconut source)
            if _coconut_match_kwargs:  #113 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, used))', _coconut_match_args, _coconut_match_kwargs)  #113 (line in Coconut source)
            x = _coconut_match_set_name_x  #113 (line in Coconut source)
            used = _coconut_match_set_name_used  #113 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #113 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, used))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #113 (line in Coconut source)
            return (used, Just(x))  #113 (line in Coconut source)

    return _coconut_tail_call_of(maybe)((cache, nothing), (((lambda _coconut_lambda_arg_0: ([((used, Just(x))) for [x, used] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), lookup_(key, cache))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_looked_up)  #112 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def setLRUCapacity(cache: LRUCacheRef, limit: int) -> IO[Unit]:  #116 (line in Coconut source)
    """
    setLRUCapacity :: LRUCacheRef k v -> Int -> IO ()
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(atomicModifyIORef)(cache.ref, lambda known: (known._replace(lcLimit=limit), ()))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLRUCapacity)  #116 (line in Coconut source)


__all__ = [  #123 (line in Coconut source)
    "cached",  #124 (line in Coconut source)
    "cached_",  #125 (line in Coconut source)
    "delete",  #126 (line in Coconut source)
    "empty",  #127 (line in Coconut source)
    "insert",  #128 (line in Coconut source)
    "lookup",  #129 (line in Coconut source)
    "lookup_",  #130 (line in Coconut source)
    "LRUCache",  #131 (line in Coconut source)
    "LRUCacheRef",  #132 (line in Coconut source)
    "newLRUCacheRef",  #133 (line in Coconut source)
    "setLRUCapacity"]  #134 (line in Coconut source)
