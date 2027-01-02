#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9d75e4ed

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../../prelude-source/Network/Wai/Handler/Warp/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wai.Handler.Warp (the warp package): a server for the applications of
Network.Wai, with a thread for each connection.

    run(8080, app) |> unIO          # until it's interrupted

    settings = (
        defaultSettings
        |> setPort$(8080)
        |> setHost$("127.0.0.1")
        |> setBeforeMainLoop$(putStrLn("Ready!"))
    )
    runSettings(settings, app) |> unIO

    # for tests: a server that only lasts as long as the action
    testWithApplication(pure(app), port => httpLBS(parseRequest_(f"http://localhost:{port}/")))

It speaks HTTP/1.0, 1.1, and 2 (by https, where browsers ask for it, or to
clients that start with it). It isn't nearly as fast as Haskell's Warp, so
anything with many visitors should have a server like nginx in front of it,
which is also the usual way to have https (though there's
Network.Wai.Handler.WarpTLS).

By HTTP/2, an application can send files before they're asked for:

    def app(req: Request, respond: Response -> IO[ResponseReceived]) -> IO[ResponseReceived] = (
        setHTTP2Data(req, Just(defaultHTTP2Data._replace(http2dataPushPromise=[
            PushPromise(b"/style.css", "style.css", [(hContentType, b"text/css")])
        ]))) `seqM` respond(page)
    )

This doesn't have the settings of Haskell's that are about how its threads
and caches work.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



import os as _os  #36 (line in Coconut source)
import socket as _socket  #37 (line in Coconut source)
import threading as _threading  #38 (line in Coconut source)
import time as _time  #39 (line in Coconut source)
if TYPE_CHECKING:  #40 (line in Coconut source)
    import typing as T  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    try:  #40 (line in Coconut source)
        T = _coconut.typing  #40 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #40 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #40 (line in Coconut source)

from prelude.Control.Concurrent import forkIO  #42 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #42 (line in Coconut source)
from prelude.Control.Concurrent import myThreadId  #42 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #43 (line in Coconut source)
from prelude.Control.Concurrent.MVar import swapMVar  #43 (line in Coconut source)
from prelude.Control.Concurrent.MVar import withMVar  #43 (line in Coconut source)
from prelude.Control.Exception import bracket  #44 (line in Coconut source)
from prelude.Control.Exception import finally_  #44 (line in Coconut source)
from prelude.Control.Exception import throwTo  #44 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #45 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #45 (line in Coconut source)
from prelude.Control.Monad.STM import check  #45 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #45 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #45 (line in Coconut source)
from prelude.Control.Monad.STM import readTVarIO  #45 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #45 (line in Coconut source)
from prelude.Network.HTTP2.Frame import EncodeInfo  #48 (line in Coconut source)
from prelude.Network.HTTP2.Frame import GoAwayFrame  #48 (line in Coconut source)
from prelude.Network.HTTP2.Frame import InadequateSecurity  #48 (line in Coconut source)
from prelude.Network.HTTP2.Frame import SettingsFrame  #48 (line in Coconut source)
from prelude.Network.HTTP2.Frame import encodeFrame  #48 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import ConnectionIsClosed  #51 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import ConnectionIsReset  #51 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import ConnectionIsTimeout  #51 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import HTTP2Error  #51 (line in Coconut source)
from prelude.Network.Wai import Application  #54 (line in Coconut source)
from prelude.Network.Wai import SockAddr  #54 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.HTTP1 import PREFACE_LINE  #55 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.HTTP1 import StartsHTTP2  #55 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.HTTP1 import serveOne  #55 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.HTTP2 import HTTP2Data  #56 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.HTTP2 import PushPromise  #56 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.HTTP2 import defaultHTTP2Data  #56 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.HTTP2 import defaultPushPromise  #56 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.HTTP2 import getHTTP2Data  #56 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.HTTP2 import modifyHTTP2Data  #56 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.HTTP2 import serveHTTP2  #56 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.HTTP2 import setHTTP2Data  #56 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import HostPreference  #66 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import InvalidRequest  #66 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import Port  #66 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import Settings  #66 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import defaultOnException  #66 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import defaultOnExceptionResponse  #66 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import defaultSettings  #66 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import defaultShouldDisplayException  #66 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import exceptionResponseForDebug  #66 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import getHost  #66 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import getPort  #66 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import setAltSvc  #66 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import setBeforeMainLoop  #66 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import setGracefulShutdownTimeout  #66 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import setHTTP2Disabled  #66 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import setHost  #66 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import setInstallShutdownHandler  #66 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import setLogger  #66 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import setMaximumBodyFlush  #66 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import setNoParsePath  #66 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import setOnClose  #66 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import setOnException  #66 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import setOnExceptionResponse  #66 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import setOnOpen  #66 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import setPort  #66 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import setServerName  #66 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import setServerPushLogger  #66 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import setTimeout  #66 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import tell  #66 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import warpVersion  #66 (line in Coconut source)
from prelude.base.classes import fmap  #98 (line in Coconut source)
from prelude.base.classes import bind  #98 (line in Coconut source)
from prelude.base.do_notation import do  #99 (line in Coconut source)
import prelude.base.http1 as _H  #100 (line in Coconut source)
from prelude.base.io import IO  #101 (line in Coconut source)
from prelude.base.io import unIO  #101 (line in Coconut source)
from prelude.base.masking import _masked  #102 (line in Coconut source)
from prelude.base.masking import _wait_until  #102 (line in Coconut source)
from prelude.base.types import Unit  #103 (line in Coconut source)
from prelude.base.types import maybe  #103 (line in Coconut source)
from prelude.base.types import nothing  #103 (line in Coconut source)


