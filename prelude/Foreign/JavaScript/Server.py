#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5d8b1aad

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Foreign/JavaScript/Server.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Foreign.JavaScript.Server (the threepenny-gui package): a web server for the
page, the files that a program wants on it, and connections to its windows.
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



import os as _os  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
import urllib.parse as _parse  #8 (line in Coconut source)

from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import maybe  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import race_  #13 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitCatch  #13 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVar  #14 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #14 (line in Coconut source)
from prelude.Control.Concurrent.MVar import readMVar  #14 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import newTQueueIO  #15 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import readTQueue  #15 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import writeTQueue  #15 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import newTVarIO  #16 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import readTVar  #16 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import TVar  #16 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import writeTVar  #16 (line in Coconut source)
from prelude.Control.Exception import catch  #17 (line in Coconut source)
from prelude.Control.Exception import finally_  #17 (line in Coconut source)
from prelude.Control.Monad import forever  #18 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #19 (line in Coconut source)
from prelude.Control.Monad.STM import check  #19 (line in Coconut source)
from prelude.Data.Aeson import decode  #20 (line in Coconut source)
from prelude.Data.Aeson import encode  #20 (line in Coconut source)
from prelude.Data.List import lookup  #21 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #22 (line in Coconut source)
from prelude.Foreign.JavaScript.EventLoop import EventLoop  #23 (line in Coconut source)
from prelude.Foreign.JavaScript.Resources import cssDriverCode  #24 (line in Coconut source)
from prelude.Foreign.JavaScript.Resources import defaultHtmlFile  #24 (line in Coconut source)
from prelude.Foreign.JavaScript.Resources import jsDriverCode  #24 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import Comm  #27 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import Config  #27 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import ConfigSSL  #27 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import defaultAddr  #27 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import defaultPort  #27 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import Filepaths  #27 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import MimeType  #27 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import newServer  #27 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import RequestInfo  #27 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import Server  #27 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status200  #39 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status404  #39 (line in Coconut source)
from prelude.Network.Wai import Application  #40 (line in Coconut source)
from prelude.Network.Wai import Request  #40 (line in Coconut source)
from prelude.Network.Wai import responseFile  #40 (line in Coconut source)
from prelude.Network.Wai import responseLBS  #40 (line in Coconut source)
from prelude.Network.Wai.Application.Static import defaultFileServerSettings  #41 (line in Coconut source)
from prelude.Network.Wai.Application.Static import staticApp  #41 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import defaultSettings  #42 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import runSettings  #42 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import setHost  #42 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import setPort  #42 (line in Coconut source)
from prelude.Network.Wai.Handler.WarpTLS import runTLS  #48 (line in Coconut source)
from prelude.Network.Wai.Handler.WarpTLS import tlsSettings  #48 (line in Coconut source)
from prelude.Network.Wai.Handler.WebSockets import websocketsOr  #49 (line in Coconut source)
from prelude.Network.WebSockets import acceptRequest  #50 (line in Coconut source)
from prelude.Network.WebSockets import Connection  #50 (line in Coconut source)
from prelude.Network.WebSockets import defaultConnectionOptions  #50 (line in Coconut source)
from prelude.Network.WebSockets import PendingConnection  #50 (line in Coconut source)
from prelude.Network.WebSockets import receiveData  #50 (line in Coconut source)
from prelude.Network.WebSockets import rejectRequest  #50 (line in Coconut source)
from prelude.Network.WebSockets import sendClose  #50 (line in Coconut source)
from prelude.Network.WebSockets import sendTextData  #50 (line in Coconut source)
from prelude.System.Environment import lookupEnv  #60 (line in Coconut source)
from prelude.Text.Read import readMaybe  #61 (line in Coconut source)
from prelude.Web.Cookie import parseCookies  #62 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def httpComm(config: Config, worker: EventLoop) -> IO[T.Any]:  #65 (line in Coconut source)
    """
    httpComm :: Config -> EventLoop -> IO ()
    -- run a server
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(application(config, worker).__bind__)(lambda app: maybe(  #70 (line in Coconut source)
        _run(config, app), _coconut_complex_partial(_run_ssl, {1: app}, 2, ()), config.jsUseSSL))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(httpComm)  #65 (line in Coconut source)


@do  #75 (line in Coconut source)
@_coconut_lazy_annotated  #76 (line in Coconut source)
async def _run(config: Config, app: Application) -> IO[T.Any]:  #76 (line in Coconut source)
    port = await lookupEnv("PORT")  #77 (line in Coconut source)
    addr = await lookupEnv("ADDR")  #78 (line in Coconut source)
    return runSettings(  #79 (line in Coconut source)
        (setHost)(maybe(defaultAddr, ident, config.jsAddr.__alt__(addr)),  #88 (line in Coconut source)
        (setPort)(  #81 (line in Coconut source)
            maybe(  #82 (line in Coconut source)
                defaultPort,  #83 (line in Coconut source)
                ident,  #84 (line in Coconut source)
                config.jsPort.__alt__(port.__bind__(_coconut_complex_partial(readMaybe, {1: int}, 2, ())))), defaultSettings)),  #85 (line in Coconut source)
        app)  #89 (line in Coconut source)



@_coconut_tco  #93 (line in Coconut source)
def _run_ssl(ssl: ConfigSSL, app: Application) -> IO[T.Any]:  #93 (line in Coconut source)
    return _coconut_tail_call_of(runTLS)(  #93 (line in Coconut source)
        tlsSettings(ssl.jsSSLCert, ssl.jsSSLKey),  #94 (line in Coconut source)
        (setHost)(ssl.jsSSLBind, (setPort)(ssl.jsSSLPort, defaultSettings)),  #95 (line in Coconut source)
        app)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_ssl)  #93 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def application(config: Config, worker: EventLoop) -> IO[Application]:  #100 (line in Coconut source)
    """
    What httpComm serves, as an Application of Network.Wai, to put it into a
    server of your own.
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(newServer(config.jsLog).__fmap__)(lambda server: websocketsOr(  #105 (line in Coconut source)
        defaultConnectionOptions,  #106 (line in Coconut source)
        _coconut_partial(_connected, config, worker, server),  #107 (line in Coconut source)
        _coconut_partial(_resources, server, config)))  #108 (line in Coconut source)


