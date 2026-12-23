#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc6837bf3

# Compiled with Coconut version 3.4.0-post_dev35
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #17 (line in Coconut source)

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
from prelude.Network.Wreq.Types import CacheEntry  #43 (line in Coconut source)
from prelude.Network.Wreq.Types import Req  #43 (line in Coconut source)
from prelude.Network.Wreq.Types import Run  #43 (line in Coconut source)
from prelude.Network.Wreq.Types import reqURL  #43 (line in Coconut source)


# Cache-Control headers:


#: type Seconds = Int
if TYPE_CHECKING:  #50 (line in Coconut source)
    Seconds = _coconut.TypeAliasType("Seconds", 'int')  # type: _coconut.typing.TypeAlias  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    Seconds = _coconut_type_alias('Seconds', 'int', _coconut.globals())  #50 (line in Coconut source)



class _coconut_union_CacheResponse(_coconut.union_base):  #53 (line in Coconut source)
    """
    data CacheResponse age
        = Public | Private [HeaderName] | NoCache [HeaderName] | NoStore | NoTransform | MustRevalidate
        | ProxyRevalidate | MaxAge age | SMaxAge age | Extension
    -- something that a Cache-Control header says
    """  #59 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    if TYPE_CHECKING:  #53 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Public], _coconut.typing.Type[Private], _coconut.typing.Type[NoCache], _coconut.typing.Type[NoStore], _coconut.typing.Type[NoTransform], _coconut.typing.Type[MustRevalidate], _coconut.typing.Type[ProxyRevalidate], _coconut.typing.Type[MaxAge], _coconut.typing.Type[SMaxAge], _coconut.typing.Type[Extension]], ...]]'  #53 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CacheResponse]]'  #53 (line in Coconut source)
    else:  #53 (line in Coconut source)
        _coconut_union_variants = ('Public', 'Private', 'NoCache', 'NoStore', 'NoTransform', 'MustRevalidate', 'ProxyRevalidate', 'MaxAge', 'SMaxAge', 'Extension')  #53 (line in Coconut source)
_coconut.class_named(_coconut_py_str('CacheResponse'))(_coconut_union_CacheResponse)  #53 (line in Coconut source)
class Public(_coconut_union_CacheResponse, _coconut.collections.namedtuple("Public", ()), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ()  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)

class Private(_coconut_union_CacheResponse, _coconut.typing.NamedTuple("Private", [("headers", '_coconut.typing.Sequence[HeaderName]')]), _coconut.union_variant):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('headers',)  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        headers: _coconut.typing.Sequence[HeaderName]  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (headers,) = _coconut.data_field_getters(1)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('headers',))  #61 (line in Coconut source)
class NoCache(_coconut_union_CacheResponse, _coconut.typing.NamedTuple("NoCache", [("headers", '_coconut.typing.Sequence[HeaderName]')]), _coconut.union_variant):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('headers',)  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        headers: _coconut.typing.Sequence[HeaderName]  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (headers,) = _coconut.data_field_getters(1)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('headers',))  #62 (line in Coconut source)
class NoStore(_coconut_union_CacheResponse, _coconut.collections.namedtuple("NoStore", ()), _coconut.union_variant):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ()  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)

class NoTransform(_coconut_union_CacheResponse, _coconut.collections.namedtuple("NoTransform", ()), _coconut.union_variant):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ()  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)

class MustRevalidate(_coconut_union_CacheResponse, _coconut.collections.namedtuple("MustRevalidate", ()), _coconut.union_variant):  #65 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ()  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)

class ProxyRevalidate(_coconut_union_CacheResponse, _coconut.collections.namedtuple("ProxyRevalidate", ()), _coconut.union_variant):  #66 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ()  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)

class MaxAge(_coconut_union_CacheResponse, _coconut.typing.NamedTuple("MaxAge", [("age", 'Seconds')]), _coconut.union_variant):  #67 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('age',)  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        age: Seconds  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (age,) = _coconut.data_field_getters(1)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('age',))  #67 (line in Coconut source)
class SMaxAge(_coconut_union_CacheResponse, _coconut.typing.NamedTuple("SMaxAge", [("age", 'Seconds')]), _coconut.union_variant):  #68 (line in Coconut source)
    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('age',)  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        age: Seconds  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (age,) = _coconut.data_field_getters(1)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('age',))  #68 (line in Coconut source)
