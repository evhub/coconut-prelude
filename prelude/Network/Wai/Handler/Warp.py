#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x67fa62e6

# Compiled with Coconut version 3.4.0-post_dev20
# This file was compiled from ../../../../prelude-source/Network/Wai/Handler/Warp.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wai.Handler.Warp (the warp package): a server for the applications of
Network.Wai, with a thread for each connection.

    run(8080, app) |> unIO          # until it's interrupted

    defaultSettings
        |> setPort$(8080)
        |> setHost$("127.0.0.1")
        |> setBeforeMainLoop$(putStrLn("Ready!"))
        |> runSettings$(?, app)
        |> unIO

    # for tests: a server that only lasts as long as the action
    testWithApplication(pure(app), port => httpLBS(parseRequest_(f"http://localhost:{port}/")))

It speaks HTTP/1.0 and 1.1. It isn't nearly as fast as Haskell's Warp, so
anything with many visitors should have a server like nginx in front of it,
which is also the usual way to have https (though there's
Network.Wai.Handler.WarpTLS).

This doesn't have the settings of Haskell's that are about how its threads,
caches, and HTTP/2 work.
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

if TYPE_CHECKING:
    _coconut_recursive_func_0 = None  # type: _coconut.typing.Any


import email.utils as _email  #26 (line in Coconut source)
import os as _os  #27 (line in Coconut source)
import socket as _socket  #28 (line in Coconut source)
import sys as _sys  #29 (line in Coconut source)
import threading as _threading  #30 (line in Coconut source)
import time as _time  #31 (line in Coconut source)
import traceback as _traceback  #32 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    import typing as T  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    try:  #33 (line in Coconut source)
        T = _coconut.typing  #33 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #33 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #33 (line in Coconut source)

from prelude.base.classes import bind  #35 (line in Coconut source)
from prelude.base.classes import fmap  #35 (line in Coconut source)
from prelude.base.io import IO  #36 (line in Coconut source)
from prelude.base.io import unIO  #36 (line in Coconut source)
from prelude.base.masking import _interruptible_point  #37 (line in Coconut source)
from prelude.base.masking import _masked  #37 (line in Coconut source)
from prelude.base.masking import _wait_until  #37 (line in Coconut source)
from prelude.base.types import Just  #38 (line in Coconut source)
from prelude.base.types import Maybe  #38 (line in Coconut source)
from prelude.base.types import Nothing  #38 (line in Coconut source)
from prelude.base.types import Unit  #38 (line in Coconut source)
from prelude.base.types import maybe  #38 (line in Coconut source)
from prelude.base.types import nothing  #38 (line in Coconut source)
import prelude.base.http1 as _H  #39 (line in Coconut source)
from prelude.Control.Concurrent import ThreadId  #40 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #40 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #40 (line in Coconut source)
from prelude.Control.Concurrent import myThreadId  #40 (line in Coconut source)
from prelude.Control.Exception import SomeAsyncException  #41 (line in Coconut source)
from prelude.Control.Exception import bracket  #41 (line in Coconut source)
from prelude.Control.Exception import throwTo  #41 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder  #42 (line in Coconut source)
from prelude.Data.ByteString.Builder import toLazyByteString  #42 (line in Coconut source)
from prelude.Data.List import lookup  #43 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import ByteRange  #44 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import ByteRangeFrom  #44 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import ByteRangeFromTo  #44 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import ByteRangeSuffix  #44 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #44 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import ResponseHeaders  #44 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hAcceptRanges  #44 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hConnection  #44 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentLength  #44 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentRange  #44 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentType  #44 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hDate  #44 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hIfMatch  #44 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hIfModifiedSince  #44 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hIfNoneMatch  #44 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hIfRange  #44 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hIfUnmodifiedSince  #44 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hLastModified  #44 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hRange  #44 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hServer  #44 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hTransferEncoding  #44 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import parseByteRanges  #44 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import Status  #68 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import badRequest400  #68 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import internalServerError500  #68 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import notFound404  #68 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import notModified304  #68 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import ok200  #68 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import partialContent206  #68 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import preconditionFailed412  #68 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import requestHeaderFieldsTooLarge431  #68 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import requestedRangeNotSatisfiable416  #68 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import decodePathSegments  #80 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import extractPath  #80 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import parseQuery  #80 (line in Coconut source)
from prelude.Network.HTTP.Types.Version import HttpVersion  #81 (line in Coconut source)
from prelude.Network.HTTP.Types.Version import http10  #81 (line in Coconut source)
from prelude.Network.HTTP.Types.Version import http11  #81 (line in Coconut source)
from prelude.Network.Wai import Application  #82 (line in Coconut source)
from prelude.Network.Wai import ChunkedBody  #82 (line in Coconut source)
from prelude.Network.Wai import FilePart  #82 (line in Coconut source)
from prelude.Network.Wai import KnownLength  #82 (line in Coconut source)
from prelude.Network.Wai import Request  #82 (line in Coconut source)
from prelude.Network.Wai import Response  #82 (line in Coconut source)
from prelude.Network.Wai import ResponseBuilder  #82 (line in Coconut source)
from prelude.Network.Wai import ResponseFile  #82 (line in Coconut source)
from prelude.Network.Wai import ResponseRaw  #82 (line in Coconut source)
from prelude.Network.Wai import ResponseReceived  #82 (line in Coconut source)
from prelude.Network.Wai import ResponseStream  #82 (line in Coconut source)
from prelude.Network.Wai import SockAddr  #82 (line in Coconut source)
from prelude.Network.Wai import StreamingBody  #82 (line in Coconut source)
from prelude.Network.Wai import _pieces_of  #82 (line in Coconut source)
from prelude.Network.Wai import responseLBS  #82 (line in Coconut source)
from prelude.Network.Wai import responseStatus  #82 (line in Coconut source)
from prelude.System.IO import hPutStr  #100 (line in Coconut source)
from prelude.System.IO import stderr  #100 (line in Coconut source)


#: type Port = Int
if TYPE_CHECKING:  #104 (line in Coconut source)
    Port: _coconut.typing.TypeAlias = 'int'  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    Port = _coconut_type_alias('Port', 'int', _coconut.globals())  #104 (line in Coconut source)

#: type HostPreference
#: -- a host or an address, or "*" or "*4" for any IPv4 one, or "*6" for any
#: --  IPv6 one
if TYPE_CHECKING:  #108 (line in Coconut source)
    HostPreference: _coconut.typing.TypeAlias = 'str'  #108 (line in Coconut source)
else:  #108 (line in Coconut source)
    HostPreference = _coconut_type_alias('HostPreference', 'str', _coconut.globals())  #108 (line in Coconut source)


#: warpVersion :: String
warpVersion: str = "3.4.7"  #111 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #111 (line in Coconut source)


class InvalidRequest(Exception):  #114 (line in Coconut source)
    """
    data InvalidRequest = NotEnoughLines [String] | BadFirstLine String | NonHttp | IncompleteHeaders | OverLargeHeader | ...
    -- what was received isn't a request, for the reason that it's given
    """  #118 (line in Coconut source)


# Settings:

def defaultShouldDisplayException(exc: BaseException) -> bool:  #123 (line in Coconut source)
    """
    defaultShouldDisplayException :: SomeException -> Bool
    -- not if it only says that the client went away, or sent something
    --  that isn't a request
    """  #128 (line in Coconut source)
    return not (isinstance)(exc, (SomeAsyncException, InvalidRequest, ConnectionError, TimeoutError))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultShouldDisplayException)  #123 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def defaultOnException(req: Maybe[Request], exc: BaseException) -> IO[Unit]:  #132 (line in Coconut source)
    """
    defaultOnException :: Maybe Request -> SomeException -> IO ()
    -- prints it, with where it's from, to stderr
    """  #136 (line in Coconut source)
    if (defaultShouldDisplayException(exc)):  #138 (line in Coconut source)
        return _coconut_tail_call_of(hPutStr)(stderr, "".join(_traceback.format_exception(type(exc), exc, exc.__traceback__)))  #137 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(())  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultOnException)  #132 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def defaultOnExceptionResponse(exc: BaseException) -> Response:  #142 (line in Coconut source)
    """
    defaultOnExceptionResponse :: SomeException -> Response
    -- which doesn't say what went wrong, as that could be a secret
    """  #146 (line in Coconut source)
    if (isinstance)(exc, InvalidRequest):  #147 (line in Coconut source)
        return _coconut_tail_call_of(responseLBS)(badRequest400, _PLAIN_TEXT, b"Bad Request")  #147 (line in Coconut source)
    return _coconut_tail_call_of(responseLBS)(internalServerError500, _PLAIN_TEXT, b"Something went wrong")  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultOnExceptionResponse)  #142 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def exceptionResponseForDebug(exc: BaseException) -> Response:  #152 (line in Coconut source)
    """
    exceptionResponseForDebug :: SomeException -> Response
    -- which does say
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(responseLBS)(internalServerError500, _PLAIN_TEXT, "Exception: {_coconut_format_0}: {_coconut_format_1}".format(_coconut_format_0=(type(exc).__name__), _coconut_format_1=(exc)).encode())  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exceptionResponseForDebug)  #152 (line in Coconut source)


_PLAIN_TEXT: _coconut.typing.Sequence[Header] = [(hContentType, b"text/plain; charset=utf-8"),]  #160 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #160 (line in Coconut source)


class Settings(_coconut.typing.NamedTuple("Settings", [("settingsPort", 'Port'), ("settingsHost", 'HostPreference'), ("settingsOnException", '_coconut.typing.Callable[[Maybe[Request], BaseException], IO[Unit]]'), ("settingsOnExceptionResponse", '_coconut.typing.Callable[[BaseException], Response]'), ("settingsOnOpen", '_coconut.typing.Callable[[SockAddr], IO[bool]]'), ("settingsOnClose", '_coconut.typing.Callable[[SockAddr], IO[Unit]]'), ("settingsTimeout", 'int'), ("settingsBeforeMainLoop", 'IO[T.Any]'), ("settingsNoParsePath", 'bool'), ("settingsInstallShutdownHandler", '_coconut.typing.Callable[[IO[Unit]], IO[T.Any]]'), ("settingsServerName", 'bytes'), ("settingsMaximumBodyFlush", 'Maybe[int]'), ("settingsLogger", '_coconut.typing.Callable[[Request, Status, Maybe[int]], IO[T.Any]]'), ("settingsGracefulShutdownTimeout", 'Maybe[int]'), ("settingsAltSvc", 'Maybe[bytes]')])):  #163 (line in Coconut source)
    """
    data Settings
    -- see defaultSettings, and the functions that change one: setPort, ...
    """  #183 (line in Coconut source)

    __slots__ = ()  #163 (line in Coconut source)
    _coconut_is_data = True  #163 (line in Coconut source)
    __match_args__ = ('settingsPort', 'settingsHost', 'settingsOnException', 'settingsOnExceptionResponse', 'settingsOnOpen', 'settingsOnClose', 'settingsTimeout', 'settingsBeforeMainLoop', 'settingsNoParsePath', 'settingsInstallShutdownHandler', 'settingsServerName', 'settingsMaximumBodyFlush', 'settingsLogger', 'settingsGracefulShutdownTimeout', 'settingsAltSvc')  #163 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #163 (line in Coconut source)
    def __eq__(self, other):  #163 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #163 (line in Coconut source)
    def __hash__(self):  #163 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #163 (line in Coconut source)
    if not TYPE_CHECKING:  #163 (line in Coconut source)
        settingsPort: Port  #163 (line in Coconut source)
        settingsHost: HostPreference  #163 (line in Coconut source)
        settingsOnException: _coconut.typing.Callable[[Maybe[Request], BaseException], IO[Unit]]  #163 (line in Coconut source)
        settingsOnExceptionResponse: _coconut.typing.Callable[[BaseException], Response]  #163 (line in Coconut source)
        settingsOnOpen: _coconut.typing.Callable[[SockAddr], IO[bool]]  #163 (line in Coconut source)
        settingsOnClose: _coconut.typing.Callable[[SockAddr], IO[Unit]]  #163 (line in Coconut source)
        settingsTimeout: int  #163 (line in Coconut source)
        settingsBeforeMainLoop: IO[T.Any]  #163 (line in Coconut source)
        settingsNoParsePath: bool  #163 (line in Coconut source)
        settingsInstallShutdownHandler: _coconut.typing.Callable[[IO[Unit]], IO[T.Any]]  #163 (line in Coconut source)
        settingsServerName: bytes  #163 (line in Coconut source)
        settingsMaximumBodyFlush: Maybe[int]  #163 (line in Coconut source)
        settingsLogger: _coconut.typing.Callable[[Request, Status, Maybe[int]], IO[T.Any]]  #163 (line in Coconut source)
        settingsGracefulShutdownTimeout: Maybe[int]  #163 (line in Coconut source)
        settingsAltSvc: Maybe[bytes]  #163 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #163 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #163 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #163 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #163 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (settingsPort, settingsHost, settingsOnException, settingsOnExceptionResponse, settingsOnOpen, settingsOnClose, settingsTimeout, settingsBeforeMainLoop, settingsNoParsePath, settingsInstallShutdownHandler, settingsServerName, settingsMaximumBodyFlush, settingsLogger, settingsGracefulShutdownTimeout, settingsAltSvc,) = _coconut.data_field_getters(15)  #163 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #163 (line in Coconut source)
    def __new__(cls,  #163 (line in Coconut source)
        settingsPort: Port=3000,  #164 (line in Coconut source)
        settingsHost: HostPreference="*4",  #165 (line in Coconut source)
        settingsOnException: _coconut.typing.Callable[[Maybe[Request], BaseException], IO[Unit]]=defaultOnException,  #166 (line in Coconut source)
        settingsOnExceptionResponse: _coconut.typing.Callable[[BaseException], Response]=defaultOnExceptionResponse,  #167 (line in Coconut source)
        settingsOnOpen: _coconut.typing.Callable[[SockAddr], IO[bool]]=const(IO.__pure__(True)),  #168 (line in Coconut source)
        settingsOnClose: _coconut.typing.Callable[[SockAddr], IO[Unit]]=const(IO.__pure__(())),  #169 (line in Coconut source)
        settingsTimeout: int=30,  #170 (line in Coconut source)
        settingsBeforeMainLoop: IO[T.Any]=IO.__pure__(()),  #171 (line in Coconut source)
        settingsNoParsePath: bool=False,  #172 (line in Coconut source)
        settingsInstallShutdownHandler: _coconut.typing.Callable[[IO[Unit]], IO[T.Any]]=const(IO.__pure__(())),  #173 (line in Coconut source)
        settingsServerName: bytes=b"Warp/" + warpVersion.encode(),  #174 (line in Coconut source)
        settingsMaximumBodyFlush: Maybe[int]=Just(8192),  #175 (line in Coconut source)
        settingsLogger: _coconut.typing.Callable[[Request, Status, Maybe[int]], IO[T.Any]]=lambda _, _status, _size: IO.__pure__(()),  #176 (line in Coconut source)
        settingsGracefulShutdownTimeout: Maybe[int]=nothing,  #177 (line in Coconut source)
        settingsAltSvc: Maybe[bytes]=nothing):  #178 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (settingsPort, settingsHost, settingsOnException, settingsOnExceptionResponse, settingsOnOpen, settingsOnClose, settingsTimeout, settingsBeforeMainLoop, settingsNoParsePath, settingsInstallShutdownHandler, settingsServerName, settingsMaximumBodyFlush, settingsLogger, settingsGracefulShutdownTimeout, settingsAltSvc))  #163 (line in Coconut source)
    if not TYPE_CHECKING:  #163 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11], 12: __new__.__defaults__[12], 13: __new__.__defaults__[13], 14: __new__.__defaults__[14]}  #163 (line in Coconut source)
        _field_defaults = {"settingsPort": __new__.__defaults__[0], "settingsHost": __new__.__defaults__[1], "settingsOnException": __new__.__defaults__[2], "settingsOnExceptionResponse": __new__.__defaults__[3], "settingsOnOpen": __new__.__defaults__[4], "settingsOnClose": __new__.__defaults__[5], "settingsTimeout": __new__.__defaults__[6], "settingsBeforeMainLoop": __new__.__defaults__[7], "settingsNoParsePath": __new__.__defaults__[8], "settingsInstallShutdownHandler": __new__.__defaults__[9], "settingsServerName": __new__.__defaults__[10], "settingsMaximumBodyFlush": __new__.__defaults__[11], "settingsLogger": __new__.__defaults__[12], "settingsGracefulShutdownTimeout": __new__.__defaults__[13], "settingsAltSvc": __new__.__defaults__[14]}  #163 (line in Coconut source)

    def __repr__(self) -> str:  #185 (line in Coconut source)
        return "<Settings {_coconut_format_0}:{_coconut_format_1}>".format(_coconut_format_0=(self.settingsHost), _coconut_format_1=(self.settingsPort))  #185 (line in Coconut source)


#: defaultSettings :: Settings

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('settingsPort', 'settingsHost', 'settingsOnException', 'settingsOnExceptionResponse', 'settingsOnOpen', 'settingsOnClose', 'settingsTimeout', 'settingsBeforeMainLoop', 'settingsNoParsePath', 'settingsInstallShutdownHandler', 'settingsServerName', 'settingsMaximumBodyFlush', 'settingsLogger', 'settingsGracefulShutdownTimeout', 'settingsAltSvc'))  #185 (line in Coconut source)

defaultSettings: Settings = Settings()  #189 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #189 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def setPort(port: Port, settings: Settings) -> Settings:  #192 (line in Coconut source)
    """
    setPort :: Port -> Settings -> Settings
    -- 3000 by default
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsPort=port)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setPort)  #192 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def setHost(host: HostPreference, settings: Settings) -> Settings:  #200 (line in Coconut source)
    """
    setHost :: HostPreference -> Settings -> Settings
    -- which addresses to listen on: "*4", the default, is all of them, and
    --  "127.0.0.1" is only for this computer
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsHost=host)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setHost)  #200 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def setOnException(handler: _coconut.typing.Callable[[Maybe[Request], BaseException], IO[Unit]], settings: Settings) -> Settings:  #209 (line in Coconut source)
    """
    setOnException :: (Maybe Request -> SomeException -> IO ()) -> Settings -> Settings
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsOnException=handler)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOnException)  #209 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def setOnExceptionResponse(handler: _coconut.typing.Callable[[BaseException], Response], settings: Settings) -> Settings:  #216 (line in Coconut source)
    """
    setOnExceptionResponse :: (SomeException -> Response) -> Settings -> Settings
    """  #219 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsOnExceptionResponse=handler)  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOnExceptionResponse)  #216 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def setOnOpen(handler: _coconut.typing.Callable[[SockAddr], IO[bool]], settings: Settings) -> Settings:  #223 (line in Coconut source)
    """
    setOnOpen :: (SockAddr -> IO Bool) -> Settings -> Settings
    -- called for each connection, which is closed if it gives False
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsOnOpen=handler)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOnOpen)  #223 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def setOnClose(handler: _coconut.typing.Callable[[SockAddr], IO[Unit]], settings: Settings) -> Settings:  #231 (line in Coconut source)
    """
    setOnClose :: (SockAddr -> IO ()) -> Settings -> Settings
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsOnClose=handler)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOnClose)  #231 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def setTimeout(seconds: int, settings: Settings) -> Settings:  #238 (line in Coconut source)
    """
    setTimeout :: Int -> Settings -> Settings
    -- how many seconds to wait for the client, 30 by default
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsTimeout=seconds)  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setTimeout)  #238 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def setBeforeMainLoop(action: IO[T.Any], settings: Settings) -> Settings:  #246 (line in Coconut source)
    """
    setBeforeMainLoop :: IO () -> Settings -> Settings
    -- what to do once it's listening
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsBeforeMainLoop=action)  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setBeforeMainLoop)  #246 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def setNoParsePath(no_parse: bool, settings: Settings) -> Settings:  #254 (line in Coconut source)
    """
    setNoParsePath :: Bool -> Settings -> Settings
    -- leave requests' pathInfo empty
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsNoParsePath=no_parse)  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setNoParsePath)  #254 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def setInstallShutdownHandler(install: _coconut.typing.Callable[[IO[Unit]], IO[T.Any]], settings: Settings) -> Settings:  #262 (line in Coconut source)
    """
    setInstallShutdownHandler :: (IO () -> IO ()) -> Settings -> Settings
    -- given an action that has the server stop listening, and end once the
    --  connections that there are do, or once setGracefulShutdownTimeout is up
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsInstallShutdownHandler=install)  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setInstallShutdownHandler)  #262 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def setGracefulShutdownTimeout(seconds: Maybe[int], settings: Settings) -> Settings:  #271 (line in Coconut source)
    """
    setGracefulShutdownTimeout :: Maybe Int -> Settings -> Settings
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsGracefulShutdownTimeout=seconds)  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setGracefulShutdownTimeout)  #271 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def setServerName(name: bytes, settings: Settings) -> Settings:  #278 (line in Coconut source)
    """
    setServerName :: ByteString -> Settings -> Settings
    -- for the Server header, which there isn't one of if this is empty
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsServerName=name)  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setServerName)  #278 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def setMaximumBodyFlush(size: Maybe[int], settings: Settings) -> Settings:  #286 (line in Coconut source)
    """
    setMaximumBodyFlush :: Maybe Int -> Settings -> Settings
    -- how much of a body that the application didn't read to skip over, so
    --  that the connection can be used again
    """  #291 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsMaximumBodyFlush=size)  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setMaximumBodyFlush)  #286 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def setLogger(logger: _coconut.typing.Callable[[Request, Status, Maybe[int]], IO[T.Any]], settings: Settings) -> Settings:  #295 (line in Coconut source)
    """
    setLogger :: (Request -> Status -> Maybe Integer -> IO ()) -> Settings -> Settings
    -- called for each response, with the size of its file if it has one
    """  #299 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsLogger=logger)  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLogger)  #295 (line in Coconut source)


