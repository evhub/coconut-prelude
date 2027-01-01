#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4d5ade16

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Network/Transport/TCP.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Transport.TCP (the network-transport-tcp package): end points of
different programs, on one machine or many.

    createTransport(defaultTCPAddr("10.0.0.1", "10501"), defaultTCPParameters)

An end point's address says how to reach it, such as 10.0.0.1:10501:0. All of
the connections from one end point to another go through one socket, and those
in the other direction through another, so that they're lost together.

Haskell's can also have a transport that doesn't listen (Unaddressable). This
one can't, and it doesn't talk to Haskell's either. Neither checks who connects
or encrypts anything: that's for the network that they're on.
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



import struct as _struct  #16 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

from prelude.base.classes import pure  #19 (line in Coconut source)
from prelude.base.do_notation import do  #20 (line in Coconut source)
from prelude.base.foldable import mapM_  #21 (line in Coconut source)
from prelude.base.io import IO  #22 (line in Coconut source)
from prelude.base.types import either  #23 (line in Coconut source)
from prelude.base.types import Either  #23 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import Left  #23 (line in Coconut source)
from prelude.base.types import maybe  #23 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import Nothing  #23 (line in Coconut source)
from prelude.base.types import nothing  #23 (line in Coconut source)
from prelude.base.types import Right  #23 (line in Coconut source)
from prelude.base.types import Unit  #23 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #26 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #26 (line in Coconut source)
from prelude.Control.Concurrent import ThreadId  #26 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #27 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #27 (line in Coconut source)
from prelude.Control.Concurrent.MVar import withMVar  #27 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import newTQueueIO  #28 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import readTQueue  #28 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import TQueue  #28 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import writeTQueue  #28 (line in Coconut source)
from prelude.Control.Exception import bracketOnError  #34 (line in Coconut source)
from prelude.Control.Exception import catch  #34 (line in Coconut source)
from prelude.Control.Exception import finally_  #34 (line in Coconut source)
from prelude.Control.Exception import onException  #34 (line in Coconut source)
from prelude.Control.Exception import throwIO  #34 (line in Coconut source)
from prelude.Control.Exception import try_  #34 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #37 (line in Coconut source)
from prelude.Control.Monad.STM import modifyTVar  #37 (line in Coconut source)
from prelude.Control.Monad.STM import newTVar  #37 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #37 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #37 (line in Coconut source)
from prelude.Control.Monad.STM import readTVarIO  #37 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #37 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #37 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #37 (line in Coconut source)
from prelude.Data.Either import isRight  #48 (line in Coconut source)
from prelude.Network.Run.Core import openClientSocketWithOptions  #49 (line in Coconut source)
from prelude.Network.Run.Core import openServerSocketWithOptions  #49 (line in Coconut source)
from prelude.Network.Run.Core import resolve  #49 (line in Coconut source)
from prelude.Network.Socket import accept  #54 (line in Coconut source)
from prelude.Network.Socket import close as _close  #54 (line in Coconut source)
from prelude.Network.Socket import getAddrInfo  #54 (line in Coconut source)
from prelude.Network.Socket import getPeerName  #54 (line in Coconut source)
from prelude.Network.Socket import getSocketName  #54 (line in Coconut source)
from prelude.Network.Socket import HostName  #54 (line in Coconut source)
from prelude.Network.Socket import isTransientAcceptError  #54 (line in Coconut source)
from prelude.Network.Socket import KeepAlive  #54 (line in Coconut source)
from prelude.Network.Socket import listen  #54 (line in Coconut source)
from prelude.Network.Socket import maxListenQueue  #54 (line in Coconut source)
from prelude.Network.Socket import NoDelay  #54 (line in Coconut source)
from prelude.Network.Socket import ReuseAddr  #54 (line in Coconut source)
from prelude.Network.Socket import ServiceName  #54 (line in Coconut source)
from prelude.Network.Socket import SockAddr  #54 (line in Coconut source)
from prelude.Network.Socket import Socket  #54 (line in Coconut source)
from prelude.Network.Socket import SocketOption  #54 (line in Coconut source)
from prelude.Network.Socket import Stream  #54 (line in Coconut source)
from prelude.Network.Socket import UserTimeout  #54 (line in Coconut source)
from prelude.Network.Socket.ByteString import recv  #74 (line in Coconut source)
from prelude.Network.Socket.ByteString import sendMany  #74 (line in Coconut source)
from prelude.Network.Transport import Connection  #75 (line in Coconut source)
from prelude.Network.Transport import ConnectErrorCode  #75 (line in Coconut source)
from prelude.Network.Transport import ConnectFailed  #75 (line in Coconut source)
from prelude.Network.Transport import ConnectHints  #75 (line in Coconut source)
from prelude.Network.Transport import ConnectionClosed  #75 (line in Coconut source)
from prelude.Network.Transport import ConnectionId  #75 (line in Coconut source)
from prelude.Network.Transport import ConnectionOpened  #75 (line in Coconut source)
from prelude.Network.Transport import ConnectNotFound  #75 (line in Coconut source)
from prelude.Network.Transport import ConnectTimeout  #75 (line in Coconut source)
from prelude.Network.Transport import EndPoint  #75 (line in Coconut source)
from prelude.Network.Transport import EndPointAddress  #75 (line in Coconut source)
from prelude.Network.Transport import EndPointClosed  #75 (line in Coconut source)
from prelude.Network.Transport import ErrorEvent  #75 (line in Coconut source)
from prelude.Network.Transport import Event  #75 (line in Coconut source)
from prelude.Network.Transport import EventConnectionLost  #75 (line in Coconut source)
from prelude.Network.Transport import EventErrorCode  #75 (line in Coconut source)
from prelude.Network.Transport import EventTransportFailed  #75 (line in Coconut source)
from prelude.Network.Transport import NewEndPointErrorCode  #75 (line in Coconut source)
from prelude.Network.Transport import NewEndPointFailed  #75 (line in Coconut source)
from prelude.Network.Transport import Received  #75 (line in Coconut source)
from prelude.Network.Transport import ReliableOrdered  #75 (line in Coconut source)
from prelude.Network.Transport import SendClosed  #75 (line in Coconut source)
from prelude.Network.Transport import SendErrorCode  #75 (line in Coconut source)
from prelude.Network.Transport import SendFailed  #75 (line in Coconut source)
from prelude.Network.Transport import Transport  #75 (line in Coconut source)
from prelude.Network.Transport import TransportError  #75 (line in Coconut source)
from prelude.System.Timeout import timeout  #103 (line in Coconut source)


class TCPAddr(_coconut.NamedTuple("TCPAddr", [("tcpBindHost", 'HostName'), ("tcpBindPort", 'ServiceName'), ("tcpExternalAddress", '_coconut.typing.Callable[[ServiceName], (_coconut.typing.Tuple[HostName, ServiceName])]')])):  #106 (line in Coconut source)
    """
    data TCPAddr = Addressable TCPAddrInfo
    -- where to listen, and, given the port that was chosen (if it's "0"), how
    --  others can reach that
    """  #115 (line in Coconut source)


    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    __match_args__ = ('tcpBindHost', 'tcpBindPort', 'tcpExternalAddress')  #106 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        tcpBindHost: HostName  #106 (line in Coconut source)
        tcpBindPort: ServiceName  #106 (line in Coconut source)
        tcpExternalAddress: _coconut.typing.Callable[[ServiceName], (_coconut.typing.Tuple[HostName, ServiceName])]  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #106 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tcpBindHost, tcpBindPort, tcpExternalAddress,) = _coconut.data_field_getters(3)  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tcpBindHost', 'tcpBindPort', 'tcpExternalAddress'))  #106 (line in Coconut source)

def defaultTCPAddr(host: HostName, port: ServiceName) -> TCPAddr:  #118 (line in Coconut source)
    """
    defaultTCPAddr :: HostName -> ServiceName -> TCPAddr
    """  #121 (line in Coconut source)
    return TCPAddr(host, port, lambda chosen: (host, chosen))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultTCPAddr)  #118 (line in Coconut source)


class TCPParameters(_coconut.NamedTuple("TCPParameters", [("tcpBacklog", 'int'), ("tcpReuseServerAddr", 'bool'), ("tcpNoDelay", 'bool'), ("tcpKeepAlive", 'bool'), ("tcpUserTimeout", 'Maybe[int]'), ("transportConnectTimeout", 'Maybe[int]'), ("tcpMaxAddressLength", 'int'), ("tcpMaxReceiveLength", 'int'), ("tcpCheckPeerHost", 'bool'), ("tcpServerExceptionHandler", '_coconut.typing.Callable[[Exception], IO[T.Any]]')])):  #125 (line in Coconut source)
    """
    data TCPParameters
    -- tcpUserTimeout is in milliseconds, and transportConnectTimeout in
    --  microseconds. Something longer than tcpMaxReceiveLength loses the
    --  connection that it's from, and tcpCheckPeerHost makes sure that who
    --  connects does so from the host that they say they are
    """  #143 (line in Coconut source)


    #: defaultTCPParameters :: TCPParameters
    __slots__ = ()  #125 (line in Coconut source)
    _coconut_is_data = True  #125 (line in Coconut source)
    __match_args__ = ('tcpBacklog', 'tcpReuseServerAddr', 'tcpNoDelay', 'tcpKeepAlive', 'tcpUserTimeout', 'transportConnectTimeout', 'tcpMaxAddressLength', 'tcpMaxReceiveLength', 'tcpCheckPeerHost', 'tcpServerExceptionHandler')  #125 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #125 (line in Coconut source)
    def __eq__(self, other):  #125 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #125 (line in Coconut source)
    def __hash__(self):  #125 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #125 (line in Coconut source)
    if not TYPE_CHECKING:  #125 (line in Coconut source)
        tcpBacklog: int  #125 (line in Coconut source)
        tcpReuseServerAddr: bool  #125 (line in Coconut source)
        tcpNoDelay: bool  #125 (line in Coconut source)
        tcpKeepAlive: bool  #125 (line in Coconut source)
        tcpUserTimeout: Maybe[int]  #125 (line in Coconut source)
        transportConnectTimeout: Maybe[int]  #125 (line in Coconut source)
        tcpMaxAddressLength: int  #125 (line in Coconut source)
        tcpMaxReceiveLength: int  #125 (line in Coconut source)
        tcpCheckPeerHost: bool  #125 (line in Coconut source)
        tcpServerExceptionHandler: _coconut.typing.Callable[[Exception], IO[T.Any]]  #125 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #125 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #125 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #125 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #125 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #125 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tcpBacklog, tcpReuseServerAddr, tcpNoDelay, tcpKeepAlive, tcpUserTimeout, transportConnectTimeout, tcpMaxAddressLength, tcpMaxReceiveLength, tcpCheckPeerHost, tcpServerExceptionHandler,) = _coconut.data_field_getters(10)  #125 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #125 (line in Coconut source)
    def __new__(cls,  #125 (line in Coconut source)
        tcpBacklog: int=maxListenQueue,  #126 (line in Coconut source)
        tcpReuseServerAddr: bool=True,  #127 (line in Coconut source)
        tcpNoDelay: bool=True,  #128 (line in Coconut source)
        tcpKeepAlive: bool=False,  #129 (line in Coconut source)
        tcpUserTimeout: Maybe[int]=nothing,  #130 (line in Coconut source)
        transportConnectTimeout: Maybe[int]=nothing,  #131 (line in Coconut source)
        tcpMaxAddressLength: int=2**32 - 1,  #132 (line in Coconut source)
        tcpMaxReceiveLength: int=2**32 - 1,  #133 (line in Coconut source)
        tcpCheckPeerHost: bool=False,  #134 (line in Coconut source)
        tcpServerExceptionHandler: _coconut.typing.Callable[[Exception], IO[T.Any]]=throwIO):  #135 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tcpBacklog, tcpReuseServerAddr, tcpNoDelay, tcpKeepAlive, tcpUserTimeout, transportConnectTimeout, tcpMaxAddressLength, tcpMaxReceiveLength, tcpCheckPeerHost, tcpServerExceptionHandler))  #125 (line in Coconut source)
    if not TYPE_CHECKING:  #125 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9]}  #125 (line in Coconut source)
        _field_defaults = {"tcpBacklog": __new__.__defaults__[0], "tcpReuseServerAddr": __new__.__defaults__[1], "tcpNoDelay": __new__.__defaults__[2], "tcpKeepAlive": __new__.__defaults__[3], "tcpUserTimeout": __new__.__defaults__[4], "transportConnectTimeout": __new__.__defaults__[5], "tcpMaxAddressLength": __new__.__defaults__[6], "tcpMaxReceiveLength": __new__.__defaults__[7], "tcpCheckPeerHost": __new__.__defaults__[8], "tcpServerExceptionHandler": __new__.__defaults__[9]}  #125 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tcpBacklog', 'tcpReuseServerAddr', 'tcpNoDelay', 'tcpKeepAlive', 'tcpUserTimeout', 'transportConnectTimeout', 'tcpMaxAddressLength', 'tcpMaxReceiveLength', 'tcpCheckPeerHost', 'tcpServerExceptionHandler'))  #125 (line in Coconut source)

