#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc247540c

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Network/Wai/Handler/Warp.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wai.Handler.Warp (the warp package): a server for the applications of
Network.Wai, with a thread for each connection.

    run(8080, app) |> unIO          # until it's interrupted

    settings = (
        defaultSettings
        |> setPort$(8080)
        |> setHost$("127.0.0.1")
        |> setBeforeMainLoop$(putStrLn("Ready!"))
    )
    runSettings(settings, app) |> unIO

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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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

if TYPE_CHECKING:
    _coconut_recursive_func_0 = None  # type: _coconut.typing.Any


import email.utils as _email  #27 (line in Coconut source)
import os as _os  #28 (line in Coconut source)
import socket as _socket  #29 (line in Coconut source)
import threading as _threading  #30 (line in Coconut source)
import time as _time  #31 (line in Coconut source)
import traceback as _traceback  #32 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    import typing as T  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    try:  #33 (line in Coconut source)
        T = _coconut.typing  #33 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #33 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #33 (line in Coconut source)

from prelude.base.classes import bind  #35 (line in Coconut source)
from prelude.base.classes import fmap  #35 (line in Coconut source)
from prelude.base.do_notation import do  #36 (line in Coconut source)
from prelude.base.io import IO  #37 (line in Coconut source)
from prelude.base.io import unIO  #37 (line in Coconut source)
from prelude.base.masking import _masked  #38 (line in Coconut source)
from prelude.base.masking import _wait_until  #38 (line in Coconut source)
from prelude.base.types import Just  #39 (line in Coconut source)
from prelude.base.types import Maybe  #39 (line in Coconut source)
from prelude.base.types import Nothing  #39 (line in Coconut source)
from prelude.base.types import Unit  #39 (line in Coconut source)
from prelude.base.types import maybe  #39 (line in Coconut source)
from prelude.base.types import nothing  #39 (line in Coconut source)
import prelude.base.http1 as _H  #40 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #41 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #41 (line in Coconut source)
from prelude.Control.Concurrent import myThreadId  #41 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #42 (line in Coconut source)
from prelude.Control.Concurrent.MVar import swapMVar  #42 (line in Coconut source)
from prelude.Control.Concurrent.MVar import withMVar  #42 (line in Coconut source)
from prelude.Control.Exception import SomeAsyncException  #43 (line in Coconut source)
from prelude.Control.Exception import bracket  #43 (line in Coconut source)
from prelude.Control.Exception import finally_  #43 (line in Coconut source)
from prelude.Control.Exception import throwTo  #43 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder  #44 (line in Coconut source)
from prelude.Data.ByteString.Builder import toLazyByteString  #44 (line in Coconut source)
from prelude.Data.List import lookup  #45 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import ByteRange  #46 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import ByteRangeFrom  #46 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import ByteRangeFromTo  #46 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import ByteRangeSuffix  #46 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #46 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import ResponseHeaders  #46 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hAcceptRanges  #46 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hConnection  #46 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentLength  #46 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentRange  #46 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentType  #46 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hDate  #46 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hIfMatch  #46 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hIfModifiedSince  #46 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hIfNoneMatch  #46 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hIfRange  #46 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hIfUnmodifiedSince  #46 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hLastModified  #46 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hRange  #46 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hServer  #46 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hTransferEncoding  #46 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import parseByteRanges  #46 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import Status  #70 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import badRequest400  #70 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import internalServerError500  #70 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import notFound404  #70 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import notModified304  #70 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import ok200  #70 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import partialContent206  #70 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import preconditionFailed412  #70 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import requestHeaderFieldsTooLarge431  #70 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import requestedRangeNotSatisfiable416  #70 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import decodePathSegments  #82 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import extractPath  #82 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import parseQuery  #82 (line in Coconut source)
from prelude.Network.HTTP.Types.Version import HttpVersion  #83 (line in Coconut source)
from prelude.Network.HTTP.Types.Version import http10  #83 (line in Coconut source)
from prelude.Network.HTTP.Types.Version import http11  #83 (line in Coconut source)
from prelude.Network.Wai import Application  #84 (line in Coconut source)
from prelude.Network.Wai import ChunkedBody  #84 (line in Coconut source)
from prelude.Network.Wai import FilePart  #84 (line in Coconut source)
from prelude.Network.Wai import KnownLength  #84 (line in Coconut source)
from prelude.Network.Wai import Request  #84 (line in Coconut source)
from prelude.Network.Wai import Response  #84 (line in Coconut source)
from prelude.Network.Wai import ResponseBuilder  #84 (line in Coconut source)
from prelude.Network.Wai import ResponseFile  #84 (line in Coconut source)
from prelude.Network.Wai import ResponseRaw  #84 (line in Coconut source)
from prelude.Network.Wai import ResponseReceived  #84 (line in Coconut source)
from prelude.Network.Wai import ResponseStream  #84 (line in Coconut source)
from prelude.Network.Wai import SockAddr  #84 (line in Coconut source)
from prelude.Network.Wai import StreamingBody  #84 (line in Coconut source)
from prelude.Network.Wai import responseLBS  #84 (line in Coconut source)
from prelude.Network.Wai import responseStatus  #84 (line in Coconut source)
from prelude.Network.Wai.Internal import _pieces_of  #101 (line in Coconut source)
from prelude.System.IO import hPutStr  #102 (line in Coconut source)
from prelude.System.IO import stderr  #102 (line in Coconut source)


#: type Port = Int
if TYPE_CHECKING:  #106 (line in Coconut source)
    Port = _coconut.TypeAliasType("Port", 'int')  # type: _coconut.typing.TypeAlias  #106 (line in Coconut source)
else:  #106 (line in Coconut source)
    Port = _coconut_type_alias('Port', 'int', _coconut.globals())  #106 (line in Coconut source)

#: type HostPreference
#: -- a host or an address, or "*" or "*4" for any IPv4 one, or "*6" for any
#: --  IPv6 one
if TYPE_CHECKING:  #110 (line in Coconut source)
    HostPreference = _coconut.TypeAliasType("HostPreference", 'str')  # type: _coconut.typing.TypeAlias  #110 (line in Coconut source)
else:  #110 (line in Coconut source)
    HostPreference = _coconut_type_alias('HostPreference', 'str', _coconut.globals())  #110 (line in Coconut source)


#: warpVersion :: String
warpVersion: str = "3.4.7"  #113 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #113 (line in Coconut source)


class InvalidRequest(Exception):  #116 (line in Coconut source)
    """
    data InvalidRequest = NotEnoughLines [String] | BadFirstLine String | NonHttp | IncompleteHeaders | OverLargeHeader | ...
    -- what was received isn't a request, for the reason that it's given
    """  #120 (line in Coconut source)


# Settings:


def defaultShouldDisplayException(exc: BaseException) -> bool:  #126 (line in Coconut source)
    """
    defaultShouldDisplayException :: SomeException -> Bool
    -- not if it only says that the client went away, or sent something
    --  that isn't a request
    """  #131 (line in Coconut source)
    return not (isinstance)(exc, (  #132 (line in Coconut source)
        SomeAsyncException, InvalidRequest, ConnectionError, TimeoutError))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultShouldDisplayException)  #126 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def defaultOnException(req: Maybe[Request], exc: BaseException) -> IO[Unit]:  #137 (line in Coconut source)
    """
    defaultOnException :: Maybe Request -> SomeException -> IO ()
    -- prints it, with where it's from, to stderr
    """  #141 (line in Coconut source)
    if (defaultShouldDisplayException(exc)):  #143 (line in Coconut source)
        return _coconut_tail_call_of(hPutStr)(stderr, "".join(_traceback.format_exception(type(exc), exc, exc.__traceback__)))  #142 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(())  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultOnException)  #137 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def defaultOnExceptionResponse(exc: BaseException) -> Response:  #147 (line in Coconut source)
    """
    defaultOnExceptionResponse :: SomeException -> Response
    -- which doesn't say what went wrong, as that could be a secret
    """  #151 (line in Coconut source)
    if (_coconut.isinstance)(exc, InvalidRequest):  #152 (line in Coconut source)
        return _coconut_tail_call_of(responseLBS)(badRequest400, _PLAIN_TEXT, b"Bad Request")  #152 (line in Coconut source)
    return _coconut_tail_call_of(responseLBS)(internalServerError500, _PLAIN_TEXT, b"Something went wrong")  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultOnExceptionResponse)  #147 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def exceptionResponseForDebug(exc: BaseException) -> Response:  #157 (line in Coconut source)
    """
    exceptionResponseForDebug :: SomeException -> Response
    -- which does say
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(responseLBS)(  #162 (line in Coconut source)
        internalServerError500,  #163 (line in Coconut source)
        _PLAIN_TEXT,  #164 (line in Coconut source)
        f"Exception: {type(exc).__name__}: {exc}".encode())  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exceptionResponseForDebug)  #157 (line in Coconut source)


_PLAIN_TEXT: _coconut.typing.Sequence[Header] = [(hContentType, b"text/plain; charset=utf-8"),]  #169 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #169 (line in Coconut source)


class Settings(_coconut.NamedTuple("Settings", [("settingsPort", 'Port'), ("settingsHost", 'HostPreference'), ("settingsOnException", '_coconut.typing.Callable[[Maybe[Request], BaseException], IO[Unit]]'), ("settingsOnExceptionResponse", '_coconut.typing.Callable[[BaseException], Response]'), ("settingsOnOpen", '_coconut.typing.Callable[[SockAddr], IO[bool]]'), ("settingsOnClose", '_coconut.typing.Callable[[SockAddr], IO[Unit]]'), ("settingsTimeout", 'int'), ("settingsBeforeMainLoop", 'IO[T.Any]'), ("settingsNoParsePath", 'bool'), ("settingsInstallShutdownHandler", '_coconut.typing.Callable[[IO[Unit]], IO[T.Any]]'), ("settingsServerName", 'bytes'), ("settingsMaximumBodyFlush", 'Maybe[int]'), ("settingsLogger", '_coconut.typing.Callable[[Request, Status, Maybe[int]], IO[T.Any]]'), ("settingsGracefulShutdownTimeout", 'Maybe[int]'), ("settingsAltSvc", 'Maybe[bytes]')])):  #172 (line in Coconut source)
    """
    data Settings
    -- see defaultSettings, and the functions that change one: setPort, ...
    """  #196 (line in Coconut source)

    __slots__ = ()  #172 (line in Coconut source)
    _coconut_is_data = True  #172 (line in Coconut source)
    __match_args__ = ('settingsPort', 'settingsHost', 'settingsOnException', 'settingsOnExceptionResponse', 'settingsOnOpen', 'settingsOnClose', 'settingsTimeout', 'settingsBeforeMainLoop', 'settingsNoParsePath', 'settingsInstallShutdownHandler', 'settingsServerName', 'settingsMaximumBodyFlush', 'settingsLogger', 'settingsGracefulShutdownTimeout', 'settingsAltSvc')  #172 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #172 (line in Coconut source)
    def __eq__(self, other):  #172 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #172 (line in Coconut source)
    def __hash__(self):  #172 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #172 (line in Coconut source)
    if not TYPE_CHECKING:  #172 (line in Coconut source)
        settingsPort: Port  #172 (line in Coconut source)
        settingsHost: HostPreference  #172 (line in Coconut source)
        settingsOnException: _coconut.typing.Callable[[Maybe[Request], BaseException], IO[Unit]]  #172 (line in Coconut source)
        settingsOnExceptionResponse: _coconut.typing.Callable[[BaseException], Response]  #172 (line in Coconut source)
        settingsOnOpen: _coconut.typing.Callable[[SockAddr], IO[bool]]  #172 (line in Coconut source)
        settingsOnClose: _coconut.typing.Callable[[SockAddr], IO[Unit]]  #172 (line in Coconut source)
        settingsTimeout: int  #172 (line in Coconut source)
        settingsBeforeMainLoop: IO[T.Any]  #172 (line in Coconut source)
        settingsNoParsePath: bool  #172 (line in Coconut source)
        settingsInstallShutdownHandler: _coconut.typing.Callable[[IO[Unit]], IO[T.Any]]  #172 (line in Coconut source)
        settingsServerName: bytes  #172 (line in Coconut source)
        settingsMaximumBodyFlush: Maybe[int]  #172 (line in Coconut source)
        settingsLogger: _coconut.typing.Callable[[Request, Status, Maybe[int]], IO[T.Any]]  #172 (line in Coconut source)
        settingsGracefulShutdownTimeout: Maybe[int]  #172 (line in Coconut source)
        settingsAltSvc: Maybe[bytes]  #172 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #172 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #172 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #172 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #172 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (settingsPort, settingsHost, settingsOnException, settingsOnExceptionResponse, settingsOnOpen, settingsOnClose, settingsTimeout, settingsBeforeMainLoop, settingsNoParsePath, settingsInstallShutdownHandler, settingsServerName, settingsMaximumBodyFlush, settingsLogger, settingsGracefulShutdownTimeout, settingsAltSvc,) = _coconut.data_field_getters(15)  #172 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #172 (line in Coconut source)
    def __new__(cls,  #172 (line in Coconut source)
        settingsPort: Port=3000,  #173 (line in Coconut source)
        settingsHost: HostPreference="*4",  #174 (line in Coconut source)
        settingsOnException: _coconut.typing.Callable[[Maybe[Request], BaseException], IO[  #175 (line in Coconut source)
            Unit]  #176 (line in Coconut source)
        ]=defaultOnException,  #177 (line in Coconut source)
        settingsOnExceptionResponse: _coconut.typing.Callable[[BaseException], Response]=defaultOnExceptionResponse,  #178 (line in Coconut source)
        settingsOnOpen: _coconut.typing.Callable[[SockAddr], IO[bool]]=const(IO.__pure__(True)),  #179 (line in Coconut source)
        settingsOnClose: _coconut.typing.Callable[[SockAddr], IO[Unit]]=const(IO.__pure__(())),  #180 (line in Coconut source)
        settingsTimeout: int=30,  #181 (line in Coconut source)
        settingsBeforeMainLoop: IO[T.Any]=IO.__pure__(()),  #182 (line in Coconut source)
        settingsNoParsePath: bool=False,  #183 (line in Coconut source)
        settingsInstallShutdownHandler: _coconut.typing.Callable[[IO[Unit]], IO[T.Any]]=const(IO.__pure__(())),  #184 (line in Coconut source)
        settingsServerName: bytes=b"Warp/" + warpVersion.encode(),  #185 (line in Coconut source)
        settingsMaximumBodyFlush: Maybe[int]=Just(8192),  #186 (line in Coconut source)
        settingsLogger: _coconut.typing.Callable[[Request, Status, Maybe[int]], IO[  #187 (line in Coconut source)
            T.Any]]=  #188 (line in Coconut source)
        lambda _, _status, _size: IO.__pure__(()),  #189 (line in Coconut source)
        settingsGracefulShutdownTimeout: Maybe[int]=nothing,  #190 (line in Coconut source)
        settingsAltSvc: Maybe[bytes]=nothing):  #191 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (settingsPort, settingsHost, settingsOnException, settingsOnExceptionResponse, settingsOnOpen, settingsOnClose, settingsTimeout, settingsBeforeMainLoop, settingsNoParsePath, settingsInstallShutdownHandler, settingsServerName, settingsMaximumBodyFlush, settingsLogger, settingsGracefulShutdownTimeout, settingsAltSvc))  #172 (line in Coconut source)
    if not TYPE_CHECKING:  #172 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11], 12: __new__.__defaults__[12], 13: __new__.__defaults__[13], 14: __new__.__defaults__[14]}  #172 (line in Coconut source)
        _field_defaults = {"settingsPort": __new__.__defaults__[0], "settingsHost": __new__.__defaults__[1], "settingsOnException": __new__.__defaults__[2], "settingsOnExceptionResponse": __new__.__defaults__[3], "settingsOnOpen": __new__.__defaults__[4], "settingsOnClose": __new__.__defaults__[5], "settingsTimeout": __new__.__defaults__[6], "settingsBeforeMainLoop": __new__.__defaults__[7], "settingsNoParsePath": __new__.__defaults__[8], "settingsInstallShutdownHandler": __new__.__defaults__[9], "settingsServerName": __new__.__defaults__[10], "settingsMaximumBodyFlush": __new__.__defaults__[11], "settingsLogger": __new__.__defaults__[12], "settingsGracefulShutdownTimeout": __new__.__defaults__[13], "settingsAltSvc": __new__.__defaults__[14]}  #172 (line in Coconut source)

    def __repr__(self) -> str:  #198 (line in Coconut source)
        return f"<Settings {self.settingsHost}:{self.settingsPort}>"  #198 (line in Coconut source)


    #: defaultSettings :: Settings

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('settingsPort', 'settingsHost', 'settingsOnException', 'settingsOnExceptionResponse', 'settingsOnOpen', 'settingsOnClose', 'settingsTimeout', 'settingsBeforeMainLoop', 'settingsNoParsePath', 'settingsInstallShutdownHandler', 'settingsServerName', 'settingsMaximumBodyFlush', 'settingsLogger', 'settingsGracefulShutdownTimeout', 'settingsAltSvc'))  #198 (line in Coconut source)

defaultSettings: Settings = Settings()  #202 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #202 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def setPort(port: Port, settings: Settings) -> Settings:  #205 (line in Coconut source)
    """
    setPort :: Port -> Settings -> Settings
    -- 3000 by default
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsPort=port)  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setPort)  #205 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def setHost(host: HostPreference, settings: Settings) -> Settings:  #213 (line in Coconut source)
    """
    setHost :: HostPreference -> Settings -> Settings
    -- which addresses to listen on: "*4", the default, is all of them, and
    --  "127.0.0.1" is only for this computer
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsHost=host)  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setHost)  #213 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def setOnException(  #222 (line in Coconut source)
    handler: _coconut.typing.Callable[[Maybe[Request], BaseException], IO[Unit]],  #223 (line in Coconut source)
    settings: Settings  #224 (line in Coconut source)
    ) -> Settings:  #225 (line in Coconut source)
    """
    setOnException :: (Maybe Request -> SomeException -> IO ()) -> Settings -> Settings
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsOnException=handler)  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOnException)  #222 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def setOnExceptionResponse(  #232 (line in Coconut source)
    handler: _coconut.typing.Callable[[BaseException], Response],  #233 (line in Coconut source)
    settings: Settings  #234 (line in Coconut source)
    ) -> Settings:  #235 (line in Coconut source)
    """
    setOnExceptionResponse :: (SomeException -> Response) -> Settings -> Settings
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsOnExceptionResponse=handler)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOnExceptionResponse)  #232 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def setOnOpen(handler: _coconut.typing.Callable[[SockAddr], IO[bool]], settings: Settings) -> Settings:  #242 (line in Coconut source)
    """
    setOnOpen :: (SockAddr -> IO Bool) -> Settings -> Settings
    -- called for each connection, which is closed if it gives False
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsOnOpen=handler)  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOnOpen)  #242 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def setOnClose(handler: _coconut.typing.Callable[[SockAddr], IO[Unit]], settings: Settings) -> Settings:  #250 (line in Coconut source)
    """
    setOnClose :: (SockAddr -> IO ()) -> Settings -> Settings
    """  #253 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsOnClose=handler)  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOnClose)  #250 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def setTimeout(seconds: int, settings: Settings) -> Settings:  #257 (line in Coconut source)
    """
    setTimeout :: Int -> Settings -> Settings
    -- how many seconds to wait for the client, 30 by default
    """  #261 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsTimeout=seconds)  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setTimeout)  #257 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def setBeforeMainLoop(action: IO[T.Any], settings: Settings) -> Settings:  #265 (line in Coconut source)
    """
    setBeforeMainLoop :: IO () -> Settings -> Settings
    -- what to do once it's listening
    """  #269 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsBeforeMainLoop=action)  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setBeforeMainLoop)  #265 (line in Coconut source)


@_coconut_tco  #273 (line in Coconut source)
def setNoParsePath(no_parse: bool, settings: Settings) -> Settings:  #273 (line in Coconut source)
    """
    setNoParsePath :: Bool -> Settings -> Settings
    -- leave requests' pathInfo empty
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsNoParsePath=no_parse)  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setNoParsePath)  #273 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def setInstallShutdownHandler(  #281 (line in Coconut source)
    install: _coconut.typing.Callable[[IO[Unit]], IO[T.Any]],  #282 (line in Coconut source)
    settings: Settings  #283 (line in Coconut source)
    ) -> Settings:  #284 (line in Coconut source)
    """
    setInstallShutdownHandler :: (IO () -> IO ()) -> Settings -> Settings
    -- given an action that has the server stop listening, and end once the
    --  connections that there are do, or once setGracefulShutdownTimeout is up
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsInstallShutdownHandler=install)  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setInstallShutdownHandler)  #281 (line in Coconut source)


@_coconut_tco  #293 (line in Coconut source)
def setGracefulShutdownTimeout(seconds: Maybe[int], settings: Settings) -> Settings:  #293 (line in Coconut source)
    """
    setGracefulShutdownTimeout :: Maybe Int -> Settings -> Settings
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsGracefulShutdownTimeout=seconds)  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setGracefulShutdownTimeout)  #293 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def setServerName(name: bytes, settings: Settings) -> Settings:  #300 (line in Coconut source)
    """
    setServerName :: ByteString -> Settings -> Settings
    -- for the Server header, which there isn't one of if this is empty
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsServerName=name)  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setServerName)  #300 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def setMaximumBodyFlush(size: Maybe[int], settings: Settings) -> Settings:  #308 (line in Coconut source)
    """
    setMaximumBodyFlush :: Maybe Int -> Settings -> Settings
    -- how much of a body that the application didn't read to skip over, so
    --  that the connection can be used again
    """  #313 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsMaximumBodyFlush=size)  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setMaximumBodyFlush)  #308 (line in Coconut source)


@_coconut_tco  #317 (line in Coconut source)
def setLogger(  #317 (line in Coconut source)
    logger: _coconut.typing.Callable[[Request, Status, Maybe[int]], IO[T.Any]],  #318 (line in Coconut source)
    settings: Settings  #319 (line in Coconut source)
    ) -> Settings:  #320 (line in Coconut source)
    """
    setLogger :: (Request -> Status -> Maybe Integer -> IO ()) -> Settings -> Settings
    -- called for each response, with the size of its file if it has one
    """  #324 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsLogger=logger)  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLogger)  #317 (line in Coconut source)


@_coconut_tco  #328 (line in Coconut source)
def setAltSvc(value: bytes, settings: Settings) -> Settings:  #328 (line in Coconut source)
    """
    setAltSvc :: ByteString -> Settings -> Settings
    """  #331 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsAltSvc=Just(value))  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setAltSvc)  #328 (line in Coconut source)


def getPort(settings: Settings) -> Port:  #335 (line in Coconut source)
    """
    getPort :: Settings -> Port
    """  #338 (line in Coconut source)
    return settings.settingsPort  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getPort)  #335 (line in Coconut source)


def getHost(settings: Settings) -> HostPreference:  #342 (line in Coconut source)
    """
    getHost :: Settings -> HostPreference
    """  #345 (line in Coconut source)
    return settings.settingsHost  #346 (line in Coconut source)


# Receiving requests:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getHost)  #342 (line in Coconut source)


