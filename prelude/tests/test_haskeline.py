#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe7ef98ff

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../prelude-source/tests/test_haskeline.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for System.Console.Haskeline, on a pseudo-terminal and a small emulator of a screen."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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

if TYPE_CHECKING:
    _coconut_recursive_func_0 = None  # type: _coconut.typing.Any


import io  #3 (line in Coconut source)
import os  #4 (line in Coconut source)
import re  #5 (line in Coconut source)
import signal  #6 (line in Coconut source)
import threading  #7 (line in Coconut source)
import time  #8 (line in Coconut source)
if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #9 (line in Coconut source)

import pytest  #11 (line in Coconut source)

from prelude import *  # NOQA (everything in the Prelude)  #13 (line in Coconut source)
from prelude.base.io import unsafePerformIO  #14 (line in Coconut source)
from prelude.Control.Monad.State import execStateT  #15 (line in Coconut source)
from prelude.Control.Monad.State import modify as modifyState  #15 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #16 (line in Coconut source)
from prelude.Control.Monad.IO.Class import liftIO  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.Class import lift  #18 (line in Coconut source)
from prelude.Data.IORef import IORef  #19 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #19 (line in Coconut source)
from prelude.Data.IORef import readIORef  #19 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #20 (line in Coconut source)
from prelude.System.Console.Haskeline import Completion  #21 (line in Coconut source)
from prelude.System.Console.Haskeline import InputT  #21 (line in Coconut source)
from prelude.System.Console.Haskeline import Interrupt  #21 (line in Coconut source)
from prelude.System.Console.Haskeline import Prefs  #21 (line in Coconut source)
from prelude.System.Console.Haskeline import Settings  #21 (line in Coconut source)
from prelude.System.Console.Haskeline import completeFilename  #21 (line in Coconut source)
from prelude.System.Console.Haskeline import completeWord  #21 (line in Coconut source)
from prelude.System.Console.Haskeline import defaultPrefs  #21 (line in Coconut source)
from prelude.System.Console.Haskeline import defaultSettings  #21 (line in Coconut source)
from prelude.System.Console.Haskeline import fallbackCompletion  #21 (line in Coconut source)
from prelude.System.Console.Haskeline import getExternalPrint  #21 (line in Coconut source)
from prelude.System.Console.Haskeline import getHistory  #21 (line in Coconut source)
from prelude.System.Console.Haskeline import getInputChar  #21 (line in Coconut source)
from prelude.System.Console.Haskeline import getInputLine  #21 (line in Coconut source)
from prelude.System.Console.Haskeline import getInputLineWithInitial  #21 (line in Coconut source)
from prelude.System.Console.Haskeline import getPassword  #21 (line in Coconut source)
from prelude.System.Console.Haskeline import handleInterrupt  #21 (line in Coconut source)
from prelude.System.Console.Haskeline import haveTerminalUI  #21 (line in Coconut source)
from prelude.System.Console.Haskeline import modifyHistory  #21 (line in Coconut source)
from prelude.System.Console.Haskeline import noCompletion  #21 (line in Coconut source)
from prelude.System.Console.Haskeline import outputStrLn  #21 (line in Coconut source)
from prelude.System.Console.Haskeline import readPrefs  #21 (line in Coconut source)
from prelude.System.Console.Haskeline import runInputT  #21 (line in Coconut source)
from prelude.System.Console.Haskeline import runInputTBehaviorWithPrefs  #21 (line in Coconut source)
from prelude.System.Console.Haskeline import runInputTBehavior  #21 (line in Coconut source)
from prelude.System.Console.Haskeline import simpleCompletion  #21 (line in Coconut source)
from prelude.System.Console.Haskeline import useFile  #21 (line in Coconut source)
from prelude.System.Console.Haskeline import useFileHandle  #21 (line in Coconut source)
from prelude.System.Console.Haskeline import useTermHandlesWith  #21 (line in Coconut source)
from prelude.System.Console.Haskeline import waitForAnyKey  #21 (line in Coconut source)
from prelude.System.Console.Haskeline import withInterrupt  #21 (line in Coconut source)
from prelude.System.Console.Haskeline.History import addHistory  #34 (line in Coconut source)
from prelude.System.Console.Haskeline.History import addHistoryRemovingAllDupes  #34 (line in Coconut source)
from prelude.System.Console.Haskeline.History import addHistoryUnlessConsecutiveDupe  #34 (line in Coconut source)
from prelude.System.Console.Haskeline.History import emptyHistory  #34 (line in Coconut source)
from prelude.System.Console.Haskeline.History import historyLines  #34 (line in Coconut source)
from prelude.System.Console.Haskeline.History import readHistory  #34 (line in Coconut source)
from prelude.System.Console.Haskeline.History import stifleHistory  #34 (line in Coconut source)
from prelude.System.Console.Haskeline.History import writeHistory  #34 (line in Coconut source)
from prelude.System.Console.Haskeline.IO import cancelInput  #38 (line in Coconut source)
from prelude.System.Console.Haskeline.IO import closeInput  #38 (line in Coconut source)
from prelude.System.Console.Haskeline.IO import initializeInput  #38 (line in Coconut source)
from prelude.System.Console.Haskeline.IO import queryInput  #38 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import Backspace  #39 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import FunKey  #39 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import LeftKey  #39 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import ctrlChar  #39 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import ctrlKey  #39 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import metaChar  #39 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import metaKey  #39 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import parseKey  #39 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import simpleChar  #39 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import simpleKey  #39 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import graphemeWidth  #42 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import stringToGraphemes  #42 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import IgnoreAll  #43 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import IgnoreConsecutive  #43 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import MenuCompletion  #43 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import Vi  #43 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import VisualBell  #43 (line in Coconut source)
from prelude.System.Console.Haskeline.Term import Terminal  #46 (line in Coconut source)
from prelude.System.Console.Haskeline.Term import drawLineDiff  #46 (line in Coconut source)
from prelude.tests.helpers import raised  #47 (line in Coconut source)

termios = pytest.importorskip("termios")  #49 (line in Coconut source)
import fcntl  #50 (line in Coconut source)
import pty  #51 (line in Coconut source)
import struct  #52 (line in Coconut source)


# A screen:


class Screen(_coconut.typing.NamedTuple("Screen", [("width", 'int'), ("height", 'int'), ("rows", 'T.Tuple[str, ...]'), ("row", 'int'), ("column", 'int')])):  #58 (line in Coconut source)
    """What a terminal shows, and where its cursor is (column == width if it's about to wrap)."""  #59 (line in Coconut source)


    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('width', 'height', 'rows', 'row', 'column')  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        width: int  #58 (line in Coconut source)
        height: int  #58 (line in Coconut source)
        rows: T.Tuple[str, ...]  #58 (line in Coconut source)
        row: int  #58 (line in Coconut source)
        column: int  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (width, height, rows, row, column,) = _coconut.data_field_getters(5)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    def __new__(cls, width: int, height: int, rows: T.Tuple[str, ...]=("",), row: int=0, column: int=0):  #58 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (width, height, rows, row, column))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1], 4: __new__.__defaults__[2]}  #58 (line in Coconut source)
        _field_defaults = {"rows": __new__.__defaults__[0], "row": __new__.__defaults__[1], "column": __new__.__defaults__[2]}  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('width', 'height', 'rows', 'row', 'column'))  #58 (line in Coconut source)