# Connections:


def _serve(  #109 (line in Coconut source)
    connection: _H.Connection,  #110 (line in Coconut source)
    settings: Settings,  #111 (line in Coconut source)
    app: Application,  #112 (line in Coconut source)
    addr: SockAddr,  #113 (line in Coconut source)
    is_secure: bool,  #114 (line in Coconut source)
    isStopping: STM[T.Any]  #115 (line in Coconut source)
    ) -> None:  #116 (line in Coconut source)
    serve2 = _coconut_partial(serveHTTP2, connection, settings, app, addr, is_secure, isStopping)  #117 (line in Coconut source)
    serve1 = _coconut_partial(serveOne, connection, settings, app, addr, is_secure)  #118 (line in Coconut source)
    try:  #119 (line in Coconut source)
        if is_secure:  #120 (line in Coconut source)
            connection.set_timeout(settings.settingsTimeout)  #121 (line in Coconut source)
            connection.handshake()  #122 (line in Coconut source)
        if unIO(settings.settingsOnOpen(addr)):  #123 (line in Coconut source)
            try:  #124 (line in Coconut source)
                if is_secure and connection.sock.selected_alpn_protocol() == "h2":  #125 (line in Coconut source)
                    if not _is_strong(connection):  #126 (line in Coconut source)
                        return  #127 (line in Coconut source)
                    serve2(b"")  #128 (line in Coconut source)
                elif serve1(settings.settingsHTTP2Enabled):  #129 (line in Coconut source)
                    while serve1(False):  #130 (line in Coconut source)
                        pass  #130 (line in Coconut source)
                connection.finish()  #131 (line in Coconut source)
            except StartsHTTP2:  #132 (line in Coconut source)
                serve2(PREFACE_LINE + b"\r\n")  #133 (line in Coconut source)
                connection.finish()  #134 (line in Coconut source)
            finally:  #135 (line in Coconut source)
                unIO(settings.settingsOnClose(addr))  #136 (line in Coconut source)
    except (  #137 (line in Coconut source)
        OSError,  #138 (line in Coconut source)
        _H.HttpError,  #139 (line in Coconut source)
        ConnectionIsClosed,  #140 (line in Coconut source)
        ConnectionIsReset,  #141 (line in Coconut source)
        ConnectionIsTimeout):  #142 (line in Coconut source)
        # (the client went away, or stopped sending or receiving)
        pass  #145 (line in Coconut source)
    except HTTP2Error as err:  #146 (line in Coconut source)
        tell(settings, nothing, err)  #147 (line in Coconut source)
    finally:  #148 (line in Coconut source)
        connection.close()  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_serve)  #109 (line in Coconut source)


