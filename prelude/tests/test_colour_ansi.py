#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x57cd67b5

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/tests/test_colour_ansi.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.Colour and System.Console.ANSI."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



import os  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #4 (line in Coconut source)
from threading import Thread  #5 (line in Coconut source)

import pytest  #7 (line in Coconut source)

from prelude import Just  #9 (line in Coconut source)
from prelude import IO  #9 (line in Coconut source)
from prelude import do  #9 (line in Coconut source)
from prelude import enumFrom  #9 (line in Coconut source)
from prelude import mconcat  #9 (line in Coconut source)
from prelude import minBound  #9 (line in Coconut source)
from prelude import nothing  #9 (line in Coconut source)
from prelude import unIO  #9 (line in Coconut source)
from prelude import mempty  #9 (line in Coconut source)
from prelude import mappend  #9 (line in Coconut source)
from prelude import fmap  #9 (line in Coconut source)
from prelude.Data.Colour import AlphaColour  #10 (line in Coconut source)
from prelude.Data.Colour import alphaChannel  #10 (line in Coconut source)
from prelude.Data.Colour import atop  #10 (line in Coconut source)
from prelude.Data.Colour import blend  #10 (line in Coconut source)
from prelude.Data.Colour import darken  #10 (line in Coconut source)
from prelude.Data.Colour import dissolve  #10 (line in Coconut source)
from prelude.Data.Colour import opaque  #10 (line in Coconut source)
from prelude.Data.Colour import over  #10 (line in Coconut source)
from prelude.Data.Colour import transparent  #10 (line in Coconut source)
from prelude.Data.Colour import withOpacity  #10 (line in Coconut source)
from prelude.Data.Colour.Names import black  #22 (line in Coconut source)
from prelude.Data.Colour.Names import blue  #22 (line in Coconut source)
from prelude.Data.Colour.Names import lime  #22 (line in Coconut source)
from prelude.Data.Colour.Names import readColourName  #22 (line in Coconut source)
from prelude.Data.Colour.Names import red  #22 (line in Coconut source)
from prelude.Data.Colour.Names import white  #22 (line in Coconut source)
from prelude.Data.Colour.RGBSpace import RGB  #23 (line in Coconut source)
from prelude.Data.Colour.RGBSpace import curryRGB  #23 (line in Coconut source)
from prelude.Data.Colour.RGBSpace import uncurryRGB  #23 (line in Coconut source)
from prelude.Data.Colour.RGBSpace.HSL import hsl  #24 (line in Coconut source)
from prelude.Data.Colour.RGBSpace.HSL import hslView  #24 (line in Coconut source)
from prelude.Data.Colour.RGBSpace.HSV import hsv  #25 (line in Coconut source)
from prelude.Data.Colour.RGBSpace.HSV import hsvView  #25 (line in Coconut source)
from prelude.Data.Colour.SRGB import sRGB  #26 (line in Coconut source)
from prelude.Data.Colour.SRGB import sRGB24  #26 (line in Coconut source)
from prelude.Data.Colour.SRGB import sRGB24read  #26 (line in Coconut source)
from prelude.Data.Colour.SRGB import sRGB24reads  #26 (line in Coconut source)
from prelude.Data.Colour.SRGB import sRGB24show  #26 (line in Coconut source)
from prelude.Data.Colour.SRGB import toSRGB  #26 (line in Coconut source)
from prelude.Data.Colour.SRGB import toSRGB24  #26 (line in Coconut source)
from prelude.Data.Colour.SRGB.Linear import rgb  #27 (line in Coconut source)
from prelude.Data.Colour.SRGB.Linear import toRGB  #27 (line in Coconut source)
import prelude.System.Console.ANSI as A  #28 (line in Coconut source)
from prelude.System.Console.ANSI import Background  #29 (line in Coconut source)
from prelude.System.Console.ANSI import BoldIntensity  #29 (line in Coconut source)
from prelude.System.Console.ANSI import Color  #29 (line in Coconut source)
from prelude.System.Console.ANSI import CurlyUnderline  #29 (line in Coconut source)
from prelude.System.Console.ANSI import Dull  #29 (line in Coconut source)
from prelude.System.Console.ANSI import Foreground  #29 (line in Coconut source)
from prelude.System.Console.ANSI import Red  #29 (line in Coconut source)
from prelude.System.Console.ANSI import Reset  #29 (line in Coconut source)
from prelude.System.Console.ANSI import SetColor  #29 (line in Coconut source)
from prelude.System.Console.ANSI import SetConsoleIntensity  #29 (line in Coconut source)
from prelude.System.Console.ANSI import SetDefaultColor  #29 (line in Coconut source)
from prelude.System.Console.ANSI import SetItalicized  #29 (line in Coconut source)
from prelude.System.Console.ANSI import SetPaletteColor  #29 (line in Coconut source)
from prelude.System.Console.ANSI import SetRGBColor  #29 (line in Coconut source)
from prelude.System.Console.ANSI import SetUnderlining  #29 (line in Coconut source)
from prelude.System.Console.ANSI import Underlining  #29 (line in Coconut source)
from prelude.System.Console.ANSI import Vivid  #29 (line in Coconut source)
from prelude.tests.helpers import raised  #33 (line in Coconut source)


