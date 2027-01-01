#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd08534f6

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../../prelude-source/Control/Distributed/Process/Backend/SimpleLocalnet.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Distributed.Process.Backend.SimpleLocalnet (the
distributed-process-simplelocalnet package): nodes that find each other on a
local network by themselves, by UDP multicast.

    @do
    async def main(role: str, host: str, port: str) -> IO[Unit]:
        backend = await initializeBackend(host, port, initRemoteTable)
        return (
            startMaster(backend, slaves => say(f"{len(slaves)} slaves")) if role == "master"
            else startSlave(backend)
        )

A slave waits until a master spawns something on it, and ends with
terminateSlave. What it logs goes to the master.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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



import sys as _sys  #18 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #19 (line in Coconut source)

import prelude.Control.Distributed.Process.Node as _Node  #21 (line in Coconut source)
from prelude.base.classes import pure  #22 (line in Coconut source)
from prelude.base.do_notation import do  #23 (line in Coconut source)
from prelude.base.foldable import mapM_  #24 (line in Coconut source)
from prelude.base.io import IO  #25 (line in Coconut source)
from prelude.base.types import either  #26 (line in Coconut source)
from prelude.base.types import Just  #26 (line in Coconut source)
from prelude.base.types import Maybe  #26 (line in Coconut source)
from prelude.base.types import nothing  #26 (line in Coconut source)
from prelude.base.types import Right  #26 (line in Coconut source)
from prelude.base.types import Unit  #26 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #27 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #27 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #27 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import getSelfPid  #28 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import match  #28 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import matchIf  #28 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import monitor  #28 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import monitorNode  #28 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import newChan  #28 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import nsend  #28 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import nsendRemote  #28 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import receiveChan  #28 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import receiveWait  #28 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import register  #28 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import reregister  #28 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import send  #28 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import unmonitor  #28 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import whereis  #28 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import whereisRemoteAsync  #28 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import NodeId  #46 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import NodeMonitorNotification  #46 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import Process  #46 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import ProcessId  #46 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import ProcessMonitorNotification  #46 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import ProcessRegistrationException  #46 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import WhereIsReply  #46 (line in Coconut source)
from prelude.Control.Distributed.Process.Node import LocalNode  #55 (line in Coconut source)
from prelude.Control.Distributed.Process.Serializable import decode  #56 (line in Coconut source)
from prelude.Control.Distributed.Process.Serializable import encode  #56 (line in Coconut source)
from prelude.Control.Distributed.Static import RemoteTable  #57 (line in Coconut source)
from prelude.Control.Exception import throwIO  #58 (line in Coconut source)
from prelude.Control.Monad import mapM  #59 (line in Coconut source)
from prelude.Control.Monad import replicateM  #59 (line in Coconut source)
from prelude.Control.Monad import when  #59 (line in Coconut source)
from prelude.Control.Monad.Catch import bracket  #60 (line in Coconut source)
from prelude.Control.Monad.Catch import finally_  #60 (line in Coconut source)
from prelude.Control.Monad.Catch import try_  #60 (line in Coconut source)
from prelude.Control.Monad.IO.Class import liftIO  #61 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #62 (line in Coconut source)
from prelude.Control.Monad.STM import modifyTVar  #62 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #62 (line in Coconut source)
from prelude.Control.Monad.STM import readTVarIO  #62 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #62 (line in Coconut source)
from prelude.Data.Either import isRight  #63 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #64 (line in Coconut source)
from prelude.Network.Socket import AddMembership  #65 (line in Coconut source)
from prelude.Network.Socket import AF_INET  #65 (line in Coconut source)
from prelude.Network.Socket import bind  #65 (line in Coconut source)
from prelude.Network.Socket import close  #65 (line in Coconut source)
from prelude.Network.Socket import Datagram  #65 (line in Coconut source)
from prelude.Network.Socket import defaultProtocol  #65 (line in Coconut source)
from prelude.Network.Socket import hostAddressToTuple  #65 (line in Coconut source)
from prelude.Network.Socket import isSupportedSocketOption  #65 (line in Coconut source)
from prelude.Network.Socket import MulticastGroup  #65 (line in Coconut source)
from prelude.Network.Socket import MulticastIF  #65 (line in Coconut source)
from prelude.Network.Socket import ReuseAddr  #65 (line in Coconut source)
from prelude.Network.Socket import ReusePort  #65 (line in Coconut source)
from prelude.Network.Socket import setSockOpt  #65 (line in Coconut source)
from prelude.Network.Socket import SockAddrInet  #65 (line in Coconut source)
from prelude.Network.Socket import Socket  #65 (line in Coconut source)
from prelude.Network.Socket import socket  #65 (line in Coconut source)
from prelude.Network.Socket import tupleToHostAddress  #65 (line in Coconut source)
from prelude.Network.Socket.ByteString import recvFrom  #84 (line in Coconut source)
from prelude.Network.Socket.ByteString import sendTo  #84 (line in Coconut source)
from prelude.Network.Transport.TCP import createTransport  #85 (line in Coconut source)
from prelude.Network.Transport.TCP import defaultTCPAddr  #85 (line in Coconut source)
from prelude.Network.Transport.TCP import defaultTCPParameters  #85 (line in Coconut source)


