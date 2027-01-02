#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x96a7a075

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Network/Wreq/Cache.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wreq.Cache: keeps the responses that servers say can be kept.

    @do
    async def main() -> IO[Unit]:
        cache = await cacheStore(10)           # for up to 10 responses
        sesh = await newSession
        cached = sesh |> seshRun %~ (run => (s, act) => run(s, cache(act)))
        await S.get(cached, url)
        return S.get(cached, url)              # doesn't ask the server again

Only a response that says how long it's good for (with Expires, or max-age in
Cache-Control) is kept, unlike in Haskell, where one that says nothing, or that
says no-store, is kept forever.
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

from prelude.base.classes import fmap  #19 (line in Coconut source)
from prelude.base.classes import asTypeOf  #19 (line in Coconut source)
from prelude.base.do_notation import do  #20 (line in Coconut source)
from prelude.base.io import IO  #21 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #22 (line in Coconut source)
from prelude.Data.Maybe import isJust  #22 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import Nothing  #23 (line in Coconut source)
from prelude.base.types import either  #23 (line in Coconut source)
from prelude.base.types import maybe  #23 (line in Coconut source)
from prelude.base.types import nothing  #23 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import Parser  #24 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import char  #24 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import endOfInput  #24 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import inClass  #24 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import option  #24 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import parseOnly  #24 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import sepBy1  #24 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import skipSpace  #24 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import takeWhile1  #24 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import takeWhile  #24 (line in Coconut source)
from prelude.Data.Cache.LRU import LRU  #36 (line in Coconut source)
from prelude.Data.Cache.LRU import delete  #36 (line in Coconut source)
from prelude.Data.Cache.LRU import insert  #36 (line in Coconut source)
from prelude.Data.Cache.LRU import lookup  #36 (line in Coconut source)
from prelude.Data.Cache.LRU import newLRU  #36 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #37 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef_  #38 (line in Coconut source)
from prelude.Data.IORef import newIORef  #38 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #39 (line in Coconut source)
from prelude.Data.Time.Clock import addUTCTime  #39 (line in Coconut source)
from prelude.Data.Time.Clock import getCurrentTime  #39 (line in Coconut source)
from prelude.Data.Time.Format import defaultTimeLocale  #40 (line in Coconut source)
from prelude.Data.Time.Format import parseTimeM  #40 (line in Coconut source)
from prelude.Network.HTTP.Client import Response  #41 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import HeaderName  #42 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hCacheControl  #42 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hDate  #42 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hExpires  #42 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hVary  #42 (line in Coconut source)
from prelude.Network.Wreq.Types import CacheEntry  #49 (line in Coconut source)
from prelude.Network.Wreq.Types import Req  #49 (line in Coconut source)
from prelude.Network.Wreq.Types import Run  #49 (line in Coconut source)
from prelude.Network.Wreq.Types import reqURL  #49 (line in Coconut source)


# Cache-Control headers:


#: type Seconds = Int
if TYPE_CHECKING:  #56 (line in Coconut source)
    Seconds = _coconut.TypeAliasType("Seconds", 'int')  # type: _coconut.typing.TypeAlias  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    Seconds = _coconut_type_alias('Seconds', 'int', _coconut.globals())  #56 (line in Coconut source)



class _coconut_union_CacheResponse(_coconut.union_base):  #59 (line in Coconut source)
    """
    data CacheResponse age
        = Public | Private [HeaderName] | NoCache [HeaderName] | NoStore | NoTransform | MustRevalidate
        | ProxyRevalidate | MaxAge age | SMaxAge age | Extension
    -- something that a Cache-Control header says
    """  #65 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    if TYPE_CHECKING:  #59 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Public], _coconut.typing.Type[Private], _coconut.typing.Type[NoCache], _coconut.typing.Type[NoStore], _coconut.typing.Type[NoTransform], _coconut.typing.Type[MustRevalidate], _coconut.typing.Type[ProxyRevalidate], _coconut.typing.Type[MaxAge], _coconut.typing.Type[SMaxAge], _coconut.typing.Type[Extension]], ...]]'  #59 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CacheResponse]]'  #59 (line in Coconut source)
    else:  #59 (line in Coconut source)
        _coconut_union_variants = ('Public', 'Private', 'NoCache', 'NoStore', 'NoTransform', 'MustRevalidate', 'ProxyRevalidate', 'MaxAge', 'SMaxAge', 'Extension')  #59 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_CacheResponse = _coconut.class_named(_coconut_py_str('CacheResponse'))(_coconut_union_CacheResponse)  #59 (line in Coconut source)
