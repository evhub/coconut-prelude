#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8cb1a7fa

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_truetype.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Graphics.Text.TrueType."""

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



from os import path as os_path  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)

from prelude.base.io import unsafePerformIO  #7 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Left  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Graphics.Text.TrueType import BoundingBox  #9 (line in Coconut source)
from prelude.Graphics.Text.TrueType import Font  #9 (line in Coconut source)
from prelude.Graphics.Text.TrueType import FontCache  #9 (line in Coconut source)
from prelude.Graphics.Text.TrueType import FontDescriptor  #9 (line in Coconut source)
from prelude.Graphics.Text.TrueType import FontStyle  #9 (line in Coconut source)
from prelude.Graphics.Text.TrueType import PointSize  #9 (line in Coconut source)
from prelude.Graphics.Text.TrueType import buildCache  #9 (line in Coconut source)
from prelude.Graphics.Text.TrueType import decodeFont  #9 (line in Coconut source)
from prelude.Graphics.Text.TrueType import descriptorOf  #9 (line in Coconut source)
from prelude.Graphics.Text.TrueType import enumerateFonts  #9 (line in Coconut source)
from prelude.Graphics.Text.TrueType import findFontInCache  #9 (line in Coconut source)
from prelude.Graphics.Text.TrueType import fontHeightAtDpi  #9 (line in Coconut source)
from prelude.Graphics.Text.TrueType import getCharacterGlyphsAndMetrics  #9 (line in Coconut source)
from prelude.Graphics.Text.TrueType import getGlyphForStrings  #9 (line in Coconut source)
from prelude.Graphics.Text.TrueType import getStringCurveAtPoint  #9 (line in Coconut source)
from prelude.Graphics.Text.TrueType import isPlaceholder  #9 (line in Coconut source)
from prelude.Graphics.Text.TrueType import loadFontFile  #9 (line in Coconut source)
from prelude.Graphics.Text.TrueType import pixelSizeInPointAtDpi  #9 (line in Coconut source)
from prelude.Graphics.Text.TrueType import pointInPixelAtDpi  #9 (line in Coconut source)
from prelude.Graphics.Text.TrueType import stringBoundingBox  #9 (line in Coconut source)
from prelude.Graphics.Text.TrueType import unitsPerEm  #9 (line in Coconut source)
from prelude.tests.font_helpers import tinyFont  #32 (line in Coconut source)
from prelude.tests.helpers import raised  #33 (line in Coconut source)

# (in which an em is 1000 pixels)
BIG = PointSize(1000)  #36 (line in Coconut source)


def the_font(raw: bytes=tinyFont()) -> Font:  #39 (line in Coconut source)
    _coconut_case_match_to_0 = decodeFont(raw)  #40 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #41 (line in Coconut source)
    if TYPE_CHECKING:  #41 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #41 (line in Coconut source)
        _coconut_match_set_name_font = _coconut_sentinel  #41 (line in Coconut source)
        font = _coconut_sentinel  #41 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #41 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #41 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #41 (line in Coconut source)
            _coconut_match_set_name_font = _coconut_match_temp_0[0]  #41 (line in Coconut source)
            _coconut_case_match_check_0 = True  #41 (line in Coconut source)
    if _coconut_case_match_check_0:  #41 (line in Coconut source)
        font = _coconut_match_set_name_font  #41 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #41 (line in Coconut source)
        return font  #42 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #43 (line in Coconut source)
        if TYPE_CHECKING:  #43 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #43 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_sentinel  #43 (line in Coconut source)
            e = _coconut_sentinel  #43 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #43 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #43 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #43 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_1[0]  #43 (line in Coconut source)
                _coconut_case_match_check_0 = True  #43 (line in Coconut source)
        if _coconut_case_match_check_0:  #43 (line in Coconut source)
            e = _coconut_match_set_name_e  #43 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #43 (line in Coconut source)
            raise AssertionError(e)  #44 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #40 (line in Coconut source)
        if TYPE_CHECKING:  #40 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #40 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #40 (line in Coconut source)
                _coconut.match_already_handled()  #40 (line in Coconut source)
            else:  #40 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #40 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #40 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(the_font)  #39 (line in Coconut source)


FONT = the_font()  #47 (line in Coconut source)


def test_what_a_font_says() -> None:  #50 (line in Coconut source)
    assert unitsPerEm(FONT) == 1000  #51 (line in Coconut source)
    assert descriptorOf(FONT) == Just(FontDescriptor("Tiny", FontStyle(False, False)))  #52 (line in Coconut source)
    assert descriptorOf(the_font(tinyFont("Loud", 3))) == Just(  #53 (line in Coconut source)
        FontDescriptor("Loud", FontStyle(True, True)))  #54 (line in Coconut source)
    assert repr(FONT) == "<Font 'Tiny'>"  #56 (line in Coconut source)
    assert fontHeightAtDpi(FONT, 72, PointSize(10)) == (9, 2)  #57 (line in Coconut source)
    assert [isPlaceholder(FONT, c) for c in "AOÅ B"] == [  #58 (line in Coconut source)
        False, False, False, False, True]  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_what_a_font_says)  #50 (line in Coconut source)


def test_sizes() -> None:  #63 (line in Coconut source)
    assert pointInPixelAtDpi(PointSize(12), 96) == 16  #64 (line in Coconut source)
    assert pixelSizeInPointAtDpi(16, 96) == PointSize(12)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sizes)  #63 (line in Coconut source)


def test_outlines() -> None:  #68 (line in Coconut source)
    letters = getStringCurveAtPoint(72, (0, 0), [(FONT, BIG, "A O"),])  #69 (line in Coconut source)
    assert len(letters) == 3  #70 (line in Coconut source)
    (triangle,), space, (circle,) = letters  #71 (line in Coconut source)
    # y goes down, and every other point is one that a line bends towards
    assert set(triangle[::2]) == {(0, 0), (300, -700), (600, 0)}  #73 (line in Coconut source)
    assert triangle[0] == triangle[-1], TYPE_CHECKING or _coconut_assert_msg('triangle[0] == triangle[-1]', 'triangle[0]', triangle[0], 'triangle[-1]', triangle[-1])  #74 (line in Coconut source)
    assert (150, -350) in triangle  #75 (line in Coconut source)
    assert space == []  #76 (line in Coconut source)
    # what's between two points that are off the curve is on it. A is 600 wide, and the space, as the last of the
    # widths that are given, is too
    assert set(circle[::2]) == {(1200, -400), (1600, -800), (2000, -400), (1600, 0)}  #79 (line in Coconut source)
    assert set(circle[1::2]) == {(1200, 0), (1200, -800), (2000, -800), (2000, 0)}  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_outlines)  #68 (line in Coconut source)


def test_places_and_sizes() -> None:  #83 (line in Coconut source)
    (first,), (second,) = getStringCurveAtPoint(  #84 (line in Coconut source)
        72, (10, 20), [(FONT, PointSize(10), "A"), (FONT, PointSize(20), "A")])  #85 (line in Coconut source)
    assert set(first[::2]) == {(10, 20), (13, 13), (16, 20)}  #87 (line in Coconut source)
    assert set(second[::2]) == {(16, 20), (22, 6), (28, 20)}  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_places_and_sizes)  #83 (line in Coconut source)


def test_glyphs_made_of_others() -> None:  #91 (line in Coconut source)
    (triangle, ring), = getStringCurveAtPoint(72, (0, 0), [(FONT, BIG, "Å"),])  #92 (line in Coconut source)
    assert set(triangle[::2]) == {(0, 0), (300, -700), (600, 0)}  #93 (line in Coconut source)
    assert set(ring[::2]) == {(200, -950), (400, -1150), (600, -950), (400, -750)}  #94 (line in Coconut source)
    width, glyphs = getCharacterGlyphsAndMetrics(FONT, "Å")  #95 (line in Coconut source)
    assert (width, len(glyphs)) == (600, 2)  #96 (line in Coconut source)
    assert [glyph.rawGlyphIndex for glyph in glyphs] == [1, 2]  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_glyphs_made_of_others)  #91 (line in Coconut source)


def test_boxes() -> None:  #100 (line in Coconut source)
    assert stringBoundingBox(FONT, 72, BIG, "AO") == BoundingBox(0, 0, 1450, 800)  #101 (line in Coconut source)
    assert stringBoundingBox(FONT, 72, BIG, "Å") == BoundingBox(0, 0, 600, 1150)  #102 (line in Coconut source)
    assert stringBoundingBox(FONT, 72, BIG, "") == BoundingBox(0, 0, 0, 0)  #103 (line in Coconut source)
    # what isn't in the font is a square, that starts at 100
    assert stringBoundingBox(FONT, 72, BIG, "?") == BoundingBox(100, 0, 700, 500)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_boxes)  #100 (line in Coconut source)


def test_glyphs_for_strings() -> None:  #108 (line in Coconut source)
    assert getGlyphForStrings(72, [(FONT, BIG, "A"),]) == getStringCurveAtPoint(  #109 (line in Coconut source)
        72, (0, 0), [(FONT, BIG, "A"),])  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_glyphs_for_strings)  #108 (line in Coconut source)


@pytest.mark.parametrize(  #114 (line in Coconut source)
    "raw", [b"", b"not a font", b"OTTO" + bytes(8), tinyFont()[:40]])  #115 (line in Coconut source)
def test_what_is_not_a_font(raw: bytes) -> None:  #117 (line in Coconut source)
    assert (isinstance)(decodeFont(raw), Left)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_what_is_not_a_font)  #114 (line in Coconut source)


def test_files(tmp_path) -> None:  #121 (line in Coconut source)
    path = tmp_path / "tiny.ttf"  #122 (line in Coconut source)
    path.write_bytes(tinyFont())  #123 (line in Coconut source)
    assert unsafePerformIO(loadFontFile(str(path))).__fmap__(unitsPerEm) == Right(1000)  #124 (line in Coconut source)
    assert (  #125 (line in Coconut source)
        (isinstance)(  #127 (line in Coconut source)
        raised(lambda: unsafePerformIO(loadFontFile(str(tmp_path / "none.ttf")))),  #126 (line in Coconut source)
        FileNotFoundError))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_files)  #121 (line in Coconut source)


def test_finding_fonts(tmp_path, monkeypatch) -> None:  #131 (line in Coconut source)
    folder = tmp_path / ".fonts" / "tiny"  #132 (line in Coconut source)
    folder.mkdir(parents=True)  #133 (line in Coconut source)
    (folder / "a.ttf").write_bytes(tinyFont("The Test's Own Font"))  #134 (line in Coconut source)
    (folder / "b.ttf").write_bytes(tinyFont("The Test's Own Font", 1))  #135 (line in Coconut source)
    (folder / "broken.ttf").write_bytes(b"nothing")  #136 (line in Coconut source)
    monkeypatch.setenv("HOME", str(tmp_path))  #137 (line in Coconut source)
    monkeypatch.setenv("USERPROFILE", str(tmp_path))  #138 (line in Coconut source)
    cache = unsafePerformIO(buildCache)  #139 (line in Coconut source)
    assert (isinstance)(cache, FontCache)  #140 (line in Coconut source)
    bold = FontDescriptor("The Test's Own Font", FontStyle(True))  #141 (line in Coconut source)
    assert findFontInCache(cache, bold) == Just(os_path.join(str(folder), "b.ttf"))  #142 (line in Coconut source)
    assert findFontInCache(cache, bold._replace(descriptorFamilyName="None")) == nothing  #143 (line in Coconut source)
    assert {bold, bold._replace(descriptorStyle=FontStyle())} <= set(  #144 (line in Coconut source)
        enumerateFonts(cache))  #145 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_finding_fonts)  #131 (line in Coconut source)
