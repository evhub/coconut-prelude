#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9844bfb6

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Codec/Picture/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Picture: the JuicyPixels package, which reads and writes images.

    gradient = generateImage((x, y) => PixelRGB8(x, y, 128), 256, 256)

    @do
    async def main():
        await writePng("gradient.png", gradient)
        found = await readImage("photo.jpg")
        match found:
            case Left(problem):
                return putStrLn(problem)
            case Right(photo):
                return photo |> pixelMap$(px => 255 - px) .. convertImage$(Pixel8) |> writePng$("negative.png")

readImage reads PNG, JPEG, GIF, BMP, TGA, TIFF, and Radiance (HDR) files,
whichever of them it's given; there's also a function for each. An Image has
a pixelType, such as PixelRGB8, and convertImage changes it. encodePng, and
the others like it, take only images whose pixels their files can have, and
savePngImage, and the others like that, take any.

Everything is written in Python, so files with many megapixels take a while,
JPEG files the longest.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #26 (line in Coconut source)
    import typing as T  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    try:  #26 (line in Coconut source)
        T = _coconut.typing  #26 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #26 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #26 (line in Coconut source)

from prelude.base.io import IO  #28 (line in Coconut source)
from prelude.base.types import Either  #29 (line in Coconut source)
from prelude.base.types import Left  #29 (line in Coconut source)
from prelude.base.types import Right  #29 (line in Coconut source)
from prelude.base.types import Unit  #29 (line in Coconut source)
from prelude.Codec.Picture.Bitmap import decodeBitmap  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Codec.Picture.Bitmap import decodeBitmapWithPaletteAndMetadata  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Codec.Picture.Bitmap import encodeBitmap  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Codec.Picture.Bitmap import encodeDynamicBitmap  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Codec.Picture.Bitmap import writeBitmap  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Codec.Picture.Bitmap import writeDynamicBitmap  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Codec.Picture.ColorQuant import defaultPaletteOptions  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Codec.Picture.ColorQuant import MedianMeanCut  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Codec.Picture.ColorQuant import PaletteCreationMethod  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Codec.Picture.ColorQuant import PaletteOptions  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Codec.Picture.ColorQuant import palettize  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Codec.Picture.ColorQuant import Uniform  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Codec.Picture.Gif import decodeGif  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.Codec.Picture.Gif import decodeGifImages  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.Codec.Picture.Gif import decodeGifWithPaletteAndMetadata  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.Codec.Picture.Gif import encodeGifImage  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.Codec.Picture.Gif import encodeGifImages  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.Codec.Picture.Gif import encodeGifImageWithPalette  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.Codec.Picture.Gif import GifDelay  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.Codec.Picture.Gif import GifLooping  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.Codec.Picture.Gif import LoopingForever  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.Codec.Picture.Gif import LoopingNever  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.Codec.Picture.Gif import LoopingRepeat  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.Codec.Picture.Gif import writeGifImage  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.Codec.Picture.Gif import writeGifImages  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.Codec.Picture.Gif import writeGifImageWithPalette  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.Codec.Picture.HDR import decodeHDR  # NOQA (re-exported)  #62 (line in Coconut source)
from prelude.Codec.Picture.HDR import decodeHDRWithMetadata  # NOQA (re-exported)  #62 (line in Coconut source)
from prelude.Codec.Picture.HDR import encodeHDR  # NOQA (re-exported)  #62 (line in Coconut source)
from prelude.Codec.Picture.HDR import writeHDR  # NOQA (re-exported)  #62 (line in Coconut source)
from prelude.Codec.Picture.Jpg import decodeJpeg  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.Codec.Picture.Jpg import decodeJpegWithMetadata  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.Codec.Picture.Jpg import encodeJpeg  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.Codec.Picture.Jpg import encodeJpegAtQuality  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.Codec.Picture.Png import decodePng  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Codec.Picture.Png import decodePngWithPaletteAndMetadata  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Codec.Picture.Png import encodeDynamicPng  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Codec.Picture.Png import encodePalettedPng  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Codec.Picture.Png import encodePng  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Codec.Picture.Png import encodePngWithMetadata  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Codec.Picture.Png import writeDynamicPng  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Codec.Picture.Png import writePng  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Codec.Picture.Saving import imageToBitmap  #84 (line in Coconut source)
from prelude.Codec.Picture.Saving import imageToGif  #84 (line in Coconut source)
from prelude.Codec.Picture.Saving import imageToJpg  #84 (line in Coconut source)
from prelude.Codec.Picture.Saving import imageToPng  #84 (line in Coconut source)
from prelude.Codec.Picture.Saving import imageToRadiance  #84 (line in Coconut source)
from prelude.Codec.Picture.Saving import imageToTga  #84 (line in Coconut source)
from prelude.Codec.Picture.Saving import imageToTiff  #84 (line in Coconut source)
from prelude.Codec.Picture.Tga import decodeTga  # NOQA (re-exported)  #93 (line in Coconut source)
from prelude.Codec.Picture.Tga import decodeTgaWithPaletteAndMetadata  # NOQA (re-exported)  #93 (line in Coconut source)
from prelude.Codec.Picture.Tga import encodeTga  # NOQA (re-exported)  #93 (line in Coconut source)
from prelude.Codec.Picture.Tga import writeTga  # NOQA (re-exported)  #93 (line in Coconut source)
from prelude.Codec.Picture.Tiff import decodeTiff  # NOQA (re-exported)  #99 (line in Coconut source)
from prelude.Codec.Picture.Tiff import decodeTiffWithPaletteAndMetadata  # NOQA (re-exported)  #99 (line in Coconut source)
from prelude.Codec.Picture.Tiff import encodeTiff  # NOQA (re-exported)  #99 (line in Coconut source)
from prelude.Codec.Picture.Tiff import writeTiff  # NOQA (re-exported)  #99 (line in Coconut source)
from prelude.Codec.Picture.Types import colorMap  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import componentCount  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import convertImage  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import convertPixel  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import convertRGB16  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import convertRGB8  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import convertRGBA8  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import DynamicImage  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import dynamicMap  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import dynamicPixelMap  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import generateFoldImage  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import generateImage  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import Image  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import imageFrom  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import imageIPixels  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import imagePixels  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import mixWith  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import mixWithAlpha  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import Palette  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import PalettedImage  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import palettedToTrueColor  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import Pixel16  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import Pixel32  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import Pixel8  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import pixelAt  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelCMYK16  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelCMYK8  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelF  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import pixelMap  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import pixelOpacity  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGB16  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGB8  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGBA16  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGBA8  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGBF  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import pixels  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelYA16  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelYA8  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelYCbCr8  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import readPixel  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import writePixel  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import TrueColorImage  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Types import withImage  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Metadatas  #150 (line in Coconut source)
from prelude.Control.Exception import try_  #151 (line in Coconut source)
from prelude.Data.ByteString import readFile  #152 (line in Coconut source)
from prelude.Data.ByteString import writeFile  #152 (line in Coconut source)