def near(xs: T.Any, ys: T.Any) -> bool:  #36 (line in Coconut source)
    return tuple(xs) == pytest.approx(tuple(ys))  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(near)  #36 (line in Coconut source)


def test_srgb() -> None:  #39 (line in Coconut source)
    samples = [(0, 0, 0), (255, 255, 255), (1, 2, 3), (100, 150, 200), (10, 11, 12)]  #40 (line in Coconut source)
    assert [tuple(toSRGB24(sRGB24(*x))) for x in samples] == samples  #41 (line in Coconut source)
    assert sRGB24show(sRGB24(1, 171, 255)) == "#01abff" and sRGB24read("01abff") == sRGB24read("#01ABFF") == sRGB24(  #42 (line in Coconut source)
        1, 171, 255)  #43 (line in Coconut source)
    assert sRGB24reads("#000000!") == [(black, "!"),] and sRGB24reads("#12") == []  #45 (line in Coconut source)
    assert raised(lambda: sRGB24read("red"))  #46 (line in Coconut source)
    assert near(toSRGB(sRGB(0.2, 0.5, 0.9)), (0.2, 0.5, 0.9)) and tuple(toRGB(rgb(0.1, 0.2, 0.3))) == (0.1, 0.2, 0.3)  #47 (line in Coconut source)
    assert tuple(toSRGB24(rgb(2, -1, 0))) == (255, 0, 0)  #48 (line in Coconut source)
    assert readColourName("red") == Just(red) and readColourName("rouge") == nothing  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_srgb)  #39 (line in Coconut source)


def test_blending() -> None:  #52 (line in Coconut source)
# as light, rather than as sRGB's numbers
    assert sRGB24show(blend(0.5, lime, red)) == "#bcbc00"  #54 (line in Coconut source)
    assert near(blend(1.0, lime, red), lime) and near(blend(0.0, lime, red), red)  #55 (line in Coconut source)
    assert ((mappend)((mappend)(red, lime), blue)) == white == mconcat([red, lime, blue])  #56 (line in Coconut source)
    assert ((mappend)(red, mempty)) == red and darken(0.0, red) == black  #57 (line in Coconut source)
    half: AlphaColour = (withOpacity)(red, 0.5)  #58 (line in Coconut source)
    assert near((over)(half, white), blend(0.5, red, white)) and ((over)(transparent, red)) == red  #59 (line in Coconut source)
    assert ((over)(opaque(red), blue)) == red and alphaChannel(dissolve(0.5, half)) == 0.25  #60 (line in Coconut source)
    assert alphaChannel((over)(half, half)) == 0.75 == alphaChannel((mappend)(half, half))  #61 (line in Coconut source)
    assert ((atop)(half, opaque(blue))) == opaque((over)(half, blue)) and alphaChannel((atop)(half, transparent)) == 0  #62 (line in Coconut source)
    assert alphaChannel(blend(0.5, opaque(red), transparent)) == 0.5  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_blending)  #52 (line in Coconut source)


