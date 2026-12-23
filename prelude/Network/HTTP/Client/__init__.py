#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x62150e54

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../prelude-source/Network/HTTP/Client/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HTTP.Client (the http-client package): making HTTP requests, with a
Manager that keeps connections open to use again.

    @do
    async def main() -> IO[Unit]:
        manager = await newTlsManager      # from Network.HTTP.Client.TLS, for https
        req = parseRequest_("http://httpbin.org/post")._replace(method=b"POST", requestBody=RequestBodyBS(b"hi"))
        res = await httpLbs(req, manager)
        return print((res.responseStatus.statusCode, res.responseBody))

Network.HTTP.Simple is easier to use for most things. withResponse gives the
body in pieces, as they arrive:

    withResponse(req, manager, res => brRead(res.responseBody) >>= print)

Any response is a result, even a 404 (use parseUrlThrow, or
setRequestCheckStatus, for a request that throws an HttpExceptionRequest for
those). Cookies are kept between the requests of a chain of redirects, and
to go on using them, make the next request's cookieJar
Just(res.responseCookieJar).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



import os as _os  #24 (line in Coconut source)
import socket as _socket  #25 (line in Coconut source)
import ssl as _ssl  #26 (line in Coconut source)
import threading as _threading  #27 (line in Coconut source)
import time as _time  #28 (line in Coconut source)
if TYPE_CHECKING:  #29 (line in Coconut source)
    import typing as T  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    try:  #29 (line in Coconut source)
        T = _coconut.typing  #29 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #29 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #29 (line in Coconut source)
import urllib.request as _urllib  #30 (line in Coconut source)
import zlib as _zlib  #31 (line in Coconut source)

from prelude.base.classes import bind  #33 (line in Coconut source)
from prelude.base.classes import pure  #33 (line in Coconut source)
from prelude.base.classes import fmap  #33 (line in Coconut source)
from prelude.base.io import IO  #34 (line in Coconut source)
from prelude.base.io import unIO  #34 (line in Coconut source)
from prelude.base.masking import _masked  #35 (line in Coconut source)
from prelude.base.show import show  #36 (line in Coconut source)
from prelude.base.types import Either  #37 (line in Coconut source)
from prelude.base.types import Just  #37 (line in Coconut source)
from prelude.base.types import Left  #37 (line in Coconut source)
from prelude.base.types import Maybe  #37 (line in Coconut source)
from prelude.base.types import Nothing  #37 (line in Coconut source)
from prelude.base.types import Right  #37 (line in Coconut source)
from prelude.base.types import Unit  #37 (line in Coconut source)
from prelude.base.types import either  #37 (line in Coconut source)
from prelude.base.types import maybe  #37 (line in Coconut source)
from prelude.base.types import nothing  #37 (line in Coconut source)
import prelude.base.http1 as _H  #38 (line in Coconut source)
from prelude.Control.Exception import bracket  #39 (line in Coconut source)
from prelude.Control.Exception import throw  #39 (line in Coconut source)
from prelude.Control.Monad.Catch import throwM  #40 (line in Coconut source)
from prelude.Data.ByteString.Builder import toLazyByteString  #41 (line in Coconut source)
from prelude.Data.List import lookup  #42 (line in Coconut source)
from prelude.Data.List import nubBy  #42 (line in Coconut source)
from prelude.Data.Time.Clock import getCurrentTime  #43 (line in Coconut source)
from prelude.Network.HTTP.Client.Cookies import evictExpiredCookies  #44 (line in Coconut source)
from prelude.Network.HTTP.Client.Cookies import insertCookiesIntoRequest  #44 (line in Coconut source)
from prelude.Network.HTTP.Client.Cookies import updateCookieJar  #44 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import BodyReader  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import ConnectionClosed  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import ConnectionFailure  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import ConnectionTimeout  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import Cookie  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import CookieJar  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import GivesPopper  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import HttpException  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import HttpExceptionContent  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import HttpExceptionRequest  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import HttpZlibException  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import IncompleteHeaders  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import InternalException  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import InvalidChunkHeaders  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import InvalidHeader  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import InvalidRequestHeader  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import InvalidStatusLine  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import InvalidUrlException  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import NeedsPopper  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import NoResponseDataReceived  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import OverlongHeaders  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import Popper  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import Proxy  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import ProxyConnectException  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import Request  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import RequestBody  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import RequestBodyBS  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import RequestBodyBuilder  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import RequestBodyIO  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import RequestBodyLBS  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import RequestBodyStream  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import RequestBodyStreamChunked  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import Response  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import ResponseBodyTooShort  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import ResponseClose  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import ResponseTimeout  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import ResponseTimeoutDefault  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import ResponseTimeoutException  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import ResponseTimeoutMicro  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import ResponseTimeoutNone  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import StatusCodeException  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import TlsNotSupported  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import TooManyHeaderFields  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import TooManyRedirects  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import WrongRequestBodyStreamSize  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import alwaysDecompress  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import browserDecompress  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import equalCookie  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import equivCookie  # NOQA (re-exported)  #49 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #100 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _header_name  #100 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _to_bytes  #100 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _to_header  #100 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hAcceptEncoding  #100 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hAuthorization  #100 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentEncoding  #100 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentLength  #100 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentType  #100 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hHost  #100 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hLocation  #100 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hProxyAuthorization  #100 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hTransferEncoding  #100 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import Status  #115 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import statusIsSuccessful  #115 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import PartialEscapeQuery  #116 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import Query  #116 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import SimpleQuery  #116 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import renderQuery  #116 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import renderQueryPartialEscape  #116 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import renderSimpleQuery  #116 (line in Coconut source)
from prelude.Network.HTTP.Types.Version import HttpVersion  #124 (line in Coconut source)
from prelude.Network.HTTP.Types.Version import http10  #124 (line in Coconut source)
from prelude.Network.URI import URI  #125 (line in Coconut source)
from prelude.Network.URI import URIAuth  #125 (line in Coconut source)
from prelude.Network.URI import escapeURIString  #125 (line in Coconut source)
from prelude.Network.URI import isAllowedInURI  #125 (line in Coconut source)
from prelude.Network.URI import parseURI  #125 (line in Coconut source)
from prelude.Network.URI import parseURIReference  #125 (line in Coconut source)
from prelude.Network.URI import relativeTo  #125 (line in Coconut source)
from prelude.Network.URI import unEscapeString  #125 (line in Coconut source)
import prelude.Data.ByteString.Base64 as _Base64  #135 (line in Coconut source)


# Making requests:

#: defaultRequest :: Request
#: -- a GET of http://localhost/
defaultRequest: Request = Request()  #142 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #142 (line in Coconut source)


def _basic(user: _coconut.typing.Union[bytes, str], password: _coconut.typing.Union[bytes, str]) -> bytes:  #145 (line in Coconut source)
    return b"Basic " + _Base64.encode(_to_bytes(user) + b":" + _to_bytes(password))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_basic)  #145 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def _add_header(name: T.Any, value: bytes, req: Request) -> Request:  #149 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(  #149 (line in Coconut source)
        requestHeaders=[(_header_name(name), value), *req.requestHeaders])  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_header)  #149 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def _replace_header(name: T.Any, value: bytes, req: Request) -> Request:  #154 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(  #154 (line in Coconut source)
        requestHeaders=[(name, value), *((other, old) for other, old in req.requestHeaders if other != name)])  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replace_header)  #154 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def applyBasicAuth(user: _coconut.typing.Union[bytes, str], password: _coconut.typing.Union[bytes, str], req: Request) -> Request:  #159 (line in Coconut source)
    """
    applyBasicAuth :: ByteString -> ByteString -> Request -> Request
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(_add_header)(hAuthorization, _basic(user, password), req)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyBasicAuth)  #159 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def applyBasicProxyAuth(user: _coconut.typing.Union[bytes, str], password: _coconut.typing.Union[bytes, str], req: Request) -> Request:  #166 (line in Coconut source)
    """
    applyBasicProxyAuth :: ByteString -> ByteString -> Request -> Request
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(_add_header)(hProxyAuthorization, _basic(user, password), req)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyBasicProxyAuth)  #166 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def applyBearerAuth(token: _coconut.typing.Union[bytes, str], req: Request) -> Request:  #173 (line in Coconut source)
    """
    applyBearerAuth :: ByteString -> Request -> Request
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(_add_header)(hAuthorization, b"Bearer " + _to_bytes(token), req)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyBearerAuth)  #173 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def urlEncodedBody(form: SimpleQuery, req: Request) -> Request:  #180 (line in Coconut source)
    """
    urlEncodedBody :: [(ByteString, ByteString)] -> Request -> Request
    -- a POST of what's in a form
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(_replace_header(hContentType, b"application/x-www-form-urlencoded", req)._replace)(  #185 (line in Coconut source)
        method=b"POST",  #186 (line in Coconut source)
        requestBody=RequestBodyLBS(renderSimpleQuery(False, [_to_pair(pair) for pair in form])))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlEncodedBody)  #180 (line in Coconut source)


def _to_pair(pair: T.Any) -> (_coconut.typing.Tuple[bytes, bytes]):  #191 (line in Coconut source)
    return (_to_bytes(pair[0]), _to_bytes(pair[1]))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_pair)  #191 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def setQueryString(query: Query, req: Request) -> Request:  #194 (line in Coconut source)
    """
    setQueryString :: [(ByteString, Maybe ByteString)] -> Request -> Request
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(queryString=renderQuery(True, query))  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setQueryString)  #194 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def setQueryStringPartialEscape(query: PartialEscapeQuery, req: Request) -> Request:  #201 (line in Coconut source)
    """
    setQueryStringPartialEscape :: [(ByteString, [EscapeItem])] -> Request -> Request
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(queryString=renderQueryPartialEscape(True, query))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setQueryStringPartialEscape)  #201 (line in Coconut source)


_PORTS: frozendict[bool, int] = frozendict({False: 80, True: 443})  #208 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #208 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def getUri(req: Request) -> URI:  #211 (line in Coconut source)
    """
    getUri :: Request -> URI
    """  #214 (line in Coconut source)
    _coconut_where_query_0 = req.queryString.decode("latin-1")  #222 (line in Coconut source)


    return _coconut_tail_call_of(URI)(  #215 (line in Coconut source)
        "https:" if req.secure else "http:",  #216 (line in Coconut source)
        Just(URIAuth("", req.host.decode("latin-1"), "" if req.port == _PORTS[req.secure] else f":{req.port}")),  #217 (line in Coconut source)
        req.path.decode("latin-1"),  #218 (line in Coconut source)
        "?" + _coconut_where_query_0 if _coconut_where_query_0 and not _coconut_where_query_0.startswith("?") else _coconut_where_query_0,  #219 (line in Coconut source)
        "")  #220 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getUri)  #211 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def _set_uri(req: Request, uri: URI) -> Either[str, Request]:  #225 (line in Coconut source)
    """The request, going to the URI, or what's wrong with that."""  #226 (line in Coconut source)
    secure = uri.uriScheme.lower() == "https:"  #227 (line in Coconut source)
    _coconut_case_match_to_0 = uri.uriAuthority  #228 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #229 (line in Coconut source)
    if TYPE_CHECKING:  #229 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #229 (line in Coconut source)
    _coconut_case_match_check_0 = True  #229 (line in Coconut source)
    if _coconut_case_match_check_0 and not (uri.uriScheme.lower() not in ("http:", "https:")):  #229 (line in Coconut source)
        _coconut_case_match_check_0 = False  #229 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #229 (line in Coconut source)
        if TYPE_CHECKING:  #229 (line in Coconut source)
            assert uri.uriScheme.lower() not in ("http:", "https:")  #229 (line in Coconut source)
        return _coconut_tail_call_of(Left)("Invalid scheme")  #229 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #230 (line in Coconut source)
        if TYPE_CHECKING:  #230 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #230 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #230 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #230 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #230 (line in Coconut source)
                _coconut_case_match_check_0 = True  #230 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #230 (line in Coconut source)
            return _coconut_tail_call_of(Left)("URL must be absolute")  #230 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #231 (line in Coconut source)
        if TYPE_CHECKING:  #231 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #231 (line in Coconut source)
            _coconut_match_set_name_auth = _coconut_sentinel  #231 (line in Coconut source)
            auth = _coconut_sentinel  #231 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #231 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #231 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #231 (line in Coconut source)
                _coconut_match_set_name_auth = _coconut_match_temp_1[0]  #231 (line in Coconut source)
                _coconut_case_match_check_0 = True  #231 (line in Coconut source)
        if _coconut_case_match_check_0:  #231 (line in Coconut source)
            auth = _coconut_match_set_name_auth  #231 (line in Coconut source)
        if _coconut_case_match_check_0 and not (not (auth.uriPort[1:] or "0").isdigit()):  #231 (line in Coconut source)
            _coconut_case_match_check_0 = False  #231 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #231 (line in Coconut source)
            if TYPE_CHECKING:  #231 (line in Coconut source)
                assert not (auth.uriPort[1:] or "0").isdigit()  #231 (line in Coconut source)
            return _coconut_tail_call_of(Left)("Invalid port")  #231 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #232 (line in Coconut source)
        if TYPE_CHECKING:  #232 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #232 (line in Coconut source)
            _coconut_match_set_name_auth = _coconut_sentinel  #232 (line in Coconut source)
            auth = _coconut_sentinel  #232 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #232 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #232 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #232 (line in Coconut source)
                _coconut_match_set_name_auth = _coconut_match_temp_2[0]  #232 (line in Coconut source)
                _coconut_case_match_check_0 = True  #232 (line in Coconut source)
        if _coconut_case_match_check_0:  #232 (line in Coconut source)
            auth = _coconut_match_set_name_auth  #232 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #232 (line in Coconut source)
            return _coconut_tail_call_of(Right)(_with_user_info(auth.uriUserInfo, req._replace(  #232 (line in Coconut source)
                host=auth.uriRegName.encode("latin-1"),  #233 (line in Coconut source)
                port=int(auth.uriPort[1:]) if auth.uriPort[1:] else _PORTS[secure],  #234 (line in Coconut source)
                secure=secure,  #235 (line in Coconut source)
                path=uri.uriPath.encode("latin-1") or b"/",  #236 (line in Coconut source)
                queryString=uri.uriQuery.encode("latin-1"))))  #237 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #228 (line in Coconut source)
        if TYPE_CHECKING:  #228 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #228 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #228 (line in Coconut source)
                _coconut.match_already_handled()  #228 (line in Coconut source)
            else:  #228 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #228 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #228 (line in Coconut source)

    raise _coconut_MatchError('match uri.uriAuthority:', _coconut_case_match_to_0)  #228 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_uri)  #225 (line in Coconut source)


