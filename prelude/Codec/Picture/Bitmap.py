#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x347a35a1

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Codec/Picture/Bitmap.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Picture.Bitmap: BMP files.

    writeBitmap("grey.bmp", generateImage((x, _) => x, 256, 64))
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)
from struct import pack  #8 (line in Coconut source)
from struct import unpack_from  #8 (line in Coconut source)

from prelude.base.classes import mappend  #10 (line in Coconut source)
from prelude.base.classes import pure  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.types import either  #12 (line in Coconut source)
from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.Codec.Picture.Internal import decoding  #13 (line in Coconut source)
from prelude.Codec.Picture.Internal import ImageError  #13 (line in Coconut source)
from prelude.Codec.Picture.Internal import interleaved  #13 (line in Coconut source)
from prelude.Codec.Picture.Internal import reordered  #13 (line in Coconut source)
from prelude.Codec.Picture.Internal import row_size  #13 (line in Coconut source)
from prelude.Codec.Picture.Internal import take_bytes  #13 (line in Coconut source)
from prelude.Codec.Picture.Internal import unpacked  #13 (line in Coconut source)
from prelude.Codec.Picture.Internal import written  #13 (line in Coconut source)
from prelude.Codec.Picture.Metadata import ColorSpace  #23 (line in Coconut source)
from prelude.Codec.Picture.Metadata import dotPerInchToDotsPerMeter  #23 (line in Coconut source)
from prelude.Codec.Picture.Metadata import dotsPerMeterToDotPerInch  #23 (line in Coconut source)
from prelude.Codec.Picture.Metadata import DpiX  #23 (line in Coconut source)
from prelude.Codec.Picture.Metadata import DpiY  #23 (line in Coconut source)
from prelude.Codec.Picture.Metadata import ICCProfile  #23 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Metadatas  #23 (line in Coconut source)
from prelude.Codec.Picture.Metadata import simpleMetadata  #23 (line in Coconut source)
from prelude.Codec.Picture.Metadata import SourceBitmap  #23 (line in Coconut source)
from prelude.Codec.Picture.Metadata import SRGB  #23 (line in Coconut source)
from prelude.Codec.Picture.Types import Image  #35 (line in Coconut source)
from prelude.Codec.Picture.Types import IndexedImage  #35 (line in Coconut source)
from prelude.Codec.Picture.Types import palettedToTrueColor  #35 (line in Coconut source)
from prelude.Codec.Picture.Types import PalettedImage  #35 (line in Coconut source)
from prelude.Codec.Picture.Types import Pixel8  #35 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGB8  #35 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGBA8  #35 (line in Coconut source)
from prelude.Codec.Picture.Types import TrueColorImage  #35 (line in Coconut source)
from prelude.Data.ByteString import writeFile  #45 (line in Coconut source)

# (the kinds of compression)
_PLAIN, _RLE8, _RLE4, _MASKED = 0, 1, 2, 3  #48 (line in Coconut source)
_SRGB, _EMBEDDED = 0x73524742, 0x4D424544  #49 (line in Coconut source)


def _header(contents: bytes) -> (_coconut.typing.Tuple[int, ...]):  #52 (line in Coconut source)
    """The size, the width and height, the bits per pixel, the compression, the resolutions, and how many colors."""  #53 (line in Coconut source)
    size = unpack_from("<I", contents, 14)[0]  #54 (line in Coconut source)
    if size == 12:  #55 (line in Coconut source)
        short_width, short_height, _, short_bits = unpack_from("<HHHH", contents, 18)  #56 (line in Coconut source)
        return (size, short_width, short_height, short_bits, _PLAIN, 0, 0, 0)  #57 (line in Coconut source)
    width, height, _, bits, compression, _, across, down, colors = unpack_from("<iiHHIIiiI", contents, 18)  #58 (line in Coconut source)
    return (size, width, height, bits, compression, across, down, colors)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_header)  #52 (line in Coconut source)


