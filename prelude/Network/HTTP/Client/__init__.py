#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3d2e3ec

# Compiled with Coconut version 3.4.0-post_dev20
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
from prelude.Network.HTTP.Types.Status import Status  #101 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import statusIsSuccessful  #101 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import PartialEscapeQuery  #102 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import Query  #102 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import SimpleQuery  #102 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import renderQuery  #102 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import renderQueryPartialEscape  #102 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import renderSimpleQuery  #102 (line in Coconut source)
from prelude.Network.HTTP.Types.Version import HttpVersion  #110 (line in Coconut source)
from prelude.Network.HTTP.Types.Version import http10  #110 (line in Coconut source)
from prelude.Network.URI import URI  #111 (line in Coconut source)
from prelude.Network.URI import URIAuth  #111 (line in Coconut source)
from prelude.Network.URI import escapeURIString  #111 (line in Coconut source)
from prelude.Network.URI import isAllowedInURI  #111 (line in Coconut source)
from prelude.Network.URI import parseURI  #111 (line in Coconut source)
from prelude.Network.URI import parseURIReference  #111 (line in Coconut source)
from prelude.Network.URI import relativeTo  #111 (line in Coconut source)
from prelude.Network.URI import unEscapeString  #111 (line in Coconut source)
import prelude.Data.ByteString.Base64 as _Base64  #121 (line in Coconut source)


# Making requests:

#: defaultRequest :: Request
#: -- a GET of http://localhost/
defaultRequest: Request = Request()  #128 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #128 (line in Coconut source)


def _basic(user: _coconut.typing.Union[bytes, str], password: _coconut.typing.Union[bytes, str]) -> bytes:  #131 (line in Coconut source)
    return b"Basic " + _Base64.encode(_to_bytes(user) + b":" + _to_bytes(password))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_basic)  #131 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def _add_header(name: T.Any, value: bytes, req: Request) -> Request:  #135 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(  #135 (line in Coconut source)
        requestHeaders=[(_header_name(name), value), *req.requestHeaders])  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_header)  #135 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def _replace_header(name: T.Any, value: bytes, req: Request) -> Request:  #140 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(  #140 (line in Coconut source)
        requestHeaders=[(name, value), *((other, old) for other, old in req.requestHeaders if other != name)])  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replace_header)  #140 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def applyBasicAuth(user: _coconut.typing.Union[bytes, str], password: _coconut.typing.Union[bytes, str], req: Request) -> Request:  #145 (line in Coconut source)
    """
    applyBasicAuth :: ByteString -> ByteString -> Request -> Request
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(_add_header)(hAuthorization, _basic(user, password), req)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyBasicAuth)  #145 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def applyBasicProxyAuth(user: _coconut.typing.Union[bytes, str], password: _coconut.typing.Union[bytes, str], req: Request) -> Request:  #152 (line in Coconut source)
    """
    applyBasicProxyAuth :: ByteString -> ByteString -> Request -> Request
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(_add_header)(hProxyAuthorization, _basic(user, password), req)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyBasicProxyAuth)  #152 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def applyBearerAuth(token: _coconut.typing.Union[bytes, str], req: Request) -> Request:  #159 (line in Coconut source)
    """
    applyBearerAuth :: ByteString -> Request -> Request
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(_add_header)(hAuthorization, b"Bearer " + _to_bytes(token), req)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyBearerAuth)  #159 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def urlEncodedBody(form: SimpleQuery, req: Request) -> Request:  #166 (line in Coconut source)
    """
    urlEncodedBody :: [(ByteString, ByteString)] -> Request -> Request
    -- a POST of what's in a form
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(_replace_header(hContentType, b"application/x-www-form-urlencoded", req)._replace)(  #171 (line in Coconut source)
        method=b"POST",  #172 (line in Coconut source)
        requestBody=RequestBodyLBS(renderSimpleQuery(False, [_to_pair(pair) for pair in form])))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlEncodedBody)  #166 (line in Coconut source)


def _to_pair(pair: T.Any) -> (_coconut.typing.Tuple[bytes, bytes]):  #177 (line in Coconut source)
    return (_to_bytes(pair[0]), _to_bytes(pair[1]))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_pair)  #177 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def setQueryString(query: Query, req: Request) -> Request:  #180 (line in Coconut source)
    """
    setQueryString :: [(ByteString, Maybe ByteString)] -> Request -> Request
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(queryString=renderQuery(True, query))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setQueryString)  #180 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def setQueryStringPartialEscape(query: PartialEscapeQuery, req: Request) -> Request:  #187 (line in Coconut source)
    """
    setQueryStringPartialEscape :: [(ByteString, [EscapeItem])] -> Request -> Request
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(queryString=renderQueryPartialEscape(True, query))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setQueryStringPartialEscape)  #187 (line in Coconut source)


_PORTS: frozendict[bool, int] = frozendict({False: 80, True: 443})  #194 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #194 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def getUri(req: Request) -> URI:  #197 (line in Coconut source)
    """
    getUri :: Request -> URI
    """  #200 (line in Coconut source)
    _coconut_where_query_0 = req.queryString.decode("latin-1")  #208 (line in Coconut source)


    return _coconut_tail_call_of(URI)(  #201 (line in Coconut source)
        "https:" if req.secure else "http:",  #202 (line in Coconut source)
        Just(URIAuth("", req.host.decode("latin-1"), "" if req.port == _PORTS[req.secure] else ":{_coconut_format_0}".format(_coconut_format_0=(req.port)))),  #203 (line in Coconut source)
        req.path.decode("latin-1"),  #204 (line in Coconut source)
        "?" + _coconut_where_query_0 if _coconut_where_query_0 and not _coconut_where_query_0.startswith("?") else _coconut_where_query_0,  #205 (line in Coconut source)
        "")  #206 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getUri)  #197 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def _set_uri(req: Request, uri: URI) -> Either[str, Request]:  #211 (line in Coconut source)
    """The request, going to the URI, or what's wrong with that."""  #212 (line in Coconut source)
    secure = uri.uriScheme.lower() == "https:"  #213 (line in Coconut source)
    _coconut_case_match_to_0 = uri.uriAuthority  #214 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #215 (line in Coconut source)
    if TYPE_CHECKING:  #215 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #215 (line in Coconut source)
    _coconut_case_match_check_0 = True  #215 (line in Coconut source)
    if _coconut_case_match_check_0 and not (uri.uriScheme.lower() not in ("http:", "https:")):  #215 (line in Coconut source)
        _coconut_case_match_check_0 = False  #215 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #215 (line in Coconut source)
        if TYPE_CHECKING:  #215 (line in Coconut source)
            assert uri.uriScheme.lower() not in ("http:", "https:")  #215 (line in Coconut source)
        return _coconut_tail_call_of(Left)("Invalid scheme")  #215 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #216 (line in Coconut source)
        if TYPE_CHECKING:  #216 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #216 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #216 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  #216 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #216 (line in Coconut source)
                _coconut_case_match_check_0 = True  #216 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #216 (line in Coconut source)
            return _coconut_tail_call_of(Left)("URL must be absolute")  #216 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #217 (line in Coconut source)
        if TYPE_CHECKING:  #217 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #217 (line in Coconut source)
            _coconut_match_set_name_auth = _coconut_sentinel  #217 (line in Coconut source)
            auth = _coconut_sentinel  #217 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #217 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  #217 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #217 (line in Coconut source)
                _coconut_match_set_name_auth = _coconut_match_temp_1[0]  #217 (line in Coconut source)
                _coconut_case_match_check_0 = True  #217 (line in Coconut source)
        if _coconut_case_match_check_0:  #217 (line in Coconut source)
            auth = _coconut_match_set_name_auth  #217 (line in Coconut source)
        if _coconut_case_match_check_0 and not (not (auth.uriPort[1:] or "0").isdigit()):  #217 (line in Coconut source)
            _coconut_case_match_check_0 = False  #217 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #217 (line in Coconut source)
            if TYPE_CHECKING:  #217 (line in Coconut source)
                assert not (auth.uriPort[1:] or "0").isdigit()  #217 (line in Coconut source)
            return _coconut_tail_call_of(Left)("Invalid port")  #217 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #218 (line in Coconut source)
        if TYPE_CHECKING:  #218 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #218 (line in Coconut source)
            _coconut_match_set_name_auth = _coconut_sentinel  #218 (line in Coconut source)
            auth = _coconut_sentinel  #218 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #218 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  #218 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #218 (line in Coconut source)
                _coconut_match_set_name_auth = _coconut_match_temp_2[0]  #218 (line in Coconut source)
                _coconut_case_match_check_0 = True  #218 (line in Coconut source)
        if _coconut_case_match_check_0:  #218 (line in Coconut source)
            auth = _coconut_match_set_name_auth  #218 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #218 (line in Coconut source)
            return _coconut_tail_call_of(Right)(_with_user_info(auth.uriUserInfo, req._replace(  #218 (line in Coconut source)
                host=auth.uriRegName.encode("latin-1"),  #219 (line in Coconut source)
                port=int(auth.uriPort[1:]) if auth.uriPort[1:] else _PORTS[secure],  #220 (line in Coconut source)
                secure=secure,  #221 (line in Coconut source)
                path=uri.uriPath.encode("latin-1") or b"/",  #222 (line in Coconut source)
                queryString=uri.uriQuery.encode("latin-1"))))  #223 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #214 (line in Coconut source)
        if TYPE_CHECKING:  #214 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #214 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Nothing) or _coconut.isinstance(_coconut_case_match_to_0, Just):  #214 (line in Coconut source)
                _coconut.match_already_handled()  #214 (line in Coconut source)
            else:  #214 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #214 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #214 (line in Coconut source)

    raise _coconut_MatchError('match uri.uriAuthority:', _coconut_case_match_to_0)  #214 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_uri)  #211 (line in Coconut source)


if TYPE_CHECKING:  #227 (line in Coconut source)
    @_coconut_tco  #227 (line in Coconut source)
    def _with_user_info(info: str, req: Request) -> Request:  #227 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #227 (line in Coconut source)
