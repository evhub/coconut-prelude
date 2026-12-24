#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1d266321

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/tests/test_websockets.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Network.WebSockets, and for WebSockets in Network.Wai."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



import socket  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #4 (line in Coconut source)

from prelude import *  # NOQA (every name)  #6 (line in Coconut source)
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
from prelude.Network.WebSockets import *  # NOQA (every name)  #20 (line in Coconut source)
from prelude.Network.WebSockets.Extensions.Description import ExtensionDescription  #21 (line in Coconut source)
from prelude.Network.WebSockets.Extensions.Description import parseExtensionDescriptions  #21 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13 import encodeMessage  #22 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Demultiplex import ContinuationFrame  #23 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Demultiplex import DemultiplexContinue  #23 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Demultiplex import DemultiplexError  #23 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Demultiplex import DemultiplexSuccess  #23 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Demultiplex import Frame  #23 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Demultiplex import PingFrame  #23 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Demultiplex import TextFrame  #23 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Demultiplex import demultiplex  #23 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Demultiplex import emptyDemultiplexState  #23 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13.Mask import maskPayload  #27 (line in Coconut source)
from prelude.Network.WebSockets.Stream import makeSocketStream  #28 (line in Coconut source)
from prelude.tests.helpers import raised  #29 (line in Coconut source)


def test_masking() -> None:  #32 (line in Coconut source)
    assert maskPayload(Just(b"\x01\x02\x03\x04"), b"\0\0\0\0\0\1") == b"\x01\x02\x03\x04\x01\x03"  #33 (line in Coconut source)
    assert [maskPayload(Just(b"abcd"), maskPayload(Just(b"abcd"), b"x" * n)) for n in range(9)] == [  #34 (line in Coconut source)
        b"x" * n for n in range(9)]  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_masking)  #32 (line in Coconut source)


def test_encoding() -> None:  #39 (line in Coconut source)
# (examples from the RFC)
    assert encodeMessage(ServerConnection(), Data(Text(b"Hello"))) == b"\x81\x05Hello"  #41 (line in Coconut source)
    assert encodeMessage(ServerConnection(), Data(Binary(bytes(256))))[:4] == b"\x82\x7e\x01\x00"  #42 (line in Coconut source)
    assert encodeMessage(ServerConnection(), Data(Binary(bytes(65536))))[:10] == b"\x82\x7f\0\0\0\0\0\x01\0\0"  #43 (line in Coconut source)
    assert encodeMessage(ServerConnection(), Control(Close(1000, b"ok"))) == b"\x88\x04\x03\xe8ok"  #44 (line in Coconut source)
    masked = encodeMessage(ClientConnection(), Data(Text(b"Hello")))  #45 (line in Coconut source)
    assert masked[:2] == b"\x81\x85" and maskPayload(Just(masked[2:6]), masked[6:]) == b"Hello"  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_encoding)  #39 (line in Coconut source)


def test_demultiplex() -> None:  #49 (line in Coconut source)
    @_coconut_tco  #50 (line in Coconut source)
    def frame(fin: bool, tp: T.Any, payload: bytes) -> Frame:  #50 (line in Coconut source)
        return _coconut_tail_call_of(Frame)(fin, False, False, False, tp, payload)  #50 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(frame, None, lambda: {"bool": lambda: bool, "T": lambda: T, "bytes": lambda: bytes, "Frame": lambda: Frame})  #50 (line in Coconut source)


    first, state1 = demultiplex(NoSizeLimit(), emptyDemultiplexState, frame(False, TextFrame(), b"Hel"))  #51 (line in Coconut source)
    ping, state2 = demultiplex(NoSizeLimit(), state1, frame(True, PingFrame(), b"p"))  #52 (line in Coconut source)
    last, state3 = demultiplex(NoSizeLimit(), state2, frame(True, ContinuationFrame(), b"lo"))  #53 (line in Coconut source)
    assert (first, ping, last, state3) == (  #54 (line in Coconut source)
        DemultiplexContinue(),  #55 (line in Coconut source)
        DemultiplexSuccess(Control(Ping(b"p"))),  #56 (line in Coconut source)
        DemultiplexSuccess(Data(Text(b"Hello"))),  #57 (line in Coconut source)
        emptyDemultiplexState)  #58 (line in Coconut source)
    large, _ = demultiplex(AtMost(4), state1, frame(True, ContinuationFrame(), b"lo"))  #60 (line in Coconut source)
    wrong, _ = demultiplex(NoSizeLimit(), emptyDemultiplexState, frame(True, ContinuationFrame(), b""))  #61 (line in Coconut source)
    assert [type(result.error) for result in (large, wrong) if (isinstance)(result, DemultiplexError)] == [  #62 (line in Coconut source)
        ParseException, CloseRequest]  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_demultiplex)  #49 (line in Coconut source)


