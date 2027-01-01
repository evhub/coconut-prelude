#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x45ec42c4

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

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
from prelude.Control.Concurrent import forkIO  #21 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #21 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #22 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #23 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #23 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #23 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryPutMVar  #23 (line in Coconut source)
from prelude.Control.Concurrent.MVar import withMVar  #23 (line in Coconut source)
from prelude.Control.Exception import throwIO  #30 (line in Coconut source)
from prelude.Control.Exception import try_  #30 (line in Coconut source)
from prelude.Control.Monad import foldM  #31 (line in Coconut source)
from prelude.Control.Monad import when  #31 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #32 (line in Coconut source)
from prelude.Data.IORef import IORef  #33 (line in Coconut source)
from prelude.Data.IORef import newIORef  #33 (line in Coconut source)
from prelude.Data.IORef import readIORef  #33 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #33 (line in Coconut source)
from prelude.Network.WebSockets.Connection.Options import ConnectionOptions  #34 (line in Coconut source)
from prelude.Network.WebSockets.Connection.Options import NoCompression  #34 (line in Coconut source)
from prelude.Network.WebSockets.Connection.Options import PermessageDeflateCompression  #34 (line in Coconut source)
from prelude.Network.WebSockets.Extensions import Extension  #39 (line in Coconut source)
from prelude.Network.WebSockets.Extensions.Description import ExtensionDescriptions  #40 (line in Coconut source)
from prelude.Network.WebSockets.Extensions.Description import parseExtensionDescriptions  #40 (line in Coconut source)
from prelude.Network.WebSockets.Extensions.PermessageDeflate import negotiateDeflate  #44 (line in Coconut source)
from prelude.Network.WebSockets.Extensions.StrictUnicode import strictUnicode  #45 (line in Coconut source)
from prelude.Network.WebSockets.Http import Headers  #46 (line in Coconut source)
from prelude.Network.WebSockets.Http import MalformedRequest  #46 (line in Coconut source)
from prelude.Network.WebSockets.Http import NotSupported  #46 (line in Coconut source)
from prelude.Network.WebSockets.Http import RequestHead  #46 (line in Coconut source)
from prelude.Network.WebSockets.Http import Response  #46 (line in Coconut source)
from prelude.Network.WebSockets.Http import ResponseHead  #46 (line in Coconut source)
from prelude.Network.WebSockets.Http import encodeResponse  #46 (line in Coconut source)
from prelude.Network.WebSockets.Http import getRequestSecWebSocketVersion  #46 (line in Coconut source)
from prelude.Network.WebSockets.Http import response400  #46 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13 import decodeMessages  #57 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13 import encodeMessages  #57 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13 import finishRequest  #57 (line in Coconut source)
from prelude.Network.WebSockets.Hybi13 import headerVersions  #57 (line in Coconut source)
from prelude.Network.WebSockets.Stream import Stream  #63 (line in Coconut source)
from prelude.Network.WebSockets.Stream import write  #63 (line in Coconut source)
from prelude.Network.WebSockets.Types import Binary  #64 (line in Coconut source)
from prelude.Network.WebSockets.Types import Close  #64 (line in Coconut source)
from prelude.Network.WebSockets.Types import CloseRequest  #64 (line in Coconut source)
from prelude.Network.WebSockets.Types import ConnectionClosed  #64 (line in Coconut source)
from prelude.Network.WebSockets.Types import ConnectionType  #64 (line in Coconut source)
from prelude.Network.WebSockets.Types import Control  #64 (line in Coconut source)
from prelude.Network.WebSockets.Types import ControlMessage  #64 (line in Coconut source)
from prelude.Network.WebSockets.Types import Data  #64 (line in Coconut source)
from prelude.Network.WebSockets.Types import DataMessage  #64 (line in Coconut source)
from prelude.Network.WebSockets.Types import Message  #64 (line in Coconut source)
from prelude.Network.WebSockets.Types import Ping  #64 (line in Coconut source)
from prelude.Network.WebSockets.Types import Pong  #64 (line in Coconut source)
from prelude.Network.WebSockets.Types import ServerConnection  #64 (line in Coconut source)
from prelude.Network.WebSockets.Types import Text  #64 (line in Coconut source)
from prelude.Network.WebSockets.Types import fromDataMessage  #64 (line in Coconut source)
from prelude.Network.WebSockets.Types import toLazyByteString  #64 (line in Coconut source)
from prelude.Data.List import lookup  #82 (line in Coconut source)


class Connection(_coconut.NamedTuple("Connection", [("connectionOptions", 'ConnectionOptions'), ("connectionType", 'ConnectionType'), ("connectionHeartbeat", 'MVar[Unit]'), ("connectionParse", 'IO[Maybe[Message]]'), ("connectionWrite", '_coconut.typing.Callable[[_coconut.typing.Sequence[Message]], IO[Unit]]'), ("connectionSentClose", 'IORef[bool]')])):  #85 (line in Coconut source)
    """
    data Connection
    -- an open WebSocket. One thread can receive while others send; what
    --  several threads send at once is sent one after another.
    """  #97 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('connectionOptions', 'connectionType', 'connectionHeartbeat', 'connectionParse', 'connectionWrite', 'connectionSentClose')  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        connectionOptions: ConnectionOptions  #85 (line in Coconut source)
        connectionType: ConnectionType  #85 (line in Coconut source)
        connectionHeartbeat: MVar[Unit]  #85 (line in Coconut source)
        connectionParse: IO[Maybe[Message]]  #85 (line in Coconut source)
        connectionWrite: _coconut.typing.Callable[[_coconut.typing.Sequence[Message]], IO[Unit]]  #85 (line in Coconut source)
        connectionSentClose: IORef[bool]  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (connectionOptions, connectionType, connectionHeartbeat, connectionParse, connectionWrite, connectionSentClose,) = _coconut.data_field_getters(6)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)

    def __repr__(self) -> str:  #98 (line in Coconut source)
        return f"<Connection {self.connectionType!r}>"  #98 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('connectionOptions', 'connectionType', 'connectionHeartbeat', 'connectionParse', 'connectionWrite', 'connectionSentClose'))  #98 (line in Coconut source)

class PendingConnection(_coconut.NamedTuple("PendingConnection", [("pendingOptions", 'ConnectionOptions'), ("pendingRequest", 'RequestHead'), ("pendingOnAccept", '_coconut.typing.Callable[[Connection], IO[T.Any]]'), ("pendingStream", 'Stream')])):  #101 (line in Coconut source)
    """
    data PendingConnection = PendingConnection {pendingOptions :: ConnectionOptions, pendingRequest :: RequestHead, pendingOnAccept :: Connection -> IO (), pendingStream :: Stream}
    -- a client that has asked for a WebSocket, to accept or reject
    """  #110 (line in Coconut source)
    __slots__ = ()  #101 (line in Coconut source)
    _coconut_is_data = True  #101 (line in Coconut source)
    __match_args__ = ('pendingOptions', 'pendingRequest', 'pendingOnAccept', 'pendingStream')  #101 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #101 (line in Coconut source)
    def __eq__(self, other):  #101 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #101 (line in Coconut source)
    def __hash__(self):  #101 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #101 (line in Coconut source)
    if not TYPE_CHECKING:  #101 (line in Coconut source)
        pendingOptions: ConnectionOptions  #101 (line in Coconut source)
        pendingRequest: RequestHead  #101 (line in Coconut source)
        pendingOnAccept: _coconut.typing.Callable[[Connection], IO[T.Any]]  #101 (line in Coconut source)
        pendingStream: Stream  #101 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #101 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #101 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #101 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #101 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pendingOptions, pendingRequest, pendingOnAccept, pendingStream,) = _coconut.data_field_getters(4)  #101 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #101 (line in Coconut source)

    def __repr__(self) -> str:  #111 (line in Coconut source)
        return f"<PendingConnection {self.pendingRequest!r}>"  #111 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pendingOptions', 'pendingRequest', 'pendingOnAccept', 'pendingStream'))  #111 (line in Coconut source)

