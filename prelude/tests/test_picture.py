#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xac1597a1

# Compiled with Coconut version 3.4.0-post_dev144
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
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
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Codec.Picture")  # NOQA  #14 (line in Coconut source)
from prelude.Codec.Picture import *  # NOQA  #14 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA  #14 (line in Coconut source)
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
    lambda x, y: PixelRGBA8(x * 12, y * 19, x * y * 3 % 256, 255)  #86 (line in Coconut source)
    if (x - 9)**2 + (y - 6)**2 > 16  #87 (line in Coconut source)
    else PixelRGBA8(250, 240 - x * 5, 20, 100 + y),  #88 (line in Coconut source)
    20,  #89 (line in Coconut source)
    13)  #90 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def of_type(tp: T.Any) -> Image[T.Any]:  #94 (line in Coconut source)
    return _coconut_tail_call_of(convertImage)(tp, photo)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(of_type)  #94 (line in Coconut source)


def right(found: Either[str, T.Any]) -> T.Any:  #97 (line in Coconut source)
    _coconut_case_match_to_0 = found  #98 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #99 (line in Coconut source)
    if TYPE_CHECKING:  #99 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #99 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #99 (line in Coconut source)
        x = _coconut.unmatched  #99 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #99 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #99 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #99 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #99 (line in Coconut source)
            _coconut_case_match_check_0 = True  #99 (line in Coconut source)
    if _coconut_case_match_check_0:  #99 (line in Coconut source)
        x = _coconut_match_set_name_x  #99 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #99 (line in Coconut source)
        return x  #100 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #101 (line in Coconut source)
        if TYPE_CHECKING:  #101 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #101 (line in Coconut source)
            assert not _coconut.isinstance(found, _coconut.unhandled_data_type(Right, 1)[0] or Right)  #101 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut.unmatched  #101 (line in Coconut source)
            problem = _coconut.unmatched  #101 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #101 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #101 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #101 (line in Coconut source)
                _coconut_match_set_name_problem = _coconut_match_temp_1[0]  #101 (line in Coconut source)
                _coconut_case_match_check_0 = True  #101 (line in Coconut source)
        if _coconut_case_match_check_0:  #101 (line in Coconut source)
            problem = _coconut_match_set_name_problem  #101 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #101 (line in Coconut source)
            if TYPE_CHECKING:  #101 (line in Coconut source)
                assert _coconut.isinstance(found, Left)  #101 (line in Coconut source)
            pytest.fail(problem)  #102 (line in Coconut source)


        else:  #98 (line in Coconut source)
            if TYPE_CHECKING:  #98 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #98 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #98 (line in Coconut source)
                    _coconut.match_already_handled()  #98 (line in Coconut source)
                else:  #98 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #98 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #98 (line in Coconut source)
                assert not _coconut.isinstance(found, _coconut.unhandled_data_type(Left, 1)[0] or Left)  #98 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(right)  #97 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def drawn(img: Image[T.Any]) -> str:  #105 (line in Coconut source)
    return _coconut_tail_call_of(md5(convertRGBA8(img).imageData).hexdigest)()  #105 (line in Coconut source)


# Images:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn)  #105 (line in Coconut source)


def test_images():  #111 (line in Coconut source)
    img = generateImage(lambda x, y: PixelRGB8(x, y, 128), 4, 3)  #112 (line in Coconut source)
    assert (img.imageWidth, img.imageHeight, img.pixelType) == (4, 3, PixelRGB8)  #113 (line in Coconut source)
    assert pixelAt(img, 3, 2) == PixelRGB8(3, 2, 128)  #114 (line in Coconut source)
    assert (isinstance)(raised(lambda: pixelAt(img, 4, 0)), IndexError)  #115 (line in Coconut source)
    assert list(pixels(img))[:2] == [PixelRGB8(0, 0, 128), PixelRGB8(1, 0, 128)]  #116 (line in Coconut source)
    assert imageFrom(4, 3, pixels(img)) == img  #117 (line in Coconut source)
    @_coconut_tco  #118 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #118 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #118 (line in Coconut source)
        if TYPE_CHECKING:  #118 (line in Coconut source)
            _coconut_match_set_name_r = _coconut.unmatched  #118 (line in Coconut source)
            _coconut_match_set_name_g = _coconut.unmatched  #118 (line in Coconut source)
            _coconut_match_set_name_b = _coconut.unmatched  #118 (line in Coconut source)
            r = _coconut.unmatched  #119 (line in Coconut source)
            g = _coconut.unmatched  #119 (line in Coconut source)
            b = _coconut.unmatched  #119 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #118 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #118 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #118 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (PixelRGB8(r, g, b))', _coconut_match_args, _coconut_match_kwargs)  #118 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_args[0]  #118 (line in Coconut source)
        if not (  #118 (line in Coconut source)
            _coconut.isinstance(_coconut_match_temp_2, PixelRGB8 if TYPE_CHECKING or _coconut_type(PixelRGB8) is _coconut_type else  #119 (line in Coconut source)
            _coconut_checkable(PixelRGB8))):  #121 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (PixelRGB8(r, g, b))', _coconut_match_args, _coconut_match_kwargs)  #118 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, PixelRGB8, 'PixelRGB8', 3)  # type: _coconut_matched_fields  #118 (line in Coconut source)
        if _coconut_match_temp_3 is None:  #118 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (PixelRGB8(r, g, b))', _coconut_match_args, _coconut_match_kwargs, (_coconut_match_temp_2, PixelRGB8, 'PixelRGB8', 3, ()))  #118 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_match_temp_3[0]  #118 (line in Coconut source)
        _coconut_match_set_name_g = _coconut_match_temp_3[1]  #118 (line in Coconut source)
        _coconut_match_set_name_b = _coconut_match_temp_3[2]  #118 (line in Coconut source)
        if _coconut_match_kwargs:  #118 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (PixelRGB8(r, g, b))', _coconut_match_args, _coconut_match_kwargs)  #118 (line in Coconut source)
        r = _coconut_match_set_name_r  #118 (line in Coconut source)
        g = _coconut_match_set_name_g  #118 (line in Coconut source)
        b = _coconut_match_set_name_b  #118 (line in Coconut source)
        return _coconut_tail_call_of(PixelRGB8)(b, g, r)  #119 (line in Coconut source)

    assert (  #118 (line in Coconut source)
        (pixelAt)(  #120 (line in Coconut source)
        pixelMap((_coconut_lambda_0), img)  #119 (line in Coconut source)
        , 3, 1)  #120 (line in Coconut source)
        == PixelRGB8(128, 1, 3))  #121 (line in Coconut source)
    assert (list)((pixels)(pixelMapXY(lambda x, y, _: x * y, img))) == [  #123 (line in Coconut source)
        0, 0, 0, 0, 0, 1, 2, 3, 0, 2, 4, 6]  #124 (line in Coconut source)
    assert pixelFold(lambda n, x, y, px: n + x + y + px.b, 0, img) == 12 * 128 + 18 + 12  #126 (line in Coconut source)
    assert (  #127 (line in Coconut source)
        pixelFoldM(lambda n, x, _, px: Just(n + px.r) if x < 4 else nothing, 0, img)  #128 (line in Coconut source)
        == Just(18))  #129 (line in Coconut source)
    assert pixelFoldMap(lambda px: Sum(px.g), img) == Sum(12)  #131 (line in Coconut source)
    assert generateFoldImage(lambda n, x, y: (n + 1, n), 5, 2, 2) == (  #132 (line in Coconut source)
        9, imageFrom(2, 2, [5, 6, 7, 8]))  #133 (line in Coconut source)
    assert withImage(2, 1, lambda x, y: Just(x) if y == 0 else nothing) == Just(  #135 (line in Coconut source)
        imageFrom(2, 1, [0, 1]))  #136 (line in Coconut source)
    assert withImage(2, 2, lambda x, y: Just(x) if y == 0 else nothing) == nothing  #138 (line in Coconut source)
    planes = [extractComponent(PlaneGreen(), img),] * 3  #139 (line in Coconut source)
    assert (pixelAt)(zipPixelComponent3(lambda a, b, c: a + b * c, *planes), 0, 2) == 6  #140 (line in Coconut source)