def test_extension_descriptions() -> None:  #67 (line in Coconut source)
    assert parseExtensionDescriptions(b"permessage-deflate; client_max_window_bits, x; a=1") == Right([  #68 (line in Coconut source)
        ExtensionDescription(b"permessage-deflate", [(b"client_max_window_bits", nothing),]),  #69 (line in Coconut source)
        ExtensionDescription(b"x", [(b"a", Just(b"1")),])])  #70 (line in Coconut source)
    assert ((_coconut_op_U3c_U3e)(NoSizeLimit(), AtMost(3)), (_coconut_op_U3c_U3e)(AtMost(2), AtMost(3))) == (AtMost(3), AtMost(2))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_extension_descriptions)  #67 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #75 (line in Coconut source)

def connected(options: ConnectionOptions, server: _coconut.typing.Callable[[PendingConnection], IO[T.Any]], client: _coconut.typing.Callable[[T.Any], IO[_coconut_typevar_A_0]]) -> _coconut_typevar_A_0:  #75 (line in Coconut source)
    """Runs both sides, over a pair of sockets; the client gets a stream."""  #76 (line in Coconut source)
    left, right = socket.socketpair()  #77 (line in Coconut source)
    serving = (finally_)((bind)(makePendingConnection(left, options), server), IO(left.close))  #78 (line in Coconut source)
    try:  #79 (line in Coconut source)
        return unIO(withAsync(try_(serving, ConnectionException), lambda _: client(makeSocketStream(right))))  #80 (line in Coconut source)
    finally:  #81 (line in Coconut source)
        right.close()  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connected)  #75 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #85 (line in Coconut source)

@_coconut_tco  #85 (line in Coconut source)
def run(  #85 (line in Coconut source)
    server: _coconut.typing.Callable[[PendingConnection], IO[T.Any]],  #86 (line in Coconut source)
    client: _coconut.typing.Callable[[Connection], IO[_coconut_typevar_A_1]],  #87 (line in Coconut source)
    options: ConnectionOptions=defaultConnectionOptions  #88 (line in Coconut source)
    ) -> _coconut_typevar_A_1:  #89 (line in Coconut source)
    return _coconut_tail_call_of(connected)(options, server, lambda stream: runClientWithStream(stream, "example.com", "/chat?x=1", options, [], client))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #85 (line in Coconut source)


@do  #93 (line in Coconut source)
async def echo(pending: PendingConnection) -> IO[T.Any]:  #94 (line in Coconut source)
    connection = await acceptRequest(pending)  #95 (line in Coconut source)
    return forever((bind)(receiveDataMessage(connection), _coconut_partial(sendDataMessage, connection)))  #96 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(echo)  #93 (line in Coconut source)