class Backend(_coconut.NamedTuple("Backend", [("newLocalNode", 'IO[LocalNode]'), ("findPeers", '_coconut.typing.Callable[[int], IO[_coconut.typing.Sequence[NodeId]]]'), ("redirectLogsHere", '_coconut.typing.Callable[[_coconut.typing.Sequence[ProcessId]], Process[Unit]]'), ("closeBackend", 'IO[Unit]')])):  #92 (line in Coconut source)
    """
    data Backend = Backend {newLocalNode :: IO LocalNode, findPeers :: Int -> IO [NodeId],
                            redirectLogsHere :: [ProcessId] -> Process ()}
    -- findPeers waits for some microseconds for others to answer (and finds
    --  this backend's own nodes too). closeBackend, which Haskell doesn't have,
    --  ends its nodes and stops listening
    """  #104 (line in Coconut source)

    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ('newLocalNode', 'findPeers', 'redirectLogsHere', 'closeBackend')  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        newLocalNode: IO[LocalNode]  #92 (line in Coconut source)
        findPeers: _coconut.typing.Callable[[int], IO[_coconut.typing.Sequence[NodeId]]]  #92 (line in Coconut source)
        redirectLogsHere: _coconut.typing.Callable[[_coconut.typing.Sequence[ProcessId]], Process[Unit]]  #92 (line in Coconut source)
        closeBackend: IO[Unit]  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (newLocalNode, findPeers, redirectLogsHere, closeBackend,) = _coconut.data_field_getters(4)  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)

    def __repr__(self) -> str:  #106 (line in Coconut source)
        return "<Backend>"  #106 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('newLocalNode', 'findPeers', 'redirectLogsHere', 'closeBackend'))  #106 (line in Coconut source)

class PeerDiscoveryRequest(_coconut.collections.namedtuple("PeerDiscoveryRequest", ())):  #109 (line in Coconut source)
    __slots__ = ()  #109 (line in Coconut source)
    _coconut_is_data = True  #109 (line in Coconut source)
    __match_args__ = ()  #109 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #109 (line in Coconut source)
    def __eq__(self, other):  #109 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #109 (line in Coconut source)
    def __hash__(self):  #109 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #109 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #109 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #109 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #109 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #109 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #109 (line in Coconut source)

class PeerDiscoveryReply(_coconut.NamedTuple("PeerDiscoveryReply", [("nid", 'NodeId')])):  #110 (line in Coconut source)
    __slots__ = ()  #110 (line in Coconut source)
    _coconut_is_data = True  #110 (line in Coconut source)
    __match_args__ = ('nid',)  #110 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #110 (line in Coconut source)
    def __eq__(self, other):  #110 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #110 (line in Coconut source)
    def __hash__(self):  #110 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #110 (line in Coconut source)
    if not TYPE_CHECKING:  #110 (line in Coconut source)
        nid: NodeId  #110 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #110 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #110 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #110 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #110 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #110 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (nid,) = _coconut.data_field_getters(1)  #110 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #110 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('nid',))  #110 (line in Coconut source)

class SlaveTerminate(_coconut.collections.namedtuple("SlaveTerminate", ())):  #112 (line in Coconut source)
    __slots__ = ()  #112 (line in Coconut source)
    _coconut_is_data = True  #112 (line in Coconut source)
    __match_args__ = ()  #112 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #112 (line in Coconut source)
    def __eq__(self, other):  #112 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #112 (line in Coconut source)
    def __hash__(self):  #112 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #112 (line in Coconut source)
    if not TYPE_CHECKING:  #112 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #112 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #112 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #112 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #112 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #112 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #112 (line in Coconut source)

