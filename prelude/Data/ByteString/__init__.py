#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x12d072c7

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../../prelude-source/Data/ByteString/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.ByteString: strict byte strings (the bytestring package).

A ByteString is a Python bytes object, and its elements (Word8s) are ints
from 0 to 255, as indexing and iterating over bytes give them. For the
Char8 view, where the elements are characters, see Data.ByteString.Char8.

    import prelude.Data.ByteString as B

    B.pack([104, 105]) == b"hi"
    B.split(ord(","), b"a,b,,c") == [b"a", b"b", b"", b"c"]
    B.breakSubstring(b"::", b"key::value") == (b"key", b"::value")

The lazy (Data.ByteString.Lazy) and builder interfaces aren't separate
types: toStrict and fromStrict are the identity.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import builtins as _builtins  #18 (line in Coconut source)
import sys as _sys  #19 (line in Coconut source)
if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #20 (line in Coconut source)
from itertools import accumulate as _accumulate  #21 (line in Coconut source)

from prelude.base.types import Unit  #23 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import nothing  #23 (line in Coconut source)
from prelude.base.types import maybe  #23 (line in Coconut source)
from prelude.base.types import error  #23 (line in Coconut source)
from prelude.base.io import IO  #24 (line in Coconut source)


ByteString = bytes  #27 (line in Coconut source)
Word8 = int  #28 (line in Coconut source)
StrictByteString = bytes  #29 (line in Coconut source)
LazyByteString = bytes  #30 (line in Coconut source)


@_coconut_tco  #33 (line in Coconut source)
def _nonempty(name: str, bs: bytes) -> bytes:  #33 (line in Coconut source)
    if bs:  #34 (line in Coconut source)
        return bs  #34 (line in Coconut source)
    return _coconut_tail_call_of(error)("Data.ByteString.{_coconut_format_0}: empty ByteString".format(_coconut_format_0=(name)))  #34 (line in Coconut source)


# Introducing and eliminating ByteStrings:

#: empty :: ByteString
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonempty)  #33 (line in Coconut source)


empty: bytes = b""  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)


def singleton(w: int) -> bytes:  #43 (line in Coconut source)
    """
    singleton :: Word8 -> ByteString
    """  #46 (line in Coconut source)
    return bytes((w,))  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #43 (line in Coconut source)


def pack(ws: _coconut.typing.Iterable[int]) -> bytes:  #50 (line in Coconut source)
    """
    pack :: [Word8] -> ByteString
    """  #53 (line in Coconut source)
    return bytes(ws)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pack)  #50 (line in Coconut source)


def unpack(bs: bytes) -> T.List[int]:  #57 (line in Coconut source)
    """
    unpack :: ByteString -> [Word8]
    """  #60 (line in Coconut source)
    return list(bs)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unpack)  #57 (line in Coconut source)


def fromStrict(bs: bytes) -> bytes:  #64 (line in Coconut source)
    """
    fromStrict :: StrictByteString -> LazyByteString
    """  #67 (line in Coconut source)
    return bs  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromStrict)  #64 (line in Coconut source)


toStrict = fromStrict  #71 (line in Coconut source)


# Basic interface:


def cons(w: int, bs: bytes) -> bytes:  #77 (line in Coconut source)
    """
    cons :: Word8 -> ByteString -> ByteString
    """  #80 (line in Coconut source)
    return singleton(w) + bs  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #77 (line in Coconut source)


def snoc(bs: bytes, w: int) -> bytes:  #84 (line in Coconut source)
    """
    snoc :: ByteString -> Word8 -> ByteString
    """  #87 (line in Coconut source)
    return bs + singleton(w)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snoc)  #84 (line in Coconut source)


def append(a: bytes, b: bytes) -> bytes:  #91 (line in Coconut source)
    """
    append :: ByteString -> ByteString -> ByteString
    """  #94 (line in Coconut source)
    return a + b  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(append)  #91 (line in Coconut source)


def head(bs: bytes) -> int:  #98 (line in Coconut source)
    """
    head :: ByteString -> Word8
    """  #101 (line in Coconut source)
    return _nonempty("head", bs)[0]  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #98 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def uncons(bs: bytes) -> Maybe[(_coconut.typing.Tuple[int, bytes])]:  #105 (line in Coconut source)
    """
    uncons :: ByteString -> Maybe (Word8, ByteString)
    """  #108 (line in Coconut source)
    if bs:  #109 (line in Coconut source)
        return _coconut_tail_call_of(Just)((bs[0], bs[1:]))  #109 (line in Coconut source)
    return nothing  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncons)  #105 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def unsnoc(bs: bytes) -> Maybe[(_coconut.typing.Tuple[bytes, int])]:  #112 (line in Coconut source)
    """
    unsnoc :: ByteString -> Maybe (ByteString, Word8)
    """  #115 (line in Coconut source)
    if bs:  #116 (line in Coconut source)
        return _coconut_tail_call_of(Just)((bs[:-1], bs[-1]))  #116 (line in Coconut source)
    return nothing  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsnoc)  #112 (line in Coconut source)


def last(bs: bytes) -> int:  #119 (line in Coconut source)
    """
    last :: ByteString -> Word8
    """  #122 (line in Coconut source)
    return _nonempty("last", bs)[-1]  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #119 (line in Coconut source)


