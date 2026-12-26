#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x74d57e66

# Compiled with Coconut version 3.4.0-post_dev75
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, max, min, reversed, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



import builtins as _builtins  #15 (line in Coconut source)
if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

from prelude.base.operators import _coconut_op_U21_U3f  # NOQA (re-exported)  #18 (line in Coconut source)
import prelude.Data.ByteString as _B  #19 (line in Coconut source)
from prelude.Data.ByteString import ByteString  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import empty  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import fromStrict  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import toStrict  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import append  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import tail  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import init  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import null  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import length  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import reverse  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import intercalate  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import transpose  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import concat  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import take  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import takeEnd  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import drop  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import dropEnd  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import splitAt  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import strip  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import breakSubstring  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import group  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import inits  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import initsNE  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import tails  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import tailsNE  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import fromFilePath  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import toFilePath  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import hGetNonBlocking  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import stripPrefix  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import stripSuffix  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import isPrefixOf  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import isSuffixOf  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import isInfixOf  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import sort  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import copy  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import readFile  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import writeFile  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import appendFile  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import hGet  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import hGetSome  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import hGetLine  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import hGetContents  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import hPut  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import hPutStr  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import putStr  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import getLine  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import getContents  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.ByteString import interact  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.base.types import Unit  #70 (line in Coconut source)
from prelude.base.types import Maybe  #70 (line in Coconut source)
from prelude.base.types import Just  #70 (line in Coconut source)
from prelude.base.types import nothing  #70 (line in Coconut source)
from prelude.base.types import maybe  #70 (line in Coconut source)
from prelude.base.io import IO  #71 (line in Coconut source)


def _w(c: str) -> int:  #74 (line in Coconut source)
    # a character's byte: the low 8 bits of its code point
    return ord(c) & 0xFF  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_w)  #74 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #79 (line in Coconut source)
# a function of characters as a function of bytes
def _on_char(func: _coconut.typing.Callable[[str], _coconut_typevar_A_0]) -> (_coconut.typing.Callable[[int], _coconut_typevar_A_0]):  #79 (line in Coconut source)

    return _coconut_base_compose(chr, (func, 0, False))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_char)  #79 (line in Coconut source)


def _char_to_char(func: _coconut.typing.Callable[[str], str]) -> (_coconut.typing.Callable[[int], int]):  #84 (line in Coconut source)
    return _coconut_base_compose(chr, (func, 0, False), (_w, 0, False))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_char_to_char)  #84 (line in Coconut source)


def _maybe_char(m: Maybe[int]) -> Maybe[str]:  #88 (line in Coconut source)
    return fmap(chr, m)  #88 (line in Coconut source)


# Introducing and eliminating ByteStrings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe_char)  #88 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def singleton(c: str) -> bytes:  #94 (line in Coconut source)
    """
    singleton :: Char -> ByteString
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(_B.singleton)(_w(c))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #94 (line in Coconut source)


def pack(s: _coconut.typing.Iterable[str]) -> bytes:  #101 (line in Coconut source)
    """
    pack :: String -> ByteString
    """  #104 (line in Coconut source)
    return bytes((_w(c) for c in s))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pack)  #101 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def unpack(bs: bytes) -> str:  #108 (line in Coconut source)
    """
    unpack :: ByteString -> String
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(bs.decode)("latin-1")  #112 (line in Coconut source)


# Basic interface:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unpack)  #108 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def cons(c: str, bs: bytes) -> bytes:  #118 (line in Coconut source)
    """
    cons :: Char -> ByteString -> ByteString
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(_B.cons)(_w(c), bs)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #118 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def snoc(bs: bytes, c: str) -> bytes:  #125 (line in Coconut source)
    """
    snoc :: ByteString -> Char -> ByteString
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(_B.snoc)(bs, _w(c))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snoc)  #125 (line in Coconut source)


def head(bs: bytes) -> str:  #132 (line in Coconut source)
    """
    head :: ByteString -> Char
    """  #135 (line in Coconut source)
    return chr(_B.head(bs))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #132 (line in Coconut source)


def last(bs: bytes) -> str:  #139 (line in Coconut source)
    """
    last :: ByteString -> Char
    """  #142 (line in Coconut source)
    return chr(_B.last(bs))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #139 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def uncons(bs: bytes) -> Maybe[(_coconut.typing.Tuple[str, bytes])]:  #146 (line in Coconut source)
    """
    uncons :: ByteString -> Maybe (Char, ByteString)
    """  #149 (line in Coconut source)
    if bs:  #150 (line in Coconut source)
        return _coconut_tail_call_of(Just)((chr(bs[0]), bs[1:]))  #150 (line in Coconut source)
    return nothing  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncons)  #146 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def unsnoc(bs: bytes) -> Maybe[(_coconut.typing.Tuple[bytes, str])]:  #153 (line in Coconut source)
    """
    unsnoc :: ByteString -> Maybe (ByteString, Char)
    """  #156 (line in Coconut source)
    if bs:  #157 (line in Coconut source)
        return _coconut_tail_call_of(Just)((bs[:-1], chr(bs[-1])))  #157 (line in Coconut source)
    return nothing  #157 (line in Coconut source)


