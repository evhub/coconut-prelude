#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdcf1180e

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../prelude-source/Network/WebSockets/Connection/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.WebSockets.Connection: a WebSocket, once it's open, and how a server opens one.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

from prelude.base.classes import bind  #7 (line in Coconut source)
from prelude.base.classes import seqM  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Nothing  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.base.types import maybe  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #11 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #11 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryPutMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import withMVar  #13 (line in Coconut source)
from prelude.Control.Exception import throwIO  #14 (line in Coconut source)
from prelude.Control.Exception import try_  #14 (line in Coconut source)
from prelude.Control.Monad import foldM  #15 (line in Coconut source)
from prelude.Control.Monad import when  #15 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #16 (line in Coconut source)
from prelude.Data.IORef import IORef  #17 (line in Coconut source)
from prelude.Data.IORef import newIORef  #17 (line in Coconut source)
from prelude.Data.IORef import readIORef  #17 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #17 (line in Coconut source)
from prelude.Network.WebSockets.Connection.Options import ConnectionOptions  #18 (line in Coconut source)
from prelude.Network.WebSockets.Connection.Options import NoCompression  #18 (line in Coconut source)
from prelude.Network.WebSockets.Connection.Options import PermessageDeflateCompression  #18 (line in Coconut source)
from prelude.Network.WebSockets.Extensions import Extension  #23 (line in Coconut source)
from prelude.Network.WebSockets.Extensions.Description import ExtensionDescriptions  #24 (line in Coconut source)
from prelude.Network.WebSockets.Extensions.Description import parseExtensionDescriptions  #24 (line in Coconut source)
from prelude.Network.WebSockets.Extensions.PermessageDeflate import negotiateDeflate  #25 (line in Coconut source)
from prelude.Network.WebSockets.Extensions.StrictUnicode import strictUnicode  #26 (line in Coconut source)
from prelude.Network.WebSockets.Http import Headers  #27 (line in Coconut source)
from prelude.Network.WebSockets.Http import MalformedRequest  #27 (line in Coconut source)
from prelude.Network.WebSockets.Http import NotSupported  #27 (line in Coconut source)
from prelude.Network.WebSockets.Http import RequestHead  #27 (line in Coconut source)
from prelude.Network.WebSockets.Http import Response  #27 (line in Coconut source)
from prelude.Network.WebSockets.Http import ResponseHead  #27 (line in Coconut source)
from prelude.Network.WebSockets.Http import encodeResponse  #27 (line in Coconut source)
from prelude.Network.WebSockets.Http import getRequestSecWebSocketVersion  #27 (line in Coconut source)
from prelude.Network.WebSockets.Http import response400  #27 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13 import decodeMessages  #38 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13 import encodeMessages  #38 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13 import finishRequest  #38 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13 import headerVersions  #38 (line in Coconut source)
from prelude.Network.WebSockets.Stream import Stream  #44 (line in Coconut source)
from prelude.Network.WebSockets.Stream import write  #44 (line in Coconut source)
from prelude.Network.WebSockets.Types import Binary  #45 (line in Coconut source)
from prelude.Network.WebSockets.Types import Close  #45 (line in Coconut source)
from prelude.Network.WebSockets.Types import CloseRequest  #45 (line in Coconut source)
from prelude.Network.WebSockets.Types import ConnectionClosed  #45 (line in Coconut source)
from prelude.Network.WebSockets.Types import ConnectionType  #45 (line in Coconut source)
from prelude.Network.WebSockets.Types import Control  #45 (line in Coconut source)
from prelude.Network.WebSockets.Types import ControlMessage  #45 (line in Coconut source)
from prelude.Network.WebSockets.Types import Data  #45 (line in Coconut source)
from prelude.Network.WebSockets.Types import DataMessage  #45 (line in Coconut source)
from prelude.Network.WebSockets.Types import Message  #45 (line in Coconut source)
from prelude.Network.WebSockets.Types import Ping  #45 (line in Coconut source)
from prelude.Network.WebSockets.Types import Pong  #45 (line in Coconut source)
from prelude.Network.WebSockets.Types import ServerConnection  #45 (line in Coconut source)
from prelude.Network.WebSockets.Types import Text  #45 (line in Coconut source)
from prelude.Network.WebSockets.Types import fromDataMessage  #45 (line in Coconut source)
from prelude.Network.WebSockets.Types import toLazyByteString  #45 (line in Coconut source)
from prelude.Data.List import lookup  #63 (line in Coconut source)


class Connection(_coconut.typing.NamedTuple("Connection", [("connectionOptions", 'ConnectionOptions'), ("connectionType", 'ConnectionType'), ("connectionHeartbeat", 'MVar[Unit]'), ("connectionParse", 'IO[Maybe[Message]]'), ("connectionWrite", '_coconut.typing.Callable[[_coconut.typing.Sequence[Message]], IO[Unit]]'), ("connectionSentClose", 'IORef[bool]')])):  #66 (line in Coconut source)
    """
    data Connection
    -- an open WebSocket. One thread can receive while others send; what
    --  several threads send at once is sent one after another.
    """  #78 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('connectionOptions', 'connectionType', 'connectionHeartbeat', 'connectionParse', 'connectionWrite', 'connectionSentClose')  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        connectionOptions: ConnectionOptions  #66 (line in Coconut source)
        connectionType: ConnectionType  #66 (line in Coconut source)
        connectionHeartbeat: MVar[Unit]  #66 (line in Coconut source)
        connectionParse: IO[Maybe[Message]]  #66 (line in Coconut source)
        connectionWrite: _coconut.typing.Callable[[_coconut.typing.Sequence[Message]], IO[Unit]]  #66 (line in Coconut source)
        connectionSentClose: IORef[bool]  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (connectionOptions, connectionType, connectionHeartbeat, connectionParse, connectionWrite, connectionSentClose,) = _coconut.data_field_getters(6)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)

    def __repr__(self) -> str:  #79 (line in Coconut source)
        return f"<Connection {self.connectionType!r}>"  #79 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('connectionOptions', 'connectionType', 'connectionHeartbeat', 'connectionParse', 'connectionWrite', 'connectionSentClose'))  #79 (line in Coconut source)