@_coconut_tco  #303 (line in Coconut source)
def setAltSvc(value: bytes, settings: Settings) -> Settings:  #303 (line in Coconut source)
    """
    setAltSvc :: ByteString -> Settings -> Settings
    """  #306 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsAltSvc=Just(value))  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setAltSvc)  #303 (line in Coconut source)


def getPort(settings: Settings) -> Port:  #310 (line in Coconut source)
    """
    getPort :: Settings -> Port
    """  #313 (line in Coconut source)
    return settings.settingsPort  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getPort)  #310 (line in Coconut source)


def getHost(settings: Settings) -> HostPreference:  #317 (line in Coconut source)
    """
    getHost :: Settings -> HostPreference
    """  #320 (line in Coconut source)
    return settings.settingsHost  #321 (line in Coconut source)


# Receiving requests:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getHost)  #317 (line in Coconut source)


_BAD_LINE = _H.HttpError("the first line isn't that of a request")  #326 (line in Coconut source)


def _parse_request_line(line: bytes) -> (_coconut.typing.Tuple[bytes, bytes, HttpVersion]):  #329 (line in Coconut source)
    parts = line.split(b" ")  #330 (line in Coconut source)
    if len(parts) != 3 or not _H._NAME.fullmatch(parts[0]) or any((c <= 0x20 or c == 0x7f for c in parts[1])) or not parts[1]:  #331 (line in Coconut source)
        raise _BAD_LINE  #332 (line in Coconut source)
    major, dot, minor = parts[2].removeprefix(b"HTTP/").partition(b".") if parts[2].startswith(b"HTTP/") else (b"", b"", b"")  #333 (line in Coconut source)
    if not (dot and major == b"1" and minor.isdigit()):  #334 (line in Coconut source)
        raise _BAD_LINE  #335 (line in Coconut source)
    return (parts[0], parts[1], http10 if int(minor) == 0 else http11)  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_request_line)  #329 (line in Coconut source)


def _body_pieces(connection: _H.Connection, headers: _coconut.typing.Sequence[Header]) -> (_coconut.typing.Tuple[_coconut.typing.Iterable[bytes], T.Any]):  #339 (line in Coconut source)
    """The pieces of a request's body, and how long it is."""  #340 (line in Coconut source)
    size = _H.content_length(headers)  #341 (line in Coconut source)
    if _H.header_values(b"transfer-encoding", headers):  #342 (line in Coconut source)
# (with both, two servers could disagree about where the next request starts)
        if size is not None or not _H.is_chunked(headers):  #344 (line in Coconut source)
            raise _H.HttpError("the body's length isn't clear")  #345 (line in Coconut source)
        return (_H.in_chunks(connection), ChunkedBody())  #346 (line in Coconut source)
    return (_H.with_length(connection, size or 0), KnownLength(size or 0))  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_body_pieces)  #339 (line in Coconut source)


class _Turn():  #350 (line in Coconut source)
    """One request on a connection, and what's happened to it."""  #351 (line in Coconut source)
    __slots__ = ("connection", "settings", "request", "pieces", "started", "keep", "awaits_continue")  #352 (line in Coconut source)

    def __init__(self, connection: _H.Connection, settings: Settings, addr: SockAddr, is_secure: bool) -> None:  #354 (line in Coconut source)
        connection.set_timeout(settings.settingsTimeout)  #355 (line in Coconut source)
# (an empty line before a request is ignored)
        line = _H.read_line(connection) or _H.read_line(connection)  #357 (line in Coconut source)
        method, target, version = _parse_request_line(line)  #358 (line in Coconut source)
        headers = _H.read_headers(connection)  #359 (line in Coconut source)
        pieces, size = _body_pieces(connection, headers)  #360 (line in Coconut source)
        path, question, query = extractPath(target).partition(b"?")  #361 (line in Coconut source)
        options = _H.header_tokens(b"connection", headers)  #362 (line in Coconut source)
        self.connection = connection  # NOQA (a request's state)  #363 (line in Coconut source)
        self.settings = settings  # NOQA (a request's state)  #364 (line in Coconut source)
        self.pieces = iter(pieces)  # NOQA (a request's state)  #365 (line in Coconut source)
        self.started = False  # NOQA (whether there's been a response)  #366 (line in Coconut source)
        self.keep = b"close" not in options and (version == http11 or b"keep-alive" in options)  # NOQA (whether to go on)  #367 (line in Coconut source)
        self.awaits_continue = version == http11 and b"100-continue" in _H.header_tokens(b"expect", headers)  # NOQA (as above)  #368 (line in Coconut source)
        self.request = Request(requestMethod=method, httpVersion=version, rawPathInfo=path, rawQueryString=question + query, requestHeaders=headers, isSecure=is_secure, remoteHost=addr, pathInfo=[] if settings.settingsNoParsePath else decodePathSegments(path), queryString=parseQuery(query), requestBody=IO(self.read_body), requestBodyLength=size)  # NOQA (a request's state)  #369 (line in Coconut source)


    def read_body(self) -> bytes:  #383 (line in Coconut source)
        """The next piece of the body, or b"" at the end."""  #384 (line in Coconut source)
        if self.awaits_continue and not self.started:  #385 (line in Coconut source)
# (the client's waiting to be told whether to send it)
            self.connection.send(b"HTTP/1.1 100 Continue\r\n\r\n")  #387 (line in Coconut source)
        self.awaits_continue = False  # NOQA (it only needs that once)  #388 (line in Coconut source)
        self.connection.set_timeout(self.settings.settingsTimeout)  #389 (line in Coconut source)
        return next(self.pieces, b"")  #390 (line in Coconut source)


    def send(self, data: bytes) -> None:  #392 (line in Coconut source)
        self.connection.set_timeout(self.settings.settingsTimeout)  #393 (line in Coconut source)
        self.connection.send(data)  #394 (line in Coconut source)


    @_coconut_tco  #396 (line in Coconut source)
    def skip_body(self) -> bool:  #396 (line in Coconut source)
        """Skip what's left of the body, unless there's too much, returning whether it did."""  #397 (line in Coconut source)
        if self.awaits_continue:  #398 (line in Coconut source)
            return False  #399 (line in Coconut source)
        limit = maybe(float("inf"), ident, self.settings.settingsMaximumBodyFlush)  #400 (line in Coconut source)
        return _coconut_tail_call_of(self._skip)(limit)  #401 (line in Coconut source)


    @_coconut_tco  #403 (line in Coconut source)
    def _skip(self, left: float) -> bool:  #403 (line in Coconut source)
        while True:  #403 (line in Coconut source)
            piece = self.read_body()  #404 (line in Coconut source)
            if not piece:  #405 (line in Coconut source)
                return True  #405 (line in Coconut source)
            if left >= len(piece):  #405 (line in Coconut source)
                _coconut_tre_method_0 = self._skip  #405 (line in Coconut source)
                try:  #405 (line in Coconut source)
                    _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_0 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #405 (line in Coconut source)
                except (_coconut.NameError, _coconut.AttributeError):  #405 (line in Coconut source)
                    _coconut_tre_check_0 = False  #405 (line in Coconut source)
                if _coconut_tre_check_0:  #405 (line in Coconut source)
                    (left,) = (left - len(piece),)  #405 (line in Coconut source)
                    continue  #405 (line in Coconut source)
                else:  #405 (line in Coconut source)
                    return _coconut_tail_call_of(_coconut_tre_method_0)(left - len(piece))  #405 (line in Coconut source)
            return False  #405 (line in Coconut source)
            return None  #403 (line in Coconut source)




    global _coconut_recursive_func_0  #403 (line in Coconut source)
    _coconut_recursive_func_0 = _skip  #403 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #405 (line in Coconut source)

def _add_header(name: T.Any, value: bytes, headers: ResponseHeaders) -> ResponseHeaders:  #410 (line in Coconut source)
    """With the header, unless the application gave its own."""  #411 (line in Coconut source)
    return headers if any((other == name for other, _value in headers)) else [*headers, (name, value)]  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_header)  #410 (line in Coconut source)