class Public(_coconut_union_CacheResponse, _coconut.collections.namedtuple("Public", ()), _coconut.union_variant):  #66 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ()  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)

class Private(_coconut_union_CacheResponse, _coconut.NamedTuple("Private", [("headers", '_coconut.typing.Sequence[HeaderName]')]), _coconut.union_variant):  #67 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('headers',)  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        headers: _coconut.typing.Sequence[HeaderName]  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (headers,) = _coconut.data_field_getters(1)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('headers',))  #67 (line in Coconut source)
class NoCache(_coconut_union_CacheResponse, _coconut.NamedTuple("NoCache", [("headers", '_coconut.typing.Sequence[HeaderName]')]), _coconut.union_variant):  #68 (line in Coconut source)
    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('headers',)  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        headers: _coconut.typing.Sequence[HeaderName]  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (headers,) = _coconut.data_field_getters(1)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('headers',))  #68 (line in Coconut source)
class NoStore(_coconut_union_CacheResponse, _coconut.collections.namedtuple("NoStore", ()), _coconut.union_variant):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ()  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)

class NoTransform(_coconut_union_CacheResponse, _coconut.collections.namedtuple("NoTransform", ()), _coconut.union_variant):  #70 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ()  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)

class MustRevalidate(_coconut_union_CacheResponse, _coconut.collections.namedtuple("MustRevalidate", ()), _coconut.union_variant):  #71 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ()  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)

class ProxyRevalidate(_coconut_union_CacheResponse, _coconut.collections.namedtuple("ProxyRevalidate", ()), _coconut.union_variant):  #72 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ()  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)

class MaxAge(_coconut_union_CacheResponse, _coconut.NamedTuple("MaxAge", [("age", 'Seconds')]), _coconut.union_variant):  #73 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('age',)  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        age: Seconds  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (age,) = _coconut.data_field_getters(1)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('age',))  #73 (line in Coconut source)
class SMaxAge(_coconut_union_CacheResponse, _coconut.NamedTuple("SMaxAge", [("age", 'Seconds')]), _coconut.union_variant):  #74 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ('age',)  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        age: Seconds  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (age,) = _coconut.data_field_getters(1)  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('age',))  #74 (line in Coconut source)
class Extension(_coconut_union_CacheResponse, _coconut.collections.namedtuple("Extension", ()), _coconut.union_variant):  #75 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ()  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)



if TYPE_CHECKING:  #59 (line in Coconut source)
    CacheResponse: _coconut.typing.TypeAlias = Public | Private | NoCache | NoStore | NoTransform | MustRevalidate | ProxyRevalidate | MaxAge | SMaxAge | Extension  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    _coconut_union_CacheResponse.__union_variants__ = (Public, Private, NoCache, NoStore, NoTransform, MustRevalidate, ProxyRevalidate, MaxAge, SMaxAge, Extension)  #59 (line in Coconut source)
    _coconut_union_CacheResponse.__union__ = _coconut_union_CacheResponse  #59 (line in Coconut source)
    CacheResponse = _coconut_union_CacheResponse  #59 (line in Coconut source)

