#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb16a978a

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Codec/Picture/Tiff.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Picture.Tiff: TIFF files, which can have many kinds of pixels.

    decodeTiff(contents)  # Right(img)
    writeTiff("deep.tiff", convertImage(PixelRGB16, img))

They're read with any number of bits, in strips or tiles, with their
components together or apart, and with any of the usual kinds of compression
but those for faxes.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #12 (line in Coconut source)
from array import array  #13 (line in Coconut source)
from struct import pack  #14 (line in Coconut source)

import prelude.Codec.Compression.Zlib as _Zlib  #16 (line in Coconut source)
from prelude.base.classes import mappend  #17 (line in Coconut source)
from prelude.base.io import IO  #18 (line in Coconut source)
from prelude.base.types import Either  #19 (line in Coconut source)
from prelude.base.types import Left  #19 (line in Coconut source)
from prelude.base.types import Right  #19 (line in Coconut source)
from prelude.base.types import Unit  #19 (line in Coconut source)
from prelude.Codec.Picture.Directory import Entries  #20 (line in Coconut source)
from prelude.Codec.Picture.Directory import metadata_of  #20 (line in Coconut source)
from prelude.Codec.Picture.Directory import read_directory  #20 (line in Coconut source)
from prelude.Codec.Picture.Directory import read_header  #20 (line in Coconut source)
from prelude.Codec.Picture.Directory import write_directory  #20 (line in Coconut source)
from prelude.Codec.Picture.Internal import decoded_array  #21 (line in Coconut source)
from prelude.Codec.Picture.Internal import decoding  #21 (line in Coconut source)
from prelude.Codec.Picture.Internal import encoded_bytes  #21 (line in Coconut source)
from prelude.Codec.Picture.Internal import ImageError  #21 (line in Coconut source)
from prelude.Codec.Picture.Internal import interleaved  #21 (line in Coconut source)
from prelude.Codec.Picture.Internal import row_size  #21 (line in Coconut source)
from prelude.Codec.Picture.Internal import unpacked  #21 (line in Coconut source)
from prelude.Codec.Picture.Jpg import decodeJpeg  #30 (line in Coconut source)
from prelude.Codec.Picture.LZW import lzw_decode  #31 (line in Coconut source)
from prelude.Codec.Picture.Metadata import basicMetadata  #32 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Metadatas  #32 (line in Coconut source)
from prelude.Codec.Picture.Metadata import SourceTiff  #32 (line in Coconut source)
from prelude.Codec.Picture.Metadata.Exif import ExifData  #33 (line in Coconut source)
from prelude.Codec.Picture.Metadata.Exif import ExifLong  #33 (line in Coconut source)
from prelude.Codec.Picture.Metadata.Exif import ExifLongs  #33 (line in Coconut source)
from prelude.Codec.Picture.Metadata.Exif import ExifShort  #33 (line in Coconut source)
from prelude.Codec.Picture.Metadata.Exif import ExifShorts  #33 (line in Coconut source)
from prelude.Codec.Picture.Metadata.Exif import ExifTag  #33 (line in Coconut source)
from prelude.Codec.Picture.Metadata.Exif import ExifUndefined  #33 (line in Coconut source)
from prelude.Codec.Picture.Types import Image  #42 (line in Coconut source)
from prelude.Codec.Picture.Types import IndexedImage  #42 (line in Coconut source)
from prelude.Codec.Picture.Types import palettedToTrueColor  #42 (line in Coconut source)
from prelude.Codec.Picture.Types import PalettedImage  #42 (line in Coconut source)
from prelude.Codec.Picture.Types import Pixel16  #42 (line in Coconut source)
from prelude.Codec.Picture.Types import Pixel32  #42 (line in Coconut source)
from prelude.Codec.Picture.Types import Pixel8  #42 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelCMYK16  #42 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelCMYK8  #42 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelF  #42 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGB16  #42 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGB8  #42 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGBA16  #42 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGBA8  #42 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGBF  #42 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelYA16  #42 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelYA8  #42 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelYCbCr8  #42 (line in Coconut source)
from prelude.Codec.Picture.Types import TrueColorImage  #42 (line in Coconut source)
from prelude.Data.ByteString import writeFile  #63 (line in Coconut source)

# (what TIFF calls the kinds of colors)
_WHITE_IS_ZERO, _BLACK_IS_ZERO, _RGB, _PALETTE, _CMYK, _YCBCR = 0, 1, 2, 3, 5, 6  #66 (line in Coconut source)

# a tag that Haskell's package has no name for: the tables that the JPEG files in a TIFF file share
_JPEG_TABLES = 347  #69 (line in Coconut source)