def _true_color(decoder: _coconut.typing.Callable[[bytes], Either[str, (_coconut.typing.Tuple[Image[T.Any], Metadatas])]]) -> _coconut.typing.Callable[[bytes], Either[str, (_coconut.typing.Tuple[PalettedImage, Metadatas])]]:  #155 (line in Coconut source)
    return lambda contents: decoder(contents).__fmap__(lambda found: (TrueColorImage(found[0]), found[1]))  #156 (line in Coconut source)


# (a TGA file has nothing that says it is one, so it has to be last)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_true_color)  #155 (line in Coconut source)


_DECODERS: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Callable[[bytes], Either[str, (_coconut.typing.Tuple[PalettedImage, Metadatas])]]])] = [  #160 (line in Coconut source)
    ("Jpeg", _true_color(decodeJpegWithMetadata)),  #161 (line in Coconut source)
    ("PNG", decodePngWithPaletteAndMetadata),  #162 (line in Coconut source)
    ("Bitmap", decodeBitmapWithPaletteAndMetadata),  #163 (line in Coconut source)
    ("GIF", decodeGifWithPaletteAndMetadata),  #164 (line in Coconut source)
    ("HDR", _true_color(decodeHDRWithMetadata)),  #165 (line in Coconut source)
    ("Tiff", decodeTiffWithPaletteAndMetadata),  #166 (line in Coconut source)
    ("TGA", decodeTgaWithPaletteAndMetadata)]  #167 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #160 (line in Coconut source)


