#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6ec1418f

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Data/ByteArray/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.ByteArray (the memory package): functions of anything that's made of
bytes, such as Crypto.Hash's digests: bytes, bytearrays, ScrubbedBytes, and
whatever has a __bytes__ method. This module is meant to be imported qualified.

    convert(hashWith(SHA256(), b"hello"))  # the 32 bytes of the digest
    constEq(password, attempt)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #10 (line in Coconut source)
import builtins as _builtins  #11 (line in Coconut source)
import hmac as _hmac  #12 (line in Coconut source)

from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)

if TYPE_CHECKING:  #16 (line in Coconut source)
    ByteArrayAccess = _coconut.TypeAliasType("ByteArrayAccess", '_coconut.typing.Union[bytes, bytearray, memoryview, T.SupportsBytes]')  # type: _coconut.typing.TypeAlias  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    ByteArrayAccess = _coconut_type_alias('ByteArrayAccess', '_coconut.typing.Union[bytes, bytearray, memoryview, T.SupportsBytes]', _coconut.globals())  #16 (line in Coconut source)



class ScrubbedBytes(bytes):  #19 (line in Coconut source)
    """
    data ScrubbedBytes
    -- bytes that aren't shown, and that take as long to compare whatever they
    --  are, for secrets. (Haskell's are also erased once they're not used
    --  anymore, which Python has no way to make sure of.)
    """  #25 (line in Coconut source)

    @_coconut_tco  #27 (line in Coconut source)
    def __eq__(self, other: object) -> bool:  #27 (line in Coconut source)
        if TYPE_CHECKING:  #28 (line in Coconut source)
            return (isinstance)(other, bytes) and _hmac.compare_digest(bytes(self), bytes(T.cast(bytes, other)))  #28 (line in Coconut source)
        else:  #28 (line in Coconut source)
            _coconut_tail_operand_0 = (isinstance)(other, bytes)  #28 (line in Coconut source)
            if not _coconut_tail_operand_0:  #28 (line in Coconut source)
                return _coconut_tail_operand_0  #28 (line in Coconut source)
            return _coconut_tail_call_of(_hmac.compare_digest)(bytes(self), bytes(T.cast(bytes, other)))  #28 (line in Coconut source)



    def __ne__(self, other: object) -> bool:  #30 (line in Coconut source)
        return not self == other  #30 (line in Coconut source)


    def __hash__(self) -> int:  #32 (line in Coconut source)
        return hash(bytes(self))  #32 (line in Coconut source)


    def __repr__(self) -> str:  #34 (line in Coconut source)
        return "<scrubbed-bytes>"  #34 (line in Coconut source)


    def __str__(self) -> str:  #36 (line in Coconut source)
        return "<scrubbed-bytes>"  #36 (line in Coconut source)


    def __show__(self) -> str:  #38 (line in Coconut source)
        return "<scrubbed-bytes>"  #38 (line in Coconut source)


    def __bytes__(self) -> bytes:  #40 (line in Coconut source)
        return b"".join([memoryview(self),])  #40 (line in Coconut source)


    def __mappend__(self, other: ByteArrayAccess) -> ScrubbedBytes:  #42 (line in Coconut source)
        return ScrubbedBytes(append(self, other))  #42 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #42 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #42 (line in Coconut source)

Bytes = bytes  #45 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def convert(b: ByteArrayAccess) -> bytes:  #48 (line in Coconut source)
    """
    convert :: (ByteArrayAccess bin, ByteArray bout) => bin -> bout
    -- as bytes; ScrubbedBytes(b) is for the other way around
    """  #52 (line in Coconut source)
    if type(b) is bytes:  #53 (line in Coconut source)
        return b  #53 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.bytes)(b)  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(convert)  #48 (line in Coconut source)


def pack(xs: _coconut.typing.Iterable[int]) -> bytes:  #56 (line in Coconut source)
    """
    pack :: ByteArray a => [Word8] -> a
    """  #59 (line in Coconut source)
    return bytes(xs)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pack)  #56 (line in Coconut source)