def test_conversions():  #143 (line in Coconut source)
    assert convertPixel(Pixel8, PixelRGB8(255, 255, 255)) == 255  #144 (line in Coconut source)
    assert convertPixel(PixelRGB16, PixelRGB8(255, 1, 0)) == PixelRGB16(65535, 257, 0)  #145 (line in Coconut source)
    assert convertPixel(PixelRGBA8, PixelRGB8(1, 2, 3)) == PixelRGBA8(1, 2, 3, 255)  #146 (line in Coconut source)
    assert convertPixel(PixelRGB8, PixelRGBF(1.0, 0.5, 7.0)) == PixelRGB8(255, 127, 255)  #147 (line in Coconut source)
    assert convertPixel(PixelYCbCr8, PixelRGB8(255, 255, 255)) == PixelYCbCr8(  #148 (line in Coconut source)
        255, 128, 128)  #149 (line in Coconut source)
    assert convertPixel(PixelRGB8, PixelCMYK8(255, 0, 0, 0)) == PixelRGB8(0, 255, 255)  #151 (line in Coconut source)
    # from any type to any other, where white stays white
    white = [convertPixel(tp, PixelRGB8(255, 255, 255)) for tp in ALL_TYPES]  #153 (line in Coconut source)
    assert all(  #154 (line in Coconut source)
        (convertPixel(PixelRGB8, convertPixel(tp, px)) == PixelRGB8(255, 255, 255)  #155 (line in Coconut source)
        for px in white  #156 (line in Coconut source)
        for tp in ALL_TYPES))  #157 (line in Coconut source)
    assert dropAlphaLayer(photo) == of_type(PixelRGB8)  #159 (line in Coconut source)
    assert pixelAt(extractComponent(PlaneAlpha(), photo), 9, 6) == 106  #160 (line in Coconut source)
    assert raised(lambda: extractComponent(PlaneAlpha(), of_type(PixelRGB8))) is not None  #161 (line in Coconut source)
    assert computeLuma(PixelRGB8(100, 100, 100)) == 100  #162 (line in Coconut source)
    assert (  #163 (line in Coconut source)
        pixelAt(gammaCorrection(2.0, imageFrom(1, 1, [0.25,], like=PixelF)), 0, 0) == 0.5)  #164 (line in Coconut source)
    bright = imageFrom(2, 1, [PixelRGBF(4.0, 4.0, 4.0), PixelRGBF(0.0, 0.0, 0.0)])  #166 (line in Coconut source)
    assert abs(pixelAt(toneMapping(1.0, bright), 0, 0).r - 2.5) < 1e-6  #167 (line in Coconut source)



def test_mixing():  #170 (line in Coconut source)
    average = lambda _, a, b: (a + b) // 2  #171 (line in Coconut source)
    assert mixWith(average, PixelRGB8(0, 10, 20), PixelRGB8(10, 20, 40)) == PixelRGB8(  #172 (line in Coconut source)
        5, 15, 30)  #173 (line in Coconut source)
    assert mixWithAlpha(average, max, PixelYA8(0, 10), PixelYA8(10, 20)) == PixelYA8(  #175 (line in Coconut source)
        5, 20)  #176 (line in Coconut source)
    assert colorMap(lambda x: 255 - x, PixelRGB8(0, 5, 255)) == PixelRGB8(255, 250, 0)  #178 (line in Coconut source)
    assert (pixelOpacity(PixelRGBA8(1, 2, 3, 4)), pixelOpacity(PixelRGB8(1, 2, 3))) == (  #179 (line in Coconut source)
        4, 255)  #180 (line in Coconut source)



def test_lens():  #184 (line in Coconut source)
    img = imageFrom(2, 2, [1, 2, 3, 4])  #185 (line in Coconut source)
    assert toListOf(imagePixels, img) == [1, 2, 3, 4]  #186 (line in Coconut source)
    assert over(imagePixels, _coconut_partial((_coconut.operator.mul), 2), img) == imageFrom(2, 2, [2, 4, 6, 8])  #187 (line in Coconut source)
    assert iover(imageIPixels, lambda at, px: px if at == (1, 0) else 0, img) == imageFrom(  #188 (line in Coconut source)
        2, 2, [0, 2, 0, 0])  #189 (line in Coconut source)
    assert sumOf(imagePixels, img) == 10  #191 (line in Coconut source)



