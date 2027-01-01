#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x80edfc19

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Graphics/Gloss/Internals/Browser.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Gloss.Internals.Browser: windows that are pages in a browser, which are
served from here for as long as there's something to show.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import os as _os  #6 (line in Coconut source)
import socket as _socket  #7 (line in Coconut source)
import sys as _sys  #8 (line in Coconut source)
import time as _time  #9 (line in Coconut source)
if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)
import webbrowser as _webbrowser  #11 (line in Coconut source)

from prelude.base.classes import pure  #13 (line in Coconut source)
from prelude.base.do_notation import do  #14 (line in Coconut source)
from prelude.base.io import IO  #15 (line in Coconut source)
from prelude.base.io import putStrLn  #15 (line in Coconut source)
from prelude.base.types import Either  #16 (line in Coconut source)
from prelude.base.types import Left  #16 (line in Coconut source)
from prelude.base.types import maybe  #16 (line in Coconut source)
from prelude.base.types import Right  #16 (line in Coconut source)
from prelude.base.types import Unit  #16 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #17 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #17 (line in Coconut source)
from prelude.Control.Concurrent import ThreadId  #17 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #18 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #18 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #18 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryPutMVar  #18 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import newTQueueIO  #19 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import TQueue  #19 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import writeTQueue  #19 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import modifyTVar_  #20 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import newTVarIO  #20 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import readTVar  #20 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import registerDelay  #20 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import TVar  #20 (line in Coconut source)
from prelude.Control.Exception import bracket  #23 (line in Coconut source)
from prelude.Control.Exception import finally_  #23 (line in Coconut source)
from prelude.Control.Exception import throwIO  #23 (line in Coconut source)
from prelude.Control.Exception import try_  #23 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #24 (line in Coconut source)
from prelude.Control.Monad.STM import check  #24 (line in Coconut source)
from prelude.Control.Monad.STM import orElse  #24 (line in Coconut source)
from prelude.Data.IORef import IORef  #25 (line in Coconut source)
from prelude.Data.IORef import newIORef  #25 (line in Coconut source)
from prelude.Data.IORef import readIORef  #25 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #25 (line in Coconut source)
from prelude.Foreign.JavaScript import application  #26 (line in Coconut source)
from prelude.Foreign.JavaScript import callFunction  #26 (line in Coconut source)
from prelude.Foreign.JavaScript import defaultConfig  #26 (line in Coconut source)
from prelude.Foreign.JavaScript import exportHandler  #26 (line in Coconut source)
from prelude.Foreign.JavaScript import ffi  #26 (line in Coconut source)
from prelude.Foreign.JavaScript import NoBuffering  #26 (line in Coconut source)
from prelude.Foreign.JavaScript import onDisconnect  #26 (line in Coconut source)
from prelude.Foreign.JavaScript import root  #26 (line in Coconut source)
from prelude.Foreign.JavaScript import runFunction  #26 (line in Coconut source)
from prelude.Foreign.JavaScript import Window as JSWindow  #26 (line in Coconut source)
from prelude.Foreign.JavaScript import WindowClosed  #26 (line in Coconut source)
from prelude.Foreign.RemotePtr import addReachable  #39 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Color import Color  #40 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Display import Display  #41 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Display import FullScreen  #41 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Display import InWindow  #41 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Loop import Closed  #42 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Loop import Happened  #42 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Loop import Message  #42 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Loop import Program  #42 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Loop import Ready  #42 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Loop import runProgram  #42 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Loop import Window  #42 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Page import cssColor  #45 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Page import dataURL  #45 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Page import eventOf  #45 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Page import frameOf  #45 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Page import SCRIPT  #45 (line in Coconut source)
from prelude.Graphics.Gloss.Internals.Page import toJSON  #45 (line in Coconut source)
from prelude.Network.Wai import Application  #48 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import defaultSettings  #49 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import runSettingsSocket  #49 (line in Coconut source)

