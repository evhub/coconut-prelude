#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x96d3f556

# Compiled with Coconut version 3.4.0-post_dev120
# This file was compiled from ../../prelude-source/tests/test_haskeline.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for System.Console.Haskeline, on a pseudo-terminal and a small emulator of a screen."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev120', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

import pytest  #11 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (everything in the Prelude)  #13 (line in Coconut source)
from prelude import *  # NOQA (everything in the Prelude)  #13 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (everything in the Prelude)  #13 (line in Coconut source)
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
from prelude.System.Console.Haskeline.History import addHistory  #54 (line in Coconut source)
from prelude.System.Console.Haskeline.History import addHistoryRemovingAllDupes  #54 (line in Coconut source)
from prelude.System.Console.Haskeline.History import addHistoryUnlessConsecutiveDupe  #54 (line in Coconut source)
from prelude.System.Console.Haskeline.History import emptyHistory  #54 (line in Coconut source)
from prelude.System.Console.Haskeline.History import historyLines  #54 (line in Coconut source)
from prelude.System.Console.Haskeline.History import readHistory  #54 (line in Coconut source)
from prelude.System.Console.Haskeline.History import stifleHistory  #54 (line in Coconut source)
from prelude.System.Console.Haskeline.History import writeHistory  #54 (line in Coconut source)
from prelude.System.Console.Haskeline.IO import cancelInput  #63 (line in Coconut source)
from prelude.System.Console.Haskeline.IO import closeInput  #63 (line in Coconut source)
from prelude.System.Console.Haskeline.IO import initializeInput  #63 (line in Coconut source)
from prelude.System.Console.Haskeline.IO import queryInput  #63 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import Backspace  #69 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import FunKey  #69 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import LeftKey  #69 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import ctrlChar  #69 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import ctrlKey  #69 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import metaChar  #69 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import metaKey  #69 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import parseKey  #69 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import simpleChar  #69 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import simpleKey  #69 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import graphemeWidth  #81 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import stringToGraphemes  #81 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import IgnoreAll  #82 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import IgnoreConsecutive  #82 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import MenuCompletion  #82 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import Vi  #82 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import VisualBell  #82 (line in Coconut source)
from prelude.System.Console.Haskeline.Term import Terminal  #85 (line in Coconut source)
from prelude.System.Console.Haskeline.Term import drawLineDiff  #85 (line in Coconut source)
from prelude.tests.helpers import raised  #86 (line in Coconut source)

termios = pytest.importorskip("termios")  #88 (line in Coconut source)
import fcntl  #89 (line in Coconut source)
import pty  #90 (line in Coconut source)
import struct  #91 (line in Coconut source)


# A screen:


class Screen(_coconut.NamedTuple("Screen", [("width", 'int'), ("height", 'int'), ("rows", 'T.Tuple[str, ...]'), ("row", 'int'), ("column", 'int')])):  #97 (line in Coconut source)
    """What a terminal shows, and where its cursor is (column == width if it's about to wrap)."""  #104 (line in Coconut source)


    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ('width', 'height', 'rows', 'row', 'column')  #97 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        width: int  #97 (line in Coconut source)
        height: int  #97 (line in Coconut source)
        rows: T.Tuple[str, ...]  #97 (line in Coconut source)
        row: int  #97 (line in Coconut source)
        column: int  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (width, height, rows, row, column,) = _coconut.data_field_getters(5)  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)
    def __new__(cls,  #97 (line in Coconut source)
        width: int,  #98 (line in Coconut source)
        height: int,  #99 (line in Coconut source)
        rows: T.Tuple[str, ...]=("",),  #100 (line in Coconut source)
        row: int=0,  #101 (line in Coconut source)
        column: int=0):  #102 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (width, height, rows, row, column))  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1], 4: __new__.__defaults__[2]}  #97 (line in Coconut source)
        _field_defaults = {"rows": __new__.__defaults__[0], "row": __new__.__defaults__[1], "column": __new__.__defaults__[2]}  #97 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('width', 'height', 'rows', 'row', 'column'))  #97 (line in Coconut source)

@_coconut_tco  #107 (line in Coconut source)
def put(screen: Screen, text: str) -> Screen:  #107 (line in Coconut source)
    return _coconut_tail_call_of(screen._replace)(rows=tuple(  #108 (line in Coconut source)
        (line.ljust(screen.column)[:screen.column] + text + line[  #109 (line in Coconut source)
            screen.column + len(text):  #110 (line in Coconut source)
        ] if i == screen.row else line  #111 (line in Coconut source)
        for i, line in enumerate(screen.rows)))  #112 (line in Coconut source)
        , column=screen.column + len(text))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(put)  #107 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def down(screen: Screen) -> Screen:  #116 (line in Coconut source)
    return _coconut_tail_call_of(screen._replace)(  #117 (line in Coconut source)
        rows=(*screen.rows, "") if screen.row + 1 == len(screen.rows) else screen.rows,  #118 (line in Coconut source)
        row=screen.row + 1)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(down)  #116 (line in Coconut source)


if TYPE_CHECKING:  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    def show_item(screen: Screen, item: str) -> Screen:  #123 (line in Coconut source)

        if item == "\r":  #125 (line in Coconut source)
            return screen._replace(column=0)  #125 (line in Coconut source)
        if item == "\n":  #126 (line in Coconut source)
            return down(screen)  #126 (line in Coconut source)
        if item == "\a":  #127 (line in Coconut source)
            return screen  #127 (line in Coconut source)
        if item == "\x1b[H":  #128 (line in Coconut source)
            return screen._replace(row=0, column=0)  #128 (line in Coconut source)
        if item == "\x1b[2J":  #129 (line in Coconut source)
            return screen._replace(rows=("",) * (screen.row + 1))  #129 (line in Coconut source)
        if item == "\x1b[J":  #130 (line in Coconut source)
            return screen._replace(  #130 (line in Coconut source)
                rows=(*screen.rows[:screen.row], screen.rows[screen.row][:screen.column]))  #131 (line in Coconut source)
        _coconut_case_item_0 = item  #133 (line in Coconut source)
        if _coconut.bool():  #133 (line in Coconut source)
            _coconut_case_n_0 = _coconut_sentinel  #133 (line in Coconut source)
            return screen._replace(row=screen.row - int(_coconut_case_n_0))  #133 (line in Coconut source)
        _coconut_case_item_1 = item  #134 (line in Coconut source)
        if _coconut.bool():  #134 (line in Coconut source)
            _coconut_case_n_1 = _coconut_sentinel  #134 (line in Coconut source)
            return screen._replace(  #134 (line in Coconut source)
                column=min(screen.column + int(_coconut_case_n_1), screen.width - 1))  #135 (line in Coconut source)
        _coconut_case_item_2 = item  #137 (line in Coconut source)
        if _coconut.bool():  #137 (line in Coconut source)
            _coconut_case_n_2 = _coconut_sentinel  #137 (line in Coconut source)
            return screen._replace(  #137 (line in Coconut source)
                column=min(screen.column, screen.width - 1) - int(_coconut_case_n_2))  #138 (line in Coconut source)
        _coconut_case_item_3 = item  #140 (line in Coconut source)
        if _coconut.bool():  #140 (line in Coconut source)
            return screen  #140 (line in Coconut source)
        if screen.column == screen.width:  #144 (line in Coconut source)
            _coconut_case_c_0 = item  #145 (line in Coconut source)
            return put(down(screen)._replace(column=0), _coconut_case_c_0)  #145 (line in Coconut source)
        _coconut_case_c_1 = item  #146 (line in Coconut source)
        return put(screen, _coconut_case_c_1)  #146 (line in Coconut source)


