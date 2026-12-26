#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xffe19e98

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Graphics/Rasterific/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Rasterific (the Rasterific package): vector graphics, drawn as pixels.

    @do
    async def logo() -> Drawing[Unit]:
        await fill(circle(V2(0, 0), 30))
        await stroke(4, JoinRound(), (CapRound(), CapRound()), circle(V2(400, 200), 40))
        return withTexture(uniformTexture(PixelRGBA8(255, 83, 115, 255)), fill(rectangle(V2(100, 100), 200, 100)))

    picture = renderDrawing(400, 200, PixelRGBA8(255, 255, 255, 255), withTexture(uniformTexture(PixelRGBA8(0, 134, 193, 255)), logo()))
    writePng("logo.png", picture)

Points are V2s (from prelude.Linear.V2) in pixels, and y goes down. A drawing is
of whatever type of pixel its background is: PixelRGBA8, PixelRGB8, PixelYA8, or
Pixel8. Everything's anti-aliased.

Colors are in prelude.Graphics.Rasterific.Texture, and transformations in
prelude.Graphics.Rasterific.Transformations.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #21 (line in Coconut source)
    import typing as T  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    try:  #21 (line in Coconut source)
        T = _coconut.typing  #21 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #21 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #21 (line in Coconut source)

# (this has to be first: a module that's imported later would hide the type Texture)
import prelude.Graphics.Rasterific.Texture as _texture  # NOQA (imported for its effect)  #24 (line in Coconut source)
from prelude.base.types import Unit  #25 (line in Coconut source)
from prelude.Codec.Picture.Types import Image  #26 (line in Coconut source)
from prelude.Graphics.Rasterific.Arc import arcInDirection  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.Graphics.Rasterific.Arc import Backward  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.Graphics.Rasterific.Arc import Direction  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.Graphics.Rasterific.Arc import Forward  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import DashedStroke  #33 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import drawCommand  #33 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import Drawing  #33 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import Fill  #33 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import SampledTexture  #33 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import SetTexture  #33 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import Stroke  #33 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import TextFill  #33 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import TextRange  #33 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import Texture  #33 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import WithClipping  #33 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import WithGlobalOpacity  #33 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import WithPathOrientation  #33 (line in Coconut source)
from prelude.Graphics.Rasterific.Command import WithTransform  #33 (line in Coconut source)
from prelude.Graphics.Rasterific.Immediate import drawOrdersOfDrawing  #49 (line in Coconut source)
from prelude.Graphics.Rasterific.Immediate import renderDrawingAtDpi  #49 (line in Coconut source)
from prelude.Graphics.Rasterific.Immediate import renderOrders  #49 (line in Coconut source)
from prelude.Graphics.Rasterific.Transformations import scale  #54 (line in Coconut source)
from prelude.Graphics.Rasterific.Transformations import Transformation  #54 (line in Coconut source)
from prelude.Graphics.Rasterific.Transformations import translate  #54 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import Bezier  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import bezierFromPath  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import boundHeight  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import boundLowerLeftCorner  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import boundWidth  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import Cap  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import CapRound  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import CapStraight  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import CubicBezier  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import cubicBezierFromPath  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import DashPattern  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import FillEvenOdd  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import FillMethod  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import FillWinding  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import firstPointOf  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import firstTangeantOf  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import foldPoints  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import Join  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import JoinMiter  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import JoinRound  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import lastPointOf  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import lastTangeantOf  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import Line  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import lineFromPath  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import listToPrims  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import Path  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import PathCommand  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import PathCubicBezierCurveTo  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import PathLineTo  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import PathQuadraticBezierCurveTo  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import pathToPrimitives  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import PlaneBound  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import planeBounds  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import Point  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import pointsOf  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import Primitive  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import Sampler  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import SamplerPad  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import SamplerReflect  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import SamplerRepeat  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import Shape  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import toPrim  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import toPrimitives  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import transform  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import transformM  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import Vector  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Graphics.Text.TrueType import Dpi  #103 (line in Coconut source)
from prelude.Graphics.Text.TrueType import Font  #103 (line in Coconut source)
from prelude.Graphics.Text.TrueType import PointSize  #103 (line in Coconut source)
from prelude.Linear.V2 import V2  #104 (line in Coconut source)