def tail(bs: bytes) -> bytes:  #126 (line in Coconut source)
    """
    tail :: ByteString -> ByteString
    """  #129 (line in Coconut source)
    return _nonempty("tail", bs)[1:]  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tail)  #126 (line in Coconut source)


def init(bs: bytes) -> bytes:  #133 (line in Coconut source)
    """
    init :: ByteString -> ByteString
    """  #136 (line in Coconut source)
    return _nonempty("init", bs)[:-1]  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(init)  #133 (line in Coconut source)


def null(bs: bytes) -> bool:  #140 (line in Coconut source)
    """
    null :: ByteString -> Bool
    """  #143 (line in Coconut source)
    return not bs  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #140 (line in Coconut source)


def length(bs: bytes) -> int:  #147 (line in Coconut source)
    """
    length :: ByteString -> Int
    """  #150 (line in Coconut source)
    return len(bs)  #151 (line in Coconut source)


# Transforming ByteStrings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #147 (line in Coconut source)


def map(func: _coconut.typing.Callable[[int], int], bs: bytes) -> bytes:  #157 (line in Coconut source)
    """
    map :: (Word8 -> Word8) -> ByteString -> ByteString
    """  #160 (line in Coconut source)
    return bytes((func(w) for w in bs))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #157 (line in Coconut source)


def reverse(bs: bytes) -> bytes:  #164 (line in Coconut source)
    """
    reverse :: ByteString -> ByteString
    """  #167 (line in Coconut source)
    return bs[::-1]  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverse)  #164 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def intersperse(w: int, bs: bytes) -> bytes:  #171 (line in Coconut source)
    """
    intersperse :: Word8 -> ByteString -> ByteString
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(singleton(w).join)((bs[i:i + 1] for i in range(len(bs))))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperse)  #171 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def intercalate(sep: bytes, bss: _coconut.typing.Iterable[bytes]) -> bytes:  #178 (line in Coconut source)
    """
    intercalate :: ByteString -> [ByteString] -> ByteString
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(sep.join)(bss)  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intercalate)  #178 (line in Coconut source)


def transpose(bss: _coconut.typing.Iterable[bytes]) -> T.List[bytes]:  #185 (line in Coconut source)
    """
    transpose :: [ByteString] -> [ByteString]
    """  #188 (line in Coconut source)
    return [bytes((w for w in column if w is not None)) for column in zip_longest(*bss)]  #189 (line in Coconut source)


# Reducing ByteStrings (folds):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transpose)  #185 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #195 (line in Coconut source)

def foldl(func: _coconut.typing.Callable[[_coconut_typevar_A_0, int], _coconut_typevar_A_0], z: _coconut_typevar_A_0, bs: bytes) -> _coconut_typevar_A_0:  #195 (line in Coconut source)
    """
    foldl :: (a -> Word8 -> a) -> a -> ByteString -> a
    """  #198 (line in Coconut source)
    return reduce(func, bs, z)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl)  #195 (line in Coconut source)


foldl_ = foldl  #202 (line in Coconut source)


def foldl1(func: _coconut.typing.Callable[[int, int], int], bs: bytes) -> int:  #205 (line in Coconut source)
    """
    foldl1 :: (Word8 -> Word8 -> Word8) -> ByteString -> Word8
    """  #208 (line in Coconut source)
    return reduce(func, _nonempty("foldl1", bs))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl1)  #205 (line in Coconut source)


foldl1_ = foldl1  #212 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #215 (line in Coconut source)

def foldr(func: _coconut.typing.Callable[[int, _coconut_typevar_A_1], _coconut_typevar_A_1], z: _coconut_typevar_A_1, bs: bytes) -> _coconut_typevar_A_1:  #215 (line in Coconut source)
    """
    foldr :: (Word8 -> a -> a) -> a -> ByteString -> a
    """  #218 (line in Coconut source)
    return reduce(lambda acc, w: func(w, acc), reversed(bs), z)  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr)  #215 (line in Coconut source)


foldr_ = foldr  #222 (line in Coconut source)


def foldr1(func: _coconut.typing.Callable[[int, int], int], bs: bytes) -> int:  #225 (line in Coconut source)
    """
    foldr1 :: (Word8 -> Word8 -> Word8) -> ByteString -> Word8
    """  #228 (line in Coconut source)
    return reduce(lambda acc, w: func(w, acc), reversed(_nonempty("foldr1", bs)))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr1)  #225 (line in Coconut source)


foldr1_ = foldr1  #232 (line in Coconut source)


def concat(bss: _coconut.typing.Iterable[bytes]) -> bytes:  #235 (line in Coconut source)
    """
    concat :: [ByteString] -> ByteString
    """  #238 (line in Coconut source)
    return b"".join(bss)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concat)  #235 (line in Coconut source)


def concatMap(func: _coconut.typing.Callable[[int], bytes], bs: bytes) -> bytes:  #242 (line in Coconut source)
    """
    concatMap :: (Word8 -> ByteString) -> ByteString -> ByteString
    """  #245 (line in Coconut source)
    return b"".join((func(w) for w in bs))  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatMap)  #242 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def any(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> bool:  #249 (line in Coconut source)
    """
    any :: (Word8 -> Bool) -> ByteString -> Bool
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.any)((pred(w) for w in bs))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #249 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def all(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> bool:  #256 (line in Coconut source)
    """
    all :: (Word8 -> Bool) -> ByteString -> Bool
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.all)((pred(w) for w in bs))  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #256 (line in Coconut source)


