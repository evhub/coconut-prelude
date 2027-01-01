#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc87fb3e0

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/tests/test_network_run.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Network.Run.TCP and Network.Run.UDP (the network-run package)."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

from prelude import Just  #5 (line in Coconut source)
from prelude import maybe  #5 (line in Coconut source)
from prelude import nothing  #5 (line in Coconut source)
from prelude import pure  #5 (line in Coconut source)
from prelude import seqM  #5 (line in Coconut source)
from prelude.base.do_notation import do  #6 (line in Coconut source)
from prelude.base.io import IO  #7 (line in Coconut source)
from prelude.base.io import unIO  #7 (line in Coconut source)
from prelude.base.types import Unit  #8 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #9 (line in Coconut source)
from prelude.Control.Concurrent.Async import cancel  #10 (line in Coconut source)
from prelude.Control.Concurrent.Async import mapConcurrently  #10 (line in Coconut source)
from prelude.Control.Concurrent.Async import wait  #10 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #10 (line in Coconut source)
from prelude.Control.Exception import bracket  #11 (line in Coconut source)
from prelude.Data.IORef import IORef  #12 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #12 (line in Coconut source)
from prelude.Data.IORef import newIORef  #12 (line in Coconut source)
from prelude.Data.IORef import readIORef  #12 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #12 (line in Coconut source)
from prelude.Network.Run.TCP import ServerSettings  #13 (line in Coconut source)
from prelude.Network.Run.TCP import defaultSettings  #13 (line in Coconut source)
from prelude.Network.Run.TCP import openTCPServerSocket  #13 (line in Coconut source)
from prelude.Network.Run.TCP import resolve  #13 (line in Coconut source)
from prelude.Network.Run.TCP import runTCPClient  #13 (line in Coconut source)
from prelude.Network.Run.TCP import runTCPClientWithSettings  #13 (line in Coconut source)
from prelude.Network.Run.TCP import runTCPServerWithSocketAndSettings  #13 (line in Coconut source)
from prelude.Network.Run.UDP import openServerSocket  #22 (line in Coconut source)
from prelude.Network.Run.UDP import runUDPClient  #22 (line in Coconut source)
from prelude.Network.Run.UDP import runUDPServer  #22 (line in Coconut source)
from prelude.Network.Run.UDP import runUDPServerFork  #22 (line in Coconut source)
from prelude.Network.Socket import AI_PASSIVE  #28 (line in Coconut source)
from prelude.Network.Socket import Datagram  #28 (line in Coconut source)
from prelude.Network.Socket import SockAddr  #28 (line in Coconut source)
from prelude.Network.Socket import Socket  #28 (line in Coconut source)
from prelude.Network.Socket import Stream  #28 (line in Coconut source)
from prelude.Network.Socket import close  #28 (line in Coconut source)
from prelude.Network.Socket import fdSocket  #28 (line in Coconut source)
from prelude.Network.Socket import openSocket  #28 (line in Coconut source)
from prelude.Network.Socket import socketPort  #28 (line in Coconut source)
from prelude.Network.Socket.ByteString import getContents  #39 (line in Coconut source)
from prelude.Network.Socket.ByteString import recv  #39 (line in Coconut source)
from prelude.Network.Socket.ByteString import recvFrom  #39 (line in Coconut source)
from prelude.Network.Socket.ByteString import sendAll  #39 (line in Coconut source)
from prelude.Network.Socket.ByteString import sendTo  #39 (line in Coconut source)
from prelude.System.Timeout import timeout  #46 (line in Coconut source)

HOST = "127.0.0.1"  #48 (line in Coconut source)


@do  #51 (line in Coconut source)
@_coconut_lazy_annotated  #52 (line in Coconut source)
async def echo(s: Socket) -> IO[Unit]:  #52 (line in Coconut source)
    message = await recv(s, 1024)  #53 (line in Coconut source)
    return (seqM)(sendAll(s, message), echo(s)) if message else pure(())  #54 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #57 (line in Coconut source)

