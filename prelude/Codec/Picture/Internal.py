#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9f028fab

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Codec/Picture/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Codec.Picture.Internal: what the formats of images share."""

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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)
from array import array  #4 (line in Coconut source)
from struct import error as _StructError  #5 (line in Coconut source)
from sys import byteorder  #6 (line in Coconut source)

from prelude.base.types import Either  #8 (line in Coconut source)
from prelude.base.types import Left  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.Codec.Compression.Zlib.Internal import DecompressError  #9 (line in Coconut source)


class ImageError(ValueError):  #12 (line in Coconut source)
    """What's wrong with a file, which decoding turns into a Left."""  #13 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #16 (line in Coconut source)

@_coconut_tco  #17 (line in Coconut source)
def decoding(decoder: _coconut.typing.Callable[[bytes], _coconut_typevar_A_0], contents: bytes) -> Either[str, _coconut_typevar_A_0]:  #16 (line in Coconut source)
    """Right of what decoder gives, or Left of why it can't."""  #17 (line in Coconut source)
    try:  #18 (line in Coconut source)
        return Right(decoder(contents))  #19 (line in Coconut source)
    except (ImageError, DecompressError) as err:  #20 (line in Coconut source)
        return _coconut_tail_call_of(Left)(str(err))  #21 (line in Coconut source)
    except (ValueError, IndexError, KeyError, EOFError, _StructError) as err:  #22 (line in Coconut source)
        # (what reading past the end, and the like, gives)
        return _coconut_tail_call_of(Left)(f"Invalid data: {err}")  #24 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decoding)  #16 (line in Coconut source)


@_coconut_tco  #27 (line in Coconut source)
def big_endian(contents: bytes) -> int:  #27 (line in Coconut source)
    return _coconut_tail_call_of(int.from_bytes)(contents, "big")  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(big_endian)  #27 (line in Coconut source)


@_coconut_tco  #30 (line in Coconut source)
def little_endian(contents: bytes) -> int:  #30 (line in Coconut source)
    return _coconut_tail_call_of(int.from_bytes)(contents, "little")  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(little_endian)  #30 (line in Coconut source)


def take_bytes(contents: bytes, at: int, size: int) -> bytes:  #33 (line in Coconut source)
    """That many bytes, which have to be there."""  #34 (line in Coconut source)
    if at + size > len(contents):  #35 (line in Coconut source)
        raise ImageError("not enough bytes")  #36 (line in Coconut source)
    return contents[at:at + size]  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take_bytes)  #33 (line in Coconut source)


@_coconut_tco  #40 (line in Coconut source)
def encoded_bytes(numbers: array[T.Any], order: str) -> bytes:  #40 (line in Coconut source)
    """An array's numbers, in the given byte order."""  #41 (line in Coconut source)
    return _coconut_tail_call_of((numbers if order == byteorder else _swapped(numbers)).tobytes)()  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encoded_bytes)  #40 (line in Coconut source)


def _swapped(numbers: array[T.Any]) -> array[T.Any]:  #45 (line in Coconut source)
    copied = array(numbers.typecode, numbers)  #46 (line in Coconut source)
    copied.byteswap()  #47 (line in Coconut source)
    return copied  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_swapped)  #45 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def decoded_array(code: str, contents: bytes, order: str) -> array[T.Any]:  #51 (line in Coconut source)
    """encoded_bytes in reverse, where code is array's name for the numbers' type."""  #52 (line in Coconut source)
    size = array(code).itemsize  #53 (line in Coconut source)
    numbers = array(code, contents[:len(contents) // size * size])  #54 (line in Coconut source)
    if order == byteorder:  #55 (line in Coconut source)
        return numbers  #55 (line in Coconut source)
    return _coconut_tail_call_of(_swapped)(numbers)  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decoded_array)  #51 (line in Coconut source)


def interleaved(planes: _coconut.typing.Iterable[T.Any]) -> bytes:  #58 (line in Coconut source)
    """The first byte of each plane, then the second of each, and so on, as they are in an image."""  #59 (line in Coconut source)
    given = [plane if (isinstance)(plane, bytes) else bytes(plane) for plane in planes]  #60 (line in Coconut source)
    whole = bytearray(sum(map(len, given)))  #61 (line in Coconut source)
    consume(  #62 (line in Coconut source)
        (whole.__setitem__(slice(i, None, len(given)), plane)  #63 (line in Coconut source)
        for i, plane in enumerate(given)))  #64 (line in Coconut source)
    return bytes(whole)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interleaved)  #58 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def reordered(contents: bytes, size: int, order: _coconut.typing.Sequence[int]) -> bytes:  #69 (line in Coconut source)
    """Bytes in groups of size, with the bytes at these positions in each: BGRA is RGB in the order [2, 1, 0]."""  #70 (line in Coconut source)
    return _coconut_tail_call_of(interleaved)((contents[i::size] for i in order))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reordered)  #69 (line in Coconut source)


def row_size(width: int, bits: int) -> int:  #74 (line in Coconut source)
    """How many bytes a row of pixels with that many bits takes."""  #75 (line in Coconut source)
    return (width * bits + 7) // 8  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(row_size)  #74 (line in Coconut source)


def unpacked(line: bytes, width: int, depth: int) -> bytes:  #79 (line in Coconut source)
    """The numbers of 1, 2, 4, or 8 bits that a row starts with, one per byte."""  #80 (line in Coconut source)
    return line if depth == 8 else ((b"".join)((map)(_SPLIT[depth].__getitem__, line)))[:width]  #81 (line in Coconut source)


# for each depth less than 8, the numbers in each byte
if not TYPE_CHECKING: _coconut_lazy_annotate_def(unpacked)  #79 (line in Coconut source)


_SPLIT: T.Mapping[int, T.List[bytes]] = frozendict({  #85 (line in Coconut source)
    depth: [  #86 (line in Coconut source)
        bytes(  #87 (line in Coconut source)
            ((byte >> shift) & ((1 << depth) - 1)  #88 (line in Coconut source)
            for shift in range(8 - depth, -1, -depth)))  #89 (line in Coconut source)
        for byte in range(256)]  #91 (line in Coconut source)
    for depth in (1, 2, 4)})  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)


def written(size: int, runs: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, bytes])]) -> bytes:  #97 (line in Coconut source)
    """size bytes, with each run at its position (what's outside is left out), and zeros where there aren't any."""  #98 (line in Coconut source)
    whole = bytearray(size)  #99 (line in Coconut source)

    def write(start: int, run: bytes) -> None:  #101 (line in Coconut source)
        inside = run[:max(0, size - start)]  #102 (line in Coconut source)
        whole[start:start + len(inside)] = inside  # NOQA (only while it's being made)  #103 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(write, None, lambda: {"int": lambda: int, "bytes": lambda: bytes})  #101 (line in Coconut source)


    consume(starmap(write, runs))  #105 (line in Coconut source)
    return bytes(whole)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(written)  #97 (line in Coconut source)


__all__ = [  #109 (line in Coconut source)
    "ImageError",  #110 (line in Coconut source)
    "decoding",  #111 (line in Coconut source)
    "big_endian",  #112 (line in Coconut source)
    "little_endian",  #113 (line in Coconut source)
    "take_bytes",  #114 (line in Coconut source)
    "encoded_bytes",  #115 (line in Coconut source)
    "decoded_array",  #116 (line in Coconut source)
    "interleaved",  #117 (line in Coconut source)
    "reordered",  #118 (line in Coconut source)
    "row_size",  #119 (line in Coconut source)
    "unpacked",  #120 (line in Coconut source)
    "written"]  #121 (line in Coconut source)
