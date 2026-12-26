#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1b9c16cd

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_colour_ansi.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.Colour and System.Console.ANSI."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



import os  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)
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
from prelude.Data.Colour import AlphaColour  #22 (line in Coconut source)
from prelude.Data.Colour import alphaChannel  #22 (line in Coconut source)
from prelude.Data.Colour import atop  #22 (line in Coconut source)
from prelude.Data.Colour import blend  #22 (line in Coconut source)
from prelude.Data.Colour import darken  #22 (line in Coconut source)
from prelude.Data.Colour import dissolve  #22 (line in Coconut source)
from prelude.Data.Colour import opaque  #22 (line in Coconut source)
from prelude.Data.Colour import over  #22 (line in Coconut source)
from prelude.Data.Colour import transparent  #22 (line in Coconut source)
from prelude.Data.Colour import withOpacity  #22 (line in Coconut source)
from prelude.Data.Colour.Names import black  #34 (line in Coconut source)
from prelude.Data.Colour.Names import blue  #34 (line in Coconut source)
from prelude.Data.Colour.Names import lime  #34 (line in Coconut source)
from prelude.Data.Colour.Names import readColourName  #34 (line in Coconut source)
from prelude.Data.Colour.Names import red  #34 (line in Coconut source)
from prelude.Data.Colour.Names import white  #34 (line in Coconut source)
from prelude.Data.Colour.RGBSpace import RGB  #35 (line in Coconut source)
from prelude.Data.Colour.RGBSpace import curryRGB  #35 (line in Coconut source)
from prelude.Data.Colour.RGBSpace import uncurryRGB  #35 (line in Coconut source)
from prelude.Data.Colour.RGBSpace.HSL import hsl  #36 (line in Coconut source)
from prelude.Data.Colour.RGBSpace.HSL import hslView  #36 (line in Coconut source)
from prelude.Data.Colour.RGBSpace.HSV import hsv  #37 (line in Coconut source)
from prelude.Data.Colour.RGBSpace.HSV import hsvView  #37 (line in Coconut source)
from prelude.Data.Colour.SRGB import sRGB  #38 (line in Coconut source)
from prelude.Data.Colour.SRGB import sRGB24  #38 (line in Coconut source)
from prelude.Data.Colour.SRGB import sRGB24read  #38 (line in Coconut source)
from prelude.Data.Colour.SRGB import sRGB24reads  #38 (line in Coconut source)
from prelude.Data.Colour.SRGB import sRGB24show  #38 (line in Coconut source)
from prelude.Data.Colour.SRGB import toSRGB  #38 (line in Coconut source)
from prelude.Data.Colour.SRGB import toSRGB24  #38 (line in Coconut source)
from prelude.Data.Colour.SRGB.Linear import rgb  #47 (line in Coconut source)
from prelude.Data.Colour.SRGB.Linear import toRGB  #47 (line in Coconut source)
import prelude.System.Console.ANSI as A  #48 (line in Coconut source)
from prelude.System.Console.ANSI import Background  #49 (line in Coconut source)
from prelude.System.Console.ANSI import BoldIntensity  #49 (line in Coconut source)
from prelude.System.Console.ANSI import Color  #49 (line in Coconut source)
from prelude.System.Console.ANSI import CurlyUnderline  #49 (line in Coconut source)
from prelude.System.Console.ANSI import Dull  #49 (line in Coconut source)
from prelude.System.Console.ANSI import Foreground  #49 (line in Coconut source)
from prelude.System.Console.ANSI import Red  #49 (line in Coconut source)
from prelude.System.Console.ANSI import Reset  #49 (line in Coconut source)
from prelude.System.Console.ANSI import SetColor  #49 (line in Coconut source)
from prelude.System.Console.ANSI import SetConsoleIntensity  #49 (line in Coconut source)
from prelude.System.Console.ANSI import SetDefaultColor  #49 (line in Coconut source)
from prelude.System.Console.ANSI import SetItalicized  #49 (line in Coconut source)
from prelude.System.Console.ANSI import SetPaletteColor  #49 (line in Coconut source)
from prelude.System.Console.ANSI import SetRGBColor  #49 (line in Coconut source)
from prelude.System.Console.ANSI import SetUnderlining  #49 (line in Coconut source)
from prelude.System.Console.ANSI import Underlining  #49 (line in Coconut source)
from prelude.System.Console.ANSI import Vivid  #49 (line in Coconut source)
from prelude.tests.helpers import raised  #68 (line in Coconut source)