@_coconut_tco  #62 (line in Coconut source)
def serving(  #57 (line in Coconut source)
    settings: ServerSettings,  #58 (line in Coconut source)
    server: _coconut.typing.Callable[[Socket], IO[T.Any]],  #59 (line in Coconut source)
    use: _coconut.typing.Callable[[str, T.Any], IO[_coconut_typevar_A_0]]) -> _coconut_typevar_A_0:  #60 (line in Coconut source)
    """The result of an action that's given the port of a server, and the Async that runs it."""  #62 (line in Coconut source)

    @do  #64 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Socket": lambda: not TYPE_CHECKING and Socket, "IO": lambda: not TYPE_CHECKING and IO, "_coconut_typevar_A_0": lambda: not TYPE_CHECKING and _coconut_typevar_A_0})  #65 (line in Coconut source)
    async def ran(s: Socket) -> IO[_coconut_typevar_A_0]:  #65 (line in Coconut source)
        port = await socketPort(s)  #66 (line in Coconut source)
        return withAsync(  #67 (line in Coconut source)
            runTCPServerWithSocketAndSettings(settings, s, server),  #68 (line in Coconut source)
            lambda running: use(str(port), running))  #69 (line in Coconut source)


    return _coconut_tail_call_of(unIO)(  #72 (line in Coconut source)
        bracket(  #73 (line in Coconut source)
            resolve(Stream, Just(HOST), "0", [AI_PASSIVE(),]).__bind__(  #74 (line in Coconut source)
                openTCPServerSocket),  #75 (line in Coconut source)
            close,  #77 (line in Coconut source)
            ran))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(serving)  #57 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def ask(port: str, message: bytes) -> IO[bytes]:  #83 (line in Coconut source)
    return _coconut_tail_call_of(runTCPClient)(HOST, port, lambda s: (seqM)(sendAll(s, message), recv(s, 1024)))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ask)  #83 (line in Coconut source)


def test_tcp() -> None:  #87 (line in Coconut source)
    questions = [b"one", b"two", b"three"]  #88 (line in Coconut source)
    assert (  #89 (line in Coconut source)
        serving(  #90 (line in Coconut source)
            ServerSettings(), echo, lambda port, _: mapConcurrently(_coconut_partial(ask, port), questions))  #91 (line in Coconut source)
        == questions)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tcp)  #87 (line in Coconut source)


def test_exceptions_of_connections() -> None:  #97 (line in Coconut source)
    errors: IORef[T.List[(_coconut.typing.Tuple[bool, str])]] = unIO(newIORef([]))  #98 (line in Coconut source)

    @_coconut_tco  #100 (line in Coconut source)
    def failing(s: Socket) -> IO[int]:  #100 (line in Coconut source)
        return _coconut_tail_call_of(recv(s, 10).__bind__)(  #100 (line in Coconut source)
            lambda message: IO(lambda: int(message)))  #101 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(failing, None, lambda: {"Socket": lambda: Socket, "IO": lambda: IO, "int": lambda: int})  #100 (line in Coconut source)


    @do  #104 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"str": lambda: not TYPE_CHECKING and str, "T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO, "bytes": lambda: not TYPE_CHECKING and bytes})  #105 (line in Coconut source)
    async def asked(port: str, _: T.Any) -> IO[bytes]:  #105 (line in Coconut source)
        await runTCPClient(HOST, port, lambda s: (seqM)(sendAll(s, b"x"), getContents(s)))  #106 (line in Coconut source)
        # the server goes on
        return runTCPClient(HOST, port, lambda s: (seqM)(sendAll(s, b"3"), getContents(s)))  #108 (line in Coconut source)


    note = lambda peer, err: modifyIORef(  #110 (line in Coconut source)
        errors, lambda seen: [*seen, (peer != nothing, type(err).__name__)])  #111 (line in Coconut source)
    assert serving(ServerSettings(settingsOnException=note), failing, asked) == b""  #113 (line in Coconut source)
    assert unIO(readIORef(errors)) == [(True, "ValueError"),]  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exceptions_of_connections)  #97 (line in Coconut source)