def _send_head(turn: _Turn, status: Status, headers: ResponseHeaders) -> None:  #415 (line in Coconut source)
    settings = turn.settings  #416 (line in Coconut source)
    version = turn.request.httpVersion  #417 (line in Coconut source)
    if b"close" in _H.header_tokens(b"connection", headers):  #418 (line in Coconut source)
        turn.keep = False  # NOQA (a request's state)  #419 (line in Coconut source)
    named = _add_header(hServer, settings.settingsServerName, headers) if settings.settingsServerName else headers  #420 (line in Coconut source)
    dated = _add_header(hDate, _http_date(_time.time()), named)  #421 (line in Coconut source)
    extras = [  #422 (line in Coconut source)
        *([(hConnection, b"close" if not turn.keep else b"keep-alive"),] if turn.keep == (version == http10) else []),  #423 (line in Coconut source)
        *maybe([], lambda value: [(_ALT_SVC, value),], settings.settingsAltSvc)]  #424 (line in Coconut source)
    rendered = _H.render_headers([*dated, *(header for header in extras if lookup(header[0], headers) == nothing)])  #426 (line in Coconut source)
    message = bytes((c for c in status.statusMessage if c >= 0x20 and c != 0x7f))  #427 (line in Coconut source)
    turn.started = True  # NOQA (a request's state)  #428 (line in Coconut source)
    turn.send(b"HTTP/%d.%d %03d %b\r\n" % (*version, status.statusCode, message) + rendered)  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_head)  #415 (line in Coconut source)


_ALT_SVC = _H.mk(b"Alt-Svc")  #432 (line in Coconut source)


def _has_body(turn: _Turn, status: Status) -> bool:  #435 (line in Coconut source)
    return turn.request.requestMethod != b"HEAD" and status.statusCode >= 200 and status.statusCode not in (204, 304)  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has_body)  #435 (line in Coconut source)


def _without(names: _coconut.typing.Iterable[T.Any], headers: ResponseHeaders) -> ResponseHeaders:  #439 (line in Coconut source)
    return [header for header in headers if header[0] not in names]  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without)  #439 (line in Coconut source)


def _allows_length(status: Status) -> bool:  #442 (line in Coconut source)
    return status.statusCode >= 200 and status.statusCode != 204  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_allows_length)  #442 (line in Coconut source)


if TYPE_CHECKING:  #445 (line in Coconut source)
    def _send_response(turn: _Turn, res: Response) -> None:  #445 (line in Coconut source)
        """Send a response."""  #445 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #445 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(turn: _Turn, res: Response) -> None:  #445 (line in Coconut source)
        if _coconut.isinstance(res, ResponseBuilder) or _coconut.isinstance(res, ResponseStream) or _coconut.isinstance(res, ResponseFile) or _coconut.isinstance(res, ResponseRaw):  #445 (line in Coconut source)
            pass  #445 (line in Coconut source)
        else:  #445 (line in Coconut source)
            _coconut.match_must_be_total(res)  #445 (line in Coconut source)

else:  #445 (line in Coconut source)
    @_coconut_match_params('2 turn, res', {"turn": '_Turn', "res": 'Response', "return": 'None'})  #445 (line in Coconut source)
    def _send_response(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #445 (line in Coconut source)
        """Send a response."""  #445 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #445 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #445 (line in Coconut source)

        if TYPE_CHECKING:  #445 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #445 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #445 (line in Coconut source)
        if not _coconut_match_check_0:  #448 (line in Coconut source)
            if TYPE_CHECKING:  #448 (line in Coconut source)
                _coconut_match_set_name_turn = _coconut_sentinel  #448 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_sentinel  #448 (line in Coconut source)
                _coconut_match_set_name_headers = _coconut_sentinel  #448 (line in Coconut source)
                _coconut_match_set_name_builder = _coconut_sentinel  #448 (line in Coconut source)
                turn = _coconut_sentinel  #448 (line in Coconut source)
                status = _coconut_sentinel  #448 (line in Coconut source)
                headers = _coconut_sentinel  #448 (line in Coconut source)
                builder = _coconut_sentinel  #448 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("turn" not in _coconut_match_kwargs):  #448 (line in Coconut source)
                _coconut_match_set_name_turn = _coconut_match_args[0]  #448 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #448 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, ResponseBuilder):  #448 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, ResponseBuilder, 'ResponseBuilder', 3)  #448 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #448 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_1[0]  #448 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_1[1]  #448 (line in Coconut source)
                        _coconut_match_set_name_builder = _coconut_match_temp_1[2]  #448 (line in Coconut source)
                        if not _coconut_match_kwargs:  #448 (line in Coconut source)
                            _coconut_match_check_0 = True  #448 (line in Coconut source)
            if _coconut_match_check_0:  #448 (line in Coconut source)
                turn = _coconut_match_set_name_turn  #448 (line in Coconut source)
                status = _coconut_match_set_name_status  #448 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #448 (line in Coconut source)
                builder = _coconut_match_set_name_builder  #448 (line in Coconut source)

                body = toLazyByteString(builder)  #449 (line in Coconut source)
                framed = _without((hTransferEncoding,), headers)  #450 (line in Coconut source)
# (without a body, as for a HEAD, the application can say how long it would have been)
                if _has_body(turn, status):  #452 (line in Coconut source)
                    _send_head(turn, status, [*_without((hContentLength,), framed), (hContentLength, b"%d" % len(body))])  #453 (line in Coconut source)
                    turn.send(body)  #454 (line in Coconut source)
                else:  #455 (line in Coconut source)
                    _send_head(turn, status, _add_header(hContentLength, b"%d" % len(body), framed) if _allows_length(status) else framed)  #456 (line in Coconut source)

        if not _coconut_match_check_0:  #457 (line in Coconut source)
            if TYPE_CHECKING:  #457 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #457 (line in Coconut source)
                _coconut_match_set_name_turn = _coconut_sentinel  #457 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_sentinel  #457 (line in Coconut source)
                _coconut_match_set_name_headers = _coconut_sentinel  #457 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_sentinel  #457 (line in Coconut source)
                turn = _coconut_sentinel  #457 (line in Coconut source)
                status = _coconut_sentinel  #457 (line in Coconut source)
                headers = _coconut_sentinel  #457 (line in Coconut source)
                body = _coconut_sentinel  #457 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("turn" not in _coconut_match_kwargs):  #457 (line in Coconut source)
                _coconut_match_set_name_turn = _coconut_match_args[0]  #457 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #457 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, ResponseStream):  #457 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, ResponseStream, 'ResponseStream', 3)  #457 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #457 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_3[0]  #457 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_3[1]  #457 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_3[2]  #457 (line in Coconut source)
                        if not _coconut_match_kwargs:  #457 (line in Coconut source)
                            _coconut_match_check_0 = True  #457 (line in Coconut source)
            if _coconut_match_check_0:  #457 (line in Coconut source)
                turn = _coconut_match_set_name_turn  #457 (line in Coconut source)
                status = _coconut_match_set_name_status  #457 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #457 (line in Coconut source)
                body = _coconut_match_set_name_body  #457 (line in Coconut source)

                _send_stream(turn, status, _without((hTransferEncoding,), headers), body)  #458 (line in Coconut source)

        if not _coconut_match_check_0:  #459 (line in Coconut source)
            if TYPE_CHECKING:  #459 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #459 (line in Coconut source)
                _coconut_match_set_name_turn = _coconut_sentinel  #459 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_sentinel  #459 (line in Coconut source)
                _coconut_match_set_name_headers = _coconut_sentinel  #459 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #459 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_sentinel  #459 (line in Coconut source)
                turn = _coconut_sentinel  #459 (line in Coconut source)
                status = _coconut_sentinel  #459 (line in Coconut source)
                headers = _coconut_sentinel  #459 (line in Coconut source)
                path = _coconut_sentinel  #459 (line in Coconut source)
                part = _coconut_sentinel  #459 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("turn" not in _coconut_match_kwargs):  #459 (line in Coconut source)
                _coconut_match_set_name_turn = _coconut_match_args[0]  #459 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #459 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, ResponseFile):  #459 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, ResponseFile, 'ResponseFile', 4)  #459 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #459 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_5[0]  #459 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_5[1]  #459 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_5[2]  #459 (line in Coconut source)
                        _coconut_match_set_name_part = _coconut_match_temp_5[3]  #459 (line in Coconut source)
                        if not _coconut_match_kwargs:  #459 (line in Coconut source)
                            _coconut_match_check_0 = True  #459 (line in Coconut source)
            if _coconut_match_check_0:  #459 (line in Coconut source)
                turn = _coconut_match_set_name_turn  #459 (line in Coconut source)
                status = _coconut_match_set_name_status  #459 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #459 (line in Coconut source)
                path = _coconut_match_set_name_path  #459 (line in Coconut source)
                part = _coconut_match_set_name_part  #459 (line in Coconut source)

                _send_file(turn, status, headers, path, part)  #460 (line in Coconut source)

        if not _coconut_match_check_0:  #461 (line in Coconut source)
            if TYPE_CHECKING:  #461 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #461 (line in Coconut source)
                _coconut_match_set_name_turn = _coconut_sentinel  #461 (line in Coconut source)
                _coconut_match_set_name_raw = _coconut_sentinel  #461 (line in Coconut source)
                turn = _coconut_sentinel  #461 (line in Coconut source)
                raw = _coconut_sentinel  #461 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("turn" not in _coconut_match_kwargs):  #461 (line in Coconut source)
                _coconut_match_set_name_turn = _coconut_match_args[0]  #461 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #461 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, ResponseRaw):  #461 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, ResponseRaw, 'ResponseRaw', 2)  #461 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #461 (line in Coconut source)
                        _coconut_match_set_name_raw = _coconut_match_temp_7[0]  #461 (line in Coconut source)
                        if not _coconut_match_kwargs:  #461 (line in Coconut source)
                            _coconut_match_check_0 = True  #461 (line in Coconut source)
            if _coconut_match_check_0:  #461 (line in Coconut source)
                turn = _coconut_match_set_name_turn  #461 (line in Coconut source)
                raw = _coconut_match_set_name_raw  #461 (line in Coconut source)

                turn.started = True  # NOQA (a request's state)  #462 (line in Coconut source)
                turn.keep = False  # NOQA (a request's state)  #463 (line in Coconut source)
                turn.connection.set_timeout(None)  #464 (line in Coconut source)
                received = (iter)(_H.until_closed(turn.connection))  #465 (line in Coconut source)
                unIO(raw(IO(lambda: next(received, b"")), lambda data: IO(lambda: (() if (__coconut_none_coalesce_0__ := turn.connection.send(data)) is None else __coconut_none_coalesce_0__))))  #466 (line in Coconut source)



        if _coconut_match_check_0 is False:  #445 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _send_response:', _coconut_match_args)  #445 (line in Coconut source)




@_coconut_tco  #469 (line in Coconut source)
def _send_stream(turn: _Turn, status: Status, headers: ResponseHeaders, body: StreamingBody) -> None:  #469 (line in Coconut source)
    has_length = lookup(hContentLength, headers) != nothing  #470 (line in Coconut source)
    chunked = not has_length and turn.request.httpVersion == http11  #471 (line in Coconut source)
    if not has_length and not chunked:  #472 (line in Coconut source)
# (the only way for HTTP/1.0 to say where it ends)
        turn.keep = False  # NOQA (a request's state)  #474 (line in Coconut source)
    if not _has_body(turn, status):  #475 (line in Coconut source)
        return _coconut_tail_call_of(_send_head)(turn, status, headers)  #476 (line in Coconut source)
    _send_head(turn, status, [*headers, (hTransferEncoding, b"chunked")] if chunked else headers)  #477 (line in Coconut source)
    framed = _H.as_chunk if chunked else ident  #478 (line in Coconut source)
    @_coconut_tco  #479 (line in Coconut source)
    def write(data: _coconut.typing.Union[Builder, bytes]) -> IO[Unit]:  #479 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: (() if (__coconut_none_coalesce_1__ := turn.send(framed(data if (isinstance)(data, bytes) else toLazyByteString(data)))) is None else __coconut_none_coalesce_1__))  #480 (line in Coconut source)
# (everything's sent as soon as it's written)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(write, None, {"_coconut": lambda: _coconut, "Builder": lambda: Builder, "bytes": lambda: bytes, "IO": lambda: IO, "Unit": lambda: Unit})  #479 (line in Coconut source)


    unIO(body(write, IO.__pure__(())))  #482 (line in Coconut source)
    if chunked:  #483 (line in Coconut source)
        turn.send(_H.LAST_CHUNK)  #484 (line in Coconut source)


# Files:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_stream)  #469 (line in Coconut source)


@_coconut_tco  #489 (line in Coconut source)
def _http_date(seconds: float) -> bytes:  #489 (line in Coconut source)
    return _coconut_tail_call_of(_email.formatdate(seconds, usegmt=True).encode)()  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_http_date)  #489 (line in Coconut source)