def test_echo() -> None:  #99 (line in Coconut source)
    @do  #100 (line in Coconut source)
    async def client(connection: Connection) -> IO[T.Any]:  #101 (line in Coconut source)
        await sendTextData(connection, "héllo")  #102 (line in Coconut source)
        text = await receiveData(str, connection)  #103 (line in Coconut source)
        await sendBinaryDatas(connection, [b"1", b"2" * 100000])  #104 (line in Coconut source)
        one = await receiveData(bytes, connection)  #105 (line in Coconut source)
        two = await receiveData(bytes, connection)  #106 (line in Coconut source)
        await sendPing(connection, b"are you there?")  #107 (line in Coconut source)
        pong = await receive(connection)  #108 (line in Coconut source)
        await sendClose(connection, "bye")  #109 (line in Coconut source)
        return (bind)(try_(receiveData(str, connection)), (lambda closed: pure((text, one, len(two), pong, closed))))  #110 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(client, None, lambda: {"Connection": lambda: Connection, "IO": lambda: IO, "T": lambda: T})  #100 (line in Coconut source)


    assert run(echo, client) == (  #112 (line in Coconut source)
        "héllo", b"1", 100000, Control(Pong(b"are you there?")), Left(CloseRequest(1000, b"bye")))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_echo)  #99 (line in Coconut source)


def test_requests() -> None:  #117 (line in Coconut source)
    @do  #118 (line in Coconut source)
    async def server(pending: PendingConnection) -> IO[T.Any]:  #119 (line in Coconut source)
        head = pending.pendingRequest  #120 (line in Coconut source)
        connection = await acceptRequestWith(  #121 (line in Coconut source)
            pending, AcceptRequest(Just(getRequestSubprotocols(head)[-1]), [(mk(b"X-Mine"), b"1"),]))  #122 (line in Coconut source)
        return sendTextData(connection, head.requestPath)  #124 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(server, None, lambda: {"PendingConnection": lambda: PendingConnection, "IO": lambda: IO, "T": lambda: T})  #118 (line in Coconut source)


    asked = connected(defaultConnectionOptions, server, lambda stream: runClientWithStream(  #126 (line in Coconut source)
        stream, "h", "/a", defaultConnectionOptions, [(mk(b"Sec-WebSocket-Protocol"), b"one, two"),], _coconut_partial(receiveData, str)))  #127 (line in Coconut source)
    assert asked == "/a", _coconut_assert_msg('asked == "/a"', 'asked', asked)  #129 (line in Coconut source)
    refused = raised(lambda: run(_coconut_complex_partial(rejectRequest, {1: b"no"}, 2, ()), const(pure(()))))  #130 (line in Coconut source)
    assert (isinstance)(refused, RequestRejected) and refused.args[1].responseCode == 400  #131 (line in Coconut source)
    odd = raised(lambda: run(_coconut_complex_partial(rejectRequestWith, {1: RejectRequest(404, b"Not Found")}, 2, ()), const(pure(()))))  #132 (line in Coconut source)
    assert (isinstance)(odd, MalformedResponse)  #133 (line in Coconut source)
    gone = raised(lambda: run(const(pure(())), const(pure(()))))  #134 (line in Coconut source)
    assert (isinstance)(gone, (OtherHandshakeException, ConnectionClosed))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_requests)  #117 (line in Coconut source)