@do  #114 (line in Coconut source)
@_coconut_lazy_annotated  #115 (line in Coconut source)
async def _connection(  #115 (line in Coconut source)
    side: ConnectionType,  #116 (line in Coconut source)
    options: ConnectionOptions,  #117 (line in Coconut source)
    extensions: _coconut.typing.Sequence[Extension],  #118 (line in Coconut source)
    stream: Stream  #119 (line in Coconut source)
    ) -> IO[Connection]:  #120 (line in Coconut source)
    """A connection over a stream, once both sides have agreed to it."""  #121 (line in Coconut source)
    read = await decodeMessages(  #122 (line in Coconut source)
        options.connectionFramePayloadSizeLimit,  #123 (line in Coconut source)
        options.connectionMessageDataSizeLimit,  #124 (line in Coconut source)
        stream)  #125 (line in Coconut source)
    reading = await foldM(  #127 (line in Coconut source)
        lambda action, extension: extension.extParse(action), read, extensions)  #128 (line in Coconut source)
    writing = await foldM(  #130 (line in Coconut source)
        lambda action, extension: extension.extWrite(action),  #131 (line in Coconut source)
        encodeMessages(side, stream),  #132 (line in Coconut source)
        extensions)  #133 (line in Coconut source)
    # (a message has to be compressed in the same order as it's sent, so nothing else can come in between)
    turn: MVar[Unit] = await newMVar(())  #136 (line in Coconut source)
    heartbeat: MVar[Unit] = await newEmptyMVar  #137 (line in Coconut source)
    sent_close = await newIORef(False)  #138 (line in Coconut source)
    return IO.__pure__(Connection(  #139 (line in Coconut source)
        options,  #140 (line in Coconut source)
        side,  #141 (line in Coconut source)
        heartbeat,  #142 (line in Coconut source)
        reading,  #143 (line in Coconut source)
        lambda messages: withMVar(turn, const(writing(messages))),  #144 (line in Coconut source)
        sent_close))  #145 (line in Coconut source)


# Opening one:



class AcceptRequest(_coconut.NamedTuple("AcceptRequest", [("acceptSubprotocol", 'Maybe[bytes]'), ("acceptHeaders", 'Headers')])):  #152 (line in Coconut source)
    """
    data AcceptRequest = AcceptRequest {acceptSubprotocol :: Maybe ByteString, acceptHeaders :: Headers}
    -- which of the protocols that the client asked for to use
    --  (see getRequestSubprotocols), and more headers to answer with
    """  #160 (line in Coconut source)


    #: defaultAcceptRequest :: AcceptRequest
    __slots__ = ()  #152 (line in Coconut source)
    _coconut_is_data = True  #152 (line in Coconut source)
    __match_args__ = ('acceptSubprotocol', 'acceptHeaders')  #152 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #152 (line in Coconut source)
    def __eq__(self, other):  #152 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #152 (line in Coconut source)
    def __hash__(self):  #152 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #152 (line in Coconut source)
    if not TYPE_CHECKING:  #152 (line in Coconut source)
        acceptSubprotocol: Maybe[bytes]  #152 (line in Coconut source)
        acceptHeaders: Headers  #152 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #152 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #152 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #152 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #152 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #152 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (acceptSubprotocol, acceptHeaders,) = _coconut.data_field_getters(2)  #152 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #152 (line in Coconut source)
    def __new__(cls,  #152 (line in Coconut source)
        acceptSubprotocol: Maybe[bytes]=nothing,  #153 (line in Coconut source)
        acceptHeaders: Headers=()):  #154 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (acceptSubprotocol, acceptHeaders))  #152 (line in Coconut source)
    if not TYPE_CHECKING:  #152 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #152 (line in Coconut source)
        _field_defaults = {"acceptSubprotocol": __new__.__defaults__[0], "acceptHeaders": __new__.__defaults__[1]}  #152 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('acceptSubprotocol', 'acceptHeaders'))  #152 (line in Coconut source)