def test_mutable():  #194 (line in Coconut source)
    @do  #195 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "Image": lambda: not TYPE_CHECKING and Image, "T": lambda: not TYPE_CHECKING and T})  #196 (line in Coconut source)
    async def painted() -> IO[(_coconut.typing.Tuple[Image[T.Any], Image[T.Any]])]:  #196 (line in Coconut source)
        img = await createMutableImage(3, 2, PixelRGB8(1, 1, 1))  #197 (line in Coconut source)
        await writePixel(img, 2, 1, PixelRGB8(9, 8, 7))  #198 (line in Coconut source)
        px = await readPixel(img, 2, 1)  #199 (line in Coconut source)
        before = await freezeImage(img)  #200 (line in Coconut source)
        await fillImageWith(img, px)  #201 (line in Coconut source)
        after = await freezeImage(img)  #202 (line in Coconut source)
        return pure((before, after))  #203 (line in Coconut source)


    before, after = unsafePerformIO(painted())  #205 (line in Coconut source)
    assert list(pixels(before)) == [PixelRGB8(1, 1, 1),] * 5 + [PixelRGB8(9, 8, 7),]  #206 (line in Coconut source)
    assert set(pixels(after)) == {PixelRGB8(9, 8, 7)}  #207 (line in Coconut source)


# Formats:



@pytest.mark.parametrize(  #213 (line in Coconut source)
    "tp", [  #214 (line in Coconut source)
        Pixel8,  #216 (line in Coconut source)
        Pixel16,  #217 (line in Coconut source)
        PixelYA8,  #218 (line in Coconut source)
        PixelYA16,  #219 (line in Coconut source)
        PixelRGB8,  #220 (line in Coconut source)
        PixelRGB16,  #221 (line in Coconut source)
        PixelRGBA8,  #222 (line in Coconut source)
        PixelRGBA16])  #223 (line in Coconut source)
def test_png(tp):  #226 (line in Coconut source)
    img = of_type(tp)  #227 (line in Coconut source)
    assert (  #228 (line in Coconut source)
        decodePng(encodePng(img))  #229 (line in Coconut source)
        == Right(img)  #230 (line in Coconut source)
        == decodeImage(right(encodeDynamicPng(img))))  #231 (line in Coconut source)



def test_png_details():  #235 (line in Coconut source)
    assert (isinstance)(raised(lambda: encodePng(of_type(PixelCMYK8))), TypeError)  #236 (line in Coconut source)
    palette = imageFrom(  #237 (line in Coconut source)
        3, 1, [PixelRGB8(255, 0, 0), PixelRGB8(0, 255, 0), PixelRGB8(0, 0, 255)])  #238 (line in Coconut source)
    img = imageFrom(3, 2, [0, 1, 2, 2, 1, 0])  #240 (line in Coconut source)
    encoded = right(encodePalettedPng(palette, img))  #241 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #242 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #242 (line in Coconut source)
        if TYPE_CHECKING:  #242 (line in Coconut source)
            _coconut_match_set_name_r = _coconut.unmatched  #242 (line in Coconut source)
            _coconut_match_set_name_g = _coconut.unmatched  #242 (line in Coconut source)
            _coconut_match_set_name_b = _coconut.unmatched  #242 (line in Coconut source)
            r = _coconut.unmatched  #244 (line in Coconut source)
            g = _coconut.unmatched  #244 (line in Coconut source)
            b = _coconut.unmatched  #244 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #242 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #242 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #242 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (PixelRGB8(r, g, b))', _coconut_match_args, _coconut_match_kwargs)  #242 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_args[0]  #242 (line in Coconut source)
        if not (  #242 (line in Coconut source)
                _coconut.isinstance(_coconut_match_temp_4, PixelRGB8 if TYPE_CHECKING or _coconut_type(PixelRGB8) is _coconut_type else _coconut_checkable(PixelRGB8))):  #244 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (PixelRGB8(r, g, b))', _coconut_match_args, _coconut_match_kwargs)  #242 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, PixelRGB8, 'PixelRGB8', 3)  # type: _coconut_matched_fields  #242 (line in Coconut source)
        if _coconut_match_temp_5 is None:  #242 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (PixelRGB8(r, g, b))', _coconut_match_args, _coconut_match_kwargs, (_coconut_match_temp_4, PixelRGB8, 'PixelRGB8', 3, ()))  #242 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_match_temp_5[0]  #242 (line in Coconut source)
        _coconut_match_set_name_g = _coconut_match_temp_5[1]  #242 (line in Coconut source)
        _coconut_match_set_name_b = _coconut_match_temp_5[2]  #242 (line in Coconut source)
        if _coconut_match_kwargs:  #242 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (PixelRGB8(r, g, b))', _coconut_match_args, _coconut_match_kwargs)  #242 (line in Coconut source)
        r = _coconut_match_set_name_r  #242 (line in Coconut source)
        g = _coconut_match_set_name_g  #242 (line in Coconut source)
        b = _coconut_match_set_name_b  #242 (line in Coconut source)
        return (g + 2 * b) // 255  #244 (line in Coconut source)

    assert (  #242 (line in Coconut source)
        pixelMap(  #243 (line in Coconut source)
            (_coconut_lambda_1),  #244 (line in Coconut source)
            convertRGB8(right(decodePng(encoded))))  #245 (line in Coconut source)
        == img)  #247 (line in Coconut source)
    assert (isinstance)(encodePalettedPng(palette, imageFrom(1, 1, [3,])), Left)  #249 (line in Coconut source)
    assert (isinstance)(decodePng(b"what?"), Left)  #250 (line in Coconut source)
    assert (isinstance)(decodePng(encodePng(img)[:-30]), Left)  #251 (line in Coconut source)
    # a byte that's wrong somewhere
    assert (isinstance)(decodePng(encodePng(img).replace(b"IDATx", b"IDATy")), Left)  #253 (line in Coconut source)



