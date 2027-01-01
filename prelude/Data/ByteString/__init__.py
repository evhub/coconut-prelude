#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc67d22f5

# Compiled with Coconut version 3.4.0-post_dev137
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
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, isinstance, issubclass, max, min, reversed, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



import builtins as _builtins  #19 (line in Coconut source)
import os as _os  #20 (line in Coconut source)
import sys as _sys  #21 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    import typing as T  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    try:  #22 (line in Coconut source)
        T = _coconut.typing  #22 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #22 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #22 (line in Coconut source)
from itertools import accumulate as _accumulate  #23 (line in Coconut source)

from prelude.base.types import Unit  #25 (line in Coconut source)
from prelude.base.types import Maybe  #25 (line in Coconut source)
from prelude.base.types import Just  #25 (line in Coconut source)
from prelude.base.types import nothing  #25 (line in Coconut source)
from prelude.base.types import maybe  #25 (line in Coconut source)
from prelude.base.types import error  #25 (line in Coconut source)
from prelude.base.io import IO  #26 (line in Coconut source)
from prelude.base.operators import _coconut_op_U21_U3f  #27 (line in Coconut source)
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
    _coconut_where_steps_0: T.List[T.Any] = list(  #317 (line in Coconut source)
        _accumulate(bs, lambda state, w: func(state[0], w), initial=(acc, 0)))  #318 (line in Coconut source)


    return (_coconut_where_steps_0[-1][0], bytes((w for _, w in _coconut_where_steps_0[1:])))  #316 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumL)  #312 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #322 (line in Coconut source)

def mapAccumR(func: _coconut.typing.Callable[[_coconut_typevar_A_3, int], (_coconut.typing.Tuple[_coconut_typevar_A_3, int])], acc: _coconut_typevar_A_3, bs: bytes) -> (_coconut.typing.Tuple[_coconut_typevar_A_3, bytes]):  #322 (line in Coconut source)
    """
    mapAccumR :: (acc -> Word8 -> (acc, Word8)) -> acc -> ByteString -> (acc, ByteString)
    """  #325 (line in Coconut source)
    _coconut_where_final_0, _coconut_where_mapped_0 = mapAccumL(func, acc, reverse(bs))  #327 (line in Coconut source)


    return (_coconut_where_final_0, reverse(_coconut_where_mapped_0))  #326 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumR)  #322 (line in Coconut source)


def replicate(n: int, w: int) -> bytes:  #330 (line in Coconut source)
    """
    replicate :: Int -> Word8 -> ByteString
    """  #333 (line in Coconut source)
    return singleton(w) * max(n, 0)  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #330 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #337 (line in Coconut source)

def unfoldr(func: _coconut.typing.Callable[[_coconut_typevar_B_0], Maybe[(_coconut.typing.Tuple[int, _coconut_typevar_B_0])]], seed: _coconut_typevar_B_0) -> bytes:  #337 (line in Coconut source)
    """
    unfoldr :: (a -> Maybe (Word8, a)) -> a -> ByteString
    """  #340 (line in Coconut source)
    return (bytes)(unfold(lambda b: maybe(None, ident, func(b)), seed))  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #337 (line in Coconut source)


_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #344 (line in Coconut source)

def unfoldrN(n: int, func: _coconut.typing.Callable[[_coconut_typevar_B_1], Maybe[(_coconut.typing.Tuple[int, _coconut_typevar_B_1])]], seed: _coconut_typevar_B_1) -> (_coconut.typing.Tuple[bytes, Maybe[_coconut_typevar_B_1]]):  #344 (line in Coconut source)
    """
    unfoldrN :: Int -> (a -> Maybe (Word8, a)) -> a -> (ByteString, Maybe a)
    -- at most n elements, and Just(the seed to continue from), or Nothing
    --  if func stopped first
    """  #349 (line in Coconut source)
    _coconut_where_steps_1: T.List[T.Any] = (  #354 (line in Coconut source)
        (list)(  #360 (line in Coconut source)
        (takewhile)(((lambda _: (isinstance)(_, Just)) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: (isinstance)(_, Just))),  #359 (line in Coconut source)
        _coconut_iter_getitem(iterate(  #355 (line in Coconut source)
            lambda step: func(step.x[1]) if (isinstance)(step, Just) else step,  #356 (line in Coconut source)
            Just((0, seed))), _coconut.slice(1,  #357 (line in Coconut source)
        max(n, 0) + 1)))))  #358 (line in Coconut source)


    # Substrings:


    return (  #350 (line in Coconut source)
        bytes((step.x[0] for step in _coconut_where_steps_1)),  #351 (line in Coconut source)
        Just(seed) if n <= 0 else Just(_coconut_where_steps_1[-1].x[1]) if len(_coconut_where_steps_1) == n else nothing)  #352 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldrN)  #344 (line in Coconut source)