else:  #227 (line in Coconut source)
    @_coconut_tco  #227 (line in Coconut source)
    @_coconut_match_params('0 info, req', {"info": 'str', "req": 'Request', "return": 'Request'})  #228 (line in Coconut source)
    def _with_user_info(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #227 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #227 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #227 (line in Coconut source)

        if TYPE_CHECKING:  #227 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #227 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #227 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #227 (line in Coconut source)
        if not _coconut_match_check_0:  #229 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #229 (line in Coconut source)
            if TYPE_CHECKING:  #229 (line in Coconut source)
                _coconut_match_set_name_info = _coconut_sentinel  #229 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_sentinel  #229 (line in Coconut source)
                info = _coconut_sentinel  #229 (line in Coconut source)
                req = _coconut_sentinel  #229 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("info" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #229 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("info")  #229 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #229 (line in Coconut source)
                _coconut_match_set_name_info = _coconut_match_temp_3  #229 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_temp_4  #229 (line in Coconut source)
                if not _coconut_match_kwargs:  #229 (line in Coconut source)
                    _coconut_match_check_0 = True  #229 (line in Coconut source)
            if _coconut_match_check_0:  #229 (line in Coconut source)
                info = _coconut_match_set_name_info  #229 (line in Coconut source)
                req = _coconut_match_set_name_req  #229 (line in Coconut source)
                if ":" in info:  #229 (line in Coconut source)

                    user, _colon, password = info.rstrip("@").partition(":")  #230 (line in Coconut source)
                    return _coconut_tail_call_of(applyBasicAuth)(unEscapeString(user), unEscapeString(password), req)  #231 (line in Coconut source)
                else:  #229 (line in Coconut source)
                    _coconut_match_check_0 = False  #229 (line in Coconut source)

        if not _coconut_match_check_0:  #232 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #232 (line in Coconut source)
            if TYPE_CHECKING:  #232 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #232 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_sentinel  #232 (line in Coconut source)
                req = _coconut_sentinel  #232 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #232 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #232 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_temp_5  #232 (line in Coconut source)
                if not _coconut_match_kwargs:  #232 (line in Coconut source)
                    _coconut_match_check_0 = True  #232 (line in Coconut source)
            if _coconut_match_check_0:  #232 (line in Coconut source)
                req = _coconut_match_set_name_req  #232 (line in Coconut source)

                return req  #232 (line in Coconut source)



        if _coconut_match_check_0 is False:  #227 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_user_info:', _coconut_match_args)  #227 (line in Coconut source)




@_coconut_tco  #235 (line in Coconut source)
def _parse_request(url: str) -> Either[InvalidUrlException, Request]:  #235 (line in Coconut source)
    first, space, rest = url.partition(" ")  #236 (line in Coconut source)
    has_method = space and first.isalpha() and first.isupper() and first.isascii()  #237 (line in Coconut source)
    location = rest if has_method else url  #238 (line in Coconut source)
    start = defaultRequest._replace(method=first.encode()) if has_method else defaultRequest  #239 (line in Coconut source)
    _coconut_case_match_to_1 = parseURI(escapeURIString(isAllowedInURI, location))  #240 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #241 (line in Coconut source)
    if TYPE_CHECKING:  #241 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #241 (line in Coconut source)
        _coconut_match_set_name_uri = _coconut_sentinel  #241 (line in Coconut source)
        uri = _coconut_sentinel  #241 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #241 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  #241 (line in Coconut source)
        if _coconut_match_temp_6 is not None:  #241 (line in Coconut source)
            _coconut_match_set_name_uri = _coconut_match_temp_6[0]  #241 (line in Coconut source)
            _coconut_case_match_check_1 = True  #241 (line in Coconut source)
    if _coconut_case_match_check_1:  #241 (line in Coconut source)
        uri = _coconut_match_set_name_uri  #241 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #241 (line in Coconut source)
        return _coconut_tail_call_of(either)(lambda reason: Left(InvalidUrlException(show(uri), reason)), Right, _set_uri(start, uri))  #241 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #242 (line in Coconut source)
        if TYPE_CHECKING:  #242 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #242 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #242 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  #242 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #242 (line in Coconut source)
                _coconut_case_match_check_1 = True  #242 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #242 (line in Coconut source)
            return _coconut_tail_call_of(Left)(InvalidUrlException(location, "Invalid URL"))  #242 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #240 (line in Coconut source)
        if TYPE_CHECKING:  #240 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #240 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Just) or _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #240 (line in Coconut source)
                _coconut.match_already_handled()  #240 (line in Coconut source)
            else:  #240 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #240 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #240 (line in Coconut source)

    raise _coconut_MatchError('match parseURI(escapeURIString(isAllowedInURI, location)):', _coconut_case_match_to_1)  #240 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_request)  #235 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def parseRequest(url: str) -> T.Any:  #245 (line in Coconut source)
    """
    parseRequest :: MonadThrow m => String -> m Request
    -- such as parseRequest("http://a.com"), or parseRequest("POST http://a.com")
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(either)(throwM, pure, _parse_request(url))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRequest)  #245 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def parseRequest_(url: str) -> Request:  #253 (line in Coconut source)
    """
    parseRequest_ :: String -> Request
    -- raises an InvalidUrlException if it isn't valid
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(either)(throw, ident, _parse_request(url))  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRequest_)  #253 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def parseUrlThrow(url: str) -> T.Any:  #261 (line in Coconut source)
    """
    parseUrlThrow :: MonadThrow m => String -> m Request
    -- like parseRequest, for a request that throws unless the response's
    --  status is a 200
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(either)(throwM, _coconut_base_compose(setRequestCheckStatus, (pure, 0, False)), _parse_request(url))  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseUrlThrow)  #261 (line in Coconut source)


parseUrl = parseUrlThrow  #270 (line in Coconut source)


@_coconut_tco  #273 (line in Coconut source)
def requestFromURI(uri: URI) -> T.Any:  #273 (line in Coconut source)
    """
    requestFromURI :: MonadThrow m => URI -> m Request
    """  #276 (line in Coconut source)
    return _coconut_tail_call_of(either)(lambda reason: throwM(InvalidUrlException(show(uri), reason)), pure, _set_uri(defaultRequest, uri))  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requestFromURI)  #273 (line in Coconut source)


@_coconut_tco  #280 (line in Coconut source)
def requestFromURI_(uri: URI) -> Request:  #280 (line in Coconut source)
    """
    requestFromURI_ :: URI -> Request
    """  #283 (line in Coconut source)
    return _coconut_tail_call_of(either)(lambda reason: throw(InvalidUrlException(show(uri), reason)), ident, _set_uri(defaultRequest, uri))  #284 (line in Coconut source)


# Checking responses:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(requestFromURI_)  #280 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def throwErrorStatusCodes(req: Request, res: Response[BodyReader]) -> IO[Unit]:  #289 (line in Coconut source)
    """
    throwErrorStatusCodes :: MonadIO m => Request -> Response BodyReader -> m ()
    -- throws a StatusCodeException, with the start of the body, unless the
    --  status is one of success
    """  #294 (line in Coconut source)
    if statusIsSuccessful(res.responseStatus):  #295 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(())  #295 (line in Coconut source)
    return _coconut_tail_call_of((bind))(brReadSome(res.responseBody, 1024), (lambda start: (  #295 (line in Coconut source)
        _throw_later(HttpExceptionRequest(req, StatusCodeException(fmap(const(()), res), start))))))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwErrorStatusCodes)  #289 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def _throw_later(exc: BaseException) -> IO[T.Any]:  #300 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: throw(exc))  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throw_later)  #300 (line in Coconut source)


@_coconut_tco  #303 (line in Coconut source)
def setRequestCheckStatus(req: Request) -> Request:  #303 (line in Coconut source)
    """
    setRequestCheckStatus :: Request -> Request
    -- throws for a response that isn't a success
    """  #307 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(checkResponse=throwErrorStatusCodes)  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestCheckStatus)  #303 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def setRequestIgnoreStatus(req: Request) -> Request:  #311 (line in Coconut source)
    """
    setRequestIgnoreStatus :: Request -> Request
    -- doesn't throw, whatever the status (the default)
    """  #315 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(checkResponse=defaultRequest.checkResponse)  #316 (line in Coconut source)


# Timeouts:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestIgnoreStatus)  #311 (line in Coconut source)


@_coconut_tco  #321 (line in Coconut source)
def responseTimeoutMicro(microseconds: int) -> ResponseTimeout:  #321 (line in Coconut source)
    """
    responseTimeoutMicro :: Int -> ResponseTimeout
    """  #324 (line in Coconut source)
    return _coconut_tail_call_of(ResponseTimeoutMicro)(microseconds)  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseTimeoutMicro)  #321 (line in Coconut source)


responseTimeoutNone: ResponseTimeout = ResponseTimeoutNone()  #328 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #328 (line in Coconut source)
responseTimeoutDefault: ResponseTimeout = ResponseTimeoutDefault()  #329 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #329 (line in Coconut source)


if TYPE_CHECKING:  #332 (line in Coconut source)
    @_coconut_tco  #332 (line in Coconut source)
    def _seconds(timeout: ResponseTimeout, default: ResponseTimeout) -> _coconut.typing.Optional[float]:  #332 (line in Coconut source)
        """How many seconds to wait, given the manager's timeout, or None for forever."""  #332 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #332 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(timeout: ResponseTimeout, default: ResponseTimeout) -> None:  #332 (line in Coconut source)
        if _coconut.isinstance(timeout, ResponseTimeoutMicro) or _coconut.isinstance(timeout, ResponseTimeoutNone) or _coconut.isinstance(timeout, ResponseTimeoutDefault):  #332 (line in Coconut source)
            pass  #332 (line in Coconut source)
        else:  #332 (line in Coconut source)
            _coconut.match_must_be_total(timeout)  #332 (line in Coconut source)

else:  #332 (line in Coconut source)
    @_coconut_tco  #332 (line in Coconut source)
    @_coconut_match_params('1 timeout, default', {"timeout": 'ResponseTimeout', "default": 'ResponseTimeout', "return": '_coconut.typing.Optional[float]'})  #333 (line in Coconut source)
    def _seconds(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #332 (line in Coconut source)
        """How many seconds to wait, given the manager's timeout, or None for forever."""  #332 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #332 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #332 (line in Coconut source)
        while True:  #332 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #332 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #332 (line in Coconut source)

            if TYPE_CHECKING:  #332 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #332 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #332 (line in Coconut source)
            if not _coconut_match_check_1:  #335 (line in Coconut source)
                if TYPE_CHECKING:  #335 (line in Coconut source)
                    _coconut_match_set_name_microseconds = _coconut_sentinel  #335 (line in Coconut source)
                    microseconds = _coconut_sentinel  #335 (line in Coconut source)
                if _coconut_match_args_len == 2:  #335 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #335 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, ResponseTimeoutMicro):  #335 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, ResponseTimeoutMicro, 'ResponseTimeoutMicro', 1)  #335 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #335 (line in Coconut source)
                            _coconut_match_set_name_microseconds = _coconut_match_temp_9[0]  #335 (line in Coconut source)
                            if not _coconut_match_kwargs:  #335 (line in Coconut source)
                                _coconut_match_check_1 = True  #335 (line in Coconut source)
                if _coconut_match_check_1:  #335 (line in Coconut source)
                    microseconds = _coconut_match_set_name_microseconds  #335 (line in Coconut source)

                    return microseconds / 10**6  #335 (line in Coconut source)

            if not _coconut_match_check_1:  #336 (line in Coconut source)
                if TYPE_CHECKING:  #336 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #336 (line in Coconut source)
                if _coconut_match_args_len == 2:  #336 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #336 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, ResponseTimeoutNone):  #336 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, ResponseTimeoutNone, 'ResponseTimeoutNone', 0)  #336 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #336 (line in Coconut source)
                            if not _coconut_match_kwargs:  #336 (line in Coconut source)
                                _coconut_match_check_1 = True  #336 (line in Coconut source)
                if _coconut_match_check_1:  #336 (line in Coconut source)

                    return None  #336 (line in Coconut source)

            if not _coconut_match_check_1:  #337 (line in Coconut source)
                if TYPE_CHECKING:  #337 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #337 (line in Coconut source)
                if _coconut_match_args_len == 2:  #337 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #337 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1]  #337 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_12, ResponseTimeoutDefault)) and (_coconut.isinstance(_coconut_match_temp_13, ResponseTimeoutDefault)):  #337 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, ResponseTimeoutDefault, 'ResponseTimeoutDefault', 0)  #337 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_13, ResponseTimeoutDefault, 'ResponseTimeoutDefault', 0)  #337 (line in Coconut source)
                        if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_15 is not None):  #337 (line in Coconut source)
                            if not _coconut_match_kwargs:  #337 (line in Coconut source)
                                _coconut_match_check_1 = True  #337 (line in Coconut source)
                if _coconut_match_check_1:  #337 (line in Coconut source)

                    return 30  #337 (line in Coconut source)

            if not _coconut_match_check_1:  #338 (line in Coconut source)
                if TYPE_CHECKING:  #338 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #338 (line in Coconut source)
                    _coconut_match_set_name_default = _coconut_sentinel  #338 (line in Coconut source)
                    default = _coconut_sentinel  #338 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("default" in _coconut_match_kwargs)):  #338 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #338 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("default")  #338 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, ResponseTimeoutDefault):  #338 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_16, ResponseTimeoutDefault, 'ResponseTimeoutDefault', 0)  #338 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_17  #338 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #338 (line in Coconut source)
                            if not _coconut_match_kwargs:  #338 (line in Coconut source)
                                _coconut_match_check_1 = True  #338 (line in Coconut source)
                if _coconut_match_check_1:  #338 (line in Coconut source)
                    default = _coconut_match_set_name_default  #338 (line in Coconut source)

                    try:  #338 (line in Coconut source)
                        _coconut_tre_check_0 = _seconds is _coconut_recursive_func_0  #338 (line in Coconut source)
                    except _coconut.NameError:  #338 (line in Coconut source)
                        _coconut_tre_check_0 = False  #338 (line in Coconut source)
                    if _coconut_tre_check_0:  #338 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(default, ResponseTimeoutDefault())  #338 (line in Coconut source)
                        continue  #338 (line in Coconut source)
                    else:  #338 (line in Coconut source)
                        return _coconut_tail_call_of(_seconds)(default, ResponseTimeoutDefault())  #338 (line in Coconut source)



# Proxies:


            if _coconut_match_check_1 is False:  #332 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _seconds:', _coconut_match_args)  #332 (line in Coconut source)
            return None  #332 (line in Coconut source)

    _coconut_recursive_func_0 = _seconds  #332 (line in Coconut source)



if TYPE_CHECKING:  #343 (line in Coconut source)
    ProxyOverride: _coconut.typing.TypeAlias = '_coconut.typing.Callable[[Request], Request]'  #343 (line in Coconut source)
else:  #343 (line in Coconut source)
    ProxyOverride = _coconut_type_alias('ProxyOverride', '_coconut.typing.Callable[[Request], Request]', _coconut.globals())  #343 (line in Coconut source)


#: proxyFromRequest :: ProxyOverride
#: -- whatever the request says
proxyFromRequest: ProxyOverride = ident  #347 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #347 (line in Coconut source)


@_coconut_tco  #350 (line in Coconut source)
def noProxy(req: Request) -> Request:  #350 (line in Coconut source)
    """
    noProxy :: ProxyOverride
    """  #353 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(proxy=nothing)  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noProxy)  #350 (line in Coconut source)


def useProxy(proxy: Proxy) -> ProxyOverride:  #357 (line in Coconut source)
    """
    useProxy :: Proxy -> ProxyOverride
    -- for every request
    """  #361 (line in Coconut source)
    return _coconut.operator.methodcaller("_replace", proxy=Just(proxy))  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(useProxy)  #357 (line in Coconut source)


def proxyEnvironment(fallback: Maybe[Proxy]) -> ProxyOverride:  #365 (line in Coconut source)
    """
    proxyEnvironment :: Maybe Proxy -> ProxyOverride
    -- what the http_proxy, https_proxy, and no_proxy environment variables
    --  say (or the system's settings), and the fallback if they don't
    """  #370 (line in Coconut source)
    return _coconut_partial(_from_environment, fallback)  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(proxyEnvironment)  #365 (line in Coconut source)