defaultTCPParameters = TCPParameters()  #147 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def encodeEndPointAddress(  #150 (line in Coconut source)
    host: HostName,  #151 (line in Coconut source)
    port: ServiceName,  #152 (line in Coconut source)
    number: int  #153 (line in Coconut source)
    ) -> EndPointAddress:  #154 (line in Coconut source)
    """
    encodeEndPointAddress :: HostName -> ServiceName -> EndPointId -> EndPointAddress
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(EndPointAddress)(f"{host}:{port}:{number}".encode("utf-8"))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeEndPointAddress)  #150 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def decodeEndPointAddress(  #161 (line in Coconut source)
    address: EndPointAddress  #162 (line in Coconut source)
    ) -> Maybe[(_coconut.typing.Tuple[HostName, ServiceName, int])]:  #163 (line in Coconut source)
    """
    decodeEndPointAddress :: EndPointAddress -> Maybe (HostName, ServiceName, EndPointId)
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(_parts)(address.endPointAddressToByteString.decode("utf-8", "replace").rsplit(":", 2))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeEndPointAddress)  #161 (line in Coconut source)


if TYPE_CHECKING:  #170 (line in Coconut source)
    @_coconut_tco  #170 (line in Coconut source)
    def _parts(parts: _coconut.typing.Sequence[str]) -> Maybe[(_coconut.typing.Tuple[HostName, ServiceName, int])]:  #170 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #172 (line in Coconut source)
        _coconut_case_item_0 = parts  #172 (line in Coconut source)
        if _coconut.bool():  #172 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #172 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 3  #172 (line in Coconut source)
            host = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #172 (line in Coconut source)
            port = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #172 (line in Coconut source)
            number = _coconut_case_item_0[2]  # pyright: ignore[reportGeneralTypeIssues]  #172 (line in Coconut source)
            if number.isdecimal():  #172 (line in Coconut source)
                return Just((host, port, int(number)))  #172 (line in Coconut source)
        return nothing  #173 (line in Coconut source)


# A socket carries frames: a kind, the connection that it's about, by a number
# that the sender chose, and some bytes.

else:  #170 (line in Coconut source)
    @_coconut_tco  #170 (line in Coconut source)
    @_coconut_match_params('1 parts', {"parts": '_coconut.typing.Sequence[str]', "return": 'Maybe[(_coconut.typing.Tuple[HostName, ServiceName, int])]'})  #170 (line in Coconut source)
    def _parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #170 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #170 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #170 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #170 (line in Coconut source)
        if not _coconut_match_check_0:  #172 (line in Coconut source)
            if _coconut_match_args_len == 1:  #172 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #172 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 3):  #172 (line in Coconut source)
                    _coconut_match_set_name_host = _coconut_match_temp_0[0]  #172 (line in Coconut source)
                    _coconut_match_set_name_port = _coconut_match_temp_0[1]  #172 (line in Coconut source)
                    _coconut_match_set_name_number = _coconut_match_temp_0[2]  #172 (line in Coconut source)
                    if not _coconut_match_kwargs:  #172 (line in Coconut source)
                        _coconut_match_check_0 = True  #172 (line in Coconut source)
            if _coconut_match_check_0:  #172 (line in Coconut source)
                host = _coconut_match_set_name_host  #172 (line in Coconut source)
                port = _coconut_match_set_name_port  #172 (line in Coconut source)
                number = _coconut_match_set_name_number  #172 (line in Coconut source)
                if number.isdecimal():  #172 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #172 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([host, port, number] if number.isdecimal())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #172 (line in Coconut source)

                    return _coconut_tail_call_of(Just)((host, port, int(number)))  #172 (line in Coconut source)
                else:  #172 (line in Coconut source)
                    _coconut_match_check_0 = False  #172 (line in Coconut source)

        if not _coconut_match_check_0:  #173 (line in Coconut source)
            if _coconut_match_args_len == 1:  #173 (line in Coconut source)
                if not _coconut_match_kwargs:  #173 (line in Coconut source)
                    _coconut_match_check_0 = True  #173 (line in Coconut source)
            if _coconut_match_check_0:  #173 (line in Coconut source)

                return nothing  #173 (line in Coconut source)






        if _coconut_match_check_0 is False:  #170 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parts', _coconut_match_args, _coconut_match_kwargs)  #170 (line in Coconut source)




_HEAD = _struct.Struct(">BQI")  #179 (line in Coconut source)
_OPEN, _DATA, _CLOSE, _BYE = range(4)  #180 (line in Coconut source)
_MAGIC = b"nt-tcp 1"  #181 (line in Coconut source)
_WELCOME, _NOT_FOUND, _REFUSED = b"\0", b"\1", b"\2"  #182 (line in Coconut source)


def _frame(kind: int, number: int, payload: _coconut.typing.Sequence[bytes]=()) -> _coconut.typing.Sequence[bytes]:  #185 (line in Coconut source)
    return [_HEAD.pack(kind, number, sum(_coconut.map(len, payload))), *payload]  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_frame)  #185 (line in Coconut source)


class _Reader():  #189 (line in Coconut source)
    """What arrives on a socket, some bytes at a time."""  #190 (line in Coconut source)

    def __init__(self, sock: Socket) -> None:  #192 (line in Coconut source)
        self.sock = sock  # NOQA (initialization)  #193 (line in Coconut source)
        self.got = b""  # NOQA (a buffer)  #194 (line in Coconut source)


    @_coconut_tco  #196 (line in Coconut source)
    def take(self, n: int) -> IO[bytes]:  #196 (line in Coconut source)
        """The next n bytes."""  #197 (line in Coconut source)
        if len(self.got) >= n:  #198 (line in Coconut source)
            return _coconut_tail_call_of(self._cut)(n)  #198 (line in Coconut source)
        return _coconut_tail_call_of(recv(self.sock, max(65536, n - len(self.got))).__bind__)(  #198 (line in Coconut source)
            lambda more: self._add(more).__bind__(lambda _: self.take(n)) if more  #199 (line in Coconut source)
            else throwIO(EOFError("the connection was closed")))  #200 (line in Coconut source)


    @_coconut_tco  #203 (line in Coconut source)
    def _add(self, more: bytes) -> IO[Unit]:  #203 (line in Coconut source)
        def add() -> Unit:  #204 (line in Coconut source)
            self.got += more  # NOQA (a buffer)  #205 (line in Coconut source)
            return ()  #206 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(add, None, lambda: {"Unit": lambda: Unit})  #204 (line in Coconut source)


        return _coconut_tail_call_of(IO)(add)  #208 (line in Coconut source)


    @_coconut_tco  #210 (line in Coconut source)
    def _cut(self, n: int) -> IO[bytes]:  #210 (line in Coconut source)
        def cut() -> bytes:  #211 (line in Coconut source)
            taken = self.got[:n]  #212 (line in Coconut source)
            self.got = self.got[n:]  # NOQA (a buffer)  #213 (line in Coconut source)
            return taken  #214 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(cut, None, lambda: {"bytes": lambda: bytes})  #211 (line in Coconut source)


        return _coconut_tail_call_of(IO)(cut)  #216 (line in Coconut source)


    # (what there is between an end point and another: whose turn it is to write to
    #  the socket that was made to it, that socket, the one from it, and the numbers
    #  of the connections to and from it)

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #216 (line in Coconut source)

class _Peer(_coconut.NamedTuple("_Peer", [("address", 'EndPointAddress'), ("turn", 'MVar[Unit]'), ("wire", 'TVar[_coconut.typing.Optional[Socket]]'), ("incoming", 'TVar[_coconut.typing.Optional[Socket]]'), ("alive", 'TVar[bool]'), ("outgoing", 'TVar[frozenset[int]]'), ("heard", 'TVar[frozenset[int]]')])):  #222 (line in Coconut source)
    __slots__ = ()  #222 (line in Coconut source)
    _coconut_is_data = True  #222 (line in Coconut source)
    __match_args__ = ('address', 'turn', 'wire', 'incoming', 'alive', 'outgoing', 'heard')  #222 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #222 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #222 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #222 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #222 (line in Coconut source)
    if not TYPE_CHECKING:  #222 (line in Coconut source)
        address: EndPointAddress  #222 (line in Coconut source)
        turn: MVar[Unit]  #222 (line in Coconut source)
        wire: TVar[_coconut.typing.Optional[Socket]]  #222 (line in Coconut source)
        incoming: TVar[_coconut.typing.Optional[Socket]]  #222 (line in Coconut source)
        alive: TVar[bool]  #222 (line in Coconut source)
        outgoing: TVar[frozenset[int]]  #222 (line in Coconut source)
        heard: TVar[frozenset[int]]  #222 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #222 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #222 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #222 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #222 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #222 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (address, turn, wire, incoming, alive, outgoing, heard,) = _coconut.data_field_getters(7)  #222 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #222 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #231 (line in Coconut source)
        return self is other  #231 (line in Coconut source)

    def __hash__(self) -> int:  #232 (line in Coconut source)
        return id(self)  #232 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('address', 'turn', 'wire', 'incoming', 'alive', 'outgoing', 'heard'))  #232 (line in Coconut source)

