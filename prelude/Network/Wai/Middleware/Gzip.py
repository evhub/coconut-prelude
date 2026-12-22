#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6dc3878b

# Compiled with Coconut version 3.4.0-post_dev20
# This file was compiled from ../../../../prelude-source/Network/Wai/Middleware/Gzip.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wai.Middleware.Gzip (from the wai-extra package): compressing what's
sent to those who say that they can read it.

    gzip(defaultGzipSettings)       # a Middleware

What it compresses is text (including JavaScript, JSON, and so on), unless it's
too short for it to be worth it. Files are left as they are, by default.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev20', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.abspath(__file__))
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import gzip as _gzip  #11 (line in Coconut source)
import hashlib as _hashlib  #12 (line in Coconut source)
import os as _os  #13 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #14 (line in Coconut source)
import zlib as _zlib  #15 (line in Coconut source)

from prelude.base.classes import bind  #17 (line in Coconut source)
from prelude.base.io import IO  #18 (line in Coconut source)
from prelude.base.io import unIO  #18 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import Nothing  #19 (line in Coconut source)
from prelude.base.types import Unit  #19 (line in Coconut source)
from prelude.base.types import maybe  #19 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #20 (line in Coconut source)
from prelude.Data.ByteString.Builder import toLazyByteString  #20 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #21 (line in Coconut source)
from prelude.Data.List import lookup  #22 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import ResponseHeaders  #23 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hAcceptEncoding  #23 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentEncoding  #23 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentLength  #23 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentType  #23 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hUserAgent  #23 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hVary  #23 (line in Coconut source)
from prelude.Network.Wai import Application  #32 (line in Coconut source)
from prelude.Network.Wai import Middleware  #32 (line in Coconut source)
from prelude.Network.Wai import Request  #32 (line in Coconut source)
from prelude.Network.Wai import Response  #32 (line in Coconut source)
from prelude.Network.Wai import ResponseBuilder  #32 (line in Coconut source)
from prelude.Network.Wai import ResponseFile  #32 (line in Coconut source)
from prelude.Network.Wai import ResponseRaw  #32 (line in Coconut source)
from prelude.Network.Wai import ResponseReceived  #32 (line in Coconut source)
from prelude.Network.Wai import StreamingBody  #32 (line in Coconut source)
from prelude.Network.Wai import responseFile  #32 (line in Coconut source)
from prelude.Network.Wai import mapResponseHeaders  #32 (line in Coconut source)
from prelude.Network.Wai import responseBuilder  #32 (line in Coconut source)
from prelude.Network.Wai import responseHeaders  #32 (line in Coconut source)
from prelude.Network.Wai import responseStatus  #32 (line in Coconut source)
from prelude.Network.Wai import responseStream  #32 (line in Coconut source)
from prelude.Network.Wai import responseToStream  #32 (line in Coconut source)
from prelude.Network.Wai.Header import contentLength  #33 (line in Coconut source)
from prelude.Network.Wai.Header import parseQValueList  #33 (line in Coconut source)


class _coconut_union_GzipFiles(_coconut.union_base):  #36 (line in Coconut source)
    """
    data GzipFiles
        = GzipIgnore | GzipCompress | GzipCacheFolder FilePath | GzipPreCompressed GzipFiles
    -- what to do with files: nothing, compress them each time, compress them
    --  once and save that, or, if there's a file with ".gz" after its name,
    --  send that
    """  #43 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    if TYPE_CHECKING:  #36 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[GzipIgnore], _coconut.typing.Type[GzipCompress], _coconut.typing.Type[GzipCacheFolder], _coconut.typing.Type[GzipPreCompressed]], ...]]'  #36 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_GzipFiles]]'  #36 (line in Coconut source)
    else:  #36 (line in Coconut source)
        _coconut_union_variants = ('GzipIgnore', 'GzipCompress', 'GzipCacheFolder', 'GzipPreCompressed')  #36 (line in Coconut source)
_coconut.class_named(_coconut_py_str('GzipFiles'))(_coconut_union_GzipFiles)  #36 (line in Coconut source)
class GzipIgnore(_coconut_union_GzipFiles, _coconut.collections.namedtuple("GzipIgnore", ()), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ()  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)

class GzipCompress(_coconut_union_GzipFiles, _coconut.collections.namedtuple("GzipCompress", ()), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ()  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)

