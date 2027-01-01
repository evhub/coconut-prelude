#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x18911cfa

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Network/DNS/IO.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.DNS.IO (the dns package): sending and receiving messages, for clients
and servers.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



import time as _time  #6 (line in Coconut source)

from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.ioerror import eofErrorType  #10 (line in Coconut source)
from prelude.base.ioerror import mkIOError  #10 (line in Coconut source)
from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import either  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Control.Exception import handle  #12 (line in Coconut source)
from prelude.Control.Exception import throwIO  #12 (line in Coconut source)
from prelude.Data.IP import IPv4  #13 (line in Coconut source)
from prelude.Data.IP import IPv6  #13 (line in Coconut source)
from prelude.Network.DNS.Decode import decodeAt  #14 (line in Coconut source)
from prelude.Network.DNS.Encode import encode  #15 (line in Coconut source)
from prelude.Network.DNS.Types import A  #16 (line in Coconut source)
from prelude.Network.DNS.Types import AAAA  #16 (line in Coconut source)
from prelude.Network.DNS.Types import DNSError  #16 (line in Coconut source)
from prelude.Network.DNS.Types import DNSMessage  #16 (line in Coconut source)
from prelude.Network.DNS.Types import Identifier  #16 (line in Coconut source)
from prelude.Network.DNS.Types import NetworkFailure  #16 (line in Coconut source)
from prelude.Network.DNS.Types import QueryControls  #16 (line in Coconut source)
from prelude.Network.DNS.Types import Question  #16 (line in Coconut source)
from prelude.Network.DNS.Types import RD_A  #16 (line in Coconut source)
from prelude.Network.DNS.Types import RD_AAAA  #16 (line in Coconut source)
from prelude.Network.DNS.Types import RData  #16 (line in Coconut source)
from prelude.Network.DNS.Types import ResourceRecord  #16 (line in Coconut source)
from prelude.Network.DNS.Types import TYPE  #16 (line in Coconut source)
from prelude.Network.DNS.Types import classIN  #16 (line in Coconut source)
from prelude.Network.DNS.Types import makeQuery  #16 (line in Coconut source)
from prelude.Network.DNS.Types import makeResponse  #16 (line in Coconut source)
from prelude.Network.DNS.Types import maxUdpSize  #16 (line in Coconut source)
from prelude.Network.Socket.ByteString import recv  #35 (line in Coconut source)
from prelude.Network.Socket.ByteString import recvFrom  #35 (line in Coconut source)
from prelude.Network.Socket.ByteString import send as _send  #36 (line in Coconut source)
from prelude.Network.Socket.ByteString import sendAll  #37 (line in Coconut source)
from prelude.Network.Socket.ByteString import sendAllTo  #37 (line in Coconut source)
from prelude.Network.Socket.Types import SockAddr  #38 (line in Coconut source)
from prelude.Network.Socket.Types import Socket  #38 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #41 (line in Coconut source)