def _seconds_in(name: T.Any, headers: _coconut.typing.Sequence[Header]) -> _coconut.typing.Optional[int]:  #492 (line in Coconut source)
    """The time in a header, if it's there and it's a time."""  #493 (line in Coconut source)
    parsed = _email.parsedate_tz(maybe(b"", ident, lookup(name, headers)).decode("latin-1"))  #494 (line in Coconut source)
    return int(_email.mktime_tz(parsed)) if parsed is not None else None  #495 (line in Coconut source)


#: a status, and, if there's a body, the part of the file that it is
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seconds_in)  #492 (line in Coconut source)


if TYPE_CHECKING:  #499 (line in Coconut source)
    _FileAnswer: _coconut.typing.TypeAlias = '(_coconut.typing.Tuple[Status, _coconut.typing.Optional[FilePart]])'  #499 (line in Coconut source)
else:  #499 (line in Coconut source)
    _FileAnswer = _coconut_type_alias('_FileAnswer', '(_coconut.typing.Tuple[Status, _coconut.typing.Optional[FilePart]])', _coconut.globals())  #499 (line in Coconut source)



if TYPE_CHECKING:  #502 (line in Coconut source)
    def _range_of(byte_range: ByteRange, size: int) -> (_coconut.typing.Tuple[int, int]):  #502 (line in Coconut source)
        """The first position, and the one after the last, of a range."""  #502 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #502 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(byte_range: ByteRange, size: int) -> None:  #502 (line in Coconut source)
        if _coconut.isinstance(byte_range, ByteRangeFrom) or _coconut.isinstance(byte_range, ByteRangeFromTo) or _coconut.isinstance(byte_range, ByteRangeSuffix):  #502 (line in Coconut source)
            pass  #502 (line in Coconut source)
        else:  #502 (line in Coconut source)
            _coconut.match_must_be_total(byte_range)  #502 (line in Coconut source)

else:  #502 (line in Coconut source)
    @_coconut_match_params('1 byte_range, size', {"byte_range": 'ByteRange', "size": 'int', "return": '(_coconut.typing.Tuple[int, int])'})  #502 (line in Coconut source)
    def _range_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #502 (line in Coconut source)
        """The first position, and the one after the last, of a range."""  #502 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #502 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #502 (line in Coconut source)

        if TYPE_CHECKING:  #502 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #502 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #502 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #502 (line in Coconut source)
        if not _coconut_match_check_1:  #505 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #505 (line in Coconut source)
            if TYPE_CHECKING:  #505 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #505 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_sentinel  #505 (line in Coconut source)
                start = _coconut_sentinel  #505 (line in Coconut source)
                size = _coconut_sentinel  #505 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #505 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #505 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #505 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, ByteRangeFrom):  #505 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, ByteRangeFrom, 'ByteRangeFrom', 1)  #505 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_9  #505 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #505 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_10[0]  #505 (line in Coconut source)
                        if not _coconut_match_kwargs:  #505 (line in Coconut source)
                            _coconut_match_check_1 = True  #505 (line in Coconut source)
            if _coconut_match_check_1:  #505 (line in Coconut source)
                start = _coconut_match_set_name_start  #505 (line in Coconut source)
                size = _coconut_match_set_name_size  #505 (line in Coconut source)

                return (start, size)  #505 (line in Coconut source)

        if not _coconut_match_check_1:  #506 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #506 (line in Coconut source)
            if TYPE_CHECKING:  #506 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #506 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #506 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_sentinel  #506 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_sentinel  #506 (line in Coconut source)
                start = _coconut_sentinel  #506 (line in Coconut source)
                end = _coconut_sentinel  #506 (line in Coconut source)
                size = _coconut_sentinel  #506 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #506 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #506 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #506 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, ByteRangeFromTo):  #506 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_11, ByteRangeFromTo, 'ByteRangeFromTo', 2)  #506 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_12  #506 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #506 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_13[0]  #506 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_13[1]  #506 (line in Coconut source)
                        if not _coconut_match_kwargs:  #506 (line in Coconut source)
                            _coconut_match_check_1 = True  #506 (line in Coconut source)
            if _coconut_match_check_1:  #506 (line in Coconut source)
                start = _coconut_match_set_name_start  #506 (line in Coconut source)
                end = _coconut_match_set_name_end  #506 (line in Coconut source)
                size = _coconut_match_set_name_size  #506 (line in Coconut source)

                return (start, min(size, end + 1))  #506 (line in Coconut source)

        if not _coconut_match_check_1:  #507 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #507 (line in Coconut source)
            if TYPE_CHECKING:  #507 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #507 (line in Coconut source)
                _coconut_match_set_name_length = _coconut_sentinel  #507 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_sentinel  #507 (line in Coconut source)
                length = _coconut_sentinel  #507 (line in Coconut source)
                size = _coconut_sentinel  #507 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #507 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #507 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #507 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, ByteRangeSuffix):  #507 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_14, ByteRangeSuffix, 'ByteRangeSuffix', 1)  #507 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_15  #507 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #507 (line in Coconut source)
                        _coconut_match_set_name_length = _coconut_match_temp_16[0]  #507 (line in Coconut source)
                        if not _coconut_match_kwargs:  #507 (line in Coconut source)
                            _coconut_match_check_1 = True  #507 (line in Coconut source)
            if _coconut_match_check_1:  #507 (line in Coconut source)
                length = _coconut_match_set_name_length  #507 (line in Coconut source)
                size = _coconut_match_set_name_size  #507 (line in Coconut source)

                return (max(0, size - length), size)  #507 (line in Coconut source)



        if _coconut_match_check_1 is False:  #502 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _range_of:', _coconut_match_args)  #502 (line in Coconut source)




def _answer_range(header: Maybe[bytes], size: int) -> _FileAnswer:  #510 (line in Coconut source)
    """Only the first of the ranges, if there are several, as Warp does."""  #511 (line in Coconut source)
    _coconut_case_match_to_0 = (bind)(header, parseByteRanges)  #512 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #513 (line in Coconut source)
    if TYPE_CHECKING:  #513 (line in Coconut source)
        _coconut_match_set_name_first = _coconut_sentinel  #513 (line in Coconut source)
        first = _coconut_sentinel  #513 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #513 (line in Coconut source)
        _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  #513 (line in Coconut source)
        if (_coconut_match_temp_17 is not None) and ((not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_temp_17[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17[0], _coconut.list)) or _coconut.isinstance(_coconut_match_temp_17[0], _coconut.abc.Iterable))):  #513 (line in Coconut source)
            _coconut_match_temp_18 = _coconut.list(_coconut_match_temp_17[0])  #513 (line in Coconut source)
            if _coconut.len(_coconut_match_temp_18) >= 1:  #513 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_match_temp_18[0]  #513 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_temp_18[1:]  #513 (line in Coconut source)
                _coconut_case_match_check_0 = True  #513 (line in Coconut source)
    if _coconut_case_match_check_0:  #513 (line in Coconut source)
        first = _coconut_match_set_name_first  #513 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_17[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_17[0], _coconut.str_like_types))):  #513 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just([first, *_]):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #513 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #513 (line in Coconut source)
        start, end = _range_of(first, size)  #514 (line in Coconut source)
        if start >= end:  #515 (line in Coconut source)
            return (requestedRangeNotSatisfiable416, None)  #516 (line in Coconut source)
        return (ok200 if (start, end) == (0, size) else partialContent206, FilePart(start, end - start, size))  #517 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #518 (line in Coconut source)
        return (requestedRangeNotSatisfiable416, None)  #519 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer_range)  #510 (line in Coconut source)


