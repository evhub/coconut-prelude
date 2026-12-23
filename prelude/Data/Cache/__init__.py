#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb6296c2b

# Compiled with Coconut version 3.4.0-post_dev34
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #18 (line in Coconut source)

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
    class _coconut_data_fields_CacheItem(_coconut.typing.NamedTuple("CacheItem", [("item", '_coconut_typevar_V_0'), ("itemExpiration", 'Maybe[TimeSpec]')]), _coconut.typing.Generic[_coconut_typevar_V_0]):  #31 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        item: _coconut_typevar_V_0  #31 (line in Coconut source)
        itemExpiration: Maybe[TimeSpec]  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (item, itemExpiration,) = _coconut.data_field_getters(2)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('item', 'itemExpiration'))  #31 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #34 (line in Coconut source)
_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #34 (line in Coconut source)
if TYPE_CHECKING:  #34 (line in Coconut source)
    class _coconut_data_fields_Cache(_coconut.typing.Tuple['StmMap.Map[_coconut_typevar_K_0, CacheItem[_coconut_typevar_V_1]]', 'Maybe[TimeSpec]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_V_1]):  #34 (line in Coconut source)
        __match_args__ = ('container', 'defaultExpiration')  #34 (line in Coconut source)
        def __new__(cls, container: 'StmMap.Map[_coconut_typevar_K_0, CacheItem[_coconut_typevar_V_1]]', defaultExpiration: 'Maybe[TimeSpec]'):  #34 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def container(self) -> 'StmMap.Map[_coconut_typevar_K_0, CacheItem[_coconut_typevar_V_1]]':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def defaultExpiration(self) -> 'Maybe[TimeSpec]':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    class _coconut_data_fields_Cache(_coconut.typing.NamedTuple("Cache", [("container", 'StmMap.Map[_coconut_typevar_K_0, CacheItem[_coconut_typevar_V_1]]'), ("defaultExpiration", 'Maybe[TimeSpec]')]), _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_V_1]):  #34 (line in Coconut source)
        __slots__ = ()  #34 (line in Coconut source)
class Cache(_coconut_data_fields_Cache[_coconut_typevar_K_0, _coconut_typevar_V_1], _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_V_1]):  #34 (line in Coconut source)
    """
    data Cache k v
    -- how long an entry lasts after it's inserted is its defaultExpiration
    """  #38 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('container', 'defaultExpiration')  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        container: StmMap.Map[_coconut_typevar_K_0, CacheItem[_coconut_typevar_V_1]]  #34 (line in Coconut source)
        defaultExpiration: Maybe[TimeSpec]  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (container, defaultExpiration,) = _coconut.data_field_getters(2)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

    def __repr__(self) -> str:  #39 (line in Coconut source)
        return f"<Cache: {self.defaultExpiration!r}>"  #39 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('container', 'defaultExpiration'))  #39 (line in Coconut source)

@_coconut_tco  #42 (line in Coconut source)
def newCacheSTM(expiration: Maybe[TimeSpec]) -> STM[Cache[T.Any, T.Any]]:  #42 (line in Coconut source)
    """
    newCacheSTM :: Maybe TimeSpec -> STM (Cache k v)
    """  #45 (line in Coconut source)
    return _coconut_tail_call_of(StmMap.new().__fmap__)(_coconut_complex_partial(Cache, {1: expiration}, 2, ()))  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newCacheSTM)  #42 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def newCache(expiration: Maybe[TimeSpec]) -> IO[Cache[T.Any, T.Any]]:  #49 (line in Coconut source)
    """
    newCache :: Maybe TimeSpec -> IO (Cache k v)
    -- the entries never expire if it's Nothing
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(newCacheSTM(expiration))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newCache)  #49 (line in Coconut source)


def defaultExpiration(cache: Cache[T.Any, T.Any]) -> Maybe[TimeSpec]:  #57 (line in Coconut source)
    """
    defaultExpiration :: Cache k v -> Maybe TimeSpec
    """  #60 (line in Coconut source)
    return cache.defaultExpiration  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultExpiration)  #57 (line in Coconut source)


_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #64 (line in Coconut source)
_coconut_typevar_V_2 = _coconut.typing.TypeVar("_coconut_typevar_V_2", infer_variance=True)  #64 (line in Coconut source)

def setDefaultExpiration(cache: Cache[_coconut_typevar_K_1, _coconut_typevar_V_2], expiration: Maybe[TimeSpec]) -> Cache[_coconut_typevar_K_1, _coconut_typevar_V_2]:  #64 (line in Coconut source)
    """
    setDefaultExpiration :: Cache k v -> Maybe TimeSpec -> Cache k v
    -- the same entries, and those inserted through this expire then
    """  #68 (line in Coconut source)
    return Cache(cache.container, expiration)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setDefaultExpiration)  #64 (line in Coconut source)


_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #72 (line in Coconut source)
_coconut_typevar_V_3 = _coconut.typing.TypeVar("_coconut_typevar_V_3", infer_variance=True)  #72 (line in Coconut source)

@do  #72 (line in Coconut source)
async def copyCacheSTM(cache: Cache[_coconut_typevar_K_2, _coconut_typevar_V_3]) -> STM[Cache[_coconut_typevar_K_2, _coconut_typevar_V_3]]:  #73 (line in Coconut source)
    """
    copyCacheSTM :: Cache k v -> STM (Cache k v)
    """  #76 (line in Coconut source)
    copy = await newCacheSTM(cache.defaultExpiration)  #77 (line in Coconut source)
    entries = await _entries(cache)  #78 (line in Coconut source)
    return (seqM)(traverse_(lambda entry: StmMap.insert(entry[1], entry[0], copy.container), entries), pure(copy))  #79 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(copyCacheSTM)  #72 (line in Coconut source)


_coconut_typevar_K_3 = _coconut.typing.TypeVar("_coconut_typevar_K_3", infer_variance=True)  #82 (line in Coconut source)
_coconut_typevar_V_4 = _coconut.typing.TypeVar("_coconut_typevar_V_4", infer_variance=True)  #82 (line in Coconut source)

@_coconut_tco  #82 (line in Coconut source)
def _entries(cache: Cache[_coconut_typevar_K_3, _coconut_typevar_V_4]) -> STM[T.List[(_coconut.typing.Tuple[_coconut_typevar_K_3, CacheItem[_coconut_typevar_V_4]])]]:  #82 (line in Coconut source)
    return _coconut_tail_call_of(ListT_.toList)(StmMap.listT(cache.container))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entries)  #82 (line in Coconut source)


_coconut_typevar_K_4 = _coconut.typing.TypeVar("_coconut_typevar_K_4", infer_variance=True)  #85 (line in Coconut source)
_coconut_typevar_V_5 = _coconut.typing.TypeVar("_coconut_typevar_V_5", infer_variance=True)  #85 (line in Coconut source)

@_coconut_tco  #85 (line in Coconut source)
def copyCache(cache: Cache[_coconut_typevar_K_4, _coconut_typevar_V_5]) -> IO[Cache[_coconut_typevar_K_4, _coconut_typevar_V_5]]:  #85 (line in Coconut source)
    """
    copyCache :: Cache k v -> IO (Cache k v)
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(copyCacheSTM(cache))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copyCache)  #85 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def sizeSTM(cache: Cache[T.Any, T.Any]) -> STM[int]:  #92 (line in Coconut source)
    """
    sizeSTM :: Cache k v -> STM Int
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(StmMap.size)(cache.container)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sizeSTM)  #92 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def size(cache: Cache[T.Any, T.Any]) -> IO[int]:  #99 (line in Coconut source)
    """
    size :: Cache k v -> IO Int
    -- including those that have expired
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(sizeSTM(cache))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #99 (line in Coconut source)