class _Layout(_coconut.typing.NamedTuple("_Layout", [("order", 'str'), ("width", 'int'), ("height", 'int'), ("colors", 'int'), ("samples", 'int'), ("bits", 'int'), ("is_float", 'bool'), ("is_apart", 'bool'), ("compression", 'int'), ("is_changes", 'bool'), ("is_reversed", 'bool'), ("piece", '(_coconut.typing.Tuple[int, int])'), ("halves", '(_coconut.typing.Tuple[int, int])')])):  # how many pixels across and down share their colors, if they're PixelYCbCr8s  # the size of a strip or tile  # whether the first pixel is in the lowest bits  # whether samples are kept as their differences from the ones before  # whether each component is by itself  # in each sample  # for each pixel  #72 (line in Coconut source)
    __slots__ = ()  # how many pixels across and down share their colors, if they're PixelYCbCr8s  # the size of a strip or tile  # whether the first pixel is in the lowest bits  # whether samples are kept as their differences from the ones before  # whether each component is by itself  # in each sample  # for each pixel  #72 (line in Coconut source)
    _coconut_is_data = True  # how many pixels across and down share their colors, if they're PixelYCbCr8s  # the size of a strip or tile  # whether the first pixel is in the lowest bits  # whether samples are kept as their differences from the ones before  # whether each component is by itself  # in each sample  # for each pixel  #72 (line in Coconut source)
    __match_args__ = ('order', 'width', 'height', 'colors', 'samples', 'bits', 'is_float', 'is_apart', 'compression', 'is_changes', 'is_reversed', 'piece', 'halves')  # how many pixels across and down share their colors, if they're PixelYCbCr8s  # the size of a strip or tile  # whether the first pixel is in the lowest bits  # whether samples are kept as their differences from the ones before  # whether each component is by itself  # in each sample  # for each pixel  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # how many pixels across and down share their colors, if they're PixelYCbCr8s  # the size of a strip or tile  # whether the first pixel is in the lowest bits  # whether samples are kept as their differences from the ones before  # whether each component is by itself  # in each sample  # for each pixel  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # how many pixels across and down share their colors, if they're PixelYCbCr8s  # the size of a strip or tile  # whether the first pixel is in the lowest bits  # whether samples are kept as their differences from the ones before  # whether each component is by itself  # in each sample  # for each pixel  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # how many pixels across and down share their colors, if they're PixelYCbCr8s  # the size of a strip or tile  # whether the first pixel is in the lowest bits  # whether samples are kept as their differences from the ones before  # whether each component is by itself  # in each sample  # for each pixel  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # how many pixels across and down share their colors, if they're PixelYCbCr8s  # the size of a strip or tile  # whether the first pixel is in the lowest bits  # whether samples are kept as their differences from the ones before  # whether each component is by itself  # in each sample  # for each pixel  #72 (line in Coconut source)
    def __eq__(self, other):  # how many pixels across and down share their colors, if they're PixelYCbCr8s  # the size of a strip or tile  # whether the first pixel is in the lowest bits  # whether samples are kept as their differences from the ones before  # whether each component is by itself  # in each sample  # for each pixel  #72 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  # how many pixels across and down share their colors, if they're PixelYCbCr8s  # the size of a strip or tile  # whether the first pixel is in the lowest bits  # whether samples are kept as their differences from the ones before  # whether each component is by itself  # in each sample  # for each pixel  #72 (line in Coconut source)
    def __hash__(self):  # how many pixels across and down share their colors, if they're PixelYCbCr8s  # the size of a strip or tile  # whether the first pixel is in the lowest bits  # whether samples are kept as their differences from the ones before  # whether each component is by itself  # in each sample  # for each pixel  #72 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  # how many pixels across and down share their colors, if they're PixelYCbCr8s  # the size of a strip or tile  # whether the first pixel is in the lowest bits  # whether samples are kept as their differences from the ones before  # whether each component is by itself  # in each sample  # for each pixel  #72 (line in Coconut source)
    if not TYPE_CHECKING:  # how many pixels across and down share their colors, if they're PixelYCbCr8s  # the size of a strip or tile  # whether the first pixel is in the lowest bits  # whether samples are kept as their differences from the ones before  # whether each component is by itself  # in each sample  # for each pixel  #72 (line in Coconut source)
        order: str  # how many pixels across and down share their colors, if they're PixelYCbCr8s  # the size of a strip or tile  # whether the first pixel is in the lowest bits  # whether samples are kept as their differences from the ones before  # whether each component is by itself  # in each sample  # for each pixel  #72 (line in Coconut source)
        width: int  # how many pixels across and down share their colors, if they're PixelYCbCr8s  # the size of a strip or tile  # whether the first pixel is in the lowest bits  # whether samples are kept as their differences from the ones before  # whether each component is by itself  # in each sample  # for each pixel  #72 (line in Coconut source)
        height: int  # how many pixels across and down share their colors, if they're PixelYCbCr8s  # the size of a strip or tile  # whether the first pixel is in the lowest bits  # whether samples are kept as their differences from the ones before  # whether each component is by itself  # in each sample  # for each pixel  #72 (line in Coconut source)
        colors: int  # how many pixels across and down share their colors, if they're PixelYCbCr8s  # the size of a strip or tile  # whether the first pixel is in the lowest bits  # whether samples are kept as their differences from the ones before  # whether each component is by itself  # in each sample  # for each pixel  #72 (line in Coconut source)
        samples: int  # how many pixels across and down share their colors, if they're PixelYCbCr8s  # the size of a strip or tile  # whether the first pixel is in the lowest bits  # whether samples are kept as their differences from the ones before  # whether each component is by itself  # in each sample  # for each pixel  #72 (line in Coconut source)
        bits: int  # how many pixels across and down share their colors, if they're PixelYCbCr8s  # the size of a strip or tile  # whether the first pixel is in the lowest bits  # whether samples are kept as their differences from the ones before  # whether each component is by itself  # in each sample  # for each pixel  #72 (line in Coconut source)
        is_float: bool  # how many pixels across and down share their colors, if they're PixelYCbCr8s  # the size of a strip or tile  # whether the first pixel is in the lowest bits  # whether samples are kept as their differences from the ones before  # whether each component is by itself  # in each sample  # for each pixel  #72 (line in Coconut source)
        is_apart: bool  # how many pixels across and down share their colors, if they're PixelYCbCr8s  # the size of a strip or tile  # whether the first pixel is in the lowest bits  # whether samples are kept as their differences from the ones before  # whether each component is by itself  # in each sample  # for each pixel  #72 (line in Coconut source)
        compression: int  # how many pixels across and down share their colors, if they're PixelYCbCr8s  # the size of a strip or tile  # whether the first pixel is in the lowest bits  # whether samples are kept as their differences from the ones before  # whether each component is by itself  # in each sample  # for each pixel  #72 (line in Coconut source)
        is_changes: bool  # how many pixels across and down share their colors, if they're PixelYCbCr8s  # the size of a strip or tile  # whether the first pixel is in the lowest bits  # whether samples are kept as their differences from the ones before  # whether each component is by itself  # in each sample  # for each pixel  #72 (line in Coconut source)
        is_reversed: bool  # how many pixels across and down share their colors, if they're PixelYCbCr8s  # the size of a strip or tile  # whether the first pixel is in the lowest bits  # whether samples are kept as their differences from the ones before  # whether each component is by itself  # in each sample  # for each pixel  #72 (line in Coconut source)
        piece: (_coconut.typing.Tuple[int, int])  # how many pixels across and down share their colors, if they're PixelYCbCr8s  # the size of a strip or tile  # whether the first pixel is in the lowest bits  # whether samples are kept as their differences from the ones before  # whether each component is by itself  # in each sample  # for each pixel  #72 (line in Coconut source)
        halves: (_coconut.typing.Tuple[int, int])  # how many pixels across and down share their colors, if they're PixelYCbCr8s  # the size of a strip or tile  # whether the first pixel is in the lowest bits  # whether samples are kept as their differences from the ones before  # whether each component is by itself  # in each sample  # for each pixel  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # how many pixels across and down share their colors, if they're PixelYCbCr8s  # the size of a strip or tile  # whether the first pixel is in the lowest bits  # whether samples are kept as their differences from the ones before  # whether each component is by itself  # in each sample  # for each pixel  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # how many pixels across and down share their colors, if they're PixelYCbCr8s  # the size of a strip or tile  # whether the first pixel is in the lowest bits  # whether samples are kept as their differences from the ones before  # whether each component is by itself  # in each sample  # for each pixel  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # how many pixels across and down share their colors, if they're PixelYCbCr8s  # the size of a strip or tile  # whether the first pixel is in the lowest bits  # whether samples are kept as their differences from the ones before  # whether each component is by itself  # in each sample  # for each pixel  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # how many pixels across and down share their colors, if they're PixelYCbCr8s  # the size of a strip or tile  # whether the first pixel is in the lowest bits  # whether samples are kept as their differences from the ones before  # whether each component is by itself  # in each sample  # for each pixel  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # how many pixels across and down share their colors, if they're PixelYCbCr8s  # the size of a strip or tile  # whether the first pixel is in the lowest bits  # whether samples are kept as their differences from the ones before  # whether each component is by itself  # in each sample  # for each pixel  #72 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (order, width, height, colors, samples, bits, is_float, is_apart, compression, is_changes, is_reversed, piece, halves,) = _coconut.data_field_getters(13)  # how many pixels across and down share their colors, if they're PixelYCbCr8s  # the size of a strip or tile  # whether the first pixel is in the lowest bits  # whether samples are kept as their differences from the ones before  # whether each component is by itself  # in each sample  # for each pixel  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # how many pixels across and down share their colors, if they're PixelYCbCr8s  # the size of a strip or tile  # whether the first pixel is in the lowest bits  # whether samples are kept as their differences from the ones before  # whether each component is by itself  # in each sample  # for each pixel  #72 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('order', 'width', 'height', 'colors', 'samples', 'bits', 'is_float', 'is_apart', 'compression', 'is_changes', 'is_reversed', 'piece', 'halves'))  # how many pixels across and down share their colors, if they're PixelYCbCr8s  # the size of a strip or tile  # whether the first pixel is in the lowest bits  # whether samples are kept as their differences from the ones before  # whether each component is by itself  # in each sample  # for each pixel  #72 (line in Coconut source)


