#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfabf5613

# Compiled with Coconut version 3.4.0-post_dev140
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
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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
from prelude.base.io import IO  #36 (line in Coconut source)
from prelude.base.io import unIO  #36 (line in Coconut source)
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
from prelude.Network.Wai import responseLBS  #82 (line in Coconut source)
from prelude.Network.Wai import responseStatus  #82 (line in Coconut source)
from prelude.Network.Wai.Internal import _pieces_of  #99 (line in Coconut source)
from prelude.System.IO import hPutStr  #100 (line in Coconut source)
from prelude.System.IO import stderr  #100 (line in Coconut source)


#: type Port = Int
if TYPE_CHECKING:  #104 (line in Coconut source)
    Port = _coconut.TypeAliasType("Port", 'int')  # type: _coconut.typing.TypeAlias  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    Port = _coconut_type_alias('Port', 'int', _coconut.globals())  #104 (line in Coconut source)

#: type HostPreference
#: -- a host or an address, or "*" or "*4" for any IPv4 one, or "*6" for any
#: --  IPv6 one
if TYPE_CHECKING:  #108 (line in Coconut source)
    HostPreference = _coconut.TypeAliasType("HostPreference", 'str')  # type: _coconut.typing.TypeAlias  #108 (line in Coconut source)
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


def defaultShouldDisplayException(exc: BaseException) -> bool:  #124 (line in Coconut source)
    """
    defaultShouldDisplayException :: SomeException -> Bool
    -- not if it only says that the client went away, or sent something
    --  that isn't a request
    """  #129 (line in Coconut source)
    return not (isinstance)(exc, (  #130 (line in Coconut source)
        SomeAsyncException, InvalidRequest, ConnectionError, TimeoutError))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultShouldDisplayException)  #124 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def defaultOnException(req: Maybe[Request], exc: BaseException) -> IO[Unit]:  #135 (line in Coconut source)
    """
    defaultOnException :: Maybe Request -> SomeException -> IO ()
    -- prints it, with where it's from, to stderr
    """  #139 (line in Coconut source)
    if (defaultShouldDisplayException(exc)):  #141 (line in Coconut source)
        return _coconut_tail_call_of(hPutStr)(stderr, "".join(_traceback.format_exception(type(exc), exc, exc.__traceback__)))  #140 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(())  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultOnException)  #135 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def defaultOnExceptionResponse(exc: BaseException) -> Response:  #145 (line in Coconut source)
    """
    defaultOnExceptionResponse :: SomeException -> Response
    -- which doesn't say what went wrong, as that could be a secret
    """  #149 (line in Coconut source)
    if (_coconut.isinstance)(exc, InvalidRequest):  #150 (line in Coconut source)
        return _coconut_tail_call_of(responseLBS)(badRequest400, _PLAIN_TEXT, b"Bad Request")  #150 (line in Coconut source)
    return _coconut_tail_call_of(responseLBS)(internalServerError500, _PLAIN_TEXT, b"Something went wrong")  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultOnExceptionResponse)  #145 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def exceptionResponseForDebug(exc: BaseException) -> Response:  #155 (line in Coconut source)
    """
    exceptionResponseForDebug :: SomeException -> Response
    -- which does say
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(responseLBS)(  #160 (line in Coconut source)
        internalServerError500,  #161 (line in Coconut source)
        _PLAIN_TEXT,  #162 (line in Coconut source)
        f"Exception: {type(exc).__name__}: {exc}".encode())  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exceptionResponseForDebug)  #155 (line in Coconut source)


_PLAIN_TEXT: _coconut.typing.Sequence[Header] = [(hContentType, b"text/plain; charset=utf-8"),]  #167 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #167 (line in Coconut source)


class Settings(_coconut.NamedTuple("Settings", [("settingsPort", 'Port'), ("settingsHost", 'HostPreference'), ("settingsOnException", '_coconut.typing.Callable[[Maybe[Request], BaseException], IO[Unit]]'), ("settingsOnExceptionResponse", '_coconut.typing.Callable[[BaseException], Response]'), ("settingsOnOpen", '_coconut.typing.Callable[[SockAddr], IO[bool]]'), ("settingsOnClose", '_coconut.typing.Callable[[SockAddr], IO[Unit]]'), ("settingsTimeout", 'int'), ("settingsBeforeMainLoop", 'IO[T.Any]'), ("settingsNoParsePath", 'bool'), ("settingsInstallShutdownHandler", '_coconut.typing.Callable[[IO[Unit]], IO[T.Any]]'), ("settingsServerName", 'bytes'), ("settingsMaximumBodyFlush", 'Maybe[int]'), ("settingsLogger", '_coconut.typing.Callable[[Request, Status, Maybe[int]], IO[T.Any]]'), ("settingsGracefulShutdownTimeout", 'Maybe[int]'), ("settingsAltSvc", 'Maybe[bytes]')])):  #170 (line in Coconut source)
    """
    data Settings
    -- see defaultSettings, and the functions that change one: setPort, ...
    """  #194 (line in Coconut source)

    __slots__ = ()  #170 (line in Coconut source)
    _coconut_is_data = True  #170 (line in Coconut source)
    __match_args__ = ('settingsPort', 'settingsHost', 'settingsOnException', 'settingsOnExceptionResponse', 'settingsOnOpen', 'settingsOnClose', 'settingsTimeout', 'settingsBeforeMainLoop', 'settingsNoParsePath', 'settingsInstallShutdownHandler', 'settingsServerName', 'settingsMaximumBodyFlush', 'settingsLogger', 'settingsGracefulShutdownTimeout', 'settingsAltSvc')  #170 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #170 (line in Coconut source)
    def __eq__(self, other):  #170 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #170 (line in Coconut source)
    def __hash__(self):  #170 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #170 (line in Coconut source)
    if not TYPE_CHECKING:  #170 (line in Coconut source)
        settingsPort: Port  #170 (line in Coconut source)
        settingsHost: HostPreference  #170 (line in Coconut source)
        settingsOnException: _coconut.typing.Callable[[Maybe[Request], BaseException], IO[Unit]]  #170 (line in Coconut source)
        settingsOnExceptionResponse: _coconut.typing.Callable[[BaseException], Response]  #170 (line in Coconut source)
        settingsOnOpen: _coconut.typing.Callable[[SockAddr], IO[bool]]  #170 (line in Coconut source)
        settingsOnClose: _coconut.typing.Callable[[SockAddr], IO[Unit]]  #170 (line in Coconut source)
        settingsTimeout: int  #170 (line in Coconut source)
        settingsBeforeMainLoop: IO[T.Any]  #170 (line in Coconut source)
        settingsNoParsePath: bool  #170 (line in Coconut source)
        settingsInstallShutdownHandler: _coconut.typing.Callable[[IO[Unit]], IO[T.Any]]  #170 (line in Coconut source)
        settingsServerName: bytes  #170 (line in Coconut source)
        settingsMaximumBodyFlush: Maybe[int]  #170 (line in Coconut source)
        settingsLogger: _coconut.typing.Callable[[Request, Status, Maybe[int]], IO[T.Any]]  #170 (line in Coconut source)
        settingsGracefulShutdownTimeout: Maybe[int]  #170 (line in Coconut source)
        settingsAltSvc: Maybe[bytes]  #170 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #170 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #170 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #170 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #170 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (settingsPort, settingsHost, settingsOnException, settingsOnExceptionResponse, settingsOnOpen, settingsOnClose, settingsTimeout, settingsBeforeMainLoop, settingsNoParsePath, settingsInstallShutdownHandler, settingsServerName, settingsMaximumBodyFlush, settingsLogger, settingsGracefulShutdownTimeout, settingsAltSvc,) = _coconut.data_field_getters(15)  #170 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #170 (line in Coconut source)
    def __new__(cls,  #170 (line in Coconut source)
        settingsPort: Port=3000,  #171 (line in Coconut source)
        settingsHost: HostPreference="*4",  #172 (line in Coconut source)
        settingsOnException: _coconut.typing.Callable[[Maybe[Request], BaseException], IO[  #173 (line in Coconut source)
            Unit]  #174 (line in Coconut source)
        ]=defaultOnException,  #175 (line in Coconut source)
        settingsOnExceptionResponse: _coconut.typing.Callable[[BaseException], Response]=defaultOnExceptionResponse,  #176 (line in Coconut source)
        settingsOnOpen: _coconut.typing.Callable[[SockAddr], IO[bool]]=const(IO.__pure__(True)),  #177 (line in Coconut source)
        settingsOnClose: _coconut.typing.Callable[[SockAddr], IO[Unit]]=const(IO.__pure__(())),  #178 (line in Coconut source)
        settingsTimeout: int=30,  #179 (line in Coconut source)
        settingsBeforeMainLoop: IO[T.Any]=IO.__pure__(()),  #180 (line in Coconut source)
        settingsNoParsePath: bool=False,  #181 (line in Coconut source)
        settingsInstallShutdownHandler: _coconut.typing.Callable[[IO[Unit]], IO[T.Any]]=const(IO.__pure__(())),  #182 (line in Coconut source)
        settingsServerName: bytes=b"Warp/" + warpVersion.encode(),  #183 (line in Coconut source)
        settingsMaximumBodyFlush: Maybe[int]=Just(8192),  #184 (line in Coconut source)
        settingsLogger: _coconut.typing.Callable[[Request, Status, Maybe[int]], IO[  #185 (line in Coconut source)
            T.Any]]=  #186 (line in Coconut source)
        lambda _, _status, _size: IO.__pure__(()),  #187 (line in Coconut source)
        settingsGracefulShutdownTimeout: Maybe[int]=nothing,  #188 (line in Coconut source)
        settingsAltSvc: Maybe[bytes]=nothing):  #189 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (settingsPort, settingsHost, settingsOnException, settingsOnExceptionResponse, settingsOnOpen, settingsOnClose, settingsTimeout, settingsBeforeMainLoop, settingsNoParsePath, settingsInstallShutdownHandler, settingsServerName, settingsMaximumBodyFlush, settingsLogger, settingsGracefulShutdownTimeout, settingsAltSvc))  #170 (line in Coconut source)
    if not TYPE_CHECKING:  #170 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11], 12: __new__.__defaults__[12], 13: __new__.__defaults__[13], 14: __new__.__defaults__[14]}  #170 (line in Coconut source)
        _field_defaults = {"settingsPort": __new__.__defaults__[0], "settingsHost": __new__.__defaults__[1], "settingsOnException": __new__.__defaults__[2], "settingsOnExceptionResponse": __new__.__defaults__[3], "settingsOnOpen": __new__.__defaults__[4], "settingsOnClose": __new__.__defaults__[5], "settingsTimeout": __new__.__defaults__[6], "settingsBeforeMainLoop": __new__.__defaults__[7], "settingsNoParsePath": __new__.__defaults__[8], "settingsInstallShutdownHandler": __new__.__defaults__[9], "settingsServerName": __new__.__defaults__[10], "settingsMaximumBodyFlush": __new__.__defaults__[11], "settingsLogger": __new__.__defaults__[12], "settingsGracefulShutdownTimeout": __new__.__defaults__[13], "settingsAltSvc": __new__.__defaults__[14]}  #170 (line in Coconut source)

    def __repr__(self) -> str:  #196 (line in Coconut source)
        return f"<Settings {self.settingsHost}:{self.settingsPort}>"  #196 (line in Coconut source)


    #: defaultSettings :: Settings

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('settingsPort', 'settingsHost', 'settingsOnException', 'settingsOnExceptionResponse', 'settingsOnOpen', 'settingsOnClose', 'settingsTimeout', 'settingsBeforeMainLoop', 'settingsNoParsePath', 'settingsInstallShutdownHandler', 'settingsServerName', 'settingsMaximumBodyFlush', 'settingsLogger', 'settingsGracefulShutdownTimeout', 'settingsAltSvc'))  #196 (line in Coconut source)

defaultSettings: Settings = Settings()  #200 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #200 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def setPort(port: Port, settings: Settings) -> Settings:  #203 (line in Coconut source)
    """
    setPort :: Port -> Settings -> Settings
    -- 3000 by default
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsPort=port)  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setPort)  #203 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def setHost(host: HostPreference, settings: Settings) -> Settings:  #211 (line in Coconut source)
    """
    setHost :: HostPreference -> Settings -> Settings
    -- which addresses to listen on: "*4", the default, is all of them, and
    --  "127.0.0.1" is only for this computer
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsHost=host)  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setHost)  #211 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def setOnException(  #220 (line in Coconut source)
    handler: _coconut.typing.Callable[[Maybe[Request], BaseException], IO[Unit]],  #221 (line in Coconut source)
    settings: Settings  #222 (line in Coconut source)
    ) -> Settings:  #223 (line in Coconut source)
    """
    setOnException :: (Maybe Request -> SomeException -> IO ()) -> Settings -> Settings
    """  #226 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsOnException=handler)  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOnException)  #220 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def setOnExceptionResponse(  #230 (line in Coconut source)
    handler: _coconut.typing.Callable[[BaseException], Response],  #231 (line in Coconut source)
    settings: Settings  #232 (line in Coconut source)
    ) -> Settings:  #233 (line in Coconut source)
    """
    setOnExceptionResponse :: (SomeException -> Response) -> Settings -> Settings
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsOnExceptionResponse=handler)  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOnExceptionResponse)  #230 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def setOnOpen(handler: _coconut.typing.Callable[[SockAddr], IO[bool]], settings: Settings) -> Settings:  #240 (line in Coconut source)
    """
    setOnOpen :: (SockAddr -> IO Bool) -> Settings -> Settings
    -- called for each connection, which is closed if it gives False
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsOnOpen=handler)  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOnOpen)  #240 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def setOnClose(handler: _coconut.typing.Callable[[SockAddr], IO[Unit]], settings: Settings) -> Settings:  #248 (line in Coconut source)
    """
    setOnClose :: (SockAddr -> IO ()) -> Settings -> Settings
    """  #251 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsOnClose=handler)  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOnClose)  #248 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def setTimeout(seconds: int, settings: Settings) -> Settings:  #255 (line in Coconut source)
    """
    setTimeout :: Int -> Settings -> Settings
    -- how many seconds to wait for the client, 30 by default
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsTimeout=seconds)  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setTimeout)  #255 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def setBeforeMainLoop(action: IO[T.Any], settings: Settings) -> Settings:  #263 (line in Coconut source)
    """
    setBeforeMainLoop :: IO () -> Settings -> Settings
    -- what to do once it's listening
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsBeforeMainLoop=action)  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setBeforeMainLoop)  #263 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def setNoParsePath(no_parse: bool, settings: Settings) -> Settings:  #271 (line in Coconut source)
    """
    setNoParsePath :: Bool -> Settings -> Settings
    -- leave requests' pathInfo empty
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsNoParsePath=no_parse)  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setNoParsePath)  #271 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def setInstallShutdownHandler(  #279 (line in Coconut source)
    install: _coconut.typing.Callable[[IO[Unit]], IO[T.Any]],  #280 (line in Coconut source)
    settings: Settings  #281 (line in Coconut source)
    ) -> Settings:  #282 (line in Coconut source)
    """
    setInstallShutdownHandler :: (IO () -> IO ()) -> Settings -> Settings
    -- given an action that has the server stop listening, and end once the
    --  connections that there are do, or once setGracefulShutdownTimeout is up
    """  #287 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsInstallShutdownHandler=install)  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setInstallShutdownHandler)  #279 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def setGracefulShutdownTimeout(seconds: Maybe[int], settings: Settings) -> Settings:  #291 (line in Coconut source)
    """
    setGracefulShutdownTimeout :: Maybe Int -> Settings -> Settings
    """  #294 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsGracefulShutdownTimeout=seconds)  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setGracefulShutdownTimeout)  #291 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def setServerName(name: bytes, settings: Settings) -> Settings:  #298 (line in Coconut source)
    """
    setServerName :: ByteString -> Settings -> Settings
    -- for the Server header, which there isn't one of if this is empty
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsServerName=name)  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setServerName)  #298 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def setMaximumBodyFlush(size: Maybe[int], settings: Settings) -> Settings:  #306 (line in Coconut source)
    """
    setMaximumBodyFlush :: Maybe Int -> Settings -> Settings
    -- how much of a body that the application didn't read to skip over, so
    --  that the connection can be used again
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsMaximumBodyFlush=size)  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setMaximumBodyFlush)  #306 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def setLogger(  #315 (line in Coconut source)
    logger: _coconut.typing.Callable[[Request, Status, Maybe[int]], IO[T.Any]],  #316 (line in Coconut source)
    settings: Settings  #317 (line in Coconut source)
    ) -> Settings:  #318 (line in Coconut source)
    """
    setLogger :: (Request -> Status -> Maybe Integer -> IO ()) -> Settings -> Settings
    -- called for each response, with the size of its file if it has one
    """  #322 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsLogger=logger)  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLogger)  #315 (line in Coconut source)