if TYPE_CHECKING:  #78 (line in Coconut source)
    def _directive(name: bytes, value: bytes) -> CacheResponse:  #78 (line in Coconut source)

        if _coconut.bool():  #80 (line in Coconut source)
            return Public()  #80 (line in Coconut source)
        if _coconut.bool():  #81 (line in Coconut source)
            return Private(_header_names(value))  #81 (line in Coconut source)
        if _coconut.bool():  #82 (line in Coconut source)
            return NoCache(_header_names(value))  #82 (line in Coconut source)
        if _coconut.bool():  #83 (line in Coconut source)
            return NoStore()  #83 (line in Coconut source)
        if _coconut.bool():  #84 (line in Coconut source)
            return NoTransform()  #84 (line in Coconut source)
        if _coconut.bool():  #85 (line in Coconut source)
            return MustRevalidate()  #85 (line in Coconut source)
        if _coconut.bool():  #86 (line in Coconut source)
            return ProxyRevalidate()  #86 (line in Coconut source)
        if _coconut.bool():  #87 (line in Coconut source)
            if value.isdigit():  #87 (line in Coconut source)
                return MaxAge(int(value))  #87 (line in Coconut source)
        if _coconut.bool():  #88 (line in Coconut source)
            if value.isdigit():  #88 (line in Coconut source)
                return SMaxAge(int(value))  #88 (line in Coconut source)
        return Extension()  #89 (line in Coconut source)


else:  #78 (line in Coconut source)
    @_coconut_match_params('1 name, value', {"name": 'bytes', "value": 'bytes', "return": 'CacheResponse'})  #78 (line in Coconut source)
    def _directive(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #78 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #78 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #78 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #78 (line in Coconut source)
        if not _coconut_match_check_0:  #80 (line in Coconut source)
            if _coconut_match_args_len == 2:  #80 (line in Coconut source)
                if _coconut_match_args[0] == b"public":  #80 (line in Coconut source)
                    if not _coconut_match_kwargs:  #80 (line in Coconut source)
                        _coconut_match_check_0 = True  #80 (line in Coconut source)
            if _coconut_match_check_0:  #80 (line in Coconut source)

                return Public()  #80 (line in Coconut source)

        if not _coconut_match_check_0:  #81 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #81 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                if _coconut_match_args[0] == b"private":  #81 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #81 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_0  #81 (line in Coconut source)
                    if not _coconut_match_kwargs:  #81 (line in Coconut source)
                        _coconut_match_check_0 = True  #81 (line in Coconut source)
            if _coconut_match_check_0:  #81 (line in Coconut source)
                value = _coconut_match_set_name_value  #81 (line in Coconut source)

                return Private(_header_names(value))  #81 (line in Coconut source)

        if not _coconut_match_check_0:  #82 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #82 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #82 (line in Coconut source)
                if _coconut_match_args[0] == b"no-cache":  #82 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #82 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_1  #82 (line in Coconut source)
                    if not _coconut_match_kwargs:  #82 (line in Coconut source)
                        _coconut_match_check_0 = True  #82 (line in Coconut source)
            if _coconut_match_check_0:  #82 (line in Coconut source)
                value = _coconut_match_set_name_value  #82 (line in Coconut source)

                return NoCache(_header_names(value))  #82 (line in Coconut source)

        if not _coconut_match_check_0:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #83 (line in Coconut source)
            if _coconut_match_args_len == 2:  #83 (line in Coconut source)
                if _coconut_match_args[0] == b"no-store":  #83 (line in Coconut source)
                    if not _coconut_match_kwargs:  #83 (line in Coconut source)
                        _coconut_match_check_0 = True  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)

                return NoStore()  #83 (line in Coconut source)

        if not _coconut_match_check_0:  #84 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #84 (line in Coconut source)
            if _coconut_match_args_len == 2:  #84 (line in Coconut source)
                if _coconut_match_args[0] == b"no-transform":  #84 (line in Coconut source)
                    if not _coconut_match_kwargs:  #84 (line in Coconut source)
                        _coconut_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)

                return NoTransform()  #84 (line in Coconut source)

        if not _coconut_match_check_0:  #85 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #85 (line in Coconut source)
            if _coconut_match_args_len == 2:  #85 (line in Coconut source)
                if _coconut_match_args[0] == b"must-revalidate":  #85 (line in Coconut source)
                    if not _coconut_match_kwargs:  #85 (line in Coconut source)
                        _coconut_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)

                return MustRevalidate()  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #86 (line in Coconut source)
            if _coconut_match_args_len == 2:  #86 (line in Coconut source)
                if _coconut_match_args[0] == b"proxy-revalidate":  #86 (line in Coconut source)
                    if not _coconut_match_kwargs:  #86 (line in Coconut source)
                        _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)

                return ProxyRevalidate()  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                if _coconut_match_args[0] == b"max-age":  #87 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #87 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_2  #87 (line in Coconut source)
                    if not _coconut_match_kwargs:  #87 (line in Coconut source)
                        _coconut_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                value = _coconut_match_set_name_value  #87 (line in Coconut source)
                if value.isdigit():  #87 (line in Coconut source)

                    return MaxAge(int(value))  #87 (line in Coconut source)
                else:  #87 (line in Coconut source)
                    _coconut_match_check_0 = False  #87 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #88 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                if _coconut_match_args[0] == b"s-maxage":  #88 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #88 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_3  #88 (line in Coconut source)
                    if not _coconut_match_kwargs:  #88 (line in Coconut source)
                        _coconut_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)
                value = _coconut_match_set_name_value  #88 (line in Coconut source)
                if value.isdigit():  #88 (line in Coconut source)

                    return SMaxAge(int(value))  #88 (line in Coconut source)
                else:  #88 (line in Coconut source)
                    _coconut_match_check_0 = False  #88 (line in Coconut source)

        if not _coconut_match_check_0:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #89 (line in Coconut source)
            if _coconut_match_args_len == 2:  #89 (line in Coconut source)
                if not _coconut_match_kwargs:  #89 (line in Coconut source)
                    _coconut_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)

                return Extension()  #89 (line in Coconut source)



        if _coconut_match_check_0 is False:  #78 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _directive', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)