if TYPE_CHECKING:  #241 (line in Coconut source)
    @_coconut_tco  #241 (line in Coconut source)
    def _with_user_info(info: str, req: Request) -> Request:  #241 (line in Coconut source)

        if ":" in info:  #243 (line in Coconut source)
            user, _colon, password = info.rstrip("@").partition(":")  #244 (line in Coconut source)
            return applyBasicAuth(unEscapeString(user), unEscapeString(password), req)  #245 (line in Coconut source)
        return req  #246 (line in Coconut source)


else:  #241 (line in Coconut source)
    @_coconut_tco  #241 (line in Coconut source)
    @_coconut_match_params('0 info, req', {"info": 'str', "req": 'Request', "return": 'Request'})  #242 (line in Coconut source)
    def _with_user_info(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #241 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #241 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #241 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #241 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #241 (line in Coconut source)
        if not _coconut_match_check_0:  #243 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #243 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("info" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #243 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("info")  #243 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #243 (line in Coconut source)
                _coconut_match_set_name_info = _coconut_match_temp_3  #243 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_temp_4  #243 (line in Coconut source)
                if not _coconut_match_kwargs:  #243 (line in Coconut source)
                    _coconut_match_check_0 = True  #243 (line in Coconut source)
            if _coconut_match_check_0:  #243 (line in Coconut source)
                info = _coconut_match_set_name_info  #243 (line in Coconut source)
                req = _coconut_match_set_name_req  #243 (line in Coconut source)
                if ":" in info:  #243 (line in Coconut source)

                    user, _colon, password = info.rstrip("@").partition(":")  #244 (line in Coconut source)
                    return _coconut_tail_call_of(applyBasicAuth)(unEscapeString(user), unEscapeString(password), req)  #245 (line in Coconut source)
                else:  #243 (line in Coconut source)
                    _coconut_match_check_0 = False  #243 (line in Coconut source)

        if not _coconut_match_check_0:  #246 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #246 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #246 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #246 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_temp_5  #246 (line in Coconut source)
                if not _coconut_match_kwargs:  #246 (line in Coconut source)
                    _coconut_match_check_0 = True  #246 (line in Coconut source)
            if _coconut_match_check_0:  #246 (line in Coconut source)
                req = _coconut_match_set_name_req  #246 (line in Coconut source)

                return req  #246 (line in Coconut source)



        if _coconut_match_check_0 is False:  #241 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_user_info:', _coconut_match_args, _coconut_match_kwargs)  #241 (line in Coconut source)




@_coconut_tco  #249 (line in Coconut source)
def _parse_request(url: str) -> Either[InvalidUrlException, Request]:  #249 (line in Coconut source)
    first, space, rest = url.partition(" ")  #250 (line in Coconut source)
    has_method = space and first.isalpha() and first.isupper() and first.isascii()  #251 (line in Coconut source)
    location = rest if has_method else url  #252 (line in Coconut source)
    start = defaultRequest._replace(method=first.encode()) if has_method else defaultRequest  #253 (line in Coconut source)
    _coconut_case_match_to_1 = parseURI(escapeURIString(isAllowedInURI, location))  #254 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #255 (line in Coconut source)
    if TYPE_CHECKING:  #255 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #255 (line in Coconut source)
        _coconut_match_set_name_uri = _coconut_sentinel  #255 (line in Coconut source)
        uri = _coconut_sentinel  #255 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #255 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #255 (line in Coconut source)
        if _coconut_match_temp_6 is not None:  #255 (line in Coconut source)
            _coconut_match_set_name_uri = _coconut_match_temp_6[0]  #255 (line in Coconut source)
            _coconut_case_match_check_1 = True  #255 (line in Coconut source)
    if _coconut_case_match_check_1:  #255 (line in Coconut source)
        uri = _coconut_match_set_name_uri  #255 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #255 (line in Coconut source)
        return _coconut_tail_call_of(either)(lambda reason: Left(InvalidUrlException(show(uri), reason)), Right, _set_uri(start, uri))  #255 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #256 (line in Coconut source)
        if TYPE_CHECKING:  #256 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #256 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #256 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #256 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #256 (line in Coconut source)
                _coconut_case_match_check_1 = True  #256 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #256 (line in Coconut source)
            return _coconut_tail_call_of(Left)(InvalidUrlException(location, "Invalid URL"))  #256 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #254 (line in Coconut source)
        if TYPE_CHECKING:  #254 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #254 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #254 (line in Coconut source)
                _coconut.match_already_handled()  #254 (line in Coconut source)
            else:  #254 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #254 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #254 (line in Coconut source)

    raise _coconut_MatchError('match parseURI(escapeURIString(isAllowedInURI, location)):', _coconut_case_match_to_1)  #254 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_request)  #249 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def parseRequest(url: str) -> T.Any:  #259 (line in Coconut source)
    """
    parseRequest :: MonadThrow m => String -> m Request
    -- such as parseRequest("http://a.com"), or parseRequest("POST http://a.com")
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(either)(throwM, pure, _parse_request(url))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRequest)  #259 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def parseRequest_(url: str) -> Request:  #267 (line in Coconut source)
    """
    parseRequest_ :: String -> Request
    -- raises an InvalidUrlException if it isn't valid
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(either)(throw, ident, _parse_request(url))  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRequest_)  #267 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def parseUrlThrow(url: str) -> T.Any:  #275 (line in Coconut source)
    """
    parseUrlThrow :: MonadThrow m => String -> m Request
    -- like parseRequest, for a request that throws unless the response's
    --  status is a 200
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of(either)(throwM, _coconut_base_compose(setRequestCheckStatus, (pure, 0, False)), _parse_request(url))  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseUrlThrow)  #275 (line in Coconut source)


parseUrl = parseUrlThrow  #284 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def requestFromURI(uri: URI) -> T.Any:  #287 (line in Coconut source)
    """
    requestFromURI :: MonadThrow m => URI -> m Request
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(either)(lambda reason: throwM(InvalidUrlException(show(uri), reason)), pure, _set_uri(defaultRequest, uri))  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requestFromURI)  #287 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def requestFromURI_(uri: URI) -> Request:  #294 (line in Coconut source)
    """
    requestFromURI_ :: URI -> Request
    """  #297 (line in Coconut source)
    return _coconut_tail_call_of(either)(lambda reason: throw(InvalidUrlException(show(uri), reason)), ident, _set_uri(defaultRequest, uri))  #298 (line in Coconut source)


# Checking responses:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requestFromURI_)  #294 (line in Coconut source)


@_coconut_tco  #304 (line in Coconut source)
def throwErrorStatusCodes(req: Request, res: Response[BodyReader]) -> IO[Unit]:  #304 (line in Coconut source)
    """
    throwErrorStatusCodes :: MonadIO m => Request -> Response BodyReader -> m ()
    -- throws a StatusCodeException, with the start of the body, unless the
    --  status is one of success
    """  #309 (line in Coconut source)
    if statusIsSuccessful(res.responseStatus):  #310 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(())  #310 (line in Coconut source)
    return _coconut_tail_call_of((bind))(brReadSome(res.responseBody, 1024), (lambda start: (  #310 (line in Coconut source)
        _throw_later(HttpExceptionRequest(req, StatusCodeException(fmap(const(()), res), start))))))  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwErrorStatusCodes)  #304 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def _throw_later(exc: BaseException) -> IO[T.Any]:  #315 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: throw(exc))  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throw_later)  #315 (line in Coconut source)


@_coconut_tco  #318 (line in Coconut source)
def setRequestCheckStatus(req: Request) -> Request:  #318 (line in Coconut source)
    """
    setRequestCheckStatus :: Request -> Request
    -- throws for a response that isn't a success
    """  #322 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(checkResponse=throwErrorStatusCodes)  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestCheckStatus)  #318 (line in Coconut source)


@_coconut_tco  #326 (line in Coconut source)
def setRequestIgnoreStatus(req: Request) -> Request:  #326 (line in Coconut source)
    """
    setRequestIgnoreStatus :: Request -> Request
    -- doesn't throw, whatever the status (the default)
    """  #330 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(checkResponse=defaultRequest.checkResponse)  #331 (line in Coconut source)


# Timeouts:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestIgnoreStatus)  #326 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def responseTimeoutMicro(microseconds: int) -> ResponseTimeout:  #337 (line in Coconut source)
    """
    responseTimeoutMicro :: Int -> ResponseTimeout
    """  #340 (line in Coconut source)
    return _coconut_tail_call_of(ResponseTimeoutMicro)(microseconds)  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseTimeoutMicro)  #337 (line in Coconut source)


responseTimeoutNone: ResponseTimeout = ResponseTimeoutNone()  #344 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #344 (line in Coconut source)
responseTimeoutDefault: ResponseTimeout = ResponseTimeoutDefault()  #345 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #345 (line in Coconut source)


if TYPE_CHECKING:  #348 (line in Coconut source)
    @_coconut_tco  #348 (line in Coconut source)
    def _seconds(timeout: ResponseTimeout, default: ResponseTimeout) -> _coconut.typing.Optional[float]:  #348 (line in Coconut source)
        """How many seconds to wait, given the manager's timeout, or None for forever."""  #348 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, ResponseTimeoutMicro, 'ResponseTimeoutMicro', 1)  # type: _coconut_matched_fields  #351 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, ResponseTimeoutNone, 'ResponseTimeoutNone', 0)  # type: _coconut_matched_fields  #352 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, ResponseTimeoutDefault, 'ResponseTimeoutDefault', 0)  # type: _coconut_matched_fields  #353 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, ResponseTimeoutDefault, 'ResponseTimeoutDefault', 0)  # type: _coconut_matched_fields  #354 (line in Coconut source)
        if _coconut.isinstance(timeout, ResponseTimeoutMicro):  #351 (line in Coconut source)
            microseconds = _coconut.fields_of(ResponseTimeoutMicro)(timeout)[0]  #351 (line in Coconut source)
            return microseconds / 10**6  #351 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(ResponseTimeoutNone, _coconut.typing.cast(ResponseTimeoutNone, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #352 (line in Coconut source)
        if _coconut.is_instance(timeout, _coconut_case_instance_0):  #352 (line in Coconut source)
            return None  #352 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(ResponseTimeoutDefault, _coconut.typing.cast(ResponseTimeoutDefault, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #353 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(ResponseTimeoutDefault, _coconut.typing.cast(ResponseTimeoutDefault, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #353 (line in Coconut source)
        if _coconut.is_instance(timeout, _coconut_case_instance_1) and _coconut.is_instance(default, _coconut_case_instance_2):  #353 (line in Coconut source)
            return 30  #353 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(ResponseTimeoutDefault, _coconut.typing.cast(ResponseTimeoutDefault, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #354 (line in Coconut source)
        if _coconut.is_instance(timeout, _coconut_case_instance_3):  #354 (line in Coconut source)
            _coconut_case_default_0 = _coconut_sentinel  #354 (line in Coconut source)
            return _seconds(_coconut_case_default_0, ResponseTimeoutDefault())  #354 (line in Coconut source)


# Proxies:

        raise _coconut.NotImplementedError  #348 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(timeout: ResponseTimeout, default: ResponseTimeout) -> None:  #348 (line in Coconut source)
        if _coconut.isinstance(timeout, _coconut.unhandled_data_type(ResponseTimeoutMicro, 1)[0] or ResponseTimeoutMicro) or _coconut.isinstance(timeout, _coconut.unhandled_data_type(ResponseTimeoutNone, 0)[0] or ResponseTimeoutNone) or _coconut.isinstance(timeout, _coconut.unhandled_data_type(ResponseTimeoutDefault, 0)[0] or ResponseTimeoutDefault):  #348 (line in Coconut source)
            pass  #348 (line in Coconut source)
        else:  #348 (line in Coconut source)
            _coconut.match_must_be_total(timeout)  #348 (line in Coconut source)

else:  #348 (line in Coconut source)
    @_coconut_tco  #348 (line in Coconut source)
    @_coconut_match_params('1 timeout, default', {"timeout": 'ResponseTimeout', "default": 'ResponseTimeout', "return": '_coconut.typing.Optional[float]'})  #349 (line in Coconut source)
    def _seconds(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #348 (line in Coconut source)
        """How many seconds to wait, given the manager's timeout, or None for forever."""  #348 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #348 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #348 (line in Coconut source)
        while True:  #348 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #348 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #348 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #348 (line in Coconut source)
            if not _coconut_match_check_1:  #351 (line in Coconut source)
                if _coconut_match_args_len == 2:  #351 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #351 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, ResponseTimeoutMicro):  #351 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, ResponseTimeoutMicro, 'ResponseTimeoutMicro', 1)  # type: _coconut_matched_fields  #351 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #351 (line in Coconut source)
                            _coconut_match_set_name_microseconds = _coconut_match_temp_9[0]  #351 (line in Coconut source)
                            if not _coconut_match_kwargs:  #351 (line in Coconut source)
                                _coconut_match_check_1 = True  #351 (line in Coconut source)
                if _coconut_match_check_1:  #351 (line in Coconut source)
                    microseconds = _coconut_match_set_name_microseconds  #351 (line in Coconut source)

                    return microseconds / 10**6  #351 (line in Coconut source)

            if not _coconut_match_check_1:  #352 (line in Coconut source)
                if _coconut_match_args_len == 2:  #352 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #352 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, ResponseTimeoutNone):  #352 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, ResponseTimeoutNone, 'ResponseTimeoutNone', 0)  # type: _coconut_matched_fields  #352 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #352 (line in Coconut source)
                            if not _coconut_match_kwargs:  #352 (line in Coconut source)
                                _coconut_match_check_1 = True  #352 (line in Coconut source)
                if _coconut_match_check_1:  #352 (line in Coconut source)

                    return None  #352 (line in Coconut source)

            if not _coconut_match_check_1:  #353 (line in Coconut source)
                if _coconut_match_args_len == 2:  #353 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #353 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1]  #353 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_12, ResponseTimeoutDefault)) and (_coconut.isinstance(_coconut_match_temp_13, ResponseTimeoutDefault)):  #353 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, ResponseTimeoutDefault, 'ResponseTimeoutDefault', 0)  # type: _coconut_matched_fields  #353 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_13, ResponseTimeoutDefault, 'ResponseTimeoutDefault', 0)  # type: _coconut_matched_fields  #353 (line in Coconut source)
                        if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_15 is not None):  #353 (line in Coconut source)
                            if not _coconut_match_kwargs:  #353 (line in Coconut source)
                                _coconut_match_check_1 = True  #353 (line in Coconut source)
                if _coconut_match_check_1:  #353 (line in Coconut source)

                    return 30  #353 (line in Coconut source)

            if not _coconut_match_check_1:  #354 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("default" in _coconut_match_kwargs)):  #354 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #354 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("default")  #354 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, ResponseTimeoutDefault):  #354 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_16, ResponseTimeoutDefault, 'ResponseTimeoutDefault', 0)  # type: _coconut_matched_fields  #354 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_17  #354 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #354 (line in Coconut source)
                            if not _coconut_match_kwargs:  #354 (line in Coconut source)
                                _coconut_match_check_1 = True  #354 (line in Coconut source)
                if _coconut_match_check_1:  #354 (line in Coconut source)
                    default = _coconut_match_set_name_default  #354 (line in Coconut source)

                    try:  #354 (line in Coconut source)
                        _coconut_tre_check_0 = _seconds is _coconut_recursive_func_0  #354 (line in Coconut source)
                    except _coconut.NameError:  #354 (line in Coconut source)
                        _coconut_tre_check_0 = False  #354 (line in Coconut source)
                    if _coconut_tre_check_0:  #354 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(default, ResponseTimeoutDefault())  #354 (line in Coconut source)
                        continue  #354 (line in Coconut source)
                    else:  #354 (line in Coconut source)
                        return _coconut_tail_call_of(_seconds)(default, ResponseTimeoutDefault())  #354 (line in Coconut source)






            if _coconut_match_check_1 is False:  #348 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _seconds:', _coconut_match_args, _coconut_match_kwargs)  #348 (line in Coconut source)
            return None  #348 (line in Coconut source)

    _coconut_recursive_func_0 = _seconds  #348 (line in Coconut source)