@_coconut_tco  #62 (line in Coconut source)
def put(screen: Screen, text: str) -> Screen:  #62 (line in Coconut source)
    return _coconut_tail_call_of(screen._replace)(rows=tuple(  #63 (line in Coconut source)
        (line.ljust(screen.column)[:screen.column] + text + line[  #64 (line in Coconut source)
            screen.column + len(text):  #65 (line in Coconut source)
        ] if i == screen.row else line  #66 (line in Coconut source)
        for i, line in enumerate(screen.rows)))  #67 (line in Coconut source)
        , column=screen.column + len(text))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(put)  #62 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def down(screen: Screen) -> Screen:  #71 (line in Coconut source)
    return _coconut_tail_call_of(screen._replace)(rows=(*screen.rows, "") if screen.row + 1 == len(screen.rows) else screen.rows, row=screen.row + 1)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(down)  #71 (line in Coconut source)


if TYPE_CHECKING:  #75 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    def show_item(screen: Screen, item: str) -> Screen:  #75 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #75 (line in Coconut source)
else:  #75 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    @_coconut_match_params('2 screen, item', {"screen": 'Screen', "item": 'str', "return": 'Screen'})  #76 (line in Coconut source)
    def show_item(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #75 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #75 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #75 (line in Coconut source)

        if TYPE_CHECKING:  #75 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #75 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #75 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #75 (line in Coconut source)
        if not _coconut_match_check_0:  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_match_set_name_screen = _coconut_sentinel  #77 (line in Coconut source)
                screen = _coconut_sentinel  #77 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("screen" not in _coconut_match_kwargs):  #77 (line in Coconut source)
                if _coconut_match_args[1] == "\r":  #77 (line in Coconut source)
                    _coconut_match_set_name_screen = _coconut_match_args[0]  #77 (line in Coconut source)
                    if not _coconut_match_kwargs:  #77 (line in Coconut source)
                        _coconut_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)
                screen = _coconut_match_set_name_screen  #77 (line in Coconut source)

                return _coconut_tail_call_of(screen._replace)(column=0)  #77 (line in Coconut source)

        if not _coconut_match_check_0:  #78 (line in Coconut source)
            if TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #78 (line in Coconut source)
                _coconut_match_set_name_screen = _coconut_sentinel  #78 (line in Coconut source)
                screen = _coconut_sentinel  #78 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("screen" not in _coconut_match_kwargs):  #78 (line in Coconut source)
                if _coconut_match_args[1] == "\n":  #78 (line in Coconut source)
                    _coconut_match_set_name_screen = _coconut_match_args[0]  #78 (line in Coconut source)
                    if not _coconut_match_kwargs:  #78 (line in Coconut source)
                        _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                screen = _coconut_match_set_name_screen  #78 (line in Coconut source)

                return _coconut_tail_call_of(down)(screen)  #78 (line in Coconut source)

        if not _coconut_match_check_0:  #79 (line in Coconut source)
            if TYPE_CHECKING:  #79 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #79 (line in Coconut source)
                _coconut_match_set_name_screen = _coconut_sentinel  #79 (line in Coconut source)
                screen = _coconut_sentinel  #79 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("screen" not in _coconut_match_kwargs):  #79 (line in Coconut source)
                if _coconut_match_args[1] == "\a":  #79 (line in Coconut source)
                    _coconut_match_set_name_screen = _coconut_match_args[0]  #79 (line in Coconut source)
                    if not _coconut_match_kwargs:  #79 (line in Coconut source)
                        _coconut_match_check_0 = True  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)
                screen = _coconut_match_set_name_screen  #79 (line in Coconut source)

                return screen  #79 (line in Coconut source)

        if not _coconut_match_check_0:  #80 (line in Coconut source)
            if TYPE_CHECKING:  #80 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #80 (line in Coconut source)
                _coconut_match_set_name_screen = _coconut_sentinel  #80 (line in Coconut source)
                screen = _coconut_sentinel  #80 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("screen" not in _coconut_match_kwargs):  #80 (line in Coconut source)
                if _coconut_match_args[1] == "\x1b[H":  #80 (line in Coconut source)
                    _coconut_match_set_name_screen = _coconut_match_args[0]  #80 (line in Coconut source)
                    if not _coconut_match_kwargs:  #80 (line in Coconut source)
                        _coconut_match_check_0 = True  #80 (line in Coconut source)
            if _coconut_match_check_0:  #80 (line in Coconut source)
                screen = _coconut_match_set_name_screen  #80 (line in Coconut source)

                return _coconut_tail_call_of(screen._replace)(row=0, column=0)  #80 (line in Coconut source)

        if not _coconut_match_check_0:  #81 (line in Coconut source)
            if TYPE_CHECKING:  #81 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #81 (line in Coconut source)
                _coconut_match_set_name_screen = _coconut_sentinel  #81 (line in Coconut source)
                screen = _coconut_sentinel  #81 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("screen" not in _coconut_match_kwargs):  #81 (line in Coconut source)
                if _coconut_match_args[1] == "\x1b[2J":  #81 (line in Coconut source)
                    _coconut_match_set_name_screen = _coconut_match_args[0]  #81 (line in Coconut source)
                    if not _coconut_match_kwargs:  #81 (line in Coconut source)
                        _coconut_match_check_0 = True  #81 (line in Coconut source)
            if _coconut_match_check_0:  #81 (line in Coconut source)
                screen = _coconut_match_set_name_screen  #81 (line in Coconut source)

                return _coconut_tail_call_of(screen._replace)(rows=("",) * (screen.row + 1))  #81 (line in Coconut source)

        if not _coconut_match_check_0:  #82 (line in Coconut source)
            if TYPE_CHECKING:  #82 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #82 (line in Coconut source)
                _coconut_match_set_name_screen = _coconut_sentinel  #82 (line in Coconut source)
                screen = _coconut_sentinel  #82 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("screen" not in _coconut_match_kwargs):  #82 (line in Coconut source)
                if _coconut_match_args[1] == "\x1b[J":  #82 (line in Coconut source)
                    _coconut_match_set_name_screen = _coconut_match_args[0]  #82 (line in Coconut source)
                    if not _coconut_match_kwargs:  #82 (line in Coconut source)
                        _coconut_match_check_0 = True  #82 (line in Coconut source)
            if _coconut_match_check_0:  #82 (line in Coconut source)
                screen = _coconut_match_set_name_screen  #82 (line in Coconut source)

                return _coconut_tail_call_of(screen._replace)(  #82 (line in Coconut source)
                    rows=(*screen.rows[:screen.row], screen.rows[screen.row][:screen.column]))  #83 (line in Coconut source)

        if not _coconut_match_check_0:  #85 (line in Coconut source)
            if TYPE_CHECKING:  #85 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #85 (line in Coconut source)
                _coconut_match_set_name_screen = _coconut_sentinel  #85 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #85 (line in Coconut source)
                screen = _coconut_sentinel  #85 (line in Coconut source)
                n = _coconut_sentinel  #85 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("screen" not in _coconut_match_kwargs):  #85 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 3) and (_coconut_match_args[1].startswith("\x1b[")) and (_coconut_match_args[1].endswith("A")):  #85 (line in Coconut source)
                    _coconut_match_set_name_screen = _coconut_match_args[0]  #85 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1][2:-1]  #85 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_0  #85 (line in Coconut source)
                    if not _coconut_match_kwargs:  #85 (line in Coconut source)
                        _coconut_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)
                screen = _coconut_match_set_name_screen  #85 (line in Coconut source)
                n = _coconut_match_set_name_n  #85 (line in Coconut source)

                return _coconut_tail_call_of(screen._replace)(row=screen.row - int(n))  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            if TYPE_CHECKING:  #86 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #86 (line in Coconut source)
                _coconut_match_set_name_screen = _coconut_sentinel  #86 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #86 (line in Coconut source)
                screen = _coconut_sentinel  #86 (line in Coconut source)
                n = _coconut_sentinel  #86 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("screen" not in _coconut_match_kwargs):  #86 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 3) and (_coconut_match_args[1].startswith("\x1b[")) and (_coconut_match_args[1].endswith("C")):  #86 (line in Coconut source)
                    _coconut_match_set_name_screen = _coconut_match_args[0]  #86 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1][2:-1]  #86 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_1  #86 (line in Coconut source)
                    if not _coconut_match_kwargs:  #86 (line in Coconut source)
                        _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                screen = _coconut_match_set_name_screen  #86 (line in Coconut source)
                n = _coconut_match_set_name_n  #86 (line in Coconut source)

                return _coconut_tail_call_of(screen._replace)(column=min(screen.column + int(n), screen.width - 1))  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            if TYPE_CHECKING:  #87 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #87 (line in Coconut source)
                _coconut_match_set_name_screen = _coconut_sentinel  #87 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #87 (line in Coconut source)
                screen = _coconut_sentinel  #87 (line in Coconut source)
                n = _coconut_sentinel  #87 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("screen" not in _coconut_match_kwargs):  #87 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 3) and (_coconut_match_args[1].startswith("\x1b[")) and (_coconut_match_args[1].endswith("D")):  #87 (line in Coconut source)
                    _coconut_match_set_name_screen = _coconut_match_args[0]  #87 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1][2:-1]  #87 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_2  #87 (line in Coconut source)
                    if not _coconut_match_kwargs:  #87 (line in Coconut source)
                        _coconut_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                screen = _coconut_match_set_name_screen  #87 (line in Coconut source)
                n = _coconut_match_set_name_n  #87 (line in Coconut source)

                return _coconut_tail_call_of(screen._replace)(column=min(screen.column, screen.width - 1) - int(n))  #87 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            if TYPE_CHECKING:  #88 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #88 (line in Coconut source)
                _coconut_match_set_name_screen = _coconut_sentinel  #88 (line in Coconut source)
                screen = _coconut_sentinel  #88 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("screen" not in _coconut_match_kwargs):  #88 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 4) and (_coconut_match_args[1].startswith("\x1b[?5")):  #88 (line in Coconut source)
                    _coconut_match_set_name_screen = _coconut_match_args[0]  #88 (line in Coconut source)
                    if not _coconut_match_kwargs:  #88 (line in Coconut source)
                        _coconut_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)
                screen = _coconut_match_set_name_screen  #88 (line in Coconut source)

                return screen  #88 (line in Coconut source)

        if not _coconut_match_check_0:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #89 (line in Coconut source)
            if TYPE_CHECKING:  #89 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #89 (line in Coconut source)
                _coconut_match_set_name_screen = _coconut_sentinel  #89 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #89 (line in Coconut source)
                screen = _coconut_sentinel  #89 (line in Coconut source)
                c = _coconut_sentinel  #89 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("screen" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("c" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("screen")  #89 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("c")  #89 (line in Coconut source)
                _coconut_match_set_name_screen = _coconut_match_temp_3  #89 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_4  #89 (line in Coconut source)
                if not _coconut_match_kwargs:  #89 (line in Coconut source)
                    _coconut_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)
                screen = _coconut_match_set_name_screen  #89 (line in Coconut source)
                c = _coconut_match_set_name_c  #89 (line in Coconut source)
                if screen.column == screen.width:  #89 (line in Coconut source)

                    return _coconut_tail_call_of(put)(down(screen)._replace(column=0), c)  #89 (line in Coconut source)
                else:  #89 (line in Coconut source)
                    _coconut_match_check_0 = False  #89 (line in Coconut source)

        if not _coconut_match_check_0:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #90 (line in Coconut source)
            if TYPE_CHECKING:  #90 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #90 (line in Coconut source)
                _coconut_match_set_name_screen = _coconut_sentinel  #90 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #90 (line in Coconut source)
                screen = _coconut_sentinel  #90 (line in Coconut source)
                c = _coconut_sentinel  #90 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("screen" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("c" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("screen")  #90 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("c")  #90 (line in Coconut source)
                _coconut_match_set_name_screen = _coconut_match_temp_5  #90 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_6  #90 (line in Coconut source)
                if not _coconut_match_kwargs:  #90 (line in Coconut source)
                    _coconut_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)
                screen = _coconut_match_set_name_screen  #90 (line in Coconut source)
                c = _coconut_match_set_name_c  #90 (line in Coconut source)

                return _coconut_tail_call_of(put)(screen, c)  #90 (line in Coconut source)



        if _coconut_match_check_0 is False:  #75 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def show_item:', _coconut_match_args, _coconut_match_kwargs)  #75 (line in Coconut source)