else:  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    @_coconut_match_params('2 screen, item', {"screen": 'Screen', "item": 'str', "return": 'Screen'})  #123 (line in Coconut source)
    def show_item(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #123 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #123 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #123 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #123 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #123 (line in Coconut source)
        if not _coconut_match_check_0:  #125 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("screen" not in _coconut_match_kwargs):  #125 (line in Coconut source)
                if _coconut_match_args[1] == "\r":  #125 (line in Coconut source)
                    _coconut_match_set_name_screen = _coconut_match_args[0]  #125 (line in Coconut source)
                    if not _coconut_match_kwargs:  #125 (line in Coconut source)
                        _coconut_match_check_0 = True  #125 (line in Coconut source)
            if _coconut_match_check_0:  #125 (line in Coconut source)
                screen = _coconut_match_set_name_screen  #125 (line in Coconut source)

                return _coconut_tail_call_of(screen._replace)(column=0)  #125 (line in Coconut source)

        if not _coconut_match_check_0:  #126 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("screen" not in _coconut_match_kwargs):  #126 (line in Coconut source)
                if _coconut_match_args[1] == "\n":  #126 (line in Coconut source)
                    _coconut_match_set_name_screen = _coconut_match_args[0]  #126 (line in Coconut source)
                    if not _coconut_match_kwargs:  #126 (line in Coconut source)
                        _coconut_match_check_0 = True  #126 (line in Coconut source)
            if _coconut_match_check_0:  #126 (line in Coconut source)
                screen = _coconut_match_set_name_screen  #126 (line in Coconut source)

                return _coconut_tail_call_of(down)(screen)  #126 (line in Coconut source)

        if not _coconut_match_check_0:  #127 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("screen" not in _coconut_match_kwargs):  #127 (line in Coconut source)
                if _coconut_match_args[1] == "\a":  #127 (line in Coconut source)
                    _coconut_match_set_name_screen = _coconut_match_args[0]  #127 (line in Coconut source)
                    if not _coconut_match_kwargs:  #127 (line in Coconut source)
                        _coconut_match_check_0 = True  #127 (line in Coconut source)
            if _coconut_match_check_0:  #127 (line in Coconut source)
                screen = _coconut_match_set_name_screen  #127 (line in Coconut source)

                return screen  #127 (line in Coconut source)

        if not _coconut_match_check_0:  #128 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("screen" not in _coconut_match_kwargs):  #128 (line in Coconut source)
                if _coconut_match_args[1] == "\x1b[H":  #128 (line in Coconut source)
                    _coconut_match_set_name_screen = _coconut_match_args[0]  #128 (line in Coconut source)
                    if not _coconut_match_kwargs:  #128 (line in Coconut source)
                        _coconut_match_check_0 = True  #128 (line in Coconut source)
            if _coconut_match_check_0:  #128 (line in Coconut source)
                screen = _coconut_match_set_name_screen  #128 (line in Coconut source)

                return _coconut_tail_call_of(screen._replace)(row=0, column=0)  #128 (line in Coconut source)

        if not _coconut_match_check_0:  #129 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("screen" not in _coconut_match_kwargs):  #129 (line in Coconut source)
                if _coconut_match_args[1] == "\x1b[2J":  #129 (line in Coconut source)
                    _coconut_match_set_name_screen = _coconut_match_args[0]  #129 (line in Coconut source)
                    if not _coconut_match_kwargs:  #129 (line in Coconut source)
                        _coconut_match_check_0 = True  #129 (line in Coconut source)
            if _coconut_match_check_0:  #129 (line in Coconut source)
                screen = _coconut_match_set_name_screen  #129 (line in Coconut source)

                return _coconut_tail_call_of(screen._replace)(rows=("",) * (screen.row + 1))  #129 (line in Coconut source)

        if not _coconut_match_check_0:  #130 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("screen" not in _coconut_match_kwargs):  #130 (line in Coconut source)
                if _coconut_match_args[1] == "\x1b[J":  #130 (line in Coconut source)
                    _coconut_match_set_name_screen = _coconut_match_args[0]  #130 (line in Coconut source)
                    if not _coconut_match_kwargs:  #130 (line in Coconut source)
                        _coconut_match_check_0 = True  #130 (line in Coconut source)
            if _coconut_match_check_0:  #130 (line in Coconut source)
                screen = _coconut_match_set_name_screen  #130 (line in Coconut source)

                return _coconut_tail_call_of(screen._replace)(  #130 (line in Coconut source)
                    rows=(*screen.rows[:screen.row], screen.rows[screen.row][:screen.column]))  #131 (line in Coconut source)

        if not _coconut_match_check_0:  #133 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("screen" not in _coconut_match_kwargs):  #133 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 3) and (_coconut_match_args[1].startswith("\x1b[")) and (_coconut_match_args[1].endswith("A")):  #133 (line in Coconut source)
                    _coconut_match_set_name_screen = _coconut_match_args[0]  #133 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1][2:-1]  #133 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_0  #133 (line in Coconut source)
                    if not _coconut_match_kwargs:  #133 (line in Coconut source)
                        _coconut_match_check_0 = True  #133 (line in Coconut source)
            if _coconut_match_check_0:  #133 (line in Coconut source)
                screen = _coconut_match_set_name_screen  #133 (line in Coconut source)
                n = _coconut_match_set_name_n  #133 (line in Coconut source)

                return _coconut_tail_call_of(screen._replace)(row=screen.row - int(n))  #133 (line in Coconut source)

        if not _coconut_match_check_0:  #134 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("screen" not in _coconut_match_kwargs):  #134 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 3) and (_coconut_match_args[1].startswith("\x1b[")) and (_coconut_match_args[1].endswith("C")):  #134 (line in Coconut source)
                    _coconut_match_set_name_screen = _coconut_match_args[0]  #134 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1][2:-1]  #134 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_1  #134 (line in Coconut source)
                    if not _coconut_match_kwargs:  #134 (line in Coconut source)
                        _coconut_match_check_0 = True  #134 (line in Coconut source)
            if _coconut_match_check_0:  #134 (line in Coconut source)
                screen = _coconut_match_set_name_screen  #134 (line in Coconut source)
                n = _coconut_match_set_name_n  #134 (line in Coconut source)

                return _coconut_tail_call_of(screen._replace)(  #134 (line in Coconut source)
                    column=min(screen.column + int(n), screen.width - 1))  #135 (line in Coconut source)

        if not _coconut_match_check_0:  #137 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("screen" not in _coconut_match_kwargs):  #137 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 3) and (_coconut_match_args[1].startswith("\x1b[")) and (_coconut_match_args[1].endswith("D")):  #137 (line in Coconut source)
                    _coconut_match_set_name_screen = _coconut_match_args[0]  #137 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1][2:-1]  #137 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_2  #137 (line in Coconut source)
                    if not _coconut_match_kwargs:  #137 (line in Coconut source)
                        _coconut_match_check_0 = True  #137 (line in Coconut source)
            if _coconut_match_check_0:  #137 (line in Coconut source)
                screen = _coconut_match_set_name_screen  #137 (line in Coconut source)
                n = _coconut_match_set_name_n  #137 (line in Coconut source)

                return _coconut_tail_call_of(screen._replace)(  #137 (line in Coconut source)
                    column=min(screen.column, screen.width - 1) - int(n))  #138 (line in Coconut source)

        if not _coconut_match_check_0:  #140 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("screen" not in _coconut_match_kwargs):  #140 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 4) and (_coconut_match_args[1].startswith("\x1b[?5")):  #140 (line in Coconut source)
                    _coconut_match_set_name_screen = _coconut_match_args[0]  #140 (line in Coconut source)
                    if not _coconut_match_kwargs:  #140 (line in Coconut source)
                        _coconut_match_check_0 = True  #140 (line in Coconut source)
            if _coconut_match_check_0:  #140 (line in Coconut source)
                screen = _coconut_match_set_name_screen  #140 (line in Coconut source)

                return screen  #140 (line in Coconut source)

        if not _coconut_match_check_0:  #141 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #141 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("screen" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("c" in _coconut_match_kwargs)):  #141 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("screen")  #141 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("c")  #141 (line in Coconut source)
                _coconut_match_set_name_screen = _coconut_match_temp_3  #141 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_4  #141 (line in Coconut source)
                if not _coconut_match_kwargs:  #141 (line in Coconut source)
                    _coconut_match_check_0 = True  #141 (line in Coconut source)
            if _coconut_match_check_0:  #141 (line in Coconut source)
                screen = _coconut_match_set_name_screen  #141 (line in Coconut source)
                c = _coconut_match_set_name_c  #141 (line in Coconut source)
                if screen.column == screen.width:  #144 (line in Coconut source)

                    return _coconut_tail_call_of(put)(down(screen)._replace(column=0), c)  #145 (line in Coconut source)
                else:  #144 (line in Coconut source)
                    _coconut_match_check_0 = False  #141 (line in Coconut source)

        if not _coconut_match_check_0:  #146 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #146 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("screen" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("c" in _coconut_match_kwargs)):  #146 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("screen")  #146 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("c")  #146 (line in Coconut source)
                _coconut_match_set_name_screen = _coconut_match_temp_5  #146 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_6  #146 (line in Coconut source)
                if not _coconut_match_kwargs:  #146 (line in Coconut source)
                    _coconut_match_check_0 = True  #146 (line in Coconut source)
            if _coconut_match_check_0:  #146 (line in Coconut source)
                screen = _coconut_match_set_name_screen  #146 (line in Coconut source)
                c = _coconut_match_set_name_c  #146 (line in Coconut source)

                return _coconut_tail_call_of(put)(screen, c)  #146 (line in Coconut source)



        if _coconut_match_check_0 is False:  #123 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def show_item', _coconut_match_args, _coconut_match_kwargs)  #123 (line in Coconut source)




@_coconut_tco  #149 (line in Coconut source)
def show_all(text: str, width: int=80, screen: _coconut.typing.Optional[Screen]=None) -> Screen:  #149 (line in Coconut source)
    return _coconut_tail_call_of(reduce)(  #150 (line in Coconut source)
        show_item,  #151 (line in Coconut source)
        re.findall(r"\x1b\[[?0-9]*[A-Za-z]|[\s\S]", text),  #152 (line in Coconut source)
        (Screen(width, 24) if screen is None else screen))  #153 (line in Coconut source)


# A session:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(show_all)  #149 (line in Coconut source)


class Session():  #160 (line in Coconut source)
    """Runs an InputT on a new terminal, in another thread, and collects what it shows."""  #161 (line in Coconut source)

    def __init__(  #163 (line in Coconut source)
        self,  #164 (line in Coconut source)
        m: T.Any,  #165 (line in Coconut source)
        prefs: Prefs,  #166 (line in Coconut source)
        settings: Settings,  #167 (line in Coconut source)
        width: int,  #168 (line in Coconut source)
        base: T.Any  #169 (line in Coconut source)
        ) -> None:  #170 (line in Coconut source)
        self.main, self.other = pty.openpty()  # NOQA (a session's state)  #171 (line in Coconut source)
        self.resize(width)  #172 (line in Coconut source)
        self.shown = ""  # NOQA (a session's state)  #173 (line in Coconut source)
        self.files = (os.fdopen(self.other, "r", closefd=False), os.fdopen(self.other, "w", closefd=False))  # NOQA (a session's state)  #174 (line in Coconut source)
        self.result = []  # NOQA (a session's state)  #175 (line in Coconut source)
        behavior = useTermHandlesWith("xterm", *self.files)  #176 (line in Coconut source)

        def run() -> None:  #178 (line in Coconut source)
            try:  #179 (line in Coconut source)
                self.result.append(unsafePerformIO(base(runInputTBehaviorWithPrefs(behavior, prefs, settings, m))))  # NOQA (a session's state)  #180 (line in Coconut source)
            except BaseException as err:  #181 (line in Coconut source)
                self.result.append(err)  # NOQA (a session's state)  #182 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #178 (line in Coconut source)


        self.thread = threading.Thread(target=run, daemon=True)  # NOQA (a session's state)  #184 (line in Coconut source)
        self.reader = threading.Thread(target=self.read, daemon=True)  # NOQA (a session's state)  #185 (line in Coconut source)
        self.reader.start()  #186 (line in Coconut source)
        self.thread.start()  #187 (line in Coconut source)


    def resize(self, width: int) -> None:  #189 (line in Coconut source)
        fcntl.ioctl(self.main, termios.TIOCSWINSZ, struct.pack("HHHH", 24, width, 0, 0))  #190 (line in Coconut source)


    @_coconut_tco  #192 (line in Coconut source)
    def read(self) -> None:  #192 (line in Coconut source)
        while True:  #192 (line in Coconut source)
            try:  #193 (line in Coconut source)
                self.shown += os.read(self.main, 4096).decode("utf-8")  # NOQA (a session's state)  #194 (line in Coconut source)
            except OSError:  #195 (line in Coconut source)
                return None  #196 (line in Coconut source)
            _coconut_tre_method_0 = self.read  #197 (line in Coconut source)
            try:  #197 (line in Coconut source)
                _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_0 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #197 (line in Coconut source)
            except (_coconut.NameError, _coconut.AttributeError):  #197 (line in Coconut source)
                _coconut_tre_check_0 = False  #197 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #197 (line in Coconut source)
                continue  #197 (line in Coconut source)
            else:  #197 (line in Coconut source)
                return _coconut_tail_call_of(_coconut_tre_method_0)()  #197 (line in Coconut source)
            return None  #192 (line in Coconut source)

    if not TYPE_CHECKING:  #192 (line in Coconut source)
        global _coconut_recursive_func_0  #192 (line in Coconut source)
        _coconut_recursive_func_0 = read  #192 (line in Coconut source)


    def expect(self, text: str) -> None:  #199 (line in Coconut source)
        """Wait until something has been shown."""  #200 (line in Coconut source)
        deadline = time.monotonic() + 10  #201 (line in Coconut source)
        while text not in self.shown and not self.result and time.monotonic() < deadline:  #202 (line in Coconut source)
            time.sleep(0.005)  #203 (line in Coconut source)
        assert text in self.shown, (text, self.shown, self.result)  #204 (line in Coconut source)


    def type(self, text: str) -> None:  #206 (line in Coconut source)
        os.write(self.main, text.encode("utf-8"))  #207 (line in Coconut source)


    def finish(self) -> T.Any:  #209 (line in Coconut source)
        self.thread.join(10)  #210 (line in Coconut source)
        assert self.result, self.shown  #211 (line in Coconut source)
        # (closing the terminal is what ends the reader, after it's read everything)
        os.close(self.other)  #213 (line in Coconut source)
        self.reader.join(10)  #214 (line in Coconut source)
        return self.result[0]  #215 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #215 (line in Coconut source)

def session(  #218 (line in Coconut source)
    m: T.Any,  #219 (line in Coconut source)
    prefs: Prefs=defaultPrefs,  #220 (line in Coconut source)
    settings: Settings=Settings(noCompletion),  #221 (line in Coconut source)
    width: int=80,  #222 (line in Coconut source)
    base: T.Any=ident) -> Session:  #223 (line in Coconut source)
    return Session(m, prefs, settings, width, base)  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(session)  #218 (line in Coconut source)


def typed(  #227 (line in Coconut source)
    text: str,  #228 (line in Coconut source)
    history: _coconut.typing.Iterable[str]=(),  #229 (line in Coconut source)
    prefs: Prefs=defaultPrefs,  #230 (line in Coconut source)
    complete: T.Any=noCompletion,  #231 (line in Coconut source)
    width: int=80) -> (  #232 (line in Coconut source)
    _coconut.typing.Tuple[T.Any, Screen]):  #233 (line in Coconut source)
    """The line that comes from typing something, and what's on the screen when it's done."""  #234 (line in Coconut source)

    @do  #236 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"InputT": lambda: not TYPE_CHECKING and InputT, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #237 (line in Coconut source)
    async def ask() -> InputT[IO, T.Any]:  #237 (line in Coconut source)
        await mapM_(lambda line: modifyHistory(_coconut_partial(addHistory, line)), list(history))  #238 (line in Coconut source)
        return getInputLine("> ")  #239 (line in Coconut source)


    running = session(ask(), prefs, Settings(complete), width)  #241 (line in Coconut source)
    running.expect("> ")  #242 (line in Coconut source)
    running.type(text)  #243 (line in Coconut source)
    line = running.finish()  #244 (line in Coconut source)
    return (line, show_all(running.shown.replace("\r\n", "\n\r"), width))  #245 (line in Coconut source)


# (control-] is for escape, which, with a key right after it, is meta and that key)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(typed)  #227 (line in Coconut source)


vi = defaultPrefs._replace(  #249 (line in Coconut source)
    editMode=Vi(), customBindings=frozendict({ctrlChar("]"): (simpleChar("\x1b"),)}))  #250 (line in Coconut source)


def lines_typed(  #254 (line in Coconut source)
    cases: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])],  #255 (line in Coconut source)
    history: _coconut.typing.Iterable[str]=(),  #256 (line in Coconut source)
    prefs: Prefs=defaultPrefs  #257 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[str, T.Any])]:  #258 (line in Coconut source)
    """The cases that go wrong, each with what's typed in them, and the line that it should make."""  #259 (line in Coconut source)
    return (lambda results: [  #260 (line in Coconut source)
        result for result, (_, line) in zip(results, cases) if result[1] != Just(line)])(  #261 (line in Coconut source)
        [(keys, typed(keys + "\n", history, prefs)[0]) for keys, _ in cases])  #260 (line in Coconut source)