if TYPE_CHECKING:  #359 (line in Coconut source)
    ProxyOverride = _coconut.TypeAliasType("ProxyOverride", '_coconut.typing.Callable[[Request], Request]')  # type: _coconut.typing.TypeAlias  #359 (line in Coconut source)
else:  #359 (line in Coconut source)
    ProxyOverride = _coconut_type_alias('ProxyOverride', '_coconut.typing.Callable[[Request], Request]', _coconut.globals())  #359 (line in Coconut source)


#: proxyFromRequest :: ProxyOverride
#: -- whatever the request says
proxyFromRequest: ProxyOverride = ident  #363 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #363 (line in Coconut source)


@_coconut_tco  #366 (line in Coconut source)
def noProxy(req: Request) -> Request:  #366 (line in Coconut source)
    """
    noProxy :: ProxyOverride
    """  #369 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(proxy=nothing)  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noProxy)  #366 (line in Coconut source)


def useProxy(proxy: Proxy) -> ProxyOverride:  #373 (line in Coconut source)
    """
    useProxy :: Proxy -> ProxyOverride
    -- for every request
    """  #377 (line in Coconut source)
    return _coconut.operator.methodcaller("_replace", proxy=Just(proxy))  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(useProxy)  #373 (line in Coconut source)


def proxyEnvironment(fallback: Maybe[Proxy]) -> ProxyOverride:  #381 (line in Coconut source)
    """
    proxyEnvironment :: Maybe Proxy -> ProxyOverride
    -- what the http_proxy, https_proxy, and no_proxy environment variables
    --  say (or the system's settings), and the fallback if they don't
    """  #386 (line in Coconut source)
    return _coconut_partial(_from_environment, fallback)  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(proxyEnvironment)  #381 (line in Coconut source)


@_coconut_tco  #390 (line in Coconut source)
def _from_environment(fallback: Maybe[Proxy], req: Request) -> Request:  #390 (line in Coconut source)
    address = _urllib.getproxies().get("https" if req.secure else "http")  #391 (line in Coconut source)
    host = strippedHostName(req.host).decode("latin-1")  #392 (line in Coconut source)
    if address is None:  #393 (line in Coconut source)
        return _coconut_tail_call_of(req._replace)(proxy=fallback)  #394 (line in Coconut source)
    if _urllib.proxy_bypass(host):  #395 (line in Coconut source)
        return _coconut_tail_call_of(noProxy)(req)  #396 (line in Coconut source)
    server = parseRequest_(address if "://" in address else "http://" + address)  #397 (line in Coconut source)
    auth = [(hProxyAuthorization, value) for name, value in server.requestHeaders if name == hAuthorization]  #398 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(proxy=Just(Proxy(server.host, server.port)), requestHeaders=[*auth, *req.requestHeaders])  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_environment)  #390 (line in Coconut source)


def strippedHostName(host: bytes) -> bytes:  #402 (line in Coconut source)
    """
    strippedHostName :: String -> String
    -- without the brackets of an IPv6 address
    """  #406 (line in Coconut source)
    return host[1:-1] if host.startswith(b"[") and host.endswith(b"]") else host  #407 (line in Coconut source)


#: defaultProxy :: ProxyOverride
if not TYPE_CHECKING: _coconut_lazy_annotate_def(strippedHostName)  #402 (line in Coconut source)


defaultProxy: ProxyOverride = proxyEnvironment(nothing)  #411 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #411 (line in Coconut source)


# Managers:


class ManagerSettings(_coconut.typing.NamedTuple("ManagerSettings", [("managerConnCount", 'int'), ("managerIdleConnectionCount", 'int'), ("managerResponseTimeout", 'ResponseTimeout'), ("managerModifyRequest", '_coconut.typing.Callable[[Request], IO[Request]]'), ("managerModifyResponse", '_coconut.typing.Callable[[Response[BodyReader]], IO[Response[BodyReader]]]'), ("managerProxyInsecure", 'ProxyOverride'), ("managerProxySecure", 'ProxyOverride'), ("managerTlsContext", '_coconut.typing.Optional[(_coconut.typing.Callable[[], _ssl.SSLContext])]')])):  #417 (line in Coconut source)
    """
    data ManagerSettings
    -- managerConnCount is how many idle connections to keep for each host.
    --  Without a managerTlsContext (which tlsManagerSettings has), there's
    --  no https.
    """  #432 (line in Coconut source)


#: defaultManagerSettings :: ManagerSettings
#: -- only for http: use tlsManagerSettings for https too
    __slots__ = ()  #417 (line in Coconut source)
    _coconut_is_data = True  #417 (line in Coconut source)
    __match_args__ = ('managerConnCount', 'managerIdleConnectionCount', 'managerResponseTimeout', 'managerModifyRequest', 'managerModifyResponse', 'managerProxyInsecure', 'managerProxySecure', 'managerTlsContext')  #417 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #417 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #417 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #417 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #417 (line in Coconut source)
    def __eq__(self, other):  #417 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #417 (line in Coconut source)
    def __hash__(self):  #417 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #417 (line in Coconut source)
    if not TYPE_CHECKING:  #417 (line in Coconut source)
        managerConnCount: int  #417 (line in Coconut source)
        managerIdleConnectionCount: int  #417 (line in Coconut source)
        managerResponseTimeout: ResponseTimeout  #417 (line in Coconut source)
        managerModifyRequest: _coconut.typing.Callable[[Request], IO[Request]]  #417 (line in Coconut source)
        managerModifyResponse: _coconut.typing.Callable[[Response[BodyReader]], IO[Response[BodyReader]]]  #417 (line in Coconut source)
        managerProxyInsecure: ProxyOverride  #417 (line in Coconut source)
        managerProxySecure: ProxyOverride  #417 (line in Coconut source)
        managerTlsContext: _coconut.typing.Optional[(_coconut.typing.Callable[[], _ssl.SSLContext])]  #417 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #417 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #417 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #417 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #417 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #417 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (managerConnCount, managerIdleConnectionCount, managerResponseTimeout, managerModifyRequest, managerModifyResponse, managerProxyInsecure, managerProxySecure, managerTlsContext,) = _coconut.data_field_getters(8)  #417 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #417 (line in Coconut source)
    def __new__(cls,  #417 (line in Coconut source)
        managerConnCount: int=10,  #418 (line in Coconut source)
        managerIdleConnectionCount: int=512,  #419 (line in Coconut source)
        managerResponseTimeout: ResponseTimeout=ResponseTimeoutDefault(),  #420 (line in Coconut source)
        managerModifyRequest: _coconut.typing.Callable[[Request], IO[Request]]=IO.__pure__,  #421 (line in Coconut source)
        managerModifyResponse: _coconut.typing.Callable[[Response[BodyReader]], IO[Response[BodyReader]]]=IO.__pure__,  #422 (line in Coconut source)
        managerProxyInsecure: ProxyOverride=defaultProxy,  #423 (line in Coconut source)
        managerProxySecure: ProxyOverride=defaultProxy,  #424 (line in Coconut source)
        managerTlsContext: _coconut.typing.Optional[(_coconut.typing.Callable[[], _ssl.SSLContext])]=None):  #425 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (managerConnCount, managerIdleConnectionCount, managerResponseTimeout, managerModifyRequest, managerModifyResponse, managerProxyInsecure, managerProxySecure, managerTlsContext))  #417 (line in Coconut source)
    if not TYPE_CHECKING:  #417 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7]}  #417 (line in Coconut source)
        _field_defaults = {"managerConnCount": __new__.__defaults__[0], "managerIdleConnectionCount": __new__.__defaults__[1], "managerResponseTimeout": __new__.__defaults__[2], "managerModifyRequest": __new__.__defaults__[3], "managerModifyResponse": __new__.__defaults__[4], "managerProxyInsecure": __new__.__defaults__[5], "managerProxySecure": __new__.__defaults__[6], "managerTlsContext": __new__.__defaults__[7]}  #417 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('managerConnCount', 'managerIdleConnectionCount', 'managerResponseTimeout', 'managerModifyRequest', 'managerModifyResponse', 'managerProxyInsecure', 'managerProxySecure', 'managerTlsContext'))  #417 (line in Coconut source)

defaultManagerSettings: ManagerSettings = ManagerSettings()  #437 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #437 (line in Coconut source)


@_coconut_tco  #440 (line in Coconut source)
def managerSetProxy(override: ProxyOverride, settings: ManagerSettings) -> ManagerSettings:  #440 (line in Coconut source)
    """
    managerSetProxy :: ProxyOverride -> ManagerSettings -> ManagerSettings
    """  #443 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(managerProxyInsecure=override, managerProxySecure=override)  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(managerSetProxy)  #440 (line in Coconut source)


@_coconut_tco  #447 (line in Coconut source)
def managerSetInsecureProxy(override: ProxyOverride, settings: ManagerSettings) -> ManagerSettings:  #447 (line in Coconut source)
    """
    managerSetInsecureProxy :: ProxyOverride -> ManagerSettings -> ManagerSettings
    -- for http
    """  #451 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(managerProxyInsecure=override)  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(managerSetInsecureProxy)  #447 (line in Coconut source)


@_coconut_tco  #455 (line in Coconut source)
def managerSetSecureProxy(override: ProxyOverride, settings: ManagerSettings) -> ManagerSettings:  #455 (line in Coconut source)
    """
    managerSetSecureProxy :: ProxyOverride -> ManagerSettings -> ManagerSettings
    -- for https
    """  #459 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(managerProxySecure=override)  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(managerSetSecureProxy)  #455 (line in Coconut source)


if TYPE_CHECKING:  #463 (line in Coconut source)
    _Key = _coconut.TypeAliasType("_Key", '(_coconut.typing.Tuple[bool, bytes, int, Maybe[Proxy]])')  # type: _coconut.typing.TypeAlias  #463 (line in Coconut source)
else:  #463 (line in Coconut source)
    _Key = _coconut_type_alias('_Key', '(_coconut.typing.Tuple[bool, bytes, int, Maybe[Proxy]])', _coconut.globals())  #463 (line in Coconut source)


#: how long to keep a connection that isn't being used, in seconds
_IDLE = 30  #466 (line in Coconut source)