defaultAcceptRequest: AcceptRequest = AcceptRequest()  #164 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #164 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def _respond(pending: PendingConnection, response: Response) -> IO[Unit]:  #167 (line in Coconut source)
    return _coconut_tail_call_of(write)(pending.pendingStream, encodeResponse(response))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_respond)  #167 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def acceptRequest(pending: PendingConnection) -> IO[Connection]:  #171 (line in Coconut source)
    """
    acceptRequest :: PendingConnection -> IO Connection
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(acceptRequestWith)(pending, defaultAcceptRequest)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(acceptRequest)  #171 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def _requested_extensions(  #178 (line in Coconut source)
    request: RequestHead  #179 (line in Coconut source)
    ) -> Either[Exception, ExtensionDescriptions]:  #180 (line in Coconut source)
    _coconut_case_match_to_0 = lookup(mk(b"Sec-WebSocket-Extensions"), request.requestHeaders)  #181 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #182 (line in Coconut source)
    if TYPE_CHECKING:  #182 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #182 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #182 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #182 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #182 (line in Coconut source)
            _coconut_case_match_check_0 = True  #182 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #182 (line in Coconut source)
        return _coconut_tail_call_of(Right)([])  #182 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #183 (line in Coconut source)
        if TYPE_CHECKING:  #183 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #183 (line in Coconut source)
            _coconut_match_set_name_header = _coconut.unmatched  #183 (line in Coconut source)
            header = _coconut.unmatched  #183 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #183 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #183 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #183 (line in Coconut source)
                _coconut_match_set_name_header = _coconut_match_temp_1[0]  #183 (line in Coconut source)
                _coconut_case_match_check_0 = True  #183 (line in Coconut source)
        if _coconut_case_match_check_0:  #183 (line in Coconut source)
            header = _coconut_match_set_name_header  #183 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #183 (line in Coconut source)
            return _coconut_tail_call_of(_requested)(request, parseExtensionDescriptions(header))  #183 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #181 (line in Coconut source)
        if TYPE_CHECKING:  #181 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #181 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #181 (line in Coconut source)
                _coconut.match_already_handled()  #181 (line in Coconut source)
            else:  #181 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #181 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #181 (line in Coconut source)

    raise _coconut_MatchError('match lookup(mk(b"Sec-WebSocket-Extensions"), request.requestHeaders):', _coconut_case_match_to_0)  #181 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_requested_extensions)  #178 (line in Coconut source)


if TYPE_CHECKING:  #186 (line in Coconut source)
    @_coconut_tco  #186 (line in Coconut source)
    def _requested(request: RequestHead, parsed: Either[str, ExtensionDescriptions]) -> Either[Exception, ExtensionDescriptions]:  #186 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #186 (line in Coconut source)
            if _coconut.isinstance(parsed, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(parsed, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #186 (line in Coconut source)
                pass  #186 (line in Coconut source)
            else:  #186 (line in Coconut source)
                _coconut.match_must_be_total(parsed)  #186 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #191 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #192 (line in Coconut source)
        if _coconut.isinstance(parsed, Right):  #191 (line in Coconut source)
            offers = _coconut.data_fields_tuple(_coconut.fields_of(Right)(parsed))[0]  #191 (line in Coconut source)
            return Right(offers)  #191 (line in Coconut source)
        if _coconut.isinstance(parsed, Left):  #192 (line in Coconut source)
            err = _coconut.data_fields_tuple(_coconut.fields_of(Left)(parsed))[0]  #192 (line in Coconut source)
            return Left(  #192 (line in Coconut source)
                MalformedRequest(request, f"Malformed Sec-WebSockets-Extensions: {err}"))  #193 (line in Coconut source)


        raise _coconut.NotImplementedError  #186 (line in Coconut source)
else:  #186 (line in Coconut source)
    @_coconut_tco  #186 (line in Coconut source)
    @_coconut_match_params('2 request, parsed', {"request": 'RequestHead', "parsed": 'Either[str, ExtensionDescriptions]', "return": 'Either[Exception, ExtensionDescriptions]'})  #186 (line in Coconut source)
    def _requested(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #186 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #186 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #186 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #186 (line in Coconut source)
        if not _coconut_match_check_0:  #191 (line in Coconut source)
            if _coconut_match_args_len == 2:  #191 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #191 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #191 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #191 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #191 (line in Coconut source)
                        _coconut_match_set_name_offers = _coconut_match_temp_3[0]  #191 (line in Coconut source)
                        if not _coconut_match_kwargs:  #191 (line in Coconut source)
                            _coconut_match_check_0 = True  #191 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #191 (line in Coconut source)
                        _coconut_match_check_0 = None  #191 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Right, 'Right', 1, ())  #191 (line in Coconut source)
            if _coconut_match_check_0:  #191 (line in Coconut source)
                offers = _coconut_match_set_name_offers  #191 (line in Coconut source)

                return _coconut_tail_call_of(Right)(offers)  #191 (line in Coconut source)

        if not _coconut_match_check_0:  #192 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("request" not in _coconut_match_kwargs):  #192 (line in Coconut source)
                _coconut_match_set_name_request = _coconut_match_args[0]  #192 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #192 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #192 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Left, 'Left', 1)  # type: _coconut_matched_fields  #192 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #192 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_5[0]  #192 (line in Coconut source)
                        if not _coconut_match_kwargs:  #192 (line in Coconut source)
                            _coconut_match_check_0 = True  #192 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #192 (line in Coconut source)
                        _coconut_match_check_0 = None  #192 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Left, 'Left', 1, ())  #192 (line in Coconut source)
            if _coconut_match_check_0:  #192 (line in Coconut source)
                request = _coconut_match_set_name_request  #192 (line in Coconut source)
                err = _coconut_match_set_name_err  #192 (line in Coconut source)

                return _coconut_tail_call_of(Left)(  #192 (line in Coconut source)
                    MalformedRequest(request, f"Malformed Sec-WebSockets-Extensions: {err}"))  #193 (line in Coconut source)



        if not _coconut_match_check_0:  #186 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _requested', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #186 (line in Coconut source)




@do  #197 (line in Coconut source)
@_coconut_lazy_annotated  #198 (line in Coconut source)
async def acceptRequestWith(  #198 (line in Coconut source)
    pending: PendingConnection,  #199 (line in Coconut source)
    accept: AcceptRequest  #200 (line in Coconut source)
    ) -> IO[Connection]:  #201 (line in Coconut source)
    """
    acceptRequestWith :: PendingConnection -> AcceptRequest -> IO Connection
    """  #204 (line in Coconut source)
    options, request = pending.pendingOptions, pending.pendingRequest  #205 (line in Coconut source)
    if maybe(  #206 (line in Coconut source)
        False,  #207 (line in Coconut source)
        lambda version: version not in headerVersions,  #208 (line in Coconut source)
        getRequestSecWebSocketVersion(request)):  #209 (line in Coconut source)
        versions = (mk(b"Sec-WebSocket-Version"), b", ".join(headerVersions))  #211 (line in Coconut source)
        return (seqM)(_respond(pending, response400([versions,], b"")), throwIO(  #212 (line in Coconut source)
            NotSupported()))  #213 (line in Coconut source)
    offers = await _or_throw(_requested_extensions(request))  #215 (line in Coconut source)
    deflate = await _agreed(pending, offers)  #216 (line in Coconut source)
    extensions = [  #217 (line in Coconut source)
        *deflate, *([strictUnicode,] if options.connectionStrictUnicode else [])]  #218 (line in Coconut source)
    protocol = maybe(  #220 (line in Coconut source)
        [], lambda name: [(mk(b"Sec-WebSocket-Protocol"), name),], accept.acceptSubprotocol)  #221 (line in Coconut source)
    headers = [  #223 (line in Coconut source)
        *protocol,  #224 (line in Coconut source)
        *accept.acceptHeaders,  #225 (line in Coconut source)
        *(header for extension in extensions for header in extension.extHeaders)]  #226 (line in Coconut source)
    response = await IO(lambda: finishRequest(request, headers))  #228 (line in Coconut source)
    await _respond(pending, response)  #229 (line in Coconut source)
    connection = await _connection(  #230 (line in Coconut source)
        ServerConnection(), options, extensions, pending.pendingStream)  #231 (line in Coconut source)
    await pending.pendingOnAccept(connection)  #233 (line in Coconut source)
    return IO.__pure__(connection)  #234 (line in Coconut source)



if TYPE_CHECKING:  #237 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #237 (line in Coconut source)
    @_coconut_tco  #237 (line in Coconut source)
    def _or_throw(result: Either[Exception, _coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #237 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #237 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #237 (line in Coconut source)
                pass  #237 (line in Coconut source)
            else:  #237 (line in Coconut source)
                _coconut.match_must_be_total(result)  #237 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #239 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #240 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #239 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #239 (line in Coconut source)
            return IO.__pure__(x)  #239 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #240 (line in Coconut source)
            err = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #240 (line in Coconut source)
            return throwIO(err)  #240 (line in Coconut source)


        raise _coconut.NotImplementedError  #237 (line in Coconut source)
else:  #237 (line in Coconut source)
    @_coconut_tco  #237 (line in Coconut source)
    @_coconut_match_params('1 result')  #237 (line in Coconut source)
    def _or_throw(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #237 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #237 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #237 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #237 (line in Coconut source)
        if not _coconut_match_check_1:  #239 (line in Coconut source)
            if _coconut_match_args_len == 1:  #239 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #239 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #239 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Right, 'Right', 1)  # type: _coconut_matched_fields  #239 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #239 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7[0]  #239 (line in Coconut source)
                        if not _coconut_match_kwargs:  #239 (line in Coconut source)
                            _coconut_match_check_1 = True  #239 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #239 (line in Coconut source)
                        _coconut_match_check_1 = None  #239 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, Right, 'Right', 1, ())  #239 (line in Coconut source)
            if _coconut_match_check_1:  #239 (line in Coconut source)
                x = _coconut_match_set_name_x  #239 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(x)  #239 (line in Coconut source)

        if not _coconut_match_check_1:  #240 (line in Coconut source)
            if _coconut_match_args_len == 1:  #240 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #240 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #240 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Left, 'Left', 1)  # type: _coconut_matched_fields  #240 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #240 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_9[0]  #240 (line in Coconut source)
                        if not _coconut_match_kwargs:  #240 (line in Coconut source)
                            _coconut_match_check_1 = True  #240 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #240 (line in Coconut source)
                        _coconut_match_check_1 = None  #240 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, Left, 'Left', 1, ())  #240 (line in Coconut source)
            if _coconut_match_check_1:  #240 (line in Coconut source)
                err = _coconut_match_set_name_err  #240 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(err)  #240 (line in Coconut source)



        if not _coconut_match_check_1:  #237 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _or_throw[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #237 (line in Coconut source)




@_coconut_tco  #243 (line in Coconut source)
def _agreed(  #243 (line in Coconut source)
    pending: PendingConnection,  #244 (line in Coconut source)
    offers: ExtensionDescriptions  #245 (line in Coconut source)
    ) -> IO[T.List[Extension]]:  #246 (line in Coconut source)
    _coconut_case_match_to_1 = pending.pendingOptions.connectionCompressionOptions  #247 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #248 (line in Coconut source)
    if TYPE_CHECKING:  #248 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #248 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, NoCompression if TYPE_CHECKING or _coconut_type(NoCompression) is _coconut_type else _coconut_checkable(NoCompression)):  #248 (line in Coconut source)
        _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_1, NoCompression, 'NoCompression', 0)  # type: _coconut_matched_fields  #248 (line in Coconut source)
        if _coconut_match_temp_10 is not None:  #248 (line in Coconut source)
            _coconut_case_match_check_1 = True  #248 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #248 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)([])  #248 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #249 (line in Coconut source)
        if TYPE_CHECKING:  #249 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #249 (line in Coconut source)
            _coconut_match_set_name_ours = _coconut.unmatched  #249 (line in Coconut source)
            ours = _coconut.unmatched  #249 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, PermessageDeflateCompression if TYPE_CHECKING or _coconut_type(PermessageDeflateCompression) is _coconut_type else _coconut_checkable(PermessageDeflateCompression)):  #249 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_1, PermessageDeflateCompression, 'PermessageDeflateCompression', 1)  # type: _coconut_matched_fields  #249 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #249 (line in Coconut source)
                _coconut_match_set_name_ours = _coconut_match_temp_11[0]  #249 (line in Coconut source)
                _coconut_case_match_check_1 = True  #249 (line in Coconut source)
        if _coconut_case_match_check_1:  #249 (line in Coconut source)
            ours = _coconut_match_set_name_ours  #249 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #249 (line in Coconut source)
            return _coconut_tail_call_of(_agreed_or_reject)(  #250 (line in Coconut source)
                pending,  #251 (line in Coconut source)
                negotiateDeflate(  #252 (line in Coconut source)
                    pending.pendingOptions.connectionMessageDataSizeLimit,  #253 (line in Coconut source)
                    Just(ours),  #254 (line in Coconut source)
                    offers))  #255 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #247 (line in Coconut source)
        if TYPE_CHECKING:  #247 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #247 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(NoCompression, 0)[0] or NoCompression) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(PermessageDeflateCompression, 1)[0] or PermessageDeflateCompression):  #247 (line in Coconut source)
                _coconut.match_already_handled()  #247 (line in Coconut source)
            else:  #247 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #247 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #247 (line in Coconut source)

    raise _coconut_MatchError('match pending.pendingOptions.connectionCompressionOptions:', _coconut_case_match_to_1)  #247 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_agreed)  #243 (line in Coconut source)


if TYPE_CHECKING:  #260 (line in Coconut source)
    @_coconut_tco  #260 (line in Coconut source)
    def _agreed_or_reject(pending: PendingConnection, negotiated: Either[str, Extension]) -> IO[T.List[Extension]]:  #260 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #260 (line in Coconut source)
            if _coconut.isinstance(negotiated, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(negotiated, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #260 (line in Coconut source)
                pass  #260 (line in Coconut source)
            else:  #260 (line in Coconut source)
                _coconut.match_must_be_total(negotiated)  #260 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #265 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #266 (line in Coconut source)
        if _coconut.isinstance(negotiated, Right):  #265 (line in Coconut source)
            extension = _coconut.data_fields_tuple(_coconut.fields_of(Right)(negotiated))[0]  #265 (line in Coconut source)
            return IO.__pure__([extension,])  #265 (line in Coconut source)
        if _coconut.isinstance(negotiated, Left):  #266 (line in Coconut source)
            err = _coconut.data_fields_tuple(_coconut.fields_of(Left)(negotiated))[0]  #266 (line in Coconut source)
            return (seqM)(rejectRequestWith(pending, defaultRejectRequest._replace(rejectMessage=err.encode())), throwIO(  #267 (line in Coconut source)
                NotSupported()))  #268 (line in Coconut source)


        raise _coconut.NotImplementedError  #260 (line in Coconut source)
else:  #260 (line in Coconut source)
    @_coconut_tco  #260 (line in Coconut source)
    @_coconut_match_params('2 pending, negotiated', {"pending": 'PendingConnection', "negotiated": 'Either[str, Extension]', "return": 'IO[T.List[Extension]]'})  #260 (line in Coconut source)
    def _agreed_or_reject(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #260 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #260 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #260 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #260 (line in Coconut source)
        if not _coconut_match_check_2:  #265 (line in Coconut source)
            if _coconut_match_args_len == 2:  #265 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #265 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #265 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Right, 'Right', 1)  # type: _coconut_matched_fields  #265 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #265 (line in Coconut source)
                        _coconut_match_set_name_extension = _coconut_match_temp_13[0]  #265 (line in Coconut source)
                        if not _coconut_match_kwargs:  #265 (line in Coconut source)
                            _coconut_match_check_2 = True  #265 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #265 (line in Coconut source)
                        _coconut_match_check_2 = None  #265 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_12, Right, 'Right', 1, ())  #265 (line in Coconut source)
            if _coconut_match_check_2:  #265 (line in Coconut source)
                extension = _coconut_match_set_name_extension  #265 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)([extension,])  #265 (line in Coconut source)

        if not _coconut_match_check_2:  #266 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pending" not in _coconut_match_kwargs):  #266 (line in Coconut source)
                _coconut_match_set_name_pending = _coconut_match_args[0]  #266 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #266 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #266 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Left, 'Left', 1)  # type: _coconut_matched_fields  #266 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #266 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_15[0]  #266 (line in Coconut source)
                        if not _coconut_match_kwargs:  #266 (line in Coconut source)
                            _coconut_match_check_2 = True  #266 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #266 (line in Coconut source)
                        _coconut_match_check_2 = None  #266 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_14, Left, 'Left', 1, ())  #266 (line in Coconut source)
            if _coconut_match_check_2:  #266 (line in Coconut source)
                pending = _coconut_match_set_name_pending  #266 (line in Coconut source)
                err = _coconut_match_set_name_err  #266 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(rejectRequestWith(pending, defaultRejectRequest._replace(rejectMessage=err.encode())), throwIO(  #267 (line in Coconut source)
                    NotSupported()))  #268 (line in Coconut source)



        if not _coconut_match_check_2:  #260 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _agreed_or_reject', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #260 (line in Coconut source)




class RejectRequest(_coconut.NamedTuple("RejectRequest", [("rejectCode", 'int'), ("rejectMessage", 'bytes'), ("rejectHeaders", 'Headers'), ("rejectBody", 'bytes')])):  #272 (line in Coconut source)
    """
    data RejectRequest = RejectRequest {rejectCode :: Int, rejectMessage :: ByteString, rejectHeaders :: Headers, rejectBody :: ByteString}
    """  #280 (line in Coconut source)


    #: defaultRejectRequest :: RejectRequest
    __slots__ = ()  #272 (line in Coconut source)
    _coconut_is_data = True  #272 (line in Coconut source)
    __match_args__ = ('rejectCode', 'rejectMessage', 'rejectHeaders', 'rejectBody')  #272 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #272 (line in Coconut source)
    def __eq__(self, other):  #272 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #272 (line in Coconut source)
    def __hash__(self):  #272 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #272 (line in Coconut source)
    if not TYPE_CHECKING:  #272 (line in Coconut source)
        rejectCode: int  #272 (line in Coconut source)
        rejectMessage: bytes  #272 (line in Coconut source)
        rejectHeaders: Headers  #272 (line in Coconut source)
        rejectBody: bytes  #272 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #272 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #272 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #272 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #272 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #272 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rejectCode, rejectMessage, rejectHeaders, rejectBody,) = _coconut.data_field_getters(4)  #272 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #272 (line in Coconut source)
    def __new__(cls,  #272 (line in Coconut source)
        rejectCode: int=400,  #273 (line in Coconut source)
        rejectMessage: bytes=b"Bad Request",  #274 (line in Coconut source)
        rejectHeaders: Headers=(),  #275 (line in Coconut source)
        rejectBody: bytes=b""):  #276 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (rejectCode, rejectMessage, rejectHeaders, rejectBody))  #272 (line in Coconut source)
    if not TYPE_CHECKING:  #272 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #272 (line in Coconut source)
        _field_defaults = {"rejectCode": __new__.__defaults__[0], "rejectMessage": __new__.__defaults__[1], "rejectHeaders": __new__.__defaults__[2], "rejectBody": __new__.__defaults__[3]}  #272 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rejectCode', 'rejectMessage', 'rejectHeaders', 'rejectBody'))  #272 (line in Coconut source)

defaultRejectRequest: RejectRequest = RejectRequest()  #284 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #284 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def rejectRequestWith(pending: PendingConnection, reject: RejectRequest) -> IO[Unit]:  #287 (line in Coconut source)
    """
    rejectRequestWith :: PendingConnection -> RejectRequest -> IO ()
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(_respond)(  #291 (line in Coconut source)
        pending,  #292 (line in Coconut source)
        Response(  #293 (line in Coconut source)
            ResponseHead(reject.rejectCode, reject.rejectMessage, reject.rejectHeaders),  #294 (line in Coconut source)
            reject.rejectBody))  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rejectRequestWith)  #287 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def rejectRequest(pending: PendingConnection, body: bytes) -> IO[Unit]:  #300 (line in Coconut source)
    """
    rejectRequest :: PendingConnection -> ByteString -> IO ()
    """  #303 (line in Coconut source)
    return _coconut_tail_call_of(rejectRequestWith)(pending, defaultRejectRequest._replace(rejectBody=body))  #304 (line in Coconut source)