class _End(_coconut.NamedTuple("_End", [("address", 'EndPointAddress'), ("events", 'TQueue[Event]'), ("is_open", 'TVar[bool]'), ("peers", 'TVar[T.Mapping[EndPointAddress, _Peer]]'), ("last", 'TVar[int]')])):  #235 (line in Coconut source)
    __slots__ = ()  #235 (line in Coconut source)
    _coconut_is_data = True  #235 (line in Coconut source)
    __match_args__ = ('address', 'events', 'is_open', 'peers', 'last')  #235 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #235 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #235 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #235 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #235 (line in Coconut source)
    if not TYPE_CHECKING:  #235 (line in Coconut source)
        address: EndPointAddress  #235 (line in Coconut source)
        events: TQueue[Event]  #235 (line in Coconut source)
        is_open: TVar[bool]  #235 (line in Coconut source)
        peers: TVar[T.Mapping[EndPointAddress, _Peer]]  #235 (line in Coconut source)
        last: TVar[int]  #235 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #235 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #235 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #235 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #235 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #235 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (address, events, is_open, peers, last,) = _coconut.data_field_getters(5)  #235 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #235 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #242 (line in Coconut source)
        return self is other  #242 (line in Coconut source)

    def __hash__(self) -> int:  #243 (line in Coconut source)
        return id(self)  #243 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('address', 'events', 'is_open', 'peers', 'last'))  #243 (line in Coconut source)

class _State(_coconut.NamedTuple("_State", [("params", 'TCPParameters'), ("host", 'HostName'), ("port", 'ServiceName'), ("ends", 'TVar[_coconut.typing.Optional[T.Mapping[int, _End]]]'), ("last", 'TVar[int]')])):  #246 (line in Coconut source)
    __slots__ = ()  #246 (line in Coconut source)
    _coconut_is_data = True  #246 (line in Coconut source)
    __match_args__ = ('params', 'host', 'port', 'ends', 'last')  #246 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #246 (line in Coconut source)
    def __eq__(self, other):  #246 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #246 (line in Coconut source)
    def __hash__(self):  #246 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #246 (line in Coconut source)
    if not TYPE_CHECKING:  #246 (line in Coconut source)
        params: TCPParameters  #246 (line in Coconut source)
        host: HostName  #246 (line in Coconut source)
        port: ServiceName  #246 (line in Coconut source)
        ends: TVar[_coconut.typing.Optional[T.Mapping[int, _End]]]  #246 (line in Coconut source)
        last: TVar[int]  #246 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #246 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #246 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #246 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #246 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #246 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (params, host, port, ends, last,) = _coconut.data_field_getters(5)  #246 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #246 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('params', 'host', 'port', 'ends', 'last'))  #246 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def createTransport(  #255 (line in Coconut source)
    addr: TCPAddr,  #256 (line in Coconut source)
    params: TCPParameters  #257 (line in Coconut source)
    ) -> IO[Either[OSError, Transport]]:  #258 (line in Coconut source)
    """
    createTransport :: TCPAddr -> TCPParameters -> IO (Either IOException Transport)
    """  #261 (line in Coconut source)
    return _coconut_tail_call_of(try_)(_create(addr, params), OSError)  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createTransport)  #255 (line in Coconut source)


@do  #265 (line in Coconut source)
@_coconut_lazy_annotated  #266 (line in Coconut source)
async def _create(addr: TCPAddr, params: TCPParameters) -> IO[Transport]:  #266 (line in Coconut source)
    info = await resolve(Stream, Just(addr.tcpBindHost), addr.tcpBindPort, [], (_coconut.operator.itemgetter((0))))  #267 (line in Coconut source)
    return bracketOnError(  #268 (line in Coconut source)
        openServerSocketWithOptions(  #269 (line in Coconut source)
            [(ReuseAddr, 1),] if params.tcpReuseServerAddr else [], info),  #270 (line in Coconut source)
        _close,  #272 (line in Coconut source)
        lambda sock: _listen_on(addr, params, sock))  #273 (line in Coconut source)



@do  #277 (line in Coconut source)
@_coconut_lazy_annotated  #278 (line in Coconut source)
async def _listen_on(  #278 (line in Coconut source)
    addr: TCPAddr,  #279 (line in Coconut source)
    params: TCPParameters,  #280 (line in Coconut source)
    sock: Socket  #281 (line in Coconut source)
    ) -> IO[Transport]:  #282 (line in Coconut source)
    await listen(sock, params.tcpBacklog)  #283 (line in Coconut source)
    bound = await getSocketName(sock)  #284 (line in Coconut source)
    host, port = addr.tcpExternalAddress(str(T.cast(T.Any, bound)[_port_field(bound)]))  #285 (line in Coconut source)
    state = _State(  #286 (line in Coconut source)
        params, host, port, await newTVarIO(frozendict()), await newTVarIO(-1))  #287 (line in Coconut source)
    server = await forkIO(  #289 (line in Coconut source)
        (finally_)(  #292 (line in Coconut source)
        (catch)(  #291 (line in Coconut source)
        _accept_all(state, sock).__fmap__(const(())),  #290 (line in Coconut source)
        _coconut_partial(_failed, state)),  #291 (line in Coconut source)
        _close(sock)))  #292 (line in Coconut source)
    return pure(Transport(  #294 (line in Coconut source)
        newEndPoint=_new_end(state),  #295 (line in Coconut source)
        closeTransport=_close_transport(state, server)))  #296 (line in Coconut source)



@_coconut_tco  # type: ignore  #300 (line in Coconut source)
def _port_field(addr: SockAddr) -> int:  # type: ignore  #300 (line in Coconut source)
    return _coconut_tail_call_of(type(addr)._fields.index)("port")  # type: ignore  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_port_field)  # type: ignore  #300 (line in Coconut source)


@do  #303 (line in Coconut source)
@_coconut_lazy_annotated  #304 (line in Coconut source)
async def _close_transport(state: _State, server: ThreadId) -> IO[Unit]:  #304 (line in Coconut source)
    ends = await atomically(readTVar(state.ends).__bind__(  #305 (line in Coconut source)
        lambda ends: writeTVar(state.ends, None).__fmap__(const(({} if ends is None else ends)))))  #306 (line in Coconut source)
    await killThread(server)  #308 (line in Coconut source)
    return mapM_(_close_end, ends.values())  #309 (line in Coconut source)



@do  #312 (line in Coconut source)
@_coconut_lazy_annotated  #313 (line in Coconut source)
async def _failed(state: _State, exc: Exception) -> IO[Unit]:  #313 (line in Coconut source)
    ends = await readTVarIO(state.ends)  #314 (line in Coconut source)
    return mapM_(lambda end: _post(end, ErrorEvent(TransportError(  #315 (line in Coconut source)
        T.cast(EventErrorCode, EventTransportFailed()), str(exc))))  #316 (line in Coconut source)
        , (({} if ends is None else ends)).values())  #317 (line in Coconut source)



@_coconut_tco  #320 (line in Coconut source)
def _post(end: _End, event: Event) -> IO[Unit]:  #320 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(  #320 (line in Coconut source)
        writeTQueue(end.events, event))  #321 (line in Coconut source)


# End points:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_post)  #320 (line in Coconut source)


@do  #328 (line in Coconut source)
@_coconut_lazy_annotated  #329 (line in Coconut source)
async def _new_end(  #329 (line in Coconut source)
    state: _State  #330 (line in Coconut source)
    ) -> IO[Either[TransportError[NewEndPointErrorCode], EndPoint]]:  #331 (line in Coconut source)
    events: TQueue[Event] = await newTQueueIO  #332 (line in Coconut source)
    end = await atomically(_add_end(state, events))  #333 (line in Coconut source)
    return pure(  #334 (line in Coconut source)
        Left(TransportError(NewEndPointFailed(), "Transport closed")) if end is None  #335 (line in Coconut source)
        else Right(EndPoint(  #336 (line in Coconut source)
            receive=atomically(readTQueue(end.events)),  #337 (line in Coconut source)
            address=end.address,  #338 (line in Coconut source)
            connect=lambda address, _, hints: _connect(state, end, address, hints),  #339 (line in Coconut source)
            closeEndPoint=(finally_)(_close_end(end), atomically(_forget_end(state, end))))))  #340 (line in Coconut source)



@do  #345 (line in Coconut source)
@_coconut_lazy_annotated  #346 (line in Coconut source)
async def _add_end(state: _State, events: TQueue[Event]) -> STM[_coconut.typing.Optional[_End]]:  #346 (line in Coconut source)
    known = await readTVar(state.ends)  #347 (line in Coconut source)
    if known is None:  #348 (line in Coconut source)
        return STM.__pure__(None)  #349 (line in Coconut source)
    number = (await readTVar(state.last)) + 1  #350 (line in Coconut source)
    await writeTVar(state.last, number)  #351 (line in Coconut source)
    end = _End(  #352 (line in Coconut source)
        encodeEndPointAddress(state.host, state.port, number),  #353 (line in Coconut source)
        events,  #354 (line in Coconut source)
        await newTVar(True),  #355 (line in Coconut source)
        await newTVar(frozendict()),  #356 (line in Coconut source)
        await newTVar(0))  #357 (line in Coconut source)
    await writeTVar(state.ends, frozendict({**known, number: end}))  #359 (line in Coconut source)
    return STM.__pure__(end)  #360 (line in Coconut source)



@_coconut_tco  #363 (line in Coconut source)
def _forget_end(state: _State, end: _End) -> STM[Unit]:  #363 (line in Coconut source)
    return _coconut_tail_call_of(modifyTVar)(  #363 (line in Coconut source)
        state.ends,  #364 (line in Coconut source)
        lambda known: known and frozendict(((n, e) for n, e in known.items() if e is not end)))  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_forget_end)  #363 (line in Coconut source)


@do  #369 (line in Coconut source)
@_coconut_lazy_annotated  #370 (line in Coconut source)
async def _close_end(end: _End) -> IO[Unit]:  #370 (line in Coconut source)
    was_open, peers = await atomically(readTVar(end.is_open).__bind__(  #371 (line in Coconut source)
        lambda was_open: writeTVar(end.is_open, False).__bind__(  #372 (line in Coconut source)
            lambda _: readTVar(end.peers).__fmap__(lambda peers: (was_open, peers)))))  #373 (line in Coconut source)
    if not was_open:  #376 (line in Coconut source)
        return pure(())  #377 (line in Coconut source)
    await mapM_(_say_goodbye, peers.values())  #378 (line in Coconut source)
    return _post(end, EndPointClosed())  #379 (line in Coconut source)



@do  #382 (line in Coconut source)
@_coconut_lazy_annotated  #383 (line in Coconut source)
async def _say_goodbye(peer: _Peer) -> IO[Unit]:  #383 (line in Coconut source)
    await atomically(writeTVar(peer.alive, False))  #384 (line in Coconut source)
    await withMVar(peer.turn, lambda _: try_(_write_now(peer, _frame(_BYE, 0)), OSError))  #385 (line in Coconut source)
    return _hang_up(peer)  #386 (line in Coconut source)



@do  #389 (line in Coconut source)
@_coconut_lazy_annotated  #390 (line in Coconut source)
async def _hang_up(peer: _Peer) -> IO[Unit]:  #390 (line in Coconut source)
    """Close what there is between two end points, which ends whatever reads or writes there."""  #391 (line in Coconut source)
    wire = await readTVarIO(peer.wire)  #392 (line in Coconut source)
    heard = await readTVarIO(peer.incoming)  #393 (line in Coconut source)
    return mapM_(_close, [sock for sock in (wire, heard) if sock is not None])  #394 (line in Coconut source)



@do  #397 (line in Coconut source)
@_coconut_lazy_annotated  #398 (line in Coconut source)
async def _peer(end: _End, address: EndPointAddress) -> IO[_coconut.typing.Optional[_Peer]]:  #398 (line in Coconut source)
    """What there is between end and another, or None if end is closed."""  #399 (line in Coconut source)
    # (made in advance, since STM can't make an MVar)
    turn: MVar[Unit] = await newMVar(())  #401 (line in Coconut source)
    return atomically(_known_peer(end, address, turn))  #402 (line in Coconut source)



