#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xef676b79

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/tests/test_picture.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Codec.Picture: images, their files, and their metadata.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)
import zlib  #6 (line in Coconut source)
from base64 import b85decode  #7 (line in Coconut source)
from hashlib import md5  #8 (line in Coconut source)
from struct import pack  #9 (line in Coconut source)

import pytest  #11 (line in Coconut source)

from prelude import do  #13 (line in Coconut source)
from prelude import Either  #13 (line in Coconut source)
from prelude import IO  #13 (line in Coconut source)
from prelude import Just  #13 (line in Coconut source)
from prelude import Left  #13 (line in Coconut source)
from prelude import nothing  #13 (line in Coconut source)
from prelude import pure  #13 (line in Coconut source)
from prelude import Right  #13 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #13 (line in Coconut source)
from prelude.Codec.Picture import *  # NOQA  #14 (line in Coconut source)
from prelude.Codec.Picture.Bitmap import encodeBitmapWithMetadata  #15 (line in Coconut source)
from prelude.Codec.Picture.ColorQuant import palettizeWithAlpha  #16 (line in Coconut source)
from prelude.Codec.Picture.Gif import DisposalAny  #17 (line in Coconut source)
from prelude.Codec.Picture.Gif import DisposalRestoreBackground  #17 (line in Coconut source)
from prelude.Codec.Picture.Gif import DisposalRestorePrevious  #17 (line in Coconut source)
from prelude.Codec.Picture.Gif import encodeComplexGifImage  #17 (line in Coconut source)
from prelude.Codec.Picture.Gif import getDelaysGifImages  #17 (line in Coconut source)
from prelude.Codec.Picture.Gif import GifEncode  #17 (line in Coconut source)
from prelude.Codec.Picture.Gif import GifFrame  #17 (line in Coconut source)
from prelude.Codec.Picture.HDR import encodeRLENewStyleHDR  #26 (line in Coconut source)
from prelude.Codec.Picture.Jpg import decodeJpegWithMetadata  #27 (line in Coconut source)
from prelude.Codec.Picture.Jpg import encodeDirectJpegAtQualityWithMetadata  #27 (line in Coconut source)
from prelude.Codec.Picture.LZW import lzw_decode  #31 (line in Coconut source)
from prelude.Codec.Picture.LZW import lzw_encode  #31 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Author  #32 (line in Coconut source)
from prelude.Codec.Picture.Metadata import basicMetadata  #32 (line in Coconut source)
from prelude.Codec.Picture.Metadata import delete  #32 (line in Coconut source)
from prelude.Codec.Picture.Metadata import dotPerInchToDotsPerMeter  #32 (line in Coconut source)
from prelude.Codec.Picture.Metadata import dotsPerMeterToDotPerInch  #32 (line in Coconut source)
from prelude.Codec.Picture.Metadata import DpiX  #32 (line in Coconut source)
from prelude.Codec.Picture.Metadata import DpiY  #32 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Gamma  #32 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Height  #32 (line in Coconut source)
from prelude.Codec.Picture.Metadata import insert  #32 (line in Coconut source)
from prelude.Codec.Picture.Metadata import lookup  #32 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Metadatas  #32 (line in Coconut source)
from prelude.Codec.Picture.Metadata import mkDpiMetadata  #32 (line in Coconut source)
from prelude.Codec.Picture.Metadata import SourcePng  #32 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Title  #32 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Unknown  #32 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Width  #32 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Exif as ExifKey  #51 (line in Coconut source)
from prelude.Codec.Picture.Metadata.Exif import ExifRational  #52 (line in Coconut source)
from prelude.Codec.Picture.Metadata.Exif import ExifShort  #52 (line in Coconut source)
from prelude.Codec.Picture.Metadata.Exif import ExifTag  #52 (line in Coconut source)
from prelude.Codec.Picture.Png import decodePngWithMetadata  #53 (line in Coconut source)
from prelude.Codec.Picture.Png import encodePngWithMetadata  #53 (line in Coconut source)
from prelude.Codec.Picture.Saving import imageToGif  #54 (line in Coconut source)
from prelude.Codec.Picture.Saving import imageToJpg  #54 (line in Coconut source)
from prelude.Codec.Picture.Saving import imageToPng  #54 (line in Coconut source)
from prelude.Codec.Picture.Types import computeLuma  #55 (line in Coconut source)
from prelude.Codec.Picture.Types import createMutableImage  #55 (line in Coconut source)
from prelude.Codec.Picture.Types import dropAlphaLayer  #55 (line in Coconut source)
from prelude.Codec.Picture.Types import extractComponent  #55 (line in Coconut source)
from prelude.Codec.Picture.Types import fillImageWith  #55 (line in Coconut source)
from prelude.Codec.Picture.Types import freezeImage  #55 (line in Coconut source)
from prelude.Codec.Picture.Types import gammaCorrection  #55 (line in Coconut source)
from prelude.Codec.Picture.Types import pixelFold  #55 (line in Coconut source)
from prelude.Codec.Picture.Types import pixelFoldM  #55 (line in Coconut source)
from prelude.Codec.Picture.Types import pixelFoldMap  #55 (line in Coconut source)
from prelude.Codec.Picture.Types import pixelMapXY  #55 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelYCbCrK8  #55 (line in Coconut source)
from prelude.Codec.Picture.Types import PlaneAlpha  #55 (line in Coconut source)
from prelude.Codec.Picture.Types import PlaneGreen  #55 (line in Coconut source)
from prelude.Codec.Picture.Types import readPixel  #55 (line in Coconut source)
from prelude.Codec.Picture.Types import toneMapping  #55 (line in Coconut source)
from prelude.Codec.Picture.Types import writePixel  #55 (line in Coconut source)
from prelude.Codec.Picture.Types import zipPixelComponent3  #55 (line in Coconut source)
from prelude.Control.Lens import iover  #75 (line in Coconut source)
from prelude.Control.Lens import over  #75 (line in Coconut source)
from prelude.Control.Lens import sumOf  #75 (line in Coconut source)
from prelude.Control.Lens import toListOf  #75 (line in Coconut source)
from prelude.Data.Monoid import Sum  #76 (line in Coconut source)
from prelude.System.IO.Unsafe import unsafePerformIO  #77 (line in Coconut source)
from prelude.tests.helpers import raised  #78 (line in Coconut source)

