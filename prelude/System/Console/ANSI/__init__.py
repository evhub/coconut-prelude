#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x48d4c3ec

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../prelude-source/System/Console/ANSI/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Console.ANSI (the ansi-terminal package): colors, the cursor, and the
screen of a terminal.

    @do
    async def warning(text: str) -> IO[Unit]:
        await setSGR([SetColor(Foreground(), Vivid(), Red()), SetConsoleIntensity(BoldIntensity())])
        await putStr(text)
        await setSGR([Reset()])
        return putStrLn("")

Each command has three forms: cursorUp(n) is an IO action, hCursorUp(h, n)
is one for another Handle, and cursorUpCode(n) is the text that does it.
Check hSupportsANSI(stdout) first if the output could be going to a file.
Rows and columns count from 0.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #18 (line in Coconut source)
import os as _os  #19 (line in Coconut source)
import re as _re  #20 (line in Coconut source)
import sys as _sys  #21 (line in Coconut source)

from prelude.base.classes import bind  #23 (line in Coconut source)
from prelude.base.io import IO  #24 (line in Coconut source)
from prelude.base.types import Just  #25 (line in Coconut source)
from prelude.base.types import Maybe  #25 (line in Coconut source)
from prelude.base.types import Unit  #25 (line in Coconut source)
from prelude.base.types import nothing  #25 (line in Coconut source)
from prelude.Data.Colour.RGBSpace import RGB  #26 (line in Coconut source)
from prelude.System.IO import hPutStr  #27 (line in Coconut source)
from prelude.System.IO import stdout  #27 (line in Coconut source)
from prelude.System.Console.ANSI.Types import *  # type: ignore  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import cursorUpCode  #29 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import cursorDownCode  #29 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import cursorForwardCode  #29 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import cursorBackwardCode  #29 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import cursorUpLineCode  #29 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import cursorDownLineCode  #29 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import setCursorColumnCode  #29 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import setCursorPositionCode  #29 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import saveCursorCode  #29 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import restoreCursorCode  #29 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import reportCursorPositionCode  #29 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import clearFromCursorToScreenEndCode  #29 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import clearFromCursorToLineEndCode  #29 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import clearFromCursorToScreenBeginningCode  #29 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import clearFromCursorToLineBeginningCode  #29 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import clearScreenCode  #29 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import clearLineCode  #29 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import enableLineWrapCode  #29 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import disableLineWrapCode  #29 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import scrollPageUpCode  #29 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import scrollPageDownCode  #29 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import useAlternateScreenBufferCode  #29 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import useNormalScreenBufferCode  #29 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import hideCursorCode  #29 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import showCursorCode  #29 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import reportLayerColorCode  #29 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import setSGRCode  #29 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import hyperlinkWithParamsCode  #29 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import hyperlinkWithIdCode  #29 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import hyperlinkCode  #29 (line in Coconut source)
from prelude.System.Console.ANSI.Codes import setTitleCode  #29 (line in Coconut source)
import prelude.System.Console.ANSI.Types as _Types  #38 (line in Coconut source)


if TYPE_CHECKING:  #41 (line in Coconut source)
    Handle = _coconut.TypeAliasType("Handle", 'T.Any')  # type: _coconut.typing.TypeAlias  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    Handle = _coconut_type_alias('Handle', 'T.Any', _coconut.globals())  #41 (line in Coconut source)