@do  #405 (line in Coconut source)
@_coconut_lazy_annotated  #406 (line in Coconut source)
async def _known_peer(  #406 (line in Coconut source)
    end: _End,  #407 (line in Coconut source)
    address: EndPointAddress,  #408 (line in Coconut source)
    turn: MVar[Unit]  #409 (line in Coconut source)
    ) -> STM[_coconut.typing.Optional[_Peer]]:  #410 (line in Coconut source)
    known = await readTVar(end.peers)  #411 (line in Coconut source)
    if not await readTVar(end.is_open):  #412 (line in Coconut source)
        return STM.__pure__(None)  #413 (line in Coconut source)
    if address in known:  #414 (line in Coconut source)
        return STM.__pure__(known[address])  #415 (line in Coconut source)
    peer = _Peer(  #416 (line in Coconut source)
        address,  #417 (line in Coconut source)
        turn,  #418 (line in Coconut source)
        await newTVar(None),  #419 (line in Coconut source)
        await newTVar(None),  #420 (line in Coconut source)
        await newTVar(True),  #421 (line in Coconut source)
        await newTVar(frozenset()),  #422 (line in Coconut source)
        await newTVar(frozenset()))  #423 (line in Coconut source)
    await writeTVar(end.peers, frozendict({**known, address: peer}))  #425 (line in Coconut source)
    return STM.__pure__(peer)  #426 (line in Coconut source)



@do  #429 (line in Coconut source)
@_coconut_lazy_annotated  #430 (line in Coconut source)
async def _lose(end: _End, peer: _Peer, message: str) -> IO[Unit]:  #430 (line in Coconut source)
    """The connections to and from another end point are lost, if they weren't already."""  #431 (line in Coconut source)
    await atomically(_lost(end, peer, message))  #432 (line in Coconut source)
    return _hang_up(peer)  #433 (line in Coconut source)



@do  #436 (line in Coconut source)
@_coconut_lazy_annotated  #437 (line in Coconut source)
async def _lost(end: _End, peer: _Peer, message: str) -> STM[Unit]:  #437 (line in Coconut source)
    if not await readTVar(peer.alive):  #438 (line in Coconut source)
        return STM.__pure__(())  #439 (line in Coconut source)
    await writeTVar(peer.alive, False)  #440 (line in Coconut source)
    await modifyTVar(end.peers, lambda known: frozendict(  #441 (line in Coconut source)
        ((address, p) for address, p in known.items() if p is not peer)))  #442 (line in Coconut source)
    in_use = (await readTVar(peer.outgoing)) or (await readTVar(peer.heard))  #444 (line in Coconut source)
    return writeTQueue(end.events, ErrorEvent(TransportError(  #445 (line in Coconut source)
        T.cast(EventErrorCode, EventConnectionLost(peer.address)), message  #446 (line in Coconut source)
        ))) if in_use else STM.__pure__(())  #447 (line in Coconut source)


# Connecting:



if TYPE_CHECKING:  #453 (line in Coconut source)
    _Connected = _coconut.TypeAliasType("_Connected", 'Either[TransportError[ConnectErrorCode], T.Any]')  # type: _coconut.typing.TypeAlias  #453 (line in Coconut source)
else:  #453 (line in Coconut source)
    _Connected = _coconut_type_alias('_Connected', 'Either[TransportError[ConnectErrorCode], T.Any]', _coconut.globals())  #453 (line in Coconut source)



@_coconut_tco  #456 (line in Coconut source)
def _cannot(  #456 (line in Coconut source)
    code: ConnectErrorCode,  #457 (line in Coconut source)
    message: str  #458 (line in Coconut source)
    ) -> _Connected:  #459 (line in Coconut source)
    return _coconut_tail_call_of(Left)(TransportError(code, message))  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cannot)  #456 (line in Coconut source)


@do  #462 (line in Coconut source)
@_coconut_lazy_annotated  #463 (line in Coconut source)
async def _connect(  #463 (line in Coconut source)
    state: _State,  #464 (line in Coconut source)
    end: _End,  #465 (line in Coconut source)
    address: EndPointAddress,  #466 (line in Coconut source)
    hints: ConnectHints  #467 (line in Coconut source)
    ) -> IO[Either[TransportError[ConnectErrorCode], Connection]]:  #468 (line in Coconut source)
    peer = await _peer(end, address)  #469 (line in Coconut source)
    if peer is None:  #470 (line in Coconut source)
        return pure(_cannot(ConnectFailed(), "Endpoint closed"))  #471 (line in Coconut source)
    number = await atomically(readTVar(end.last).__bind__(  #472 (line in Coconut source)
        lambda n: writeTVar(end.last, n + 1).__fmap__(const(n + 1))))  #473 (line in Coconut source)
    opened = await _with_wire(state, end, peer, hints, number)  #475 (line in Coconut source)
    return pure(opened.__fmap__(const(Connection(  #476 (line in Coconut source)
        send=lambda payload: _send(end, peer, number, payload),  #477 (line in Coconut source)
        close=_close_one(end, peer, number)))))  #478 (line in Coconut source)



@_coconut_tco  #482 (line in Coconut source)
def _with_wire(  #482 (line in Coconut source)
    state: _State,  #483 (line in Coconut source)
    end: _End,  #484 (line in Coconut source)
    peer: _Peer,  #485 (line in Coconut source)
    hints: ConnectHints,  #486 (line in Coconut source)
    number: int  #487 (line in Coconut source)
    ) -> IO[_Connected]:  #488 (line in Coconut source)
    """Open a connection to another end point, with a socket to it if there isn't one."""  #489 (line in Coconut source)
    return _coconut_tail_call_of(withMVar)(peer.turn, lambda _: readTVarIO(peer.wire).__bind__(lambda wire: (  #490 (line in Coconut source)
        _open(end, peer, number) if wire is not None  #491 (line in Coconut source)
        else _dial(state, end, peer, hints).__bind__(_coconut_partial(_dialed, end, peer, number)))))  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_wire)  #482 (line in Coconut source)