# Transformations and folds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsnoc)  #153 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def map(func: _coconut.typing.Callable[[str], str], bs: bytes) -> bytes:  #163 (line in Coconut source)
    """
    map :: (Char -> Char) -> ByteString -> ByteString
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(_B.map)(_char_to_char(func), bs)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #163 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def intersperse(c: str, bs: bytes) -> bytes:  #170 (line in Coconut source)
    """
    intersperse :: Char -> ByteString -> ByteString
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(_B.intersperse)(_w(c), bs)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperse)  #170 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #177 (line in Coconut source)

def foldl(func: _coconut.typing.Callable[[_coconut_typevar_A_1, str], _coconut_typevar_A_1], z: _coconut_typevar_A_1, bs: bytes) -> _coconut_typevar_A_1:  #177 (line in Coconut source)
    """
    foldl :: (a -> Char -> a) -> a -> ByteString -> a
    """  #180 (line in Coconut source)
    return reduce(func, unpack(bs), z)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl)  #177 (line in Coconut source)


foldl_ = foldl  #184 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #187 (line in Coconut source)

def foldr(func: _coconut.typing.Callable[[str, _coconut_typevar_A_2], _coconut_typevar_A_2], z: _coconut_typevar_A_2, bs: bytes) -> _coconut_typevar_A_2:  #187 (line in Coconut source)
    """
    foldr :: (Char -> a -> a) -> a -> ByteString -> a
    """  #190 (line in Coconut source)
    return reduce(lambda acc, c: func(c, acc), reversed(unpack(bs)), z)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr)  #187 (line in Coconut source)


foldr_ = foldr  #194 (line in Coconut source)


def foldl1(func: _coconut.typing.Callable[[str, str], str], bs: bytes) -> str:  #197 (line in Coconut source)
    """
    foldl1 :: (Char -> Char -> Char) -> ByteString -> Char
    """  #200 (line in Coconut source)
    return reduce(func, unpack(_B._nonempty("foldl1", bs)))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl1)  #197 (line in Coconut source)


foldl1_ = foldl1  #204 (line in Coconut source)


def foldr1(func: _coconut.typing.Callable[[str, str], str], bs: bytes) -> str:  #207 (line in Coconut source)
    """
    foldr1 :: (Char -> Char -> Char) -> ByteString -> Char
    """  #210 (line in Coconut source)
    return reduce(lambda acc, c: func(c, acc), reversed(unpack(_B._nonempty("foldr1", bs))))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr1)  #207 (line in Coconut source)


foldr1_ = foldr1  #214 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def concatMap(func: _coconut.typing.Callable[[str], bytes], bs: bytes) -> bytes:  #217 (line in Coconut source)
    """
    concatMap :: (Char -> ByteString) -> ByteString -> ByteString
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(_B.concatMap)(_on_char(func), bs)  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatMap)  #217 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def any(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> bool:  #224 (line in Coconut source)
    """
    any :: (Char -> Bool) -> ByteString -> Bool
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(_B.any)(_on_char(pred), bs)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #224 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def all(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> bool:  #231 (line in Coconut source)
    """
    all :: (Char -> Bool) -> ByteString -> Bool
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(_B.all)(_on_char(pred), bs)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #231 (line in Coconut source)


def maximum(bs: bytes) -> str:  #238 (line in Coconut source)
    """
    maximum :: ByteString -> Char
    """  #241 (line in Coconut source)
    return chr(_B.maximum(bs))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum)  #238 (line in Coconut source)


def minimum(bs: bytes) -> str:  #245 (line in Coconut source)
    """
    minimum :: ByteString -> Char
    """  #248 (line in Coconut source)
    return chr(_B.minimum(bs))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum)  #245 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def scanl(func: _coconut.typing.Callable[[str, str], str], z: str, bs: bytes) -> bytes:  #252 (line in Coconut source)
    """
    scanl :: (Char -> Char -> Char) -> Char -> ByteString -> ByteString
    """  #255 (line in Coconut source)
    return _coconut_tail_call_of((pack))(scan(func, unpack(bs), z))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl)  #252 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def scanl1(func: _coconut.typing.Callable[[str, str], str], bs: bytes) -> bytes:  #259 (line in Coconut source)
    """
    scanl1 :: (Char -> Char -> Char) -> ByteString -> ByteString
    """  #262 (line in Coconut source)
    return _coconut_tail_call_of((pack))(scan(func, unpack(bs)))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl1)  #259 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def scanr(func: _coconut.typing.Callable[[str, str], str], z: str, bs: bytes) -> bytes:  #266 (line in Coconut source)
    """
    scanr :: (Char -> Char -> Char) -> Char -> ByteString -> ByteString
    """  #269 (line in Coconut source)
    return _coconut_tail_call_of((reverse))(  #270 (line in Coconut source)
        (pack)(  #272 (line in Coconut source)
        scan(lambda acc, c: func(c, acc), reversed(unpack(bs)), z)))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr)  #266 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def scanr1(func: _coconut.typing.Callable[[str, str], str], bs: bytes) -> bytes:  #277 (line in Coconut source)
    """
    scanr1 :: (Char -> Char -> Char) -> ByteString -> ByteString
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of((reverse))(  #281 (line in Coconut source)
        (pack)(  #283 (line in Coconut source)
        scan(lambda acc, c: func(c, acc), reversed(unpack(bs)))))  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr1)  #277 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #288 (line in Coconut source)