# Receiving:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rejectRequest)  #300 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def receive(connection: Connection) -> IO[Message]:  #310 (line in Coconut source)
    """
    receive :: Connection -> IO Message
    -- the next message of any kind, without answering it if it's a ping
    """  #314 (line in Coconut source)
    return _coconut_tail_call_of((bind))(connection.connectionParse, _coconut_partial(maybe, throwIO(ConnectionClosed()), IO.__pure__))  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(receive)  #310 (line in Coconut source)


@_coconut_tco  #318 (line in Coconut source)
def receiveDataMessage(connection: Connection) -> IO[DataMessage]:  #318 (line in Coconut source)
    """
    receiveDataMessage :: Connection -> IO DataMessage
    -- the next Text or Binary. This answers pings, and answers a Close and
    --  then throws a CloseRequest, so it's what keeps a connection going:
    --  a connection that's only sent on should still have a thread that
    --  receives.
    """  #325 (line in Coconut source)
    return _coconut_tail_call_of((bind))(receive(connection), _coconut_partial(_on_message, connection))  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(receiveDataMessage)  #318 (line in Coconut source)


if TYPE_CHECKING:  #329 (line in Coconut source)
    @_coconut_tco  #329 (line in Coconut source)
    def _on_message(connection: Connection, message: Message) -> IO[DataMessage]:  #329 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #329 (line in Coconut source)
            if _coconut.isinstance(message, _coconut.unhandled_data_type(Data, 4)[0] or Data) or _coconut.isinstance(message, _coconut.unhandled_data_type(Control, 1)[0] or Control):  #329 (line in Coconut source)
                pass  #329 (line in Coconut source)
            else:  #329 (line in Coconut source)
                _coconut.match_must_be_total(message)  #329 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Data, 'Data', 4)  # type: _coconut_matched_fields  #331 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Control, 'Control', 1)  # type: _coconut_matched_fields  #332 (line in Coconut source)
        if _coconut.isinstance(message, Data):  #331 (line in Coconut source)
            _coconut_case_message_0 = _coconut.data_fields_tuple(_coconut.fields_of(Data)(message))[0]  #331 (line in Coconut source)
            return IO.__pure__(_coconut_case_message_0)  #331 (line in Coconut source)
        if _coconut.isinstance(message, Control):  #332 (line in Coconut source)
            _coconut_case_message_1 = _coconut.data_fields_tuple(_coconut.fields_of(Control)(message))[0]  #332 (line in Coconut source)
            return _on_control(connection, _coconut_case_message_1)  #332 (line in Coconut source)


        raise _coconut.NotImplementedError  #329 (line in Coconut source)
