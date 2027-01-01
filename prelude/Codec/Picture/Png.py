#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc23ea92e

# Compiled with Coconut version 3.4.0-post_dev141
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)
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
    tp: (kind, depth)  #75 (line in Coconut source)
    for kind, (_, types) in _KINDS.items()  #76 (line in Coconut source)
    if kind != 3  #77 (line in Coconut source)
    for depth, tp in types.items()  #78 (line in Coconut source)
    if depth >= 8})  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)


# Reading:


if TYPE_CHECKING:  #86 (line in Coconut source)
    _Chunk = _coconut.TypeAliasType("_Chunk", '(_coconut.typing.Tuple[bytes, bytes])')  # type: _coconut.typing.TypeAlias  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    _Chunk = _coconut_type_alias('_Chunk', '(_coconut.typing.Tuple[bytes, bytes])', _coconut.globals())  #86 (line in Coconut source)



def _chunks(contents: bytes) -> T.List[_Chunk]:  #89 (line in Coconut source)
    """Each chunk's name and contents."""  #90 (line in Coconut source)
    if contents[:8] != _SIGNATURE:  #91 (line in Coconut source)
        raise ImageError("Invalid PNG file, signature broken")  #92 (line in Coconut source)

    def next_chunk(at: _coconut.typing.Optional[int]) -> _coconut.typing.Optional[(_coconut.typing.Tuple[_Chunk, _coconut.typing.Optional[int]])]:  #94 (line in Coconut source)
        if at is None or at >= len(contents):  #95 (line in Coconut source)
            return None  #96 (line in Coconut source)
        size = big_endian(take_bytes(contents, at, 4))  #97 (line in Coconut source)
        name, inside = (  #98 (line in Coconut source)
            take_bytes(contents, at + 4, 4), take_bytes(contents, at + 8, size))  #99 (line in Coconut source)
        if name != b"IDAT" and crc32(name + inside) != big_endian(  #101 (line in Coconut source)
            take_bytes(contents, at + 8 + size, 4)):  #102 (line in Coconut source)
            raise ImageError(f"Invalid CRC in the chunk {name.decode('latin-1')}")  #104 (line in Coconut source)
        return ((name, inside), None if name == b"IEND" else at + 12 + size)  #105 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_chunk, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "_Chunk": lambda: _Chunk})  #94 (line in Coconut source)


    return list(unfold(next_chunk, 8))  #107 (line in Coconut source)


# each pass of an interlaced image: the first column and row, and how far apart they are
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chunks)  #89 (line in Coconut source)


_ADAM7 = [  #111 (line in Coconut source)
    (0, 0, 8, 8),  #112 (line in Coconut source)
    (4, 0, 8, 8),  #113 (line in Coconut source)
    (0, 4, 4, 8),  #114 (line in Coconut source)
    (2, 0, 4, 4),  #115 (line in Coconut source)
    (0, 2, 2, 4),  #116 (line in Coconut source)
    (1, 0, 2, 2),  #117 (line in Coconut source)
    (0, 1, 1, 2)]  #118 (line in Coconut source)