def _is_strong(connection: _H.Connection) -> bool:  #152 (line in Coconut source)
    """Whether it's a version of TLS that HTTP/2 allows, or else an end."""  #153 (line in Coconut source)
    if connection.sock.version() in ("TLSv1.2", "TLSv1.3"):  #154 (line in Coconut source)
        return True  #155 (line in Coconut source)
    connection.send(b"".join([  #156 (line in Coconut source)
        encodeFrame(EncodeInfo(0, 0, nothing), payload)  #157 (line in Coconut source)
        for payload in (  #158 (line in Coconut source)
            SettingsFrame([]), GoAwayFrame(0, InadequateSecurity, b"Weak TLS"))]))  #159 (line in Coconut source)
    return False  #162 (line in Coconut source)


# Listening:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_strong)  #152 (line in Coconut source)


class _Live():  #168 (line in Coconut source)
    """How many connections there are."""  #169 (line in Coconut source)
    __slots__ = ("_count", "_lock")  #170 (line in Coconut source)

    def __init__(self) -> None:  #172 (line in Coconut source)
        self._count = 0  # NOQA (how many there are)  #173 (line in Coconut source)
        self._lock = _threading.Lock()  # NOQA (which the count needs)  #174 (line in Coconut source)


    def _add(self, n: int) -> None:  #176 (line in Coconut source)
        with self._lock:  #177 (line in Coconut source)
            self._count += n  # NOQA (how many there are)  #178 (line in Coconut source)


    def running(self, func: _coconut.typing.Callable[[], None]) -> None:  #180 (line in Coconut source)
        _masked(lambda: self._add(1))  #181 (line in Coconut source)
        try:  #182 (line in Coconut source)
            func()  #183 (line in Coconut source)
        finally:  #184 (line in Coconut source)
            _masked(lambda: self._add(-1))  #185 (line in Coconut source)


    def wait(self, seconds: float) -> None:  #187 (line in Coconut source)
        deadline = _time.monotonic() + seconds  #188 (line in Coconut source)
        _masked(lambda: _wait_until(  #189 (line in Coconut source)
            lambda: _time.sleep(0.01),  #190 (line in Coconut source)
            lambda: not self._count or _time.monotonic() > deadline,  #191 (line in Coconut source)
            lambda: RuntimeError("no connections")))  #192 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #189 (line in Coconut source)

@_coconut_tco  #196 (line in Coconut source)
def _address(addr: T.Any) -> SockAddr:  #196 (line in Coconut source)
    if (_coconut.isinstance)(addr, tuple):  #197 (line in Coconut source)
        return _coconut_tail_call_of(SockAddr)(addr[0], addr[1])  #197 (line in Coconut source)
    return _coconut_tail_call_of(SockAddr)(str(addr), 0)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_address)  #196 (line in Coconut source)


def _bind(settings: Settings) -> T.Any:  #201 (line in Coconut source)
    host = {"*": "0.0.0.0", "*4": "0.0.0.0", "!4": "0.0.0.0", "*6": "::", "!6": "::"}.get(  #202 (line in Coconut source)
        settings.settingsHost, settings.settingsHost)  #203 (line in Coconut source)
    found = _socket.getaddrinfo(  #205 (line in Coconut source)
        host, settings.settingsPort, type=_socket.SOCK_STREAM, flags=_socket.AI_PASSIVE)  #206 (line in Coconut source)
    family, kind, protocol, _name, addr = found[0]  #208 (line in Coconut source)
    sock = _socket.socket(family, kind, protocol)  #209 (line in Coconut source)
    try:  #210 (line in Coconut source)
        sock.setsockopt(_socket.SOL_SOCKET, _socket.SO_REUSEADDR, 1)  #211 (line in Coconut source)
        sock.bind(addr)  #212 (line in Coconut source)
        sock.listen(2048)  #213 (line in Coconut source)
    except BaseException:  #214 (line in Coconut source)
        sock.close()  #215 (line in Coconut source)
        raise  #216 (line in Coconut source)
    return sock  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bind)  #201 (line in Coconut source)


if TYPE_CHECKING:  #220 (line in Coconut source)
    _Wrap = _coconut.TypeAliasType("_Wrap", '_coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, bool])]')  # type: _coconut.typing.TypeAlias  #220 (line in Coconut source)
