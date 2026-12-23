#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc7f06024

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/tests/test_rasterific.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Graphics.Rasterific."""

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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #3 (line in Coconut source)
from math import hypot  #4 (line in Coconut source)
from math import pi  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.Codec.Picture.Types import Image  #10 (line in Coconut source)
from prelude.Codec.Picture.Types import Pixel8  #10 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGB8  #10 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGBA8  #10 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelYA8  #10 (line in Coconut source)
from prelude.Codec.Picture.Types import generateImage  #10 (line in Coconut source)
from prelude.Codec.Picture.Types import pixelAt  #10 (line in Coconut source)
from prelude.Graphics.Rasterific import Backward  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import Bezier  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import Cap  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import CapRound  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import CapStraight  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import CubicBezier  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import Drawing  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import FillEvenOdd  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import FillMethod  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import FillWinding  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import Forward  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import Join  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import JoinMiter  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import JoinRound  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import Line  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import Path  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import PathCubicBezierCurveTo  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import PathLineTo  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import PathQuadraticBezierCurveTo  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import PlaneBound  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import PointSize  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import Sampler  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import SamplerPad  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import SamplerReflect  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import SamplerRepeat  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import TextRange  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import arcInDirection  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import bezierFromPath  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import boundHeight  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import boundLowerLeftCorner  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import boundWidth  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import circle  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import cubicBezierFromPath  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import dashedStroke  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import dashedStrokeWithOffset  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import drawImage  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import drawImageAtSize  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import drawOrdersOfDrawing  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import ellipse  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import fill  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import fillWithMethod  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import firstPointOf  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import firstTangeantOf  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import foldPoints  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import lastPointOf  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import lastTangeantOf  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import line  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import planeBounds  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import pointsOf  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import polygon  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import polyline  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import printTextAt  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import printTextRanges  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import rectangle  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import renderDrawing  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import renderDrawingAtDpi  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import roundedRectangle  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import stroke  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import transform  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import transformM  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import withClipping  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import withGroupOpacity  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import withPathOrientation  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import withTexture  #11 (line in Coconut source)
from prelude.Graphics.Rasterific import withTransformation  #11 (line in Coconut source)
from prelude.Graphics.Rasterific.Outline import approximatePathLength  #78 (line in Coconut source)
from prelude.Graphics.Rasterific.Outline import dashedStrokize  #78 (line in Coconut source)
from prelude.Graphics.Rasterific.Outline import strokize  #78 (line in Coconut source)
from prelude.Graphics.Rasterific.Texture import linearGradientTexture  #79 (line in Coconut source)
from prelude.Graphics.Rasterific.Texture import modulateTexture  #79 (line in Coconut source)
from prelude.Graphics.Rasterific.Texture import patternTexture  #79 (line in Coconut source)
from prelude.Graphics.Rasterific.Texture import radialGradientTexture  #79 (line in Coconut source)
from prelude.Graphics.Rasterific.Texture import radialGradientWithFocusTexture  #79 (line in Coconut source)
from prelude.Graphics.Rasterific.Texture import sampledImageTexture  #79 (line in Coconut source)
from prelude.Graphics.Rasterific.Texture import shaderTexture  #79 (line in Coconut source)
from prelude.Graphics.Rasterific.Texture import transformTexture  #79 (line in Coconut source)
from prelude.Graphics.Rasterific.Texture import uniformTexture  #79 (line in Coconut source)
from prelude.Graphics.Rasterific.Texture import withSampler  #79 (line in Coconut source)
from prelude.Graphics.Rasterific.Transformations import applyTransformation  #91 (line in Coconut source)
from prelude.Graphics.Rasterific.Transformations import inverseTransformation  #91 (line in Coconut source)
from prelude.Graphics.Rasterific.Transformations import rotateCenter  #91 (line in Coconut source)
from prelude.Graphics.Rasterific.Transformations import scale  #91 (line in Coconut source)
from prelude.Graphics.Rasterific.Transformations import translate  #91 (line in Coconut source)
from prelude.Graphics.Text.TrueType import decodeFont  #98 (line in Coconut source)
from prelude.Linear.V2 import V2  #99 (line in Coconut source)
from prelude.tests.font_helpers import tinyFont  #100 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def ink(drawing: Drawing[T.Any], width: int=8, height: int=8) -> Image[Pixel8]:  #103 (line in Coconut source)
    """A drawing in white on black, so that a pixel is how much of it is covered."""  #104 (line in Coconut source)
    return _coconut_tail_call_of(renderDrawing)(width, height, 0, withTexture(uniformTexture(255), drawing))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ink)  #103 (line in Coconut source)


def rows(img: Image[Pixel8]) -> T.List[T.List[int]]:  #108 (line in Coconut source)
    return [list(img.imageData[y * img.imageWidth:(y + 1) * img.imageWidth]) for y in range(img.imageHeight)]  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rows)  #108 (line in Coconut source)


def area(drawing: Drawing[T.Any], size: int=100) -> float:  #112 (line in Coconut source)
    """How many pixels a drawing covers."""  #113 (line in Coconut source)
    return sum(ink(drawing, size, size).imageData) / 255  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(area)  #112 (line in Coconut source)


BUTT: (_coconut.typing.Tuple[Cap, Cap]) = (CapStraight(0), CapStraight(0))  #117 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #117 (line in Coconut source)


# Coverage:


def test_whole_pixels() -> None:  #123 (line in Coconut source)
    assert rows(ink(fill(rectangle(V2(1, 1), 2, 1)), 4, 3)) == [[0, 0, 0, 0], [0, 255, 255, 0], [0, 0, 0, 0]]  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_whole_pixels)  #123 (line in Coconut source)


def test_parts_of_pixels() -> None:  #127 (line in Coconut source)
    assert rows(ink(fill(rectangle(V2(0.5, 0.25), 1, 1)), 2, 2)) == [[96, 96], [32, 32]]  #128 (line in Coconut source)
# half of a square
    assert rows(ink(fill(polygon([V2(0, 0), V2(2, 0), V2(0, 2)])), 2, 2)) == [[255, 128], [128, 0]]  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parts_of_pixels)  #127 (line in Coconut source)


def test_what_is_outside() -> None:  #133 (line in Coconut source)
    assert rows(ink(fill(rectangle(V2(-5, -5), 6, 20)), 3, 2)) == [[255, 0, 0],] * 2  #134 (line in Coconut source)
    assert rows(ink(fill(rectangle(V2(-5, -5), 20, 20)), 3, 2)) == [[255,] * 3,] * 2  #135 (line in Coconut source)
    assert rows(ink(fill(rectangle(V2(5, 5), 20, 20)), 3, 2)) == [[0,] * 3,] * 2  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_what_is_outside)  #133 (line in Coconut source)


@pytest.mark.parametrize("drawing, expected", [  #139 (line in Coconut source)
    (fill(circle(V2(50, 50), 30)), pi * 900),  #140 (line in Coconut source)
    (fill(ellipse(V2(50, 50), 40, 10)), pi * 400),  #141 (line in Coconut source)
    (fill(roundedRectangle(V2(10, 10), 60, 40, 10, 5)), 60 * 40 - (4 - pi) * 50),  #142 (line in Coconut source)
    (stroke(4, JoinRound(), BUTT, circle(V2(50, 50), 30)), pi * (32**2 - 28**2)),  #143 (line in Coconut source)
    (stroke(10, JoinRound(), BUTT, line(V2(10, 50), V2(90, 50))), 800),  #144 (line in Coconut source)
    (stroke(10, JoinRound(), (CapStraight(1), CapStraight(0)), line(V2(10, 50), V2(80, 50))), 750),  #145 (line in Coconut source)
    (stroke(10, JoinRound(), (CapRound(), CapRound()), line(V2(10, 50), V2(80, 50))), 700 + pi * 25),  #146 (line in Coconut source)
    (stroke(10, JoinMiter(0), BUTT, rectangle(V2(20, 20), 50, 50)), 60**2 - 40**2),  #147 (line in Coconut source)
    (stroke(10, JoinMiter(1), BUTT, rectangle(V2(20, 20), 50, 50)), 60**2 - 40**2 - 4 * 12.5),  #148 (line in Coconut source)
    (stroke(10, JoinRound(), BUTT, rectangle(V2(20, 20), 50, 50)), 60**2 - 40**2 - (4 - pi) * 25),  #149 (line in Coconut source)
    (dashedStroke([10, 5], 4, JoinRound(), BUTT, line(V2(0, 50), V2(30, 50))), 80),  #150 (line in Coconut source)
    (dashedStrokeWithOffset(5, [10, 5], 4, JoinRound(), BUTT, line(V2(0, 50), V2(30, 50))), 80),  #151 (line in Coconut source)
    (dashedStroke([], 4, JoinRound(), BUTT, line(V2(0, 50), V2(30, 50))), 120)])  #152 (line in Coconut source)
def test_areas(drawing: Drawing[Unit], expected: float) -> None:  #154 (line in Coconut source)
    assert area(drawing) == pytest.approx(expected, rel=2e-3)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_areas)  #139 (line in Coconut source)


@pytest.mark.parametrize("method, expected", [(FillWinding(), 255), (FillEvenOdd(), 0)])  #158 (line in Coconut source)
def test_fill_methods(method: FillMethod, expected: int) -> None:  #159 (line in Coconut source)
    both = [rectangle(V2(0, 0), 6, 6), rectangle(V2(2, 2), 2, 2)]  #160 (line in Coconut source)
    img = ink(fillWithMethod(method, both))  #161 (line in Coconut source)
    assert (pixelAt(img, 0, 0), pixelAt(img, 3, 3)) == (255, expected)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fill_methods)  #158 (line in Coconut source)


def test_holes() -> None:  #165 (line in Coconut source)
# (the one inside goes the other way around)
    hole = polygon([V2(2, 2), V2(2, 4), V2(4, 4), V2(4, 2)])  #167 (line in Coconut source)
    assert pixelAt(ink(fill([*rectangle(V2(0, 0), 6, 6), *hole])), 3, 3) == 0  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_holes)  #165 (line in Coconut source)


def test_dashes() -> None:  #171 (line in Coconut source)
    drawn = ink(dashedStroke([2, 1], 2, JoinRound(), BUTT, line(V2(0, 1), V2(8, 1))))  #172 (line in Coconut source)
    assert rows(drawn)[0] == [255, 255, 0, 255, 255, 0, 255, 255]  #173 (line in Coconut source)
    later = ink(dashedStrokeWithOffset(1, [2, 1], 2, JoinRound(), BUTT, line(V2(0, 1), V2(8, 1))))  #174 (line in Coconut source)
    assert rows(later)[0] == [255, 0, 255, 255, 0, 255, 255, 0]  #175 (line in Coconut source)


# Colors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dashes)  #171 (line in Coconut source)


RED = PixelRGBA8(255, 0, 0, 255)  #181 (line in Coconut source)
WHITE = PixelRGBA8(255, 255, 255, 255)  #182 (line in Coconut source)
CLEAR = PixelRGBA8(0, 0, 0, 0)  #183 (line in Coconut source)
EVERYWHERE = fill(rectangle(V2(0, 0), 10, 10))  #184 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def color(texture: T.Any, x: int=0, y: int=0, background: T.Any=WHITE) -> T.Any:  #187 (line in Coconut source)
    return _coconut_tail_call_of(pixelAt)(renderDrawing(10, 10, background, withTexture(texture, EVERYWHERE)), x, y)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(color)  #187 (line in Coconut source)


def test_colors_on_others() -> None:  #191 (line in Coconut source)
    assert color(uniformTexture(RED)) == RED  #192 (line in Coconut source)
    assert color(uniformTexture(PixelRGBA8(255, 0, 0, 128))) == PixelRGBA8(255, 127, 127, 255)  #193 (line in Coconut source)
    assert color(uniformTexture(PixelRGBA8(255, 0, 0, 128)), background=CLEAR) == PixelRGBA8(255, 0, 0, 128)  #194 (line in Coconut source)
    assert color(uniformTexture(CLEAR)) == WHITE  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_colors_on_others)  #191 (line in Coconut source)


@pytest.mark.parametrize("background, px", [  #198 (line in Coconut source)
    (7, 200),  #199 (line in Coconut source)
    (PixelYA8(7, 255), PixelYA8(200, 255)),  #200 (line in Coconut source)
    (PixelRGB8(1, 2, 3), PixelRGB8(4, 5, 6)),  #201 (line in Coconut source)
    (PixelRGBA8(1, 2, 3, 255), PixelRGBA8(4, 5, 6, 255))])  #202 (line in Coconut source)
def test_types_of_pixels(background: T.Any, px: T.Any) -> None:  #204 (line in Coconut source)
    img = renderDrawing(3, 1, background, withTexture(uniformTexture(px), fill(rectangle(V2(1, 0), 1, 1))))  #205 (line in Coconut source)
    assert [pixelAt(img, x, 0) for x in range(3)] == [background, px, background]  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_types_of_pixels)  #198 (line in Coconut source)


def test_black_is_the_default() -> None:  #209 (line in Coconut source)
    assert pixelAt(renderDrawing(2, 2, WHITE, EVERYWHERE), 0, 0) == PixelRGBA8(0, 0, 0, 255)  #210 (line in Coconut source)
    assert pixelAt(renderDrawing(2, 2, 9, EVERYWHERE), 0, 0) == 0  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_black_is_the_default)  #209 (line in Coconut source)


def test_edges_mix() -> None:  #214 (line in Coconut source)
    half = withTexture(uniformTexture(RED), fill(rectangle(V2(0, 0), 0.5, 1)))  #215 (line in Coconut source)
    assert pixelAt(renderDrawing(1, 1, WHITE, half), 0, 0) == PixelRGBA8(255, 127, 127, 255)  #216 (line in Coconut source)
    assert pixelAt(renderDrawing(1, 1, CLEAR, half), 0, 0) == PixelRGBA8(255, 0, 0, 128)  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_edges_mix)  #214 (line in Coconut source)


RAMP = [(0, 0), (1, 200)]  #220 (line in Coconut source)


@pytest.mark.parametrize("sampler, expected", [  #223 (line in Coconut source)
    (SamplerPad(), [25, 75, 125, 175, 200, 200, 200, 200, 200, 200]),  #224 (line in Coconut source)
    (SamplerRepeat(), [25, 75, 125, 175, 25, 75, 125, 175, 25, 75]),  #225 (line in Coconut source)
    (SamplerReflect(), [25, 75, 125, 175, 175, 125, 75, 25, 25, 75])])  #226 (line in Coconut source)
def test_linear_gradients(sampler: Sampler, expected: _coconut.typing.Sequence[int]) -> None:  #228 (line in Coconut source)
    across = withSampler(sampler, linearGradientTexture(RAMP, V2(0, 0), V2(4, 0)))  #229 (line in Coconut source)
    down = withSampler(sampler, linearGradientTexture(RAMP, V2(0, 0), V2(0, 4)))  #230 (line in Coconut source)
    img, other = [renderDrawing(10, 10, 0, withTexture(texture, EVERYWHERE)) for texture in (across, down)]  #231 (line in Coconut source)
    found = [pixelAt(img, x, 5) for x in range(10)]  #232 (line in Coconut source)
    assert all((abs(x - y) <= 1 for x, y in zip(found, expected)))  #233 (line in Coconut source)
    assert [pixelAt(other, 5, y) for y in range(10)] == found  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_linear_gradients)  #223 (line in Coconut source)


def test_radial_gradients() -> None:  #237 (line in Coconut source)
    texture = radialGradientTexture(RAMP, V2(5, 5), 5)  #238 (line in Coconut source)
    assert color(texture, 4, 4, 0) == pytest.approx(200 * hypot(0.5, 0.5) / 5, abs=1.5)  #239 (line in Coconut source)
    assert color(texture, 0, 0, 0) == 200  #240 (line in Coconut source)
# with a focus that's in the middle, it's the same
    centered = radialGradientWithFocusTexture(RAMP, V2(5, 5), 5, V2(5, 5))  #242 (line in Coconut source)
    assert [color(centered, x, 3, 0) for x in range(10)] == pytest.approx(  #243 (line in Coconut source)
        [color(texture, x, 3, 0) for x in range(10)], abs=1)  #244 (line in Coconut source)
# it starts at the focus, and ends at the edge of the circle
    other = radialGradientWithFocusTexture(RAMP, V2(5, 5), 5, V2(2.5, 5.5))  #247 (line in Coconut source)
    assert color(other, 2, 5, 0) == 0  #248 (line in Coconut source)
    assert color(other, 9, 5, 0) == pytest.approx(200 * 7 / 7.475, abs=2)  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_radial_gradients)  #237 (line in Coconut source)


def test_gradients_with_more_colors() -> None:  #252 (line in Coconut source)
    texture = linearGradientTexture([(0, 0), (0.5, 100), (0.5, 200), (1, 0)], V2(0, 0), V2(10, 0))  #253 (line in Coconut source)
    assert [color(texture, x, 0, 0) for x in range(10)] == pytest.approx(  #254 (line in Coconut source)
        [10, 30, 50, 70, 90, 180, 140, 100, 60, 20], abs=1)  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_gradients_with_more_colors)  #252 (line in Coconut source)


PICTURE = generateImage(lambda x, y: 10 * x + 100 * y, 2, 2)  #259 (line in Coconut source)


@pytest.mark.parametrize("sampler, expected", [  #262 (line in Coconut source)
    (SamplerPad(), [0, 10, 10, 10, 10]), (SamplerRepeat(), [0, 10, 0, 10, 0]), (SamplerReflect(), [0, 10, 10, 0, 0])])  #263 (line in Coconut source)
def test_images_as_textures(sampler: Sampler, expected: _coconut.typing.Sequence[int]) -> None:  #265 (line in Coconut source)
    texture = withSampler(sampler, sampledImageTexture(PICTURE))  #266 (line in Coconut source)
    assert [color(texture, x, 0, 0) for x in range(5)] == expected  #267 (line in Coconut source)
    assert [color(texture, 0, x, 0) for x in range(5)] == [10 * x for x in expected]  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_images_as_textures)  #262 (line in Coconut source)


def test_moved_textures() -> None:  #271 (line in Coconut source)
    moved = transformTexture(translate(V2(1, 1)), sampledImageTexture(PICTURE))  #272 (line in Coconut source)
    assert color(moved, 0, 0, 0) == 110  #273 (line in Coconut source)
    between = transformTexture(translate(V2(0.5, 0)), sampledImageTexture(PICTURE))  #274 (line in Coconut source)
    assert color(between, 0, 0, 0) == 5  #275 (line in Coconut source)
# a texture moves with what it's on
    ramp = withTexture(linearGradientTexture(RAMP, V2(0, 0), V2(4, 0)), EVERYWHERE)  #277 (line in Coconut source)
    before, after = (  #278 (line in Coconut source)
        renderDrawing(10, 1, 0, ramp), renderDrawing(10, 1, 0, withTransformation(translate(V2(2, 0)), ramp)))  #279 (line in Coconut source)
    assert [pixelAt(after, x + 2, 0) for x in range(4)] == [pixelAt(before, x, 0) for x in range(4)]  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_moved_textures)  #271 (line in Coconut source)


def test_other_textures() -> None:  #284 (line in Coconut source)
    assert color(shaderTexture(lambda x, y: int(x * 10 + y)), 3, 4, 0) == 39  #285 (line in Coconut source)
    modulated = modulateTexture(uniformTexture(200), linearGradientTexture([(0, 0), (1, 255)], V2(0, 0), V2(10, 0)))  #286 (line in Coconut source)
    assert color(modulated, 4, 0, 0) == pytest.approx(90, abs=1)  #287 (line in Coconut source)
    dots = patternTexture(3, 3, 96, 0, withTexture(uniformTexture(50), fill(rectangle(V2(1, 1), 1, 1))))  #288 (line in Coconut source)
    assert [color(dots, x, 4, 0) for x in range(6)] == [0, 50, 0, 0, 50, 0]  #289 (line in Coconut source)
    assert [color(dots, x, 3, 0) for x in range(6)] == [0,] * 6  #290 (line in Coconut source)


# Drawings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_other_textures)  #284 (line in Coconut source)


def test_drawings_are_a_monad() -> None:  #296 (line in Coconut source)
    @do  #297 (line in Coconut source)
    async def both() -> Drawing[int]:  #298 (line in Coconut source)
        await fill(rectangle(V2(0, 0), 1, 1))  #299 (line in Coconut source)
        await fill(rectangle(V2(2, 0), 1, 1))  #300 (line in Coconut source)
        return Drawing.__pure__(3)  #301 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(both, None, lambda: {"Drawing": lambda: Drawing, "int": lambda: int})  #297 (line in Coconut source)


    drawing = both()  #303 (line in Coconut source)
    assert drawing.result == 3, _coconut_assert_msg('drawing.result == 3', 'drawing.result', drawing.result)  #304 (line in Coconut source)
    assert rows(ink(drawing, 4, 1)) == [[255, 0, 255, 0],]  #305 (line in Coconut source)
    joined = fill(rectangle(V2(0, 0), 1, 1)).__mappend__(fill(rectangle(V2(2, 0), 1, 1)))  #306 (line in Coconut source)
    assert ink(joined, 4, 1) == ink(drawing, 4, 1)  #307 (line in Coconut source)
    assert rows(ink(Drawing.__mempty__(), 2, 1)) == [[0, 0],]  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_drawings_are_a_monad)  #296 (line in Coconut source)


def test_clipping() -> None:  #311 (line in Coconut source)
    left = fill(rectangle(V2(0, 0), 2, 9))  #312 (line in Coconut source)
    assert rows(ink(withClipping(left, EVERYWHERE), 4, 1)) == [[255, 255, 0, 0],]  #313 (line in Coconut source)
    both = withClipping(left, withClipping(fill(rectangle(V2(1, 0), 9, 9)), EVERYWHERE))  #314 (line in Coconut source)
    assert rows(ink(both, 4, 1)) == [[0, 255, 0, 0],]  #315 (line in Coconut source)
# an edge is only as faint as the clip is
    assert rows(ink(withClipping(fill(rectangle(V2(0, 0), 1.5, 9)), EVERYWHERE), 3, 1)) == [[255, 128, 0],]  #317 (line in Coconut source)
    after = withClipping(left, EVERYWHERE).__mappend__(fill(rectangle(V2(3, 0), 1, 1)))  #318 (line in Coconut source)
    assert rows(ink(after, 4, 1)) == [[255, 255, 0, 255],]  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_clipping)  #311 (line in Coconut source)


def test_group_opacity() -> None:  #322 (line in Coconut source)
# what's under other things in the group can't be seen
    group = withTexture(uniformTexture(RED), EVERYWHERE).__mappend__(  #324 (line in Coconut source)
        withTexture(uniformTexture(PixelRGBA8(0, 0, 255, 255)), EVERYWHERE))  #325 (line in Coconut source)
    assert pixelAt(renderDrawing(2, 2, WHITE, withGroupOpacity(128, group)), 0, 0) == PixelRGBA8(127, 127, 255, 255)  #327 (line in Coconut source)
    assert (  #328 (line in Coconut source)
        pixelAt(renderDrawing(2, 2, 0, withGroupOpacity(128, withTexture(uniformTexture(255), EVERYWHERE))), 0, 0)  #329 (line in Coconut source)
        == 128)  #330 (line in Coconut source)
    empty = withGroupOpacity(128, Drawing.__mempty__())  #332 (line in Coconut source)
    assert renderDrawing(2, 2, WHITE, empty) == renderDrawing(2, 2, WHITE, Drawing.__mempty__())  #333 (line in Coconut source)
    outside = withGroupOpacity(128, fill(rectangle(V2(5, 5), 2, 2)))  #334 (line in Coconut source)
    assert renderDrawing(2, 2, WHITE, outside) == renderDrawing(2, 2, WHITE, Drawing.__mempty__())  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_group_opacity)  #322 (line in Coconut source)


def test_transformations() -> None:  #338 (line in Coconut source)
    square = fill(rectangle(V2(0, 0), 1, 1))  #339 (line in Coconut source)
    assert rows(ink(withTransformation(translate(V2(1, 0)), square), 3, 1)) == [[0, 255, 0],]  #340 (line in Coconut source)
# what's inside happens first
    inside = withTransformation(scale(2, 1), withTransformation(translate(V2(1, 0)), square))  #342 (line in Coconut source)
    assert rows(ink(inside, 5, 1)) == [[0, 0, 255, 255, 0],]  #343 (line in Coconut source)
    turned = withTransformation(rotateCenter(pi / 2, V2(1, 1)), fill(rectangle(V2(0, 0), 2, 1)))  #344 (line in Coconut source)
    assert rows(ink(turned, 2, 2)) == [[0, 255], [0, 255]]  #345 (line in Coconut source)
    assert inverseTransformation(scale(2, 4)) == Just(scale(0.5, 0.25))  #346 (line in Coconut source)
    assert inverseTransformation(scale(0, 1)) != Just(scale(0, 1))  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_transformations)  #338 (line in Coconut source)


def test_images() -> None:  #350 (line in Coconut source)
    drawn = renderDrawing(4, 3, 7, drawImage(PICTURE, 0, V2(1, 1)))  #351 (line in Coconut source)
    assert rows(drawn) == [[7, 7, 7, 7], [7, 0, 10, 7], [7, 100, 110, 7]]  #352 (line in Coconut source)
    larger = renderDrawing(8, 8, 7, drawImageAtSize(PICTURE, 0, V2(0, 0), 8, 8))  #353 (line in Coconut source)
    assert [pixelAt(larger, *at) for at in ((0, 0), (7, 0), (0, 7), (7, 7))] == [0, 10, 100, 110]  #354 (line in Coconut source)
    bordered = renderDrawing(6, 6, 7, withTexture(uniformTexture(255), drawImage(PICTURE, 2, V2(2, 2))))  #355 (line in Coconut source)
    assert pixelAt(bordered, 0, 0) == 7  #356 (line in Coconut source)
    assert pixelAt(bordered, 1, 3) == pixelAt(bordered, 4, 2) == 131  #357 (line in Coconut source)


# Text:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_images)  #350 (line in Coconut source)


@_coconut_match_params('1 _coconut_match_arg_0')  #363 (line in Coconut source)
def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #363 (line in Coconut source)
    _coconut_match_check_0 = False  #363 (line in Coconut source)
    if TYPE_CHECKING:  #363 (line in Coconut source)
        _coconut_match_set_name_font = _coconut_sentinel  #363 (line in Coconut source)
        font = _coconut_sentinel  #363 (line in Coconut source)
    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #363 (line in Coconut source)

    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #363 (line in Coconut source)
    if _coconut_match_args_len == 1:  #363 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #363 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_0, Right):  #363 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #363 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #363 (line in Coconut source)
                _coconut_match_set_name_font = _coconut_match_temp_1[0]  #363 (line in Coconut source)
                if not _coconut_match_kwargs:  #363 (line in Coconut source)
                    _coconut_match_check_0 = True  #363 (line in Coconut source)
    if _coconut_match_check_0:  #363 (line in Coconut source)
        font = _coconut_match_set_name_font  #363 (line in Coconut source)
    if _coconut_match_check_0 is False:  #363 (line in Coconut source)
        raise _coconut_FunctionMatchError('FONT = decodeFont(tinyFont()) |> (def (Right(font)) => font)', _coconut_match_args, _coconut_match_kwargs)  #363 (line in Coconut source)
    return font  #363 (line in Coconut source)

FONT = ((_coconut_lambda_0))(decodeFont(tinyFont()))  #363 (line in Coconut source)


def test_text() -> None:  #366 (line in Coconut source)
# (a triangle that's 60 wide and 70 tall)
    assert area(printTextAt(FONT, PointSize(75), V2(10, 90), "A")) == pytest.approx(2100, rel=2e-3)  #368 (line in Coconut source)
    at_other = ink(  #369 (line in Coconut source)
        fill([Line(V2(10, 90), V2(40, 20)), Line(V2(40, 20), V2(70, 90)), Line(V2(70, 90), V2(10, 90))]), 100, 100)  #370 (line in Coconut source)
    assert ink(printTextAt(FONT, PointSize(75), V2(10, 90), "A"), 100, 100) == at_other  #372 (line in Coconut source)
    small = renderDrawingAtDpi(  #373 (line in Coconut source)
        100, 100, 72, 0, withTexture(uniformTexture(255), printTextAt(FONT, PointSize(100), V2(10, 90), "A")))  #374 (line in Coconut source)
    assert small == at_other, _coconut_assert_msg('small == at_other', 'small', small, 'at_other', at_other)  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_text)  #366 (line in Coconut source)


def test_texts_with_colors() -> None:  #379 (line in Coconut source)
    texts = printTextRanges(V2(0, 9), [  #380 (line in Coconut source)
        TextRange(FONT, PointSize(7.5), "A", uniformTexture(200)), TextRange(FONT, PointSize(7.5), "A")])  #381 (line in Coconut source)
    img = renderDrawing(12, 10, 0, withTexture(uniformTexture(100), texts))  #383 (line in Coconut source)
    assert (pixelAt(img, 3, 8), pixelAt(img, 9, 8)) == (200, 100)  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_texts_with_colors)  #379 (line in Coconut source)


def test_along_a_path() -> None:  #387 (line in Coconut source)
    down = Path(V2(5, 0), False, [PathLineTo(V2(5, 10)),])  #388 (line in Coconut source)
    drawn = ink(withPathOrientation(down, 0, fill(rectangle(V2(2, 0), 2, 1))), 10, 10)  #389 (line in Coconut source)
# what's below a path that goes to the right is to the left of one that goes down
    assert [(x, y) for x in range(10) for y in range(10) if pixelAt(drawn, x, y)] == [(4, 2), (4, 3)]  #391 (line in Coconut source)
    assert not any(ink(withPathOrientation(down, 0, fill(rectangle(V2(20, 0), 2, 1))), 10, 10).imageData)  #392 (line in Coconut source)
    with_text = withPathOrientation(down, 0, printTextAt(FONT, PointSize(3), V2(0, 0), "A O"))  #393 (line in Coconut source)
    assert any(ink(with_text, 10, 10).imageData)  #394 (line in Coconut source)


# Shapes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_along_a_path)  #387 (line in Coconut source)


PATH = Path(V2(0, 0), True, [  #400 (line in Coconut source)
    PathLineTo(V2(4, 0)),  #401 (line in Coconut source)
    PathQuadraticBezierCurveTo(V2(6, 2), V2(4, 4)),  #402 (line in Coconut source)
    PathCubicBezierCurveTo(V2(3, 5), V2(1, 5), V2(0, 4))])  #403 (line in Coconut source)


def test_shapes() -> None:  #407 (line in Coconut source)
    assert polyline([V2(0, 0), V2(1, 0), V2(1, 1)]) == [Line(V2(0, 0), V2(1, 0)), Line(V2(1, 0), V2(1, 1))]  #408 (line in Coconut source)
    assert polygon([V2(0, 0), V2(1, 0)]) == []  #409 (line in Coconut source)
    assert len(polygon([V2(0, 0), V2(1, 0), V2(1, 1)])) == 3  #410 (line in Coconut source)
    assert bezierFromPath([V2(0, 0), V2(1, 1), V2(2, 0), V2(3, 1), V2(4, 0)]) == [  #411 (line in Coconut source)
        Bezier(V2(0, 0), V2(1, 1), V2(2, 0)), Bezier(V2(2, 0), V2(3, 1), V2(4, 0))]  #412 (line in Coconut source)
    assert cubicBezierFromPath([V2(i, i) for i in range(4)]) == [CubicBezier(*(V2(i, i) for i in range(4))),]  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_shapes)  #407 (line in Coconut source)


def test_paths() -> None:  #417 (line in Coconut source)
    assert PATH.__toPrimitives__() == [  #418 (line in Coconut source)
        Line(V2(0, 0), V2(4, 0)),  #419 (line in Coconut source)
        Bezier(V2(4, 0), V2(6, 2), V2(4, 4)),  #420 (line in Coconut source)
        CubicBezier(V2(4, 4), V2(3, 5), V2(1, 5), V2(0, 4)),  #421 (line in Coconut source)
        Line(V2(0, 4), V2(0, 0))]  #422 (line in Coconut source)
    assert len(pointsOf(PATH)) == 7  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_paths)  #417 (line in Coconut source)


def test_points() -> None:  #427 (line in Coconut source)
    moved = transform(_coconut_partial(applyTransformation, translate(V2(1, 2))), PATH)  #428 (line in Coconut source)
    assert pointsOf(moved) == [point + V2(1, 2) for point in pointsOf(PATH)]  #429 (line in Coconut source)
    assert moved.pathCommand[0] == PathLineTo(V2(5, 2))  #430 (line in Coconut source)
    assert transform(lambda p: p * 2, [Line(V2(0, 1), V2(2, 3)),]) == [Line(V2(0, 2), V2(4, 6)),]  #431 (line in Coconut source)
    assert transformM(lambda p: Just(p * 2), PATH) == Just(transform(lambda p: p * 2, PATH))  #432 (line in Coconut source)
    assert transformM(lambda p: Just(p) if p.x < 3 else [], V2(4, 4)) == []  #433 (line in Coconut source)
    assert foldPoints(lambda total, p: total + p.x, 0, line(V2(1, 2), V2(3, 4))) == 4  #434 (line in Coconut source)
    curve = Bezier(V2(0, 0), V2(1, 1), V2(2, 0))  #435 (line in Coconut source)
    assert (firstPointOf(curve), lastPointOf(curve)) == (V2(0, 0), V2(2, 0))  #436 (line in Coconut source)
    assert (firstTangeantOf(curve), lastTangeantOf(curve)) == (V2(1, 1), V2(1, -1))  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_points)  #427 (line in Coconut source)


def test_bounds() -> None:  #440 (line in Coconut source)
    box = planeBounds(PATH)  #441 (line in Coconut source)
    assert (isinstance)(box, PlaneBound)  #442 (line in Coconut source)
    assert (boundLowerLeftCorner(box), boundWidth(box), boundHeight(box)) == (V2(0, 4.75), 5, 4.75)  #443 (line in Coconut source)
    orders = drawOrdersOfDrawing(10, 10, 96, 0, withTransformation(translate(V2(1, 1)), fill(PATH)))  #444 (line in Coconut source)
    assert len(orders) == 1  #445 (line in Coconut source)
    assert boundLowerLeftCorner(planeBounds(orders[0])) == V2(1, 5.75)  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bounds)  #440 (line in Coconut source)


@pytest.mark.parametrize("join, caps", [  #449 (line in Coconut source)
    (JoinRound(), (CapRound(), CapRound())), (JoinMiter(0), BUTT), (JoinMiter(5), (CapStraight(1), CapStraight(1)))])  #450 (line in Coconut source)
def test_strokize(join: Join, caps: (_coconut.typing.Tuple[Cap, Cap])) -> None:  #452 (line in Coconut source)
    shape = polyline([V2(20, 20), V2(80, 20), V2(50, 70)])  #453 (line in Coconut source)
    assert area(fill(strokize(10, join, caps, shape))) == pytest.approx(area(stroke(10, join, caps, shape)), rel=1e-3)  #454 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_strokize)  #449 (line in Coconut source)


def test_dashed_strokize() -> None:  #457 (line in Coconut source)
    dashes = dashedStrokize(0, [10, 5], 4, JoinRound(), BUTT, line(V2(0, 50), V2(30, 50)))  #458 (line in Coconut source)
    assert len(dashes) == 2  #459 (line in Coconut source)
    assert area(fill(dashes)) == pytest.approx(80, rel=1e-3)  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dashed_strokize)  #457 (line in Coconut source)


def test_lengths() -> None:  #463 (line in Coconut source)
    assert approximatePathLength(Path(V2(0, 0), False, [PathLineTo(V2(3, 4)),])) == pytest.approx(5)  #464 (line in Coconut source)
    arc = Path(V2(10, 0), False, arcInDirection(V2(0, 0), 10, Forward(), 0.001, 0, pi))  #465 (line in Coconut source)
    assert approximatePathLength(arc) == pytest.approx(10 * pi, rel=2e-3)  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lengths)  #463 (line in Coconut source)


def test_arcs() -> None:  #469 (line in Coconut source)
    commands = arcInDirection(V2(1, 1), 2, Forward(), 0.01, 0, pi)  #470 (line in Coconut source)
    end, = commands[-1:]  #471 (line in Coconut source)
    assert (isinstance)(end, PathCubicBezierCurveTo)  #472 (line in Coconut source)
    assert tuple(end.to) == pytest.approx((-1, 1))  #473 (line in Coconut source)
    back = arcInDirection(V2(1, 1), 2, Backward(), 0.01, 0, pi)  #474 (line in Coconut source)
    last, = back[-1:]  #475 (line in Coconut source)
    assert (isinstance)(last, PathCubicBezierCurveTo)  #476 (line in Coconut source)
    assert tuple(last.to) == pytest.approx((3, 1))  #477 (line in Coconut source)
    precise = arcInDirection(V2(0, 0), 100, Forward(), 1e-6, 0, pi)  #478 (line in Coconut source)
    assert len(precise) > len(commands)  #479 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_arcs)  #469 (line in Coconut source)
