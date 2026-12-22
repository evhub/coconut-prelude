#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3d94d0bf

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../../prelude-source/Data/ByteString/Char8.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.ByteString.Char8: byte strings as strings of 8-bit characters.

The same bytes objects as Data.ByteString, but every element is a
one-character str (Latin-1, so chr(w) for each byte w), and pack keeps only
the low 8 bits of each character's code point, as Haskell's does:

    import prelude.Data.ByteString.Char8 as C

    C.pack("hi there") == b"hi there"
    C.words(b"  one two\\nthree ") == [b"one", b"two", b"three"]
    C.readInt(b"-42 rest") == Just((-42, b" rest"))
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



import builtins as _builtins  #15 (line in Coconut source)
if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #16 (line in Coconut source)

import prelude.Data.ByteString as _B  #18 (line in Coconut source)
from prelude.Data.ByteString import ByteString  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import empty  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import fromStrict  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import toStrict  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import append  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import tail  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import init  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import null  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import length  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import reverse  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import intercalate  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import transpose  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import concat  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import take  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import takeEnd  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import drop  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import dropEnd  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import splitAt  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import strip  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import breakSubstring  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import group  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import inits  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import tails  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import stripPrefix  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import stripSuffix  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import isPrefixOf  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import isSuffixOf  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import isInfixOf  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import sort  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import copy  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import readFile  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import writeFile  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import appendFile  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import hGet  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import hGetSome  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import hGetLine  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import hGetContents  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import hPut  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import hPutStr  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import putStr  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import getLine  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import getContents  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.ByteString import interact  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.base.types import Unit  #64 (line in Coconut source)
from prelude.base.types import Maybe  #64 (line in Coconut source)
from prelude.base.types import Just  #64 (line in Coconut source)
from prelude.base.types import nothing  #64 (line in Coconut source)
from prelude.base.types import maybe  #64 (line in Coconut source)
from prelude.base.io import IO  #65 (line in Coconut source)


def _w(c: str) -> int:  #68 (line in Coconut source)
# a character's byte: the low 8 bits of its code point
    return ord(c) & 0xFF  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_w)  #68 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #73 (line in Coconut source)

def _on_char(func: _coconut.typing.Callable[[str], _coconut_typevar_A_0]) -> (_coconut.typing.Callable[[int], _coconut_typevar_A_0]):  #73 (line in Coconut source)
# a function of characters as a function of bytes
    return _coconut_base_compose(chr, (func, 0, False))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_char)  #73 (line in Coconut source)


def _char_to_char(func: _coconut.typing.Callable[[str], str]) -> (_coconut.typing.Callable[[int], int]):  #78 (line in Coconut source)
    return _coconut_base_compose(chr, (func, 0, False), (_w, 0, False))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_char_to_char)  #78 (line in Coconut source)


def _maybe_char(m: Maybe[int]) -> Maybe[str]:  #82 (line in Coconut source)
    return fmap(chr, m)  #82 (line in Coconut source)


# Introducing and eliminating ByteStrings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe_char)  #82 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def singleton(c: str) -> bytes:  #88 (line in Coconut source)
    """
    singleton :: Char -> ByteString
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(_B.singleton)(_w(c))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #88 (line in Coconut source)


def pack(s: _coconut.typing.Iterable[str]) -> bytes:  #95 (line in Coconut source)
    """
    pack :: String -> ByteString
    """  #98 (line in Coconut source)
    return bytes((_w(c) for c in s))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pack)  #95 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def unpack(bs: bytes) -> str:  #102 (line in Coconut source)
    """
    unpack :: ByteString -> String
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(bs.decode)("latin-1")  #106 (line in Coconut source)


# Basic interface:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unpack)  #102 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def cons(c: str, bs: bytes) -> bytes:  #112 (line in Coconut source)
    """
    cons :: Char -> ByteString -> ByteString
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(_B.cons)(_w(c), bs)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #112 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def snoc(bs: bytes, c: str) -> bytes:  #119 (line in Coconut source)
    """
    snoc :: ByteString -> Char -> ByteString
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(_B.snoc)(bs, _w(c))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snoc)  #119 (line in Coconut source)