else:  #220 (line in Coconut source)
    _Wrap = _coconut_type_alias('_Wrap', '_coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, bool])]', _coconut.globals())  #220 (line in Coconut source)



def _listen(settings: Settings, sock: T.Any, wrap: _Wrap, app: Application) -> None:  #223 (line in Coconut source)
    """Accept connections until it's told to stop."""  #224 (line in Coconut source)
    stopping = unIO(newTVarIO(False))  #225 (line in Coconut source)
    live = _Live()  #226 (line in Coconut source)
    sock.setblocking(False)  #227 (line in Coconut source)
    unIO(settings.settingsInstallShutdownHandler(atomically(writeTVar(stopping, True))))  #228 (line in Coconut source)
    unIO(settings.settingsBeforeMainLoop)  #229 (line in Coconut source)

    def start(client: T.Any, addr: SockAddr) -> None:  #231 (line in Coconut source)
        def serve() -> None:  #232 (line in Coconut source)
            wrapped, is_secure = wrap(client)  #233 (line in Coconut source)
            _serve(  #234 (line in Coconut source)
                _H.Connection(wrapped),  #235 (line in Coconut source)
                settings,  #236 (line in Coconut source)
                app,  #237 (line in Coconut source)
                addr,  #238 (line in Coconut source)
                is_secure,  #239 (line in Coconut source)
                readTVar(stopping).__bind__(check))  #240 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(serve)  #232 (line in Coconut source)


        client.setsockopt(_socket.IPPROTO_TCP, _socket.TCP_NODELAY, 1) if client.family != getattr(  #243 (line in Coconut source)
            _socket, "AF_UNIX", None  #244 (line in Coconut source)
            ) else None  #245 (line in Coconut source)
        unIO(forkIO(IO(lambda: live.running(serve))))  #246 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(start, None, lambda: {"T": lambda: T, "SockAddr": lambda: SockAddr})  #231 (line in Coconut source)


    while not unIO(readTVarIO(stopping)):  #248 (line in Coconut source)
        (None if (__coconut_none_coalesce_0__ := _H.accept(sock, "Network.Wai.Handler.Warp")) is None else _coconut_star_pipe(__coconut_none_coalesce_0__, lambda client, addr: start(  #249 (line in Coconut source)
            client, _address(addr))))  #250 (line in Coconut source)
    sock.close()  #252 (line in Coconut source)
    live.wait(maybe(float("inf"), float, settings.settingsGracefulShutdownTimeout))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_listen)  #223 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def _run_with(  #256 (line in Coconut source)
    settings: Settings,  #257 (line in Coconut source)
    sock: T.Any,  #258 (line in Coconut source)
    wrap: _Wrap,  #259 (line in Coconut source)
    app: Application  #260 (line in Coconut source)
    ) -> IO[Unit]:  #261 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (() if (__coconut_none_coalesce_1__ := _listen(settings, sock, wrap, app)) is None else __coconut_none_coalesce_1__))  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_with)  #256 (line in Coconut source)