@_coconut_tco  #326 (line in Coconut source)
def setAltSvc(value: bytes, settings: Settings) -> Settings:  #326 (line in Coconut source)
    """
    setAltSvc :: ByteString -> Settings -> Settings
    """  #329 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(settingsAltSvc=Just(value))  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setAltSvc)  #326 (line in Coconut source)


def getPort(settings: Settings) -> Port:  #333 (line in Coconut source)
    """
    getPort :: Settings -> Port
    """  #336 (line in Coconut source)
    return settings.settingsPort  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getPort)  #333 (line in Coconut source)


def getHost(settings: Settings) -> HostPreference:  #340 (line in Coconut source)
    """
    getHost :: Settings -> HostPreference
    """  #343 (line in Coconut source)
    return settings.settingsHost  #344 (line in Coconut source)


# Receiving requests:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getHost)  #340 (line in Coconut source)


_BAD_LINE = _H.HttpError("the first line isn't that of a request")  #349 (line in Coconut source)


def _parse_request_line(line: bytes) -> (_coconut.typing.Tuple[bytes, bytes, HttpVersion]):  #352 (line in Coconut source)
    parts = line.split(b" ")  #353 (line in Coconut source)
    if (  #354 (line in Coconut source)
        len(parts) != 3  #355 (line in Coconut source)
        or not _H._NAME.fullmatch(parts[0])  #356 (line in Coconut source)
        or any((c <= 0x20 or c == 0x7f for c in parts[1]))  #357 (line in Coconut source)
        or not parts[1]):  #358 (line in Coconut source)
        raise _BAD_LINE  #360 (line in Coconut source)
    major, dot, minor = (  #361 (line in Coconut source)
        parts[2].removeprefix(b"HTTP/").partition(b".")  #362 (line in Coconut source)
        if parts[2].startswith(b"HTTP/")  #363 (line in Coconut source)
        else (b"", b"", b""))  #364 (line in Coconut source)
    if not (dot and major == b"1" and minor.isdigit()):  #366 (line in Coconut source)
        raise _BAD_LINE  #367 (line in Coconut source)
    return (parts[0], parts[1], http10 if int(minor) == 0 else http11)  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_request_line)  #352 (line in Coconut source)


def _body_pieces(connection: _H.Connection, headers: _coconut.typing.Sequence[Header]) -> (_coconut.typing.Tuple[_coconut.typing.Iterable[bytes], T.Any]):  #371 (line in Coconut source)
    """The pieces of a request's body, and how long it is."""  #372 (line in Coconut source)
    size = _H.content_length(headers)  #373 (line in Coconut source)
    if _H.header_values(b"transfer-encoding", headers):  #374 (line in Coconut source)
        # (with both, two servers could disagree about where the next request starts)
        if size is not None or not _H.is_chunked(headers):  #376 (line in Coconut source)
            raise _H.HttpError("the body's length isn't clear")  #377 (line in Coconut source)
        return (_H.in_chunks(connection), ChunkedBody())  #378 (line in Coconut source)
    return (_H.with_length(connection, size or 0), KnownLength(size or 0))  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_body_pieces)  #371 (line in Coconut source)