ALL_TYPES: _coconut.typing.Sequence[T.Any] = [Pixel8, Pixel16, Pixel32, PixelF, PixelYA8, PixelYA16, PixelRGB8, PixelRGB16, PixelRGBF, PixelRGBA8, PixelRGBA16, PixelYCbCr8, PixelYCbCrK8, PixelCMYK8, PixelCMYK16]  # fmt: skip  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  # fmt: skip  #80 (line in Coconut source)

photo = generateImage(  #85 (line in Coconut source)
    lambda x, y: PixelRGBA8(x * 12, y * 19, x * y * 3 % 256, 255) if (x - 9)**2 + (y - 6)**2 > 16  #86 (line in Coconut source)
    else PixelRGBA8(250, 240 - x * 5, 20, 100 + y),  #87 (line in Coconut source)
    20,  #88 (line in Coconut source)
    13)  #89 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def of_type(tp: T.Any) -> Image[T.Any]:  #93 (line in Coconut source)
    return _coconut_tail_call_of(convertImage)(tp, photo)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(of_type)  #93 (line in Coconut source)


def right(found: Either[str, T.Any]) -> T.Any:  #96 (line in Coconut source)
    _coconut_case_match_to_0 = found  #97 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #98 (line in Coconut source)
    if TYPE_CHECKING:  #98 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #98 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #98 (line in Coconut source)
        x = _coconut_sentinel  #98 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #98 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #98 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #98 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #98 (line in Coconut source)
            _coconut_case_match_check_0 = True  #98 (line in Coconut source)
    if _coconut_case_match_check_0:  #98 (line in Coconut source)
        x = _coconut_match_set_name_x  #98 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #98 (line in Coconut source)
        return x  #99 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #100 (line in Coconut source)
        if TYPE_CHECKING:  #100 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #100 (line in Coconut source)
            try: assert not _coconut.isinstance(found, _coconut.unhandled_data_type(Right, 1)[0] or Right)  #100 (line in Coconut source)
            finally: pass  #100 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut_sentinel  #100 (line in Coconut source)
            problem = _coconut_sentinel  #100 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #100 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #100 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #100 (line in Coconut source)
                _coconut_match_set_name_problem = _coconut_match_temp_1[0]  #100 (line in Coconut source)
                _coconut_case_match_check_0 = True  #100 (line in Coconut source)
        if _coconut_case_match_check_0:  #100 (line in Coconut source)
            problem = _coconut_match_set_name_problem  #100 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #100 (line in Coconut source)
            if TYPE_CHECKING:  #100 (line in Coconut source)
                try: assert _coconut.isinstance(found, Left)  #100 (line in Coconut source)
                finally: pass  #100 (line in Coconut source)
            pytest.fail(problem)  #101 (line in Coconut source)


        else:  #97 (line in Coconut source)
            if TYPE_CHECKING:  #97 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #97 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #97 (line in Coconut source)
                    _coconut.match_already_handled()  #97 (line in Coconut source)
                else:  #97 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #97 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #97 (line in Coconut source)
                try: assert not _coconut.isinstance(found, _coconut.unhandled_data_type(Left, 1)[0] or Left)  #97 (line in Coconut source)
                finally: pass  #97 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(right)  #96 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def drawn(img: Image[T.Any]) -> str:  #104 (line in Coconut source)
    return _coconut_tail_call_of(md5(convertRGBA8(img).imageData).hexdigest)()  #104 (line in Coconut source)


# Images:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn)  #104 (line in Coconut source)


def test_images():  #110 (line in Coconut source)
    img = generateImage(lambda x, y: PixelRGB8(x, y, 128), 4, 3)  #111 (line in Coconut source)
    assert (img.imageWidth, img.imageHeight, img.pixelType) == (4, 3, PixelRGB8)  #112 (line in Coconut source)
    assert pixelAt(img, 3, 2) == PixelRGB8(3, 2, 128)  #113 (line in Coconut source)
    assert (isinstance)(raised(lambda: pixelAt(img, 4, 0)), IndexError)  #114 (line in Coconut source)
    assert list(pixels(img))[:2] == [PixelRGB8(0, 0, 128), PixelRGB8(1, 0, 128)]  #115 (line in Coconut source)
    assert imageFrom(4, 3, pixels(img)) == img  #116 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #117 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #117 (line in Coconut source)
        _coconut_match_check_0 = False  #117 (line in Coconut source)
        if TYPE_CHECKING:  #117 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_sentinel  #117 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #117 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_sentinel  #117 (line in Coconut source)
            r = _coconut_sentinel  #117 (line in Coconut source)
            g = _coconut_sentinel  #117 (line in Coconut source)
            b = _coconut_sentinel  #117 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #117 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #117 (line in Coconut source)
        if _coconut_match_args_len == 1:  #117 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[0]  #117 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_2, PixelRGB8):  #117 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, PixelRGB8, 'PixelRGB8', 3)  # type: _coconut_matched_fields  #117 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #117 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_3[0]  #117 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_3[1]  #117 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_3[2]  #117 (line in Coconut source)
                    if not _coconut_match_kwargs:  #117 (line in Coconut source)
                        _coconut_match_check_0 = True  #117 (line in Coconut source)
        if _coconut_match_check_0:  #117 (line in Coconut source)
            r = _coconut_match_set_name_r  #117 (line in Coconut source)
            g = _coconut_match_set_name_g  #117 (line in Coconut source)
            b = _coconut_match_set_name_b  #117 (line in Coconut source)
        if _coconut_match_check_0 is False:  #117 (line in Coconut source)
            raise _coconut_FunctionMatchError('assert pixelMap((def (PixelRGB8(r, g, b)) => PixelRGB8(b, g, r)), img) |> pixelAt$(?, 3, 1) == PixelRGB8(128, 1, 3)', _coconut_match_args, _coconut_match_kwargs)  #117 (line in Coconut source)
        return _coconut_tail_call_of(PixelRGB8)(b, g, r)  #117 (line in Coconut source)

    assert (pixelAt)(pixelMap((_coconut_lambda_0), img), 3, 1) == PixelRGB8(128, 1, 3)  #117 (line in Coconut source)
    assert (list)((pixels)(pixelMapXY(lambda x, y, _: x * y, img))) == [0, 0, 0, 0, 0, 1, 2, 3, 0, 2, 4, 6]  #118 (line in Coconut source)
    assert pixelFold(lambda n, x, y, px: n + x + y + px.b, 0, img) == 12 * 128 + 18 + 12  #119 (line in Coconut source)
    assert pixelFoldM(lambda n, x, _, px: Just(n + px.r) if x < 4 else nothing, 0, img) == Just(18)  #120 (line in Coconut source)
    assert pixelFoldMap(lambda px: Sum(px.g), img) == Sum(12)  #121 (line in Coconut source)
    assert generateFoldImage(lambda n, x, y: (n + 1, n), 5, 2, 2) == (9, imageFrom(2, 2, [5, 6, 7, 8]))  #122 (line in Coconut source)
    assert withImage(2, 1, lambda x, y: Just(x) if y == 0 else nothing) == Just(imageFrom(2, 1, [0, 1]))  #123 (line in Coconut source)
    assert withImage(2, 2, lambda x, y: Just(x) if y == 0 else nothing) == nothing  #124 (line in Coconut source)
    planes = [extractComponent(PlaneGreen(), img),] * 3  #125 (line in Coconut source)
    assert (pixelAt)(zipPixelComponent3(lambda a, b, c: a + b * c, *planes), 0, 2) == 6  #126 (line in Coconut source)



