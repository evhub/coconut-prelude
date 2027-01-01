#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x42350615

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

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
from prelude.Diagrams.TwoD.Path import Clip  #89 (line in Coconut source)
from prelude.Diagrams.TwoD.Path import EvenOdd  #89 (line in Coconut source)
from prelude.Diagrams.TwoD.Path import _fillRule  #89 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import BaselineText  #90 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import BoxAlignedText  #90 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import Font  #90 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontSize  #90 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontSlantItalic  #90 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontSlantOblique  #90 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontWeight  #90 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontWeightBold  #90 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontWeightBolder  #90 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontWeightHeavy  #90 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontWeightLight  #90 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontWeightLighter  #90 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontWeightMedium  #90 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontWeightNormal  #90 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontWeightSemiBold  #90 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontWeightThin  #90 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontWeightUltraBold  #90 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontWeightUltraLight  #90 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import Text  #90 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import _fontSlant  #90 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import _fontWeight  #90 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import getFontSize  #90 (line in Coconut source)
from prelude.Diagrams.TwoD.Transform import reflectionY  #114 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import AttrTag  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Clip_path_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Cx_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Cy_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import D_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Dominant_baseline_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Fill_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Fill_opacity_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Fill_rule_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Font_family_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Font_size_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Font_style_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Font_weight_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Fx_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Fy_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import GradientTransform_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import GradientUnits_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Height_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Id_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Offset_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Opacity_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import R_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import SpreadMethod_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Stop_color_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Stop_opacity_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Stroke_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Stroke_dasharray_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Stroke_dashoffset_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Stroke_linecap_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Stroke_linejoin_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Stroke_miterlimit_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Stroke_opacity_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Stroke_width_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Text_anchor_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Transform_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import ViewBox_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Width_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import X1_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import X2_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import XlinkHref_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Y1_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import Y2_  #115 (line in Coconut source)
from prelude.Graphics.Svg.Attributes import _coconut_op_U3c_U3c_U2d  #159 (line in Coconut source)
from prelude.Graphics.Svg import prettyText  #160 (line in Coconut source)
from prelude.Graphics.Svg.Core import Attribute  #161 (line in Coconut source)
from prelude.Graphics.Svg.Core import Element  #161 (line in Coconut source)
from prelude.Graphics.Svg.Core import makeAttribute  #161 (line in Coconut source)
from prelude.Graphics.Svg.Core import renderBS  #161 (line in Coconut source)
from prelude.Graphics.Svg.Core import toElement  #161 (line in Coconut source)
from prelude.Graphics.Svg.Core import with_  #161 (line in Coconut source)
from prelude.Graphics.Svg.Elements import a_  #169 (line in Coconut source)
from prelude.Graphics.Svg.Elements import clipPath_  #169 (line in Coconut source)
from prelude.Graphics.Svg.Elements import defs_  #169 (line in Coconut source)
from prelude.Graphics.Svg.Elements import doctype  #169 (line in Coconut source)
from prelude.Graphics.Svg.Elements import g_  #169 (line in Coconut source)
from prelude.Graphics.Svg.Elements import image_  #169 (line in Coconut source)
from prelude.Graphics.Svg.Elements import linearGradient_  #169 (line in Coconut source)
from prelude.Graphics.Svg.Elements import path_  #169 (line in Coconut source)
from prelude.Graphics.Svg.Elements import radialGradient_  #169 (line in Coconut source)
from prelude.Graphics.Svg.Elements import stop_  #169 (line in Coconut source)
from prelude.Graphics.Svg.Elements import svg11_  #169 (line in Coconut source)
from prelude.Graphics.Svg.Elements import text_  #169 (line in Coconut source)
from prelude.Graphics.Svg.Elements import title_  #169 (line in Coconut source)
from prelude.Linear.Affine import P  #184 (line in Coconut source)
from prelude.Linear.V2 import V2  #185 (line in Coconut source)
from prelude.System.FilePath import takeBaseName  #186 (line in Coconut source)


