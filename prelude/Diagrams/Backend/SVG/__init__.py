#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xda5c7d2e

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../../prelude-source/Diagrams/Backend/SVG/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.Backend.SVG (the diagrams-svg package): drawing diagrams as SVG.

    unsafePerformIO(renderSVG("circle.svg", mkWidth(400), circle(1) |> fc$(blue)))
    str(renderDia(SVG(), SVGOptions(mkWidth(400)), circle(1)))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



import base64 as _base64  #8 (line in Coconut source)
if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #9 (line in Coconut source)

from prelude.base.classes import mempty  #11 (line in Coconut source)
from prelude.base.classes import noInstance  #11 (line in Coconut source)
from prelude.base.foldable import mapAccumL  #12 (line in Coconut source)
from prelude.base.instances import defines  #13 (line in Coconut source)
from prelude.base.instances import instance  #13 (line in Coconut source)
from prelude.base.instances import method  #13 (line in Coconut source)
from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #15 (line in Coconut source)
from prelude.base.types import Either  #16 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Left  #16 (line in Coconut source)
from prelude.base.types import Right  #16 (line in Coconut source)
from prelude.base.types import Unit  #16 (line in Coconut source)
from prelude.base.io import ioError  #17 (line in Coconut source)
from prelude.base.io import userError  #17 (line in Coconut source)
from prelude.Control.Lens.Getter import view  #18 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #19 (line in Coconut source)
from prelude.Data.ByteString import writeFile  #20 (line in Coconut source)
from prelude.Diagrams.Attributes import Dashing  #21 (line in Coconut source)
from prelude.Diagrams.Attributes import FillOpacity  #21 (line in Coconut source)
from prelude.Diagrams.Attributes import LineCap  #21 (line in Coconut source)
from prelude.Diagrams.Attributes import LineCapButt  #21 (line in Coconut source)
from prelude.Diagrams.Attributes import LineCapRound  #21 (line in Coconut source)
from prelude.Diagrams.Attributes import LineCapSquare  #21 (line in Coconut source)
from prelude.Diagrams.Attributes import LineJoin  #21 (line in Coconut source)
from prelude.Diagrams.Attributes import LineJoinBevel  #21 (line in Coconut source)
from prelude.Diagrams.Attributes import LineJoinMiter  #21 (line in Coconut source)
from prelude.Diagrams.Attributes import LineJoinRound  #21 (line in Coconut source)
from prelude.Diagrams.Attributes import LineMiterLimit  #21 (line in Coconut source)
from prelude.Diagrams.Attributes import LineWidth  #21 (line in Coconut source)
from prelude.Diagrams.Attributes import Opacity  #21 (line in Coconut source)
from prelude.Diagrams.Attributes import StrokeOpacity  #21 (line in Coconut source)
from prelude.Diagrams.Attributes import _lineCap  #21 (line in Coconut source)
from prelude.Diagrams.Attributes import _lineJoin  #21 (line in Coconut source)
from prelude.Diagrams.Attributes import colorToSRGBA  #21 (line in Coconut source)
from prelude.Diagrams.Core.Compile import renderDia  #40 (line in Coconut source)
from prelude.Diagrams.Core.Envelope import emptyEnvelope  #41 (line in Coconut source)
from prelude.Diagrams.Core.Style import Style  #42 (line in Coconut source)
from prelude.Diagrams.Core.Style import getAttr  #42 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Transformation  #43 (line in Coconut source)
from prelude.Diagrams.Core.Transform import inv  #43 (line in Coconut source)
from prelude.Diagrams.Core.Types import Backend  #44 (line in Coconut source)
from prelude.Diagrams.Core.Types import Href  #44 (line in Coconut source)
from prelude.Diagrams.Core.Types import KeyVal  #44 (line in Coconut source)
from prelude.Diagrams.Core.Types import OpacityGroup  #44 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #44 (line in Coconut source)
from prelude.Diagrams.Core.Types import RAnnot  #44 (line in Coconut source)
from prelude.Diagrams.Core.Types import RPrim  #44 (line in Coconut source)
from prelude.Diagrams.Core.Types import RStyle  #44 (line in Coconut source)
from prelude.Diagrams.Core.Types import RTree  #44 (line in Coconut source)
from prelude.Diagrams.Core.Types import keyVal  #44 (line in Coconut source)
from prelude.Diagrams.Core.Types import mkQD  #44 (line in Coconut source)
from prelude.Diagrams.Located import Located  #57 (line in Coconut source)
from prelude.Diagrams.Path import Path  #58 (line in Coconut source)
from prelude.Diagrams.Segment import Cubic  #59 (line in Coconut source)
from prelude.Diagrams.Segment import Linear  #59 (line in Coconut source)
from prelude.Diagrams.Segment import OpenLinear  #59 (line in Coconut source)
from prelude.Diagrams.Segment import Segment  #59 (line in Coconut source)
from prelude.Diagrams.Size import SizeSpec  #60 (line in Coconut source)
from prelude.Diagrams.Size import absolute  #60 (line in Coconut source)
from prelude.Diagrams.Size import specToSize  #60 (line in Coconut source)
from prelude.Diagrams.Trail import Line  #61 (line in Coconut source)
from prelude.Diagrams.Trail import Loop  #61 (line in Coconut source)
from prelude.Diagrams.Trail import Trail  #61 (line in Coconut source)
from prelude.Diagrams.Trail import cutTrail  #61 (line in Coconut source)
from prelude.Diagrams.Trail import isLoop  #61 (line in Coconut source)
from prelude.Diagrams.TwoD.Adjust import adjustDia2D  #62 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import LG  #63 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import RG  #63 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import SC  #63 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import AnyColour  #63 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import FillTexture  #63 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import GradientStop  #63 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import GradPad  #63 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import GradReflect  #63 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import GradRepeat  #63 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import LGradient  #63 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import LineTexture  #63 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import RGradient  #63 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import SpreadMethod  #63 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import Texture  #63 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import getFillTexture  #63 (line in Coconut source)
from prelude.Diagrams.TwoD.Image import DImage  #80 (line in Coconut source)
from prelude.Diagrams.TwoD.Image import ImageData  #80 (line in Coconut source)
from prelude.Diagrams.TwoD.Image import ImageNative  #80 (line in Coconut source)
from prelude.Diagrams.TwoD.Image import ImageRaster  #80 (line in Coconut source)
from prelude.Diagrams.TwoD.Image import ImageRef  #80 (line in Coconut source)
from prelude.Diagrams.TwoD.Image import image  #80 (line in Coconut source)
from prelude.Diagrams.TwoD.Image import loadImageEmb  #80 (line in Coconut source)
from prelude.Diagrams.TwoD.Path import Clip  #81 (line in Coconut source)
from prelude.Diagrams.TwoD.Path import EvenOdd  #81 (line in Coconut source)
from prelude.Diagrams.TwoD.Path import _fillRule  #81 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import BaselineText  #82 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import BoxAlignedText  #82 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import Font  #82 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontSize  #82 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontSlantItalic  #82 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontSlantOblique  #82 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontWeight  #82 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontWeightBold  #82 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontWeightBolder  #82 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontWeightHeavy  #82 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontWeightLight  #82 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontWeightLighter  #82 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontWeightMedium  #82 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontWeightNormal  #82 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontWeightSemiBold  #82 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontWeightThin  #82 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontWeightUltraBold  #82 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontWeightUltraLight  #82 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import Text  #82 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import _fontSlant  #82 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import _fontWeight  #82 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import getFontSize  #82 (line in Coconut source)
from prelude.Diagrams.TwoD.Transform import reflectionY  #106 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import AttrTag  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Clip_path_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Cx_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Cy_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import D_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Dominant_baseline_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Fill_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Fill_opacity_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Fill_rule_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Font_family_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Font_size_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Font_style_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Font_weight_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Fx_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Fy_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import GradientTransform_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import GradientUnits_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Height_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Id_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Offset_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Opacity_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import R_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import SpreadMethod_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Stop_color_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Stop_opacity_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Stroke_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Stroke_dasharray_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Stroke_dashoffset_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Stroke_linecap_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Stroke_linejoin_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Stroke_miterlimit_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Stroke_opacity_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Stroke_width_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Text_anchor_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Transform_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import ViewBox_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Width_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import X1_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import X2_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import XlinkHref_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Y1_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Y2_  #107 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import _coconut_op_U3c_U3c_U2d  #151 (line in Coconut source)
from prelude.Graphics.Svg import prettyText  #152 (line in Coconut source)
from prelude.Graphics.Svg.Core import Attribute  #153 (line in Coconut source)
from prelude.Graphics.Svg.Core import Element  #153 (line in Coconut source)
from prelude.Graphics.Svg.Core import makeAttribute  #153 (line in Coconut source)
from prelude.Graphics.Svg.Core import renderBS  #153 (line in Coconut source)
from prelude.Graphics.Svg.Core import toElement  #153 (line in Coconut source)
from prelude.Graphics.Svg.Core import with_  #153 (line in Coconut source)
from prelude.Graphics.Svg.Elements import a_  #154 (line in Coconut source)
from prelude.Graphics.Svg.Elements import clipPath_  #154 (line in Coconut source)
from prelude.Graphics.Svg.Elements import defs_  #154 (line in Coconut source)
from prelude.Graphics.Svg.Elements import doctype  #154 (line in Coconut source)
from prelude.Graphics.Svg.Elements import g_  #154 (line in Coconut source)
from prelude.Graphics.Svg.Elements import image_  #154 (line in Coconut source)
from prelude.Graphics.Svg.Elements import linearGradient_  #154 (line in Coconut source)
from prelude.Graphics.Svg.Elements import path_  #154 (line in Coconut source)
from prelude.Graphics.Svg.Elements import radialGradient_  #154 (line in Coconut source)
from prelude.Graphics.Svg.Elements import stop_  #154 (line in Coconut source)
from prelude.Graphics.Svg.Elements import svg11_  #154 (line in Coconut source)
from prelude.Graphics.Svg.Elements import text_  #154 (line in Coconut source)
from prelude.Graphics.Svg.Elements import title_  #154 (line in Coconut source)
from prelude.Linear.Affine import P  #169 (line in Coconut source)
from prelude.Linear.V2 import V2  #170 (line in Coconut source)
from prelude.System.FilePath import takeBaseName  #171 (line in Coconut source)


class SVGOptions(_coconut.typing.NamedTuple("SVGOptions", [("size", 'SizeSpec'), ("definitions", '_coconut.typing.Union[Element, None]'), ("idPrefix", 'str'), ("attributes", '_coconut.typing.Sequence[Attribute]'), ("doctype", 'bool')])):  #174 (line in Coconut source)
    """
    data Options SVG V2 n = SVGOptions
        { _size            :: SizeSpec V2 n
        , _svgDefinitions  :: Maybe Element
        , _idPrefix        :: Text
        , _svgAttributes   :: [Attribute]
        , _generateDoctype :: Bool
        }
    -- how large the picture is, elements to put in its defs, what the ids in
    --  it start with (which matters if there are more pictures on a page),
    --  attributes for the svg element, and if there's a doctype before it
    """  #192 (line in Coconut source)


    __slots__ = ()  #174 (line in Coconut source)
    _coconut_is_data = True  #174 (line in Coconut source)
    __match_args__ = ('size', 'definitions', 'idPrefix', 'attributes', 'doctype')  #174 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #174 (line in Coconut source)
    def __eq__(self, other):  #174 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #174 (line in Coconut source)
    def __hash__(self):  #174 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #174 (line in Coconut source)
    if not TYPE_CHECKING:  #174 (line in Coconut source)
        size: SizeSpec  #174 (line in Coconut source)
        definitions: _coconut.typing.Union[Element, None]  #174 (line in Coconut source)
        idPrefix: str  #174 (line in Coconut source)
        attributes: _coconut.typing.Sequence[Attribute]  #174 (line in Coconut source)
        doctype: bool  #174 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #174 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #174 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #174 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #174 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #174 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size, definitions, idPrefix, attributes, doctype,) = _coconut.data_field_getters(5)  #174 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #174 (line in Coconut source)
    def __new__(cls,  #174 (line in Coconut source)
        size: SizeSpec=absolute,  #175 (line in Coconut source)
        definitions: _coconut.typing.Union[Element, None]=None,  #176 (line in Coconut source)
        idPrefix: str="",  #177 (line in Coconut source)
        attributes: _coconut.typing.Sequence[Attribute]=(),  #178 (line in Coconut source)
        doctype: bool=True):  #179 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (size, definitions, idPrefix, attributes, doctype))  #174 (line in Coconut source)
    if not TYPE_CHECKING:  #174 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #174 (line in Coconut source)
        _field_defaults = {"size": __new__.__defaults__[0], "definitions": __new__.__defaults__[1], "idPrefix": __new__.__defaults__[2], "attributes": __new__.__defaults__[3], "doctype": __new__.__defaults__[4]}  #174 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size', 'definitions', 'idPrefix', 'attributes', 'doctype'))  #174 (line in Coconut source)

sizeSpec = lens(((lambda _coconut_obj: _coconut_obj.size) if TYPE_CHECKING else _coconut.operator.attrgetter("size")), lambda opts, x: opts._replace(size=x))  #195 (line in Coconut source)
svgDefinitions = lens(((lambda _coconut_obj: _coconut_obj.definitions) if TYPE_CHECKING else _coconut.operator.attrgetter("definitions")), lambda opts, x: opts._replace(definitions=x))  #196 (line in Coconut source)
idPrefix = lens(((lambda _coconut_obj: _coconut_obj.idPrefix) if TYPE_CHECKING else _coconut.operator.attrgetter("idPrefix")), lambda opts, x: opts._replace(idPrefix=x))  #197 (line in Coconut source)
svgAttributes = lens(((lambda _coconut_obj: _coconut_obj.attributes) if TYPE_CHECKING else _coconut.operator.attrgetter("attributes")), lambda opts, x: opts._replace(attributes=x))  #198 (line in Coconut source)
generateDoctype = lens(((lambda _coconut_obj: _coconut_obj.doctype) if TYPE_CHECKING else _coconut.operator.attrgetter("doctype")), lambda opts, x: opts._replace(doctype=x))  #199 (line in Coconut source)


# text for attributes:


def _number(x: float) -> str:  #205 (line in Coconut source)
    """With up to four digits after the point."""  #206 (line in Coconut source)
    s = f"{x:.4f}".rstrip("0").rstrip(".")  #207 (line in Coconut source)
    return "0" if s == "-0" else s  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #205 (line in Coconut source)


def _numbers(xs: _coconut.typing.Iterable[float]) -> str:  #211 (line in Coconut source)
    return ",".join(map(_number, xs))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_numbers)  #211 (line in Coconut source)


def _matrix(t: Transformation) -> str:  #214 (line in Coconut source)
    return f"matrix({_numbers((t.xx, t.yx, t.xy, t.yy, t.dx, t.dy))})"  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matrix)  #214 (line in Coconut source)


def _rgb(c: AnyColour) -> (_coconut.typing.Tuple[str, float]):  #217 (line in Coconut source)
    red, green, blue, alpha = colorToSRGBA(c)  #218 (line in Coconut source)
    return (f"rgb({','.join((str(round(255 * x)) for x in (red, green, blue)))})", alpha)  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rgb)  #217 (line in Coconut source)


if TYPE_CHECKING:  #222 (line in Coconut source)
    def _segment_text(segment: Segment) -> str:  #222 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #222 (line in Coconut source)
            if _coconut.isinstance(segment, _coconut.unhandled_data_type(Linear, 1)[0] or Linear) or _coconut.isinstance(segment, _coconut.unhandled_data_type(Cubic, 3)[0] or Cubic):  #222 (line in Coconut source)
                pass  #222 (line in Coconut source)
            else:  #222 (line in Coconut source)
                _coconut.match_must_be_total(segment)  #222 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Linear, 'Linear', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, V2, 'V2', 2)  # type: _coconut_matched_fields  #224 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Linear, 'Linear', 1)  # type: _coconut_matched_fields  #225 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, V2, 'V2', 2)  # type: _coconut_matched_fields  #225 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Linear, 'Linear', 1)  # type: _coconut_matched_fields  #226 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Cubic, 'Cubic', 3)  # type: _coconut_matched_fields  #227 (line in Coconut source)
        if _coconut.isinstance(segment, Linear) and _coconut.bool():  #224 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(Linear)(segment)[0]  #224 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, V2)  #224 (line in Coconut source)
            _coconut_case_x_0 = _coconut.fields_of(V2)(_coconut_case_item_0)[0]  #224 (line in Coconut source)
            _coconut_case_y_0 = _coconut.fields_of(V2)(_coconut_case_item_0)[1]  #224 (line in Coconut source)
            if _number(_coconut_case_y_0) == "0":  #224 (line in Coconut source)
                return f"h {_number(_coconut_case_x_0)} "  #224 (line in Coconut source)
        if _coconut.isinstance(segment, Linear) and _coconut.bool():  #225 (line in Coconut source)
            _coconut_case_y_1 = _coconut_sentinel  #225 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(Linear)(segment)[0]  #225 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, V2)  #225 (line in Coconut source)
            _coconut_case_x_1 = _coconut.fields_of(V2)(_coconut_case_item_1)[0]  #225 (line in Coconut source)
            if _number(_coconut_case_x_1) == "0":  #225 (line in Coconut source)
                return f"v {_number(_coconut_case_y_1)} "  #225 (line in Coconut source)
        if _coconut.isinstance(segment, Linear):  #226 (line in Coconut source)
            _coconut_case_v_0 = _coconut.fields_of(Linear)(segment)[0]  #226 (line in Coconut source)
            return f"l {_numbers(_coconut_case_v_0)} "  #226 (line in Coconut source)
        if _coconut.isinstance(segment, Cubic):  #227 (line in Coconut source)
            c1 = _coconut.fields_of(Cubic)(segment)[0]  #227 (line in Coconut source)
            c2 = _coconut.fields_of(Cubic)(segment)[1]  #227 (line in Coconut source)
            _coconut_case_v_1 = _coconut.fields_of(Cubic)(segment)[2]  #227 (line in Coconut source)
            return f"c {_numbers(c1)} {_numbers(c2)} {_numbers(_coconut_case_v_1)} "  #227 (line in Coconut source)


        raise _coconut.NotImplementedError  #222 (line in Coconut source)
