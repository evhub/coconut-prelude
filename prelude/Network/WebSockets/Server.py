#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfdf6a957

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Network/WebSockets/Server.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.WebSockets.Server: a server that does nothing but WebSockets. To have them next to
the rest of a site, see Network.Wai.Handler.WebSockets.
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

from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.foldable import mapM  #11 (line in Coconut source)
from prelude.base.io import IO  #12 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
import prelude.base.http1 as _H  #14 (line in Coconut source)
from prelude.Control.Concurrent.Async import Async  #15 (line in Coconut source)
from prelude.Control.Concurrent.Async import asyncWithUnmask  #15 (line in Coconut source)
from prelude.Control.Concurrent.Async import cancelMany  #15 (line in Coconut source)
from prelude.Control.Concurrent.Async import poll  #15 (line in Coconut source)
from prelude.Control.Exception import bracket  #16 (line in Coconut source)
from prelude.Control.Exception import finally_  #16 (line in Coconut source)
from prelude.Control.Exception import mask_  #16 (line in Coconut source)
from prelude.Data.IORef import IORef  #17 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #17 (line in Coconut source)
from prelude.Data.IORef import newIORef  #17 (line in Coconut source)
from prelude.Data.IORef import readIORef  #17 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #17 (line in Coconut source)
from prelude.Network.WebSockets.Connection import PendingConnection  #18 (line in Coconut source)
from prelude.Network.WebSockets.Connection.Options import ConnectionOptions  #19 (line in Coconut source)
from prelude.Network.WebSockets.Connection.Options import defaultConnectionOptions  #19 (line in Coconut source)
from prelude.Network.WebSockets.Connection.PingPong import PongTimeout  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Network.WebSockets.Http import _read_request_head  #24 (line in Coconut source)
from prelude.Network.WebSockets.Stream import Stream  #25 (line in Coconut source)
from prelude.Network.WebSockets.Stream import close  #25 (line in Coconut source)
from prelude.Network.WebSockets.Stream import makeSocketStream  #25 (line in Coconut source)


#: type ServerApp = PendingConnection -> IO ()
if TYPE_CHECKING:  #29 (line in Coconut source)
    ServerApp = _coconut.TypeAliasType("ServerApp", '_coconut.typing.Callable[[PendingConnection], IO[T.Any]]')  # type: _coconut.typing.TypeAlias  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    ServerApp = _coconut_type_alias('ServerApp', '_coconut.typing.Callable[[PendingConnection], IO[T.Any]]', _coconut.globals())  #29 (line in Coconut source)



class ServerOptions(_coconut.NamedTuple("ServerOptions", [("serverHost", 'str'), ("serverPort", 'int'), ("serverConnectionOptions", 'ConnectionOptions')])):  #32 (line in Coconut source)
    """
    data ServerOptions = ServerOptions {serverHost :: String, serverPort :: Int, serverConnectionOptions :: ConnectionOptions}
    """  #39 (line in Coconut source)


    #: defaultServerOptions :: ServerOptions
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('serverHost', 'serverPort', 'serverConnectionOptions')  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        serverHost: str  #32 (line in Coconut source)
        serverPort: int  #32 (line in Coconut source)
        serverConnectionOptions: ConnectionOptions  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (serverHost, serverPort, serverConnectionOptions,) = _coconut.data_field_getters(3)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    def __new__(cls,  #32 (line in Coconut source)
        serverHost: str="127.0.0.1",  #33 (line in Coconut source)
        serverPort: int=8080,  #34 (line in Coconut source)
        serverConnectionOptions: ConnectionOptions=defaultConnectionOptions):  #35 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (serverHost, serverPort, serverConnectionOptions))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #32 (line in Coconut source)
        _field_defaults = {"serverHost": __new__.__defaults__[0], "serverPort": __new__.__defaults__[1], "serverConnectionOptions": __new__.__defaults__[2]}  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('serverHost', 'serverPort', 'serverConnectionOptions'))  #32 (line in Coconut source)

