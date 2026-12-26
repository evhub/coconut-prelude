#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9c12375e

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Haxl/Core/RequestStore.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Haxl.Core.RequestStore: requests that are waiting to be fetched, together.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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

from prelude.Haxl.Core.DataSource import BlockedFetch  #7 (line in Coconut source)
from prelude.Haxl.Core.DataSource import dataSourceName  #7 (line in Coconut source)
from prelude.Haxl.Core.DataSource import sourceOf  #7 (line in Coconut source)
from prelude.Haxl.Core.Stats import CallId  #8 (line in Coconut source)


class BlockedFetches(_coconut.NamedTuple("BlockedFetches", [("source", 'type'), ("fetches", 'T.Any'), ("callIds", 'T.Any')])):  #11 (line in Coconut source)
    """
    data BlockedFetches u
        = forall r. DataSource u r => BlockedFetches [BlockedFetch r] [BlockedFetchInternal]
    -- requests to the same data source, latest first, and the numbers that they have
    """  #16 (line in Coconut source)


    __slots__ = ()  #11 (line in Coconut source)
    _coconut_is_data = True  #11 (line in Coconut source)
    __match_args__ = ('source', 'fetches', 'callIds')  #11 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #11 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #11 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #11 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #11 (line in Coconut source)
    def __eq__(self, other):  #11 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #11 (line in Coconut source)
    def __hash__(self):  #11 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #11 (line in Coconut source)
    if not TYPE_CHECKING:  #11 (line in Coconut source)
        source: type  #11 (line in Coconut source)
        fetches: T.Any  #11 (line in Coconut source)
        callIds: T.Any  #11 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #11 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #11 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #11 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #11 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #11 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (source, fetches, callIds,) = _coconut.data_field_getters(3)  #11 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #11 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('source', 'fetches', 'callIds'))  #11 (line in Coconut source)

class RequestStore(_coconut.NamedTuple("RequestStore", [("stored", 'frozendict[type, BlockedFetches]')])):  #19 (line in Coconut source)
    """
    newtype RequestStore u
    -- the requests to each data source
    """  #23 (line in Coconut source)


    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('stored',)  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        stored: frozendict[type, BlockedFetches]  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (stored,) = _coconut.data_field_getters(1)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('stored',))  #19 (line in Coconut source)

noRequests: RequestStore = RequestStore(frozendict())  #26 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #26 (line in Coconut source)


def isEmpty(store: RequestStore) -> bool:  #29 (line in Coconut source)
    """
    isEmpty :: RequestStore u -> Bool
    """  #32 (line in Coconut source)
    return not store.stored  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmpty)  #29 (line in Coconut source)


def addRequest(  #36 (line in Coconut source)
    fetch: BlockedFetch[T.Any],  #37 (line in Coconut source)
    callId: CallId,  #38 (line in Coconut source)
    store: RequestStore  #39 (line in Coconut source)
    ) -> RequestStore:  #40 (line in Coconut source)
    """
    addRequest
        :: DataSource u r
        => BlockedFetch r -> BlockedFetchInternal -> RequestStore u -> RequestStore u
    """  #45 (line in Coconut source)
    _coconut_where_source_0 = sourceOf(type(fetch.req))  #49 (line in Coconut source)
    _coconut_where_before_0 = store.stored.get(_coconut_where_source_0, BlockedFetches(_coconut_where_source_0, (), ()))  #50 (line in Coconut source)


    return RequestStore(store.stored | {  #46 (line in Coconut source)
        _coconut_where_source_0: BlockedFetches(_coconut_where_source_0, (fetch, _coconut_where_before_0.fetches), (callId, _coconut_where_before_0.callIds))})  #47 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(addRequest)  #36 (line in Coconut source)


def _unlinked(linked: T.Any) -> _coconut.typing.Sequence[T.Any]:  #53 (line in Coconut source)
    return [*(map)(_coconut.operator.itemgetter((0)), (takewhile)(bool, iterate((_coconut.operator.itemgetter((1))), linked))),]  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unlinked)  #53 (line in Coconut source)


def contents(store: RequestStore) -> _coconut.typing.Sequence[BlockedFetches]:  #57 (line in Coconut source)
    """
    contents :: RequestStore u -> [BlockedFetches u]
    """  #60 (line in Coconut source)
    return [  #61 (line in Coconut source)
        BlockedFetches(source, _unlinked(fetches), _unlinked(callIds))  #62 (line in Coconut source)
        for source, fetches, callIds in store.stored.values()]  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contents)  #57 (line in Coconut source)