_BAD_LINE = _H.HttpError("the first line isn't that of a request")  #351 (line in Coconut source)


def _parse_request_line(line: bytes) -> (_coconut.typing.Tuple[bytes, bytes, HttpVersion]):  #354 (line in Coconut source)
    parts = line.split(b" ")  #355 (line in Coconut source)
    if (  #356 (line in Coconut source)
        len(parts) != 3  #357 (line in Coconut source)
        or not _H._NAME.fullmatch(parts[0])  #358 (line in Coconut source)
        or any((c <= 0x20 or c == 0x7f for c in parts[1]))  #359 (line in Coconut source)
        or not parts[1]):  #360 (line in Coconut source)
        raise _BAD_LINE  #362 (line in Coconut source)
    major, dot, minor = (  #363 (line in Coconut source)
        parts[2].removeprefix(b"HTTP/").partition(b".")  #364 (line in Coconut source)
        if parts[2].startswith(b"HTTP/")  #365 (line in Coconut source)
        else (b"", b"", b""))  #366 (line in Coconut source)
    if not (dot and major == b"1" and minor.isdigit()):  #368 (line in Coconut source)
        raise _BAD_LINE  #369 (line in Coconut source)
    return (parts[0], parts[1], http10 if int(minor) == 0 else http11)  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_request_line)  #354 (line in Coconut source)


def _body_pieces(connection: _H.Connection, headers: _coconut.typing.Sequence[Header]) -> (_coconut.typing.Tuple[_coconut.typing.Iterable[bytes], T.Any]):  #373 (line in Coconut source)
    """The pieces of a request's body, and how long it is."""  #374 (line in Coconut source)
    size = _H.content_length(headers)  #375 (line in Coconut source)
    if _H.header_values(b"transfer-encoding", headers):  #376 (line in Coconut source)
        # (with both, two servers could disagree about where the next request starts)
        if size is not None or not _H.is_chunked(headers):  #378 (line in Coconut source)
            raise _H.HttpError("the body's length isn't clear")  #379 (line in Coconut source)
        return (_H.in_chunks(connection), ChunkedBody())  #380 (line in Coconut source)
    return (_H.with_length(connection, size or 0), KnownLength(size or 0))  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_body_pieces)  #373 (line in Coconut source)


class _Turn():  #384 (line in Coconut source)
    """One request on a connection, and what's happened to it."""  #385 (line in Coconut source)
    __slots__ = (  #386 (line in Coconut source)
        "connection",  #387 (line in Coconut source)
        "settings",  #388 (line in Coconut source)
        "request",  #389 (line in Coconut source)
        "pieces",  #390 (line in Coconut source)
        "started",  #391 (line in Coconut source)
        "keep",  #392 (line in Coconut source)
        "awaits_continue")  #393 (line in Coconut source)

    def __init__(  #396 (line in Coconut source)
        self,  #397 (line in Coconut source)
        connection: _H.Connection,  #398 (line in Coconut source)
        settings: Settings,  #399 (line in Coconut source)
        addr: SockAddr,  #400 (line in Coconut source)
        is_secure: bool  #401 (line in Coconut source)
        ) -> None:  #402 (line in Coconut source)
        connection.set_timeout(settings.settingsTimeout)  #403 (line in Coconut source)
        # (an empty line before a request is ignored)
        line = _H.read_line(connection) or _H.read_line(connection)  #405 (line in Coconut source)
        method, target, version = _parse_request_line(line)  #406 (line in Coconut source)
        headers = _H.read_headers(connection)  #407 (line in Coconut source)
        pieces, size = _body_pieces(connection, headers)  #408 (line in Coconut source)
        path, question, query = extractPath(target).partition(b"?")  #409 (line in Coconut source)
        options = _H.header_tokens(b"connection", headers)  #410 (line in Coconut source)
        self.connection = connection  # NOQA (a request's state)  #411 (line in Coconut source)
        self.settings = settings  # NOQA (a request's state)  #412 (line in Coconut source)
        self.pieces = iter(pieces)  # NOQA (a request's state)  #413 (line in Coconut source)
        self.started = False  # NOQA (whether there's been a response)  #414 (line in Coconut source)
        self.keep = b"close" not in options and (version == http11 or b"keep-alive" in options)  # NOQA (whether to go on)  #415 (line in Coconut source)
        self.awaits_continue = version == http11 and b"100-continue" in _H.header_tokens(b"expect", headers)  # NOQA (as above)  #416 (line in Coconut source)
        self.request = Request(requestMethod=method, httpVersion=version, rawPathInfo=path, rawQueryString=question + query, requestHeaders=headers, isSecure=is_secure, remoteHost=addr, pathInfo=[] if settings.settingsNoParsePath else decodePathSegments(path), queryString=parseQuery(query), requestBody=IO(self.read_body), requestBodyLength=size)  # NOQA (a request's state)  #417 (line in Coconut source)


    def read_body(self) -> bytes:  #431 (line in Coconut source)
        """The next piece of the body, or b"" at the end."""  #432 (line in Coconut source)
        if self.awaits_continue and not self.started:  #433 (line in Coconut source)
            # (the client's waiting to be told whether to send it)
            self.connection.send(b"HTTP/1.1 100 Continue\r\n\r\n")  #435 (line in Coconut source)
        self.awaits_continue = False  # NOQA (it only needs that once)  #436 (line in Coconut source)
        self.connection.set_timeout(self.settings.settingsTimeout)  #437 (line in Coconut source)
        return next(self.pieces, b"")  #438 (line in Coconut source)


    def send(self, data: bytes) -> None:  #440 (line in Coconut source)
        self.connection.set_timeout(self.settings.settingsTimeout)  #441 (line in Coconut source)
        self.connection.send(data)  #442 (line in Coconut source)


    @_coconut_tco  #444 (line in Coconut source)
    def skip_body(self) -> bool:  #444 (line in Coconut source)
        """Skip what's left of the body, unless there's too much, returning whether it did."""  #445 (line in Coconut source)
        if self.awaits_continue:  #446 (line in Coconut source)
            return False  #447 (line in Coconut source)
        limit = maybe(float("inf"), ident, self.settings.settingsMaximumBodyFlush)  #448 (line in Coconut source)
        return _coconut_tail_call_of(self._skip)(limit)  #449 (line in Coconut source)


    @_coconut_tco  #451 (line in Coconut source)
    def _skip(self, left: float) -> bool:  #451 (line in Coconut source)
        while True:  #451 (line in Coconut source)
            piece = self.read_body()  #452 (line in Coconut source)
            if not piece:  #455 (line in Coconut source)
                return True  #455 (line in Coconut source)
            if left >= len(piece):  #457 (line in Coconut source)
                _coconut_tre_method_0 = self._skip  #453 (line in Coconut source)
                try:  #453 (line in Coconut source)
                    _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_0 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #453 (line in Coconut source)
                except (_coconut.NameError, _coconut.AttributeError):  #456 (line in Coconut source)
                    _coconut_tre_check_0 = False  #456 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #456 (line in Coconut source)
                    (left,) = (left - len(piece),)  #456 (line in Coconut source)
                    continue  #456 (line in Coconut source)
                else:  #456 (line in Coconut source)
                    return _coconut_tail_call_of(_coconut_tre_method_0)(left - len(piece))  #456 (line in Coconut source)
            return False  #457 (line in Coconut source)
            return None  #451 (line in Coconut source)





    if not TYPE_CHECKING:  #451 (line in Coconut source)
        global _coconut_recursive_func_0  #451 (line in Coconut source)
        _coconut_recursive_func_0 = _skip  #451 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #453 (line in Coconut source)

# Sending responses:
def _add_header(name: T.Any, value: bytes, headers: ResponseHeaders) -> ResponseHeaders:  #465 (line in Coconut source)
    """With the header, unless the application gave its own."""  #466 (line in Coconut source)
    return (  #467 (line in Coconut source)
        headers  #468 (line in Coconut source)
        if any((other == name for other, _value in headers))  #469 (line in Coconut source)
        else [*headers, (name, value)])  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_header)  #465 (line in Coconut source)


def _send_head(turn: _Turn, status: Status, headers: ResponseHeaders) -> None:  #474 (line in Coconut source)
    settings = turn.settings  #475 (line in Coconut source)
    version = turn.request.httpVersion  #476 (line in Coconut source)
    if b"close" in _H.header_tokens(b"connection", headers):  #477 (line in Coconut source)
        turn.keep = False  # NOQA (a request's state)  #478 (line in Coconut source)
    named = (  #479 (line in Coconut source)
        _add_header(hServer, settings.settingsServerName, headers)  #480 (line in Coconut source)
        if settings.settingsServerName  #481 (line in Coconut source)
        else headers)  #482 (line in Coconut source)
    dated = _add_header(hDate, _http_date(_time.time()), named)  #484 (line in Coconut source)
    extras = [*(  #485 (line in Coconut source)
            [(hConnection, b"close" if not turn.keep else b"keep-alive"),]  #487 (line in Coconut source)
            if turn.keep == (version == http10)  #488 (line in Coconut source)
            else []),  #489 (line in Coconut source)
        *maybe([], lambda value: [(_ALT_SVC, value),], settings.settingsAltSvc)]  #491 (line in Coconut source)
    rendered = _H.render_headers(  #493 (line in Coconut source)
        [*dated, *(header for header in extras if lookup(header[0], headers) == nothing)])  #494 (line in Coconut source)
    message = bytes((c for c in status.statusMessage if c >= 0x20 and c != 0x7f))  #496 (line in Coconut source)
    turn.started = True  # NOQA (a request's state)  #497 (line in Coconut source)
    turn.send(  #498 (line in Coconut source)
        b"HTTP/%d.%d %03d %b\r\n" % (*version, status.statusCode, message) + rendered)  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_head)  #474 (line in Coconut source)


_ALT_SVC = _H.mk(b"Alt-Svc")  #503 (line in Coconut source)


def _has_body(turn: _Turn, status: Status) -> bool:  #506 (line in Coconut source)
    return (turn.request.requestMethod != b"HEAD"  #507 (line in Coconut source)
        and status.statusCode >= 200  #508 (line in Coconut source)
        and status.statusCode not in (204, 304))  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has_body)  #506 (line in Coconut source)


def _without(names: _coconut.typing.Iterable[T.Any], headers: ResponseHeaders) -> ResponseHeaders:  #513 (line in Coconut source)
    return [header for header in headers if header[0] not in names]  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without)  #513 (line in Coconut source)


def _allows_length(status: Status) -> bool:  #518 (line in Coconut source)
    return (status.statusCode >= 200 and status.statusCode != 204)  #519 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_allows_length)  #518 (line in Coconut source)