# Tests:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lines_typed)  #254 (line in Coconut source)


def test_emacs() -> None:  #268 (line in Coconut source)
    assert lines_typed([  #269 (line in Coconut source)
        ("hello", "hello"),  #270 (line in Coconut source)
        ("hello\x7f\x7fp", "help"),  #271 (line in Coconut source)
        ("world\x01hello \x05!", "hello world!"),  #272 (line in Coconut source)
        ("ac\x1b[Db", "abc"),  #273 (line in Coconut source)
        ("ac\x1bODb", "abc"),  #274 (line in Coconut source)
        ("bc\x1b[Ha\x1b[Fd", "abcd"),  #275 (line in Coconut source)
        ("abc\x02\x02\x04", "ac"),  #276 (line in Coconut source)
        ("one two\x1bbzero ", "one zero two"),  #277 (line in Coconut source)
        ("one two\x01\x1bf,", "one, two"),  #278 (line in Coconut source)
        ("one two\x1b[1;5D\x0b", "one "),  #279 (line in Coconut source)
        ("one two\x17", "one "),  #280 (line in Coconut source)
        ("one two\x15", ""),  #281 (line in Coconut source)
        ("one two\x17\x19\x19", "one twotwo"),  #282 (line in Coconut source)
        ("one two\x17three\x17\x19", "one three"),  #283 (line in Coconut source)
        ("one two\x17three\x17\x19\x1by", "one two"),  #284 (line in Coconut source)
        ("ab\x14", "ba"),  #285 (line in Coconut source)
        ("one two\x01\x1bu", "ONE two"),  #286 (line in Coconut source)
        ("one two\x01\x1bc\x1bc", "One Two"),  #287 (line in Coconut source)
        ("one two\x17\x1f", "one two"),  #288 (line in Coconut source)
        ("one two\x1b\x7f", "one "),  #289 (line in Coconut source)
        ("one two\x01\x1bd", " two"),  #290 (line in Coconut source)
        ("e\u0301a\x7f\x7f", ""),  #291 (line in Coconut source)
        ("日本語\x02\x7f", "日語")  #292 (line in Coconut source)
        ]) == []  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_emacs)  #268 (line in Coconut source)


