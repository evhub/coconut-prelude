#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x80014e26

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Network/Wai/Handler/WebSockets.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wai.Handler.WebSockets (the wai-websockets package): WebSockets in an application
of Network.Wai, next to everything else that it does.

    @do
    async def chat(pending: PendingConnection) -> IO[Unit]:
        connection = await acceptRequest(pending)
        name = await receiveData(str, connection)
        return sendTextData(connection, f"Hello, {name}!")

    run(8080, websocketsOr(defaultConnectionOptions, chat, app))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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




from prelude.base.classes import bind  #15 (line in Coconut source)
from prelude.base.io import IO  #16 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import Unit  #17 (line in Coconut source)
from prelude.base.types import maybe  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
from prelude.Control.Exception import bracket  #18 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #19 (line in Coconut source)
from prelude.Data.List import lookup  #20 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentType  #21 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status500  #22 (line in Coconut source)
from prelude.Network.Wai import Application  #23 (line in Coconut source)
from prelude.Network.Wai import Request  #23 (line in Coconut source)
from prelude.Network.Wai import Response  #23 (line in Coconut source)
from prelude.Network.Wai import responseLBS  #23 (line in Coconut source)
from prelude.Network.Wai import responseRaw  #23 (line in Coconut source)
from prelude.Network.WebSockets.Connection import PendingConnection  #24 (line in Coconut source)
from prelude.Network.WebSockets.Connection.Options import ConnectionOptions  #25 (line in Coconut source)
from prelude.Network.WebSockets.Http import RequestHead  #26 (line in Coconut source)
from prelude.Network.WebSockets.Server import ServerApp  #27 (line in Coconut source)
from prelude.Network.WebSockets.Stream import close  #28 (line in Coconut source)
from prelude.Network.WebSockets.Stream import makeStream  #28 (line in Coconut source)


@_coconut_tco  #31 (line in Coconut source)
def isWebSocketsReq(req: Request) -> bool:  #31 (line in Coconut source)
    """
    isWebSocketsReq :: Request -> Bool
    -- whether a request asks for a WebSocket
    """  #35 (line in Coconut source)
    return _coconut_tail_call_of((maybe))(  #36 (line in Coconut source)
        False, lambda value: mk(value) == mk(b"websocket"),  #37 (line in Coconut source)
        lookup(mk(b"Upgrade"), req.requestHeaders))  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isWebSocketsReq)  #31 (line in Coconut source)


def websocketsOr(  #41 (line in Coconut source)
    options: ConnectionOptions,  #42 (line in Coconut source)
    app: ServerApp,  #43 (line in Coconut source)
    backup: Application  #44 (line in Coconut source)
    ) -> Application:  #45 (line in Coconut source)
    """
    websocketsOr :: ConnectionOptions -> ServerApp -> Application -> Application
    -- the first for requests for a WebSocket, and the second for all others
    """  #49 (line in Coconut source)
    return lambda req, respond: maybe(  #50 (line in Coconut source)
        backup(req, respond), respond, websocketsApp(options, app, req))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(websocketsOr)  #41 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def websocketsApp(  #55 (line in Coconut source)
    options: ConnectionOptions,  #56 (line in Coconut source)
    app: ServerApp,  #57 (line in Coconut source)
    req: Request  #58 (line in Coconut source)
    ) -> Maybe[Response]:  #59 (line in Coconut source)
    """
    websocketsApp :: ConnectionOptions -> ServerApp -> Request -> Maybe Response
    -- Nothing for a request that isn't for a WebSocket
    """  #63 (line in Coconut source)
    if isWebSocketsReq(req):  #73 (line in Coconut source)
        return _coconut_tail_call_of(Just)(responseRaw(  #64 (line in Coconut source)
            lambda receive, send: runWebSockets(  #65 (line in Coconut source)
                options, getRequestHead(req), app, receive, send),  #66 (line in Coconut source)
            responseLBS(  #68 (line in Coconut source)
                status500,  #69 (line in Coconut source)
                [(hContentType, b"text/plain"),],  #70 (line in Coconut source)
                b"The web application attempted to send a WebSockets response, but WebSockets are not supported by your WAI handler.")))  #71 (line in Coconut source)
    return nothing  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(websocketsApp)  #55 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def getRequestHead(req: Request) -> RequestHead:  #76 (line in Coconut source)
    """
    getRequestHead :: Request -> RequestHead
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(RequestHead)(req.rawPathInfo + req.rawQueryString, req.requestHeaders, req.isSecure)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRequestHead)  #76 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #83 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def runWebSockets(  #83 (line in Coconut source)
    options: ConnectionOptions,  #84 (line in Coconut source)
    request: RequestHead,  #85 (line in Coconut source)
    app: _coconut.typing.Callable[[PendingConnection], IO[_coconut_typevar_A_0]],  #86 (line in Coconut source)
    receive: IO[bytes],  #87 (line in Coconut source)
    send: _coconut.typing.Callable[[bytes], IO[Unit]]  #88 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_0]:  #89 (line in Coconut source)
    """
    runWebSockets :: ConnectionOptions -> RequestHead -> (PendingConnection -> IO a) -> IO ByteString -> (ByteString -> IO ()) -> IO a
    -- given how to receive (nothing at the end) and send
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(  #94 (line in Coconut source)
        IO(lambda: makeStream(  #95 (line in Coconut source)
            (bind)(receive, (lambda piece: IO.__pure__(Just(piece) if piece else nothing))),  #96 (line in Coconut source)
            _coconut_partial(maybe, IO.__pure__(()), send))),  #97 (line in Coconut source)
        close,  #99 (line in Coconut source)
        lambda stream: app(  #100 (line in Coconut source)
            PendingConnection(options, request, const(IO.__pure__(())), stream)))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWebSockets)  #83 (line in Coconut source)


__all__ = [  #106 (line in Coconut source)
    "isWebSocketsReq",  #107 (line in Coconut source)
    "websocketsOr",  #108 (line in Coconut source)
    "websocketsApp",  #109 (line in Coconut source)
    "getRequestHead",  #110 (line in Coconut source)
    "runWebSockets"]  #111 (line in Coconut source)
