#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x987caab

# Compiled with Coconut version 3.4.0-post_dev113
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
    _coconut_header_info = ('3.4.0-post_dev113', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, max, min, reversed, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
    return (  #211 (line in Coconut source)
        (reduce)(lambda acc, c: func(c, acc),  #215 (line in Coconut source)
        (reversed)(  #214 (line in Coconut source)
        (unpack)(  #213 (line in Coconut source)
        _B._nonempty("foldr1", bs)))))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr1)  #207 (line in Coconut source)


foldr1_ = foldr1  #219 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def concatMap(func: _coconut.typing.Callable[[str], bytes], bs: bytes) -> bytes:  #222 (line in Coconut source)
    """
    concatMap :: (Char -> ByteString) -> ByteString -> ByteString
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(_B.concatMap)(_on_char(func), bs)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatMap)  #222 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def any(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> bool:  #229 (line in Coconut source)
    """
    any :: (Char -> Bool) -> ByteString -> Bool
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(_B.any)(_on_char(pred), bs)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #229 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def all(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> bool:  #236 (line in Coconut source)
    """
    all :: (Char -> Bool) -> ByteString -> Bool
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of(_B.all)(_on_char(pred), bs)  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #236 (line in Coconut source)


def maximum(bs: bytes) -> str:  #243 (line in Coconut source)
    """
    maximum :: ByteString -> Char
    """  #246 (line in Coconut source)
    return chr(_B.maximum(bs))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum)  #243 (line in Coconut source)


def minimum(bs: bytes) -> str:  #250 (line in Coconut source)
    """
    minimum :: ByteString -> Char
    """  #253 (line in Coconut source)
    return chr(_B.minimum(bs))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum)  #250 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def scanl(func: _coconut.typing.Callable[[str, str], str], z: str, bs: bytes) -> bytes:  #257 (line in Coconut source)
    """
    scanl :: (Char -> Char -> Char) -> Char -> ByteString -> ByteString
    """  #260 (line in Coconut source)
    return _coconut_tail_call_of((pack))(scan(func, unpack(bs), z))  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl)  #257 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def scanl1(func: _coconut.typing.Callable[[str, str], str], bs: bytes) -> bytes:  #264 (line in Coconut source)
    """
    scanl1 :: (Char -> Char -> Char) -> ByteString -> ByteString
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of((pack))(scan(func, unpack(bs)))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl1)  #264 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def scanr(func: _coconut.typing.Callable[[str, str], str], z: str, bs: bytes) -> bytes:  #271 (line in Coconut source)
    """
    scanr :: (Char -> Char -> Char) -> Char -> ByteString -> ByteString
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of((reverse))(  #275 (line in Coconut source)
        (pack)(  #277 (line in Coconut source)
        scan(lambda acc, c: func(c, acc), reversed(unpack(bs)), z)))  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr)  #271 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def scanr1(func: _coconut.typing.Callable[[str, str], str], bs: bytes) -> bytes:  #282 (line in Coconut source)
    """
    scanr1 :: (Char -> Char -> Char) -> ByteString -> ByteString
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of((reverse))(  #286 (line in Coconut source)
        (pack)(  #288 (line in Coconut source)
        scan(lambda acc, c: func(c, acc), reversed(unpack(bs)))))  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr1)  #282 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #293 (line in Coconut source)

