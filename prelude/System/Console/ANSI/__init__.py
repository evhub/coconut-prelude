#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xef42fb64

# Compiled with Coconut version 3.4.0-post_dev38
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
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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
import prelude.System.Console.ANSI.Types as _Types  #62 (line in Coconut source)


if TYPE_CHECKING:  #65 (line in Coconut source)
    Handle = _coconut.TypeAliasType("Handle", 'T.Any')  # type: _coconut.typing.TypeAlias  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    Handle = _coconut_type_alias('Handle', 'T.Any', _coconut.globals())  #65 (line in Coconut source)



@_coconut_tco  #68 (line in Coconut source)
def cursorUp(n: int) -> IO[Unit]:  #68 (line in Coconut source)
    """
    cursorUp :: Int -> IO ()
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(stdout, cursorUpCode(n))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cursorUp)  #68 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def hCursorUp(h: Handle, n: int) -> IO[Unit]:  #75 (line in Coconut source)
    """
    hCursorUp :: Handle -> Int -> IO ()
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, cursorUpCode(n))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hCursorUp)  #75 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def cursorDown(n: int) -> IO[Unit]:  #82 (line in Coconut source)
    """
    cursorDown :: Int -> IO ()
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(stdout, cursorDownCode(n))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cursorDown)  #82 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def hCursorDown(h: Handle, n: int) -> IO[Unit]:  #89 (line in Coconut source)
    """
    hCursorDown :: Handle -> Int -> IO ()
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, cursorDownCode(n))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hCursorDown)  #89 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def cursorForward(n: int) -> IO[Unit]:  #96 (line in Coconut source)
    """
    cursorForward :: Int -> IO ()
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(stdout, cursorForwardCode(n))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cursorForward)  #96 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def hCursorForward(h: Handle, n: int) -> IO[Unit]:  #103 (line in Coconut source)
    """
    hCursorForward :: Handle -> Int -> IO ()
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, cursorForwardCode(n))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hCursorForward)  #103 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def cursorBackward(n: int) -> IO[Unit]:  #110 (line in Coconut source)
    """
    cursorBackward :: Int -> IO ()
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(stdout, cursorBackwardCode(n))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cursorBackward)  #110 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def hCursorBackward(h: Handle, n: int) -> IO[Unit]:  #117 (line in Coconut source)
    """
    hCursorBackward :: Handle -> Int -> IO ()
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, cursorBackwardCode(n))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hCursorBackward)  #117 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def cursorUpLine(n: int) -> IO[Unit]:  #124 (line in Coconut source)
    """
    cursorUpLine :: Int -> IO ()
    -- to the start of the line that's n lines up
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(stdout, cursorUpLineCode(n))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cursorUpLine)  #124 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def hCursorUpLine(h: Handle, n: int) -> IO[Unit]:  #132 (line in Coconut source)
    """
    hCursorUpLine :: Handle -> Int -> IO ()
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, cursorUpLineCode(n))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hCursorUpLine)  #132 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def cursorDownLine(n: int) -> IO[Unit]:  #139 (line in Coconut source)
    """
    cursorDownLine :: Int -> IO ()
    -- to the start of the line that's n lines down
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(stdout, cursorDownLineCode(n))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cursorDownLine)  #139 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def hCursorDownLine(h: Handle, n: int) -> IO[Unit]:  #147 (line in Coconut source)
    """
    hCursorDownLine :: Handle -> Int -> IO ()
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, cursorDownLineCode(n))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hCursorDownLine)  #147 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def setCursorColumn(n: int) -> IO[Unit]:  #154 (line in Coconut source)
    """
    setCursorColumn :: Int -> IO ()
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(stdout, setCursorColumnCode(n))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setCursorColumn)  #154 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def hSetCursorColumn(h: Handle, n: int) -> IO[Unit]:  #161 (line in Coconut source)
    """
    hSetCursorColumn :: Handle -> Int -> IO ()
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, setCursorColumnCode(n))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetCursorColumn)  #161 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def setCursorPosition(row: int, column: int) -> IO[Unit]:  #168 (line in Coconut source)
    """
    setCursorPosition :: Int -> Int -> IO ()
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(stdout, setCursorPositionCode(row, column))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setCursorPosition)  #168 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def hSetCursorPosition(h: Handle, row: int, column: int) -> IO[Unit]:  #175 (line in Coconut source)
    """
    hSetCursorPosition :: Handle -> Int -> Int -> IO ()
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, setCursorPositionCode(row, column))  #179 (line in Coconut source)


