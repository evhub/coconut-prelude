#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd905525e

# Compiled with Coconut version 3.4.0-post_dev75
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



import gzip as _gzip  #11 (line in Coconut source)
import hashlib as _hashlib  #12 (line in Coconut source)
import os as _os  #13 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)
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
from prelude.Network.Wai.Header import contentLength  #50 (line in Coconut source)
from prelude.Network.Wai.Header import parseQValueList  #50 (line in Coconut source)


class _coconut_union_GzipFiles(_coconut.union_base):  #53 (line in Coconut source)
    """
    data GzipFiles
        = GzipIgnore | GzipCompress | GzipCacheFolder FilePath | GzipPreCompressed GzipFiles
    -- what to do with files: nothing, compress them each time, compress them
    --  once and save that, or, if there's a file with ".gz" after its name,
    --  send that
    """  #60 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    if TYPE_CHECKING:  #53 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[GzipIgnore], _coconut.typing.Type[GzipCompress], _coconut.typing.Type[GzipCacheFolder], _coconut.typing.Type[GzipPreCompressed]], ...]]'  #53 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_GzipFiles]]'  #53 (line in Coconut source)
    else:  #53 (line in Coconut source)
        _coconut_union_variants = ('GzipIgnore', 'GzipCompress', 'GzipCacheFolder', 'GzipPreCompressed')  #53 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_GzipFiles = _coconut.class_named(_coconut_py_str('GzipFiles'))(_coconut_union_GzipFiles)  #53 (line in Coconut source)
class GzipIgnore(_coconut_union_GzipFiles, _coconut.collections.namedtuple("GzipIgnore", ()), _coconut.union_variant):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ()  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)

class GzipCompress(_coconut_union_GzipFiles, _coconut.collections.namedtuple("GzipCompress", ()), _coconut.union_variant):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ()  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)

class GzipCacheFolder(_coconut_union_GzipFiles, _coconut.NamedTuple("GzipCacheFolder", [("folder", 'str')]), _coconut.union_variant):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('folder',)  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        folder: str  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (folder,) = _coconut.data_field_getters(1)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('folder',))  #63 (line in Coconut source)
class GzipPreCompressed(_coconut_union_GzipFiles, _coconut.NamedTuple("GzipPreCompressed", [("otherwise_", 'GzipFiles')]), _coconut.union_variant):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('otherwise_',)  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        otherwise_: GzipFiles  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (otherwise_,) = _coconut.data_field_getters(1)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('otherwise_',))  #64 (line in Coconut source)


if TYPE_CHECKING:  #53 (line in Coconut source)
    GzipFiles = GzipIgnore | GzipCompress | GzipCacheFolder | GzipPreCompressed  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    _coconut_union_GzipFiles.__union_variants__ = (GzipIgnore, GzipCompress, GzipCacheFolder, GzipPreCompressed)  #53 (line in Coconut source)
    _coconut_union_GzipFiles.__union__ = _coconut_union_GzipFiles  #53 (line in Coconut source)
    GzipFiles = _coconut_union_GzipFiles  #53 (line in Coconut source)

def defaultCheckMime(mime_type: bytes) -> bool:  #67 (line in Coconut source)
    """
    defaultCheckMime :: ByteString -> Bool
    -- whether it's text, more or less
    """  #71 (line in Coconut source)
    return (  #72 (line in Coconut source)
        mime_type.startswith((b"text/", b"image/svg+xml"))  #73 (line in Coconut source)
        or mime_type.split(b";")[0].strip() in _TEXTUAL)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultCheckMime)  #67 (line in Coconut source)


_TEXTUAL = {  #78 (line in Coconut source)
    b"application/json",  #79 (line in Coconut source)
    b"application/javascript",  #80 (line in Coconut source)
    b"application/x-javascript",  #81 (line in Coconut source)
    b"application/ecmascript",  #82 (line in Coconut source)
    b"application/xml",  #83 (line in Coconut source)
    b"application/xhtml+xml",  #84 (line in Coconut source)
    b"application/rss+xml",  #85 (line in Coconut source)
    b"application/atom+xml",  #86 (line in Coconut source)
    b"image/x-icon",}  #87 (line in Coconut source)


