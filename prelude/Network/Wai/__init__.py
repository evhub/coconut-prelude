#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcf461ef8

# Compiled with Coconut version 3.4.0-post_dev20
# This file was compiled from ../../../prelude-source/Network/Wai/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wai (the wai package): what a web application is, whatever server it
runs on and whatever framework it's written with: a function that takes a
Request and a way to respond, which it calls once.

    def app(req, respond) =
        match req.pathInfo:
            case [] = respond(responseLBS(status200, [("Content-Type", "text/plain")], b"Hello!"))
            case _ = respond(responseLBS(status404, [], b"What?"))

    run(8080, app) |> unIO      # from Network.Wai.Handler.Warp

Calling respond, rather than returning a Response, is what lets an application
free what the response uses once it's been sent: with bracket(...) around it.

A Middleware is a function from an application to one that does something
more, such as gzip$(defaultGzipSettings) or logStdout, from the modules of
Network.Wai.Middleware. Web.Scotty makes applications out of routes.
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



if TYPE_CHECKING:  #21 (line in Coconut source)
    import typing as T  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    try:  #21 (line in Coconut source)
        T = _coconut.typing  #21 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #21 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #21 (line in Coconut source)

from prelude.base.io import IO  #23 (line in Coconut source)
from prelude.base.io import unIO  #23 (line in Coconut source)
from prelude.base.show import show  #24 (line in Coconut source)
from prelude.base.types import Just  #25 (line in Coconut source)
from prelude.base.types import Maybe  #25 (line in Coconut source)
from prelude.base.types import Nothing  #25 (line in Coconut source)
from prelude.base.types import Unit  #25 (line in Coconut source)
from prelude.base.types import nothing  #25 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder  #26 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #26 (line in Coconut source)
from prelude.Data.List import lookup  #27 (line in Coconut source)
from prelude.Data.Vault.Lazy import Vault  #28 (line in Coconut source)
from prelude.Data.Vault.Lazy import empty as _no_vault  #28 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import RequestHeaders  #29 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import ResponseHeaders  #29 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _to_header  #29 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hHost  #29 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hRange  #29 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hReferer  #29 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hUserAgent  #29 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import Status  #38 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import Query  #39 (line in Coconut source)
from prelude.Network.HTTP.Types.Version import HttpVersion  #40 (line in Coconut source)
from prelude.Network.HTTP.Types.Version import http10  #40 (line in Coconut source)


# Requests:


class _coconut_union_RequestBodyLength(_coconut.union_base):  #46 (line in Coconut source)
    """
    data RequestBodyLength = ChunkedBody | KnownLength Word64
    """  #49 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    if TYPE_CHECKING:  #46 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ChunkedBody], _coconut.typing.Type[KnownLength]], ...]]'  #46 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RequestBodyLength]]'  #46 (line in Coconut source)
    else:  #46 (line in Coconut source)
        _coconut_union_variants = ('ChunkedBody', 'KnownLength')  #46 (line in Coconut source)
_coconut.class_named(_coconut_py_str('RequestBodyLength'))(_coconut_union_RequestBodyLength)  #46 (line in Coconut source)
class ChunkedBody(_coconut_union_RequestBodyLength, _coconut.collections.namedtuple("ChunkedBody", ()), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ()  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)