# Any image:


@_coconut_tco  #174 (line in Coconut source)
def decodeImage(contents: bytes) -> Either[str, Image[T.Any]]:  #174 (line in Coconut source)
    """
    decodeImage :: ByteString -> Either String DynamicImage
    -- a file of any of the formats, or why it isn't one of each
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(decodeImageWithMetadata(contents).__fmap__)(_coconut.operator.itemgetter((0)))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeImage)  #174 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def decodeImageWithMetadata(contents: bytes) -> Either[str, (_coconut.typing.Tuple[Image[T.Any], Metadatas])]:  #182 (line in Coconut source)
    """
    decodeImageWithMetadata :: ByteString -> Either String (DynamicImage, Metadatas)
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(decodeImageWithPaletteAndMetadata(contents).__fmap__)(lambda found: (palettedToTrueColor(found[0]), found[1]))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeImageWithMetadata)  #182 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def decodeImageWithPaletteAndMetadata(  #189 (line in Coconut source)
    contents: bytes, _tried: int=0, _problems: str="Cannot load file\n"  #190 (line in Coconut source)
    ) -> Either[str, (_coconut.typing.Tuple[PalettedImage, Metadatas])]:  #191 (line in Coconut source)
    """
    decodeImageWithPaletteAndMetadata :: ByteString -> Either String (PalettedImage, Metadatas)
    """  #194 (line in Coconut source)
    while True:  #189 (line in Coconut source)
        if _tried == len(_DECODERS):  #195 (line in Coconut source)
            return _coconut_tail_call_of(Left)(_problems)  #196 (line in Coconut source)
        name, decoder = _DECODERS[_tried]  #197 (line in Coconut source)
        _coconut_case_match_to_0 = decoder(contents)  #198 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #199 (line in Coconut source)
        if TYPE_CHECKING:  #199 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #199 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut_sentinel  #199 (line in Coconut source)
            problem = _coconut_sentinel  #199 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #199 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #199 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #199 (line in Coconut source)
                _coconut_match_set_name_problem = _coconut_match_temp_0[0]  #199 (line in Coconut source)
                _coconut_case_match_check_0 = True  #199 (line in Coconut source)
        if _coconut_case_match_check_0:  #199 (line in Coconut source)
            problem = _coconut_match_set_name_problem  #199 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #199 (line in Coconut source)
            try:  #200 (line in Coconut source)
                _coconut_tre_check_0 = decodeImageWithPaletteAndMetadata is _coconut_recursive_func_0  #200 (line in Coconut source)
            except _coconut.NameError:  #200 (line in Coconut source)
                _coconut_tre_check_0 = False  #200 (line in Coconut source)
            if _coconut_tre_check_0:  #200 (line in Coconut source)
                (contents, _tried, _problems,) = (contents, _tried + 1, f"{_problems}{name} {problem}\n",)  #200 (line in Coconut source)
                continue  #200 (line in Coconut source)
            else:  #200 (line in Coconut source)
                return _coconut_tail_call_of(decodeImageWithPaletteAndMetadata)(contents, _tried + 1, f"{_problems}{name} {problem}\n")  #200 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #201 (line in Coconut source)
            if TYPE_CHECKING:  #201 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #201 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_sentinel  #201 (line in Coconut source)
                found = _coconut_sentinel  #201 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Right):  #201 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_case_match_to_0  #201 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #201 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #201 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #201 (line in Coconut source)
            if _coconut_case_match_check_0:  #201 (line in Coconut source)
                found = _coconut_match_set_name_found  #201 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #201 (line in Coconut source)
                return found  #202 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #198 (line in Coconut source)
            if TYPE_CHECKING:  #198 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #198 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #198 (line in Coconut source)
                    _coconut.match_already_handled()  #198 (line in Coconut source)
                else:  #198 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #198 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #198 (line in Coconut source)
        return None  #189 (line in Coconut source)