@_coconut_tco  #291 (line in Coconut source)
def mapAccumL(func: _coconut.typing.Callable[[_coconut_typevar_A_3, str], (_coconut.typing.Tuple[_coconut_typevar_A_3, str])], acc: _coconut_typevar_A_3, bs: bytes) -> (_coconut.typing.Tuple[_coconut_typevar_A_3, bytes]):  #288 (line in Coconut source)
    """
    mapAccumL :: (acc -> Char -> (acc, Char)) -> acc -> ByteString -> (acc, ByteString)
    """  #291 (line in Coconut source)
    return _coconut_tail_call_of(_B.mapAccumL)(lambda a, w: ((lambda r: (r[0], _w(r[1]))))(func(a, chr(w))), acc, bs)  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumL)  #288 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #295 (line in Coconut source)

@_coconut_tco  #298 (line in Coconut source)
def mapAccumR(func: _coconut.typing.Callable[[_coconut_typevar_A_4, str], (_coconut.typing.Tuple[_coconut_typevar_A_4, str])], acc: _coconut_typevar_A_4, bs: bytes) -> (_coconut.typing.Tuple[_coconut_typevar_A_4, bytes]):  #295 (line in Coconut source)
    """
    mapAccumR :: (acc -> Char -> (acc, Char)) -> acc -> ByteString -> (acc, ByteString)
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of(_B.mapAccumR)(lambda a, w: ((lambda r: (r[0], _w(r[1]))))(func(a, chr(w))), acc, bs)  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumR)  #295 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def replicate(n: int, c: str) -> bytes:  #302 (line in Coconut source)
    """
    replicate :: Int -> Char -> ByteString
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(_B.replicate)(n, _w(c))  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #302 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #309 (line in Coconut source)

@_coconut_tco  #312 (line in Coconut source)
def unfoldr(func: _coconut.typing.Callable[[_coconut_typevar_B_0], Maybe[(_coconut.typing.Tuple[str, _coconut_typevar_B_0])]], seed: _coconut_typevar_B_0) -> bytes:  #309 (line in Coconut source)
    """
    unfoldr :: (a -> Maybe (Char, a)) -> a -> ByteString
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of((pack))(unfold(lambda b: maybe(None, ident, func(b)), seed))  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #309 (line in Coconut source)


_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #316 (line in Coconut source)

@_coconut_tco  #319 (line in Coconut source)
def unfoldrN(n: int, func: _coconut.typing.Callable[[_coconut_typevar_B_1], Maybe[(_coconut.typing.Tuple[str, _coconut_typevar_B_1])]], seed: _coconut_typevar_B_1) -> (_coconut.typing.Tuple[bytes, Maybe[_coconut_typevar_B_1]]):  #316 (line in Coconut source)
    """
    unfoldrN :: Int -> (a -> Maybe (Char, a)) -> a -> (ByteString, Maybe a)
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(_B.unfoldrN)(n, _coconut_base_compose(func, (_byte_step, 0, False)), seed)  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldrN)  #316 (line in Coconut source)