def _decode(contents: bytes) -> (_coconut.typing.Tuple[PalettedImage, Metadatas]):  #122 (line in Coconut source)
    chunks = _chunks(contents)  #123 (line in Coconut source)
    if not chunks or chunks[0][0] != b"IHDR" or len(chunks[0][1]) != 13:  #124 (line in Coconut source)
        raise ImageError("Invalid PNG file, no header")  #125 (line in Coconut source)
    header = chunks[0][1]  #126 (line in Coconut source)
    width, height = big_endian(header[:4]), big_endian(header[4:8])  #127 (line in Coconut source)
    depth, kind, _, _, interlaced = header[8:]  #128 (line in Coconut source)
    if kind not in _KINDS or depth not in _KINDS[kind][1]:  #129 (line in Coconut source)
        raise ImageError(f"Invalid PNG file, bit depth {depth} for color type {kind}")  #130 (line in Coconut source)
    if width == 0 or height == 0:  #131 (line in Coconut source)
        raise ImageError("Invalid PNG file, no pixels")  #132 (line in Coconut source)
    named = collectby(_coconut.operator.itemgetter((0)), chunks, value_func=_coconut.operator.itemgetter((1)))  #133 (line in Coconut source)
    squeezed = b"".join(named.get(b"IDAT", []))  #134 (line in Coconut source)
    if len(squeezed) <= 6:  #135 (line in Coconut source)
        raise ImageError("Invalid data size")  #136 (line in Coconut source)
    data_ = _Zlib.decompress(squeezed)  #137 (line in Coconut source)
    components, types = _KINDS[kind]  #138 (line in Coconut source)
    plain = (_interlaced if interlaced else _unfiltered)(  #139 (line in Coconut source)
        data_, width, height, components, depth)  #140 (line in Coconut source)
    img = Image(width, height, _shorts(plain) if depth == 16 else plain, types[depth])  #142 (line in Coconut source)
    metas = mappend(basicMetadata(SourcePng(), width, height), _metadata_of(named))  #143 (line in Coconut source)
    if kind == 0 and depth < 8:  #144 (line in Coconut source)
        levels = (1 << depth) - 1  #145 (line in Coconut source)
        greys = [n * (255 // levels) for n in range(levels + 1)]  #146 (line in Coconut source)
        return (  #147 (line in Coconut source)
            IndexedImage(  #148 (line in Coconut source)
                img,  #149 (line in Coconut source)
                Image(  #150 (line in Coconut source)
                    len(greys), 1, bytes((g for g in greys for _ in range(3))), PixelRGB8)),  #151 (line in Coconut source)
            metas)  #154 (line in Coconut source)
    if kind != 3:  #156 (line in Coconut source)
        return (TrueColorImage(img), metas)  #157 (line in Coconut source)
    if b"PLTE" not in named:  #158 (line in Coconut source)
        raise ImageError("no valid palette found")  #159 (line in Coconut source)
    return (  #160 (line in Coconut source)
        IndexedImage(img, _palette(named[b"PLTE"][0], named.get(b"tRNS", []))), metas)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode)  #122 (line in Coconut source)


if TYPE_CHECKING:  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    def _palette(colors: bytes, alphas: T.List[bytes]) -> Image[T.Any]:  #165 (line in Coconut source)
        """A palette, with its colors' alphas if there are any (those that aren't given are opaque)."""  #165 (line in Coconut source)

        if not colors or len(colors) % 3:  #168 (line in Coconut source)
            raise ImageError("Invalid palette size")  #169 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((alphas,)))  #170 (line in Coconut source)
        if _coconut.isinstance(alphas, _coconut.abc.Sequence) and _coconut.len(alphas) == 1:  #170 (line in Coconut source)
            alpha = alphas[0]  # pyright: ignore[reportGeneralTypeIssues]  #170 (line in Coconut source)
            return Image(  #170 (line in Coconut source)
                len(colors) // 3,  #171 (line in Coconut source)
                1,  #172 (line in Coconut source)
                interleaved([  #173 (line in Coconut source)
                        colors[::3],  #175 (line in Coconut source)
                        colors[1::3],  #176 (line in Coconut source)
                        colors[2::3],  #177 (line in Coconut source)
                        alpha.ljust(len(colors) // 3, b"\xff")]),  #178 (line in Coconut source)
                PixelRGBA8)  #181 (line in Coconut source)
        return Image(len(colors) // 3, 1, colors, PixelRGB8)  #183 (line in Coconut source)


else:  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    @_coconut_match_params('2 colors, alphas', {"colors": 'bytes', "alphas": 'T.List[bytes]', "return": 'Image[T.Any]'})  #165 (line in Coconut source)
    def _palette(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #165 (line in Coconut source)
        """A palette, with its colors' alphas if there are any (those that aren't given are opaque)."""  #165 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #165 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #165 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #165 (line in Coconut source)
        if not _coconut_match_check_0:  #168 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("colors" not in _coconut_match_kwargs):  #168 (line in Coconut source)
                _coconut_match_set_name_colors = _coconut_match_args[0]  #168 (line in Coconut source)
                if not _coconut_match_kwargs:  #168 (line in Coconut source)
                    _coconut_match_check_0 = True  #168 (line in Coconut source)
            if _coconut_match_check_0:  #168 (line in Coconut source)
                colors = _coconut_match_set_name_colors  #168 (line in Coconut source)
                if not colors or len(colors) % 3:  #168 (line in Coconut source)

                    raise ImageError("Invalid palette size")  #169 (line in Coconut source)
                else:  #168 (line in Coconut source)
                    _coconut_match_check_0 = False  #168 (line in Coconut source)

        if not _coconut_match_check_0:  #170 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("colors" not in _coconut_match_kwargs):  #170 (line in Coconut source)
                _coconut_match_set_name_colors = _coconut_match_args[0]  #170 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #170 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 1):  #170 (line in Coconut source)
                    _coconut_match_set_name_alpha = _coconut_match_temp_0[0]  #170 (line in Coconut source)
                    if not _coconut_match_kwargs:  #170 (line in Coconut source)
                        _coconut_match_check_0 = True  #170 (line in Coconut source)
            if _coconut_match_check_0:  #170 (line in Coconut source)
                colors = _coconut_match_set_name_colors  #170 (line in Coconut source)
                alpha = _coconut_match_set_name_alpha  #170 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #170 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(colors, [alpha])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #170 (line in Coconut source)

                return _coconut_tail_call_of(Image)(  #170 (line in Coconut source)
                    len(colors) // 3,  #171 (line in Coconut source)
                    1,  #172 (line in Coconut source)
                    interleaved([  #173 (line in Coconut source)
                            colors[::3],  #175 (line in Coconut source)
                            colors[1::3],  #176 (line in Coconut source)
                            colors[2::3],  #177 (line in Coconut source)
                            alpha.ljust(len(colors) // 3, b"\xff")]),  #178 (line in Coconut source)
                    PixelRGBA8)  #181 (line in Coconut source)

        if not _coconut_match_check_0:  #183 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("colors" not in _coconut_match_kwargs):  #183 (line in Coconut source)
                _coconut_match_set_name_colors = _coconut_match_args[0]  #183 (line in Coconut source)
                if not _coconut_match_kwargs:  #183 (line in Coconut source)
                    _coconut_match_check_0 = True  #183 (line in Coconut source)
            if _coconut_match_check_0:  #183 (line in Coconut source)
                colors = _coconut_match_set_name_colors  #183 (line in Coconut source)

                return _coconut_tail_call_of(Image)(len(colors) // 3, 1, colors, PixelRGB8)  #183 (line in Coconut source)



        if _coconut_match_check_0 is False:  #165 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _palette', _coconut_match_args, _coconut_match_kwargs)  #165 (line in Coconut source)




@_coconut_tco  #186 (line in Coconut source)
def _shorts(contents: bytes) -> array[int]:  #186 (line in Coconut source)
    """Big-endian 16-bit numbers."""  #187 (line in Coconut source)
    return _coconut_tail_call_of(array)("H", map(lambda high, low: high << 8 | low, contents[::2], contents[1::2]))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shorts)  #186 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def _unfiltered(  #191 (line in Coconut source)
    contents: bytes,  #192 (line in Coconut source)
    width: int,  #193 (line in Coconut source)
    height: int,  #194 (line in Coconut source)
    components: int,  #195 (line in Coconut source)
    depth: int  #196 (line in Coconut source)
    ) -> bytes:  #197 (line in Coconut source)
    """The components of an image (with one per byte, or two bytes each if depth is 16)."""  #198 (line in Coconut source)
    return _coconut_tail_call_of((b"".join))(  #199 (line in Coconut source)
        (map)(_coconut_complex_partial(_split, {1: width * components, 2: depth}, 3, ()),  #201 (line in Coconut source)
        _rows(contents, width, height, components, depth)))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unfiltered)  #191 (line in Coconut source)


def _rows(  #206 (line in Coconut source)
    contents: bytes,  #207 (line in Coconut source)
    width: int,  #208 (line in Coconut source)
    height: int,  #209 (line in Coconut source)
    components: int,  #210 (line in Coconut source)
    depth: int) -> _coconut.typing.Iterable[bytes]:  #211 (line in Coconut source)
    """The rows of an image, without the filters that they were changed with to be easier to compress."""  #213 (line in Coconut source)
    size = row_size(width, components * depth)  #214 (line in Coconut source)
    step = max(1, components * depth // 8)  #215 (line in Coconut source)
    lines = [contents[i:i + size + 1] for i in range(0, (size + 1) * height, size + 1)]  #216 (line in Coconut source)
    if len(lines[-1]) != size + 1:  #217 (line in Coconut source)
        raise ImageError("Not enough data for the image")  #218 (line in Coconut source)
    return _coconut_iter_getitem(scan(  #219 (line in Coconut source)
        lambda above, line: _row(line[0], line[1:], above, step), lines, bytes(size)),  #220 (line in Coconut source)
        _coconut.slice(1, None))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rows)  #206 (line in Coconut source)


if TYPE_CHECKING:  #224 (line in Coconut source)
    @_coconut_tco  #224 (line in Coconut source)
    def _row(filter_: int, line: bytes, above: bytes, step: int) -> bytes:  #224 (line in Coconut source)
        """A row, from what's left after its filter, and the row above it."""  #224 (line in Coconut source)

        if filter_ == 1:  #227 (line in Coconut source)
            return _by_component(  #227 (line in Coconut source)
                step, lambda i: _scanned(lambda left, x: (left + x) & 255, line[i::step]))  #228 (line in Coconut source)
        if filter_ == 2:  #230 (line in Coconut source)
            return bytes([(x + up) & 255 for x, up in zip(line, above)])  #230 (line in Coconut source)
        if filter_ == 3:  #231 (line in Coconut source)
            return _by_component(step, lambda i: _scanned(_average, zip(line[i::step], above[i::step])))  #232 (line in Coconut source)
        if filter_ == 4:  #233 (line in Coconut source)
            return _by_component(  #233 (line in Coconut source)
                step,  #234 (line in Coconut source)
                lambda i: _scanned(  #235 (line in Coconut source)
                    _paeth, zip(line[i::step], above[i::step], b"\0" + above[i::step])))  #236 (line in Coconut source)
        return line  #239 (line in Coconut source)


else:  #224 (line in Coconut source)
    @_coconut_tco  #224 (line in Coconut source)
    @_coconut_match_params('1 filter_, line, above, step', {"filter_": 'int', "line": 'bytes', "above": 'bytes', "step": 'int', "return": 'bytes'})  #224 (line in Coconut source)
    def _row(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #224 (line in Coconut source)
        """A row, from what's left after its filter, and the row above it."""  #224 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #224 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #224 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #224 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #224 (line in Coconut source)
        if not _coconut_match_check_1:  #227 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #227 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("line" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("step" in _coconut_match_kwargs)):  #227 (line in Coconut source)
                if _coconut_match_args[0] == 1:  #227 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_match_args[1]  #227 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("step")  #227 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_match_temp_1  #227 (line in Coconut source)
                    if not _coconut_match_kwargs:  #227 (line in Coconut source)
                        _coconut_match_check_1 = True  #227 (line in Coconut source)
            if _coconut_match_check_1:  #227 (line in Coconut source)
                line = _coconut_match_set_name_line  #227 (line in Coconut source)
                step = _coconut_match_set_name_step  #227 (line in Coconut source)

                return _coconut_tail_call_of(_by_component)(  #227 (line in Coconut source)
                    step, lambda i: _scanned(lambda left, x: (left + x) & 255, line[i::step]))  #228 (line in Coconut source)

        if not _coconut_match_check_1:  #230 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #230 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("line" not in _coconut_match_kwargs) and ("above" not in _coconut_match_kwargs):  #230 (line in Coconut source)
                if _coconut_match_args[0] == 2:  #230 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_match_args[1]  #230 (line in Coconut source)
                    _coconut_match_set_name_above = _coconut_match_args[2]  #230 (line in Coconut source)
                    if not _coconut_match_kwargs:  #230 (line in Coconut source)
                        _coconut_match_check_1 = True  #230 (line in Coconut source)
            if _coconut_match_check_1:  #230 (line in Coconut source)
                line = _coconut_match_set_name_line  #230 (line in Coconut source)
                above = _coconut_match_set_name_above  #230 (line in Coconut source)

                return bytes([(x + up) & 255 for x, up in zip(line, above)])  #230 (line in Coconut source)

        if not _coconut_match_check_1:  #231 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #231 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("line" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("above" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("step" in _coconut_match_kwargs)):  #231 (line in Coconut source)
                if _coconut_match_args[0] == 3:  #231 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("line")  #231 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("above")  #231 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("step")  #231 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_match_temp_2  #231 (line in Coconut source)
                    _coconut_match_set_name_above = _coconut_match_temp_3  #231 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_match_temp_4  #231 (line in Coconut source)
                    if not _coconut_match_kwargs:  #231 (line in Coconut source)
                        _coconut_match_check_1 = True  #231 (line in Coconut source)
            if _coconut_match_check_1:  #231 (line in Coconut source)
                line = _coconut_match_set_name_line  #231 (line in Coconut source)
                above = _coconut_match_set_name_above  #231 (line in Coconut source)
                step = _coconut_match_set_name_step  #231 (line in Coconut source)

                return _coconut_tail_call_of(_by_component)(step, lambda i: _scanned(_average, zip(line[i::step], above[i::step])))  #232 (line in Coconut source)

        if not _coconut_match_check_1:  #233 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #233 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("line" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("above" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("step" in _coconut_match_kwargs)):  #233 (line in Coconut source)
                if _coconut_match_args[0] == 4:  #233 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("line")  #233 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("above")  #233 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("step")  #233 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_match_temp_5  #233 (line in Coconut source)
                    _coconut_match_set_name_above = _coconut_match_temp_6  #233 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_match_temp_7  #233 (line in Coconut source)
                    if not _coconut_match_kwargs:  #233 (line in Coconut source)
                        _coconut_match_check_1 = True  #233 (line in Coconut source)
            if _coconut_match_check_1:  #233 (line in Coconut source)
                line = _coconut_match_set_name_line  #233 (line in Coconut source)
                above = _coconut_match_set_name_above  #233 (line in Coconut source)
                step = _coconut_match_set_name_step  #233 (line in Coconut source)

                return _coconut_tail_call_of(_by_component)(step,  #233 (line in Coconut source)
                    lambda i: _scanned(  #235 (line in Coconut source)
                        _paeth, zip(line[i::step], above[i::step], b"\0" + above[i::step])))  #236 (line in Coconut source)

        if not _coconut_match_check_1:  #239 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #239 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("line" not in _coconut_match_kwargs):  #239 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_match_args[1]  #239 (line in Coconut source)
                if not _coconut_match_kwargs:  #239 (line in Coconut source)
                    _coconut_match_check_1 = True  #239 (line in Coconut source)
            if _coconut_match_check_1:  #239 (line in Coconut source)
                line = _coconut_match_set_name_line  #239 (line in Coconut source)

                return line  #239 (line in Coconut source)



        if _coconut_match_check_1 is False:  #224 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _row', _coconut_match_args, _coconut_match_kwargs)  #224 (line in Coconut source)




@_coconut_tco  #242 (line in Coconut source)
def _by_component(step: int, plane: _coconut.typing.Callable[[int], bytes]) -> bytes:  #242 (line in Coconut source)
    """A row from its planes, each of which has every step-th byte."""  #243 (line in Coconut source)
    if step == 1:  #244 (line in Coconut source)
        return _coconut_tail_call_of(plane)(0)  #244 (line in Coconut source)
    return _coconut_tail_call_of(interleaved)(map(plane, range(step)))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_component)  #242 (line in Coconut source)


def _scanned(  #247 (line in Coconut source)
    func: _coconut.typing.Callable[[int, T.Any], int],  #248 (line in Coconut source)
    xs: _coconut.typing.Iterable[T.Any]) -> bytes:  #249 (line in Coconut source)
    return bytes(_coconut_iter_getitem(scan(func, xs, 0), _coconut.slice(1, None)))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scanned)  #247 (line in Coconut source)


@_coconut_match_params('2 left, _coconut_match_arg_1')  #253 (line in Coconut source)
def _average(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #253 (line in Coconut source)
    if TYPE_CHECKING:  #253 (line in Coconut source)
        _coconut_match_set_name_left = _coconut.unmatched  #253 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #253 (line in Coconut source)
        _coconut_match_set_name_up = _coconut.unmatched  #253 (line in Coconut source)
        left = _coconut.unmatched  #253 (line in Coconut source)
        x = _coconut.unmatched  #253 (line in Coconut source)
        up = _coconut.unmatched  #253 (line in Coconut source)
    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #253 (line in Coconut source)

    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #253 (line in Coconut source)
    if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("left" not in _coconut_match_kwargs)):  #253 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _average(left, (x, up))', _coconut_match_args, _coconut_match_kwargs)  #253 (line in Coconut source)
    _coconut_match_set_name_left = _coconut_match_args[0]  #253 (line in Coconut source)
    _coconut_match_temp_8 = _coconut_match_args[1]  #253 (line in Coconut source)
    if not (((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2)):  #253 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _average(left, (x, up))', _coconut_match_args, _coconut_match_kwargs)  #253 (line in Coconut source)
    _coconut_match_set_name_x = _coconut_match_temp_8[0]  #253 (line in Coconut source)
    _coconut_match_set_name_up = _coconut_match_temp_8[1]  #253 (line in Coconut source)
    if _coconut_match_kwargs:  #253 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _average(left, (x, up))', _coconut_match_args, _coconut_match_kwargs)  #253 (line in Coconut source)
    left = _coconut_match_set_name_left  #253 (line in Coconut source)
    x = _coconut_match_set_name_x  #253 (line in Coconut source)
    up = _coconut_match_set_name_up  #253 (line in Coconut source)
    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #253 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def _average(left, (x, up))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #253 (line in Coconut source)

    return (x + (left + up) // 2) & 255  #253 (line in Coconut source)


if TYPE_CHECKING:  #253 (line in Coconut source)
    @_coconut_match_signature(_average)  # type: ignore  #253 (line in Coconut source)
    def _average(left: _coconut.typing.Any, _coconut_match_arg_1: _coconut.typing.Any, /): ...  #253 (line in Coconut source)


@_coconut_match_params('2 left, _coconut_match_arg_1')  #256 (line in Coconut source)
def _paeth(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #256 (line in Coconut source)
    """x plus whichever neighbor is nearest to left + up - corner."""  #257 (line in Coconut source)
    if TYPE_CHECKING:  #256 (line in Coconut source)
        _coconut_match_set_name_left = _coconut.unmatched  #256 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #256 (line in Coconut source)
        _coconut_match_set_name_up = _coconut.unmatched  #256 (line in Coconut source)
        _coconut_match_set_name_corner = _coconut.unmatched  #256 (line in Coconut source)
        left = _coconut.unmatched  #256 (line in Coconut source)
        x = _coconut.unmatched  #256 (line in Coconut source)
        up = _coconut.unmatched  #256 (line in Coconut source)
        corner = _coconut.unmatched  #256 (line in Coconut source)
    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #256 (line in Coconut source)

    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #256 (line in Coconut source)
    if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("left" not in _coconut_match_kwargs)):  #256 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _paeth(left, (x, up, corner))', _coconut_match_args, _coconut_match_kwargs)  #256 (line in Coconut source)
    _coconut_match_set_name_left = _coconut_match_args[0]  #256 (line in Coconut source)
    _coconut_match_temp_9 = _coconut_match_args[1]  #256 (line in Coconut source)
    if not (((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 3)):  #256 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _paeth(left, (x, up, corner))', _coconut_match_args, _coconut_match_kwargs)  #256 (line in Coconut source)
    _coconut_match_set_name_x = _coconut_match_temp_9[0]  #256 (line in Coconut source)
    _coconut_match_set_name_up = _coconut_match_temp_9[1]  #256 (line in Coconut source)
    _coconut_match_set_name_corner = _coconut_match_temp_9[2]  #256 (line in Coconut source)
    if _coconut_match_kwargs:  #256 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _paeth(left, (x, up, corner))', _coconut_match_args, _coconut_match_kwargs)  #256 (line in Coconut source)
    left = _coconut_match_set_name_left  #256 (line in Coconut source)
    x = _coconut_match_set_name_x  #256 (line in Coconut source)
    up = _coconut_match_set_name_up  #256 (line in Coconut source)
    corner = _coconut_match_set_name_corner  #256 (line in Coconut source)
    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #256 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def _paeth(left, (x, up, corner))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #256 (line in Coconut source)


    from_left, from_up = abs(up - corner), abs(left - corner)  #258 (line in Coconut source)
    from_corner = abs(left + up - 2 * corner)  #259 (line in Coconut source)
    nearest = (  #260 (line in Coconut source)
        left if from_left <= from_up and from_left <= from_corner  #261 (line in Coconut source)
        else up if from_up <= from_corner  #262 (line in Coconut source)
        else corner)  #263 (line in Coconut source)
    return (x + nearest) & 255  #265 (line in Coconut source)


if TYPE_CHECKING:  #256 (line in Coconut source)
    @_coconut_match_signature(_paeth)  # type: ignore  #256 (line in Coconut source)
    def _paeth(left: _coconut.typing.Any, _coconut_match_arg_1: _coconut.typing.Any, /): ...  #256 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def _split(line: bytes, size: int, depth: int) -> bytes:  #268 (line in Coconut source)
    if depth == 16:  #269 (line in Coconut source)
        return line  #269 (line in Coconut source)
    return _coconut_tail_call_of(unpacked)(line, size, depth)  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split)  #268 (line in Coconut source)


def _interlaced(  #273 (line in Coconut source)
    contents: bytes,  #274 (line in Coconut source)
    width: int,  #275 (line in Coconut source)
    height: int,  #276 (line in Coconut source)
    components: int,  #277 (line in Coconut source)
    depth: int  #278 (line in Coconut source)
    ) -> bytes:  #279 (line in Coconut source)
    """_unfiltered, for an image that's in seven passes, which are each an image of some of the pixels."""  #280 (line in Coconut source)
    size = components * max(1, depth // 8)  #281 (line in Coconut source)
    whole = bytearray(width * height * size)  #282 (line in Coconut source)

    @_coconut_match_params('2 at, _coconut_match_arg_1')  #284 (line in Coconut source)
    def passed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #284 (line in Coconut source)
        if TYPE_CHECKING:  #284 (line in Coconut source)
            _coconut_match_set_name_at = _coconut.unmatched  #284 (line in Coconut source)
            _coconut_match_set_name_left = _coconut.unmatched  #284 (line in Coconut source)
            _coconut_match_set_name_top = _coconut.unmatched  #284 (line in Coconut source)
            _coconut_match_set_name_across = _coconut.unmatched  #284 (line in Coconut source)
            _coconut_match_set_name_down = _coconut.unmatched  #284 (line in Coconut source)
            at = _coconut.unmatched  #284 (line in Coconut source)
            left = _coconut.unmatched  #284 (line in Coconut source)
            top = _coconut.unmatched  #284 (line in Coconut source)
            across = _coconut.unmatched  #284 (line in Coconut source)
            down = _coconut.unmatched  #284 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #284 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #284 (line in Coconut source)
        if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("at" not in _coconut_match_kwargs)):  #284 (line in Coconut source)
            raise _coconut_FunctionMatchError('def passed(at, (left, top, across, down))', _coconut_match_args, _coconut_match_kwargs)  #284 (line in Coconut source)
        _coconut_match_set_name_at = _coconut_match_args[0]  #284 (line in Coconut source)
        _coconut_match_temp_10 = _coconut_match_args[1]  #284 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 4)):  #284 (line in Coconut source)
            raise _coconut_FunctionMatchError('def passed(at, (left, top, across, down))', _coconut_match_args, _coconut_match_kwargs)  #284 (line in Coconut source)
        _coconut_match_set_name_left = _coconut_match_temp_10[0]  #284 (line in Coconut source)
        _coconut_match_set_name_top = _coconut_match_temp_10[1]  #284 (line in Coconut source)
        _coconut_match_set_name_across = _coconut_match_temp_10[2]  #284 (line in Coconut source)
        _coconut_match_set_name_down = _coconut_match_temp_10[3]  #284 (line in Coconut source)
        if _coconut_match_kwargs:  #284 (line in Coconut source)
            raise _coconut_FunctionMatchError('def passed(at, (left, top, across, down))', _coconut_match_args, _coconut_match_kwargs)  #284 (line in Coconut source)
        at = _coconut_match_set_name_at  #284 (line in Coconut source)
        left = _coconut_match_set_name_left  #284 (line in Coconut source)
        top = _coconut_match_set_name_top  #284 (line in Coconut source)
        across = _coconut_match_set_name_across  #284 (line in Coconut source)
        down = _coconut_match_set_name_down  #284 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #284 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def passed(at, (left, top, across, down))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #284 (line in Coconut source)

        columns, rows = -((left - width) // across), -((top - height) // down)  #285 (line in Coconut source)
        if columns <= 0 or rows <= 0:  #286 (line in Coconut source)
            return at  #287 (line in Coconut source)
        lines = (map)(  #288 (line in Coconut source)
            _coconut_complex_partial(_split, {1: columns * components, 2:  #289 (line in Coconut source)
            depth}, 3, ()), _rows(contents[at:], columns, rows,  #288 (line in Coconut source)
            components, depth))  #289 (line in Coconut source)
        consume(  #291 (line in Coconut source)
            (fill(((top + i * down) * width + left) * size, across, line)  #292 (line in Coconut source)
            for i, line in enumerate(lines)))  #293 (line in Coconut source)
        return at + (row_size(columns, components * depth) + 1) * rows  #295 (line in Coconut source)

    if TYPE_CHECKING:  #284 (line in Coconut source)
        @_coconut_match_signature(passed)  # type: ignore  #284 (line in Coconut source)
        def passed(at: _coconut.typing.Any, _coconut_match_arg_1: _coconut.typing.Any, /): ...  #284 (line in Coconut source)


    def fill(start: int, across: int, line: bytes) -> None:  #297 (line in Coconut source)
        end = start + (len(line) // size - 1) * across * size + size  #298 (line in Coconut source)
        consume(  #299 (line in Coconut source)
            (whole.__setitem__(slice(start + i, end, across * size), line[i::size])  #300 (line in Coconut source)
            for i in range(size)))  #301 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(fill, None, lambda: {"int": lambda: int, "bytes": lambda: bytes})  #297 (line in Coconut source)


    reduce(passed, _ADAM7, 0)  #304 (line in Coconut source)
    return bytes(whole)  #305 (line in Coconut source)


# Metadata:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interlaced)  #273 (line in Coconut source)


_TEXTS: T.Mapping[str, T.Any] = frozendict({  #311 (line in Coconut source)
    "Title": Title(),  #312 (line in Coconut source)
    "Author": Author(),  #313 (line in Coconut source)
    "Description": Description(),  #314 (line in Coconut source)
    "Copyright": Copyright(),  #315 (line in Coconut source)
    "Software": Software(),  #316 (line in Coconut source)
    "Disclaimer": Disclaimer(),  #317 (line in Coconut source)
    "Warning": Warning_(),  #318 (line in Coconut source)
    "Source": Source(),  #319 (line in Coconut source)
    "Comment": Comment()})  #320 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #311 (line in Coconut source)


def _metadata_of(named: T.Mapping[bytes, T.List[bytes]]) -> Metadatas:  #324 (line in Coconut source)
    return reduce(  #325 (line in Coconut source)
        mappend, _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in  #326 (line in Coconut source)
        (lambda: ([_physical(x) for x in named.get(b"pHYs", [])[:1]]),  #327 (line in Coconut source)
        lambda: (  #328 (line in Coconut source)
            Metadatas({Gamma(): big_endian(x[:4]) / 100000})  #329 (line in Coconut source)
            for x in named.get(b"gAMA", [])[:1]),  #330 (line in Coconut source)
        lambda: (_text(x, False) for x in named.get(b"tEXt", [])),  #332 (line in Coconut source)
        lambda: (_text(x, True) for x in named.get(b"zTXt", []))))),  #333 (line in Coconut source)
        Metadatas())  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_metadata_of)  #324 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def _physical(contents: bytes) -> Metadatas:  #338 (line in Coconut source)
    if len(contents) != 9:  #339 (line in Coconut source)
        return _coconut_tail_call_of(Metadatas)()  #340 (line in Coconut source)
    in_meters = contents[8] == 1  #341 (line in Coconut source)
    dpi = lambda start: dotsPerMeterToDotPerInch(  #342 (line in Coconut source)
        big_endian(contents[start:start + 4])  #343 (line in Coconut source)
        ) if in_meters else 72  #344 (line in Coconut source)
    return _coconut_tail_call_of(Metadatas)({DpiX(): dpi(0), DpiY(): dpi(4)})  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_physical)  #338 (line in Coconut source)


@_coconut_tco  #348 (line in Coconut source)
def _text(contents: bytes, squeezed: bool) -> Metadatas:  #348 (line in Coconut source)
    name, _, said = contents.partition(b"\0")  #349 (line in Coconut source)
    text = (_Zlib.decompress(said[1:]) if squeezed else said).decode("latin-1")  #350 (line in Coconut source)
    keyword = name.decode("latin-1")  #351 (line in Coconut source)
    return _coconut_tail_call_of(Metadatas)({_TEXTS.get(keyword, Unknown(keyword)): text})  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text)  #348 (line in Coconut source)


def _metadata_chunks(metas: Metadatas) -> T.List[bytes]:  #355 (line in Coconut source)
    dpis = [metas[key] for key in (DpiX(), DpiY()) if key in metas]  #356 (line in Coconut source)
    physical = (  #357 (line in Coconut source)
        b"".join((dotPerInchToDotsPerMeter(dpi).to_bytes(4, "big") for dpi in dpis))  #358 (line in Coconut source)
        + b"\x01")  #359 (line in Coconut source)
    names = {key: name for name, key in _TEXTS.items()}  #361 (line in Coconut source)
    return [  #362 (line in Coconut source)
        *([_chunk(b"pHYs", physical),] if len(dpis) == 2 else []), *(  #363 (line in Coconut source)
            [_chunk(b"gAMA", round(metas[Gamma()] * 100000).to_bytes(4, "big")),]  #365 (line in Coconut source)
            if Gamma() in metas  #366 (line in Coconut source)
            else []), *(  #367 (line in Coconut source)
            _chunk(  #370 (line in Coconut source)
                b"tEXt",  #371 (line in Coconut source)
                (key.name if (isinstance)(key, Unknown) else names[key]).encode("latin-1") + b"\0" + value.encode(  #372 (line in Coconut source)
                    "latin-1", "replace"))  #373 (line in Coconut source)
            for key, value in metas.items()  #376 (line in Coconut source)
            if ((isinstance)(key, Unknown) or key in names) and (_coconut.isinstance)(value, str))]  #377 (line in Coconut source)


# The interface:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_metadata_chunks)  #355 (line in Coconut source)


@_coconut_tco  #385 (line in Coconut source)
def decodePng(contents: bytes) -> Either[str, Image[T.Any]]:  #385 (line in Coconut source)
    """
    decodePng :: ByteString -> Either String DynamicImage
    """  #388 (line in Coconut source)
    return _coconut_tail_call_of(decodePngWithMetadata(contents).__fmap__)(_coconut.operator.itemgetter((0)))  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodePng)  #385 (line in Coconut source)


@_coconut_tco  #392 (line in Coconut source)
def decodePngWithMetadata(contents: bytes) -> Either[str, (_coconut.typing.Tuple[Image[T.Any], Metadatas])]:  #392 (line in Coconut source)
    """
    decodePngWithMetadata :: ByteString -> Either String (DynamicImage, Metadatas)
    """  #395 (line in Coconut source)
    return _coconut_tail_call_of(decodePngWithPaletteAndMetadata(contents).__fmap__)(  #396 (line in Coconut source)
        lambda found: (palettedToTrueColor(found[0]), found[1]))  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodePngWithMetadata)  #392 (line in Coconut source)


@_coconut_tco  #401 (line in Coconut source)
def decodePngWithPaletteAndMetadata(  #401 (line in Coconut source)
    contents: bytes  #402 (line in Coconut source)
    ) -> Either[str, (_coconut.typing.Tuple[PalettedImage, Metadatas])]:  #403 (line in Coconut source)
    """
    decodePngWithPaletteAndMetadata :: ByteString -> Either String (PalettedImage, Metadatas)
    """  #406 (line in Coconut source)
    return _coconut_tail_call_of(decoding)(_decode, contents)  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodePngWithPaletteAndMetadata)  #401 (line in Coconut source)


def _chunk(name: bytes, inside: bytes) -> bytes:  #410 (line in Coconut source)
    return (len(inside).to_bytes(4, "big")  #411 (line in Coconut source)
        + name  #412 (line in Coconut source)
        + inside  #413 (line in Coconut source)
        + crc32(name + inside).to_bytes(4, "big"))  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chunk)  #410 (line in Coconut source)


def _encode(img: Image[T.Any], kind: int, depth: int, chunks: T.List[bytes]) -> bytes:  #418 (line in Coconut source)
    contents = img.imageData if depth == 8 else encoded_bytes(img.imageData, "big")  #419 (line in Coconut source)
    size = len(contents) // img.imageHeight if img.imageHeight else 0  #420 (line in Coconut source)
    lines = (  #421 (line in Coconut source)
        b"\0" + contents[i:i + size] for i in range(0, len(contents), max(size, 1)))  #422 (line in Coconut source)
    header = (  #424 (line in Coconut source)
        img.imageWidth.to_bytes(4, "big")  #425 (line in Coconut source)
        + img.imageHeight.to_bytes(4, "big")  #426 (line in Coconut source)
        + bytes([depth, kind, 0, 0, 0]))  #427 (line in Coconut source)
    return b"".join([  #429 (line in Coconut source)
        _SIGNATURE,  #430 (line in Coconut source)
        _chunk(b"IHDR", header),  #431 (line in Coconut source)
        *chunks,  #432 (line in Coconut source)
        _chunk(b"IDAT", _Zlib.compress(b"".join(lines))),  #433 (line in Coconut source)
        _chunk(b"IEND", b"")])  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encode)  #418 (line in Coconut source)