def maximum(bs: bytes) -> int:  #263 (line in Coconut source)
    """
    maximum :: ByteString -> Word8
    """  #266 (line in Coconut source)
    return max(_nonempty("maximum", bs))  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum)  #263 (line in Coconut source)


def minimum(bs: bytes) -> int:  #270 (line in Coconut source)
    """
    minimum :: ByteString -> Word8
    """  #273 (line in Coconut source)
    return min(_nonempty("minimum", bs))  #274 (line in Coconut source)


# Building ByteStrings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum)  #270 (line in Coconut source)


def scanl(func: _coconut.typing.Callable[[int, int], int], z: int, bs: bytes) -> bytes:  #280 (line in Coconut source)
    """
    scanl :: (Word8 -> Word8 -> Word8) -> Word8 -> ByteString -> ByteString
    """  #283 (line in Coconut source)
    return bytes(scan(func, bs, z))  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl)  #280 (line in Coconut source)


def scanl1(func: _coconut.typing.Callable[[int, int], int], bs: bytes) -> bytes:  #287 (line in Coconut source)
    """
    scanl1 :: (Word8 -> Word8 -> Word8) -> ByteString -> ByteString
    """  #290 (line in Coconut source)
    return bytes(scan(func, bs))  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl1)  #287 (line in Coconut source)


def scanr(func: _coconut.typing.Callable[[int, int], int], z: int, bs: bytes) -> bytes:  #294 (line in Coconut source)
    """
    scanr :: (Word8 -> Word8 -> Word8) -> Word8 -> ByteString -> ByteString
    """  #297 (line in Coconut source)
    return bytes(scan(lambda acc, w: func(w, acc), reversed(bs), z))[::-1]  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr)  #294 (line in Coconut source)


def scanr1(func: _coconut.typing.Callable[[int, int], int], bs: bytes) -> bytes:  #301 (line in Coconut source)
    """
    scanr1 :: (Word8 -> Word8 -> Word8) -> ByteString -> ByteString
    """  #304 (line in Coconut source)
    return bytes(scan(lambda acc, w: func(w, acc), reversed(bs)))[::-1]  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr1)  #301 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #308 (line in Coconut source)

def mapAccumL(func: _coconut.typing.Callable[[_coconut_typevar_A_2, int], (_coconut.typing.Tuple[_coconut_typevar_A_2, int])], acc: _coconut_typevar_A_2, bs: bytes) -> (_coconut.typing.Tuple[_coconut_typevar_A_2, bytes]):  #308 (line in Coconut source)
    """
    mapAccumL :: (acc -> Word8 -> (acc, Word8)) -> acc -> ByteString -> (acc, ByteString)
    """  #311 (line in Coconut source)
    _coconut_where_steps_0: T.List[T.Any] = list(_accumulate(bs, lambda state, w: func(state[0], w), initial=(acc, 0)))  #313 (line in Coconut source)


    return (_coconut_where_steps_0[-1][0], bytes((w for _, w in _coconut_where_steps_0[1:])))  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumL)  #308 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #312 (line in Coconut source)

def mapAccumR(func: _coconut.typing.Callable[[_coconut_typevar_A_3, int], (_coconut.typing.Tuple[_coconut_typevar_A_3, int])], acc: _coconut_typevar_A_3, bs: bytes) -> (_coconut.typing.Tuple[_coconut_typevar_A_3, bytes]):  #316 (line in Coconut source)
    """
    mapAccumR :: (acc -> Word8 -> (acc, Word8)) -> acc -> ByteString -> (acc, ByteString)
    """  #319 (line in Coconut source)
    _coconut_where_final_0, _coconut_where_mapped_0 = mapAccumL(func, acc, reverse(bs))  #321 (line in Coconut source)


    return (_coconut_where_final_0, reverse(_coconut_where_mapped_0))  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumR)  #316 (line in Coconut source)


def replicate(n: int, w: int) -> bytes:  #324 (line in Coconut source)
    """
    replicate :: Int -> Word8 -> ByteString
    """  #327 (line in Coconut source)
    return singleton(w) * max(n, 0)  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #324 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #331 (line in Coconut source)

def unfoldr(func: _coconut.typing.Callable[[_coconut_typevar_B_0], Maybe[(_coconut.typing.Tuple[int, _coconut_typevar_B_0])]], seed: _coconut_typevar_B_0) -> bytes:  #331 (line in Coconut source)
    """
    unfoldr :: (a -> Maybe (Word8, a)) -> a -> ByteString
    """  #334 (line in Coconut source)
    return (bytes)(unfold(lambda b: maybe(None, ident, func(b)), seed))  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #331 (line in Coconut source)


_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #338 (line in Coconut source)

def unfoldrN(n: int, func: _coconut.typing.Callable[[_coconut_typevar_B_1], Maybe[(_coconut.typing.Tuple[int, _coconut_typevar_B_1])]], seed: _coconut_typevar_B_1) -> (_coconut.typing.Tuple[bytes, Maybe[_coconut_typevar_B_1]]):  #338 (line in Coconut source)
    """
    unfoldrN :: Int -> (a -> Maybe (Word8, a)) -> a -> (ByteString, Maybe a)
    -- at most n elements, and Just(the seed to continue from), or Nothing
    --  if func stopped first
    """  #343 (line in Coconut source)
    _coconut_where_steps_1: T.List[T.Any] = ((list)((takewhile)(((lambda _: (isinstance)(_, Just)) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: (isinstance)(_, Just))), _coconut_iter_getitem(iterate(lambda step: func(step.x[1]) if (isinstance)(step, Just) else step, Just((0, seed))), _coconut.slice(1, max(n, 0) + 1)))))  #348 (line in Coconut source)