def test_conversions():  #129 (line in Coconut source)
    assert convertPixel(Pixel8, PixelRGB8(255, 255, 255)) == 255  #130 (line in Coconut source)
    assert convertPixel(PixelRGB16, PixelRGB8(255, 1, 0)) == PixelRGB16(65535, 257, 0)  #131 (line in Coconut source)
    assert convertPixel(PixelRGBA8, PixelRGB8(1, 2, 3)) == PixelRGBA8(1, 2, 3, 255)  #132 (line in Coconut source)
    assert convertPixel(PixelRGB8, PixelRGBF(1.0, 0.5, 7.0)) == PixelRGB8(255, 127, 255)  #133 (line in Coconut source)
    assert convertPixel(PixelYCbCr8, PixelRGB8(255, 255, 255)) == PixelYCbCr8(255, 128, 128)  #134 (line in Coconut source)
    assert convertPixel(PixelRGB8, PixelCMYK8(255, 0, 0, 0)) == PixelRGB8(0, 255, 255)  #135 (line in Coconut source)
# from any type to any other, where white stays white
    white = [convertPixel(tp, PixelRGB8(255, 255, 255)) for tp in ALL_TYPES]  #137 (line in Coconut source)
    assert all(  #138 (line in Coconut source)
        (convertPixel(PixelRGB8, convertPixel(tp, px)) == PixelRGB8(255, 255, 255) for px in white for tp in ALL_TYPES))  #139 (line in Coconut source)
    assert dropAlphaLayer(photo) == of_type(PixelRGB8)  #141 (line in Coconut source)
    assert pixelAt(extractComponent(PlaneAlpha(), photo), 9, 6) == 106  #142 (line in Coconut source)
    assert raised(lambda: extractComponent(PlaneAlpha(), of_type(PixelRGB8))) is not None  #143 (line in Coconut source)
    assert computeLuma(PixelRGB8(100, 100, 100)) == 100  #144 (line in Coconut source)
    assert pixelAt(gammaCorrection(2.0, imageFrom(1, 1, [0.25,], like=PixelF)), 0, 0) == 0.5  #145 (line in Coconut source)
    bright = imageFrom(2, 1, [PixelRGBF(4.0, 4.0, 4.0), PixelRGBF(0.0, 0.0, 0.0)])  #146 (line in Coconut source)
    assert abs(pixelAt(toneMapping(1.0, bright), 0, 0).r - 2.5) < 1e-6  #147 (line in Coconut source)



def test_mixing():  #150 (line in Coconut source)
    average = lambda _, a, b: (a + b) // 2  #151 (line in Coconut source)
    assert mixWith(average, PixelRGB8(0, 10, 20), PixelRGB8(10, 20, 40)) == PixelRGB8(5, 15, 30)  #152 (line in Coconut source)
    assert mixWithAlpha(average, max, PixelYA8(0, 10), PixelYA8(10, 20)) == PixelYA8(5, 20)  #153 (line in Coconut source)
    assert colorMap(lambda x: 255 - x, PixelRGB8(0, 5, 255)) == PixelRGB8(255, 250, 0)  #154 (line in Coconut source)
    assert (pixelOpacity(PixelRGBA8(1, 2, 3, 4)), pixelOpacity(PixelRGB8(1, 2, 3))) == (4, 255)  #155 (line in Coconut source)



def test_lens():  #158 (line in Coconut source)
    img = imageFrom(2, 2, [1, 2, 3, 4])  #159 (line in Coconut source)
    assert toListOf(imagePixels, img) == [1, 2, 3, 4]  #160 (line in Coconut source)
    assert over(imagePixels, _coconut_partial((_coconut.operator.mul), 2), img) == imageFrom(2, 2, [2, 4, 6, 8])  #161 (line in Coconut source)
    assert iover(imageIPixels, lambda at, px: px if at == (1, 0) else 0, img) == imageFrom(2, 2, [0, 2, 0, 0])  #162 (line in Coconut source)
    assert sumOf(imagePixels, img) == 10  #163 (line in Coconut source)



def test_mutable():  #166 (line in Coconut source)
    @do  #167 (line in Coconut source)
    async def painted() -> IO[(_coconut.typing.Tuple[Image[T.Any], Image[T.Any]])]:  #168 (line in Coconut source)
        img = await createMutableImage(3, 2, PixelRGB8(1, 1, 1))  #169 (line in Coconut source)
        await writePixel(img, 2, 1, PixelRGB8(9, 8, 7))  #170 (line in Coconut source)
        px = await readPixel(img, 2, 1)  #171 (line in Coconut source)
        before = await freezeImage(img)  #172 (line in Coconut source)
        await fillImageWith(img, px)  #173 (line in Coconut source)
        after = await freezeImage(img)  #174 (line in Coconut source)
        return pure((before, after))  #175 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(painted, None, lambda: {"IO": lambda: IO, "_coconut": lambda: _coconut, "Image": lambda: Image, "T": lambda: T})  #167 (line in Coconut source)


    before, after = unsafePerformIO(painted())  #177 (line in Coconut source)
    assert list(pixels(before)) == [PixelRGB8(1, 1, 1),] * 5 + [PixelRGB8(9, 8, 7),]  #178 (line in Coconut source)
    assert set(pixels(after)) == {PixelRGB8(9, 8, 7)}  #179 (line in Coconut source)