@_coconut_tco  #93 (line in Coconut source)
def show_all(text: str, width: int=80, screen: _coconut.typing.Optional[Screen]=None) -> Screen:  #93 (line in Coconut source)
    return _coconut_tail_call_of(reduce)(show_item, re.findall(r"\x1b\[[?0-9]*[A-Za-z]|[\s\S]", text), (Screen(width, 24) if screen is None else screen))  #94 (line in Coconut source)


# A session:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(show_all)  #93 (line in Coconut source)


class Session():  #100 (line in Coconut source)
    """Runs an InputT on a new terminal, in another thread, and collects what it shows."""  #101 (line in Coconut source)

    def __init__(self, m: T.Any, prefs: Prefs, settings: Settings, width: int, base: T.Any) -> None:  #103 (line in Coconut source)
        self.main, self.other = pty.openpty()  # NOQA (a session's state)  #104 (line in Coconut source)
        self.resize(width)  #105 (line in Coconut source)
        self.shown = ""  # NOQA (a session's state)  #106 (line in Coconut source)
        self.files = (os.fdopen(self.other, "r", closefd=False), os.fdopen(self.other, "w", closefd=False))  # NOQA (a session's state)  #107 (line in Coconut source)
        self.result = []  # NOQA (a session's state)  #108 (line in Coconut source)
        behavior = useTermHandlesWith("xterm", *self.files)  #109 (line in Coconut source)

        def run() -> None:  #111 (line in Coconut source)
            try:  #112 (line in Coconut source)
                self.result.append(unsafePerformIO(base(runInputTBehaviorWithPrefs(behavior, prefs, settings, m))))  # NOQA (a session's state)  #113 (line in Coconut source)
            except BaseException as err:  #114 (line in Coconut source)
                self.result.append(err)  # NOQA (a session's state)  #115 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #111 (line in Coconut source)


        self.thread = threading.Thread(target=run, daemon=True)  # NOQA (a session's state)  #117 (line in Coconut source)
        self.reader = threading.Thread(target=self.read, daemon=True)  # NOQA (a session's state)  #118 (line in Coconut source)
        self.reader.start()  #119 (line in Coconut source)
        self.thread.start()  #120 (line in Coconut source)


    def resize(self, width: int) -> None:  #122 (line in Coconut source)
        fcntl.ioctl(self.main, termios.TIOCSWINSZ, struct.pack("HHHH", 24, width, 0, 0))  #123 (line in Coconut source)


    @_coconut_tco  #125 (line in Coconut source)
    def read(self) -> None:  #125 (line in Coconut source)
        while True:  #125 (line in Coconut source)
            try:  #126 (line in Coconut source)
                self.shown += os.read(self.main, 4096).decode("utf-8")  # NOQA (a session's state)  #127 (line in Coconut source)
            except OSError:  #128 (line in Coconut source)
                return None  #129 (line in Coconut source)
            _coconut_tre_method_0 = self.read  #130 (line in Coconut source)
            try:  #130 (line in Coconut source)
                _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_0 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #130 (line in Coconut source)
            except (_coconut.NameError, _coconut.AttributeError):  #130 (line in Coconut source)
                _coconut_tre_check_0 = False  #130 (line in Coconut source)
            if _coconut_tre_check_0:  #130 (line in Coconut source)
                continue  #130 (line in Coconut source)
            else:  #130 (line in Coconut source)
                return _coconut_tail_call_of(_coconut_tre_method_0)()  #130 (line in Coconut source)
            return None  #125 (line in Coconut source)

    global _coconut_recursive_func_0  #125 (line in Coconut source)
    _coconut_recursive_func_0 = read  #125 (line in Coconut source)


    def expect(self, text: str) -> None:  #132 (line in Coconut source)
        """Wait until something has been shown."""  #133 (line in Coconut source)
        deadline = time.monotonic() + 10  #134 (line in Coconut source)
        while text not in self.shown and not self.result and time.monotonic() < deadline:  #135 (line in Coconut source)
            time.sleep(0.005)  #136 (line in Coconut source)
        assert text in self.shown, (text, self.shown, self.result)  #137 (line in Coconut source)


    def type(self, text: str) -> None:  #139 (line in Coconut source)
        os.write(self.main, text.encode("utf-8"))  #140 (line in Coconut source)


    def finish(self) -> T.Any:  #142 (line in Coconut source)
        self.thread.join(10)  #143 (line in Coconut source)
        assert self.result, self.shown  #144 (line in Coconut source)