#: how long a page can be away before the program ends, in microseconds (it
#: takes a moment to load it again)
_PATIENCE = 3000000  #53 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def showProgram(  #56 (line in Coconut source)
    display: Display,  #57 (line in Coconut source)
    background: Color,  #58 (line in Coconut source)
    program: Program[T.Any]  #59 (line in Coconut source)
    ) -> IO[Unit]:  #60 (line in Coconut source)
    """
    Shows a program in a browser, which this opens, until someone presses escape
    (if the program allows that) or closes the page. Each page has its own
    world. The address can be chosen with the environment variables PORT and ADDR.
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(showProgramWith)(_open_page, display, background, program)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showProgram)  #56 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def _open_page(url: str) -> IO[Unit]:  #69 (line in Coconut source)
    """Tells where the window is, and opens it, if there's anywhere to do so."""  #70 (line in Coconut source)
    return _coconut_tail_call_of(putStrLn(f"gloss: the window is at {url}").__bind__)(lambda _: IO(lambda: _open(url)))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open_page)  #69 (line in Coconut source)


def _open(url: str) -> Unit:  #74 (line in Coconut source)
    # (elsewhere, Python could start a browser for the terminal, and wait for it)
    if _sys.platform in ("win32", "darwin") or any(  #76 (line in Coconut source)
        map(_os.environ.get, ("DISPLAY", "WAYLAND_DISPLAY", "BROWSER"))):  #77 (line in Coconut source)
        _webbrowser.open(url)  #79 (line in Coconut source)
    return ()  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open)  #74 (line in Coconut source)


@do  #83 (line in Coconut source)
@_coconut_lazy_annotated  #84 (line in Coconut source)
async def showProgramWith(  #84 (line in Coconut source)
    open_page: _coconut.typing.Callable[[str], IO[T.Any]],  #85 (line in Coconut source)
    display: Display,  #86 (line in Coconut source)
    background: Color,  #87 (line in Coconut source)
    program: Program[T.Any]  #88 (line in Coconut source)
    ) -> IO[Unit]:  #89 (line in Coconut source)
    """showProgram, with a function to open the page with."""  #90 (line in Coconut source)
    ended: MVar[Either[T.Any, Unit]] = await newEmptyMVar  #91 (line in Coconut source)
    pages: TVar[int] = await newTVarIO(0)  #92 (line in Coconut source)
    app = await application(  #93 (line in Coconut source)
        defaultConfig._replace(  #94 (line in Coconut source)
            jsLog=lambda _: IO.__pure__(()),  #95 (line in Coconut source)
            jsWindowReloadOnDisconnect=False,  #96 (line in Coconut source)
            jsCallBufferMode=NoBuffering()),  #97 (line in Coconut source)
        _coconut_partial(_start, display, background, program, pages, ended))  #99 (line in Coconut source)
    if TYPE_CHECKING:  #101 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(killThread(thread)) for [_coconut_wildcard, thread] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #103 (line in Coconut source)
    else:  #101 (line in Coconut source)
        @_coconut_tco  #101 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #101 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #101 (line in Coconut source)
            if TYPE_CHECKING:  #101 (line in Coconut source)
                _coconut_match_set_name_thread = _coconut.unmatched  #101 (line in Coconut source)
                thread = _coconut.unmatched  #103 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #103 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #101 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #101 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, thread))', _coconut_match_args, _coconut_match_kwargs)  #101 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #101 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #101 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, thread))', _coconut_match_args, _coconut_match_kwargs)  #101 (line in Coconut source)
            _coconut_match_set_name_thread = _coconut_match_temp_0[1]  #101 (line in Coconut source)
            if _coconut_match_kwargs:  #101 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, thread))', _coconut_match_args, _coconut_match_kwargs)  #101 (line in Coconut source)
            thread = _coconut_match_set_name_thread  #101 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #101 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, thread))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #101 (line in Coconut source)
            return _coconut_tail_call_of(killThread)(thread)  #103 (line in Coconut source)

    if TYPE_CHECKING:  #101 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(_wait(open_page(url), pages, ended)) for [url, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #104 (line in Coconut source)
    else:  #101 (line in Coconut source)
        @_coconut_tco  #101 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #101 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #101 (line in Coconut source)
            if TYPE_CHECKING:  #101 (line in Coconut source)
                _coconut_match_set_name_url = _coconut.unmatched  #101 (line in Coconut source)
                url = _coconut.unmatched  #104 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #101 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #101 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((url, _))', _coconut_match_args, _coconut_match_kwargs)  #101 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #101 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #101 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((url, _))', _coconut_match_args, _coconut_match_kwargs)  #101 (line in Coconut source)
            _coconut_match_set_name_url = _coconut_match_temp_1[0]  #101 (line in Coconut source)
            if _coconut_match_kwargs:  #101 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((url, _))', _coconut_match_args, _coconut_match_kwargs)  #101 (line in Coconut source)
            url = _coconut_match_set_name_url  #101 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #101 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((url, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #101 (line in Coconut source)
            return _coconut_tail_call_of(_wait)(open_page(url), pages, ended)  #104 (line in Coconut source)

    return bracket(  #101 (line in Coconut source)
        IO(_listen).__bind__(_coconut_partial(_serving, app)),  #102 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(killThread(thread)) for [_coconut_wildcard, thread] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #103 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(_wait(open_page(url), pages, ended)) for [url, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)))  #104 (line in Coconut source)



@_coconut_tco  #108 (line in Coconut source)
def _serving(app: Application, sock: _socket.socket) -> IO[(_coconut.typing.Tuple[str, ThreadId])]:  #108 (line in Coconut source)
    """Starts to serve the pages, in a thread that closes the socket once it's killed."""  #109 (line in Coconut source)
    return _coconut_tail_call_of(forkIO(  #110 (line in Coconut source)
        (finally_)(runSettingsSocket(defaultSettings, sock, app), IO(sock.close))  #111 (line in Coconut source)
        ).__fmap__)(lambda thread: (_address(sock), thread))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_serving)  #108 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def _listen() -> _socket.socket:  #115 (line in Coconut source)
    return _coconut_tail_call_of(_socket.create_server)(  #115 (line in Coconut source)
        (_os.environ.get("ADDR", "127.0.0.1"), int(_os.environ.get("PORT", 0))))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_listen)  #115 (line in Coconut source)


