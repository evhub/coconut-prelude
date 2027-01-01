#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe8817955

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Network/Run/UDP.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Run.UDP (the network-run package): clients and servers of datagrams.

    runUDPServer(Just("127.0.0.1"), "3000", s => recvFrom(s, 1024) `bind` (def ((message, peer)) => sendTo(s, message, peer)))
    runUDPClient("127.0.0.1", "3000", (s, server) => sendTo(s, b"hello", server) `seqM` recvFrom(s, 1024))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.classes import seqM  #10 (line in Coconut source)
from prelude.base.do_notation import do  #11 (line in Coconut source)
from prelude.base.io import IO  #12 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.Control.Concurrent.Async import mapConcurrently_  #14 (line in Coconut source)
from prelude.Control.Exception import bracket  #15 (line in Coconut source)
from prelude.Control.Exception import bracketOnError  #15 (line in Coconut source)
from prelude.Control.Exception import mask  #15 (line in Coconut source)
from prelude.Control.Exception import try_  #15 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #16 (line in Coconut source)
from prelude.Network.Run.Core import Connections  #17 (line in Coconut source)
from prelude.Network.Run.Core import ServerSettings  #17 (line in Coconut source)
from prelude.Network.Run.Core import _report  #17 (line in Coconut source)
from prelude.Network.Run.Core import defaultServerSettings  #17 (line in Coconut source)
from prelude.Network.Run.Core import forkConnection  #17 (line in Coconut source)
from prelude.Network.Run.Core import newConnections  #17 (line in Coconut source)
from prelude.Network.Run.Core import openServerSocket  #17 (line in Coconut source)
from prelude.Network.Run.Core import openServerSocketWithOptions  #17 (line in Coconut source)
from prelude.Network.Run.Core import openServerSocketWithOpts  #17 (line in Coconut source)
from prelude.Network.Run.Core import resolve  #17 (line in Coconut source)
from prelude.Network.Run.Core import stopConnectionsAfter  #17 (line in Coconut source)
from prelude.Network.Run.Core import stopper  #17 (line in Coconut source)
from prelude.Network.Socket import AF_INET  #31 (line in Coconut source)
from prelude.Network.Socket import AF_INET6  #31 (line in Coconut source)
from prelude.Network.Socket import AI_ADDRCONFIG  #31 (line in Coconut source)
from prelude.Network.Socket import AI_PASSIVE  #31 (line in Coconut source)
from prelude.Network.Socket import AddrInfo  #31 (line in Coconut source)
from prelude.Network.Socket import Datagram  #31 (line in Coconut source)
from prelude.Network.Socket import HostName  #31 (line in Coconut source)
from prelude.Network.Socket import ServiceName  #31 (line in Coconut source)
from prelude.Network.Socket import SockAddr  #31 (line in Coconut source)
from prelude.Network.Socket import SockAddrInet  #31 (line in Coconut source)
from prelude.Network.Socket import Socket  #31 (line in Coconut source)
from prelude.Network.Socket import close  #31 (line in Coconut source)
from prelude.Network.Socket import connect  #31 (line in Coconut source)
from prelude.Network.Socket import getAddrInfo  #31 (line in Coconut source)
from prelude.Network.Socket import openSocket  #31 (line in Coconut source)
from prelude.Network.Socket.ByteString import recvFromWith  #48 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #51 (line in Coconut source)