# Reading:


if TYPE_CHECKING:  #92 (line in Coconut source)
    def _numbers(value: ExifData) -> _coconut.typing.Sequence[int]:  #92 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, ExifShort, 'ExifShort', 1)  # type: _coconut_matched_fields  #94 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, ExifLong, 'ExifLong', 1)  # type: _coconut_matched_fields  #95 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, ExifShorts, 'ExifShorts', 1)  # type: _coconut_matched_fields  #96 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, ExifLongs, 'ExifLongs', 1)  # type: _coconut_matched_fields  #97 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, ExifUndefined, 'ExifUndefined', 1)  # type: _coconut_matched_fields  #98 (line in Coconut source)
        if _coconut.isinstance(value, ExifShort):  #94 (line in Coconut source)
            _coconut_case_n_0 = _coconut.fields_of(ExifShort)(value)[0]  #94 (line in Coconut source)
            return [_coconut_case_n_0,]  #94 (line in Coconut source)
        if _coconut.isinstance(value, ExifLong):  #95 (line in Coconut source)
            _coconut_case_n_1 = _coconut.fields_of(ExifLong)(value)[0]  #95 (line in Coconut source)
            return [_coconut_case_n_1,]  #95 (line in Coconut source)
        if _coconut.isinstance(value, ExifShorts):  #96 (line in Coconut source)
            _coconut_case_ns_0 = _coconut.fields_of(ExifShorts)(value)[0]  #96 (line in Coconut source)
            return _coconut_case_ns_0  #96 (line in Coconut source)
        if _coconut.isinstance(value, ExifLongs):  #97 (line in Coconut source)
            _coconut_case_ns_1 = _coconut.fields_of(ExifLongs)(value)[0]  #97 (line in Coconut source)
            return _coconut_case_ns_1  #97 (line in Coconut source)
        if _coconut.isinstance(value, ExifUndefined):  #98 (line in Coconut source)
            contents = _coconut.fields_of(ExifUndefined)(value)[0]  #98 (line in Coconut source)
            return list(contents)  #98 (line in Coconut source)
        return []  #99 (line in Coconut source)


