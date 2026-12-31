#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xff9ef20f

# Compiled with Coconut version 3.4.0-post_dev130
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
    _coconut_header_info = ('3.4.0-post_dev130', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)

import prelude.Control.Distributed.Process.Node as _Node  #20 (line in Coconut source)
from prelude.base.classes import pure  #21 (line in Coconut source)
from prelude.base.do_notation import do  #22 (line in Coconut source)
from prelude.base.foldable import mapM_  #23 (line in Coconut source)
from prelude.base.io import IO  #24 (line in Coconut source)
from prelude.base.types import either  #25 (line in Coconut source)
from prelude.base.types import Just  #25 (line in Coconut source)
from prelude.base.types import Maybe  #25 (line in Coconut source)
from prelude.base.types import nothing  #25 (line in Coconut source)
from prelude.base.types import Right  #25 (line in Coconut source)
from prelude.base.types import Unit  #25 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #26 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #26 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #26 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import getSelfPid  #27 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import match  #27 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import matchIf  #27 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import monitor  #27 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import monitorNode  #27 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import newChan  #27 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import nsend  #27 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import nsendRemote  #27 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import receiveChan  #27 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import receiveWait  #27 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import register  #27 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import reregister  #27 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import send  #27 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import unmonitor  #27 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import whereis  #27 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Primitives import whereisRemoteAsync  #27 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import NodeId  #45 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import NodeMonitorNotification  #45 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import Process  #45 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import ProcessId  #45 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import ProcessMonitorNotification  #45 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import ProcessRegistrationException  #45 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import WhereIsReply  #45 (line in Coconut source)
from prelude.Control.Distributed.Process.Node import LocalNode  #54 (line in Coconut source)
from prelude.Control.Distributed.Process.Serializable import decode  #55 (line in Coconut source)
from prelude.Control.Distributed.Process.Serializable import encode  #55 (line in Coconut source)
from prelude.Control.Distributed.Static import RemoteTable  #56 (line in Coconut source)
from prelude.Control.Exception import throwIO  #57 (line in Coconut source)
from prelude.Control.Monad import mapM  #58 (line in Coconut source)
from prelude.Control.Monad import replicateM  #58 (line in Coconut source)
from prelude.Control.Monad.Catch import bracket  #59 (line in Coconut source)
from prelude.Control.Monad.Catch import finally_  #59 (line in Coconut source)
from prelude.Control.Monad.Catch import try_  #59 (line in Coconut source)
from prelude.Control.Monad.IO.Class import liftIO  #60 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #61 (line in Coconut source)
from prelude.Control.Monad.STM import modifyTVar  #61 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #61 (line in Coconut source)
from prelude.Control.Monad.STM import readTVarIO  #61 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #61 (line in Coconut source)
from prelude.Data.Either import isRight  #62 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #63 (line in Coconut source)
from prelude.Network.Socket import AddMembership  #64 (line in Coconut source)
from prelude.Network.Socket import AF_INET  #64 (line in Coconut source)
from prelude.Network.Socket import bind  #64 (line in Coconut source)
from prelude.Network.Socket import close  #64 (line in Coconut source)
from prelude.Network.Socket import Datagram  #64 (line in Coconut source)
from prelude.Network.Socket import defaultProtocol  #64 (line in Coconut source)
from prelude.Network.Socket import MulticastGroup  #64 (line in Coconut source)
from prelude.Network.Socket import ReuseAddr  #64 (line in Coconut source)
from prelude.Network.Socket import setSockOpt  #64 (line in Coconut source)
from prelude.Network.Socket import SockAddrInet  #64 (line in Coconut source)
from prelude.Network.Socket import Socket  #64 (line in Coconut source)
from prelude.Network.Socket import socket  #64 (line in Coconut source)
from prelude.Network.Socket import tupleToHostAddress  #64 (line in Coconut source)
from prelude.Network.Socket.ByteString import recvFrom  #79 (line in Coconut source)
from prelude.Network.Socket.ByteString import sendTo  #79 (line in Coconut source)
from prelude.Network.Transport.TCP import createTransport  #80 (line in Coconut source)
from prelude.Network.Transport.TCP import defaultTCPAddr  #80 (line in Coconut source)
from prelude.Network.Transport.TCP import defaultTCPParameters  #80 (line in Coconut source)