class RedirectLogsTo(_coconut.NamedTuple("RedirectLogsTo", [("logger", 'ProcessId'), ("sender", 'ProcessId')])):  #113 (line in Coconut source)
    __slots__ = ()  #113 (line in Coconut source)
    _coconut_is_data = True  #113 (line in Coconut source)
    __match_args__ = ('logger', 'sender')  #113 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #113 (line in Coconut source)
    def __eq__(self, other):  #113 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #113 (line in Coconut source)
    def __hash__(self):  #113 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        logger: ProcessId  #113 (line in Coconut source)
        sender: ProcessId  #113 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #113 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #113 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #113 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #113 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #113 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (logger, sender,) = _coconut.data_field_getters(2)  #113 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #113 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('logger', 'sender'))  #113 (line in Coconut source)
class RedirectLogsReply(_coconut.NamedTuple("RedirectLogsReply", [("slave", 'ProcessId'), ("ok", 'bool')])):  #114 (line in Coconut source)
    __slots__ = ()  #114 (line in Coconut source)
    _coconut_is_data = True  #114 (line in Coconut source)
    __match_args__ = ('slave', 'ok')  #114 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #114 (line in Coconut source)
    def __eq__(self, other):  #114 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #114 (line in Coconut source)
    def __hash__(self):  #114 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        slave: ProcessId  #114 (line in Coconut source)
        ok: bool  #114 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #114 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #114 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #114 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #114 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #114 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (slave, ok,) = _coconut.data_field_getters(2)  #114 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #114 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('slave', 'ok'))  #114 (line in Coconut source)


@do  #117 (line in Coconut source)
@_coconut_lazy_annotated  #118 (line in Coconut source)
async def initializeBackend(  #118 (line in Coconut source)
    host: str,  #119 (line in Coconut source)
    port: str,  #120 (line in Coconut source)
    rtable: RemoteTable,  #121 (line in Coconut source)
    group: (_coconut.typing.Tuple[str, int])=("224.0.0.99", 9999)  #122 (line in Coconut source)
    ) -> IO[Backend]:  #123 (line in Coconut source)
    """
    initializeBackend :: HostName -> ServiceName -> RemoteTable -> IO Backend
    -- the address is that for the nodes to be reached by, and the port can be
    --  "0". The group is where they look for each other: for one like
    --  127.0.0.1, only on this machine, which doesn't need any network
    """  #129 (line in Coconut source)
    made = await createTransport(defaultTCPAddr(host, port), defaultTCPParameters)  #130 (line in Coconut source)
    transport = await either(throwIO, pure, made)  #131 (line in Coconut source)
    nodes: TVar[_coconut.typing.Sequence[LocalNode]] = await newTVarIO([])  #132 (line in Coconut source)
    peers: TVar[frozenset[NodeId]] = await newTVarIO(frozenset())  #133 (line in Coconut source)
    sender = await socket(AF_INET, Datagram, defaultProtocol)  #134 (line in Coconut source)
    interface = _address(host) if host.startswith("127.") else 0  #135 (line in Coconut source)
    receiver = await _join(group, interface)  #136 (line in Coconut source)
    await when(interface != 0, setSockOpt(sender, MulticastIF, _in_bytes(interface)))  #137 (line in Coconut source)
    where_ = SockAddrInet(group[1], _address(group[0]))  #138 (line in Coconut source)

    @_coconut_tco  #140 (line in Coconut source)
    def tell(x: T.Any) -> IO[T.Any]:  #140 (line in Coconut source)
        return _coconut_tail_call_of(sendTo)(sender, encode(x), where_)  #140 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(tell, None, lambda: {"T": lambda: T, "IO": lambda: IO})  #140 (line in Coconut source)


    @do  #142 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "LocalNode": lambda: not TYPE_CHECKING and LocalNode})  #143 (line in Coconut source)
    async def new_node() -> IO[LocalNode]:  #143 (line in Coconut source)
        node = await _Node.newLocalNode(transport, rtable)  #144 (line in Coconut source)
        await atomically(modifyTVar(nodes, (lambda known: [*known, node])))  #145 (line in Coconut source)
        return pure(node)  #146 (line in Coconut source)


    daemon = await forkIO(_discover(nodes, peers, receiver, tell))  #148 (line in Coconut source)

    @do  #150 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #151 (line in Coconut source)
    async def close_all() -> IO[Unit]:  #151 (line in Coconut source)
        await killThread(daemon)  #152 (line in Coconut source)
        await mapM_(_Node.closeLocalNode, await readTVarIO(nodes))  #153 (line in Coconut source)
        await transport.closeTransport  #154 (line in Coconut source)
        return mapM_(close, [sender, receiver])  #155 (line in Coconut source)


    return pure(Backend(  #157 (line in Coconut source)
        new_node(),  #158 (line in Coconut source)
        lambda us: tell(PeerDiscoveryRequest()).__bind__(lambda _: threadDelay(us)).__bind__(  #159 (line in Coconut source)
            lambda _: readTVarIO(peers).__fmap__(sorted)),  #160 (line in Coconut source)
        _redirect_logs,  #162 (line in Coconut source)
        close_all()))  #163 (line in Coconut source)



