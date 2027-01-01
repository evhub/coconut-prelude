#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x23e188a0

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Codec/Picture/Tga.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Picture.Tga: Targa files.

    encodeTga(img) |> decodeTga == Right(img)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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

from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.Codec.Picture.Internal import decoding  #12 (line in Coconut source)
from prelude.Codec.Picture.Internal import ImageError  #12 (line in Coconut source)
from prelude.Codec.Picture.Internal import interleaved  #12 (line in Coconut source)
from prelude.Codec.Picture.Internal import reordered  #12 (line in Coconut source)
from prelude.Codec.Picture.Internal import take_bytes  #12 (line in Coconut source)
from prelude.Codec.Picture.Metadata import basicMetadata  #19 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Metadatas  #19 (line in Coconut source)
from prelude.Codec.Picture.Metadata import SourceTGA  #19 (line in Coconut source)
from prelude.Codec.Picture.Types import Image  #20 (line in Coconut source)
from prelude.Codec.Picture.Types import IndexedImage  #20 (line in Coconut source)
from prelude.Codec.Picture.Types import palettedToTrueColor  #20 (line in Coconut source)
from prelude.Codec.Picture.Types import PalettedImage  #20 (line in Coconut source)
from prelude.Codec.Picture.Types import Pixel8  #20 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGB8  #20 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGBA8  #20 (line in Coconut source)
from prelude.Codec.Picture.Types import TrueColorImage  #20 (line in Coconut source)
from prelude.Data.ByteString import writeFile  #30 (line in Coconut source)

# (the kinds of image, to which 8 is added if they're compressed)
_INDEXED, _TRUE_COLOR, _GREY = 1, 2, 3  #33 (line in Coconut source)


def _decode(contents: bytes) -> (_coconut.typing.Tuple[PalettedImage, Metadatas]):  #36 (line in Coconut source)
    id_size, _, kind, _, colors, color_bits, _, _, width, height, bits, description = unpack_from(  #37 (line in Coconut source)
        "<BBBHHBHHHHBB", contents)  #38 (line in Coconut source)
    if width == 0 or height == 0:  #40 (line in Coconut source)
        raise ImageError("Width or height is null")  #41 (line in Coconut source)
    if kind & 7 not in (_INDEXED, _TRUE_COLOR, _GREY):  #42 (line in Coconut source)
        raise ImageError("No data detected in TGA file")  #43 (line in Coconut source)
    each = _bytes_per_pixel(bits)  #44 (line in Coconut source)
    table_size = colors * ((color_bits + 7) // 8)  #45 (line in Coconut source)
    start = 18 + id_size + table_size  #46 (line in Coconut source)
    plain = (  #47 (line in Coconut source)
        _expanded(contents[start:], each, width * height)  #48 (line in Coconut source)
        if kind & 8  #49 (line in Coconut source)
        else contents[start:])  #50 (line in Coconut source)
    img = _flipped(description, _pixels(plain, bits, width, height))  #52 (line in Coconut source)
    metas = basicMetadata(SourceTGA(), width, height)  #53 (line in Coconut source)
    if kind & 7 != _INDEXED:  #54 (line in Coconut source)
        return (TrueColorImage(img), metas)  #55 (line in Coconut source)
    if img.pixelType is not Pixel8:  #56 (line in Coconut source)
        raise ImageError("Bad colorspace for image")  #57 (line in Coconut source)
    return (  #58 (line in Coconut source)
        IndexedImage(  #59 (line in Coconut source)
            img,  #60 (line in Coconut source)
            _pixels(  #61 (line in Coconut source)
                take_bytes(contents, 18 + id_size, table_size), color_bits, colors, 1)),  #62 (line in Coconut source)
        metas)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode)  #36 (line in Coconut source)


def _bytes_per_pixel(bits: int) -> int:  #69 (line in Coconut source)
    if bits not in (8, 16, 24, 32):  #70 (line in Coconut source)
        raise ImageError(f"Invalid bit depth ({bits})")  #71 (line in Coconut source)
    return bits // 8  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bytes_per_pixel)  #69 (line in Coconut source)


