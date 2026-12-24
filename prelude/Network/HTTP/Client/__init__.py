#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3e77575c

# Compiled with Coconut version 3.4.0-post_dev44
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
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
import prelude.base.http1 as _H  #49 (line in Coconut source)
from prelude.Control.Exception import bracket  #50 (line in Coconut source)
from prelude.Control.Exception import throw  #50 (line in Coconut source)
from prelude.Control.Monad.Catch import throwM  #51 (line in Coconut source)
from prelude.Data.ByteString.Builder import toLazyByteString  #52 (line in Coconut source)
from prelude.Data.List import lookup  #53 (line in Coconut source)
from prelude.Data.List import nubBy  #53 (line in Coconut source)
from prelude.Data.Time.Clock import getCurrentTime  #54 (line in Coconut source)
from prelude.Network.HTTP.Client.Cookies import evictExpiredCookies  #55 (line in Coconut source)
from prelude.Network.HTTP.Client.Cookies import insertCookiesIntoRequest  #55 (line in Coconut source)
from prelude.Network.HTTP.Client.Cookies import updateCookieJar  #55 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import BodyReader  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import ConnectionClosed  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import ConnectionFailure  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import ConnectionTimeout  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import Cookie  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import CookieJar  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import GivesPopper  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import HttpException  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import HttpExceptionContent  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import HttpExceptionRequest  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import HttpZlibException  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import IncompleteHeaders  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import InternalException  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import InvalidChunkHeaders  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import InvalidHeader  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import InvalidRequestHeader  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import InvalidStatusLine  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import InvalidUrlException  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import NeedsPopper  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import NoResponseDataReceived  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import OverlongHeaders  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import Popper  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import Proxy  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import ProxyConnectException  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import Request  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import RequestBody  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import RequestBodyBS  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import RequestBodyBuilder  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import RequestBodyIO  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import RequestBodyLBS  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import RequestBodyStream  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import RequestBodyStreamChunked  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import Response  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import ResponseBodyTooShort  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import ResponseClose  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import ResponseTimeout  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import ResponseTimeoutDefault  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import ResponseTimeoutException  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import ResponseTimeoutMicro  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import ResponseTimeoutNone  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import StatusCodeException  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import TlsNotSupported  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import TooManyHeaderFields  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import TooManyRedirects  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import WrongRequestBodyStreamSize  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import alwaysDecompress  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import browserDecompress  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import equalCookie  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import equivCookie  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #111 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _header_name  #111 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _to_bytes  #111 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _to_header  #111 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hAcceptEncoding  #111 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hAuthorization  #111 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentEncoding  #111 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentLength  #111 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentType  #111 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hHost  #111 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hLocation  #111 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hProxyAuthorization  #111 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hTransferEncoding  #111 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import Status  #126 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import statusIsSuccessful  #126 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import PartialEscapeQuery  #127 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import Query  #127 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import SimpleQuery  #127 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import renderQuery  #127 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import renderQueryPartialEscape  #127 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import renderSimpleQuery  #127 (line in Coconut source)
from prelude.Network.HTTP.Types.Version import HttpVersion  #135 (line in Coconut source)
from prelude.Network.HTTP.Types.Version import http10  #135 (line in Coconut source)
from prelude.Network.URI import URI  #136 (line in Coconut source)
from prelude.Network.URI import URIAuth  #136 (line in Coconut source)
from prelude.Network.URI import escapeURIString  #136 (line in Coconut source)
from prelude.Network.URI import isAllowedInURI  #136 (line in Coconut source)
from prelude.Network.URI import parseURI  #136 (line in Coconut source)
from prelude.Network.URI import parseURIReference  #136 (line in Coconut source)
from prelude.Network.URI import relativeTo  #136 (line in Coconut source)
from prelude.Network.URI import unEscapeString  #136 (line in Coconut source)
import prelude.Data.ByteString.Base64 as _Base64  #146 (line in Coconut source)


# Making requests:

#: defaultRequest :: Request
#: -- a GET of http://localhost/
defaultRequest: Request = Request()  #153 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #153 (line in Coconut source)


def _basic(user: _coconut.typing.Union[bytes, str], password: _coconut.typing.Union[bytes, str]) -> bytes:  #156 (line in Coconut source)
    return b"Basic " + _Base64.encode(_to_bytes(user) + b":" + _to_bytes(password))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_basic)  #156 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def _add_header(name: T.Any, value: bytes, req: Request) -> Request:  #160 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(  #160 (line in Coconut source)
        requestHeaders=[(_header_name(name), value), *req.requestHeaders])  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_header)  #160 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def _replace_header(name: T.Any, value: bytes, req: Request) -> Request:  #165 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(  #165 (line in Coconut source)
        requestHeaders=[  #166 (line in Coconut source)
            (name, value),  #167 (line in Coconut source)
            *((other, old) for other, old in req.requestHeaders if other != name)])  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replace_header)  #165 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def applyBasicAuth(user: _coconut.typing.Union[bytes, str], password: _coconut.typing.Union[bytes, str], req: Request) -> Request:  #173 (line in Coconut source)
    """
    applyBasicAuth :: ByteString -> ByteString -> Request -> Request
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(_add_header)(hAuthorization, _basic(user, password), req)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyBasicAuth)  #173 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def applyBasicProxyAuth(  #180 (line in Coconut source)
    user: _coconut.typing.Union[bytes, str],  #181 (line in Coconut source)
    password: _coconut.typing.Union[bytes, str],  #182 (line in Coconut source)
    req: Request  #183 (line in Coconut source)
    ) -> Request:  #184 (line in Coconut source)
    """
    applyBasicProxyAuth :: ByteString -> ByteString -> Request -> Request
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(_add_header)(hProxyAuthorization, _basic(user, password), req)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyBasicProxyAuth)  #180 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def applyBearerAuth(token: _coconut.typing.Union[bytes, str], req: Request) -> Request:  #191 (line in Coconut source)
    """
    applyBearerAuth :: ByteString -> Request -> Request
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(_add_header)(hAuthorization, b"Bearer " + _to_bytes(token), req)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyBearerAuth)  #191 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def urlEncodedBody(form: SimpleQuery, req: Request) -> Request:  #198 (line in Coconut source)
    """
    urlEncodedBody :: [(ByteString, ByteString)] -> Request -> Request
    -- a POST of what's in a form
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(_replace_header(hContentType, b"application/x-www-form-urlencoded", req)._replace)(  #203 (line in Coconut source)
        method=b"POST",  #204 (line in Coconut source)
        requestBody=RequestBodyLBS(  #205 (line in Coconut source)
            renderSimpleQuery(False, [_to_pair(pair) for pair in form])))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlEncodedBody)  #198 (line in Coconut source)


def _to_pair(pair: T.Any) -> (_coconut.typing.Tuple[bytes, bytes]):  #211 (line in Coconut source)
    return (_to_bytes(pair[0]), _to_bytes(pair[1]))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_pair)  #211 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def setQueryString(query: Query, req: Request) -> Request:  #214 (line in Coconut source)
    """
    setQueryString :: [(ByteString, Maybe ByteString)] -> Request -> Request
    """  #217 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(queryString=renderQuery(True, query))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setQueryString)  #214 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def setQueryStringPartialEscape(query: PartialEscapeQuery, req: Request) -> Request:  #221 (line in Coconut source)
    """
    setQueryStringPartialEscape :: [(ByteString, [EscapeItem])] -> Request -> Request
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(queryString=renderQueryPartialEscape(True, query))  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setQueryStringPartialEscape)  #221 (line in Coconut source)


_PORTS: frozendict[bool, int] = frozendict({False: 80, True: 443})  #228 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #228 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def getUri(req: Request) -> URI:  #231 (line in Coconut source)
    """
    getUri :: Request -> URI
    """  #234 (line in Coconut source)
    _coconut_where_query_0 = req.queryString.decode("latin-1")  #248 (line in Coconut source)


    return _coconut_tail_call_of(URI)(  #235 (line in Coconut source)
        "https:" if req.secure else "http:",  #236 (line in Coconut source)
        Just(  #237 (line in Coconut source)
            URIAuth(  #238 (line in Coconut source)
                "",  #239 (line in Coconut source)
                req.host.decode("latin-1"),  #240 (line in Coconut source)
                "" if req.port == _PORTS[req.secure] else f":{req.port}")),  #241 (line in Coconut source)
        req.path.decode("latin-1"),  #244 (line in Coconut source)
        "?" + _coconut_where_query_0 if _coconut_where_query_0 and not _coconut_where_query_0.startswith("?") else _coconut_where_query_0,  #245 (line in Coconut source)
        "")  #246 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getUri)  #231 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def _set_uri(req: Request, uri: URI) -> Either[str, Request]:  #251 (line in Coconut source)
    """The request, going to the URI, or what's wrong with that."""  #252 (line in Coconut source)
    secure = uri.uriScheme.lower() == "https:"  #253 (line in Coconut source)
    _coconut_case_match_to_0 = uri.uriAuthority  #254 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #255 (line in Coconut source)
    if TYPE_CHECKING:  #255 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #255 (line in Coconut source)
    _coconut_case_match_check_0 = True  #255 (line in Coconut source)
    if _coconut_case_match_check_0 and not (uri.uriScheme.lower() not in ("http:", "https:")):  #255 (line in Coconut source)
        _coconut_case_match_check_0 = False  #255 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #255 (line in Coconut source)
        if TYPE_CHECKING:  #255 (line in Coconut source)
            assert uri.uriScheme.lower() not in ("http:", "https:")  #255 (line in Coconut source)
        return _coconut_tail_call_of(Left)("Invalid scheme")  #255 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #256 (line in Coconut source)
        if TYPE_CHECKING:  #256 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #256 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #256 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #256 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #256 (line in Coconut source)
                _coconut_case_match_check_0 = True  #256 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #256 (line in Coconut source)
            return _coconut_tail_call_of(Left)("URL must be absolute")  #256 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #257 (line in Coconut source)
        if TYPE_CHECKING:  #257 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #257 (line in Coconut source)
            _coconut_match_set_name_auth = _coconut_sentinel  #257 (line in Coconut source)
            auth = _coconut_sentinel  #257 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #257 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #257 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #257 (line in Coconut source)
                _coconut_match_set_name_auth = _coconut_match_temp_1[0]  #257 (line in Coconut source)
                _coconut_case_match_check_0 = True  #257 (line in Coconut source)
        if _coconut_case_match_check_0:  #257 (line in Coconut source)
            auth = _coconut_match_set_name_auth  #257 (line in Coconut source)
        if _coconut_case_match_check_0 and not (not (auth.uriPort[1:] or "0").isdigit()):  #257 (line in Coconut source)
            _coconut_case_match_check_0 = False  #257 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #257 (line in Coconut source)
            if TYPE_CHECKING:  #257 (line in Coconut source)
                assert not (auth.uriPort[1:] or "0").isdigit()  #257 (line in Coconut source)
            return _coconut_tail_call_of(Left)("Invalid port")  #257 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #258 (line in Coconut source)
        if TYPE_CHECKING:  #258 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #258 (line in Coconut source)
            _coconut_match_set_name_auth = _coconut_sentinel  #258 (line in Coconut source)
            auth = _coconut_sentinel  #258 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #258 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #258 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #258 (line in Coconut source)
                _coconut_match_set_name_auth = _coconut_match_temp_2[0]  #258 (line in Coconut source)
                _coconut_case_match_check_0 = True  #258 (line in Coconut source)
        if _coconut_case_match_check_0:  #258 (line in Coconut source)
            auth = _coconut_match_set_name_auth  #258 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #258 (line in Coconut source)
            return _coconut_tail_call_of(Right)(_with_user_info(auth.uriUserInfo, req._replace(  #258 (line in Coconut source)
                host=auth.uriRegName.encode("latin-1"),  #259 (line in Coconut source)
                port=int(auth.uriPort[1:]) if auth.uriPort[1:] else _PORTS[secure],  #260 (line in Coconut source)
                secure=secure,  #261 (line in Coconut source)
                path=uri.uriPath.encode("latin-1") or b"/",  #262 (line in Coconut source)
                queryString=uri.uriQuery.encode("latin-1"))))  #263 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #254 (line in Coconut source)
        if TYPE_CHECKING:  #254 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #254 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #254 (line in Coconut source)
                _coconut.match_already_handled()  #254 (line in Coconut source)
            else:  #254 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #254 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #254 (line in Coconut source)

    raise _coconut_MatchError('match uri.uriAuthority:', _coconut_case_match_to_0)  #254 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_uri)  #251 (line in Coconut source)


if TYPE_CHECKING:  #267 (line in Coconut source)
    @_coconut_tco  #267 (line in Coconut source)
    def _with_user_info(info: str, req: Request) -> Request:  #267 (line in Coconut source)

        if ":" in info:  #269 (line in Coconut source)
            user, _colon, password = info.rstrip("@").partition(":")  #270 (line in Coconut source)
            return applyBasicAuth(unEscapeString(user), unEscapeString(password), req)  #271 (line in Coconut source)
        return req  #272 (line in Coconut source)