@_coconut_tco  #44 (line in Coconut source)
def cursorUp(n: int) -> IO[Unit]:  #44 (line in Coconut source)
    """
    cursorUp :: Int -> IO ()
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(stdout, cursorUpCode(n))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cursorUp)  #44 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def hCursorUp(h: Handle, n: int) -> IO[Unit]:  #51 (line in Coconut source)
    """
    hCursorUp :: Handle -> Int -> IO ()
    """  #54 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, cursorUpCode(n))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hCursorUp)  #51 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def cursorDown(n: int) -> IO[Unit]:  #58 (line in Coconut source)
    """
    cursorDown :: Int -> IO ()
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(stdout, cursorDownCode(n))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cursorDown)  #58 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def hCursorDown(h: Handle, n: int) -> IO[Unit]:  #65 (line in Coconut source)
    """
    hCursorDown :: Handle -> Int -> IO ()
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, cursorDownCode(n))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hCursorDown)  #65 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def cursorForward(n: int) -> IO[Unit]:  #72 (line in Coconut source)
    """
    cursorForward :: Int -> IO ()
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(stdout, cursorForwardCode(n))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cursorForward)  #72 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def hCursorForward(h: Handle, n: int) -> IO[Unit]:  #79 (line in Coconut source)
    """
    hCursorForward :: Handle -> Int -> IO ()
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, cursorForwardCode(n))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hCursorForward)  #79 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def cursorBackward(n: int) -> IO[Unit]:  #86 (line in Coconut source)
    """
    cursorBackward :: Int -> IO ()
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(stdout, cursorBackwardCode(n))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cursorBackward)  #86 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def hCursorBackward(h: Handle, n: int) -> IO[Unit]:  #93 (line in Coconut source)
    """
    hCursorBackward :: Handle -> Int -> IO ()
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, cursorBackwardCode(n))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hCursorBackward)  #93 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def cursorUpLine(n: int) -> IO[Unit]:  #100 (line in Coconut source)
    """
    cursorUpLine :: Int -> IO ()
    -- to the start of the line that's n lines up
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(stdout, cursorUpLineCode(n))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cursorUpLine)  #100 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def hCursorUpLine(h: Handle, n: int) -> IO[Unit]:  #108 (line in Coconut source)
    """
    hCursorUpLine :: Handle -> Int -> IO ()
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, cursorUpLineCode(n))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hCursorUpLine)  #108 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def cursorDownLine(n: int) -> IO[Unit]:  #115 (line in Coconut source)
    """
    cursorDownLine :: Int -> IO ()
    -- to the start of the line that's n lines down
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(stdout, cursorDownLineCode(n))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cursorDownLine)  #115 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def hCursorDownLine(h: Handle, n: int) -> IO[Unit]:  #123 (line in Coconut source)
    """
    hCursorDownLine :: Handle -> Int -> IO ()
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, cursorDownLineCode(n))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hCursorDownLine)  #123 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def setCursorColumn(n: int) -> IO[Unit]:  #130 (line in Coconut source)
    """
    setCursorColumn :: Int -> IO ()
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(stdout, setCursorColumnCode(n))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setCursorColumn)  #130 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def hSetCursorColumn(h: Handle, n: int) -> IO[Unit]:  #137 (line in Coconut source)
    """
    hSetCursorColumn :: Handle -> Int -> IO ()
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, setCursorColumnCode(n))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetCursorColumn)  #137 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def setCursorPosition(row: int, column: int) -> IO[Unit]:  #144 (line in Coconut source)
    """
    setCursorPosition :: Int -> Int -> IO ()
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(stdout, setCursorPositionCode(row, column))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setCursorPosition)  #144 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def hSetCursorPosition(h: Handle, row: int, column: int) -> IO[Unit]:  #151 (line in Coconut source)
    """
    hSetCursorPosition :: Handle -> Int -> Int -> IO ()
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, setCursorPositionCode(row, column))  #155 (line in Coconut source)


#: saveCursor :: IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetCursorPosition)  #151 (line in Coconut source)


saveCursor: IO[Unit] = hPutStr(stdout, saveCursorCode)  #159 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #159 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def hSaveCursor(h: Handle) -> IO[Unit]:  #162 (line in Coconut source)
    """
    hSaveCursor :: Handle -> IO ()
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, saveCursorCode)  #166 (line in Coconut source)


#: restoreCursor :: IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSaveCursor)  #162 (line in Coconut source)


restoreCursor: IO[Unit] = hPutStr(stdout, restoreCursorCode)  #170 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #170 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def hRestoreCursor(h: Handle) -> IO[Unit]:  #173 (line in Coconut source)
    """
    hRestoreCursor :: Handle -> IO ()
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, restoreCursorCode)  #177 (line in Coconut source)


#: reportCursorPosition :: IO ()
#: -- makes the terminal type the position (which getCursorPosition reads)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hRestoreCursor)  #173 (line in Coconut source)


reportCursorPosition: IO[Unit] = hPutStr(stdout, reportCursorPositionCode)  #182 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #182 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def hReportCursorPosition(h: Handle) -> IO[Unit]:  #185 (line in Coconut source)
    """
    hReportCursorPosition :: Handle -> IO ()
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, reportCursorPositionCode)  #189 (line in Coconut source)


#: clearFromCursorToScreenEnd :: IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hReportCursorPosition)  #185 (line in Coconut source)


