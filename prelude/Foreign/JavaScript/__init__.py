#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb9980ffe

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../prelude-source/Foreign/JavaScript/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Foreign.JavaScript (the threepenny-gui package): running JavaScript in the
browser that's looking at a page from here, and running functions from here
when something happens there.

    @do
    async def hello(window: Window) -> IO[Unit]:
        await runFunction(window, ffi("document.title = %1", "Hello"))
        agent = await callFunction(window, str, ffi("navigator.userAgent"))
        handler = await exportHandler(window, putStrLn, str)
        return runFunction(window, ffi(
            "$(document).on('keydown', function (e) { %1(e.key); })", handler
        ))

    serve(defaultConfig, hello)     # at http://127.0.0.1:8023

In Haskell, types say what a result is, and what a handler's arguments are.
Here they're arguments themselves, of callFunction and exportHandler.

Graphics.UI.Threepenny makes user interfaces with this.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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



if TYPE_CHECKING:  #23 (line in Coconut source)
    import typing as T  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    try:  #23 (line in Coconut source)
        T = _coconut.typing  #23 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #23 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #23 (line in Coconut source)

from prelude.base.do_notation import do  #25 (line in Coconut source)
from prelude.base.io import IO  #26 (line in Coconut source)
from prelude.base.types import Unit  #27 (line in Coconut source)
from prelude.Foreign.JavaScript.CallBuffer import bufferRunEval  #28 (line in Coconut source)
from prelude.Foreign.JavaScript.CallBuffer import flushCallBuffer  #28 (line in Coconut source)
from prelude.Foreign.JavaScript.CallBuffer import getCallBufferMode  #28 (line in Coconut source)
from prelude.Foreign.JavaScript.CallBuffer import setCallBufferMode  #28 (line in Coconut source)
from prelude.Foreign.JavaScript.EventLoop import eventLoop  #31 (line in Coconut source)
from prelude.Foreign.JavaScript.Marshal import convertArguments  #32 (line in Coconut source)
from prelude.Foreign.JavaScript.Marshal import ffi  #32 (line in Coconut source)
from prelude.Foreign.JavaScript.Marshal import handle  #32 (line in Coconut source)
from prelude.Foreign.JavaScript.Marshal import JSFunction  #32 (line in Coconut source)
from prelude.Foreign.JavaScript.Marshal import marshal  #32 (line in Coconut source)
from prelude.Foreign.JavaScript.Marshal import newHandler  #32 (line in Coconut source)
from prelude.Foreign.JavaScript.Marshal import newJSObjectFromCoupon  #32 (line in Coconut source)
from prelude.Foreign.JavaScript.Marshal import render  #32 (line in Coconut source)
from prelude.Foreign.JavaScript.Marshal import toCode  #32 (line in Coconut source)
from prelude.Foreign.JavaScript.Marshal import wrapCode  #32 (line in Coconut source)
from prelude.Foreign.JavaScript.Server import application as _application  #44 (line in Coconut source)
from prelude.Foreign.JavaScript.Server import httpComm  #44 (line in Coconut source)
from prelude.Foreign.JavaScript.Server import loadDirectory  #44 (line in Coconut source)
from prelude.Foreign.JavaScript.Server import loadFile  #44 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import BufferRun  #47 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import CallBufferMode  #47 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import Config  #47 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import ConfigSSL  #47 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import defaultConfig  #47 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import FlushOften  #47 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import FlushPeriodically  #47 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import JavaScriptException  #47 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import JSObject  #47 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import MimeType  #47 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import NoBuffering  #47 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import Server  #47 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import URI  #47 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import Window  #47 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import WindowClosed  #47 (line in Coconut source)
from prelude.Foreign.RemotePtr import addReachable  #64 (line in Coconut source)
from prelude.Foreign.RemotePtr import newCoupon  #64 (line in Coconut source)
from prelude.Foreign.RemotePtr import RemotePtr  #64 (line in Coconut source)
from prelude.Network.Wai import Application  #65 (line in Coconut source)
from prelude.typevars import TypeForm  #66 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def serve(config: Config, initialize: _coconut.typing.Callable[[Window], IO[T.Any]]) -> IO[T.Any]:  #69 (line in Coconut source)
    """
    serve :: Config -> (Window -> IO ()) -> IO ()
    -- run a server, which does initialize for each window that opens its page
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(httpComm)(config, eventLoop(_coconut_partial(_initialize, config, initialize)))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(serve)  #69 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def application(config: Config, initialize: _coconut.typing.Callable[[Window], IO[T.Any]]) -> IO[Application]:  #77 (line in Coconut source)
    """
    What serve serves, as an Application of Network.Wai, to put it into a
    server of your own.
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(_application)(config, eventLoop(_coconut_partial(_initialize, config, initialize)))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(application)  #77 (line in Coconut source)