class GzipSettings(_coconut.NamedTuple("GzipSettings", [("gzipFiles", 'GzipFiles'), ("gzipCheckMime", '_coconut.typing.Callable[[bytes], bool]'), ("gzipSizeThreshold", 'int')])):  #91 (line in Coconut source)
    """
    data GzipSettings = GzipSettings {gzipFiles :: GzipFiles, gzipCheckMime :: ByteString -> Bool, gzipSizeThreshold :: Integer}
    """  #98 (line in Coconut source)


    #: defaultGzipSettings :: GzipSettings
    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('gzipFiles', 'gzipCheckMime', 'gzipSizeThreshold')  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        gzipFiles: GzipFiles  #91 (line in Coconut source)
        gzipCheckMime: _coconut.typing.Callable[[bytes], bool]  #91 (line in Coconut source)
        gzipSizeThreshold: int  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (gzipFiles, gzipCheckMime, gzipSizeThreshold,) = _coconut.data_field_getters(3)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)
    def __new__(cls,  #91 (line in Coconut source)
        gzipFiles: GzipFiles=GzipIgnore(),  #92 (line in Coconut source)
        gzipCheckMime: _coconut.typing.Callable[[bytes], bool]=defaultCheckMime,  #93 (line in Coconut source)
        gzipSizeThreshold: int=860):  #94 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (gzipFiles, gzipCheckMime, gzipSizeThreshold))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #91 (line in Coconut source)
        _field_defaults = {"gzipFiles": __new__.__defaults__[0], "gzipCheckMime": __new__.__defaults__[1], "gzipSizeThreshold": __new__.__defaults__[2]}  #91 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('gzipFiles', 'gzipCheckMime', 'gzipSizeThreshold'))  #91 (line in Coconut source)

defaultGzipSettings: GzipSettings = GzipSettings()  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #102 (line in Coconut source)


def gzip(settings: GzipSettings) -> Middleware:  #105 (line in Coconut source)
    """
    gzip :: GzipSettings -> Middleware
    """  #108 (line in Coconut source)
    return lambda app: _coconut_partial(_gzipped, settings, app)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gzip)  #105 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def _gzipped(  #112 (line in Coconut source)
    settings: GzipSettings,  #113 (line in Coconut source)
    app: Application,  #114 (line in Coconut source)
    req: Request,  #115 (line in Coconut source)
    respond: _coconut.typing.Callable[[Response], IO[ResponseReceived]]  #116 (line in Coconut source)
    ) -> IO[ResponseReceived]:  #117 (line in Coconut source)
    return _coconut_tail_call_of(app)(req, lambda res: (  #118 (line in Coconut source)
        respond(res) if not _should_compress(settings, res)  #119 (line in Coconut source)
        # (a cache in between has to know that it isn't the same for everyone)
        else respond(_vary(res)) if not _accepts_gzip(req)  #121 (line in Coconut source)
        else respond(_compressed(settings, res))))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gzipped)  #112 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def _vary(res: Response) -> Response:  #126 (line in Coconut source)
    return _coconut_tail_call_of(mapResponseHeaders)(lambda headers: (  #126 (line in Coconut source)
        headers  #127 (line in Coconut source)
        if any(  #128 (line in Coconut source)
            (name == hVary and b"accept-encoding" in value.lower() for name, value in headers))  #129 (line in Coconut source)
        else [(hVary, b"Accept-Encoding"), *headers])  #131 (line in Coconut source)
        , res)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_vary)  #126 (line in Coconut source)