# Formats:



@pytest.mark.parametrize("tp", [Pixel8, Pixel16, PixelYA8, PixelYA16, PixelRGB8, PixelRGB16, PixelRGBA8, PixelRGBA16])  #185 (line in Coconut source)
def test_png(tp):  #186 (line in Coconut source)
    img = of_type(tp)  #187 (line in Coconut source)
    assert decodePng(encodePng(img)) == Right(img) == decodeImage(right(encodeDynamicPng(img)))  #188 (line in Coconut source)



def test_png_details():  #191 (line in Coconut source)
    assert (isinstance)(raised(lambda: encodePng(of_type(PixelCMYK8))), TypeError)  #192 (line in Coconut source)
    palette = imageFrom(3, 1, [PixelRGB8(255, 0, 0), PixelRGB8(0, 255, 0), PixelRGB8(0, 0, 255)])  #193 (line in Coconut source)
    img = imageFrom(3, 2, [0, 1, 2, 2, 1, 0])  #194 (line in Coconut source)
    encoded = right(encodePalettedPng(palette, img))  #195 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #196 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #196 (line in Coconut source)
        _coconut_match_check_1 = False  #196 (line in Coconut source)
        if TYPE_CHECKING:  #196 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_sentinel  #196 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #196 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_sentinel  #196 (line in Coconut source)
            r = _coconut_sentinel  #196 (line in Coconut source)
            g = _coconut_sentinel  #196 (line in Coconut source)
            b = _coconut_sentinel  #196 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #196 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #196 (line in Coconut source)
        if _coconut_match_args_len == 1:  #196 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_args[0]  #196 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_4, PixelRGB8):  #196 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, PixelRGB8, 'PixelRGB8', 3)  # type: _coconut_matched_fields  #196 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #196 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_5[0]  #196 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_5[1]  #196 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_5[2]  #196 (line in Coconut source)
                    if not _coconut_match_kwargs:  #196 (line in Coconut source)
                        _coconut_match_check_1 = True  #196 (line in Coconut source)
        if _coconut_match_check_1:  #196 (line in Coconut source)
            r = _coconut_match_set_name_r  #196 (line in Coconut source)
            g = _coconut_match_set_name_g  #196 (line in Coconut source)
            b = _coconut_match_set_name_b  #196 (line in Coconut source)
        if _coconut_match_check_1 is False:  #196 (line in Coconut source)
            raise _coconut_FunctionMatchError('assert pixelMap((def (PixelRGB8(r, g, b)) => (g + 2 * b) // 255), convertRGB8(right(decodePng(encoded)))) == img', _coconut_match_args, _coconut_match_kwargs)  #196 (line in Coconut source)
        return (g + 2 * b) // 255  #196 (line in Coconut source)

    assert pixelMap((_coconut_lambda_1), convertRGB8(right(decodePng(encoded)))) == img  #196 (line in Coconut source)
    assert (isinstance)(encodePalettedPng(palette, imageFrom(1, 1, [3,])), Left)  #197 (line in Coconut source)
    assert (isinstance)(decodePng(b"what?"), Left)  #198 (line in Coconut source)
    assert (isinstance)(decodePng(encodePng(img)[:-30]), Left)  #199 (line in Coconut source)
# a byte that's wrong somewhere
    assert (isinstance)(decodePng(encodePng(img).replace(b"IDATx", b"IDATy")), Left)  #201 (line in Coconut source)



def test_interlaced_png():  #204 (line in Coconut source)
# (the pixels are in seven passes, each filling in more of the image)
    passes = [(0, 0, 8, 8), (4, 0, 8, 8), (0, 4, 4, 8), (2, 0, 4, 4), (0, 2, 2, 4), (1, 0, 2, 2), (0, 1, 1, 2)]  #206 (line in Coconut source)
    img = generateImage(lambda x, y: x * 20 + y, 9, 7)  #207 (line in Coconut source)
    rows = [  #208 (line in Coconut source)
        bytes([0, *(pixelAt(img, x, y) for x in range(left, 9, across))])  #209 (line in Coconut source)
        for left, top, across, down in passes  #210 (line in Coconut source)
        for y in range(top, 7, down)  #211 (line in Coconut source)
        if left < 9]  #212 (line in Coconut source)
    chunks = [  #214 (line in Coconut source)
        (b"IHDR", pack(">IIBBBBB", 9, 7, 8, 0, 0, 0, 1)), (b"IDAT", zlib.compress(b"".join(rows))), (b"IEND", b"")]  #215 (line in Coconut source)
    contents = b"".join(  #217 (line in Coconut source)
        (pack(">I", len(inside)) + kind + inside + pack(">I", zlib.crc32(kind + inside)) for kind, inside in chunks))  #218 (line in Coconut source)
    assert decodePng(b"\x89PNG\r\n\x1a\n" + contents) == Right(img)  #220 (line in Coconut source)



@pytest.mark.parametrize("tp", [Pixel8, PixelRGB8, PixelRGBA8])  #223 (line in Coconut source)
def test_bitmap_and_tga(tp):  #224 (line in Coconut source)
    img = of_type(tp)  #225 (line in Coconut source)
    assert convertImage(tp, right(decodeBitmap(encodeBitmap(img)))) == img  #226 (line in Coconut source)
    assert decodeBitmap(encodeBitmap(img)) == decodeImage(right(encodeDynamicBitmap(img)))  #227 (line in Coconut source)
    assert decodeTga(encodeTga(img)) == Right(img) == decodeImage(encodeTga(img))  #228 (line in Coconut source)



def test_compressed_bitmap():  #231 (line in Coconut source)
    palette = b"".join((bytes([i, i, i, 0]) for i in range(4)))  #232 (line in Coconut source)