class Backend(_coconut.NamedTuple("Backend", [("newLocalNode", 'IO[LocalNode]'), ("findPeers", '_coconut.typing.Callable[[int], IO[_coconut.typing.Sequence[NodeId]]]'), ("redirectLogsHere", '_coconut.typing.Callable[[_coconut.typing.Sequence[ProcessId]], Process[Unit]]'), ("closeBackend", 'IO[Unit]')])):  #87 (line in Coconut source)
    """
    data Backend = Backend {newLocalNode :: IO LocalNode, findPeers :: Int -> IO [NodeId],
                            redirectLogsHere :: [ProcessId] -> Process ()}
    -- findPeers waits for some microseconds for others to answer (and finds
    --  this backend's own nodes too). closeBackend, which Haskell doesn't have,
    --  ends its nodes and stops listening
    """  #99 (line in Coconut source)

    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('newLocalNode', 'findPeers', 'redirectLogsHere', 'closeBackend')  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        newLocalNode: IO[LocalNode]  #87 (line in Coconut source)
        findPeers: _coconut.typing.Callable[[int], IO[_coconut.typing.Sequence[NodeId]]]  #87 (line in Coconut source)
        redirectLogsHere: _coconut.typing.Callable[[_coconut.typing.Sequence[ProcessId]], Process[Unit]]  #87 (line in Coconut source)
        closeBackend: IO[Unit]  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (newLocalNode, findPeers, redirectLogsHere, closeBackend,) = _coconut.data_field_getters(4)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)

    def __repr__(self) -> str:  #101 (line in Coconut source)
        return "<Backend>"  #101 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('newLocalNode', 'findPeers', 'redirectLogsHere', 'closeBackend'))  #101 (line in Coconut source)

class PeerDiscoveryRequest(_coconut.collections.namedtuple("PeerDiscoveryRequest", ())):  #104 (line in Coconut source)
    __slots__ = ()  #104 (line in Coconut source)
    _coconut_is_data = True  #104 (line in Coconut source)
    __match_args__ = ()  #104 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #104 (line in Coconut source)
    def __eq__(self, other):  #104 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #104 (line in Coconut source)
    def __hash__(self):  #104 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #104 (line in Coconut source)
    if not TYPE_CHECKING:  #104 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #104 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #104 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #104 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #104 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #104 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #104 (line in Coconut source)

class PeerDiscoveryReply(_coconut.NamedTuple("PeerDiscoveryReply", [("nid", 'NodeId')])):  #105 (line in Coconut source)
    __slots__ = ()  #105 (line in Coconut source)
    _coconut_is_data = True  #105 (line in Coconut source)
    __match_args__ = ('nid',)  #105 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #105 (line in Coconut source)
    def __eq__(self, other):  #105 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #105 (line in Coconut source)
    def __hash__(self):  #105 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #105 (line in Coconut source)
    if not TYPE_CHECKING:  #105 (line in Coconut source)
        nid: NodeId  #105 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #105 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #105 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #105 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #105 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #105 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (nid,) = _coconut.data_field_getters(1)  #105 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #105 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('nid',))  #105 (line in Coconut source)

class SlaveTerminate(_coconut.collections.namedtuple("SlaveTerminate", ())):  #107 (line in Coconut source)
    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ()  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)

class RedirectLogsTo(_coconut.NamedTuple("RedirectLogsTo", [("logger", 'ProcessId'), ("sender", 'ProcessId')])):  #108 (line in Coconut source)
    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ('logger', 'sender')  #108 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        logger: ProcessId  #108 (line in Coconut source)
        sender: ProcessId  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (logger, sender,) = _coconut.data_field_getters(2)  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('logger', 'sender'))  #108 (line in Coconut source)