@_coconut_tco  #42 (line in Coconut source)
def _over_the_network(io: IO[_coconut_typevar_R_0]) -> IO[_coconut_typevar_R_0]:  #41 (line in Coconut source)
    """io, whose IOErrors are NetworkFailures."""  #42 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    def _coconut_lambda_0(err: OSError):  #43 (line in Coconut source)
        return _coconut_tail_call_of(throwIO)(NetworkFailure(err))  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"OSError": lambda: OSError})  #43 (line in Coconut source)



    return _coconut_tail_call_of(handle)((_coconut_lambda_0), io)  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_over_the_network)  #41 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def _decoded(raw: bytes) -> IO[DNSMessage]:  #46 (line in Coconut source)
    """A message that has just arrived."""  #47 (line in Coconut source)
    return _coconut_tail_call_of(IO(lambda: decodeAt(int(_time.time()), raw)).__bind__)(_or_throw)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #46 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def _or_throw(result: Either[DNSError, DNSMessage]) -> IO[DNSMessage]:  #51 (line in Coconut source)
    return _coconut_tail_call_of(either)(throwIO, IO.__pure__, result)  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or_throw)  #51 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def receive(sock: Socket) -> IO[DNSMessage]:  #55 (line in Coconut source)
    """
    receive :: Socket -> IO DNSMessage
    -- over UDP. Throws a DNSError if it isn't a message, as the others here do
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of(_over_the_network(recv(sock, maxUdpSize)).__bind__)(_decoded)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(receive)  #55 (line in Coconut source)


@do  #63 (line in Coconut source)
@_coconut_lazy_annotated  #64 (line in Coconut source)
async def receiveFrom(sock: Socket) -> IO[(_coconut.typing.Tuple[DNSMessage, SockAddr])]:  #64 (line in Coconut source)
    """receiveFrom :: Socket -> IO (DNSMessage, SockAddr)"""  #65 (line in Coconut source)
    raw, client = await _over_the_network(recvFrom(sock, maxUdpSize))  #66 (line in Coconut source)
    return _decoded(raw).__fmap__(lambda msg: (msg, client))  #67 (line in Coconut source)



@do  #70 (line in Coconut source)
@_coconut_lazy_annotated  #71 (line in Coconut source)
async def receiveVC(sock: Socket) -> IO[DNSMessage]:  #71 (line in Coconut source)
    """
    receiveVC :: Socket -> IO DNSMessage
    -- over TCP (a "virtual circuit"), which has a message's length before it
    """  #75 (line in Coconut source)
    size = await _over_the_network(_receive_all(sock, 2, b""))  #76 (line in Coconut source)
    raw = await _over_the_network(_receive_all(sock, int.from_bytes(size, "big"), b""))  #77 (line in Coconut source)
    return _decoded(raw)  #78 (line in Coconut source)



@do  #81 (line in Coconut source)
@_coconut_lazy_annotated  #82 (line in Coconut source)
async def _receive_all(sock: Socket, size: int, before: bytes) -> IO[bytes]:  #82 (line in Coconut source)
    """That many bytes, some of which might be there already."""  #83 (line in Coconut source)
    if len(before) == size:  #84 (line in Coconut source)
        return IO.__pure__(before)  #85 (line in Coconut source)
    piece = await recv(sock, size - len(before))  #86 (line in Coconut source)
    return (  #87 (line in Coconut source)
        _receive_all(sock, size, before + piece)  #88 (line in Coconut source)
        if piece  #89 (line in Coconut source)
        else throwIO(  #90 (line in Coconut source)
            mkIOError(eofErrorType, "connection terminated", nothing, nothing)))  #91 (line in Coconut source)



@_coconut_tco  #96 (line in Coconut source)
def send(sock: Socket, raw: bytes) -> IO[Unit]:  #96 (line in Coconut source)
    """
    send :: Socket -> ByteString -> IO ()
    -- over UDP, to what the socket is connected to
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(_send(sock, raw).__fmap__)(lambda _: ())  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(send)  #96 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def sendTo(sock: Socket, raw: bytes, address: SockAddr) -> IO[Unit]:  #104 (line in Coconut source)
    """sendTo :: Socket -> ByteString -> SockAddr -> IO ()"""  #105 (line in Coconut source)
    return _coconut_tail_call_of(sendAllTo)(sock, raw, address)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendTo)  #104 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def sendVC(sock: Socket, raw: bytes) -> IO[Unit]:  #109 (line in Coconut source)
    """
    sendVC :: Socket -> ByteString -> IO ()
    -- over TCP
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(sendAll)(sock, encodeVC(raw))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendVC)  #109 (line in Coconut source)


def encodeVC(raw: bytes) -> bytes:  #117 (line in Coconut source)
    """
    encodeVC :: ByteString -> ByteString
    -- with its length before it
    """  #121 (line in Coconut source)
    return len(raw).to_bytes(2, "big") + raw  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeVC)  #117 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def encodeQuestion(number: Identifier, q: Question, ctls: QueryControls) -> bytes:  #125 (line in Coconut source)
    """
    encodeQuestion :: Identifier -> Question -> QueryControls -> ByteString
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(encode)(makeQuery(number, q, ctls))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeQuestion)  #125 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def _response(  #132 (line in Coconut source)
    number: Identifier,  #133 (line in Coconut source)
    q: Question,  #134 (line in Coconut source)
    tp: TYPE,  #135 (line in Coconut source)
    answers: _coconut.typing.Iterable[RData]  #136 (line in Coconut source)
    ) -> DNSMessage:  #137 (line in Coconut source)
    """A response with those answers, which can be kept for five minutes."""  #138 (line in Coconut source)
    return _coconut_tail_call_of(makeResponse)(  #139 (line in Coconut source)
        number, q, [ResourceRecord(q.qname, tp, classIN, 300, rd) for rd in answers])  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_response)  #132 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def responseA(number: Identifier, q: Question, ips: _coconut.typing.Iterable[IPv4]) -> DNSMessage:  #144 (line in Coconut source)
    """
    responseA :: Identifier -> Question -> [IPv4] -> DNSMessage
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(_response)(number, q, A, map(RD_A, ips))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseA)  #144 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def responseAAAA(number: Identifier, q: Question, ips: _coconut.typing.Iterable[IPv6]) -> DNSMessage:  #151 (line in Coconut source)
    """
    responseAAAA :: Identifier -> Question -> [IPv6] -> DNSMessage
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(_response)(number, q, AAAA, map(RD_AAAA, ips))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseAAAA)  #151 (line in Coconut source)


__all__ = [  #158 (line in Coconut source)
    "receive",  #159 (line in Coconut source)
    "receiveFrom",  #160 (line in Coconut source)
    "receiveVC",  #161 (line in Coconut source)
    "send",  #162 (line in Coconut source)
    "sendTo",  #163 (line in Coconut source)
    "sendVC",  #164 (line in Coconut source)
    "sendAll",  #165 (line in Coconut source)
    "encodeVC",  #166 (line in Coconut source)
    "encodeQuestion",  #167 (line in Coconut source)
    "responseA",  #168 (line in Coconut source)
    "responseAAAA"]  #169 (line in Coconut source)