@_coconut_tco  #167 (line in Coconut source)
def _address(ip: str) -> T.Any:  #167 (line in Coconut source)
    return _coconut_tail_call_of(tupleToHostAddress)(T.cast(T.Any, tuple(_coconut.map(int, ip.split(".")))))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_address)  #167 (line in Coconut source)


def _in_bytes(address: int) -> bytes:  #171 (line in Coconut source)
    return bytes(hostAddressToTuple(address))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_bytes)  #171 (line in Coconut source)


@do  #174 (line in Coconut source)
@_coconut_lazy_annotated  #175 (line in Coconut source)
async def _join(group: (_coconut.typing.Tuple[str, int]), interface: int) -> IO[Socket]:  #175 (line in Coconut source)
    sock = await socket(AF_INET, Datagram, defaultProtocol)  #176 (line in Coconut source)
    await setSockOpt(sock, ReuseAddr, 1)  #177 (line in Coconut source)
    # (which is what lets several sockets listen to one group on macOS and the BSDs; Linux
    # would only let programs of the same user do that then)
    await when(  #180 (line in Coconut source)
        isSupportedSocketOption(ReusePort) and not _sys.platform.startswith("linux"),  #181 (line in Coconut source)
        setSockOpt(sock, ReusePort, 1))  #182 (line in Coconut source)
    await bind(sock, SockAddrInet(group[1], 0))  #184 (line in Coconut source)
    await setSockOpt(sock, AddMembership, MulticastGroup(_address(group[0]), interface))  #185 (line in Coconut source)
    return pure(sock)  #186 (line in Coconut source)



@do  #189 (line in Coconut source)
@_coconut_lazy_annotated  #190 (line in Coconut source)
async def _discover(  #190 (line in Coconut source)
    nodes: TVar[_coconut.typing.Sequence[LocalNode]],  #191 (line in Coconut source)
    peers: TVar[frozenset[NodeId]],  #192 (line in Coconut source)
    sock: Socket,  #193 (line in Coconut source)
    tell: _coconut.typing.Callable[[T.Any], IO[T.Any]]  #194 (line in Coconut source)
    ) -> IO[T.Any]:  #195 (line in Coconut source)
    got, _ = await recvFrom(sock, 65536)  #196 (line in Coconut source)
    # (anyone can send anything here)
    await _heard(nodes, peers, tell, await try_(IO(lambda: decode(got)), Exception))  #198 (line in Coconut source)
    return _discover(nodes, peers, sock, tell)  #199 (line in Coconut source)



if TYPE_CHECKING:  #202 (line in Coconut source)
    @_coconut_tco  #202 (line in Coconut source)
    def _heard(nodes: TVar[_coconut.typing.Sequence[LocalNode]], peers: TVar[frozenset[NodeId]], tell: _coconut.typing.Callable[[T.Any], IO[T.Any]], msg: T.Any) -> IO[T.Any]:  #202 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #209 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #212 (line in Coconut source)
        if _coconut.isinstance(msg, Right) and _coconut.bool():  #209 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(msg))[0]  #209 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, PeerDiscoveryRequest)  #209 (line in Coconut source)
            return readTVarIO(nodes).__bind__(  #209 (line in Coconut source)
                _coconut_lambda_partial(mapM_, lambda node: tell(PeerDiscoveryReply(node.localNodeId))))  #210 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(NodeId, _coconut.typing.cast(NodeId, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #212 (line in Coconut source)
        if _coconut.isinstance(msg, Right) and _coconut.bool():  #212 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(msg))[0]  #212 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, PeerDiscoveryReply)  #212 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1.nid, _coconut_case_instance_0)  #212 (line in Coconut source)
            nid = _coconut_case_item_1.nid  #212 (line in Coconut source)
            return atomically(modifyTVar(peers, (_coconut_complex_partial(_coconut.operator.or_, {1: {nid}}, 2, ()))))  #213 (line in Coconut source)
        return pure(())  #214 (line in Coconut source)