class RedirectLogsReply(_coconut.NamedTuple("RedirectLogsReply", [("slave", 'ProcessId'), ("ok", 'bool')])):  #109 (line in Coconut source)
    __slots__ = ()  #109 (line in Coconut source)
    _coconut_is_data = True  #109 (line in Coconut source)
    __match_args__ = ('slave', 'ok')  #109 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #109 (line in Coconut source)
    def __eq__(self, other):  #109 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #109 (line in Coconut source)
    def __hash__(self):  #109 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        slave: ProcessId  #109 (line in Coconut source)
        ok: bool  #109 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #109 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #109 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #109 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #109 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #109 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (slave, ok,) = _coconut.data_field_getters(2)  #109 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #109 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('slave', 'ok'))  #109 (line in Coconut source)


@do  #112 (line in Coconut source)
@_coconut_lazy_annotated  #113 (line in Coconut source)
async def initializeBackend(  #113 (line in Coconut source)
    host: str,  #114 (line in Coconut source)
    port: str,  #115 (line in Coconut source)
    rtable: RemoteTable,  #116 (line in Coconut source)
    group: (_coconut.typing.Tuple[str, int])=("224.0.0.99", 9999)  #117 (line in Coconut source)
    ) -> IO[Backend]:  #118 (line in Coconut source)
    """
    initializeBackend :: HostName -> ServiceName -> RemoteTable -> IO Backend
    -- the address is that for the nodes to be reached by, and the port can be
    --  "0". (The group is where they look for each other)
    """  #123 (line in Coconut source)
    made = await createTransport(defaultTCPAddr(host, port), defaultTCPParameters)  #124 (line in Coconut source)
    transport = await either(throwIO, pure, made)  #125 (line in Coconut source)
    nodes: TVar[_coconut.typing.Sequence[LocalNode]] = await newTVarIO([])  #126 (line in Coconut source)
    peers: TVar[frozenset[NodeId]] = await newTVarIO(frozenset())  #127 (line in Coconut source)
    sender = await socket(AF_INET, Datagram, defaultProtocol)  #128 (line in Coconut source)
    receiver = await _join(group)  #129 (line in Coconut source)
    where_ = SockAddrInet(group[1], _address(group[0]))  #130 (line in Coconut source)

    @_coconut_tco  #132 (line in Coconut source)
    def tell(x: T.Any) -> IO[T.Any]:  #132 (line in Coconut source)
        return _coconut_tail_call_of(sendTo)(sender, encode(x), where_)  #132 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(tell, None, lambda: {"T": lambda: T, "IO": lambda: IO})  #132 (line in Coconut source)


    @do  #134 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "LocalNode": lambda: not TYPE_CHECKING and LocalNode})  #135 (line in Coconut source)
    async def new_node() -> IO[LocalNode]:  #135 (line in Coconut source)
        node = await _Node.newLocalNode(transport, rtable)  #136 (line in Coconut source)
        await atomically(modifyTVar(nodes, (lambda known: [*known, node])))  #137 (line in Coconut source)
        return pure(node)  #138 (line in Coconut source)


    daemon = await forkIO(_discover(nodes, peers, receiver, tell))  #140 (line in Coconut source)

    @do  #142 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #143 (line in Coconut source)
    async def close_all() -> IO[Unit]:  #143 (line in Coconut source)
        await killThread(daemon)  #144 (line in Coconut source)
        await mapM_(_Node.closeLocalNode, await readTVarIO(nodes))  #145 (line in Coconut source)
        await transport.closeTransport  #146 (line in Coconut source)
        return mapM_(close, [sender, receiver])  #147 (line in Coconut source)


    return pure(Backend(  #149 (line in Coconut source)
        new_node(),  #150 (line in Coconut source)
        lambda us: tell(PeerDiscoveryRequest()).__bind__(lambda _: threadDelay(us)).__bind__(  #151 (line in Coconut source)
            lambda _: readTVarIO(peers).__fmap__(sorted)),  #152 (line in Coconut source)
        _redirect_logs,  #154 (line in Coconut source)
        close_all()))  #155 (line in Coconut source)



