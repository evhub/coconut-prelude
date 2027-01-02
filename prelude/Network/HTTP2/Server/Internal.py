#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8420263f

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Network/HTTP2/Server/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HTTP2.Server.Internal: servers that answer requests from wherever they
like.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.foldable import mapM_  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.io import unIO  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #12 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #12 (line in Coconut source)
from prelude.Control.Exception import finally_  #13 (line in Coconut source)
from prelude.Control.Exception import throwIO  #13 (line in Coconut source)
from prelude.Control.Exception import try_  #13 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #14 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #14 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #14 (line in Coconut source)
from prelude.Control.Monad.STM import check  #14 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #14 (line in Coconut source)
from prelude.Control.Monad.STM import orElse  #14 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #14 (line in Coconut source)
from prelude.Control.Monad.STM import readTVarIO  #14 (line in Coconut source)
from prelude.Control.Monad.STM import throwSTM  #14 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #14 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import TQueue  #26 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import flushTQueue  #26 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import newTQueueIO  #26 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import readTQueue  #26 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import writeTQueue  #26 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #29 (line in Coconut source)
from prelude.Data.Maybe import fromMaybeNone  #30 (line in Coconut source)
from prelude.Network.Control.Flow import WindowSize  #31 (line in Coconut source)
from prelude.Network.Control.Flow import defaultMaxData  #31 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Server import Aux  #32 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Server import PushPromise  #32 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Server import Request  #32 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Server import Response  #32 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Server import Server  #32 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import Token  #35 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import tokenAuthority  #35 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import tokenHost  #35 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import tokenMethod  #35 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import tokenPath  #35 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import tokenScheme  #35 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import InpObj  #38 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import OutBodyBuilder  #38 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import StreamTerminated  #38 (line in Coconut source)
from prelude.Network.HTTP2.Frame import InternalError  #39 (line in Coconut source)
from prelude.Network.HTTP2.Frame import NoError  #39 (line in Coconut source)
from prelude.Network.HTTP2.Frame import ProtocolError  #39 (line in Coconut source)
from prelude.Network.HTTP2.Frame import RefusedStream  #39 (line in Coconut source)
from prelude.Network.HTTP2.Frame import connectionPreface  #39 (line in Coconut source)
from prelude.Network.HTTP2.H2.Connection import failure  #46 (line in Coconut source)
from prelude.Network.HTTP2.H2.Connection import farewell  #46 (line in Coconut source)
from prelude.Network.HTTP2.H2.Connection import finish  #46 (line in Coconut source)
from prelude.Network.HTTP2.H2.Connection import isNormal  #46 (line in Coconut source)
from prelude.Network.HTTP2.H2.Connection import runConnection  #46 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import Context  #49 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import Fields  #49 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import Stream  #49 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import Table  #49 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import closeStream  #49 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import control  #49 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import goAway  #49 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import newContext  #49 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import openStream  #49 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import sendFields  #49 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import sendPing  #49 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import spawn  #49 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import stopReading  #49 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import within  #49 (line in Coconut source)
from prelude.Network.HTTP2.H2.Headers import tokenHeaders  #65 (line in Coconut source)
from prelude.Network.HTTP2.H2.Message import failed  #66 (line in Coconut source)
from prelude.Network.HTTP2.H2.Message import sendInformational  #66 (line in Coconut source)
from prelude.Network.HTTP2.H2.Message import sendMessage  #66 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import Config  #67 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import ConnectionIsClosed  #67 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import ConnectionIsTimeout  #67 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import HTTP2Error  #67 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import Settings  #67 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import StreamErrorIsSent  #67 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import defaultSettings  #67 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import readNGivingUp  #67 (line in Coconut source)
from prelude.Network.HTTP2.H2.Watchdog import Watchdog  #77 (line in Coconut source)
from prelude.Network.HTTP2.H2.Watchdog import appsChanged  #77 (line in Coconut source)
from prelude.Network.HTTP2.H2.Watchdog import limitDrain  #77 (line in Coconut source)
from prelude.Network.HTTP2.H2.Watchdog import newWatchdog  #77 (line in Coconut source)
from prelude.Network.HTTP2.H2.Watchdog import timedOutSTM  #77 (line in Coconut source)
from prelude.Network.HTTP2.H2.Watchdog import isTimedOut  #77 (line in Coconut source)
from prelude.Network.HTTP2.H2.Watchdog import watch  #77 (line in Coconut source)