def _decode(contents: bytes) -> (_coconut.typing.Tuple[PalettedImage, Metadatas]):  #62 (line in Coconut source)
    if contents[:2] != b"BM":  #63 (line in Coconut source)
        raise ImageError("Invalid Bitmap magic identifier")  #64 (line in Coconut source)
    size, width, height, bits, compression, across, down, colors = _header(contents)  #65 (line in Coconut source)
    if width <= 0 or height == 0:  #66 (line in Coconut source)
        raise ImageError(f"Invalid bmp dimensions, {(width, height)}")  #67 (line in Coconut source)
    start = unpack_from("<I", contents, 10)[0]  #68 (line in Coconut source)
    metas = mappend(  #69 (line in Coconut source)
        _color_space(size, contents),  #70 (line in Coconut source)
        simpleMetadata(  #71 (line in Coconut source)
            SourceBitmap(), width, abs(height), dotsPerMeterToDotPerInch(across), dotsPerMeterToDotPerInch(down)))  #72 (line in Coconut source)
    made = _pixel_data(contents, start, size, width, abs(height), bits, compression, height < 0)  #75 (line in Coconut source)
    if bits > 8:  #76 (line in Coconut source)
        return (TrueColorImage(made), metas)  #77 (line in Coconut source)
    each = 3 if size == 12 else 4  #78 (line in Coconut source)
    table = contents[14 + size:14 + size + each * (colors or 1 << bits)]  #79 (line in Coconut source)
    return (  #80 (line in Coconut source)
        IndexedImage(  #81 (line in Coconut source)
            made,  #82 (line in Coconut source)
            Image(len(table) // each, 1, reordered(table[:len(table) // each * each], each, [2, 1, 0]), PixelRGB8)),  #83 (line in Coconut source)
        metas)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode)  #62 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def _color_space(size: int, contents: bytes) -> Metadatas:  #89 (line in Coconut source)
    """What the longer kinds of header say about the colors."""  #90 (line in Coconut source)
    if size < 108:  #91 (line in Coconut source)
        return _coconut_tail_call_of(Metadatas)()  #92 (line in Coconut source)
    _coconut_case_match_to_0 = unpack_from("<I", contents, 70)[0]  #93 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #94 (line in Coconut source)
    if TYPE_CHECKING:  #94 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #94 (line in Coconut source)
    if _coconut_case_match_to_0 == _SRGB:  #94 (line in Coconut source)
        _coconut_case_match_check_0 = True  #94 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #94 (line in Coconut source)
        return _coconut_tail_call_of(Metadatas)({ColorSpace(): SRGB()})  #95 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #96 (line in Coconut source)
        if TYPE_CHECKING:  #96 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #96 (line in Coconut source)
        if _coconut_case_match_to_0 == _EMBEDDED:  #96 (line in Coconut source)
            _coconut_case_match_check_0 = True  #96 (line in Coconut source)
        if _coconut_case_match_check_0 and not (size >= 124):  #96 (line in Coconut source)
            _coconut_case_match_check_0 = False  #96 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #96 (line in Coconut source)
            if TYPE_CHECKING:  #96 (line in Coconut source)
                assert size >= 124  #96 (line in Coconut source)
            at, length = unpack_from("<II", contents, 126)  #97 (line in Coconut source)
            return _coconut_tail_call_of(Metadatas)({ColorSpace(): ICCProfile(take_bytes(contents, 14 + at, length))})  #98 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #99 (line in Coconut source)
        return _coconut_tail_call_of(Metadatas)()  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_color_space)  #89 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def _pixel_data(  #103 (line in Coconut source)
    contents: bytes, start: int, size: int, width: int, height: int, bits: int, compression: int, down: bool  #104 (line in Coconut source)
    ) -> Image[T.Any]:  #105 (line in Coconut source)
    line_size = (width * bits + 31) // 32 * 4  #106 (line in Coconut source)
    in_order = lambda rows: b"".join(rows if down else rows[::-1])  #107 (line in Coconut source)
    lines = lambda: [  #108 (line in Coconut source)
        take_bytes(contents, start + i * line_size, row_size(width, bits)) for i in range(height)]  #109 (line in Coconut source)
    _coconut_case_match_to_1 = (bits, compression)  #111 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #112 (line in Coconut source)
    if TYPE_CHECKING:  #112 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #112 (line in Coconut source)
    _coconut_case_match_check_1 = True  #112 (line in Coconut source)
    _coconut_match_temp_0 = False  #112 (line in Coconut source)
    _coconut_match_temp_1 = False  #112 (line in Coconut source)
    if _coconut_case_match_check_1:  #112 (line in Coconut source)
        _coconut_case_match_check_1 = False  #112 (line in Coconut source)
        if not _coconut_case_match_check_1:  #112 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2) and (_coconut_case_match_to_1[0] == 8) and (_coconut_case_match_to_1[1] == _RLE8):  #112 (line in Coconut source)
                _coconut_case_match_check_1 = True  #112 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #112 (line in Coconut source)
                _coconut_match_temp_0 = True  #112 (line in Coconut source)

        if not _coconut_case_match_check_1:  #112 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2) and (_coconut_case_match_to_1[0] == 4) and (_coconut_case_match_to_1[1] == _RLE4):  #112 (line in Coconut source)
                _coconut_case_match_check_1 = True  #112 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #112 (line in Coconut source)
                _coconut_match_temp_1 = True  #112 (line in Coconut source)


    if _coconut_case_match_check_1 and not TYPE_CHECKING and (_coconut_match_temp_0 or _coconut_match_temp_1):  #112 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (8, ==_RLE8) or (4, ==_RLE4):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #112 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #112 (line in Coconut source)
        whole = written(width * height, _runs(contents[start:], width, bits == 4))  #113 (line in Coconut source)
        return _coconut_tail_call_of(Image)(  #114 (line in Coconut source)
            width, height, in_order([whole[i:i + width] for i in range(0, width * height, width)]), Pixel8)  #115 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #117 (line in Coconut source)
        if TYPE_CHECKING:  #117 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #117 (line in Coconut source)
            _coconut_match_set_name_depth = _coconut_sentinel  #117 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_sentinel  #117 (line in Coconut source)
            depth = _coconut_sentinel  #117 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2) and (_coconut_case_match_to_1[1] == _PLAIN):  #117 (line in Coconut source)
            _coconut_match_set_name_depth = _coconut_case_match_to_1[0]  #117 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_case_match_to_1[0]  #117 (line in Coconut source)
            _coconut_case_match_check_1 = True  #117 (line in Coconut source)
        if _coconut_case_match_check_1:  #117 (line in Coconut source)
            _coconut_case_match_check_1 = False  #117 (line in Coconut source)
            if not _coconut_case_match_check_1:  #117 (line in Coconut source)
                if _coconut_match_temp_2 == 1:  #117 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #117 (line in Coconut source)

            if not _coconut_case_match_check_1:  #117 (line in Coconut source)
                if _coconut_match_temp_2 == 4:  #117 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #117 (line in Coconut source)

            if not _coconut_case_match_check_1:  #117 (line in Coconut source)
                if _coconut_match_temp_2 == 8:  #117 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #117 (line in Coconut source)


        if _coconut_case_match_check_1:  #117 (line in Coconut source)
            depth = _coconut_match_set_name_depth  #117 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #117 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ((1 or 4 or 8) as depth, ==_PLAIN):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #117 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #117 (line in Coconut source)
            return _coconut_tail_call_of(Image)(width, height, in_order([unpacked(line, width, depth) for line in lines()]), Pixel8)  #118 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #119 (line in Coconut source)
        if not TYPE_CHECKING:  #119 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_1) if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence)) else -1  #119 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #119 (line in Coconut source)
            if TYPE_CHECKING:  #119 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #119 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2) and (_coconut_case_match_to_1[0] == 24) and (_coconut_case_match_to_1[1] == _PLAIN):  #119 (line in Coconut source)
                _coconut_case_match_check_1 = True  #119 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #119 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (24, ==_PLAIN):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #119 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #119 (line in Coconut source)
            return _coconut_tail_call_of(Image)(width, height, reordered(in_order(lines()), 3, [2, 1, 0]), PixelRGB8)  #120 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #121 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #121 (line in Coconut source)
            if TYPE_CHECKING:  #121 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #121 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2) and (_coconut_case_match_to_1[0] == 32) and (_coconut_case_match_to_1[1] == _PLAIN):  #121 (line in Coconut source)
                _coconut_case_match_check_1 = True  #121 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #121 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (32, ==_PLAIN):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #121 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #121 (line in Coconut source)
            return _coconut_tail_call_of(Image)(width, height, reordered(in_order(lines()), 4, [2, 1, 0]), PixelRGB8)  #122 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #123 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #123 (line in Coconut source)
            if TYPE_CHECKING:  #123 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #123 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2) and (_coconut_case_match_to_1[0] == 16) and (_coconut_case_match_to_1[1] == _PLAIN):  #123 (line in Coconut source)
                _coconut_case_match_check_1 = True  #123 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #123 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (16, ==_PLAIN):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #123 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #123 (line in Coconut source)
            return _coconut_tail_call_of(_masked)(width, height, in_order(lines()), 16, [0x7C00, 0x3E0, 0x1F])  #124 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #125 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #125 (line in Coconut source)
            if TYPE_CHECKING:  #125 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #125 (line in Coconut source)
                _coconut_match_set_name_depth = _coconut_sentinel  #125 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_sentinel  #125 (line in Coconut source)
                depth = _coconut_sentinel  #125 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2) and (_coconut_case_match_to_1[1] == _MASKED):  #125 (line in Coconut source)
                _coconut_match_set_name_depth = _coconut_case_match_to_1[0]  #125 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_case_match_to_1[0]  #125 (line in Coconut source)
                _coconut_case_match_check_1 = True  #125 (line in Coconut source)
            if _coconut_case_match_check_1:  #125 (line in Coconut source)
                _coconut_case_match_check_1 = False  #125 (line in Coconut source)
                if not _coconut_case_match_check_1:  #125 (line in Coconut source)
                    if _coconut_match_temp_3 == 16:  #125 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #125 (line in Coconut source)

                if not _coconut_case_match_check_1:  #125 (line in Coconut source)
                    if _coconut_match_temp_3 == 32:  #125 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #125 (line in Coconut source)


            if _coconut_case_match_check_1:  #125 (line in Coconut source)
                depth = _coconut_match_set_name_depth  #125 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #125 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ((16 or 32) as depth, ==_MASKED):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #125 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #125 (line in Coconut source)
            masks = unpack_from("<IIII", contents, 54)  #126 (line in Coconut source)
