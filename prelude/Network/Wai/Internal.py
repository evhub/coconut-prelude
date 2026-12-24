#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x313d6493

# Compiled with Coconut version 3.4.0-post_dev44
# This file was compiled from ../../../prelude-source/Network/Wai/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wai.Internal: what Network.Wai has, for the modules that it imports.
Request and Middleware are both types and modules of Network.Wai, and it has
to import the modules before the types for its names to be the types.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.base.show import show  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder  #12 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #12 (line in Coconut source)
from prelude.Data.List import lookup  #13 (line in Coconut source)
from prelude.Data.Vault.Lazy import Vault  #14 (line in Coconut source)
from prelude.Data.Vault.Lazy import empty as _no_vault  #14 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import RequestHeaders  #15 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import ResponseHeaders  #15 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _to_header  #15 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hHost  #15 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hRange  #15 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hReferer  #15 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hUserAgent  #15 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import Status  #24 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import Query  #25 (line in Coconut source)
from prelude.Network.HTTP.Types.Version import HttpVersion  #26 (line in Coconut source)
from prelude.Network.HTTP.Types.Version import http10  #26 (line in Coconut source)


# Requests:


class _coconut_union_RequestBodyLength(_coconut.union_base):  #32 (line in Coconut source)
    """
    data RequestBodyLength = ChunkedBody | KnownLength Word64
    """  #35 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    if TYPE_CHECKING:  #32 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ChunkedBody], _coconut.typing.Type[KnownLength]], ...]]'  #32 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RequestBodyLength]]'  #32 (line in Coconut source)
    else:  #32 (line in Coconut source)
        _coconut_union_variants = ('ChunkedBody', 'KnownLength')  #32 (line in Coconut source)
_coconut.class_named(_coconut_py_str('RequestBodyLength'))(_coconut_union_RequestBodyLength)  #32 (line in Coconut source)
class ChunkedBody(_coconut_union_RequestBodyLength, _coconut.collections.namedtuple("ChunkedBody", ()), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ()  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)

class KnownLength(_coconut_union_RequestBodyLength, _coconut.typing.NamedTuple("KnownLength", [("size", 'int')]), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('size',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        size: int  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #37 (line in Coconut source)


if TYPE_CHECKING:  #32 (line in Coconut source)
    RequestBodyLength = ChunkedBody | KnownLength  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    _coconut_union_RequestBodyLength.__union_variants__ = (ChunkedBody, KnownLength)  #32 (line in Coconut source)
    _coconut_union_RequestBodyLength.__union__ = _coconut_union_RequestBodyLength  #32 (line in Coconut source)
    RequestBodyLength = _coconut_union_RequestBodyLength  #32 (line in Coconut source)

class SockAddr(_coconut.typing.NamedTuple("SockAddr", [("host", 'str'), ("port", 'int')])):  #40 (line in Coconut source)
    """
    data SockAddr
    -- the address of whoever is on the other end of a connection
    """  #44 (line in Coconut source)

    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('host', 'port')  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        host: str  #40 (line in Coconut source)
        port: int  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (host, port,) = _coconut.data_field_getters(2)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)

    def __show__(self) -> str:  #46 (line in Coconut source)
        return (f"[{self.host}]:{self.port}" if ":" in self.host else f"{self.host}:{self.port}")  #47 (line in Coconut source)


    @_coconut_tco  #50 (line in Coconut source)
    def __str__(self) -> str:  #50 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #50 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('host', 'port'))  #50 (line in Coconut source)

class Request(_coconut.typing.NamedTuple("Request", [("requestMethod", 'bytes'), ("httpVersion", 'HttpVersion'), ("rawPathInfo", 'bytes'), ("rawQueryString", 'bytes'), ("requestHeaders", 'RequestHeaders'), ("isSecure", 'bool'), ("remoteHost", 'SockAddr'), ("pathInfo", '_coconut.typing.Sequence[str]'), ("queryString", 'Query'), ("requestBody", 'IO[bytes]'), ("vault", 'Vault'), ("requestBodyLength", 'RequestBodyLength')])):  #53 (line in Coconut source)
    """
    data Request = Request {requestMethod :: Method, rawPathInfo :: ByteString, pathInfo :: [Text], queryString :: Query, ...}
    -- pathInfo is the path's segments, decoded. requestBody gives the next
    --  piece of the body, or b"" at the end. The vault is for middleware to
    --  put things in for the application.
    """  #72 (line in Coconut source)

    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('requestMethod', 'httpVersion', 'rawPathInfo', 'rawQueryString', 'requestHeaders', 'isSecure', 'remoteHost', 'pathInfo', 'queryString', 'requestBody', 'vault', 'requestBodyLength')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        requestMethod: bytes  #53 (line in Coconut source)
        httpVersion: HttpVersion  #53 (line in Coconut source)
        rawPathInfo: bytes  #53 (line in Coconut source)
        rawQueryString: bytes  #53 (line in Coconut source)
        requestHeaders: RequestHeaders  #53 (line in Coconut source)
        isSecure: bool  #53 (line in Coconut source)
        remoteHost: SockAddr  #53 (line in Coconut source)
        pathInfo: _coconut.typing.Sequence[str]  #53 (line in Coconut source)
        queryString: Query  #53 (line in Coconut source)
        requestBody: IO[bytes]  #53 (line in Coconut source)
        vault: Vault  #53 (line in Coconut source)
        requestBodyLength: RequestBodyLength  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (requestMethod, httpVersion, rawPathInfo, rawQueryString, requestHeaders, isSecure, remoteHost, pathInfo, queryString, requestBody, vault, requestBodyLength,) = _coconut.data_field_getters(12)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    def __new__(cls,  #53 (line in Coconut source)
        requestMethod: bytes=b"GET",  #54 (line in Coconut source)
        httpVersion: HttpVersion=http10,  #55 (line in Coconut source)
        rawPathInfo: bytes=b"",  #56 (line in Coconut source)
        rawQueryString: bytes=b"",  #57 (line in Coconut source)
        requestHeaders: RequestHeaders=[],  #58 (line in Coconut source)
        isSecure: bool=False,  #59 (line in Coconut source)
        remoteHost: SockAddr=SockAddr("0.0.0.0", 0),  #60 (line in Coconut source)
        pathInfo: _coconut.typing.Sequence[str]=[],  #61 (line in Coconut source)
        queryString: Query=[],  #62 (line in Coconut source)
        requestBody: IO[bytes]=IO.__pure__(b""),  #63 (line in Coconut source)
        vault: Vault=_no_vault,  #64 (line in Coconut source)
        requestBodyLength: RequestBodyLength=KnownLength(0)):  #65 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (requestMethod, httpVersion, rawPathInfo, rawQueryString, requestHeaders, isSecure, remoteHost, pathInfo, queryString, requestBody, vault, requestBodyLength))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11]}  #53 (line in Coconut source)
        _field_defaults = {"requestMethod": __new__.__defaults__[0], "httpVersion": __new__.__defaults__[1], "rawPathInfo": __new__.__defaults__[2], "rawQueryString": __new__.__defaults__[3], "requestHeaders": __new__.__defaults__[4], "isSecure": __new__.__defaults__[5], "remoteHost": __new__.__defaults__[6], "pathInfo": __new__.__defaults__[7], "queryString": __new__.__defaults__[8], "requestBody": __new__.__defaults__[9], "vault": __new__.__defaults__[10], "requestBodyLength": __new__.__defaults__[11]}  #53 (line in Coconut source)

    @_coconut_tco  #74 (line in Coconut source)
    def _header(self, name: T.Any) -> Maybe[bytes]:  #74 (line in Coconut source)
        return _coconut_tail_call_of(lookup)(name, self.requestHeaders)  #74 (line in Coconut source)


    @property  #76 (line in Coconut source)
    @_coconut_tco  #77 (line in Coconut source)
    def requestHeaderHost(self) -> Maybe[bytes]:  #77 (line in Coconut source)
        return _coconut_tail_call_of(self._header)(hHost)  #77 (line in Coconut source)


    @property  #79 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    def requestHeaderRange(self) -> Maybe[bytes]:  #80 (line in Coconut source)
        return _coconut_tail_call_of(self._header)(hRange)  #80 (line in Coconut source)


    @property  #82 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    def requestHeaderReferer(self) -> Maybe[bytes]:  #83 (line in Coconut source)
        return _coconut_tail_call_of(self._header)(hReferer)  #83 (line in Coconut source)


    @property  #85 (line in Coconut source)
    @_coconut_tco  #86 (line in Coconut source)
    def requestHeaderUserAgent(self) -> Maybe[bytes]:  #86 (line in Coconut source)
        return _coconut_tail_call_of(self._header)(hUserAgent)  #86 (line in Coconut source)


    def __show__(self) -> str:  #88 (line in Coconut source)
        _coconut_where_hidden_0 = {"requestBody": "<IO ByteString>", "vault": "<Vault>"}  #90 (line in Coconut source)
        _coconut_where_shown_0 = [  #91 (line in Coconut source)
            (name, _coconut_where_hidden_0[name] if name in _coconut_where_hidden_0 else show(x))  #92 (line in Coconut source)
            for name, x in zip(self._fields, self)]  #93 (line in Coconut source)

        return "Request {" + ", ".join((f"{name} = {text}" for name, text in _coconut_where_shown_0)) + "}"  #89 (line in Coconut source)


    @_coconut_tco  #96 (line in Coconut source)
    def __repr__(self) -> str:  #96 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #96 (line in Coconut source)


#: defaultRequest :: Request
#: -- for tests

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('requestMethod', 'httpVersion', 'rawPathInfo', 'rawQueryString', 'requestHeaders', 'isSecure', 'remoteHost', 'pathInfo', 'queryString', 'requestBody', 'vault', 'requestBodyLength'))  #96 (line in Coconut source)