class Extension(_coconut_union_CacheResponse, _coconut.collections.namedtuple("Extension", ()), _coconut.union_variant):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ()  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)



if TYPE_CHECKING:  #53 (line in Coconut source)
    CacheResponse = Public | Private | NoCache | NoStore | NoTransform | MustRevalidate | ProxyRevalidate | MaxAge | SMaxAge | Extension  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    _coconut_union_CacheResponse.__union_variants__ = (Public, Private, NoCache, NoStore, NoTransform, MustRevalidate, ProxyRevalidate, MaxAge, SMaxAge, Extension)  #53 (line in Coconut source)
    _coconut_union_CacheResponse.__union__ = _coconut_union_CacheResponse  #53 (line in Coconut source)
    CacheResponse = _coconut_union_CacheResponse  #53 (line in Coconut source)

if TYPE_CHECKING:  #72 (line in Coconut source)
    def _directive(name: bytes, value: bytes) -> CacheResponse:  #72 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    @_coconut_match_params('1 name, value', {"name": 'bytes', "value": 'bytes', "return": 'CacheResponse'})  #72 (line in Coconut source)
    def _directive(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #72 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #72 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #72 (line in Coconut source)

        if TYPE_CHECKING:  #72 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #72 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #72 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #72 (line in Coconut source)
        if not _coconut_match_check_0:  #74 (line in Coconut source)
            if _coconut_match_args_len == 2:  #74 (line in Coconut source)
                if _coconut_match_args[0] == b"public":  #74 (line in Coconut source)
                    if not _coconut_match_kwargs:  #74 (line in Coconut source)
                        _coconut_match_check_0 = True  #74 (line in Coconut source)
            if _coconut_match_check_0:  #74 (line in Coconut source)

                return Public()  #74 (line in Coconut source)

        if not _coconut_match_check_0:  #75 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #75 (line in Coconut source)
            if TYPE_CHECKING:  #75 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #75 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_sentinel  #75 (line in Coconut source)
                value = _coconut_sentinel  #75 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                if _coconut_match_args[0] == b"private":  #75 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #75 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_0  #75 (line in Coconut source)
                    if not _coconut_match_kwargs:  #75 (line in Coconut source)
                        _coconut_match_check_0 = True  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)
                value = _coconut_match_set_name_value  #75 (line in Coconut source)

                return Private(_header_names(value))  #75 (line in Coconut source)

        if not _coconut_match_check_0:  #76 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #76 (line in Coconut source)
            if TYPE_CHECKING:  #76 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #76 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_sentinel  #76 (line in Coconut source)
                value = _coconut_sentinel  #76 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                if _coconut_match_args[0] == b"no-cache":  #76 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #76 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_1  #76 (line in Coconut source)
                    if not _coconut_match_kwargs:  #76 (line in Coconut source)
                        _coconut_match_check_0 = True  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)
                value = _coconut_match_set_name_value  #76 (line in Coconut source)

                return NoCache(_header_names(value))  #76 (line in Coconut source)

        if not _coconut_match_check_0:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #77 (line in Coconut source)
            if _coconut_match_args_len == 2:  #77 (line in Coconut source)
                if _coconut_match_args[0] == b"no-store":  #77 (line in Coconut source)
                    if not _coconut_match_kwargs:  #77 (line in Coconut source)
                        _coconut_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)

                return NoStore()  #77 (line in Coconut source)

        if not _coconut_match_check_0:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #78 (line in Coconut source)
            if TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #78 (line in Coconut source)
            if _coconut_match_args_len == 2:  #78 (line in Coconut source)
                if _coconut_match_args[0] == b"no-transform":  #78 (line in Coconut source)
                    if not _coconut_match_kwargs:  #78 (line in Coconut source)
                        _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)

                return NoTransform()  #78 (line in Coconut source)

        if not _coconut_match_check_0:  #79 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #79 (line in Coconut source)
            if TYPE_CHECKING:  #79 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #79 (line in Coconut source)
            if _coconut_match_args_len == 2:  #79 (line in Coconut source)
                if _coconut_match_args[0] == b"must-revalidate":  #79 (line in Coconut source)
                    if not _coconut_match_kwargs:  #79 (line in Coconut source)
                        _coconut_match_check_0 = True  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)

                return MustRevalidate()  #79 (line in Coconut source)

        if not _coconut_match_check_0:  #80 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #80 (line in Coconut source)
            if TYPE_CHECKING:  #80 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #80 (line in Coconut source)
            if _coconut_match_args_len == 2:  #80 (line in Coconut source)
                if _coconut_match_args[0] == b"proxy-revalidate":  #80 (line in Coconut source)
                    if not _coconut_match_kwargs:  #80 (line in Coconut source)
                        _coconut_match_check_0 = True  #80 (line in Coconut source)
            if _coconut_match_check_0:  #80 (line in Coconut source)

                return ProxyRevalidate()  #80 (line in Coconut source)

        if not _coconut_match_check_0:  #81 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #81 (line in Coconut source)
            if TYPE_CHECKING:  #81 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #81 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_sentinel  #81 (line in Coconut source)
                value = _coconut_sentinel  #81 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                if _coconut_match_args[0] == b"max-age":  #81 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #81 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_2  #81 (line in Coconut source)
                    if not _coconut_match_kwargs:  #81 (line in Coconut source)
                        _coconut_match_check_0 = True  #81 (line in Coconut source)
            if _coconut_match_check_0:  #81 (line in Coconut source)
                value = _coconut_match_set_name_value  #81 (line in Coconut source)
                if value.isdigit():  #81 (line in Coconut source)

                    return MaxAge(int(value))  #81 (line in Coconut source)
                else:  #81 (line in Coconut source)
                    _coconut_match_check_0 = False  #81 (line in Coconut source)

        if not _coconut_match_check_0:  #82 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #82 (line in Coconut source)
            if TYPE_CHECKING:  #82 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #82 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_sentinel  #82 (line in Coconut source)
                value = _coconut_sentinel  #82 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #82 (line in Coconut source)
                if _coconut_match_args[0] == b"s-maxage":  #82 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #82 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_3  #82 (line in Coconut source)
                    if not _coconut_match_kwargs:  #82 (line in Coconut source)
                        _coconut_match_check_0 = True  #82 (line in Coconut source)
            if _coconut_match_check_0:  #82 (line in Coconut source)
                value = _coconut_match_set_name_value  #82 (line in Coconut source)
                if value.isdigit():  #82 (line in Coconut source)

                    return SMaxAge(int(value))  #82 (line in Coconut source)
                else:  #82 (line in Coconut source)
                    _coconut_match_check_0 = False  #82 (line in Coconut source)

        if not _coconut_match_check_0:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #83 (line in Coconut source)
            if TYPE_CHECKING:  #83 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #83 (line in Coconut source)
            if _coconut_match_args_len == 2:  #83 (line in Coconut source)
                if not _coconut_match_kwargs:  #83 (line in Coconut source)
                    _coconut_match_check_0 = True  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)

                return Extension()  #83 (line in Coconut source)



        if _coconut_match_check_0 is False:  #72 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _directive:', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)




