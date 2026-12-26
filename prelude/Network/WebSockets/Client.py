#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9ef13bca

# Compiled with Coconut version 3.4.0-post_dev75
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
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



import socket as _socket  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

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
from prelude.Network.WebSockets.Http import ConnectionTimeout  #20 (line in Coconut source)
from prelude.Network.WebSockets.Http import Headers  #20 (line in Coconut source)
from prelude.Network.WebSockets.Http import OtherHandshakeException  #20 (line in Coconut source)
from prelude.Network.WebSockets.Http import RequestHead  #20 (line in Coconut source)
from prelude.Network.WebSockets.Http import _read_response_head  #20 (line in Coconut source)
from prelude.Network.WebSockets.Http import encodeRequestHead  #20 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13 import createRequest  #28 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13 import finishResponse  #28 (line in Coconut source)
from prelude.Network.WebSockets.Stream import Stream  #29 (line in Coconut source)
from prelude.Network.WebSockets.Stream import close  #29 (line in Coconut source)
from prelude.Network.WebSockets.Stream import makeSocketStream  #29 (line in Coconut source)
from prelude.Network.WebSockets.Stream import write  #29 (line in Coconut source)
from prelude.Network.WebSockets.Types import ClientConnection  #30 (line in Coconut source)
from prelude.Network.WebSockets.Types import ConnectionClosed  #30 (line in Coconut source)


#: type ClientApp a = Connection -> IO a
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #34 (line in Coconut source)
if TYPE_CHECKING:  #34 (line in Coconut source)
    ClientApp = _coconut.TypeAliasType("ClientApp", '_coconut.typing.Callable[[Connection], IO[_coconut_typevar_A_0]]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    ClientApp = _coconut_type_alias('ClientApp', '_coconut.typing.Callable[[Connection], IO[_coconut_typevar_A_0]]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #34 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #37 (line in Coconut source)

@_coconut_tco  #41 (line in Coconut source)
def runClient(host: str, port: int, path: str, app: ClientApp[_coconut_typevar_A_1]) -> IO[_coconut_typevar_A_1]:  #37 (line in Coconut source)
    """
    runClient :: String -> Int -> String -> ClientApp a -> IO a
    -- connects, and closes the connection when the application's done
    """  #41 (line in Coconut source)
    return _coconut_tail_call_of(runClientWith)(host, port, path, defaultConnectionOptions, [], app)  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runClient)  #37 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #45 (line in Coconut source)

@_coconut_tco  #55 (line in Coconut source)
def runClientWith(  #45 (line in Coconut source)
    host: str,  #46 (line in Coconut source)
    port: int,  #47 (line in Coconut source)
    path: str,  #48 (line in Coconut source)
    options: ConnectionOptions,  #49 (line in Coconut source)
    headers: Headers,  #50 (line in Coconut source)
    app: ClientApp[_coconut_typevar_A_2]  #51 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_2]:  #52 (line in Coconut source)
    """
    runClientWith :: String -> Int -> String -> ConnectionOptions -> Headers -> ClientApp a -> IO a
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(  #56 (line in Coconut source)
        IO(lambda: _connect(host, port, options.connectionTimeout)),  #57 (line in Coconut source)
        lambda sock: IO(sock.close),  #58 (line in Coconut source)
        lambda sock: runClientWithSocket(  #59 (line in Coconut source)
            sock,  #60 (line in Coconut source)
            host if port == 80 else f"{host}:{port}",  #61 (line in Coconut source)
            path or "/",  #62 (line in Coconut source)
            options,  #63 (line in Coconut source)
            headers,  #64 (line in Coconut source)
            app))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runClientWith)  #45 (line in Coconut source)


def _connect(host: str, port: int, seconds: int) -> T.Any:  #70 (line in Coconut source)
    try:  #71 (line in Coconut source)
        return _H.connect_tcp(host, port, seconds)  #72 (line in Coconut source)
    except _socket.timeout:  #73 (line in Coconut source)
        raise ConnectionTimeout() from None  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_connect)  #70 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #77 (line in Coconut source)

@_coconut_tco  #87 (line in Coconut source)
def runClientWithSocket(  #77 (line in Coconut source)
    sock: T.Any,  #78 (line in Coconut source)
    host: str,  #79 (line in Coconut source)
    path: str,  #80 (line in Coconut source)
    options: ConnectionOptions,  #81 (line in Coconut source)
    headers: Headers,  #82 (line in Coconut source)
    app: ClientApp[_coconut_typevar_A_3]  #83 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_3]:  #84 (line in Coconut source)
    """
    runClientWithSocket :: Socket -> String -> String -> ConnectionOptions -> Headers -> ClientApp a -> IO a
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(  #88 (line in Coconut source)
        IO(lambda: makeSocketStream(sock)),  #89 (line in Coconut source)
        close,  #90 (line in Coconut source)
        lambda stream: runClientWithStream(stream, host, path, options, headers, app))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runClientWithSocket)  #77 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #95 (line in Coconut source)