def _address(sock: _socket.socket) -> str:  #120 (line in Coconut source)
    return "http://{}:{}/".format(  #120 (line in Coconut source)
        *sock.getsockname()[:2])  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_address)  #120 (line in Coconut source)


@do  #125 (line in Coconut source)
@_coconut_lazy_annotated  #126 (line in Coconut source)
async def _wait(  #126 (line in Coconut source)
    opening: IO[T.Any],  #127 (line in Coconut source)
    pages: TVar[int],  #128 (line in Coconut source)
    ended: MVar[Either[T.Any, Unit]]  #129 (line in Coconut source)
    ) -> IO[Unit]:  #130 (line in Coconut source)
    await opening  #131 (line in Coconut source)
    watching = await forkIO(  #132 (line in Coconut source)
        _until_closed(pages).__bind__(lambda _: tryPutMVar(ended, Right(()))))  #133 (line in Coconut source)
    result = await ((finally_)(takeMVar(ended), killThread(watching)))  #135 (line in Coconut source)
    return _or_throw(result)  #136 (line in Coconut source)



if TYPE_CHECKING:  #139 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    def _or_throw(result: Either[T.Any, Unit]) -> IO[Unit]:  #139 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #139 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #139 (line in Coconut source)
                pass  #139 (line in Coconut source)
            else:  #139 (line in Coconut source)
                _coconut.match_must_be_total(result)  #139 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #141 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #142 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #141 (line in Coconut source)
            exc = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #141 (line in Coconut source)
            return throwIO(exc)  #141 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #142 (line in Coconut source)
            return pure(())  #142 (line in Coconut source)


        raise _coconut.NotImplementedError  #139 (line in Coconut source)