def _header_names(value: bytes) -> _coconut.typing.Sequence[HeaderName]:  #86 (line in Coconut source)
    return [mk(name.strip()) for name in value.split(b",") if name.strip()]  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_header_names)  #86 (line in Coconut source)


_token: Parser[bytes] = takeWhile1(inClass("!#$%&'*+.^_`|~0-9a-zA-Z-"))  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #89 (line in Coconut source)

_quoted: Parser[bytes] = char('"').__bind__(lambda _: takeWhile(_coconut_complex_partial(_coconut.operator.ne, {1: '"'}, 2, ()))).__bind__(lambda s: (fmap)(lambda _: s, char('"')))  #91 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)

_value: Parser[bytes] = (  #93 (line in Coconut source)
    skipSpace  #94 (line in Coconut source)
    .__bind__(lambda _: char("="))  #95 (line in Coconut source)
    .__bind__(lambda _: skipSpace)  #96 (line in Coconut source)
    .__bind__(lambda _: _quoted.__alt__(_token)))  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)


@do  #101 (line in Coconut source)
async def _one() -> Parser[CacheResponse]:  #102 (line in Coconut source)
    name = await _token  #103 (line in Coconut source)
    value = await option(b"", _value)  #104 (line in Coconut source)
    return (fmap)(lambda _: _directive(name.lower(), value), skipSpace)  #105 (line in Coconut source)