if TYPE_CHECKING:  #75 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    def _pixels(contents: bytes, bits: int, width: int, height: int) -> Image[T.Any]:  #75 (line in Coconut source)
        """An image from uncompressed pixels. What's missing from the end is black."""  #75 (line in Coconut source)

        if len(contents) != width * height * _bytes_per_pixel(bits):  #83 (line in Coconut source)
            _coconut_where_size_0 = width * height * _bytes_per_pixel(bits)  #86 (line in Coconut source)
            return _pixels(contents[:_coconut_where_size_0].ljust(_coconut_where_size_0, b"\0"), bits, width, height)  #85 (line in Coconut source)

        if bits == 8:  #87 (line in Coconut source)
            return Image(width, height, contents, Pixel8)  #87 (line in Coconut source)
        if bits == 24:  #88 (line in Coconut source)
            return Image(  #88 (line in Coconut source)
                width, height, reordered(contents, 3, [2, 1, 0]), PixelRGB8)  #89 (line in Coconut source)
        if bits == 32:  #91 (line in Coconut source)
            return Image(  #91 (line in Coconut source)
                width, height, reordered(contents, 4, [2, 1, 0, 3]), PixelRGBA8)  #92 (line in Coconut source)
        # five bits for each component, of which the largest is 255
        numbers = [high << 8 | low for low, high in zip(contents[::2], contents[1::2])]  #96 (line in Coconut source)
        planes = [  #97 (line in Coconut source)
            [(n >> shift & 31) * 255 // 31 for n in numbers] for shift in (10, 5, 0)]  #98 (line in Coconut source)
        return Image(  #100 (line in Coconut source)
            width, height, interleaved([*planes, [255,] * len(numbers)]), PixelRGBA8)  #101 (line in Coconut source)


else:  #75 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    @_coconut_match_params('0 contents, bits, width, height', {"contents": 'bytes', "bits": 'int', "width": 'int', "height": 'int', "return": 'Image[T.Any]'})  #75 (line in Coconut source)
    def _pixels(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #75 (line in Coconut source)
        """An image from uncompressed pixels. What's missing from the end is black."""  #75 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #75 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #75 (line in Coconut source)
        while True:  #75 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #75 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #75 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #75 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #75 (line in Coconut source)
            if not _coconut_match_check_0:  #78 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #78 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("contents" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("bits" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("width" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("height" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("contents")  #78 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("bits")  #78 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("width")  #78 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("height")  #78 (line in Coconut source)
                    _coconut_match_set_name_contents = _coconut_match_temp_0  #78 (line in Coconut source)
                    _coconut_match_set_name_bits = _coconut_match_temp_1  #78 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_temp_2  #78 (line in Coconut source)
                    _coconut_match_set_name_height = _coconut_match_temp_3  #78 (line in Coconut source)
                    if not _coconut_match_kwargs:  #78 (line in Coconut source)
                        _coconut_match_check_0 = True  #78 (line in Coconut source)
                if _coconut_match_check_0:  #78 (line in Coconut source)
                    contents = _coconut_match_set_name_contents  #78 (line in Coconut source)
                    bits = _coconut_match_set_name_bits  #78 (line in Coconut source)
                    width = _coconut_match_set_name_width  #78 (line in Coconut source)
                    height = _coconut_match_set_name_height  #78 (line in Coconut source)
                    if len(contents) != width * height * _bytes_per_pixel(bits):  #83 (line in Coconut source)

                        _coconut_where_size_0 = width * height * _bytes_per_pixel(bits)  #86 (line in Coconut source)
                        try:  #85 (line in Coconut source)
                            _coconut_tre_check_0 = _pixels is _coconut_recursive_func_0  #85 (line in Coconut source)
                        except _coconut.NameError:  #85 (line in Coconut source)
                            _coconut_tre_check_0 = False  #85 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #85 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(contents[:_coconut_where_size_0].ljust(_coconut_where_size_0, b"\0"), bits, width, height)  #85 (line in Coconut source)
                            continue  #85 (line in Coconut source)
                        else:  #85 (line in Coconut source)
                            return _coconut_tail_call_of(_pixels)(contents[:_coconut_where_size_0].ljust(_coconut_where_size_0, b"\0"), bits, width, height)  #85 (line in Coconut source)


                    else:  #83 (line in Coconut source)
                        _coconut_match_check_0 = False  #78 (line in Coconut source)

            if not _coconut_match_check_0:  #87 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("contents" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("width" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("height" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                    if _coconut_match_args[1] == 8:  #87 (line in Coconut source)
                        _coconut_match_set_name_contents = _coconut_match_args[0]  #87 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("width")  #87 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("height")  #87 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_temp_4  #87 (line in Coconut source)
                        _coconut_match_set_name_height = _coconut_match_temp_5  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_0 = True  #87 (line in Coconut source)
                if _coconut_match_check_0:  #87 (line in Coconut source)
                    contents = _coconut_match_set_name_contents  #87 (line in Coconut source)
                    width = _coconut_match_set_name_width  #87 (line in Coconut source)
                    height = _coconut_match_set_name_height  #87 (line in Coconut source)

                    return _coconut_tail_call_of(Image)(width, height, contents, Pixel8)  #87 (line in Coconut source)

            if not _coconut_match_check_0:  #88 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #88 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("contents" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("width" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("height" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                    if _coconut_match_args[1] == 24:  #88 (line in Coconut source)
                        _coconut_match_set_name_contents = _coconut_match_args[0]  #88 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("width")  #88 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("height")  #88 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_temp_6  #88 (line in Coconut source)
                        _coconut_match_set_name_height = _coconut_match_temp_7  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_0 = True  #88 (line in Coconut source)
                if _coconut_match_check_0:  #88 (line in Coconut source)
                    contents = _coconut_match_set_name_contents  #88 (line in Coconut source)
                    width = _coconut_match_set_name_width  #88 (line in Coconut source)
                    height = _coconut_match_set_name_height  #88 (line in Coconut source)

                    return _coconut_tail_call_of(Image)(  #88 (line in Coconut source)
                        width, height, reordered(contents, 3, [2, 1, 0]), PixelRGB8)  #89 (line in Coconut source)

            if not _coconut_match_check_0:  #91 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #91 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("contents" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("width" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("height" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                    if _coconut_match_args[1] == 32:  #91 (line in Coconut source)
                        _coconut_match_set_name_contents = _coconut_match_args[0]  #91 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("width")  #91 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("height")  #91 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_temp_8  #91 (line in Coconut source)
                        _coconut_match_set_name_height = _coconut_match_temp_9  #91 (line in Coconut source)
                        if not _coconut_match_kwargs:  #91 (line in Coconut source)
                            _coconut_match_check_0 = True  #91 (line in Coconut source)
                if _coconut_match_check_0:  #91 (line in Coconut source)
                    contents = _coconut_match_set_name_contents  #91 (line in Coconut source)
                    width = _coconut_match_set_name_width  #91 (line in Coconut source)
                    height = _coconut_match_set_name_height  #91 (line in Coconut source)

                    return _coconut_tail_call_of(Image)(  #91 (line in Coconut source)
                        width, height, reordered(contents, 4, [2, 1, 0, 3]), PixelRGBA8)  #92 (line in Coconut source)

            if not _coconut_match_check_0:  #94 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #94 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("contents" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("width" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("height" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                    _coconut_match_set_name_contents = _coconut_match_args[0]  #94 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("width")  #94 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("height")  #94 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_temp_10  #94 (line in Coconut source)
                    _coconut_match_set_name_height = _coconut_match_temp_11  #94 (line in Coconut source)
                    if not _coconut_match_kwargs:  #94 (line in Coconut source)
                        _coconut_match_check_0 = True  #94 (line in Coconut source)
                if _coconut_match_check_0:  #94 (line in Coconut source)
                    contents = _coconut_match_set_name_contents  #94 (line in Coconut source)
                    width = _coconut_match_set_name_width  #94 (line in Coconut source)
                    height = _coconut_match_set_name_height  #94 (line in Coconut source)

                    numbers = [high << 8 | low for low, high in zip(contents[::2], contents[1::2])]  #96 (line in Coconut source)
                    planes = [  #97 (line in Coconut source)
                        [(n >> shift & 31) * 255 // 31 for n in numbers] for shift in (10, 5, 0)]  #98 (line in Coconut source)
                    return _coconut_tail_call_of(Image)(  #100 (line in Coconut source)
                        width, height, interleaved([*planes, [255,] * len(numbers)]), PixelRGBA8)  #101 (line in Coconut source)



            if _coconut_match_check_0 is False:  #75 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _pixels', _coconut_match_args, _coconut_match_kwargs)  #75 (line in Coconut source)
            return None  #75 (line in Coconut source)

    _coconut_recursive_func_0 = _pixels  #75 (line in Coconut source)



def _expanded(contents: bytes, each: int, size: int) -> bytes:  #105 (line in Coconut source)
    """Up to size pixels, from runs of the same pixel and of different ones."""  #106 (line in Coconut source)

    @_coconut_match_params('1 _coconut_match_arg_0')  #108 (line in Coconut source)
    def next_run(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #108 (line in Coconut source)
        if TYPE_CHECKING:  #108 (line in Coconut source)
            _coconut_match_set_name_at = _coconut_sentinel  #108 (line in Coconut source)
            _coconut_match_set_name_left = _coconut_sentinel  #108 (line in Coconut source)
            at = _coconut_sentinel  #108 (line in Coconut source)
            left = _coconut_sentinel  #108 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #108 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #108 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #108 (line in Coconut source)
            raise _coconut_FunctionMatchError('def next_run((at, left))', _coconut_match_args, _coconut_match_kwargs)  #108 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_args[0]  #108 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 2)):  #108 (line in Coconut source)
            raise _coconut_FunctionMatchError('def next_run((at, left))', _coconut_match_args, _coconut_match_kwargs)  #108 (line in Coconut source)
        _coconut_match_set_name_at = _coconut_match_temp_12[0]  #108 (line in Coconut source)
        _coconut_match_set_name_left = _coconut_match_temp_12[1]  #108 (line in Coconut source)
        if _coconut_match_kwargs:  #108 (line in Coconut source)
            raise _coconut_FunctionMatchError('def next_run((at, left))', _coconut_match_args, _coconut_match_kwargs)  #108 (line in Coconut source)
        at = _coconut_match_set_name_at  #108 (line in Coconut source)
        left = _coconut_match_set_name_left  #108 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #108 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def next_run((at, left))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #108 (line in Coconut source)

        if left <= 0 or at >= len(contents):  #109 (line in Coconut source)
            return None  #110 (line in Coconut source)
        length = (contents[at] & 127) + 1  #111 (line in Coconut source)
        if contents[at] & 128:  #112 (line in Coconut source)
            return (  #113 (line in Coconut source)
                contents[at + 1:at + 1 + each] * length, (at + 1 + each, left - length))  #114 (line in Coconut source)
        return (  #116 (line in Coconut source)
            contents[at + 1:at + 1 + each * length],  #117 (line in Coconut source)
            (at + 1 + each * length, left - length))  #118 (line in Coconut source)

    if TYPE_CHECKING:  #108 (line in Coconut source)
        @_coconut_match_signature(next_run)  # type: ignore  #108 (line in Coconut source)
        def next_run(_coconut_match_arg_0: _coconut.typing.Any, /): ...  #108 (line in Coconut source)


    return b"".join(unfold(next_run, (0, size)))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expanded)  #105 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def _flipped(description: int, img: Image[T.Any]) -> Image[T.Any]:  #124 (line in Coconut source)
    """Images are from the bottom up, unless bit 5 is set, and from right to left if bit 4 is."""  #125 (line in Coconut source)
    each = len(img.imageData) // (img.imageWidth * img.imageHeight)  #126 (line in Coconut source)
    line = img.imageWidth * each  #127 (line in Coconut source)
    lines = [img.imageData[i:i + line] for i in range(0, len(img.imageData), line)]  #128 (line in Coconut source)
    turned = (  #129 (line in Coconut source)
        [reordered(x[::-1], each, range(each)[::-1]) for x in lines]  #130 (line in Coconut source)
        if description & 16  #131 (line in Coconut source)
        else lines)  #132 (line in Coconut source)
    return _coconut_tail_call_of(Image)(  #134 (line in Coconut source)
        img.imageWidth,  #135 (line in Coconut source)
        img.imageHeight,  #136 (line in Coconut source)
        b"".join(turned if description & 32 else turned[::-1]),  #137 (line in Coconut source)
        img.pixelType)  #138 (line in Coconut source)


# The interface:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flipped)  #124 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def decodeTga(contents: bytes) -> Either[str, Image[T.Any]]:  #145 (line in Coconut source)
    """
    decodeTga :: ByteString -> Either String DynamicImage
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(decodeTgaWithMetadata(contents).__fmap__)(_coconut.operator.itemgetter((0)))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeTga)  #145 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def decodeTgaWithMetadata(contents: bytes) -> Either[str, (_coconut.typing.Tuple[Image[T.Any], Metadatas])]:  #152 (line in Coconut source)
    """
    decodeTgaWithMetadata :: ByteString -> Either String (DynamicImage, Metadatas)
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(decodeTgaWithPaletteAndMetadata(contents).__fmap__)(  #156 (line in Coconut source)
        lambda found: (palettedToTrueColor(found[0]), found[1]))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeTgaWithMetadata)  #152 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def decodeTgaWithPaletteAndMetadata(  #161 (line in Coconut source)
    contents: bytes  #162 (line in Coconut source)
    ) -> Either[str, (_coconut.typing.Tuple[PalettedImage, Metadatas])]:  #163 (line in Coconut source)
    """
    decodeTgaWithPaletteAndMetadata :: ByteString -> Either String (PalettedImage, Metadatas)
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(decoding)(_decode, contents)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeTgaWithPaletteAndMetadata)  #161 (line in Coconut source)


_KIND_OF: T.Mapping[T.Any, (_coconut.typing.Tuple[int, int])] = frozendict({  #170 (line in Coconut source)
    Pixel8: (_GREY, 8),  #171 (line in Coconut source)
    PixelRGB8: (_TRUE_COLOR, 24),  #172 (line in Coconut source)
    PixelRGBA8: (_TRUE_COLOR, 32)})  #173 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #170 (line in Coconut source)


def encodeTga(img: Image[T.Any]) -> bytes:  #177 (line in Coconut source)
    """
    encodeTga :: TgaSaveable px => Image px -> ByteString
    -- of Pixel8s, PixelRGB8s, or PixelRGBA8s
    """  #181 (line in Coconut source)
    if img.pixelType not in _KIND_OF:  #182 (line in Coconut source)
        raise TypeError(  #183 (line in Coconut source)
            f"TGA files can't have {img.pixelType.__name__}s (convertImage changes their type)")  #184 (line in Coconut source)
    kind, bits = _KIND_OF[img.pixelType]  #186 (line in Coconut source)
    each = bits // 8  #187 (line in Coconut source)
    contents = (  #188 (line in Coconut source)
        img.imageData  #189 (line in Coconut source)
        if each == 1  #190 (line in Coconut source)
        else reordered(img.imageData, each, [2, 1, 0, 3][:each]))  #191 (line in Coconut source)
    # (bit 5 of the last byte says that it's from the top down)
    return (  #194 (line in Coconut source)
        pack(  #195 (line in Coconut source)
            "<BBBHHBHHHHBB",  #196 (line in Coconut source)
            0,  #197 (line in Coconut source)
            0,  #198 (line in Coconut source)
            kind,  #199 (line in Coconut source)
            0,  #200 (line in Coconut source)
            0,  #201 (line in Coconut source)
            0,  #202 (line in Coconut source)
            0,  #203 (line in Coconut source)
            0,  #204 (line in Coconut source)
            img.imageWidth,  #205 (line in Coconut source)
            img.imageHeight,  #206 (line in Coconut source)
            bits,  #207 (line in Coconut source)
            32)  #208 (line in Coconut source)
        + contents)  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeTga)  #177 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def writeTga(path: str, img: Image[T.Any]) -> IO[Unit]:  #214 (line in Coconut source)
    """
    writeTga :: TgaSaveable pixel => FilePath -> Image pixel -> IO ()
    """  #217 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, encodeTga(img))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeTga)  #214 (line in Coconut source)


__all__ = [  #221 (line in Coconut source)
    "decodeTga",  #222 (line in Coconut source)
    "decodeTgaWithMetadata",  #223 (line in Coconut source)
    "decodeTgaWithPaletteAndMetadata",  #224 (line in Coconut source)
    "encodeTga",  #225 (line in Coconut source)
    "writeTga"]  #226 (line in Coconut source)