def test_interlaced_png():  #256 (line in Coconut source)
    # (the pixels are in seven passes, each filling in more of the image)
    passes = [  #258 (line in Coconut source)
        (0, 0, 8, 8),  #259 (line in Coconut source)
        (4, 0, 8, 8),  #260 (line in Coconut source)
        (0, 4, 4, 8),  #261 (line in Coconut source)
        (2, 0, 4, 4),  #262 (line in Coconut source)
        (0, 2, 2, 4),  #263 (line in Coconut source)
        (1, 0, 2, 2),  #264 (line in Coconut source)
        (0, 1, 1, 2)]  #265 (line in Coconut source)
    img = generateImage(lambda x, y: x * 20 + y, 9, 7)  #267 (line in Coconut source)
    rows = [  #268 (line in Coconut source)
        bytes([0, *(pixelAt(img, x, y) for x in range(left, 9, across))])  #269 (line in Coconut source)
        for left, top, across, down in passes  #270 (line in Coconut source)
        for y in range(top, 7, down)  #271 (line in Coconut source)
        if left < 9]  #272 (line in Coconut source)
    chunks = [  #274 (line in Coconut source)
        (b"IHDR", pack(">IIBBBBB", 9, 7, 8, 0, 0, 0, 1)),  #275 (line in Coconut source)
        (b"IDAT", zlib.compress(b"".join(rows))),  #276 (line in Coconut source)
        (b"IEND", b"")]  #277 (line in Coconut source)
    contents = b"".join(  #279 (line in Coconut source)
        (pack(">I", len(inside)) + kind + inside + pack(">I", zlib.crc32(kind + inside))  #280 (line in Coconut source)
        for kind, inside in chunks))  #281 (line in Coconut source)
    assert decodePng(b"\x89PNG\r\n\x1a\n" + contents) == Right(img)  #283 (line in Coconut source)



@pytest.mark.parametrize("tp", [Pixel8, PixelRGB8, PixelRGBA8])  #286 (line in Coconut source)
def test_bitmap_and_tga(tp):  #287 (line in Coconut source)
    img = of_type(tp)  #288 (line in Coconut source)
    assert convertImage(tp, right(decodeBitmap(encodeBitmap(img)))) == img  #289 (line in Coconut source)
    assert decodeBitmap(encodeBitmap(img)) == decodeImage(  #290 (line in Coconut source)
        right(encodeDynamicBitmap(img)))  #291 (line in Coconut source)
    assert decodeTga(encodeTga(img)) == Right(img) == decodeImage(encodeTga(img))  #293 (line in Coconut source)



def test_compressed_bitmap():  #296 (line in Coconut source)
    palette = b"".join((bytes([i, i, i, 0]) for i in range(4)))  #297 (line in Coconut source)
    # two 1s, then 3, 2, 3 (with one byte of padding); the end of a line; move by 1; four 2s; the end
    runs = bytes([2, 1, 0, 3, 3, 2, 3, 0, 0, 0, 0, 2, 1, 0, 4, 2, 0, 1])  #299 (line in Coconut source)
    head = pack("<IiiHHIIiiII", 40, 5, 2, 1, 8, 1, len(runs), 0, 0, 4, 0)  #300 (line in Coconut source)
    contents = (  #301 (line in Coconut source)
        b"BM"  #302 (line in Coconut source)
        + pack("<IHHI", 14 + 40 + 16 + len(runs), 0, 0, 14 + 40 + 16)  #303 (line in Coconut source)
        + head  #304 (line in Coconut source)
        + palette  #305 (line in Coconut source)
        + runs)  #306 (line in Coconut source)
    assert (list)((pixels)(convertImage(Pixel8, right(decodeBitmap(contents))))) == [  #308 (line in Coconut source)
        0, 2, 2, 2, 2, 1, 1, 3, 2, 3]  #309 (line in Coconut source)



def test_compressed_tga():  #313 (line in Coconut source)
    # three of one color, then two others, upside down
    runs = bytes([0x82, 1, 2, 3, 0x02, 4, 5, 6, 7, 8, 9, 10, 11, 12])  #315 (line in Coconut source)
    found = right(  #316 (line in Coconut source)
        decodeTga(bytes([0, 0, 10, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0, 2, 0, 24, 0]) + runs))  #317 (line in Coconut source)
    assert list(pixels(found)) == [  #319 (line in Coconut source)
        *[PixelRGB8(6, 5, 4), PixelRGB8(9, 8, 7), PixelRGB8(12, 11, 10)],  #320 (line in Coconut source)
        *[PixelRGB8(3, 2, 1),] * 3]  #321 (line in Coconut source)