# Drawing:


@_coconut_tco  #109 (line in Coconut source)
def fill(shape: Shape) -> Drawing[Unit]:  #109 (line in Coconut source)
    """
    fill :: Geometry geom => geom -> Drawing px ()
    -- everything that a shape goes around. (Haskell's has to be closed)
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(drawCommand)(Fill(FillWinding(), toPrimitives(shape)))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fill)  #109 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def fillWithMethod(method: FillMethod, shape: Shape) -> Drawing[Unit]:  #117 (line in Coconut source)
    """
    fillWithMethod :: Geometry geom => FillMethod -> geom -> Drawing px ()
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(drawCommand)(Fill(method, toPrimitives(shape)))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillWithMethod)  #117 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def stroke(width: float, join: Join, caps: (_coconut.typing.Tuple[Cap, Cap]), shape: Shape) -> Drawing[Unit]:  #124 (line in Coconut source)
    """
    stroke :: Geometry geom => Float -> Join -> (Cap, Cap) -> geom -> Drawing px ()
    -- a line along a shape, with these corners, and these at its start and end
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(drawCommand)(Stroke(width, join, caps, toPrimitives(shape)))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stroke)  #124 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def dashedStroke(  #132 (line in Coconut source)
    pattern: DashPattern,  #133 (line in Coconut source)
    width: float,  #134 (line in Coconut source)
    join: Join,  #135 (line in Coconut source)
    caps: (_coconut.typing.Tuple[Cap, Cap]),  #136 (line in Coconut source)
    shape: Shape  #137 (line in Coconut source)
    ) -> Drawing[Unit]:  #138 (line in Coconut source)
    """
    dashedStroke :: Geometry geom => DashPattern -> Float -> Join -> (Cap, Cap) -> geom -> Drawing px ()
    -- with dashes and gaps of some lengths. The caps are on each dash
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(dashedStrokeWithOffset)(0.0, pattern, width, join, caps, shape)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dashedStroke)  #132 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def dashedStrokeWithOffset(  #146 (line in Coconut source)
    offset: float,  #147 (line in Coconut source)
    pattern: DashPattern,  #148 (line in Coconut source)
    width: float,  #149 (line in Coconut source)
    join: Join,  #150 (line in Coconut source)
    caps: (_coconut.typing.Tuple[Cap, Cap]),  #151 (line in Coconut source)
    shape: Shape  #152 (line in Coconut source)
    ) -> Drawing[Unit]:  #153 (line in Coconut source)
    """
    dashedStrokeWithOffset
        :: Geometry geom => Float -> DashPattern -> Float -> Join -> (Cap, Cap) -> geom -> Drawing px ()
    -- which starts somewhere in the pattern
    """  #158 (line in Coconut source)
    if pattern:  #163 (line in Coconut source)
        return _coconut_tail_call_of(drawCommand)(  #160 (line in Coconut source)
                DashedStroke(offset, pattern, width, join, caps, toPrimitives(shape)))  #161 (line in Coconut source)
    return _coconut_tail_call_of(stroke)(width, join, caps, shape)  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dashedStrokeWithOffset)  #146 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def printTextAt(font: Font, size: PointSize, point: Point, text: str) -> Drawing[Unit]:  #168 (line in Coconut source)
    """
    printTextAt :: Font -> PointSize -> Point -> String -> Drawing px ()
    -- text whose baseline starts at a point
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of(printTextRanges)(point, [TextRange(font, size, text),])  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printTextAt)  #168 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def printTextRanges(point: Point, texts: _coconut.typing.Sequence[TextRange]) -> Drawing[Unit]:  #176 (line in Coconut source)
    """
    printTextRanges :: Point -> [TextRange px] -> Drawing px ()
    -- texts in several fonts, one after another
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(drawCommand)(TextFill(point, texts))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printTextRanges)  #176 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def withTexture(texture: Texture[T.Any], drawing: Drawing[T.Any]) -> Drawing[Unit]:  #184 (line in Coconut source)
    """
    withTexture :: Texture px -> Drawing px () -> Drawing px ()
    -- draws with a color or another texture. It's black otherwise
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(drawCommand)(SetTexture(texture, drawing))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTexture)  #184 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def withClipping(path: Drawing[T.Any], drawing: Drawing[T.Any]) -> Drawing[Unit]:  #192 (line in Coconut source)
    """
    withClipping :: (forall innerPixel. Drawing innerPixel ()) -> Drawing px () -> Drawing px ()
    -- only the part of a drawing that's where another one is
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(drawCommand)(WithClipping(path, drawing))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withClipping)  #192 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def withGroupOpacity(opacity: int, drawing: Drawing[T.Any]) -> Drawing[Unit]:  #200 (line in Coconut source)
    """
    withGroupOpacity :: PixelBaseComponent px -> Drawing px () -> Drawing px ()
    -- a drawing that can be seen through, as one thing. An opacity of 255 is
    --  opaque
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(drawCommand)(WithGlobalOpacity(opacity, drawing))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withGroupOpacity)  #200 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def withTransformation(  #209 (line in Coconut source)
    transformation: Transformation,  #210 (line in Coconut source)
    drawing: Drawing[T.Any]  #211 (line in Coconut source)
    ) -> Drawing[Unit]:  #212 (line in Coconut source)
    """
    withTransformation :: Transformation -> Drawing px () -> Drawing px ()
    -- moves, turns, or scales a drawing, with its textures
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(drawCommand)(WithTransform(transformation, drawing))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTransformation)  #209 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def withPathOrientation(  #220 (line in Coconut source)
    path: Path,  #221 (line in Coconut source)
    baseline: float,  #222 (line in Coconut source)
    drawing: Drawing[T.Any]  #223 (line in Coconut source)
    ) -> Drawing[Unit]:  #224 (line in Coconut source)
    """
    withPathOrientation :: Path -> Float -> Drawing px () -> Drawing px ()
    -- puts each shape, or letter, of a drawing along a path: as far along it
    --  as it was to the right, and with this y on it
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of(drawCommand)(WithPathOrientation(path, baseline, drawing))  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withPathOrientation)  #220 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def drawImage(img: Image[T.Any], border: float, corner: Point) -> Drawing[Unit]:  #233 (line in Coconut source)
    """
    drawImage :: Image px -> StrokeWidth -> Point -> Drawing px ()
    -- an image, with its upper left corner at a point, and a border of some
    --  width
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(drawImageAtSize)(img, border, corner, img.imageWidth, img.imageHeight)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawImage)  #233 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def drawImageAtSize(  #242 (line in Coconut source)
    img: Image[T.Any],  #243 (line in Coconut source)
    border: float,  #244 (line in Coconut source)
    corner: Point,  #245 (line in Coconut source)
    width: float,  #246 (line in Coconut source)
    height: float  #247 (line in Coconut source)
    ) -> Drawing[Unit]:  #248 (line in Coconut source)
    """
    drawImageAtSize :: Image px -> StrokeWidth -> Point -> Float -> Float -> Drawing px ()
    """  #251 (line in Coconut source)
    wide, tall = img.imageWidth, img.imageHeight  #252 (line in Coconut source)
    # (a size of 0 is the image's own)
    larger = scale(width / wide if width else 1, height / tall if height else 1)  #254 (line in Coconut source)
    drawn = withTransformation(  #255 (line in Coconut source)
        translate(corner).__mappend__(larger),  #256 (line in Coconut source)
        withTexture(SampledTexture(img), fill(rectangle(V2(0, 0), wide, tall))))  #257 (line in Coconut source)
    if border <= 0:  #259 (line in Coconut source)
        return drawn  #260 (line in Coconut source)
    edge = stroke(  #261 (line in Coconut source)
        border / 2,  #262 (line in Coconut source)
        JoinMiter(0),  #263 (line in Coconut source)
        (CapStraight(0), CapStraight(0)),  #264 (line in Coconut source)
        rectangle(corner, width or wide, height or tall))  #265 (line in Coconut source)
    return _coconut_tail_call_of(drawn.__mappend__)(edge)  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawImageAtSize)  #242 (line in Coconut source)