def _accepts_gzip(req: Request) -> bool:  #135 (line in Coconut source)
    _coconut_where_accepted_0 = maybe(b"", ident, lookup(hAcceptEncoding, req.requestHeaders))  #143 (line in Coconut source)
    _coconut_where_is_old_0 = b"MSIE 6" in maybe(b"", ident, lookup(hUserAgent, req.requestHeaders))  #144 (line in Coconut source)


    return (  #136 (line in Coconut source)
        any(  #137 (line in Coconut source)
            (name in (b"gzip", b"x-gzip") and quality != Just(0)  #138 (line in Coconut source)
            for name, quality in parseQValueList(_coconut_where_accepted_0))) and not _coconut_where_is_old_0)  #139 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_accepts_gzip)  #135 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def _should_compress(settings: GzipSettings, res: Response) -> bool:  #147 (line in Coconut source)
    _coconut_where_headers_0 = responseHeaders(res)  #155 (line in Coconut source)


    if TYPE_CHECKING:  #148 (line in Coconut source)
        return (responseStatus(res).statusCode not in (204, 206, 304)  #149 (line in Coconut source)
            and (isinstance)(lookup(hContentEncoding, _coconut_where_headers_0), Nothing)  #150 (line in Coconut source)
            and maybe(False, settings.gzipCheckMime, lookup(hContentType, _coconut_where_headers_0))  #151 (line in Coconut source)
            and maybe(True, (_coconut_left_section(_coconut.operator.le, settings.gzipSizeThreshold)), contentLength(_coconut_where_headers_0))  #152 (line in Coconut source)
            and _is_worth_it(settings, res))  #153 (line in Coconut source)
    else:  #149 (line in Coconut source)
        if not (responseStatus(res).statusCode not in (204, 206, 304)):  #149 (line in Coconut source)
            return False  #149 (line in Coconut source)
        _coconut_tail_operand_0 = (isinstance)(lookup(hContentEncoding, _coconut_where_headers_0), Nothing)  #150 (line in Coconut source)
        if not _coconut_tail_operand_0:  #151 (line in Coconut source)
            return _coconut_tail_operand_0  #151 (line in Coconut source)
        _coconut_tail_operand_0 = maybe(False, settings.gzipCheckMime, lookup(hContentType, _coconut_where_headers_0))  #151 (line in Coconut source)
        if not _coconut_tail_operand_0:  #152 (line in Coconut source)
            return _coconut_tail_operand_0  #152 (line in Coconut source)
        _coconut_tail_operand_0 = maybe(True, (_coconut_left_section(_coconut.operator.le, settings.gzipSizeThreshold)), contentLength(_coconut_where_headers_0))  #152 (line in Coconut source)
        if not _coconut_tail_operand_0:  #153 (line in Coconut source)
            return _coconut_tail_operand_0  #153 (line in Coconut source)
        return _coconut_tail_call_of(_is_worth_it)(settings, res)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_should_compress)  #147 (line in Coconut source)


if TYPE_CHECKING:  #158 (line in Coconut source)
    def _is_worth_it(settings: GzipSettings, res: Response) -> bool:  #158 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(ResponseRaw, _coconut.typing.cast(ResponseRaw, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #160 (line in Coconut source)
        if _coconut.is_instance(res, _coconut_case_instance_0):  #160 (line in Coconut source)
            _coconut_case_res_0 = res  #160 (line in Coconut source)
            return False  #160 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(ResponseFile, _coconut.typing.cast(ResponseFile, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #161 (line in Coconut source)
        if _coconut.is_instance(res, _coconut_case_instance_1):  #162 (line in Coconut source)
            _coconut_case_res_1 = res  #162 (line in Coconut source)
            return (settings.gzipFiles != GzipIgnore() and (isinstance)(_coconut_case_res_1.part, Nothing)  #162 (line in Coconut source)
                and _os.path.isfile(_coconut_case_res_1.path) and _os.path.getsize(  #163 (line in Coconut source)
                    _coconut_case_res_1.path  #164 (line in Coconut source)
                ) >= settings.gzipSizeThreshold)  #165 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(ResponseBuilder, _coconut.typing.cast(ResponseBuilder, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #167 (line in Coconut source)
        if _coconut.is_instance(res, _coconut_case_instance_2):  #168 (line in Coconut source)
            _coconut_case_res_2 = res  #168 (line in Coconut source)
            return (len(toLazyByteString(_coconut_case_res_2.builder)) >= settings.gzipSizeThreshold)  #168 (line in Coconut source)
        return True  #170 (line in Coconut source)


