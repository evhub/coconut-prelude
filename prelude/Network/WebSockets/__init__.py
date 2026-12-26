#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfcb957eb

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Network/WebSockets/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.WebSockets (the websockets package): servers and clients of WebSockets, which are
connections that both sides can send messages over at any time.

    @do
    async def echo(pending: PendingConnection) -> IO[T.Any]:
        connection = await acceptRequest(pending)
        return withPingThread(connection, 30, pure(()), forever(
            receiveData(str, connection) `bind` sendTextData$(connection)
        ))

    runServer("127.0.0.1", 9160, echo)
    runClient("127.0.0.1", 9160, "/", connection => (
        sendTextData(connection, "hello") `seqM` receiveData(str, connection)
    ))
    # an IO action that returns "hello"

What to receive is given first: str, bytes, or a type of your own (see
Network.WebSockets.Types). When the other side closes the connection, receiving throws a
CloseRequest, and if it's just gone, a ConnectionClosed; both are ConnectionExceptions.

To have WebSockets in a web application, see Network.Wai.Handler.WebSockets, and for
addresses that start with wss://, Wuss.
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



from prelude.Network.WebSockets.Client import ClientApp  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Network.WebSockets.Client import newClientConnection  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Network.WebSockets.Client import runClient  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Network.WebSockets.Client import runClientWith  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Network.WebSockets.Client import runClientWithSocket  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Network.WebSockets.Client import runClientWithStream  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Network.WebSockets.Connection import AcceptRequest  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.WebSockets.Connection import Connection  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.WebSockets.Connection import PendingConnection  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.WebSockets.Connection import RejectRequest  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.WebSockets.Connection import acceptRequest  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.WebSockets.Connection import acceptRequestWith  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.WebSockets.Connection import defaultAcceptRequest  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.WebSockets.Connection import defaultRejectRequest  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.WebSockets.Connection import forkPingThread  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.WebSockets.Connection import pingThread  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.WebSockets.Connection import receive  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.WebSockets.Connection import receiveData  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.WebSockets.Connection import receiveDataMessage  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.WebSockets.Connection import rejectRequest  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.WebSockets.Connection import rejectRequestWith  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.WebSockets.Connection import send  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.WebSockets.Connection import sendBinaryData  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.WebSockets.Connection import sendBinaryDatas  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.WebSockets.Connection import sendClose  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.WebSockets.Connection import sendCloseCode  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.WebSockets.Connection import sendDataMessage  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.WebSockets.Connection import sendDataMessages  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.WebSockets.Connection import sendPing  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.WebSockets.Connection import sendPong  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.WebSockets.Connection import sendTextData  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.WebSockets.Connection import sendTextDatas  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.WebSockets.Connection import withPingThread  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.WebSockets.Connection.Options import AtMost  # NOQA (re-exported)  #63 (line in Coconut source)
from prelude.Network.WebSockets.Connection.Options import CompressionOptions  # NOQA (re-exported)  #63 (line in Coconut source)
from prelude.Network.WebSockets.Connection.Options import ConnectionOptions  # NOQA (re-exported)  #63 (line in Coconut source)
from prelude.Network.WebSockets.Connection.Options import NoCompression  # NOQA (re-exported)  #63 (line in Coconut source)
from prelude.Network.WebSockets.Connection.Options import NoSizeLimit  # NOQA (re-exported)  #63 (line in Coconut source)
from prelude.Network.WebSockets.Connection.Options import PermessageDeflate  # NOQA (re-exported)  #63 (line in Coconut source)
from prelude.Network.WebSockets.Connection.Options import PermessageDeflateCompression  # NOQA (re-exported)  #63 (line in Coconut source)
from prelude.Network.WebSockets.Connection.Options import SizeLimit  # NOQA (re-exported)  #63 (line in Coconut source)
from prelude.Network.WebSockets.Connection.Options import atMostSizeLimit  # NOQA (re-exported)  #63 (line in Coconut source)
from prelude.Network.WebSockets.Connection.Options import defaultConnectionOptions  # NOQA (re-exported)  #63 (line in Coconut source)
from prelude.Network.WebSockets.Connection.Options import defaultPermessageDeflate  # NOQA (re-exported)  #63 (line in Coconut source)
from prelude.Network.WebSockets.Connection.PingPong import PingPongOptions  # NOQA (re-exported)  #76 (line in Coconut source)
from prelude.Network.WebSockets.Connection.PingPong import PongTimeout  # NOQA (re-exported)  #76 (line in Coconut source)
from prelude.Network.WebSockets.Connection.PingPong import defaultPingPongOptions  # NOQA (re-exported)  #76 (line in Coconut source)
from prelude.Network.WebSockets.Connection.PingPong import withPingPong  # NOQA (re-exported)  #76 (line in Coconut source)
from prelude.Network.WebSockets.Http import ConnectionTimeout  # NOQA (re-exported)  #82 (line in Coconut source)
from prelude.Network.WebSockets.Http import HandshakeException  # NOQA (re-exported)  #82 (line in Coconut source)
from prelude.Network.WebSockets.Http import Headers  # NOQA (re-exported)  #82 (line in Coconut source)
from prelude.Network.WebSockets.Http import MalformedRequest  # NOQA (re-exported)  #82 (line in Coconut source)
from prelude.Network.WebSockets.Http import MalformedResponse  # NOQA (re-exported)  #82 (line in Coconut source)
from prelude.Network.WebSockets.Http import NotSupported  # NOQA (re-exported)  #82 (line in Coconut source)
from prelude.Network.WebSockets.Http import OtherHandshakeException  # NOQA (re-exported)  #82 (line in Coconut source)
from prelude.Network.WebSockets.Http import Request  # NOQA (re-exported)  #82 (line in Coconut source)
from prelude.Network.WebSockets.Http import RequestHead  # NOQA (re-exported)  #82 (line in Coconut source)
from prelude.Network.WebSockets.Http import RequestRejected  # NOQA (re-exported)  #82 (line in Coconut source)
from prelude.Network.WebSockets.Http import Response  # NOQA (re-exported)  #82 (line in Coconut source)
from prelude.Network.WebSockets.Http import ResponseHead  # NOQA (re-exported)  #82 (line in Coconut source)
from prelude.Network.WebSockets.Http import getRequestSubprotocols  # NOQA (re-exported)  #82 (line in Coconut source)
from prelude.Network.WebSockets.Server import ServerApp  # NOQA (re-exported)  #97 (line in Coconut source)
from prelude.Network.WebSockets.Server import ServerOptions  # NOQA (re-exported)  #97 (line in Coconut source)
from prelude.Network.WebSockets.Server import defaultServerOptions  # NOQA (re-exported)  #97 (line in Coconut source)
from prelude.Network.WebSockets.Server import makeListenSocket  # NOQA (re-exported)  #97 (line in Coconut source)
from prelude.Network.WebSockets.Server import makePendingConnection  # NOQA (re-exported)  #97 (line in Coconut source)
from prelude.Network.WebSockets.Server import makePendingConnectionFromStream  # NOQA (re-exported)  #97 (line in Coconut source)
from prelude.Network.WebSockets.Server import runServer  # NOQA (re-exported)  #97 (line in Coconut source)
from prelude.Network.WebSockets.Server import runServerWith  # NOQA (re-exported)  #97 (line in Coconut source)
from prelude.Network.WebSockets.Server import runServerWithOptions  # NOQA (re-exported)  #97 (line in Coconut source)
from prelude.Network.WebSockets.Types import Binary  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Network.WebSockets.Types import ClientConnection  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Network.WebSockets.Types import Close  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Network.WebSockets.Types import CloseRequest  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Network.WebSockets.Types import ConnectionClosed  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Network.WebSockets.Types import ConnectionException  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Network.WebSockets.Types import ConnectionType  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Network.WebSockets.Types import Control  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Network.WebSockets.Types import ControlMessage  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Network.WebSockets.Types import Data  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Network.WebSockets.Types import DataMessage  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Network.WebSockets.Types import Message  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Network.WebSockets.Types import ParseException  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Network.WebSockets.Types import Ping  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Network.WebSockets.Types import Pong  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Network.WebSockets.Types import ServerConnection  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Network.WebSockets.Types import Text  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Network.WebSockets.Types import UnicodeException  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Network.WebSockets.Types import fromDataMessage  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Network.WebSockets.Types import fromLazyByteString  # NOQA (re-exported)  #108 (line in Coconut source)
from prelude.Network.WebSockets.Types import toLazyByteString  # NOQA (re-exported)  #108 (line in Coconut source)