def cacheDrawing(  #270 (line in Coconut source)
    width: int,  #271 (line in Coconut source)
    height: int,  #272 (line in Coconut source)
    dpi: Dpi,  #273 (line in Coconut source)
    drawing: Drawing[T.Any]  #274 (line in Coconut source)
    ) -> Drawing[Unit]:  #275 (line in Coconut source)
    """
    cacheDrawing :: RenderablePixel px => Int -> Int -> Dpi -> Drawing px () -> Drawing px ()
    -- the same drawing: Haskell's draws it once, on an image that's then used
    --  each time, which here would hardly be faster, and not as sharp
    """  #280 (line in Coconut source)
    return drawing  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cacheDrawing)  #270 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def renderDrawing(  #284 (line in Coconut source)
    width: int,  #285 (line in Coconut source)
    height: int,  #286 (line in Coconut source)
    background: T.Any,  #287 (line in Coconut source)
    drawing: Drawing[T.Any]  #288 (line in Coconut source)
    ) -> Image[T.Any]:  #289 (line in Coconut source)
    """
    renderDrawing :: RenderablePixel px => Int -> Int -> px -> Drawing px () -> Image px
    -- what a drawing looks like, on a background with some color
    """  #293 (line in Coconut source)
    return _coconut_tail_call_of(renderDrawingAtDpi)(width, height, 96, background, drawing)  #294 (line in Coconut source)