def test_end() -> None:  #296 (line in Coconut source)
    assert typed("\x04")[0] == Nothing()  #297 (line in Coconut source)
    assert typed("a\x02\x04\x04\n")[0] == Just("")  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_end)  #296 (line in Coconut source)


def test_history() -> None:  #301 (line in Coconut source)
    history = ["git log", "ls", "git commit"]  #302 (line in Coconut source)
    assert lines_typed([  #303 (line in Coconut source)
        ("\x1b[A", "git commit"),  #304 (line in Coconut source)
        ("\x10\x10", "ls"),  #305 (line in Coconut source)
        ("\x10\x10\x0e", "git commit"),  #306 (line in Coconut source)
        ("new\x10\x0e", "new"),  #307 (line in Coconut source)
        ("\x1b<", "git log"),  #308 (line in Coconut source)
        ("draft\x1b<\x1b>", "draft"),  #309 (line in Coconut source)
        ("\x12log\x05 -p", "git log -p"),  #310 (line in Coconut source)
        ("\x12git\x12\x05", "git log"),  #311 (line in Coconut source)
        ("\x12git\x12\x13\x05", "git commit"),  #312 (line in Coconut source)
        ("git\x1bk\x1bk", "git log")],  #313 (line in Coconut source)
        history) == []  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_history)  #301 (line in Coconut source)