# Substrings:


    return (bytes((step.x[0] for step in _coconut_where_steps_1)), Just(seed) if n <= 0 else Just(_coconut_where_steps_1[-1].x[1]) if len(_coconut_where_steps_1) == n else nothing)  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldrN)  #338 (line in Coconut source)


def take(n: int, bs: bytes) -> bytes:  #358 (line in Coconut source)
    """
    take :: Int -> ByteString -> ByteString
    """  #361 (line in Coconut source)
    return bs[:max(n, 0)]  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #358 (line in Coconut source)


def takeEnd(n: int, bs: bytes) -> bytes:  #365 (line in Coconut source)
    """
    takeEnd :: Int -> ByteString -> ByteString
    """  #368 (line in Coconut source)
    return bs[len(bs) - n:] if n < len(bs) else bs if n > 0 else b""  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeEnd)  #365 (line in Coconut source)


def drop(n: int, bs: bytes) -> bytes:  #372 (line in Coconut source)
    """
    drop :: Int -> ByteString -> ByteString
    """  #375 (line in Coconut source)
    return bs[max(n, 0):]  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #372 (line in Coconut source)


def dropEnd(n: int, bs: bytes) -> bytes:  #379 (line in Coconut source)
    """
    dropEnd :: Int -> ByteString -> ByteString
    """  #382 (line in Coconut source)
    return bs[:len(bs) - n] if n > 0 else bs  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropEnd)  #379 (line in Coconut source)


def splitAt(n: int, bs: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #386 (line in Coconut source)
    """
    splitAt :: Int -> ByteString -> (ByteString, ByteString)
    """  #389 (line in Coconut source)
    return (take(n, bs), drop(n, bs))  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #386 (line in Coconut source)


def _prefix_length(pred: _coconut.typing.Callable[[int], bool], ws: _coconut.typing.Iterable[int]) -> int:  #393 (line in Coconut source)
    return sum((1 for _ in takewhile(pred, ws)))  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prefix_length)  #393 (line in Coconut source)


def takeWhile(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> bytes:  #397 (line in Coconut source)
    """
    takeWhile :: (Word8 -> Bool) -> ByteString -> ByteString
    """  #400 (line in Coconut source)
    return bs[:_prefix_length(pred, bs)]  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #397 (line in Coconut source)


def takeWhileEnd(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> bytes:  #404 (line in Coconut source)
    """
    takeWhileEnd :: (Word8 -> Bool) -> ByteString -> ByteString
    """  #407 (line in Coconut source)
    return bs[len(bs) - _prefix_length(pred, reversed(bs)):]  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileEnd)  #404 (line in Coconut source)


def dropWhile(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> bytes:  #411 (line in Coconut source)
    """
    dropWhile :: (Word8 -> Bool) -> ByteString -> ByteString
    """  #414 (line in Coconut source)
    return bs[_prefix_length(pred, bs):]  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #411 (line in Coconut source)


def dropWhileEnd(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> bytes:  #418 (line in Coconut source)
    """
    dropWhileEnd :: (Word8 -> Bool) -> ByteString -> ByteString
    """  #421 (line in Coconut source)
    return bs[:len(bs) - _prefix_length(pred, reversed(bs))]  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileEnd)  #418 (line in Coconut source)


@_coconut_tco  #425 (line in Coconut source)
def strip(bs: bytes) -> bytes:  #425 (line in Coconut source)
    """
    strip :: ByteString -> ByteString
    -- drops ASCII whitespace from both ends
    """  #429 (line in Coconut source)
    return _coconut_tail_call_of(bs.strip)()  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strip)  #425 (line in Coconut source)


@_coconut_tco  #433 (line in Coconut source)
def span(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #433 (line in Coconut source)
    """
    span :: (Word8 -> Bool) -> ByteString -> (ByteString, ByteString)
    """  #436 (line in Coconut source)
    return _coconut_tail_call_of(splitAt)(_prefix_length(pred, bs), bs)  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #433 (line in Coconut source)


@_coconut_tco  #440 (line in Coconut source)
def spanEnd(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #440 (line in Coconut source)
    """
    spanEnd :: (Word8 -> Bool) -> ByteString -> (ByteString, ByteString)
    -- span from the end: (the rest, the longest suffix satisfying pred)
    """  #444 (line in Coconut source)
    return _coconut_tail_call_of(splitAt)(len(bs) - _prefix_length(pred, reversed(bs)), bs)  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanEnd)  #440 (line in Coconut source)


@_coconut_tco  #448 (line in Coconut source)
def break_(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #448 (line in Coconut source)
    """
    break :: (Word8 -> Bool) -> ByteString -> (ByteString, ByteString)
    """  #451 (line in Coconut source)
    return _coconut_tail_call_of(span)(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), bs)  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(break_)  #448 (line in Coconut source)


@_coconut_tco  #455 (line in Coconut source)
def breakEnd(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #455 (line in Coconut source)
    """
    breakEnd :: (Word8 -> Bool) -> ByteString -> (ByteString, ByteString)
    """  #458 (line in Coconut source)
    return _coconut_tail_call_of(spanEnd)(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), bs)  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakEnd)  #455 (line in Coconut source)


def breakSubstring(needle: bytes, haystack: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #462 (line in Coconut source)
    """
    breakSubstring :: ByteString -> ByteString -> (ByteString, ByteString)
    -- splits at the first occurrence of needle (the second part starts
    --  with it, or is empty if there's none)
    """  #467 (line in Coconut source)
    _coconut_where_i_0 = haystack.find(needle)  #469 (line in Coconut source)


    return splitAt(_coconut_where_i_0 if _coconut_where_i_0 >= 0 else len(haystack), haystack)  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakSubstring)  #462 (line in Coconut source)


def groupBy(eq: _coconut.typing.Callable[[int, int], bool], bs: bytes) -> T.List[bytes]:  #472 (line in Coconut source)
    """
    groupBy :: (Word8 -> Word8 -> Bool) -> ByteString -> [ByteString]
    -- each group runs while eq(first element of the group, w)
    """  #476 (line in Coconut source)
    return ((list)((fmap)(lambda rest: rest[:_group_length(eq, rest)], (takewhile)(bool, iterate(lambda rest: rest[_group_length(eq, rest):], bs)))))  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #472 (line in Coconut source)


def _group_length(eq: _coconut.typing.Callable[[int, int], bool], bs: bytes) -> int:  #485 (line in Coconut source)
    return 1 + _prefix_length(_coconut_partial(eq, bs[0]), bs[1:])  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_group_length)  #485 (line in Coconut source)