_coconut_typevar_K_5 = _coconut.typing.TypeVar("_coconut_typevar_K_5", infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #107 (line in Coconut source)
def deleteSTM(key: _coconut_typevar_K_5, cache: Cache[_coconut_typevar_K_5, T.Any]) -> STM[Unit]:  #107 (line in Coconut source)
    """
    deleteSTM :: (Eq k, Hashable k) => k -> Cache k v -> STM ()
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(StmMap.delete)(key, cache.container)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteSTM)  #107 (line in Coconut source)


_coconut_typevar_K_6 = _coconut.typing.TypeVar("_coconut_typevar_K_6", infer_variance=True)  #114 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def delete(cache: Cache[_coconut_typevar_K_6, T.Any], key: _coconut_typevar_K_6) -> IO[Unit]:  #114 (line in Coconut source)
    """
    delete :: (Eq k, Hashable k) => Cache k v -> k -> IO ()
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(deleteSTM(key, cache))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #114 (line in Coconut source)


def _is_expired(now: TimeSpec, expiration: Maybe[TimeSpec]) -> bool:  #121 (line in Coconut source)
    return (isinstance)(expiration, Just) and expiration.x < now  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_expired)  #121 (line in Coconut source)


_coconut_typevar_K_7 = _coconut.typing.TypeVar("_coconut_typevar_K_7", infer_variance=True)  #125 (line in Coconut source)
_coconut_typevar_V_6 = _coconut.typing.TypeVar("_coconut_typevar_V_6", infer_variance=True)  #125 (line in Coconut source)