@_coconut_tco  #374 (line in Coconut source)
def _from_environment(fallback: Maybe[Proxy], req: Request) -> Request:  #374 (line in Coconut source)
    address = _urllib.getproxies().get("https" if req.secure else "http")  #375 (line in Coconut source)
    host = strippedHostName(req.host).decode("latin-1")  #376 (line in Coconut source)
    if address is None:  #377 (line in Coconut source)
        return _coconut_tail_call_of(req._replace)(proxy=fallback)  #378 (line in Coconut source)
    if _urllib.proxy_bypass(host):  #379 (line in Coconut source)
        return _coconut_tail_call_of(noProxy)(req)  #380 (line in Coconut source)
    server = parseRequest_(address if "://" in address else "http://" + address)  #381 (line in Coconut source)
    auth = [(hProxyAuthorization, value) for name, value in server.requestHeaders if name == hAuthorization]  #382 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(proxy=Just(Proxy(server.host, server.port)), requestHeaders=[*auth, *req.requestHeaders])  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_environment)  #374 (line in Coconut source)


def strippedHostName(host: bytes) -> bytes:  #386 (line in Coconut source)
    """
    strippedHostName :: String -> String
    -- without the brackets of an IPv6 address
    """  #390 (line in Coconut source)
    return host[1:-1] if host.startswith(b"[") and host.endswith(b"]") else host  #391 (line in Coconut source)


#: defaultProxy :: ProxyOverride
if not TYPE_CHECKING: _coconut_lazy_annotate_def(strippedHostName)  #386 (line in Coconut source)


defaultProxy: ProxyOverride = proxyEnvironment(nothing)  #395 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #395 (line in Coconut source)


# Managers:

class ManagerSettings(_coconut.typing.NamedTuple("ManagerSettings", [("managerConnCount", 'int'), ("managerIdleConnectionCount", 'int'), ("managerResponseTimeout", 'ResponseTimeout'), ("managerModifyRequest", '_coconut.typing.Callable[[Request], IO[Request]]'), ("managerModifyResponse", '_coconut.typing.Callable[[Response[BodyReader]], IO[Response[BodyReader]]]'), ("managerProxyInsecure", 'ProxyOverride'), ("managerProxySecure", 'ProxyOverride'), ("managerTlsContext", '_coconut.typing.Optional[(_coconut.typing.Callable[[], _ssl.SSLContext])]')])):  #400 (line in Coconut source)
    """
    data ManagerSettings
    -- managerConnCount is how many idle connections to keep for each host.
    --  Without a managerTlsContext (which tlsManagerSettings has), there's
    --  no https.
    """  #415 (line in Coconut source)


#: defaultManagerSettings :: ManagerSettings
#: -- only for http: use tlsManagerSettings for https too
    __slots__ = ()  #400 (line in Coconut source)
    _coconut_is_data = True  #400 (line in Coconut source)
    __match_args__ = ('managerConnCount', 'managerIdleConnectionCount', 'managerResponseTimeout', 'managerModifyRequest', 'managerModifyResponse', 'managerProxyInsecure', 'managerProxySecure', 'managerTlsContext')  #400 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #400 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #400 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #400 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #400 (line in Coconut source)
    def __eq__(self, other):  #400 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #400 (line in Coconut source)
    def __hash__(self):  #400 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #400 (line in Coconut source)
    if not TYPE_CHECKING:  #400 (line in Coconut source)
        managerConnCount: int  #400 (line in Coconut source)
        managerIdleConnectionCount: int  #400 (line in Coconut source)
        managerResponseTimeout: ResponseTimeout  #400 (line in Coconut source)
        managerModifyRequest: _coconut.typing.Callable[[Request], IO[Request]]  #400 (line in Coconut source)
        managerModifyResponse: _coconut.typing.Callable[[Response[BodyReader]], IO[Response[BodyReader]]]  #400 (line in Coconut source)
        managerProxyInsecure: ProxyOverride  #400 (line in Coconut source)
        managerProxySecure: ProxyOverride  #400 (line in Coconut source)
        managerTlsContext: _coconut.typing.Optional[(_coconut.typing.Callable[[], _ssl.SSLContext])]  #400 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #400 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #400 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #400 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #400 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #400 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (managerConnCount, managerIdleConnectionCount, managerResponseTimeout, managerModifyRequest, managerModifyResponse, managerProxyInsecure, managerProxySecure, managerTlsContext,) = _coconut.data_field_getters(8)  #400 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #400 (line in Coconut source)
    def __new__(cls,  #400 (line in Coconut source)
        managerConnCount: int=10,  #401 (line in Coconut source)
        managerIdleConnectionCount: int=512,  #402 (line in Coconut source)
        managerResponseTimeout: ResponseTimeout=ResponseTimeoutDefault(),  #403 (line in Coconut source)
        managerModifyRequest: _coconut.typing.Callable[[Request], IO[Request]]=IO.__pure__,  #404 (line in Coconut source)
        managerModifyResponse: _coconut.typing.Callable[[Response[BodyReader]], IO[Response[BodyReader]]]=IO.__pure__,  #405 (line in Coconut source)
        managerProxyInsecure: ProxyOverride=defaultProxy,  #406 (line in Coconut source)
        managerProxySecure: ProxyOverride=defaultProxy,  #407 (line in Coconut source)
        managerTlsContext: _coconut.typing.Optional[(_coconut.typing.Callable[[], _ssl.SSLContext])]=None):  #408 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (managerConnCount, managerIdleConnectionCount, managerResponseTimeout, managerModifyRequest, managerModifyResponse, managerProxyInsecure, managerProxySecure, managerTlsContext))  #400 (line in Coconut source)
    if not TYPE_CHECKING:  #400 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7]}  #400 (line in Coconut source)
        _field_defaults = {"managerConnCount": __new__.__defaults__[0], "managerIdleConnectionCount": __new__.__defaults__[1], "managerResponseTimeout": __new__.__defaults__[2], "managerModifyRequest": __new__.__defaults__[3], "managerModifyResponse": __new__.__defaults__[4], "managerProxyInsecure": __new__.__defaults__[5], "managerProxySecure": __new__.__defaults__[6], "managerTlsContext": __new__.__defaults__[7]}  #400 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('managerConnCount', 'managerIdleConnectionCount', 'managerResponseTimeout', 'managerModifyRequest', 'managerModifyResponse', 'managerProxyInsecure', 'managerProxySecure', 'managerTlsContext'))  #400 (line in Coconut source)

defaultManagerSettings: ManagerSettings = ManagerSettings()  #420 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #420 (line in Coconut source)


@_coconut_tco  #423 (line in Coconut source)
def managerSetProxy(override: ProxyOverride, settings: ManagerSettings) -> ManagerSettings:  #423 (line in Coconut source)
    """
    managerSetProxy :: ProxyOverride -> ManagerSettings -> ManagerSettings
    """  #426 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(managerProxyInsecure=override, managerProxySecure=override)  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(managerSetProxy)  #423 (line in Coconut source)


@_coconut_tco  #430 (line in Coconut source)
def managerSetInsecureProxy(override: ProxyOverride, settings: ManagerSettings) -> ManagerSettings:  #430 (line in Coconut source)
    """
    managerSetInsecureProxy :: ProxyOverride -> ManagerSettings -> ManagerSettings
    -- for http
    """  #434 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(managerProxyInsecure=override)  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(managerSetInsecureProxy)  #430 (line in Coconut source)


@_coconut_tco  #438 (line in Coconut source)
def managerSetSecureProxy(override: ProxyOverride, settings: ManagerSettings) -> ManagerSettings:  #438 (line in Coconut source)
    """
    managerSetSecureProxy :: ProxyOverride -> ManagerSettings -> ManagerSettings
    -- for https
    """  #442 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(managerProxySecure=override)  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(managerSetSecureProxy)  #438 (line in Coconut source)


if TYPE_CHECKING:  #446 (line in Coconut source)
    _Key: _coconut.typing.TypeAlias = '(_coconut.typing.Tuple[bool, bytes, int, Maybe[Proxy]])'  #446 (line in Coconut source)
else:  #446 (line in Coconut source)
    _Key = _coconut_type_alias('_Key', '(_coconut.typing.Tuple[bool, bytes, int, Maybe[Proxy]])', _coconut.globals())  #446 (line in Coconut source)


#: how long to keep a connection that isn't being used, in seconds
_IDLE = 30  #449 (line in Coconut source)


