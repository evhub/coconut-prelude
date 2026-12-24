#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x96945ee8

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Network/WebSockets/Client.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.WebSockets.Client: connecting to a WebSocket. For one whose address starts with
wss://, see Wuss.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



import socket as _socket  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

from prelude.base.classes import seqM  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
import prelude.base.http1 as _H  #13 (line in Coconut source)
from prelude.Control.Exception import bracket  #14 (line in Coconut source)
from prelude.Network.WebSockets.Connection import Connection  #15 (line in Coconut source)
from prelude.Network.WebSockets.Connection import _connection  #15 (line in Coconut source)
from prelude.Network.WebSockets.Connection.Options import ConnectionOptions  #16 (line in Coconut source)
from prelude.Network.WebSockets.Connection.Options import defaultConnectionOptions  #16 (line in Coconut source)
from prelude.Network.WebSockets.Http import ConnectionTimeout  #17 (line in Coconut source)
from prelude.Network.WebSockets.Http import Headers  #17 (line in Coconut source)
from prelude.Network.WebSockets.Http import OtherHandshakeException  #17 (line in Coconut source)
from prelude.Network.WebSockets.Http import RequestHead  #17 (line in Coconut source)
from prelude.Network.WebSockets.Http import _read_response_head  #17 (line in Coconut source)
from prelude.Network.WebSockets.Http import encodeRequestHead  #17 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13 import createRequest  #25 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13 import finishResponse  #25 (line in Coconut source)
from prelude.Network.WebSockets.Stream import Stream  #26 (line in Coconut source)
from prelude.Network.WebSockets.Stream import close  #26 (line in Coconut source)
from prelude.Network.WebSockets.Stream import makeSocketStream  #26 (line in Coconut source)
from prelude.Network.WebSockets.Stream import write  #26 (line in Coconut source)
from prelude.Network.WebSockets.Types import ClientConnection  #27 (line in Coconut source)
from prelude.Network.WebSockets.Types import ConnectionClosed  #27 (line in Coconut source)


#: type ClientApp a = Connection -> IO a
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #31 (line in Coconut source)
if TYPE_CHECKING:  #31 (line in Coconut source)
    ClientApp = _coconut.TypeAliasType("ClientApp", '_coconut.typing.Callable[[Connection], IO[_coconut_typevar_A_0]]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    ClientApp = _coconut_type_alias('ClientApp', '_coconut.typing.Callable[[Connection], IO[_coconut_typevar_A_0]]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #31 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #34 (line in Coconut source)

@_coconut_tco  #34 (line in Coconut source)
def runClient(host: str, port: int, path: str, app: ClientApp[_coconut_typevar_A_1]) -> IO[_coconut_typevar_A_1]:  #34 (line in Coconut source)
    """
    runClient :: String -> Int -> String -> ClientApp a -> IO a
    -- connects, and closes the connection when the application's done
    """  #38 (line in Coconut source)
    return _coconut_tail_call_of(runClientWith)(host, port, path, defaultConnectionOptions, [], app)  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runClient)  #34 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #42 (line in Coconut source)

@_coconut_tco  #42 (line in Coconut source)
def runClientWith(  #42 (line in Coconut source)
    host: str, port: int, path: str, options: ConnectionOptions, headers: Headers, app: ClientApp[_coconut_typevar_A_2]  #43 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_2]:  #44 (line in Coconut source)
    """
    runClientWith :: String -> Int -> String -> ConnectionOptions -> Headers -> ClientApp a -> IO a
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(  #48 (line in Coconut source)
        IO(lambda: _connect(host, port, options.connectionTimeout)),  #49 (line in Coconut source)
        lambda sock: IO(sock.close),  #50 (line in Coconut source)
        lambda sock: runClientWithSocket(  #51 (line in Coconut source)
            sock, host if port == 80 else f"{host}:{port}", path or "/", options, headers, app))  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runClientWith)  #42 (line in Coconut source)


def _connect(host: str, port: int, seconds: int) -> T.Any:  #57 (line in Coconut source)
    try:  #58 (line in Coconut source)
        return _H.connect_tcp(host, port, seconds)  #59 (line in Coconut source)
    except _socket.timeout:  #60 (line in Coconut source)
        raise ConnectionTimeout() from None  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_connect)  #57 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #64 (line in Coconut source)

@_coconut_tco  #64 (line in Coconut source)
def runClientWithSocket(  #64 (line in Coconut source)
    sock: T.Any, host: str, path: str, options: ConnectionOptions, headers: Headers, app: ClientApp[_coconut_typevar_A_3]  #65 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_3]:  #66 (line in Coconut source)
    """
    runClientWithSocket :: Socket -> String -> String -> ConnectionOptions -> Headers -> ClientApp a -> IO a
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(  #70 (line in Coconut source)
        IO(lambda: makeSocketStream(sock)),  #71 (line in Coconut source)
        close,  #72 (line in Coconut source)
        lambda stream: runClientWithStream(stream, host, path, options, headers, app))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runClientWithSocket)  #64 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #77 (line in Coconut source)