class PendingConnection(_coconut.typing.NamedTuple("PendingConnection", [("pendingOptions", 'ConnectionOptions'), ("pendingRequest", 'RequestHead'), ("pendingOnAccept", '_coconut.typing.Callable[[Connection], IO[T.Any]]'), ("pendingStream", 'Stream')])):  #82 (line in Coconut source)
    """
    data PendingConnection = PendingConnection {pendingOptions :: ConnectionOptions, pendingRequest :: RequestHead, pendingOnAccept :: Connection -> IO (), pendingStream :: Stream}
    -- a client that has asked for a WebSocket, to accept or reject
    """  #91 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ('pendingOptions', 'pendingRequest', 'pendingOnAccept', 'pendingStream')  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        pendingOptions: ConnectionOptions  #82 (line in Coconut source)
        pendingRequest: RequestHead  #82 (line in Coconut source)
        pendingOnAccept: _coconut.typing.Callable[[Connection], IO[T.Any]]  #82 (line in Coconut source)
        pendingStream: Stream  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pendingOptions, pendingRequest, pendingOnAccept, pendingStream,) = _coconut.data_field_getters(4)  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)

    def __repr__(self) -> str:  #92 (line in Coconut source)
        return f"<PendingConnection {self.pendingRequest!r}>"  #92 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pendingOptions', 'pendingRequest', 'pendingOnAccept', 'pendingStream'))  #92 (line in Coconut source)

@do  #95 (line in Coconut source)
async def _connection(  #96 (line in Coconut source)
    side: ConnectionType, options: ConnectionOptions, extensions: _coconut.typing.Sequence[Extension], stream: Stream  #97 (line in Coconut source)
    ) -> IO[Connection]:  #98 (line in Coconut source)
    """A connection over a stream, once both sides have agreed to it."""  #99 (line in Coconut source)
    read = await decodeMessages(  #100 (line in Coconut source)
        options.connectionFramePayloadSizeLimit, options.connectionMessageDataSizeLimit, stream)  #101 (line in Coconut source)
    reading = await foldM(lambda action, extension: extension.extParse(action), read, extensions)  #103 (line in Coconut source)
    writing = await foldM(lambda action, extension: extension.extWrite(action), encodeMessages(side, stream), extensions)  #104 (line in Coconut source)
# (a message has to be compressed in the same order as it's sent, so nothing else can come in between)
    turn: MVar[Unit] = await newMVar(())  #106 (line in Coconut source)
    heartbeat: MVar[Unit] = await newEmptyMVar  #107 (line in Coconut source)
    sent_close = await newIORef(False)  #108 (line in Coconut source)
    return IO.__pure__(Connection(  #109 (line in Coconut source)
        options,  #110 (line in Coconut source)
        side,  #111 (line in Coconut source)
        heartbeat,  #112 (line in Coconut source)
        reading,  #113 (line in Coconut source)
        lambda messages: withMVar(turn, const(writing(messages))),  #114 (line in Coconut source)
        sent_close))  #115 (line in Coconut source)


# Opening one:



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_connection)  #95 (line in Coconut source)


class AcceptRequest(_coconut.typing.NamedTuple("AcceptRequest", [("acceptSubprotocol", 'Maybe[bytes]'), ("acceptHeaders", 'Headers')])):  #122 (line in Coconut source)
    """
    data AcceptRequest = AcceptRequest {acceptSubprotocol :: Maybe ByteString, acceptHeaders :: Headers}
    -- which of the protocols that the client asked for to use
    --  (see getRequestSubprotocols), and more headers to answer with
    """  #127 (line in Coconut source)


#: defaultAcceptRequest :: AcceptRequest
    __slots__ = ()  #122 (line in Coconut source)
    _coconut_is_data = True  #122 (line in Coconut source)
    __match_args__ = ('acceptSubprotocol', 'acceptHeaders')  #122 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #122 (line in Coconut source)
    def __eq__(self, other):  #122 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #122 (line in Coconut source)
    def __hash__(self):  #122 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #122 (line in Coconut source)
    if not TYPE_CHECKING:  #122 (line in Coconut source)
        acceptSubprotocol: Maybe[bytes]  #122 (line in Coconut source)
        acceptHeaders: Headers  #122 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #122 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #122 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #122 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #122 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #122 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (acceptSubprotocol, acceptHeaders,) = _coconut.data_field_getters(2)  #122 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #122 (line in Coconut source)
    def __new__(cls, acceptSubprotocol: Maybe[bytes]=nothing, acceptHeaders: Headers=()):  #122 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (acceptSubprotocol, acceptHeaders))  #122 (line in Coconut source)
    if not TYPE_CHECKING:  #122 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #122 (line in Coconut source)
        _field_defaults = {"acceptSubprotocol": __new__.__defaults__[0], "acceptHeaders": __new__.__defaults__[1]}  #122 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('acceptSubprotocol', 'acceptHeaders'))  #122 (line in Coconut source)