else:  #202 (line in Coconut source)
    @_coconut_tco  #202 (line in Coconut source)
    @_coconut_match_params('4 nodes, peers, tell, msg', {"nodes": 'TVar[_coconut.typing.Sequence[LocalNode]]', "peers": 'TVar[frozenset[NodeId]]', "tell": '_coconut.typing.Callable[[T.Any], IO[T.Any]]', "msg": 'T.Any', "return": 'IO[T.Any]'})  #202 (line in Coconut source)
    def _heard(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #202 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #202 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #202 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #202 (line in Coconut source)
        if not TYPE_CHECKING:  #202 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #202 (line in Coconut source)
        if not _coconut_match_check_0:  #209 (line in Coconut source)
            if not TYPE_CHECKING:  #209 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[3], Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))) if _coconut_match_args_len == 4 else False  #209 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #209 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("nodes" not in _coconut_match_kwargs) and ("tell" not in _coconut_match_kwargs):  #209 (line in Coconut source)
                    _coconut_match_set_name_nodes = _coconut_match_args[0]  #209 (line in Coconut source)
                    _coconut_match_set_name_tell = _coconut_match_args[2]  #209 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[3]  #209 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #209 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #209 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #209 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut_match_temp_0[0]  #209 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_2, PeerDiscoveryRequest):  #209 (line in Coconut source)
                                _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is PeerDiscoveryRequest and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, PeerDiscoveryRequest, 'PeerDiscoveryRequest', 0)  #209 (line in Coconut source)
                                if _coconut_match_temp_3 is not None:  #209 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #209 (line in Coconut source)
                                        _coconut_match_check_0 = True  #209 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #209 (line in Coconut source)
                            _coconut_match_check_0 = None  #209 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_1, Right, 'Right', 1, ())  #209 (line in Coconut source)
                if _coconut_match_check_0:  #209 (line in Coconut source)
                    nodes = _coconut_match_set_name_nodes  #209 (line in Coconut source)
                    tell = _coconut_match_set_name_tell  #209 (line in Coconut source)

                    return _coconut_tail_call_of(readTVarIO(nodes).__bind__)(_coconut_lambda_partial(  #209 (line in Coconut source)
                        mapM_, lambda node: tell(PeerDiscoveryReply(node.localNodeId))))  #210 (line in Coconut source)

        if not _coconut_match_check_0:  #212 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #212 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("peers" not in _coconut_match_kwargs):  #212 (line in Coconut source)
                    _coconut_match_set_name_peers = _coconut_match_args[1]  #212 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[3]  #212 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #212 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_4 else _coconut_match_temp_4  # type: _coconut_matched_fields  #212 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #212 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_temp_5[0]  #212 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_6, PeerDiscoveryReply):  #212 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is PeerDiscoveryReply and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, PeerDiscoveryReply, 'PeerDiscoveryReply', 1)  #212 (line in Coconut source)
                                if (_coconut_match_temp_7 is not None) and ((isinstance)(_coconut_match_temp_7[0], NodeId)):  #212 (line in Coconut source)
                                    _coconut_match_set_name_nid = _coconut_match_temp_7[0]  #212 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #212 (line in Coconut source)
                                        _coconut_match_check_0 = True  #212 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #212 (line in Coconut source)
                            _coconut_match_check_0 = None  #212 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Right, 'Right', 1, ())  #212 (line in Coconut source)
                if _coconut_match_check_0:  #212 (line in Coconut source)
                    peers = _coconut_match_set_name_peers  #212 (line in Coconut source)
                    nid = _coconut_match_set_name_nid  #212 (line in Coconut source)

                    return _coconut_tail_call_of(atomically)(modifyTVar(peers, (_coconut_complex_partial(_coconut.operator.or_, {1: {nid}}, 2, ()))))  #213 (line in Coconut source)

        if not _coconut_match_check_0:  #214 (line in Coconut source)
            if _coconut_match_args_len == 4:  #214 (line in Coconut source)
                if not _coconut_match_kwargs:  #214 (line in Coconut source)
                    _coconut_match_check_0 = True  #214 (line in Coconut source)
            if _coconut_match_check_0:  #214 (line in Coconut source)

                return _coconut_tail_call_of(pure)(())  #214 (line in Coconut source)



        if not _coconut_match_check_0:  #202 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _heard', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #202 (line in Coconut source)




