#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x59538b4b

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/Codec/Picture/Png.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Picture.Png: PNG files.

    writePng("gradient.png", generateImage((x, y) => PixelRGB8(x, y, 0), 256, 256))
    decodePng(contents)  # Right(img), or Left(what's wrong)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #8 (line in Coconut source)
from array import array  #9 (line in Coconut source)
from zlib import crc32  #10 (line in Coconut source)

import prelude.Codec.Compression.Zlib as _Zlib  #12 (line in Coconut source)
from prelude.base.classes import mappend  #13 (line in Coconut source)
from prelude.base.classes import pure  #13 (line in Coconut source)
from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.base.types import either  #15 (line in Coconut source)
from prelude.base.types import Either  #15 (line in Coconut source)
from prelude.base.types import Left  #15 (line in Coconut source)
from prelude.base.types import Right  #15 (line in Coconut source)
from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.Codec.Picture.Internal import big_endian  #16 (line in Coconut source)
from prelude.Codec.Picture.Internal import decoding  #16 (line in Coconut source)
from prelude.Codec.Picture.Internal import encoded_bytes  #16 (line in Coconut source)
from prelude.Codec.Picture.Internal import ImageError  #16 (line in Coconut source)
from prelude.Codec.Picture.Internal import interleaved  #16 (line in Coconut source)
from prelude.Codec.Picture.Internal import row_size  #16 (line in Coconut source)
from prelude.Codec.Picture.Internal import take_bytes  #16 (line in Coconut source)
from prelude.Codec.Picture.Internal import unpacked  #16 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Author  #26 (line in Coconut source)
from prelude.Codec.Picture.Metadata import basicMetadata  #26 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Comment  #26 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Copyright  #26 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Description  #26 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Disclaimer  #26 (line in Coconut source)
from prelude.Codec.Picture.Metadata import dotPerInchToDotsPerMeter  #26 (line in Coconut source)
from prelude.Codec.Picture.Metadata import dotsPerMeterToDotPerInch  #26 (line in Coconut source)
from prelude.Codec.Picture.Metadata import DpiX  #26 (line in Coconut source)
from prelude.Codec.Picture.Metadata import DpiY  #26 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Gamma  #26 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Metadatas  #26 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Software  #26 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Source  #26 (line in Coconut source)
from prelude.Codec.Picture.Metadata import SourcePng  #26 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Title  #26 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Unknown  #26 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Warning_  #26 (line in Coconut source)
from prelude.Codec.Picture.Types import dropAlphaLayer  #46 (line in Coconut source)
from prelude.Codec.Picture.Types import Image  #46 (line in Coconut source)
from prelude.Codec.Picture.Types import IndexedImage  #46 (line in Coconut source)
from prelude.Codec.Picture.Types import palettedToTrueColor  #46 (line in Coconut source)
from prelude.Codec.Picture.Types import PalettedImage  #46 (line in Coconut source)
from prelude.Codec.Picture.Types import Pixel16  #46 (line in Coconut source)
from prelude.Codec.Picture.Types import Pixel8  #46 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGB16  #46 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGB8  #46 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGBA16  #46 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGBA8  #46 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelYA16  #46 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelYA8  #46 (line in Coconut source)
from prelude.Codec.Picture.Types import TrueColorImage  #46 (line in Coconut source)
from prelude.Data.ByteString import writeFile  #62 (line in Coconut source)

_SIGNATURE = b"\x89PNG\r\n\x1a\n"  #64 (line in Coconut source)

# (PNG's number for each kind of image, with how many components and which types of pixel it has)
_KINDS: T.Mapping[int, (_coconut.typing.Tuple[int, T.Mapping[int, T.Any]])] = frozendict({  #67 (line in Coconut source)
    0: (1, {1: Pixel8, 2: Pixel8, 4: Pixel8, 8: Pixel8, 16: Pixel16}),  #68 (line in Coconut source)
    2: (3, {8: PixelRGB8, 16: PixelRGB16}),  #69 (line in Coconut source)
    3: (1, {1: Pixel8, 2: Pixel8, 4: Pixel8, 8: Pixel8}),  #70 (line in Coconut source)
    4: (2, {8: PixelYA8, 16: PixelYA16}),  #71 (line in Coconut source)
    6: (4, {8: PixelRGBA8, 16: PixelRGBA16})})  #72 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)
_KIND_OF: T.Mapping[T.Any, (_coconut.typing.Tuple[int, int])] = frozendict({  #74 (line in Coconut source)
    tp: (kind, depth) for kind, (_, types) in _KINDS.items() if kind != 3 for depth, tp in types.items() if depth >= 8})  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)


# Reading:


if TYPE_CHECKING:  #82 (line in Coconut source)
    _Chunk = _coconut.TypeAliasType("_Chunk", '(_coconut.typing.Tuple[bytes, bytes])')  # type: _coconut.typing.TypeAlias  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    _Chunk = _coconut_type_alias('_Chunk', '(_coconut.typing.Tuple[bytes, bytes])', _coconut.globals())  #82 (line in Coconut source)



def _chunks(contents: bytes) -> T.List[_Chunk]:  #85 (line in Coconut source)
    """Each chunk's name and contents."""  #86 (line in Coconut source)
    if contents[:8] != _SIGNATURE:  #87 (line in Coconut source)
        raise ImageError("Invalid PNG file, signature broken")  #88 (line in Coconut source)

    def next_chunk(at: _coconut.typing.Optional[int]) -> _coconut.typing.Optional[(_coconut.typing.Tuple[_Chunk, _coconut.typing.Optional[int]])]:  #90 (line in Coconut source)
        if at is None or at >= len(contents):  #91 (line in Coconut source)
            return None  #92 (line in Coconut source)
        size = big_endian(take_bytes(contents, at, 4))  #93 (line in Coconut source)
        name, inside = take_bytes(contents, at + 4, 4), take_bytes(contents, at + 8, size)  #94 (line in Coconut source)
        if name != b"IDAT" and crc32(name + inside) != big_endian(take_bytes(contents, at + 8 + size, 4)):  #95 (line in Coconut source)
            raise ImageError(f"Invalid CRC in the chunk {name.decode('latin-1')}")  #96 (line in Coconut source)
        return ((name, inside), None if name == b"IEND" else at + 12 + size)  #97 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_chunk, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "_Chunk": lambda: _Chunk})  #90 (line in Coconut source)


    return list(unfold(next_chunk, 8))  #99 (line in Coconut source)