def take(n: int, bs: bytes) -> bytes:  #367 (line in Coconut source)
    """
    take :: Int -> ByteString -> ByteString
    """  #370 (line in Coconut source)
    return bs[:max(n, 0)]  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #367 (line in Coconut source)


def takeEnd(n: int, bs: bytes) -> bytes:  #374 (line in Coconut source)
    """
    takeEnd :: Int -> ByteString -> ByteString
    """  #377 (line in Coconut source)
    return bs[len(bs) - n:] if n < len(bs) else bs if n > 0 else b""  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeEnd)  #374 (line in Coconut source)


def drop(n: int, bs: bytes) -> bytes:  #381 (line in Coconut source)
    """
    drop :: Int -> ByteString -> ByteString
    """  #384 (line in Coconut source)
    return bs[max(n, 0):]  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #381 (line in Coconut source)


def dropEnd(n: int, bs: bytes) -> bytes:  #388 (line in Coconut source)
    """
    dropEnd :: Int -> ByteString -> ByteString
    """  #391 (line in Coconut source)
    return bs[:max(0, len(bs) - n)] if n > 0 else bs  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropEnd)  #388 (line in Coconut source)


def splitAt(n: int, bs: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #395 (line in Coconut source)
    """
    splitAt :: Int -> ByteString -> (ByteString, ByteString)
    """  #398 (line in Coconut source)
    return (take(n, bs), drop(n, bs))  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #395 (line in Coconut source)


def _prefix_length(pred: _coconut.typing.Callable[[int], bool], ws: _coconut.typing.Iterable[int]) -> int:  #402 (line in Coconut source)
    return sum((1 for _ in takewhile(pred, ws)))  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prefix_length)  #402 (line in Coconut source)