#: saveCursor :: IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetCursorPosition)  #175 (line in Coconut source)


saveCursor: IO[Unit] = hPutStr(stdout, saveCursorCode)  #183 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #183 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def hSaveCursor(h: Handle) -> IO[Unit]:  #186 (line in Coconut source)
    """
    hSaveCursor :: Handle -> IO ()
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, saveCursorCode)  #190 (line in Coconut source)


#: restoreCursor :: IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSaveCursor)  #186 (line in Coconut source)


restoreCursor: IO[Unit] = hPutStr(stdout, restoreCursorCode)  #194 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #194 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def hRestoreCursor(h: Handle) -> IO[Unit]:  #197 (line in Coconut source)
    """
    hRestoreCursor :: Handle -> IO ()
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, restoreCursorCode)  #201 (line in Coconut source)


#: reportCursorPosition :: IO ()
#: -- makes the terminal type the position (which getCursorPosition reads)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hRestoreCursor)  #197 (line in Coconut source)


reportCursorPosition: IO[Unit] = hPutStr(stdout, reportCursorPositionCode)  #206 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #206 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def hReportCursorPosition(h: Handle) -> IO[Unit]:  #209 (line in Coconut source)
    """
    hReportCursorPosition :: Handle -> IO ()
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, reportCursorPositionCode)  #213 (line in Coconut source)


#: clearFromCursorToScreenEnd :: IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hReportCursorPosition)  #209 (line in Coconut source)


clearFromCursorToScreenEnd: IO[Unit] = hPutStr(stdout, clearFromCursorToScreenEndCode)  #217 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #217 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def hClearFromCursorToScreenEnd(h: Handle) -> IO[Unit]:  #220 (line in Coconut source)
    """
    hClearFromCursorToScreenEnd :: Handle -> IO ()
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, clearFromCursorToScreenEndCode)  #224 (line in Coconut source)


#: clearFromCursorToLineEnd :: IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hClearFromCursorToScreenEnd)  #220 (line in Coconut source)


clearFromCursorToLineEnd: IO[Unit] = hPutStr(stdout, clearFromCursorToLineEndCode)  #228 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #228 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def hClearFromCursorToLineEnd(h: Handle) -> IO[Unit]:  #231 (line in Coconut source)
    """
    hClearFromCursorToLineEnd :: Handle -> IO ()
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, clearFromCursorToLineEndCode)  #235 (line in Coconut source)


#: clearFromCursorToScreenBeginning :: IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hClearFromCursorToLineEnd)  #231 (line in Coconut source)


clearFromCursorToScreenBeginning: IO[Unit] = hPutStr(  #239 (line in Coconut source)
    stdout, clearFromCursorToScreenBeginningCode)  #240 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #239 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def hClearFromCursorToScreenBeginning(h: Handle) -> IO[Unit]:  #244 (line in Coconut source)
    """
    hClearFromCursorToScreenBeginning :: Handle -> IO ()
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, clearFromCursorToScreenBeginningCode)  #248 (line in Coconut source)


#: clearFromCursorToLineBeginning :: IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hClearFromCursorToScreenBeginning)  #244 (line in Coconut source)


clearFromCursorToLineBeginning: IO[Unit] = hPutStr(  #252 (line in Coconut source)
    stdout, clearFromCursorToLineBeginningCode)  #253 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #252 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def hClearFromCursorToLineBeginning(h: Handle) -> IO[Unit]:  #257 (line in Coconut source)
    """
    hClearFromCursorToLineBeginning :: Handle -> IO ()
    """  #260 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, clearFromCursorToLineBeginningCode)  #261 (line in Coconut source)


#: clearScreen :: IO ()
#: -- (without moving the cursor)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hClearFromCursorToLineBeginning)  #257 (line in Coconut source)