# two 1s, then 3, 2, 3 (with one byte of padding); the end of a line; move by 1; four 2s; the end
    runs = bytes([2, 1, 0, 3, 3, 2, 3, 0, 0, 0, 0, 2, 1, 0, 4, 2, 0, 1])  #234 (line in Coconut source)
    head = pack("<IiiHHIIiiII", 40, 5, 2, 1, 8, 1, len(runs), 0, 0, 4, 0)  #235 (line in Coconut source)
    contents = b"BM" + pack("<IHHI", 14 + 40 + 16 + len(runs), 0, 0, 14 + 40 + 16) + head + palette + runs  #236 (line in Coconut source)
    assert (list)((pixels)(convertImage(Pixel8, right(decodeBitmap(contents))))) == [0, 2, 2, 2, 2, 1, 1, 3, 2, 3]  #237 (line in Coconut source)



def test_compressed_tga():  #240 (line in Coconut source)
# three of one color, then two others, upside down
    runs = bytes([0x82, 1, 2, 3, 0x02, 4, 5, 6, 7, 8, 9, 10, 11, 12])  #242 (line in Coconut source)
    found = right(decodeTga(bytes([0, 0, 10, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 2, 0, 24, 0]) + runs))  #243 (line in Coconut source)
    assert list(pixels(found)) == [  #244 (line in Coconut source)
        *[PixelRGB8(6, 5, 4), PixelRGB8(9, 8, 7), PixelRGB8(12, 11, 10)], *[PixelRGB8(3, 2, 1),] * 3]  #245 (line in Coconut source)