def test_compression() -> None:  #138 (line in Coconut source)
    compressing = ConnectionOptions(  #139 (line in Coconut source)
        connectionCompressionOptions=PermessageDeflateCompression(defaultPermessageDeflate),  #140 (line in Coconut source)
        connectionMessageDataSizeLimit=AtMost(10000))  #141 (line in Coconut source)
    import zlib  #143 (line in Coconut source)

    @_coconut_tco  #145 (line in Coconut source)
    def client(stream: T.Any) -> IO[T.Any]:  #145 (line in Coconut source)
        return _coconut_tail_call_of(runClientWithStream)(  #145 (line in Coconut source)
            stream, "h", "/", defaultConnectionOptions, [(mk(b"Sec-WebSocket-Extensions"), b"permessage-deflate"),], talk)  #146 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(client, None, lambda: {"T": lambda: T, "IO": lambda: IO})  #145 (line in Coconut source)


    squeezer = zlib.compressobj(wbits=-15)  #148 (line in Coconut source)
    unsqueezer = zlib.decompressobj(-15)  #149 (line in Coconut source)

    @_coconut_tco  #151 (line in Coconut source)
    def squeezed(text: bytes) -> Message:  #151 (line in Coconut source)
        return _coconut_tail_call_of(Data)(Text((squeezer.compress(text) + squeezer.flush(zlib.Z_SYNC_FLUSH)).removesuffix(b"\0\0\xff\xff")), True)  #152 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(squeezed, None, lambda: {"bytes": lambda: bytes, "Message": lambda: Message})  #151 (line in Coconut source)


    @do  #154 (line in Coconut source)
    async def talk(connection: Connection) -> IO[T.Any]:  #155 (line in Coconut source)
        await send(connection, squeezed(b"hello " * 100))  #156 (line in Coconut source)
        await send(connection, squeezed(b"hello " * 100))  #157 (line in Coconut source)
        first = await receive(connection)  #158 (line in Coconut source)
        second = await receive(connection)  #159 (line in Coconut source)
        await send(connection, squeezed(b"x" * 1000000))  #160 (line in Coconut source)
        ended = await try_(receive(connection))  #161 (line in Coconut source)
        return pure((first, second, ended))  #162 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(talk, None, lambda: {"Connection": lambda: Connection, "IO": lambda: IO, "T": lambda: T})  #154 (line in Coconut source)


    first, second, ended = connected(compressing, echo, client)  #164 (line in Coconut source)
    texts = [unsqueezer.decompress(m.message.payload + b"\0\0\xff\xff") for m in (first, second)]  #165 (line in Coconut source)
    assert (  #166 (line in Coconut source)
        texts == [b"hello " * 100,] * 2 and first.rsv1 and len(second.message.payload) < len(first.message.payload) < 30)  #167 (line in Coconut source)
    assert (isinstance)(ended, Left)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_compression)  #138 (line in Coconut source)


def test_options() -> None:  #172 (line in Coconut source)
    strict = ConnectionOptions(connectionStrictUnicode=True)  #173 (line in Coconut source)
    outcome = (unIO)(newEmptyMVar)  #174 (line in Coconut source)

    @do  #176 (line in Coconut source)
    async def server(pending: PendingConnection) -> IO[T.Any]:  #177 (line in Coconut source)
        connection = await acceptRequest(pending)  #178 (line in Coconut source)
        return (bind)(try_(receive(connection)), _coconut_partial(putMVar, outcome))  #179 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(server, None, lambda: {"PendingConnection": lambda: PendingConnection, "IO": lambda: IO, "T": lambda: T})  #176 (line in Coconut source)


    def outcome_of(sent: T.Any) -> _coconut.typing.Callable[[Connection], IO[T.Any]]:  #181 (line in Coconut source)
        return lambda connection: (seqM)(sendTextData(connection, sent), takeMVar(outcome))  #182 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(outcome_of, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "Connection": lambda: Connection, "IO": lambda: IO})  #181 (line in Coconut source)


    found = run(server, outcome_of(b"\xff"), strict)  #184 (line in Coconut source)
    assert (isinstance)(found, Left) and (isinstance)(found.x, UnicodeException)  #185 (line in Coconut source)
    small = ConnectionOptions(connectionFramePayloadSizeLimit=AtMost(10))  #186 (line in Coconut source)
    too_large = run(server, outcome_of("x" * 11), small)  #187 (line in Coconut source)
    assert (isinstance)(too_large, Left) and (isinstance)(too_large.x, ParseException)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_options)  #172 (line in Coconut source)


def test_ping_pong() -> None:  #191 (line in Coconut source)
    @do  #192 (line in Coconut source)
    async def server(pending: PendingConnection) -> IO[T.Any]:  #193 (line in Coconut source)
        connection = await acceptRequest(pending)  #194 (line in Coconut source)