clearScreen: IO[Unit] = hPutStr(stdout, clearScreenCode)  #266 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #266 (line in Coconut source)


@_coconut_tco  #269 (line in Coconut source)
def hClearScreen(h: Handle) -> IO[Unit]:  #269 (line in Coconut source)
    """
    hClearScreen :: Handle -> IO ()
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, clearScreenCode)  #273 (line in Coconut source)


#: clearLine :: IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hClearScreen)  #269 (line in Coconut source)


clearLine: IO[Unit] = hPutStr(stdout, clearLineCode)  #277 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #277 (line in Coconut source)


@_coconut_tco  #280 (line in Coconut source)
def hClearLine(h: Handle) -> IO[Unit]:  #280 (line in Coconut source)
    """
    hClearLine :: Handle -> IO ()
    """  #283 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, clearLineCode)  #284 (line in Coconut source)


#: enableLineWrap :: IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hClearLine)  #280 (line in Coconut source)


enableLineWrap: IO[Unit] = hPutStr(stdout, enableLineWrapCode)  #288 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #288 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def hEnableLineWrap(h: Handle) -> IO[Unit]:  #291 (line in Coconut source)
    """
    hEnableLineWrap :: Handle -> IO ()
    """  #294 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, enableLineWrapCode)  #295 (line in Coconut source)


#: disableLineWrap :: IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hEnableLineWrap)  #291 (line in Coconut source)


disableLineWrap: IO[Unit] = hPutStr(stdout, disableLineWrapCode)  #299 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #299 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def hDisableLineWrap(h: Handle) -> IO[Unit]:  #302 (line in Coconut source)
    """
    hDisableLineWrap :: Handle -> IO ()
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, disableLineWrapCode)  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hDisableLineWrap)  #302 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def scrollPageUp(n: int) -> IO[Unit]:  #309 (line in Coconut source)
    """
    scrollPageUp :: Int -> IO ()
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(stdout, scrollPageUpCode(n))  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scrollPageUp)  #309 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def hScrollPageUp(h: Handle, n: int) -> IO[Unit]:  #316 (line in Coconut source)
    """
    hScrollPageUp :: Handle -> Int -> IO ()
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, scrollPageUpCode(n))  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hScrollPageUp)  #316 (line in Coconut source)


@_coconut_tco  #323 (line in Coconut source)
def scrollPageDown(n: int) -> IO[Unit]:  #323 (line in Coconut source)
    """
    scrollPageDown :: Int -> IO ()
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(stdout, scrollPageDownCode(n))  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scrollPageDown)  #323 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def hScrollPageDown(h: Handle, n: int) -> IO[Unit]:  #330 (line in Coconut source)
    """
    hScrollPageDown :: Handle -> Int -> IO ()
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, scrollPageDownCode(n))  #334 (line in Coconut source)


#: useAlternateScreenBuffer :: IO ()
#: -- a screen that goes away again, for full-screen programs
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hScrollPageDown)  #330 (line in Coconut source)


useAlternateScreenBuffer: IO[Unit] = hPutStr(stdout, useAlternateScreenBufferCode)  #339 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #339 (line in Coconut source)


@_coconut_tco  #342 (line in Coconut source)
def hUseAlternateScreenBuffer(h: Handle) -> IO[Unit]:  #342 (line in Coconut source)
    """
    hUseAlternateScreenBuffer :: Handle -> IO ()
    """  #345 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, useAlternateScreenBufferCode)  #346 (line in Coconut source)


#: useNormalScreenBuffer :: IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hUseAlternateScreenBuffer)  #342 (line in Coconut source)


useNormalScreenBuffer: IO[Unit] = hPutStr(stdout, useNormalScreenBufferCode)  #350 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #350 (line in Coconut source)


@_coconut_tco  #353 (line in Coconut source)
def hUseNormalScreenBuffer(h: Handle) -> IO[Unit]:  #353 (line in Coconut source)
    """
    hUseNormalScreenBuffer :: Handle -> IO ()
    """  #356 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, useNormalScreenBufferCode)  #357 (line in Coconut source)


#: hideCursor :: IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hUseNormalScreenBuffer)  #353 (line in Coconut source)


