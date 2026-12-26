#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xed59ec49

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_websockets.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Network.WebSockets, and for WebSockets in Network.Wai."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



import socket  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (every name)  #6 (line in Coconut source)
from prelude import *  # NOQA (every name)  #6 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (every name)  #6 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #10 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #11 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #12 (line in Coconut source)
from prelude.Control.Exception import finally_  #13 (line in Coconut source)
from prelude.Control.Exception import handle  #13 (line in Coconut source)
from prelude.Control.Exception import try_  #13 (line in Coconut source)
from prelude.Control.Monad import forever  #14 (line in Coconut source)
from prelude.Control.Monad import replicateM  #14 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #15 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status200  #16 (line in Coconut source)
from prelude.Network.Wai import responseLBS  #17 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import testWithApplication as withApplication  #18 (line in Coconut source)
from prelude.Network.Wai.Handler.WebSockets import websocketsOr  #19 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Network.WebSockets")  # NOQA (every name)  #20 (line in Coconut source)
from prelude.Network.WebSockets import *  # NOQA (every name)  #20 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (every name)  #20 (line in Coconut source)
from prelude.Network.WebSockets.Extensions.Description import ExtensionDescription  #21 (line in Coconut source)
from prelude.Network.WebSockets.Extensions.Description import parseExtensionDescriptions  #21 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13 import encodeMessage  #25 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Demultiplex import ContinuationFrame  #26 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Demultiplex import DemultiplexContinue  #26 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Demultiplex import DemultiplexError  #26 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Demultiplex import DemultiplexSuccess  #26 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Demultiplex import Frame  #26 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Demultiplex import PingFrame  #26 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Demultiplex import TextFrame  #26 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Demultiplex import demultiplex  #26 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Demultiplex import emptyDemultiplexState  #26 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Mask import maskPayload  #36 (line in Coconut source)
from prelude.Network.WebSockets.Stream import makeSocketStream  #37 (line in Coconut source)
from prelude.tests.helpers import raised  #38 (line in Coconut source)


def test_masking() -> None:  #41 (line in Coconut source)
    assert (  #42 (line in Coconut source)
        maskPayload(Just(b"\x01\x02\x03\x04"), b"\0\0\0\0\0\1")  #43 (line in Coconut source)
        == b"\x01\x02\x03\x04\x01\x03")  #44 (line in Coconut source)
    assert [maskPayload(Just(b"abcd"), maskPayload(Just(b"abcd"), b"x" * n)) for n in range(9)] == [  #46 (line in Coconut source)
        b"x" * n for n in range(9)]  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_masking)  #41 (line in Coconut source)


def test_encoding() -> None:  #51 (line in Coconut source)
    # (examples from the RFC)
    assert encodeMessage(ServerConnection(), Data(Text(b"Hello"))) == b"\x81\x05Hello"  #53 (line in Coconut source)
    assert (  #54 (line in Coconut source)
        encodeMessage(ServerConnection(), Data(Binary(bytes(256))))[:4]  #55 (line in Coconut source)
        == b"\x82\x7e\x01\x00")  #56 (line in Coconut source)
    assert (  #58 (line in Coconut source)
        encodeMessage(ServerConnection(), Data(Binary(bytes(65536))))[:10]  #59 (line in Coconut source)
        == b"\x82\x7f\0\0\0\0\0\x01\0\0")  #60 (line in Coconut source)
    assert (  #62 (line in Coconut source)
        encodeMessage(ServerConnection(), Control(Close(1000, b"ok")))  #63 (line in Coconut source)
        == b"\x88\x04\x03\xe8ok")  #64 (line in Coconut source)
    masked = encodeMessage(ClientConnection(), Data(Text(b"Hello")))  #66 (line in Coconut source)
    assert (  #67 (line in Coconut source)
        masked[:2] == b"\x81\x85"  #68 (line in Coconut source)
        and maskPayload(Just(masked[2:6]), masked[6:]) == b"Hello")  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_encoding)  #51 (line in Coconut source)