class Manager():  #469 (line in Coconut source)
    """
    data Manager
    -- what makes connections, and keeps them once they've been used, so
    --  that later requests are faster; make one, and share it
    """  #474 (line in Coconut source)
    __slots__ = ("settings", "tls", "_idle", "_lock")  #475 (line in Coconut source)

    def __init__(self, settings: ManagerSettings) -> None:  #477 (line in Coconut source)
        self.settings = settings  # NOQA (a manager's state)  #478 (line in Coconut source)
        self.tls = settings.managerTlsContext() if settings.managerTlsContext is not None else None  # NOQA (a manager's state)  #479 (line in Coconut source)
        self._idle: _coconut.typing.Sequence[(_coconut.typing.Tuple[_Key, float, _H.Connection])] = ()  # NOQA (the connections that aren't being used)  #480 (line in Coconut source)
        self._lock = _threading.Lock()  # NOQA (a manager's state)  #481 (line in Coconut source)


    @_coconut_tco  #483 (line in Coconut source)
    def _swap(self, func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #483 (line in Coconut source)
        """Update the idle connections with a function that also gives a result."""  #484 (line in Coconut source)

        def swapped() -> T.Any:  #486 (line in Coconut source)
            with self._lock:  #487 (line in Coconut source)
                idle, result = func(self._idle)  #488 (line in Coconut source)
                self._idle = idle  # NOQA (the connections that aren't being used)  #489 (line in Coconut source)
                return result  #490 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(swapped, None, lambda: {"T": lambda: T})  #486 (line in Coconut source)


        return _coconut_tail_call_of(_masked)(swapped)  #492 (line in Coconut source)


    @_coconut_tco  #494 (line in Coconut source)
    def take(self, key: _Key) -> _coconut.typing.Optional[_H.Connection]:  #494 (line in Coconut source)
        """An idle connection, if there's one that still works."""  #495 (line in Coconut source)

        def pick(idle: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #497 (line in Coconut source)
            _coconut_where_found_0 = next((item for item in reversed(idle) if item[0] == key), None)  #499 (line in Coconut source)

            return ([item for item in idle if item is not _coconut_where_found_0], _coconut_where_found_0)  #498 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(pick, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut})  #497 (line in Coconut source)


        found = self._swap(pick)  #501 (line in Coconut source)
        if found is None:  #502 (line in Coconut source)
            return None  #503 (line in Coconut source)
        _found_key, since, connection = found  #504 (line in Coconut source)
        if _time.monotonic() - since < _IDLE and not connection.is_stale():  #505 (line in Coconut source)
            return connection  #506 (line in Coconut source)
        connection.close()  #507 (line in Coconut source)
        return _coconut_tail_call_of(self.take)(key)  #508 (line in Coconut source)


    def put(self, key: _Key, connection: _H.Connection) -> None:  #510 (line in Coconut source)
        """Keep a connection that's been used, closing any that there are too many of or that are too old."""  #511 (line in Coconut source)
        connection.set_timeout(None)  #512 (line in Coconut source)
        now = _time.monotonic()  #513 (line in Coconut source)

        def add(idle: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #515 (line in Coconut source)
            _coconut_where_items_0 = (*idle, (key, now, connection))  #517 (line in Coconut source)
            _coconut_where_fresh_0 = [item for item in _coconut_where_items_0 if now - item[1] < _IDLE]  #518 (line in Coconut source)
            _coconut_where_same_0 = [item for item in _coconut_where_fresh_0 if item[0] == key][-self.settings.managerConnCount:]  #519 (line in Coconut source)
            _coconut_where_others_0 = [item for item in _coconut_where_fresh_0 if item[0] != key]  #520 (line in Coconut source)
            _coconut_where_kept_0 = (*_coconut_where_others_0, *_coconut_where_same_0)[-self.settings.managerIdleConnectionCount:]  #521 (line in Coconut source)

            return (_coconut_where_kept_0, [item for item in _coconut_where_items_0 if item not in _coconut_where_kept_0])  #516 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(add, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut})  #515 (line in Coconut source)


        consume((old.close() for _, _, old in self._swap(add)))  #523 (line in Coconut source)


    def close(self) -> None:  #525 (line in Coconut source)
        consume((connection.close() for _, _, connection in self._swap(lambda idle: ((), idle))))  #526 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #526 (line in Coconut source)

@_coconut_tco  #529 (line in Coconut source)
def newManager(settings: ManagerSettings) -> IO[Manager]:  #529 (line in Coconut source)
    """
    newManager :: ManagerSettings -> IO Manager
    """  #532 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Manager(settings))  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newManager)  #529 (line in Coconut source)


@_coconut_tco  #536 (line in Coconut source)
def closeManager(manager: Manager) -> IO[Unit]:  #536 (line in Coconut source)
    """
    closeManager :: Manager -> IO ()
    -- (which Haskell does by itself, and there's no need to here either)
    """  #540 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (() if (__coconut_none_coalesce_0__ := manager.close()) is None else __coconut_none_coalesce_0__))  #541 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeManager)  #536 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #544 (line in Coconut source)

@_coconut_tco  #544 (line in Coconut source)
def withManager(settings: ManagerSettings, use: _coconut.typing.Callable[[Manager], IO[_coconut_typevar_A_0]]) -> IO[_coconut_typevar_A_0]:  #544 (line in Coconut source)
    """
    withManager :: ManagerSettings -> (Manager -> IO a) -> IO a
    """  #547 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(newManager(settings), closeManager, use)  #548 (line in Coconut source)


# Connecting:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(withManager)  #544 (line in Coconut source)


def _host_and_port(req: Request) -> bytes:  #553 (line in Coconut source)
    return b"%b:%d" % (req.host, req.port)  #553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_host_and_port)  #553 (line in Coconut source)


def _tunnel(connection: _H.Connection, req: Request, proxy: Proxy) -> None:  #556 (line in Coconut source)
    """Have the proxy connect to where the request's going, for https."""  #557 (line in Coconut source)
    auth = [header for header in req.requestHeaders if header[0] == hProxyAuthorization]  #558 (line in Coconut source)
    address = _host_and_port(req)  #559 (line in Coconut source)
    connection.send(b"CONNECT %b HTTP/1.1\r\n" % address + _H.render_headers([(hHost, address), *auth]))  #560 (line in Coconut source)
    _version, status, _headers = _read_head(connection)  #561 (line in Coconut source)
    if not statusIsSuccessful(status):  #562 (line in Coconut source)
        raise HttpExceptionRequest(req, ProxyConnectException(proxy.proxyHost, proxy.proxyPort, status))  #563 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tunnel)  #556 (line in Coconut source)


def _connect(manager: Manager, req: Request, seconds: _coconut.typing.Optional[float]) -> _H.Connection:  #566 (line in Coconut source)
    if req.secure and manager.tls is None:  #567 (line in Coconut source)
        raise HttpExceptionRequest(req, TlsNotSupported())  #568 (line in Coconut source)
    proxy = maybe(None, ident, req.proxy)  #569 (line in Coconut source)
    host, port = (req.host, req.port) if proxy is None else (proxy.proxyHost, proxy.proxyPort)  #570 (line in Coconut source)
    try:  #571 (line in Coconut source)
        sock = _H.connect_tcp(strippedHostName(host).decode("latin-1"), port, seconds)  #572 (line in Coconut source)
    except (TimeoutError, _socket.timeout):  #573 (line in Coconut source)
        raise HttpExceptionRequest(req, ConnectionTimeout()) from None  #574 (line in Coconut source)
    except (OSError, UnicodeError) as exc:  #575 (line in Coconut source)
        raise HttpExceptionRequest(req, ConnectionFailure(exc)) from exc  #576 (line in Coconut source)
    try:  #577 (line in Coconut source)
        if manager.tls is None or not req.secure:  #578 (line in Coconut source)
            return _H.Connection(sock)  #579 (line in Coconut source)
        if proxy is not None:  #580 (line in Coconut source)
            tunnel = _H.Connection(sock)  #581 (line in Coconut source)
            tunnel.set_timeout(seconds)  #582 (line in Coconut source)
            _tunnel(tunnel, req, proxy)  #583 (line in Coconut source)
        sock.settimeout(seconds)  #584 (line in Coconut source)
        return _H.Connection(  #585 (line in Coconut source)
            manager.tls.wrap_socket(sock, server_hostname=strippedHostName(req.host).decode("latin-1")))  #586 (line in Coconut source)
    except HttpException:  #588 (line in Coconut source)
        sock.close()  #589 (line in Coconut source)
        raise  #590 (line in Coconut source)
    except BaseException as err:  #591 (line in Coconut source)
        sock.close()  #592 (line in Coconut source)
        raise _reraised(req, err)  #593 (line in Coconut source)


# Sending requests, and reading responses:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_connect)  #566 (line in Coconut source)


if TYPE_CHECKING:  #598 (line in Coconut source)
    _Head = _coconut.TypeAliasType("_Head", '(_coconut.typing.Tuple[HttpVersion, Status, _coconut.typing.Sequence[Header]])')  # type: _coconut.typing.TypeAlias  #598 (line in Coconut source)
else:  #598 (line in Coconut source)
    _Head = _coconut_type_alias('_Head', '(_coconut.typing.Tuple[HttpVersion, Status, _coconut.typing.Sequence[Header]])', _coconut.globals())  #598 (line in Coconut source)



def _parse_status_line(line: bytes) -> (_coconut.typing.Tuple[HttpVersion, Status]):  #601 (line in Coconut source)
    version, _space, rest = line.partition(b" ")  #602 (line in Coconut source)
    code, _space2, message = rest.partition(b" ")  #603 (line in Coconut source)
    major, dot, minor = (  #604 (line in Coconut source)
        version.removeprefix(b"HTTP/").partition(b".") if version.startswith(b"HTTP/") else (b"", b"", b""))  #605 (line in Coconut source)
    if not (dot and major.isdigit() and minor.isdigit() and len(code) == 3 and code.isdigit()):  #607 (line in Coconut source)
        raise _BadStatusLine(line)  #608 (line in Coconut source)
    return (HttpVersion(int(major), int(minor)), Status(int(code), message))  #609 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_status_line)  #601 (line in Coconut source)


class _BadStatusLine(_H.HttpError):  #612 (line in Coconut source)
    """The first line of a response (this exception's argument) isn't one."""  #613 (line in Coconut source)


def _read_head(connection: _H.Connection) -> _Head:  #616 (line in Coconut source)
    version, status = _parse_status_line(_H.read_line(connection))  #617 (line in Coconut source)
    return (version, status, _H.read_headers(connection))  #618 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_head)  #616 (line in Coconut source)


@_coconut_tco  #621 (line in Coconut source)
def _final_head(connection: _H.Connection, hints: _coconut.typing.Sequence[Header]) -> (_coconut.typing.Tuple[_Head, _coconut.typing.Sequence[Header]]):  #621 (line in Coconut source)
    """The start of a response, after any that only say that there's one coming, and the headers of any early hints."""  #622 (line in Coconut source)
    while True:  #621 (line in Coconut source)
        head = _read_head(connection)  #623 (line in Coconut source)
        code = head[1].statusCode  #624 (line in Coconut source)
        if 100 <= code < 200 and code != 101:  #625 (line in Coconut source)
            try:  #626 (line in Coconut source)
                _coconut_tre_check_0 = _final_head is _coconut_recursive_func_1  #626 (line in Coconut source)
            except _coconut.NameError:  #626 (line in Coconut source)
                _coconut_tre_check_0 = False  #626 (line in Coconut source)
            if _coconut_tre_check_0:  #626 (line in Coconut source)
                (connection, hints,) = (connection, [*hints, *head[2]] if code == 103 else hints,)  #626 (line in Coconut source)
                continue  #626 (line in Coconut source)
            else:  #626 (line in Coconut source)
                return _coconut_tail_call_of(_final_head)(connection, [*hints, *head[2]] if code == 103 else hints)  #626 (line in Coconut source)

        return (head, hints)  #627 (line in Coconut source)
        return None  #621 (line in Coconut source)


_coconut_recursive_func_1 = _final_head  #621 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_final_head)  #621 (line in Coconut source)


@_coconut_tco  #630 (line in Coconut source)
def _as_http_exception(req: Request, err: BaseException) -> BaseException:  #630 (line in Coconut source)
    _coconut_case_match_to_2 = err  #631 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #632 (line in Coconut source)
    if TYPE_CHECKING:  #632 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #632 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, TimeoutError):  #632 (line in Coconut source)
        _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_2, TimeoutError, 'TimeoutError', 0)  # type: _coconut_matched_fields  #632 (line in Coconut source)
        if _coconut_match_temp_19 is not None:  #632 (line in Coconut source)
            _coconut_case_match_check_2 = True  #632 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #632 (line in Coconut source)
        return _coconut_tail_call_of(HttpExceptionRequest)(req, ResponseTimeoutException())  #632 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #633 (line in Coconut source)
        if TYPE_CHECKING:  #633 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #633 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _H.ClosedEarly):  #633 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_2, _H.ClosedEarly, '_H.ClosedEarly', 0)  # type: _coconut_matched_fields  #633 (line in Coconut source)
            if _coconut_match_temp_20 is not None:  #633 (line in Coconut source)
                _coconut_case_match_check_2 = True  #633 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #633 (line in Coconut source)
            return _coconut_tail_call_of(HttpExceptionRequest)(req, NoResponseDataReceived())  #633 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #634 (line in Coconut source)
        if TYPE_CHECKING:  #634 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #634 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _H.IncompleteHead):  #634 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_2, _H.IncompleteHead, '_H.IncompleteHead', 0)  # type: _coconut_matched_fields  #634 (line in Coconut source)
            if _coconut_match_temp_21 is not None:  #634 (line in Coconut source)
                _coconut_case_match_check_2 = True  #634 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #634 (line in Coconut source)
            return _coconut_tail_call_of(HttpExceptionRequest)(req, IncompleteHeaders())  #634 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #635 (line in Coconut source)
        if TYPE_CHECKING:  #635 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #635 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _H.LineTooLong):  #635 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_2, _H.LineTooLong, '_H.LineTooLong', 0)  # type: _coconut_matched_fields  #635 (line in Coconut source)
            if _coconut_match_temp_22 is not None:  #635 (line in Coconut source)
                _coconut_case_match_check_2 = True  #635 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #635 (line in Coconut source)
            return _coconut_tail_call_of(HttpExceptionRequest)(req, OverlongHeaders())  #635 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #636 (line in Coconut source)
        if TYPE_CHECKING:  #636 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #636 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _H.TooManyHeaders):  #636 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_2, _H.TooManyHeaders, '_H.TooManyHeaders', 0)  # type: _coconut_matched_fields  #636 (line in Coconut source)
            if _coconut_match_temp_23 is not None:  #636 (line in Coconut source)
                _coconut_case_match_check_2 = True  #636 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #636 (line in Coconut source)
            return _coconut_tail_call_of(HttpExceptionRequest)(req, TooManyHeaderFields())  #636 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #637 (line in Coconut source)
        if TYPE_CHECKING:  #637 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #637 (line in Coconut source)
            try: assert not _coconut.isinstance(err, (_coconut.unhandled_data_type(TimeoutError, 0)[0] or TimeoutError, _coconut.unhandled_data_type(_H.ClosedEarly, 0)[0] or _H.ClosedEarly, _coconut.unhandled_data_type(_H.IncompleteHead, 0)[0] or _H.IncompleteHead, _coconut.unhandled_data_type(_H.LineTooLong, 0)[0] or _H.LineTooLong, _coconut.unhandled_data_type(_H.TooManyHeaders, 0)[0] or _H.TooManyHeaders))  #637 (line in Coconut source)
            finally: pass  #637 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _H.BadHeader):  #637 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_2, _H.BadHeader, '_H.BadHeader', 0)  # type: _coconut_matched_fields  #637 (line in Coconut source)
            if _coconut_match_temp_24 is not None:  #637 (line in Coconut source)
                _coconut_case_match_check_2 = True  #637 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #637 (line in Coconut source)
            if TYPE_CHECKING:  #637 (line in Coconut source)
                try: assert _coconut.isinstance(err, _H.BadHeader)  #637 (line in Coconut source)
                finally: pass  #637 (line in Coconut source)
            return _coconut_tail_call_of(HttpExceptionRequest)(req, InvalidHeader(err.args[0]))  #637 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #638 (line in Coconut source)
        if TYPE_CHECKING:  #638 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #638 (line in Coconut source)
            try: assert not _coconut.isinstance(err, _coconut.unhandled_data_type(_H.BadHeader, 0)[0] or _H.BadHeader)  #638 (line in Coconut source)
            finally: pass  #638 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _BadStatusLine):  #638 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_match_fields(_coconut_case_match_to_2, _BadStatusLine, '_BadStatusLine', 0)  # type: _coconut_matched_fields  #638 (line in Coconut source)
            if _coconut_match_temp_25 is not None:  #638 (line in Coconut source)
                _coconut_case_match_check_2 = True  #638 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #638 (line in Coconut source)
            if TYPE_CHECKING:  #638 (line in Coconut source)
                try: assert _coconut.isinstance(err, _BadStatusLine)  #638 (line in Coconut source)
                finally: pass  #638 (line in Coconut source)
            return _coconut_tail_call_of(HttpExceptionRequest)(req, InvalidStatusLine(err.args[0]))  #638 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #639 (line in Coconut source)
        if TYPE_CHECKING:  #639 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #639 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _H.BadChunk):  #639 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_2, _H.BadChunk, '_H.BadChunk', 0)  # type: _coconut_matched_fields  #639 (line in Coconut source)
            if _coconut_match_temp_26 is not None:  #639 (line in Coconut source)
                _coconut_case_match_check_2 = True  #639 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #639 (line in Coconut source)
            return _coconut_tail_call_of(HttpExceptionRequest)(req, InvalidChunkHeaders())  #639 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #640 (line in Coconut source)
        if TYPE_CHECKING:  #640 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #640 (line in Coconut source)
            try: assert not _coconut.isinstance(err, (_coconut.unhandled_data_type(_BadStatusLine, 0)[0] or _BadStatusLine, _coconut.unhandled_data_type(_H.BadChunk, 0)[0] or _H.BadChunk))  #640 (line in Coconut source)
            finally: pass  #640 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _H.BodyTooShort):  #640 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_2, _H.BodyTooShort, '_H.BodyTooShort', 0)  # type: _coconut_matched_fields  #640 (line in Coconut source)
            if _coconut_match_temp_27 is not None:  #640 (line in Coconut source)
                _coconut_case_match_check_2 = True  #640 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #640 (line in Coconut source)
            if TYPE_CHECKING:  #640 (line in Coconut source)
                try: assert _coconut.isinstance(err, _H.BodyTooShort)  #640 (line in Coconut source)
                finally: pass  #640 (line in Coconut source)
            return _coconut_tail_call_of(HttpExceptionRequest)(req, ResponseBodyTooShort(*err.args))  #640 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #641 (line in Coconut source)
        if TYPE_CHECKING:  #641 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #641 (line in Coconut source)
            try: assert not _coconut.isinstance(err, _coconut.unhandled_data_type(_H.BodyTooShort, 0)[0] or _H.BodyTooShort)  #641 (line in Coconut source)
            finally: pass  #641 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _zlib.error):  #641 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_match_fields(_coconut_case_match_to_2, _zlib.error, '_zlib.error', 0)  # type: _coconut_matched_fields  #641 (line in Coconut source)
            if _coconut_match_temp_28 is not None:  #641 (line in Coconut source)
                _coconut_case_match_check_2 = True  #641 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #641 (line in Coconut source)
            if TYPE_CHECKING:  #641 (line in Coconut source)
                try: assert _coconut.isinstance(err, _zlib.error)  #641 (line in Coconut source)
                finally: pass  #641 (line in Coconut source)
            return _coconut_tail_call_of(HttpExceptionRequest)(req, HttpZlibException(err))  #641 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #642 (line in Coconut source)
        if TYPE_CHECKING:  #642 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #642 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, ConnectionResetError):  #642 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_match_fields(_coconut_case_match_to_2, ConnectionResetError, 'ConnectionResetError', 0)  # type: _coconut_matched_fields  #642 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #642 (line in Coconut source)
                _coconut_case_match_check_2 = True  #642 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #642 (line in Coconut source)
            return _coconut_tail_call_of(HttpExceptionRequest)(req, ConnectionClosed())  #642 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #643 (line in Coconut source)
        if TYPE_CHECKING:  #643 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #643 (line in Coconut source)
            try: assert not _coconut.isinstance(err, (_coconut.unhandled_data_type(_zlib.error, 0)[0] or _zlib.error, _coconut.unhandled_data_type(ConnectionResetError, 0)[0] or ConnectionResetError))  #643 (line in Coconut source)
            finally: pass  #643 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, OSError):  #643 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_match_fields(_coconut_case_match_to_2, OSError, 'OSError', 0)  # type: _coconut_matched_fields  #643 (line in Coconut source)
            if _coconut_match_temp_30 is not None:  #643 (line in Coconut source)
                _coconut_case_match_check_2 = True  #643 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #643 (line in Coconut source)
            if TYPE_CHECKING:  #643 (line in Coconut source)
                try: assert _coconut.isinstance(err, OSError)  #643 (line in Coconut source)
                finally: pass  #643 (line in Coconut source)
            return _coconut_tail_call_of(HttpExceptionRequest)(req, InternalException(err))  #643 (line in Coconut source)
    if TYPE_CHECKING:  #644 (line in Coconut source)
        try: assert not _coconut.isinstance(err, _coconut.unhandled_data_type(OSError, 0)[0] or OSError)  #644 (line in Coconut source)
        finally: pass  #644 (line in Coconut source)
    return err  #644 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_http_exception)  #630 (line in Coconut source)


def _reraised(req: Request, err: BaseException) -> BaseException:  #647 (line in Coconut source)
    """What to raise for what went wrong, with that as its cause."""  #648 (line in Coconut source)
    exc = _as_http_exception(req, err)  #649 (line in Coconut source)
    if exc is not err:  #650 (line in Coconut source)
        exc.__cause__ = err  # NOQA (as raise ... from err would, but not for err itself)  #651 (line in Coconut source)
    return exc  #652 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reraised)  #647 (line in Coconut source)


def _send_stream(connection: _H.Connection, framed: _coconut.typing.Callable[[bytes], bytes], popper: Popper) -> int:  #655 (line in Coconut source)
    """Send each piece of a body, returning how long it was."""  #656 (line in Coconut source)
    pieces = iter(lambda: unIO(popper), b"")  #657 (line in Coconut source)
    return sum((_send_piece(connection, framed, piece) for piece in pieces))  #658 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_stream)  #655 (line in Coconut source)


def _send_piece(connection: _H.Connection, framed: _coconut.typing.Callable[[bytes], bytes], piece: bytes) -> int:  #661 (line in Coconut source)
    return (len(piece) if (__coconut_none_coalesce_1__ := connection.send(framed(piece))) is None else __coconut_none_coalesce_1__)  #662 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_piece)  #661 (line in Coconut source)


if TYPE_CHECKING:  #665 (line in Coconut source)
    _Sending = _coconut.TypeAliasType("_Sending", '(_coconut.typing.Tuple[_coconut.typing.Sequence[Header], _coconut.typing.Callable[[_H.Connection], None]])')  # type: _coconut.typing.TypeAlias  #665 (line in Coconut source)
else:  #665 (line in Coconut source)
    _Sending = _coconut_type_alias('_Sending', '(_coconut.typing.Tuple[_coconut.typing.Sequence[Header], _coconut.typing.Callable[[_H.Connection], None]])', _coconut.globals())  #665 (line in Coconut source)



def _send_exactly(req: Request, size: int, connection: _H.Connection, popper: Popper) -> Unit:  #668 (line in Coconut source)
    actual = _send_stream(connection, ident, popper)  #669 (line in Coconut source)
    if actual != size:  #670 (line in Coconut source)
        raise HttpExceptionRequest(req, WrongRequestBodyStreamSize(size, actual))  #671 (line in Coconut source)
    return ()  #672 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_exactly)  #668 (line in Coconut source)


def _send_chunked(connection: _H.Connection, popper: Popper) -> Unit:  #675 (line in Coconut source)
    _send_stream(connection, _H.as_chunk, popper)  #676 (line in Coconut source)
    connection.send(_H.LAST_CHUNK)  #677 (line in Coconut source)
    return ()  #678 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_chunked)  #675 (line in Coconut source)


if TYPE_CHECKING:  #681 (line in Coconut source)
    @_coconut_tco  #681 (line in Coconut source)
    def _sending(req: Request, body: RequestBody) -> _Sending:  #681 (line in Coconut source)
        """The headers that say how long the body is, and how to send it after them."""  #681 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, RequestBodyLBS, 'RequestBodyLBS', 1)  # type: _coconut_matched_fields  #684 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, RequestBodyBS, 'RequestBodyBS', 1)  # type: _coconut_matched_fields  #684 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, RequestBodyBuilder, 'RequestBodyBuilder', 2)  # type: _coconut_matched_fields  #688 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, RequestBodyStream, 'RequestBodyStream', 2)  # type: _coconut_matched_fields  #689 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, RequestBodyStreamChunked, 'RequestBodyStreamChunked', 1)  # type: _coconut_matched_fields  #693 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, RequestBodyIO, 'RequestBodyIO', 1)  # type: _coconut_matched_fields  #697 (line in Coconut source)
        if (_coconut.isinstance(body, RequestBodyLBS) or _coconut.isinstance(body, RequestBodyBS)):  #684 (line in Coconut source)
            contents = _coconut_sentinel  #684 (line in Coconut source)
            return ([(hContentLength, b"%d" % len(contents)),] if contents or req.method not in (b"GET", b"HEAD") else [],  #685 (line in Coconut source)
                lambda connection: connection.send(contents))  #686 (line in Coconut source)
        if _coconut.isinstance(body, RequestBodyBuilder):  #688 (line in Coconut source)
            builder = _coconut.fields_of(RequestBodyBuilder)(body)[1]  #688 (line in Coconut source)
            return _sending(req, RequestBodyBS(toLazyByteString(builder)))  #688 (line in Coconut source)
        if _coconut.isinstance(body, RequestBodyStream):  #689 (line in Coconut source)
            size = _coconut_sentinel  #689 (line in Coconut source)
            _coconut_case_gives_popper_0 = _coconut.fields_of(RequestBodyStream)(body)[1]  #689 (line in Coconut source)
            return ([(hContentLength, b"%d" % size),],  #690 (line in Coconut source)
                lambda connection: (None if (__coconut_none_coalesce_2__ := unIO(_coconut_case_gives_popper_0(lambda popper: IO(lambda: _send_exactly(req, size, connection, popper))))) is None else __coconut_none_coalesce_2__))  #691 (line in Coconut source)
        if _coconut.isinstance(body, RequestBodyStreamChunked):  #693 (line in Coconut source)
            _coconut_case_gives_popper_1 = _coconut_sentinel  #693 (line in Coconut source)
            return ([(hTransferEncoding, b"chunked"),],  #694 (line in Coconut source)
                lambda connection: (None if (__coconut_none_coalesce_3__ := unIO(_coconut_case_gives_popper_1(lambda popper: IO(lambda: _send_chunked(connection, popper))))) is None else __coconut_none_coalesce_3__))  #695 (line in Coconut source)
        if _coconut.isinstance(body, RequestBodyIO):  #697 (line in Coconut source)
            get_body = _coconut_sentinel  #697 (line in Coconut source)
            return _sending(req, unIO(get_body))  #697 (line in Coconut source)


        raise _coconut.NotImplementedError  #681 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(req: Request, body: RequestBody) -> None:  #681 (line in Coconut source)
        if _coconut.isinstance(body, _coconut.unhandled_data_type(RequestBodyLBS, 1)[0] or RequestBodyLBS) or _coconut.isinstance(body, _coconut.unhandled_data_type(RequestBodyBS, 1)[0] or RequestBodyBS) or _coconut.isinstance(body, _coconut.unhandled_data_type(RequestBodyBuilder, 2)[0] or RequestBodyBuilder) or _coconut.isinstance(body, _coconut.unhandled_data_type(RequestBodyStream, 2)[0] or RequestBodyStream) or _coconut.isinstance(body, _coconut.unhandled_data_type(RequestBodyStreamChunked, 1)[0] or RequestBodyStreamChunked) or _coconut.isinstance(body, _coconut.unhandled_data_type(RequestBodyIO, 1)[0] or RequestBodyIO):  #681 (line in Coconut source)
            pass  #681 (line in Coconut source)
        else:  #681 (line in Coconut source)
            _coconut.match_must_be_total(body)  #681 (line in Coconut source)

else:  #681 (line in Coconut source)
    @_coconut_tco  #681 (line in Coconut source)
    @_coconut_match_params('2 req, body', {"req": 'Request', "body": 'RequestBody', "return": '_Sending'})  #682 (line in Coconut source)
    def _sending(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #681 (line in Coconut source)
        """The headers that say how long the body is, and how to send it after them."""  #681 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #681 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #681 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #681 (line in Coconut source)
        if not _coconut_match_check_2:  #684 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("req" not in _coconut_match_kwargs):  #684 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_args[0]  #684 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1]  #684 (line in Coconut source)
                if not _coconut_match_kwargs:  #684 (line in Coconut source)
                    _coconut_match_check_2 = True  #684 (line in Coconut source)
            if _coconut_match_check_2:  #684 (line in Coconut source)
                _coconut_match_check_2 = False  #684 (line in Coconut source)
                if not _coconut_match_check_2:  #684 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_31, RequestBodyLBS):  #684 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, RequestBodyLBS, 'RequestBodyLBS', 1)  # type: _coconut_matched_fields  #684 (line in Coconut source)
                        if _coconut_match_temp_32 is not None:  #684 (line in Coconut source)
                            _coconut_match_set_name_contents = _coconut_match_temp_32[0]  #684 (line in Coconut source)
                            _coconut_match_check_2 = True  #684 (line in Coconut source)
                    if _coconut_match_check_2:  #684 (line in Coconut source)
                        contents = _coconut_match_set_name_contents  #684 (line in Coconut source)

                if not _coconut_match_check_2:  #684 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_31  #684 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_33, RequestBodyBS):  #684 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, RequestBodyBS, 'RequestBodyBS', 1)  # type: _coconut_matched_fields  #684 (line in Coconut source)
                        if _coconut_match_temp_34 is not None:  #684 (line in Coconut source)
                            _coconut_match_set_name_contents = _coconut_match_temp_34[0]  #684 (line in Coconut source)
                            _coconut_match_check_2 = True  #684 (line in Coconut source)
                    if _coconut_match_check_2:  #684 (line in Coconut source)
                        contents = _coconut_match_set_name_contents  #684 (line in Coconut source)


            if _coconut_match_check_2:  #684 (line in Coconut source)
                req = _coconut_match_set_name_req  #684 (line in Coconut source)

                return ([(hContentLength, b"%d" % len(contents)),] if contents or req.method not in (b"GET", b"HEAD") else [],  #685 (line in Coconut source)
                    lambda connection: connection.send(contents))  #686 (line in Coconut source)

        if not _coconut_match_check_2:  #688 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("req" not in _coconut_match_kwargs):  #688 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_args[0]  #688 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1]  #688 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, RequestBodyBuilder):  #688 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, RequestBodyBuilder, 'RequestBodyBuilder', 2)  # type: _coconut_matched_fields  #688 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #688 (line in Coconut source)
                        _coconut_match_set_name_builder = _coconut_match_temp_36[1]  #688 (line in Coconut source)
                        if not _coconut_match_kwargs:  #688 (line in Coconut source)
                            _coconut_match_check_2 = True  #688 (line in Coconut source)
            if _coconut_match_check_2:  #688 (line in Coconut source)
                req = _coconut_match_set_name_req  #688 (line in Coconut source)
                builder = _coconut_match_set_name_builder  #688 (line in Coconut source)

                return _coconut_tail_call_of(_sending)(req, RequestBodyBS(toLazyByteString(builder)))  #688 (line in Coconut source)

        if not _coconut_match_check_2:  #689 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("req" not in _coconut_match_kwargs):  #689 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_args[0]  #689 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1]  #689 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, RequestBodyStream):  #689 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, RequestBodyStream, 'RequestBodyStream', 2)  # type: _coconut_matched_fields  #689 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #689 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_38[0]  #689 (line in Coconut source)
                        _coconut_match_set_name_gives_popper = _coconut_match_temp_38[1]  #689 (line in Coconut source)
                        if not _coconut_match_kwargs:  #689 (line in Coconut source)
                            _coconut_match_check_2 = True  #689 (line in Coconut source)
            if _coconut_match_check_2:  #689 (line in Coconut source)
                req = _coconut_match_set_name_req  #689 (line in Coconut source)
                size = _coconut_match_set_name_size  #689 (line in Coconut source)
                gives_popper = _coconut_match_set_name_gives_popper  #689 (line in Coconut source)

                return ([(hContentLength, b"%d" % size),],  #690 (line in Coconut source)
                    lambda connection: (None if (__coconut_none_coalesce_2__ := unIO(gives_popper(lambda popper: IO(lambda: _send_exactly(req, size, connection, popper))))) is None else __coconut_none_coalesce_2__))  #691 (line in Coconut source)

        if not _coconut_match_check_2:  #693 (line in Coconut source)
            if _coconut_match_args_len == 2:  #693 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1]  #693 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, RequestBodyStreamChunked):  #693 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, RequestBodyStreamChunked, 'RequestBodyStreamChunked', 1)  # type: _coconut_matched_fields  #693 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #693 (line in Coconut source)
                        _coconut_match_set_name_gives_popper = _coconut_match_temp_40[0]  #693 (line in Coconut source)
                        if not _coconut_match_kwargs:  #693 (line in Coconut source)
                            _coconut_match_check_2 = True  #693 (line in Coconut source)
            if _coconut_match_check_2:  #693 (line in Coconut source)
                gives_popper = _coconut_match_set_name_gives_popper  #693 (line in Coconut source)

                return ([(hTransferEncoding, b"chunked"),],  #694 (line in Coconut source)
                    lambda connection: (None if (__coconut_none_coalesce_3__ := unIO(gives_popper(lambda popper: IO(lambda: _send_chunked(connection, popper))))) is None else __coconut_none_coalesce_3__))  #695 (line in Coconut source)

        if not _coconut_match_check_2:  #697 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("req" not in _coconut_match_kwargs):  #697 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_args[0]  #697 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1]  #697 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, RequestBodyIO):  #697 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, RequestBodyIO, 'RequestBodyIO', 1)  # type: _coconut_matched_fields  #697 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #697 (line in Coconut source)
                        _coconut_match_set_name_get_body = _coconut_match_temp_42[0]  #697 (line in Coconut source)
                        if not _coconut_match_kwargs:  #697 (line in Coconut source)
                            _coconut_match_check_2 = True  #697 (line in Coconut source)
            if _coconut_match_check_2:  #697 (line in Coconut source)
                req = _coconut_match_set_name_req  #697 (line in Coconut source)
                get_body = _coconut_match_set_name_get_body  #697 (line in Coconut source)

                return _coconut_tail_call_of(_sending)(req, unIO(get_body))  #697 (line in Coconut source)



        if _coconut_match_check_2 is False:  #681 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _sending:', _coconut_match_args, _coconut_match_kwargs)  #681 (line in Coconut source)




_FRAMING = frozenset({hContentLength, hTransferEncoding})  #700 (line in Coconut source)


def _render_head(req: Request, framing: _coconut.typing.Sequence[Header]) -> bytes:  #703 (line in Coconut source)
    headers = [header for header in map(_to_header, req.requestHeaders) if header[0] not in _FRAMING]  #704 (line in Coconut source)
    names = frozenset((name for name, _value in headers))  #705 (line in Coconut source)
    host = req.host if req.port == _PORTS[req.secure] else _host_and_port(req)  #706 (line in Coconut source)
# (an empty Accept-Encoding means not to send one)
    kept = [(name, value) for name, value in headers if not (name == hAcceptEncoding and not value)]  #708 (line in Coconut source)
# (a proxy that's only a tunnel was told already, and nobody else should know the password for it)
    ours = kept if not req.secure else [header for header in kept if header[0] != hProxyAuthorization]  #710 (line in Coconut source)
    query = b"?" + req.queryString if req.queryString and not req.queryString.startswith(b"?") else req.queryString  #711 (line in Coconut source)
    location = (req.path if req.path.startswith(b"/") else b"/" + req.path) + query  #712 (line in Coconut source)
    target = location if req.secure or req.proxy == nothing else b"http://" + host + location  #713 (line in Coconut source)
    line = b"%b %b HTTP/%d.%d" % (_to_bytes(req.method), target, *req.requestVersion)  #714 (line in Coconut source)
    if _is_bad_line(line):  #715 (line in Coconut source)
        raise HttpExceptionRequest(req, InvalidRequestHeader(line))  #716 (line in Coconut source)
    try:  #717 (line in Coconut source)
        return line + b"\r\n" + _H.render_headers([  #718 (line in Coconut source)
            *([] if hHost in names else [(hHost, host),]),  #719 (line in Coconut source)
            *([] if hAcceptEncoding in names else [(hAcceptEncoding, b"gzip"),]),  #720 (line in Coconut source)
            *ours,  #721 (line in Coconut source)
            *framing])  #722 (line in Coconut source)
    except _H.BadHeader as err:  #724 (line in Coconut source)
        raise HttpExceptionRequest(req, InvalidRequestHeader(err.args[0])) from None  #725 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_head)  #703 (line in Coconut source)


def _is_bad_line(line: bytes) -> bool:  #728 (line in Coconut source)
    """Whether a request's first line has something in it, such as a space or a line break, that would end part of it early."""  #729 (line in Coconut source)
    return line.count(b" ") != 2 or any((c < 0x20 or c == 0x7f for c in line))  #730 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_bad_line)  #728 (line in Coconut source)


def _exchange(connection: _H.Connection, req: Request, seconds: _coconut.typing.Optional[float]) -> (_coconut.typing.Tuple[_Head, _coconut.typing.Sequence[Header]]):  #733 (line in Coconut source)
    """Send the request, and read the start of the response."""  #734 (line in Coconut source)
    framing, send_body = _sending(req, req.requestBody)  #735 (line in Coconut source)
    connection.send(_render_head(req, framing))  #736 (line in Coconut source)
    try:  #737 (line in Coconut source)
        send_body(connection)  #738 (line in Coconut source)
    except (BrokenPipeError, ConnectionResetError):  #739 (line in Coconut source)
# (it might have answered without waiting for all of the body)
        pass  #741 (line in Coconut source)
    connection.set_timeout(seconds)  #742 (line in Coconut source)
    result = _final_head(connection, [])  #743 (line in Coconut source)
    connection.set_timeout(None)  #744 (line in Coconut source)
    return result  #745 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exchange)  #733 (line in Coconut source)


def _is_retryable(err: BaseException) -> bool:  #748 (line in Coconut source)
    """Whether an old connection might just have been closed before the request got there."""  #749 (line in Coconut source)
    return (isinstance)(err, (_H.ClosedEarly, _H.IncompleteHead, ConnectionResetError, BrokenPipeError))  #750 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_retryable)  #748 (line in Coconut source)


@_coconut_tco  #753 (line in Coconut source)
def _send(manager: Manager, req: Request) -> Response[BodyReader]:  #753 (line in Coconut source)
    """Send one request, without following redirects."""  #754 (line in Coconut source)
    while True:  #753 (line in Coconut source)
        key = (req.secure, req.host.lower(), req.port, req.proxy)  #755 (line in Coconut source)
        seconds = _seconds(req.responseTimeout, manager.settings.managerResponseTimeout)  #756 (line in Coconut source)
        idle = manager.take(key)  #757 (line in Coconut source)
        try:  #758 (line in Coconut source)
            connection = idle if idle is not None else _connect(manager, req, seconds)  #759 (line in Coconut source)
            try:  #760 (line in Coconut source)
                head, hints = _exchange(connection, req, seconds)  #761 (line in Coconut source)
            except BaseException:  #762 (line in Coconut source)
                connection.close()  #763 (line in Coconut source)
                raise  #764 (line in Coconut source)
        except BaseException as err:  #765 (line in Coconut source)
            if idle is not None and _is_retryable(err):  #766 (line in Coconut source)
                try:  #767 (line in Coconut source)
                    _coconut_tre_check_0 = _send is _coconut_recursive_func_2  #767 (line in Coconut source)
                except _coconut.NameError:  #767 (line in Coconut source)
                    _coconut_tre_check_0 = False  #767 (line in Coconut source)
                if _coconut_tre_check_0:  #767 (line in Coconut source)
                    continue  #767 (line in Coconut source)
                else:  #767 (line in Coconut source)
                    return _coconut_tail_call_of(_send)(manager, req)  #767 (line in Coconut source)

            raise _reraised(req, err)  #768 (line in Coconut source)
        return _coconut_tail_call_of(_receive)(manager, key, connection, req, head, hints)  #769 (line in Coconut source)
        return None  #753 (line in Coconut source)


_coconut_recursive_func_2 = _send  #753 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send)  #753 (line in Coconut source)


def _has_no_body(req: Request, status: Status, headers: _coconut.typing.Sequence[Header]) -> bool:  #772 (line in Coconut source)
    return (req.method == b"HEAD" or status.statusCode in (204, 304)  #773 (line in Coconut source)
        or (not _H.is_chunked(headers) and _H.content_length(headers) == 0))  #774 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has_no_body)  #772 (line in Coconut source)


@_coconut_tco  #778 (line in Coconut source)
def _receive(  #778 (line in Coconut source)
    manager: Manager, key: _Key, connection: _H.Connection, req: Request, head: _Head, hints: _coconut.typing.Sequence[Header]  #779 (line in Coconut source)
    ) -> Response[BodyReader]:  #780 (line in Coconut source)
    version, status, headers = head  #781 (line in Coconut source)
    try:  #782 (line in Coconut source)
        size = _H.content_length(headers)  #783 (line in Coconut source)
    except _H.HttpError as err:  #784 (line in Coconut source)
        connection.close()  #785 (line in Coconut source)
        raise _reraised(req, err)  #786 (line in Coconut source)
    chunked = _H.is_chunked(headers)  #787 (line in Coconut source)
    has_end = chunked or size is not None or _has_no_body(req, status, headers)  #788 (line in Coconut source)
    can_reuse = has_end and version > http10 and b"close" not in _H.header_tokens(b"connection", headers)  #789 (line in Coconut source)
    pieces: _coconut.typing.Iterable[bytes] = (  #790 (line in Coconut source)
        () if _has_no_body(req, status, headers)  #791 (line in Coconut source)
        else _H.in_chunks(connection) if chunked  #792 (line in Coconut source)
        else _H.until_closed(connection) if size is None  #793 (line in Coconut source)
        else _H.with_length(connection, size))  #794 (line in Coconut source)
    content_type = maybe(b"", ident, lookup(hContentType, headers))  #796 (line in Coconut source)
    gunzip = not req.rawBody and req.decompress(content_type) and lookup(hContentEncoding, headers) == Just(b"gzip")  #797 (line in Coconut source)
# (once, either when everything's been read, and it can be used again, or when it's closed before that)
    release = iter((lambda reuse: manager.put(key, connection) if reuse and can_reuse else connection.close(),))  #799 (line in Coconut source)
    done: _coconut.typing.Callable[[bool], None] = lambda reuse: next(release, const(None))(reuse)  #800 (line in Coconut source)
    reader = _body_reader(req, iter(_gunzip(pieces) if gunzip else pieces), done)  #801 (line in Coconut source)
    return _coconut_tail_call_of(Response)(  #802 (line in Coconut source)
        status, version, headers, reader, _NO_COOKIES, req._replace(requestBody=RequestBodyBS(b"")), hints,  #803 (line in Coconut source)
        ResponseClose(IO(lambda: (() if (__coconut_none_coalesce_4__ := done(False)) is None else __coconut_none_coalesce_4__))))  #804 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_receive)  #778 (line in Coconut source)


_NO_COOKIES: CookieJar = CookieJar()  #808 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #808 (line in Coconut source)


def _gunzip(pieces: _coconut.typing.Iterable[bytes]) -> _coconut.typing.Iterable[bytes]:  #811 (line in Coconut source)
    """The pieces, decompressed, as they arrive."""  #812 (line in Coconut source)
    _coconut_where_decompressor_0 = _zlib.decompressobj(31)  #814 (line in Coconut source)


    return (filter)(bool, (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (_coconut_where_decompressor_0.decompress(piece) for piece in pieces), lambda: (_coconut_where_decompressor_0.flush() for _ in range(1)))))))  #813 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gunzip)  #811 (line in Coconut source)