def takeWhile(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> bytes:  #406 (line in Coconut source)
    """
    takeWhile :: (Word8 -> Bool) -> ByteString -> ByteString
    """  #409 (line in Coconut source)
    return bs[:_prefix_length(pred, bs)]  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #406 (line in Coconut source)


def takeWhileEnd(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> bytes:  #413 (line in Coconut source)
    """
    takeWhileEnd :: (Word8 -> Bool) -> ByteString -> ByteString
    """  #416 (line in Coconut source)
    return bs[len(bs) - _prefix_length(pred, reversed(bs)):]  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileEnd)  #413 (line in Coconut source)


def dropWhile(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> bytes:  #420 (line in Coconut source)
    """
    dropWhile :: (Word8 -> Bool) -> ByteString -> ByteString
    """  #423 (line in Coconut source)
    return bs[_prefix_length(pred, bs):]  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #420 (line in Coconut source)


def dropWhileEnd(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> bytes:  #427 (line in Coconut source)
    """
    dropWhileEnd :: (Word8 -> Bool) -> ByteString -> ByteString
    """  #430 (line in Coconut source)
    return bs[:len(bs) - _prefix_length(pred, reversed(bs))]  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileEnd)  #427 (line in Coconut source)


@_coconut_tco  #434 (line in Coconut source)
def strip(bs: bytes) -> bytes:  #434 (line in Coconut source)
    """
    strip :: ByteString -> ByteString
    -- drops ASCII whitespace from both ends
    """  #438 (line in Coconut source)
    return _coconut_tail_call_of(bs.strip)()  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strip)  #434 (line in Coconut source)


@_coconut_tco  #442 (line in Coconut source)
def span(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #442 (line in Coconut source)
    """
    span :: (Word8 -> Bool) -> ByteString -> (ByteString, ByteString)
    """  #445 (line in Coconut source)
    return _coconut_tail_call_of(splitAt)(_prefix_length(pred, bs), bs)  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #442 (line in Coconut source)


@_coconut_tco  #449 (line in Coconut source)
def spanEnd(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #449 (line in Coconut source)
    """
    spanEnd :: (Word8 -> Bool) -> ByteString -> (ByteString, ByteString)
    -- span from the end: (the rest, the longest suffix satisfying pred)
    """  #453 (line in Coconut source)
    return _coconut_tail_call_of(splitAt)(len(bs) - _prefix_length(pred, reversed(bs)), bs)  #454 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanEnd)  #449 (line in Coconut source)


@_coconut_tco  #457 (line in Coconut source)
def break_(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #457 (line in Coconut source)
    """
    break :: (Word8 -> Bool) -> ByteString -> (ByteString, ByteString)
    """  #460 (line in Coconut source)
    return _coconut_tail_call_of(span)(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), bs)  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(break_)  #457 (line in Coconut source)


@_coconut_tco  #464 (line in Coconut source)
def breakEnd(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #464 (line in Coconut source)
    """
    breakEnd :: (Word8 -> Bool) -> ByteString -> (ByteString, ByteString)
    """  #467 (line in Coconut source)
    return _coconut_tail_call_of(spanEnd)(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), bs)  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakEnd)  #464 (line in Coconut source)


@_coconut_tco  #471 (line in Coconut source)
def breakSubstring(needle: bytes, haystack: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #471 (line in Coconut source)
    """
    breakSubstring :: ByteString -> ByteString -> (ByteString, ByteString)
    -- splits at the first occurrence of needle (the second part starts
    --  with it, or is empty if there's none)
    """  #476 (line in Coconut source)
    _coconut_where_i_0 = haystack.find(needle)  #478 (line in Coconut source)


    return _coconut_tail_call_of(splitAt)(_coconut_where_i_0 if _coconut_where_i_0 >= 0 else len(haystack), haystack)  #477 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakSubstring)  #471 (line in Coconut source)


def groupBy(eq: _coconut.typing.Callable[[int, int], bool], bs: bytes) -> T.List[bytes]:  #481 (line in Coconut source)
    """
    groupBy :: (Word8 -> Word8 -> Bool) -> ByteString -> [ByteString]
    -- each group runs while eq(first element of the group, w)
    """  #485 (line in Coconut source)
    return (  #486 (line in Coconut source)
        (list)(  #490 (line in Coconut source)
        (fmap)(lambda rest: rest[:_group_length(eq, rest)],  #489 (line in Coconut source)
        (takewhile)(bool,  #488 (line in Coconut source)
        iterate(lambda rest: rest[_group_length(eq, rest):], bs)))))  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #481 (line in Coconut source)


def _group_length(eq: _coconut.typing.Callable[[int, int], bool], bs: bytes) -> int:  #494 (line in Coconut source)
    return 1 + _prefix_length(_coconut_partial(eq, bs[0]), bs[1:])  #495 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_group_length)  #494 (line in Coconut source)


@_coconut_tco  #498 (line in Coconut source)
def group(bs: bytes) -> T.List[bytes]:  #498 (line in Coconut source)
    """
    group :: ByteString -> [ByteString]
    """  #501 (line in Coconut source)
    return _coconut_tail_call_of(groupBy)((_coconut.operator.eq), bs)  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group)  #498 (line in Coconut source)


def inits(bs: bytes) -> T.List[bytes]:  #505 (line in Coconut source)
    """
    inits :: ByteString -> [ByteString]
    """  #508 (line in Coconut source)
    return [bs[:i] for i in range(len(bs) + 1)]  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inits)  #505 (line in Coconut source)


def tails(bs: bytes) -> T.List[bytes]:  #512 (line in Coconut source)
    """
    tails :: ByteString -> [ByteString]
    """  #515 (line in Coconut source)
    return [bs[i:] for i in range(len(bs) + 1)]  #516 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails)  #512 (line in Coconut source)


@_coconut_tco  #519 (line in Coconut source)
def stripPrefix(prefix: bytes, bs: bytes) -> Maybe[bytes]:  #519 (line in Coconut source)
    """
    stripPrefix :: ByteString -> ByteString -> Maybe ByteString
    """  #522 (line in Coconut source)
    if bs.startswith(prefix):  #523 (line in Coconut source)
        return _coconut_tail_call_of(Just)(bs[len(prefix):])  #523 (line in Coconut source)
    return nothing  #523 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripPrefix)  #519 (line in Coconut source)


@_coconut_tco  #526 (line in Coconut source)
def stripSuffix(suffix: bytes, bs: bytes) -> Maybe[bytes]:  #526 (line in Coconut source)
    """
    stripSuffix :: ByteString -> ByteString -> Maybe ByteString
    """  #529 (line in Coconut source)
    if bs.endswith(suffix):  #530 (line in Coconut source)
        return _coconut_tail_call_of(Just)(bs[:len(bs) - len(suffix)])  #530 (line in Coconut source)
    return nothing  #530 (line in Coconut source)


# Breaking into many substrings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripSuffix)  #526 (line in Coconut source)


@_coconut_tco  #536 (line in Coconut source)
def split(w: int, bs: bytes) -> T.List[bytes]:  #536 (line in Coconut source)
    """
    split :: Word8 -> ByteString -> [ByteString]
    -- splits at every occurrence of w (the empty string splits to [])
    """  #540 (line in Coconut source)
    if bs:  #541 (line in Coconut source)
        return _coconut_tail_call_of(bs.split)(singleton(w))  #541 (line in Coconut source)
    return []  #541 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #536 (line in Coconut source)


def splitWith(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> T.List[bytes]:  #544 (line in Coconut source)
    """
    splitWith :: (Word8 -> Bool) -> ByteString -> [ByteString]
    """  #547 (line in Coconut source)
    _coconut_where_cuts_0 = [k for k, w in enumerate(bs) if pred(w)]  #556 (line in Coconut source)


    # Predicates:


    return ([  #548 (line in Coconut source)
            bs[i:j]  #550 (line in Coconut source)
            for i, j in _builtins.zip(_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: (0,), lambda: (k + 1 for k in _coconut_where_cuts_0)))), _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_where_cuts_0), lambda: (len(bs),)))))]  #551 (line in Coconut source)
        if bs  #553 (line in Coconut source)
        else [])  #554 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitWith)  #544 (line in Coconut source)