else:  #267 (line in Coconut source)
    @_coconut_tco  #267 (line in Coconut source)
    @_coconut_match_params('0 info, req', {"info": 'str', "req": 'Request', "return": 'Request'})  #267 (line in Coconut source)
    def _with_user_info(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #267 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #267 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #267 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #267 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #267 (line in Coconut source)
        if not _coconut_match_check_0:  #269 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #269 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("info" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #269 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("info")  #269 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #269 (line in Coconut source)
                _coconut_match_set_name_info = _coconut_match_temp_3  #269 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_temp_4  #269 (line in Coconut source)
                if not _coconut_match_kwargs:  #269 (line in Coconut source)
                    _coconut_match_check_0 = True  #269 (line in Coconut source)
            if _coconut_match_check_0:  #269 (line in Coconut source)
                info = _coconut_match_set_name_info  #269 (line in Coconut source)
                req = _coconut_match_set_name_req  #269 (line in Coconut source)
                if ":" in info:  #269 (line in Coconut source)

                    user, _colon, password = info.rstrip("@").partition(":")  #270 (line in Coconut source)
                    return _coconut_tail_call_of(applyBasicAuth)(unEscapeString(user), unEscapeString(password), req)  #271 (line in Coconut source)
                else:  #269 (line in Coconut source)
                    _coconut_match_check_0 = False  #269 (line in Coconut source)

        if not _coconut_match_check_0:  #272 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #272 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #272 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #272 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_temp_5  #272 (line in Coconut source)
                if not _coconut_match_kwargs:  #272 (line in Coconut source)
                    _coconut_match_check_0 = True  #272 (line in Coconut source)
            if _coconut_match_check_0:  #272 (line in Coconut source)
                req = _coconut_match_set_name_req  #272 (line in Coconut source)

                return req  #272 (line in Coconut source)



        if _coconut_match_check_0 is False:  #267 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_user_info', _coconut_match_args, _coconut_match_kwargs)  #267 (line in Coconut source)




@_coconut_tco  #275 (line in Coconut source)
def _parse_request(url: str) -> Either[InvalidUrlException, Request]:  #275 (line in Coconut source)
    first, space, rest = url.partition(" ")  #276 (line in Coconut source)
    has_method = space and first.isalpha() and first.isupper() and first.isascii()  #277 (line in Coconut source)
    location = rest if has_method else url  #278 (line in Coconut source)
    start = (  #279 (line in Coconut source)
        defaultRequest._replace(method=first.encode()) if has_method else defaultRequest)  #280 (line in Coconut source)
    _coconut_case_match_to_1 = parseURI(escapeURIString(isAllowedInURI, location))  #282 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #283 (line in Coconut source)
    if TYPE_CHECKING:  #283 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #283 (line in Coconut source)
        _coconut_match_set_name_uri = _coconut_sentinel  #283 (line in Coconut source)
        uri = _coconut_sentinel  #283 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #283 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #283 (line in Coconut source)
        if _coconut_match_temp_6 is not None:  #283 (line in Coconut source)
            _coconut_match_set_name_uri = _coconut_match_temp_6[0]  #283 (line in Coconut source)
            _coconut_case_match_check_1 = True  #283 (line in Coconut source)
    if _coconut_case_match_check_1:  #283 (line in Coconut source)
        uri = _coconut_match_set_name_uri  #283 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #283 (line in Coconut source)
        return _coconut_tail_call_of(either)(lambda reason: Left(InvalidUrlException(show(uri), reason)), Right, _set_uri(start, uri))  #283 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #284 (line in Coconut source)
        if TYPE_CHECKING:  #284 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #284 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #284 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #284 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #284 (line in Coconut source)
                _coconut_case_match_check_1 = True  #284 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #284 (line in Coconut source)
            return _coconut_tail_call_of(Left)(InvalidUrlException(location, "Invalid URL"))  #284 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #282 (line in Coconut source)
        if TYPE_CHECKING:  #282 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #282 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #282 (line in Coconut source)
                _coconut.match_already_handled()  #282 (line in Coconut source)
            else:  #282 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #282 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #282 (line in Coconut source)

    raise _coconut_MatchError('match parseURI(escapeURIString(isAllowedInURI, location)):', _coconut_case_match_to_1)  #282 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_request)  #275 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def parseRequest(url: str) -> T.Any:  #287 (line in Coconut source)
    """
    parseRequest :: MonadThrow m => String -> m Request
    -- such as parseRequest("http://a.com"), or parseRequest("POST http://a.com")
    """  #291 (line in Coconut source)
    return _coconut_tail_call_of(either)(throwM, pure, _parse_request(url))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRequest)  #287 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def parseRequest_(url: str) -> Request:  #295 (line in Coconut source)
    """
    parseRequest_ :: String -> Request
    -- raises an InvalidUrlException if it isn't valid
    """  #299 (line in Coconut source)
    return _coconut_tail_call_of(either)(throw, ident, _parse_request(url))  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRequest_)  #295 (line in Coconut source)


@_coconut_tco  #303 (line in Coconut source)
def parseUrlThrow(url: str) -> T.Any:  #303 (line in Coconut source)
    """
    parseUrlThrow :: MonadThrow m => String -> m Request
    -- like parseRequest, for a request that throws unless the response's
    --  status is a 200
    """  #308 (line in Coconut source)
    return _coconut_tail_call_of(either)(throwM, _coconut_base_compose(setRequestCheckStatus, (pure, 0, False)), _parse_request(url))  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseUrlThrow)  #303 (line in Coconut source)


parseUrl = parseUrlThrow  #312 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def requestFromURI(uri: URI) -> T.Any:  #315 (line in Coconut source)
    """
    requestFromURI :: MonadThrow m => URI -> m Request
    """  #318 (line in Coconut source)
    return _coconut_tail_call_of(either)(  #319 (line in Coconut source)
        lambda reason: throwM(InvalidUrlException(show(uri), reason)),  #320 (line in Coconut source)
        pure,  #321 (line in Coconut source)
        _set_uri(defaultRequest, uri))  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requestFromURI)  #315 (line in Coconut source)


@_coconut_tco  #326 (line in Coconut source)
def requestFromURI_(uri: URI) -> Request:  #326 (line in Coconut source)
    """
    requestFromURI_ :: URI -> Request
    """  #329 (line in Coconut source)
    return _coconut_tail_call_of(either)(  #330 (line in Coconut source)
        lambda reason: throw(InvalidUrlException(show(uri), reason)),  #331 (line in Coconut source)
        ident,  #332 (line in Coconut source)
        _set_uri(defaultRequest, uri))  #333 (line in Coconut source)


# Checking responses:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requestFromURI_)  #326 (line in Coconut source)


@_coconut_tco  #340 (line in Coconut source)
def throwErrorStatusCodes(req: Request, res: Response[BodyReader]) -> IO[Unit]:  #340 (line in Coconut source)
    """
    throwErrorStatusCodes :: MonadIO m => Request -> Response BodyReader -> m ()
    -- throws a StatusCodeException, with the start of the body, unless the
    --  status is one of success
    """  #345 (line in Coconut source)
    if statusIsSuccessful(res.responseStatus):  #346 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(())  #346 (line in Coconut source)
    return _coconut_tail_call_of((bind))(brReadSome(res.responseBody, 1024), (lambda start: (  #346 (line in Coconut source)
        _throw_later(  #347 (line in Coconut source)
            HttpExceptionRequest(req, StatusCodeException(fmap(const(()), res), start))))))  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwErrorStatusCodes)  #340 (line in Coconut source)


@_coconut_tco  #353 (line in Coconut source)
def _throw_later(exc: BaseException) -> IO[T.Any]:  #353 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: throw(exc))  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throw_later)  #353 (line in Coconut source)


@_coconut_tco  #356 (line in Coconut source)
def setRequestCheckStatus(req: Request) -> Request:  #356 (line in Coconut source)
    """
    setRequestCheckStatus :: Request -> Request
    -- throws for a response that isn't a success
    """  #360 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(checkResponse=throwErrorStatusCodes)  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestCheckStatus)  #356 (line in Coconut source)


@_coconut_tco  #364 (line in Coconut source)
def setRequestIgnoreStatus(req: Request) -> Request:  #364 (line in Coconut source)
    """
    setRequestIgnoreStatus :: Request -> Request
    -- doesn't throw, whatever the status (the default)
    """  #368 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(checkResponse=defaultRequest.checkResponse)  #369 (line in Coconut source)


# Timeouts:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestIgnoreStatus)  #364 (line in Coconut source)


@_coconut_tco  #375 (line in Coconut source)
def responseTimeoutMicro(microseconds: int) -> ResponseTimeout:  #375 (line in Coconut source)
    """
    responseTimeoutMicro :: Int -> ResponseTimeout
    """  #378 (line in Coconut source)
    return _coconut_tail_call_of(ResponseTimeoutMicro)(microseconds)  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseTimeoutMicro)  #375 (line in Coconut source)


responseTimeoutNone: ResponseTimeout = ResponseTimeoutNone()  #382 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #382 (line in Coconut source)
responseTimeoutDefault: ResponseTimeout = ResponseTimeoutDefault()  #383 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #383 (line in Coconut source)


if TYPE_CHECKING:  #386 (line in Coconut source)
    @_coconut_tco  #386 (line in Coconut source)
    def _seconds(timeout: ResponseTimeout, default: ResponseTimeout) -> _coconut.typing.Optional[float]:  #386 (line in Coconut source)
        """How many seconds to wait, given the manager's timeout, or None for forever."""  #386 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #386 (line in Coconut source)
            if _coconut.isinstance(timeout, _coconut.unhandled_data_type(ResponseTimeoutMicro, 1)[0] or ResponseTimeoutMicro) or _coconut.isinstance(timeout, _coconut.unhandled_data_type(ResponseTimeoutNone, 0)[0] or ResponseTimeoutNone) or _coconut.isinstance(timeout, _coconut.unhandled_data_type(ResponseTimeoutDefault, 0)[0] or ResponseTimeoutDefault):  #386 (line in Coconut source)
                pass  #386 (line in Coconut source)
            else:  #386 (line in Coconut source)
                _coconut.match_must_be_total(timeout)  #386 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, ResponseTimeoutMicro, 'ResponseTimeoutMicro', 1)  # type: _coconut_matched_fields  #389 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, ResponseTimeoutNone, 'ResponseTimeoutNone', 0)  # type: _coconut_matched_fields  #390 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, ResponseTimeoutDefault, 'ResponseTimeoutDefault', 0)  # type: _coconut_matched_fields  #391 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, ResponseTimeoutDefault, 'ResponseTimeoutDefault', 0)  # type: _coconut_matched_fields  #392 (line in Coconut source)
        if _coconut.isinstance(timeout, ResponseTimeoutMicro):  #389 (line in Coconut source)
            microseconds = _coconut.fields_of(ResponseTimeoutMicro)(timeout)[0]  #389 (line in Coconut source)
            return microseconds / 10**6  #389 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(ResponseTimeoutNone, _coconut.typing.cast(ResponseTimeoutNone, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #390 (line in Coconut source)
        if _coconut.is_instance(timeout, _coconut_case_instance_0):  #390 (line in Coconut source)
            return None  #390 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(ResponseTimeoutDefault, _coconut.typing.cast(ResponseTimeoutDefault, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #391 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(ResponseTimeoutDefault, _coconut.typing.cast(ResponseTimeoutDefault, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #391 (line in Coconut source)
        if _coconut.is_instance(timeout, _coconut_case_instance_1) and _coconut.is_instance(default, _coconut_case_instance_2):  #391 (line in Coconut source)
            return 30  #391 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(ResponseTimeoutDefault, _coconut.typing.cast(ResponseTimeoutDefault, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #392 (line in Coconut source)
        if _coconut.is_instance(timeout, _coconut_case_instance_3):  #392 (line in Coconut source)
            _coconut_case_default_0 = _coconut_sentinel  #392 (line in Coconut source)
            return _seconds(_coconut_case_default_0, ResponseTimeoutDefault())  #392 (line in Coconut source)


# Proxies:

        raise _coconut.NotImplementedError  #386 (line in Coconut source)
else:  #386 (line in Coconut source)
    @_coconut_tco  #386 (line in Coconut source)
    @_coconut_match_params('1 timeout, default', {"timeout": 'ResponseTimeout', "default": 'ResponseTimeout', "return": '_coconut.typing.Optional[float]'})  #386 (line in Coconut source)
    def _seconds(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #386 (line in Coconut source)
        """How many seconds to wait, given the manager's timeout, or None for forever."""  #386 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #386 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #386 (line in Coconut source)
        while True:  #386 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #386 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #386 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #386 (line in Coconut source)
            if not _coconut_match_check_1:  #389 (line in Coconut source)
                if _coconut_match_args_len == 2:  #389 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #389 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, ResponseTimeoutMicro):  #389 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, ResponseTimeoutMicro, 'ResponseTimeoutMicro', 1)  # type: _coconut_matched_fields  #389 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #389 (line in Coconut source)
                            _coconut_match_set_name_microseconds = _coconut_match_temp_9[0]  #389 (line in Coconut source)
                            if not _coconut_match_kwargs:  #389 (line in Coconut source)
                                _coconut_match_check_1 = True  #389 (line in Coconut source)
                if _coconut_match_check_1:  #389 (line in Coconut source)
                    microseconds = _coconut_match_set_name_microseconds  #389 (line in Coconut source)

                    return microseconds / 10**6  #389 (line in Coconut source)

            if not _coconut_match_check_1:  #390 (line in Coconut source)
                if _coconut_match_args_len == 2:  #390 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #390 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, ResponseTimeoutNone):  #390 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, ResponseTimeoutNone, 'ResponseTimeoutNone', 0)  # type: _coconut_matched_fields  #390 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #390 (line in Coconut source)
                            if not _coconut_match_kwargs:  #390 (line in Coconut source)
                                _coconut_match_check_1 = True  #390 (line in Coconut source)
                if _coconut_match_check_1:  #390 (line in Coconut source)

                    return None  #390 (line in Coconut source)

            if not _coconut_match_check_1:  #391 (line in Coconut source)
                if _coconut_match_args_len == 2:  #391 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #391 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1]  #391 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_12, ResponseTimeoutDefault)) and (_coconut.isinstance(_coconut_match_temp_13, ResponseTimeoutDefault)):  #391 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, ResponseTimeoutDefault, 'ResponseTimeoutDefault', 0)  # type: _coconut_matched_fields  #391 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_13, ResponseTimeoutDefault, 'ResponseTimeoutDefault', 0)  # type: _coconut_matched_fields  #391 (line in Coconut source)
                        if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_15 is not None):  #391 (line in Coconut source)
                            if not _coconut_match_kwargs:  #391 (line in Coconut source)
                                _coconut_match_check_1 = True  #391 (line in Coconut source)
                if _coconut_match_check_1:  #391 (line in Coconut source)

                    return 30  #391 (line in Coconut source)

            if not _coconut_match_check_1:  #392 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("default" in _coconut_match_kwargs)):  #392 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #392 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("default")  #392 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, ResponseTimeoutDefault):  #392 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_16, ResponseTimeoutDefault, 'ResponseTimeoutDefault', 0)  # type: _coconut_matched_fields  #392 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_17  #392 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #392 (line in Coconut source)
                            if not _coconut_match_kwargs:  #392 (line in Coconut source)
                                _coconut_match_check_1 = True  #392 (line in Coconut source)
                if _coconut_match_check_1:  #392 (line in Coconut source)
                    default = _coconut_match_set_name_default  #392 (line in Coconut source)

                    try:  #392 (line in Coconut source)
                        _coconut_tre_check_0 = _seconds is _coconut_recursive_func_0  #392 (line in Coconut source)
                    except _coconut.NameError:  #392 (line in Coconut source)
                        _coconut_tre_check_0 = False  #392 (line in Coconut source)
                    if _coconut_tre_check_0:  #392 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(default, ResponseTimeoutDefault())  #392 (line in Coconut source)
                        continue  #392 (line in Coconut source)
                    else:  #392 (line in Coconut source)
                        return _coconut_tail_call_of(_seconds)(default, ResponseTimeoutDefault())  #392 (line in Coconut source)






            if _coconut_match_check_1 is False:  #386 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _seconds', _coconut_match_args, _coconut_match_kwargs)  #386 (line in Coconut source)
            return None  #386 (line in Coconut source)

    _coconut_recursive_func_0 = _seconds  #386 (line in Coconut source)



if TYPE_CHECKING:  #397 (line in Coconut source)
    ProxyOverride = _coconut.TypeAliasType("ProxyOverride", '_coconut.typing.Callable[[Request], Request]')  # type: _coconut.typing.TypeAlias  #397 (line in Coconut source)
else:  #397 (line in Coconut source)
    ProxyOverride = _coconut_type_alias('ProxyOverride', '_coconut.typing.Callable[[Request], Request]', _coconut.globals())  #397 (line in Coconut source)


