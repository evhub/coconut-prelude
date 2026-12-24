#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x961cd926

# Compiled with Coconut version 3.4.0-post_dev37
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #12 (line in Coconut source)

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
from prelude.Codec.Picture.Gif import GifLooping  #21 (line in Coconut source)
from prelude.Codec.Picture.Gif import LoopingForever  #21 (line in Coconut source)
from prelude.Codec.Picture.Gif import LoopingNever  #21 (line in Coconut source)
from prelude.Codec.Picture.Gif import LoopingRepeat  #21 (line in Coconut source)
from prelude.Codec.Picture.Gif import encodeGifImages  #21 (line in Coconut source)
from prelude.Codec.Picture.Jpg import encodeJpegAtQuality  #22 (line in Coconut source)
from prelude.Codec.Picture.Tiff import writeTiff  #23 (line in Coconut source)
from prelude.Codec.Picture.Types import Image  #24 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGB8  #24 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGBA8  #24 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelYCbCr8  #24 (line in Coconut source)
from prelude.Codec.Picture.Types import convertImage  #24 (line in Coconut source)
from prelude.Codec.Picture.Types import convertRGBA8  #24 (line in Coconut source)
from prelude.Control.Lens.Getter import view  #25 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #26 (line in Coconut source)
from prelude.Data.ByteString import readFile  #27 (line in Coconut source)
from prelude.Data.ByteString import writeFile  #27 (line in Coconut source)
from prelude.Diagrams.Attributes import Dashing  #28 (line in Coconut source)
from prelude.Diagrams.Attributes import FillOpacity  #28 (line in Coconut source)
from prelude.Diagrams.Attributes import LineCap  #28 (line in Coconut source)
from prelude.Diagrams.Attributes import LineCapButt  #28 (line in Coconut source)
from prelude.Diagrams.Attributes import LineCapRound  #28 (line in Coconut source)
from prelude.Diagrams.Attributes import LineCapSquare  #28 (line in Coconut source)
from prelude.Diagrams.Attributes import LineJoin  #28 (line in Coconut source)
from prelude.Diagrams.Attributes import LineJoinBevel  #28 (line in Coconut source)
from prelude.Diagrams.Attributes import LineJoinMiter  #28 (line in Coconut source)
from prelude.Diagrams.Attributes import LineJoinRound  #28 (line in Coconut source)
from prelude.Diagrams.Attributes import LineMiterLimit  #28 (line in Coconut source)
from prelude.Diagrams.Attributes import LineWidth  #28 (line in Coconut source)
from prelude.Diagrams.Attributes import Opacity  #28 (line in Coconut source)
from prelude.Diagrams.Attributes import StrokeOpacity  #28 (line in Coconut source)
from prelude.Diagrams.Attributes import _lineCap  #28 (line in Coconut source)
from prelude.Diagrams.Attributes import _lineJoin  #28 (line in Coconut source)
from prelude.Diagrams.Attributes import colorToSRGBA  #28 (line in Coconut source)
from prelude.Diagrams.Backend.Rasterific.Text import fontNamed  #47 (line in Coconut source)
from prelude.Diagrams.Backend.Rasterific.Text import texterific  #47 (line in Coconut source)
from prelude.Diagrams.Backend.Rasterific.Text import texterific_  #47 (line in Coconut source)
from prelude.Diagrams.Backend.Rasterific.Text import textWidth  #47 (line in Coconut source)
from prelude.Diagrams.Core.Compile import renderDia  #48 (line in Coconut source)
from prelude.Diagrams.Core.Style import Style  #49 (line in Coconut source)
from prelude.Diagrams.Core.Style import getAttr  #49 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Transformation  #50 (line in Coconut source)
from prelude.Diagrams.Core.Transform import inv  #50 (line in Coconut source)
from prelude.Diagrams.Core.Types import Backend  #51 (line in Coconut source)
from prelude.Diagrams.Core.Types import OpacityGroup  #51 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #51 (line in Coconut source)
from prelude.Diagrams.Core.Types import RAnnot  #51 (line in Coconut source)
from prelude.Diagrams.Core.Types import RPrim  #51 (line in Coconut source)
from prelude.Diagrams.Core.Types import RStyle  #51 (line in Coconut source)
from prelude.Diagrams.Core.Types import RTree  #51 (line in Coconut source)
from prelude.Diagrams.Located import Located  #52 (line in Coconut source)
from prelude.Diagrams.Path import Path  #53 (line in Coconut source)
from prelude.Diagrams.Path import pathLocSegments  #53 (line in Coconut source)
from prelude.Diagrams.Segment import Cubic  #54 (line in Coconut source)
from prelude.Diagrams.Segment import Linear  #54 (line in Coconut source)
from prelude.Diagrams.Segment import Segment  #54 (line in Coconut source)
from prelude.Diagrams.Size import SizeSpec  #55 (line in Coconut source)
from prelude.Diagrams.Size import absolute  #55 (line in Coconut source)
from prelude.Diagrams.Size import specToSize  #55 (line in Coconut source)
from prelude.Diagrams.Trail import isLoop  #56 (line in Coconut source)
from prelude.Diagrams.TwoD.Adjust import adjustDia2D  #57 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import LG  #58 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import RG  #58 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import SC  #58 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import AnyColour  #58 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import FillTexture  #58 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import GradPad  #58 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import GradReflect  #58 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import GradRepeat  #58 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import GradientStop  #58 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import LGradient  #58 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import LineTexture  #58 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import RGradient  #58 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import SpreadMethod  #58 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import Texture  #58 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import getFillTexture  #58 (line in Coconut source)
from prelude.Diagrams.TwoD.Image import DImage  #75 (line in Coconut source)
from prelude.Diagrams.TwoD.Image import ImageData  #75 (line in Coconut source)
from prelude.Diagrams.TwoD.Image import ImageNative  #75 (line in Coconut source)
from prelude.Diagrams.TwoD.Image import ImageRaster  #75 (line in Coconut source)
from prelude.Diagrams.TwoD.Image import ImageRef  #75 (line in Coconut source)
from prelude.Diagrams.TwoD.Path import Clip  #76 (line in Coconut source)
from prelude.Diagrams.TwoD.Path import EvenOdd  #76 (line in Coconut source)
from prelude.Diagrams.TwoD.Path import _fillRule  #76 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import BaselineText  #77 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import BoxAlignedText  #77 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import Font  #77 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import FontSize  #77 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import Text  #77 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import TextAlignment  #77 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import _fontSlant  #77 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import _fontWeight  #77 (line in Coconut source)
from prelude.Diagrams.TwoD.Text import getFontSize  #77 (line in Coconut source)
from prelude.Diagrams.TwoD.Transform import reflectionY  #88 (line in Coconut source)
from prelude.Graphics.Rasterific import Cap  #89 (line in Coconut source)
from prelude.Graphics.Rasterific import CapRound  #89 (line in Coconut source)
from prelude.Graphics.Rasterific import CapStraight  #89 (line in Coconut source)
from prelude.Graphics.Rasterific import CubicBezier  #89 (line in Coconut source)
from prelude.Graphics.Rasterific import Drawing  #89 (line in Coconut source)
from prelude.Graphics.Rasterific import FillEvenOdd  #89 (line in Coconut source)
from prelude.Graphics.Rasterific import FillWinding  #89 (line in Coconut source)
from prelude.Graphics.Rasterific import Join  #89 (line in Coconut source)
from prelude.Graphics.Rasterific import JoinMiter  #89 (line in Coconut source)
from prelude.Graphics.Rasterific import JoinRound  #89 (line in Coconut source)
from prelude.Graphics.Rasterific import Line  #89 (line in Coconut source)
from prelude.Graphics.Rasterific import Primitive  #89 (line in Coconut source)
from prelude.Graphics.Rasterific import Sampler  #89 (line in Coconut source)
from prelude.Graphics.Rasterific import SamplerPad  #89 (line in Coconut source)
from prelude.Graphics.Rasterific import SamplerReflect  #89 (line in Coconut source)
from prelude.Graphics.Rasterific import SamplerRepeat  #89 (line in Coconut source)
from prelude.Graphics.Rasterific import dashedStrokeWithOffset  #89 (line in Coconut source)
from prelude.Graphics.Rasterific import drawImage  #89 (line in Coconut source)
from prelude.Graphics.Rasterific import fill  #89 (line in Coconut source)
from prelude.Graphics.Rasterific import fillWithMethod  #89 (line in Coconut source)
from prelude.Graphics.Rasterific import printTextAt  #89 (line in Coconut source)
from prelude.Graphics.Rasterific import renderDrawingAtDpi  #89 (line in Coconut source)
from prelude.Graphics.Rasterific import withClipping  #89 (line in Coconut source)
from prelude.Graphics.Rasterific import withGroupOpacity  #89 (line in Coconut source)
from prelude.Graphics.Rasterific import withTexture  #89 (line in Coconut source)
from prelude.Graphics.Rasterific import withTransformation  #89 (line in Coconut source)
from prelude.Graphics.Rasterific.Texture import linearGradientTexture  #117 (line in Coconut source)
from prelude.Graphics.Rasterific.Texture import radialGradientWithFocusTexture  #117 (line in Coconut source)
from prelude.Graphics.Rasterific.Texture import transformTexture  #117 (line in Coconut source)
from prelude.Graphics.Rasterific.Texture import uniformTexture  #117 (line in Coconut source)
from prelude.Graphics.Rasterific.Texture import withSampler  #117 (line in Coconut source)
from prelude.Graphics.Rasterific.Transformations import Transformation as RTransformation  #124 (line in Coconut source)
from prelude.Graphics.Text.TrueType import PointSize  #125 (line in Coconut source)
from prelude.Graphics.Text.TrueType import fontHeightAtDpi  #125 (line in Coconut source)
from prelude.Linear.Affine import P  #126 (line in Coconut source)
from prelude.Linear.V2 import V2  #127 (line in Coconut source)
from prelude.System.FilePath import takeExtension  #128 (line in Coconut source)


class RasterificOptions(_coconut.typing.NamedTuple("RasterificOptions", [("size", 'SizeSpec')])):  #131 (line in Coconut source)
    """
    data Options Rasterific V2 n = RasterificOptions { _sizeSpec :: SizeSpec V2 n }
    -- how large the image is, in pixels
    """  #135 (line in Coconut source)


#: sizeSpec :: Lens' (Options Rasterific V2 n) (SizeSpec V2 n)
    __slots__ = ()  #131 (line in Coconut source)
    _coconut_is_data = True  #131 (line in Coconut source)
    __match_args__ = ('size',)  #131 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #131 (line in Coconut source)
    def __eq__(self, other):  #131 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #131 (line in Coconut source)
    def __hash__(self):  #131 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #131 (line in Coconut source)
    if not TYPE_CHECKING:  #131 (line in Coconut source)
        size: SizeSpec  #131 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #131 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #131 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #131 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #131 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #131 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #131 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #131 (line in Coconut source)
    def __new__(cls, size: SizeSpec=absolute):  #131 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (size,))  #131 (line in Coconut source)
    if not TYPE_CHECKING:  #131 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #131 (line in Coconut source)
        _field_defaults = {"size": __new__.__defaults__[0]}  #131 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #131 (line in Coconut source)

sizeSpec = lens(((lambda _coconut_obj: _coconut_obj.size) if TYPE_CHECKING else _coconut.operator.attrgetter("size")), lambda opts, x: opts._replace(size=x))  #139 (line in Coconut source)

#: how much later a frame of a GIF is shown, in hundredths of a second
if TYPE_CHECKING:  #142 (line in Coconut source)
    GifDelay = _coconut.TypeAliasType("GifDelay", 'int')  # type: _coconut.typing.TypeAlias  #142 (line in Coconut source)