def getSize(store: RequestStore) -> int:  #67 (line in Coconut source)
    """
    getSize :: RequestStore u -> Int
    -- how many data sources there are requests to
    """  #71 (line in Coconut source)
    return len(store.stored)  #72 (line in Coconut source)


#: how many requests of each type each data source is working on
if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSize)  #67 (line in Coconut source)


class ReqCountMap(_coconut.NamedTuple("ReqCountMap", [("counts", 'frozendict[str, frozendict[type, int]]')])):  #76 (line in Coconut source)
    """
    newtype ReqCountMap = ReqCountMap (Map Text (Map TypeRep Int))
    -- how many requests each data source is working on
    """  #80 (line in Coconut source)


    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('counts',)  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        counts: frozendict[str, frozendict[type, int]]  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (counts,) = _coconut.data_field_getters(1)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('counts',))  #76 (line in Coconut source)

emptyReqCounts: ReqCountMap = ReqCountMap(frozendict())  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)


def addToCountMap(source: type, n: int, counts: ReqCountMap) -> ReqCountMap:  #86 (line in Coconut source)
    """
    addToCountMap :: Proxy r -> Int -> ReqCountMap -> ReqCountMap
    """  #89 (line in Coconut source)
    _coconut_where_name_0 = dataSourceName(source)  #93 (line in Coconut source)
    _coconut_where_before_1: frozendict[type, int] = counts.counts.get(_coconut_where_name_0, frozendict())  #94 (line in Coconut source)


    return ReqCountMap(counts.counts | {  #90 (line in Coconut source)
        _coconut_where_name_0: _coconut_where_before_1 | {source: _coconut_where_before_1.get(source, 0) + n}})  #91 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(addToCountMap)  #86 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def subFromCountMap(source: type, n: int, counts: ReqCountMap) -> ReqCountMap:  #97 (line in Coconut source)
    """
    subFromCountMap :: Proxy r -> Int -> ReqCountMap -> ReqCountMap
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(addToCountMap)(source, -n, counts)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subFromCountMap)  #97 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def getMapFromRCMap(counts: ReqCountMap) -> frozendict[str, frozendict[type, int]]:  #104 (line in Coconut source)
    """
    getMapFromRCMap :: ReqCountMap -> Map Text (Map TypeRep Int)
    -- without what's finished
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({  #109 (line in Coconut source)
        name: working for name, working in (  #110 (line in Coconut source)
            (name, frozendict({tp: n for tp, n in by_type.items() if n > 0}))  #111 (line in Coconut source)
            for name, by_type in counts.counts.items()  #112 (line in Coconut source)
        ) if working})  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getMapFromRCMap)  #104 (line in Coconut source)


def filterRCMap(counts: ReqCountMap) -> ReqCountMap:  #117 (line in Coconut source)
    """
    filterRCMap :: ReqCountMap -> ReqCountMap
    """  #120 (line in Coconut source)
    return ReqCountMap(getMapFromRCMap(counts))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterRCMap)  #117 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def getSummaryMapFromRCMap(counts: ReqCountMap) -> frozendict[str, int]:  #124 (line in Coconut source)
    """
    getSummaryMapFromRCMap :: ReqCountMap -> HashMap Text Int
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({  #128 (line in Coconut source)
        name: sum(by_type.values()) for name, by_type in getMapFromRCMap(counts).items()})  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSummaryMapFromRCMap)  #124 (line in Coconut source)


__all__ = [  #133 (line in Coconut source)
    "BlockedFetches",  #134 (line in Coconut source)
    "RequestStore",  #135 (line in Coconut source)
    "noRequests",  #136 (line in Coconut source)
    "isEmpty",  #137 (line in Coconut source)
    "addRequest",  #138 (line in Coconut source)
    "contents",  #139 (line in Coconut source)
    "getSize",  #140 (line in Coconut source)
    "ReqCountMap",  #141 (line in Coconut source)
    "emptyReqCounts",  #142 (line in Coconut source)
    "addToCountMap",  #143 (line in Coconut source)
    "subFromCountMap",  #144 (line in Coconut source)
    "getMapFromRCMap",  #145 (line in Coconut source)
    "filterRCMap",  #146 (line in Coconut source)
    "getSummaryMapFromRCMap"]  #147 (line in Coconut source)