@_coconut_tco  #817 (line in Coconut source)
def _body_reader(req: Request, pieces: T.Iterator[bytes], done: _coconut.typing.Callable[[bool], None]) -> BodyReader:  #817 (line in Coconut source)
    def read() -> bytes:  #818 (line in Coconut source)
        try:  #819 (line in Coconut source)
            piece = next(pieces, b"")  #820 (line in Coconut source)
        except BaseException as err:  #821 (line in Coconut source)
            done(False)  #822 (line in Coconut source)
            raise _reraised(req, err)  #823 (line in Coconut source)
        if not piece:  #824 (line in Coconut source)
            done(True)  #825 (line in Coconut source)
        return piece  #826 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(read, None, lambda: {"bytes": lambda: bytes})  #818 (line in Coconut source)


    return _coconut_tail_call_of(IO)(read)  #828 (line in Coconut source)


# Redirects:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_body_reader)  #817 (line in Coconut source)


@_coconut_tco  #834 (line in Coconut source)
def _redirected(original: Request, req: Request, res: Response[T.Any]) -> Maybe[Request]:  #834 (line in Coconut source)
    """The request that a response says to make next, if it's a redirect."""  #835 (line in Coconut source)
    code = res.responseStatus.statusCode  #836 (line in Coconut source)
    _coconut_case_match_to_3 = lookup(hLocation, res.responseHeaders)  #837 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #838 (line in Coconut source)
    if TYPE_CHECKING:  #838 (line in Coconut source)
        _coconut_match_set_name_location = _coconut_sentinel  #838 (line in Coconut source)
        location = _coconut_sentinel  #838 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Just):  #838 (line in Coconut source)
        _coconut_match_temp_43 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #838 (line in Coconut source)
        if _coconut_match_temp_43 is not None:  #838 (line in Coconut source)
            _coconut_match_set_name_location = _coconut_match_temp_43[0]  #838 (line in Coconut source)
            _coconut_case_match_check_3 = True  #838 (line in Coconut source)
    if _coconut_case_match_check_3:  #838 (line in Coconut source)
        location = _coconut_match_set_name_location  #838 (line in Coconut source)
    if _coconut_case_match_check_3 and not (300 <= code < 400):  #838 (line in Coconut source)
        _coconut_case_match_check_3 = False  #838 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #838 (line in Coconut source)
        if TYPE_CHECKING:  #838 (line in Coconut source)
            assert 300 <= code < 400  #838 (line in Coconut source)
        return _coconut_tail_call_of((bind))((bind)(  #840 (line in Coconut source)
            parseURIReference(  #838 (line in Coconut source)
            escapeURIString(isAllowedInURI, location.decode("latin-1"))),  #839 (line in Coconut source)
            (lambda ref: either(const(nothing), Just, _set_uri(req, relativeTo(ref, getUri(req)))))), (lambda next_req: (  #840 (line in Coconut source)
            Just(_for_redirect(original, req, next_req, code, res.responseCookieJar)))))  #841 (line in Coconut source)
    return nothing  #843 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_redirected)  #834 (line in Coconut source)