class ServerConfig(_coconut.NamedTuple("ServerConfig", [("numberOfWorkers", 'int'), ("connectionWindowSize", 'WindowSize'), ("settings", 'Settings'), ("drainTimeout", 'int')])):  #82 (line in Coconut source)
    """
    data ServerConfig = ServerConfig {
        numberOfWorkers :: Int,             -- (isn't used any more)
        connectionWindowSize :: WindowSize, -- how much can come before it's read
        settings :: Settings,
        drainTimeout :: Int
            -- in microseconds: how long everything may stand still once the
            --  server goes away
    }
    """  #97 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ('numberOfWorkers', 'connectionWindowSize', 'settings', 'drainTimeout')  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        numberOfWorkers: int  #82 (line in Coconut source)
        connectionWindowSize: WindowSize  #82 (line in Coconut source)
        settings: Settings  #82 (line in Coconut source)
        drainTimeout: int  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numberOfWorkers, connectionWindowSize, settings, drainTimeout,) = _coconut.data_field_getters(4)  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)
    def __new__(cls,  #82 (line in Coconut source)
        numberOfWorkers: int=8,  #83 (line in Coconut source)
        connectionWindowSize: WindowSize=defaultMaxData,  #84 (line in Coconut source)
        settings: Settings=defaultSettings,  #85 (line in Coconut source)
        drainTimeout: int=30000000):  #86 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (numberOfWorkers, connectionWindowSize, settings, drainTimeout))  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #82 (line in Coconut source)
        _field_defaults = {"numberOfWorkers": __new__.__defaults__[0], "connectionWindowSize": __new__.__defaults__[1], "settings": __new__.__defaults__[2], "drainTimeout": __new__.__defaults__[3]}  #82 (line in Coconut source)
    __record_syntax__ = True  #98 (line in Coconut source)


    #: defaultServerConfig :: ServerConfig
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numberOfWorkers', 'connectionWindowSize', 'settings', 'drainTimeout'))  #98 (line in Coconut source)

defaultServerConfig: ServerConfig = ServerConfig()  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #102 (line in Coconut source)

if TYPE_CHECKING:  #104 (line in Coconut source)
    Launch = _coconut.TypeAliasType("Launch", '_coconut.typing.Callable[[Context, Stream, InpObj], None]')  # type: _coconut.typing.TypeAlias  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    Launch = _coconut_type_alias('Launch', '_coconut.typing.Callable[[Context, Stream, InpObj], None]', _coconut.globals())  #104 (line in Coconut source)



# Connections:


def _is_greeted(config: Config, watchdog: Watchdog, goAwayNow: STM[T.Any]) -> bool:  #110 (line in Coconut source)
    """Reads how HTTP/2 starts, and whether that's what came."""  #111 (line in Coconut source)
    preface = readNGivingUp(  #112 (line in Coconut source)
        config,  #113 (line in Coconut source)
        len(connectionPreface),  #114 (line in Coconut source)
        (orElse)(timedOutSTM(watchdog), goAwayNow))  #115 (line in Coconut source)
    if preface is None and isTimedOut(watchdog):  #117 (line in Coconut source)
        raise ConnectionIsTimeout()  #118 (line in Coconut source)
    if preface is not None and preface != connectionPreface:  #119 (line in Coconut source)
        unIO(config.confSendAll(goAwayFrame(b"Preface mismatch")))  #120 (line in Coconut source)
    return preface == connectionPreface  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_greeted)  #110 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def goAwayFrame(reason: bytes) -> bytes:  #124 (line in Coconut source)
    return _coconut_tail_call_of(goAway)(  #124 (line in Coconut source)
        T.cast(T.Any, None), 0, ProtocolError, reason)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(goAwayFrame)  #124 (line in Coconut source)


def serve(  #129 (line in Coconut source)
    sconfig: ServerConfig,  #130 (line in Coconut source)
    config: Config,  #131 (line in Coconut source)
    launch: Launch,  #132 (line in Coconut source)
    shutdown: Maybe[STM[T.Any]],  #133 (line in Coconut source)
    begin: _coconut.typing.Callable[[Context], None]=const(None),  #134 (line in Coconut source)
    problem: _coconut.typing.Callable[[], _coconut.typing.Optional[BaseException]]=lambda: None  #135 (line in Coconut source)
    ) -> None:  #136 (line in Coconut source)
    """Serves a connection until it's over, or until there's a problem."""  #137 (line in Coconut source)
    watchdog = newWatchdog(config.confTimeout, (isinstance)(shutdown, Just))  #138 (line in Coconut source)
    if not _is_greeted_in_time(config, watchdog, shutdown):  #139 (line in Coconut source)
        return  #140 (line in Coconut source)
    ctx = newContext(  #141 (line in Coconut source)
        True, config, sconfig.settings, sconfig.connectionWindowSize, watchdog, launch)  #142 (line in Coconut source)
    begin(ctx)  #144 (line in Coconut source)
    if (isinstance)(shutdown, Just):  #145 (line in Coconut source)
        unIO(forkIO(_going_away(ctx, sconfig.drainTimeout, shutdown.x)))  #146 (line in Coconut source)
    runConnection(ctx, _coconut_partial(_conclude, ctx, problem))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(serve)  #129 (line in Coconut source)