else:  #142 (line in Coconut source)
    GifDelay = _coconut_type_alias('GifDelay', 'int', _coconut.globals())  #142 (line in Coconut source)


# (with this, fonts' sizes are in pixels)
_DPI = 72  #145 (line in Coconut source)


# Styles:


@_coconut_tco  #151 (line in Coconut source)
def _matrix(t: Transformation) -> RTransformation:  #151 (line in Coconut source)
    return _coconut_tail_call_of(RTransformation)(t.xx, t.xy, t.dx, t.yx, t.yy, t.dy)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matrix)  #151 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def _color(opacity: float, c: AnyColour) -> PixelRGBA8:  #154 (line in Coconut source)
    red, green, blue, alpha = colorToSRGBA(c)  #155 (line in Coconut source)
    return _coconut_tail_call_of(PixelRGBA8)(*(min(255, max(0, round(255 * x))) for x in (red, green, blue, alpha * opacity)))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_color)  #154 (line in Coconut source)


if TYPE_CHECKING:  #159 (line in Coconut source)
    @_coconut_tco  #159 (line in Coconut source)
    def _sampler(spread: SpreadMethod) -> Sampler:  #159 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #159 (line in Coconut source)
            if _coconut.isinstance(spread, _coconut.unhandled_data_type(GradPad, 0)[0] or GradPad) or _coconut.isinstance(spread, _coconut.unhandled_data_type(GradReflect, 0)[0] or GradReflect) or _coconut.isinstance(spread, _coconut.unhandled_data_type(GradRepeat, 0)[0] or GradRepeat):  #159 (line in Coconut source)
                pass  #159 (line in Coconut source)
            else:  #159 (line in Coconut source)
                _coconut.match_must_be_total(spread)  #159 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, GradPad, 'GradPad', 0)  # type: _coconut_matched_fields  #161 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, GradReflect, 'GradReflect', 0)  # type: _coconut_matched_fields  #162 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, GradRepeat, 'GradRepeat', 0)  # type: _coconut_matched_fields  #163 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(GradPad, _coconut.typing.cast(GradPad, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #161 (line in Coconut source)
        if _coconut.is_instance(spread, _coconut_case_instance_0):  #161 (line in Coconut source)
            return SamplerPad()  #161 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(GradReflect, _coconut.typing.cast(GradReflect, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #162 (line in Coconut source)
        if _coconut.is_instance(spread, _coconut_case_instance_1):  #162 (line in Coconut source)
            return SamplerReflect()  #162 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(GradRepeat, _coconut.typing.cast(GradRepeat, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #163 (line in Coconut source)
        if _coconut.is_instance(spread, _coconut_case_instance_2):  #163 (line in Coconut source)
            return SamplerRepeat()  #163 (line in Coconut source)


        raise _coconut.NotImplementedError  #159 (line in Coconut source)
else:  #159 (line in Coconut source)
    @_coconut_tco  #159 (line in Coconut source)
    @_coconut_match_params('1 spread', {"spread": 'SpreadMethod', "return": 'Sampler'})  #160 (line in Coconut source)
    def _sampler(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #159 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #159 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #159 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #159 (line in Coconut source)
        if not _coconut_match_check_0:  #161 (line in Coconut source)
            if _coconut_match_args_len == 1:  #161 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #161 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, GradPad):  #161 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, GradPad, 'GradPad', 0)  # type: _coconut_matched_fields  #161 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #161 (line in Coconut source)
                        if not _coconut_match_kwargs:  #161 (line in Coconut source)
                            _coconut_match_check_0 = True  #161 (line in Coconut source)
            if _coconut_match_check_0:  #161 (line in Coconut source)

                return _coconut_tail_call_of(SamplerPad)()  #161 (line in Coconut source)

        if not _coconut_match_check_0:  #162 (line in Coconut source)
            if _coconut_match_args_len == 1:  #162 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #162 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, GradReflect):  #162 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, GradReflect, 'GradReflect', 0)  # type: _coconut_matched_fields  #162 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #162 (line in Coconut source)
                        if not _coconut_match_kwargs:  #162 (line in Coconut source)
                            _coconut_match_check_0 = True  #162 (line in Coconut source)
            if _coconut_match_check_0:  #162 (line in Coconut source)

                return _coconut_tail_call_of(SamplerReflect)()  #162 (line in Coconut source)

        if not _coconut_match_check_0:  #163 (line in Coconut source)
            if _coconut_match_args_len == 1:  #163 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #163 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, GradRepeat):  #163 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, GradRepeat, 'GradRepeat', 0)  # type: _coconut_matched_fields  #163 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #163 (line in Coconut source)
                        if not _coconut_match_kwargs:  #163 (line in Coconut source)
                            _coconut_match_check_0 = True  #163 (line in Coconut source)
            if _coconut_match_check_0:  #163 (line in Coconut source)

                return _coconut_tail_call_of(SamplerRepeat)()  #163 (line in Coconut source)



        if _coconut_match_check_0 is False:  #159 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _sampler:', _coconut_match_args, _coconut_match_kwargs)  #159 (line in Coconut source)




if TYPE_CHECKING:  #166 (line in Coconut source)
    @_coconut_tco  #166 (line in Coconut source)
    def _texture(opacity: float, texture: Texture) -> T.Any:  #166 (line in Coconut source)
        """A color or a gradient, that can be seen through as much as the opacity says."""  #166 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #166 (line in Coconut source)
            if _coconut.isinstance(texture, _coconut.unhandled_data_type(SC, 1)[0] or SC) or _coconut.isinstance(texture, _coconut.unhandled_data_type(LG, 1)[0] or LG) and _coconut.isinstance(texture, _coconut.unhandled_data_type(RG, 1)[0] or RG):  #166 (line in Coconut source)
                pass  #166 (line in Coconut source)
            elif _coconut.isinstance(texture, _coconut.unhandled_data_type(LG, 1)[0] or LG):  #166 (line in Coconut source)
                _coconut.match_unhandled(texture)  #166 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(LG)(texture)[0]  #166 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(LGradient, 5)[0] or LGradient):  #166 (line in Coconut source)
                    _coconut_exhaustiveness_field_1 = _coconut.fields_of(LGradient)(_coconut_exhaustiveness_field_0)[1]  #166 (line in Coconut source)
                    _coconut_exhaustiveness_field_2 = _coconut.fields_of(LGradient)(_coconut_exhaustiveness_field_0)[2]  #166 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(P, 1)[0] or P):  #166 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.unhandled_data_type(P, 1)[0] or P):  #166 (line in Coconut source)
                            pass  #166 (line in Coconut source)
                        else:  #166 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_exhaustiveness_field_2)  #166 (line in Coconut source)
                    else:  #166 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #166 (line in Coconut source)
                else:  #166 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #166 (line in Coconut source)
            elif _coconut.isinstance(texture, _coconut.unhandled_data_type(RG, 1)[0] or RG):  #166 (line in Coconut source)
                _coconut.match_unhandled(texture)  #166 (line in Coconut source)
                _coconut_exhaustiveness_field_3 = _coconut.fields_of(RG)(texture)[0]  #166 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(RGradient, 7)[0] or RGradient):  #166 (line in Coconut source)
                    _coconut_exhaustiveness_field_4 = _coconut.fields_of(RGradient)(_coconut_exhaustiveness_field_3)[1]  #166 (line in Coconut source)
                    _coconut_exhaustiveness_field_5 = _coconut.fields_of(RGradient)(_coconut_exhaustiveness_field_3)[3]  #166 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_4, _coconut.unhandled_data_type(P, 1)[0] or P):  #166 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_5, _coconut.unhandled_data_type(P, 1)[0] or P):  #166 (line in Coconut source)
                            pass  #166 (line in Coconut source)
                        else:  #166 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_exhaustiveness_field_5)  #166 (line in Coconut source)
                    else:  #166 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_4)  #166 (line in Coconut source)
                else:  #166 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_3)  #166 (line in Coconut source)
            else:  #166 (line in Coconut source)
                _coconut.match_must_be_total(texture)  #166 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, SC, 'SC', 1)  # type: _coconut_matched_fields  #169 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, LG, 'LG', 1)  # type: _coconut_matched_fields  #170 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, LGradient, 'LGradient', 5)  # type: _coconut_matched_fields  #170 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, P, 'P', 1)  # type: _coconut_matched_fields  #170 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, RG, 'RG', 1)  # type: _coconut_matched_fields  #172 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, RGradient, 'RGradient', 7)  # type: _coconut_matched_fields  #172 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, P, 'P', 1)  # type: _coconut_matched_fields  #172 (line in Coconut source)
        if _coconut.isinstance(texture, SC):  #169 (line in Coconut source)
            c = _coconut.fields_of(SC)(texture)[0]  #169 (line in Coconut source)
            return uniformTexture(_color(opacity, c))  #169 (line in Coconut source)
        if _coconut.isinstance(texture, LG) and _coconut.bool():  #170 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(LG)(texture)[0]  #170 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, LGradient)  #170 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(LGradient)(_coconut_case_item_0)[1]  #170 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, P)  #170 (line in Coconut source)
            _coconut_case_item_2 = _coconut.fields_of(LGradient)(_coconut_case_item_0)[2]  #170 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, P)  #170 (line in Coconut source)
            _coconut_case_stops_0 = _coconut.fields_of(LGradient)(_coconut_case_item_0)[0]  #170 (line in Coconut source)
            start = _coconut.fields_of(P)(_coconut_case_item_1)[0]  #170 (line in Coconut source)
            end = _coconut.fields_of(P)(_coconut_case_item_2)[0]  #170 (line in Coconut source)
            _coconut_case_t_0 = _coconut.fields_of(LGradient)(_coconut_case_item_0)[3]  #170 (line in Coconut source)
            _coconut_case_spread_0 = _coconut.fields_of(LGradient)(_coconut_case_item_0)[4]  #170 (line in Coconut source)
            return _placed(_coconut_case_t_0, _coconut_case_spread_0, linearGradientTexture(_stops(opacity, _coconut_case_stops_0), start, end))  #171 (line in Coconut source)
        if _coconut.isinstance(texture, RG) and _coconut.bool():  #172 (line in Coconut source)
            r0 = _coconut_sentinel  #172 (line in Coconut source)
            _coconut_case_item_3 = _coconut.fields_of(RG)(texture)[0]  #172 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, RGradient)  #172 (line in Coconut source)
            _coconut_case_item_4 = _coconut.fields_of(RGradient)(_coconut_case_item_3)[1]  #172 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, P)  #172 (line in Coconut source)
            _coconut_case_item_5 = _coconut.fields_of(RGradient)(_coconut_case_item_3)[3]  #172 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, P)  #172 (line in Coconut source)
            _coconut_case_stops_1 = _coconut.fields_of(RGradient)(_coconut_case_item_3)[0]  #172 (line in Coconut source)
            c0 = _coconut.fields_of(P)(_coconut_case_item_4)[0]  #172 (line in Coconut source)
            c1 = _coconut.fields_of(P)(_coconut_case_item_5)[0]  #172 (line in Coconut source)
            r1 = _coconut.fields_of(RGradient)(_coconut_case_item_3)[4]  #172 (line in Coconut source)
            _coconut_case_t_1 = _coconut.fields_of(RGradient)(_coconut_case_item_3)[5]  #172 (line in Coconut source)
            _coconut_case_spread_1 = _coconut.fields_of(RGradient)(_coconut_case_item_3)[6]  #172 (line in Coconut source)
            circles = [  #174 (line in Coconut source)
                *(stop._replace(fraction=0.0) for stop in _coconut_case_stops_1[:1]),  #175 (line in Coconut source)
                *(stop._replace(fraction=(r0 + stop.fraction * (r1 - r0)) / r1) for stop in _coconut_case_stops_1)]  #176 (line in Coconut source)
            return _placed(_coconut_case_t_1, _coconut_case_spread_1, radialGradientWithFocusTexture(_stops(opacity, circles), c1, r1, c0))  #178 (line in Coconut source)


        raise _coconut.NotImplementedError  #166 (line in Coconut source)
else:  #166 (line in Coconut source)
    @_coconut_tco  #166 (line in Coconut source)
    @_coconut_match_params('2 opacity, texture', {"opacity": 'float', "texture": 'Texture', "return": 'T.Any'})  #167 (line in Coconut source)
    def _texture(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #166 (line in Coconut source)
        """A color or a gradient, that can be seen through as much as the opacity says."""  #166 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #166 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #166 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #166 (line in Coconut source)
        if not _coconut_match_check_1:  #169 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("opacity" not in _coconut_match_kwargs):  #169 (line in Coconut source)
                _coconut_match_set_name_opacity = _coconut_match_args[0]  #169 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #169 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, SC):  #169 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, SC, 'SC', 1)  # type: _coconut_matched_fields  #169 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #169 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_7[0]  #169 (line in Coconut source)
                        if not _coconut_match_kwargs:  #169 (line in Coconut source)
                            _coconut_match_check_1 = True  #169 (line in Coconut source)
            if _coconut_match_check_1:  #169 (line in Coconut source)
                opacity = _coconut_match_set_name_opacity  #169 (line in Coconut source)
                c = _coconut_match_set_name_c  #169 (line in Coconut source)

                return _coconut_tail_call_of(uniformTexture)(_color(opacity, c))  #169 (line in Coconut source)

        if not _coconut_match_check_1:  #170 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("opacity" not in _coconut_match_kwargs):  #170 (line in Coconut source)
                _coconut_match_set_name_opacity = _coconut_match_args[0]  #170 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #170 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, LG):  #170 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, LG, 'LG', 1)  # type: _coconut_matched_fields  #170 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #170 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[0]  #170 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_10, LGradient):  #170 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, LGradient, 'LGradient', 5)  # type: _coconut_matched_fields  #170 (line in Coconut source)
                            if _coconut_match_temp_11 is not None:  #170 (line in Coconut source)
                                _coconut_match_set_name_stops = _coconut_match_temp_11[0]  #170 (line in Coconut source)
                                _coconut_match_temp_12 = _coconut_match_temp_11[1]  #170 (line in Coconut source)
                                _coconut_match_temp_13 = _coconut_match_temp_11[2]  #170 (line in Coconut source)
                                _coconut_match_set_name_t = _coconut_match_temp_11[3]  #170 (line in Coconut source)
                                _coconut_match_set_name_spread = _coconut_match_temp_11[4]  #170 (line in Coconut source)
                                if (_coconut.isinstance(_coconut_match_temp_12, P)) and (_coconut.isinstance(_coconut_match_temp_13, P)):  #170 (line in Coconut source)
                                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, P, 'P', 1)  # type: _coconut_matched_fields  #170 (line in Coconut source)
                                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_13, P, 'P', 1)  # type: _coconut_matched_fields  #170 (line in Coconut source)
                                    if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_15 is not None):  #170 (line in Coconut source)
                                        _coconut_match_set_name_start = _coconut_match_temp_14[0]  #170 (line in Coconut source)
                                        _coconut_match_set_name_end = _coconut_match_temp_15[0]  #170 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #170 (line in Coconut source)
                                            _coconut_match_check_1 = True  #170 (line in Coconut source)
            if _coconut_match_check_1:  #170 (line in Coconut source)
                opacity = _coconut_match_set_name_opacity  #170 (line in Coconut source)
                stops = _coconut_match_set_name_stops  #170 (line in Coconut source)
                start = _coconut_match_set_name_start  #170 (line in Coconut source)
                end = _coconut_match_set_name_end  #170 (line in Coconut source)
                t = _coconut_match_set_name_t  #170 (line in Coconut source)
                spread = _coconut_match_set_name_spread  #170 (line in Coconut source)

                return _coconut_tail_call_of(_placed)(t, spread, linearGradientTexture(_stops(opacity, stops), start, end))  #171 (line in Coconut source)

        if not _coconut_match_check_1:  #172 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("opacity" not in _coconut_match_kwargs):  #172 (line in Coconut source)
                _coconut_match_set_name_opacity = _coconut_match_args[0]  #172 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #172 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, RG):  #172 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, RG, 'RG', 1)  # type: _coconut_matched_fields  #172 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #172 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17[0]  #172 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_18, RGradient):  #172 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, RGradient, 'RGradient', 7)  # type: _coconut_matched_fields  #172 (line in Coconut source)
                            if _coconut_match_temp_19 is not None:  #172 (line in Coconut source)
                                _coconut_match_set_name_stops = _coconut_match_temp_19[0]  #172 (line in Coconut source)
                                _coconut_match_temp_20 = _coconut_match_temp_19[1]  #172 (line in Coconut source)
                                _coconut_match_set_name_r0 = _coconut_match_temp_19[2]  #172 (line in Coconut source)
                                _coconut_match_temp_21 = _coconut_match_temp_19[3]  #172 (line in Coconut source)
                                _coconut_match_set_name_r1 = _coconut_match_temp_19[4]  #172 (line in Coconut source)
                                _coconut_match_set_name_t = _coconut_match_temp_19[5]  #172 (line in Coconut source)
                                _coconut_match_set_name_spread = _coconut_match_temp_19[6]  #172 (line in Coconut source)
                                if (_coconut.isinstance(_coconut_match_temp_20, P)) and (_coconut.isinstance(_coconut_match_temp_21, P)):  #172 (line in Coconut source)
                                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_20, P, 'P', 1)  # type: _coconut_matched_fields  #172 (line in Coconut source)
                                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, P, 'P', 1)  # type: _coconut_matched_fields  #172 (line in Coconut source)
                                    if (_coconut_match_temp_22 is not None) and (_coconut_match_temp_23 is not None):  #172 (line in Coconut source)
                                        _coconut_match_set_name_c0 = _coconut_match_temp_22[0]  #172 (line in Coconut source)
                                        _coconut_match_set_name_c1 = _coconut_match_temp_23[0]  #172 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #172 (line in Coconut source)
                                            _coconut_match_check_1 = True  #172 (line in Coconut source)
            if _coconut_match_check_1:  #172 (line in Coconut source)
                opacity = _coconut_match_set_name_opacity  #172 (line in Coconut source)
                stops = _coconut_match_set_name_stops  #172 (line in Coconut source)
                c0 = _coconut_match_set_name_c0  #172 (line in Coconut source)
                r0 = _coconut_match_set_name_r0  #172 (line in Coconut source)
                c1 = _coconut_match_set_name_c1  #172 (line in Coconut source)
                r1 = _coconut_match_set_name_r1  #172 (line in Coconut source)
                t = _coconut_match_set_name_t  #172 (line in Coconut source)
                spread = _coconut_match_set_name_spread  #172 (line in Coconut source)
