#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x896f61de

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../prelude-source/tests/test_network_transport.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Network.Transport, in memory and over TCP."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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

import pytest  #5 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (all of it is tested)  #7 (line in Coconut source)
from prelude import *  # NOQA (all of it is tested)  #7 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #7 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Network.Transport")  # NOQA (all of it is tested)  #8 (line in Coconut source)
from prelude.Network.Transport import *  # NOQA (all of it is tested)  #8 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #8 (line in Coconut source)
import prelude.Network.Transport.InMemory as InMemory  #9 (line in Coconut source)
import prelude.Network.Transport.TCP as TCP  #10 (line in Coconut source)
from prelude.Network.Transport.Util import spawn  #11 (line in Coconut source)
from prelude.System.Timeout import timeout  #12 (line in Coconut source)
from prelude.tests.helpers import raised  #13 (line in Coconut source)


@_coconut_tco  #16 (line in Coconut source)
def _right(x: T.Any) -> T.Any:  #16 (line in Coconut source)
    """What's in a Right, for a test."""  #17 (line in Coconut source)
    return _coconut_tail_call_of(either)(lambda exc: error(str(exc)), ident, x)  #18 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_right)  #16 (line in Coconut source)


@_coconut_tco  #21 (line in Coconut source)
def _tcp(**params: T.Any) -> IO[Transport]:  #21 (line in Coconut source)
    return _coconut_tail_call_of(TCP.createTransport(  #21 (line in Coconut source)
        TCP.defaultTCPAddr("127.0.0.1", "0"), TCP.defaultTCPParameters._replace(**params)  #22 (line in Coconut source)
        ).__fmap__)(_right)  #23 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tcp)  #21 (line in Coconut source)


transports = pytest.mark.parametrize(  #26 (line in Coconut source)
    "transport_io", [InMemory.createTransport, _tcp()], ids=["memory", "tcp"])  #27 (line in Coconut source)


def run(action: IO[T.Any]) -> T.Any:  #31 (line in Coconut source)
    """What an action does, unless that takes too long."""  #32 (line in Coconut source)
    done = unIO(timeout(20000000, action))  #33 (line in Coconut source)
    assert (isinstance)(done, Just), "waited for too long"  #34 (line in Coconut source)
    return done.x  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #31 (line in Coconut source)


def ends(transport: Transport, n: int) -> T.List[EndPoint]:  #38 (line in Coconut source)
    return [_right(run(transport.newEndPoint)) for _ in range(n)]  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ends)  #38 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def connected(here: EndPoint, there: EndPoint) -> Connection:  #43 (line in Coconut source)
    return _coconut_tail_call_of(_right)(  #43 (line in Coconut source)
        run(here.connect(there.address, ReliableOrdered(), defaultConnectHints)))  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connected)  #43 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def lost(event: T.Any) -> bool:  #48 (line in Coconut source)
    if TYPE_CHECKING:  #49 (line in Coconut source)
        return (isinstance)(event, ErrorEvent) and (isinstance)(event.error.error, EventConnectionLost)  #49 (line in Coconut source)
    else:  #49 (line in Coconut source)
        _coconut_tail_operand_0 = (isinstance)(event, ErrorEvent)  #49 (line in Coconut source)
        if not _coconut_tail_operand_0:  #49 (line in Coconut source)
            return _coconut_tail_operand_0  #49 (line in Coconut source)
        return _coconut_tail_call_of((isinstance))(event.error.error, EventConnectionLost)  #49 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(lost)  #48 (line in Coconut source)