class Manager():  #452 (line in Coconut source)
    """
    data Manager
    -- what makes connections, and keeps them once they've been used, so
    --  that later requests are faster; make one, and share it
    """  #457 (line in Coconut source)
    __slots__ = ("settings", "tls", "_idle", "_lock")  #458 (line in Coconut source)

    def __init__(self, settings: ManagerSettings) -> None:  #460 (line in Coconut source)
        self.settings = settings  # NOQA (a manager's state)  #461 (line in Coconut source)
        self.tls = settings.managerTlsContext() if settings.managerTlsContext is not None else None  # NOQA (a manager's state)  #462 (line in Coconut source)
        self._idle: _coconut.typing.Sequence[(_coconut.typing.Tuple[_Key, float, _H.Connection])] = ()  # NOQA (the connections that aren't being used)  #463 (line in Coconut source)
        self._lock = _threading.Lock()  # NOQA (a manager's state)  #464 (line in Coconut source)


    @_coconut_tco  #466 (line in Coconut source)
    def _swap(self, func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #466 (line in Coconut source)
        """Update the idle connections with a function that also gives a result."""  #467 (line in Coconut source)
        def swapped() -> T.Any:  #468 (line in Coconut source)
            with self._lock:  #469 (line in Coconut source)
                idle, result = func(self._idle)  #470 (line in Coconut source)
                self._idle = idle  # NOQA (the connections that aren't being used)  #471 (line in Coconut source)
                return result  #472 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(swapped, None, {"T": lambda: T})  #468 (line in Coconut source)


        return _coconut_tail_call_of(_masked)(swapped)  #473 (line in Coconut source)


    @_coconut_tco  #475 (line in Coconut source)
    def take(self, key: _Key) -> _coconut.typing.Optional[_H.Connection]:  #475 (line in Coconut source)
        """An idle connection, if there's one that still works."""  #476 (line in Coconut source)
        def pick(idle: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #477 (line in Coconut source)
            _coconut_where_found_0 = next((item for item in reversed(idle) if item[0] == key), None)  #479 (line in Coconut source)
            return ([item for item in idle if item is not _coconut_where_found_0], _coconut_where_found_0)  #478 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(pick, None, {"T": lambda: T, "_coconut": lambda: _coconut})  #477 (line in Coconut source)


        found = self._swap(pick)  #480 (line in Coconut source)
        if found is None:  #481 (line in Coconut source)
            return None  #482 (line in Coconut source)
        _found_key, since, connection = found  #483 (line in Coconut source)
        if _time.monotonic() - since < _IDLE and not connection.is_stale():  #484 (line in Coconut source)
            return connection  #485 (line in Coconut source)
        connection.close()  #486 (line in Coconut source)
        return _coconut_tail_call_of(self.take)(key)  #487 (line in Coconut source)


    def put(self, key: _Key, connection: _H.Connection) -> None:  #489 (line in Coconut source)
        """Keep a connection that's been used, closing any that there are too many of or that are too old."""  #490 (line in Coconut source)
        connection.set_timeout(None)  #491 (line in Coconut source)
        now = _time.monotonic()  #492 (line in Coconut source)
        def add(idle: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #493 (line in Coconut source)
            _coconut_where_items_0 = (*idle, (key, now, connection))  #495 (line in Coconut source)
            _coconut_where_fresh_0 = [item for item in _coconut_where_items_0 if now - item[1] < _IDLE]  #496 (line in Coconut source)
            _coconut_where_same_0 = [item for item in _coconut_where_fresh_0 if item[0] == key][-self.settings.managerConnCount:]  #497 (line in Coconut source)
            _coconut_where_others_0 = [item for item in _coconut_where_fresh_0 if item[0] != key]  #498 (line in Coconut source)
            _coconut_where_kept_0 = (*_coconut_where_others_0, *_coconut_where_same_0)[-self.settings.managerIdleConnectionCount:]  #499 (line in Coconut source)
            return (_coconut_where_kept_0, [item for item in _coconut_where_items_0 if item not in _coconut_where_kept_0])  #494 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(add, None, {"T": lambda: T, "_coconut": lambda: _coconut})  #493 (line in Coconut source)


        consume((old.close() for _, _, old in self._swap(add)))  #500 (line in Coconut source)


    def close(self) -> None:  #502 (line in Coconut source)
        consume((connection.close() for _, _, connection in self._swap(lambda idle: ((), idle))))  #503 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #503 (line in Coconut source)

@_coconut_tco  #506 (line in Coconut source)
def newManager(settings: ManagerSettings) -> IO[Manager]:  #506 (line in Coconut source)
    """
    newManager :: ManagerSettings -> IO Manager
    """  #509 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Manager(settings))  #510 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newManager)  #506 (line in Coconut source)


@_coconut_tco  #513 (line in Coconut source)
def closeManager(manager: Manager) -> IO[Unit]:  #513 (line in Coconut source)
    """
    closeManager :: Manager -> IO ()
    -- (which Haskell does by itself, and there's no need to here either)
    """  #517 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (() if (__coconut_none_coalesce_0__ := manager.close()) is None else __coconut_none_coalesce_0__))  #518 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeManager)  #513 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #521 (line in Coconut source)

@_coconut_tco  #521 (line in Coconut source)
def withManager(settings: ManagerSettings, use: _coconut.typing.Callable[[Manager], IO[_coconut_typevar_A_0]]) -> IO[_coconut_typevar_A_0]:  #521 (line in Coconut source)
    """
    withManager :: ManagerSettings -> (Manager -> IO a) -> IO a
    """  #524 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(newManager(settings), closeManager, use)  #525 (line in Coconut source)


# Connecting:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(withManager)  #521 (line in Coconut source)


def _host_and_port(req: Request) -> bytes:  #530 (line in Coconut source)
    return b"%b:%d" % (req.host, req.port)  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_host_and_port)  #530 (line in Coconut source)


def _tunnel(connection: _H.Connection, req: Request, proxy: Proxy) -> None:  #533 (line in Coconut source)
    """Have the proxy connect to where the request's going, for https."""  #534 (line in Coconut source)
    auth = [header for header in req.requestHeaders if header[0] == hProxyAuthorization]  #535 (line in Coconut source)
    address = _host_and_port(req)  #536 (line in Coconut source)
    connection.send(b"CONNECT %b HTTP/1.1\r\n" % address + _H.render_headers([(hHost, address), *auth]))  #537 (line in Coconut source)
    _version, status, _headers = _read_head(connection)  #538 (line in Coconut source)
    if not statusIsSuccessful(status):  #539 (line in Coconut source)
        raise HttpExceptionRequest(req, ProxyConnectException(proxy.proxyHost, proxy.proxyPort, status))  #540 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tunnel)  #533 (line in Coconut source)


def _connect(manager: Manager, req: Request, seconds: _coconut.typing.Optional[float]) -> _H.Connection:  #543 (line in Coconut source)
    if req.secure and manager.tls is None:  #544 (line in Coconut source)
        raise HttpExceptionRequest(req, TlsNotSupported())  #545 (line in Coconut source)
    proxy = maybe(None, ident, req.proxy)  #546 (line in Coconut source)
    host, port = (req.host, req.port) if proxy is None else (proxy.proxyHost, proxy.proxyPort)  #547 (line in Coconut source)
    try:  #548 (line in Coconut source)
        sock = _H.connect_tcp(strippedHostName(host).decode("latin-1"), port, seconds)  #549 (line in Coconut source)
    except (TimeoutError, _socket.timeout):  #550 (line in Coconut source)
        raise HttpExceptionRequest(req, ConnectionTimeout()) from None  #551 (line in Coconut source)
    except (OSError, UnicodeError) as exc:  #552 (line in Coconut source)
        raise HttpExceptionRequest(req, ConnectionFailure(exc)) from exc  #553 (line in Coconut source)
    try:  #554 (line in Coconut source)
        if manager.tls is None or not req.secure:  #555 (line in Coconut source)
            return _H.Connection(sock)  #556 (line in Coconut source)
        if proxy is not None:  #557 (line in Coconut source)
            tunnel = _H.Connection(sock)  #558 (line in Coconut source)
            tunnel.set_timeout(seconds)  #559 (line in Coconut source)
            _tunnel(tunnel, req, proxy)  #560 (line in Coconut source)
        sock.settimeout(seconds)  #561 (line in Coconut source)
        return _H.Connection(manager.tls.wrap_socket(sock, server_hostname=strippedHostName(req.host).decode("latin-1")))  #562 (line in Coconut source)
    except HttpException:  #563 (line in Coconut source)
        sock.close()  #564 (line in Coconut source)
        raise  #565 (line in Coconut source)
    except BaseException as err:  #566 (line in Coconut source)
        sock.close()  #567 (line in Coconut source)
        raise _reraised(req, err)  #568 (line in Coconut source)


# Sending requests, and reading responses:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_connect)  #543 (line in Coconut source)


if TYPE_CHECKING:  #573 (line in Coconut source)
    _Head: _coconut.typing.TypeAlias = '(_coconut.typing.Tuple[HttpVersion, Status, _coconut.typing.Sequence[Header]])'  #573 (line in Coconut source)
else:  #573 (line in Coconut source)
    _Head = _coconut_type_alias('_Head', '(_coconut.typing.Tuple[HttpVersion, Status, _coconut.typing.Sequence[Header]])', _coconut.globals())  #573 (line in Coconut source)



def _parse_status_line(line: bytes) -> (_coconut.typing.Tuple[HttpVersion, Status]):  #576 (line in Coconut source)
    version, _space, rest = line.partition(b" ")  #577 (line in Coconut source)
    code, _space2, message = rest.partition(b" ")  #578 (line in Coconut source)
    major, dot, minor = version.removeprefix(b"HTTP/").partition(b".") if version.startswith(b"HTTP/") else (b"", b"", b"")  #579 (line in Coconut source)
    if not (dot and major.isdigit() and minor.isdigit() and len(code) == 3 and code.isdigit()):  #580 (line in Coconut source)
        raise _BadStatusLine(line)  #581 (line in Coconut source)
    return (HttpVersion(int(major), int(minor)), Status(int(code), message))  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_status_line)  #576 (line in Coconut source)


class _BadStatusLine(_H.HttpError):  #585 (line in Coconut source)
    """The first line of a response (this exception's argument) isn't one."""  #586 (line in Coconut source)


def _read_head(connection: _H.Connection) -> _Head:  #589 (line in Coconut source)
    version, status = _parse_status_line(_H.read_line(connection))  #590 (line in Coconut source)
    return (version, status, _H.read_headers(connection))  #591 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_head)  #589 (line in Coconut source)


@_coconut_tco  #594 (line in Coconut source)
def _final_head(connection: _H.Connection, hints: _coconut.typing.Sequence[Header]) -> (_coconut.typing.Tuple[_Head, _coconut.typing.Sequence[Header]]):  #594 (line in Coconut source)
    """The start of a response, after any that only say that there's one coming, and the headers of any early hints."""  #595 (line in Coconut source)
    while True:  #594 (line in Coconut source)
        head = _read_head(connection)  #596 (line in Coconut source)
        code = head[1].statusCode  #597 (line in Coconut source)
        if 100 <= code < 200 and code != 101:  #598 (line in Coconut source)
            try:  #599 (line in Coconut source)
                _coconut_tre_check_0 = _final_head is _coconut_recursive_func_1  #599 (line in Coconut source)
            except _coconut.NameError:  #599 (line in Coconut source)
                _coconut_tre_check_0 = False  #599 (line in Coconut source)
            if _coconut_tre_check_0:  #599 (line in Coconut source)
                (connection, hints,) = (connection, [*hints, *head[2]] if code == 103 else hints,)  #599 (line in Coconut source)
                continue  #599 (line in Coconut source)
            else:  #599 (line in Coconut source)
                return _coconut_tail_call_of(_final_head)(connection, [*hints, *head[2]] if code == 103 else hints)  #599 (line in Coconut source)

        return (head, hints)  #600 (line in Coconut source)
        return None  #594 (line in Coconut source)


_coconut_recursive_func_1 = _final_head  #594 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_final_head)  #594 (line in Coconut source)


@_coconut_tco  #603 (line in Coconut source)
def _as_http_exception(req: Request, err: BaseException) -> BaseException:  #603 (line in Coconut source)
    _coconut_case_match_to_2 = err  #604 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #605 (line in Coconut source)
    if TYPE_CHECKING:  #605 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #605 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, TimeoutError):  #605 (line in Coconut source)
        _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_2, TimeoutError, 'TimeoutError', 0)  #605 (line in Coconut source)
        if _coconut_match_temp_19 is not None:  #605 (line in Coconut source)
            _coconut_case_match_check_2 = True  #605 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #605 (line in Coconut source)
        return _coconut_tail_call_of(HttpExceptionRequest)(req, ResponseTimeoutException())  #605 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #606 (line in Coconut source)
        if TYPE_CHECKING:  #606 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #606 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _H.ClosedEarly):  #606 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_2, _H.ClosedEarly, '_H.ClosedEarly', 0)  #606 (line in Coconut source)
            if _coconut_match_temp_20 is not None:  #606 (line in Coconut source)
                _coconut_case_match_check_2 = True  #606 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #606 (line in Coconut source)
            return _coconut_tail_call_of(HttpExceptionRequest)(req, NoResponseDataReceived())  #606 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #607 (line in Coconut source)
        if TYPE_CHECKING:  #607 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #607 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _H.IncompleteHead):  #607 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_2, _H.IncompleteHead, '_H.IncompleteHead', 0)  #607 (line in Coconut source)
            if _coconut_match_temp_21 is not None:  #607 (line in Coconut source)
                _coconut_case_match_check_2 = True  #607 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #607 (line in Coconut source)
            return _coconut_tail_call_of(HttpExceptionRequest)(req, IncompleteHeaders())  #607 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #608 (line in Coconut source)
        if TYPE_CHECKING:  #608 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #608 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _H.LineTooLong):  #608 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_2, _H.LineTooLong, '_H.LineTooLong', 0)  #608 (line in Coconut source)
            if _coconut_match_temp_22 is not None:  #608 (line in Coconut source)
                _coconut_case_match_check_2 = True  #608 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #608 (line in Coconut source)
            return _coconut_tail_call_of(HttpExceptionRequest)(req, OverlongHeaders())  #608 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #609 (line in Coconut source)
        if TYPE_CHECKING:  #609 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #609 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _H.TooManyHeaders):  #609 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_2, _H.TooManyHeaders, '_H.TooManyHeaders', 0)  #609 (line in Coconut source)
            if _coconut_match_temp_23 is not None:  #609 (line in Coconut source)
                _coconut_case_match_check_2 = True  #609 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #609 (line in Coconut source)
            return _coconut_tail_call_of(HttpExceptionRequest)(req, TooManyHeaderFields())  #609 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #610 (line in Coconut source)
        if TYPE_CHECKING:  #610 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #610 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _H.BadHeader):  #610 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_2, _H.BadHeader, '_H.BadHeader', 0)  #610 (line in Coconut source)
            if _coconut_match_temp_24 is not None:  #610 (line in Coconut source)
                _coconut_case_match_check_2 = True  #610 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #610 (line in Coconut source)
            return _coconut_tail_call_of(HttpExceptionRequest)(req, InvalidHeader(err.args[0]))  #610 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #611 (line in Coconut source)
        if TYPE_CHECKING:  #611 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #611 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _BadStatusLine):  #611 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_match_fields(_coconut_case_match_to_2, _BadStatusLine, '_BadStatusLine', 0)  #611 (line in Coconut source)
            if _coconut_match_temp_25 is not None:  #611 (line in Coconut source)
                _coconut_case_match_check_2 = True  #611 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #611 (line in Coconut source)
            return _coconut_tail_call_of(HttpExceptionRequest)(req, InvalidStatusLine(err.args[0]))  #611 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #612 (line in Coconut source)
        if TYPE_CHECKING:  #612 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #612 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _H.BadChunk):  #612 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_2, _H.BadChunk, '_H.BadChunk', 0)  #612 (line in Coconut source)
            if _coconut_match_temp_26 is not None:  #612 (line in Coconut source)
                _coconut_case_match_check_2 = True  #612 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #612 (line in Coconut source)
            return _coconut_tail_call_of(HttpExceptionRequest)(req, InvalidChunkHeaders())  #612 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #613 (line in Coconut source)
        if TYPE_CHECKING:  #613 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #613 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _H.BodyTooShort):  #613 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_2, _H.BodyTooShort, '_H.BodyTooShort', 0)  #613 (line in Coconut source)
            if _coconut_match_temp_27 is not None:  #613 (line in Coconut source)
                _coconut_case_match_check_2 = True  #613 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #613 (line in Coconut source)
            return _coconut_tail_call_of(HttpExceptionRequest)(req, ResponseBodyTooShort(*err.args))  #613 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #614 (line in Coconut source)
        if TYPE_CHECKING:  #614 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #614 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _zlib.error):  #614 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_match_fields(_coconut_case_match_to_2, _zlib.error, '_zlib.error', 0)  #614 (line in Coconut source)
            if _coconut_match_temp_28 is not None:  #614 (line in Coconut source)
                _coconut_case_match_check_2 = True  #614 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #614 (line in Coconut source)
            return _coconut_tail_call_of(HttpExceptionRequest)(req, HttpZlibException(err))  #614 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #615 (line in Coconut source)
        if TYPE_CHECKING:  #615 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #615 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, ConnectionResetError):  #615 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_match_fields(_coconut_case_match_to_2, ConnectionResetError, 'ConnectionResetError', 0)  #615 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #615 (line in Coconut source)
                _coconut_case_match_check_2 = True  #615 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #615 (line in Coconut source)
            return _coconut_tail_call_of(HttpExceptionRequest)(req, ConnectionClosed())  #615 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #616 (line in Coconut source)
        if TYPE_CHECKING:  #616 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #616 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, OSError):  #616 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_match_fields(_coconut_case_match_to_2, OSError, 'OSError', 0)  #616 (line in Coconut source)
            if _coconut_match_temp_30 is not None:  #616 (line in Coconut source)
                _coconut_case_match_check_2 = True  #616 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #616 (line in Coconut source)
            return _coconut_tail_call_of(HttpExceptionRequest)(req, InternalException(err))  #616 (line in Coconut source)
    return err  #617 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_http_exception)  #603 (line in Coconut source)