def test_vi() -> None:  #317 (line in Coconut source)
    assert lines_typed([  #318 (line in Coconut source)
        ("hello\x1d0iO \x1dA!", "O hello!"),  #319 (line in Coconut source)
        ("one two three\x1dbbx", "one wo three"),  #320 (line in Coconut source)
        ("one two three\x1d0dw", "two three"),  #321 (line in Coconut source)
        ("one two three\x1d02dw", "three"),  #322 (line in Coconut source)
        ("one two three\x1d0d2w", "three"),  #323 (line in Coconut source)
        ("one two three\x1d0dw.", "three"),  #324 (line in Coconut source)
        ("one two three\x1d0wcwTWO\x1dA.", "one TWO three."),  #325 (line in Coconut source)
        ("one two\x1dddp", "one two"),  #326 (line in Coconut source)
        ("one two\x1dcchi", "hi"),  #327 (line in Coconut source)
        ("one two\x1d0yw$p", "one twoone "),  #328 (line in Coconut source)
        ("abc\x1drx", "abx"),  #329 (line in Coconut source)
        ("abc\x1d0Rxy", "xyc"),  #330 (line in Coconut source)
        ("abc\x1d0~~", "ABc"),  #331 (line in Coconut source)
        ("abc\x1d3X", "c"),  #332 (line in Coconut source)
        ("f(a, b)\x1d0f(%x", "f(a, b"),  #333 (line in Coconut source)
        ("f(a, b)c\x1d0f(d%", "fc"),  #334 (line in Coconut source)
        ("a,b,c\x1d0f,;x", "a,bc"),  #335 (line in Coconut source)
        ("a,b,c\x1d0dt,", ",b,c"),  #336 (line in Coconut source)
        ("a,b,c\x1d0df,", "b,c"),  #337 (line in Coconut source)
        ("abc\x1dxxu", "ab"),  #338 (line in Coconut source)
        ("abc\x1dxxuu\x12", "ab"),  #339 (line in Coconut source)
        ("abc\x1dS", ""),  #340 (line in Coconut source)
        ("one two\x1d0C1", "1"),  #341 (line in Coconut source)
        ("ab\x1d0D", ""),  #342 (line in Coconut source)
        ("ab\x1d0sx", "xb"),  #343 (line in Coconut source)
        ("a b\x1d0ea.", "a b."),  #344 (line in Coconut source)
        ("  ab\x1d^x", "  b")],  #345 (line in Coconut source)
        prefs=vi) == []  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_vi)  #317 (line in Coconut source)


def test_vi_history() -> None:  #349 (line in Coconut source)
    assert lines_typed([  #350 (line in Coconut source)
        ("\x1dk", "git commit"),  #351 (line in Coconut source)
        ("\x1dkkj", "git commit"),  #352 (line in Coconut source)
        ("\x1d/log\nA -p", "git log -p"),  #353 (line in Coconut source)
        ("\x1d/git\nn", "git log"),  #354 (line in Coconut source)
        ("\x1d/git\nnN", "git commit")],  #355 (line in Coconut source)
        ["git log", "ls", "git commit"], vi) == []  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_vi_history)  #349 (line in Coconut source)


def test_insert_again() -> None:  #359 (line in Coconut source)
    # (. repeats what was typed last)
    assert typed("ab\x1d0ixy\x1d.\n", prefs=vi)[0] == Just("xxyyab")  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_insert_again)  #359 (line in Coconut source)


names = ["alpha", "alphabet", "beta"]  #364 (line in Coconut source)


@_coconut_tco  #367 (line in Coconut source)
def complete_name(word: str) -> T.Any:  #367 (line in Coconut source)
    return _coconut_tail_call_of(pure)(  #367 (line in Coconut source)
        [simpleCompletion(name) for name in names if name.startswith(word)])  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(complete_name)  #367 (line in Coconut source)


def test_completion() -> None:  #372 (line in Coconut source)
    complete = completeWord(Nothing(), " ", complete_name)  #373 (line in Coconut source)
    line, screen = typed("b\tand al\t\t\x7f!\n", complete=complete)  #374 (line in Coconut source)
    assert line == Just("beta and alph!")  #375 (line in Coconut source)
    assert screen.rows == (  #376 (line in Coconut source)
        "> beta and alpha", "alpha     alphabet", "> beta and alph!", "")  #377 (line in Coconut source)
    menu = defaultPrefs._replace(completionType=MenuCompletion())  #379 (line in Coconut source)
    assert [typed(f"al{tabs}\n", complete=complete, prefs=menu)[0] for tabs in ("\t", "\t\t", "\t\t\t", "\t\t\t\t")] == [  #380 (line in Coconut source)
        Just("alpha "), Just("alphabet "), Just("al"), Just("alpha ")]  #381 (line in Coconut source)
    assert (  #383 (line in Coconut source)
        typed("x\t\n", complete=fallbackCompletion(complete, lambda line: pure((line[0], [Completion("!", "!", False),]))))[  #384 (line in Coconut source)
            0]  #385 (line in Coconut source)
        == Just("x!"))  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_completion)  #372 (line in Coconut source)


def test_paging() -> None:  #391 (line in Coconut source)
    many = Settings(  #392 (line in Coconut source)
        completeWord(  #393 (line in Coconut source)
            Nothing(), " ", lambda _: pure([simpleCompletion(f"{c}" * 30) for c in "abcdefg"])))  #394 (line in Coconut source)
    prefs = defaultPrefs._replace(completionPromptLimit=Just(5))  #397 (line in Coconut source)
    running = session(getInputLine("> "), prefs, many, 40)  #398 (line in Coconut source)
    running.type("\t")  #399 (line in Coconut source)
    running.expect("Display all 7 possibilities? (y or n)")  #400 (line in Coconut source)
    running.type("y")  #401 (line in Coconut source)
    running.expect("g" * 30)  #402 (line in Coconut source)
    running.type("ok\n")  #403 (line in Coconut source)
    assert running.finish() == Just("ok")  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_paging)  #391 (line in Coconut source)


def test_completing_files(tmp_path) -> None:  #407 (line in Coconut source)
    (tmp_path / "some file.txt").write_text("")  #408 (line in Coconut source)
    (tmp_path / "folder").mkdir()  #409 (line in Coconut source)
    keys = [f"{tmp_path}/so\t\n", f"{tmp_path}/fo\t\n", f"\"{tmp_path}/so\t\n"]  #410 (line in Coconut source)
    assert [typed(key, complete=completeFilename)[0] for key in keys] == [  #411 (line in Coconut source)
        Just(f"{tmp_path}/some\\ file.txt "),  #412 (line in Coconut source)
        Just(f"{tmp_path}/folder/"),  #413 (line in Coconut source)
        Just(f"\"{tmp_path}/some file.txt\" ")]  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_completing_files)  #407 (line in Coconut source)


