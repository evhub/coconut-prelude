#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4f7f1548

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Haxl/Core/DataCache.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Haxl.Core.DataCache: what each request resulted in.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)


from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.io import unIO  #8 (line in Coconut source)
from prelude.base.show import show  #9 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Nothing  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)


class CacheEntry(_coconut.NamedTuple("CacheEntry", [("req", 'T.Any'), ("showReq", '_coconut.typing.Callable[[T.Any], str]'), ("showRes", '_coconut.typing.Callable[[T.Any], str]'), ("item", 'T.Any')])):  #13 (line in Coconut source)
    """A request, how to show it and its result, and what is known about it."""  #14 (line in Coconut source)


    # (Haskell has a table for each type of request. In Python, 1 == True, so types are part of the keys)
    __slots__ = ()  #13 (line in Coconut source)
    _coconut_is_data = True  #13 (line in Coconut source)
    __match_args__ = ('req', 'showReq', 'showRes', 'item')  #13 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #13 (line in Coconut source)
    def __eq__(self, other):  #13 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #13 (line in Coconut source)
    def __hash__(self):  #13 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        req: T.Any  #13 (line in Coconut source)
        showReq: _coconut.typing.Callable[[T.Any], str]  #13 (line in Coconut source)
        showRes: _coconut.typing.Callable[[T.Any], str]  #13 (line in Coconut source)
        item: T.Any  #13 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #13 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #13 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #13 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #13 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #13 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (req, showReq, showRes, item,) = _coconut.data_field_getters(4)  #13 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #13 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('req', 'showReq', 'showRes', 'item'))  #13 (line in Coconut source)

class DataCache(_coconut.NamedTuple("DataCache", [("table", 'dict[(_coconut.typing.Tuple[type, T.Any]), CacheEntry]')])):  #18 (line in Coconut source)
    """
    newtype DataCache res
    -- a mutable table from requests to results
    """  #22 (line in Coconut source)

    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('table',)  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        table: dict[(_coconut.typing.Tuple[type, T.Any]), CacheEntry]  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (table,) = _coconut.data_field_getters(1)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)

    def __repr__(self) -> str:  #24 (line in Coconut source)
        return f"<DataCache of {len(self.table)}>"  #24 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('table',))  #24 (line in Coconut source)

def newDataCache() -> DataCache:  #27 (line in Coconut source)
    return DataCache({})  #27 (line in Coconut source)


#: emptyDataCache :: IO (DataCache res)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(newDataCache)  #27 (line in Coconut source)


emptyDataCache: IO[DataCache] = IO(newDataCache)  #31 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #31 (line in Coconut source)


def _put(cache: DataCache, entry: CacheEntry) -> Unit:  #34 (line in Coconut source)
    cache.table[(type(entry.req), entry.req)] = entry  # NOQA (it's a mutable table)  #35 (line in Coconut source)
    return ()  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put)  #34 (line in Coconut source)


def notShowable(_: T.Any) -> str:  #39 (line in Coconut source)
    raise ValueError("insertNotShowable")  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notShowable)  #39 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def insertWithShow(  #43 (line in Coconut source)
    showReq: _coconut.typing.Callable[[T.Any], str],  #44 (line in Coconut source)
    showRes: _coconut.typing.Callable[[T.Any], str],  #45 (line in Coconut source)
    req: T.Any,  #46 (line in Coconut source)
    item: T.Any,  #47 (line in Coconut source)
    cache: DataCache  #48 (line in Coconut source)
    ) -> IO[Unit]:  #49 (line in Coconut source)
    """
    insertWithShow
        :: (req a -> String) -> (a -> String) -> req a -> res a -> DataCache res -> IO ()
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _put(cache, CacheEntry(req, showReq, showRes, item)))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertWithShow)  #43 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def insert(req: T.Any, item: T.Any, cache: DataCache) -> IO[Unit]:  #57 (line in Coconut source)
    """
    insert :: req a -> res a -> DataCache res -> IO ()
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(insertWithShow)(show, show, req, item, cache)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #57 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def insertNotShowable(req: T.Any, item: T.Any, cache: DataCache) -> IO[Unit]:  #64 (line in Coconut source)
    """
    insertNotShowable :: req a -> res a -> DataCache res -> IO ()
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(insertWithShow)(notShowable, notShowable, req, item, cache)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertNotShowable)  #64 (line in Coconut source)


def found(req: T.Any, cache: DataCache) -> T.Any:  #71 (line in Coconut source)
    """What's known about a request, or None."""  #72 (line in Coconut source)
    _coconut_where_entry_0 = cache.table.get((type(req), req))  #74 (line in Coconut source)


    return None if _coconut_where_entry_0 is None else _coconut_where_entry_0.item  #73 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(found)  #71 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def lookup(req: T.Any, cache: DataCache) -> IO[Maybe[T.Any]]:  #77 (line in Coconut source)
    """
    lookup :: req a -> DataCache res -> IO (Maybe (res a))
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: nothing if (item := found(req, cache)) is None else Just(item))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #77 (line in Coconut source)


def filtered(pred: _coconut.typing.Callable[[T.Any], bool], cache: DataCache) -> DataCache:  #84 (line in Coconut source)
    return DataCache({  #84 (line in Coconut source)
        key: entry for key, entry in cache.table.items() if pred(entry.item)})  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filtered)  #84 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def filter(pred: _coconut.typing.Callable[[T.Any], IO[bool]], cache: DataCache) -> IO[DataCache]:  #89 (line in Coconut source)
    """
    filter :: (forall a. res a -> IO Bool) -> DataCache res -> IO (DataCache res)
    -- a new table of only some of the results
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: filtered(lambda item: unIO(pred(item)), cache))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #89 (line in Coconut source)