else:  #92 (line in Coconut source)
    @_coconut_match_params('1 value', {"value": 'ExifData', "return": '_coconut.typing.Sequence[int]'})  #92 (line in Coconut source)
    def _numbers(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #92 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #92 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #92 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #92 (line in Coconut source)
        if not _coconut_match_check_0:  #94 (line in Coconut source)
            if _coconut_match_args_len == 1:  #94 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #94 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, ExifShort):  #94 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, ExifShort, 'ExifShort', 1)  # type: _coconut_matched_fields  #94 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #94 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_1[0]  #94 (line in Coconut source)
                        if not _coconut_match_kwargs:  #94 (line in Coconut source)
                            _coconut_match_check_0 = True  #94 (line in Coconut source)
            if _coconut_match_check_0:  #94 (line in Coconut source)
                n = _coconut_match_set_name_n  #94 (line in Coconut source)

                return [n,]  #94 (line in Coconut source)

        if not _coconut_match_check_0:  #95 (line in Coconut source)
            if _coconut_match_args_len == 1:  #95 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #95 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, ExifLong):  #95 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, ExifLong, 'ExifLong', 1)  # type: _coconut_matched_fields  #95 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #95 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_3[0]  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_0 = True  #95 (line in Coconut source)
            if _coconut_match_check_0:  #95 (line in Coconut source)
                n = _coconut_match_set_name_n  #95 (line in Coconut source)

                return [n,]  #95 (line in Coconut source)

        if not _coconut_match_check_0:  #96 (line in Coconut source)
            if _coconut_match_args_len == 1:  #96 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #96 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, ExifShorts):  #96 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, ExifShorts, 'ExifShorts', 1)  # type: _coconut_matched_fields  #96 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #96 (line in Coconut source)
                        _coconut_match_set_name_ns = _coconut_match_temp_5[0]  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_0 = True  #96 (line in Coconut source)
            if _coconut_match_check_0:  #96 (line in Coconut source)
                ns = _coconut_match_set_name_ns  #96 (line in Coconut source)

                return ns  #96 (line in Coconut source)

        if not _coconut_match_check_0:  #97 (line in Coconut source)
            if _coconut_match_args_len == 1:  #97 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #97 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, ExifLongs):  #97 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, ExifLongs, 'ExifLongs', 1)  # type: _coconut_matched_fields  #97 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #97 (line in Coconut source)
                        _coconut_match_set_name_ns = _coconut_match_temp_7[0]  #97 (line in Coconut source)
                        if not _coconut_match_kwargs:  #97 (line in Coconut source)
                            _coconut_match_check_0 = True  #97 (line in Coconut source)
            if _coconut_match_check_0:  #97 (line in Coconut source)
                ns = _coconut_match_set_name_ns  #97 (line in Coconut source)

                return ns  #97 (line in Coconut source)

        if not _coconut_match_check_0:  #98 (line in Coconut source)
            if _coconut_match_args_len == 1:  #98 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #98 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, ExifUndefined):  #98 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, ExifUndefined, 'ExifUndefined', 1)  # type: _coconut_matched_fields  #98 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #98 (line in Coconut source)
                        _coconut_match_set_name_contents = _coconut_match_temp_9[0]  #98 (line in Coconut source)
                        if not _coconut_match_kwargs:  #98 (line in Coconut source)
                            _coconut_match_check_0 = True  #98 (line in Coconut source)
            if _coconut_match_check_0:  #98 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #98 (line in Coconut source)

                return list(contents)  #98 (line in Coconut source)

        if not _coconut_match_check_0:  #99 (line in Coconut source)
            if _coconut_match_args_len == 1:  #99 (line in Coconut source)
                if not _coconut_match_kwargs:  #99 (line in Coconut source)
                    _coconut_match_check_0 = True  #99 (line in Coconut source)
            if _coconut_match_check_0:  #99 (line in Coconut source)

                return []  #99 (line in Coconut source)



        if _coconut_match_check_0 is False:  #92 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _numbers:', _coconut_match_args, _coconut_match_kwargs)  #92 (line in Coconut source)




def _layout(order: str, entries: Entries) -> _Layout:  #102 (line in Coconut source)
    def all_of(tag: int, default: _coconut.typing.Sequence[int]) -> _coconut.typing.Sequence[int]:  #103 (line in Coconut source)
        return (_numbers(entries[tag]) if tag in entries else []) or default  #103 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(all_of, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut})  #103 (line in Coconut source)


    def one(tag: int, default: int) -> int:  #104 (line in Coconut source)
        return all_of(tag, [default,])[0]  #104 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(one, None, lambda: {"int": lambda: int})  #104 (line in Coconut source)


    width, height = one(ExifTag.TagImageWidth, 0), one(ExifTag.TagImageLength, 0)  #106 (line in Coconut source)
    if not width or not height:  #107 (line in Coconut source)
        raise ImageError("Can't find width or height")  #108 (line in Coconut source)
    samples, bits = one(ExifTag.TagSamplesPerPixel, 1), all_of(ExifTag.TagBitsPerSample, [1,])  #109 (line in Coconut source)
    if len(set(bits)) != 1:  #110 (line in Coconut source)
        raise ImageError("The components have different numbers of bits")  #111 (line in Coconut source)
    kind, predictor = one(ExifTag.TagSampleFormat, 1), one(ExifTag.TagPredictor, 1)  #112 (line in Coconut source)
    if kind not in (1, 3, 4):  #113 (line in Coconut source)
        raise ImageError(f"Undefined data format ({kind})")  #114 (line in Coconut source)
    if predictor not in (1, 2):  #115 (line in Coconut source)
        raise ImageError(f"Unknown predictor ({predictor})")  #116 (line in Coconut source)
    if kind == 3 and bits[0] != 32:  #117 (line in Coconut source)
        raise ImageError("Floating point numbers have to be 32 bits")  #118 (line in Coconut source)
    colors = one(ExifTag.TagPhotometricInterpretation, _BLACK_IS_ZERO)  #119 (line in Coconut source)
    halves = all_of(ExifTag.TagYCbCrSubsampling, [2, 2])  #120 (line in Coconut source)
    return _Layout(  #121 (line in Coconut source)
        order,  #122 (line in Coconut source)
        width,  #123 (line in Coconut source)
        height,  #124 (line in Coconut source)
        colors,  #125 (line in Coconut source)
        samples,  #126 (line in Coconut source)
        bits[0],  #127 (line in Coconut source)
        kind == 3,  #128 (line in Coconut source)
        one(ExifTag.TagPlanarConfiguration, 1) == 2 and samples > 1,  #129 (line in Coconut source)
        one(ExifTag.TagCompression, 1),  #130 (line in Coconut source)
        predictor == 2,  #131 (line in Coconut source)
        one(ExifTag.TagFillOrder, 1) == 2, (  #132 (line in Coconut source)
            one(ExifTag.TagTileWidth, width),  #134 (line in Coconut source)
            one(ExifTag.TagTileLength, min(height, one(ExifTag.TagRowPerStrip, height)))),  #135 (line in Coconut source)
        (halves[0], halves[-1]) if colors == _YCBCR else (1, 1))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_layout)  #102 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def _decompressed(contents: bytes, layout: _Layout, size: int) -> bytes:  #141 (line in Coconut source)
    """A strip or tile, which should have size bytes."""  #142 (line in Coconut source)
    _coconut_case_match_to_0 = layout.compression  #143 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #144 (line in Coconut source)
    if TYPE_CHECKING:  #144 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #144 (line in Coconut source)
    _coconut_case_match_check_0 = True  #144 (line in Coconut source)
    if _coconut_case_match_check_0:  #144 (line in Coconut source)
        _coconut_case_match_check_0 = False  #144 (line in Coconut source)
        if not _coconut_case_match_check_0:  #144 (line in Coconut source)
            if _coconut_case_match_to_0 == 0:  #144 (line in Coconut source)
                _coconut_case_match_check_0 = True  #144 (line in Coconut source)

        if not _coconut_case_match_check_0:  #144 (line in Coconut source)
            if _coconut_case_match_to_0 == 1:  #144 (line in Coconut source)
                _coconut_case_match_check_0 = True  #144 (line in Coconut source)


    if _coconut_case_match_check_0 is True:  #144 (line in Coconut source)
        return contents[:size]  #144 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #145 (line in Coconut source)
        if TYPE_CHECKING:  #145 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #145 (line in Coconut source)
        if _coconut_case_match_to_0 == 5:  #145 (line in Coconut source)
            _coconut_case_match_check_0 = True  #145 (line in Coconut source)
        if _coconut_case_match_check_0 and not (contents[:1] == b"\0" and contents[1:2] and contents[1] & 1):  #145 (line in Coconut source)
            _coconut_case_match_check_0 = False  #145 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #145 (line in Coconut source)
            if TYPE_CHECKING:  #145 (line in Coconut source)
                assert contents[:1] == b"\0" and contents[1:2] and contents[1] & 1  #145 (line in Coconut source)
            return _coconut_tail_call_of(lzw_decode)(contents, 8, size)  #145 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #146 (line in Coconut source)
        if TYPE_CHECKING:  #146 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #146 (line in Coconut source)
        if _coconut_case_match_to_0 == 5:  #146 (line in Coconut source)
            _coconut_case_match_check_0 = True  #146 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #146 (line in Coconut source)
            return _coconut_tail_call_of(lzw_decode)(contents, 8, size, "big", 1)  #146 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #147 (line in Coconut source)
        if TYPE_CHECKING:  #147 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #147 (line in Coconut source)
        _coconut_case_match_check_0 = True  #147 (line in Coconut source)
        if _coconut_case_match_check_0:  #147 (line in Coconut source)
            _coconut_case_match_check_0 = False  #147 (line in Coconut source)
            if not _coconut_case_match_check_0:  #147 (line in Coconut source)
                if _coconut_case_match_to_0 == 8:  #147 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #147 (line in Coconut source)

            if not _coconut_case_match_check_0:  #147 (line in Coconut source)
                if _coconut_case_match_to_0 == 32946:  #147 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #147 (line in Coconut source)


        if _coconut_case_match_check_0 is True:  #147 (line in Coconut source)
            return _coconut_tail_call_of(_Zlib.decompress)(contents)  #147 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #148 (line in Coconut source)
        if TYPE_CHECKING:  #148 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #148 (line in Coconut source)
        if _coconut_case_match_to_0 == 32773:  #148 (line in Coconut source)
            _coconut_case_match_check_0 = True  #148 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #148 (line in Coconut source)
            return b"".join(_unfolded_runs(contents, size))  #148 (line in Coconut source)
    if TYPE_CHECKING:  #149 (line in Coconut source)
        n = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #149 (line in Coconut source)
        try: assert _coconut_case_match_to_0 not in (0, 1, 5, 8, 32946, 32773)  #149 (line in Coconut source)
        finally: pass  #149 (line in Coconut source)
    n = _coconut_case_match_to_0  #149 (line in Coconut source)
    return _coconut_tail_call_of(_unknown)(f"Unknown compression scheme {n}")  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decompressed)  #141 (line in Coconut source)