def test_drawing() -> None:  #418 (line in Coconut source)
    # typing, moving, and deleting, in a terminal that's narrower than the line:
    line, screen = typed(  #420 (line in Coconut source)
        "abcdefghijklmnop\x02\x02\x02\x02\x02\x02\x02\x02\x7f\x7f-\n", width=8)  #421 (line in Coconut source)
    assert line == Just("abcdef-ijklmnop")  #423 (line in Coconut source)
    assert screen.rows == ("> abcdef", "-ijklmno", "p", "")  #424 (line in Coconut source)
    # for all lines and cursors, one in place of another shows what it would on an empty screen:
    lines = [  #426 (line in Coconut source)
        (tuple(text[:i]), tuple(text[i:]))  #427 (line in Coconut source)
        for text in (  #428 (line in Coconut source)
            "", "a", "abc", "abcd", "abcde", "abcdefgh", "abXdefghijkl"  #429 (line in Coconut source)
        ) for i in range(0, len(text) + 1, 2)]  #430 (line in Coconut source)

    @_coconut_tco  #433 (line in Coconut source)
    def drawn(screen: Screen, old: T.Any, new: T.Any) -> Screen:  #433 (line in Coconut source)
        return _coconut_tail_call_of(show_all)(  #433 (line in Coconut source)
            drawLineDiff(4, old, new), 4, screen)  #434 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn, None, lambda: {"Screen": lambda: Screen, "T": lambda: T})  #433 (line in Coconut source)


    def seen(screen: Screen) -> T.Any:  #437 (line in Coconut source)
        return ("\n".join([row.rstrip() for row in screen.rows]).rstrip(),  #438 (line in Coconut source)
            screen.row,  #439 (line in Coconut source)
            screen.column)  #440 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(seen, None, lambda: {"Screen": lambda: Screen, "T": lambda: T})  #437 (line in Coconut source)


    empty_ = Screen(4, 24)  #443 (line in Coconut source)
    assert [  #444 (line in Coconut source)
        (old, new) for old in lines for new in lines  #445 (line in Coconut source)
        if seen(drawn(drawn(empty_, ((), ()), old), old, new)) != seen(  #446 (line in Coconut source)
            drawn(empty_, ((), ()), new))  #447 (line in Coconut source)
        ] == []  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_drawing)  #418 (line in Coconut source)


def test_wide_characters() -> None:  #452 (line in Coconut source)
    assert [graphemeWidth(x) for x in ("a", "日", "e\u0301", "\x1b[1m")] == [1, 2, 1, 0]  #453 (line in Coconut source)
    assert stringToGraphemes("ae\u0301\x1b[1m\x02b") == ("a", "e\u0301", "\x1b[1m", "b")  #454 (line in Coconut source)
    # one that doesn't fit at the end of a row goes on the next:
    assert drawLineDiff(4, (("a", "b", "c"), ()), (("a", "b", "c", "日"), ())) == "日"  #456 (line in Coconut source)
    assert (  #457 (line in Coconut source)
        drawLineDiff(4, (("a", "b", "c", "日"), ()), (("a", "b", "c"), ("日",)))  #458 (line in Coconut source)
        == "\r\x1b[1A\x1b[3C")  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_wide_characters)  #452 (line in Coconut source)


def test_several_lines() -> None:  #463 (line in Coconut source)
    @do  #464 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"InputT": lambda: not TYPE_CHECKING and InputT, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #465 (line in Coconut source)
    async def ask() -> InputT[IO, T.Any]:  #465 (line in Coconut source)
        first = await getInputLine("first\nname? ")  #466 (line in Coconut source)
        initial = await getInputLineWithInitial("again? ", ("left ", "right"))  #467 (line in Coconut source)
        char = await getInputChar("char? ")  #468 (line in Coconut source)
        await waitForAnyKey("key? ")  #469 (line in Coconut source)
        password = await getPassword(Just("*"), "password? ")  #470 (line in Coconut source)
        terminal = await haveTerminalUI  #471 (line in Coconut source)
        await outputStrLn("done")  #472 (line in Coconut source)
        history = await getHistory  #473 (line in Coconut source)
        return pure((first, initial, char, password, terminal, historyLines(history)))  #474 (line in Coconut source)


    running = session(ask())  #476 (line in Coconut source)
    running.expect("name? ")  #477 (line in Coconut source)
    # (keys that are typed early are kept for later)
    running.type("Ada\n-\ny.secrex\x7ft\n")  #479 (line in Coconut source)
    assert running.finish() == (  #480 (line in Coconut source)
        Just("Ada"),  #481 (line in Coconut source)
        Just("left -right"),  #482 (line in Coconut source)
        Just("y"),  #483 (line in Coconut source)
        Just("secret"),  #484 (line in Coconut source)
        True,  #485 (line in Coconut source)
        ["left -right", "Ada"])  #486 (line in Coconut source)
    assert "password? ******" in show_all(running.shown).rows  #488 (line in Coconut source)
    assert "secret" not in running.shown, TYPE_CHECKING or _coconut_assert_msg('"secret" not in running.shown', 'running.shown', running.shown)  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_several_lines)  #463 (line in Coconut source)


def test_transformer() -> None:  #492 (line in Coconut source)
    @do  #493 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"InputT": lambda: not TYPE_CHECKING and InputT, "T": lambda: not TYPE_CHECKING and T, "Unit": lambda: not TYPE_CHECKING and Unit})  #494 (line in Coconut source)
    async def total() -> InputT[T.Any, Unit]:  #494 (line in Coconut source)
        line = await getInputLine("+ ")  #495 (line in Coconut source)
        _coconut_case_match_to_0 = line  #496 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #497 (line in Coconut source)
        if TYPE_CHECKING:  #497 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #497 (line in Coconut source)
            n = _coconut_sentinel  #497 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #497 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #497 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #497 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_7[0]  #497 (line in Coconut source)
                _coconut_case_match_check_0 = True  #497 (line in Coconut source)
        if _coconut_case_match_check_0:  #497 (line in Coconut source)
            n = _coconut_match_set_name_n  #497 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #497 (line in Coconut source)
            await lift(modifyState(_coconut_complex_partial(_coconut.operator.add, {1: int(n)}, 2, ())))  #498 (line in Coconut source)
            return total()  #499 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #500 (line in Coconut source)
            return pure(())  #501 (line in Coconut source)


    running = session(total(), base=(lambda m: execStateT(m, 0)))  #503 (line in Coconut source)
    running.expect("+ ")  #504 (line in Coconut source)
    running.type("1\n2\n39\n\x04")  #505 (line in Coconut source)
    assert running.finish() == 42  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_transformer)  #492 (line in Coconut source)