# Connections:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(application)  #100 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def _header(name: bytes, headers: T.Any) -> bytes:  #115 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #115 (line in Coconut source)
        b"", ident, lookup(mk(name), headers))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_header)  #115 (line in Coconut source)


def _is_same_origin(headers: T.Any) -> bool:  #120 (line in Coconut source)
    """Whether what asks for a connection is a page from here (or isn't a page: browsers always say where one is from)."""  #121 (line in Coconut source)
    _coconut_where_origin_0 = _header(b"Origin", headers)  #123 (line in Coconut source)


    return not _coconut_where_origin_0 or _parse.urlsplit(_coconut_where_origin_0).netloc == _header(b"Host", headers)  #122 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_same_origin)  #120 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def _connected(  #126 (line in Coconut source)
    config: Config,  #127 (line in Coconut source)
    worker: EventLoop,  #128 (line in Coconut source)
    server: Server,  #129 (line in Coconut source)
    pending: PendingConnection  #130 (line in Coconut source)
    ) -> IO[T.Any]:  #131 (line in Coconut source)
    headers = pending.pendingRequest.requestHeaders  #132 (line in Coconut source)
    if config.jsCheckOrigin and not _is_same_origin(headers):  #133 (line in Coconut source)
        return _coconut_tail_call_of(rejectRequest)(pending, b"This isn't the website that the page is from.")  #134 (line in Coconut source)
    info: RequestInfo = parseCookies(_header(b"Cookie", headers))  #135 (line in Coconut source)
    return _coconut_tail_call_of(_with_comm)(pending, lambda comm: worker(server, info, comm))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_connected)  #126 (line in Coconut source)