# (a gradient starts in the middle of the inner circle, which gets the first color)
                circles = [  #174 (line in Coconut source)
                    *(stop._replace(fraction=0.0) for stop in stops[:1]),  #175 (line in Coconut source)
                    *(stop._replace(fraction=(r0 + stop.fraction * (r1 - r0)) / r1) for stop in stops)]  #176 (line in Coconut source)
                return _coconut_tail_call_of(_placed)(t, spread, radialGradientWithFocusTexture(_stops(opacity, circles), c1, r1, c0))  #178 (line in Coconut source)



        if _coconut_match_check_1 is False:  #166 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _texture:', _coconut_match_args, _coconut_match_kwargs)  #166 (line in Coconut source)




@_coconut_tco  #181 (line in Coconut source)
def _placed(t: Transformation, spread: SpreadMethod, gradient: T.Any) -> T.Any:  #181 (line in Coconut source)
    return _coconut_tail_call_of(transformTexture)(_matrix(inv(t)), withSampler(_sampler(spread), gradient))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_placed)  #181 (line in Coconut source)


def _stops(opacity: float, stops: _coconut.typing.Sequence[GradientStop]) -> T.List[(_coconut.typing.Tuple[float, PixelRGBA8])]:  #185 (line in Coconut source)
    return [(stop.fraction, _color(opacity, stop.color)) for stop in stops]  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stops)  #185 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #189 (line in Coconut source)