else:  #222 (line in Coconut source)
    @_coconut_match_params('1 segment', {"segment": 'Segment', "return": 'str'})  #222 (line in Coconut source)
    def _segment_text(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #222 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #222 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #222 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #222 (line in Coconut source)
        if not _coconut_match_check_0:  #224 (line in Coconut source)
            if _coconut_match_args_len == 1:  #224 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #224 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Linear):  #224 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Linear, 'Linear', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #224 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[0]  #224 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, V2):  #224 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, V2, 'V2', 2)  # type: _coconut_matched_fields  #224 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #224 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_3[0]  #224 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_3[1]  #224 (line in Coconut source)
                                if not _coconut_match_kwargs:  #224 (line in Coconut source)
                                    _coconut_match_check_0 = True  #224 (line in Coconut source)
            if _coconut_match_check_0:  #224 (line in Coconut source)
                x = _coconut_match_set_name_x  #224 (line in Coconut source)
                y = _coconut_match_set_name_y  #224 (line in Coconut source)
                if _number(y) == "0":  #224 (line in Coconut source)

                    return f"h {_number(x)} "  #224 (line in Coconut source)
                else:  #224 (line in Coconut source)
                    _coconut_match_check_0 = False  #224 (line in Coconut source)

        if not _coconut_match_check_0:  #225 (line in Coconut source)
            if _coconut_match_args_len == 1:  #225 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #225 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Linear):  #225 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Linear, 'Linear', 1)  # type: _coconut_matched_fields  #225 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #225 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_5[0]  #225 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_6, V2):  #225 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, V2, 'V2', 2)  # type: _coconut_matched_fields  #225 (line in Coconut source)
                            if _coconut_match_temp_7 is not None:  #225 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_7[0]  #225 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_7[1]  #225 (line in Coconut source)
                                if not _coconut_match_kwargs:  #225 (line in Coconut source)
                                    _coconut_match_check_0 = True  #225 (line in Coconut source)
            if _coconut_match_check_0:  #225 (line in Coconut source)
                x = _coconut_match_set_name_x  #225 (line in Coconut source)
                y = _coconut_match_set_name_y  #225 (line in Coconut source)
                if _number(x) == "0":  #225 (line in Coconut source)

                    return f"v {_number(y)} "  #225 (line in Coconut source)
                else:  #225 (line in Coconut source)
                    _coconut_match_check_0 = False  #225 (line in Coconut source)

        if not _coconut_match_check_0:  #226 (line in Coconut source)
            if _coconut_match_args_len == 1:  #226 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #226 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Linear):  #226 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Linear, 'Linear', 1)  # type: _coconut_matched_fields  #226 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #226 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_9[0]  #226 (line in Coconut source)
                        if not _coconut_match_kwargs:  #226 (line in Coconut source)
                            _coconut_match_check_0 = True  #226 (line in Coconut source)
            if _coconut_match_check_0:  #226 (line in Coconut source)
                v = _coconut_match_set_name_v  #226 (line in Coconut source)

                return f"l {_numbers(v)} "  #226 (line in Coconut source)

        if not _coconut_match_check_0:  #227 (line in Coconut source)
            if _coconut_match_args_len == 1:  #227 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #227 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Cubic):  #227 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Cubic, 'Cubic', 3)  # type: _coconut_matched_fields  #227 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #227 (line in Coconut source)
                        _coconut_match_set_name_c1 = _coconut_match_temp_11[0]  #227 (line in Coconut source)
                        _coconut_match_set_name_c2 = _coconut_match_temp_11[1]  #227 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_11[2]  #227 (line in Coconut source)
                        if not _coconut_match_kwargs:  #227 (line in Coconut source)
                            _coconut_match_check_0 = True  #227 (line in Coconut source)
            if _coconut_match_check_0:  #227 (line in Coconut source)
                c1 = _coconut_match_set_name_c1  #227 (line in Coconut source)
                c2 = _coconut_match_set_name_c2  #227 (line in Coconut source)
                v = _coconut_match_set_name_v  #227 (line in Coconut source)

                return f"c {_numbers(c1)} {_numbers(c2)} {_numbers(v)} "  #227 (line in Coconut source)



        if _coconut_match_check_0 is False:  #222 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _segment_text:', _coconut_match_args, _coconut_match_kwargs)  #222 (line in Coconut source)




if TYPE_CHECKING:  #230 (line in Coconut source)
    def _trail_text(trail: Trail) -> str:  #230 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, Line, 'Line', 1)  # type: _coconut_matched_fields  #232 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Loop, 'Loop', 2)  # type: _coconut_matched_fields  #234 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, OpenLinear, 'OpenLinear', 0)  # type: _coconut_matched_fields  #234 (line in Coconut source)
        if _coconut.isinstance(trail, Line):  #232 (line in Coconut source)
            _coconut_case_segments_0 = _coconut.fields_of(Line)(trail)[0]  #232 (line in Coconut source)
            return "".join(map(_segment_text, _coconut_case_segments_0))  #232 (line in Coconut source)
# what closes a loop is drawn by the z, if it's straight
        _coconut_case_instance_0 = _coconut.instance_of(OpenLinear, _coconut.typing.cast(OpenLinear, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #234 (line in Coconut source)
        if _coconut.isinstance(trail, Loop) and _coconut.bool():  #234 (line in Coconut source)
            _coconut_case_item_2 = _coconut.fields_of(Loop)(trail)[1]  #234 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_0)  #234 (line in Coconut source)
            _coconut_case_segments_1 = _coconut.fields_of(Loop)(trail)[0]  #234 (line in Coconut source)
            return "".join(map(_segment_text, _coconut_case_segments_1)) + "Z"  #234 (line in Coconut source)
        loop = trail  #235 (line in Coconut source)
        return _trail_text(cutTrail(loop)) + "Z"  #235 (line in Coconut source)


else:  #230 (line in Coconut source)
    @_coconut_match_params('1 trail', {"trail": 'Trail', "return": 'str'})  #230 (line in Coconut source)
    def _trail_text(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #230 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #230 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #230 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #230 (line in Coconut source)
        if not _coconut_match_check_1:  #232 (line in Coconut source)
            if _coconut_match_args_len == 1:  #232 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #232 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Line):  #232 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Line, 'Line', 1)  # type: _coconut_matched_fields  #232 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #232 (line in Coconut source)
                        _coconut_match_set_name_segments = _coconut_match_temp_13[0]  #232 (line in Coconut source)
                        if not _coconut_match_kwargs:  #232 (line in Coconut source)
                            _coconut_match_check_1 = True  #232 (line in Coconut source)
            if _coconut_match_check_1:  #232 (line in Coconut source)
                segments = _coconut_match_set_name_segments  #232 (line in Coconut source)

                return "".join(map(_segment_text, segments))  #232 (line in Coconut source)


        if not _coconut_match_check_1:  #234 (line in Coconut source)
            if _coconut_match_args_len == 1:  #234 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #234 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Loop):  #234 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Loop, 'Loop', 2)  # type: _coconut_matched_fields  #234 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #234 (line in Coconut source)
                        _coconut_match_set_name_segments = _coconut_match_temp_15[0]  #234 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_15[1]  #234 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_16, OpenLinear):  #234 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, OpenLinear, 'OpenLinear', 0)  # type: _coconut_matched_fields  #234 (line in Coconut source)
                            if _coconut_match_temp_17 is not None:  #234 (line in Coconut source)
                                if not _coconut_match_kwargs:  #234 (line in Coconut source)
                                    _coconut_match_check_1 = True  #234 (line in Coconut source)
            if _coconut_match_check_1:  #234 (line in Coconut source)
                segments = _coconut_match_set_name_segments  #234 (line in Coconut source)

                return "".join(map(_segment_text, segments)) + "Z"  #234 (line in Coconut source)

        if not _coconut_match_check_1:  #235 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("loop" in _coconut_match_kwargs)):  #235 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("loop")  #235 (line in Coconut source)
                _coconut_match_set_name_loop = _coconut_match_temp_18  #235 (line in Coconut source)
                if not _coconut_match_kwargs:  #235 (line in Coconut source)
                    _coconut_match_check_1 = True  #235 (line in Coconut source)
            if _coconut_match_check_1:  #235 (line in Coconut source)
                loop = _coconut_match_set_name_loop  #235 (line in Coconut source)

                return _trail_text(cutTrail(loop)) + "Z"  #235 (line in Coconut source)



        if _coconut_match_check_1 is False:  #230 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _trail_text:', _coconut_match_args, _coconut_match_kwargs)  #230 (line in Coconut source)




if TYPE_CHECKING:  #238 (line in Coconut source)
    def _placed_text(trail: Located[Trail]) -> str:  #238 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #238 (line in Coconut source)
            if _coconut.isinstance(trail, _coconut.unhandled_data_type(Located, 2)[0] or Located):  #238 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(Located)(trail)[0]  #238 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(P, 1)[0] or P):  #238 (line in Coconut source)
                    pass  #238 (line in Coconut source)
                else:  #238 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #238 (line in Coconut source)
            else:  #238 (line in Coconut source)
                _coconut.match_must_be_total(trail)  #238 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Located, 'Located', 2)  # type: _coconut_matched_fields  #240 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, P, 'P', 1)  # type: _coconut_matched_fields  #240 (line in Coconut source)
        if _coconut.isinstance(trail, Located) and _coconut.bool():  #240 (line in Coconut source)
            _coconut_case_item_3 = _coconut.fields_of(Located)(trail)[0]  #240 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, P)  #240 (line in Coconut source)
            p = _coconut.fields_of(P)(_coconut_case_item_3)[0]  #240 (line in Coconut source)
            _coconut_case_trail_0 = _coconut.fields_of(Located)(trail)[1]  #240 (line in Coconut source)
            return f"M {_numbers(p)} {_trail_text(_coconut_case_trail_0)}"  #240 (line in Coconut source)


        raise _coconut.NotImplementedError  #238 (line in Coconut source)
else:  #238 (line in Coconut source)
    @_coconut_match_params('1 trail', {"trail": 'Located[Trail]', "return": 'str'})  #238 (line in Coconut source)
    def _placed_text(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #238 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #238 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #238 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #238 (line in Coconut source)
        if not _coconut_match_check_2:  #240 (line in Coconut source)
            if _coconut_match_args_len == 1:  #240 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #240 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Located):  #240 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Located, 'Located', 2)  # type: _coconut_matched_fields  #240 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #240 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_20[0]  #240 (line in Coconut source)
                        _coconut_match_set_name_trail = _coconut_match_temp_20[1]  #240 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_21, P):  #240 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, P, 'P', 1)  # type: _coconut_matched_fields  #240 (line in Coconut source)
                            if _coconut_match_temp_22 is not None:  #240 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_22[0]  #240 (line in Coconut source)
                                if not _coconut_match_kwargs:  #240 (line in Coconut source)
                                    _coconut_match_check_2 = True  #240 (line in Coconut source)
            if _coconut_match_check_2:  #240 (line in Coconut source)
                p = _coconut_match_set_name_p  #240 (line in Coconut source)
                trail = _coconut_match_set_name_trail  #240 (line in Coconut source)

                return f"M {_numbers(p)} {_trail_text(trail)}"  #240 (line in Coconut source)



        if _coconut_match_check_2 is False:  #238 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _placed_text:', _coconut_match_args, _coconut_match_kwargs)  #238 (line in Coconut source)




@_coconut_tco  #243 (line in Coconut source)
def _path_text(path: Path) -> str:  #243 (line in Coconut source)
    return _coconut_tail_call_of("".join(map(_placed_text, path.trails)).strip)()  #243 (line in Coconut source)


# attributes, from styles:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path_text)  #243 (line in Coconut source)


if TYPE_CHECKING:  #249 (line in Coconut source)
    def _spread(spread: SpreadMethod) -> str:  #249 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #249 (line in Coconut source)
            if _coconut.isinstance(spread, _coconut.unhandled_data_type(GradPad, 0)[0] or GradPad) or _coconut.isinstance(spread, _coconut.unhandled_data_type(GradReflect, 0)[0] or GradReflect) or _coconut.isinstance(spread, _coconut.unhandled_data_type(GradRepeat, 0)[0] or GradRepeat):  #249 (line in Coconut source)
                pass  #249 (line in Coconut source)
            else:  #249 (line in Coconut source)
                _coconut.match_must_be_total(spread)  #249 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, GradPad, 'GradPad', 0)  # type: _coconut_matched_fields  #251 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, GradReflect, 'GradReflect', 0)  # type: _coconut_matched_fields  #252 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, GradRepeat, 'GradRepeat', 0)  # type: _coconut_matched_fields  #253 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(GradPad, _coconut.typing.cast(GradPad, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #251 (line in Coconut source)
        if _coconut.is_instance(spread, _coconut_case_instance_1):  #251 (line in Coconut source)
            return "pad"  #251 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(GradReflect, _coconut.typing.cast(GradReflect, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #252 (line in Coconut source)
        if _coconut.is_instance(spread, _coconut_case_instance_2):  #252 (line in Coconut source)
            return "reflect"  #252 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(GradRepeat, _coconut.typing.cast(GradRepeat, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #253 (line in Coconut source)
        if _coconut.is_instance(spread, _coconut_case_instance_3):  #253 (line in Coconut source)
            return "repeat"  #253 (line in Coconut source)


        raise _coconut.NotImplementedError  #249 (line in Coconut source)
else:  #249 (line in Coconut source)
    @_coconut_match_params('1 spread', {"spread": 'SpreadMethod', "return": 'str'})  #249 (line in Coconut source)
    def _spread(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #249 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #249 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #249 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #249 (line in Coconut source)
        if not _coconut_match_check_3:  #251 (line in Coconut source)
            if _coconut_match_args_len == 1:  #251 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #251 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, GradPad):  #251 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, GradPad, 'GradPad', 0)  # type: _coconut_matched_fields  #251 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #251 (line in Coconut source)
                        if not _coconut_match_kwargs:  #251 (line in Coconut source)
                            _coconut_match_check_3 = True  #251 (line in Coconut source)
            if _coconut_match_check_3:  #251 (line in Coconut source)

                return "pad"  #251 (line in Coconut source)

        if not _coconut_match_check_3:  #252 (line in Coconut source)
            if _coconut_match_args_len == 1:  #252 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #252 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, GradReflect):  #252 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, GradReflect, 'GradReflect', 0)  # type: _coconut_matched_fields  #252 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #252 (line in Coconut source)
                        if not _coconut_match_kwargs:  #252 (line in Coconut source)
                            _coconut_match_check_3 = True  #252 (line in Coconut source)
            if _coconut_match_check_3:  #252 (line in Coconut source)

                return "reflect"  #252 (line in Coconut source)

        if not _coconut_match_check_3:  #253 (line in Coconut source)
            if _coconut_match_args_len == 1:  #253 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #253 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, GradRepeat):  #253 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, GradRepeat, 'GradRepeat', 0)  # type: _coconut_matched_fields  #253 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #253 (line in Coconut source)
                        if not _coconut_match_kwargs:  #253 (line in Coconut source)
                            _coconut_match_check_3 = True  #253 (line in Coconut source)
            if _coconut_match_check_3:  #253 (line in Coconut source)

                return "repeat"  #253 (line in Coconut source)



        if _coconut_match_check_3 is False:  #249 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _spread:', _coconut_match_args, _coconut_match_kwargs)  #249 (line in Coconut source)




@_coconut_tco  #256 (line in Coconut source)
def _stop(stop: GradientStop) -> Element:  #256 (line in Coconut source)
    colour, alpha = _rgb(stop.color)  #257 (line in Coconut source)
    return _coconut_tail_call_of(stop_)([(_coconut_op_U3c_U3c_U2d)(Stop_color_, colour), (_coconut_op_U3c_U3c_U2d)(Offset_, _number(stop.fraction)), (_coconut_op_U3c_U3c_U2d)(Stop_opacity_, _number(alpha))])  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stop)  #256 (line in Coconut source)


if TYPE_CHECKING:  #261 (line in Coconut source)
    @_coconut_tco  #261 (line in Coconut source)
    def _gradient(key: str, texture: _coconut.typing.Optional[Texture]) -> Element:  #261 (line in Coconut source)
        """The definition of a gradient, if a texture has one."""  #261 (line in Coconut source)

        _coconut_case_fields_14 = _coconut_match_fields(None, LG, 'LG', 1)  # type: _coconut_matched_fields  #264 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, LGradient, 'LGradient', 5)  # type: _coconut_matched_fields  #264 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, P, 'P', 1)  # type: _coconut_matched_fields  #264 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, RG, 'RG', 1)  # type: _coconut_matched_fields  #274 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, RGradient, 'RGradient', 7)  # type: _coconut_matched_fields  #274 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, P, 'P', 1)  # type: _coconut_matched_fields  #274 (line in Coconut source)
        if _coconut.isinstance(texture, LG) and _coconut.bool():  #264 (line in Coconut source)
            _coconut_case_item_4 = _coconut.fields_of(LG)(texture)[0]  #264 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, LGradient)  #264 (line in Coconut source)
            _coconut_case_item_5 = _coconut.fields_of(LGradient)(_coconut_case_item_4)[1]  #264 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, P)  #264 (line in Coconut source)
            _coconut_case_item_6 = _coconut.fields_of(LGradient)(_coconut_case_item_4)[2]  #264 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, P)  #264 (line in Coconut source)
            _coconut_case_stops_0 = _coconut.fields_of(LGradient)(_coconut_case_item_4)[0]  #264 (line in Coconut source)
            start = _coconut.fields_of(P)(_coconut_case_item_5)[0]  #264 (line in Coconut source)
            end = _coconut.fields_of(P)(_coconut_case_item_6)[0]  #264 (line in Coconut source)
            _coconut_case_t_0 = _coconut.fields_of(LGradient)(_coconut_case_item_4)[3]  #264 (line in Coconut source)
            _coconut_case_spread_0 = _coconut.fields_of(LGradient)(_coconut_case_item_4)[4]  #264 (line in Coconut source)
            return linearGradient_([(_coconut_op_U3c_U3c_U2d)(  #264 (line in Coconut source)
                Id_, key), (_coconut_op_U3c_U3c_U2d)(  #265 (line in Coconut source)
                X1_, _number(start.x)), (_coconut_op_U3c_U3c_U2d)(  #266 (line in Coconut source)
                Y1_, _number(start.y)), (_coconut_op_U3c_U3c_U2d)(  #267 (line in Coconut source)
                X2_, _number(end.x)), (_coconut_op_U3c_U3c_U2d)(  #268 (line in Coconut source)
                Y2_, _number(end.y)), (_coconut_op_U3c_U3c_U2d)(  #269 (line in Coconut source)
                GradientTransform_, _matrix(_coconut_case_t_0)), (_coconut_op_U3c_U3c_U2d)(  #270 (line in Coconut source)
                GradientUnits_, "userSpaceOnUse"), (_coconut_op_U3c_U3c_U2d)(  #271 (line in Coconut source)
                SpreadMethod_, _spread(_coconut_case_spread_0))]  #272 (line in Coconut source)
                , *map(_stop, _coconut_case_stops_0))  #273 (line in Coconut source)
        if _coconut.isinstance(texture, RG) and _coconut.bool():  #274 (line in Coconut source)
            r0 = _coconut_sentinel  #274 (line in Coconut source)
            _coconut_case_item_7 = _coconut.fields_of(RG)(texture)[0]  #274 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, RGradient)  #274 (line in Coconut source)
            _coconut_case_item_8 = _coconut.fields_of(RGradient)(_coconut_case_item_7)[1]  #274 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, P)  #274 (line in Coconut source)
            _coconut_case_item_9 = _coconut.fields_of(RGradient)(_coconut_case_item_7)[3]  #274 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, P)  #274 (line in Coconut source)
            _coconut_case_stops_1 = _coconut.fields_of(RGradient)(_coconut_case_item_7)[0]  #274 (line in Coconut source)
            c0 = _coconut.fields_of(P)(_coconut_case_item_8)[0]  #274 (line in Coconut source)
            c1 = _coconut.fields_of(P)(_coconut_case_item_9)[0]  #274 (line in Coconut source)
            r1 = _coconut.fields_of(RGradient)(_coconut_case_item_7)[4]  #274 (line in Coconut source)
            _coconut_case_t_1 = _coconut.fields_of(RGradient)(_coconut_case_item_7)[5]  #274 (line in Coconut source)
            _coconut_case_spread_1 = _coconut.fields_of(RGradient)(_coconut_case_item_7)[6]  #274 (line in Coconut source)
            return radialGradient_([(_coconut_op_U3c_U3c_U2d)(  #274 (line in Coconut source)
                Id_, key), (_coconut_op_U3c_U3c_U2d)(  #275 (line in Coconut source)
                R_, _number(r1)), (_coconut_op_U3c_U3c_U2d)(  #276 (line in Coconut source)
                Cx_, _number(c1.x)), (_coconut_op_U3c_U3c_U2d)(  #277 (line in Coconut source)
                Cy_, _number(c1.y)), (_coconut_op_U3c_U3c_U2d)(  #278 (line in Coconut source)
                Fx_, _number(c0.x)), (_coconut_op_U3c_U3c_U2d)(  #279 (line in Coconut source)
                Fy_, _number(c0.y)), (_coconut_op_U3c_U3c_U2d)(  #280 (line in Coconut source)
                GradientTransform_, _matrix(_coconut_case_t_1)), (_coconut_op_U3c_U3c_U2d)(  #281 (line in Coconut source)
                GradientUnits_, "userSpaceOnUse"), (_coconut_op_U3c_U3c_U2d)(  #282 (line in Coconut source)
                SpreadMethod_, _spread(_coconut_case_spread_1))]  #283 (line in Coconut source)
                , *map(_stop, [  #285 (line in Coconut source)
                *(stop._replace(fraction=r0 / r1) for stop in _coconut_case_stops_1[:1]),  #286 (line in Coconut source)
                *(stop._replace(fraction=(r0 + stop.fraction * (r1 - r0)) / r1) for stop in _coconut_case_stops_1)]))  #287 (line in Coconut source)
        return mempty  #289 (line in Coconut source)


else:  #261 (line in Coconut source)
    @_coconut_tco  #261 (line in Coconut source)
    @_coconut_match_params('2 key, texture', {"key": 'str', "texture": '_coconut.typing.Optional[Texture]', "return": 'Element'})  #262 (line in Coconut source)
    def _gradient(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #261 (line in Coconut source)
        """The definition of a gradient, if a texture has one."""  #261 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #261 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #261 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #261 (line in Coconut source)
        if not _coconut_match_check_4:  #264 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("key" not in _coconut_match_kwargs):  #264 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #264 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1]  #264 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, LG):  #264 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, LG, 'LG', 1)  # type: _coconut_matched_fields  #264 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #264 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_temp_30[0]  #264 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_31, LGradient):  #264 (line in Coconut source)
                            _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, LGradient, 'LGradient', 5)  # type: _coconut_matched_fields  #264 (line in Coconut source)
                            if _coconut_match_temp_32 is not None:  #264 (line in Coconut source)
                                _coconut_match_set_name_stops = _coconut_match_temp_32[0]  #264 (line in Coconut source)
                                _coconut_match_temp_33 = _coconut_match_temp_32[1]  #264 (line in Coconut source)
                                _coconut_match_temp_34 = _coconut_match_temp_32[2]  #264 (line in Coconut source)
                                _coconut_match_set_name_t = _coconut_match_temp_32[3]  #264 (line in Coconut source)
                                _coconut_match_set_name_spread = _coconut_match_temp_32[4]  #264 (line in Coconut source)
                                if (_coconut.isinstance(_coconut_match_temp_33, P)) and (_coconut.isinstance(_coconut_match_temp_34, P)):  #264 (line in Coconut source)
                                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_33, P, 'P', 1)  # type: _coconut_matched_fields  #264 (line in Coconut source)
                                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_34, P, 'P', 1)  # type: _coconut_matched_fields  #264 (line in Coconut source)
                                    if (_coconut_match_temp_35 is not None) and (_coconut_match_temp_36 is not None):  #264 (line in Coconut source)
                                        _coconut_match_set_name_start = _coconut_match_temp_35[0]  #264 (line in Coconut source)
                                        _coconut_match_set_name_end = _coconut_match_temp_36[0]  #264 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #264 (line in Coconut source)
                                            _coconut_match_check_4 = True  #264 (line in Coconut source)
            if _coconut_match_check_4:  #264 (line in Coconut source)
                key = _coconut_match_set_name_key  #264 (line in Coconut source)
                stops = _coconut_match_set_name_stops  #264 (line in Coconut source)
                start = _coconut_match_set_name_start  #264 (line in Coconut source)
                end = _coconut_match_set_name_end  #264 (line in Coconut source)
                t = _coconut_match_set_name_t  #264 (line in Coconut source)
                spread = _coconut_match_set_name_spread  #264 (line in Coconut source)

                return _coconut_tail_call_of(linearGradient_)([(_coconut_op_U3c_U3c_U2d)(  #264 (line in Coconut source)
                    Id_, key), (_coconut_op_U3c_U3c_U2d)(  #265 (line in Coconut source)
                    X1_, _number(start.x)), (_coconut_op_U3c_U3c_U2d)(  #266 (line in Coconut source)
                    Y1_, _number(start.y)), (_coconut_op_U3c_U3c_U2d)(  #267 (line in Coconut source)
                    X2_, _number(end.x)), (_coconut_op_U3c_U3c_U2d)(  #268 (line in Coconut source)
                    Y2_, _number(end.y)), (_coconut_op_U3c_U3c_U2d)(  #269 (line in Coconut source)
                    GradientTransform_, _matrix(t)), (_coconut_op_U3c_U3c_U2d)(  #270 (line in Coconut source)
                    GradientUnits_, "userSpaceOnUse"), (_coconut_op_U3c_U3c_U2d)(  #271 (line in Coconut source)
                    SpreadMethod_, _spread(spread))]  #272 (line in Coconut source)
                    , *map(_stop, stops))  #273 (line in Coconut source)

        if not _coconut_match_check_4:  #274 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("key" not in _coconut_match_kwargs):  #274 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #274 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1]  #274 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, RG):  #274 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, RG, 'RG', 1)  # type: _coconut_matched_fields  #274 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #274 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_temp_38[0]  #274 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_39, RGradient):  #274 (line in Coconut source)
                            _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, RGradient, 'RGradient', 7)  # type: _coconut_matched_fields  #274 (line in Coconut source)
                            if _coconut_match_temp_40 is not None:  #274 (line in Coconut source)
                                _coconut_match_set_name_stops = _coconut_match_temp_40[0]  #274 (line in Coconut source)
                                _coconut_match_temp_41 = _coconut_match_temp_40[1]  #274 (line in Coconut source)
                                _coconut_match_set_name_r0 = _coconut_match_temp_40[2]  #274 (line in Coconut source)
                                _coconut_match_temp_42 = _coconut_match_temp_40[3]  #274 (line in Coconut source)
                                _coconut_match_set_name_r1 = _coconut_match_temp_40[4]  #274 (line in Coconut source)
                                _coconut_match_set_name_t = _coconut_match_temp_40[5]  #274 (line in Coconut source)
                                _coconut_match_set_name_spread = _coconut_match_temp_40[6]  #274 (line in Coconut source)
                                if (_coconut.isinstance(_coconut_match_temp_41, P)) and (_coconut.isinstance(_coconut_match_temp_42, P)):  #274 (line in Coconut source)
                                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_41, P, 'P', 1)  # type: _coconut_matched_fields  #274 (line in Coconut source)
                                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_42, P, 'P', 1)  # type: _coconut_matched_fields  #274 (line in Coconut source)
                                    if (_coconut_match_temp_43 is not None) and (_coconut_match_temp_44 is not None):  #274 (line in Coconut source)
                                        _coconut_match_set_name_c0 = _coconut_match_temp_43[0]  #274 (line in Coconut source)
                                        _coconut_match_set_name_c1 = _coconut_match_temp_44[0]  #274 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #274 (line in Coconut source)
                                            _coconut_match_check_4 = True  #274 (line in Coconut source)
            if _coconut_match_check_4:  #274 (line in Coconut source)
                key = _coconut_match_set_name_key  #274 (line in Coconut source)
                stops = _coconut_match_set_name_stops  #274 (line in Coconut source)
                c0 = _coconut_match_set_name_c0  #274 (line in Coconut source)
                r0 = _coconut_match_set_name_r0  #274 (line in Coconut source)
                c1 = _coconut_match_set_name_c1  #274 (line in Coconut source)
                r1 = _coconut_match_set_name_r1  #274 (line in Coconut source)
                t = _coconut_match_set_name_t  #274 (line in Coconut source)
                spread = _coconut_match_set_name_spread  #274 (line in Coconut source)

                return _coconut_tail_call_of(radialGradient_)([(_coconut_op_U3c_U3c_U2d)(  #274 (line in Coconut source)
                    Id_, key), (_coconut_op_U3c_U3c_U2d)(  #275 (line in Coconut source)
                    R_, _number(r1)), (_coconut_op_U3c_U3c_U2d)(  #276 (line in Coconut source)
                    Cx_, _number(c1.x)), (_coconut_op_U3c_U3c_U2d)(  #277 (line in Coconut source)
                    Cy_, _number(c1.y)), (_coconut_op_U3c_U3c_U2d)(  #278 (line in Coconut source)
                    Fx_, _number(c0.x)), (_coconut_op_U3c_U3c_U2d)(  #279 (line in Coconut source)
                    Fy_, _number(c0.y)), (_coconut_op_U3c_U3c_U2d)(  #280 (line in Coconut source)
                    GradientTransform_, _matrix(t)), (_coconut_op_U3c_U3c_U2d)(  #281 (line in Coconut source)
                    GradientUnits_, "userSpaceOnUse"), (_coconut_op_U3c_U3c_U2d)(  #282 (line in Coconut source)
                    SpreadMethod_, _spread(spread))],  #283 (line in Coconut source)
                    *map(_stop, [  #285 (line in Coconut source)
                    *(stop._replace(fraction=r0 / r1) for stop in stops[:1]),  #286 (line in Coconut source)
                    *(stop._replace(fraction=(r0 + stop.fraction * (r1 - r0)) / r1) for stop in stops)]))  #287 (line in Coconut source)

        if not _coconut_match_check_4:  #289 (line in Coconut source)
            if _coconut_match_args_len == 2:  #289 (line in Coconut source)
                if not _coconut_match_kwargs:  #289 (line in Coconut source)
                    _coconut_match_check_4 = True  #289 (line in Coconut source)
            if _coconut_match_check_4:  #289 (line in Coconut source)

                return mempty  #289 (line in Coconut source)



        if _coconut_match_check_4 is False:  #261 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _gradient:', _coconut_match_args, _coconut_match_kwargs)  #261 (line in Coconut source)