_no_tls: _Wrap = lambda sock: (sock, False)  #265 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #265 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def runSettingsSocket(settings: Settings, sock: T.Any, app: Application) -> IO[Unit]:  #268 (line in Coconut source)
    """
    runSettingsSocket :: Settings -> Socket -> Application -> IO ()
    -- on a socket (Python's) that's listening already
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(_run_with)(settings, sock, _no_tls, app)  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSettingsSocket)  #268 (line in Coconut source)


def _listening(settings: Settings) -> _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], IO[Unit]]], IO[Unit]]:  #276 (line in Coconut source)
    return _coconut_lambda_partial(bracket, IO(lambda: _bind(settings)), lambda sock: IO(lambda: ((__coconut_none_coalesce_2__ if (__coconut_none_coalesce_2__ := sock.close()) else () if __coconut_none_coalesce_2__ is None else __coconut_none_coalesce_2__) if TYPE_CHECKING else () if (__coconut_none_coalesce_2__ := sock.close()) is None else __coconut_none_coalesce_2__)))  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_listening)  #276 (line in Coconut source)


@_coconut_tco  #280 (line in Coconut source)
def runSettings(settings: Settings, app: Application) -> IO[Unit]:  #280 (line in Coconut source)
    """
    runSettings :: Settings -> Application -> IO ()
    """  #283 (line in Coconut source)
    return _coconut_tail_call_of(_listening(settings))(lambda sock: runSettingsSocket(settings, sock, app))  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSettings)  #280 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def run(port: Port, app: Application) -> IO[Unit]:  #287 (line in Coconut source)
    """
    run :: Port -> Application -> IO ()
    -- until the program's interrupted, or this thread's killed
    """  #291 (line in Coconut source)
    return _coconut_tail_call_of(runSettings)(setPort(port, defaultSettings), app)  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #287 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def runEnv(port: Port, app: Application) -> IO[Unit]:  #295 (line in Coconut source)
    """
    runEnv :: Port -> Application -> IO ()
    -- on the port that the PORT environment variable says, if there is one
    """  #299 (line in Coconut source)
    return _coconut_tail_call_of((bind))(IO(lambda: int(_os.environ.get("PORT", port))), _coconut_complex_partial(run, {1: app}, 2, ()))  #300 (line in Coconut source)


# For tests:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runEnv)  #295 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def openFreePort() -> IO[(_coconut.typing.Tuple[Port, T.Any])]:  #306 (line in Coconut source)
    """
    openFreePort :: IO (Port, Socket)
    -- a socket, for this computer only, and the port that it's listening on
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of((bind))(IO(lambda: _bind(defaultSettings._replace(settingsHost="127.0.0.1", settingsPort=0))),  #311 (line in Coconut source)
        (lambda sock: IO.__pure__((sock.getsockname()[1], sock))))  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openFreePort)  #306 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #316 (line in Coconut source)