def _unknown(said: str) -> T.NoReturn:  #152 (line in Coconut source)
    raise ImageError(said)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unknown)  #152 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def _unfolded_runs(contents: bytes, size: int) -> _coconut.typing.Iterable[bytes]:  #156 (line in Coconut source)
    """The runs of PackBits, whose lengths are negative if they're of the same byte."""  #157 (line in Coconut source)

    @_coconut_match_params('1 _coconut_match_arg_0')  #159 (line in Coconut source)
    def next_run(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #159 (line in Coconut source)
        _coconut_match_check_1 = False  #159 (line in Coconut source)
        if TYPE_CHECKING:  #159 (line in Coconut source)
            _coconut_match_set_name_at = _coconut_sentinel  #159 (line in Coconut source)
            _coconut_match_set_name_left = _coconut_sentinel  #159 (line in Coconut source)
            at = _coconut_sentinel  #159 (line in Coconut source)
            left = _coconut_sentinel  #159 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #159 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #159 (line in Coconut source)
        if _coconut_match_args_len == 1:  #159 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_args[0]  #159 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2):  #159 (line in Coconut source)
                _coconut_match_set_name_at = _coconut_match_temp_10[0]  #159 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_temp_10[1]  #159 (line in Coconut source)
                if not _coconut_match_kwargs:  #159 (line in Coconut source)
                    _coconut_match_check_1 = True  #159 (line in Coconut source)
        if _coconut_match_check_1:  #159 (line in Coconut source)
            at = _coconut_match_set_name_at  #159 (line in Coconut source)
            left = _coconut_match_set_name_left  #159 (line in Coconut source)
        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #159 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def next_run((at, left)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #159 (line in Coconut source)
        if _coconut_match_check_1 is False:  #159 (line in Coconut source)
            raise _coconut_FunctionMatchError('def next_run((at, left)):', _coconut_match_args, _coconut_match_kwargs)  #159 (line in Coconut source)

        if left <= 0 or at >= len(contents):  #160 (line in Coconut source)
            return None  #161 (line in Coconut source)
        code = contents[at]  #162 (line in Coconut source)
        if code < 128:  #163 (line in Coconut source)
            return (contents[at + 1:at + 2 + code], (at + 2 + code, left - code - 1))  #164 (line in Coconut source)
        times = (257 - code) % 129  #165 (line in Coconut source)
        return (contents[at + 1:at + 2] * times, (at + (1 if code == 128 else 2), left - times))  #166 (line in Coconut source)

    if TYPE_CHECKING:  #159 (line in Coconut source)
        @_coconut_match_signature(next_run)  # type: ignore  #159 (line in Coconut source)
        def next_run(_coconut_match_arg_0: _coconut.typing.Any, /): ...  #159 (line in Coconut source)


    return _coconut_tail_call_of(unfold)(next_run, (0, size))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unfolded_runs)  #156 (line in Coconut source)


def _code(layout: _Layout) -> str:  #171 (line in Coconut source)
    """array's name for the numbers that samples are read as."""  #172 (line in Coconut source)
    return "f" if layout.is_float else "B" if layout.bits <= 8 else "H" if layout.bits <= 16 else "I"  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_code)  #171 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def _numbers_in(code: str, numbers: _coconut.typing.Iterable[T.Any]) -> T.Any:  #176 (line in Coconut source)
    if code == "B":  #176 (line in Coconut source)
        return bytes(numbers)  #176 (line in Coconut source)
    return _coconut_tail_call_of(array)(code, numbers)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_numbers_in)  #176 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def _rows_of(contents: bytes, layout: _Layout, samples: int, jpeg_tables: bytes) -> T.List[T.Any]:  #179 (line in Coconut source)
    """The rows of samples in a strip or tile."""  #180 (line in Coconut source)
    width, height = layout.piece  #181 (line in Coconut source)
    if layout.compression == 7:  #182 (line in Coconut source)
# (it's a JPEG file, maybe without its tables)
        _coconut_case_match_to_1 = decodeJpeg(jpeg_tables[:-2] + contents[2:] if jpeg_tables else contents)  #184 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #185 (line in Coconut source)
        if TYPE_CHECKING:  #185 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #185 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut_sentinel  #185 (line in Coconut source)
            problem = _coconut_sentinel  #185 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left):  #185 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #185 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #185 (line in Coconut source)
                _coconut_match_set_name_problem = _coconut_match_temp_11[0]  #185 (line in Coconut source)
                _coconut_case_match_check_1 = True  #185 (line in Coconut source)
        if _coconut_case_match_check_1:  #185 (line in Coconut source)
            problem = _coconut_match_set_name_problem  #185 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #185 (line in Coconut source)
            raise ImageError(problem)  #186 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #187 (line in Coconut source)
            if TYPE_CHECKING:  #187 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #187 (line in Coconut source)
                _coconut_match_set_name_img = _coconut_sentinel  #187 (line in Coconut source)
                img = _coconut_sentinel  #187 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Right):  #187 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #187 (line in Coconut source)
                if _coconut_match_temp_12 is not None:  #187 (line in Coconut source)
                    _coconut_match_set_name_img = _coconut_match_temp_12[0]  #187 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #187 (line in Coconut source)
            if _coconut_case_match_check_1:  #187 (line in Coconut source)
                img = _coconut_match_set_name_img  #187 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #187 (line in Coconut source)
                each = img.imageWidth * samples  #188 (line in Coconut source)
                return [img.imageData[i:i + each] for i in range(0, len(img.imageData), each)]  #189 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #184 (line in Coconut source)
            if TYPE_CHECKING:  #184 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #184 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #184 (line in Coconut source)
                    _coconut.match_already_handled()  #184 (line in Coconut source)
                else:  #184 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #184 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #184 (line in Coconut source)

    if layout.halves != (1, 1) and not layout.is_apart:  #190 (line in Coconut source)
        return _coconut_tail_call_of(_shared_colors)(contents, layout)  #191 (line in Coconut source)
    size = row_size(width * samples, layout.bits)  #192 (line in Coconut source)
    plain = _decompressed(contents, layout, size * height)  #193 (line in Coconut source)
    lines = (plain[i:i + size].ljust(size, b"\0") for i in range(0, min(len(plain), size * height), size))  #194 (line in Coconut source)
    return [  #195 (line in Coconut source)
        _samples(line.translate(_REVERSED) if layout.is_reversed else line, layout, width, samples) for line in lines]  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rows_of)  #179 (line in Coconut source)