@_coconut_tco  #189 (line in Coconut source)
def _part(style: Style, kind: type, func: _coconut.typing.Callable[[T.Any], _coconut_typevar_A_0], default: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #189 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(default, func, getAttr(kind, style))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_part)  #189 (line in Coconut source)


if TYPE_CHECKING:  #192 (line in Coconut source)
    @_coconut_tco  #192 (line in Coconut source)
    def _cap(cap: LineCap) -> Cap:  #192 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #192 (line in Coconut source)
            if _coconut.isinstance(cap, _coconut.unhandled_data_type(LineCapButt, 0)[0] or LineCapButt) or _coconut.isinstance(cap, _coconut.unhandled_data_type(LineCapRound, 0)[0] or LineCapRound) or _coconut.isinstance(cap, _coconut.unhandled_data_type(LineCapSquare, 0)[0] or LineCapSquare):  #192 (line in Coconut source)
                pass  #192 (line in Coconut source)
            else:  #192 (line in Coconut source)
                _coconut.match_must_be_total(cap)  #192 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, LineCapButt, 'LineCapButt', 0)  # type: _coconut_matched_fields  #194 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, LineCapRound, 'LineCapRound', 0)  # type: _coconut_matched_fields  #195 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, LineCapSquare, 'LineCapSquare', 0)  # type: _coconut_matched_fields  #196 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(LineCapButt, _coconut.typing.cast(LineCapButt, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #194 (line in Coconut source)
        if _coconut.is_instance(cap, _coconut_case_instance_3):  #194 (line in Coconut source)
            return CapStraight(0)  #194 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(LineCapRound, _coconut.typing.cast(LineCapRound, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #195 (line in Coconut source)
        if _coconut.is_instance(cap, _coconut_case_instance_4):  #195 (line in Coconut source)
            return CapRound()  #195 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(LineCapSquare, _coconut.typing.cast(LineCapSquare, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #196 (line in Coconut source)
        if _coconut.is_instance(cap, _coconut_case_instance_5):  #196 (line in Coconut source)
            return CapStraight(1)  #196 (line in Coconut source)


        raise _coconut.NotImplementedError  #192 (line in Coconut source)
else:  #192 (line in Coconut source)
    @_coconut_tco  #192 (line in Coconut source)
    @_coconut_match_params('1 cap', {"cap": 'LineCap', "return": 'Cap'})  #193 (line in Coconut source)
    def _cap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #192 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #192 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #192 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #192 (line in Coconut source)
        if not _coconut_match_check_2:  #194 (line in Coconut source)
            if _coconut_match_args_len == 1:  #194 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #194 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, LineCapButt):  #194 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, LineCapButt, 'LineCapButt', 0)  # type: _coconut_matched_fields  #194 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #194 (line in Coconut source)
                        if not _coconut_match_kwargs:  #194 (line in Coconut source)
                            _coconut_match_check_2 = True  #194 (line in Coconut source)
            if _coconut_match_check_2:  #194 (line in Coconut source)

                return _coconut_tail_call_of(CapStraight)(0)  #194 (line in Coconut source)

        if not _coconut_match_check_2:  #195 (line in Coconut source)
            if _coconut_match_args_len == 1:  #195 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #195 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, LineCapRound):  #195 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, LineCapRound, 'LineCapRound', 0)  # type: _coconut_matched_fields  #195 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #195 (line in Coconut source)
                        if not _coconut_match_kwargs:  #195 (line in Coconut source)
                            _coconut_match_check_2 = True  #195 (line in Coconut source)
            if _coconut_match_check_2:  #195 (line in Coconut source)

                return _coconut_tail_call_of(CapRound)()  #195 (line in Coconut source)

        if not _coconut_match_check_2:  #196 (line in Coconut source)
            if _coconut_match_args_len == 1:  #196 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #196 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, LineCapSquare):  #196 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, LineCapSquare, 'LineCapSquare', 0)  # type: _coconut_matched_fields  #196 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #196 (line in Coconut source)
                        if not _coconut_match_kwargs:  #196 (line in Coconut source)
                            _coconut_match_check_2 = True  #196 (line in Coconut source)
            if _coconut_match_check_2:  #196 (line in Coconut source)

                return _coconut_tail_call_of(CapStraight)(1)  #196 (line in Coconut source)



        if _coconut_match_check_2 is False:  #192 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _cap:', _coconut_match_args, _coconut_match_kwargs)  #192 (line in Coconut source)




if TYPE_CHECKING:  #199 (line in Coconut source)
    @_coconut_tco  #199 (line in Coconut source)
    def _join(join: LineJoin, limit: float) -> Join:  #199 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #199 (line in Coconut source)
            if _coconut.isinstance(join, _coconut.unhandled_data_type(LineJoinMiter, 0)[0] or LineJoinMiter) or _coconut.isinstance(join, _coconut.unhandled_data_type(LineJoinRound, 0)[0] or LineJoinRound) or _coconut.isinstance(join, _coconut.unhandled_data_type(LineJoinBevel, 0)[0] or LineJoinBevel):  #199 (line in Coconut source)
                pass  #199 (line in Coconut source)
            else:  #199 (line in Coconut source)
                _coconut.match_must_be_total(join)  #199 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, LineJoinMiter, 'LineJoinMiter', 0)  # type: _coconut_matched_fields  #201 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, LineJoinRound, 'LineJoinRound', 0)  # type: _coconut_matched_fields  #202 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, LineJoinBevel, 'LineJoinBevel', 0)  # type: _coconut_matched_fields  #203 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(LineJoinMiter, _coconut.typing.cast(LineJoinMiter, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #201 (line in Coconut source)
        if _coconut.is_instance(join, _coconut_case_instance_6):  #201 (line in Coconut source)
            return JoinMiter(1 / limit if limit > 1 else 1.0)  #201 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(LineJoinRound, _coconut.typing.cast(LineJoinRound, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #202 (line in Coconut source)
        if _coconut.is_instance(join, _coconut_case_instance_7):  #202 (line in Coconut source)
            return JoinRound()  #202 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(LineJoinBevel, _coconut.typing.cast(LineJoinBevel, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #203 (line in Coconut source)
        if _coconut.is_instance(join, _coconut_case_instance_8):  #203 (line in Coconut source)
            return JoinMiter(1.0)  #203 (line in Coconut source)


# Drawing:


        raise _coconut.NotImplementedError  #199 (line in Coconut source)
else:  #199 (line in Coconut source)
    @_coconut_tco  #199 (line in Coconut source)
    @_coconut_match_params('1 join, limit', {"join": 'LineJoin', "limit": 'float', "return": 'Join'})  #200 (line in Coconut source)
    def _join(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #199 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #199 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #199 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #199 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #199 (line in Coconut source)
        if not _coconut_match_check_3:  #201 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #201 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("limit" in _coconut_match_kwargs)):  #201 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #201 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("limit")  #201 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, LineJoinMiter):  #201 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_30, LineJoinMiter, 'LineJoinMiter', 0)  # type: _coconut_matched_fields  #201 (line in Coconut source)
                    _coconut_match_set_name_limit = _coconut_match_temp_31  #201 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #201 (line in Coconut source)
                        if not _coconut_match_kwargs:  #201 (line in Coconut source)
                            _coconut_match_check_3 = True  #201 (line in Coconut source)
            if _coconut_match_check_3:  #201 (line in Coconut source)
                limit = _coconut_match_set_name_limit  #201 (line in Coconut source)

                return _coconut_tail_call_of(JoinMiter)(1 / limit if limit > 1 else 1.0)  #201 (line in Coconut source)

        if not _coconut_match_check_3:  #202 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #202 (line in Coconut source)
            if _coconut_match_args_len == 2:  #202 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #202 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, LineJoinRound):  #202 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, LineJoinRound, 'LineJoinRound', 0)  # type: _coconut_matched_fields  #202 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #202 (line in Coconut source)
                        if not _coconut_match_kwargs:  #202 (line in Coconut source)
                            _coconut_match_check_3 = True  #202 (line in Coconut source)
            if _coconut_match_check_3:  #202 (line in Coconut source)

                return _coconut_tail_call_of(JoinRound)()  #202 (line in Coconut source)

        if not _coconut_match_check_3:  #203 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #203 (line in Coconut source)
            if _coconut_match_args_len == 2:  #203 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #203 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, LineJoinBevel):  #203 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, LineJoinBevel, 'LineJoinBevel', 0)  # type: _coconut_matched_fields  #203 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #203 (line in Coconut source)
                        if not _coconut_match_kwargs:  #203 (line in Coconut source)
                            _coconut_match_check_3 = True  #203 (line in Coconut source)
            if _coconut_match_check_3:  #203 (line in Coconut source)

                return _coconut_tail_call_of(JoinMiter)(1.0)  #203 (line in Coconut source)






        if _coconut_match_check_3 is False:  #199 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _join:', _coconut_match_args, _coconut_match_kwargs)  #199 (line in Coconut source)




_nothing: Drawing[Unit] = Drawing.__mempty__()  #209 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #209 (line in Coconut source)


if TYPE_CHECKING:  #212 (line in Coconut source)
    @_coconut_tco  #212 (line in Coconut source)
    def _primitive(segment: Located[Segment]) -> Primitive:  #212 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #212 (line in Coconut source)
            if _coconut.isinstance(segment, _coconut.unhandled_data_type(Located, 2)[0] or Located):  #212 (line in Coconut source)
                _coconut_exhaustiveness_field_6 = _coconut.fields_of(Located)(segment)[0]  #212 (line in Coconut source)
                _coconut_exhaustiveness_field_7 = _coconut.fields_of(Located)(segment)[1]  #212 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_6, _coconut.unhandled_data_type(P, 1)[0] or P):  #212 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_7, _coconut.unhandled_data_type(Linear, 1)[0] or Linear) or _coconut.isinstance(_coconut_exhaustiveness_field_7, _coconut.unhandled_data_type(Cubic, 3)[0] or Cubic):  #212 (line in Coconut source)
                        pass  #212 (line in Coconut source)
                    else:  #212 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_7)  #212 (line in Coconut source)
                else:  #212 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_6)  #212 (line in Coconut source)
            else:  #212 (line in Coconut source)
                _coconut.match_must_be_total(segment)  #212 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, Located, 'Located', 2)  # type: _coconut_matched_fields  #214 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, P, 'P', 1)  # type: _coconut_matched_fields  #214 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, Linear, 'Linear', 1)  # type: _coconut_matched_fields  #214 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, Located, 'Located', 2)  # type: _coconut_matched_fields  #215 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, P, 'P', 1)  # type: _coconut_matched_fields  #215 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, Cubic, 'Cubic', 3)  # type: _coconut_matched_fields  #215 (line in Coconut source)
        if _coconut.isinstance(segment, Located) and _coconut.bool():  #214 (line in Coconut source)
            _coconut_case_item_6 = _coconut.fields_of(Located)(segment)[0]  #214 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, P)  #214 (line in Coconut source)
            _coconut_case_item_7 = _coconut.fields_of(Located)(segment)[1]  #214 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, Linear)  #214 (line in Coconut source)
            _coconut_case_p_0 = _coconut.fields_of(P)(_coconut_case_item_6)[0]  #214 (line in Coconut source)
            _coconut_case_v_0 = _coconut.fields_of(Linear)(_coconut_case_item_7)[0]  #214 (line in Coconut source)
            return Line(_coconut_case_p_0, _coconut_case_p_0 + _coconut_case_v_0)  #214 (line in Coconut source)
        if _coconut.isinstance(segment, Located) and _coconut.bool():  #215 (line in Coconut source)
            _coconut_case_item_8 = _coconut.fields_of(Located)(segment)[0]  #215 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, P)  #215 (line in Coconut source)
            _coconut_case_item_9 = _coconut.fields_of(Located)(segment)[1]  #215 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, Cubic)  #215 (line in Coconut source)
            _coconut_case_p_1 = _coconut.fields_of(P)(_coconut_case_item_8)[0]  #215 (line in Coconut source)
            c1 = _coconut.fields_of(Cubic)(_coconut_case_item_9)[0]  #215 (line in Coconut source)
            c2 = _coconut.fields_of(Cubic)(_coconut_case_item_9)[1]  #215 (line in Coconut source)
            _coconut_case_v_1 = _coconut.fields_of(Cubic)(_coconut_case_item_9)[2]  #215 (line in Coconut source)
            return CubicBezier(_coconut_case_p_1, _coconut_case_p_1 + c1, _coconut_case_p_1 + c2, _coconut_case_p_1 + _coconut_case_v_1)  #215 (line in Coconut source)


        raise _coconut.NotImplementedError  #212 (line in Coconut source)
else:  #212 (line in Coconut source)
    @_coconut_tco  #212 (line in Coconut source)
    @_coconut_match_params('1 segment', {"segment": 'Located[Segment]', "return": 'Primitive'})  #213 (line in Coconut source)
    def _primitive(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #212 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #212 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #212 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #212 (line in Coconut source)
        if not _coconut_match_check_4:  #214 (line in Coconut source)
            if _coconut_match_args_len == 1:  #214 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #214 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Located):  #214 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, Located, 'Located', 2)  # type: _coconut_matched_fields  #214 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #214 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_temp_38[0]  #214 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_temp_38[1]  #214 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_39, P)) and (_coconut.isinstance(_coconut_match_temp_40, Linear)):  #214 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_39, P, 'P', 1)  # type: _coconut_matched_fields  #214 (line in Coconut source)
                            _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_40, Linear, 'Linear', 1)  # type: _coconut_matched_fields  #214 (line in Coconut source)
                            if (_coconut_match_temp_41 is not None) and (_coconut_match_temp_42 is not None):  #214 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_41[0]  #214 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_match_temp_42[0]  #214 (line in Coconut source)
                                if not _coconut_match_kwargs:  #214 (line in Coconut source)
                                    _coconut_match_check_4 = True  #214 (line in Coconut source)
            if _coconut_match_check_4:  #214 (line in Coconut source)
                p = _coconut_match_set_name_p  #214 (line in Coconut source)
                v = _coconut_match_set_name_v  #214 (line in Coconut source)

                return _coconut_tail_call_of(Line)(p, p + v)  #214 (line in Coconut source)

        if not _coconut_match_check_4:  #215 (line in Coconut source)
            if _coconut_match_args_len == 1:  #215 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #215 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Located):  #215 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, Located, 'Located', 2)  # type: _coconut_matched_fields  #215 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #215 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_temp_44[0]  #215 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_temp_44[1]  #215 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_45, P)) and (_coconut.isinstance(_coconut_match_temp_46, Cubic)):  #215 (line in Coconut source)
                            _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_45, P, 'P', 1)  # type: _coconut_matched_fields  #215 (line in Coconut source)
                            _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_46, Cubic, 'Cubic', 3)  # type: _coconut_matched_fields  #215 (line in Coconut source)
                            if (_coconut_match_temp_47 is not None) and (_coconut_match_temp_48 is not None):  #215 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_47[0]  #215 (line in Coconut source)
                                _coconut_match_set_name_c1 = _coconut_match_temp_48[0]  #215 (line in Coconut source)
                                _coconut_match_set_name_c2 = _coconut_match_temp_48[1]  #215 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_match_temp_48[2]  #215 (line in Coconut source)
                                if not _coconut_match_kwargs:  #215 (line in Coconut source)
                                    _coconut_match_check_4 = True  #215 (line in Coconut source)
            if _coconut_match_check_4:  #215 (line in Coconut source)
                p = _coconut_match_set_name_p  #215 (line in Coconut source)
                c1 = _coconut_match_set_name_c1  #215 (line in Coconut source)
                c2 = _coconut_match_set_name_c2  #215 (line in Coconut source)
                v = _coconut_match_set_name_v  #215 (line in Coconut source)

                return _coconut_tail_call_of(CubicBezier)(p, p + c1, p + c2, p + v)  #215 (line in Coconut source)



        if _coconut_match_check_4 is False:  #212 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _primitive:', _coconut_match_args, _coconut_match_kwargs)  #212 (line in Coconut source)