@_coconut_tco  #296 (line in Coconut source)
def mapAccumL(func: _coconut.typing.Callable[[_coconut_typevar_A_3, str], (_coconut.typing.Tuple[_coconut_typevar_A_3, str])], acc: _coconut_typevar_A_3, bs: bytes) -> (_coconut.typing.Tuple[_coconut_typevar_A_3, bytes]):  #293 (line in Coconut source)
    """
    mapAccumL :: (acc -> Char -> (acc, Char)) -> acc -> ByteString -> (acc, ByteString)
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of(_B.mapAccumL)(lambda a, w: ((lambda r: (r[0], _w(r[1]))))(func(a, chr(w))), acc, bs)  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumL)  #293 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #300 (line in Coconut source)

@_coconut_tco  #303 (line in Coconut source)
def mapAccumR(func: _coconut.typing.Callable[[_coconut_typevar_A_4, str], (_coconut.typing.Tuple[_coconut_typevar_A_4, str])], acc: _coconut_typevar_A_4, bs: bytes) -> (_coconut.typing.Tuple[_coconut_typevar_A_4, bytes]):  #300 (line in Coconut source)
    """
    mapAccumR :: (acc -> Char -> (acc, Char)) -> acc -> ByteString -> (acc, ByteString)
    """  #303 (line in Coconut source)
    return _coconut_tail_call_of(_B.mapAccumR)(lambda a, w: ((lambda r: (r[0], _w(r[1]))))(func(a, chr(w))), acc, bs)  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumR)  #300 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def replicate(n: int, c: str) -> bytes:  #307 (line in Coconut source)
    """
    replicate :: Int -> Char -> ByteString
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(_B.replicate)(n, _w(c))  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #307 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #314 (line in Coconut source)