@do  #217 (line in Coconut source)
@_coconut_lazy_annotated  #218 (line in Coconut source)
async def _redirect_logs(slaves: _coconut.typing.Sequence[ProcessId]) -> Process[Unit]:  #218 (line in Coconut source)
    logger = await whereis("logger")  #219 (line in Coconut source)
    us = await getSelfPid  #220 (line in Coconut source)
    return _redirect_to(slaves, us, logger.x) if (isinstance)(logger, Just) else pure(())  #221 (line in Coconut source)



@_coconut_tco  #224 (line in Coconut source)
def _redirect_to(  #224 (line in Coconut source)
    slaves: _coconut.typing.Sequence[ProcessId],  #225 (line in Coconut source)
    us: ProcessId,  #226 (line in Coconut source)
    logger: ProcessId  #227 (line in Coconut source)
    ) -> Process[Unit]:  #228 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(  #228 (line in Coconut source)
        mapM(monitor, slaves) if slaves else pure([]),  #229 (line in Coconut source)
        _coconut_partial(mapM_, unmonitor),  #230 (line in Coconut source)
        lambda refs: mapM_(_coconut_complex_partial(send, {1: RedirectLogsTo(logger, us)}, 2, ()), slaves).__bind__(  #231 (line in Coconut source)
            lambda _: mapM_(const(receiveWait([  #232 (line in Coconut source)
                match(RedirectLogsReply, lambda _: pure(())),  #233 (line in Coconut source)
                matchIf(ProcessMonitorNotification, lambda gone: gone.ref in refs, lambda _: pure(()))])),  #234 (line in Coconut source)
            slaves)))  #235 (line in Coconut source)


# Slaves:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_redirect_to)  #224 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def startSlave(backend: Backend) -> IO[Unit]:  #243 (line in Coconut source)
    """
    startSlave :: Backend -> IO ()
    -- a node that others can spawn processes on, until it's told to end
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(backend.newLocalNode.__bind__)(lambda node: _Node.runProcess(node, _slave_controller()))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(startSlave)  #243 (line in Coconut source)


@do  #251 (line in Coconut source)
@_coconut_lazy_annotated  #252 (line in Coconut source)
async def _slave_controller() -> Process[Unit]:  #252 (line in Coconut source)
    await register("slaveController", await getSelfPid)  #253 (line in Coconut source)
    return _obey()  #254 (line in Coconut source)



@_coconut_tco  #257 (line in Coconut source)
def _obey() -> Process[Unit]:  #257 (line in Coconut source)
    return _coconut_tail_call_of(receiveWait([  #257 (line in Coconut source)
        match(SlaveTerminate, lambda _: pure(False)),  #258 (line in Coconut source)
        match(RedirectLogsTo, lambda msg: _log_to(msg).__fmap__(const(True)))  #259 (line in Coconut source)
        ]).__bind__)(lambda more: _obey() if more else pure(()))  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_obey)  #257 (line in Coconut source)


@do  #263 (line in Coconut source)
@_coconut_lazy_annotated  #264 (line in Coconut source)
async def _log_to(msg: RedirectLogsTo) -> Process[Unit]:  #264 (line in Coconut source)
    again = await try_(reregister("logger", msg.logger), ProcessRegistrationException)  #265 (line in Coconut source)
    ok = isRight(again) or isRight(  #266 (line in Coconut source)
        await try_(register("logger", msg.logger), ProcessRegistrationException))  #267 (line in Coconut source)
    return send(msg.sender, RedirectLogsReply(await getSelfPid, ok))  #269 (line in Coconut source)



@_coconut_tco  #272 (line in Coconut source)
def terminateSlave(nid: NodeId) -> Process[Unit]:  #272 (line in Coconut source)
    """
    terminateSlave :: NodeId -> Process ()
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(nsendRemote)(nid, "slaveController", SlaveTerminate())  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(terminateSlave)  #272 (line in Coconut source)