_REVERSED = bytes((int(f"{byte:08b}"[::-1], 2) for byte in range(256)))  #200 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def _samples(line: bytes, layout: _Layout, width: int, samples: int) -> T.Any:  #203 (line in Coconut source)
    row = _undone(line, layout, width * samples)  #204 (line in Coconut source)
    if layout.is_changes and not layout.is_float:  #205 (line in Coconut source)
        return _coconut_tail_call_of(_summed)(_code(layout), row, samples, layout.bits)  #205 (line in Coconut source)
    return row  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_samples)  #203 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def _undone(line: bytes, layout: _Layout, size: int) -> T.Any:  #208 (line in Coconut source)
    """That many samples, from their bits."""  #209 (line in Coconut source)
    code, bits = _code(layout), layout.bits  #210 (line in Coconut source)
    if layout.is_float or bits in (16, 32):  #211 (line in Coconut source)
        return _coconut_tail_call_of(decoded_array)(code, line, "little" if layout.order == "<" else "big")  #212 (line in Coconut source)
    if bits in (1, 2, 4, 8):  #213 (line in Coconut source)
        return _coconut_tail_call_of(unpacked)(line, size, bits)  #214 (line in Coconut source)
# (samples whose size isn't one that computers have)
    digits = f"{int.from_bytes(line, 'big'):0{len(line) * 8}b}"  #216 (line in Coconut source)
    return _coconut_tail_call_of(_numbers_in)(code, (int(digits[i:i + bits], 2) for i in range(0, size * bits, bits)))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_undone)  #208 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def _summed(code: str, row: T.Any, samples: int, bits: int) -> T.Any:  #220 (line in Coconut source)
    """A row from the changes in it."""  #221 (line in Coconut source)
    top = (1 << bits) - 1  #222 (line in Coconut source)
    planes = [_coconut_iter_getitem(scan(lambda left, x: left + x & top, row[i::samples], 0), _coconut.slice(1, None)) for i in range(samples)]  #223 (line in Coconut source)
    return _coconut_tail_call_of(_numbers_in)(code, flatten(zip(*planes)))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_summed)  #220 (line in Coconut source)