defaultRequest: Request = Request()  #101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)


def getRequestBodyChunk(req: Request) -> IO[bytes]:  #104 (line in Coconut source)
    """
    getRequestBodyChunk :: Request -> IO ByteString
    -- the next piece of the body, or b"" at the end
    """  #108 (line in Coconut source)
    return req.requestBody  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRequestBodyChunk)  #104 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def setRequestBodyChunks(chunks: IO[bytes], req: Request) -> Request:  #112 (line in Coconut source)
    """
    setRequestBodyChunks :: IO ByteString -> Request -> Request
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(requestBody=chunks)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestBodyChunks)  #112 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def consumeRequestBodyStrict(req: Request) -> IO[bytes]:  #119 (line in Coconut source)
    """
    consumeRequestBodyStrict :: Request -> IO ByteString
    -- all of the body. Nothing can read it again afterward (unless
    --  setRequestBodyChunks puts it back), and it might be too big for
    --  memory: see Network.Wai.Middleware.RequestSizeLimit.
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (b"".join)(iter(lambda: unIO(req.requestBody), b"")))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(consumeRequestBodyStrict)  #119 (line in Coconut source)


strictRequestBody = consumeRequestBodyStrict  #129 (line in Coconut source)
consumeRequestBodyLazy = consumeRequestBodyStrict  #130 (line in Coconut source)
lazyRequestBody = consumeRequestBodyStrict  #131 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def mapRequestHeaders(func: _coconut.typing.Callable[[RequestHeaders], RequestHeaders], req: Request) -> Request:  #134 (line in Coconut source)
    """
    mapRequestHeaders :: (RequestHeaders -> RequestHeaders) -> Request -> Request
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(requestHeaders=func(req.requestHeaders))  #138 (line in Coconut source)


# Responses:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapRequestHeaders)  #134 (line in Coconut source)


class FilePart(_coconut.typing.NamedTuple("FilePart", [("filePartOffset", 'int'), ("filePartByteCount", 'int'), ("filePartFileSize", 'int')])):  #144 (line in Coconut source)
    """
    data FilePart = FilePart {filePartOffset :: Integer, filePartByteCount :: Integer, filePartFileSize :: Integer}
    """  #147 (line in Coconut source)
    __slots__ = ()  #144 (line in Coconut source)
    _coconut_is_data = True  #144 (line in Coconut source)
    __match_args__ = ('filePartOffset', 'filePartByteCount', 'filePartFileSize')  #144 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #144 (line in Coconut source)
    def __eq__(self, other):  #144 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #144 (line in Coconut source)
    def __hash__(self):  #144 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        filePartOffset: int  #144 (line in Coconut source)
        filePartByteCount: int  #144 (line in Coconut source)
        filePartFileSize: int  #144 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #144 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #144 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #144 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #144 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #144 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (filePartOffset, filePartByteCount, filePartFileSize,) = _coconut.data_field_getters(3)  #144 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #144 (line in Coconut source)
    __record_syntax__ = True  #148 (line in Coconut source)


#: type StreamingBody = (Builder -> IO ()) -> IO () -> IO ()
#: -- given a way to send something (a Builder, or here bytes), and one to
#: --  flush what's been sent
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('filePartOffset', 'filePartByteCount', 'filePartFileSize'))  #148 (line in Coconut source)

if TYPE_CHECKING:  #154 (line in Coconut source)
    StreamingBody = _coconut.TypeAliasType("StreamingBody", '_coconut.typing.Callable[[_coconut.typing.Callable[[_coconut.typing.Union[Builder, bytes]], IO[Unit]], IO[Unit]], IO[T.Any]]')  # type: _coconut.typing.TypeAlias  #154 (line in Coconut source)
else:  #154 (line in Coconut source)
    StreamingBody = _coconut_type_alias('StreamingBody', '_coconut.typing.Callable[[_coconut.typing.Callable[[_coconut.typing.Union[Builder, bytes]], IO[Unit]], IO[Unit]], IO[T.Any]]', _coconut.globals())  #154 (line in Coconut source)



class _coconut_union_Response(_coconut.union_base):  #157 (line in Coconut source)
    """
    data Response
        = ResponseFile Status ResponseHeaders FilePath (Maybe FilePart)
        | ResponseBuilder Status ResponseHeaders Builder
        | ResponseStream Status ResponseHeaders StreamingBody
        | ResponseRaw (IO ByteString -> (ByteString -> IO ()) -> IO ()) Response
    -- see responseFile, responseBuilder, responseLBS, responseStream, and
    --  responseRaw
    """  #166 (line in Coconut source)
    __slots__ = ()  #157 (line in Coconut source)
    if TYPE_CHECKING:  #157 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ResponseFile], _coconut.typing.Type[ResponseBuilder], _coconut.typing.Type[ResponseStream], _coconut.typing.Type[ResponseRaw]], ...]]'  #157 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Response]]'  #157 (line in Coconut source)
    else:  #157 (line in Coconut source)
        _coconut_union_variants = ('ResponseFile', 'ResponseBuilder', 'ResponseStream', 'ResponseRaw')  #157 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Response'))(_coconut_union_Response)  #157 (line in Coconut source)
class ResponseFile(_coconut_union_Response, _coconut.typing.NamedTuple("ResponseFile", [("status", 'Status'), ("headers", 'ResponseHeaders'), ("path", 'str'), ("part", 'Maybe[FilePart]')]), _coconut.union_variant):  #167 (line in Coconut source)
    __slots__ = ()  #167 (line in Coconut source)
    _coconut_is_data = True  #167 (line in Coconut source)
    __match_args__ = ('status', 'headers', 'path', 'part')  #167 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #167 (line in Coconut source)
    def __eq__(self, other):  #167 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #167 (line in Coconut source)
    def __hash__(self):  #167 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #167 (line in Coconut source)
    if not TYPE_CHECKING:  #167 (line in Coconut source)
        status: Status  #167 (line in Coconut source)
        headers: ResponseHeaders  #167 (line in Coconut source)
        path: str  #167 (line in Coconut source)
        part: Maybe[FilePart]  #167 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #167 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #167 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #167 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #167 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #167 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (status, headers, path, part,) = _coconut.data_field_getters(4)  #167 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #167 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('status', 'headers', 'path', 'part'))  #167 (line in Coconut source)
class ResponseBuilder(_coconut_union_Response, _coconut.typing.NamedTuple("ResponseBuilder", [("status", 'Status'), ("headers", 'ResponseHeaders'), ("builder", 'Builder')]), _coconut.union_variant):  #173 (line in Coconut source)
    __slots__ = ()  #173 (line in Coconut source)
    _coconut_is_data = True  #173 (line in Coconut source)
    __match_args__ = ('status', 'headers', 'builder')  #173 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #173 (line in Coconut source)
    def __eq__(self, other):  #173 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #173 (line in Coconut source)
    def __hash__(self):  #173 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #173 (line in Coconut source)
    if not TYPE_CHECKING:  #173 (line in Coconut source)
        status: Status  #173 (line in Coconut source)
        headers: ResponseHeaders  #173 (line in Coconut source)
        builder: Builder  #173 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #173 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #173 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #173 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #173 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #173 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (status, headers, builder,) = _coconut.data_field_getters(3)  #173 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #173 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('status', 'headers', 'builder'))  #173 (line in Coconut source)
class ResponseStream(_coconut_union_Response, _coconut.typing.NamedTuple("ResponseStream", [("status", 'Status'), ("headers", 'ResponseHeaders'), ("body", 'StreamingBody')]), _coconut.union_variant):  #174 (line in Coconut source)
    __slots__ = ()  #174 (line in Coconut source)
    _coconut_is_data = True  #174 (line in Coconut source)
    __match_args__ = ('status', 'headers', 'body')  #174 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #174 (line in Coconut source)
    def __eq__(self, other):  #174 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #174 (line in Coconut source)
    def __hash__(self):  #174 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #174 (line in Coconut source)
    if not TYPE_CHECKING:  #174 (line in Coconut source)
        status: Status  #174 (line in Coconut source)
        headers: ResponseHeaders  #174 (line in Coconut source)
        body: StreamingBody  #174 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #174 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #174 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #174 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #174 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #174 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (status, headers, body,) = _coconut.data_field_getters(3)  #174 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #174 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('status', 'headers', 'body'))  #174 (line in Coconut source)
class ResponseRaw(_coconut_union_Response, _coconut.typing.NamedTuple("ResponseRaw", [("raw", '_coconut.typing.Callable[[IO[bytes], _coconut.typing.Callable[[bytes], IO[Unit]]], IO[T.Any]]'), ("fallback", 'Response')]), _coconut.union_variant):  #175 (line in Coconut source)
    __slots__ = ()  #175 (line in Coconut source)
    _coconut_is_data = True  #175 (line in Coconut source)
    __match_args__ = ('raw', 'fallback')  #175 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #175 (line in Coconut source)
    def __eq__(self, other):  #175 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #175 (line in Coconut source)
    def __hash__(self):  #175 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #175 (line in Coconut source)
    if not TYPE_CHECKING:  #175 (line in Coconut source)
        raw: _coconut.typing.Callable[[IO[bytes], _coconut.typing.Callable[[bytes], IO[Unit]]], IO[T.Any]]  #175 (line in Coconut source)
        fallback: Response  #175 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #175 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #175 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #175 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #175 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #175 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (raw, fallback,) = _coconut.data_field_getters(2)  #175 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #175 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('raw', 'fallback'))  #175 (line in Coconut source)


if TYPE_CHECKING:  #157 (line in Coconut source)
    Response = ResponseFile | ResponseBuilder | ResponseStream | ResponseRaw  #157 (line in Coconut source)
else:  #157 (line in Coconut source)
    _coconut_union_Response.__union_variants__ = (ResponseFile, ResponseBuilder, ResponseStream, ResponseRaw)  #157 (line in Coconut source)
    _coconut_union_Response.__union__ = _coconut_union_Response  #157 (line in Coconut source)
    Response = _coconut_union_Response  #157 (line in Coconut source)

class ResponseReceived(_coconut.collections.namedtuple("ResponseReceived", ())):  #181 (line in Coconut source)
    """
    data ResponseReceived
    -- what respond gives, so that an application has to call it
    """  #185 (line in Coconut source)


#: type Application = Request -> (Response -> IO ResponseReceived) -> IO ResponseReceived
    __slots__ = ()  #181 (line in Coconut source)
    _coconut_is_data = True  #181 (line in Coconut source)
    __match_args__ = ()  #181 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #181 (line in Coconut source)
    def __eq__(self, other):  #181 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #181 (line in Coconut source)
    def __hash__(self):  #181 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #181 (line in Coconut source)
    if not TYPE_CHECKING:  #181 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #181 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #181 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #181 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #181 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #181 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #181 (line in Coconut source)

if TYPE_CHECKING:  #189 (line in Coconut source)
    Application = _coconut.TypeAliasType("Application", '_coconut.typing.Callable[[Request, _coconut.typing.Callable[[Response], IO[ResponseReceived]]], IO[ResponseReceived]]')  # type: _coconut.typing.TypeAlias  #189 (line in Coconut source)
else:  #189 (line in Coconut source)
    Application = _coconut_type_alias('Application', '_coconut.typing.Callable[[Request, _coconut.typing.Callable[[Response], IO[ResponseReceived]]], IO[ResponseReceived]]', _coconut.globals())  #189 (line in Coconut source)

#: type Middleware = Application -> Application
if TYPE_CHECKING:  #191 (line in Coconut source)
    Middleware = _coconut.TypeAliasType("Middleware", '_coconut.typing.Callable[[Application], Application]')  # type: _coconut.typing.TypeAlias  #191 (line in Coconut source)
else:  #191 (line in Coconut source)
    Middleware = _coconut_type_alias('Middleware', '_coconut.typing.Callable[[Application], Application]', _coconut.globals())  #191 (line in Coconut source)



def _headers(headers: _coconut.typing.Iterable[T.Any]) -> ResponseHeaders:  #194 (line in Coconut source)
    return ((list)(  #197 (line in Coconut source)
        (map)(_to_header, headers)))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_headers)  #194 (line in Coconut source)


def responseFile(  #201 (line in Coconut source)
    status: Status,  #202 (line in Coconut source)
    headers: _coconut.typing.Iterable[T.Any],  #203 (line in Coconut source)
    path: str,  #204 (line in Coconut source)
    part: Maybe[FilePart]=nothing  #205 (line in Coconut source)
    ) -> Response:  #206 (line in Coconut source)
    """
    responseFile :: Status -> ResponseHeaders -> FilePath -> Maybe FilePart -> Response
    -- a file, or part of one. If it's all of it, Warp also deals with
    --  requests for a range, or for the file if it's changed since some time.
    """  #211 (line in Coconut source)
    return ResponseFile(status, _headers(headers), path, part)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseFile)  #201 (line in Coconut source)


def responseBuilder(status: Status, headers: _coconut.typing.Iterable[T.Any], builder: Builder) -> Response:  #215 (line in Coconut source)
    """
    responseBuilder :: Status -> ResponseHeaders -> Builder -> Response
    """  #218 (line in Coconut source)
    return ResponseBuilder(status, _headers(headers), builder)  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseBuilder)  #215 (line in Coconut source)


def responseLBS(status: Status, headers: _coconut.typing.Iterable[T.Any], body: bytes) -> Response:  #222 (line in Coconut source)
    """
    responseLBS :: Status -> ResponseHeaders -> ByteString -> Response
    -- the names of the headers can be strs, as with OverloadedStrings
    """  #226 (line in Coconut source)
    return ResponseBuilder(status, _headers(headers), byteString(body))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseLBS)  #222 (line in Coconut source)


def responseStream(status: Status, headers: _coconut.typing.Iterable[T.Any], body: StreamingBody) -> Response:  #230 (line in Coconut source)
    """
    responseStream :: Status -> ResponseHeaders -> StreamingBody -> Response
    -- sent as it's made, such as
    --  responseStream(status200, [], (write, flush) => mapM_(n => write(b"%d\\n" % n), range(10**6)))
    """  #235 (line in Coconut source)
    return ResponseStream(status, _headers(headers), body)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseStream)  #230 (line in Coconut source)


def responseRaw(  #239 (line in Coconut source)
    raw: _coconut.typing.Callable[[IO[bytes], _coconut.typing.Callable[[bytes], IO[Unit]]], IO[T.Any]],  #240 (line in Coconut source)
    fallback: Response  #241 (line in Coconut source)
    ) -> Response:  #242 (line in Coconut source)
    """
    responseRaw :: (IO ByteString -> (ByteString -> IO ()) -> IO ()) -> Response -> Response
    -- takes over the connection, given ways to receive and send bytes. A
    --  server that can't do that uses the other response.
    """  #247 (line in Coconut source)
    return ResponseRaw(raw, fallback)  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseRaw)  #239 (line in Coconut source)


if TYPE_CHECKING:  #251 (line in Coconut source)
    @_coconut_tco  #251 (line in Coconut source)
    def responseStatus(res: Response) -> Status:  #251 (line in Coconut source)
        """
    responseStatus :: Response -> Status
    """  #251 (line in Coconut source)

        if _coconut.isinstance(res, ResponseRaw):  #256 (line in Coconut source)
            fallback = res.fallback  #256 (line in Coconut source)
            return responseStatus(fallback)  #256 (line in Coconut source)
        return T.cast(T.Any, res).status  #257 (line in Coconut source)


else:  #251 (line in Coconut source)
    @_coconut_tco  #251 (line in Coconut source)
    @_coconut_match_params('0 res', {"res": 'Response', "return": 'Status'})  #251 (line in Coconut source)
    def responseStatus(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #251 (line in Coconut source)
        """
    responseStatus :: Response -> Status
    """  #251 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #251 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #251 (line in Coconut source)
        while True:  #251 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #251 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #251 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #251 (line in Coconut source)
            if not _coconut_match_check_0:  #256 (line in Coconut source)
                if _coconut_match_args_len == 1:  #256 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #256 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, ResponseRaw):  #256 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is ResponseRaw and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, ResponseRaw, 'ResponseRaw', 2)  #256 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #256 (line in Coconut source)
                            _coconut_match_set_name_fallback = _coconut_match_temp_1[1]  #256 (line in Coconut source)
                            if not _coconut_match_kwargs:  #256 (line in Coconut source)
                                _coconut_match_check_0 = True  #256 (line in Coconut source)
                if _coconut_match_check_0:  #256 (line in Coconut source)
                    fallback = _coconut_match_set_name_fallback  #256 (line in Coconut source)

                    try:  #256 (line in Coconut source)
                        _coconut_tre_check_0 = responseStatus is _coconut_recursive_func_0  #256 (line in Coconut source)
                    except _coconut.NameError:  #256 (line in Coconut source)
                        _coconut_tre_check_0 = False  #256 (line in Coconut source)
                    if _coconut_tre_check_0:  #256 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(fallback)  #256 (line in Coconut source)
                        continue  #256 (line in Coconut source)
                    else:  #256 (line in Coconut source)
                        return _coconut_tail_call_of(responseStatus)(fallback)  #256 (line in Coconut source)


            if not _coconut_match_check_0:  #257 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("res" in _coconut_match_kwargs)):  #257 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("res")  #257 (line in Coconut source)
                    _coconut_match_set_name_res = _coconut_match_temp_2  #257 (line in Coconut source)
                    if not _coconut_match_kwargs:  #257 (line in Coconut source)
                        _coconut_match_check_0 = True  #257 (line in Coconut source)
                if _coconut_match_check_0:  #257 (line in Coconut source)
                    res = _coconut_match_set_name_res  #257 (line in Coconut source)

                    return T.cast(T.Any, res).status  #257 (line in Coconut source)



            if _coconut_match_check_0 is False:  #251 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def responseStatus', _coconut_match_args, _coconut_match_kwargs)  #251 (line in Coconut source)
            return None  #251 (line in Coconut source)

    _coconut_recursive_func_0 = responseStatus  #251 (line in Coconut source)



if TYPE_CHECKING:  #260 (line in Coconut source)
    @_coconut_tco  #260 (line in Coconut source)
    def responseHeaders(res: Response) -> ResponseHeaders:  #260 (line in Coconut source)
        """
    responseHeaders :: Response -> ResponseHeaders
    """  #260 (line in Coconut source)

        if _coconut.isinstance(res, ResponseRaw):  #265 (line in Coconut source)
            fallback = res.fallback  #265 (line in Coconut source)
            return responseHeaders(fallback)  #265 (line in Coconut source)
        return T.cast(T.Any, res).headers  #266 (line in Coconut source)


else:  #260 (line in Coconut source)
    @_coconut_tco  #260 (line in Coconut source)
    @_coconut_match_params('0 res', {"res": 'Response', "return": 'ResponseHeaders'})  #260 (line in Coconut source)
    def responseHeaders(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #260 (line in Coconut source)
        """
    responseHeaders :: Response -> ResponseHeaders
    """  #260 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #260 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #260 (line in Coconut source)
        while True:  #260 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #260 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #260 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #260 (line in Coconut source)
            if not _coconut_match_check_1:  #265 (line in Coconut source)
                if _coconut_match_args_len == 1:  #265 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #265 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, ResponseRaw):  #265 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is ResponseRaw and _coconut.len(_coconut_match_temp_3) == 2 else _coconut_match_data_fields(_coconut_match_temp_3, ResponseRaw, 'ResponseRaw', 2)  #265 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #265 (line in Coconut source)
                            _coconut_match_set_name_fallback = _coconut_match_temp_4[1]  #265 (line in Coconut source)
                            if not _coconut_match_kwargs:  #265 (line in Coconut source)
                                _coconut_match_check_1 = True  #265 (line in Coconut source)
                if _coconut_match_check_1:  #265 (line in Coconut source)
                    fallback = _coconut_match_set_name_fallback  #265 (line in Coconut source)

                    try:  #265 (line in Coconut source)
                        _coconut_tre_check_0 = responseHeaders is _coconut_recursive_func_1  #265 (line in Coconut source)
                    except _coconut.NameError:  #265 (line in Coconut source)
                        _coconut_tre_check_0 = False  #265 (line in Coconut source)
                    if _coconut_tre_check_0:  #265 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(fallback)  #265 (line in Coconut source)
                        continue  #265 (line in Coconut source)
                    else:  #265 (line in Coconut source)
                        return _coconut_tail_call_of(responseHeaders)(fallback)  #265 (line in Coconut source)


            if not _coconut_match_check_1:  #266 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("res" in _coconut_match_kwargs)):  #266 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("res")  #266 (line in Coconut source)
                    _coconut_match_set_name_res = _coconut_match_temp_5  #266 (line in Coconut source)
                    if not _coconut_match_kwargs:  #266 (line in Coconut source)
                        _coconut_match_check_1 = True  #266 (line in Coconut source)
                if _coconut_match_check_1:  #266 (line in Coconut source)
                    res = _coconut_match_set_name_res  #266 (line in Coconut source)

                    return T.cast(T.Any, res).headers  #266 (line in Coconut source)



            if _coconut_match_check_1 is False:  #260 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def responseHeaders', _coconut_match_args, _coconut_match_kwargs)  #260 (line in Coconut source)
            return None  #260 (line in Coconut source)

    _coconut_recursive_func_1 = responseHeaders  #260 (line in Coconut source)



if TYPE_CHECKING:  #269 (line in Coconut source)
    @_coconut_tco  #269 (line in Coconut source)
    def mapResponseHeaders(func: _coconut.typing.Callable[[ResponseHeaders], ResponseHeaders], res: Response) -> Response:  #269 (line in Coconut source)
        """
    mapResponseHeaders :: (ResponseHeaders -> ResponseHeaders) -> Response -> Response
    """  #269 (line in Coconut source)

        if _coconut.isinstance(res, ResponseRaw):  #274 (line in Coconut source)
            raw = res.raw  #274 (line in Coconut source)
            fallback = res.fallback  #274 (line in Coconut source)
            return ResponseRaw(  #274 (line in Coconut source)
                raw, mapResponseHeaders(func, fallback))  #275 (line in Coconut source)
        return T.cast(T.Any, res)._replace(  #277 (line in Coconut source)
            headers=_headers(func(responseHeaders(res))))  #278 (line in Coconut source)


else:  #269 (line in Coconut source)
    @_coconut_tco  #269 (line in Coconut source)
    @_coconut_match_params('0 func, res', {"func": '_coconut.typing.Callable[[ResponseHeaders], ResponseHeaders]', "res": 'Response', "return": 'Response'})  #269 (line in Coconut source)
    def mapResponseHeaders(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #269 (line in Coconut source)
        """
    mapResponseHeaders :: (ResponseHeaders -> ResponseHeaders) -> Response -> Response
    """  #269 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #269 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #269 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #269 (line in Coconut source)
        if not _coconut_match_check_2:  #274 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #274 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #274 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #274 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, ResponseRaw):  #274 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is ResponseRaw and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, ResponseRaw, 'ResponseRaw', 2)  #274 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #274 (line in Coconut source)
                        _coconut_match_set_name_raw = _coconut_match_temp_7[0]  #274 (line in Coconut source)
                        _coconut_match_set_name_fallback = _coconut_match_temp_7[1]  #274 (line in Coconut source)
                        if not _coconut_match_kwargs:  #274 (line in Coconut source)
                            _coconut_match_check_2 = True  #274 (line in Coconut source)
            if _coconut_match_check_2:  #274 (line in Coconut source)
                func = _coconut_match_set_name_func  #274 (line in Coconut source)
                raw = _coconut_match_set_name_raw  #274 (line in Coconut source)
                fallback = _coconut_match_set_name_fallback  #274 (line in Coconut source)

                return ResponseRaw(  #274 (line in Coconut source)
                    raw, mapResponseHeaders(func, fallback))  #275 (line in Coconut source)

        if not _coconut_match_check_2:  #277 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("res" in _coconut_match_kwargs)):  #277 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #277 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("res")  #277 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_8  #277 (line in Coconut source)
                _coconut_match_set_name_res = _coconut_match_temp_9  #277 (line in Coconut source)
                if not _coconut_match_kwargs:  #277 (line in Coconut source)
                    _coconut_match_check_2 = True  #277 (line in Coconut source)
            if _coconut_match_check_2:  #277 (line in Coconut source)
                func = _coconut_match_set_name_func  #277 (line in Coconut source)
                res = _coconut_match_set_name_res  #277 (line in Coconut source)

                return _coconut_tail_call_of(T.cast(T.Any, res)._replace)(  #277 (line in Coconut source)
                    headers=_headers(func(responseHeaders(res))))  #278 (line in Coconut source)



        if _coconut_match_check_2 is False:  #269 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapResponseHeaders', _coconut_match_args, _coconut_match_kwargs)  #269 (line in Coconut source)




if TYPE_CHECKING:  #282 (line in Coconut source)
    @_coconut_tco  #282 (line in Coconut source)
    def mapResponseStatus(func: _coconut.typing.Callable[[Status], Status], res: Response) -> Response:  #282 (line in Coconut source)
        """
    mapResponseStatus :: (Status -> Status) -> Response -> Response
    """  #282 (line in Coconut source)

        if _coconut.isinstance(res, ResponseRaw):  #287 (line in Coconut source)
            raw = res.raw  #287 (line in Coconut source)
            fallback = res.fallback  #287 (line in Coconut source)
            return ResponseRaw(  #287 (line in Coconut source)
                raw, mapResponseStatus(func, fallback))  #288 (line in Coconut source)
        return T.cast(T.Any, res)._replace(status=func(responseStatus(res)))  #290 (line in Coconut source)


else:  #282 (line in Coconut source)
    @_coconut_tco  #282 (line in Coconut source)
    @_coconut_match_params('0 func, res', {"func": '_coconut.typing.Callable[[Status], Status]', "res": 'Response', "return": 'Response'})  #282 (line in Coconut source)
    def mapResponseStatus(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #282 (line in Coconut source)
        """
    mapResponseStatus :: (Status -> Status) -> Response -> Response
    """  #282 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #282 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #282 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #282 (line in Coconut source)
        if not _coconut_match_check_3:  #287 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #287 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #287 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #287 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, ResponseRaw):  #287 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is ResponseRaw and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, ResponseRaw, 'ResponseRaw', 2)  #287 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #287 (line in Coconut source)
                        _coconut_match_set_name_raw = _coconut_match_temp_11[0]  #287 (line in Coconut source)
                        _coconut_match_set_name_fallback = _coconut_match_temp_11[1]  #287 (line in Coconut source)
                        if not _coconut_match_kwargs:  #287 (line in Coconut source)
                            _coconut_match_check_3 = True  #287 (line in Coconut source)
            if _coconut_match_check_3:  #287 (line in Coconut source)
                func = _coconut_match_set_name_func  #287 (line in Coconut source)
                raw = _coconut_match_set_name_raw  #287 (line in Coconut source)
                fallback = _coconut_match_set_name_fallback  #287 (line in Coconut source)

                return ResponseRaw(  #287 (line in Coconut source)
                    raw, mapResponseStatus(func, fallback))  #288 (line in Coconut source)

        if not _coconut_match_check_3:  #290 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("res" in _coconut_match_kwargs)):  #290 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #290 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("res")  #290 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_12  #290 (line in Coconut source)
                _coconut_match_set_name_res = _coconut_match_temp_13  #290 (line in Coconut source)
                if not _coconut_match_kwargs:  #290 (line in Coconut source)
                    _coconut_match_check_3 = True  #290 (line in Coconut source)
            if _coconut_match_check_3:  #290 (line in Coconut source)
                func = _coconut_match_set_name_func  #290 (line in Coconut source)
                res = _coconut_match_set_name_res  #290 (line in Coconut source)

                return _coconut_tail_call_of(T.cast(T.Any, res)._replace)(status=func(responseStatus(res)))  #290 (line in Coconut source)



        if _coconut_match_check_3 is False:  #282 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapResponseStatus', _coconut_match_args, _coconut_match_kwargs)  #282 (line in Coconut source)




def _pieces_of(path: str, part: Maybe[FilePart]) -> _coconut.typing.Iterable[bytes]:  #293 (line in Coconut source)
    """A file, or part of one, in pieces."""  #294 (line in Coconut source)
    with open(path, "rb") as f:  #295 (line in Coconut source)
        _coconut_case_match_to_0 = part  #296 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #297 (line in Coconut source)
        if TYPE_CHECKING:  #297 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #297 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #297 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #297 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #297 (line in Coconut source)
                _coconut_case_match_check_0 = True  #297 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #297 (line in Coconut source)
            yield from iter(lambda: f.read(65536), b"")  #298 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #299 (line in Coconut source)
            if TYPE_CHECKING:  #299 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #299 (line in Coconut source)
                _coconut_match_set_name_offset = _coconut_sentinel  #299 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_sentinel  #299 (line in Coconut source)
                offset = _coconut_sentinel  #299 (line in Coconut source)
                size = _coconut_sentinel  #299 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Just):  #299 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #299 (line in Coconut source)
                if _coconut_match_temp_15 is not None:  #299 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15[0]  #299 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, FilePart):  #299 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is FilePart and _coconut.len(_coconut_match_temp_16) == 3 else _coconut_match_data_fields(_coconut_match_temp_16, FilePart, 'FilePart', 3)  #299 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #299 (line in Coconut source)
                            _coconut_match_set_name_offset = _coconut_match_temp_17[0]  #299 (line in Coconut source)
                            _coconut_match_set_name_size = _coconut_match_temp_17[1]  #299 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #299 (line in Coconut source)
            if _coconut_case_match_check_0:  #299 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #299 (line in Coconut source)
                size = _coconut_match_set_name_size  #299 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #299 (line in Coconut source)
                f.seek(offset)  #300 (line in Coconut source)
                yield from unfold(  #301 (line in Coconut source)
                    lambda left: (piece, left - len(piece)) if left and (  #302 (line in Coconut source)
                        piece := f.read(min(left, 65536))  #303 (line in Coconut source)
                    ) else None,  #304 (line in Coconut source)
                    size)  #305 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #296 (line in Coconut source)
            if TYPE_CHECKING:  #296 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #296 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #296 (line in Coconut source)
                    _coconut.match_already_handled()  #296 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #296 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #296 (line in Coconut source)
                    _coconut_exhaustiveness_field_0 = _coconut.fields_of(Just)(_coconut_case_match_to_0)[0]  #296 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_0, FilePart):  #296 (line in Coconut source)
                        _coconut.match_already_handled()  #296 (line in Coconut source)
                    else:  #296 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #296 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #296 (line in Coconut source)
                else:  #296 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #296 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pieces_of)  #293 (line in Coconut source)


def _stream_file(path: str, part: Maybe[FilePart]) -> StreamingBody:  #309 (line in Coconut source)
    return lambda write, _flush: IO(  #310 (line in Coconut source)
        lambda: ident((),  #311 (line in Coconut source)
            side_effect=lambda _: (consume)((map)(_coconut_base_compose(write, (unIO, 0, False)), _pieces_of(path, part)))))  #313 (line in Coconut source)


#: type _WithBody = (StreamingBody -> IO a) -> IO a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stream_file)  #309 (line in Coconut source)


if TYPE_CHECKING:  #319 (line in Coconut source)
    _WithBody = _coconut.TypeAliasType("_WithBody", '_coconut.typing.Callable[[_coconut.typing.Callable[[StreamingBody], IO[T.Any]]], IO[T.Any]]')  # type: _coconut.typing.TypeAlias  #319 (line in Coconut source)
else:  #319 (line in Coconut source)
    _WithBody = _coconut_type_alias('_WithBody', '_coconut.typing.Callable[[_coconut.typing.Callable[[StreamingBody], IO[T.Any]]], IO[T.Any]]', _coconut.globals())  #319 (line in Coconut source)



if TYPE_CHECKING:  #322 (line in Coconut source)
    @_coconut_tco  #322 (line in Coconut source)
    def responseToStream(res: Response) -> (_coconut.typing.Tuple[Status, ResponseHeaders, _WithBody]):  #322 (line in Coconut source)
        """
    responseToStream :: Response -> (Status, ResponseHeaders, (StreamingBody -> IO a) -> IO a)
    -- any response as a stream, for middleware that changes bodies
    """  #322 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #322 (line in Coconut source)
            if _coconut.isinstance(res, ResponseStream) or _coconut.isinstance(res, ResponseFile) or _coconut.isinstance(res, ResponseBuilder) or _coconut.isinstance(res, ResponseRaw):  #322 (line in Coconut source)
                pass  #322 (line in Coconut source)
            else:  #322 (line in Coconut source)
                _coconut.match_must_be_total(res)  #322 (line in Coconut source)
        if _coconut.isinstance(res, ResponseStream):  #328 (line in Coconut source)
            _coconut_case_status_0 = res.status  #328 (line in Coconut source)
            _coconut_case_headers_0 = res.headers  #328 (line in Coconut source)
            body = res.body  #328 (line in Coconut source)
            return (_coconut_case_status_0, _coconut_case_headers_0, lambda use: use(body))  #328 (line in Coconut source)
        if _coconut.isinstance(res, ResponseFile):  #329 (line in Coconut source)
            _coconut_case_status_1 = res.status  #329 (line in Coconut source)
            _coconut_case_headers_1 = res.headers  #329 (line in Coconut source)
            path = res.path  #329 (line in Coconut source)
            part = res.part  #329 (line in Coconut source)
            return (_coconut_case_status_1, _coconut_case_headers_1, lambda use: use(_stream_file(path, part)))  #330 (line in Coconut source)
        if _coconut.isinstance(res, ResponseBuilder):  #332 (line in Coconut source)
            _coconut_case_status_2 = res.status  #332 (line in Coconut source)
            _coconut_case_headers_2 = res.headers  #332 (line in Coconut source)
            builder = res.builder  #332 (line in Coconut source)
            return (_coconut_case_status_2, _coconut_case_headers_2, lambda use: use(lambda write, _flush: write(builder)))  #333 (line in Coconut source)
        if _coconut.isinstance(res, ResponseRaw):  #335 (line in Coconut source)
            fallback = res.fallback  #335 (line in Coconut source)
            return responseToStream(fallback)  #335 (line in Coconut source)


# Middleware:


        raise _coconut.NotImplementedError  #322 (line in Coconut source)
else:  #322 (line in Coconut source)
    @_coconut_tco  #322 (line in Coconut source)
    @_coconut_match_params('1 res', {"res": 'Response', "return": '(_coconut.typing.Tuple[Status, ResponseHeaders, _WithBody])'})  #322 (line in Coconut source)
    def responseToStream(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #322 (line in Coconut source)
        """
    responseToStream :: Response -> (Status, ResponseHeaders, (StreamingBody -> IO a) -> IO a)
    -- any response as a stream, for middleware that changes bodies
    """  #322 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #322 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #322 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #322 (line in Coconut source)
        if not _coconut_match_check_4:  #328 (line in Coconut source)
            if _coconut_match_args_len == 1:  #328 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #328 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, ResponseStream):  #328 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is ResponseStream and _coconut.len(_coconut_match_temp_18) == 3 else _coconut_match_data_fields(_coconut_match_temp_18, ResponseStream, 'ResponseStream', 3)  #328 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #328 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_19[0]  #328 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_19[1]  #328 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_19[2]  #328 (line in Coconut source)
                        if not _coconut_match_kwargs:  #328 (line in Coconut source)
                            _coconut_match_check_4 = True  #328 (line in Coconut source)
            if _coconut_match_check_4:  #328 (line in Coconut source)
                status = _coconut_match_set_name_status  #328 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #328 (line in Coconut source)
                body = _coconut_match_set_name_body  #328 (line in Coconut source)

                return (status, headers, lambda use: use(body))  #328 (line in Coconut source)

        if not _coconut_match_check_4:  #329 (line in Coconut source)
            if _coconut_match_args_len == 1:  #329 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #329 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, ResponseFile):  #329 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is ResponseFile and _coconut.len(_coconut_match_temp_20) == 4 else _coconut_match_data_fields(_coconut_match_temp_20, ResponseFile, 'ResponseFile', 4)  #329 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #329 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_21[0]  #329 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_21[1]  #329 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_21[2]  #329 (line in Coconut source)
                        _coconut_match_set_name_part = _coconut_match_temp_21[3]  #329 (line in Coconut source)
                        if not _coconut_match_kwargs:  #329 (line in Coconut source)
                            _coconut_match_check_4 = True  #329 (line in Coconut source)
            if _coconut_match_check_4:  #329 (line in Coconut source)
                status = _coconut_match_set_name_status  #329 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #329 (line in Coconut source)
                path = _coconut_match_set_name_path  #329 (line in Coconut source)
                part = _coconut_match_set_name_part  #329 (line in Coconut source)

                return (status, headers, lambda use: use(_stream_file(path, part)))  #330 (line in Coconut source)

        if not _coconut_match_check_4:  #332 (line in Coconut source)
            if _coconut_match_args_len == 1:  #332 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #332 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, ResponseBuilder):  #332 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is ResponseBuilder and _coconut.len(_coconut_match_temp_22) == 3 else _coconut_match_data_fields(_coconut_match_temp_22, ResponseBuilder, 'ResponseBuilder', 3)  #332 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #332 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_23[0]  #332 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_23[1]  #332 (line in Coconut source)
                        _coconut_match_set_name_builder = _coconut_match_temp_23[2]  #332 (line in Coconut source)
                        if not _coconut_match_kwargs:  #332 (line in Coconut source)
                            _coconut_match_check_4 = True  #332 (line in Coconut source)
            if _coconut_match_check_4:  #332 (line in Coconut source)
                status = _coconut_match_set_name_status  #332 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #332 (line in Coconut source)
                builder = _coconut_match_set_name_builder  #332 (line in Coconut source)

                return (status, headers, lambda use: use(lambda write, _flush: write(builder)))  #333 (line in Coconut source)

        if not _coconut_match_check_4:  #335 (line in Coconut source)
            if _coconut_match_args_len == 1:  #335 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #335 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, ResponseRaw):  #335 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is ResponseRaw and _coconut.len(_coconut_match_temp_24) == 2 else _coconut_match_data_fields(_coconut_match_temp_24, ResponseRaw, 'ResponseRaw', 2)  #335 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #335 (line in Coconut source)
                        _coconut_match_set_name_fallback = _coconut_match_temp_25[1]  #335 (line in Coconut source)
                        if not _coconut_match_kwargs:  #335 (line in Coconut source)
                            _coconut_match_check_4 = True  #335 (line in Coconut source)
            if _coconut_match_check_4:  #335 (line in Coconut source)
                fallback = _coconut_match_set_name_fallback  #335 (line in Coconut source)

                return _coconut_tail_call_of(responseToStream)(fallback)  #335 (line in Coconut source)






        if _coconut_match_check_4 is False:  #322 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def responseToStream', _coconut_match_args, _coconut_match_kwargs)  #322 (line in Coconut source)




def ifRequest(pred: _coconut.typing.Callable[[Request], bool], middleware: Middleware) -> Middleware:  #341 (line in Coconut source)
    """
    ifRequest :: (Request -> Bool) -> Middleware -> Middleware
    -- only for some requests
    """  #345 (line in Coconut source)
    return lambda app: lambda req, respond: (middleware(app) if pred(req) else app)(req, respond)  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifRequest)  #341 (line in Coconut source)


def modifyRequest(func: _coconut.typing.Callable[[Request], Request]) -> Middleware:  #349 (line in Coconut source)
    """
    modifyRequest :: (Request -> Request) -> Middleware
    """  #352 (line in Coconut source)
    return lambda app: lambda req, respond: app(func(req), respond)  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyRequest)  #349 (line in Coconut source)


def modifyResponse(func: _coconut.typing.Callable[[Response], Response]) -> Middleware:  #356 (line in Coconut source)
    """
    modifyResponse :: (Response -> Response) -> Middleware
    """  #359 (line in Coconut source)
    return lambda app: lambda req, respond: app(req, _coconut_base_compose(func, (respond, 0, False)))  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyResponse)  #356 (line in Coconut source)


__all__ = [  #363 (line in Coconut source)
    "StreamingBody",  #364 (line in Coconut source)
    "Application",  #365 (line in Coconut source)
    "Middleware",  #366 (line in Coconut source)
    "ChunkedBody",  #367 (line in Coconut source)
    "KnownLength",  #368 (line in Coconut source)
    "ResponseFile",  #369 (line in Coconut source)
    "ResponseBuilder",  #370 (line in Coconut source)
    "ResponseStream",  #371 (line in Coconut source)
    "ResponseRaw",  #372 (line in Coconut source)
    "Request",  #373 (line in Coconut source)
    "RequestBodyLength",  #374 (line in Coconut source)
    "SockAddr",  #375 (line in Coconut source)
    "defaultRequest",  #376 (line in Coconut source)
    "getRequestBodyChunk",  #377 (line in Coconut source)
    "setRequestBodyChunks",  #378 (line in Coconut source)
    "consumeRequestBodyStrict",  #379 (line in Coconut source)
    "strictRequestBody",  #380 (line in Coconut source)
    "consumeRequestBodyLazy",  #381 (line in Coconut source)
    "lazyRequestBody",  #382 (line in Coconut source)
    "mapRequestHeaders",  #383 (line in Coconut source)
    "FilePart",  #384 (line in Coconut source)
    "Response",  #385 (line in Coconut source)
    "ResponseReceived",  #386 (line in Coconut source)
    "responseFile",  #387 (line in Coconut source)
    "responseBuilder",  #388 (line in Coconut source)
    "responseLBS",  #389 (line in Coconut source)
    "responseStream",  #390 (line in Coconut source)
    "responseRaw",  #391 (line in Coconut source)
    "responseStatus",  #392 (line in Coconut source)
    "responseHeaders",  #393 (line in Coconut source)
    "mapResponseHeaders",  #394 (line in Coconut source)
    "mapResponseStatus",  #395 (line in Coconut source)
    "responseToStream",  #396 (line in Coconut source)
    "ifRequest",  #397 (line in Coconut source)
    "modifyRequest",  #398 (line in Coconut source)
    "modifyResponse"]  #399 (line in Coconut source)