def _is_greeted_in_time(  #150 (line in Coconut source)
    config: Config,  #151 (line in Coconut source)
    watchdog: Watchdog,  #152 (line in Coconut source)
    shutdown: Maybe[STM[T.Any]]  #153 (line in Coconut source)
    ) -> bool:  #154 (line in Coconut source)
    # (the connection's own watchdog starts with it)
    guard = (  #156 (line in Coconut source)
        Just(unIO(forkIO(watch(watchdog, lambda: None))))  #157 (line in Coconut source)
        if config.confTimeout > 0  #158 (line in Coconut source)
        else nothing)  #159 (line in Coconut source)
    try:  #161 (line in Coconut source)
        return _is_greeted(  #162 (line in Coconut source)
            config,  #163 (line in Coconut source)
            watchdog,  #164 (line in Coconut source)
            shutdown.x if (isinstance)(shutdown, Just) else STM.__empty__())  #165 (line in Coconut source)
    finally:  #167 (line in Coconut source)
        if (isinstance)(guard, Just):  #168 (line in Coconut source)
            unIO(killThread(guard.x))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_greeted_in_time)  #150 (line in Coconut source)


def _conclude(  #172 (line in Coconut source)
    ctx: Context,  #173 (line in Coconut source)
    problem: _coconut.typing.Callable[[], _coconut.typing.Optional[BaseException]],  #174 (line in Coconut source)
    err: _coconut.typing.Optional[BaseException]  #175 (line in Coconut source)
    ) -> Unit:  #176 (line in Coconut source)
    wrong = problem()  #177 (line in Coconut source)
    if wrong is not None:  #178 (line in Coconut source)
        farewell(ctx, InternalError, b"application failed")  #179 (line in Coconut source)
        raise wrong  #180 (line in Coconut source)
    if err is None or isNormal(ctx, err):  #181 (line in Coconut source)
        farewell(ctx, NoError, b"no error")  #182 (line in Coconut source)
        return ()  #183 (line in Coconut source)
    raise failure(ctx, err)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_conclude)  #172 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def _stopping(ctx: Context) -> STM[T.Any]:  #187 (line in Coconut source)
    return _coconut_tail_call_of(readTVar(ctx.table).__bind__)(  #187 (line in Coconut source)
        lambda table: check(table.isStopping))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stopping)  #187 (line in Coconut source)


_GOING = b"goaway\0\0"  #192 (line in Coconut source)
_LAST_STREAM = 2**31 - 1  #193 (line in Coconut source)


@do  #196 (line in Coconut source)
@_coconut_lazy_annotated  #197 (line in Coconut source)
async def _going_away(  #197 (line in Coconut source)
    ctx: Context,  #198 (line in Coconut source)
    drainTimeout: int,  #199 (line in Coconut source)
    shutdown: STM[T.Any]  #200 (line in Coconut source)
    ) -> IO[T.Any]:  #201 (line in Coconut source)
    """
    Goes away once it's told to: first without saying where, so that what the
    client has sent in the meantime is answered too, and then for good.
    """  #205 (line in Coconut source)
    isTold = await atomically(  #206 (line in Coconut source)
        (orElse)(shutdown.__fmap__(const(True)), _stopping(ctx).__fmap__(const(False))))  #207 (line in Coconut source)
    if not isTold:  #209 (line in Coconut source)
        return IO.__pure__(())  #210 (line in Coconut source)
    await IO(lambda: limitDrain(ctx.watchdog, drainTimeout))  #211 (line in Coconut source)
    await atomically(control(  #212 (line in Coconut source)
        ctx, goAway(ctx, _LAST_STREAM, NoError, b"going away")  #213 (line in Coconut source)
        ).__bind__(lambda _: sendPing(ctx, _GOING)))  #214 (line in Coconut source)
    await IO(lambda: within(1000000  #215 (line in Coconut source)
        , readTVar(ctx.pingAcked).__bind__(lambda opaque: check(opaque == _GOING))))  #216 (line in Coconut source)
    await atomically(_going(ctx))  #218 (line in Coconut source)
    return atomically((orElse)(_gone(ctx).__bind__(lambda _: finish(ctx)), _stopping(ctx)))  #219 (line in Coconut source)



@do  #222 (line in Coconut source)
@_coconut_lazy_annotated  #223 (line in Coconut source)
async def _going(ctx: Context) -> STM[T.Any]:  #223 (line in Coconut source)
    table = await readTVar(ctx.table)  #224 (line in Coconut source)
    await writeTVar(ctx.table, table._replace(myGoAway=Just(table.admitted)))  #225 (line in Coconut source)
    return control(ctx, goAway(ctx, table.admitted, NoError, b"going away"))  #226 (line in Coconut source)



@_coconut_tco  #229 (line in Coconut source)
def _gone(ctx: Context) -> STM[T.Any]:  #229 (line in Coconut source)
    return _coconut_tail_call_of(readTVar(ctx.table).__bind__)(  #229 (line in Coconut source)
        lambda table: check(all([sid % 2 == 0 for sid in table.streams])))  #230 (line in Coconut source)


# Requests:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gone)  #229 (line in Coconut source)