class SVGOptions(_coconut.NamedTuple("SVGOptions", [("size", 'SizeSpec'), ("definitions", '_coconut.typing.Union[Element, None]'), ("idPrefix", 'str'), ("attributes", '_coconut.typing.Sequence[Attribute]'), ("doctype", 'bool')])):  #189 (line in Coconut source)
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
    """  #207 (line in Coconut source)


    __slots__ = ()  #189 (line in Coconut source)
    _coconut_is_data = True  #189 (line in Coconut source)
    __match_args__ = ('size', 'definitions', 'idPrefix', 'attributes', 'doctype')  #189 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #189 (line in Coconut source)
    def __eq__(self, other):  #189 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #189 (line in Coconut source)
    def __hash__(self):  #189 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #189 (line in Coconut source)
    if not TYPE_CHECKING:  #189 (line in Coconut source)
        size: SizeSpec  #189 (line in Coconut source)
        definitions: _coconut.typing.Union[Element, None]  #189 (line in Coconut source)
        idPrefix: str  #189 (line in Coconut source)
        attributes: _coconut.typing.Sequence[Attribute]  #189 (line in Coconut source)
        doctype: bool  #189 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #189 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #189 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #189 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #189 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #189 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size, definitions, idPrefix, attributes, doctype,) = _coconut.data_field_getters(5)  #189 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #189 (line in Coconut source)
    def __new__(cls,  #189 (line in Coconut source)
        size: SizeSpec=absolute,  #190 (line in Coconut source)
        definitions: _coconut.typing.Union[Element, None]=None,  #191 (line in Coconut source)
        idPrefix: str="",  #192 (line in Coconut source)
        attributes: _coconut.typing.Sequence[Attribute]=(),  #193 (line in Coconut source)
        doctype: bool=True):  #194 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (size, definitions, idPrefix, attributes, doctype))  #189 (line in Coconut source)
    if not TYPE_CHECKING:  #189 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #189 (line in Coconut source)
        _field_defaults = {"size": __new__.__defaults__[0], "definitions": __new__.__defaults__[1], "idPrefix": __new__.__defaults__[2], "attributes": __new__.__defaults__[3], "doctype": __new__.__defaults__[4]}  #189 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size', 'definitions', 'idPrefix', 'attributes', 'doctype'))  #189 (line in Coconut source)

sizeSpec = lens(((lambda _coconut_obj: _coconut_obj.size) if TYPE_CHECKING else _coconut.operator.attrgetter("size")), lambda opts, x: opts._replace(size=x))  #210 (line in Coconut source)
svgDefinitions = lens(((lambda _coconut_obj: _coconut_obj.definitions) if TYPE_CHECKING else _coconut.operator.attrgetter("definitions")), lambda opts, x: opts._replace(definitions=x))  #211 (line in Coconut source)
idPrefix = lens(((lambda _coconut_obj: _coconut_obj.idPrefix) if TYPE_CHECKING else _coconut.operator.attrgetter("idPrefix")), lambda opts, x: opts._replace(idPrefix=x))  #212 (line in Coconut source)
svgAttributes = lens(((lambda _coconut_obj: _coconut_obj.attributes) if TYPE_CHECKING else _coconut.operator.attrgetter("attributes")), lambda opts, x: opts._replace(attributes=x))  #213 (line in Coconut source)
generateDoctype = lens(((lambda _coconut_obj: _coconut_obj.doctype) if TYPE_CHECKING else _coconut.operator.attrgetter("doctype")), lambda opts, x: opts._replace(doctype=x))  #214 (line in Coconut source)


# text for attributes:


def _number(x: float) -> str:  #220 (line in Coconut source)
    """With up to four digits after the point."""  #221 (line in Coconut source)
    s = f"{x:.4f}".rstrip("0").rstrip(".")  #222 (line in Coconut source)
    return "0" if s == "-0" else s  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #220 (line in Coconut source)


def _numbers(xs: _coconut.typing.Iterable[float]) -> str:  #226 (line in Coconut source)
    return ",".join(map(_number, xs))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_numbers)  #226 (line in Coconut source)


def _matrix(t: Transformation) -> str:  #229 (line in Coconut source)
    return (f"matrix({_numbers((t.xx, t.yx, t.xy, t.yy, t.dx, t.dy))})")  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matrix)  #229 (line in Coconut source)


def _rgb(c: AnyColour) -> (_coconut.typing.Tuple[str, float]):  #234 (line in Coconut source)
    red, green, blue, alpha = colorToSRGBA(c)  #235 (line in Coconut source)
    return (f"rgb({','.join([str(round(255 * x)) for x in (red, green, blue)])})", alpha)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rgb)  #234 (line in Coconut source)


if TYPE_CHECKING:  #239 (line in Coconut source)
    def _segment_text(segment: Segment) -> str:  #239 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #239 (line in Coconut source)
            if _coconut.isinstance(segment, _coconut.unhandled_data_type(Linear, 1)[0] or Linear) or _coconut.isinstance(segment, _coconut.unhandled_data_type(Cubic, 3)[0] or Cubic):  #239 (line in Coconut source)
                pass  #239 (line in Coconut source)
            else:  #239 (line in Coconut source)
                _coconut.match_must_be_total(segment)  #239 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Linear, 'Linear', 1)  # type: _coconut_matched_fields  #241 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, V2, 'V2', 2)  # type: _coconut_matched_fields  #241 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Linear, 'Linear', 1)  # type: _coconut_matched_fields  #242 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, V2, 'V2', 2)  # type: _coconut_matched_fields  #242 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Linear, 'Linear', 1)  # type: _coconut_matched_fields  #243 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Cubic, 'Cubic', 3)  # type: _coconut_matched_fields  #244 (line in Coconut source)
        if _coconut.isinstance(segment, Linear) and _coconut.bool():  #241 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Linear)(segment))[0]  #241 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, V2)  #241 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(V2)(_coconut_case_item_0))[0]  #241 (line in Coconut source)
            _coconut_case_y_0 = _coconut.data_fields_tuple(_coconut.fields_of(V2)(_coconut_case_item_0))[1]  #241 (line in Coconut source)
            if _number(_coconut_case_y_0) == "0":  #241 (line in Coconut source)
                return f"h {_number(_coconut_case_x_0)} "  #241 (line in Coconut source)
        if _coconut.isinstance(segment, Linear) and _coconut.bool():  #242 (line in Coconut source)
            _coconut_case_y_1 = _coconut_sentinel  #242 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Linear)(segment))[0]  #242 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, V2)  #242 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(V2)(_coconut_case_item_1))[0]  #242 (line in Coconut source)
            if _number(_coconut_case_x_1) == "0":  #242 (line in Coconut source)
                return f"v {_number(_coconut_case_y_1)} "  #242 (line in Coconut source)
        if _coconut.isinstance(segment, Linear):  #243 (line in Coconut source)
            _coconut_case_v_0 = _coconut.data_fields_tuple(_coconut.fields_of(Linear)(segment))[0]  #243 (line in Coconut source)
            return f"l {_numbers(_coconut_case_v_0)} "  #243 (line in Coconut source)
        if _coconut.isinstance(segment, Cubic):  #244 (line in Coconut source)
            c1 = _coconut_sentinel  #244 (line in Coconut source)
            c2 = _coconut.data_fields_tuple(_coconut.fields_of(Cubic)(segment))[1]  #244 (line in Coconut source)
            _coconut_case_v_1 = _coconut.data_fields_tuple(_coconut.fields_of(Cubic)(segment))[2]  #244 (line in Coconut source)
            return f"c {_numbers(c1)} {_numbers(c2)} {_numbers(_coconut_case_v_1)} "  #244 (line in Coconut source)


        raise _coconut.NotImplementedError  #239 (line in Coconut source)
else:  #239 (line in Coconut source)
    @_coconut_match_params('1 segment', {"segment": 'Segment', "return": 'str'})  #239 (line in Coconut source)
    def _segment_text(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #239 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #239 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #239 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #239 (line in Coconut source)
        if not TYPE_CHECKING:  #239 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_temp_1 = _coconut_sentinel  #239 (line in Coconut source)
        if not _coconut_match_check_0:  #241 (line in Coconut source)
            if not TYPE_CHECKING:  #241 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Linear if TYPE_CHECKING or _coconut_type(Linear) is _coconut_type else _coconut_checkable(Linear))) if _coconut_match_args_len == 1 else False  #241 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #241 (line in Coconut source)
                if _coconut_match_args_len == 1:  #241 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #241 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_2, Linear if TYPE_CHECKING or _coconut_type(Linear) is _coconut_type else _coconut_checkable(Linear))):  #241 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_2, Linear, 'Linear', 1)  # type: _coconut_matched_fields  #241 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #241 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_0[0]  #241 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_3, V2 if TYPE_CHECKING or _coconut_type(V2) is _coconut_type else _coconut_checkable(V2)):  #241 (line in Coconut source)
                                _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_3, V2, 'V2', 2)  # type: _coconut_matched_fields  #241 (line in Coconut source)
                                if _coconut_match_temp_1 is not None:  #241 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_1[0]  #241 (line in Coconut source)
                                    _coconut_match_set_name_y = _coconut_match_temp_1[1]  #241 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #241 (line in Coconut source)
                                        _coconut_match_check_0 = True  #241 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #241 (line in Coconut source)
                                    _coconut_match_check_0 = None  #241 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_3, V2, 'V2', 2, ())  #241 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #241 (line in Coconut source)
                            _coconut_match_check_0 = None  #241 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_2, Linear, 'Linear', 1, ())  #241 (line in Coconut source)
                if _coconut_match_check_0:  #241 (line in Coconut source)
                    x = _coconut_match_set_name_x  #241 (line in Coconut source)
                    y = _coconut_match_set_name_y  #241 (line in Coconut source)
                    if _number(y) == "0":  #241 (line in Coconut source)

                        return f"h {_number(x)} "  #241 (line in Coconut source)
                    else:  #241 (line in Coconut source)
                        _coconut_match_check_0 = False  #241 (line in Coconut source)
                        if not TYPE_CHECKING:  #241 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Linear if TYPE_CHECKING or _coconut_type(Linear) is _coconut_type else _coconut_checkable(Linear))) if _coconut_match_args_len == 1 else False  #241 (line in Coconut source)

        if not _coconut_match_check_0:  #242 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #242 (line in Coconut source)
                if _coconut_match_args_len == 1:  #242 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #242 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, Linear if TYPE_CHECKING or _coconut_type(Linear) is _coconut_type else _coconut_checkable(Linear))):  #242 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Linear, 'Linear', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_4 else _coconut_match_temp_4  # type: _coconut_matched_fields  #242 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #242 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_temp_5[0]  #242 (line in Coconut source)
                            if (not TYPE_CHECKING and _coconut_match_temp_1 is _coconut_match_temp_6 or _coconut.isinstance(_coconut_match_temp_6, V2 if TYPE_CHECKING or _coconut_type(V2) is _coconut_type else _coconut_checkable(V2))):  #242 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, V2, 'V2', 2) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_match_temp_6 else _coconut_match_temp_6  # type: _coconut_matched_fields  #242 (line in Coconut source)
                                if _coconut_match_temp_7 is not None:  #242 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_7[0]  #242 (line in Coconut source)
                                    _coconut_match_set_name_y = _coconut_match_temp_7[1]  #242 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #242 (line in Coconut source)
                                        _coconut_match_check_0 = True  #242 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #242 (line in Coconut source)
                                    _coconut_match_check_0 = None  #242 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_6, V2, 'V2', 2, ())  #242 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #242 (line in Coconut source)
                            _coconut_match_check_0 = None  #242 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Linear, 'Linear', 1, ())  #242 (line in Coconut source)
                if _coconut_match_check_0:  #242 (line in Coconut source)
                    x = _coconut_match_set_name_x  #242 (line in Coconut source)
                    y = _coconut_match_set_name_y  #242 (line in Coconut source)
                    if _number(x) == "0":  #242 (line in Coconut source)

                        return f"v {_number(y)} "  #242 (line in Coconut source)
                    else:  #242 (line in Coconut source)
                        _coconut_match_check_0 = False  #242 (line in Coconut source)
                        if not TYPE_CHECKING:  #242 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Linear if TYPE_CHECKING or _coconut_type(Linear) is _coconut_type else _coconut_checkable(Linear))) if _coconut_match_args_len == 1 else False  #242 (line in Coconut source)

        if not _coconut_match_check_0:  #243 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #243 (line in Coconut source)
                if _coconut_match_args_len == 1:  #243 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #243 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, Linear if TYPE_CHECKING or _coconut_type(Linear) is _coconut_type else _coconut_checkable(Linear))):  #243 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Linear, 'Linear', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_8 else _coconut_match_temp_8  # type: _coconut_matched_fields  #243 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #243 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_9[0]  #243 (line in Coconut source)
                            if not _coconut_match_kwargs:  #243 (line in Coconut source)
                                _coconut_match_check_0 = True  #243 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #243 (line in Coconut source)
                            _coconut_match_check_0 = None  #243 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_8, Linear, 'Linear', 1, ())  #243 (line in Coconut source)
                if _coconut_match_check_0:  #243 (line in Coconut source)
                    v = _coconut_match_set_name_v  #243 (line in Coconut source)

                    return f"l {_numbers(v)} "  #243 (line in Coconut source)

        if not _coconut_match_check_0:  #244 (line in Coconut source)
            if _coconut_match_args_len == 1:  #244 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #244 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Cubic if TYPE_CHECKING or _coconut_type(Cubic) is _coconut_type else _coconut_checkable(Cubic)):  #244 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Cubic, 'Cubic', 3)  # type: _coconut_matched_fields  #244 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #244 (line in Coconut source)
                        _coconut_match_set_name_c1 = _coconut_match_temp_11[0]  #244 (line in Coconut source)
                        _coconut_match_set_name_c2 = _coconut_match_temp_11[1]  #244 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_11[2]  #244 (line in Coconut source)
                        if not _coconut_match_kwargs:  #244 (line in Coconut source)
                            _coconut_match_check_0 = True  #244 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #244 (line in Coconut source)
                        _coconut_match_check_0 = None  #244 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, Cubic, 'Cubic', 3, ())  #244 (line in Coconut source)
            if _coconut_match_check_0:  #244 (line in Coconut source)
                c1 = _coconut_match_set_name_c1  #244 (line in Coconut source)
                c2 = _coconut_match_set_name_c2  #244 (line in Coconut source)
                v = _coconut_match_set_name_v  #244 (line in Coconut source)

                return f"c {_numbers(c1)} {_numbers(c2)} {_numbers(v)} "  #244 (line in Coconut source)



        if not _coconut_match_check_0:  #239 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _segment_text', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #239 (line in Coconut source)




if TYPE_CHECKING:  #247 (line in Coconut source)
    def _trail_text(trail: Trail) -> str:  #247 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, Line, 'Line', 1)  # type: _coconut_matched_fields  #249 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Loop, 'Loop', 2)  # type: _coconut_matched_fields  #251 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, OpenLinear, 'OpenLinear', 0)  # type: _coconut_matched_fields  #251 (line in Coconut source)
        if _coconut.isinstance(trail, Line):  #249 (line in Coconut source)
            _coconut_case_segments_0 = _coconut.data_fields_tuple(_coconut.fields_of(Line)(trail))[0]  #249 (line in Coconut source)
            return "".join(map(_segment_text, _coconut_case_segments_0))  #249 (line in Coconut source)
        # what closes a loop is drawn by the z, if it's straight
        _coconut_case_instance_0 = _coconut.instance_of(OpenLinear, _coconut.typing.cast(OpenLinear, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #251 (line in Coconut source)
        if _coconut.isinstance(trail, Loop) and _coconut.bool():  #251 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Loop)(trail))[1]  #251 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_0)  #251 (line in Coconut source)
            _coconut_case_segments_1 = _coconut.data_fields_tuple(_coconut.fields_of(Loop)(trail))[0]  #251 (line in Coconut source)
            return "".join(map(_segment_text, _coconut_case_segments_1)) + "Z"  #251 (line in Coconut source)
        loop = _coconut_sentinel  #252 (line in Coconut source)
        return _trail_text(cutTrail(loop)) + "Z"  #252 (line in Coconut source)


else:  #247 (line in Coconut source)
    @_coconut_match_params('1 trail', {"trail": 'Trail', "return": 'str'})  #247 (line in Coconut source)
    def _trail_text(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #247 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #247 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #247 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #247 (line in Coconut source)
        if not _coconut_match_check_1:  #249 (line in Coconut source)
            if _coconut_match_args_len == 1:  #249 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #249 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Line if TYPE_CHECKING or _coconut_type(Line) is _coconut_type else _coconut_checkable(Line)):  #249 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Line, 'Line', 1)  # type: _coconut_matched_fields  #249 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #249 (line in Coconut source)
                        _coconut_match_set_name_segments = _coconut_match_temp_13[0]  #249 (line in Coconut source)
                        if not _coconut_match_kwargs:  #249 (line in Coconut source)
                            _coconut_match_check_1 = True  #249 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #249 (line in Coconut source)
                        _coconut_match_check_1 = None  #249 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_12, Line, 'Line', 1, ())  #249 (line in Coconut source)
            if _coconut_match_check_1:  #249 (line in Coconut source)
                segments = _coconut_match_set_name_segments  #249 (line in Coconut source)

                return "".join(map(_segment_text, segments))  #249 (line in Coconut source)


        if not _coconut_match_check_1:  #251 (line in Coconut source)
            if _coconut_match_args_len == 1:  #251 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #251 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Loop if TYPE_CHECKING or _coconut_type(Loop) is _coconut_type else _coconut_checkable(Loop)):  #251 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Loop, 'Loop', 2)  # type: _coconut_matched_fields  #251 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #251 (line in Coconut source)
                        _coconut_match_set_name_segments = _coconut_match_temp_15[0]  #251 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_15[1]  #251 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_16, OpenLinear if TYPE_CHECKING or _coconut_type(OpenLinear) is _coconut_type else _coconut_checkable(OpenLinear)):  #251 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, OpenLinear, 'OpenLinear', 0)  # type: _coconut_matched_fields  #251 (line in Coconut source)
                            if _coconut_match_temp_17 is not None:  #251 (line in Coconut source)
                                if not _coconut_match_kwargs:  #251 (line in Coconut source)
                                    _coconut_match_check_1 = True  #251 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #251 (line in Coconut source)
                                _coconut_match_check_1 = None  #251 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_16, OpenLinear, 'OpenLinear', 0, ())  #251 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #251 (line in Coconut source)
                        _coconut_match_check_1 = None  #251 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_14, Loop, 'Loop', 2, ())  #251 (line in Coconut source)
            if _coconut_match_check_1:  #251 (line in Coconut source)
                segments = _coconut_match_set_name_segments  #251 (line in Coconut source)

                return "".join(map(_segment_text, segments)) + "Z"  #251 (line in Coconut source)

        if not _coconut_match_check_1:  #252 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("loop" in _coconut_match_kwargs)):  #252 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("loop")  #252 (line in Coconut source)
                _coconut_match_set_name_loop = _coconut_match_temp_18  #252 (line in Coconut source)
                if not _coconut_match_kwargs:  #252 (line in Coconut source)
                    _coconut_match_check_1 = True  #252 (line in Coconut source)
            if _coconut_match_check_1:  #252 (line in Coconut source)
                loop = _coconut_match_set_name_loop  #252 (line in Coconut source)

                return _trail_text(cutTrail(loop)) + "Z"  #252 (line in Coconut source)



        if not _coconut_match_check_1:  #247 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _trail_text', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #247 (line in Coconut source)




if TYPE_CHECKING:  #255 (line in Coconut source)
    def _placed_text(trail: Located[Trail]) -> str:  #255 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #255 (line in Coconut source)
            if _coconut.isinstance(trail, _coconut.unhandled_data_type(Located, 2)[0] or Located):  #255 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Located)(trail))[0]  #255 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(P, 1)[0] or P):  #255 (line in Coconut source)
                    pass  #255 (line in Coconut source)
                else:  #255 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #255 (line in Coconut source)
            else:  #255 (line in Coconut source)
                _coconut.match_must_be_total(trail)  #255 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Located, 'Located', 2)  # type: _coconut_matched_fields  #257 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, P, 'P', 1)  # type: _coconut_matched_fields  #257 (line in Coconut source)
        if _coconut.isinstance(trail, Located) and _coconut.bool():  #257 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(Located)(trail))[0]  #257 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, P)  #257 (line in Coconut source)
            p = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_case_item_3))[0]  #257 (line in Coconut source)
            _coconut_case_trail_0 = _coconut.data_fields_tuple(_coconut.fields_of(Located)(trail))[1]  #257 (line in Coconut source)
            return f"M {_numbers(p)} {_trail_text(_coconut_case_trail_0)}"  #257 (line in Coconut source)


        raise _coconut.NotImplementedError  #255 (line in Coconut source)
else:  #255 (line in Coconut source)
    @_coconut_match_params('1 trail', {"trail": 'Located[Trail]', "return": 'str'})  #255 (line in Coconut source)
    def _placed_text(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #255 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #255 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #255 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #255 (line in Coconut source)
        if not _coconut_match_check_2:  #257 (line in Coconut source)
            if _coconut_match_args_len == 1:  #257 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #257 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Located if TYPE_CHECKING or _coconut_type(Located) is _coconut_type else _coconut_checkable(Located)):  #257 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Located, 'Located', 2)  # type: _coconut_matched_fields  #257 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #257 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_20[0]  #257 (line in Coconut source)
                        _coconut_match_set_name_trail = _coconut_match_temp_20[1]  #257 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_21, P if TYPE_CHECKING or _coconut_type(P) is _coconut_type else _coconut_checkable(P)):  #257 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, P, 'P', 1)  # type: _coconut_matched_fields  #257 (line in Coconut source)
                            if _coconut_match_temp_22 is not None:  #257 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_22[0]  #257 (line in Coconut source)
                                if not _coconut_match_kwargs:  #257 (line in Coconut source)
                                    _coconut_match_check_2 = True  #257 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #257 (line in Coconut source)
                                _coconut_match_check_2 = None  #257 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_21, P, 'P', 1, ())  #257 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #257 (line in Coconut source)
                        _coconut_match_check_2 = None  #257 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_19, Located, 'Located', 2, ())  #257 (line in Coconut source)
            if _coconut_match_check_2:  #257 (line in Coconut source)
                p = _coconut_match_set_name_p  #257 (line in Coconut source)
                trail = _coconut_match_set_name_trail  #257 (line in Coconut source)

                return f"M {_numbers(p)} {_trail_text(trail)}"  #257 (line in Coconut source)



        if not _coconut_match_check_2:  #255 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _placed_text', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #255 (line in Coconut source)




@_coconut_tco  #260 (line in Coconut source)
def _path_text(path: Path) -> str:  #260 (line in Coconut source)
    return _coconut_tail_call_of("".join(map(_placed_text, path.trails)).strip)()  #260 (line in Coconut source)


# attributes, from styles:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path_text)  #260 (line in Coconut source)


if TYPE_CHECKING:  #266 (line in Coconut source)
    def _spread(spread: SpreadMethod) -> str:  #266 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #266 (line in Coconut source)
            if _coconut.isinstance(spread, _coconut.unhandled_data_type(GradPad, 0)[0] or GradPad) or _coconut.isinstance(spread, _coconut.unhandled_data_type(GradReflect, 0)[0] or GradReflect) or _coconut.isinstance(spread, _coconut.unhandled_data_type(GradRepeat, 0)[0] or GradRepeat):  #266 (line in Coconut source)
                pass  #266 (line in Coconut source)
            else:  #266 (line in Coconut source)
                _coconut.match_must_be_total(spread)  #266 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, GradPad, 'GradPad', 0)  # type: _coconut_matched_fields  #268 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, GradReflect, 'GradReflect', 0)  # type: _coconut_matched_fields  #269 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, GradRepeat, 'GradRepeat', 0)  # type: _coconut_matched_fields  #270 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(GradPad, _coconut.typing.cast(GradPad, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #268 (line in Coconut source)
        if _coconut.is_instance(spread, _coconut_case_instance_1):  #268 (line in Coconut source)
            return "pad"  #268 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(GradReflect, _coconut.typing.cast(GradReflect, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #269 (line in Coconut source)
        if _coconut.is_instance(spread, _coconut_case_instance_2):  #269 (line in Coconut source)
            return "reflect"  #269 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(GradRepeat, _coconut.typing.cast(GradRepeat, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #270 (line in Coconut source)
        if _coconut.is_instance(spread, _coconut_case_instance_3):  #270 (line in Coconut source)
            return "repeat"  #270 (line in Coconut source)


        raise _coconut.NotImplementedError  #266 (line in Coconut source)
else:  #266 (line in Coconut source)
    @_coconut_match_params('1 spread', {"spread": 'SpreadMethod', "return": 'str'})  #266 (line in Coconut source)
    def _spread(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #266 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #266 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #266 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #266 (line in Coconut source)
        if not _coconut_match_check_3:  #268 (line in Coconut source)
            if _coconut_match_args_len == 1:  #268 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #268 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, GradPad if TYPE_CHECKING or _coconut_type(GradPad) is _coconut_type else _coconut_checkable(GradPad)):  #268 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, GradPad, 'GradPad', 0)  # type: _coconut_matched_fields  #268 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #268 (line in Coconut source)
                        if not _coconut_match_kwargs:  #268 (line in Coconut source)
                            _coconut_match_check_3 = True  #268 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #268 (line in Coconut source)
                        _coconut_match_check_3 = None  #268 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_23, GradPad, 'GradPad', 0, ())  #268 (line in Coconut source)
            if _coconut_match_check_3:  #268 (line in Coconut source)

                return "pad"  #268 (line in Coconut source)

        if not _coconut_match_check_3:  #269 (line in Coconut source)
            if _coconut_match_args_len == 1:  #269 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #269 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, GradReflect if TYPE_CHECKING or _coconut_type(GradReflect) is _coconut_type else _coconut_checkable(GradReflect)):  #269 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, GradReflect, 'GradReflect', 0)  # type: _coconut_matched_fields  #269 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #269 (line in Coconut source)
                        if not _coconut_match_kwargs:  #269 (line in Coconut source)
                            _coconut_match_check_3 = True  #269 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #269 (line in Coconut source)
                        _coconut_match_check_3 = None  #269 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_25, GradReflect, 'GradReflect', 0, ())  #269 (line in Coconut source)
            if _coconut_match_check_3:  #269 (line in Coconut source)

                return "reflect"  #269 (line in Coconut source)

        if not _coconut_match_check_3:  #270 (line in Coconut source)
            if _coconut_match_args_len == 1:  #270 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #270 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, GradRepeat if TYPE_CHECKING or _coconut_type(GradRepeat) is _coconut_type else _coconut_checkable(GradRepeat)):  #270 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, GradRepeat, 'GradRepeat', 0)  # type: _coconut_matched_fields  #270 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #270 (line in Coconut source)
                        if not _coconut_match_kwargs:  #270 (line in Coconut source)
                            _coconut_match_check_3 = True  #270 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #270 (line in Coconut source)
                        _coconut_match_check_3 = None  #270 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_27, GradRepeat, 'GradRepeat', 0, ())  #270 (line in Coconut source)
            if _coconut_match_check_3:  #270 (line in Coconut source)

                return "repeat"  #270 (line in Coconut source)



        if not _coconut_match_check_3:  #266 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _spread', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #266 (line in Coconut source)




@_coconut_tco  #273 (line in Coconut source)
def _stop(stop: GradientStop) -> Element:  #273 (line in Coconut source)
    colour, alpha = _rgb(stop.color)  #274 (line in Coconut source)
    return _coconut_tail_call_of(stop_)([(_coconut_op_U3c_U3c_U2d)(  #275 (line in Coconut source)
            Stop_color_, colour), (_coconut_op_U3c_U3c_U2d)(  #277 (line in Coconut source)
            Offset_, _number(stop.fraction)), (_coconut_op_U3c_U3c_U2d)(  #278 (line in Coconut source)
            Stop_opacity_, _number(alpha))])  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stop)  #273 (line in Coconut source)


if TYPE_CHECKING:  #284 (line in Coconut source)
    @_coconut_tco  #284 (line in Coconut source)
    def _gradient(key: str, texture: _coconut.typing.Optional[Texture]) -> Element:  #284 (line in Coconut source)
        """The definition of a gradient, if a texture has one."""  #284 (line in Coconut source)

        _coconut_case_fields_14 = _coconut_match_fields(None, LG, 'LG', 1)  # type: _coconut_matched_fields  #287 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, LGradient, 'LGradient', 5)  # type: _coconut_matched_fields  #287 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, P, 'P', 1)  # type: _coconut_matched_fields  #287 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, RG, 'RG', 1)  # type: _coconut_matched_fields  #297 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, RGradient, 'RGradient', 7)  # type: _coconut_matched_fields  #297 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, P, 'P', 1)  # type: _coconut_matched_fields  #297 (line in Coconut source)
        if _coconut.isinstance(texture, LG) and _coconut.bool():  #287 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(LG)(texture))[0]  #287 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, LGradient)  #287 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(LGradient)(_coconut_case_item_4))[1]  #287 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, P)  #287 (line in Coconut source)
            _coconut_case_item_6 = _coconut.data_fields_tuple(_coconut.fields_of(LGradient)(_coconut_case_item_4))[2]  #287 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, P)  #287 (line in Coconut source)
            _coconut_case_stops_0 = _coconut.data_fields_tuple(_coconut.fields_of(LGradient)(_coconut_case_item_4))[0]  #287 (line in Coconut source)
            start = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_case_item_5))[0]  #287 (line in Coconut source)
            end = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_case_item_6))[0]  #287 (line in Coconut source)
            _coconut_case_t_0 = _coconut.data_fields_tuple(_coconut.fields_of(LGradient)(_coconut_case_item_4))[3]  #287 (line in Coconut source)
            _coconut_case_spread_0 = _coconut.data_fields_tuple(_coconut.fields_of(LGradient)(_coconut_case_item_4))[4]  #287 (line in Coconut source)
            return linearGradient_([(_coconut_op_U3c_U3c_U2d)(  #287 (line in Coconut source)
                Id_, key), (_coconut_op_U3c_U3c_U2d)(  #288 (line in Coconut source)
                X1_, _number(start.x)), (_coconut_op_U3c_U3c_U2d)(  #289 (line in Coconut source)
                Y1_, _number(start.y)), (_coconut_op_U3c_U3c_U2d)(  #290 (line in Coconut source)
                X2_, _number(end.x)), (_coconut_op_U3c_U3c_U2d)(  #291 (line in Coconut source)
                Y2_, _number(end.y)), (_coconut_op_U3c_U3c_U2d)(  #292 (line in Coconut source)
                GradientTransform_, _matrix(_coconut_case_t_0)), (_coconut_op_U3c_U3c_U2d)(  #293 (line in Coconut source)
                GradientUnits_, "userSpaceOnUse"), (_coconut_op_U3c_U3c_U2d)(  #294 (line in Coconut source)
                SpreadMethod_, _spread(_coconut_case_spread_0))]  #295 (line in Coconut source)
                , *map(_stop, _coconut_case_stops_0))  #296 (line in Coconut source)
        if _coconut.isinstance(texture, RG) and _coconut.bool():  #297 (line in Coconut source)
            r0 = _coconut_sentinel  #297 (line in Coconut source)
            _coconut_case_item_7 = _coconut.data_fields_tuple(_coconut.fields_of(RG)(texture))[0]  #297 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, RGradient)  #297 (line in Coconut source)
            _coconut_case_item_8 = _coconut.data_fields_tuple(_coconut.fields_of(RGradient)(_coconut_case_item_7))[1]  #297 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, P)  #297 (line in Coconut source)
            _coconut_case_item_9 = _coconut.data_fields_tuple(_coconut.fields_of(RGradient)(_coconut_case_item_7))[3]  #297 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, P)  #297 (line in Coconut source)
            _coconut_case_stops_1 = _coconut.data_fields_tuple(_coconut.fields_of(RGradient)(_coconut_case_item_7))[0]  #297 (line in Coconut source)
            c0 = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_case_item_8))[0]  #297 (line in Coconut source)
            c1 = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_case_item_9))[0]  #297 (line in Coconut source)
            r1 = _coconut.data_fields_tuple(_coconut.fields_of(RGradient)(_coconut_case_item_7))[4]  #297 (line in Coconut source)
            _coconut_case_t_1 = _coconut.data_fields_tuple(_coconut.fields_of(RGradient)(_coconut_case_item_7))[5]  #297 (line in Coconut source)
            _coconut_case_spread_1 = _coconut.data_fields_tuple(_coconut.fields_of(RGradient)(_coconut_case_item_7))[6]  #297 (line in Coconut source)
            return radialGradient_([(_coconut_op_U3c_U3c_U2d)(  #297 (line in Coconut source)
                Id_, key), (_coconut_op_U3c_U3c_U2d)(  #298 (line in Coconut source)
                R_, _number(r1)), (_coconut_op_U3c_U3c_U2d)(  #299 (line in Coconut source)
                Cx_, _number(c1.x)), (_coconut_op_U3c_U3c_U2d)(  #300 (line in Coconut source)
                Cy_, _number(c1.y)), (_coconut_op_U3c_U3c_U2d)(  #301 (line in Coconut source)
                Fx_, _number(c0.x)), (_coconut_op_U3c_U3c_U2d)(  #302 (line in Coconut source)
                Fy_, _number(c0.y)), (_coconut_op_U3c_U3c_U2d)(  #303 (line in Coconut source)
                GradientTransform_, _matrix(_coconut_case_t_1)), (_coconut_op_U3c_U3c_U2d)(  #304 (line in Coconut source)
                GradientUnits_, "userSpaceOnUse"), (_coconut_op_U3c_U3c_U2d)(  #305 (line in Coconut source)
                SpreadMethod_, _spread(_coconut_case_spread_1))]  #306 (line in Coconut source)
                # an SVG gradient starts in the middle of the inner circle, which gets the first colour
                , *map(_stop, [  #308 (line in Coconut source)
                *(stop._replace(fraction=r0 / r1) for stop in _coconut_case_stops_1[:1]), *(  #309 (line in Coconut source)
                    stop._replace(fraction=(r0 + stop.fraction * (r1 - r0)) / r1)  #311 (line in Coconut source)
                    for stop in _coconut_case_stops_1)]))  #312 (line in Coconut source)
        return mempty  #315 (line in Coconut source)


else:  #284 (line in Coconut source)
    @_coconut_tco  #284 (line in Coconut source)
    @_coconut_match_params('2 key, texture', {"key": 'str', "texture": '_coconut.typing.Optional[Texture]', "return": 'Element'})  #284 (line in Coconut source)
    def _gradient(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #284 (line in Coconut source)
        """The definition of a gradient, if a texture has one."""  #284 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #284 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #284 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #284 (line in Coconut source)
        if not TYPE_CHECKING:  #284 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_sentinel  #284 (line in Coconut source)
        if not _coconut_match_check_4:  #287 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("key" not in _coconut_match_kwargs):  #287 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #287 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1]  #287 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, LG if TYPE_CHECKING or _coconut_type(LG) is _coconut_type else _coconut_checkable(LG)):  #287 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, LG, 'LG', 1)  # type: _coconut_matched_fields  #287 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #287 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_temp_31[0]  #287 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_32, LGradient if TYPE_CHECKING or _coconut_type(LGradient) is _coconut_type else _coconut_checkable(LGradient)):  #287 (line in Coconut source)
                            _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, LGradient, 'LGradient', 5)  # type: _coconut_matched_fields  #287 (line in Coconut source)
                            if _coconut_match_temp_33 is not None:  #287 (line in Coconut source)
                                _coconut_match_set_name_stops = _coconut_match_temp_33[0]  #287 (line in Coconut source)
                                _coconut_match_temp_34 = _coconut_match_temp_33[1]  #287 (line in Coconut source)
                                _coconut_match_temp_35 = _coconut_match_temp_33[2]  #287 (line in Coconut source)
                                _coconut_match_set_name_t = _coconut_match_temp_33[3]  #287 (line in Coconut source)
                                _coconut_match_set_name_spread = _coconut_match_temp_33[4]  #287 (line in Coconut source)
                                if (_coconut.isinstance(_coconut_match_temp_34, P if TYPE_CHECKING or _coconut_type(P) is _coconut_type else _coconut_checkable(P))) and (_coconut.isinstance(_coconut_match_temp_35, P if TYPE_CHECKING or _coconut_type(P) is _coconut_type else _coconut_checkable(P))):  #287 (line in Coconut source)
                                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_34, P, 'P', 1)  # type: _coconut_matched_fields  #287 (line in Coconut source)
                                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, P, 'P', 1)  # type: _coconut_matched_fields  #287 (line in Coconut source)
                                    if (_coconut_match_temp_29 is not None) and (_coconut_match_temp_36 is not None):  #287 (line in Coconut source)
                                        _coconut_match_set_name_start = _coconut_match_temp_29[0]  #287 (line in Coconut source)
                                        _coconut_match_set_name_end = _coconut_match_temp_36[0]  #287 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #287 (line in Coconut source)
                                            _coconut_match_check_4 = True  #287 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #287 (line in Coconut source)
                                        _coconut_match_check_4 = None  #287 (line in Coconut source)
                                        _coconut_match_left_out_4 = (_coconut_match_temp_34, P, 'P', 1, ())  #287 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #287 (line in Coconut source)
                                _coconut_match_check_4 = None  #287 (line in Coconut source)
                                _coconut_match_left_out_4 = (_coconut_match_temp_32, LGradient, 'LGradient', 5, ())  #287 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #287 (line in Coconut source)
                        _coconut_match_check_4 = None  #287 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_30, LG, 'LG', 1, ())  #287 (line in Coconut source)
            if _coconut_match_check_4:  #287 (line in Coconut source)
                key = _coconut_match_set_name_key  #287 (line in Coconut source)
                stops = _coconut_match_set_name_stops  #287 (line in Coconut source)
                start = _coconut_match_set_name_start  #287 (line in Coconut source)
                end = _coconut_match_set_name_end  #287 (line in Coconut source)
                t = _coconut_match_set_name_t  #287 (line in Coconut source)
                spread = _coconut_match_set_name_spread  #287 (line in Coconut source)

                return _coconut_tail_call_of(linearGradient_)([(_coconut_op_U3c_U3c_U2d)(  #287 (line in Coconut source)
                    Id_, key), (_coconut_op_U3c_U3c_U2d)(  #288 (line in Coconut source)
                    X1_, _number(start.x)), (_coconut_op_U3c_U3c_U2d)(  #289 (line in Coconut source)
                    Y1_, _number(start.y)), (_coconut_op_U3c_U3c_U2d)(  #290 (line in Coconut source)
                    X2_, _number(end.x)), (_coconut_op_U3c_U3c_U2d)(  #291 (line in Coconut source)
                    Y2_, _number(end.y)), (_coconut_op_U3c_U3c_U2d)(  #292 (line in Coconut source)
                    GradientTransform_, _matrix(t)), (_coconut_op_U3c_U3c_U2d)(  #293 (line in Coconut source)
                    GradientUnits_, "userSpaceOnUse"), (_coconut_op_U3c_U3c_U2d)(  #294 (line in Coconut source)
                    SpreadMethod_, _spread(spread))]  #295 (line in Coconut source)
                    , *map(_stop, stops))  #296 (line in Coconut source)

        if not _coconut_match_check_4:  #297 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("key" not in _coconut_match_kwargs):  #297 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #297 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1]  #297 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, RG if TYPE_CHECKING or _coconut_type(RG) is _coconut_type else _coconut_checkable(RG)):  #297 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, RG, 'RG', 1)  # type: _coconut_matched_fields  #297 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #297 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_temp_38[0]  #297 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_39, RGradient if TYPE_CHECKING or _coconut_type(RGradient) is _coconut_type else _coconut_checkable(RGradient)):  #297 (line in Coconut source)
                            _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, RGradient, 'RGradient', 7)  # type: _coconut_matched_fields  #297 (line in Coconut source)
                            if _coconut_match_temp_40 is not None:  #297 (line in Coconut source)
                                _coconut_match_set_name_stops = _coconut_match_temp_40[0]  #297 (line in Coconut source)
                                _coconut_match_temp_41 = _coconut_match_temp_40[1]  #297 (line in Coconut source)
                                _coconut_match_set_name_r0 = _coconut_match_temp_40[2]  #297 (line in Coconut source)
                                _coconut_match_temp_42 = _coconut_match_temp_40[3]  #297 (line in Coconut source)
                                _coconut_match_set_name_r1 = _coconut_match_temp_40[4]  #297 (line in Coconut source)
                                _coconut_match_set_name_t = _coconut_match_temp_40[5]  #297 (line in Coconut source)
                                _coconut_match_set_name_spread = _coconut_match_temp_40[6]  #297 (line in Coconut source)
                                if ((not TYPE_CHECKING and _coconut_match_temp_29 is _coconut_match_temp_41 or _coconut.isinstance(_coconut_match_temp_41, P if TYPE_CHECKING or _coconut_type(P) is _coconut_type else _coconut_checkable(P)))) and (_coconut.isinstance(_coconut_match_temp_42, P if TYPE_CHECKING or _coconut_type(P) is _coconut_type else _coconut_checkable(P))):  #297 (line in Coconut source)
                                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_41, P, 'P', 1) if TYPE_CHECKING or _coconut_match_temp_29 is not _coconut_match_temp_41 else _coconut_match_temp_41  # type: _coconut_matched_fields  #297 (line in Coconut source)
                                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_42, P, 'P', 1)  # type: _coconut_matched_fields  #297 (line in Coconut source)
                                    if (_coconut_match_temp_43 is not None) and (_coconut_match_temp_44 is not None):  #297 (line in Coconut source)
                                        _coconut_match_set_name_c0 = _coconut_match_temp_43[0]  #297 (line in Coconut source)
                                        _coconut_match_set_name_c1 = _coconut_match_temp_44[0]  #297 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #297 (line in Coconut source)
                                            _coconut_match_check_4 = True  #297 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_43 is None:  #297 (line in Coconut source)
                                        _coconut_match_check_4 = None  #297 (line in Coconut source)
                                        _coconut_match_left_out_4 = (_coconut_match_temp_41, P, 'P', 1, ())  #297 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_40 is None:  #297 (line in Coconut source)
                                _coconut_match_check_4 = None  #297 (line in Coconut source)
                                _coconut_match_left_out_4 = (_coconut_match_temp_39, RGradient, 'RGradient', 7, ())  #297 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #297 (line in Coconut source)
                        _coconut_match_check_4 = None  #297 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_37, RG, 'RG', 1, ())  #297 (line in Coconut source)
            if _coconut_match_check_4:  #297 (line in Coconut source)
                key = _coconut_match_set_name_key  #297 (line in Coconut source)
                stops = _coconut_match_set_name_stops  #297 (line in Coconut source)
                c0 = _coconut_match_set_name_c0  #297 (line in Coconut source)
                r0 = _coconut_match_set_name_r0  #297 (line in Coconut source)
                c1 = _coconut_match_set_name_c1  #297 (line in Coconut source)
                r1 = _coconut_match_set_name_r1  #297 (line in Coconut source)
                t = _coconut_match_set_name_t  #297 (line in Coconut source)
                spread = _coconut_match_set_name_spread  #297 (line in Coconut source)

                return _coconut_tail_call_of(radialGradient_)([(_coconut_op_U3c_U3c_U2d)(  #297 (line in Coconut source)
                    Id_, key), (_coconut_op_U3c_U3c_U2d)(  #298 (line in Coconut source)
                    R_, _number(r1)), (_coconut_op_U3c_U3c_U2d)(  #299 (line in Coconut source)
                    Cx_, _number(c1.x)), (_coconut_op_U3c_U3c_U2d)(  #300 (line in Coconut source)
                    Cy_, _number(c1.y)), (_coconut_op_U3c_U3c_U2d)(  #301 (line in Coconut source)
                    Fx_, _number(c0.x)), (_coconut_op_U3c_U3c_U2d)(  #302 (line in Coconut source)
                    Fy_, _number(c0.y)), (_coconut_op_U3c_U3c_U2d)(  #303 (line in Coconut source)
                    GradientTransform_, _matrix(t)), (_coconut_op_U3c_U3c_U2d)(  #304 (line in Coconut source)
                    GradientUnits_, "userSpaceOnUse"), (_coconut_op_U3c_U3c_U2d)(  #305 (line in Coconut source)
                    SpreadMethod_, _spread(spread))],  #306 (line in Coconut source)
                    *map(_stop, [  #308 (line in Coconut source)
                    *(stop._replace(fraction=r0 / r1) for stop in stops[:1]), *(  #309 (line in Coconut source)
                        stop._replace(fraction=(r0 + stop.fraction * (r1 - r0)) / r1)  #311 (line in Coconut source)
                        for stop in stops)]))  #312 (line in Coconut source)

        if not _coconut_match_check_4:  #315 (line in Coconut source)
            if _coconut_match_args_len == 2:  #315 (line in Coconut source)
                if not _coconut_match_kwargs:  #315 (line in Coconut source)
                    _coconut_match_check_4 = True  #315 (line in Coconut source)
            if _coconut_match_check_4:  #315 (line in Coconut source)

                return mempty  #315 (line in Coconut source)



        if not _coconut_match_check_4:  #284 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _gradient', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #284 (line in Coconut source)




if TYPE_CHECKING:  #318 (line in Coconut source)
    @_coconut_tco  #318 (line in Coconut source)
    def _paint(key: str, texture: Texture) -> (_coconut.typing.Tuple[str, float]):  #318 (line in Coconut source)
        """What's in an attribute like fill, and how opaque that is."""  #318 (line in Coconut source)

        _coconut_case_fields_20 = _coconut_match_fields(None, SC, 'SC', 1)  # type: _coconut_matched_fields  #321 (line in Coconut source)
        if _coconut.isinstance(texture, SC):  #321 (line in Coconut source)
            colour = _coconut.data_fields_tuple(_coconut.fields_of(SC)(texture))[0]  #321 (line in Coconut source)
            return _rgb(colour) if colour.alpha else ("none", 1)  #321 (line in Coconut source)
        return (f"url(#{key})", 1)  #322 (line in Coconut source)