def test_stopping() -> None:  #117 (line in Coconut source)
    stop: IORef[IO[Unit]] = unIO(newIORef(pure(())))  #118 (line in Coconut source)

    @do  #120 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"str": lambda: not TYPE_CHECKING and str, "T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO, "bytes": lambda: not TYPE_CHECKING and bytes})  #121 (line in Coconut source)
    async def stopped(port: str, running: T.Any) -> IO[bytes]:  #121 (line in Coconut source)
        @do  #122 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"Socket": lambda: not TYPE_CHECKING and Socket, "IO": lambda: not TYPE_CHECKING and IO, "bytes": lambda: not TYPE_CHECKING and bytes})  #123 (line in Coconut source)
        async def talking(s: Socket) -> IO[bytes]:  #123 (line in Coconut source)
            await sendAll(s, b"a")  #124 (line in Coconut source)
            first = await recv(s, 1)  #125 (line in Coconut source)
            await (await readIORef(stop))  #126 (line in Coconut source)
            await threadDelay(120000)  #127 (line in Coconut source)
            # this connection can still finish
            await sendAll(s, b"b")  #129 (line in Coconut source)
            return pure(first + await recv(s, 1))  #130 (line in Coconut source)


        answer = await runTCPClient(HOST, port, talking)  #132 (line in Coconut source)
        await wait(running)  #133 (line in Coconut source)
        return pure(answer)  #134 (line in Coconut source)


    assert (  #136 (line in Coconut source)
        serving(  #137 (line in Coconut source)
            ServerSettings(settingsInstallShutdownHandler=_coconut_partial(writeIORef, stop)),  #138 (line in Coconut source)
            echo,  #139 (line in Coconut source)
            stopped)  #140 (line in Coconut source)
        == b"ab")  #142 (line in Coconut source)

    # with a limit, connections that don't end are stopped
    @do  #146 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"str": lambda: not TYPE_CHECKING and str, "T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO, "bytes": lambda: not TYPE_CHECKING and bytes})  #147 (line in Coconut source)
    async def given_up_on(port: str, running: T.Any) -> IO[bytes]:  #147 (line in Coconut source)
        @do  #148 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"Socket": lambda: not TYPE_CHECKING and Socket, "IO": lambda: not TYPE_CHECKING and IO, "bytes": lambda: not TYPE_CHECKING and bytes})  #149 (line in Coconut source)
        async def talking(s: Socket) -> IO[bytes]:  #149 (line in Coconut source)
            await ask(port, b"to be sure that it's accepting")  #150 (line in Coconut source)
            await (await readIORef(stop))  #151 (line in Coconut source)
            return getContents(s)  #152 (line in Coconut source)


        rest = await runTCPClient(HOST, port, talking)  #154 (line in Coconut source)
        await wait(running)  #155 (line in Coconut source)
        return pure(rest)  #156 (line in Coconut source)


    limited = ServerSettings(  #158 (line in Coconut source)
        settingsInstallShutdownHandler=_coconut_partial(writeIORef, stop),  #159 (line in Coconut source)
        settingsGracefulShutdownTimeout=Just(0))  #160 (line in Coconut source)
    assert serving(limited, echo, given_up_on) == b""  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_stopping)  #117 (line in Coconut source)


def test_cancelling() -> None:  #165 (line in Coconut source)
    @do  #166 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"str": lambda: not TYPE_CHECKING and str, "T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO, "bytes": lambda: not TYPE_CHECKING and bytes})  #167 (line in Coconut source)
    async def cancelled(port: str, running: T.Any) -> IO[bytes]:  #167 (line in Coconut source)
        @do  #168 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"Socket": lambda: not TYPE_CHECKING and Socket, "IO": lambda: not TYPE_CHECKING and IO, "bytes": lambda: not TYPE_CHECKING and bytes})  #169 (line in Coconut source)
        async def talking(s: Socket) -> IO[bytes]:  #169 (line in Coconut source)
            await sendAll(s, b"a")  #170 (line in Coconut source)
            await recv(s, 1)  #171 (line in Coconut source)
            await cancel(running)  #172 (line in Coconut source)
            return getContents(s)  #173 (line in Coconut source)


        return runTCPClient(HOST, port, talking)  #175 (line in Coconut source)


    assert serving(ServerSettings(), echo, cancelled) == b""  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cancelling)  #165 (line in Coconut source)


def test_client_settings() -> None:  #180 (line in Coconut source)
    made: IORef[T.List[int]] = unIO(newIORef([]))  #181 (line in Coconut source)

    @do  #183 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO, "Socket": lambda: not TYPE_CHECKING and Socket})  #184 (line in Coconut source)
    async def opened(info: T.Any) -> IO[Socket]:  #184 (line in Coconut source)
        s = await openSocket(info)  #185 (line in Coconut source)
        await modifyIORef(made, lambda seen: [*seen, info.addrProtocol])  #186 (line in Coconut source)
        return pure(s)  #187 (line in Coconut source)


    settings = defaultSettings._replace(settingsOpenClientSocket=opened)  #189 (line in Coconut source)
    assert unIO(runTCPClientWithSettings(settings, HOST, "1", fdSocket)) >= 0  #190 (line in Coconut source)
    assert len(unIO(readIORef(made))) == 1  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_client_settings)  #180 (line in Coconut source)


