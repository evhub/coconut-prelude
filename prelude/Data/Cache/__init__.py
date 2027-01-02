#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x971a2e09

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Cache/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Cache (the cache package): a map in STM whose entries can expire.

    from prelude.Data.Cache import fetchWithCache, newCache
    from prelude.System.Clock import TimeSpec

    @do
    async def main() -> IO[Unit]:
        cache = await newCache(Just(TimeSpec(60, 0)))        # for a minute each
        page = await fetchWithCache(cache, url, download)    # downloads it if it isn't there
        ...

An entry that has expired isn't found by lookup, which then deletes it;
purgeExpired deletes all of them. Data.Cache.LRU limits how many there are
instead.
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)

from prelude.base.classes import fmap  #20 (line in Coconut source)
from prelude.base.classes import bind  #20 (line in Coconut source)
from prelude.base.classes import liftIO  #20 (line in Coconut source)
from prelude.base.classes import pure  #20 (line in Coconut source)
from prelude.base.classes import seqM  #20 (line in Coconut source)
from prelude.base.do_notation import do  #21 (line in Coconut source)
from prelude.base.foldable import traverse_  #22 (line in Coconut source)
from prelude.base.io import IO  #23 (line in Coconut source)
from prelude.base.types import Just  #24 (line in Coconut source)
from prelude.base.types import Maybe  #24 (line in Coconut source)
from prelude.base.types import Nothing  #24 (line in Coconut source)
from prelude.base.types import Unit  #24 (line in Coconut source)
from prelude.base.types import nothing  #24 (line in Coconut source)
from prelude.Control.Concurrent.STM import STM  #25 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #25 (line in Coconut source)
from prelude.System.Clock import Monotonic  #26 (line in Coconut source)
from prelude.System.Clock import TimeSpec  #26 (line in Coconut source)
from prelude.System.Clock import getTime  #26 (line in Coconut source)
import prelude.ListT as ListT_  #27 (line in Coconut source)
import prelude.StmContainers.Map as StmMap  #28 (line in Coconut source)