@do  #237 (line in Coconut source)
@_coconut_lazy_annotated  #238 (line in Coconut source)
async def _answering(  #238 (line in Coconut source)
    ctx: Context,  #239 (line in Coconut source)
    stream: Stream,  #240 (line in Coconut source)
    server: Server,  #241 (line in Coconut source)
    message: InpObj  #242 (line in Coconut source)
    ) -> IO[T.Any]:  #243 (line in Coconut source)
    req = Request(message)  #244 (line in Coconut source)
    aux = Aux(  #245 (line in Coconut source)
        ctx.config.confMySockAddr,  #246 (line in Coconut source)
        ctx.config.confPeerSockAddr,  #247 (line in Coconut source)
        lambda status, headers: sendInformational(ctx, stream, tokenHeaders([  #248 (line in Coconut source)
            (mk(b":status"), str(status.statusCode).encode()), *headers])))  #249 (line in Coconut source)
    result = await try_(  #252 (line in Coconut source)
        # (begun in here, since it can be a function that does things)
        IO(lambda: server(req, aux, _coconut_partial(_respond, ctx, stream, req))).__bind__(ident),  #254 (line in Coconut source)
        BaseException)  #255 (line in Coconut source)
    _coconut_case_match_to_0 = result  #257 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #258 (line in Coconut source)
    if TYPE_CHECKING:  #258 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #258 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #258 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #258 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #258 (line in Coconut source)
            _coconut_case_match_check_0 = True  #258 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #258 (line in Coconut source)
        return IO.__pure__(())  #259 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #260 (line in Coconut source)
        if TYPE_CHECKING:  #260 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #260 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #260 (line in Coconut source)
            err = _coconut.unmatched  #260 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #260 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #260 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #260 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_1[0]  #260 (line in Coconut source)
                _coconut_case_match_check_0 = True  #260 (line in Coconut source)
        if _coconut_case_match_check_0:  #260 (line in Coconut source)
            err = _coconut_match_set_name_err  #260 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #260 (line in Coconut source)
            await IO(lambda: failed(ctx, stream, err))  #261 (line in Coconut source)
            return (  #262 (line in Coconut source)
                IO.__pure__(())  #263 (line in Coconut source)
                if (isinstance)(err, HTTP2Error) or (isinstance)(err, StreamTerminated)  #264 (line in Coconut source)
                else throwIO(err))  #265 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #257 (line in Coconut source)
        if TYPE_CHECKING:  #257 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #257 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #257 (line in Coconut source)
                _coconut.match_already_handled()  #257 (line in Coconut source)
            else:  #257 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #257 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #257 (line in Coconut source)
            assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(Right, 1)[0] or Right, _coconut.unhandled_data_type(Left, 1)[0] or Left))  #257 (line in Coconut source)


def _launched(server: Server, ctx: Context, stream: Stream, message: InpObj) -> None:  #269 (line in Coconut source)
    appsChanged(ctx.watchdog, 1)  #270 (line in Coconut source)
    spawn(  #271 (line in Coconut source)
        ctx,  #272 (line in Coconut source)
        (finally_)(_answering(ctx, stream, server, message), IO(lambda: _left(ctx, stream))))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_launched)  #269 (line in Coconut source)


def _left(ctx: Context, stream: Stream) -> None:  #277 (line in Coconut source)
    """What happens once nobody deals with a request any more."""  #278 (line in Coconut source)
    appsChanged(ctx.watchdog, -1)  #279 (line in Coconut source)
    unIO(atomically(stopReading(ctx, stream)))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_left)  #277 (line in Coconut source)


@do  #283 (line in Coconut source)
@_coconut_lazy_annotated  #284 (line in Coconut source)
async def _respond(  #284 (line in Coconut source)
    ctx: Context,  #285 (line in Coconut source)
    stream: Stream,  #286 (line in Coconut source)
    req: Request,  #287 (line in Coconut source)
    res: Response,  #288 (line in Coconut source)
    pushes: _coconut.typing.Sequence[PushPromise]  #289 (line in Coconut source)
    ) -> IO[Unit]:  #290 (line in Coconut source)
    await IO(lambda: consume([_push(ctx, stream, req, push) for push in pushes]))  #291 (line in Coconut source)
    return sendMessage(ctx, stream, res.outObj)  #292 (line in Coconut source)