if TYPE_CHECKING:  #523 (line in Coconut source)
    def _send_response(turn: _Turn, res: Response) -> None:  #523 (line in Coconut source)
        """Send a response."""  #523 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #523 (line in Coconut source)
            if _coconut.isinstance(res, _coconut.unhandled_data_type(ResponseBuilder, 3)[0] or ResponseBuilder) or _coconut.isinstance(res, _coconut.unhandled_data_type(ResponseStream, 3)[0] or ResponseStream) or _coconut.isinstance(res, _coconut.unhandled_data_type(ResponseFile, 4)[0] or ResponseFile) or _coconut.isinstance(res, _coconut.unhandled_data_type(ResponseRaw, 2)[0] or ResponseRaw):  #523 (line in Coconut source)
                pass  #523 (line in Coconut source)
            else:  #523 (line in Coconut source)
                _coconut.match_must_be_total(res)  #523 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, ResponseBuilder, 'ResponseBuilder', 3)  # type: _coconut_matched_fields  #526 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, ResponseStream, 'ResponseStream', 3)  # type: _coconut_matched_fields  #548 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, ResponseFile, 'ResponseFile', 4)  # type: _coconut_matched_fields  #550 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, ResponseRaw, 'ResponseRaw', 2)  # type: _coconut_matched_fields  #552 (line in Coconut source)
        if _coconut.isinstance(res, ResponseBuilder):  #526 (line in Coconut source)
            _coconut_case_status_0 = _coconut.data_fields_tuple(_coconut.fields_of(ResponseBuilder)(res))[0]  #526 (line in Coconut source)
            _coconut_case_headers_0 = _coconut.data_fields_tuple(_coconut.fields_of(ResponseBuilder)(res))[1]  #526 (line in Coconut source)
            builder = _coconut.data_fields_tuple(_coconut.fields_of(ResponseBuilder)(res))[2]  #526 (line in Coconut source)
            _coconut_case_body_0 = toLazyByteString(builder)  #527 (line in Coconut source)
            framed = _without((hTransferEncoding,), _coconut_case_headers_0)  #528 (line in Coconut source)
            # (without a body, as for a HEAD, the application can say how long it would have been)
            if _has_body(turn, _coconut_case_status_0):  #530 (line in Coconut source)
                _send_head(  #531 (line in Coconut source)
                    turn,  #532 (line in Coconut source)
                    _coconut_case_status_0, [  #533 (line in Coconut source)
                        *_without((hContentLength,), framed),  #535 (line in Coconut source)
                        (hContentLength, b"%d" % len(_coconut_case_body_0))])  #536 (line in Coconut source)
                turn.send(_coconut_case_body_0)  #539 (line in Coconut source)
            else:  #540 (line in Coconut source)
                _send_head(  #541 (line in Coconut source)
                    turn,  #542 (line in Coconut source)
                    _coconut_case_status_0,  #543 (line in Coconut source)
                    _add_header(hContentLength, b"%d" % len(_coconut_case_body_0), framed) if _allows_length(  #544 (line in Coconut source)
                    _coconut_case_status_0) else framed)  #546 (line in Coconut source)

            return None  #526 (line in Coconut source)
        if _coconut.isinstance(res, ResponseStream):  #548 (line in Coconut source)
            _coconut_case_status_1 = _coconut.data_fields_tuple(_coconut.fields_of(ResponseStream)(res))[0]  #548 (line in Coconut source)
            _coconut_case_headers_1 = _coconut.data_fields_tuple(_coconut.fields_of(ResponseStream)(res))[1]  #548 (line in Coconut source)
            _coconut_case_body_1 = _coconut.data_fields_tuple(_coconut.fields_of(ResponseStream)(res))[2]  #548 (line in Coconut source)
            _send_stream(turn, _coconut_case_status_1, _without((hTransferEncoding,), _coconut_case_headers_1), _coconut_case_body_1)  #549 (line in Coconut source)
            return None  #548 (line in Coconut source)
        if _coconut.isinstance(res, ResponseFile):  #550 (line in Coconut source)
            _coconut_case_status_2 = _coconut.data_fields_tuple(_coconut.fields_of(ResponseFile)(res))[0]  #550 (line in Coconut source)
            _coconut_case_headers_2 = _coconut.data_fields_tuple(_coconut.fields_of(ResponseFile)(res))[1]  #550 (line in Coconut source)
            path = _coconut.data_fields_tuple(_coconut.fields_of(ResponseFile)(res))[2]  #550 (line in Coconut source)
            part = _coconut.data_fields_tuple(_coconut.fields_of(ResponseFile)(res))[3]  #550 (line in Coconut source)
            _send_file(turn, _coconut_case_status_2, _coconut_case_headers_2, path, part)  #551 (line in Coconut source)
            return None  #550 (line in Coconut source)
        if _coconut.isinstance(res, ResponseRaw):  #552 (line in Coconut source)
            raw = _coconut.data_fields_tuple(_coconut.fields_of(ResponseRaw)(res))[0]  #552 (line in Coconut source)
            turn.started = True  # NOQA (a request's state)  #553 (line in Coconut source)
            turn.keep = False  # NOQA (a request's state)  #554 (line in Coconut source)
            turn.connection.set_timeout(None)  #555 (line in Coconut source)
            received = (iter)(_H.until_closed(turn.connection))  #556 (line in Coconut source)
            unIO(  #557 (line in Coconut source)
                raw(  #558 (line in Coconut source)
                    IO(lambda: next(received, b"")),  #559 (line in Coconut source)
                    lambda data: IO(lambda: ((__coconut_none_coalesce_0__ if (__coconut_none_coalesce_0__ := turn.connection.send(data)) else () if __coconut_none_coalesce_0__ is None else __coconut_none_coalesce_0__) if TYPE_CHECKING else () if (__coconut_none_coalesce_0__ := turn.connection.send(data)) is None else __coconut_none_coalesce_0__))))  #560 (line in Coconut source)


            return None  #552 (line in Coconut source)
        raise _coconut.NotImplementedError  #523 (line in Coconut source)
else:  #523 (line in Coconut source)
    @_coconut_match_params('2 turn, res', {"turn": '_Turn', "res": 'Response', "return": 'None'})  #523 (line in Coconut source)
    def _send_response(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #523 (line in Coconut source)
        """Send a response."""  #523 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #523 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #523 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #523 (line in Coconut source)
        if not _coconut_match_check_0:  #526 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("turn" not in _coconut_match_kwargs):  #526 (line in Coconut source)
                _coconut_match_set_name_turn = _coconut_match_args[0]  #526 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #526 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, ResponseBuilder if TYPE_CHECKING or _coconut_type(ResponseBuilder) is _coconut_type else _coconut_checkable(ResponseBuilder)):  #526 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, ResponseBuilder, 'ResponseBuilder', 3)  # type: _coconut_matched_fields  #526 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #526 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_1[0]  #526 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_1[1]  #526 (line in Coconut source)
                        _coconut_match_set_name_builder = _coconut_match_temp_1[2]  #526 (line in Coconut source)
                        if not _coconut_match_kwargs:  #526 (line in Coconut source)
                            _coconut_match_check_0 = True  #526 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #526 (line in Coconut source)
                        _coconut_match_check_0 = None  #526 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, ResponseBuilder, 'ResponseBuilder', 3, ())  #526 (line in Coconut source)
            if _coconut_match_check_0:  #526 (line in Coconut source)
                turn = _coconut_match_set_name_turn  #526 (line in Coconut source)
                status = _coconut_match_set_name_status  #526 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #526 (line in Coconut source)
                builder = _coconut_match_set_name_builder  #526 (line in Coconut source)

                body = toLazyByteString(builder)  #527 (line in Coconut source)
                framed = _without((hTransferEncoding,), headers)  #528 (line in Coconut source)

                if _has_body(turn, status):  #530 (line in Coconut source)
                    _send_head(  #531 (line in Coconut source)
                        turn,  #532 (line in Coconut source)
                        status, [  #533 (line in Coconut source)
                            *_without((hContentLength,), framed),  #535 (line in Coconut source)
                            (hContentLength, b"%d" % len(body))])  #536 (line in Coconut source)
                    turn.send(body)  #539 (line in Coconut source)
                else:  #540 (line in Coconut source)
                    _send_head(  #541 (line in Coconut source)
                        turn,  #542 (line in Coconut source)
                        status,  #543 (line in Coconut source)
                        _add_header(hContentLength, b"%d" % len(body), framed) if _allows_length(  #544 (line in Coconut source)
                            status  #545 (line in Coconut source)
                        ) else framed)  #546 (line in Coconut source)

        if not _coconut_match_check_0:  #548 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("turn" not in _coconut_match_kwargs):  #548 (line in Coconut source)
                _coconut_match_set_name_turn = _coconut_match_args[0]  #548 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #548 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, ResponseStream if TYPE_CHECKING or _coconut_type(ResponseStream) is _coconut_type else _coconut_checkable(ResponseStream)):  #548 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, ResponseStream, 'ResponseStream', 3)  # type: _coconut_matched_fields  #548 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #548 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_3[0]  #548 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_3[1]  #548 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_3[2]  #548 (line in Coconut source)
                        if not _coconut_match_kwargs:  #548 (line in Coconut source)
                            _coconut_match_check_0 = True  #548 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #548 (line in Coconut source)
                        _coconut_match_check_0 = None  #548 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, ResponseStream, 'ResponseStream', 3, ())  #548 (line in Coconut source)
            if _coconut_match_check_0:  #548 (line in Coconut source)
                turn = _coconut_match_set_name_turn  #548 (line in Coconut source)
                status = _coconut_match_set_name_status  #548 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #548 (line in Coconut source)
                body = _coconut_match_set_name_body  #548 (line in Coconut source)

                _send_stream(turn, status, _without((hTransferEncoding,), headers), body)  #549 (line in Coconut source)

        if not _coconut_match_check_0:  #550 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("turn" not in _coconut_match_kwargs):  #550 (line in Coconut source)
                _coconut_match_set_name_turn = _coconut_match_args[0]  #550 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #550 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, ResponseFile if TYPE_CHECKING or _coconut_type(ResponseFile) is _coconut_type else _coconut_checkable(ResponseFile)):  #550 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, ResponseFile, 'ResponseFile', 4)  # type: _coconut_matched_fields  #550 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #550 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_5[0]  #550 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_5[1]  #550 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_5[2]  #550 (line in Coconut source)
                        _coconut_match_set_name_part = _coconut_match_temp_5[3]  #550 (line in Coconut source)
                        if not _coconut_match_kwargs:  #550 (line in Coconut source)
                            _coconut_match_check_0 = True  #550 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #550 (line in Coconut source)
                        _coconut_match_check_0 = None  #550 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, ResponseFile, 'ResponseFile', 4, ())  #550 (line in Coconut source)
            if _coconut_match_check_0:  #550 (line in Coconut source)
                turn = _coconut_match_set_name_turn  #550 (line in Coconut source)
                status = _coconut_match_set_name_status  #550 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #550 (line in Coconut source)
                path = _coconut_match_set_name_path  #550 (line in Coconut source)
                part = _coconut_match_set_name_part  #550 (line in Coconut source)

                _send_file(turn, status, headers, path, part)  #551 (line in Coconut source)

        if not _coconut_match_check_0:  #552 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("turn" not in _coconut_match_kwargs):  #552 (line in Coconut source)
                _coconut_match_set_name_turn = _coconut_match_args[0]  #552 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #552 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, ResponseRaw if TYPE_CHECKING or _coconut_type(ResponseRaw) is _coconut_type else _coconut_checkable(ResponseRaw)):  #552 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, ResponseRaw, 'ResponseRaw', 2)  # type: _coconut_matched_fields  #552 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #552 (line in Coconut source)
                        _coconut_match_set_name_raw = _coconut_match_temp_7[0]  #552 (line in Coconut source)
                        if not _coconut_match_kwargs:  #552 (line in Coconut source)
                            _coconut_match_check_0 = True  #552 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #552 (line in Coconut source)
                        _coconut_match_check_0 = None  #552 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, ResponseRaw, 'ResponseRaw', 2, ())  #552 (line in Coconut source)
            if _coconut_match_check_0:  #552 (line in Coconut source)
                turn = _coconut_match_set_name_turn  #552 (line in Coconut source)
                raw = _coconut_match_set_name_raw  #552 (line in Coconut source)

                turn.started = True  # NOQA (a request's state)  #553 (line in Coconut source)
                turn.keep = False  # NOQA (a request's state)  #554 (line in Coconut source)
                turn.connection.set_timeout(None)  #555 (line in Coconut source)
                received = (iter)(_H.until_closed(turn.connection))  #556 (line in Coconut source)
                unIO(  #557 (line in Coconut source)
                    raw(  #558 (line in Coconut source)
                        IO(lambda: next(received, b"")),  #559 (line in Coconut source)
                        lambda data: IO(lambda: ((__coconut_none_coalesce_0__ if (__coconut_none_coalesce_0__ := turn.connection.send(data)) else () if __coconut_none_coalesce_0__ is None else __coconut_none_coalesce_0__) if TYPE_CHECKING else () if (__coconut_none_coalesce_0__ := turn.connection.send(data)) is None else __coconut_none_coalesce_0__))))  #560 (line in Coconut source)



        if not _coconut_match_check_0:  #523 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _send_response', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #523 (line in Coconut source)




@_coconut_tco  #565 (line in Coconut source)
def _send_stream(  #565 (line in Coconut source)
    turn: _Turn,  #566 (line in Coconut source)
    status: Status,  #567 (line in Coconut source)
    headers: ResponseHeaders,  #568 (line in Coconut source)
    body: StreamingBody  #569 (line in Coconut source)
    ) -> None:  #570 (line in Coconut source)
    has_length = lookup(hContentLength, headers) != nothing  #571 (line in Coconut source)
    chunked = not has_length and turn.request.httpVersion == http11  #572 (line in Coconut source)
    if not has_length and not chunked:  #573 (line in Coconut source)
        # (the only way for HTTP/1.0 to say where it ends)
        turn.keep = False  # NOQA (a request's state)  #575 (line in Coconut source)
    if not _has_body(turn, status):  #576 (line in Coconut source)
        return _coconut_tail_call_of(_send_head)(turn, status, headers)  #577 (line in Coconut source)
    _send_head(  #578 (line in Coconut source)
        turn, status, [*headers, (hTransferEncoding, b"chunked")] if chunked else headers)  #579 (line in Coconut source)
    framed = _H.as_chunk if chunked else ident  #581 (line in Coconut source)

    @_coconut_tco  #583 (line in Coconut source)
    def write(data: _coconut.typing.Union[Builder, bytes]) -> IO[Unit]:  #583 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: (() if  #584 (line in Coconut source)
            (__coconut_none_coalesce_1__ := turn.send(  #585 (line in Coconut source)
                framed(data if (_coconut.isinstance)(data, bytes) else toLazyByteString(data)))) is None else __coconut_none_coalesce_1__))  #586 (line in Coconut source)

    # (everything's sent as soon as it's written)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(write, None, lambda: {"_coconut": lambda: _coconut, "Builder": lambda: Builder, "bytes": lambda: bytes, "IO": lambda: IO, "Unit": lambda: Unit})  #583 (line in Coconut source)


    unIO(body(write, IO.__pure__(())))  #591 (line in Coconut source)
    if chunked:  #592 (line in Coconut source)
        turn.send(_H.LAST_CHUNK)  #593 (line in Coconut source)