# (closing the terminal is what ends the reader, after it's read everything)
        os.close(self.other)  #146 (line in Coconut source)
        self.reader.join(10)  #147 (line in Coconut source)
        return self.result[0]  #148 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #148 (line in Coconut source)

def session(  #151 (line in Coconut source)
    m: T.Any,  #152 (line in Coconut source)
    prefs: Prefs=defaultPrefs,  #153 (line in Coconut source)
    settings: Settings=Settings(noCompletion),  #154 (line in Coconut source)
    width: int=80,  #155 (line in Coconut source)
    base: T.Any=ident,  #156 (line in Coconut source)
    ) -> Session:  #157 (line in Coconut source)
    return Session(m, prefs, settings, width, base)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(session)  #151 (line in Coconut source)


def typed(  #160 (line in Coconut source)
    text: str, history: _coconut.typing.Iterable[str]=(), prefs: Prefs=defaultPrefs, complete: T.Any=noCompletion, width: int=80,  #161 (line in Coconut source)
    ) -> (_coconut.typing.Tuple[T.Any, Screen]):  #162 (line in Coconut source)
    """The line that comes from typing something, and what's on the screen when it's done."""  #163 (line in Coconut source)

    @do  #165 (line in Coconut source)
    async def ask() -> InputT[IO, T.Any]:  #166 (line in Coconut source)
        await mapM_(lambda line: modifyHistory(_coconut_partial(addHistory, line)), list(history))  #167 (line in Coconut source)
        return getInputLine("> ")  #168 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ask, None, lambda: {"InputT": lambda: InputT, "IO": lambda: IO, "T": lambda: T})  #165 (line in Coconut source)


    running = session(ask(), prefs, Settings(complete), width)  #170 (line in Coconut source)
    running.expect("> ")  #171 (line in Coconut source)
    running.type(text)  #172 (line in Coconut source)
    line = running.finish()  #173 (line in Coconut source)
    return (line, show_all(running.shown.replace("\r\n", "\n\r"), width))  #174 (line in Coconut source)


# (control-] is for escape, which, with a key right after it, is meta and that key)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(typed)  #160 (line in Coconut source)


vi = defaultPrefs._replace(editMode=Vi(), customBindings=frozendict({ctrlChar("]"): (simpleChar("\x1b"),)}))  #178 (line in Coconut source)


def lines_typed(cases: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])], history: _coconut.typing.Iterable[str]=(), prefs: Prefs=defaultPrefs) -> T.List[(_coconut.typing.Tuple[str, T.Any])]:  #181 (line in Coconut source)
    """The cases that go wrong, each with what's typed in them, and the line that it should make."""  #182 (line in Coconut source)
    return (lambda results: [  #183 (line in Coconut source)
        result for result, (_, line) in zip(results, cases) if result[1] != Just(line)])(  #184 (line in Coconut source)
        [(keys, typed(keys + "\n", history, prefs)[0]) for keys, _ in cases])  #183 (line in Coconut source)


# Tests:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lines_typed)  #181 (line in Coconut source)


def test_emacs() -> None:  #191 (line in Coconut source)
    assert lines_typed([  #192 (line in Coconut source)
        ("hello", "hello"),  #193 (line in Coconut source)
        ("hello\x7f\x7fp", "help"),  #194 (line in Coconut source)
        ("world\x01hello \x05!", "hello world!"),  #195 (line in Coconut source)
        ("ac\x1b[Db", "abc"),  #196 (line in Coconut source)
        ("ac\x1bODb", "abc"),  #197 (line in Coconut source)
        ("bc\x1b[Ha\x1b[Fd", "abcd"),  #198 (line in Coconut source)
        ("abc\x02\x02\x04", "ac"),  #199 (line in Coconut source)
        ("one two\x1bbzero ", "one zero two"),  #200 (line in Coconut source)
        ("one two\x01\x1bf,", "one, two"),  #201 (line in Coconut source)
        ("one two\x1b[1;5D\x0b", "one "),  #202 (line in Coconut source)
        ("one two\x17", "one "),  #203 (line in Coconut source)
        ("one two\x15", ""),  #204 (line in Coconut source)
        ("one two\x17\x19\x19", "one twotwo"),  #205 (line in Coconut source)
        ("one two\x17three\x17\x19", "one three"),  #206 (line in Coconut source)
        ("one two\x17three\x17\x19\x1by", "one two"),  #207 (line in Coconut source)
        ("ab\x14", "ba"),  #208 (line in Coconut source)
        ("one two\x01\x1bu", "ONE two"),  #209 (line in Coconut source)
        ("one two\x01\x1bc\x1bc", "One Two"),  #210 (line in Coconut source)
        ("one two\x17\x1f", "one two"),  #211 (line in Coconut source)
        ("one two\x1b\x7f", "one "),  #212 (line in Coconut source)
        ("one two\x01\x1bd", " two"),  #213 (line in Coconut source)
        ("e\u0301a\x7f\x7f", ""),  #214 (line in Coconut source)
        ("日本語\x02\x7f", "日語")  #215 (line in Coconut source)
        ]) == []  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_emacs)  #191 (line in Coconut source)