# Shapes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderDrawing)  #284 (line in Coconut source)


def line(start: Point, end: Point) -> T.List[Primitive]:  #300 (line in Coconut source)
    """
    line :: Point -> Point -> [Primitive]
    """  #303 (line in Coconut source)
    return [Line(start, end),]  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(line)  #300 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def polyline(points: _coconut.typing.Sequence[Point]) -> T.List[Primitive]:  #307 (line in Coconut source)
    """
    polyline :: [Point] -> [Primitive]
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(lineFromPath)(points)  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(polyline)  #307 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def polygon(points: _coconut.typing.Sequence[Point]) -> T.List[Primitive]:  #314 (line in Coconut source)
    """
    polygon :: [Point] -> [Primitive]
    -- nothing if there are fewer than three points
    """  #318 (line in Coconut source)
    if len(points) > 2:  #319 (line in Coconut source)
        return _coconut_tail_call_of(lineFromPath)([*points, points[0]])  #319 (line in Coconut source)
    return []  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(polygon)  #314 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def rectangle(corner: Point, width: float, height: float) -> T.List[Primitive]:  #322 (line in Coconut source)
    """
    rectangle :: Point -> Float -> Float -> [Primitive]
    -- from its upper left corner
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(polygon)([  #327 (line in Coconut source)
            corner,  #329 (line in Coconut source)
            corner + V2(width, 0),  #330 (line in Coconut source)
            corner + V2(width, height),  #331 (line in Coconut source)
            corner + V2(0, height)])  #332 (line in Coconut source)


# (how far from the ends of a quarter of a circle its curve bends towards)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(rectangle)  #322 (line in Coconut source)