_coconut_recursive_func_0 = decodeImageWithPaletteAndMetadata  #189 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeImageWithPaletteAndMetadata)  #189 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #205 (line in Coconut source)

@_coconut_tco  #205 (line in Coconut source)
def _reading(decoder: _coconut.typing.Callable[[bytes], Either[str, _coconut_typevar_A_0]], path: str) -> IO[Either[str, _coconut_typevar_A_0]]:  #205 (line in Coconut source)
    """What's in a file, or why it can't be read."""  #206 (line in Coconut source)

    @_coconut_tco  #208 (line in Coconut source)
    def decoded(contents: Either[T.Any, bytes]) -> Either[str, _coconut_typevar_A_0]:  #208 (line in Coconut source)
        _coconut_case_match_to_1 = contents  #209 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #210 (line in Coconut source)
        if TYPE_CHECKING:  #210 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #210 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #210 (line in Coconut source)
            err = _coconut_sentinel  #210 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left):  #210 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #210 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #210 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_2[0]  #210 (line in Coconut source)
                _coconut_case_match_check_1 = True  #210 (line in Coconut source)
        if _coconut_case_match_check_1:  #210 (line in Coconut source)
            err = _coconut_match_set_name_err  #210 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #210 (line in Coconut source)
            return _coconut_tail_call_of(Left)(str(err))  #211 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #212 (line in Coconut source)
            if TYPE_CHECKING:  #212 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #212 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_sentinel  #212 (line in Coconut source)
                found = _coconut_sentinel  #212 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Right):  #212 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #212 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #212 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_3[0]  #212 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #212 (line in Coconut source)
            if _coconut_case_match_check_1:  #212 (line in Coconut source)
                found = _coconut_match_set_name_found  #212 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #212 (line in Coconut source)
                return _coconut_tail_call_of(decoder)(found)  #213 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #209 (line in Coconut source)
            if TYPE_CHECKING:  #209 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #209 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #209 (line in Coconut source)
                    _coconut.match_already_handled()  #209 (line in Coconut source)
                else:  #209 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #209 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #209 (line in Coconut source)
                try: assert not _coconut.isinstance(contents, (_coconut.unhandled_data_type(Left, 1)[0] or Left, _coconut.unhandled_data_type(Right, 1)[0] or Right))  #209 (line in Coconut source)
                finally: pass  #209 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(decoded, None, lambda: {"Either": lambda: Either, "T": lambda: T, "bytes": lambda: bytes, "str": lambda: str, "_coconut_typevar_A_0": lambda: _coconut_typevar_A_0})  #208 (line in Coconut source)


    return _coconut_tail_call_of(try_(readFile(path), OSError).__fmap__)(decoded)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reading)  #205 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def readImage(path: str) -> IO[Either[str, Image[T.Any]]]:  #218 (line in Coconut source)
    """
    readImage :: FilePath -> IO (Either String DynamicImage)
    -- a file of any of the formats
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(decodeImage, path)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readImage)  #218 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def readImageWithMetadata(path: str) -> IO[Either[str, (_coconut.typing.Tuple[Image[T.Any], Metadatas])]]:  #226 (line in Coconut source)
    """
    readImageWithMetadata :: FilePath -> IO (Either String (DynamicImage, Metadatas))
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(decodeImageWithMetadata, path)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readImageWithMetadata)  #226 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def readBitmap(path: str) -> IO[Either[str, Image[T.Any]]]:  #233 (line in Coconut source)
    """
    readBitmap :: FilePath -> IO (Either String DynamicImage)
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(decodeBitmap, path)  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readBitmap)  #233 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def readGif(path: str) -> IO[Either[str, Image[T.Any]]]:  #240 (line in Coconut source)
    """
    readGif :: FilePath -> IO (Either String DynamicImage)
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(decodeGif, path)  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readGif)  #240 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def readGifImages(path: str) -> IO[Either[str, T.List[Image[T.Any]]]]:  #247 (line in Coconut source)
    """
    readGifImages :: FilePath -> IO (Either String [DynamicImage])
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(decodeGifImages, path)  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readGifImages)  #247 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def readHDR(path: str) -> IO[Either[str, Image[T.Any]]]:  #254 (line in Coconut source)
    """
    readHDR :: FilePath -> IO (Either String DynamicImage)
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(decodeHDR, path)  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readHDR)  #254 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def readJpeg(path: str) -> IO[Either[str, Image[T.Any]]]:  #261 (line in Coconut source)
    """
    readJpeg :: FilePath -> IO (Either String DynamicImage)
    """  #264 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(decodeJpeg, path)  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readJpeg)  #261 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def readPng(path: str) -> IO[Either[str, Image[T.Any]]]:  #268 (line in Coconut source)
    """
    readPng :: FilePath -> IO (Either String DynamicImage)
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(decodePng, path)  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readPng)  #268 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def readTGA(path: str) -> IO[Either[str, Image[T.Any]]]:  #275 (line in Coconut source)
    """
    readTGA :: FilePath -> IO (Either String DynamicImage)
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(decodeTga, path)  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTGA)  #275 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def readTiff(path: str) -> IO[Either[str, Image[T.Any]]]:  #282 (line in Coconut source)
    """
    readTiff :: FilePath -> IO (Either String DynamicImage)
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(decodeTiff, path)  #286 (line in Coconut source)


# Saving images with any pixels:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTiff)  #282 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def saveJpgImage(quality: int, path: str, img: Image[T.Any]) -> IO[Unit]:  #292 (line in Coconut source)
    """
    saveJpgImage :: Int -> FilePath -> DynamicImage -> IO ()
    -- at a quality up to 100
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, imageToJpg(quality, img))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(saveJpgImage)  #292 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def saveGifImage(path: str, img: Image[T.Any]) -> Either[str, IO[Unit]]:  #300 (line in Coconut source)
    """
    saveGifImage :: FilePath -> DynamicImage -> Either String (IO ())
    """  #303 (line in Coconut source)
    return _coconut_tail_call_of(imageToGif(img).__fmap__)(_coconut_partial(writeFile, path))  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(saveGifImage)  #300 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def saveBmpImage(path: str, img: Image[T.Any]) -> IO[Unit]:  #307 (line in Coconut source)
    """
    saveBmpImage :: FilePath -> DynamicImage -> IO ()
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, imageToBitmap(img))  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(saveBmpImage)  #307 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def savePngImage(path: str, img: Image[T.Any]) -> IO[Unit]:  #314 (line in Coconut source)
    """
    savePngImage :: FilePath -> DynamicImage -> IO ()
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, imageToPng(img))  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(savePngImage)  #314 (line in Coconut source)