def _byType(cache: DataCache) -> T.Mapping[type, _coconut.typing.Sequence[CacheEntry]]:  #97 (line in Coconut source)
    return (collectby)(lambda entry: type(entry.req), cache.table.values())  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_byType)  #97 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def showCache(  #101 (line in Coconut source)
    cache: DataCache,  #102 (line in Coconut source)
    readRes: _coconut.typing.Callable[[T.Any], IO[Maybe[Either[BaseException, T.Any]]]]  #103 (line in Coconut source)
    ) -> IO[_coconut.typing.Sequence[(_coconut.typing.Tuple[type, _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Either[BaseException, str]])]])]]:  #104 (line in Coconut source)
    """
    showCache
        :: DataCache res
        -> (forall a. res a -> IO (Maybe (Either SomeException a)))
        -> IO [(TypeRep, [(String, Either SomeException String)])]
    -- all of the requests that have results, and those
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: [(  #112 (line in Coconut source)
            tp, [  #114 (line in Coconut source)
                *flatten(  #116 (line in Coconut source)
                    (_showEntry(entry, unIO(readRes(entry.item))) for entry in entries)),])  #117 (line in Coconut source)
        for tp, entries in _byType(cache).items()])  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showCache)  #101 (line in Coconut source)


if TYPE_CHECKING:  #125 (line in Coconut source)
    def _showEntry(entry: CacheEntry, result: Maybe[Either[BaseException, T.Any]]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Either[BaseException, str]])]:  #125 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #125 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #125 (line in Coconut source)
                pass  #125 (line in Coconut source)
            elif _coconut.isinstance(result, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #125 (line in Coconut source)
                _coconut.match_unhandled(result)  #125 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(result))[0]  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #125 (line in Coconut source)
                    pass  #125 (line in Coconut source)
                else:  #125 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #125 (line in Coconut source)
            else:  #125 (line in Coconut source)
                _coconut.match_must_be_total(result)  #125 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #130 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #132 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #132 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #130 (line in Coconut source)
        if _coconut.is_instance(result, _coconut_case_instance_0):  #130 (line in Coconut source)
            return []  #130 (line in Coconut source)
        if _coconut.isinstance(result, Just) and _coconut.bool():  #131 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(result))[0]  #131 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Left)  #131 (line in Coconut source)
            exc = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_item_0))[0]  #131 (line in Coconut source)
            return [(entry.showReq(entry.req), Left(exc)),]  #131 (line in Coconut source)
        if _coconut.isinstance(result, Just) and _coconut.bool():  #132 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(result))[0]  #132 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Right)  #132 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_item_1))[0]  #132 (line in Coconut source)
            return [(entry.showReq(entry.req), Right(entry.showRes(x))),]  #132 (line in Coconut source)


        raise _coconut.NotImplementedError  #125 (line in Coconut source)
else:  #125 (line in Coconut source)
    @_coconut_match_params('2 entry, result', {"entry": 'CacheEntry', "result": 'Maybe[Either[BaseException, T.Any]]', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, Either[BaseException, str]])]'})  #125 (line in Coconut source)
    def _showEntry(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #125 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #125 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
        if not TYPE_CHECKING:  #125 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #125 (line in Coconut source)
        if not _coconut_match_check_0:  #130 (line in Coconut source)
            if _coconut_match_args_len == 2:  #130 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #130 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #130 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #130 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #130 (line in Coconut source)
                        if not _coconut_match_kwargs:  #130 (line in Coconut source)
                            _coconut_match_check_0 = True  #130 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #130 (line in Coconut source)
                        _coconut_match_check_0 = None  #130 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, Nothing, 'Nothing', 0, ())  #130 (line in Coconut source)
            if _coconut_match_check_0:  #130 (line in Coconut source)

                return []  #130 (line in Coconut source)

        if not _coconut_match_check_0:  #131 (line in Coconut source)
            if not TYPE_CHECKING:  #131 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_match_args_len == 2 else False  #131 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #131 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("entry" not in _coconut_match_kwargs):  #131 (line in Coconut source)
                    _coconut_match_set_name_entry = _coconut_match_args[0]  #131 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #131 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #131 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #131 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_temp_0[0]  #131 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_4, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #131 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Left, 'Left', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
                                if _coconut_match_temp_5 is not None:  #131 (line in Coconut source)
                                    _coconut_match_set_name_exc = _coconut_match_temp_5[0]  #131 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #131 (line in Coconut source)
                                        _coconut_match_check_0 = True  #131 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #131 (line in Coconut source)
                                    _coconut_match_check_0 = None  #131 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_4, Left, 'Left', 1, ())  #131 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #131 (line in Coconut source)
                            _coconut_match_check_0 = None  #131 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_3, Just, 'Just', 1, ())  #131 (line in Coconut source)
                if _coconut_match_check_0:  #131 (line in Coconut source)
                    entry = _coconut_match_set_name_entry  #131 (line in Coconut source)
                    exc = _coconut_match_set_name_exc  #131 (line in Coconut source)

                    return [(entry.showReq(entry.req), Left(exc)),]  #131 (line in Coconut source)

        if not _coconut_match_check_0:  #132 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #132 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("entry" not in _coconut_match_kwargs):  #132 (line in Coconut source)
                    _coconut_match_set_name_entry = _coconut_match_args[0]  #132 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #132 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_6, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #132 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_6 else _coconut_match_temp_6  # type: _coconut_matched_fields  #132 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #132 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_temp_7[0]  #132 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_8, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #132 (line in Coconut source)
                                _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Right, 'Right', 1)  # type: _coconut_matched_fields  #132 (line in Coconut source)
                                if _coconut_match_temp_9 is not None:  #132 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_9[0]  #132 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #132 (line in Coconut source)
                                        _coconut_match_check_0 = True  #132 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #132 (line in Coconut source)
                                    _coconut_match_check_0 = None  #132 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_8, Right, 'Right', 1, ())  #132 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #132 (line in Coconut source)
                            _coconut_match_check_0 = None  #132 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_6, Just, 'Just', 1, ())  #132 (line in Coconut source)
                if _coconut_match_check_0:  #132 (line in Coconut source)
                    entry = _coconut_match_set_name_entry  #132 (line in Coconut source)
                    x = _coconut_match_set_name_x  #132 (line in Coconut source)

                    return [(entry.showReq(entry.req), Right(entry.showRes(x))),]  #132 (line in Coconut source)



        if not _coconut_match_check_0:  #125 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _showEntry', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #125 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #143 (line in Coconut source)
def readCache(  #135 (line in Coconut source)
    cache: DataCache,  #136 (line in Coconut source)
    readRes: _coconut.typing.Callable[[T.Any], IO[_coconut_typevar_A_0]]  #137 (line in Coconut source)
    ) -> IO[_coconut.typing.Sequence[(_coconut.typing.Tuple[type, _coconut.typing.Sequence[Either[BaseException, _coconut_typevar_A_0]]])]]:  #138 (line in Coconut source)
    """
    readCache
        :: DataCache res -> (forall a. res a -> IO ret)
        -> IO [(TypeRep, [Either SomeException ret])]
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: [  #144 (line in Coconut source)
        (tp, [_attempted(readRes(entry.item)) for entry in entries])  #145 (line in Coconut source)
        for tp, entries in _byType(cache).items()])  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readCache)  #135 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #150 (line in Coconut source)

@_coconut_tco  #151 (line in Coconut source)
def _attempted(io: IO[_coconut_typevar_A_1]) -> Either[BaseException, _coconut_typevar_A_1]:  #150 (line in Coconut source)
    try:  #151 (line in Coconut source)
        return Right(unIO(io))  #152 (line in Coconut source)
    except Exception as exc:  #153 (line in Coconut source)
        return _coconut_tail_call_of(Left)(exc)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attempted)  #150 (line in Coconut source)


__all__ = [  #157 (line in Coconut source)
    "CacheEntry",  #158 (line in Coconut source)
    "DataCache",  #159 (line in Coconut source)
    "newDataCache",  #160 (line in Coconut source)
    "emptyDataCache",  #161 (line in Coconut source)
    "notShowable",  #162 (line in Coconut source)
    "insertWithShow",  #163 (line in Coconut source)
    "insert",  #164 (line in Coconut source)
    "insertNotShowable",  #165 (line in Coconut source)
    "found",  #166 (line in Coconut source)
    "lookup",  #167 (line in Coconut source)
    "filtered",  #168 (line in Coconut source)
    "filter",  #169 (line in Coconut source)
    "showCache",  #170 (line in Coconut source)
    "readCache"]  #171 (line in Coconut source)