@_coconut_tco  #159 (line in Coconut source)
def _address(ip: str) -> T.Any:  #159 (line in Coconut source)
    return _coconut_tail_call_of(tupleToHostAddress)(T.cast(T.Any, tuple(_coconut.map(int, ip.split(".")))))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_address)  #159 (line in Coconut source)


@do  #163 (line in Coconut source)
@_coconut_lazy_annotated  #164 (line in Coconut source)
async def _join(group: (_coconut.typing.Tuple[str, int])) -> IO[Socket]:  #164 (line in Coconut source)
    sock = await socket(AF_INET, Datagram, defaultProtocol)  #165 (line in Coconut source)
    await setSockOpt(sock, ReuseAddr, 1)  #166 (line in Coconut source)
    await bind(sock, SockAddrInet(group[1], 0))  #167 (line in Coconut source)
    await setSockOpt(sock, AddMembership, MulticastGroup(_address(group[0])))  #168 (line in Coconut source)
    return pure(sock)  #169 (line in Coconut source)



@do  #172 (line in Coconut source)
@_coconut_lazy_annotated  #173 (line in Coconut source)
async def _discover(  #173 (line in Coconut source)
    nodes: TVar[_coconut.typing.Sequence[LocalNode]],  #174 (line in Coconut source)
    peers: TVar[frozenset[NodeId]],  #175 (line in Coconut source)
    sock: Socket,  #176 (line in Coconut source)
    tell: _coconut.typing.Callable[[T.Any], IO[T.Any]]  #177 (line in Coconut source)
    ) -> IO[T.Any]:  #178 (line in Coconut source)
    got, _ = await recvFrom(sock, 65536)  #179 (line in Coconut source)
    # (anyone can send anything here)
    await _heard(nodes, peers, tell, await try_(IO(lambda: decode(got)), Exception))  #181 (line in Coconut source)
    return _discover(nodes, peers, sock, tell)  #182 (line in Coconut source)



if TYPE_CHECKING:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    def _heard(nodes: TVar[_coconut.typing.Sequence[LocalNode]], peers: TVar[frozenset[NodeId]], tell: _coconut.typing.Callable[[T.Any], IO[T.Any]], msg: T.Any) -> IO[T.Any]:  #185 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #192 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #195 (line in Coconut source)
        if _coconut.isinstance(msg, Right) and _coconut.bool():  #192 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(msg))[0]  #192 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, PeerDiscoveryRequest)  #192 (line in Coconut source)
            return readTVarIO(nodes).__bind__(  #192 (line in Coconut source)
                _coconut_lambda_partial(mapM_, lambda node: tell(PeerDiscoveryReply(node.localNodeId))))  #193 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(NodeId, _coconut.typing.cast(NodeId, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #195 (line in Coconut source)
        if _coconut.isinstance(msg, Right) and _coconut.bool():  #195 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(msg))[0]  #195 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, PeerDiscoveryReply)  #195 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1.nid, _coconut_case_instance_0)  #195 (line in Coconut source)
            nid = _coconut_case_item_1.nid  #195 (line in Coconut source)
            return atomically(modifyTVar(peers, (_coconut_complex_partial(_coconut.operator.or_, {1: {nid}}, 2, ()))))  #196 (line in Coconut source)
        return pure(())  #197 (line in Coconut source)


else:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    @_coconut_match_params('4 nodes, peers, tell, msg', {"nodes": 'TVar[_coconut.typing.Sequence[LocalNode]]', "peers": 'TVar[frozenset[NodeId]]', "tell": '_coconut.typing.Callable[[T.Any], IO[T.Any]]', "msg": 'T.Any', "return": 'IO[T.Any]'})  #185 (line in Coconut source)
    def _heard(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #185 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #185 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #185 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #185 (line in Coconut source)
        if not _coconut_match_check_0:  #192 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("nodes" not in _coconut_match_kwargs) and ("tell" not in _coconut_match_kwargs):  #192 (line in Coconut source)
                _coconut_match_set_name_nodes = _coconut_match_args[0]  #192 (line in Coconut source)
                _coconut_match_set_name_tell = _coconut_match_args[2]  #192 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[3]  #192 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Right):  #192 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #192 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #192 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[0]  #192 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, PeerDiscoveryRequest):  #192 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is PeerDiscoveryRequest and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, PeerDiscoveryRequest, 'PeerDiscoveryRequest', 0)  #192 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #192 (line in Coconut source)
                                if not _coconut_match_kwargs:  #192 (line in Coconut source)
                                    _coconut_match_check_0 = True  #192 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #192 (line in Coconut source)
                        _coconut_match_check_0 = None  #192 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Right, 'Right', 1, ())  #192 (line in Coconut source)
            if _coconut_match_check_0:  #192 (line in Coconut source)
                nodes = _coconut_match_set_name_nodes  #192 (line in Coconut source)
                tell = _coconut_match_set_name_tell  #192 (line in Coconut source)

                return _coconut_tail_call_of(readTVarIO(nodes).__bind__)(_coconut_lambda_partial(  #192 (line in Coconut source)
                    mapM_, lambda node: tell(PeerDiscoveryReply(node.localNodeId))))  #193 (line in Coconut source)

        if not _coconut_match_check_0:  #195 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("peers" not in _coconut_match_kwargs):  #195 (line in Coconut source)
                _coconut_match_set_name_peers = _coconut_match_args[1]  #195 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[3]  #195 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Right):  #195 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Right, 'Right', 1)  # type: _coconut_matched_fields  #195 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #195 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_5[0]  #195 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_6, PeerDiscoveryReply):  #195 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is PeerDiscoveryReply and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, PeerDiscoveryReply, 'PeerDiscoveryReply', 1)  #195 (line in Coconut source)
                            if (_coconut_match_temp_7 is not None) and ((isinstance)(_coconut_match_temp_7[0], NodeId)):  #195 (line in Coconut source)
                                _coconut_match_set_name_nid = _coconut_match_temp_7[0]  #195 (line in Coconut source)
                                if not _coconut_match_kwargs:  #195 (line in Coconut source)
                                    _coconut_match_check_0 = True  #195 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #195 (line in Coconut source)
                        _coconut_match_check_0 = None  #195 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Right, 'Right', 1, ())  #195 (line in Coconut source)
            if _coconut_match_check_0:  #195 (line in Coconut source)
                peers = _coconut_match_set_name_peers  #195 (line in Coconut source)
                nid = _coconut_match_set_name_nid  #195 (line in Coconut source)

                return _coconut_tail_call_of(atomically)(modifyTVar(peers, (_coconut_complex_partial(_coconut.operator.or_, {1: {nid}}, 2, ()))))  #196 (line in Coconut source)

        if not _coconut_match_check_0:  #197 (line in Coconut source)
            if _coconut_match_args_len == 4:  #197 (line in Coconut source)
                if not _coconut_match_kwargs:  #197 (line in Coconut source)
                    _coconut_match_check_0 = True  #197 (line in Coconut source)
            if _coconut_match_check_0:  #197 (line in Coconut source)

                return _coconut_tail_call_of(pure)(())  #197 (line in Coconut source)



        if not _coconut_match_check_0:  #185 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _heard', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #185 (line in Coconut source)




@do  #200 (line in Coconut source)
@_coconut_lazy_annotated  #201 (line in Coconut source)
async def _redirect_logs(slaves: _coconut.typing.Sequence[ProcessId]) -> Process[Unit]:  #201 (line in Coconut source)
    logger = await whereis("logger")  #202 (line in Coconut source)
    us = await getSelfPid  #203 (line in Coconut source)
    return _redirect_to(slaves, us, logger.x) if (isinstance)(logger, Just) else pure(())  #204 (line in Coconut source)



@_coconut_tco  #207 (line in Coconut source)
def _redirect_to(  #207 (line in Coconut source)
    slaves: _coconut.typing.Sequence[ProcessId],  #208 (line in Coconut source)
    us: ProcessId,  #209 (line in Coconut source)
    logger: ProcessId  #210 (line in Coconut source)
    ) -> Process[Unit]:  #211 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(  #211 (line in Coconut source)
        mapM(monitor, slaves) if slaves else pure([]),  #212 (line in Coconut source)
        _coconut_partial(mapM_, unmonitor),  #213 (line in Coconut source)
        lambda refs: mapM_(_coconut_complex_partial(send, {1: RedirectLogsTo(logger, us)}, 2, ()), slaves).__bind__(  #214 (line in Coconut source)
            lambda _: mapM_(const(receiveWait([  #215 (line in Coconut source)
                match(RedirectLogsReply, lambda _: pure(())),  #216 (line in Coconut source)
                matchIf(ProcessMonitorNotification, lambda gone: gone.ref in refs, lambda _: pure(()))])),  #217 (line in Coconut source)
            slaves)))  #218 (line in Coconut source)