def _shared_colors(contents: bytes, layout: _Layout) -> T.List[bytes]:  #227 (line in Coconut source)
    """The rows of an image whose colors are kept once for a few pixels, after how bright each of those is."""  #228 (line in Coconut source)
    width, height = layout.piece  #229 (line in Coconut source)
    across, down = layout.halves  #230 (line in Coconut source)
    unit = across * down + 2  #231 (line in Coconut source)
    size = -(-width // across) * unit  #232 (line in Coconut source)
    plain = _decompressed(contents, layout, size * -(-height // down))  #233 (line in Coconut source)

    def rows(at: int) -> T.List[bytes]:  #235 (line in Coconut source)
        part = plain[at:at + size].ljust(size, b"\0")  #236 (line in Coconut source)
        blue, red = [interleaved([part[across * down + i::unit],] * across)[:width] for i in (0, 1)]  #237 (line in Coconut source)
        return [  #238 (line in Coconut source)
            interleaved([interleaved((part[y * across + x::unit] for x in range(across)))[:width], blue, red])  #239 (line in Coconut source)
            for y in range(down)]  #240 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(rows, None, lambda: {"int": lambda: int, "T": lambda: T, "bytes": lambda: bytes})  #235 (line in Coconut source)


    return list(flatten(map(rows, range(0, len(plain), size))))[:height]  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shared_colors)  #227 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def _joined(layout: _Layout, pieces: T.List[T.List[T.Any]], samples: int) -> T.Any:  #246 (line in Coconut source)
    """All of the samples, from the rows of the strips or tiles."""  #247 (line in Coconut source)
    code, width = _code(layout), layout.width * samples  #248 (line in Coconut source)
    size = width * array(code).itemsize  #249 (line in Coconut source)
    across = -(-layout.width // layout.piece[0])  #250 (line in Coconut source)
    rows = [  #251 (line in Coconut source)
        b"".join(map(bytes, parts))[:size].ljust(size, b"\0")  #252 (line in Coconut source)
        for i in range(0, len(pieces), across)  #253 (line in Coconut source)
        for parts in zip(*pieces[i:i + across])  #254 (line in Coconut source)
        ][:layout.height]  #255 (line in Coconut source)
    whole = b"".join(rows).ljust(size * layout.height, b"\0")  #256 (line in Coconut source)
    if code == "B":  #257 (line in Coconut source)
        return whole  #257 (line in Coconut source)
    return _coconut_tail_call_of(array)(code, whole)  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #246 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def _all_samples(contents: bytes, layout: _Layout, entries: Entries) -> T.Any:  #260 (line in Coconut source)
    is_tiled = ExifTag.TagTileOffset in entries  #261 (line in Coconut source)
    starts = _numbers(entries.get(ExifTag.TagTileOffset if is_tiled else ExifTag.TagStripOffsets, ExifShorts([])))  #262 (line in Coconut source)
    sizes = _numbers(entries.get(ExifTag.TagTileByteCount if is_tiled else ExifTag.TagStripByteCounts, ExifShorts([])))  #263 (line in Coconut source)
    if not starts:  #264 (line in Coconut source)
        raise ImageError("Can't find the pixels")  #265 (line in Coconut source)
    tables = entries.get(_JPEG_TABLES)  #266 (line in Coconut source)
    samples = 1 if layout.is_apart else layout.samples  #267 (line in Coconut source)
    pieces = [  #268 (line in Coconut source)
        _rows_of(  #269 (line in Coconut source)
            contents[start:start + size] if size else contents[start:],  #270 (line in Coconut source)
            layout,  #271 (line in Coconut source)
            samples,  #272 (line in Coconut source)
            tables.contents if (isinstance)(tables, ExifUndefined) else b"")  #273 (line in Coconut source)
        for start, size in zip_longest(starts, sizes[:len(starts)], fillvalue=0)]  #275 (line in Coconut source)
    if not layout.is_apart:  #277 (line in Coconut source)
        return _coconut_tail_call_of(_joined)(layout, pieces, samples)  #278 (line in Coconut source)
    each = len(pieces) // layout.samples  #279 (line in Coconut source)
    return _coconut_tail_call_of(_woven)(_code(layout), [_joined(layout, pieces[i * each:][:each], 1) for i in range(layout.samples)])  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_samples)  #260 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def _woven(code: str, planes: T.List[T.Any]) -> T.Any:  #283 (line in Coconut source)
    if code == "B":  #284 (line in Coconut source)
        return _coconut_tail_call_of(interleaved)(planes)  #284 (line in Coconut source)
    return _coconut_tail_call_of(array)(code, flatten(zip(*planes)))  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_woven)  #283 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def _full(layout: _Layout, numbers: T.Any) -> T.Any:  #288 (line in Coconut source)
    """Samples, whose largest number is as large as numbers of their type can be."""  #289 (line in Coconut source)
    code, top = _code(layout), (1 << layout.bits) - 1  #290 (line in Coconut source)
    if layout.is_float or layout.bits in (8, 16, 32):  #291 (line in Coconut source)
        return numbers  #292 (line in Coconut source)
    if code == "B":  #293 (line in Coconut source)
        return _coconut_tail_call_of(numbers.translate)(bytes((min(n, top) * 255 // top for n in range(256))))  #294 (line in Coconut source)
    most = 65535 if code == "H" else 0xFFFFFFFF  #295 (line in Coconut source)
    return _coconut_tail_call_of(array)(code, (n * most // top for n in numbers))  #296 (line in Coconut source)


# (the type of an image, for each kind of colors, how many components there are, and the type of their numbers)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_full)  #288 (line in Coconut source)


_TYPES: T.Mapping[(_coconut.typing.Tuple[int, int, str]), T.Any] = frozendict({  #300 (line in Coconut source)
    (_BLACK_IS_ZERO, 1, "B"): Pixel8,  #301 (line in Coconut source)
    (_BLACK_IS_ZERO, 1, "H"): Pixel16,  #302 (line in Coconut source)
    (_BLACK_IS_ZERO, 1, "I"): Pixel32,  #303 (line in Coconut source)
    (_BLACK_IS_ZERO, 1, "f"): PixelF,  #304 (line in Coconut source)
    (_BLACK_IS_ZERO, 2, "B"): PixelYA8,  #305 (line in Coconut source)
    (_BLACK_IS_ZERO, 2, "H"): PixelYA16,  #306 (line in Coconut source)
    (_RGB, 3, "B"): PixelRGB8,  #307 (line in Coconut source)
    (_RGB, 3, "H"): PixelRGB16,  #308 (line in Coconut source)
    (_RGB, 3, "f"): PixelRGBF,  #309 (line in Coconut source)
    (_RGB, 4, "B"): PixelRGBA8,  #310 (line in Coconut source)
    (_RGB, 4, "H"): PixelRGBA16,  #311 (line in Coconut source)
    (_CMYK, 4, "B"): PixelCMYK8,  #312 (line in Coconut source)
    (_CMYK, 4, "H"): PixelCMYK16,  #313 (line in Coconut source)
    (_YCBCR, 3, "B"): PixelYCbCr8})  #314 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #300 (line in Coconut source)


@_coconut_tco  #318 (line in Coconut source)
def _colored(layout: _Layout, entries: Entries, numbers: T.Any) -> PalettedImage:  #318 (line in Coconut source)
    width, height, code = layout.width, layout.height, _code(layout)  #319 (line in Coconut source)
    if layout.colors == _PALETTE:  #320 (line in Coconut source)
        table = _numbers(entries.get(ExifTag.TagColorMap, ExifShorts([])))  #321 (line in Coconut source)
        size = len(table) // 3  #322 (line in Coconut source)
        colors = array("H", flatten(zip(table[:size], table[size:2 * size], table[2 * size:])))  #323 (line in Coconut source)
        if code == "B" and size:  #324 (line in Coconut source)
            return _coconut_tail_call_of(IndexedImage)(Image(width, height, numbers, Pixel8), Image(size, 1, colors, PixelRGB16))  #325 (line in Coconut source)
        if any((n >= size for n in numbers)):  #326 (line in Coconut source)
            raise ImageError("Image contains indexes absent from the palette")  #327 (line in Coconut source)
        planes = [array("H", (colors[n * 3 + i] for n in numbers)) for i in range(3)]  #328 (line in Coconut source)
        return _coconut_tail_call_of(TrueColorImage)(Image(width, height, _woven("H", planes), PixelRGB16))  #329 (line in Coconut source)
    whole = _full(layout, numbers)  #330 (line in Coconut source)
    is_white_zero = layout.colors == _WHITE_IS_ZERO and code != "f"  #331 (line in Coconut source)
    top = (1 << 8 * array(code).itemsize) - 1  #332 (line in Coconut source)
    found = _numbers_in(code, (top - n for n in whole)) if is_white_zero else whole  #333 (line in Coconut source)
    kind = _BLACK_IS_ZERO if layout.colors == _WHITE_IS_ZERO else layout.colors  #334 (line in Coconut source)
    most = {_BLACK_IS_ZERO: 2, _RGB: 4, _CMYK: 4, _YCBCR: 3}.get(kind, 0)  #335 (line in Coconut source)
# (there can be more components than have a meaning, and numbers can have more bits than images do)
    kept = min(layout.samples, most if (kind, most, code) in _TYPES else most - 1)  #337 (line in Coconut source)
    fewer = found if kept == layout.samples else _woven(code, [found[i::layout.samples] for i in range(kept)])  #338 (line in Coconut source)
    if code == "I" and kept > 1:  #339 (line in Coconut source)
        return _coconut_tail_call_of(_colored_as)(kind, kept, "H", width, height, array("H", (n >> 16 for n in fewer)))  #340 (line in Coconut source)
    is_multiplied = (  #341 (line in Coconut source)
        kept in (2, 4) and kind != _CMYK and 1 in _numbers(entries.get(ExifTag.TagExtraSample, ExifShorts([]))))  #342 (line in Coconut source)
    return _coconut_tail_call_of(_colored_as)(kind, kept, code, width, height, _divided(code, fewer, kept) if is_multiplied else fewer)  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_colored)  #318 (line in Coconut source)


@_coconut_tco  #347 (line in Coconut source)
def _divided(code: str, numbers: T.Any, samples: int) -> T.Any:  #347 (line in Coconut source)
    """Components that aren't already multiplied by the alpha after them."""  #348 (line in Coconut source)
    top = 255 if code == "B" else 65535  #349 (line in Coconut source)
    *planes, alphas = (numbers[i::samples] for i in range(samples))  #350 (line in Coconut source)
    return _coconut_tail_call_of(_woven)(code, [  #351 (line in Coconut source)
        *(_numbers_in(code, (min(top, n * top // a) if a else n for n, a in zip(plane, alphas))) for plane in planes),  #352 (line in Coconut source)
        alphas])  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_divided)  #347 (line in Coconut source)


@_coconut_tco  #357 (line in Coconut source)
def _colored_as(kind: int, samples: int, code: str, width: int, height: int, numbers: T.Any) -> PalettedImage:  #357 (line in Coconut source)
    if (kind, samples, code) not in _TYPES:  #358 (line in Coconut source)
        raise ImageError(f"Unsupported color type in TIFF file: {kind}, with {samples} components")  #359 (line in Coconut source)
    return _coconut_tail_call_of(TrueColorImage)(Image(width, height, numbers, _TYPES[kind, samples, code]))  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_colored_as)  #357 (line in Coconut source)


def _decode(contents: bytes) -> (_coconut.typing.Tuple[PalettedImage, Metadatas]):  #363 (line in Coconut source)
    order, at = read_header(contents)  #364 (line in Coconut source)
    entries = read_directory(order, contents, at)  #365 (line in Coconut source)
    layout = _layout(order, entries)  #366 (line in Coconut source)
    metas = mappend(metadata_of(entries), basicMetadata(SourceTiff(), layout.width, layout.height))  #367 (line in Coconut source)
    return (_colored(layout, entries, _all_samples(contents, layout, entries)), metas)  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode)  #363 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def decodeTiff(contents: bytes) -> Either[str, Image[T.Any]]:  #371 (line in Coconut source)
    """
    decodeTiff :: ByteString -> Either String DynamicImage
    -- the first image
    """  #375 (line in Coconut source)
    return _coconut_tail_call_of(decodeTiffWithMetadata(contents).__fmap__)(_coconut.operator.itemgetter((0)))  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeTiff)  #371 (line in Coconut source)


@_coconut_tco  #379 (line in Coconut source)
def decodeTiffWithMetadata(contents: bytes) -> Either[str, (_coconut.typing.Tuple[Image[T.Any], Metadatas])]:  #379 (line in Coconut source)
    """
    decodeTiffWithMetadata :: ByteString -> Either String (DynamicImage, Metadatas)
    """  #382 (line in Coconut source)
    return _coconut_tail_call_of(decodeTiffWithPaletteAndMetadata(contents).__fmap__)(lambda found: (palettedToTrueColor(found[0]), found[1]))  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeTiffWithMetadata)  #379 (line in Coconut source)


@_coconut_tco  #386 (line in Coconut source)
def decodeTiffWithPaletteAndMetadata(contents: bytes) -> Either[str, (_coconut.typing.Tuple[PalettedImage, Metadatas])]:  #386 (line in Coconut source)
    """
    decodeTiffWithPaletteAndMetadata :: ByteString -> Either String (PalettedImage, Metadatas)
    """  #389 (line in Coconut source)
    return _coconut_tail_call_of(decoding)(_decode, contents)  #390 (line in Coconut source)


# Writing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeTiffWithPaletteAndMetadata)  #386 (line in Coconut source)


_WRITTEN: T.Mapping[T.Any, (_coconut.typing.Tuple[int, int, str])] = frozendict({tp: kind for kind, tp in _TYPES.items()})  #396 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #396 (line in Coconut source)


def encodeTiff(img: Image[T.Any]) -> bytes:  #399 (line in Coconut source)
    """
    encodeTiff :: TiffSaveable px => Image px -> ByteString
    -- of any pixels but PixelYCbCrK8s, not compressed
    """  #403 (line in Coconut source)
    if img.pixelType not in _WRITTEN:  #404 (line in Coconut source)
        raise TypeError(f"TIFF files can't have {img.pixelType.__name__}s (convertImage changes their type)")  #405 (line in Coconut source)
    kind, samples, code = _WRITTEN[img.pixelType]  #406 (line in Coconut source)
    contents = img.imageData if code == "B" else encoded_bytes(img.imageData, "little")  #407 (line in Coconut source)
    even = contents + bytes(len(contents) % 2)  #408 (line in Coconut source)
    entries: Entries = {  #409 (line in Coconut source)
        ExifTag.TagImageWidth: ExifLong(img.imageWidth),  #410 (line in Coconut source)
        ExifTag.TagImageLength: ExifLong(img.imageHeight),  #411 (line in Coconut source)
        ExifTag.TagBitsPerSample: ExifShorts([8 * array(code).itemsize,] * samples),  #412 (line in Coconut source)
        ExifTag.TagCompression: ExifShort(1),  #413 (line in Coconut source)
        ExifTag.TagPhotometricInterpretation: ExifShort(kind),  #414 (line in Coconut source)
        ExifTag.TagStripOffsets: ExifLong(8),  #415 (line in Coconut source)
        ExifTag.TagSamplesPerPixel: ExifShort(samples),  #416 (line in Coconut source)
        ExifTag.TagRowPerStrip: ExifLong(img.imageHeight),  #417 (line in Coconut source)
        ExifTag.TagStripByteCounts: ExifLong(len(contents)),  #418 (line in Coconut source)
        ExifTag.TagPlanarConfiguration: ExifShort(1),  #419 (line in Coconut source)
        ExifTag.TagSampleFormat: ExifShorts([3 if code == "f" else 1,] * samples),  #420 (line in Coconut source)
        **({ExifTag.TagExtraSample: ExifShort(2)} if samples == 2 or (kind, samples) == (_RGB, 4) else {}),  #421 (line in Coconut source)
        **({ExifTag.TagYCbCrSubsampling: ExifShorts([1, 1])} if kind == _YCBCR else {})}  #422 (line in Coconut source)
    at = 8 + len(even)  #424 (line in Coconut source)
    return b"".join([b"II\x2a\0", pack("<I", at), even, write_directory(entries, at)])  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeTiff)  #399 (line in Coconut source)


@_coconut_tco  #428 (line in Coconut source)
def writeTiff(path: str, img: Image[T.Any]) -> IO[Unit]:  #428 (line in Coconut source)
    """
    writeTiff :: TiffSaveable pixel => FilePath -> Image pixel -> IO ()
    """  #431 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, encodeTiff(img))  #432 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeTiff)  #428 (line in Coconut source)


__all__ = [  #435 (line in Coconut source)
    "decodeTiff",  #436 (line in Coconut source)
    "decodeTiffWithMetadata",  #437 (line in Coconut source)
    "decodeTiffWithPaletteAndMetadata",  #438 (line in Coconut source)
    "encodeTiff",  #439 (line in Coconut source)
    "writeTiff"]  #440 (line in Coconut source)