if TYPE_CHECKING:  #292 (line in Coconut source)
    @_coconut_tco  #292 (line in Coconut source)
    def _paint(key: str, texture: Texture) -> (_coconut.typing.Tuple[str, float]):  #292 (line in Coconut source)
        """What's in an attribute like fill, and how opaque that is."""  #292 (line in Coconut source)

        _coconut_case_fields_20 = _coconut_match_fields(None, SC, 'SC', 1)  # type: _coconut_matched_fields  #295 (line in Coconut source)
        if _coconut.isinstance(texture, SC):  #295 (line in Coconut source)
            colour = _coconut.fields_of(SC)(texture)[0]  #295 (line in Coconut source)
            return _rgb(colour) if colour.alpha else ("none", 1)  #295 (line in Coconut source)
        return (f"url(#{key})", 1)  #296 (line in Coconut source)


else:  #292 (line in Coconut source)
    @_coconut_tco  #292 (line in Coconut source)
    @_coconut_match_params('2 key, texture', {"key": 'str', "texture": 'Texture', "return": '(_coconut.typing.Tuple[str, float])'})  #293 (line in Coconut source)
    def _paint(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #292 (line in Coconut source)
        """What's in an attribute like fill, and how opaque that is."""  #292 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #292 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #292 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #292 (line in Coconut source)
        if not _coconut_match_check_5:  #295 (line in Coconut source)
            if _coconut_match_args_len == 2:  #295 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1]  #295 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, SC):  #295 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, SC, 'SC', 1)  # type: _coconut_matched_fields  #295 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #295 (line in Coconut source)
                        _coconut_match_set_name_colour = _coconut_match_temp_46[0]  #295 (line in Coconut source)
                        if not _coconut_match_kwargs:  #295 (line in Coconut source)
                            _coconut_match_check_5 = True  #295 (line in Coconut source)
            if _coconut_match_check_5:  #295 (line in Coconut source)
                colour = _coconut_match_set_name_colour  #295 (line in Coconut source)

                if colour.alpha:  #295 (line in Coconut source)
                    return _coconut_tail_call_of(_rgb)(colour)  #295 (line in Coconut source)
                return ("none", 1)  #295 (line in Coconut source)

        if not _coconut_match_check_5:  #296 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("key" not in _coconut_match_kwargs):  #296 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #296 (line in Coconut source)
                if not _coconut_match_kwargs:  #296 (line in Coconut source)
                    _coconut_match_check_5 = True  #296 (line in Coconut source)
            if _coconut_match_check_5:  #296 (line in Coconut source)
                key = _coconut_match_set_name_key  #296 (line in Coconut source)

                return (f"url(#{key})", 1)  #296 (line in Coconut source)



        if _coconut_match_check_5 is False:  #292 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _paint:', _coconut_match_args, _coconut_match_kwargs)  #292 (line in Coconut source)




@_coconut_tco  #299 (line in Coconut source)
def _part(style: Style, kind: type, func: _coconut.typing.Callable[[T.Any], T.Any], default: T.Any) -> T.Any:  #299 (line in Coconut source)
    _coconut_case_match_to_0 = getAttr(kind, style)  #300 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #301 (line in Coconut source)
    if TYPE_CHECKING:  #301 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #301 (line in Coconut source)
        x = _coconut_sentinel  #301 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #301 (line in Coconut source)
        _coconut_match_temp_47 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #301 (line in Coconut source)
        if _coconut_match_temp_47 is not None:  #301 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_47[0]  #301 (line in Coconut source)
            _coconut_case_match_check_0 = True  #301 (line in Coconut source)
    if _coconut_case_match_check_0:  #301 (line in Coconut source)
        x = _coconut_match_set_name_x  #301 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #301 (line in Coconut source)
        return _coconut_tail_call_of(func)(x)  #302 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #303 (line in Coconut source)
        return default  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_part)  #299 (line in Coconut source)