else:  #139 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[T.Any, Unit]', "return": 'IO[Unit]'})  #139 (line in Coconut source)
    def _or_throw(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #139 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #139 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #139 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #139 (line in Coconut source)
        if not _coconut_match_check_0:  #141 (line in Coconut source)
            if _coconut_match_args_len == 1:  #141 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #141 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #141 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #141 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #141 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_3[0]  #141 (line in Coconut source)
                        if not _coconut_match_kwargs:  #141 (line in Coconut source)
                            _coconut_match_check_0 = True  #141 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #141 (line in Coconut source)
                        _coconut_match_check_0 = None  #141 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Left, 'Left', 1, ())  #141 (line in Coconut source)
            if _coconut_match_check_0:  #141 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #141 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(exc)  #141 (line in Coconut source)

        if not _coconut_match_check_0:  #142 (line in Coconut source)
            if _coconut_match_args_len == 1:  #142 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #142 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #142 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Right, 'Right', 1)  # type: _coconut_matched_fields  #142 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #142 (line in Coconut source)
                        if not _coconut_match_kwargs:  #142 (line in Coconut source)
                            _coconut_match_check_0 = True  #142 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #142 (line in Coconut source)
                        _coconut_match_check_0 = None  #142 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Right, 'Right', 1, ())  #142 (line in Coconut source)
            if _coconut_match_check_0:  #142 (line in Coconut source)

                return _coconut_tail_call_of(pure)(())  #142 (line in Coconut source)



        if not _coconut_match_check_0:  #139 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _or_throw', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #139 (line in Coconut source)




@do  #145 (line in Coconut source)
@_coconut_lazy_annotated  #146 (line in Coconut source)
async def _until_closed(pages: TVar[int]) -> IO[Unit]:  #146 (line in Coconut source)
    """Waits until there has been a page, and there hasn't been one for a while."""  #147 (line in Coconut source)
    await atomically(readTVar(pages).__bind__(lambda n: check(n > 0)))  #148 (line in Coconut source)
    await atomically(readTVar(pages).__bind__(lambda n: check(n == 0)))  #149 (line in Coconut source)
    waited = await registerDelay(_PATIENCE)  #150 (line in Coconut source)
    is_back = await atomically(  #151 (line in Coconut source)
        (orElse)(readTVar(  #153 (line in Coconut source)
        pages).__bind__(lambda n: check(n > 0)).__fmap__(const(True)),  #152 (line in Coconut source)
        readTVar(waited).__bind__(check).__fmap__(const(False))))  #153 (line in Coconut source)
    return _until_closed(pages) if is_back else pure(())  #155 (line in Coconut source)


# Pages:



@do  #161 (line in Coconut source)
@_coconut_lazy_annotated  #162 (line in Coconut source)
async def _start(  #162 (line in Coconut source)
    display: Display,  #163 (line in Coconut source)
    background: Color,  #164 (line in Coconut source)
    program: Program[T.Any],  #165 (line in Coconut source)
    pages: TVar[int],  #166 (line in Coconut source)
    ended: MVar[Either[T.Any, Unit]],  #167 (line in Coconut source)
    page: JSWindow  #168 (line in Coconut source)
    ) -> IO[T.Any]:  #169 (line in Coconut source)
    """Starts the program in a page that has just been opened."""  #170 (line in Coconut source)
    messages: TQueue[Message] = await newTQueueIO  #171 (line in Coconut source)

    @_coconut_tco  #173 (line in Coconut source)
    def tell(message: Message) -> IO[T.Any]:  #173 (line in Coconut source)
        return _coconut_tail_call_of(atomically)(writeTQueue(messages, message))  #173 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(tell, None, lambda: {"Message": lambda: Message, "IO": lambda: IO, "T": lambda: T})  #173 (line in Coconut source)


    @_coconut_tco  #175 (line in Coconut source)
    def said(what: T.Any) -> IO[T.Any]:  #175 (line in Coconut source)
        return _coconut_tail_call_of(tell)(maybe(Ready(), Happened, eventOf(what)))  #176 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(said, None, lambda: {"T": lambda: T, "IO": lambda: IO})  #175 (line in Coconut source)


    await onDisconnect(  #178 (line in Coconut source)
        page, tell(Closed()).__bind__(lambda _: atomically(modifyTVar_(pages, (_coconut_complex_partial(_coconut_minus, {1: 1}, 2, ()))))))  #179 (line in Coconut source)
    await atomically(modifyTVar_(pages, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))  #181 (line in Coconut source)
    handler = await exportHandler(page, said, T.Any)  #182 (line in Coconut source)
    # (the page keeps its side of the handler, but nothing would keep this one)
    await addReachable(root(page), handler)  #184 (line in Coconut source)
    await runFunction(page, ffi(  #185 (line in Coconut source)
        SCRIPT.replace("%", "%%") + "(%1, %2, %3, %4, %5, %6)",  #186 (line in Coconut source)
        *_placing(display),  #187 (line in Coconut source)
        cssColor(background),  #188 (line in Coconut source)
        handler))  #189 (line in Coconut source)
    shown: IORef[T.Any] = await newIORef(frozendict())  #191 (line in Coconut source)
    window = Window(messages, _coconut_partial(_draw, page, shown), IO(_time.perf_counter))  #192 (line in Coconut source)
    return forkIO(  #193 (line in Coconut source)
        try_(runProgram(window, program), BaseException).__bind__(  #194 (line in Coconut source)
            _coconut_partial(_finished, page, ended)))  #195 (line in Coconut source)



if TYPE_CHECKING:  #200 (line in Coconut source)
    def _placing(display: Display) -> (_coconut.typing.Tuple[str, (_coconut.typing.Tuple[int, int]), (_coconut.typing.Tuple[int, int]), bool]):  #200 (line in Coconut source)
        """The title, size, and position of a window, and whether it's the whole page."""  #200 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #200 (line in Coconut source)
            if _coconut.isinstance(display, _coconut.unhandled_data_type(InWindow, 3)[0] or InWindow) or _coconut.isinstance(display, _coconut.unhandled_data_type(FullScreen, 0)[0] or FullScreen):  #200 (line in Coconut source)
                pass  #200 (line in Coconut source)
            else:  #200 (line in Coconut source)
                _coconut.match_must_be_total(display)  #200 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, InWindow, 'InWindow', 3)  # type: _coconut_matched_fields  #203 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, FullScreen, 'FullScreen', 0)  # type: _coconut_matched_fields  #204 (line in Coconut source)
        if _coconut.isinstance(display, InWindow):  #203 (line in Coconut source)
            title = _coconut.data_fields_tuple(_coconut.fields_of(InWindow)(display))[0]  #203 (line in Coconut source)
            size = _coconut.data_fields_tuple(_coconut.fields_of(InWindow)(display))[1]  #203 (line in Coconut source)
            position = _coconut.data_fields_tuple(_coconut.fields_of(InWindow)(display))[2]  #203 (line in Coconut source)
            return (title, size, position, False)  #203 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(FullScreen, _coconut.typing.cast(FullScreen, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #204 (line in Coconut source)
        if _coconut.is_instance(display, _coconut_case_instance_0):  #204 (line in Coconut source)
            return ("gloss", (0, 0), (0, 0), True)  #204 (line in Coconut source)


        raise _coconut.NotImplementedError  #200 (line in Coconut source)
else:  #200 (line in Coconut source)
    @_coconut_match_params('1 display', {"display": 'Display', "return": '(_coconut.typing.Tuple[str, (_coconut.typing.Tuple[int, int]), (_coconut.typing.Tuple[int, int]), bool])'})  #200 (line in Coconut source)
    def _placing(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #200 (line in Coconut source)
        """The title, size, and position of a window, and whether it's the whole page."""  #200 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #200 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #200 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #200 (line in Coconut source)
        if not _coconut_match_check_1:  #203 (line in Coconut source)
            if _coconut_match_args_len == 1:  #203 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #203 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, InWindow if TYPE_CHECKING or _coconut_type(InWindow) is _coconut_type else _coconut_checkable(InWindow)):  #203 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, InWindow, 'InWindow', 3)  # type: _coconut_matched_fields  #203 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #203 (line in Coconut source)
                        _coconut_match_set_name_title = _coconut_match_temp_7[0]  #203 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_7[1]  #203 (line in Coconut source)
                        _coconut_match_set_name_position = _coconut_match_temp_7[2]  #203 (line in Coconut source)
                        if not _coconut_match_kwargs:  #203 (line in Coconut source)
                            _coconut_match_check_1 = True  #203 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #203 (line in Coconut source)
                        _coconut_match_check_1 = None  #203 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, InWindow, 'InWindow', 3, ())  #203 (line in Coconut source)
            if _coconut_match_check_1:  #203 (line in Coconut source)
                title = _coconut_match_set_name_title  #203 (line in Coconut source)
                size = _coconut_match_set_name_size  #203 (line in Coconut source)
                position = _coconut_match_set_name_position  #203 (line in Coconut source)

                return (title, size, position, False)  #203 (line in Coconut source)

        if not _coconut_match_check_1:  #204 (line in Coconut source)
            if _coconut_match_args_len == 1:  #204 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #204 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, FullScreen if TYPE_CHECKING or _coconut_type(FullScreen) is _coconut_type else _coconut_checkable(FullScreen)):  #204 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, FullScreen, 'FullScreen', 0)  # type: _coconut_matched_fields  #204 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #204 (line in Coconut source)
                        if not _coconut_match_kwargs:  #204 (line in Coconut source)
                            _coconut_match_check_1 = True  #204 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #204 (line in Coconut source)
                        _coconut_match_check_1 = None  #204 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, FullScreen, 'FullScreen', 0, ())  #204 (line in Coconut source)
            if _coconut_match_check_1:  #204 (line in Coconut source)

                return ("gloss", (0, 0), (0, 0), True)  #204 (line in Coconut source)



        if not _coconut_match_check_1:  #200 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _placing', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #200 (line in Coconut source)




@do  #207 (line in Coconut source)
@_coconut_lazy_annotated  #208 (line in Coconut source)
async def _draw(page: JSWindow, shown: IORef[T.Any], parts: T.Any) -> IO[T.Any]:  #208 (line in Coconut source)
    frame = await IO(lambda: frameOf(parts))  #209 (line in Coconut source)
    before = await readIORef(shown)  #210 (line in Coconut source)
    added = [  #211 (line in Coconut source)
        [name, dataURL(bitmap)]  #212 (line in Coconut source)
        for name, bitmap in frame.images.items() if name not in before]  #213 (line in Coconut source)
    # (this also keeps the bitmaps, so that no others can have their names)
    await writeIORef(shown, frame.images)  #216 (line in Coconut source)
    return page.runEval(f"gloss.show({toJSON(frame.shapes)},{toJSON(added)})")  #217 (line in Coconut source)



if TYPE_CHECKING:  #220 (line in Coconut source)
    @_coconut_tco  #220 (line in Coconut source)
    def _finished(page: JSWindow, ended: MVar[Either[T.Any, Unit]], result: Either[T.Any, Unit]) -> IO[T.Any]:  #220 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #226 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, WindowClosed, 'WindowClosed', 0)  # type: _coconut_matched_fields  #226 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #227 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(WindowClosed, _coconut.typing.cast(WindowClosed, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #226 (line in Coconut source)
        if _coconut.isinstance(result, Left) and _coconut.bool():  #226 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #226 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_1)  #226 (line in Coconut source)
            return pure(())  #226 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #228 (line in Coconut source)
            exc = _coconut_sentinel  #227 (line in Coconut source)
            return (_say_goodbye(page, _last_words(exc)).__bind__(  #228 (line in Coconut source)
                    lambda _: tryPutMVar(ended, Left(exc))))  #229 (line in Coconut source)
        return _say_goodbye(page, _ENDED).__bind__(  #232 (line in Coconut source)
            lambda is_there: tryPutMVar(ended, Right(())) if is_there else pure(()))  #233 (line in Coconut source)


else:  #220 (line in Coconut source)
    @_coconut_tco  #220 (line in Coconut source)
    @_coconut_match_params('3 page, ended, result', {"page": 'JSWindow', "ended": 'MVar[Either[T.Any, Unit]]', "result": 'Either[T.Any, Unit]', "return": 'IO[T.Any]'})  #220 (line in Coconut source)
    def _finished(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #220 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #220 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #220 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #220 (line in Coconut source)
        if not TYPE_CHECKING:  #220 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_sentinel  #220 (line in Coconut source)
        if not _coconut_match_check_2:  #226 (line in Coconut source)
            if not TYPE_CHECKING:  #226 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[2], Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))) if _coconut_match_args_len == 3 else False  #226 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #226 (line in Coconut source)
                if _coconut_match_args_len == 3:  #226 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[2]  #226 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_11, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #226 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_11, Left, 'Left', 1)  # type: _coconut_matched_fields  #226 (line in Coconut source)
                        if _coconut_match_temp_10 is not None:  #226 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_temp_10[0]  #226 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_12, WindowClosed if TYPE_CHECKING or _coconut_type(WindowClosed) is _coconut_type else _coconut_checkable(WindowClosed)):  #226 (line in Coconut source)
                                _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, WindowClosed, 'WindowClosed', 0)  # type: _coconut_matched_fields  #226 (line in Coconut source)
                                if _coconut_match_temp_13 is not None:  #226 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #226 (line in Coconut source)
                                        _coconut_match_check_2 = True  #226 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #226 (line in Coconut source)
                                    _coconut_match_check_2 = None  #226 (line in Coconut source)
                                    _coconut_match_left_out_2 = (_coconut_match_temp_12, WindowClosed, 'WindowClosed', 0, ())  #226 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #226 (line in Coconut source)
                            _coconut_match_check_2 = None  #226 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_11, Left, 'Left', 1, ())  #226 (line in Coconut source)
                if _coconut_match_check_2:  #226 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(())  #226 (line in Coconut source)

        if not _coconut_match_check_2:  #227 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #227 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("page" not in _coconut_match_kwargs) and ("ended" not in _coconut_match_kwargs):  #227 (line in Coconut source)
                    _coconut_match_set_name_page = _coconut_match_args[0]  #227 (line in Coconut source)
                    _coconut_match_set_name_ended = _coconut_match_args[1]  #227 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[2]  #227 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_14, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #227 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Left, 'Left', 1) if TYPE_CHECKING or _coconut_match_temp_10 is not _coconut_match_temp_14 else _coconut_match_temp_14  # type: _coconut_matched_fields  #227 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #227 (line in Coconut source)
                            _coconut_match_set_name_exc = _coconut_match_temp_15[0]  #227 (line in Coconut source)
                            if not _coconut_match_kwargs:  #227 (line in Coconut source)
                                _coconut_match_check_2 = True  #227 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #227 (line in Coconut source)
                            _coconut_match_check_2 = None  #227 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_14, Left, 'Left', 1, ())  #227 (line in Coconut source)
                if _coconut_match_check_2:  #227 (line in Coconut source)
                    page = _coconut_match_set_name_page  #227 (line in Coconut source)
                    ended = _coconut_match_set_name_ended  #227 (line in Coconut source)
                    exc = _coconut_match_set_name_exc  #227 (line in Coconut source)

                    return _coconut_tail_call_of(_say_goodbye(page, _last_words(exc)).__bind__)(  #228 (line in Coconut source)
                            lambda _: tryPutMVar(ended, Left(exc)))  #229 (line in Coconut source)

        if not _coconut_match_check_2:  #232 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("page" not in _coconut_match_kwargs) and ("ended" not in _coconut_match_kwargs):  #232 (line in Coconut source)
                _coconut_match_set_name_page = _coconut_match_args[0]  #232 (line in Coconut source)
                _coconut_match_set_name_ended = _coconut_match_args[1]  #232 (line in Coconut source)
                if not _coconut_match_kwargs:  #232 (line in Coconut source)
                    _coconut_match_check_2 = True  #232 (line in Coconut source)
            if _coconut_match_check_2:  #232 (line in Coconut source)
                page = _coconut_match_set_name_page  #232 (line in Coconut source)
                ended = _coconut_match_set_name_ended  #232 (line in Coconut source)

                return _coconut_tail_call_of(_say_goodbye(page, _ENDED).__bind__)(  #232 (line in Coconut source)
                    lambda is_there: tryPutMVar(ended, Right(())) if is_there else pure(()))  #233 (line in Coconut source)



        if not _coconut_match_check_2:  #220 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _finished', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #220 (line in Coconut source)




_ENDED = "This has ended."  #237 (line in Coconut source)


def _last_words(exc: BaseException) -> str:  #240 (line in Coconut source)
    return _ENDED if (_coconut.isinstance)(exc, SystemExit) else f"{type(exc).__name__}: {exc}"  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_last_words)  #240 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def _say_goodbye(page: JSWindow, message: str) -> IO[bool]:  #244 (line in Coconut source)
    """Puts a message on the page, and tells whether it's still there."""  #245 (line in Coconut source)
    return _coconut_tail_call_of(try_(  #246 (line in Coconut source)
        callFunction(page, T.Any, ffi("gloss.end(%1)", message)), WindowClosed  #247 (line in Coconut source)
        ).__fmap__)(_coconut_complex_partial(isinstance, {1: Right}, 2, ()))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_say_goodbye)  #244 (line in Coconut source)


__all__ = ["showProgram", "showProgramWith"]  #251 (line in Coconut source)