def _reraised(req: Request, err: BaseException) -> BaseException:  #620 (line in Coconut source)
    """What to raise for what went wrong, with that as its cause."""  #621 (line in Coconut source)
    exc = _as_http_exception(req, err)  #622 (line in Coconut source)
    if exc is not err:  #623 (line in Coconut source)
        exc.__cause__ = err  # NOQA (as raise ... from err would, but not for err itself)  #624 (line in Coconut source)
    return exc  #625 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reraised)  #620 (line in Coconut source)


def _send_stream(connection: _H.Connection, framed: _coconut.typing.Callable[[bytes], bytes], popper: Popper) -> int:  #628 (line in Coconut source)
    """Send each piece of a body, returning how long it was."""  #629 (line in Coconut source)
    pieces = iter(lambda: unIO(popper), b"")  #630 (line in Coconut source)
    return sum((_send_piece(connection, framed, piece) for piece in pieces))  #631 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_stream)  #628 (line in Coconut source)


def _send_piece(connection: _H.Connection, framed: _coconut.typing.Callable[[bytes], bytes], piece: bytes) -> int:  #634 (line in Coconut source)
    return (len(piece) if (__coconut_none_coalesce_1__ := connection.send(framed(piece))) is None else __coconut_none_coalesce_1__)  #635 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_piece)  #634 (line in Coconut source)


if TYPE_CHECKING:  #638 (line in Coconut source)
    _Sending: _coconut.typing.TypeAlias = '(_coconut.typing.Tuple[_coconut.typing.Sequence[Header], _coconut.typing.Callable[[_H.Connection], None]])'  #638 (line in Coconut source)
else:  #638 (line in Coconut source)
    _Sending = _coconut_type_alias('_Sending', '(_coconut.typing.Tuple[_coconut.typing.Sequence[Header], _coconut.typing.Callable[[_H.Connection], None]])', _coconut.globals())  #638 (line in Coconut source)



def _send_exactly(req: Request, size: int, connection: _H.Connection, popper: Popper) -> Unit:  #641 (line in Coconut source)
    actual = _send_stream(connection, ident, popper)  #642 (line in Coconut source)
    if actual != size:  #643 (line in Coconut source)
        raise HttpExceptionRequest(req, WrongRequestBodyStreamSize(size, actual))  #644 (line in Coconut source)
    return ()  #645 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_exactly)  #641 (line in Coconut source)


def _send_chunked(connection: _H.Connection, popper: Popper) -> Unit:  #648 (line in Coconut source)
    _send_stream(connection, _H.as_chunk, popper)  #649 (line in Coconut source)
    connection.send(_H.LAST_CHUNK)  #650 (line in Coconut source)
    return ()  #651 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_chunked)  #648 (line in Coconut source)


if TYPE_CHECKING:  #654 (line in Coconut source)
    @_coconut_tco  #654 (line in Coconut source)
    def _sending(req: Request, body: RequestBody) -> _Sending:  #654 (line in Coconut source)
        """The headers that say how long the body is, and how to send it after them."""  #654 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #654 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(req: Request, body: RequestBody) -> None:  #654 (line in Coconut source)
        if _coconut.isinstance(body, RequestBodyLBS) or _coconut.isinstance(body, RequestBodyBS) or _coconut.isinstance(body, RequestBodyBuilder) or _coconut.isinstance(body, RequestBodyStream) or _coconut.isinstance(body, RequestBodyStreamChunked) or _coconut.isinstance(body, RequestBodyIO):  #654 (line in Coconut source)
            pass  #654 (line in Coconut source)
        else:  #654 (line in Coconut source)
            _coconut.match_must_be_total(body)  #654 (line in Coconut source)