@_coconut_tco  #522 (line in Coconut source)
def _answer_file(req: Request, size: int, modified: int) -> _FileAnswer:  #522 (line in Coconut source)
    """What to send of a file, going by what the client says it has already."""  #523 (line in Coconut source)
    headers = req.requestHeaders  #524 (line in Coconut source)
    has = lambda name: lookup(name, headers) != nothing  #525 (line in Coconut source)
    is_get = req.requestMethod == b"GET"  #526 (line in Coconut source)
    unmodified_since = _seconds_in(hIfUnmodifiedSince, headers)  #527 (line in Coconut source)
    modified_since = _seconds_in(hIfModifiedSince, headers)  #528 (line in Coconut source)
    whole = (ok200, FilePart(0, size, size))  #529 (line in Coconut source)
    if unmodified_since is not None and not has(hIfMatch) and unmodified_since < modified:  #530 (line in Coconut source)
        return (preconditionFailed412, None)  #531 (line in Coconut source)
    if modified_since is not None and not has(hIfNoneMatch) and (is_get or req.requestMethod == b"HEAD") and modified_since >= modified:  #532 (line in Coconut source)
        return (notModified304, None)  #533 (line in Coconut source)
    if not has(hRange) or not is_get or (has(hIfRange) and _seconds_in(hIfRange, headers) != modified):  #534 (line in Coconut source)
        return whole  #535 (line in Coconut source)
    return _coconut_tail_call_of(_answer_range)(lookup(hRange, headers), size)  #536 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer_file)  #522 (line in Coconut source)


def _part_headers(part: FilePart, headers: ResponseHeaders) -> ResponseHeaders:  #539 (line in Coconut source)
    offset, length, size = part  #540 (line in Coconut source)
    others = [*_without((hContentLength, hTransferEncoding, hAcceptRanges), headers), (hAcceptRanges, b"bytes"), (hContentLength, b"%d" % length)]  #541 (line in Coconut source)
    return others if length == size else [*others, (hContentRange, b"bytes %d-%d/%d" % (offset, offset + length - 1, size))]  #542 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_part_headers)  #539 (line in Coconut source)


@_coconut_tco  #545 (line in Coconut source)
def _send_file(turn: _Turn, status: Status, headers: ResponseHeaders, path: str, part: Maybe[FilePart]) -> None:  #545 (line in Coconut source)
    try:  #546 (line in Coconut source)
        stat = _os.stat(path)  #547 (line in Coconut source)
        with open(path, "rb"):  #548 (line in Coconut source)
            pass  #548 (line in Coconut source)
    except OSError:  #549 (line in Coconut source)
        return _coconut_tail_call_of(_send_response)(turn, responseLBS(notFound404, _PLAIN_TEXT, b"File not found"))  #550 (line in Coconut source)
    modified = int(stat.st_mtime)  #551 (line in Coconut source)
    _coconut_case_match_to_1 = part  #552 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #553 (line in Coconut source)
    if TYPE_CHECKING:  #553 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #553 (line in Coconut source)
        _coconut_match_set_name_given = _coconut_sentinel  #553 (line in Coconut source)
        given = _coconut_sentinel  #553 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #553 (line in Coconut source)
        _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  #553 (line in Coconut source)
        if _coconut_match_temp_20 is not None:  #553 (line in Coconut source)
            _coconut_match_set_name_given = _coconut_match_temp_20[0]  #553 (line in Coconut source)
            _coconut_case_match_check_1 = True  #553 (line in Coconut source)
    if _coconut_case_match_check_1:  #553 (line in Coconut source)
        given = _coconut_match_set_name_given  #553 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #553 (line in Coconut source)
        _send_part(turn, status, headers, path, given)  #554 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #555 (line in Coconut source)
        if TYPE_CHECKING:  #555 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #555 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #555 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  #555 (line in Coconut source)
            if _coconut_match_temp_21 is not None:  #555 (line in Coconut source)
                _coconut_case_match_check_1 = True  #555 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #555 (line in Coconut source)
            answer, chosen = (  #557 (line in Coconut source)
                _answer_file(turn.request, stat.st_size, modified) if status == ok200  #558 (line in Coconut source)
                else (status, FilePart(0, stat.st_size, stat.st_size)))  #559 (line in Coconut source)
            dated = _add_header(hLastModified, _http_date(modified), headers)  #561 (line in Coconut source)
            if chosen is not None:  #562 (line in Coconut source)
                return _coconut_tail_call_of(_send_part)(turn, answer, dated, path, chosen)  #563 (line in Coconut source)
            ranged = [(hContentRange, b"bytes */%d" % stat.st_size),] if answer == requestedRangeNotSatisfiable416 else []  #564 (line in Coconut source)
            empty = [] if answer == notModified304 else [(hContentLength, b"0"),]  #565 (line in Coconut source)
            _send_head(turn, answer, [*_without((hContentLength, hTransferEncoding), dated), *ranged, *empty])  #566 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #552 (line in Coconut source)
        if TYPE_CHECKING:  #552 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #552 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Just) or _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #552 (line in Coconut source)
                _coconut.match_already_handled()  #552 (line in Coconut source)
            else:  #552 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #552 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #552 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_file)  #545 (line in Coconut source)


def _send_part(turn: _Turn, status: Status, headers: ResponseHeaders, path: str, part: FilePart) -> None:  #569 (line in Coconut source)
    _send_head(turn, status, _part_headers(part, headers))  #570 (line in Coconut source)
    if _has_body(turn, status):  #571 (line in Coconut source)
        (consume)((map)(turn.send, _pieces_of(path, Just(part))))  #572 (line in Coconut source)


# Connections:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_part)  #569 (line in Coconut source)


@_coconut_tco  #577 (line in Coconut source)
def _tell(settings: Settings, req: Maybe[Request], exc: BaseException) -> Unit:  #577 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(settings.settingsOnException(req, exc))  #578 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tell)  #577 (line in Coconut source)


@_coconut_tco  #581 (line in Coconut source)
def _respond(turn: _Turn, res: Response) -> ResponseReceived:  #581 (line in Coconut source)
    if turn.started:  #582 (line in Coconut source)
        raise RuntimeError("the application responded more than once")  #583 (line in Coconut source)
    _send_response(turn, res)  #584 (line in Coconut source)
    size = (maybe)(nothing, lambda part: Just(part.filePartByteCount), res.part) if (isinstance)(res, ResponseFile) else nothing  #585 (line in Coconut source)
    unIO(turn.settings.settingsLogger(turn.request, responseStatus(res), size))  #586 (line in Coconut source)
    return _coconut_tail_call_of(ResponseReceived)()  #587 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_respond)  #581 (line in Coconut source)


def _refuse(connection: _H.Connection, settings: Settings, err: _H.HttpError) -> None:  #590 (line in Coconut source)
    """Say that what was received isn't a request."""  #591 (line in Coconut source)
    too_large = (isinstance)(err, (_H.LineTooLong, _H.TooManyHeaders))  #592 (line in Coconut source)
    exc = InvalidRequest(str(err) or type(err).__name__)  #593 (line in Coconut source)
    _tell(settings, nothing, exc)  #594 (line in Coconut source)
    status, reason = (requestHeaderFieldsTooLarge431, b"Request Header Fields Too Large") if too_large else (badRequest400, b"Bad Request")  #595 (line in Coconut source)
    head = b"HTTP/1.1 %d %b\r\n" % (status.statusCode, status.statusMessage)  #596 (line in Coconut source)
    connection.set_timeout(settings.settingsTimeout)  #597 (line in Coconut source)
    connection.send(head + _H.render_headers([*_PLAIN_TEXT, (hContentLength, b"%d" % len(reason)), (hConnection, b"close")]) + reason)  #598 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_refuse)  #590 (line in Coconut source)


def _answer(turn: _Turn, app: Application) -> None:  #601 (line in Coconut source)
    """Run the application on a request, dealing with whatever goes wrong."""  #602 (line in Coconut source)
    settings = turn.settings  #603 (line in Coconut source)
    try:  #604 (line in Coconut source)
        unIO(app(turn.request, lambda res: IO(lambda: _respond(turn, res))))  #605 (line in Coconut source)
        if not turn.started:  #606 (line in Coconut source)
            raise RuntimeError("the application didn't respond")  #607 (line in Coconut source)
    except SomeAsyncException:  #608 (line in Coconut source)
        raise  #609 (line in Coconut source)
    except Exception as exc:  #610 (line in Coconut source)
        _tell(settings, Just(turn.request), exc)  #611 (line in Coconut source)
        if turn.started:  #612 (line in Coconut source)
# (it's too late to say so, except by ending early)
            turn.keep = False  # NOQA (a request's state)  #614 (line in Coconut source)
        else:  #615 (line in Coconut source)
            _send_response(turn, settings.settingsOnExceptionResponse(exc))  #616 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer)  #601 (line in Coconut source)


@_coconut_tco  #619 (line in Coconut source)
def _serve_one(connection: _H.Connection, settings: Settings, app: Application, addr: SockAddr, is_secure: bool) -> bool:  #619 (line in Coconut source)
    """Deal with a request, returning whether there can be another."""  #620 (line in Coconut source)
    try:  #621 (line in Coconut source)
        turn = _Turn(connection, settings, addr, is_secure)  #622 (line in Coconut source)
    except _H.ClosedEarly:  #623 (line in Coconut source)
        return False  #624 (line in Coconut source)
    except _H.HttpError as err:  #625 (line in Coconut source)
        _refuse(connection, settings, err)  #626 (line in Coconut source)
        return False  #627 (line in Coconut source)
    _answer(turn, app)  #628 (line in Coconut source)
    if TYPE_CHECKING:  #629 (line in Coconut source)
        return turn.keep and turn.skip_body()  #629 (line in Coconut source)
    else:  #629 (line in Coconut source)
        _coconut_tail_operand_0 = turn.keep  #629 (line in Coconut source)
        if not _coconut_tail_operand_0:  #629 (line in Coconut source)
            return _coconut_tail_operand_0  #629 (line in Coconut source)
        return _coconut_tail_call_of(turn.skip_body)()  #629 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_serve_one)  #619 (line in Coconut source)


def _serve(connection: _H.Connection, settings: Settings, app: Application, addr: SockAddr, is_secure: bool) -> None:  #632 (line in Coconut source)
    try:  #633 (line in Coconut source)
        if is_secure:  #634 (line in Coconut source)
            connection.set_timeout(settings.settingsTimeout)  #635 (line in Coconut source)
            connection.handshake()  #636 (line in Coconut source)
        if unIO(settings.settingsOnOpen(addr)):  #637 (line in Coconut source)
            try:  #638 (line in Coconut source)
                while _serve_one(connection, settings, app, addr, is_secure):  #639 (line in Coconut source)
                    pass  #639 (line in Coconut source)
                connection.finish()  #640 (line in Coconut source)
            finally:  #641 (line in Coconut source)
                unIO(settings.settingsOnClose(addr))  #642 (line in Coconut source)
    except (OSError, _H.HttpError):  #643 (line in Coconut source)