def near(xs: T.Any, ys: T.Any) -> bool:  #71 (line in Coconut source)
    return tuple(xs) == pytest.approx(tuple(ys))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(near)  #71 (line in Coconut source)


def test_srgb() -> None:  #74 (line in Coconut source)
    samples = [(0, 0, 0), (255, 255, 255), (1, 2, 3), (100, 150, 200), (10, 11, 12)]  #75 (line in Coconut source)
    assert [tuple(toSRGB24(sRGB24(*x))) for x in samples] == samples  #76 (line in Coconut source)
    assert sRGB24show(sRGB24(1, 171, 255)) == "#01abff" and sRGB24read("01abff") == sRGB24read("#01ABFF") == sRGB24(  #77 (line in Coconut source)
        1, 171, 255)  #78 (line in Coconut source)
    assert sRGB24reads("#000000!") == [(black, "!"),] and sRGB24reads("#12") == []  #80 (line in Coconut source)
    assert raised(lambda: sRGB24read("red"))  #81 (line in Coconut source)
    assert (  #82 (line in Coconut source)
        near(toSRGB(sRGB(0.2, 0.5, 0.9)), (0.2, 0.5, 0.9))  #83 (line in Coconut source)
        and tuple(toRGB(rgb(0.1, 0.2, 0.3))) == (0.1, 0.2, 0.3))  #84 (line in Coconut source)
    assert tuple(toSRGB24(rgb(2, -1, 0))) == (255, 0, 0)  #86 (line in Coconut source)
    assert readColourName("red") == Just(red) and readColourName("rouge") == nothing  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_srgb)  #74 (line in Coconut source)


def test_blending() -> None:  #90 (line in Coconut source)
    # as light, rather than as sRGB's numbers
    assert sRGB24show(blend(0.5, lime, red)) == "#bcbc00"  #92 (line in Coconut source)
    assert near(blend(1.0, lime, red), lime) and near(blend(0.0, lime, red), red)  #93 (line in Coconut source)
    assert ((mappend)((mappend)(red, lime), blue)) == white == mconcat([red, lime, blue])  #94 (line in Coconut source)
    assert ((mappend)(red, mempty)) == red and darken(0.0, red) == black  #95 (line in Coconut source)
    half: AlphaColour = (withOpacity)(red, 0.5)  #96 (line in Coconut source)
    assert (  #97 (line in Coconut source)
        near((over)(half, white), blend(0.5, red, white))  #98 (line in Coconut source)
        and ((over)(transparent, red)) == red)  #99 (line in Coconut source)
    assert ((over)(opaque(red), blue)) == red and alphaChannel(dissolve(0.5, half)) == 0.25  #101 (line in Coconut source)
    assert alphaChannel((over)(half, half)) == 0.75 == alphaChannel((mappend)(half, half))  #102 (line in Coconut source)
    assert (  #103 (line in Coconut source)
        ((atop)(half, opaque(blue))) == opaque((over)(half, blue))  #104 (line in Coconut source)
        and alphaChannel((atop)(half, transparent)) == 0)  #105 (line in Coconut source)
    assert alphaChannel(blend(0.5, opaque(red), transparent)) == 0.5  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_blending)  #90 (line in Coconut source)