@_coconut_tco  #317 (line in Coconut source)
def unfoldr(func: _coconut.typing.Callable[[_coconut_typevar_B_0], Maybe[(_coconut.typing.Tuple[str, _coconut_typevar_B_0])]], seed: _coconut_typevar_B_0) -> bytes:  #314 (line in Coconut source)
    """
    unfoldr :: (a -> Maybe (Char, a)) -> a -> ByteString
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of((pack))(unfold(lambda b: maybe(None, ident, func(b)), seed))  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #314 (line in Coconut source)


_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #321 (line in Coconut source)

@_coconut_tco  #324 (line in Coconut source)
def unfoldrN(n: int, func: _coconut.typing.Callable[[_coconut_typevar_B_1], Maybe[(_coconut.typing.Tuple[str, _coconut_typevar_B_1])]], seed: _coconut_typevar_B_1) -> (_coconut.typing.Tuple[bytes, Maybe[_coconut_typevar_B_1]]):  #321 (line in Coconut source)
    """
    unfoldrN :: Int -> (a -> Maybe (Char, a)) -> a -> (ByteString, Maybe a)
    """  #324 (line in Coconut source)
    return _coconut_tail_call_of(_B.unfoldrN)(n, _coconut_base_compose(func, (_byte_step, 0, False)), seed)  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldrN)  #321 (line in Coconut source)


def _byte_step(step: T.Any) -> T.Any:  #328 (line in Coconut source)
    if TYPE_CHECKING:  #329 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((_w(c), b)) for [c, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #329 (line in Coconut source)
    else:  #329 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #329 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #329 (line in Coconut source)
            if TYPE_CHECKING:  #329 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #329 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #329 (line in Coconut source)
                c = _coconut_sentinel  #329 (line in Coconut source)
                b = _coconut_sentinel  #329 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #329 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #329 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #329 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((c, b))', _coconut_match_args, _coconut_match_kwargs)  #329 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #329 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #329 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((c, b))', _coconut_match_args, _coconut_match_kwargs)  #329 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_match_temp_0[0]  #329 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_0[1]  #329 (line in Coconut source)
            if _coconut_match_kwargs:  #329 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((c, b))', _coconut_match_args, _coconut_match_kwargs)  #329 (line in Coconut source)
            c = _coconut_match_set_name_c  #329 (line in Coconut source)
            b = _coconut_match_set_name_b  #329 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #329 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((c, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #329 (line in Coconut source)
            return (_w(c), b)  #329 (line in Coconut source)

    return fmap((((lambda _coconut_lambda_arg_0: ([((_w(c), b)) for [c, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), step)  #329 (line in Coconut source)


# Substrings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_byte_step)  #328 (line in Coconut source)


@_coconut_tco  #335 (line in Coconut source)
def takeWhile(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> bytes:  #335 (line in Coconut source)
    """
    takeWhile :: (Char -> Bool) -> ByteString -> ByteString
    """  #338 (line in Coconut source)
    return _coconut_tail_call_of(_B.takeWhile)(_on_char(pred), bs)  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #335 (line in Coconut source)


@_coconut_tco  #342 (line in Coconut source)
def takeWhileEnd(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> bytes:  #342 (line in Coconut source)
    """
    takeWhileEnd :: (Char -> Bool) -> ByteString -> ByteString
    """  #345 (line in Coconut source)
    return _coconut_tail_call_of(_B.takeWhileEnd)(_on_char(pred), bs)  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileEnd)  #342 (line in Coconut source)


@_coconut_tco  #349 (line in Coconut source)
def dropWhile(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> bytes:  #349 (line in Coconut source)
    """
    dropWhile :: (Char -> Bool) -> ByteString -> ByteString
    """  #352 (line in Coconut source)
    return _coconut_tail_call_of(_B.dropWhile)(_on_char(pred), bs)  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #349 (line in Coconut source)


@_coconut_tco  #356 (line in Coconut source)
def dropWhileEnd(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> bytes:  #356 (line in Coconut source)
    """
    dropWhileEnd :: (Char -> Bool) -> ByteString -> ByteString
    """  #359 (line in Coconut source)
    return _coconut_tail_call_of(_B.dropWhileEnd)(_on_char(pred), bs)  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileEnd)  #356 (line in Coconut source)


@_coconut_tco  #363 (line in Coconut source)
def dropSpace(bs: bytes) -> bytes:  #363 (line in Coconut source)
    """
    dropSpace :: ByteString -> ByteString
    -- drops leading (Latin-1) whitespace
    """  #367 (line in Coconut source)
    return _coconut_tail_call_of(dropWhile)(((lambda _coconut_obj: _coconut_obj.isspace()) if TYPE_CHECKING else _coconut.operator.methodcaller("isspace")), bs)  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropSpace)  #363 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def span(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #371 (line in Coconut source)
    """
    span :: (Char -> Bool) -> ByteString -> (ByteString, ByteString)
    """  #374 (line in Coconut source)
    return _coconut_tail_call_of(_B.span)(_on_char(pred), bs)  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #371 (line in Coconut source)


@_coconut_tco  #378 (line in Coconut source)
def spanEnd(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #378 (line in Coconut source)
    """
    spanEnd :: (Char -> Bool) -> ByteString -> (ByteString, ByteString)
    """  #381 (line in Coconut source)
    return _coconut_tail_call_of(_B.spanEnd)(_on_char(pred), bs)  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanEnd)  #378 (line in Coconut source)


@_coconut_tco  #385 (line in Coconut source)
def break_(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #385 (line in Coconut source)
    """
    break :: (Char -> Bool) -> ByteString -> (ByteString, ByteString)
    """  #388 (line in Coconut source)
    return _coconut_tail_call_of(_B.break_)(_on_char(pred), bs)  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(break_)  #385 (line in Coconut source)


@_coconut_tco  #392 (line in Coconut source)
def breakEnd(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #392 (line in Coconut source)
    """
    breakEnd :: (Char -> Bool) -> ByteString -> (ByteString, ByteString)
    """  #395 (line in Coconut source)
    return _coconut_tail_call_of(_B.breakEnd)(_on_char(pred), bs)  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakEnd)  #392 (line in Coconut source)


@_coconut_tco  #399 (line in Coconut source)
def groupBy(eq: _coconut.typing.Callable[[str, str], bool], bs: bytes) -> T.List[bytes]:  #399 (line in Coconut source)
    """
    groupBy :: (Char -> Char -> Bool) -> ByteString -> [ByteString]
    """  #402 (line in Coconut source)
    return _coconut_tail_call_of(_B.groupBy)(lambda a, b: eq(chr(a), chr(b)), bs)  #403 (line in Coconut source)


# Breaking into many substrings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #399 (line in Coconut source)


@_coconut_tco  #409 (line in Coconut source)
def split(c: str, bs: bytes) -> T.List[bytes]:  #409 (line in Coconut source)
    """
    split :: Char -> ByteString -> [ByteString]
    """  #412 (line in Coconut source)
    return _coconut_tail_call_of(_B.split)(_w(c), bs)  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #409 (line in Coconut source)


@_coconut_tco  #416 (line in Coconut source)
def splitWith(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> T.List[bytes]:  #416 (line in Coconut source)
    """
    splitWith :: (Char -> Bool) -> ByteString -> [ByteString]
    """  #419 (line in Coconut source)
    return _coconut_tail_call_of(_B.splitWith)(_on_char(pred), bs)  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitWith)  #416 (line in Coconut source)


def lines(bs: bytes) -> T.List[bytes]:  #423 (line in Coconut source)
    """
    lines :: ByteString -> [ByteString]
    -- splits at "\\n" only (a final newline doesn't start another line)
    """  #427 (line in Coconut source)
    return bs.split(b"\n")[:-1 if bs.endswith(b"\n") else None] if bs else []  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lines)  #423 (line in Coconut source)


@_coconut_tco  #431 (line in Coconut source)
def words(bs: bytes) -> T.List[bytes]:  #431 (line in Coconut source)
    """
    words :: ByteString -> [ByteString]
    """  #434 (line in Coconut source)
    return _coconut_tail_call_of(bs.split)()  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(words)  #431 (line in Coconut source)


def unlines(bss: _coconut.typing.Iterable[bytes]) -> bytes:  #438 (line in Coconut source)
    """
    unlines :: [ByteString] -> ByteString
    """  #441 (line in Coconut source)
    return b"".join((line + b"\n" for line in bss))  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unlines)  #438 (line in Coconut source)


def unwords(bss: _coconut.typing.Iterable[bytes]) -> bytes:  #445 (line in Coconut source)
    """
    unwords :: [ByteString] -> ByteString
    """  #448 (line in Coconut source)
    return b" ".join(bss)  #449 (line in Coconut source)


# Searching and indexing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unwords)  #445 (line in Coconut source)


def elem(c: str, bs: bytes) -> bool:  #455 (line in Coconut source)
    """
    elem :: Char -> ByteString -> Bool
    """  #458 (line in Coconut source)
    return _w(c) in bs  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #455 (line in Coconut source)


def notElem(c: str, bs: bytes) -> bool:  #462 (line in Coconut source)
    """
    notElem :: Char -> ByteString -> Bool
    """  #465 (line in Coconut source)
    return _w(c) not in bs  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem)  #462 (line in Coconut source)


@_coconut_tco  #469 (line in Coconut source)
def find(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> Maybe[str]:  #469 (line in Coconut source)
    """
    find :: (Char -> Bool) -> ByteString -> Maybe Char
    """  #472 (line in Coconut source)
    return _coconut_tail_call_of((_maybe_char))(_B.find(_on_char(pred), bs))  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #469 (line in Coconut source)


@_coconut_tco  #476 (line in Coconut source)
def filter(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> bytes:  #476 (line in Coconut source)
    """
    filter :: (Char -> Bool) -> ByteString -> ByteString
    """  #479 (line in Coconut source)
    return _coconut_tail_call_of(_B.filter)(_on_char(pred), bs)  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #476 (line in Coconut source)


@_coconut_tco  #483 (line in Coconut source)
def partition(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #483 (line in Coconut source)
    """
    partition :: (Char -> Bool) -> ByteString -> (ByteString, ByteString)
    """  #486 (line in Coconut source)
    return _coconut_tail_call_of(_B.partition)(_on_char(pred), bs)  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #483 (line in Coconut source)


def index(bs: bytes, n: int) -> str:  #490 (line in Coconut source)
    """
    index :: ByteString -> Int -> Char
    """  #493 (line in Coconut source)
    return chr(_B.index(bs, n))  #494 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #490 (line in Coconut source)


@_coconut_tco  #497 (line in Coconut source)
def indexMaybe(bs: bytes, n: int) -> Maybe[str]:  #497 (line in Coconut source)
    """
    indexMaybe :: ByteString -> Int -> Maybe Char
    """  #500 (line in Coconut source)
    return _coconut_tail_call_of((_maybe_char))(_B.indexMaybe(bs, n))  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indexMaybe)  #497 (line in Coconut source)


@_coconut_tco  #504 (line in Coconut source)
def elemIndex(c: str, bs: bytes) -> Maybe[int]:  #504 (line in Coconut source)
    """
    elemIndex :: Char -> ByteString -> Maybe Int
    """  #507 (line in Coconut source)
    return _coconut_tail_call_of(_B.elemIndex)(_w(c), bs)  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndex)  #504 (line in Coconut source)


@_coconut_tco  #511 (line in Coconut source)
def elemIndexEnd(c: str, bs: bytes) -> Maybe[int]:  #511 (line in Coconut source)
    """
    elemIndexEnd :: Char -> ByteString -> Maybe Int
    """  #514 (line in Coconut source)
    return _coconut_tail_call_of(_B.elemIndexEnd)(_w(c), bs)  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndexEnd)  #511 (line in Coconut source)


@_coconut_tco  #518 (line in Coconut source)
def elemIndices(c: str, bs: bytes) -> T.List[int]:  #518 (line in Coconut source)
    """
    elemIndices :: Char -> ByteString -> [Int]
    """  #521 (line in Coconut source)
    return _coconut_tail_call_of(_B.elemIndices)(_w(c), bs)  #522 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndices)  #518 (line in Coconut source)


@_coconut_tco  #525 (line in Coconut source)
def findIndex(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> Maybe[int]:  #525 (line in Coconut source)
    """
    findIndex :: (Char -> Bool) -> ByteString -> Maybe Int
    """  #528 (line in Coconut source)
    return _coconut_tail_call_of(_B.findIndex)(_on_char(pred), bs)  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #525 (line in Coconut source)


@_coconut_tco  #532 (line in Coconut source)
def findIndexEnd(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> Maybe[int]:  #532 (line in Coconut source)
    """
    findIndexEnd :: (Char -> Bool) -> ByteString -> Maybe Int
    """  #535 (line in Coconut source)
    return _coconut_tail_call_of(_B.findIndexEnd)(_on_char(pred), bs)  #536 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndexEnd)  #532 (line in Coconut source)


@_coconut_tco  #539 (line in Coconut source)
def findIndices(pred: _coconut.typing.Callable[[str], bool], bs: bytes) -> T.List[int]:  #539 (line in Coconut source)
    """
    findIndices :: (Char -> Bool) -> ByteString -> [Int]
    """  #542 (line in Coconut source)
    return _coconut_tail_call_of(_B.findIndices)(_on_char(pred), bs)  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndices)  #539 (line in Coconut source)


@_coconut_tco  #546 (line in Coconut source)
def count(c: str, bs: bytes) -> int:  #546 (line in Coconut source)
    """
    count :: Char -> ByteString -> Int
    """  #549 (line in Coconut source)
    return _coconut_tail_call_of(_B.count)(_w(c), bs)  #550 (line in Coconut source)


# Zipping:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #546 (line in Coconut source)


def zip(a: bytes, b: bytes) -> T.List[(_coconut.typing.Tuple[str, str])]:  #556 (line in Coconut source)
    """
    zip :: ByteString -> ByteString -> [(Char, Char)]
    """  #559 (line in Coconut source)
    return list(_builtins.zip(unpack(a), unpack(b)))  #560 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip)  #556 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #563 (line in Coconut source)

def zipWith(func: _coconut.typing.Callable[[str, str], _coconut_typevar_A_5], a: bytes, b: bytes) -> T.List[_coconut_typevar_A_5]:  #563 (line in Coconut source)
    """
    zipWith :: (Char -> Char -> a) -> ByteString -> ByteString -> [a]
    """  #566 (line in Coconut source)
    return list(_builtins.map(func, unpack(a), unpack(b)))  #567 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #563 (line in Coconut source)


@_coconut_tco  #570 (line in Coconut source)
def packZipWith(func: _coconut.typing.Callable[[str, str], str], a: bytes, b: bytes) -> bytes:  #570 (line in Coconut source)
    """
    packZipWith :: (Char -> Char -> Char) -> ByteString -> ByteString -> ByteString
    """  #573 (line in Coconut source)
    return _coconut_tail_call_of((pack))(_builtins.map(func, unpack(a), unpack(b)))  #574 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(packZipWith)  #570 (line in Coconut source)


def unzip(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, str])]) -> (_coconut.typing.Tuple[bytes, bytes]):  #577 (line in Coconut source)
    """
    unzip :: [(Char, Char)] -> (ByteString, ByteString)
    """  #580 (line in Coconut source)
    _coconut_where_ps_0 = list(pairs)  #582 (line in Coconut source)


    # Reading numbers:


    return (pack((a for a, _ in _coconut_where_ps_0)), pack((b for _, b in _coconut_where_ps_0)))  #581 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip)  #577 (line in Coconut source)


@_coconut_tco  #588 (line in Coconut source)
def readInt(bs: bytes) -> Maybe[(_coconut.typing.Tuple[int, bytes])]:  #588 (line in Coconut source)
    """
    readInt :: ByteString -> Maybe (Int, ByteString)
    -- an optionally signed decimal number at the start of bs, and the rest
    """  #592 (line in Coconut source)
    _coconut_where_sign_len_0 = 1 if bs[:1] in (b"-", b"+") else 0  #597 (line in Coconut source)
    _coconut_where_n_digits_0 = len(_B.takeWhile(((lambda _: 48 <= _ <= 57) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: 48 <= _ <= 57)), bs[_coconut_where_sign_len_0:]))  #598 (line in Coconut source)


    if _coconut_where_n_digits_0:  #594 (line in Coconut source)
        return _coconut_tail_call_of(Just)((int(bs[:_coconut_where_sign_len_0 + _coconut_where_n_digits_0]), bs[_coconut_where_sign_len_0 + _coconut_where_n_digits_0:]))  #594 (line in Coconut source)
    return nothing  #595 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(readInt)  #588 (line in Coconut source)


readInteger = readInt  #601 (line in Coconut source)


def _read_bounded(lo: int, hi: int, bs: bytes) -> Maybe[(_coconut.typing.Tuple[int, bytes])]:  #604 (line in Coconut source)
    """readInt, but Nothing if the number isn't between lo and hi."""  #605 (line in Coconut source)
    _coconut_where_result_0 = readInt(bs)  #607 (line in Coconut source)


    return _coconut_where_result_0 if (isinstance)(_coconut_where_result_0, Just) and lo <= _coconut_where_result_0.x[0] <= hi else nothing  #606 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_bounded)  #604 (line in Coconut source)


@_coconut_tco  #610 (line in Coconut source)
def _read_unsigned(hi: int, bs: bytes) -> Maybe[(_coconut.typing.Tuple[int, bytes])]:  #610 (line in Coconut source)
    """_read_bounded, for the types whose numbers can't have a sign."""  #611 (line in Coconut source)
    if bs[:1].isdigit():  #612 (line in Coconut source)
        return _coconut_tail_call_of(_read_bounded)(0, hi, bs)  #612 (line in Coconut source)
    return nothing  #612 (line in Coconut source)


# These give Nothing if the number is too big for the type:

#: readInt64 :: ByteString -> Maybe (Int64, ByteString)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_unsigned)  #610 (line in Coconut source)


readInt64 = _coconut_partial(_read_bounded, -(2**63), 2**63 - 1)  #618 (line in Coconut source)

#: readInt32 :: ByteString -> Maybe (Int32, ByteString)
readInt32 = _coconut_partial(_read_bounded, -(2**31), 2**31 - 1)  #621 (line in Coconut source)

#: readInt16 :: ByteString -> Maybe (Int16, ByteString)
readInt16 = _coconut_partial(_read_bounded, -(2**15), 2**15 - 1)  #624 (line in Coconut source)

#: readInt8 :: ByteString -> Maybe (Int8, ByteString)
readInt8 = _coconut_partial(_read_bounded, -(2**7), 2**7 - 1)  #627 (line in Coconut source)

#: readWord :: ByteString -> Maybe (Word, ByteString)
readWord = _coconut_partial(_read_unsigned, 2**64 - 1)  #630 (line in Coconut source)

#: readWord64 :: ByteString -> Maybe (Word64, ByteString)
readWord64 = _coconut_partial(_read_unsigned, 2**64 - 1)  #633 (line in Coconut source)

#: readWord32 :: ByteString -> Maybe (Word32, ByteString)
readWord32 = _coconut_partial(_read_unsigned, 2**32 - 1)  #636 (line in Coconut source)

#: readWord16 :: ByteString -> Maybe (Word16, ByteString)
readWord16 = _coconut_partial(_read_unsigned, 2**16 - 1)  #639 (line in Coconut source)

#: readWord8 :: ByteString -> Maybe (Word8, ByteString)
readWord8 = _coconut_partial(_read_unsigned, 2**8 - 1)  #642 (line in Coconut source)


@_coconut_tco  #645 (line in Coconut source)
def readNatural(bs: bytes) -> Maybe[(_coconut.typing.Tuple[int, bytes])]:  #645 (line in Coconut source)
    """
    readNatural :: ByteString -> Maybe (Natural, ByteString)
    """  #648 (line in Coconut source)
    if bs[:1].isdigit():  #649 (line in Coconut source)
        return _coconut_tail_call_of(readInt)(bs)  #649 (line in Coconut source)
    return nothing  #649 (line in Coconut source)


# Output:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readNatural)  #645 (line in Coconut source)


@_coconut_tco  #655 (line in Coconut source)
def putStrLn(bs: bytes) -> IO[Unit]:  #655 (line in Coconut source)
    """
    putStrLn :: ByteString -> IO ()
    """  #658 (line in Coconut source)
    return _coconut_tail_call_of(putStr)(bs + b"\n")  #659 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putStrLn)  #655 (line in Coconut source)


@_coconut_tco  #662 (line in Coconut source)
def hPutStrLn(handle: T.Any, bs: bytes) -> IO[Unit]:  #662 (line in Coconut source)
    """
    hPutStrLn :: Handle -> ByteString -> IO ()
    """  #665 (line in Coconut source)
    return _coconut_tail_call_of(hPut)(handle, bs + b"\n")  #666 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPutStrLn)  #662 (line in Coconut source)


__all__ = [  #669 (line in Coconut source)
    "ByteString",  #670 (line in Coconut source)
    "empty",  #671 (line in Coconut source)
    "singleton",  #672 (line in Coconut source)
    "pack",  #673 (line in Coconut source)
    "unpack",  #674 (line in Coconut source)
    "fromStrict",  #675 (line in Coconut source)
    "toStrict",  #676 (line in Coconut source)
    "cons",  #677 (line in Coconut source)
    "snoc",  #678 (line in Coconut source)
    "append",  #679 (line in Coconut source)
    "head",  #680 (line in Coconut source)
    "uncons",  #681 (line in Coconut source)
    "unsnoc",  #682 (line in Coconut source)
    "last",  #683 (line in Coconut source)
    "tail",  #684 (line in Coconut source)
    "init",  #685 (line in Coconut source)
    "null",  #686 (line in Coconut source)
    "length",  #687 (line in Coconut source)
    "map",  #688 (line in Coconut source)
    "reverse",  #689 (line in Coconut source)
    "intersperse",  #690 (line in Coconut source)
    "intercalate",  #691 (line in Coconut source)
    "transpose",  #692 (line in Coconut source)
    "foldl",  #693 (line in Coconut source)
    "foldl_",  #694 (line in Coconut source)
    "foldl1",  #695 (line in Coconut source)
    "foldl1_",  #696 (line in Coconut source)
    "foldr",  #697 (line in Coconut source)
    "foldr_",  #698 (line in Coconut source)
    "foldr1",  #699 (line in Coconut source)
    "foldr1_",  #700 (line in Coconut source)
    "concat",  #701 (line in Coconut source)
    "concatMap",  #702 (line in Coconut source)
    "any",  #703 (line in Coconut source)
    "all",  #704 (line in Coconut source)
    "maximum",  #705 (line in Coconut source)
    "minimum",  #706 (line in Coconut source)
    "scanl",  #707 (line in Coconut source)
    "scanl1",  #708 (line in Coconut source)
    "scanr",  #709 (line in Coconut source)
    "scanr1",  #710 (line in Coconut source)
    "mapAccumL",  #711 (line in Coconut source)
    "mapAccumR",  #712 (line in Coconut source)
    "replicate",  #713 (line in Coconut source)
    "unfoldr",  #714 (line in Coconut source)
    "unfoldrN",  #715 (line in Coconut source)
    "take",  #716 (line in Coconut source)
    "takeEnd",  #717 (line in Coconut source)
    "drop",  #718 (line in Coconut source)
    "dropEnd",  #719 (line in Coconut source)
    "splitAt",  #720 (line in Coconut source)
    "takeWhile",  #721 (line in Coconut source)
    "takeWhileEnd",  #722 (line in Coconut source)
    "dropWhile",  #723 (line in Coconut source)
    "dropWhileEnd",  #724 (line in Coconut source)
    "dropSpace",  #725 (line in Coconut source)
    "strip",  #726 (line in Coconut source)
    "span",  #727 (line in Coconut source)
    "spanEnd",  #728 (line in Coconut source)
    "break_",  #729 (line in Coconut source)
    "breakEnd",  #730 (line in Coconut source)
    "breakSubstring",  #731 (line in Coconut source)
    "group",  #732 (line in Coconut source)
    "groupBy",  #733 (line in Coconut source)
    "inits",  #734 (line in Coconut source)
    "tails",  #735 (line in Coconut source)
    "stripPrefix",  #736 (line in Coconut source)
    "stripSuffix",  #737 (line in Coconut source)
    "split",  #738 (line in Coconut source)
    "splitWith",  #739 (line in Coconut source)
    "lines",  #740 (line in Coconut source)
    "words",  #741 (line in Coconut source)
    "unlines",  #742 (line in Coconut source)
    "unwords",  #743 (line in Coconut source)
    "isPrefixOf",  #744 (line in Coconut source)
    "isSuffixOf",  #745 (line in Coconut source)
    "isInfixOf",  #746 (line in Coconut source)
    "elem",  #747 (line in Coconut source)
    "notElem",  #748 (line in Coconut source)
    "find",  #749 (line in Coconut source)
    "filter",  #750 (line in Coconut source)
    "partition",  #751 (line in Coconut source)
    "index",  #752 (line in Coconut source)
    "indexMaybe",  #753 (line in Coconut source)
    "elemIndex",  #754 (line in Coconut source)
    "elemIndexEnd",  #755 (line in Coconut source)
    "elemIndices",  #756 (line in Coconut source)
    "findIndex",  #757 (line in Coconut source)
    "findIndexEnd",  #758 (line in Coconut source)
    "findIndices",  #759 (line in Coconut source)
    "count",  #760 (line in Coconut source)
    "zip",  #761 (line in Coconut source)
    "zipWith",  #762 (line in Coconut source)
    "packZipWith",  #763 (line in Coconut source)
    "unzip",  #764 (line in Coconut source)
    "sort",  #765 (line in Coconut source)
    "copy",  #766 (line in Coconut source)
    "readInt",  #767 (line in Coconut source)
    "readInteger",  #768 (line in Coconut source)
    "readFile",  #769 (line in Coconut source)
    "writeFile",  #770 (line in Coconut source)
    "appendFile",  #771 (line in Coconut source)
    "hGet",  #772 (line in Coconut source)
    "hGetSome",  #773 (line in Coconut source)
    "hGetLine",  #774 (line in Coconut source)
    "hGetContents",  #775 (line in Coconut source)
    "hPut",  #776 (line in Coconut source)
    "hPutStr",  #777 (line in Coconut source)
    "hPutStrLn",  #778 (line in Coconut source)
    "putStr",  #779 (line in Coconut source)
    "putStrLn",  #780 (line in Coconut source)
    "getLine",  #781 (line in Coconut source)
    "getContents",  #782 (line in Coconut source)
    "interact",  #783 (line in Coconut source)
    "readInt64",  #784 (line in Coconut source)
    "readInt32",  #785 (line in Coconut source)
    "readInt16",  #786 (line in Coconut source)
    "readInt8",  #787 (line in Coconut source)
    "readWord",  #788 (line in Coconut source)
    "readWord64",  #789 (line in Coconut source)
    "readWord32",  #790 (line in Coconut source)
    "readWord16",  #791 (line in Coconut source)
    "readWord8",  #792 (line in Coconut source)
    "readNatural",  #793 (line in Coconut source)
    "initsNE",  #794 (line in Coconut source)
    "tailsNE",  #795 (line in Coconut source)
    "fromFilePath",  #796 (line in Coconut source)
    "toFilePath",  #797 (line in Coconut source)
    "hGetNonBlocking", "_coconut_op_U21_U3f"]  #798 (line in Coconut source)