#: proxyFromRequest :: ProxyOverride
#: -- whatever the request says
proxyFromRequest: ProxyOverride = ident  #401 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #401 (line in Coconut source)


@_coconut_tco  #404 (line in Coconut source)
def noProxy(req: Request) -> Request:  #404 (line in Coconut source)
    """
    noProxy :: ProxyOverride
    """  #407 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(proxy=nothing)  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noProxy)  #404 (line in Coconut source)


def useProxy(proxy: Proxy) -> ProxyOverride:  #411 (line in Coconut source)
    """
    useProxy :: Proxy -> ProxyOverride
    -- for every request
    """  #415 (line in Coconut source)
    return _coconut.operator.methodcaller("_replace", proxy=Just(proxy))  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(useProxy)  #411 (line in Coconut source)


def proxyEnvironment(fallback: Maybe[Proxy]) -> ProxyOverride:  #419 (line in Coconut source)
    """
    proxyEnvironment :: Maybe Proxy -> ProxyOverride
    -- what the http_proxy, https_proxy, and no_proxy environment variables
    --  say (or the system's settings), and the fallback if they don't
    """  #424 (line in Coconut source)
    return _coconut_partial(_from_environment, fallback)  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(proxyEnvironment)  #419 (line in Coconut source)


@_coconut_tco  #428 (line in Coconut source)
def _from_environment(fallback: Maybe[Proxy], req: Request) -> Request:  #428 (line in Coconut source)
    address = _urllib.getproxies().get("https" if req.secure else "http")  #429 (line in Coconut source)
    host = strippedHostName(req.host).decode("latin-1")  #430 (line in Coconut source)
    if address is None:  #431 (line in Coconut source)
        return _coconut_tail_call_of(req._replace)(proxy=fallback)  #432 (line in Coconut source)
    if _urllib.proxy_bypass(host):  #433 (line in Coconut source)
        return _coconut_tail_call_of(noProxy)(req)  #434 (line in Coconut source)
    server = parseRequest_(address if "://" in address else "http://" + address)  #435 (line in Coconut source)
    auth = [  #436 (line in Coconut source)
        (hProxyAuthorization, value)  #437 (line in Coconut source)
        for name, value in server.requestHeaders  #438 (line in Coconut source)
        if name == hAuthorization]  #439 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(  #441 (line in Coconut source)
        proxy=Just(Proxy(server.host, server.port)),  #442 (line in Coconut source)
        requestHeaders=[*auth, *req.requestHeaders])  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_environment)  #428 (line in Coconut source)


def strippedHostName(host: bytes) -> bytes:  #447 (line in Coconut source)
    """
    strippedHostName :: String -> String
    -- without the brackets of an IPv6 address
    """  #451 (line in Coconut source)
    return host[1:-1] if host.startswith(b"[") and host.endswith(b"]") else host  #452 (line in Coconut source)


#: defaultProxy :: ProxyOverride
if not TYPE_CHECKING: _coconut_lazy_annotate_def(strippedHostName)  #447 (line in Coconut source)


defaultProxy: ProxyOverride = proxyEnvironment(nothing)  #456 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #456 (line in Coconut source)


# Managers:


class ManagerSettings(_coconut.typing.NamedTuple("ManagerSettings", [("managerConnCount", 'int'), ("managerIdleConnectionCount", 'int'), ("managerResponseTimeout", 'ResponseTimeout'), ("managerModifyRequest", '_coconut.typing.Callable[[Request], IO[Request]]'), ("managerModifyResponse", '_coconut.typing.Callable[[Response[BodyReader]], IO[Response[BodyReader]]]'), ("managerProxyInsecure", 'ProxyOverride'), ("managerProxySecure", 'ProxyOverride'), ("managerTlsContext", '_coconut.typing.Optional[(_coconut.typing.Callable[[], _ssl.SSLContext])]')])):  #462 (line in Coconut source)
    """
    data ManagerSettings
    -- managerConnCount is how many idle connections to keep for each host.
    --  Without a managerTlsContext (which tlsManagerSettings has), there's
    --  no https.
    """  #479 (line in Coconut source)


#: defaultManagerSettings :: ManagerSettings
#: -- only for http: use tlsManagerSettings for https too
    __slots__ = ()  #462 (line in Coconut source)
    _coconut_is_data = True  #462 (line in Coconut source)
    __match_args__ = ('managerConnCount', 'managerIdleConnectionCount', 'managerResponseTimeout', 'managerModifyRequest', 'managerModifyResponse', 'managerProxyInsecure', 'managerProxySecure', 'managerTlsContext')  #462 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #462 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #462 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #462 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #462 (line in Coconut source)
    def __eq__(self, other):  #462 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #462 (line in Coconut source)
    def __hash__(self):  #462 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #462 (line in Coconut source)
    if not TYPE_CHECKING:  #462 (line in Coconut source)
        managerConnCount: int  #462 (line in Coconut source)
        managerIdleConnectionCount: int  #462 (line in Coconut source)
        managerResponseTimeout: ResponseTimeout  #462 (line in Coconut source)
        managerModifyRequest: _coconut.typing.Callable[[Request], IO[Request]]  #462 (line in Coconut source)
        managerModifyResponse: _coconut.typing.Callable[[Response[BodyReader]], IO[Response[BodyReader]]]  #462 (line in Coconut source)
        managerProxyInsecure: ProxyOverride  #462 (line in Coconut source)
        managerProxySecure: ProxyOverride  #462 (line in Coconut source)
        managerTlsContext: _coconut.typing.Optional[(_coconut.typing.Callable[[], _ssl.SSLContext])]  #462 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #462 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #462 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #462 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #462 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #462 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (managerConnCount, managerIdleConnectionCount, managerResponseTimeout, managerModifyRequest, managerModifyResponse, managerProxyInsecure, managerProxySecure, managerTlsContext,) = _coconut.data_field_getters(8)  #462 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #462 (line in Coconut source)
    def __new__(cls,  #462 (line in Coconut source)
        managerConnCount: int=10,  #463 (line in Coconut source)
        managerIdleConnectionCount: int=512,  #464 (line in Coconut source)
        managerResponseTimeout: ResponseTimeout=ResponseTimeoutDefault(),  #465 (line in Coconut source)
        managerModifyRequest: _coconut.typing.Callable[[Request], IO[Request]]=IO.__pure__,  #466 (line in Coconut source)
        managerModifyResponse: _coconut.typing.Callable[[Response[BodyReader]], IO[  #467 (line in Coconut source)
            Response[BodyReader]]  #468 (line in Coconut source)
        ]=IO.__pure__,  #469 (line in Coconut source)
        managerProxyInsecure: ProxyOverride=defaultProxy,  #470 (line in Coconut source)
        managerProxySecure: ProxyOverride=defaultProxy,  #471 (line in Coconut source)
        managerTlsContext: _coconut.typing.Optional[(_coconut.typing.Callable[[], _ssl.SSLContext])]=None):  #472 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (managerConnCount, managerIdleConnectionCount, managerResponseTimeout, managerModifyRequest, managerModifyResponse, managerProxyInsecure, managerProxySecure, managerTlsContext))  #462 (line in Coconut source)
    if not TYPE_CHECKING:  #462 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7]}  #462 (line in Coconut source)
        _field_defaults = {"managerConnCount": __new__.__defaults__[0], "managerIdleConnectionCount": __new__.__defaults__[1], "managerResponseTimeout": __new__.__defaults__[2], "managerModifyRequest": __new__.__defaults__[3], "managerModifyResponse": __new__.__defaults__[4], "managerProxyInsecure": __new__.__defaults__[5], "managerProxySecure": __new__.__defaults__[6], "managerTlsContext": __new__.__defaults__[7]}  #462 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('managerConnCount', 'managerIdleConnectionCount', 'managerResponseTimeout', 'managerModifyRequest', 'managerModifyResponse', 'managerProxyInsecure', 'managerProxySecure', 'managerTlsContext'))  #462 (line in Coconut source)

defaultManagerSettings: ManagerSettings = ManagerSettings()  #484 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #484 (line in Coconut source)


@_coconut_tco  #487 (line in Coconut source)
def managerSetProxy(  #487 (line in Coconut source)
    override: ProxyOverride,  #488 (line in Coconut source)
    settings: ManagerSettings  #489 (line in Coconut source)
    ) -> ManagerSettings:  #490 (line in Coconut source)
    """
    managerSetProxy :: ProxyOverride -> ManagerSettings -> ManagerSettings
    """  #493 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(managerProxyInsecure=override, managerProxySecure=override)  #494 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(managerSetProxy)  #487 (line in Coconut source)


@_coconut_tco  #497 (line in Coconut source)
def managerSetInsecureProxy(  #497 (line in Coconut source)
    override: ProxyOverride,  #498 (line in Coconut source)
    settings: ManagerSettings  #499 (line in Coconut source)
    ) -> ManagerSettings:  #500 (line in Coconut source)
    """
    managerSetInsecureProxy :: ProxyOverride -> ManagerSettings -> ManagerSettings
    -- for http
    """  #504 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(managerProxyInsecure=override)  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(managerSetInsecureProxy)  #497 (line in Coconut source)


@_coconut_tco  #508 (line in Coconut source)
def managerSetSecureProxy(  #508 (line in Coconut source)
    override: ProxyOverride,  #509 (line in Coconut source)
    settings: ManagerSettings  #510 (line in Coconut source)
    ) -> ManagerSettings:  #511 (line in Coconut source)
    """
    managerSetSecureProxy :: ProxyOverride -> ManagerSettings -> ManagerSettings
    -- for https
    """  #515 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(managerProxySecure=override)  #516 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(managerSetSecureProxy)  #508 (line in Coconut source)


if TYPE_CHECKING:  #519 (line in Coconut source)
    _Key = _coconut.TypeAliasType("_Key", '(_coconut.typing.Tuple[bool, bytes, int, Maybe[Proxy]])')  # type: _coconut.typing.TypeAlias  #519 (line in Coconut source)
else:  #519 (line in Coconut source)
    _Key = _coconut_type_alias('_Key', '(_coconut.typing.Tuple[bool, bytes, int, Maybe[Proxy]])', _coconut.globals())  #519 (line in Coconut source)


#: how long to keep a connection that isn't being used, in seconds
_IDLE = 30  #522 (line in Coconut source)