# Files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_stream)  #565 (line in Coconut source)


@_coconut_tco  #599 (line in Coconut source)
def _http_date(seconds: float) -> bytes:  #599 (line in Coconut source)
    return _coconut_tail_call_of(_email.formatdate(  #599 (line in Coconut source)
        seconds, usegmt=True  #600 (line in Coconut source)
        ).encode)()  #601 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_http_date)  #599 (line in Coconut source)


def _seconds_in(name: T.Any, headers: _coconut.typing.Sequence[Header]) -> _coconut.typing.Optional[int]:  #604 (line in Coconut source)
    """The time in a header, if it's there and it's a time."""  #605 (line in Coconut source)
    parsed = _email.parsedate_tz(  #606 (line in Coconut source)
        maybe(b"", ident, lookup(name, headers)).decode("latin-1"))  #607 (line in Coconut source)
    return int(_email.mktime_tz(parsed)) if parsed is not None else None  #609 (line in Coconut source)


#: a status, and, if there's a body, the part of the file that it is
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seconds_in)  #604 (line in Coconut source)


if TYPE_CHECKING:  #613 (line in Coconut source)
    _FileAnswer = _coconut.TypeAliasType("_FileAnswer", '(_coconut.typing.Tuple[Status, _coconut.typing.Optional[FilePart]])')  # type: _coconut.typing.TypeAlias  #613 (line in Coconut source)
else:  #613 (line in Coconut source)
    _FileAnswer = _coconut_type_alias('_FileAnswer', '(_coconut.typing.Tuple[Status, _coconut.typing.Optional[FilePart]])', _coconut.globals())  #613 (line in Coconut source)



if TYPE_CHECKING:  #616 (line in Coconut source)
    def _range_of(byte_range: ByteRange, size: int) -> (_coconut.typing.Tuple[int, int]):  #616 (line in Coconut source)
        """The first position, and the one after the last, of a range."""  #616 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #616 (line in Coconut source)
            if _coconut.isinstance(byte_range, _coconut.unhandled_data_type(ByteRangeFrom, 1)[0] or ByteRangeFrom) or _coconut.isinstance(byte_range, _coconut.unhandled_data_type(ByteRangeFromTo, 2)[0] or ByteRangeFromTo) or _coconut.isinstance(byte_range, _coconut.unhandled_data_type(ByteRangeSuffix, 1)[0] or ByteRangeSuffix):  #616 (line in Coconut source)
                pass  #616 (line in Coconut source)
            else:  #616 (line in Coconut source)
                _coconut.match_must_be_total(byte_range)  #616 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, ByteRangeFrom, 'ByteRangeFrom', 1)  # type: _coconut_matched_fields  #619 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, ByteRangeFromTo, 'ByteRangeFromTo', 2)  # type: _coconut_matched_fields  #620 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, ByteRangeSuffix, 'ByteRangeSuffix', 1)  # type: _coconut_matched_fields  #621 (line in Coconut source)
        if _coconut.isinstance(byte_range, ByteRangeFrom):  #619 (line in Coconut source)
            _coconut_case_start_0 = _coconut.data_fields_tuple(_coconut.fields_of(ByteRangeFrom)(byte_range))[0]  #619 (line in Coconut source)
            return (_coconut_case_start_0, size)  #619 (line in Coconut source)
        if _coconut.isinstance(byte_range, ByteRangeFromTo):  #620 (line in Coconut source)
            _coconut_case_start_1 = _coconut.data_fields_tuple(_coconut.fields_of(ByteRangeFromTo)(byte_range))[0]  #620 (line in Coconut source)
            end = _coconut.data_fields_tuple(_coconut.fields_of(ByteRangeFromTo)(byte_range))[1]  #620 (line in Coconut source)
            return (_coconut_case_start_1, min(size, end + 1))  #620 (line in Coconut source)
        if _coconut.isinstance(byte_range, ByteRangeSuffix):  #621 (line in Coconut source)
            length = _coconut.data_fields_tuple(_coconut.fields_of(ByteRangeSuffix)(byte_range))[0]  #621 (line in Coconut source)
            return (max(0, size - length), size)  #621 (line in Coconut source)


        raise _coconut.NotImplementedError  #616 (line in Coconut source)
else:  #616 (line in Coconut source)
    @_coconut_match_params('1 byte_range, size', {"byte_range": 'ByteRange', "size": 'int', "return": '(_coconut.typing.Tuple[int, int])'})  #616 (line in Coconut source)
    def _range_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #616 (line in Coconut source)
        """The first position, and the one after the last, of a range."""  #616 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #616 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #616 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #616 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #616 (line in Coconut source)
        if not _coconut_match_check_1:  #619 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #619 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #619 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #619 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #619 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, ByteRangeFrom if TYPE_CHECKING or _coconut_type(ByteRangeFrom) is _coconut_type else _coconut_checkable(ByteRangeFrom)):  #619 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, ByteRangeFrom, 'ByteRangeFrom', 1)  # type: _coconut_matched_fields  #619 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_9  #619 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #619 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_10[0]  #619 (line in Coconut source)
                        if not _coconut_match_kwargs:  #619 (line in Coconut source)
                            _coconut_match_check_1 = True  #619 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #619 (line in Coconut source)
                        _coconut_match_check_1 = None  #619 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, ByteRangeFrom, 'ByteRangeFrom', 1, ())  #619 (line in Coconut source)
            if _coconut_match_check_1:  #619 (line in Coconut source)
                start = _coconut_match_set_name_start  #619 (line in Coconut source)
                size = _coconut_match_set_name_size  #619 (line in Coconut source)

                return (start, size)  #619 (line in Coconut source)

        if not _coconut_match_check_1:  #620 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #620 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #620 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #620 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #620 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, ByteRangeFromTo if TYPE_CHECKING or _coconut_type(ByteRangeFromTo) is _coconut_type else _coconut_checkable(ByteRangeFromTo)):  #620 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_11, ByteRangeFromTo, 'ByteRangeFromTo', 2)  # type: _coconut_matched_fields  #620 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_12  #620 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #620 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_13[0]  #620 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_13[1]  #620 (line in Coconut source)
                        if not _coconut_match_kwargs:  #620 (line in Coconut source)
                            _coconut_match_check_1 = True  #620 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #620 (line in Coconut source)
                        _coconut_match_check_1 = None  #620 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_11, ByteRangeFromTo, 'ByteRangeFromTo', 2, ())  #620 (line in Coconut source)
            if _coconut_match_check_1:  #620 (line in Coconut source)
                start = _coconut_match_set_name_start  #620 (line in Coconut source)
                end = _coconut_match_set_name_end  #620 (line in Coconut source)
                size = _coconut_match_set_name_size  #620 (line in Coconut source)

                return (start, min(size, end + 1))  #620 (line in Coconut source)

        if not _coconut_match_check_1:  #621 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #621 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #621 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #621 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #621 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, ByteRangeSuffix if TYPE_CHECKING or _coconut_type(ByteRangeSuffix) is _coconut_type else _coconut_checkable(ByteRangeSuffix)):  #621 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_14, ByteRangeSuffix, 'ByteRangeSuffix', 1)  # type: _coconut_matched_fields  #621 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_15  #621 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #621 (line in Coconut source)
                        _coconut_match_set_name_length = _coconut_match_temp_16[0]  #621 (line in Coconut source)
                        if not _coconut_match_kwargs:  #621 (line in Coconut source)
                            _coconut_match_check_1 = True  #621 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #621 (line in Coconut source)
                        _coconut_match_check_1 = None  #621 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_14, ByteRangeSuffix, 'ByteRangeSuffix', 1, ())  #621 (line in Coconut source)
            if _coconut_match_check_1:  #621 (line in Coconut source)
                length = _coconut_match_set_name_length  #621 (line in Coconut source)
                size = _coconut_match_set_name_size  #621 (line in Coconut source)

                return (max(0, size - length), size)  #621 (line in Coconut source)



        if not _coconut_match_check_1:  #616 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _range_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #616 (line in Coconut source)