_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #31 (line in Coconut source)
if TYPE_CHECKING:  #31 (line in Coconut source)
    class _coconut_data_fields_CacheItem(_coconut.typing.Tuple['_coconut_typevar_V_0', 'Maybe[TimeSpec]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_0]):  #31 (line in Coconut source)
        __match_args__ = ('item', 'itemExpiration')  #31 (line in Coconut source)
        def __new__(cls, item: '_coconut_typevar_V_0', itemExpiration: 'Maybe[TimeSpec]'):  #31 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def item(self) -> '_coconut_typevar_V_0':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def itemExpiration(self) -> 'Maybe[TimeSpec]':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    class _coconut_data_fields_CacheItem(_coconut.NamedTuple("CacheItem", [("item", '_coconut_typevar_V_0'), ("itemExpiration", 'Maybe[TimeSpec]')]), _coconut.typing.Generic[_coconut_typevar_V_0]):  #31 (line in Coconut source)
        __slots__ = ()  #31 (line in Coconut source)
class CacheItem(_coconut_data_fields_CacheItem[_coconut_typevar_V_0], _coconut.typing.Generic[_coconut_typevar_V_0]):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('item', 'itemExpiration')  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        item: _coconut_typevar_V_0  #31 (line in Coconut source)
        itemExpiration: Maybe[TimeSpec]  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (item, itemExpiration,) = _coconut.data_field_getters(2)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('item', 'itemExpiration'))  #31 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #34 (line in Coconut source)
_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #34 (line in Coconut source)
if TYPE_CHECKING:  #34 (line in Coconut source)
    class _coconut_data_fields_Cache(_coconut.typing.Tuple['StmMap.Map[_coconut_typevar_K_0, CacheItem[_coconut_typevar_V_1]]', 'Maybe[TimeSpec]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_V_1]):  #34 (line in Coconut source)
        __match_args__ = ('container', 'defaultExpiration')  #34 (line in Coconut source)
        def __new__(cls,  #34 (line in Coconut source)
            container: 'StmMap.Map[_coconut_typevar_K_0, CacheItem[_coconut_typevar_V_1]]',  #35 (line in Coconut source)
            defaultExpiration: 'Maybe[TimeSpec]'):  #36 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def container(self) -> 'StmMap.Map[_coconut_typevar_K_0, CacheItem[_coconut_typevar_V_1]]':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def defaultExpiration(self) -> 'Maybe[TimeSpec]':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    class _coconut_data_fields_Cache(_coconut.NamedTuple("Cache", [("container", 'StmMap.Map[_coconut_typevar_K_0, CacheItem[_coconut_typevar_V_1]]'), ("defaultExpiration", 'Maybe[TimeSpec]')]), _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_V_1]):  #34 (line in Coconut source)
        __slots__ = ()  #34 (line in Coconut source)
class Cache(_coconut_data_fields_Cache[_coconut_typevar_K_0, _coconut_typevar_V_1], _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_V_1]):  #34 (line in Coconut source)
    """
    data Cache k v
    -- how long an entry lasts after it's inserted is its defaultExpiration
    """  #41 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('container', 'defaultExpiration')  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        container: StmMap.Map[_coconut_typevar_K_0, CacheItem[_coconut_typevar_V_1]]  #34 (line in Coconut source)
        defaultExpiration: Maybe[TimeSpec]  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (container, defaultExpiration,) = _coconut.data_field_getters(2)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

    def __repr__(self) -> str:  #42 (line in Coconut source)
        return f"<Cache: {self.defaultExpiration!r}>"  #42 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('container', 'defaultExpiration'))  #42 (line in Coconut source)

@_coconut_tco  #45 (line in Coconut source)
def newCacheSTM(expiration: Maybe[TimeSpec]) -> STM[Cache[T.Any, T.Any]]:  #45 (line in Coconut source)
    """
    newCacheSTM :: Maybe TimeSpec -> STM (Cache k v)
    """  #48 (line in Coconut source)
    return _coconut_tail_call_of(StmMap.new().__fmap__)(_coconut_complex_partial(Cache, {1: expiration}, 2, ()))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newCacheSTM)  #45 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def newCache(expiration: Maybe[TimeSpec]) -> IO[Cache[T.Any, T.Any]]:  #52 (line in Coconut source)
    """
    newCache :: Maybe TimeSpec -> IO (Cache k v)
    -- the entries never expire if it's Nothing
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(newCacheSTM(expiration))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newCache)  #52 (line in Coconut source)


def defaultExpiration(cache: Cache[T.Any, T.Any]) -> Maybe[TimeSpec]:  #60 (line in Coconut source)
    """
    defaultExpiration :: Cache k v -> Maybe TimeSpec
    """  #63 (line in Coconut source)
    return cache.defaultExpiration  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultExpiration)  #60 (line in Coconut source)


_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #67 (line in Coconut source)
_coconut_typevar_V_2 = _coconut.typing.TypeVar("_coconut_typevar_V_2", infer_variance=True)  #67 (line in Coconut source)

def setDefaultExpiration(  #67 (line in Coconut source)
    cache: Cache[_coconut_typevar_K_1, _coconut_typevar_V_2],  #68 (line in Coconut source)
    expiration: Maybe[TimeSpec]  #69 (line in Coconut source)
    ) -> Cache[_coconut_typevar_K_1, _coconut_typevar_V_2]:  #70 (line in Coconut source)
    """
    setDefaultExpiration :: Cache k v -> Maybe TimeSpec -> Cache k v
    -- the same entries, and those inserted through this expire then
    """  #74 (line in Coconut source)
    return Cache(cache.container, expiration)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setDefaultExpiration)  #67 (line in Coconut source)


_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #79 (line in Coconut source)
_coconut_typevar_V_3 = _coconut.typing.TypeVar("_coconut_typevar_V_3", infer_variance=True)  #79 (line in Coconut source)

@do  #78 (line in Coconut source)
@_coconut_lazy_annotated  #79 (line in Coconut source)
async def copyCacheSTM(cache: Cache[_coconut_typevar_K_2, _coconut_typevar_V_3]) -> STM[Cache[_coconut_typevar_K_2, _coconut_typevar_V_3]]:  #79 (line in Coconut source)
    """
    copyCacheSTM :: Cache k v -> STM (Cache k v)
    """  #82 (line in Coconut source)
    copy = await newCacheSTM(cache.defaultExpiration)  #83 (line in Coconut source)
    entries = await _entries(cache)  #84 (line in Coconut source)
    return (  #85 (line in Coconut source)
        (seqM)(  #87 (line in Coconut source)
        traverse_(lambda entry: StmMap.insert(entry[1], entry[0], copy.container), entries),  #86 (line in Coconut source)
        pure(copy)))  #87 (line in Coconut source)



_coconut_typevar_K_3 = _coconut.typing.TypeVar("_coconut_typevar_K_3", infer_variance=True)  #91 (line in Coconut source)
_coconut_typevar_V_4 = _coconut.typing.TypeVar("_coconut_typevar_V_4", infer_variance=True)  #91 (line in Coconut source)

@_coconut_tco  #91 (line in Coconut source)
def _entries(cache: Cache[_coconut_typevar_K_3, _coconut_typevar_V_4]) -> STM[T.List[(_coconut.typing.Tuple[_coconut_typevar_K_3, CacheItem[_coconut_typevar_V_4]])]]:  #91 (line in Coconut source)
    return _coconut_tail_call_of(ListT_.toList)(  #91 (line in Coconut source)
        StmMap.listT(cache.container))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entries)  #91 (line in Coconut source)


_coconut_typevar_K_4 = _coconut.typing.TypeVar("_coconut_typevar_K_4", infer_variance=True)  #96 (line in Coconut source)
_coconut_typevar_V_5 = _coconut.typing.TypeVar("_coconut_typevar_V_5", infer_variance=True)  #96 (line in Coconut source)

@_coconut_tco  #99 (line in Coconut source)
def copyCache(cache: Cache[_coconut_typevar_K_4, _coconut_typevar_V_5]) -> IO[Cache[_coconut_typevar_K_4, _coconut_typevar_V_5]]:  #96 (line in Coconut source)
    """
    copyCache :: Cache k v -> IO (Cache k v)
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(copyCacheSTM(cache))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copyCache)  #96 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def sizeSTM(cache: Cache[T.Any, T.Any]) -> STM[int]:  #103 (line in Coconut source)
    """
    sizeSTM :: Cache k v -> STM Int
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(StmMap.size)(cache.container)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sizeSTM)  #103 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def size(cache: Cache[T.Any, T.Any]) -> IO[int]:  #110 (line in Coconut source)
    """
    size :: Cache k v -> IO Int
    -- including those that have expired
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(sizeSTM(cache))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #110 (line in Coconut source)