@_coconut_tco  #489 (line in Coconut source)
def group(bs: bytes) -> T.List[bytes]:  #489 (line in Coconut source)
    """
    group :: ByteString -> [ByteString]
    """  #492 (line in Coconut source)
    return _coconut_tail_call_of(groupBy)((_coconut.operator.eq), bs)  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group)  #489 (line in Coconut source)


def inits(bs: bytes) -> T.List[bytes]:  #496 (line in Coconut source)
    """
    inits :: ByteString -> [ByteString]
    """  #499 (line in Coconut source)
    return [bs[:i] for i in range(len(bs) + 1)]  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inits)  #496 (line in Coconut source)


def tails(bs: bytes) -> T.List[bytes]:  #503 (line in Coconut source)
    """
    tails :: ByteString -> [ByteString]
    """  #506 (line in Coconut source)
    return [bs[i:] for i in range(len(bs) + 1)]  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails)  #503 (line in Coconut source)


@_coconut_tco  #510 (line in Coconut source)
def stripPrefix(prefix: bytes, bs: bytes) -> Maybe[bytes]:  #510 (line in Coconut source)
    """
    stripPrefix :: ByteString -> ByteString -> Maybe ByteString
    """  #513 (line in Coconut source)
    if bs.startswith(prefix):  #514 (line in Coconut source)
        return _coconut_tail_call_of(Just)(bs[len(prefix):])  #514 (line in Coconut source)
    return nothing  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripPrefix)  #510 (line in Coconut source)


@_coconut_tco  #517 (line in Coconut source)
def stripSuffix(suffix: bytes, bs: bytes) -> Maybe[bytes]:  #517 (line in Coconut source)
    """
    stripSuffix :: ByteString -> ByteString -> Maybe ByteString
    """  #520 (line in Coconut source)
    if bs.endswith(suffix):  #521 (line in Coconut source)
        return _coconut_tail_call_of(Just)(bs[:len(bs) - len(suffix)])  #521 (line in Coconut source)
    return nothing  #521 (line in Coconut source)


# Breaking into many substrings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripSuffix)  #517 (line in Coconut source)


@_coconut_tco  #527 (line in Coconut source)
def split(w: int, bs: bytes) -> T.List[bytes]:  #527 (line in Coconut source)
    """
    split :: Word8 -> ByteString -> [ByteString]
    -- splits at every occurrence of w (the empty string splits to [])
    """  #531 (line in Coconut source)
    if bs:  #532 (line in Coconut source)
        return _coconut_tail_call_of(bs.split)(singleton(w))  #532 (line in Coconut source)
    return []  #532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #527 (line in Coconut source)


def splitWith(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> T.List[bytes]:  #535 (line in Coconut source)
    """
    splitWith :: (Word8 -> Bool) -> ByteString -> [ByteString]
    """  #538 (line in Coconut source)
    _coconut_where_cuts_0 = [k for k, w in enumerate(bs) if pred(w)]  #540 (line in Coconut source)


# Predicates:


    return [bs[i:j] for i, j in _builtins.zip(_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (0,), lambda: (k + 1 for k in _coconut_where_cuts_0)))), _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_where_cuts_0), lambda: (len(bs),)))))] if bs else []  #539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitWith)  #535 (line in Coconut source)


@_coconut_tco  #539 (line in Coconut source)
def isPrefixOf(a: bytes, b: bytes) -> bool:  #546 (line in Coconut source)
    """
    isPrefixOf :: ByteString -> ByteString -> Bool
    """  #549 (line in Coconut source)
    return _coconut_tail_call_of(b.startswith)(a)  #550 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPrefixOf)  #546 (line in Coconut source)