def _header_names(value: bytes) -> _coconut.typing.Sequence[HeaderName]:  #92 (line in Coconut source)
    return [mk(name.strip()) for name in value.split(b",") if name.strip()]  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_header_names)  #92 (line in Coconut source)


_token: Parser[bytes] = takeWhile1(inClass("!#$%&'*+.^_`|~0-9a-zA-Z-"))  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)

_quoted: Parser[bytes] = (  #99 (line in Coconut source)
    char('"').__bind__(lambda _: takeWhile(_coconut_complex_partial(_coconut.operator.ne, {1: '"'}, 2, ()))).__bind__(lambda s: (fmap)(lambda _: s, char('"'))))  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)

_value: Parser[bytes] = (  #103 (line in Coconut source)
    skipSpace  #104 (line in Coconut source)
    .__bind__(lambda _: char("="))  #105 (line in Coconut source)
    .__bind__(lambda _: skipSpace)  #106 (line in Coconut source)
    .__bind__(lambda _: _quoted.__alt__(_token)))  #107 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #103 (line in Coconut source)


@do  #111 (line in Coconut source)
@_coconut_lazy_annotated  #112 (line in Coconut source)
async def _one() -> Parser[CacheResponse]:  #112 (line in Coconut source)
    name = await _token  #113 (line in Coconut source)
    value = await option(b"", _value)  #114 (line in Coconut source)
    return (fmap)(lambda _: _directive(name.lower(), value), skipSpace)  #115 (line in Coconut source)


#: parseCacheResponse :: Parser [CacheResponse Seconds]

parseCacheResponse: Parser[_coconut.typing.Sequence[CacheResponse]] = sepBy1(  #119 (line in Coconut source)
    _one(), char(",").__bind__(lambda _: skipSpace))  #120 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #119 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def _cache_control(header: bytes) -> _coconut.typing.Sequence[CacheResponse]:  #124 (line in Coconut source)
    _coconut_where_whole_0 = parseCacheResponse.__bind__(lambda found: (fmap)(lambda _: found, endOfInput))  #127 (line in Coconut source)


    # What can be kept:

    return _coconut_tail_call_of(either)(  #124 (line in Coconut source)
        lambda _: [], ident, parseOnly(_coconut_where_whole_0, header))  #125 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cache_control)  #124 (line in Coconut source)