@_coconut_tco  #105 (line in Coconut source)
def runClientWithStream(  #95 (line in Coconut source)
    stream: Stream,  #96 (line in Coconut source)
    host: str,  #97 (line in Coconut source)
    path: str,  #98 (line in Coconut source)
    options: ConnectionOptions,  #99 (line in Coconut source)
    headers: Headers,  #100 (line in Coconut source)
    app: ClientApp[_coconut_typevar_A_4]  #101 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_4]:  #102 (line in Coconut source)
    """
    runClientWithStream :: Stream -> String -> String -> ConnectionOptions -> Headers -> ClientApp a -> IO a
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(newClientConnection(stream, host, path, options, headers).__bind__)(app)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runClientWithStream)  #95 (line in Coconut source)


@do  #109 (line in Coconut source)
async def newClientConnection(  #110 (line in Coconut source)
    stream: Stream,  #111 (line in Coconut source)
    host: str,  #112 (line in Coconut source)
    path: str,  #113 (line in Coconut source)
    options: ConnectionOptions,  #114 (line in Coconut source)
    headers: Headers  #115 (line in Coconut source)
    ) -> IO[Connection]:  #116 (line in Coconut source)
    """
    newClientConnection :: Stream -> String -> String -> ConnectionOptions -> Headers -> IO Connection
    -- asks for a WebSocket, over something that's connected already
    """  #120 (line in Coconut source)
    request = await createRequest(host.encode(), path.encode(), False, headers)  #121 (line in Coconut source)
    await write(stream, encodeRequestHead(request))  #122 (line in Coconut source)
    await checkServerResponse(stream, request)  #123 (line in Coconut source)
    return streamToClientConnection(stream, options)  #124 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(newClientConnection)  #109 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def checkServerResponse(stream: Stream, request: RequestHead) -> IO[Unit]:  #127 (line in Coconut source)
    """
    checkServerResponse :: Stream -> RequestHead -> IO ()
    -- throws a HandshakeException if the server didn't agree
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(IO(lambda: _check_response(stream, request)), IO.__pure__(()))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkServerResponse)  #127 (line in Coconut source)


def _check_response(stream: Stream, request: RequestHead) -> None:  #135 (line in Coconut source)
    try:  #136 (line in Coconut source)
        response = _read_response_head(stream)  #137 (line in Coconut source)
    except ConnectionClosed:  #138 (line in Coconut source)
        raise OtherHandshakeException(  #139 (line in Coconut source)
            "Network.WebSockets.Client.newClientConnection: no handshake response from server"  #140 (line in Coconut source)
            ) from None  #141 (line in Coconut source)
    finishResponse(request, response)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_response)  #135 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def streamToClientConnection(  #145 (line in Coconut source)
    stream: Stream,  #146 (line in Coconut source)
    options: ConnectionOptions  #147 (line in Coconut source)
    ) -> IO[Connection]:  #148 (line in Coconut source)
    """
    streamToClientConnection :: Stream -> ConnectionOptions -> IO Connection
    -- a connection that the server has agreed to already
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(_connection)(ClientConnection(), options, [], stream)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(streamToClientConnection)  #145 (line in Coconut source)


__all__ = [  #156 (line in Coconut source)
    "runClient",  #157 (line in Coconut source)
    "runClientWith",  #158 (line in Coconut source)
    "runClientWithSocket",  #159 (line in Coconut source)
    "runClientWithStream",  #160 (line in Coconut source)
    "checkServerResponse",  #161 (line in Coconut source)
    "streamToClientConnection",  #162 (line in Coconut source)
    "ClientApp",  #163 (line in Coconut source)
    "newClientConnection"]  #164 (line in Coconut source)
