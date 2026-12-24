#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe80cee05

# Compiled with Coconut version 3.4.0-post_dev37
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

A lazy ByteString (Data.ByteString.Lazy) is bytes too: toStrict and
fromStrict are the identity. To put together a long ByteString from small
pieces, use Data.ByteString.Builder.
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



import builtins as _builtins  #19 (line in Coconut source)
import os as _os  #20 (line in Coconut source)
import sys as _sys  #21 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    import typing as T  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    try:  #22 (line in Coconut source)
        T = _coconut.typing  #22 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #22 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #22 (line in Coconut source)
from itertools import accumulate as _accumulate  #23 (line in Coconut source)

from prelude.base.types import Unit  #25 (line in Coconut source)
from prelude.base.types import Maybe  #25 (line in Coconut source)
from prelude.base.types import Just  #25 (line in Coconut source)
from prelude.base.types import nothing  #25 (line in Coconut source)
from prelude.base.types import maybe  #25 (line in Coconut source)
from prelude.base.types import error  #25 (line in Coconut source)
from prelude.base.io import IO  #26 (line in Coconut source)
from prelude.base.operators import _coconut_op_U21_U3f  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #28 (line in Coconut source)


ByteString = bytes  #31 (line in Coconut source)
Word8 = int  #32 (line in Coconut source)
StrictByteString = bytes  #33 (line in Coconut source)
LazyByteString = bytes  #34 (line in Coconut source)


@_coconut_tco  #37 (line in Coconut source)
def _nonempty(name: str, bs: bytes) -> bytes:  #37 (line in Coconut source)
    if bs:  #38 (line in Coconut source)
        return bs  #38 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"Data.ByteString.{name}: empty ByteString")  #38 (line in Coconut source)


# Introducing and eliminating ByteStrings:

#: empty :: ByteString
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonempty)  #37 (line in Coconut source)


empty: bytes = b""  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)


def singleton(w: int) -> bytes:  #47 (line in Coconut source)
    """
    singleton :: Word8 -> ByteString
    """  #50 (line in Coconut source)
    return bytes((w,))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #47 (line in Coconut source)


def pack(ws: _coconut.typing.Iterable[int]) -> bytes:  #54 (line in Coconut source)
    """
    pack :: [Word8] -> ByteString
    """  #57 (line in Coconut source)
    return bytes(ws)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pack)  #54 (line in Coconut source)


def unpack(bs: bytes) -> T.List[int]:  #61 (line in Coconut source)
    """
    unpack :: ByteString -> [Word8]
    """  #64 (line in Coconut source)
    return list(bs)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unpack)  #61 (line in Coconut source)


def fromStrict(bs: bytes) -> bytes:  #68 (line in Coconut source)
    """
    fromStrict :: StrictByteString -> LazyByteString
    """  #71 (line in Coconut source)
    return bs  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromStrict)  #68 (line in Coconut source)


toStrict = fromStrict  #75 (line in Coconut source)


# Basic interface:


def cons(w: int, bs: bytes) -> bytes:  #81 (line in Coconut source)
    """
    cons :: Word8 -> ByteString -> ByteString
    """  #84 (line in Coconut source)
    return singleton(w) + bs  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #81 (line in Coconut source)


def snoc(bs: bytes, w: int) -> bytes:  #88 (line in Coconut source)
    """
    snoc :: ByteString -> Word8 -> ByteString
    """  #91 (line in Coconut source)
    return bs + singleton(w)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snoc)  #88 (line in Coconut source)


def append(a: bytes, b: bytes) -> bytes:  #95 (line in Coconut source)
    """
    append :: ByteString -> ByteString -> ByteString
    """  #98 (line in Coconut source)
    return a + b  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(append)  #95 (line in Coconut source)


def head(bs: bytes) -> int:  #102 (line in Coconut source)
    """
    head :: ByteString -> Word8
    """  #105 (line in Coconut source)
    return _nonempty("head", bs)[0]  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #102 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def uncons(bs: bytes) -> Maybe[(_coconut.typing.Tuple[int, bytes])]:  #109 (line in Coconut source)
    """
    uncons :: ByteString -> Maybe (Word8, ByteString)
    """  #112 (line in Coconut source)
    if bs:  #113 (line in Coconut source)
        return _coconut_tail_call_of(Just)((bs[0], bs[1:]))  #113 (line in Coconut source)
    return nothing  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncons)  #109 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def unsnoc(bs: bytes) -> Maybe[(_coconut.typing.Tuple[bytes, int])]:  #116 (line in Coconut source)
    """
    unsnoc :: ByteString -> Maybe (ByteString, Word8)
    """  #119 (line in Coconut source)
    if bs:  #120 (line in Coconut source)
        return _coconut_tail_call_of(Just)((bs[:-1], bs[-1]))  #120 (line in Coconut source)
    return nothing  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsnoc)  #116 (line in Coconut source)


def last(bs: bytes) -> int:  #123 (line in Coconut source)
    """
    last :: ByteString -> Word8
    """  #126 (line in Coconut source)
    return _nonempty("last", bs)[-1]  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #123 (line in Coconut source)


def tail(bs: bytes) -> bytes:  #130 (line in Coconut source)
    """
    tail :: ByteString -> ByteString
    """  #133 (line in Coconut source)
    return _nonempty("tail", bs)[1:]  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tail)  #130 (line in Coconut source)


def init(bs: bytes) -> bytes:  #137 (line in Coconut source)
    """
    init :: ByteString -> ByteString
    """  #140 (line in Coconut source)
    return _nonempty("init", bs)[:-1]  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(init)  #137 (line in Coconut source)


def null(bs: bytes) -> bool:  #144 (line in Coconut source)
    """
    null :: ByteString -> Bool
    """  #147 (line in Coconut source)
    return not bs  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #144 (line in Coconut source)


def length(bs: bytes) -> int:  #151 (line in Coconut source)
    """
    length :: ByteString -> Int
    """  #154 (line in Coconut source)
    return len(bs)  #155 (line in Coconut source)


# Transforming ByteStrings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #151 (line in Coconut source)


def map(func: _coconut.typing.Callable[[int], int], bs: bytes) -> bytes:  #161 (line in Coconut source)
    """
    map :: (Word8 -> Word8) -> ByteString -> ByteString
    """  #164 (line in Coconut source)
    return bytes((func(w) for w in bs))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #161 (line in Coconut source)