def unpack(b: ByteArrayAccess) -> T.List[int]:  #63 (line in Coconut source)
    """
    unpack :: ByteArrayAccess a => a -> [Word8]
    """  #66 (line in Coconut source)
    return list(convert(b))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unpack)  #63 (line in Coconut source)


def length(b: ByteArrayAccess) -> int:  #70 (line in Coconut source)
    """
    length :: ByteArrayAccess ba => ba -> Int
    """  #73 (line in Coconut source)
    return len(convert(b))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #70 (line in Coconut source)


def null(b: ByteArrayAccess) -> bool:  #77 (line in Coconut source)
    """
    null :: ByteArrayAccess a => a -> Bool
    """  #80 (line in Coconut source)
    return length(b) == 0  #81 (line in Coconut source)


#: empty :: ByteArray a => a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #77 (line in Coconut source)


empty: bytes = b""  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def singleton(x: int) -> bytes:  #88 (line in Coconut source)
    """
    singleton :: ByteArray a => Word8 -> a
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(pack)([x,])  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #88 (line in Coconut source)


def cons(x: int, b: ByteArrayAccess) -> bytes:  #95 (line in Coconut source)
    """
    cons :: ByteArray a => Word8 -> a -> a
    """  #98 (line in Coconut source)
    return singleton(x) + convert(b)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #95 (line in Coconut source)


def snoc(b: ByteArrayAccess, x: int) -> bytes:  #102 (line in Coconut source)
    """
    snoc :: ByteArray a => a -> Word8 -> a
    """  #105 (line in Coconut source)
    return convert(b) + singleton(x)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snoc)  #102 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def uncons(b: ByteArrayAccess) -> Maybe[(_coconut.typing.Tuple[int, bytes])]:  #109 (line in Coconut source)
    """
    uncons :: ByteArray a => a -> Maybe (Word8, a)
    """  #112 (line in Coconut source)
    if null(b):  #113 (line in Coconut source)
        return nothing  #113 (line in Coconut source)
    return _coconut_tail_call_of(Just)((index(b, 0), drop(1, b)))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncons)  #109 (line in Coconut source)


def append(b: ByteArrayAccess, c: ByteArrayAccess) -> bytes:  #116 (line in Coconut source)
    """
    append :: ByteArray bs => bs -> bs -> bs
    """  #119 (line in Coconut source)
    return convert(b) + convert(c)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(append)  #116 (line in Coconut source)


def concat(bs: _coconut.typing.Iterable[ByteArrayAccess]) -> bytes:  #123 (line in Coconut source)
    """
    concat :: (ByteArrayAccess bin, ByteArray bout) => [bin] -> bout
    """  #126 (line in Coconut source)
    return b"".join(map(convert, bs))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concat)  #123 (line in Coconut source)


def replicate(n: int, x: int) -> bytes:  #130 (line in Coconut source)
    """
    replicate :: ByteArray ba => Int -> Word8 -> ba
    """  #133 (line in Coconut source)
    return singleton(x) * n  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #130 (line in Coconut source)


def zero(n: int) -> bytes:  #137 (line in Coconut source)
    """
    zero :: ByteArray ba => Int -> ba
    -- n zeros
    """  #141 (line in Coconut source)
    return bytes(n)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zero)  #137 (line in Coconut source)


def index(b: ByteArrayAccess, i: int) -> int:  #145 (line in Coconut source)
    """
    index :: ByteArrayAccess a => a -> Int -> Word8
    """  #148 (line in Coconut source)
    if i < 0:  #149 (line in Coconut source)
        raise IndexError("index: negative index")  #150 (line in Coconut source)
    return convert(b)[i]  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #145 (line in Coconut source)


def take(n: int, b: ByteArrayAccess) -> bytes:  #154 (line in Coconut source)
    """
    take :: ByteArray bs => Int -> bs -> bs
    """  #157 (line in Coconut source)
    return convert(b)[:max(n, 0)]  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #154 (line in Coconut source)


def drop(n: int, b: ByteArrayAccess) -> bytes:  #161 (line in Coconut source)
    """
    drop :: ByteArray bs => Int -> bs -> bs
    """  #164 (line in Coconut source)
    return convert(b)[max(n, 0):]  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #161 (line in Coconut source)


def splitAt(n: int, b: ByteArrayAccess) -> (_coconut.typing.Tuple[bytes, bytes]):  #168 (line in Coconut source)
    """
    splitAt :: ByteArray bs => Int -> bs -> (bs, bs)
    """  #171 (line in Coconut source)
    return (take(n, b), drop(n, b))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #168 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def span(pred: _coconut.typing.Callable[[int], bool], b: ByteArrayAccess) -> (_coconut.typing.Tuple[bytes, bytes]):  #175 (line in Coconut source)
    """
    span :: ByteArray bs => (Word8 -> Bool) -> bs -> (bs, bs)
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(splitAt)(len(list(takewhile(pred, convert(b)))), b)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #175 (line in Coconut source)