def test_other_spaces() -> None:  #66 (line in Coconut source)
    samples = [(0.2, 0.5, 0.9), (0.9, 0.1, 0.4), (0.3, 0.8, 0.1), (0.5, 0.5, 0.5), (0.0, 0.0, 0.0), (1.0, 0.0, 0.2)]  #67 (line in Coconut source)
    assert all((near(hsl(*hslView(RGB(*x))), x) and near(hsv(*hsvView(RGB(*x))), x) for x in samples))  #68 (line in Coconut source)
    assert (  #69 (line in Coconut source)
        near(hsl(120, 1, 0.5), (0, 1, 0))  #70 (line in Coconut source)
        and near(hsv(240, 1, 1), (0, 0, 1))  #71 (line in Coconut source)
        and near(hslView(RGB(1, 0, 0)), (0, 1, 0.5)))  #72 (line in Coconut source)
    assert uncurryRGB(lambda r, g, b: r + g * b, RGB(1, 2, 3)) == 7 == curryRGB(sum)(1, 2, 4)  #74 (line in Coconut source)
    assert fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), RGB(1, 2, 3)) == RGB(2, 3, 4)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_other_spaces)  #66 (line in Coconut source)


def test_sgr() -> None:  #78 (line in Coconut source)
    codes: T.List[(_coconut.typing.Tuple[T.Any, str])] = [  #79 (line in Coconut source)
        ([], ""), ([Reset(),], "0"), ([SetColor(Foreground(), Vivid(), Red()), SetConsoleIntensity(BoldIntensity())], "91;1"),  #80 (line in Coconut source)
        ([SetColor(Background(), Dull(), Red()),], "41"), ([SetColor(Underlining(), Vivid(), Red()),], "58:5:9"),  #81 (line in Coconut source)
        ([SetItalicized(True), SetItalicized(False)], "3;23"), ([SetUnderlining(CurlyUnderline()),], "4:3"),  #82 (line in Coconut source)
        ([SetPaletteColor(Foreground(), 200),], "38;5;200"), ([SetRGBColor(Background(), sRGB24(1, 2, 3)),], "48;2;1;2;3"),  #83 (line in Coconut source)
        ([SetRGBColor(Underlining(), sRGB24(1, 2, 3)),], "58:2::1:2:3"), ([SetDefaultColor(Underlining()),], "59")]  #84 (line in Coconut source)
    assert [A.setSGRCode(sgrs) for sgrs, _ in codes] == [f"\x1b[{code}m" for _, code in codes]  #86 (line in Coconut source)
    assert len(list(enumFrom(minBound(Color)))) == 8 and A.xtermSystem(Vivid(), Red()) == 9  #87 (line in Coconut source)
    assert A.xterm6LevelRGB(5, 5, 5) == 231 and A.xterm24LevelGray(23) == 255 and raised(lambda: A.xterm24LevelGray(24))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sgr)  #78 (line in Coconut source)