@_coconut_tco  #59 (line in Coconut source)
def runUDPClient(  #51 (line in Coconut source)
    host: HostName,  #52 (line in Coconut source)
    port: ServiceName,  #53 (line in Coconut source)
    client: _coconut.typing.Callable[[Socket, SockAddr], IO[_coconut_typevar_A_0]]  #54 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_0]:  #55 (line in Coconut source)
    """
    runUDPClient :: HostName -> ServiceName -> (Socket -> SockAddr -> IO a) -> IO a
    -- the client gets a socket, and the address to send to
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of(resolve(Datagram, Just(host), port, [AI_ADDRCONFIG(),]).__bind__)(lambda info: (  #60 (line in Coconut source)
        bracket(openSocket(info), close, lambda s: client(s, info.addrAddress))))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runUDPClient)  #51 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #65 (line in Coconut source)

@_coconut_tco  #73 (line in Coconut source)
def runUDPServer(  #65 (line in Coconut source)
    host: Maybe[HostName],  #66 (line in Coconut source)
    port: ServiceName,  #67 (line in Coconut source)
    server: _coconut.typing.Callable[[Socket], IO[_coconut_typevar_A_1]]  #68 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_1]:  #69 (line in Coconut source)
    """
    runUDPServer :: Maybe HostName -> ServiceName -> (Socket -> IO a) -> IO a
    -- the server gets the only socket, which datagrams from everyone come to
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(resolve(Datagram, host, port, [AI_PASSIVE(),]).__bind__)(  #74 (line in Coconut source)
        lambda info: bracket(openServerSocket(info), close, server))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runUDPServer)  #65 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def runUDPServerFork(  #79 (line in Coconut source)
    hosts: _coconut.typing.Sequence[HostName],  #80 (line in Coconut source)
    port: ServiceName,  #81 (line in Coconut source)
    server: _coconut.typing.Callable[[Socket, bytes], IO[T.Any]]  #82 (line in Coconut source)
    ) -> IO[Unit]:  #83 (line in Coconut source)
    """
    runUDPServerFork :: [HostName] -> ServiceName -> (Socket -> ByteString -> IO ()) -> IO ()
    -- runs the server on each datagram, in a thread of its own, with a
    --  socket that's connected to who sent it, on each of the hosts
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(runUDPServerForkWithSettings)(defaultServerSettings, hosts, port, server)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runUDPServerFork)  #79 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def runUDPServerForkWithSettings(  #92 (line in Coconut source)
    settings: ServerSettings,  #93 (line in Coconut source)
    hosts: _coconut.typing.Sequence[HostName],  #94 (line in Coconut source)
    port: ServiceName,  #95 (line in Coconut source)
    server: _coconut.typing.Callable[[Socket, bytes], IO[T.Any]]  #96 (line in Coconut source)
    ) -> IO[Unit]:  #97 (line in Coconut source)
    """
    runUDPServerForkWithSettings :: ServerSettings -> [HostName] -> ServiceName -> (Socket -> ByteString -> IO ()) -> IO ()
    """  #100 (line in Coconut source)

    @do  #102 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #103 (line in Coconut source)
    async def served() -> IO[Unit]:  #103 (line in Coconut source)
        stop = await stopper(settings)  #104 (line in Coconut source)
        conns = await newConnections  #105 (line in Coconut source)
        return stopConnectionsAfter(settings, conns, mapConcurrently_(  #106 (line in Coconut source)
            lambda host: runUDPServer(  #107 (line in Coconut source)
                Just(host),  #108 (line in Coconut source)
                port,  #109 (line in Coconut source)
                lambda s: _receive_all(settings, conns, stop, port, s, server)),  #110 (line in Coconut source)
            hosts))  #112 (line in Coconut source)


    return _coconut_tail_call_of(served)()  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runUDPServerForkWithSettings)  #92 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def _receive_all(  #118 (line in Coconut source)
    settings: ServerSettings,  #119 (line in Coconut source)
    conns: Connections,  #120 (line in Coconut source)
    stop: STM[Unit],  #121 (line in Coconut source)
    port: ServiceName,  #122 (line in Coconut source)
    s: Socket,  #123 (line in Coconut source)
    server: _coconut.typing.Callable[[Socket, bytes], IO[T.Any]]  #124 (line in Coconut source)
    ) -> IO[Unit]:  #125 (line in Coconut source)
    @do  #126 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #127 (line in Coconut source)
    async def received() -> IO[Unit]:  #127 (line in Coconut source)
        _coconut_case_match_to_0 = await recvFromWith(s, 2048, stop)  #128 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #129 (line in Coconut source)
        if TYPE_CHECKING:  #129 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #129 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #129 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #129 (line in Coconut source)
                _coconut_case_match_check_0 = True  #129 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #129 (line in Coconut source)
            return IO.__pure__(())  #130 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #131 (line in Coconut source)
            if TYPE_CHECKING:  #131 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #131 (line in Coconut source)
                _coconut_match_set_name_message = _coconut.unmatched  #131 (line in Coconut source)
                _coconut_match_set_name_peer = _coconut.unmatched  #131 (line in Coconut source)
                message = _coconut.unmatched  #131 (line in Coconut source)
                peer = _coconut.unmatched  #131 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #131 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #131 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_1[0]  #131 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2):  #131 (line in Coconut source)
                        _coconut_match_set_name_message = _coconut_match_temp_2[0]  #131 (line in Coconut source)
                        _coconut_match_set_name_peer = _coconut_match_temp_2[1]  #131 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #131 (line in Coconut source)
            if _coconut_case_match_check_0:  #131 (line in Coconut source)
                message = _coconut_match_set_name_message  #131 (line in Coconut source)
                peer = _coconut_match_set_name_peer  #131 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #131 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((message, peer))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #131 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #131 (line in Coconut source)
                _coconut_case_match_to_1 = await try_(  #132 (line in Coconut source)
                    mask(  #133 (line in Coconut source)
                        lambda _: _answer(  #134 (line in Coconut source)
                            settings, conns, port, peer, lambda own: server(own, message))),  #135 (line in Coconut source)
                    OSError)  #138 (line in Coconut source)
                _coconut_case_match_check_1 = False  # type: _coconut.bool  #140 (line in Coconut source)
                if TYPE_CHECKING:  #140 (line in Coconut source)
                    _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #140 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut.unmatched  #140 (line in Coconut source)
                    err = _coconut.unmatched  #140 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #140 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #140 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #140 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_3[0]  #140 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #140 (line in Coconut source)
                if _coconut_case_match_check_1:  #140 (line in Coconut source)
                    err = _coconut_match_set_name_err  #140 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #140 (line in Coconut source)
                    await _report(settings, Just(peer), err)  #141 (line in Coconut source)
                if _coconut_case_match_check_1 is False:  #142 (line in Coconut source)
                    if TYPE_CHECKING:  #142 (line in Coconut source)
                        _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #142 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #142 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #142 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #142 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #142 (line in Coconut source)
                    if _coconut_case_match_check_1 is True:  #142 (line in Coconut source)
                        pass  #143 (line in Coconut source)
                if _coconut_case_match_check_1 is False:  #132 (line in Coconut source)
                    if TYPE_CHECKING:  #132 (line in Coconut source)
                        _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #132 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #132 (line in Coconut source)
                            _coconut.match_already_handled()  #132 (line in Coconut source)
                        else:  #132 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_1)  #132 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_1)  #132 (line in Coconut source)

                return received()  #144 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #128 (line in Coconut source)
            if TYPE_CHECKING:  #128 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #128 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #128 (line in Coconut source)
                    _coconut.match_already_handled()  #128 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #128 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #128 (line in Coconut source)
                    _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_match_to_0))[0]  #128 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #128 (line in Coconut source)
                        _coconut.match_already_handled()  #128 (line in Coconut source)
                    else:  #128 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #128 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #128 (line in Coconut source)
                else:  #128 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #128 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #128 (line in Coconut source)


    return _coconut_tail_call_of(received)()  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_receive_all)  #118 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def _answer(  #149 (line in Coconut source)
    settings: ServerSettings,  #150 (line in Coconut source)
    conns: Connections,  #151 (line in Coconut source)
    port: ServiceName,  #152 (line in Coconut source)
    peer: SockAddr,  #153 (line in Coconut source)
    server: _coconut.typing.Callable[[Socket], IO[T.Any]]  #154 (line in Coconut source)
    ) -> IO[Unit]:  #155 (line in Coconut source)
    """Runs the server with a socket for one peer, in a thread of its own."""  #156 (line in Coconut source)

    @do  #158 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #159 (line in Coconut source)
    async def answered() -> IO[Unit]:  #159 (line in Coconut source)
        family = AF_INET if (isinstance)(peer, SockAddrInet) else AF_INET6  #160 (line in Coconut source)
        found = await getAddrInfo(  #161 (line in Coconut source)
            Just(AddrInfo([AI_PASSIVE(),], addrFamily=family, addrSocketType=Datagram)),  #162 (line in Coconut source)
            nothing,  #163 (line in Coconut source)
            Just(port))  #164 (line in Coconut source)
        return bracketOnError(openServerSocket(found[0]), close, lambda own:  #166 (line in Coconut source)
            ((seqM)(  #168 (line in Coconut source)
            connect(own, peer),  #167 (line in Coconut source)
            forkConnection(settings, conns, close, own, peer, server(own)))))  #168 (line in Coconut source)


    return _coconut_tail_call_of(answered)()  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer)  #149 (line in Coconut source)


__all__ = [  #174 (line in Coconut source)
    "ServerSettings",  #175 (line in Coconut source)
    "defaultServerSettings",  #176 (line in Coconut source)
    "openServerSocket",  #177 (line in Coconut source)
    "openServerSocketWithOptions",  #178 (line in Coconut source)
    "openServerSocketWithOpts",  #179 (line in Coconut source)
    "resolve",  #180 (line in Coconut source)
    "runUDPClient",  #181 (line in Coconut source)
    "runUDPServer",  #182 (line in Coconut source)
    "runUDPServerFork",  #183 (line in Coconut source)
    "runUDPServerForkWithSettings"]  #184 (line in Coconut source)