defaultAcceptRequest: AcceptRequest = AcceptRequest()  #131 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #131 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def _respond(pending: PendingConnection, response: Response) -> IO[Unit]:  #134 (line in Coconut source)
    return _coconut_tail_call_of(write)(pending.pendingStream, encodeResponse(response))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_respond)  #134 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def acceptRequest(pending: PendingConnection) -> IO[Connection]:  #138 (line in Coconut source)
    """
    acceptRequest :: PendingConnection -> IO Connection
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(acceptRequestWith)(pending, defaultAcceptRequest)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(acceptRequest)  #138 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def _requested_extensions(request: RequestHead) -> Either[Exception, ExtensionDescriptions]:  #145 (line in Coconut source)
    _coconut_case_match_to_0 = lookup(mk(b"Sec-WebSocket-Extensions"), request.requestHeaders)  #146 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #147 (line in Coconut source)
    if TYPE_CHECKING:  #147 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #147 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #147 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #147 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #147 (line in Coconut source)
            _coconut_case_match_check_0 = True  #147 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #147 (line in Coconut source)
        return _coconut_tail_call_of(Right)([])  #147 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #148 (line in Coconut source)
        if TYPE_CHECKING:  #148 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #148 (line in Coconut source)
            _coconut_match_set_name_header = _coconut_sentinel  #148 (line in Coconut source)
            header = _coconut_sentinel  #148 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #148 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #148 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #148 (line in Coconut source)
                _coconut_match_set_name_header = _coconut_match_temp_1[0]  #148 (line in Coconut source)
                _coconut_case_match_check_0 = True  #148 (line in Coconut source)
        if _coconut_case_match_check_0:  #148 (line in Coconut source)
            header = _coconut_match_set_name_header  #148 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #148 (line in Coconut source)
            return _coconut_tail_call_of(_requested)(request, parseExtensionDescriptions(header))  #148 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #146 (line in Coconut source)
        if TYPE_CHECKING:  #146 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #146 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #146 (line in Coconut source)
                _coconut.match_already_handled()  #146 (line in Coconut source)
            else:  #146 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #146 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #146 (line in Coconut source)

    raise _coconut_MatchError('match lookup(mk(b"Sec-WebSocket-Extensions"), request.requestHeaders):', _coconut_case_match_to_0)  #146 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_requested_extensions)  #145 (line in Coconut source)


if TYPE_CHECKING:  #151 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    def _requested(request: RequestHead, parsed: Either[str, ExtensionDescriptions]) -> Either[Exception, ExtensionDescriptions]:  #151 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #153 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #154 (line in Coconut source)
        if _coconut.isinstance(parsed, Right):  #153 (line in Coconut source)
            offers = _coconut.fields_of(Right)(parsed)[0]  #153 (line in Coconut source)
            return Right(offers)  #153 (line in Coconut source)
        if _coconut.isinstance(parsed, Left):  #154 (line in Coconut source)
            err = _coconut.fields_of(Left)(parsed)[0]  #154 (line in Coconut source)
            return Left(MalformedRequest(request, f"Malformed Sec-WebSockets-Extensions: {err}"))  #154 (line in Coconut source)


        raise _coconut.NotImplementedError  #151 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(request: RequestHead, parsed: Either[str, ExtensionDescriptions]) -> None:  #151 (line in Coconut source)
        if _coconut.isinstance(parsed, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(parsed, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #151 (line in Coconut source)
            pass  #151 (line in Coconut source)
        else:  #151 (line in Coconut source)
            _coconut.match_must_be_total(parsed)  #151 (line in Coconut source)

else:  #151 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    @_coconut_match_params('2 request, parsed', {"request": 'RequestHead', "parsed": 'Either[str, ExtensionDescriptions]', "return": 'Either[Exception, ExtensionDescriptions]'})  #152 (line in Coconut source)
    def _requested(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #151 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #151 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #151 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #151 (line in Coconut source)
        if not _coconut_match_check_0:  #153 (line in Coconut source)
            if _coconut_match_args_len == 2:  #153 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #153 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Right):  #153 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #153 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #153 (line in Coconut source)
                        _coconut_match_set_name_offers = _coconut_match_temp_3[0]  #153 (line in Coconut source)
                        if not _coconut_match_kwargs:  #153 (line in Coconut source)
                            _coconut_match_check_0 = True  #153 (line in Coconut source)
            if _coconut_match_check_0:  #153 (line in Coconut source)
                offers = _coconut_match_set_name_offers  #153 (line in Coconut source)

                return _coconut_tail_call_of(Right)(offers)  #153 (line in Coconut source)

        if not _coconut_match_check_0:  #154 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("request" not in _coconut_match_kwargs):  #154 (line in Coconut source)
                _coconut_match_set_name_request = _coconut_match_args[0]  #154 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #154 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Left):  #154 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Left, 'Left', 1)  # type: _coconut_matched_fields  #154 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #154 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_5[0]  #154 (line in Coconut source)
                        if not _coconut_match_kwargs:  #154 (line in Coconut source)
                            _coconut_match_check_0 = True  #154 (line in Coconut source)
            if _coconut_match_check_0:  #154 (line in Coconut source)
                request = _coconut_match_set_name_request  #154 (line in Coconut source)
                err = _coconut_match_set_name_err  #154 (line in Coconut source)

                return _coconut_tail_call_of(Left)(MalformedRequest(request, f"Malformed Sec-WebSockets-Extensions: {err}"))  #154 (line in Coconut source)



        if _coconut_match_check_0 is False:  #151 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _requested:', _coconut_match_args, _coconut_match_kwargs)  #151 (line in Coconut source)




@do  #157 (line in Coconut source)
async def acceptRequestWith(pending: PendingConnection, accept: AcceptRequest) -> IO[Connection]:  #158 (line in Coconut source)
    """
    acceptRequestWith :: PendingConnection -> AcceptRequest -> IO Connection
    """  #161 (line in Coconut source)
    options, request = pending.pendingOptions, pending.pendingRequest  #162 (line in Coconut source)
    if maybe(False, lambda version: version not in headerVersions, getRequestSecWebSocketVersion(request)):  #163 (line in Coconut source)
        versions = (mk(b"Sec-WebSocket-Version"), b", ".join(headerVersions))  #164 (line in Coconut source)
        return (seqM)(_respond(pending, response400([versions,], b"")), throwIO(NotSupported()))  #165 (line in Coconut source)
    offers = await _or_throw(_requested_extensions(request))  #166 (line in Coconut source)
    deflate = await _agreed(pending, offers)  #167 (line in Coconut source)
    extensions = [*deflate, *([strictUnicode,] if options.connectionStrictUnicode else [])]  #168 (line in Coconut source)
    protocol = maybe([], lambda name: [(mk(b"Sec-WebSocket-Protocol"), name),], accept.acceptSubprotocol)  #169 (line in Coconut source)
    headers = [  #170 (line in Coconut source)
        *protocol, *accept.acceptHeaders, *(header for extension in extensions for header in extension.extHeaders)]  #171 (line in Coconut source)
    response = await IO(lambda: finishRequest(request, headers))  #173 (line in Coconut source)
    await _respond(pending, response)  #174 (line in Coconut source)
    connection = await _connection(ServerConnection(), options, extensions, pending.pendingStream)  #175 (line in Coconut source)
    await pending.pendingOnAccept(connection)  #176 (line in Coconut source)
    return IO.__pure__(connection)  #177 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(acceptRequestWith)  #157 (line in Coconut source)


if TYPE_CHECKING:  #180 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #180 (line in Coconut source)
    @_coconut_tco  #180 (line in Coconut source)
    def _or_throw(result: Either[Exception, _coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #180 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #182 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #183 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #182 (line in Coconut source)
            x = _coconut.fields_of(Right)(result)[0]  #182 (line in Coconut source)
            return IO.__pure__(x)  #182 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #183 (line in Coconut source)
            err = _coconut.fields_of(Left)(result)[0]  #183 (line in Coconut source)
            return throwIO(err)  #183 (line in Coconut source)


        raise _coconut.NotImplementedError  #180 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(result: Either[Exception, _coconut_typevar_A_0]) -> None:  #180 (line in Coconut source)
        if _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #180 (line in Coconut source)
            pass  #180 (line in Coconut source)
        else:  #180 (line in Coconut source)
            _coconut.match_must_be_total(result)  #180 (line in Coconut source)

else:  #180 (line in Coconut source)
    @_coconut_tco  #180 (line in Coconut source)
    @_coconut_match_params('1 result')  #181 (line in Coconut source)
    def _or_throw(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #180 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #180 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #180 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #180 (line in Coconut source)
        if not _coconut_match_check_1:  #182 (line in Coconut source)
            if _coconut_match_args_len == 1:  #182 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #182 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Right):  #182 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Right, 'Right', 1)  # type: _coconut_matched_fields  #182 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #182 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7[0]  #182 (line in Coconut source)
                        if not _coconut_match_kwargs:  #182 (line in Coconut source)
                            _coconut_match_check_1 = True  #182 (line in Coconut source)
            if _coconut_match_check_1:  #182 (line in Coconut source)
                x = _coconut_match_set_name_x  #182 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(x)  #182 (line in Coconut source)

        if not _coconut_match_check_1:  #183 (line in Coconut source)
            if _coconut_match_args_len == 1:  #183 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #183 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Left):  #183 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Left, 'Left', 1)  # type: _coconut_matched_fields  #183 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #183 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_9[0]  #183 (line in Coconut source)
                        if not _coconut_match_kwargs:  #183 (line in Coconut source)
                            _coconut_match_check_1 = True  #183 (line in Coconut source)
            if _coconut_match_check_1:  #183 (line in Coconut source)
                err = _coconut_match_set_name_err  #183 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(err)  #183 (line in Coconut source)



        if _coconut_match_check_1 is False:  #180 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _or_throw[A]:', _coconut_match_args, _coconut_match_kwargs)  #180 (line in Coconut source)




@_coconut_tco  #186 (line in Coconut source)
def _agreed(pending: PendingConnection, offers: ExtensionDescriptions) -> IO[T.List[Extension]]:  #186 (line in Coconut source)
    _coconut_case_match_to_1 = pending.pendingOptions.connectionCompressionOptions  #187 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #188 (line in Coconut source)
    if TYPE_CHECKING:  #188 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #188 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, NoCompression):  #188 (line in Coconut source)
        _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_1, NoCompression, 'NoCompression', 0)  # type: _coconut_matched_fields  #188 (line in Coconut source)
        if _coconut_match_temp_10 is not None:  #188 (line in Coconut source)
            _coconut_case_match_check_1 = True  #188 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #188 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)([])  #188 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #189 (line in Coconut source)
        if TYPE_CHECKING:  #189 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #189 (line in Coconut source)
            _coconut_match_set_name_ours = _coconut_sentinel  #189 (line in Coconut source)
            ours = _coconut_sentinel  #189 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, PermessageDeflateCompression):  #189 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_1, PermessageDeflateCompression, 'PermessageDeflateCompression', 1)  # type: _coconut_matched_fields  #189 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #189 (line in Coconut source)
                _coconut_match_set_name_ours = _coconut_match_temp_11[0]  #189 (line in Coconut source)
                _coconut_case_match_check_1 = True  #189 (line in Coconut source)
        if _coconut_case_match_check_1:  #189 (line in Coconut source)
            ours = _coconut_match_set_name_ours  #189 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #189 (line in Coconut source)
            return _coconut_tail_call_of(_agreed_or_reject)(  #190 (line in Coconut source)
                pending, negotiateDeflate(pending.pendingOptions.connectionMessageDataSizeLimit, Just(ours), offers))  #191 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #187 (line in Coconut source)
        if TYPE_CHECKING:  #187 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #187 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(NoCompression, 0)[0] or NoCompression) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(PermessageDeflateCompression, 1)[0] or PermessageDeflateCompression):  #187 (line in Coconut source)
                _coconut.match_already_handled()  #187 (line in Coconut source)
            else:  #187 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #187 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #187 (line in Coconut source)

    raise _coconut_MatchError('match pending.pendingOptions.connectionCompressionOptions:', _coconut_case_match_to_1)  #187 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_agreed)  #186 (line in Coconut source)


if TYPE_CHECKING:  #195 (line in Coconut source)
    @_coconut_tco  #195 (line in Coconut source)
    def _agreed_or_reject(pending: PendingConnection, negotiated: Either[str, Extension]) -> IO[T.List[Extension]]:  #195 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #197 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #198 (line in Coconut source)
        if _coconut.isinstance(negotiated, Right):  #197 (line in Coconut source)
            extension = _coconut.fields_of(Right)(negotiated)[0]  #197 (line in Coconut source)
            return IO.__pure__([extension,])  #197 (line in Coconut source)
        if _coconut.isinstance(negotiated, Left):  #198 (line in Coconut source)
            err = _coconut.fields_of(Left)(negotiated)[0]  #198 (line in Coconut source)
            return (seqM)(rejectRequestWith(pending, defaultRejectRequest._replace(rejectMessage=err.encode())), throwIO(  #199 (line in Coconut source)
                NotSupported()))  #200 (line in Coconut source)


        raise _coconut.NotImplementedError  #195 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(pending: PendingConnection, negotiated: Either[str, Extension]) -> None:  #195 (line in Coconut source)
        if _coconut.isinstance(negotiated, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(negotiated, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #195 (line in Coconut source)
            pass  #195 (line in Coconut source)
        else:  #195 (line in Coconut source)
            _coconut.match_must_be_total(negotiated)  #195 (line in Coconut source)

else:  #195 (line in Coconut source)
    @_coconut_tco  #195 (line in Coconut source)
    @_coconut_match_params('2 pending, negotiated', {"pending": 'PendingConnection', "negotiated": 'Either[str, Extension]', "return": 'IO[T.List[Extension]]'})  #196 (line in Coconut source)
    def _agreed_or_reject(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #195 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #195 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #195 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #195 (line in Coconut source)
        if not _coconut_match_check_2:  #197 (line in Coconut source)
            if _coconut_match_args_len == 2:  #197 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #197 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Right):  #197 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Right, 'Right', 1)  # type: _coconut_matched_fields  #197 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #197 (line in Coconut source)
                        _coconut_match_set_name_extension = _coconut_match_temp_13[0]  #197 (line in Coconut source)
                        if not _coconut_match_kwargs:  #197 (line in Coconut source)
                            _coconut_match_check_2 = True  #197 (line in Coconut source)
            if _coconut_match_check_2:  #197 (line in Coconut source)
                extension = _coconut_match_set_name_extension  #197 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)([extension,])  #197 (line in Coconut source)

        if not _coconut_match_check_2:  #198 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pending" not in _coconut_match_kwargs):  #198 (line in Coconut source)
                _coconut_match_set_name_pending = _coconut_match_args[0]  #198 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #198 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Left):  #198 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Left, 'Left', 1)  # type: _coconut_matched_fields  #198 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #198 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_15[0]  #198 (line in Coconut source)
                        if not _coconut_match_kwargs:  #198 (line in Coconut source)
                            _coconut_match_check_2 = True  #198 (line in Coconut source)
            if _coconut_match_check_2:  #198 (line in Coconut source)
                pending = _coconut_match_set_name_pending  #198 (line in Coconut source)
                err = _coconut_match_set_name_err  #198 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(rejectRequestWith(pending, defaultRejectRequest._replace(rejectMessage=err.encode())), throwIO(  #199 (line in Coconut source)
                    NotSupported()))  #200 (line in Coconut source)



        if _coconut_match_check_2 is False:  #195 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _agreed_or_reject:', _coconut_match_args, _coconut_match_kwargs)  #195 (line in Coconut source)




class RejectRequest(_coconut.typing.NamedTuple("RejectRequest", [("rejectCode", 'int'), ("rejectMessage", 'bytes'), ("rejectHeaders", 'Headers'), ("rejectBody", 'bytes')])):  #204 (line in Coconut source)
    """
    data RejectRequest = RejectRequest {rejectCode :: Int, rejectMessage :: ByteString, rejectHeaders :: Headers, rejectBody :: ByteString}
    """  #212 (line in Coconut source)


#: defaultRejectRequest :: RejectRequest
    __slots__ = ()  #204 (line in Coconut source)
    _coconut_is_data = True  #204 (line in Coconut source)
    __match_args__ = ('rejectCode', 'rejectMessage', 'rejectHeaders', 'rejectBody')  #204 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #204 (line in Coconut source)
    def __eq__(self, other):  #204 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #204 (line in Coconut source)
    def __hash__(self):  #204 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #204 (line in Coconut source)
    if not TYPE_CHECKING:  #204 (line in Coconut source)
        rejectCode: int  #204 (line in Coconut source)
        rejectMessage: bytes  #204 (line in Coconut source)
        rejectHeaders: Headers  #204 (line in Coconut source)
        rejectBody: bytes  #204 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #204 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #204 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #204 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #204 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #204 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rejectCode, rejectMessage, rejectHeaders, rejectBody,) = _coconut.data_field_getters(4)  #204 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #204 (line in Coconut source)
    def __new__(cls,  #204 (line in Coconut source)
        rejectCode: int=400,  #205 (line in Coconut source)
        rejectMessage: bytes=b"Bad Request",  #206 (line in Coconut source)
        rejectHeaders: Headers=(),  #207 (line in Coconut source)
        rejectBody: bytes=b""):  #208 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (rejectCode, rejectMessage, rejectHeaders, rejectBody))  #204 (line in Coconut source)
    if not TYPE_CHECKING:  #204 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #204 (line in Coconut source)
        _field_defaults = {"rejectCode": __new__.__defaults__[0], "rejectMessage": __new__.__defaults__[1], "rejectHeaders": __new__.__defaults__[2], "rejectBody": __new__.__defaults__[3]}  #204 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rejectCode', 'rejectMessage', 'rejectHeaders', 'rejectBody'))  #204 (line in Coconut source)

defaultRejectRequest: RejectRequest = RejectRequest()  #216 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #216 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def rejectRequestWith(pending: PendingConnection, reject: RejectRequest) -> IO[Unit]:  #219 (line in Coconut source)
    """
    rejectRequestWith :: PendingConnection -> RejectRequest -> IO ()
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(_respond)(  #223 (line in Coconut source)
        pending,  #224 (line in Coconut source)
        Response(ResponseHead(reject.rejectCode, reject.rejectMessage, reject.rejectHeaders), reject.rejectBody))  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rejectRequestWith)  #219 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def rejectRequest(pending: PendingConnection, body: bytes) -> IO[Unit]:  #229 (line in Coconut source)
    """
    rejectRequest :: PendingConnection -> ByteString -> IO ()
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(rejectRequestWith)(pending, defaultRejectRequest._replace(rejectBody=body))  #233 (line in Coconut source)


# Receiving:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rejectRequest)  #229 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def receive(connection: Connection) -> IO[Message]:  #239 (line in Coconut source)
    """
    receive :: Connection -> IO Message
    -- the next message of any kind, without answering it if it's a ping
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of((bind))(connection.connectionParse, _coconut_partial(maybe, throwIO(ConnectionClosed()), IO.__pure__))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(receive)  #239 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def receiveDataMessage(connection: Connection) -> IO[DataMessage]:  #247 (line in Coconut source)
    """
    receiveDataMessage :: Connection -> IO DataMessage
    -- the next Text or Binary. This answers pings, and answers a Close and
    --  then throws a CloseRequest, so it's what keeps a connection going:
    --  a connection that's only sent on should still have a thread that
    --  receives.
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of((bind))(receive(connection), _coconut_partial(_on_message, connection))  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(receiveDataMessage)  #247 (line in Coconut source)


if TYPE_CHECKING:  #258 (line in Coconut source)
    @_coconut_tco  #258 (line in Coconut source)
    def _on_message(connection: Connection, message: Message) -> IO[DataMessage]:  #258 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, Data, 'Data', 4)  # type: _coconut_matched_fields  #260 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Control, 'Control', 1)  # type: _coconut_matched_fields  #261 (line in Coconut source)
        if _coconut.isinstance(message, Data):  #260 (line in Coconut source)
            _coconut_case_message_0 = _coconut.fields_of(Data)(message)[0]  #260 (line in Coconut source)
            return IO.__pure__(_coconut_case_message_0)  #260 (line in Coconut source)
        if _coconut.isinstance(message, Control):  #261 (line in Coconut source)
            _coconut_case_message_1 = _coconut.fields_of(Control)(message)[0]  #261 (line in Coconut source)
            return _on_control(connection, _coconut_case_message_1)  #261 (line in Coconut source)


        raise _coconut.NotImplementedError  #258 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_3(connection: Connection, message: Message) -> None:  #258 (line in Coconut source)
        if _coconut.isinstance(message, _coconut.unhandled_data_type(Data, 4)[0] or Data) or _coconut.isinstance(message, _coconut.unhandled_data_type(Control, 1)[0] or Control):  #258 (line in Coconut source)
            pass  #258 (line in Coconut source)
        else:  #258 (line in Coconut source)
            _coconut.match_must_be_total(message)  #258 (line in Coconut source)

else:  #258 (line in Coconut source)
    @_coconut_tco  #258 (line in Coconut source)
    @_coconut_match_params('2 connection, message', {"connection": 'Connection', "message": 'Message', "return": 'IO[DataMessage]'})  #259 (line in Coconut source)
    def _on_message(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #258 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #258 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #258 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #258 (line in Coconut source)
        if not _coconut_match_check_3:  #260 (line in Coconut source)
            if _coconut_match_args_len == 2:  #260 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #260 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Data):  #260 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Data, 'Data', 4)  # type: _coconut_matched_fields  #260 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #260 (line in Coconut source)
                        _coconut_match_set_name_message = _coconut_match_temp_17[0]  #260 (line in Coconut source)
                        if not _coconut_match_kwargs:  #260 (line in Coconut source)
                            _coconut_match_check_3 = True  #260 (line in Coconut source)
            if _coconut_match_check_3:  #260 (line in Coconut source)
                message = _coconut_match_set_name_message  #260 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(message)  #260 (line in Coconut source)

        if not _coconut_match_check_3:  #261 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("connection" not in _coconut_match_kwargs):  #261 (line in Coconut source)
                _coconut_match_set_name_connection = _coconut_match_args[0]  #261 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #261 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Control):  #261 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Control, 'Control', 1)  # type: _coconut_matched_fields  #261 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #261 (line in Coconut source)
                        _coconut_match_set_name_message = _coconut_match_temp_19[0]  #261 (line in Coconut source)
                        if not _coconut_match_kwargs:  #261 (line in Coconut source)
                            _coconut_match_check_3 = True  #261 (line in Coconut source)
            if _coconut_match_check_3:  #261 (line in Coconut source)
                connection = _coconut_match_set_name_connection  #261 (line in Coconut source)
                message = _coconut_match_set_name_message  #261 (line in Coconut source)

                return _coconut_tail_call_of(_on_control)(connection, message)  #261 (line in Coconut source)



        if _coconut_match_check_3 is False:  #258 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _on_message:', _coconut_match_args, _coconut_match_kwargs)  #258 (line in Coconut source)




if TYPE_CHECKING:  #264 (line in Coconut source)
    @_coconut_tco  #264 (line in Coconut source)
    def _on_control(connection: Connection, message: ControlMessage) -> IO[DataMessage]:  #264 (line in Coconut source)

        _coconut_case_fields_8 = _coconut_match_fields(None, Close, 'Close', 2)  # type: _coconut_matched_fields  #266 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Pong, 'Pong', 1)  # type: _coconut_matched_fields  #270 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Ping, 'Ping', 1)  # type: _coconut_matched_fields  #276 (line in Coconut source)
        if _coconut.isinstance(message, Close):  #266 (line in Coconut source)
            code = _coconut.fields_of(Close)(message)[0]  #266 (line in Coconut source)
            reason = _coconut.fields_of(Close)(message)[1]  #266 (line in Coconut source)
            _coconut_case_message_2 = message  #266 (line in Coconut source)
            return (bind)(readIORef(connection.connectionSentClose), (lambda sent:  #267 (line in Coconut source)
                ((seqM)(when(not sent, send(connection, Control(_coconut_case_message_2))), throwIO(CloseRequest(code, reason))))))  #268 (line in Coconut source)
        if _coconut.isinstance(message, Pong):  #270 (line in Coconut source)
            return (  #271 (line in Coconut source)
                (seqM)(  #274 (line in Coconut source)
                (seqM)(  #273 (line in Coconut source)
                tryPutMVar(connection.connectionHeartbeat, ()),  #272 (line in Coconut source)
                connection.connectionOptions.connectionOnPong),  #273 (line in Coconut source)
                receiveDataMessage(connection)))  #274 (line in Coconut source)
        if _coconut.isinstance(message, Ping):  #276 (line in Coconut source)
            payload = _coconut.fields_of(Ping)(message)[0]  #276 (line in Coconut source)
            return (seqM)(send(connection, Control(Pong(payload))), receiveDataMessage(connection))  #277 (line in Coconut source)


        raise _coconut.NotImplementedError  #264 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_4(connection: Connection, message: ControlMessage) -> None:  #264 (line in Coconut source)
        if _coconut.isinstance(message, _coconut.unhandled_data_type(Close, 2)[0] or Close) or _coconut.isinstance(message, _coconut.unhandled_data_type(Pong, 1)[0] or Pong) or _coconut.isinstance(message, _coconut.unhandled_data_type(Ping, 1)[0] or Ping):  #264 (line in Coconut source)
            pass  #264 (line in Coconut source)
        else:  #264 (line in Coconut source)
            _coconut.match_must_be_total(message)  #264 (line in Coconut source)

else:  #264 (line in Coconut source)
    @_coconut_tco  #264 (line in Coconut source)
    @_coconut_match_params('0 connection, message', {"connection": 'Connection', "message": 'ControlMessage', "return": 'IO[DataMessage]'})  #265 (line in Coconut source)
    def _on_control(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #264 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #264 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #264 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #264 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #264 (line in Coconut source)
        if not _coconut_match_check_4:  #266 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #266 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("connection" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("message" in _coconut_match_kwargs)):  #266 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("connection")  #266 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("message")  #266 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Close):  #266 (line in Coconut source)
                    _coconut_match_set_name_connection = _coconut_match_temp_20  #266 (line in Coconut source)
                    _coconut_match_set_name_message = _coconut_match_temp_21  #266 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Close, 'Close', 2)  # type: _coconut_matched_fields  #266 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #266 (line in Coconut source)
                        _coconut_match_set_name_code = _coconut_match_temp_22[0]  #266 (line in Coconut source)
                        _coconut_match_set_name_reason = _coconut_match_temp_22[1]  #266 (line in Coconut source)
                        if not _coconut_match_kwargs:  #266 (line in Coconut source)
                            _coconut_match_check_4 = True  #266 (line in Coconut source)
            if _coconut_match_check_4:  #266 (line in Coconut source)
                connection = _coconut_match_set_name_connection  #266 (line in Coconut source)
                message = _coconut_match_set_name_message  #266 (line in Coconut source)
                code = _coconut_match_set_name_code  #266 (line in Coconut source)
                reason = _coconut_match_set_name_reason  #266 (line in Coconut source)

                return _coconut_tail_call_of((bind))(readIORef(connection.connectionSentClose), (lambda sent:  #267 (line in Coconut source)
                    ((seqM)(when(not sent, send(connection, Control(message))), throwIO(CloseRequest(code, reason))))))  #268 (line in Coconut source)

        if not _coconut_match_check_4:  #270 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #270 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("connection" not in _coconut_match_kwargs):  #270 (line in Coconut source)
                _coconut_match_set_name_connection = _coconut_match_args[0]  #270 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #270 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Pong):  #270 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, Pong, 'Pong', 1)  # type: _coconut_matched_fields  #270 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #270 (line in Coconut source)
                        if not _coconut_match_kwargs:  #270 (line in Coconut source)
                            _coconut_match_check_4 = True  #270 (line in Coconut source)
            if _coconut_match_check_4:  #270 (line in Coconut source)
                connection = _coconut_match_set_name_connection  #270 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(  #274 (line in Coconut source)
                    (seqM)(  #273 (line in Coconut source)
                    tryPutMVar(connection.connectionHeartbeat, ()),  #272 (line in Coconut source)
                    connection.connectionOptions.connectionOnPong),  #273 (line in Coconut source)
                    receiveDataMessage(connection))  #274 (line in Coconut source)

        if not _coconut_match_check_4:  #276 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #276 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("connection" not in _coconut_match_kwargs):  #276 (line in Coconut source)
                _coconut_match_set_name_connection = _coconut_match_args[0]  #276 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1]  #276 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, Ping):  #276 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, Ping, 'Ping', 1)  # type: _coconut_matched_fields  #276 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #276 (line in Coconut source)
                        _coconut_match_set_name_payload = _coconut_match_temp_26[0]  #276 (line in Coconut source)
                        if not _coconut_match_kwargs:  #276 (line in Coconut source)
                            _coconut_match_check_4 = True  #276 (line in Coconut source)
            if _coconut_match_check_4:  #276 (line in Coconut source)
                connection = _coconut_match_set_name_connection  #276 (line in Coconut source)
                payload = _coconut_match_set_name_payload  #276 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(send(connection, Control(Pong(payload))), receiveDataMessage(connection))  #277 (line in Coconut source)



        if _coconut_match_check_4 is False:  #264 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _on_control:', _coconut_match_args, _coconut_match_kwargs)  #264 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #280 (line in Coconut source)

@_coconut_tco  #280 (line in Coconut source)
def receiveData(tp: type[_coconut_typevar_A_1], connection: Connection) -> IO[_coconut_typevar_A_1]:  #280 (line in Coconut source)
    """
    receiveData :: WebSocketsData a => Connection -> IO a
    -- given the type to receive: str, bytes, or one of your own (see
    --  Network.WebSockets.Types)
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(receiveDataMessage(connection).__bind__)(lambda message: IO(lambda: fromDataMessage(tp, message)))  #286 (line in Coconut source)