def head(bs: bytes) -> str:  #126 (line in Coconut source)
    """
    head :: ByteString -> Char
    """  #129 (line in Coconut source)
    return chr(_B.head(bs))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #126 (line in Coconut source)


def last(bs: bytes) -> str:  #133 (line in Coconut source)
    """
    last :: ByteString -> Char
    """  #136 (line in Coconut source)
    return chr(_B.last(bs))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #133 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def uncons(bs: bytes) -> Maybe[(_coconut.typing.Tuple[str, bytes])]:  #140 (line in Coconut source)
    """
    uncons :: ByteString -> Maybe (Char, ByteString)
    """  #143 (line in Coconut source)
    if bs:  #144 (line in Coconut source)
        return _coconut_tail_call_of(Just)((chr(bs[0]), bs[1:]))  #144 (line in Coconut source)
    return nothing  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncons)  #140 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def unsnoc(bs: bytes) -> Maybe[(_coconut.typing.Tuple[bytes, str])]:  #147 (line in Coconut source)
    """
    unsnoc :: ByteString -> Maybe (ByteString, Char)
    """  #150 (line in Coconut source)
    if bs:  #151 (line in Coconut source)
        return _coconut_tail_call_of(Just)((bs[:-1], chr(bs[-1])))  #151 (line in Coconut source)
    return nothing  #151 (line in Coconut source)


# Transformations and folds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsnoc)  #147 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def map(func: _coconut.typing.Callable[[str], str], bs: bytes) -> bytes:  #157 (line in Coconut source)
    """
    map :: (Char -> Char) -> ByteString -> ByteString
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(_B.map)(_char_to_char(func), bs)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #157 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def intersperse(c: str, bs: bytes) -> bytes:  #164 (line in Coconut source)
    """
    intersperse :: Char -> ByteString -> ByteString
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(_B.intersperse)(_w(c), bs)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperse)  #164 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #171 (line in Coconut source)

def foldl(func: _coconut.typing.Callable[[_coconut_typevar_A_1, str], _coconut_typevar_A_1], z: _coconut_typevar_A_1, bs: bytes) -> _coconut_typevar_A_1:  #171 (line in Coconut source)
    """
    foldl :: (a -> Char -> a) -> a -> ByteString -> a
    """  #174 (line in Coconut source)
    return reduce(func, unpack(bs), z)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl)  #171 (line in Coconut source)


foldl_ = foldl  #178 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #181 (line in Coconut source)

def foldr(func: _coconut.typing.Callable[[str, _coconut_typevar_A_2], _coconut_typevar_A_2], z: _coconut_typevar_A_2, bs: bytes) -> _coconut_typevar_A_2:  #181 (line in Coconut source)
    """
    foldr :: (Char -> a -> a) -> a -> ByteString -> a
    """  #184 (line in Coconut source)
    return reduce(lambda acc, c: func(c, acc), reversed(unpack(bs)), z)  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr)  #181 (line in Coconut source)


foldr_ = foldr  #188 (line in Coconut source)


def foldl1(func: _coconut.typing.Callable[[str, str], str], bs: bytes) -> str:  #191 (line in Coconut source)
    """
    foldl1 :: (Char -> Char -> Char) -> ByteString -> Char
    """  #194 (line in Coconut source)
    return reduce(func, unpack(_B._nonempty("foldl1", bs)))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl1)  #191 (line in Coconut source)


foldl1_ = foldl1  #198 (line in Coconut source)


def foldr1(func: _coconut.typing.Callable[[str, str], str], bs: bytes) -> str:  #201 (line in Coconut source)
    """
    foldr1 :: (Char -> Char -> Char) -> ByteString -> Char
    """  #204 (line in Coconut source)
    return reduce(lambda acc, c: func(c, acc), reversed(unpack(_B._nonempty("foldr1", bs))))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr1)  #201 (line in Coconut source)