@_coconut_tco  #562 (line in Coconut source)
def isPrefixOf(a: bytes, b: bytes) -> bool:  #562 (line in Coconut source)
    """
    isPrefixOf :: ByteString -> ByteString -> Bool
    """  #565 (line in Coconut source)
    return _coconut_tail_call_of(b.startswith)(a)  #566 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPrefixOf)  #562 (line in Coconut source)


@_coconut_tco  #569 (line in Coconut source)
def isSuffixOf(a: bytes, b: bytes) -> bool:  #569 (line in Coconut source)
    """
    isSuffixOf :: ByteString -> ByteString -> Bool
    """  #572 (line in Coconut source)
    return _coconut_tail_call_of(b.endswith)(a)  #573 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSuffixOf)  #569 (line in Coconut source)


def isInfixOf(a: bytes, b: bytes) -> bool:  #576 (line in Coconut source)
    """
    isInfixOf :: ByteString -> ByteString -> Bool
    """  #579 (line in Coconut source)
    return a in b  #580 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isInfixOf)  #576 (line in Coconut source)


def isValidUtf8(bs: bytes) -> bool:  #583 (line in Coconut source)
    """
    isValidUtf8 :: ByteString -> Bool
    """  #586 (line in Coconut source)
    return (safe_call(bs.decode, "utf-8")).error is None  #587 (line in Coconut source)


# Searching:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isValidUtf8)  #583 (line in Coconut source)


def elem(w: int, bs: bytes) -> bool:  #593 (line in Coconut source)
    """
    elem :: Word8 -> ByteString -> Bool
    """  #596 (line in Coconut source)
    return w in bs  #597 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #593 (line in Coconut source)


def notElem(w: int, bs: bytes) -> bool:  #600 (line in Coconut source)
    """
    notElem :: Word8 -> ByteString -> Bool
    """  #603 (line in Coconut source)
    return w not in bs  #604 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem)  #600 (line in Coconut source)


