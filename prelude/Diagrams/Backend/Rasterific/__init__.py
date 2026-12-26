#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6a364727

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Diagrams/Backend/Rasterific/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.Backend.Rasterific (the diagrams-rasterific package): drawing diagrams
as images of pixels.

    unsafePerformIO(renderRasterific("circle.png", mkWidth(400), circle(1) |> fc$(blue)))
    renderDia(Rasterific(), RasterificOptions(mkWidth(400)), circle(1))  # an Image[PixelRGBA8]

A diagram looks the same as it does as SVG. Its text is drawn with the system's
fonts: see Diagrams.Backend.Rasterific.Text.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.classes import noInstance  #14 (line in Coconut source)
from prelude.base.instances import defines  #15 (line in Coconut source)
from prelude.base.instances import method  #15 (line in Coconut source)
from prelude.base.io import IO  #16 (line in Coconut source)
from prelude.base.io import ioError  #16 (line in Coconut source)
from prelude.base.io import putStrLn  #16 (line in Coconut source)
from prelude.base.io import unsafePerformIO  #16 (line in Coconut source)
from prelude.base.io import userError  #16 (line in Coconut source)
from prelude.base.types import Either  #17 (line in Coconut source)
from prelude.base.types import Left  #17 (line in Coconut source)
from prelude.base.types import Right  #17 (line in Coconut source)
from prelude.base.types import Unit  #17 (line in Coconut source)
from prelude.base.types import maybe  #17 (line in Coconut source)
from prelude.Codec.Picture import decodeImage  #18 (line in Coconut source)
from prelude.Codec.Picture import writePng  #18 (line in Coconut source)
from prelude.Codec.Picture.Bitmap import writeBitmap  #19 (line in Coconut source)
from prelude.Codec.Picture.ColorQuant import PaletteOptions  #20 (line in Coconut source)
from prelude.Codec.Picture.ColorQuant import defaultPaletteOptions  #20 (line in Coconut source)
from prelude.Codec.Picture.ColorQuant import palettize  #20 (line in Coconut source)
from prelude.Codec.Picture.Gif import GifLooping  #25 (line in Coconut source)
from prelude.Codec.Picture.Gif import LoopingForever  #25 (line in Coconut source)
from prelude.Codec.Picture.Gif import LoopingNever  #25 (line in Coconut source)
from prelude.Codec.Picture.Gif import LoopingRepeat  #25 (line in Coconut source)
from prelude.Codec.Picture.Gif import encodeGifImages  #25 (line in Coconut source)
from prelude.Codec.Picture.Jpg import encodeJpegAtQuality  #32 (line in Coconut source)
from prelude.Codec.Picture.Tiff import writeTiff  #33 (line in Coconut source)
from prelude.Codec.Picture.Types import Image  #34 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGB8  #34 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGBA8  #34 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelYCbCr8  #34 (line in Coconut source)
from prelude.Codec.Picture.Types import convertImage  #34 (line in Coconut source)
from prelude.Codec.Picture.Types import convertRGBA8  #34 (line in Coconut source)
from prelude.Control.Lens.Getter import view  #42 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #43 (line in Coconut source)
from prelude.Data.ByteString import readFile  #44 (line in Coconut source)
from prelude.Data.ByteString import writeFile  #44 (line in Coconut source)
from prelude.Diagrams.Attributes import Dashing  #45 (line in Coconut source)
from prelude.Diagrams.Attributes import FillOpacity  #45 (line in Coconut source)
from prelude.Diagrams.Attributes import LineCap  #45 (line in Coconut source)
from prelude.Diagrams.Attributes import LineCapButt  #45 (line in Coconut source)
from prelude.Diagrams.Attributes import LineCapRound  #45 (line in Coconut source)
from prelude.Diagrams.Attributes import LineCapSquare  #45 (line in Coconut source)
from prelude.Diagrams.Attributes import LineJoin  #45 (line in Coconut source)
from prelude.Diagrams.Attributes import LineJoinBevel  #45 (line in Coconut source)
from prelude.Diagrams.Attributes import LineJoinMiter  #45 (line in Coconut source)
from prelude.Diagrams.Attributes import LineJoinRound  #45 (line in Coconut source)
from prelude.Diagrams.Attributes import LineMiterLimit  #45 (line in Coconut source)
from prelude.Diagrams.Attributes import LineWidth  #45 (line in Coconut source)
from prelude.Diagrams.Attributes import Opacity  #45 (line in Coconut source)
from prelude.Diagrams.Attributes import StrokeOpacity  #45 (line in Coconut source)
from prelude.Diagrams.Attributes import _lineCap  #45 (line in Coconut source)
from prelude.Diagrams.Attributes import _lineJoin  #45 (line in Coconut source)
from prelude.Diagrams.Attributes import colorToSRGBA  #45 (line in Coconut source)
from prelude.Diagrams.Backend.Rasterific.Text import fontNamed  #64 (line in Coconut source)
from prelude.Diagrams.Backend.Rasterific.Text import texterific  #64 (line in Coconut source)
from prelude.Diagrams.Backend.Rasterific.Text import texterific_  #64 (line in Coconut source)
from prelude.Diagrams.Backend.Rasterific.Text import textWidth  #64 (line in Coconut source)
from prelude.Diagrams.Core.Compile import renderDia  #70 (line in Coconut source)
from prelude.Diagrams.Core.Style import Style  #71 (line in Coconut source)
from prelude.Diagrams.Core.Style import getAttr  #71 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Transformation  #72 (line in Coconut source)
from prelude.Diagrams.Core.Transform import inv  #72 (line in Coconut source)
from prelude.Diagrams.Core.Types import Backend  #73 (line in Coconut source)
from prelude.Diagrams.Core.Types import OpacityGroup  #73 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #73 (line in Coconut source)
from prelude.Diagrams.Core.Types import RAnnot  #73 (line in Coconut source)
from prelude.Diagrams.Core.Types import RPrim  #73 (line in Coconut source)
from prelude.Diagrams.Core.Types import RStyle  #73 (line in Coconut source)
from prelude.Diagrams.Core.Types import RTree  #73 (line in Coconut source)
from prelude.Diagrams.Located import Located  #82 (line in Coconut source)
from prelude.Diagrams.Path import Path  #83 (line in Coconut source)
from prelude.Diagrams.Path import pathLocSegments  #83 (line in Coconut source)
from prelude.Diagrams.Segment import Cubic  #84 (line in Coconut source)
from prelude.Diagrams.Segment import Linear  #84 (line in Coconut source)
from prelude.Diagrams.Segment import Segment  #84 (line in Coconut source)
from prelude.Diagrams.Size import SizeSpec  #85 (line in Coconut source)
from prelude.Diagrams.Size import absolute  #85 (line in Coconut source)
from prelude.Diagrams.Size import specToSize  #85 (line in Coconut source)
from prelude.Diagrams.Trail import isLoop  #86 (line in Coconut source)
from prelude.Diagrams.TwoD.Adjust import adjustDia2D  #87 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import LG  #88 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import RG  #88 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import SC  #88 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import AnyColour  #88 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import FillTexture  #88 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import GradPad  #88 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import GradReflect  #88 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import GradRepeat  #88 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import GradientStop  #88 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import LGradient  #88 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import LineTexture  #88 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import RGradient  #88 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import SpreadMethod  #88 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import Texture  #88 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import getFillTexture  #88 (line in Coconut source)
from prelude.Diagrams.TwoD.Image import DImage  #105 (line in Coconut source)
from prelude.Diagrams.TwoD.Image import ImageData  #105 (line in Coconut source)
from prelude.Diagrams.TwoD.Image import ImageNative  #105 (line in Coconut source)
from prelude.Diagrams.TwoD.Image import ImageRaster  #105 (line in Coconut source)
from prelude.Diagrams.TwoD.Image import ImageRef  #105 (line in Coconut source)
from prelude.Diagrams.TwoD.Path import Clip  #112 (line in Coconut source)
from prelude.Diagrams.TwoD.Path import EvenOdd  #112 (line in Coconut source)
from prelude.Diagrams.TwoD.Path import _fillRule  #112 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import BaselineText  #113 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import BoxAlignedText  #113 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import Font  #113 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontSize  #113 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import Text  #113 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import TextAlignment  #113 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import _fontSlant  #113 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import _fontWeight  #113 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import getFontSize  #113 (line in Coconut source)
from prelude.Diagrams.TwoD.Transform import reflectionY  #124 (line in Coconut source)
from prelude.Graphics.Rasterific import Cap  #125 (line in Coconut source)
from prelude.Graphics.Rasterific import CapRound  #125 (line in Coconut source)
from prelude.Graphics.Rasterific import CapStraight  #125 (line in Coconut source)
from prelude.Graphics.Rasterific import CubicBezier  #125 (line in Coconut source)
from prelude.Graphics.Rasterific import Drawing  #125 (line in Coconut source)
from prelude.Graphics.Rasterific import FillEvenOdd  #125 (line in Coconut source)
from prelude.Graphics.Rasterific import FillWinding  #125 (line in Coconut source)
from prelude.Graphics.Rasterific import Join  #125 (line in Coconut source)
from prelude.Graphics.Rasterific import JoinMiter  #125 (line in Coconut source)
from prelude.Graphics.Rasterific import JoinRound  #125 (line in Coconut source)
from prelude.Graphics.Rasterific import Line  #125 (line in Coconut source)
from prelude.Graphics.Rasterific import Primitive  #125 (line in Coconut source)
from prelude.Graphics.Rasterific import Sampler  #125 (line in Coconut source)
from prelude.Graphics.Rasterific import SamplerPad  #125 (line in Coconut source)
from prelude.Graphics.Rasterific import SamplerReflect  #125 (line in Coconut source)
from prelude.Graphics.Rasterific import SamplerRepeat  #125 (line in Coconut source)
from prelude.Graphics.Rasterific import dashedStrokeWithOffset  #125 (line in Coconut source)
from prelude.Graphics.Rasterific import drawImage  #125 (line in Coconut source)
from prelude.Graphics.Rasterific import fill  #125 (line in Coconut source)
from prelude.Graphics.Rasterific import fillWithMethod  #125 (line in Coconut source)
from prelude.Graphics.Rasterific import printTextAt  #125 (line in Coconut source)
from prelude.Graphics.Rasterific import renderDrawingAtDpi  #125 (line in Coconut source)
from prelude.Graphics.Rasterific import withClipping  #125 (line in Coconut source)
from prelude.Graphics.Rasterific import withGroupOpacity  #125 (line in Coconut source)
from prelude.Graphics.Rasterific import withTexture  #125 (line in Coconut source)
from prelude.Graphics.Rasterific import withTransformation  #125 (line in Coconut source)
from prelude.Graphics.Rasterific.Texture import linearGradientTexture  #153 (line in Coconut source)
from prelude.Graphics.Rasterific.Texture import radialGradientWithFocusTexture  #153 (line in Coconut source)
from prelude.Graphics.Rasterific.Texture import transformTexture  #153 (line in Coconut source)
from prelude.Graphics.Rasterific.Texture import uniformTexture  #153 (line in Coconut source)
from prelude.Graphics.Rasterific.Texture import withSampler  #153 (line in Coconut source)
from prelude.Graphics.Rasterific.Transformations import Transformation as RTransformation  #160 (line in Coconut source)
from prelude.Graphics.Text.TrueType import PointSize  #161 (line in Coconut source)
from prelude.Graphics.Text.TrueType import fontHeightAtDpi  #161 (line in Coconut source)
from prelude.Linear.Affine import P  #162 (line in Coconut source)
from prelude.Linear.V2 import V2  #163 (line in Coconut source)
from prelude.System.FilePath import takeExtension  #164 (line in Coconut source)


class RasterificOptions(_coconut.NamedTuple("RasterificOptions", [("size", 'SizeSpec')])):  #167 (line in Coconut source)
    """
    data Options Rasterific V2 n = RasterificOptions { _sizeSpec :: SizeSpec V2 n }
    -- how large the image is, in pixels
    """  #171 (line in Coconut source)


    #: sizeSpec :: Lens' (Options Rasterific V2 n) (SizeSpec V2 n)
    __slots__ = ()  #167 (line in Coconut source)
    _coconut_is_data = True  #167 (line in Coconut source)
    __match_args__ = ('size',)  #167 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #167 (line in Coconut source)
    def __eq__(self, other):  #167 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #167 (line in Coconut source)
    def __hash__(self):  #167 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #167 (line in Coconut source)
    if not TYPE_CHECKING:  #167 (line in Coconut source)
        size: SizeSpec  #167 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #167 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #167 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #167 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #167 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #167 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #167 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #167 (line in Coconut source)
    def __new__(cls, size: SizeSpec=absolute):  #167 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (size,))  #167 (line in Coconut source)
    if not TYPE_CHECKING:  #167 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #167 (line in Coconut source)
        _field_defaults = {"size": __new__.__defaults__[0]}  #167 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #167 (line in Coconut source)