_coconut_typevar_K_5 = _coconut.typing.TypeVar("_coconut_typevar_K_5", infer_variance=True)  #118 (line in Coconut source)

@_coconut_tco  #121 (line in Coconut source)
def deleteSTM(key: _coconut_typevar_K_5, cache: Cache[_coconut_typevar_K_5, T.Any]) -> STM[Unit]:  #118 (line in Coconut source)
    """
    deleteSTM :: (Eq k, Hashable k) => k -> Cache k v -> STM ()
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(StmMap.delete)(key, cache.container)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteSTM)  #118 (line in Coconut source)


_coconut_typevar_K_6 = _coconut.typing.TypeVar("_coconut_typevar_K_6", infer_variance=True)  #125 (line in Coconut source)

@_coconut_tco  #128 (line in Coconut source)
def delete(cache: Cache[_coconut_typevar_K_6, T.Any], key: _coconut_typevar_K_6) -> IO[Unit]:  #125 (line in Coconut source)
    """
    delete :: (Eq k, Hashable k) => Cache k v -> k -> IO ()
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(deleteSTM(key, cache))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #125 (line in Coconut source)


def _is_expired(now: TimeSpec, expiration: Maybe[TimeSpec]) -> bool:  #132 (line in Coconut source)
    return (isinstance)(expiration, Just) and expiration.x < now  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_expired)  #132 (line in Coconut source)