@do  #125 (line in Coconut source)
async def lookupSTM(eager: bool, key: _coconut_typevar_K_7, cache: Cache[_coconut_typevar_K_7, _coconut_typevar_V_6], now: TimeSpec) -> STM[Maybe[_coconut_typevar_V_6]]:  #126 (line in Coconut source)
    """
    lookupSTM :: (Eq k, Hashable k) => Bool -> k -> Cache k v -> TimeSpec -> STM (Maybe v)
    -- given the Monotonic time, and whether to delete it if it's expired
    """  #130 (line in Coconut source)
    entry = await StmMap.lookup(key, cache.container)  #131 (line in Coconut source)
    _coconut_case_match_to_0 = entry  #132 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #133 (line in Coconut source)
    if TYPE_CHECKING:  #133 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #133 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #133 (line in Coconut source)
        _coconut_match_set_name_expiration = _coconut_sentinel  #133 (line in Coconut source)
        x = _coconut_sentinel  #133 (line in Coconut source)
        expiration = _coconut_sentinel  #133 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #133 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #133 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #133 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_1, CacheItem):  #133 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is CacheItem and _coconut.len(_coconut_match_temp_1) == 2 else _coconut_match_data_fields(_coconut_match_temp_1, CacheItem, 'CacheItem', 2)  #133 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #133 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2[0]  #133 (line in Coconut source)
                    _coconut_match_set_name_expiration = _coconut_match_temp_2[1]  #133 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #133 (line in Coconut source)
    if _coconut_case_match_check_0:  #133 (line in Coconut source)
        x = _coconut_match_set_name_x  #133 (line in Coconut source)
        expiration = _coconut_match_set_name_expiration  #133 (line in Coconut source)
    if _coconut_case_match_check_0 and not (not _is_expired(now, expiration)):  #133 (line in Coconut source)
        _coconut_case_match_check_0 = False  #133 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #133 (line in Coconut source)
        if TYPE_CHECKING:  #133 (line in Coconut source)
            assert not _is_expired(now, expiration)  #133 (line in Coconut source)
        return pure(Just(x))  #134 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #135 (line in Coconut source)
        if TYPE_CHECKING:  #135 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #135 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #135 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #135 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #135 (line in Coconut source)
                _coconut_case_match_check_0 = True  #135 (line in Coconut source)
        if _coconut_case_match_check_0 and not (eager):  #135 (line in Coconut source)
            _coconut_case_match_check_0 = False  #135 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #135 (line in Coconut source)
            if TYPE_CHECKING:  #135 (line in Coconut source)
                assert eager  #135 (line in Coconut source)
            return (seqM)(deleteSTM(key, cache), pure(nothing))  #136 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #137 (line in Coconut source)
        return pure(nothing)  #138 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupSTM)  #125 (line in Coconut source)