sizeSpec = lens(((lambda _coconut_obj: _coconut_obj.size) if TYPE_CHECKING else _coconut.operator.attrgetter("size")), lambda opts, x: opts._replace(size=x))  #175 (line in Coconut source)

#: how much later a frame of a GIF is shown, in hundredths of a second
if TYPE_CHECKING:  #178 (line in Coconut source)
    GifDelay = _coconut.TypeAliasType("GifDelay", 'int')  # type: _coconut.typing.TypeAlias  #178 (line in Coconut source)
else:  #178 (line in Coconut source)
    GifDelay = _coconut_type_alias('GifDelay', 'int', _coconut.globals())  #178 (line in Coconut source)


# (with this, fonts' sizes are in pixels)
_DPI = 72  #181 (line in Coconut source)


# Styles:


@_coconut_tco  #187 (line in Coconut source)
def _matrix(t: Transformation) -> RTransformation:  #187 (line in Coconut source)
    return _coconut_tail_call_of(RTransformation)(  #187 (line in Coconut source)
        t.xx, t.xy, t.dx, t.yx, t.yy, t.dy)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matrix)  #187 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def _color(opacity: float, c: AnyColour) -> PixelRGBA8:  #192 (line in Coconut source)
    red, green, blue, alpha = colorToSRGBA(c)  #193 (line in Coconut source)
    return _coconut_tail_call_of(PixelRGBA8)(  #194 (line in Coconut source)
        *(min(255, max(0, round(255 * x))) for x in (red, green, blue, alpha * opacity)))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_color)  #192 (line in Coconut source)


if TYPE_CHECKING:  #199 (line in Coconut source)
    @_coconut_tco  #199 (line in Coconut source)
    def _sampler(spread: SpreadMethod) -> Sampler:  #199 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #199 (line in Coconut source)
            if _coconut.isinstance(spread, _coconut.unhandled_data_type(GradPad, 0)[0] or GradPad) or _coconut.isinstance(spread, _coconut.unhandled_data_type(GradReflect, 0)[0] or GradReflect) or _coconut.isinstance(spread, _coconut.unhandled_data_type(GradRepeat, 0)[0] or GradRepeat):  #199 (line in Coconut source)
                pass  #199 (line in Coconut source)
            else:  #199 (line in Coconut source)
                _coconut.match_must_be_total(spread)  #199 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, GradPad, 'GradPad', 0)  # type: _coconut_matched_fields  #201 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, GradReflect, 'GradReflect', 0)  # type: _coconut_matched_fields  #202 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, GradRepeat, 'GradRepeat', 0)  # type: _coconut_matched_fields  #203 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(GradPad, _coconut.typing.cast(GradPad, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #201 (line in Coconut source)
        if _coconut.is_instance(spread, _coconut_case_instance_0):  #201 (line in Coconut source)
            return SamplerPad()  #201 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(GradReflect, _coconut.typing.cast(GradReflect, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #202 (line in Coconut source)
        if _coconut.is_instance(spread, _coconut_case_instance_1):  #202 (line in Coconut source)
            return SamplerReflect()  #202 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(GradRepeat, _coconut.typing.cast(GradRepeat, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #203 (line in Coconut source)
        if _coconut.is_instance(spread, _coconut_case_instance_2):  #203 (line in Coconut source)
            return SamplerRepeat()  #203 (line in Coconut source)


        raise _coconut.NotImplementedError  #199 (line in Coconut source)
else:  #199 (line in Coconut source)
    @_coconut_tco  #199 (line in Coconut source)
    @_coconut_match_params('1 spread', {"spread": 'SpreadMethod', "return": 'Sampler'})  #199 (line in Coconut source)
    def _sampler(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #199 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #199 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #199 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #199 (line in Coconut source)
        if not _coconut_match_check_0:  #201 (line in Coconut source)
            if _coconut_match_args_len == 1:  #201 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #201 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, GradPad):  #201 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, GradPad, 'GradPad', 0)  # type: _coconut_matched_fields  #201 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #201 (line in Coconut source)
                        if not _coconut_match_kwargs:  #201 (line in Coconut source)
                            _coconut_match_check_0 = True  #201 (line in Coconut source)
            if _coconut_match_check_0:  #201 (line in Coconut source)

                return _coconut_tail_call_of(SamplerPad)()  #201 (line in Coconut source)

        if not _coconut_match_check_0:  #202 (line in Coconut source)
            if _coconut_match_args_len == 1:  #202 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #202 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, GradReflect):  #202 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, GradReflect, 'GradReflect', 0)  # type: _coconut_matched_fields  #202 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #202 (line in Coconut source)
                        if not _coconut_match_kwargs:  #202 (line in Coconut source)
                            _coconut_match_check_0 = True  #202 (line in Coconut source)
            if _coconut_match_check_0:  #202 (line in Coconut source)

                return _coconut_tail_call_of(SamplerReflect)()  #202 (line in Coconut source)

        if not _coconut_match_check_0:  #203 (line in Coconut source)
            if _coconut_match_args_len == 1:  #203 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #203 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, GradRepeat):  #203 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, GradRepeat, 'GradRepeat', 0)  # type: _coconut_matched_fields  #203 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #203 (line in Coconut source)
                        if not _coconut_match_kwargs:  #203 (line in Coconut source)
                            _coconut_match_check_0 = True  #203 (line in Coconut source)
            if _coconut_match_check_0:  #203 (line in Coconut source)

                return _coconut_tail_call_of(SamplerRepeat)()  #203 (line in Coconut source)



        if _coconut_match_check_0 is False:  #199 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _sampler', _coconut_match_args, _coconut_match_kwargs)  #199 (line in Coconut source)




if TYPE_CHECKING:  #206 (line in Coconut source)
    @_coconut_tco  #206 (line in Coconut source)
    def _texture(opacity: float, texture: Texture) -> T.Any:  #206 (line in Coconut source)
        """A color or a gradient, that can be seen through as much as the opacity says."""  #206 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #206 (line in Coconut source)
            if _coconut.isinstance(texture, _coconut.unhandled_data_type(SC, 1)[0] or SC) or _coconut.isinstance(texture, _coconut.unhandled_data_type(LG, 1)[0] or LG) and _coconut.isinstance(texture, _coconut.unhandled_data_type(RG, 1)[0] or RG):  #206 (line in Coconut source)
                pass  #206 (line in Coconut source)
            elif _coconut.isinstance(texture, _coconut.unhandled_data_type(LG, 1)[0] or LG):  #206 (line in Coconut source)
                _coconut.match_unhandled(texture)  #206 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(LG)(texture))[0]  #206 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(LGradient, 5)[0] or LGradient):  #206 (line in Coconut source)
                    _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(LGradient)(_coconut_exhaustiveness_field_0))[1]  #206 (line in Coconut source)
                    _coconut_exhaustiveness_field_2 = _coconut.data_fields_tuple(_coconut.fields_of(LGradient)(_coconut_exhaustiveness_field_0))[2]  #206 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(P, 1)[0] or P):  #206 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.unhandled_data_type(P, 1)[0] or P):  #206 (line in Coconut source)
                            pass  #206 (line in Coconut source)
                        else:  #206 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_exhaustiveness_field_2)  #206 (line in Coconut source)
                    else:  #206 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #206 (line in Coconut source)
                else:  #206 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #206 (line in Coconut source)
            elif _coconut.isinstance(texture, _coconut.unhandled_data_type(RG, 1)[0] or RG):  #206 (line in Coconut source)
                _coconut.match_unhandled(texture)  #206 (line in Coconut source)
                _coconut_exhaustiveness_field_3 = _coconut.data_fields_tuple(_coconut.fields_of(RG)(texture))[0]  #206 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(RGradient, 7)[0] or RGradient):  #206 (line in Coconut source)
                    _coconut_exhaustiveness_field_4 = _coconut.data_fields_tuple(_coconut.fields_of(RGradient)(_coconut_exhaustiveness_field_3))[1]  #206 (line in Coconut source)
                    _coconut_exhaustiveness_field_5 = _coconut.data_fields_tuple(_coconut.fields_of(RGradient)(_coconut_exhaustiveness_field_3))[3]  #206 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_4, _coconut.unhandled_data_type(P, 1)[0] or P):  #206 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_5, _coconut.unhandled_data_type(P, 1)[0] or P):  #206 (line in Coconut source)
                            pass  #206 (line in Coconut source)
                        else:  #206 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_exhaustiveness_field_5)  #206 (line in Coconut source)
                    else:  #206 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_4)  #206 (line in Coconut source)
                else:  #206 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_3)  #206 (line in Coconut source)
            else:  #206 (line in Coconut source)
                _coconut.match_must_be_total(texture)  #206 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, SC, 'SC', 1)  # type: _coconut_matched_fields  #209 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, LG, 'LG', 1)  # type: _coconut_matched_fields  #210 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, LGradient, 'LGradient', 5)  # type: _coconut_matched_fields  #210 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, P, 'P', 1)  # type: _coconut_matched_fields  #210 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, RG, 'RG', 1)  # type: _coconut_matched_fields  #212 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, RGradient, 'RGradient', 7)  # type: _coconut_matched_fields  #212 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, P, 'P', 1)  # type: _coconut_matched_fields  #212 (line in Coconut source)
        if _coconut.isinstance(texture, SC):  #209 (line in Coconut source)
            c = _coconut.data_fields_tuple(_coconut.fields_of(SC)(texture))[0]  #209 (line in Coconut source)
            return uniformTexture(_color(opacity, c))  #209 (line in Coconut source)
        if _coconut.isinstance(texture, LG) and _coconut.bool():  #210 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(LG)(texture))[0]  #210 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, LGradient)  #210 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(LGradient)(_coconut_case_item_0))[1]  #210 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, P)  #210 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(LGradient)(_coconut_case_item_0))[2]  #210 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, P)  #210 (line in Coconut source)
            _coconut_case_stops_0 = _coconut.data_fields_tuple(_coconut.fields_of(LGradient)(_coconut_case_item_0))[0]  #210 (line in Coconut source)
            start = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_case_item_1))[0]  #210 (line in Coconut source)
            end = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_case_item_2))[0]  #210 (line in Coconut source)
            _coconut_case_t_0 = _coconut.data_fields_tuple(_coconut.fields_of(LGradient)(_coconut_case_item_0))[3]  #210 (line in Coconut source)
            _coconut_case_spread_0 = _coconut.data_fields_tuple(_coconut.fields_of(LGradient)(_coconut_case_item_0))[4]  #210 (line in Coconut source)
            return _placed(_coconut_case_t_0, _coconut_case_spread_0, linearGradientTexture(_stops(opacity, _coconut_case_stops_0), start, end))  #211 (line in Coconut source)
        if _coconut.isinstance(texture, RG) and _coconut.bool():  #212 (line in Coconut source)
            r0 = _coconut_sentinel  #212 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(RG)(texture))[0]  #212 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, RGradient)  #212 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(RGradient)(_coconut_case_item_3))[1]  #212 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, P)  #212 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(RGradient)(_coconut_case_item_3))[3]  #212 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, P)  #212 (line in Coconut source)
            _coconut_case_stops_1 = _coconut.data_fields_tuple(_coconut.fields_of(RGradient)(_coconut_case_item_3))[0]  #212 (line in Coconut source)
            c0 = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_case_item_4))[0]  #212 (line in Coconut source)
            c1 = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_case_item_5))[0]  #212 (line in Coconut source)
            r1 = _coconut.data_fields_tuple(_coconut.fields_of(RGradient)(_coconut_case_item_3))[4]  #212 (line in Coconut source)
            _coconut_case_t_1 = _coconut.data_fields_tuple(_coconut.fields_of(RGradient)(_coconut_case_item_3))[5]  #212 (line in Coconut source)
            _coconut_case_spread_1 = _coconut.data_fields_tuple(_coconut.fields_of(RGradient)(_coconut_case_item_3))[6]  #212 (line in Coconut source)
            # (a gradient starts in the middle of the inner circle, which gets the first color)
            circles = [  #214 (line in Coconut source)
                *(stop._replace(fraction=0.0) for stop in _coconut_case_stops_1[:1]), *(  #215 (line in Coconut source)
                    stop._replace(fraction=(r0 + stop.fraction * (r1 - r0)) / r1)  #217 (line in Coconut source)
                    for stop in _coconut_case_stops_1)]  #218 (line in Coconut source)
            return _placed(  #221 (line in Coconut source)
                _coconut_case_t_1, _coconut_case_spread_1,  #223 (line in Coconut source)
                radialGradientWithFocusTexture(_stops(opacity, circles), c1, r1, c0))  #224 (line in Coconut source)


        raise _coconut.NotImplementedError  #206 (line in Coconut source)