def _push(ctx: Context, parent: Stream, req: Request, push: PushPromise) -> None:  #295 (line in Coconut source)
    """Promises the response to a request that the client may make, and sends it."""  #296 (line in Coconut source)
    table = req.inpObj.inpObjHeaders[1]  #297 (line in Coconut source)
    @_coconut_tco  #298 (line in Coconut source)
    def value(token: Token) -> _coconut.typing.Optional[bytes]:  #298 (line in Coconut source)
        return _coconut_tail_call_of(table.get)(token.tokenKey)  #298 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(value, None, lambda: {"Token": lambda: Token, "_coconut": lambda: _coconut, "bytes": lambda: bytes})  #298 (line in Coconut source)


    scheme = value(tokenScheme)  #299 (line in Coconut source)
    authority = (value(tokenHost) if (__coconut_none_coalesce_0__ := value(tokenAuthority)) is None else __coconut_none_coalesce_0__)  #300 (line in Coconut source)
    if scheme is None or authority is None:  #301 (line in Coconut source)
        return  #302 (line in Coconut source)
    promised = unIO(atomically(_promising(ctx, parent, [  #303 (line in Coconut source)
        (tokenMethod, b"GET"),  #304 (line in Coconut source)
        (tokenScheme, scheme),  #305 (line in Coconut source)
        (tokenAuthority, authority),  #306 (line in Coconut source)
        (tokenPath, push.promiseRequestPath)])))  #307 (line in Coconut source)
    if (isinstance)(promised, Just):  #309 (line in Coconut source)
        stream = promised.x  #310 (line in Coconut source)
        appsChanged(ctx.watchdog, 1)  #311 (line in Coconut source)
        spawn(  #312 (line in Coconut source)
            ctx,  #313 (line in Coconut source)
            (finally_)(  #315 (line in Coconut source)
            _pushing(ctx, stream, push.promiseResponse),  #314 (line in Coconut source)
            IO(lambda: appsChanged(ctx.watchdog, -1))))  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_push)  #295 (line in Coconut source)


@do  #319 (line in Coconut source)
@_coconut_lazy_annotated  #320 (line in Coconut source)
async def _pushing(ctx: Context, stream: Stream, res: Response) -> IO[T.Any]:  #320 (line in Coconut source)
    result = await try_(sendMessage(ctx, stream, res.outObj), BaseException)  #321 (line in Coconut source)
    return (  #322 (line in Coconut source)
        IO(lambda: failed(ctx, stream, result.x))  #323 (line in Coconut source)
        if (isinstance)(result, Left)  #324 (line in Coconut source)
        else IO.__pure__(()))  #325 (line in Coconut source)



def _has_room(table: Table) -> bool:  #329 (line in Coconut source)
    return (table.peer.enablePush  #330 (line in Coconut source)
        and (isinstance)(table.theirGoAway, Nothing)  #331 (line in Coconut source)
        and not table.isStopping  #332 (line in Coconut source)
        and table.next <= _LAST_STREAM  #333 (line in Coconut source)
        and (  #334 (line in Coconut source)
            (isinstance)(table.peer.maxConcurrentStreams, Nothing)  #335 (line in Coconut source)
            or len(  #336 (line in Coconut source)
                [sid for sid in table.streams if sid % 2 == 0]  #337 (line in Coconut source)
            ) < table.peer.maxConcurrentStreams.x))  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has_room)  #329 (line in Coconut source)


@do  #343 (line in Coconut source)
@_coconut_lazy_annotated  #344 (line in Coconut source)
async def _promising(  #344 (line in Coconut source)
    ctx: Context,  #345 (line in Coconut source)
    parent: Stream,  #346 (line in Coconut source)
    fields: _coconut.typing.Sequence[T.Any]  #347 (line in Coconut source)
    ) -> STM[Maybe[Stream]]:  #348 (line in Coconut source)
    table = await readTVar(ctx.table)  #349 (line in Coconut source)
    if not _has_room(table) or parent.streamNumber not in table.streams:  #350 (line in Coconut source)
        return STM.__pure__(nothing)  #351 (line in Coconut source)
    await writeTVar(ctx.table, table._replace(next=table.next + 2))  #352 (line in Coconut source)
    stream = await openStream(ctx, table.next, True, False)  #353 (line in Coconut source)
    await sendFields(  #354 (line in Coconut source)
        ctx, Fields(table.next, fields, False, True, Just(parent.streamNumber)))  #355 (line in Coconut source)
    return STM.__pure__(Just(stream))  #357 (line in Coconut source)



@_coconut_tco  #360 (line in Coconut source)
def run(sconfig: ServerConfig, config: Config, server: Server) -> IO[Unit]:  #360 (line in Coconut source)
    """
    run :: ServerConfig -> Config -> Server -> IO ()
    -- serves a connection
    """  #364 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (() if (__coconut_none_coalesce_1__ := serve(sconfig, config, _coconut_partial(_launched, server), nothing)) is None else __coconut_none_coalesce_1__))  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #360 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def runGracefully(  #368 (line in Coconut source)
    sconfig: ServerConfig,  #369 (line in Coconut source)
    config: Config,  #370 (line in Coconut source)
    server: Server,  #371 (line in Coconut source)
    shutdown: STM[T.Any]  #372 (line in Coconut source)
    ) -> IO[Unit]:  #373 (line in Coconut source)
    """
    runGracefully :: ServerConfig -> Config -> Server -> STM () -> IO ()
    -- until the STM doesn't retry any more: then what has been asked for is
    --  still answered, but nothing else
    """  #378 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (() if (__coconut_none_coalesce_2__ := serve(  #379 (line in Coconut source)
        sconfig, config, _coconut_partial(_launched, server), Just(shutdown))) is None else __coconut_none_coalesce_2__))  #380 (line in Coconut source)