@do  #279 (line in Coconut source)
@_coconut_lazy_annotated  #280 (line in Coconut source)
async def findSlaves(backend: Backend) -> Process[_coconut.typing.Sequence[ProcessId]]:  #280 (line in Coconut source)
    """
    findSlaves :: Backend -> Process [ProcessId]
    -- the processes that slaves obey to
    """  #284 (line in Coconut source)
    nodes = await liftIO(backend.findPeers(1000000))  #285 (line in Coconut source)
    return bracket(  #286 (line in Coconut source)
        mapM(monitorNode, nodes) if nodes else pure([]),  #287 (line in Coconut source)
        _coconut_partial(mapM_, unmonitor),  #288 (line in Coconut source)
        lambda refs: mapM_(_coconut_complex_partial(whereisRemoteAsync, {1: "slaveController"}, 2, ()), nodes).__bind__(  #289 (line in Coconut source)
            lambda _: replicateM(len(nodes), _controller_of(refs))  #290 (line in Coconut source)
        ).__fmap__(_coconut_base_compose(catMaybes, (list, 0, False))))  #291 (line in Coconut source)



@_coconut_tco  #295 (line in Coconut source)
def _controller_of(refs: T.Any) -> Process[Maybe[ProcessId]]:  #295 (line in Coconut source)
    return _coconut_tail_call_of(receiveWait)([  #295 (line in Coconut source)
        matchIf(  #296 (line in Coconut source)
            WhereIsReply, lambda reply: reply.label == "slaveController", lambda reply: pure(reply.pid)),  #297 (line in Coconut source)
        matchIf(NodeMonitorNotification, lambda gone: gone.ref in refs, lambda _: pure(nothing))])  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_controller_of)  #295 (line in Coconut source)


@do  #303 (line in Coconut source)
@_coconut_lazy_annotated  #304 (line in Coconut source)
async def terminateAllSlaves(backend: Backend) -> Process[Unit]:  #304 (line in Coconut source)
    """
    terminateAllSlaves :: Backend -> Process ()
    """  #307 (line in Coconut source)
    slaves = await findSlaves(backend)  #308 (line in Coconut source)
    await mapM_(_coconut_complex_partial(send, {1: SlaveTerminate()}, 2, ()), slaves)  #309 (line in Coconut source)
    # (so that it's sent before this program ends)
    return liftIO(threadDelay(1000000))  #311 (line in Coconut source)


# Masters:



@_coconut_tco  #317 (line in Coconut source)
def startMaster(backend: Backend, proc: _coconut.typing.Callable[[_coconut.typing.Sequence[NodeId]], Process[T.Any]]) -> IO[Unit]:  #317 (line in Coconut source)
    """
    startMaster :: Backend -> ([NodeId] -> Process ()) -> IO ()
    -- does something with the slaves that there are
    """  #321 (line in Coconut source)
    return _coconut_tail_call_of(backend.newLocalNode.__bind__)(lambda node: _Node.runProcess(node, _master(backend, proc)))  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(startMaster)  #317 (line in Coconut source)


@do  #325 (line in Coconut source)
@_coconut_lazy_annotated  #326 (line in Coconut source)
async def _master(backend: Backend, proc: _coconut.typing.Callable[[_coconut.typing.Sequence[NodeId]], Process[T.Any]]) -> Process[Unit]:  #326 (line in Coconut source)
    slaves = await findSlaves(backend)  #327 (line in Coconut source)
    await backend.redirectLogsHere(slaves)  #328 (line in Coconut source)
    return (finally_)(proc([pid.processNodeId for pid in slaves]), _flush_logger())  #329 (line in Coconut source)



@do  #332 (line in Coconut source)
@_coconut_lazy_annotated  #333 (line in Coconut source)
async def _flush_logger() -> Process[Unit]:  #333 (line in Coconut source)
    there, here = await newChan(Unit)  #334 (line in Coconut source)
    await nsend("logger", there)  #335 (line in Coconut source)
    return receiveChan(here)  #336 (line in Coconut source)



__all__ = [  #339 (line in Coconut source)
    "Backend",  #340 (line in Coconut source)
    "initializeBackend",  #341 (line in Coconut source)
    "startSlave",  #342 (line in Coconut source)
    "terminateSlave",  #343 (line in Coconut source)
    "findSlaves",  #344 (line in Coconut source)
    "terminateAllSlaves",  #345 (line in Coconut source)
    "startMaster"]  #346 (line in Coconut source)