@_coconut_tco  #438 (line in Coconut source)
def encodePng(img: Image[T.Any]) -> bytes:  #438 (line in Coconut source)
    """
    encodePng :: PngSavable a => Image a -> ByteString
    -- of any pixels with 8 or 16 bits that are grey or RGB, with or without
    --  an alpha (see imageToPng for any others)
    """  #443 (line in Coconut source)
    return _coconut_tail_call_of(encodePngWithMetadata)(Metadatas(), img)  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodePng)  #438 (line in Coconut source)


@_coconut_tco  #447 (line in Coconut source)
def encodePngWithMetadata(metas: Metadatas, img: Image[T.Any]) -> bytes:  #447 (line in Coconut source)
    """
    encodePngWithMetadata :: PngSavable a => Metadatas -> Image a -> ByteString
    """  #450 (line in Coconut source)
    if img.pixelType not in _KIND_OF:  #451 (line in Coconut source)
        raise TypeError(  #452 (line in Coconut source)
            f"PNG files can't have {img.pixelType.__name__}s (convertImage changes their type)")  #453 (line in Coconut source)
    kind, depth = _KIND_OF[img.pixelType]  #455 (line in Coconut source)
    return _coconut_tail_call_of(_encode)(img, kind, depth, _metadata_chunks(metas))  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodePngWithMetadata)  #447 (line in Coconut source)