@do  #85 (line in Coconut source)
@_coconut_lazy_annotated  #86 (line in Coconut source)
async def _initialize(  #86 (line in Coconut source)
    config: Config,  #87 (line in Coconut source)
    initialize: _coconut.typing.Callable[[Window], IO[T.Any]],  #88 (line in Coconut source)
    window: Window  #89 (line in Coconut source)
    ) -> IO[Unit]:  #90 (line in Coconut source)
    await setCallBufferMode(window, config.jsCallBufferMode)  #91 (line in Coconut source)
    await runFunction(  #92 (line in Coconut source)
        window,  #93 (line in Coconut source)
        ffi("connection.setReloadOnDisconnect(%1)", config.jsWindowReloadOnDisconnect))  #94 (line in Coconut source)
    await flushCallBuffer(window)  #96 (line in Coconut source)
    await initialize(window)  #97 (line in Coconut source)
    return flushCallBuffer(window)  #98 (line in Coconut source)



def getServer(window: Window) -> Server:  #101 (line in Coconut source)
    """
    getServer :: Window -> Server
    """  #104 (line in Coconut source)
    return window.getServer  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getServer)  #101 (line in Coconut source)


def getCookies(window: Window) -> _coconut.typing.Sequence[T.Any]:  #108 (line in Coconut source)
    """
    getCookies :: Window -> [Cookie]
    -- the names and values that the page was asked for with
    """  #112 (line in Coconut source)
    return window.getCookies  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getCookies)  #108 (line in Coconut source)