defaultServerOptions: ServerOptions = ServerOptions()  #43 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def runServer(host: str, port: int, app: ServerApp) -> IO[T.Any]:  #46 (line in Coconut source)
    """
    runServer :: String -> Int -> ServerApp -> IO ()
    -- runs the application on each connection, in a thread of its own, until
    --  this thread is interrupted. For any address, the host is "0.0.0.0".
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of(runServerWith)(host, port, defaultConnectionOptions, app)  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runServer)  #46 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def runServerWith(  #55 (line in Coconut source)
    host: str,  #56 (line in Coconut source)
    port: int,  #57 (line in Coconut source)
    options: ConnectionOptions,  #58 (line in Coconut source)
    app: ServerApp  #59 (line in Coconut source)
    ) -> IO[T.Any]:  #60 (line in Coconut source)
    """
    runServerWith :: String -> Int -> ConnectionOptions -> ServerApp -> IO ()
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(runServerWithOptions)(ServerOptions(host, port, options), app)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runServerWith)  #55 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def runServerWithOptions(options: ServerOptions, app: ServerApp) -> IO[T.Any]:  #67 (line in Coconut source)
    """
    runServerWithOptions :: ServerOptions -> ServerApp -> IO a
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(  #71 (line in Coconut source)
        makeListenSocket(options.serverHost, options.serverPort),  #72 (line in Coconut source)
        lambda sock: IO(sock.close),  #73 (line in Coconut source)
        lambda sock: _run_on(sock, options.serverConnectionOptions, app))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runServerWithOptions)  #67 (line in Coconut source)


@do  #78 (line in Coconut source)
async def _run_on(sock: T.Any, options: ConnectionOptions, app: ServerApp) -> IO[T.Any]:  #79 (line in Coconut source)
    """Accept connections forever. When this is interrupted, they are too."""  #80 (line in Coconut source)
    running: IORef[T.List[Async[T.Any]]] = await newIORef([])  #81 (line in Coconut source)
    return (finally_)(_accept_all(sock, options, app, running),  #82 (line in Coconut source)
        ((bind)(readIORef(running), cancelMany)))  #83 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_on)  #78 (line in Coconut source)


@do  #87 (line in Coconut source)
async def _accept_all(  #88 (line in Coconut source)
    sock: T.Any,  #89 (line in Coconut source)
    options: ConnectionOptions,  #90 (line in Coconut source)
    app: ServerApp,  #91 (line in Coconut source)
    running: IORef[T.List[Async[T.Any]]]  #92 (line in Coconut source)
    ) -> IO[T.Any]:  #93 (line in Coconut source)
    accepted = await IO(lambda: _H.accept(sock, "Network.WebSockets"))  #94 (line in Coconut source)
    if accepted is not None:  #95 (line in Coconut source)
        await mask_(  #96 (line in Coconut source)
            (bind)(  #98 (line in Coconut source)
            _start(accepted[0], options, app),  #97 (line in Coconut source)
            (lambda thread: modifyIORef(running, lambda threads: [*threads, thread]))))  #98 (line in Coconut source)
        await _forget_finished(running)  #100 (line in Coconut source)
    return _accept_all(sock, options, app, running)  #101 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_accept_all)  #87 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def _start(  #104 (line in Coconut source)
    client: T.Any,  #105 (line in Coconut source)
    options: ConnectionOptions,  #106 (line in Coconut source)
    app: ServerApp  #107 (line in Coconut source)
    ) -> IO[Async[T.Any]]:  #108 (line in Coconut source)
    return _coconut_tail_call_of(asyncWithUnmask)(  #109 (line in Coconut source)
        lambda unmask: (finally_)(unmask(_run_app(client, options, app)), IO(client.close)))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #104 (line in Coconut source)


@do  #114 (line in Coconut source)
async def _forget_finished(running: IORef[T.List[Async[T.Any]]]) -> IO[Unit]:  #115 (line in Coconut source)
    threads = await readIORef(running)  #116 (line in Coconut source)
    finished = await mapM(poll, threads)  #117 (line in Coconut source)
    return writeIORef(  #118 (line in Coconut source)
        running,  #119 (line in Coconut source)
        [thread for thread, result in zip(threads, finished) if result == nothing])  #120 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_forget_finished)  #114 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def makeListenSocket(host: str, port: int) -> IO[T.Any]:  #124 (line in Coconut source)
    """
    makeListenSocket :: String -> Int -> IO Socket
    -- port 0 is any that's free
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _listen_on(host, port))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeListenSocket)  #124 (line in Coconut source)