@_coconut_tco  #459 (line in Coconut source)
def encodePalettedPng(palette: Image[T.Any], img: Image[T.Any]) -> Either[str, bytes]:  #459 (line in Coconut source)
    """
    encodePalettedPng :: PngPaletteSaveable a => Image a -> Image Pixel8 -> Either String ByteString
    -- the palette is an image of up to 256 PixelRGB8s or PixelRGBA8s, in a row
    """  #463 (line in Coconut source)
    return _coconut_tail_call_of(encodePalettedPngWithMetadata)(Metadatas(), palette, img)  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodePalettedPng)  #459 (line in Coconut source)


if TYPE_CHECKING:  #467 (line in Coconut source)
    @_coconut_tco  #467 (line in Coconut source)
    def encodePalettedPngWithMetadata(metas: Metadatas, palette: Image[T.Any], img: Image[T.Any]) -> Either[str, bytes]:  #467 (line in Coconut source)
        """
    encodePalettedPngWithMetadata
        :: PngPaletteSaveable a => Metadatas -> Image a -> Image Pixel8 -> Either String ByteString
    """  #467 (line in Coconut source)

        if not 0 < palette.imageWidth <= 256 or palette.imageHeight != 1:  #481 (line in Coconut source)
            return Left("Invalid palette")  #482 (line in Coconut source)
        if max(img.imageData, default=0) >= palette.imageWidth:  #483 (line in Coconut source)
            return Left("Image contains indexes absent from the palette")  #484 (line in Coconut source)
        return Right(_encode(img, 3, 8, [  #485 (line in Coconut source)
            *_metadata_chunks(metas),  #486 (line in Coconut source)
            _chunk(b"PLTE", dropAlphaLayer(palette).imageData), *(  #487 (line in Coconut source)
                [_chunk(b"tRNS", palette.imageData[3::4]),]  #489 (line in Coconut source)
                if palette.pixelType is PixelRGBA8  #490 (line in Coconut source)
                else [])]))  #491 (line in Coconut source)


