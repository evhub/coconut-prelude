#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x388bc5bc

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_rasterific.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Graphics.Rasterific."""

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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)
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
from prelude.Graphics.Rasterific import Backward  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import Bezier  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import Cap  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import CapRound  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import CapStraight  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import CubicBezier  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import Drawing  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import FillEvenOdd  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import FillMethod  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import FillWinding  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import Forward  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import Join  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import JoinMiter  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import JoinRound  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import Line  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import Path  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import PathCubicBezierCurveTo  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import PathLineTo  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import PathQuadraticBezierCurveTo  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import PlaneBound  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import PointSize  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import Sampler  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import SamplerPad  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import SamplerReflect  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import SamplerRepeat  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import TextRange  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import arcInDirection  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import bezierFromPath  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import boundHeight  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import boundLowerLeftCorner  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import boundWidth  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import circle  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import cubicBezierFromPath  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import dashedStroke  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import dashedStrokeWithOffset  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import drawImage  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import drawImageAtSize  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import drawOrdersOfDrawing  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import ellipse  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import fill  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import fillWithMethod  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import firstPointOf  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import firstTangeantOf  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import foldPoints  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import lastPointOf  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import lastTangeantOf  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import line  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import planeBounds  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import pointsOf  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import polygon  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import polyline  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import printTextAt  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import printTextRanges  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import rectangle  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import renderDrawing  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import renderDrawingAtDpi  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import roundedRectangle  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import stroke  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import transform  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import transformM  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import withClipping  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import withGroupOpacity  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import withPathOrientation  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import withTexture  #19 (line in Coconut source)
from prelude.Graphics.Rasterific import withTransformation  #19 (line in Coconut source)
from prelude.Graphics.Rasterific.Outline import approximatePathLength  #86 (line in Coconut source)
from prelude.Graphics.Rasterific.Outline import dashedStrokize  #86 (line in Coconut source)
from prelude.Graphics.Rasterific.Outline import strokize  #86 (line in Coconut source)
from prelude.Graphics.Rasterific.Texture import linearGradientTexture  #91 (line in Coconut source)
from prelude.Graphics.Rasterific.Texture import modulateTexture  #91 (line in Coconut source)
from prelude.Graphics.Rasterific.Texture import patternTexture  #91 (line in Coconut source)
from prelude.Graphics.Rasterific.Texture import radialGradientTexture  #91 (line in Coconut source)
from prelude.Graphics.Rasterific.Texture import radialGradientWithFocusTexture  #91 (line in Coconut source)
from prelude.Graphics.Rasterific.Texture import sampledImageTexture  #91 (line in Coconut source)
from prelude.Graphics.Rasterific.Texture import shaderTexture  #91 (line in Coconut source)
from prelude.Graphics.Rasterific.Texture import transformTexture  #91 (line in Coconut source)
from prelude.Graphics.Rasterific.Texture import uniformTexture  #91 (line in Coconut source)
from prelude.Graphics.Rasterific.Texture import withSampler  #91 (line in Coconut source)
from prelude.Graphics.Rasterific.Transformations import applyTransformation  #103 (line in Coconut source)
from prelude.Graphics.Rasterific.Transformations import inverseTransformation  #103 (line in Coconut source)
from prelude.Graphics.Rasterific.Transformations import rotateCenter  #103 (line in Coconut source)
from prelude.Graphics.Rasterific.Transformations import scale  #103 (line in Coconut source)
from prelude.Graphics.Rasterific.Transformations import translate  #103 (line in Coconut source)
from prelude.Graphics.Text.TrueType import decodeFont  #110 (line in Coconut source)
from prelude.Linear.V2 import V2  #111 (line in Coconut source)
from prelude.tests.font_helpers import tinyFont  #112 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def ink(drawing: Drawing[T.Any], width: int=8, height: int=8) -> Image[Pixel8]:  #115 (line in Coconut source)
    """A drawing in white on black, so that a pixel is how much of it is covered."""  #116 (line in Coconut source)
    return _coconut_tail_call_of(renderDrawing)(width, height, 0, withTexture(uniformTexture(255), drawing))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ink)  #115 (line in Coconut source)


def rows(img: Image[Pixel8]) -> T.List[T.List[int]]:  #120 (line in Coconut source)
    return [  #121 (line in Coconut source)
        list(img.imageData[y * img.imageWidth:(y + 1) * img.imageWidth])  #122 (line in Coconut source)
        for y in range(img.imageHeight)]  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rows)  #120 (line in Coconut source)


def area(drawing: Drawing[T.Any], size: int=100) -> float:  #127 (line in Coconut source)
    """How many pixels a drawing covers."""  #128 (line in Coconut source)
    return sum(ink(drawing, size, size).imageData) / 255  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(area)  #127 (line in Coconut source)


BUTT: (_coconut.typing.Tuple[Cap, Cap]) = (CapStraight(0), CapStraight(0))  #132 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #132 (line in Coconut source)


# Coverage:


def test_whole_pixels() -> None:  #138 (line in Coconut source)
    assert rows(ink(fill(rectangle(V2(1, 1), 2, 1)), 4, 3)) == [  #139 (line in Coconut source)
        [0, 0, 0, 0], [0, 255, 255, 0], [0, 0, 0, 0]]  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_whole_pixels)  #138 (line in Coconut source)


def test_parts_of_pixels() -> None:  #144 (line in Coconut source)
    assert rows(ink(fill(rectangle(V2(0.5, 0.25), 1, 1)), 2, 2)) == [[96, 96], [32, 32]]  #145 (line in Coconut source)
    # half of a square
    assert rows(ink(fill(polygon([V2(0, 0), V2(2, 0), V2(0, 2)])), 2, 2)) == [  #147 (line in Coconut source)
        [255, 128], [128, 0]]  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parts_of_pixels)  #144 (line in Coconut source)


def test_what_is_outside() -> None:  #152 (line in Coconut source)
    assert rows(ink(fill(rectangle(V2(-5, -5), 6, 20)), 3, 2)) == [[255, 0, 0],] * 2  #153 (line in Coconut source)
    assert rows(ink(fill(rectangle(V2(-5, -5), 20, 20)), 3, 2)) == [[255,] * 3,] * 2  #154 (line in Coconut source)
    assert rows(ink(fill(rectangle(V2(5, 5), 20, 20)), 3, 2)) == [[0,] * 3,] * 2  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_what_is_outside)  #152 (line in Coconut source)


@pytest.mark.parametrize("drawing, expected", [  #158 (line in Coconut source)
    (fill(circle(V2(50, 50), 30)), pi * 900),  #159 (line in Coconut source)
    (fill(ellipse(V2(50, 50), 40, 10)), pi * 400),  #160 (line in Coconut source)
    (fill(roundedRectangle(V2(10, 10), 60, 40, 10, 5)), 60 * 40 - (4 - pi) * 50),  #161 (line in Coconut source)
    (stroke(4, JoinRound(), BUTT, circle(V2(50, 50), 30)), pi * (32**2 - 28**2)),  #162 (line in Coconut source)
    (stroke(10, JoinRound(), BUTT, line(V2(10, 50), V2(90, 50))), 800), (  #163 (line in Coconut source)
        stroke(  #165 (line in Coconut source)
            10,  #166 (line in Coconut source)
            JoinRound(),  #167 (line in Coconut source)
            (CapStraight(1), CapStraight(0)),  #168 (line in Coconut source)
            line(V2(10, 50), V2(80, 50))), 750), (  #169 (line in Coconut source)
        stroke(10, JoinRound(), (CapRound(), CapRound()), line(V2(10, 50), V2(80, 50))),  #174 (line in Coconut source)
        700 + pi * 25),  #175 (line in Coconut source)
    (stroke(10, JoinMiter(0), BUTT, rectangle(V2(20, 20), 50, 50)), 60**2 - 40**2), (  #177 (line in Coconut source)
        stroke(10, JoinMiter(1), BUTT, rectangle(V2(20, 20), 50, 50)),  #179 (line in Coconut source)
        60**2 - 40**2 - 4 * 12.5), (  #180 (line in Coconut source)
        stroke(10, JoinRound(), BUTT, rectangle(V2(20, 20), 50, 50)),  #183 (line in Coconut source)
        60**2 - 40**2 - (4 - pi) * 25),  #184 (line in Coconut source)
    (dashedStroke([10, 5], 4, JoinRound(), BUTT, line(V2(0, 50), V2(30, 50))), 80), (  #186 (line in Coconut source)
        dashedStrokeWithOffset(  #188 (line in Coconut source)
            5, [10, 5], 4, JoinRound(), BUTT, line(V2(0, 50), V2(30, 50))),  #189 (line in Coconut source)
        80),  #191 (line in Coconut source)
    (dashedStroke([], 4, JoinRound(), BUTT, line(V2(0, 50), V2(30, 50))), 120)])  #193 (line in Coconut source)
def test_areas(drawing: Drawing[Unit], expected: float) -> None:  #195 (line in Coconut source)
    assert area(drawing) == pytest.approx(expected, rel=2e-3)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_areas)  #158 (line in Coconut source)


@pytest.mark.parametrize("method, expected", [(FillWinding(), 255), (FillEvenOdd(), 0)])  #199 (line in Coconut source)
def test_fill_methods(method: FillMethod, expected: int) -> None:  #200 (line in Coconut source)
    both = [rectangle(V2(0, 0), 6, 6), rectangle(V2(2, 2), 2, 2)]  #201 (line in Coconut source)
    img = ink(fillWithMethod(method, both))  #202 (line in Coconut source)
    assert (pixelAt(img, 0, 0), pixelAt(img, 3, 3)) == (255, expected)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fill_methods)  #199 (line in Coconut source)


def test_holes() -> None:  #206 (line in Coconut source)
    # (the one inside goes the other way around)
    hole = polygon([V2(2, 2), V2(2, 4), V2(4, 4), V2(4, 2)])  #208 (line in Coconut source)
    assert pixelAt(ink(fill([*rectangle(V2(0, 0), 6, 6), *hole])), 3, 3) == 0  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_holes)  #206 (line in Coconut source)


def test_dashes() -> None:  #212 (line in Coconut source)
    drawn = ink(dashedStroke([2, 1], 2, JoinRound(), BUTT, line(V2(0, 1), V2(8, 1))))  #213 (line in Coconut source)
    assert rows(drawn)[0] == [255, 255, 0, 255, 255, 0, 255, 255]  #214 (line in Coconut source)
    later = ink(  #215 (line in Coconut source)
        dashedStrokeWithOffset(1, [2, 1], 2, JoinRound(), BUTT, line(V2(0, 1), V2(8, 1))))  #216 (line in Coconut source)
    assert rows(later)[0] == [255, 0, 255, 255, 0, 255, 255, 0]  #218 (line in Coconut source)


# Colors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dashes)  #212 (line in Coconut source)


RED = PixelRGBA8(255, 0, 0, 255)  #224 (line in Coconut source)
WHITE = PixelRGBA8(255, 255, 255, 255)  #225 (line in Coconut source)
CLEAR = PixelRGBA8(0, 0, 0, 0)  #226 (line in Coconut source)
EVERYWHERE = fill(rectangle(V2(0, 0), 10, 10))  #227 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def color(texture: T.Any, x: int=0, y: int=0, background: T.Any=WHITE) -> T.Any:  #230 (line in Coconut source)
    return _coconut_tail_call_of(pixelAt)(renderDrawing(10, 10, background, withTexture(texture, EVERYWHERE)), x, y)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(color)  #230 (line in Coconut source)


def test_colors_on_others() -> None:  #234 (line in Coconut source)
    assert color(uniformTexture(RED)) == RED  #235 (line in Coconut source)
    assert color(uniformTexture(PixelRGBA8(255, 0, 0, 128))) == PixelRGBA8(  #236 (line in Coconut source)
        255, 127, 127, 255)  #237 (line in Coconut source)
    assert (  #239 (line in Coconut source)
        color(uniformTexture(PixelRGBA8(255, 0, 0, 128)), background=CLEAR)  #240 (line in Coconut source)
        == PixelRGBA8(255, 0, 0, 128))  #241 (line in Coconut source)
    assert color(uniformTexture(CLEAR)) == WHITE  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_colors_on_others)  #234 (line in Coconut source)


@pytest.mark.parametrize("background, px", [  #246 (line in Coconut source)
    (7, 200),  #247 (line in Coconut source)
    (PixelYA8(7, 255), PixelYA8(200, 255)),  #248 (line in Coconut source)
    (PixelRGB8(1, 2, 3), PixelRGB8(4, 5, 6)),  #249 (line in Coconut source)
    (PixelRGBA8(1, 2, 3, 255), PixelRGBA8(4, 5, 6, 255))])  #250 (line in Coconut source)
def test_types_of_pixels(background: T.Any, px: T.Any) -> None:  #252 (line in Coconut source)
    img = renderDrawing(  #253 (line in Coconut source)
        3,  #254 (line in Coconut source)
        1,  #255 (line in Coconut source)
        background,  #256 (line in Coconut source)
        withTexture(uniformTexture(px), fill(rectangle(V2(1, 0), 1, 1))))  #257 (line in Coconut source)
    assert [pixelAt(img, x, 0) for x in range(3)] == [background, px, background]  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_types_of_pixels)  #246 (line in Coconut source)


def test_black_is_the_default() -> None:  #262 (line in Coconut source)
    assert pixelAt(renderDrawing(2, 2, WHITE, EVERYWHERE), 0, 0) == PixelRGBA8(  #263 (line in Coconut source)
        0, 0, 0, 255)  #264 (line in Coconut source)
    assert pixelAt(renderDrawing(2, 2, 9, EVERYWHERE), 0, 0) == 0  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_black_is_the_default)  #262 (line in Coconut source)


def test_edges_mix() -> None:  #269 (line in Coconut source)
    half = withTexture(uniformTexture(RED), fill(rectangle(V2(0, 0), 0.5, 1)))  #270 (line in Coconut source)
    assert pixelAt(renderDrawing(1, 1, WHITE, half), 0, 0) == PixelRGBA8(  #271 (line in Coconut source)
        255, 127, 127, 255)  #272 (line in Coconut source)
    assert pixelAt(renderDrawing(1, 1, CLEAR, half), 0, 0) == PixelRGBA8(255, 0, 0, 128)  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_edges_mix)  #269 (line in Coconut source)


RAMP = [(0, 0), (1, 200)]  #277 (line in Coconut source)


@pytest.mark.parametrize("sampler, expected", [  #280 (line in Coconut source)
    (SamplerPad(), [25, 75, 125, 175, 200, 200, 200, 200, 200, 200]),  #281 (line in Coconut source)
    (SamplerRepeat(), [25, 75, 125, 175, 25, 75, 125, 175, 25, 75]),  #282 (line in Coconut source)
    (SamplerReflect(), [25, 75, 125, 175, 175, 125, 75, 25, 25, 75])])  #283 (line in Coconut source)
def test_linear_gradients(sampler: Sampler, expected: _coconut.typing.Sequence[int]) -> None:  #285 (line in Coconut source)
    across = withSampler(sampler, linearGradientTexture(RAMP, V2(0, 0), V2(4, 0)))  #286 (line in Coconut source)
    down = withSampler(sampler, linearGradientTexture(RAMP, V2(0, 0), V2(0, 4)))  #287 (line in Coconut source)
    img, other = [  #288 (line in Coconut source)
        renderDrawing(10, 10, 0, withTexture(texture, EVERYWHERE))  #289 (line in Coconut source)
        for texture in (across, down)]  #290 (line in Coconut source)
    found = [pixelAt(img, x, 5) for x in range(10)]  #292 (line in Coconut source)
    assert all((abs(x - y) <= 1 for x, y in zip(found, expected)))  #293 (line in Coconut source)
    assert [pixelAt(other, 5, y) for y in range(10)] == found  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_linear_gradients)  #280 (line in Coconut source)


def test_radial_gradients() -> None:  #297 (line in Coconut source)
    texture = radialGradientTexture(RAMP, V2(5, 5), 5)  #298 (line in Coconut source)
    assert color(texture, 4, 4, 0) == pytest.approx(200 * hypot(0.5, 0.5) / 5, abs=1.5)  #299 (line in Coconut source)
    assert color(texture, 0, 0, 0) == 200  #300 (line in Coconut source)
    # with a focus that's in the middle, it's the same
    centered = radialGradientWithFocusTexture(RAMP, V2(5, 5), 5, V2(5, 5))  #302 (line in Coconut source)
    assert [color(centered, x, 3, 0) for x in range(10)] == pytest.approx(  #303 (line in Coconut source)
        [color(texture, x, 3, 0) for x in range(10)], abs=1)  #304 (line in Coconut source)
    # it starts at the focus, and ends at the edge of the circle
    other = radialGradientWithFocusTexture(RAMP, V2(5, 5), 5, V2(2.5, 5.5))  #307 (line in Coconut source)
    assert color(other, 2, 5, 0) == 0  #308 (line in Coconut source)
    assert color(other, 9, 5, 0) == pytest.approx(200 * 7 / 7.475, abs=2)  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_radial_gradients)  #297 (line in Coconut source)


def test_gradients_with_more_colors() -> None:  #312 (line in Coconut source)
    texture = linearGradientTexture(  #313 (line in Coconut source)
        [(0, 0), (0.5, 100), (0.5, 200), (1, 0)], V2(0, 0), V2(10, 0))  #314 (line in Coconut source)
    assert [color(texture, x, 0, 0) for x in range(10)] == pytest.approx(  #316 (line in Coconut source)
        [10, 30, 50, 70, 90, 180, 140, 100, 60, 20], abs=1)  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_gradients_with_more_colors)  #312 (line in Coconut source)


PICTURE = generateImage(lambda x, y: 10 * x + 100 * y, 2, 2)  #321 (line in Coconut source)


@pytest.mark.parametrize("sampler, expected", [  #324 (line in Coconut source)
    (SamplerPad(), [0, 10, 10, 10, 10]),  #325 (line in Coconut source)
    (SamplerRepeat(), [0, 10, 0, 10, 0]),  #326 (line in Coconut source)
    (SamplerReflect(), [0, 10, 10, 0, 0])])  #327 (line in Coconut source)
def test_images_as_textures(sampler: Sampler, expected: _coconut.typing.Sequence[int]) -> None:  #329 (line in Coconut source)
    texture = withSampler(sampler, sampledImageTexture(PICTURE))  #330 (line in Coconut source)
    assert [color(texture, x, 0, 0) for x in range(5)] == expected  #331 (line in Coconut source)
    assert [color(texture, 0, x, 0) for x in range(5)] == [10 * x for x in expected]  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_images_as_textures)  #324 (line in Coconut source)


def test_moved_textures() -> None:  #335 (line in Coconut source)
    moved = transformTexture(translate(V2(1, 1)), sampledImageTexture(PICTURE))  #336 (line in Coconut source)
    assert color(moved, 0, 0, 0) == 110  #337 (line in Coconut source)
    between = transformTexture(translate(V2(0.5, 0)), sampledImageTexture(PICTURE))  #338 (line in Coconut source)
    assert color(between, 0, 0, 0) == 5  #339 (line in Coconut source)
    # a texture moves with what it's on
    ramp = withTexture(linearGradientTexture(RAMP, V2(0, 0), V2(4, 0)), EVERYWHERE)  #341 (line in Coconut source)
    before, after = (  #342 (line in Coconut source)
        renderDrawing(10, 1, 0, ramp),  #343 (line in Coconut source)
        renderDrawing(10, 1, 0, withTransformation(translate(V2(2, 0)), ramp)))  #344 (line in Coconut source)
    assert [pixelAt(after, x + 2, 0) for x in range(4)] == [  #346 (line in Coconut source)
        pixelAt(before, x, 0) for x in range(4)]  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_moved_textures)  #335 (line in Coconut source)


def test_other_textures() -> None:  #351 (line in Coconut source)
    assert color(shaderTexture(lambda x, y: int(x * 10 + y)), 3, 4, 0) == 39  #352 (line in Coconut source)
    modulated = modulateTexture(  #353 (line in Coconut source)
        uniformTexture(200),  #354 (line in Coconut source)
        linearGradientTexture([(0, 0), (1, 255)], V2(0, 0), V2(10, 0)))  #355 (line in Coconut source)
    assert color(modulated, 4, 0, 0) == pytest.approx(90, abs=1)  #357 (line in Coconut source)
    dots = patternTexture(  #358 (line in Coconut source)
        3, 3, 96, 0, withTexture(uniformTexture(50), fill(rectangle(V2(1, 1), 1, 1))))  #359 (line in Coconut source)
    assert [color(dots, x, 4, 0) for x in range(6)] == [0, 50, 0, 0, 50, 0]  #361 (line in Coconut source)
    assert [color(dots, x, 3, 0) for x in range(6)] == [0,] * 6  #362 (line in Coconut source)


# Drawings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_other_textures)  #351 (line in Coconut source)


def test_drawings_are_a_monad() -> None:  #368 (line in Coconut source)
    @do  #369 (line in Coconut source)
    async def both() -> Drawing[int]:  #370 (line in Coconut source)
        await fill(rectangle(V2(0, 0), 1, 1))  #371 (line in Coconut source)
        await fill(rectangle(V2(2, 0), 1, 1))  #372 (line in Coconut source)
        return Drawing.__pure__(3)  #373 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(both, None, lambda: {"Drawing": lambda: Drawing, "int": lambda: int})  #369 (line in Coconut source)


    drawing = both()  #375 (line in Coconut source)
    assert drawing.result == 3, TYPE_CHECKING or _coconut_assert_msg('drawing.result == 3', 'drawing.result', drawing.result)  #376 (line in Coconut source)
    assert rows(ink(drawing, 4, 1)) == [[255, 0, 255, 0],]  #377 (line in Coconut source)
    joined = fill(rectangle(V2(0, 0), 1, 1)).__mappend__(fill(rectangle(V2(2, 0), 1, 1)))  #378 (line in Coconut source)
    assert ink(joined, 4, 1) == ink(drawing, 4, 1)  #379 (line in Coconut source)
    assert rows(ink(Drawing.__mempty__(), 2, 1)) == [[0, 0],]  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_drawings_are_a_monad)  #368 (line in Coconut source)


def test_clipping() -> None:  #383 (line in Coconut source)
    left = fill(rectangle(V2(0, 0), 2, 9))  #384 (line in Coconut source)
    assert rows(ink(withClipping(left, EVERYWHERE), 4, 1)) == [[255, 255, 0, 0],]  #385 (line in Coconut source)
    both = withClipping(left, withClipping(fill(rectangle(V2(1, 0), 9, 9)), EVERYWHERE))  #386 (line in Coconut source)
    assert rows(ink(both, 4, 1)) == [[0, 255, 0, 0],]  #387 (line in Coconut source)
    # an edge is only as faint as the clip is
    assert (  #389 (line in Coconut source)
        rows(ink(withClipping(fill(rectangle(V2(0, 0), 1.5, 9)), EVERYWHERE), 3, 1))  #390 (line in Coconut source)
        == [[255, 128, 0],])  #391 (line in Coconut source)
    after = withClipping(left, EVERYWHERE).__mappend__(fill(rectangle(V2(3, 0), 1, 1)))  #393 (line in Coconut source)
    assert rows(ink(after, 4, 1)) == [[255, 255, 0, 255],]  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_clipping)  #383 (line in Coconut source)


def test_group_opacity() -> None:  #397 (line in Coconut source)
    # what's under other things in the group can't be seen
    group = withTexture(uniformTexture(RED), EVERYWHERE).__mappend__(  #399 (line in Coconut source)
        withTexture(uniformTexture(PixelRGBA8(0, 0, 255, 255)), EVERYWHERE))  #400 (line in Coconut source)
    assert (  #402 (line in Coconut source)
        pixelAt(renderDrawing(2, 2, WHITE, withGroupOpacity(128, group)), 0, 0)  #403 (line in Coconut source)
        == PixelRGBA8(127, 127, 255, 255))  #404 (line in Coconut source)
    assert (  #406 (line in Coconut source)
        pixelAt(  #407 (line in Coconut source)
            renderDrawing(  #408 (line in Coconut source)
                2,  #409 (line in Coconut source)
                2,  #410 (line in Coconut source)
                0,  #411 (line in Coconut source)
                withGroupOpacity(128, withTexture(uniformTexture(255), EVERYWHERE))),  #412 (line in Coconut source)
            0,  #414 (line in Coconut source)
            0)  #415 (line in Coconut source)
        == 128)  #417 (line in Coconut source)
    empty = withGroupOpacity(128, Drawing.__mempty__())  #419 (line in Coconut source)
    assert renderDrawing(2, 2, WHITE, empty) == renderDrawing(  #420 (line in Coconut source)
        2, 2, WHITE, Drawing.__mempty__())  #421 (line in Coconut source)
    outside = withGroupOpacity(128, fill(rectangle(V2(5, 5), 2, 2)))  #423 (line in Coconut source)
    assert renderDrawing(2, 2, WHITE, outside) == renderDrawing(  #424 (line in Coconut source)
        2, 2, WHITE, Drawing.__mempty__())  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_group_opacity)  #397 (line in Coconut source)


def test_transformations() -> None:  #429 (line in Coconut source)
    square = fill(rectangle(V2(0, 0), 1, 1))  #430 (line in Coconut source)
    assert rows(ink(withTransformation(translate(V2(1, 0)), square), 3, 1)) == [  #431 (line in Coconut source)
        [0, 255, 0],]  #432 (line in Coconut source)
    # what's inside happens first
    inside = withTransformation(  #435 (line in Coconut source)
        scale(2, 1), withTransformation(translate(V2(1, 0)), square))  #436 (line in Coconut source)
    assert rows(ink(inside, 5, 1)) == [[0, 0, 255, 255, 0],]  #438 (line in Coconut source)
    turned = withTransformation(  #439 (line in Coconut source)
        rotateCenter(pi / 2, V2(1, 1)), fill(rectangle(V2(0, 0), 2, 1)))  #440 (line in Coconut source)
    assert rows(ink(turned, 2, 2)) == [[0, 255], [0, 255]]  #442 (line in Coconut source)
    assert inverseTransformation(scale(2, 4)) == Just(scale(0.5, 0.25))  #443 (line in Coconut source)
    assert inverseTransformation(scale(0, 1)) != Just(scale(0, 1))  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_transformations)  #429 (line in Coconut source)


def test_images() -> None:  #447 (line in Coconut source)
    drawn = renderDrawing(4, 3, 7, drawImage(PICTURE, 0, V2(1, 1)))  #448 (line in Coconut source)
    assert rows(drawn) == [[7, 7, 7, 7], [7, 0, 10, 7], [7, 100, 110, 7]]  #449 (line in Coconut source)
    larger = renderDrawing(8, 8, 7, drawImageAtSize(PICTURE, 0, V2(0, 0), 8, 8))  #450 (line in Coconut source)
    assert [pixelAt(larger, *at) for at in ((0, 0), (7, 0), (0, 7), (7, 7))] == [  #451 (line in Coconut source)
        0, 10, 100, 110]  #452 (line in Coconut source)
    bordered = renderDrawing(  #454 (line in Coconut source)
        6, 6, 7, withTexture(uniformTexture(255), drawImage(PICTURE, 2, V2(2, 2))))  #455 (line in Coconut source)
    assert pixelAt(bordered, 0, 0) == 7  #457 (line in Coconut source)
    assert pixelAt(bordered, 1, 3) == pixelAt(bordered, 4, 2) == 131  #458 (line in Coconut source)


# Text:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_images)  #447 (line in Coconut source)


@_coconut_match_params('1 _coconut_match_arg_0')  #464 (line in Coconut source)
def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #464 (line in Coconut source)
    if TYPE_CHECKING:  #464 (line in Coconut source)
        _coconut_match_set_name_font = _coconut_sentinel  #464 (line in Coconut source)
        font = _coconut_sentinel  #464 (line in Coconut source)
    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #464 (line in Coconut source)

    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #464 (line in Coconut source)
    if not (_coconut_match_args_len == 1):  #464 (line in Coconut source)
        raise _coconut_FunctionMatchError('def (Right(font))', _coconut_match_args, _coconut_match_kwargs)  #464 (line in Coconut source)
    _coconut_match_temp_0 = _coconut_match_args[0]  #464 (line in Coconut source)
    if not (_coconut.isinstance(_coconut_match_temp_0, Right)):  #464 (line in Coconut source)
        raise _coconut_FunctionMatchError('def (Right(font))', _coconut_match_args, _coconut_match_kwargs)  #464 (line in Coconut source)
    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #464 (line in Coconut source)
    if _coconut_match_temp_1 is None:  #464 (line in Coconut source)
        raise _coconut_FunctionMatchError('def (Right(font))', _coconut_match_args, _coconut_match_kwargs)  #464 (line in Coconut source)
    _coconut_match_set_name_font = _coconut_match_temp_1[0]  #464 (line in Coconut source)
    if _coconut_match_kwargs:  #464 (line in Coconut source)
        raise _coconut_FunctionMatchError('def (Right(font))', _coconut_match_args, _coconut_match_kwargs)  #464 (line in Coconut source)
    font = _coconut_match_set_name_font  #464 (line in Coconut source)
    return font  #464 (line in Coconut source)

FONT = ((_coconut_lambda_0))(decodeFont(tinyFont()))  #464 (line in Coconut source)


def test_text() -> None:  #467 (line in Coconut source)
    # (a triangle that's 60 wide and 70 tall)
    assert area(printTextAt(FONT, PointSize(75), V2(10, 90), "A")) == pytest.approx(  #469 (line in Coconut source)
        2100, rel=2e-3)  #470 (line in Coconut source)
    at_other = ink(  #472 (line in Coconut source)
        fill([  #473 (line in Coconut source)
                Line(V2(10, 90), V2(40, 20)),  #475 (line in Coconut source)
                Line(V2(40, 20), V2(70, 90)),  #476 (line in Coconut source)
                Line(V2(70, 90), V2(10, 90))]),  #477 (line in Coconut source)
        100,  #480 (line in Coconut source)
        100)  #481 (line in Coconut source)
    assert ink(printTextAt(FONT, PointSize(75), V2(10, 90), "A"), 100, 100) == at_other  #483 (line in Coconut source)
    small = renderDrawingAtDpi(  #484 (line in Coconut source)
        100,  #485 (line in Coconut source)
        100,  #486 (line in Coconut source)
        72,  #487 (line in Coconut source)
        0,  #488 (line in Coconut source)
        withTexture(  #489 (line in Coconut source)
            uniformTexture(255), printTextAt(FONT, PointSize(100), V2(10, 90), "A")))  #490 (line in Coconut source)
    assert small == at_other, TYPE_CHECKING or _coconut_assert_msg('small == at_other', 'small', small, 'at_other', at_other)  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_text)  #467 (line in Coconut source)


def test_texts_with_colors() -> None:  #496 (line in Coconut source)
    texts = printTextRanges(V2(0, 9), [  #497 (line in Coconut source)
        TextRange(FONT, PointSize(7.5), "A", uniformTexture(200)),  #498 (line in Coconut source)
        TextRange(FONT, PointSize(7.5), "A")])  #499 (line in Coconut source)
    img = renderDrawing(12, 10, 0, withTexture(uniformTexture(100), texts))  #501 (line in Coconut source)
    assert (pixelAt(img, 3, 8), pixelAt(img, 9, 8)) == (200, 100)  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_texts_with_colors)  #496 (line in Coconut source)


def test_along_a_path() -> None:  #505 (line in Coconut source)
    down = Path(V2(5, 0), False, [PathLineTo(V2(5, 10)),])  #506 (line in Coconut source)
    drawn = ink(withPathOrientation(down, 0, fill(rectangle(V2(2, 0), 2, 1))), 10, 10)  #507 (line in Coconut source)
    # what's below a path that goes to the right is to the left of one that goes down
    assert [(x, y) for x in range(10) for y in range(10) if pixelAt(drawn, x, y)] == [  #509 (line in Coconut source)
        (4, 2), (4, 3)]  #510 (line in Coconut source)
    assert not any(  #512 (line in Coconut source)
        ink(  #513 (line in Coconut source)
            withPathOrientation(down, 0, fill(rectangle(V2(20, 0), 2, 1))), 10, 10  #514 (line in Coconut source)
        ).imageData)  #515 (line in Coconut source)
    with_text = withPathOrientation(  #517 (line in Coconut source)
        down, 0, printTextAt(FONT, PointSize(3), V2(0, 0), "A O"))  #518 (line in Coconut source)
    assert any(ink(with_text, 10, 10).imageData)  #520 (line in Coconut source)


# Shapes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_along_a_path)  #505 (line in Coconut source)


PATH = Path(V2(0, 0), True, [  #526 (line in Coconut source)
    PathLineTo(V2(4, 0)),  #527 (line in Coconut source)
    PathQuadraticBezierCurveTo(V2(6, 2), V2(4, 4)),  #528 (line in Coconut source)
    PathCubicBezierCurveTo(V2(3, 5), V2(1, 5), V2(0, 4))])  #529 (line in Coconut source)


def test_shapes() -> None:  #533 (line in Coconut source)
    assert polyline([V2(0, 0), V2(1, 0), V2(1, 1)]) == [  #534 (line in Coconut source)
        Line(V2(0, 0), V2(1, 0)), Line(V2(1, 0), V2(1, 1))]  #535 (line in Coconut source)
    assert polygon([V2(0, 0), V2(1, 0)]) == []  #537 (line in Coconut source)
    assert len(polygon([V2(0, 0), V2(1, 0), V2(1, 1)])) == 3  #538 (line in Coconut source)
    assert bezierFromPath([V2(0, 0), V2(1, 1), V2(2, 0), V2(3, 1), V2(4, 0)]) == [  #539 (line in Coconut source)
        Bezier(V2(0, 0), V2(1, 1), V2(2, 0)), Bezier(V2(2, 0), V2(3, 1), V2(4, 0))]  #540 (line in Coconut source)
    assert cubicBezierFromPath([V2(i, i) for i in range(4)]) == [  #542 (line in Coconut source)
        CubicBezier(*(V2(i, i) for i in range(4))),]  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_shapes)  #533 (line in Coconut source)


def test_paths() -> None:  #547 (line in Coconut source)
    assert PATH.__toPrimitives__() == [  #548 (line in Coconut source)
        Line(V2(0, 0), V2(4, 0)),  #549 (line in Coconut source)
        Bezier(V2(4, 0), V2(6, 2), V2(4, 4)),  #550 (line in Coconut source)
        CubicBezier(V2(4, 4), V2(3, 5), V2(1, 5), V2(0, 4)),  #551 (line in Coconut source)
        Line(V2(0, 4), V2(0, 0))]  #552 (line in Coconut source)
    assert len(pointsOf(PATH)) == 7  #554 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_paths)  #547 (line in Coconut source)


def test_points() -> None:  #557 (line in Coconut source)
    moved = transform(_coconut_partial(applyTransformation, translate(V2(1, 2))), PATH)  #558 (line in Coconut source)
    assert pointsOf(moved) == [point + V2(1, 2) for point in pointsOf(PATH)]  #559 (line in Coconut source)
    assert moved.pathCommand[0] == PathLineTo(V2(5, 2))  #560 (line in Coconut source)
    assert transform(lambda p: p * 2, [Line(V2(0, 1), V2(2, 3)),]) == [  #561 (line in Coconut source)
        Line(V2(0, 2), V2(4, 6)),]  #562 (line in Coconut source)
    assert transformM(lambda p: Just(p * 2), PATH) == Just(transform(lambda p: p * 2, PATH))  #564 (line in Coconut source)
    assert transformM(lambda p: Just(p) if p.x < 3 else [], V2(4, 4)) == []  #565 (line in Coconut source)
    assert foldPoints(lambda total, p: total + p.x, 0, line(V2(1, 2), V2(3, 4))) == 4  #566 (line in Coconut source)
    curve = Bezier(V2(0, 0), V2(1, 1), V2(2, 0))  #567 (line in Coconut source)
    assert (firstPointOf(curve), lastPointOf(curve)) == (V2(0, 0), V2(2, 0))  #568 (line in Coconut source)
    assert (firstTangeantOf(curve), lastTangeantOf(curve)) == (V2(1, 1), V2(1, -1))  #569 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_points)  #557 (line in Coconut source)


def test_bounds() -> None:  #572 (line in Coconut source)
    box = planeBounds(PATH)  #573 (line in Coconut source)
    assert (isinstance)(box, PlaneBound)  #574 (line in Coconut source)
    assert (boundLowerLeftCorner(box), boundWidth(box), boundHeight(box)) == (  #575 (line in Coconut source)
        V2(0, 4.75), 5, 4.75)  #576 (line in Coconut source)
    orders = drawOrdersOfDrawing(  #578 (line in Coconut source)
        10, 10, 96, 0, withTransformation(translate(V2(1, 1)), fill(PATH)))  #579 (line in Coconut source)
    assert len(orders) == 1  #581 (line in Coconut source)
    assert boundLowerLeftCorner(planeBounds(orders[0])) == V2(1, 5.75)  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bounds)  #572 (line in Coconut source)


@pytest.mark.parametrize("join, caps", [  #585 (line in Coconut source)
    (JoinRound(), (CapRound(), CapRound())),  #586 (line in Coconut source)
    (JoinMiter(0), BUTT),  #587 (line in Coconut source)
    (JoinMiter(5), (CapStraight(1), CapStraight(1)))])  #588 (line in Coconut source)
def test_strokize(join: Join, caps: (_coconut.typing.Tuple[Cap, Cap])) -> None:  #590 (line in Coconut source)
    shape = polyline([V2(20, 20), V2(80, 20), V2(50, 70)])  #591 (line in Coconut source)
    assert area(fill(strokize(10, join, caps, shape))) == pytest.approx(  #592 (line in Coconut source)
        area(stroke(10, join, caps, shape)), rel=1e-3)  #593 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_strokize)  #585 (line in Coconut source)


def test_dashed_strokize() -> None:  #597 (line in Coconut source)
    dashes = dashedStrokize(  #598 (line in Coconut source)
        0, [10, 5], 4, JoinRound(), BUTT, line(V2(0, 50), V2(30, 50)))  #599 (line in Coconut source)
    assert len(dashes) == 2  #601 (line in Coconut source)
    assert area(fill(dashes)) == pytest.approx(80, rel=1e-3)  #602 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dashed_strokize)  #597 (line in Coconut source)


def test_lengths() -> None:  #605 (line in Coconut source)
    assert (  #606 (line in Coconut source)
        approximatePathLength(Path(V2(0, 0), False, [PathLineTo(V2(3, 4)),]))  #607 (line in Coconut source)
        == pytest.approx(5))  #608 (line in Coconut source)
    arc = Path(V2(10, 0), False, arcInDirection(V2(0, 0), 10, Forward(), 0.001, 0, pi))  #610 (line in Coconut source)
    assert approximatePathLength(arc) == pytest.approx(10 * pi, rel=2e-3)  #611 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lengths)  #605 (line in Coconut source)


def test_arcs() -> None:  #614 (line in Coconut source)
    commands = arcInDirection(V2(1, 1), 2, Forward(), 0.01, 0, pi)  #615 (line in Coconut source)
    end, = commands[-1:]  #616 (line in Coconut source)
    assert (isinstance)(end, PathCubicBezierCurveTo)  #617 (line in Coconut source)
    assert tuple(end.to) == pytest.approx((-1, 1))  #618 (line in Coconut source)
    back = arcInDirection(V2(1, 1), 2, Backward(), 0.01, 0, pi)  #619 (line in Coconut source)
    last, = back[-1:]  #620 (line in Coconut source)
    assert (isinstance)(last, PathCubicBezierCurveTo)  #621 (line in Coconut source)
    assert tuple(last.to) == pytest.approx((3, 1))  #622 (line in Coconut source)
    precise = arcInDirection(V2(0, 0), 100, Forward(), 1e-6, 0, pi)  #623 (line in Coconut source)
    assert len(precise) > len(commands)  #624 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_arcs)  #614 (line in Coconut source)