def _listen_on(host: str, port: int) -> T.Any:  #132 (line in Coconut source)
    family, kind, protocol, _, address = _socket.getaddrinfo(  #133 (line in Coconut source)
        host, port, type=_socket.SOCK_STREAM  #134 (line in Coconut source)
        )[0]  #135 (line in Coconut source)
    sock = _socket.socket(family, kind, protocol)  #136 (line in Coconut source)
    try:  #137 (line in Coconut source)
        sock.setsockopt(_socket.SOL_SOCKET, _socket.SO_REUSEADDR, 1)  #138 (line in Coconut source)
        sock.bind(address)  #139 (line in Coconut source)
        sock.listen(128)  #140 (line in Coconut source)
        sock.setblocking(False)  #141 (line in Coconut source)
    except BaseException:  #142 (line in Coconut source)
        sock.close()  #143 (line in Coconut source)
        raise  #144 (line in Coconut source)
    return sock  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_listen_on)  #132 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def _run_app(client: T.Any, options: ConnectionOptions, app: ServerApp) -> IO[T.Any]:  #148 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(  #149 (line in Coconut source)
        makePendingConnection(client, options),  #150 (line in Coconut source)
        lambda pending: close(pending.pendingStream),  #151 (line in Coconut source)
        app)  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_app)  #148 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def makePendingConnection(  #156 (line in Coconut source)
    sock: T.Any,  #157 (line in Coconut source)
    options: ConnectionOptions  #158 (line in Coconut source)
    ) -> IO[PendingConnection]:  #159 (line in Coconut source)
    """
    makePendingConnection :: Socket -> ConnectionOptions -> IO PendingConnection
    -- from a socket that a client has connected to
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of((bind))(IO(lambda: _without_delay(sock)),  #164 (line in Coconut source)
        (lambda sock: makePendingConnectionFromStream(makeSocketStream(sock), options)))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makePendingConnection)  #156 (line in Coconut source)


def _without_delay(sock: T.Any) -> T.Any:  #169 (line in Coconut source)
    if sock.family in (_socket.AF_INET, _socket.AF_INET6):  #170 (line in Coconut source)
        sock.setsockopt(_socket.IPPROTO_TCP, _socket.TCP_NODELAY, 1)  #171 (line in Coconut source)
    return sock  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_delay)  #169 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def makePendingConnectionFromStream(  #175 (line in Coconut source)
    stream: Stream,  #176 (line in Coconut source)
    options: ConnectionOptions  #177 (line in Coconut source)
    ) -> IO[PendingConnection]:  #178 (line in Coconut source)
    """
    makePendingConnectionFromStream :: Stream -> ConnectionOptions -> IO PendingConnection
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #182 (line in Coconut source)
        lambda: PendingConnection(  #183 (line in Coconut source)
            options, _read_request_head(stream, False), const(IO.__pure__(())), stream))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makePendingConnectionFromStream)  #175 (line in Coconut source)


__all__ = [  #189 (line in Coconut source)
    "PongTimeout",  #190 (line in Coconut source)
    "ServerOptions",  #191 (line in Coconut source)
    "defaultServerOptions",  #192 (line in Coconut source)
    "runServer",  #193 (line in Coconut source)
    "runServerWith",  #194 (line in Coconut source)
    "runServerWithOptions",  #195 (line in Coconut source)
    "makeListenSocket",  #196 (line in Coconut source)
    "makePendingConnection",  #197 (line in Coconut source)
    "makePendingConnectionFromStream",  #198 (line in Coconut source)
    "ServerApp"]  #199 (line in Coconut source)