def _answer_range(header: Maybe[bytes], size: int) -> _FileAnswer:  #624 (line in Coconut source)
    """Only the first of the ranges, if there are several, as Warp does."""  #625 (line in Coconut source)
    _coconut_case_match_to_0 = (bind)(header, parseByteRanges)  #626 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #627 (line in Coconut source)
    if TYPE_CHECKING:  #627 (line in Coconut source)
        _coconut_match_set_name_first = _coconut.unmatched  #627 (line in Coconut source)
        first = _coconut.unmatched  #627 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #627 (line in Coconut source)
        _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #627 (line in Coconut source)
        if (_coconut_match_temp_17 is not None) and ((not TYPE_CHECKING and _coconut_type(_coconut_match_temp_17[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_17[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17[0], "ndim", 1) != 0))):  #627 (line in Coconut source)
            _coconut_match_temp_18 = _coconut.list(_coconut_match_temp_17[0])  #627 (line in Coconut source)
            if _coconut.len(_coconut_match_temp_18) >= 1:  #627 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_match_temp_18[0]  #627 (line in Coconut source)
                _coconut_case_match_check_0 = True  #627 (line in Coconut source)
    if _coconut_case_match_check_0:  #627 (line in Coconut source)
        first = _coconut_match_set_name_first  #627 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_17[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_17[0], _coconut.str_like_types))):  #627 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just([first, *_])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #627 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #627 (line in Coconut source)
        start, end = _range_of(first, size)  #628 (line in Coconut source)
        if start >= end:  #629 (line in Coconut source)
            return (requestedRangeNotSatisfiable416, None)  #630 (line in Coconut source)
        return (  #631 (line in Coconut source)
            ok200 if (start, end) == (0, size) else partialContent206,  #632 (line in Coconut source)
            FilePart(start, end - start, size))  #633 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #635 (line in Coconut source)
        return (requestedRangeNotSatisfiable416, None)  #636 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer_range)  #624 (line in Coconut source)


@_coconut_tco  #639 (line in Coconut source)
def _answer_file(req: Request, size: int, modified: int) -> _FileAnswer:  #639 (line in Coconut source)
    """What to send of a file, going by what the client says it has already."""  #640 (line in Coconut source)
    headers = req.requestHeaders  #641 (line in Coconut source)
    has = lambda name: lookup(name, headers) != nothing  #642 (line in Coconut source)
    is_get = req.requestMethod == b"GET"  #643 (line in Coconut source)
    unmodified_since = _seconds_in(hIfUnmodifiedSince, headers)  #644 (line in Coconut source)
    modified_since = _seconds_in(hIfModifiedSince, headers)  #645 (line in Coconut source)
    whole = (ok200, FilePart(0, size, size))  #646 (line in Coconut source)
    if (  #647 (line in Coconut source)
        unmodified_since is not None  #648 (line in Coconut source)
        and not has(hIfMatch)  #649 (line in Coconut source)
        and unmodified_since < modified):  #650 (line in Coconut source)
        return (preconditionFailed412, None)  #652 (line in Coconut source)
    if (  #653 (line in Coconut source)
        modified_since is not None  #654 (line in Coconut source)
        and not has(hIfNoneMatch)  #655 (line in Coconut source)
        and (is_get or req.requestMethod == b"HEAD")  #656 (line in Coconut source)
        and modified_since >= modified):  #657 (line in Coconut source)
        return (notModified304, None)  #659 (line in Coconut source)
    if (  #660 (line in Coconut source)
        not has(hRange)  #661 (line in Coconut source)
        or not is_get  #662 (line in Coconut source)
        or (has(hIfRange) and _seconds_in(hIfRange, headers) != modified)):  #663 (line in Coconut source)
        return whole  #665 (line in Coconut source)
    return _coconut_tail_call_of(_answer_range)(lookup(hRange, headers), size)  #666 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer_file)  #639 (line in Coconut source)


def _part_headers(part: FilePart, headers: ResponseHeaders) -> ResponseHeaders:  #669 (line in Coconut source)
    offset, length, size = part  #670 (line in Coconut source)
    others = [  #671 (line in Coconut source)
        *_without((hContentLength, hTransferEncoding, hAcceptRanges), headers),  #672 (line in Coconut source)
        (hAcceptRanges, b"bytes"),  #673 (line in Coconut source)
        (hContentLength, b"%d" % length)]  #674 (line in Coconut source)
    return (  #676 (line in Coconut source)
        others  #677 (line in Coconut source)
        if length == size  #678 (line in Coconut source)
        else [  #679 (line in Coconut source)
            *others,  #680 (line in Coconut source)
            (hContentRange, b"bytes %d-%d/%d" % (offset, offset + length - 1, size))])  #681 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_part_headers)  #669 (line in Coconut source)


@_coconut_tco  #686 (line in Coconut source)
def _send_file(  #686 (line in Coconut source)
    turn: _Turn,  #687 (line in Coconut source)
    status: Status,  #688 (line in Coconut source)
    headers: ResponseHeaders,  #689 (line in Coconut source)
    path: str,  #690 (line in Coconut source)
    part: Maybe[FilePart]  #691 (line in Coconut source)
    ) -> None:  #692 (line in Coconut source)
    try:  #693 (line in Coconut source)
        stat = _os.stat(path)  #694 (line in Coconut source)
        with open(path, "rb"):  #695 (line in Coconut source)
            pass  #695 (line in Coconut source)
    except OSError:  #696 (line in Coconut source)
        return _coconut_tail_call_of(_send_response)(  #697 (line in Coconut source)
            turn, responseLBS(notFound404, _PLAIN_TEXT, b"File not found"))  #698 (line in Coconut source)
    modified = int(stat.st_mtime)  #700 (line in Coconut source)
    _coconut_case_match_to_1 = part  #701 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #702 (line in Coconut source)
    if TYPE_CHECKING:  #702 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #702 (line in Coconut source)
        _coconut_match_set_name_given = _coconut.unmatched  #702 (line in Coconut source)
        given = _coconut.unmatched  #702 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #702 (line in Coconut source)
        _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #702 (line in Coconut source)
        if _coconut_match_temp_19 is not None:  #702 (line in Coconut source)
            _coconut_match_set_name_given = _coconut_match_temp_19[0]  #702 (line in Coconut source)
            _coconut_case_match_check_1 = True  #702 (line in Coconut source)
    if _coconut_case_match_check_1:  #702 (line in Coconut source)
        given = _coconut_match_set_name_given  #702 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #702 (line in Coconut source)
        _send_part(turn, status, headers, path, given)  #703 (line in Coconut source)
    else:  #704 (line in Coconut source)
        if TYPE_CHECKING:  #704 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #704 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #704 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #704 (line in Coconut source)
            if _coconut_match_temp_20 is not None:  #704 (line in Coconut source)
                _coconut_case_match_check_1 = True  #704 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #704 (line in Coconut source)
            # (what the client has only matters if this would have been a success)
            answer, chosen = (  #706 (line in Coconut source)
                _answer_file(turn.request, stat.st_size, modified) if status == ok200  #707 (line in Coconut source)
                else (status, FilePart(0, stat.st_size, stat.st_size)))  #708 (line in Coconut source)
            dated = _add_header(hLastModified, _http_date(modified), headers)  #710 (line in Coconut source)
            if chosen is not None:  #711 (line in Coconut source)
                return _coconut_tail_call_of(_send_part)(turn, answer, dated, path, chosen)  #712 (line in Coconut source)
            ranged = (  #713 (line in Coconut source)
                [(hContentRange, b"bytes */%d" % stat.st_size),]  #714 (line in Coconut source)
                if answer == requestedRangeNotSatisfiable416  #715 (line in Coconut source)
                else [])  #716 (line in Coconut source)
            empty = [] if answer == notModified304 else [(hContentLength, b"0"),]  #718 (line in Coconut source)
            _send_head(  #719 (line in Coconut source)
                turn,  #720 (line in Coconut source)
                answer,  #721 (line in Coconut source)
                [*_without((hContentLength, hTransferEncoding), dated), *ranged, *empty])  #722 (line in Coconut source)


        else:  #701 (line in Coconut source)
            if TYPE_CHECKING:  #701 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #701 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #701 (line in Coconut source)
                    _coconut.match_already_handled()  #701 (line in Coconut source)
                else:  #701 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #701 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #701 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_file)  #686 (line in Coconut source)


def _send_part(  #726 (line in Coconut source)
    turn: _Turn,  #727 (line in Coconut source)
    status: Status,  #728 (line in Coconut source)
    headers: ResponseHeaders,  #729 (line in Coconut source)
    path: str,  #730 (line in Coconut source)
    part: FilePart  #731 (line in Coconut source)
    ) -> None:  #732 (line in Coconut source)
    _send_head(turn, status, _part_headers(part, headers))  #733 (line in Coconut source)
    if _has_body(turn, status):  #734 (line in Coconut source)
        (  #735 (line in Coconut source)
            (consume)(  #738 (line in Coconut source)
            (map)(turn.send,  #737 (line in Coconut source)
            _pieces_of(path, Just(part)))))  #736 (line in Coconut source)


# Connections:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_part)  #726 (line in Coconut source)


@_coconut_tco  #745 (line in Coconut source)
def _tell(settings: Settings, req: Maybe[Request], exc: BaseException) -> Unit:  #745 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(settings.settingsOnException(req, exc))  #746 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tell)  #745 (line in Coconut source)


@_coconut_tco  #749 (line in Coconut source)
def _respond(turn: _Turn, res: Response) -> ResponseReceived:  #749 (line in Coconut source)
    if turn.started:  #750 (line in Coconut source)
        raise RuntimeError("the application responded more than once")  #751 (line in Coconut source)
    _send_response(turn, res)  #752 (line in Coconut source)
    size = (  #753 (line in Coconut source)
        (maybe)(nothing, lambda part: Just(part.filePartByteCount), res.part) if  #754 (line in Coconut source)
        (isinstance)(res, ResponseFile)  #755 (line in Coconut source)
        else nothing)  #756 (line in Coconut source)
    unIO(turn.settings.settingsLogger(turn.request, responseStatus(res), size))  #758 (line in Coconut source)
    return _coconut_tail_call_of(ResponseReceived)()  #759 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_respond)  #749 (line in Coconut source)


def _refuse(connection: _H.Connection, settings: Settings, err: _H.HttpError) -> None:  #762 (line in Coconut source)
    """Say that what was received isn't a request."""  #763 (line in Coconut source)
    too_large = (isinstance)(err, (_H.LineTooLong, _H.TooManyHeaders))  #764 (line in Coconut source)
    exc = InvalidRequest(str(err) or type(err).__name__)  #765 (line in Coconut source)
    _tell(settings, nothing, exc)  #766 (line in Coconut source)
    status, reason = (  #767 (line in Coconut source)
        (requestHeaderFieldsTooLarge431, b"Request Header Fields Too Large")  #768 (line in Coconut source)
        if too_large  #769 (line in Coconut source)
        else (badRequest400, b"Bad Request"))  #770 (line in Coconut source)
    head = b"HTTP/1.1 %d %b\r\n" % (status.statusCode, status.statusMessage)  #772 (line in Coconut source)
    connection.set_timeout(settings.settingsTimeout)  #773 (line in Coconut source)
    connection.send(  #774 (line in Coconut source)
        head  #775 (line in Coconut source)
        + _H.render_headers([  #776 (line in Coconut source)
                *_PLAIN_TEXT,  #778 (line in Coconut source)
                (hContentLength, b"%d" % len(reason)),  #779 (line in Coconut source)
                (hConnection, b"close")])  #780 (line in Coconut source)
        + reason)  #783 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_refuse)  #762 (line in Coconut source)


def _answer(turn: _Turn, app: Application) -> None:  #787 (line in Coconut source)
    """Run the application on a request, dealing with whatever goes wrong."""  #788 (line in Coconut source)
    settings = turn.settings  #789 (line in Coconut source)
    try:  #790 (line in Coconut source)
        unIO(app(turn.request, lambda res: IO(lambda: _respond(turn, res))))  #791 (line in Coconut source)
        if not turn.started:  #792 (line in Coconut source)
            raise RuntimeError("the application didn't respond")  #793 (line in Coconut source)
    except SomeAsyncException:  #794 (line in Coconut source)
        raise  #795 (line in Coconut source)
    except Exception as exc:  #796 (line in Coconut source)
        _tell(settings, Just(turn.request), exc)  #797 (line in Coconut source)
        if turn.started:  #798 (line in Coconut source)
            # (it's too late to say so, except by ending early)
            turn.keep = False  # NOQA (a request's state)  #800 (line in Coconut source)
        else:  #801 (line in Coconut source)
            _send_response(turn, settings.settingsOnExceptionResponse(exc))  #802 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer)  #787 (line in Coconut source)


@_coconut_tco  #805 (line in Coconut source)
def _serve_one(  #805 (line in Coconut source)
    connection: _H.Connection,  #806 (line in Coconut source)
    settings: Settings,  #807 (line in Coconut source)
    app: Application,  #808 (line in Coconut source)
    addr: SockAddr,  #809 (line in Coconut source)
    is_secure: bool  #810 (line in Coconut source)
    ) -> bool:  #811 (line in Coconut source)
    """Deal with a request, returning whether there can be another."""  #812 (line in Coconut source)
    try:  #813 (line in Coconut source)
        turn = _Turn(connection, settings, addr, is_secure)  #814 (line in Coconut source)
    except _H.ClosedEarly:  #815 (line in Coconut source)
        return False  #816 (line in Coconut source)
    except _H.HttpError as err:  #817 (line in Coconut source)
        _refuse(connection, settings, err)  #818 (line in Coconut source)
        return False  #819 (line in Coconut source)
    _answer(turn, app)  #820 (line in Coconut source)
    if TYPE_CHECKING:  #821 (line in Coconut source)
        return turn.keep and turn.skip_body()  #821 (line in Coconut source)
    else:  #821 (line in Coconut source)
        _coconut_tail_operand_0 = turn.keep  #821 (line in Coconut source)
        if not _coconut_tail_operand_0:  #821 (line in Coconut source)
            return _coconut_tail_operand_0  #821 (line in Coconut source)
        return _coconut_tail_call_of(turn.skip_body)()  #821 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_serve_one)  #805 (line in Coconut source)


def _serve(  #824 (line in Coconut source)
    connection: _H.Connection,  #825 (line in Coconut source)
    settings: Settings,  #826 (line in Coconut source)
    app: Application,  #827 (line in Coconut source)
    addr: SockAddr,  #828 (line in Coconut source)
    is_secure: bool  #829 (line in Coconut source)
    ) -> None:  #830 (line in Coconut source)
    try:  #831 (line in Coconut source)
        if is_secure:  #832 (line in Coconut source)
            connection.set_timeout(settings.settingsTimeout)  #833 (line in Coconut source)
            connection.handshake()  #834 (line in Coconut source)
        if unIO(settings.settingsOnOpen(addr)):  #835 (line in Coconut source)
            try:  #836 (line in Coconut source)
                while _serve_one(connection, settings, app, addr, is_secure):  #837 (line in Coconut source)
                    pass  #837 (line in Coconut source)
                connection.finish()  #838 (line in Coconut source)
            finally:  #839 (line in Coconut source)
                unIO(settings.settingsOnClose(addr))  #840 (line in Coconut source)
    except (OSError, _H.HttpError):  #841 (line in Coconut source)
        # (the client went away, or stopped sending or receiving)
        pass  #843 (line in Coconut source)
    finally:  #844 (line in Coconut source)
        connection.close()  #845 (line in Coconut source)


# Listening:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_serve)  #824 (line in Coconut source)


class _Live():  #851 (line in Coconut source)
    """How many connections there are."""  #852 (line in Coconut source)
    __slots__ = ("_count", "_lock")  #853 (line in Coconut source)

    def __init__(self) -> None:  #855 (line in Coconut source)
        self._count = 0  # NOQA (how many there are)  #856 (line in Coconut source)
        self._lock = _threading.Lock()  # NOQA (which the count needs)  #857 (line in Coconut source)


    def _add(self, n: int) -> None:  #859 (line in Coconut source)
        with self._lock:  #860 (line in Coconut source)
            self._count += n  # NOQA (how many there are)  #861 (line in Coconut source)


    def running(self, func: _coconut.typing.Callable[[], None]) -> None:  #863 (line in Coconut source)
        _masked(lambda: self._add(1))  #864 (line in Coconut source)
        try:  #865 (line in Coconut source)
            func()  #866 (line in Coconut source)
        finally:  #867 (line in Coconut source)
            _masked(lambda: self._add(-1))  #868 (line in Coconut source)


    def wait(self, seconds: float) -> None:  #870 (line in Coconut source)
        deadline = _time.monotonic() + seconds  #871 (line in Coconut source)
        _masked(lambda: _wait_until(  #872 (line in Coconut source)
            lambda: _time.sleep(0.01),  #873 (line in Coconut source)
            lambda: not self._count or _time.monotonic() > deadline,  #874 (line in Coconut source)
            lambda: RuntimeError("no connections")))  #875 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #872 (line in Coconut source)

@_coconut_tco  #879 (line in Coconut source)
def _address(addr: T.Any) -> SockAddr:  #879 (line in Coconut source)
    if (_coconut.isinstance)(addr, tuple):  #880 (line in Coconut source)
        return _coconut_tail_call_of(SockAddr)(addr[0], addr[1])  #880 (line in Coconut source)
    return _coconut_tail_call_of(SockAddr)(str(addr), 0)  #880 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_address)  #879 (line in Coconut source)


def _bind(settings: Settings) -> T.Any:  #884 (line in Coconut source)
    host = {"*": "0.0.0.0", "*4": "0.0.0.0", "!4": "0.0.0.0", "*6": "::", "!6": "::"}.get(  #885 (line in Coconut source)
        settings.settingsHost, settings.settingsHost)  #886 (line in Coconut source)
    found = _socket.getaddrinfo(  #888 (line in Coconut source)
        host, settings.settingsPort, type=_socket.SOCK_STREAM, flags=_socket.AI_PASSIVE)  #889 (line in Coconut source)
    family, kind, protocol, _name, addr = found[0]  #891 (line in Coconut source)
    sock = _socket.socket(family, kind, protocol)  #892 (line in Coconut source)
    try:  #893 (line in Coconut source)
        sock.setsockopt(_socket.SOL_SOCKET, _socket.SO_REUSEADDR, 1)  #894 (line in Coconut source)
        sock.bind(addr)  #895 (line in Coconut source)
        sock.listen(2048)  #896 (line in Coconut source)
    except BaseException:  #897 (line in Coconut source)
        sock.close()  #898 (line in Coconut source)
        raise  #899 (line in Coconut source)
    return sock  #900 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bind)  #884 (line in Coconut source)


if TYPE_CHECKING:  #903 (line in Coconut source)
    _Wrap = _coconut.TypeAliasType("_Wrap", '_coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, bool])]')  # type: _coconut.typing.TypeAlias  #903 (line in Coconut source)
else:  #903 (line in Coconut source)
    _Wrap = _coconut_type_alias('_Wrap', '_coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, bool])]', _coconut.globals())  #903 (line in Coconut source)



def _listen(settings: Settings, sock: T.Any, wrap: _Wrap, app: Application) -> None:  #906 (line in Coconut source)
    """Accept connections until it's told to stop."""  #907 (line in Coconut source)
    stopping = _threading.Event()  #908 (line in Coconut source)
    live = _Live()  #909 (line in Coconut source)
    sock.setblocking(False)  #910 (line in Coconut source)
    unIO(settings.settingsInstallShutdownHandler(IO(lambda: ((__coconut_none_coalesce_2__ if (__coconut_none_coalesce_2__ := stopping.set()) else () if __coconut_none_coalesce_2__ is None else __coconut_none_coalesce_2__) if TYPE_CHECKING else () if (__coconut_none_coalesce_2__ := stopping.set()) is None else __coconut_none_coalesce_2__))))  #911 (line in Coconut source)
    unIO(settings.settingsBeforeMainLoop)  #912 (line in Coconut source)

    def start(client: T.Any, addr: SockAddr) -> None:  #914 (line in Coconut source)
        def serve() -> None:  #915 (line in Coconut source)
            wrapped, is_secure = wrap(client)  #916 (line in Coconut source)
            _serve(_H.Connection(wrapped), settings, app, addr, is_secure)  #917 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(serve)  #915 (line in Coconut source)


        client.setsockopt(_socket.IPPROTO_TCP, _socket.TCP_NODELAY, 1) if client.family != getattr(  #919 (line in Coconut source)
            _socket, "AF_UNIX", None  #920 (line in Coconut source)
            ) else None  #921 (line in Coconut source)
        unIO(forkIO(IO(lambda: live.running(serve))))  #922 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(start, None, lambda: {"T": lambda: T, "SockAddr": lambda: SockAddr})  #914 (line in Coconut source)


    while not stopping.is_set():  #924 (line in Coconut source)
        (None if (__coconut_none_coalesce_3__ := _H.accept(sock, "Network.Wai.Handler.Warp")) is None else _coconut_star_pipe(__coconut_none_coalesce_3__, lambda client, addr: start(  #925 (line in Coconut source)
            client, _address(addr))))  #926 (line in Coconut source)
    sock.close()  #928 (line in Coconut source)
    live.wait(maybe(float("inf"), float, settings.settingsGracefulShutdownTimeout))  #929 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_listen)  #906 (line in Coconut source)


@_coconut_tco  #932 (line in Coconut source)
def _run_with(  #932 (line in Coconut source)
    settings: Settings,  #933 (line in Coconut source)
    sock: T.Any,  #934 (line in Coconut source)
    wrap: _Wrap,  #935 (line in Coconut source)
    app: Application  #936 (line in Coconut source)
    ) -> IO[Unit]:  #937 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (() if (__coconut_none_coalesce_4__ := _listen(settings, sock, wrap, app)) is None else __coconut_none_coalesce_4__))  #938 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_with)  #932 (line in Coconut source)


_no_tls: _Wrap = lambda sock: (sock, False)  #941 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #941 (line in Coconut source)


@_coconut_tco  #944 (line in Coconut source)
def runSettingsSocket(settings: Settings, sock: T.Any, app: Application) -> IO[Unit]:  #944 (line in Coconut source)
    """
    runSettingsSocket :: Settings -> Socket -> Application -> IO ()
    -- on a socket (Python's) that's listening already
    """  #948 (line in Coconut source)
    return _coconut_tail_call_of(_run_with)(settings, sock, _no_tls, app)  #949 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSettingsSocket)  #944 (line in Coconut source)


def _listening(settings: Settings) -> _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], IO[Unit]]], IO[Unit]]:  #952 (line in Coconut source)
    return _coconut_lambda_partial(bracket, IO(lambda: _bind(settings)), lambda sock: IO(lambda: ((__coconut_none_coalesce_5__ if (__coconut_none_coalesce_5__ := sock.close()) else () if __coconut_none_coalesce_5__ is None else __coconut_none_coalesce_5__) if TYPE_CHECKING else () if (__coconut_none_coalesce_5__ := sock.close()) is None else __coconut_none_coalesce_5__)))  #953 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_listening)  #952 (line in Coconut source)