def test_end() -> None:  #219 (line in Coconut source)
    assert typed("\x04")[0] == Nothing()  #220 (line in Coconut source)
    assert typed("a\x02\x04\x04\n")[0] == Just("")  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_end)  #219 (line in Coconut source)


def test_history() -> None:  #224 (line in Coconut source)
    history = ["git log", "ls", "git commit"]  #225 (line in Coconut source)
    assert lines_typed([  #226 (line in Coconut source)
        ("\x1b[A", "git commit"),  #227 (line in Coconut source)
        ("\x10\x10", "ls"),  #228 (line in Coconut source)
        ("\x10\x10\x0e", "git commit"),  #229 (line in Coconut source)
        ("new\x10\x0e", "new"),  #230 (line in Coconut source)
        ("\x1b<", "git log"),  #231 (line in Coconut source)
        ("draft\x1b<\x1b>", "draft"),  #232 (line in Coconut source)
        ("\x12log\x05 -p", "git log -p"),  #233 (line in Coconut source)
        ("\x12git\x12\x05", "git log"),  #234 (line in Coconut source)
        ("\x12git\x12\x13\x05", "git commit"),  #235 (line in Coconut source)
        ("git\x1bk\x1bk", "git log")],  #236 (line in Coconut source)
        history) == []  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_history)  #224 (line in Coconut source)


def test_vi() -> None:  #240 (line in Coconut source)
    assert lines_typed([  #241 (line in Coconut source)
        ("hello\x1d0iO \x1dA!", "O hello!"),  #242 (line in Coconut source)
        ("one two three\x1dbbx", "one wo three"),  #243 (line in Coconut source)
        ("one two three\x1d0dw", "two three"),  #244 (line in Coconut source)
        ("one two three\x1d02dw", "three"),  #245 (line in Coconut source)
        ("one two three\x1d0d2w", "three"),  #246 (line in Coconut source)
        ("one two three\x1d0dw.", "three"),  #247 (line in Coconut source)
        ("one two three\x1d0wcwTWO\x1dA.", "one TWO three."),  #248 (line in Coconut source)
        ("one two\x1dddp", "one two"),  #249 (line in Coconut source)
        ("one two\x1dcchi", "hi"),  #250 (line in Coconut source)
        ("one two\x1d0yw$p", "one twoone "),  #251 (line in Coconut source)
        ("abc\x1drx", "abx"),  #252 (line in Coconut source)
        ("abc\x1d0Rxy", "xyc"),  #253 (line in Coconut source)
        ("abc\x1d0~~", "ABc"),  #254 (line in Coconut source)
        ("abc\x1d3X", "c"),  #255 (line in Coconut source)
        ("f(a, b)\x1d0f(%x", "f(a, b"),  #256 (line in Coconut source)
        ("f(a, b)c\x1d0f(d%", "fc"),  #257 (line in Coconut source)
        ("a,b,c\x1d0f,;x", "a,bc"),  #258 (line in Coconut source)
        ("a,b,c\x1d0dt,", ",b,c"),  #259 (line in Coconut source)
        ("a,b,c\x1d0df,", "b,c"),  #260 (line in Coconut source)
        ("abc\x1dxxu", "ab"),  #261 (line in Coconut source)
        ("abc\x1dxxuu\x12", "ab"),  #262 (line in Coconut source)
        ("abc\x1dS", ""),  #263 (line in Coconut source)
        ("one two\x1d0C1", "1"),  #264 (line in Coconut source)
        ("ab\x1d0D", ""),  #265 (line in Coconut source)
        ("ab\x1d0sx", "xb"),  #266 (line in Coconut source)
        ("a b\x1d0ea.", "a b."),  #267 (line in Coconut source)
        ("  ab\x1d^x", "  b")],  #268 (line in Coconut source)
        prefs=vi) == []  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_vi)  #240 (line in Coconut source)


def test_vi_history() -> None:  #272 (line in Coconut source)
    assert lines_typed([  #273 (line in Coconut source)
        ("\x1dk", "git commit"),  #274 (line in Coconut source)
        ("\x1dkkj", "git commit"),  #275 (line in Coconut source)
        ("\x1d/log\nA -p", "git log -p"),  #276 (line in Coconut source)
        ("\x1d/git\nn", "git log"),  #277 (line in Coconut source)
        ("\x1d/git\nnN", "git commit")],  #278 (line in Coconut source)
        ["git log", "ls", "git commit"], vi) == []  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_vi_history)  #272 (line in Coconut source)


def test_insert_again() -> None:  #282 (line in Coconut source)
# (. repeats what was typed last)
    assert typed("ab\x1d0ixy\x1d.\n", prefs=vi)[0] == Just("xxyyab")  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_insert_again)  #282 (line in Coconut source)


names = ["alpha", "alphabet", "beta"]  #287 (line in Coconut source)


@_coconut_tco  #290 (line in Coconut source)
def complete_name(word: str) -> T.Any:  #290 (line in Coconut source)
    return _coconut_tail_call_of(pure)([simpleCompletion(name) for name in names if name.startswith(word)])  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(complete_name)  #290 (line in Coconut source)


def test_completion() -> None:  #293 (line in Coconut source)
    complete = completeWord(Nothing(), " ", complete_name)  #294 (line in Coconut source)
    line, screen = typed("b\tand al\t\t\x7f!\n", complete=complete)  #295 (line in Coconut source)
    assert line == Just("beta and alph!")  #296 (line in Coconut source)
    assert screen.rows == ("> beta and alpha", "alpha     alphabet", "> beta and alph!", "")  #297 (line in Coconut source)
    menu = defaultPrefs._replace(completionType=MenuCompletion())  #298 (line in Coconut source)
    assert [typed(f"al{tabs}\n", complete=complete, prefs=menu)[0] for tabs in ("\t", "\t\t", "\t\t\t", "\t\t\t\t")] == [  #299 (line in Coconut source)
        Just("alpha "), Just("alphabet "), Just("al"), Just("alpha ")]  #300 (line in Coconut source)
    assert (  #302 (line in Coconut source)
        typed("x\t\n", complete=fallbackCompletion(complete, lambda line: pure((line[0], [Completion("!", "!", False),]))))[  #303 (line in Coconut source)
            0]  #304 (line in Coconut source)
        == Just("x!"))  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_completion)  #293 (line in Coconut source)