hideCursor: IO[Unit] = hPutStr(stdout, hideCursorCode)  #361 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #361 (line in Coconut source)


@_coconut_tco  #364 (line in Coconut source)
def hHideCursor(h: Handle) -> IO[Unit]:  #364 (line in Coconut source)
    """
    hHideCursor :: Handle -> IO ()
    """  #367 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, hideCursorCode)  #368 (line in Coconut source)


#: showCursor :: IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hHideCursor)  #364 (line in Coconut source)


showCursor: IO[Unit] = hPutStr(stdout, showCursorCode)  #372 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #372 (line in Coconut source)


@_coconut_tco  #375 (line in Coconut source)
def hShowCursor(h: Handle) -> IO[Unit]:  #375 (line in Coconut source)
    """
    hShowCursor :: Handle -> IO ()
    """  #378 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, showCursorCode)  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hShowCursor)  #375 (line in Coconut source)


@_coconut_tco  #382 (line in Coconut source)
def reportLayerColor(layer: _Types.ConsoleLayer) -> IO[Unit]:  #382 (line in Coconut source)
    """
    reportLayerColor :: ConsoleLayer -> IO ()
    """  #385 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(stdout, reportLayerColorCode(layer))  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reportLayerColor)  #382 (line in Coconut source)


@_coconut_tco  #389 (line in Coconut source)
def hReportLayerColor(h: Handle, layer: _Types.ConsoleLayer) -> IO[Unit]:  #389 (line in Coconut source)
    """
    hReportLayerColor :: Handle -> ConsoleLayer -> IO ()
    """  #392 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, reportLayerColorCode(layer))  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hReportLayerColor)  #389 (line in Coconut source)


@_coconut_tco  #396 (line in Coconut source)
def setSGR(sgrs: _coconut.typing.Iterable[_Types.SGR]) -> IO[Unit]:  #396 (line in Coconut source)
    """
    setSGR :: [SGR] -> IO ()
    """  #399 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(stdout, setSGRCode(sgrs))  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSGR)  #396 (line in Coconut source)


@_coconut_tco  #403 (line in Coconut source)
def hSetSGR(h: Handle, sgrs: _coconut.typing.Iterable[_Types.SGR]) -> IO[Unit]:  #403 (line in Coconut source)
    """
    hSetSGR :: Handle -> [SGR] -> IO ()
    """  #406 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, setSGRCode(sgrs))  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetSGR)  #403 (line in Coconut source)