def withApplicationSettings(  #316 (line in Coconut source)
    settings: Settings,  #317 (line in Coconut source)
    make_app: IO[Application],  #318 (line in Coconut source)
    action: _coconut.typing.Callable[[Port], IO[_coconut_typevar_A_0]]  #319 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_0]:  #320 (line in Coconut source)
    """
    withApplicationSettings :: Settings -> IO Application -> (Port -> IO a) -> IO a
    """  #323 (line in Coconut source)
    return T.cast(IO[_coconut_typevar_A_0], (bind)(make_app, _coconut_complex_partial(_serving, {0: settings, 2: action}, 3, ())))  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withApplicationSettings)  #316 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def _serving(  #327 (line in Coconut source)
    settings: Settings,  #328 (line in Coconut source)
    app: Application,  #329 (line in Coconut source)
    action: _coconut.typing.Callable[[Port], IO[T.Any]]  #330 (line in Coconut source)
    ) -> IO[T.Any]:  #331 (line in Coconut source)
    @_coconut_tco  #332 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #332 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #332 (line in Coconut source)
        if TYPE_CHECKING:  #332 (line in Coconut source)
            _coconut_match_set_name_port = _coconut.unmatched  #332 (line in Coconut source)
            _coconut_match_set_name_sock = _coconut.unmatched  #332 (line in Coconut source)
            port = _coconut.unmatched  #332 (line in Coconut source)
            sock = _coconut.unmatched  #332 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #334 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #332 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #332 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((port, sock))', _coconut_match_args, _coconut_match_kwargs)  #332 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #332 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #332 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((port, sock))', _coconut_match_args, _coconut_match_kwargs)  #332 (line in Coconut source)
        _coconut_match_set_name_port = _coconut_match_temp_0[0]  #332 (line in Coconut source)
        _coconut_match_set_name_sock = _coconut_match_temp_0[1]  #332 (line in Coconut source)
        if _coconut_match_kwargs:  #332 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((port, sock))', _coconut_match_args, _coconut_match_kwargs)  #332 (line in Coconut source)
        port = _coconut_match_set_name_port  #332 (line in Coconut source)
        sock = _coconut_match_set_name_sock  #332 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #332 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((port, sock))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #332 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(  #334 (line in Coconut source)
                    lambda thread: (port, thread), forkIO(runSettingsSocket(settings, sock, app)))  #335 (line in Coconut source)

    if TYPE_CHECKING:  #332 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(killThread(thread)) for [_coconut_wildcard, thread] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #338 (line in Coconut source)
    else:  #332 (line in Coconut source)
        @_coconut_tco  #332 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #332 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #332 (line in Coconut source)
            if TYPE_CHECKING:  #332 (line in Coconut source)
                _coconut_match_set_name_thread = _coconut.unmatched  #332 (line in Coconut source)
                thread = _coconut.unmatched  #332 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #338 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #332 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #332 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, thread))', _coconut_match_args, _coconut_match_kwargs)  #332 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #332 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #332 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, thread))', _coconut_match_args, _coconut_match_kwargs)  #332 (line in Coconut source)
            _coconut_match_set_name_thread = _coconut_match_temp_1[1]  #332 (line in Coconut source)
            if _coconut_match_kwargs:  #332 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, thread))', _coconut_match_args, _coconut_match_kwargs)  #332 (line in Coconut source)
            thread = _coconut_match_set_name_thread  #332 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #332 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, thread))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #332 (line in Coconut source)
            return _coconut_tail_call_of(killThread)(thread)  #338 (line in Coconut source)

    if TYPE_CHECKING:  #332 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(action(port)) for [port, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #339 (line in Coconut source)
    else:  #332 (line in Coconut source)
        @_coconut_tco  #332 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #332 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #332 (line in Coconut source)
            if TYPE_CHECKING:  #332 (line in Coconut source)
                _coconut_match_set_name_port = _coconut.unmatched  #332 (line in Coconut source)
                port = _coconut.unmatched  #332 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #339 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #332 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #332 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((port, _))', _coconut_match_args, _coconut_match_kwargs)  #332 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[0]  #332 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #332 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((port, _))', _coconut_match_args, _coconut_match_kwargs)  #332 (line in Coconut source)
            _coconut_match_set_name_port = _coconut_match_temp_2[0]  #332 (line in Coconut source)
            if _coconut_match_kwargs:  #332 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((port, _))', _coconut_match_args, _coconut_match_kwargs)  #332 (line in Coconut source)
            port = _coconut_match_set_name_port  #332 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #332 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((port, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #332 (line in Coconut source)
            return _coconut_tail_call_of(action)(port)  #339 (line in Coconut source)

    return _coconut_tail_call_of(bracket)(  #332 (line in Coconut source)
        (bind)  #333 (line in Coconut source)
        (  #332 (line in Coconut source)
        openFreePort(), (_coconut_lambda_0)),  #333 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(killThread(thread)) for [_coconut_wildcard, thread] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)),  #338 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(action(port)) for [port, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)))  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_serving)  #327 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #343 (line in Coconut source)

@_coconut_tco  #347 (line in Coconut source)
def withApplication(make_app: IO[Application], action: _coconut.typing.Callable[[Port], IO[_coconut_typevar_A_1]]) -> IO[_coconut_typevar_A_1]:  #343 (line in Coconut source)
    """
    withApplication :: IO Application -> (Port -> IO a) -> IO a
    -- runs the action with a server for the application on a free port
    """  #347 (line in Coconut source)
    return _coconut_tail_call_of(withApplicationSettings)(defaultSettings, make_app, action)  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withApplication)  #343 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #351 (line in Coconut source)

@_coconut_tco  #358 (line in Coconut source)
def testWithApplicationSettings(  #351 (line in Coconut source)
    settings: Settings,  #352 (line in Coconut source)
    make_app: IO[Application],  #353 (line in Coconut source)
    action: _coconut.typing.Callable[[Port], IO[_coconut_typevar_A_2]]  #354 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_2]:  #355 (line in Coconut source)
    """
    testWithApplicationSettings :: Settings -> IO Application -> (Port -> IO a) -> IO a
    """  #358 (line in Coconut source)
    return _coconut_tail_call_of(_test_with)(settings, make_app, action)  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testWithApplicationSettings)  #351 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #363 (line in Coconut source)