else:  #467 (line in Coconut source)
    @_coconut_tco  #467 (line in Coconut source)
    @_coconut_match_params('0 metas, palette, img', {"metas": 'Metadatas', "palette": 'Image[T.Any]', "img": 'Image[T.Any]', "return": 'Either[str, bytes]'})  #467 (line in Coconut source)
    def encodePalettedPngWithMetadata(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #467 (line in Coconut source)
        """
    encodePalettedPngWithMetadata
        :: PngPaletteSaveable a => Metadatas -> Image a -> Image Pixel8 -> Either String ByteString
    """  #467 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #467 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #467 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #467 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #467 (line in Coconut source)
        if not _coconut_match_check_2:  #477 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("palette" not in _coconut_match_kwargs):  #477 (line in Coconut source)
                _coconut_match_set_name_palette = _coconut_match_args[1]  #477 (line in Coconut source)
                if not _coconut_match_kwargs:  #477 (line in Coconut source)
                    _coconut_match_check_2 = True  #477 (line in Coconut source)
            if _coconut_match_check_2:  #477 (line in Coconut source)
                palette = _coconut_match_set_name_palette  #477 (line in Coconut source)
                if not 0 < palette.imageWidth <= 256 or palette.imageHeight != 1:  #481 (line in Coconut source)

                    return _coconut_tail_call_of(Left)("Invalid palette")  #482 (line in Coconut source)
                else:  #481 (line in Coconut source)
                    _coconut_match_check_2 = False  #477 (line in Coconut source)

        if not _coconut_match_check_2:  #483 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #483 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("palette" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("img" in _coconut_match_kwargs)):  #483 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("palette")  #483 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("img")  #483 (line in Coconut source)
                _coconut_match_set_name_palette = _coconut_match_temp_11  #483 (line in Coconut source)
                _coconut_match_set_name_img = _coconut_match_temp_12  #483 (line in Coconut source)
                if not _coconut_match_kwargs:  #483 (line in Coconut source)
                    _coconut_match_check_2 = True  #483 (line in Coconut source)
            if _coconut_match_check_2:  #483 (line in Coconut source)
                palette = _coconut_match_set_name_palette  #483 (line in Coconut source)
                img = _coconut_match_set_name_img  #483 (line in Coconut source)
                if max(img.imageData, default=0) >= palette.imageWidth:  #483 (line in Coconut source)

                    return _coconut_tail_call_of(Left)("Image contains indexes absent from the palette")  #484 (line in Coconut source)
                else:  #483 (line in Coconut source)
                    _coconut_match_check_2 = False  #483 (line in Coconut source)

        if not _coconut_match_check_2:  #485 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #485 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("metas" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("palette" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("img" in _coconut_match_kwargs)):  #485 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("metas")  #485 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("palette")  #485 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("img")  #485 (line in Coconut source)
                _coconut_match_set_name_metas = _coconut_match_temp_13  #485 (line in Coconut source)
                _coconut_match_set_name_palette = _coconut_match_temp_14  #485 (line in Coconut source)
                _coconut_match_set_name_img = _coconut_match_temp_15  #485 (line in Coconut source)
                if not _coconut_match_kwargs:  #485 (line in Coconut source)
                    _coconut_match_check_2 = True  #485 (line in Coconut source)
            if _coconut_match_check_2:  #485 (line in Coconut source)
                metas = _coconut_match_set_name_metas  #485 (line in Coconut source)
                palette = _coconut_match_set_name_palette  #485 (line in Coconut source)
                img = _coconut_match_set_name_img  #485 (line in Coconut source)

                return _coconut_tail_call_of(Right)(_encode(img, 3, 8, [  #485 (line in Coconut source)
                    *_metadata_chunks(metas),  #486 (line in Coconut source)
                    _chunk(b"PLTE", dropAlphaLayer(palette).imageData), *(  #487 (line in Coconut source)
                        [_chunk(b"tRNS", palette.imageData[3::4]),]  #489 (line in Coconut source)
                        if palette.pixelType is PixelRGBA8  #490 (line in Coconut source)
                        else [])]))  #491 (line in Coconut source)



        if _coconut_match_check_2 is False:  #467 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def encodePalettedPngWithMetadata', _coconut_match_args, _coconut_match_kwargs)  #467 (line in Coconut source)




@_coconut_tco  #496 (line in Coconut source)
def encodeDynamicPng(img: Image[T.Any]) -> Either[str, bytes]:  #496 (line in Coconut source)
    """
    encodeDynamicPng :: DynamicImage -> Either String ByteString
    """  #499 (line in Coconut source)
    if img.pixelType in _KIND_OF:  #502 (line in Coconut source)
        return _coconut_tail_call_of(Right)(encodePng(img))  #501 (line in Coconut source)
    return _coconut_tail_call_of(Left)("Unsupported image format for PNG export")  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeDynamicPng)  #496 (line in Coconut source)