clearFromCursorToScreenEnd: IO[Unit] = hPutStr(stdout, clearFromCursorToScreenEndCode)  #193 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #193 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def hClearFromCursorToScreenEnd(h: Handle) -> IO[Unit]:  #196 (line in Coconut source)
    """
    hClearFromCursorToScreenEnd :: Handle -> IO ()
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, clearFromCursorToScreenEndCode)  #200 (line in Coconut source)


#: clearFromCursorToLineEnd :: IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hClearFromCursorToScreenEnd)  #196 (line in Coconut source)


clearFromCursorToLineEnd: IO[Unit] = hPutStr(stdout, clearFromCursorToLineEndCode)  #204 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #204 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def hClearFromCursorToLineEnd(h: Handle) -> IO[Unit]:  #207 (line in Coconut source)
    """
    hClearFromCursorToLineEnd :: Handle -> IO ()
    """  #210 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, clearFromCursorToLineEndCode)  #211 (line in Coconut source)


#: clearFromCursorToScreenBeginning :: IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hClearFromCursorToLineEnd)  #207 (line in Coconut source)


clearFromCursorToScreenBeginning: IO[Unit] = hPutStr(stdout, clearFromCursorToScreenBeginningCode)  #215 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #215 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def hClearFromCursorToScreenBeginning(h: Handle) -> IO[Unit]:  #218 (line in Coconut source)
    """
    hClearFromCursorToScreenBeginning :: Handle -> IO ()
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, clearFromCursorToScreenBeginningCode)  #222 (line in Coconut source)


#: clearFromCursorToLineBeginning :: IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hClearFromCursorToScreenBeginning)  #218 (line in Coconut source)


clearFromCursorToLineBeginning: IO[Unit] = hPutStr(stdout, clearFromCursorToLineBeginningCode)  #226 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #226 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def hClearFromCursorToLineBeginning(h: Handle) -> IO[Unit]:  #229 (line in Coconut source)
    """
    hClearFromCursorToLineBeginning :: Handle -> IO ()
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, clearFromCursorToLineBeginningCode)  #233 (line in Coconut source)


#: clearScreen :: IO ()
#: -- (without moving the cursor)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hClearFromCursorToLineBeginning)  #229 (line in Coconut source)


clearScreen: IO[Unit] = hPutStr(stdout, clearScreenCode)  #238 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #238 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def hClearScreen(h: Handle) -> IO[Unit]:  #241 (line in Coconut source)
    """
    hClearScreen :: Handle -> IO ()
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, clearScreenCode)  #245 (line in Coconut source)


#: clearLine :: IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hClearScreen)  #241 (line in Coconut source)


clearLine: IO[Unit] = hPutStr(stdout, clearLineCode)  #249 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #249 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def hClearLine(h: Handle) -> IO[Unit]:  #252 (line in Coconut source)
    """
    hClearLine :: Handle -> IO ()
    """  #255 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, clearLineCode)  #256 (line in Coconut source)


#: enableLineWrap :: IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hClearLine)  #252 (line in Coconut source)


enableLineWrap: IO[Unit] = hPutStr(stdout, enableLineWrapCode)  #260 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #260 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def hEnableLineWrap(h: Handle) -> IO[Unit]:  #263 (line in Coconut source)
    """
    hEnableLineWrap :: Handle -> IO ()
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, enableLineWrapCode)  #267 (line in Coconut source)


#: disableLineWrap :: IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hEnableLineWrap)  #263 (line in Coconut source)


disableLineWrap: IO[Unit] = hPutStr(stdout, disableLineWrapCode)  #271 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #271 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def hDisableLineWrap(h: Handle) -> IO[Unit]:  #274 (line in Coconut source)
    """
    hDisableLineWrap :: Handle -> IO ()
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, disableLineWrapCode)  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hDisableLineWrap)  #274 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def scrollPageUp(n: int) -> IO[Unit]:  #281 (line in Coconut source)
    """
    scrollPageUp :: Int -> IO ()
    """  #284 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(stdout, scrollPageUpCode(n))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scrollPageUp)  #281 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def hScrollPageUp(h: Handle, n: int) -> IO[Unit]:  #288 (line in Coconut source)
    """
    hScrollPageUp :: Handle -> Int -> IO ()
    """  #291 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, scrollPageUpCode(n))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hScrollPageUp)  #288 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def scrollPageDown(n: int) -> IO[Unit]:  #295 (line in Coconut source)
    """
    scrollPageDown :: Int -> IO ()
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(stdout, scrollPageDownCode(n))  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scrollPageDown)  #295 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def hScrollPageDown(h: Handle, n: int) -> IO[Unit]:  #302 (line in Coconut source)
    """
    hScrollPageDown :: Handle -> Int -> IO ()
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, scrollPageDownCode(n))  #306 (line in Coconut source)