@_coconut_tco  #321 (line in Coconut source)
def saveRadianceImage(path: str, img: Image[T.Any]) -> IO[Unit]:  #321 (line in Coconut source)
    """
    saveRadianceImage :: FilePath -> DynamicImage -> IO ()
    """  #324 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, imageToRadiance(img))  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(saveRadianceImage)  #321 (line in Coconut source)


@_coconut_tco  #328 (line in Coconut source)
def saveTgaImage(path: str, img: Image[T.Any]) -> IO[Unit]:  #328 (line in Coconut source)
    """
    saveTgaImage :: FilePath -> DynamicImage -> IO ()
    """  #331 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, imageToTga(img))  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(saveTgaImage)  #328 (line in Coconut source)


@_coconut_tco  #335 (line in Coconut source)
def saveTiffImage(path: str, img: Image[T.Any]) -> IO[Unit]:  #335 (line in Coconut source)
    """
    saveTiffImage :: FilePath -> DynamicImage -> IO ()
    """  #338 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, imageToTiff(img))  #339 (line in Coconut source)


# GIFs with fewer colors than their images:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(saveTiffImage)  #335 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def encodeColorReducedGifImage(img: Image[PixelRGB8]) -> Either[str, bytes]:  #345 (line in Coconut source)
    """
    encodeColorReducedGifImage :: Image PixelRGB8 -> Either String ByteString
    """  #348 (line in Coconut source)
    return _coconut_tail_call_of(encodeGifImageWithPalette)(*palettize(defaultPaletteOptions, img))  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeColorReducedGifImage)  #345 (line in Coconut source)