_coconut_typevar_K_7 = _coconut.typing.TypeVar("_coconut_typevar_K_7", infer_variance=True)  #137 (line in Coconut source)
_coconut_typevar_V_6 = _coconut.typing.TypeVar("_coconut_typevar_V_6", infer_variance=True)  #137 (line in Coconut source)

@do  #136 (line in Coconut source)
@_coconut_lazy_annotated  #137 (line in Coconut source)
async def lookupSTM(  #137 (line in Coconut source)
    eager: bool,  #138 (line in Coconut source)
    key: _coconut_typevar_K_7,  #139 (line in Coconut source)
    cache: Cache[_coconut_typevar_K_7, _coconut_typevar_V_6],  #140 (line in Coconut source)
    now: TimeSpec  #141 (line in Coconut source)
    ) -> STM[Maybe[_coconut_typevar_V_6]]:  #142 (line in Coconut source)
    """
    lookupSTM :: (Eq k, Hashable k) => Bool -> k -> Cache k v -> TimeSpec -> STM (Maybe v)
    -- given the Monotonic time, and whether to delete it if it's expired
    """  #146 (line in Coconut source)
    entry = await StmMap.lookup(key, cache.container)  #147 (line in Coconut source)
    _coconut_case_match_to_0 = entry  #148 (line in Coconut source)
    if not TYPE_CHECKING:  #149 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_sentinel  #149 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #149 (line in Coconut source)
    if TYPE_CHECKING:  #149 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #149 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #149 (line in Coconut source)
        _coconut_match_set_name_expiration = _coconut.unmatched  #149 (line in Coconut source)
        x = _coconut.unmatched  #149 (line in Coconut source)
        expiration = _coconut.unmatched  #149 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #149 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #149 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #149 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #149 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_1, CacheItem):  #149 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is CacheItem and _coconut.len(_coconut_match_temp_1) == 2 else _coconut_match_data_fields(_coconut_match_temp_1, CacheItem, 'CacheItem', 2)  #149 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #149 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2[0]  #149 (line in Coconut source)
                    _coconut_match_set_name_expiration = _coconut_match_temp_2[1]  #149 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #149 (line in Coconut source)
    if _coconut_case_match_check_0:  #149 (line in Coconut source)
        x = _coconut_match_set_name_x  #149 (line in Coconut source)
        expiration = _coconut_match_set_name_expiration  #149 (line in Coconut source)
    if _coconut_case_match_check_0 and not (not _is_expired(now, expiration)):  #149 (line in Coconut source)
        _coconut_case_match_check_0 = False  #149 (line in Coconut source)

    if _coconut_case_match_check_0 is True:  #149 (line in Coconut source)
        if TYPE_CHECKING:  #149 (line in Coconut source)
            assert not _is_expired(now, expiration)  #149 (line in Coconut source)
        return pure(Just(x))  #150 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #151 (line in Coconut source)
        if TYPE_CHECKING:  #151 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #151 (line in Coconut source)
        if (not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_case_match_to_0 or _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #151 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #151 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #151 (line in Coconut source)
                _coconut_case_match_check_0 = True  #151 (line in Coconut source)
        if _coconut_case_match_check_0 and not (eager):  #151 (line in Coconut source)
            _coconut_case_match_check_0 = False  #151 (line in Coconut source)

        if _coconut_case_match_check_0 is True:  #151 (line in Coconut source)
            if TYPE_CHECKING:  #151 (line in Coconut source)
                assert eager  #151 (line in Coconut source)
            return (seqM)(deleteSTM(key, cache), pure(nothing))  #152 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #153 (line in Coconut source)
        return pure(nothing)  #154 (line in Coconut source)



_coconut_typevar_K_8 = _coconut.typing.TypeVar("_coconut_typevar_K_8", infer_variance=True)  #157 (line in Coconut source)
_coconut_typevar_V_7 = _coconut.typing.TypeVar("_coconut_typevar_V_7", infer_variance=True)  #157 (line in Coconut source)

@_coconut_tco  #161 (line in Coconut source)
def lookup(cache: Cache[_coconut_typevar_K_8, _coconut_typevar_V_7], key: _coconut_typevar_K_8) -> IO[Maybe[_coconut_typevar_V_7]]:  #157 (line in Coconut source)
    """
    lookup :: (Eq k, Hashable k) => Cache k v -> k -> IO (Maybe v)
    -- deletes it if it's expired
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(getTime(Monotonic()).__bind__)(lambda now: atomically(lookupSTM(True, key, cache, now)))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #157 (line in Coconut source)


_coconut_typevar_K_9 = _coconut.typing.TypeVar("_coconut_typevar_K_9", infer_variance=True)  #165 (line in Coconut source)
_coconut_typevar_V_8 = _coconut.typing.TypeVar("_coconut_typevar_V_8", infer_variance=True)  #165 (line in Coconut source)

@_coconut_tco  #169 (line in Coconut source)
def lookup_(cache: Cache[_coconut_typevar_K_9, _coconut_typevar_V_8], key: _coconut_typevar_K_9) -> IO[Maybe[_coconut_typevar_V_8]]:  #165 (line in Coconut source)
    """
    lookup' :: (Eq k, Hashable k) => Cache k v -> k -> IO (Maybe v)
    -- lookup that leaves it there if it's expired
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(getTime(Monotonic()).__bind__)(lambda now: atomically(lookupSTM(False, key, cache, now)))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup_)  #165 (line in Coconut source)