@do  #139 (line in Coconut source)
@_coconut_lazy_annotated  #140 (line in Coconut source)
async def _with_comm(pending: PendingConnection, use: _coconut.typing.Callable[[Comm], IO[T.Any]]) -> IO[T.Any]:  #140 (line in Coconut source)
    connection = await acceptRequest(pending)  #141 (line in Coconut source)
    incoming = await newTQueueIO  #142 (line in Coconut source)
    outgoing = await newTQueueIO  #143 (line in Coconut source)
    is_open: TVar[bool] = await newTVarIO(True)  #144 (line in Coconut source)
    close = atomically(writeTVar(is_open, False))  #145 (line in Coconut source)
    sending = forever(  #146 (line in Coconut source)
        atomically(readTQueue(outgoing)).__bind__(_coconut_base_compose(encode, (_coconut_partial(sendTextData, connection), 0, False))))  #147 (line in Coconut source)
    receiving = _receive_all(  #149 (line in Coconut source)
        connection, lambda value: atomically(writeTQueue(incoming, value)))  #150 (line in Coconut source)
    closed = atomically(readTVar(is_open).__bind__(lambda still_open: check(not still_open)))  #152 (line in Coconut source)
    # (however this ends, what matters is that it has)
    talking = (finally_)(_ignoring_errors((race_)((race_)(sending, receiving), closed)), close)  #154 (line in Coconut source)
    return withAsync(talking, lambda thread:  #155 (line in Coconut source)
        ((finally_)(  #159 (line in Coconut source)
        (finally_)(  #158 (line in Coconut source)
        (finally_)(  #157 (line in Coconut source)
        use(Comm(incoming, outgoing, is_open, close)),  #156 (line in Coconut source)
        close),  #157 (line in Coconut source)
        waitCatch(thread)),  #158 (line in Coconut source)
        _ignoring_errors(sendClose(connection, b"close")))))  #159 (line in Coconut source)



@_coconut_tco  #163 (line in Coconut source)
def _ignoring_errors(action: IO[T.Any]) -> IO[T.Any]:  #163 (line in Coconut source)
    @_coconut_tco  #164 (line in Coconut source)
    def ignore(_: Exception) -> IO[T.Any]:  #164 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(())  #164 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ignore, None, lambda: {"Exception": lambda: Exception, "IO": lambda: IO, "T": lambda: T})  #164 (line in Coconut source)


    return _coconut_tail_call_of((catch))(action, ignore)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ignoring_errors)  #163 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def _receive_all(connection: Connection, use: _coconut.typing.Callable[[T.Any], IO[T.Any]]) -> IO[T.Any]:  #168 (line in Coconut source)
    """Receive messages until one says to stop."""  #169 (line in Coconut source)
    return _coconut_tail_call_of(receiveData(str, connection).__bind__)(  #170 (line in Coconut source)
        lambda text: IO.__pure__(()) if text == "quit" else _received(connection, use, text).__bind__(  #171 (line in Coconut source)
            lambda _: _receive_all(connection, use)))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_receive_all)  #168 (line in Coconut source)


if TYPE_CHECKING:  #177 (line in Coconut source)
    @_coconut_tco  #177 (line in Coconut source)
    def _received(connection: Connection, use: _coconut.typing.Callable[[T.Any], IO[T.Any]], text: str) -> IO[T.Any]:  #177 (line in Coconut source)

        if text == "ping":  #179 (line in Coconut source)
            return sendTextData(connection, "pong")  #179 (line in Coconut source)
        return maybe(IO.__pure__(()), use, decode(T.Any, text))  #180 (line in Coconut source)


# Files:


else:  #177 (line in Coconut source)
    @_coconut_tco  #177 (line in Coconut source)
    @_coconut_match_params('0 connection, use, text', {"connection": 'Connection', "use": '_coconut.typing.Callable[[T.Any], IO[T.Any]]', "text": 'str', "return": 'IO[T.Any]'})  #177 (line in Coconut source)
    def _received(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #177 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #177 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #177 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #177 (line in Coconut source)
        if not _coconut_match_check_0:  #179 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("connection" not in _coconut_match_kwargs):  #179 (line in Coconut source)
                if _coconut_match_args[2] == "ping":  #179 (line in Coconut source)
                    _coconut_match_set_name_connection = _coconut_match_args[0]  #179 (line in Coconut source)
                    if not _coconut_match_kwargs:  #179 (line in Coconut source)
                        _coconut_match_check_0 = True  #179 (line in Coconut source)
            if _coconut_match_check_0:  #179 (line in Coconut source)
                connection = _coconut_match_set_name_connection  #179 (line in Coconut source)

                return _coconut_tail_call_of(sendTextData)(connection, "pong")  #179 (line in Coconut source)

        if not _coconut_match_check_0:  #180 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("use" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("text" in _coconut_match_kwargs)):  #180 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("use")  #180 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("text")  #180 (line in Coconut source)
                _coconut_match_set_name_use = _coconut_match_temp_0  #180 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_1  #180 (line in Coconut source)
                if not _coconut_match_kwargs:  #180 (line in Coconut source)
                    _coconut_match_check_0 = True  #180 (line in Coconut source)
            if _coconut_match_check_0:  #180 (line in Coconut source)
                use = _coconut_match_set_name_use  #180 (line in Coconut source)
                text = _coconut_match_set_name_text  #180 (line in Coconut source)

                return _coconut_tail_call_of(maybe)(IO.__pure__(()), use, decode(T.Any, text))  #180 (line in Coconut source)






        if _coconut_match_check_0 is False:  #177 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _received', _coconut_match_args, _coconut_match_kwargs)  #177 (line in Coconut source)




@_coconut_tco  #186 (line in Coconut source)
def _resources(  #186 (line in Coconut source)
    server: Server,  #187 (line in Coconut source)
    config: Config,  #188 (line in Coconut source)
    req: Request,  #189 (line in Coconut source)
    respond: T.Any  #190 (line in Coconut source)
    ) -> IO[T.Any]:  #191 (line in Coconut source)
    return _coconut_tail_call_of(_resource(server, config, list(req.pathInfo)))(req, respond)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resources)  #186 (line in Coconut source)