else:  #206 (line in Coconut source)
    @_coconut_tco  #206 (line in Coconut source)
    @_coconut_match_params('2 opacity, texture', {"opacity": 'float', "texture": 'Texture', "return": 'T.Any'})  #206 (line in Coconut source)
    def _texture(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #206 (line in Coconut source)
        """A color or a gradient, that can be seen through as much as the opacity says."""  #206 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #206 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #206 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #206 (line in Coconut source)
        if not _coconut_match_check_1:  #209 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("opacity" not in _coconut_match_kwargs):  #209 (line in Coconut source)
                _coconut_match_set_name_opacity = _coconut_match_args[0]  #209 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #209 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, SC):  #209 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, SC, 'SC', 1)  # type: _coconut_matched_fields  #209 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #209 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_7[0]  #209 (line in Coconut source)
                        if not _coconut_match_kwargs:  #209 (line in Coconut source)
                            _coconut_match_check_1 = True  #209 (line in Coconut source)
            if _coconut_match_check_1:  #209 (line in Coconut source)
                opacity = _coconut_match_set_name_opacity  #209 (line in Coconut source)
                c = _coconut_match_set_name_c  #209 (line in Coconut source)

                return _coconut_tail_call_of(uniformTexture)(_color(opacity, c))  #209 (line in Coconut source)

        if not _coconut_match_check_1:  #210 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("opacity" not in _coconut_match_kwargs):  #210 (line in Coconut source)
                _coconut_match_set_name_opacity = _coconut_match_args[0]  #210 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #210 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, LG):  #210 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, LG, 'LG', 1)  # type: _coconut_matched_fields  #210 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #210 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[0]  #210 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_10, LGradient):  #210 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, LGradient, 'LGradient', 5)  # type: _coconut_matched_fields  #210 (line in Coconut source)
                            if _coconut_match_temp_11 is not None:  #210 (line in Coconut source)
                                _coconut_match_set_name_stops = _coconut_match_temp_11[0]  #210 (line in Coconut source)
                                _coconut_match_temp_12 = _coconut_match_temp_11[1]  #210 (line in Coconut source)
                                _coconut_match_temp_13 = _coconut_match_temp_11[2]  #210 (line in Coconut source)
                                _coconut_match_set_name_t = _coconut_match_temp_11[3]  #210 (line in Coconut source)
                                _coconut_match_set_name_spread = _coconut_match_temp_11[4]  #210 (line in Coconut source)
                                if (_coconut.isinstance(_coconut_match_temp_12, P)) and (_coconut.isinstance(_coconut_match_temp_13, P)):  #210 (line in Coconut source)
                                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, P, 'P', 1)  # type: _coconut_matched_fields  #210 (line in Coconut source)
                                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_13, P, 'P', 1)  # type: _coconut_matched_fields  #210 (line in Coconut source)
                                    if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_15 is not None):  #210 (line in Coconut source)
                                        _coconut_match_set_name_start = _coconut_match_temp_14[0]  #210 (line in Coconut source)
                                        _coconut_match_set_name_end = _coconut_match_temp_15[0]  #210 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #210 (line in Coconut source)
                                            _coconut_match_check_1 = True  #210 (line in Coconut source)
            if _coconut_match_check_1:  #210 (line in Coconut source)
                opacity = _coconut_match_set_name_opacity  #210 (line in Coconut source)
                stops = _coconut_match_set_name_stops  #210 (line in Coconut source)
                start = _coconut_match_set_name_start  #210 (line in Coconut source)
                end = _coconut_match_set_name_end  #210 (line in Coconut source)
                t = _coconut_match_set_name_t  #210 (line in Coconut source)
                spread = _coconut_match_set_name_spread  #210 (line in Coconut source)

                return _coconut_tail_call_of(_placed)(t, spread, linearGradientTexture(_stops(opacity, stops), start, end))  #211 (line in Coconut source)

        if not _coconut_match_check_1:  #212 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("opacity" not in _coconut_match_kwargs):  #212 (line in Coconut source)
                _coconut_match_set_name_opacity = _coconut_match_args[0]  #212 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #212 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, RG):  #212 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, RG, 'RG', 1)  # type: _coconut_matched_fields  #212 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #212 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17[0]  #212 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_18, RGradient):  #212 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, RGradient, 'RGradient', 7)  # type: _coconut_matched_fields  #212 (line in Coconut source)
                            if _coconut_match_temp_19 is not None:  #212 (line in Coconut source)
                                _coconut_match_set_name_stops = _coconut_match_temp_19[0]  #212 (line in Coconut source)
                                _coconut_match_temp_20 = _coconut_match_temp_19[1]  #212 (line in Coconut source)
                                _coconut_match_set_name_r0 = _coconut_match_temp_19[2]  #212 (line in Coconut source)
                                _coconut_match_temp_21 = _coconut_match_temp_19[3]  #212 (line in Coconut source)
                                _coconut_match_set_name_r1 = _coconut_match_temp_19[4]  #212 (line in Coconut source)
                                _coconut_match_set_name_t = _coconut_match_temp_19[5]  #212 (line in Coconut source)
                                _coconut_match_set_name_spread = _coconut_match_temp_19[6]  #212 (line in Coconut source)
                                if (_coconut.isinstance(_coconut_match_temp_20, P)) and (_coconut.isinstance(_coconut_match_temp_21, P)):  #212 (line in Coconut source)
                                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_20, P, 'P', 1)  # type: _coconut_matched_fields  #212 (line in Coconut source)
                                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, P, 'P', 1)  # type: _coconut_matched_fields  #212 (line in Coconut source)
                                    if (_coconut_match_temp_22 is not None) and (_coconut_match_temp_23 is not None):  #212 (line in Coconut source)
                                        _coconut_match_set_name_c0 = _coconut_match_temp_22[0]  #212 (line in Coconut source)
                                        _coconut_match_set_name_c1 = _coconut_match_temp_23[0]  #212 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #212 (line in Coconut source)
                                            _coconut_match_check_1 = True  #212 (line in Coconut source)
            if _coconut_match_check_1:  #212 (line in Coconut source)
                opacity = _coconut_match_set_name_opacity  #212 (line in Coconut source)
                stops = _coconut_match_set_name_stops  #212 (line in Coconut source)
                c0 = _coconut_match_set_name_c0  #212 (line in Coconut source)
                r0 = _coconut_match_set_name_r0  #212 (line in Coconut source)
                c1 = _coconut_match_set_name_c1  #212 (line in Coconut source)
                r1 = _coconut_match_set_name_r1  #212 (line in Coconut source)
                t = _coconut_match_set_name_t  #212 (line in Coconut source)
                spread = _coconut_match_set_name_spread  #212 (line in Coconut source)

                circles = [  #214 (line in Coconut source)
                    *(stop._replace(fraction=0.0) for stop in stops[:1]), *(  #215 (line in Coconut source)
                        stop._replace(fraction=(r0 + stop.fraction * (r1 - r0)) / r1)  #217 (line in Coconut source)
                        for stop in stops)]  #218 (line in Coconut source)
                return _coconut_tail_call_of(_placed)(  #221 (line in Coconut source)
                    t,  #222 (line in Coconut source)
                    spread,  #223 (line in Coconut source)
                    radialGradientWithFocusTexture(_stops(opacity, circles), c1, r1, c0))  #224 (line in Coconut source)



        if _coconut_match_check_1 is False:  #206 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _texture', _coconut_match_args, _coconut_match_kwargs)  #206 (line in Coconut source)




@_coconut_tco  #228 (line in Coconut source)
def _placed(t: Transformation, spread: SpreadMethod, gradient: T.Any) -> T.Any:  #228 (line in Coconut source)
    return _coconut_tail_call_of(transformTexture)(_matrix(inv(t)), withSampler(_sampler(spread), gradient))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_placed)  #228 (line in Coconut source)


def _stops(opacity: float, stops: _coconut.typing.Sequence[GradientStop]) -> T.List[(_coconut.typing.Tuple[float, PixelRGBA8])]:  #232 (line in Coconut source)
    return [(stop.fraction, _color(opacity, stop.color)) for stop in stops]  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stops)  #232 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #236 (line in Coconut source)

