#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xea0192d5

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Network/Run/TCP.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Run.TCP (the network-run package): clients and servers of connections.

    @do
    async def echo(s: Socket) -> IO[Unit]:
        message = await recv(s, 1024)
        return sendAll(s, message) `seqM` echo(s) if message else pure(())

    runTCPServer(Just("127.0.0.1"), "3000", echo)
    runTCPClient("127.0.0.1", "3000", s => sendAll(s, b"hello") `seqM` recv(s, 1024))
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.classes import seqM  #15 (line in Coconut source)
from prelude.base.do_notation import do  #16 (line in Coconut source)
from prelude.base.io import IO  #17 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import Nothing  #18 (line in Coconut source)
from prelude.base.types import Unit  #18 (line in Coconut source)
from prelude.Control.Exception import bracket  #19 (line in Coconut source)
from prelude.Control.Exception import mask  #19 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #20 (line in Coconut source)
from prelude.Network.Run.Core import Connections  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Network.Run.Core import ServerSettings  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Network.Run.Core import defaultServerSettings  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Network.Run.Core import forkConnection  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Network.Run.Core import newConnections  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Network.Run.Core import nextConnection  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Network.Run.Core import openClientSocket  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Network.Run.Core import openClientSocketWith  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Network.Run.Core import openClientSocketWithOptions  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Network.Run.Core import openClientSocketWithOpts  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Network.Run.Core import openTCPServerSocket  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Network.Run.Core import openTCPServerSocketWithOptions  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Network.Run.Core import openTCPServerSocketWithOpts  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Network.Run.Core import resolve  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Network.Run.Core import stopConnectionsAfter  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Network.Run.Core import stopper  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Network.Socket import AI_ADDRCONFIG  #39 (line in Coconut source)
from prelude.Network.Socket import AI_PASSIVE  #39 (line in Coconut source)
from prelude.Network.Socket import AddrInfo  #39 (line in Coconut source)
from prelude.Network.Socket import HostName  #39 (line in Coconut source)
from prelude.Network.Socket import ServiceName  #39 (line in Coconut source)
from prelude.Network.Socket import Socket  #39 (line in Coconut source)
from prelude.Network.Socket import Stream  #39 (line in Coconut source)
from prelude.Network.Socket import close  #39 (line in Coconut source)


# Servers:


@_coconut_tco  #54 (line in Coconut source)
def runTCPServer(  #54 (line in Coconut source)
    host: Maybe[HostName],  #55 (line in Coconut source)
    port: ServiceName,  #56 (line in Coconut source)
    server: _coconut.typing.Callable[[Socket], IO[T.Any]]  #57 (line in Coconut source)
    ) -> IO[Unit]:  #58 (line in Coconut source)
    """
    runTCPServer :: Maybe HostName -> ServiceName -> (Socket -> IO a) -> IO ()
    -- runs the server on each connection, in a thread of its own, until this
    --  thread is interrupted. A connection's socket is closed after it
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(runTCPServerWithSettings)(defaultServerSettings, host, port, server)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runTCPServer)  #54 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def runTCPServerWithSettings(  #67 (line in Coconut source)
    settings: ServerSettings,  #68 (line in Coconut source)
    host: Maybe[HostName],  #69 (line in Coconut source)
    port: ServiceName,  #70 (line in Coconut source)
    server: _coconut.typing.Callable[[Socket], IO[T.Any]]  #71 (line in Coconut source)
    ) -> IO[Unit]:  #72 (line in Coconut source)
    """
    runTCPServerWithSettings :: ServerSettings -> Maybe HostName -> ServiceName -> (Socket -> IO a) -> IO ()
    -- (it also ends once the action that settingsInstallShutdownHandler is
    --  given is run, when the connections have ended)
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(resolve(Stream, host, port, [AI_PASSIVE(),]).__bind__)(lambda info: (  #78 (line in Coconut source)
        bracket(  #79 (line in Coconut source)
            openTCPServerSocket(info), close, lambda s: _serve(settings, close(s), s, server))))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runTCPServerWithSettings)  #67 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def runTCPServerWithSocket(s: Socket, server: _coconut.typing.Callable[[Socket], IO[T.Any]]) -> IO[Unit]:  #85 (line in Coconut source)
    """
    runTCPServerWithSocket :: Socket -> (Socket -> IO a) -> IO ()
    -- with one that's listening already, and isn't closed
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(runTCPServerWithSocketAndSettings)(defaultServerSettings, s, server)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runTCPServerWithSocket)  #85 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def runTCPServerWithSocketAndSettings(  #93 (line in Coconut source)
    settings: ServerSettings,  #94 (line in Coconut source)
    s: Socket,  #95 (line in Coconut source)
    server: _coconut.typing.Callable[[Socket], IO[T.Any]]  #96 (line in Coconut source)
    ) -> IO[Unit]:  #97 (line in Coconut source)
    """
    runTCPServerWithSocketAndSettings :: ServerSettings -> Socket -> (Socket -> IO a) -> IO ()
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(_serve)(settings, IO.__pure__(()), s, server)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runTCPServerWithSocketAndSettings)  #93 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def _serve(  #104 (line in Coconut source)
    settings: ServerSettings,  #105 (line in Coconut source)
    stopped: IO[Unit],  #106 (line in Coconut source)
    s: Socket,  #107 (line in Coconut source)
    server: _coconut.typing.Callable[[Socket], IO[T.Any]]  #108 (line in Coconut source)
    ) -> IO[Unit]:  #109 (line in Coconut source)
    @do  #110 (line in Coconut source)
    async def served() -> IO[Unit]:  #111 (line in Coconut source)
        stop = await stopper(settings)  #112 (line in Coconut source)
        conns = await newConnections  #113 (line in Coconut source)
        return stopConnectionsAfter(  #114 (line in Coconut source)
            settings, conns, (seqM)(_accept_all(settings, conns, stop, s, server), stopped))  #115 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(served, None, lambda: {"IO": lambda: IO, "Unit": lambda: Unit})  #110 (line in Coconut source)


    return _coconut_tail_call_of(served)()  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_serve)  #104 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def _accept_all(  #121 (line in Coconut source)
    settings: ServerSettings,  #122 (line in Coconut source)
    conns: Connections,  #123 (line in Coconut source)
    stop: STM[Unit],  #124 (line in Coconut source)
    s: Socket,  #125 (line in Coconut source)
    server: _coconut.typing.Callable[[Socket], IO[T.Any]]  #126 (line in Coconut source)
    ) -> IO[Unit]:  #127 (line in Coconut source)
    # (masked, since a socket would never be closed if something were thrown
    # before its thread has it; waiting can still be interrupted)
    @do  #130 (line in Coconut source)
    async def one() -> IO[bool]:  #131 (line in Coconut source)
        _coconut_case_match_to_0 = await nextConnection(settings, stop, s)  #132 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #133 (line in Coconut source)
        if TYPE_CHECKING:  #133 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #133 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #133 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #133 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #133 (line in Coconut source)
                _coconut_case_match_check_0 = True  #133 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #133 (line in Coconut source)
            return IO.__pure__(False)  #134 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #135 (line in Coconut source)
            if TYPE_CHECKING:  #135 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #135 (line in Coconut source)
                _coconut_match_set_name_conn = _coconut_sentinel  #135 (line in Coconut source)
                _coconut_match_set_name_peer = _coconut_sentinel  #135 (line in Coconut source)
                conn = _coconut_sentinel  #135 (line in Coconut source)
                peer = _coconut_sentinel  #135 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Just):  #135 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #135 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #135 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_1[0]  #135 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #135 (line in Coconut source)
                        _coconut_match_set_name_conn = _coconut_match_temp_2[0]  #135 (line in Coconut source)
                        _coconut_match_set_name_peer = _coconut_match_temp_2[1]  #135 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #135 (line in Coconut source)
            if _coconut_case_match_check_0:  #135 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #135 (line in Coconut source)
                peer = _coconut_match_set_name_peer  #135 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #135 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((conn, peer))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #135 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #135 (line in Coconut source)
                return forkConnection(settings, conns, settings.settingsClose, conn, peer, server(conn)).__fmap__(  #136 (line in Coconut source)
                    lambda _: True)  #137 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #132 (line in Coconut source)
            if TYPE_CHECKING:  #132 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #132 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #132 (line in Coconut source)
                    _coconut.match_already_handled()  #132 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #132 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #132 (line in Coconut source)
                    _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_match_to_0))[0]  #132 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #132 (line in Coconut source)
                        _coconut.match_already_handled()  #132 (line in Coconut source)
                    else:  #132 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #132 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #132 (line in Coconut source)
                else:  #132 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #132 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #132 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(one, None, lambda: {"IO": lambda: IO, "bool": lambda: bool})  #130 (line in Coconut source)


    return _coconut_tail_call_of(mask(lambda _: one()).__bind__)(  #140 (line in Coconut source)
        lambda more: _accept_all(settings, conns, stop, s, server) if more else IO.__pure__(()))  #141 (line in Coconut source)


# Clients:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_accept_all)  #121 (line in Coconut source)