def test_other_spaces() -> None:  #110 (line in Coconut source)
    samples = [  #111 (line in Coconut source)
        (0.2, 0.5, 0.9),  #112 (line in Coconut source)
        (0.9, 0.1, 0.4),  #113 (line in Coconut source)
        (0.3, 0.8, 0.1),  #114 (line in Coconut source)
        (0.5, 0.5, 0.5),  #115 (line in Coconut source)
        (0.0, 0.0, 0.0),  #116 (line in Coconut source)
        (1.0, 0.0, 0.2)]  #117 (line in Coconut source)
    assert all(  #119 (line in Coconut source)
        (near(hsl(*hslView(RGB(*x))), x) and near(hsv(*hsvView(RGB(*x))), x)  #120 (line in Coconut source)
        for x in samples))  #121 (line in Coconut source)
    assert (  #123 (line in Coconut source)
        near(hsl(120, 1, 0.5), (0, 1, 0))  #124 (line in Coconut source)
        and near(hsv(240, 1, 1), (0, 0, 1))  #125 (line in Coconut source)
        and near(hslView(RGB(1, 0, 0)), (0, 1, 0.5)))  #126 (line in Coconut source)
    assert (  #128 (line in Coconut source)
        uncurryRGB(lambda r, g, b: r + g * b, RGB(1, 2, 3)) == 7 == curryRGB(sum)(1, 2, 4))  #129 (line in Coconut source)
    assert fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), RGB(1, 2, 3)) == RGB(2, 3, 4)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_other_spaces)  #110 (line in Coconut source)


def test_sgr() -> None:  #134 (line in Coconut source)
    codes: T.List[(_coconut.typing.Tuple[T.Any, str])] = [  #135 (line in Coconut source)
        ([], ""),  #136 (line in Coconut source)
        ([Reset(),], "0"), ([  #137 (line in Coconut source)
                SetColor(Foreground(), Vivid(), Red()),  #140 (line in Coconut source)
                SetConsoleIntensity(BoldIntensity())],  #141 (line in Coconut source)
            "91;1"),  #143 (line in Coconut source)
        ([SetColor(Background(), Dull(), Red()),], "41"),  #145 (line in Coconut source)
        ([SetColor(Underlining(), Vivid(), Red()),], "58:5:9"),  #146 (line in Coconut source)
        ([SetItalicized(True), SetItalicized(False)], "3;23"),  #147 (line in Coconut source)
        ([SetUnderlining(CurlyUnderline()),], "4:3"),  #148 (line in Coconut source)
        ([SetPaletteColor(Foreground(), 200),], "38;5;200"),  #149 (line in Coconut source)
        ([SetRGBColor(Background(), sRGB24(1, 2, 3)),], "48;2;1;2;3"),  #150 (line in Coconut source)
        ([SetRGBColor(Underlining(), sRGB24(1, 2, 3)),], "58:2::1:2:3"),  #151 (line in Coconut source)
        ([SetDefaultColor(Underlining()),], "59")]  #152 (line in Coconut source)
    assert [A.setSGRCode(sgrs) for sgrs, _ in codes] == [  #154 (line in Coconut source)
        f"\x1b[{code}m" for _, code in codes]  #155 (line in Coconut source)
    assert (  #157 (line in Coconut source)
        len(list(enumFrom(minBound(Color)))) == 8 and A.xtermSystem(Vivid(), Red()) == 9)  #158 (line in Coconut source)
    assert (  #160 (line in Coconut source)
        A.xterm6LevelRGB(5, 5, 5) == 231  #161 (line in Coconut source)
        and A.xterm24LevelGray(23) == 255  #162 (line in Coconut source)
        and raised(lambda: A.xterm24LevelGray(24)))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sgr)  #134 (line in Coconut source)


def test_codes(capsys: T.Any) -> None:  #167 (line in Coconut source)
    assert [A.cursorUpCode(2), A.cursorUpCode(0), A.setCursorPositionCode(0, 4), A.clearScreenCode] == [  #168 (line in Coconut source)
        "\x1b[2A", "", "\x1b[1;5H", "\x1b[2J"]  #169 (line in Coconut source)
    assert (  #171 (line in Coconut source)
        A.hyperlinkCode("http://x", "here") == "\x1b]8;;http://x\x1b\\here\x1b]8;;\x1b\\")  #172 (line in Coconut source)
    assert A.hyperlinkWithIdCode("a", "http://x", "here").startswith(  #174 (line in Coconut source)
        "\x1b]8;id=a;http://x\x1b\\")  #175 (line in Coconut source)
    assert A.setTitleCode("a\x07b") == "\x1b]0;ab\x1b\\"  #177 (line in Coconut source)

    @do  #179 (line in Coconut source)
    async def go() -> IO[T.Any]:  #180 (line in Coconut source)
        await A.setSGR([Reset(),])  #181 (line in Coconut source)
        await A.hideCursor  #182 (line in Coconut source)
        await A.cursorDownLine(1)  #183 (line in Coconut source)
        await A.hyperlink("u", "t")  #184 (line in Coconut source)
        return A.clearLine  #185 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"IO": lambda: IO, "T": lambda: T})  #179 (line in Coconut source)


    unIO(go())  #187 (line in Coconut source)
    assert (  #188 (line in Coconut source)
        capsys.readouterr().out  #189 (line in Coconut source)
        == "\x1b[0m\x1b[?25l\x1b[1E\x1b]8;;u\x1b\\t\x1b]8;;\x1b\\\x1b[2K")  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_codes)  #167 (line in Coconut source)