@_coconut_tco  #236 (line in Coconut source)
def _part(  #236 (line in Coconut source)
    style: Style,  #237 (line in Coconut source)
    kind: type,  #238 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], _coconut_typevar_A_0], default: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #239 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(default, func, getAttr(kind, style))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_part)  #236 (line in Coconut source)


if TYPE_CHECKING:  #244 (line in Coconut source)
    @_coconut_tco  #244 (line in Coconut source)
    def _cap(cap: LineCap) -> Cap:  #244 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #244 (line in Coconut source)
            if _coconut.isinstance(cap, _coconut.unhandled_data_type(LineCapButt, 0)[0] or LineCapButt) or _coconut.isinstance(cap, _coconut.unhandled_data_type(LineCapRound, 0)[0] or LineCapRound) or _coconut.isinstance(cap, _coconut.unhandled_data_type(LineCapSquare, 0)[0] or LineCapSquare):  #244 (line in Coconut source)
                pass  #244 (line in Coconut source)
            else:  #244 (line in Coconut source)
                _coconut.match_must_be_total(cap)  #244 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, LineCapButt, 'LineCapButt', 0)  # type: _coconut_matched_fields  #246 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, LineCapRound, 'LineCapRound', 0)  # type: _coconut_matched_fields  #247 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, LineCapSquare, 'LineCapSquare', 0)  # type: _coconut_matched_fields  #248 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(LineCapButt, _coconut.typing.cast(LineCapButt, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #246 (line in Coconut source)
        if _coconut.is_instance(cap, _coconut_case_instance_3):  #246 (line in Coconut source)
            return CapStraight(0)  #246 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(LineCapRound, _coconut.typing.cast(LineCapRound, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #247 (line in Coconut source)
        if _coconut.is_instance(cap, _coconut_case_instance_4):  #247 (line in Coconut source)
            return CapRound()  #247 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(LineCapSquare, _coconut.typing.cast(LineCapSquare, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #248 (line in Coconut source)
        if _coconut.is_instance(cap, _coconut_case_instance_5):  #248 (line in Coconut source)
            return CapStraight(1)  #248 (line in Coconut source)


        raise _coconut.NotImplementedError  #244 (line in Coconut source)
else:  #244 (line in Coconut source)
    @_coconut_tco  #244 (line in Coconut source)
    @_coconut_match_params('1 cap', {"cap": 'LineCap', "return": 'Cap'})  #244 (line in Coconut source)
    def _cap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #244 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #244 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #244 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #244 (line in Coconut source)
        if not _coconut_match_check_2:  #246 (line in Coconut source)
            if _coconut_match_args_len == 1:  #246 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #246 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, LineCapButt):  #246 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, LineCapButt, 'LineCapButt', 0)  # type: _coconut_matched_fields  #246 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #246 (line in Coconut source)
                        if not _coconut_match_kwargs:  #246 (line in Coconut source)
                            _coconut_match_check_2 = True  #246 (line in Coconut source)
            if _coconut_match_check_2:  #246 (line in Coconut source)

                return _coconut_tail_call_of(CapStraight)(0)  #246 (line in Coconut source)

        if not _coconut_match_check_2:  #247 (line in Coconut source)
            if _coconut_match_args_len == 1:  #247 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #247 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, LineCapRound):  #247 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, LineCapRound, 'LineCapRound', 0)  # type: _coconut_matched_fields  #247 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #247 (line in Coconut source)
                        if not _coconut_match_kwargs:  #247 (line in Coconut source)
                            _coconut_match_check_2 = True  #247 (line in Coconut source)
            if _coconut_match_check_2:  #247 (line in Coconut source)

                return _coconut_tail_call_of(CapRound)()  #247 (line in Coconut source)

        if not _coconut_match_check_2:  #248 (line in Coconut source)
            if _coconut_match_args_len == 1:  #248 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #248 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, LineCapSquare):  #248 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, LineCapSquare, 'LineCapSquare', 0)  # type: _coconut_matched_fields  #248 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #248 (line in Coconut source)
                        if not _coconut_match_kwargs:  #248 (line in Coconut source)
                            _coconut_match_check_2 = True  #248 (line in Coconut source)
            if _coconut_match_check_2:  #248 (line in Coconut source)

                return _coconut_tail_call_of(CapStraight)(1)  #248 (line in Coconut source)



        if _coconut_match_check_2 is False:  #244 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _cap', _coconut_match_args, _coconut_match_kwargs)  #244 (line in Coconut source)




if TYPE_CHECKING:  #251 (line in Coconut source)
    @_coconut_tco  #251 (line in Coconut source)
    def _join(join: LineJoin, limit: float) -> Join:  #251 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #251 (line in Coconut source)
            if _coconut.isinstance(join, _coconut.unhandled_data_type(LineJoinMiter, 0)[0] or LineJoinMiter) or _coconut.isinstance(join, _coconut.unhandled_data_type(LineJoinRound, 0)[0] or LineJoinRound) or _coconut.isinstance(join, _coconut.unhandled_data_type(LineJoinBevel, 0)[0] or LineJoinBevel):  #251 (line in Coconut source)
                pass  #251 (line in Coconut source)
            else:  #251 (line in Coconut source)
                _coconut.match_must_be_total(join)  #251 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, LineJoinMiter, 'LineJoinMiter', 0)  # type: _coconut_matched_fields  #253 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, LineJoinRound, 'LineJoinRound', 0)  # type: _coconut_matched_fields  #254 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, LineJoinBevel, 'LineJoinBevel', 0)  # type: _coconut_matched_fields  #255 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(LineJoinMiter, _coconut.typing.cast(LineJoinMiter, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #253 (line in Coconut source)
        if _coconut.is_instance(join, _coconut_case_instance_6):  #253 (line in Coconut source)
            return JoinMiter(1 / limit if limit > 1 else 1.0)  #253 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(LineJoinRound, _coconut.typing.cast(LineJoinRound, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #254 (line in Coconut source)
        if _coconut.is_instance(join, _coconut_case_instance_7):  #254 (line in Coconut source)
            return JoinRound()  #254 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(LineJoinBevel, _coconut.typing.cast(LineJoinBevel, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #255 (line in Coconut source)
        if _coconut.is_instance(join, _coconut_case_instance_8):  #255 (line in Coconut source)
            return JoinMiter(1.0)  #255 (line in Coconut source)


        # Drawing:


        raise _coconut.NotImplementedError  #251 (line in Coconut source)
else:  #251 (line in Coconut source)
    @_coconut_tco  #251 (line in Coconut source)
    @_coconut_match_params('1 join, limit', {"join": 'LineJoin', "limit": 'float', "return": 'Join'})  #251 (line in Coconut source)
    def _join(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #251 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #251 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #251 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #251 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #251 (line in Coconut source)
        if not _coconut_match_check_3:  #253 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #253 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("limit" in _coconut_match_kwargs)):  #253 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #253 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("limit")  #253 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, LineJoinMiter):  #253 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_30, LineJoinMiter, 'LineJoinMiter', 0)  # type: _coconut_matched_fields  #253 (line in Coconut source)
                    _coconut_match_set_name_limit = _coconut_match_temp_31  #253 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #253 (line in Coconut source)
                        if not _coconut_match_kwargs:  #253 (line in Coconut source)
                            _coconut_match_check_3 = True  #253 (line in Coconut source)
            if _coconut_match_check_3:  #253 (line in Coconut source)
                limit = _coconut_match_set_name_limit  #253 (line in Coconut source)

                return _coconut_tail_call_of(JoinMiter)(1 / limit if limit > 1 else 1.0)  #253 (line in Coconut source)

        if not _coconut_match_check_3:  #254 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #254 (line in Coconut source)
            if _coconut_match_args_len == 2:  #254 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #254 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, LineJoinRound):  #254 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, LineJoinRound, 'LineJoinRound', 0)  # type: _coconut_matched_fields  #254 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #254 (line in Coconut source)
                        if not _coconut_match_kwargs:  #254 (line in Coconut source)
                            _coconut_match_check_3 = True  #254 (line in Coconut source)
            if _coconut_match_check_3:  #254 (line in Coconut source)

                return _coconut_tail_call_of(JoinRound)()  #254 (line in Coconut source)

        if not _coconut_match_check_3:  #255 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #255 (line in Coconut source)
            if _coconut_match_args_len == 2:  #255 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #255 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, LineJoinBevel):  #255 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, LineJoinBevel, 'LineJoinBevel', 0)  # type: _coconut_matched_fields  #255 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #255 (line in Coconut source)
                        if not _coconut_match_kwargs:  #255 (line in Coconut source)
                            _coconut_match_check_3 = True  #255 (line in Coconut source)
            if _coconut_match_check_3:  #255 (line in Coconut source)

                return _coconut_tail_call_of(JoinMiter)(1.0)  #255 (line in Coconut source)






        if _coconut_match_check_3 is False:  #251 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _join', _coconut_match_args, _coconut_match_kwargs)  #251 (line in Coconut source)




_nothing: Drawing[Unit] = Drawing.__mempty__()  #261 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #261 (line in Coconut source)


if TYPE_CHECKING:  #264 (line in Coconut source)
    @_coconut_tco  #264 (line in Coconut source)
    def _primitive(segment: Located[Segment]) -> Primitive:  #264 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #264 (line in Coconut source)
            if _coconut.isinstance(segment, _coconut.unhandled_data_type(Located, 2)[0] or Located):  #264 (line in Coconut source)
                _coconut_exhaustiveness_field_6 = _coconut.data_fields_tuple(_coconut.fields_of(Located)(segment))[0]  #264 (line in Coconut source)
                _coconut_exhaustiveness_field_7 = _coconut.data_fields_tuple(_coconut.fields_of(Located)(segment))[1]  #264 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_6, _coconut.unhandled_data_type(P, 1)[0] or P):  #264 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_7, _coconut.unhandled_data_type(Linear, 1)[0] or Linear) or _coconut.isinstance(_coconut_exhaustiveness_field_7, _coconut.unhandled_data_type(Cubic, 3)[0] or Cubic):  #264 (line in Coconut source)
                        pass  #264 (line in Coconut source)
                    else:  #264 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_7)  #264 (line in Coconut source)
                else:  #264 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_6)  #264 (line in Coconut source)
            else:  #264 (line in Coconut source)
                _coconut.match_must_be_total(segment)  #264 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, Located, 'Located', 2)  # type: _coconut_matched_fields  #266 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, P, 'P', 1)  # type: _coconut_matched_fields  #266 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, Linear, 'Linear', 1)  # type: _coconut_matched_fields  #266 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, Located, 'Located', 2)  # type: _coconut_matched_fields  #267 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, P, 'P', 1)  # type: _coconut_matched_fields  #267 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, Cubic, 'Cubic', 3)  # type: _coconut_matched_fields  #267 (line in Coconut source)
        if _coconut.isinstance(segment, Located) and _coconut.bool():  #266 (line in Coconut source)
            _coconut_case_item_6 = _coconut.data_fields_tuple(_coconut.fields_of(Located)(segment))[0]  #266 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, P)  #266 (line in Coconut source)
            _coconut_case_item_7 = _coconut.data_fields_tuple(_coconut.fields_of(Located)(segment))[1]  #266 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, Linear)  #266 (line in Coconut source)
            _coconut_case_p_0 = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_case_item_6))[0]  #266 (line in Coconut source)
            _coconut_case_v_0 = _coconut.data_fields_tuple(_coconut.fields_of(Linear)(_coconut_case_item_7))[0]  #266 (line in Coconut source)
            return Line(_coconut_case_p_0, _coconut_case_p_0 + _coconut_case_v_0)  #266 (line in Coconut source)
        if _coconut.isinstance(segment, Located) and _coconut.bool():  #267 (line in Coconut source)
            _coconut_case_item_8 = _coconut.data_fields_tuple(_coconut.fields_of(Located)(segment))[0]  #267 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, P)  #267 (line in Coconut source)
            _coconut_case_item_9 = _coconut.data_fields_tuple(_coconut.fields_of(Located)(segment))[1]  #267 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, Cubic)  #267 (line in Coconut source)
            _coconut_case_p_1 = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_case_item_8))[0]  #267 (line in Coconut source)
            c1 = _coconut.data_fields_tuple(_coconut.fields_of(Cubic)(_coconut_case_item_9))[0]  #267 (line in Coconut source)
            c2 = _coconut.data_fields_tuple(_coconut.fields_of(Cubic)(_coconut_case_item_9))[1]  #267 (line in Coconut source)
            _coconut_case_v_1 = _coconut.data_fields_tuple(_coconut.fields_of(Cubic)(_coconut_case_item_9))[2]  #267 (line in Coconut source)
            return CubicBezier(_coconut_case_p_1, _coconut_case_p_1 + c1, _coconut_case_p_1 + c2, _coconut_case_p_1 + _coconut_case_v_1)  #267 (line in Coconut source)


        raise _coconut.NotImplementedError  #264 (line in Coconut source)
else:  #264 (line in Coconut source)
    @_coconut_tco  #264 (line in Coconut source)
    @_coconut_match_params('1 segment', {"segment": 'Located[Segment]', "return": 'Primitive'})  #264 (line in Coconut source)
    def _primitive(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #264 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #264 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #264 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #264 (line in Coconut source)
        if not _coconut_match_check_4:  #266 (line in Coconut source)
            if _coconut_match_args_len == 1:  #266 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #266 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Located):  #266 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, Located, 'Located', 2)  # type: _coconut_matched_fields  #266 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #266 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_temp_38[0]  #266 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_temp_38[1]  #266 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_39, P)) and (_coconut.isinstance(_coconut_match_temp_40, Linear)):  #266 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_39, P, 'P', 1)  # type: _coconut_matched_fields  #266 (line in Coconut source)
                            _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_40, Linear, 'Linear', 1)  # type: _coconut_matched_fields  #266 (line in Coconut source)
                            if (_coconut_match_temp_41 is not None) and (_coconut_match_temp_42 is not None):  #266 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_41[0]  #266 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_match_temp_42[0]  #266 (line in Coconut source)
                                if not _coconut_match_kwargs:  #266 (line in Coconut source)
                                    _coconut_match_check_4 = True  #266 (line in Coconut source)
            if _coconut_match_check_4:  #266 (line in Coconut source)
                p = _coconut_match_set_name_p  #266 (line in Coconut source)
                v = _coconut_match_set_name_v  #266 (line in Coconut source)

                return _coconut_tail_call_of(Line)(p, p + v)  #266 (line in Coconut source)

        if not _coconut_match_check_4:  #267 (line in Coconut source)
            if _coconut_match_args_len == 1:  #267 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #267 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Located):  #267 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, Located, 'Located', 2)  # type: _coconut_matched_fields  #267 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #267 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_temp_44[0]  #267 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_temp_44[1]  #267 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_45, P)) and (_coconut.isinstance(_coconut_match_temp_46, Cubic)):  #267 (line in Coconut source)
                            _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_45, P, 'P', 1)  # type: _coconut_matched_fields  #267 (line in Coconut source)
                            _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_46, Cubic, 'Cubic', 3)  # type: _coconut_matched_fields  #267 (line in Coconut source)
                            if (_coconut_match_temp_47 is not None) and (_coconut_match_temp_48 is not None):  #267 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_47[0]  #267 (line in Coconut source)
                                _coconut_match_set_name_c1 = _coconut_match_temp_48[0]  #267 (line in Coconut source)
                                _coconut_match_set_name_c2 = _coconut_match_temp_48[1]  #267 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_match_temp_48[2]  #267 (line in Coconut source)
                                if not _coconut_match_kwargs:  #267 (line in Coconut source)
                                    _coconut_match_check_4 = True  #267 (line in Coconut source)
            if _coconut_match_check_4:  #267 (line in Coconut source)
                p = _coconut_match_set_name_p  #267 (line in Coconut source)
                c1 = _coconut_match_set_name_c1  #267 (line in Coconut source)
                c2 = _coconut_match_set_name_c2  #267 (line in Coconut source)
                v = _coconut_match_set_name_v  #267 (line in Coconut source)

                return _coconut_tail_call_of(CubicBezier)(p, p + c1, p + c2, p + v)  #267 (line in Coconut source)



        if _coconut_match_check_4 is False:  #264 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _primitive', _coconut_match_args, _coconut_match_kwargs)  #264 (line in Coconut source)