def reverse(bs: bytes) -> bytes:  #168 (line in Coconut source)
    """
    reverse :: ByteString -> ByteString
    """  #171 (line in Coconut source)
    return bs[::-1]  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverse)  #168 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def intersperse(w: int, bs: bytes) -> bytes:  #175 (line in Coconut source)
    """
    intersperse :: Word8 -> ByteString -> ByteString
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(singleton(w).join)((bs[i:i + 1] for i in range(len(bs))))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperse)  #175 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def intercalate(sep: bytes, bss: _coconut.typing.Iterable[bytes]) -> bytes:  #182 (line in Coconut source)
    """
    intercalate :: ByteString -> [ByteString] -> ByteString
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(sep.join)(bss)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intercalate)  #182 (line in Coconut source)


def transpose(bss: _coconut.typing.Iterable[bytes]) -> T.List[bytes]:  #189 (line in Coconut source)
    """
    transpose :: [ByteString] -> [ByteString]
    """  #192 (line in Coconut source)
    return [bytes((w for w in column if w is not None)) for column in zip_longest(*bss)]  #193 (line in Coconut source)


# Reducing ByteStrings (folds):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transpose)  #189 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #199 (line in Coconut source)

def foldl(func: _coconut.typing.Callable[[_coconut_typevar_A_0, int], _coconut_typevar_A_0], z: _coconut_typevar_A_0, bs: bytes) -> _coconut_typevar_A_0:  #199 (line in Coconut source)
    """
    foldl :: (a -> Word8 -> a) -> a -> ByteString -> a
    """  #202 (line in Coconut source)
    return reduce(func, bs, z)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl)  #199 (line in Coconut source)


foldl_ = foldl  #206 (line in Coconut source)


def foldl1(func: _coconut.typing.Callable[[int, int], int], bs: bytes) -> int:  #209 (line in Coconut source)
    """
    foldl1 :: (Word8 -> Word8 -> Word8) -> ByteString -> Word8
    """  #212 (line in Coconut source)
    return reduce(func, _nonempty("foldl1", bs))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl1)  #209 (line in Coconut source)


foldl1_ = foldl1  #216 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #219 (line in Coconut source)

def foldr(func: _coconut.typing.Callable[[int, _coconut_typevar_A_1], _coconut_typevar_A_1], z: _coconut_typevar_A_1, bs: bytes) -> _coconut_typevar_A_1:  #219 (line in Coconut source)
    """
    foldr :: (Word8 -> a -> a) -> a -> ByteString -> a
    """  #222 (line in Coconut source)
    return reduce(lambda acc, w: func(w, acc), reversed(bs), z)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr)  #219 (line in Coconut source)


foldr_ = foldr  #226 (line in Coconut source)


def foldr1(func: _coconut.typing.Callable[[int, int], int], bs: bytes) -> int:  #229 (line in Coconut source)
    """
    foldr1 :: (Word8 -> Word8 -> Word8) -> ByteString -> Word8
    """  #232 (line in Coconut source)
    return reduce(lambda acc, w: func(w, acc), reversed(_nonempty("foldr1", bs)))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr1)  #229 (line in Coconut source)


foldr1_ = foldr1  #236 (line in Coconut source)


def concat(bss: _coconut.typing.Iterable[bytes]) -> bytes:  #239 (line in Coconut source)
    """
    concat :: [ByteString] -> ByteString
    """  #242 (line in Coconut source)
    return b"".join(bss)  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concat)  #239 (line in Coconut source)


def concatMap(func: _coconut.typing.Callable[[int], bytes], bs: bytes) -> bytes:  #246 (line in Coconut source)
    """
    concatMap :: (Word8 -> ByteString) -> ByteString -> ByteString
    """  #249 (line in Coconut source)
    return b"".join((func(w) for w in bs))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatMap)  #246 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def any(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> bool:  #253 (line in Coconut source)
    """
    any :: (Word8 -> Bool) -> ByteString -> Bool
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.any)((pred(w) for w in bs))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #253 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def all(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> bool:  #260 (line in Coconut source)
    """
    all :: (Word8 -> Bool) -> ByteString -> Bool
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.all)((pred(w) for w in bs))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #260 (line in Coconut source)


def maximum(bs: bytes) -> int:  #267 (line in Coconut source)
    """
    maximum :: ByteString -> Word8
    """  #270 (line in Coconut source)
    return max(_nonempty("maximum", bs))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum)  #267 (line in Coconut source)


def minimum(bs: bytes) -> int:  #274 (line in Coconut source)
    """
    minimum :: ByteString -> Word8
    """  #277 (line in Coconut source)
    return min(_nonempty("minimum", bs))  #278 (line in Coconut source)


# Building ByteStrings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum)  #274 (line in Coconut source)


def scanl(func: _coconut.typing.Callable[[int, int], int], z: int, bs: bytes) -> bytes:  #284 (line in Coconut source)
    """
    scanl :: (Word8 -> Word8 -> Word8) -> Word8 -> ByteString -> ByteString
    """  #287 (line in Coconut source)
    return bytes(scan(func, bs, z))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl)  #284 (line in Coconut source)


def scanl1(func: _coconut.typing.Callable[[int, int], int], bs: bytes) -> bytes:  #291 (line in Coconut source)
    """
    scanl1 :: (Word8 -> Word8 -> Word8) -> ByteString -> ByteString
    """  #294 (line in Coconut source)
    return bytes(scan(func, bs))  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl1)  #291 (line in Coconut source)


def scanr(func: _coconut.typing.Callable[[int, int], int], z: int, bs: bytes) -> bytes:  #298 (line in Coconut source)
    """
    scanr :: (Word8 -> Word8 -> Word8) -> Word8 -> ByteString -> ByteString
    """  #301 (line in Coconut source)
    return bytes(scan(lambda acc, w: func(w, acc), reversed(bs), z))[::-1]  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr)  #298 (line in Coconut source)


def scanr1(func: _coconut.typing.Callable[[int, int], int], bs: bytes) -> bytes:  #305 (line in Coconut source)
    """
    scanr1 :: (Word8 -> Word8 -> Word8) -> ByteString -> ByteString
    """  #308 (line in Coconut source)
    return bytes(scan(lambda acc, w: func(w, acc), reversed(bs)))[::-1]  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr1)  #305 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #312 (line in Coconut source)