# Answering elsewhere:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runGracefully)  #368 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #387 (line in Coconut source)
if TYPE_CHECKING:  #387 (line in Coconut source)
    class _coconut_data_fields_ServerIO(_coconut.typing.Tuple['T.Any', 'T.Any', 'IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, Request])]', '_coconut.typing.Callable[[_coconut_typevar_A_0, Response], IO[Unit]]', 'IO[Unit]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #387 (line in Coconut source)
        __match_args__ = ('sioMySockAddr', 'sioPeerSockAddr', 'sioReadRequest', 'sioWriteResponse', 'sioDone')  #387 (line in Coconut source)
        def __new__(cls,  #387 (line in Coconut source)
            sioMySockAddr: 'T.Any',  #388 (line in Coconut source)
            sioPeerSockAddr: 'T.Any',  #389 (line in Coconut source)
            sioReadRequest: 'IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, Request])]',  #390 (line in Coconut source)
            sioWriteResponse: '_coconut.typing.Callable[[_coconut_typevar_A_0, Response], IO[Unit]]',  #391 (line in Coconut source)
            sioDone: 'IO[Unit]'):  #392 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #387 (line in Coconut source)
        @_coconut.property  #387 (line in Coconut source)
        def sioMySockAddr(self) -> 'T.Any':  #387 (line in Coconut source)
            raise _coconut.NotImplementedError()  #387 (line in Coconut source)
        @_coconut.property  #387 (line in Coconut source)
        def sioPeerSockAddr(self) -> 'T.Any':  #387 (line in Coconut source)
            raise _coconut.NotImplementedError()  #387 (line in Coconut source)
        @_coconut.property  #387 (line in Coconut source)
        def sioReadRequest(self) -> 'IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, Request])]':  #387 (line in Coconut source)
            raise _coconut.NotImplementedError()  #387 (line in Coconut source)
        @_coconut.property  #387 (line in Coconut source)
        def sioWriteResponse(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_0, Response], IO[Unit]]':  #387 (line in Coconut source)
            raise _coconut.NotImplementedError()  #387 (line in Coconut source)
        @_coconut.property  #387 (line in Coconut source)
        def sioDone(self) -> 'IO[Unit]':  #387 (line in Coconut source)
            raise _coconut.NotImplementedError()  #387 (line in Coconut source)
else:  #387 (line in Coconut source)
    class _coconut_data_fields_ServerIO(_coconut.NamedTuple("ServerIO", [("sioMySockAddr", 'T.Any'), ("sioPeerSockAddr", 'T.Any'), ("sioReadRequest", 'IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, Request])]'), ("sioWriteResponse", '_coconut.typing.Callable[[_coconut_typevar_A_0, Response], IO[Unit]]'), ("sioDone", 'IO[Unit]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #387 (line in Coconut source)
        __slots__ = ()  #387 (line in Coconut source)
class ServerIO(_coconut_data_fields_ServerIO[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #387 (line in Coconut source)
    """
    data ServerIO a = ServerIO {
        sioMySockAddr :: SockAddr,
        sioPeerSockAddr :: SockAddr,
        sioReadRequest :: IO (a, Request),          -- waits for the next one
        sioWriteResponse :: a -> Response -> IO (), -- only with a body from a Builder
        sioDone :: IO ()                            -- refuses whatever else comes
    }
    """  #402 (line in Coconut source)


    __slots__ = ()  #387 (line in Coconut source)
    _coconut_is_data = True  #387 (line in Coconut source)
    __match_args__ = ('sioMySockAddr', 'sioPeerSockAddr', 'sioReadRequest', 'sioWriteResponse', 'sioDone')  #387 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #387 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #387 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #387 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #387 (line in Coconut source)
    def __eq__(self, other):  #387 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #387 (line in Coconut source)
    def __hash__(self):  #387 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #387 (line in Coconut source)
    if not TYPE_CHECKING:  #387 (line in Coconut source)
        sioMySockAddr: T.Any  #387 (line in Coconut source)
        sioPeerSockAddr: T.Any  #387 (line in Coconut source)
        sioReadRequest: IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, Request])]  #387 (line in Coconut source)
        sioWriteResponse: _coconut.typing.Callable[[_coconut_typevar_A_0, Response], IO[Unit]]  #387 (line in Coconut source)
        sioDone: IO[Unit]  #387 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #387 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #387 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #387 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #387 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #387 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #387 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sioMySockAddr, sioPeerSockAddr, sioReadRequest, sioWriteResponse, sioDone,) = _coconut.data_field_getters(5)  #387 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #387 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sioMySockAddr', 'sioPeerSockAddr', 'sioReadRequest', 'sioWriteResponse', 'sioDone'))  #387 (line in Coconut source)

if TYPE_CHECKING:  #405 (line in Coconut source)
    Requests = _coconut.TypeAliasType("Requests", 'TQueue[(_coconut.typing.Tuple[Stream, Request])]')  # type: _coconut.typing.TypeAlias  #405 (line in Coconut source)
else:  #405 (line in Coconut source)
    Requests = _coconut_type_alias('Requests', 'TQueue[(_coconut.typing.Tuple[Stream, Request])]', _coconut.globals())  #405 (line in Coconut source)



class _Application(_coconut.NamedTuple("_Application", [("requests", 'Requests'), ("isOver", 'TVar[bool]'), ("failure", 'TVar[Maybe[BaseException]]')])):  #408 (line in Coconut source)
    __slots__ = ()  #408 (line in Coconut source)
    _coconut_is_data = True  #408 (line in Coconut source)
    __match_args__ = ('requests', 'isOver', 'failure')  #408 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #408 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #408 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #408 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #408 (line in Coconut source)
    def __eq__(self, other):  #408 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #408 (line in Coconut source)
    def __hash__(self):  #408 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #408 (line in Coconut source)
    if not TYPE_CHECKING:  #408 (line in Coconut source)
        requests: Requests  #408 (line in Coconut source)
        isOver: TVar[bool]  #408 (line in Coconut source)
        failure: TVar[Maybe[BaseException]]  #408 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #408 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #408 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #408 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #408 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #408 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (requests, isOver, failure,) = _coconut.data_field_getters(3)  #408 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #408 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('requests', 'isOver', 'failure'))  #408 (line in Coconut source)


def _queued(app: _Application, ctx: Context, stream: Stream, message: InpObj) -> None:  #415 (line in Coconut source)
    if unIO(readTVarIO(app.isOver)):  #416 (line in Coconut source)
        _refuse(ctx, stream)  #417 (line in Coconut source)
    else:  #418 (line in Coconut source)
        appsChanged(ctx.watchdog, 1)  #419 (line in Coconut source)
        unIO(atomically(writeTQueue(app.requests, (stream, Request(message)))))  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_queued)  #415 (line in Coconut source)


def _refuse(ctx: Context, stream: Stream) -> None:  #423 (line in Coconut source)
    err = StreamErrorIsSent(RefusedStream, stream.streamNumber, b"runIO is done")  #424 (line in Coconut source)
    unIO(atomically(closeStream(ctx, stream, err, Just(RefusedStream))))  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_refuse)  #423 (line in Coconut source)


@do  #428 (line in Coconut source)
@_coconut_lazy_annotated  #429 (line in Coconut source)
async def _next_request(ctx: Context, app: _Application) -> STM[(_coconut.typing.Tuple[Stream, Request])]:  #429 (line in Coconut source)
    table = await readTVar(ctx.table)  #430 (line in Coconut source)
    return (  #431 (line in Coconut source)
        throwSTM(table.end.x)  #432 (line in Coconut source)
        if (isinstance)(table.end, Just)  #433 (line in Coconut source)
        else throwSTM(ConnectionIsClosed())  #434 (line in Coconut source)
        if table.isStopping  #435 (line in Coconut source)
        else readTQueue(app.requests))  #436 (line in Coconut source)



@_coconut_tco  #440 (line in Coconut source)
def _write(ctx: Context, stream: Stream, res: Response) -> IO[Unit]:  #440 (line in Coconut source)
    if not (isinstance)(res.outObj.outObjBody, OutBodyBuilder):  #441 (line in Coconut source)
        raise TypeError("Response other than OutBodyBuilder is not supported")  #442 (line in Coconut source)
    return _coconut_tail_call_of((finally_))(sendMessage(ctx, stream, res.outObj), IO(lambda: _left(ctx, stream)))  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #440 (line in Coconut source)


@do  #446 (line in Coconut source)
@_coconut_lazy_annotated  #447 (line in Coconut source)
async def _done(ctx: Context, app: _Application) -> IO[Unit]:  #447 (line in Coconut source)
    """Refuses requests that nobody has read."""  #448 (line in Coconut source)
    await atomically(writeTVar(app.isOver, True))  #449 (line in Coconut source)
    left = await atomically(flushTQueue(app.requests))  #450 (line in Coconut source)
    return mapM_(lambda request: IO(lambda: ((__coconut_none_coalesce_3__ if (__coconut_none_coalesce_3__ := _refuse(ctx, request[0])) else () if __coconut_none_coalesce_3__ is None else __coconut_none_coalesce_3__) if TYPE_CHECKING else () if (__coconut_none_coalesce_3__ := _refuse(ctx, request[0])) is None else __coconut_none_coalesce_3__)), left)  #451 (line in Coconut source)



def _begun(  #454 (line in Coconut source)
    action: _coconut.typing.Callable[[ServerIO[Stream]], IO[IO[T.Any]]],  #455 (line in Coconut source)
    app: _Application,  #456 (line in Coconut source)
    ctx: Context  #457 (line in Coconut source)
    ) -> None:  #458 (line in Coconut source)
    main = unIO(action(ServerIO(  #459 (line in Coconut source)
        ctx.config.confMySockAddr,  #460 (line in Coconut source)
        ctx.config.confPeerSockAddr,  #461 (line in Coconut source)
        atomically(_next_request(ctx, app)),  #462 (line in Coconut source)
        _coconut_partial(_write, ctx),  #463 (line in Coconut source)
        _done(ctx, app))))  #464 (line in Coconut source)
    appsChanged(ctx.watchdog, 1)  #466 (line in Coconut source)
    spawn(ctx, _application(ctx, app, main))  #467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_begun)  #454 (line in Coconut source)


@do  #470 (line in Coconut source)
@_coconut_lazy_annotated  #471 (line in Coconut source)
async def _application(ctx: Context, app: _Application, main: IO[T.Any]) -> IO[T.Any]:  #471 (line in Coconut source)
    result = await try_(main, BaseException)  #472 (line in Coconut source)
    await IO(lambda: appsChanged(ctx.watchdog, -1))  #473 (line in Coconut source)
    if (isinstance)(result, Left):  #474 (line in Coconut source)
        await atomically(writeTVar(app.failure, Just(result.x)))  #475 (line in Coconut source)
        return atomically(finish(ctx))  #476 (line in Coconut source)
    await _done(ctx, app)  #477 (line in Coconut source)
    return atomically(_all_sent(ctx).__bind__(lambda _: finish(ctx)))  #478 (line in Coconut source)



@_coconut_tco  #481 (line in Coconut source)
def _all_sent(ctx: Context) -> STM[T.Any]:  #481 (line in Coconut source)
    return _coconut_tail_call_of(readTVar(ctx.outgoing).__bind__)(lambda out: check(  #481 (line in Coconut source)
        out.isDone  #482 (line in Coconut source)
        or not any([bool(body.chunks) for body in out.bodies.values()])))  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_sent)  #481 (line in Coconut source)


@_coconut_tco  #487 (line in Coconut source)
def runIO(  #487 (line in Coconut source)
    sconfig: ServerConfig,  #488 (line in Coconut source)
    config: Config,  #489 (line in Coconut source)
    action: _coconut.typing.Callable[[ServerIO[Stream]], IO[IO[T.Any]]]  #490 (line in Coconut source)
    ) -> IO[Unit]:  #491 (line in Coconut source)
    """
    runIO :: ServerConfig -> Config -> (ServerIO Stream -> IO (IO ())) -> IO ()
    -- serves a connection with one program that reads requests and answers
    --  them, in any order; the connection is over when it is
    """  #496 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _run_io(sconfig, config, action, nothing))  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runIO)  #487 (line in Coconut source)


@_coconut_tco  #500 (line in Coconut source)
def runIOGracefully(  #500 (line in Coconut source)
    sconfig: ServerConfig,  #501 (line in Coconut source)
    config: Config,  #502 (line in Coconut source)
    action: _coconut.typing.Callable[[ServerIO[Stream]], IO[IO[T.Any]]],  #503 (line in Coconut source)
    shutdown: STM[T.Any]  #504 (line in Coconut source)
    ) -> IO[Unit]:  #505 (line in Coconut source)
    """
    runIOGracefully
        :: ServerConfig -> Config -> (ServerIO Stream -> IO (IO ())) -> STM () -> IO ()
    """  #509 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _run_io(sconfig, config, action, Just(shutdown)))  #510 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runIOGracefully)  #500 (line in Coconut source)


def _run_io(  #513 (line in Coconut source)
    sconfig: ServerConfig,  #514 (line in Coconut source)
    config: Config,  #515 (line in Coconut source)
    action: _coconut.typing.Callable[[ServerIO[Stream]], IO[IO[T.Any]]],  #516 (line in Coconut source)
    shutdown: Maybe[STM[T.Any]]  #517 (line in Coconut source)
    ) -> Unit:  #518 (line in Coconut source)
    app = _Application(  #519 (line in Coconut source)
        unIO(newTQueueIO), unIO(newTVarIO(False)), unIO(newTVarIO(nothing)))  #520 (line in Coconut source)
    serve(  #522 (line in Coconut source)
        sconfig,  #523 (line in Coconut source)
        config,  #524 (line in Coconut source)
        _coconut_partial(_queued, app),  #525 (line in Coconut source)
        shutdown,  #526 (line in Coconut source)
        _coconut_partial(_begun, action, app),  #527 (line in Coconut source)
        lambda: fromMaybeNone(unIO(readTVarIO(app.failure))))  #528 (line in Coconut source)
    return ()  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_io)  #513 (line in Coconut source)


__all__ = [  #533 (line in Coconut source)
    "defaultServerConfig",  #534 (line in Coconut source)
    "run",  #535 (line in Coconut source)
    "runGracefully",  #536 (line in Coconut source)
    "runIO",  #537 (line in Coconut source)
    "runIOGracefully",  #538 (line in Coconut source)
    "ServerConfig",  #539 (line in Coconut source)
    "ServerIO",  #540 (line in Coconut source)
    "Stream"]  #541 (line in Coconut source)