def _faded(opacity: float, tag: AttrTag) -> T.List[Attribute]:  #307 (line in Coconut source)
    return [(_coconut_op_U3c_U3c_U2d)(tag, _number(opacity)),] if opacity != 1 else []  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_faded)  #307 (line in Coconut source)


def _fill_attributes(key: str, style: Style, texture: Texture) -> T.List[Attribute]:  #310 (line in Coconut source)
    paint, alpha = _paint(key, texture)  #311 (line in Coconut source)
    return [(_coconut_op_U3c_U3c_U2d)(Fill_, paint), *_faded(alpha * _part(style, FillOpacity, ((lambda _coconut_obj: _coconut_obj.getFillOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getFillOpacity")), 1), Fill_opacity_)]  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fill_attributes)  #310 (line in Coconut source)


if TYPE_CHECKING:  #315 (line in Coconut source)
    def _cap(cap: LineCap) -> T.List[Attribute]:  #315 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #315 (line in Coconut source)
            if _coconut.isinstance(cap, _coconut.unhandled_data_type(LineCapButt, 0)[0] or LineCapButt) or _coconut.isinstance(cap, _coconut.unhandled_data_type(LineCapRound, 0)[0] or LineCapRound) or _coconut.isinstance(cap, _coconut.unhandled_data_type(LineCapSquare, 0)[0] or LineCapSquare):  #315 (line in Coconut source)
                pass  #315 (line in Coconut source)
            else:  #315 (line in Coconut source)
                _coconut.match_must_be_total(cap)  #315 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, LineCapButt, 'LineCapButt', 0)  # type: _coconut_matched_fields  #317 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, LineCapRound, 'LineCapRound', 0)  # type: _coconut_matched_fields  #318 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, LineCapSquare, 'LineCapSquare', 0)  # type: _coconut_matched_fields  #319 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(LineCapButt, _coconut.typing.cast(LineCapButt, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #317 (line in Coconut source)
        if _coconut.is_instance(cap, _coconut_case_instance_4):  #317 (line in Coconut source)
            return []  #317 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(LineCapRound, _coconut.typing.cast(LineCapRound, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #318 (line in Coconut source)
        if _coconut.is_instance(cap, _coconut_case_instance_5):  #318 (line in Coconut source)
            return [(_coconut_op_U3c_U3c_U2d)(Stroke_linecap_, "round"),]  #318 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(LineCapSquare, _coconut.typing.cast(LineCapSquare, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #319 (line in Coconut source)
        if _coconut.is_instance(cap, _coconut_case_instance_6):  #319 (line in Coconut source)
            return [(_coconut_op_U3c_U3c_U2d)(Stroke_linecap_, "square"),]  #319 (line in Coconut source)


        raise _coconut.NotImplementedError  #315 (line in Coconut source)
else:  #315 (line in Coconut source)
    @_coconut_match_params('1 cap', {"cap": 'LineCap', "return": 'T.List[Attribute]'})  #315 (line in Coconut source)
    def _cap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #315 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #315 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #315 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #315 (line in Coconut source)
        if not _coconut_match_check_6:  #317 (line in Coconut source)
            if _coconut_match_args_len == 1:  #317 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #317 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, LineCapButt):  #317 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_48, LineCapButt, 'LineCapButt', 0)  # type: _coconut_matched_fields  #317 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #317 (line in Coconut source)
                        if not _coconut_match_kwargs:  #317 (line in Coconut source)
                            _coconut_match_check_6 = True  #317 (line in Coconut source)
            if _coconut_match_check_6:  #317 (line in Coconut source)

                return []  #317 (line in Coconut source)

        if not _coconut_match_check_6:  #318 (line in Coconut source)
            if _coconut_match_args_len == 1:  #318 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0]  #318 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, LineCapRound):  #318 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_50, LineCapRound, 'LineCapRound', 0)  # type: _coconut_matched_fields  #318 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #318 (line in Coconut source)
                        if not _coconut_match_kwargs:  #318 (line in Coconut source)
                            _coconut_match_check_6 = True  #318 (line in Coconut source)
            if _coconut_match_check_6:  #318 (line in Coconut source)

                return [(_coconut_op_U3c_U3c_U2d)(Stroke_linecap_, "round"),]  #318 (line in Coconut source)

        if not _coconut_match_check_6:  #319 (line in Coconut source)
            if _coconut_match_args_len == 1:  #319 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0]  #319 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_52, LineCapSquare):  #319 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_52, LineCapSquare, 'LineCapSquare', 0)  # type: _coconut_matched_fields  #319 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #319 (line in Coconut source)
                        if not _coconut_match_kwargs:  #319 (line in Coconut source)
                            _coconut_match_check_6 = True  #319 (line in Coconut source)
            if _coconut_match_check_6:  #319 (line in Coconut source)

                return [(_coconut_op_U3c_U3c_U2d)(Stroke_linecap_, "square"),]  #319 (line in Coconut source)



        if _coconut_match_check_6 is False:  #315 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _cap:', _coconut_match_args, _coconut_match_kwargs)  #315 (line in Coconut source)




if TYPE_CHECKING:  #322 (line in Coconut source)
    def _join(join: LineJoin) -> T.List[Attribute]:  #322 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #322 (line in Coconut source)
            if _coconut.isinstance(join, _coconut.unhandled_data_type(LineJoinMiter, 0)[0] or LineJoinMiter) or _coconut.isinstance(join, _coconut.unhandled_data_type(LineJoinRound, 0)[0] or LineJoinRound) or _coconut.isinstance(join, _coconut.unhandled_data_type(LineJoinBevel, 0)[0] or LineJoinBevel):  #322 (line in Coconut source)
                pass  #322 (line in Coconut source)
            else:  #322 (line in Coconut source)
                _coconut.match_must_be_total(join)  #322 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, LineJoinMiter, 'LineJoinMiter', 0)  # type: _coconut_matched_fields  #324 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, LineJoinRound, 'LineJoinRound', 0)  # type: _coconut_matched_fields  #325 (line in Coconut source)
        _coconut_case_fields_26 = _coconut_match_fields(None, LineJoinBevel, 'LineJoinBevel', 0)  # type: _coconut_matched_fields  #326 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(LineJoinMiter, _coconut.typing.cast(LineJoinMiter, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #324 (line in Coconut source)
        if _coconut.is_instance(join, _coconut_case_instance_7):  #324 (line in Coconut source)
            return []  #324 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(LineJoinRound, _coconut.typing.cast(LineJoinRound, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #325 (line in Coconut source)
        if _coconut.is_instance(join, _coconut_case_instance_8):  #325 (line in Coconut source)
            return [(_coconut_op_U3c_U3c_U2d)(Stroke_linejoin_, "round"),]  #325 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(LineJoinBevel, _coconut.typing.cast(LineJoinBevel, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #326 (line in Coconut source)
        if _coconut.is_instance(join, _coconut_case_instance_9):  #326 (line in Coconut source)
            return [(_coconut_op_U3c_U3c_U2d)(Stroke_linejoin_, "bevel"),]  #326 (line in Coconut source)


        raise _coconut.NotImplementedError  #322 (line in Coconut source)
else:  #322 (line in Coconut source)
    @_coconut_match_params('1 join', {"join": 'LineJoin', "return": 'T.List[Attribute]'})  #322 (line in Coconut source)
    def _join(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #322 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #322 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #322 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #322 (line in Coconut source)
        if not _coconut_match_check_7:  #324 (line in Coconut source)
            if _coconut_match_args_len == 1:  #324 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0]  #324 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, LineJoinMiter):  #324 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_54, LineJoinMiter, 'LineJoinMiter', 0)  # type: _coconut_matched_fields  #324 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #324 (line in Coconut source)
                        if not _coconut_match_kwargs:  #324 (line in Coconut source)
                            _coconut_match_check_7 = True  #324 (line in Coconut source)
            if _coconut_match_check_7:  #324 (line in Coconut source)

                return []  #324 (line in Coconut source)

        if not _coconut_match_check_7:  #325 (line in Coconut source)
            if _coconut_match_args_len == 1:  #325 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0]  #325 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, LineJoinRound):  #325 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_temp_56, LineJoinRound, 'LineJoinRound', 0)  # type: _coconut_matched_fields  #325 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #325 (line in Coconut source)
                        if not _coconut_match_kwargs:  #325 (line in Coconut source)
                            _coconut_match_check_7 = True  #325 (line in Coconut source)
            if _coconut_match_check_7:  #325 (line in Coconut source)

                return [(_coconut_op_U3c_U3c_U2d)(Stroke_linejoin_, "round"),]  #325 (line in Coconut source)

        if not _coconut_match_check_7:  #326 (line in Coconut source)
            if _coconut_match_args_len == 1:  #326 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0]  #326 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_58, LineJoinBevel):  #326 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_58, LineJoinBevel, 'LineJoinBevel', 0)  # type: _coconut_matched_fields  #326 (line in Coconut source)
                    if _coconut_match_temp_59 is not None:  #326 (line in Coconut source)
                        if not _coconut_match_kwargs:  #326 (line in Coconut source)
                            _coconut_match_check_7 = True  #326 (line in Coconut source)
            if _coconut_match_check_7:  #326 (line in Coconut source)

                return [(_coconut_op_U3c_U3c_U2d)(Stroke_linejoin_, "bevel"),]  #326 (line in Coconut source)



        if _coconut_match_check_7 is False:  #322 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _join:', _coconut_match_args, _coconut_match_kwargs)  #322 (line in Coconut source)




def _line_attributes(key: str, style: Style) -> T.List[Attribute]:  #329 (line in Coconut source)
    width = _part(style, LineWidth, ((lambda _coconut_obj: _coconut_obj.getLineWidth) if TYPE_CHECKING else _coconut.operator.attrgetter("getLineWidth")), 0)  #330 (line in Coconut source)
    if not width:  #331 (line in Coconut source)
        return [(_coconut_op_U3c_U3c_U2d)(Stroke_, "none"),]  #332 (line in Coconut source)
    paint, alpha = _part(style, LineTexture, lambda x: _paint(key, x.getLineTexture), ("rgb(0,0,0)", 1))  #333 (line in Coconut source)
    lengths, offset = _part(style, Dashing, lambda x: (x.lengths, x.offset), ((), 0))  #334 (line in Coconut source)
    return [  #335 (line in Coconut source)
        *([(_coconut_op_U3c_U3c_U2d)(Stroke_, paint),] if paint != "rgb(0,0,0)" else []),  #336 (line in Coconut source)
        *_faded(alpha * _part(style, StrokeOpacity, ((lambda _coconut_obj: _coconut_obj.getStrokeOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getStrokeOpacity")), 1), Stroke_opacity_), (_coconut_op_U3c_U3c_U2d)(  #337 (line in Coconut source)
        Stroke_width_, _number(width)),  #338 (line in Coconut source)
        *_cap((view)(_lineCap, style)),  #339 (line in Coconut source)
        *_join((view)(_lineJoin, style)),  #340 (line in Coconut source)
        *_part(style, LineMiterLimit, lambda x: ([(_coconut_op_U3c_U3c_U2d)(  #341 (line in Coconut source)
            Stroke_miterlimit_, _number(x.getLineMiterLimit)),] if x.getLineMiterLimit != 10 else []), []),  #342 (line in Coconut source)
        *([(_coconut_op_U3c_U3c_U2d)(Stroke_dasharray_, _numbers(lengths)), (_coconut_op_U3c_U3c_U2d)(Stroke_dashoffset_, _number(offset))] if lengths else [])]  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line_attributes)  #329 (line in Coconut source)


if TYPE_CHECKING:  #348 (line in Coconut source)
    def _weight(weight: FontWeight) -> str:  #348 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #348 (line in Coconut source)
            if _coconut.isinstance(weight, _coconut.unhandled_data_type(FontWeightNormal, 0)[0] or FontWeightNormal) or _coconut.isinstance(weight, _coconut.unhandled_data_type(FontWeightBold, 0)[0] or FontWeightBold) or _coconut.isinstance(weight, _coconut.unhandled_data_type(FontWeightBolder, 0)[0] or FontWeightBolder) or _coconut.isinstance(weight, _coconut.unhandled_data_type(FontWeightLighter, 0)[0] or FontWeightLighter) or _coconut.isinstance(weight, _coconut.unhandled_data_type(FontWeightThin, 0)[0] or FontWeightThin) or _coconut.isinstance(weight, _coconut.unhandled_data_type(FontWeightUltraLight, 0)[0] or FontWeightUltraLight) or _coconut.isinstance(weight, _coconut.unhandled_data_type(FontWeightLight, 0)[0] or FontWeightLight) or _coconut.isinstance(weight, _coconut.unhandled_data_type(FontWeightMedium, 0)[0] or FontWeightMedium) or _coconut.isinstance(weight, _coconut.unhandled_data_type(FontWeightSemiBold, 0)[0] or FontWeightSemiBold) or _coconut.isinstance(weight, _coconut.unhandled_data_type(FontWeightUltraBold, 0)[0] or FontWeightUltraBold) or _coconut.isinstance(weight, _coconut.unhandled_data_type(FontWeightHeavy, 0)[0] or FontWeightHeavy):  #348 (line in Coconut source)
                pass  #348 (line in Coconut source)
            else:  #348 (line in Coconut source)
                _coconut.match_must_be_total(weight)  #348 (line in Coconut source)
        _coconut_case_fields_27 = _coconut_match_fields(None, FontWeightNormal, 'FontWeightNormal', 0)  # type: _coconut_matched_fields  #350 (line in Coconut source)
        _coconut_case_fields_28 = _coconut_match_fields(None, FontWeightBold, 'FontWeightBold', 0)  # type: _coconut_matched_fields  #351 (line in Coconut source)
        _coconut_case_fields_29 = _coconut_match_fields(None, FontWeightBolder, 'FontWeightBolder', 0)  # type: _coconut_matched_fields  #352 (line in Coconut source)
        _coconut_case_fields_30 = _coconut_match_fields(None, FontWeightLighter, 'FontWeightLighter', 0)  # type: _coconut_matched_fields  #353 (line in Coconut source)
        _coconut_case_fields_31 = _coconut_match_fields(None, FontWeightThin, 'FontWeightThin', 0)  # type: _coconut_matched_fields  #354 (line in Coconut source)
        _coconut_case_fields_32 = _coconut_match_fields(None, FontWeightUltraLight, 'FontWeightUltraLight', 0)  # type: _coconut_matched_fields  #355 (line in Coconut source)
        _coconut_case_fields_33 = _coconut_match_fields(None, FontWeightLight, 'FontWeightLight', 0)  # type: _coconut_matched_fields  #356 (line in Coconut source)
        _coconut_case_fields_34 = _coconut_match_fields(None, FontWeightMedium, 'FontWeightMedium', 0)  # type: _coconut_matched_fields  #357 (line in Coconut source)
        _coconut_case_fields_35 = _coconut_match_fields(None, FontWeightSemiBold, 'FontWeightSemiBold', 0)  # type: _coconut_matched_fields  #358 (line in Coconut source)
        _coconut_case_fields_36 = _coconut_match_fields(None, FontWeightUltraBold, 'FontWeightUltraBold', 0)  # type: _coconut_matched_fields  #359 (line in Coconut source)
        _coconut_case_fields_37 = _coconut_match_fields(None, FontWeightHeavy, 'FontWeightHeavy', 0)  # type: _coconut_matched_fields  #360 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(FontWeightNormal, _coconut.typing.cast(FontWeightNormal, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #350 (line in Coconut source)
        if _coconut.is_instance(weight, _coconut_case_instance_10):  #350 (line in Coconut source)
            return "normal"  #350 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(FontWeightBold, _coconut.typing.cast(FontWeightBold, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #351 (line in Coconut source)
        if _coconut.is_instance(weight, _coconut_case_instance_11):  #351 (line in Coconut source)
            return "bold"  #351 (line in Coconut source)
        _coconut_case_instance_12 = _coconut.instance_of(FontWeightBolder, _coconut.typing.cast(FontWeightBolder, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #352 (line in Coconut source)
        if _coconut.is_instance(weight, _coconut_case_instance_12):  #352 (line in Coconut source)
            return "bolder"  #352 (line in Coconut source)
        _coconut_case_instance_13 = _coconut.instance_of(FontWeightLighter, _coconut.typing.cast(FontWeightLighter, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #353 (line in Coconut source)
        if _coconut.is_instance(weight, _coconut_case_instance_13):  #353 (line in Coconut source)
            return "lighter"  #353 (line in Coconut source)
        _coconut_case_instance_14 = _coconut.instance_of(FontWeightThin, _coconut.typing.cast(FontWeightThin, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #354 (line in Coconut source)
        if _coconut.is_instance(weight, _coconut_case_instance_14):  #354 (line in Coconut source)
            return "100"  #354 (line in Coconut source)
        _coconut_case_instance_15 = _coconut.instance_of(FontWeightUltraLight, _coconut.typing.cast(FontWeightUltraLight, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #355 (line in Coconut source)
        if _coconut.is_instance(weight, _coconut_case_instance_15):  #355 (line in Coconut source)
            return "200"  #355 (line in Coconut source)
        _coconut_case_instance_16 = _coconut.instance_of(FontWeightLight, _coconut.typing.cast(FontWeightLight, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #356 (line in Coconut source)
        if _coconut.is_instance(weight, _coconut_case_instance_16):  #356 (line in Coconut source)
            return "300"  #356 (line in Coconut source)
        _coconut_case_instance_17 = _coconut.instance_of(FontWeightMedium, _coconut.typing.cast(FontWeightMedium, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #357 (line in Coconut source)
        if _coconut.is_instance(weight, _coconut_case_instance_17):  #357 (line in Coconut source)
            return "400"  #357 (line in Coconut source)
        _coconut_case_instance_18 = _coconut.instance_of(FontWeightSemiBold, _coconut.typing.cast(FontWeightSemiBold, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #358 (line in Coconut source)
        if _coconut.is_instance(weight, _coconut_case_instance_18):  #358 (line in Coconut source)
            return "600"  #358 (line in Coconut source)
        _coconut_case_instance_19 = _coconut.instance_of(FontWeightUltraBold, _coconut.typing.cast(FontWeightUltraBold, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #359 (line in Coconut source)
        if _coconut.is_instance(weight, _coconut_case_instance_19):  #359 (line in Coconut source)
            return "800"  #359 (line in Coconut source)
        _coconut_case_instance_20 = _coconut.instance_of(FontWeightHeavy, _coconut.typing.cast(FontWeightHeavy, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #360 (line in Coconut source)
        if _coconut.is_instance(weight, _coconut_case_instance_20):  #360 (line in Coconut source)
            return "900"  #360 (line in Coconut source)


        raise _coconut.NotImplementedError  #348 (line in Coconut source)
else:  #348 (line in Coconut source)
    @_coconut_match_params('1 weight', {"weight": 'FontWeight', "return": 'str'})  #348 (line in Coconut source)
    def _weight(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #348 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #348 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #348 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #348 (line in Coconut source)
        if not _coconut_match_check_8:  #350 (line in Coconut source)
            if _coconut_match_args_len == 1:  #350 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0]  #350 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, FontWeightNormal):  #350 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_fields(_coconut_match_temp_60, FontWeightNormal, 'FontWeightNormal', 0)  # type: _coconut_matched_fields  #350 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #350 (line in Coconut source)
                        if not _coconut_match_kwargs:  #350 (line in Coconut source)
                            _coconut_match_check_8 = True  #350 (line in Coconut source)
            if _coconut_match_check_8:  #350 (line in Coconut source)

                return "normal"  #350 (line in Coconut source)

        if not _coconut_match_check_8:  #351 (line in Coconut source)
            if _coconut_match_args_len == 1:  #351 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0]  #351 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_62, FontWeightBold):  #351 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_fields(_coconut_match_temp_62, FontWeightBold, 'FontWeightBold', 0)  # type: _coconut_matched_fields  #351 (line in Coconut source)
                    if _coconut_match_temp_63 is not None:  #351 (line in Coconut source)
                        if not _coconut_match_kwargs:  #351 (line in Coconut source)
                            _coconut_match_check_8 = True  #351 (line in Coconut source)
            if _coconut_match_check_8:  #351 (line in Coconut source)

                return "bold"  #351 (line in Coconut source)

        if not _coconut_match_check_8:  #352 (line in Coconut source)
            if _coconut_match_args_len == 1:  #352 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0]  #352 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_64, FontWeightBolder):  #352 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_fields(_coconut_match_temp_64, FontWeightBolder, 'FontWeightBolder', 0)  # type: _coconut_matched_fields  #352 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #352 (line in Coconut source)
                        if not _coconut_match_kwargs:  #352 (line in Coconut source)
                            _coconut_match_check_8 = True  #352 (line in Coconut source)
            if _coconut_match_check_8:  #352 (line in Coconut source)

                return "bolder"  #352 (line in Coconut source)

        if not _coconut_match_check_8:  #353 (line in Coconut source)
            if _coconut_match_args_len == 1:  #353 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0]  #353 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_66, FontWeightLighter):  #353 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_fields(_coconut_match_temp_66, FontWeightLighter, 'FontWeightLighter', 0)  # type: _coconut_matched_fields  #353 (line in Coconut source)
                    if _coconut_match_temp_67 is not None:  #353 (line in Coconut source)
                        if not _coconut_match_kwargs:  #353 (line in Coconut source)
                            _coconut_match_check_8 = True  #353 (line in Coconut source)
            if _coconut_match_check_8:  #353 (line in Coconut source)

                return "lighter"  #353 (line in Coconut source)

        if not _coconut_match_check_8:  #354 (line in Coconut source)
            if _coconut_match_args_len == 1:  #354 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[0]  #354 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_68, FontWeightThin):  #354 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_fields(_coconut_match_temp_68, FontWeightThin, 'FontWeightThin', 0)  # type: _coconut_matched_fields  #354 (line in Coconut source)
                    if _coconut_match_temp_69 is not None:  #354 (line in Coconut source)
                        if not _coconut_match_kwargs:  #354 (line in Coconut source)
                            _coconut_match_check_8 = True  #354 (line in Coconut source)
            if _coconut_match_check_8:  #354 (line in Coconut source)

                return "100"  #354 (line in Coconut source)

        if not _coconut_match_check_8:  #355 (line in Coconut source)
            if _coconut_match_args_len == 1:  #355 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0]  #355 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_70, FontWeightUltraLight):  #355 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_fields(_coconut_match_temp_70, FontWeightUltraLight, 'FontWeightUltraLight', 0)  # type: _coconut_matched_fields  #355 (line in Coconut source)
                    if _coconut_match_temp_71 is not None:  #355 (line in Coconut source)
                        if not _coconut_match_kwargs:  #355 (line in Coconut source)
                            _coconut_match_check_8 = True  #355 (line in Coconut source)
            if _coconut_match_check_8:  #355 (line in Coconut source)

                return "200"  #355 (line in Coconut source)

        if not _coconut_match_check_8:  #356 (line in Coconut source)
            if _coconut_match_args_len == 1:  #356 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[0]  #356 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_72, FontWeightLight):  #356 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_fields(_coconut_match_temp_72, FontWeightLight, 'FontWeightLight', 0)  # type: _coconut_matched_fields  #356 (line in Coconut source)
                    if _coconut_match_temp_73 is not None:  #356 (line in Coconut source)
                        if not _coconut_match_kwargs:  #356 (line in Coconut source)
                            _coconut_match_check_8 = True  #356 (line in Coconut source)
            if _coconut_match_check_8:  #356 (line in Coconut source)

                return "300"  #356 (line in Coconut source)

        if not _coconut_match_check_8:  #357 (line in Coconut source)
            if _coconut_match_args_len == 1:  #357 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[0]  #357 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_74, FontWeightMedium):  #357 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_fields(_coconut_match_temp_74, FontWeightMedium, 'FontWeightMedium', 0)  # type: _coconut_matched_fields  #357 (line in Coconut source)
                    if _coconut_match_temp_75 is not None:  #357 (line in Coconut source)
                        if not _coconut_match_kwargs:  #357 (line in Coconut source)
                            _coconut_match_check_8 = True  #357 (line in Coconut source)
            if _coconut_match_check_8:  #357 (line in Coconut source)

                return "400"  #357 (line in Coconut source)

        if not _coconut_match_check_8:  #358 (line in Coconut source)
            if _coconut_match_args_len == 1:  #358 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0]  #358 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_76, FontWeightSemiBold):  #358 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_fields(_coconut_match_temp_76, FontWeightSemiBold, 'FontWeightSemiBold', 0)  # type: _coconut_matched_fields  #358 (line in Coconut source)
                    if _coconut_match_temp_77 is not None:  #358 (line in Coconut source)
                        if not _coconut_match_kwargs:  #358 (line in Coconut source)
                            _coconut_match_check_8 = True  #358 (line in Coconut source)
            if _coconut_match_check_8:  #358 (line in Coconut source)

                return "600"  #358 (line in Coconut source)

        if not _coconut_match_check_8:  #359 (line in Coconut source)
            if _coconut_match_args_len == 1:  #359 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[0]  #359 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_78, FontWeightUltraBold):  #359 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_fields(_coconut_match_temp_78, FontWeightUltraBold, 'FontWeightUltraBold', 0)  # type: _coconut_matched_fields  #359 (line in Coconut source)
                    if _coconut_match_temp_79 is not None:  #359 (line in Coconut source)
                        if not _coconut_match_kwargs:  #359 (line in Coconut source)
                            _coconut_match_check_8 = True  #359 (line in Coconut source)
            if _coconut_match_check_8:  #359 (line in Coconut source)

                return "800"  #359 (line in Coconut source)

        if not _coconut_match_check_8:  #360 (line in Coconut source)
            if _coconut_match_args_len == 1:  #360 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[0]  #360 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_80, FontWeightHeavy):  #360 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_fields(_coconut_match_temp_80, FontWeightHeavy, 'FontWeightHeavy', 0)  # type: _coconut_matched_fields  #360 (line in Coconut source)
                    if _coconut_match_temp_81 is not None:  #360 (line in Coconut source)
                        if not _coconut_match_kwargs:  #360 (line in Coconut source)
                            _coconut_match_check_8 = True  #360 (line in Coconut source)
            if _coconut_match_check_8:  #360 (line in Coconut source)

                return "900"  #360 (line in Coconut source)



        if _coconut_match_check_8 is False:  #348 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _weight:', _coconut_match_args, _coconut_match_kwargs)  #348 (line in Coconut source)




def _font_attributes(style: Style) -> T.List[Attribute]:  #363 (line in Coconut source)
    slant, weight = (view)(_fontSlant, style), (view)(_fontWeight, style)  #364 (line in Coconut source)
    return [(_coconut_op_U3c_U3c_U2d)(  #365 (line in Coconut source)
        Font_size_, _part(style, FontSize, _coconut_base_compose(getFontSize, (_number, 0, False)), "1") + "px"),  #366 (line in Coconut source)
        *([(_coconut_op_U3c_U3c_U2d)(Font_style_, "italic"),] if (isinstance)(slant, FontSlantItalic) else []),  #367 (line in Coconut source)
        *([(_coconut_op_U3c_U3c_U2d)(Font_style_, "oblique"),] if (isinstance)(slant, FontSlantOblique) else []),  #368 (line in Coconut source)
        *([] if (isinstance)(weight, FontWeightNormal) else [(_coconut_op_U3c_U3c_U2d)(Font_weight_, _weight(weight)),]),  #369 (line in Coconut source)
        *_part(style, Font, lambda x: [(_coconut_op_U3c_U3c_U2d)(Font_family_, x.getFont),], [])]  #370 (line in Coconut source)


# what's drawn, with ids that nothing else has:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_font_attributes)  #363 (line in Coconut source)


if TYPE_CHECKING:  #377 (line in Coconut source)
    _Rendered = _coconut.TypeAliasType("_Rendered", '(_coconut.typing.Tuple[int, Element])')  # type: _coconut.typing.TypeAlias  #377 (line in Coconut source)
else:  #377 (line in Coconut source)
    _Rendered = _coconut_type_alias('_Rendered', '(_coconut.typing.Tuple[int, Element])', _coconut.globals())  #377 (line in Coconut source)



def _clipped(prefix: str, style: Style, used: int, element: Element) -> _Rendered:  #380 (line in Coconut source)
    def clip(state: _Rendered, path: Path) -> _Rendered:  #381 (line in Coconut source)
        count_, x = state  #382 (line in Coconut source)
        key = f"{prefix}myClip{count_ + 1}"  #383 (line in Coconut source)
        return (count_ + 1, ((_coconut_op_U3c_U3e)(  #384 (line in Coconut source)
            defs_([], clipPath_([(_coconut_op_U3c_U3c_U2d)(Id_, key),], path_([(_coconut_op_U3c_U3c_U2d)(D_, _path_text(path)),]))),  #385 (line in Coconut source)
            g_([(_coconut_op_U3c_U3c_U2d)(Clip_path_, f"url(#{key})"),], x))))  #386 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(clip, None, lambda: {"_Rendered": lambda: _Rendered, "Path": lambda: Path})  #381 (line in Coconut source)


    return reduce(clip, reversed(_part(style, Clip, ((lambda _coconut_obj: _coconut_obj.paths) if TYPE_CHECKING else _coconut.operator.attrgetter("paths")), ())), (used, element))  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clipped)  #380 (line in Coconut source)


@_coconut_tco  #392 (line in Coconut source)
def _defined(*gradients: Element) -> Element:  #392 (line in Coconut source)
    there = [x for x in gradients if x is not mempty]  #393 (line in Coconut source)
    if there:  #394 (line in Coconut source)
        return _coconut_tail_call_of(defs_)([], *there)  #394 (line in Coconut source)
    return _coconut_tail_call_of(toElement)("")  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_defined)  #392 (line in Coconut source)


if TYPE_CHECKING:  #397 (line in Coconut source)
    @_coconut_tco  #397 (line in Coconut source)
    def _drawn_prim(prefix: str, style: Style, used: int, prim: T.Any) -> _Rendered:  #397 (line in Coconut source)

        _coconut_case_fields_38 = _coconut_match_fields(None, Path, 'Path', 1)  # type: _coconut_matched_fields  #399 (line in Coconut source)
        _coconut_case_fields_39 = _coconut_match_fields(None, Text, 'Text', 3)  # type: _coconut_matched_fields  #414 (line in Coconut source)
        _coconut_case_fields_40 = _coconut_match_fields(None, DImage, 'DImage', 4)  # type: _coconut_matched_fields  #430 (line in Coconut source)
        if _coconut.isinstance(prim, Path) and _coconut.bool():  #399 (line in Coconut source)
            _coconut_case_item_10 = _coconut.fields_of(Path)(prim)[0]  #399 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_10, (_coconut.str, _coconut.bytes))  #399 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_10) == 0  #399 (line in Coconut source)
            return (used, toElement(""))  #399 (line in Coconut source)
        _coconut_case_instance_21 = _coconut.instance_of(Path, _coconut.typing.cast(Path, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #400 (line in Coconut source)
        if _coconut.is_instance(prim, _coconut_case_instance_21):  #400 (line in Coconut source)
            path = prim  #400 (line in Coconut source)
            _coconut_case_fill_id_0, line_id = f"{prefix}gradient{used + 1}", f"{prefix}gradient{used + 2}"  #401 (line in Coconut source)
# only loops have an inside
            _coconut_case_fill_0 = _part(style, FillTexture, getFillTexture, None) if all(map(isLoop, path.trails)) else None  #403 (line in Coconut source)
            line = _part(style, LineTexture, ((lambda _coconut_obj: _coconut_obj.getLineTexture) if TYPE_CHECKING else _coconut.operator.attrgetter("getLineTexture")), None)  #404 (line in Coconut source)
            _coconut_case_element_0 = path_([(_coconut_op_U3c_U3c_U2d)(  #405 (line in Coconut source)
                D_, _path_text(path)),  #406 (line in Coconut source)
                *([(_coconut_op_U3c_U3c_U2d)(Fill_, "none"),] if _coconut_case_fill_0 is None else _fill_attributes(_coconut_case_fill_id_0, style, _coconut_case_fill_0)), *([(_coconut_op_U3c_U3c_U2d)(  #407 (line in Coconut source)
                Fill_rule_, "evenodd"),] if (isinstance)((view)(_fillRule, style), EvenOdd) else []),  #408 (line in Coconut source)
                *_line_attributes(line_id, style),  #409 (line in Coconut source)
                *_faded(_part(style, Opacity, ((lambda _coconut_obj: _coconut_obj.getOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getOpacity")), 1), Opacity_)])  #410 (line in Coconut source)
            _coconut_case_after_0, _coconut_case_clipped_element_0 = _clipped(prefix, style, used + 2, _coconut_case_element_0)  #412 (line in Coconut source)
            return (_coconut_case_after_0, (_coconut_op_U3c_U3e)(_defined(_gradient(_coconut_case_fill_id_0, _coconut_case_fill_0), _gradient(line_id, line)), _coconut_case_clipped_element_0))  #413 (line in Coconut source)
        if _coconut.isinstance(prim, Text):  #414 (line in Coconut source)
            _coconut_case_t_2 = _coconut.fields_of(Text)(prim)[0]  #414 (line in Coconut source)
            alignment = _coconut.fields_of(Text)(prim)[1]  #414 (line in Coconut source)
            s = _coconut.fields_of(Text)(prim)[2]  #414 (line in Coconut source)
            _coconut_case_fill_id_1 = f"{prefix}gradient{used + 1}"  #415 (line in Coconut source)
            upright = _coconut_case_t_2.__mappend__(reflectionY)  #416 (line in Coconut source)
            _coconut_case_fill_1 = _part(style, FillTexture, _coconut_base_compose(getFillTexture, (_coconut.operator.methodcaller("__transform__", inv(upright)), 0, False)), None)  #417 (line in Coconut source)
            across, down = _text_alignment(alignment)  #418 (line in Coconut source)
            _coconut_case_element_1 = text_([(_coconut_op_U3c_U3c_U2d)(  #419 (line in Coconut source)
                Transform_, _matrix(upright)),  #420 (line in Coconut source)
                *([(_coconut_op_U3c_U3c_U2d)(Dominant_baseline_, down),] if down != "alphabetic" else []),  #421 (line in Coconut source)
                *([(_coconut_op_U3c_U3c_U2d)(Text_anchor_, across),] if across != "start" else []), (_coconut_op_U3c_U3c_U2d)(  #422 (line in Coconut source)
                Stroke_, "none"),  #423 (line in Coconut source)
                *([] if _coconut_case_fill_1 is None else _fill_attributes(_coconut_case_fill_id_1, style, _coconut_case_fill_1)),  #424 (line in Coconut source)
                *_font_attributes(style),  #425 (line in Coconut source)
                *_faded(_part(style, Opacity, ((lambda _coconut_obj: _coconut_obj.getOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getOpacity")), 1), Opacity_)]  #426 (line in Coconut source)
                , s)  #427 (line in Coconut source)
            _coconut_case_after_1, _coconut_case_clipped_element_1 = _clipped(prefix, style, used + 1, _coconut_case_element_1)  #428 (line in Coconut source)
            return (_coconut_case_after_1, (_coconut_op_U3c_U3e)(_defined(_gradient(_coconut_case_fill_id_1, _coconut_case_fill_1)), _coconut_case_clipped_element_1))  #429 (line in Coconut source)
        if _coconut.isinstance(prim, DImage):  #430 (line in Coconut source)
            contents = _coconut.fields_of(DImage)(prim)[0]  #430 (line in Coconut source)
            w = _coconut.fields_of(DImage)(prim)[1]  #430 (line in Coconut source)
            h = _coconut.fields_of(DImage)(prim)[2]  #430 (line in Coconut source)
            _coconut_case_t_3 = _coconut.fields_of(DImage)(prim)[3]  #430 (line in Coconut source)
            return _clipped(prefix, style, used, image_([(_coconut_op_U3c_U3c_U2d)(  #430 (line in Coconut source)
                Transform_, _matrix(_coconut_case_t_3.__mappend__(reflectionY).__mappend__(Transformation(1, 0, 0, 1, -w / 2, -h / 2)))), (_coconut_op_U3c_U3c_U2d)(  #431 (line in Coconut source)
                Width_, w), (_coconut_op_U3c_U3c_U2d)(  #432 (line in Coconut source)
                Height_, h), (_coconut_op_U3c_U3c_U2d)(  #433 (line in Coconut source)
                XlinkHref_, _image_link(contents)),  #434 (line in Coconut source)
                *_faded(_part(style, Opacity, ((lambda _coconut_obj: _coconut_obj.getOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getOpacity")), 1), Opacity_)]))  #435 (line in Coconut source)
        _coconut_case_instance_22 = _coconut.instance_of(Element, _coconut.typing.cast(Element, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #437 (line in Coconut source)
        if _coconut.is_instance(prim, _coconut_case_instance_22):  #437 (line in Coconut source)
            _coconut_case_element_2 = prim  #437 (line in Coconut source)
            return _clipped(prefix, style, used, _coconut_case_element_2)  #437 (line in Coconut source)
        _coconut_case_x_2 = prim  #438 (line in Coconut source)
        if (defines)(_coconut_case_x_2, "__render__"):  #438 (line in Coconut source)
            return _drawn_prim(prefix, style, used, method(_coconut_case_x_2, "__render__")(SVG()))  #439 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #440 (line in Coconut source)
        return noInstance("Renderable", _coconut_case_x_3)  #440 (line in Coconut source)


else:  #397 (line in Coconut source)
    @_coconut_tco  #397 (line in Coconut source)
    @_coconut_match_params('4 prefix, style, used, prim', {"prefix": 'str', "style": 'Style', "used": 'int', "prim": 'T.Any', "return": '_Rendered'})  #398 (line in Coconut source)
    def _drawn_prim(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #397 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #397 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #397 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #397 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #397 (line in Coconut source)
        if not _coconut_match_check_9:  #399 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("used" not in _coconut_match_kwargs):  #399 (line in Coconut source)
                _coconut_match_set_name_used = _coconut_match_args[2]  #399 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[3]  #399 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_82, Path):  #399 (line in Coconut source)
                    _coconut_match_temp_83 = _coconut_match_fields(_coconut_match_temp_82, Path, 'Path', 1)  # type: _coconut_matched_fields  #399 (line in Coconut source)
                    if _coconut_match_temp_83 is not None:  #399 (line in Coconut source)
                        _coconut_match_temp_84 = _coconut_match_temp_83[0]  #399 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_84, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_84, _coconut.list) or _coconut.isinstance(_coconut_match_temp_84, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_84) == 0):  #399 (line in Coconut source)
                            if not _coconut_match_kwargs:  #399 (line in Coconut source)
                                _coconut_match_check_9 = True  #399 (line in Coconut source)
            if _coconut_match_check_9:  #399 (line in Coconut source)
                used = _coconut_match_set_name_used  #399 (line in Coconut source)
                if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_84, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_84, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_84, _coconut.str_like_types)):  #399 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _drawn_prim:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #399 (line in Coconut source)

                return (used, toElement(""))  #399 (line in Coconut source)

        if not _coconut_match_check_9:  #400 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #400 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("prefix" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("used" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("path" in _coconut_match_kwargs)):  #400 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("prefix")  #400 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("style")  #400 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("used")  #400 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("path")  #400 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_88, Path):  #400 (line in Coconut source)
                    _coconut_match_set_name_prefix = _coconut_match_temp_85  #400 (line in Coconut source)
                    _coconut_match_set_name_style = _coconut_match_temp_86  #400 (line in Coconut source)
                    _coconut_match_set_name_used = _coconut_match_temp_87  #400 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_88  #400 (line in Coconut source)
                    if not _coconut_match_kwargs:  #400 (line in Coconut source)
                        _coconut_match_check_9 = True  #400 (line in Coconut source)
            if _coconut_match_check_9:  #400 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #400 (line in Coconut source)
                style = _coconut_match_set_name_style  #400 (line in Coconut source)
                used = _coconut_match_set_name_used  #400 (line in Coconut source)
                path = _coconut_match_set_name_path  #400 (line in Coconut source)

                fill_id, line_id = f"{prefix}gradient{used + 1}", f"{prefix}gradient{used + 2}"  #401 (line in Coconut source)

                fill = _part(style, FillTexture, getFillTexture, None) if all(map(isLoop, path.trails)) else None  #403 (line in Coconut source)
                line = _part(style, LineTexture, ((lambda _coconut_obj: _coconut_obj.getLineTexture) if TYPE_CHECKING else _coconut.operator.attrgetter("getLineTexture")), None)  #404 (line in Coconut source)
                element = path_([(_coconut_op_U3c_U3c_U2d)(  #405 (line in Coconut source)
                    D_, _path_text(path)),  #406 (line in Coconut source)
                    *([(_coconut_op_U3c_U3c_U2d)(Fill_, "none"),] if fill is None else _fill_attributes(fill_id, style, fill)),  #407 (line in Coconut source)
                    *([(_coconut_op_U3c_U3c_U2d)(Fill_rule_, "evenodd"),] if (isinstance)((view)(_fillRule, style), EvenOdd) else []),  #408 (line in Coconut source)
                    *_line_attributes(line_id, style),  #409 (line in Coconut source)
                    *_faded(_part(style, Opacity, ((lambda _coconut_obj: _coconut_obj.getOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getOpacity")), 1), Opacity_)])  #410 (line in Coconut source)
                after, clipped_element = _clipped(prefix, style, used + 2, element)  #412 (line in Coconut source)
                return (after, (_coconut_op_U3c_U3e)(_defined(_gradient(fill_id, fill), _gradient(line_id, line)), clipped_element))  #413 (line in Coconut source)

        if not _coconut_match_check_9:  #414 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #414 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("prefix" not in _coconut_match_kwargs) and ("style" not in _coconut_match_kwargs) and ("used" not in _coconut_match_kwargs):  #414 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_match_args[0]  #414 (line in Coconut source)
                _coconut_match_set_name_style = _coconut_match_args[1]  #414 (line in Coconut source)
                _coconut_match_set_name_used = _coconut_match_args[2]  #414 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[3]  #414 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_89, Text):  #414 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_match_fields(_coconut_match_temp_89, Text, 'Text', 3)  # type: _coconut_matched_fields  #414 (line in Coconut source)
                    if _coconut_match_temp_90 is not None:  #414 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_90[0]  #414 (line in Coconut source)
                        _coconut_match_set_name_alignment = _coconut_match_temp_90[1]  #414 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_90[2]  #414 (line in Coconut source)
                        if not _coconut_match_kwargs:  #414 (line in Coconut source)
                            _coconut_match_check_9 = True  #414 (line in Coconut source)
            if _coconut_match_check_9:  #414 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #414 (line in Coconut source)
                style = _coconut_match_set_name_style  #414 (line in Coconut source)
                used = _coconut_match_set_name_used  #414 (line in Coconut source)
                t = _coconut_match_set_name_t  #414 (line in Coconut source)
                alignment = _coconut_match_set_name_alignment  #414 (line in Coconut source)
                s = _coconut_match_set_name_s  #414 (line in Coconut source)

                fill_id = f"{prefix}gradient{used + 1}"  #415 (line in Coconut source)
                upright = t.__mappend__(reflectionY)  #416 (line in Coconut source)
                fill = _part(style, FillTexture, _coconut_base_compose(getFillTexture, (_coconut.operator.methodcaller("__transform__", inv(upright)), 0, False)), None)  #417 (line in Coconut source)
                across, down = _text_alignment(alignment)  #418 (line in Coconut source)
                element = text_([(_coconut_op_U3c_U3c_U2d)(  #419 (line in Coconut source)
                    Transform_, _matrix(upright)),  #420 (line in Coconut source)
                    *([(_coconut_op_U3c_U3c_U2d)(Dominant_baseline_, down),] if down != "alphabetic" else []),  #421 (line in Coconut source)
                    *([(_coconut_op_U3c_U3c_U2d)(Text_anchor_, across),] if across != "start" else []), (_coconut_op_U3c_U3c_U2d)(  #422 (line in Coconut source)
                    Stroke_, "none"),  #423 (line in Coconut source)
                    *([] if fill is None else _fill_attributes(fill_id, style, fill)),  #424 (line in Coconut source)
                    *_font_attributes(style),  #425 (line in Coconut source)
                    *_faded(_part(style, Opacity, ((lambda _coconut_obj: _coconut_obj.getOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getOpacity")), 1), Opacity_)]  #426 (line in Coconut source)
                    , s)  #427 (line in Coconut source)
                after, clipped_element = _clipped(prefix, style, used + 1, element)  #428 (line in Coconut source)
                return (after, (_coconut_op_U3c_U3e)(_defined(_gradient(fill_id, fill)), clipped_element))  #429 (line in Coconut source)

        if not _coconut_match_check_9:  #430 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #430 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("prefix" not in _coconut_match_kwargs) and ("style" not in _coconut_match_kwargs) and ("used" not in _coconut_match_kwargs):  #430 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_match_args[0]  #430 (line in Coconut source)
                _coconut_match_set_name_style = _coconut_match_args[1]  #430 (line in Coconut source)
                _coconut_match_set_name_used = _coconut_match_args[2]  #430 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[3]  #430 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_91, DImage):  #430 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_fields(_coconut_match_temp_91, DImage, 'DImage', 4)  # type: _coconut_matched_fields  #430 (line in Coconut source)
                    if _coconut_match_temp_92 is not None:  #430 (line in Coconut source)
                        _coconut_match_set_name_contents = _coconut_match_temp_92[0]  #430 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_92[1]  #430 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_92[2]  #430 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_92[3]  #430 (line in Coconut source)
                        if not _coconut_match_kwargs:  #430 (line in Coconut source)
                            _coconut_match_check_9 = True  #430 (line in Coconut source)
            if _coconut_match_check_9:  #430 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #430 (line in Coconut source)
                style = _coconut_match_set_name_style  #430 (line in Coconut source)
                used = _coconut_match_set_name_used  #430 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #430 (line in Coconut source)
                w = _coconut_match_set_name_w  #430 (line in Coconut source)
                h = _coconut_match_set_name_h  #430 (line in Coconut source)
                t = _coconut_match_set_name_t  #430 (line in Coconut source)

                return _coconut_tail_call_of(_clipped)(prefix, style, used, image_([(_coconut_op_U3c_U3c_U2d)(  #430 (line in Coconut source)
                    Transform_, _matrix(t.__mappend__(reflectionY).__mappend__(Transformation(1, 0, 0, 1, -w / 2, -h / 2)))), (_coconut_op_U3c_U3c_U2d)(  #431 (line in Coconut source)
                    Width_, w), (_coconut_op_U3c_U3c_U2d)(  #432 (line in Coconut source)
                    Height_, h), (_coconut_op_U3c_U3c_U2d)(  #433 (line in Coconut source)
                    XlinkHref_, _image_link(contents)),  #434 (line in Coconut source)
                    *_faded(_part(style, Opacity, ((lambda _coconut_obj: _coconut_obj.getOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getOpacity")), 1), Opacity_)]))  #435 (line in Coconut source)

        if not _coconut_match_check_9:  #437 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #437 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("prefix" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("used" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("element" in _coconut_match_kwargs)):  #437 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("prefix")  #437 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("style")  #437 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("used")  #437 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("element")  #437 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_match_temp_93  #437 (line in Coconut source)
                _coconut_match_set_name_style = _coconut_match_temp_94  #437 (line in Coconut source)
                _coconut_match_set_name_used = _coconut_match_temp_95  #437 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_96, Element):  #437 (line in Coconut source)
                    _coconut_match_set_name_element = _coconut_match_temp_96  #437 (line in Coconut source)
                    if not _coconut_match_kwargs:  #437 (line in Coconut source)
                        _coconut_match_check_9 = True  #437 (line in Coconut source)
            if _coconut_match_check_9:  #437 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #437 (line in Coconut source)
                style = _coconut_match_set_name_style  #437 (line in Coconut source)
                used = _coconut_match_set_name_used  #437 (line in Coconut source)
                element = _coconut_match_set_name_element  #437 (line in Coconut source)

                return _coconut_tail_call_of(_clipped)(prefix, style, used, element)  #437 (line in Coconut source)

        if not _coconut_match_check_9:  #438 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #438 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("prefix" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("used" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #438 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("prefix")  #438 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("style")  #438 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("used")  #438 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #438 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_match_temp_97  #438 (line in Coconut source)
                _coconut_match_set_name_style = _coconut_match_temp_98  #438 (line in Coconut source)
                _coconut_match_set_name_used = _coconut_match_temp_99  #438 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_100  #438 (line in Coconut source)
                if not _coconut_match_kwargs:  #438 (line in Coconut source)
                    _coconut_match_check_9 = True  #438 (line in Coconut source)
            if _coconut_match_check_9:  #438 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #438 (line in Coconut source)
                style = _coconut_match_set_name_style  #438 (line in Coconut source)
                used = _coconut_match_set_name_used  #438 (line in Coconut source)
                x = _coconut_match_set_name_x  #438 (line in Coconut source)
                if (defines)(x, "__render__"):  #438 (line in Coconut source)

                    return _coconut_tail_call_of(_drawn_prim)(prefix, style, used, method(x, "__render__")(SVG()))  #439 (line in Coconut source)
                else:  #438 (line in Coconut source)
                    _coconut_match_check_9 = False  #438 (line in Coconut source)

        if not _coconut_match_check_9:  #440 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #440 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #440 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #440 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_101  #440 (line in Coconut source)
                if not _coconut_match_kwargs:  #440 (line in Coconut source)
                    _coconut_match_check_9 = True  #440 (line in Coconut source)
            if _coconut_match_check_9:  #440 (line in Coconut source)
                x = _coconut_match_set_name_x  #440 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Renderable", x)  #440 (line in Coconut source)



        if _coconut_match_check_9 is False:  #397 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _drawn_prim:', _coconut_match_args, _coconut_match_kwargs)  #397 (line in Coconut source)




if TYPE_CHECKING:  #443 (line in Coconut source)
    def _text_alignment(alignment: T.Any) -> (_coconut.typing.Tuple[str, str]):  #443 (line in Coconut source)
        """The attributes for where text is around its origin, which only have three choices."""  #443 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_6() -> None:  #443 (line in Coconut source)
            if _coconut.isinstance(alignment, _coconut.unhandled_data_type(BaselineText, 0)[0] or BaselineText) or _coconut.isinstance(alignment, _coconut.unhandled_data_type(BoxAlignedText, 2)[0] or BoxAlignedText):  #443 (line in Coconut source)
                pass  #443 (line in Coconut source)
            else:  #443 (line in Coconut source)
                _coconut.match_must_be_total(alignment)  #443 (line in Coconut source)
        _coconut_case_fields_41 = _coconut_match_fields(None, BaselineText, 'BaselineText', 0)  # type: _coconut_matched_fields  #446 (line in Coconut source)
        _coconut_case_fields_42 = _coconut_match_fields(None, BoxAlignedText, 'BoxAlignedText', 2)  # type: _coconut_matched_fields  #447 (line in Coconut source)
        _coconut_case_instance_23 = _coconut.instance_of(BaselineText, _coconut.typing.cast(BaselineText, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #446 (line in Coconut source)
        if _coconut.is_instance(alignment, _coconut_case_instance_23):  #446 (line in Coconut source)
            return ("start", "alphabetic")  #446 (line in Coconut source)
        if _coconut.isinstance(alignment, BoxAlignedText):  #447 (line in Coconut source)
            x = _coconut.fields_of(BoxAlignedText)(alignment)[0]  #447 (line in Coconut source)
            y = _coconut.fields_of(BoxAlignedText)(alignment)[1]  #447 (line in Coconut source)
            return ("start" if x <= 0.25 else "end" if x >= 0.75 else "middle",  #448 (line in Coconut source)
                "text-after-edge" if y <= 0.25 else "text-before-edge" if y >= 0.75 else "middle")  #449 (line in Coconut source)


        raise _coconut.NotImplementedError  #443 (line in Coconut source)
else:  #443 (line in Coconut source)
    @_coconut_match_params('1 alignment', {"alignment": 'T.Any', "return": '(_coconut.typing.Tuple[str, str])'})  #443 (line in Coconut source)
    def _text_alignment(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #443 (line in Coconut source)
        """The attributes for where text is around its origin, which only have three choices."""  #443 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #443 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #443 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #443 (line in Coconut source)
        if not _coconut_match_check_10:  #446 (line in Coconut source)
            if _coconut_match_args_len == 1:  #446 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[0]  #446 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_102, BaselineText):  #446 (line in Coconut source)
                    _coconut_match_temp_103 = _coconut_match_fields(_coconut_match_temp_102, BaselineText, 'BaselineText', 0)  # type: _coconut_matched_fields  #446 (line in Coconut source)
                    if _coconut_match_temp_103 is not None:  #446 (line in Coconut source)
                        if not _coconut_match_kwargs:  #446 (line in Coconut source)
                            _coconut_match_check_10 = True  #446 (line in Coconut source)
            if _coconut_match_check_10:  #446 (line in Coconut source)

                return ("start", "alphabetic")  #446 (line in Coconut source)

        if not _coconut_match_check_10:  #447 (line in Coconut source)
            if _coconut_match_args_len == 1:  #447 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[0]  #447 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_104, BoxAlignedText):  #447 (line in Coconut source)
                    _coconut_match_temp_105 = _coconut_match_fields(_coconut_match_temp_104, BoxAlignedText, 'BoxAlignedText', 2)  # type: _coconut_matched_fields  #447 (line in Coconut source)
                    if _coconut_match_temp_105 is not None:  #447 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_105[0]  #447 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_105[1]  #447 (line in Coconut source)
                        if not _coconut_match_kwargs:  #447 (line in Coconut source)
                            _coconut_match_check_10 = True  #447 (line in Coconut source)
            if _coconut_match_check_10:  #447 (line in Coconut source)
                x = _coconut_match_set_name_x  #447 (line in Coconut source)
                y = _coconut_match_set_name_y  #447 (line in Coconut source)

                return ("start" if x <= 0.25 else "end" if x >= 0.75 else "middle",  #448 (line in Coconut source)
                    "text-after-edge" if y <= 0.25 else "text-before-edge" if y >= 0.75 else "middle")  #449 (line in Coconut source)



        if _coconut_match_check_10 is False:  #443 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _text_alignment:', _coconut_match_args, _coconut_match_kwargs)  #443 (line in Coconut source)




if TYPE_CHECKING:  #453 (line in Coconut source)
    @_coconut_tco  #453 (line in Coconut source)
    def _image_link(contents: ImageData) -> str:  #453 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_7() -> None:  #453 (line in Coconut source)
            if _coconut.isinstance(contents, _coconut.unhandled_data_type(ImageRaster, 2)[0] or ImageRaster) or _coconut.isinstance(contents, _coconut.unhandled_data_type(ImageRef, 1)[0] or ImageRef) or _coconut.isinstance(contents, _coconut.unhandled_data_type(ImageNative, 1)[0] or ImageNative):  #453 (line in Coconut source)
                pass  #453 (line in Coconut source)
            else:  #453 (line in Coconut source)
                _coconut.match_must_be_total(contents)  #453 (line in Coconut source)
        _coconut_case_fields_43 = _coconut_match_fields(None, ImageRaster, 'ImageRaster', 2)  # type: _coconut_matched_fields  #455 (line in Coconut source)
        _coconut_case_fields_44 = _coconut_match_fields(None, ImageRef, 'ImageRef', 1)  # type: _coconut_matched_fields  #456 (line in Coconut source)
        _coconut_case_fields_45 = _coconut_match_fields(None, ImageNative, 'ImageNative', 1)  # type: _coconut_matched_fields  #457 (line in Coconut source)
        if _coconut.isinstance(contents, ImageRaster):  #455 (line in Coconut source)
            _coconut_case_contents_0 = _coconut.fields_of(ImageRaster)(contents)[0]  #455 (line in Coconut source)
            mime = _coconut.fields_of(ImageRaster)(contents)[1]  #455 (line in Coconut source)
            return dataUri(mime, _coconut_case_contents_0)  #455 (line in Coconut source)
        if _coconut.isinstance(contents, ImageRef):  #456 (line in Coconut source)
            path = _coconut.fields_of(ImageRef)(contents)[0]  #456 (line in Coconut source)
            return path  #456 (line in Coconut source)
        if _coconut.isinstance(contents, ImageNative):  #457 (line in Coconut source)
            x = _coconut.fields_of(ImageNative)(contents)[0]  #457 (line in Coconut source)
            return str(x)  #457 (line in Coconut source)


        raise _coconut.NotImplementedError  #453 (line in Coconut source)
else:  #453 (line in Coconut source)
    @_coconut_tco  #453 (line in Coconut source)
    @_coconut_match_params('1 contents', {"contents": 'ImageData', "return": 'str'})  #454 (line in Coconut source)
    def _image_link(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #453 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #453 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #453 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #453 (line in Coconut source)
        if not _coconut_match_check_11:  #455 (line in Coconut source)
            if _coconut_match_args_len == 1:  #455 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[0]  #455 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_106, ImageRaster):  #455 (line in Coconut source)
                    _coconut_match_temp_107 = _coconut_match_fields(_coconut_match_temp_106, ImageRaster, 'ImageRaster', 2)  # type: _coconut_matched_fields  #455 (line in Coconut source)
                    if _coconut_match_temp_107 is not None:  #455 (line in Coconut source)
                        _coconut_match_set_name_contents = _coconut_match_temp_107[0]  #455 (line in Coconut source)
                        _coconut_match_set_name_mime = _coconut_match_temp_107[1]  #455 (line in Coconut source)
                        if not _coconut_match_kwargs:  #455 (line in Coconut source)
                            _coconut_match_check_11 = True  #455 (line in Coconut source)
            if _coconut_match_check_11:  #455 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #455 (line in Coconut source)
                mime = _coconut_match_set_name_mime  #455 (line in Coconut source)

                return _coconut_tail_call_of(dataUri)(mime, contents)  #455 (line in Coconut source)

        if not _coconut_match_check_11:  #456 (line in Coconut source)
            if _coconut_match_args_len == 1:  #456 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[0]  #456 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_108, ImageRef):  #456 (line in Coconut source)
                    _coconut_match_temp_109 = _coconut_match_fields(_coconut_match_temp_108, ImageRef, 'ImageRef', 1)  # type: _coconut_matched_fields  #456 (line in Coconut source)
                    if _coconut_match_temp_109 is not None:  #456 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_109[0]  #456 (line in Coconut source)
                        if not _coconut_match_kwargs:  #456 (line in Coconut source)
                            _coconut_match_check_11 = True  #456 (line in Coconut source)
            if _coconut_match_check_11:  #456 (line in Coconut source)
                path = _coconut_match_set_name_path  #456 (line in Coconut source)

                return path  #456 (line in Coconut source)

        if not _coconut_match_check_11:  #457 (line in Coconut source)
            if _coconut_match_args_len == 1:  #457 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_args[0]  #457 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_110, ImageNative):  #457 (line in Coconut source)
                    _coconut_match_temp_111 = _coconut_match_fields(_coconut_match_temp_110, ImageNative, 'ImageNative', 1)  # type: _coconut_matched_fields  #457 (line in Coconut source)
                    if _coconut_match_temp_111 is not None:  #457 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_111[0]  #457 (line in Coconut source)
                        if not _coconut_match_kwargs:  #457 (line in Coconut source)
                            _coconut_match_check_11 = True  #457 (line in Coconut source)
            if _coconut_match_check_11:  #457 (line in Coconut source)
                x = _coconut_match_set_name_x  #457 (line in Coconut source)

                return str(x)  #457 (line in Coconut source)



        if _coconut_match_check_11 is False:  #453 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _image_link:', _coconut_match_args, _coconut_match_kwargs)  #453 (line in Coconut source)




def dataUri(mime: str, contents: bytes) -> str:  #460 (line in Coconut source)
    """
    dataUri :: String -> ByteString -> AttributeValue
    """  #463 (line in Coconut source)
    return f"data:{mime};base64,{_base64.b64encode(contents).decode()}"  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dataUri)  #460 (line in Coconut source)


@_coconut_tco  #467 (line in Coconut source)
def _drawn(prefix: str, style: Style, used: int, tree: RTree) -> _Rendered:  #467 (line in Coconut source)
    def below(inner: Style) -> _Rendered:  #468 (line in Coconut source)
        after, elements = mapAccumL(lambda n, t: _drawn(prefix, inner, n, t), used, tree.subForest)  #469 (line in Coconut source)
        return (after, reduce((_coconut_op_U3c_U3e), elements, toElement("")))  #470 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(below, None, lambda: {"Style": lambda: Style, "_Rendered": lambda: _Rendered})  #468 (line in Coconut source)


    def around(func: _coconut.typing.Callable[[Element], Element]) -> _Rendered:  #472 (line in Coconut source)
        after, element = below(style)  #473 (line in Coconut source)
        return (after, func(element))  #474 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(around, None, lambda: {"_coconut": lambda: _coconut, "Element": lambda: Element, "_Rendered": lambda: _Rendered})  #472 (line in Coconut source)


    _coconut_case_match_to_1 = tree.rootLabel  #476 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #477 (line in Coconut source)
    if TYPE_CHECKING:  #477 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #477 (line in Coconut source)
        _coconut_match_set_name_prim = _coconut_sentinel  #477 (line in Coconut source)
        prim = _coconut_sentinel  #477 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, RPrim):  #477 (line in Coconut source)
        _coconut_match_temp_112 = _coconut_match_fields(_coconut_case_match_to_1, RPrim, 'RPrim', 1)  # type: _coconut_matched_fields  #477 (line in Coconut source)
        if _coconut_match_temp_112 is not None:  #477 (line in Coconut source)
            _coconut_match_set_name_prim = _coconut_match_temp_112[0]  #477 (line in Coconut source)
            _coconut_case_match_check_1 = True  #477 (line in Coconut source)
    if _coconut_case_match_check_1:  #477 (line in Coconut source)
        prim = _coconut_match_set_name_prim  #477 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #477 (line in Coconut source)
        return _coconut_tail_call_of(_drawn_prim)(prefix, style, used, prim)  #478 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #479 (line in Coconut source)
        if TYPE_CHECKING:  #479 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #479 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #479 (line in Coconut source)
            inner = _coconut_sentinel  #479 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, RStyle):  #479 (line in Coconut source)
            _coconut_match_temp_113 = _coconut_match_fields(_coconut_case_match_to_1, RStyle, 'RStyle', 1)  # type: _coconut_matched_fields  #479 (line in Coconut source)
            if _coconut_match_temp_113 is not None:  #479 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_113[0]  #479 (line in Coconut source)
                _coconut_case_match_check_1 = True  #479 (line in Coconut source)
        if _coconut_case_match_check_1:  #479 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #479 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #479 (line in Coconut source)
            return _coconut_tail_call_of(below)(style.__mappend__(inner))  #480 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #481 (line in Coconut source)
        if TYPE_CHECKING:  #481 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #481 (line in Coconut source)
            _coconut_match_set_name_o = _coconut_sentinel  #481 (line in Coconut source)
            o = _coconut_sentinel  #481 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, RAnnot):  #481 (line in Coconut source)
            _coconut_match_temp_114 = _coconut_match_fields(_coconut_case_match_to_1, RAnnot, 'RAnnot', 1)  # type: _coconut_matched_fields  #481 (line in Coconut source)
            if _coconut_match_temp_114 is not None:  #481 (line in Coconut source)
                _coconut_match_temp_115 = _coconut_match_temp_114[0]  #481 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_115, OpacityGroup):  #481 (line in Coconut source)
                    _coconut_match_temp_116 = _coconut_match_fields(_coconut_match_temp_115, OpacityGroup, 'OpacityGroup', 1)  # type: _coconut_matched_fields  #481 (line in Coconut source)
                    if _coconut_match_temp_116 is not None:  #481 (line in Coconut source)
                        _coconut_match_set_name_o = _coconut_match_temp_116[0]  #481 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #481 (line in Coconut source)
        if _coconut_case_match_check_1:  #481 (line in Coconut source)
            o = _coconut_match_set_name_o  #481 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #481 (line in Coconut source)
            return _coconut_tail_call_of(around)(lambda x: g_([(_coconut_op_U3c_U3c_U2d)(Opacity_, _number(o)),], x))  #482 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #483 (line in Coconut source)
        if not TYPE_CHECKING:  #483 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_1, RAnnot)  #483 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #483 (line in Coconut source)
            if TYPE_CHECKING:  #483 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #483 (line in Coconut source)
                _coconut_match_set_name_uri = _coconut_sentinel  #483 (line in Coconut source)
                uri = _coconut_sentinel  #483 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, RAnnot):  #483 (line in Coconut source)
                _coconut_match_temp_117 = _coconut_match_fields(_coconut_case_match_to_1, RAnnot, 'RAnnot', 1)  # type: _coconut_matched_fields  #483 (line in Coconut source)
                if _coconut_match_temp_117 is not None:  #483 (line in Coconut source)
                    _coconut_match_temp_118 = _coconut_match_temp_117[0]  #483 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_118, Href):  #483 (line in Coconut source)
                        _coconut_match_temp_119 = _coconut_match_fields(_coconut_match_temp_118, Href, 'Href', 1)  # type: _coconut_matched_fields  #483 (line in Coconut source)
                        if _coconut_match_temp_119 is not None:  #483 (line in Coconut source)
                            _coconut_match_set_name_uri = _coconut_match_temp_119[0]  #483 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #483 (line in Coconut source)
            if _coconut_case_match_check_1:  #483 (line in Coconut source)
                uri = _coconut_match_set_name_uri  #483 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #483 (line in Coconut source)
            return _coconut_tail_call_of(around)(lambda x: a_([(_coconut_op_U3c_U3c_U2d)(XlinkHref_, uri),], x))  #484 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #485 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #485 (line in Coconut source)
            if TYPE_CHECKING:  #485 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #485 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_sentinel  #485 (line in Coconut source)
                value = _coconut_sentinel  #485 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, RAnnot):  #485 (line in Coconut source)
                _coconut_match_temp_120 = _coconut_match_fields(_coconut_case_match_to_1, RAnnot, 'RAnnot', 1)  # type: _coconut_matched_fields  #485 (line in Coconut source)
                if _coconut_match_temp_120 is not None:  #485 (line in Coconut source)
                    _coconut_match_temp_121 = _coconut_match_temp_120[0]  #485 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_121, KeyVal):  #485 (line in Coconut source)
                        _coconut_match_temp_122 = _coconut_match_fields(_coconut_match_temp_121, KeyVal, 'KeyVal', 2)  # type: _coconut_matched_fields  #485 (line in Coconut source)
                        if (_coconut_match_temp_122 is not None) and (_coconut_match_temp_122[0] == "title"):  #485 (line in Coconut source)
                            _coconut_match_set_name_value = _coconut_match_temp_122[1]  #485 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #485 (line in Coconut source)
            if _coconut_case_match_check_1:  #485 (line in Coconut source)
                value = _coconut_match_set_name_value  #485 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #485 (line in Coconut source)
            return _coconut_tail_call_of(around)(lambda x: g_([], title_([], value), x))  #486 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #487 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #487 (line in Coconut source)
            if TYPE_CHECKING:  #487 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #487 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #487 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_sentinel  #487 (line in Coconut source)
                key = _coconut_sentinel  #487 (line in Coconut source)
                value = _coconut_sentinel  #487 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, RAnnot):  #487 (line in Coconut source)
                _coconut_match_temp_123 = _coconut_match_fields(_coconut_case_match_to_1, RAnnot, 'RAnnot', 1)  # type: _coconut_matched_fields  #487 (line in Coconut source)
                if _coconut_match_temp_123 is not None:  #487 (line in Coconut source)
                    _coconut_match_temp_124 = _coconut_match_temp_123[0]  #487 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_124, KeyVal):  #487 (line in Coconut source)
                        _coconut_match_temp_125 = _coconut_match_fields(_coconut_match_temp_124, KeyVal, 'KeyVal', 2)  # type: _coconut_matched_fields  #487 (line in Coconut source)
                        if _coconut_match_temp_125 is not None:  #487 (line in Coconut source)
                            _coconut_match_set_name_key = _coconut_match_temp_125[0]  #487 (line in Coconut source)
                            _coconut_match_set_name_value = _coconut_match_temp_125[1]  #487 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #487 (line in Coconut source)
            if _coconut_case_match_check_1:  #487 (line in Coconut source)
                key = _coconut_match_set_name_key  #487 (line in Coconut source)
                value = _coconut_match_set_name_value  #487 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #487 (line in Coconut source)
            return _coconut_tail_call_of(around)(lambda x: with_(x, [makeAttribute(key, value),]))  #488 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #489 (line in Coconut source)
        return _coconut_tail_call_of(below)(style)  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drawn)  #467 (line in Coconut source)


class SVG(Backend):  #493 (line in Coconut source)
    """
    data SVG = SVG
    -- which gives an Element, from SVGOptions
    """  #497 (line in Coconut source)

    def __adjustDia__(self, options: SVGOptions, d: QDiagram) -> (_coconut.typing.Tuple[SVGOptions, Transformation, QDiagram]):  #499 (line in Coconut source)
        size, t, adjusted = adjustDia2D(options.size, d.__transform__(reflectionY))  #500 (line in Coconut source)
        return (options._replace(size=size), t.__mappend__(reflectionY), adjusted)  #501 (line in Coconut source)


    @_coconut_tco  #503 (line in Coconut source)
    def __renderRTree__(self, options: SVGOptions, tree: RTree) -> Element:  #503 (line in Coconut source)
        w, h = specToSize(100, options.size)  #504 (line in Coconut source)
        _, drawn = _drawn(options.idPrefix, Style(), 0, tree)  #505 (line in Coconut source)
        page = with_(  #506 (line in Coconut source)
            svg11_(*([defs_([], options.definitions),] if options.definitions is not None else []), drawn),  #507 (line in Coconut source)
            [(_coconut_op_U3c_U3c_U2d)(  #508 (line in Coconut source)
                Width_, _number(w)), (_coconut_op_U3c_U3c_U2d)(  #509 (line in Coconut source)
                Height_, _number(h)), (_coconut_op_U3c_U3c_U2d)(  #510 (line in Coconut source)
                Font_size_, "1"), (_coconut_op_U3c_U3c_U2d)(  #511 (line in Coconut source)
                ViewBox_, f"0 0 {_number(w)} {_number(h)}"), (_coconut_op_U3c_U3c_U2d)(  #512 (line in Coconut source)
                Stroke_, "rgb(0,0,0)"), (_coconut_op_U3c_U3c_U2d)(  #513 (line in Coconut source)
                Stroke_miterlimit_, "10"),  #514 (line in Coconut source)
                *options.attributes])  #515 (line in Coconut source)
        if options.doctype:  #518 (line in Coconut source)
            return _coconut_tail_call_of((_coconut_op_U3c_U3e))(doctype, page)  #518 (line in Coconut source)
        return page  #518 (line in Coconut source)


#: type B = SVG

    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #518 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #518 (line in Coconut source)

B = SVG  #522 (line in Coconut source)


# files:


@_coconut_tco  #528 (line in Coconut source)
def renderSVG(path: str, size: SizeSpec, d: QDiagram) -> IO[Unit]:  #528 (line in Coconut source)
    """
    renderSVG :: FilePath -> SizeSpec V2 n -> QDiagram SVG V2 n Any -> IO ()
    """  #531 (line in Coconut source)
    return _coconut_tail_call_of(renderSVG_)(path, SVGOptions(size, idPrefix=_prefix(path)), d)  #532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderSVG)  #528 (line in Coconut source)


def _prefix(path: str) -> str:  #535 (line in Coconut source)
    return "".join(filter(str.isalpha, takeBaseName(path)))  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prefix)  #535 (line in Coconut source)


@_coconut_tco  #538 (line in Coconut source)
def renderSVG_(path: str, options: SVGOptions, d: QDiagram) -> IO[Unit]:  #538 (line in Coconut source)
    """
    renderSVG' :: FilePath -> Options SVG V2 n -> QDiagram SVG V2 n Any -> IO ()
    """  #541 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, renderBS(renderDia(SVG(), options, d)))  #542 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderSVG_)  #538 (line in Coconut source)


@_coconut_tco  #545 (line in Coconut source)
def renderPretty(path: str, size: SizeSpec, d: QDiagram) -> IO[Unit]:  #545 (line in Coconut source)
    """
    renderPretty :: FilePath -> SizeSpec V2 n -> QDiagram SVG V2 n Any -> IO ()
    -- with every element on a line of its own
    """  #549 (line in Coconut source)
    return _coconut_tail_call_of(renderPretty_)(path, SVGOptions(size, idPrefix=_prefix(path)), d)  #550 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderPretty)  #545 (line in Coconut source)


@_coconut_tco  #553 (line in Coconut source)
def renderPretty_(path: str, options: SVGOptions, d: QDiagram) -> IO[Unit]:  #553 (line in Coconut source)
    """
    renderPretty' :: FilePath -> Options SVG V2 n -> QDiagram SVG V2 n Any -> IO ()
    """  #556 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, prettyText(renderDia(SVG(), options, d)).encode("utf-8"))  #557 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderPretty_)  #553 (line in Coconut source)


@_coconut_tco  #560 (line in Coconut source)
def loadImageSVG(path: str) -> IO[QDiagram]:  #560 (line in Coconut source)
    """
    loadImageSVG :: FilePath -> IO (QDiagram SVG V2 n Any)
    -- which fails if it isn't an image
    """  #564 (line in Coconut source)
    return _coconut_tail_call_of(loadImageEmb(path).__bind__)(_coconut_partial(_loaded, path))  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadImageSVG)  #560 (line in Coconut source)


if TYPE_CHECKING:  #568 (line in Coconut source)
    @_coconut_tco  #568 (line in Coconut source)
    def _loaded(path: str, img: Either[str, DImage]) -> IO[QDiagram]:  #568 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_8() -> None:  #568 (line in Coconut source)
            if _coconut.isinstance(img, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(img, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #568 (line in Coconut source)
                pass  #568 (line in Coconut source)
            else:  #568 (line in Coconut source)
                _coconut.match_must_be_total(img)  #568 (line in Coconut source)
        _coconut_case_fields_46 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #570 (line in Coconut source)
        _coconut_case_fields_47 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #571 (line in Coconut source)
        if _coconut.isinstance(img, Right):  #570 (line in Coconut source)
            _coconut_case_img_0 = _coconut.fields_of(Right)(img)[0]  #570 (line in Coconut source)
            return IO.__pure__(image(_coconut_case_img_0))  #570 (line in Coconut source)
        if _coconut.isinstance(img, Left):  #571 (line in Coconut source)
            e = _coconut.fields_of(Left)(img)[0]  #571 (line in Coconut source)
            return ioError(userError(f"loadImageSVG: {path}: {e}"))  #571 (line in Coconut source)


# SVG's own things:


        raise _coconut.NotImplementedError  #568 (line in Coconut source)
else:  #568 (line in Coconut source)
    @_coconut_tco  #568 (line in Coconut source)
    @_coconut_match_params('2 path, img', {"path": 'str', "img": 'Either[str, DImage]', "return": 'IO[QDiagram]'})  #569 (line in Coconut source)
    def _loaded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #568 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #568 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #568 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #568 (line in Coconut source)
        if not _coconut_match_check_12:  #570 (line in Coconut source)
            if _coconut_match_args_len == 2:  #570 (line in Coconut source)
                _coconut_match_temp_126 = _coconut_match_args[1]  #570 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_126, Right):  #570 (line in Coconut source)
                    _coconut_match_temp_127 = _coconut_match_fields(_coconut_match_temp_126, Right, 'Right', 1)  # type: _coconut_matched_fields  #570 (line in Coconut source)
                    if _coconut_match_temp_127 is not None:  #570 (line in Coconut source)
                        _coconut_match_set_name_img = _coconut_match_temp_127[0]  #570 (line in Coconut source)
                        if not _coconut_match_kwargs:  #570 (line in Coconut source)
                            _coconut_match_check_12 = True  #570 (line in Coconut source)
            if _coconut_match_check_12:  #570 (line in Coconut source)
                img = _coconut_match_set_name_img  #570 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(image(img))  #570 (line in Coconut source)

        if not _coconut_match_check_12:  #571 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("path" not in _coconut_match_kwargs):  #571 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_args[0]  #571 (line in Coconut source)
                _coconut_match_temp_128 = _coconut_match_args[1]  #571 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_128, Left):  #571 (line in Coconut source)
                    _coconut_match_temp_129 = _coconut_match_fields(_coconut_match_temp_128, Left, 'Left', 1)  # type: _coconut_matched_fields  #571 (line in Coconut source)
                    if _coconut_match_temp_129 is not None:  #571 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_129[0]  #571 (line in Coconut source)
                        if not _coconut_match_kwargs:  #571 (line in Coconut source)
                            _coconut_match_check_12 = True  #571 (line in Coconut source)
            if _coconut_match_check_12:  #571 (line in Coconut source)
                path = _coconut_match_set_name_path  #571 (line in Coconut source)
                e = _coconut_match_set_name_e  #571 (line in Coconut source)

                return _coconut_tail_call_of(ioError)(userError(f"loadImageSVG: {path}: {e}"))  #571 (line in Coconut source)






        if _coconut_match_check_12 is False:  #568 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _loaded:', _coconut_match_args, _coconut_match_kwargs)  #568 (line in Coconut source)




@instance(Element)  #577 (line in Coconut source)
class _TransformableElement():  #578 (line in Coconut source)
    @_coconut_tco  #579 (line in Coconut source)
    def __transform__(self, t: Transformation) -> Element:  #579 (line in Coconut source)
        return _coconut_tail_call_of(with_)(T.cast(Element, self), [(_coconut_op_U3c_U3c_U2d)(Transform_, _matrix(t)),])  #580 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #580 (line in Coconut source)

@_coconut_tco  #583 (line in Coconut source)
def elementToDiagram(element: Element) -> QDiagram:  #583 (line in Coconut source)
    """
    elementToDiagram :: Element -> Diagram B
    -- any SVG as a diagram, which doesn't take up room. Inside of it, y goes
    --  down, as it does in SVG (in Haskell, it would be upside down).
    """  #588 (line in Coconut source)
    return _coconut_tail_call_of(mkQD)(with_(g_([], element), [(_coconut_op_U3c_U3c_U2d)(Transform_, "scale(1,-1)"),]), emptyEnvelope)  #589 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elementToDiagram)  #583 (line in Coconut source)


@_coconut_tco  #592 (line in Coconut source)
def svgAttr(name: str, value: str, d: QDiagram) -> QDiagram:  #592 (line in Coconut source)
    """
    svgAttr :: String -> String -> QDiagram SVG V2 n Any -> QDiagram SVG V2 n Any
    """  #595 (line in Coconut source)
    return _coconut_tail_call_of(keyVal)((name, value), d)  #596 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(svgAttr)  #592 (line in Coconut source)


@_coconut_tco  #599 (line in Coconut source)
def svgId(name: str, d: QDiagram) -> QDiagram:  #599 (line in Coconut source)
    """
    svgId :: String -> QDiagram SVG V2 n Any -> QDiagram SVG V2 n Any
    """  #602 (line in Coconut source)
    return _coconut_tail_call_of(svgAttr)("id", name, d)  #603 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(svgId)  #599 (line in Coconut source)


@_coconut_tco  #606 (line in Coconut source)
def svgClass(name: str, d: QDiagram) -> QDiagram:  #606 (line in Coconut source)
    """
    svgClass :: String -> QDiagram SVG V2 n Any -> QDiagram SVG V2 n Any
    """  #609 (line in Coconut source)
    return _coconut_tail_call_of(svgAttr)("class", name, d)  #610 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(svgClass)  #606 (line in Coconut source)


@_coconut_tco  #613 (line in Coconut source)
def svgTitle(title: str, d: QDiagram) -> QDiagram:  #613 (line in Coconut source)
    """
    svgTitle :: String -> QDiagram SVG V2 n Any -> QDiagram SVG V2 n Any
    -- which is shown when the mouse is on it
    """  #617 (line in Coconut source)
    return _coconut_tail_call_of(svgAttr)("title", title, d)  #618 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(svgTitle)  #613 (line in Coconut source)


__all__ = [  #621 (line in Coconut source)
    "B",  #622 (line in Coconut source)
    "SVG",  #623 (line in Coconut source)
    "SVGOptions",  #624 (line in Coconut source)
    "sizeSpec",  #625 (line in Coconut source)
    "svgDefinitions",  #626 (line in Coconut source)
    "idPrefix",  #627 (line in Coconut source)
    "svgAttributes",  #628 (line in Coconut source)
    "generateDoctype",  #629 (line in Coconut source)
    "renderSVG",  #630 (line in Coconut source)
    "renderSVG_",  #631 (line in Coconut source)
    "renderPretty",  #632 (line in Coconut source)
    "renderPretty_",  #633 (line in Coconut source)
    "loadImageSVG",  #634 (line in Coconut source)
    "elementToDiagram",  #635 (line in Coconut source)
    "dataUri",  #636 (line in Coconut source)
    "svgAttr",  #637 (line in Coconut source)
    "svgId",  #638 (line in Coconut source)
    "svgClass",  #639 (line in Coconut source)
    "svgTitle"]  #640 (line in Coconut source)