@_coconut_tco  #410 (line in Coconut source)
def hyperlinkWithParams(params: T.Any, uri: str, text: str) -> IO[Unit]:  #410 (line in Coconut source)
    """
    hyperlinkWithParams :: [(String, String)] -> String -> String -> IO ()
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(stdout, hyperlinkWithParamsCode(params, uri, text))  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hyperlinkWithParams)  #410 (line in Coconut source)


@_coconut_tco  #417 (line in Coconut source)
def hHyperlinkWithParams(h: Handle, params: T.Any, uri: str, text: str) -> IO[Unit]:  #417 (line in Coconut source)
    """
    hHyperlinkWithParams :: Handle -> [(String, String)] -> String -> String -> IO ()
    """  #420 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, hyperlinkWithParamsCode(params, uri, text))  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hHyperlinkWithParams)  #417 (line in Coconut source)


@_coconut_tco  #424 (line in Coconut source)
def hyperlinkWithId(link_id: str, uri: str, text: str) -> IO[Unit]:  #424 (line in Coconut source)
    """
    hyperlinkWithId :: String -> String -> String -> IO ()
    -- links with the same id are highlighted together
    """  #428 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(stdout, hyperlinkWithIdCode(link_id, uri, text))  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hyperlinkWithId)  #424 (line in Coconut source)


@_coconut_tco  #432 (line in Coconut source)
def hHyperlinkWithId(h: Handle, link_id: str, uri: str, text: str) -> IO[Unit]:  #432 (line in Coconut source)
    """
    hHyperlinkWithId :: Handle -> String -> String -> String -> IO ()
    """  #435 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, hyperlinkWithIdCode(link_id, uri, text))  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hHyperlinkWithId)  #432 (line in Coconut source)


@_coconut_tco  #439 (line in Coconut source)
def hyperlink(uri: str, text: str) -> IO[Unit]:  #439 (line in Coconut source)
    """
    hyperlink :: String -> String -> IO ()
    """  #442 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(stdout, hyperlinkCode(uri, text))  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hyperlink)  #439 (line in Coconut source)


@_coconut_tco  #446 (line in Coconut source)
def hHyperlink(h: Handle, uri: str, text: str) -> IO[Unit]:  #446 (line in Coconut source)
    """
    hHyperlink :: Handle -> String -> String -> IO ()
    """  #449 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, hyperlinkCode(uri, text))  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hHyperlink)  #446 (line in Coconut source)


@_coconut_tco  #453 (line in Coconut source)
def setTitle(title: str) -> IO[Unit]:  #453 (line in Coconut source)
    """
    setTitle :: String -> IO ()
    """  #456 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(stdout, setTitleCode(title))  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setTitle)  #453 (line in Coconut source)


@_coconut_tco  #460 (line in Coconut source)
def hSetTitle(h: Handle, title: str) -> IO[Unit]:  #460 (line in Coconut source)
    """
    hSetTitle :: Handle -> String -> IO ()
    """  #463 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, setTitleCode(title))  #464 (line in Coconut source)


# What a terminal can do, and says:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSetTitle)  #460 (line in Coconut source)


@_coconut_tco  #470 (line in Coconut source)
def hSupportsANSI(h: Handle) -> IO[bool]:  #470 (line in Coconut source)
    """
    hSupportsANSI :: Handle -> IO Bool
    -- whether h is a terminal, and not a "dumb" one
    """  #474 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: h.isatty() and _os.environ.get("TERM") != "dumb")  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSupportsANSI)  #470 (line in Coconut source)


hNowSupportsANSI = hSupportsANSI  #478 (line in Coconut source)
hSupportsANSIColor = hSupportsANSI  #479 (line in Coconut source)


@_coconut_tco  #482 (line in Coconut source)
def hGetTerminalSize(h: Handle) -> IO[Maybe[(_coconut.typing.Tuple[int, int])]]:  #482 (line in Coconut source)
    """
    hGetTerminalSize :: Handle -> IO (Maybe (Int, Int))
    -- how many rows and columns, or Nothing if h isn't a terminal
    """  #486 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _size(h))  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetTerminalSize)  #482 (line in Coconut source)


@_coconut_tco  #490 (line in Coconut source)
def _size(h: Handle) -> Maybe[(_coconut.typing.Tuple[int, int])]:  #490 (line in Coconut source)
    try:  #491 (line in Coconut source)
        columns, lines = _os.get_terminal_size(h.fileno())  #492 (line in Coconut source)
    except (OSError, ValueError):  #493 (line in Coconut source)
        return nothing  #494 (line in Coconut source)
    return _coconut_tail_call_of(Just)((lines, columns))  #495 (line in Coconut source)


#: getTerminalSize :: IO (Maybe (Int, Int))
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_size)  #490 (line in Coconut source)


getTerminalSize: IO[Maybe[(_coconut.typing.Tuple[int, int])]] = hGetTerminalSize(stdout)  #499 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #499 (line in Coconut source)


@_coconut_tco  #502 (line in Coconut source)
def cursorPosition(text: str) -> Maybe[(_coconut.typing.Tuple[int, int])]:  #502 (line in Coconut source)
    """
    cursorPosition :: ReadP (Int, Int)
    -- the position in what a terminal types for reportCursorPosition
    """  #506 (line in Coconut source)
    _coconut_where_m_0 = _re.search(r"\x1b\[(\d+);(\d+)R", text)  #508 (line in Coconut source)


    if _coconut_where_m_0 is None:  #507 (line in Coconut source)
        return nothing  #507 (line in Coconut source)
    return _coconut_tail_call_of(Just)((int(_coconut_where_m_0[1]) - 1, int(_coconut_where_m_0[2]) - 1))  #507 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(cursorPosition)  #502 (line in Coconut source)


@_coconut_tco  #511 (line in Coconut source)
def layerColor(text: str) -> Maybe[RGB[int]]:  #511 (line in Coconut source)
    """
    layerColor :: ConsoleLayer -> ReadP (RGB Word16)
    -- the color in what a terminal types for reportLayerColor, with each
    --  part from 0 to 65535
    """  #516 (line in Coconut source)
    _coconut_where_m_1 = _re.search(  #518 (line in Coconut source)
        r"\x1b\]1[01];rgb:([0-9a-fA-F]{1,4})/([0-9a-fA-F]{1,4})/([0-9a-fA-F]{1,4})",  #519 (line in Coconut source)
        text)  #520 (line in Coconut source)


    if _coconut_where_m_1 is None:  #517 (line in Coconut source)
        return nothing  #517 (line in Coconut source)
    return _coconut_tail_call_of(Just)(RGB(*[int(x, 16) * 0xFFFF // (16**len(x) - 1) for x in _coconut_where_m_1.groups()]))  #517 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(layerColor)  #511 (line in Coconut source)


def _asked(h: Handle, code: str, end: _coconut.typing.Union[str, T.Tuple[str, ...]]) -> str:  #524 (line in Coconut source)
    """What the terminal types when code is written to h, up to end, or nothing if it doesn't answer."""  #525 (line in Coconut source)
    if _os.name == "nt" or not _sys.stdin.isatty():  #526 (line in Coconut source)
        return ""  #527 (line in Coconut source)
    import termios  #528 (line in Coconut source)
    import tty  #529 (line in Coconut source)
    fd = _sys.stdin.fileno()  #530 (line in Coconut source)
    before = termios.tcgetattr(fd)  #531 (line in Coconut source)
    try:  #532 (line in Coconut source)
        tty.setcbreak(fd)  #533 (line in Coconut source)
        h.write(code)  #534 (line in Coconut source)
        h.flush()  #535 (line in Coconut source)
        return _typed(fd, end, "")  #536 (line in Coconut source)
    finally:  #537 (line in Coconut source)
        termios.tcsetattr(fd, termios.TCSANOW, before)  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_asked)  #524 (line in Coconut source)