_coconut_typevar_K_8 = _coconut.typing.TypeVar("_coconut_typevar_K_8", infer_variance=True)  #141 (line in Coconut source)
_coconut_typevar_V_7 = _coconut.typing.TypeVar("_coconut_typevar_V_7", infer_variance=True)  #141 (line in Coconut source)

@_coconut_tco  #141 (line in Coconut source)
def lookup(cache: Cache[_coconut_typevar_K_8, _coconut_typevar_V_7], key: _coconut_typevar_K_8) -> IO[Maybe[_coconut_typevar_V_7]]:  #141 (line in Coconut source)
    """
    lookup :: (Eq k, Hashable k) => Cache k v -> k -> IO (Maybe v)
    -- deletes it if it's expired
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(getTime(Monotonic()).__bind__)(lambda now: atomically(lookupSTM(True, key, cache, now)))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #141 (line in Coconut source)


_coconut_typevar_K_9 = _coconut.typing.TypeVar("_coconut_typevar_K_9", infer_variance=True)  #149 (line in Coconut source)
_coconut_typevar_V_8 = _coconut.typing.TypeVar("_coconut_typevar_V_8", infer_variance=True)  #149 (line in Coconut source)

@_coconut_tco  #149 (line in Coconut source)
def lookup_(cache: Cache[_coconut_typevar_K_9, _coconut_typevar_V_8], key: _coconut_typevar_K_9) -> IO[Maybe[_coconut_typevar_V_8]]:  #149 (line in Coconut source)
    """
    lookup' :: (Eq k, Hashable k) => Cache k v -> k -> IO (Maybe v)
    -- lookup that leaves it there if it's expired
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(getTime(Monotonic()).__bind__)(lambda now: atomically(lookupSTM(False, key, cache, now)))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup_)  #149 (line in Coconut source)


_coconut_typevar_K_10 = _coconut.typing.TypeVar("_coconut_typevar_K_10", infer_variance=True)  #157 (line in Coconut source)
_coconut_typevar_V_9 = _coconut.typing.TypeVar("_coconut_typevar_V_9", infer_variance=True)  #157 (line in Coconut source)