@_coconut_tco  #956 (line in Coconut source)
def runSettings(settings: Settings, app: Application) -> IO[Unit]:  #956 (line in Coconut source)
    """
    runSettings :: Settings -> Application -> IO ()
    """  #959 (line in Coconut source)
    return _coconut_tail_call_of(_listening(settings))(lambda sock: runSettingsSocket(settings, sock, app))  #960 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSettings)  #956 (line in Coconut source)


@_coconut_tco  #963 (line in Coconut source)
def run(port: Port, app: Application) -> IO[Unit]:  #963 (line in Coconut source)
    """
    run :: Port -> Application -> IO ()
    -- until the program's interrupted, or this thread's killed
    """  #967 (line in Coconut source)
    return _coconut_tail_call_of(runSettings)(setPort(port, defaultSettings), app)  #968 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #963 (line in Coconut source)


@_coconut_tco  #971 (line in Coconut source)
def runEnv(port: Port, app: Application) -> IO[Unit]:  #971 (line in Coconut source)
    """
    runEnv :: Port -> Application -> IO ()
    -- on the port that the PORT environment variable says, if there is one
    """  #975 (line in Coconut source)
    return _coconut_tail_call_of((bind))(IO(lambda: int(_os.environ.get("PORT", port))), _coconut_complex_partial(run, {1: app}, 2, ()))  #976 (line in Coconut source)