def mapAccumL(func: _coconut.typing.Callable[[_coconut_typevar_A_2, int], (_coconut.typing.Tuple[_coconut_typevar_A_2, int])], acc: _coconut_typevar_A_2, bs: bytes) -> (_coconut.typing.Tuple[_coconut_typevar_A_2, bytes]):  #312 (line in Coconut source)
    """
    mapAccumL :: (acc -> Word8 -> (acc, Word8)) -> acc -> ByteString -> (acc, ByteString)
    """  #315 (line in Coconut source)
    _coconut_where_steps_0: T.List[T.Any] = list(_accumulate(bs, lambda state, w: func(state[0], w), initial=(acc, 0)))  #317 (line in Coconut source)


    return (_coconut_where_steps_0[-1][0], bytes((w for _, w in _coconut_where_steps_0[1:])))  #316 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumL)  #312 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #320 (line in Coconut source)

def mapAccumR(func: _coconut.typing.Callable[[_coconut_typevar_A_3, int], (_coconut.typing.Tuple[_coconut_typevar_A_3, int])], acc: _coconut_typevar_A_3, bs: bytes) -> (_coconut.typing.Tuple[_coconut_typevar_A_3, bytes]):  #320 (line in Coconut source)
    """
    mapAccumR :: (acc -> Word8 -> (acc, Word8)) -> acc -> ByteString -> (acc, ByteString)
    """  #323 (line in Coconut source)
    _coconut_where_final_0, _coconut_where_mapped_0 = mapAccumL(func, acc, reverse(bs))  #325 (line in Coconut source)


    return (_coconut_where_final_0, reverse(_coconut_where_mapped_0))  #324 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumR)  #320 (line in Coconut source)


def replicate(n: int, w: int) -> bytes:  #328 (line in Coconut source)
    """
    replicate :: Int -> Word8 -> ByteString
    """  #331 (line in Coconut source)
    return singleton(w) * max(n, 0)  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #328 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #335 (line in Coconut source)

def unfoldr(func: _coconut.typing.Callable[[_coconut_typevar_B_0], Maybe[(_coconut.typing.Tuple[int, _coconut_typevar_B_0])]], seed: _coconut_typevar_B_0) -> bytes:  #335 (line in Coconut source)
    """
    unfoldr :: (a -> Maybe (Word8, a)) -> a -> ByteString
    """  #338 (line in Coconut source)
    return (bytes)(unfold(lambda b: maybe(None, ident, func(b)), seed))  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #335 (line in Coconut source)


_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #342 (line in Coconut source)

def unfoldrN(n: int, func: _coconut.typing.Callable[[_coconut_typevar_B_1], Maybe[(_coconut.typing.Tuple[int, _coconut_typevar_B_1])]], seed: _coconut_typevar_B_1) -> (_coconut.typing.Tuple[bytes, Maybe[_coconut_typevar_B_1]]):  #342 (line in Coconut source)
    """
    unfoldrN :: Int -> (a -> Maybe (Word8, a)) -> a -> (ByteString, Maybe a)
    -- at most n elements, and Just(the seed to continue from), or Nothing
    --  if func stopped first
    """  #347 (line in Coconut source)
    _coconut_where_steps_1: T.List[T.Any] = (  #352 (line in Coconut source)
        (list)(  #355 (line in Coconut source)
        (takewhile)(((lambda _: (isinstance)(_, Just)) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: (isinstance)(_, Just))),  #354 (line in Coconut source)
        _coconut_iter_getitem(iterate(lambda step: func(step.x[1]) if (isinstance)(step, Just) else step, Just((0, seed))), _coconut.slice(1, max(n, 0) + 1)))))  #353 (line in Coconut source)


# Substrings:


    return (  #348 (line in Coconut source)
        bytes((step.x[0] for step in _coconut_where_steps_1)),  #349 (line in Coconut source)
        Just(seed) if n <= 0 else Just(_coconut_where_steps_1[-1].x[1]) if len(_coconut_where_steps_1) == n else nothing)  #350 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldrN)  #342 (line in Coconut source)


def take(n: int, bs: bytes) -> bytes:  #362 (line in Coconut source)
    """
    take :: Int -> ByteString -> ByteString
    """  #365 (line in Coconut source)
    return bs[:max(n, 0)]  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #362 (line in Coconut source)


def takeEnd(n: int, bs: bytes) -> bytes:  #369 (line in Coconut source)
    """
    takeEnd :: Int -> ByteString -> ByteString
    """  #372 (line in Coconut source)
    return bs[len(bs) - n:] if n < len(bs) else bs if n > 0 else b""  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeEnd)  #369 (line in Coconut source)


def drop(n: int, bs: bytes) -> bytes:  #376 (line in Coconut source)
    """
    drop :: Int -> ByteString -> ByteString
    """  #379 (line in Coconut source)
    return bs[max(n, 0):]  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #376 (line in Coconut source)


def dropEnd(n: int, bs: bytes) -> bytes:  #383 (line in Coconut source)
    """
    dropEnd :: Int -> ByteString -> ByteString
    """  #386 (line in Coconut source)
    return bs[:max(0, len(bs) - n)] if n > 0 else bs  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropEnd)  #383 (line in Coconut source)


def splitAt(n: int, bs: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #390 (line in Coconut source)
    """
    splitAt :: Int -> ByteString -> (ByteString, ByteString)
    """  #393 (line in Coconut source)
    return (take(n, bs), drop(n, bs))  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #390 (line in Coconut source)


def _prefix_length(pred: _coconut.typing.Callable[[int], bool], ws: _coconut.typing.Iterable[int]) -> int:  #397 (line in Coconut source)
    return sum((1 for _ in takewhile(pred, ws)))  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prefix_length)  #397 (line in Coconut source)