@_coconut_tco  #541 (line in Coconut source)
def _typed(fd: int, end: _coconut.typing.Union[str, T.Tuple[str, ...]], so_far: str) -> str:  #541 (line in Coconut source)
    while True:  #541 (line in Coconut source)
        import select  #542 (line in Coconut source)
        if so_far.endswith(end) or not select.select([fd,], [], [], 0.5)[0]:  #543 (line in Coconut source)
            return so_far  #544 (line in Coconut source)
        try:  #545 (line in Coconut source)
            _coconut_tre_check_0 = _typed is _coconut_recursive_func_0  #545 (line in Coconut source)
        except _coconut.NameError:  #545 (line in Coconut source)
            _coconut_tre_check_0 = False  #545 (line in Coconut source)
        if _coconut_tre_check_0:  #545 (line in Coconut source)
            (fd, end, so_far,) = (fd, end, so_far + _os.read(fd, 1).decode("latin-1"),)  #545 (line in Coconut source)
            continue  #545 (line in Coconut source)
        else:  #545 (line in Coconut source)
            return _coconut_tail_call_of(_typed)(fd, end, so_far + _os.read(fd, 1).decode("latin-1"))  #545 (line in Coconut source)
        return None  #541 (line in Coconut source)


_coconut_recursive_func_0 = _typed  #541 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_typed)  #541 (line in Coconut source)


@_coconut_tco  #548 (line in Coconut source)
def hGetCursorPosition(h: Handle) -> IO[Maybe[(_coconut.typing.Tuple[int, int])]]:  #548 (line in Coconut source)
    """
    hGetCursorPosition :: Handle -> IO (Maybe (Int, Int))
    -- the row and column of the cursor, or Nothing if it's not a terminal
    --  that says; anything typed just before could be lost
    """  #553 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #554 (line in Coconut source)
        lambda: cursorPosition(  #555 (line in Coconut source)
            _asked(h, reportCursorPositionCode, "R")  #556 (line in Coconut source)
        ) if h.isatty() else nothing)  #557 (line in Coconut source)


#: getCursorPosition :: IO (Maybe (Int, Int))
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetCursorPosition)  #548 (line in Coconut source)