def _free_port() -> str:  #194 (line in Coconut source)
    return ((str)(  #202 (line in Coconut source)
        unIO(  #195 (line in Coconut source)
            bracket(  #196 (line in Coconut source)
                resolve(Datagram, Just(HOST), "0", []).__bind__(openServerSocket),  #197 (line in Coconut source)
                close,  #198 (line in Coconut source)
                socketPort))))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_free_port)  #194 (line in Coconut source)


def _asked_until_answered(message: bytes) -> _coconut.typing.Callable[[Socket, SockAddr], IO[bytes]]:  #206 (line in Coconut source)
    """Datagrams sent before the server's there are lost."""  #207 (line in Coconut source)

    @do  #209 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Socket": lambda: not TYPE_CHECKING and Socket, "SockAddr": lambda: not TYPE_CHECKING and SockAddr, "IO": lambda: not TYPE_CHECKING and IO, "bytes": lambda: not TYPE_CHECKING and bytes})  #210 (line in Coconut source)
    async def asked(s: Socket, server: SockAddr) -> IO[bytes]:  #210 (line in Coconut source)
        await sendTo(s, message, server)  #211 (line in Coconut source)
        answer = await timeout(100000, recvFrom(s, 1024))  #212 (line in Coconut source)
        if TYPE_CHECKING:  #213 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(pure(found)) for [found, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #213 (line in Coconut source)
        else:  #213 (line in Coconut source)
            @_coconut_tco  #213 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #213 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #213 (line in Coconut source)
                if TYPE_CHECKING:  #213 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut.unmatched  #213 (line in Coconut source)
                    found = _coconut.unmatched  #213 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #213 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #213 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #213 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((found, _))', _coconut_match_args, _coconut_match_kwargs)  #213 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #213 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #213 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((found, _))', _coconut_match_args, _coconut_match_kwargs)  #213 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_0[0]  #213 (line in Coconut source)
                if _coconut_match_kwargs:  #213 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((found, _))', _coconut_match_args, _coconut_match_kwargs)  #213 (line in Coconut source)
                found = _coconut_match_set_name_found  #213 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #213 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((found, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #213 (line in Coconut source)
                return _coconut_tail_call_of(pure)(found)  #213 (line in Coconut source)

        return maybe(asked(s, server), (((lambda _coconut_lambda_arg_0: ([(pure(found)) for [found, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), answer)  #213 (line in Coconut source)


    return asked  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_asked_until_answered)  #206 (line in Coconut source)


def test_udp() -> None:  #218 (line in Coconut source)
    @do  #219 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Socket": lambda: not TYPE_CHECKING and Socket, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #220 (line in Coconut source)
    async def server(s: Socket) -> IO[Unit]:  #220 (line in Coconut source)
        message, peer = await recvFrom(s, 1024)  #221 (line in Coconut source)
        await sendTo(s, message.upper(), peer)  #222 (line in Coconut source)
        return server(s)  #223 (line in Coconut source)


    port = _free_port()  #225 (line in Coconut source)
    client = runUDPClient(HOST, port, _asked_until_answered(b"hello"))  #226 (line in Coconut source)
    assert (  #227 (line in Coconut source)
        unIO(withAsync(runUDPServer(Just(HOST), port, server), lambda _: client)) == b"HELLO")  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_udp)  #218 (line in Coconut source)


def test_udp_fork() -> None:  #232 (line in Coconut source)
    port = _free_port()  #233 (line in Coconut source)
    server = lambda s, message: sendAll(s, message + b"!")  #234 (line in Coconut source)
    clients = mapConcurrently(  #235 (line in Coconut source)
        lambda message: runUDPClient(HOST, port, _asked_until_answered(message)), [b"a", b"b"])  #236 (line in Coconut source)
    assert unIO(withAsync(runUDPServerFork([HOST,], port, server), lambda _: clients)) == [  #238 (line in Coconut source)
        b"a!", b"b!"]  #239 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_udp_fork)  #232 (line in Coconut source)