class _Turn():  #382 (line in Coconut source)
    """One request on a connection, and what's happened to it."""  #383 (line in Coconut source)
    __slots__ = (  #384 (line in Coconut source)
        "connection",  #385 (line in Coconut source)
        "settings",  #386 (line in Coconut source)
        "request",  #387 (line in Coconut source)
        "pieces",  #388 (line in Coconut source)
        "started",  #389 (line in Coconut source)
        "keep",  #390 (line in Coconut source)
        "awaits_continue")  #391 (line in Coconut source)

    def __init__(  #394 (line in Coconut source)
        self,  #395 (line in Coconut source)
        connection: _H.Connection,  #396 (line in Coconut source)
        settings: Settings,  #397 (line in Coconut source)
        addr: SockAddr,  #398 (line in Coconut source)
        is_secure: bool  #399 (line in Coconut source)
        ) -> None:  #400 (line in Coconut source)
        connection.set_timeout(settings.settingsTimeout)  #401 (line in Coconut source)
        # (an empty line before a request is ignored)
        line = _H.read_line(connection) or _H.read_line(connection)  #403 (line in Coconut source)
        method, target, version = _parse_request_line(line)  #404 (line in Coconut source)
        headers = _H.read_headers(connection)  #405 (line in Coconut source)
        pieces, size = _body_pieces(connection, headers)  #406 (line in Coconut source)
        path, question, query = extractPath(target).partition(b"?")  #407 (line in Coconut source)
        options = _H.header_tokens(b"connection", headers)  #408 (line in Coconut source)
        self.connection = connection  # NOQA (a request's state)  #409 (line in Coconut source)
        self.settings = settings  # NOQA (a request's state)  #410 (line in Coconut source)
        self.pieces = iter(pieces)  # NOQA (a request's state)  #411 (line in Coconut source)
        self.started = False  # NOQA (whether there's been a response)  #412 (line in Coconut source)
        self.keep = b"close" not in options and (version == http11 or b"keep-alive" in options)  # NOQA (whether to go on)  #413 (line in Coconut source)
        self.awaits_continue = version == http11 and b"100-continue" in _H.header_tokens(b"expect", headers)  # NOQA (as above)  #414 (line in Coconut source)
        self.request = Request(requestMethod=method, httpVersion=version, rawPathInfo=path, rawQueryString=question + query, requestHeaders=headers, isSecure=is_secure, remoteHost=addr, pathInfo=[] if settings.settingsNoParsePath else decodePathSegments(path), queryString=parseQuery(query), requestBody=IO(self.read_body), requestBodyLength=size)  # NOQA (a request's state)  #415 (line in Coconut source)


    def read_body(self) -> bytes:  #429 (line in Coconut source)
        """The next piece of the body, or b"" at the end."""  #430 (line in Coconut source)
        if self.awaits_continue and not self.started:  #431 (line in Coconut source)
            # (the client's waiting to be told whether to send it)
            self.connection.send(b"HTTP/1.1 100 Continue\r\n\r\n")  #433 (line in Coconut source)
        self.awaits_continue = False  # NOQA (it only needs that once)  #434 (line in Coconut source)
        self.connection.set_timeout(self.settings.settingsTimeout)  #435 (line in Coconut source)
        return next(self.pieces, b"")  #436 (line in Coconut source)


    def send(self, data: bytes) -> None:  #438 (line in Coconut source)
        self.connection.set_timeout(self.settings.settingsTimeout)  #439 (line in Coconut source)
        self.connection.send(data)  #440 (line in Coconut source)


    @_coconut_tco  #442 (line in Coconut source)
    def skip_body(self) -> bool:  #442 (line in Coconut source)
        """Skip what's left of the body, unless there's too much, returning whether it did."""  #443 (line in Coconut source)
        if self.awaits_continue:  #444 (line in Coconut source)
            return False  #445 (line in Coconut source)
        limit = maybe(float("inf"), ident, self.settings.settingsMaximumBodyFlush)  #446 (line in Coconut source)
        return _coconut_tail_call_of(self._skip)(limit)  #447 (line in Coconut source)


    @_coconut_tco  #449 (line in Coconut source)
    def _skip(self, left: float) -> bool:  #449 (line in Coconut source)
        while True:  #449 (line in Coconut source)
            piece = self.read_body()  #450 (line in Coconut source)
            if not piece:  #453 (line in Coconut source)
                return True  #453 (line in Coconut source)
            if left >= len(piece):  #455 (line in Coconut source)
                _coconut_tre_method_0 = self._skip  #451 (line in Coconut source)
                try:  #451 (line in Coconut source)
                    _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_0 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #451 (line in Coconut source)
                except (_coconut.NameError, _coconut.AttributeError):  #454 (line in Coconut source)
                    _coconut_tre_check_0 = False  #454 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #454 (line in Coconut source)
                    (left,) = (left - len(piece),)  #454 (line in Coconut source)
                    continue  #454 (line in Coconut source)
                else:  #454 (line in Coconut source)
                    return _coconut_tail_call_of(_coconut_tre_method_0)(left - len(piece))  #454 (line in Coconut source)
            return False  #455 (line in Coconut source)
            return None  #449 (line in Coconut source)





    if not TYPE_CHECKING:  #449 (line in Coconut source)
        global _coconut_recursive_func_0  #449 (line in Coconut source)
        _coconut_recursive_func_0 = _skip  #449 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #451 (line in Coconut source)

# Sending responses:
def _add_header(name: T.Any, value: bytes, headers: ResponseHeaders) -> ResponseHeaders:  #463 (line in Coconut source)
    """With the header, unless the application gave its own."""  #464 (line in Coconut source)
    return (  #465 (line in Coconut source)
        headers  #466 (line in Coconut source)
        if any((other == name for other, _value in headers))  #467 (line in Coconut source)
        else [*headers, (name, value)])  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_header)  #463 (line in Coconut source)


def _send_head(turn: _Turn, status: Status, headers: ResponseHeaders) -> None:  #472 (line in Coconut source)
    settings = turn.settings  #473 (line in Coconut source)
    version = turn.request.httpVersion  #474 (line in Coconut source)
    if b"close" in _H.header_tokens(b"connection", headers):  #475 (line in Coconut source)
        turn.keep = False  # NOQA (a request's state)  #476 (line in Coconut source)
    named = (  #477 (line in Coconut source)
        _add_header(hServer, settings.settingsServerName, headers)  #478 (line in Coconut source)
        if settings.settingsServerName  #479 (line in Coconut source)
        else headers)  #480 (line in Coconut source)
    dated = _add_header(hDate, _http_date(_time.time()), named)  #482 (line in Coconut source)
    extras = [*(  #483 (line in Coconut source)
            [(hConnection, b"close" if not turn.keep else b"keep-alive"),]  #485 (line in Coconut source)
            if turn.keep == (version == http10)  #486 (line in Coconut source)
            else []),  #487 (line in Coconut source)
        *maybe([], lambda value: [(_ALT_SVC, value),], settings.settingsAltSvc)]  #489 (line in Coconut source)
    rendered = _H.render_headers(  #491 (line in Coconut source)
        [*dated, *(header for header in extras if lookup(header[0], headers) == nothing)])  #492 (line in Coconut source)
    message = bytes((c for c in status.statusMessage if c >= 0x20 and c != 0x7f))  #494 (line in Coconut source)
    turn.started = True  # NOQA (a request's state)  #495 (line in Coconut source)
    turn.send(  #496 (line in Coconut source)
        b"HTTP/%d.%d %03d %b\r\n" % (*version, status.statusCode, message) + rendered)  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_head)  #472 (line in Coconut source)


_ALT_SVC = _H.mk(b"Alt-Svc")  #501 (line in Coconut source)


def _has_body(turn: _Turn, status: Status) -> bool:  #504 (line in Coconut source)
    return (turn.request.requestMethod != b"HEAD"  #505 (line in Coconut source)
        and status.statusCode >= 200  #506 (line in Coconut source)
        and status.statusCode not in (204, 304))  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has_body)  #504 (line in Coconut source)


def _without(names: _coconut.typing.Iterable[T.Any], headers: ResponseHeaders) -> ResponseHeaders:  #511 (line in Coconut source)
    return [header for header in headers if header[0] not in names]  #512 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without)  #511 (line in Coconut source)


def _allows_length(status: Status) -> bool:  #516 (line in Coconut source)
    return (status.statusCode >= 200 and status.statusCode != 204)  #517 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_allows_length)  #516 (line in Coconut source)


if TYPE_CHECKING:  #521 (line in Coconut source)
    def _send_response(turn: _Turn, res: Response) -> None:  #521 (line in Coconut source)
        """Send a response."""  #521 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #521 (line in Coconut source)
            if _coconut.isinstance(res, _coconut.unhandled_data_type(ResponseBuilder, 3)[0] or ResponseBuilder) or _coconut.isinstance(res, _coconut.unhandled_data_type(ResponseStream, 3)[0] or ResponseStream) or _coconut.isinstance(res, _coconut.unhandled_data_type(ResponseFile, 4)[0] or ResponseFile) or _coconut.isinstance(res, _coconut.unhandled_data_type(ResponseRaw, 2)[0] or ResponseRaw):  #521 (line in Coconut source)
                pass  #521 (line in Coconut source)
            else:  #521 (line in Coconut source)
                _coconut.match_must_be_total(res)  #521 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, ResponseBuilder, 'ResponseBuilder', 3)  # type: _coconut_matched_fields  #524 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, ResponseStream, 'ResponseStream', 3)  # type: _coconut_matched_fields  #546 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, ResponseFile, 'ResponseFile', 4)  # type: _coconut_matched_fields  #548 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, ResponseRaw, 'ResponseRaw', 2)  # type: _coconut_matched_fields  #550 (line in Coconut source)
        if _coconut.isinstance(res, ResponseBuilder):  #524 (line in Coconut source)
            _coconut_case_status_0 = _coconut.data_fields_tuple(_coconut.fields_of(ResponseBuilder)(res))[0]  #524 (line in Coconut source)
            _coconut_case_headers_0 = _coconut.data_fields_tuple(_coconut.fields_of(ResponseBuilder)(res))[1]  #524 (line in Coconut source)
            builder = _coconut.data_fields_tuple(_coconut.fields_of(ResponseBuilder)(res))[2]  #524 (line in Coconut source)
            _coconut_case_body_0 = toLazyByteString(builder)  #525 (line in Coconut source)
            framed = _without((hTransferEncoding,), _coconut_case_headers_0)  #526 (line in Coconut source)
            # (without a body, as for a HEAD, the application can say how long it would have been)
            if _has_body(turn, _coconut_case_status_0):  #528 (line in Coconut source)
                _send_head(  #529 (line in Coconut source)
                    turn,  #530 (line in Coconut source)
                    _coconut_case_status_0, [  #531 (line in Coconut source)
                        *_without((hContentLength,), framed),  #533 (line in Coconut source)
                        (hContentLength, b"%d" % len(_coconut_case_body_0))])  #534 (line in Coconut source)
                turn.send(_coconut_case_body_0)  #537 (line in Coconut source)
            else:  #538 (line in Coconut source)
                _send_head(  #539 (line in Coconut source)
                    turn,  #540 (line in Coconut source)
                    _coconut_case_status_0,  #541 (line in Coconut source)
                    _add_header(hContentLength, b"%d" % len(_coconut_case_body_0), framed) if _allows_length(  #542 (line in Coconut source)
                    _coconut_case_status_0) else framed)  #544 (line in Coconut source)

            return None  #524 (line in Coconut source)
        if _coconut.isinstance(res, ResponseStream):  #546 (line in Coconut source)
            _coconut_case_status_1 = _coconut.data_fields_tuple(_coconut.fields_of(ResponseStream)(res))[0]  #546 (line in Coconut source)
            _coconut_case_headers_1 = _coconut.data_fields_tuple(_coconut.fields_of(ResponseStream)(res))[1]  #546 (line in Coconut source)
            _coconut_case_body_1 = _coconut.data_fields_tuple(_coconut.fields_of(ResponseStream)(res))[2]  #546 (line in Coconut source)
            _send_stream(turn, _coconut_case_status_1, _without((hTransferEncoding,), _coconut_case_headers_1), _coconut_case_body_1)  #547 (line in Coconut source)
            return None  #546 (line in Coconut source)
        if _coconut.isinstance(res, ResponseFile):  #548 (line in Coconut source)
            _coconut_case_status_2 = _coconut.data_fields_tuple(_coconut.fields_of(ResponseFile)(res))[0]  #548 (line in Coconut source)
            _coconut_case_headers_2 = _coconut.data_fields_tuple(_coconut.fields_of(ResponseFile)(res))[1]  #548 (line in Coconut source)
            path = _coconut.data_fields_tuple(_coconut.fields_of(ResponseFile)(res))[2]  #548 (line in Coconut source)
            part = _coconut.data_fields_tuple(_coconut.fields_of(ResponseFile)(res))[3]  #548 (line in Coconut source)
            _send_file(turn, _coconut_case_status_2, _coconut_case_headers_2, path, part)  #549 (line in Coconut source)
            return None  #548 (line in Coconut source)
        if _coconut.isinstance(res, ResponseRaw):  #550 (line in Coconut source)
            raw = _coconut.data_fields_tuple(_coconut.fields_of(ResponseRaw)(res))[0]  #550 (line in Coconut source)
            turn.started = True  # NOQA (a request's state)  #551 (line in Coconut source)
            turn.keep = False  # NOQA (a request's state)  #552 (line in Coconut source)
            turn.connection.set_timeout(None)  #553 (line in Coconut source)
            received = (iter)(_H.until_closed(turn.connection))  #554 (line in Coconut source)
            unIO(  #555 (line in Coconut source)
                raw(  #556 (line in Coconut source)
                    IO(lambda: next(received, b"")),  #557 (line in Coconut source)
                    lambda data: IO(lambda: ((__coconut_none_coalesce_0__ if (__coconut_none_coalesce_0__ := turn.connection.send(data)) else () if __coconut_none_coalesce_0__ is None else __coconut_none_coalesce_0__) if TYPE_CHECKING else () if (__coconut_none_coalesce_0__ := turn.connection.send(data)) is None else __coconut_none_coalesce_0__))))  #558 (line in Coconut source)


            return None  #550 (line in Coconut source)
        raise _coconut.NotImplementedError  #521 (line in Coconut source)