# (the client went away, or stopped sending or receiving)
        pass  #645 (line in Coconut source)
    finally:  #646 (line in Coconut source)
        connection.close()  #647 (line in Coconut source)


# Listening:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_serve)  #632 (line in Coconut source)


class _Live():  #652 (line in Coconut source)
    """How many connections there are."""  #653 (line in Coconut source)
    __slots__ = ("_count", "_lock")  #654 (line in Coconut source)

    def __init__(self) -> None:  #656 (line in Coconut source)
        self._count = 0  # NOQA (how many there are)  #657 (line in Coconut source)
        self._lock = _threading.Lock()  # NOQA (which the count needs)  #658 (line in Coconut source)


    def _add(self, n: int) -> None:  #660 (line in Coconut source)
        with self._lock:  #661 (line in Coconut source)
            self._count += n  # NOQA (how many there are)  #662 (line in Coconut source)


    def running(self, func: _coconut.typing.Callable[[], None]) -> None:  #664 (line in Coconut source)
        _masked(lambda: self._add(1))  #665 (line in Coconut source)
        try:  #666 (line in Coconut source)
            func()  #667 (line in Coconut source)
        finally:  #668 (line in Coconut source)
            _masked(lambda: self._add(-1))  #669 (line in Coconut source)


    def wait(self, seconds: float) -> None:  #671 (line in Coconut source)
        deadline = _time.monotonic() + seconds  #672 (line in Coconut source)
        _masked(lambda: _wait_until(  #673 (line in Coconut source)
            lambda: _time.sleep(0.01), lambda: not self._count or _time.monotonic() > deadline, lambda: RuntimeError("no connections")))  #674 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #673 (line in Coconut source)

@_coconut_tco  #678 (line in Coconut source)
def _address(addr: T.Any) -> SockAddr:  #678 (line in Coconut source)
    if (isinstance)(addr, tuple):  #678 (line in Coconut source)
        return _coconut_tail_call_of(SockAddr)(addr[0], addr[1])  #678 (line in Coconut source)
    return _coconut_tail_call_of(SockAddr)(str(addr), 0)  #678 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_address)  #678 (line in Coconut source)


def _bind(settings: Settings) -> T.Any:  #681 (line in Coconut source)
    host = {"*": "0.0.0.0", "*4": "0.0.0.0", "!4": "0.0.0.0", "*6": "::", "!6": "::"}.get(settings.settingsHost, settings.settingsHost)  #682 (line in Coconut source)
    found = _socket.getaddrinfo(host, settings.settingsPort, type=_socket.SOCK_STREAM, flags=_socket.AI_PASSIVE)  #683 (line in Coconut source)
    family, kind, protocol, _name, addr = found[0]  #684 (line in Coconut source)
    sock = _socket.socket(family, kind, protocol)  #685 (line in Coconut source)
    try:  #686 (line in Coconut source)
        sock.setsockopt(_socket.SOL_SOCKET, _socket.SO_REUSEADDR, 1)  #687 (line in Coconut source)
        sock.bind(addr)  #688 (line in Coconut source)
        sock.listen(2048)  #689 (line in Coconut source)
    except BaseException:  #690 (line in Coconut source)
        sock.close()  #691 (line in Coconut source)
        raise  #692 (line in Coconut source)
    return sock  #693 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bind)  #681 (line in Coconut source)


def _accept(sock: T.Any) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, T.Any])]:  #696 (line in Coconut source)
    """A connection, if one comes soon."""  #697 (line in Coconut source)
    _interruptible_point()  #698 (line in Coconut source)
    if not _H._is_ready(sock, False, 0.05):  #699 (line in Coconut source)
        return None  #700 (line in Coconut source)
    try:  #701 (line in Coconut source)
        return sock.accept()  #702 (line in Coconut source)
    except (BlockingIOError, ConnectionError):  #703 (line in Coconut source)
        return None  #704 (line in Coconut source)
    except OSError as err:  #705 (line in Coconut source)
# (such as having too many files open, which might not last)
        print("Network.Wai.Handler.Warp: {_coconut_format_0}".format(_coconut_format_0=(err)), file=_sys.stderr)  #707 (line in Coconut source)
        _time.sleep(0.1)  #708 (line in Coconut source)
        return None  #709 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_accept)  #696 (line in Coconut source)


if TYPE_CHECKING:  #712 (line in Coconut source)
    _Wrap: _coconut.typing.TypeAlias = '_coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, bool])]'  #712 (line in Coconut source)
else:  #712 (line in Coconut source)
    _Wrap = _coconut_type_alias('_Wrap', '_coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, bool])]', _coconut.globals())  #712 (line in Coconut source)



def _listen(settings: Settings, sock: T.Any, wrap: _Wrap, app: Application) -> None:  #715 (line in Coconut source)
    """Accept connections until it's told to stop."""  #716 (line in Coconut source)
    stopping = _threading.Event()  #717 (line in Coconut source)
    live = _Live()  #718 (line in Coconut source)
    sock.setblocking(False)  #719 (line in Coconut source)
    unIO(settings.settingsInstallShutdownHandler(IO(lambda: (() if (__coconut_none_coalesce_2__ := stopping.set()) is None else __coconut_none_coalesce_2__))))  #720 (line in Coconut source)
    unIO(settings.settingsBeforeMainLoop)  #721 (line in Coconut source)
    def start(client: T.Any, addr: SockAddr) -> None:  #722 (line in Coconut source)
        def serve() -> None:  #723 (line in Coconut source)
            wrapped, is_secure = wrap(client)  #724 (line in Coconut source)
            _serve(_H.Connection(wrapped), settings, app, addr, is_secure)  #725 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(serve)  #723 (line in Coconut source)


        client.setsockopt(_socket.IPPROTO_TCP, _socket.TCP_NODELAY, 1) if client.family != getattr(_socket, "AF_UNIX", None) else None  #726 (line in Coconut source)
        unIO(forkIO(IO(lambda: live.running(serve))))  #727 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(start, None, {"T": lambda: T, "SockAddr": lambda: SockAddr})  #722 (line in Coconut source)


    while not stopping.is_set():  #728 (line in Coconut source)
        (None if (__coconut_none_coalesce_3__ := _accept(sock)) is None else _coconut_star_pipe(__coconut_none_coalesce_3__, lambda client, addr: start(client, _address(addr))))  #729 (line in Coconut source)
    sock.close()  #730 (line in Coconut source)
    live.wait(maybe(float("inf"), float, settings.settingsGracefulShutdownTimeout))  #731 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_listen)  #715 (line in Coconut source)


@_coconut_tco  #734 (line in Coconut source)
def _run_with(settings: Settings, sock: T.Any, wrap: _Wrap, app: Application) -> IO[Unit]:  #734 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (() if (__coconut_none_coalesce_4__ := _listen(settings, sock, wrap, app)) is None else __coconut_none_coalesce_4__))  #735 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_with)  #734 (line in Coconut source)


_no_tls: _Wrap = lambda sock: (sock, False)  #738 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #738 (line in Coconut source)


@_coconut_tco  #741 (line in Coconut source)
def runSettingsSocket(settings: Settings, sock: T.Any, app: Application) -> IO[Unit]:  #741 (line in Coconut source)
    """
    runSettingsSocket :: Settings -> Socket -> Application -> IO ()
    -- on a socket (Python's) that's listening already
    """  #745 (line in Coconut source)
    return _coconut_tail_call_of(_run_with)(settings, sock, _no_tls, app)  #746 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSettingsSocket)  #741 (line in Coconut source)


def _listening(settings: Settings) -> _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], IO[Unit]]], IO[Unit]]:  #749 (line in Coconut source)
    return _coconut_lambda_partial(bracket, IO(lambda: _bind(settings)), lambda sock: IO(lambda: (() if (__coconut_none_coalesce_5__ := sock.close()) is None else __coconut_none_coalesce_5__)))  #750 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_listening)  #749 (line in Coconut source)


@_coconut_tco  #753 (line in Coconut source)
def runSettings(settings: Settings, app: Application) -> IO[Unit]:  #753 (line in Coconut source)
    """
    runSettings :: Settings -> Application -> IO ()
    """  #756 (line in Coconut source)
    return _coconut_tail_call_of(_listening(settings))(lambda sock: runSettingsSocket(settings, sock, app))  #757 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSettings)  #753 (line in Coconut source)


@_coconut_tco  #760 (line in Coconut source)
def run(port: Port, app: Application) -> IO[Unit]:  #760 (line in Coconut source)
    """
    run :: Port -> Application -> IO ()
    -- until the program's interrupted, or this thread's killed
    """  #764 (line in Coconut source)
    return _coconut_tail_call_of(runSettings)(setPort(port, defaultSettings), app)  #765 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #760 (line in Coconut source)


@_coconut_tco  #768 (line in Coconut source)
def runEnv(port: Port, app: Application) -> IO[Unit]:  #768 (line in Coconut source)
    """
    runEnv :: Port -> Application -> IO ()
    -- on the port that the PORT environment variable says, if there is one
    """  #772 (line in Coconut source)
    return _coconut_tail_call_of((bind))(IO(lambda: int(_os.environ.get("PORT", port))), _coconut_complex_partial(run, {1: app}, 2, ()))  #773 (line in Coconut source)


# For tests:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runEnv)  #768 (line in Coconut source)


@_coconut_tco  #778 (line in Coconut source)
def openFreePort() -> IO[(_coconut.typing.Tuple[Port, T.Any])]:  #778 (line in Coconut source)
    """
    openFreePort :: IO (Port, Socket)
    -- a socket, for this computer only, and the port that it's listening on
    """  #782 (line in Coconut source)
    return _coconut_tail_call_of((bind))(IO(lambda: _bind(defaultSettings._replace(settingsHost="127.0.0.1", settingsPort=0))),  #783 (line in Coconut source)
        (lambda sock: IO.__pure__((sock.getsockname()[1], sock))))  #784 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openFreePort)  #778 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #788 (line in Coconut source)