@transports  #52 (line in Coconut source)
@_coconut_lazy_annotated  #53 (line in Coconut source)
def test_messages(transport_io) -> None:  #53 (line in Coconut source)
    transport = run(transport_io)  #54 (line in Coconut source)
    here, there = ends(transport, 2)  #55 (line in Coconut source)
    first, second = connected(here, there), connected(here, there)  #56 (line in Coconut source)
    run(first.send([b"a", b"bc"]))  #57 (line in Coconut source)
    run(second.send([]))  #58 (line in Coconut source)
    run(first.close)  #59 (line in Coconut source)
    assert run(first.send([b"d",])) == Left(TransportError(SendClosed()))  #60 (line in Coconut source)
    run(second.send([b"x" * 100000,]))  #61 (line in Coconut source)
    run(here.closeEndPoint)  #62 (line in Coconut source)
    events = [run(there.receive) for _ in range(7)]  #63 (line in Coconut source)
    one, two = events[0].connection, events[1].connection  #64 (line in Coconut source)
    assert one != two, TYPE_CHECKING or _coconut_assert_msg('one != two', 'one', one, 'two', two)  #65 (line in Coconut source)
    assert events[:2] == [  #66 (line in Coconut source)
        ConnectionOpened(n, ReliableOrdered(), here.address) for n in (one, two)]  #67 (line in Coconut source)
    assert b"".join(events[2].payload) == b"abc" and events[2].connection == one  #69 (line in Coconut source)
    assert b"".join(events[3].payload) == b"" and events[3].connection == two  #70 (line in Coconut source)
    assert events[4] == ConnectionClosed(one)  #71 (line in Coconut source)
    assert b"".join(events[5].payload) == b"x" * 100000  #72 (line in Coconut source)
    assert events[6] == ConnectionClosed(two)  #73 (line in Coconut source)
    assert run(here.receive) == EndPointClosed()  #74 (line in Coconut source)
    run(transport.closeTransport)  #75 (line in Coconut source)
    assert run(there.receive) == EndPointClosed()  #76 (line in Coconut source)



@transports  #79 (line in Coconut source)
@_coconut_lazy_annotated  #80 (line in Coconut source)
def test_both_ways_at_once(transport_io) -> None:  #80 (line in Coconut source)
    transport = run(transport_io)  #81 (line in Coconut source)
    here, there = ends(transport, 2)  #82 (line in Coconut source)

    @_coconut_tco  #84 (line in Coconut source)
    def talk(end: EndPoint, other: EndPoint) -> IO[T.List[bytes]]:  #84 (line in Coconut source)
        return _coconut_tail_call_of(IO(lambda: connected(end, other)).__bind__(  #85 (line in Coconut source)
            lambda conn: mapM_(lambda i: conn.send([str(i).encode(),]), range(50))  #86 (line in Coconut source)
            ).__bind__)(lambda _: IO(lambda: heard(end, 50)))  #87 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(talk, None, lambda: {"EndPoint": lambda: EndPoint, "IO": lambda: IO, "T": lambda: T, "bytes": lambda: bytes})  #84 (line in Coconut source)


    def heard(end: EndPoint, n: int) -> T.List[bytes]:  #89 (line in Coconut source)
        event = run(end.receive)  #90 (line in Coconut source)
        got = [b"".join(event.payload),] if (isinstance)(event, Received) else []  #91 (line in Coconut source)
        return got + heard(end, n - len(got)) if n > len(got) else got  #92 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(heard, None, lambda: {"EndPoint": lambda: EndPoint, "int": lambda: int, "T": lambda: T, "bytes": lambda: bytes})  #89 (line in Coconut source)


    from prelude.Control.Concurrent.Async import concurrently  #94 (line in Coconut source)
    expected = [str(i).encode() for i in range(50)]  #95 (line in Coconut source)
    assert run(concurrently(talk(here, there), talk(there, here))) == (  #96 (line in Coconut source)
        expected,  #97 (line in Coconut source)
        expected)  #98 (line in Coconut source)
    run(transport.closeTransport)  #100 (line in Coconut source)



@transports  #103 (line in Coconut source)
@_coconut_lazy_annotated  #104 (line in Coconut source)
def test_what_cannot_be_reached(transport_io) -> None:  #104 (line in Coconut source)
    transport = run(transport_io)  #105 (line in Coconut source)
    here, there = ends(transport, 2)  #106 (line in Coconut source)
    conn = connected(here, there)  #107 (line in Coconut source)
    run(there.closeEndPoint)  #108 (line in Coconut source)
    # (over TCP, it can take a moment until it's known)
    assert any(((isinstance)(run(conn.send([b"x",])), Left) for _ in range(100000)))  #110 (line in Coconut source)
    gone = run(here.connect(there.address, ReliableOrdered(), defaultConnectHints))  #111 (line in Coconut source)
    assert gone in [  #112 (line in Coconut source)
        Left(TransportError(e)) for e in (ConnectNotFound(), ConnectFailed())]  #113 (line in Coconut source)
    assert (  #115 (line in Coconut source)
        (isinstance)(  #117 (line in Coconut source)
        run(here.connect(EndPointAddress(b"?"), ReliableOrdered(), defaultConnectHints)),  #116 (line in Coconut source)
        Left))  #117 (line in Coconut source)
    run(transport.closeTransport)  #119 (line in Coconut source)
    assert run(transport.newEndPoint) == Left(TransportError(NewEndPointFailed()))  #120 (line in Coconut source)
    assert (  #121 (line in Coconut source)
        (isinstance)(  #123 (line in Coconut source)
        run(here.connect(here.address, ReliableOrdered(), defaultConnectHints)),  #122 (line in Coconut source)
        Left))  #123 (line in Coconut source)