__all__ = [  #133 (line in Coconut source)
    "ClientApp",  #134 (line in Coconut source)
    "newClientConnection",  #135 (line in Coconut source)
    "runClient",  #136 (line in Coconut source)
    "runClientWith",  #137 (line in Coconut source)
    "runClientWithSocket",  #138 (line in Coconut source)
    "runClientWithStream",  #139 (line in Coconut source)
    "AcceptRequest",  #140 (line in Coconut source)
    "Connection",  #141 (line in Coconut source)
    "PendingConnection",  #142 (line in Coconut source)
    "RejectRequest",  #143 (line in Coconut source)
    "acceptRequest",  #144 (line in Coconut source)
    "acceptRequestWith",  #145 (line in Coconut source)
    "defaultAcceptRequest",  #146 (line in Coconut source)
    "defaultRejectRequest",  #147 (line in Coconut source)
    "forkPingThread",  #148 (line in Coconut source)
    "pingThread",  #149 (line in Coconut source)
    "receive",  #150 (line in Coconut source)
    "receiveData",  #151 (line in Coconut source)
    "receiveDataMessage",  #152 (line in Coconut source)
    "rejectRequest",  #153 (line in Coconut source)
    "rejectRequestWith",  #154 (line in Coconut source)
    "send",  #155 (line in Coconut source)
    "sendBinaryData",  #156 (line in Coconut source)
    "sendBinaryDatas",  #157 (line in Coconut source)
    "sendClose",  #158 (line in Coconut source)
    "sendCloseCode",  #159 (line in Coconut source)
    "sendDataMessage",  #160 (line in Coconut source)
    "sendDataMessages",  #161 (line in Coconut source)
    "sendPing",  #162 (line in Coconut source)
    "sendPong",  #163 (line in Coconut source)
    "sendTextData",  #164 (line in Coconut source)
    "sendTextDatas",  #165 (line in Coconut source)
    "withPingThread",  #166 (line in Coconut source)
    "AtMost",  #167 (line in Coconut source)
    "CompressionOptions",  #168 (line in Coconut source)
    "ConnectionOptions",  #169 (line in Coconut source)
    "NoCompression",  #170 (line in Coconut source)
    "NoSizeLimit",  #171 (line in Coconut source)
    "PermessageDeflate",  #172 (line in Coconut source)
    "PermessageDeflateCompression",  #173 (line in Coconut source)
    "SizeLimit",  #174 (line in Coconut source)
    "atMostSizeLimit",  #175 (line in Coconut source)
    "defaultConnectionOptions",  #176 (line in Coconut source)
    "defaultPermessageDeflate",  #177 (line in Coconut source)
    "PingPongOptions",  #178 (line in Coconut source)
    "PongTimeout",  #179 (line in Coconut source)
    "defaultPingPongOptions",  #180 (line in Coconut source)
    "withPingPong",  #181 (line in Coconut source)
    "ConnectionTimeout",  #182 (line in Coconut source)
    "HandshakeException",  #183 (line in Coconut source)
    "Headers",  #184 (line in Coconut source)
    "MalformedRequest",  #185 (line in Coconut source)
    "MalformedResponse",  #186 (line in Coconut source)
    "NotSupported",  #187 (line in Coconut source)
    "OtherHandshakeException",  #188 (line in Coconut source)
    "Request",  #189 (line in Coconut source)
    "RequestHead",  #190 (line in Coconut source)
    "RequestRejected",  #191 (line in Coconut source)
    "Response",  #192 (line in Coconut source)
    "ResponseHead",  #193 (line in Coconut source)
    "getRequestSubprotocols",  #194 (line in Coconut source)
    "ServerApp",  #195 (line in Coconut source)
    "ServerOptions",  #196 (line in Coconut source)
    "defaultServerOptions",  #197 (line in Coconut source)
    "makeListenSocket",  #198 (line in Coconut source)
    "makePendingConnection",  #199 (line in Coconut source)
    "makePendingConnectionFromStream",  #200 (line in Coconut source)
    "runServer",  #201 (line in Coconut source)
    "runServerWith",  #202 (line in Coconut source)
    "runServerWithOptions",  #203 (line in Coconut source)
    "Binary",  #204 (line in Coconut source)
    "ClientConnection",  #205 (line in Coconut source)
    "Close",  #206 (line in Coconut source)
    "CloseRequest",  #207 (line in Coconut source)
    "ConnectionClosed",  #208 (line in Coconut source)
    "ConnectionException",  #209 (line in Coconut source)
    "ConnectionType",  #210 (line in Coconut source)
    "Control",  #211 (line in Coconut source)
    "ControlMessage",  #212 (line in Coconut source)
    "Data",  #213 (line in Coconut source)
    "DataMessage",  #214 (line in Coconut source)
    "Message",  #215 (line in Coconut source)
    "ParseException",  #216 (line in Coconut source)
    "Ping",  #217 (line in Coconut source)
    "Pong",  #218 (line in Coconut source)
    "ServerConnection",  #219 (line in Coconut source)
    "Text",  #220 (line in Coconut source)
    "UnicodeException",  #221 (line in Coconut source)
    "fromDataMessage",  #222 (line in Coconut source)
    "fromLazyByteString",  #223 (line in Coconut source)
    "toLazyByteString"]  #224 (line in Coconut source)