else:  #521 (line in Coconut source)
    @_coconut_match_params('2 turn, res', {"turn": '_Turn', "res": 'Response', "return": 'None'})  #521 (line in Coconut source)
    def _send_response(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #521 (line in Coconut source)
        """Send a response."""  #521 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #521 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #521 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #521 (line in Coconut source)
        if not _coconut_match_check_0:  #524 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("turn" not in _coconut_match_kwargs):  #524 (line in Coconut source)
                _coconut_match_set_name_turn = _coconut_match_args[0]  #524 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #524 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, ResponseBuilder if TYPE_CHECKING or _coconut_type(ResponseBuilder) is _coconut_type else _coconut_checkable(ResponseBuilder)):  #524 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, ResponseBuilder, 'ResponseBuilder', 3)  # type: _coconut_matched_fields  #524 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #524 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_1[0]  #524 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_1[1]  #524 (line in Coconut source)
                        _coconut_match_set_name_builder = _coconut_match_temp_1[2]  #524 (line in Coconut source)
                        if not _coconut_match_kwargs:  #524 (line in Coconut source)
                            _coconut_match_check_0 = True  #524 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #524 (line in Coconut source)
                        _coconut_match_check_0 = None  #524 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, ResponseBuilder, 'ResponseBuilder', 3, ())  #524 (line in Coconut source)
            if _coconut_match_check_0:  #524 (line in Coconut source)
                turn = _coconut_match_set_name_turn  #524 (line in Coconut source)
                status = _coconut_match_set_name_status  #524 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #524 (line in Coconut source)
                builder = _coconut_match_set_name_builder  #524 (line in Coconut source)

                body = toLazyByteString(builder)  #525 (line in Coconut source)
                framed = _without((hTransferEncoding,), headers)  #526 (line in Coconut source)

                if _has_body(turn, status):  #528 (line in Coconut source)
                    _send_head(  #529 (line in Coconut source)
                        turn,  #530 (line in Coconut source)
                        status, [  #531 (line in Coconut source)
                            *_without((hContentLength,), framed),  #533 (line in Coconut source)
                            (hContentLength, b"%d" % len(body))])  #534 (line in Coconut source)
                    turn.send(body)  #537 (line in Coconut source)
                else:  #538 (line in Coconut source)
                    _send_head(  #539 (line in Coconut source)
                        turn,  #540 (line in Coconut source)
                        status,  #541 (line in Coconut source)
                        _add_header(hContentLength, b"%d" % len(body), framed) if _allows_length(  #542 (line in Coconut source)
                            status  #543 (line in Coconut source)
                        ) else framed)  #544 (line in Coconut source)

        if not _coconut_match_check_0:  #546 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("turn" not in _coconut_match_kwargs):  #546 (line in Coconut source)
                _coconut_match_set_name_turn = _coconut_match_args[0]  #546 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #546 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, ResponseStream if TYPE_CHECKING or _coconut_type(ResponseStream) is _coconut_type else _coconut_checkable(ResponseStream)):  #546 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, ResponseStream, 'ResponseStream', 3)  # type: _coconut_matched_fields  #546 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #546 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_3[0]  #546 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_3[1]  #546 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_3[2]  #546 (line in Coconut source)
                        if not _coconut_match_kwargs:  #546 (line in Coconut source)
                            _coconut_match_check_0 = True  #546 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #546 (line in Coconut source)
                        _coconut_match_check_0 = None  #546 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, ResponseStream, 'ResponseStream', 3, ())  #546 (line in Coconut source)
            if _coconut_match_check_0:  #546 (line in Coconut source)
                turn = _coconut_match_set_name_turn  #546 (line in Coconut source)
                status = _coconut_match_set_name_status  #546 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #546 (line in Coconut source)
                body = _coconut_match_set_name_body  #546 (line in Coconut source)

                _send_stream(turn, status, _without((hTransferEncoding,), headers), body)  #547 (line in Coconut source)

        if not _coconut_match_check_0:  #548 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("turn" not in _coconut_match_kwargs):  #548 (line in Coconut source)
                _coconut_match_set_name_turn = _coconut_match_args[0]  #548 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #548 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, ResponseFile if TYPE_CHECKING or _coconut_type(ResponseFile) is _coconut_type else _coconut_checkable(ResponseFile)):  #548 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, ResponseFile, 'ResponseFile', 4)  # type: _coconut_matched_fields  #548 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #548 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_5[0]  #548 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_5[1]  #548 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_5[2]  #548 (line in Coconut source)
                        _coconut_match_set_name_part = _coconut_match_temp_5[3]  #548 (line in Coconut source)
                        if not _coconut_match_kwargs:  #548 (line in Coconut source)
                            _coconut_match_check_0 = True  #548 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #548 (line in Coconut source)
                        _coconut_match_check_0 = None  #548 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, ResponseFile, 'ResponseFile', 4, ())  #548 (line in Coconut source)
            if _coconut_match_check_0:  #548 (line in Coconut source)
                turn = _coconut_match_set_name_turn  #548 (line in Coconut source)
                status = _coconut_match_set_name_status  #548 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #548 (line in Coconut source)
                path = _coconut_match_set_name_path  #548 (line in Coconut source)
                part = _coconut_match_set_name_part  #548 (line in Coconut source)

                _send_file(turn, status, headers, path, part)  #549 (line in Coconut source)

        if not _coconut_match_check_0:  #550 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("turn" not in _coconut_match_kwargs):  #550 (line in Coconut source)
                _coconut_match_set_name_turn = _coconut_match_args[0]  #550 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #550 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, ResponseRaw if TYPE_CHECKING or _coconut_type(ResponseRaw) is _coconut_type else _coconut_checkable(ResponseRaw)):  #550 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, ResponseRaw, 'ResponseRaw', 2)  # type: _coconut_matched_fields  #550 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #550 (line in Coconut source)
                        _coconut_match_set_name_raw = _coconut_match_temp_7[0]  #550 (line in Coconut source)
                        if not _coconut_match_kwargs:  #550 (line in Coconut source)
                            _coconut_match_check_0 = True  #550 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #550 (line in Coconut source)
                        _coconut_match_check_0 = None  #550 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, ResponseRaw, 'ResponseRaw', 2, ())  #550 (line in Coconut source)
            if _coconut_match_check_0:  #550 (line in Coconut source)
                turn = _coconut_match_set_name_turn  #550 (line in Coconut source)
                raw = _coconut_match_set_name_raw  #550 (line in Coconut source)

                turn.started = True  # NOQA (a request's state)  #551 (line in Coconut source)
                turn.keep = False  # NOQA (a request's state)  #552 (line in Coconut source)
                turn.connection.set_timeout(None)  #553 (line in Coconut source)
                received = (iter)(_H.until_closed(turn.connection))  #554 (line in Coconut source)
                unIO(  #555 (line in Coconut source)
                    raw(  #556 (line in Coconut source)
                        IO(lambda: next(received, b"")),  #557 (line in Coconut source)
                        lambda data: IO(lambda: ((__coconut_none_coalesce_0__ if (__coconut_none_coalesce_0__ := turn.connection.send(data)) else () if __coconut_none_coalesce_0__ is None else __coconut_none_coalesce_0__) if TYPE_CHECKING else () if (__coconut_none_coalesce_0__ := turn.connection.send(data)) is None else __coconut_none_coalesce_0__))))  #558 (line in Coconut source)



        if not _coconut_match_check_0:  #521 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _send_response', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #521 (line in Coconut source)




@_coconut_tco  #563 (line in Coconut source)
def _send_stream(  #563 (line in Coconut source)
    turn: _Turn,  #564 (line in Coconut source)
    status: Status,  #565 (line in Coconut source)
    headers: ResponseHeaders,  #566 (line in Coconut source)
    body: StreamingBody  #567 (line in Coconut source)
    ) -> None:  #568 (line in Coconut source)
    has_length = lookup(hContentLength, headers) != nothing  #569 (line in Coconut source)
    chunked = not has_length and turn.request.httpVersion == http11  #570 (line in Coconut source)
    if not has_length and not chunked:  #571 (line in Coconut source)
        # (the only way for HTTP/1.0 to say where it ends)
        turn.keep = False  # NOQA (a request's state)  #573 (line in Coconut source)
    if not _has_body(turn, status):  #574 (line in Coconut source)
        return _coconut_tail_call_of(_send_head)(turn, status, headers)  #575 (line in Coconut source)
    _send_head(  #576 (line in Coconut source)
        turn, status, [*headers, (hTransferEncoding, b"chunked")] if chunked else headers)  #577 (line in Coconut source)
    framed = _H.as_chunk if chunked else ident  #579 (line in Coconut source)

    @_coconut_tco  #581 (line in Coconut source)
    def write(data: _coconut.typing.Union[Builder, bytes]) -> IO[Unit]:  #581 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: (() if  #582 (line in Coconut source)
            (__coconut_none_coalesce_1__ := turn.send(  #583 (line in Coconut source)
                framed(data if (_coconut.isinstance)(data, bytes) else toLazyByteString(data)))) is None else __coconut_none_coalesce_1__))  #584 (line in Coconut source)

    # (everything's sent as soon as it's written)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(write, None, lambda: {"_coconut": lambda: _coconut, "Builder": lambda: Builder, "bytes": lambda: bytes, "IO": lambda: IO, "Unit": lambda: Unit})  #581 (line in Coconut source)


    unIO(body(write, IO.__pure__(())))  #589 (line in Coconut source)
    if chunked:  #590 (line in Coconut source)
        turn.send(_H.LAST_CHUNK)  #591 (line in Coconut source)