class GzipCacheFolder(_coconut_union_GzipFiles, _coconut.typing.NamedTuple("GzipCacheFolder", [("folder", 'str')]), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('folder',)  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        folder: str  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (folder,) = _coconut.data_field_getters(1)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('folder',))  #46 (line in Coconut source)
class GzipPreCompressed(_coconut_union_GzipFiles, _coconut.typing.NamedTuple("GzipPreCompressed", [("otherwise_", 'GzipFiles')]), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('otherwise_',)  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        otherwise_: GzipFiles  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (otherwise_,) = _coconut.data_field_getters(1)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('otherwise_',))  #47 (line in Coconut source)


if TYPE_CHECKING:  #36 (line in Coconut source)
    GzipFiles = GzipIgnore | GzipCompress | GzipCacheFolder | GzipPreCompressed  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    _coconut_union_GzipFiles.__union_variants__ = (GzipIgnore, GzipCompress, GzipCacheFolder, GzipPreCompressed)  #36 (line in Coconut source)
    _coconut_union_GzipFiles.__union__ = _coconut_union_GzipFiles  #36 (line in Coconut source)
    GzipFiles = _coconut_union_GzipFiles  #36 (line in Coconut source)

def defaultCheckMime(mime_type: bytes) -> bool:  #50 (line in Coconut source)
    """
    defaultCheckMime :: ByteString -> Bool
    -- whether it's text, more or less
    """  #54 (line in Coconut source)
    return mime_type.startswith((b"text/", b"image/svg+xml")) or mime_type.split(b";")[0].strip() in _TEXTUAL  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultCheckMime)  #50 (line in Coconut source)


_TEXTUAL = {  #58 (line in Coconut source)
    b"application/json",  #59 (line in Coconut source)
    b"application/javascript",  #60 (line in Coconut source)
    b"application/x-javascript",  #61 (line in Coconut source)
    b"application/ecmascript",  #62 (line in Coconut source)
    b"application/xml",  #63 (line in Coconut source)
    b"application/xhtml+xml",  #64 (line in Coconut source)
    b"application/rss+xml",  #65 (line in Coconut source)
    b"application/atom+xml",  #66 (line in Coconut source)
    b"image/x-icon",}  #67 (line in Coconut source)


class GzipSettings(_coconut.typing.NamedTuple("GzipSettings", [("gzipFiles", 'GzipFiles'), ("gzipCheckMime", '_coconut.typing.Callable[[bytes], bool]'), ("gzipSizeThreshold", 'int')])):  #71 (line in Coconut source)
    """
    data GzipSettings = GzipSettings {gzipFiles :: GzipFiles, gzipCheckMime :: ByteString -> Bool, gzipSizeThreshold :: Integer}
    """  #78 (line in Coconut source)


#: defaultGzipSettings :: GzipSettings
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('gzipFiles', 'gzipCheckMime', 'gzipSizeThreshold')  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        gzipFiles: GzipFiles  #71 (line in Coconut source)
        gzipCheckMime: _coconut.typing.Callable[[bytes], bool]  #71 (line in Coconut source)
        gzipSizeThreshold: int  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (gzipFiles, gzipCheckMime, gzipSizeThreshold,) = _coconut.data_field_getters(3)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    def __new__(cls,  #71 (line in Coconut source)
        gzipFiles: GzipFiles=GzipIgnore(),  #72 (line in Coconut source)
        gzipCheckMime: _coconut.typing.Callable[[bytes], bool]=defaultCheckMime,  #73 (line in Coconut source)
        gzipSizeThreshold: int=860):  #74 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (gzipFiles, gzipCheckMime, gzipSizeThreshold))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #71 (line in Coconut source)
        _field_defaults = {"gzipFiles": __new__.__defaults__[0], "gzipCheckMime": __new__.__defaults__[1], "gzipSizeThreshold": __new__.__defaults__[2]}  #71 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('gzipFiles', 'gzipCheckMime', 'gzipSizeThreshold'))  #71 (line in Coconut source)

defaultGzipSettings: GzipSettings = GzipSettings()  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)