def test_external_print() -> None:  #509 (line in Coconut source)
    @do  #510 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"InputT": lambda: not TYPE_CHECKING and InputT, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #511 (line in Coconut source)
    async def ask() -> InputT[IO, T.Any]:  #511 (line in Coconut source)
        tell = await getExternalPrint  #512 (line in Coconut source)
        await liftIO(forkIO(tell("news")))  #513 (line in Coconut source)
        return getInputLine("> ")  #514 (line in Coconut source)


    running = session(ask())  #516 (line in Coconut source)
    running.expect("news")  #517 (line in Coconut source)
    running.type("ok\n")  #518 (line in Coconut source)
    assert running.finish() == Just("ok")  #519 (line in Coconut source)
    assert show_all(running.shown.replace("\r\n", "\n\r")).rows == ("news", "> ok", "")  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_external_print)  #509 (line in Coconut source)


def test_waiting(monkeypatch: pytest.MonkeyPatch) -> None:  #523 (line in Coconut source)
    # (however long it takes, waiting for a key doesn't use the stack)
    asked = IORef(0)  #525 (line in Coconut source)

    @_coconut_tco  #527 (line in Coconut source)
    def ready(self: Terminal, timeout: _coconut.typing.Optional[float]) -> T.List[int]:  #527 (line in Coconut source)
        unsafePerformIO(modifyIORef(asked, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))  #528 (line in Coconut source)
        if unsafePerformIO(readIORef(asked)) > 5000:  #530 (line in Coconut source)
            return _coconut_tail_call_of(original)(self, timeout)  #530 (line in Coconut source)
        return []  #530 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ready, None, lambda: {"Terminal": lambda: Terminal, "_coconut": lambda: _coconut, "float": lambda: float, "T": lambda: T, "int": lambda: int})  #527 (line in Coconut source)


    original = Terminal._ready  #533 (line in Coconut source)
    monkeypatch.setattr(Terminal, "_ready", ready)  #534 (line in Coconut source)
    assert typed("ok\n")[0] == Just("ok")  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_waiting)  #523 (line in Coconut source)


def test_unhandled() -> None:  #538 (line in Coconut source)
    # the terminal is as it was, even if there's an exception
    @_coconut_tco  #540 (line in Coconut source)
    def failing(line: T.Any) -> T.Any:  #540 (line in Coconut source)
        return _coconut_tail_call_of(liftIO)(ioError(userError("oops")))  #540 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(failing, None, lambda: {"T": lambda: T})  #540 (line in Coconut source)


    running = session(getInputLine("> "), settings=Settings(failing))  #541 (line in Coconut source)
    before = termios.tcgetattr(running.main)  #542 (line in Coconut source)
    running.expect("> ")  #543 (line in Coconut source)
    assert (  #544 (line in Coconut source)
        termios.tcgetattr(running.main)[3] != before[3] or not before[3] & termios.ICANON)  #545 (line in Coconut source)
    running.type("a\t")  #547 (line in Coconut source)
    assert (isinstance)(running.finish(), OSError)  #548 (line in Coconut source)
    assert termios.tcgetattr(running.main)[3] & termios.ICANON  #549 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_unhandled)  #538 (line in Coconut source)


def test_files(tmp_path) -> None:  #552 (line in Coconut source)
    @do  #553 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"InputT": lambda: not TYPE_CHECKING and InputT, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #554 (line in Coconut source)
    async def ask() -> InputT[IO, T.Any]:  #554 (line in Coconut source)
        char = await getInputChar("")  #555 (line in Coconut source)
        first = await getInputLine("")  #556 (line in Coconut source)
        password = await getPassword(Nothing(), "")  #557 (line in Coconut source)
        anything = await waitForAnyKey("")  #558 (line in Coconut source)
        rest = await getInputLine("")  #559 (line in Coconut source)
        end = await getInputLine("")  #560 (line in Coconut source)
        terminal = await haveTerminalUI  #561 (line in Coconut source)
        return pure((char, first, password, anything, rest, end, terminal))  #562 (line in Coconut source)


    text = "\tc\nline one\nsecret\nxyz"  #564 (line in Coconut source)
    expected = (  #565 (line in Coconut source)
        Just("c"), Just("line one"), Just("secret"), True, Just("yz"), Nothing(), False)  #566 (line in Coconut source)
    path = tmp_path / "input"  #568 (line in Coconut source)
    path.write_text(text)  #569 (line in Coconut source)
    assert (  #570 (line in Coconut source)
        unsafePerformIO(runInputTBehavior(useFile(str(path)), defaultSettings, ask()))  #571 (line in Coconut source)
        == expected)  #572 (line in Coconut source)
    assert (  #574 (line in Coconut source)
        unsafePerformIO(  #575 (line in Coconut source)
            runInputTBehavior(useFileHandle(io.StringIO(text)), defaultSettings, ask()))  #576 (line in Coconut source)
        == expected)  #578 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_files)  #552 (line in Coconut source)


def test_history_file(tmp_path) -> None:  #582 (line in Coconut source)
    path = str(tmp_path / "history")  #583 (line in Coconut source)
    settings = Settings(noCompletion, Just(path))  #584 (line in Coconut source)

    def enter(line: str) -> None:  #586 (line in Coconut source)
        running = session(getInputLine("> "), settings=settings)  #587 (line in Coconut source)
        running.type(line + "\n")  #588 (line in Coconut source)
        running.finish()  #589 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(enter, None, lambda: {"str": lambda: str})  #586 (line in Coconut source)


    enter("one")  #591 (line in Coconut source)
    enter("two")  #592 (line in Coconut source)
    enter("  ")  #593 (line in Coconut source)
    assert historyLines(unsafePerformIO(readHistory(path))) == ["two", "one"]  #594 (line in Coconut source)
    assert historyLines(unsafePerformIO(readHistory(path + "?"))) == []  #595 (line in Coconut source)
    kept = (  #596 (line in Coconut source)
        (addHistory)("c",  #600 (line in Coconut source)
        (addHistory)("b",  #599 (line in Coconut source)
        (addHistory)("a",  #598 (line in Coconut source)
        stifleHistory(Just(2), emptyHistory)))))  #597 (line in Coconut source)
    assert historyLines(kept) == ["c", "b"]  #602 (line in Coconut source)
    assert historyLines(addHistoryUnlessConsecutiveDupe("c", kept)) == ["c", "b"]  #603 (line in Coconut source)
    assert historyLines(addHistoryRemovingAllDupes("b", kept)) == ["b", "c"]  #604 (line in Coconut source)
    unsafePerformIO(writeHistory(path, kept))  #605 (line in Coconut source)
    assert (tmp_path / "history").read_text() == "c\nb\n"  #606 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_history_file)  #582 (line in Coconut source)