#: parseCacheResponse :: Parser [CacheResponse Seconds]

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one)  #101 (line in Coconut source)


parseCacheResponse: Parser[_coconut.typing.Sequence[CacheResponse]] = sepBy1(_one(), char(",").__bind__(lambda _: skipSpace))  #109 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #109 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def _cache_control(header: bytes) -> _coconut.typing.Sequence[CacheResponse]:  #112 (line in Coconut source)
    _coconut_where_whole_0 = parseCacheResponse.__bind__(lambda found: (fmap)(lambda _: found, endOfInput))  #113 (line in Coconut source)


# What can be kept:

    return _coconut_tail_call_of(either)(lambda _: [], ident, parseOnly(_coconut_where_whole_0, header))  #112 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cache_control)  #112 (line in Coconut source)


_FORMATS = ("%a, %d %b %Y %H:%M:%S %Z", "%A, %d-%b-%y %H:%M:%S %Z", "%a %b %e %H:%M:%S %Y")  #118 (line in Coconut source)


def parseDate(s: bytes) -> Maybe[UTCTime]:  #121 (line in Coconut source)
    """
    parseDate :: ByteString -> Maybe UTCTime
    -- in any of the ways that HTTP allows
    """  #125 (line in Coconut source)
    @_coconut_tco  #126 (line in Coconut source)
    def _coconut_where_parsed_0(fmt: str) -> Maybe[UTCTime]:  #127 (line in Coconut source)
        return _coconut_tail_call_of((asTypeOf))(parseTimeM(UTCTime, True, defaultTimeLocale, fmt, s.decode("latin-1")), nothing)  #128 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_parsed_0, None, lambda: {"str": lambda: str, "Maybe": lambda: Maybe, "UTCTime": lambda: UTCTime})  #127 (line in Coconut source)


    return next(filter(isJust, map(_coconut_where_parsed_0, _FORMATS)), nothing)  #126 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseDate)  #121 (line in Coconut source)


_CACHEABLE_STATUSES = frozenset({200, 203, 300, 301, 410})  #131 (line in Coconut source)
_CACHEABLE_METHODS = frozenset({b"GET", b"HEAD", b"OPTIONS"})  #132 (line in Coconut source)


def _values(name: HeaderName, res: Response[T.Any]) -> T.List[bytes]:  #135 (line in Coconut source)
    return [value for key, value in res.responseHeaders if key == name]  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_values)  #135 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def _expiration(now: UTCTime, res: Response[T.Any]) -> Maybe[UTCTime]:  #139 (line in Coconut source)
    """When a response stops being good, if it says."""  #140 (line in Coconut source)
    _coconut_where_control_0 = [said for header in _values(hCacheControl, res) for said in _cache_control(header)]  #146 (line in Coconut source)
    _coconut_where_ages_0 = [said.age for said in _coconut_where_control_0 if (isinstance)(said, MaxAge)]  #147 (line in Coconut source)


    _coconut_case_match_to_0 = _coconut_where_ages_0  #141 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #142 (line in Coconut source)
    if TYPE_CHECKING:  #142 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #142 (line in Coconut source)
    _coconut_case_match_check_0 = True  #142 (line in Coconut source)
    if _coconut_case_match_check_0 and not (any(((isinstance)(said, (NoStore, NoCache)) for said in _coconut_where_control_0))):  #142 (line in Coconut source)
        _coconut_case_match_check_0 = False  #142 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #142 (line in Coconut source)
        if TYPE_CHECKING:  #142 (line in Coconut source)
            assert any(((isinstance)(said, (NoStore, NoCache)) for said in _coconut_where_control_0))  #142 (line in Coconut source)
        return nothing  #142 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #143 (line in Coconut source)
        if TYPE_CHECKING:  #143 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #143 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #143 (line in Coconut source)
            _coconut_case_match_check_0 = True  #143 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #143 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [] = next((parseDate(value) for value in _values(hExpires, res)), nothing)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #143 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #143 (line in Coconut source)
            return next((parseDate(value) for value in _values(hExpires, res)), nothing)  #143 (line in Coconut source)
    return _coconut_tail_call_of(Just)(addUTCTime(min(_coconut_where_ages_0), now))  #144 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expiration)  #139 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #150 (line in Coconut source)