# Slaves:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_redirect_to)  #207 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def startSlave(backend: Backend) -> IO[Unit]:  #226 (line in Coconut source)
    """
    startSlave :: Backend -> IO ()
    -- a node that others can spawn processes on, until it's told to end
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(backend.newLocalNode.__bind__)(lambda node: _Node.runProcess(node, _slave_controller()))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(startSlave)  #226 (line in Coconut source)


@do  #234 (line in Coconut source)
@_coconut_lazy_annotated  #235 (line in Coconut source)
async def _slave_controller() -> Process[Unit]:  #235 (line in Coconut source)
    await register("slaveController", await getSelfPid)  #236 (line in Coconut source)
    return _obey()  #237 (line in Coconut source)



@_coconut_tco  #240 (line in Coconut source)
def _obey() -> Process[Unit]:  #240 (line in Coconut source)
    return _coconut_tail_call_of(receiveWait([  #240 (line in Coconut source)
        match(SlaveTerminate, lambda _: pure(False)),  #241 (line in Coconut source)
        match(RedirectLogsTo, lambda msg: _log_to(msg).__fmap__(const(True)))  #242 (line in Coconut source)
        ]).__bind__)(lambda more: _obey() if more else pure(()))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_obey)  #240 (line in Coconut source)


@do  #246 (line in Coconut source)
@_coconut_lazy_annotated  #247 (line in Coconut source)
async def _log_to(msg: RedirectLogsTo) -> Process[Unit]:  #247 (line in Coconut source)
    again = await try_(reregister("logger", msg.logger), ProcessRegistrationException)  #248 (line in Coconut source)
    ok = isRight(again) or isRight(  #249 (line in Coconut source)
        await try_(register("logger", msg.logger), ProcessRegistrationException))  #250 (line in Coconut source)
    return send(msg.sender, RedirectLogsReply(await getSelfPid, ok))  #252 (line in Coconut source)



@_coconut_tco  #255 (line in Coconut source)
def terminateSlave(nid: NodeId) -> Process[Unit]:  #255 (line in Coconut source)
    """
    terminateSlave :: NodeId -> Process ()
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of(nsendRemote)(nid, "slaveController", SlaveTerminate())  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(terminateSlave)  #255 (line in Coconut source)