foldr1_ = foldr1  #208 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def concatMap(func: _coconut.typing.Callable[[str], bytes], bs: bytes) -> bytes:  #211 (line in Coconut source)
    """
    concatMap :: (Char -> ByteString) -> ByteString -> ByteString
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(_B.concatMap)(_on_char(func), bs)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatMap)  #211 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def any(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> bool:  #218 (line in Coconut source)
    """
    any :: (Char -> Bool) -> ByteString -> Bool
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(_B.any)(_on_char(pred), bs)  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #218 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def all(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> bool:  #225 (line in Coconut source)
    """
    all :: (Char -> Bool) -> ByteString -> Bool
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(_B.all)(_on_char(pred), bs)  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #225 (line in Coconut source)


def maximum(bs: bytes) -> str:  #232 (line in Coconut source)
    """
    maximum :: ByteString -> Char
    """  #235 (line in Coconut source)
    return chr(_B.maximum(bs))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum)  #232 (line in Coconut source)


def minimum(bs: bytes) -> str:  #239 (line in Coconut source)
    """
    minimum :: ByteString -> Char
    """  #242 (line in Coconut source)
    return chr(_B.minimum(bs))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum)  #239 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def scanl(func: _coconut.typing.Callable[[str, str], str], z: str, bs: bytes) -> bytes:  #246 (line in Coconut source)
    """
    scanl :: (Char -> Char -> Char) -> Char -> ByteString -> ByteString
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of((pack))(scan(func, unpack(bs), z))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl)  #246 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def scanl1(func: _coconut.typing.Callable[[str, str], str], bs: bytes) -> bytes:  #253 (line in Coconut source)
    """
    scanl1 :: (Char -> Char -> Char) -> ByteString -> ByteString
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of((pack))(scan(func, unpack(bs)))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl1)  #253 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def scanr(func: _coconut.typing.Callable[[str, str], str], z: str, bs: bytes) -> bytes:  #260 (line in Coconut source)
    """
    scanr :: (Char -> Char -> Char) -> Char -> ByteString -> ByteString
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of((reverse))((pack)(scan(lambda acc, c: func(c, acc), reversed(unpack(bs)), z)))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr)  #260 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def scanr1(func: _coconut.typing.Callable[[str, str], str], bs: bytes) -> bytes:  #271 (line in Coconut source)
    """
    scanr1 :: (Char -> Char -> Char) -> ByteString -> ByteString
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of((reverse))((pack)(scan(lambda acc, c: func(c, acc), reversed(unpack(bs)))))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr1)  #271 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #282 (line in Coconut source)

@_coconut_tco  #282 (line in Coconut source)
def mapAccumL(func: _coconut.typing.Callable[[_coconut_typevar_A_3, str], (_coconut.typing.Tuple[_coconut_typevar_A_3, str])], acc: _coconut_typevar_A_3, bs: bytes) -> (_coconut.typing.Tuple[_coconut_typevar_A_3, bytes]):  #282 (line in Coconut source)
    """
    mapAccumL :: (acc -> Char -> (acc, Char)) -> acc -> ByteString -> (acc, ByteString)
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(_B.mapAccumL)(lambda a, w: ((lambda r: (r[0], _w(r[1]))))(func(a, chr(w))), acc, bs)  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumL)  #282 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #289 (line in Coconut source)