@_coconut_tco  #150 (line in Coconut source)
def shouldCache(now: UTCTime, req: Req, res: Response[_coconut_typevar_B_0]) -> Maybe[CacheEntry[_coconut_typevar_B_0]]:  #150 (line in Coconut source)
    """
    shouldCache :: UTCTime -> Req -> Response body -> Maybe (CacheEntry body)
    -- what to keep, if anything, of a response that came at a time
    """  #154 (line in Coconut source)
    _coconut_where_varies_0 = any((value.strip().lower() != b"accept-encoding" for value in _values(hVary, res)))  #160 (line in Coconut source)
    _coconut_where_possible_0 = (  #161 (line in Coconut source)
        req.reqRequest.method in _CACHEABLE_METHODS  #162 (line in Coconut source)
        and res.responseStatus.statusCode in _CACHEABLE_STATUSES  #163 (line in Coconut source)
        and not _coconut_where_varies_0)  #164 (line in Coconut source)
    _coconut_where_created_0 = fromMaybe(now, next((parseDate(value) for value in _values(hDate, res)), nothing))  #166 (line in Coconut source)


    _coconut_case_match_to_1 = _expiration(now, res)  #155 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #156 (line in Coconut source)
    if TYPE_CHECKING:  #156 (line in Coconut source)
        _coconut_match_set_name_expires = _coconut_sentinel  #156 (line in Coconut source)
        expires = _coconut_sentinel  #156 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #156 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #156 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #156 (line in Coconut source)
            _coconut_match_set_name_expires = _coconut_match_temp_4[0]  #156 (line in Coconut source)
            _coconut_case_match_check_1 = True  #156 (line in Coconut source)
    if _coconut_case_match_check_1:  #156 (line in Coconut source)
        expires = _coconut_match_set_name_expires  #156 (line in Coconut source)
    if _coconut_case_match_check_1 and not (_coconut_where_possible_0 and expires > _coconut_where_created_0):  #156 (line in Coconut source)
        _coconut_case_match_check_1 = False  #156 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #156 (line in Coconut source)
        if TYPE_CHECKING:  #156 (line in Coconut source)
            assert _coconut_where_possible_0 and expires > _coconut_where_created_0  #156 (line in Coconut source)
        return _coconut_tail_call_of(Just)(CacheEntry(_coconut_where_created_0, Just(expires), res))  #156 (line in Coconut source)
    return nothing  #157 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(shouldCache)  #150 (line in Coconut source)


_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #169 (line in Coconut source)

@_coconut_tco  #169 (line in Coconut source)
def validateEntry(now: UTCTime, entry: CacheEntry[_coconut_typevar_B_1]) -> Maybe[Response[_coconut_typevar_B_1]]:  #169 (line in Coconut source)
    """
    validateEntry :: UTCTime -> CacheEntry body -> Maybe (Response body)
    -- the response, unless it's too old
    """  #173 (line in Coconut source)
    _coconut_case_match_to_2 = entry.entryExpires  #174 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #175 (line in Coconut source)
    if TYPE_CHECKING:  #175 (line in Coconut source)
        _coconut_match_set_name_expires = _coconut_sentinel  #175 (line in Coconut source)
        expires = _coconut_sentinel  #175 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just):  #175 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #175 (line in Coconut source)
        if _coconut_match_temp_5 is not None:  #175 (line in Coconut source)
            _coconut_match_set_name_expires = _coconut_match_temp_5[0]  #175 (line in Coconut source)
            _coconut_case_match_check_2 = True  #175 (line in Coconut source)
    if _coconut_case_match_check_2:  #175 (line in Coconut source)
        expires = _coconut_match_set_name_expires  #175 (line in Coconut source)
    if _coconut_case_match_check_2 and not (expires <= now):  #175 (line in Coconut source)
        _coconut_case_match_check_2 = False  #175 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #175 (line in Coconut source)
        if TYPE_CHECKING:  #175 (line in Coconut source)
            assert expires <= now  #175 (line in Coconut source)
        return nothing  #175 (line in Coconut source)
    return _coconut_tail_call_of(Just)(entry.entryResponse)  #176 (line in Coconut source)