def reverse(b: ByteArrayAccess) -> bytes:  #182 (line in Coconut source)
    """
    reverse :: ByteArray bs => bs -> bs
    """  #185 (line in Coconut source)
    return convert(b)[::-1]  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverse)  #182 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def xor(b: ByteArrayAccess, c: ByteArrayAccess) -> bytes:  #189 (line in Coconut source)
    """
    xor :: (ByteArrayAccess a, ByteArrayAccess b, ByteArray c) => a -> b -> c
    -- as long as the shorter one
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(pack)((x ^ y for x, y in zip(convert(b), convert(c))))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xor)  #189 (line in Coconut source)


def eq(b: ByteArrayAccess, c: ByteArrayAccess) -> bool:  #197 (line in Coconut source)
    """
    eq :: (ByteArrayAccess bs1, ByteArrayAccess bs2) => bs1 -> bs2 -> Bool
    """  #200 (line in Coconut source)
    return convert(b) == convert(c)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eq)  #197 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def constEq(b: ByteArrayAccess, c: ByteArrayAccess) -> bool:  #204 (line in Coconut source)
    """
    constEq :: (ByteArrayAccess bs1, ByteArrayAccess bs2) => bs1 -> bs2 -> Bool
    -- in a time that doesn't tell how much of them is the same, for secrets
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(_hmac.compare_digest)(convert(b), convert(c))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constEq)  #204 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def any(pred: _coconut.typing.Callable[[int], bool], b: ByteArrayAccess) -> bool:  #212 (line in Coconut source)
    """
    any :: ByteArrayAccess ba => (Word8 -> Bool) -> ba -> Bool
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.any)(map(pred, convert(b)))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #212 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def all(pred: _coconut.typing.Callable[[int], bool], b: ByteArrayAccess) -> bool:  #219 (line in Coconut source)
    """
    all :: ByteArrayAccess ba => (Word8 -> Bool) -> ba -> Bool
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.all)(map(pred, convert(b)))  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #219 (line in Coconut source)


__all__ = [  #226 (line in Coconut source)
    "ScrubbedBytes",  #227 (line in Coconut source)
    "Bytes",  #228 (line in Coconut source)
    "convert",  #229 (line in Coconut source)
    "pack",  #230 (line in Coconut source)
    "unpack",  #231 (line in Coconut source)
    "length",  #232 (line in Coconut source)
    "null",  #233 (line in Coconut source)
    "empty",  #234 (line in Coconut source)
    "singleton",  #235 (line in Coconut source)
    "cons",  #236 (line in Coconut source)
    "snoc",  #237 (line in Coconut source)
    "uncons",  #238 (line in Coconut source)
    "append",  #239 (line in Coconut source)
    "concat",  #240 (line in Coconut source)
    "replicate",  #241 (line in Coconut source)
    "zero",  #242 (line in Coconut source)
    "index",  #243 (line in Coconut source)
    "take",  #244 (line in Coconut source)
    "drop",  #245 (line in Coconut source)
    "splitAt",  #246 (line in Coconut source)
    "span",  #247 (line in Coconut source)
    "reverse",  #248 (line in Coconut source)
    "xor",  #249 (line in Coconut source)
    "eq",  #250 (line in Coconut source)
    "constEq",  #251 (line in Coconut source)
    "any",  #252 (line in Coconut source)
    "all",  #253 (line in Coconut source)
    "ByteArrayAccess"]  #254 (line in Coconut source)