def test_demultiplex() -> None:  #73 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    def frame(fin: bool, tp: T.Any, payload: bytes) -> Frame:  #74 (line in Coconut source)
        return _coconut_tail_call_of(Frame)(  #74 (line in Coconut source)
            fin, False, False, False, tp, payload)  #75 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(frame, None, lambda: {"bool": lambda: bool, "T": lambda: T, "bytes": lambda: bytes, "Frame": lambda: Frame})  #74 (line in Coconut source)


    first, state1 = demultiplex(  #78 (line in Coconut source)
        NoSizeLimit(), emptyDemultiplexState, frame(False, TextFrame(), b"Hel"))  #79 (line in Coconut source)
    ping, state2 = demultiplex(NoSizeLimit(), state1, frame(True, PingFrame(), b"p"))  #81 (line in Coconut source)
    last, state3 = demultiplex(  #82 (line in Coconut source)
        NoSizeLimit(), state2, frame(True, ContinuationFrame(), b"lo"))  #83 (line in Coconut source)
    assert (first, ping, last, state3) == (  #85 (line in Coconut source)
        DemultiplexContinue(),  #86 (line in Coconut source)
        DemultiplexSuccess(Control(Ping(b"p"))),  #87 (line in Coconut source)
        DemultiplexSuccess(Data(Text(b"Hello"))),  #88 (line in Coconut source)
        emptyDemultiplexState)  #89 (line in Coconut source)
    large, _ = demultiplex(AtMost(4), state1, frame(True, ContinuationFrame(), b"lo"))  #91 (line in Coconut source)
    wrong, _ = demultiplex(  #92 (line in Coconut source)
        NoSizeLimit(), emptyDemultiplexState, frame(True, ContinuationFrame(), b""))  #93 (line in Coconut source)
    assert [type(result.error) for result in (large, wrong) if (isinstance)(result, DemultiplexError)] == [  #95 (line in Coconut source)
        ParseException, CloseRequest]  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_demultiplex)  #73 (line in Coconut source)


def test_extension_descriptions() -> None:  #100 (line in Coconut source)
    assert parseExtensionDescriptions(b"permessage-deflate; client_max_window_bits, x; a=1") == Right([  #101 (line in Coconut source)
        ExtensionDescription(  #102 (line in Coconut source)
            b"permessage-deflate", [(b"client_max_window_bits", nothing),]),  #103 (line in Coconut source)
        ExtensionDescription(b"x", [(b"a", Just(b"1")),])])  #105 (line in Coconut source)
    assert ((_coconut_op_U3c_U3e)(NoSizeLimit(), AtMost(3)), (_coconut_op_U3c_U3e)(AtMost(2), AtMost(3))) == (AtMost(3), AtMost(2))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_extension_descriptions)  #100 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #110 (line in Coconut source)

def connected(  #110 (line in Coconut source)
    options: ConnectionOptions,  #111 (line in Coconut source)
    server: _coconut.typing.Callable[[PendingConnection], IO[T.Any]],  #112 (line in Coconut source)
    client: _coconut.typing.Callable[[T.Any], IO[_coconut_typevar_A_0]]) -> _coconut_typevar_A_0:  #113 (line in Coconut source)
    """Runs both sides, over a pair of sockets; the client gets a stream."""  #115 (line in Coconut source)
    left, right = socket.socketpair()  #116 (line in Coconut source)
    serving = (  #117 (line in Coconut source)
        (finally_)((bind)(makePendingConnection(left, options), server), IO(left.close)))  #118 (line in Coconut source)
    try:  #120 (line in Coconut source)
        return unIO(  #121 (line in Coconut source)
            withAsync(  #122 (line in Coconut source)
                try_(serving, ConnectionException), lambda _: client(makeSocketStream(right))))  #123 (line in Coconut source)
    finally:  #126 (line in Coconut source)
        right.close()  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connected)  #110 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #130 (line in Coconut source)

@_coconut_tco  #135 (line in Coconut source)
def run(  #130 (line in Coconut source)
    server: _coconut.typing.Callable[[PendingConnection], IO[T.Any]],  #131 (line in Coconut source)
    client: _coconut.typing.Callable[[Connection], IO[_coconut_typevar_A_1]],  #132 (line in Coconut source)
    options: ConnectionOptions=defaultConnectionOptions) -> _coconut_typevar_A_1:  #133 (line in Coconut source)
    return _coconut_tail_call_of(connected)(  #135 (line in Coconut source)
        options,  #136 (line in Coconut source)
        server,  #137 (line in Coconut source)
        lambda stream: runClientWithStream(  #138 (line in Coconut source)
            stream, "example.com", "/chat?x=1", options, [], client))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #130 (line in Coconut source)


@do  #144 (line in Coconut source)
async def echo(pending: PendingConnection) -> IO[T.Any]:  #145 (line in Coconut source)
    connection = await acceptRequest(pending)  #146 (line in Coconut source)
    return forever((bind)(receiveDataMessage(connection), _coconut_partial(sendDataMessage, connection)))  #147 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(echo)  #144 (line in Coconut source)