@_coconut_tco  #507 (line in Coconut source)
def writePng(path: str, img: Image[T.Any]) -> IO[Unit]:  #507 (line in Coconut source)
    """
    writePng :: PngSavable pixel => FilePath -> Image pixel -> IO ()
    """  #510 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, encodePng(img))  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writePng)  #507 (line in Coconut source)


@_coconut_tco  #514 (line in Coconut source)
def writeDynamicPng(path: str, img: Image[T.Any]) -> IO[Either[str, bool]]:  #514 (line in Coconut source)
    """
    writeDynamicPng :: FilePath -> DynamicImage -> IO (Either String Bool)
    """  #517 (line in Coconut source)
    return _coconut_tail_call_of(either)(  #518 (line in Coconut source)
        lambda e: pure(Left(e)),  #519 (line in Coconut source)
        lambda contents: writeFile(path, contents).__fmap__(lambda _: Right(True)),  #520 (line in Coconut source)
        encodeDynamicPng(img))  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeDynamicPng)  #514 (line in Coconut source)


__all__ = [  #525 (line in Coconut source)
    "decodePng",  #526 (line in Coconut source)
    "decodePngWithMetadata",  #527 (line in Coconut source)
    "decodePngWithPaletteAndMetadata",  #528 (line in Coconut source)
    "encodePng",  #529 (line in Coconut source)
    "encodePngWithMetadata",  #530 (line in Coconut source)
    "encodePalettedPng",  #531 (line in Coconut source)
    "encodePalettedPngWithMetadata",  #532 (line in Coconut source)
    "encodeDynamicPng",  #533 (line in Coconut source)
    "writePng",  #534 (line in Coconut source)
    "writeDynamicPng"]  #535 (line in Coconut source)