def _primitives(path: Path) -> T.List[T.List[Primitive]]:  #270 (line in Coconut source)
    return [list(map(_primitive, segments)) for segments in pathLocSegments(path)]  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_primitives)  #270 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def _stroked(style: Style, opacity: float, path: Path) -> Drawing[Unit]:  #274 (line in Coconut source)
    """The line of a path."""  #275 (line in Coconut source)
    width = _part(style, LineWidth, ((lambda _coconut_obj: _coconut_obj.getLineWidth) if TYPE_CHECKING else _coconut.operator.attrgetter("getLineWidth")), 0.0)  #276 (line in Coconut source)
    texture = _part(style, LineTexture, ((lambda _coconut_obj: _coconut_obj.getLineTexture) if TYPE_CHECKING else _coconut.operator.attrgetter("getLineTexture")), None)  #277 (line in Coconut source)
    if not width or texture is None:  #278 (line in Coconut source)
        return _nothing  #279 (line in Coconut source)
    lengths, offset = _part(style, Dashing, lambda x: (x.lengths, x.offset), ((), 0.0))  #280 (line in Coconut source)
    join = _join(  #281 (line in Coconut source)
        (view)(_lineJoin, style), _part(style, LineMiterLimit, ((lambda _coconut_obj: _coconut_obj.getLineMiterLimit) if TYPE_CHECKING else _coconut.operator.attrgetter("getLineMiterLimit")), 10.0))  #282 (line in Coconut source)
    cap = _cap((view)(_lineCap, style))  #284 (line in Coconut source)
    drawn = dashedStrokeWithOffset(  #285 (line in Coconut source)
        offset, lengths, width, join, (cap, cap), _primitives(path))  #286 (line in Coconut source)
    return _coconut_tail_call_of(withTexture)(  #288 (line in Coconut source)
        _texture(opacity * _part(style, StrokeOpacity, ((lambda _coconut_obj: _coconut_obj.getStrokeOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getStrokeOpacity")), 1.0), texture),  #289 (line in Coconut source)
        drawn)  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stroked)  #274 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def _filled(style: Style, opacity: float, path: Path) -> Drawing[Unit]:  #294 (line in Coconut source)
    """What's inside of a path, which it only has if it's all loops."""  #295 (line in Coconut source)
    texture = _part(style, FillTexture, getFillTexture, None)  #296 (line in Coconut source)
    if texture is None or not all(map(isLoop, path.trails)):  #297 (line in Coconut source)
        return _nothing  #298 (line in Coconut source)
    rule = (  #299 (line in Coconut source)
        FillEvenOdd()  #300 (line in Coconut source)
        if (isinstance)((view)(_fillRule, style), EvenOdd)  #301 (line in Coconut source)
        else FillWinding())  #302 (line in Coconut source)
    return _coconut_tail_call_of(withTexture)(  #304 (line in Coconut source)
        _texture(opacity * _part(style, FillOpacity, ((lambda _coconut_obj: _coconut_obj.getFillOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getFillOpacity")), 1.0), texture),  #305 (line in Coconut source)
        fillWithMethod(rule, _primitives(path)))  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_filled)  #294 (line in Coconut source)


if TYPE_CHECKING:  #310 (line in Coconut source)
    @_coconut_tco  #310 (line in Coconut source)
    def _drawn_prim(style: Style, prim: T.Any) -> Drawing[Unit]:  #310 (line in Coconut source)

        _coconut_case_fields_22 = _coconut_match_fields(None, Text, 'Text', 3)  # type: _coconut_matched_fields  #315 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, DImage, 'DImage', 4)  # type: _coconut_matched_fields  #333 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(Path, _coconut.typing.cast(Path, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #312 (line in Coconut source)
        if _coconut.is_instance(prim, _coconut_case_instance_9):  #312 (line in Coconut source)
            path = prim  #312 (line in Coconut source)
            _coconut_case_opacity_0 = _part(style, Opacity, ((lambda _coconut_obj: _coconut_obj.getOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getOpacity")), 1.0)  #313 (line in Coconut source)
            return _filled(style, _coconut_case_opacity_0, path).__mappend__(_stroked(style, _coconut_case_opacity_0, path))  #314 (line in Coconut source)
        if _coconut.isinstance(prim, Text):  #315 (line in Coconut source)
            _coconut_case_t_2 = _coconut.data_fields_tuple(_coconut.fields_of(Text)(prim))[0]  #315 (line in Coconut source)
            alignment = _coconut.data_fields_tuple(_coconut.fields_of(Text)(prim))[1]  #315 (line in Coconut source)
            s = _coconut.data_fields_tuple(_coconut.fields_of(Text)(prim))[2]  #315 (line in Coconut source)
            font_ = fontNamed(  #316 (line in Coconut source)
                _part(style, Font, ((lambda _coconut_obj: _coconut_obj.getFont) if TYPE_CHECKING else _coconut.operator.attrgetter("getFont")), "sans-serif"),  #317 (line in Coconut source)
                (view)(_fontSlant,  #318 (line in Coconut source)
                style), (view)(_fontWeight, style))  #319 (line in Coconut source)
            size = _part(style, FontSize, getFontSize, 1.0)  #321 (line in Coconut source)
            upright = _coconut_case_t_2.__mappend__(reflectionY)  #322 (line in Coconut source)
            fill_ = _part(  #323 (line in Coconut source)
                style, FillTexture, _coconut_base_compose(getFillTexture, (_coconut.operator.methodcaller("__transform__", inv(upright)), 0, False)), None)  #324 (line in Coconut source)
            _coconut_case_opacity_1 = _part(style, Opacity, ((lambda _coconut_obj: _coconut_obj.getOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getOpacity")), 1.0) * _part(  #326 (line in Coconut source)
                style, FillOpacity, ((lambda _coconut_obj: _coconut_obj.getFillOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getFillOpacity")), 1.0)  #327 (line in Coconut source)
            return _nothing if fill_ is None else withTransformation(_matrix(upright), withTexture(  #329 (line in Coconut source)
                _texture(_coconut_case_opacity_1, fill_),  #330 (line in Coconut source)
                printTextAt(font_, PointSize(size), _start(alignment, font_, size, s), s)))  #331 (line in Coconut source)
        if _coconut.isinstance(prim, DImage):  #333 (line in Coconut source)
            contents = _coconut.data_fields_tuple(_coconut.fields_of(DImage)(prim))[0]  #333 (line in Coconut source)
            w = _coconut.data_fields_tuple(_coconut.fields_of(DImage)(prim))[1]  #333 (line in Coconut source)
            h = _coconut.data_fields_tuple(_coconut.fields_of(DImage)(prim))[2]  #333 (line in Coconut source)
            _coconut_case_t_3 = _coconut.data_fields_tuple(_coconut.fields_of(DImage)(prim))[3]  #333 (line in Coconut source)
            _coconut_case_opacity_2 = _part(style, Opacity, ((lambda _coconut_obj: _coconut_obj.getOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getOpacity")), 1.0)  #334 (line in Coconut source)
            drawn = withTransformation(  #335 (line in Coconut source)
                _matrix(_coconut_case_t_3.__mappend__(reflectionY)),  #336 (line in Coconut source)
                drawImage(_pixels(contents), 0, V2(-w / 2, -h / 2)))  #337 (line in Coconut source)
            return drawn if _coconut_case_opacity_2 == 1 else withGroupOpacity(round(255 * _coconut_case_opacity_2), drawn)  #339 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(Drawing, _coconut.typing.cast(Drawing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #340 (line in Coconut source)
        if _coconut.is_instance(prim, _coconut_case_instance_10):  #340 (line in Coconut source)
            drawing = prim  #340 (line in Coconut source)
            return drawing  #340 (line in Coconut source)
        _coconut_case_x_0 = prim  #341 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__render__"):  #341 (line in Coconut source)
            return _drawn_prim(  #341 (line in Coconut source)
                style, method(_coconut_case_x_0, "__render__")(Rasterific()))  #342 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #344 (line in Coconut source)
        return noInstance("Renderable", _coconut_case_x_1)  #344 (line in Coconut source)


else:  #310 (line in Coconut source)
    @_coconut_tco  #310 (line in Coconut source)
    @_coconut_match_params('2 style, prim', {"style": 'Style', "prim": 'T.Any', "return": 'Drawing[Unit]'})  #310 (line in Coconut source)
    def _drawn_prim(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #310 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #310 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #310 (line in Coconut source)
        while True:  #310 (line in Coconut source)
            _coconut_match_check_5 = False  # type: _coconut.bool  #310 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #310 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #310 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #310 (line in Coconut source)
            if not _coconut_match_check_5:  #312 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #312 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("path" in _coconut_match_kwargs)):  #312 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("style")  #312 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("path")  #312 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_50, Path):  #312 (line in Coconut source)
                        _coconut_match_set_name_style = _coconut_match_temp_49  #312 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_50  #312 (line in Coconut source)
                        if not _coconut_match_kwargs:  #312 (line in Coconut source)
                            _coconut_match_check_5 = True  #312 (line in Coconut source)
                if _coconut_match_check_5:  #312 (line in Coconut source)
                    style = _coconut_match_set_name_style  #312 (line in Coconut source)
                    path = _coconut_match_set_name_path  #312 (line in Coconut source)

                    opacity = _part(style, Opacity, ((lambda _coconut_obj: _coconut_obj.getOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getOpacity")), 1.0)  #313 (line in Coconut source)
                    return _coconut_tail_call_of(_filled(style, opacity, path).__mappend__)(_stroked(style, opacity, path))  #314 (line in Coconut source)

            if not _coconut_match_check_5:  #315 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #315 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("style" not in _coconut_match_kwargs):  #315 (line in Coconut source)
                    _coconut_match_set_name_style = _coconut_match_args[0]  #315 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[1]  #315 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_51, Text):  #315 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_51, Text, 'Text', 3)  # type: _coconut_matched_fields  #315 (line in Coconut source)
                        if _coconut_match_temp_52 is not None:  #315 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_52[0]  #315 (line in Coconut source)
                            _coconut_match_set_name_alignment = _coconut_match_temp_52[1]  #315 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_52[2]  #315 (line in Coconut source)
                            if not _coconut_match_kwargs:  #315 (line in Coconut source)
                                _coconut_match_check_5 = True  #315 (line in Coconut source)
                if _coconut_match_check_5:  #315 (line in Coconut source)
                    style = _coconut_match_set_name_style  #315 (line in Coconut source)
                    t = _coconut_match_set_name_t  #315 (line in Coconut source)
                    alignment = _coconut_match_set_name_alignment  #315 (line in Coconut source)
                    s = _coconut_match_set_name_s  #315 (line in Coconut source)

                    font_ = fontNamed(  #316 (line in Coconut source)
                        _part(style, Font, ((lambda _coconut_obj: _coconut_obj.getFont) if TYPE_CHECKING else _coconut.operator.attrgetter("getFont")), "sans-serif"),  #317 (line in Coconut source)
                        (view)(_fontSlant,  #318 (line in Coconut source)
                        style), (view)(_fontWeight, style))  #319 (line in Coconut source)
                    size = _part(style, FontSize, getFontSize, 1.0)  #321 (line in Coconut source)
                    upright = t.__mappend__(reflectionY)  #322 (line in Coconut source)
                    fill_ = _part(  #323 (line in Coconut source)
                        style, FillTexture, _coconut_base_compose(getFillTexture, (_coconut.operator.methodcaller("__transform__", inv(upright)), 0, False)), None)  #324 (line in Coconut source)
                    opacity = _part(style, Opacity, ((lambda _coconut_obj: _coconut_obj.getOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getOpacity")), 1.0) * _part(  #326 (line in Coconut source)
                        style, FillOpacity, ((lambda _coconut_obj: _coconut_obj.getFillOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getFillOpacity")), 1.0)  #327 (line in Coconut source)
                    if fill_ is None:  #329 (line in Coconut source)
                        return _nothing  #329 (line in Coconut source)
                    return _coconut_tail_call_of(withTransformation)(_matrix(upright), withTexture(  #329 (line in Coconut source)
                        _texture(opacity, fill_),  #330 (line in Coconut source)
                        printTextAt(font_, PointSize(size), _start(alignment, font_, size, s), s)))  #331 (line in Coconut source)

            if not _coconut_match_check_5:  #333 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #333 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("style" not in _coconut_match_kwargs):  #333 (line in Coconut source)
                    _coconut_match_set_name_style = _coconut_match_args[0]  #333 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[1]  #333 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_53, DImage):  #333 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut_match_fields(_coconut_match_temp_53, DImage, 'DImage', 4)  # type: _coconut_matched_fields  #333 (line in Coconut source)
                        if _coconut_match_temp_54 is not None:  #333 (line in Coconut source)
                            _coconut_match_set_name_contents = _coconut_match_temp_54[0]  #333 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_temp_54[1]  #333 (line in Coconut source)
                            _coconut_match_set_name_h = _coconut_match_temp_54[2]  #333 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_54[3]  #333 (line in Coconut source)
                            if not _coconut_match_kwargs:  #333 (line in Coconut source)
                                _coconut_match_check_5 = True  #333 (line in Coconut source)
                if _coconut_match_check_5:  #333 (line in Coconut source)
                    style = _coconut_match_set_name_style  #333 (line in Coconut source)
                    contents = _coconut_match_set_name_contents  #333 (line in Coconut source)
                    w = _coconut_match_set_name_w  #333 (line in Coconut source)
                    h = _coconut_match_set_name_h  #333 (line in Coconut source)
                    t = _coconut_match_set_name_t  #333 (line in Coconut source)

                    opacity = _part(style, Opacity, ((lambda _coconut_obj: _coconut_obj.getOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getOpacity")), 1.0)  #334 (line in Coconut source)
                    drawn = withTransformation(  #335 (line in Coconut source)
                        _matrix(t.__mappend__(reflectionY)),  #336 (line in Coconut source)
                        drawImage(_pixels(contents), 0, V2(-w / 2, -h / 2)))  #337 (line in Coconut source)
                    if opacity == 1:  #339 (line in Coconut source)
                        return drawn  #339 (line in Coconut source)
                    return _coconut_tail_call_of(withGroupOpacity)(round(255 * opacity), drawn)  #339 (line in Coconut source)

            if not _coconut_match_check_5:  #340 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #340 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("drawing" in _coconut_match_kwargs)):  #340 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("drawing")  #340 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_55, Drawing):  #340 (line in Coconut source)
                        _coconut_match_set_name_drawing = _coconut_match_temp_55  #340 (line in Coconut source)
                        if not _coconut_match_kwargs:  #340 (line in Coconut source)
                            _coconut_match_check_5 = True  #340 (line in Coconut source)
                if _coconut_match_check_5:  #340 (line in Coconut source)
                    drawing = _coconut_match_set_name_drawing  #340 (line in Coconut source)

                    return drawing  #340 (line in Coconut source)

            if not _coconut_match_check_5:  #341 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #341 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #341 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("style")  #341 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #341 (line in Coconut source)
                    _coconut_match_set_name_style = _coconut_match_temp_56  #341 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_57  #341 (line in Coconut source)
                    if not _coconut_match_kwargs:  #341 (line in Coconut source)
                        _coconut_match_check_5 = True  #341 (line in Coconut source)
                if _coconut_match_check_5:  #341 (line in Coconut source)
                    style = _coconut_match_set_name_style  #341 (line in Coconut source)
                    x = _coconut_match_set_name_x  #341 (line in Coconut source)
                    if (defines)(x, "__render__"):  #341 (line in Coconut source)

                        try:  #341 (line in Coconut source)
                            _coconut_tre_check_0 = _drawn_prim is _coconut_recursive_func_0  #341 (line in Coconut source)
                        except _coconut.NameError:  #341 (line in Coconut source)
                            _coconut_tre_check_0 = False  #341 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #341 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(  #341 (line in Coconut source)
                                style, method(x, "__render__")(Rasterific()))  #342 (line in Coconut source)
                            continue  #341 (line in Coconut source)
                        else:  #341 (line in Coconut source)
                            return _coconut_tail_call_of(_drawn_prim)(  #341 (line in Coconut source)
                                style, method(x, "__render__")(Rasterific()))  #342 (line in Coconut source)

                    else:  #341 (line in Coconut source)
                        _coconut_match_check_5 = False  #341 (line in Coconut source)

            if not _coconut_match_check_5:  #344 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #344 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #344 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #344 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_58  #344 (line in Coconut source)
                    if not _coconut_match_kwargs:  #344 (line in Coconut source)
                        _coconut_match_check_5 = True  #344 (line in Coconut source)
                if _coconut_match_check_5:  #344 (line in Coconut source)
                    x = _coconut_match_set_name_x  #344 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("Renderable", x)  #344 (line in Coconut source)



            if _coconut_match_check_5 is False:  #310 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _drawn_prim', _coconut_match_args, _coconut_match_kwargs)  #310 (line in Coconut source)
            return None  #310 (line in Coconut source)

    _coconut_recursive_func_0 = _drawn_prim  #310 (line in Coconut source)



if TYPE_CHECKING:  #347 (line in Coconut source)
    @_coconut_tco  #347 (line in Coconut source)
    def _start(alignment: TextAlignment, font: T.Any, size: float, s: str) -> V2[float]:  #347 (line in Coconut source)
        """Where a text's baseline starts, if its origin is somewhere in the box around it."""  #347 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #347 (line in Coconut source)
            if _coconut.isinstance(alignment, _coconut.unhandled_data_type(BaselineText, 0)[0] or BaselineText) or _coconut.isinstance(alignment, _coconut.unhandled_data_type(BoxAlignedText, 2)[0] or BoxAlignedText):  #347 (line in Coconut source)
                pass  #347 (line in Coconut source)
            else:  #347 (line in Coconut source)
                _coconut.match_must_be_total(alignment)  #347 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, BaselineText, 'BaselineText', 0)  # type: _coconut_matched_fields  #350 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, BoxAlignedText, 'BoxAlignedText', 2)  # type: _coconut_matched_fields  #351 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(BaselineText, _coconut.typing.cast(BaselineText, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #350 (line in Coconut source)
        if _coconut.is_instance(alignment, _coconut_case_instance_11):  #350 (line in Coconut source)
            return V2(0.0, 0.0)  #350 (line in Coconut source)
        if _coconut.isinstance(alignment, BoxAlignedText):  #351 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(BoxAlignedText)(alignment))[0]  #351 (line in Coconut source)
            y = _coconut.data_fields_tuple(_coconut.fields_of(BoxAlignedText)(alignment))[1]  #351 (line in Coconut source)
            above, below = fontHeightAtDpi(font, _DPI, PointSize(size))  #352 (line in Coconut source)
            return V2(-x * textWidth(font, size, s), y * above - (1 - y) * below)  #353 (line in Coconut source)


        raise _coconut.NotImplementedError  #347 (line in Coconut source)
else:  #347 (line in Coconut source)
    @_coconut_tco  #347 (line in Coconut source)
    @_coconut_match_params('1 alignment, font, size, s', {"alignment": 'TextAlignment', "font": 'T.Any', "size": 'float', "s": 'str', "return": 'V2[float]'})  #347 (line in Coconut source)
    def _start(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #347 (line in Coconut source)
        """Where a text's baseline starts, if its origin is somewhere in the box around it."""  #347 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #347 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #347 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #347 (line in Coconut source)
        if not _coconut_match_check_6:  #350 (line in Coconut source)
            if _coconut_match_args_len == 4:  #350 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0]  #350 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_59, BaselineText):  #350 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_fields(_coconut_match_temp_59, BaselineText, 'BaselineText', 0)  # type: _coconut_matched_fields  #350 (line in Coconut source)
                    if _coconut_match_temp_60 is not None:  #350 (line in Coconut source)
                        if not _coconut_match_kwargs:  #350 (line in Coconut source)
                            _coconut_match_check_6 = True  #350 (line in Coconut source)
            if _coconut_match_check_6:  #350 (line in Coconut source)

                return _coconut_tail_call_of(V2)(0.0, 0.0)  #350 (line in Coconut source)

        if not _coconut_match_check_6:  #351 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("font" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("size" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("s" in _coconut_match_kwargs)):  #351 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0]  #351 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("font")  #351 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("size")  #351 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("s")  #351 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_61, BoxAlignedText):  #351 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_fields(_coconut_match_temp_61, BoxAlignedText, 'BoxAlignedText', 2)  # type: _coconut_matched_fields  #351 (line in Coconut source)
                    _coconut_match_set_name_font = _coconut_match_temp_62  #351 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_63  #351 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_64  #351 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #351 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_65[0]  #351 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_65[1]  #351 (line in Coconut source)
                        if not _coconut_match_kwargs:  #351 (line in Coconut source)
                            _coconut_match_check_6 = True  #351 (line in Coconut source)
            if _coconut_match_check_6:  #351 (line in Coconut source)
                x = _coconut_match_set_name_x  #351 (line in Coconut source)
                y = _coconut_match_set_name_y  #351 (line in Coconut source)
                font = _coconut_match_set_name_font  #351 (line in Coconut source)
                size = _coconut_match_set_name_size  #351 (line in Coconut source)
                s = _coconut_match_set_name_s  #351 (line in Coconut source)

                above, below = fontHeightAtDpi(font, _DPI, PointSize(size))  #352 (line in Coconut source)
                return _coconut_tail_call_of(V2)(-x * textWidth(font, size, s), y * above - (1 - y) * below)  #353 (line in Coconut source)



        if _coconut_match_check_6 is False:  #347 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _start', _coconut_match_args, _coconut_match_kwargs)  #347 (line in Coconut source)




if TYPE_CHECKING:  #356 (line in Coconut source)
    @_coconut_tco  #356 (line in Coconut source)
    def _pixels(contents: ImageData) -> Image[PixelRGBA8]:  #356 (line in Coconut source)
        """An image, which is read now if it's only a link to a file."""  #356 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_6() -> None:  #356 (line in Coconut source)
            if _coconut.isinstance(contents, _coconut.unhandled_data_type(ImageRaster, 2)[0] or ImageRaster) or _coconut.isinstance(contents, _coconut.unhandled_data_type(ImageRef, 1)[0] or ImageRef) or _coconut.isinstance(contents, _coconut.unhandled_data_type(ImageNative, 1)[0] or ImageNative):  #356 (line in Coconut source)
                pass  #356 (line in Coconut source)
            else:  #356 (line in Coconut source)
                _coconut.match_must_be_total(contents)  #356 (line in Coconut source)
        _coconut_case_fields_26 = _coconut_match_fields(None, ImageRaster, 'ImageRaster', 2)  # type: _coconut_matched_fields  #359 (line in Coconut source)
        _coconut_case_fields_27 = _coconut_match_fields(None, ImageRef, 'ImageRef', 1)  # type: _coconut_matched_fields  #365 (line in Coconut source)
        _coconut_case_fields_28 = _coconut_match_fields(None, ImageNative, 'ImageNative', 1)  # type: _coconut_matched_fields  #366 (line in Coconut source)
        if _coconut.isinstance(contents, ImageRaster):  #359 (line in Coconut source)
            _coconut_case_contents_0 = _coconut.data_fields_tuple(_coconut.fields_of(ImageRaster)(contents))[0]  #359 (line in Coconut source)
            _coconut_case_match_to_0 = decodeImage(_coconut_case_contents_0)  #360 (line in Coconut source)
            _coconut_case_match_check_0 = False  # type: _coconut.bool  #361 (line in Coconut source)
            if TYPE_CHECKING:  #361 (line in Coconut source)
                _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #361 (line in Coconut source)
                _coconut_match_set_name_img = _coconut_sentinel  #361 (line in Coconut source)
                _coconut_case_img_0 = _coconut_sentinel  #361 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Right):  #361 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #361 (line in Coconut source)
                if _coconut_match_temp_66 is not None:  #361 (line in Coconut source)
                    _coconut_match_set_name_img = _coconut_match_temp_66[0]  #361 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #361 (line in Coconut source)
            if _coconut_case_match_check_0:  #361 (line in Coconut source)
                _coconut_case_img_0 = _coconut_match_set_name_img  #361 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #361 (line in Coconut source)
                return convertRGBA8(_coconut_case_img_0)  #362 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #363 (line in Coconut source)
                if TYPE_CHECKING:  #363 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #363 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #363 (line in Coconut source)
                    e = _coconut_sentinel  #363 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Left):  #363 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #363 (line in Coconut source)
                    if _coconut_match_temp_67 is not None:  #363 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_67[0]  #363 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #363 (line in Coconut source)
                if _coconut_case_match_check_0:  #363 (line in Coconut source)
                    e = _coconut_match_set_name_e  #363 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #363 (line in Coconut source)
                    raise ValueError(f"Diagrams.Backend.Rasterific: {e}")  #364 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #360 (line in Coconut source)
                if TYPE_CHECKING:  #360 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #360 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #360 (line in Coconut source)
                        _coconut.match_already_handled()  #360 (line in Coconut source)
                    else:  #360 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_0)  #360 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_0)  #360 (line in Coconut source)

            return None  #359 (line in Coconut source)
        if _coconut.isinstance(contents, ImageRef):  #365 (line in Coconut source)
            path = _coconut.data_fields_tuple(_coconut.fields_of(ImageRef)(contents))[0]  #365 (line in Coconut source)
            return _pixels(ImageRaster(unsafePerformIO(readFile(path)), ""))  #365 (line in Coconut source)
        if _coconut.isinstance(contents, ImageNative):  #366 (line in Coconut source)
            _coconut_case_img_1 = _coconut.data_fields_tuple(_coconut.fields_of(ImageNative)(contents))[0]  #366 (line in Coconut source)
            return convertRGBA8(_coconut_case_img_1)  #366 (line in Coconut source)


        raise _coconut.NotImplementedError  #356 (line in Coconut source)
else:  #356 (line in Coconut source)
    @_coconut_tco  #356 (line in Coconut source)
    @_coconut_match_params('1 contents', {"contents": 'ImageData', "return": 'Image[PixelRGBA8]'})  #356 (line in Coconut source)
    def _pixels(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #356 (line in Coconut source)
        """An image, which is read now if it's only a link to a file."""  #356 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #356 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #356 (line in Coconut source)
        while True:  #356 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #356 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #356 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #356 (line in Coconut source)
            if not _coconut_match_check_7:  #359 (line in Coconut source)
                if _coconut_match_args_len == 1:  #359 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[0]  #359 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_68, ImageRaster):  #359 (line in Coconut source)
                        _coconut_match_temp_69 = _coconut_match_fields(_coconut_match_temp_68, ImageRaster, 'ImageRaster', 2)  # type: _coconut_matched_fields  #359 (line in Coconut source)
                        if _coconut_match_temp_69 is not None:  #359 (line in Coconut source)
                            _coconut_match_set_name_contents = _coconut_match_temp_69[0]  #359 (line in Coconut source)
                            if not _coconut_match_kwargs:  #359 (line in Coconut source)
                                _coconut_match_check_7 = True  #359 (line in Coconut source)
                if _coconut_match_check_7:  #359 (line in Coconut source)
                    contents = _coconut_match_set_name_contents  #359 (line in Coconut source)

                    _coconut_case_match_to_0 = decodeImage(contents)  #360 (line in Coconut source)
                    _coconut_case_match_check_0 = False  # type: _coconut.bool  #361 (line in Coconut source)
                    if TYPE_CHECKING:  #361 (line in Coconut source)
                        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #361 (line in Coconut source)
                        _coconut_match_set_name_img = _coconut_sentinel  #361 (line in Coconut source)
                        img = _coconut_sentinel  #361 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #361 (line in Coconut source)
                        _coconut_match_temp_66 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #361 (line in Coconut source)
                        if _coconut_match_temp_66 is not None:  #361 (line in Coconut source)
                            _coconut_match_set_name_img = _coconut_match_temp_66[0]  #361 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #361 (line in Coconut source)
                    if _coconut_case_match_check_0:  #361 (line in Coconut source)
                        img = _coconut_match_set_name_img  #361 (line in Coconut source)
                    if _coconut_case_match_check_0 is True:  #361 (line in Coconut source)
                        return _coconut_tail_call_of(convertRGBA8)(img)  #362 (line in Coconut source)
                    if _coconut_case_match_check_0 is False:  #363 (line in Coconut source)
                        if TYPE_CHECKING:  #363 (line in Coconut source)
                            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #363 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_sentinel  #363 (line in Coconut source)
                            e = _coconut_sentinel  #363 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #363 (line in Coconut source)
                            _coconut_match_temp_67 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #363 (line in Coconut source)
                            if _coconut_match_temp_67 is not None:  #363 (line in Coconut source)
                                _coconut_match_set_name_e = _coconut_match_temp_67[0]  #363 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #363 (line in Coconut source)
                        if _coconut_case_match_check_0:  #363 (line in Coconut source)
                            e = _coconut_match_set_name_e  #363 (line in Coconut source)
                        if _coconut_case_match_check_0 is True:  #363 (line in Coconut source)
                            raise ValueError(f"Diagrams.Backend.Rasterific: {e}")  #364 (line in Coconut source)
                    if _coconut_case_match_check_0 is False:  #360 (line in Coconut source)
                        if TYPE_CHECKING:  #360 (line in Coconut source)
                            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #360 (line in Coconut source)
                            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #360 (line in Coconut source)
                                _coconut.match_already_handled()  #360 (line in Coconut source)
                            else:  #360 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_case_match_to_0)  #360 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_case_match_to_0)  #360 (line in Coconut source)


            if not _coconut_match_check_7:  #365 (line in Coconut source)
                if _coconut_match_args_len == 1:  #365 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[0]  #365 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_70, ImageRef):  #365 (line in Coconut source)
                        _coconut_match_temp_71 = _coconut_match_fields(_coconut_match_temp_70, ImageRef, 'ImageRef', 1)  # type: _coconut_matched_fields  #365 (line in Coconut source)
                        if _coconut_match_temp_71 is not None:  #365 (line in Coconut source)
                            _coconut_match_set_name_path = _coconut_match_temp_71[0]  #365 (line in Coconut source)
                            if not _coconut_match_kwargs:  #365 (line in Coconut source)
                                _coconut_match_check_7 = True  #365 (line in Coconut source)
                if _coconut_match_check_7:  #365 (line in Coconut source)
                    path = _coconut_match_set_name_path  #365 (line in Coconut source)

                    try:  #365 (line in Coconut source)
                        _coconut_tre_check_0 = _pixels is _coconut_recursive_func_1  #365 (line in Coconut source)
                    except _coconut.NameError:  #365 (line in Coconut source)
                        _coconut_tre_check_0 = False  #365 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #365 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(ImageRaster(unsafePerformIO(readFile(path)), ""))  #365 (line in Coconut source)
                        continue  #365 (line in Coconut source)
                    else:  #365 (line in Coconut source)
                        return _coconut_tail_call_of(_pixels)(ImageRaster(unsafePerformIO(readFile(path)), ""))  #365 (line in Coconut source)


            if not _coconut_match_check_7:  #366 (line in Coconut source)
                if _coconut_match_args_len == 1:  #366 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_args[0]  #366 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_72, ImageNative):  #366 (line in Coconut source)
                        _coconut_match_temp_73 = _coconut_match_fields(_coconut_match_temp_72, ImageNative, 'ImageNative', 1)  # type: _coconut_matched_fields  #366 (line in Coconut source)
                        if _coconut_match_temp_73 is not None:  #366 (line in Coconut source)
                            _coconut_match_set_name_img = _coconut_match_temp_73[0]  #366 (line in Coconut source)
                            if not _coconut_match_kwargs:  #366 (line in Coconut source)
                                _coconut_match_check_7 = True  #366 (line in Coconut source)
                if _coconut_match_check_7:  #366 (line in Coconut source)
                    img = _coconut_match_set_name_img  #366 (line in Coconut source)

                    return _coconut_tail_call_of(convertRGBA8)(img)  #366 (line in Coconut source)



            if _coconut_match_check_7 is False:  #356 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _pixels', _coconut_match_args, _coconut_match_kwargs)  #356 (line in Coconut source)
            return None  #356 (line in Coconut source)

    _coconut_recursive_func_1 = _pixels  #356 (line in Coconut source)



@_coconut_tco  #369 (line in Coconut source)
def _drawn(style: Style, tree: RTree) -> Drawing[Unit]:  #369 (line in Coconut source)
    def below(inner: Style) -> Drawing[Unit]:  #370 (line in Coconut source)
        return reduce(  #370 (line in Coconut source)
            lambda drawing, t: drawing.__mappend__(_drawn(inner, t)), tree.subForest, _nothing)  #371 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(below, None, lambda: {"Style": lambda: Style, "Drawing": lambda: Drawing, "Unit": lambda: Unit})  #370 (line in Coconut source)


    _coconut_case_match_to_1 = tree.rootLabel  #374 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #375 (line in Coconut source)
    if TYPE_CHECKING:  #375 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #375 (line in Coconut source)
        _coconut_match_set_name_prim = _coconut_sentinel  #375 (line in Coconut source)
        prim = _coconut_sentinel  #375 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, RPrim):  #375 (line in Coconut source)
        _coconut_match_temp_74 = _coconut_match_fields(_coconut_case_match_to_1, RPrim, 'RPrim', 1)  # type: _coconut_matched_fields  #375 (line in Coconut source)
        if _coconut_match_temp_74 is not None:  #375 (line in Coconut source)
            _coconut_match_set_name_prim = _coconut_match_temp_74[0]  #375 (line in Coconut source)
            _coconut_case_match_check_1 = True  #375 (line in Coconut source)
    if _coconut_case_match_check_1:  #375 (line in Coconut source)
        prim = _coconut_match_set_name_prim  #375 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #375 (line in Coconut source)
        return _coconut_tail_call_of(_drawn_prim)(style, prim)  #376 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #377 (line in Coconut source)
        if TYPE_CHECKING:  #377 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #377 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #377 (line in Coconut source)
            inner = _coconut_sentinel  #377 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, RStyle):  #377 (line in Coconut source)
            _coconut_match_temp_75 = _coconut_match_fields(_coconut_case_match_to_1, RStyle, 'RStyle', 1)  # type: _coconut_matched_fields  #377 (line in Coconut source)
            if _coconut_match_temp_75 is not None:  #377 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_75[0]  #377 (line in Coconut source)
                _coconut_case_match_check_1 = True  #377 (line in Coconut source)
        if _coconut_case_match_check_1:  #377 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #377 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #377 (line in Coconut source)
            # (what clips is only in one place, however many things are in it)
            clips = _part(inner, Clip, ((lambda _coconut_obj: _coconut_obj.paths) if TYPE_CHECKING else _coconut.operator.attrgetter("paths")), ())  #379 (line in Coconut source)
            return reduce(  #380 (line in Coconut source)
                lambda drawing, path: withClipping(fill(_primitives(path)), drawing),  #381 (line in Coconut source)
                clips,  #382 (line in Coconut source)
                below(style.__mappend__(inner)))  #383 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #385 (line in Coconut source)
        if TYPE_CHECKING:  #385 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #385 (line in Coconut source)
            _coconut_match_set_name_opacity = _coconut_sentinel  #385 (line in Coconut source)
            opacity = _coconut_sentinel  #385 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, RAnnot):  #385 (line in Coconut source)
            _coconut_match_temp_76 = _coconut_match_fields(_coconut_case_match_to_1, RAnnot, 'RAnnot', 1)  # type: _coconut_matched_fields  #385 (line in Coconut source)
            if _coconut_match_temp_76 is not None:  #385 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_temp_76[0]  #385 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_77, OpacityGroup):  #385 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_fields(_coconut_match_temp_77, OpacityGroup, 'OpacityGroup', 1)  # type: _coconut_matched_fields  #385 (line in Coconut source)
                    if _coconut_match_temp_78 is not None:  #385 (line in Coconut source)
                        _coconut_match_set_name_opacity = _coconut_match_temp_78[0]  #385 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #385 (line in Coconut source)
        if _coconut_case_match_check_1:  #385 (line in Coconut source)
            opacity = _coconut_match_set_name_opacity  #385 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #385 (line in Coconut source)
            return _coconut_tail_call_of(withGroupOpacity)(round(255 * opacity), below(style))  #386 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #387 (line in Coconut source)
        return _coconut_tail_call_of(below)(style)  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drawn)  #369 (line in Coconut source)


class Rasterific(Backend):  #391 (line in Coconut source)
    """
    data Rasterific = Rasterific
    -- which gives an Image PixelRGBA8, from RasterificOptions
    """  #395 (line in Coconut source)

    def __adjustDia__(  #397 (line in Coconut source)
        self,  #398 (line in Coconut source)
        options: RasterificOptions,  #399 (line in Coconut source)
        d: QDiagram) -> (  #400 (line in Coconut source)
        _coconut.typing.Tuple[RasterificOptions, Transformation, QDiagram]):  #401 (line in Coconut source)
        size, t, adjusted = adjustDia2D(options.size, d.__transform__(reflectionY))  #402 (line in Coconut source)
        return (RasterificOptions(size), t.__mappend__(reflectionY), adjusted)  #403 (line in Coconut source)


    @_coconut_tco  #405 (line in Coconut source)
    def __renderRTree__(  #405 (line in Coconut source)
        self,  #406 (line in Coconut source)
        options: RasterificOptions,  #407 (line in Coconut source)
        tree: RTree  #408 (line in Coconut source)
        ) -> Image[PixelRGBA8]:  #409 (line in Coconut source)
        w, h = specToSize(100, options.size)  #410 (line in Coconut source)
        return _coconut_tail_call_of(renderDrawingAtDpi)(  #411 (line in Coconut source)
            max(1, round(w)),  #412 (line in Coconut source)
            max(1, round(h)),  #413 (line in Coconut source)
            _DPI,  #414 (line in Coconut source)
            PixelRGBA8(0, 0, 0, 0),  #415 (line in Coconut source)
            _drawn(Style(), tree))  #416 (line in Coconut source)


    #: type B = Rasterific

    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #411 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #411 (line in Coconut source)

B = Rasterific  #421 (line in Coconut source)


# Files:


@_coconut_tco  #427 (line in Coconut source)
def renderRasterific(path: str, size: SizeSpec, d: QDiagram) -> IO[Unit]:  #427 (line in Coconut source)
    """
    renderRasterific :: TypeableFloat n => FilePath -> SizeSpec V2 n -> QDiagram Rasterific V2 n Any -> IO ()
    -- as a PNG, a TIFF, a BMP, or a JPEG, by what the file's name ends in, or
    --  a PNG otherwise. (There are no PDFs.)
    """  #432 (line in Coconut source)
    if takeExtension(path).lower() == ".pdf":  #433 (line in Coconut source)
        return _coconut_tail_call_of(ioError)(userError("renderRasterific: PDFs aren't supported"))  #434 (line in Coconut source)
    img = renderDia(Rasterific(), RasterificOptions(size), d)  #435 (line in Coconut source)
    _coconut_case_match_to_2 = takeExtension(path).lower()  #436 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #437 (line in Coconut source)
    if TYPE_CHECKING:  #437 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #437 (line in Coconut source)
    _coconut_case_match_check_2 = True  #437 (line in Coconut source)
    if _coconut_case_match_check_2:  #437 (line in Coconut source)
        _coconut_case_match_check_2 = False  #437 (line in Coconut source)
        if not _coconut_case_match_check_2:  #437 (line in Coconut source)
            if _coconut_case_match_to_2 == ".tif":  #437 (line in Coconut source)
                _coconut_case_match_check_2 = True  #437 (line in Coconut source)

        if not _coconut_case_match_check_2:  #437 (line in Coconut source)
            if _coconut_case_match_to_2 == ".tiff":  #437 (line in Coconut source)
                _coconut_case_match_check_2 = True  #437 (line in Coconut source)

    if _coconut_case_match_check_2 is True:  #437 (line in Coconut source)
        return _coconut_tail_call_of(writeTiff)(path, img)  #438 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #439 (line in Coconut source)
        if TYPE_CHECKING:  #439 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #439 (line in Coconut source)
        if _coconut_case_match_to_2 == ".bmp":  #439 (line in Coconut source)
            _coconut_case_match_check_2 = True  #439 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #439 (line in Coconut source)
            return _coconut_tail_call_of(writeBitmap)(path, img)  #440 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #441 (line in Coconut source)
        if TYPE_CHECKING:  #441 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #441 (line in Coconut source)
        _coconut_case_match_check_2 = True  #441 (line in Coconut source)
        if _coconut_case_match_check_2:  #441 (line in Coconut source)
            _coconut_case_match_check_2 = False  #441 (line in Coconut source)
            if not _coconut_case_match_check_2:  #441 (line in Coconut source)
                if _coconut_case_match_to_2 == ".jpg":  #441 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #441 (line in Coconut source)

            if not _coconut_case_match_check_2:  #441 (line in Coconut source)
                if _coconut_case_match_to_2 == ".jpeg":  #441 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #441 (line in Coconut source)

        if _coconut_case_match_check_2 is True:  #441 (line in Coconut source)
            return _coconut_tail_call_of(writeJpeg)(80, path, img)  #442 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #443 (line in Coconut source)
        return _coconut_tail_call_of(writePng)(path, img)  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderRasterific)  #427 (line in Coconut source)


@_coconut_tco  #447 (line in Coconut source)
def writeJpeg(quality: int, path: str, img: Image[PixelRGBA8]) -> IO[Unit]:  #447 (line in Coconut source)
    """
    writeJpeg :: Word8 -> FilePath -> Result Rasterific V2 n -> IO ()
    -- with a quality from 0 to 100. What's transparent is white, since JPEGs
    --  can't be. (In Haskell, it's black.)
    """  #452 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(  #453 (line in Coconut source)
        path, encodeJpegAtQuality(quality, convertImage(PixelYCbCr8, _opaque(img))))  #454 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeJpeg)  #447 (line in Coconut source)


@_coconut_tco  #458 (line in Coconut source)
def _opaque(img: Image[PixelRGBA8]) -> Image[PixelRGB8]:  #458 (line in Coconut source)
    """An image on something white."""  #459 (line in Coconut source)
    width, height = img.imageWidth, img.imageHeight  #460 (line in Coconut source)
    white = PixelRGB8(255, 255, 255)  #461 (line in Coconut source)
    return _coconut_tail_call_of(renderDrawingAtDpi)(width, height, _DPI, white, drawImage(img, 0, V2(0, 0)))  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_opaque)  #458 (line in Coconut source)


@_coconut_tco  #465 (line in Coconut source)
def rasterRgb8(size: SizeSpec, d: QDiagram) -> Image[PixelRGB8]:  #465 (line in Coconut source)
    """
    rasterRgb8 :: TypeableFloat n => SizeSpec V2 n -> QDiagram Rasterific V2 n Any -> Image PixelRGB8
    -- on something white, if it isn't on anything else
    """  #469 (line in Coconut source)
    return _coconut_tail_call_of(_opaque)(renderDia(Rasterific(), RasterificOptions(size), d))  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rasterRgb8)  #465 (line in Coconut source)


@_coconut_tco  #473 (line in Coconut source)
def rasterGif(  #473 (line in Coconut source)
    size: SizeSpec,  #474 (line in Coconut source)
    looping: GifLooping,  #475 (line in Coconut source)
    options: PaletteOptions,  #476 (line in Coconut source)
    frames: _coconut.typing.Iterable[(_coconut.typing.Tuple[QDiagram, GifDelay])]  #477 (line in Coconut source)
    ) -> Either[str, bytes]:  #478 (line in Coconut source)
    """
    rasterGif
        :: TypeableFloat n
        => SizeSpec V2 n -> GifLooping -> PaletteOptions -> [(QDiagram Rasterific V2 n Any, Int)]
        -> Either String ByteString
    -- an animation, from diagrams and how long each is shown
    """  #485 (line in Coconut source)

    def frame(d: QDiagram, delay: GifDelay) -> (_coconut.typing.Tuple[Image[T.Any], GifDelay, Image[T.Any]]):  #487 (line in Coconut source)
        img, palette = palettize(options, rasterRgb8(size, d))  #488 (line in Coconut source)
        return (palette, delay, img)  #489 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(frame, None, lambda: {"QDiagram": lambda: QDiagram, "GifDelay": lambda: GifDelay, "_coconut": lambda: _coconut, "Image": lambda: Image, "T": lambda: T})  #487 (line in Coconut source)


    return _coconut_tail_call_of(encodeGifImages)(looping, list(starmap(frame, frames)))  #491 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rasterGif)  #473 (line in Coconut source)


@_coconut_tco  #494 (line in Coconut source)
def animatedGif(  #494 (line in Coconut source)
    path: str,  #495 (line in Coconut source)
    size: SizeSpec,  #496 (line in Coconut source)
    looping: GifLooping,  #497 (line in Coconut source)
    delay: GifDelay,  #498 (line in Coconut source)
    ds: _coconut.typing.Iterable[QDiagram]  #499 (line in Coconut source)
    ) -> IO[Unit]:  #500 (line in Coconut source)
    """
    animatedGif
        :: TypeableFloat n
        => FilePath -> SizeSpec V2 n -> GifLooping -> GifDelay -> [QDiagram Rasterific V2 n Any] -> IO ()
    -- the frames of an animation come from Data.Active's simulate:
    --
    --     animatedGif("spin.gif", mkWidth(200), LoopingForever(), 4, simulate(25, spinning))
    """  #508 (line in Coconut source)
    _coconut_case_match_to_3 = rasterGif(size, looping, defaultPaletteOptions, ((d, delay) for d in ds))  #509 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #510 (line in Coconut source)
    if TYPE_CHECKING:  #510 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #510 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut_sentinel  #510 (line in Coconut source)
        contents = _coconut_sentinel  #510 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Right):  #510 (line in Coconut source)
        _coconut_match_temp_79 = _coconut_match_fields(_coconut_case_match_to_3, Right, 'Right', 1)  # type: _coconut_matched_fields  #510 (line in Coconut source)
        if _coconut_match_temp_79 is not None:  #510 (line in Coconut source)
            _coconut_match_set_name_contents = _coconut_match_temp_79[0]  #510 (line in Coconut source)
            _coconut_case_match_check_3 = True  #510 (line in Coconut source)
    if _coconut_case_match_check_3:  #510 (line in Coconut source)
        contents = _coconut_match_set_name_contents  #510 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #510 (line in Coconut source)
        return _coconut_tail_call_of(writeFile)(path, contents)  #511 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #512 (line in Coconut source)
        if TYPE_CHECKING:  #512 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #512 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_sentinel  #512 (line in Coconut source)
            e = _coconut_sentinel  #512 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Left):  #512 (line in Coconut source)
            _coconut_match_temp_80 = _coconut_match_fields(_coconut_case_match_to_3, Left, 'Left', 1)  # type: _coconut_matched_fields  #512 (line in Coconut source)
            if _coconut_match_temp_80 is not None:  #512 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_80[0]  #512 (line in Coconut source)
                _coconut_case_match_check_3 = True  #512 (line in Coconut source)
        if _coconut_case_match_check_3:  #512 (line in Coconut source)
            e = _coconut_match_set_name_e  #512 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #512 (line in Coconut source)
            return _coconut_tail_call_of(putStrLn)(e)  #513 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #509 (line in Coconut source)
        if TYPE_CHECKING:  #509 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #509 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #509 (line in Coconut source)
                _coconut.match_already_handled()  #509 (line in Coconut source)
            else:  #509 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #509 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #509 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(animatedGif)  #494 (line in Coconut source)


__all__ = [  #516 (line in Coconut source)
    "Rasterific",  #517 (line in Coconut source)
    "B",  #518 (line in Coconut source)
    "RasterificOptions",  #519 (line in Coconut source)
    "sizeSpec",  #520 (line in Coconut source)
    "renderRasterific",  #521 (line in Coconut source)
    "writeJpeg",  #522 (line in Coconut source)
    "GifDelay",  #523 (line in Coconut source)
    "GifLooping",  #524 (line in Coconut source)
    "LoopingNever",  #525 (line in Coconut source)
    "LoopingForever",  #526 (line in Coconut source)
    "LoopingRepeat",  #527 (line in Coconut source)
    "animatedGif",  #528 (line in Coconut source)
    "texterific",  #529 (line in Coconut source)
    "texterific_",  #530 (line in Coconut source)
    "PaletteOptions",  #531 (line in Coconut source)
    "defaultPaletteOptions",  #532 (line in Coconut source)
    "rasterGif",  #533 (line in Coconut source)
    "rasterRgb8"]  #534 (line in Coconut source)