# Sending:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(receiveData)  #280 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def send(connection: Connection, message: Message) -> IO[Unit]:  #292 (line in Coconut source)
    """
    send :: Connection -> Message -> IO ()
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(_send_all)(connection, [message,])  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(send)  #292 (line in Coconut source)


if TYPE_CHECKING:  #299 (line in Coconut source)
    def _is_close(message: Message) -> bool:  #299 (line in Coconut source)

        _coconut_case_fields_11 = _coconut_match_fields(None, Control, 'Control', 1)  # type: _coconut_matched_fields  #301 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Close, 'Close', 2)  # type: _coconut_matched_fields  #301 (line in Coconut source)
        if _coconut.isinstance(message, Control) and _coconut.bool():  #301 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(Control)(message)[0]  #301 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Close)  #301 (line in Coconut source)
            return True  #301 (line in Coconut source)
        return False  #302 (line in Coconut source)


else:  #299 (line in Coconut source)
    @_coconut_match_params('1 message', {"message": 'Message', "return": 'bool'})  #299 (line in Coconut source)
    def _is_close(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #299 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #299 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #299 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #299 (line in Coconut source)
        if not _coconut_match_check_5:  #301 (line in Coconut source)
            if _coconut_match_args_len == 1:  #301 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #301 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Control):  #301 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, Control, 'Control', 1)  # type: _coconut_matched_fields  #301 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #301 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_temp_28[0]  #301 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_29, Close):  #301 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, Close, 'Close', 2)  # type: _coconut_matched_fields  #301 (line in Coconut source)
                            if _coconut_match_temp_30 is not None:  #301 (line in Coconut source)
                                if not _coconut_match_kwargs:  #301 (line in Coconut source)
                                    _coconut_match_check_5 = True  #301 (line in Coconut source)
            if _coconut_match_check_5:  #301 (line in Coconut source)

                return True  #301 (line in Coconut source)

        if not _coconut_match_check_5:  #302 (line in Coconut source)
            if _coconut_match_args_len == 1:  #302 (line in Coconut source)
                if not _coconut_match_kwargs:  #302 (line in Coconut source)
                    _coconut_match_check_5 = True  #302 (line in Coconut source)
            if _coconut_match_check_5:  #302 (line in Coconut source)

                return False  #302 (line in Coconut source)



        if _coconut_match_check_5 is False:  #299 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_close:', _coconut_match_args, _coconut_match_kwargs)  #299 (line in Coconut source)




@_coconut_tco  #305 (line in Coconut source)
def _send_all(connection: Connection, messages: _coconut.typing.Sequence[Message]) -> IO[Unit]:  #305 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(when(  #306 (line in Coconut source)
        any(map(_is_close, messages)), writeIORef(connection.connectionSentClose, True)),  #307 (line in Coconut source)
        when(bool(messages), connection.connectionWrite(messages)))  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_all)  #305 (line in Coconut source)


@_coconut_tco  #312 (line in Coconut source)
def sendDataMessage(connection: Connection, message: DataMessage) -> IO[Unit]:  #312 (line in Coconut source)
    """
    sendDataMessage :: Connection -> DataMessage -> IO ()
    """  #315 (line in Coconut source)
    return _coconut_tail_call_of(sendDataMessages)(connection, [message,])  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendDataMessage)  #312 (line in Coconut source)


@_coconut_tco  #319 (line in Coconut source)
def sendDataMessages(connection: Connection, messages: _coconut.typing.Iterable[DataMessage]) -> IO[Unit]:  #319 (line in Coconut source)
    """
    sendDataMessages :: Connection -> [DataMessage] -> IO ()
    -- sends several at once, which takes fewer packets
    """  #323 (line in Coconut source)
    return _coconut_tail_call_of(_send_all)(connection, [Data(message) for message in messages])  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendDataMessages)  #319 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def sendTextData(connection: Connection, x: T.Any) -> IO[Unit]:  #327 (line in Coconut source)
    """
    sendTextData :: WebSocketsData a => Connection -> a -> IO ()
    -- sends a str, or bytes that are UTF-8
    """  #331 (line in Coconut source)
    return _coconut_tail_call_of(sendTextDatas)(connection, [x,])  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendTextData)  #327 (line in Coconut source)


@_coconut_tco  #335 (line in Coconut source)
def sendTextDatas(connection: Connection, xs: _coconut.typing.Iterable[T.Any]) -> IO[Unit]:  #335 (line in Coconut source)
    """
    sendTextDatas :: WebSocketsData a => Connection -> [a] -> IO ()
    """  #338 (line in Coconut source)
    return _coconut_tail_call_of(sendDataMessages)(connection, map(_coconut_base_compose(toLazyByteString, (Text, 0, False)), xs))  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendTextDatas)  #335 (line in Coconut source)


@_coconut_tco  #342 (line in Coconut source)
def sendBinaryData(connection: Connection, x: T.Any) -> IO[Unit]:  #342 (line in Coconut source)
    """
    sendBinaryData :: WebSocketsData a => Connection -> a -> IO ()
    """  #345 (line in Coconut source)
    return _coconut_tail_call_of(sendBinaryDatas)(connection, [x,])  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendBinaryData)  #342 (line in Coconut source)


@_coconut_tco  #349 (line in Coconut source)
def sendBinaryDatas(connection: Connection, xs: _coconut.typing.Iterable[T.Any]) -> IO[Unit]:  #349 (line in Coconut source)
    """
    sendBinaryDatas :: WebSocketsData a => Connection -> [a] -> IO ()
    """  #352 (line in Coconut source)
    return _coconut_tail_call_of(sendDataMessages)(connection, map(_coconut_base_compose(toLazyByteString, (Binary, 0, False)), xs))  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendBinaryDatas)  #349 (line in Coconut source)


@_coconut_tco  #356 (line in Coconut source)
def sendClose(connection: Connection, x: T.Any) -> IO[Unit]:  #356 (line in Coconut source)
    """
    sendClose :: WebSocketsData a => Connection -> a -> IO ()
    -- asks the other side to close the connection, for a reason. Go on
    --  receiving until there's a CloseRequest, which is the answer.
    """  #361 (line in Coconut source)
    return _coconut_tail_call_of(sendCloseCode)(connection, 1000, x)  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendClose)  #356 (line in Coconut source)


@_coconut_tco  #365 (line in Coconut source)
def sendCloseCode(connection: Connection, code: int, x: T.Any) -> IO[Unit]:  #365 (line in Coconut source)
    """
    sendCloseCode :: WebSocketsData a => Connection -> Word16 -> a -> IO ()
    """  #368 (line in Coconut source)
    return _coconut_tail_call_of(send)(connection, Control(Close(code, toLazyByteString(x))))  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendCloseCode)  #365 (line in Coconut source)


@_coconut_tco  #372 (line in Coconut source)
def sendPing(connection: Connection, x: T.Any) -> IO[Unit]:  #372 (line in Coconut source)
    """
    sendPing :: WebSocketsData a => Connection -> a -> IO ()
    """  #375 (line in Coconut source)
    return _coconut_tail_call_of(send)(connection, Control(Ping(toLazyByteString(x))))  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendPing)  #372 (line in Coconut source)


@_coconut_tco  #379 (line in Coconut source)
def sendPong(connection: Connection, x: T.Any) -> IO[Unit]:  #379 (line in Coconut source)
    """
    sendPong :: WebSocketsData a => Connection -> a -> IO ()
    """  #382 (line in Coconut source)
    return _coconut_tail_call_of(send)(connection, Control(Pong(toLazyByteString(x))))  #383 (line in Coconut source)


# Pings, which keep whatever's between the two sides from closing a connection that's quiet:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendPong)  #379 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #389 (line in Coconut source)

@_coconut_tco  #389 (line in Coconut source)
def withPingThread(connection: Connection, seconds: int, action: IO[T.Any], app: IO[_coconut_typevar_A_2]) -> IO[_coconut_typevar_A_2]:  #389 (line in Coconut source)
    """
    withPingThread :: Connection -> Int -> IO () -> IO a -> IO a
    -- sends a ping every so many seconds, and does the action after each,
    --  for as long as the application runs
    """  #394 (line in Coconut source)
    return _coconut_tail_call_of(withAsync)(pingThread(connection, seconds, action), const(app))  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withPingThread)  #389 (line in Coconut source)


@_coconut_tco  #398 (line in Coconut source)
def forkPingThread(connection: Connection, seconds: int) -> IO[Unit]:  #398 (line in Coconut source)
    """
    forkPingThread :: Connection -> Int -> IO ()
    -- until the connection closes; withPingThread is better at stopping
    """  #402 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(forkIO(pingThread(connection, seconds, IO.__pure__(()))), IO.__pure__(()))  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forkPingThread)  #398 (line in Coconut source)


@_coconut_tco  #406 (line in Coconut source)
def pingThread(connection: Connection, seconds: int, action: IO[T.Any]) -> IO[Unit]:  #406 (line in Coconut source)
    """
    pingThread :: Connection -> Int -> IO () -> IO ()
    -- what the two above run in a thread, which ends once it can't send
    """  #410 (line in Coconut source)
    if seconds <= 0:  #411 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(())  #411 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(try_(_ping_from(connection, seconds, action, 1)), IO.__pure__(()))  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pingThread)  #406 (line in Coconut source)


@do  #414 (line in Coconut source)
async def _ping_from(connection: Connection, seconds: int, action: IO[T.Any], n: int) -> IO[Unit]:  #415 (line in Coconut source)
    await threadDelay(seconds * 1000000)  #416 (line in Coconut source)
    await sendPing(connection, str(n))  #417 (line in Coconut source)
    await action  #418 (line in Coconut source)
    return _ping_from(connection, seconds, action, n + 1)  #419 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ping_from)  #414 (line in Coconut source)


__all__ = [  #422 (line in Coconut source)
    "Connection",  #423 (line in Coconut source)
    "PendingConnection",  #424 (line in Coconut source)
    "AcceptRequest",  #425 (line in Coconut source)
    "defaultAcceptRequest",  #426 (line in Coconut source)
    "acceptRequest",  #427 (line in Coconut source)
    "RejectRequest",  #428 (line in Coconut source)
    "defaultRejectRequest",  #429 (line in Coconut source)
    "rejectRequestWith",  #430 (line in Coconut source)
    "rejectRequest",  #431 (line in Coconut source)
    "receive",  #432 (line in Coconut source)
    "receiveDataMessage",  #433 (line in Coconut source)
    "receiveData",  #434 (line in Coconut source)
    "send",  #435 (line in Coconut source)
    "sendDataMessage",  #436 (line in Coconut source)
    "sendDataMessages",  #437 (line in Coconut source)
    "sendTextData",  #438 (line in Coconut source)
    "sendTextDatas",  #439 (line in Coconut source)
    "sendBinaryData",  #440 (line in Coconut source)
    "sendBinaryDatas",  #441 (line in Coconut source)
    "sendClose",  #442 (line in Coconut source)
    "sendCloseCode",  #443 (line in Coconut source)
    "sendPing",  #444 (line in Coconut source)
    "sendPong",  #445 (line in Coconut source)
    "withPingThread",  #446 (line in Coconut source)
    "forkPingThread",  #447 (line in Coconut source)
    "pingThread",  #448 (line in Coconut source)
    "acceptRequestWith"]  #449 (line in Coconut source)