def test_echo() -> None:  #150 (line in Coconut source)
    @do  #151 (line in Coconut source)
    async def client(connection: Connection) -> IO[T.Any]:  #152 (line in Coconut source)
        await sendTextData(connection, "héllo")  #153 (line in Coconut source)
        text = await receiveData(str, connection)  #154 (line in Coconut source)
        await sendBinaryDatas(connection, [b"1", b"2" * 100000])  #155 (line in Coconut source)
        one = await receiveData(bytes, connection)  #156 (line in Coconut source)
        two = await receiveData(bytes, connection)  #157 (line in Coconut source)
        await sendPing(connection, b"are you there?")  #158 (line in Coconut source)
        pong = await receive(connection)  #159 (line in Coconut source)
        await sendClose(connection, "bye")  #160 (line in Coconut source)
        return (bind)(try_(receiveData(str, connection)),  #161 (line in Coconut source)
            (lambda closed: pure((text, one, len(two), pong, closed))))  #162 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(client, None, lambda: {"Connection": lambda: Connection, "IO": lambda: IO, "T": lambda: T})  #151 (line in Coconut source)


    assert run(echo, client) == (  #165 (line in Coconut source)
        "héllo",  #166 (line in Coconut source)
        b"1",  #167 (line in Coconut source)
        100000,  #168 (line in Coconut source)
        Control(Pong(b"are you there?")),  #169 (line in Coconut source)
        Left(CloseRequest(1000, b"bye")))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_echo)  #150 (line in Coconut source)


def test_requests() -> None:  #174 (line in Coconut source)
    @do  #175 (line in Coconut source)
    async def server(pending: PendingConnection) -> IO[T.Any]:  #176 (line in Coconut source)
        head = pending.pendingRequest  #177 (line in Coconut source)
        connection = await acceptRequestWith(  #178 (line in Coconut source)
            pending,  #179 (line in Coconut source)
            AcceptRequest(  #180 (line in Coconut source)
                Just(getRequestSubprotocols(head)[-1]), [(mk(b"X-Mine"), b"1"),]))  #181 (line in Coconut source)
        return sendTextData(connection, head.requestPath)  #184 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(server, None, lambda: {"PendingConnection": lambda: PendingConnection, "IO": lambda: IO, "T": lambda: T})  #175 (line in Coconut source)


    asked = connected(defaultConnectionOptions, server, lambda stream: runClientWithStream(  #186 (line in Coconut source)
        stream,  #187 (line in Coconut source)
        "h",  #188 (line in Coconut source)
        "/a",  #189 (line in Coconut source)
        defaultConnectionOptions,  #190 (line in Coconut source)
        [(mk(b"Sec-WebSocket-Protocol"), b"one, two"),],  #191 (line in Coconut source)
        _coconut_partial(receiveData, str)))  #192 (line in Coconut source)
    assert asked == "/a", TYPE_CHECKING or _coconut_assert_msg('asked == "/a"', 'asked', asked)  #194 (line in Coconut source)
    refused = raised(lambda: run(_coconut_complex_partial(rejectRequest, {1: b"no"}, 2, ()), const(pure(()))))  #195 (line in Coconut source)
    assert (isinstance)(refused, RequestRejected) and refused.args[1].responseCode == 400  #196 (line in Coconut source)
    odd = raised(  #197 (line in Coconut source)
        lambda: run(  #198 (line in Coconut source)
            _coconut_complex_partial(rejectRequestWith, {1: RejectRequest(404, b"Not Found")}, 2, ()), const(pure(()))))  #199 (line in Coconut source)
    assert (isinstance)(odd, MalformedResponse)  #202 (line in Coconut source)
    gone = raised(lambda: run(const(pure(())), const(pure(()))))  #203 (line in Coconut source)
    assert (isinstance)(gone, (OtherHandshakeException, ConnectionClosed))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_requests)  #174 (line in Coconut source)