class KnownLength(_coconut_union_RequestBodyLength, _coconut.typing.NamedTuple("KnownLength", [("size", 'int')]), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('size',)  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        size: int  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #51 (line in Coconut source)


if TYPE_CHECKING:  #46 (line in Coconut source)
    RequestBodyLength = ChunkedBody | KnownLength  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    _coconut_union_RequestBodyLength.__union_variants__ = (ChunkedBody, KnownLength)  #46 (line in Coconut source)
    _coconut_union_RequestBodyLength.__union__ = _coconut_union_RequestBodyLength  #46 (line in Coconut source)
    RequestBodyLength = _coconut_union_RequestBodyLength  #46 (line in Coconut source)

class SockAddr(_coconut.typing.NamedTuple("SockAddr", [("host", 'str'), ("port", 'int')])):  #54 (line in Coconut source)
    """
    data SockAddr
    -- the address of whoever is on the other end of a connection
    """  #58 (line in Coconut source)

    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('host', 'port')  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        host: str  #54 (line in Coconut source)
        port: int  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (host, port,) = _coconut.data_field_getters(2)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

    def __show__(self) -> str:  #60 (line in Coconut source)
        return "[{_coconut_format_0}]:{_coconut_format_1}".format(_coconut_format_0=(self.host), _coconut_format_1=(self.port)) if ":" in self.host else "{_coconut_format_0}:{_coconut_format_1}".format(_coconut_format_0=(self.host), _coconut_format_1=(self.port))  #60 (line in Coconut source)


    @_coconut_tco  #62 (line in Coconut source)
    def __str__(self) -> str:  #62 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #62 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('host', 'port'))  #62 (line in Coconut source)

class Request(_coconut.typing.NamedTuple("Request", [("requestMethod", 'bytes'), ("httpVersion", 'HttpVersion'), ("rawPathInfo", 'bytes'), ("rawQueryString", 'bytes'), ("requestHeaders", 'RequestHeaders'), ("isSecure", 'bool'), ("remoteHost", 'SockAddr'), ("pathInfo", '_coconut.typing.Sequence[str]'), ("queryString", 'Query'), ("requestBody", 'IO[bytes]'), ("vault", 'Vault'), ("requestBodyLength", 'RequestBodyLength')])):  #65 (line in Coconut source)
    """
    data Request = Request {requestMethod :: Method, rawPathInfo :: ByteString, pathInfo :: [Text], queryString :: Query, ...}
    -- pathInfo is the path's segments, decoded. requestBody gives the next
    --  piece of the body, or b"" at the end. The vault is for middleware to
    --  put things in for the application.
    """  #84 (line in Coconut source)

    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('requestMethod', 'httpVersion', 'rawPathInfo', 'rawQueryString', 'requestHeaders', 'isSecure', 'remoteHost', 'pathInfo', 'queryString', 'requestBody', 'vault', 'requestBodyLength')  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        requestMethod: bytes  #65 (line in Coconut source)
        httpVersion: HttpVersion  #65 (line in Coconut source)
        rawPathInfo: bytes  #65 (line in Coconut source)
        rawQueryString: bytes  #65 (line in Coconut source)
        requestHeaders: RequestHeaders  #65 (line in Coconut source)
        isSecure: bool  #65 (line in Coconut source)
        remoteHost: SockAddr  #65 (line in Coconut source)
        pathInfo: _coconut.typing.Sequence[str]  #65 (line in Coconut source)
        queryString: Query  #65 (line in Coconut source)
        requestBody: IO[bytes]  #65 (line in Coconut source)
        vault: Vault  #65 (line in Coconut source)
        requestBodyLength: RequestBodyLength  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (requestMethod, httpVersion, rawPathInfo, rawQueryString, requestHeaders, isSecure, remoteHost, pathInfo, queryString, requestBody, vault, requestBodyLength,) = _coconut.data_field_getters(12)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    def __new__(cls,  #65 (line in Coconut source)
        requestMethod: bytes=b"GET",  #66 (line in Coconut source)
        httpVersion: HttpVersion=http10,  #67 (line in Coconut source)
        rawPathInfo: bytes=b"",  #68 (line in Coconut source)
        rawQueryString: bytes=b"",  #69 (line in Coconut source)
        requestHeaders: RequestHeaders=[],  #70 (line in Coconut source)
        isSecure: bool=False,  #71 (line in Coconut source)
        remoteHost: SockAddr=SockAddr("0.0.0.0", 0),  #72 (line in Coconut source)
        pathInfo: _coconut.typing.Sequence[str]=[],  #73 (line in Coconut source)
        queryString: Query=[],  #74 (line in Coconut source)
        requestBody: IO[bytes]=IO.__pure__(b""),  #75 (line in Coconut source)
        vault: Vault=_no_vault,  #76 (line in Coconut source)
        requestBodyLength: RequestBodyLength=KnownLength(0)):  #77 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (requestMethod, httpVersion, rawPathInfo, rawQueryString, requestHeaders, isSecure, remoteHost, pathInfo, queryString, requestBody, vault, requestBodyLength))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11]}  #65 (line in Coconut source)
        _field_defaults = {"requestMethod": __new__.__defaults__[0], "httpVersion": __new__.__defaults__[1], "rawPathInfo": __new__.__defaults__[2], "rawQueryString": __new__.__defaults__[3], "requestHeaders": __new__.__defaults__[4], "isSecure": __new__.__defaults__[5], "remoteHost": __new__.__defaults__[6], "pathInfo": __new__.__defaults__[7], "queryString": __new__.__defaults__[8], "requestBody": __new__.__defaults__[9], "vault": __new__.__defaults__[10], "requestBodyLength": __new__.__defaults__[11]}  #65 (line in Coconut source)

    @_coconut_tco  #86 (line in Coconut source)
    def _header(self, name: T.Any) -> Maybe[bytes]:  #86 (line in Coconut source)
        return _coconut_tail_call_of(lookup)(name, self.requestHeaders)  #86 (line in Coconut source)


    @property  #88 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    def requestHeaderHost(self) -> Maybe[bytes]:  #89 (line in Coconut source)
        return _coconut_tail_call_of(self._header)(hHost)  #89 (line in Coconut source)


    @property  #91 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    def requestHeaderRange(self) -> Maybe[bytes]:  #92 (line in Coconut source)
        return _coconut_tail_call_of(self._header)(hRange)  #92 (line in Coconut source)


    @property  #94 (line in Coconut source)
    @_coconut_tco  #95 (line in Coconut source)
    def requestHeaderReferer(self) -> Maybe[bytes]:  #95 (line in Coconut source)
        return _coconut_tail_call_of(self._header)(hReferer)  #95 (line in Coconut source)


    @property  #97 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    def requestHeaderUserAgent(self) -> Maybe[bytes]:  #98 (line in Coconut source)
        return _coconut_tail_call_of(self._header)(hUserAgent)  #98 (line in Coconut source)


    def __show__(self) -> str:  #100 (line in Coconut source)
        _coconut_where_hidden_0 = {"requestBody": "<IO ByteString>", "vault": "<Vault>"}  #102 (line in Coconut source)
        _coconut_where_shown_0 = [(name, _coconut_where_hidden_0[name] if name in _coconut_where_hidden_0 else show(x)) for name, x in zip(self._fields, self)]  #103 (line in Coconut source)

        return "Request {" + ", ".join(("{_coconut_format_0} = {_coconut_format_1}".format(_coconut_format_0=(name), _coconut_format_1=(text)) for name, text in _coconut_where_shown_0)) + "}"  #101 (line in Coconut source)


    @_coconut_tco  #105 (line in Coconut source)
    def __repr__(self) -> str:  #105 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #105 (line in Coconut source)


#: defaultRequest :: Request
#: -- for tests

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('requestMethod', 'httpVersion', 'rawPathInfo', 'rawQueryString', 'requestHeaders', 'isSecure', 'remoteHost', 'pathInfo', 'queryString', 'requestBody', 'vault', 'requestBodyLength'))  #105 (line in Coconut source)

defaultRequest: Request = Request()  #110 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #110 (line in Coconut source)


def getRequestBodyChunk(req: Request) -> IO[bytes]:  #113 (line in Coconut source)
    """
    getRequestBodyChunk :: Request -> IO ByteString
    -- the next piece of the body, or b"" at the end
    """  #117 (line in Coconut source)
    return req.requestBody  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRequestBodyChunk)  #113 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def setRequestBodyChunks(chunks: IO[bytes], req: Request) -> Request:  #121 (line in Coconut source)
    """
    setRequestBodyChunks :: IO ByteString -> Request -> Request
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(requestBody=chunks)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestBodyChunks)  #121 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def consumeRequestBodyStrict(req: Request) -> IO[bytes]:  #128 (line in Coconut source)
    """
    consumeRequestBodyStrict :: Request -> IO ByteString
    -- all of the body. Nothing can read it again afterward (unless
    --  setRequestBodyChunks puts it back), and it might be too big for
    --  memory: see Network.Wai.Middleware.RequestSizeLimit.
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (b"".join)(iter(lambda: unIO(req.requestBody), b"")))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(consumeRequestBodyStrict)  #128 (line in Coconut source)