@_coconut_tco  #788 (line in Coconut source)
def withApplicationSettings(settings: Settings, make_app: IO[Application], action: _coconut.typing.Callable[[Port], IO[_coconut_typevar_A_0]]) -> IO[_coconut_typevar_A_0]:  #788 (line in Coconut source)
    """
    withApplicationSettings :: Settings -> IO Application -> (Port -> IO a) -> IO a
    """  #791 (line in Coconut source)
    return _coconut_tail_call_of(T.cast)(IO[_coconut_typevar_A_0], (bind)(make_app, _coconut_complex_partial(_serving, {0: settings, 2: action}, 3, ())))  #792 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withApplicationSettings)  #788 (line in Coconut source)


@_coconut_tco  #795 (line in Coconut source)
def _serving(settings: Settings, app: Application, action: _coconut.typing.Callable[[Port], IO[T.Any]]) -> IO[T.Any]:  #795 (line in Coconut source)
    @_coconut_tco  #796 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #796 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #796 (line in Coconut source)
        _coconut_match_check_2 = False  #796 (line in Coconut source)
        if TYPE_CHECKING:  #796 (line in Coconut source)
            _coconut_match_set_name_port = _coconut_sentinel  #796 (line in Coconut source)
            _coconut_match_set_name_sock = _coconut_sentinel  #796 (line in Coconut source)
            port = _coconut_sentinel  #796 (line in Coconut source)
            sock = _coconut_sentinel  #796 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #798 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #796 (line in Coconut source)
        if _coconut_match_args_len == 1:  #796 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_args[0]  #796 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_22) == 2):  #796 (line in Coconut source)
                _coconut_match_set_name_port = _coconut_match_temp_22[0]  #796 (line in Coconut source)
                _coconut_match_set_name_sock = _coconut_match_temp_22[1]  #796 (line in Coconut source)
                if not _coconut_match_kwargs:  #796 (line in Coconut source)
                    _coconut_match_check_2 = True  #796 (line in Coconut source)
        if _coconut_match_check_2:  #796 (line in Coconut source)
            port = _coconut_match_set_name_port  #796 (line in Coconut source)
            sock = _coconut_match_set_name_sock  #796 (line in Coconut source)
        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #796 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'openFreePort() `bind` (def ((port, sock)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #796 (line in Coconut source)
        if _coconut_match_check_2 is False:  #796 (line in Coconut source)
            raise _coconut_FunctionMatchError('openFreePort() `bind` (def ((port, sock)) => (', _coconut_match_args)  #796 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(lambda thread: (port, thread), forkIO(runSettingsSocket(settings, sock, app)))  #798 (line in Coconut source)

    if TYPE_CHECKING:  #796 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(killThread(thread)) for [_coconut_wildcard, thread] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #800 (line in Coconut source)
    else:  #796 (line in Coconut source)
        @_coconut_tco  #796 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #796 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #796 (line in Coconut source)
            _coconut_match_check_3 = False  #796 (line in Coconut source)
            if TYPE_CHECKING:  #796 (line in Coconut source)
                _coconut_match_set_name_thread = _coconut_sentinel  #796 (line in Coconut source)
                thread = _coconut_sentinel  #796 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #800 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #796 (line in Coconut source)
            if _coconut_match_args_len == 1:  #796 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #796 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_23) == 2):  #796 (line in Coconut source)
                    _coconut_match_set_name_thread = _coconut_match_temp_23[1]  #796 (line in Coconut source)
                    if not _coconut_match_kwargs:  #796 (line in Coconut source)
                        _coconut_match_check_3 = True  #796 (line in Coconut source)
            if _coconut_match_check_3:  #796 (line in Coconut source)
                thread = _coconut_match_set_name_thread  #796 (line in Coconut source)
            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #796 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((_, thread)) => killThread(thread)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #796 (line in Coconut source)
            if _coconut_match_check_3 is False:  #796 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def ((_, thread)) => killThread(thread)),', _coconut_match_args)  #796 (line in Coconut source)
            return _coconut_tail_call_of(killThread)(thread)  #800 (line in Coconut source)

    if TYPE_CHECKING:  #796 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(action(port)) for [port, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #801 (line in Coconut source)
    else:  #796 (line in Coconut source)
        @_coconut_tco  #796 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #796 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #796 (line in Coconut source)
            _coconut_match_check_4 = False  #796 (line in Coconut source)
            if TYPE_CHECKING:  #796 (line in Coconut source)
                _coconut_match_set_name_port = _coconut_sentinel  #796 (line in Coconut source)
                port = _coconut_sentinel  #796 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #801 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #796 (line in Coconut source)
            if _coconut_match_args_len == 1:  #796 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #796 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_24) == 2):  #796 (line in Coconut source)
                    _coconut_match_set_name_port = _coconut_match_temp_24[0]  #796 (line in Coconut source)
                    if not _coconut_match_kwargs:  #796 (line in Coconut source)
                        _coconut_match_check_4 = True  #796 (line in Coconut source)
            if _coconut_match_check_4:  #796 (line in Coconut source)
                port = _coconut_match_set_name_port  #796 (line in Coconut source)
            if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #796 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((port, _)) => action(port)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #796 (line in Coconut source)
            if _coconut_match_check_4 is False:  #796 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def ((port, _)) => action(port)),', _coconut_match_args)  #796 (line in Coconut source)
            return _coconut_tail_call_of(action)(port)  #801 (line in Coconut source)

    return _coconut_tail_call_of(bracket)(  #796 (line in Coconut source)
        (bind)  #797 (line in Coconut source)
        (  #796 (line in Coconut source)
        openFreePort(), (_coconut_lambda_0)),  #797 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(killThread(thread)) for [_coconut_wildcard, thread] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)),  #800 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(action(port)) for [port, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)))  #801 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_serving)  #795 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #805 (line in Coconut source)

@_coconut_tco  #805 (line in Coconut source)
def withApplication(make_app: IO[Application], action: _coconut.typing.Callable[[Port], IO[_coconut_typevar_A_1]]) -> IO[_coconut_typevar_A_1]:  #805 (line in Coconut source)
    """
    withApplication :: IO Application -> (Port -> IO a) -> IO a
    -- runs the action with a server for the application on a free port
    """  #809 (line in Coconut source)
    return _coconut_tail_call_of(withApplicationSettings)(defaultSettings, make_app, action)  #810 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withApplication)  #805 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #813 (line in Coconut source)

@_coconut_tco  #813 (line in Coconut source)
def testWithApplicationSettings(settings: Settings, make_app: IO[Application], action: _coconut.typing.Callable[[Port], IO[_coconut_typevar_A_2]]) -> IO[_coconut_typevar_A_2]:  #813 (line in Coconut source)
    """
    testWithApplicationSettings :: Settings -> IO Application -> (Port -> IO a) -> IO a
    """  #816 (line in Coconut source)
    return _coconut_tail_call_of(T.cast)(IO[_coconut_typevar_A_2], (bind)(myThreadId, (lambda caller: withApplicationSettings(_throwing_to(caller, settings), make_app, action))))  #817 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testWithApplicationSettings)  #813 (line in Coconut source)


@_coconut_tco  #820 (line in Coconut source)
def _throwing_to(caller: ThreadId, settings: Settings) -> Settings:  #820 (line in Coconut source)
    return _coconut_tail_call_of((setOnException))(  #821 (line in Coconut source)
        lambda _req, exc: throwTo(caller, exc) if defaultShouldDisplayException(exc) else IO.__pure__(()), settings)  #822 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throwing_to)  #820 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #826 (line in Coconut source)

@_coconut_tco  #826 (line in Coconut source)
def testWithApplication(make_app: IO[Application], action: _coconut.typing.Callable[[Port], IO[_coconut_typevar_A_3]]) -> IO[_coconut_typevar_A_3]:  #826 (line in Coconut source)
    """
    testWithApplication :: IO Application -> (Port -> IO a) -> IO a
    -- withApplication, for tests: what the application throws, this does too
    """  #830 (line in Coconut source)
    return _coconut_tail_call_of(testWithApplicationSettings)(defaultSettings, make_app, action)  #831 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testWithApplication)  #826 (line in Coconut source)


__all__ = [  #834 (line in Coconut source)
    "Port",  #835 (line in Coconut source)
    "HostPreference",  #836 (line in Coconut source)
    "warpVersion",  #837 (line in Coconut source)
    "InvalidRequest",  #838 (line in Coconut source)
    "defaultShouldDisplayException",  #839 (line in Coconut source)
    "defaultOnException",  #840 (line in Coconut source)
    "defaultOnExceptionResponse",  #841 (line in Coconut source)
    "exceptionResponseForDebug",  #842 (line in Coconut source)
    "Settings",  #843 (line in Coconut source)
    "defaultSettings",  #844 (line in Coconut source)
    "setPort",  #845 (line in Coconut source)
    "setHost",  #846 (line in Coconut source)
    "setOnException",  #847 (line in Coconut source)
    "setOnExceptionResponse",  #848 (line in Coconut source)
    "setOnOpen",  #849 (line in Coconut source)
    "setOnClose",  #850 (line in Coconut source)
    "setTimeout",  #851 (line in Coconut source)
    "setBeforeMainLoop",  #852 (line in Coconut source)
    "setNoParsePath",  #853 (line in Coconut source)
    "setInstallShutdownHandler",  #854 (line in Coconut source)
    "setGracefulShutdownTimeout",  #855 (line in Coconut source)
    "setServerName",  #856 (line in Coconut source)
    "setMaximumBodyFlush",  #857 (line in Coconut source)
    "setLogger",  #858 (line in Coconut source)
    "setAltSvc",  #859 (line in Coconut source)
    "getPort",  #860 (line in Coconut source)
    "getHost",  #861 (line in Coconut source)
    "runSettingsSocket",  #862 (line in Coconut source)
    "runSettings",  #863 (line in Coconut source)
    "run",  #864 (line in Coconut source)
    "runEnv",  #865 (line in Coconut source)
    "openFreePort",  #866 (line in Coconut source)
    "withApplicationSettings",  #867 (line in Coconut source)
    "withApplication",  #868 (line in Coconut source)
    "testWithApplicationSettings",  #869 (line in Coconut source)
    "testWithApplication"]  #870 (line in Coconut source)
