#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdfd04599

# Compiled with Coconut version 3.4.0-post_dev75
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



if TYPE_CHECKING:  #26 (line in Coconut source)
    import typing as T  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    try:  #26 (line in Coconut source)
        T = _coconut.typing  #26 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #26 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #26 (line in Coconut source)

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


def _true_color(  #155 (line in Coconut source)
    decoder: _coconut.typing.Callable[[bytes], Either[str, (_coconut.typing.Tuple[Image[T.Any], Metadatas])]]) -> _coconut.typing.Callable[[bytes], Either[str, (_coconut.typing.Tuple[PalettedImage, Metadatas])]]:  #156 (line in Coconut source)
    return lambda contents: decoder(contents).__fmap__(lambda found: (TrueColorImage(found[0]), found[1]))  #158 (line in Coconut source)


# (a TGA file has nothing that says it is one, so it has to be last)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_true_color)  #155 (line in Coconut source)


_DECODERS: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Callable[[bytes], Either[str, (_coconut.typing.Tuple[PalettedImage, Metadatas])]]])] = [  #162 (line in Coconut source)
    ("Jpeg", _true_color(decodeJpegWithMetadata)),  #163 (line in Coconut source)
    ("PNG", decodePngWithPaletteAndMetadata),  #164 (line in Coconut source)
    ("Bitmap", decodeBitmapWithPaletteAndMetadata),  #165 (line in Coconut source)
    ("GIF", decodeGifWithPaletteAndMetadata),  #166 (line in Coconut source)
    ("HDR", _true_color(decodeHDRWithMetadata)),  #167 (line in Coconut source)
    ("Tiff", decodeTiffWithPaletteAndMetadata),  #168 (line in Coconut source)
    ("TGA", decodeTgaWithPaletteAndMetadata)]  #169 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #162 (line in Coconut source)


# Any image:


@_coconut_tco  #176 (line in Coconut source)
def decodeImage(contents: bytes) -> Either[str, Image[T.Any]]:  #176 (line in Coconut source)
    """
    decodeImage :: ByteString -> Either String DynamicImage
    -- a file of any of the formats, or why it isn't one of each
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(decodeImageWithMetadata(contents).__fmap__)(_coconut.operator.itemgetter((0)))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeImage)  #176 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def decodeImageWithMetadata(contents: bytes) -> Either[str, (_coconut.typing.Tuple[Image[T.Any], Metadatas])]:  #184 (line in Coconut source)
    """
    decodeImageWithMetadata :: ByteString -> Either String (DynamicImage, Metadatas)
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(decodeImageWithPaletteAndMetadata(contents).__fmap__)(  #188 (line in Coconut source)
        lambda found: (palettedToTrueColor(found[0]), found[1]))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeImageWithMetadata)  #184 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def decodeImageWithPaletteAndMetadata(  #193 (line in Coconut source)
    contents: bytes,  #194 (line in Coconut source)
    _tried: int=0,  #195 (line in Coconut source)
    _problems: str="Cannot load file\n"  #196 (line in Coconut source)
    ) -> Either[str, (_coconut.typing.Tuple[PalettedImage, Metadatas])]:  #197 (line in Coconut source)
    """
    decodeImageWithPaletteAndMetadata :: ByteString -> Either String (PalettedImage, Metadatas)
    """  #200 (line in Coconut source)
    while True:  #193 (line in Coconut source)
        if _tried == len(_DECODERS):  #201 (line in Coconut source)
            return _coconut_tail_call_of(Left)(_problems)  #202 (line in Coconut source)
        name, decoder = _DECODERS[_tried]  #203 (line in Coconut source)
        _coconut_case_match_to_0 = decoder(contents)  #204 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #205 (line in Coconut source)
        if TYPE_CHECKING:  #205 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #205 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut_sentinel  #205 (line in Coconut source)
            problem = _coconut_sentinel  #205 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #205 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #205 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #205 (line in Coconut source)
                _coconut_match_set_name_problem = _coconut_match_temp_0[0]  #205 (line in Coconut source)
                _coconut_case_match_check_0 = True  #205 (line in Coconut source)
        if _coconut_case_match_check_0:  #205 (line in Coconut source)
            problem = _coconut_match_set_name_problem  #205 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #205 (line in Coconut source)
            try:  #206 (line in Coconut source)
                _coconut_tre_check_0 = decodeImageWithPaletteAndMetadata is _coconut_recursive_func_0  #206 (line in Coconut source)
            except _coconut.NameError:  #206 (line in Coconut source)
                _coconut_tre_check_0 = False  #206 (line in Coconut source)
            if _coconut_tre_check_0:  #206 (line in Coconut source)
                (contents, _tried, _problems,) = (  #206 (line in Coconut source)
                    contents, _tried + 1, f"{_problems}{name} {problem}\n",)  #207 (line in Coconut source)
                continue  #206 (line in Coconut source)
            else:  #206 (line in Coconut source)
                return _coconut_tail_call_of(decodeImageWithPaletteAndMetadata)(  #206 (line in Coconut source)
                    contents, _tried + 1, f"{_problems}{name} {problem}\n")  #207 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #209 (line in Coconut source)
            if TYPE_CHECKING:  #209 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #209 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_sentinel  #209 (line in Coconut source)
                found = _coconut_sentinel  #209 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Right):  #209 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_case_match_to_0  #209 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #209 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #209 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #209 (line in Coconut source)
            if _coconut_case_match_check_0:  #209 (line in Coconut source)
                found = _coconut_match_set_name_found  #209 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #209 (line in Coconut source)
                return found  #210 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #204 (line in Coconut source)
            if TYPE_CHECKING:  #204 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #204 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #204 (line in Coconut source)
                    _coconut.match_already_handled()  #204 (line in Coconut source)
                else:  #204 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #204 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #204 (line in Coconut source)
        return None  #193 (line in Coconut source)