@_coconut_tco  #157 (line in Coconut source)
def insertSTM(key: _coconut_typevar_K_10, x: _coconut_typevar_V_9, cache: Cache[_coconut_typevar_K_10, _coconut_typevar_V_9], expiration: Maybe[TimeSpec]) -> STM[Unit]:  #157 (line in Coconut source)
    """
    insertSTM :: (Eq k, Hashable k) => k -> v -> Cache k v -> Maybe TimeSpec -> STM ()
    -- until a Monotonic time
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(StmMap.insert)(CacheItem(x, expiration), key, cache.container)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertSTM)  #157 (line in Coconut source)


if TYPE_CHECKING:  #165 (line in Coconut source)
    _coconut_typevar_K_11 = _coconut.typing.TypeVar("_coconut_typevar_K_11", infer_variance=True)  #165 (line in Coconut source)
    _coconut_typevar_V_10 = _coconut.typing.TypeVar("_coconut_typevar_V_10", infer_variance=True)  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    def insert_(cache: Cache[_coconut_typevar_K_11, _coconut_typevar_V_10], duration: Maybe[TimeSpec], key: _coconut_typevar_K_11, x: _coconut_typevar_V_10) -> IO[Unit]:  #165 (line in Coconut source)
        """
    insert' :: (Eq k, Hashable k) => Cache k v -> Maybe TimeSpec -> k -> v -> IO ()
    -- for this long, whatever the default is
    """  #165 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #165 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(cache: Cache[_coconut_typevar_K_11, _coconut_typevar_V_10], duration: Maybe[TimeSpec], key: _coconut_typevar_K_11, x: _coconut_typevar_V_10) -> None:  #165 (line in Coconut source)
        if _coconut.isinstance(duration, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(duration, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #165 (line in Coconut source)
            pass  #165 (line in Coconut source)
        else:  #165 (line in Coconut source)
            _coconut.match_must_be_total(duration)  #165 (line in Coconut source)

else:  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    @_coconut_match_params('2 cache, duration, key, x', {"duration": 'Maybe[TimeSpec]', "return": 'IO[Unit]'})  #169 (line in Coconut source)
    def insert_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #165 (line in Coconut source)
        """
    insert' :: (Eq k, Hashable k) => Cache k v -> Maybe TimeSpec -> k -> v -> IO ()
    -- for this long, whatever the default is
    """  #165 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #165 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #165 (line in Coconut source)

        if TYPE_CHECKING:  #165 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #165 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #165 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #165 (line in Coconut source)
        if not _coconut_match_check_0:  #171 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #171 (line in Coconut source)
            if TYPE_CHECKING:  #171 (line in Coconut source)
                _coconut_match_set_name_cache = _coconut_sentinel  #171 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #171 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #171 (line in Coconut source)
                cache = _coconut_sentinel  #171 (line in Coconut source)
                key = _coconut_sentinel  #171 (line in Coconut source)
                x = _coconut_sentinel  #171 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("cache" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #171 (line in Coconut source)
                _coconut_match_set_name_cache = _coconut_match_args[0]  #171 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #171 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("key")  #171 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #171 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Nothing):  #171 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #171 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_5  #171 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #171 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #171 (line in Coconut source)
                        if not _coconut_match_kwargs:  #171 (line in Coconut source)
                            _coconut_match_check_0 = True  #171 (line in Coconut source)
            if _coconut_match_check_0:  #171 (line in Coconut source)
                cache = _coconut_match_set_name_cache  #171 (line in Coconut source)
                key = _coconut_match_set_name_key  #171 (line in Coconut source)
                x = _coconut_match_set_name_x  #171 (line in Coconut source)

                return _coconut_tail_call_of(atomically)(insertSTM(key, x, cache, nothing))  #171 (line in Coconut source)

        if not _coconut_match_check_0:  #172 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #172 (line in Coconut source)
            if TYPE_CHECKING:  #172 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #172 (line in Coconut source)
                _coconut_match_set_name_cache = _coconut_sentinel  #172 (line in Coconut source)
                _coconut_match_set_name_duration = _coconut_sentinel  #172 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #172 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #172 (line in Coconut source)
                cache = _coconut_sentinel  #172 (line in Coconut source)
                duration = _coconut_sentinel  #172 (line in Coconut source)
                key = _coconut_sentinel  #172 (line in Coconut source)
                x = _coconut_sentinel  #172 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("cache" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                _coconut_match_set_name_cache = _coconut_match_args[0]  #172 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #172 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("key")  #172 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #172 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Just):  #172 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1)  # type: _coconut_matched_fields  #172 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_9  #172 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10  #172 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #172 (line in Coconut source)
                        _coconut_match_set_name_duration = _coconut_match_temp_11[0]  #172 (line in Coconut source)
                        if not _coconut_match_kwargs:  #172 (line in Coconut source)
                            _coconut_match_check_0 = True  #172 (line in Coconut source)
            if _coconut_match_check_0:  #172 (line in Coconut source)
                cache = _coconut_match_set_name_cache  #172 (line in Coconut source)
                duration = _coconut_match_set_name_duration  #172 (line in Coconut source)
                key = _coconut_match_set_name_key  #172 (line in Coconut source)
                x = _coconut_match_set_name_x  #172 (line in Coconut source)

                return _coconut_tail_call_of(getTime(Monotonic()).__bind__)(lambda now: atomically(insertSTM(key, x, cache, Just(now + duration))))  #173 (line in Coconut source)



        if _coconut_match_check_0 is False:  #165 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def insert_[K, V]:', _coconut_match_args, _coconut_match_kwargs)  #165 (line in Coconut source)




_coconut_typevar_K_12 = _coconut.typing.TypeVar("_coconut_typevar_K_12", infer_variance=True)  #176 (line in Coconut source)
_coconut_typevar_V_11 = _coconut.typing.TypeVar("_coconut_typevar_V_11", infer_variance=True)  #176 (line in Coconut source)

@_coconut_tco  #176 (line in Coconut source)
def insert(cache: Cache[_coconut_typevar_K_12, _coconut_typevar_V_11], key: _coconut_typevar_K_12, x: _coconut_typevar_V_11) -> IO[Unit]:  #176 (line in Coconut source)
    """
    insert :: (Eq k, Hashable k) => Cache k v -> k -> v -> IO ()
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of(insert_)(cache, cache.defaultExpiration, key, x)  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #176 (line in Coconut source)