def takeWhile(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> bytes:  #401 (line in Coconut source)
    """
    takeWhile :: (Word8 -> Bool) -> ByteString -> ByteString
    """  #404 (line in Coconut source)
    return bs[:_prefix_length(pred, bs)]  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #401 (line in Coconut source)


def takeWhileEnd(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> bytes:  #408 (line in Coconut source)
    """
    takeWhileEnd :: (Word8 -> Bool) -> ByteString -> ByteString
    """  #411 (line in Coconut source)
    return bs[len(bs) - _prefix_length(pred, reversed(bs)):]  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileEnd)  #408 (line in Coconut source)


def dropWhile(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> bytes:  #415 (line in Coconut source)
    """
    dropWhile :: (Word8 -> Bool) -> ByteString -> ByteString
    """  #418 (line in Coconut source)
    return bs[_prefix_length(pred, bs):]  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #415 (line in Coconut source)


def dropWhileEnd(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> bytes:  #422 (line in Coconut source)
    """
    dropWhileEnd :: (Word8 -> Bool) -> ByteString -> ByteString
    """  #425 (line in Coconut source)
    return bs[:len(bs) - _prefix_length(pred, reversed(bs))]  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileEnd)  #422 (line in Coconut source)


@_coconut_tco  #429 (line in Coconut source)
def strip(bs: bytes) -> bytes:  #429 (line in Coconut source)
    """
    strip :: ByteString -> ByteString
    -- drops ASCII whitespace from both ends
    """  #433 (line in Coconut source)
    return _coconut_tail_call_of(bs.strip)()  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strip)  #429 (line in Coconut source)


@_coconut_tco  #437 (line in Coconut source)
def span(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #437 (line in Coconut source)
    """
    span :: (Word8 -> Bool) -> ByteString -> (ByteString, ByteString)
    """  #440 (line in Coconut source)
    return _coconut_tail_call_of(splitAt)(_prefix_length(pred, bs), bs)  #441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #437 (line in Coconut source)


@_coconut_tco  #444 (line in Coconut source)
def spanEnd(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #444 (line in Coconut source)
    """
    spanEnd :: (Word8 -> Bool) -> ByteString -> (ByteString, ByteString)
    -- span from the end: (the rest, the longest suffix satisfying pred)
    """  #448 (line in Coconut source)
    return _coconut_tail_call_of(splitAt)(len(bs) - _prefix_length(pred, reversed(bs)), bs)  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanEnd)  #444 (line in Coconut source)


@_coconut_tco  #452 (line in Coconut source)
def break_(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #452 (line in Coconut source)
    """
    break :: (Word8 -> Bool) -> ByteString -> (ByteString, ByteString)
    """  #455 (line in Coconut source)
    return _coconut_tail_call_of(span)(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), bs)  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(break_)  #452 (line in Coconut source)


@_coconut_tco  #459 (line in Coconut source)
def breakEnd(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #459 (line in Coconut source)
    """
    breakEnd :: (Word8 -> Bool) -> ByteString -> (ByteString, ByteString)
    """  #462 (line in Coconut source)
    return _coconut_tail_call_of(spanEnd)(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), bs)  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakEnd)  #459 (line in Coconut source)


@_coconut_tco  #466 (line in Coconut source)
def breakSubstring(needle: bytes, haystack: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #466 (line in Coconut source)
    """
    breakSubstring :: ByteString -> ByteString -> (ByteString, ByteString)
    -- splits at the first occurrence of needle (the second part starts
    --  with it, or is empty if there's none)
    """  #471 (line in Coconut source)
    _coconut_where_i_0 = haystack.find(needle)  #473 (line in Coconut source)


    return _coconut_tail_call_of(splitAt)(_coconut_where_i_0 if _coconut_where_i_0 >= 0 else len(haystack), haystack)  #472 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakSubstring)  #466 (line in Coconut source)


def groupBy(eq: _coconut.typing.Callable[[int, int], bool], bs: bytes) -> T.List[bytes]:  #476 (line in Coconut source)
    """
    groupBy :: (Word8 -> Word8 -> Bool) -> ByteString -> [ByteString]
    -- each group runs while eq(first element of the group, w)
    """  #480 (line in Coconut source)
    return (  #481 (line in Coconut source)
        (list)(  #485 (line in Coconut source)
        (fmap)(lambda rest: rest[:_group_length(eq, rest)],  #484 (line in Coconut source)
        (takewhile)(bool,  #483 (line in Coconut source)
        iterate(lambda rest: rest[_group_length(eq, rest):], bs)))))  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #476 (line in Coconut source)


def _group_length(eq: _coconut.typing.Callable[[int, int], bool], bs: bytes) -> int:  #489 (line in Coconut source)
    return 1 + _prefix_length(_coconut_partial(eq, bs[0]), bs[1:])  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_group_length)  #489 (line in Coconut source)


@_coconut_tco  #493 (line in Coconut source)
def group(bs: bytes) -> T.List[bytes]:  #493 (line in Coconut source)
    """
    group :: ByteString -> [ByteString]
    """  #496 (line in Coconut source)
    return _coconut_tail_call_of(groupBy)((_coconut.operator.eq), bs)  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group)  #493 (line in Coconut source)


def inits(bs: bytes) -> T.List[bytes]:  #500 (line in Coconut source)
    """
    inits :: ByteString -> [ByteString]
    """  #503 (line in Coconut source)
    return [bs[:i] for i in range(len(bs) + 1)]  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inits)  #500 (line in Coconut source)


def tails(bs: bytes) -> T.List[bytes]:  #507 (line in Coconut source)
    """
    tails :: ByteString -> [ByteString]
    """  #510 (line in Coconut source)
    return [bs[i:] for i in range(len(bs) + 1)]  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails)  #507 (line in Coconut source)


@_coconut_tco  #514 (line in Coconut source)
def stripPrefix(prefix: bytes, bs: bytes) -> Maybe[bytes]:  #514 (line in Coconut source)
    """
    stripPrefix :: ByteString -> ByteString -> Maybe ByteString
    """  #517 (line in Coconut source)
    if bs.startswith(prefix):  #518 (line in Coconut source)
        return _coconut_tail_call_of(Just)(bs[len(prefix):])  #518 (line in Coconut source)
    return nothing  #518 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripPrefix)  #514 (line in Coconut source)


@_coconut_tco  #521 (line in Coconut source)
def stripSuffix(suffix: bytes, bs: bytes) -> Maybe[bytes]:  #521 (line in Coconut source)
    """
    stripSuffix :: ByteString -> ByteString -> Maybe ByteString
    """  #524 (line in Coconut source)
    if bs.endswith(suffix):  #525 (line in Coconut source)
        return _coconut_tail_call_of(Just)(bs[:len(bs) - len(suffix)])  #525 (line in Coconut source)
    return nothing  #525 (line in Coconut source)