def test_paging() -> None:  #310 (line in Coconut source)
    many = Settings(completeWord(Nothing(), " ", lambda _: pure([simpleCompletion(f"{c}" * 30) for c in "abcdefg"])))  #311 (line in Coconut source)
    prefs = defaultPrefs._replace(completionPromptLimit=Just(5))  #312 (line in Coconut source)
    running = session(getInputLine("> "), prefs, many, 40)  #313 (line in Coconut source)
    running.type("\t")  #314 (line in Coconut source)
    running.expect("Display all 7 possibilities? (y or n)")  #315 (line in Coconut source)
    running.type("y")  #316 (line in Coconut source)
    running.expect("g" * 30)  #317 (line in Coconut source)
    running.type("ok\n")  #318 (line in Coconut source)
    assert running.finish() == Just("ok")  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_paging)  #310 (line in Coconut source)


def test_completing_files(tmp_path) -> None:  #322 (line in Coconut source)
    (tmp_path / "some file.txt").write_text("")  #323 (line in Coconut source)
    (tmp_path / "folder").mkdir()  #324 (line in Coconut source)
    keys = [f"{tmp_path}/so\t\n", f"{tmp_path}/fo\t\n", f"\"{tmp_path}/so\t\n"]  #325 (line in Coconut source)
    assert [typed(key, complete=completeFilename)[0] for key in keys] == [  #326 (line in Coconut source)
        Just(f"{tmp_path}/some\\ file.txt "),  #327 (line in Coconut source)
        Just(f"{tmp_path}/folder/"),  #328 (line in Coconut source)
        Just(f"\"{tmp_path}/some file.txt\" ")]  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_completing_files)  #322 (line in Coconut source)


def test_drawing() -> None:  #333 (line in Coconut source)
# typing, moving, and deleting, in a terminal that's narrower than the line:
    line, screen = typed("abcdefghijklmnop\x02\x02\x02\x02\x02\x02\x02\x02\x7f\x7f-\n", width=8)  #335 (line in Coconut source)
    assert line == Just("abcdef-ijklmnop")  #336 (line in Coconut source)
    assert screen.rows == ("> abcdef", "-ijklmno", "p", "")  #337 (line in Coconut source)
# for all lines and cursors, one in place of another shows what it would on an empty screen:
    lines = [  #339 (line in Coconut source)
        (tuple(text[:i]), tuple(text[i:]))  #340 (line in Coconut source)
        for text in ("", "a", "abc", "abcd", "abcde", "abcdefgh", "abXdefghijkl") for i in range(0, len(text) + 1, 2)]  #341 (line in Coconut source)
    @_coconut_tco  #343 (line in Coconut source)
    def drawn(screen: Screen, old: T.Any, new: T.Any) -> Screen:  #343 (line in Coconut source)
        return _coconut_tail_call_of(show_all)(drawLineDiff(4, old, new), 4, screen)  #343 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn, None, lambda: {"Screen": lambda: Screen, "T": lambda: T})  #343 (line in Coconut source)


    def seen(screen: Screen) -> T.Any:  #344 (line in Coconut source)
        return ("\n".join((row.rstrip() for row in screen.rows)).rstrip(), screen.row, screen.column)  #345 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(seen, None, lambda: {"Screen": lambda: Screen, "T": lambda: T})  #344 (line in Coconut source)


    empty_ = Screen(4, 24)  #347 (line in Coconut source)
    assert [  #348 (line in Coconut source)
        (old, new) for old in lines for new in lines  #349 (line in Coconut source)
        if seen(drawn(drawn(empty_, ((), ()), old), old, new)) != seen(drawn(empty_, ((), ()), new))  #350 (line in Coconut source)
        ] == []  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_drawing)  #333 (line in Coconut source)


def test_wide_characters() -> None:  #354 (line in Coconut source)
    assert [graphemeWidth(x) for x in ("a", "日", "e\u0301", "\x1b[1m")] == [1, 2, 1, 0]  #355 (line in Coconut source)
    assert stringToGraphemes("ae\u0301\x1b[1m\x02b") == ("a", "e\u0301", "\x1b[1m", "b")  #356 (line in Coconut source)
# one that doesn't fit at the end of a row goes on the next:
    assert drawLineDiff(4, (("a", "b", "c"), ()), (("a", "b", "c", "日"), ())) == "日"  #358 (line in Coconut source)
    assert drawLineDiff(4, (("a", "b", "c", "日"), ()), (("a", "b", "c"), ("日",))) == "\r\x1b[1A\x1b[3C"  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_wide_characters)  #354 (line in Coconut source)


def test_several_lines() -> None:  #362 (line in Coconut source)
    @do  #363 (line in Coconut source)
    async def ask() -> InputT[IO, T.Any]:  #364 (line in Coconut source)
        first = await getInputLine("first\nname? ")  #365 (line in Coconut source)
        initial = await getInputLineWithInitial("again? ", ("left ", "right"))  #366 (line in Coconut source)
        char = await getInputChar("char? ")  #367 (line in Coconut source)
        await waitForAnyKey("key? ")  #368 (line in Coconut source)
        password = await getPassword(Just("*"), "password? ")  #369 (line in Coconut source)
        terminal = await haveTerminalUI  #370 (line in Coconut source)
        await outputStrLn("done")  #371 (line in Coconut source)
        history = await getHistory  #372 (line in Coconut source)
        return pure((first, initial, char, password, terminal, historyLines(history)))  #373 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ask, None, lambda: {"InputT": lambda: InputT, "IO": lambda: IO, "T": lambda: T})  #363 (line in Coconut source)


    running = session(ask())  #375 (line in Coconut source)
    running.expect("name? ")  #376 (line in Coconut source)
# (keys that are typed early are kept for later)
    running.type("Ada\n-\ny.secrex\x7ft\n")  #378 (line in Coconut source)
    assert running.finish() == (  #379 (line in Coconut source)
        Just("Ada"), Just("left -right"), Just("y"), Just("secret"), True, ["left -right", "Ada"])  #380 (line in Coconut source)
    assert "password? ******" in show_all(running.shown).rows  #382 (line in Coconut source)
    assert "secret" not in running.shown, _coconut_assert_msg('"secret" not in running.shown', 'running.shown', running.shown)  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_several_lines)  #362 (line in Coconut source)


def test_transformer() -> None:  #386 (line in Coconut source)
    @do  #387 (line in Coconut source)
    async def total() -> InputT[T.Any, Unit]:  #388 (line in Coconut source)
        line = await getInputLine("+ ")  #389 (line in Coconut source)
        _coconut_case_match_to_0 = line  #390 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #391 (line in Coconut source)
        if TYPE_CHECKING:  #391 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #391 (line in Coconut source)
            n = _coconut_sentinel  #391 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #391 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #391 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #391 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_7[0]  #391 (line in Coconut source)
                _coconut_case_match_check_0 = True  #391 (line in Coconut source)
        if _coconut_case_match_check_0:  #391 (line in Coconut source)
            n = _coconut_match_set_name_n  #391 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #391 (line in Coconut source)
            await lift(modifyState(_coconut_complex_partial(_coconut.operator.add, {1: int(n)}, 2, ())))  #392 (line in Coconut source)
            return total()  #393 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #394 (line in Coconut source)
            return pure(())  #395 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(total, None, lambda: {"InputT": lambda: InputT, "T": lambda: T, "Unit": lambda: Unit})  #387 (line in Coconut source)


    running = session(total(), base=(lambda m: execStateT(m, 0)))  #397 (line in Coconut source)
    running.expect("+ ")  #398 (line in Coconut source)
    running.type("1\n2\n39\n\x04")  #399 (line in Coconut source)
    assert running.finish() == 42  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_transformer)  #386 (line in Coconut source)