else:  #329 (line in Coconut source)
    @_coconut_tco  #329 (line in Coconut source)
    @_coconut_match_params('2 connection, message', {"connection": 'Connection', "message": 'Message', "return": 'IO[DataMessage]'})  #329 (line in Coconut source)
    def _on_message(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #329 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #329 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #329 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #329 (line in Coconut source)
        if not _coconut_match_check_3:  #331 (line in Coconut source)
            if _coconut_match_args_len == 2:  #331 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #331 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Data if TYPE_CHECKING or _coconut_type(Data) is _coconut_type else _coconut_checkable(Data)):  #331 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Data, 'Data', 4)  # type: _coconut_matched_fields  #331 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #331 (line in Coconut source)
                        _coconut_match_set_name_message = _coconut_match_temp_17[0]  #331 (line in Coconut source)
                        if not _coconut_match_kwargs:  #331 (line in Coconut source)
                            _coconut_match_check_3 = True  #331 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #331 (line in Coconut source)
                        _coconut_match_check_3 = None  #331 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_16, Data, 'Data', 4, ())  #331 (line in Coconut source)
            if _coconut_match_check_3:  #331 (line in Coconut source)
                message = _coconut_match_set_name_message  #331 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(message)  #331 (line in Coconut source)

        if not _coconut_match_check_3:  #332 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("connection" not in _coconut_match_kwargs):  #332 (line in Coconut source)
                _coconut_match_set_name_connection = _coconut_match_args[0]  #332 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #332 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Control if TYPE_CHECKING or _coconut_type(Control) is _coconut_type else _coconut_checkable(Control)):  #332 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Control, 'Control', 1)  # type: _coconut_matched_fields  #332 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #332 (line in Coconut source)
                        _coconut_match_set_name_message = _coconut_match_temp_19[0]  #332 (line in Coconut source)
                        if not _coconut_match_kwargs:  #332 (line in Coconut source)
                            _coconut_match_check_3 = True  #332 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #332 (line in Coconut source)
                        _coconut_match_check_3 = None  #332 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_18, Control, 'Control', 1, ())  #332 (line in Coconut source)
            if _coconut_match_check_3:  #332 (line in Coconut source)
                connection = _coconut_match_set_name_connection  #332 (line in Coconut source)
                message = _coconut_match_set_name_message  #332 (line in Coconut source)

                return _coconut_tail_call_of(_on_control)(connection, message)  #332 (line in Coconut source)



        if not _coconut_match_check_3:  #329 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _on_message', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #329 (line in Coconut source)




if TYPE_CHECKING:  #335 (line in Coconut source)
    @_coconut_tco  #335 (line in Coconut source)
    def _on_control(connection: Connection, message: ControlMessage) -> IO[DataMessage]:  #335 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #335 (line in Coconut source)
            if _coconut.isinstance(message, _coconut.unhandled_data_type(Close, 2)[0] or Close) or _coconut.isinstance(message, _coconut.unhandled_data_type(Pong, 1)[0] or Pong) or _coconut.isinstance(message, _coconut.unhandled_data_type(Ping, 1)[0] or Ping):  #335 (line in Coconut source)
                pass  #335 (line in Coconut source)
            else:  #335 (line in Coconut source)
                _coconut.match_must_be_total(message)  #335 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Close, 'Close', 2)  # type: _coconut_matched_fields  #337 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Pong, 'Pong', 1)  # type: _coconut_matched_fields  #342 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Ping, 'Ping', 1)  # type: _coconut_matched_fields  #347 (line in Coconut source)
        if _coconut.isinstance(message, Close):  #337 (line in Coconut source)
            code = _coconut.data_fields_tuple(_coconut.fields_of(Close)(message))[0]  #337 (line in Coconut source)
            reason = _coconut.data_fields_tuple(_coconut.fields_of(Close)(message))[1]  #337 (line in Coconut source)
            _coconut_case_message_2 = message  #337 (line in Coconut source)
            return (bind)(readIORef(connection.connectionSentClose), (lambda sent:  #338 (line in Coconut source)
                ((seqM)(  #340 (line in Coconut source)
                when(not sent, send(connection, Control(_coconut_case_message_2))),  #339 (line in Coconut source)
                throwIO(CloseRequest(code, reason))))))  #340 (line in Coconut source)
        if _coconut.isinstance(message, Pong):  #342 (line in Coconut source)
            return ((seqM)(  #345 (line in Coconut source)
                (seqM)(  #344 (line in Coconut source)
                tryPutMVar(connection.connectionHeartbeat, ()),  #343 (line in Coconut source)
                connection.connectionOptions.connectionOnPong),  #344 (line in Coconut source)
                receiveDataMessage(connection)))  #345 (line in Coconut source)
        if _coconut.isinstance(message, Ping):  #347 (line in Coconut source)
            payload = _coconut.data_fields_tuple(_coconut.fields_of(Ping)(message))[0]  #347 (line in Coconut source)
            return (seqM)(send(connection, Control(Pong(payload))), receiveDataMessage(connection))  #348 (line in Coconut source)


        raise _coconut.NotImplementedError  #335 (line in Coconut source)
else:  #335 (line in Coconut source)
    @_coconut_tco  #335 (line in Coconut source)
    @_coconut_match_params('0 connection, message', {"connection": 'Connection', "message": 'ControlMessage', "return": 'IO[DataMessage]'})  #335 (line in Coconut source)
    def _on_control(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #335 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #335 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #335 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #335 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #335 (line in Coconut source)
        if not _coconut_match_check_4:  #337 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #337 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("connection" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("message" in _coconut_match_kwargs)):  #337 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("connection")  #337 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("message")  #337 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Close if TYPE_CHECKING or _coconut_type(Close) is _coconut_type else _coconut_checkable(Close)):  #337 (line in Coconut source)
                    _coconut_match_set_name_connection = _coconut_match_temp_20  #337 (line in Coconut source)
                    _coconut_match_set_name_message = _coconut_match_temp_21  #337 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Close, 'Close', 2)  # type: _coconut_matched_fields  #337 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #337 (line in Coconut source)
                        _coconut_match_set_name_code = _coconut_match_temp_22[0]  #337 (line in Coconut source)
                        _coconut_match_set_name_reason = _coconut_match_temp_22[1]  #337 (line in Coconut source)
                        if not _coconut_match_kwargs:  #337 (line in Coconut source)
                            _coconut_match_check_4 = True  #337 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #337 (line in Coconut source)
                        _coconut_match_check_4 = None  #337 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_21, Close, 'Close', 2, ())  #337 (line in Coconut source)
            if _coconut_match_check_4:  #337 (line in Coconut source)
                connection = _coconut_match_set_name_connection  #337 (line in Coconut source)
                message = _coconut_match_set_name_message  #337 (line in Coconut source)
                code = _coconut_match_set_name_code  #337 (line in Coconut source)
                reason = _coconut_match_set_name_reason  #337 (line in Coconut source)

                return _coconut_tail_call_of((bind))(readIORef(connection.connectionSentClose), (lambda sent:  #338 (line in Coconut source)
                    ((seqM)(  #340 (line in Coconut source)
                    when(not sent, send(connection, Control(message))),  #339 (line in Coconut source)
                    throwIO(CloseRequest(code, reason))))))  #340 (line in Coconut source)

        if not _coconut_match_check_4:  #342 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #342 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("connection" not in _coconut_match_kwargs):  #342 (line in Coconut source)
                _coconut_match_set_name_connection = _coconut_match_args[0]  #342 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #342 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Pong if TYPE_CHECKING or _coconut_type(Pong) is _coconut_type else _coconut_checkable(Pong)):  #342 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, Pong, 'Pong', 1)  # type: _coconut_matched_fields  #342 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #342 (line in Coconut source)
                        if not _coconut_match_kwargs:  #342 (line in Coconut source)
                            _coconut_match_check_4 = True  #342 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #342 (line in Coconut source)
                        _coconut_match_check_4 = None  #342 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_23, Pong, 'Pong', 1, ())  #342 (line in Coconut source)
            if _coconut_match_check_4:  #342 (line in Coconut source)
                connection = _coconut_match_set_name_connection  #342 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(  #345 (line in Coconut source)
                    (seqM)(  #344 (line in Coconut source)
                    tryPutMVar(connection.connectionHeartbeat, ()),  #343 (line in Coconut source)
                    connection.connectionOptions.connectionOnPong),  #344 (line in Coconut source)
                    receiveDataMessage(connection))  #345 (line in Coconut source)

        if not _coconut_match_check_4:  #347 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #347 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("connection" not in _coconut_match_kwargs):  #347 (line in Coconut source)
                _coconut_match_set_name_connection = _coconut_match_args[0]  #347 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1]  #347 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, Ping if TYPE_CHECKING or _coconut_type(Ping) is _coconut_type else _coconut_checkable(Ping)):  #347 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, Ping, 'Ping', 1)  # type: _coconut_matched_fields  #347 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #347 (line in Coconut source)
                        _coconut_match_set_name_payload = _coconut_match_temp_26[0]  #347 (line in Coconut source)
                        if not _coconut_match_kwargs:  #347 (line in Coconut source)
                            _coconut_match_check_4 = True  #347 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #347 (line in Coconut source)
                        _coconut_match_check_4 = None  #347 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_25, Ping, 'Ping', 1, ())  #347 (line in Coconut source)
            if _coconut_match_check_4:  #347 (line in Coconut source)
                connection = _coconut_match_set_name_connection  #347 (line in Coconut source)
                payload = _coconut_match_set_name_payload  #347 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(send(connection, Control(Pong(payload))), receiveDataMessage(connection))  #348 (line in Coconut source)



        if not _coconut_match_check_4:  #335 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _on_control', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #335 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #351 (line in Coconut source)

@_coconut_tco  #356 (line in Coconut source)
def receiveData(tp: type[_coconut_typevar_A_1], connection: Connection) -> IO[_coconut_typevar_A_1]:  #351 (line in Coconut source)
    """
    receiveData :: WebSocketsData a => Connection -> IO a
    -- given the type to receive: str, bytes, or one of your own (see
    --  Network.WebSockets.Types)
    """  #356 (line in Coconut source)
    return _coconut_tail_call_of(receiveDataMessage(connection).__bind__)(  #357 (line in Coconut source)
        lambda message: IO(lambda: fromDataMessage(tp, message)))  #358 (line in Coconut source)


# Sending:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(receiveData)  #351 (line in Coconut source)


@_coconut_tco  #365 (line in Coconut source)
def send(connection: Connection, message: Message) -> IO[Unit]:  #365 (line in Coconut source)
    """
    send :: Connection -> Message -> IO ()
    """  #368 (line in Coconut source)
    return _coconut_tail_call_of(_send_all)(connection, [message,])  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(send)  #365 (line in Coconut source)


if TYPE_CHECKING:  #372 (line in Coconut source)
    def _is_close(message: Message) -> bool:  #372 (line in Coconut source)

        _coconut_case_fields_11 = _coconut_match_fields(None, Control, 'Control', 1)  # type: _coconut_matched_fields  #374 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Close, 'Close', 2)  # type: _coconut_matched_fields  #374 (line in Coconut source)
        if _coconut.isinstance(message, Control) and _coconut.bool():  #374 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Control)(message))[0]  #374 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Close)  #374 (line in Coconut source)
            return True  #374 (line in Coconut source)
        return False  #375 (line in Coconut source)


else:  #372 (line in Coconut source)
    @_coconut_match_params('1 message', {"message": 'Message', "return": 'bool'})  #372 (line in Coconut source)
    def _is_close(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #372 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #372 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #372 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #372 (line in Coconut source)
        if not _coconut_match_check_5:  #374 (line in Coconut source)
            if _coconut_match_args_len == 1:  #374 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #374 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Control if TYPE_CHECKING or _coconut_type(Control) is _coconut_type else _coconut_checkable(Control)):  #374 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, Control, 'Control', 1)  # type: _coconut_matched_fields  #374 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #374 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_temp_28[0]  #374 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_29, Close if TYPE_CHECKING or _coconut_type(Close) is _coconut_type else _coconut_checkable(Close)):  #374 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, Close, 'Close', 2)  # type: _coconut_matched_fields  #374 (line in Coconut source)
                            if _coconut_match_temp_30 is not None:  #374 (line in Coconut source)
                                if not _coconut_match_kwargs:  #374 (line in Coconut source)
                                    _coconut_match_check_5 = True  #374 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #374 (line in Coconut source)
                                _coconut_match_check_5 = None  #374 (line in Coconut source)
                                _coconut_match_left_out_5 = (_coconut_match_temp_29, Close, 'Close', 2, ())  #374 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #374 (line in Coconut source)
                        _coconut_match_check_5 = None  #374 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_27, Control, 'Control', 1, ())  #374 (line in Coconut source)
            if _coconut_match_check_5:  #374 (line in Coconut source)

                return True  #374 (line in Coconut source)

        if not _coconut_match_check_5:  #375 (line in Coconut source)
            if _coconut_match_args_len == 1:  #375 (line in Coconut source)
                if not _coconut_match_kwargs:  #375 (line in Coconut source)
                    _coconut_match_check_5 = True  #375 (line in Coconut source)
            if _coconut_match_check_5:  #375 (line in Coconut source)

                return False  #375 (line in Coconut source)



        if not _coconut_match_check_5:  #372 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_close', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_5)  #372 (line in Coconut source)




@_coconut_tco  #378 (line in Coconut source)
def _send_all(connection: Connection, messages: _coconut.typing.Sequence[Message]) -> IO[Unit]:  #378 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(when(  #383 (line in Coconut source)
            any(map(_is_close, messages)),  #380 (line in Coconut source)
            writeIORef(connection.connectionSentClose, True)),  #381 (line in Coconut source)
        when(bool(messages), connection.connectionWrite(messages)))  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_all)  #378 (line in Coconut source)