# Breaking into many substrings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripSuffix)  #521 (line in Coconut source)


@_coconut_tco  #531 (line in Coconut source)
def split(w: int, bs: bytes) -> T.List[bytes]:  #531 (line in Coconut source)
    """
    split :: Word8 -> ByteString -> [ByteString]
    -- splits at every occurrence of w (the empty string splits to [])
    """  #535 (line in Coconut source)
    if bs:  #536 (line in Coconut source)
        return _coconut_tail_call_of(bs.split)(singleton(w))  #536 (line in Coconut source)
    return []  #536 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #531 (line in Coconut source)


def splitWith(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> T.List[bytes]:  #539 (line in Coconut source)
    """
    splitWith :: (Word8 -> Bool) -> ByteString -> [ByteString]
    """  #542 (line in Coconut source)
    _coconut_where_cuts_0 = [k for k, w in enumerate(bs) if pred(w)]  #544 (line in Coconut source)


# Predicates:


    return [bs[i:j] for i, j in _builtins.zip(_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (0,), lambda: (k + 1 for k in _coconut_where_cuts_0)))), _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_where_cuts_0), lambda: (len(bs),)))))] if bs else []  #543 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitWith)  #539 (line in Coconut source)


@_coconut_tco  #550 (line in Coconut source)
def isPrefixOf(a: bytes, b: bytes) -> bool:  #550 (line in Coconut source)
    """
    isPrefixOf :: ByteString -> ByteString -> Bool
    """  #553 (line in Coconut source)
    return _coconut_tail_call_of(b.startswith)(a)  #554 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPrefixOf)  #550 (line in Coconut source)


@_coconut_tco  #557 (line in Coconut source)
def isSuffixOf(a: bytes, b: bytes) -> bool:  #557 (line in Coconut source)
    """
    isSuffixOf :: ByteString -> ByteString -> Bool
    """  #560 (line in Coconut source)
    return _coconut_tail_call_of(b.endswith)(a)  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSuffixOf)  #557 (line in Coconut source)


def isInfixOf(a: bytes, b: bytes) -> bool:  #564 (line in Coconut source)
    """
    isInfixOf :: ByteString -> ByteString -> Bool
    """  #567 (line in Coconut source)
    return a in b  #568 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isInfixOf)  #564 (line in Coconut source)


def isValidUtf8(bs: bytes) -> bool:  #571 (line in Coconut source)
    """
    isValidUtf8 :: ByteString -> Bool
    """  #574 (line in Coconut source)
    return (safe_call(bs.decode, "utf-8")).error is None  #575 (line in Coconut source)


# Searching:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isValidUtf8)  #571 (line in Coconut source)


def elem(w: int, bs: bytes) -> bool:  #581 (line in Coconut source)
    """
    elem :: Word8 -> ByteString -> Bool
    """  #584 (line in Coconut source)
    return w in bs  #585 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #581 (line in Coconut source)


def notElem(w: int, bs: bytes) -> bool:  #588 (line in Coconut source)
    """
    notElem :: Word8 -> ByteString -> Bool
    """  #591 (line in Coconut source)
    return w not in bs  #592 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem)  #588 (line in Coconut source)