# Files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_stream)  #563 (line in Coconut source)


@_coconut_tco  #597 (line in Coconut source)
def _http_date(seconds: float) -> bytes:  #597 (line in Coconut source)
    return _coconut_tail_call_of(_email.formatdate(  #597 (line in Coconut source)
        seconds, usegmt=True  #598 (line in Coconut source)
        ).encode)()  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_http_date)  #597 (line in Coconut source)


def _seconds_in(name: T.Any, headers: _coconut.typing.Sequence[Header]) -> _coconut.typing.Optional[int]:  #602 (line in Coconut source)
    """The time in a header, if it's there and it's a time."""  #603 (line in Coconut source)
    parsed = _email.parsedate_tz(  #604 (line in Coconut source)
        maybe(b"", ident, lookup(name, headers)).decode("latin-1"))  #605 (line in Coconut source)
    return int(_email.mktime_tz(parsed)) if parsed is not None else None  #607 (line in Coconut source)


#: a status, and, if there's a body, the part of the file that it is
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seconds_in)  #602 (line in Coconut source)


if TYPE_CHECKING:  #611 (line in Coconut source)
    _FileAnswer = _coconut.TypeAliasType("_FileAnswer", '(_coconut.typing.Tuple[Status, _coconut.typing.Optional[FilePart]])')  # type: _coconut.typing.TypeAlias  #611 (line in Coconut source)
else:  #611 (line in Coconut source)
    _FileAnswer = _coconut_type_alias('_FileAnswer', '(_coconut.typing.Tuple[Status, _coconut.typing.Optional[FilePart]])', _coconut.globals())  #611 (line in Coconut source)



if TYPE_CHECKING:  #614 (line in Coconut source)
    def _range_of(byte_range: ByteRange, size: int) -> (_coconut.typing.Tuple[int, int]):  #614 (line in Coconut source)
        """The first position, and the one after the last, of a range."""  #614 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #614 (line in Coconut source)
            if _coconut.isinstance(byte_range, _coconut.unhandled_data_type(ByteRangeFrom, 1)[0] or ByteRangeFrom) or _coconut.isinstance(byte_range, _coconut.unhandled_data_type(ByteRangeFromTo, 2)[0] or ByteRangeFromTo) or _coconut.isinstance(byte_range, _coconut.unhandled_data_type(ByteRangeSuffix, 1)[0] or ByteRangeSuffix):  #614 (line in Coconut source)
                pass  #614 (line in Coconut source)
            else:  #614 (line in Coconut source)
                _coconut.match_must_be_total(byte_range)  #614 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, ByteRangeFrom, 'ByteRangeFrom', 1)  # type: _coconut_matched_fields  #617 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, ByteRangeFromTo, 'ByteRangeFromTo', 2)  # type: _coconut_matched_fields  #618 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, ByteRangeSuffix, 'ByteRangeSuffix', 1)  # type: _coconut_matched_fields  #619 (line in Coconut source)
        if _coconut.isinstance(byte_range, ByteRangeFrom):  #617 (line in Coconut source)
            _coconut_case_start_0 = _coconut.data_fields_tuple(_coconut.fields_of(ByteRangeFrom)(byte_range))[0]  #617 (line in Coconut source)
            return (_coconut_case_start_0, size)  #617 (line in Coconut source)
        if _coconut.isinstance(byte_range, ByteRangeFromTo):  #618 (line in Coconut source)
            _coconut_case_start_1 = _coconut.data_fields_tuple(_coconut.fields_of(ByteRangeFromTo)(byte_range))[0]  #618 (line in Coconut source)
            end = _coconut.data_fields_tuple(_coconut.fields_of(ByteRangeFromTo)(byte_range))[1]  #618 (line in Coconut source)
            return (_coconut_case_start_1, min(size, end + 1))  #618 (line in Coconut source)
        if _coconut.isinstance(byte_range, ByteRangeSuffix):  #619 (line in Coconut source)
            length = _coconut.data_fields_tuple(_coconut.fields_of(ByteRangeSuffix)(byte_range))[0]  #619 (line in Coconut source)
            return (max(0, size - length), size)  #619 (line in Coconut source)


        raise _coconut.NotImplementedError  #614 (line in Coconut source)
else:  #614 (line in Coconut source)
    @_coconut_match_params('1 byte_range, size', {"byte_range": 'ByteRange', "size": 'int', "return": '(_coconut.typing.Tuple[int, int])'})  #614 (line in Coconut source)
    def _range_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #614 (line in Coconut source)
        """The first position, and the one after the last, of a range."""  #614 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #614 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #614 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #614 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #614 (line in Coconut source)
        if not _coconut_match_check_1:  #617 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #617 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #617 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #617 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #617 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, ByteRangeFrom if TYPE_CHECKING or _coconut_type(ByteRangeFrom) is _coconut_type else _coconut_checkable(ByteRangeFrom)):  #617 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, ByteRangeFrom, 'ByteRangeFrom', 1)  # type: _coconut_matched_fields  #617 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_9  #617 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #617 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_10[0]  #617 (line in Coconut source)
                        if not _coconut_match_kwargs:  #617 (line in Coconut source)
                            _coconut_match_check_1 = True  #617 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #617 (line in Coconut source)
                        _coconut_match_check_1 = None  #617 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, ByteRangeFrom, 'ByteRangeFrom', 1, ())  #617 (line in Coconut source)
            if _coconut_match_check_1:  #617 (line in Coconut source)
                start = _coconut_match_set_name_start  #617 (line in Coconut source)
                size = _coconut_match_set_name_size  #617 (line in Coconut source)

                return (start, size)  #617 (line in Coconut source)

        if not _coconut_match_check_1:  #618 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #618 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #618 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #618 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #618 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, ByteRangeFromTo if TYPE_CHECKING or _coconut_type(ByteRangeFromTo) is _coconut_type else _coconut_checkable(ByteRangeFromTo)):  #618 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_11, ByteRangeFromTo, 'ByteRangeFromTo', 2)  # type: _coconut_matched_fields  #618 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_12  #618 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #618 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_13[0]  #618 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_13[1]  #618 (line in Coconut source)
                        if not _coconut_match_kwargs:  #618 (line in Coconut source)
                            _coconut_match_check_1 = True  #618 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #618 (line in Coconut source)
                        _coconut_match_check_1 = None  #618 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_11, ByteRangeFromTo, 'ByteRangeFromTo', 2, ())  #618 (line in Coconut source)
            if _coconut_match_check_1:  #618 (line in Coconut source)
                start = _coconut_match_set_name_start  #618 (line in Coconut source)
                end = _coconut_match_set_name_end  #618 (line in Coconut source)
                size = _coconut_match_set_name_size  #618 (line in Coconut source)

                return (start, min(size, end + 1))  #618 (line in Coconut source)

        if not _coconut_match_check_1:  #619 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #619 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("size" in _coconut_match_kwargs)):  #619 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #619 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("size")  #619 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, ByteRangeSuffix if TYPE_CHECKING or _coconut_type(ByteRangeSuffix) is _coconut_type else _coconut_checkable(ByteRangeSuffix)):  #619 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_14, ByteRangeSuffix, 'ByteRangeSuffix', 1)  # type: _coconut_matched_fields  #619 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_15  #619 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #619 (line in Coconut source)
                        _coconut_match_set_name_length = _coconut_match_temp_16[0]  #619 (line in Coconut source)
                        if not _coconut_match_kwargs:  #619 (line in Coconut source)
                            _coconut_match_check_1 = True  #619 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #619 (line in Coconut source)
                        _coconut_match_check_1 = None  #619 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_14, ByteRangeSuffix, 'ByteRangeSuffix', 1, ())  #619 (line in Coconut source)
            if _coconut_match_check_1:  #619 (line in Coconut source)
                length = _coconut_match_set_name_length  #619 (line in Coconut source)
                size = _coconut_match_set_name_size  #619 (line in Coconut source)

                return (max(0, size - length), size)  #619 (line in Coconut source)



        if not _coconut_match_check_1:  #614 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _range_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #614 (line in Coconut source)