def test_codes(capsys: T.Any) -> None:  #91 (line in Coconut source)
    assert [A.cursorUpCode(2), A.cursorUpCode(0), A.setCursorPositionCode(0, 4), A.clearScreenCode] == [  #92 (line in Coconut source)
        "\x1b[2A", "", "\x1b[1;5H", "\x1b[2J"]  #93 (line in Coconut source)
    assert A.hyperlinkCode("http://x", "here") == "\x1b]8;;http://x\x1b\\here\x1b]8;;\x1b\\"  #95 (line in Coconut source)
    assert A.hyperlinkWithIdCode("a", "http://x", "here").startswith("\x1b]8;id=a;http://x\x1b\\")  #96 (line in Coconut source)
    assert A.setTitleCode("a\x07b") == "\x1b]0;ab\x1b\\"  #97 (line in Coconut source)

    @do  #99 (line in Coconut source)
    async def go() -> IO[T.Any]:  #100 (line in Coconut source)
        await A.setSGR([Reset(),])  #101 (line in Coconut source)
        await A.hideCursor  #102 (line in Coconut source)
        await A.cursorDownLine(1)  #103 (line in Coconut source)
        await A.hyperlink("u", "t")  #104 (line in Coconut source)
        return A.clearLine  #105 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"IO": lambda: IO, "T": lambda: T})  #99 (line in Coconut source)


    unIO(go())  #107 (line in Coconut source)
    assert capsys.readouterr().out == "\x1b[0m\x1b[?25l\x1b[1E\x1b]8;;u\x1b\\t\x1b]8;;\x1b\\\x1b[2K"  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_codes)  #91 (line in Coconut source)


def test_not_a_terminal(tmp_path: T.Any) -> None:  #111 (line in Coconut source)
    with open(tmp_path / "x", "w") as f:  #112 (line in Coconut source)
        assert unIO(A.hSupportsANSI(f)) is False and unIO(A.hGetTerminalSize(f)) == nothing  #113 (line in Coconut source)
        assert unIO(A.hGetCursorPosition(f)) == nothing == unIO(A.hGetLayerColor(f, Foreground()))  #114 (line in Coconut source)
        unIO(A.hCursorUp(f, 3))  #115 (line in Coconut source)
    assert (tmp_path / "x").read_text() == "\x1b[3A"  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_not_a_terminal)  #111 (line in Coconut source)


def test_answers() -> None:  #119 (line in Coconut source)
    assert A.cursorPosition("\x1b[12;40R") == Just((11, 39)) and A.cursorPosition("") == nothing  #120 (line in Coconut source)
    assert A.layerColor("\x1b]11;rgb:ffff/0000/8080\x1b\\") == Just(RGB(65535, 0, 0x8080))  #121 (line in Coconut source)
    assert A.layerColor("\x1b]10;rgb:ff/00/80\x07") == Just(RGB(65535, 0, 0x8080))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_answers)  #119 (line in Coconut source)


@pytest.mark.skipif(os.name == "nt", reason="there are no pseudo-terminals")  #125 (line in Coconut source)
def test_a_terminal(monkeypatch: T.Any) -> None:  #126 (line in Coconut source)
    import pty  #127 (line in Coconut source)
    import sys  #128 (line in Coconut source)
    ours, theirs = pty.openpty()  #129 (line in Coconut source)
    with os.fdopen(theirs, "w") as out:  #130 (line in Coconut source)
        with os.fdopen(os.dup(theirs)) as typed:  #131 (line in Coconut source)
            monkeypatch.setattr(sys, "stdin", typed)  #132 (line in Coconut source)
            monkeypatch.setenv("TERM", "xterm")  #133 (line in Coconut source)
            assert unIO(A.hSupportsANSI(out)) is True and (isinstance)(unIO(A.hGetTerminalSize(out)), Just)  #134 (line in Coconut source)
            answering = Thread(target=lambda: os.write(ours, b"\x1b[3;7R") if b"\x1b[6n" in os.read(ours, 100) else None)  #135 (line in Coconut source)
            answering.start()  #136 (line in Coconut source)
            assert unIO(A.hGetCursorPosition(out)) == Just((2, 6))  #137 (line in Coconut source)
            answering.join()  #138 (line in Coconut source)
# and one that never says
            assert unIO(A.hGetCursorPosition(out)) == nothing  #140 (line in Coconut source)
    os.close(ours)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_terminal)  #125 (line in Coconut source)


def test_standard_output_is_not_a_terminal_here(capsys: T.Any) -> None:  #144 (line in Coconut source)
    assert unIO(A.getTerminalSize) == nothing == unIO(A.getCursorPosition)  #145 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_standard_output_is_not_a_terminal_here)  #144 (line in Coconut source)