def find(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> Maybe[int]:  #595 (line in Coconut source)
    """
    find :: (Word8 -> Bool) -> ByteString -> Maybe Word8
    """  #598 (line in Coconut source)
    return (fmap)(bs.__getitem__, findIndex(pred, bs))  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #595 (line in Coconut source)


def filter(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> bytes:  #602 (line in Coconut source)
    """
    filter :: (Word8 -> Bool) -> ByteString -> ByteString
    """  #605 (line in Coconut source)
    return bytes((w for w in bs if pred(w)))  #606 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #602 (line in Coconut source)


def partition(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #609 (line in Coconut source)
    """
    partition :: (Word8 -> Bool) -> ByteString -> (ByteString, ByteString)
    """  #612 (line in Coconut source)
    return (filter(pred, bs), filter(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), bs))  #613 (line in Coconut source)


# Indexing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #609 (line in Coconut source)


@_coconut_tco  #619 (line in Coconut source)
def index(bs: bytes, n: int) -> int:  #619 (line in Coconut source)
    """
    index :: ByteString -> Int -> Word8
    """  #622 (line in Coconut source)
    if 0 <= n < len(bs):  #623 (line in Coconut source)
        return bs[n]  #623 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"Data.ByteString.index: index {n} out of range")  #623 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #619 (line in Coconut source)


@_coconut_tco  #626 (line in Coconut source)
def indexMaybe(bs: bytes, n: int) -> Maybe[int]:  #626 (line in Coconut source)
    """
    indexMaybe :: ByteString -> Int -> Maybe Word8
    (!?) :: ByteString -> Int -> Maybe Word8
    """  #630 (line in Coconut source)
    if 0 <= n < len(bs):  #631 (line in Coconut source)
        return _coconut_tail_call_of(Just)(bs[n])  #631 (line in Coconut source)
    return nothing  #631 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indexMaybe)  #626 (line in Coconut source)


@_coconut_tco  #634 (line in Coconut source)
def elemIndex(w: int, bs: bytes) -> Maybe[int]:  #634 (line in Coconut source)
    """
    elemIndex :: Word8 -> ByteString -> Maybe Int
    """  #637 (line in Coconut source)
    _coconut_where_i_1 = bs.find(singleton(w))  #639 (line in Coconut source)


    if _coconut_where_i_1 >= 0:  #638 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_i_1)  #638 (line in Coconut source)
    return nothing  #638 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndex)  #634 (line in Coconut source)


@_coconut_tco  #642 (line in Coconut source)
def elemIndexEnd(w: int, bs: bytes) -> Maybe[int]:  #642 (line in Coconut source)
    """
    elemIndexEnd :: Word8 -> ByteString -> Maybe Int
    """  #645 (line in Coconut source)
    _coconut_where_i_2 = bs.rfind(singleton(w))  #647 (line in Coconut source)


    if _coconut_where_i_2 >= 0:  #646 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_i_2)  #646 (line in Coconut source)
    return nothing  #646 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndexEnd)  #642 (line in Coconut source)


@_coconut_tco  #650 (line in Coconut source)
def elemIndices(w: int, bs: bytes) -> T.List[int]:  #650 (line in Coconut source)
    """
    elemIndices :: Word8 -> ByteString -> [Int]
    """  #653 (line in Coconut source)
    return _coconut_tail_call_of(findIndices)(((lambda _: _ == w) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ == w)), bs)  #654 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndices)  #650 (line in Coconut source)


@_coconut_tco  #657 (line in Coconut source)
def findIndex(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> Maybe[int]:  #657 (line in Coconut source)
    """
    findIndex :: (Word8 -> Bool) -> ByteString -> Maybe Int
    """  #660 (line in Coconut source)
    _coconut_where_i_3 = _prefix_length(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), bs)  #662 (line in Coconut source)


    if _coconut_where_i_3 < len(bs):  #661 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_i_3)  #661 (line in Coconut source)
    return nothing  #661 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #657 (line in Coconut source)


@_coconut_tco  #665 (line in Coconut source)
def findIndexEnd(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> Maybe[int]:  #665 (line in Coconut source)
    """
    findIndexEnd :: (Word8 -> Bool) -> ByteString -> Maybe Int
    """  #668 (line in Coconut source)
    _coconut_where_i_4 = _prefix_length(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), reversed(bs))  #670 (line in Coconut source)


    if _coconut_where_i_4 < len(bs):  #669 (line in Coconut source)
        return _coconut_tail_call_of(Just)(len(bs) - 1 - _coconut_where_i_4)  #669 (line in Coconut source)
    return nothing  #669 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndexEnd)  #665 (line in Coconut source)


def findIndices(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> T.List[int]:  #673 (line in Coconut source)
    """
    findIndices :: (Word8 -> Bool) -> ByteString -> [Int]
    """  #676 (line in Coconut source)
    return [i for i, w in enumerate(bs) if pred(w)]  #677 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndices)  #673 (line in Coconut source)


@_coconut_tco  #680 (line in Coconut source)
def count(w: int, bs: bytes) -> int:  #680 (line in Coconut source)
    """
    count :: Word8 -> ByteString -> Int
    """  #683 (line in Coconut source)
    return _coconut_tail_call_of(bs.count)(singleton(w))  #684 (line in Coconut source)


# Zipping and unzipping:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #680 (line in Coconut source)


def zip(a: bytes, b: bytes) -> T.List[(_coconut.typing.Tuple[int, int])]:  #690 (line in Coconut source)
    """
    zip :: ByteString -> ByteString -> [(Word8, Word8)]
    """  #693 (line in Coconut source)
    return list(_builtins.zip(a, b))  #694 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip)  #690 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #697 (line in Coconut source)

def zipWith(func: _coconut.typing.Callable[[int, int], _coconut_typevar_A_4], a: bytes, b: bytes) -> T.List[_coconut_typevar_A_4]:  #697 (line in Coconut source)
    """
    zipWith :: (Word8 -> Word8 -> a) -> ByteString -> ByteString -> [a]
    """  #700 (line in Coconut source)
    return list(_builtins.map(func, a, b))  #701 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #697 (line in Coconut source)


def packZipWith(func: _coconut.typing.Callable[[int, int], int], a: bytes, b: bytes) -> bytes:  #704 (line in Coconut source)
    """
    packZipWith :: (Word8 -> Word8 -> Word8) -> ByteString -> ByteString -> ByteString
    """  #707 (line in Coconut source)
    return bytes(_builtins.map(func, a, b))  #708 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(packZipWith)  #704 (line in Coconut source)


def unzip(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, int])]) -> (_coconut.typing.Tuple[bytes, bytes]):  #711 (line in Coconut source)
    """
    unzip :: [(Word8, Word8)] -> (ByteString, ByteString)
    """  #714 (line in Coconut source)
    _coconut_where_ps_0 = list(pairs)  #716 (line in Coconut source)


# Ordered ByteStrings:


    return (bytes((a for a, _ in _coconut_where_ps_0)), bytes((b for _, b in _coconut_where_ps_0)))  #715 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip)  #711 (line in Coconut source)


def sort(bs: bytes) -> bytes:  #722 (line in Coconut source)
    """
    sort :: ByteString -> ByteString
    """  #725 (line in Coconut source)
    return bytes(sorted(bs))  #726 (line in Coconut source)


# Copying:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort)  #722 (line in Coconut source)


def copy(bs: bytes) -> bytes:  #732 (line in Coconut source)
    """
    copy :: ByteString -> ByteString
    -- bytes are immutable, so this returns bs
    """  #736 (line in Coconut source)
    return bs  #737 (line in Coconut source)


# Reading and writing (binary mode):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copy)  #732 (line in Coconut source)


def _read_bytes(path: str) -> bytes:  #743 (line in Coconut source)
    with open(path, "rb") as f:  #744 (line in Coconut source)
        return f.read()  #745 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_bytes)  #743 (line in Coconut source)


def _write_bytes(path: str, bs: bytes, mode: str) -> (_coconut.typing.Tuple[()]):  #748 (line in Coconut source)
    with open(path, mode) as f:  #749 (line in Coconut source)
        f.write(bs)  #750 (line in Coconut source)
    return ()  #751 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_bytes)  #748 (line in Coconut source)


@_coconut_tco  #754 (line in Coconut source)
def readFile(path: str) -> IO[bytes]:  #754 (line in Coconut source)
    """
    readFile :: FilePath -> IO ByteString
    """  #757 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _read_bytes(path))  #758 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFile)  #754 (line in Coconut source)


@_coconut_tco  #761 (line in Coconut source)
def writeFile(path: str, bs: bytes) -> IO[Unit]:  #761 (line in Coconut source)
    """
    writeFile :: FilePath -> ByteString -> IO ()
    """  #764 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write_bytes(path, bs, "wb"))  #765 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeFile)  #761 (line in Coconut source)


@_coconut_tco  #768 (line in Coconut source)
def appendFile(path: str, bs: bytes) -> IO[Unit]:  #768 (line in Coconut source)
    """
    appendFile :: FilePath -> ByteString -> IO ()
    """  #771 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write_bytes(path, bs, "ab"))  #772 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appendFile)  #768 (line in Coconut source)


def _binary(handle: T.Any) -> T.Any:  #775 (line in Coconut source)
# a text handle's underlying binary buffer (a binary handle is its own)
    return handle.buffer if (hasattr)(handle, "buffer") else handle  #777 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_binary)  #775 (line in Coconut source)