_FORMATS = (  #132 (line in Coconut source)
    "%a, %d %b %Y %H:%M:%S %Z", "%A, %d-%b-%y %H:%M:%S %Z", "%a %b %e %H:%M:%S %Y")  #133 (line in Coconut source)


def parseDate(s: bytes) -> Maybe[UTCTime]:  #137 (line in Coconut source)
    """
    parseDate :: ByteString -> Maybe UTCTime
    -- in any of the ways that HTTP allows
    """  #141 (line in Coconut source)
    @_coconut_tco  #142 (line in Coconut source)
    def _coconut_where_parsed_0(fmt: str) -> Maybe[UTCTime]:  #142 (line in Coconut source)
        return _coconut_tail_call_of((asTypeOf))(  #145 (line in Coconut source)
            parseTimeM(UTCTime, True, defaultTimeLocale, fmt, s.decode("latin-1"))  #144 (line in Coconut source)
            , nothing)  #145 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_parsed_0, None, lambda: {"str": lambda: str, "Maybe": lambda: Maybe, "UTCTime": lambda: UTCTime})  #143 (line in Coconut source)


    return next(filter(isJust, map(_coconut_where_parsed_0, _FORMATS)), nothing)  #142 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseDate)  #137 (line in Coconut source)


_CACHEABLE_STATUSES = frozenset({200, 203, 300, 301, 410})  #149 (line in Coconut source)
_CACHEABLE_METHODS = frozenset({b"GET", b"HEAD", b"OPTIONS"})  #150 (line in Coconut source)


def _values(name: HeaderName, res: Response[T.Any]) -> T.List[bytes]:  #153 (line in Coconut source)
    return [value for key, value in res.responseHeaders if key == name]  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_values)  #153 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def _expiration(now: UTCTime, res: Response[T.Any]) -> Maybe[UTCTime]:  #157 (line in Coconut source)
    """When a response stops being good, if it says."""  #158 (line in Coconut source)
    _coconut_where_control_0 = [  #164 (line in Coconut source)
        said  #165 (line in Coconut source)
        for header in _values(hCacheControl, res)  #166 (line in Coconut source)
        for said in _cache_control(header)]  #167 (line in Coconut source)
    _coconut_where_ages_0 = [said.age for said in _coconut_where_control_0 if (_coconut.isinstance)(said, MaxAge)]  #169 (line in Coconut source)


    _coconut_case_match_to_0 = _coconut_where_ages_0  #159 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #160 (line in Coconut source)
    if TYPE_CHECKING:  #160 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #160 (line in Coconut source)
    _coconut_case_match_check_0 = True  #160 (line in Coconut source)
    if _coconut_case_match_check_0 and not (any(((_coconut.isinstance)(said, (NoStore, NoCache)) for said in _coconut_where_control_0))):  #160 (line in Coconut source)
        _coconut_case_match_check_0 = False  #160 (line in Coconut source)

    if _coconut_case_match_check_0 is True:  #160 (line in Coconut source)
        if TYPE_CHECKING:  #160 (line in Coconut source)
            assert any(((_coconut.isinstance)(said, (NoStore, NoCache)) for said in _coconut_where_control_0))  #160 (line in Coconut source)
        return nothing  #160 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #161 (line in Coconut source)
        if TYPE_CHECKING:  #161 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #161 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #161 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #161 (line in Coconut source)
            _coconut_case_match_check_0 = True  #161 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #161 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #161 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #161 (line in Coconut source)
            return next((parseDate(value) for value in _values(hExpires, res)), nothing)  #161 (line in Coconut source)
    return _coconut_tail_call_of(Just)(addUTCTime(min(_coconut_where_ages_0), now))  #162 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expiration)  #157 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #172 (line in Coconut source)