else:  #318 (line in Coconut source)
    @_coconut_tco  #318 (line in Coconut source)
    @_coconut_match_params('2 key, texture', {"key": 'str', "texture": 'Texture', "return": '(_coconut.typing.Tuple[str, float])'})  #318 (line in Coconut source)
    def _paint(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #318 (line in Coconut source)
        """What's in an attribute like fill, and how opaque that is."""  #318 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #318 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #318 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #318 (line in Coconut source)
        if not _coconut_match_check_5:  #321 (line in Coconut source)
            if _coconut_match_args_len == 2:  #321 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1]  #321 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, SC if TYPE_CHECKING or _coconut_type(SC) is _coconut_type else _coconut_checkable(SC)):  #321 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, SC, 'SC', 1)  # type: _coconut_matched_fields  #321 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #321 (line in Coconut source)
                        _coconut_match_set_name_colour = _coconut_match_temp_46[0]  #321 (line in Coconut source)
                        if not _coconut_match_kwargs:  #321 (line in Coconut source)
                            _coconut_match_check_5 = True  #321 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_46 is None:  #321 (line in Coconut source)
                        _coconut_match_check_5 = None  #321 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_45, SC, 'SC', 1, ())  #321 (line in Coconut source)
            if _coconut_match_check_5:  #321 (line in Coconut source)
                colour = _coconut_match_set_name_colour  #321 (line in Coconut source)

                if colour.alpha:  #321 (line in Coconut source)
                    return _coconut_tail_call_of(_rgb)(colour)  #321 (line in Coconut source)
                return ("none", 1)  #321 (line in Coconut source)

        if not _coconut_match_check_5:  #322 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("key" not in _coconut_match_kwargs):  #322 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #322 (line in Coconut source)
                if not _coconut_match_kwargs:  #322 (line in Coconut source)
                    _coconut_match_check_5 = True  #322 (line in Coconut source)
            if _coconut_match_check_5:  #322 (line in Coconut source)
                key = _coconut_match_set_name_key  #322 (line in Coconut source)

                return (f"url(#{key})", 1)  #322 (line in Coconut source)



        if not _coconut_match_check_5:  #318 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _paint', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_5)  #318 (line in Coconut source)




@_coconut_tco  #325 (line in Coconut source)
def _part(style: Style, kind: type, func: _coconut.typing.Callable[[T.Any], T.Any], default: T.Any) -> T.Any:  #325 (line in Coconut source)
    _coconut_case_match_to_0 = getAttr(kind, style)  #326 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #327 (line in Coconut source)
    if TYPE_CHECKING:  #327 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #327 (line in Coconut source)
        x = _coconut.unmatched  #327 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #327 (line in Coconut source)
        _coconut_match_temp_47 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #327 (line in Coconut source)
        if _coconut_match_temp_47 is not None:  #327 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_47[0]  #327 (line in Coconut source)
            _coconut_case_match_check_0 = True  #327 (line in Coconut source)
    if _coconut_case_match_check_0:  #327 (line in Coconut source)
        x = _coconut_match_set_name_x  #327 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #327 (line in Coconut source)
        return _coconut_tail_call_of(func)(x)  #328 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #329 (line in Coconut source)
        return default  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_part)  #325 (line in Coconut source)


def _faded(opacity: float, tag: AttrTag) -> T.List[Attribute]:  #333 (line in Coconut source)
    return ([(_coconut_op_U3c_U3c_U2d)(tag, _number(opacity)),] if opacity != 1 else [])  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_faded)  #333 (line in Coconut source)