if TYPE_CHECKING:  #194 (line in Coconut source)
    @_coconut_tco  #194 (line in Coconut source)
    def _resource(server: Server, config: Config, path: _coconut.typing.Sequence[str]) -> Application:  #194 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((path,)))  #196 (line in Coconut source)
        if (_coconut.isinstance(path, _coconut.abc.Sequence) and not _coconut.isinstance(path, (_coconut.str, _coconut.bytes)) and _coconut.len(path) == 0 or _coconut.isinstance(path, _coconut.abc.Sequence) and not _coconut.isinstance(path, (_coconut.str, _coconut.bytes)) and _coconut.len(path) == 1) and _coconut.bool():  #196 (line in Coconut source)
            return _page(config.jsCustomHTML, config.jsStatic)  #196 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((path,)))  #197 (line in Coconut source)
        if _coconut.isinstance(path, _coconut.abc.Sequence) and not _coconut.isinstance(path, (_coconut.str, _coconut.bytes)) and _coconut.len(path) == 1 and _coconut.bool():  #197 (line in Coconut source)
            _coconut_case_item_0 = path[0]  # pyright: ignore[reportGeneralTypeIssues]  #197 (line in Coconut source)
            assert _coconut_case_item_0 == "haskell.js"  #197 (line in Coconut source)
            return _text(jsDriverCode, "application/javascript")  #197 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((path,)))  #198 (line in Coconut source)
        if _coconut.isinstance(path, _coconut.abc.Sequence) and not _coconut.isinstance(path, (_coconut.str, _coconut.bytes)) and _coconut.len(path) == 1 and _coconut.bool():  #198 (line in Coconut source)
            _coconut_case_item_1 = path[0]  # pyright: ignore[reportGeneralTypeIssues]  #198 (line in Coconut source)
            assert _coconut_case_item_1 == "haskell.css"  #198 (line in Coconut source)
            return _text(cssDriverCode, "text/css")  #198 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((path,)))  #199 (line in Coconut source)
        _coconut_case_item_2 = path  #199 (line in Coconut source)
        if _coconut.bool():  #199 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #199 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) >= 1  #199 (line in Coconut source)
            _coconut_case_item_3 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #199 (line in Coconut source)
            assert _coconut_case_item_3 == "static"  #199 (line in Coconut source)
            _coconut_case_rest_0 = _coconut.list(_coconut_case_item_2)[1:]  #199 (line in Coconut source)
            if (isinstance)(config.jsStatic, Just):  #199 (line in Coconut source)
                return _folder(  #199 (line in Coconut source)
                    config.jsStatic.x, _coconut_case_rest_0)  #200 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((path,)))  #202 (line in Coconut source)
        if _coconut.isinstance(path, _coconut.abc.Sequence) and not _coconut.isinstance(path, (_coconut.str, _coconut.bytes)) and _coconut.len(path) == 2 and _coconut.bool():  #202 (line in Coconut source)
            _coconut_case_item_4 = path[0]  # pyright: ignore[reportGeneralTypeIssues]  #202 (line in Coconut source)
            assert _coconut_case_item_4 == "file"  #202 (line in Coconut source)
            _coconut_case_name_0 = path[1]  # pyright: ignore[reportGeneralTypeIssues]  #202 (line in Coconut source)
            return _served(  #202 (line in Coconut source)
                server.sFiles, _coconut_case_name_0, (lambda found: _file(found[0], [("Content-Type", found[1]),])))  #203 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((path,)))  #205 (line in Coconut source)
        if _coconut.isinstance(path, _coconut.abc.Sequence) and not _coconut.isinstance(path, (_coconut.str, _coconut.bytes)) and _coconut.len(path) >= 2 and _coconut.bool():  #205 (line in Coconut source)
            _coconut_case_item_5 = path[0]  # pyright: ignore[reportGeneralTypeIssues]  #205 (line in Coconut source)
            assert _coconut_case_item_5 == "dir"  #205 (line in Coconut source)
            _coconut_case_name_1 = path[1]  # pyright: ignore[reportGeneralTypeIssues]  #205 (line in Coconut source)
            _coconut_case_rest_1 = _coconut.list(path)[2:]  #205 (line in Coconut source)
            return _served(  #205 (line in Coconut source)
                server.sDirs, _coconut_case_name_1, (lambda found: _folder(found[0], _coconut_case_rest_1)))  #206 (line in Coconut source)
        return _not_found  #208 (line in Coconut source)