def test_compression() -> None:  #207 (line in Coconut source)
    compressing = ConnectionOptions(  #208 (line in Coconut source)
        connectionCompressionOptions=PermessageDeflateCompression(  #209 (line in Coconut source)
            defaultPermessageDeflate),  #210 (line in Coconut source)
        connectionMessageDataSizeLimit=AtMost(10000))  #212 (line in Coconut source)
    import zlib  #214 (line in Coconut source)

    @_coconut_tco  #216 (line in Coconut source)
    def client(stream: T.Any) -> IO[T.Any]:  #216 (line in Coconut source)
        return _coconut_tail_call_of(runClientWithStream)(  #216 (line in Coconut source)
            stream,  #217 (line in Coconut source)
            "h",  #218 (line in Coconut source)
            "/",  #219 (line in Coconut source)
            defaultConnectionOptions,  #220 (line in Coconut source)
            [(mk(b"Sec-WebSocket-Extensions"), b"permessage-deflate"),],  #221 (line in Coconut source)
            talk)  #222 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(client, None, lambda: {"T": lambda: T, "IO": lambda: IO})  #216 (line in Coconut source)


    squeezer = zlib.compressobj(wbits=-15)  #225 (line in Coconut source)
    unsqueezer = zlib.decompressobj(-15)  #226 (line in Coconut source)

    @_coconut_tco  #228 (line in Coconut source)
    def squeezed(text: bytes) -> Message:  #228 (line in Coconut source)
        return _coconut_tail_call_of(Data)(  #229 (line in Coconut source)
            Text((  #230 (line in Coconut source)
                    squeezer.compress(text) + squeezer.flush(zlib.Z_SYNC_FLUSH)  #232 (line in Coconut source)
                ).removesuffix(b"\0\0\xff\xff")),  #233 (line in Coconut source)
            True)  #235 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(squeezed, None, lambda: {"bytes": lambda: bytes, "Message": lambda: Message})  #228 (line in Coconut source)


    @do  #238 (line in Coconut source)
    async def talk(connection: Connection) -> IO[T.Any]:  #239 (line in Coconut source)
        await send(connection, squeezed(b"hello " * 100))  #240 (line in Coconut source)
        await send(connection, squeezed(b"hello " * 100))  #241 (line in Coconut source)
        first = await receive(connection)  #242 (line in Coconut source)
        second = await receive(connection)  #243 (line in Coconut source)
        await send(connection, squeezed(b"x" * 1000000))  #244 (line in Coconut source)
        ended = await try_(receive(connection))  #245 (line in Coconut source)
        return pure((first, second, ended))  #246 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(talk, None, lambda: {"Connection": lambda: Connection, "IO": lambda: IO, "T": lambda: T})  #238 (line in Coconut source)


    first, second, ended = connected(compressing, echo, client)  #248 (line in Coconut source)
    texts = [  #249 (line in Coconut source)
        unsqueezer.decompress(m.message.payload + b"\0\0\xff\xff")  #250 (line in Coconut source)
        for m in (first, second)]  #251 (line in Coconut source)
    assert (  #253 (line in Coconut source)
        texts == [b"hello " * 100,] * 2  #254 (line in Coconut source)
        and first.rsv1  #255 (line in Coconut source)
        and len(second.message.payload) < len(first.message.payload) < 30)  #256 (line in Coconut source)
    assert (isinstance)(ended, Left)  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_compression)  #207 (line in Coconut source)


def test_options() -> None:  #261 (line in Coconut source)
    strict = ConnectionOptions(connectionStrictUnicode=True)  #262 (line in Coconut source)
    outcome = (unIO)(newEmptyMVar)  #263 (line in Coconut source)

    @do  #265 (line in Coconut source)
    async def server(pending: PendingConnection) -> IO[T.Any]:  #266 (line in Coconut source)
        connection = await acceptRequest(pending)  #267 (line in Coconut source)
        return (bind)(try_(receive(connection)), _coconut_partial(putMVar, outcome))  #268 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(server, None, lambda: {"PendingConnection": lambda: PendingConnection, "IO": lambda: IO, "T": lambda: T})  #265 (line in Coconut source)


    def outcome_of(sent: T.Any) -> _coconut.typing.Callable[[Connection], IO[T.Any]]:  #270 (line in Coconut source)
        return lambda connection: (seqM)(sendTextData(connection, sent), takeMVar(outcome))  #271 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(outcome_of, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "Connection": lambda: Connection, "IO": lambda: IO})  #270 (line in Coconut source)


    found = run(server, outcome_of(b"\xff"), strict)  #273 (line in Coconut source)
    assert (isinstance)(found, Left) and (isinstance)(found.x, UnicodeException)  #274 (line in Coconut source)
    small = ConnectionOptions(connectionFramePayloadSizeLimit=AtMost(10))  #275 (line in Coconut source)
    too_large = run(server, outcome_of("x" * 11), small)  #276 (line in Coconut source)
    assert (isinstance)(too_large, Left) and (isinstance)(too_large.x, ParseException)  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_options)  #261 (line in Coconut source)