@_coconut_tco  #780 (line in Coconut source)
def hGet(handle: T.Any, n: int) -> IO[bytes]:  #780 (line in Coconut source)
    """
    hGet :: Handle -> Int -> IO ByteString
    -- reads up to n bytes (fewer only at the end of the file)
    """  #784 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _binary(handle).read(n))  #785 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGet)  #780 (line in Coconut source)


@_coconut_tco  #788 (line in Coconut source)
def hGetSome(handle: T.Any, n: int) -> IO[bytes]:  #788 (line in Coconut source)
    """
    hGetSome :: Handle -> Int -> IO ByteString
    -- reads up to n bytes, returning as soon as any are available
    """  #792 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ((lambda h: h.read1(n) if (hasattr)(h, "read1") else h.read(n)))(_binary(handle)))  #793 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetSome)  #788 (line in Coconut source)


@_coconut_tco  #796 (line in Coconut source)
def hGetLine(handle: T.Any) -> IO[bytes]:  #796 (line in Coconut source)
    """
    hGetLine :: Handle -> IO ByteString
    """  #799 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (_get_line)(_binary(handle).readline()))  #800 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetLine)  #796 (line in Coconut source)


@_coconut_tco  #803 (line in Coconut source)
def _get_line(line: bytes) -> bytes:  #803 (line in Coconut source)
    if line:  #804 (line in Coconut source)
        return _coconut_tail_call_of(line.removesuffix)(b"\n")  #804 (line in Coconut source)
    return _coconut_tail_call_of(error)("Data.ByteString.hGetLine: end of file")  #804 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_line)  #803 (line in Coconut source)


@_coconut_tco  #807 (line in Coconut source)
def hGetContents(handle: T.Any) -> IO[bytes]:  #807 (line in Coconut source)
    """
    hGetContents :: Handle -> IO ByteString
    """  #810 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _binary(handle).read())  #811 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetContents)  #807 (line in Coconut source)


@_coconut_tco  #814 (line in Coconut source)
def hPut(handle: T.Any, bs: bytes) -> IO[Unit]:  #814 (line in Coconut source)
    """
    hPut :: Handle -> ByteString -> IO ()
    """  #817 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ident((), side_effect=lambda _: _binary(handle).write(bs)))  #818 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPut)  #814 (line in Coconut source)


hPutStr = hPut  #821 (line in Coconut source)


@_coconut_tco  #824 (line in Coconut source)
def putStr(bs: bytes) -> IO[Unit]:  #824 (line in Coconut source)
    """
    putStr :: ByteString -> IO ()
    """  #827 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ident((), side_effect=lambda _: (_sys.stdout.buffer.write(bs) if (__coconut_none_coalesce_0__ := _sys.stdout.flush()) is None else __coconut_none_coalesce_0__)))  #828 (line in Coconut source)


#: getLine :: IO ByteString
if not TYPE_CHECKING: _coconut_lazy_annotate_def(putStr)  #824 (line in Coconut source)


getLine: IO[bytes] = IO(lambda: _sys.stdin.buffer.readline().removesuffix(b"\n"))  #832 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #832 (line in Coconut source)

#: getContents :: IO ByteString
getContents: IO[bytes] = IO(lambda: _sys.stdin.buffer.read())  #835 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #835 (line in Coconut source)


@_coconut_tco  #838 (line in Coconut source)
def interact(func: _coconut.typing.Callable[[bytes], bytes]) -> IO[Unit]:  #838 (line in Coconut source)
    """
    interact :: (ByteString -> ByteString) -> IO ()
    """  #841 (line in Coconut source)
    return _coconut_tail_call_of(getContents.__bind__)(_coconut_base_compose(func, (putStr, 0, False)))  #842 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interact)  #838 (line in Coconut source)


@_coconut_tco  #845 (line in Coconut source)
def fromFilePath(path: str) -> IO[bytes]:  #845 (line in Coconut source)
    """
    fromFilePath :: FilePath -> IO ByteString
    -- the bytes that a path has in the file system
    """  #849 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.fsencode(path))  #850 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromFilePath)  #845 (line in Coconut source)


@_coconut_tco  #853 (line in Coconut source)
def toFilePath(bs: bytes) -> IO[str]:  #853 (line in Coconut source)
    """
    toFilePath :: ByteString -> IO FilePath
    """  #856 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.fsdecode(bs))  #857 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toFilePath)  #853 (line in Coconut source)


@_coconut_tco  #860 (line in Coconut source)
def _nonEmpty(xs: T.List[bytes]) -> NonEmpty[bytes]:  #860 (line in Coconut source)
    return _coconut_tail_call_of(NonEmpty)(xs[0], xs[1:])  #860 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonEmpty)  #860 (line in Coconut source)


@_coconut_tco  #863 (line in Coconut source)
def initsNE(bs: bytes) -> NonEmpty[bytes]:  #863 (line in Coconut source)
    """
    initsNE :: ByteString -> NonEmpty ByteString
    """  #866 (line in Coconut source)
    return _coconut_tail_call_of(_nonEmpty)(inits(bs))  #867 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initsNE)  #863 (line in Coconut source)


@_coconut_tco  #870 (line in Coconut source)
def tailsNE(bs: bytes) -> NonEmpty[bytes]:  #870 (line in Coconut source)
    """
    tailsNE :: ByteString -> NonEmpty ByteString
    """  #873 (line in Coconut source)
    return _coconut_tail_call_of(_nonEmpty)(tails(bs))  #874 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tailsNE)  #870 (line in Coconut source)


def _get_nonblocking(raw: T.Any, n: int) -> bytes:  #877 (line in Coconut source)
# what's buffered, plus one read that can't wait for more
    fd, was_blocking = raw.fileno(), _os.get_blocking(raw.fileno())  #879 (line in Coconut source)
    _os.set_blocking(fd, False)  #880 (line in Coconut source)
    try:  #881 (line in Coconut source)
        return raw.read1(n) or b""  #882 (line in Coconut source)
    except BlockingIOError:  #883 (line in Coconut source)
        return b""  #884 (line in Coconut source)
    finally:  #885 (line in Coconut source)
        _os.set_blocking(fd, was_blocking)  #886 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_nonblocking)  #877 (line in Coconut source)