#: useAlternateScreenBuffer :: IO ()
#: -- a screen that goes away again, for full-screen programs
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hScrollPageDown)  #302 (line in Coconut source)


useAlternateScreenBuffer: IO[Unit] = hPutStr(stdout, useAlternateScreenBufferCode)  #311 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #311 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def hUseAlternateScreenBuffer(h: Handle) -> IO[Unit]:  #314 (line in Coconut source)
    """
    hUseAlternateScreenBuffer :: Handle -> IO ()
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, useAlternateScreenBufferCode)  #318 (line in Coconut source)


#: useNormalScreenBuffer :: IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hUseAlternateScreenBuffer)  #314 (line in Coconut source)


useNormalScreenBuffer: IO[Unit] = hPutStr(stdout, useNormalScreenBufferCode)  #322 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #322 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def hUseNormalScreenBuffer(h: Handle) -> IO[Unit]:  #325 (line in Coconut source)
    """
    hUseNormalScreenBuffer :: Handle -> IO ()
    """  #328 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, useNormalScreenBufferCode)  #329 (line in Coconut source)


#: hideCursor :: IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hUseNormalScreenBuffer)  #325 (line in Coconut source)


hideCursor: IO[Unit] = hPutStr(stdout, hideCursorCode)  #333 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #333 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def hHideCursor(h: Handle) -> IO[Unit]:  #336 (line in Coconut source)
    """
    hHideCursor :: Handle -> IO ()
    """  #339 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, hideCursorCode)  #340 (line in Coconut source)


#: showCursor :: IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hHideCursor)  #336 (line in Coconut source)


showCursor: IO[Unit] = hPutStr(stdout, showCursorCode)  #344 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #344 (line in Coconut source)


@_coconut_tco  #347 (line in Coconut source)
def hShowCursor(h: Handle) -> IO[Unit]:  #347 (line in Coconut source)
    """
    hShowCursor :: Handle -> IO ()
    """  #350 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, showCursorCode)  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hShowCursor)  #347 (line in Coconut source)


@_coconut_tco  #354 (line in Coconut source)
def reportLayerColor(layer: _Types.ConsoleLayer) -> IO[Unit]:  #354 (line in Coconut source)
    """
    reportLayerColor :: ConsoleLayer -> IO ()
    """  #357 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(stdout, reportLayerColorCode(layer))  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reportLayerColor)  #354 (line in Coconut source)


@_coconut_tco  #361 (line in Coconut source)
def hReportLayerColor(h: Handle, layer: _Types.ConsoleLayer) -> IO[Unit]:  #361 (line in Coconut source)
    """
    hReportLayerColor :: Handle -> ConsoleLayer -> IO ()
    """  #364 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, reportLayerColorCode(layer))  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hReportLayerColor)  #361 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def setSGR(sgrs: _coconut.typing.Iterable[_Types.SGR]) -> IO[Unit]:  #368 (line in Coconut source)
    """
    setSGR :: [SGR] -> IO ()
    """  #371 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(stdout, setSGRCode(sgrs))  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSGR)  #368 (line in Coconut source)


@_coconut_tco  #375 (line in Coconut source)
def hSetSGR(h: Handle, sgrs: _coconut.typing.Iterable[_Types.SGR]) -> IO[Unit]:  #375 (line in Coconut source)
    """
    hSetSGR :: Handle -> [SGR] -> IO ()
    """  #378 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, setSGRCode(sgrs))  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetSGR)  #375 (line in Coconut source)


@_coconut_tco  #382 (line in Coconut source)
def hyperlinkWithParams(params: T.Any, uri: str, text: str) -> IO[Unit]:  #382 (line in Coconut source)
    """
    hyperlinkWithParams :: [(String, String)] -> String -> String -> IO ()
    """  #385 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(stdout, hyperlinkWithParamsCode(params, uri, text))  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hyperlinkWithParams)  #382 (line in Coconut source)


@_coconut_tco  #389 (line in Coconut source)
def hHyperlinkWithParams(h: Handle, params: T.Any, uri: str, text: str) -> IO[Unit]:  #389 (line in Coconut source)
    """
    hHyperlinkWithParams :: Handle -> [(String, String)] -> String -> String -> IO ()
    """  #392 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, hyperlinkWithParamsCode(params, uri, text))  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hHyperlinkWithParams)  #389 (line in Coconut source)


@_coconut_tco  #396 (line in Coconut source)
def hyperlinkWithId(link_id: str, uri: str, text: str) -> IO[Unit]:  #396 (line in Coconut source)
    """
    hyperlinkWithId :: String -> String -> String -> IO ()
    -- links with the same id are highlighted together
    """  #400 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(stdout, hyperlinkWithIdCode(link_id, uri, text))  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hyperlinkWithId)  #396 (line in Coconut source)


@_coconut_tco  #404 (line in Coconut source)
def hHyperlinkWithId(h: Handle, link_id: str, uri: str, text: str) -> IO[Unit]:  #404 (line in Coconut source)
    """
    hHyperlinkWithId :: Handle -> String -> String -> String -> IO ()
    """  #407 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, hyperlinkWithIdCode(link_id, uri, text))  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hHyperlinkWithId)  #404 (line in Coconut source)


@_coconut_tco  #411 (line in Coconut source)
def hyperlink(uri: str, text: str) -> IO[Unit]:  #411 (line in Coconut source)
    """
    hyperlink :: String -> String -> IO ()
    """  #414 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(stdout, hyperlinkCode(uri, text))  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hyperlink)  #411 (line in Coconut source)


@_coconut_tco  #418 (line in Coconut source)
def hHyperlink(h: Handle, uri: str, text: str) -> IO[Unit]:  #418 (line in Coconut source)
    """
    hHyperlink :: Handle -> String -> String -> IO ()
    """  #421 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, hyperlinkCode(uri, text))  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hHyperlink)  #418 (line in Coconut source)


@_coconut_tco  #425 (line in Coconut source)
def setTitle(title: str) -> IO[Unit]:  #425 (line in Coconut source)
    """
    setTitle :: String -> IO ()
    """  #428 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(stdout, setTitleCode(title))  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setTitle)  #425 (line in Coconut source)


@_coconut_tco  #432 (line in Coconut source)
def hSetTitle(h: Handle, title: str) -> IO[Unit]:  #432 (line in Coconut source)
    """
    hSetTitle :: Handle -> String -> IO ()
    """  #435 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, setTitleCode(title))  #436 (line in Coconut source)


# What a terminal can do, and says:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetTitle)  #432 (line in Coconut source)


@_coconut_tco  #442 (line in Coconut source)
def hSupportsANSI(h: Handle) -> IO[bool]:  #442 (line in Coconut source)
    """
    hSupportsANSI :: Handle -> IO Bool
    -- whether h is a terminal, and not a "dumb" one
    """  #446 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: h.isatty() and _os.environ.get("TERM") != "dumb")  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSupportsANSI)  #442 (line in Coconut source)


hNowSupportsANSI = hSupportsANSI  #450 (line in Coconut source)
hSupportsANSIColor = hSupportsANSI  #451 (line in Coconut source)


@_coconut_tco  #454 (line in Coconut source)
def hGetTerminalSize(h: Handle) -> IO[Maybe[(_coconut.typing.Tuple[int, int])]]:  #454 (line in Coconut source)
    """
    hGetTerminalSize :: Handle -> IO (Maybe (Int, Int))
    -- how many rows and columns, or Nothing if h isn't a terminal
    """  #458 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _size(h))  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetTerminalSize)  #454 (line in Coconut source)


@_coconut_tco  #462 (line in Coconut source)
def _size(h: Handle) -> Maybe[(_coconut.typing.Tuple[int, int])]:  #462 (line in Coconut source)
    try:  #463 (line in Coconut source)
        columns, lines = _os.get_terminal_size(h.fileno())  #464 (line in Coconut source)
    except (OSError, ValueError):  #465 (line in Coconut source)
        return nothing  #466 (line in Coconut source)
    return _coconut_tail_call_of(Just)((lines, columns))  #467 (line in Coconut source)


#: getTerminalSize :: IO (Maybe (Int, Int))
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_size)  #462 (line in Coconut source)


getTerminalSize: IO[Maybe[(_coconut.typing.Tuple[int, int])]] = hGetTerminalSize(stdout)  #471 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #471 (line in Coconut source)


@_coconut_tco  #474 (line in Coconut source)
def cursorPosition(text: str) -> Maybe[(_coconut.typing.Tuple[int, int])]:  #474 (line in Coconut source)
    """
    cursorPosition :: ReadP (Int, Int)
    -- the position in what a terminal types for reportCursorPosition
    """  #478 (line in Coconut source)
    _coconut_where_m_0 = _re.search(r"\x1b\[(\d+);(\d+)R", text)  #480 (line in Coconut source)


    if _coconut_where_m_0 is None:  #479 (line in Coconut source)
        return nothing  #479 (line in Coconut source)
    return _coconut_tail_call_of(Just)((int(_coconut_where_m_0[1]) - 1, int(_coconut_where_m_0[2]) - 1))  #479 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(cursorPosition)  #474 (line in Coconut source)


@_coconut_tco  #483 (line in Coconut source)
def layerColor(text: str) -> Maybe[RGB[int]]:  #483 (line in Coconut source)
    """
    layerColor :: ConsoleLayer -> ReadP (RGB Word16)
    -- the color in what a terminal types for reportLayerColor, with each
    --  part from 0 to 65535
    """  #488 (line in Coconut source)
    _coconut_where_m_1 = _re.search(r"\x1b\]1[01];rgb:([0-9a-fA-F]{1,4})/([0-9a-fA-F]{1,4})/([0-9a-fA-F]{1,4})", text)  #490 (line in Coconut source)


    if _coconut_where_m_1 is None:  #489 (line in Coconut source)
        return nothing  #489 (line in Coconut source)
    return _coconut_tail_call_of(Just)(RGB(*[int(x, 16) * 0xFFFF // (16**len(x) - 1) for x in _coconut_where_m_1.groups()]))  #489 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(layerColor)  #483 (line in Coconut source)


def _asked(h: Handle, code: str, end: _coconut.typing.Union[str, T.Tuple[str, ...]]) -> str:  #493 (line in Coconut source)
    """What the terminal types when code is written to h, up to end, or nothing if it doesn't answer."""  #494 (line in Coconut source)
    if _os.name == "nt" or not _sys.stdin.isatty():  #495 (line in Coconut source)
        return ""  #496 (line in Coconut source)
    import termios  #497 (line in Coconut source)
    import tty  #498 (line in Coconut source)
    fd = _sys.stdin.fileno()  #499 (line in Coconut source)
    before = termios.tcgetattr(fd)  #500 (line in Coconut source)
    try:  #501 (line in Coconut source)
        tty.setcbreak(fd)  #502 (line in Coconut source)
        h.write(code)  #503 (line in Coconut source)
        h.flush()  #504 (line in Coconut source)
        return _typed(fd, end, "")  #505 (line in Coconut source)
    finally:  #506 (line in Coconut source)
        termios.tcsetattr(fd, termios.TCSANOW, before)  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_asked)  #493 (line in Coconut source)