_coconut_recursive_func_0 = decodeImageWithPaletteAndMetadata  #193 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeImageWithPaletteAndMetadata)  #193 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #213 (line in Coconut source)

@_coconut_tco  #214 (line in Coconut source)
def _reading(decoder: _coconut.typing.Callable[[bytes], Either[str, _coconut_typevar_A_0]], path: str) -> IO[Either[str, _coconut_typevar_A_0]]:  #213 (line in Coconut source)
    """What's in a file, or why it can't be read."""  #214 (line in Coconut source)

    @_coconut_tco  #216 (line in Coconut source)
    def decoded(contents: Either[T.Any, bytes]) -> Either[str, _coconut_typevar_A_0]:  #216 (line in Coconut source)
        _coconut_case_match_to_1 = contents  #217 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #218 (line in Coconut source)
        if TYPE_CHECKING:  #218 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #218 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #218 (line in Coconut source)
            err = _coconut_sentinel  #218 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left):  #218 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #218 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #218 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_2[0]  #218 (line in Coconut source)
                _coconut_case_match_check_1 = True  #218 (line in Coconut source)
        if _coconut_case_match_check_1:  #218 (line in Coconut source)
            err = _coconut_match_set_name_err  #218 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #218 (line in Coconut source)
            return _coconut_tail_call_of(Left)(str(err))  #219 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #220 (line in Coconut source)
            if TYPE_CHECKING:  #220 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #220 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_sentinel  #220 (line in Coconut source)
                found = _coconut_sentinel  #220 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Right):  #220 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #220 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #220 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_3[0]  #220 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #220 (line in Coconut source)
            if _coconut_case_match_check_1:  #220 (line in Coconut source)
                found = _coconut_match_set_name_found  #220 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #220 (line in Coconut source)
                return _coconut_tail_call_of(decoder)(found)  #221 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #217 (line in Coconut source)
            if TYPE_CHECKING:  #217 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #217 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #217 (line in Coconut source)
                    _coconut.match_already_handled()  #217 (line in Coconut source)
                else:  #217 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #217 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #217 (line in Coconut source)
                try: assert not _coconut.isinstance(contents, (_coconut.unhandled_data_type(Left, 1)[0] or Left, _coconut.unhandled_data_type(Right, 1)[0] or Right))  #217 (line in Coconut source)
                finally: pass  #217 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(decoded, None, lambda: {"Either": lambda: Either, "T": lambda: T, "bytes": lambda: bytes, "str": lambda: str, "_coconut_typevar_A_0": lambda: _coconut_typevar_A_0})  #216 (line in Coconut source)


    return _coconut_tail_call_of(try_(readFile(path), OSError).__fmap__)(decoded)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reading)  #213 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def readImage(path: str) -> IO[Either[str, Image[T.Any]]]:  #226 (line in Coconut source)
    """
    readImage :: FilePath -> IO (Either String DynamicImage)
    -- a file of any of the formats
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(decodeImage, path)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readImage)  #226 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def readImageWithMetadata(path: str) -> IO[Either[str, (_coconut.typing.Tuple[Image[T.Any], Metadatas])]]:  #234 (line in Coconut source)
    """
    readImageWithMetadata :: FilePath -> IO (Either String (DynamicImage, Metadatas))
    """  #237 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(decodeImageWithMetadata, path)  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readImageWithMetadata)  #234 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def readBitmap(path: str) -> IO[Either[str, Image[T.Any]]]:  #241 (line in Coconut source)
    """
    readBitmap :: FilePath -> IO (Either String DynamicImage)
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(decodeBitmap, path)  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readBitmap)  #241 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def readGif(path: str) -> IO[Either[str, Image[T.Any]]]:  #248 (line in Coconut source)
    """
    readGif :: FilePath -> IO (Either String DynamicImage)
    """  #251 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(decodeGif, path)  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readGif)  #248 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def readGifImages(path: str) -> IO[Either[str, T.List[Image[T.Any]]]]:  #255 (line in Coconut source)
    """
    readGifImages :: FilePath -> IO (Either String [DynamicImage])
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(decodeGifImages, path)  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readGifImages)  #255 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def readHDR(path: str) -> IO[Either[str, Image[T.Any]]]:  #262 (line in Coconut source)
    """
    readHDR :: FilePath -> IO (Either String DynamicImage)
    """  #265 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(decodeHDR, path)  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readHDR)  #262 (line in Coconut source)


@_coconut_tco  #269 (line in Coconut source)
def readJpeg(path: str) -> IO[Either[str, Image[T.Any]]]:  #269 (line in Coconut source)
    """
    readJpeg :: FilePath -> IO (Either String DynamicImage)
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(decodeJpeg, path)  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readJpeg)  #269 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def readPng(path: str) -> IO[Either[str, Image[T.Any]]]:  #276 (line in Coconut source)
    """
    readPng :: FilePath -> IO (Either String DynamicImage)
    """  #279 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(decodePng, path)  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readPng)  #276 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def readTGA(path: str) -> IO[Either[str, Image[T.Any]]]:  #283 (line in Coconut source)
    """
    readTGA :: FilePath -> IO (Either String DynamicImage)
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(decodeTga, path)  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTGA)  #283 (line in Coconut source)


@_coconut_tco  #290 (line in Coconut source)
def readTiff(path: str) -> IO[Either[str, Image[T.Any]]]:  #290 (line in Coconut source)
    """
    readTiff :: FilePath -> IO (Either String DynamicImage)
    """  #293 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(decodeTiff, path)  #294 (line in Coconut source)


# Saving images with any pixels:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTiff)  #290 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def saveJpgImage(quality: int, path: str, img: Image[T.Any]) -> IO[Unit]:  #300 (line in Coconut source)
    """
    saveJpgImage :: Int -> FilePath -> DynamicImage -> IO ()
    -- at a quality up to 100
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, imageToJpg(quality, img))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(saveJpgImage)  #300 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def saveGifImage(path: str, img: Image[T.Any]) -> Either[str, IO[Unit]]:  #308 (line in Coconut source)
    """
    saveGifImage :: FilePath -> DynamicImage -> Either String (IO ())
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of(imageToGif(img).__fmap__)(_coconut_partial(writeFile, path))  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(saveGifImage)  #308 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def saveBmpImage(path: str, img: Image[T.Any]) -> IO[Unit]:  #315 (line in Coconut source)
    """
    saveBmpImage :: FilePath -> DynamicImage -> IO ()
    """  #318 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, imageToBitmap(img))  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(saveBmpImage)  #315 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def savePngImage(path: str, img: Image[T.Any]) -> IO[Unit]:  #322 (line in Coconut source)
    """
    savePngImage :: FilePath -> DynamicImage -> IO ()
    """  #325 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, imageToPng(img))  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(savePngImage)  #322 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def saveRadianceImage(path: str, img: Image[T.Any]) -> IO[Unit]:  #329 (line in Coconut source)
    """
    saveRadianceImage :: FilePath -> DynamicImage -> IO ()
    """  #332 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, imageToRadiance(img))  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(saveRadianceImage)  #329 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def saveTgaImage(path: str, img: Image[T.Any]) -> IO[Unit]:  #336 (line in Coconut source)
    """
    saveTgaImage :: FilePath -> DynamicImage -> IO ()
    """  #339 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, imageToTga(img))  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(saveTgaImage)  #336 (line in Coconut source)


@_coconut_tco  #343 (line in Coconut source)
def saveTiffImage(path: str, img: Image[T.Any]) -> IO[Unit]:  #343 (line in Coconut source)
    """
    saveTiffImage :: FilePath -> DynamicImage -> IO ()
    """  #346 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, imageToTiff(img))  #347 (line in Coconut source)


# GIFs with fewer colors than their images:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(saveTiffImage)  #343 (line in Coconut source)


@_coconut_tco  #353 (line in Coconut source)
def encodeColorReducedGifImage(img: Image[PixelRGB8]) -> Either[str, bytes]:  #353 (line in Coconut source)
    """
    encodeColorReducedGifImage :: Image PixelRGB8 -> Either String ByteString
    """  #356 (line in Coconut source)
    return _coconut_tail_call_of(encodeGifImageWithPalette)(*palettize(defaultPaletteOptions, img))  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeColorReducedGifImage)  #353 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def writeColorReducedGifImage(  #360 (line in Coconut source)
    path: str,  #361 (line in Coconut source)
    img: Image[PixelRGB8]  #362 (line in Coconut source)
    ) -> Either[str, IO[Unit]]:  #363 (line in Coconut source)
    """
    writeColorReducedGifImage :: FilePath -> Image PixelRGB8 -> Either String (IO ())
    """  #366 (line in Coconut source)
    return _coconut_tail_call_of(encodeColorReducedGifImage(img).__fmap__)(_coconut_partial(writeFile, path))  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeColorReducedGifImage)  #360 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def encodeGifAnimation(  #370 (line in Coconut source)
    delay: int,  #371 (line in Coconut source)
    looping: GifLooping,  #372 (line in Coconut source)
    images: _coconut.typing.Sequence[Image[PixelRGB8]]  #373 (line in Coconut source)
    ) -> Either[str, bytes]:  #374 (line in Coconut source)
    """
    encodeGifAnimation :: GifDelay -> GifLooping -> [Image PixelRGB8] -> Either String ByteString
    -- each for delay hundredths of a second
    """  #378 (line in Coconut source)
    drawn = [palettize(defaultPaletteOptions, img) for img in images]  #379 (line in Coconut source)
    return _coconut_tail_call_of(encodeGifImages)(  #380 (line in Coconut source)
        looping, [(palette, delay, indices) for indices, palette in drawn])  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeGifAnimation)  #370 (line in Coconut source)


@_coconut_tco  #385 (line in Coconut source)
def writeGifAnimation(  #385 (line in Coconut source)
    path: str,  #386 (line in Coconut source)
    delay: int,  #387 (line in Coconut source)
    looping: GifLooping,  #388 (line in Coconut source)
    images: _coconut.typing.Sequence[Image[PixelRGB8]]  #389 (line in Coconut source)
    ) -> Either[str, IO[Unit]]:  #390 (line in Coconut source)
    """
    writeGifAnimation :: FilePath -> GifDelay -> GifLooping -> [Image PixelRGB8] -> Either String (IO ())
    """  #393 (line in Coconut source)
    return _coconut_tail_call_of(encodeGifAnimation(delay, looping, images).__fmap__)(_coconut_partial(writeFile, path))  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeGifAnimation)  #385 (line in Coconut source)


__all__ = [  #397 (line in Coconut source)
    "readImage",  #398 (line in Coconut source)
    "readImageWithMetadata",  #399 (line in Coconut source)
    "decodeImage",  #400 (line in Coconut source)
    "decodeImageWithMetadata",  #401 (line in Coconut source)
    "decodeImageWithPaletteAndMetadata",  #402 (line in Coconut source)
    "pixelMap",  #403 (line in Coconut source)
    "dynamicMap",  #404 (line in Coconut source)
    "dynamicPixelMap",  #405 (line in Coconut source)
    "generateImage",  #406 (line in Coconut source)
    "generateFoldImage",  #407 (line in Coconut source)
    "withImage",  #408 (line in Coconut source)
    "palettedToTrueColor",  #409 (line in Coconut source)
    "convertRGB8",  #410 (line in Coconut source)
    "convertRGB16",  #411 (line in Coconut source)
    "convertRGBA8",  #412 (line in Coconut source)
    "imagePixels",  #413 (line in Coconut source)
    "imageIPixels",  #414 (line in Coconut source)
    "saveBmpImage",  #415 (line in Coconut source)
    "saveJpgImage",  #416 (line in Coconut source)
    "saveGifImage",  #417 (line in Coconut source)
    "savePngImage",  #418 (line in Coconut source)
    "saveTiffImage",  #419 (line in Coconut source)
    "saveRadianceImage",  #420 (line in Coconut source)
    "saveTgaImage",  #421 (line in Coconut source)
    "writeBitmap",  #422 (line in Coconut source)
    "encodeBitmap",  #423 (line in Coconut source)
    "readBitmap",  #424 (line in Coconut source)
    "decodeBitmap",  #425 (line in Coconut source)
    "encodeDynamicBitmap",  #426 (line in Coconut source)
    "writeDynamicBitmap",  #427 (line in Coconut source)
    "readGif",  #428 (line in Coconut source)
    "readGifImages",  #429 (line in Coconut source)
    "decodeGif",  #430 (line in Coconut source)
    "decodeGifImages",  #431 (line in Coconut source)
    "encodeGifImage",  #432 (line in Coconut source)
    "writeGifImage",  #433 (line in Coconut source)
    "encodeGifImageWithPalette",  #434 (line in Coconut source)
    "writeGifImageWithPalette",  #435 (line in Coconut source)
    "encodeColorReducedGifImage",  #436 (line in Coconut source)
    "writeColorReducedGifImage",  #437 (line in Coconut source)
    "encodeGifImages",  #438 (line in Coconut source)
    "writeGifImages",  #439 (line in Coconut source)
    "GifDelay",  #440 (line in Coconut source)
    "GifLooping",  #441 (line in Coconut source)
    "LoopingNever",  #442 (line in Coconut source)
    "LoopingForever",  #443 (line in Coconut source)
    "LoopingRepeat",  #444 (line in Coconut source)
    "encodeGifAnimation",  #445 (line in Coconut source)
    "writeGifAnimation",  #446 (line in Coconut source)
    "readJpeg",  #447 (line in Coconut source)
    "decodeJpeg",  #448 (line in Coconut source)
    "encodeJpeg",  #449 (line in Coconut source)
    "encodeJpegAtQuality",  #450 (line in Coconut source)
    "readPng",  #451 (line in Coconut source)
    "decodePng",  #452 (line in Coconut source)
    "encodePng",  #453 (line in Coconut source)
    "encodePngWithMetadata",  #454 (line in Coconut source)
    "writePng",  #455 (line in Coconut source)
    "encodePalettedPng",  #456 (line in Coconut source)
    "encodeDynamicPng",  #457 (line in Coconut source)
    "writeDynamicPng",  #458 (line in Coconut source)
    "readTGA",  #459 (line in Coconut source)
    "decodeTga",  #460 (line in Coconut source)
    "encodeTga",  #461 (line in Coconut source)
    "writeTga",  #462 (line in Coconut source)
    "readTiff",  #463 (line in Coconut source)
    "decodeTiff",  #464 (line in Coconut source)
    "encodeTiff",  #465 (line in Coconut source)
    "writeTiff",  #466 (line in Coconut source)
    "readHDR",  #467 (line in Coconut source)
    "decodeHDR",  #468 (line in Coconut source)
    "encodeHDR",  #469 (line in Coconut source)
    "writeHDR",  #470 (line in Coconut source)
    "PaletteCreationMethod",  #471 (line in Coconut source)
    "MedianMeanCut",  #472 (line in Coconut source)
    "Uniform",  #473 (line in Coconut source)
    "PaletteOptions",  #474 (line in Coconut source)
    "defaultPaletteOptions",  #475 (line in Coconut source)
    "palettize",  #476 (line in Coconut source)
    "Image",  #477 (line in Coconut source)
    "DynamicImage",  #478 (line in Coconut source)
    "Palette",  #479 (line in Coconut source)
    "pixelAt",  #480 (line in Coconut source)
    "pixels",  #481 (line in Coconut source)
    "imageFrom",  #482 (line in Coconut source)
    "convertImage",  #483 (line in Coconut source)
    "convertPixel",  #484 (line in Coconut source)
    "componentCount",  #485 (line in Coconut source)
    "colorMap",  #486 (line in Coconut source)
    "mixWith",  #487 (line in Coconut source)
    "mixWithAlpha",  #488 (line in Coconut source)
    "pixelOpacity",  #489 (line in Coconut source)
    "readPixel",  #490 (line in Coconut source)
    "writePixel",  #491 (line in Coconut source)
    "Pixel8",  #492 (line in Coconut source)
    "Pixel16",  #493 (line in Coconut source)
    "Pixel32",  #494 (line in Coconut source)
    "PixelF",  #495 (line in Coconut source)
    "PixelYA8",  #496 (line in Coconut source)
    "PixelYA16",  #497 (line in Coconut source)
    "PixelRGB8",  #498 (line in Coconut source)
    "PixelRGB16",  #499 (line in Coconut source)
    "PixelRGBF",  #500 (line in Coconut source)
    "PixelRGBA8",  #501 (line in Coconut source)
    "PixelRGBA16",  #502 (line in Coconut source)
    "PixelYCbCr8",  #503 (line in Coconut source)
    "PixelCMYK8",  #504 (line in Coconut source)
    "PixelCMYK16"]  #505 (line in Coconut source)