def gzip(settings: GzipSettings) -> Middleware:  #85 (line in Coconut source)
    """
    gzip :: GzipSettings -> Middleware
    """  #88 (line in Coconut source)
    return lambda app: _coconut_partial(_gzipped, settings, app)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gzip)  #85 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def _gzipped(settings: GzipSettings, app: Application, req: Request, respond: _coconut.typing.Callable[[Response], IO[ResponseReceived]]) -> IO[ResponseReceived]:  #92 (line in Coconut source)
    return _coconut_tail_call_of(app)(req, lambda res: (  #93 (line in Coconut source)
        respond(res) if not _should_compress(settings, res)  #94 (line in Coconut source)
        else respond(_vary(res)) if not _accepts_gzip(req)  #96 (line in Coconut source)
        else respond(_compressed(settings, res))))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gzipped)  #92 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def _vary(res: Response) -> Response:  #101 (line in Coconut source)
    return _coconut_tail_call_of(mapResponseHeaders)(lambda headers: (  #101 (line in Coconut source)
        headers if any((name == hVary and b"accept-encoding" in value.lower() for name, value in headers))  #102 (line in Coconut source)
        else [(hVary, b"Accept-Encoding"), *headers])  #103 (line in Coconut source)
        , res)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_vary)  #101 (line in Coconut source)


def _accepts_gzip(req: Request) -> bool:  #107 (line in Coconut source)
    _coconut_where_accepted_0 = maybe(b"", ident, lookup(hAcceptEncoding, req.requestHeaders))  #109 (line in Coconut source)
    _coconut_where_is_old_0 = b"MSIE 6" in maybe(b"", ident, lookup(hUserAgent, req.requestHeaders))  #110 (line in Coconut source)


    return any((name in (b"gzip", b"x-gzip") and quality != Just(0) for name, quality in parseQValueList(_coconut_where_accepted_0))) and not _coconut_where_is_old_0  #108 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_accepts_gzip)  #107 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def _should_compress(settings: GzipSettings, res: Response) -> bool:  #113 (line in Coconut source)
    _coconut_where_headers_0 = responseHeaders(res)  #121 (line in Coconut source)


    if TYPE_CHECKING:  #114 (line in Coconut source)
        return (responseStatus(res).statusCode not in (204, 206, 304)  #115 (line in Coconut source)
            and (isinstance)(lookup(hContentEncoding, _coconut_where_headers_0), Nothing)  #116 (line in Coconut source)
            and maybe(False, settings.gzipCheckMime, lookup(hContentType, _coconut_where_headers_0))  #117 (line in Coconut source)
            and maybe(True, (_coconut_left_section(_coconut.operator.le, settings.gzipSizeThreshold)), contentLength(_coconut_where_headers_0))  #118 (line in Coconut source)
            and _is_worth_it(settings, res))  #119 (line in Coconut source)
    else:  #115 (line in Coconut source)
        if not (responseStatus(res).statusCode not in (204, 206, 304)):  #115 (line in Coconut source)
            return False  #115 (line in Coconut source)
        _coconut_tail_operand_0 = (isinstance)(lookup(hContentEncoding, _coconut_where_headers_0), Nothing)  #116 (line in Coconut source)
        if not _coconut_tail_operand_0:  #117 (line in Coconut source)
            return _coconut_tail_operand_0  #117 (line in Coconut source)
        _coconut_tail_operand_0 = maybe(False, settings.gzipCheckMime, lookup(hContentType, _coconut_where_headers_0))  #117 (line in Coconut source)
        if not _coconut_tail_operand_0:  #118 (line in Coconut source)
            return _coconut_tail_operand_0  #118 (line in Coconut source)
        _coconut_tail_operand_0 = maybe(True, (_coconut_left_section(_coconut.operator.le, settings.gzipSizeThreshold)), contentLength(_coconut_where_headers_0))  #118 (line in Coconut source)
        if not _coconut_tail_operand_0:  #119 (line in Coconut source)
            return _coconut_tail_operand_0  #119 (line in Coconut source)
        return _coconut_tail_call_of(_is_worth_it)(settings, res)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_should_compress)  #113 (line in Coconut source)


if TYPE_CHECKING:  #124 (line in Coconut source)
    def _is_worth_it(settings: GzipSettings, res: Response) -> bool:  #124 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #124 (line in Coconut source)