def test_external_print() -> None:  #403 (line in Coconut source)
    @do  #404 (line in Coconut source)
    async def ask() -> InputT[IO, T.Any]:  #405 (line in Coconut source)
        tell = await getExternalPrint  #406 (line in Coconut source)
        await liftIO(forkIO(tell("news")))  #407 (line in Coconut source)
        return getInputLine("> ")  #408 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ask, None, lambda: {"InputT": lambda: InputT, "IO": lambda: IO, "T": lambda: T})  #404 (line in Coconut source)


    running = session(ask())  #410 (line in Coconut source)
    running.expect("news")  #411 (line in Coconut source)
    running.type("ok\n")  #412 (line in Coconut source)
    assert running.finish() == Just("ok")  #413 (line in Coconut source)
    assert show_all(running.shown.replace("\r\n", "\n\r")).rows == ("news", "> ok", "")  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_external_print)  #403 (line in Coconut source)


def test_waiting(monkeypatch: pytest.MonkeyPatch) -> None:  #417 (line in Coconut source)
# (however long it takes, waiting for a key doesn't use the stack)
    asked = IORef(0)  #419 (line in Coconut source)

    @_coconut_tco  #421 (line in Coconut source)
    def ready(self: Terminal, timeout: _coconut.typing.Optional[float]) -> T.List[int]:  #421 (line in Coconut source)
        unsafePerformIO(modifyIORef(asked, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))  #422 (line in Coconut source)
        if unsafePerformIO(readIORef(asked)) > 5000:  #423 (line in Coconut source)
            return _coconut_tail_call_of(original)(self, timeout)  #423 (line in Coconut source)
        return []  #423 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ready, None, lambda: {"Terminal": lambda: Terminal, "_coconut": lambda: _coconut, "float": lambda: float, "T": lambda: T, "int": lambda: int})  #421 (line in Coconut source)


    original = Terminal._ready  #425 (line in Coconut source)
    monkeypatch.setattr(Terminal, "_ready", ready)  #426 (line in Coconut source)
    assert typed("ok\n")[0] == Just("ok")  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_waiting)  #417 (line in Coconut source)


def test_unhandled() -> None:  #430 (line in Coconut source)
# the terminal is as it was, even if there's an exception
    @_coconut_tco  #432 (line in Coconut source)
    def failing(line: T.Any) -> T.Any:  #432 (line in Coconut source)
        return _coconut_tail_call_of(liftIO)(ioError(userError("oops")))  #432 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(failing, None, lambda: {"T": lambda: T})  #432 (line in Coconut source)


    running = session(getInputLine("> "), settings=Settings(failing))  #433 (line in Coconut source)
    before = termios.tcgetattr(running.main)  #434 (line in Coconut source)
    running.expect("> ")  #435 (line in Coconut source)
    assert termios.tcgetattr(running.main)[3] != before[3] or not before[3] & termios.ICANON  #436 (line in Coconut source)
    running.type("a\t")  #437 (line in Coconut source)
    assert (isinstance)(running.finish(), OSError)  #438 (line in Coconut source)
    assert termios.tcgetattr(running.main)[3] & termios.ICANON  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_unhandled)  #430 (line in Coconut source)


def test_files(tmp_path) -> None:  #442 (line in Coconut source)
    @do  #443 (line in Coconut source)
    async def ask() -> InputT[IO, T.Any]:  #444 (line in Coconut source)
        char = await getInputChar("")  #445 (line in Coconut source)
        first = await getInputLine("")  #446 (line in Coconut source)
        password = await getPassword(Nothing(), "")  #447 (line in Coconut source)
        anything = await waitForAnyKey("")  #448 (line in Coconut source)
        rest = await getInputLine("")  #449 (line in Coconut source)
        end = await getInputLine("")  #450 (line in Coconut source)
        terminal = await haveTerminalUI  #451 (line in Coconut source)
        return pure((char, first, password, anything, rest, end, terminal))  #452 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ask, None, lambda: {"InputT": lambda: InputT, "IO": lambda: IO, "T": lambda: T})  #443 (line in Coconut source)


    text = "\tc\nline one\nsecret\nxyz"  #454 (line in Coconut source)
    expected = (Just("c"), Just("line one"), Just("secret"), True, Just("yz"), Nothing(), False)  #455 (line in Coconut source)
    path = tmp_path / "input"  #456 (line in Coconut source)
    path.write_text(text)  #457 (line in Coconut source)
    assert unsafePerformIO(runInputTBehavior(useFile(str(path)), defaultSettings, ask())) == expected  #458 (line in Coconut source)
    assert unsafePerformIO(runInputTBehavior(useFileHandle(io.StringIO(text)), defaultSettings, ask())) == expected  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_files)  #442 (line in Coconut source)


def test_history_file(tmp_path) -> None:  #462 (line in Coconut source)
    path = str(tmp_path / "history")  #463 (line in Coconut source)
    settings = Settings(noCompletion, Just(path))  #464 (line in Coconut source)

    def enter(line: str) -> None:  #466 (line in Coconut source)
        running = session(getInputLine("> "), settings=settings)  #467 (line in Coconut source)
        running.type(line + "\n")  #468 (line in Coconut source)
        running.finish()  #469 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(enter, None, lambda: {"str": lambda: str})  #466 (line in Coconut source)


    enter("one")  #471 (line in Coconut source)
    enter("two")  #472 (line in Coconut source)
    enter("  ")  #473 (line in Coconut source)
    assert historyLines(unsafePerformIO(readHistory(path))) == ["two", "one"]  #474 (line in Coconut source)
    assert historyLines(unsafePerformIO(readHistory(path + "?"))) == []  #475 (line in Coconut source)
    kept = (  #476 (line in Coconut source)
        (addHistory)("c",  #480 (line in Coconut source)
        (addHistory)("b",  #479 (line in Coconut source)
        (addHistory)("a",  #478 (line in Coconut source)
        stifleHistory(Just(2), emptyHistory)))))  #477 (line in Coconut source)
    assert historyLines(kept) == ["c", "b"]  #482 (line in Coconut source)
    assert historyLines(addHistoryUnlessConsecutiveDupe("c", kept)) == ["c", "b"]  #483 (line in Coconut source)
    assert historyLines(addHistoryRemovingAllDupes("b", kept)) == ["b", "c"]  #484 (line in Coconut source)
    unsafePerformIO(writeHistory(path, kept))  #485 (line in Coconut source)
    assert (tmp_path / "history").read_text() == "c\nb\n"  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_history_file)  #462 (line in Coconut source)