_coconut_typevar_K_13 = _coconut.typing.TypeVar("_coconut_typevar_K_13", infer_variance=True)  #183 (line in Coconut source)
_coconut_typevar_V_12 = _coconut.typing.TypeVar("_coconut_typevar_V_12", infer_variance=True)  #183 (line in Coconut source)

@do  #183 (line in Coconut source)
async def fetchWithCache(cache: Cache[_coconut_typevar_K_13, _coconut_typevar_V_12], key: _coconut_typevar_K_13, func: _coconut.typing.Callable[[_coconut_typevar_K_13], T.Any]) -> T.Any:  #184 (line in Coconut source)
    """
    fetchWithCache :: (Eq k, Hashable k, MonadIO m) => Cache k v -> k -> (k -> m v) -> m v
    -- what's at key, or else what func gives, which is inserted
    """  #188 (line in Coconut source)
    found = await liftIO(lookup(cache, key))  #189 (line in Coconut source)
    _coconut_case_match_to_1 = found  #190 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #191 (line in Coconut source)
    if TYPE_CHECKING:  #191 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #191 (line in Coconut source)
        x = _coconut_sentinel  #191 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #191 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #191 (line in Coconut source)
        if _coconut_match_temp_12 is not None:  #191 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_12[0]  #191 (line in Coconut source)
            _coconut_case_match_check_1 = True  #191 (line in Coconut source)
    if _coconut_case_match_check_1:  #191 (line in Coconut source)
        x = _coconut_match_set_name_x  #191 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #191 (line in Coconut source)
        return pure(x)  #192 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #193 (line in Coconut source)
        new = await func(key)  #194 (line in Coconut source)
        return (seqM)(liftIO(insert(cache, key, new)), pure(new))  #195 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(fetchWithCache)  #183 (line in Coconut source)


_coconut_typevar_K_14 = _coconut.typing.TypeVar("_coconut_typevar_K_14", infer_variance=True)  #198 (line in Coconut source)

@_coconut_tco  #198 (line in Coconut source)
def keysSTM(cache: Cache[_coconut_typevar_K_14, T.Any]) -> STM[T.List[_coconut_typevar_K_14]]:  #198 (line in Coconut source)
    """
    keysSTM :: Cache k v -> STM [k]
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda entries: [k for k, _ in entries], _entries(cache))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keysSTM)  #198 (line in Coconut source)


_coconut_typevar_K_15 = _coconut.typing.TypeVar("_coconut_typevar_K_15", infer_variance=True)  #205 (line in Coconut source)

@_coconut_tco  #205 (line in Coconut source)
def keys(cache: Cache[_coconut_typevar_K_15, T.Any]) -> IO[T.List[_coconut_typevar_K_15]]:  #205 (line in Coconut source)
    """
    keys :: Cache k v -> IO [k]
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(keysSTM(cache))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keys)  #205 (line in Coconut source)


_coconut_typevar_K_16 = _coconut.typing.TypeVar("_coconut_typevar_K_16", infer_variance=True)  #212 (line in Coconut source)
_coconut_typevar_V_13 = _coconut.typing.TypeVar("_coconut_typevar_V_13", infer_variance=True)  #212 (line in Coconut source)