def test_ping_pong() -> None:  #280 (line in Coconut source)
    @do  #281 (line in Coconut source)
    async def server(pending: PendingConnection) -> IO[T.Any]:  #282 (line in Coconut source)
        connection = await acceptRequest(pending)  #283 (line in Coconut source)
        # (the client doesn't receive, so it doesn't answer)
        return (  #285 (line in Coconut source)
            (bind)(  #291 (line in Coconut source)
            try_(  #286 (line in Coconut source)
                withPingPong(  #287 (line in Coconut source)
                    PingPongOptions(1, 1), connection, _coconut_base_compose(receiveDataMessage, (forever, 0, False)))),  #288 (line in Coconut source)
            _coconut_partial(putMVar, outcome)))  #291 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(server, None, lambda: {"PendingConnection": lambda: PendingConnection, "IO": lambda: IO, "T": lambda: T})  #281 (line in Coconut source)


    outcome = (unIO)(newEmptyMVar)  #294 (line in Coconut source)
    found = run(server, const(takeMVar(outcome)))  #295 (line in Coconut source)
    assert (isinstance)(found, Left) and (isinstance)(found.x, PongTimeout)  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ping_pong)  #280 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #300 (line in Coconut source)

@do  #299 (line in Coconut source)
async def with_server(app: ServerApp, client: _coconut.typing.Callable[[int], IO[_coconut_typevar_A_2]]) -> IO[_coconut_typevar_A_2]:  #300 (line in Coconut source)
    sock = await makeListenSocket("127.0.0.1", 0)  #301 (line in Coconut source)
    port = sock.getsockname()[1]  #302 (line in Coconut source)
    sock.close()  #303 (line in Coconut source)
    return withAsync(  #304 (line in Coconut source)
        runServer("127.0.0.1", port, app), lambda _: (seqM)(threadDelay(200000), client(port)))  #305 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_server)  #299 (line in Coconut source)


def test_server() -> None:  #309 (line in Coconut source)
    @do  #310 (line in Coconut source)
    async def talk(connection: Connection) -> IO[str]:  #311 (line in Coconut source)
        await sendTextData(connection, "over TCP")  #312 (line in Coconut source)
        return receiveData(str, connection)  #313 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(talk, None, lambda: {"Connection": lambda: Connection, "IO": lambda: IO, "str": lambda: str})  #310 (line in Coconut source)


    assert (  #315 (line in Coconut source)
        unIO(  #316 (line in Coconut source)
            with_server(  #317 (line in Coconut source)
                echo, lambda port: replicateM(3, runClient("127.0.0.1", port, "/", talk))))  #318 (line in Coconut source)
        == ["over TCP",] * 3)  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_server)  #309 (line in Coconut source)


def test_wai() -> None:  #325 (line in Coconut source)
    import http.client  #326 (line in Coconut source)

    @_coconut_tco  #328 (line in Coconut source)
    def leaving(err: ConnectionException) -> IO[T.Any]:  #328 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #328 (line in Coconut source)

    # (withApplication throws whatever the application does)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(leaving, None, lambda: {"ConnectionException": lambda: ConnectionException, "IO": lambda: IO, "T": lambda: T})  #328 (line in Coconut source)


    app = websocketsOr(  #331 (line in Coconut source)
        defaultConnectionOptions,  #332 (line in Coconut source)
        lambda pending: handle(leaving, echo(pending)),  #333 (line in Coconut source)
        lambda _, respond: respond(responseLBS(status200, [], b"a page")))  #334 (line in Coconut source)

    def get(port: int) -> bytes:  #337 (line in Coconut source)
        connection = http.client.HTTPConnection("127.0.0.1", port)  #338 (line in Coconut source)
        try:  #339 (line in Coconut source)
            connection.request("GET", "/")  #340 (line in Coconut source)
            return connection.getresponse().read()  #341 (line in Coconut source)
        finally:  #342 (line in Coconut source)
            connection.close()  #343 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(get, None, lambda: {"int": lambda: int, "bytes": lambda: bytes})  #337 (line in Coconut source)


    @do  #345 (line in Coconut source)
    async def client(port: int) -> IO[T.Any]:  #346 (line in Coconut source)
        text = await runClient("127.0.0.1", port, "/", lambda connection:  #347 (line in Coconut source)
            ((seqM)(sendTextData(connection, "over Warp"), receiveData(str, connection))))  #348 (line in Coconut source)
        return IO(lambda: (text, get(port)))  #350 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(client, None, lambda: {"int": lambda: int, "IO": lambda: IO, "T": lambda: T})  #345 (line in Coconut source)


    assert unIO(withApplication(pure(app), client)) == ("over Warp", b"a page")  #352 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_wai)  #325 (line in Coconut source)
