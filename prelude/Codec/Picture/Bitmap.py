#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb1520f9e

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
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
    width, height, _, bits, compression, _, across, down, colors = unpack_from(  #58 (line in Coconut source)
        "<iiHHIIiiI", contents, 18)  #59 (line in Coconut source)
    return (size, width, height, bits, compression, across, down, colors)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_header)  #52 (line in Coconut source)


def _decode(contents: bytes) -> (_coconut.typing.Tuple[PalettedImage, Metadatas]):  #64 (line in Coconut source)
    if contents[:2] != b"BM":  #65 (line in Coconut source)
        raise ImageError("Invalid Bitmap magic identifier")  #66 (line in Coconut source)
    size, width, height, bits, compression, across, down, colors = _header(contents)  #67 (line in Coconut source)
    if width <= 0 or height == 0:  #68 (line in Coconut source)
        raise ImageError(f"Invalid bmp dimensions, {(width, height)}")  #69 (line in Coconut source)
    start = unpack_from("<I", contents, 10)[0]  #70 (line in Coconut source)
    metas = mappend(  #71 (line in Coconut source)
        _color_space(size, contents),  #72 (line in Coconut source)
        simpleMetadata(  #73 (line in Coconut source)
            SourceBitmap(),  #74 (line in Coconut source)
            width,  #75 (line in Coconut source)
            abs(height),  #76 (line in Coconut source)
            dotsPerMeterToDotPerInch(across),  #77 (line in Coconut source)
            dotsPerMeterToDotPerInch(down)))  #78 (line in Coconut source)
    made = _pixel_data(  #81 (line in Coconut source)
        contents, start, size, width, abs(height), bits, compression, height < 0)  #82 (line in Coconut source)
    if bits > 8:  #84 (line in Coconut source)
        return (TrueColorImage(made), metas)  #85 (line in Coconut source)
    each = 3 if size == 12 else 4  #86 (line in Coconut source)
    table = contents[14 + size:14 + size + each * (colors or 1 << bits)]  #87 (line in Coconut source)
    return (  #88 (line in Coconut source)
        IndexedImage(  #89 (line in Coconut source)
            made,  #90 (line in Coconut source)
            Image(  #91 (line in Coconut source)
                len(table) // each,  #92 (line in Coconut source)
                1,  #93 (line in Coconut source)
                reordered(table[:len(table) // each * each], each, [2, 1, 0]),  #94 (line in Coconut source)
                PixelRGB8)),  #95 (line in Coconut source)
        metas)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode)  #64 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def _color_space(size: int, contents: bytes) -> Metadatas:  #102 (line in Coconut source)
    """What the longer kinds of header say about the colors."""  #103 (line in Coconut source)
    if size < 108:  #104 (line in Coconut source)
        return _coconut_tail_call_of(Metadatas)()  #105 (line in Coconut source)
    _coconut_case_match_to_0 = unpack_from("<I", contents, 70)[0]  #106 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #107 (line in Coconut source)
    if TYPE_CHECKING:  #107 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #107 (line in Coconut source)
    if _coconut_case_match_to_0 == _SRGB:  #107 (line in Coconut source)
        _coconut_case_match_check_0 = True  #107 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #107 (line in Coconut source)
        return _coconut_tail_call_of(Metadatas)({ColorSpace(): SRGB()})  #108 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #109 (line in Coconut source)
        if TYPE_CHECKING:  #109 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #109 (line in Coconut source)
        if _coconut_case_match_to_0 == _EMBEDDED:  #109 (line in Coconut source)
            _coconut_case_match_check_0 = True  #109 (line in Coconut source)
        if _coconut_case_match_check_0 and not (size >= 124):  #109 (line in Coconut source)
            _coconut_case_match_check_0 = False  #109 (line in Coconut source)

        if _coconut_case_match_check_0 is True:  #109 (line in Coconut source)
            if TYPE_CHECKING:  #109 (line in Coconut source)
                assert size >= 124  #109 (line in Coconut source)
            at, length = unpack_from("<II", contents, 126)  #110 (line in Coconut source)
            return _coconut_tail_call_of(Metadatas)(  #111 (line in Coconut source)
                {ColorSpace(): ICCProfile(take_bytes(contents, 14 + at, length))})  #112 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #114 (line in Coconut source)
        return _coconut_tail_call_of(Metadatas)()  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_color_space)  #102 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def _pixel_data(  #118 (line in Coconut source)
    contents: bytes,  #119 (line in Coconut source)
    start: int,  #120 (line in Coconut source)
    size: int,  #121 (line in Coconut source)
    width: int,  #122 (line in Coconut source)
    height: int,  #123 (line in Coconut source)
    bits: int,  #124 (line in Coconut source)
    compression: int,  #125 (line in Coconut source)
    down: bool  #126 (line in Coconut source)
    ) -> Image[T.Any]:  #127 (line in Coconut source)
    line_size = (width * bits + 31) // 32 * 4  #128 (line in Coconut source)
    in_order = lambda rows: b"".join(rows if down else rows[::-1])  #129 (line in Coconut source)
    lines = lambda: [  #130 (line in Coconut source)
        take_bytes(contents, start + i * line_size, row_size(width, bits))  #131 (line in Coconut source)
        for i in range(height)]  #132 (line in Coconut source)
    _coconut_case_match_to_1 = (bits, compression)  #134 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #135 (line in Coconut source)
    if TYPE_CHECKING:  #135 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #135 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #135 (line in Coconut source)
    _coconut_case_match_check_1 = True  #135 (line in Coconut source)
    _coconut_match_temp_0 = False  #135 (line in Coconut source)
    _coconut_match_temp_1 = False  #135 (line in Coconut source)
    if _coconut_case_match_check_1:  #135 (line in Coconut source)
        _coconut_case_match_check_1 = False  #135 (line in Coconut source)
        if not _coconut_case_match_check_1:  #135 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2) and (_coconut_case_match_to_1[0] == 8) and (_coconut_case_match_to_1[1] == _RLE8):  #135 (line in Coconut source)
                _coconut_case_match_check_1 = True  #135 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #135 (line in Coconut source)
                _coconut_match_temp_0 = True  #135 (line in Coconut source)

        if not _coconut_case_match_check_1:  #135 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2) and (_coconut_case_match_to_1[0] == 4) and (_coconut_case_match_to_1[1] == _RLE4):  #135 (line in Coconut source)
                _coconut_case_match_check_1 = True  #135 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #135 (line in Coconut source)
                _coconut_match_temp_1 = True  #135 (line in Coconut source)

    if _coconut_case_match_check_1 and not TYPE_CHECKING and (_coconut_match_temp_0 or _coconut_match_temp_1):  #135 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (8, ==_RLE8) or (4, ==_RLE4)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #135 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #135 (line in Coconut source)
        if TYPE_CHECKING:  #135 (line in Coconut source)
            assert bits is not None  #135 (line in Coconut source)
        whole = written(width * height, _runs(contents[start:], width, bits == 4))  #136 (line in Coconut source)
        return _coconut_tail_call_of(Image)(  #137 (line in Coconut source)
            width,  #138 (line in Coconut source)
            height,  #139 (line in Coconut source)
            in_order(  #140 (line in Coconut source)
                [whole[i:i + width] for i in range(0, width * height, width)]),  #141 (line in Coconut source)
            Pixel8)  #143 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #145 (line in Coconut source)
        if not TYPE_CHECKING:  #145 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_1) if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0)) else -1  #145 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #145 (line in Coconut source)
            if TYPE_CHECKING:  #145 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #145 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #145 (line in Coconut source)
                _coconut_match_set_name_depth = _coconut.unmatched  #145 (line in Coconut source)
                _coconut_match_temp_2 = _coconut.unmatched  #145 (line in Coconut source)
                depth = _coconut.unmatched  #145 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2) and (_coconut_case_match_to_1[1] == _PLAIN):  #145 (line in Coconut source)
                _coconut_match_set_name_depth = _coconut_case_match_to_1[0]  #145 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_case_match_to_1[0]  #145 (line in Coconut source)
                _coconut_case_match_check_1 = True  #145 (line in Coconut source)
            if _coconut_case_match_check_1:  #145 (line in Coconut source)
                _coconut_case_match_check_1 = False  #145 (line in Coconut source)
                if not _coconut_case_match_check_1:  #145 (line in Coconut source)
                    if _coconut_match_temp_2 == 1:  #145 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #145 (line in Coconut source)

                if not _coconut_case_match_check_1:  #145 (line in Coconut source)
                    if _coconut_match_temp_2 == 4:  #145 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #145 (line in Coconut source)

                if not _coconut_case_match_check_1:  #145 (line in Coconut source)
                    if _coconut_match_temp_2 == 8:  #145 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #145 (line in Coconut source)

            if _coconut_case_match_check_1:  #145 (line in Coconut source)
                depth = _coconut_match_set_name_depth  #145 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #145 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ((1 or 4 or 8) as depth, ==_PLAIN)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #145 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #145 (line in Coconut source)
            if TYPE_CHECKING:  #145 (line in Coconut source)
                assert depth is not None  #145 (line in Coconut source)
            return _coconut_tail_call_of(Image)(  #146 (line in Coconut source)
                width,  #147 (line in Coconut source)
                height,  #148 (line in Coconut source)
                in_order([unpacked(line, width, depth) for line in lines()]),  #149 (line in Coconut source)
                Pixel8)  #150 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #152 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #152 (line in Coconut source)
            if TYPE_CHECKING:  #152 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #152 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #152 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2) and (_coconut_case_match_to_1[0] == 24) and (_coconut_case_match_to_1[1] == _PLAIN):  #152 (line in Coconut source)
                _coconut_case_match_check_1 = True  #152 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #152 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (24, ==_PLAIN)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #152 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #152 (line in Coconut source)
            return _coconut_tail_call_of(Image)(  #153 (line in Coconut source)
                width, height, reordered(in_order(lines()), 3, [2, 1, 0]), PixelRGB8)  #154 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #156 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #156 (line in Coconut source)
            if TYPE_CHECKING:  #156 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #156 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #156 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2) and (_coconut_case_match_to_1[0] == 32) and (_coconut_case_match_to_1[1] == _PLAIN):  #156 (line in Coconut source)
                _coconut_case_match_check_1 = True  #156 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #156 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (32, ==_PLAIN)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #156 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #156 (line in Coconut source)
            return _coconut_tail_call_of(Image)(  #157 (line in Coconut source)
                width, height, reordered(in_order(lines()), 4, [2, 1, 0]), PixelRGB8)  #158 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #160 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #160 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #160 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2) and (_coconut_case_match_to_1[0] == 16) and (_coconut_case_match_to_1[1] == _PLAIN):  #160 (line in Coconut source)
                _coconut_case_match_check_1 = True  #160 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #160 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (16, ==_PLAIN)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #160 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #160 (line in Coconut source)
            return _coconut_tail_call_of(_masked)(width, height, in_order(lines()), 16, [0x7C00, 0x3E0, 0x1F])  #161 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #162 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #162 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #162 (line in Coconut source)
                _coconut_match_set_name_depth = _coconut.unmatched  #162 (line in Coconut source)
                _coconut_match_temp_3 = _coconut.unmatched  #162 (line in Coconut source)
                depth = _coconut.unmatched  #162 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2) and (_coconut_case_match_to_1[1] == _MASKED):  #162 (line in Coconut source)
                _coconut_match_set_name_depth = _coconut_case_match_to_1[0]  #162 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_case_match_to_1[0]  #162 (line in Coconut source)
                _coconut_case_match_check_1 = True  #162 (line in Coconut source)
            if _coconut_case_match_check_1:  #162 (line in Coconut source)
                _coconut_case_match_check_1 = False  #162 (line in Coconut source)
                if not _coconut_case_match_check_1:  #162 (line in Coconut source)
                    if _coconut_match_temp_3 == 16:  #162 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #162 (line in Coconut source)

                if not _coconut_case_match_check_1:  #162 (line in Coconut source)
                    if _coconut_match_temp_3 == 32:  #162 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #162 (line in Coconut source)

            if _coconut_case_match_check_1:  #162 (line in Coconut source)
                depth = _coconut_match_set_name_depth  #162 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #162 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ((16 or 32) as depth, ==_MASKED)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #162 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                assert depth is not None  #162 (line in Coconut source)
            masks = unpack_from("<IIII", contents, 54)  #163 (line in Coconut source)
            # (the shortest header has only three)
            used = masks[:4 if size >= 56 and masks[3] else 3]  #165 (line in Coconut source)
            return _coconut_tail_call_of(_masked)(width, height, in_order(lines()), depth, used)  #166 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #167 (line in Coconut source)
        raise ImageError(f"Can't handle BMP file {(bits, 1, compression)}")  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pixel_data)  #118 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def _masked(  #171 (line in Coconut source)
    width: int,  #172 (line in Coconut source)
    height: int,  #173 (line in Coconut source)
    contents: bytes,  #174 (line in Coconut source)
    bits: int,  #175 (line in Coconut source)
    masks: _coconut.typing.Sequence[int]  #176 (line in Coconut source)
    ) -> Image[T.Any]:  #177 (line in Coconut source)
    """An image whose components are where the masks say in each pixel's bits."""  #178 (line in Coconut source)
    numbers = unpack_from(f"<{width * height}{('H' if bits == 16 else 'I')}", contents)  #179 (line in Coconut source)
    if 0 in masks:  #180 (line in Coconut source)
        raise ImageError("Codec.Picture.Bitmap.getBitfield: bitfield cannot be 0")  #181 (line in Coconut source)

    def plane(mask: int) -> _coconut.typing.Iterable[int]:  #183 (line in Coconut source)
        lowest = mask & -mask  #184 (line in Coconut source)
        top = mask // lowest  #185 (line in Coconut source)
        return [((n & mask) // lowest * 510 + top) // (2 * top) for n in numbers]  #186 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(plane, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut})  #183 (line in Coconut source)


    return _coconut_tail_call_of(Image)(  #188 (line in Coconut source)
        width,  #189 (line in Coconut source)
        height,  #190 (line in Coconut source)
        interleaved(map(plane, masks)),  #191 (line in Coconut source)
        PixelRGB8 if len(masks) == 3 else PixelRGBA8)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_masked)  #171 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def _runs(contents: bytes, width: int, halves: bool) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[int, bytes])]:  #196 (line in Coconut source)
    """The runs of the same color, and of different ones, in compressed rows."""  #197 (line in Coconut source)
    numbers = lambda run: (  #198 (line in Coconut source)
        b"".join)(  #200 (line in Coconut source)
        (map)(  #198 (line in Coconut source)
        lambda byte: bytes([byte >> 4, byte & 15]), run)) if halves else run  #199 (line in Coconut source)

    @_coconut_match_params('1 _coconut_match_arg_0')  #202 (line in Coconut source)
    def next_run(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #202 (line in Coconut source)
        if TYPE_CHECKING:  #202 (line in Coconut source)
            _coconut_match_set_name_at = _coconut.unmatched  #202 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #202 (line in Coconut source)
            _coconut_match_set_name_y = _coconut.unmatched  #202 (line in Coconut source)
            at = _coconut.unmatched  #202 (line in Coconut source)
            x = _coconut.unmatched  #202 (line in Coconut source)
            y = _coconut.unmatched  #202 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #202 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #202 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #202 (line in Coconut source)
            raise _coconut_FunctionMatchError('def next_run((at, x, y))', _coconut_match_args, _coconut_match_kwargs)  #202 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_args[0]  #202 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 3)):  #202 (line in Coconut source)
            raise _coconut_FunctionMatchError('def next_run((at, x, y))', _coconut_match_args, _coconut_match_kwargs)  #202 (line in Coconut source)
        _coconut_match_set_name_at = _coconut_match_temp_4[0]  #202 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_4[1]  #202 (line in Coconut source)
        _coconut_match_set_name_y = _coconut_match_temp_4[2]  #202 (line in Coconut source)
        if _coconut_match_kwargs:  #202 (line in Coconut source)
            raise _coconut_FunctionMatchError('def next_run((at, x, y))', _coconut_match_args, _coconut_match_kwargs)  #202 (line in Coconut source)
        at = _coconut_match_set_name_at  #202 (line in Coconut source)
        x = _coconut_match_set_name_x  #202 (line in Coconut source)
        y = _coconut_match_set_name_y  #202 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #202 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def next_run((at, x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #202 (line in Coconut source)

        _coconut_case_match_to_2 = tuple(contents[at:at + 2])  #203 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #204 (line in Coconut source)
        if not TYPE_CHECKING:  #204 (line in Coconut source)
            _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_2) if (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0)) else -1  #204 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #204 (line in Coconut source)
            if TYPE_CHECKING:  #204 (line in Coconut source)
                _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #204 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #204 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) == 2) and (_coconut_case_match_to_2[0] == 0) and (_coconut_case_match_to_2[1] == 0):  #204 (line in Coconut source)
                _coconut_case_match_check_2 = True  #204 (line in Coconut source)
            if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #204 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (0, 0)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #204 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #204 (line in Coconut source)
            return ((0, b""), (at + 2, 0, y + 1))  #205 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #206 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #206 (line in Coconut source)
                if TYPE_CHECKING:  #206 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #206 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #206 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) == 2) and (_coconut_case_match_to_2[0] == 0) and (_coconut_case_match_to_2[1] == 2):  #206 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #206 (line in Coconut source)
                if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #206 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (0, 2)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #206 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #206 (line in Coconut source)
                right, up = take_bytes(contents, at + 2, 2)  #207 (line in Coconut source)
                return ((0, b""), (at + 4, x + right, y + up))  #208 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #209 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #209 (line in Coconut source)
                if TYPE_CHECKING:  #209 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #209 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #209 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut.unmatched  #209 (line in Coconut source)
                    size = _coconut.unmatched  #209 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) == 2) and (_coconut_case_match_to_2[0] == 0):  #209 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_case_match_to_2[1]  #209 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #209 (line in Coconut source)
                if _coconut_case_match_check_2:  #209 (line in Coconut source)
                    size = _coconut_match_set_name_size  #209 (line in Coconut source)
                if _coconut_case_match_check_2 and not (size > 1):  #209 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #209 (line in Coconut source)
                    if not TYPE_CHECKING:  #209 (line in Coconut source)
                        _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_2) if (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0)) else -1  #209 (line in Coconut source)

                if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #209 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (0, size)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #209 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #209 (line in Coconut source)
                if TYPE_CHECKING:  #209 (line in Coconut source)
                    assert size > 1  #209 (line in Coconut source)
                length = (size + 1) // 2 if halves else size  #210 (line in Coconut source)
                run = numbers(contents[at + 2:at + 2 + length])[:size]  #211 (line in Coconut source)
                return (  #212 (line in Coconut source)
                    (y * width + x, run), (at + 2 + length + length % 2, x + size, y))  #213 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #215 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #215 (line in Coconut source)
                if TYPE_CHECKING:  #215 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #215 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #215 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut.unmatched  #215 (line in Coconut source)
                    _coconut_match_set_name_color = _coconut.unmatched  #215 (line in Coconut source)
                    size = _coconut.unmatched  #215 (line in Coconut source)
                    color = _coconut.unmatched  #215 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #215 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_case_match_to_2[0]  #215 (line in Coconut source)
                    _coconut_match_set_name_color = _coconut_case_match_to_2[1]  #215 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #215 (line in Coconut source)
                if _coconut_case_match_check_2:  #215 (line in Coconut source)
                    size = _coconut_match_set_name_size  #215 (line in Coconut source)
                    color = _coconut_match_set_name_color  #215 (line in Coconut source)
                if _coconut_case_match_check_2 and not (size):  #215 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #215 (line in Coconut source)

                if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #215 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (size, color)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #215 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #215 (line in Coconut source)
                if TYPE_CHECKING:  #215 (line in Coconut source)
                    assert size  #215 (line in Coconut source)
                return (  #216 (line in Coconut source)
                    (y * width + x, (numbers(bytes([color,])) * size)[:size]),  #217 (line in Coconut source)
                    (at + 2, x + size, y))  #218 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #220 (line in Coconut source)
            if TYPE_CHECKING:  #220 (line in Coconut source)
                size = _coconut_sentinel  #220 (line in Coconut source)
            return None  #221 (line in Coconut source)

    if TYPE_CHECKING:  #202 (line in Coconut source)
        @_coconut_match_signature(next_run)  # type: ignore  #202 (line in Coconut source)
        def next_run(_coconut_match_arg_0: _coconut.typing.Any, /): ...  #202 (line in Coconut source)


    return _coconut_tail_call_of(unfold)(next_run, (0, 0, 0))  #223 (line in Coconut source)