def find(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> Maybe[int]:  #607 (line in Coconut source)
    """
    find :: (Word8 -> Bool) -> ByteString -> Maybe Word8
    """  #610 (line in Coconut source)
    return (fmap)(bs.__getitem__, findIndex(pred, bs))  #611 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #607 (line in Coconut source)


def filter(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> bytes:  #614 (line in Coconut source)
    """
    filter :: (Word8 -> Bool) -> ByteString -> ByteString
    """  #617 (line in Coconut source)
    return bytes((w for w in bs if pred(w)))  #618 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #614 (line in Coconut source)


def partition(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #621 (line in Coconut source)
    """
    partition :: (Word8 -> Bool) -> ByteString -> (ByteString, ByteString)
    """  #624 (line in Coconut source)
    return (filter(pred, bs), filter(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), bs))  #625 (line in Coconut source)


# Indexing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #621 (line in Coconut source)


@_coconut_tco  #631 (line in Coconut source)
def index(bs: bytes, n: int) -> int:  #631 (line in Coconut source)
    """
    index :: ByteString -> Int -> Word8
    """  #634 (line in Coconut source)
    if 0 <= n < len(bs):  #637 (line in Coconut source)
        return bs[n]  #636 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"Data.ByteString.index: index {n} out of range")  #638 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #631 (line in Coconut source)


@_coconut_tco  #642 (line in Coconut source)
def indexMaybe(bs: bytes, n: int) -> Maybe[int]:  #642 (line in Coconut source)
    """
    indexMaybe :: ByteString -> Int -> Maybe Word8
    (!?) :: ByteString -> Int -> Maybe Word8
    """  #646 (line in Coconut source)
    if 0 <= n < len(bs):  #647 (line in Coconut source)
        return _coconut_tail_call_of(Just)(bs[n])  #647 (line in Coconut source)
    return nothing  #647 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indexMaybe)  #642 (line in Coconut source)


@_coconut_tco  #650 (line in Coconut source)
def elemIndex(w: int, bs: bytes) -> Maybe[int]:  #650 (line in Coconut source)
    """
    elemIndex :: Word8 -> ByteString -> Maybe Int
    """  #653 (line in Coconut source)
    _coconut_where_i_1 = bs.find(singleton(w))  #655 (line in Coconut source)


    if _coconut_where_i_1 >= 0:  #654 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_i_1)  #654 (line in Coconut source)
    return nothing  #654 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndex)  #650 (line in Coconut source)


@_coconut_tco  #658 (line in Coconut source)
def elemIndexEnd(w: int, bs: bytes) -> Maybe[int]:  #658 (line in Coconut source)
    """
    elemIndexEnd :: Word8 -> ByteString -> Maybe Int
    """  #661 (line in Coconut source)
    _coconut_where_i_2 = bs.rfind(singleton(w))  #663 (line in Coconut source)


    if _coconut_where_i_2 >= 0:  #662 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_i_2)  #662 (line in Coconut source)
    return nothing  #662 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndexEnd)  #658 (line in Coconut source)


@_coconut_tco  #666 (line in Coconut source)
def elemIndices(w: int, bs: bytes) -> T.List[int]:  #666 (line in Coconut source)
    """
    elemIndices :: Word8 -> ByteString -> [Int]
    """  #669 (line in Coconut source)
    return _coconut_tail_call_of(findIndices)(((lambda _: _ == w) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ == w)), bs)  #670 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndices)  #666 (line in Coconut source)


@_coconut_tco  #673 (line in Coconut source)
def findIndex(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> Maybe[int]:  #673 (line in Coconut source)
    """
    findIndex :: (Word8 -> Bool) -> ByteString -> Maybe Int
    """  #676 (line in Coconut source)
    _coconut_where_i_3 = _prefix_length(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), bs)  #678 (line in Coconut source)


    if _coconut_where_i_3 < len(bs):  #677 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_i_3)  #677 (line in Coconut source)
    return nothing  #677 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #673 (line in Coconut source)


@_coconut_tco  #681 (line in Coconut source)
def findIndexEnd(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> Maybe[int]:  #681 (line in Coconut source)
    """
    findIndexEnd :: (Word8 -> Bool) -> ByteString -> Maybe Int
    """  #684 (line in Coconut source)
    _coconut_where_i_4 = _prefix_length(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), reversed(bs))  #686 (line in Coconut source)


    if _coconut_where_i_4 < len(bs):  #685 (line in Coconut source)
        return _coconut_tail_call_of(Just)(len(bs) - 1 - _coconut_where_i_4)  #685 (line in Coconut source)
    return nothing  #685 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndexEnd)  #681 (line in Coconut source)


def findIndices(pred: _coconut.typing.Callable[[int], bool], bs: bytes) -> T.List[int]:  #689 (line in Coconut source)
    """
    findIndices :: (Word8 -> Bool) -> ByteString -> [Int]
    """  #692 (line in Coconut source)
    return [i for i, w in enumerate(bs) if pred(w)]  #693 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndices)  #689 (line in Coconut source)


@_coconut_tco  #696 (line in Coconut source)
def count(w: int, bs: bytes) -> int:  #696 (line in Coconut source)
    """
    count :: Word8 -> ByteString -> Int
    """  #699 (line in Coconut source)
    return _coconut_tail_call_of(bs.count)(singleton(w))  #700 (line in Coconut source)


# Zipping and unzipping:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #696 (line in Coconut source)


def zip(a: bytes, b: bytes) -> T.List[(_coconut.typing.Tuple[int, int])]:  #706 (line in Coconut source)
    """
    zip :: ByteString -> ByteString -> [(Word8, Word8)]
    """  #709 (line in Coconut source)
    return list(_builtins.zip(a, b))  #710 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip)  #706 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #713 (line in Coconut source)

def zipWith(func: _coconut.typing.Callable[[int, int], _coconut_typevar_A_4], a: bytes, b: bytes) -> T.List[_coconut_typevar_A_4]:  #713 (line in Coconut source)
    """
    zipWith :: (Word8 -> Word8 -> a) -> ByteString -> ByteString -> [a]
    """  #716 (line in Coconut source)
    return list(_builtins.map(func, a, b))  #717 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #713 (line in Coconut source)


def packZipWith(func: _coconut.typing.Callable[[int, int], int], a: bytes, b: bytes) -> bytes:  #720 (line in Coconut source)
    """
    packZipWith :: (Word8 -> Word8 -> Word8) -> ByteString -> ByteString -> ByteString
    """  #723 (line in Coconut source)
    return bytes(_builtins.map(func, a, b))  #724 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(packZipWith)  #720 (line in Coconut source)


def unzip(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, int])]) -> (_coconut.typing.Tuple[bytes, bytes]):  #727 (line in Coconut source)
    """
    unzip :: [(Word8, Word8)] -> (ByteString, ByteString)
    """  #730 (line in Coconut source)
    _coconut_where_ps_0 = list(pairs)  #732 (line in Coconut source)


    # Ordered ByteStrings:


    return (bytes((a for a, _ in _coconut_where_ps_0)), bytes((b for _, b in _coconut_where_ps_0)))  #731 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip)  #727 (line in Coconut source)


def sort(bs: bytes) -> bytes:  #738 (line in Coconut source)
    """
    sort :: ByteString -> ByteString
    """  #741 (line in Coconut source)
    return bytes(sorted(bs))  #742 (line in Coconut source)


# Copying:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort)  #738 (line in Coconut source)


def copy(bs: bytes) -> bytes:  #748 (line in Coconut source)
    """
    copy :: ByteString -> ByteString
    -- bytes are immutable, so this returns bs
    """  #752 (line in Coconut source)
    return bs  #753 (line in Coconut source)


# Reading and writing (binary mode):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copy)  #748 (line in Coconut source)


def _read_bytes(path: str) -> bytes:  #759 (line in Coconut source)
    with open(path, "rb") as f:  #760 (line in Coconut source)
        return f.read()  #761 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_bytes)  #759 (line in Coconut source)