getCursorPosition: IO[Maybe[(_coconut.typing.Tuple[int, int])]] = (bind)(IO(lambda: stdout), hGetCursorPosition)  #562 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #562 (line in Coconut source)


@_coconut_tco  #565 (line in Coconut source)
def hGetLayerColor(h: Handle, layer: _Types.ConsoleLayer) -> IO[Maybe[RGB[int]]]:  #565 (line in Coconut source)
    """
    hGetLayerColor :: Handle -> ConsoleLayer -> IO (Maybe (RGB Word16))
    -- the terminal's own color for text or for what's behind it
    """  #569 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #570 (line in Coconut source)
        lambda: layerColor(_asked(h, reportLayerColorCode(layer), ("\\", "\a"))) if h.isatty() and reportLayerColorCode(  #571 (line in Coconut source)
            layer  #572 (line in Coconut source)
        ) else nothing)  #573 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetLayerColor)  #565 (line in Coconut source)


@_coconut_tco  #577 (line in Coconut source)
def getLayerColor(layer: _Types.ConsoleLayer) -> IO[Maybe[RGB[int]]]:  #577 (line in Coconut source)
    """
    getLayerColor :: ConsoleLayer -> IO (Maybe (RGB Word16))
    """  #580 (line in Coconut source)
    return _coconut_tail_call_of(hGetLayerColor)(stdout, layer)  #581 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getLayerColor)  #577 (line in Coconut source)