@_coconut_tco  #846 (line in Coconut source)
def _for_redirect(original: Request, req: Request, next_req: Request, code: int, jar: CookieJar) -> Request:  #846 (line in Coconut source)
# (302 is only supposed to keep the method, but every client does this, since every server expects it)
    _coconut_where_strips_0 = req.shouldStripHeaderOnRedirect  #853 (line in Coconut source)
    _coconut_where_stripped_0 = [header for header in next_req.requestHeaders if not _coconut_where_strips_0(header[0])]  #854 (line in Coconut source)
# (going back to the first host, it gets back what the others weren't sent)
    _coconut_where_restored_0 = nubBy(  #856 (line in Coconut source)
        lambda x, y: x[0] == y[0],  #857 (line in Coconut source)
        [*next_req.requestHeaders, *(header for header in original.requestHeaders if _coconut_where_strips_0(header[0]))])  #858 (line in Coconut source)
    _coconut_where_keeps_0 = req.shouldStripHeaderOnRedirectIfOnDifferentHostOnly and next_req.host == original.host  #860 (line in Coconut source)
    _coconut_where_with_jar_0 = next_req._replace(  #861 (line in Coconut source)
        requestHeaders=_coconut_where_restored_0 if _coconut_where_keeps_0 else _coconut_where_stripped_0,  #862 (line in Coconut source)
        cookieJar=fmap(const(jar), req.cookieJar))  #863 (line in Coconut source)


    if code in (302, 303):  #852 (line in Coconut source)
        return _coconut_tail_call_of(_coconut_where_with_jar_0._replace)(  #848 (line in Coconut source)
            method=b"GET",  #849 (line in Coconut source)
            requestBody=RequestBodyBS(b""),  #850 (line in Coconut source)
            requestHeaders=[header for header in _coconut_where_with_jar_0.requestHeaders if header[0] != hContentType])  #851 (line in Coconut source)
    return _coconut_where_with_jar_0  #852 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_for_redirect)  #846 (line in Coconut source)