@_coconut_tco  #553 (line in Coconut source)
def isSuffixOf(a: bytes, b: bytes) -> bool:  #553 (line in Coconut source)
    """
    isSuffixOf :: ByteString -> ByteString -> Bool
    """  #556 (line in Coconut source)
    return _coconut_tail_call_of(b.endswith)(a)  #557 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSuffixOf)  #553 (line in Coconut source)


def isInfixOf(a: bytes, b: bytes) -> bool:  #560 (line in Coconut source)
    """
    isInfixOf :: ByteString -> ByteString -> Bool
    """  #563 (line in Coconut source)
    return a in b  #564 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isInfixOf)  #560 (line in Coconut source)


def isValidUtf8(bs: bytes) -> bool:  #567 (line in Coconut source)
    """
    isValidUtf8 :: ByteString -> Bool
    """  #570 (line in Coconut source)
    return (safe_call(bs.decode, "utf-8")).error is None  #571 (line in Coconut source)


# Searching:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isValidUtf8)  #567 (line in Coconut source)


def elem(w: int, bs: bytes) -> bool:  #577 (line in Coconut source)
    """
    elem :: Word8 -> ByteString -> Bool
    """  #580 (line in Coconut source)
    return w in bs  #581 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #577 (line in Coconut source)


def notElem(w: int, bs: bytes) -> bool:  #584 (line in Coconut source)
    """
    notElem :: Word8 -> ByteString -> Bool
    """  #587 (line in Coconut source)
    return w not in bs  #588 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem)  #584 (line in Coconut source)


def find(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> Maybe[int]:  #591 (line in Coconut source)
    """
    find :: (Word8 -> Bool) -> ByteString -> Maybe Word8
    """  #594 (line in Coconut source)
    return (fmap)(bs.__getitem__, findIndex(pred, bs))  #595 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #591 (line in Coconut source)


def filter(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> bytes:  #598 (line in Coconut source)
    """
    filter :: (Word8 -> Bool) -> ByteString -> ByteString
    """  #601 (line in Coconut source)
    return bytes((w for w in bs if pred(w)))  #602 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #598 (line in Coconut source)


def partition(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #605 (line in Coconut source)
    """
    partition :: (Word8 -> Bool) -> ByteString -> (ByteString, ByteString)
    """  #608 (line in Coconut source)
    return (filter(pred, bs), filter(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), bs))  #609 (line in Coconut source)


# Indexing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #605 (line in Coconut source)


@_coconut_tco  #615 (line in Coconut source)
def index(bs: bytes, n: int) -> int:  #615 (line in Coconut source)
    """
    index :: ByteString -> Int -> Word8
    """  #618 (line in Coconut source)
    if 0 <= n < len(bs):  #619 (line in Coconut source)
        return bs[n]  #619 (line in Coconut source)
    return _coconut_tail_call_of(error)("Data.ByteString.index: index {_coconut_format_0} out of range".format(_coconut_format_0=(n)))  #619 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #615 (line in Coconut source)


@_coconut_tco  #622 (line in Coconut source)
def indexMaybe(bs: bytes, n: int) -> Maybe[int]:  #622 (line in Coconut source)
    """
    indexMaybe :: ByteString -> Int -> Maybe Word8
    (!?) :: ByteString -> Int -> Maybe Word8
    """  #626 (line in Coconut source)
    if 0 <= n < len(bs):  #627 (line in Coconut source)
        return _coconut_tail_call_of(Just)(bs[n])  #627 (line in Coconut source)
    return nothing  #627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indexMaybe)  #622 (line in Coconut source)


def elemIndex(w: int, bs: bytes) -> Maybe[int]:  #630 (line in Coconut source)
    """
    elemIndex :: Word8 -> ByteString -> Maybe Int
    """  #633 (line in Coconut source)
    _coconut_where_i_1 = bs.find(singleton(w))  #635 (line in Coconut source)


    return Just(_coconut_where_i_1) if _coconut_where_i_1 >= 0 else nothing  #634 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndex)  #630 (line in Coconut source)


def elemIndexEnd(w: int, bs: bytes) -> Maybe[int]:  #638 (line in Coconut source)
    """
    elemIndexEnd :: Word8 -> ByteString -> Maybe Int
    """  #641 (line in Coconut source)
    _coconut_where_i_2 = bs.rfind(singleton(w))  #643 (line in Coconut source)


    return Just(_coconut_where_i_2) if _coconut_where_i_2 >= 0 else nothing  #642 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndexEnd)  #638 (line in Coconut source)


@_coconut_tco  #642 (line in Coconut source)
def elemIndices(w: int, bs: bytes) -> T.List[int]:  #646 (line in Coconut source)
    """
    elemIndices :: Word8 -> ByteString -> [Int]
    """  #649 (line in Coconut source)
    return _coconut_tail_call_of(findIndices)(((lambda _: _ == w) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ == w)), bs)  #650 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndices)  #646 (line in Coconut source)


def findIndex(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> Maybe[int]:  #653 (line in Coconut source)
    """
    findIndex :: (Word8 -> Bool) -> ByteString -> Maybe Int
    """  #656 (line in Coconut source)
    _coconut_where_i_3 = _prefix_length(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), bs)  #658 (line in Coconut source)


    return Just(_coconut_where_i_3) if _coconut_where_i_3 < len(bs) else nothing  #657 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #653 (line in Coconut source)


def findIndexEnd(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> Maybe[int]:  #661 (line in Coconut source)
    """
    findIndexEnd :: (Word8 -> Bool) -> ByteString -> Maybe Int
    """  #664 (line in Coconut source)
    _coconut_where_i_4 = _prefix_length(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), reversed(bs))  #666 (line in Coconut source)


    return Just(len(bs) - 1 - _coconut_where_i_4) if _coconut_where_i_4 < len(bs) else nothing  #665 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndexEnd)  #661 (line in Coconut source)


def findIndices(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> T.List[int]:  #669 (line in Coconut source)
    """
    findIndices :: (Word8 -> Bool) -> ByteString -> [Int]
    """  #672 (line in Coconut source)
    return [i for i, w in enumerate(bs) if pred(w)]  #673 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndices)  #669 (line in Coconut source)


@_coconut_tco  #676 (line in Coconut source)
def count(w: int, bs: bytes) -> int:  #676 (line in Coconut source)
    """
    count :: Word8 -> ByteString -> Int
    """  #679 (line in Coconut source)
    return _coconut_tail_call_of(bs.count)(singleton(w))  #680 (line in Coconut source)


# Zipping and unzipping:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #676 (line in Coconut source)


def zip(a: bytes, b: bytes) -> T.List[(_coconut.typing.Tuple[int, int])]:  #686 (line in Coconut source)
    """
    zip :: ByteString -> ByteString -> [(Word8, Word8)]
    """  #689 (line in Coconut source)
    return list(_builtins.zip(a, b))  #690 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip)  #686 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #693 (line in Coconut source)

def zipWith(func: _coconut.typing.Callable[[int, int], _coconut_typevar_A_4], a: bytes, b: bytes) -> T.List[_coconut_typevar_A_4]:  #693 (line in Coconut source)
    """
    zipWith :: (Word8 -> Word8 -> a) -> ByteString -> ByteString -> [a]
    """  #696 (line in Coconut source)
    return list(_builtins.map(func, a, b))  #697 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #693 (line in Coconut source)


def packZipWith(func: _coconut.typing.Callable[[int, int], int], a: bytes, b: bytes) -> bytes:  #700 (line in Coconut source)
    """
    packZipWith :: (Word8 -> Word8 -> Word8) -> ByteString -> ByteString -> ByteString
    """  #703 (line in Coconut source)
    return bytes(_builtins.map(func, a, b))  #704 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(packZipWith)  #700 (line in Coconut source)


def unzip(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, int])]) -> (_coconut.typing.Tuple[bytes, bytes]):  #707 (line in Coconut source)
    """
    unzip :: [(Word8, Word8)] -> (ByteString, ByteString)
    """  #710 (line in Coconut source)
    _coconut_where_ps_0 = list(pairs)  #712 (line in Coconut source)