def test_not_a_terminal(tmp_path: T.Any) -> None:  #194 (line in Coconut source)
    with open(tmp_path / "x", "w") as f:  #195 (line in Coconut source)
        assert (  #196 (line in Coconut source)
            unIO(A.hSupportsANSI(f)) is False and unIO(A.hGetTerminalSize(f)) == nothing)  #197 (line in Coconut source)
        assert (  #199 (line in Coconut source)
            unIO(A.hGetCursorPosition(f))  #200 (line in Coconut source)
            == nothing  #201 (line in Coconut source)
            == unIO(A.hGetLayerColor(f, Foreground())))  #202 (line in Coconut source)
        unIO(A.hCursorUp(f, 3))  #204 (line in Coconut source)
    assert (tmp_path / "x").read_text() == "\x1b[3A"  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_not_a_terminal)  #194 (line in Coconut source)


def test_answers() -> None:  #208 (line in Coconut source)
    assert (  #209 (line in Coconut source)
        A.cursorPosition("\x1b[12;40R") == Just((11, 39))  #210 (line in Coconut source)
        and A.cursorPosition("") == nothing)  #211 (line in Coconut source)
    assert A.layerColor("\x1b]11;rgb:ffff/0000/8080\x1b\\") == Just(  #213 (line in Coconut source)
        RGB(65535, 0, 0x8080))  #214 (line in Coconut source)
    assert A.layerColor("\x1b]10;rgb:ff/00/80\x07") == Just(RGB(65535, 0, 0x8080))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_answers)  #208 (line in Coconut source)


@pytest.mark.skipif(os.name == "nt", reason="there are no pseudo-terminals")  #219 (line in Coconut source)
def test_a_terminal(monkeypatch: T.Any) -> None:  #220 (line in Coconut source)
    import pty  #221 (line in Coconut source)
    import sys  #222 (line in Coconut source)
    ours, theirs = pty.openpty()  #223 (line in Coconut source)
    with os.fdopen(theirs, "w") as out:  #224 (line in Coconut source)
        with os.fdopen(os.dup(theirs)) as typed:  #225 (line in Coconut source)
            monkeypatch.setattr(sys, "stdin", typed)  #226 (line in Coconut source)
            monkeypatch.setenv("TERM", "xterm")  #227 (line in Coconut source)
            assert (  #228 (line in Coconut source)
                unIO(A.hSupportsANSI(out)) is True  #229 (line in Coconut source)
                and (isinstance)(unIO(A.hGetTerminalSize(out)), Just))  #230 (line in Coconut source)
            answering = Thread(  #232 (line in Coconut source)
                target=lambda: os.write(ours, b"\x1b[3;7R") if b"\x1b[6n" in os.read(  #233 (line in Coconut source)
                    ours, 100  #234 (line in Coconut source)
                ) else None)  #235 (line in Coconut source)
            answering.start()  #237 (line in Coconut source)
            assert unIO(A.hGetCursorPosition(out)) == Just((2, 6))  #238 (line in Coconut source)
            answering.join()  #239 (line in Coconut source)
            # and one that never says
            assert unIO(A.hGetCursorPosition(out)) == nothing  #241 (line in Coconut source)
    os.close(ours)  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_terminal)  #219 (line in Coconut source)


def test_standard_output_is_not_a_terminal_here(capsys: T.Any) -> None:  #245 (line in Coconut source)
    assert unIO(A.getTerminalSize) == nothing == unIO(A.getCursorPosition)  #246 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_standard_output_is_not_a_terminal_here)  #245 (line in Coconut source)