def _write_bytes(path: str, bs: bytes, mode: str) -> (_coconut.typing.Tuple[()]):  #764 (line in Coconut source)
    with open(path, mode) as f:  #765 (line in Coconut source)
        f.write(bs)  #766 (line in Coconut source)
    return ()  #767 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_bytes)  #764 (line in Coconut source)


@_coconut_tco  #770 (line in Coconut source)
def readFile(path: str) -> IO[bytes]:  #770 (line in Coconut source)
    """
    readFile :: FilePath -> IO ByteString
    """  #773 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _read_bytes(path))  #774 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFile)  #770 (line in Coconut source)


@_coconut_tco  #777 (line in Coconut source)
def writeFile(path: str, bs: bytes) -> IO[Unit]:  #777 (line in Coconut source)
    """
    writeFile :: FilePath -> ByteString -> IO ()
    """  #780 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write_bytes(path, bs, "wb"))  #781 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeFile)  #777 (line in Coconut source)


@_coconut_tco  #784 (line in Coconut source)
def appendFile(path: str, bs: bytes) -> IO[Unit]:  #784 (line in Coconut source)
    """
    appendFile :: FilePath -> ByteString -> IO ()
    """  #787 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write_bytes(path, bs, "ab"))  #788 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appendFile)  #784 (line in Coconut source)


def _binary(handle: T.Any) -> T.Any:  #791 (line in Coconut source)
    # a text handle's underlying binary buffer (a binary handle is its own)
    return handle.buffer if (hasattr)(handle, "buffer") else handle  #793 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_binary)  #791 (line in Coconut source)


@_coconut_tco  #796 (line in Coconut source)
def hGet(handle: T.Any, n: int) -> IO[bytes]:  #796 (line in Coconut source)
    """
    hGet :: Handle -> Int -> IO ByteString
    -- reads up to n bytes (fewer only at the end of the file)
    """  #800 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _binary(handle).read(n))  #801 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGet)  #796 (line in Coconut source)


@_coconut_tco  #804 (line in Coconut source)
def hGetSome(handle: T.Any, n: int) -> IO[bytes]:  #804 (line in Coconut source)
    """
    hGetSome :: Handle -> Int -> IO ByteString
    -- reads up to n bytes, returning as soon as any are available
    """  #808 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ((lambda h: h.read1(n) if (hasattr)(h, "read1") else h.read(n)))(_binary(handle)))  #809 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetSome)  #804 (line in Coconut source)


@_coconut_tco  #812 (line in Coconut source)
def hGetLine(handle: T.Any) -> IO[bytes]:  #812 (line in Coconut source)
    """
    hGetLine :: Handle -> IO ByteString
    """  #815 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (_get_line)(_binary(handle).readline()))  #816 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetLine)  #812 (line in Coconut source)


@_coconut_tco  #819 (line in Coconut source)
def _get_line(line: bytes) -> bytes:  #819 (line in Coconut source)
    if line:  #820 (line in Coconut source)
        return _coconut_tail_call_of(line.removesuffix)(b"\n")  #820 (line in Coconut source)
    return _coconut_tail_call_of(error)("Data.ByteString.hGetLine: end of file")  #820 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_line)  #819 (line in Coconut source)


@_coconut_tco  #823 (line in Coconut source)
def hGetContents(handle: T.Any) -> IO[bytes]:  #823 (line in Coconut source)
    """
    hGetContents :: Handle -> IO ByteString
    """  #826 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _binary(handle).read())  #827 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetContents)  #823 (line in Coconut source)


@_coconut_tco  #830 (line in Coconut source)
def hPut(handle: T.Any, bs: bytes) -> IO[Unit]:  #830 (line in Coconut source)
    """
    hPut :: Handle -> ByteString -> IO ()
    """  #833 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ident((), side_effect=lambda _: _binary(handle).write(bs)))  #834 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPut)  #830 (line in Coconut source)


hPutStr = hPut  #837 (line in Coconut source)


@_coconut_tco  #840 (line in Coconut source)
def putStr(bs: bytes) -> IO[Unit]:  #840 (line in Coconut source)
    """
    putStr :: ByteString -> IO ()
    """  #843 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #844 (line in Coconut source)
        lambda: ident(  #845 (line in Coconut source)
            (), side_effect=lambda _: ((__coconut_none_coalesce_0__ if (__coconut_none_coalesce_0__ := _sys.stdout.flush()) else _sys.stdout.buffer.write(bs) if __coconut_none_coalesce_0__ is None else __coconut_none_coalesce_0__) if TYPE_CHECKING else _sys.stdout.buffer.write(bs) if (__coconut_none_coalesce_0__ := _sys.stdout.flush()) is None else __coconut_none_coalesce_0__)))  #846 (line in Coconut source)


#: getLine :: IO ByteString
if not TYPE_CHECKING: _coconut_lazy_annotate_def(putStr)  #840 (line in Coconut source)