else:  #654 (line in Coconut source)
    @_coconut_tco  #654 (line in Coconut source)
    @_coconut_match_params('2 req, body', {"req": 'Request', "body": 'RequestBody', "return": '_Sending'})  #655 (line in Coconut source)
    def _sending(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #654 (line in Coconut source)
        """The headers that say how long the body is, and how to send it after them."""  #654 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #654 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #654 (line in Coconut source)

        if TYPE_CHECKING:  #654 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #654 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #654 (line in Coconut source)
        if not _coconut_match_check_2:  #657 (line in Coconut source)
            if TYPE_CHECKING:  #657 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_sentinel  #657 (line in Coconut source)
                _coconut_match_set_name_contents = _coconut_sentinel  #657 (line in Coconut source)
                req = _coconut_sentinel  #657 (line in Coconut source)
                contents = _coconut_sentinel  #657 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("req" not in _coconut_match_kwargs):  #657 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_args[0]  #657 (line in Coconut source)
                if not _coconut_match_kwargs:  #657 (line in Coconut source)
                    _coconut_match_check_2 = True  #657 (line in Coconut source)
            if _coconut_match_check_2:  #657 (line in Coconut source)
                _coconut_match_check_2 = False  #657 (line in Coconut source)
                if not _coconut_match_check_2:  #657 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[1]  #657 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_31, RequestBodyLBS):  #657 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, RequestBodyLBS, 'RequestBodyLBS', 1)  #657 (line in Coconut source)
                        if _coconut_match_temp_32 is not None:  #657 (line in Coconut source)
                            _coconut_match_set_name_contents = _coconut_match_temp_32[0]  #657 (line in Coconut source)
                            _coconut_match_check_2 = True  #657 (line in Coconut source)
                    if _coconut_match_check_2:  #657 (line in Coconut source)
                        contents = _coconut_match_set_name_contents  #657 (line in Coconut source)

                if not _coconut_match_check_2:  #657 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[1]  #657 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_33, RequestBodyBS):  #657 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, RequestBodyBS, 'RequestBodyBS', 1)  #657 (line in Coconut source)
                        if _coconut_match_temp_34 is not None:  #657 (line in Coconut source)
                            _coconut_match_set_name_contents = _coconut_match_temp_34[0]  #657 (line in Coconut source)
                            _coconut_match_check_2 = True  #657 (line in Coconut source)
                    if _coconut_match_check_2:  #657 (line in Coconut source)
                        contents = _coconut_match_set_name_contents  #657 (line in Coconut source)


            if _coconut_match_check_2:  #657 (line in Coconut source)
                req = _coconut_match_set_name_req  #657 (line in Coconut source)

                return ([(hContentLength, b"%d" % len(contents)),] if contents or req.method not in (b"GET", b"HEAD") else [],  #658 (line in Coconut source)
                    lambda connection: connection.send(contents))  #659 (line in Coconut source)

        if not _coconut_match_check_2:  #661 (line in Coconut source)
            if TYPE_CHECKING:  #661 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #661 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_sentinel  #661 (line in Coconut source)
                _coconut_match_set_name_builder = _coconut_sentinel  #661 (line in Coconut source)
                req = _coconut_sentinel  #661 (line in Coconut source)
                builder = _coconut_sentinel  #661 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("req" not in _coconut_match_kwargs):  #661 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_args[0]  #661 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1]  #661 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, RequestBodyBuilder):  #661 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, RequestBodyBuilder, 'RequestBodyBuilder', 2)  #661 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #661 (line in Coconut source)
                        _coconut_match_set_name_builder = _coconut_match_temp_36[1]  #661 (line in Coconut source)
                        if not _coconut_match_kwargs:  #661 (line in Coconut source)
                            _coconut_match_check_2 = True  #661 (line in Coconut source)
            if _coconut_match_check_2:  #661 (line in Coconut source)
                req = _coconut_match_set_name_req  #661 (line in Coconut source)
                builder = _coconut_match_set_name_builder  #661 (line in Coconut source)

                return _coconut_tail_call_of(_sending)(req, RequestBodyBS(toLazyByteString(builder)))  #661 (line in Coconut source)

        if not _coconut_match_check_2:  #662 (line in Coconut source)
            if TYPE_CHECKING:  #662 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #662 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_sentinel  #662 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_sentinel  #662 (line in Coconut source)
                _coconut_match_set_name_gives_popper = _coconut_sentinel  #662 (line in Coconut source)
                req = _coconut_sentinel  #662 (line in Coconut source)
                size = _coconut_sentinel  #662 (line in Coconut source)
                gives_popper = _coconut_sentinel  #662 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("req" not in _coconut_match_kwargs):  #662 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_args[0]  #662 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1]  #662 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, RequestBodyStream):  #662 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, RequestBodyStream, 'RequestBodyStream', 2)  #662 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #662 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_38[0]  #662 (line in Coconut source)
                        _coconut_match_set_name_gives_popper = _coconut_match_temp_38[1]  #662 (line in Coconut source)
                        if not _coconut_match_kwargs:  #662 (line in Coconut source)
                            _coconut_match_check_2 = True  #662 (line in Coconut source)
            if _coconut_match_check_2:  #662 (line in Coconut source)
                req = _coconut_match_set_name_req  #662 (line in Coconut source)
                size = _coconut_match_set_name_size  #662 (line in Coconut source)
                gives_popper = _coconut_match_set_name_gives_popper  #662 (line in Coconut source)

                return ([(hContentLength, b"%d" % size),],  #663 (line in Coconut source)
                    lambda connection: (None if (__coconut_none_coalesce_2__ := unIO(gives_popper(lambda popper: IO(lambda: _send_exactly(req, size, connection, popper))))) is None else __coconut_none_coalesce_2__))  #664 (line in Coconut source)

        if not _coconut_match_check_2:  #666 (line in Coconut source)
            if TYPE_CHECKING:  #666 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #666 (line in Coconut source)
                _coconut_match_set_name_gives_popper = _coconut_sentinel  #666 (line in Coconut source)
                gives_popper = _coconut_sentinel  #666 (line in Coconut source)
            if _coconut_match_args_len == 2:  #666 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1]  #666 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, RequestBodyStreamChunked):  #666 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, RequestBodyStreamChunked, 'RequestBodyStreamChunked', 1)  #666 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #666 (line in Coconut source)
                        _coconut_match_set_name_gives_popper = _coconut_match_temp_40[0]  #666 (line in Coconut source)
                        if not _coconut_match_kwargs:  #666 (line in Coconut source)
                            _coconut_match_check_2 = True  #666 (line in Coconut source)
            if _coconut_match_check_2:  #666 (line in Coconut source)
                gives_popper = _coconut_match_set_name_gives_popper  #666 (line in Coconut source)

                return ([(hTransferEncoding, b"chunked"),],  #667 (line in Coconut source)
                    lambda connection: (None if (__coconut_none_coalesce_3__ := unIO(gives_popper(lambda popper: IO(lambda: _send_chunked(connection, popper))))) is None else __coconut_none_coalesce_3__))  #668 (line in Coconut source)

        if not _coconut_match_check_2:  #670 (line in Coconut source)
            if TYPE_CHECKING:  #670 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #670 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_sentinel  #670 (line in Coconut source)
                _coconut_match_set_name_get_body = _coconut_sentinel  #670 (line in Coconut source)
                req = _coconut_sentinel  #670 (line in Coconut source)
                get_body = _coconut_sentinel  #670 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("req" not in _coconut_match_kwargs):  #670 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_args[0]  #670 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1]  #670 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, RequestBodyIO):  #670 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, RequestBodyIO, 'RequestBodyIO', 1)  #670 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #670 (line in Coconut source)
                        _coconut_match_set_name_get_body = _coconut_match_temp_42[0]  #670 (line in Coconut source)
                        if not _coconut_match_kwargs:  #670 (line in Coconut source)
                            _coconut_match_check_2 = True  #670 (line in Coconut source)
            if _coconut_match_check_2:  #670 (line in Coconut source)
                req = _coconut_match_set_name_req  #670 (line in Coconut source)
                get_body = _coconut_match_set_name_get_body  #670 (line in Coconut source)

                return _coconut_tail_call_of(_sending)(req, unIO(get_body))  #670 (line in Coconut source)



        if _coconut_match_check_2 is False:  #654 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _sending:', _coconut_match_args)  #654 (line in Coconut source)




_FRAMING = frozenset({hContentLength, hTransferEncoding})  #673 (line in Coconut source)


def _render_head(req: Request, framing: _coconut.typing.Sequence[Header]) -> bytes:  #676 (line in Coconut source)
    headers = [header for header in map(_to_header, req.requestHeaders) if header[0] not in _FRAMING]  #677 (line in Coconut source)
    names = frozenset((name for name, _value in headers))  #678 (line in Coconut source)
    host = req.host if req.port == _PORTS[req.secure] else _host_and_port(req)  #679 (line in Coconut source)
# (an empty Accept-Encoding means not to send one)
    kept = [(name, value) for name, value in headers if not (name == hAcceptEncoding and not value)]  #681 (line in Coconut source)
# (a proxy that's only a tunnel was told already, and nobody else should know the password for it)
    ours = kept if not req.secure else [header for header in kept if header[0] != hProxyAuthorization]  #683 (line in Coconut source)
    query = b"?" + req.queryString if req.queryString and not req.queryString.startswith(b"?") else req.queryString  #684 (line in Coconut source)
    location = (req.path if req.path.startswith(b"/") else b"/" + req.path) + query  #685 (line in Coconut source)
    target = location if req.secure or req.proxy == nothing else b"http://" + host + location  #686 (line in Coconut source)
    line = b"%b %b HTTP/%d.%d" % (_to_bytes(req.method), target, *req.requestVersion)  #687 (line in Coconut source)
    if _is_bad_line(line):  #688 (line in Coconut source)
        raise HttpExceptionRequest(req, InvalidRequestHeader(line))  #689 (line in Coconut source)
    try:  #690 (line in Coconut source)
        return line + b"\r\n" + _H.render_headers([  #691 (line in Coconut source)
            *([] if hHost in names else [(hHost, host),]),  #692 (line in Coconut source)
            *([] if hAcceptEncoding in names else [(hAcceptEncoding, b"gzip"),]),  #693 (line in Coconut source)
            *ours,  #694 (line in Coconut source)
            *framing])  #695 (line in Coconut source)
    except _H.BadHeader as err:  #697 (line in Coconut source)
        raise HttpExceptionRequest(req, InvalidRequestHeader(err.args[0])) from None  #698 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_head)  #676 (line in Coconut source)


def _is_bad_line(line: bytes) -> bool:  #701 (line in Coconut source)
    """Whether a request's first line has something in it, such as a space or a line break, that would end part of it early."""  #702 (line in Coconut source)
    return line.count(b" ") != 2 or any((c < 0x20 or c == 0x7f for c in line))  #703 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_bad_line)  #701 (line in Coconut source)


def _exchange(connection: _H.Connection, req: Request, seconds: _coconut.typing.Optional[float]) -> (_coconut.typing.Tuple[_Head, _coconut.typing.Sequence[Header]]):  #706 (line in Coconut source)
    """Send the request, and read the start of the response."""  #707 (line in Coconut source)
    framing, send_body = _sending(req, req.requestBody)  #708 (line in Coconut source)
    connection.send(_render_head(req, framing))  #709 (line in Coconut source)
    try:  #710 (line in Coconut source)
        send_body(connection)  #711 (line in Coconut source)
    except (BrokenPipeError, ConnectionResetError):  #712 (line in Coconut source)
# (it might have answered without waiting for all of the body)
        pass  #714 (line in Coconut source)
    connection.set_timeout(seconds)  #715 (line in Coconut source)
    result = _final_head(connection, [])  #716 (line in Coconut source)
    connection.set_timeout(None)  #717 (line in Coconut source)
    return result  #718 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exchange)  #706 (line in Coconut source)


def _is_retryable(err: BaseException) -> bool:  #721 (line in Coconut source)
    """Whether an old connection might just have been closed before the request got there."""  #722 (line in Coconut source)
    return (isinstance)(err, (_H.ClosedEarly, _H.IncompleteHead, ConnectionResetError, BrokenPipeError))  #723 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_retryable)  #721 (line in Coconut source)


@_coconut_tco  #726 (line in Coconut source)
def _send(manager: Manager, req: Request) -> Response[BodyReader]:  #726 (line in Coconut source)
    """Send one request, without following redirects."""  #727 (line in Coconut source)
    while True:  #726 (line in Coconut source)
        key = (req.secure, req.host.lower(), req.port, req.proxy)  #728 (line in Coconut source)
        seconds = _seconds(req.responseTimeout, manager.settings.managerResponseTimeout)  #729 (line in Coconut source)
        idle = manager.take(key)  #730 (line in Coconut source)
        try:  #731 (line in Coconut source)
            connection = idle if idle is not None else _connect(manager, req, seconds)  #732 (line in Coconut source)
            try:  #733 (line in Coconut source)
                head, hints = _exchange(connection, req, seconds)  #734 (line in Coconut source)
            except BaseException:  #735 (line in Coconut source)
                connection.close()  #736 (line in Coconut source)
                raise  #737 (line in Coconut source)
        except BaseException as err:  #738 (line in Coconut source)
            if idle is not None and _is_retryable(err):  #739 (line in Coconut source)
                try:  #740 (line in Coconut source)
                    _coconut_tre_check_0 = _send is _coconut_recursive_func_2  #740 (line in Coconut source)
                except _coconut.NameError:  #740 (line in Coconut source)
                    _coconut_tre_check_0 = False  #740 (line in Coconut source)
                if _coconut_tre_check_0:  #740 (line in Coconut source)
                    continue  #740 (line in Coconut source)
                else:  #740 (line in Coconut source)
                    return _coconut_tail_call_of(_send)(manager, req)  #740 (line in Coconut source)

            raise _reraised(req, err)  #741 (line in Coconut source)
        return _coconut_tail_call_of(_receive)(manager, key, connection, req, head, hints)  #742 (line in Coconut source)
        return None  #726 (line in Coconut source)


_coconut_recursive_func_2 = _send  #726 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send)  #726 (line in Coconut source)


def _has_no_body(req: Request, status: Status, headers: _coconut.typing.Sequence[Header]) -> bool:  #745 (line in Coconut source)
    return (req.method == b"HEAD" or status.statusCode in (204, 304)  #746 (line in Coconut source)
        or (not _H.is_chunked(headers) and _H.content_length(headers) == 0))  #747 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has_no_body)  #745 (line in Coconut source)


@_coconut_tco  #751 (line in Coconut source)
def _receive(  #751 (line in Coconut source)
    manager: Manager, key: _Key, connection: _H.Connection, req: Request, head: _Head, hints: _coconut.typing.Sequence[Header]  #752 (line in Coconut source)
    ) -> Response[BodyReader]:  #753 (line in Coconut source)
    version, status, headers = head  #754 (line in Coconut source)
    try:  #755 (line in Coconut source)
        size = _H.content_length(headers)  #756 (line in Coconut source)
    except _H.HttpError as err:  #757 (line in Coconut source)
        connection.close()  #758 (line in Coconut source)
        raise _reraised(req, err)  #759 (line in Coconut source)
    chunked = _H.is_chunked(headers)  #760 (line in Coconut source)
    has_end = chunked or size is not None or _has_no_body(req, status, headers)  #761 (line in Coconut source)
    can_reuse = has_end and version > http10 and b"close" not in _H.header_tokens(b"connection", headers)  #762 (line in Coconut source)
    pieces: _coconut.typing.Iterable[bytes] = (  #763 (line in Coconut source)
        () if _has_no_body(req, status, headers)  #764 (line in Coconut source)
        else _H.in_chunks(connection) if chunked  #765 (line in Coconut source)
        else _H.until_closed(connection) if size is None  #766 (line in Coconut source)
        else _H.with_length(connection, size))  #767 (line in Coconut source)
    content_type = maybe(b"", ident, lookup(hContentType, headers))  #769 (line in Coconut source)
    gunzip = not req.rawBody and req.decompress(content_type) and lookup(hContentEncoding, headers) == Just(b"gzip")  #770 (line in Coconut source)
# (once, either when everything's been read, and it can be used again, or when it's closed before that)
    release = iter((lambda reuse: manager.put(key, connection) if reuse and can_reuse else connection.close(),))  #772 (line in Coconut source)
    done: _coconut.typing.Callable[[bool], None] = lambda reuse: next(release, const(None))(reuse)  #773 (line in Coconut source)
    reader = _body_reader(req, iter(_gunzip(pieces) if gunzip else pieces), done)  #774 (line in Coconut source)
    return _coconut_tail_call_of(Response)(  #775 (line in Coconut source)
        status, version, headers, reader, _NO_COOKIES, req._replace(requestBody=RequestBodyBS(b"")), hints,  #776 (line in Coconut source)
        ResponseClose(IO(lambda: (() if (__coconut_none_coalesce_4__ := done(False)) is None else __coconut_none_coalesce_4__))))  #777 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_receive)  #751 (line in Coconut source)


_NO_COOKIES: CookieJar = CookieJar()  #781 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #781 (line in Coconut source)


def _gunzip(pieces: _coconut.typing.Iterable[bytes]) -> _coconut.typing.Iterable[bytes]:  #784 (line in Coconut source)
    """The pieces, decompressed, as they arrive."""  #785 (line in Coconut source)
    _coconut_where_decompressor_0 = _zlib.decompressobj(31)  #787 (line in Coconut source)


    return (filter)(bool, (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (_coconut_where_decompressor_0.decompress(piece) for piece in pieces), lambda: (_coconut_where_decompressor_0.flush() for _ in range(1)))))))  #786 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gunzip)  #784 (line in Coconut source)


@_coconut_tco  #790 (line in Coconut source)
def _body_reader(req: Request, pieces: T.Iterator[bytes], done: _coconut.typing.Callable[[bool], None]) -> BodyReader:  #790 (line in Coconut source)
    def read() -> bytes:  #791 (line in Coconut source)
        try:  #792 (line in Coconut source)
            piece = next(pieces, b"")  #793 (line in Coconut source)
        except BaseException as err:  #794 (line in Coconut source)
            done(False)  #795 (line in Coconut source)
            raise _reraised(req, err)  #796 (line in Coconut source)
        if not piece:  #797 (line in Coconut source)
            done(True)  #798 (line in Coconut source)
        return piece  #799 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(read, None, {"bytes": lambda: bytes})  #791 (line in Coconut source)


    return _coconut_tail_call_of(IO)(read)  #800 (line in Coconut source)


# Redirects:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_body_reader)  #790 (line in Coconut source)


@_coconut_tco  #805 (line in Coconut source)
def _redirected(original: Request, req: Request, res: Response[T.Any]) -> Maybe[Request]:  #805 (line in Coconut source)
    """The request that a response says to make next, if it's a redirect."""  #806 (line in Coconut source)
    code = res.responseStatus.statusCode  #807 (line in Coconut source)
    _coconut_case_match_to_3 = lookup(hLocation, res.responseHeaders)  #808 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #809 (line in Coconut source)
    if TYPE_CHECKING:  #809 (line in Coconut source)
        _coconut_match_set_name_location = _coconut_sentinel  #809 (line in Coconut source)
        location = _coconut_sentinel  #809 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Just):  #809 (line in Coconut source)
        _coconut_match_temp_43 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  #809 (line in Coconut source)
        if _coconut_match_temp_43 is not None:  #809 (line in Coconut source)
            _coconut_match_set_name_location = _coconut_match_temp_43[0]  #809 (line in Coconut source)
            _coconut_case_match_check_3 = True  #809 (line in Coconut source)
    if _coconut_case_match_check_3:  #809 (line in Coconut source)
        location = _coconut_match_set_name_location  #809 (line in Coconut source)
    if _coconut_case_match_check_3 and not (300 <= code < 400):  #809 (line in Coconut source)
        _coconut_case_match_check_3 = False  #809 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #809 (line in Coconut source)
        if TYPE_CHECKING:  #809 (line in Coconut source)
            assert 300 <= code < 400  #809 (line in Coconut source)
        return _coconut_tail_call_of((bind))((bind)(  #811 (line in Coconut source)
            parseURIReference(  #809 (line in Coconut source)
            escapeURIString(isAllowedInURI, location.decode("latin-1"))),  #810 (line in Coconut source)
            (lambda ref: either(const(nothing), Just, _set_uri(req, relativeTo(ref, getUri(req)))))), (lambda next_req: (  #811 (line in Coconut source)
            Just(_for_redirect(original, req, next_req, code, res.responseCookieJar)))))  #812 (line in Coconut source)
    return nothing  #814 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_redirected)  #805 (line in Coconut source)


@_coconut_tco  #817 (line in Coconut source)
def _for_redirect(original: Request, req: Request, next_req: Request, code: int, jar: CookieJar) -> Request:  #817 (line in Coconut source)
# (302 is only supposed to keep the method, but every client does this, since every server expects it)
    _coconut_where_strips_0 = req.shouldStripHeaderOnRedirect  #824 (line in Coconut source)
    _coconut_where_stripped_0 = [header for header in next_req.requestHeaders if not _coconut_where_strips_0(header[0])]  #825 (line in Coconut source)