def _answer_range(header: Maybe[bytes], size: int) -> _FileAnswer:  #622 (line in Coconut source)
    """Only the first of the ranges, if there are several, as Warp does."""  #623 (line in Coconut source)
    _coconut_case_match_to_0 = (bind)(header, parseByteRanges)  #624 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #625 (line in Coconut source)
    if TYPE_CHECKING:  #625 (line in Coconut source)
        _coconut_match_set_name_first = _coconut_sentinel  #625 (line in Coconut source)
        first = _coconut_sentinel  #625 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #625 (line in Coconut source)
        _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #625 (line in Coconut source)
        if (_coconut_match_temp_17 is not None) and ((not TYPE_CHECKING and _coconut_type(_coconut_match_temp_17[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_17[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17[0], "ndim", 1) != 0))):  #625 (line in Coconut source)
            _coconut_match_temp_18 = _coconut.list(_coconut_match_temp_17[0])  #625 (line in Coconut source)
            if _coconut.len(_coconut_match_temp_18) >= 1:  #625 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_match_temp_18[0]  #625 (line in Coconut source)
                _coconut_case_match_check_0 = True  #625 (line in Coconut source)
    if _coconut_case_match_check_0:  #625 (line in Coconut source)
        first = _coconut_match_set_name_first  #625 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_17[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_17[0], _coconut.str_like_types))):  #625 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just([first, *_])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #625 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #625 (line in Coconut source)
        start, end = _range_of(first, size)  #626 (line in Coconut source)
        if start >= end:  #627 (line in Coconut source)
            return (requestedRangeNotSatisfiable416, None)  #628 (line in Coconut source)
        return (  #629 (line in Coconut source)
            ok200 if (start, end) == (0, size) else partialContent206,  #630 (line in Coconut source)
            FilePart(start, end - start, size))  #631 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #633 (line in Coconut source)
        return (requestedRangeNotSatisfiable416, None)  #634 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer_range)  #622 (line in Coconut source)


@_coconut_tco  #637 (line in Coconut source)
def _answer_file(req: Request, size: int, modified: int) -> _FileAnswer:  #637 (line in Coconut source)
    """What to send of a file, going by what the client says it has already."""  #638 (line in Coconut source)
    headers = req.requestHeaders  #639 (line in Coconut source)
    has = lambda name: lookup(name, headers) != nothing  #640 (line in Coconut source)
    is_get = req.requestMethod == b"GET"  #641 (line in Coconut source)
    unmodified_since = _seconds_in(hIfUnmodifiedSince, headers)  #642 (line in Coconut source)
    modified_since = _seconds_in(hIfModifiedSince, headers)  #643 (line in Coconut source)
    whole = (ok200, FilePart(0, size, size))  #644 (line in Coconut source)
    if (  #645 (line in Coconut source)
        unmodified_since is not None  #646 (line in Coconut source)
        and not has(hIfMatch)  #647 (line in Coconut source)
        and unmodified_since < modified):  #648 (line in Coconut source)
        return (preconditionFailed412, None)  #650 (line in Coconut source)
    if (  #651 (line in Coconut source)
        modified_since is not None  #652 (line in Coconut source)
        and not has(hIfNoneMatch)  #653 (line in Coconut source)
        and (is_get or req.requestMethod == b"HEAD")  #654 (line in Coconut source)
        and modified_since >= modified):  #655 (line in Coconut source)
        return (notModified304, None)  #657 (line in Coconut source)
    if (  #658 (line in Coconut source)
        not has(hRange)  #659 (line in Coconut source)
        or not is_get  #660 (line in Coconut source)
        or (has(hIfRange) and _seconds_in(hIfRange, headers) != modified)):  #661 (line in Coconut source)
        return whole  #663 (line in Coconut source)
    return _coconut_tail_call_of(_answer_range)(lookup(hRange, headers), size)  #664 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer_file)  #637 (line in Coconut source)


def _part_headers(part: FilePart, headers: ResponseHeaders) -> ResponseHeaders:  #667 (line in Coconut source)
    offset, length, size = part  #668 (line in Coconut source)
    others = [  #669 (line in Coconut source)
        *_without((hContentLength, hTransferEncoding, hAcceptRanges), headers),  #670 (line in Coconut source)
        (hAcceptRanges, b"bytes"),  #671 (line in Coconut source)
        (hContentLength, b"%d" % length)]  #672 (line in Coconut source)
    return (  #674 (line in Coconut source)
        others  #675 (line in Coconut source)
        if length == size  #676 (line in Coconut source)
        else [  #677 (line in Coconut source)
            *others,  #678 (line in Coconut source)
            (hContentRange, b"bytes %d-%d/%d" % (offset, offset + length - 1, size))])  #679 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_part_headers)  #667 (line in Coconut source)


@_coconut_tco  #684 (line in Coconut source)
def _send_file(  #684 (line in Coconut source)
    turn: _Turn,  #685 (line in Coconut source)
    status: Status,  #686 (line in Coconut source)
    headers: ResponseHeaders,  #687 (line in Coconut source)
    path: str,  #688 (line in Coconut source)
    part: Maybe[FilePart]  #689 (line in Coconut source)
    ) -> None:  #690 (line in Coconut source)
    try:  #691 (line in Coconut source)
        stat = _os.stat(path)  #692 (line in Coconut source)
        with open(path, "rb"):  #693 (line in Coconut source)
            pass  #693 (line in Coconut source)
    except OSError:  #694 (line in Coconut source)
        return _coconut_tail_call_of(_send_response)(  #695 (line in Coconut source)
            turn, responseLBS(notFound404, _PLAIN_TEXT, b"File not found"))  #696 (line in Coconut source)
    modified = int(stat.st_mtime)  #698 (line in Coconut source)
    _coconut_case_match_to_1 = part  #699 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #700 (line in Coconut source)
    if TYPE_CHECKING:  #700 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #700 (line in Coconut source)
        _coconut_match_set_name_given = _coconut_sentinel  #700 (line in Coconut source)
        given = _coconut_sentinel  #700 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #700 (line in Coconut source)
        _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #700 (line in Coconut source)
        if _coconut_match_temp_19 is not None:  #700 (line in Coconut source)
            _coconut_match_set_name_given = _coconut_match_temp_19[0]  #700 (line in Coconut source)
            _coconut_case_match_check_1 = True  #700 (line in Coconut source)
    if _coconut_case_match_check_1:  #700 (line in Coconut source)
        given = _coconut_match_set_name_given  #700 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #700 (line in Coconut source)
        _send_part(turn, status, headers, path, given)  #701 (line in Coconut source)
    else:  #702 (line in Coconut source)
        if TYPE_CHECKING:  #702 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #702 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #702 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #702 (line in Coconut source)
            if _coconut_match_temp_20 is not None:  #702 (line in Coconut source)
                _coconut_case_match_check_1 = True  #702 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #702 (line in Coconut source)
            # (what the client has only matters if this would have been a success)
            answer, chosen = (  #704 (line in Coconut source)
                _answer_file(turn.request, stat.st_size, modified) if status == ok200  #705 (line in Coconut source)
                else (status, FilePart(0, stat.st_size, stat.st_size)))  #706 (line in Coconut source)
            dated = _add_header(hLastModified, _http_date(modified), headers)  #708 (line in Coconut source)
            if chosen is not None:  #709 (line in Coconut source)
                return _coconut_tail_call_of(_send_part)(turn, answer, dated, path, chosen)  #710 (line in Coconut source)
            ranged = (  #711 (line in Coconut source)
                [(hContentRange, b"bytes */%d" % stat.st_size),]  #712 (line in Coconut source)
                if answer == requestedRangeNotSatisfiable416  #713 (line in Coconut source)
                else [])  #714 (line in Coconut source)
            empty = [] if answer == notModified304 else [(hContentLength, b"0"),]  #716 (line in Coconut source)
            _send_head(  #717 (line in Coconut source)
                turn,  #718 (line in Coconut source)
                answer,  #719 (line in Coconut source)
                [*_without((hContentLength, hTransferEncoding), dated), *ranged, *empty])  #720 (line in Coconut source)


        else:  #699 (line in Coconut source)
            if TYPE_CHECKING:  #699 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #699 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #699 (line in Coconut source)
                    _coconut.match_already_handled()  #699 (line in Coconut source)
                else:  #699 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #699 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #699 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_file)  #684 (line in Coconut source)


def _send_part(  #724 (line in Coconut source)
    turn: _Turn,  #725 (line in Coconut source)
    status: Status,  #726 (line in Coconut source)
    headers: ResponseHeaders,  #727 (line in Coconut source)
    path: str,  #728 (line in Coconut source)
    part: FilePart  #729 (line in Coconut source)
    ) -> None:  #730 (line in Coconut source)
    _send_head(turn, status, _part_headers(part, headers))  #731 (line in Coconut source)
    if _has_body(turn, status):  #732 (line in Coconut source)
        (  #733 (line in Coconut source)
            (consume)(  #736 (line in Coconut source)
            (map)(turn.send,  #735 (line in Coconut source)
            _pieces_of(path, Just(part)))))  #734 (line in Coconut source)


# Connections:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_part)  #724 (line in Coconut source)


@_coconut_tco  #743 (line in Coconut source)
def _tell(settings: Settings, req: Maybe[Request], exc: BaseException) -> Unit:  #743 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(settings.settingsOnException(req, exc))  #744 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tell)  #743 (line in Coconut source)


@_coconut_tco  #747 (line in Coconut source)
def _respond(turn: _Turn, res: Response) -> ResponseReceived:  #747 (line in Coconut source)
    if turn.started:  #748 (line in Coconut source)
        raise RuntimeError("the application responded more than once")  #749 (line in Coconut source)
    _send_response(turn, res)  #750 (line in Coconut source)
    size = (  #751 (line in Coconut source)
        (maybe)(nothing, lambda part: Just(part.filePartByteCount), res.part) if  #752 (line in Coconut source)
        (isinstance)(res, ResponseFile)  #753 (line in Coconut source)
        else nothing)  #754 (line in Coconut source)
    unIO(turn.settings.settingsLogger(turn.request, responseStatus(res), size))  #756 (line in Coconut source)
    return _coconut_tail_call_of(ResponseReceived)()  #757 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_respond)  #747 (line in Coconut source)


def _refuse(connection: _H.Connection, settings: Settings, err: _H.HttpError) -> None:  #760 (line in Coconut source)
    """Say that what was received isn't a request."""  #761 (line in Coconut source)
    too_large = (isinstance)(err, (_H.LineTooLong, _H.TooManyHeaders))  #762 (line in Coconut source)
    exc = InvalidRequest(str(err) or type(err).__name__)  #763 (line in Coconut source)
    _tell(settings, nothing, exc)  #764 (line in Coconut source)
    status, reason = (  #765 (line in Coconut source)
        (requestHeaderFieldsTooLarge431, b"Request Header Fields Too Large")  #766 (line in Coconut source)
        if too_large  #767 (line in Coconut source)
        else (badRequest400, b"Bad Request"))  #768 (line in Coconut source)
    head = b"HTTP/1.1 %d %b\r\n" % (status.statusCode, status.statusMessage)  #770 (line in Coconut source)
    connection.set_timeout(settings.settingsTimeout)  #771 (line in Coconut source)
    connection.send(  #772 (line in Coconut source)
        head  #773 (line in Coconut source)
        + _H.render_headers([  #774 (line in Coconut source)
                *_PLAIN_TEXT,  #776 (line in Coconut source)
                (hContentLength, b"%d" % len(reason)),  #777 (line in Coconut source)
                (hConnection, b"close")])  #778 (line in Coconut source)
        + reason)  #781 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_refuse)  #760 (line in Coconut source)


def _answer(turn: _Turn, app: Application) -> None:  #785 (line in Coconut source)
    """Run the application on a request, dealing with whatever goes wrong."""  #786 (line in Coconut source)
    settings = turn.settings  #787 (line in Coconut source)
    try:  #788 (line in Coconut source)
        unIO(app(turn.request, lambda res: IO(lambda: _respond(turn, res))))  #789 (line in Coconut source)
        if not turn.started:  #790 (line in Coconut source)
            raise RuntimeError("the application didn't respond")  #791 (line in Coconut source)
    except SomeAsyncException:  #792 (line in Coconut source)
        raise  #793 (line in Coconut source)
    except Exception as exc:  #794 (line in Coconut source)
        _tell(settings, Just(turn.request), exc)  #795 (line in Coconut source)
        if turn.started:  #796 (line in Coconut source)
            # (it's too late to say so, except by ending early)
            turn.keep = False  # NOQA (a request's state)  #798 (line in Coconut source)
        else:  #799 (line in Coconut source)
            _send_response(turn, settings.settingsOnExceptionResponse(exc))  #800 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer)  #785 (line in Coconut source)


@_coconut_tco  #803 (line in Coconut source)
def _serve_one(  #803 (line in Coconut source)
    connection: _H.Connection,  #804 (line in Coconut source)
    settings: Settings,  #805 (line in Coconut source)
    app: Application,  #806 (line in Coconut source)
    addr: SockAddr,  #807 (line in Coconut source)
    is_secure: bool  #808 (line in Coconut source)
    ) -> bool:  #809 (line in Coconut source)
    """Deal with a request, returning whether there can be another."""  #810 (line in Coconut source)
    try:  #811 (line in Coconut source)
        turn = _Turn(connection, settings, addr, is_secure)  #812 (line in Coconut source)
    except _H.ClosedEarly:  #813 (line in Coconut source)
        return False  #814 (line in Coconut source)
    except _H.HttpError as err:  #815 (line in Coconut source)
        _refuse(connection, settings, err)  #816 (line in Coconut source)
        return False  #817 (line in Coconut source)
    _answer(turn, app)  #818 (line in Coconut source)
    if TYPE_CHECKING:  #819 (line in Coconut source)
        return turn.keep and turn.skip_body()  #819 (line in Coconut source)
    else:  #819 (line in Coconut source)
        _coconut_tail_operand_0 = turn.keep  #819 (line in Coconut source)
        if not _coconut_tail_operand_0:  #819 (line in Coconut source)
            return _coconut_tail_operand_0  #819 (line in Coconut source)
        return _coconut_tail_call_of(turn.skip_body)()  #819 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_serve_one)  #803 (line in Coconut source)


def _serve(  #822 (line in Coconut source)
    connection: _H.Connection,  #823 (line in Coconut source)
    settings: Settings,  #824 (line in Coconut source)
    app: Application,  #825 (line in Coconut source)
    addr: SockAddr,  #826 (line in Coconut source)
    is_secure: bool  #827 (line in Coconut source)
    ) -> None:  #828 (line in Coconut source)
    try:  #829 (line in Coconut source)
        if is_secure:  #830 (line in Coconut source)
            connection.set_timeout(settings.settingsTimeout)  #831 (line in Coconut source)
            connection.handshake()  #832 (line in Coconut source)
        if unIO(settings.settingsOnOpen(addr)):  #833 (line in Coconut source)
            try:  #834 (line in Coconut source)
                while _serve_one(connection, settings, app, addr, is_secure):  #835 (line in Coconut source)
                    pass  #835 (line in Coconut source)
                connection.finish()  #836 (line in Coconut source)
            finally:  #837 (line in Coconut source)
                unIO(settings.settingsOnClose(addr))  #838 (line in Coconut source)
    except (OSError, _H.HttpError):  #839 (line in Coconut source)
        # (the client went away, or stopped sending or receiving)
        pass  #841 (line in Coconut source)
    finally:  #842 (line in Coconut source)
        connection.close()  #843 (line in Coconut source)


# Listening:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_serve)  #822 (line in Coconut source)


class _Live():  #849 (line in Coconut source)
    """How many connections there are."""  #850 (line in Coconut source)
    __slots__ = ("_count", "_lock")  #851 (line in Coconut source)

    def __init__(self) -> None:  #853 (line in Coconut source)
        self._count = 0  # NOQA (how many there are)  #854 (line in Coconut source)
        self._lock = _threading.Lock()  # NOQA (which the count needs)  #855 (line in Coconut source)


    def _add(self, n: int) -> None:  #857 (line in Coconut source)
        with self._lock:  #858 (line in Coconut source)
            self._count += n  # NOQA (how many there are)  #859 (line in Coconut source)


    def running(self, func: _coconut.typing.Callable[[], None]) -> None:  #861 (line in Coconut source)
        _masked(lambda: self._add(1))  #862 (line in Coconut source)
        try:  #863 (line in Coconut source)
            func()  #864 (line in Coconut source)
        finally:  #865 (line in Coconut source)
            _masked(lambda: self._add(-1))  #866 (line in Coconut source)


    def wait(self, seconds: float) -> None:  #868 (line in Coconut source)
        deadline = _time.monotonic() + seconds  #869 (line in Coconut source)
        _masked(lambda: _wait_until(  #870 (line in Coconut source)
            lambda: _time.sleep(0.01),  #871 (line in Coconut source)
            lambda: not self._count or _time.monotonic() > deadline,  #872 (line in Coconut source)
            lambda: RuntimeError("no connections")))  #873 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #870 (line in Coconut source)

@_coconut_tco  #877 (line in Coconut source)
def _address(addr: T.Any) -> SockAddr:  #877 (line in Coconut source)
    if (_coconut.isinstance)(addr, tuple):  #878 (line in Coconut source)
        return _coconut_tail_call_of(SockAddr)(addr[0], addr[1])  #878 (line in Coconut source)
    return _coconut_tail_call_of(SockAddr)(str(addr), 0)  #878 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_address)  #877 (line in Coconut source)


def _bind(settings: Settings) -> T.Any:  #882 (line in Coconut source)
    host = {"*": "0.0.0.0", "*4": "0.0.0.0", "!4": "0.0.0.0", "*6": "::", "!6": "::"}.get(  #883 (line in Coconut source)
        settings.settingsHost, settings.settingsHost)  #884 (line in Coconut source)
    found = _socket.getaddrinfo(  #886 (line in Coconut source)
        host, settings.settingsPort, type=_socket.SOCK_STREAM, flags=_socket.AI_PASSIVE)  #887 (line in Coconut source)
    family, kind, protocol, _name, addr = found[0]  #889 (line in Coconut source)
    sock = _socket.socket(family, kind, protocol)  #890 (line in Coconut source)
    try:  #891 (line in Coconut source)
        sock.setsockopt(_socket.SOL_SOCKET, _socket.SO_REUSEADDR, 1)  #892 (line in Coconut source)
        sock.bind(addr)  #893 (line in Coconut source)
        sock.listen(2048)  #894 (line in Coconut source)
    except BaseException:  #895 (line in Coconut source)
        sock.close()  #896 (line in Coconut source)
        raise  #897 (line in Coconut source)
    return sock  #898 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bind)  #882 (line in Coconut source)


if TYPE_CHECKING:  #901 (line in Coconut source)
    _Wrap = _coconut.TypeAliasType("_Wrap", '_coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, bool])]')  # type: _coconut.typing.TypeAlias  #901 (line in Coconut source)
else:  #901 (line in Coconut source)
    _Wrap = _coconut_type_alias('_Wrap', '_coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, bool])]', _coconut.globals())  #901 (line in Coconut source)



def _listen(settings: Settings, sock: T.Any, wrap: _Wrap, app: Application) -> None:  #904 (line in Coconut source)
    """Accept connections until it's told to stop."""  #905 (line in Coconut source)
    stopping = _threading.Event()  #906 (line in Coconut source)
    live = _Live()  #907 (line in Coconut source)
    sock.setblocking(False)  #908 (line in Coconut source)
    unIO(settings.settingsInstallShutdownHandler(IO(lambda: ((__coconut_none_coalesce_2__ if (__coconut_none_coalesce_2__ := stopping.set()) else () if __coconut_none_coalesce_2__ is None else __coconut_none_coalesce_2__) if TYPE_CHECKING else () if (__coconut_none_coalesce_2__ := stopping.set()) is None else __coconut_none_coalesce_2__))))  #909 (line in Coconut source)
    unIO(settings.settingsBeforeMainLoop)  #910 (line in Coconut source)

    def start(client: T.Any, addr: SockAddr) -> None:  #912 (line in Coconut source)
        def serve() -> None:  #913 (line in Coconut source)
            wrapped, is_secure = wrap(client)  #914 (line in Coconut source)
            _serve(_H.Connection(wrapped), settings, app, addr, is_secure)  #915 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(serve)  #913 (line in Coconut source)


        client.setsockopt(_socket.IPPROTO_TCP, _socket.TCP_NODELAY, 1) if client.family != getattr(  #917 (line in Coconut source)
            _socket, "AF_UNIX", None  #918 (line in Coconut source)
            ) else None  #919 (line in Coconut source)
        unIO(forkIO(IO(lambda: live.running(serve))))  #920 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(start, None, lambda: {"T": lambda: T, "SockAddr": lambda: SockAddr})  #912 (line in Coconut source)


    while not stopping.is_set():  #922 (line in Coconut source)
        (None if (__coconut_none_coalesce_3__ := _H.accept(sock, "Network.Wai.Handler.Warp")) is None else _coconut_star_pipe(__coconut_none_coalesce_3__, lambda client, addr: start(  #923 (line in Coconut source)
            client, _address(addr))))  #924 (line in Coconut source)
    sock.close()  #926 (line in Coconut source)
    live.wait(maybe(float("inf"), float, settings.settingsGracefulShutdownTimeout))  #927 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_listen)  #904 (line in Coconut source)


@_coconut_tco  #930 (line in Coconut source)
def _run_with(  #930 (line in Coconut source)
    settings: Settings,  #931 (line in Coconut source)
    sock: T.Any,  #932 (line in Coconut source)
    wrap: _Wrap,  #933 (line in Coconut source)
    app: Application  #934 (line in Coconut source)
    ) -> IO[Unit]:  #935 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (() if (__coconut_none_coalesce_4__ := _listen(settings, sock, wrap, app)) is None else __coconut_none_coalesce_4__))  #936 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_with)  #930 (line in Coconut source)


_no_tls: _Wrap = lambda sock: (sock, False)  #939 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #939 (line in Coconut source)


@_coconut_tco  #942 (line in Coconut source)
def runSettingsSocket(settings: Settings, sock: T.Any, app: Application) -> IO[Unit]:  #942 (line in Coconut source)
    """
    runSettingsSocket :: Settings -> Socket -> Application -> IO ()
    -- on a socket (Python's) that's listening already
    """  #946 (line in Coconut source)
    return _coconut_tail_call_of(_run_with)(settings, sock, _no_tls, app)  #947 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSettingsSocket)  #942 (line in Coconut source)


def _listening(settings: Settings) -> _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], IO[Unit]]], IO[Unit]]:  #950 (line in Coconut source)
    return _coconut_lambda_partial(bracket, IO(lambda: _bind(settings)), lambda sock: IO(lambda: ((__coconut_none_coalesce_5__ if (__coconut_none_coalesce_5__ := sock.close()) else () if __coconut_none_coalesce_5__ is None else __coconut_none_coalesce_5__) if TYPE_CHECKING else () if (__coconut_none_coalesce_5__ := sock.close()) is None else __coconut_none_coalesce_5__)))  #951 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_listening)  #950 (line in Coconut source)