else:  #194 (line in Coconut source)
    @_coconut_tco  #194 (line in Coconut source)
    @_coconut_match_params('3 server, config, path', {"server": 'Server', "config": 'Config', "path": '_coconut.typing.Sequence[str]', "return": 'Application'})  #194 (line in Coconut source)
    def _resource(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #194 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #194 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #194 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #194 (line in Coconut source)
        if not _coconut_match_check_1:  #196 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("config" not in _coconut_match_kwargs):  #196 (line in Coconut source)
                _coconut_match_set_name_config = _coconut_match_args[1]  #196 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2]  #196 (line in Coconut source)
                if not _coconut_match_kwargs:  #196 (line in Coconut source)
                    _coconut_match_check_1 = True  #196 (line in Coconut source)
            _coconut_match_temp_3 = False  #196 (line in Coconut source)
            _coconut_match_temp_4 = False  #196 (line in Coconut source)
            if _coconut_match_check_1:  #196 (line in Coconut source)
                _coconut_match_check_1 = False  #196 (line in Coconut source)
                if not _coconut_match_check_1:  #196 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 0):  #196 (line in Coconut source)
                        _coconut_match_check_1 = True  #196 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #196 (line in Coconut source)
                        _coconut_match_temp_3 = True  #196 (line in Coconut source)

                if not _coconut_match_check_1:  #196 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_2  #196 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 1) and (_coconut_match_temp_5[0] == ""):  #196 (line in Coconut source)
                        _coconut_match_check_1 = True  #196 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #196 (line in Coconut source)
                        _coconut_match_temp_4 = True  #196 (line in Coconut source)

            if _coconut_match_check_1:  #196 (line in Coconut source)
                config = _coconut_match_set_name_config  #196 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (_coconut_match_temp_3 or _coconut_match_temp_4):  #196 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, config, [] | [""])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #196 (line in Coconut source)

                return _coconut_tail_call_of(_page)(config.jsCustomHTML, config.jsStatic)  #196 (line in Coconut source)

        if not _coconut_match_check_1:  #197 (line in Coconut source)
            if not TYPE_CHECKING:  #197 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[2]) if (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list) or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[2], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 3 else -1  #197 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #197 (line in Coconut source)
                if _coconut_match_args_len == 3:  #197 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[2]  #197 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 1) and (_coconut_match_temp_6[0] == "haskell.js"):  #197 (line in Coconut source)
                        if not _coconut_match_kwargs:  #197 (line in Coconut source)
                            _coconut_match_check_1 = True  #197 (line in Coconut source)
                if _coconut_match_check_1:  #197 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #197 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, _, ["haskell.js"])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #197 (line in Coconut source)

                    return _coconut_tail_call_of(_text)(jsDriverCode, "application/javascript")  #197 (line in Coconut source)

        if not _coconut_match_check_1:  #198 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #198 (line in Coconut source)
                if _coconut_match_args_len == 3:  #198 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[2]  #198 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 1) and (_coconut_match_temp_7[0] == "haskell.css"):  #198 (line in Coconut source)
                        if not _coconut_match_kwargs:  #198 (line in Coconut source)
                            _coconut_match_check_1 = True  #198 (line in Coconut source)
                if _coconut_match_check_1:  #198 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #198 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, _, ["haskell.css"])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #198 (line in Coconut source)

                    return _coconut_tail_call_of(_text)(cssDriverCode, "text/css")  #198 (line in Coconut source)

        if not _coconut_match_check_1:  #199 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #199 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("config" not in _coconut_match_kwargs):  #199 (line in Coconut source)
                    _coconut_match_set_name_config = _coconut_match_args[1]  #199 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2]  #199 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) >= 1) and (_coconut_match_temp_8[0] == "static"):  #199 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut.list(_coconut_match_temp_8)[1:]  #199 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_9  #199 (line in Coconut source)
                        if not _coconut_match_kwargs:  #199 (line in Coconut source)
                            _coconut_match_check_1 = True  #199 (line in Coconut source)
                if _coconut_match_check_1:  #199 (line in Coconut source)
                    config = _coconut_match_set_name_config  #199 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #199 (line in Coconut source)
                    if (isinstance)(config.jsStatic, Just):  #199 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #199 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, config, ["static"] + rest if config.jsStatic `isinstance` Just)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #199 (line in Coconut source)

                        return _coconut_tail_call_of(_folder)(  #199 (line in Coconut source)
                            config.jsStatic.x, rest)  #200 (line in Coconut source)
                    else:  #199 (line in Coconut source)
                        _coconut_match_check_1 = False  #199 (line in Coconut source)
                        if not TYPE_CHECKING:  #199 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[2]) if (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list) or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[2], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 3 else -1  #199 (line in Coconut source)

        if not _coconut_match_check_1:  #202 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #202 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("server" not in _coconut_match_kwargs):  #202 (line in Coconut source)
                    _coconut_match_set_name_server = _coconut_match_args[0]  #202 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2]  #202 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 2) and (_coconut_match_temp_10[0] == "file"):  #202 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_10[1]  #202 (line in Coconut source)
                        if not _coconut_match_kwargs:  #202 (line in Coconut source)
                            _coconut_match_check_1 = True  #202 (line in Coconut source)
                if _coconut_match_check_1:  #202 (line in Coconut source)
                    server = _coconut_match_set_name_server  #202 (line in Coconut source)
                    name = _coconut_match_set_name_name  #202 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #202 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(server, _, ["file", name])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #202 (line in Coconut source)

                    return _coconut_tail_call_of(_served)(  #202 (line in Coconut source)
                        server.sFiles, name, (lambda found: _file(found[0], [("Content-Type", found[1]),])))  #203 (line in Coconut source)

        if not _coconut_match_check_1:  #205 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 2:  #205 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("server" not in _coconut_match_kwargs):  #205 (line in Coconut source)
                    _coconut_match_set_name_server = _coconut_match_args[0]  #205 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[2]  #205 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) >= 2) and (_coconut_match_temp_11[0] == "dir"):  #205 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_11[1]  #205 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut.list(_coconut_match_temp_11)[2:]  #205 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_12  #205 (line in Coconut source)
                        if not _coconut_match_kwargs:  #205 (line in Coconut source)
                            _coconut_match_check_1 = True  #205 (line in Coconut source)
                if _coconut_match_check_1:  #205 (line in Coconut source)
                    server = _coconut_match_set_name_server  #205 (line in Coconut source)
                    name = _coconut_match_set_name_name  #205 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #205 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #205 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(server, _, ["dir", name] + rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #205 (line in Coconut source)

                    return _coconut_tail_call_of(_served)(  #205 (line in Coconut source)
                        server.sDirs, name, (lambda found: _folder(found[0], rest)))  #206 (line in Coconut source)

        if not _coconut_match_check_1:  #208 (line in Coconut source)
            if _coconut_match_args_len == 3:  #208 (line in Coconut source)
                if not _coconut_match_kwargs:  #208 (line in Coconut source)
                    _coconut_match_check_1 = True  #208 (line in Coconut source)
            if _coconut_match_check_1:  #208 (line in Coconut source)

                return _not_found  #208 (line in Coconut source)



        if _coconut_match_check_1 is False:  #194 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _resource', _coconut_match_args, _coconut_match_kwargs)  #194 (line in Coconut source)




_no_cache = ("Cache-Control", "no-cache")  #211 (line in Coconut source)


def _text(text: str, mime: str) -> Application:  #214 (line in Coconut source)
    return lambda _req, respond: respond(responseLBS(  #215 (line in Coconut source)
        status200,  #216 (line in Coconut source)
        [("Content-Type", mime + "; charset=utf-8"), _no_cache],  #217 (line in Coconut source)
        text.encode("utf-8")))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text)  #214 (line in Coconut source)