def _primitives(path: Path) -> T.List[T.List[Primitive]]:  #218 (line in Coconut source)
    return [list(map(_primitive, segments)) for segments in pathLocSegments(path)]  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_primitives)  #218 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def _stroked(style: Style, opacity: float, path: Path) -> Drawing[Unit]:  #222 (line in Coconut source)
    """The line of a path."""  #223 (line in Coconut source)
    width = _part(style, LineWidth, ((lambda _coconut_obj: _coconut_obj.getLineWidth) if TYPE_CHECKING else _coconut.operator.attrgetter("getLineWidth")), 0.0)  #224 (line in Coconut source)
    texture = _part(style, LineTexture, ((lambda _coconut_obj: _coconut_obj.getLineTexture) if TYPE_CHECKING else _coconut.operator.attrgetter("getLineTexture")), None)  #225 (line in Coconut source)
    if not width or texture is None:  #226 (line in Coconut source)
        return _nothing  #227 (line in Coconut source)
    lengths, offset = _part(style, Dashing, lambda x: (x.lengths, x.offset), ((), 0.0))  #228 (line in Coconut source)
    join = _join((view)(_lineJoin, style), _part(style, LineMiterLimit, ((lambda _coconut_obj: _coconut_obj.getLineMiterLimit) if TYPE_CHECKING else _coconut.operator.attrgetter("getLineMiterLimit")), 10.0))  #229 (line in Coconut source)
    cap = _cap((view)(_lineCap, style))  #230 (line in Coconut source)
    drawn = dashedStrokeWithOffset(offset, lengths, width, join, (cap, cap), _primitives(path))  #231 (line in Coconut source)
    return _coconut_tail_call_of(withTexture)(_texture(opacity * _part(style, StrokeOpacity, ((lambda _coconut_obj: _coconut_obj.getStrokeOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getStrokeOpacity")), 1.0), texture), drawn)  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stroked)  #222 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def _filled(style: Style, opacity: float, path: Path) -> Drawing[Unit]:  #235 (line in Coconut source)
    """What's inside of a path, which it only has if it's all loops."""  #236 (line in Coconut source)
    texture = _part(style, FillTexture, getFillTexture, None)  #237 (line in Coconut source)
    if texture is None or not all(map(isLoop, path.trails)):  #238 (line in Coconut source)
        return _nothing  #239 (line in Coconut source)
    rule = FillEvenOdd() if (isinstance)((view)(_fillRule, style), EvenOdd) else FillWinding()  #240 (line in Coconut source)
    return _coconut_tail_call_of(withTexture)(  #241 (line in Coconut source)
        _texture(opacity * _part(style, FillOpacity, ((lambda _coconut_obj: _coconut_obj.getFillOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getFillOpacity")), 1.0), texture),  #242 (line in Coconut source)
        fillWithMethod(rule, _primitives(path)))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_filled)  #235 (line in Coconut source)


if TYPE_CHECKING:  #247 (line in Coconut source)
    @_coconut_tco  #247 (line in Coconut source)
    def _drawn_prim(style: Style, prim: T.Any) -> Drawing[Unit]:  #247 (line in Coconut source)

        _coconut_case_fields_22 = _coconut_match_fields(None, Text, 'Text', 3)  # type: _coconut_matched_fields  #252 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, DImage, 'DImage', 4)  # type: _coconut_matched_fields  #263 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(Path, _coconut.typing.cast(Path, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #249 (line in Coconut source)
        if _coconut.is_instance(prim, _coconut_case_instance_9):  #249 (line in Coconut source)
            path = prim  #249 (line in Coconut source)
            _coconut_case_opacity_0 = _part(style, Opacity, ((lambda _coconut_obj: _coconut_obj.getOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getOpacity")), 1.0)  #250 (line in Coconut source)
            return _filled(style, _coconut_case_opacity_0, path).__mappend__(_stroked(style, _coconut_case_opacity_0, path))  #251 (line in Coconut source)
        if _coconut.isinstance(prim, Text):  #252 (line in Coconut source)
            _coconut_case_t_2 = _coconut.fields_of(Text)(prim)[0]  #252 (line in Coconut source)
            alignment = _coconut.fields_of(Text)(prim)[1]  #252 (line in Coconut source)
            s = _coconut.fields_of(Text)(prim)[2]  #252 (line in Coconut source)
            font_ = fontNamed(  #253 (line in Coconut source)
                _part(style, Font, ((lambda _coconut_obj: _coconut_obj.getFont) if TYPE_CHECKING else _coconut.operator.attrgetter("getFont")), "sans-serif"), (view)(_fontSlant, style), (view)(_fontWeight, style))  #254 (line in Coconut source)
            size = _part(style, FontSize, getFontSize, 1.0)  #256 (line in Coconut source)
            upright = _coconut_case_t_2.__mappend__(reflectionY)  #257 (line in Coconut source)
            fill_ = _part(style, FillTexture, _coconut_base_compose(getFillTexture, (_coconut.operator.methodcaller("__transform__", inv(upright)), 0, False)), None)  #258 (line in Coconut source)
            _coconut_case_opacity_1 = _part(style, Opacity, ((lambda _coconut_obj: _coconut_obj.getOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getOpacity")), 1.0) * _part(style, FillOpacity, ((lambda _coconut_obj: _coconut_obj.getFillOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getFillOpacity")), 1.0)  #259 (line in Coconut source)
            return _nothing if fill_ is None else withTransformation(_matrix(upright), withTexture(  #260 (line in Coconut source)
                _texture(_coconut_case_opacity_1, fill_), printTextAt(font_, PointSize(size), _start(alignment, font_, size, s), s)))  #261 (line in Coconut source)
        if _coconut.isinstance(prim, DImage):  #263 (line in Coconut source)
            contents = _coconut.fields_of(DImage)(prim)[0]  #263 (line in Coconut source)
            w = _coconut.fields_of(DImage)(prim)[1]  #263 (line in Coconut source)
            h = _coconut.fields_of(DImage)(prim)[2]  #263 (line in Coconut source)
            _coconut_case_t_3 = _coconut.fields_of(DImage)(prim)[3]  #263 (line in Coconut source)
            _coconut_case_opacity_2 = _part(style, Opacity, ((lambda _coconut_obj: _coconut_obj.getOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getOpacity")), 1.0)  #264 (line in Coconut source)
            drawn = withTransformation(  #265 (line in Coconut source)
                _matrix(_coconut_case_t_3.__mappend__(reflectionY)), drawImage(_pixels(contents), 0, V2(-w / 2, -h / 2)))  #266 (line in Coconut source)
            return drawn if _coconut_case_opacity_2 == 1 else withGroupOpacity(round(255 * _coconut_case_opacity_2), drawn)  #268 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(Drawing, _coconut.typing.cast(Drawing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #269 (line in Coconut source)
        if _coconut.is_instance(prim, _coconut_case_instance_10):  #269 (line in Coconut source)
            drawing = prim  #269 (line in Coconut source)
            return drawing  #269 (line in Coconut source)
        _coconut_case_x_0 = prim  #270 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__render__"):  #270 (line in Coconut source)
            return _drawn_prim(style, method(_coconut_case_x_0, "__render__")(Rasterific()))  #270 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #271 (line in Coconut source)
        return noInstance("Renderable", _coconut_case_x_1)  #271 (line in Coconut source)


else:  #247 (line in Coconut source)
    @_coconut_tco  #247 (line in Coconut source)
    @_coconut_match_params('2 style, prim', {"style": 'Style', "prim": 'T.Any', "return": 'Drawing[Unit]'})  #248 (line in Coconut source)
    def _drawn_prim(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #247 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #247 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #247 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #247 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #247 (line in Coconut source)
        if not _coconut_match_check_5:  #249 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #249 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("path" in _coconut_match_kwargs)):  #249 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("style")  #249 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("path")  #249 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, Path):  #249 (line in Coconut source)
                    _coconut_match_set_name_style = _coconut_match_temp_49  #249 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_50  #249 (line in Coconut source)
                    if not _coconut_match_kwargs:  #249 (line in Coconut source)
                        _coconut_match_check_5 = True  #249 (line in Coconut source)
            if _coconut_match_check_5:  #249 (line in Coconut source)
                style = _coconut_match_set_name_style  #249 (line in Coconut source)
                path = _coconut_match_set_name_path  #249 (line in Coconut source)

                opacity = _part(style, Opacity, ((lambda _coconut_obj: _coconut_obj.getOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getOpacity")), 1.0)  #250 (line in Coconut source)
                return _coconut_tail_call_of(_filled(style, opacity, path).__mappend__)(_stroked(style, opacity, path))  #251 (line in Coconut source)

        if not _coconut_match_check_5:  #252 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #252 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("style" not in _coconut_match_kwargs):  #252 (line in Coconut source)
                _coconut_match_set_name_style = _coconut_match_args[0]  #252 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1]  #252 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, Text):  #252 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_51, Text, 'Text', 3)  # type: _coconut_matched_fields  #252 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #252 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_52[0]  #252 (line in Coconut source)
                        _coconut_match_set_name_alignment = _coconut_match_temp_52[1]  #252 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_52[2]  #252 (line in Coconut source)
                        if not _coconut_match_kwargs:  #252 (line in Coconut source)
                            _coconut_match_check_5 = True  #252 (line in Coconut source)
            if _coconut_match_check_5:  #252 (line in Coconut source)
                style = _coconut_match_set_name_style  #252 (line in Coconut source)
                t = _coconut_match_set_name_t  #252 (line in Coconut source)
                alignment = _coconut_match_set_name_alignment  #252 (line in Coconut source)
                s = _coconut_match_set_name_s  #252 (line in Coconut source)

                font_ = fontNamed(  #253 (line in Coconut source)
                    _part(style, Font, ((lambda _coconut_obj: _coconut_obj.getFont) if TYPE_CHECKING else _coconut.operator.attrgetter("getFont")), "sans-serif"), (view)(_fontSlant, style), (view)(_fontWeight, style))  #254 (line in Coconut source)
                size = _part(style, FontSize, getFontSize, 1.0)  #256 (line in Coconut source)
                upright = t.__mappend__(reflectionY)  #257 (line in Coconut source)
                fill_ = _part(style, FillTexture, _coconut_base_compose(getFillTexture, (_coconut.operator.methodcaller("__transform__", inv(upright)), 0, False)), None)  #258 (line in Coconut source)
                opacity = _part(style, Opacity, ((lambda _coconut_obj: _coconut_obj.getOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getOpacity")), 1.0) * _part(style, FillOpacity, ((lambda _coconut_obj: _coconut_obj.getFillOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getFillOpacity")), 1.0)  #259 (line in Coconut source)
                if fill_ is None:  #260 (line in Coconut source)
                    return _nothing  #260 (line in Coconut source)
                return _coconut_tail_call_of(withTransformation)(_matrix(upright), withTexture(  #260 (line in Coconut source)
                    _texture(opacity, fill_), printTextAt(font_, PointSize(size), _start(alignment, font_, size, s), s)))  #261 (line in Coconut source)

        if not _coconut_match_check_5:  #263 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #263 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("style" not in _coconut_match_kwargs):  #263 (line in Coconut source)
                _coconut_match_set_name_style = _coconut_match_args[0]  #263 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1]  #263 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, DImage):  #263 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_fields(_coconut_match_temp_53, DImage, 'DImage', 4)  # type: _coconut_matched_fields  #263 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #263 (line in Coconut source)
                        _coconut_match_set_name_contents = _coconut_match_temp_54[0]  #263 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_54[1]  #263 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_54[2]  #263 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_54[3]  #263 (line in Coconut source)
                        if not _coconut_match_kwargs:  #263 (line in Coconut source)
                            _coconut_match_check_5 = True  #263 (line in Coconut source)
            if _coconut_match_check_5:  #263 (line in Coconut source)
                style = _coconut_match_set_name_style  #263 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #263 (line in Coconut source)
                w = _coconut_match_set_name_w  #263 (line in Coconut source)
                h = _coconut_match_set_name_h  #263 (line in Coconut source)
                t = _coconut_match_set_name_t  #263 (line in Coconut source)

                opacity = _part(style, Opacity, ((lambda _coconut_obj: _coconut_obj.getOpacity) if TYPE_CHECKING else _coconut.operator.attrgetter("getOpacity")), 1.0)  #264 (line in Coconut source)
                drawn = withTransformation(  #265 (line in Coconut source)
                    _matrix(t.__mappend__(reflectionY)), drawImage(_pixels(contents), 0, V2(-w / 2, -h / 2)))  #266 (line in Coconut source)
                if opacity == 1:  #268 (line in Coconut source)
                    return drawn  #268 (line in Coconut source)
                return _coconut_tail_call_of(withGroupOpacity)(round(255 * opacity), drawn)  #268 (line in Coconut source)

        if not _coconut_match_check_5:  #269 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #269 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("drawing" in _coconut_match_kwargs)):  #269 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("drawing")  #269 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_55, Drawing):  #269 (line in Coconut source)
                    _coconut_match_set_name_drawing = _coconut_match_temp_55  #269 (line in Coconut source)
                    if not _coconut_match_kwargs:  #269 (line in Coconut source)
                        _coconut_match_check_5 = True  #269 (line in Coconut source)
            if _coconut_match_check_5:  #269 (line in Coconut source)
                drawing = _coconut_match_set_name_drawing  #269 (line in Coconut source)

                return drawing  #269 (line in Coconut source)

        if not _coconut_match_check_5:  #270 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #270 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #270 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("style")  #270 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #270 (line in Coconut source)
                _coconut_match_set_name_style = _coconut_match_temp_56  #270 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_57  #270 (line in Coconut source)
                if not _coconut_match_kwargs:  #270 (line in Coconut source)
                    _coconut_match_check_5 = True  #270 (line in Coconut source)
            if _coconut_match_check_5:  #270 (line in Coconut source)
                style = _coconut_match_set_name_style  #270 (line in Coconut source)
                x = _coconut_match_set_name_x  #270 (line in Coconut source)
                if (defines)(x, "__render__"):  #270 (line in Coconut source)

                    return _coconut_tail_call_of(_drawn_prim)(style, method(x, "__render__")(Rasterific()))  #270 (line in Coconut source)
                else:  #270 (line in Coconut source)
                    _coconut_match_check_5 = False  #270 (line in Coconut source)

        if not _coconut_match_check_5:  #271 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #271 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #271 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #271 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_58  #271 (line in Coconut source)
                if not _coconut_match_kwargs:  #271 (line in Coconut source)
                    _coconut_match_check_5 = True  #271 (line in Coconut source)
            if _coconut_match_check_5:  #271 (line in Coconut source)
                x = _coconut_match_set_name_x  #271 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Renderable", x)  #271 (line in Coconut source)



        if _coconut_match_check_5 is False:  #247 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _drawn_prim:', _coconut_match_args, _coconut_match_kwargs)  #247 (line in Coconut source)




if TYPE_CHECKING:  #274 (line in Coconut source)
    @_coconut_tco  #274 (line in Coconut source)
    def _start(alignment: TextAlignment, font: T.Any, size: float, s: str) -> V2[float]:  #274 (line in Coconut source)
        """Where a text's baseline starts, if its origin is somewhere in the box around it."""  #274 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #274 (line in Coconut source)
            if _coconut.isinstance(alignment, _coconut.unhandled_data_type(BaselineText, 0)[0] or BaselineText) or _coconut.isinstance(alignment, _coconut.unhandled_data_type(BoxAlignedText, 2)[0] or BoxAlignedText):  #274 (line in Coconut source)
                pass  #274 (line in Coconut source)
            else:  #274 (line in Coconut source)
                _coconut.match_must_be_total(alignment)  #274 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, BaselineText, 'BaselineText', 0)  # type: _coconut_matched_fields  #277 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, BoxAlignedText, 'BoxAlignedText', 2)  # type: _coconut_matched_fields  #278 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(BaselineText, _coconut.typing.cast(BaselineText, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #277 (line in Coconut source)
        if _coconut.is_instance(alignment, _coconut_case_instance_11):  #277 (line in Coconut source)
            return V2(0.0, 0.0)  #277 (line in Coconut source)
        if _coconut.isinstance(alignment, BoxAlignedText):  #278 (line in Coconut source)
            x = _coconut.fields_of(BoxAlignedText)(alignment)[0]  #278 (line in Coconut source)
            y = _coconut.fields_of(BoxAlignedText)(alignment)[1]  #278 (line in Coconut source)
            above, below = fontHeightAtDpi(font, _DPI, PointSize(size))  #279 (line in Coconut source)
            return V2(-x * textWidth(font, size, s), y * above - (1 - y) * below)  #280 (line in Coconut source)


        raise _coconut.NotImplementedError  #274 (line in Coconut source)
else:  #274 (line in Coconut source)
    @_coconut_tco  #274 (line in Coconut source)
    @_coconut_match_params('1 alignment, font, size, s', {"alignment": 'TextAlignment', "font": 'T.Any', "size": 'float', "s": 'str', "return": 'V2[float]'})  #275 (line in Coconut source)
    def _start(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #274 (line in Coconut source)
        """Where a text's baseline starts, if its origin is somewhere in the box around it."""  #274 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #274 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #274 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #274 (line in Coconut source)
        if not _coconut_match_check_6:  #277 (line in Coconut source)
            if _coconut_match_args_len == 4:  #277 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0]  #277 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_59, BaselineText):  #277 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_fields(_coconut_match_temp_59, BaselineText, 'BaselineText', 0)  # type: _coconut_matched_fields  #277 (line in Coconut source)
                    if _coconut_match_temp_60 is not None:  #277 (line in Coconut source)
                        if not _coconut_match_kwargs:  #277 (line in Coconut source)
                            _coconut_match_check_6 = True  #277 (line in Coconut source)
            if _coconut_match_check_6:  #277 (line in Coconut source)

                return _coconut_tail_call_of(V2)(0.0, 0.0)  #277 (line in Coconut source)

        if not _coconut_match_check_6:  #278 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("font" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("size" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("s" in _coconut_match_kwargs)):  #278 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0]  #278 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("font")  #278 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("size")  #278 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("s")  #278 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_61, BoxAlignedText):  #278 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_fields(_coconut_match_temp_61, BoxAlignedText, 'BoxAlignedText', 2)  # type: _coconut_matched_fields  #278 (line in Coconut source)
                    _coconut_match_set_name_font = _coconut_match_temp_62  #278 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_63  #278 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_64  #278 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #278 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_65[0]  #278 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_65[1]  #278 (line in Coconut source)
                        if not _coconut_match_kwargs:  #278 (line in Coconut source)
                            _coconut_match_check_6 = True  #278 (line in Coconut source)
            if _coconut_match_check_6:  #278 (line in Coconut source)
                x = _coconut_match_set_name_x  #278 (line in Coconut source)
                y = _coconut_match_set_name_y  #278 (line in Coconut source)
                font = _coconut_match_set_name_font  #278 (line in Coconut source)
                size = _coconut_match_set_name_size  #278 (line in Coconut source)
                s = _coconut_match_set_name_s  #278 (line in Coconut source)

                above, below = fontHeightAtDpi(font, _DPI, PointSize(size))  #279 (line in Coconut source)
                return _coconut_tail_call_of(V2)(-x * textWidth(font, size, s), y * above - (1 - y) * below)  #280 (line in Coconut source)



        if _coconut_match_check_6 is False:  #274 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _start:', _coconut_match_args, _coconut_match_kwargs)  #274 (line in Coconut source)




if TYPE_CHECKING:  #283 (line in Coconut source)
    @_coconut_tco  #283 (line in Coconut source)
    def _pixels(contents: ImageData) -> Image[PixelRGBA8]:  #283 (line in Coconut source)
        """An image, which is read now if it's only a link to a file."""  #283 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_6() -> None:  #283 (line in Coconut source)
            if _coconut.isinstance(contents, _coconut.unhandled_data_type(ImageRaster, 2)[0] or ImageRaster) or _coconut.isinstance(contents, _coconut.unhandled_data_type(ImageRef, 1)[0] or ImageRef) or _coconut.isinstance(contents, _coconut.unhandled_data_type(ImageNative, 1)[0] or ImageNative):  #283 (line in Coconut source)
                pass  #283 (line in Coconut source)
            else:  #283 (line in Coconut source)
                _coconut.match_must_be_total(contents)  #283 (line in Coconut source)
        _coconut_case_fields_26 = _coconut_match_fields(None, ImageRaster, 'ImageRaster', 2)  # type: _coconut_matched_fields  #286 (line in Coconut source)
        _coconut_case_fields_27 = _coconut_match_fields(None, ImageRef, 'ImageRef', 1)  # type: _coconut_matched_fields  #292 (line in Coconut source)
        _coconut_case_fields_28 = _coconut_match_fields(None, ImageNative, 'ImageNative', 1)  # type: _coconut_matched_fields  #293 (line in Coconut source)
        if _coconut.isinstance(contents, ImageRaster):  #286 (line in Coconut source)
            _coconut_case_contents_0 = _coconut.fields_of(ImageRaster)(contents)[0]  #286 (line in Coconut source)
            _coconut_case_match_to_0 = decodeImage(_coconut_case_contents_0)  #287 (line in Coconut source)
            _coconut_case_match_check_0 = False  # type: _coconut.bool  #288 (line in Coconut source)
            if TYPE_CHECKING:  #288 (line in Coconut source)
                _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #288 (line in Coconut source)
                _coconut_match_set_name_img = _coconut_sentinel  #288 (line in Coconut source)
                _coconut_case_img_0 = _coconut_sentinel  #288 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Right):  #288 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #288 (line in Coconut source)
                if _coconut_match_temp_66 is not None:  #288 (line in Coconut source)
                    _coconut_match_set_name_img = _coconut_match_temp_66[0]  #288 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #288 (line in Coconut source)
            if _coconut_case_match_check_0:  #288 (line in Coconut source)
                _coconut_case_img_0 = _coconut_match_set_name_img  #288 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #288 (line in Coconut source)
                return convertRGBA8(_coconut_case_img_0)  #289 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #290 (line in Coconut source)
                if TYPE_CHECKING:  #290 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #290 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #290 (line in Coconut source)
                    e = _coconut_sentinel  #290 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Left):  #290 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #290 (line in Coconut source)
                    if _coconut_match_temp_67 is not None:  #290 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_67[0]  #290 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #290 (line in Coconut source)
                if _coconut_case_match_check_0:  #290 (line in Coconut source)
                    e = _coconut_match_set_name_e  #290 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #290 (line in Coconut source)
                    raise ValueError(f"Diagrams.Backend.Rasterific: {e}")  #291 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #287 (line in Coconut source)
                if TYPE_CHECKING:  #287 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #287 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #287 (line in Coconut source)
                        _coconut.match_already_handled()  #287 (line in Coconut source)
                    else:  #287 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_0)  #287 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_0)  #287 (line in Coconut source)

            return None  #286 (line in Coconut source)
        if _coconut.isinstance(contents, ImageRef):  #292 (line in Coconut source)
            path = _coconut.fields_of(ImageRef)(contents)[0]  #292 (line in Coconut source)
            return _pixels(ImageRaster(unsafePerformIO(readFile(path)), ""))  #292 (line in Coconut source)
        if _coconut.isinstance(contents, ImageNative):  #293 (line in Coconut source)
            _coconut_case_img_1 = _coconut.fields_of(ImageNative)(contents)[0]  #293 (line in Coconut source)
            return convertRGBA8(_coconut_case_img_1)  #293 (line in Coconut source)


        raise _coconut.NotImplementedError  #283 (line in Coconut source)
else:  #283 (line in Coconut source)
    @_coconut_tco  #283 (line in Coconut source)
    @_coconut_match_params('1 contents', {"contents": 'ImageData', "return": 'Image[PixelRGBA8]'})  #284 (line in Coconut source)
    def _pixels(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #283 (line in Coconut source)
        """An image, which is read now if it's only a link to a file."""  #283 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #283 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #283 (line in Coconut source)
        while True:  #283 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #283 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #283 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #283 (line in Coconut source)
            if not _coconut_match_check_7:  #286 (line in Coconut source)
                if _coconut_match_args_len == 1:  #286 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[0]  #286 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_68, ImageRaster):  #286 (line in Coconut source)
                        _coconut_match_temp_69 = _coconut_match_fields(_coconut_match_temp_68, ImageRaster, 'ImageRaster', 2)  # type: _coconut_matched_fields  #286 (line in Coconut source)
                        if _coconut_match_temp_69 is not None:  #286 (line in Coconut source)
                            _coconut_match_set_name_contents = _coconut_match_temp_69[0]  #286 (line in Coconut source)
                            if not _coconut_match_kwargs:  #286 (line in Coconut source)
                                _coconut_match_check_7 = True  #286 (line in Coconut source)
                if _coconut_match_check_7:  #286 (line in Coconut source)
                    contents = _coconut_match_set_name_contents  #286 (line in Coconut source)

                    _coconut_case_match_to_0 = decodeImage(contents)  #287 (line in Coconut source)
                    _coconut_case_match_check_0 = False  # type: _coconut.bool  #288 (line in Coconut source)
                    if TYPE_CHECKING:  #288 (line in Coconut source)
                        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #288 (line in Coconut source)
                        _coconut_match_set_name_img = _coconut_sentinel  #288 (line in Coconut source)
                        img = _coconut_sentinel  #288 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #288 (line in Coconut source)
                        _coconut_match_temp_66 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #288 (line in Coconut source)
                        if _coconut_match_temp_66 is not None:  #288 (line in Coconut source)
                            _coconut_match_set_name_img = _coconut_match_temp_66[0]  #288 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #288 (line in Coconut source)
                    if _coconut_case_match_check_0:  #288 (line in Coconut source)
                        img = _coconut_match_set_name_img  #288 (line in Coconut source)
                    if _coconut_case_match_check_0 is True:  #288 (line in Coconut source)
                        return _coconut_tail_call_of(convertRGBA8)(img)  #289 (line in Coconut source)
                    if _coconut_case_match_check_0 is False:  #290 (line in Coconut source)
                        if TYPE_CHECKING:  #290 (line in Coconut source)
                            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #290 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_sentinel  #290 (line in Coconut source)
                            e = _coconut_sentinel  #290 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #290 (line in Coconut source)
                            _coconut_match_temp_67 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #290 (line in Coconut source)
                            if _coconut_match_temp_67 is not None:  #290 (line in Coconut source)
                                _coconut_match_set_name_e = _coconut_match_temp_67[0]  #290 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #290 (line in Coconut source)
                        if _coconut_case_match_check_0:  #290 (line in Coconut source)
                            e = _coconut_match_set_name_e  #290 (line in Coconut source)
                        if _coconut_case_match_check_0 is True:  #290 (line in Coconut source)
                            raise ValueError(f"Diagrams.Backend.Rasterific: {e}")  #291 (line in Coconut source)
                    if _coconut_case_match_check_0 is False:  #287 (line in Coconut source)
                        if TYPE_CHECKING:  #287 (line in Coconut source)
                            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #287 (line in Coconut source)
                            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #287 (line in Coconut source)
                                _coconut.match_already_handled()  #287 (line in Coconut source)
                            else:  #287 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_case_match_to_0)  #287 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_case_match_to_0)  #287 (line in Coconut source)


            if not _coconut_match_check_7:  #292 (line in Coconut source)
                if _coconut_match_args_len == 1:  #292 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[0]  #292 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_70, ImageRef):  #292 (line in Coconut source)
                        _coconut_match_temp_71 = _coconut_match_fields(_coconut_match_temp_70, ImageRef, 'ImageRef', 1)  # type: _coconut_matched_fields  #292 (line in Coconut source)
                        if _coconut_match_temp_71 is not None:  #292 (line in Coconut source)
                            _coconut_match_set_name_path = _coconut_match_temp_71[0]  #292 (line in Coconut source)
                            if not _coconut_match_kwargs:  #292 (line in Coconut source)
                                _coconut_match_check_7 = True  #292 (line in Coconut source)
                if _coconut_match_check_7:  #292 (line in Coconut source)
                    path = _coconut_match_set_name_path  #292 (line in Coconut source)

                    try:  #292 (line in Coconut source)
                        _coconut_tre_check_0 = _pixels is _coconut_recursive_func_0  #292 (line in Coconut source)
                    except _coconut.NameError:  #292 (line in Coconut source)
                        _coconut_tre_check_0 = False  #292 (line in Coconut source)
                    if _coconut_tre_check_0:  #292 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(ImageRaster(unsafePerformIO(readFile(path)), ""))  #292 (line in Coconut source)
                        continue  #292 (line in Coconut source)
                    else:  #292 (line in Coconut source)
                        return _coconut_tail_call_of(_pixels)(ImageRaster(unsafePerformIO(readFile(path)), ""))  #292 (line in Coconut source)


            if not _coconut_match_check_7:  #293 (line in Coconut source)
                if _coconut_match_args_len == 1:  #293 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_args[0]  #293 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_72, ImageNative):  #293 (line in Coconut source)
                        _coconut_match_temp_73 = _coconut_match_fields(_coconut_match_temp_72, ImageNative, 'ImageNative', 1)  # type: _coconut_matched_fields  #293 (line in Coconut source)
                        if _coconut_match_temp_73 is not None:  #293 (line in Coconut source)
                            _coconut_match_set_name_img = _coconut_match_temp_73[0]  #293 (line in Coconut source)
                            if not _coconut_match_kwargs:  #293 (line in Coconut source)
                                _coconut_match_check_7 = True  #293 (line in Coconut source)
                if _coconut_match_check_7:  #293 (line in Coconut source)
                    img = _coconut_match_set_name_img  #293 (line in Coconut source)

                    return _coconut_tail_call_of(convertRGBA8)(img)  #293 (line in Coconut source)



            if _coconut_match_check_7 is False:  #283 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _pixels:', _coconut_match_args, _coconut_match_kwargs)  #283 (line in Coconut source)
            return None  #283 (line in Coconut source)

    _coconut_recursive_func_0 = _pixels  #283 (line in Coconut source)



@_coconut_tco  #296 (line in Coconut source)
def _drawn(style: Style, tree: RTree) -> Drawing[Unit]:  #296 (line in Coconut source)
    def below(inner: Style) -> Drawing[Unit]:  #297 (line in Coconut source)
        return reduce(  #297 (line in Coconut source)
            lambda drawing, t: drawing.__mappend__(_drawn(inner, t)), tree.subForest, _nothing)  #298 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(below, None, lambda: {"Style": lambda: Style, "Drawing": lambda: Drawing, "Unit": lambda: Unit})  #297 (line in Coconut source)


    _coconut_case_match_to_1 = tree.rootLabel  #301 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #302 (line in Coconut source)
    if TYPE_CHECKING:  #302 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #302 (line in Coconut source)
        _coconut_match_set_name_prim = _coconut_sentinel  #302 (line in Coconut source)
        prim = _coconut_sentinel  #302 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, RPrim):  #302 (line in Coconut source)
        _coconut_match_temp_74 = _coconut_match_fields(_coconut_case_match_to_1, RPrim, 'RPrim', 1)  # type: _coconut_matched_fields  #302 (line in Coconut source)
        if _coconut_match_temp_74 is not None:  #302 (line in Coconut source)
            _coconut_match_set_name_prim = _coconut_match_temp_74[0]  #302 (line in Coconut source)
            _coconut_case_match_check_1 = True  #302 (line in Coconut source)
    if _coconut_case_match_check_1:  #302 (line in Coconut source)
        prim = _coconut_match_set_name_prim  #302 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #302 (line in Coconut source)
        return _coconut_tail_call_of(_drawn_prim)(style, prim)  #303 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #304 (line in Coconut source)
        if TYPE_CHECKING:  #304 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #304 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #304 (line in Coconut source)
            inner = _coconut_sentinel  #304 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, RStyle):  #304 (line in Coconut source)
            _coconut_match_temp_75 = _coconut_match_fields(_coconut_case_match_to_1, RStyle, 'RStyle', 1)  # type: _coconut_matched_fields  #304 (line in Coconut source)
            if _coconut_match_temp_75 is not None:  #304 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_75[0]  #304 (line in Coconut source)
                _coconut_case_match_check_1 = True  #304 (line in Coconut source)
        if _coconut_case_match_check_1:  #304 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #304 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #304 (line in Coconut source)
            clips = _part(inner, Clip, ((lambda _coconut_obj: _coconut_obj.paths) if TYPE_CHECKING else _coconut.operator.attrgetter("paths")), ())  #306 (line in Coconut source)
            return reduce(  #307 (line in Coconut source)
                lambda drawing, path: withClipping(fill(_primitives(path)), drawing),  #308 (line in Coconut source)
                clips,  #309 (line in Coconut source)
                below(style.__mappend__(inner)))  #310 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #312 (line in Coconut source)
        if TYPE_CHECKING:  #312 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #312 (line in Coconut source)
            _coconut_match_set_name_opacity = _coconut_sentinel  #312 (line in Coconut source)
            opacity = _coconut_sentinel  #312 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, RAnnot):  #312 (line in Coconut source)
            _coconut_match_temp_76 = _coconut_match_fields(_coconut_case_match_to_1, RAnnot, 'RAnnot', 1)  # type: _coconut_matched_fields  #312 (line in Coconut source)
            if _coconut_match_temp_76 is not None:  #312 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_temp_76[0]  #312 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_77, OpacityGroup):  #312 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_fields(_coconut_match_temp_77, OpacityGroup, 'OpacityGroup', 1)  # type: _coconut_matched_fields  #312 (line in Coconut source)
                    if _coconut_match_temp_78 is not None:  #312 (line in Coconut source)
                        _coconut_match_set_name_opacity = _coconut_match_temp_78[0]  #312 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #312 (line in Coconut source)
        if _coconut_case_match_check_1:  #312 (line in Coconut source)
            opacity = _coconut_match_set_name_opacity  #312 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #312 (line in Coconut source)
            return _coconut_tail_call_of(withGroupOpacity)(round(255 * opacity), below(style))  #313 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #314 (line in Coconut source)
        return _coconut_tail_call_of(below)(style)  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drawn)  #296 (line in Coconut source)


class Rasterific(Backend):  #318 (line in Coconut source)
    """
    data Rasterific = Rasterific
    -- which gives an Image PixelRGBA8, from RasterificOptions
    """  #322 (line in Coconut source)

    def __adjustDia__(self, options: RasterificOptions, d: QDiagram) -> (_coconut.typing.Tuple[RasterificOptions, Transformation, QDiagram]):  #324 (line in Coconut source)
        size, t, adjusted = adjustDia2D(options.size, d.__transform__(reflectionY))  #325 (line in Coconut source)
        return (RasterificOptions(size), t.__mappend__(reflectionY), adjusted)  #326 (line in Coconut source)


    @_coconut_tco  #328 (line in Coconut source)
    def __renderRTree__(self, options: RasterificOptions, tree: RTree) -> Image[PixelRGBA8]:  #328 (line in Coconut source)
        w, h = specToSize(100, options.size)  #329 (line in Coconut source)
        return _coconut_tail_call_of(renderDrawingAtDpi)(  #330 (line in Coconut source)
            max(1, round(w)), max(1, round(h)), _DPI, PixelRGBA8(0, 0, 0, 0), _drawn(Style(), tree))  #331 (line in Coconut source)


#: type B = Rasterific

    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #330 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #330 (line in Coconut source)

B = Rasterific  #336 (line in Coconut source)


# Files:


@_coconut_tco  #342 (line in Coconut source)
def renderRasterific(path: str, size: SizeSpec, d: QDiagram) -> IO[Unit]:  #342 (line in Coconut source)
    """
    renderRasterific :: TypeableFloat n => FilePath -> SizeSpec V2 n -> QDiagram Rasterific V2 n Any -> IO ()
    -- as a PNG, a TIFF, a BMP, or a JPEG, by what the file's name ends in, or
    --  a PNG otherwise. (There are no PDFs.)
    """  #347 (line in Coconut source)
    if takeExtension(path).lower() == ".pdf":  #348 (line in Coconut source)
        return _coconut_tail_call_of(ioError)(userError("renderRasterific: PDFs aren't supported"))  #349 (line in Coconut source)
    img = renderDia(Rasterific(), RasterificOptions(size), d)  #350 (line in Coconut source)
    _coconut_case_match_to_2 = takeExtension(path).lower()  #351 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #352 (line in Coconut source)
    if TYPE_CHECKING:  #352 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #352 (line in Coconut source)
    _coconut_case_match_check_2 = True  #352 (line in Coconut source)
    if _coconut_case_match_check_2:  #352 (line in Coconut source)
        _coconut_case_match_check_2 = False  #352 (line in Coconut source)
        if not _coconut_case_match_check_2:  #352 (line in Coconut source)
            if _coconut_case_match_to_2 == ".tif":  #352 (line in Coconut source)
                _coconut_case_match_check_2 = True  #352 (line in Coconut source)

        if not _coconut_case_match_check_2:  #352 (line in Coconut source)
            if _coconut_case_match_to_2 == ".tiff":  #352 (line in Coconut source)
                _coconut_case_match_check_2 = True  #352 (line in Coconut source)


    if _coconut_case_match_check_2 is True:  #352 (line in Coconut source)
        return _coconut_tail_call_of(writeTiff)(path, img)  #353 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #354 (line in Coconut source)
        if TYPE_CHECKING:  #354 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #354 (line in Coconut source)
        if _coconut_case_match_to_2 == ".bmp":  #354 (line in Coconut source)
            _coconut_case_match_check_2 = True  #354 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #354 (line in Coconut source)
            return _coconut_tail_call_of(writeBitmap)(path, img)  #355 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #356 (line in Coconut source)
        if TYPE_CHECKING:  #356 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #356 (line in Coconut source)
        _coconut_case_match_check_2 = True  #356 (line in Coconut source)
        if _coconut_case_match_check_2:  #356 (line in Coconut source)
            _coconut_case_match_check_2 = False  #356 (line in Coconut source)
            if not _coconut_case_match_check_2:  #356 (line in Coconut source)
                if _coconut_case_match_to_2 == ".jpg":  #356 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #356 (line in Coconut source)

            if not _coconut_case_match_check_2:  #356 (line in Coconut source)
                if _coconut_case_match_to_2 == ".jpeg":  #356 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #356 (line in Coconut source)


        if _coconut_case_match_check_2 is True:  #356 (line in Coconut source)
            return _coconut_tail_call_of(writeJpeg)(80, path, img)  #357 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #358 (line in Coconut source)
        return _coconut_tail_call_of(writePng)(path, img)  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderRasterific)  #342 (line in Coconut source)


@_coconut_tco  #362 (line in Coconut source)
def writeJpeg(quality: int, path: str, img: Image[PixelRGBA8]) -> IO[Unit]:  #362 (line in Coconut source)
    """
    writeJpeg :: Word8 -> FilePath -> Result Rasterific V2 n -> IO ()
    -- with a quality from 0 to 100. What's transparent is white, since JPEGs
    --  can't be. (In Haskell, it's black.)
    """  #367 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, encodeJpegAtQuality(quality, convertImage(PixelYCbCr8, _opaque(img))))  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeJpeg)  #362 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def _opaque(img: Image[PixelRGBA8]) -> Image[PixelRGB8]:  #371 (line in Coconut source)
    """An image on something white."""  #372 (line in Coconut source)
    width, height = img.imageWidth, img.imageHeight  #373 (line in Coconut source)
    white = PixelRGB8(255, 255, 255)  #374 (line in Coconut source)
    return _coconut_tail_call_of(renderDrawingAtDpi)(width, height, _DPI, white, drawImage(img, 0, V2(0, 0)))  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_opaque)  #371 (line in Coconut source)


@_coconut_tco  #378 (line in Coconut source)
def rasterRgb8(size: SizeSpec, d: QDiagram) -> Image[PixelRGB8]:  #378 (line in Coconut source)
    """
    rasterRgb8 :: TypeableFloat n => SizeSpec V2 n -> QDiagram Rasterific V2 n Any -> Image PixelRGB8
    -- on something white, if it isn't on anything else
    """  #382 (line in Coconut source)
    return _coconut_tail_call_of(_opaque)(renderDia(Rasterific(), RasterificOptions(size), d))  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rasterRgb8)  #378 (line in Coconut source)


@_coconut_tco  #386 (line in Coconut source)
def rasterGif(  #386 (line in Coconut source)
    size: SizeSpec, looping: GifLooping, options: PaletteOptions, frames: _coconut.typing.Iterable[(_coconut.typing.Tuple[QDiagram, GifDelay])]  #387 (line in Coconut source)
    ) -> Either[str, bytes]:  #388 (line in Coconut source)
    """
    rasterGif
        :: TypeableFloat n
        => SizeSpec V2 n -> GifLooping -> PaletteOptions -> [(QDiagram Rasterific V2 n Any, Int)]
        -> Either String ByteString
    -- an animation, from diagrams and how long each is shown
    """  #395 (line in Coconut source)

    def frame(d: QDiagram, delay: GifDelay) -> (_coconut.typing.Tuple[Image[T.Any], GifDelay, Image[T.Any]]):  #397 (line in Coconut source)
        img, palette = palettize(options, rasterRgb8(size, d))  #398 (line in Coconut source)
        return (palette, delay, img)  #399 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(frame, None, lambda: {"QDiagram": lambda: QDiagram, "GifDelay": lambda: GifDelay, "_coconut": lambda: _coconut, "Image": lambda: Image, "T": lambda: T})  #397 (line in Coconut source)


    return _coconut_tail_call_of(encodeGifImages)(looping, list(starmap(frame, frames)))  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rasterGif)  #386 (line in Coconut source)


@_coconut_tco  #404 (line in Coconut source)
def animatedGif(path: str, size: SizeSpec, looping: GifLooping, delay: GifDelay, ds: _coconut.typing.Iterable[QDiagram]) -> IO[Unit]:  #404 (line in Coconut source)
    """
    animatedGif
        :: TypeableFloat n
        => FilePath -> SizeSpec V2 n -> GifLooping -> GifDelay -> [QDiagram Rasterific V2 n Any] -> IO ()
    -- the frames of an animation come from Data.Active's simulate:
    --
    --     animatedGif("spin.gif", mkWidth(200), LoopingForever(), 4, simulate(25, spinning))
    """  #412 (line in Coconut source)
    _coconut_case_match_to_3 = rasterGif(size, looping, defaultPaletteOptions, ((d, delay) for d in ds))  #413 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #414 (line in Coconut source)
    if TYPE_CHECKING:  #414 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #414 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut_sentinel  #414 (line in Coconut source)
        contents = _coconut_sentinel  #414 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Right):  #414 (line in Coconut source)
        _coconut_match_temp_79 = _coconut_match_fields(_coconut_case_match_to_3, Right, 'Right', 1)  # type: _coconut_matched_fields  #414 (line in Coconut source)
        if _coconut_match_temp_79 is not None:  #414 (line in Coconut source)
            _coconut_match_set_name_contents = _coconut_match_temp_79[0]  #414 (line in Coconut source)
            _coconut_case_match_check_3 = True  #414 (line in Coconut source)
    if _coconut_case_match_check_3:  #414 (line in Coconut source)
        contents = _coconut_match_set_name_contents  #414 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #414 (line in Coconut source)
        return _coconut_tail_call_of(writeFile)(path, contents)  #415 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #416 (line in Coconut source)
        if TYPE_CHECKING:  #416 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #416 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_sentinel  #416 (line in Coconut source)
            e = _coconut_sentinel  #416 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Left):  #416 (line in Coconut source)
            _coconut_match_temp_80 = _coconut_match_fields(_coconut_case_match_to_3, Left, 'Left', 1)  # type: _coconut_matched_fields  #416 (line in Coconut source)
            if _coconut_match_temp_80 is not None:  #416 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_80[0]  #416 (line in Coconut source)
                _coconut_case_match_check_3 = True  #416 (line in Coconut source)
        if _coconut_case_match_check_3:  #416 (line in Coconut source)
            e = _coconut_match_set_name_e  #416 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #416 (line in Coconut source)
            return _coconut_tail_call_of(putStrLn)(e)  #417 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #413 (line in Coconut source)
        if TYPE_CHECKING:  #413 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #413 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #413 (line in Coconut source)
                _coconut.match_already_handled()  #413 (line in Coconut source)
            else:  #413 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #413 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #413 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(animatedGif)  #404 (line in Coconut source)


__all__ = [  #420 (line in Coconut source)
    "Rasterific",  #421 (line in Coconut source)
    "B",  #422 (line in Coconut source)
    "RasterificOptions",  #423 (line in Coconut source)
    "sizeSpec",  #424 (line in Coconut source)
    "renderRasterific",  #425 (line in Coconut source)
    "writeJpeg",  #426 (line in Coconut source)
    "GifDelay",  #427 (line in Coconut source)
    "GifLooping",  #428 (line in Coconut source)
    "LoopingNever",  #429 (line in Coconut source)
    "LoopingForever",  #430 (line in Coconut source)
    "LoopingRepeat",  #431 (line in Coconut source)
    "animatedGif",  #432 (line in Coconut source)
    "texterific",  #433 (line in Coconut source)
    "texterific_",  #434 (line in Coconut source)
    "PaletteOptions",  #435 (line in Coconut source)
    "defaultPaletteOptions",  #436 (line in Coconut source)
    "rasterGif",  #437 (line in Coconut source)
    "rasterRgb8"]  #438 (line in Coconut source)