@_coconut_tco  #387 (line in Coconut source)
def sendDataMessage(connection: Connection, message: DataMessage) -> IO[Unit]:  #387 (line in Coconut source)
    """
    sendDataMessage :: Connection -> DataMessage -> IO ()
    """  #390 (line in Coconut source)
    return _coconut_tail_call_of(sendDataMessages)(connection, [message,])  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendDataMessage)  #387 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def sendDataMessages(connection: Connection, messages: _coconut.typing.Iterable[DataMessage]) -> IO[Unit]:  #394 (line in Coconut source)
    """
    sendDataMessages :: Connection -> [DataMessage] -> IO ()
    -- sends several at once, which takes fewer packets
    """  #398 (line in Coconut source)
    return _coconut_tail_call_of(_send_all)(connection, [Data(message) for message in messages])  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendDataMessages)  #394 (line in Coconut source)


@_coconut_tco  #402 (line in Coconut source)
def sendTextData(connection: Connection, x: T.Any) -> IO[Unit]:  #402 (line in Coconut source)
    """
    sendTextData :: WebSocketsData a => Connection -> a -> IO ()
    -- sends a str, or bytes that are UTF-8
    """  #406 (line in Coconut source)
    return _coconut_tail_call_of(sendTextDatas)(connection, [x,])  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendTextData)  #402 (line in Coconut source)