# each pass of an interlaced image: the first column and row, and how far apart they are
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chunks)  #85 (line in Coconut source)


_ADAM7 = [(0, 0, 8, 8), (4, 0, 8, 8), (0, 4, 4, 8), (2, 0, 4, 4), (0, 2, 2, 4), (1, 0, 2, 2), (0, 1, 1, 2)]  #103 (line in Coconut source)


def _decode(contents: bytes) -> (_coconut.typing.Tuple[PalettedImage, Metadatas]):  #106 (line in Coconut source)
    chunks = _chunks(contents)  #107 (line in Coconut source)
    if not chunks or chunks[0][0] != b"IHDR" or len(chunks[0][1]) != 13:  #108 (line in Coconut source)
        raise ImageError("Invalid PNG file, no header")  #109 (line in Coconut source)
    header = chunks[0][1]  #110 (line in Coconut source)
    width, height = big_endian(header[:4]), big_endian(header[4:8])  #111 (line in Coconut source)
    depth, kind, _, _, interlaced = header[8:]  #112 (line in Coconut source)
    if kind not in _KINDS or depth not in _KINDS[kind][1]:  #113 (line in Coconut source)
        raise ImageError(f"Invalid PNG file, bit depth {depth} for color type {kind}")  #114 (line in Coconut source)
    if width == 0 or height == 0:  #115 (line in Coconut source)
        raise ImageError("Invalid PNG file, no pixels")  #116 (line in Coconut source)
    named = collectby(_coconut.operator.itemgetter((0)), chunks, value_func=_coconut.operator.itemgetter((1)))  #117 (line in Coconut source)
    squeezed = b"".join(named.get(b"IDAT", []))  #118 (line in Coconut source)
    if len(squeezed) <= 6:  #119 (line in Coconut source)
        raise ImageError("Invalid data size")  #120 (line in Coconut source)
    data_ = _Zlib.decompress(squeezed)  #121 (line in Coconut source)
    components, types = _KINDS[kind]  #122 (line in Coconut source)
    plain = (_interlaced if interlaced else _unfiltered)(data_, width, height, components, depth)  #123 (line in Coconut source)
    img = Image(width, height, _shorts(plain) if depth == 16 else plain, types[depth])  #124 (line in Coconut source)
    metas = mappend(basicMetadata(SourcePng(), width, height), _metadata_of(named))  #125 (line in Coconut source)
    if kind == 0 and depth < 8:  #126 (line in Coconut source)
        levels = (1 << depth) - 1  #127 (line in Coconut source)
        greys = [n * (255 // levels) for n in range(levels + 1)]  #128 (line in Coconut source)
        return (IndexedImage(img, Image(len(greys), 1, bytes((g for g in greys for _ in range(3))), PixelRGB8)), metas)  #129 (line in Coconut source)
    if kind != 3:  #130 (line in Coconut source)
        return (TrueColorImage(img), metas)  #131 (line in Coconut source)
    if b"PLTE" not in named:  #132 (line in Coconut source)
        raise ImageError("no valid palette found")  #133 (line in Coconut source)
    return (IndexedImage(img, _palette(named[b"PLTE"][0], named.get(b"tRNS", []))), metas)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode)  #106 (line in Coconut source)


if TYPE_CHECKING:  #137 (line in Coconut source)
    @_coconut_tco  #137 (line in Coconut source)
    def _palette(colors: bytes, alphas: T.List[bytes]) -> Image[T.Any]:  #137 (line in Coconut source)
        """A palette, with its colors' alphas if there are any (those that aren't given are opaque)."""  #137 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #137 (line in Coconut source)
else:  #137 (line in Coconut source)
    @_coconut_tco  #137 (line in Coconut source)
    @_coconut_match_params('2 colors, alphas', {"colors": 'bytes', "alphas": 'T.List[bytes]', "return": 'Image[T.Any]'})  #138 (line in Coconut source)
    def _palette(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #137 (line in Coconut source)
        """A palette, with its colors' alphas if there are any (those that aren't given are opaque)."""  #137 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #137 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #137 (line in Coconut source)

        if TYPE_CHECKING:  #137 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #137 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #137 (line in Coconut source)
        if not _coconut_match_check_0:  #140 (line in Coconut source)
            if TYPE_CHECKING:  #140 (line in Coconut source)
                _coconut_match_set_name_colors = _coconut_sentinel  #140 (line in Coconut source)
                colors = _coconut_sentinel  #140 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("colors" not in _coconut_match_kwargs):  #140 (line in Coconut source)
                _coconut_match_set_name_colors = _coconut_match_args[0]  #140 (line in Coconut source)
                if not _coconut_match_kwargs:  #140 (line in Coconut source)
                    _coconut_match_check_0 = True  #140 (line in Coconut source)
            if _coconut_match_check_0:  #140 (line in Coconut source)
                colors = _coconut_match_set_name_colors  #140 (line in Coconut source)
                if not colors or len(colors) % 3:  #140 (line in Coconut source)

                    raise ImageError("Invalid palette size")  #141 (line in Coconut source)
                else:  #140 (line in Coconut source)
                    _coconut_match_check_0 = False  #140 (line in Coconut source)

        if not _coconut_match_check_0:  #142 (line in Coconut source)
            if TYPE_CHECKING:  #142 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #142 (line in Coconut source)
                _coconut_match_set_name_colors = _coconut_sentinel  #142 (line in Coconut source)
                _coconut_match_set_name_alpha = _coconut_sentinel  #142 (line in Coconut source)
                colors = _coconut_sentinel  #142 (line in Coconut source)
                alpha = _coconut_sentinel  #142 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("colors" not in _coconut_match_kwargs):  #142 (line in Coconut source)
                _coconut_match_set_name_colors = _coconut_match_args[0]  #142 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #142 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 1):  #142 (line in Coconut source)
                    _coconut_match_set_name_alpha = _coconut_match_temp_0[0]  #142 (line in Coconut source)
                    if not _coconut_match_kwargs:  #142 (line in Coconut source)
                        _coconut_match_check_0 = True  #142 (line in Coconut source)
            if _coconut_match_check_0:  #142 (line in Coconut source)
                colors = _coconut_match_set_name_colors  #142 (line in Coconut source)
                alpha = _coconut_match_set_name_alpha  #142 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #142 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _palette:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #142 (line in Coconut source)

                return _coconut_tail_call_of(Image)(  #142 (line in Coconut source)
                    len(colors) // 3,  #143 (line in Coconut source)
                    1,  #144 (line in Coconut source)
                    interleaved([colors[::3], colors[1::3], colors[2::3], alpha.ljust(len(colors) // 3, b"\xff")]),  #145 (line in Coconut source)
                    PixelRGBA8)  #146 (line in Coconut source)

        if not _coconut_match_check_0:  #148 (line in Coconut source)
            if TYPE_CHECKING:  #148 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #148 (line in Coconut source)
                _coconut_match_set_name_colors = _coconut_sentinel  #148 (line in Coconut source)
                colors = _coconut_sentinel  #148 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("colors" not in _coconut_match_kwargs):  #148 (line in Coconut source)
                _coconut_match_set_name_colors = _coconut_match_args[0]  #148 (line in Coconut source)
                if not _coconut_match_kwargs:  #148 (line in Coconut source)
                    _coconut_match_check_0 = True  #148 (line in Coconut source)
            if _coconut_match_check_0:  #148 (line in Coconut source)
                colors = _coconut_match_set_name_colors  #148 (line in Coconut source)

                return _coconut_tail_call_of(Image)(len(colors) // 3, 1, colors, PixelRGB8)  #148 (line in Coconut source)



        if _coconut_match_check_0 is False:  #137 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _palette:', _coconut_match_args, _coconut_match_kwargs)  #137 (line in Coconut source)




@_coconut_tco  #151 (line in Coconut source)
def _shorts(contents: bytes) -> array[int]:  #151 (line in Coconut source)
    """Big-endian 16-bit numbers."""  #152 (line in Coconut source)
    return _coconut_tail_call_of(array)("H", map(lambda high, low: high << 8 | low, contents[::2], contents[1::2]))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shorts)  #151 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def _unfiltered(contents: bytes, width: int, height: int, components: int, depth: int) -> bytes:  #156 (line in Coconut source)
    """The components of an image (with one per byte, or two bytes each if depth is 16)."""  #157 (line in Coconut source)
    return _coconut_tail_call_of((b"".join))(  #158 (line in Coconut source)
        (map)(_coconut_complex_partial(_split, {1: width * components, 2: depth}, 3, ()),  #160 (line in Coconut source)
        _rows(contents, width, height, components, depth)))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unfiltered)  #156 (line in Coconut source)


def _rows(contents: bytes, width: int, height: int, components: int, depth: int) -> _coconut.typing.Iterable[bytes]:  #165 (line in Coconut source)
    """The rows of an image, without the filters that they were changed with to be easier to compress."""  #166 (line in Coconut source)
    size = row_size(width, components * depth)  #167 (line in Coconut source)
    step = max(1, components * depth // 8)  #168 (line in Coconut source)
    lines = [contents[i:i + size + 1] for i in range(0, (size + 1) * height, size + 1)]  #169 (line in Coconut source)
    if len(lines[-1]) != size + 1:  #170 (line in Coconut source)
        raise ImageError("Not enough data for the image")  #171 (line in Coconut source)
    return _coconut_iter_getitem(scan(lambda above, line: _row(line[0], line[1:], above, step), lines, bytes(size)), _coconut.slice(1, None))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rows)  #165 (line in Coconut source)


if TYPE_CHECKING:  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    def _row(filter_: int, line: bytes, above: bytes, step: int) -> bytes:  #175 (line in Coconut source)
        """A row, from what's left after its filter, and the row above it."""  #175 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #175 (line in Coconut source)
else:  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    @_coconut_match_params('1 filter_, line, above, step', {"filter_": 'int', "line": 'bytes', "above": 'bytes', "step": 'int', "return": 'bytes'})  #176 (line in Coconut source)
    def _row(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #175 (line in Coconut source)
        """A row, from what's left after its filter, and the row above it."""  #175 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #175 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #175 (line in Coconut source)

        if TYPE_CHECKING:  #175 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #175 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #175 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #175 (line in Coconut source)
        if not _coconut_match_check_1:  #178 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #178 (line in Coconut source)
            if TYPE_CHECKING:  #178 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_sentinel  #178 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_sentinel  #178 (line in Coconut source)
                line = _coconut_sentinel  #178 (line in Coconut source)
                step = _coconut_sentinel  #178 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("line" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("step" in _coconut_match_kwargs)):  #178 (line in Coconut source)
                if _coconut_match_args[0] == 1:  #178 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_match_args[1]  #178 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("step")  #178 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_match_temp_1  #178 (line in Coconut source)
                    if not _coconut_match_kwargs:  #178 (line in Coconut source)
                        _coconut_match_check_1 = True  #178 (line in Coconut source)
            if _coconut_match_check_1:  #178 (line in Coconut source)
                line = _coconut_match_set_name_line  #178 (line in Coconut source)
                step = _coconut_match_set_name_step  #178 (line in Coconut source)

                return _coconut_tail_call_of(_by_component)(step, lambda i: _scanned(lambda left, x: (left + x) & 255, line[i::step]))  #178 (line in Coconut source)

        if not _coconut_match_check_1:  #179 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #179 (line in Coconut source)
            if TYPE_CHECKING:  #179 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #179 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_sentinel  #179 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_sentinel  #179 (line in Coconut source)
                line = _coconut_sentinel  #179 (line in Coconut source)
                above = _coconut_sentinel  #179 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("line" not in _coconut_match_kwargs) and ("above" not in _coconut_match_kwargs):  #179 (line in Coconut source)
                if _coconut_match_args[0] == 2:  #179 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_match_args[1]  #179 (line in Coconut source)
                    _coconut_match_set_name_above = _coconut_match_args[2]  #179 (line in Coconut source)
                    if not _coconut_match_kwargs:  #179 (line in Coconut source)
                        _coconut_match_check_1 = True  #179 (line in Coconut source)
            if _coconut_match_check_1:  #179 (line in Coconut source)
                line = _coconut_match_set_name_line  #179 (line in Coconut source)
                above = _coconut_match_set_name_above  #179 (line in Coconut source)

                return bytes([(x + up) & 255 for x, up in zip(line, above)])  #179 (line in Coconut source)

        if not _coconut_match_check_1:  #180 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #180 (line in Coconut source)
            if TYPE_CHECKING:  #180 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #180 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_sentinel  #180 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_sentinel  #180 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_sentinel  #180 (line in Coconut source)
                line = _coconut_sentinel  #180 (line in Coconut source)
                above = _coconut_sentinel  #180 (line in Coconut source)
                step = _coconut_sentinel  #180 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("line" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("above" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("step" in _coconut_match_kwargs)):  #180 (line in Coconut source)
                if _coconut_match_args[0] == 3:  #180 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("line")  #180 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("above")  #180 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("step")  #180 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_match_temp_2  #180 (line in Coconut source)
                    _coconut_match_set_name_above = _coconut_match_temp_3  #180 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_match_temp_4  #180 (line in Coconut source)
                    if not _coconut_match_kwargs:  #180 (line in Coconut source)
                        _coconut_match_check_1 = True  #180 (line in Coconut source)
            if _coconut_match_check_1:  #180 (line in Coconut source)
                line = _coconut_match_set_name_line  #180 (line in Coconut source)
                above = _coconut_match_set_name_above  #180 (line in Coconut source)
                step = _coconut_match_set_name_step  #180 (line in Coconut source)

                return _coconut_tail_call_of(_by_component)(step, lambda i: _scanned(_average, zip(line[i::step], above[i::step])))  #181 (line in Coconut source)

        if not _coconut_match_check_1:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #182 (line in Coconut source)
            if TYPE_CHECKING:  #182 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #182 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_sentinel  #182 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_sentinel  #182 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_sentinel  #182 (line in Coconut source)
                line = _coconut_sentinel  #182 (line in Coconut source)
                above = _coconut_sentinel  #182 (line in Coconut source)
                step = _coconut_sentinel  #182 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("line" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("above" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("step" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                if _coconut_match_args[0] == 4:  #182 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("line")  #182 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("above")  #182 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("step")  #182 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_match_temp_5  #182 (line in Coconut source)
                    _coconut_match_set_name_above = _coconut_match_temp_6  #182 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_match_temp_7  #182 (line in Coconut source)
                    if not _coconut_match_kwargs:  #182 (line in Coconut source)
                        _coconut_match_check_1 = True  #182 (line in Coconut source)
            if _coconut_match_check_1:  #182 (line in Coconut source)
                line = _coconut_match_set_name_line  #182 (line in Coconut source)
                above = _coconut_match_set_name_above  #182 (line in Coconut source)
                step = _coconut_match_set_name_step  #182 (line in Coconut source)

                return _coconut_tail_call_of(_by_component)(  #182 (line in Coconut source)
                    step, lambda i: _scanned(_paeth, zip(line[i::step], above[i::step], b"\0" + above[i::step])))  #183 (line in Coconut source)

        if not _coconut_match_check_1:  #185 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #185 (line in Coconut source)
            if TYPE_CHECKING:  #185 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #185 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_sentinel  #185 (line in Coconut source)
                line = _coconut_sentinel  #185 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("line" not in _coconut_match_kwargs):  #185 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_match_args[1]  #185 (line in Coconut source)
                if not _coconut_match_kwargs:  #185 (line in Coconut source)
                    _coconut_match_check_1 = True  #185 (line in Coconut source)
            if _coconut_match_check_1:  #185 (line in Coconut source)
                line = _coconut_match_set_name_line  #185 (line in Coconut source)

                return line  #185 (line in Coconut source)



        if _coconut_match_check_1 is False:  #175 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _row:', _coconut_match_args, _coconut_match_kwargs)  #175 (line in Coconut source)




@_coconut_tco  #188 (line in Coconut source)
def _by_component(step: int, plane: _coconut.typing.Callable[[int], bytes]) -> bytes:  #188 (line in Coconut source)
    """A row from its planes, each of which has every step-th byte."""  #189 (line in Coconut source)
    if step == 1:  #190 (line in Coconut source)
        return _coconut_tail_call_of(plane)(0)  #190 (line in Coconut source)
    return _coconut_tail_call_of(interleaved)(map(plane, range(step)))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_component)  #188 (line in Coconut source)


def _scanned(func: _coconut.typing.Callable[[int, T.Any], int], xs: _coconut.typing.Iterable[T.Any]) -> bytes:  #193 (line in Coconut source)
    return bytes(_coconut_iter_getitem(scan(func, xs, 0), _coconut.slice(1, None)))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scanned)  #193 (line in Coconut source)


@_coconut_match_params('2 left, _coconut_match_arg_1')  #196 (line in Coconut source)
def _average(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #196 (line in Coconut source)
    _coconut_match_check_2 = False  #196 (line in Coconut source)
    if TYPE_CHECKING:  #196 (line in Coconut source)
        _coconut_match_set_name_left = _coconut_sentinel  #196 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #196 (line in Coconut source)
        _coconut_match_set_name_up = _coconut_sentinel  #196 (line in Coconut source)
        left = _coconut_sentinel  #196 (line in Coconut source)
        x = _coconut_sentinel  #196 (line in Coconut source)
        up = _coconut_sentinel  #196 (line in Coconut source)
    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #196 (line in Coconut source)

    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #196 (line in Coconut source)
    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("left" not in _coconut_match_kwargs):  #196 (line in Coconut source)
        _coconut_match_set_name_left = _coconut_match_args[0]  #196 (line in Coconut source)
        _coconut_match_temp_8 = _coconut_match_args[1]  #196 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 2):  #196 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_8[0]  #196 (line in Coconut source)
            _coconut_match_set_name_up = _coconut_match_temp_8[1]  #196 (line in Coconut source)
            if not _coconut_match_kwargs:  #196 (line in Coconut source)
                _coconut_match_check_2 = True  #196 (line in Coconut source)
    if _coconut_match_check_2:  #196 (line in Coconut source)
        left = _coconut_match_set_name_left  #196 (line in Coconut source)
        x = _coconut_match_set_name_x  #196 (line in Coconut source)
        up = _coconut_match_set_name_up  #196 (line in Coconut source)
    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #196 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def _average(left, (x, up)) = (x + (left + up) // 2) & 255\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #196 (line in Coconut source)
    if _coconut_match_check_2 is False:  #196 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _average(left, (x, up)) = (x + (left + up) // 2) & 255', _coconut_match_args, _coconut_match_kwargs)  #196 (line in Coconut source)

    return (x + (left + up) // 2) & 255  #196 (line in Coconut source)


if TYPE_CHECKING:  #196 (line in Coconut source)
    @_coconut_match_signature(_average)  # type: ignore  #196 (line in Coconut source)
    def _average(left: _coconut.typing.Any, _coconut_match_arg_1: _coconut.typing.Any, /): ...  #196 (line in Coconut source)


@_coconut_match_params('2 left, _coconut_match_arg_1')  #199 (line in Coconut source)
def _paeth(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #199 (line in Coconut source)
    """x plus whichever neighbor is nearest to left + up - corner."""  #200 (line in Coconut source)
    _coconut_match_check_3 = False  #199 (line in Coconut source)
    if TYPE_CHECKING:  #199 (line in Coconut source)
        _coconut_match_set_name_left = _coconut_sentinel  #199 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #199 (line in Coconut source)
        _coconut_match_set_name_up = _coconut_sentinel  #199 (line in Coconut source)
        _coconut_match_set_name_corner = _coconut_sentinel  #199 (line in Coconut source)
        left = _coconut_sentinel  #199 (line in Coconut source)
        x = _coconut_sentinel  #199 (line in Coconut source)
        up = _coconut_sentinel  #199 (line in Coconut source)
        corner = _coconut_sentinel  #199 (line in Coconut source)
    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #199 (line in Coconut source)

    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #199 (line in Coconut source)
    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("left" not in _coconut_match_kwargs):  #199 (line in Coconut source)
        _coconut_match_set_name_left = _coconut_match_args[0]  #199 (line in Coconut source)
        _coconut_match_temp_9 = _coconut_match_args[1]  #199 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 3):  #199 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_9[0]  #199 (line in Coconut source)
            _coconut_match_set_name_up = _coconut_match_temp_9[1]  #199 (line in Coconut source)
            _coconut_match_set_name_corner = _coconut_match_temp_9[2]  #199 (line in Coconut source)
            if not _coconut_match_kwargs:  #199 (line in Coconut source)
                _coconut_match_check_3 = True  #199 (line in Coconut source)
    if _coconut_match_check_3:  #199 (line in Coconut source)
        left = _coconut_match_set_name_left  #199 (line in Coconut source)
        x = _coconut_match_set_name_x  #199 (line in Coconut source)
        up = _coconut_match_set_name_up  #199 (line in Coconut source)
        corner = _coconut_match_set_name_corner  #199 (line in Coconut source)
    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #199 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def _paeth(left, (x, up, corner)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #199 (line in Coconut source)
    if _coconut_match_check_3 is False:  #199 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _paeth(left, (x, up, corner)):', _coconut_match_args, _coconut_match_kwargs)  #199 (line in Coconut source)


    from_left, from_up = abs(up - corner), abs(left - corner)  #201 (line in Coconut source)
    from_corner = abs(left + up - 2 * corner)  #202 (line in Coconut source)
    nearest = (  #203 (line in Coconut source)
        left if from_left <= from_up and from_left <= from_corner  #204 (line in Coconut source)
        else up if from_up <= from_corner  #205 (line in Coconut source)
        else corner)  #206 (line in Coconut source)
    return (x + nearest) & 255  #208 (line in Coconut source)


if TYPE_CHECKING:  #199 (line in Coconut source)
    @_coconut_match_signature(_paeth)  # type: ignore  #199 (line in Coconut source)
    def _paeth(left: _coconut.typing.Any, _coconut_match_arg_1: _coconut.typing.Any, /): ...  #199 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def _split(line: bytes, size: int, depth: int) -> bytes:  #211 (line in Coconut source)
    if depth == 16:  #211 (line in Coconut source)
        return line  #211 (line in Coconut source)
    return _coconut_tail_call_of(unpacked)(line, size, depth)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split)  #211 (line in Coconut source)


def _interlaced(contents: bytes, width: int, height: int, components: int, depth: int) -> bytes:  #214 (line in Coconut source)
    """_unfiltered, for an image that's in seven passes, which are each an image of some of the pixels."""  #215 (line in Coconut source)
    size = components * max(1, depth // 8)  #216 (line in Coconut source)
    whole = bytearray(width * height * size)  #217 (line in Coconut source)

    @_coconut_match_params('2 at, _coconut_match_arg_1')  #219 (line in Coconut source)
    def passed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #219 (line in Coconut source)
        _coconut_match_check_4 = False  #219 (line in Coconut source)
        if TYPE_CHECKING:  #219 (line in Coconut source)
            _coconut_match_set_name_at = _coconut_sentinel  #219 (line in Coconut source)
            _coconut_match_set_name_left = _coconut_sentinel  #219 (line in Coconut source)
            _coconut_match_set_name_top = _coconut_sentinel  #219 (line in Coconut source)
            _coconut_match_set_name_across = _coconut_sentinel  #219 (line in Coconut source)
            _coconut_match_set_name_down = _coconut_sentinel  #219 (line in Coconut source)
            at = _coconut_sentinel  #219 (line in Coconut source)
            left = _coconut_sentinel  #219 (line in Coconut source)
            top = _coconut_sentinel  #219 (line in Coconut source)
            across = _coconut_sentinel  #219 (line in Coconut source)
            down = _coconut_sentinel  #219 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #219 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #219 (line in Coconut source)
        if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("at" not in _coconut_match_kwargs):  #219 (line in Coconut source)
            _coconut_match_set_name_at = _coconut_match_args[0]  #219 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_args[1]  #219 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 4):  #219 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_temp_10[0]  #219 (line in Coconut source)
                _coconut_match_set_name_top = _coconut_match_temp_10[1]  #219 (line in Coconut source)
                _coconut_match_set_name_across = _coconut_match_temp_10[2]  #219 (line in Coconut source)
                _coconut_match_set_name_down = _coconut_match_temp_10[3]  #219 (line in Coconut source)
                if not _coconut_match_kwargs:  #219 (line in Coconut source)
                    _coconut_match_check_4 = True  #219 (line in Coconut source)
        if _coconut_match_check_4:  #219 (line in Coconut source)
            at = _coconut_match_set_name_at  #219 (line in Coconut source)
            left = _coconut_match_set_name_left  #219 (line in Coconut source)
            top = _coconut_match_set_name_top  #219 (line in Coconut source)
            across = _coconut_match_set_name_across  #219 (line in Coconut source)
            down = _coconut_match_set_name_down  #219 (line in Coconut source)
        if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #219 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def passed(at, (left, top, across, down)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #219 (line in Coconut source)
        if _coconut_match_check_4 is False:  #219 (line in Coconut source)
            raise _coconut_FunctionMatchError('def passed(at, (left, top, across, down)):', _coconut_match_args, _coconut_match_kwargs)  #219 (line in Coconut source)

        columns, rows = -((left - width) // across), -((top - height) // down)  #220 (line in Coconut source)
        if columns <= 0 or rows <= 0:  #221 (line in Coconut source)
            return at  #222 (line in Coconut source)
        lines = (map)(_coconut_complex_partial(_split, {1: columns * components, 2: depth}, 3, ()), _rows(contents[at:], columns, rows, components, depth))  #223 (line in Coconut source)
        consume(  #224 (line in Coconut source)
            (fill(((top + i * down) * width + left) * size, across, line) for i, line in enumerate(lines)))  #225 (line in Coconut source)
        return at + (row_size(columns, components * depth) + 1) * rows  #227 (line in Coconut source)

    if TYPE_CHECKING:  #219 (line in Coconut source)
        @_coconut_match_signature(passed)  # type: ignore  #219 (line in Coconut source)
        def passed(at: _coconut.typing.Any, _coconut_match_arg_1: _coconut.typing.Any, /): ...  #219 (line in Coconut source)


    def fill(start: int, across: int, line: bytes) -> None:  #229 (line in Coconut source)
        end = start + (len(line) // size - 1) * across * size + size  #230 (line in Coconut source)
        consume((whole.__setitem__(slice(start + i, end, across * size), line[i::size]) for i in range(size)))  #231 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(fill, None, lambda: {"int": lambda: int, "bytes": lambda: bytes})  #229 (line in Coconut source)


    reduce(passed, _ADAM7, 0)  #233 (line in Coconut source)
    return bytes(whole)  #234 (line in Coconut source)


# Metadata:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interlaced)  #214 (line in Coconut source)


_TEXTS: T.Mapping[str, T.Any] = frozendict({  #240 (line in Coconut source)
    "Title": Title(),  #241 (line in Coconut source)
    "Author": Author(),  #242 (line in Coconut source)
    "Description": Description(),  #243 (line in Coconut source)
    "Copyright": Copyright(),  #244 (line in Coconut source)
    "Software": Software(),  #245 (line in Coconut source)
    "Disclaimer": Disclaimer(),  #246 (line in Coconut source)
    "Warning": Warning_(),  #247 (line in Coconut source)
    "Source": Source(),  #248 (line in Coconut source)
    "Comment": Comment()})  #249 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #240 (line in Coconut source)


def _metadata_of(named: T.Mapping[bytes, T.List[bytes]]) -> Metadatas:  #253 (line in Coconut source)
    return reduce(  #254 (line in Coconut source)
        mappend, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in  #255 (line in Coconut source)
        (lambda: ([_physical(x) for x in named.get(b"pHYs", [])[:1]]),  #256 (line in Coconut source)
        lambda: (Metadatas({Gamma(): big_endian(x[:4]) / 100000}) for x in named.get(b"gAMA", [])[:1]),  #257 (line in Coconut source)
        lambda: (_text(x, False) for x in named.get(b"tEXt", [])),  #258 (line in Coconut source)
        lambda: (_text(x, True) for x in named.get(b"zTXt", []))))),  #259 (line in Coconut source)
        Metadatas())  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_metadata_of)  #253 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def _physical(contents: bytes) -> Metadatas:  #264 (line in Coconut source)
    if len(contents) != 9:  #265 (line in Coconut source)
        return _coconut_tail_call_of(Metadatas)()  #266 (line in Coconut source)
    in_meters = contents[8] == 1  #267 (line in Coconut source)
    dpi = lambda start: dotsPerMeterToDotPerInch(big_endian(contents[start:start + 4])) if in_meters else 72  #268 (line in Coconut source)
    return _coconut_tail_call_of(Metadatas)({DpiX(): dpi(0), DpiY(): dpi(4)})  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_physical)  #264 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def _text(contents: bytes, squeezed: bool) -> Metadatas:  #272 (line in Coconut source)
    name, _, said = contents.partition(b"\0")  #273 (line in Coconut source)
    text = (_Zlib.decompress(said[1:]) if squeezed else said).decode("latin-1")  #274 (line in Coconut source)
    keyword = name.decode("latin-1")  #275 (line in Coconut source)
    return _coconut_tail_call_of(Metadatas)({_TEXTS.get(keyword, Unknown(keyword)): text})  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text)  #272 (line in Coconut source)


def _metadata_chunks(metas: Metadatas) -> T.List[bytes]:  #279 (line in Coconut source)
    dpis = [metas[key] for key in (DpiX(), DpiY()) if key in metas]  #280 (line in Coconut source)
    physical = b"".join((dotPerInchToDotsPerMeter(dpi).to_bytes(4, "big") for dpi in dpis)) + b"\x01"  #281 (line in Coconut source)
    names = {key: name for name, key in _TEXTS.items()}  #282 (line in Coconut source)
    return [  #283 (line in Coconut source)
        *([_chunk(b"pHYs", physical),] if len(dpis) == 2 else []),  #284 (line in Coconut source)
        *([_chunk(b"gAMA", round(metas[Gamma()] * 100000).to_bytes(4, "big")),] if Gamma() in metas else []), *(  #285 (line in Coconut source)
            _chunk(  #287 (line in Coconut source)
                b"tEXt",  #288 (line in Coconut source)
                (key.name if (isinstance)(key, Unknown) else names[key]).encode("latin-1") + b"\0" + value.encode(  #289 (line in Coconut source)
                    "latin-1", "replace"))  #290 (line in Coconut source)
            for key, value in metas.items()  #293 (line in Coconut source)
            if ((isinstance)(key, Unknown) or key in names) and (isinstance)(value, str))]  #294 (line in Coconut source)


# The interface:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_metadata_chunks)  #279 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def decodePng(contents: bytes) -> Either[str, Image[T.Any]]:  #302 (line in Coconut source)
    """
    decodePng :: ByteString -> Either String DynamicImage
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(decodePngWithMetadata(contents).__fmap__)(_coconut.operator.itemgetter((0)))  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodePng)  #302 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def decodePngWithMetadata(contents: bytes) -> Either[str, (_coconut.typing.Tuple[Image[T.Any], Metadatas])]:  #309 (line in Coconut source)
    """
    decodePngWithMetadata :: ByteString -> Either String (DynamicImage, Metadatas)
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of(decodePngWithPaletteAndMetadata(contents).__fmap__)(lambda found: (palettedToTrueColor(found[0]), found[1]))  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodePngWithMetadata)  #309 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def decodePngWithPaletteAndMetadata(contents: bytes) -> Either[str, (_coconut.typing.Tuple[PalettedImage, Metadatas])]:  #316 (line in Coconut source)
    """
    decodePngWithPaletteAndMetadata :: ByteString -> Either String (PalettedImage, Metadatas)
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(decoding)(_decode, contents)  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodePngWithPaletteAndMetadata)  #316 (line in Coconut source)


def _chunk(name: bytes, inside: bytes) -> bytes:  #323 (line in Coconut source)
    return len(inside).to_bytes(4, "big") + name + inside + crc32(name + inside).to_bytes(4, "big")  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chunk)  #323 (line in Coconut source)


def _encode(img: Image[T.Any], kind: int, depth: int, chunks: T.List[bytes]) -> bytes:  #327 (line in Coconut source)
    contents = img.imageData if depth == 8 else encoded_bytes(img.imageData, "big")  #328 (line in Coconut source)
    size = len(contents) // img.imageHeight if img.imageHeight else 0  #329 (line in Coconut source)
    lines = (b"\0" + contents[i:i + size] for i in range(0, len(contents), max(size, 1)))  #330 (line in Coconut source)
    header = img.imageWidth.to_bytes(4, "big") + img.imageHeight.to_bytes(4, "big") + bytes([depth, kind, 0, 0, 0])  #331 (line in Coconut source)
    return b"".join([  #332 (line in Coconut source)
        _SIGNATURE,  #333 (line in Coconut source)
        _chunk(b"IHDR", header),  #334 (line in Coconut source)
        *chunks,  #335 (line in Coconut source)
        _chunk(b"IDAT", _Zlib.compress(b"".join(lines))),  #336 (line in Coconut source)
        _chunk(b"IEND", b"")])  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encode)  #327 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def encodePng(img: Image[T.Any]) -> bytes:  #341 (line in Coconut source)
    """
    encodePng :: PngSavable a => Image a -> ByteString
    -- of any pixels with 8 or 16 bits that are grey or RGB, with or without
    --  an alpha (see imageToPng for any others)
    """  #346 (line in Coconut source)
    return _coconut_tail_call_of(encodePngWithMetadata)(Metadatas(), img)  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodePng)  #341 (line in Coconut source)


@_coconut_tco  #350 (line in Coconut source)
def encodePngWithMetadata(metas: Metadatas, img: Image[T.Any]) -> bytes:  #350 (line in Coconut source)
    """
    encodePngWithMetadata :: PngSavable a => Metadatas -> Image a -> ByteString
    """  #353 (line in Coconut source)
    if img.pixelType not in _KIND_OF:  #354 (line in Coconut source)
        raise TypeError(f"PNG files can't have {img.pixelType.__name__}s (convertImage changes their type)")  #355 (line in Coconut source)
    kind, depth = _KIND_OF[img.pixelType]  #356 (line in Coconut source)
    return _coconut_tail_call_of(_encode)(img, kind, depth, _metadata_chunks(metas))  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodePngWithMetadata)  #350 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def encodePalettedPng(palette: Image[T.Any], img: Image[T.Any]) -> Either[str, bytes]:  #360 (line in Coconut source)
    """
    encodePalettedPng :: PngPaletteSaveable a => Image a -> Image Pixel8 -> Either String ByteString
    -- the palette is an image of up to 256 PixelRGB8s or PixelRGBA8s, in a row
    """  #364 (line in Coconut source)
    return _coconut_tail_call_of(encodePalettedPngWithMetadata)(Metadatas(), palette, img)  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodePalettedPng)  #360 (line in Coconut source)


if TYPE_CHECKING:  #368 (line in Coconut source)
    @_coconut_tco  #368 (line in Coconut source)
    def encodePalettedPngWithMetadata(metas: Metadatas, palette: Image[T.Any], img: Image[T.Any]) -> Either[str, bytes]:  #368 (line in Coconut source)
        """
    encodePalettedPngWithMetadata
        :: PngPaletteSaveable a => Metadatas -> Image a -> Image Pixel8 -> Either String ByteString
    """  #368 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #368 (line in Coconut source)
else:  #368 (line in Coconut source)
    @_coconut_tco  #368 (line in Coconut source)
    @_coconut_match_params('0 metas, palette, img', {"metas": 'Metadatas', "palette": 'Image[T.Any]', "img": 'Image[T.Any]', "return": 'Either[str, bytes]'})  #372 (line in Coconut source)
    def encodePalettedPngWithMetadata(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #368 (line in Coconut source)
        """
    encodePalettedPngWithMetadata
        :: PngPaletteSaveable a => Metadatas -> Image a -> Image Pixel8 -> Either String ByteString
    """  #368 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #368 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #368 (line in Coconut source)

        if TYPE_CHECKING:  #368 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #368 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #368 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #368 (line in Coconut source)
        if not _coconut_match_check_5:  #374 (line in Coconut source)
            if TYPE_CHECKING:  #374 (line in Coconut source)
                _coconut_match_set_name_palette = _coconut_sentinel  #374 (line in Coconut source)
                palette = _coconut_sentinel  #374 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("palette" not in _coconut_match_kwargs):  #374 (line in Coconut source)
                _coconut_match_set_name_palette = _coconut_match_args[1]  #374 (line in Coconut source)
                if not _coconut_match_kwargs:  #374 (line in Coconut source)
                    _coconut_match_check_5 = True  #374 (line in Coconut source)
            if _coconut_match_check_5:  #374 (line in Coconut source)
                palette = _coconut_match_set_name_palette  #374 (line in Coconut source)
                if not 0 < palette.imageWidth <= 256 or palette.imageHeight != 1:  #374 (line in Coconut source)

                    return _coconut_tail_call_of(Left)("Invalid palette")  #374 (line in Coconut source)
                else:  #374 (line in Coconut source)
                    _coconut_match_check_5 = False  #374 (line in Coconut source)

        if not _coconut_match_check_5:  #375 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #375 (line in Coconut source)
            if TYPE_CHECKING:  #375 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #375 (line in Coconut source)
                _coconut_match_set_name_palette = _coconut_sentinel  #375 (line in Coconut source)
                _coconut_match_set_name_img = _coconut_sentinel  #375 (line in Coconut source)
                palette = _coconut_sentinel  #375 (line in Coconut source)
                img = _coconut_sentinel  #375 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("palette" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("img" in _coconut_match_kwargs)):  #375 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("palette")  #375 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("img")  #375 (line in Coconut source)
                _coconut_match_set_name_palette = _coconut_match_temp_11  #375 (line in Coconut source)
                _coconut_match_set_name_img = _coconut_match_temp_12  #375 (line in Coconut source)
                if not _coconut_match_kwargs:  #375 (line in Coconut source)
                    _coconut_match_check_5 = True  #375 (line in Coconut source)
            if _coconut_match_check_5:  #375 (line in Coconut source)
                palette = _coconut_match_set_name_palette  #375 (line in Coconut source)
                img = _coconut_match_set_name_img  #375 (line in Coconut source)
                if max(img.imageData, default=0) >= palette.imageWidth:  #375 (line in Coconut source)

                    return _coconut_tail_call_of(Left)("Image contains indexes absent from the palette")  #376 (line in Coconut source)
                else:  #375 (line in Coconut source)
                    _coconut_match_check_5 = False  #375 (line in Coconut source)

        if not _coconut_match_check_5:  #377 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #377 (line in Coconut source)
            if TYPE_CHECKING:  #377 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #377 (line in Coconut source)
                _coconut_match_set_name_metas = _coconut_sentinel  #377 (line in Coconut source)
                _coconut_match_set_name_palette = _coconut_sentinel  #377 (line in Coconut source)
                _coconut_match_set_name_img = _coconut_sentinel  #377 (line in Coconut source)
                metas = _coconut_sentinel  #377 (line in Coconut source)
                palette = _coconut_sentinel  #377 (line in Coconut source)
                img = _coconut_sentinel  #377 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("metas" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("palette" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("img" in _coconut_match_kwargs)):  #377 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("metas")  #377 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("palette")  #377 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("img")  #377 (line in Coconut source)
                _coconut_match_set_name_metas = _coconut_match_temp_13  #377 (line in Coconut source)
                _coconut_match_set_name_palette = _coconut_match_temp_14  #377 (line in Coconut source)
                _coconut_match_set_name_img = _coconut_match_temp_15  #377 (line in Coconut source)
                if not _coconut_match_kwargs:  #377 (line in Coconut source)
                    _coconut_match_check_5 = True  #377 (line in Coconut source)
            if _coconut_match_check_5:  #377 (line in Coconut source)
                metas = _coconut_match_set_name_metas  #377 (line in Coconut source)
                palette = _coconut_match_set_name_palette  #377 (line in Coconut source)
                img = _coconut_match_set_name_img  #377 (line in Coconut source)

                return _coconut_tail_call_of(Right)(_encode(img, 3, 8, [  #377 (line in Coconut source)
                    *_metadata_chunks(metas),  #378 (line in Coconut source)
                    _chunk(b"PLTE", dropAlphaLayer(palette).imageData),  #379 (line in Coconut source)
                    *([_chunk(b"tRNS", palette.imageData[3::4]),] if palette.pixelType is PixelRGBA8 else [])]))  #380 (line in Coconut source)



        if _coconut_match_check_5 is False:  #368 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def encodePalettedPngWithMetadata:', _coconut_match_args, _coconut_match_kwargs)  #368 (line in Coconut source)




@_coconut_tco  #384 (line in Coconut source)
def encodeDynamicPng(img: Image[T.Any]) -> Either[str, bytes]:  #384 (line in Coconut source)
    """
    encodeDynamicPng :: DynamicImage -> Either String ByteString
    """  #387 (line in Coconut source)
    if img.pixelType in _KIND_OF:  #388 (line in Coconut source)
        return _coconut_tail_call_of(Right)(encodePng(img))  #388 (line in Coconut source)
    return _coconut_tail_call_of(Left)("Unsupported image format for PNG export")  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeDynamicPng)  #384 (line in Coconut source)


@_coconut_tco  #391 (line in Coconut source)
def writePng(path: str, img: Image[T.Any]) -> IO[Unit]:  #391 (line in Coconut source)
    """
    writePng :: PngSavable pixel => FilePath -> Image pixel -> IO ()
    """  #394 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, encodePng(img))  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writePng)  #391 (line in Coconut source)


@_coconut_tco  #398 (line in Coconut source)
def writeDynamicPng(path: str, img: Image[T.Any]) -> IO[Either[str, bool]]:  #398 (line in Coconut source)
    """
    writeDynamicPng :: FilePath -> DynamicImage -> IO (Either String Bool)
    """  #401 (line in Coconut source)
    return _coconut_tail_call_of(either)(lambda e: pure(Left(e)), lambda contents: writeFile(path, contents).__fmap__(lambda _: Right(True)), encodeDynamicPng(img))  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeDynamicPng)  #398 (line in Coconut source)


__all__ = [  #405 (line in Coconut source)
    "decodePng",  #406 (line in Coconut source)
    "decodePngWithMetadata",  #407 (line in Coconut source)
    "decodePngWithPaletteAndMetadata",  #408 (line in Coconut source)
    "encodePng",  #409 (line in Coconut source)
    "encodePngWithMetadata",  #410 (line in Coconut source)
    "encodePalettedPng",  #411 (line in Coconut source)
    "encodePalettedPngWithMetadata",  #412 (line in Coconut source)
    "encodeDynamicPng",  #413 (line in Coconut source)
    "writePng",  #414 (line in Coconut source)
    "writeDynamicPng"]  #415 (line in Coconut source)