def root(window: Window) -> RemotePtr[Unit]:  #116 (line in Coconut source)
    """
    root :: Window -> RemotePtr ()
    -- what's reachable from this lasts as long as the window
    """  #120 (line in Coconut source)
    return window.root  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(root)  #116 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def runFunction(window: Window, func: JSFunction) -> IO[Unit]:  #124 (line in Coconut source)
    """
    runFunction :: Window -> JSFunction () -> IO ()
    -- without waiting for it. An exception closes the window's connection
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(IO(lambda: toCode(func)).__bind__)(_coconut_partial(bufferRunEval, window))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runFunction)  #124 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #133 (line in Coconut source)

@do  #132 (line in Coconut source)
@_coconut_lazy_annotated  #133 (line in Coconut source)
async def callFunction(window: Window, tp: TypeForm[_coconut_typevar_A_0], func: JSFunction) -> IO[_coconut_typevar_A_0]:  #133 (line in Coconut source)
    """
    callFunction :: Window -> JSFunction a -> IO a
    -- wait for the result, which is of type tp. It throws a
    --  JavaScriptException if there's one there
    """  #138 (line in Coconut source)
    await flushCallBuffer(window)  #139 (line in Coconut source)
    code = await IO(lambda: toCode(func))  #140 (line in Coconut source)
    value = await window.callEval(wrapCode(tp, code))  #141 (line in Coconut source)
    return marshal(tp, window, value)  #142 (line in Coconut source)



@do  #145 (line in Coconut source)
@_coconut_lazy_annotated  #146 (line in Coconut source)
async def unsafeCreateJSObject(window: Window, func: JSFunction) -> IO[JSObject]:  #146 (line in Coconut source)
    """
    unsafeCreateJSObject :: Window -> JSFunction NewJSObject -> IO JSObject
    -- the object that func gives, without waiting for it. It has to be one
    --  that nothing here points to yet
    """  #151 (line in Coconut source)
    coupon = await newCoupon(window.wJSObjects)  #152 (line in Coconut source)
    await runFunction(window, func._replace(  #153 (line in Coconut source)
        macro=f"Haskell.imposeStablePtr({func.macro},{render(coupon)})"))  #154 (line in Coconut source)
    return newJSObjectFromCoupon(window, coupon)  #156 (line in Coconut source)



@do  #159 (line in Coconut source)
@_coconut_lazy_annotated  #160 (line in Coconut source)
async def exportHandler(window: Window, handler: T.Any, *types: T.Any) -> IO[JSObject]:  #160 (line in Coconut source)
    """
    exportHandler :: IsHandler a => Window -> a -> IO JSObject
    -- a JavaScript function that runs handler here, whose arguments are of
    --  the types that are given. (It can also just be an action, if there
    --  aren't any.) It's there for as long as something uses the object
    """  #166 (line in Coconut source)
    pointer = await newHandler(window, lambda args: (  #167 (line in Coconut source)
        handle(handler, types, window, args).__bind__(lambda _: flushCallBuffer(window))))  #168 (line in Coconut source)
    exported = await unsafeCreateJSObject(  #170 (line in Coconut source)
        window, ffi("Haskell.newEvent(%1,%2)", pointer, convertArguments(types)))  #171 (line in Coconut source)
    await addReachable(exported, pointer)  #173 (line in Coconut source)
    return IO.__pure__(exported)  #174 (line in Coconut source)



@_coconut_tco  #177 (line in Coconut source)
def onDisconnect(window: Window, action: IO[T.Any]) -> IO[Unit]:  #177 (line in Coconut source)
    """
    onDisconnect :: Window -> IO () -> IO ()
    -- what to do when the window is closed (one thing: this replaces what was there before)
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(window.onDisconnect)(action)  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onDisconnect)  #177 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def debug(window: Window, msg: str) -> IO[Unit]:  #185 (line in Coconut source)
    """
    debug :: Window -> String -> IO ()
    -- put a message into the browser's console, if Haskell.log.enable(true) was called there
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(window.debug)(msg)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(debug)  #185 (line in Coconut source)


def timestamp(window: Window) -> IO[Unit]:  #193 (line in Coconut source)
    """
    timestamp :: Window -> IO ()
    -- put the time, and how long it's been since the last one, there
    """  #197 (line in Coconut source)
    return window.timestamp  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timestamp)  #193 (line in Coconut source)


__all__ = [  #201 (line in Coconut source)
    "serve",  #202 (line in Coconut source)
    "application",  #203 (line in Coconut source)
    "defaultConfig",  #204 (line in Coconut source)
    "Config",  #205 (line in Coconut source)
    "ConfigSSL",  #206 (line in Coconut source)
    "Server",  #207 (line in Coconut source)
    "MimeType",  #208 (line in Coconut source)
    "URI",  #209 (line in Coconut source)
    "loadFile",  #210 (line in Coconut source)
    "loadDirectory",  #211 (line in Coconut source)
    "Window",  #212 (line in Coconut source)
    "getServer",  #213 (line in Coconut source)
    "getCookies",  #214 (line in Coconut source)
    "root",  #215 (line in Coconut source)
    "JSFunction",  #216 (line in Coconut source)
    "JSObject",  #217 (line in Coconut source)
    "JavaScriptException",  #218 (line in Coconut source)
    "WindowClosed",  #219 (line in Coconut source)
    "ffi",  #220 (line in Coconut source)
    "runFunction",  #221 (line in Coconut source)
    "callFunction",  #222 (line in Coconut source)
    "unsafeCreateJSObject",  #223 (line in Coconut source)
    "CallBufferMode",  #224 (line in Coconut source)
    "NoBuffering",  #225 (line in Coconut source)
    "BufferRun",  #226 (line in Coconut source)
    "FlushOften",  #227 (line in Coconut source)
    "FlushPeriodically",  #228 (line in Coconut source)
    "setCallBufferMode",  #229 (line in Coconut source)
    "getCallBufferMode",  #230 (line in Coconut source)
    "flushCallBuffer",  #231 (line in Coconut source)
    "exportHandler",  #232 (line in Coconut source)
    "onDisconnect",  #233 (line in Coconut source)
    "debug",  #234 (line in Coconut source)
    "timestamp"]  #235 (line in Coconut source)