@_coconut_tco  #889 (line in Coconut source)
def hGetNonBlocking(handle: T.Any, n: int) -> IO[bytes]:  #889 (line in Coconut source)
    """
    hGetNonBlocking :: Handle -> Int -> IO ByteString
    -- reads up to n bytes, without waiting for any that aren't available yet
    """  #893 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _get_nonblocking(_binary(handle), n))  #894 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetNonBlocking)  #889 (line in Coconut source)


__all__ = [  #897 (line in Coconut source)
    "ByteString",  #898 (line in Coconut source)
    "StrictByteString",  #899 (line in Coconut source)
    "LazyByteString",  #900 (line in Coconut source)
    "Word8",  #901 (line in Coconut source)
    "empty",  #902 (line in Coconut source)
    "singleton",  #903 (line in Coconut source)
    "pack",  #904 (line in Coconut source)
    "unpack",  #905 (line in Coconut source)
    "fromStrict",  #906 (line in Coconut source)
    "toStrict",  #907 (line in Coconut source)
    "cons",  #908 (line in Coconut source)
    "snoc",  #909 (line in Coconut source)
    "append",  #910 (line in Coconut source)
    "head",  #911 (line in Coconut source)
    "uncons",  #912 (line in Coconut source)
    "unsnoc",  #913 (line in Coconut source)
    "last",  #914 (line in Coconut source)
    "tail",  #915 (line in Coconut source)
    "init",  #916 (line in Coconut source)
    "null",  #917 (line in Coconut source)
    "length",  #918 (line in Coconut source)
    "map",  #919 (line in Coconut source)
    "reverse",  #920 (line in Coconut source)
    "intersperse",  #921 (line in Coconut source)
    "intercalate",  #922 (line in Coconut source)
    "transpose",  #923 (line in Coconut source)
    "foldl",  #924 (line in Coconut source)
    "foldl_",  #925 (line in Coconut source)
    "foldl1",  #926 (line in Coconut source)
    "foldl1_",  #927 (line in Coconut source)
    "foldr",  #928 (line in Coconut source)
    "foldr_",  #929 (line in Coconut source)
    "foldr1",  #930 (line in Coconut source)
    "foldr1_",  #931 (line in Coconut source)
    "concat",  #932 (line in Coconut source)
    "concatMap",  #933 (line in Coconut source)
    "any",  #934 (line in Coconut source)
    "all",  #935 (line in Coconut source)
    "maximum",  #936 (line in Coconut source)
    "minimum",  #937 (line in Coconut source)
    "scanl",  #938 (line in Coconut source)
    "scanl1",  #939 (line in Coconut source)
    "scanr",  #940 (line in Coconut source)
    "scanr1",  #941 (line in Coconut source)
    "mapAccumL",  #942 (line in Coconut source)
    "mapAccumR",  #943 (line in Coconut source)
    "replicate",  #944 (line in Coconut source)
    "unfoldr",  #945 (line in Coconut source)
    "unfoldrN",  #946 (line in Coconut source)
    "take",  #947 (line in Coconut source)
    "takeEnd",  #948 (line in Coconut source)
    "drop",  #949 (line in Coconut source)
    "dropEnd",  #950 (line in Coconut source)
    "splitAt",  #951 (line in Coconut source)
    "takeWhile",  #952 (line in Coconut source)
    "takeWhileEnd",  #953 (line in Coconut source)
    "dropWhile",  #954 (line in Coconut source)
    "dropWhileEnd",  #955 (line in Coconut source)
    "strip",  #956 (line in Coconut source)
    "span",  #957 (line in Coconut source)
    "spanEnd",  #958 (line in Coconut source)
    "break_",  #959 (line in Coconut source)
    "breakEnd",  #960 (line in Coconut source)
    "breakSubstring",  #961 (line in Coconut source)
    "group",  #962 (line in Coconut source)
    "groupBy",  #963 (line in Coconut source)
    "inits",  #964 (line in Coconut source)
    "tails",  #965 (line in Coconut source)
    "stripPrefix",  #966 (line in Coconut source)
    "stripSuffix",  #967 (line in Coconut source)
    "split",  #968 (line in Coconut source)
    "splitWith",  #969 (line in Coconut source)
    "isPrefixOf",  #970 (line in Coconut source)
    "isSuffixOf",  #971 (line in Coconut source)
    "isInfixOf",  #972 (line in Coconut source)
    "isValidUtf8",  #973 (line in Coconut source)
    "elem",  #974 (line in Coconut source)
    "notElem",  #975 (line in Coconut source)
    "find",  #976 (line in Coconut source)
    "filter",  #977 (line in Coconut source)
    "partition",  #978 (line in Coconut source)
    "index",  #979 (line in Coconut source)
    "indexMaybe",  #980 (line in Coconut source)
    "elemIndex",  #981 (line in Coconut source)
    "elemIndexEnd",  #982 (line in Coconut source)
    "elemIndices",  #983 (line in Coconut source)
    "findIndex",  #984 (line in Coconut source)
    "findIndexEnd",  #985 (line in Coconut source)
    "findIndices",  #986 (line in Coconut source)
    "count",  #987 (line in Coconut source)
    "zip",  #988 (line in Coconut source)
    "zipWith",  #989 (line in Coconut source)
    "packZipWith",  #990 (line in Coconut source)
    "unzip",  #991 (line in Coconut source)
    "sort",  #992 (line in Coconut source)
    "copy",  #993 (line in Coconut source)
    "readFile",  #994 (line in Coconut source)
    "writeFile",  #995 (line in Coconut source)
    "appendFile",  #996 (line in Coconut source)
    "hGet",  #997 (line in Coconut source)
    "hGetSome",  #998 (line in Coconut source)
    "hGetLine",  #999 (line in Coconut source)
    "hGetContents",  #1000 (line in Coconut source)
    "hPut",  #1001 (line in Coconut source)
    "hPutStr",  #1002 (line in Coconut source)
    "putStr",  #1003 (line in Coconut source)
    "getLine",  #1004 (line in Coconut source)
    "getContents",  #1005 (line in Coconut source)
    "interact",  #1006 (line in Coconut source)
    "fromFilePath",  #1007 (line in Coconut source)
    "toFilePath",  #1008 (line in Coconut source)
    "initsNE",  #1009 (line in Coconut source)
    "tailsNE",  #1010 (line in Coconut source)
    "hGetNonBlocking", "_coconut_op_U21_U3f"]  #1011 (line in Coconut source)