class Settings(_coconut.NamedTuple("Settings", [("settingsOpenClientSocket", '_coconut.typing.Callable[[AddrInfo], IO[Socket]]'), ("settingsSelectAddrInfo", '_coconut.typing.Callable[[_coconut.typing.Sequence[AddrInfo]], AddrInfo]')])):  #150 (line in Coconut source)
    """
    data Settings
        settingsOpenClientSocket :: Settings -> AddrInfo -> IO Socket
        settingsSelectAddrInfo :: Settings -> NonEmpty AddrInfo -> AddrInfo
    """  #158 (line in Coconut source)


    #: defaultSettings :: Settings
    __slots__ = ()  #150 (line in Coconut source)
    _coconut_is_data = True  #150 (line in Coconut source)
    __match_args__ = ('settingsOpenClientSocket', 'settingsSelectAddrInfo')  #150 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #150 (line in Coconut source)
    def __eq__(self, other):  #150 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #150 (line in Coconut source)
    def __hash__(self):  #150 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #150 (line in Coconut source)
    if not TYPE_CHECKING:  #150 (line in Coconut source)
        settingsOpenClientSocket: _coconut.typing.Callable[[AddrInfo], IO[Socket]]  #150 (line in Coconut source)
        settingsSelectAddrInfo: _coconut.typing.Callable[[_coconut.typing.Sequence[AddrInfo]], AddrInfo]  #150 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #150 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #150 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #150 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #150 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #150 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (settingsOpenClientSocket, settingsSelectAddrInfo,) = _coconut.data_field_getters(2)  #150 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #150 (line in Coconut source)
    def __new__(cls,  #150 (line in Coconut source)
        settingsOpenClientSocket: _coconut.typing.Callable[[AddrInfo], IO[Socket]]=openClientSocket,  #151 (line in Coconut source)
        settingsSelectAddrInfo: _coconut.typing.Callable[[_coconut.typing.Sequence[AddrInfo]], AddrInfo]=_coconut.operator.itemgetter((0))):  #152 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (settingsOpenClientSocket, settingsSelectAddrInfo))  #150 (line in Coconut source)
    if not TYPE_CHECKING:  #150 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #150 (line in Coconut source)
        _field_defaults = {"settingsOpenClientSocket": __new__.__defaults__[0], "settingsSelectAddrInfo": __new__.__defaults__[1]}  #150 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('settingsOpenClientSocket', 'settingsSelectAddrInfo'))  #150 (line in Coconut source)

defaultSettings: Settings = Settings()  #162 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #162 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #165 (line in Coconut source)

@_coconut_tco  #173 (line in Coconut source)
def runTCPClient(  #165 (line in Coconut source)
    host: HostName,  #166 (line in Coconut source)
    port: ServiceName,  #167 (line in Coconut source)
    client: _coconut.typing.Callable[[Socket], IO[_coconut_typevar_A_0]]  #168 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_0]:  #169 (line in Coconut source)
    """
    runTCPClient :: HostName -> ServiceName -> (Socket -> IO a) -> IO a
    -- the client's result, with a connection that's closed after it
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(runTCPClientWithSettings)(defaultSettings, host, port, client)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runTCPClient)  #165 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #177 (line in Coconut source)

@_coconut_tco  #185 (line in Coconut source)
def runTCPClientWithSettings(  #177 (line in Coconut source)
    settings: Settings,  #178 (line in Coconut source)
    host: HostName,  #179 (line in Coconut source)
    port: ServiceName,  #180 (line in Coconut source)
    client: _coconut.typing.Callable[[Socket], IO[_coconut_typevar_A_1]]  #181 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_1]:  #182 (line in Coconut source)
    """
    runTCPClientWithSettings :: Settings -> HostName -> ServiceName -> (Socket -> IO a) -> IO a
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(resolve(Stream, Just(host), port, [AI_ADDRCONFIG(),], settings.settingsSelectAddrInfo).__bind__)(lambda info: (  #186 (line in Coconut source)
        bracket(settings.settingsOpenClientSocket(info), close, client)))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runTCPClientWithSettings)  #177 (line in Coconut source)


__all__ = [  #191 (line in Coconut source)
    "ServerSettings",  #192 (line in Coconut source)
    "defaultServerSettings",  #193 (line in Coconut source)
    "openClientSocket",  #194 (line in Coconut source)
    "openClientSocketWith",  #195 (line in Coconut source)
    "openClientSocketWithOptions",  #196 (line in Coconut source)
    "openClientSocketWithOpts",  #197 (line in Coconut source)
    "openTCPServerSocket",  #198 (line in Coconut source)
    "openTCPServerSocketWithOptions",  #199 (line in Coconut source)
    "openTCPServerSocketWithOpts",  #200 (line in Coconut source)
    "resolve",  #201 (line in Coconut source)
    "runTCPServer",  #202 (line in Coconut source)
    "runTCPServerWithSettings",  #203 (line in Coconut source)
    "runTCPServerWithSocket",  #204 (line in Coconut source)
    "runTCPServerWithSocketAndSettings",  #205 (line in Coconut source)
    "Settings",  #206 (line in Coconut source)
    "defaultSettings",  #207 (line in Coconut source)
    "runTCPClient",  #208 (line in Coconut source)
    "runTCPClientWithSettings"]  #209 (line in Coconut source)