# Ordered ByteStrings:


    return (bytes((a for a, _ in _coconut_where_ps_0)), bytes((b for _, b in _coconut_where_ps_0)))  #711 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip)  #707 (line in Coconut source)


def sort(bs: bytes) -> bytes:  #718 (line in Coconut source)
    """
    sort :: ByteString -> ByteString
    """  #721 (line in Coconut source)
    return bytes(sorted(bs))  #722 (line in Coconut source)


# Copying:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort)  #718 (line in Coconut source)


def copy(bs: bytes) -> bytes:  #728 (line in Coconut source)
    """
    copy :: ByteString -> ByteString
    -- bytes are immutable, so this returns bs
    """  #732 (line in Coconut source)
    return bs  #733 (line in Coconut source)


# Reading and writing (binary mode):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copy)  #728 (line in Coconut source)


def _read_bytes(path: str) -> bytes:  #739 (line in Coconut source)
    with open(path, "rb") as f:  #740 (line in Coconut source)
        return f.read()  #741 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_bytes)  #739 (line in Coconut source)


def _write_bytes(path: str, bs: bytes, mode: str) -> T.Tuple[()]:  #744 (line in Coconut source)
    with open(path, mode) as f:  #745 (line in Coconut source)
        f.write(bs)  #746 (line in Coconut source)
    return ()  #747 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_bytes)  #744 (line in Coconut source)


@_coconut_tco  #750 (line in Coconut source)
def readFile(path: str) -> IO[bytes]:  #750 (line in Coconut source)
    """
    readFile :: FilePath -> IO ByteString
    """  #753 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _read_bytes(path))  #754 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFile)  #750 (line in Coconut source)


@_coconut_tco  #757 (line in Coconut source)
def writeFile(path: str, bs: bytes) -> IO[Unit]:  #757 (line in Coconut source)
    """
    writeFile :: FilePath -> ByteString -> IO ()
    """  #760 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write_bytes(path, bs, "wb"))  #761 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeFile)  #757 (line in Coconut source)


@_coconut_tco  #764 (line in Coconut source)
def appendFile(path: str, bs: bytes) -> IO[Unit]:  #764 (line in Coconut source)
    """
    appendFile :: FilePath -> ByteString -> IO ()
    """  #767 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write_bytes(path, bs, "ab"))  #768 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appendFile)  #764 (line in Coconut source)


def _binary(handle: T.Any) -> T.Any:  #771 (line in Coconut source)
# a text handle's underlying binary buffer (a binary handle is its own)
    return handle.buffer if (hasattr)(handle, "buffer") else handle  #773 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_binary)  #771 (line in Coconut source)