else:  #124 (line in Coconut source)
    @_coconut_match_params('0 settings, res', {"settings": 'GzipSettings', "res": 'Response', "return": 'bool'})  #124 (line in Coconut source)
    def _is_worth_it(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #124 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #124 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #124 (line in Coconut source)

        if TYPE_CHECKING:  #124 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #124 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #124 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #124 (line in Coconut source)
        if not _coconut_match_check_0:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #126 (line in Coconut source)
            if TYPE_CHECKING:  #126 (line in Coconut source)
                _coconut_match_set_name_res = _coconut_sentinel  #126 (line in Coconut source)
                res = _coconut_sentinel  #126 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("res" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("res")  #126 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, ResponseRaw):  #126 (line in Coconut source)
                    _coconut_match_set_name_res = _coconut_match_temp_0  #126 (line in Coconut source)
                    if not _coconut_match_kwargs:  #126 (line in Coconut source)
                        _coconut_match_check_0 = True  #126 (line in Coconut source)
            if _coconut_match_check_0:  #126 (line in Coconut source)
                res = _coconut_match_set_name_res  #126 (line in Coconut source)

                return False  #126 (line in Coconut source)

        if not _coconut_match_check_0:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #127 (line in Coconut source)
            if TYPE_CHECKING:  #127 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #127 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_sentinel  #127 (line in Coconut source)
                _coconut_match_set_name_res = _coconut_sentinel  #127 (line in Coconut source)
                settings = _coconut_sentinel  #127 (line in Coconut source)
                res = _coconut_sentinel  #127 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("settings" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("res" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("settings")  #127 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("res")  #127 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, ResponseFile):  #127 (line in Coconut source)
                    _coconut_match_set_name_settings = _coconut_match_temp_1  #127 (line in Coconut source)
                    _coconut_match_set_name_res = _coconut_match_temp_2  #127 (line in Coconut source)
                    if not _coconut_match_kwargs:  #127 (line in Coconut source)
                        _coconut_match_check_0 = True  #127 (line in Coconut source)
            if _coconut_match_check_0:  #127 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #127 (line in Coconut source)
                res = _coconut_match_set_name_res  #127 (line in Coconut source)

                return (settings.gzipFiles != GzipIgnore() and (isinstance)(res.part, Nothing)  #128 (line in Coconut source)
                    and _os.path.isfile(res.path) and _os.path.getsize(res.path) >= settings.gzipSizeThreshold)  #129 (line in Coconut source)

        if not _coconut_match_check_0:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #131 (line in Coconut source)
            if TYPE_CHECKING:  #131 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #131 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_sentinel  #131 (line in Coconut source)
                _coconut_match_set_name_res = _coconut_sentinel  #131 (line in Coconut source)
                settings = _coconut_sentinel  #131 (line in Coconut source)
                res = _coconut_sentinel  #131 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("settings" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("res" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("settings")  #131 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("res")  #131 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, ResponseBuilder):  #131 (line in Coconut source)
                    _coconut_match_set_name_settings = _coconut_match_temp_3  #131 (line in Coconut source)
                    _coconut_match_set_name_res = _coconut_match_temp_4  #131 (line in Coconut source)
                    if not _coconut_match_kwargs:  #131 (line in Coconut source)
                        _coconut_match_check_0 = True  #131 (line in Coconut source)
            if _coconut_match_check_0:  #131 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #131 (line in Coconut source)
                res = _coconut_match_set_name_res  #131 (line in Coconut source)

                return len(toLazyByteString(res.builder)) >= settings.gzipSizeThreshold  #131 (line in Coconut source)

        if not _coconut_match_check_0:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #132 (line in Coconut source)
            if TYPE_CHECKING:  #132 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #132 (line in Coconut source)
            if _coconut_match_args_len == 2:  #132 (line in Coconut source)
                if not _coconut_match_kwargs:  #132 (line in Coconut source)
                    _coconut_match_check_0 = True  #132 (line in Coconut source)
            if _coconut_match_check_0:  #132 (line in Coconut source)

                return True  #132 (line in Coconut source)



        if _coconut_match_check_0 is False:  #124 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_worth_it:', _coconut_match_args)  #124 (line in Coconut source)




def _headers(res: Response) -> ResponseHeaders:  #135 (line in Coconut source)
    _coconut_where_unwanted_0 = (hContentLength, mk(b"ETag"))  #138 (line in Coconut source)


    return [(hContentEncoding, b"gzip"), *(header for header in responseHeaders(_vary(res)) if header[0] not in _coconut_where_unwanted_0)]  #136 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_headers)  #135 (line in Coconut source)


if TYPE_CHECKING:  #141 (line in Coconut source)
    @_coconut_tco  #141 (line in Coconut source)
    def _compressed(settings: GzipSettings, res: Response) -> Response:  #141 (line in Coconut source)
        """The response, compressed."""  #141 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #141 (line in Coconut source)
else:  #141 (line in Coconut source)
    @_coconut_tco  #141 (line in Coconut source)
    @_coconut_match_params('0 settings, res', {"settings": 'GzipSettings', "res": 'Response', "return": 'Response'})  #142 (line in Coconut source)
    def _compressed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #141 (line in Coconut source)
        """The response, compressed."""  #141 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #141 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #141 (line in Coconut source)

        if TYPE_CHECKING:  #141 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #141 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #141 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #141 (line in Coconut source)
        if not _coconut_match_check_1:  #144 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #144 (line in Coconut source)
            if TYPE_CHECKING:  #144 (line in Coconut source)
                _coconut_match_set_name_res = _coconut_sentinel  #144 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_sentinel  #144 (line in Coconut source)
                _coconut_match_set_name_builder = _coconut_sentinel  #144 (line in Coconut source)
                res = _coconut_sentinel  #144 (line in Coconut source)
                status = _coconut_sentinel  #144 (line in Coconut source)
                builder = _coconut_sentinel  #144 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("res" in _coconut_match_kwargs)):  #144 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("res")  #144 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, ResponseBuilder):  #144 (line in Coconut source)
                    _coconut_match_set_name_res = _coconut_match_temp_5  #144 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, ResponseBuilder, 'ResponseBuilder', 3)  #144 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #144 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_6[0]  #144 (line in Coconut source)
                        _coconut_match_set_name_builder = _coconut_match_temp_6[2]  #144 (line in Coconut source)
                        if not _coconut_match_kwargs:  #144 (line in Coconut source)
                            _coconut_match_check_1 = True  #144 (line in Coconut source)
            if _coconut_match_check_1:  #144 (line in Coconut source)
                res = _coconut_match_set_name_res  #144 (line in Coconut source)
                status = _coconut_match_set_name_status  #144 (line in Coconut source)
                builder = _coconut_match_set_name_builder  #144 (line in Coconut source)

                return _coconut_tail_call_of(responseBuilder)(status, _headers(res), byteString(_gzip.compress(toLazyByteString(builder), 6)))  #145 (line in Coconut source)

        if not _coconut_match_check_1:  #146 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #146 (line in Coconut source)
            if TYPE_CHECKING:  #146 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #146 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_sentinel  #146 (line in Coconut source)
                _coconut_match_set_name_res = _coconut_sentinel  #146 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #146 (line in Coconut source)
                settings = _coconut_sentinel  #146 (line in Coconut source)
                res = _coconut_sentinel  #146 (line in Coconut source)
                path = _coconut_sentinel  #146 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("settings" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("res" in _coconut_match_kwargs)):  #146 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("settings")  #146 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("res")  #146 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, ResponseFile):  #146 (line in Coconut source)
                    _coconut_match_set_name_settings = _coconut_match_temp_7  #146 (line in Coconut source)
                    _coconut_match_set_name_res = _coconut_match_temp_8  #146 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, ResponseFile, 'ResponseFile', 4)  #146 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #146 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_9[2]  #146 (line in Coconut source)
                        if not _coconut_match_kwargs:  #146 (line in Coconut source)
                            _coconut_match_check_1 = True  #146 (line in Coconut source)
            if _coconut_match_check_1:  #146 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #146 (line in Coconut source)
                res = _coconut_match_set_name_res  #146 (line in Coconut source)
                path = _coconut_match_set_name_path  #146 (line in Coconut source)

                return _coconut_tail_call_of(_compressed_file)(settings.gzipFiles, path, res)  #146 (line in Coconut source)

        if not _coconut_match_check_1:  #147 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #147 (line in Coconut source)
            if TYPE_CHECKING:  #147 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #147 (line in Coconut source)
                _coconut_match_set_name_res = _coconut_sentinel  #147 (line in Coconut source)
                res = _coconut_sentinel  #147 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("res" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("res")  #147 (line in Coconut source)
                _coconut_match_set_name_res = _coconut_match_temp_10  #147 (line in Coconut source)
                if not _coconut_match_kwargs:  #147 (line in Coconut source)
                    _coconut_match_check_1 = True  #147 (line in Coconut source)
            if _coconut_match_check_1:  #147 (line in Coconut source)
                res = _coconut_match_set_name_res  #147 (line in Coconut source)

                return _coconut_tail_call_of(_compressed_stream)(res)  #147 (line in Coconut source)



        if _coconut_match_check_1 is False:  #141 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _compressed:', _coconut_match_args)  #141 (line in Coconut source)




if TYPE_CHECKING:  #150 (line in Coconut source)
    @_coconut_tco  #150 (line in Coconut source)
    def _compressed_file(how: GzipFiles, path: str, res: Response) -> Response:  #150 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #150 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(how: GzipFiles, path: str, res: Response) -> None:  #150 (line in Coconut source)
        if _coconut.isinstance(how, GzipIgnore) or _coconut.isinstance(how, GzipCompress) or _coconut.isinstance(how, GzipCacheFolder) or _coconut.isinstance(how, GzipPreCompressed):  #150 (line in Coconut source)
            pass  #150 (line in Coconut source)
        else:  #150 (line in Coconut source)
            _coconut.match_must_be_total(how)  #150 (line in Coconut source)

else:  #150 (line in Coconut source)
    @_coconut_tco  #150 (line in Coconut source)
    @_coconut_match_params('1 how, path, res', {"how": 'GzipFiles', "path": 'str', "res": 'Response', "return": 'Response'})  #151 (line in Coconut source)
    def _compressed_file(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #150 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #150 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #150 (line in Coconut source)
        while True:  #150 (line in Coconut source)
            _coconut_match_check_2 = False  # type: _coconut.bool  #150 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #150 (line in Coconut source)

            if TYPE_CHECKING:  #150 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #150 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #150 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #150 (line in Coconut source)
            if not _coconut_match_check_2:  #152 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #152 (line in Coconut source)
                if TYPE_CHECKING:  #152 (line in Coconut source)
                    _coconut_match_set_name_res = _coconut_sentinel  #152 (line in Coconut source)
                    res = _coconut_sentinel  #152 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("res" in _coconut_match_kwargs)):  #152 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #152 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("res")  #152 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, GzipIgnore):  #152 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is GzipIgnore and _coconut.len(_coconut_match_temp_11) == 0 else _coconut_match_data_fields(_coconut_match_temp_11, GzipIgnore, 'GzipIgnore', 0)  #152 (line in Coconut source)
                        _coconut_match_set_name_res = _coconut_match_temp_12  #152 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #152 (line in Coconut source)
                            if not _coconut_match_kwargs:  #152 (line in Coconut source)
                                _coconut_match_check_2 = True  #152 (line in Coconut source)
                if _coconut_match_check_2:  #152 (line in Coconut source)
                    res = _coconut_match_set_name_res  #152 (line in Coconut source)

                    return res  #152 (line in Coconut source)

            if not _coconut_match_check_2:  #153 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #153 (line in Coconut source)
                if TYPE_CHECKING:  #153 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #153 (line in Coconut source)
                    _coconut_match_set_name_res = _coconut_sentinel  #153 (line in Coconut source)
                    res = _coconut_sentinel  #153 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("res" in _coconut_match_kwargs)):  #153 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #153 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("res")  #153 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, GzipCompress):  #153 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is GzipCompress and _coconut.len(_coconut_match_temp_14) == 0 else _coconut_match_data_fields(_coconut_match_temp_14, GzipCompress, 'GzipCompress', 0)  #153 (line in Coconut source)
                        _coconut_match_set_name_res = _coconut_match_temp_15  #153 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #153 (line in Coconut source)
                            if not _coconut_match_kwargs:  #153 (line in Coconut source)
                                _coconut_match_check_2 = True  #153 (line in Coconut source)
                if _coconut_match_check_2:  #153 (line in Coconut source)
                    res = _coconut_match_set_name_res  #153 (line in Coconut source)

                    return _coconut_tail_call_of(_compressed_stream)(res)  #153 (line in Coconut source)

            if not _coconut_match_check_2:  #154 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #154 (line in Coconut source)
                if TYPE_CHECKING:  #154 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #154 (line in Coconut source)
                    _coconut_match_set_name_folder = _coconut_sentinel  #154 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_sentinel  #154 (line in Coconut source)
                    _coconut_match_set_name_res = _coconut_sentinel  #154 (line in Coconut source)
                    folder = _coconut_sentinel  #154 (line in Coconut source)
                    path = _coconut_sentinel  #154 (line in Coconut source)
                    res = _coconut_sentinel  #154 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("path" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("res" in _coconut_match_kwargs)):  #154 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #154 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("path")  #154 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("res")  #154 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, GzipCacheFolder):  #154 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is GzipCacheFolder and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, GzipCacheFolder, 'GzipCacheFolder', 1)  #154 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_18  #154 (line in Coconut source)
                        _coconut_match_set_name_res = _coconut_match_temp_19  #154 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #154 (line in Coconut source)
                            _coconut_match_set_name_folder = _coconut_match_temp_20[0]  #154 (line in Coconut source)
                            if not _coconut_match_kwargs:  #154 (line in Coconut source)
                                _coconut_match_check_2 = True  #154 (line in Coconut source)
                if _coconut_match_check_2:  #154 (line in Coconut source)
                    folder = _coconut_match_set_name_folder  #154 (line in Coconut source)
                    path = _coconut_match_set_name_path  #154 (line in Coconut source)
                    res = _coconut_match_set_name_res  #154 (line in Coconut source)

                    return _coconut_tail_call_of(_another_file)(res, _cached(folder, path))  #154 (line in Coconut source)

            if not _coconut_match_check_2:  #155 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #155 (line in Coconut source)
                if TYPE_CHECKING:  #155 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #155 (line in Coconut source)
                    _coconut_match_set_name_others = _coconut_sentinel  #155 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_sentinel  #155 (line in Coconut source)
                    _coconut_match_set_name_res = _coconut_sentinel  #155 (line in Coconut source)
                    others = _coconut_sentinel  #155 (line in Coconut source)
                    path = _coconut_sentinel  #155 (line in Coconut source)
                    res = _coconut_sentinel  #155 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("path" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("res" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #155 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("path")  #155 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("res")  #155 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, GzipPreCompressed):  #155 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is GzipPreCompressed and _coconut.len(_coconut_match_temp_21) == 1 else _coconut_match_data_fields(_coconut_match_temp_21, GzipPreCompressed, 'GzipPreCompressed', 1)  #155 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_22  #155 (line in Coconut source)
                        _coconut_match_set_name_res = _coconut_match_temp_23  #155 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #155 (line in Coconut source)
                            _coconut_match_set_name_others = _coconut_match_temp_24[0]  #155 (line in Coconut source)
                            if not _coconut_match_kwargs:  #155 (line in Coconut source)
                                _coconut_match_check_2 = True  #155 (line in Coconut source)
                if _coconut_match_check_2:  #155 (line in Coconut source)
                    others = _coconut_match_set_name_others  #155 (line in Coconut source)
                    path = _coconut_match_set_name_path  #155 (line in Coconut source)
                    res = _coconut_match_set_name_res  #155 (line in Coconut source)

                    if _os.path.isfile(path + ".gz"):  #156 (line in Coconut source)
                        return _coconut_tail_call_of(_another_file)(res, path + ".gz")  #156 (line in Coconut source)
                    try:  #156 (line in Coconut source)
                        _coconut_tre_check_0 = _compressed_file is _coconut_recursive_func_0  #156 (line in Coconut source)
                    except _coconut.NameError:  #156 (line in Coconut source)
                        _coconut_tre_check_0 = False  #156 (line in Coconut source)
                    if _coconut_tre_check_0:  #156 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(others, path, res)  #156 (line in Coconut source)
                        continue  #156 (line in Coconut source)
                    else:  #156 (line in Coconut source)
                        return _coconut_tail_call_of(_compressed_file)(others, path, res)  #156 (line in Coconut source)




            if _coconut_match_check_2 is False:  #150 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _compressed_file:', _coconut_match_args)  #150 (line in Coconut source)
            return None  #150 (line in Coconut source)

    _coconut_recursive_func_0 = _compressed_file  #150 (line in Coconut source)



@_coconut_tco  #159 (line in Coconut source)
def _another_file(res: Response, path: str) -> Response:  #159 (line in Coconut source)
    return _coconut_tail_call_of(responseFile)(responseStatus(res), _headers(res), path)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_another_file)  #159 (line in Coconut source)


def _cached(folder: str, path: str) -> str:  #162 (line in Coconut source)
    """Where the compressed version of a file is, making it if it isn't there."""  #163 (line in Coconut source)
    stat = _os.stat(path)  #164 (line in Coconut source)
    key = _hashlib.sha256("{_coconut_format_0}\0{_coconut_format_1}\0{_coconut_format_2}".format(_coconut_format_0=(_os.path.abspath(path)), _coconut_format_1=(stat.st_mtime_ns), _coconut_format_2=(stat.st_size)).encode()).hexdigest()  #165 (line in Coconut source)
    cached = _os.path.join(folder, key + ".gz")  #166 (line in Coconut source)
    if not _os.path.exists(cached):  #167 (line in Coconut source)
        _os.makedirs(folder, exist_ok=True)  #168 (line in Coconut source)
        unfinished = "{_coconut_format_0}.{_coconut_format_1}.{_coconut_format_2}".format(_coconut_format_0=(cached), _coconut_format_1=(_os.getpid()), _coconut_format_2=(id(stat)))  #169 (line in Coconut source)
        with open(path, "rb") as source, _gzip.open(unfinished, "wb") as target:  #170 (line in Coconut source)
            (consume)((map)(target.write, iter(lambda: source.read(65536), b"")))  #171 (line in Coconut source)
# (so that nobody sees half of it)
        _os.replace(unfinished, cached)  #173 (line in Coconut source)
    return cached  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cached)  #162 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def _compressed_stream(res: Response) -> Response:  #177 (line in Coconut source)
    status, _headers_of_res, with_body = responseToStream(res)  #178 (line in Coconut source)
    return _coconut_tail_call_of(responseStream)(status, _headers(res), lambda write, flush: with_body(lambda body: _compress_body(body, write, flush)))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compressed_stream)  #177 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def _compress_body(body: StreamingBody, write: _coconut.typing.Callable[[T.Any], IO[Unit]], flush: IO[Unit]) -> IO[T.Any]:  #182 (line in Coconut source)
    compressor = _zlib.compressobj(6, _zlib.DEFLATED, 31)  #183 (line in Coconut source)
    @_coconut_tco  #184 (line in Coconut source)
    def send(data: bytes) -> Unit:  #184 (line in Coconut source)
        if data:  #184 (line in Coconut source)
            return _coconut_tail_call_of(unIO)(write(data))  #184 (line in Coconut source)
        return ()  #184 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(send, None, {"bytes": lambda: bytes, "Unit": lambda: Unit})  #184 (line in Coconut source)


    @_coconut_tco  #185 (line in Coconut source)
    def write_compressed(data: T.Any) -> IO[Unit]:  #185 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: send(compressor.compress(data if (isinstance)(data, bytes) else toLazyByteString(data))))  #186 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(write_compressed, None, {"T": lambda: T, "IO": lambda: IO, "Unit": lambda: Unit})  #185 (line in Coconut source)


    flush_compressed = (bind)(IO(lambda: send(compressor.flush(_zlib.Z_SYNC_FLUSH))), (lambda _: flush))  #187 (line in Coconut source)
    return _coconut_tail_call_of((bind))(body(write_compressed, flush_compressed), (lambda _: IO(lambda: send(compressor.flush()))))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compress_body)  #182 (line in Coconut source)


__all__ = [  #191 (line in Coconut source)
    "GzipFiles",  #192 (line in Coconut source)
    "defaultCheckMime",  #193 (line in Coconut source)
    "GzipSettings",  #194 (line in Coconut source)
    "defaultGzipSettings",  #195 (line in Coconut source)
    "gzip",  #196 (line in Coconut source)
    "GzipIgnore",  #197 (line in Coconut source)
    "GzipCompress",  #198 (line in Coconut source)
    "GzipCacheFolder",  #199 (line in Coconut source)
    "GzipPreCompressed"]  #200 (line in Coconut source)