_coconut_typevar_K_10 = _coconut.typing.TypeVar("_coconut_typevar_K_10", infer_variance=True)  #173 (line in Coconut source)
_coconut_typevar_V_9 = _coconut.typing.TypeVar("_coconut_typevar_V_9", infer_variance=True)  #173 (line in Coconut source)

@_coconut_tco  #182 (line in Coconut source)
def insertSTM(  #173 (line in Coconut source)
    key: _coconut_typevar_K_10,  #174 (line in Coconut source)
    x: _coconut_typevar_V_9,  #175 (line in Coconut source)
    cache: Cache[_coconut_typevar_K_10, _coconut_typevar_V_9],  #176 (line in Coconut source)
    expiration: Maybe[TimeSpec]  #177 (line in Coconut source)
    ) -> STM[Unit]:  #178 (line in Coconut source)
    """
    insertSTM :: (Eq k, Hashable k) => k -> v -> Cache k v -> Maybe TimeSpec -> STM ()
    -- until a Monotonic time
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(StmMap.insert)(CacheItem(x, expiration), key, cache.container)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertSTM)  #173 (line in Coconut source)


if TYPE_CHECKING:  #186 (line in Coconut source)
    _coconut_typevar_K_11 = _coconut.typing.TypeVar("_coconut_typevar_K_11", infer_variance=True)  #186 (line in Coconut source)
    _coconut_typevar_V_10 = _coconut.typing.TypeVar("_coconut_typevar_V_10", infer_variance=True)  #186 (line in Coconut source)
    @_coconut_tco  #186 (line in Coconut source)
    def insert_(cache: Cache[_coconut_typevar_K_11, _coconut_typevar_V_10], duration: Maybe[TimeSpec], key: _coconut_typevar_K_11, x: _coconut_typevar_V_10) -> IO[Unit]:  #186 (line in Coconut source)
        """
    insert' :: (Eq k, Hashable k) => Cache k v -> Maybe TimeSpec -> k -> v -> IO ()
    -- for this long, whatever the default is
    """  #186 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #186 (line in Coconut source)
            if _coconut.isinstance(duration, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(duration, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #186 (line in Coconut source)
                pass  #186 (line in Coconut source)
            else:  #186 (line in Coconut source)
                _coconut.match_must_be_total(duration)  #186 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #192 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #193 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #192 (line in Coconut source)
        if _coconut.is_instance(duration, _coconut_case_instance_0):  #192 (line in Coconut source)
            return atomically(insertSTM(key, x, cache, nothing))  #192 (line in Coconut source)
        if _coconut.isinstance(duration, Just):  #193 (line in Coconut source)
            _coconut_case_duration_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(duration))[0]  #193 (line in Coconut source)
            return getTime(Monotonic()).__bind__(  #194 (line in Coconut source)
                lambda now: atomically(insertSTM(key, x, cache, Just(now + _coconut_case_duration_0))))  #195 (line in Coconut source)


        raise _coconut.NotImplementedError  #186 (line in Coconut source)
else:  #186 (line in Coconut source)
    @_coconut_tco  #186 (line in Coconut source)
    @_coconut_match_params('2 cache, duration, key, x', {"duration": 'Maybe[TimeSpec]', "return": 'IO[Unit]'})  #186 (line in Coconut source)
    def insert_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #186 (line in Coconut source)
        """
    insert' :: (Eq k, Hashable k) => Cache k v -> Maybe TimeSpec -> k -> v -> IO ()
    -- for this long, whatever the default is
    """  #186 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #186 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #186 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #186 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #186 (line in Coconut source)
        if not _coconut_match_check_0:  #192 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #192 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("cache" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #192 (line in Coconut source)
                _coconut_match_set_name_cache = _coconut_match_args[0]  #192 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #192 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("key")  #192 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #192 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #192 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #192 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_5  #192 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #192 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #192 (line in Coconut source)
                        if not _coconut_match_kwargs:  #192 (line in Coconut source)
                            _coconut_match_check_0 = True  #192 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #192 (line in Coconut source)
                        _coconut_match_check_0 = None  #192 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Nothing, 'Nothing', 0, ())  #192 (line in Coconut source)
            if _coconut_match_check_0:  #192 (line in Coconut source)
                cache = _coconut_match_set_name_cache  #192 (line in Coconut source)
                key = _coconut_match_set_name_key  #192 (line in Coconut source)
                x = _coconut_match_set_name_x  #192 (line in Coconut source)

                return _coconut_tail_call_of(atomically)(insertSTM(key, x, cache, nothing))  #192 (line in Coconut source)

        if not _coconut_match_check_0:  #193 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #193 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("cache" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #193 (line in Coconut source)
                _coconut_match_set_name_cache = _coconut_match_args[0]  #193 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #193 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("key")  #193 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #193 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #193 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1)  # type: _coconut_matched_fields  #193 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_9  #193 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10  #193 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #193 (line in Coconut source)
                        _coconut_match_set_name_duration = _coconut_match_temp_11[0]  #193 (line in Coconut source)
                        if not _coconut_match_kwargs:  #193 (line in Coconut source)
                            _coconut_match_check_0 = True  #193 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #193 (line in Coconut source)
                        _coconut_match_check_0 = None  #193 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, Just, 'Just', 1, ())  #193 (line in Coconut source)
            if _coconut_match_check_0:  #193 (line in Coconut source)
                cache = _coconut_match_set_name_cache  #193 (line in Coconut source)
                duration = _coconut_match_set_name_duration  #193 (line in Coconut source)
                key = _coconut_match_set_name_key  #193 (line in Coconut source)
                x = _coconut_match_set_name_x  #193 (line in Coconut source)

                return _coconut_tail_call_of(getTime(Monotonic()).__bind__)(  #194 (line in Coconut source)
                    lambda now: atomically(insertSTM(key, x, cache, Just(now + duration))))  #195 (line in Coconut source)



        if not _coconut_match_check_0:  #186 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def insert_[K, V]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #186 (line in Coconut source)




_coconut_typevar_K_12 = _coconut.typing.TypeVar("_coconut_typevar_K_12", infer_variance=True)  #199 (line in Coconut source)
_coconut_typevar_V_11 = _coconut.typing.TypeVar("_coconut_typevar_V_11", infer_variance=True)  #199 (line in Coconut source)

@_coconut_tco  #202 (line in Coconut source)
def insert(cache: Cache[_coconut_typevar_K_12, _coconut_typevar_V_11], key: _coconut_typevar_K_12, x: _coconut_typevar_V_11) -> IO[Unit]:  #199 (line in Coconut source)
    """
    insert :: (Eq k, Hashable k) => Cache k v -> k -> v -> IO ()
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(insert_)(cache, cache.defaultExpiration, key, x)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #199 (line in Coconut source)