@_coconut_tco  #776 (line in Coconut source)
def hGet(handle: T.Any, n: int) -> IO[bytes]:  #776 (line in Coconut source)
    """
    hGet :: Handle -> Int -> IO ByteString
    -- reads up to n bytes (fewer only at the end of the file)
    """  #780 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _binary(handle).read(n))  #781 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGet)  #776 (line in Coconut source)


@_coconut_tco  #784 (line in Coconut source)
def hGetSome(handle: T.Any, n: int) -> IO[bytes]:  #784 (line in Coconut source)
    """
    hGetSome :: Handle -> Int -> IO ByteString
    -- reads up to n bytes, returning as soon as any are available
    """  #788 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ((lambda h: h.read1(n) if (hasattr)(h, "read1") else h.read(n)))(_binary(handle)))  #789 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetSome)  #784 (line in Coconut source)


@_coconut_tco  #792 (line in Coconut source)
def hGetLine(handle: T.Any) -> IO[bytes]:  #792 (line in Coconut source)
    """
    hGetLine :: Handle -> IO ByteString
    """  #795 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (_get_line)(_binary(handle).readline()))  #796 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetLine)  #792 (line in Coconut source)


@_coconut_tco  #799 (line in Coconut source)
def _get_line(line: bytes) -> bytes:  #799 (line in Coconut source)
    if line:  #800 (line in Coconut source)
        return _coconut_tail_call_of(line.removesuffix)(b"\n")  #800 (line in Coconut source)
    return _coconut_tail_call_of(error)("Data.ByteString.hGetLine: end of file")  #800 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_line)  #799 (line in Coconut source)


@_coconut_tco  #803 (line in Coconut source)
def hGetContents(handle: T.Any) -> IO[bytes]:  #803 (line in Coconut source)
    """
    hGetContents :: Handle -> IO ByteString
    """  #806 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _binary(handle).read())  #807 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetContents)  #803 (line in Coconut source)


@_coconut_tco  #810 (line in Coconut source)
def hPut(handle: T.Any, bs: bytes) -> IO[Unit]:  #810 (line in Coconut source)
    """
    hPut :: Handle -> ByteString -> IO ()
    """  #813 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ident((), side_effect=lambda _: _binary(handle).write(bs)))  #814 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPut)  #810 (line in Coconut source)


hPutStr = hPut  #817 (line in Coconut source)


@_coconut_tco  #820 (line in Coconut source)
def putStr(bs: bytes) -> IO[Unit]:  #820 (line in Coconut source)
    """
    putStr :: ByteString -> IO ()
    """  #823 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ident((), side_effect=lambda _: (_sys.stdout.buffer.write(bs) if (__coconut_none_coalesce_0__ := _sys.stdout.flush()) is None else __coconut_none_coalesce_0__)))  #824 (line in Coconut source)


#: getLine :: IO ByteString
if not TYPE_CHECKING: _coconut_lazy_annotate_def(putStr)  #820 (line in Coconut source)


getLine: IO[bytes] = IO(lambda: _sys.stdin.buffer.readline().removesuffix(b"\n"))  #828 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #828 (line in Coconut source)

#: getContents :: IO ByteString
getContents: IO[bytes] = IO(lambda: _sys.stdin.buffer.read())  #831 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #831 (line in Coconut source)


@_coconut_tco  #834 (line in Coconut source)
def interact(func: _coconut.typing.Callable[[bytes], bytes]) -> IO[Unit]:  #834 (line in Coconut source)
    """
    interact :: (ByteString -> ByteString) -> IO ()
    """  #837 (line in Coconut source)
    return _coconut_tail_call_of(getContents.__bind__)(_coconut_base_compose(func, (putStr, 0, False)))  #838 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interact)  #834 (line in Coconut source)


__all__ = ["ByteString", "StrictByteString", "LazyByteString", "Word8", "empty", "singleton", "pack", "unpack", "fromStrict", "toStrict", "cons", "snoc", "append", "head", "uncons", "unsnoc", "last", "tail", "init", "null", "length", "map", "reverse", "intersperse", "intercalate", "transpose", "foldl", "foldl_", "foldl1", "foldl1_", "foldr", "foldr_", "foldr1", "foldr1_", "concat", "concatMap", "any", "all", "maximum", "minimum", "scanl", "scanl1", "scanr", "scanr1", "mapAccumL", "mapAccumR", "replicate", "unfoldr", "unfoldrN", "take", "takeEnd", "drop", "dropEnd", "splitAt", "takeWhile", "takeWhileEnd", "dropWhile", "dropWhileEnd", "strip", "span", "spanEnd", "break_", "breakEnd", "breakSubstring", "group", "groupBy", "inits", "tails", "stripPrefix", "stripSuffix", "split", "splitWith", "isPrefixOf", "isSuffixOf", "isInfixOf", "isValidUtf8", "elem", "notElem", "find", "filter", "partition", "index", "indexMaybe", "elemIndex", "elemIndexEnd", "elemIndices", "findIndex", "findIndexEnd", "findIndices", "count", "zip", "zipWith", "packZipWith", "unzip", "sort", "copy", "readFile", "writeFile", "appendFile", "hGet", "hGetSome", "hGetLine", "hGetContents", "hPut", "hPutStr", "putStr", "getLine", "getContents", "interact"]  #841 (line in Coconut source)