def _with_cookies(manager: Manager, req: Request) -> (_coconut.typing.Tuple[Request, Response[BodyReader]]):  #867 (line in Coconut source)
    """Send one request with the cookies that are for it, returning it and the response, with the ones that it set."""  #868 (line in Coconut source)
    settings = manager.settings  #869 (line in Coconut source)
    proxied = (settings.managerProxySecure if req.secure else settings.managerProxyInsecure)(req)  #870 (line in Coconut source)
    now = unIO(getCurrentTime)  #871 (line in Coconut source)
    _coconut_case_match_to_4 = proxied.cookieJar  #872 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #873 (line in Coconut source)
    if TYPE_CHECKING:  #873 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #873 (line in Coconut source)
        _coconut_match_set_name_jar = _coconut_sentinel  #873 (line in Coconut source)
        jar = _coconut_sentinel  #873 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Just):  #873 (line in Coconut source)
        _coconut_match_temp_44 = _coconut_match_fields(_coconut_case_match_to_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #873 (line in Coconut source)
        if _coconut_match_temp_44 is not None:  #873 (line in Coconut source)
            _coconut_match_set_name_jar = _coconut_match_temp_44[0]  #873 (line in Coconut source)
            _coconut_case_match_check_4 = True  #873 (line in Coconut source)
    if _coconut_case_match_check_4:  #873 (line in Coconut source)
        jar = _coconut_match_set_name_jar  #873 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #873 (line in Coconut source)
        with_cookies, used = insertCookiesIntoRequest(proxied, evictExpiredCookies(jar, now), now)  #874 (line in Coconut source)
        new_jar, res = updateCookieJar(_send(manager, with_cookies), with_cookies, unIO(getCurrentTime), used)  #875 (line in Coconut source)
        return (with_cookies, res._replace(responseCookieJar=new_jar))  #876 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #877 (line in Coconut source)
        if TYPE_CHECKING:  #877 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #877 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Nothing):  #877 (line in Coconut source)
            _coconut_match_temp_45 = _coconut_match_fields(_coconut_case_match_to_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #877 (line in Coconut source)
            if _coconut_match_temp_45 is not None:  #877 (line in Coconut source)
                _coconut_case_match_check_4 = True  #877 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #877 (line in Coconut source)
            return (proxied, _send(manager, proxied))  #878 (line in Coconut source)


    if _coconut_case_match_check_4 is False:  #872 (line in Coconut source)
        if TYPE_CHECKING:  #872 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #872 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #872 (line in Coconut source)
                _coconut.match_already_handled()  #872 (line in Coconut source)
            else:  #872 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_4)  #872 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #872 (line in Coconut source)
            try: assert not _coconut.isinstance(proxied.cookieJar, (_coconut.unhandled_data_type(Just, 1)[0] or Just, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing))  #872 (line in Coconut source)
            finally: pass  #872 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_cookies)  #867 (line in Coconut source)


@_coconut_tco  #881 (line in Coconut source)
def _follow(  #881 (line in Coconut source)
    manager: Manager, original: Request, req: Request, left: int, history: _coconut.typing.Sequence[(_coconut.typing.Tuple[Request, Response[bytes]])]) -> (  #882 (line in Coconut source)
    _coconut.typing.Tuple[Request, Response[BodyReader], _coconut.typing.Sequence[(_coconut.typing.Tuple[Request, Response[bytes]])]]):  #883 (line in Coconut source)
    """Send a request, and follow where the response says to go next, up to so many times."""  #884 (line in Coconut source)
    while True:  #881 (line in Coconut source)
        modified = unIO(manager.settings.managerModifyRequest(req))  #885 (line in Coconut source)
        _sent, raw = _with_cookies(manager, modified)  #886 (line in Coconut source)
        res = unIO(manager.settings.managerModifyResponse(raw))  #887 (line in Coconut source)
        _coconut_case_match_to_5 = _redirected(original, modified, res) if original.redirectCount > 0 else nothing  #888 (line in Coconut source)
        _coconut_case_match_check_5 = False  # type: _coconut.bool  #889 (line in Coconut source)
        if TYPE_CHECKING:  #889 (line in Coconut source)
            _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #889 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Nothing):  #889 (line in Coconut source)
            _coconut_match_temp_46 = _coconut_match_fields(_coconut_case_match_to_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #889 (line in Coconut source)
            if _coconut_match_temp_46 is not None:  #889 (line in Coconut source)
                _coconut_case_match_check_5 = True  #889 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #889 (line in Coconut source)
            return (modified, res, history)  #890 (line in Coconut source)
        if _coconut_case_match_check_5 is False:  #891 (line in Coconut source)
            if TYPE_CHECKING:  #891 (line in Coconut source)
                _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #891 (line in Coconut source)
                _coconut_match_set_name_next_req = _coconut_sentinel  #891 (line in Coconut source)
                next_req = _coconut_sentinel  #891 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, Just):  #891 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #891 (line in Coconut source)
                if _coconut_match_temp_47 is not None:  #891 (line in Coconut source)
                    _coconut_match_set_name_next_req = _coconut_match_temp_47[0]  #891 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #891 (line in Coconut source)
            if _coconut_case_match_check_5:  #891 (line in Coconut source)
                next_req = _coconut_match_set_name_next_req  #891 (line in Coconut source)
            if _coconut_case_match_check_5 is True:  #891 (line in Coconut source)
                start = unIO(brReadSome(res.responseBody, 1024))  #892 (line in Coconut source)
                unIO(responseClose(res))  #893 (line in Coconut source)
                passed = [*history, (modified, fmap(const(start), res))]  #894 (line in Coconut source)
                if not left:  #895 (line in Coconut source)
                    raise HttpExceptionRequest(original, TooManyRedirects([old for _req, old in reversed(passed)]))  #896 (line in Coconut source)
                try:  #897 (line in Coconut source)
                    _coconut_tre_check_0 = _follow is _coconut_recursive_func_3  #897 (line in Coconut source)
                except _coconut.NameError:  #897 (line in Coconut source)
                    _coconut_tre_check_0 = False  #897 (line in Coconut source)
                if _coconut_tre_check_0:  #897 (line in Coconut source)
                    (manager, original, req, left, history,) = (manager, original, next_req, left - 1, passed,)  #897 (line in Coconut source)
                    continue  #897 (line in Coconut source)
                else:  #897 (line in Coconut source)
                    return _coconut_tail_call_of(_follow)(manager, original, next_req, left - 1, passed)  #897 (line in Coconut source)



        if _coconut_case_match_check_5 is False:  #888 (line in Coconut source)
            if TYPE_CHECKING:  #888 (line in Coconut source)
                _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #888 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #888 (line in Coconut source)
                    _coconut.match_already_handled()  #888 (line in Coconut source)
                else:  #888 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_5)  #888 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_5)  #888 (line in Coconut source)
        return None  #881 (line in Coconut source)
_coconut_recursive_func_3 = _follow  #881 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_follow)  #881 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #900 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #911 (line in Coconut source)
if TYPE_CHECKING:  #900 (line in Coconut source)
    class _coconut_data_fields_HistoriedResponse(_coconut.typing.Tuple['_coconut.typing.Sequence[(_coconut.typing.Tuple[Request, Response[bytes]])]', 'Request', 'Response[_coconut_typevar_B_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_B_0]):  #900 (line in Coconut source)
        __match_args__ = ('hrRedirects', 'hrFinalRequest', 'hrFinalResponse')  #900 (line in Coconut source)
        def __new__(cls,  #900 (line in Coconut source)
            hrRedirects: '_coconut.typing.Sequence[(_coconut.typing.Tuple[Request, Response[bytes]])]',  #901 (line in Coconut source)
            hrFinalRequest: 'Request',  #902 (line in Coconut source)
            hrFinalResponse: 'Response[_coconut_typevar_B_0]'):  #903 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #900 (line in Coconut source)
        @_coconut.property  #900 (line in Coconut source)
        def hrRedirects(self) -> '_coconut.typing.Sequence[(_coconut.typing.Tuple[Request, Response[bytes]])]':  #900 (line in Coconut source)
            raise _coconut.NotImplementedError()  #900 (line in Coconut source)
        @_coconut.property  #900 (line in Coconut source)
        def hrFinalRequest(self) -> 'Request':  #900 (line in Coconut source)
            raise _coconut.NotImplementedError()  #900 (line in Coconut source)
        @_coconut.property  #900 (line in Coconut source)
        def hrFinalResponse(self) -> 'Response[_coconut_typevar_B_0]':  #900 (line in Coconut source)
            raise _coconut.NotImplementedError()  #900 (line in Coconut source)
else:  #900 (line in Coconut source)
    class _coconut_data_fields_HistoriedResponse(_coconut.typing.NamedTuple("HistoriedResponse", [("hrRedirects", '_coconut.typing.Sequence[(_coconut.typing.Tuple[Request, Response[bytes]])]'), ("hrFinalRequest", 'Request'), ("hrFinalResponse", 'Response[_coconut_typevar_B_0]')]), _coconut.typing.Generic[_coconut_typevar_B_0]):  #900 (line in Coconut source)
        __slots__ = ()  #900 (line in Coconut source)
class HistoriedResponse(_coconut_data_fields_HistoriedResponse[_coconut_typevar_B_0], _coconut.typing.Generic[_coconut_typevar_B_0]):  #900 (line in Coconut source)
    """
    data HistoriedResponse body = HistoriedResponse {hrRedirects :: [(Request, Response ByteString)], ...}
    -- a response, and each redirect on the way to it
    """  #908 (line in Coconut source)
    __slots__ = ()  #900 (line in Coconut source)
    _coconut_is_data = True  #900 (line in Coconut source)
    __match_args__ = ('hrRedirects', 'hrFinalRequest', 'hrFinalResponse')  #900 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #900 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #900 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #900 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #900 (line in Coconut source)
    def __eq__(self, other):  #900 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #900 (line in Coconut source)
    def __hash__(self):  #900 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #900 (line in Coconut source)
    if not TYPE_CHECKING:  #900 (line in Coconut source)
        hrRedirects: _coconut.typing.Sequence[(_coconut.typing.Tuple[Request, Response[bytes]])]  #900 (line in Coconut source)
        hrFinalRequest: Request  #900 (line in Coconut source)
        hrFinalResponse: Response[_coconut_typevar_B_0]  #900 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #900 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #900 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #900 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #900 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #900 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hrRedirects, hrFinalRequest, hrFinalResponse,) = _coconut.data_field_getters(3)  #900 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #900 (line in Coconut source)
    __record_syntax__ = True  #909 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_C_0]) -> HistoriedResponse[_coconut_typevar_C_0]:  #911 (line in Coconut source)
        return HistoriedResponse(  #911 (line in Coconut source)
            self.hrRedirects, self.hrFinalRequest, self.hrFinalResponse.__fmap__(func))  #912 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hrRedirects', 'hrFinalRequest', 'hrFinalResponse'))  #911 (line in Coconut source)

def _open(req: Request, manager: Manager) -> HistoriedResponse[BodyReader]:  #916 (line in Coconut source)
    chosen = maybe(manager, ident, req.requestManagerOverride)  #917 (line in Coconut source)
    final, res, history = _follow(chosen, req, req, req.redirectCount, [])  #918 (line in Coconut source)
    try:  #919 (line in Coconut source)
        unIO(req.checkResponse(req, res))  #920 (line in Coconut source)
    except BaseException:  #921 (line in Coconut source)
        unIO(responseClose(res))  #922 (line in Coconut source)
        raise  #923 (line in Coconut source)
    return HistoriedResponse(history, final, res)  #924 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open)  #916 (line in Coconut source)


@_coconut_tco  #927 (line in Coconut source)
def responseOpenHistory(req: Request, manager: Manager) -> IO[HistoriedResponse[BodyReader]]:  #927 (line in Coconut source)
    """
    responseOpenHistory :: Request -> Manager -> IO (HistoriedResponse BodyReader)
    """  #930 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _open(req, manager))  #931 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseOpenHistory)  #927 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #934 (line in Coconut source)

@_coconut_tco  #934 (line in Coconut source)
def withResponseHistory(req: Request, manager: Manager, use: _coconut.typing.Callable[[HistoriedResponse[BodyReader]], IO[_coconut_typevar_A_1]]) -> IO[_coconut_typevar_A_1]:  #934 (line in Coconut source)
    """
    withResponseHistory :: Request -> Manager -> (HistoriedResponse BodyReader -> IO a) -> IO a
    """  #937 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(responseOpenHistory(req, manager), _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.hrFinalResponse) if TYPE_CHECKING else _coconut.operator.attrgetter("hrFinalResponse")), (responseClose, 0, False)), use)  #938 (line in Coconut source)


# Performing requests:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withResponseHistory)  #934 (line in Coconut source)


@_coconut_tco  #944 (line in Coconut source)
def responseOpen(req: Request, manager: Manager) -> IO[Response[BodyReader]]:  #944 (line in Coconut source)
    """
    responseOpen :: Request -> Manager -> IO (Response BodyReader)
    -- which has to be given to responseClose: withResponse does that
    """  #948 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _open(req, manager).hrFinalResponse)  #949 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseOpen)  #944 (line in Coconut source)


def responseClose(res: Response[T.Any]) -> IO[Unit]:  #952 (line in Coconut source)
    """
    responseClose :: Response a -> IO ()
    """  #955 (line in Coconut source)
    return res.responseClose_.runResponseClose  #956 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseClose)  #952 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #959 (line in Coconut source)

@_coconut_tco  #959 (line in Coconut source)
def withResponse(req: Request, manager: Manager, use: _coconut.typing.Callable[[Response[BodyReader]], IO[_coconut_typevar_A_2]]) -> IO[_coconut_typevar_A_2]:  #959 (line in Coconut source)
    """
    withResponse :: Request -> Manager -> (Response BodyReader -> IO a) -> IO a
    -- with the body to be read in pieces, and closed at the end
    """  #963 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(responseOpen(req, manager), responseClose, use)  #964 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withResponse)  #959 (line in Coconut source)


@_coconut_tco  #967 (line in Coconut source)
def httpLbs(req: Request, manager: Manager) -> IO[Response[bytes]]:  #967 (line in Coconut source)
    """
    httpLbs :: Request -> Manager -> IO (Response ByteString)
    -- with the whole body
    """  #971 (line in Coconut source)
    return _coconut_tail_call_of(withResponse)(req, manager, lambda res: fmap(lambda body: fmap(const(body), res), _read_all(res.responseBody)))  #972 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(httpLbs)  #967 (line in Coconut source)


@_coconut_tco  #975 (line in Coconut source)
def httpNoBody(req: Request, manager: Manager) -> IO[Response[Unit]]:  #975 (line in Coconut source)
    """
    httpNoBody :: Request -> Manager -> IO (Response ())
    -- without reading the body
    """  #979 (line in Coconut source)
    return _coconut_tail_call_of(withResponse)(req, manager, lambda res: IO.__pure__(fmap(const(()), res)))  #980 (line in Coconut source)


# Reading bodies:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(httpNoBody)  #975 (line in Coconut source)


def brRead(reader: BodyReader) -> IO[bytes]:  #986 (line in Coconut source)
    """
    brRead :: BodyReader -> IO ByteString
    -- the next piece, or b"" at the end
    """  #990 (line in Coconut source)
    return reader  #991 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(brRead)  #986 (line in Coconut source)


@_coconut_tco  #994 (line in Coconut source)
def brConsume(reader: BodyReader) -> IO[_coconut.typing.Sequence[bytes]]:  #994 (line in Coconut source)
    """
    brConsume :: BodyReader -> IO [ByteString]
    -- all the pieces there are left
    """  #998 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (list)(iter(lambda: unIO(reader), b"")))  #999 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(brConsume)  #994 (line in Coconut source)


@_coconut_tco  #1002 (line in Coconut source)
def _read_all(reader: BodyReader) -> IO[bytes]:  #1002 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(b"".join, brConsume(reader))  #1002 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_all)  #1002 (line in Coconut source)


@_coconut_tco  #1005 (line in Coconut source)
def brReadSome(reader: BodyReader, size: int) -> IO[bytes]:  #1005 (line in Coconut source)
    """
    brReadSome :: BodyReader -> Int -> IO ByteString
    -- pieces until there's this much, or there are no more. (A piece is never
    --  cut up, so there can be more than this.)
    """  #1010 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _read_some(reader, size, ()))  #1011 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(brReadSome)  #1005 (line in Coconut source)


@_coconut_tco  #1014 (line in Coconut source)
def _read_some(reader: BodyReader, left: int, pieces: _coconut.typing.Sequence[bytes]) -> bytes:  #1014 (line in Coconut source)
    while True:  #1014 (line in Coconut source)
        piece = unIO(reader) if left > 0 else b""  #1015 (line in Coconut source)
        if piece:  #1016 (line in Coconut source)
            try:  #1016 (line in Coconut source)
                _coconut_tre_check_0 = _read_some is _coconut_recursive_func_4  #1016 (line in Coconut source)
            except _coconut.NameError:  #1016 (line in Coconut source)
                _coconut_tre_check_0 = False  #1016 (line in Coconut source)
            if _coconut_tre_check_0:  #1016 (line in Coconut source)
                (reader, left, pieces,) = (reader, left - len(piece), (*pieces, piece),)  #1016 (line in Coconut source)
                continue  #1016 (line in Coconut source)
            else:  #1016 (line in Coconut source)
                return _coconut_tail_call_of(_read_some)(reader, left - len(piece), (*pieces, piece))  #1016 (line in Coconut source)
        return b"".join(pieces)  #1016 (line in Coconut source)
        return None  #1014 (line in Coconut source)


_coconut_recursive_func_4 = _read_some  #1014 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_some)  #1014 (line in Coconut source)


def getOriginalRequest(res: Response[T.Any]) -> Request:  #1019 (line in Coconut source)
    """
    getOriginalRequest :: Response a -> Request
    -- the request that this is the response to, without its body
    """  #1023 (line in Coconut source)
    return res.responseOriginalRequest  #1024 (line in Coconut source)


# Files as bodies:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getOriginalRequest)  #1019 (line in Coconut source)


@_coconut_tco  #1030 (line in Coconut source)
def streamFile(path: str) -> IO[RequestBody]:  #1030 (line in Coconut source)
    """
    streamFile :: FilePath -> IO RequestBody
    -- a file, that's read as it's sent
    """  #1034 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: RequestBodyStream(_os.path.getsize(path), _gives_file(path)))  #1035 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(streamFile)  #1030 (line in Coconut source)


def _gives_file(path: str) -> GivesPopper:  #1038 (line in Coconut source)
    return lambda needs: bracket(  #1038 (line in Coconut source)
        IO(lambda: open(path, "rb")),  #1039 (line in Coconut source)
        lambda f: IO(lambda: (() if (__coconut_none_coalesce_5__ := f.close()) is None else __coconut_none_coalesce_5__)),  #1040 (line in Coconut source)
        lambda f: needs(IO(lambda: f.read(65536))))  #1041 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gives_file)  #1038 (line in Coconut source)


__all__ = [  #1045 (line in Coconut source)
    "defaultRequest",  #1046 (line in Coconut source)
    "applyBasicAuth",  #1047 (line in Coconut source)
    "applyBasicProxyAuth",  #1048 (line in Coconut source)
    "applyBearerAuth",  #1049 (line in Coconut source)
    "urlEncodedBody",  #1050 (line in Coconut source)
    "setQueryString",  #1051 (line in Coconut source)
    "setQueryStringPartialEscape",  #1052 (line in Coconut source)
    "getUri",  #1053 (line in Coconut source)
    "parseRequest",  #1054 (line in Coconut source)
    "parseRequest_",  #1055 (line in Coconut source)
    "parseUrlThrow",  #1056 (line in Coconut source)
    "parseUrl",  #1057 (line in Coconut source)
    "requestFromURI",  #1058 (line in Coconut source)
    "requestFromURI_",  #1059 (line in Coconut source)
    "throwErrorStatusCodes",  #1060 (line in Coconut source)
    "setRequestCheckStatus",  #1061 (line in Coconut source)
    "setRequestIgnoreStatus",  #1062 (line in Coconut source)
    "responseTimeoutMicro",  #1063 (line in Coconut source)
    "responseTimeoutNone",  #1064 (line in Coconut source)
    "responseTimeoutDefault",  #1065 (line in Coconut source)
    "ProxyOverride",  #1066 (line in Coconut source)
    "proxyFromRequest",  #1067 (line in Coconut source)
    "noProxy",  #1068 (line in Coconut source)
    "useProxy",  #1069 (line in Coconut source)
    "proxyEnvironment",  #1070 (line in Coconut source)
    "defaultProxy",  #1071 (line in Coconut source)
    "strippedHostName",  #1072 (line in Coconut source)
    "ManagerSettings",  #1073 (line in Coconut source)
    "defaultManagerSettings",  #1074 (line in Coconut source)
    "managerSetProxy",  #1075 (line in Coconut source)
    "managerSetInsecureProxy",  #1076 (line in Coconut source)
    "managerSetSecureProxy",  #1077 (line in Coconut source)
    "Manager",  #1078 (line in Coconut source)
    "newManager",  #1079 (line in Coconut source)
    "closeManager",  #1080 (line in Coconut source)
    "withManager",  #1081 (line in Coconut source)
    "HistoriedResponse",  #1082 (line in Coconut source)
    "responseOpenHistory",  #1083 (line in Coconut source)
    "withResponseHistory",  #1084 (line in Coconut source)
    "responseOpen",  #1085 (line in Coconut source)
    "responseClose",  #1086 (line in Coconut source)
    "withResponse",  #1087 (line in Coconut source)
    "httpLbs",  #1088 (line in Coconut source)
    "httpNoBody",  #1089 (line in Coconut source)
    "brRead",  #1090 (line in Coconut source)
    "brConsume",  #1091 (line in Coconut source)
    "brReadSome",  #1092 (line in Coconut source)
    "getOriginalRequest",  #1093 (line in Coconut source)
    "streamFile",  #1094 (line in Coconut source)
    "BodyReader",  #1095 (line in Coconut source)
    "ConnectionClosed",  #1096 (line in Coconut source)
    "ConnectionFailure",  #1097 (line in Coconut source)
    "ConnectionTimeout",  #1098 (line in Coconut source)
    "Cookie",  #1099 (line in Coconut source)
    "CookieJar",  #1100 (line in Coconut source)
    "GivesPopper",  #1101 (line in Coconut source)
    "HttpException",  #1102 (line in Coconut source)
    "HttpExceptionContent",  #1103 (line in Coconut source)
    "HttpExceptionRequest",  #1104 (line in Coconut source)
    "HttpZlibException",  #1105 (line in Coconut source)
    "IncompleteHeaders",  #1106 (line in Coconut source)
    "InternalException",  #1107 (line in Coconut source)
    "InvalidChunkHeaders",  #1108 (line in Coconut source)
    "InvalidHeader",  #1109 (line in Coconut source)
    "InvalidRequestHeader",  #1110 (line in Coconut source)
    "InvalidStatusLine",  #1111 (line in Coconut source)
    "InvalidUrlException",  #1112 (line in Coconut source)
    "NeedsPopper",  #1113 (line in Coconut source)
    "NoResponseDataReceived",  #1114 (line in Coconut source)
    "OverlongHeaders",  #1115 (line in Coconut source)
    "Popper",  #1116 (line in Coconut source)
    "Proxy",  #1117 (line in Coconut source)
    "ProxyConnectException",  #1118 (line in Coconut source)
    "Request",  #1119 (line in Coconut source)
    "RequestBody",  #1120 (line in Coconut source)
    "RequestBodyBS",  #1121 (line in Coconut source)
    "RequestBodyBuilder",  #1122 (line in Coconut source)
    "RequestBodyIO",  #1123 (line in Coconut source)
    "RequestBodyLBS",  #1124 (line in Coconut source)
    "RequestBodyStream",  #1125 (line in Coconut source)
    "RequestBodyStreamChunked",  #1126 (line in Coconut source)
    "Response",  #1127 (line in Coconut source)
    "ResponseBodyTooShort",  #1128 (line in Coconut source)
    "ResponseTimeout",  #1129 (line in Coconut source)
    "ResponseTimeoutDefault",  #1130 (line in Coconut source)
    "ResponseTimeoutException",  #1131 (line in Coconut source)
    "ResponseTimeoutMicro",  #1132 (line in Coconut source)
    "ResponseTimeoutNone",  #1133 (line in Coconut source)
    "StatusCodeException",  #1134 (line in Coconut source)
    "TlsNotSupported",  #1135 (line in Coconut source)
    "TooManyHeaderFields",  #1136 (line in Coconut source)
    "TooManyRedirects",  #1137 (line in Coconut source)
    "WrongRequestBodyStreamSize",  #1138 (line in Coconut source)
    "alwaysDecompress",  #1139 (line in Coconut source)
    "browserDecompress",  #1140 (line in Coconut source)
    "equalCookie",  #1141 (line in Coconut source)
    "equivCookie"]  #1142 (line in Coconut source)