if TYPE_CHECKING:  #496 (line in Coconut source)
    @_coconut_tco  #496 (line in Coconut source)
    def _dialed(end: _End, peer: _Peer, number: int, dialed: _Connected) -> IO[_Connected]:  #496 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #496 (line in Coconut source)
            if _coconut.isinstance(dialed, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(dialed, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #496 (line in Coconut source)
                pass  #496 (line in Coconut source)
            else:  #496 (line in Coconut source)
                _coconut.match_must_be_total(dialed)  #496 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #498 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #499 (line in Coconut source)
        if _coconut.isinstance(dialed, Left):  #498 (line in Coconut source)
            failed = dialed  #498 (line in Coconut source)
            return pure(failed)  #498 (line in Coconut source)
        if _coconut.isinstance(dialed, Right):  #499 (line in Coconut source)
            sock = _coconut.data_fields_tuple(_coconut.fields_of(Right)(dialed))[0]  #499 (line in Coconut source)
            return atomically(readTVar(peer.alive).__bind__(  #499 (line in Coconut source)
                lambda alive: writeTVar(peer.wire, sock if alive else None).__fmap__(const(alive))  #500 (line in Coconut source)
                )).__bind__(lambda alive: (  #501 (line in Coconut source)
                forkIO(_watch(end, peer, sock)).__bind__(lambda _: _open(end, peer, number)) if alive  #502 (line in Coconut source)
                else _close(sock).__fmap__(  #503 (line in Coconut source)
                    const(_cannot(ConnectFailed(), "The connection was lost")))))  #504 (line in Coconut source)


        raise _coconut.NotImplementedError  #496 (line in Coconut source)
else:  #496 (line in Coconut source)
    @_coconut_tco  #496 (line in Coconut source)
    @_coconut_match_params('4 end, peer, number, dialed', {"end": '_End', "peer": '_Peer', "number": 'int', "dialed": '_Connected', "return": 'IO[_Connected]'})  #496 (line in Coconut source)
    def _dialed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #496 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #496 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #496 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #496 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #496 (line in Coconut source)
        if not _coconut_match_check_1:  #498 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #498 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("failed" in _coconut_match_kwargs)):  #498 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("failed")  #498 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #498 (line in Coconut source)
                    _coconut_match_set_name_failed = _coconut_match_temp_1  #498 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #498 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #498 (line in Coconut source)
                        if not _coconut_match_kwargs:  #498 (line in Coconut source)
                            _coconut_match_check_1 = True  #498 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #498 (line in Coconut source)
                        _coconut_match_check_1 = None  #498 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, Left, 'Left', 1, ())  #498 (line in Coconut source)
            if _coconut_match_check_1:  #498 (line in Coconut source)
                failed = _coconut_match_set_name_failed  #498 (line in Coconut source)

                return _coconut_tail_call_of(pure)(failed)  #498 (line in Coconut source)

        if not _coconut_match_check_1:  #499 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #499 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("end" not in _coconut_match_kwargs) and ("peer" not in _coconut_match_kwargs) and ("number" not in _coconut_match_kwargs):  #499 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_args[0]  #499 (line in Coconut source)
                _coconut_match_set_name_peer = _coconut_match_args[1]  #499 (line in Coconut source)
                _coconut_match_set_name_number = _coconut_match_args[2]  #499 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[3]  #499 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #499 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Right, 'Right', 1)  # type: _coconut_matched_fields  #499 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #499 (line in Coconut source)
                        _coconut_match_set_name_sock = _coconut_match_temp_4[0]  #499 (line in Coconut source)
                        if not _coconut_match_kwargs:  #499 (line in Coconut source)
                            _coconut_match_check_1 = True  #499 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #499 (line in Coconut source)
                        _coconut_match_check_1 = None  #499 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Right, 'Right', 1, ())  #499 (line in Coconut source)
            if _coconut_match_check_1:  #499 (line in Coconut source)
                end = _coconut_match_set_name_end  #499 (line in Coconut source)
                peer = _coconut_match_set_name_peer  #499 (line in Coconut source)
                number = _coconut_match_set_name_number  #499 (line in Coconut source)
                sock = _coconut_match_set_name_sock  #499 (line in Coconut source)

                return _coconut_tail_call_of(atomically(readTVar(peer.alive).__bind__(  #499 (line in Coconut source)
                    lambda alive: writeTVar(peer.wire, sock if alive else None).__fmap__(const(alive))  #500 (line in Coconut source)
                    )).__bind__)(lambda alive: (  #501 (line in Coconut source)
                    forkIO(_watch(end, peer, sock)).__bind__(lambda _: _open(end, peer, number)) if alive  #502 (line in Coconut source)
                    else _close(sock).__fmap__(  #503 (line in Coconut source)
                        const(_cannot(ConnectFailed(), "The connection was lost")))))  #504 (line in Coconut source)



        if not _coconut_match_check_1:  #496 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _dialed', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #496 (line in Coconut source)




@do  #509 (line in Coconut source)
@_coconut_lazy_annotated  #510 (line in Coconut source)
async def _open(end: _End, peer: _Peer, number: int) -> IO[_Connected]:  #510 (line in Coconut source)
    await atomically(modifyTVar(peer.outgoing, (_coconut_complex_partial(_coconut.operator.or_, {1: {number}}, 2, ()))))  #511 (line in Coconut source)
    sent = await _write(end, peer, _frame(_OPEN, number))  #512 (line in Coconut source)
    return pure(  #513 (line in Coconut source)
        Right(()) if sent else _cannot(ConnectFailed(), "The connection was lost"))  #514 (line in Coconut source)



if TYPE_CHECKING:  #518 (line in Coconut source)
    @_coconut_tco  #518 (line in Coconut source)
    def _right(x: Either[T.Any, T.Any]) -> Maybe[T.Any]:  #518 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #518 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(x, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #518 (line in Coconut source)
                pass  #518 (line in Coconut source)
            else:  #518 (line in Coconut source)
                _coconut.match_must_be_total(x)  #518 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #520 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #521 (line in Coconut source)
        if _coconut.isinstance(x, Right):  #520 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(x))[0]  #520 (line in Coconut source)
            return Just(_coconut_case_x_0)  #520 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #521 (line in Coconut source)
            return nothing  #521 (line in Coconut source)


        raise _coconut.NotImplementedError  #518 (line in Coconut source)
else:  #518 (line in Coconut source)
    @_coconut_tco  #518 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'Either[T.Any, T.Any]', "return": 'Maybe[T.Any]'})  #518 (line in Coconut source)
    def _right(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #518 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #518 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #518 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #518 (line in Coconut source)
        if not _coconut_match_check_2:  #520 (line in Coconut source)
            if _coconut_match_args_len == 1:  #520 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #520 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #520 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Right, 'Right', 1)  # type: _coconut_matched_fields  #520 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #520 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6[0]  #520 (line in Coconut source)
                        if not _coconut_match_kwargs:  #520 (line in Coconut source)
                            _coconut_match_check_2 = True  #520 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #520 (line in Coconut source)
                        _coconut_match_check_2 = None  #520 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_5, Right, 'Right', 1, ())  #520 (line in Coconut source)
            if _coconut_match_check_2:  #520 (line in Coconut source)
                x = _coconut_match_set_name_x  #520 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #520 (line in Coconut source)

        if not _coconut_match_check_2:  #521 (line in Coconut source)
            if _coconut_match_args_len == 1:  #521 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #521 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #521 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Left, 'Left', 1)  # type: _coconut_matched_fields  #521 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #521 (line in Coconut source)
                        if not _coconut_match_kwargs:  #521 (line in Coconut source)
                            _coconut_match_check_2 = True  #521 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #521 (line in Coconut source)
                        _coconut_match_check_2 = None  #521 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_7, Left, 'Left', 1, ())  #521 (line in Coconut source)
            if _coconut_match_check_2:  #521 (line in Coconut source)

                return nothing  #521 (line in Coconut source)



        if not _coconut_match_check_2:  #518 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _right', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #518 (line in Coconut source)




@_coconut_tco  #524 (line in Coconut source)
def _dial(state: _State, end: _End, peer: _Peer, hints: ConnectHints) -> IO[_Connected]:  #524 (line in Coconut source)
    """A socket to another end point."""  #525 (line in Coconut source)
    return _coconut_tail_call_of(_dial_to)(state, end, peer, hints, decodeEndPointAddress(peer.address))  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dial)  #524 (line in Coconut source)


if TYPE_CHECKING:  #529 (line in Coconut source)
    @_coconut_tco  #529 (line in Coconut source)
    def _dial_to(state: _State, end: _End, peer: _Peer, hints: ConnectHints, where_: Maybe[(_coconut.typing.Tuple[HostName, ServiceName, int])]) -> IO[_Connected]:  #529 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #529 (line in Coconut source)
            if _coconut.isinstance(where_, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #529 (line in Coconut source)
                pass  #529 (line in Coconut source)
            elif _coconut.isinstance(where_, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #529 (line in Coconut source)
                _coconut.match_unhandled(where_)  #529 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(where_))[0]  #529 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 3:  #529 (line in Coconut source)
                    pass  #529 (line in Coconut source)
                else:  #529 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #529 (line in Coconut source)
            else:  #529 (line in Coconut source)
                _coconut.match_must_be_total(where_)  #529 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #537 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #540 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #537 (line in Coconut source)
        if _coconut.is_instance(where_, _coconut_case_instance_0):  #537 (line in Coconut source)
            return pure(  #537 (line in Coconut source)
                _cannot(ConnectFailed(), "Could not parse the address"))  #538 (line in Coconut source)
        if _coconut.isinstance(where_, Just) and _coconut.bool():  #540 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(where_))[0]  #540 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #540 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 3  #540 (line in Coconut source)
            host = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #540 (line in Coconut source)
            port = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #540 (line in Coconut source)
            number = _coconut_case_item_1[2]  # pyright: ignore[reportGeneralTypeIssues]  #540 (line in Coconut source)
            _coconut_where_limit_0 = (  #544 (line in Coconut source)
                hints.connectTimeout if (isinstance)(hints.connectTimeout, Just)  #545 (line in Coconut source)
                else state.params.transportConnectTimeout)  #546 (line in Coconut source)


            return try_(_in_time(_coconut_where_limit_0, _hello(state, end, host, port, number)), (OSError, EOFError)).__fmap__(  #541 (line in Coconut source)
                _after_hello)  #542 (line in Coconut source)

        raise _coconut.NotImplementedError  #529 (line in Coconut source)
else:  #529 (line in Coconut source)
    @_coconut_tco  #529 (line in Coconut source)
    @_coconut_match_params('5 state, end, peer, hints, where_', {"state": '_State', "end": '_End', "peer": '_Peer', "hints": 'ConnectHints', "where_": 'Maybe[(_coconut.typing.Tuple[HostName, ServiceName, int])]', "return": 'IO[_Connected]'})  #529 (line in Coconut source)
    def _dial_to(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #529 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #529 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #529 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #529 (line in Coconut source)
        if not _coconut_match_check_3:  #537 (line in Coconut source)
            if _coconut_match_args_len == 5:  #537 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[4]  #537 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #537 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #537 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #537 (line in Coconut source)
                        if not _coconut_match_kwargs:  #537 (line in Coconut source)
                            _coconut_match_check_3 = True  #537 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #537 (line in Coconut source)
                        _coconut_match_check_3 = None  #537 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_9, Nothing, 'Nothing', 0, ())  #537 (line in Coconut source)
            if _coconut_match_check_3:  #537 (line in Coconut source)

                return _coconut_tail_call_of(pure)(  #537 (line in Coconut source)
                    _cannot(ConnectFailed(), "Could not parse the address"))  #538 (line in Coconut source)

        if not _coconut_match_check_3:  #540 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("state" not in _coconut_match_kwargs) and ("end" not in _coconut_match_kwargs) and ("hints" not in _coconut_match_kwargs):  #540 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[0]  #540 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_args[1]  #540 (line in Coconut source)
                _coconut_match_set_name_hints = _coconut_match_args[3]  #540 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[4]  #540 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #540 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Just, 'Just', 1)  # type: _coconut_matched_fields  #540 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #540 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12[0]  #540 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 3):  #540 (line in Coconut source)
                            _coconut_match_set_name_host = _coconut_match_temp_13[0]  #540 (line in Coconut source)
                            _coconut_match_set_name_port = _coconut_match_temp_13[1]  #540 (line in Coconut source)
                            _coconut_match_set_name_number = _coconut_match_temp_13[2]  #540 (line in Coconut source)
                            if not _coconut_match_kwargs:  #540 (line in Coconut source)
                                _coconut_match_check_3 = True  #540 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #540 (line in Coconut source)
                        _coconut_match_check_3 = None  #540 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_11, Just, 'Just', 1, ())  #540 (line in Coconut source)
            if _coconut_match_check_3:  #540 (line in Coconut source)
                state = _coconut_match_set_name_state  #540 (line in Coconut source)
                end = _coconut_match_set_name_end  #540 (line in Coconut source)
                hints = _coconut_match_set_name_hints  #540 (line in Coconut source)
                host = _coconut_match_set_name_host  #540 (line in Coconut source)
                port = _coconut_match_set_name_port  #540 (line in Coconut source)
                number = _coconut_match_set_name_number  #540 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #540 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(state, end, _, hints, Just((host, port, number)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #540 (line in Coconut source)

                _coconut_where_limit_0 = (hints.connectTimeout if (isinstance)(hints.connectTimeout, Just)  #545 (line in Coconut source)
                    else state.params.transportConnectTimeout)  #546 (line in Coconut source)


                return _coconut_tail_call_of(try_(_in_time(_coconut_where_limit_0, _hello(state, end, host, port, number)), (OSError, EOFError)).__fmap__)(  #541 (line in Coconut source)
                    _after_hello)  #542 (line in Coconut source)


        if not _coconut_match_check_3:  #529 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _dial_to', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_2)  #529 (line in Coconut source)




if TYPE_CHECKING:  #550 (line in Coconut source)
    @_coconut_tco  #550 (line in Coconut source)
    def _after_hello(heard: Either[Exception, Maybe[_Connected]]) -> _Connected:  #550 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #552 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #553 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #554 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #554 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #555 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #555 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(OSError, _coconut.typing.cast(OSError, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #552 (line in Coconut source)
        if _coconut.isinstance(heard, Left) and _coconut.bool():  #552 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(heard))[0]  #552 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_1)  #552 (line in Coconut source)
            _coconut_case_exc_0 = _coconut_case_item_2  #552 (line in Coconut source)
            return _cannot(ConnectNotFound(), str(_coconut_case_exc_0))  #552 (line in Coconut source)
        if _coconut.isinstance(heard, Left):  #553 (line in Coconut source)
            _coconut_case_exc_1 = _coconut_sentinel  #553 (line in Coconut source)
            return _cannot(ConnectFailed(), str(_coconut_case_exc_1))  #553 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #554 (line in Coconut source)
        if _coconut.isinstance(heard, Right) and _coconut.bool():  #554 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(heard))[0]  #554 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_3, _coconut_case_instance_2)  #554 (line in Coconut source)
            return _cannot(ConnectTimeout(), "Timed out")  #554 (line in Coconut source)
        if _coconut.isinstance(heard, Right) and _coconut.bool():  #555 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(heard))[0]  #555 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Just)  #555 (line in Coconut source)
            connected = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_4))[0]  #555 (line in Coconut source)
            return connected  #555 (line in Coconut source)


        raise _coconut.NotImplementedError  #550 (line in Coconut source)
else:  #550 (line in Coconut source)
    @_coconut_tco  #550 (line in Coconut source)
    @_coconut_match_params('1 heard', {"heard": 'Either[Exception, Maybe[_Connected]]', "return": '_Connected'})  #550 (line in Coconut source)
    def _after_hello(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #550 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #550 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #550 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #550 (line in Coconut source)
        if not TYPE_CHECKING:  #550 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_temp_15 = _coconut_sentinel  #550 (line in Coconut source)
        if not _coconut_match_check_4:  #552 (line in Coconut source)
            if _coconut_match_args_len == 1:  #552 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #552 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #552 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_16, Left, 'Left', 1)  # type: _coconut_matched_fields  #552 (line in Coconut source)
                    if (_coconut_match_temp_14 is not None) and ((_coconut.isinstance)(_coconut_match_temp_14[0], OSError)):  #552 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_14[0]  #552 (line in Coconut source)
                        if not _coconut_match_kwargs:  #552 (line in Coconut source)
                            _coconut_match_check_4 = True  #552 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #552 (line in Coconut source)
                        _coconut_match_check_4 = None  #552 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_16, Left, 'Left', 1, ())  #552 (line in Coconut source)
            if _coconut_match_check_4:  #552 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #552 (line in Coconut source)

                return _coconut_tail_call_of(_cannot)(ConnectNotFound(), str(exc))  #552 (line in Coconut source)

        if not _coconut_match_check_4:  #553 (line in Coconut source)
            if _coconut_match_args_len == 1:  #553 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #553 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_14 is _coconut_match_temp_17 or _coconut.isinstance(_coconut_match_temp_17, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #553 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Left, 'Left', 1) if TYPE_CHECKING or _coconut_match_temp_14 is not _coconut_match_temp_17 else _coconut_match_temp_17  # type: _coconut_matched_fields  #553 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #553 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_18[0]  #553 (line in Coconut source)
                        if not _coconut_match_kwargs:  #553 (line in Coconut source)
                            _coconut_match_check_4 = True  #553 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #553 (line in Coconut source)
                        _coconut_match_check_4 = None  #553 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_17, Left, 'Left', 1, ())  #553 (line in Coconut source)
            if _coconut_match_check_4:  #553 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #553 (line in Coconut source)

                return _coconut_tail_call_of(_cannot)(ConnectFailed(), str(exc))  #553 (line in Coconut source)

        if not _coconut_match_check_4:  #554 (line in Coconut source)
            if not TYPE_CHECKING:  #554 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))) if _coconut_match_args_len == 1 else False  #554 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #554 (line in Coconut source)
                if _coconut_match_args_len == 1:  #554 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #554 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_19, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #554 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_19, Right, 'Right', 1)  # type: _coconut_matched_fields  #554 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #554 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_temp_15[0]  #554 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_20, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #554 (line in Coconut source)
                                _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #554 (line in Coconut source)
                                if _coconut_match_temp_21 is not None:  #554 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #554 (line in Coconut source)
                                        _coconut_match_check_4 = True  #554 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #554 (line in Coconut source)
                                    _coconut_match_check_4 = None  #554 (line in Coconut source)
                                    _coconut_match_left_out_3 = (_coconut_match_temp_20, Nothing, 'Nothing', 0, ())  #554 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #554 (line in Coconut source)
                            _coconut_match_check_4 = None  #554 (line in Coconut source)
                            _coconut_match_left_out_3 = (_coconut_match_temp_19, Right, 'Right', 1, ())  #554 (line in Coconut source)
                if _coconut_match_check_4:  #554 (line in Coconut source)

                    return _coconut_tail_call_of(_cannot)(ConnectTimeout(), "Timed out")  #554 (line in Coconut source)

        if not _coconut_match_check_4:  #555 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #555 (line in Coconut source)
                if _coconut_match_args_len == 1:  #555 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #555 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_22, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #555 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_15 is not _coconut_match_temp_22 else _coconut_match_temp_22  # type: _coconut_matched_fields  #555 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #555 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut_match_temp_23[0]  #555 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_24, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #555 (line in Coconut source)
                                _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Just, 'Just', 1)  # type: _coconut_matched_fields  #555 (line in Coconut source)
                                if _coconut_match_temp_25 is not None:  #555 (line in Coconut source)
                                    _coconut_match_set_name_connected = _coconut_match_temp_25[0]  #555 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #555 (line in Coconut source)
                                        _coconut_match_check_4 = True  #555 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #555 (line in Coconut source)
                                    _coconut_match_check_4 = None  #555 (line in Coconut source)
                                    _coconut_match_left_out_3 = (_coconut_match_temp_24, Just, 'Just', 1, ())  #555 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #555 (line in Coconut source)
                            _coconut_match_check_4 = None  #555 (line in Coconut source)
                            _coconut_match_left_out_3 = (_coconut_match_temp_22, Right, 'Right', 1, ())  #555 (line in Coconut source)
                if _coconut_match_check_4:  #555 (line in Coconut source)
                    connected = _coconut_match_set_name_connected  #555 (line in Coconut source)

                    return connected  #555 (line in Coconut source)



        if not _coconut_match_check_4:  #550 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after_hello', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_3)  #550 (line in Coconut source)




if TYPE_CHECKING:  #558 (line in Coconut source)
    @_coconut_tco  #558 (line in Coconut source)
    def _in_time(limit: Maybe[int], action: IO[T.Any]) -> IO[Maybe[T.Any]]:  #558 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #558 (line in Coconut source)
            if _coconut.isinstance(limit, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(limit, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #558 (line in Coconut source)
                pass  #558 (line in Coconut source)
            else:  #558 (line in Coconut source)
                _coconut.match_must_be_total(limit)  #558 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #560 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #561 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #560 (line in Coconut source)
        if _coconut.is_instance(limit, _coconut_case_instance_3):  #560 (line in Coconut source)
            return action.__fmap__(Just)  #560 (line in Coconut source)
        if _coconut.isinstance(limit, Just):  #561 (line in Coconut source)
            us = _coconut.data_fields_tuple(_coconut.fields_of(Just)(limit))[0]  #561 (line in Coconut source)
            return timeout(us, action)  #561 (line in Coconut source)


        raise _coconut.NotImplementedError  #558 (line in Coconut source)
else:  #558 (line in Coconut source)
    @_coconut_tco  #558 (line in Coconut source)
    @_coconut_match_params('1 limit, action', {"limit": 'Maybe[int]', "action": 'IO[T.Any]', "return": 'IO[Maybe[T.Any]]'})  #558 (line in Coconut source)
    def _in_time(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #558 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #558 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #558 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #558 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #558 (line in Coconut source)
        if not _coconut_match_check_5:  #560 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #560 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)):  #560 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #560 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #560 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #560 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_26, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #560 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_27  #560 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #560 (line in Coconut source)
                        if not _coconut_match_kwargs:  #560 (line in Coconut source)
                            _coconut_match_check_5 = True  #560 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #560 (line in Coconut source)
                        _coconut_match_check_5 = None  #560 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_26, Nothing, 'Nothing', 0, ())  #560 (line in Coconut source)
            if _coconut_match_check_5:  #560 (line in Coconut source)
                action = _coconut_match_set_name_action  #560 (line in Coconut source)

                return _coconut_tail_call_of(action.__fmap__)(Just)  #560 (line in Coconut source)

        if not _coconut_match_check_5:  #561 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #561 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)):  #561 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #561 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #561 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #561 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_29, Just, 'Just', 1)  # type: _coconut_matched_fields  #561 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_30  #561 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #561 (line in Coconut source)
                        _coconut_match_set_name_us = _coconut_match_temp_31[0]  #561 (line in Coconut source)
                        if not _coconut_match_kwargs:  #561 (line in Coconut source)
                            _coconut_match_check_5 = True  #561 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #561 (line in Coconut source)
                        _coconut_match_check_5 = None  #561 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_29, Just, 'Just', 1, ())  #561 (line in Coconut source)
            if _coconut_match_check_5:  #561 (line in Coconut source)
                us = _coconut_match_set_name_us  #561 (line in Coconut source)
                action = _coconut_match_set_name_action  #561 (line in Coconut source)

                return _coconut_tail_call_of(timeout)(us, action)  #561 (line in Coconut source)



        if not _coconut_match_check_5:  #558 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _in_time', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_4)  #558 (line in Coconut source)




def _options(params: TCPParameters) -> T.List[(_coconut.typing.Tuple[SocketOption, int])]:  #564 (line in Coconut source)
    return ([(NoDelay, 1),] if params.tcpNoDelay else []  #565 (line in Coconut source)
        ) + ([(KeepAlive, 1),] if params.tcpKeepAlive else []) + [  #566 (line in Coconut source)
        (UserTimeout, ms) for ms in params.tcpUserTimeout.__toList__()]  #567 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_options)  #564 (line in Coconut source)


@do  #571 (line in Coconut source)
@_coconut_lazy_annotated  #572 (line in Coconut source)
async def _hello(  #572 (line in Coconut source)
    state: _State,  #573 (line in Coconut source)
    end: _End,  #574 (line in Coconut source)
    host: HostName,  #575 (line in Coconut source)
    port: ServiceName,  #576 (line in Coconut source)
    number: int  #577 (line in Coconut source)
    ) -> IO[_Connected]:  #578 (line in Coconut source)
    info = await resolve(Stream, Just(host), port, [], (_coconut.operator.itemgetter((0))))  #579 (line in Coconut source)
    return bracketOnError(  #580 (line in Coconut source)
        openClientSocketWithOptions(_options(state.params), info),  #581 (line in Coconut source)
        _close,  #582 (line in Coconut source)
        lambda sock: _introduce(sock, end.address.endPointAddressToByteString, number))  #583 (line in Coconut source)



@do  #587 (line in Coconut source)
@_coconut_lazy_annotated  #588 (line in Coconut source)
async def _introduce(sock: Socket, ours: bytes, number: int) -> IO[_Connected]:  #588 (line in Coconut source)
    await sendMany(sock, [_MAGIC, _struct.pack(">II", number, len(ours)), ours])  #589 (line in Coconut source)
    answer = await _Reader(sock).take(1)  #590 (line in Coconut source)
    if answer == _WELCOME:  #591 (line in Coconut source)
        return pure(Right(sock))  #592 (line in Coconut source)
    await _close(sock)  #593 (line in Coconut source)
    return pure(  #594 (line in Coconut source)
        _cannot(ConnectNotFound(), "No such end point") if answer == _NOT_FOUND  #595 (line in Coconut source)
        else _cannot(ConnectFailed(), "Refused"))  #596 (line in Coconut source)



@_coconut_tco  #600 (line in Coconut source)
def _watch(end: _End, peer: _Peer, wire: Socket) -> IO[Unit]:  #600 (line in Coconut source)
    """Wait for the other side to close a socket, which is all that arrives on one that was made from here."""  #601 (line in Coconut source)
    return _coconut_tail_call_of(try_(recv(wire, 1), OSError).__bind__)(  #602 (line in Coconut source)
        lambda heard: _lose(end, peer, either(str, const("the connection was closed"), heard)))  #603 (line in Coconut source)


# Connections:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_watch)  #600 (line in Coconut source)


@_coconut_tco  #610 (line in Coconut source)
def _write_now(peer: _Peer, frame: _coconut.typing.Sequence[bytes]) -> IO[Unit]:  #610 (line in Coconut source)
    return _coconut_tail_call_of(readTVarIO(peer.wire).__bind__)(  #610 (line in Coconut source)
        lambda wire: pure(()) if wire is None else sendMany(wire, frame))  #611 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_now)  #610 (line in Coconut source)


@_coconut_tco  #615 (line in Coconut source)
def _write(end: _End, peer: _Peer, frame: _coconut.typing.Sequence[bytes]) -> IO[bool]:  #615 (line in Coconut source)
    """Whether some frame could be sent, for whoever's turn it is."""  #616 (line in Coconut source)
    # (half of a frame would make no sense of the rest)
    return _coconut_tail_call_of(try_(  #618 (line in Coconut source)
        (onException)(_write_now(peer, frame), _lose(end, peer, "interrupted")), OSError  #619 (line in Coconut source)
        ).__fmap__)(isRight)  #620 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #615 (line in Coconut source)


@do  #623 (line in Coconut source)
@_coconut_lazy_annotated  #624 (line in Coconut source)
async def _send(  #624 (line in Coconut source)
    end: _End,  #625 (line in Coconut source)
    peer: _Peer,  #626 (line in Coconut source)
    number: int,  #627 (line in Coconut source)
    payload: _coconut.typing.Sequence[bytes]  #628 (line in Coconut source)
    ) -> IO[Either[TransportError[SendErrorCode], Unit]]:  #629 (line in Coconut source)
    alive, known, is_open = await atomically(readTVar(peer.alive).__bind__(  #630 (line in Coconut source)
        lambda alive: readTVar(peer.outgoing).__bind__(  #631 (line in Coconut source)
            lambda known: readTVar(end.is_open).__fmap__(lambda is_open: (alive, known, is_open)))))  #632 (line in Coconut source)
    if number not in known:  #635 (line in Coconut source)
        return pure(Left(TransportError(SendClosed(), "Connection closed")))  #636 (line in Coconut source)
    if not (alive and is_open):  #637 (line in Coconut source)
        return pure(Left(TransportError(SendFailed(), "Connection lost")))  #638 (line in Coconut source)
    sent = await withMVar(  #639 (line in Coconut source)
        peer.turn, lambda _: _write(end, peer, _frame(_DATA, number, payload)))  #640 (line in Coconut source)
    return pure(  #642 (line in Coconut source)
        Right(()) if sent else Left(TransportError(SendFailed(), "Connection lost")))  #643 (line in Coconut source)



@do  #647 (line in Coconut source)
@_coconut_lazy_annotated  #648 (line in Coconut source)
async def _close_one(end: _End, peer: _Peer, number: int) -> IO[Unit]:  #648 (line in Coconut source)
    was_open = await atomically(readTVar(peer.outgoing).__bind__(  #649 (line in Coconut source)
        lambda known: writeTVar(peer.outgoing, known - {number}).__bind__(  #650 (line in Coconut source)
            lambda _: readTVar(peer.alive).__fmap__(lambda alive: alive and number in known))))  #651 (line in Coconut source)
    return withMVar(peer.turn, lambda _: (  #654 (line in Coconut source)
        _write(end, peer, _frame(_CLOSE, number)).__fmap__(const(()))  #655 (line in Coconut source)
        )) if was_open else pure(())  #656 (line in Coconut source)


# Listening:



@do  #662 (line in Coconut source)
@_coconut_lazy_annotated  #663 (line in Coconut source)
async def _accept_all(state: _State, server: Socket) -> IO[T.Any]:  #663 (line in Coconut source)
    accepted = await try_(accept(server), OSError)  #664 (line in Coconut source)
    await _serve(state, accepted)  #665 (line in Coconut source)
    return _accept_all(state, server)  #666 (line in Coconut source)



if TYPE_CHECKING:  #669 (line in Coconut source)
    @_coconut_tco  #669 (line in Coconut source)
    def _serve(state: _State, accepted: Either[OSError, (_coconut.typing.Tuple[Socket, SockAddr])]) -> IO[T.Any]:  #669 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #669 (line in Coconut source)
            if _coconut.isinstance(accepted, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #669 (line in Coconut source)
                pass  #669 (line in Coconut source)
            elif _coconut.isinstance(accepted, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #669 (line in Coconut source)
                _coconut.match_unhandled(accepted)  #669 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(accepted))[0]  #669 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 2:  #669 (line in Coconut source)
                    pass  #669 (line in Coconut source)
                else:  #669 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #669 (line in Coconut source)
            else:  #669 (line in Coconut source)
                _coconut.match_must_be_total(accepted)  #669 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #671 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #672 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #673 (line in Coconut source)
        if _coconut.isinstance(accepted, Left):  #671 (line in Coconut source)
            _coconut_case_exc_2 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(accepted))[0]  #671 (line in Coconut source)
            if isTransientAcceptError(_coconut_case_exc_2):  #671 (line in Coconut source)
                return pure(())  #671 (line in Coconut source)
        if _coconut.isinstance(accepted, Left):  #672 (line in Coconut source)
            _coconut_case_exc_3 = _coconut_sentinel  #672 (line in Coconut source)
            return throwIO(_coconut_case_exc_3)  #672 (line in Coconut source)
        if _coconut.isinstance(accepted, Right) and _coconut.bool():  #673 (line in Coconut source)
            sock = _coconut_sentinel  #673 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(accepted))[0]  #673 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_5, (_coconut.str, _coconut.bytes))  #673 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 2  #673 (line in Coconut source)
            return forkIO(  #673 (line in Coconut source)
                (finally_)((catch)(_meet(state, sock), _coconut_partial(_ended, state)), _close(sock)))  #674 (line in Coconut source)


        raise _coconut.NotImplementedError  #669 (line in Coconut source)
else:  #669 (line in Coconut source)
    @_coconut_tco  #669 (line in Coconut source)
    @_coconut_match_params('2 state, accepted', {"state": '_State', "accepted": 'Either[OSError, (_coconut.typing.Tuple[Socket, SockAddr])]', "return": 'IO[T.Any]'})  #669 (line in Coconut source)
    def _serve(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #669 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #669 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #669 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #669 (line in Coconut source)
        if not TYPE_CHECKING:  #669 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_sentinel  #669 (line in Coconut source)
        if not _coconut_match_check_6:  #671 (line in Coconut source)
            if _coconut_match_args_len == 2:  #671 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1]  #671 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #671 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_33, Left, 'Left', 1)  # type: _coconut_matched_fields  #671 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #671 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_32[0]  #671 (line in Coconut source)
                        if not _coconut_match_kwargs:  #671 (line in Coconut source)
                            _coconut_match_check_6 = True  #671 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #671 (line in Coconut source)
                        _coconut_match_check_6 = None  #671 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_33, Left, 'Left', 1, ())  #671 (line in Coconut source)
            if _coconut_match_check_6:  #671 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #671 (line in Coconut source)
                if isTransientAcceptError(exc):  #671 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(())  #671 (line in Coconut source)
                else:  #671 (line in Coconut source)
                    _coconut_match_check_6 = False  #671 (line in Coconut source)

        if not _coconut_match_check_6:  #672 (line in Coconut source)
            if _coconut_match_args_len == 2:  #672 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1]  #672 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_32 is _coconut_match_temp_34 or _coconut.isinstance(_coconut_match_temp_34, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #672 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, Left, 'Left', 1) if TYPE_CHECKING or _coconut_match_temp_32 is not _coconut_match_temp_34 else _coconut_match_temp_34  # type: _coconut_matched_fields  #672 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #672 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_35[0]  #672 (line in Coconut source)
                        if not _coconut_match_kwargs:  #672 (line in Coconut source)
                            _coconut_match_check_6 = True  #672 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #672 (line in Coconut source)
                        _coconut_match_check_6 = None  #672 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_34, Left, 'Left', 1, ())  #672 (line in Coconut source)
            if _coconut_match_check_6:  #672 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #672 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(exc)  #672 (line in Coconut source)

        if not _coconut_match_check_6:  #673 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("state" not in _coconut_match_kwargs):  #673 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[0]  #673 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1]  #673 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #673 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, Right, 'Right', 1)  # type: _coconut_matched_fields  #673 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #673 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_temp_37[0]  #673 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_38, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_38) == 2):  #673 (line in Coconut source)
                            _coconut_match_set_name_sock = _coconut_match_temp_38[0]  #673 (line in Coconut source)
                            if not _coconut_match_kwargs:  #673 (line in Coconut source)
                                _coconut_match_check_6 = True  #673 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #673 (line in Coconut source)
                        _coconut_match_check_6 = None  #673 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_36, Right, 'Right', 1, ())  #673 (line in Coconut source)
            if _coconut_match_check_6:  #673 (line in Coconut source)
                state = _coconut_match_set_name_state  #673 (line in Coconut source)
                sock = _coconut_match_set_name_sock  #673 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)):  #673 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(state, Right((sock, _)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #673 (line in Coconut source)

                return _coconut_tail_call_of(forkIO)(  #673 (line in Coconut source)
                    (finally_)((catch)  #674 (line in Coconut source)
                    (  #673 (line in Coconut source)
                    _meet(state, sock), _coconut_partial(_ended, state)), _close(sock)))  #674 (line in Coconut source)



        if not _coconut_match_check_6:  #669 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _serve', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_5)  #669 (line in Coconut source)




if TYPE_CHECKING:  #678 (line in Coconut source)
    @_coconut_tco  #678 (line in Coconut source)
    def _ended(state: _State, exc: Exception) -> IO[T.Any]:  #678 (line in Coconut source)

        if _coconut.bool():  #681 (line in Coconut source)
            return pure(())  #681 (line in Coconut source)
        _coconut_case_exc_4 = _coconut_sentinel  #682 (line in Coconut source)
        return state.params.tcpServerExceptionHandler(_coconut_case_exc_4)  #682 (line in Coconut source)


else:  #678 (line in Coconut source)
    @_coconut_tco  #678 (line in Coconut source)
    @_coconut_match_params('0 state, exc', {"state": '_State', "exc": 'Exception', "return": 'IO[T.Any]'})  #678 (line in Coconut source)
    def _ended(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #678 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #678 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #678 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #678 (line in Coconut source)
        # (someone hanging up isn't an error of ours, whatever they were in the middle of)
        if not _coconut_match_check_7:  #681 (line in Coconut source)
            if _coconut_match_args_len == 2:  #681 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[1], (OSError, EOFError)):  #681 (line in Coconut source)
                    if not _coconut_match_kwargs:  #681 (line in Coconut source)
                        _coconut_match_check_7 = True  #681 (line in Coconut source)
            if _coconut_match_check_7:  #681 (line in Coconut source)

                return _coconut_tail_call_of(pure)(())  #681 (line in Coconut source)

        if not _coconut_match_check_7:  #682 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("exc" in _coconut_match_kwargs)):  #682 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("state")  #682 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("exc")  #682 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_39  #682 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_40  #682 (line in Coconut source)
                if not _coconut_match_kwargs:  #682 (line in Coconut source)
                    _coconut_match_check_7 = True  #682 (line in Coconut source)
            if _coconut_match_check_7:  #682 (line in Coconut source)
                state = _coconut_match_set_name_state  #682 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #682 (line in Coconut source)

                return _coconut_tail_call_of(state.params.tcpServerExceptionHandler)(exc)  #682 (line in Coconut source)



        if _coconut_match_check_7 is False:  #678 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _ended', _coconut_match_args, _coconut_match_kwargs)  #678 (line in Coconut source)




@do  #685 (line in Coconut source)
@_coconut_lazy_annotated  #686 (line in Coconut source)
async def _meet(state: _State, sock: Socket) -> IO[T.Any]:  #686 (line in Coconut source)
    reader = _Reader(sock)  #687 (line in Coconut source)
    met = await _in_time(  #688 (line in Coconut source)
        state.params.transportConnectTimeout, _heard_hello(state, reader))  #689 (line in Coconut source)
    return maybe(pure(()), _coconut_partial(_welcome, state, reader), met)  #691 (line in Coconut source)



@do  #694 (line in Coconut source)
@_coconut_lazy_annotated  #695 (line in Coconut source)
async def _heard_hello(state: _State, reader: _Reader) -> IO[(_coconut.typing.Tuple[int, bytes])]:  #695 (line in Coconut source)
    magic = await reader.take(len(_MAGIC))  #696 (line in Coconut source)
    number, size = _struct.unpack(">II", await reader.take(8))  #697 (line in Coconut source)
    if magic != _MAGIC or size > state.params.tcpMaxAddressLength:  #698 (line in Coconut source)
        return throwIO(EOFError("something else connected"))  #699 (line in Coconut source)
    return reader.take(size).__fmap__(lambda address: (number, address))  #700 (line in Coconut source)



@do  #703 (line in Coconut source)
@_coconut_lazy_annotated  #704 (line in Coconut source)
async def _welcome(state: _State, reader: _Reader, hello: (_coconut.typing.Tuple[int, bytes])) -> IO[T.Any]:  #704 (line in Coconut source)
    number, theirs = hello  #705 (line in Coconut source)
    address = EndPointAddress(theirs)  #706 (line in Coconut source)
    end = (({} if (__coconut_none_coalesce_0__ := (await readTVarIO(state.ends))) is None else __coconut_none_coalesce_0__)).get(number)  #707 (line in Coconut source)
    if end is None or not await readTVarIO(end.is_open):  #708 (line in Coconut source)
        return sendMany(reader.sock, [_NOT_FOUND,])  #709 (line in Coconut source)
    if state.params.tcpCheckPeerHost and not await _is_from(reader.sock, address):  #710 (line in Coconut source)
        return sendMany(reader.sock, [_REFUSED,])  #711 (line in Coconut source)
    before = await _peer(end, address)  #712 (line in Coconut source)
    if before is not None and (await readTVarIO(before.incoming)) is not None:  #713 (line in Coconut source)
        # (they noticed that the connections were lost before this side did)
        await _lose(end, before, "connected again")  #715 (line in Coconut source)
    peer = await _peer(end, address)  #716 (line in Coconut source)
    if peer is None:  #717 (line in Coconut source)
        return sendMany(reader.sock, [_NOT_FOUND,])  #718 (line in Coconut source)
    await atomically(writeTVar(peer.incoming, reader.sock))  #719 (line in Coconut source)
    await sendMany(reader.sock, [_WELCOME,])  #720 (line in Coconut source)
    heard = await try_(_hear(state, end, peer, reader, frozendict()), Exception)  #721 (line in Coconut source)
    return _after(end, peer, heard)  #722 (line in Coconut source)



@do  #725 (line in Coconut source)
@_coconut_lazy_annotated  #726 (line in Coconut source)
async def _is_from(sock: Socket, address: EndPointAddress) -> IO[bool]:  #726 (line in Coconut source)
    actual = await getPeerName(sock)  #727 (line in Coconut source)
    claimed = decodeEndPointAddress(address)  #728 (line in Coconut source)
    known = await try_(maybe(  #729 (line in Coconut source)
        pure([]),  #730 (line in Coconut source)
        lambda found: getAddrInfo(nothing, Just(found[0]), Just(found[1])).__fmap__(  #731 (line in Coconut source)
            lambda infos: [_host(info.addrAddress) for info in infos]),  #732 (line in Coconut source)
        claimed)  #734 (line in Coconut source)
        , OSError)  #735 (line in Coconut source)
    return pure(_host(actual) in maybe([], ident, _right(known)))  #736 (line in Coconut source)



def _host(addr: SockAddr) -> T.Any:  # type: ignore  #739 (line in Coconut source)
    return [x for name, x in zip(type(addr)._fields, addr) if name != "port"][0]  # type: ignore  #739 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_host)  # type: ignore  #739 (line in Coconut source)


@do  #744 (line in Coconut source)
@_coconut_lazy_annotated  #745 (line in Coconut source)
async def _hear(  #745 (line in Coconut source)
    state: _State,  #746 (line in Coconut source)
    end: _End,  #747 (line in Coconut source)
    peer: _Peer,  #748 (line in Coconut source)
    reader: _Reader,  #749 (line in Coconut source)
    numbers: T.Mapping[int, ConnectionId]  #750 (line in Coconut source)
    ) -> IO[Unit]:  #751 (line in Coconut source)
    """Turn frames into events, until the other end point closes. (Its numbers for its connections aren't this one's.)"""  #752 (line in Coconut source)
    kind, theirs, size = _HEAD.unpack(await reader.take(_HEAD.size))  #753 (line in Coconut source)
    if size > state.params.tcpMaxReceiveLength:  #754 (line in Coconut source)
        return throwIO(EOFError("something too long was sent"))  #755 (line in Coconut source)
    payload = await reader.take(size)  #756 (line in Coconut source)
    if kind == _BYE:  #757 (line in Coconut source)
        return pure(())  #758 (line in Coconut source)
    if kind == _OPEN:  #759 (line in Coconut source)
        ours = await atomically(_heard_open(end, peer))  #760 (line in Coconut source)
        return _hear(state, end, peer, reader, frozendict({**numbers, theirs: ours}))  #761 (line in Coconut source)
    if theirs not in numbers:  #762 (line in Coconut source)
        return throwIO(EOFError("there's no such connection"))  #763 (line in Coconut source)
    if kind == _DATA:  #764 (line in Coconut source)
        await _post(end, Received(numbers[theirs], [payload,]))  #765 (line in Coconut source)
        return _hear(state, end, peer, reader, numbers)  #766 (line in Coconut source)
    await atomically(_heard_close(end, peer, numbers[theirs]))  #767 (line in Coconut source)
    return _hear(state, end, peer, reader, frozendict(  #768 (line in Coconut source)
        ((n, ours) for n, ours in numbers.items() if n != theirs)))  #769 (line in Coconut source)



@do  #773 (line in Coconut source)
@_coconut_lazy_annotated  #774 (line in Coconut source)
async def _heard_open(end: _End, peer: _Peer) -> STM[int]:  #774 (line in Coconut source)
    number = (await readTVar(end.last)) + 1  #775 (line in Coconut source)
    await writeTVar(end.last, number)  #776 (line in Coconut source)
    await modifyTVar(peer.heard, (_coconut_complex_partial(_coconut.operator.or_, {1: {number}}, 2, ())))  #777 (line in Coconut source)
    await writeTQueue(  #778 (line in Coconut source)
        end.events, ConnectionOpened(number, ReliableOrdered(), peer.address))  #779 (line in Coconut source)
    return STM.__pure__(number)  #781 (line in Coconut source)



@do  #784 (line in Coconut source)
@_coconut_lazy_annotated  #785 (line in Coconut source)
async def _heard_close(end: _End, peer: _Peer, number: int) -> STM[Unit]:  #785 (line in Coconut source)
    await modifyTVar(peer.heard, (_coconut_complex_partial(_coconut_minus, {1: {number}}, 2, ())))  #786 (line in Coconut source)
    return writeTQueue(end.events, ConnectionClosed(number))  #787 (line in Coconut source)



if TYPE_CHECKING:  #790 (line in Coconut source)
    @_coconut_tco  #790 (line in Coconut source)
    def _after(end: _End, peer: _Peer, heard: Either[Exception, Unit]) -> IO[Unit]:  #790 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #790 (line in Coconut source)
            if _coconut.isinstance(heard, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(heard, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #790 (line in Coconut source)
                pass  #790 (line in Coconut source)
            else:  #790 (line in Coconut source)
                _coconut.match_must_be_total(heard)  #790 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #792 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #794 (line in Coconut source)
        if _coconut.isinstance(heard, Left):  #792 (line in Coconut source)
            exc = _coconut.data_fields_tuple(_coconut.fields_of(Left)(heard))[0]  #792 (line in Coconut source)
            return _lose(end, peer, str(exc))  #792 (line in Coconut source)
        # Its connections are closed, but the ones from here to it are lost:
        if _coconut.isinstance(heard, Right):  #794 (line in Coconut source)
            return atomically(_heard_goodbye(end, peer)).__bind__(  #794 (line in Coconut source)
                lambda _: _lose(end, peer, "the end point was closed"))  #795 (line in Coconut source)


        raise _coconut.NotImplementedError  #790 (line in Coconut source)
else:  #790 (line in Coconut source)
    @_coconut_tco  #790 (line in Coconut source)
    @_coconut_match_params('3 end, peer, heard', {"end": '_End', "peer": '_Peer', "heard": 'Either[Exception, Unit]', "return": 'IO[Unit]'})  #790 (line in Coconut source)
    def _after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #790 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #790 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #790 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #790 (line in Coconut source)
        if not _coconut_match_check_8:  #792 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("end" not in _coconut_match_kwargs) and ("peer" not in _coconut_match_kwargs):  #792 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_args[0]  #792 (line in Coconut source)
                _coconut_match_set_name_peer = _coconut_match_args[1]  #792 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[2]  #792 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #792 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, Left, 'Left', 1)  # type: _coconut_matched_fields  #792 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #792 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_42[0]  #792 (line in Coconut source)
                        if not _coconut_match_kwargs:  #792 (line in Coconut source)
                            _coconut_match_check_8 = True  #792 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_42 is None:  #792 (line in Coconut source)
                        _coconut_match_check_8 = None  #792 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_41, Left, 'Left', 1, ())  #792 (line in Coconut source)
            if _coconut_match_check_8:  #792 (line in Coconut source)
                end = _coconut_match_set_name_end  #792 (line in Coconut source)
                peer = _coconut_match_set_name_peer  #792 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #792 (line in Coconut source)

                return _coconut_tail_call_of(_lose)(end, peer, str(exc))  #792 (line in Coconut source)


        if not _coconut_match_check_8:  #794 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("end" not in _coconut_match_kwargs) and ("peer" not in _coconut_match_kwargs):  #794 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_args[0]  #794 (line in Coconut source)
                _coconut_match_set_name_peer = _coconut_match_args[1]  #794 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[2]  #794 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #794 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, Right, 'Right', 1)  # type: _coconut_matched_fields  #794 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #794 (line in Coconut source)
                        if not _coconut_match_kwargs:  #794 (line in Coconut source)
                            _coconut_match_check_8 = True  #794 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_44 is None:  #794 (line in Coconut source)
                        _coconut_match_check_8 = None  #794 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_43, Right, 'Right', 1, ())  #794 (line in Coconut source)
            if _coconut_match_check_8:  #794 (line in Coconut source)
                end = _coconut_match_set_name_end  #794 (line in Coconut source)
                peer = _coconut_match_set_name_peer  #794 (line in Coconut source)

                return _coconut_tail_call_of(atomically(_heard_goodbye(end, peer)).__bind__)(  #794 (line in Coconut source)
                    lambda _: _lose(end, peer, "the end point was closed"))  #795 (line in Coconut source)



        if not _coconut_match_check_8:  #790 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_8 is None and _coconut_match_left_out_6)  #790 (line in Coconut source)




@do  #799 (line in Coconut source)
@_coconut_lazy_annotated  #800 (line in Coconut source)
async def _heard_goodbye(end: _End, peer: _Peer) -> STM[Unit]:  #800 (line in Coconut source)
    if not await readTVar(peer.alive):  #801 (line in Coconut source)
        return STM.__pure__(())  #802 (line in Coconut source)
    numbers = await readTVar(peer.heard)  #803 (line in Coconut source)
    return mapM_(_coconut_partial(_heard_close, end, peer), sorted(numbers))  #804 (line in Coconut source)



__all__ = [  #807 (line in Coconut source)
    "createTransport",  #808 (line in Coconut source)
    "TCPAddr",  #809 (line in Coconut source)
    "defaultTCPAddr",  #810 (line in Coconut source)
    "TCPParameters",  #811 (line in Coconut source)
    "defaultTCPParameters",  #812 (line in Coconut source)
    "encodeEndPointAddress",  #813 (line in Coconut source)
    "decodeEndPointAddress"]  #814 (line in Coconut source)