__all__ = [  #584 (line in Coconut source)
    "cursorUp",  #585 (line in Coconut source)
    "hCursorUp",  #586 (line in Coconut source)
    "cursorUpCode",  #587 (line in Coconut source)
    "cursorDown",  #588 (line in Coconut source)
    "hCursorDown",  #589 (line in Coconut source)
    "cursorDownCode",  #590 (line in Coconut source)
    "cursorForward",  #591 (line in Coconut source)
    "hCursorForward",  #592 (line in Coconut source)
    "cursorForwardCode",  #593 (line in Coconut source)
    "cursorBackward",  #594 (line in Coconut source)
    "hCursorBackward",  #595 (line in Coconut source)
    "cursorBackwardCode",  #596 (line in Coconut source)
    "cursorUpLine",  #597 (line in Coconut source)
    "hCursorUpLine",  #598 (line in Coconut source)
    "cursorUpLineCode",  #599 (line in Coconut source)
    "cursorDownLine",  #600 (line in Coconut source)
    "hCursorDownLine",  #601 (line in Coconut source)
    "cursorDownLineCode",  #602 (line in Coconut source)
    "setCursorColumn",  #603 (line in Coconut source)
    "hSetCursorColumn",  #604 (line in Coconut source)
    "setCursorColumnCode",  #605 (line in Coconut source)
    "setCursorPosition",  #606 (line in Coconut source)
    "hSetCursorPosition",  #607 (line in Coconut source)
    "setCursorPositionCode",  #608 (line in Coconut source)
    "saveCursor",  #609 (line in Coconut source)
    "hSaveCursor",  #610 (line in Coconut source)
    "saveCursorCode",  #611 (line in Coconut source)
    "restoreCursor",  #612 (line in Coconut source)
    "hRestoreCursor",  #613 (line in Coconut source)
    "restoreCursorCode",  #614 (line in Coconut source)
    "reportCursorPosition",  #615 (line in Coconut source)
    "hReportCursorPosition",  #616 (line in Coconut source)
    "reportCursorPositionCode",  #617 (line in Coconut source)
    "clearFromCursorToScreenEnd",  #618 (line in Coconut source)
    "hClearFromCursorToScreenEnd",  #619 (line in Coconut source)
    "clearFromCursorToScreenEndCode",  #620 (line in Coconut source)
    "clearFromCursorToLineEnd",  #621 (line in Coconut source)
    "hClearFromCursorToLineEnd",  #622 (line in Coconut source)
    "clearFromCursorToLineEndCode",  #623 (line in Coconut source)
    "clearFromCursorToScreenBeginning",  #624 (line in Coconut source)
    "hClearFromCursorToScreenBeginning",  #625 (line in Coconut source)
    "clearFromCursorToScreenBeginningCode",  #626 (line in Coconut source)
    "clearFromCursorToLineBeginning",  #627 (line in Coconut source)
    "hClearFromCursorToLineBeginning",  #628 (line in Coconut source)
    "clearFromCursorToLineBeginningCode",  #629 (line in Coconut source)
    "clearScreen",  #630 (line in Coconut source)
    "hClearScreen",  #631 (line in Coconut source)
    "clearScreenCode",  #632 (line in Coconut source)
    "clearLine",  #633 (line in Coconut source)
    "hClearLine",  #634 (line in Coconut source)
    "clearLineCode",  #635 (line in Coconut source)
    "enableLineWrap",  #636 (line in Coconut source)
    "hEnableLineWrap",  #637 (line in Coconut source)
    "enableLineWrapCode",  #638 (line in Coconut source)
    "disableLineWrap",  #639 (line in Coconut source)
    "hDisableLineWrap",  #640 (line in Coconut source)
    "disableLineWrapCode",  #641 (line in Coconut source)
    "scrollPageUp",  #642 (line in Coconut source)
    "hScrollPageUp",  #643 (line in Coconut source)
    "scrollPageUpCode",  #644 (line in Coconut source)
    "scrollPageDown",  #645 (line in Coconut source)
    "hScrollPageDown",  #646 (line in Coconut source)
    "scrollPageDownCode",  #647 (line in Coconut source)
    "useAlternateScreenBuffer",  #648 (line in Coconut source)
    "hUseAlternateScreenBuffer",  #649 (line in Coconut source)
    "useAlternateScreenBufferCode",  #650 (line in Coconut source)
    "useNormalScreenBuffer",  #651 (line in Coconut source)
    "hUseNormalScreenBuffer",  #652 (line in Coconut source)
    "useNormalScreenBufferCode",  #653 (line in Coconut source)
    "hideCursor",  #654 (line in Coconut source)
    "hHideCursor",  #655 (line in Coconut source)
    "hideCursorCode",  #656 (line in Coconut source)
    "showCursor",  #657 (line in Coconut source)
    "hShowCursor",  #658 (line in Coconut source)
    "showCursorCode",  #659 (line in Coconut source)
    "reportLayerColor",  #660 (line in Coconut source)
    "hReportLayerColor",  #661 (line in Coconut source)
    "reportLayerColorCode",  #662 (line in Coconut source)
    "setSGR",  #663 (line in Coconut source)
    "hSetSGR",  #664 (line in Coconut source)
    "setSGRCode",  #665 (line in Coconut source)
    "hyperlinkWithParams",  #666 (line in Coconut source)
    "hHyperlinkWithParams",  #667 (line in Coconut source)
    "hyperlinkWithParamsCode",  #668 (line in Coconut source)
    "hyperlinkWithId",  #669 (line in Coconut source)
    "hHyperlinkWithId",  #670 (line in Coconut source)
    "hyperlinkWithIdCode",  #671 (line in Coconut source)
    "hyperlink",  #672 (line in Coconut source)
    "hHyperlink",  #673 (line in Coconut source)
    "hyperlinkCode",  #674 (line in Coconut source)
    "setTitle",  #675 (line in Coconut source)
    "hSetTitle",  #676 (line in Coconut source)
    "setTitleCode",  #677 (line in Coconut source)
    "hSupportsANSI",  #678 (line in Coconut source)
    "hNowSupportsANSI",  #679 (line in Coconut source)
    "hSupportsANSIColor",  #680 (line in Coconut source)
    "getTerminalSize",  #681 (line in Coconut source)
    "hGetTerminalSize",  #682 (line in Coconut source)
    "cursorPosition",  #683 (line in Coconut source)
    "layerColor",  #684 (line in Coconut source)
    "getCursorPosition",  #685 (line in Coconut source)
    "hGetCursorPosition",  #686 (line in Coconut source)
    "getLayerColor",  #687 (line in Coconut source)
    "hGetLayerColor"]  #688 (line in Coconut source)
__all__.extend(_Types.__all__)  # NOQA (re-exported; pyright reads this form)  #690 (line in Coconut source)