@_coconut_tco  #954 (line in Coconut source)
def runSettings(settings: Settings, app: Application) -> IO[Unit]:  #954 (line in Coconut source)
    """
    runSettings :: Settings -> Application -> IO ()
    """  #957 (line in Coconut source)
    return _coconut_tail_call_of(_listening(settings))(lambda sock: runSettingsSocket(settings, sock, app))  #958 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSettings)  #954 (line in Coconut source)


@_coconut_tco  #961 (line in Coconut source)
def run(port: Port, app: Application) -> IO[Unit]:  #961 (line in Coconut source)
    """
    run :: Port -> Application -> IO ()
    -- until the program's interrupted, or this thread's killed
    """  #965 (line in Coconut source)
    return _coconut_tail_call_of(runSettings)(setPort(port, defaultSettings), app)  #966 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #961 (line in Coconut source)


@_coconut_tco  #969 (line in Coconut source)
def runEnv(port: Port, app: Application) -> IO[Unit]:  #969 (line in Coconut source)
    """
    runEnv :: Port -> Application -> IO ()
    -- on the port that the PORT environment variable says, if there is one
    """  #973 (line in Coconut source)
    return _coconut_tail_call_of((bind))(IO(lambda: int(_os.environ.get("PORT", port))), _coconut_complex_partial(run, {1: app}, 2, ()))  #974 (line in Coconut source)


# For tests:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runEnv)  #969 (line in Coconut source)