# The interface:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_runs)  #196 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def decodeBitmap(contents: bytes) -> Either[str, Image[T.Any]]:  #229 (line in Coconut source)
    """
    decodeBitmap :: ByteString -> Either String DynamicImage
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(decodeBitmapWithMetadata(contents).__fmap__)(_coconut.operator.itemgetter((0)))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeBitmap)  #229 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def decodeBitmapWithMetadata(contents: bytes) -> Either[str, (_coconut.typing.Tuple[Image[T.Any], Metadatas])]:  #236 (line in Coconut source)
    """
    decodeBitmapWithMetadata :: ByteString -> Either String (DynamicImage, Metadatas)
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of(decodeBitmapWithPaletteAndMetadata(contents).__fmap__)(  #240 (line in Coconut source)
        lambda found: (palettedToTrueColor(found[0]), found[1]))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeBitmapWithMetadata)  #236 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def decodeBitmapWithPaletteAndMetadata(  #245 (line in Coconut source)
    contents: bytes  #246 (line in Coconut source)
    ) -> Either[str, (_coconut.typing.Tuple[PalettedImage, Metadatas])]:  #247 (line in Coconut source)
    """
    decodeBitmapWithPaletteAndMetadata :: ByteString -> Either String (PalettedImage, Metadatas)
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(decoding)(_decode, contents)  #251 (line in Coconut source)


#: greyPalette :: Palette
#: -- every grey, for an image of Pixel8s
if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeBitmapWithPaletteAndMetadata)  #245 (line in Coconut source)


greyPalette: Image[PixelRGB8] = Image(256, 1, interleaved([range(256),] * 3), PixelRGB8)  #256 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #256 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def encodeBitmap(img: Image[T.Any]) -> bytes:  #259 (line in Coconut source)
    """
    encodeBitmap :: BmpEncodable pixel => Image pixel -> ByteString
    -- of Pixel8s, PixelRGB8s, or PixelRGBA8s
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(encodeBitmapWithMetadata)(Metadatas(), img)  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeBitmap)  #259 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def encodeBitmapWithMetadata(metas: Metadatas, img: Image[T.Any]) -> bytes:  #267 (line in Coconut source)
    """
    encodeBitmapWithMetadata :: BmpEncodable pixel => Metadatas -> Image pixel -> ByteString
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(encodeBitmapWithPaletteAndMetadata)(metas, greyPalette, img)  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeBitmapWithMetadata)  #267 (line in Coconut source)


def encodeBitmapWithPaletteAndMetadata(  #274 (line in Coconut source)
    metas: Metadatas,  #275 (line in Coconut source)
    palette: Image[PixelRGB8],  #276 (line in Coconut source)
    img: Image[T.Any]  #277 (line in Coconut source)
    ) -> bytes:  #278 (line in Coconut source)
    """
    encodeBitmapWithPaletteAndMetadata :: BmpEncodable pixel => Metadatas -> BmpPalette -> Image pixel -> ByteString
    -- the palette is only for an image of Pixel8s
    """  #282 (line in Coconut source)
    if img.pixelType not in _BITS:  #283 (line in Coconut source)
        raise TypeError(  #284 (line in Coconut source)
            f"BMP files can't have {img.pixelType.__name__}s (convertImage changes their type)")  #285 (line in Coconut source)
    width, height, bits = img.imageWidth, img.imageHeight, _BITS[img.pixelType]  #287 (line in Coconut source)
    size = width * bits // 8  #288 (line in Coconut source)
    contents = (  #289 (line in Coconut source)
        img.imageData  #290 (line in Coconut source)
        if bits == 8  #291 (line in Coconut source)
        else reordered(img.imageData, bits // 8, [2, 1, 0, 3][:bits // 8]))  #292 (line in Coconut source)
    rows = b"".join(  #294 (line in Coconut source)
        (contents[i * size:(i + 1) * size] + bytes(-size % 4)  #295 (line in Coconut source)
        for i in reversed(range(height))))  #296 (line in Coconut source)
    colors = (  #298 (line in Coconut source)
        interleaved(  #299 (line in Coconut source)
            [*(palette.imageData[i::3] for i in (2, 1, 0)), bytes(palette.imageWidth)])  #300 (line in Coconut source)
        if bits == 8  #302 (line in Coconut source)
        else b"")  #303 (line in Coconut source)
    space = metas.get(ColorSpace())  #305 (line in Coconut source)
    profile = space.contents if (isinstance)(space, ICCProfile) else b""  #306 (line in Coconut source)
    header_size = 124 if profile else 108 if bits == 32 or space == SRGB() else 40  #307 (line in Coconut source)
    start = 14 + header_size + len(colors)  #308 (line in Coconut source)
    across, down = (  #309 (line in Coconut source)
        dotPerInchToDotsPerMeter(metas.get(key, 0)) for key in (DpiX(), DpiY()))  #310 (line in Coconut source)
    masks = (0xFF0000, 0xFF00, 0xFF, 0xFF000000) if bits == 32 else (0, 0, 0, 0)  #312 (line in Coconut source)
    header = b"".join([  #313 (line in Coconut source)
        pack(  #314 (line in Coconut source)
            "<IiiHHIIiiII",  #315 (line in Coconut source)
            header_size,  #316 (line in Coconut source)
            width,  #317 (line in Coconut source)
            height,  #318 (line in Coconut source)
            1,  #319 (line in Coconut source)
            bits,  #320 (line in Coconut source)
            3 if bits == 32 else 0,  #321 (line in Coconut source)
            len(rows),  #322 (line in Coconut source)
            across,  #323 (line in Coconut source)
            down,  #324 (line in Coconut source)
            len(colors) // 4,  #325 (line in Coconut source)
            0),  #326 (line in Coconut source)
        pack("<IIII", *masks),  #328 (line in Coconut source)
        # (DeviceDependentRGB's number is 1)
        pack("<I", _EMBEDDED if profile else _SRGB if space == SRGB() else 1),  #330 (line in Coconut source)
        bytes(48),  #331 (line in Coconut source)
        pack("<IIII", 0, start - 14 + len(rows) if profile else 0, len(profile), 0)])  #332 (line in Coconut source)
    file_header = b"BM" + pack("<III", start + len(rows) + len(profile), 0, start)  #334 (line in Coconut source)
    return b"".join([file_header, header[:header_size], colors, rows, profile])  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeBitmapWithPaletteAndMetadata)  #274 (line in Coconut source)


_BITS: T.Mapping[T.Any, int] = frozendict({Pixel8: 8, PixelRGB8: 24, PixelRGBA8: 32})  #338 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #338 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def encodeDynamicBitmap(img: Image[T.Any]) -> Either[str, bytes]:  #341 (line in Coconut source)
    """
    encodeDynamicBitmap :: DynamicImage -> Either String ByteString
    """  #344 (line in Coconut source)
    if img.pixelType in _BITS:  #347 (line in Coconut source)
        return _coconut_tail_call_of(Right)(encodeBitmap(img))  #346 (line in Coconut source)
    return _coconut_tail_call_of(Left)("Unsupported image format for bitmap export")  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeDynamicBitmap)  #341 (line in Coconut source)


@_coconut_tco  #352 (line in Coconut source)
def writeBitmap(path: str, img: Image[T.Any]) -> IO[Unit]:  #352 (line in Coconut source)
    """
    writeBitmap :: BmpEncodable pixel => FilePath -> Image pixel -> IO ()
    """  #355 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, encodeBitmap(img))  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeBitmap)  #352 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def writeDynamicBitmap(path: str, img: Image[T.Any]) -> IO[Either[str, bool]]:  #359 (line in Coconut source)
    """
    writeDynamicBitmap :: FilePath -> DynamicImage -> IO (Either String Bool)
    """  #362 (line in Coconut source)
    return _coconut_tail_call_of(either)(  #363 (line in Coconut source)
        lambda e: pure(Left(e)),  #364 (line in Coconut source)
        lambda contents: writeFile(path, contents).__fmap__(lambda _: Right(True)),  #365 (line in Coconut source)
        encodeDynamicBitmap(img))  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeDynamicBitmap)  #359 (line in Coconut source)


__all__ = [  #370 (line in Coconut source)
    "decodeBitmap",  #371 (line in Coconut source)
    "decodeBitmapWithMetadata",  #372 (line in Coconut source)
    "decodeBitmapWithPaletteAndMetadata",  #373 (line in Coconut source)
    "greyPalette",  #374 (line in Coconut source)
    "encodeBitmap",  #375 (line in Coconut source)
    "encodeBitmapWithMetadata",  #376 (line in Coconut source)
    "encodeBitmapWithPaletteAndMetadata",  #377 (line in Coconut source)
    "encodeDynamicBitmap",  #378 (line in Coconut source)
    "writeBitmap",  #379 (line in Coconut source)
    "writeDynamicBitmap"]  #380 (line in Coconut source)