def _file(path: str, headers: _coconut.typing.Iterable[T.Any]) -> Application:  #222 (line in Coconut source)
    return lambda _req, respond: respond(responseFile(status200, [*headers, _no_cache], path))  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file)  #222 (line in Coconut source)


def _folder(folder: str, path: _coconut.typing.Sequence[str]) -> Application:  #226 (line in Coconut source)
    return lambda req, respond: staticApp(defaultFileServerSettings(folder))(  #227 (line in Coconut source)
        req._replace(pathInfo=path), respond)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_folder)  #226 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def _not_found(_req: Request, respond: T.Any) -> IO[T.Any]:  #232 (line in Coconut source)
    return _coconut_tail_call_of(respond)(responseLBS(status404, [("Content-Type", "text/plain"),], b"File not found"))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_found)  #232 (line in Coconut source)


if TYPE_CHECKING:  #236 (line in Coconut source)
    @_coconut_tco  #236 (line in Coconut source)
    def _page(custom: Maybe[str], static: Maybe[str]) -> Application:  #236 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #238 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #241 (line in Coconut source)
        if _coconut.isinstance(custom, Just) and _coconut.isinstance(static, Just):  #238 (line in Coconut source)
            file = _coconut.data_fields_tuple(_coconut.fields_of(Just)(custom))[0]  #238 (line in Coconut source)
            folder = _coconut.data_fields_tuple(_coconut.fields_of(Just)(static))[0]  #238 (line in Coconut source)
            return _file(  #238 (line in Coconut source)
                _os.path.join(folder, file), [("Content-Type", "text/html; charset=utf-8"),])  #239 (line in Coconut source)
        if _coconut.isinstance(custom, Just):  #241 (line in Coconut source)
            raise ValueError(  #242 (line in Coconut source)
                "Foreign.JavaScript: Cannot use jsCustomHTML file without jsStatic")  #243 (line in Coconut source)
        return _text(defaultHtmlFile, "text/html")  #245 (line in Coconut source)