@_coconut_tco  #410 (line in Coconut source)
def sendTextDatas(connection: Connection, xs: _coconut.typing.Iterable[T.Any]) -> IO[Unit]:  #410 (line in Coconut source)
    """
    sendTextDatas :: WebSocketsData a => Connection -> [a] -> IO ()
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of(sendDataMessages)(connection, map(_coconut_base_compose(toLazyByteString, (Text, 0, False)), xs))  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendTextDatas)  #410 (line in Coconut source)


@_coconut_tco  #417 (line in Coconut source)
def sendBinaryData(connection: Connection, x: T.Any) -> IO[Unit]:  #417 (line in Coconut source)
    """
    sendBinaryData :: WebSocketsData a => Connection -> a -> IO ()
    """  #420 (line in Coconut source)
    return _coconut_tail_call_of(sendBinaryDatas)(connection, [x,])  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendBinaryData)  #417 (line in Coconut source)


@_coconut_tco  #424 (line in Coconut source)
def sendBinaryDatas(connection: Connection, xs: _coconut.typing.Iterable[T.Any]) -> IO[Unit]:  #424 (line in Coconut source)
    """
    sendBinaryDatas :: WebSocketsData a => Connection -> [a] -> IO ()
    """  #427 (line in Coconut source)
    return _coconut_tail_call_of(sendDataMessages)(connection, map(_coconut_base_compose(toLazyByteString, (Binary, 0, False)), xs))  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendBinaryDatas)  #424 (line in Coconut source)


@_coconut_tco  #431 (line in Coconut source)
def sendClose(connection: Connection, x: T.Any) -> IO[Unit]:  #431 (line in Coconut source)
    """
    sendClose :: WebSocketsData a => Connection -> a -> IO ()
    -- asks the other side to close the connection, for a reason. Go on
    --  receiving until there's a CloseRequest, which is the answer.
    """  #436 (line in Coconut source)
    return _coconut_tail_call_of(sendCloseCode)(connection, 1000, x)  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendClose)  #431 (line in Coconut source)


@_coconut_tco  #440 (line in Coconut source)
def sendCloseCode(connection: Connection, code: int, x: T.Any) -> IO[Unit]:  #440 (line in Coconut source)
    """
    sendCloseCode :: WebSocketsData a => Connection -> Word16 -> a -> IO ()
    """  #443 (line in Coconut source)
    return _coconut_tail_call_of(send)(connection, Control(Close(code, toLazyByteString(x))))  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendCloseCode)  #440 (line in Coconut source)


@_coconut_tco  #447 (line in Coconut source)
def sendPing(connection: Connection, x: T.Any) -> IO[Unit]:  #447 (line in Coconut source)
    """
    sendPing :: WebSocketsData a => Connection -> a -> IO ()
    """  #450 (line in Coconut source)
    return _coconut_tail_call_of(send)(connection, Control(Ping(toLazyByteString(x))))  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendPing)  #447 (line in Coconut source)


@_coconut_tco  #454 (line in Coconut source)
def sendPong(connection: Connection, x: T.Any) -> IO[Unit]:  #454 (line in Coconut source)
    """
    sendPong :: WebSocketsData a => Connection -> a -> IO ()
    """  #457 (line in Coconut source)
    return _coconut_tail_call_of(send)(connection, Control(Pong(toLazyByteString(x))))  #458 (line in Coconut source)


# Pings, which keep whatever's between the two sides from closing a connection that's quiet:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendPong)  #454 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #464 (line in Coconut source)

@_coconut_tco  #474 (line in Coconut source)
def withPingThread(  #464 (line in Coconut source)
    connection: Connection,  #465 (line in Coconut source)
    seconds: int,  #466 (line in Coconut source)
    action: IO[T.Any],  #467 (line in Coconut source)
    app: IO[_coconut_typevar_A_2]  #468 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_2]:  #469 (line in Coconut source)
    """
    withPingThread :: Connection -> Int -> IO () -> IO a -> IO a
    -- sends a ping every so many seconds, and does the action after each,
    --  for as long as the application runs
    """  #474 (line in Coconut source)
    return _coconut_tail_call_of(withAsync)(pingThread(connection, seconds, action), const(app))  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withPingThread)  #464 (line in Coconut source)


@_coconut_tco  #478 (line in Coconut source)
def forkPingThread(connection: Connection, seconds: int) -> IO[Unit]:  #478 (line in Coconut source)
    """
    forkPingThread :: Connection -> Int -> IO ()
    -- until the connection closes; withPingThread is better at stopping
    """  #482 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(forkIO(pingThread(connection, seconds, IO.__pure__(()))), IO.__pure__(()))  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forkPingThread)  #478 (line in Coconut source)


@_coconut_tco  #486 (line in Coconut source)
def pingThread(connection: Connection, seconds: int, action: IO[T.Any]) -> IO[Unit]:  #486 (line in Coconut source)
    """
    pingThread :: Connection -> Int -> IO () -> IO ()
    -- what the two above run in a thread, which ends once it can't send
    """  #490 (line in Coconut source)
    if seconds <= 0:  #493 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(())  #493 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(try_(_ping_from(connection, seconds, action, 1)), IO.__pure__(()))  #494 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pingThread)  #486 (line in Coconut source)


@do  #498 (line in Coconut source)
@_coconut_lazy_annotated  #499 (line in Coconut source)
async def _ping_from(  #499 (line in Coconut source)
    connection: Connection,  #500 (line in Coconut source)
    seconds: int,  #501 (line in Coconut source)
    action: IO[T.Any],  #502 (line in Coconut source)
    n: int  #503 (line in Coconut source)
    ) -> IO[Unit]:  #504 (line in Coconut source)
    await threadDelay(seconds * 1000000)  #505 (line in Coconut source)
    await sendPing(connection, str(n))  #506 (line in Coconut source)
    await action  #507 (line in Coconut source)
    return _ping_from(connection, seconds, action, n + 1)  #508 (line in Coconut source)



__all__ = [  #511 (line in Coconut source)
    "Connection",  #512 (line in Coconut source)
    "PendingConnection",  #513 (line in Coconut source)
    "AcceptRequest",  #514 (line in Coconut source)
    "defaultAcceptRequest",  #515 (line in Coconut source)
    "acceptRequest",  #516 (line in Coconut source)
    "RejectRequest",  #517 (line in Coconut source)
    "defaultRejectRequest",  #518 (line in Coconut source)
    "rejectRequestWith",  #519 (line in Coconut source)
    "rejectRequest",  #520 (line in Coconut source)
    "receive",  #521 (line in Coconut source)
    "receiveDataMessage",  #522 (line in Coconut source)
    "receiveData",  #523 (line in Coconut source)
    "send",  #524 (line in Coconut source)
    "sendDataMessage",  #525 (line in Coconut source)
    "sendDataMessages",  #526 (line in Coconut source)
    "sendTextData",  #527 (line in Coconut source)
    "sendTextDatas",  #528 (line in Coconut source)
    "sendBinaryData",  #529 (line in Coconut source)
    "sendBinaryDatas",  #530 (line in Coconut source)
    "sendClose",  #531 (line in Coconut source)
    "sendCloseCode",  #532 (line in Coconut source)
    "sendPing",  #533 (line in Coconut source)
    "sendPong",  #534 (line in Coconut source)
    "withPingThread",  #535 (line in Coconut source)
    "forkPingThread",  #536 (line in Coconut source)
    "pingThread",  #537 (line in Coconut source)
    "acceptRequestWith"]  #538 (line in Coconut source)