_coconut_typevar_K_13 = _coconut.typing.TypeVar("_coconut_typevar_K_13", infer_variance=True)  #207 (line in Coconut source)
_coconut_typevar_V_12 = _coconut.typing.TypeVar("_coconut_typevar_V_12", infer_variance=True)  #207 (line in Coconut source)

@do  #206 (line in Coconut source)
@_coconut_lazy_annotated  #207 (line in Coconut source)
async def fetchWithCache(cache: Cache[_coconut_typevar_K_13, _coconut_typevar_V_12], key: _coconut_typevar_K_13, func: _coconut.typing.Callable[[_coconut_typevar_K_13], T.Any]) -> T.Any:  #207 (line in Coconut source)
    """
    fetchWithCache :: (Eq k, Hashable k, MonadIO m) => Cache k v -> k -> (k -> m v) -> m v
    -- what's at key, or else what func gives, which is inserted
    """  #211 (line in Coconut source)
    found = await liftIO(lookup(cache, key))  #212 (line in Coconut source)
    _coconut_case_match_to_1 = found  #213 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #214 (line in Coconut source)
    if TYPE_CHECKING:  #214 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #214 (line in Coconut source)
        x = _coconut.unmatched  #214 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #214 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #214 (line in Coconut source)
        if _coconut_match_temp_12 is not None:  #214 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_12[0]  #214 (line in Coconut source)
            _coconut_case_match_check_1 = True  #214 (line in Coconut source)
    if _coconut_case_match_check_1:  #214 (line in Coconut source)
        x = _coconut_match_set_name_x  #214 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #214 (line in Coconut source)
        return pure(x)  #215 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #216 (line in Coconut source)
        new = await func(key)  #217 (line in Coconut source)
        return (seqM)(liftIO(insert(cache, key, new)), pure(new))  #218 (line in Coconut source)