@_coconut_tco  #289 (line in Coconut source)
def mapAccumR(func: _coconut.typing.Callable[[_coconut_typevar_A_4, str], (_coconut.typing.Tuple[_coconut_typevar_A_4, str])], acc: _coconut_typevar_A_4, bs: bytes) -> (_coconut.typing.Tuple[_coconut_typevar_A_4, bytes]):  #289 (line in Coconut source)
    """
    mapAccumR :: (acc -> Char -> (acc, Char)) -> acc -> ByteString -> (acc, ByteString)
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of(_B.mapAccumR)(lambda a, w: ((lambda r: (r[0], _w(r[1]))))(func(a, chr(w))), acc, bs)  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumR)  #289 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def replicate(n: int, c: str) -> bytes:  #296 (line in Coconut source)
    """
    replicate :: Int -> Char -> ByteString
    """  #299 (line in Coconut source)
    return _coconut_tail_call_of(_B.replicate)(n, _w(c))  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #296 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #303 (line in Coconut source)

@_coconut_tco  #303 (line in Coconut source)
def unfoldr(func: _coconut.typing.Callable[[_coconut_typevar_B_0], Maybe[(_coconut.typing.Tuple[str, _coconut_typevar_B_0])]], seed: _coconut_typevar_B_0) -> bytes:  #303 (line in Coconut source)
    """
    unfoldr :: (a -> Maybe (Char, a)) -> a -> ByteString
    """  #306 (line in Coconut source)
    return _coconut_tail_call_of((pack))(unfold(lambda b: maybe(None, ident, func(b)), seed))  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #303 (line in Coconut source)


_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #310 (line in Coconut source)

@_coconut_tco  #310 (line in Coconut source)
def unfoldrN(n: int, func: _coconut.typing.Callable[[_coconut_typevar_B_1], Maybe[(_coconut.typing.Tuple[str, _coconut_typevar_B_1])]], seed: _coconut_typevar_B_1) -> (_coconut.typing.Tuple[bytes, Maybe[_coconut_typevar_B_1]]):  #310 (line in Coconut source)
    """
    unfoldrN :: Int -> (a -> Maybe (Char, a)) -> a -> (ByteString, Maybe a)
    """  #313 (line in Coconut source)
    return _coconut_tail_call_of(_B.unfoldrN)(n, _coconut_base_compose(func, (_byte_step, 0, False)), seed)  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldrN)  #310 (line in Coconut source)


def _byte_step(step: T.Any) -> T.Any:  #317 (line in Coconut source)
    if TYPE_CHECKING:  #318 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((_w(c), b)) for [c, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #318 (line in Coconut source)
    else:  #318 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #318 (line in Coconut source)
        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #318 (line in Coconut source)
            _coconut_match_check_0 = False  #318 (line in Coconut source)
            _coconut_match_temp_0 = False  #318 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_sentinel  #318 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_sentinel  #318 (line in Coconut source)
            if TYPE_CHECKING:  #318 (line in Coconut source)
                c = _coconut_sentinel  #318 (line in Coconut source)
                b = _coconut_sentinel  #318 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #318 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #318 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #318 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #318 (line in Coconut source)
            if _coconut_match_args_len == 1:  #318 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #318 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #318 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)  #318 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_1[0]  #318 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_1[1]  #318 (line in Coconut source)
                    if not _coconut_match_kwargs:  #318 (line in Coconut source)
                        _coconut_match_check_0 = True  #318 (line in Coconut source)
            if _coconut_match_check_0:  #318 (line in Coconut source)
                if _coconut_match_set_name_c is not _coconut_sentinel:  #318 (line in Coconut source)
                    c = _coconut_match_set_name_c  #318 (line in Coconut source)
                if _coconut_match_set_name_b is not _coconut_sentinel:  #318 (line in Coconut source)
                    b = _coconut_match_set_name_b  #318 (line in Coconut source)
            if _coconut_match_check_0 and (_coconut_match_temp_0):  #318 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'fmap((def ((c, b)) => (_w(c), b)), step)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #318 (line in Coconut source)
            if _coconut_match_check_0 is False:  #318 (line in Coconut source)
                raise _coconut_FunctionMatchError('fmap((def ((c, b)) => (_w(c), b)), step)', _coconut_match_args)  #318 (line in Coconut source)
            return (_w(c), b)  #318 (line in Coconut source)

    return fmap((((lambda _coconut_lambda_arg_0: ([((_w(c), b)) for [c, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), step)  #318 (line in Coconut source)


# Substrings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_byte_step)  #317 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def takeWhile(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> bytes:  #324 (line in Coconut source)
    """
    takeWhile :: (Char -> Bool) -> ByteString -> ByteString
    """  #327 (line in Coconut source)
    return _coconut_tail_call_of(_B.takeWhile)(_on_char(pred), bs)  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #324 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def takeWhileEnd(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> bytes:  #331 (line in Coconut source)
    """
    takeWhileEnd :: (Char -> Bool) -> ByteString -> ByteString
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of(_B.takeWhileEnd)(_on_char(pred), bs)  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileEnd)  #331 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def dropWhile(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> bytes:  #338 (line in Coconut source)
    """
    dropWhile :: (Char -> Bool) -> ByteString -> ByteString
    """  #341 (line in Coconut source)
    return _coconut_tail_call_of(_B.dropWhile)(_on_char(pred), bs)  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #338 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def dropWhileEnd(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> bytes:  #345 (line in Coconut source)
    """
    dropWhileEnd :: (Char -> Bool) -> ByteString -> ByteString
    """  #348 (line in Coconut source)
    return _coconut_tail_call_of(_B.dropWhileEnd)(_on_char(pred), bs)  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileEnd)  #345 (line in Coconut source)