# (the shortest header has only three)
            used = masks[:4 if size >= 56 and masks[3] else 3]  #128 (line in Coconut source)
            return _coconut_tail_call_of(_masked)(width, height, in_order(lines()), depth, used)  #129 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #130 (line in Coconut source)
        raise ImageError(f"Can't handle BMP file {(bits, 1, compression)}")  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pixel_data)  #103 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def _masked(width: int, height: int, contents: bytes, bits: int, masks: _coconut.typing.Sequence[int]) -> Image[T.Any]:  #134 (line in Coconut source)
    """An image whose components are where the masks say in each pixel's bits."""  #135 (line in Coconut source)
    numbers = unpack_from(f"<{width * height}{('H' if bits == 16 else 'I')}", contents)  #136 (line in Coconut source)
    if 0 in masks:  #137 (line in Coconut source)
        raise ImageError("Codec.Picture.Bitmap.getBitfield: bitfield cannot be 0")  #138 (line in Coconut source)

    def plane(mask: int) -> _coconut.typing.Iterable[int]:  #140 (line in Coconut source)
        lowest = mask & -mask  #141 (line in Coconut source)
        top = mask // lowest  #142 (line in Coconut source)
        return [((n & mask) // lowest * 510 + top) // (2 * top) for n in numbers]  #143 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(plane, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut})  #140 (line in Coconut source)


    return _coconut_tail_call_of(Image)(width, height, interleaved(map(plane, masks)), PixelRGB8 if len(masks) == 3 else PixelRGBA8)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_masked)  #134 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def _runs(contents: bytes, width: int, halves: bool) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[int, bytes])]:  #148 (line in Coconut source)
    """The runs of the same color, and of different ones, in compressed rows."""  #149 (line in Coconut source)
    numbers = lambda run: (b"".join)((map)(lambda byte: bytes([byte >> 4, byte & 15]), run)) if halves else run  #150 (line in Coconut source)

    @_coconut_match_params('1 _coconut_match_arg_0')  #152 (line in Coconut source)
    def next_run(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #152 (line in Coconut source)
        _coconut_match_check_0 = False  #152 (line in Coconut source)
        if TYPE_CHECKING:  #152 (line in Coconut source)
            _coconut_match_set_name_at = _coconut_sentinel  #152 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #152 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #152 (line in Coconut source)
            at = _coconut_sentinel  #152 (line in Coconut source)
            x = _coconut_sentinel  #152 (line in Coconut source)
            y = _coconut_sentinel  #152 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #152 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #152 (line in Coconut source)
        if _coconut_match_args_len == 1:  #152 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_args[0]  #152 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 3):  #152 (line in Coconut source)
                _coconut_match_set_name_at = _coconut_match_temp_4[0]  #152 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4[1]  #152 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_4[2]  #152 (line in Coconut source)
                if not _coconut_match_kwargs:  #152 (line in Coconut source)
                    _coconut_match_check_0 = True  #152 (line in Coconut source)
        if _coconut_match_check_0:  #152 (line in Coconut source)
            at = _coconut_match_set_name_at  #152 (line in Coconut source)
            x = _coconut_match_set_name_x  #152 (line in Coconut source)
            y = _coconut_match_set_name_y  #152 (line in Coconut source)
        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #152 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def next_run((at, x, y)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #152 (line in Coconut source)
        if _coconut_match_check_0 is False:  #152 (line in Coconut source)
            raise _coconut_FunctionMatchError('def next_run((at, x, y)):', _coconut_match_args, _coconut_match_kwargs)  #152 (line in Coconut source)

        _coconut_case_match_to_2 = tuple(contents[at:at + 2])  #153 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #154 (line in Coconut source)
        if TYPE_CHECKING:  #154 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #154 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_2) == 2) and (_coconut_case_match_to_2[0] == 0) and (_coconut_case_match_to_2[1] == 0):  #154 (line in Coconut source)
            _coconut_case_match_check_2 = True  #154 (line in Coconut source)
        if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #154 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (0, 0):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #154 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #154 (line in Coconut source)
            return ((0, b""), (at + 2, 0, y + 1))  #155 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #156 (line in Coconut source)
            if not TYPE_CHECKING:  #156 (line in Coconut source)
                _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_2) if (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence)) else -1  #156 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #156 (line in Coconut source)
                if TYPE_CHECKING:  #156 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #156 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_2) == 2) and (_coconut_case_match_to_2[0] == 0) and (_coconut_case_match_to_2[1] == 2):  #156 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #156 (line in Coconut source)
                if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #156 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (0, 2):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #156 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #156 (line in Coconut source)
                right, up = take_bytes(contents, at + 2, 2)  #157 (line in Coconut source)
                return ((0, b""), (at + 4, x + right, y + up))  #158 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #159 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #159 (line in Coconut source)
                if TYPE_CHECKING:  #159 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #159 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_sentinel  #159 (line in Coconut source)
                    size = _coconut_sentinel  #159 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_2) == 2) and (_coconut_case_match_to_2[0] == 0):  #159 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_case_match_to_2[1]  #159 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #159 (line in Coconut source)
                if _coconut_case_match_check_2:  #159 (line in Coconut source)
                    size = _coconut_match_set_name_size  #159 (line in Coconut source)
                if _coconut_case_match_check_2 and not (size > 1):  #159 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #159 (line in Coconut source)
                if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #159 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (0, size) if size > 1:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #159 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #159 (line in Coconut source)
                if TYPE_CHECKING:  #159 (line in Coconut source)
                    assert size > 1  #159 (line in Coconut source)
                length = (size + 1) // 2 if halves else size  #160 (line in Coconut source)
                run = numbers(contents[at + 2:at + 2 + length])[:size]  #161 (line in Coconut source)
                return ((y * width + x, run), (at + 2 + length + length % 2, x + size, y))  #162 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #163 (line in Coconut source)
            if TYPE_CHECKING:  #163 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #163 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_sentinel  #163 (line in Coconut source)
                _coconut_match_set_name_color = _coconut_sentinel  #163 (line in Coconut source)
                size = _coconut_sentinel  #163 (line in Coconut source)
                color = _coconut_sentinel  #163 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #163 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_case_match_to_2[0]  #163 (line in Coconut source)
                _coconut_match_set_name_color = _coconut_case_match_to_2[1]  #163 (line in Coconut source)
                _coconut_case_match_check_2 = True  #163 (line in Coconut source)
            if _coconut_case_match_check_2:  #163 (line in Coconut source)
                size = _coconut_match_set_name_size  #163 (line in Coconut source)
                color = _coconut_match_set_name_color  #163 (line in Coconut source)
            if _coconut_case_match_check_2 and not (size):  #163 (line in Coconut source)
                _coconut_case_match_check_2 = False  #163 (line in Coconut source)
            if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #163 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (size, color) if size:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #163 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #163 (line in Coconut source)
                if TYPE_CHECKING:  #163 (line in Coconut source)
                    assert size  #163 (line in Coconut source)
                return ((y * width + x, (numbers(bytes([color,])) * size)[:size]), (at + 2, x + size, y))  #164 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #165 (line in Coconut source)
            return None  #166 (line in Coconut source)

    if TYPE_CHECKING:  #152 (line in Coconut source)
        @_coconut_match_signature(next_run)  # type: ignore  #152 (line in Coconut source)
        def next_run(_coconut_match_arg_0: _coconut.typing.Any, /): ...  #152 (line in Coconut source)


    return _coconut_tail_call_of(unfold)(next_run, (0, 0, 0))  #168 (line in Coconut source)