_BEND = 0.551915024494  #338 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def _quarter(center: Point, start: Vector, end: Vector) -> Primitive:  #341 (line in Coconut source)
    """A quarter of an ellipse, between the ends of two of its radii."""  #342 (line in Coconut source)
    return _coconut_tail_call_of(CubicBezier)(  #343 (line in Coconut source)
        center + start,  #344 (line in Coconut source)
        center + start + end * _BEND,  #345 (line in Coconut source)
        center + end + start * _BEND,  #346 (line in Coconut source)
        center + end)  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quarter)  #341 (line in Coconut source)


@_coconut_tco  #351 (line in Coconut source)
def circle(center: Point, radius: float) -> T.List[Primitive]:  #351 (line in Coconut source)
    """
    circle :: Point -> Float -> [Primitive]
    """  #354 (line in Coconut source)
    return _coconut_tail_call_of(ellipse)(center, radius, radius)  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(circle)  #351 (line in Coconut source)


def ellipse(center: Point, x_radius: float, y_radius: float) -> T.List[Primitive]:  #358 (line in Coconut source)
    """
    ellipse :: Point -> Float -> Float -> [Primitive]
    """  #361 (line in Coconut source)
    ends = [V2(0, y_radius), V2(x_radius, 0), V2(0, -y_radius), V2(-x_radius, 0)]  #362 (line in Coconut source)
    return [  #363 (line in Coconut source)
        _quarter(center, start, end) for start, end in zip(ends, [*ends[1:], ends[0]])]  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ellipse)  #358 (line in Coconut source)


def roundedRectangle(  #368 (line in Coconut source)
    corner: Point,  #369 (line in Coconut source)
    width: float,  #370 (line in Coconut source)
    height: float,  #371 (line in Coconut source)
    x_radius: float,  #372 (line in Coconut source)
    y_radius: float  #373 (line in Coconut source)
    ) -> T.List[Primitive]:  #374 (line in Coconut source)
    """
    roundedRectangle :: Point -> Float -> Float -> Float -> Float -> [Primitive]
    -- with corners that are quarters of ellipses
    """  #378 (line in Coconut source)
    left, right = corner.x + x_radius, corner.x + width - x_radius  #379 (line in Coconut source)
    top, bottom = corner.y + y_radius, corner.y + height - y_radius  #380 (line in Coconut source)
    up, across = V2(0, -y_radius), V2(x_radius, 0)  #381 (line in Coconut source)
    return [  #382 (line in Coconut source)
        _quarter(V2(right, top), across, up),  #383 (line in Coconut source)
        Line(V2(right, corner.y), V2(left, corner.y)),  #384 (line in Coconut source)
        _quarter(V2(left, top), up, -across),  #385 (line in Coconut source)
        Line(V2(corner.x, top), V2(corner.x, bottom)),  #386 (line in Coconut source)
        _quarter(V2(left, bottom), -across, -up),  #387 (line in Coconut source)
        Line(V2(left, corner.y + height), V2(right, corner.y + height)),  #388 (line in Coconut source)
        _quarter(V2(right, bottom), -up, across),  #389 (line in Coconut source)
        Line(V2(corner.x + width, bottom), V2(corner.x + width, top))]  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(roundedRectangle)  #368 (line in Coconut source)