strictRequestBody = consumeRequestBodyStrict  #138 (line in Coconut source)
consumeRequestBodyLazy = consumeRequestBodyStrict  #139 (line in Coconut source)
lazyRequestBody = consumeRequestBodyStrict  #140 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def mapRequestHeaders(func: _coconut.typing.Callable[[RequestHeaders], RequestHeaders], req: Request) -> Request:  #143 (line in Coconut source)
    """
    mapRequestHeaders :: (RequestHeaders -> RequestHeaders) -> Request -> Request
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(requestHeaders=func(req.requestHeaders))  #147 (line in Coconut source)


# Responses:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapRequestHeaders)  #143 (line in Coconut source)


class FilePart(_coconut.typing.NamedTuple("FilePart", [("filePartOffset", 'int'), ("filePartByteCount", 'int'), ("filePartFileSize", 'int')])):  #153 (line in Coconut source)
    """
    data FilePart = FilePart {filePartOffset :: Integer, filePartByteCount :: Integer, filePartFileSize :: Integer}
    """  #156 (line in Coconut source)
    __slots__ = ()  #153 (line in Coconut source)
    _coconut_is_data = True  #153 (line in Coconut source)
    __match_args__ = ('filePartOffset', 'filePartByteCount', 'filePartFileSize')  #153 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #153 (line in Coconut source)
    def __eq__(self, other):  #153 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #153 (line in Coconut source)
    def __hash__(self):  #153 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #153 (line in Coconut source)
    if not TYPE_CHECKING:  #153 (line in Coconut source)
        filePartOffset: int  #153 (line in Coconut source)
        filePartByteCount: int  #153 (line in Coconut source)
        filePartFileSize: int  #153 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #153 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #153 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #153 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #153 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #153 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (filePartOffset, filePartByteCount, filePartFileSize,) = _coconut.data_field_getters(3)  #153 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #153 (line in Coconut source)
    __record_syntax__ = True  #157 (line in Coconut source)


#: type StreamingBody = (Builder -> IO ()) -> IO () -> IO ()
#: -- given a way to send something (a Builder, or here bytes), and one to
#: --  flush what's been sent
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('filePartOffset', 'filePartByteCount', 'filePartFileSize'))  #157 (line in Coconut source)

if TYPE_CHECKING:  #163 (line in Coconut source)
    StreamingBody: _coconut.typing.TypeAlias = '_coconut.typing.Callable[[_coconut.typing.Callable[[_coconut.typing.Union[Builder, bytes]], IO[Unit]], IO[Unit]], IO[T.Any]]'  #163 (line in Coconut source)
else:  #163 (line in Coconut source)
    StreamingBody = _coconut_type_alias('StreamingBody', '_coconut.typing.Callable[[_coconut.typing.Callable[[_coconut.typing.Union[Builder, bytes]], IO[Unit]], IO[Unit]], IO[T.Any]]', _coconut.globals())  #163 (line in Coconut source)



class _coconut_union_Response(_coconut.union_base):  #166 (line in Coconut source)
    """
    data Response
        = ResponseFile Status ResponseHeaders FilePath (Maybe FilePart)
        | ResponseBuilder Status ResponseHeaders Builder
        | ResponseStream Status ResponseHeaders StreamingBody
        | ResponseRaw (IO ByteString -> (ByteString -> IO ()) -> IO ()) Response
    -- see responseFile, responseBuilder, responseLBS, responseStream, and
    --  responseRaw
    """  #175 (line in Coconut source)
    __slots__ = ()  #166 (line in Coconut source)
    if TYPE_CHECKING:  #166 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ResponseFile], _coconut.typing.Type[ResponseBuilder], _coconut.typing.Type[ResponseStream], _coconut.typing.Type[ResponseRaw]], ...]]'  #166 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Response]]'  #166 (line in Coconut source)
    else:  #166 (line in Coconut source)
        _coconut_union_variants = ('ResponseFile', 'ResponseBuilder', 'ResponseStream', 'ResponseRaw')  #166 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Response'))(_coconut_union_Response)  #166 (line in Coconut source)
class ResponseFile(_coconut_union_Response, _coconut.typing.NamedTuple("ResponseFile", [("status", 'Status'), ("headers", 'ResponseHeaders'), ("path", 'str'), ("part", 'Maybe[FilePart]')]), _coconut.union_variant):  #176 (line in Coconut source)
    __slots__ = ()  #176 (line in Coconut source)
    _coconut_is_data = True  #176 (line in Coconut source)
    __match_args__ = ('status', 'headers', 'path', 'part')  #176 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #176 (line in Coconut source)
    def __eq__(self, other):  #176 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #176 (line in Coconut source)
    def __hash__(self):  #176 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #176 (line in Coconut source)
    if not TYPE_CHECKING:  #176 (line in Coconut source)
        status: Status  #176 (line in Coconut source)
        headers: ResponseHeaders  #176 (line in Coconut source)
        path: str  #176 (line in Coconut source)
        part: Maybe[FilePart]  #176 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #176 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #176 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #176 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #176 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #176 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (status, headers, path, part,) = _coconut.data_field_getters(4)  #176 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #176 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('status', 'headers', 'path', 'part'))  #176 (line in Coconut source)
class ResponseBuilder(_coconut_union_Response, _coconut.typing.NamedTuple("ResponseBuilder", [("status", 'Status'), ("headers", 'ResponseHeaders'), ("builder", 'Builder')]), _coconut.union_variant):  #177 (line in Coconut source)
    __slots__ = ()  #177 (line in Coconut source)
    _coconut_is_data = True  #177 (line in Coconut source)
    __match_args__ = ('status', 'headers', 'builder')  #177 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #177 (line in Coconut source)
    def __eq__(self, other):  #177 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #177 (line in Coconut source)
    def __hash__(self):  #177 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #177 (line in Coconut source)
    if not TYPE_CHECKING:  #177 (line in Coconut source)
        status: Status  #177 (line in Coconut source)
        headers: ResponseHeaders  #177 (line in Coconut source)
        builder: Builder  #177 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #177 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #177 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #177 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #177 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #177 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (status, headers, builder,) = _coconut.data_field_getters(3)  #177 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #177 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('status', 'headers', 'builder'))  #177 (line in Coconut source)
class ResponseStream(_coconut_union_Response, _coconut.typing.NamedTuple("ResponseStream", [("status", 'Status'), ("headers", 'ResponseHeaders'), ("body", 'StreamingBody')]), _coconut.union_variant):  #178 (line in Coconut source)
    __slots__ = ()  #178 (line in Coconut source)
    _coconut_is_data = True  #178 (line in Coconut source)
    __match_args__ = ('status', 'headers', 'body')  #178 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #178 (line in Coconut source)
    def __eq__(self, other):  #178 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #178 (line in Coconut source)
    def __hash__(self):  #178 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #178 (line in Coconut source)
    if not TYPE_CHECKING:  #178 (line in Coconut source)
        status: Status  #178 (line in Coconut source)
        headers: ResponseHeaders  #178 (line in Coconut source)
        body: StreamingBody  #178 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #178 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #178 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #178 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #178 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #178 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (status, headers, body,) = _coconut.data_field_getters(3)  #178 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #178 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('status', 'headers', 'body'))  #178 (line in Coconut source)
class ResponseRaw(_coconut_union_Response, _coconut.typing.NamedTuple("ResponseRaw", [("raw", '_coconut.typing.Callable[[IO[bytes], _coconut.typing.Callable[[bytes], IO[Unit]]], IO[T.Any]]'), ("fallback", 'Response')]), _coconut.union_variant):  #179 (line in Coconut source)
    __slots__ = ()  #179 (line in Coconut source)
    _coconut_is_data = True  #179 (line in Coconut source)
    __match_args__ = ('raw', 'fallback')  #179 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #179 (line in Coconut source)
    def __eq__(self, other):  #179 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #179 (line in Coconut source)
    def __hash__(self):  #179 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #179 (line in Coconut source)
    if not TYPE_CHECKING:  #179 (line in Coconut source)
        raw: _coconut.typing.Callable[[IO[bytes], _coconut.typing.Callable[[bytes], IO[Unit]]], IO[T.Any]]  #179 (line in Coconut source)
        fallback: Response  #179 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #179 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #179 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #179 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #179 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #179 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (raw, fallback,) = _coconut.data_field_getters(2)  #179 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #179 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('raw', 'fallback'))  #179 (line in Coconut source)


if TYPE_CHECKING:  #166 (line in Coconut source)
    Response = ResponseFile | ResponseBuilder | ResponseStream | ResponseRaw  #166 (line in Coconut source)
else:  #166 (line in Coconut source)
    _coconut_union_Response.__union_variants__ = (ResponseFile, ResponseBuilder, ResponseStream, ResponseRaw)  #166 (line in Coconut source)
    _coconut_union_Response.__union__ = _coconut_union_Response  #166 (line in Coconut source)
    Response = _coconut_union_Response  #166 (line in Coconut source)

class ResponseReceived(_coconut.collections.namedtuple("ResponseReceived", ())):  #182 (line in Coconut source)
    """
    data ResponseReceived
    -- what respond gives, so that an application has to call it
    """  #186 (line in Coconut source)


#: type Application = Request -> (Response -> IO ResponseReceived) -> IO ResponseReceived
    __slots__ = ()  #182 (line in Coconut source)
    _coconut_is_data = True  #182 (line in Coconut source)
    __match_args__ = ()  #182 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #182 (line in Coconut source)
    def __eq__(self, other):  #182 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #182 (line in Coconut source)
    def __hash__(self):  #182 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #182 (line in Coconut source)
    if not TYPE_CHECKING:  #182 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #182 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #182 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #182 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #182 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #182 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #182 (line in Coconut source)

if TYPE_CHECKING:  #190 (line in Coconut source)
    Application: _coconut.typing.TypeAlias = '_coconut.typing.Callable[[Request, _coconut.typing.Callable[[Response], IO[ResponseReceived]]], IO[ResponseReceived]]'  #190 (line in Coconut source)
else:  #190 (line in Coconut source)
    Application = _coconut_type_alias('Application', '_coconut.typing.Callable[[Request, _coconut.typing.Callable[[Response], IO[ResponseReceived]]], IO[ResponseReceived]]', _coconut.globals())  #190 (line in Coconut source)

#: type Middleware = Application -> Application
if TYPE_CHECKING:  #192 (line in Coconut source)
    Middleware: _coconut.typing.TypeAlias = '_coconut.typing.Callable[[Application], Application]'  #192 (line in Coconut source)
else:  #192 (line in Coconut source)
    Middleware = _coconut_type_alias('Middleware', '_coconut.typing.Callable[[Application], Application]', _coconut.globals())  #192 (line in Coconut source)



def _headers(headers: _coconut.typing.Iterable[T.Any]) -> ResponseHeaders:  #195 (line in Coconut source)
    return ((list)(  #198 (line in Coconut source)
        (map)(_to_header, headers)))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_headers)  #195 (line in Coconut source)


def responseFile(status: Status, headers: _coconut.typing.Iterable[T.Any], path: str, part: Maybe[FilePart]=nothing) -> Response:  #202 (line in Coconut source)
    """
    responseFile :: Status -> ResponseHeaders -> FilePath -> Maybe FilePart -> Response
    -- a file, or part of one. If it's all of it, Warp also deals with
    --  requests for a range, or for the file if it's changed since some time.
    """  #207 (line in Coconut source)
    return ResponseFile(status, _headers(headers), path, part)  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseFile)  #202 (line in Coconut source)


def responseBuilder(status: Status, headers: _coconut.typing.Iterable[T.Any], builder: Builder) -> Response:  #211 (line in Coconut source)
    """
    responseBuilder :: Status -> ResponseHeaders -> Builder -> Response
    """  #214 (line in Coconut source)
    return ResponseBuilder(status, _headers(headers), builder)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseBuilder)  #211 (line in Coconut source)


def responseLBS(status: Status, headers: _coconut.typing.Iterable[T.Any], body: bytes) -> Response:  #218 (line in Coconut source)
    """
    responseLBS :: Status -> ResponseHeaders -> ByteString -> Response
    -- the names of the headers can be strs, as with OverloadedStrings
    """  #222 (line in Coconut source)
    return ResponseBuilder(status, _headers(headers), byteString(body))  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseLBS)  #218 (line in Coconut source)


def responseStream(status: Status, headers: _coconut.typing.Iterable[T.Any], body: StreamingBody) -> Response:  #226 (line in Coconut source)
    """
    responseStream :: Status -> ResponseHeaders -> StreamingBody -> Response
    -- sent as it's made, such as
    --  responseStream(status200, [], (write, flush) => mapM_(n => write(b"%d\\n" % n), range(10**6)))
    """  #231 (line in Coconut source)
    return ResponseStream(status, _headers(headers), body)  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseStream)  #226 (line in Coconut source)


def responseRaw(raw: _coconut.typing.Callable[[IO[bytes], _coconut.typing.Callable[[bytes], IO[Unit]]], IO[T.Any]], fallback: Response) -> Response:  #235 (line in Coconut source)
    """
    responseRaw :: (IO ByteString -> (ByteString -> IO ()) -> IO ()) -> Response -> Response
    -- takes over the connection, given ways to receive and send bytes. A
    --  server that can't do that uses the other response.
    """  #240 (line in Coconut source)
    return ResponseRaw(raw, fallback)  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseRaw)  #235 (line in Coconut source)


if TYPE_CHECKING:  #244 (line in Coconut source)
    @_coconut_tco  #244 (line in Coconut source)
    def responseStatus(res: Response) -> Status:  #244 (line in Coconut source)
        """
    responseStatus :: Response -> Status
    """  #244 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #244 (line in Coconut source)
else:  #244 (line in Coconut source)
    @_coconut_tco  #244 (line in Coconut source)
    @_coconut_match_params('0 res', {"res": 'Response', "return": 'Status'})  #247 (line in Coconut source)
    def responseStatus(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #244 (line in Coconut source)
        """
    responseStatus :: Response -> Status
    """  #244 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #244 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #244 (line in Coconut source)
        while True:  #244 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #244 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #244 (line in Coconut source)

            if TYPE_CHECKING:  #244 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #244 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #244 (line in Coconut source)
            if not _coconut_match_check_0:  #249 (line in Coconut source)
                if TYPE_CHECKING:  #249 (line in Coconut source)
                    _coconut_match_set_name_fallback = _coconut_sentinel  #249 (line in Coconut source)
                    fallback = _coconut_sentinel  #249 (line in Coconut source)
                if _coconut_match_args_len == 1:  #249 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #249 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, ResponseRaw):  #249 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is ResponseRaw and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, ResponseRaw, 'ResponseRaw', 2)  #249 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #249 (line in Coconut source)
                            _coconut_match_set_name_fallback = _coconut_match_temp_1[1]  #249 (line in Coconut source)
                            if not _coconut_match_kwargs:  #249 (line in Coconut source)
                                _coconut_match_check_0 = True  #249 (line in Coconut source)
                if _coconut_match_check_0:  #249 (line in Coconut source)
                    fallback = _coconut_match_set_name_fallback  #249 (line in Coconut source)

                    try:  #249 (line in Coconut source)
                        _coconut_tre_check_0 = responseStatus is _coconut_recursive_func_0  #249 (line in Coconut source)
                    except _coconut.NameError:  #249 (line in Coconut source)
                        _coconut_tre_check_0 = False  #249 (line in Coconut source)
                    if _coconut_tre_check_0:  #249 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(fallback)  #249 (line in Coconut source)
                        continue  #249 (line in Coconut source)
                    else:  #249 (line in Coconut source)
                        return _coconut_tail_call_of(responseStatus)(fallback)  #249 (line in Coconut source)


            if not _coconut_match_check_0:  #250 (line in Coconut source)
                if TYPE_CHECKING:  #250 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #250 (line in Coconut source)
                    _coconut_match_set_name_res = _coconut_sentinel  #250 (line in Coconut source)
                    res = _coconut_sentinel  #250 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("res" in _coconut_match_kwargs)):  #250 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("res")  #250 (line in Coconut source)
                    _coconut_match_set_name_res = _coconut_match_temp_2  #250 (line in Coconut source)
                    if not _coconut_match_kwargs:  #250 (line in Coconut source)
                        _coconut_match_check_0 = True  #250 (line in Coconut source)
                if _coconut_match_check_0:  #250 (line in Coconut source)
                    res = _coconut_match_set_name_res  #250 (line in Coconut source)

                    return T.cast(T.Any, res).status  #250 (line in Coconut source)



            if _coconut_match_check_0 is False:  #244 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def responseStatus:', _coconut_match_args)  #244 (line in Coconut source)
            return None  #244 (line in Coconut source)

    _coconut_recursive_func_0 = responseStatus  #244 (line in Coconut source)



if TYPE_CHECKING:  #253 (line in Coconut source)
    @_coconut_tco  #253 (line in Coconut source)
    def responseHeaders(res: Response) -> ResponseHeaders:  #253 (line in Coconut source)
        """
    responseHeaders :: Response -> ResponseHeaders
    """  #253 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #253 (line in Coconut source)
else:  #253 (line in Coconut source)
    @_coconut_tco  #253 (line in Coconut source)
    @_coconut_match_params('0 res', {"res": 'Response', "return": 'ResponseHeaders'})  #256 (line in Coconut source)
    def responseHeaders(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #253 (line in Coconut source)
        """
    responseHeaders :: Response -> ResponseHeaders
    """  #253 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #253 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #253 (line in Coconut source)
        while True:  #253 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #253 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #253 (line in Coconut source)

            if TYPE_CHECKING:  #253 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #253 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #253 (line in Coconut source)
            if not _coconut_match_check_1:  #258 (line in Coconut source)
                if TYPE_CHECKING:  #258 (line in Coconut source)
                    _coconut_match_set_name_fallback = _coconut_sentinel  #258 (line in Coconut source)
                    fallback = _coconut_sentinel  #258 (line in Coconut source)
                if _coconut_match_args_len == 1:  #258 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #258 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, ResponseRaw):  #258 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is ResponseRaw and _coconut.len(_coconut_match_temp_3) == 2 else _coconut_match_data_fields(_coconut_match_temp_3, ResponseRaw, 'ResponseRaw', 2)  #258 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #258 (line in Coconut source)
                            _coconut_match_set_name_fallback = _coconut_match_temp_4[1]  #258 (line in Coconut source)
                            if not _coconut_match_kwargs:  #258 (line in Coconut source)
                                _coconut_match_check_1 = True  #258 (line in Coconut source)
                if _coconut_match_check_1:  #258 (line in Coconut source)
                    fallback = _coconut_match_set_name_fallback  #258 (line in Coconut source)

                    try:  #258 (line in Coconut source)
                        _coconut_tre_check_0 = responseHeaders is _coconut_recursive_func_1  #258 (line in Coconut source)
                    except _coconut.NameError:  #258 (line in Coconut source)
                        _coconut_tre_check_0 = False  #258 (line in Coconut source)
                    if _coconut_tre_check_0:  #258 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(fallback)  #258 (line in Coconut source)
                        continue  #258 (line in Coconut source)
                    else:  #258 (line in Coconut source)
                        return _coconut_tail_call_of(responseHeaders)(fallback)  #258 (line in Coconut source)


            if not _coconut_match_check_1:  #259 (line in Coconut source)
                if TYPE_CHECKING:  #259 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #259 (line in Coconut source)
                    _coconut_match_set_name_res = _coconut_sentinel  #259 (line in Coconut source)
                    res = _coconut_sentinel  #259 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("res" in _coconut_match_kwargs)):  #259 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("res")  #259 (line in Coconut source)
                    _coconut_match_set_name_res = _coconut_match_temp_5  #259 (line in Coconut source)
                    if not _coconut_match_kwargs:  #259 (line in Coconut source)
                        _coconut_match_check_1 = True  #259 (line in Coconut source)
                if _coconut_match_check_1:  #259 (line in Coconut source)
                    res = _coconut_match_set_name_res  #259 (line in Coconut source)

                    return T.cast(T.Any, res).headers  #259 (line in Coconut source)



            if _coconut_match_check_1 is False:  #253 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def responseHeaders:', _coconut_match_args)  #253 (line in Coconut source)
            return None  #253 (line in Coconut source)

    _coconut_recursive_func_1 = responseHeaders  #253 (line in Coconut source)



if TYPE_CHECKING:  #262 (line in Coconut source)
    @_coconut_tco  #262 (line in Coconut source)
    def mapResponseHeaders(func: _coconut.typing.Callable[[ResponseHeaders], ResponseHeaders], res: Response) -> Response:  #262 (line in Coconut source)
        """
    mapResponseHeaders :: (ResponseHeaders -> ResponseHeaders) -> Response -> Response
    """  #262 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #262 (line in Coconut source)
else:  #262 (line in Coconut source)
    @_coconut_tco  #262 (line in Coconut source)
    @_coconut_match_params('0 func, res', {"func": '_coconut.typing.Callable[[ResponseHeaders], ResponseHeaders]', "res": 'Response', "return": 'Response'})  #265 (line in Coconut source)
    def mapResponseHeaders(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #262 (line in Coconut source)
        """
    mapResponseHeaders :: (ResponseHeaders -> ResponseHeaders) -> Response -> Response
    """  #262 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #262 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #262 (line in Coconut source)

        if TYPE_CHECKING:  #262 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #262 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #262 (line in Coconut source)
        if not _coconut_match_check_2:  #267 (line in Coconut source)
            if TYPE_CHECKING:  #267 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #267 (line in Coconut source)
                _coconut_match_set_name_raw = _coconut_sentinel  #267 (line in Coconut source)
                _coconut_match_set_name_fallback = _coconut_sentinel  #267 (line in Coconut source)
                func = _coconut_sentinel  #267 (line in Coconut source)
                raw = _coconut_sentinel  #267 (line in Coconut source)
                fallback = _coconut_sentinel  #267 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #267 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #267 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #267 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, ResponseRaw):  #267 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is ResponseRaw and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, ResponseRaw, 'ResponseRaw', 2)  #267 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #267 (line in Coconut source)
                        _coconut_match_set_name_raw = _coconut_match_temp_7[0]  #267 (line in Coconut source)
                        _coconut_match_set_name_fallback = _coconut_match_temp_7[1]  #267 (line in Coconut source)
                        if not _coconut_match_kwargs:  #267 (line in Coconut source)
                            _coconut_match_check_2 = True  #267 (line in Coconut source)
            if _coconut_match_check_2:  #267 (line in Coconut source)
                func = _coconut_match_set_name_func  #267 (line in Coconut source)
                raw = _coconut_match_set_name_raw  #267 (line in Coconut source)
                fallback = _coconut_match_set_name_fallback  #267 (line in Coconut source)

                return ResponseRaw(raw, mapResponseHeaders(func, fallback))  #267 (line in Coconut source)

        if not _coconut_match_check_2:  #268 (line in Coconut source)
            if TYPE_CHECKING:  #268 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #268 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #268 (line in Coconut source)
                _coconut_match_set_name_res = _coconut_sentinel  #268 (line in Coconut source)
                func = _coconut_sentinel  #268 (line in Coconut source)
                res = _coconut_sentinel  #268 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("res" in _coconut_match_kwargs)):  #268 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #268 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("res")  #268 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_8  #268 (line in Coconut source)
                _coconut_match_set_name_res = _coconut_match_temp_9  #268 (line in Coconut source)
                if not _coconut_match_kwargs:  #268 (line in Coconut source)
                    _coconut_match_check_2 = True  #268 (line in Coconut source)
            if _coconut_match_check_2:  #268 (line in Coconut source)
                func = _coconut_match_set_name_func  #268 (line in Coconut source)
                res = _coconut_match_set_name_res  #268 (line in Coconut source)

                return _coconut_tail_call_of(T.cast(T.Any, res)._replace)(headers=_headers(func(responseHeaders(res))))  #268 (line in Coconut source)



        if _coconut_match_check_2 is False:  #262 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapResponseHeaders:', _coconut_match_args)  #262 (line in Coconut source)




if TYPE_CHECKING:  #271 (line in Coconut source)
    @_coconut_tco  #271 (line in Coconut source)
    def mapResponseStatus(func: _coconut.typing.Callable[[Status], Status], res: Response) -> Response:  #271 (line in Coconut source)
        """
    mapResponseStatus :: (Status -> Status) -> Response -> Response
    """  #271 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #271 (line in Coconut source)
else:  #271 (line in Coconut source)
    @_coconut_tco  #271 (line in Coconut source)
    @_coconut_match_params('0 func, res', {"func": '_coconut.typing.Callable[[Status], Status]', "res": 'Response', "return": 'Response'})  #274 (line in Coconut source)
    def mapResponseStatus(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #271 (line in Coconut source)
        """
    mapResponseStatus :: (Status -> Status) -> Response -> Response
    """  #271 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #271 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #271 (line in Coconut source)

        if TYPE_CHECKING:  #271 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #271 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #271 (line in Coconut source)
        if not _coconut_match_check_3:  #276 (line in Coconut source)
            if TYPE_CHECKING:  #276 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #276 (line in Coconut source)
                _coconut_match_set_name_raw = _coconut_sentinel  #276 (line in Coconut source)
                _coconut_match_set_name_fallback = _coconut_sentinel  #276 (line in Coconut source)
                func = _coconut_sentinel  #276 (line in Coconut source)
                raw = _coconut_sentinel  #276 (line in Coconut source)
                fallback = _coconut_sentinel  #276 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #276 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #276 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #276 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, ResponseRaw):  #276 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is ResponseRaw and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, ResponseRaw, 'ResponseRaw', 2)  #276 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #276 (line in Coconut source)
                        _coconut_match_set_name_raw = _coconut_match_temp_11[0]  #276 (line in Coconut source)
                        _coconut_match_set_name_fallback = _coconut_match_temp_11[1]  #276 (line in Coconut source)
                        if not _coconut_match_kwargs:  #276 (line in Coconut source)
                            _coconut_match_check_3 = True  #276 (line in Coconut source)
            if _coconut_match_check_3:  #276 (line in Coconut source)
                func = _coconut_match_set_name_func  #276 (line in Coconut source)
                raw = _coconut_match_set_name_raw  #276 (line in Coconut source)
                fallback = _coconut_match_set_name_fallback  #276 (line in Coconut source)

                return ResponseRaw(raw, mapResponseStatus(func, fallback))  #276 (line in Coconut source)

        if not _coconut_match_check_3:  #277 (line in Coconut source)
            if TYPE_CHECKING:  #277 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #277 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #277 (line in Coconut source)
                _coconut_match_set_name_res = _coconut_sentinel  #277 (line in Coconut source)
                func = _coconut_sentinel  #277 (line in Coconut source)
                res = _coconut_sentinel  #277 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("res" in _coconut_match_kwargs)):  #277 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #277 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("res")  #277 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_12  #277 (line in Coconut source)
                _coconut_match_set_name_res = _coconut_match_temp_13  #277 (line in Coconut source)
                if not _coconut_match_kwargs:  #277 (line in Coconut source)
                    _coconut_match_check_3 = True  #277 (line in Coconut source)
            if _coconut_match_check_3:  #277 (line in Coconut source)
                func = _coconut_match_set_name_func  #277 (line in Coconut source)
                res = _coconut_match_set_name_res  #277 (line in Coconut source)

                return _coconut_tail_call_of(T.cast(T.Any, res)._replace)(status=func(responseStatus(res)))  #277 (line in Coconut source)



        if _coconut_match_check_3 is False:  #271 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapResponseStatus:', _coconut_match_args)  #271 (line in Coconut source)




def _pieces_of(path: str, part: Maybe[FilePart]) -> _coconut.typing.Iterable[bytes]:  #280 (line in Coconut source)
    """A file, or part of one, in pieces."""  #281 (line in Coconut source)
    with open(path, "rb") as f:  #282 (line in Coconut source)
        _coconut_case_match_to_0 = part  #283 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #284 (line in Coconut source)
        if TYPE_CHECKING:  #284 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #284 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #284 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  #284 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #284 (line in Coconut source)
                _coconut_case_match_check_0 = True  #284 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #284 (line in Coconut source)
            yield from iter(lambda: f.read(65536), b"")  #285 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #286 (line in Coconut source)
            if TYPE_CHECKING:  #286 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #286 (line in Coconut source)
                _coconut_match_set_name_offset = _coconut_sentinel  #286 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_sentinel  #286 (line in Coconut source)
                offset = _coconut_sentinel  #286 (line in Coconut source)
                size = _coconut_sentinel  #286 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Just):  #286 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  #286 (line in Coconut source)
                if _coconut_match_temp_15 is not None:  #286 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15[0]  #286 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, FilePart):  #286 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is FilePart and _coconut.len(_coconut_match_temp_16) == 3 else _coconut_match_data_fields(_coconut_match_temp_16, FilePart, 'FilePart', 3)  #286 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #286 (line in Coconut source)
                            _coconut_match_set_name_offset = _coconut_match_temp_17[0]  #286 (line in Coconut source)
                            _coconut_match_set_name_size = _coconut_match_temp_17[1]  #286 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #286 (line in Coconut source)
            if _coconut_case_match_check_0:  #286 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #286 (line in Coconut source)
                size = _coconut_match_set_name_size  #286 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #286 (line in Coconut source)
                f.seek(offset)  #287 (line in Coconut source)
                yield from unfold(  #288 (line in Coconut source)
                    lambda left: (piece, left - len(piece)) if left and (piece := f.read(min(left, 65536))) else None, size)  #289 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #283 (line in Coconut source)
            if TYPE_CHECKING:  #283 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #283 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #283 (line in Coconut source)
                    _coconut.match_already_handled()  #283 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, Just):  #283 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #283 (line in Coconut source)
                    _coconut_exhaustiveness_field_0 = _coconut.fields_of(Just)(_coconut_case_match_to_0)[0]  #283 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_0, FilePart):  #283 (line in Coconut source)
                        _coconut.match_already_handled()  #283 (line in Coconut source)
                    else:  #283 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #283 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #283 (line in Coconut source)
                else:  #283 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #283 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pieces_of)  #280 (line in Coconut source)


def _stream_file(path: str, part: Maybe[FilePart]) -> StreamingBody:  #293 (line in Coconut source)
    return lambda write, _flush: IO(  #294 (line in Coconut source)
        lambda: ident((), side_effect=lambda _: (consume)((map)(_coconut_base_compose(write, (unIO, 0, False)), _pieces_of(path, part)))))  #295 (line in Coconut source)


#: type _WithBody = (StreamingBody -> IO a) -> IO a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stream_file)  #293 (line in Coconut source)


if TYPE_CHECKING:  #300 (line in Coconut source)
    _WithBody: _coconut.typing.TypeAlias = '_coconut.typing.Callable[[_coconut.typing.Callable[[StreamingBody], IO[T.Any]]], IO[T.Any]]'  #300 (line in Coconut source)
else:  #300 (line in Coconut source)
    _WithBody = _coconut_type_alias('_WithBody', '_coconut.typing.Callable[[_coconut.typing.Callable[[StreamingBody], IO[T.Any]]], IO[T.Any]]', _coconut.globals())  #300 (line in Coconut source)



if TYPE_CHECKING:  #303 (line in Coconut source)
    @_coconut_tco  #303 (line in Coconut source)
    def responseToStream(res: Response) -> (_coconut.typing.Tuple[Status, ResponseHeaders, _WithBody]):  #303 (line in Coconut source)
        """
    responseToStream :: Response -> (Status, ResponseHeaders, (StreamingBody -> IO a) -> IO a)
    -- any response as a stream, for middleware that changes bodies
    """  #303 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #303 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(res: Response) -> None:  #303 (line in Coconut source)
        if _coconut.isinstance(res, ResponseStream) or _coconut.isinstance(res, ResponseFile) or _coconut.isinstance(res, ResponseBuilder) or _coconut.isinstance(res, ResponseRaw):  #303 (line in Coconut source)
            pass  #303 (line in Coconut source)
        else:  #303 (line in Coconut source)
            _coconut.match_must_be_total(res)  #303 (line in Coconut source)

else:  #303 (line in Coconut source)
    @_coconut_tco  #303 (line in Coconut source)
    @_coconut_match_params('1 res', {"res": 'Response', "return": '(_coconut.typing.Tuple[Status, ResponseHeaders, _WithBody])'})  #307 (line in Coconut source)
    def responseToStream(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #303 (line in Coconut source)
        """
    responseToStream :: Response -> (Status, ResponseHeaders, (StreamingBody -> IO a) -> IO a)
    -- any response as a stream, for middleware that changes bodies
    """  #303 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #303 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #303 (line in Coconut source)

        if TYPE_CHECKING:  #303 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #303 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #303 (line in Coconut source)
        if not _coconut_match_check_4:  #309 (line in Coconut source)
            if TYPE_CHECKING:  #309 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_sentinel  #309 (line in Coconut source)
                _coconut_match_set_name_headers = _coconut_sentinel  #309 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_sentinel  #309 (line in Coconut source)
                status = _coconut_sentinel  #309 (line in Coconut source)
                headers = _coconut_sentinel  #309 (line in Coconut source)
                body = _coconut_sentinel  #309 (line in Coconut source)
            if _coconut_match_args_len == 1:  #309 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #309 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, ResponseStream):  #309 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is ResponseStream and _coconut.len(_coconut_match_temp_18) == 3 else _coconut_match_data_fields(_coconut_match_temp_18, ResponseStream, 'ResponseStream', 3)  #309 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #309 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_19[0]  #309 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_19[1]  #309 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_19[2]  #309 (line in Coconut source)
                        if not _coconut_match_kwargs:  #309 (line in Coconut source)
                            _coconut_match_check_4 = True  #309 (line in Coconut source)
            if _coconut_match_check_4:  #309 (line in Coconut source)
                status = _coconut_match_set_name_status  #309 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #309 (line in Coconut source)
                body = _coconut_match_set_name_body  #309 (line in Coconut source)

                return (status, headers, lambda use: use(body))  #309 (line in Coconut source)

        if not _coconut_match_check_4:  #310 (line in Coconut source)
            if TYPE_CHECKING:  #310 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #310 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_sentinel  #310 (line in Coconut source)
                _coconut_match_set_name_headers = _coconut_sentinel  #310 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #310 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_sentinel  #310 (line in Coconut source)
                status = _coconut_sentinel  #310 (line in Coconut source)
                headers = _coconut_sentinel  #310 (line in Coconut source)
                path = _coconut_sentinel  #310 (line in Coconut source)
                part = _coconut_sentinel  #310 (line in Coconut source)
            if _coconut_match_args_len == 1:  #310 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #310 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, ResponseFile):  #310 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is ResponseFile and _coconut.len(_coconut_match_temp_20) == 4 else _coconut_match_data_fields(_coconut_match_temp_20, ResponseFile, 'ResponseFile', 4)  #310 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #310 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_21[0]  #310 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_21[1]  #310 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_21[2]  #310 (line in Coconut source)
                        _coconut_match_set_name_part = _coconut_match_temp_21[3]  #310 (line in Coconut source)
                        if not _coconut_match_kwargs:  #310 (line in Coconut source)
                            _coconut_match_check_4 = True  #310 (line in Coconut source)
            if _coconut_match_check_4:  #310 (line in Coconut source)
                status = _coconut_match_set_name_status  #310 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #310 (line in Coconut source)
                path = _coconut_match_set_name_path  #310 (line in Coconut source)
                part = _coconut_match_set_name_part  #310 (line in Coconut source)

                return (status, headers, lambda use: use(_stream_file(path, part)))  #310 (line in Coconut source)

        if not _coconut_match_check_4:  #311 (line in Coconut source)
            if TYPE_CHECKING:  #311 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #311 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_sentinel  #311 (line in Coconut source)
                _coconut_match_set_name_headers = _coconut_sentinel  #311 (line in Coconut source)
                _coconut_match_set_name_builder = _coconut_sentinel  #311 (line in Coconut source)
                status = _coconut_sentinel  #311 (line in Coconut source)
                headers = _coconut_sentinel  #311 (line in Coconut source)
                builder = _coconut_sentinel  #311 (line in Coconut source)
            if _coconut_match_args_len == 1:  #311 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #311 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, ResponseBuilder):  #311 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is ResponseBuilder and _coconut.len(_coconut_match_temp_22) == 3 else _coconut_match_data_fields(_coconut_match_temp_22, ResponseBuilder, 'ResponseBuilder', 3)  #311 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #311 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_23[0]  #311 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_23[1]  #311 (line in Coconut source)
                        _coconut_match_set_name_builder = _coconut_match_temp_23[2]  #311 (line in Coconut source)
                        if not _coconut_match_kwargs:  #311 (line in Coconut source)
                            _coconut_match_check_4 = True  #311 (line in Coconut source)
            if _coconut_match_check_4:  #311 (line in Coconut source)
                status = _coconut_match_set_name_status  #311 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #311 (line in Coconut source)
                builder = _coconut_match_set_name_builder  #311 (line in Coconut source)

                return (status, headers, lambda use: use(lambda write, _flush: write(builder)))  #311 (line in Coconut source)

        if not _coconut_match_check_4:  #312 (line in Coconut source)
            if TYPE_CHECKING:  #312 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #312 (line in Coconut source)
                _coconut_match_set_name_fallback = _coconut_sentinel  #312 (line in Coconut source)
                fallback = _coconut_sentinel  #312 (line in Coconut source)
            if _coconut_match_args_len == 1:  #312 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #312 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, ResponseRaw):  #312 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is ResponseRaw and _coconut.len(_coconut_match_temp_24) == 2 else _coconut_match_data_fields(_coconut_match_temp_24, ResponseRaw, 'ResponseRaw', 2)  #312 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #312 (line in Coconut source)
                        _coconut_match_set_name_fallback = _coconut_match_temp_25[1]  #312 (line in Coconut source)
                        if not _coconut_match_kwargs:  #312 (line in Coconut source)
                            _coconut_match_check_4 = True  #312 (line in Coconut source)
            if _coconut_match_check_4:  #312 (line in Coconut source)
                fallback = _coconut_match_set_name_fallback  #312 (line in Coconut source)

                return _coconut_tail_call_of(responseToStream)(fallback)  #312 (line in Coconut source)


# Middleware:



        if _coconut_match_check_4 is False:  #303 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def responseToStream:', _coconut_match_args)  #303 (line in Coconut source)




def ifRequest(pred: _coconut.typing.Callable[[Request], bool], middleware: Middleware) -> Middleware:  #318 (line in Coconut source)
    """
    ifRequest :: (Request -> Bool) -> Middleware -> Middleware
    -- only for some requests
    """  #322 (line in Coconut source)
    return lambda app: lambda req, respond: (middleware(app) if pred(req) else app)(req, respond)  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifRequest)  #318 (line in Coconut source)


def modifyRequest(func: _coconut.typing.Callable[[Request], Request]) -> Middleware:  #326 (line in Coconut source)
    """
    modifyRequest :: (Request -> Request) -> Middleware
    """  #329 (line in Coconut source)
    return lambda app: lambda req, respond: app(func(req), respond)  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyRequest)  #326 (line in Coconut source)


def modifyResponse(func: _coconut.typing.Callable[[Response], Response]) -> Middleware:  #333 (line in Coconut source)
    """
    modifyResponse :: (Response -> Response) -> Middleware
    """  #336 (line in Coconut source)
    return lambda app: lambda req, respond: app(req, _coconut_base_compose(func, (respond, 0, False)))  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyResponse)  #333 (line in Coconut source)


__all__ = [  #340 (line in Coconut source)
    "StreamingBody",  #341 (line in Coconut source)
    "Application",  #342 (line in Coconut source)
    "Middleware",  #343 (line in Coconut source)
    "ChunkedBody",  #344 (line in Coconut source)
    "KnownLength",  #345 (line in Coconut source)
    "ResponseFile",  #346 (line in Coconut source)
    "ResponseBuilder",  #347 (line in Coconut source)
    "ResponseStream",  #348 (line in Coconut source)
    "ResponseRaw",  #349 (line in Coconut source)
    "Request",  #350 (line in Coconut source)
    "RequestBodyLength",  #351 (line in Coconut source)
    "SockAddr",  #352 (line in Coconut source)
    "defaultRequest",  #353 (line in Coconut source)
    "getRequestBodyChunk",  #354 (line in Coconut source)
    "setRequestBodyChunks",  #355 (line in Coconut source)
    "consumeRequestBodyStrict",  #356 (line in Coconut source)
    "strictRequestBody",  #357 (line in Coconut source)
    "consumeRequestBodyLazy",  #358 (line in Coconut source)
    "lazyRequestBody",  #359 (line in Coconut source)
    "mapRequestHeaders",  #360 (line in Coconut source)
    "FilePart",  #361 (line in Coconut source)
    "Response",  #362 (line in Coconut source)
    "ResponseReceived",  #363 (line in Coconut source)
    "responseFile",  #364 (line in Coconut source)
    "responseBuilder",  #365 (line in Coconut source)
    "responseLBS",  #366 (line in Coconut source)
    "responseStream",  #367 (line in Coconut source)
    "responseRaw",  #368 (line in Coconut source)
    "responseStatus",  #369 (line in Coconut source)
    "responseHeaders",  #370 (line in Coconut source)
    "mapResponseHeaders",  #371 (line in Coconut source)
    "mapResponseStatus",  #372 (line in Coconut source)
    "responseToStream",  #373 (line in Coconut source)
    "ifRequest",  #374 (line in Coconut source)
    "modifyRequest",  #375 (line in Coconut source)
    "modifyResponse"]  #376 (line in Coconut source)