@_coconut_tco  #176 (line in Coconut source)
def shouldCache(now: UTCTime, req: Req, res: Response[_coconut_typevar_B_0]) -> Maybe[CacheEntry[_coconut_typevar_B_0]]:  #172 (line in Coconut source)
    """
    shouldCache :: UTCTime -> Req -> Response body -> Maybe (CacheEntry body)
    -- what to keep, if anything, of a response that came at a time
    """  #176 (line in Coconut source)
    # (a response with a Vary header might not be the answer to a request with other headers)
    _coconut_where_varies_0 = any(  #184 (line in Coconut source)
        (value.strip().lower() != b"accept-encoding" for value in _values(hVary, res)))  #185 (line in Coconut source)
    _coconut_where_possible_0 = (  #187 (line in Coconut source)
        req.reqRequest.method in _CACHEABLE_METHODS  #188 (line in Coconut source)
        and res.responseStatus.statusCode in _CACHEABLE_STATUSES  #189 (line in Coconut source)
        and not _coconut_where_varies_0)  #190 (line in Coconut source)
    _coconut_where_created_0 = fromMaybe(  #192 (line in Coconut source)
        now, next((parseDate(value) for value in _values(hDate, res)), nothing))  #193 (line in Coconut source)


    _coconut_case_match_to_1 = _expiration(now, res)  #177 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #178 (line in Coconut source)
    if TYPE_CHECKING:  #178 (line in Coconut source)
        _coconut_match_set_name_expires = _coconut.unmatched  #178 (line in Coconut source)
        expires = _coconut.unmatched  #178 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else  #178 (line in Coconut source)
        _coconut_checkable(Just)):  #179 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #178 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #178 (line in Coconut source)
            _coconut_match_set_name_expires = _coconut_match_temp_4[0]  #178 (line in Coconut source)
            _coconut_case_match_check_1 = True  #178 (line in Coconut source)
    if _coconut_case_match_check_1:  #178 (line in Coconut source)
        expires = _coconut_match_set_name_expires  #178 (line in Coconut source)
    if _coconut_case_match_check_1 and not (_coconut_where_possible_0 and expires > _coconut_where_created_0):  #178 (line in Coconut source)
        _coconut_case_match_check_1 = False  #178 (line in Coconut source)

    if _coconut_case_match_check_1 is True:  #178 (line in Coconut source)
        if TYPE_CHECKING:  #178 (line in Coconut source)
            assert _coconut_where_possible_0 and expires > _coconut_where_created_0  #178 (line in Coconut source)
        return _coconut_tail_call_of(Just)(  #178 (line in Coconut source)
            CacheEntry(_coconut_where_created_0, Just(expires), res))  #179 (line in Coconut source)
    return nothing  #181 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(shouldCache)  #172 (line in Coconut source)


_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #197 (line in Coconut source)

@_coconut_tco  #201 (line in Coconut source)
def validateEntry(now: UTCTime, entry: CacheEntry[_coconut_typevar_B_1]) -> Maybe[Response[_coconut_typevar_B_1]]:  #197 (line in Coconut source)
    """
    validateEntry :: UTCTime -> CacheEntry body -> Maybe (Response body)
    -- the response, unless it's too old
    """  #201 (line in Coconut source)
    _coconut_case_match_to_2 = entry.entryExpires  #202 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #203 (line in Coconut source)
    if TYPE_CHECKING:  #203 (line in Coconut source)
        _coconut_match_set_name_expires = _coconut.unmatched  #203 (line in Coconut source)
        expires = _coconut.unmatched  #203 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #203 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #203 (line in Coconut source)
        if _coconut_match_temp_5 is not None:  #203 (line in Coconut source)
            _coconut_match_set_name_expires = _coconut_match_temp_5[0]  #203 (line in Coconut source)
            _coconut_case_match_check_2 = True  #203 (line in Coconut source)
    if _coconut_case_match_check_2:  #203 (line in Coconut source)
        expires = _coconut_match_set_name_expires  #203 (line in Coconut source)
    if _coconut_case_match_check_2 and not (expires <= now):  #203 (line in Coconut source)
        _coconut_case_match_check_2 = False  #203 (line in Coconut source)

    if _coconut_case_match_check_2 is True:  #203 (line in Coconut source)
        if TYPE_CHECKING:  #203 (line in Coconut source)
            assert expires <= now  #203 (line in Coconut source)
        return nothing  #203 (line in Coconut source)
    return _coconut_tail_call_of(Just)(entry.entryResponse)  #204 (line in Coconut source)