@_coconut_tco  #510 (line in Coconut source)
def _typed(fd: int, end: _coconut.typing.Union[str, T.Tuple[str, ...]], so_far: str) -> str:  #510 (line in Coconut source)
    while True:  #510 (line in Coconut source)
        import select  #511 (line in Coconut source)
        if so_far.endswith(end) or not select.select([fd,], [], [], 0.5)[0]:  #512 (line in Coconut source)
            return so_far  #513 (line in Coconut source)
        try:  #514 (line in Coconut source)
            _coconut_tre_check_0 = _typed is _coconut_recursive_func_0  #514 (line in Coconut source)
        except _coconut.NameError:  #514 (line in Coconut source)
            _coconut_tre_check_0 = False  #514 (line in Coconut source)
        if _coconut_tre_check_0:  #514 (line in Coconut source)
            (fd, end, so_far,) = (fd, end, so_far + _os.read(fd, 1).decode("latin-1"),)  #514 (line in Coconut source)
            continue  #514 (line in Coconut source)
        else:  #514 (line in Coconut source)
            return _coconut_tail_call_of(_typed)(fd, end, so_far + _os.read(fd, 1).decode("latin-1"))  #514 (line in Coconut source)
        return None  #510 (line in Coconut source)


_coconut_recursive_func_0 = _typed  #510 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_typed)  #510 (line in Coconut source)