@transports  #127 (line in Coconut source)
@_coconut_lazy_annotated  #128 (line in Coconut source)
def test_an_end_point_connects_to_itself(transport_io) -> None:  #128 (line in Coconut source)
    transport = run(transport_io)  #129 (line in Coconut source)
    here, = ends(transport, 1)  #130 (line in Coconut source)
    run(connected(here, here).send([b"me",]))  #131 (line in Coconut source)
    assert run(here.receive).address == here.address  #132 (line in Coconut source)
    assert b"".join(run(here.receive).payload) == b"me"  #133 (line in Coconut source)
    run(transport.closeTransport)  #134 (line in Coconut source)



@transports  #137 (line in Coconut source)
@_coconut_lazy_annotated  #138 (line in Coconut source)
def test_spawn(transport_io) -> None:  #138 (line in Coconut source)
    transport = run(transport_io)  #139 (line in Coconut source)
    here, = ends(transport, 1)  #140 (line in Coconut source)

    @do  #142 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #143 (line in Coconut source)
    async def echo(end: T.Any) -> IO[Unit]:  #143 (line in Coconut source)
        opened = await end.receive  #144 (line in Coconut source)
        got = await end.receive  #145 (line in Coconut source)
        back = _right(  #146 (line in Coconut source)
            await end.connect(opened.address, ReliableOrdered(), defaultConnectHints))  #147 (line in Coconut source)
        await back.send(got.payload)  #149 (line in Coconut source)
        return back.close  #150 (line in Coconut source)


    there = run(spawn(transport, echo))  #152 (line in Coconut source)
    conn = _right(run(here.connect(there, ReliableOrdered(), defaultConnectHints)))  #153 (line in Coconut source)
    run(conn.send([b"hi",]))  #154 (line in Coconut source)
    opened, got, closed = [run(here.receive) for _ in range(3)]  #155 (line in Coconut source)
    assert opened.address == there and b"".join(got.payload) == b"hi"  #156 (line in Coconut source)
    assert closed == ConnectionClosed(opened.connection)  #157 (line in Coconut source)
    run(transport.closeTransport)  #158 (line in Coconut source)



def test_losing_connections() -> None:  #161 (line in Coconut source)
    transport, internals = run(InMemory.createTransportExposeInternals)  #162 (line in Coconut source)
    here, there = ends(transport, 2)  #163 (line in Coconut source)
    conn = connected(here, there)  #164 (line in Coconut source)
    run(InMemory.breakConnection(internals, here.address, there.address, "a mouse"))  #165 (line in Coconut source)
    assert lost(run(here.receive))  #166 (line in Coconut source)
    assert (isinstance)(run(there.receive), ConnectionOpened) and lost(run(there.receive))  #167 (line in Coconut source)
    assert run(conn.send([b"x",])) == Left(TransportError(SendFailed()))  #168 (line in Coconut source)
    run(connected(here, there).send([b"again",]))  #169 (line in Coconut source)
    assert (isinstance)(run(there.receive), ConnectionOpened)  #170 (line in Coconut source)
    assert run(there.receive).payload == [b"again",]  #171 (line in Coconut source)
    assert raised(lambda: run(run(InMemory.createTransport).closeTransport)) is None  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_losing_connections)  #161 (line in Coconut source)


def test_tcp_loses_connections_when_the_other_side_goes() -> None:  #175 (line in Coconut source)
    transport, other = run(_tcp()), run(_tcp())  #176 (line in Coconut source)
    here, = ends(transport, 1)  #177 (line in Coconut source)
    there, = ends(other, 1)  #178 (line in Coconut source)
    conn = connected(here, there)  #179 (line in Coconut source)
    run(other.closeTransport)  #180 (line in Coconut source)
    event = run(here.receive)  #181 (line in Coconut source)
    assert lost(event) and event.error.error.address == there.address  #182 (line in Coconut source)
    assert run(conn.send([b"x",])) == Left(TransportError(SendFailed()))  #183 (line in Coconut source)
    run(transport.closeTransport)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tcp_loses_connections_when_the_other_side_goes)  #175 (line in Coconut source)