def _fill_attributes(key: str, style: Style, texture: Texture) -> T.List[Attribute]:  #338 (line in Coconut source)
    paint, alpha = _paint(key, texture)  #339 (line in Coconut source)
    return [(_coconut_op_U3c_U3c_U2d)(  #340 (line in Coconut source)
        Fill_, paint),  #341 (line in Coconut source)
        *_faded(alpha * _part(style, FillOpacity, ((lambda _coconut_obj: _coconut_obj.getFillOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getFillOpacity")), 1), Fill_opacity_)]  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fill_attributes)  #338 (line in Coconut source)


if TYPE_CHECKING:  #346 (line in Coconut source)
    def _cap(cap: LineCap) -> T.List[Attribute]:  #346 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #346 (line in Coconut source)
            if _coconut.isinstance(cap, _coconut.unhandled_data_type(LineCapButt, 0)[0] or LineCapButt) or _coconut.isinstance(cap, _coconut.unhandled_data_type(LineCapRound, 0)[0] or LineCapRound) or _coconut.isinstance(cap, _coconut.unhandled_data_type(LineCapSquare, 0)[0] or LineCapSquare):  #346 (line in Coconut source)
                pass  #346 (line in Coconut source)
            else:  #346 (line in Coconut source)
                _coconut.match_must_be_total(cap)  #346 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, LineCapButt, 'LineCapButt', 0)  # type: _coconut_matched_fields  #348 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, LineCapRound, 'LineCapRound', 0)  # type: _coconut_matched_fields  #349 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, LineCapSquare, 'LineCapSquare', 0)  # type: _coconut_matched_fields  #350 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(LineCapButt, _coconut.typing.cast(LineCapButt, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #348 (line in Coconut source)
        if _coconut.is_instance(cap, _coconut_case_instance_4):  #348 (line in Coconut source)
            return []  #348 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(LineCapRound, _coconut.typing.cast(LineCapRound, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #349 (line in Coconut source)
        if _coconut.is_instance(cap, _coconut_case_instance_5):  #349 (line in Coconut source)
            return [(_coconut_op_U3c_U3c_U2d)(Stroke_linecap_, "round"),]  #349 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(LineCapSquare, _coconut.typing.cast(LineCapSquare, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #350 (line in Coconut source)
        if _coconut.is_instance(cap, _coconut_case_instance_6):  #350 (line in Coconut source)
            return [(_coconut_op_U3c_U3c_U2d)(Stroke_linecap_, "square"),]  #350 (line in Coconut source)


        raise _coconut.NotImplementedError  #346 (line in Coconut source)
else:  #346 (line in Coconut source)
    @_coconut_match_params('1 cap', {"cap": 'LineCap', "return": 'T.List[Attribute]'})  #346 (line in Coconut source)
    def _cap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #346 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #346 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #346 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #346 (line in Coconut source)
        if not _coconut_match_check_6:  #348 (line in Coconut source)
            if _coconut_match_args_len == 1:  #348 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #348 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, LineCapButt if TYPE_CHECKING or _coconut_type(LineCapButt) is _coconut_type else _coconut_checkable(LineCapButt)):  #348 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_48, LineCapButt, 'LineCapButt', 0)  # type: _coconut_matched_fields  #348 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #348 (line in Coconut source)
                        if not _coconut_match_kwargs:  #348 (line in Coconut source)
                            _coconut_match_check_6 = True  #348 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_49 is None:  #348 (line in Coconut source)
                        _coconut_match_check_6 = None  #348 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_48, LineCapButt, 'LineCapButt', 0, ())  #348 (line in Coconut source)
            if _coconut_match_check_6:  #348 (line in Coconut source)

                return []  #348 (line in Coconut source)

        if not _coconut_match_check_6:  #349 (line in Coconut source)
            if _coconut_match_args_len == 1:  #349 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0]  #349 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, LineCapRound if TYPE_CHECKING or _coconut_type(LineCapRound) is _coconut_type else _coconut_checkable(LineCapRound)):  #349 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_50, LineCapRound, 'LineCapRound', 0)  # type: _coconut_matched_fields  #349 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #349 (line in Coconut source)
                        if not _coconut_match_kwargs:  #349 (line in Coconut source)
                            _coconut_match_check_6 = True  #349 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_51 is None:  #349 (line in Coconut source)
                        _coconut_match_check_6 = None  #349 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_50, LineCapRound, 'LineCapRound', 0, ())  #349 (line in Coconut source)
            if _coconut_match_check_6:  #349 (line in Coconut source)

                return [(_coconut_op_U3c_U3c_U2d)(Stroke_linecap_, "round"),]  #349 (line in Coconut source)

        if not _coconut_match_check_6:  #350 (line in Coconut source)
            if _coconut_match_args_len == 1:  #350 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0]  #350 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_52, LineCapSquare if TYPE_CHECKING or _coconut_type(LineCapSquare) is _coconut_type else _coconut_checkable(LineCapSquare)):  #350 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_52, LineCapSquare, 'LineCapSquare', 0)  # type: _coconut_matched_fields  #350 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #350 (line in Coconut source)
                        if not _coconut_match_kwargs:  #350 (line in Coconut source)
                            _coconut_match_check_6 = True  #350 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_53 is None:  #350 (line in Coconut source)
                        _coconut_match_check_6 = None  #350 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_52, LineCapSquare, 'LineCapSquare', 0, ())  #350 (line in Coconut source)
            if _coconut_match_check_6:  #350 (line in Coconut source)

                return [(_coconut_op_U3c_U3c_U2d)(Stroke_linecap_, "square"),]  #350 (line in Coconut source)



        if not _coconut_match_check_6:  #346 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _cap', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_6)  #346 (line in Coconut source)




if TYPE_CHECKING:  #353 (line in Coconut source)
    def _join(join: LineJoin) -> T.List[Attribute]:  #353 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #353 (line in Coconut source)
            if _coconut.isinstance(join, _coconut.unhandled_data_type(LineJoinMiter, 0)[0] or LineJoinMiter) or _coconut.isinstance(join, _coconut.unhandled_data_type(LineJoinRound, 0)[0] or LineJoinRound) or _coconut.isinstance(join, _coconut.unhandled_data_type(LineJoinBevel, 0)[0] or LineJoinBevel):  #353 (line in Coconut source)
                pass  #353 (line in Coconut source)
            else:  #353 (line in Coconut source)
                _coconut.match_must_be_total(join)  #353 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, LineJoinMiter, 'LineJoinMiter', 0)  # type: _coconut_matched_fields  #355 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, LineJoinRound, 'LineJoinRound', 0)  # type: _coconut_matched_fields  #356 (line in Coconut source)
        _coconut_case_fields_26 = _coconut_match_fields(None, LineJoinBevel, 'LineJoinBevel', 0)  # type: _coconut_matched_fields  #357 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(LineJoinMiter, _coconut.typing.cast(LineJoinMiter, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #355 (line in Coconut source)
        if _coconut.is_instance(join, _coconut_case_instance_7):  #355 (line in Coconut source)
            return []  #355 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(LineJoinRound, _coconut.typing.cast(LineJoinRound, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #356 (line in Coconut source)
        if _coconut.is_instance(join, _coconut_case_instance_8):  #356 (line in Coconut source)
            return [(_coconut_op_U3c_U3c_U2d)(Stroke_linejoin_, "round"),]  #356 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(LineJoinBevel, _coconut.typing.cast(LineJoinBevel, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #357 (line in Coconut source)
        if _coconut.is_instance(join, _coconut_case_instance_9):  #357 (line in Coconut source)
            return [(_coconut_op_U3c_U3c_U2d)(Stroke_linejoin_, "bevel"),]  #357 (line in Coconut source)


        raise _coconut.NotImplementedError  #353 (line in Coconut source)
else:  #353 (line in Coconut source)
    @_coconut_match_params('1 join', {"join": 'LineJoin', "return": 'T.List[Attribute]'})  #353 (line in Coconut source)
    def _join(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #353 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #353 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #353 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #353 (line in Coconut source)
        if not _coconut_match_check_7:  #355 (line in Coconut source)
            if _coconut_match_args_len == 1:  #355 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0]  #355 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, LineJoinMiter if TYPE_CHECKING or _coconut_type(LineJoinMiter) is _coconut_type else _coconut_checkable(LineJoinMiter)):  #355 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_54, LineJoinMiter, 'LineJoinMiter', 0)  # type: _coconut_matched_fields  #355 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #355 (line in Coconut source)
                        if not _coconut_match_kwargs:  #355 (line in Coconut source)
                            _coconut_match_check_7 = True  #355 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_55 is None:  #355 (line in Coconut source)
                        _coconut_match_check_7 = None  #355 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_54, LineJoinMiter, 'LineJoinMiter', 0, ())  #355 (line in Coconut source)
            if _coconut_match_check_7:  #355 (line in Coconut source)

                return []  #355 (line in Coconut source)

        if not _coconut_match_check_7:  #356 (line in Coconut source)
            if _coconut_match_args_len == 1:  #356 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0]  #356 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, LineJoinRound if TYPE_CHECKING or _coconut_type(LineJoinRound) is _coconut_type else _coconut_checkable(LineJoinRound)):  #356 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_temp_56, LineJoinRound, 'LineJoinRound', 0)  # type: _coconut_matched_fields  #356 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #356 (line in Coconut source)
                        if not _coconut_match_kwargs:  #356 (line in Coconut source)
                            _coconut_match_check_7 = True  #356 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_57 is None:  #356 (line in Coconut source)
                        _coconut_match_check_7 = None  #356 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_56, LineJoinRound, 'LineJoinRound', 0, ())  #356 (line in Coconut source)
            if _coconut_match_check_7:  #356 (line in Coconut source)

                return [(_coconut_op_U3c_U3c_U2d)(Stroke_linejoin_, "round"),]  #356 (line in Coconut source)

        if not _coconut_match_check_7:  #357 (line in Coconut source)
            if _coconut_match_args_len == 1:  #357 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0]  #357 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_58, LineJoinBevel if TYPE_CHECKING or _coconut_type(LineJoinBevel) is _coconut_type else _coconut_checkable(LineJoinBevel)):  #357 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_58, LineJoinBevel, 'LineJoinBevel', 0)  # type: _coconut_matched_fields  #357 (line in Coconut source)
                    if _coconut_match_temp_59 is not None:  #357 (line in Coconut source)
                        if not _coconut_match_kwargs:  #357 (line in Coconut source)
                            _coconut_match_check_7 = True  #357 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_59 is None:  #357 (line in Coconut source)
                        _coconut_match_check_7 = None  #357 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_58, LineJoinBevel, 'LineJoinBevel', 0, ())  #357 (line in Coconut source)
            if _coconut_match_check_7:  #357 (line in Coconut source)

                return [(_coconut_op_U3c_U3c_U2d)(Stroke_linejoin_, "bevel"),]  #357 (line in Coconut source)



        if not _coconut_match_check_7:  #353 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _join', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_7 is None and _coconut_match_left_out_7)  #353 (line in Coconut source)




def _line_attributes(key: str, style: Style) -> T.List[Attribute]:  #360 (line in Coconut source)
    width = _part(style, LineWidth, ((lambda _coconut_obj: _coconut_obj.getLineWidth) if TYPE_CHECKING else _coconut.operator.attrgetter("getLineWidth")), 0)  #361 (line in Coconut source)
    if not width:  #362 (line in Coconut source)
        return [(_coconut_op_U3c_U3c_U2d)(Stroke_, "none"),]  #363 (line in Coconut source)
    paint, alpha = _part(  #364 (line in Coconut source)
        style, LineTexture, lambda x: _paint(key, x.getLineTexture), ("rgb(0,0,0)", 1))  #365 (line in Coconut source)
    lengths, offset = _part(style, Dashing, lambda x: (x.lengths, x.offset), ((), 0))  #367 (line in Coconut source)
    return [  #368 (line in Coconut source)
        *([(_coconut_op_U3c_U3c_U2d)(Stroke_, paint),] if paint != "rgb(0,0,0)" else []),  #369 (line in Coconut source)
        *_faded(  #370 (line in Coconut source)
            alpha * _part(style, StrokeOpacity, ((lambda _coconut_obj: _coconut_obj.getStrokeOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getStrokeOpacity")), 1), Stroke_opacity_)  #371 (line in Coconut source)
        , (_coconut_op_U3c_U3c_U2d)(  #372 (line in Coconut source)
        Stroke_width_, _number(width)),  #373 (line in Coconut source)
        *_cap((view)(_lineCap, style)),  #374 (line in Coconut source)
        *_join((view)(_lineJoin, style)),  #375 (line in Coconut source)
        *_part(style, LineMiterLimit, lambda x: ([(_coconut_op_U3c_U3c_U2d)(  #376 (line in Coconut source)
            Stroke_miterlimit_, _number(x.getLineMiterLimit)),]  #377 (line in Coconut source)
            if x.getLineMiterLimit != 10  #378 (line in Coconut source)
            else []), []), *(  #379 (line in Coconut source)
            [(_coconut_op_U3c_U3c_U2d)(  #382 (line in Coconut source)
                Stroke_dasharray_, _numbers(lengths)), (_coconut_op_U3c_U3c_U2d)(  #383 (line in Coconut source)
                Stroke_dashoffset_, _number(offset))]  #384 (line in Coconut source)
            if lengths  #386 (line in Coconut source)
            else [])]  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line_attributes)  #360 (line in Coconut source)


if TYPE_CHECKING:  #392 (line in Coconut source)
    def _weight(weight: FontWeight) -> str:  #392 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #392 (line in Coconut source)
            if _coconut.isinstance(weight, _coconut.unhandled_data_type(FontWeightNormal, 0)[0] or FontWeightNormal) or _coconut.isinstance(weight, _coconut.unhandled_data_type(FontWeightBold, 0)[0] or FontWeightBold) or _coconut.isinstance(weight, _coconut.unhandled_data_type(FontWeightBolder, 0)[0] or FontWeightBolder) or _coconut.isinstance(weight, _coconut.unhandled_data_type(FontWeightLighter, 0)[0] or FontWeightLighter) or _coconut.isinstance(weight, _coconut.unhandled_data_type(FontWeightThin, 0)[0] or FontWeightThin) or _coconut.isinstance(weight, _coconut.unhandled_data_type(FontWeightUltraLight, 0)[0] or FontWeightUltraLight) or _coconut.isinstance(weight, _coconut.unhandled_data_type(FontWeightLight, 0)[0] or FontWeightLight) or _coconut.isinstance(weight, _coconut.unhandled_data_type(FontWeightMedium, 0)[0] or FontWeightMedium) or _coconut.isinstance(weight, _coconut.unhandled_data_type(FontWeightSemiBold, 0)[0] or FontWeightSemiBold) or _coconut.isinstance(weight, _coconut.unhandled_data_type(FontWeightUltraBold, 0)[0] or FontWeightUltraBold) or _coconut.isinstance(weight, _coconut.unhandled_data_type(FontWeightHeavy, 0)[0] or FontWeightHeavy):  #392 (line in Coconut source)
                pass  #392 (line in Coconut source)
            else:  #392 (line in Coconut source)
                _coconut.match_must_be_total(weight)  #392 (line in Coconut source)
        _coconut_case_fields_27 = _coconut_match_fields(None, FontWeightNormal, 'FontWeightNormal', 0)  # type: _coconut_matched_fields  #394 (line in Coconut source)
        _coconut_case_fields_28 = _coconut_match_fields(None, FontWeightBold, 'FontWeightBold', 0)  # type: _coconut_matched_fields  #395 (line in Coconut source)
        _coconut_case_fields_29 = _coconut_match_fields(None, FontWeightBolder, 'FontWeightBolder', 0)  # type: _coconut_matched_fields  #396 (line in Coconut source)
        _coconut_case_fields_30 = _coconut_match_fields(None, FontWeightLighter, 'FontWeightLighter', 0)  # type: _coconut_matched_fields  #397 (line in Coconut source)
        _coconut_case_fields_31 = _coconut_match_fields(None, FontWeightThin, 'FontWeightThin', 0)  # type: _coconut_matched_fields  #398 (line in Coconut source)
        _coconut_case_fields_32 = _coconut_match_fields(None, FontWeightUltraLight, 'FontWeightUltraLight', 0)  # type: _coconut_matched_fields  #399 (line in Coconut source)
        _coconut_case_fields_33 = _coconut_match_fields(None, FontWeightLight, 'FontWeightLight', 0)  # type: _coconut_matched_fields  #400 (line in Coconut source)
        _coconut_case_fields_34 = _coconut_match_fields(None, FontWeightMedium, 'FontWeightMedium', 0)  # type: _coconut_matched_fields  #401 (line in Coconut source)
        _coconut_case_fields_35 = _coconut_match_fields(None, FontWeightSemiBold, 'FontWeightSemiBold', 0)  # type: _coconut_matched_fields  #402 (line in Coconut source)
        _coconut_case_fields_36 = _coconut_match_fields(None, FontWeightUltraBold, 'FontWeightUltraBold', 0)  # type: _coconut_matched_fields  #403 (line in Coconut source)
        _coconut_case_fields_37 = _coconut_match_fields(None, FontWeightHeavy, 'FontWeightHeavy', 0)  # type: _coconut_matched_fields  #404 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(FontWeightNormal, _coconut.typing.cast(FontWeightNormal, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #394 (line in Coconut source)
        if _coconut.is_instance(weight, _coconut_case_instance_10):  #394 (line in Coconut source)
            return "normal"  #394 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(FontWeightBold, _coconut.typing.cast(FontWeightBold, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #395 (line in Coconut source)
        if _coconut.is_instance(weight, _coconut_case_instance_11):  #395 (line in Coconut source)
            return "bold"  #395 (line in Coconut source)
        _coconut_case_instance_12 = _coconut.instance_of(FontWeightBolder, _coconut.typing.cast(FontWeightBolder, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #396 (line in Coconut source)
        if _coconut.is_instance(weight, _coconut_case_instance_12):  #396 (line in Coconut source)
            return "bolder"  #396 (line in Coconut source)
        _coconut_case_instance_13 = _coconut.instance_of(FontWeightLighter, _coconut.typing.cast(FontWeightLighter, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #397 (line in Coconut source)
        if _coconut.is_instance(weight, _coconut_case_instance_13):  #397 (line in Coconut source)
            return "lighter"  #397 (line in Coconut source)
        _coconut_case_instance_14 = _coconut.instance_of(FontWeightThin, _coconut.typing.cast(FontWeightThin, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #398 (line in Coconut source)
        if _coconut.is_instance(weight, _coconut_case_instance_14):  #398 (line in Coconut source)
            return "100"  #398 (line in Coconut source)
        _coconut_case_instance_15 = _coconut.instance_of(FontWeightUltraLight, _coconut.typing.cast(FontWeightUltraLight, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #399 (line in Coconut source)
        if _coconut.is_instance(weight, _coconut_case_instance_15):  #399 (line in Coconut source)
            return "200"  #399 (line in Coconut source)
        _coconut_case_instance_16 = _coconut.instance_of(FontWeightLight, _coconut.typing.cast(FontWeightLight, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #400 (line in Coconut source)
        if _coconut.is_instance(weight, _coconut_case_instance_16):  #400 (line in Coconut source)
            return "300"  #400 (line in Coconut source)
        _coconut_case_instance_17 = _coconut.instance_of(FontWeightMedium, _coconut.typing.cast(FontWeightMedium, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #401 (line in Coconut source)
        if _coconut.is_instance(weight, _coconut_case_instance_17):  #401 (line in Coconut source)
            return "400"  #401 (line in Coconut source)
        _coconut_case_instance_18 = _coconut.instance_of(FontWeightSemiBold, _coconut.typing.cast(FontWeightSemiBold, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #402 (line in Coconut source)
        if _coconut.is_instance(weight, _coconut_case_instance_18):  #402 (line in Coconut source)
            return "600"  #402 (line in Coconut source)
        _coconut_case_instance_19 = _coconut.instance_of(FontWeightUltraBold, _coconut.typing.cast(FontWeightUltraBold, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #403 (line in Coconut source)
        if _coconut.is_instance(weight, _coconut_case_instance_19):  #403 (line in Coconut source)
            return "800"  #403 (line in Coconut source)
        _coconut_case_instance_20 = _coconut.instance_of(FontWeightHeavy, _coconut.typing.cast(FontWeightHeavy, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #404 (line in Coconut source)
        if _coconut.is_instance(weight, _coconut_case_instance_20):  #404 (line in Coconut source)
            return "900"  #404 (line in Coconut source)


        raise _coconut.NotImplementedError  #392 (line in Coconut source)
else:  #392 (line in Coconut source)
    @_coconut_match_params('1 weight', {"weight": 'FontWeight', "return": 'str'})  #392 (line in Coconut source)
    def _weight(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #392 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #392 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #392 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #392 (line in Coconut source)
        if not _coconut_match_check_8:  #394 (line in Coconut source)
            if _coconut_match_args_len == 1:  #394 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0]  #394 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, FontWeightNormal if TYPE_CHECKING or _coconut_type(FontWeightNormal) is _coconut_type else _coconut_checkable(FontWeightNormal)):  #394 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_fields(_coconut_match_temp_60, FontWeightNormal, 'FontWeightNormal', 0)  # type: _coconut_matched_fields  #394 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #394 (line in Coconut source)
                        if not _coconut_match_kwargs:  #394 (line in Coconut source)
                            _coconut_match_check_8 = True  #394 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_61 is None:  #394 (line in Coconut source)
                        _coconut_match_check_8 = None  #394 (line in Coconut source)
                        _coconut_match_left_out_8 = (_coconut_match_temp_60, FontWeightNormal, 'FontWeightNormal', 0, ())  #394 (line in Coconut source)
            if _coconut_match_check_8:  #394 (line in Coconut source)

                return "normal"  #394 (line in Coconut source)

        if not _coconut_match_check_8:  #395 (line in Coconut source)
            if _coconut_match_args_len == 1:  #395 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0]  #395 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_62, FontWeightBold if TYPE_CHECKING or _coconut_type(FontWeightBold) is _coconut_type else _coconut_checkable(FontWeightBold)):  #395 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_fields(_coconut_match_temp_62, FontWeightBold, 'FontWeightBold', 0)  # type: _coconut_matched_fields  #395 (line in Coconut source)
                    if _coconut_match_temp_63 is not None:  #395 (line in Coconut source)
                        if not _coconut_match_kwargs:  #395 (line in Coconut source)
                            _coconut_match_check_8 = True  #395 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_63 is None:  #395 (line in Coconut source)
                        _coconut_match_check_8 = None  #395 (line in Coconut source)
                        _coconut_match_left_out_8 = (_coconut_match_temp_62, FontWeightBold, 'FontWeightBold', 0, ())  #395 (line in Coconut source)
            if _coconut_match_check_8:  #395 (line in Coconut source)

                return "bold"  #395 (line in Coconut source)

        if not _coconut_match_check_8:  #396 (line in Coconut source)
            if _coconut_match_args_len == 1:  #396 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0]  #396 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_64, FontWeightBolder if TYPE_CHECKING or _coconut_type(FontWeightBolder) is _coconut_type else _coconut_checkable(FontWeightBolder)):  #396 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_fields(_coconut_match_temp_64, FontWeightBolder, 'FontWeightBolder', 0)  # type: _coconut_matched_fields  #396 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #396 (line in Coconut source)
                        if not _coconut_match_kwargs:  #396 (line in Coconut source)
                            _coconut_match_check_8 = True  #396 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_65 is None:  #396 (line in Coconut source)
                        _coconut_match_check_8 = None  #396 (line in Coconut source)
                        _coconut_match_left_out_8 = (_coconut_match_temp_64, FontWeightBolder, 'FontWeightBolder', 0, ())  #396 (line in Coconut source)
            if _coconut_match_check_8:  #396 (line in Coconut source)

                return "bolder"  #396 (line in Coconut source)

        if not _coconut_match_check_8:  #397 (line in Coconut source)
            if _coconut_match_args_len == 1:  #397 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0]  #397 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_66, FontWeightLighter if TYPE_CHECKING or _coconut_type(FontWeightLighter) is _coconut_type else _coconut_checkable(FontWeightLighter)):  #397 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_fields(_coconut_match_temp_66, FontWeightLighter, 'FontWeightLighter', 0)  # type: _coconut_matched_fields  #397 (line in Coconut source)
                    if _coconut_match_temp_67 is not None:  #397 (line in Coconut source)
                        if not _coconut_match_kwargs:  #397 (line in Coconut source)
                            _coconut_match_check_8 = True  #397 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_67 is None:  #397 (line in Coconut source)
                        _coconut_match_check_8 = None  #397 (line in Coconut source)
                        _coconut_match_left_out_8 = (_coconut_match_temp_66, FontWeightLighter, 'FontWeightLighter', 0, ())  #397 (line in Coconut source)
            if _coconut_match_check_8:  #397 (line in Coconut source)

                return "lighter"  #397 (line in Coconut source)

        if not _coconut_match_check_8:  #398 (line in Coconut source)
            if _coconut_match_args_len == 1:  #398 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[0]  #398 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_68, FontWeightThin if TYPE_CHECKING or _coconut_type(FontWeightThin) is _coconut_type else _coconut_checkable(FontWeightThin)):  #398 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_fields(_coconut_match_temp_68, FontWeightThin, 'FontWeightThin', 0)  # type: _coconut_matched_fields  #398 (line in Coconut source)
                    if _coconut_match_temp_69 is not None:  #398 (line in Coconut source)
                        if not _coconut_match_kwargs:  #398 (line in Coconut source)
                            _coconut_match_check_8 = True  #398 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_69 is None:  #398 (line in Coconut source)
                        _coconut_match_check_8 = None  #398 (line in Coconut source)
                        _coconut_match_left_out_8 = (_coconut_match_temp_68, FontWeightThin, 'FontWeightThin', 0, ())  #398 (line in Coconut source)
            if _coconut_match_check_8:  #398 (line in Coconut source)

                return "100"  #398 (line in Coconut source)

        if not _coconut_match_check_8:  #399 (line in Coconut source)
            if _coconut_match_args_len == 1:  #399 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0]  #399 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_70, FontWeightUltraLight if TYPE_CHECKING or _coconut_type(FontWeightUltraLight) is _coconut_type else _coconut_checkable(FontWeightUltraLight)):  #399 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_fields(_coconut_match_temp_70, FontWeightUltraLight, 'FontWeightUltraLight', 0)  # type: _coconut_matched_fields  #399 (line in Coconut source)
                    if _coconut_match_temp_71 is not None:  #399 (line in Coconut source)
                        if not _coconut_match_kwargs:  #399 (line in Coconut source)
                            _coconut_match_check_8 = True  #399 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_71 is None:  #399 (line in Coconut source)
                        _coconut_match_check_8 = None  #399 (line in Coconut source)
                        _coconut_match_left_out_8 = (_coconut_match_temp_70, FontWeightUltraLight, 'FontWeightUltraLight', 0, ())  #399 (line in Coconut source)
            if _coconut_match_check_8:  #399 (line in Coconut source)

                return "200"  #399 (line in Coconut source)

        if not _coconut_match_check_8:  #400 (line in Coconut source)
            if _coconut_match_args_len == 1:  #400 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[0]  #400 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_72, FontWeightLight if TYPE_CHECKING or _coconut_type(FontWeightLight) is _coconut_type else _coconut_checkable(FontWeightLight)):  #400 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_fields(_coconut_match_temp_72, FontWeightLight, 'FontWeightLight', 0)  # type: _coconut_matched_fields  #400 (line in Coconut source)
                    if _coconut_match_temp_73 is not None:  #400 (line in Coconut source)
                        if not _coconut_match_kwargs:  #400 (line in Coconut source)
                            _coconut_match_check_8 = True  #400 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_73 is None:  #400 (line in Coconut source)
                        _coconut_match_check_8 = None  #400 (line in Coconut source)
                        _coconut_match_left_out_8 = (_coconut_match_temp_72, FontWeightLight, 'FontWeightLight', 0, ())  #400 (line in Coconut source)
            if _coconut_match_check_8:  #400 (line in Coconut source)

                return "300"  #400 (line in Coconut source)

        if not _coconut_match_check_8:  #401 (line in Coconut source)
            if _coconut_match_args_len == 1:  #401 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[0]  #401 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_74, FontWeightMedium if TYPE_CHECKING or _coconut_type(FontWeightMedium) is _coconut_type else _coconut_checkable(FontWeightMedium)):  #401 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_fields(_coconut_match_temp_74, FontWeightMedium, 'FontWeightMedium', 0)  # type: _coconut_matched_fields  #401 (line in Coconut source)
                    if _coconut_match_temp_75 is not None:  #401 (line in Coconut source)
                        if not _coconut_match_kwargs:  #401 (line in Coconut source)
                            _coconut_match_check_8 = True  #401 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_75 is None:  #401 (line in Coconut source)
                        _coconut_match_check_8 = None  #401 (line in Coconut source)
                        _coconut_match_left_out_8 = (_coconut_match_temp_74, FontWeightMedium, 'FontWeightMedium', 0, ())  #401 (line in Coconut source)
            if _coconut_match_check_8:  #401 (line in Coconut source)

                return "400"  #401 (line in Coconut source)

        if not _coconut_match_check_8:  #402 (line in Coconut source)
            if _coconut_match_args_len == 1:  #402 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0]  #402 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_76, FontWeightSemiBold if TYPE_CHECKING or _coconut_type(FontWeightSemiBold) is _coconut_type else _coconut_checkable(FontWeightSemiBold)):  #402 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_fields(_coconut_match_temp_76, FontWeightSemiBold, 'FontWeightSemiBold', 0)  # type: _coconut_matched_fields  #402 (line in Coconut source)
                    if _coconut_match_temp_77 is not None:  #402 (line in Coconut source)
                        if not _coconut_match_kwargs:  #402 (line in Coconut source)
                            _coconut_match_check_8 = True  #402 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_77 is None:  #402 (line in Coconut source)
                        _coconut_match_check_8 = None  #402 (line in Coconut source)
                        _coconut_match_left_out_8 = (_coconut_match_temp_76, FontWeightSemiBold, 'FontWeightSemiBold', 0, ())  #402 (line in Coconut source)
            if _coconut_match_check_8:  #402 (line in Coconut source)

                return "600"  #402 (line in Coconut source)

        if not _coconut_match_check_8:  #403 (line in Coconut source)
            if _coconut_match_args_len == 1:  #403 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[0]  #403 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_78, FontWeightUltraBold if TYPE_CHECKING or _coconut_type(FontWeightUltraBold) is _coconut_type else _coconut_checkable(FontWeightUltraBold)):  #403 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_fields(_coconut_match_temp_78, FontWeightUltraBold, 'FontWeightUltraBold', 0)  # type: _coconut_matched_fields  #403 (line in Coconut source)
                    if _coconut_match_temp_79 is not None:  #403 (line in Coconut source)
                        if not _coconut_match_kwargs:  #403 (line in Coconut source)
                            _coconut_match_check_8 = True  #403 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_79 is None:  #403 (line in Coconut source)
                        _coconut_match_check_8 = None  #403 (line in Coconut source)
                        _coconut_match_left_out_8 = (_coconut_match_temp_78, FontWeightUltraBold, 'FontWeightUltraBold', 0, ())  #403 (line in Coconut source)
            if _coconut_match_check_8:  #403 (line in Coconut source)

                return "800"  #403 (line in Coconut source)

        if not _coconut_match_check_8:  #404 (line in Coconut source)
            if _coconut_match_args_len == 1:  #404 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[0]  #404 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_80, FontWeightHeavy if TYPE_CHECKING or _coconut_type(FontWeightHeavy) is _coconut_type else _coconut_checkable(FontWeightHeavy)):  #404 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_fields(_coconut_match_temp_80, FontWeightHeavy, 'FontWeightHeavy', 0)  # type: _coconut_matched_fields  #404 (line in Coconut source)
                    if _coconut_match_temp_81 is not None:  #404 (line in Coconut source)
                        if not _coconut_match_kwargs:  #404 (line in Coconut source)
                            _coconut_match_check_8 = True  #404 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_81 is None:  #404 (line in Coconut source)
                        _coconut_match_check_8 = None  #404 (line in Coconut source)
                        _coconut_match_left_out_8 = (_coconut_match_temp_80, FontWeightHeavy, 'FontWeightHeavy', 0, ())  #404 (line in Coconut source)
            if _coconut_match_check_8:  #404 (line in Coconut source)

                return "900"  #404 (line in Coconut source)



        if not _coconut_match_check_8:  #392 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _weight', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_8 is None and _coconut_match_left_out_8)  #392 (line in Coconut source)




def _font_attributes(style: Style) -> T.List[Attribute]:  #407 (line in Coconut source)
    slant, weight = (view)(_fontSlant, style), (view)(_fontWeight, style)  #408 (line in Coconut source)
    return [(_coconut_op_U3c_U3c_U2d)(  #409 (line in Coconut source)
        Font_size_, _part(style, FontSize, _coconut_base_compose(getFontSize, (_number, 0, False)), "1") + "px"),  #410 (line in Coconut source)
        *([(_coconut_op_U3c_U3c_U2d)(Font_style_, "italic"),] if (isinstance)(slant, FontSlantItalic) else []),  #411 (line in Coconut source)
        *([(_coconut_op_U3c_U3c_U2d)(Font_style_, "oblique"),] if (isinstance)(slant, FontSlantOblique) else []), *([]  #412 (line in Coconut source)
            if (isinstance)(weight, FontWeightNormal)  #415 (line in Coconut source)
            else [(_coconut_op_U3c_U3c_U2d)(Font_weight_, _weight(weight)),]),  #416 (line in Coconut source)
        *_part(style, Font, lambda x: [(_coconut_op_U3c_U3c_U2d)(Font_family_, x.getFont),], [])]  #418 (line in Coconut source)


# what's drawn, with ids that nothing else has:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_font_attributes)  #407 (line in Coconut source)


if TYPE_CHECKING:  #425 (line in Coconut source)
    _Rendered = _coconut.TypeAliasType("_Rendered", '(_coconut.typing.Tuple[int, Element])')  # type: _coconut.typing.TypeAlias  #425 (line in Coconut source)
else:  #425 (line in Coconut source)
    _Rendered = _coconut_type_alias('_Rendered', '(_coconut.typing.Tuple[int, Element])', _coconut.globals())  #425 (line in Coconut source)



def _clipped(prefix: str, style: Style, used: int, element: Element) -> _Rendered:  #428 (line in Coconut source)
    def clip(state: _Rendered, path: Path) -> _Rendered:  #429 (line in Coconut source)
        count_, x = state  #430 (line in Coconut source)
        key = f"{prefix}myClip{count_ + 1}"  #431 (line in Coconut source)
        return (count_ + 1, ((_coconut_op_U3c_U3e)(  #432 (line in Coconut source)
            defs_([], clipPath_([(_coconut_op_U3c_U3c_U2d)(Id_, key),], path_([(_coconut_op_U3c_U3c_U2d)(D_, _path_text(path)),]))),  #433 (line in Coconut source)
            g_([(_coconut_op_U3c_U3c_U2d)(Clip_path_, f"url(#{key})"),], x))))  #434 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(clip, None, lambda: {"_Rendered": lambda: _Rendered, "Path": lambda: Path})  #429 (line in Coconut source)


    return reduce(clip, reversed(_part(style, Clip, ((lambda _coconut_obj: _coconut_obj.paths) if TYPE_CHECKING else _coconut.operator.attrgetter("paths")), ())), (used, element))  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clipped)  #428 (line in Coconut source)


@_coconut_tco  #440 (line in Coconut source)
def _defined(*gradients: Element) -> Element:  #440 (line in Coconut source)
    there = [x for x in gradients if x is not mempty]  #441 (line in Coconut source)
    if there:  #442 (line in Coconut source)
        return _coconut_tail_call_of(defs_)([], *there)  #442 (line in Coconut source)
    return _coconut_tail_call_of(toElement)("")  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_defined)  #440 (line in Coconut source)


if TYPE_CHECKING:  #445 (line in Coconut source)
    @_coconut_tco  #445 (line in Coconut source)
    def _drawn_prim(prefix: str, style: Style, used: int, prim: T.Any) -> _Rendered:  #445 (line in Coconut source)

        _coconut_case_fields_38 = _coconut_match_fields(None, Path, 'Path', 1)  # type: _coconut_matched_fields  #447 (line in Coconut source)
        _coconut_case_fields_39 = _coconut_match_fields(None, Text, 'Text', 3)  # type: _coconut_matched_fields  #479 (line in Coconut source)
        _coconut_case_fields_40 = _coconut_match_fields(None, DImage, 'DImage', 4)  # type: _coconut_matched_fields  #497 (line in Coconut source)
        if _coconut.isinstance(prim, Path) and _coconut.bool():  #447 (line in Coconut source)
            _coconut_case_item_10 = _coconut.data_fields_tuple(_coconut.fields_of(Path)(prim))[0]  #447 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_10, (_coconut.str, _coconut.bytes))  #447 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_10) == 0  #447 (line in Coconut source)
            return (used, toElement(""))  #447 (line in Coconut source)
        _coconut_case_instance_21 = _coconut.instance_of(Path, _coconut.typing.cast(Path, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #448 (line in Coconut source)
        if _coconut.is_instance(prim, _coconut_case_instance_21):  #448 (line in Coconut source)
            path = prim  #448 (line in Coconut source)
            _coconut_case_fill_id_0, line_id = f"{prefix}gradient{used + 1}", f"{prefix}gradient{used + 2}"  #449 (line in Coconut source)
            # only loops have an inside
            _coconut_case_fill_0 = (  #451 (line in Coconut source)
                _part(style, FillTexture, getFillTexture, None)  #452 (line in Coconut source)
                if all(map(isLoop, path.trails))  #453 (line in Coconut source)
                else None)  #454 (line in Coconut source)
            line = _part(style, LineTexture, ((lambda _coconut_obj: _coconut_obj.getLineTexture) if TYPE_CHECKING else _coconut.operator.attrgetter("getLineTexture")), None)  #456 (line in Coconut source)
            _coconut_case_element_0 = path_([(_coconut_op_U3c_U3c_U2d)(  #457 (line in Coconut source)
                D_, _path_text(path)), *(  #458 (line in Coconut source)
                    [(_coconut_op_U3c_U3c_U2d)(Fill_, "none"),] if  #460 (line in Coconut source)
                    _coconut_case_fill_0 is None  #461 (line in Coconut source)
                    else _fill_attributes(_coconut_case_fill_id_0, style, _coconut_case_fill_0)), *([(_coconut_op_U3c_U3c_U2d)(  #462 (line in Coconut source)
                    Fill_rule_, "evenodd"),] if  #465 (line in Coconut source)
                    (isinstance)((view)(_fillRule, style), EvenOdd)  #466 (line in Coconut source)
                    else []),  #467 (line in Coconut source)
                *_line_attributes(line_id, style),  #469 (line in Coconut source)
                *_faded(_part(style, Opacity, ((lambda _coconut_obj: _coconut_obj.getOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getOpacity")), 1), Opacity_)])  #470 (line in Coconut source)
            _coconut_case_after_0, _coconut_case_clipped_element_0 = _clipped(prefix, style, used + 2, _coconut_case_element_0)  #472 (line in Coconut source)
            return (_coconut_case_after_0, (_coconut_op_U3c_U3e)(  #473 (line in Coconut source)
                _defined(  #475 (line in Coconut source)
                    _gradient(_coconut_case_fill_id_0, _coconut_case_fill_0), _gradient(line_id, line)), _coconut_case_clipped_element_0))  #476 (line in Coconut source)
        if _coconut.isinstance(prim, Text):  #479 (line in Coconut source)
            _coconut_case_t_2 = _coconut_sentinel  #479 (line in Coconut source)
            alignment = _coconut.data_fields_tuple(_coconut.fields_of(Text)(prim))[1]  #479 (line in Coconut source)
            s = _coconut.data_fields_tuple(_coconut.fields_of(Text)(prim))[2]  #479 (line in Coconut source)
            _coconut_case_fill_id_1 = f"{prefix}gradient{used + 1}"  #480 (line in Coconut source)
            upright = _coconut_case_t_2.__mappend__(reflectionY)  #481 (line in Coconut source)
            _coconut_case_fill_1 = _part(  #482 (line in Coconut source)
                style, FillTexture, _coconut_base_compose(getFillTexture, (_coconut.operator.methodcaller("__transform__", inv(upright)), 0, False)), None)  #483 (line in Coconut source)
            across, down = _text_alignment(alignment)  #485 (line in Coconut source)
            _coconut_case_element_1 = text_([(_coconut_op_U3c_U3c_U2d)(  #486 (line in Coconut source)
                Transform_, _matrix(upright)),  #487 (line in Coconut source)
                *([(_coconut_op_U3c_U3c_U2d)(Dominant_baseline_, down),] if down != "alphabetic" else []),  #488 (line in Coconut source)
                *([(_coconut_op_U3c_U3c_U2d)(Text_anchor_, across),] if across != "start" else []), (_coconut_op_U3c_U3c_U2d)(  #489 (line in Coconut source)
                Stroke_, "none"),  #490 (line in Coconut source)
                *([] if _coconut_case_fill_1 is None else _fill_attributes(_coconut_case_fill_id_1, style, _coconut_case_fill_1)),  #491 (line in Coconut source)
                *_font_attributes(style),  #492 (line in Coconut source)
                *_faded(_part(style, Opacity, ((lambda _coconut_obj: _coconut_obj.getOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getOpacity")), 1), Opacity_)]  #493 (line in Coconut source)
                , s)  #494 (line in Coconut source)
            _coconut_case_after_1, _coconut_case_clipped_element_1 = _clipped(prefix, style, used + 1, _coconut_case_element_1)  #495 (line in Coconut source)
            return (_coconut_case_after_1, (_coconut_op_U3c_U3e)(_defined(_gradient(_coconut_case_fill_id_1, _coconut_case_fill_1)), _coconut_case_clipped_element_1))  #496 (line in Coconut source)
        if _coconut.isinstance(prim, DImage):  #501 (line in Coconut source)
            contents = _coconut_sentinel  #497 (line in Coconut source)
            w = _coconut.data_fields_tuple(_coconut.fields_of(DImage)(prim))[1]  #501 (line in Coconut source)
            h = _coconut.data_fields_tuple(_coconut.fields_of(DImage)(prim))[2]  #501 (line in Coconut source)
            _coconut_case_t_3 = _coconut.data_fields_tuple(_coconut.fields_of(DImage)(prim))[3]  #501 (line in Coconut source)
            return _clipped(prefix, style, used, image_([(_coconut_op_U3c_U3c_U2d)(  #502 (line in Coconut source)
                Transform_, _matrix(  #503 (line in Coconut source)
                    _coconut_case_t_3.__mappend__(reflectionY).__mappend__(  #504 (line in Coconut source)
                        Transformation(1, 0, 0, 1, -w / 2, -h / 2))))  #505 (line in Coconut source)
                , (_coconut_op_U3c_U3c_U2d)(  #507 (line in Coconut source)
                Width_, w), (_coconut_op_U3c_U3c_U2d)(  #508 (line in Coconut source)
                Height_, h), (_coconut_op_U3c_U3c_U2d)(  #509 (line in Coconut source)
                XlinkHref_, _image_link(contents)),  #510 (line in Coconut source)
                *_faded(_part(style, Opacity, ((lambda _coconut_obj: _coconut_obj.getOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getOpacity")), 1), Opacity_)]))  #511 (line in Coconut source)
        _coconut_case_instance_22 = _coconut.instance_of(Element, _coconut.typing.cast(Element, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #513 (line in Coconut source)
        if _coconut.is_instance(prim, _coconut_case_instance_22):  #518 (line in Coconut source)
            _coconut_case_element_2 = prim  #518 (line in Coconut source)
            return _clipped(prefix, style, used, _coconut_case_element_2)  #518 (line in Coconut source)
        _coconut_case_x_2 = prim  #519 (line in Coconut source)
        if (defines)(_coconut_case_x_2, "__render__"):  #519 (line in Coconut source)
            return _drawn_prim(prefix, style, used, method(_coconut_case_x_2, "__render__")(SVG()))  #520 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #521 (line in Coconut source)
        return noInstance("Renderable", _coconut_case_x_3)  #521 (line in Coconut source)


else:  #445 (line in Coconut source)
    @_coconut_tco  #445 (line in Coconut source)
    @_coconut_match_params('4 prefix, style, used, prim', {"prefix": 'str', "style": 'Style', "used": 'int', "prim": 'T.Any', "return": '_Rendered'})  #445 (line in Coconut source)
    def _drawn_prim(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #445 (line in Coconut source)

        while True:  #445 (line in Coconut source)
            _coconut_match_check_9 = False  # type: _coconut.bool  #445 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #445 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #445 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #445 (line in Coconut source)
            if not _coconut_match_check_9:  #447 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("used" not in _coconut_match_kwargs):  #447 (line in Coconut source)
                    _coconut_match_set_name_used = _coconut_match_args[2]  #447 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_args[3]  #447 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_82, Path if TYPE_CHECKING or _coconut_type(Path) is _coconut_type else _coconut_checkable(Path)):  #447 (line in Coconut source)
                        _coconut_match_temp_83 = _coconut_match_fields(_coconut_match_temp_82, Path, 'Path', 1)  # type: _coconut_matched_fields  #447 (line in Coconut source)
                        if _coconut_match_temp_83 is not None:  #447 (line in Coconut source)
                            _coconut_match_temp_84 = _coconut_match_temp_83[0]  #447 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_84, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_84, _coconut.list) or _coconut.isinstance(_coconut_match_temp_84, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_84, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_84) == 0):  #447 (line in Coconut source)
                                if not _coconut_match_kwargs:  #447 (line in Coconut source)
                                    _coconut_match_check_9 = True  #447 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_83 is None:  #447 (line in Coconut source)
                            _coconut_match_check_9 = None  #447 (line in Coconut source)
                            _coconut_match_left_out_9 = (_coconut_match_temp_82, Path, 'Path', 1, ())  #447 (line in Coconut source)
                if _coconut_match_check_9:  #447 (line in Coconut source)
                    used = _coconut_match_set_name_used  #447 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_84, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_84, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_84, _coconut.str_like_types)):  #447 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, _, used, Path(()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #447 (line in Coconut source)

                    return (used, toElement(""))  #447 (line in Coconut source)

            if not _coconut_match_check_9:  #448 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #448 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("prefix" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("used" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("path" in _coconut_match_kwargs)):  #448 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("prefix")  #448 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("style")  #448 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("used")  #448 (line in Coconut source)
                    _coconut_match_temp_88 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("path")  #448 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_88, Path if TYPE_CHECKING or _coconut_type(Path) is _coconut_type else _coconut_checkable(Path)):  #448 (line in Coconut source)
                        _coconut_match_set_name_prefix = _coconut_match_temp_85  #448 (line in Coconut source)
                        _coconut_match_set_name_style = _coconut_match_temp_86  #448 (line in Coconut source)
                        _coconut_match_set_name_used = _coconut_match_temp_87  #448 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_88  #448 (line in Coconut source)
                        if not _coconut_match_kwargs:  #448 (line in Coconut source)
                            _coconut_match_check_9 = True  #448 (line in Coconut source)
                if _coconut_match_check_9:  #448 (line in Coconut source)
                    prefix = _coconut_match_set_name_prefix  #448 (line in Coconut source)
                    style = _coconut_match_set_name_style  #448 (line in Coconut source)
                    used = _coconut_match_set_name_used  #448 (line in Coconut source)
                    path = _coconut_match_set_name_path  #448 (line in Coconut source)

                    fill_id, line_id = f"{prefix}gradient{used + 1}", f"{prefix}gradient{used + 2}"  #449 (line in Coconut source)

                    fill = (  #451 (line in Coconut source)
                        _part(style, FillTexture, getFillTexture, None)  #452 (line in Coconut source)
                        if all(map(isLoop, path.trails))  #453 (line in Coconut source)
                        else None)  #454 (line in Coconut source)
                    line = _part(style, LineTexture, ((lambda _coconut_obj: _coconut_obj.getLineTexture) if TYPE_CHECKING else _coconut.operator.attrgetter("getLineTexture")), None)  #456 (line in Coconut source)
                    element = path_([(_coconut_op_U3c_U3c_U2d)(  #457 (line in Coconut source)
                        D_, _path_text(path)), *(  #458 (line in Coconut source)
                            [(_coconut_op_U3c_U3c_U2d)(Fill_, "none"),]  #460 (line in Coconut source)
                            if fill is None  #461 (line in Coconut source)
                            else _fill_attributes(fill_id, style, fill)), *(  #462 (line in Coconut source)
                            [(_coconut_op_U3c_U3c_U2d)(Fill_rule_, "evenodd"),] if  #465 (line in Coconut source)
                            (isinstance)((view)(_fillRule, style), EvenOdd)  #466 (line in Coconut source)
                            else []),  #467 (line in Coconut source)
                        *_line_attributes(line_id, style),  #469 (line in Coconut source)
                        *_faded(_part(style, Opacity, ((lambda _coconut_obj: _coconut_obj.getOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getOpacity")), 1), Opacity_)])  #470 (line in Coconut source)
                    after, clipped_element = _clipped(prefix, style, used + 2, element)  #472 (line in Coconut source)
                    return (after, (_coconut_op_U3c_U3e)(  #474 (line in Coconut source)
                        _defined(  #475 (line in Coconut source)
                            _gradient(fill_id, fill), _gradient(line_id, line)),  #476 (line in Coconut source)
                        clipped_element))  #477 (line in Coconut source)

            if not _coconut_match_check_9:  #479 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #479 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("prefix" not in _coconut_match_kwargs) and ("style" not in _coconut_match_kwargs) and ("used" not in _coconut_match_kwargs):  #479 (line in Coconut source)
                    _coconut_match_set_name_prefix = _coconut_match_args[0]  #479 (line in Coconut source)
                    _coconut_match_set_name_style = _coconut_match_args[1]  #479 (line in Coconut source)
                    _coconut_match_set_name_used = _coconut_match_args[2]  #479 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_args[3]  #479 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_89, Text if TYPE_CHECKING or _coconut_type(Text) is _coconut_type else _coconut_checkable(Text)):  #479 (line in Coconut source)
                        _coconut_match_temp_90 = _coconut_match_fields(_coconut_match_temp_89, Text, 'Text', 3)  # type: _coconut_matched_fields  #479 (line in Coconut source)
                        if _coconut_match_temp_90 is not None:  #479 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_90[0]  #479 (line in Coconut source)
                            _coconut_match_set_name_alignment = _coconut_match_temp_90[1]  #479 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_90[2]  #479 (line in Coconut source)
                            if not _coconut_match_kwargs:  #479 (line in Coconut source)
                                _coconut_match_check_9 = True  #479 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_90 is None:  #479 (line in Coconut source)
                            _coconut_match_check_9 = None  #479 (line in Coconut source)
                            _coconut_match_left_out_9 = (_coconut_match_temp_89, Text, 'Text', 3, ())  #479 (line in Coconut source)
                if _coconut_match_check_9:  #479 (line in Coconut source)
                    prefix = _coconut_match_set_name_prefix  #479 (line in Coconut source)
                    style = _coconut_match_set_name_style  #479 (line in Coconut source)
                    used = _coconut_match_set_name_used  #479 (line in Coconut source)
                    t = _coconut_match_set_name_t  #479 (line in Coconut source)
                    alignment = _coconut_match_set_name_alignment  #479 (line in Coconut source)
                    s = _coconut_match_set_name_s  #479 (line in Coconut source)

                    fill_id = f"{prefix}gradient{used + 1}"  #480 (line in Coconut source)
                    upright = t.__mappend__(reflectionY)  #481 (line in Coconut source)
                    fill = _part(  #482 (line in Coconut source)
                        style, FillTexture, _coconut_base_compose(getFillTexture, (_coconut.operator.methodcaller("__transform__", inv(upright)), 0, False)), None)  #483 (line in Coconut source)
                    across, down = _text_alignment(alignment)  #485 (line in Coconut source)
                    element = text_([(_coconut_op_U3c_U3c_U2d)(  #486 (line in Coconut source)
                        Transform_, _matrix(upright)),  #487 (line in Coconut source)
                        *([(_coconut_op_U3c_U3c_U2d)(Dominant_baseline_, down),] if down != "alphabetic" else []),  #488 (line in Coconut source)
                        *([(_coconut_op_U3c_U3c_U2d)(Text_anchor_, across),] if across != "start" else []), (_coconut_op_U3c_U3c_U2d)(  #489 (line in Coconut source)
                        Stroke_, "none"),  #490 (line in Coconut source)
                        *([] if fill is None else _fill_attributes(fill_id, style, fill)),  #491 (line in Coconut source)
                        *_font_attributes(style),  #492 (line in Coconut source)
                        *_faded(_part(style, Opacity, ((lambda _coconut_obj: _coconut_obj.getOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getOpacity")), 1), Opacity_)]  #493 (line in Coconut source)
                        , s)  #494 (line in Coconut source)
                    after, clipped_element = _clipped(prefix, style, used + 1, element)  #495 (line in Coconut source)
                    return (after, (_coconut_op_U3c_U3e)(_defined(_gradient(fill_id, fill)), clipped_element))  #496 (line in Coconut source)

            if not _coconut_match_check_9:  #497 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #497 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("prefix" not in _coconut_match_kwargs) and ("style" not in _coconut_match_kwargs) and ("used" not in _coconut_match_kwargs):  #497 (line in Coconut source)
                    _coconut_match_set_name_prefix = _coconut_match_args[0]  #497 (line in Coconut source)
                    _coconut_match_set_name_style = _coconut_match_args[1]  #497 (line in Coconut source)
                    _coconut_match_set_name_used = _coconut_match_args[2]  #497 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_args[3]  #497 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_91,  #497 (line in Coconut source)
                        DImage if TYPE_CHECKING or _coconut_type(DImage) is _coconut_type else _coconut_checkable(DImage)):  #501 (line in Coconut source)
                        _coconut_match_temp_92 = _coconut_match_fields(_coconut_match_temp_91, DImage, 'DImage', 4)  # type: _coconut_matched_fields  #497 (line in Coconut source)
                        if _coconut_match_temp_92 is not None:  #497 (line in Coconut source)
                            _coconut_match_set_name_contents = _coconut_match_temp_92[0]  #497 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_temp_92[1]  #497 (line in Coconut source)
                            _coconut_match_set_name_h = _coconut_match_temp_92[2]  #497 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_92[3]  #497 (line in Coconut source)
                            if not _coconut_match_kwargs:  #497 (line in Coconut source)
                                _coconut_match_check_9 = True  #497 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_92 is None:  #497 (line in Coconut source)
                            _coconut_match_check_9 = None  #497 (line in Coconut source)
                            _coconut_match_left_out_9 = (_coconut_match_temp_91, DImage, 'DImage', 4, ())  #497 (line in Coconut source)
                if _coconut_match_check_9:  #497 (line in Coconut source)
                    prefix = _coconut_match_set_name_prefix  #497 (line in Coconut source)
                    style = _coconut_match_set_name_style  #497 (line in Coconut source)
                    used = _coconut_match_set_name_used  #497 (line in Coconut source)
                    contents = _coconut_match_set_name_contents  #497 (line in Coconut source)
                    w = _coconut_match_set_name_w  #497 (line in Coconut source)
                    h = _coconut_match_set_name_h  #497 (line in Coconut source)
                    t = _coconut_match_set_name_t  #497 (line in Coconut source)

                    return _coconut_tail_call_of(_clipped)(prefix, style, used, image_([(_coconut_op_U3c_U3c_U2d)(  #502 (line in Coconut source)
                        Transform_, _matrix(  #503 (line in Coconut source)
                            t.__mappend__(reflectionY).__mappend__(  #504 (line in Coconut source)
                                Transformation(1, 0, 0, 1, -w / 2, -h / 2))))  #505 (line in Coconut source)
                        , (_coconut_op_U3c_U3c_U2d)(  #507 (line in Coconut source)
                        Width_, w), (_coconut_op_U3c_U3c_U2d)(  #508 (line in Coconut source)
                        Height_, h), (_coconut_op_U3c_U3c_U2d)(  #509 (line in Coconut source)
                        XlinkHref_, _image_link(contents)),  #510 (line in Coconut source)
                        *_faded(_part(style, Opacity, ((lambda _coconut_obj: _coconut_obj.getOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getOpacity")), 1), Opacity_)]))  #511 (line in Coconut source)

            if not _coconut_match_check_9:  #513 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #513 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("prefix" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("used" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("element" in _coconut_match_kwargs)):  #513 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("prefix")  #513 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("style")  #513 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("used")  #513 (line in Coconut source)
                    _coconut_match_temp_96 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("element")  #513 (line in Coconut source)
                    _coconut_match_set_name_prefix = _coconut_match_temp_93  #513 (line in Coconut source)
                    _coconut_match_set_name_style = _coconut_match_temp_94  #513 (line in Coconut source)
                    _coconut_match_set_name_used = _coconut_match_temp_95  #513 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_96, Element):  #513 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_96  #513 (line in Coconut source)
                        if not _coconut_match_kwargs:  #513 (line in Coconut source)
                            _coconut_match_check_9 = True  #513 (line in Coconut source)
                if _coconut_match_check_9:  #513 (line in Coconut source)
                    prefix = _coconut_match_set_name_prefix  #513 (line in Coconut source)
                    style = _coconut_match_set_name_style  #513 (line in Coconut source)
                    used = _coconut_match_set_name_used  #513 (line in Coconut source)
                    element = _coconut_match_set_name_element  #513 (line in Coconut source)

                    return _coconut_tail_call_of(_clipped)(prefix, style, used, element)  #518 (line in Coconut source)

            if not _coconut_match_check_9:  #519 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #519 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("prefix" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("used" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #519 (line in Coconut source)
                    _coconut_match_temp_97 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("prefix")  #519 (line in Coconut source)
                    _coconut_match_temp_98 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("style")  #519 (line in Coconut source)
                    _coconut_match_temp_99 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("used")  #519 (line in Coconut source)
                    _coconut_match_temp_100 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #519 (line in Coconut source)
                    _coconut_match_set_name_prefix = _coconut_match_temp_97  #519 (line in Coconut source)
                    _coconut_match_set_name_style = _coconut_match_temp_98  #519 (line in Coconut source)
                    _coconut_match_set_name_used = _coconut_match_temp_99  #519 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_100  #519 (line in Coconut source)
                    if not _coconut_match_kwargs:  #519 (line in Coconut source)
                        _coconut_match_check_9 = True  #519 (line in Coconut source)
                if _coconut_match_check_9:  #519 (line in Coconut source)
                    prefix = _coconut_match_set_name_prefix  #519 (line in Coconut source)
                    style = _coconut_match_set_name_style  #519 (line in Coconut source)
                    used = _coconut_match_set_name_used  #519 (line in Coconut source)
                    x = _coconut_match_set_name_x  #519 (line in Coconut source)
                    if (defines)(x, "__render__"):  #519 (line in Coconut source)

                        try:  #520 (line in Coconut source)
                            _coconut_tre_check_0 = _drawn_prim is _coconut_recursive_func_0  #520 (line in Coconut source)
                        except _coconut.NameError:  #520 (line in Coconut source)
                            _coconut_tre_check_0 = False  #520 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #520 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (prefix, style, used, method(x, "__render__")(SVG()),), {}  #520 (line in Coconut source)
                            continue  #520 (line in Coconut source)
                        else:  #520 (line in Coconut source)
                            return _coconut_tail_call_of(_drawn_prim)(prefix, style, used, method(x, "__render__")(SVG()))  #520 (line in Coconut source)

                    else:  #519 (line in Coconut source)
                        _coconut_match_check_9 = False  #519 (line in Coconut source)

            if not _coconut_match_check_9:  #521 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #521 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #521 (line in Coconut source)
                    _coconut_match_temp_101 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #521 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_101  #521 (line in Coconut source)
                    if not _coconut_match_kwargs:  #521 (line in Coconut source)
                        _coconut_match_check_9 = True  #521 (line in Coconut source)
                if _coconut_match_check_9:  #521 (line in Coconut source)
                    x = _coconut_match_set_name_x  #521 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("Renderable", x)  #521 (line in Coconut source)



            if not _coconut_match_check_9:  #445 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _drawn_prim', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_9 is None and _coconut_match_left_out_9)  #445 (line in Coconut source)
            return None  #445 (line in Coconut source)

    _coconut_recursive_func_0 = _drawn_prim  #445 (line in Coconut source)



if TYPE_CHECKING:  #524 (line in Coconut source)
    def _text_alignment(alignment: T.Any) -> (_coconut.typing.Tuple[str, str]):  #524 (line in Coconut source)
        """The attributes for where text is around its origin, which only have three choices."""  #524 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_6() -> None:  #524 (line in Coconut source)
            if _coconut.isinstance(alignment, _coconut.unhandled_data_type(BaselineText, 0)[0] or BaselineText) or _coconut.isinstance(alignment, _coconut.unhandled_data_type(BoxAlignedText, 2)[0] or BoxAlignedText):  #524 (line in Coconut source)
                pass  #524 (line in Coconut source)
            else:  #524 (line in Coconut source)
                _coconut.match_must_be_total(alignment)  #524 (line in Coconut source)
        _coconut_case_fields_41 = _coconut_match_fields(None, BaselineText, 'BaselineText', 0)  # type: _coconut_matched_fields  #527 (line in Coconut source)
        _coconut_case_fields_42 = _coconut_match_fields(None, BoxAlignedText, 'BoxAlignedText', 2)  # type: _coconut_matched_fields  #528 (line in Coconut source)
        _coconut_case_instance_23 = _coconut.instance_of(BaselineText, _coconut.typing.cast(BaselineText, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #527 (line in Coconut source)
        if _coconut.is_instance(alignment, _coconut_case_instance_23):  #527 (line in Coconut source)
            return ("start", "alphabetic")  #527 (line in Coconut source)
        if _coconut.isinstance(alignment, BoxAlignedText):  #528 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(BoxAlignedText)(alignment))[0]  #528 (line in Coconut source)
            y = _coconut.data_fields_tuple(_coconut.fields_of(BoxAlignedText)(alignment))[1]  #528 (line in Coconut source)
            return ("start" if x <= 0.25 else "end" if x >= 0.75 else "middle",  #529 (line in Coconut source)
                "text-after-edge" if y <= 0.25 else "text-before-edge" if y >= 0.75 else "middle")  #530 (line in Coconut source)


        raise _coconut.NotImplementedError  #524 (line in Coconut source)
else:  #524 (line in Coconut source)
    @_coconut_match_params('1 alignment', {"alignment": 'T.Any', "return": '(_coconut.typing.Tuple[str, str])'})  #524 (line in Coconut source)
    def _text_alignment(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #524 (line in Coconut source)
        """The attributes for where text is around its origin, which only have three choices."""  #524 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #524 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #524 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #524 (line in Coconut source)
        if not _coconut_match_check_10:  #527 (line in Coconut source)
            if _coconut_match_args_len == 1:  #527 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[0]  #527 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_102, BaselineText if TYPE_CHECKING or _coconut_type(BaselineText) is _coconut_type else _coconut_checkable(BaselineText)):  #527 (line in Coconut source)
                    _coconut_match_temp_103 = _coconut_match_fields(_coconut_match_temp_102, BaselineText, 'BaselineText', 0)  # type: _coconut_matched_fields  #527 (line in Coconut source)
                    if _coconut_match_temp_103 is not None:  #527 (line in Coconut source)
                        if not _coconut_match_kwargs:  #527 (line in Coconut source)
                            _coconut_match_check_10 = True  #527 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_103 is None:  #527 (line in Coconut source)
                        _coconut_match_check_10 = None  #527 (line in Coconut source)
                        _coconut_match_left_out_10 = (_coconut_match_temp_102, BaselineText, 'BaselineText', 0, ())  #527 (line in Coconut source)
            if _coconut_match_check_10:  #527 (line in Coconut source)

                return ("start", "alphabetic")  #527 (line in Coconut source)

        if not _coconut_match_check_10:  #528 (line in Coconut source)
            if _coconut_match_args_len == 1:  #528 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[0]  #528 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_104, BoxAlignedText if TYPE_CHECKING or _coconut_type(BoxAlignedText) is _coconut_type else _coconut_checkable(BoxAlignedText)):  #528 (line in Coconut source)
                    _coconut_match_temp_105 = _coconut_match_fields(_coconut_match_temp_104, BoxAlignedText, 'BoxAlignedText', 2)  # type: _coconut_matched_fields  #528 (line in Coconut source)
                    if _coconut_match_temp_105 is not None:  #528 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_105[0]  #528 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_105[1]  #528 (line in Coconut source)
                        if not _coconut_match_kwargs:  #528 (line in Coconut source)
                            _coconut_match_check_10 = True  #528 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_105 is None:  #528 (line in Coconut source)
                        _coconut_match_check_10 = None  #528 (line in Coconut source)
                        _coconut_match_left_out_10 = (_coconut_match_temp_104, BoxAlignedText, 'BoxAlignedText', 2, ())  #528 (line in Coconut source)
            if _coconut_match_check_10:  #528 (line in Coconut source)
                x = _coconut_match_set_name_x  #528 (line in Coconut source)
                y = _coconut_match_set_name_y  #528 (line in Coconut source)

                return ("start" if x <= 0.25 else "end" if x >= 0.75 else "middle",  #529 (line in Coconut source)
                    "text-after-edge" if y <= 0.25 else "text-before-edge" if y >= 0.75 else "middle")  #530 (line in Coconut source)



        if not _coconut_match_check_10:  #524 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _text_alignment', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_10 is None and _coconut_match_left_out_10)  #524 (line in Coconut source)




if TYPE_CHECKING:  #534 (line in Coconut source)
    @_coconut_tco  #534 (line in Coconut source)
    def _image_link(contents: ImageData) -> str:  #534 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_7() -> None:  #534 (line in Coconut source)
            if _coconut.isinstance(contents, _coconut.unhandled_data_type(ImageRaster, 2)[0] or ImageRaster) or _coconut.isinstance(contents, _coconut.unhandled_data_type(ImageRef, 1)[0] or ImageRef) or _coconut.isinstance(contents, _coconut.unhandled_data_type(ImageNative, 1)[0] or ImageNative):  #534 (line in Coconut source)
                pass  #534 (line in Coconut source)
            else:  #534 (line in Coconut source)
                _coconut.match_must_be_total(contents)  #534 (line in Coconut source)
        _coconut_case_fields_43 = _coconut_match_fields(None, ImageRaster, 'ImageRaster', 2)  # type: _coconut_matched_fields  #536 (line in Coconut source)
        _coconut_case_fields_44 = _coconut_match_fields(None, ImageRef, 'ImageRef', 1)  # type: _coconut_matched_fields  #537 (line in Coconut source)
        _coconut_case_fields_45 = _coconut_match_fields(None, ImageNative, 'ImageNative', 1)  # type: _coconut_matched_fields  #538 (line in Coconut source)
        if _coconut.isinstance(contents, ImageRaster):  #536 (line in Coconut source)
            _coconut_case_contents_0 = _coconut.data_fields_tuple(_coconut.fields_of(ImageRaster)(contents))[0]  #536 (line in Coconut source)
            mime = _coconut.data_fields_tuple(_coconut.fields_of(ImageRaster)(contents))[1]  #536 (line in Coconut source)
            return dataUri(mime, _coconut_case_contents_0)  #536 (line in Coconut source)
        if _coconut.isinstance(contents, ImageRef):  #537 (line in Coconut source)
            path = _coconut.data_fields_tuple(_coconut.fields_of(ImageRef)(contents))[0]  #537 (line in Coconut source)
            return path  #537 (line in Coconut source)
        if _coconut.isinstance(contents, ImageNative):  #538 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(ImageNative)(contents))[0]  #538 (line in Coconut source)
            return str(x)  #538 (line in Coconut source)


        raise _coconut.NotImplementedError  #534 (line in Coconut source)
else:  #534 (line in Coconut source)
    @_coconut_tco  #534 (line in Coconut source)
    @_coconut_match_params('1 contents', {"contents": 'ImageData', "return": 'str'})  #534 (line in Coconut source)
    def _image_link(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #534 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #534 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #534 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #534 (line in Coconut source)
        if not _coconut_match_check_11:  #536 (line in Coconut source)
            if _coconut_match_args_len == 1:  #536 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[0]  #536 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_106, ImageRaster if TYPE_CHECKING or _coconut_type(ImageRaster) is _coconut_type else _coconut_checkable(ImageRaster)):  #536 (line in Coconut source)
                    _coconut_match_temp_107 = _coconut_match_fields(_coconut_match_temp_106, ImageRaster, 'ImageRaster', 2)  # type: _coconut_matched_fields  #536 (line in Coconut source)
                    if _coconut_match_temp_107 is not None:  #536 (line in Coconut source)
                        _coconut_match_set_name_contents = _coconut_match_temp_107[0]  #536 (line in Coconut source)
                        _coconut_match_set_name_mime = _coconut_match_temp_107[1]  #536 (line in Coconut source)
                        if not _coconut_match_kwargs:  #536 (line in Coconut source)
                            _coconut_match_check_11 = True  #536 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_107 is None:  #536 (line in Coconut source)
                        _coconut_match_check_11 = None  #536 (line in Coconut source)
                        _coconut_match_left_out_11 = (_coconut_match_temp_106, ImageRaster, 'ImageRaster', 2, ())  #536 (line in Coconut source)
            if _coconut_match_check_11:  #536 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #536 (line in Coconut source)
                mime = _coconut_match_set_name_mime  #536 (line in Coconut source)

                return _coconut_tail_call_of(dataUri)(mime, contents)  #536 (line in Coconut source)

        if not _coconut_match_check_11:  #537 (line in Coconut source)
            if _coconut_match_args_len == 1:  #537 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[0]  #537 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_108, ImageRef if TYPE_CHECKING or _coconut_type(ImageRef) is _coconut_type else _coconut_checkable(ImageRef)):  #537 (line in Coconut source)
                    _coconut_match_temp_109 = _coconut_match_fields(_coconut_match_temp_108, ImageRef, 'ImageRef', 1)  # type: _coconut_matched_fields  #537 (line in Coconut source)
                    if _coconut_match_temp_109 is not None:  #537 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_109[0]  #537 (line in Coconut source)
                        if not _coconut_match_kwargs:  #537 (line in Coconut source)
                            _coconut_match_check_11 = True  #537 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_109 is None:  #537 (line in Coconut source)
                        _coconut_match_check_11 = None  #537 (line in Coconut source)
                        _coconut_match_left_out_11 = (_coconut_match_temp_108, ImageRef, 'ImageRef', 1, ())  #537 (line in Coconut source)
            if _coconut_match_check_11:  #537 (line in Coconut source)
                path = _coconut_match_set_name_path  #537 (line in Coconut source)

                return path  #537 (line in Coconut source)

        if not _coconut_match_check_11:  #538 (line in Coconut source)
            if _coconut_match_args_len == 1:  #538 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_args[0]  #538 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_110, ImageNative if TYPE_CHECKING or _coconut_type(ImageNative) is _coconut_type else _coconut_checkable(ImageNative)):  #538 (line in Coconut source)
                    _coconut_match_temp_111 = _coconut_match_fields(_coconut_match_temp_110, ImageNative, 'ImageNative', 1)  # type: _coconut_matched_fields  #538 (line in Coconut source)
                    if _coconut_match_temp_111 is not None:  #538 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_111[0]  #538 (line in Coconut source)
                        if not _coconut_match_kwargs:  #538 (line in Coconut source)
                            _coconut_match_check_11 = True  #538 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_111 is None:  #538 (line in Coconut source)
                        _coconut_match_check_11 = None  #538 (line in Coconut source)
                        _coconut_match_left_out_11 = (_coconut_match_temp_110, ImageNative, 'ImageNative', 1, ())  #538 (line in Coconut source)
            if _coconut_match_check_11:  #538 (line in Coconut source)
                x = _coconut_match_set_name_x  #538 (line in Coconut source)

                return str(x)  #538 (line in Coconut source)



        if not _coconut_match_check_11:  #534 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _image_link', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_11 is None and _coconut_match_left_out_11)  #534 (line in Coconut source)




def dataUri(mime: str, contents: bytes) -> str:  #541 (line in Coconut source)
    """
    dataUri :: String -> ByteString -> AttributeValue
    """  #544 (line in Coconut source)
    return f"data:{mime};base64,{_base64.b64encode(contents).decode()}"  #545 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dataUri)  #541 (line in Coconut source)


@_coconut_tco  #548 (line in Coconut source)
def _drawn(prefix: str, style: Style, used: int, tree: RTree) -> _Rendered:  #548 (line in Coconut source)
    def below(inner: Style) -> _Rendered:  #549 (line in Coconut source)
        after, elements = mapAccumL(  #550 (line in Coconut source)
            lambda n, t: _drawn(prefix, inner, n, t), used, tree.subForest)  #551 (line in Coconut source)
        return (after, reduce((_coconut_op_U3c_U3e), elements, toElement("")))  #553 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(below, None, lambda: {"Style": lambda: Style, "_Rendered": lambda: _Rendered})  #549 (line in Coconut source)


    def around(func: _coconut.typing.Callable[[Element], Element]) -> _Rendered:  #555 (line in Coconut source)
        after, element = below(style)  #556 (line in Coconut source)
        return (after, func(element))  #557 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(around, None, lambda: {"_coconut": lambda: _coconut, "Element": lambda: Element, "_Rendered": lambda: _Rendered})  #555 (line in Coconut source)


    _coconut_case_match_to_1 = tree.rootLabel  #559 (line in Coconut source)
    if not TYPE_CHECKING:  #560 (line in Coconut source)
        _coconut_match_temp_112 = _coconut_match_temp_113 = _coconut_sentinel  #560 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #560 (line in Coconut source)
    if TYPE_CHECKING:  #560 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #560 (line in Coconut source)
        _coconut_match_set_name_prim = _coconut.unmatched  #560 (line in Coconut source)
        prim = _coconut.unmatched  #560 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, RPrim if TYPE_CHECKING or _coconut_type(RPrim) is _coconut_type else _coconut_checkable(RPrim)):  #560 (line in Coconut source)
        _coconut_match_temp_114 = _coconut_match_fields(_coconut_case_match_to_1, RPrim, 'RPrim', 1)  # type: _coconut_matched_fields  #560 (line in Coconut source)
        if _coconut_match_temp_114 is not None:  #560 (line in Coconut source)
            _coconut_match_set_name_prim = _coconut_match_temp_114[0]  #560 (line in Coconut source)
            _coconut_case_match_check_1 = True  #560 (line in Coconut source)
    if _coconut_case_match_check_1:  #560 (line in Coconut source)
        prim = _coconut_match_set_name_prim  #560 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #560 (line in Coconut source)
        return _coconut_tail_call_of(_drawn_prim)(prefix, style, used, prim)  #561 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #562 (line in Coconut source)
        if TYPE_CHECKING:  #562 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #562 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut.unmatched  #562 (line in Coconut source)
            inner = _coconut.unmatched  #562 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, RStyle if TYPE_CHECKING or _coconut_type(RStyle) is _coconut_type else _coconut_checkable(RStyle)):  #562 (line in Coconut source)
            _coconut_match_temp_115 = _coconut_match_fields(_coconut_case_match_to_1, RStyle, 'RStyle', 1)  # type: _coconut_matched_fields  #562 (line in Coconut source)
            if _coconut_match_temp_115 is not None:  #562 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_115[0]  #562 (line in Coconut source)
                _coconut_case_match_check_1 = True  #562 (line in Coconut source)
        if _coconut_case_match_check_1:  #562 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #562 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #562 (line in Coconut source)
            return _coconut_tail_call_of(below)(style.__mappend__(inner))  #563 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #564 (line in Coconut source)
        if not TYPE_CHECKING:  #564 (line in Coconut source)
            _coconut_case_fact_1 = _coconut.isinstance(_coconut_case_match_to_1, RAnnot if TYPE_CHECKING or _coconut_type(RAnnot) is _coconut_type else _coconut_checkable(RAnnot))  #564 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #564 (line in Coconut source)
            if TYPE_CHECKING:  #564 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #564 (line in Coconut source)
                _coconut_match_set_name_o = _coconut.unmatched  #564 (line in Coconut source)
                o = _coconut.unmatched  #564 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, RAnnot if TYPE_CHECKING or _coconut_type(RAnnot) is _coconut_type else _coconut_checkable(RAnnot))):  #564 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_fields(_coconut_case_match_to_1, RAnnot, 'RAnnot', 1)  # type: _coconut_matched_fields  #564 (line in Coconut source)
                if _coconut_match_temp_112 is not None:  #564 (line in Coconut source)
                    _coconut_match_temp_116 = _coconut_match_temp_112[0]  #564 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_116, OpacityGroup if TYPE_CHECKING or _coconut_type(OpacityGroup) is _coconut_type else _coconut_checkable(OpacityGroup)):  #564 (line in Coconut source)
                        _coconut_match_temp_117 = _coconut_match_fields(_coconut_match_temp_116, OpacityGroup, 'OpacityGroup', 1)  # type: _coconut_matched_fields  #564 (line in Coconut source)
                        if _coconut_match_temp_117 is not None:  #564 (line in Coconut source)
                            _coconut_match_set_name_o = _coconut_match_temp_117[0]  #564 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #564 (line in Coconut source)
            if _coconut_case_match_check_1:  #564 (line in Coconut source)
                o = _coconut_match_set_name_o  #564 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #564 (line in Coconut source)
            return _coconut_tail_call_of(around)(lambda x: g_([(_coconut_op_U3c_U3c_U2d)(Opacity_, _number(o)),], x))  #565 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #566 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #566 (line in Coconut source)
            if TYPE_CHECKING:  #566 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #566 (line in Coconut source)
                _coconut_match_set_name_uri = _coconut.unmatched  #566 (line in Coconut source)
                uri = _coconut.unmatched  #566 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, RAnnot if TYPE_CHECKING or _coconut_type(RAnnot) is _coconut_type else _coconut_checkable(RAnnot))):  #566 (line in Coconut source)
                _coconut_match_temp_118 = _coconut_match_fields(_coconut_case_match_to_1, RAnnot, 'RAnnot', 1) if TYPE_CHECKING or _coconut_match_temp_112 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #566 (line in Coconut source)
                if _coconut_match_temp_118 is not None:  #566 (line in Coconut source)
                    _coconut_match_temp_119 = _coconut_match_temp_118[0]  #566 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_119, Href if TYPE_CHECKING or _coconut_type(Href) is _coconut_type else _coconut_checkable(Href)):  #566 (line in Coconut source)
                        _coconut_match_temp_120 = _coconut_match_fields(_coconut_match_temp_119, Href, 'Href', 1)  # type: _coconut_matched_fields  #566 (line in Coconut source)
                        if _coconut_match_temp_120 is not None:  #566 (line in Coconut source)
                            _coconut_match_set_name_uri = _coconut_match_temp_120[0]  #566 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #566 (line in Coconut source)
            if _coconut_case_match_check_1:  #566 (line in Coconut source)
                uri = _coconut_match_set_name_uri  #566 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #566 (line in Coconut source)
            return _coconut_tail_call_of(around)(lambda x: a_([(_coconut_op_U3c_U3c_U2d)(XlinkHref_, uri),], x))  #567 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #568 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #568 (line in Coconut source)
            if TYPE_CHECKING:  #568 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #568 (line in Coconut source)
                _coconut_match_set_name_value = _coconut.unmatched  #568 (line in Coconut source)
                value = _coconut.unmatched  #568 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, RAnnot if TYPE_CHECKING or _coconut_type(RAnnot) is _coconut_type else _coconut_checkable(RAnnot))):  #568 (line in Coconut source)
                _coconut_match_temp_121 = _coconut_match_fields(_coconut_case_match_to_1, RAnnot, 'RAnnot', 1) if TYPE_CHECKING or _coconut_match_temp_112 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #568 (line in Coconut source)
                if _coconut_match_temp_121 is not None:  #568 (line in Coconut source)
                    _coconut_match_temp_122 = _coconut_match_temp_121[0]  #568 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_122, KeyVal if TYPE_CHECKING or _coconut_type(KeyVal) is _coconut_type else _coconut_checkable(KeyVal)):  #568 (line in Coconut source)
                        _coconut_match_temp_113 = _coconut_match_fields(_coconut_match_temp_122, KeyVal, 'KeyVal', 2)  # type: _coconut_matched_fields  #568 (line in Coconut source)
                        if (_coconut_match_temp_113 is not None) and (_coconut_match_temp_113[0] == "title"):  #568 (line in Coconut source)
                            _coconut_match_set_name_value = _coconut_match_temp_113[1]  #568 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #568 (line in Coconut source)
            if _coconut_case_match_check_1:  #568 (line in Coconut source)
                value = _coconut_match_set_name_value  #568 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #568 (line in Coconut source)
            return _coconut_tail_call_of(around)(lambda x: g_([], title_([], value), x))  #569 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #570 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #570 (line in Coconut source)
            if TYPE_CHECKING:  #570 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #570 (line in Coconut source)
                _coconut_match_set_name_key = _coconut.unmatched  #570 (line in Coconut source)
                _coconut_match_set_name_value = _coconut.unmatched  #570 (line in Coconut source)
                key = _coconut.unmatched  #570 (line in Coconut source)
                value = _coconut.unmatched  #570 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, RAnnot if TYPE_CHECKING or _coconut_type(RAnnot) is _coconut_type else _coconut_checkable(RAnnot))):  #570 (line in Coconut source)
                _coconut_match_temp_123 = _coconut_match_fields(_coconut_case_match_to_1, RAnnot, 'RAnnot', 1) if TYPE_CHECKING or _coconut_match_temp_112 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #570 (line in Coconut source)
                if _coconut_match_temp_123 is not None:  #570 (line in Coconut source)
                    _coconut_match_temp_124 = _coconut_match_temp_123[0]  #570 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_113 is _coconut_match_temp_124 or _coconut.isinstance(_coconut_match_temp_124, KeyVal if TYPE_CHECKING or _coconut_type(KeyVal) is _coconut_type else _coconut_checkable(KeyVal))):  #570 (line in Coconut source)
                        _coconut_match_temp_125 = _coconut_match_fields(_coconut_match_temp_124, KeyVal, 'KeyVal', 2) if TYPE_CHECKING or _coconut_match_temp_113 is not _coconut_match_temp_124 else _coconut_match_temp_124  # type: _coconut_matched_fields  #570 (line in Coconut source)
                        if _coconut_match_temp_125 is not None:  #570 (line in Coconut source)
                            _coconut_match_set_name_key = _coconut_match_temp_125[0]  #570 (line in Coconut source)
                            _coconut_match_set_name_value = _coconut_match_temp_125[1]  #570 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #570 (line in Coconut source)
            if _coconut_case_match_check_1:  #570 (line in Coconut source)
                key = _coconut_match_set_name_key  #570 (line in Coconut source)
                value = _coconut_match_set_name_value  #570 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #570 (line in Coconut source)
            return _coconut_tail_call_of(around)(lambda x: with_(x, [makeAttribute(key, value),]))  #571 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #572 (line in Coconut source)
        return _coconut_tail_call_of(below)(style)  #573 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drawn)  #548 (line in Coconut source)


class SVG(Backend):  #576 (line in Coconut source)
    """
    data SVG = SVG
    -- which gives an Element, from SVGOptions
    """  #580 (line in Coconut source)

    def __adjustDia__(  #582 (line in Coconut source)
        self,  #583 (line in Coconut source)
        options: SVGOptions,  #584 (line in Coconut source)
        d: QDiagram) -> (  #585 (line in Coconut source)
        _coconut.typing.Tuple[SVGOptions, Transformation, QDiagram]):  #586 (line in Coconut source)
        size, t, adjusted = adjustDia2D(options.size, d.__transform__(reflectionY))  #587 (line in Coconut source)
        return (options._replace(size=size), t.__mappend__(reflectionY), adjusted)  #588 (line in Coconut source)


    @_coconut_tco  #590 (line in Coconut source)
    def __renderRTree__(self, options: SVGOptions, tree: RTree) -> Element:  #590 (line in Coconut source)
        w, h = specToSize(100, options.size)  #591 (line in Coconut source)
        _, drawn = _drawn(options.idPrefix, Style(), 0, tree)  #592 (line in Coconut source)
        page = with_(  #593 (line in Coconut source)
            svg11_(*(  #594 (line in Coconut source)
                    [defs_([], options.definitions),]  #596 (line in Coconut source)
                    if options.definitions is not None  #597 (line in Coconut source)
                    else []),  #598 (line in Coconut source)
                drawn), [(_coconut_op_U3c_U3c_U2d)(  #600 (line in Coconut source)
                Width_, _number(w)), (_coconut_op_U3c_U3c_U2d)(  #603 (line in Coconut source)
                Height_, _number(h)), (_coconut_op_U3c_U3c_U2d)(  #604 (line in Coconut source)
                Font_size_, "1"), (_coconut_op_U3c_U3c_U2d)(  #605 (line in Coconut source)
                ViewBox_, f"0 0 {_number(w)} {_number(h)}"), (_coconut_op_U3c_U3c_U2d)(  #606 (line in Coconut source)
                Stroke_, "rgb(0,0,0)"), (_coconut_op_U3c_U3c_U2d)(  #607 (line in Coconut source)
                Stroke_miterlimit_, "10"),  #608 (line in Coconut source)
                *options.attributes])  #609 (line in Coconut source)
        if options.doctype:  #612 (line in Coconut source)
            return _coconut_tail_call_of((_coconut_op_U3c_U3e))(doctype, page)  #612 (line in Coconut source)
        return page  #612 (line in Coconut source)


    #: type B = SVG

    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #612 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #612 (line in Coconut source)

B = SVG  #616 (line in Coconut source)


# files:


@_coconut_tco  #622 (line in Coconut source)
def renderSVG(path: str, size: SizeSpec, d: QDiagram) -> IO[Unit]:  #622 (line in Coconut source)
    """
    renderSVG :: FilePath -> SizeSpec V2 n -> QDiagram SVG V2 n Any -> IO ()
    """  #625 (line in Coconut source)
    return _coconut_tail_call_of(renderSVG_)(path, SVGOptions(size, idPrefix=_prefix(path)), d)  #626 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderSVG)  #622 (line in Coconut source)


def _prefix(path: str) -> str:  #629 (line in Coconut source)
    return ("".join(  #633 (line in Coconut source)
        (_coconut.filter)(str.isalpha,  #632 (line in Coconut source)
        (takeBaseName)(path))))  #631 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prefix)  #629 (line in Coconut source)


@_coconut_tco  #637 (line in Coconut source)
def renderSVG_(path: str, options: SVGOptions, d: QDiagram) -> IO[Unit]:  #637 (line in Coconut source)
    """
    renderSVG' :: FilePath -> Options SVG V2 n -> QDiagram SVG V2 n Any -> IO ()
    """  #640 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, renderBS(renderDia(SVG(), options, d)))  #641 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderSVG_)  #637 (line in Coconut source)


@_coconut_tco  #644 (line in Coconut source)
def renderPretty(path: str, size: SizeSpec, d: QDiagram) -> IO[Unit]:  #644 (line in Coconut source)
    """
    renderPretty :: FilePath -> SizeSpec V2 n -> QDiagram SVG V2 n Any -> IO ()
    -- with every element on a line of its own
    """  #648 (line in Coconut source)
    return _coconut_tail_call_of(renderPretty_)(path, SVGOptions(size, idPrefix=_prefix(path)), d)  #649 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderPretty)  #644 (line in Coconut source)


@_coconut_tco  #652 (line in Coconut source)
def renderPretty_(path: str, options: SVGOptions, d: QDiagram) -> IO[Unit]:  #652 (line in Coconut source)
    """
    renderPretty' :: FilePath -> Options SVG V2 n -> QDiagram SVG V2 n Any -> IO ()
    """  #655 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, prettyText(renderDia(SVG(), options, d)).encode("utf-8"))  #656 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderPretty_)  #652 (line in Coconut source)


@_coconut_tco  #659 (line in Coconut source)
def loadImageSVG(path: str) -> IO[QDiagram]:  #659 (line in Coconut source)
    """
    loadImageSVG :: FilePath -> IO (QDiagram SVG V2 n Any)
    -- which fails if it isn't an image
    """  #663 (line in Coconut source)
    return _coconut_tail_call_of(loadImageEmb(path).__bind__)(_coconut_partial(_loaded, path))  #664 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadImageSVG)  #659 (line in Coconut source)


if TYPE_CHECKING:  #667 (line in Coconut source)
    @_coconut_tco  #667 (line in Coconut source)
    def _loaded(path: str, img: Either[str, DImage]) -> IO[QDiagram]:  #667 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_8() -> None:  #667 (line in Coconut source)
            if _coconut.isinstance(img, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(img, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #667 (line in Coconut source)
                pass  #667 (line in Coconut source)
            else:  #667 (line in Coconut source)
                _coconut.match_must_be_total(img)  #667 (line in Coconut source)
        _coconut_case_fields_46 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #669 (line in Coconut source)
        _coconut_case_fields_47 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #670 (line in Coconut source)
        if _coconut.isinstance(img, Right):  #669 (line in Coconut source)
            _coconut_case_img_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(img))[0]  #669 (line in Coconut source)
            return IO.__pure__(image(_coconut_case_img_0))  #669 (line in Coconut source)
        if _coconut.isinstance(img, Left):  #670 (line in Coconut source)
            e = _coconut.data_fields_tuple(_coconut.fields_of(Left)(img))[0]  #670 (line in Coconut source)
            return ioError(userError(f"loadImageSVG: {path}: {e}"))  #670 (line in Coconut source)


        # SVG's own things:


        raise _coconut.NotImplementedError  #667 (line in Coconut source)
else:  #667 (line in Coconut source)
    @_coconut_tco  #667 (line in Coconut source)
    @_coconut_match_params('2 path, img', {"path": 'str', "img": 'Either[str, DImage]', "return": 'IO[QDiagram]'})  #667 (line in Coconut source)
    def _loaded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #667 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #667 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #667 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #667 (line in Coconut source)
        if not _coconut_match_check_12:  #669 (line in Coconut source)
            if _coconut_match_args_len == 2:  #669 (line in Coconut source)
                _coconut_match_temp_126 = _coconut_match_args[1]  #669 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_126, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #669 (line in Coconut source)
                    _coconut_match_temp_127 = _coconut_match_fields(_coconut_match_temp_126, Right, 'Right', 1)  # type: _coconut_matched_fields  #669 (line in Coconut source)
                    if _coconut_match_temp_127 is not None:  #669 (line in Coconut source)
                        _coconut_match_set_name_img = _coconut_match_temp_127[0]  #669 (line in Coconut source)
                        if not _coconut_match_kwargs:  #669 (line in Coconut source)
                            _coconut_match_check_12 = True  #669 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_127 is None:  #669 (line in Coconut source)
                        _coconut_match_check_12 = None  #669 (line in Coconut source)
                        _coconut_match_left_out_12 = (_coconut_match_temp_126, Right, 'Right', 1, ())  #669 (line in Coconut source)
            if _coconut_match_check_12:  #669 (line in Coconut source)
                img = _coconut_match_set_name_img  #669 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(image(img))  #669 (line in Coconut source)

        if not _coconut_match_check_12:  #670 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("path" not in _coconut_match_kwargs):  #670 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_args[0]  #670 (line in Coconut source)
                _coconut_match_temp_128 = _coconut_match_args[1]  #670 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_128, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #670 (line in Coconut source)
                    _coconut_match_temp_129 = _coconut_match_fields(_coconut_match_temp_128, Left, 'Left', 1)  # type: _coconut_matched_fields  #670 (line in Coconut source)
                    if _coconut_match_temp_129 is not None:  #670 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_129[0]  #670 (line in Coconut source)
                        if not _coconut_match_kwargs:  #670 (line in Coconut source)
                            _coconut_match_check_12 = True  #670 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_129 is None:  #670 (line in Coconut source)
                        _coconut_match_check_12 = None  #670 (line in Coconut source)
                        _coconut_match_left_out_12 = (_coconut_match_temp_128, Left, 'Left', 1, ())  #670 (line in Coconut source)
            if _coconut_match_check_12:  #670 (line in Coconut source)
                path = _coconut_match_set_name_path  #670 (line in Coconut source)
                e = _coconut_match_set_name_e  #670 (line in Coconut source)

                return _coconut_tail_call_of(ioError)(userError(f"loadImageSVG: {path}: {e}"))  #670 (line in Coconut source)






        if not _coconut_match_check_12:  #667 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _loaded', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_12 is None and _coconut_match_left_out_12)  #667 (line in Coconut source)




@instance(Element)  #676 (line in Coconut source)
class _TransformableElement():  #677 (line in Coconut source)
    @_coconut_tco  #678 (line in Coconut source)
    def __transform__(self, t: Transformation) -> Element:  #678 (line in Coconut source)
        return _coconut_tail_call_of(with_)(T.cast(Element, self), [(_coconut_op_U3c_U3c_U2d)(Transform_, _matrix(t)),])  #679 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #679 (line in Coconut source)

@_coconut_tco  #682 (line in Coconut source)
def elementToDiagram(element: Element) -> QDiagram:  #682 (line in Coconut source)
    """
    elementToDiagram :: Element -> Diagram B
    -- any SVG as a diagram, which doesn't take up room. Inside of it, y goes
    --  down, as it does in SVG (in Haskell, it would be upside down).
    """  #687 (line in Coconut source)
    return _coconut_tail_call_of(mkQD)(with_(g_([], element), [(_coconut_op_U3c_U3c_U2d)(Transform_, "scale(1,-1)"),]), emptyEnvelope)  #688 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elementToDiagram)  #682 (line in Coconut source)


@_coconut_tco  #691 (line in Coconut source)
def svgAttr(name: str, value: str, d: QDiagram) -> QDiagram:  #691 (line in Coconut source)
    """
    svgAttr :: String -> String -> QDiagram SVG V2 n Any -> QDiagram SVG V2 n Any
    """  #694 (line in Coconut source)
    return _coconut_tail_call_of(keyVal)((name, value), d)  #695 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(svgAttr)  #691 (line in Coconut source)


@_coconut_tco  #698 (line in Coconut source)
def svgId(name: str, d: QDiagram) -> QDiagram:  #698 (line in Coconut source)
    """
    svgId :: String -> QDiagram SVG V2 n Any -> QDiagram SVG V2 n Any
    """  #701 (line in Coconut source)
    return _coconut_tail_call_of(svgAttr)("id", name, d)  #702 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(svgId)  #698 (line in Coconut source)


@_coconut_tco  #705 (line in Coconut source)
def svgClass(name: str, d: QDiagram) -> QDiagram:  #705 (line in Coconut source)
    """
    svgClass :: String -> QDiagram SVG V2 n Any -> QDiagram SVG V2 n Any
    """  #708 (line in Coconut source)
    return _coconut_tail_call_of(svgAttr)("class", name, d)  #709 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(svgClass)  #705 (line in Coconut source)


@_coconut_tco  #712 (line in Coconut source)
def svgTitle(title: str, d: QDiagram) -> QDiagram:  #712 (line in Coconut source)
    """
    svgTitle :: String -> QDiagram SVG V2 n Any -> QDiagram SVG V2 n Any
    -- which is shown when the mouse is on it
    """  #716 (line in Coconut source)
    return _coconut_tail_call_of(svgAttr)("title", title, d)  #717 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(svgTitle)  #712 (line in Coconut source)


__all__ = [  #720 (line in Coconut source)
    "B",  #721 (line in Coconut source)
    "SVG",  #722 (line in Coconut source)
    "SVGOptions",  #723 (line in Coconut source)
    "sizeSpec",  #724 (line in Coconut source)
    "svgDefinitions",  #725 (line in Coconut source)
    "idPrefix",  #726 (line in Coconut source)
    "svgAttributes",  #727 (line in Coconut source)
    "generateDoctype",  #728 (line in Coconut source)
    "renderSVG",  #729 (line in Coconut source)
    "renderSVG_",  #730 (line in Coconut source)
    "renderPretty",  #731 (line in Coconut source)
    "renderPretty_",  #732 (line in Coconut source)
    "loadImageSVG",  #733 (line in Coconut source)
    "elementToDiagram",  #734 (line in Coconut source)
    "dataUri",  #735 (line in Coconut source)
    "svgAttr",  #736 (line in Coconut source)
    "svgId",  #737 (line in Coconut source)
    "svgClass",  #738 (line in Coconut source)
    "svgTitle"]  #739 (line in Coconut source)