@_coconut_tco  #980 (line in Coconut source)
def openFreePort() -> IO[(_coconut.typing.Tuple[Port, T.Any])]:  #980 (line in Coconut source)
    """
    openFreePort :: IO (Port, Socket)
    -- a socket, for this computer only, and the port that it's listening on
    """  #984 (line in Coconut source)
    return _coconut_tail_call_of((bind))(IO(lambda: _bind(defaultSettings._replace(settingsHost="127.0.0.1", settingsPort=0))),  #985 (line in Coconut source)
        (lambda sock: IO.__pure__((sock.getsockname()[1], sock))))  #986 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openFreePort)  #980 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #990 (line in Coconut source)

def withApplicationSettings(  #990 (line in Coconut source)
    settings: Settings,  #991 (line in Coconut source)
    make_app: IO[Application],  #992 (line in Coconut source)
    action: _coconut.typing.Callable[[Port], IO[_coconut_typevar_A_0]]  #993 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_0]:  #994 (line in Coconut source)
    """
    withApplicationSettings :: Settings -> IO Application -> (Port -> IO a) -> IO a
    """  #997 (line in Coconut source)
    return T.cast(IO[_coconut_typevar_A_0], (bind)(make_app, _coconut_complex_partial(_serving, {0: settings, 2: action}, 3, ())))  #998 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withApplicationSettings)  #990 (line in Coconut source)


@_coconut_tco  #1001 (line in Coconut source)
def _serving(  #1001 (line in Coconut source)
    settings: Settings,  #1002 (line in Coconut source)
    app: Application,  #1003 (line in Coconut source)
    action: _coconut.typing.Callable[[Port], IO[T.Any]]  #1004 (line in Coconut source)
    ) -> IO[T.Any]:  #1005 (line in Coconut source)
    @_coconut_tco  #1006 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #1006 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1006 (line in Coconut source)
        if TYPE_CHECKING:  #1006 (line in Coconut source)
            _coconut_match_set_name_port = _coconut_sentinel  #1006 (line in Coconut source)
            _coconut_match_set_name_sock = _coconut_sentinel  #1006 (line in Coconut source)
            port = _coconut_sentinel  #1006 (line in Coconut source)
            sock = _coconut_sentinel  #1006 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1008 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1006 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #1006 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((port, sock))', _coconut_match_args, _coconut_match_kwargs)  #1006 (line in Coconut source)
        _coconut_match_temp_21 = _coconut_match_args[0]  #1006 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 2)):  #1006 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((port, sock))', _coconut_match_args, _coconut_match_kwargs)  #1006 (line in Coconut source)
        _coconut_match_set_name_port = _coconut_match_temp_21[0]  #1006 (line in Coconut source)
        _coconut_match_set_name_sock = _coconut_match_temp_21[1]  #1006 (line in Coconut source)
        if _coconut_match_kwargs:  #1006 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((port, sock))', _coconut_match_args, _coconut_match_kwargs)  #1006 (line in Coconut source)
        port = _coconut_match_set_name_port  #1006 (line in Coconut source)
        sock = _coconut_match_set_name_sock  #1006 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #1006 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((port, sock))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1006 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(  #1008 (line in Coconut source)
                    lambda thread: (port, thread), forkIO(runSettingsSocket(settings, sock, app)))  #1009 (line in Coconut source)

    if TYPE_CHECKING:  #1006 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(killThread(thread)) for [_coconut_wildcard, thread] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1012 (line in Coconut source)
    else:  #1006 (line in Coconut source)
        @_coconut_tco  #1006 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #1006 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1006 (line in Coconut source)
            if TYPE_CHECKING:  #1006 (line in Coconut source)
                _coconut_match_set_name_thread = _coconut_sentinel  #1006 (line in Coconut source)
                thread = _coconut_sentinel  #1006 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1012 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1006 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #1006 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, thread))', _coconut_match_args, _coconut_match_kwargs)  #1006 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_args[0]  #1006 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_22, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_22) == 2)):  #1006 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, thread))', _coconut_match_args, _coconut_match_kwargs)  #1006 (line in Coconut source)
            _coconut_match_set_name_thread = _coconut_match_temp_22[1]  #1006 (line in Coconut source)
            if _coconut_match_kwargs:  #1006 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, thread))', _coconut_match_args, _coconut_match_kwargs)  #1006 (line in Coconut source)
            thread = _coconut_match_set_name_thread  #1006 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #1006 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, thread))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1006 (line in Coconut source)
            return _coconut_tail_call_of(killThread)(thread)  #1012 (line in Coconut source)

    if TYPE_CHECKING:  #1006 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(action(port)) for [port, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1013 (line in Coconut source)
    else:  #1006 (line in Coconut source)
        @_coconut_tco  #1006 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #1006 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1006 (line in Coconut source)
            if TYPE_CHECKING:  #1006 (line in Coconut source)
                _coconut_match_set_name_port = _coconut_sentinel  #1006 (line in Coconut source)
                port = _coconut_sentinel  #1006 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1013 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1006 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #1006 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((port, _))', _coconut_match_args, _coconut_match_kwargs)  #1006 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_match_args[0]  #1006 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_23, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_23) == 2)):  #1006 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((port, _))', _coconut_match_args, _coconut_match_kwargs)  #1006 (line in Coconut source)
            _coconut_match_set_name_port = _coconut_match_temp_23[0]  #1006 (line in Coconut source)
            if _coconut_match_kwargs:  #1006 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((port, _))', _coconut_match_args, _coconut_match_kwargs)  #1006 (line in Coconut source)
            port = _coconut_match_set_name_port  #1006 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #1006 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((port, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1006 (line in Coconut source)
            return _coconut_tail_call_of(action)(port)  #1013 (line in Coconut source)

    return _coconut_tail_call_of(bracket)(  #1006 (line in Coconut source)
        (bind)  #1007 (line in Coconut source)
        (  #1006 (line in Coconut source)
        openFreePort(), (_coconut_lambda_0)),  #1007 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(killThread(thread)) for [_coconut_wildcard, thread] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)),  #1012 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(action(port)) for [port, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)))  #1013 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_serving)  #1001 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #1017 (line in Coconut source)

@_coconut_tco  #1021 (line in Coconut source)
def withApplication(make_app: IO[Application], action: _coconut.typing.Callable[[Port], IO[_coconut_typevar_A_1]]) -> IO[_coconut_typevar_A_1]:  #1017 (line in Coconut source)
    """
    withApplication :: IO Application -> (Port -> IO a) -> IO a
    -- runs the action with a server for the application on a free port
    """  #1021 (line in Coconut source)
    return _coconut_tail_call_of(withApplicationSettings)(defaultSettings, make_app, action)  #1022 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withApplication)  #1017 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #1025 (line in Coconut source)

def testWithApplicationSettings(  #1025 (line in Coconut source)
    settings: Settings,  #1026 (line in Coconut source)
    make_app: IO[Application],  #1027 (line in Coconut source)
    action: _coconut.typing.Callable[[Port], IO[_coconut_typevar_A_2]]  #1028 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_2]:  #1029 (line in Coconut source)
    """
    testWithApplicationSettings :: Settings -> IO Application -> (Port -> IO a) -> IO a
    """  #1032 (line in Coconut source)
    return T.cast(  #1033 (line in Coconut source)
        IO[_coconut_typevar_A_2],  #1034 (line in Coconut source)
        (bind)(myThreadId,  #1035 (line in Coconut source)
            (lambda caller: withApplicationSettings(  #1036 (line in Coconut source)
                _throwing_to(caller, settings), make_app, action))))  #1037 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testWithApplicationSettings)  #1025 (line in Coconut source)


@_coconut_tco  #1043 (line in Coconut source)
def _throwing_to(caller: ThreadId, settings: Settings) -> Settings:  #1043 (line in Coconut source)
    return _coconut_tail_call_of((setOnException))(  #1044 (line in Coconut source)
        lambda _req, exc: throwTo(caller, exc) if defaultShouldDisplayException(  #1045 (line in Coconut source)
            exc  #1046 (line in Coconut source)
        ) else IO.__pure__(()), settings)  #1047 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throwing_to)  #1043 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #1051 (line in Coconut source)

@_coconut_tco  #1055 (line in Coconut source)
def testWithApplication(make_app: IO[Application], action: _coconut.typing.Callable[[Port], IO[_coconut_typevar_A_3]]) -> IO[_coconut_typevar_A_3]:  #1051 (line in Coconut source)
    """
    testWithApplication :: IO Application -> (Port -> IO a) -> IO a
    -- withApplication, for tests: what the application throws, this does too
    """  #1055 (line in Coconut source)
    return _coconut_tail_call_of(testWithApplicationSettings)(defaultSettings, make_app, action)  #1056 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testWithApplication)  #1051 (line in Coconut source)


__all__ = [  #1059 (line in Coconut source)
    "Port",  #1060 (line in Coconut source)
    "HostPreference",  #1061 (line in Coconut source)
    "warpVersion",  #1062 (line in Coconut source)
    "InvalidRequest",  #1063 (line in Coconut source)
    "defaultShouldDisplayException",  #1064 (line in Coconut source)
    "defaultOnException",  #1065 (line in Coconut source)
    "defaultOnExceptionResponse",  #1066 (line in Coconut source)
    "exceptionResponseForDebug",  #1067 (line in Coconut source)
    "Settings",  #1068 (line in Coconut source)
    "defaultSettings",  #1069 (line in Coconut source)
    "setPort",  #1070 (line in Coconut source)
    "setHost",  #1071 (line in Coconut source)
    "setOnException",  #1072 (line in Coconut source)
    "setOnExceptionResponse",  #1073 (line in Coconut source)
    "setOnOpen",  #1074 (line in Coconut source)
    "setOnClose",  #1075 (line in Coconut source)
    "setTimeout",  #1076 (line in Coconut source)
    "setBeforeMainLoop",  #1077 (line in Coconut source)
    "setNoParsePath",  #1078 (line in Coconut source)
    "setInstallShutdownHandler",  #1079 (line in Coconut source)
    "setGracefulShutdownTimeout",  #1080 (line in Coconut source)
    "setServerName",  #1081 (line in Coconut source)
    "setMaximumBodyFlush",  #1082 (line in Coconut source)
    "setLogger",  #1083 (line in Coconut source)
    "setAltSvc",  #1084 (line in Coconut source)
    "getPort",  #1085 (line in Coconut source)
    "getHost",  #1086 (line in Coconut source)
    "runSettingsSocket",  #1087 (line in Coconut source)
    "runSettings",  #1088 (line in Coconut source)
    "run",  #1089 (line in Coconut source)
    "runEnv",  #1090 (line in Coconut source)
    "openFreePort",  #1091 (line in Coconut source)
    "withApplicationSettings",  #1092 (line in Coconut source)
    "withApplication",  #1093 (line in Coconut source)
    "testWithApplicationSettings",  #1094 (line in Coconut source)
    "testWithApplication"]  #1095 (line in Coconut source)