def test_tcp_limits() -> None:  #187 (line in Coconut source)
    transport = run(_tcp(tcpMaxReceiveLength=1000, tcpCheckPeerHost=True))  #188 (line in Coconut source)
    here, there = ends(transport, 2)  #189 (line in Coconut source)
    conn = connected(here, there)  #190 (line in Coconut source)
    run(conn.send([b"x" * 1000,]))  #191 (line in Coconut source)
    run(conn.send([b"x" * 1001,]))  #192 (line in Coconut source)
    events = [run(there.receive) for _ in range(3)]  #193 (line in Coconut source)
    assert (isinstance)(events[1], Received) and lost(events[2])  #194 (line in Coconut source)
    assert lost(run(here.receive))  #195 (line in Coconut source)
    run(transport.closeTransport)  #196 (line in Coconut source)
    liar = _right(run(TCP.createTransport(  #197 (line in Coconut source)
        TCP.TCPAddr("127.0.0.1", "0", lambda port: ("127.0.0.2", port)),  #198 (line in Coconut source)
        TCP.defaultTCPParameters)))  #199 (line in Coconut source)
    checking = run(_tcp(tcpCheckPeerHost=True))  #201 (line in Coconut source)
    assert run(ends(liar, 1)[0].connect(  #202 (line in Coconut source)
        ends(checking, 1)[0].address, ReliableOrdered(), defaultConnectHints  #203 (line in Coconut source)
        )) == Left(TransportError(ConnectFailed()))  #204 (line in Coconut source)
    consume(map(run, [liar.closeTransport, checking.closeTransport]))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tcp_limits)  #187 (line in Coconut source)


def test_tcp_strangers_are_ignored() -> None:  #208 (line in Coconut source)
    import socket  #209 (line in Coconut source)
    errors: T.List[T.Any] = []  #210 (line in Coconut source)
    transport = run(_tcp(  #211 (line in Coconut source)
        tcpServerExceptionHandler=lambda exc: IO(lambda: errors.append(exc)),  #212 (line in Coconut source)
        transportConnectTimeout=Just(300000)))  #213 (line in Coconut source)
    here, there = ends(transport, 2)  #215 (line in Coconut source)
    _, port, _ = here.address.endPointAddressToByteString.decode().split(":")  #216 (line in Coconut source)

    def says(data_: bytes) -> bytes:  #218 (line in Coconut source)
        with socket.create_connection(("127.0.0.1", int(port)), timeout=20) as sock:  #219 (line in Coconut source)
            sock.sendall(data_)  #220 (line in Coconut source)
            return b"" if raised(lambda: sock.recv(10)) else b"?"  #221 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(says, None, lambda: {"bytes": lambda: bytes})  #218 (line in Coconut source)


    says(b"GET / HTTP/1.1\r\n\r\n")  #223 (line in Coconut source)
    says(b"nt-tcp 1" + b"\xff" * 8)  #224 (line in Coconut source)
    says(b"")  #225 (line in Coconut source)
    run(connected(here, there).send([b"still here",]))  #226 (line in Coconut source)
    assert (isinstance)(run(there.receive), ConnectionOpened)  #227 (line in Coconut source)
    assert run(there.receive).payload == [b"still here",] and not errors  #228 (line in Coconut source)
    run(transport.closeTransport)  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tcp_strangers_are_ignored)  #208 (line in Coconut source)


def test_addresses() -> None:  #232 (line in Coconut source)
    address = TCP.encodeEndPointAddress("::1", "80", 7)  #233 (line in Coconut source)
    assert show(address) == "::1:80:7"  #234 (line in Coconut source)
    assert TCP.decodeEndPointAddress(address) == Just(("::1", "80", 7))  #235 (line in Coconut source)
    assert TCP.decodeEndPointAddress(EndPointAddress(b"x:y")) == nothing  #236 (line in Coconut source)
    assert (isinstance)(run(TCP.createTransport(  #237 (line in Coconut source)
        TCP.defaultTCPAddr("no such host.invalid", "1"), TCP.defaultTCPParameters)),  #238 (line in Coconut source)
        Left)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_addresses)  #232 (line in Coconut source)


def test_errors() -> None:  #242 (line in Coconut source)
    assert TransportError(SendFailed(), "a") == TransportError(SendFailed(), "b")  #243 (line in Coconut source)
    assert str(TransportError(SendClosed(), "x")) == "SendClosed(): x"  #244 (line in Coconut source)
    end, = ends(run(InMemory.createTransport), 1)  #245 (line in Coconut source)
    assert run(end.newMulticastGroup) == Left(  #246 (line in Coconut source)
        TransportError(NewMulticastGroupUnsupported()))  #247 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors)  #242 (line in Coconut source)