# Keeping them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateEntry)  #169 (line in Coconut source)


if TYPE_CHECKING:  #182 (line in Coconut source)
    _Key = _coconut.TypeAliasType("_Key", '(_coconut.typing.Tuple[bytes, bytes])')  # type: _coconut.typing.TypeAlias  #182 (line in Coconut source)
else:  #182 (line in Coconut source)
    _Key = _coconut_type_alias('_Key', '(_coconut.typing.Tuple[bytes, bytes])', _coconut.globals())  #182 (line in Coconut source)

if TYPE_CHECKING:  #183 (line in Coconut source)
    _Store = _coconut.TypeAliasType("_Store", 'LRU[_Key, CacheEntry[T.Any]]')  # type: _coconut.typing.TypeAlias  #183 (line in Coconut source)
else:  #183 (line in Coconut source)
    _Store = _coconut_type_alias('_Store', 'LRU[_Key, CacheEntry[T.Any]]', _coconut.globals())  #183 (line in Coconut source)



def _find(now: UTCTime, key: _Key, store: _Store) -> (_coconut.typing.Tuple[_Store, Maybe[Response[T.Any]]]):  #186 (line in Coconut source)
    """The response to a request, if there's one that's still good, dropping it if it isn't."""  #187 (line in Coconut source)
    _coconut_where_used_0, _coconut_where_entry_0 = lookup(key, store)  #192 (line in Coconut source)


    _coconut_case_match_to_3 = maybe(nothing, _coconut_partial(validateEntry, now), _coconut_where_entry_0)  #188 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #189 (line in Coconut source)
    if TYPE_CHECKING:  #189 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #189 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Nothing):  #189 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_3, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #189 (line in Coconut source)
        if _coconut_match_temp_6 is not None:  #189 (line in Coconut source)
            _coconut_case_match_check_3 = True  #189 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #189 (line in Coconut source)
        return (delete(key, store)[0], nothing)  #189 (line in Coconut source)
    if TYPE_CHECKING:  #190 (line in Coconut source)
        found = _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #190 (line in Coconut source)
        try: assert not _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing)  #190 (line in Coconut source)
        finally: pass  #190 (line in Coconut source)
    found = _coconut_case_match_to_3  #190 (line in Coconut source)
    return (_coconut_where_used_0, found)  #190 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find)  #186 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def cacheStore(capacity: int) -> IO[_coconut.typing.Callable[[Run[T.Any]], Run[T.Any]]]:  #195 (line in Coconut source)
    """
    cacheStore :: Int -> IO (Run body -> Run body)
    -- changes how requests are run, to keep up to this many of the responses
    --  that have been used the most recently
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda ref: (lambda run: _coconut_partial(_cached, ref, run)), newIORef(newLRU(capacity)))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cacheStore)  #195 (line in Coconut source)


@do  #204 (line in Coconut source)
async def _cached(ref: T.Any, run: Run[T.Any], req: Req) -> IO[Response[T.Any]]:  #205 (line in Coconut source)
    key = (req.reqRequest.method, reqURL(req))  #206 (line in Coconut source)
    before = await getCurrentTime  #207 (line in Coconut source)
    found = await atomicModifyIORef_(ref, _coconut_partial(_find, before, key))  #208 (line in Coconut source)
    _coconut_case_match_to_4 = found  #209 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #210 (line in Coconut source)
    if TYPE_CHECKING:  #210 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #210 (line in Coconut source)
        _coconut_match_set_name_kept = _coconut_sentinel  #210 (line in Coconut source)
        kept = _coconut_sentinel  #210 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Just):  #210 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #210 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #210 (line in Coconut source)
            _coconut_match_set_name_kept = _coconut_match_temp_7[0]  #210 (line in Coconut source)
            _coconut_case_match_check_4 = True  #210 (line in Coconut source)
    if _coconut_case_match_check_4:  #210 (line in Coconut source)
        kept = _coconut_match_set_name_kept  #210 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #210 (line in Coconut source)
        return IO.__pure__(kept)  #211 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #212 (line in Coconut source)
        if TYPE_CHECKING:  #212 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #212 (line in Coconut source)
            try: assert not _coconut.isinstance(found, _coconut.unhandled_data_type(Just, 1)[0] or Just)  #212 (line in Coconut source)
            finally: pass  #212 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Nothing):  #212 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #212 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #212 (line in Coconut source)
                _coconut_case_match_check_4 = True  #212 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #212 (line in Coconut source)
            if TYPE_CHECKING:  #212 (line in Coconut source)
                try: assert _coconut.isinstance(found, Nothing)  #212 (line in Coconut source)
                finally: pass  #212 (line in Coconut source)
            res = await run(req)  #213 (line in Coconut source)
            after = await getCurrentTime  #214 (line in Coconut source)
            _coconut_case_match_to_5 = shouldCache(after, req, res)  #215 (line in Coconut source)
            _coconut_case_match_check_5 = False  # type: _coconut.bool  #216 (line in Coconut source)
            if TYPE_CHECKING:  #216 (line in Coconut source)
                _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #216 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, Nothing):  #216 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #216 (line in Coconut source)
                if _coconut_match_temp_9 is not None:  #216 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #216 (line in Coconut source)
            if _coconut_case_match_check_5 is True:  #216 (line in Coconut source)
                return IO.__pure__(res)  #217 (line in Coconut source)
            if _coconut_case_match_check_5 is False:  #218 (line in Coconut source)
                if TYPE_CHECKING:  #218 (line in Coconut source)
                    _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #218 (line in Coconut source)
                    _coconut_match_set_name_entry = _coconut_sentinel  #218 (line in Coconut source)
                    entry = _coconut_sentinel  #218 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_5, Just):  #218 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #218 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #218 (line in Coconut source)
                        _coconut_match_set_name_entry = _coconut_match_temp_10[0]  #218 (line in Coconut source)
                        _coconut_case_match_check_5 = True  #218 (line in Coconut source)
                if _coconut_case_match_check_5:  #218 (line in Coconut source)
                    entry = _coconut_match_set_name_entry  #218 (line in Coconut source)
                if _coconut_case_match_check_5 is True:  #218 (line in Coconut source)
                    return atomicModifyIORef_(ref, lambda store: (insert(key, entry, store), res))  #219 (line in Coconut source)


            if _coconut_case_match_check_5 is False:  #215 (line in Coconut source)
                if TYPE_CHECKING:  #215 (line in Coconut source)
                    _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #215 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #215 (line in Coconut source)
                        _coconut.match_already_handled()  #215 (line in Coconut source)
                    else:  #215 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_5)  #215 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_5)  #215 (line in Coconut source)

        else:  #209 (line in Coconut source)
            if TYPE_CHECKING:  #209 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #209 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #209 (line in Coconut source)
                    _coconut.match_already_handled()  #209 (line in Coconut source)
                else:  #209 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_4)  #209 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_4)  #209 (line in Coconut source)
                try: assert not _coconut.isinstance(found, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing)  #209 (line in Coconut source)
                finally: pass  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cached)  #204 (line in Coconut source)


__all__ = [  #222 (line in Coconut source)
    "CacheResponse",  #223 (line in Coconut source)
    "parseCacheResponse",  #224 (line in Coconut source)
    "parseDate",  #225 (line in Coconut source)
    "shouldCache",  #226 (line in Coconut source)
    "validateEntry",  #227 (line in Coconut source)
    "cacheStore"]  #228 (line in Coconut source)