# (going back to the first host, it gets back what the others weren't sent)
    _coconut_where_restored_0 = nubBy(  #827 (line in Coconut source)
        lambda x, y: x[0] == y[0],  #828 (line in Coconut source)
        [*next_req.requestHeaders, *(header for header in original.requestHeaders if _coconut_where_strips_0(header[0]))])  #829 (line in Coconut source)
    _coconut_where_keeps_0 = req.shouldStripHeaderOnRedirectIfOnDifferentHostOnly and next_req.host == original.host  #831 (line in Coconut source)
    _coconut_where_with_jar_0 = next_req._replace(  #832 (line in Coconut source)
        requestHeaders=_coconut_where_restored_0 if _coconut_where_keeps_0 else _coconut_where_stripped_0,  #833 (line in Coconut source)
        cookieJar=fmap(const(jar), req.cookieJar))  #834 (line in Coconut source)


    if code in (302, 303):  #823 (line in Coconut source)
        return _coconut_tail_call_of(_coconut_where_with_jar_0._replace)(  #819 (line in Coconut source)
            method=b"GET",  #820 (line in Coconut source)
            requestBody=RequestBodyBS(b""),  #821 (line in Coconut source)
            requestHeaders=[header for header in _coconut_where_with_jar_0.requestHeaders if header[0] != hContentType])  #822 (line in Coconut source)
    return _coconut_where_with_jar_0  #823 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_for_redirect)  #817 (line in Coconut source)


def _with_cookies(manager: Manager, req: Request) -> (_coconut.typing.Tuple[Request, Response[BodyReader]]):  #838 (line in Coconut source)
    """Send one request with the cookies that are for it, returning it and the response, with the ones that it set."""  #839 (line in Coconut source)
    settings = manager.settings  #840 (line in Coconut source)
    proxied = (settings.managerProxySecure if req.secure else settings.managerProxyInsecure)(req)  #841 (line in Coconut source)
    now = unIO(getCurrentTime)  #842 (line in Coconut source)
    _coconut_case_match_to_4 = proxied.cookieJar  #843 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #844 (line in Coconut source)
    if TYPE_CHECKING:  #844 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #844 (line in Coconut source)
        _coconut_match_set_name_jar = _coconut_sentinel  #844 (line in Coconut source)
        jar = _coconut_sentinel  #844 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Just):  #844 (line in Coconut source)
        _coconut_match_temp_44 = _coconut_match_fields(_coconut_case_match_to_4, Just, 'Just', 1)  #844 (line in Coconut source)
        if _coconut_match_temp_44 is not None:  #844 (line in Coconut source)
            _coconut_match_set_name_jar = _coconut_match_temp_44[0]  #844 (line in Coconut source)
            _coconut_case_match_check_4 = True  #844 (line in Coconut source)
    if _coconut_case_match_check_4:  #844 (line in Coconut source)
        jar = _coconut_match_set_name_jar  #844 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #844 (line in Coconut source)
        with_cookies, used = insertCookiesIntoRequest(proxied, evictExpiredCookies(jar, now), now)  #845 (line in Coconut source)
        new_jar, res = updateCookieJar(_send(manager, with_cookies), with_cookies, unIO(getCurrentTime), used)  #846 (line in Coconut source)
        return (with_cookies, res._replace(responseCookieJar=new_jar))  #847 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #848 (line in Coconut source)
        if TYPE_CHECKING:  #848 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #848 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Nothing):  #848 (line in Coconut source)
            _coconut_match_temp_45 = _coconut_match_fields(_coconut_case_match_to_4, Nothing, 'Nothing', 0)  #848 (line in Coconut source)
            if _coconut_match_temp_45 is not None:  #848 (line in Coconut source)
                _coconut_case_match_check_4 = True  #848 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #848 (line in Coconut source)
            return (proxied, _send(manager, proxied))  #849 (line in Coconut source)


    if _coconut_case_match_check_4 is False:  #843 (line in Coconut source)
        if TYPE_CHECKING:  #843 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #843 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, Just) or _coconut.isinstance(_coconut_case_match_to_4, Nothing):  #843 (line in Coconut source)
                _coconut.match_already_handled()  #843 (line in Coconut source)
            else:  #843 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_4)  #843 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #843 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_cookies)  #838 (line in Coconut source)


@_coconut_tco  #852 (line in Coconut source)
def _follow(  #852 (line in Coconut source)
    manager: Manager, original: Request, req: Request, left: int, history: _coconut.typing.Sequence[(_coconut.typing.Tuple[Request, Response[bytes]])]) -> (  #853 (line in Coconut source)
    _coconut.typing.Tuple[Request, Response[BodyReader], _coconut.typing.Sequence[(_coconut.typing.Tuple[Request, Response[bytes]])]]):  #854 (line in Coconut source)
    """Send a request, and follow where the response says to go next, up to so many times."""  #855 (line in Coconut source)
    while True:  #852 (line in Coconut source)
        modified = unIO(manager.settings.managerModifyRequest(req))  #856 (line in Coconut source)
        _sent, raw = _with_cookies(manager, modified)  #857 (line in Coconut source)
        res = unIO(manager.settings.managerModifyResponse(raw))  #858 (line in Coconut source)
        _coconut_case_match_to_5 = _redirected(original, modified, res) if original.redirectCount > 0 else nothing  #859 (line in Coconut source)
        _coconut_case_match_check_5 = False  # type: _coconut.bool  #860 (line in Coconut source)
        if TYPE_CHECKING:  #860 (line in Coconut source)
            _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #860 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Nothing):  #860 (line in Coconut source)
            _coconut_match_temp_46 = _coconut_match_fields(_coconut_case_match_to_5, Nothing, 'Nothing', 0)  #860 (line in Coconut source)
            if _coconut_match_temp_46 is not None:  #860 (line in Coconut source)
                _coconut_case_match_check_5 = True  #860 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #860 (line in Coconut source)
            return (modified, res, history)  #861 (line in Coconut source)
        if _coconut_case_match_check_5 is False:  #862 (line in Coconut source)
            if TYPE_CHECKING:  #862 (line in Coconut source)
                _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #862 (line in Coconut source)
                _coconut_match_set_name_next_req = _coconut_sentinel  #862 (line in Coconut source)
                next_req = _coconut_sentinel  #862 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, Just):  #862 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1)  #862 (line in Coconut source)
                if _coconut_match_temp_47 is not None:  #862 (line in Coconut source)
                    _coconut_match_set_name_next_req = _coconut_match_temp_47[0]  #862 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #862 (line in Coconut source)
            if _coconut_case_match_check_5:  #862 (line in Coconut source)
                next_req = _coconut_match_set_name_next_req  #862 (line in Coconut source)
            if _coconut_case_match_check_5 is True:  #862 (line in Coconut source)
                start = unIO(brReadSome(res.responseBody, 1024))  #863 (line in Coconut source)
                unIO(responseClose(res))  #864 (line in Coconut source)
                passed = [*history, (modified, fmap(const(start), res))]  #865 (line in Coconut source)
                if not left:  #866 (line in Coconut source)
                    raise HttpExceptionRequest(original, TooManyRedirects([old for _req, old in reversed(passed)]))  #867 (line in Coconut source)
                try:  #868 (line in Coconut source)
                    _coconut_tre_check_0 = _follow is _coconut_recursive_func_3  #868 (line in Coconut source)
                except _coconut.NameError:  #868 (line in Coconut source)
                    _coconut_tre_check_0 = False  #868 (line in Coconut source)
                if _coconut_tre_check_0:  #868 (line in Coconut source)
                    (manager, original, req, left, history,) = (manager, original, next_req, left - 1, passed,)  #868 (line in Coconut source)
                    continue  #868 (line in Coconut source)
                else:  #868 (line in Coconut source)
                    return _coconut_tail_call_of(_follow)(manager, original, next_req, left - 1, passed)  #868 (line in Coconut source)



        if _coconut_case_match_check_5 is False:  #859 (line in Coconut source)
            if TYPE_CHECKING:  #859 (line in Coconut source)
                _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #859 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_5, Nothing) or _coconut.isinstance(_coconut_case_match_to_5, Just):  #859 (line in Coconut source)
                    _coconut.match_already_handled()  #859 (line in Coconut source)
                else:  #859 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_5)  #859 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_5)  #859 (line in Coconut source)
        return None  #852 (line in Coconut source)