getLine: IO[bytes] = IO(lambda: _sys.stdin.buffer.readline().removesuffix(b"\n"))  #852 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #852 (line in Coconut source)

#: getContents :: IO ByteString
getContents: IO[bytes] = IO(lambda: _sys.stdin.buffer.read())  #855 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #855 (line in Coconut source)


@_coconut_tco  #858 (line in Coconut source)
def interact(func: _coconut.typing.Callable[[bytes], bytes]) -> IO[Unit]:  #858 (line in Coconut source)
    """
    interact :: (ByteString -> ByteString) -> IO ()
    """  #861 (line in Coconut source)
    return _coconut_tail_call_of(getContents.__bind__)(_coconut_base_compose(func, (putStr, 0, False)))  #862 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interact)  #858 (line in Coconut source)


@_coconut_tco  #865 (line in Coconut source)
def fromFilePath(path: str) -> IO[bytes]:  #865 (line in Coconut source)
    """
    fromFilePath :: FilePath -> IO ByteString
    -- the bytes that a path has in the file system
    """  #869 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.fsencode(path))  #870 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromFilePath)  #865 (line in Coconut source)


@_coconut_tco  #873 (line in Coconut source)
def toFilePath(bs: bytes) -> IO[str]:  #873 (line in Coconut source)
    """
    toFilePath :: ByteString -> IO FilePath
    """  #876 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os.fsdecode(bs))  #877 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toFilePath)  #873 (line in Coconut source)


@_coconut_tco  #880 (line in Coconut source)
def _nonEmpty(xs: T.List[bytes]) -> NonEmpty[bytes]:  #880 (line in Coconut source)
    return _coconut_tail_call_of(NonEmpty)(xs[0], xs[1:])  #880 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonEmpty)  #880 (line in Coconut source)


@_coconut_tco  #883 (line in Coconut source)
def initsNE(bs: bytes) -> NonEmpty[bytes]:  #883 (line in Coconut source)
    """
    initsNE :: ByteString -> NonEmpty ByteString
    """  #886 (line in Coconut source)
    return _coconut_tail_call_of(_nonEmpty)(inits(bs))  #887 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initsNE)  #883 (line in Coconut source)


@_coconut_tco  #890 (line in Coconut source)
def tailsNE(bs: bytes) -> NonEmpty[bytes]:  #890 (line in Coconut source)
    """
    tailsNE :: ByteString -> NonEmpty ByteString
    """  #893 (line in Coconut source)
    return _coconut_tail_call_of(_nonEmpty)(tails(bs))  #894 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tailsNE)  #890 (line in Coconut source)


def _get_nonblocking(raw: T.Any, n: int) -> bytes:  #897 (line in Coconut source)
    # what's buffered, plus one read that can't wait for more
    fd, was_blocking = raw.fileno(), _os.get_blocking(raw.fileno())  #899 (line in Coconut source)
    _os.set_blocking(fd, False)  #900 (line in Coconut source)
    try:  #901 (line in Coconut source)
        return raw.read1(n) or b""  #902 (line in Coconut source)
    except BlockingIOError:  #903 (line in Coconut source)
        return b""  #904 (line in Coconut source)
    finally:  #905 (line in Coconut source)
        _os.set_blocking(fd, was_blocking)  #906 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_nonblocking)  #897 (line in Coconut source)


@_coconut_tco  #909 (line in Coconut source)
def hGetNonBlocking(handle: T.Any, n: int) -> IO[bytes]:  #909 (line in Coconut source)
    """
    hGetNonBlocking :: Handle -> Int -> IO ByteString
    -- reads up to n bytes, without waiting for any that aren't available yet
    """  #913 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _get_nonblocking(_binary(handle), n))  #914 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetNonBlocking)  #909 (line in Coconut source)