@_coconut_tco  #352 (line in Coconut source)
def writeColorReducedGifImage(path: str, img: Image[PixelRGB8]) -> Either[str, IO[Unit]]:  #352 (line in Coconut source)
    """
    writeColorReducedGifImage :: FilePath -> Image PixelRGB8 -> Either String (IO ())
    """  #355 (line in Coconut source)
    return _coconut_tail_call_of(encodeColorReducedGifImage(img).__fmap__)(_coconut_partial(writeFile, path))  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeColorReducedGifImage)  #352 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def encodeGifAnimation(delay: int, looping: GifLooping, images: _coconut.typing.Sequence[Image[PixelRGB8]]) -> Either[str, bytes]:  #359 (line in Coconut source)
    """
    encodeGifAnimation :: GifDelay -> GifLooping -> [Image PixelRGB8] -> Either String ByteString
    -- each for delay hundredths of a second
    """  #363 (line in Coconut source)
    drawn = [palettize(defaultPaletteOptions, img) for img in images]  #364 (line in Coconut source)
    return _coconut_tail_call_of(encodeGifImages)(looping, [(palette, delay, indices) for indices, palette in drawn])  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeGifAnimation)  #359 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def writeGifAnimation(  #368 (line in Coconut source)
    path: str, delay: int, looping: GifLooping, images: _coconut.typing.Sequence[Image[PixelRGB8]]  #369 (line in Coconut source)
    ) -> Either[str, IO[Unit]]:  #370 (line in Coconut source)
    """
    writeGifAnimation :: FilePath -> GifDelay -> GifLooping -> [Image PixelRGB8] -> Either String (IO ())
    """  #373 (line in Coconut source)
    return _coconut_tail_call_of(encodeGifAnimation(delay, looping, images).__fmap__)(_coconut_partial(writeFile, path))  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeGifAnimation)  #368 (line in Coconut source)