__all__ = [  #394 (line in Coconut source)
    "arcInDirection",  #395 (line in Coconut source)
    "Backward",  #396 (line in Coconut source)
    "Direction",  #397 (line in Coconut source)
    "Forward",  #398 (line in Coconut source)
    "TextRange",  #399 (line in Coconut source)
    "Texture",  #400 (line in Coconut source)
    "Drawing",  #401 (line in Coconut source)
    "Dpi",  #402 (line in Coconut source)
    "Font",  #403 (line in Coconut source)
    "PointSize",  #404 (line in Coconut source)
    "V2",  #405 (line in Coconut source)
    "Image",  #406 (line in Coconut source)
    "Transformation",  #407 (line in Coconut source)
    "renderDrawingAtDpi",  #408 (line in Coconut source)
    "drawOrdersOfDrawing",  #409 (line in Coconut source)
    "renderOrders",  #410 (line in Coconut source)
    "Bezier",  #411 (line in Coconut source)
    "bezierFromPath",  #412 (line in Coconut source)
    "boundHeight",  #413 (line in Coconut source)
    "boundLowerLeftCorner",  #414 (line in Coconut source)
    "boundWidth",  #415 (line in Coconut source)
    "Cap",  #416 (line in Coconut source)
    "CapRound",  #417 (line in Coconut source)
    "CapStraight",  #418 (line in Coconut source)
    "CubicBezier",  #419 (line in Coconut source)
    "cubicBezierFromPath",  #420 (line in Coconut source)
    "DashPattern",  #421 (line in Coconut source)
    "FillEvenOdd",  #422 (line in Coconut source)
    "FillMethod",  #423 (line in Coconut source)
    "FillWinding",  #424 (line in Coconut source)
    "firstPointOf",  #425 (line in Coconut source)
    "firstTangeantOf",  #426 (line in Coconut source)
    "foldPoints",  #427 (line in Coconut source)
    "Join",  #428 (line in Coconut source)
    "JoinMiter",  #429 (line in Coconut source)
    "JoinRound",  #430 (line in Coconut source)
    "lastPointOf",  #431 (line in Coconut source)
    "lastTangeantOf",  #432 (line in Coconut source)
    "Line",  #433 (line in Coconut source)
    "lineFromPath",  #434 (line in Coconut source)
    "listToPrims",  #435 (line in Coconut source)
    "Path",  #436 (line in Coconut source)
    "PathCommand",  #437 (line in Coconut source)
    "PathCubicBezierCurveTo",  #438 (line in Coconut source)
    "PathLineTo",  #439 (line in Coconut source)
    "PathQuadraticBezierCurveTo",  #440 (line in Coconut source)
    "pathToPrimitives",  #441 (line in Coconut source)
    "PlaneBound",  #442 (line in Coconut source)
    "planeBounds",  #443 (line in Coconut source)
    "Point",  #444 (line in Coconut source)
    "pointsOf",  #445 (line in Coconut source)
    "Primitive",  #446 (line in Coconut source)
    "Sampler",  #447 (line in Coconut source)
    "SamplerPad",  #448 (line in Coconut source)
    "SamplerReflect",  #449 (line in Coconut source)
    "SamplerRepeat",  #450 (line in Coconut source)
    "Shape",  #451 (line in Coconut source)
    "toPrim",  #452 (line in Coconut source)
    "toPrimitives",  #453 (line in Coconut source)
    "transform",  #454 (line in Coconut source)
    "transformM",  #455 (line in Coconut source)
    "Vector",  #456 (line in Coconut source)
    "fill",  #457 (line in Coconut source)
    "fillWithMethod",  #458 (line in Coconut source)
    "stroke",  #459 (line in Coconut source)
    "dashedStroke",  #460 (line in Coconut source)
    "dashedStrokeWithOffset",  #461 (line in Coconut source)
    "printTextAt",  #462 (line in Coconut source)
    "printTextRanges",  #463 (line in Coconut source)
    "withTexture",  #464 (line in Coconut source)
    "withClipping",  #465 (line in Coconut source)
    "withGroupOpacity",  #466 (line in Coconut source)
    "withTransformation",  #467 (line in Coconut source)
    "withPathOrientation",  #468 (line in Coconut source)
    "drawImage",  #469 (line in Coconut source)
    "drawImageAtSize",  #470 (line in Coconut source)
    "cacheDrawing",  #471 (line in Coconut source)
    "renderDrawing",  #472 (line in Coconut source)
    "line",  #473 (line in Coconut source)
    "polyline",  #474 (line in Coconut source)
    "polygon",  #475 (line in Coconut source)
    "rectangle",  #476 (line in Coconut source)
    "circle",  #477 (line in Coconut source)
    "ellipse",  #478 (line in Coconut source)
    "roundedRectangle"]  #479 (line in Coconut source)