_coconut_typevar_K_14 = _coconut.typing.TypeVar("_coconut_typevar_K_14", infer_variance=True)  #221 (line in Coconut source)

@_coconut_tco  #224 (line in Coconut source)
def keysSTM(cache: Cache[_coconut_typevar_K_14, T.Any]) -> STM[T.List[_coconut_typevar_K_14]]:  #221 (line in Coconut source)
    """
    keysSTM :: Cache k v -> STM [k]
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda entries: [k for k, _ in entries], _entries(cache))  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keysSTM)  #221 (line in Coconut source)


_coconut_typevar_K_15 = _coconut.typing.TypeVar("_coconut_typevar_K_15", infer_variance=True)  #228 (line in Coconut source)

@_coconut_tco  #231 (line in Coconut source)
def keys(cache: Cache[_coconut_typevar_K_15, T.Any]) -> IO[T.List[_coconut_typevar_K_15]]:  #228 (line in Coconut source)
    """
    keys :: Cache k v -> IO [k]
    """  #231 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(keysSTM(cache))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keys)  #228 (line in Coconut source)


_coconut_typevar_K_16 = _coconut.typing.TypeVar("_coconut_typevar_K_16", infer_variance=True)  #235 (line in Coconut source)
_coconut_typevar_V_13 = _coconut.typing.TypeVar("_coconut_typevar_V_13", infer_variance=True)  #235 (line in Coconut source)

@_coconut_tco  #238 (line in Coconut source)
def filterWithKey(pred: _coconut.typing.Callable[[_coconut_typevar_K_16, _coconut_typevar_V_13], bool], cache: Cache[_coconut_typevar_K_16, _coconut_typevar_V_13]) -> IO[Unit]:  #235 (line in Coconut source)
    """
    filterWithKey :: (Eq k, Hashable k) => (k -> v -> Bool) -> Cache k v -> IO ()
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(_keeping(lambda k, entry: pred(k, entry.item), cache))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterWithKey)  #235 (line in Coconut source)


_coconut_typevar_K_17 = _coconut.typing.TypeVar("_coconut_typevar_K_17", infer_variance=True)  #242 (line in Coconut source)
_coconut_typevar_V_14 = _coconut.typing.TypeVar("_coconut_typevar_V_14", infer_variance=True)  #242 (line in Coconut source)