@do  #262 (line in Coconut source)
@_coconut_lazy_annotated  #263 (line in Coconut source)
async def findSlaves(backend: Backend) -> Process[_coconut.typing.Sequence[ProcessId]]:  #263 (line in Coconut source)
    """
    findSlaves :: Backend -> Process [ProcessId]
    -- the processes that slaves obey to
    """  #267 (line in Coconut source)
    nodes = await liftIO(backend.findPeers(1000000))  #268 (line in Coconut source)
    return bracket(  #269 (line in Coconut source)
        mapM(monitorNode, nodes) if nodes else pure([]),  #270 (line in Coconut source)
        _coconut_partial(mapM_, unmonitor),  #271 (line in Coconut source)
        lambda refs: mapM_(_coconut_complex_partial(whereisRemoteAsync, {1: "slaveController"}, 2, ()), nodes).__bind__(  #272 (line in Coconut source)
            lambda _: replicateM(len(nodes), _controller_of(refs))  #273 (line in Coconut source)
        ).__fmap__(_coconut_base_compose(catMaybes, (list, 0, False))))  #274 (line in Coconut source)



@_coconut_tco  #278 (line in Coconut source)
def _controller_of(refs: T.Any) -> Process[Maybe[ProcessId]]:  #278 (line in Coconut source)
    return _coconut_tail_call_of(receiveWait)([  #278 (line in Coconut source)
        matchIf(  #279 (line in Coconut source)
            WhereIsReply, lambda reply: reply.label == "slaveController", lambda reply: pure(reply.pid)),  #280 (line in Coconut source)
        matchIf(NodeMonitorNotification, lambda gone: gone.ref in refs, lambda _: pure(nothing))])  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_controller_of)  #278 (line in Coconut source)


@do  #286 (line in Coconut source)
@_coconut_lazy_annotated  #287 (line in Coconut source)
async def terminateAllSlaves(backend: Backend) -> Process[Unit]:  #287 (line in Coconut source)
    """
    terminateAllSlaves :: Backend -> Process ()
    """  #290 (line in Coconut source)
    slaves = await findSlaves(backend)  #291 (line in Coconut source)
    await mapM_(_coconut_complex_partial(send, {1: SlaveTerminate()}, 2, ()), slaves)  #292 (line in Coconut source)
    # (so that it's sent before this program ends)
    return liftIO(threadDelay(1000000))  #294 (line in Coconut source)


# Masters:



@_coconut_tco  #300 (line in Coconut source)
def startMaster(backend: Backend, proc: _coconut.typing.Callable[[_coconut.typing.Sequence[NodeId]], Process[T.Any]]) -> IO[Unit]:  #300 (line in Coconut source)
    """
    startMaster :: Backend -> ([NodeId] -> Process ()) -> IO ()
    -- does something with the slaves that there are
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(backend.newLocalNode.__bind__)(lambda node: _Node.runProcess(node, _master(backend, proc)))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(startMaster)  #300 (line in Coconut source)


@do  #308 (line in Coconut source)
@_coconut_lazy_annotated  #309 (line in Coconut source)
async def _master(backend: Backend, proc: _coconut.typing.Callable[[_coconut.typing.Sequence[NodeId]], Process[T.Any]]) -> Process[Unit]:  #309 (line in Coconut source)
    slaves = await findSlaves(backend)  #310 (line in Coconut source)
    await backend.redirectLogsHere(slaves)  #311 (line in Coconut source)
    return (finally_)(proc([pid.processNodeId for pid in slaves]), _flush_logger())  #312 (line in Coconut source)



@do  #315 (line in Coconut source)
@_coconut_lazy_annotated  #316 (line in Coconut source)
async def _flush_logger() -> Process[Unit]:  #316 (line in Coconut source)
    there, here = await newChan(Unit)  #317 (line in Coconut source)
    await nsend("logger", there)  #318 (line in Coconut source)
    return receiveChan(here)  #319 (line in Coconut source)



__all__ = [  #322 (line in Coconut source)
    "Backend",  #323 (line in Coconut source)
    "initializeBackend",  #324 (line in Coconut source)
    "startSlave",  #325 (line in Coconut source)
    "terminateSlave",  #326 (line in Coconut source)
    "findSlaves",  #327 (line in Coconut source)
    "terminateAllSlaves",  #328 (line in Coconut source)
    "startMaster"]  #329 (line in Coconut source)