# (the client doesn't receive, so it doesn't answer)
        return (  #196 (line in Coconut source)
            (bind)(  #198 (line in Coconut source)
            try_(withPingPong(PingPongOptions(1, 1), connection, _coconut_base_compose(receiveDataMessage, (forever, 0, False)))),  #197 (line in Coconut source)
            _coconut_partial(putMVar, outcome)))  #198 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(server, None, lambda: {"PendingConnection": lambda: PendingConnection, "IO": lambda: IO, "T": lambda: T})  #192 (line in Coconut source)


    outcome = (unIO)(newEmptyMVar)  #201 (line in Coconut source)
    found = run(server, const(takeMVar(outcome)))  #202 (line in Coconut source)
    assert (isinstance)(found, Left) and (isinstance)(found.x, PongTimeout)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ping_pong)  #191 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #206 (line in Coconut source)

@do  #206 (line in Coconut source)
async def with_server(app: ServerApp, client: _coconut.typing.Callable[[int], IO[_coconut_typevar_A_2]]) -> IO[_coconut_typevar_A_2]:  #207 (line in Coconut source)
    sock = await makeListenSocket("127.0.0.1", 0)  #208 (line in Coconut source)
    port = sock.getsockname()[1]  #209 (line in Coconut source)
    sock.close()  #210 (line in Coconut source)
    return withAsync(runServer("127.0.0.1", port, app), lambda _: (seqM)(threadDelay(200000), client(port)))  #211 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_server)  #206 (line in Coconut source)


def test_server() -> None:  #214 (line in Coconut source)
    @do  #215 (line in Coconut source)
    async def talk(connection: Connection) -> IO[str]:  #216 (line in Coconut source)
        await sendTextData(connection, "over TCP")  #217 (line in Coconut source)
        return receiveData(str, connection)  #218 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(talk, None, lambda: {"Connection": lambda: Connection, "IO": lambda: IO, "str": lambda: str})  #215 (line in Coconut source)


    assert unIO(with_server(echo, lambda port: replicateM(3, runClient("127.0.0.1", port, "/", talk)))) == ["over TCP",] * 3  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_server)  #214 (line in Coconut source)


def test_wai() -> None:  #223 (line in Coconut source)
    import http.client  #224 (line in Coconut source)

    @_coconut_tco  #226 (line in Coconut source)
    def leaving(err: ConnectionException) -> IO[T.Any]:  #226 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #226 (line in Coconut source)

# (withApplication throws whatever the application does)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(leaving, None, lambda: {"ConnectionException": lambda: ConnectionException, "IO": lambda: IO, "T": lambda: T})  #226 (line in Coconut source)


    app = websocketsOr(  #229 (line in Coconut source)
        defaultConnectionOptions,  #230 (line in Coconut source)
        lambda pending: handle(leaving, echo(pending)),  #231 (line in Coconut source)
        lambda _, respond: respond(responseLBS(status200, [], b"a page")))  #232 (line in Coconut source)

    def get(port: int) -> bytes:  #235 (line in Coconut source)
        connection = http.client.HTTPConnection("127.0.0.1", port)  #236 (line in Coconut source)
        try:  #237 (line in Coconut source)
            connection.request("GET", "/")  #238 (line in Coconut source)
            return connection.getresponse().read()  #239 (line in Coconut source)
        finally:  #240 (line in Coconut source)
            connection.close()  #241 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(get, None, lambda: {"int": lambda: int, "bytes": lambda: bytes})  #235 (line in Coconut source)


    @do  #243 (line in Coconut source)
    async def client(port: int) -> IO[T.Any]:  #244 (line in Coconut source)
        text = await runClient("127.0.0.1", port, "/", lambda connection:  #245 (line in Coconut source)
            ((seqM)(sendTextData(connection, "over Warp"), receiveData(str, connection))))  #246 (line in Coconut source)
        return IO(lambda: (text, get(port)))  #248 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(client, None, lambda: {"int": lambda: int, "IO": lambda: IO, "T": lambda: T})  #243 (line in Coconut source)


    assert unIO(withApplication(pure(app), client)) == ("over Warp", b"a page")  #250 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_wai)  #223 (line in Coconut source)