@_coconut_tco  #517 (line in Coconut source)
def hGetCursorPosition(h: Handle) -> IO[Maybe[(_coconut.typing.Tuple[int, int])]]:  #517 (line in Coconut source)
    """
    hGetCursorPosition :: Handle -> IO (Maybe (Int, Int))
    -- the row and column of the cursor, or Nothing if it's not a terminal
    --  that says; anything typed just before could be lost
    """  #522 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: cursorPosition(_asked(h, reportCursorPositionCode, "R")) if h.isatty() else nothing)  #523 (line in Coconut source)


#: getCursorPosition :: IO (Maybe (Int, Int))
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetCursorPosition)  #517 (line in Coconut source)


getCursorPosition: IO[Maybe[(_coconut.typing.Tuple[int, int])]] = (bind)(IO(lambda: stdout), hGetCursorPosition)  #527 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #527 (line in Coconut source)


@_coconut_tco  #530 (line in Coconut source)
def hGetLayerColor(h: Handle, layer: _Types.ConsoleLayer) -> IO[Maybe[RGB[int]]]:  #530 (line in Coconut source)
    """
    hGetLayerColor :: Handle -> ConsoleLayer -> IO (Maybe (RGB Word16))
    -- the terminal's own color for text or for what's behind it
    """  #534 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #535 (line in Coconut source)
        lambda: layerColor(_asked(h, reportLayerColorCode(layer), ("\\", "\a"))) if h.isatty() and reportLayerColorCode(  #536 (line in Coconut source)
            layer  #537 (line in Coconut source)
        ) else nothing)  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetLayerColor)  #530 (line in Coconut source)