@_coconut_tco  #352 (line in Coconut source)
def dropSpace(bs: bytes) -> bytes:  #352 (line in Coconut source)
    """
    dropSpace :: ByteString -> ByteString
    -- drops leading (Latin-1) whitespace
    """  #356 (line in Coconut source)
    return _coconut_tail_call_of(dropWhile)(((lambda _coconut_obj: _coconut_obj.isspace()) if TYPE_CHECKING else _coconut.operator.methodcaller("isspace")), bs)  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropSpace)  #352 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def span(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #360 (line in Coconut source)
    """
    span :: (Char -> Bool) -> ByteString -> (ByteString, ByteString)
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of(_B.span)(_on_char(pred), bs)  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #360 (line in Coconut source)


@_coconut_tco  #367 (line in Coconut source)
def spanEnd(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #367 (line in Coconut source)
    """
    spanEnd :: (Char -> Bool) -> ByteString -> (ByteString, ByteString)
    """  #370 (line in Coconut source)
    return _coconut_tail_call_of(_B.spanEnd)(_on_char(pred), bs)  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanEnd)  #367 (line in Coconut source)


@_coconut_tco  #374 (line in Coconut source)
def break_(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #374 (line in Coconut source)
    """
    break :: (Char -> Bool) -> ByteString -> (ByteString, ByteString)
    """  #377 (line in Coconut source)
    return _coconut_tail_call_of(_B.break_)(_on_char(pred), bs)  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(break_)  #374 (line in Coconut source)


@_coconut_tco  #381 (line in Coconut source)
def breakEnd(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #381 (line in Coconut source)
    """
    breakEnd :: (Char -> Bool) -> ByteString -> (ByteString, ByteString)
    """  #384 (line in Coconut source)
    return _coconut_tail_call_of(_B.breakEnd)(_on_char(pred), bs)  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakEnd)  #381 (line in Coconut source)


@_coconut_tco  #388 (line in Coconut source)
def groupBy(eq: _coconut.typing.Callable[[str, str], bool], bs: bytes) -> T.List[bytes]:  #388 (line in Coconut source)
    """
    groupBy :: (Char -> Char -> Bool) -> ByteString -> [ByteString]
    """  #391 (line in Coconut source)
    return _coconut_tail_call_of(_B.groupBy)(lambda a, b: eq(chr(a), chr(b)), bs)  #392 (line in Coconut source)


# Breaking into many substrings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #388 (line in Coconut source)


@_coconut_tco  #398 (line in Coconut source)
def split(c: str, bs: bytes) -> T.List[bytes]:  #398 (line in Coconut source)
    """
    split :: Char -> ByteString -> [ByteString]
    """  #401 (line in Coconut source)
    return _coconut_tail_call_of(_B.split)(_w(c), bs)  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #398 (line in Coconut source)


@_coconut_tco  #405 (line in Coconut source)
def splitWith(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> T.List[bytes]:  #405 (line in Coconut source)
    """
    splitWith :: (Char -> Bool) -> ByteString -> [ByteString]
    """  #408 (line in Coconut source)
    return _coconut_tail_call_of(_B.splitWith)(_on_char(pred), bs)  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitWith)  #405 (line in Coconut source)


def lines(bs: bytes) -> T.List[bytes]:  #412 (line in Coconut source)
    """
    lines :: ByteString -> [ByteString]
    -- splits at "\\n" only (a final newline doesn't start another line)
    """  #416 (line in Coconut source)
    return bs.split(b"\n")[:-1 if bs.endswith(b"\n") else None] if bs else []  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lines)  #412 (line in Coconut source)


@_coconut_tco  #420 (line in Coconut source)
def words(bs: bytes) -> T.List[bytes]:  #420 (line in Coconut source)
    """
    words :: ByteString -> [ByteString]
    """  #423 (line in Coconut source)
    return _coconut_tail_call_of(bs.split)()  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(words)  #420 (line in Coconut source)


def unlines(bss: _coconut.typing.Iterable[bytes]) -> bytes:  #427 (line in Coconut source)
    """
    unlines :: [ByteString] -> ByteString
    """  #430 (line in Coconut source)
    return b"".join((line + b"\n" for line in bss))  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unlines)  #427 (line in Coconut source)


def unwords(bss: _coconut.typing.Iterable[bytes]) -> bytes:  #434 (line in Coconut source)
    """
    unwords :: [ByteString] -> ByteString
    """  #437 (line in Coconut source)
    return b" ".join(bss)  #438 (line in Coconut source)


# Searching and indexing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unwords)  #434 (line in Coconut source)


def elem(c: str, bs: bytes) -> bool:  #444 (line in Coconut source)
    """
    elem :: Char -> ByteString -> Bool
    """  #447 (line in Coconut source)
    return _w(c) in bs  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #444 (line in Coconut source)


def notElem(c: str, bs: bytes) -> bool:  #451 (line in Coconut source)
    """
    notElem :: Char -> ByteString -> Bool
    """  #454 (line in Coconut source)
    return _w(c) not in bs  #455 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem)  #451 (line in Coconut source)


@_coconut_tco  #458 (line in Coconut source)
def find(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> Maybe[str]:  #458 (line in Coconut source)
    """
    find :: (Char -> Bool) -> ByteString -> Maybe Char
    """  #461 (line in Coconut source)
    return _coconut_tail_call_of((_maybe_char))(_B.find(_on_char(pred), bs))  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #458 (line in Coconut source)


@_coconut_tco  #465 (line in Coconut source)
def filter(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> bytes:  #465 (line in Coconut source)
    """
    filter :: (Char -> Bool) -> ByteString -> ByteString
    """  #468 (line in Coconut source)
    return _coconut_tail_call_of(_B.filter)(_on_char(pred), bs)  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #465 (line in Coconut source)


@_coconut_tco  #472 (line in Coconut source)
def partition(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #472 (line in Coconut source)
    """
    partition :: (Char -> Bool) -> ByteString -> (ByteString, ByteString)
    """  #475 (line in Coconut source)
    return _coconut_tail_call_of(_B.partition)(_on_char(pred), bs)  #476 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #472 (line in Coconut source)


def index(bs: bytes, n: int) -> str:  #479 (line in Coconut source)
    """
    index :: ByteString -> Int -> Char
    """  #482 (line in Coconut source)
    return chr(_B.index(bs, n))  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #479 (line in Coconut source)


@_coconut_tco  #486 (line in Coconut source)
def indexMaybe(bs: bytes, n: int) -> Maybe[str]:  #486 (line in Coconut source)
    """
    indexMaybe :: ByteString -> Int -> Maybe Char
    """  #489 (line in Coconut source)
    return _coconut_tail_call_of((_maybe_char))(_B.indexMaybe(bs, n))  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indexMaybe)  #486 (line in Coconut source)


@_coconut_tco  #493 (line in Coconut source)
def elemIndex(c: str, bs: bytes) -> Maybe[int]:  #493 (line in Coconut source)
    """
    elemIndex :: Char -> ByteString -> Maybe Int
    """  #496 (line in Coconut source)
    return _coconut_tail_call_of(_B.elemIndex)(_w(c), bs)  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndex)  #493 (line in Coconut source)


@_coconut_tco  #500 (line in Coconut source)
def elemIndexEnd(c: str, bs: bytes) -> Maybe[int]:  #500 (line in Coconut source)
    """
    elemIndexEnd :: Char -> ByteString -> Maybe Int
    """  #503 (line in Coconut source)
    return _coconut_tail_call_of(_B.elemIndexEnd)(_w(c), bs)  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndexEnd)  #500 (line in Coconut source)


@_coconut_tco  #507 (line in Coconut source)
def elemIndices(c: str, bs: bytes) -> T.List[int]:  #507 (line in Coconut source)
    """
    elemIndices :: Char -> ByteString -> [Int]
    """  #510 (line in Coconut source)
    return _coconut_tail_call_of(_B.elemIndices)(_w(c), bs)  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndices)  #507 (line in Coconut source)


@_coconut_tco  #514 (line in Coconut source)
def findIndex(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> Maybe[int]:  #514 (line in Coconut source)
    """
    findIndex :: (Char -> Bool) -> ByteString -> Maybe Int
    """  #517 (line in Coconut source)
    return _coconut_tail_call_of(_B.findIndex)(_on_char(pred), bs)  #518 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #514 (line in Coconut source)


@_coconut_tco  #521 (line in Coconut source)
def findIndexEnd(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> Maybe[int]:  #521 (line in Coconut source)
    """
    findIndexEnd :: (Char -> Bool) -> ByteString -> Maybe Int
    """  #524 (line in Coconut source)
    return _coconut_tail_call_of(_B.findIndexEnd)(_on_char(pred), bs)  #525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndexEnd)  #521 (line in Coconut source)


@_coconut_tco  #528 (line in Coconut source)
def findIndices(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> T.List[int]:  #528 (line in Coconut source)
    """
    findIndices :: (Char -> Bool) -> ByteString -> [Int]
    """  #531 (line in Coconut source)
    return _coconut_tail_call_of(_B.findIndices)(_on_char(pred), bs)  #532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndices)  #528 (line in Coconut source)


@_coconut_tco  #535 (line in Coconut source)
def count(c: str, bs: bytes) -> int:  #535 (line in Coconut source)
    """
    count :: Char -> ByteString -> Int
    """  #538 (line in Coconut source)
    return _coconut_tail_call_of(_B.count)(_w(c), bs)  #539 (line in Coconut source)


# Zipping:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #535 (line in Coconut source)


def zip(a: bytes, b: bytes) -> T.List[(_coconut.typing.Tuple[str, str])]:  #545 (line in Coconut source)
    """
    zip :: ByteString -> ByteString -> [(Char, Char)]
    """  #548 (line in Coconut source)
    return list(_builtins.zip(unpack(a), unpack(b)))  #549 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip)  #545 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #552 (line in Coconut source)

def zipWith(func: _coconut.typing.Callable[[str, str], _coconut_typevar_A_5], a: bytes, b: bytes) -> T.List[_coconut_typevar_A_5]:  #552 (line in Coconut source)
    """
    zipWith :: (Char -> Char -> a) -> ByteString -> ByteString -> [a]
    """  #555 (line in Coconut source)
    return list(_builtins.map(func, unpack(a), unpack(b)))  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #552 (line in Coconut source)


@_coconut_tco  #559 (line in Coconut source)
def packZipWith(func: _coconut.typing.Callable[[str, str], str], a: bytes, b: bytes) -> bytes:  #559 (line in Coconut source)
    """
    packZipWith :: (Char -> Char -> Char) -> ByteString -> ByteString -> ByteString
    """  #562 (line in Coconut source)
    return _coconut_tail_call_of((pack))(_builtins.map(func, unpack(a), unpack(b)))  #563 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(packZipWith)  #559 (line in Coconut source)


def unzip(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, str])]) -> (_coconut.typing.Tuple[bytes, bytes]):  #566 (line in Coconut source)
    """
    unzip :: [(Char, Char)] -> (ByteString, ByteString)
    """  #569 (line in Coconut source)
    _coconut_where_ps_0 = list(pairs)  #571 (line in Coconut source)


# Reading numbers:


    return (pack((a for a, _ in _coconut_where_ps_0)), pack((b for _, b in _coconut_where_ps_0)))  #570 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip)  #566 (line in Coconut source)


def readInt(bs: bytes) -> Maybe[(_coconut.typing.Tuple[int, bytes])]:  #577 (line in Coconut source)
    """
    readInt :: ByteString -> Maybe (Int, ByteString)
    -- an optionally signed decimal number at the start of bs, and the rest
    """  #581 (line in Coconut source)
    _coconut_where_sign_len_0 = 1 if bs[:1] in (b"-", b"+") else 0  #586 (line in Coconut source)
    _coconut_where_n_digits_0 = len(_B.takeWhile(((lambda _: 48 <= _ <= 57) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: 48 <= _ <= 57)), bs[_coconut_where_sign_len_0:]))  #587 (line in Coconut source)


    return (Just((int(bs[:_coconut_where_sign_len_0 + _coconut_where_n_digits_0]), bs[_coconut_where_sign_len_0 + _coconut_where_n_digits_0:])) if _coconut_where_n_digits_0 else nothing)  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readInt)  #577 (line in Coconut source)


readInteger = readInt  #590 (line in Coconut source)


# Output:


@_coconut_tco  #596 (line in Coconut source)
def putStrLn(bs: bytes) -> IO[Unit]:  #596 (line in Coconut source)
    """
    putStrLn :: ByteString -> IO ()
    """  #599 (line in Coconut source)
    return _coconut_tail_call_of(putStr)(bs + b"\n")  #600 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putStrLn)  #596 (line in Coconut source)


@_coconut_tco  #603 (line in Coconut source)
def hPutStrLn(handle: T.Any, bs: bytes) -> IO[Unit]:  #603 (line in Coconut source)
    """
    hPutStrLn :: Handle -> ByteString -> IO ()
    """  #606 (line in Coconut source)
    return _coconut_tail_call_of(hPut)(handle, bs + b"\n")  #607 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPutStrLn)  #603 (line in Coconut source)


__all__ = ["ByteString", "empty", "singleton", "pack", "unpack", "fromStrict", "toStrict", "cons", "snoc", "append", "head", "uncons", "unsnoc", "last", "tail", "init", "null", "length", "map", "reverse", "intersperse", "intercalate", "transpose", "foldl", "foldl_", "foldl1", "foldl1_", "foldr", "foldr_", "foldr1", "foldr1_", "concat", "concatMap", "any", "all", "maximum", "minimum", "scanl", "scanl1", "scanr", "scanr1", "mapAccumL", "mapAccumR", "replicate", "unfoldr", "unfoldrN", "take", "takeEnd", "drop", "dropEnd", "splitAt", "takeWhile", "takeWhileEnd", "dropWhile", "dropWhileEnd", "dropSpace", "strip", "span", "spanEnd", "break_", "breakEnd", "breakSubstring", "group", "groupBy", "inits", "tails", "stripPrefix", "stripSuffix", "split", "splitWith", "lines", "words", "unlines", "unwords", "isPrefixOf", "isSuffixOf", "isInfixOf", "elem", "notElem", "find", "filter", "partition", "index", "indexMaybe", "elemIndex", "elemIndexEnd", "elemIndices", "findIndex", "findIndexEnd", "findIndices", "count", "zip", "zipWith", "packZipWith", "unzip", "sort", "copy", "readInt", "readInteger", "readFile", "writeFile", "appendFile", "hGet", "hGetSome", "hGetLine", "hGetContents", "hPut", "hPutStr", "hPutStrLn", "putStr", "putStrLn", "getLine", "getContents", "interact"]  #610 (line in Coconut source)