_coconut_recursive_func_3 = _follow  #852 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_follow)  #852 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #871 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #882 (line in Coconut source)
if TYPE_CHECKING:  #871 (line in Coconut source)
    class _coconut_data_fields_HistoriedResponse(_coconut.typing.Tuple['_coconut.typing.Sequence[(_coconut.typing.Tuple[Request, Response[bytes]])]', 'Request', 'Response[_coconut_typevar_B_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_B_0]):  #871 (line in Coconut source)
        __match_args__ = ('hrRedirects', 'hrFinalRequest', 'hrFinalResponse')  #871 (line in Coconut source)
        def __new__(cls,  #871 (line in Coconut source)
            hrRedirects: '_coconut.typing.Sequence[(_coconut.typing.Tuple[Request, Response[bytes]])]',  #872 (line in Coconut source)
            hrFinalRequest: 'Request',  #873 (line in Coconut source)
            hrFinalResponse: 'Response[_coconut_typevar_B_0]'):  #874 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #871 (line in Coconut source)
        @_coconut.property  #871 (line in Coconut source)
        def hrRedirects(self) -> '_coconut.typing.Sequence[(_coconut.typing.Tuple[Request, Response[bytes]])]':  #871 (line in Coconut source)
            raise _coconut.NotImplementedError()  #871 (line in Coconut source)
        @_coconut.property  #871 (line in Coconut source)
        def hrFinalRequest(self) -> 'Request':  #871 (line in Coconut source)
            raise _coconut.NotImplementedError()  #871 (line in Coconut source)
        @_coconut.property  #871 (line in Coconut source)
        def hrFinalResponse(self) -> 'Response[_coconut_typevar_B_0]':  #871 (line in Coconut source)
            raise _coconut.NotImplementedError()  #871 (line in Coconut source)
else:  #871 (line in Coconut source)
    class _coconut_data_fields_HistoriedResponse(_coconut.typing.NamedTuple("HistoriedResponse", [("hrRedirects", '_coconut.typing.Sequence[(_coconut.typing.Tuple[Request, Response[bytes]])]'), ("hrFinalRequest", 'Request'), ("hrFinalResponse", 'Response[_coconut_typevar_B_0]')]), _coconut.typing.Generic[_coconut_typevar_B_0]):  #871 (line in Coconut source)
        __slots__ = ()  #871 (line in Coconut source)
class HistoriedResponse(_coconut_data_fields_HistoriedResponse[_coconut_typevar_B_0], _coconut.typing.Generic[_coconut_typevar_B_0]):  #871 (line in Coconut source)
    """
    data HistoriedResponse body = HistoriedResponse {hrRedirects :: [(Request, Response ByteString)], ...}
    -- a response, and each redirect on the way to it
    """  #879 (line in Coconut source)
    __slots__ = ()  #871 (line in Coconut source)
    _coconut_is_data = True  #871 (line in Coconut source)
    __match_args__ = ('hrRedirects', 'hrFinalRequest', 'hrFinalResponse')  #871 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #871 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #871 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #871 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #871 (line in Coconut source)
    def __eq__(self, other):  #871 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #871 (line in Coconut source)
    def __hash__(self):  #871 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #871 (line in Coconut source)
    if not TYPE_CHECKING:  #871 (line in Coconut source)
        hrRedirects: _coconut.typing.Sequence[(_coconut.typing.Tuple[Request, Response[bytes]])]  #871 (line in Coconut source)
        hrFinalRequest: Request  #871 (line in Coconut source)
        hrFinalResponse: Response[_coconut_typevar_B_0]  #871 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #871 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #871 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #871 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #871 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #871 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hrRedirects, hrFinalRequest, hrFinalResponse,) = _coconut.data_field_getters(3)  #871 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #871 (line in Coconut source)
    __record_syntax__ = True  #880 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_C_0]) -> HistoriedResponse[_coconut_typevar_C_0]:  #882 (line in Coconut source)
        return HistoriedResponse(  #882 (line in Coconut source)
            self.hrRedirects, self.hrFinalRequest, self.hrFinalResponse.__fmap__(func))  #883 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hrRedirects', 'hrFinalRequest', 'hrFinalResponse'))  #882 (line in Coconut source)

def _open(req: Request, manager: Manager) -> HistoriedResponse[BodyReader]:  #887 (line in Coconut source)
    chosen = maybe(manager, ident, req.requestManagerOverride)  #888 (line in Coconut source)
    final, res, history = _follow(chosen, req, req, req.redirectCount, [])  #889 (line in Coconut source)
    try:  #890 (line in Coconut source)
        unIO(req.checkResponse(req, res))  #891 (line in Coconut source)
    except BaseException:  #892 (line in Coconut source)
        unIO(responseClose(res))  #893 (line in Coconut source)
        raise  #894 (line in Coconut source)
    return HistoriedResponse(history, final, res)  #895 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open)  #887 (line in Coconut source)


@_coconut_tco  #898 (line in Coconut source)
def responseOpenHistory(req: Request, manager: Manager) -> IO[HistoriedResponse[BodyReader]]:  #898 (line in Coconut source)
    """
    responseOpenHistory :: Request -> Manager -> IO (HistoriedResponse BodyReader)
    """  #901 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _open(req, manager))  #902 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseOpenHistory)  #898 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #905 (line in Coconut source)

@_coconut_tco  #905 (line in Coconut source)
def withResponseHistory(req: Request, manager: Manager, use: _coconut.typing.Callable[[HistoriedResponse[BodyReader]], IO[_coconut_typevar_A_1]]) -> IO[_coconut_typevar_A_1]:  #905 (line in Coconut source)
    """
    withResponseHistory :: Request -> Manager -> (HistoriedResponse BodyReader -> IO a) -> IO a
    """  #908 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(responseOpenHistory(req, manager), _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.hrFinalResponse) if TYPE_CHECKING else _coconut.operator.attrgetter("hrFinalResponse")), (responseClose, 0, False)), use)  #909 (line in Coconut source)


# Performing requests:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(withResponseHistory)  #905 (line in Coconut source)


@_coconut_tco  #914 (line in Coconut source)
def responseOpen(req: Request, manager: Manager) -> IO[Response[BodyReader]]:  #914 (line in Coconut source)
    """
    responseOpen :: Request -> Manager -> IO (Response BodyReader)
    -- which has to be given to responseClose: withResponse does that
    """  #918 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _open(req, manager).hrFinalResponse)  #919 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseOpen)  #914 (line in Coconut source)


def responseClose(res: Response[T.Any]) -> IO[Unit]:  #922 (line in Coconut source)
    """
    responseClose :: Response a -> IO ()
    """  #925 (line in Coconut source)
    return res.responseClose_.runResponseClose  #926 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseClose)  #922 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #929 (line in Coconut source)

@_coconut_tco  #929 (line in Coconut source)
def withResponse(req: Request, manager: Manager, use: _coconut.typing.Callable[[Response[BodyReader]], IO[_coconut_typevar_A_2]]) -> IO[_coconut_typevar_A_2]:  #929 (line in Coconut source)
    """
    withResponse :: Request -> Manager -> (Response BodyReader -> IO a) -> IO a
    -- with the body to be read in pieces, and closed at the end
    """  #933 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(responseOpen(req, manager), responseClose, use)  #934 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withResponse)  #929 (line in Coconut source)


@_coconut_tco  #937 (line in Coconut source)
def httpLbs(req: Request, manager: Manager) -> IO[Response[bytes]]:  #937 (line in Coconut source)
    """
    httpLbs :: Request -> Manager -> IO (Response ByteString)
    -- with the whole body
    """  #941 (line in Coconut source)
    return _coconut_tail_call_of(withResponse)(req, manager, lambda res: fmap(lambda body: fmap(const(body), res), _read_all(res.responseBody)))  #942 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(httpLbs)  #937 (line in Coconut source)


@_coconut_tco  #945 (line in Coconut source)
def httpNoBody(req: Request, manager: Manager) -> IO[Response[Unit]]:  #945 (line in Coconut source)
    """
    httpNoBody :: Request -> Manager -> IO (Response ())
    -- without reading the body
    """  #949 (line in Coconut source)
    return _coconut_tail_call_of(withResponse)(req, manager, lambda res: IO.__pure__(fmap(const(()), res)))  #950 (line in Coconut source)


# Reading bodies:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(httpNoBody)  #945 (line in Coconut source)


def brRead(reader: BodyReader) -> IO[bytes]:  #955 (line in Coconut source)
    """
    brRead :: BodyReader -> IO ByteString
    -- the next piece, or b"" at the end
    """  #959 (line in Coconut source)
    return reader  #960 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(brRead)  #955 (line in Coconut source)


@_coconut_tco  #963 (line in Coconut source)
def brConsume(reader: BodyReader) -> IO[_coconut.typing.Sequence[bytes]]:  #963 (line in Coconut source)
    """
    brConsume :: BodyReader -> IO [ByteString]
    -- all the pieces there are left
    """  #967 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (list)(iter(lambda: unIO(reader), b"")))  #968 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(brConsume)  #963 (line in Coconut source)


@_coconut_tco  #971 (line in Coconut source)
def _read_all(reader: BodyReader) -> IO[bytes]:  #971 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(b"".join, brConsume(reader))  #971 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_all)  #971 (line in Coconut source)


@_coconut_tco  #974 (line in Coconut source)
def brReadSome(reader: BodyReader, size: int) -> IO[bytes]:  #974 (line in Coconut source)
    """
    brReadSome :: BodyReader -> Int -> IO ByteString
    -- pieces until there's this much, or there are no more. (A piece is never
    --  cut up, so there can be more than this.)
    """  #979 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _read_some(reader, size, ()))  #980 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(brReadSome)  #974 (line in Coconut source)


@_coconut_tco  #983 (line in Coconut source)
def _read_some(reader: BodyReader, left: int, pieces: _coconut.typing.Sequence[bytes]) -> bytes:  #983 (line in Coconut source)
    while True:  #983 (line in Coconut source)
        piece = unIO(reader) if left > 0 else b""  #984 (line in Coconut source)
        if piece:  #985 (line in Coconut source)
            try:  #985 (line in Coconut source)
                _coconut_tre_check_0 = _read_some is _coconut_recursive_func_4  #985 (line in Coconut source)
            except _coconut.NameError:  #985 (line in Coconut source)
                _coconut_tre_check_0 = False  #985 (line in Coconut source)
            if _coconut_tre_check_0:  #985 (line in Coconut source)
                (reader, left, pieces,) = (reader, left - len(piece), (*pieces, piece),)  #985 (line in Coconut source)
                continue  #985 (line in Coconut source)
            else:  #985 (line in Coconut source)
                return _coconut_tail_call_of(_read_some)(reader, left - len(piece), (*pieces, piece))  #985 (line in Coconut source)
        return b"".join(pieces)  #985 (line in Coconut source)
        return None  #983 (line in Coconut source)


_coconut_recursive_func_4 = _read_some  #983 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_some)  #983 (line in Coconut source)


def getOriginalRequest(res: Response[T.Any]) -> Request:  #988 (line in Coconut source)
    """
    getOriginalRequest :: Response a -> Request
    -- the request that this is the response to, without its body
    """  #992 (line in Coconut source)
    return res.responseOriginalRequest  #993 (line in Coconut source)


# Files as bodies:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getOriginalRequest)  #988 (line in Coconut source)


@_coconut_tco  #998 (line in Coconut source)
def streamFile(path: str) -> IO[RequestBody]:  #998 (line in Coconut source)
    """
    streamFile :: FilePath -> IO RequestBody
    -- a file, that's read as it's sent
    """  #1002 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: RequestBodyStream(_os.path.getsize(path), _gives_file(path)))  #1003 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(streamFile)  #998 (line in Coconut source)


def _gives_file(path: str) -> GivesPopper:  #1006 (line in Coconut source)
    return lambda needs: bracket(  #1006 (line in Coconut source)
        IO(lambda: open(path, "rb")),  #1007 (line in Coconut source)
        lambda f: IO(lambda: (() if (__coconut_none_coalesce_5__ := f.close()) is None else __coconut_none_coalesce_5__)),  #1008 (line in Coconut source)
        lambda f: needs(IO(lambda: f.read(65536))))  #1009 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gives_file)  #1006 (line in Coconut source)


__all__ = [  #1013 (line in Coconut source)
    "defaultRequest",  #1014 (line in Coconut source)
    "applyBasicAuth",  #1015 (line in Coconut source)
    "applyBasicProxyAuth",  #1016 (line in Coconut source)
    "applyBearerAuth",  #1017 (line in Coconut source)
    "urlEncodedBody",  #1018 (line in Coconut source)
    "setQueryString",  #1019 (line in Coconut source)
    "setQueryStringPartialEscape",  #1020 (line in Coconut source)
    "getUri",  #1021 (line in Coconut source)
    "parseRequest",  #1022 (line in Coconut source)
    "parseRequest_",  #1023 (line in Coconut source)
    "parseUrlThrow",  #1024 (line in Coconut source)
    "parseUrl",  #1025 (line in Coconut source)
    "requestFromURI",  #1026 (line in Coconut source)
    "requestFromURI_",  #1027 (line in Coconut source)
    "throwErrorStatusCodes",  #1028 (line in Coconut source)
    "setRequestCheckStatus",  #1029 (line in Coconut source)
    "setRequestIgnoreStatus",  #1030 (line in Coconut source)
    "responseTimeoutMicro",  #1031 (line in Coconut source)
    "responseTimeoutNone",  #1032 (line in Coconut source)
    "responseTimeoutDefault",  #1033 (line in Coconut source)
    "ProxyOverride",  #1034 (line in Coconut source)
    "proxyFromRequest",  #1035 (line in Coconut source)
    "noProxy",  #1036 (line in Coconut source)
    "useProxy",  #1037 (line in Coconut source)
    "proxyEnvironment",  #1038 (line in Coconut source)
    "defaultProxy",  #1039 (line in Coconut source)
    "strippedHostName",  #1040 (line in Coconut source)
    "ManagerSettings",  #1041 (line in Coconut source)
    "defaultManagerSettings",  #1042 (line in Coconut source)
    "managerSetProxy",  #1043 (line in Coconut source)
    "managerSetInsecureProxy",  #1044 (line in Coconut source)
    "managerSetSecureProxy",  #1045 (line in Coconut source)
    "Manager",  #1046 (line in Coconut source)
    "newManager",  #1047 (line in Coconut source)
    "closeManager",  #1048 (line in Coconut source)
    "withManager",  #1049 (line in Coconut source)
    "HistoriedResponse",  #1050 (line in Coconut source)
    "responseOpenHistory",  #1051 (line in Coconut source)
    "withResponseHistory",  #1052 (line in Coconut source)
    "responseOpen",  #1053 (line in Coconut source)
    "responseClose",  #1054 (line in Coconut source)
    "withResponse",  #1055 (line in Coconut source)
    "httpLbs",  #1056 (line in Coconut source)
    "httpNoBody",  #1057 (line in Coconut source)
    "brRead",  #1058 (line in Coconut source)
    "brConsume",  #1059 (line in Coconut source)
    "brReadSome",  #1060 (line in Coconut source)
    "getOriginalRequest",  #1061 (line in Coconut source)
    "streamFile",  #1062 (line in Coconut source)
    "BodyReader",  #1063 (line in Coconut source)
    "ConnectionClosed",  #1064 (line in Coconut source)
    "ConnectionFailure",  #1065 (line in Coconut source)
    "ConnectionTimeout",  #1066 (line in Coconut source)
    "Cookie",  #1067 (line in Coconut source)
    "CookieJar",  #1068 (line in Coconut source)
    "GivesPopper",  #1069 (line in Coconut source)
    "HttpException",  #1070 (line in Coconut source)
    "HttpExceptionContent",  #1071 (line in Coconut source)
    "HttpExceptionRequest",  #1072 (line in Coconut source)
    "HttpZlibException",  #1073 (line in Coconut source)
    "IncompleteHeaders",  #1074 (line in Coconut source)
    "InternalException",  #1075 (line in Coconut source)
    "InvalidChunkHeaders",  #1076 (line in Coconut source)
    "InvalidHeader",  #1077 (line in Coconut source)
    "InvalidRequestHeader",  #1078 (line in Coconut source)
    "InvalidStatusLine",  #1079 (line in Coconut source)
    "InvalidUrlException",  #1080 (line in Coconut source)
    "NeedsPopper",  #1081 (line in Coconut source)
    "NoResponseDataReceived",  #1082 (line in Coconut source)
    "OverlongHeaders",  #1083 (line in Coconut source)
    "Popper",  #1084 (line in Coconut source)
    "Proxy",  #1085 (line in Coconut source)
    "ProxyConnectException",  #1086 (line in Coconut source)
    "Request",  #1087 (line in Coconut source)
    "RequestBody",  #1088 (line in Coconut source)
    "RequestBodyBS",  #1089 (line in Coconut source)
    "RequestBodyBuilder",  #1090 (line in Coconut source)
    "RequestBodyIO",  #1091 (line in Coconut source)
    "RequestBodyLBS",  #1092 (line in Coconut source)
    "RequestBodyStream",  #1093 (line in Coconut source)
    "RequestBodyStreamChunked",  #1094 (line in Coconut source)
    "Response",  #1095 (line in Coconut source)
    "ResponseBodyTooShort",  #1096 (line in Coconut source)
    "ResponseTimeout",  #1097 (line in Coconut source)
    "ResponseTimeoutDefault",  #1098 (line in Coconut source)
    "ResponseTimeoutException",  #1099 (line in Coconut source)
    "ResponseTimeoutMicro",  #1100 (line in Coconut source)
    "ResponseTimeoutNone",  #1101 (line in Coconut source)
    "StatusCodeException",  #1102 (line in Coconut source)
    "TlsNotSupported",  #1103 (line in Coconut source)
    "TooManyHeaderFields",  #1104 (line in Coconut source)
    "TooManyRedirects",  #1105 (line in Coconut source)
    "WrongRequestBodyStreamSize",  #1106 (line in Coconut source)
    "alwaysDecompress",  #1107 (line in Coconut source)
    "browserDecompress",  #1108 (line in Coconut source)
    "equalCookie",  #1109 (line in Coconut source)
    "equivCookie"]  #1110 (line in Coconut source)