def _byte_step(step: T.Any) -> T.Any:  #323 (line in Coconut source)
    if TYPE_CHECKING:  #324 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((_w(c), b)) for [c, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #324 (line in Coconut source)
    else:  #324 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #324 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #324 (line in Coconut source)
            if TYPE_CHECKING:  #324 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #324 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #324 (line in Coconut source)
                c = _coconut_sentinel  #324 (line in Coconut source)
                b = _coconut_sentinel  #324 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #324 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #324 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #324 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((c, b))', _coconut_match_args, _coconut_match_kwargs)  #324 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #324 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #324 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((c, b))', _coconut_match_args, _coconut_match_kwargs)  #324 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_match_temp_0[0]  #324 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_0[1]  #324 (line in Coconut source)
            if _coconut_match_kwargs:  #324 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((c, b))', _coconut_match_args, _coconut_match_kwargs)  #324 (line in Coconut source)
            c = _coconut_match_set_name_c  #324 (line in Coconut source)
            b = _coconut_match_set_name_b  #324 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #324 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((c, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #324 (line in Coconut source)
            return (_w(c), b)  #324 (line in Coconut source)

    return fmap((((lambda _coconut_lambda_arg_0: ([((_w(c), b)) for [c, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), step)  #324 (line in Coconut source)


# Substrings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_byte_step)  #323 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def takeWhile(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> bytes:  #330 (line in Coconut source)
    """
    takeWhile :: (Char -> Bool) -> ByteString -> ByteString
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of(_B.takeWhile)(_on_char(pred), bs)  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #330 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def takeWhileEnd(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> bytes:  #337 (line in Coconut source)
    """
    takeWhileEnd :: (Char -> Bool) -> ByteString -> ByteString
    """  #340 (line in Coconut source)
    return _coconut_tail_call_of(_B.takeWhileEnd)(_on_char(pred), bs)  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileEnd)  #337 (line in Coconut source)


@_coconut_tco  #344 (line in Coconut source)
def dropWhile(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> bytes:  #344 (line in Coconut source)
    """
    dropWhile :: (Char -> Bool) -> ByteString -> ByteString
    """  #347 (line in Coconut source)
    return _coconut_tail_call_of(_B.dropWhile)(_on_char(pred), bs)  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #344 (line in Coconut source)


@_coconut_tco  #351 (line in Coconut source)
def dropWhileEnd(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> bytes:  #351 (line in Coconut source)
    """
    dropWhileEnd :: (Char -> Bool) -> ByteString -> ByteString
    """  #354 (line in Coconut source)
    return _coconut_tail_call_of(_B.dropWhileEnd)(_on_char(pred), bs)  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileEnd)  #351 (line in Coconut source)


@_coconut_tco  #358 (line in Coconut source)
def dropSpace(bs: bytes) -> bytes:  #358 (line in Coconut source)
    """
    dropSpace :: ByteString -> ByteString
    -- drops leading (Latin-1) whitespace
    """  #362 (line in Coconut source)
    return _coconut_tail_call_of(dropWhile)(((lambda _coconut_obj: _coconut_obj.isspace()) if TYPE_CHECKING else _coconut.operator.methodcaller("isspace")), bs)  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropSpace)  #358 (line in Coconut source)


@_coconut_tco  #366 (line in Coconut source)
def span(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #366 (line in Coconut source)
    """
    span :: (Char -> Bool) -> ByteString -> (ByteString, ByteString)
    """  #369 (line in Coconut source)
    return _coconut_tail_call_of(_B.span)(_on_char(pred), bs)  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #366 (line in Coconut source)


@_coconut_tco  #373 (line in Coconut source)
def spanEnd(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #373 (line in Coconut source)
    """
    spanEnd :: (Char -> Bool) -> ByteString -> (ByteString, ByteString)
    """  #376 (line in Coconut source)
    return _coconut_tail_call_of(_B.spanEnd)(_on_char(pred), bs)  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanEnd)  #373 (line in Coconut source)


@_coconut_tco  #380 (line in Coconut source)
def break_(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #380 (line in Coconut source)
    """
    break :: (Char -> Bool) -> ByteString -> (ByteString, ByteString)
    """  #383 (line in Coconut source)
    return _coconut_tail_call_of(_B.break_)(_on_char(pred), bs)  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(break_)  #380 (line in Coconut source)


@_coconut_tco  #387 (line in Coconut source)
def breakEnd(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #387 (line in Coconut source)
    """
    breakEnd :: (Char -> Bool) -> ByteString -> (ByteString, ByteString)
    """  #390 (line in Coconut source)
    return _coconut_tail_call_of(_B.breakEnd)(_on_char(pred), bs)  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakEnd)  #387 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def groupBy(eq: _coconut.typing.Callable[[str, str], bool], bs: bytes) -> T.List[bytes]:  #394 (line in Coconut source)
    """
    groupBy :: (Char -> Char -> Bool) -> ByteString -> [ByteString]
    """  #397 (line in Coconut source)
    return _coconut_tail_call_of(_B.groupBy)(lambda a, b: eq(chr(a), chr(b)), bs)  #398 (line in Coconut source)


# Breaking into many substrings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #394 (line in Coconut source)


@_coconut_tco  #404 (line in Coconut source)
def split(c: str, bs: bytes) -> T.List[bytes]:  #404 (line in Coconut source)
    """
    split :: Char -> ByteString -> [ByteString]
    """  #407 (line in Coconut source)
    return _coconut_tail_call_of(_B.split)(_w(c), bs)  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #404 (line in Coconut source)


@_coconut_tco  #411 (line in Coconut source)
def splitWith(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> T.List[bytes]:  #411 (line in Coconut source)
    """
    splitWith :: (Char -> Bool) -> ByteString -> [ByteString]
    """  #414 (line in Coconut source)
    return _coconut_tail_call_of(_B.splitWith)(_on_char(pred), bs)  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitWith)  #411 (line in Coconut source)


def lines(bs: bytes) -> T.List[bytes]:  #418 (line in Coconut source)
    """
    lines :: ByteString -> [ByteString]
    -- splits at "\\n" only (a final newline doesn't start another line)
    """  #422 (line in Coconut source)
    return bs.split(b"\n")[:-1 if bs.endswith(b"\n") else None] if bs else []  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lines)  #418 (line in Coconut source)


@_coconut_tco  #426 (line in Coconut source)
def words(bs: bytes) -> T.List[bytes]:  #426 (line in Coconut source)
    """
    words :: ByteString -> [ByteString]
    """  #429 (line in Coconut source)
    return _coconut_tail_call_of(bs.split)()  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(words)  #426 (line in Coconut source)


def unlines(bss: _coconut.typing.Iterable[bytes]) -> bytes:  #433 (line in Coconut source)
    """
    unlines :: [ByteString] -> ByteString
    """  #436 (line in Coconut source)
    return b"".join((line + b"\n" for line in bss))  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unlines)  #433 (line in Coconut source)


def unwords(bss: _coconut.typing.Iterable[bytes]) -> bytes:  #440 (line in Coconut source)
    """
    unwords :: [ByteString] -> ByteString
    """  #443 (line in Coconut source)
    return b" ".join(bss)  #444 (line in Coconut source)


# Searching and indexing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unwords)  #440 (line in Coconut source)


def elem(c: str, bs: bytes) -> bool:  #450 (line in Coconut source)
    """
    elem :: Char -> ByteString -> Bool
    """  #453 (line in Coconut source)
    return _w(c) in bs  #454 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #450 (line in Coconut source)


def notElem(c: str, bs: bytes) -> bool:  #457 (line in Coconut source)
    """
    notElem :: Char -> ByteString -> Bool
    """  #460 (line in Coconut source)
    return _w(c) not in bs  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem)  #457 (line in Coconut source)


@_coconut_tco  #464 (line in Coconut source)
def find(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> Maybe[str]:  #464 (line in Coconut source)
    """
    find :: (Char -> Bool) -> ByteString -> Maybe Char
    """  #467 (line in Coconut source)
    return _coconut_tail_call_of((_maybe_char))(_B.find(_on_char(pred), bs))  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #464 (line in Coconut source)


@_coconut_tco  #471 (line in Coconut source)
def filter(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> bytes:  #471 (line in Coconut source)
    """
    filter :: (Char -> Bool) -> ByteString -> ByteString
    """  #474 (line in Coconut source)
    return _coconut_tail_call_of(_B.filter)(_on_char(pred), bs)  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #471 (line in Coconut source)


@_coconut_tco  #478 (line in Coconut source)
def partition(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #478 (line in Coconut source)
    """
    partition :: (Char -> Bool) -> ByteString -> (ByteString, ByteString)
    """  #481 (line in Coconut source)
    return _coconut_tail_call_of(_B.partition)(_on_char(pred), bs)  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #478 (line in Coconut source)


def index(bs: bytes, n: int) -> str:  #485 (line in Coconut source)
    """
    index :: ByteString -> Int -> Char
    """  #488 (line in Coconut source)
    return chr(_B.index(bs, n))  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #485 (line in Coconut source)


@_coconut_tco  #492 (line in Coconut source)
def indexMaybe(bs: bytes, n: int) -> Maybe[str]:  #492 (line in Coconut source)
    """
    indexMaybe :: ByteString -> Int -> Maybe Char
    """  #495 (line in Coconut source)
    return _coconut_tail_call_of((_maybe_char))(_B.indexMaybe(bs, n))  #496 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indexMaybe)  #492 (line in Coconut source)


@_coconut_tco  #499 (line in Coconut source)
def elemIndex(c: str, bs: bytes) -> Maybe[int]:  #499 (line in Coconut source)
    """
    elemIndex :: Char -> ByteString -> Maybe Int
    """  #502 (line in Coconut source)
    return _coconut_tail_call_of(_B.elemIndex)(_w(c), bs)  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndex)  #499 (line in Coconut source)


@_coconut_tco  #506 (line in Coconut source)
def elemIndexEnd(c: str, bs: bytes) -> Maybe[int]:  #506 (line in Coconut source)
    """
    elemIndexEnd :: Char -> ByteString -> Maybe Int
    """  #509 (line in Coconut source)
    return _coconut_tail_call_of(_B.elemIndexEnd)(_w(c), bs)  #510 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndexEnd)  #506 (line in Coconut source)


@_coconut_tco  #513 (line in Coconut source)
def elemIndices(c: str, bs: bytes) -> T.List[int]:  #513 (line in Coconut source)
    """
    elemIndices :: Char -> ByteString -> [Int]
    """  #516 (line in Coconut source)
    return _coconut_tail_call_of(_B.elemIndices)(_w(c), bs)  #517 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndices)  #513 (line in Coconut source)


@_coconut_tco  #520 (line in Coconut source)
def findIndex(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> Maybe[int]:  #520 (line in Coconut source)
    """
    findIndex :: (Char -> Bool) -> ByteString -> Maybe Int
    """  #523 (line in Coconut source)
    return _coconut_tail_call_of(_B.findIndex)(_on_char(pred), bs)  #524 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #520 (line in Coconut source)


@_coconut_tco  #527 (line in Coconut source)
def findIndexEnd(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> Maybe[int]:  #527 (line in Coconut source)
    """
    findIndexEnd :: (Char -> Bool) -> ByteString -> Maybe Int
    """  #530 (line in Coconut source)
    return _coconut_tail_call_of(_B.findIndexEnd)(_on_char(pred), bs)  #531 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndexEnd)  #527 (line in Coconut source)


@_coconut_tco  #534 (line in Coconut source)
def findIndices(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> T.List[int]:  #534 (line in Coconut source)
    """
    findIndices :: (Char -> Bool) -> ByteString -> [Int]
    """  #537 (line in Coconut source)
    return _coconut_tail_call_of(_B.findIndices)(_on_char(pred), bs)  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndices)  #534 (line in Coconut source)


@_coconut_tco  #541 (line in Coconut source)
def count(c: str, bs: bytes) -> int:  #541 (line in Coconut source)
    """
    count :: Char -> ByteString -> Int
    """  #544 (line in Coconut source)
    return _coconut_tail_call_of(_B.count)(_w(c), bs)  #545 (line in Coconut source)


# Zipping:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #541 (line in Coconut source)


def zip(a: bytes, b: bytes) -> T.List[(_coconut.typing.Tuple[str, str])]:  #551 (line in Coconut source)
    """
    zip :: ByteString -> ByteString -> [(Char, Char)]
    """  #554 (line in Coconut source)
    return list(_builtins.zip(unpack(a), unpack(b)))  #555 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip)  #551 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #558 (line in Coconut source)

def zipWith(func: _coconut.typing.Callable[[str, str], _coconut_typevar_A_5], a: bytes, b: bytes) -> T.List[_coconut_typevar_A_5]:  #558 (line in Coconut source)
    """
    zipWith :: (Char -> Char -> a) -> ByteString -> ByteString -> [a]
    """  #561 (line in Coconut source)
    return list(_builtins.map(func, unpack(a), unpack(b)))  #562 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #558 (line in Coconut source)


@_coconut_tco  #565 (line in Coconut source)
def packZipWith(func: _coconut.typing.Callable[[str, str], str], a: bytes, b: bytes) -> bytes:  #565 (line in Coconut source)
    """
    packZipWith :: (Char -> Char -> Char) -> ByteString -> ByteString -> ByteString
    """  #568 (line in Coconut source)
    return _coconut_tail_call_of((pack))(_builtins.map(func, unpack(a), unpack(b)))  #569 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(packZipWith)  #565 (line in Coconut source)


def unzip(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, str])]) -> (_coconut.typing.Tuple[bytes, bytes]):  #572 (line in Coconut source)
    """
    unzip :: [(Char, Char)] -> (ByteString, ByteString)
    """  #575 (line in Coconut source)
    _coconut_where_ps_0 = list(pairs)  #577 (line in Coconut source)


    # Reading numbers:


    return (pack((a for a, _ in _coconut_where_ps_0)), pack((b for _, b in _coconut_where_ps_0)))  #576 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip)  #572 (line in Coconut source)


@_coconut_tco  #583 (line in Coconut source)
def readInt(bs: bytes) -> Maybe[(_coconut.typing.Tuple[int, bytes])]:  #583 (line in Coconut source)
    """
    readInt :: ByteString -> Maybe (Int, ByteString)
    -- an optionally signed decimal number at the start of bs, and the rest
    """  #587 (line in Coconut source)
    _coconut_where_sign_len_0 = 1 if bs[:1] in (b"-", b"+") else 0  #592 (line in Coconut source)
    _coconut_where_n_digits_0 = len(_B.takeWhile(((lambda _: 48 <= _ <= 57) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: 48 <= _ <= 57)), bs[_coconut_where_sign_len_0:]))  #593 (line in Coconut source)


    if _coconut_where_n_digits_0:  #589 (line in Coconut source)
        return _coconut_tail_call_of(Just)((int(bs[:_coconut_where_sign_len_0 + _coconut_where_n_digits_0]), bs[_coconut_where_sign_len_0 + _coconut_where_n_digits_0:]))  #589 (line in Coconut source)
    return nothing  #590 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(readInt)  #583 (line in Coconut source)


readInteger = readInt  #596 (line in Coconut source)


def _read_bounded(lo: int, hi: int, bs: bytes) -> Maybe[(_coconut.typing.Tuple[int, bytes])]:  #599 (line in Coconut source)
    """readInt, but Nothing if the number isn't between lo and hi."""  #600 (line in Coconut source)
    _coconut_where_result_0 = readInt(bs)  #602 (line in Coconut source)


    return _coconut_where_result_0 if (isinstance)(_coconut_where_result_0, Just) and lo <= _coconut_where_result_0.x[0] <= hi else nothing  #601 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_bounded)  #599 (line in Coconut source)


@_coconut_tco  #605 (line in Coconut source)
def _read_unsigned(hi: int, bs: bytes) -> Maybe[(_coconut.typing.Tuple[int, bytes])]:  #605 (line in Coconut source)
    """_read_bounded, for the types whose numbers can't have a sign."""  #606 (line in Coconut source)
    if bs[:1].isdigit():  #607 (line in Coconut source)
        return _coconut_tail_call_of(_read_bounded)(0, hi, bs)  #607 (line in Coconut source)
    return nothing  #607 (line in Coconut source)


# These give Nothing if the number is too big for the type:

#: readInt64 :: ByteString -> Maybe (Int64, ByteString)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_unsigned)  #605 (line in Coconut source)


readInt64 = _coconut_partial(_read_bounded, -(2**63), 2**63 - 1)  #613 (line in Coconut source)

#: readInt32 :: ByteString -> Maybe (Int32, ByteString)
readInt32 = _coconut_partial(_read_bounded, -(2**31), 2**31 - 1)  #616 (line in Coconut source)

#: readInt16 :: ByteString -> Maybe (Int16, ByteString)
readInt16 = _coconut_partial(_read_bounded, -(2**15), 2**15 - 1)  #619 (line in Coconut source)

#: readInt8 :: ByteString -> Maybe (Int8, ByteString)
readInt8 = _coconut_partial(_read_bounded, -(2**7), 2**7 - 1)  #622 (line in Coconut source)

#: readWord :: ByteString -> Maybe (Word, ByteString)
readWord = _coconut_partial(_read_unsigned, 2**64 - 1)  #625 (line in Coconut source)

#: readWord64 :: ByteString -> Maybe (Word64, ByteString)
readWord64 = _coconut_partial(_read_unsigned, 2**64 - 1)  #628 (line in Coconut source)

#: readWord32 :: ByteString -> Maybe (Word32, ByteString)
readWord32 = _coconut_partial(_read_unsigned, 2**32 - 1)  #631 (line in Coconut source)

#: readWord16 :: ByteString -> Maybe (Word16, ByteString)
readWord16 = _coconut_partial(_read_unsigned, 2**16 - 1)  #634 (line in Coconut source)

#: readWord8 :: ByteString -> Maybe (Word8, ByteString)
readWord8 = _coconut_partial(_read_unsigned, 2**8 - 1)  #637 (line in Coconut source)


@_coconut_tco  #640 (line in Coconut source)
def readNatural(bs: bytes) -> Maybe[(_coconut.typing.Tuple[int, bytes])]:  #640 (line in Coconut source)
    """
    readNatural :: ByteString -> Maybe (Natural, ByteString)
    """  #643 (line in Coconut source)
    if bs[:1].isdigit():  #644 (line in Coconut source)
        return _coconut_tail_call_of(readInt)(bs)  #644 (line in Coconut source)
    return nothing  #644 (line in Coconut source)


# Output:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readNatural)  #640 (line in Coconut source)


@_coconut_tco  #650 (line in Coconut source)
def putStrLn(bs: bytes) -> IO[Unit]:  #650 (line in Coconut source)
    """
    putStrLn :: ByteString -> IO ()
    """  #653 (line in Coconut source)
    return _coconut_tail_call_of(putStr)(bs + b"\n")  #654 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putStrLn)  #650 (line in Coconut source)


@_coconut_tco  #657 (line in Coconut source)
def hPutStrLn(handle: T.Any, bs: bytes) -> IO[Unit]:  #657 (line in Coconut source)
    """
    hPutStrLn :: Handle -> ByteString -> IO ()
    """  #660 (line in Coconut source)
    return _coconut_tail_call_of(hPut)(handle, bs + b"\n")  #661 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPutStrLn)  #657 (line in Coconut source)


__all__ = [  #664 (line in Coconut source)
    "ByteString",  #665 (line in Coconut source)
    "empty",  #666 (line in Coconut source)
    "singleton",  #667 (line in Coconut source)
    "pack",  #668 (line in Coconut source)
    "unpack",  #669 (line in Coconut source)
    "fromStrict",  #670 (line in Coconut source)
    "toStrict",  #671 (line in Coconut source)
    "cons",  #672 (line in Coconut source)
    "snoc",  #673 (line in Coconut source)
    "append",  #674 (line in Coconut source)
    "head",  #675 (line in Coconut source)
    "uncons",  #676 (line in Coconut source)
    "unsnoc",  #677 (line in Coconut source)
    "last",  #678 (line in Coconut source)
    "tail",  #679 (line in Coconut source)
    "init",  #680 (line in Coconut source)
    "null",  #681 (line in Coconut source)
    "length",  #682 (line in Coconut source)
    "map",  #683 (line in Coconut source)
    "reverse",  #684 (line in Coconut source)
    "intersperse",  #685 (line in Coconut source)
    "intercalate",  #686 (line in Coconut source)
    "transpose",  #687 (line in Coconut source)
    "foldl",  #688 (line in Coconut source)
    "foldl_",  #689 (line in Coconut source)
    "foldl1",  #690 (line in Coconut source)
    "foldl1_",  #691 (line in Coconut source)
    "foldr",  #692 (line in Coconut source)
    "foldr_",  #693 (line in Coconut source)
    "foldr1",  #694 (line in Coconut source)
    "foldr1_",  #695 (line in Coconut source)
    "concat",  #696 (line in Coconut source)
    "concatMap",  #697 (line in Coconut source)
    "any",  #698 (line in Coconut source)
    "all",  #699 (line in Coconut source)
    "maximum",  #700 (line in Coconut source)
    "minimum",  #701 (line in Coconut source)
    "scanl",  #702 (line in Coconut source)
    "scanl1",  #703 (line in Coconut source)
    "scanr",  #704 (line in Coconut source)
    "scanr1",  #705 (line in Coconut source)
    "mapAccumL",  #706 (line in Coconut source)
    "mapAccumR",  #707 (line in Coconut source)
    "replicate",  #708 (line in Coconut source)
    "unfoldr",  #709 (line in Coconut source)
    "unfoldrN",  #710 (line in Coconut source)
    "take",  #711 (line in Coconut source)
    "takeEnd",  #712 (line in Coconut source)
    "drop",  #713 (line in Coconut source)
    "dropEnd",  #714 (line in Coconut source)
    "splitAt",  #715 (line in Coconut source)
    "takeWhile",  #716 (line in Coconut source)
    "takeWhileEnd",  #717 (line in Coconut source)
    "dropWhile",  #718 (line in Coconut source)
    "dropWhileEnd",  #719 (line in Coconut source)
    "dropSpace",  #720 (line in Coconut source)
    "strip",  #721 (line in Coconut source)
    "span",  #722 (line in Coconut source)
    "spanEnd",  #723 (line in Coconut source)
    "break_",  #724 (line in Coconut source)
    "breakEnd",  #725 (line in Coconut source)
    "breakSubstring",  #726 (line in Coconut source)
    "group",  #727 (line in Coconut source)
    "groupBy",  #728 (line in Coconut source)
    "inits",  #729 (line in Coconut source)
    "tails",  #730 (line in Coconut source)
    "stripPrefix",  #731 (line in Coconut source)
    "stripSuffix",  #732 (line in Coconut source)
    "split",  #733 (line in Coconut source)
    "splitWith",  #734 (line in Coconut source)
    "lines",  #735 (line in Coconut source)
    "words",  #736 (line in Coconut source)
    "unlines",  #737 (line in Coconut source)
    "unwords",  #738 (line in Coconut source)
    "isPrefixOf",  #739 (line in Coconut source)
    "isSuffixOf",  #740 (line in Coconut source)
    "isInfixOf",  #741 (line in Coconut source)
    "elem",  #742 (line in Coconut source)
    "notElem",  #743 (line in Coconut source)
    "find",  #744 (line in Coconut source)
    "filter",  #745 (line in Coconut source)
    "partition",  #746 (line in Coconut source)
    "index",  #747 (line in Coconut source)
    "indexMaybe",  #748 (line in Coconut source)
    "elemIndex",  #749 (line in Coconut source)
    "elemIndexEnd",  #750 (line in Coconut source)
    "elemIndices",  #751 (line in Coconut source)
    "findIndex",  #752 (line in Coconut source)
    "findIndexEnd",  #753 (line in Coconut source)
    "findIndices",  #754 (line in Coconut source)
    "count",  #755 (line in Coconut source)
    "zip",  #756 (line in Coconut source)
    "zipWith",  #757 (line in Coconut source)
    "packZipWith",  #758 (line in Coconut source)
    "unzip",  #759 (line in Coconut source)
    "sort",  #760 (line in Coconut source)
    "copy",  #761 (line in Coconut source)
    "readInt",  #762 (line in Coconut source)
    "readInteger",  #763 (line in Coconut source)
    "readFile",  #764 (line in Coconut source)
    "writeFile",  #765 (line in Coconut source)
    "appendFile",  #766 (line in Coconut source)
    "hGet",  #767 (line in Coconut source)
    "hGetSome",  #768 (line in Coconut source)
    "hGetLine",  #769 (line in Coconut source)
    "hGetContents",  #770 (line in Coconut source)
    "hPut",  #771 (line in Coconut source)
    "hPutStr",  #772 (line in Coconut source)
    "hPutStrLn",  #773 (line in Coconut source)
    "putStr",  #774 (line in Coconut source)
    "putStrLn",  #775 (line in Coconut source)
    "getLine",  #776 (line in Coconut source)
    "getContents",  #777 (line in Coconut source)
    "interact",  #778 (line in Coconut source)
    "readInt64",  #779 (line in Coconut source)
    "readInt32",  #780 (line in Coconut source)
    "readInt16",  #781 (line in Coconut source)
    "readInt8",  #782 (line in Coconut source)
    "readWord",  #783 (line in Coconut source)
    "readWord64",  #784 (line in Coconut source)
    "readWord32",  #785 (line in Coconut source)
    "readWord16",  #786 (line in Coconut source)
    "readWord8",  #787 (line in Coconut source)
    "readNatural",  #788 (line in Coconut source)
    "initsNE",  #789 (line in Coconut source)
    "tailsNE",  #790 (line in Coconut source)
    "fromFilePath",  #791 (line in Coconut source)
    "toFilePath",  #792 (line in Coconut source)
    "hGetNonBlocking", "_coconut_op_U21_U3f"]  #793 (line in Coconut source)