class Manager():  #525 (line in Coconut source)
    """
    data Manager
    -- what makes connections, and keeps them once they've been used, so
    --  that later requests are faster; make one, and share it
    """  #530 (line in Coconut source)
    __slots__ = ("settings", "tls", "_idle", "_lock")  #531 (line in Coconut source)

    def __init__(self, settings: ManagerSettings) -> None:  #533 (line in Coconut source)
        self.settings = settings  # NOQA (a manager's state)  #534 (line in Coconut source)
        self.tls = settings.managerTlsContext() if settings.managerTlsContext is not None else None  # NOQA (a manager's state)  #535 (line in Coconut source)
        self._idle: _coconut.typing.Sequence[(_coconut.typing.Tuple[_Key, float, _H.Connection])] = ()  # NOQA (the connections that aren't being used)  #536 (line in Coconut source)
        self._lock = _threading.Lock()  # NOQA (a manager's state)  #537 (line in Coconut source)


    @_coconut_tco  #539 (line in Coconut source)
    def _swap(self, func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #539 (line in Coconut source)
        """Update the idle connections with a function that also gives a result."""  #540 (line in Coconut source)

        def swapped() -> T.Any:  #542 (line in Coconut source)
            with self._lock:  #543 (line in Coconut source)
                idle, result = func(self._idle)  #544 (line in Coconut source)
                self._idle = idle  # NOQA (the connections that aren't being used)  #545 (line in Coconut source)
                return result  #546 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(swapped, None, lambda: {"T": lambda: T})  #542 (line in Coconut source)


        return _coconut_tail_call_of(_masked)(swapped)  #548 (line in Coconut source)


    @_coconut_tco  #550 (line in Coconut source)
    def take(self, key: _Key) -> _coconut.typing.Optional[_H.Connection]:  #550 (line in Coconut source)
        """An idle connection, if there's one that still works."""  #551 (line in Coconut source)

        def pick(idle: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #553 (line in Coconut source)
            _coconut_where_found_0 = next((item for item in reversed(idle) if item[0] == key), None)  #555 (line in Coconut source)

            return ([item for item in idle if item is not _coconut_where_found_0], _coconut_where_found_0)  #554 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(pick, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut})  #553 (line in Coconut source)


        found = self._swap(pick)  #557 (line in Coconut source)
        if found is None:  #558 (line in Coconut source)
            return None  #559 (line in Coconut source)
        _found_key, since, connection = found  #560 (line in Coconut source)
        if _time.monotonic() - since < _IDLE and not connection.is_stale():  #561 (line in Coconut source)
            return connection  #562 (line in Coconut source)
        connection.close()  #563 (line in Coconut source)
        return _coconut_tail_call_of(self.take)(key)  #564 (line in Coconut source)


    def put(self, key: _Key, connection: _H.Connection) -> None:  #566 (line in Coconut source)
        """Keep a connection that's been used, closing any that there are too many of or that are too old."""  #567 (line in Coconut source)
        connection.set_timeout(None)  #568 (line in Coconut source)
        now = _time.monotonic()  #569 (line in Coconut source)

        def add(idle: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #571 (line in Coconut source)
            _coconut_where_items_0 = (*idle, (key, now, connection))  #573 (line in Coconut source)
            _coconut_where_fresh_0 = [item for item in _coconut_where_items_0 if now - item[1] < _IDLE]  #574 (line in Coconut source)
            _coconut_where_same_0 = [item for item in _coconut_where_fresh_0 if item[0] == key][  #575 (line in Coconut source)
                -self.settings.managerConnCount:]  #576 (line in Coconut source)
            _coconut_where_others_0 = [item for item in _coconut_where_fresh_0 if item[0] != key]  #578 (line in Coconut source)
            _coconut_where_kept_0 = (*_coconut_where_others_0, *_coconut_where_same_0)[-self.settings.managerIdleConnectionCount:]  #579 (line in Coconut source)

            return (_coconut_where_kept_0, [item for item in _coconut_where_items_0 if item not in _coconut_where_kept_0])  #572 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(add, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut})  #571 (line in Coconut source)


        consume((old.close() for _, _, old in self._swap(add)))  #581 (line in Coconut source)


    def close(self) -> None:  #583 (line in Coconut source)
        consume(  #584 (line in Coconut source)
            (connection.close() for _, _, connection in self._swap(lambda idle: ((), idle))))  #585 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #584 (line in Coconut source)

@_coconut_tco  #589 (line in Coconut source)
def newManager(settings: ManagerSettings) -> IO[Manager]:  #589 (line in Coconut source)
    """
    newManager :: ManagerSettings -> IO Manager
    """  #592 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Manager(settings))  #593 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newManager)  #589 (line in Coconut source)


@_coconut_tco  #596 (line in Coconut source)
def closeManager(manager: Manager) -> IO[Unit]:  #596 (line in Coconut source)
    """
    closeManager :: Manager -> IO ()
    -- (which Haskell does by itself, and there's no need to here either)
    """  #600 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (() if (__coconut_none_coalesce_0__ := manager.close()) is None else __coconut_none_coalesce_0__))  #601 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeManager)  #596 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #604 (line in Coconut source)

@_coconut_tco  #607 (line in Coconut source)
def withManager(settings: ManagerSettings, use: _coconut.typing.Callable[[Manager], IO[_coconut_typevar_A_0]]) -> IO[_coconut_typevar_A_0]:  #604 (line in Coconut source)
    """
    withManager :: ManagerSettings -> (Manager -> IO a) -> IO a
    """  #607 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(newManager(settings), closeManager, use)  #608 (line in Coconut source)


# Connecting:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(withManager)  #604 (line in Coconut source)


def _host_and_port(req: Request) -> bytes:  #613 (line in Coconut source)
    return b"%b:%d" % (req.host, req.port)  #613 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_host_and_port)  #613 (line in Coconut source)


def _tunnel(connection: _H.Connection, req: Request, proxy: Proxy) -> None:  #616 (line in Coconut source)
    """Have the proxy connect to where the request's going, for https."""  #617 (line in Coconut source)
    auth = [header for header in req.requestHeaders if header[0] == hProxyAuthorization]  #618 (line in Coconut source)
    address = _host_and_port(req)  #619 (line in Coconut source)
    connection.send(  #620 (line in Coconut source)
        b"CONNECT %b HTTP/1.1\r\n" % address  #621 (line in Coconut source)
        + _H.render_headers([(hHost, address), *auth]))  #622 (line in Coconut source)
    _version, status, _headers = _read_head(connection)  #624 (line in Coconut source)
    if not statusIsSuccessful(status):  #625 (line in Coconut source)
        raise HttpExceptionRequest(  #626 (line in Coconut source)
            req, ProxyConnectException(proxy.proxyHost, proxy.proxyPort, status))  #627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tunnel)  #616 (line in Coconut source)


def _connect(manager: Manager, req: Request, seconds: _coconut.typing.Optional[float]) -> _H.Connection:  #631 (line in Coconut source)
    if req.secure and manager.tls is None:  #632 (line in Coconut source)
        raise HttpExceptionRequest(req, TlsNotSupported())  #633 (line in Coconut source)
    proxy = maybe(None, ident, req.proxy)  #634 (line in Coconut source)
    host, port = (  #635 (line in Coconut source)
        (req.host, req.port) if proxy is None else (proxy.proxyHost, proxy.proxyPort))  #636 (line in Coconut source)
    try:  #638 (line in Coconut source)
        sock = _H.connect_tcp(strippedHostName(host).decode("latin-1"), port, seconds)  #639 (line in Coconut source)
    except (TimeoutError, _socket.timeout):  #640 (line in Coconut source)
        raise HttpExceptionRequest(req, ConnectionTimeout()) from None  #641 (line in Coconut source)
    except (OSError, UnicodeError) as exc:  #642 (line in Coconut source)
        raise HttpExceptionRequest(req, ConnectionFailure(exc)) from exc  #643 (line in Coconut source)
    try:  #644 (line in Coconut source)
        if manager.tls is None or not req.secure:  #645 (line in Coconut source)
            return _H.Connection(sock)  #646 (line in Coconut source)
        if proxy is not None:  #647 (line in Coconut source)
            tunnel = _H.Connection(sock)  #648 (line in Coconut source)
            tunnel.set_timeout(seconds)  #649 (line in Coconut source)
            _tunnel(tunnel, req, proxy)  #650 (line in Coconut source)
        sock.settimeout(seconds)  #651 (line in Coconut source)
        return _H.Connection(  #652 (line in Coconut source)
            manager.tls.wrap_socket(  #653 (line in Coconut source)
                sock, server_hostname=strippedHostName(req.host).decode("latin-1")))  #654 (line in Coconut source)
    except HttpException:  #657 (line in Coconut source)
        sock.close()  #658 (line in Coconut source)
        raise  #659 (line in Coconut source)
    except BaseException as err:  #660 (line in Coconut source)
        sock.close()  #661 (line in Coconut source)
        raise _reraised(req, err)  #662 (line in Coconut source)


# Sending requests, and reading responses:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_connect)  #631 (line in Coconut source)


if TYPE_CHECKING:  #667 (line in Coconut source)
    _Head = _coconut.TypeAliasType("_Head", '(_coconut.typing.Tuple[HttpVersion, Status, _coconut.typing.Sequence[Header]])')  # type: _coconut.typing.TypeAlias  #667 (line in Coconut source)
else:  #667 (line in Coconut source)
    _Head = _coconut_type_alias('_Head', '(_coconut.typing.Tuple[HttpVersion, Status, _coconut.typing.Sequence[Header]])', _coconut.globals())  #667 (line in Coconut source)



def _parse_status_line(line: bytes) -> (_coconut.typing.Tuple[HttpVersion, Status]):  #670 (line in Coconut source)
    version, _space, rest = line.partition(b" ")  #671 (line in Coconut source)
    code, _space2, message = rest.partition(b" ")  #672 (line in Coconut source)
    major, dot, minor = (  #673 (line in Coconut source)
        version.removeprefix(b"HTTP/").partition(b".")  #674 (line in Coconut source)
        if version.startswith(b"HTTP/")  #675 (line in Coconut source)
        else (b"", b"", b""))  #676 (line in Coconut source)
    if not (  #678 (line in Coconut source)
        dot and major.isdigit() and minor.isdigit() and len(code) == 3 and code.isdigit()):  #679 (line in Coconut source)
        raise _BadStatusLine(line)  #681 (line in Coconut source)
    return (HttpVersion(int(major), int(minor)), Status(int(code), message))  #682 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_status_line)  #670 (line in Coconut source)


class _BadStatusLine(_H.HttpError):  #685 (line in Coconut source)
    """The first line of a response (this exception's argument) isn't one."""  #686 (line in Coconut source)


def _read_head(connection: _H.Connection) -> _Head:  #689 (line in Coconut source)
    version, status = _parse_status_line(_H.read_line(connection))  #690 (line in Coconut source)
    return (version, status, _H.read_headers(connection))  #691 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_head)  #689 (line in Coconut source)


@_coconut_tco  #694 (line in Coconut source)
def _final_head(connection: _H.Connection, hints: _coconut.typing.Sequence[Header]) -> (_coconut.typing.Tuple[_Head, _coconut.typing.Sequence[Header]]):  #694 (line in Coconut source)
    """The start of a response, after any that only say that there's one coming, and the headers of any early hints."""  #695 (line in Coconut source)
    while True:  #694 (line in Coconut source)
        head = _read_head(connection)  #696 (line in Coconut source)
        code = head[1].statusCode  #697 (line in Coconut source)
        if 100 <= code < 200 and code != 101:  #698 (line in Coconut source)
            try:  #699 (line in Coconut source)
                _coconut_tre_check_0 = _final_head is _coconut_recursive_func_1  #699 (line in Coconut source)
            except _coconut.NameError:  #699 (line in Coconut source)
                _coconut_tre_check_0 = False  #699 (line in Coconut source)
            if _coconut_tre_check_0:  #699 (line in Coconut source)
                (connection, hints,) = (connection, [*hints, *head[2]] if code == 103 else hints,)  #699 (line in Coconut source)
                continue  #699 (line in Coconut source)
            else:  #699 (line in Coconut source)
                return _coconut_tail_call_of(_final_head)(connection, [*hints, *head[2]] if code == 103 else hints)  #699 (line in Coconut source)

        return (head, hints)  #700 (line in Coconut source)
        return None  #694 (line in Coconut source)


_coconut_recursive_func_1 = _final_head  #694 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_final_head)  #694 (line in Coconut source)


@_coconut_tco  #703 (line in Coconut source)
def _as_http_exception(req: Request, err: BaseException) -> BaseException:  #703 (line in Coconut source)
    _coconut_case_match_to_2 = err  #704 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #705 (line in Coconut source)
    if TYPE_CHECKING:  #705 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #705 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, TimeoutError):  #705 (line in Coconut source)
        _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_2, TimeoutError, 'TimeoutError', 0)  # type: _coconut_matched_fields  #705 (line in Coconut source)
        if _coconut_match_temp_19 is not None:  #705 (line in Coconut source)
            _coconut_case_match_check_2 = True  #705 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #705 (line in Coconut source)
        return _coconut_tail_call_of(HttpExceptionRequest)(req, ResponseTimeoutException())  #705 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #706 (line in Coconut source)
        if TYPE_CHECKING:  #706 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #706 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _H.ClosedEarly):  #706 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_2, _H.ClosedEarly, '_H.ClosedEarly', 0)  # type: _coconut_matched_fields  #706 (line in Coconut source)
            if _coconut_match_temp_20 is not None:  #706 (line in Coconut source)
                _coconut_case_match_check_2 = True  #706 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #706 (line in Coconut source)
            return _coconut_tail_call_of(HttpExceptionRequest)(req, NoResponseDataReceived())  #706 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #707 (line in Coconut source)
        if TYPE_CHECKING:  #707 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #707 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _H.IncompleteHead):  #707 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_2, _H.IncompleteHead, '_H.IncompleteHead', 0)  # type: _coconut_matched_fields  #707 (line in Coconut source)
            if _coconut_match_temp_21 is not None:  #707 (line in Coconut source)
                _coconut_case_match_check_2 = True  #707 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #707 (line in Coconut source)
            return _coconut_tail_call_of(HttpExceptionRequest)(req, IncompleteHeaders())  #707 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #708 (line in Coconut source)
        if TYPE_CHECKING:  #708 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #708 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _H.LineTooLong):  #708 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_2, _H.LineTooLong, '_H.LineTooLong', 0)  # type: _coconut_matched_fields  #708 (line in Coconut source)
            if _coconut_match_temp_22 is not None:  #708 (line in Coconut source)
                _coconut_case_match_check_2 = True  #708 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #708 (line in Coconut source)
            return _coconut_tail_call_of(HttpExceptionRequest)(req, OverlongHeaders())  #708 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #709 (line in Coconut source)
        if TYPE_CHECKING:  #709 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #709 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _H.TooManyHeaders):  #709 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_2, _H.TooManyHeaders, '_H.TooManyHeaders', 0)  # type: _coconut_matched_fields  #709 (line in Coconut source)
            if _coconut_match_temp_23 is not None:  #709 (line in Coconut source)
                _coconut_case_match_check_2 = True  #709 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #709 (line in Coconut source)
            return _coconut_tail_call_of(HttpExceptionRequest)(req, TooManyHeaderFields())  #709 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #710 (line in Coconut source)
        if TYPE_CHECKING:  #710 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #710 (line in Coconut source)
            try: assert not _coconut.isinstance(err, (_coconut.unhandled_data_type(TimeoutError, 0)[0] or TimeoutError, _coconut.unhandled_data_type(_H.ClosedEarly, 0)[0] or _H.ClosedEarly, _coconut.unhandled_data_type(_H.IncompleteHead, 0)[0] or _H.IncompleteHead, _coconut.unhandled_data_type(_H.LineTooLong, 0)[0] or _H.LineTooLong, _coconut.unhandled_data_type(_H.TooManyHeaders, 0)[0] or _H.TooManyHeaders))  #710 (line in Coconut source)
            finally: pass  #710 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _H.BadHeader):  #710 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_2, _H.BadHeader, '_H.BadHeader', 0)  # type: _coconut_matched_fields  #710 (line in Coconut source)
            if _coconut_match_temp_24 is not None:  #710 (line in Coconut source)
                _coconut_case_match_check_2 = True  #710 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #710 (line in Coconut source)
            if TYPE_CHECKING:  #710 (line in Coconut source)
                try: assert _coconut.isinstance(err, _H.BadHeader)  #710 (line in Coconut source)
                finally: pass  #710 (line in Coconut source)
            return _coconut_tail_call_of(HttpExceptionRequest)(req, InvalidHeader(err.args[0]))  #710 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #711 (line in Coconut source)
        if TYPE_CHECKING:  #711 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #711 (line in Coconut source)
            try: assert not _coconut.isinstance(err, _coconut.unhandled_data_type(_H.BadHeader, 0)[0] or _H.BadHeader)  #711 (line in Coconut source)
            finally: pass  #711 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _BadStatusLine):  #711 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_match_fields(_coconut_case_match_to_2, _BadStatusLine, '_BadStatusLine', 0)  # type: _coconut_matched_fields  #711 (line in Coconut source)
            if _coconut_match_temp_25 is not None:  #711 (line in Coconut source)
                _coconut_case_match_check_2 = True  #711 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #711 (line in Coconut source)
            if TYPE_CHECKING:  #711 (line in Coconut source)
                try: assert _coconut.isinstance(err, _BadStatusLine)  #711 (line in Coconut source)
                finally: pass  #711 (line in Coconut source)
            return _coconut_tail_call_of(HttpExceptionRequest)(req, InvalidStatusLine(err.args[0]))  #711 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #712 (line in Coconut source)
        if TYPE_CHECKING:  #712 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #712 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _H.BadChunk):  #712 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_2, _H.BadChunk, '_H.BadChunk', 0)  # type: _coconut_matched_fields  #712 (line in Coconut source)
            if _coconut_match_temp_26 is not None:  #712 (line in Coconut source)
                _coconut_case_match_check_2 = True  #712 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #712 (line in Coconut source)
            return _coconut_tail_call_of(HttpExceptionRequest)(req, InvalidChunkHeaders())  #712 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #713 (line in Coconut source)
        if TYPE_CHECKING:  #713 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #713 (line in Coconut source)
            try: assert not _coconut.isinstance(err, (_coconut.unhandled_data_type(_BadStatusLine, 0)[0] or _BadStatusLine, _coconut.unhandled_data_type(_H.BadChunk, 0)[0] or _H.BadChunk))  #713 (line in Coconut source)
            finally: pass  #713 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _H.BodyTooShort):  #713 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_2, _H.BodyTooShort, '_H.BodyTooShort', 0)  # type: _coconut_matched_fields  #713 (line in Coconut source)
            if _coconut_match_temp_27 is not None:  #713 (line in Coconut source)
                _coconut_case_match_check_2 = True  #713 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #713 (line in Coconut source)
            if TYPE_CHECKING:  #713 (line in Coconut source)
                try: assert _coconut.isinstance(err, _H.BodyTooShort)  #713 (line in Coconut source)
                finally: pass  #713 (line in Coconut source)
            return _coconut_tail_call_of(HttpExceptionRequest)(req, ResponseBodyTooShort(*err.args))  #713 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #714 (line in Coconut source)
        if TYPE_CHECKING:  #714 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #714 (line in Coconut source)
            try: assert not _coconut.isinstance(err, _coconut.unhandled_data_type(_H.BodyTooShort, 0)[0] or _H.BodyTooShort)  #714 (line in Coconut source)
            finally: pass  #714 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _zlib.error):  #714 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_match_fields(_coconut_case_match_to_2, _zlib.error, '_zlib.error', 0)  # type: _coconut_matched_fields  #714 (line in Coconut source)
            if _coconut_match_temp_28 is not None:  #714 (line in Coconut source)
                _coconut_case_match_check_2 = True  #714 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #714 (line in Coconut source)
            if TYPE_CHECKING:  #714 (line in Coconut source)
                try: assert _coconut.isinstance(err, _zlib.error)  #714 (line in Coconut source)
                finally: pass  #714 (line in Coconut source)
            return _coconut_tail_call_of(HttpExceptionRequest)(req, HttpZlibException(err))  #714 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #715 (line in Coconut source)
        if TYPE_CHECKING:  #715 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #715 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, ConnectionResetError):  #715 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_match_fields(_coconut_case_match_to_2, ConnectionResetError, 'ConnectionResetError', 0)  # type: _coconut_matched_fields  #715 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #715 (line in Coconut source)
                _coconut_case_match_check_2 = True  #715 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #715 (line in Coconut source)
            return _coconut_tail_call_of(HttpExceptionRequest)(req, ConnectionClosed())  #715 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #716 (line in Coconut source)
        if TYPE_CHECKING:  #716 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #716 (line in Coconut source)
            try: assert not _coconut.isinstance(err, (_coconut.unhandled_data_type(_zlib.error, 0)[0] or _zlib.error, _coconut.unhandled_data_type(ConnectionResetError, 0)[0] or ConnectionResetError))  #716 (line in Coconut source)
            finally: pass  #716 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, OSError):  #716 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_match_fields(_coconut_case_match_to_2, OSError, 'OSError', 0)  # type: _coconut_matched_fields  #716 (line in Coconut source)
            if _coconut_match_temp_30 is not None:  #716 (line in Coconut source)
                _coconut_case_match_check_2 = True  #716 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #716 (line in Coconut source)
            if TYPE_CHECKING:  #716 (line in Coconut source)
                try: assert _coconut.isinstance(err, OSError)  #716 (line in Coconut source)
                finally: pass  #716 (line in Coconut source)
            return _coconut_tail_call_of(HttpExceptionRequest)(req, InternalException(err))  #716 (line in Coconut source)
    if TYPE_CHECKING:  #717 (line in Coconut source)
        try: assert not _coconut.isinstance(err, _coconut.unhandled_data_type(OSError, 0)[0] or OSError)  #717 (line in Coconut source)
        finally: pass  #717 (line in Coconut source)
    return err  #717 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_http_exception)  #703 (line in Coconut source)


def _reraised(req: Request, err: BaseException) -> BaseException:  #720 (line in Coconut source)
    """What to raise for what went wrong, with that as its cause."""  #721 (line in Coconut source)
    exc = _as_http_exception(req, err)  #722 (line in Coconut source)
    if exc is not err:  #723 (line in Coconut source)
        exc.__cause__ = err  # NOQA (as raise ... from err would, but not for err itself)  #724 (line in Coconut source)
    return exc  #725 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reraised)  #720 (line in Coconut source)


def _send_stream(  #728 (line in Coconut source)
    connection: _H.Connection,  #729 (line in Coconut source)
    framed: _coconut.typing.Callable[[bytes], bytes],  #730 (line in Coconut source)
    popper: Popper  #731 (line in Coconut source)
    ) -> int:  #732 (line in Coconut source)
    """Send each piece of a body, returning how long it was."""  #733 (line in Coconut source)
    pieces = iter(lambda: unIO(popper), b"")  #734 (line in Coconut source)
    return sum((_send_piece(connection, framed, piece) for piece in pieces))  #735 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_stream)  #728 (line in Coconut source)


def _send_piece(connection: _H.Connection, framed: _coconut.typing.Callable[[bytes], bytes], piece: bytes) -> int:  #738 (line in Coconut source)
    return (len(piece) if (__coconut_none_coalesce_1__ := connection.send(framed(piece))) is None else __coconut_none_coalesce_1__)  #739 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_piece)  #738 (line in Coconut source)


if TYPE_CHECKING:  #742 (line in Coconut source)
    _Sending = _coconut.TypeAliasType("_Sending", '(_coconut.typing.Tuple[_coconut.typing.Sequence[Header], _coconut.typing.Callable[[_H.Connection], None]])')  # type: _coconut.typing.TypeAlias  #742 (line in Coconut source)
else:  #742 (line in Coconut source)
    _Sending = _coconut_type_alias('_Sending', '(_coconut.typing.Tuple[_coconut.typing.Sequence[Header], _coconut.typing.Callable[[_H.Connection], None]])', _coconut.globals())  #742 (line in Coconut source)



def _send_exactly(  #745 (line in Coconut source)
    req: Request,  #746 (line in Coconut source)
    size: int,  #747 (line in Coconut source)
    connection: _H.Connection,  #748 (line in Coconut source)
    popper: Popper  #749 (line in Coconut source)
    ) -> Unit:  #750 (line in Coconut source)
    actual = _send_stream(connection, ident, popper)  #751 (line in Coconut source)
    if actual != size:  #752 (line in Coconut source)
        raise HttpExceptionRequest(req, WrongRequestBodyStreamSize(size, actual))  #753 (line in Coconut source)
    return ()  #754 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_exactly)  #745 (line in Coconut source)


def _send_chunked(connection: _H.Connection, popper: Popper) -> Unit:  #757 (line in Coconut source)
    _send_stream(connection, _H.as_chunk, popper)  #758 (line in Coconut source)
    connection.send(_H.LAST_CHUNK)  #759 (line in Coconut source)
    return ()  #760 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_chunked)  #757 (line in Coconut source)


if TYPE_CHECKING:  #763 (line in Coconut source)
    @_coconut_tco  #763 (line in Coconut source)
    def _sending(req: Request, body: RequestBody) -> _Sending:  #763 (line in Coconut source)
        """The headers that say how long the body is, and how to send it after them."""  #763 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #763 (line in Coconut source)
            if _coconut.isinstance(body, _coconut.unhandled_data_type(RequestBodyLBS, 1)[0] or RequestBodyLBS) or _coconut.isinstance(body, _coconut.unhandled_data_type(RequestBodyBS, 1)[0] or RequestBodyBS) or _coconut.isinstance(body, _coconut.unhandled_data_type(RequestBodyBuilder, 2)[0] or RequestBodyBuilder) or _coconut.isinstance(body, _coconut.unhandled_data_type(RequestBodyStream, 2)[0] or RequestBodyStream) or _coconut.isinstance(body, _coconut.unhandled_data_type(RequestBodyStreamChunked, 1)[0] or RequestBodyStreamChunked) or _coconut.isinstance(body, _coconut.unhandled_data_type(RequestBodyIO, 1)[0] or RequestBodyIO):  #763 (line in Coconut source)
                pass  #763 (line in Coconut source)
            else:  #763 (line in Coconut source)
                _coconut.match_must_be_total(body)  #763 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, RequestBodyLBS, 'RequestBodyLBS', 1)  # type: _coconut_matched_fields  #766 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, RequestBodyBS, 'RequestBodyBS', 1)  # type: _coconut_matched_fields  #766 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, RequestBodyBuilder, 'RequestBodyBuilder', 2)  # type: _coconut_matched_fields  #772 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, RequestBodyStream, 'RequestBodyStream', 2)  # type: _coconut_matched_fields  #775 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, RequestBodyStreamChunked, 'RequestBodyStreamChunked', 1)  # type: _coconut_matched_fields  #783 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, RequestBodyIO, 'RequestBodyIO', 1)  # type: _coconut_matched_fields  #789 (line in Coconut source)
        if (_coconut.isinstance(body, RequestBodyLBS) or _coconut.isinstance(body, RequestBodyBS)):  #766 (line in Coconut source)
            contents = _coconut_sentinel  #766 (line in Coconut source)
            return ([(hContentLength, b"%d" % len(contents)),] if contents or req.method not in (  #767 (line in Coconut source)
                    b"GET", b"HEAD"  #768 (line in Coconut source)
                ) else [],  #769 (line in Coconut source)
                lambda connection: connection.send(contents))  #770 (line in Coconut source)
        if _coconut.isinstance(body, RequestBodyBuilder):  #772 (line in Coconut source)
            builder = _coconut.fields_of(RequestBodyBuilder)(body)[1]  #772 (line in Coconut source)
            return _sending(  #772 (line in Coconut source)
                req, RequestBodyBS(toLazyByteString(builder)))  #773 (line in Coconut source)
        if _coconut.isinstance(body, RequestBodyStream):  #775 (line in Coconut source)
            size = _coconut.fields_of(RequestBodyStream)(body)[0]  #775 (line in Coconut source)
            _coconut_case_gives_popper_0 = _coconut.fields_of(RequestBodyStream)(body)[1]  #775 (line in Coconut source)
            return ([(hContentLength, b"%d" % size),],  #776 (line in Coconut source)
                lambda connection: (None if (__coconut_none_coalesce_2__ := unIO(  #777 (line in Coconut source)
                        _coconut_case_gives_popper_0(lambda popper: IO(lambda: _send_exactly(req, size, connection, popper))))) is None else __coconut_none_coalesce_2__))  #779 (line in Coconut source)
        if _coconut.isinstance(body, RequestBodyStreamChunked):  #783 (line in Coconut source)
            _coconut_case_gives_popper_1 = _coconut.fields_of(RequestBodyStreamChunked)(body)[0]  #783 (line in Coconut source)
            return ([(hTransferEncoding, b"chunked"),],  #784 (line in Coconut source)
                lambda connection: (None if (__coconut_none_coalesce_3__ := unIO(  #785 (line in Coconut source)
                    _coconut_case_gives_popper_1(lambda popper: IO(lambda: _send_chunked(connection, popper))))) is None else __coconut_none_coalesce_3__))  #786 (line in Coconut source)
        if _coconut.isinstance(body, RequestBodyIO):  #789 (line in Coconut source)
            get_body = _coconut.fields_of(RequestBodyIO)(body)[0]  #789 (line in Coconut source)
            return _sending(req, unIO(get_body))  #789 (line in Coconut source)


        raise _coconut.NotImplementedError  #763 (line in Coconut source)
else:  #763 (line in Coconut source)
    @_coconut_tco  #763 (line in Coconut source)
    @_coconut_match_params('2 req, body', {"req": 'Request', "body": 'RequestBody', "return": '_Sending'})  #763 (line in Coconut source)
    def _sending(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #763 (line in Coconut source)
        """The headers that say how long the body is, and how to send it after them."""  #763 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #763 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #763 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #763 (line in Coconut source)
        if not _coconut_match_check_2:  #766 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("req" not in _coconut_match_kwargs):  #766 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_args[0]  #766 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1]  #766 (line in Coconut source)
                if not _coconut_match_kwargs:  #766 (line in Coconut source)
                    _coconut_match_check_2 = True  #766 (line in Coconut source)
            if _coconut_match_check_2:  #766 (line in Coconut source)
                _coconut_match_check_2 = False  #766 (line in Coconut source)
                if not _coconut_match_check_2:  #766 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_31, RequestBodyLBS):  #766 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, RequestBodyLBS, 'RequestBodyLBS', 1)  # type: _coconut_matched_fields  #766 (line in Coconut source)
                        if _coconut_match_temp_32 is not None:  #766 (line in Coconut source)
                            _coconut_match_set_name_contents = _coconut_match_temp_32[0]  #766 (line in Coconut source)
                            _coconut_match_check_2 = True  #766 (line in Coconut source)
                    if _coconut_match_check_2:  #766 (line in Coconut source)
                        contents = _coconut_match_set_name_contents  #766 (line in Coconut source)

                if not _coconut_match_check_2:  #766 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_31  #766 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_33, RequestBodyBS):  #766 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, RequestBodyBS, 'RequestBodyBS', 1)  # type: _coconut_matched_fields  #766 (line in Coconut source)
                        if _coconut_match_temp_34 is not None:  #766 (line in Coconut source)
                            _coconut_match_set_name_contents = _coconut_match_temp_34[0]  #766 (line in Coconut source)
                            _coconut_match_check_2 = True  #766 (line in Coconut source)
                    if _coconut_match_check_2:  #766 (line in Coconut source)
                        contents = _coconut_match_set_name_contents  #766 (line in Coconut source)

            if _coconut_match_check_2:  #766 (line in Coconut source)
                req = _coconut_match_set_name_req  #766 (line in Coconut source)

                return ([(hContentLength, b"%d" % len(contents)),] if contents or req.method not in (  #767 (line in Coconut source)
                        b"GET", b"HEAD"  #768 (line in Coconut source)
                    ) else [],  #769 (line in Coconut source)
                    lambda connection: connection.send(contents))  #770 (line in Coconut source)

        if not _coconut_match_check_2:  #772 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("req" not in _coconut_match_kwargs):  #772 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_args[0]  #772 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1]  #772 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, RequestBodyBuilder):  #772 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, RequestBodyBuilder, 'RequestBodyBuilder', 2)  # type: _coconut_matched_fields  #772 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #772 (line in Coconut source)
                        _coconut_match_set_name_builder = _coconut_match_temp_36[1]  #772 (line in Coconut source)
                        if not _coconut_match_kwargs:  #772 (line in Coconut source)
                            _coconut_match_check_2 = True  #772 (line in Coconut source)
            if _coconut_match_check_2:  #772 (line in Coconut source)
                req = _coconut_match_set_name_req  #772 (line in Coconut source)
                builder = _coconut_match_set_name_builder  #772 (line in Coconut source)

                return _coconut_tail_call_of(_sending)(  #772 (line in Coconut source)
                    req, RequestBodyBS(toLazyByteString(builder)))  #773 (line in Coconut source)

        if not _coconut_match_check_2:  #775 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("req" not in _coconut_match_kwargs):  #775 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_args[0]  #775 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1]  #775 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, RequestBodyStream):  #775 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, RequestBodyStream, 'RequestBodyStream', 2)  # type: _coconut_matched_fields  #775 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #775 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_38[0]  #775 (line in Coconut source)
                        _coconut_match_set_name_gives_popper = _coconut_match_temp_38[1]  #775 (line in Coconut source)
                        if not _coconut_match_kwargs:  #775 (line in Coconut source)
                            _coconut_match_check_2 = True  #775 (line in Coconut source)
            if _coconut_match_check_2:  #775 (line in Coconut source)
                req = _coconut_match_set_name_req  #775 (line in Coconut source)
                size = _coconut_match_set_name_size  #775 (line in Coconut source)
                gives_popper = _coconut_match_set_name_gives_popper  #775 (line in Coconut source)

                return ([(hContentLength, b"%d" % size),],  #776 (line in Coconut source)
                    lambda connection: (None if (__coconut_none_coalesce_2__ := unIO(  #777 (line in Coconut source)
                        gives_popper(  #778 (line in Coconut source)
                            lambda popper: IO(lambda: _send_exactly(req, size, connection, popper))))) is None else __coconut_none_coalesce_2__))  #779 (line in Coconut source)

        if not _coconut_match_check_2:  #783 (line in Coconut source)
            if _coconut_match_args_len == 2:  #783 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1]  #783 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, RequestBodyStreamChunked):  #783 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, RequestBodyStreamChunked, 'RequestBodyStreamChunked', 1)  # type: _coconut_matched_fields  #783 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #783 (line in Coconut source)
                        _coconut_match_set_name_gives_popper = _coconut_match_temp_40[0]  #783 (line in Coconut source)
                        if not _coconut_match_kwargs:  #783 (line in Coconut source)
                            _coconut_match_check_2 = True  #783 (line in Coconut source)
            if _coconut_match_check_2:  #783 (line in Coconut source)
                gives_popper = _coconut_match_set_name_gives_popper  #783 (line in Coconut source)

                return ([(hTransferEncoding, b"chunked"),],  #784 (line in Coconut source)
                    lambda connection: (None if (__coconut_none_coalesce_3__ := unIO(  #785 (line in Coconut source)
                        gives_popper(lambda popper: IO(lambda: _send_chunked(connection, popper))))) is None else __coconut_none_coalesce_3__))  #786 (line in Coconut source)

        if not _coconut_match_check_2:  #789 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("req" not in _coconut_match_kwargs):  #789 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_args[0]  #789 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1]  #789 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, RequestBodyIO):  #789 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, RequestBodyIO, 'RequestBodyIO', 1)  # type: _coconut_matched_fields  #789 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #789 (line in Coconut source)
                        _coconut_match_set_name_get_body = _coconut_match_temp_42[0]  #789 (line in Coconut source)
                        if not _coconut_match_kwargs:  #789 (line in Coconut source)
                            _coconut_match_check_2 = True  #789 (line in Coconut source)
            if _coconut_match_check_2:  #789 (line in Coconut source)
                req = _coconut_match_set_name_req  #789 (line in Coconut source)
                get_body = _coconut_match_set_name_get_body  #789 (line in Coconut source)

                return _coconut_tail_call_of(_sending)(req, unIO(get_body))  #789 (line in Coconut source)



        if _coconut_match_check_2 is False:  #763 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _sending', _coconut_match_args, _coconut_match_kwargs)  #763 (line in Coconut source)




_FRAMING = frozenset({hContentLength, hTransferEncoding})  #792 (line in Coconut source)


def _render_head(req: Request, framing: _coconut.typing.Sequence[Header]) -> bytes:  #795 (line in Coconut source)
    headers = [  #796 (line in Coconut source)
        header  #797 (line in Coconut source)
        for header in map(_to_header, req.requestHeaders)  #798 (line in Coconut source)
        if header[0] not in _FRAMING]  #799 (line in Coconut source)
    names = frozenset((name for name, _value in headers))  #801 (line in Coconut source)
    host = req.host if req.port == _PORTS[req.secure] else _host_and_port(req)  #802 (line in Coconut source)
# (an empty Accept-Encoding means not to send one)
    kept = [  #804 (line in Coconut source)
        (name, value)  #805 (line in Coconut source)
        for name, value in headers  #806 (line in Coconut source)
        if not (name == hAcceptEncoding and not value)]  #807 (line in Coconut source)
# (a proxy that's only a tunnel was told already, and nobody else should know the password for it)
    ours = (  #810 (line in Coconut source)
        kept  #811 (line in Coconut source)
        if not req.secure  #812 (line in Coconut source)
        else [header for header in kept if header[0] != hProxyAuthorization])  #813 (line in Coconut source)
    query = (  #815 (line in Coconut source)
        b"?" + req.queryString  #816 (line in Coconut source)
        if req.queryString and not req.queryString.startswith(b"?")  #817 (line in Coconut source)
        else req.queryString)  #818 (line in Coconut source)
    location = (req.path if req.path.startswith(b"/") else b"/" + req.path) + query  #820 (line in Coconut source)
    target = (  #821 (line in Coconut source)
        location if req.secure or req.proxy == nothing else b"http://" + host + location)  #822 (line in Coconut source)
    line = b"%b %b HTTP/%d.%d" % (_to_bytes(req.method), target, *req.requestVersion)  #824 (line in Coconut source)
    if _is_bad_line(line):  #825 (line in Coconut source)
        raise HttpExceptionRequest(req, InvalidRequestHeader(line))  #826 (line in Coconut source)
    try:  #827 (line in Coconut source)
        return line + b"\r\n" + _H.render_headers([  #828 (line in Coconut source)
            *([] if hHost in names else [(hHost, host),]),  #829 (line in Coconut source)
            *([] if hAcceptEncoding in names else [(hAcceptEncoding, b"gzip"),]),  #830 (line in Coconut source)
            *ours,  #831 (line in Coconut source)
            *framing])  #832 (line in Coconut source)
    except _H.BadHeader as err:  #834 (line in Coconut source)
        raise HttpExceptionRequest(req, InvalidRequestHeader(err.args[0])) from None  #835 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_head)  #795 (line in Coconut source)


def _is_bad_line(line: bytes) -> bool:  #838 (line in Coconut source)
    """Whether a request's first line has something in it, such as a space or a line break, that would end part of it early."""  #839 (line in Coconut source)
    return line.count(b" ") != 2 or any((c < 0x20 or c == 0x7f for c in line))  #840 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_bad_line)  #838 (line in Coconut source)


def _exchange(  #843 (line in Coconut source)
    connection: _H.Connection,  #844 (line in Coconut source)
    req: Request,  #845 (line in Coconut source)
    seconds: _coconut.typing.Optional[float]) -> (  #846 (line in Coconut source)
    _coconut.typing.Tuple[_Head, _coconut.typing.Sequence[Header]]):  #847 (line in Coconut source)
    """Send the request, and read the start of the response."""  #848 (line in Coconut source)
    framing, send_body = _sending(req, req.requestBody)  #849 (line in Coconut source)
    connection.send(_render_head(req, framing))  #850 (line in Coconut source)
    try:  #851 (line in Coconut source)
        send_body(connection)  #852 (line in Coconut source)
    except (BrokenPipeError, ConnectionResetError):  #853 (line in Coconut source)
# (it might have answered without waiting for all of the body)
        pass  #855 (line in Coconut source)
    connection.set_timeout(seconds)  #856 (line in Coconut source)
    result = _final_head(connection, [])  #857 (line in Coconut source)
    connection.set_timeout(None)  #858 (line in Coconut source)
    return result  #859 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exchange)  #843 (line in Coconut source)


def _is_retryable(err: BaseException) -> bool:  #862 (line in Coconut source)
    """Whether an old connection might just have been closed before the request got there."""  #863 (line in Coconut source)
    return (isinstance)(err, (  #864 (line in Coconut source)
        _H.ClosedEarly, _H.IncompleteHead, ConnectionResetError, BrokenPipeError))  #865 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_retryable)  #862 (line in Coconut source)


@_coconut_tco  #869 (line in Coconut source)
def _send(manager: Manager, req: Request) -> Response[BodyReader]:  #869 (line in Coconut source)
    """Send one request, without following redirects."""  #870 (line in Coconut source)
    while True:  #869 (line in Coconut source)
        key = (req.secure, req.host.lower(), req.port, req.proxy)  #871 (line in Coconut source)
        seconds = _seconds(req.responseTimeout, manager.settings.managerResponseTimeout)  #872 (line in Coconut source)
        idle = manager.take(key)  #873 (line in Coconut source)
        try:  #874 (line in Coconut source)
            connection = idle if idle is not None else _connect(manager, req, seconds)  #875 (line in Coconut source)
            try:  #876 (line in Coconut source)
                head, hints = _exchange(connection, req, seconds)  #877 (line in Coconut source)
            except BaseException:  #878 (line in Coconut source)
                connection.close()  #879 (line in Coconut source)
                raise  #880 (line in Coconut source)
        except BaseException as err:  #881 (line in Coconut source)
            if idle is not None and _is_retryable(err):  #882 (line in Coconut source)
                try:  #883 (line in Coconut source)
                    _coconut_tre_check_0 = _send is _coconut_recursive_func_2  #883 (line in Coconut source)
                except _coconut.NameError:  #883 (line in Coconut source)
                    _coconut_tre_check_0 = False  #883 (line in Coconut source)
                if _coconut_tre_check_0:  #883 (line in Coconut source)
                    continue  #883 (line in Coconut source)
                else:  #883 (line in Coconut source)
                    return _coconut_tail_call_of(_send)(manager, req)  #883 (line in Coconut source)

            raise _reraised(req, err)  #884 (line in Coconut source)
        return _coconut_tail_call_of(_receive)(manager, key, connection, req, head, hints)  #885 (line in Coconut source)
        return None  #869 (line in Coconut source)


_coconut_recursive_func_2 = _send  #869 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send)  #869 (line in Coconut source)


def _has_no_body(req: Request, status: Status, headers: _coconut.typing.Sequence[Header]) -> bool:  #888 (line in Coconut source)
    return (req.method == b"HEAD" or status.statusCode in (204, 304)  #889 (line in Coconut source)
        or (not _H.is_chunked(headers) and _H.content_length(headers) == 0))  #890 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has_no_body)  #888 (line in Coconut source)


@_coconut_tco  #894 (line in Coconut source)
def _receive(  #894 (line in Coconut source)
    manager: Manager,  #895 (line in Coconut source)
    key: _Key,  #896 (line in Coconut source)
    connection: _H.Connection,  #897 (line in Coconut source)
    req: Request,  #898 (line in Coconut source)
    head: _Head,  #899 (line in Coconut source)
    hints: _coconut.typing.Sequence[Header]  #900 (line in Coconut source)
    ) -> Response[BodyReader]:  #901 (line in Coconut source)
    version, status, headers = head  #902 (line in Coconut source)
    try:  #903 (line in Coconut source)
        size = _H.content_length(headers)  #904 (line in Coconut source)
    except _H.HttpError as err:  #905 (line in Coconut source)
        connection.close()  #906 (line in Coconut source)
        raise _reraised(req, err)  #907 (line in Coconut source)
    chunked = _H.is_chunked(headers)  #908 (line in Coconut source)
    has_end = chunked or size is not None or _has_no_body(req, status, headers)  #909 (line in Coconut source)
    can_reuse = (  #910 (line in Coconut source)
        has_end  #911 (line in Coconut source)
        and version > http10  #912 (line in Coconut source)
        and b"close" not in _H.header_tokens(b"connection", headers))  #913 (line in Coconut source)
    pieces: _coconut.typing.Iterable[bytes] = (  #915 (line in Coconut source)
        () if _has_no_body(req, status, headers)  #916 (line in Coconut source)
        else _H.in_chunks(connection) if chunked  #917 (line in Coconut source)
        else _H.until_closed(connection) if size is None  #918 (line in Coconut source)
        else _H.with_length(connection, size))  #919 (line in Coconut source)
    content_type = maybe(b"", ident, lookup(hContentType, headers))  #921 (line in Coconut source)
    gunzip = (  #922 (line in Coconut source)
        not req.rawBody  #923 (line in Coconut source)
        and req.decompress(content_type)  #924 (line in Coconut source)
        and lookup(hContentEncoding, headers) == Just(b"gzip"))  #925 (line in Coconut source)
# (once, either when everything's been read, and it can be used again, or when it's closed before that)
    release = iter((  #928 (line in Coconut source)
            lambda reuse: manager.put(  #930 (line in Coconut source)
                key, connection  #931 (line in Coconut source)
            ) if reuse and can_reuse else connection.close(),))  #932 (line in Coconut source)
    done: _coconut.typing.Callable[[bool], None] = lambda reuse: next(release, const(None))(reuse)  #935 (line in Coconut source)
    reader = _body_reader(req, iter(_gunzip(pieces) if gunzip else pieces), done)  #936 (line in Coconut source)
    return _coconut_tail_call_of(Response)(  #937 (line in Coconut source)
        status,  #938 (line in Coconut source)
        version,  #939 (line in Coconut source)
        headers,  #940 (line in Coconut source)
        reader,  #941 (line in Coconut source)
        _NO_COOKIES,  #942 (line in Coconut source)
        req._replace(requestBody=RequestBodyBS(b"")),  #943 (line in Coconut source)
        hints,  #944 (line in Coconut source)
        ResponseClose(IO(lambda: (() if (__coconut_none_coalesce_4__ := done(False)) is None else __coconut_none_coalesce_4__))))  #945 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_receive)  #894 (line in Coconut source)


_NO_COOKIES: CookieJar = CookieJar()  #949 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #949 (line in Coconut source)


def _gunzip(pieces: _coconut.typing.Iterable[bytes]) -> _coconut.typing.Iterable[bytes]:  #952 (line in Coconut source)
    """The pieces, decompressed, as they arrive."""  #953 (line in Coconut source)
    _coconut_where_decompressor_0 = _zlib.decompressobj(31)  #961 (line in Coconut source)


    return (  #954 (line in Coconut source)
        (filter)(bool, (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in  #959 (line in Coconut source)
            (lambda: (_coconut_where_decompressor_0.decompress(piece) for piece in pieces),  #956 (line in Coconut source)
            lambda: (_coconut_where_decompressor_0.flush() for _ in range(1))))))))  #957 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gunzip)  #952 (line in Coconut source)


@_coconut_tco  #964 (line in Coconut source)
def _body_reader(  #964 (line in Coconut source)
    req: Request,  #965 (line in Coconut source)
    pieces: T.Iterator[bytes],  #966 (line in Coconut source)
    done: _coconut.typing.Callable[[bool], None]  #967 (line in Coconut source)
    ) -> BodyReader:  #968 (line in Coconut source)
    def read() -> bytes:  #969 (line in Coconut source)
        try:  #970 (line in Coconut source)
            piece = next(pieces, b"")  #971 (line in Coconut source)
        except BaseException as err:  #972 (line in Coconut source)
            done(False)  #973 (line in Coconut source)
            raise _reraised(req, err)  #974 (line in Coconut source)
        if not piece:  #975 (line in Coconut source)
            done(True)  #976 (line in Coconut source)
        return piece  #977 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(read, None, lambda: {"bytes": lambda: bytes})  #969 (line in Coconut source)


    return _coconut_tail_call_of(IO)(read)  #979 (line in Coconut source)


# Redirects:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_body_reader)  #964 (line in Coconut source)


@_coconut_tco  #985 (line in Coconut source)
def _redirected(  #985 (line in Coconut source)
    original: Request,  #986 (line in Coconut source)
    req: Request,  #987 (line in Coconut source)
    res: Response[T.Any]  #988 (line in Coconut source)
    ) -> Maybe[Request]:  #989 (line in Coconut source)
    """The request that a response says to make next, if it's a redirect."""  #990 (line in Coconut source)
    code = res.responseStatus.statusCode  #991 (line in Coconut source)
    _coconut_case_match_to_3 = lookup(hLocation, res.responseHeaders)  #992 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #993 (line in Coconut source)
    if TYPE_CHECKING:  #993 (line in Coconut source)
        _coconut_match_set_name_location = _coconut_sentinel  #993 (line in Coconut source)
        location = _coconut_sentinel  #993 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Just):  #993 (line in Coconut source)
        _coconut_match_temp_43 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #993 (line in Coconut source)
        if _coconut_match_temp_43 is not None:  #993 (line in Coconut source)
            _coconut_match_set_name_location = _coconut_match_temp_43[0]  #993 (line in Coconut source)
            _coconut_case_match_check_3 = True  #993 (line in Coconut source)
    if _coconut_case_match_check_3:  #993 (line in Coconut source)
        location = _coconut_match_set_name_location  #993 (line in Coconut source)
    if _coconut_case_match_check_3 and not (300 <= code < 400):  #993 (line in Coconut source)
        _coconut_case_match_check_3 = False  #993 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #993 (line in Coconut source)
        if TYPE_CHECKING:  #993 (line in Coconut source)
            assert 300 <= code < 400  #993 (line in Coconut source)
        return _coconut_tail_call_of((bind))((bind)(  #995 (line in Coconut source)
            parseURIReference(  #993 (line in Coconut source)
            escapeURIString(isAllowedInURI, location.decode("latin-1"))),  #994 (line in Coconut source)
            (lambda ref: either(const(nothing), Just, _set_uri(req, relativeTo(ref, getUri(req)))))), (lambda next_req: (  #995 (line in Coconut source)
            Just(_for_redirect(original, req, next_req, code, res.responseCookieJar)))))  #996 (line in Coconut source)
    return nothing  #998 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_redirected)  #985 (line in Coconut source)


@_coconut_tco  #1001 (line in Coconut source)
def _for_redirect(  #1001 (line in Coconut source)
    original: Request,  #1002 (line in Coconut source)
    req: Request,  #1003 (line in Coconut source)
    next_req: Request,  #1004 (line in Coconut source)
    code: int,  #1005 (line in Coconut source)
    jar: CookieJar  #1006 (line in Coconut source)
    ) -> Request:  #1007 (line in Coconut source)
# (302 is only supposed to keep the method, but every client does this, since every server expects it)
    _coconut_where_strips_0 = req.shouldStripHeaderOnRedirect  #1016 (line in Coconut source)
    _coconut_where_stripped_0 = [  #1017 (line in Coconut source)
        header for header in next_req.requestHeaders if not _coconut_where_strips_0(header[0])]  #1018 (line in Coconut source)
# (going back to the first host, it gets back what the others weren't sent)
    _coconut_where_restored_0 = nubBy(  #1021 (line in Coconut source)
        lambda x, y: x[0] == y[0], [  #1022 (line in Coconut source)
            *next_req.requestHeaders,  #1024 (line in Coconut source)
            *(header for header in original.requestHeaders if _coconut_where_strips_0(header[0]))])  #1025 (line in Coconut source)
    _coconut_where_keeps_0 = (  #1028 (line in Coconut source)
        req.shouldStripHeaderOnRedirectIfOnDifferentHostOnly  #1029 (line in Coconut source)
        and next_req.host == original.host)  #1030 (line in Coconut source)
    _coconut_where_with_jar_0 = next_req._replace(  #1032 (line in Coconut source)
        requestHeaders=_coconut_where_restored_0 if _coconut_where_keeps_0 else _coconut_where_stripped_0,  #1033 (line in Coconut source)
        cookieJar=fmap(const(jar), req.cookieJar))  #1034 (line in Coconut source)


    if code in (302, 303):  #1015 (line in Coconut source)
        return _coconut_tail_call_of(_coconut_where_with_jar_0._replace)(  #1009 (line in Coconut source)
            method=b"GET",  #1010 (line in Coconut source)
            requestBody=RequestBodyBS(b""),  #1011 (line in Coconut source)
            requestHeaders=[  #1012 (line in Coconut source)
                header for header in _coconut_where_with_jar_0.requestHeaders if header[0] != hContentType])  #1013 (line in Coconut source)
    return _coconut_where_with_jar_0  #1015 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_for_redirect)  #1001 (line in Coconut source)


def _with_cookies(manager: Manager, req: Request) -> (_coconut.typing.Tuple[Request, Response[BodyReader]]):  #1038 (line in Coconut source)
    """Send one request with the cookies that are for it, returning it and the response, with the ones that it set."""  #1039 (line in Coconut source)
    settings = manager.settings  #1040 (line in Coconut source)
    proxied = (  #1041 (line in Coconut source)
        settings.managerProxySecure if req.secure else settings.managerProxyInsecure  #1042 (line in Coconut source)
        )(req)  #1043 (line in Coconut source)
    now = unIO(getCurrentTime)  #1044 (line in Coconut source)
    _coconut_case_match_to_4 = proxied.cookieJar  #1045 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #1046 (line in Coconut source)
    if TYPE_CHECKING:  #1046 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #1046 (line in Coconut source)
        _coconut_match_set_name_jar = _coconut_sentinel  #1046 (line in Coconut source)
        jar = _coconut_sentinel  #1046 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Just):  #1046 (line in Coconut source)
        _coconut_match_temp_44 = _coconut_match_fields(_coconut_case_match_to_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #1046 (line in Coconut source)
        if _coconut_match_temp_44 is not None:  #1046 (line in Coconut source)
            _coconut_match_set_name_jar = _coconut_match_temp_44[0]  #1046 (line in Coconut source)
            _coconut_case_match_check_4 = True  #1046 (line in Coconut source)
    if _coconut_case_match_check_4:  #1046 (line in Coconut source)
        jar = _coconut_match_set_name_jar  #1046 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #1046 (line in Coconut source)
        with_cookies, used = insertCookiesIntoRequest(  #1047 (line in Coconut source)
            proxied, evictExpiredCookies(jar, now), now)  #1048 (line in Coconut source)
        new_jar, res = updateCookieJar(  #1050 (line in Coconut source)
            _send(manager, with_cookies), with_cookies, unIO(getCurrentTime), used)  #1051 (line in Coconut source)
        return (with_cookies, res._replace(responseCookieJar=new_jar))  #1053 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #1054 (line in Coconut source)
        if TYPE_CHECKING:  #1054 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #1054 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Nothing):  #1054 (line in Coconut source)
            _coconut_match_temp_45 = _coconut_match_fields(_coconut_case_match_to_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1054 (line in Coconut source)
            if _coconut_match_temp_45 is not None:  #1054 (line in Coconut source)
                _coconut_case_match_check_4 = True  #1054 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #1054 (line in Coconut source)
            return (proxied, _send(manager, proxied))  #1055 (line in Coconut source)


    if _coconut_case_match_check_4 is False:  #1045 (line in Coconut source)
        if TYPE_CHECKING:  #1045 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #1045 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1045 (line in Coconut source)
                _coconut.match_already_handled()  #1045 (line in Coconut source)
            else:  #1045 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_4)  #1045 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #1045 (line in Coconut source)
            try: assert not _coconut.isinstance(proxied.cookieJar, (_coconut.unhandled_data_type(Just, 1)[0] or Just, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing))  #1045 (line in Coconut source)
            finally: pass  #1045 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_cookies)  #1038 (line in Coconut source)


@_coconut_tco  #1058 (line in Coconut source)
def _follow(  #1058 (line in Coconut source)
    manager: Manager,  #1059 (line in Coconut source)
    original: Request,  #1060 (line in Coconut source)
    req: Request,  #1061 (line in Coconut source)
    left: int,  #1062 (line in Coconut source)
    history: _coconut.typing.Sequence[(_coconut.typing.Tuple[Request, Response[bytes]])]) -> (  #1063 (line in Coconut source)
    _coconut.typing.Tuple[Request, Response[BodyReader], _coconut.typing.Sequence[(_coconut.typing.Tuple[Request, Response[bytes]])]]):  #1064 (line in Coconut source)
    """Send a request, and follow where the response says to go next, up to so many times."""  #1065 (line in Coconut source)
    while True:  #1058 (line in Coconut source)
        modified = unIO(manager.settings.managerModifyRequest(req))  #1066 (line in Coconut source)
        _sent, raw = _with_cookies(manager, modified)  #1067 (line in Coconut source)
        res = unIO(manager.settings.managerModifyResponse(raw))  #1068 (line in Coconut source)
        _coconut_case_match_to_5 = _redirected(original, modified, res) if original.redirectCount > 0 else nothing  #1069 (line in Coconut source)
        _coconut_case_match_check_5 = False  # type: _coconut.bool  #1070 (line in Coconut source)
        if TYPE_CHECKING:  #1070 (line in Coconut source)
            _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #1070 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Nothing):  #1070 (line in Coconut source)
            _coconut_match_temp_46 = _coconut_match_fields(_coconut_case_match_to_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1070 (line in Coconut source)
            if _coconut_match_temp_46 is not None:  #1070 (line in Coconut source)
                _coconut_case_match_check_5 = True  #1070 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #1070 (line in Coconut source)
            return (modified, res, history)  #1071 (line in Coconut source)
        if _coconut_case_match_check_5 is False:  #1072 (line in Coconut source)
            if TYPE_CHECKING:  #1072 (line in Coconut source)
                _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1072 (line in Coconut source)
                _coconut_match_set_name_next_req = _coconut_sentinel  #1072 (line in Coconut source)
                next_req = _coconut_sentinel  #1072 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, Just):  #1072 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #1072 (line in Coconut source)
                if _coconut_match_temp_47 is not None:  #1072 (line in Coconut source)
                    _coconut_match_set_name_next_req = _coconut_match_temp_47[0]  #1072 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #1072 (line in Coconut source)
            if _coconut_case_match_check_5:  #1072 (line in Coconut source)
                next_req = _coconut_match_set_name_next_req  #1072 (line in Coconut source)
            if _coconut_case_match_check_5 is True:  #1072 (line in Coconut source)
                start = unIO(brReadSome(res.responseBody, 1024))  #1073 (line in Coconut source)
                unIO(responseClose(res))  #1074 (line in Coconut source)
                passed = [*history, (modified, fmap(const(start), res))]  #1075 (line in Coconut source)
                if not left:  #1076 (line in Coconut source)
                    raise HttpExceptionRequest(  #1077 (line in Coconut source)
                        original, TooManyRedirects([old for _req, old in reversed(passed)]))  #1078 (line in Coconut source)
                try:  #1080 (line in Coconut source)
                    _coconut_tre_check_0 = _follow is _coconut_recursive_func_3  #1080 (line in Coconut source)
                except _coconut.NameError:  #1080 (line in Coconut source)
                    _coconut_tre_check_0 = False  #1080 (line in Coconut source)
                if _coconut_tre_check_0:  #1080 (line in Coconut source)
                    (manager, original, req, left, history,) = (manager, original, next_req, left - 1, passed,)  #1080 (line in Coconut source)
                    continue  #1080 (line in Coconut source)
                else:  #1080 (line in Coconut source)
                    return _coconut_tail_call_of(_follow)(manager, original, next_req, left - 1, passed)  #1080 (line in Coconut source)



        if _coconut_case_match_check_5 is False:  #1069 (line in Coconut source)
            if TYPE_CHECKING:  #1069 (line in Coconut source)
                _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1069 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #1069 (line in Coconut source)
                    _coconut.match_already_handled()  #1069 (line in Coconut source)
                else:  #1069 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_5)  #1069 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_5)  #1069 (line in Coconut source)
        return None  #1058 (line in Coconut source)
_coconut_recursive_func_3 = _follow  #1058 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_follow)  #1058 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #1083 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #1094 (line in Coconut source)
if TYPE_CHECKING:  #1083 (line in Coconut source)
    class _coconut_data_fields_HistoriedResponse(_coconut.typing.Tuple['_coconut.typing.Sequence[(_coconut.typing.Tuple[Request, Response[bytes]])]', 'Request', 'Response[_coconut_typevar_B_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_B_0]):  #1083 (line in Coconut source)
        __match_args__ = ('hrRedirects', 'hrFinalRequest', 'hrFinalResponse')  #1083 (line in Coconut source)
        def __new__(cls,  #1083 (line in Coconut source)
            hrRedirects: '_coconut.typing.Sequence[(_coconut.typing.Tuple[Request, Response[bytes]])]',  #1084 (line in Coconut source)
            hrFinalRequest: 'Request',  #1085 (line in Coconut source)
            hrFinalResponse: 'Response[_coconut_typevar_B_0]'):  #1086 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1083 (line in Coconut source)
        @_coconut.property  #1083 (line in Coconut source)
        def hrRedirects(self) -> '_coconut.typing.Sequence[(_coconut.typing.Tuple[Request, Response[bytes]])]':  #1083 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1083 (line in Coconut source)
        @_coconut.property  #1083 (line in Coconut source)
        def hrFinalRequest(self) -> 'Request':  #1083 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1083 (line in Coconut source)
        @_coconut.property  #1083 (line in Coconut source)
        def hrFinalResponse(self) -> 'Response[_coconut_typevar_B_0]':  #1083 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1083 (line in Coconut source)
else:  #1083 (line in Coconut source)
    class _coconut_data_fields_HistoriedResponse(_coconut.typing.NamedTuple("HistoriedResponse", [("hrRedirects", '_coconut.typing.Sequence[(_coconut.typing.Tuple[Request, Response[bytes]])]'), ("hrFinalRequest", 'Request'), ("hrFinalResponse", 'Response[_coconut_typevar_B_0]')]), _coconut.typing.Generic[_coconut_typevar_B_0]):  #1083 (line in Coconut source)
        __slots__ = ()  #1083 (line in Coconut source)
class HistoriedResponse(_coconut_data_fields_HistoriedResponse[_coconut_typevar_B_0], _coconut.typing.Generic[_coconut_typevar_B_0]):  #1083 (line in Coconut source)
    """
    data HistoriedResponse body = HistoriedResponse {hrRedirects :: [(Request, Response ByteString)], ...}
    -- a response, and each redirect on the way to it
    """  #1091 (line in Coconut source)
    __slots__ = ()  #1083 (line in Coconut source)
    _coconut_is_data = True  #1083 (line in Coconut source)
    __match_args__ = ('hrRedirects', 'hrFinalRequest', 'hrFinalResponse')  #1083 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1083 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1083 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1083 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1083 (line in Coconut source)
    def __eq__(self, other):  #1083 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1083 (line in Coconut source)
    def __hash__(self):  #1083 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1083 (line in Coconut source)
    if not TYPE_CHECKING:  #1083 (line in Coconut source)
        hrRedirects: _coconut.typing.Sequence[(_coconut.typing.Tuple[Request, Response[bytes]])]  #1083 (line in Coconut source)
        hrFinalRequest: Request  #1083 (line in Coconut source)
        hrFinalResponse: Response[_coconut_typevar_B_0]  #1083 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1083 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1083 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1083 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1083 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1083 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hrRedirects, hrFinalRequest, hrFinalResponse,) = _coconut.data_field_getters(3)  #1083 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1083 (line in Coconut source)
    __record_syntax__ = True  #1092 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_C_0]) -> HistoriedResponse[_coconut_typevar_C_0]:  #1094 (line in Coconut source)
        return HistoriedResponse(  #1094 (line in Coconut source)
            self.hrRedirects, self.hrFinalRequest, self.hrFinalResponse.__fmap__(func))  #1095 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hrRedirects', 'hrFinalRequest', 'hrFinalResponse'))  #1094 (line in Coconut source)

def _open(req: Request, manager: Manager) -> HistoriedResponse[BodyReader]:  #1099 (line in Coconut source)
    chosen = maybe(manager, ident, req.requestManagerOverride)  #1100 (line in Coconut source)
    final, res, history = _follow(chosen, req, req, req.redirectCount, [])  #1101 (line in Coconut source)
    try:  #1102 (line in Coconut source)
        unIO(req.checkResponse(req, res))  #1103 (line in Coconut source)
    except BaseException:  #1104 (line in Coconut source)
        unIO(responseClose(res))  #1105 (line in Coconut source)
        raise  #1106 (line in Coconut source)
    return HistoriedResponse(history, final, res)  #1107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open)  #1099 (line in Coconut source)


@_coconut_tco  #1110 (line in Coconut source)
def responseOpenHistory(  #1110 (line in Coconut source)
    req: Request,  #1111 (line in Coconut source)
    manager: Manager  #1112 (line in Coconut source)
    ) -> IO[HistoriedResponse[BodyReader]]:  #1113 (line in Coconut source)
    """
    responseOpenHistory :: Request -> Manager -> IO (HistoriedResponse BodyReader)
    """  #1116 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _open(req, manager))  #1117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseOpenHistory)  #1110 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #1120 (line in Coconut source)

@_coconut_tco  #1127 (line in Coconut source)
def withResponseHistory(  #1120 (line in Coconut source)
    req: Request,  #1121 (line in Coconut source)
    manager: Manager,  #1122 (line in Coconut source)
    use: _coconut.typing.Callable[[HistoriedResponse[BodyReader]], IO[_coconut_typevar_A_1]]  #1123 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_1]:  #1124 (line in Coconut source)
    """
    withResponseHistory :: Request -> Manager -> (HistoriedResponse BodyReader -> IO a) -> IO a
    """  #1127 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(responseOpenHistory(req, manager), _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.hrFinalResponse) if TYPE_CHECKING else _coconut.operator.attrgetter("hrFinalResponse")), (responseClose, 0, False)), use)  #1128 (line in Coconut source)


# Performing requests:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withResponseHistory)  #1120 (line in Coconut source)


@_coconut_tco  #1134 (line in Coconut source)
def responseOpen(req: Request, manager: Manager) -> IO[Response[BodyReader]]:  #1134 (line in Coconut source)
    """
    responseOpen :: Request -> Manager -> IO (Response BodyReader)
    -- which has to be given to responseClose: withResponse does that
    """  #1138 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _open(req, manager).hrFinalResponse)  #1139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseOpen)  #1134 (line in Coconut source)


def responseClose(res: Response[T.Any]) -> IO[Unit]:  #1142 (line in Coconut source)
    """
    responseClose :: Response a -> IO ()
    """  #1145 (line in Coconut source)
    return res.responseClose_.runResponseClose  #1146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseClose)  #1142 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #1149 (line in Coconut source)

@_coconut_tco  #1157 (line in Coconut source)
def withResponse(  #1149 (line in Coconut source)
    req: Request,  #1150 (line in Coconut source)
    manager: Manager,  #1151 (line in Coconut source)
    use: _coconut.typing.Callable[[Response[BodyReader]], IO[_coconut_typevar_A_2]]  #1152 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_2]:  #1153 (line in Coconut source)
    """
    withResponse :: Request -> Manager -> (Response BodyReader -> IO a) -> IO a
    -- with the body to be read in pieces, and closed at the end
    """  #1157 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(responseOpen(req, manager), responseClose, use)  #1158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withResponse)  #1149 (line in Coconut source)


@_coconut_tco  #1161 (line in Coconut source)
def httpLbs(req: Request, manager: Manager) -> IO[Response[bytes]]:  #1161 (line in Coconut source)
    """
    httpLbs :: Request -> Manager -> IO (Response ByteString)
    -- with the whole body
    """  #1165 (line in Coconut source)
    return _coconut_tail_call_of(withResponse)(  #1166 (line in Coconut source)
        req,  #1167 (line in Coconut source)
        manager,  #1168 (line in Coconut source)
        lambda res: fmap(lambda body: fmap(const(body), res), _read_all(res.responseBody)))  #1169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(httpLbs)  #1161 (line in Coconut source)


@_coconut_tco  #1173 (line in Coconut source)
def httpNoBody(req: Request, manager: Manager) -> IO[Response[Unit]]:  #1173 (line in Coconut source)
    """
    httpNoBody :: Request -> Manager -> IO (Response ())
    -- without reading the body
    """  #1177 (line in Coconut source)
    return _coconut_tail_call_of(withResponse)(req, manager, lambda res: IO.__pure__(fmap(const(()), res)))  #1178 (line in Coconut source)


# Reading bodies:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(httpNoBody)  #1173 (line in Coconut source)


def brRead(reader: BodyReader) -> IO[bytes]:  #1184 (line in Coconut source)
    """
    brRead :: BodyReader -> IO ByteString
    -- the next piece, or b"" at the end
    """  #1188 (line in Coconut source)
    return reader  #1189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(brRead)  #1184 (line in Coconut source)


@_coconut_tco  #1192 (line in Coconut source)
def brConsume(reader: BodyReader) -> IO[_coconut.typing.Sequence[bytes]]:  #1192 (line in Coconut source)
    """
    brConsume :: BodyReader -> IO [ByteString]
    -- all the pieces there are left
    """  #1196 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (list)(iter(lambda: unIO(reader), b"")))  #1197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(brConsume)  #1192 (line in Coconut source)


@_coconut_tco  #1200 (line in Coconut source)
def _read_all(reader: BodyReader) -> IO[bytes]:  #1200 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(b"".join, brConsume(reader))  #1200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_all)  #1200 (line in Coconut source)


@_coconut_tco  #1203 (line in Coconut source)
def brReadSome(reader: BodyReader, size: int) -> IO[bytes]:  #1203 (line in Coconut source)
    """
    brReadSome :: BodyReader -> Int -> IO ByteString
    -- pieces until there's this much, or there are no more. (A piece is never
    --  cut up, so there can be more than this.)
    """  #1208 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _read_some(reader, size, ()))  #1209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(brReadSome)  #1203 (line in Coconut source)


@_coconut_tco  #1212 (line in Coconut source)
def _read_some(reader: BodyReader, left: int, pieces: _coconut.typing.Sequence[bytes]) -> bytes:  #1212 (line in Coconut source)
    while True:  #1212 (line in Coconut source)
        piece = unIO(reader) if left > 0 else b""  #1213 (line in Coconut source)
        if piece:  #1216 (line in Coconut source)
            try:  #1215 (line in Coconut source)
                _coconut_tre_check_0 = _read_some is _coconut_recursive_func_4  #1215 (line in Coconut source)
            except _coconut.NameError:  #1215 (line in Coconut source)
                _coconut_tre_check_0 = False  #1215 (line in Coconut source)
            if _coconut_tre_check_0:  #1215 (line in Coconut source)
                (reader, left, pieces,) = (reader, left - len(piece), (*pieces, piece),)  #1215 (line in Coconut source)
                continue  #1215 (line in Coconut source)
            else:  #1215 (line in Coconut source)
                return _coconut_tail_call_of(_read_some)(reader, left - len(piece), (*pieces, piece))  #1215 (line in Coconut source)
        return b"".join(pieces)  #1217 (line in Coconut source)
        return None  #1212 (line in Coconut source)


_coconut_recursive_func_4 = _read_some  #1212 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_some)  #1212 (line in Coconut source)


def getOriginalRequest(res: Response[T.Any]) -> Request:  #1221 (line in Coconut source)
    """
    getOriginalRequest :: Response a -> Request
    -- the request that this is the response to, without its body
    """  #1225 (line in Coconut source)
    return res.responseOriginalRequest  #1226 (line in Coconut source)


# Files as bodies:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getOriginalRequest)  #1221 (line in Coconut source)


@_coconut_tco  #1232 (line in Coconut source)
def streamFile(path: str) -> IO[RequestBody]:  #1232 (line in Coconut source)
    """
    streamFile :: FilePath -> IO RequestBody
    -- a file, that's read as it's sent
    """  #1236 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: RequestBodyStream(_os.path.getsize(path), _gives_file(path)))  #1237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(streamFile)  #1232 (line in Coconut source)


def _gives_file(path: str) -> GivesPopper:  #1240 (line in Coconut source)
    return lambda needs: bracket(  #1240 (line in Coconut source)
        IO(lambda: open(path, "rb")),  #1241 (line in Coconut source)
        lambda f: IO(lambda: (() if (__coconut_none_coalesce_5__ := f.close()) is None else __coconut_none_coalesce_5__)),  #1242 (line in Coconut source)
        lambda f: needs(IO(lambda: f.read(65536))))  #1243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gives_file)  #1240 (line in Coconut source)


__all__ = [  #1247 (line in Coconut source)
    "defaultRequest",  #1248 (line in Coconut source)
    "applyBasicAuth",  #1249 (line in Coconut source)
    "applyBasicProxyAuth",  #1250 (line in Coconut source)
    "applyBearerAuth",  #1251 (line in Coconut source)
    "urlEncodedBody",  #1252 (line in Coconut source)
    "setQueryString",  #1253 (line in Coconut source)
    "setQueryStringPartialEscape",  #1254 (line in Coconut source)
    "getUri",  #1255 (line in Coconut source)
    "parseRequest",  #1256 (line in Coconut source)
    "parseRequest_",  #1257 (line in Coconut source)
    "parseUrlThrow",  #1258 (line in Coconut source)
    "parseUrl",  #1259 (line in Coconut source)
    "requestFromURI",  #1260 (line in Coconut source)
    "requestFromURI_",  #1261 (line in Coconut source)
    "throwErrorStatusCodes",  #1262 (line in Coconut source)
    "setRequestCheckStatus",  #1263 (line in Coconut source)
    "setRequestIgnoreStatus",  #1264 (line in Coconut source)
    "responseTimeoutMicro",  #1265 (line in Coconut source)
    "responseTimeoutNone",  #1266 (line in Coconut source)
    "responseTimeoutDefault",  #1267 (line in Coconut source)
    "ProxyOverride",  #1268 (line in Coconut source)
    "proxyFromRequest",  #1269 (line in Coconut source)
    "noProxy",  #1270 (line in Coconut source)
    "useProxy",  #1271 (line in Coconut source)
    "proxyEnvironment",  #1272 (line in Coconut source)
    "defaultProxy",  #1273 (line in Coconut source)
    "strippedHostName",  #1274 (line in Coconut source)
    "ManagerSettings",  #1275 (line in Coconut source)
    "defaultManagerSettings",  #1276 (line in Coconut source)
    "managerSetProxy",  #1277 (line in Coconut source)
    "managerSetInsecureProxy",  #1278 (line in Coconut source)
    "managerSetSecureProxy",  #1279 (line in Coconut source)
    "Manager",  #1280 (line in Coconut source)
    "newManager",  #1281 (line in Coconut source)
    "closeManager",  #1282 (line in Coconut source)
    "withManager",  #1283 (line in Coconut source)
    "HistoriedResponse",  #1284 (line in Coconut source)
    "responseOpenHistory",  #1285 (line in Coconut source)
    "withResponseHistory",  #1286 (line in Coconut source)
    "responseOpen",  #1287 (line in Coconut source)
    "responseClose",  #1288 (line in Coconut source)
    "withResponse",  #1289 (line in Coconut source)
    "httpLbs",  #1290 (line in Coconut source)
    "httpNoBody",  #1291 (line in Coconut source)
    "brRead",  #1292 (line in Coconut source)
    "brConsume",  #1293 (line in Coconut source)
    "brReadSome",  #1294 (line in Coconut source)
    "getOriginalRequest",  #1295 (line in Coconut source)
    "streamFile",  #1296 (line in Coconut source)
    "BodyReader",  #1297 (line in Coconut source)
    "ConnectionClosed",  #1298 (line in Coconut source)
    "ConnectionFailure",  #1299 (line in Coconut source)
    "ConnectionTimeout",  #1300 (line in Coconut source)
    "Cookie",  #1301 (line in Coconut source)
    "CookieJar",  #1302 (line in Coconut source)
    "GivesPopper",  #1303 (line in Coconut source)
    "HttpException",  #1304 (line in Coconut source)
    "HttpExceptionContent",  #1305 (line in Coconut source)
    "HttpExceptionRequest",  #1306 (line in Coconut source)
    "HttpZlibException",  #1307 (line in Coconut source)
    "IncompleteHeaders",  #1308 (line in Coconut source)
    "InternalException",  #1309 (line in Coconut source)
    "InvalidChunkHeaders",  #1310 (line in Coconut source)
    "InvalidHeader",  #1311 (line in Coconut source)
    "InvalidRequestHeader",  #1312 (line in Coconut source)
    "InvalidStatusLine",  #1313 (line in Coconut source)
    "InvalidUrlException",  #1314 (line in Coconut source)
    "NeedsPopper",  #1315 (line in Coconut source)
    "NoResponseDataReceived",  #1316 (line in Coconut source)
    "OverlongHeaders",  #1317 (line in Coconut source)
    "Popper",  #1318 (line in Coconut source)
    "Proxy",  #1319 (line in Coconut source)
    "ProxyConnectException",  #1320 (line in Coconut source)
    "Request",  #1321 (line in Coconut source)
    "RequestBody",  #1322 (line in Coconut source)
    "RequestBodyBS",  #1323 (line in Coconut source)
    "RequestBodyBuilder",  #1324 (line in Coconut source)
    "RequestBodyIO",  #1325 (line in Coconut source)
    "RequestBodyLBS",  #1326 (line in Coconut source)
    "RequestBodyStream",  #1327 (line in Coconut source)
    "RequestBodyStreamChunked",  #1328 (line in Coconut source)
    "Response",  #1329 (line in Coconut source)
    "ResponseBodyTooShort",  #1330 (line in Coconut source)
    "ResponseTimeout",  #1331 (line in Coconut source)
    "ResponseTimeoutDefault",  #1332 (line in Coconut source)
    "ResponseTimeoutException",  #1333 (line in Coconut source)
    "ResponseTimeoutMicro",  #1334 (line in Coconut source)
    "ResponseTimeoutNone",  #1335 (line in Coconut source)
    "StatusCodeException",  #1336 (line in Coconut source)
    "TlsNotSupported",  #1337 (line in Coconut source)
    "TooManyHeaderFields",  #1338 (line in Coconut source)
    "TooManyRedirects",  #1339 (line in Coconut source)
    "WrongRequestBodyStreamSize",  #1340 (line in Coconut source)
    "alwaysDecompress",  #1341 (line in Coconut source)
    "browserDecompress",  #1342 (line in Coconut source)
    "equalCookie",  #1343 (line in Coconut source)
    "equivCookie"]  #1344 (line in Coconut source)