__all__ = [  #917 (line in Coconut source)
    "ByteString",  #918 (line in Coconut source)
    "StrictByteString",  #919 (line in Coconut source)
    "LazyByteString",  #920 (line in Coconut source)
    "Word8",  #921 (line in Coconut source)
    "empty",  #922 (line in Coconut source)
    "singleton",  #923 (line in Coconut source)
    "pack",  #924 (line in Coconut source)
    "unpack",  #925 (line in Coconut source)
    "fromStrict",  #926 (line in Coconut source)
    "toStrict",  #927 (line in Coconut source)
    "cons",  #928 (line in Coconut source)
    "snoc",  #929 (line in Coconut source)
    "append",  #930 (line in Coconut source)
    "head",  #931 (line in Coconut source)
    "uncons",  #932 (line in Coconut source)
    "unsnoc",  #933 (line in Coconut source)
    "last",  #934 (line in Coconut source)
    "tail",  #935 (line in Coconut source)
    "init",  #936 (line in Coconut source)
    "null",  #937 (line in Coconut source)
    "length",  #938 (line in Coconut source)
    "map",  #939 (line in Coconut source)
    "reverse",  #940 (line in Coconut source)
    "intersperse",  #941 (line in Coconut source)
    "intercalate",  #942 (line in Coconut source)
    "transpose",  #943 (line in Coconut source)
    "foldl",  #944 (line in Coconut source)
    "foldl_",  #945 (line in Coconut source)
    "foldl1",  #946 (line in Coconut source)
    "foldl1_",  #947 (line in Coconut source)
    "foldr",  #948 (line in Coconut source)
    "foldr_",  #949 (line in Coconut source)
    "foldr1",  #950 (line in Coconut source)
    "foldr1_",  #951 (line in Coconut source)
    "concat",  #952 (line in Coconut source)
    "concatMap",  #953 (line in Coconut source)
    "any",  #954 (line in Coconut source)
    "all",  #955 (line in Coconut source)
    "maximum",  #956 (line in Coconut source)
    "minimum",  #957 (line in Coconut source)
    "scanl",  #958 (line in Coconut source)
    "scanl1",  #959 (line in Coconut source)
    "scanr",  #960 (line in Coconut source)
    "scanr1",  #961 (line in Coconut source)
    "mapAccumL",  #962 (line in Coconut source)
    "mapAccumR",  #963 (line in Coconut source)
    "replicate",  #964 (line in Coconut source)
    "unfoldr",  #965 (line in Coconut source)
    "unfoldrN",  #966 (line in Coconut source)
    "take",  #967 (line in Coconut source)
    "takeEnd",  #968 (line in Coconut source)
    "drop",  #969 (line in Coconut source)
    "dropEnd",  #970 (line in Coconut source)
    "splitAt",  #971 (line in Coconut source)
    "takeWhile",  #972 (line in Coconut source)
    "takeWhileEnd",  #973 (line in Coconut source)
    "dropWhile",  #974 (line in Coconut source)
    "dropWhileEnd",  #975 (line in Coconut source)
    "strip",  #976 (line in Coconut source)
    "span",  #977 (line in Coconut source)
    "spanEnd",  #978 (line in Coconut source)
    "break_",  #979 (line in Coconut source)
    "breakEnd",  #980 (line in Coconut source)
    "breakSubstring",  #981 (line in Coconut source)
    "group",  #982 (line in Coconut source)
    "groupBy",  #983 (line in Coconut source)
    "inits",  #984 (line in Coconut source)
    "tails",  #985 (line in Coconut source)
    "stripPrefix",  #986 (line in Coconut source)
    "stripSuffix",  #987 (line in Coconut source)
    "split",  #988 (line in Coconut source)
    "splitWith",  #989 (line in Coconut source)
    "isPrefixOf",  #990 (line in Coconut source)
    "isSuffixOf",  #991 (line in Coconut source)
    "isInfixOf",  #992 (line in Coconut source)
    "isValidUtf8",  #993 (line in Coconut source)
    "elem",  #994 (line in Coconut source)
    "notElem",  #995 (line in Coconut source)
    "find",  #996 (line in Coconut source)
    "filter",  #997 (line in Coconut source)
    "partition",  #998 (line in Coconut source)
    "index",  #999 (line in Coconut source)
    "indexMaybe",  #1000 (line in Coconut source)
    "elemIndex",  #1001 (line in Coconut source)
    "elemIndexEnd",  #1002 (line in Coconut source)
    "elemIndices",  #1003 (line in Coconut source)
    "findIndex",  #1004 (line in Coconut source)
    "findIndexEnd",  #1005 (line in Coconut source)
    "findIndices",  #1006 (line in Coconut source)
    "count",  #1007 (line in Coconut source)
    "zip",  #1008 (line in Coconut source)
    "zipWith",  #1009 (line in Coconut source)
    "packZipWith",  #1010 (line in Coconut source)
    "unzip",  #1011 (line in Coconut source)
    "sort",  #1012 (line in Coconut source)
    "copy",  #1013 (line in Coconut source)
    "readFile",  #1014 (line in Coconut source)
    "writeFile",  #1015 (line in Coconut source)
    "appendFile",  #1016 (line in Coconut source)
    "hGet",  #1017 (line in Coconut source)
    "hGetSome",  #1018 (line in Coconut source)
    "hGetLine",  #1019 (line in Coconut source)
    "hGetContents",  #1020 (line in Coconut source)
    "hPut",  #1021 (line in Coconut source)
    "hPutStr",  #1022 (line in Coconut source)
    "putStr",  #1023 (line in Coconut source)
    "getLine",  #1024 (line in Coconut source)
    "getContents",  #1025 (line in Coconut source)
    "interact",  #1026 (line in Coconut source)
    "fromFilePath",  #1027 (line in Coconut source)
    "toFilePath",  #1028 (line in Coconut source)
    "initsNE",  #1029 (line in Coconut source)
    "tailsNE",  #1030 (line in Coconut source)
    "hGetNonBlocking", "_coconut_op_U21_U3f"]  #1031 (line in Coconut source)