@_coconut_tco  #542 (line in Coconut source)
def getLayerColor(layer: _Types.ConsoleLayer) -> IO[Maybe[RGB[int]]]:  #542 (line in Coconut source)
    """
    getLayerColor :: ConsoleLayer -> IO (Maybe (RGB Word16))
    """  #545 (line in Coconut source)
    return _coconut_tail_call_of(hGetLayerColor)(stdout, layer)  #546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getLayerColor)  #542 (line in Coconut source)


__all__ = [  #549 (line in Coconut source)
    "cursorUp",  #550 (line in Coconut source)
    "hCursorUp",  #551 (line in Coconut source)
    "cursorUpCode",  #552 (line in Coconut source)
    "cursorDown",  #553 (line in Coconut source)
    "hCursorDown",  #554 (line in Coconut source)
    "cursorDownCode",  #555 (line in Coconut source)
    "cursorForward",  #556 (line in Coconut source)
    "hCursorForward",  #557 (line in Coconut source)
    "cursorForwardCode",  #558 (line in Coconut source)
    "cursorBackward",  #559 (line in Coconut source)
    "hCursorBackward",  #560 (line in Coconut source)
    "cursorBackwardCode",  #561 (line in Coconut source)
    "cursorUpLine",  #562 (line in Coconut source)
    "hCursorUpLine",  #563 (line in Coconut source)
    "cursorUpLineCode",  #564 (line in Coconut source)
    "cursorDownLine",  #565 (line in Coconut source)
    "hCursorDownLine",  #566 (line in Coconut source)
    "cursorDownLineCode",  #567 (line in Coconut source)
    "setCursorColumn",  #568 (line in Coconut source)
    "hSetCursorColumn",  #569 (line in Coconut source)
    "setCursorColumnCode",  #570 (line in Coconut source)
    "setCursorPosition",  #571 (line in Coconut source)
    "hSetCursorPosition",  #572 (line in Coconut source)
    "setCursorPositionCode",  #573 (line in Coconut source)
    "saveCursor",  #574 (line in Coconut source)
    "hSaveCursor",  #575 (line in Coconut source)
    "saveCursorCode",  #576 (line in Coconut source)
    "restoreCursor",  #577 (line in Coconut source)
    "hRestoreCursor",  #578 (line in Coconut source)
    "restoreCursorCode",  #579 (line in Coconut source)
    "reportCursorPosition",  #580 (line in Coconut source)
    "hReportCursorPosition",  #581 (line in Coconut source)
    "reportCursorPositionCode",  #582 (line in Coconut source)
    "clearFromCursorToScreenEnd",  #583 (line in Coconut source)
    "hClearFromCursorToScreenEnd",  #584 (line in Coconut source)
    "clearFromCursorToScreenEndCode",  #585 (line in Coconut source)
    "clearFromCursorToLineEnd",  #586 (line in Coconut source)
    "hClearFromCursorToLineEnd",  #587 (line in Coconut source)
    "clearFromCursorToLineEndCode",  #588 (line in Coconut source)
    "clearFromCursorToScreenBeginning",  #589 (line in Coconut source)
    "hClearFromCursorToScreenBeginning",  #590 (line in Coconut source)
    "clearFromCursorToScreenBeginningCode",  #591 (line in Coconut source)
    "clearFromCursorToLineBeginning",  #592 (line in Coconut source)
    "hClearFromCursorToLineBeginning",  #593 (line in Coconut source)
    "clearFromCursorToLineBeginningCode",  #594 (line in Coconut source)
    "clearScreen",  #595 (line in Coconut source)
    "hClearScreen",  #596 (line in Coconut source)
    "clearScreenCode",  #597 (line in Coconut source)
    "clearLine",  #598 (line in Coconut source)
    "hClearLine",  #599 (line in Coconut source)
    "clearLineCode",  #600 (line in Coconut source)
    "enableLineWrap",  #601 (line in Coconut source)
    "hEnableLineWrap",  #602 (line in Coconut source)
    "enableLineWrapCode",  #603 (line in Coconut source)
    "disableLineWrap",  #604 (line in Coconut source)
    "hDisableLineWrap",  #605 (line in Coconut source)
    "disableLineWrapCode",  #606 (line in Coconut source)
    "scrollPageUp",  #607 (line in Coconut source)
    "hScrollPageUp",  #608 (line in Coconut source)
    "scrollPageUpCode",  #609 (line in Coconut source)
    "scrollPageDown",  #610 (line in Coconut source)
    "hScrollPageDown",  #611 (line in Coconut source)
    "scrollPageDownCode",  #612 (line in Coconut source)
    "useAlternateScreenBuffer",  #613 (line in Coconut source)
    "hUseAlternateScreenBuffer",  #614 (line in Coconut source)
    "useAlternateScreenBufferCode",  #615 (line in Coconut source)
    "useNormalScreenBuffer",  #616 (line in Coconut source)
    "hUseNormalScreenBuffer",  #617 (line in Coconut source)
    "useNormalScreenBufferCode",  #618 (line in Coconut source)
    "hideCursor",  #619 (line in Coconut source)
    "hHideCursor",  #620 (line in Coconut source)
    "hideCursorCode",  #621 (line in Coconut source)
    "showCursor",  #622 (line in Coconut source)
    "hShowCursor",  #623 (line in Coconut source)
    "showCursorCode",  #624 (line in Coconut source)
    "reportLayerColor",  #625 (line in Coconut source)
    "hReportLayerColor",  #626 (line in Coconut source)
    "reportLayerColorCode",  #627 (line in Coconut source)
    "setSGR",  #628 (line in Coconut source)
    "hSetSGR",  #629 (line in Coconut source)
    "setSGRCode",  #630 (line in Coconut source)
    "hyperlinkWithParams",  #631 (line in Coconut source)
    "hHyperlinkWithParams",  #632 (line in Coconut source)
    "hyperlinkWithParamsCode",  #633 (line in Coconut source)
    "hyperlinkWithId",  #634 (line in Coconut source)
    "hHyperlinkWithId",  #635 (line in Coconut source)
    "hyperlinkWithIdCode",  #636 (line in Coconut source)
    "hyperlink",  #637 (line in Coconut source)
    "hHyperlink",  #638 (line in Coconut source)
    "hyperlinkCode",  #639 (line in Coconut source)
    "setTitle",  #640 (line in Coconut source)
    "hSetTitle",  #641 (line in Coconut source)
    "setTitleCode",  #642 (line in Coconut source)
    "hSupportsANSI",  #643 (line in Coconut source)
    "hNowSupportsANSI",  #644 (line in Coconut source)
    "hSupportsANSIColor",  #645 (line in Coconut source)
    "getTerminalSize",  #646 (line in Coconut source)
    "hGetTerminalSize",  #647 (line in Coconut source)
    "cursorPosition",  #648 (line in Coconut source)
    "layerColor",  #649 (line in Coconut source)
    "getCursorPosition",  #650 (line in Coconut source)
    "hGetCursorPosition",  #651 (line in Coconut source)
    "getLayerColor",  #652 (line in Coconut source)
    "hGetLayerColor"]  #653 (line in Coconut source)
__all__.extend(_Types.__all__)  # NOQA (re-exported; pyright reads this form)  #655 (line in Coconut source)