def test_gif():  #249 (line in Coconut source)
    grey = of_type(Pixel8)  #250 (line in Coconut source)
    assert decodeGif(encodeGifImage(grey)).__fmap__(_coconut_partial(convertImage, Pixel8)) == Right(grey)  #251 (line in Coconut source)
    few = generateImage(lambda x, y: PixelRGB8(x // 5 * 60, y // 4 * 60, 9), 20, 13)  #252 (line in Coconut source)
    assert decodeGif(right(encodeColorReducedGifImage(few))) == Right(few)  #253 (line in Coconut source)
    assert decodeGifImages(right(encodeGifAnimation(7, LoopingForever(), [few, few]))) == Right([few, few])  #254 (line in Coconut source)
    assert getDelaysGifImages(right(encodeGifAnimation(7, LoopingNever(), [few, few]))) == Right([7, 7])  #255 (line in Coconut source)
    assert encodeGifImages(LoopingForever(), []) == Left("No image in list")  #256 (line in Coconut source)
# everything about a file can be damaged
    contents = right(encodeColorReducedGifImage(few))  #258 (line in Coconut source)
    assert all(((isinstance)(decodeGif(contents[:n]), (Left, Right)) for n in range(len(contents))))  #259 (line in Coconut source)



def test_gif_disposal():  #262 (line in Coconut source)
    palette = Just(imageFrom(4, 1, [PixelRGB8(i, i, i) for i in range(4)]))  #263 (line in Coconut source)

    @_coconut_tco  #265 (line in Coconut source)
    def frame(at: int, colors: _coconut.typing.Sequence[int], disposal: T.Any) -> GifFrame:  #265 (line in Coconut source)
        return _coconut_tail_call_of(GifFrame)(at, 0, nothing, Just(3), 5, disposal, imageFrom(len(colors), 1, colors))  #266 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(frame, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut, "T": lambda: T, "GifFrame": lambda: GifFrame})  #265 (line in Coconut source)


    def shown(disposal: T.Any) -> T.List[T.Any]:  #268 (line in Coconut source)
        frames = [frame(0, [1, 1, 1], DisposalAny()), frame(1, [2, 3], disposal), frame(0, [2, 3, 3], DisposalAny())]  #269 (line in Coconut source)
        spec = GifEncode(3, 1, palette, Just(0), LoopingRepeat(2), frames)  #270 (line in Coconut source)
        found = right(decodeGifImages(right(encodeComplexGifImage(spec))))  #271 (line in Coconut source)
        return [[(px.r, px.a) for px in pixels(convertRGBA8(img))] for img in found]  #272 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(shown, None, lambda: {"T": lambda: T})  #268 (line in Coconut source)


    first, second = [(1, 255),] * 3, [(1, 255), (2, 255), (1, 255)]  #274 (line in Coconut source)
    assert shown(DisposalAny()) == [first, second, [(2, 255), (2, 255), (1, 255)]]  #275 (line in Coconut source)
    assert shown(DisposalRestorePrevious()) == [first, second, [(2, 255), (1, 255), (1, 255)]]  #276 (line in Coconut source)
    cleared = shown(DisposalRestoreBackground())  #277 (line in Coconut source)
    assert cleared[:2] == [first, second]  #278 (line in Coconut source)
    assert (cleared[2][0], [a for _, a in cleared[2][1:]]) == ((2, 255), [0, 0])  #279 (line in Coconut source)



@pytest.mark.parametrize(  #282 (line in Coconut source)
    "contents", [b"", b"a", b"ab" * 3000, bytes(range(256)) * 40, zlib.compress(bytes(5000)) * 99])  #283 (line in Coconut source)
def test_lzw(contents):  #285 (line in Coconut source)
    assert lzw_decode(lzw_encode(contents, 8), 8, len(contents)) == contents  #286 (line in Coconut source)



BASELINE = b85decode(  #289 (line in Coconut source)
    "|JeWF01!$>Nk#wx0RR9200961|JwjV02B@n5)Ta&5)cv>6%-gAG9exu93DL^E+jHZKuk+VKt@GST61DhRc%&9Mr4R(ZFhTtf`Lw8jhBplmUDiA"  #290 (line in Coconut source)
    + "eE-`3Lje^R7akfOJ0T%Ed{ahKe0+R-e0+R-e0+R-e0+R-e0+R-e0+R-e0+R-e0+R-e0+R-e0+R-e0+R-e0+R-e0=}F01*fP4FD7a0TBQK5di}c"  #291 (line in Coconut source)
    + "0sq7R761SP000000000000000000971^>hVBM<-r0RsXD0RR9100000000335dZ@O1wj%MAu%#xae@ED02l!P0|5a50000000000000010|W&I|"  #292 (line in Coconut source)
    + "HJ?u5dZ=M00RI60000000000009C30}%ugAtGUM|Jncy0|5X65d#qbKLC@a=}VK4mfY~Ka(9naEw^;6v=m#}vQ^5_vFwFwGBzQNCyRKoirM7T4p"  #293 (line in Coconut source)
    + "t3t7CcG(t4XJP1j?54k=#29tQkxZy(f&K#p=VuIEwCNIwQ$%nkCG~Sfo&hs$V|lsN_4~Fzbx0voZ3Hy`L@5&n0VN0)PM6")  #294 (line in Coconut source)
PROGRESSIVE = b85decode(  #296 (line in Coconut source)
    "|JeWF01!$>Nk#wx0RR9200961|JwjV02B@n5)Ta&5)cv>6%-gAG9exu93DL^E+jHZKuk+VKt@GST61DhRc%&9Mr4R(ZFhTtf`Lw8jhBplmUDiA"  #297 (line in Coconut source)
    + "eE-`3Lje^R7akfOJ0T%Ed{ahKe0+R-e0+R-e0+R-e0+R-e0+R-e0+R-e0+R-e0+R-e0+R-e0+R-e0+R-e0+R-e0=}H01*fP4FD7a0TBQK5di}c"  #298 (line in Coconut source)
    + "0sq7R761SP000000000000000000651pmYU836zS0|5X4000000000000065009IA|Jncy0|5X65CaeZ00EIzP-+)7;lp@qIN$%o02vSf0s{d6"  #299 (line in Coconut source)
    + "0000000000000000s#XO5&zl%2mt{A0R;lCtus=vU`RRBC;!9%7!d#i0RaF20000000000000010udAc+5iXv0|5a)0gBdc3dy#Pjf#)|!~h!+"  #300 (line in Coconut source)
    + "00II70RR9100000000000RjLK0}>%3|Jncu0RjO5KLKZ@xrz2P)5OL$6k-4c&bMd(!~ho%00RL400000000000000001+S||Jncu0RaF8KLSQi"  #301 (line in Coconut source)
    + "|HJ?q5CH)I0s{a500000000000096IAwf~0|Jncu0RaF3KOrDmEKBYWP>x9CfS3Q;01N{G00IC50000GGco@F|HJ?n5di@K0RR910000000000"  #302 (line in Coconut source)
    + "0096IA^+L{2mu2D0Y4DtLyM9cMlp~t|HJ?q5dZ@L00RI300000000000003IAu(Zb|Jncu0RjO5KM=GM%m(WdVxVImC$jS=n1BDo02~ki0|5X6"  #303 (line in Coconut source)
    + "0{{R300000000000TDqVF=26m|Jncu0RaF3KM-oVH?zQ!g^e*6XYfd5Ye{R_%qlGOfB)G")  #304 (line in Coconut source)


def test_jpeg_decoding():  #308 (line in Coconut source)
# both are exactly as libjpeg decodes them
    assert (  #310 (line in Coconut source)
        [drawn(right(decodeJpeg(contents))) for contents in (BASELINE, PROGRESSIVE)]  #311 (line in Coconut source)
        == ["908995445a5434f94ad597fc90e007c6",] * 2)  #312 (line in Coconut source)
    assert (isinstance)(decodeJpeg(BASELINE[:100]), Left)  #314 (line in Coconut source)
    assert (isinstance)(decodeJpeg(b"\xff\xd8"), Left)  #315 (line in Coconut source)



@pytest.mark.parametrize("tp", [Pixel8, PixelYCbCr8, PixelRGB8, PixelCMYK8])  #318 (line in Coconut source)
def test_jpeg(tp):  #319 (line in Coconut source)
    smooth = convertImage(tp, generateImage(lambda x, y: PixelRGB8(x * 5, y * 8, 100), 33, 21))  #320 (line in Coconut source)

    def error(quality: int) -> float:  #322 (line in Coconut source)
        back = right(decodeJpeg(encodeDirectJpegAtQualityWithMetadata(quality, Metadatas(), smooth)))  #323 (line in Coconut source)
        assert (back.imageWidth, back.imageHeight, back.pixelType) == (33, 21, tp)  #324 (line in Coconut source)
        return sum((abs(a - b) for a, b in zip(back.imageData, smooth.imageData))) / len(smooth.imageData)  #325 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(error, None, lambda: {"int": lambda: int, "float": lambda: float})  #322 (line in Coconut source)


    assert error(95) < 1.5  #327 (line in Coconut source)
    assert error(95) < error(20) < 12  #328 (line in Coconut source)
    assert (  #329 (line in Coconut source)
        (isinstance)(  #331 (line in Coconut source)
        raised(lambda: encodeDirectJpegAtQualityWithMetadata(50, Metadatas(), of_type(PixelRGBA8))),  #330 (line in Coconut source)
        TypeError))  #331 (line in Coconut source)



@pytest.mark.parametrize("tp", [tp for tp in ALL_TYPES if tp is not PixelYCbCrK8])  #335 (line in Coconut source)
def test_tiff(tp):  #336 (line in Coconut source)
    img = of_type(tp)  #337 (line in Coconut source)
    assert decodeTiff(encodeTiff(img)) == Right(img) == decodeImage(encodeTiff(img))  #338 (line in Coconut source)



def test_tiff_decoding():  #341 (line in Coconut source)
    lzw = b85decode(  #342 (line in Coconut source)
        "Nl7XISOEY4fB+ys$Q%>_1cSk$5V%w}6Ay+&AV2_|BnJeGfFm)u#CA0vjz{ED86;o;CWL{YlAr{#T`QPNQ%Tn$_{J!h%jL6~<g@@ego0p{AO#YQ"  #343 (line in Coconut source)
        + "Ls=yozz5t4n@pzw637C@4y{G2(deK8WF#2`ufgmV1@alOP_$F+RTUCp5o57jY&S3gei9FYUH})X;`rvtwA64l1rn`adBk4vH^2eP5)y)B02v^Y"  #344 (line in Coconut source)
        + "D9X&i+VeFPa}Cjv&}8%>AOaQ=6@qF28m(gZnyby`)J+%er){g->i`LeNMZ@T0B|@<;nH(snx?3nf=&N7gU;aqHV{DHQ>*~$_Bx9p7CVtqOFV`h"  #345 (line in Coconut source)
        + "e$SW5)BrD`A?PQt0q*#FeqQv@6i9x3@IF5OpYQwt8YoCYf<Ryd3j@HAObrD=5L_Jw!Vn+;av?5Y0SiM2Br^-cQ0zGm!*L8f3?Lu?3jhEC0{{U4"  #346 (line in Coconut source)
        + "000yK000320{{U4000dD000630{{a60080v000940{{U4000F5000I70{{U400062000pI1ONd5000O8000#M0{{U400093000&N0{{U4000dD"  #347 (line in Coconut source)
        + "000*O1ONd5002(`000~T0{{U400031002D!0{{U40006200000000O82mlBG")  #348 (line in Coconut source)
    assert drawn(right(decodeTiff(lzw))) == "066a54f24648bac7acaeedbc9df5e566"  #350 (line in Coconut source)
# a grey image with 4 bits for each pixel, that are 0 for white, compressed with PackBits
    entries = [  #352 (line in Coconut source)
        *[(256, 4, 1, 5), (257, 4, 1, 2), (258, 3, 1, 4), (259, 3, 1, 32773), (262, 3, 1, 0)],  #353 (line in Coconut source)
        *[(273, 4, 1, 8), (277, 3, 1, 1), (278, 4, 1, 2), (279, 4, 1, 8)]]  #354 (line in Coconut source)
    packed = bytes([254, 0x12, 2, 0xF0, 0x0F, 0x30, 0, 0])  #356 (line in Coconut source)
    ifd = pack("<H", 9) + b"".join(starmap(_coconut_partial(pack, "<HHII"), entries)) + bytes(4)  #357 (line in Coconut source)
    found = right(decodeTiff(b"II*\0" + pack("<I", 16) + packed + ifd))  #358 (line in Coconut source)
    assert list(pixels(found)) == [15 * 17 - 17 * n for n in [1, 2, 1, 2, 1, 15, 0, 0, 15, 3]]  #359 (line in Coconut source)
    assert (isinstance)(decodeTiff(b"II*\0" + pack("<I", 999)), Left)  #360 (line in Coconut source)



def test_radiance():  #363 (line in Coconut source)
    img = generateImage(lambda x, y: PixelRGBF(x / 2, y * 4.0, 0.25 if x < 5 else 64.0), 40, 3)  #364 (line in Coconut source)
    assert decodeHDR(encodeHDR(img)) == Right(img) == decodeHDR(encodeRLENewStyleHDR(img))  #365 (line in Coconut source)
    assert len(encodeRLENewStyleHDR(img)) < len(encodeHDR(img))  #366 (line in Coconut source)
    assert decodeImage(encodeHDR(img)) == Right(img)  #367 (line in Coconut source)
    old = b"#?RADIANCE\nFORMAT=32-bit_rle_rgbe\n\n-Y 1 +X 6\n" + bytes([128, 0, 0, 129, 1, 1, 1, 4, 0, 128, 0, 129])  #368 (line in Coconut source)
    assert (list)((pixels)(right(decodeHDR(old)))) == [PixelRGBF(1.0, 0.0, 0.0),] * 5 + [PixelRGBF(0.0, 1.0, 0.0),]  #369 (line in Coconut source)
    assert decodeHDR(b"#?RADIANCE\nFORMAT=other\n\n-Y 1 +X 6\n") == Left("Unrecognized Radiance format")  #370 (line in Coconut source)


# Palettes:



def test_palettize():  #376 (line in Coconut source)
    img = of_type(PixelRGB8)  #377 (line in Coconut source)
    indices, palette = palettize(PaletteOptions(MedianMeanCut(), False, 16), img)  #378 (line in Coconut source)
    assert palette.imageWidth <= 16 and max(pixels(indices)) < palette.imageWidth  #379 (line in Coconut source)
# each pixel has the nearest color
    colors = list(pixels(palette))  #381 (line in Coconut source)

    @_coconut_tco  #383 (line in Coconut source)
    def distance(p: T.Any, q: T.Any) -> int:  #383 (line in Coconut source)
        return _coconut_tail_call_of(sum)(((a - b)**2 for a, b in zip(p, q)))  #383 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(distance, None, lambda: {"T": lambda: T, "int": lambda: int})  #383 (line in Coconut source)


    assert all(  #384 (line in Coconut source)
        (distance(colors[i], px) == min((distance(color, px) for color in colors))  #385 (line in Coconut source)
        for i, px in zip(pixels(indices), pixels(img))))  #386 (line in Coconut source)
    uniform = palettize(PaletteOptions(Uniform(), True, 8), img)[1]  #388 (line in Coconut source)
    assert set(pixels(uniform)) == {PixelRGB8(r, g, b) for r in (0, 128) for g in (0, 128) for b in (0, 128)}  #389 (line in Coconut source)
# as many colors as there are is enough
    few = generateImage(lambda x, y: PixelRGB8(x, 0, y), 5, 5)  #391 (line in Coconut source)
    exact, used = palettize(defaultPaletteOptions, few)  #392 (line in Coconut source)
    assert [list(pixels(used))[i] for i in pixels(exact)] == list(pixels(few))  #393 (line in Coconut source)
    assert palettize(PaletteOptions(MedianMeanCut(), False, 1), few)[1] == imageFrom(1, 1, [PixelRGB8(2, 0, 2),])  #394 (line in Coconut source)
    assert (isinstance)(raised(lambda: palettize(PaletteOptions(MedianMeanCut(), False, 257), few)), ValueError)  #395 (line in Coconut source)



def test_palettize_with_alpha():  #398 (line in Coconut source)
    clear = generateImage(lambda x, y: PixelRGBA8(x * 50, 0, y, 255 if x else 0), 4, 3)  #399 (line in Coconut source)
    frames = palettizeWithAlpha([(5, clear),], DisposalRestoreBackground())  #400 (line in Coconut source)
    spec = GifEncode(4, 3, nothing, nothing, LoopingForever(), frames)  #401 (line in Coconut source)
    found = right(decodeGif(right(encodeComplexGifImage(spec))))  #402 (line in Coconut source)
    assert [px if px.a else None for px in pixels(found)] == [px if px.a else None for px in pixels(clear)]  #403 (line in Coconut source)


# Metadata:



def test_metadata():  #409 (line in Coconut source)
    metas = insert(Title(), "Sunset", mkDpiMetadata(300))  #410 (line in Coconut source)
    assert (lookup(Title(), metas), lookup(DpiX(), metas), lookup(Author(), metas)) == (  #411 (line in Coconut source)
        Just("Sunset"), Just(300), nothing)  #412 (line in Coconut source)
    assert delete(Title(), metas) == mkDpiMetadata(300)  #414 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(Metadatas({Title(): "a"}), Metadatas({Title(): "b", Gamma(): 1.0})) == Metadatas(  #415 (line in Coconut source)
        {Title(): "b", Gamma(): 1.0})  #416 (line in Coconut source)
    assert dotsPerMeterToDotPerInch(dotPerInchToDotsPerMeter(300)) == 300  #418 (line in Coconut source)
    assert lookup(Width(), basicMetadata(SourcePng(), 3, 4)) == Just(3)  #419 (line in Coconut source)



def test_metadata_in_files():  #422 (line in Coconut source)
    metas = Metadatas({  #423 (line in Coconut source)
        DpiX(): 300,  #424 (line in Coconut source)
        DpiY(): 150,  #425 (line in Coconut source)
        Author(): "me",  #426 (line in Coconut source)
        ExifKey(ExifTag.TagOrientation): ExifShort(6),  #427 (line in Coconut source)
        ExifKey(0x829A): ExifRational(1, 60)})  #428 (line in Coconut source)
    _, in_jpeg = right(decodeJpegWithMetadata(encodeDirectJpegAtQualityWithMetadata(50, metas, of_type(PixelCMYK8))))  #430 (line in Coconut source)
    assert [lookup(key, in_jpeg) for key in metas] == [Just(value) for value in metas.values()]  #431 (line in Coconut source)
    texts = Metadatas({Title(): "Été", Unknown("Mood"): "happy", Gamma(): 0.5})  #432 (line in Coconut source)
    _, in_png = right(decodePngWithMetadata(encodePngWithMetadata(texts, photo)))  #433 (line in Coconut source)
    assert [lookup(key, in_png) for key in (*texts, Height())] == [Just("Été"), Just("happy"), Just(0.5), Just(13)]  #434 (line in Coconut source)
    _, in_bitmap = right(decodeImageWithMetadata(encodeBitmapWithMetadata(mkDpiMetadata(72), of_type(PixelRGB8))))  #435 (line in Coconut source)
    assert lookup(DpiX(), in_bitmap) == Just(72)  #436 (line in Coconut source)


# Any format:



@pytest.mark.parametrize("tp", ALL_TYPES)  #442 (line in Coconut source)
def test_saving(tp, tmp_path):  #443 (line in Coconut source)
    img = of_type(tp)  #444 (line in Coconut source)
    path = str(tmp_path / "img")  #445 (line in Coconut source)
    savers = [saveBmpImage, savePngImage, saveTgaImage, saveTiffImage, saveRadianceImage, _coconut_partial(saveJpgImage, 90)]  #446 (line in Coconut source)

    def saved(saver: T.Any) -> (_coconut.typing.Tuple[int, int]):  #448 (line in Coconut source)
        unsafePerformIO(saver(path, img))  #449 (line in Coconut source)
        found = right(unsafePerformIO(readImage(path)))  #450 (line in Coconut source)
        return (found.imageWidth, found.imageHeight)  #451 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(saved, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "int": lambda: int})  #448 (line in Coconut source)


    assert [saved(saver) for saver in savers] == [(20, 13),] * 6  #453 (line in Coconut source)
    assert unsafePerformIO(right(saveGifImage(path, img))) == ()  #454 (line in Coconut source)
    assert right(unsafePerformIO(readGif(path))).imageWidth == 20  #455 (line in Coconut source)



def test_kept_colors():  #458 (line in Coconut source)
    img = of_type(PixelRGB8)  #459 (line in Coconut source)
    assert decodePng(imageToPng(of_type(PixelRGBF))) == Right(convertImage(PixelRGB8, of_type(PixelRGBF)))  #460 (line in Coconut source)
    assert right(decodeGif(right(imageToGif(img)))).pixelType is PixelRGB8  #461 (line in Coconut source)
    assert right(decodeJpeg(imageToJpg(90, of_type(PixelYA16)))).pixelType is Pixel8  #462 (line in Coconut source)



def test_reading(tmp_path):  #465 (line in Coconut source)
    path = str(tmp_path / "img")  #466 (line in Coconut source)
    img = of_type(PixelRGB8)  #467 (line in Coconut source)
    assert unsafePerformIO(writePng(path, img)) == ()  #468 (line in Coconut source)
    assert unsafePerformIO(readPng(path)) == unsafePerformIO(readImage(path)) == Right(img)  #469 (line in Coconut source)
    assert right(unsafePerformIO(readImageWithMetadata(path)))[0] == img  #470 (line in Coconut source)
    assert (isinstance)(unsafePerformIO(readJpeg(path)), Left)  #471 (line in Coconut source)
    _coconut_case_match_to_1 = unsafePerformIO(readImage(str(tmp_path / "missing")))  #472 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #473 (line in Coconut source)
    if TYPE_CHECKING:  #473 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #473 (line in Coconut source)
        _coconut_match_set_name_problem = _coconut_sentinel  #473 (line in Coconut source)
        problem = _coconut_sentinel  #473 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Left):  #473 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #473 (line in Coconut source)
        if _coconut_match_temp_6 is not None:  #473 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut_match_temp_6[0]  #473 (line in Coconut source)
            _coconut_case_match_check_1 = True  #473 (line in Coconut source)
    if _coconut_case_match_check_1:  #473 (line in Coconut source)
        problem = _coconut_match_set_name_problem  #473 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #473 (line in Coconut source)
        assert "No such file" in problem, _coconut_assert_msg('"No such file" in problem', 'problem', problem)  #474 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #475 (line in Coconut source)
        if TYPE_CHECKING:  #475 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #475 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Right):  #475 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #475 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #475 (line in Coconut source)
                _coconut_case_match_check_1 = True  #475 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #475 (line in Coconut source)
            pytest.fail("found a file that isn't there")  #476 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #472 (line in Coconut source)
        if TYPE_CHECKING:  #472 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #472 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #472 (line in Coconut source)
                _coconut.match_already_handled()  #472 (line in Coconut source)
            else:  #472 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #472 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #472 (line in Coconut source)

    all_problems = str(decodeImage(b"no image"))  #477 (line in Coconut source)
    assert "Cannot load file" in all_problems and "Jpeg " in all_problems and "TGA " in all_problems  #478 (line in Coconut source)