@_coconut_tco  #212 (line in Coconut source)
def filterWithKey(pred: _coconut.typing.Callable[[_coconut_typevar_K_16, _coconut_typevar_V_13], bool], cache: Cache[_coconut_typevar_K_16, _coconut_typevar_V_13]) -> IO[Unit]:  #212 (line in Coconut source)
    """
    filterWithKey :: (Eq k, Hashable k) => (k -> v -> Bool) -> Cache k v -> IO ()
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(_keeping(lambda k, entry: pred(k, entry.item), cache))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterWithKey)  #212 (line in Coconut source)


_coconut_typevar_K_17 = _coconut.typing.TypeVar("_coconut_typevar_K_17", infer_variance=True)  #219 (line in Coconut source)
_coconut_typevar_V_14 = _coconut.typing.TypeVar("_coconut_typevar_V_14", infer_variance=True)  #219 (line in Coconut source)

@_coconut_tco  #219 (line in Coconut source)
def _keeping(pred: _coconut.typing.Callable[[_coconut_typevar_K_17, CacheItem[_coconut_typevar_V_14]], bool], cache: Cache[_coconut_typevar_K_17, _coconut_typevar_V_14]) -> STM[Unit]:  #219 (line in Coconut source)
    """Deletes the entries that pred isn't true of."""  #220 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_entries(cache), _coconut_lambda_partial(traverse_, lambda entry: pure(()) if pred(*entry) else deleteSTM(entry[0], cache)))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keeping)  #219 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def purge(cache: Cache[T.Any, T.Any]) -> IO[Unit]:  #224 (line in Coconut source)
    """
    purge :: (Eq k, Hashable k) => Cache k v -> IO ()
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(StmMap.reset(cache.container))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(purge)  #224 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def purgeExpiredSTM(cache: Cache[T.Any, T.Any], now: TimeSpec) -> STM[Unit]:  #231 (line in Coconut source)
    """
    purgeExpiredSTM :: (Eq k, Hashable k) => Cache k v -> TimeSpec -> STM ()
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(_keeping)(lambda _, entry: not _is_expired(now, entry.itemExpiration), cache)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(purgeExpiredSTM)  #231 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def purgeExpired(cache: Cache[T.Any, T.Any]) -> IO[Unit]:  #238 (line in Coconut source)
    """
    purgeExpired :: (Eq k, Hashable k) => Cache k v -> IO ()
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(getTime(Monotonic()).__bind__)(lambda now: atomically(purgeExpiredSTM(cache, now)))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(purgeExpired)  #238 (line in Coconut source)


_coconut_typevar_K_18 = _coconut.typing.TypeVar("_coconut_typevar_K_18", infer_variance=True)  #245 (line in Coconut source)
_coconut_typevar_V_15 = _coconut.typing.TypeVar("_coconut_typevar_V_15", infer_variance=True)  #245 (line in Coconut source)

@_coconut_tco  #245 (line in Coconut source)
def toList(cache: Cache[_coconut_typevar_K_18, _coconut_typevar_V_15]) -> IO[T.List[(_coconut.typing.Tuple[_coconut_typevar_K_18, _coconut_typevar_V_15, Maybe[TimeSpec]])]]:  #245 (line in Coconut source)
    """
    toList :: Cache k v -> IO [(k, v, Maybe TimeSpec)]
    -- with the Monotonic time that each expires at
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda entries: [(k, x, expiration) for k, (x, expiration) in entries], atomically(_entries(cache)))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #245 (line in Coconut source)


__all__ = [  #253 (line in Coconut source)
    "purgeExpired",  #254 (line in Coconut source)
    "CacheItem",  #255 (line in Coconut source)
    "Cache",  #256 (line in Coconut source)
    "newCacheSTM",  #257 (line in Coconut source)
    "newCache",  #258 (line in Coconut source)
    "defaultExpiration",  #259 (line in Coconut source)
    "setDefaultExpiration",  #260 (line in Coconut source)
    "copyCache",  #261 (line in Coconut source)
    "sizeSTM",  #262 (line in Coconut source)
    "size",  #263 (line in Coconut source)
    "deleteSTM",  #264 (line in Coconut source)
    "delete",  #265 (line in Coconut source)
    "lookup",  #266 (line in Coconut source)
    "lookup_",  #267 (line in Coconut source)
    "insertSTM",  #268 (line in Coconut source)
    "insert_",  #269 (line in Coconut source)
    "insert",  #270 (line in Coconut source)
    "keysSTM",  #271 (line in Coconut source)
    "keys",  #272 (line in Coconut source)
    "filterWithKey",  #273 (line in Coconut source)
    "purge",  #274 (line in Coconut source)
    "purgeExpiredSTM",  #275 (line in Coconut source)
    "toList"]  #276 (line in Coconut source)