# The interface:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_runs)  #148 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def decodeBitmap(contents: bytes) -> Either[str, Image[T.Any]]:  #174 (line in Coconut source)
    """
    decodeBitmap :: ByteString -> Either String DynamicImage
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(decodeBitmapWithMetadata(contents).__fmap__)(_coconut.operator.itemgetter((0)))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeBitmap)  #174 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def decodeBitmapWithMetadata(contents: bytes) -> Either[str, (_coconut.typing.Tuple[Image[T.Any], Metadatas])]:  #181 (line in Coconut source)
    """
    decodeBitmapWithMetadata :: ByteString -> Either String (DynamicImage, Metadatas)
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(decodeBitmapWithPaletteAndMetadata(contents).__fmap__)(lambda found: (palettedToTrueColor(found[0]), found[1]))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeBitmapWithMetadata)  #181 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def decodeBitmapWithPaletteAndMetadata(contents: bytes) -> Either[str, (_coconut.typing.Tuple[PalettedImage, Metadatas])]:  #188 (line in Coconut source)
    """
    decodeBitmapWithPaletteAndMetadata :: ByteString -> Either String (PalettedImage, Metadatas)
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(decoding)(_decode, contents)  #192 (line in Coconut source)


#: greyPalette :: Palette
#: -- every grey, for an image of Pixel8s
if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeBitmapWithPaletteAndMetadata)  #188 (line in Coconut source)


greyPalette: Image[PixelRGB8] = Image(256, 1, interleaved([range(256),] * 3), PixelRGB8)  #197 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #197 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def encodeBitmap(img: Image[T.Any]) -> bytes:  #200 (line in Coconut source)
    """
    encodeBitmap :: BmpEncodable pixel => Image pixel -> ByteString
    -- of Pixel8s, PixelRGB8s, or PixelRGBA8s
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(encodeBitmapWithMetadata)(Metadatas(), img)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeBitmap)  #200 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def encodeBitmapWithMetadata(metas: Metadatas, img: Image[T.Any]) -> bytes:  #208 (line in Coconut source)
    """
    encodeBitmapWithMetadata :: BmpEncodable pixel => Metadatas -> Image pixel -> ByteString
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(encodeBitmapWithPaletteAndMetadata)(metas, greyPalette, img)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeBitmapWithMetadata)  #208 (line in Coconut source)


def encodeBitmapWithPaletteAndMetadata(metas: Metadatas, palette: Image[PixelRGB8], img: Image[T.Any]) -> bytes:  #215 (line in Coconut source)
    """
    encodeBitmapWithPaletteAndMetadata :: BmpEncodable pixel => Metadatas -> BmpPalette -> Image pixel -> ByteString
    -- the palette is only for an image of Pixel8s
    """  #219 (line in Coconut source)
    if img.pixelType not in _BITS:  #220 (line in Coconut source)
        raise TypeError(f"BMP files can't have {img.pixelType.__name__}s (convertImage changes their type)")  #221 (line in Coconut source)
    width, height, bits = img.imageWidth, img.imageHeight, _BITS[img.pixelType]  #222 (line in Coconut source)
    size = width * bits // 8  #223 (line in Coconut source)
    contents = img.imageData if bits == 8 else reordered(img.imageData, bits // 8, [2, 1, 0, 3][:bits // 8])  #224 (line in Coconut source)
    rows = b"".join(  #225 (line in Coconut source)
        (contents[i * size:(i + 1) * size] + bytes(-size % 4) for i in reversed(range(height))))  #226 (line in Coconut source)
    colors = (  #228 (line in Coconut source)
        interleaved([*(palette.imageData[i::3] for i in (2, 1, 0)), bytes(palette.imageWidth)]) if bits == 8 else b"")  #229 (line in Coconut source)
    space = metas.get(ColorSpace())  #231 (line in Coconut source)
    profile = space.contents if (isinstance)(space, ICCProfile) else b""  #232 (line in Coconut source)
    header_size = 124 if profile else 108 if bits == 32 or space == SRGB() else 40  #233 (line in Coconut source)
    start = 14 + header_size + len(colors)  #234 (line in Coconut source)
    across, down = (dotPerInchToDotsPerMeter(metas.get(key, 0)) for key in (DpiX(), DpiY()))  #235 (line in Coconut source)
    masks = (0xFF0000, 0xFF00, 0xFF, 0xFF000000) if bits == 32 else (0, 0, 0, 0)  #236 (line in Coconut source)
    header = b"".join([  #237 (line in Coconut source)
        pack(  #238 (line in Coconut source)
            "<IiiHHIIiiII",  #239 (line in Coconut source)
            header_size,  #240 (line in Coconut source)
            width,  #241 (line in Coconut source)
            height,  #242 (line in Coconut source)
            1,  #243 (line in Coconut source)
            bits,  #244 (line in Coconut source)
            3 if bits == 32 else 0,  #245 (line in Coconut source)
            len(rows),  #246 (line in Coconut source)
            across,  #247 (line in Coconut source)
            down,  #248 (line in Coconut source)
            len(colors) // 4,  #249 (line in Coconut source)
            0),  #250 (line in Coconut source)
        pack("<IIII", *masks),  #252 (line in Coconut source)
        pack("<I", _EMBEDDED if profile else _SRGB if space == SRGB() else 1),  #254 (line in Coconut source)
        bytes(48),  #255 (line in Coconut source)
        pack("<IIII", 0, start - 14 + len(rows) if profile else 0, len(profile), 0)])  #256 (line in Coconut source)
    file_header = b"BM" + pack("<III", start + len(rows) + len(profile), 0, start)  #258 (line in Coconut source)
    return b"".join([file_header, header[:header_size], colors, rows, profile])  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeBitmapWithPaletteAndMetadata)  #215 (line in Coconut source)


_BITS: T.Mapping[T.Any, int] = frozendict({Pixel8: 8, PixelRGB8: 24, PixelRGBA8: 32})  #262 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #262 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def encodeDynamicBitmap(img: Image[T.Any]) -> Either[str, bytes]:  #265 (line in Coconut source)
    """
    encodeDynamicBitmap :: DynamicImage -> Either String ByteString
    """  #268 (line in Coconut source)
    if img.pixelType in _BITS:  #269 (line in Coconut source)
        return _coconut_tail_call_of(Right)(encodeBitmap(img))  #269 (line in Coconut source)
    return _coconut_tail_call_of(Left)("Unsupported image format for bitmap export")  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeDynamicBitmap)  #265 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def writeBitmap(path: str, img: Image[T.Any]) -> IO[Unit]:  #272 (line in Coconut source)
    """
    writeBitmap :: BmpEncodable pixel => FilePath -> Image pixel -> IO ()
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, encodeBitmap(img))  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeBitmap)  #272 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def writeDynamicBitmap(path: str, img: Image[T.Any]) -> IO[Either[str, bool]]:  #279 (line in Coconut source)
    """
    writeDynamicBitmap :: FilePath -> DynamicImage -> IO (Either String Bool)
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of(either)(  #283 (line in Coconut source)
        lambda e: pure(Left(e)), lambda contents: writeFile(path, contents).__fmap__(lambda _: Right(True)), encodeDynamicBitmap(img))  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeDynamicBitmap)  #279 (line in Coconut source)


__all__ = [  #288 (line in Coconut source)
    "decodeBitmap",  #289 (line in Coconut source)
    "decodeBitmapWithMetadata",  #290 (line in Coconut source)
    "decodeBitmapWithPaletteAndMetadata",  #291 (line in Coconut source)
    "greyPalette",  #292 (line in Coconut source)
    "encodeBitmap",  #293 (line in Coconut source)
    "encodeBitmapWithMetadata",  #294 (line in Coconut source)
    "encodeBitmapWithPaletteAndMetadata",  #295 (line in Coconut source)
    "encodeDynamicBitmap",  #296 (line in Coconut source)
    "writeBitmap",  #297 (line in Coconut source)
    "writeDynamicBitmap"]  #298 (line in Coconut source)