def test_preferences(tmp_path) -> None:  #609 (line in Coconut source)
    path = tmp_path / ".haskeline"  #610 (line in Coconut source)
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
    """.replace("\\\\", "\\"))  #623 (line in Coconut source)
    prefs = unsafePerformIO(readPrefs(str(path)))  #624 (line in Coconut source)
    assert prefs == defaultPrefs._replace(  #625 (line in Coconut source)
        editMode=Vi(),  #626 (line in Coconut source)
        completionType=MenuCompletion(),  #627 (line in Coconut source)
        maxHistorySize=Just(5),  #628 (line in Coconut source)
        historyDuplicates=IgnoreAll(),  #629 (line in Coconut source)
        bellStyle=VisualBell(), completionPaging=False,  #630 (line in Coconut source)
        customBindings=frozendict(  #631 (line in Coconut source)
            {ctrlChar("o"): (fromJust(parseKey("up")), simpleChar("\n"))}),  #632 (line in Coconut source)
        customKeySequences=(  #634 (line in Coconut source)
            (Nothing(), "\x1b[1;9D", metaKey(simpleKey(LeftKey()))),  #635 (line in Coconut source)
            (Just("xterm"), "\x1b[9;5D", ctrlKey(simpleKey(LeftKey())))))  #636 (line in Coconut source)
    assert unsafePerformIO(readPrefs(str(path) + "?")) == defaultPrefs  #639 (line in Coconut source)
    # a key that stands for others:
    assert (  #641 (line in Coconut source)
        typed(  #642 (line in Coconut source)
            "\x0f", ["again",], defaultPrefs._replace(customBindings=prefs.customBindings)  #643 (line in Coconut source)
        )[0]  #644 (line in Coconut source)
        == Just("again"))  #645 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_preferences)  #609 (line in Coconut source)


def test_duplicates() -> None:  #649 (line in Coconut source)
    @do  #650 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"InputT": lambda: not TYPE_CHECKING and InputT, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #651 (line in Coconut source)
    async def ask() -> InputT[IO, T.Any]:  #651 (line in Coconut source)
        await mapM_(lambda _: getInputLine("> "), range(4))  #652 (line in Coconut source)
        history = await getHistory  #653 (line in Coconut source)
        return pure(historyLines(history))  #654 (line in Coconut source)


    @_coconut_tco  #656 (line in Coconut source)
    def kept(prefs: Prefs) -> T.Any:  #656 (line in Coconut source)
        running = session(ask(), prefs)  #657 (line in Coconut source)
        running.expect("> ")  #658 (line in Coconut source)
        running.type("a\nb\nb\na\n")  #659 (line in Coconut source)
        return _coconut_tail_call_of(running.finish)()  #660 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(kept, None, lambda: {"Prefs": lambda: Prefs, "T": lambda: T})  #656 (line in Coconut source)


    assert kept(defaultPrefs) == ["a", "b", "b", "a"]  #662 (line in Coconut source)
    assert kept(defaultPrefs._replace(historyDuplicates=IgnoreConsecutive())) == [  #663 (line in Coconut source)
        "a", "b", "a"]  #664 (line in Coconut source)
    assert kept(defaultPrefs._replace(historyDuplicates=IgnoreAll())) == ["a", "b"]  #666 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_duplicates)  #649 (line in Coconut source)


def test_keys() -> None:  #669 (line in Coconut source)
    names_ = [  #670 (line in Coconut source)
        "a",  #671 (line in Coconut source)
        "ctrl-a",  #672 (line in Coconut source)
        "meta-x",  #673 (line in Coconut source)
        "shift-a",  #674 (line in Coconut source)
        "ctrl-left",  #675 (line in Coconut source)
        "f12",  #676 (line in Coconut source)
        "Backspace",  #677 (line in Coconut source)
        "ctrl-meta-a",  #678 (line in Coconut source)
        "",  #679 (line in Coconut source)
        "nope",  #680 (line in Coconut source)
        "meta-"]  #681 (line in Coconut source)
    assert [parseKey(name) for name in names_] == [  #683 (line in Coconut source)
        Just(simpleChar("a")),  #684 (line in Coconut source)
        Just(ctrlChar("a")),  #685 (line in Coconut source)
        Just(metaChar("x")),  #686 (line in Coconut source)
        Just(simpleChar("A")),  #687 (line in Coconut source)
        Just(ctrlKey(simpleKey(LeftKey()))),  #688 (line in Coconut source)
        Just(simpleKey(FunKey(12))),  #689 (line in Coconut source)
        Just(simpleKey(Backspace())),  #690 (line in Coconut source)
        Just(metaKey(ctrlChar("a"))), Nothing(), Nothing(), Nothing()]  #691 (line in Coconut source)
    assert [show(key) for key in (ctrlChar("a"), metaChar("b"), simpleKey(LeftKey()), simpleChar("\n"), simpleKey(FunKey(3)))] == [  #693 (line in Coconut source)
        "ctrl-a", "meta-b", "Left", "Return", "f3"]  #694 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_keys)  #669 (line in Coconut source)


def test_interrupt() -> None:  #698 (line in Coconut source)
    @do  #699 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"InputT": lambda: not TYPE_CHECKING and InputT, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #700 (line in Coconut source)
    async def ask() -> InputT[IO, T.Any]:  #700 (line in Coconut source)
        await liftIO(IO(lambda: signal.raise_signal(signal.SIGINT)))  #701 (line in Coconut source)
        return getInputLine("")  #702 (line in Coconut source)


    m = handleInterrupt(pure("interrupted"), withInterrupt(ask()))  #704 (line in Coconut source)
    before = signal.getsignal(signal.SIGINT)  #705 (line in Coconut source)
    assert (  #706 (line in Coconut source)
        unsafePerformIO(  #707 (line in Coconut source)
            runInputTBehavior(useFileHandle(io.StringIO("line")), defaultSettings, m))  #708 (line in Coconut source)
        == "interrupted")  #710 (line in Coconut source)
    assert signal.getsignal(signal.SIGINT) is before  #712 (line in Coconut source)
    # it's an exception like any other otherwise:
    assert (isinstance)(raised(lambda: unsafePerformIO(  #714 (line in Coconut source)
        runInputTBehavior(  #715 (line in Coconut source)
            useFileHandle(io.StringIO("line")), defaultSettings, withInterrupt(ask())))),  #716 (line in Coconut source)
        Interrupt)  #718 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_interrupt)  #698 (line in Coconut source)


def test_from_io(monkeypatch) -> None:  #721 (line in Coconut source)
    monkeypatch.setattr("sys.stdin", io.StringIO("Ada\nLovelace\n"))  #722 (line in Coconut source)

    @do  #724 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #725 (line in Coconut source)
    async def names_() -> IO[T.Any]:  #725 (line in Coconut source)
        inputs = await initializeInput(defaultSettings)  #726 (line in Coconut source)
        first = await queryInput(inputs, getInputLine(""))  #727 (line in Coconut source)
        last = await queryInput(inputs, getInputLine(""))  #728 (line in Coconut source)
        await closeInput(inputs)  #729 (line in Coconut source)
        others = await initializeInput(defaultSettings)  #730 (line in Coconut source)
        await cancelInput(others)  #731 (line in Coconut source)
        return pure((first, last))  #732 (line in Coconut source)


    assert unsafePerformIO(names_()) == (Just("Ada"), Just("Lovelace"))  #734 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_from_io)  #721 (line in Coconut source)


def test_from_stdin(monkeypatch) -> None:  #737 (line in Coconut source)
    monkeypatch.setattr("sys.stdin", io.StringIO("Ada\n"))  #738 (line in Coconut source)
    assert unsafePerformIO(runInputT(defaultSettings, getInputLine(""))) == Just("Ada")  #739 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_from_stdin)  #737 (line in Coconut source)