else:  #236 (line in Coconut source)
    @_coconut_tco  #236 (line in Coconut source)
    @_coconut_match_params('2 custom, static', {"custom": 'Maybe[str]', "static": 'Maybe[str]', "return": 'Application'})  #236 (line in Coconut source)
    def _page(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #236 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #236 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #236 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #236 (line in Coconut source)
        if not TYPE_CHECKING:  #236 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_sentinel  #236 (line in Coconut source)
        if not _coconut_match_check_2:  #238 (line in Coconut source)
            if not TYPE_CHECKING:  #238 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_match_args_len == 2 else False  #238 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #238 (line in Coconut source)
                if _coconut_match_args_len == 2:  #238 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #238 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1]  #238 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_14, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)))) and (_coconut.isinstance(_coconut_match_temp_15, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #238 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_14, Just, 'Just', 1)  # type: _coconut_matched_fields  #238 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Just, 'Just', 1)  # type: _coconut_matched_fields  #238 (line in Coconut source)
                        if (_coconut_match_temp_13 is not None) and (_coconut_match_temp_16 is not None):  #238 (line in Coconut source)
                            _coconut_match_set_name_file = _coconut_match_temp_13[0]  #238 (line in Coconut source)
                            _coconut_match_set_name_folder = _coconut_match_temp_16[0]  #238 (line in Coconut source)
                            if not _coconut_match_kwargs:  #238 (line in Coconut source)
                                _coconut_match_check_2 = True  #238 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #238 (line in Coconut source)
                            _coconut_match_check_2 = None  #238 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_14, Just, 'Just', 1, ())  #238 (line in Coconut source)
                if _coconut_match_check_2:  #238 (line in Coconut source)
                    file = _coconut_match_set_name_file  #238 (line in Coconut source)
                    folder = _coconut_match_set_name_folder  #238 (line in Coconut source)

                    return _coconut_tail_call_of(_file)(  #238 (line in Coconut source)
                        _os.path.join(folder, file), [("Content-Type", "text/html; charset=utf-8"),])  #239 (line in Coconut source)

        if not _coconut_match_check_2:  #241 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #241 (line in Coconut source)
                if _coconut_match_args_len == 2:  #241 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #241 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_17, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #241 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_13 is not _coconut_match_temp_17 else _coconut_match_temp_17  # type: _coconut_matched_fields  #241 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #241 (line in Coconut source)
                            if not _coconut_match_kwargs:  #241 (line in Coconut source)
                                _coconut_match_check_2 = True  #241 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #241 (line in Coconut source)
                            _coconut_match_check_2 = None  #241 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_17, Just, 'Just', 1, ())  #241 (line in Coconut source)
                if _coconut_match_check_2:  #241 (line in Coconut source)

                    raise ValueError(  #242 (line in Coconut source)
                        "Foreign.JavaScript: Cannot use jsCustomHTML file without jsStatic")  #243 (line in Coconut source)

        if not _coconut_match_check_2:  #245 (line in Coconut source)
            if _coconut_match_args_len == 2:  #245 (line in Coconut source)
                if not _coconut_match_kwargs:  #245 (line in Coconut source)
                    _coconut_match_check_2 = True  #245 (line in Coconut source)
            if _coconut_match_check_2:  #245 (line in Coconut source)

                return _coconut_tail_call_of(_text)(defaultHtmlFile, "text/html")  #245 (line in Coconut source)



        if not _coconut_match_check_2:  #236 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _page', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #236 (line in Coconut source)




def _served(  #248 (line in Coconut source)
    files: MVar[Filepaths],  #249 (line in Coconut source)
    name: str,  #250 (line in Coconut source)
    use: _coconut.typing.Callable[[T.Any], Application]  #251 (line in Coconut source)
    ) -> Application:  #252 (line in Coconut source)
    return lambda req, respond: readMVar(files).__bind__(lambda known: (  #253 (line in Coconut source)
        use(known[1][name])(req, respond)  #254 (line in Coconut source)
        if name in known[1]  #255 (line in Coconut source)
        else _not_found(req, respond)))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_served)  #248 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def _associate(files: MVar[Filepaths], path: str, mime: MimeType) -> IO[str]:  #260 (line in Coconut source)
    """Serve a file or folder, and return the name that it has now."""  #261 (line in Coconut source)
    return _coconut_tail_call_of(modifyMVar)(files, lambda known: IO.__pure__(_associated(known, path, mime)))  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_associate)  #260 (line in Coconut source)