@_coconut_tco  #243 (line in Coconut source)
def _keeping(pred: _coconut.typing.Callable[[_coconut_typevar_K_17, CacheItem[_coconut_typevar_V_14]], bool], cache: Cache[_coconut_typevar_K_17, _coconut_typevar_V_14]) -> STM[Unit]:  #242 (line in Coconut source)
    """Deletes the entries that pred isn't true of."""  #243 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_entries(cache), _coconut_lambda_partial(traverse_,  #244 (line in Coconut source)
        lambda entry: pure(()) if pred(*entry) else deleteSTM(entry[0], cache)))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keeping)  #242 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def purge(cache: Cache[T.Any, T.Any]) -> IO[Unit]:  #249 (line in Coconut source)
    """
    purge :: (Eq k, Hashable k) => Cache k v -> IO ()
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(StmMap.reset(cache.container))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(purge)  #249 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def purgeExpiredSTM(cache: Cache[T.Any, T.Any], now: TimeSpec) -> STM[Unit]:  #256 (line in Coconut source)
    """
    purgeExpiredSTM :: (Eq k, Hashable k) => Cache k v -> TimeSpec -> STM ()
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(_keeping)(lambda _, entry: not _is_expired(now, entry.itemExpiration), cache)  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(purgeExpiredSTM)  #256 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def purgeExpired(cache: Cache[T.Any, T.Any]) -> IO[Unit]:  #263 (line in Coconut source)
    """
    purgeExpired :: (Eq k, Hashable k) => Cache k v -> IO ()
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(getTime(Monotonic()).__bind__)(lambda now: atomically(purgeExpiredSTM(cache, now)))  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(purgeExpired)  #263 (line in Coconut source)


_coconut_typevar_K_18 = _coconut.typing.TypeVar("_coconut_typevar_K_18", infer_variance=True)  #270 (line in Coconut source)
_coconut_typevar_V_15 = _coconut.typing.TypeVar("_coconut_typevar_V_15", infer_variance=True)  #270 (line in Coconut source)

@_coconut_tco  #274 (line in Coconut source)
def toList(cache: Cache[_coconut_typevar_K_18, _coconut_typevar_V_15]) -> IO[T.List[(_coconut.typing.Tuple[_coconut_typevar_K_18, _coconut_typevar_V_15, Maybe[TimeSpec]])]]:  #270 (line in Coconut source)
    """
    toList :: Cache k v -> IO [(k, v, Maybe TimeSpec)]
    -- with the Monotonic time that each expires at
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #275 (line in Coconut source)
        lambda entries: [(k, x, expiration) for k, (x, expiration) in entries],  #276 (line in Coconut source)
        atomically(_entries(cache)))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #270 (line in Coconut source)


__all__ = [  #280 (line in Coconut source)
    "purgeExpired",  #281 (line in Coconut source)
    "CacheItem",  #282 (line in Coconut source)
    "Cache",  #283 (line in Coconut source)
    "newCacheSTM",  #284 (line in Coconut source)
    "newCache",  #285 (line in Coconut source)
    "defaultExpiration",  #286 (line in Coconut source)
    "setDefaultExpiration",  #287 (line in Coconut source)
    "copyCache",  #288 (line in Coconut source)
    "sizeSTM",  #289 (line in Coconut source)
    "size",  #290 (line in Coconut source)
    "deleteSTM",  #291 (line in Coconut source)
    "delete",  #292 (line in Coconut source)
    "lookup",  #293 (line in Coconut source)
    "lookup_",  #294 (line in Coconut source)
    "insertSTM",  #295 (line in Coconut source)
    "insert_",  #296 (line in Coconut source)
    "insert",  #297 (line in Coconut source)
    "keysSTM",  #298 (line in Coconut source)
    "keys",  #299 (line in Coconut source)
    "filterWithKey",  #300 (line in Coconut source)
    "purge",  #301 (line in Coconut source)
    "purgeExpiredSTM",  #302 (line in Coconut source)
    "toList",  #303 (line in Coconut source)
    "copyCacheSTM",  #304 (line in Coconut source)
    "lookupSTM",  #305 (line in Coconut source)
    "fetchWithCache"]  #306 (line in Coconut source)