def test_gif():  #325 (line in Coconut source)
    grey = of_type(Pixel8)  #326 (line in Coconut source)
    assert decodeGif(encodeGifImage(grey)).__fmap__(_coconut_partial(convertImage, Pixel8)) == Right(grey)  #327 (line in Coconut source)
    few = generateImage(lambda x, y: PixelRGB8(x // 5 * 60, y // 4 * 60, 9), 20, 13)  #328 (line in Coconut source)
    assert decodeGif(right(encodeColorReducedGifImage(few))) == Right(few)  #329 (line in Coconut source)
    assert (  #330 (line in Coconut source)
        decodeGifImages(right(encodeGifAnimation(7, LoopingForever(), [few, few])))  #331 (line in Coconut source)
        == Right([few, few]))  #332 (line in Coconut source)
    assert (  #334 (line in Coconut source)
        getDelaysGifImages(right(encodeGifAnimation(7, LoopingNever(), [few, few])))  #335 (line in Coconut source)
        == Right([7, 7]))  #336 (line in Coconut source)
    assert encodeGifImages(LoopingForever(), []) == Left("No image in list")  #338 (line in Coconut source)
    # everything about a file can be damaged
    contents = right(encodeColorReducedGifImage(few))  #340 (line in Coconut source)
    assert all(  #341 (line in Coconut source)
        ((isinstance)(decodeGif(contents[:n]), (Left, Right)) for n in range(len(contents))))  #342 (line in Coconut source)



def test_gif_disposal():  #346 (line in Coconut source)
    palette = Just(imageFrom(4, 1, [PixelRGB8(i, i, i) for i in range(4)]))  #347 (line in Coconut source)

    @_coconut_tco  #349 (line in Coconut source)
    def frame(at: int, colors: _coconut.typing.Sequence[int], disposal: T.Any) -> GifFrame:  #349 (line in Coconut source)
        return _coconut_tail_call_of(GifFrame)(at, 0, nothing, Just(3), 5, disposal, imageFrom(len(colors), 1, colors))  #350 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(frame, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut, "T": lambda: T, "GifFrame": lambda: GifFrame})  #349 (line in Coconut source)


    def shown(disposal: T.Any) -> T.List[T.Any]:  #352 (line in Coconut source)
        frames = [  #353 (line in Coconut source)
            frame(0, [1, 1, 1], DisposalAny()),  #354 (line in Coconut source)
            frame(1, [2, 3], disposal),  #355 (line in Coconut source)
            frame(0, [2, 3, 3], DisposalAny())]  #356 (line in Coconut source)
        spec = GifEncode(3, 1, palette, Just(0), LoopingRepeat(2), frames)  #358 (line in Coconut source)
        found = right(decodeGifImages(right(encodeComplexGifImage(spec))))  #359 (line in Coconut source)
        return [[(px.r, px.a) for px in pixels(convertRGBA8(img))] for img in found]  #360 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(shown, None, lambda: {"T": lambda: T})  #352 (line in Coconut source)


    first, second = [(1, 255),] * 3, [(1, 255), (2, 255), (1, 255)]  #362 (line in Coconut source)
    assert shown(DisposalAny()) == [first, second, [(2, 255), (2, 255), (1, 255)]]  #363 (line in Coconut source)
    assert shown(DisposalRestorePrevious()) == [  #364 (line in Coconut source)
        first, second, [(2, 255), (1, 255), (1, 255)]]  #365 (line in Coconut source)
    cleared = shown(DisposalRestoreBackground())  #367 (line in Coconut source)
    assert cleared[:2] == [first, second]  #368 (line in Coconut source)
    assert (cleared[2][0], [a for _, a in cleared[2][1:]]) == ((2, 255), [0, 0])  #369 (line in Coconut source)



@pytest.mark.parametrize(  #372 (line in Coconut source)
    "contents",  #373 (line in Coconut source)
    [b"", b"a", b"ab" * 3000, bytes(range(256)) * 40, zlib.compress(bytes(5000)) * 99])  #374 (line in Coconut source)
def test_lzw(contents):  #376 (line in Coconut source)
    assert lzw_decode(lzw_encode(contents, 8), 8, len(contents)) == contents  #377 (line in Coconut source)



BASELINE = b85decode(  #380 (line in Coconut source)
    "|JeWF01!$>Nk#wx0RR9200961|JwjV02B@n5)Ta&5)cv>6%-gAG9exu93DL^E+jHZKuk+VKt@GST61DhRc%&9Mr4R(ZFhTtf`Lw8jhBplmUDiA"  #381 (line in Coconut source)
    + "eE-`3Lje^R7akfOJ0T%Ed{ahKe0+R-e0+R-e0+R-e0+R-e0+R-e0+R-e0+R-e0+R-e0+R-e0+R-e0+R-e0+R-e0=}F01*fP4FD7a0TBQK5di}c"  #382 (line in Coconut source)
    + "0sq7R761SP000000000000000000971^>hVBM<-r0RsXD0RR9100000000335dZ@O1wj%MAu%#xae@ED02l!P0|5a50000000000000010|W&I|"  #383 (line in Coconut source)
    + "HJ?u5dZ=M00RI60000000000009C30}%ugAtGUM|Jncy0|5X65d#qbKLC@a=}VK4mfY~Ka(9naEw^;6v=m#}vQ^5_vFwFwGBzQNCyRKoirM7T4p"  #384 (line in Coconut source)
    + "t3t7CcG(t4XJP1j?54k=#29tQkxZy(f&K#p=VuIEwCNIwQ$%nkCG~Sfo&hs$V|lsN_4~Fzbx0voZ3Hy`L@5&n0VN0)PM6")  #385 (line in Coconut source)
PROGRESSIVE = b85decode(  #387 (line in Coconut source)
    "|JeWF01!$>Nk#wx0RR9200961|JwjV02B@n5)Ta&5)cv>6%-gAG9exu93DL^E+jHZKuk+VKt@GST61DhRc%&9Mr4R(ZFhTtf`Lw8jhBplmUDiA"  #388 (line in Coconut source)
    + "eE-`3Lje^R7akfOJ0T%Ed{ahKe0+R-e0+R-e0+R-e0+R-e0+R-e0+R-e0+R-e0+R-e0+R-e0+R-e0+R-e0+R-e0=}H01*fP4FD7a0TBQK5di}c"  #389 (line in Coconut source)
    + "0sq7R761SP000000000000000000651pmYU836zS0|5X4000000000000065009IA|Jncy0|5X65CaeZ00EIzP-+)7;lp@qIN$%o02vSf0s{d6"  #390 (line in Coconut source)
    + "0000000000000000s#XO5&zl%2mt{A0R;lCtus=vU`RRBC;!9%7!d#i0RaF20000000000000010udAc+5iXv0|5a)0gBdc3dy#Pjf#)|!~h!+"  #391 (line in Coconut source)
    + "00II70RR9100000000000RjLK0}>%3|Jncu0RjO5KLKZ@xrz2P)5OL$6k-4c&bMd(!~ho%00RL400000000000000001+S||Jncu0RaF8KLSQi"  #392 (line in Coconut source)
    + "|HJ?q5CH)I0s{a500000000000096IAwf~0|Jncu0RaF3KOrDmEKBYWP>x9CfS3Q;01N{G00IC50000GGco@F|HJ?n5di@K0RR910000000000"  #393 (line in Coconut source)
    + "0096IA^+L{2mu2D0Y4DtLyM9cMlp~t|HJ?q5dZ@L00RI300000000000003IAu(Zb|Jncu0RjO5KM=GM%m(WdVxVImC$jS=n1BDo02~ki0|5X6"  #394 (line in Coconut source)
    + "0{{R300000000000TDqVF=26m|Jncu0RaF3KM-oVH?zQ!g^e*6XYfd5Ye{R_%qlGOfB)G")  #395 (line in Coconut source)


def test_jpeg_decoding():  #399 (line in Coconut source)
    # both are exactly as libjpeg decodes them
    assert (  #401 (line in Coconut source)
        [drawn(right(decodeJpeg(contents))) for contents in (BASELINE, PROGRESSIVE)]  #402 (line in Coconut source)
        == ["908995445a5434f94ad597fc90e007c6",] * 2)  #403 (line in Coconut source)
    assert (isinstance)(decodeJpeg(BASELINE[:100]), Left)  #405 (line in Coconut source)
    assert (isinstance)(decodeJpeg(b"\xff\xd8"), Left)  #406 (line in Coconut source)



@pytest.mark.parametrize("tp", [Pixel8, PixelYCbCr8, PixelRGB8, PixelCMYK8])  #409 (line in Coconut source)
def test_jpeg(tp):  #410 (line in Coconut source)
    smooth = convertImage(  #411 (line in Coconut source)
        tp, generateImage(lambda x, y: PixelRGB8(x * 5, y * 8, 100), 33, 21))  #412 (line in Coconut source)

    def error(quality: int) -> float:  #415 (line in Coconut source)
        back = right(  #416 (line in Coconut source)
            decodeJpeg(  #417 (line in Coconut source)
                encodeDirectJpegAtQualityWithMetadata(quality, Metadatas(), smooth)))  #418 (line in Coconut source)
        assert (back.imageWidth, back.imageHeight, back.pixelType) == (33, 21, tp)  #421 (line in Coconut source)
        return sum((abs(a - b) for a, b in zip(back.imageData, smooth.imageData))) / len(  #422 (line in Coconut source)
            smooth.imageData)  #423 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(error, None, lambda: {"int": lambda: int, "float": lambda: float})  #415 (line in Coconut source)


    assert error(95) < 1.5  #426 (line in Coconut source)
    assert error(95) < error(20) < 12  #427 (line in Coconut source)
    assert (  #428 (line in Coconut source)
        (isinstance)(  #434 (line in Coconut source)
        raised(  #429 (line in Coconut source)
            lambda: encodeDirectJpegAtQualityWithMetadata(  #430 (line in Coconut source)
                50, Metadatas(), of_type(PixelRGBA8))),  #431 (line in Coconut source)
        TypeError))  #434 (line in Coconut source)



@pytest.mark.parametrize("tp", [tp for tp in ALL_TYPES if tp is not PixelYCbCrK8])  #438 (line in Coconut source)
def test_tiff(tp):  #439 (line in Coconut source)
    img = of_type(tp)  #440 (line in Coconut source)
    assert decodeTiff(encodeTiff(img)) == Right(img) == decodeImage(encodeTiff(img))  #441 (line in Coconut source)



def test_tiff_decoding():  #444 (line in Coconut source)
    lzw = b85decode(  #445 (line in Coconut source)
        "Nl7XISOEY4fB+ys$Q%>_1cSk$5V%w}6Ay+&AV2_|BnJeGfFm)u#CA0vjz{ED86;o;CWL{YlAr{#T`QPNQ%Tn$_{J!h%jL6~<g@@ego0p{AO#YQ"  #446 (line in Coconut source)
        + "Ls=yozz5t4n@pzw637C@4y{G2(deK8WF#2`ufgmV1@alOP_$F+RTUCp5o57jY&S3gei9FYUH})X;`rvtwA64l1rn`adBk4vH^2eP5)y)B02v^Y"  #447 (line in Coconut source)
        + "D9X&i+VeFPa}Cjv&}8%>AOaQ=6@qF28m(gZnyby`)J+%er){g->i`LeNMZ@T0B|@<;nH(snx?3nf=&N7gU;aqHV{DHQ>*~$_Bx9p7CVtqOFV`h"  #448 (line in Coconut source)
        + "e$SW5)BrD`A?PQt0q*#FeqQv@6i9x3@IF5OpYQwt8YoCYf<Ryd3j@HAObrD=5L_Jw!Vn+;av?5Y0SiM2Br^-cQ0zGm!*L8f3?Lu?3jhEC0{{U4"  #449 (line in Coconut source)
        + "000yK000320{{U4000dD000630{{a60080v000940{{U4000F5000I70{{U400062000pI1ONd5000O8000#M0{{U400093000&N0{{U4000dD"  #450 (line in Coconut source)
        + "000*O1ONd5002(`000~T0{{U400031002D!0{{U40006200000000O82mlBG")  #451 (line in Coconut source)
    assert drawn(right(decodeTiff(lzw))) == "066a54f24648bac7acaeedbc9df5e566"  #453 (line in Coconut source)
    # a grey image with 4 bits for each pixel, that are 0 for white, compressed with PackBits
    entries = [*[  #455 (line in Coconut source)
            (256, 4, 1, 5),  #457 (line in Coconut source)
            (257, 4, 1, 2),  #458 (line in Coconut source)
            (258, 3, 1, 4),  #459 (line in Coconut source)
            (259, 3, 1, 32773),  #460 (line in Coconut source)
            (262, 3, 1, 0)],  #461 (line in Coconut source)
        *[(273, 4, 1, 8), (277, 3, 1, 1), (278, 4, 1, 2), (279, 4, 1, 8)]]  #463 (line in Coconut source)
    packed = bytes([254, 0x12, 2, 0xF0, 0x0F, 0x30, 0, 0])  #465 (line in Coconut source)
    ifd = pack("<H", 9) + b"".join(starmap(_coconut_partial(pack, "<HHII"), entries)) + bytes(4)  #466 (line in Coconut source)
    found = right(decodeTiff(b"II*\0" + pack("<I", 16) + packed + ifd))  #467 (line in Coconut source)
    assert list(pixels(found)) == [  #468 (line in Coconut source)
        15 * 17 - 17 * n for n in [1, 2, 1, 2, 1, 15, 0, 0, 15, 3]]  #469 (line in Coconut source)
    assert (isinstance)(decodeTiff(b"II*\0" + pack("<I", 999)), Left)  #471 (line in Coconut source)



def test_radiance():  #474 (line in Coconut source)
    img = generateImage(  #475 (line in Coconut source)
        lambda x, y: PixelRGBF(x / 2, y * 4.0, 0.25 if x < 5 else 64.0), 40, 3)  #476 (line in Coconut source)
    assert (  #478 (line in Coconut source)
        decodeHDR(encodeHDR(img)) == Right(img) == decodeHDR(encodeRLENewStyleHDR(img)))  #479 (line in Coconut source)
    assert len(encodeRLENewStyleHDR(img)) < len(encodeHDR(img))  #481 (line in Coconut source)
    assert decodeImage(encodeHDR(img)) == Right(img)  #482 (line in Coconut source)
    old = b"#?RADIANCE\nFORMAT=32-bit_rle_rgbe\n\n-Y 1 +X 6\n" + bytes(  #483 (line in Coconut source)
        [128, 0, 0, 129, 1, 1, 1, 4, 0, 128, 0, 129])  #484 (line in Coconut source)
    assert (list)((pixels)(right(decodeHDR(old)))) == [PixelRGBF(1.0, 0.0, 0.0),] * 5 + [  #486 (line in Coconut source)
        PixelRGBF(0.0, 1.0, 0.0),]  #487 (line in Coconut source)
    assert decodeHDR(b"#?RADIANCE\nFORMAT=other\n\n-Y 1 +X 6\n") == Left(  #489 (line in Coconut source)
        "Unrecognized Radiance format")  #490 (line in Coconut source)


# Palettes:



def test_palettize():  #497 (line in Coconut source)
    img = of_type(PixelRGB8)  #498 (line in Coconut source)
    indices, palette = palettize(PaletteOptions(MedianMeanCut(), False, 16), img)  #499 (line in Coconut source)
    assert palette.imageWidth <= 16 and max(pixels(indices)) < palette.imageWidth  #500 (line in Coconut source)
    # each pixel has the nearest color
    colors = list(pixels(palette))  #502 (line in Coconut source)

    @_coconut_tco  #504 (line in Coconut source)
    def distance(p: T.Any, q: T.Any) -> int:  #504 (line in Coconut source)
        return _coconut_tail_call_of(sum)(((a - b)**2 for a, b in zip(p, q)))  #504 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(distance, None, lambda: {"T": lambda: T, "int": lambda: int})  #504 (line in Coconut source)


    assert all(  #505 (line in Coconut source)
        (distance(colors[i], px) == min((distance(color, px) for color in colors))  #506 (line in Coconut source)
        for i, px in zip(pixels(indices), pixels(img))))  #507 (line in Coconut source)
    uniform = palettize(PaletteOptions(Uniform(), True, 8), img)[1]  #509 (line in Coconut source)
    assert set(pixels(uniform)) == {  #510 (line in Coconut source)
        PixelRGB8(r, g, b) for r in (0, 128) for g in (0, 128) for b in (0, 128)}  #511 (line in Coconut source)
    # as many colors as there are is enough
    few = generateImage(lambda x, y: PixelRGB8(x, 0, y), 5, 5)  #514 (line in Coconut source)
    exact, used = palettize(defaultPaletteOptions, few)  #515 (line in Coconut source)
    assert [list(pixels(used))[i] for i in pixels(exact)] == list(pixels(few))  #516 (line in Coconut source)
    assert palettize(PaletteOptions(MedianMeanCut(), False, 1), few)[1] == imageFrom(  #517 (line in Coconut source)
        1, 1, [PixelRGB8(2, 0, 2),])  #518 (line in Coconut source)
    assert (  #520 (line in Coconut source)
        (isinstance)(  #522 (line in Coconut source)
        raised(lambda: palettize(PaletteOptions(MedianMeanCut(), False, 257), few)),  #521 (line in Coconut source)
        ValueError))  #522 (line in Coconut source)



def test_palettize_with_alpha():  #526 (line in Coconut source)
    clear = generateImage(lambda x, y: PixelRGBA8(x * 50, 0, y, 255 if x else 0), 4, 3)  #527 (line in Coconut source)
    frames = palettizeWithAlpha([(5, clear),], DisposalRestoreBackground())  #528 (line in Coconut source)
    spec = GifEncode(4, 3, nothing, nothing, LoopingForever(), frames)  #529 (line in Coconut source)
    found = right(decodeGif(right(encodeComplexGifImage(spec))))  #530 (line in Coconut source)
    assert [px if px.a else None for px in pixels(found)] == [  #531 (line in Coconut source)
        px if px.a else None for px in pixels(clear)]  #532 (line in Coconut source)


# Metadata:



def test_metadata():  #539 (line in Coconut source)
    metas = insert(Title(), "Sunset", mkDpiMetadata(300))  #540 (line in Coconut source)
    assert (lookup(Title(), metas), lookup(DpiX(), metas), lookup(Author(), metas)) == (  #541 (line in Coconut source)
        Just("Sunset"), Just(300), nothing)  #542 (line in Coconut source)
    assert delete(Title(), metas) == mkDpiMetadata(300)  #544 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(Metadatas({Title(): "a"}), Metadatas({Title(): "b", Gamma(): 1.0})) == Metadatas(  #545 (line in Coconut source)
        {Title(): "b", Gamma(): 1.0})  #546 (line in Coconut source)
    assert dotsPerMeterToDotPerInch(dotPerInchToDotsPerMeter(300)) == 300  #548 (line in Coconut source)
    assert lookup(Width(), basicMetadata(SourcePng(), 3, 4)) == Just(3)  #549 (line in Coconut source)



def test_metadata_in_files():  #552 (line in Coconut source)
    metas = Metadatas({  #553 (line in Coconut source)
        DpiX(): 300,  #554 (line in Coconut source)
        DpiY(): 150,  #555 (line in Coconut source)
        Author(): "me",  #556 (line in Coconut source)
        ExifKey(ExifTag.TagOrientation): ExifShort(6),  #557 (line in Coconut source)
        ExifKey(0x829A): ExifRational(1, 60)})  #558 (line in Coconut source)
    _, in_jpeg = right(  #560 (line in Coconut source)
        decodeJpegWithMetadata(  #561 (line in Coconut source)
            encodeDirectJpegAtQualityWithMetadata(50, metas, of_type(PixelCMYK8))))  #562 (line in Coconut source)
    assert [lookup(key, in_jpeg) for key in metas] == [  #565 (line in Coconut source)
        Just(value) for value in metas.values()]  #566 (line in Coconut source)
    texts = Metadatas({Title(): "Été", Unknown("Mood"): "happy", Gamma(): 0.5})  #568 (line in Coconut source)
    _, in_png = right(decodePngWithMetadata(encodePngWithMetadata(texts, photo)))  #569 (line in Coconut source)
    assert [lookup(key, in_png) for key in (*texts, Height())] == [  #570 (line in Coconut source)
        Just("Été"), Just("happy"), Just(0.5), Just(13)]  #571 (line in Coconut source)
    _, in_bitmap = right(  #573 (line in Coconut source)
        decodeImageWithMetadata(  #574 (line in Coconut source)
            encodeBitmapWithMetadata(mkDpiMetadata(72), of_type(PixelRGB8))))  #575 (line in Coconut source)
    assert lookup(DpiX(), in_bitmap) == Just(72)  #578 (line in Coconut source)


# Any format:



@pytest.mark.parametrize("tp", ALL_TYPES)  #584 (line in Coconut source)
def test_saving(tp, tmp_path):  #585 (line in Coconut source)
    img = of_type(tp)  #586 (line in Coconut source)
    path = str(tmp_path / "img")  #587 (line in Coconut source)
    savers = [  #588 (line in Coconut source)
        saveBmpImage,  #589 (line in Coconut source)
        savePngImage,  #590 (line in Coconut source)
        saveTgaImage,  #591 (line in Coconut source)
        saveTiffImage,  #592 (line in Coconut source)
        saveRadianceImage,  #593 (line in Coconut source)
        _coconut_partial(saveJpgImage, 90)]  #594 (line in Coconut source)

    def saved(saver: T.Any) -> (_coconut.typing.Tuple[int, int]):  #597 (line in Coconut source)
        unsafePerformIO(saver(path, img))  #598 (line in Coconut source)
        found = right(unsafePerformIO(readImage(path)))  #599 (line in Coconut source)
        return (found.imageWidth, found.imageHeight)  #600 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(saved, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "int": lambda: int})  #597 (line in Coconut source)


    assert [saved(saver) for saver in savers] == [(20, 13),] * 6  #602 (line in Coconut source)
    assert unsafePerformIO(right(saveGifImage(path, img))) == ()  #603 (line in Coconut source)
    assert right(unsafePerformIO(readGif(path))).imageWidth == 20  #604 (line in Coconut source)



def test_kept_colors():  #607 (line in Coconut source)
    img = of_type(PixelRGB8)  #608 (line in Coconut source)
    assert decodePng(imageToPng(of_type(PixelRGBF))) == Right(  #609 (line in Coconut source)
        convertImage(PixelRGB8, of_type(PixelRGBF)))  #610 (line in Coconut source)
    assert right(decodeGif(right(imageToGif(img)))).pixelType is PixelRGB8  #612 (line in Coconut source)
    assert right(decodeJpeg(imageToJpg(90, of_type(PixelYA16)))).pixelType is Pixel8  #613 (line in Coconut source)



def test_reading(tmp_path):  #616 (line in Coconut source)
    path = str(tmp_path / "img")  #617 (line in Coconut source)
    img = of_type(PixelRGB8)  #618 (line in Coconut source)
    assert unsafePerformIO(writePng(path, img)) == ()  #619 (line in Coconut source)
    assert (  #620 (line in Coconut source)
        unsafePerformIO(readPng(path)) == unsafePerformIO(readImage(path)) == Right(img))  #621 (line in Coconut source)
    assert right(unsafePerformIO(readImageWithMetadata(path)))[0] == img  #623 (line in Coconut source)
    assert (isinstance)(unsafePerformIO(readJpeg(path)), Left)  #624 (line in Coconut source)
    _coconut_case_match_to_1 = unsafePerformIO(readImage(str(tmp_path / "missing")))  #625 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #626 (line in Coconut source)
    if TYPE_CHECKING:  #626 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #626 (line in Coconut source)
        _coconut_match_set_name_problem = _coconut.unmatched  #626 (line in Coconut source)
        problem = _coconut.unmatched  #626 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #626 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #626 (line in Coconut source)
        if _coconut_match_temp_6 is not None:  #626 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut_match_temp_6[0]  #626 (line in Coconut source)
            _coconut_case_match_check_1 = True  #626 (line in Coconut source)
    if _coconut_case_match_check_1:  #626 (line in Coconut source)
        problem = _coconut_match_set_name_problem  #626 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #626 (line in Coconut source)
        assert "No such file" in problem, TYPE_CHECKING or _coconut_assert_msg('"No such file" in problem', 'problem', problem)  #627 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #628 (line in Coconut source)
        if TYPE_CHECKING:  #628 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #628 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #628 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #628 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #628 (line in Coconut source)
                _coconut_case_match_check_1 = True  #628 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #628 (line in Coconut source)
            pytest.fail("found a file that isn't there")  #629 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #625 (line in Coconut source)
        if TYPE_CHECKING:  #625 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #625 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #625 (line in Coconut source)
                _coconut.match_already_handled()  #625 (line in Coconut source)
            else:  #625 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #625 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #625 (line in Coconut source)

    all_problems = str(decodeImage(b"no image"))  #630 (line in Coconut source)
    assert (  #631 (line in Coconut source)
        "Cannot load file" in all_problems  #632 (line in Coconut source)
        and "Jpeg " in all_problems  #633 (line in Coconut source)
        and "TGA " in all_problems)  #634 (line in Coconut source)
