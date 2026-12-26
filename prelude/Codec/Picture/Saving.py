#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc7406b66

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Codec/Picture/Saving.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Picture.Saving: any image, as a file of any format.

    imageToPng(img)  # bytes
    imageToGif(img)  # Right(bytes)

Images whose pixels a format doesn't have are converted to the most similar
ones that it does.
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.Codec.Picture.Bitmap import encodeBitmap  #14 (line in Coconut source)
from prelude.Codec.Picture.ColorQuant import defaultPaletteOptions  #15 (line in Coconut source)
from prelude.Codec.Picture.ColorQuant import palettize  #15 (line in Coconut source)
from prelude.Codec.Picture.Gif import encodeGifImage  #16 (line in Coconut source)
from prelude.Codec.Picture.Gif import encodeGifImageWithPalette  #16 (line in Coconut source)
from prelude.Codec.Picture.HDR import encodeHDR  #17 (line in Coconut source)
from prelude.Codec.Picture.Jpg import encodeDirectJpegAtQualityWithMetadata  #18 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Metadatas  #19 (line in Coconut source)
from prelude.Codec.Picture.Png import encodePng  #20 (line in Coconut source)
from prelude.Codec.Picture.Tga import encodeTga  #21 (line in Coconut source)
from prelude.Codec.Picture.Tiff import encodeTiff  #22 (line in Coconut source)
from prelude.Codec.Picture.Types import convertImage  #23 (line in Coconut source)
from prelude.Codec.Picture.Types import Image  #23 (line in Coconut source)
from prelude.Codec.Picture.Types import Pixel16  #23 (line in Coconut source)
from prelude.Codec.Picture.Types import Pixel32  #23 (line in Coconut source)
from prelude.Codec.Picture.Types import Pixel8  #23 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelCMYK16  #23 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelF  #23 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGB16  #23 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGB8  #23 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGBA16  #23 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGBA8  #23 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGBF  #23 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelYA16  #23 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelYA8  #23 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelYCbCr8  #23 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelYCbCrK8  #23 (line in Coconut source)

_GREYS = (Pixel8, Pixel16, Pixel32, PixelF)  #42 (line in Coconut source)
_GREYS_WITH_ALPHA = (PixelYA8, PixelYA16)  #43 (line in Coconut source)
_WITH_ALPHA = (PixelRGBA8, PixelRGBA16)  #44 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def _simple(img: Image[T.Any]) -> Image[T.Any]:  #47 (line in Coconut source)
    """An image of Pixel8s, PixelRGB8s, or PixelRGBA8s."""  #48 (line in Coconut source)
    has_alpha = img.pixelType in _WITH_ALPHA or img.pixelType in _GREYS_WITH_ALPHA  #49 (line in Coconut source)
    return _coconut_tail_call_of(convertImage)(  #50 (line in Coconut source)
        Pixel8 if img.pixelType in _GREYS else PixelRGBA8 if has_alpha else PixelRGB8,  #51 (line in Coconut source)
        img)  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_simple)  #47 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def imageToPng(img: Image[T.Any]) -> bytes:  #56 (line in Coconut source)
    """
    imageToPng :: DynamicImage -> ByteString
    """  #59 (line in Coconut source)
    if img.pixelType is PixelF or img.pixelType is PixelRGBF:  #60 (line in Coconut source)
        return _coconut_tail_call_of(encodePng)(_simple(img))  #61 (line in Coconut source)
    if img.pixelType is Pixel32 or img.pixelType is PixelCMYK16:  #62 (line in Coconut source)
        return _coconut_tail_call_of(encodePng)(  #63 (line in Coconut source)
            convertImage(Pixel16 if img.pixelType is Pixel32 else PixelRGB16, img))  #64 (line in Coconut source)
    is_kept = img.pixelType in (  #66 (line in Coconut source)
        Pixel8, Pixel16, PixelRGB8, PixelRGB16, *_WITH_ALPHA, *_GREYS_WITH_ALPHA)  #67 (line in Coconut source)
    return _coconut_tail_call_of(encodePng)(img if is_kept else convertImage(PixelRGB8, img))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imageToPng)  #56 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def imageToBitmap(img: Image[T.Any]) -> bytes:  #72 (line in Coconut source)
    """
    imageToBitmap :: DynamicImage -> ByteString
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(encodeBitmap)(_simple(img))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imageToBitmap)  #72 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def imageToTga(img: Image[T.Any]) -> bytes:  #79 (line in Coconut source)
    """
    imageToTga :: DynamicImage -> ByteString
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(encodeTga)(_simple(img))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imageToTga)  #79 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def imageToTiff(img: Image[T.Any]) -> bytes:  #86 (line in Coconut source)
    """
    imageToTiff :: DynamicImage -> ByteString
    -- which can have any pixels (so they aren't made into PixelRGB8s, as Haskell's are, if they're
    --  floats, and alphas are kept)
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(encodeTiff)(convertImage(PixelRGB8, img) if img.pixelType is PixelYCbCrK8 else img)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imageToTiff)  #86 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def imageToRadiance(img: Image[T.Any]) -> bytes:  #95 (line in Coconut source)
    """
    imageToRadiance :: DynamicImage -> ByteString
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(encodeHDR)(convertImage(PixelRGBF, img))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imageToRadiance)  #95 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def imageToJpg(quality: int, img: Image[T.Any]) -> bytes:  #102 (line in Coconut source)
    """
    imageToJpg :: Int -> DynamicImage -> ByteString
    -- at a quality up to 100
    """  #106 (line in Coconut source)
    is_grey = img.pixelType in _GREYS or img.pixelType in _GREYS_WITH_ALPHA  #107 (line in Coconut source)
    return _coconut_tail_call_of(encodeDirectJpegAtQualityWithMetadata)(  #108 (line in Coconut source)
        quality, Metadatas(), convertImage(Pixel8 if is_grey else PixelYCbCr8, img))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imageToJpg)  #102 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def imageToGif(img: Image[T.Any]) -> Either[str, bytes]:  #113 (line in Coconut source)
    """
    imageToGif :: DynamicImage -> Either String ByteString
    -- with at most 256 colors
    """  #117 (line in Coconut source)
    if img.pixelType in _GREYS or img.pixelType in _GREYS_WITH_ALPHA:  #118 (line in Coconut source)
        return _coconut_tail_call_of(Right)(encodeGifImage(convertImage(Pixel8, img)))  #119 (line in Coconut source)
    return _coconut_tail_call_of(encodeGifImageWithPalette)(  #120 (line in Coconut source)
        *palettize(defaultPaletteOptions, convertImage(PixelRGB8, img)))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imageToGif)  #113 (line in Coconut source)


__all__ = [  #125 (line in Coconut source)
    "imageToPng",  #126 (line in Coconut source)
    "imageToBitmap",  #127 (line in Coconut source)
    "imageToTga",  #128 (line in Coconut source)
    "imageToTiff",  #129 (line in Coconut source)
    "imageToRadiance",  #130 (line in Coconut source)
    "imageToJpg",  #131 (line in Coconut source)
    "imageToGif"]  #132 (line in Coconut source)