def _associated(known: Filepaths, path: str, mime: MimeType) -> (_coconut.typing.Tuple[Filepaths, str]):  #265 (line in Coconut source)
    n = known[0] + 1  #266 (line in Coconut source)
    name = f"{n}{_os.path.basename(path)}"  #267 (line in Coconut source)
    return (n, frozendict({**known[1], name: (path, mime)})), name  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_associated)  #265 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def loadFile(server: Server, mime: MimeType, path: str) -> IO[str]:  #271 (line in Coconut source)
    """
    loadFile :: Server -> MimeType -> FilePath -> IO String
    -- serve a file, and return the URI that it's at
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(_associate(server.sFiles, path, mime).__fmap__)(lambda name: "/file/" + _parse.quote(name))  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadFile)  #271 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def loadDirectory(server: Server, path: str) -> IO[str]:  #279 (line in Coconut source)
    """
    loadDirectory :: Server -> FilePath -> IO String
    -- serve a folder, and return the URI that it's at
    """  #283 (line in Coconut source)
    return _coconut_tail_call_of(_associate(server.sDirs, path, "").__fmap__)(lambda name: "/dir/" + _parse.quote(name))  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadDirectory)  #279 (line in Coconut source)


__all__ = [  #287 (line in Coconut source)
    "httpComm",  #288 (line in Coconut source)
    "application",  #289 (line in Coconut source)
    "loadFile",  #290 (line in Coconut source)
    "loadDirectory"]  #291 (line in Coconut source)