# Keeping them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateEntry)  #197 (line in Coconut source)


if TYPE_CHECKING:  #210 (line in Coconut source)
    _Key = _coconut.TypeAliasType("_Key", '(_coconut.typing.Tuple[bytes, bytes])')  # type: _coconut.typing.TypeAlias  #210 (line in Coconut source)
else:  #210 (line in Coconut source)
    _Key = _coconut_type_alias('_Key', '(_coconut.typing.Tuple[bytes, bytes])', _coconut.globals())  #210 (line in Coconut source)

if TYPE_CHECKING:  #211 (line in Coconut source)
    _Store = _coconut.TypeAliasType("_Store", 'LRU[_Key, CacheEntry[T.Any]]')  # type: _coconut.typing.TypeAlias  #211 (line in Coconut source)
else:  #211 (line in Coconut source)
    _Store = _coconut_type_alias('_Store', 'LRU[_Key, CacheEntry[T.Any]]', _coconut.globals())  #211 (line in Coconut source)



def _find(now: UTCTime, key: _Key, store: _Store) -> (_coconut.typing.Tuple[_Store, Maybe[Response[T.Any]]]):  #214 (line in Coconut source)
    """The response to a request, if there's one that's still good, dropping it if it isn't."""  #215 (line in Coconut source)
    _coconut_where_used_0, _coconut_where_entry_0 = lookup(key, store)  #220 (line in Coconut source)


    _coconut_case_match_to_3 = maybe(nothing, _coconut_partial(validateEntry, now), _coconut_where_entry_0)  #216 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #217 (line in Coconut source)
    if TYPE_CHECKING:  #217 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #217 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #217 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_3, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #217 (line in Coconut source)
        if _coconut_match_temp_6 is not None:  #217 (line in Coconut source)
            _coconut_case_match_check_3 = True  #217 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #217 (line in Coconut source)
        return (delete(key, store)[0], nothing)  #217 (line in Coconut source)
    if TYPE_CHECKING:  #218 (line in Coconut source)
        found = _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #218 (line in Coconut source)
        assert not _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing)  #218 (line in Coconut source)
    found = _coconut_case_match_to_3  #218 (line in Coconut source)
    return (_coconut_where_used_0, found)  #218 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find)  #214 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def cacheStore(capacity: int) -> IO[_coconut.typing.Callable[[Run[T.Any]], Run[T.Any]]]:  #223 (line in Coconut source)
    """
    cacheStore :: Int -> IO (Run body -> Run body)
    -- changes how requests are run, to keep up to this many of the responses
    --  that have been used the most recently
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda ref: (lambda run: _coconut_partial(_cached, ref, run)), newIORef(newLRU(capacity)))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cacheStore)  #223 (line in Coconut source)


@do  #232 (line in Coconut source)
@_coconut_lazy_annotated  #233 (line in Coconut source)
async def _cached(ref: T.Any, run: Run[T.Any], req: Req) -> IO[Response[T.Any]]:  #233 (line in Coconut source)
    key = (req.reqRequest.method, reqURL(req))  #234 (line in Coconut source)
    before = await getCurrentTime  #235 (line in Coconut source)
    found = await atomicModifyIORef_(ref, _coconut_partial(_find, before, key))  #236 (line in Coconut source)
    _coconut_case_match_to_4 = found  #237 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #238 (line in Coconut source)
    if TYPE_CHECKING:  #238 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #238 (line in Coconut source)
        _coconut_match_set_name_kept = _coconut.unmatched  #238 (line in Coconut source)
        kept = _coconut.unmatched  #238 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #238 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #238 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #238 (line in Coconut source)
            _coconut_match_set_name_kept = _coconut_match_temp_7[0]  #238 (line in Coconut source)
            _coconut_case_match_check_4 = True  #238 (line in Coconut source)
    if _coconut_case_match_check_4:  #238 (line in Coconut source)
        kept = _coconut_match_set_name_kept  #238 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #238 (line in Coconut source)
        return IO.__pure__(kept)  #239 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #240 (line in Coconut source)
        if TYPE_CHECKING:  #240 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #240 (line in Coconut source)
            assert not _coconut.isinstance(found, _coconut.unhandled_data_type(Just, 1)[0] or Just)  #240 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #240 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #240 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #240 (line in Coconut source)
                _coconut_case_match_check_4 = True  #240 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #240 (line in Coconut source)
            if TYPE_CHECKING:  #240 (line in Coconut source)
                assert _coconut.isinstance(found, Nothing)  #240 (line in Coconut source)
            res = await run(req)  #241 (line in Coconut source)
            after = await getCurrentTime  #242 (line in Coconut source)
            _coconut_case_match_to_5 = shouldCache(after, req, res)  #243 (line in Coconut source)
            _coconut_case_match_check_5 = False  # type: _coconut.bool  #244 (line in Coconut source)
            if TYPE_CHECKING:  #244 (line in Coconut source)
                _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #244 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #244 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #244 (line in Coconut source)
                if _coconut_match_temp_9 is not None:  #244 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #244 (line in Coconut source)
            if _coconut_case_match_check_5 is True:  #244 (line in Coconut source)
                return IO.__pure__(res)  #245 (line in Coconut source)
            if _coconut_case_match_check_5 is False:  #246 (line in Coconut source)
                if TYPE_CHECKING:  #246 (line in Coconut source)
                    _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #246 (line in Coconut source)
                    _coconut_match_set_name_entry = _coconut.unmatched  #246 (line in Coconut source)
                    entry = _coconut.unmatched  #246 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #246 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #246 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #246 (line in Coconut source)
                        _coconut_match_set_name_entry = _coconut_match_temp_10[0]  #246 (line in Coconut source)
                        _coconut_case_match_check_5 = True  #246 (line in Coconut source)
                if _coconut_case_match_check_5:  #246 (line in Coconut source)
                    entry = _coconut_match_set_name_entry  #246 (line in Coconut source)
                if _coconut_case_match_check_5 is True:  #246 (line in Coconut source)
                    return atomicModifyIORef_(  #247 (line in Coconut source)
                        ref, lambda store: (insert(key, entry, store), res))  #248 (line in Coconut source)


            if _coconut_case_match_check_5 is False:  #243 (line in Coconut source)
                if TYPE_CHECKING:  #243 (line in Coconut source)
                    _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #243 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #243 (line in Coconut source)
                        _coconut.match_already_handled()  #243 (line in Coconut source)
                    else:  #243 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_5)  #243 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_5)  #243 (line in Coconut source)

        else:  #237 (line in Coconut source)
            if TYPE_CHECKING:  #237 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #237 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #237 (line in Coconut source)
                    _coconut.match_already_handled()  #237 (line in Coconut source)
                else:  #237 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_4)  #237 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_4)  #237 (line in Coconut source)
                assert not _coconut.isinstance(found, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing)  #237 (line in Coconut source)


__all__ = [  #252 (line in Coconut source)
    "CacheResponse",  #253 (line in Coconut source)
    "parseCacheResponse",  #254 (line in Coconut source)
    "parseDate",  #255 (line in Coconut source)
    "shouldCache",  #256 (line in Coconut source)
    "validateEntry",  #257 (line in Coconut source)
    "cacheStore"]  #258 (line in Coconut source)