def test_preferences(tmp_path) -> None:  #489 (line in Coconut source)
    path = tmp_path / ".haskeline"  #490 (line in Coconut source)
    path.write_text("""
        editMode: Vi
        completionType: MenuCompletion
        maxhistorysize: Just 5
        historyDuplicates: IgnoreAll
        bellStyle: VisualBell
        completionPaging: False
        nonsense: 5
        editMode: Nano
        bind: ctrl-o up return
        keyseq: xterm "\\\\ESC[9;5D" ctrl-left
        keyseq: "\\\\ESC[1;9D" meta-left
    """.replace("\\\\", "\\"))  #503 (line in Coconut source)
    prefs = unsafePerformIO(readPrefs(str(path)))  #504 (line in Coconut source)
    assert prefs == defaultPrefs._replace(  #505 (line in Coconut source)
        editMode=Vi(), completionType=MenuCompletion(), maxHistorySize=Just(5), historyDuplicates=IgnoreAll(),  #506 (line in Coconut source)
        bellStyle=VisualBell(), completionPaging=False,  #507 (line in Coconut source)
        customBindings=frozendict({ctrlChar("o"): (fromJust(parseKey("up")), simpleChar("\n"))}),  #508 (line in Coconut source)
        customKeySequences=(  #509 (line in Coconut source)
            (Nothing(), "\x1b[1;9D", metaKey(simpleKey(LeftKey()))),  #510 (line in Coconut source)
            (Just("xterm"), "\x1b[9;5D", ctrlKey(simpleKey(LeftKey())))))  #511 (line in Coconut source)
    assert unsafePerformIO(readPrefs(str(path) + "?")) == defaultPrefs  #514 (line in Coconut source)
# a key that stands for others:
    assert typed("\x0f", ["again",], defaultPrefs._replace(customBindings=prefs.customBindings))[0] == Just("again")  #516 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_preferences)  #489 (line in Coconut source)


def test_duplicates() -> None:  #519 (line in Coconut source)
    @do  #520 (line in Coconut source)
    async def ask() -> InputT[IO, T.Any]:  #521 (line in Coconut source)
        await mapM_(lambda _: getInputLine("> "), range(4))  #522 (line in Coconut source)
        history = await getHistory  #523 (line in Coconut source)
        return pure(historyLines(history))  #524 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ask, None, lambda: {"InputT": lambda: InputT, "IO": lambda: IO, "T": lambda: T})  #520 (line in Coconut source)


    @_coconut_tco  #526 (line in Coconut source)
    def kept(prefs: Prefs) -> T.Any:  #526 (line in Coconut source)
        running = session(ask(), prefs)  #527 (line in Coconut source)
        running.expect("> ")  #528 (line in Coconut source)
        running.type("a\nb\nb\na\n")  #529 (line in Coconut source)
        return _coconut_tail_call_of(running.finish)()  #530 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(kept, None, lambda: {"Prefs": lambda: Prefs, "T": lambda: T})  #526 (line in Coconut source)


    assert kept(defaultPrefs) == ["a", "b", "b", "a"]  #532 (line in Coconut source)
    assert kept(defaultPrefs._replace(historyDuplicates=IgnoreConsecutive())) == ["a", "b", "a"]  #533 (line in Coconut source)
    assert kept(defaultPrefs._replace(historyDuplicates=IgnoreAll())) == ["a", "b"]  #534 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_duplicates)  #519 (line in Coconut source)


def test_keys() -> None:  #537 (line in Coconut source)
    names_ = ["a", "ctrl-a", "meta-x", "shift-a", "ctrl-left", "f12", "Backspace", "ctrl-meta-a", "", "nope", "meta-"]  #538 (line in Coconut source)
    assert [parseKey(name) for name in names_] == [  #539 (line in Coconut source)
        Just(simpleChar("a")), Just(ctrlChar("a")), Just(metaChar("x")), Just(simpleChar("A")),  #540 (line in Coconut source)
        Just(ctrlKey(simpleKey(LeftKey()))), Just(simpleKey(FunKey(12))), Just(simpleKey(Backspace())),  #541 (line in Coconut source)
        Just(metaKey(ctrlChar("a"))), Nothing(), Nothing(), Nothing()]  #542 (line in Coconut source)
    assert [show(key) for key in (ctrlChar("a"), metaChar("b"), simpleKey(LeftKey()), simpleChar("\n"), simpleKey(FunKey(3)))] == [  #544 (line in Coconut source)
        "ctrl-a", "meta-b", "Left", "Return", "f3"]  #545 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_keys)  #537 (line in Coconut source)


def test_interrupt() -> None:  #549 (line in Coconut source)
    @do  #550 (line in Coconut source)
    async def ask() -> InputT[IO, T.Any]:  #551 (line in Coconut source)
        await liftIO(IO(lambda: signal.raise_signal(signal.SIGINT)))  #552 (line in Coconut source)
        return getInputLine("")  #553 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ask, None, lambda: {"InputT": lambda: InputT, "IO": lambda: IO, "T": lambda: T})  #550 (line in Coconut source)


    m = handleInterrupt(pure("interrupted"), withInterrupt(ask()))  #555 (line in Coconut source)
    before = signal.getsignal(signal.SIGINT)  #556 (line in Coconut source)
    assert unsafePerformIO(runInputTBehavior(useFileHandle(io.StringIO("line")), defaultSettings, m)) == "interrupted"  #557 (line in Coconut source)
    assert signal.getsignal(signal.SIGINT) is before  #558 (line in Coconut source)
# it's an exception like any other otherwise:
    assert (isinstance)(raised(lambda: unsafePerformIO(  #560 (line in Coconut source)
        runInputTBehavior(useFileHandle(io.StringIO("line")), defaultSettings, withInterrupt(ask())))),  #561 (line in Coconut source)
        Interrupt)  #562 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_interrupt)  #549 (line in Coconut source)


def test_from_io(monkeypatch) -> None:  #565 (line in Coconut source)
    monkeypatch.setattr("sys.stdin", io.StringIO("Ada\nLovelace\n"))  #566 (line in Coconut source)

    @do  #568 (line in Coconut source)
    async def names_() -> IO[T.Any]:  #569 (line in Coconut source)
        inputs = await initializeInput(defaultSettings)  #570 (line in Coconut source)
        first = await queryInput(inputs, getInputLine(""))  #571 (line in Coconut source)
        last = await queryInput(inputs, getInputLine(""))  #572 (line in Coconut source)
        await closeInput(inputs)  #573 (line in Coconut source)
        others = await initializeInput(defaultSettings)  #574 (line in Coconut source)
        await cancelInput(others)  #575 (line in Coconut source)
        return pure((first, last))  #576 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(names_, None, lambda: {"IO": lambda: IO, "T": lambda: T})  #568 (line in Coconut source)


    assert unsafePerformIO(names_()) == (Just("Ada"), Just("Lovelace"))  #578 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_from_io)  #565 (line in Coconut source)


def test_from_stdin(monkeypatch) -> None:  #581 (line in Coconut source)
    monkeypatch.setattr("sys.stdin", io.StringIO("Ada\n"))  #582 (line in Coconut source)
    assert unsafePerformIO(runInputT(defaultSettings, getInputLine(""))) == Just("Ada")  #583 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_from_stdin)  #581 (line in Coconut source)