# For tests:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runEnv)  #971 (line in Coconut source)


@_coconut_tco  #982 (line in Coconut source)
def openFreePort() -> IO[(_coconut.typing.Tuple[Port, T.Any])]:  #982 (line in Coconut source)
    """
    openFreePort :: IO (Port, Socket)
    -- a socket, for this computer only, and the port that it's listening on
    """  #986 (line in Coconut source)
    return _coconut_tail_call_of((bind))(IO(lambda: _bind(defaultSettings._replace(settingsHost="127.0.0.1", settingsPort=0))),  #987 (line in Coconut source)
        (lambda sock: IO.__pure__((sock.getsockname()[1], sock))))  #988 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openFreePort)  #982 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #992 (line in Coconut source)

def withApplicationSettings(  #992 (line in Coconut source)
    settings: Settings,  #993 (line in Coconut source)
    make_app: IO[Application],  #994 (line in Coconut source)
    action: _coconut.typing.Callable[[Port], IO[_coconut_typevar_A_0]]  #995 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_0]:  #996 (line in Coconut source)
    """
    withApplicationSettings :: Settings -> IO Application -> (Port -> IO a) -> IO a
    """  #999 (line in Coconut source)
    return T.cast(IO[_coconut_typevar_A_0], (bind)(make_app, _coconut_complex_partial(_serving, {0: settings, 2: action}, 3, ())))  #1000 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withApplicationSettings)  #992 (line in Coconut source)


@_coconut_tco  #1003 (line in Coconut source)
def _serving(  #1003 (line in Coconut source)
    settings: Settings,  #1004 (line in Coconut source)
    app: Application,  #1005 (line in Coconut source)
    action: _coconut.typing.Callable[[Port], IO[T.Any]]  #1006 (line in Coconut source)
    ) -> IO[T.Any]:  #1007 (line in Coconut source)
    @_coconut_tco  #1008 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #1008 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1008 (line in Coconut source)
        if TYPE_CHECKING:  #1008 (line in Coconut source)
            _coconut_match_set_name_port = _coconut.unmatched  #1008 (line in Coconut source)
            _coconut_match_set_name_sock = _coconut.unmatched  #1008 (line in Coconut source)
            port = _coconut.unmatched  #1008 (line in Coconut source)
            sock = _coconut.unmatched  #1008 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1010 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1008 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #1008 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((port, sock))', _coconut_match_args, _coconut_match_kwargs)  #1008 (line in Coconut source)
        _coconut_match_temp_21 = _coconut_match_args[0]  #1008 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 2)):  #1008 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((port, sock))', _coconut_match_args, _coconut_match_kwargs)  #1008 (line in Coconut source)
        _coconut_match_set_name_port = _coconut_match_temp_21[0]  #1008 (line in Coconut source)
        _coconut_match_set_name_sock = _coconut_match_temp_21[1]  #1008 (line in Coconut source)
        if _coconut_match_kwargs:  #1008 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((port, sock))', _coconut_match_args, _coconut_match_kwargs)  #1008 (line in Coconut source)
        port = _coconut_match_set_name_port  #1008 (line in Coconut source)
        sock = _coconut_match_set_name_sock  #1008 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #1008 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((port, sock))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1008 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(  #1010 (line in Coconut source)
                    lambda thread: (port, thread), forkIO(runSettingsSocket(settings, sock, app)))  #1011 (line in Coconut source)

    if TYPE_CHECKING:  #1008 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(killThread(thread)) for [_coconut_wildcard, thread] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1014 (line in Coconut source)
    else:  #1008 (line in Coconut source)
        @_coconut_tco  #1008 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #1008 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1008 (line in Coconut source)
            if TYPE_CHECKING:  #1008 (line in Coconut source)
                _coconut_match_set_name_thread = _coconut.unmatched  #1008 (line in Coconut source)
                thread = _coconut.unmatched  #1008 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1014 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1008 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #1008 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, thread))', _coconut_match_args, _coconut_match_kwargs)  #1008 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_args[0]  #1008 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_22, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_22) == 2)):  #1008 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, thread))', _coconut_match_args, _coconut_match_kwargs)  #1008 (line in Coconut source)
            _coconut_match_set_name_thread = _coconut_match_temp_22[1]  #1008 (line in Coconut source)
            if _coconut_match_kwargs:  #1008 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, thread))', _coconut_match_args, _coconut_match_kwargs)  #1008 (line in Coconut source)
            thread = _coconut_match_set_name_thread  #1008 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #1008 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, thread))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1008 (line in Coconut source)
            return _coconut_tail_call_of(killThread)(thread)  #1014 (line in Coconut source)

    if TYPE_CHECKING:  #1008 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(action(port)) for [port, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1015 (line in Coconut source)
    else:  #1008 (line in Coconut source)
        @_coconut_tco  #1008 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #1008 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1008 (line in Coconut source)
            if TYPE_CHECKING:  #1008 (line in Coconut source)
                _coconut_match_set_name_port = _coconut.unmatched  #1008 (line in Coconut source)
                port = _coconut.unmatched  #1008 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1015 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1008 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #1008 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((port, _))', _coconut_match_args, _coconut_match_kwargs)  #1008 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_match_args[0]  #1008 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_23, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_23) == 2)):  #1008 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((port, _))', _coconut_match_args, _coconut_match_kwargs)  #1008 (line in Coconut source)
            _coconut_match_set_name_port = _coconut_match_temp_23[0]  #1008 (line in Coconut source)
            if _coconut_match_kwargs:  #1008 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((port, _))', _coconut_match_args, _coconut_match_kwargs)  #1008 (line in Coconut source)
            port = _coconut_match_set_name_port  #1008 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #1008 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((port, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1008 (line in Coconut source)
            return _coconut_tail_call_of(action)(port)  #1015 (line in Coconut source)

    return _coconut_tail_call_of(bracket)(  #1008 (line in Coconut source)
        (bind)  #1009 (line in Coconut source)
        (  #1008 (line in Coconut source)
        openFreePort(), (_coconut_lambda_0)),  #1009 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(killThread(thread)) for [_coconut_wildcard, thread] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)),  #1014 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(action(port)) for [port, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)))  #1015 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_serving)  #1003 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #1019 (line in Coconut source)

@_coconut_tco  #1023 (line in Coconut source)
def withApplication(make_app: IO[Application], action: _coconut.typing.Callable[[Port], IO[_coconut_typevar_A_1]]) -> IO[_coconut_typevar_A_1]:  #1019 (line in Coconut source)
    """
    withApplication :: IO Application -> (Port -> IO a) -> IO a
    -- runs the action with a server for the application on a free port
    """  #1023 (line in Coconut source)
    return _coconut_tail_call_of(withApplicationSettings)(defaultSettings, make_app, action)  #1024 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withApplication)  #1019 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #1027 (line in Coconut source)

@_coconut_tco  #1034 (line in Coconut source)
def testWithApplicationSettings(  #1027 (line in Coconut source)
    settings: Settings,  #1028 (line in Coconut source)
    make_app: IO[Application],  #1029 (line in Coconut source)
    action: _coconut.typing.Callable[[Port], IO[_coconut_typevar_A_2]]  #1030 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_2]:  #1031 (line in Coconut source)
    """
    testWithApplicationSettings :: Settings -> IO Application -> (Port -> IO a) -> IO a
    """  #1034 (line in Coconut source)
    return _coconut_tail_call_of(_test_with)(settings, make_app, action)  #1035 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testWithApplicationSettings)  #1027 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #1039 (line in Coconut source)

@do  #1038 (line in Coconut source)
@_coconut_lazy_annotated  #1039 (line in Coconut source)
async def _test_with(  #1039 (line in Coconut source)
    settings: Settings,  #1040 (line in Coconut source)
    make_app: IO[Application],  #1041 (line in Coconut source)
    action: _coconut.typing.Callable[[Port], IO[_coconut_typevar_A_3]]  #1042 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_3]:  #1043 (line in Coconut source)
    caller = await myThreadId  #1044 (line in Coconut source)
    # a connection can go on failing once the action is done, when it's nobody's business any more
    wanted = await newMVar(True)  #1046 (line in Coconut source)
    return withApplicationSettings(  #1047 (line in Coconut source)
        setOnException(  #1048 (line in Coconut source)
            lambda _req, exc: withMVar(wanted, lambda still: (  #1049 (line in Coconut source)
                throwTo(caller, exc) if still and defaultShouldDisplayException(exc)  #1050 (line in Coconut source)
                else IO.__pure__(()))),  #1051 (line in Coconut source)
            settings),  #1053 (line in Coconut source)
        make_app,  #1055 (line in Coconut source)
        lambda port: (finally_)(action(port), swapMVar(wanted, False)))  #1056 (line in Coconut source)



_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #1060 (line in Coconut source)

@_coconut_tco  #1064 (line in Coconut source)
def testWithApplication(make_app: IO[Application], action: _coconut.typing.Callable[[Port], IO[_coconut_typevar_A_4]]) -> IO[_coconut_typevar_A_4]:  #1060 (line in Coconut source)
    """
    testWithApplication :: IO Application -> (Port -> IO a) -> IO a
    -- withApplication, for tests: what the application throws, this does too
    """  #1064 (line in Coconut source)
    return _coconut_tail_call_of(testWithApplicationSettings)(defaultSettings, make_app, action)  #1065 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testWithApplication)  #1060 (line in Coconut source)


__all__ = [  #1068 (line in Coconut source)
    "Port",  #1069 (line in Coconut source)
    "HostPreference",  #1070 (line in Coconut source)
    "warpVersion",  #1071 (line in Coconut source)
    "InvalidRequest",  #1072 (line in Coconut source)
    "defaultShouldDisplayException",  #1073 (line in Coconut source)
    "defaultOnException",  #1074 (line in Coconut source)
    "defaultOnExceptionResponse",  #1075 (line in Coconut source)
    "exceptionResponseForDebug",  #1076 (line in Coconut source)
    "Settings",  #1077 (line in Coconut source)
    "defaultSettings",  #1078 (line in Coconut source)
    "setPort",  #1079 (line in Coconut source)
    "setHost",  #1080 (line in Coconut source)
    "setOnException",  #1081 (line in Coconut source)
    "setOnExceptionResponse",  #1082 (line in Coconut source)
    "setOnOpen",  #1083 (line in Coconut source)
    "setOnClose",  #1084 (line in Coconut source)
    "setTimeout",  #1085 (line in Coconut source)
    "setBeforeMainLoop",  #1086 (line in Coconut source)
    "setNoParsePath",  #1087 (line in Coconut source)
    "setInstallShutdownHandler",  #1088 (line in Coconut source)
    "setGracefulShutdownTimeout",  #1089 (line in Coconut source)
    "setServerName",  #1090 (line in Coconut source)
    "setMaximumBodyFlush",  #1091 (line in Coconut source)
    "setLogger",  #1092 (line in Coconut source)
    "setAltSvc",  #1093 (line in Coconut source)
    "getPort",  #1094 (line in Coconut source)
    "getHost",  #1095 (line in Coconut source)
    "runSettingsSocket",  #1096 (line in Coconut source)
    "runSettings",  #1097 (line in Coconut source)
    "run",  #1098 (line in Coconut source)
    "runEnv",  #1099 (line in Coconut source)
    "openFreePort",  #1100 (line in Coconut source)
    "withApplicationSettings",  #1101 (line in Coconut source)
    "withApplication",  #1102 (line in Coconut source)
    "testWithApplicationSettings",  #1103 (line in Coconut source)
    "testWithApplication"]  #1104 (line in Coconut source)