__all__ = [  #377 (line in Coconut source)
    "readImage",  #378 (line in Coconut source)
    "readImageWithMetadata",  #379 (line in Coconut source)
    "decodeImage",  #380 (line in Coconut source)
    "decodeImageWithMetadata",  #381 (line in Coconut source)
    "decodeImageWithPaletteAndMetadata",  #382 (line in Coconut source)
    "pixelMap",  #383 (line in Coconut source)
    "dynamicMap",  #384 (line in Coconut source)
    "dynamicPixelMap",  #385 (line in Coconut source)
    "generateImage",  #386 (line in Coconut source)
    "generateFoldImage",  #387 (line in Coconut source)
    "withImage",  #388 (line in Coconut source)
    "palettedToTrueColor",  #389 (line in Coconut source)
    "convertRGB8",  #390 (line in Coconut source)
    "convertRGB16",  #391 (line in Coconut source)
    "convertRGBA8",  #392 (line in Coconut source)
    "imagePixels",  #393 (line in Coconut source)
    "imageIPixels",  #394 (line in Coconut source)
    "saveBmpImage",  #395 (line in Coconut source)
    "saveJpgImage",  #396 (line in Coconut source)
    "saveGifImage",  #397 (line in Coconut source)
    "savePngImage",  #398 (line in Coconut source)
    "saveTiffImage",  #399 (line in Coconut source)
    "saveRadianceImage",  #400 (line in Coconut source)
    "saveTgaImage",  #401 (line in Coconut source)
    "writeBitmap",  #402 (line in Coconut source)
    "encodeBitmap",  #403 (line in Coconut source)
    "readBitmap",  #404 (line in Coconut source)
    "decodeBitmap",  #405 (line in Coconut source)
    "encodeDynamicBitmap",  #406 (line in Coconut source)
    "writeDynamicBitmap",  #407 (line in Coconut source)
    "readGif",  #408 (line in Coconut source)
    "readGifImages",  #409 (line in Coconut source)
    "decodeGif",  #410 (line in Coconut source)
    "decodeGifImages",  #411 (line in Coconut source)
    "encodeGifImage",  #412 (line in Coconut source)
    "writeGifImage",  #413 (line in Coconut source)
    "encodeGifImageWithPalette",  #414 (line in Coconut source)
    "writeGifImageWithPalette",  #415 (line in Coconut source)
    "encodeColorReducedGifImage",  #416 (line in Coconut source)
    "writeColorReducedGifImage",  #417 (line in Coconut source)
    "encodeGifImages",  #418 (line in Coconut source)
    "writeGifImages",  #419 (line in Coconut source)
    "GifDelay",  #420 (line in Coconut source)
    "GifLooping",  #421 (line in Coconut source)
    "LoopingNever",  #422 (line in Coconut source)
    "LoopingForever",  #423 (line in Coconut source)
    "LoopingRepeat",  #424 (line in Coconut source)
    "encodeGifAnimation",  #425 (line in Coconut source)
    "writeGifAnimation",  #426 (line in Coconut source)
    "readJpeg",  #427 (line in Coconut source)
    "decodeJpeg",  #428 (line in Coconut source)
    "encodeJpeg",  #429 (line in Coconut source)
    "encodeJpegAtQuality",  #430 (line in Coconut source)
    "readPng",  #431 (line in Coconut source)
    "decodePng",  #432 (line in Coconut source)
    "encodePng",  #433 (line in Coconut source)
    "encodePngWithMetadata",  #434 (line in Coconut source)
    "writePng",  #435 (line in Coconut source)
    "encodePalettedPng",  #436 (line in Coconut source)
    "encodeDynamicPng",  #437 (line in Coconut source)
    "writeDynamicPng",  #438 (line in Coconut source)
    "readTGA",  #439 (line in Coconut source)
    "decodeTga",  #440 (line in Coconut source)
    "encodeTga",  #441 (line in Coconut source)
    "writeTga",  #442 (line in Coconut source)
    "readTiff",  #443 (line in Coconut source)
    "decodeTiff",  #444 (line in Coconut source)
    "encodeTiff",  #445 (line in Coconut source)
    "writeTiff",  #446 (line in Coconut source)
    "readHDR",  #447 (line in Coconut source)
    "decodeHDR",  #448 (line in Coconut source)
    "encodeHDR",  #449 (line in Coconut source)
    "writeHDR",  #450 (line in Coconut source)
    "PaletteCreationMethod",  #451 (line in Coconut source)
    "MedianMeanCut",  #452 (line in Coconut source)
    "Uniform",  #453 (line in Coconut source)
    "PaletteOptions",  #454 (line in Coconut source)
    "defaultPaletteOptions",  #455 (line in Coconut source)
    "palettize",  #456 (line in Coconut source)
    "Image",  #457 (line in Coconut source)
    "DynamicImage",  #458 (line in Coconut source)
    "Palette",  #459 (line in Coconut source)
    "pixelAt",  #460 (line in Coconut source)
    "pixels",  #461 (line in Coconut source)
    "imageFrom",  #462 (line in Coconut source)
    "convertImage",  #463 (line in Coconut source)
    "convertPixel",  #464 (line in Coconut source)
    "componentCount",  #465 (line in Coconut source)
    "colorMap",  #466 (line in Coconut source)
    "mixWith",  #467 (line in Coconut source)
    "mixWithAlpha",  #468 (line in Coconut source)
    "pixelOpacity",  #469 (line in Coconut source)
    "readPixel",  #470 (line in Coconut source)
    "writePixel",  #471 (line in Coconut source)
    "Pixel8",  #472 (line in Coconut source)
    "Pixel16",  #473 (line in Coconut source)
    "Pixel32",  #474 (line in Coconut source)
    "PixelF",  #475 (line in Coconut source)
    "PixelYA8",  #476 (line in Coconut source)
    "PixelYA16",  #477 (line in Coconut source)
    "PixelRGB8",  #478 (line in Coconut source)
    "PixelRGB16",  #479 (line in Coconut source)
    "PixelRGBF",  #480 (line in Coconut source)
    "PixelRGBA8",  #481 (line in Coconut source)
    "PixelRGBA16",  #482 (line in Coconut source)
    "PixelYCbCr8",  #483 (line in Coconut source)
    "PixelCMYK8",  #484 (line in Coconut source)
    "PixelCMYK16"]  #485 (line in Coconut source)