else:  #158 (line in Coconut source)
    @_coconut_match_params('0 settings, res', {"settings": 'GzipSettings', "res": 'Response', "return": 'bool'})  #158 (line in Coconut source)
    def _is_worth_it(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #158 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #158 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #158 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #158 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #158 (line in Coconut source)
        if not _coconut_match_check_0:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("res" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("res")  #160 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, ResponseRaw):  #160 (line in Coconut source)
                    _coconut_match_set_name_res = _coconut_match_temp_0  #160 (line in Coconut source)
                    if not _coconut_match_kwargs:  #160 (line in Coconut source)
                        _coconut_match_check_0 = True  #160 (line in Coconut source)
            if _coconut_match_check_0:  #160 (line in Coconut source)
                res = _coconut_match_set_name_res  #160 (line in Coconut source)

                return False  #160 (line in Coconut source)

        if not _coconut_match_check_0:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #161 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("settings" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("res" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("settings")  #161 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("res")  #161 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_match_temp_1  #161 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, ResponseFile):  #161 (line in Coconut source)
                    _coconut_match_set_name_res = _coconut_match_temp_2  #161 (line in Coconut source)
                    if not _coconut_match_kwargs:  #161 (line in Coconut source)
                        _coconut_match_check_0 = True  #161 (line in Coconut source)
            if _coconut_match_check_0:  #161 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #161 (line in Coconut source)
                res = _coconut_match_set_name_res  #161 (line in Coconut source)

                return (settings.gzipFiles != GzipIgnore() and (isinstance)(res.part, Nothing)  #162 (line in Coconut source)
                    and _os.path.isfile(res.path) and _os.path.getsize(  #163 (line in Coconut source)
                        res.path  #164 (line in Coconut source)
                    ) >= settings.gzipSizeThreshold)  #165 (line in Coconut source)

        if not _coconut_match_check_0:  #167 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #167 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("settings" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("res" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("settings")  #167 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("res")  #167 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_match_temp_3  #167 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, ResponseBuilder):  #167 (line in Coconut source)
                    _coconut_match_set_name_res = _coconut_match_temp_4  #167 (line in Coconut source)
                    if not _coconut_match_kwargs:  #167 (line in Coconut source)
                        _coconut_match_check_0 = True  #167 (line in Coconut source)
            if _coconut_match_check_0:  #167 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #167 (line in Coconut source)
                res = _coconut_match_set_name_res  #167 (line in Coconut source)

                return (len(toLazyByteString(res.builder)) >= settings.gzipSizeThreshold)  #168 (line in Coconut source)

        if not _coconut_match_check_0:  #170 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #170 (line in Coconut source)
            if _coconut_match_args_len == 2:  #170 (line in Coconut source)
                if not _coconut_match_kwargs:  #170 (line in Coconut source)
                    _coconut_match_check_0 = True  #170 (line in Coconut source)
            if _coconut_match_check_0:  #170 (line in Coconut source)

                return True  #170 (line in Coconut source)



        if _coconut_match_check_0 is False:  #158 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_worth_it', _coconut_match_args, _coconut_match_kwargs)  #158 (line in Coconut source)




def _headers(res: Response) -> ResponseHeaders:  #173 (line in Coconut source)
    # (an ETag is for these exact bytes)
    _coconut_where_unwanted_0 = (hContentLength, mk(b"ETag"))  #179 (line in Coconut source)


    return [  #174 (line in Coconut source)
        (hContentEncoding, b"gzip"),  #175 (line in Coconut source)
        *(header for header in responseHeaders(_vary(res)) if header[0] not in _coconut_where_unwanted_0)]  #176 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_headers)  #173 (line in Coconut source)


if TYPE_CHECKING:  #182 (line in Coconut source)
    @_coconut_tco  #182 (line in Coconut source)
    def _compressed(settings: GzipSettings, res: Response) -> Response:  #182 (line in Coconut source)
        """The response, compressed."""  #182 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, ResponseBuilder, 'ResponseBuilder', 3)  # type: _coconut_matched_fields  #185 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, ResponseFile, 'ResponseFile', 4)  # type: _coconut_matched_fields  #191 (line in Coconut source)
        if _coconut.isinstance(res, ResponseBuilder):  #185 (line in Coconut source)
            status = _coconut.data_fields_tuple(_coconut.fields_of(ResponseBuilder)(res))[0]  #185 (line in Coconut source)
            builder = _coconut.data_fields_tuple(_coconut.fields_of(ResponseBuilder)(res))[2]  #185 (line in Coconut source)
            _coconut_case_res_3 = res  #185 (line in Coconut source)
            return responseBuilder(  #186 (line in Coconut source)
                status,  #187 (line in Coconut source)
                _headers(_coconut_case_res_3),  #188 (line in Coconut source)
                byteString(_gzip.compress(toLazyByteString(builder), 6)))  #189 (line in Coconut source)
        if _coconut.isinstance(res, ResponseFile):  #191 (line in Coconut source)
            path = _coconut.data_fields_tuple(_coconut.fields_of(ResponseFile)(res))[2]  #191 (line in Coconut source)
            _coconut_case_res_4 = res  #191 (line in Coconut source)
            return _compressed_file(  #191 (line in Coconut source)
                settings.gzipFiles, path, _coconut_case_res_4)  #192 (line in Coconut source)
        return _compressed_stream(res)  #194 (line in Coconut source)


else:  #182 (line in Coconut source)
    @_coconut_tco  #182 (line in Coconut source)
    @_coconut_match_params('0 settings, res', {"settings": 'GzipSettings', "res": 'Response', "return": 'Response'})  #182 (line in Coconut source)
    def _compressed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #182 (line in Coconut source)
        """The response, compressed."""  #182 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #182 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #182 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #182 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #182 (line in Coconut source)
        if not _coconut_match_check_1:  #185 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #185 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("res" in _coconut_match_kwargs)):  #185 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("res")  #185 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, ResponseBuilder):  #185 (line in Coconut source)
                    _coconut_match_set_name_res = _coconut_match_temp_5  #185 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, ResponseBuilder, 'ResponseBuilder', 3)  # type: _coconut_matched_fields  #185 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #185 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_6[0]  #185 (line in Coconut source)
                        _coconut_match_set_name_builder = _coconut_match_temp_6[2]  #185 (line in Coconut source)
                        if not _coconut_match_kwargs:  #185 (line in Coconut source)
                            _coconut_match_check_1 = True  #185 (line in Coconut source)
            if _coconut_match_check_1:  #185 (line in Coconut source)
                res = _coconut_match_set_name_res  #185 (line in Coconut source)
                status = _coconut_match_set_name_status  #185 (line in Coconut source)
                builder = _coconut_match_set_name_builder  #185 (line in Coconut source)

                return _coconut_tail_call_of(responseBuilder)(  #186 (line in Coconut source)
                    status,  #187 (line in Coconut source)
                    _headers(res),  #188 (line in Coconut source)
                    byteString(_gzip.compress(toLazyByteString(builder), 6)))  #189 (line in Coconut source)

        if not _coconut_match_check_1:  #191 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #191 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("settings" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("res" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("settings")  #191 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("res")  #191 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, ResponseFile):  #191 (line in Coconut source)
                    _coconut_match_set_name_settings = _coconut_match_temp_7  #191 (line in Coconut source)
                    _coconut_match_set_name_res = _coconut_match_temp_8  #191 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, ResponseFile, 'ResponseFile', 4)  # type: _coconut_matched_fields  #191 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #191 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_9[2]  #191 (line in Coconut source)
                        if not _coconut_match_kwargs:  #191 (line in Coconut source)
                            _coconut_match_check_1 = True  #191 (line in Coconut source)
            if _coconut_match_check_1:  #191 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #191 (line in Coconut source)
                res = _coconut_match_set_name_res  #191 (line in Coconut source)
                path = _coconut_match_set_name_path  #191 (line in Coconut source)

                return _coconut_tail_call_of(_compressed_file)(  #191 (line in Coconut source)
                    settings.gzipFiles, path, res)  #192 (line in Coconut source)

        if not _coconut_match_check_1:  #194 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #194 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("res" in _coconut_match_kwargs)):  #194 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("res")  #194 (line in Coconut source)
                _coconut_match_set_name_res = _coconut_match_temp_10  #194 (line in Coconut source)
                if not _coconut_match_kwargs:  #194 (line in Coconut source)
                    _coconut_match_check_1 = True  #194 (line in Coconut source)
            if _coconut_match_check_1:  #194 (line in Coconut source)
                res = _coconut_match_set_name_res  #194 (line in Coconut source)

                return _coconut_tail_call_of(_compressed_stream)(res)  #194 (line in Coconut source)



        if _coconut_match_check_1 is False:  #182 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _compressed', _coconut_match_args, _coconut_match_kwargs)  #182 (line in Coconut source)




if TYPE_CHECKING:  #197 (line in Coconut source)
    @_coconut_tco  #197 (line in Coconut source)
    def _compressed_file(how: GzipFiles, path: str, res: Response) -> Response:  #197 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #197 (line in Coconut source)
            if _coconut.isinstance(how, GzipIgnore) or _coconut.isinstance(how, GzipCompress) or _coconut.isinstance(how, GzipCacheFolder) or _coconut.isinstance(how, GzipPreCompressed):  #197 (line in Coconut source)
                pass  #197 (line in Coconut source)
            else:  #197 (line in Coconut source)
                _coconut.match_must_be_total(how)  #197 (line in Coconut source)
        if _coconut.isinstance(how, GzipIgnore):  #199 (line in Coconut source)
            return res  #199 (line in Coconut source)
        if _coconut.isinstance(how, GzipCompress):  #200 (line in Coconut source)
            return _compressed_stream(res)  #200 (line in Coconut source)
        if _coconut.isinstance(how, GzipCacheFolder):  #201 (line in Coconut source)
            folder = how.folder  #201 (line in Coconut source)
            return _another_file(res, _cached(folder, path))  #201 (line in Coconut source)
        if _coconut.isinstance(how, GzipPreCompressed):  #202 (line in Coconut source)
            others = how.otherwise_  #202 (line in Coconut source)
            return (  #203 (line in Coconut source)
                _another_file(res, path + ".gz")  #204 (line in Coconut source)
                if _os.path.isfile(path + ".gz")  #205 (line in Coconut source)
                else _compressed_file(others, path, res))  #206 (line in Coconut source)


        raise _coconut.NotImplementedError  #197 (line in Coconut source)
else:  #197 (line in Coconut source)
    @_coconut_tco  #197 (line in Coconut source)
    @_coconut_match_params('1 how, path, res', {"how": 'GzipFiles', "path": 'str', "res": 'Response', "return": 'Response'})  #197 (line in Coconut source)
    def _compressed_file(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #197 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #197 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #197 (line in Coconut source)
        while True:  #197 (line in Coconut source)
            _coconut_match_check_2 = False  # type: _coconut.bool  #197 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #197 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #197 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #197 (line in Coconut source)
            if not _coconut_match_check_2:  #199 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #199 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("res" in _coconut_match_kwargs)):  #199 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #199 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("res")  #199 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, GzipIgnore):  #199 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is GzipIgnore and _coconut.len(_coconut_match_temp_11) == 0 else _coconut_match_data_fields(_coconut_match_temp_11, GzipIgnore, 'GzipIgnore', 0)  #199 (line in Coconut source)
                        _coconut_match_set_name_res = _coconut_match_temp_12  #199 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #199 (line in Coconut source)
                            if not _coconut_match_kwargs:  #199 (line in Coconut source)
                                _coconut_match_check_2 = True  #199 (line in Coconut source)
                if _coconut_match_check_2:  #199 (line in Coconut source)
                    res = _coconut_match_set_name_res  #199 (line in Coconut source)

                    return res  #199 (line in Coconut source)

            if not _coconut_match_check_2:  #200 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #200 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("res" in _coconut_match_kwargs)):  #200 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #200 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("res")  #200 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, GzipCompress):  #200 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is GzipCompress and _coconut.len(_coconut_match_temp_14) == 0 else _coconut_match_data_fields(_coconut_match_temp_14, GzipCompress, 'GzipCompress', 0)  #200 (line in Coconut source)
                        _coconut_match_set_name_res = _coconut_match_temp_15  #200 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #200 (line in Coconut source)
                            if not _coconut_match_kwargs:  #200 (line in Coconut source)
                                _coconut_match_check_2 = True  #200 (line in Coconut source)
                if _coconut_match_check_2:  #200 (line in Coconut source)
                    res = _coconut_match_set_name_res  #200 (line in Coconut source)

                    return _coconut_tail_call_of(_compressed_stream)(res)  #200 (line in Coconut source)

            if not _coconut_match_check_2:  #201 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #201 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("path" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("res" in _coconut_match_kwargs)):  #201 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #201 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("path")  #201 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("res")  #201 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, GzipCacheFolder):  #201 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is GzipCacheFolder and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, GzipCacheFolder, 'GzipCacheFolder', 1)  #201 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_18  #201 (line in Coconut source)
                        _coconut_match_set_name_res = _coconut_match_temp_19  #201 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #201 (line in Coconut source)
                            _coconut_match_set_name_folder = _coconut_match_temp_20[0]  #201 (line in Coconut source)
                            if not _coconut_match_kwargs:  #201 (line in Coconut source)
                                _coconut_match_check_2 = True  #201 (line in Coconut source)
                if _coconut_match_check_2:  #201 (line in Coconut source)
                    folder = _coconut_match_set_name_folder  #201 (line in Coconut source)
                    path = _coconut_match_set_name_path  #201 (line in Coconut source)
                    res = _coconut_match_set_name_res  #201 (line in Coconut source)

                    return _coconut_tail_call_of(_another_file)(res, _cached(folder, path))  #201 (line in Coconut source)

            if not _coconut_match_check_2:  #202 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #202 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("path" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("res" in _coconut_match_kwargs)):  #202 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #202 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("path")  #202 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("res")  #202 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, GzipPreCompressed):  #202 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is GzipPreCompressed and _coconut.len(_coconut_match_temp_21) == 1 else _coconut_match_data_fields(_coconut_match_temp_21, GzipPreCompressed, 'GzipPreCompressed', 1)  #202 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_22  #202 (line in Coconut source)
                        _coconut_match_set_name_res = _coconut_match_temp_23  #202 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #202 (line in Coconut source)
                            _coconut_match_set_name_others = _coconut_match_temp_24[0]  #202 (line in Coconut source)
                            if not _coconut_match_kwargs:  #202 (line in Coconut source)
                                _coconut_match_check_2 = True  #202 (line in Coconut source)
                if _coconut_match_check_2:  #202 (line in Coconut source)
                    others = _coconut_match_set_name_others  #202 (line in Coconut source)
                    path = _coconut_match_set_name_path  #202 (line in Coconut source)
                    res = _coconut_match_set_name_res  #202 (line in Coconut source)

                    if _os.path.isfile(path + ".gz"):  #205 (line in Coconut source)
                        return _coconut_tail_call_of(_another_file)(res, path + ".gz")  #204 (line in Coconut source)
                    try:  #206 (line in Coconut source)
                        _coconut_tre_check_0 = _compressed_file is _coconut_recursive_func_0  #206 (line in Coconut source)
                    except _coconut.NameError:  #206 (line in Coconut source)
                        _coconut_tre_check_0 = False  #206 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #206 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(others, path, res)  #203 (line in Coconut source)
                        continue  #203 (line in Coconut source)
                    else:  #206 (line in Coconut source)
                        return _coconut_tail_call_of(_compressed_file)(others, path, res)  #206 (line in Coconut source)




            if _coconut_match_check_2 is False:  #197 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _compressed_file', _coconut_match_args, _coconut_match_kwargs)  #197 (line in Coconut source)
            return None  #197 (line in Coconut source)

    _coconut_recursive_func_0 = _compressed_file  #197 (line in Coconut source)



@_coconut_tco  #210 (line in Coconut source)
def _another_file(res: Response, path: str) -> Response:  #210 (line in Coconut source)
    return _coconut_tail_call_of(responseFile)(  #210 (line in Coconut source)
        responseStatus(res), _headers(res), path)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_another_file)  #210 (line in Coconut source)


def _cached(folder: str, path: str) -> str:  #215 (line in Coconut source)
    """Where the compressed version of a file is, making it if it isn't there."""  #216 (line in Coconut source)
    stat = _os.stat(path)  #217 (line in Coconut source)
    key = _hashlib.sha256(  #218 (line in Coconut source)
        f"{_os.path.abspath(path)}\0{stat.st_mtime_ns}\0{stat.st_size}".encode()  #219 (line in Coconut source)
        ).hexdigest()  #220 (line in Coconut source)
    cached = _os.path.join(folder, key + ".gz")  #221 (line in Coconut source)
    if not _os.path.exists(cached):  #222 (line in Coconut source)
        _os.makedirs(folder, exist_ok=True)  #223 (line in Coconut source)
        unfinished = f"{cached}.{_os.getpid()}.{id(stat)}"  #224 (line in Coconut source)
        with open(path, "rb") as source, _gzip.open(unfinished, "wb") as target:  #225 (line in Coconut source)
            (  #226 (line in Coconut source)
                (consume)(  #229 (line in Coconut source)
                (map)(target.write,  #228 (line in Coconut source)
                iter(lambda: source.read(65536), b""))))  #227 (line in Coconut source)
        # (so that nobody sees half of it)
        _os.replace(unfinished, cached)  #232 (line in Coconut source)
    return cached  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cached)  #215 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def _compressed_stream(res: Response) -> Response:  #236 (line in Coconut source)
    status, _headers_of_res, with_body = responseToStream(res)  #237 (line in Coconut source)
    return _coconut_tail_call_of(responseStream)(  #238 (line in Coconut source)
        status,  #239 (line in Coconut source)
        _headers(res),  #240 (line in Coconut source)
        lambda write, flush: with_body(lambda body: _compress_body(body, write, flush)))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compressed_stream)  #236 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def _compress_body(  #245 (line in Coconut source)
    body: StreamingBody,  #246 (line in Coconut source)
    write: _coconut.typing.Callable[[T.Any], IO[Unit]],  #247 (line in Coconut source)
    flush: IO[Unit]  #248 (line in Coconut source)
    ) -> IO[T.Any]:  #249 (line in Coconut source)
    compressor = _zlib.compressobj(6, _zlib.DEFLATED, 31)  #250 (line in Coconut source)
    @_coconut_tco  #251 (line in Coconut source)
    def send(data: bytes) -> Unit:  #251 (line in Coconut source)
        if data:  #251 (line in Coconut source)
            return _coconut_tail_call_of(unIO)(write(data))  #251 (line in Coconut source)
        return ()  #251 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(send, None, lambda: {"bytes": lambda: bytes, "Unit": lambda: Unit})  #251 (line in Coconut source)


    @_coconut_tco  #253 (line in Coconut source)
    def write_compressed(data: T.Any) -> IO[Unit]:  #253 (line in Coconut source)
        return _coconut_tail_call_of(IO)(  #254 (line in Coconut source)
            lambda: send(  #255 (line in Coconut source)
                compressor.compress(  #256 (line in Coconut source)
                    data if (isinstance)(data, bytes) else toLazyByteString(data))))  #257 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(write_compressed, None, lambda: {"T": lambda: T, "IO": lambda: IO, "Unit": lambda: Unit})  #253 (line in Coconut source)


    flush_compressed = (bind)(IO(lambda: send(compressor.flush(_zlib.Z_SYNC_FLUSH))),  #262 (line in Coconut source)
        (lambda _: flush))  #263 (line in Coconut source)
    return _coconut_tail_call_of((bind))(body(write_compressed, flush_compressed),  #265 (line in Coconut source)
        (lambda _: IO(lambda: send(compressor.flush()))))  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compress_body)  #245 (line in Coconut source)


__all__ = [  #270 (line in Coconut source)
    "GzipFiles",  #271 (line in Coconut source)
    "defaultCheckMime",  #272 (line in Coconut source)
    "GzipSettings",  #273 (line in Coconut source)
    "defaultGzipSettings",  #274 (line in Coconut source)
    "gzip",  #275 (line in Coconut source)
    "GzipIgnore",  #276 (line in Coconut source)
    "GzipCompress",  #277 (line in Coconut source)
    "GzipCacheFolder",  #278 (line in Coconut source)
    "GzipPreCompressed"]  #279 (line in Coconut source)