@do  #362 (line in Coconut source)
@_coconut_lazy_annotated  #363 (line in Coconut source)
async def _test_with(  #363 (line in Coconut source)
    settings: Settings,  #364 (line in Coconut source)
    make_app: IO[Application],  #365 (line in Coconut source)
    action: _coconut.typing.Callable[[Port], IO[_coconut_typevar_A_3]]  #366 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_3]:  #367 (line in Coconut source)
    caller = await myThreadId  #368 (line in Coconut source)
    # a connection can go on failing once the action is done, when it's nobody's business any more
    wanted = await newMVar(True)  #370 (line in Coconut source)
    return withApplicationSettings(  #371 (line in Coconut source)
        setOnException(  #372 (line in Coconut source)
            lambda _req, exc: withMVar(wanted, lambda still: (  #373 (line in Coconut source)
                throwTo(caller, exc) if still and defaultShouldDisplayException(exc)  #374 (line in Coconut source)
                else IO.__pure__(()))),  #375 (line in Coconut source)
            settings),  #377 (line in Coconut source)
        make_app,  #379 (line in Coconut source)
        lambda port: (finally_)(action(port), swapMVar(wanted, False)))  #380 (line in Coconut source)



_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #384 (line in Coconut source)

@_coconut_tco  #388 (line in Coconut source)
def testWithApplication(make_app: IO[Application], action: _coconut.typing.Callable[[Port], IO[_coconut_typevar_A_4]]) -> IO[_coconut_typevar_A_4]:  #384 (line in Coconut source)
    """
    testWithApplication :: IO Application -> (Port -> IO a) -> IO a
    -- withApplication, for tests: what the application throws, this does too
    """  #388 (line in Coconut source)
    return _coconut_tail_call_of(testWithApplicationSettings)(defaultSettings, make_app, action)  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testWithApplication)  #384 (line in Coconut source)


__all__ = [  #392 (line in Coconut source)
    "Port",  #393 (line in Coconut source)
    "HostPreference",  #394 (line in Coconut source)
    "warpVersion",  #395 (line in Coconut source)
    "InvalidRequest",  #396 (line in Coconut source)
    "defaultShouldDisplayException",  #397 (line in Coconut source)
    "defaultOnException",  #398 (line in Coconut source)
    "defaultOnExceptionResponse",  #399 (line in Coconut source)
    "exceptionResponseForDebug",  #400 (line in Coconut source)
    "Settings",  #401 (line in Coconut source)
    "defaultSettings",  #402 (line in Coconut source)
    "setPort",  #403 (line in Coconut source)
    "setHost",  #404 (line in Coconut source)
    "setOnException",  #405 (line in Coconut source)
    "setOnExceptionResponse",  #406 (line in Coconut source)
    "setOnOpen",  #407 (line in Coconut source)
    "setOnClose",  #408 (line in Coconut source)
    "setTimeout",  #409 (line in Coconut source)
    "setBeforeMainLoop",  #410 (line in Coconut source)
    "setNoParsePath",  #411 (line in Coconut source)
    "setInstallShutdownHandler",  #412 (line in Coconut source)
    "setGracefulShutdownTimeout",  #413 (line in Coconut source)
    "setServerName",  #414 (line in Coconut source)
    "setMaximumBodyFlush",  #415 (line in Coconut source)
    "setLogger",  #416 (line in Coconut source)
    "setAltSvc",  #417 (line in Coconut source)
    "setHTTP2Disabled",  #418 (line in Coconut source)
    "setServerPushLogger",  #419 (line in Coconut source)
    "PushPromise",  #420 (line in Coconut source)
    "defaultPushPromise",  #421 (line in Coconut source)
    "HTTP2Data",  #422 (line in Coconut source)
    "defaultHTTP2Data",  #423 (line in Coconut source)
    "getHTTP2Data",  #424 (line in Coconut source)
    "setHTTP2Data",  #425 (line in Coconut source)
    "modifyHTTP2Data",  #426 (line in Coconut source)
    "getPort",  #427 (line in Coconut source)
    "getHost",  #428 (line in Coconut source)
    "runSettingsSocket",  #429 (line in Coconut source)
    "runSettings",  #430 (line in Coconut source)
    "run",  #431 (line in Coconut source)
    "runEnv",  #432 (line in Coconut source)
    "openFreePort",  #433 (line in Coconut source)
    "withApplicationSettings",  #434 (line in Coconut source)
    "withApplication",  #435 (line in Coconut source)
    "testWithApplicationSettings",  #436 (line in Coconut source)
    "testWithApplication"]  #437 (line in Coconut source)