@_coconut_tco  #77 (line in Coconut source)
def runClientWithStream(  #77 (line in Coconut source)
    stream: Stream, host: str, path: str, options: ConnectionOptions, headers: Headers, app: ClientApp[_coconut_typevar_A_4]  #78 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_4]:  #79 (line in Coconut source)
    """
    runClientWithStream :: Stream -> String -> String -> ConnectionOptions -> Headers -> ClientApp a -> IO a
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(newClientConnection(stream, host, path, options, headers).__bind__)(app)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runClientWithStream)  #77 (line in Coconut source)


@do  #86 (line in Coconut source)
async def newClientConnection(  #87 (line in Coconut source)
    stream: Stream, host: str, path: str, options: ConnectionOptions, headers: Headers  #88 (line in Coconut source)
    ) -> IO[Connection]:  #89 (line in Coconut source)
    """
    newClientConnection :: Stream -> String -> String -> ConnectionOptions -> Headers -> IO Connection
    -- asks for a WebSocket, over something that's connected already
    """  #93 (line in Coconut source)
    request = await createRequest(host.encode(), path.encode(), False, headers)  #94 (line in Coconut source)
    await write(stream, encodeRequestHead(request))  #95 (line in Coconut source)
    await checkServerResponse(stream, request)  #96 (line in Coconut source)
    return streamToClientConnection(stream, options)  #97 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(newClientConnection)  #86 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def checkServerResponse(stream: Stream, request: RequestHead) -> IO[Unit]:  #100 (line in Coconut source)
    """
    checkServerResponse :: Stream -> RequestHead -> IO ()
    -- throws a HandshakeException if the server didn't agree
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(IO(lambda: _check_response(stream, request)), IO.__pure__(()))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkServerResponse)  #100 (line in Coconut source)


def _check_response(stream: Stream, request: RequestHead) -> None:  #108 (line in Coconut source)
    try:  #109 (line in Coconut source)
        response = _read_response_head(stream)  #110 (line in Coconut source)
    except ConnectionClosed:  #111 (line in Coconut source)
        raise OtherHandshakeException(  #112 (line in Coconut source)
            "Network.WebSockets.Client.newClientConnection: no handshake response from server"  #113 (line in Coconut source)
            ) from None  #114 (line in Coconut source)
    finishResponse(request, response)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_response)  #108 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def streamToClientConnection(stream: Stream, options: ConnectionOptions) -> IO[Connection]:  #118 (line in Coconut source)
    """
    streamToClientConnection :: Stream -> ConnectionOptions -> IO Connection
    -- a connection that the server has agreed to already
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(_connection)(ClientConnection(), options, [], stream)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(streamToClientConnection)  #118 (line in Coconut source)


__all__ = [  #126 (line in Coconut source)
    "runClient",  #127 (line in Coconut source)
    "runClientWith",  #128 (line in Coconut source)
    "runClientWithSocket",  #129 (line in Coconut source)
    "runClientWithStream",  #130 (line in Coconut source)
    "checkServerResponse",  #131 (line in Coconut source)
    "streamToClientConnection",  #132 (line in Coconut source)
    "ClientApp",  #133 (line in Coconut source)
    "newClientConnection"]  #134 (line in Coconut source)
