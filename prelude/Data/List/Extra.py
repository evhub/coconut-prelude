#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc2ae57e8

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Data/List/Extra.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.List.Extra (the extra package): more functions on lists and strings,
along with everything in Data.List.

    breakOn("::", "a::b::c") == ("a", "::b::c")
    groupSort([(1, "t"), (3, "t"), (2, "e"), (2, "s")]) == [(1, ["t"]), (2, ["e", "s"]), (3, ["t"])]

Slices of a str are strs, as everywhere in the prelude.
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #11 (line in Coconut source)
import html as _html  #12 (line in Coconut source)
import json as _json  #13 (line in Coconut source)
from collections.abc import Sequence as _Sequence  #14 (line in Coconut source)

# Coconut's map, before Data.List's shadows it
_map: T.Any = map  #17 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #17 (line in Coconut source)

from prelude.base.classes import mappend  #19 (line in Coconut source)
from prelude.base.classes import mempty  #19 (line in Coconut source)
from prelude.base.classes import rebuild  #19 (line in Coconut source)
from prelude.base.enum import enumFrom  #20 (line in Coconut source)
from prelude.base.enum import enumFromTo  #20 (line in Coconut source)
from prelude.base.enum import minBound  #20 (line in Coconut source)
from prelude.base.enum import maxBound  #20 (line in Coconut source)
from prelude.base.operators import _coconut_op_U21_U3f  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import nothing  #22 (line in Coconut source)
from prelude.base.types import compare  #22 (line in Coconut source)
from prelude.base.types import lt  #22 (line in Coconut source)
from prelude.base.types import eq  #22 (line in Coconut source)
from prelude.base.types import gt  #22 (line in Coconut source)
from prelude.Data.List import *  # NOQA (re-exported)  #23 (line in Coconut source)
import prelude.Data.List as _List  #24 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #25 (line in Coconut source)
from prelude.Data.List.NonEmpty import fromList  #25 (line in Coconut source)
from prelude.Data.List.Split import splitOn  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.List.Split import chunksOf  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.List.Split import splitWhen  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.List.Split import wordsBy  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.List.Split import linesBy  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.typevars import TypeForm  #27 (line in Coconut source)


@_coconut_tco  #30 (line in Coconut source)
def _seq(xs: T.Any) -> T.Any:  #30 (line in Coconut source)
    if (isinstance)(xs, _Sequence):  #30 (line in Coconut source)
        return xs  #30 (line in Coconut source)
    return _coconut_tail_call_of(list)(xs)  #30 (line in Coconut source)


# Strings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seq)  #30 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def lower(s: str) -> str:  #36 (line in Coconut source)
    """
    lower :: String -> String
    """  #39 (line in Coconut source)
    return _coconut_tail_call_of(s.lower)()  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lower)  #36 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def upper(s: str) -> str:  #43 (line in Coconut source)
    """
    upper :: String -> String
    """  #46 (line in Coconut source)
    return _coconut_tail_call_of(s.upper)()  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upper)  #43 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def trim(s: str) -> str:  #50 (line in Coconut source)
    """
    trim :: String -> String
    -- without the spaces at both ends
    """  #54 (line in Coconut source)
    return _coconut_tail_call_of(s.strip)()  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trim)  #50 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def trimStart(s: str) -> str:  #58 (line in Coconut source)
    """
    trimStart :: String -> String
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of(s.lstrip)()  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trimStart)  #58 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def trimEnd(s: str) -> str:  #65 (line in Coconut source)
    """
    trimEnd :: String -> String
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(s.rstrip)()  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trimEnd)  #65 (line in Coconut source)


def word1(s: str) -> (_coconut.typing.Tuple[str, str]):  #72 (line in Coconut source)
    """
    word1 :: String -> (String, String)
    -- the first word, and the rest of the string from the second one
    """  #76 (line in Coconut source)
    _coconut_where_parts_0 = [*s.split(maxsplit=1), "", ""]  #78 (line in Coconut source)


    return (_coconut_where_parts_0[0], _coconut_where_parts_0[1])  #77 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(word1)  #72 (line in Coconut source)


def line1(s: str) -> (_coconut.typing.Tuple[str, str]):  #81 (line in Coconut source)
    """
    line1 :: String -> (String, String)
    -- the first line, and the rest of the string
    """  #85 (line in Coconut source)
    (_coconut_where_first_0, _coconut_where___0, _coconut_where_rest_0) = s.partition("\n")  #87 (line in Coconut source)


    return (_coconut_where_first_0, _coconut_where_rest_0)  #86 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(line1)  #81 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def escapeHTML(s: str) -> str:  #90 (line in Coconut source)
    """
    escapeHTML :: String -> String
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(_html.escape(s).replace)("&#x27;", "&#39;")  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(escapeHTML)  #90 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def unescapeHTML(s: str) -> str:  #97 (line in Coconut source)
    """
    unescapeHTML :: String -> String
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(_html.unescape)(s)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unescapeHTML)  #97 (line in Coconut source)


def escapeJSON(s: str) -> str:  #104 (line in Coconut source)
    """
    escapeJSON :: String -> String
    -- what goes between the quotes of a JSON string
    """  #108 (line in Coconut source)
    return _json.dumps(s, ensure_ascii=False)[1:-1]  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(escapeJSON)  #104 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def unescapeJSON(s: str) -> str:  #112 (line in Coconut source)
    """
    unescapeJSON :: String -> String
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(_json.loads)('"' + s + '"', strict=False)  #116 (line in Coconut source)


# Splitting:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unescapeJSON)  #112 (line in Coconut source)


def dropEnd(n: int, xs: T.Any) -> T.Any:  #122 (line in Coconut source)
    """
    dropEnd :: Int -> [a] -> [a]
    """  #125 (line in Coconut source)
    return splitAtEnd(n, xs)[0]  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropEnd)  #122 (line in Coconut source)


def takeEnd(n: int, xs: T.Any) -> T.Any:  #129 (line in Coconut source)
    """
    takeEnd :: Int -> [a] -> [a]
    """  #132 (line in Coconut source)
    return splitAtEnd(n, xs)[1]  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeEnd)  #129 (line in Coconut source)


def splitAtEnd(n: int, xs: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #136 (line in Coconut source)
    """
    splitAtEnd :: Int -> [a] -> ([a], [a])
    -- the last n elements, and the ones before them
    """  #140 (line in Coconut source)
    _coconut_where_ys_0 = _seq(xs)  #142 (line in Coconut source)
    _coconut_where_i_0 = max(len(_coconut_where_ys_0) - max(n, 0), 0)  #143 (line in Coconut source)


    return (_coconut_where_ys_0[:_coconut_where_i_0], _coconut_where_ys_0[_coconut_where_i_0:])  #141 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAtEnd)  #136 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def spanEnd(pred: _coconut.typing.Callable[[T.Any], bool], xs: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #146 (line in Coconut source)
    """
    spanEnd :: (a -> Bool) -> [a] -> ([a], [a])
    -- span, but from the end: spanEnd(isLower, "youRE") == ("youRE", "")
    """  #150 (line in Coconut source)
    _coconut_where_ys_1 = _seq(xs)  #152 (line in Coconut source)


    return _coconut_tail_call_of(splitAtEnd)(len(list(takewhile(pred, reversed(_coconut_where_ys_1)))), _coconut_where_ys_1)  #151 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanEnd)  #146 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def breakEnd(pred: _coconut.typing.Callable[[T.Any], bool], xs: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #155 (line in Coconut source)
    """
    breakEnd :: (a -> Bool) -> [a] -> ([a], [a])
    -- breakEnd(isLower, "youRE") == ("you", "RE")
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(spanEnd)(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), xs)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakEnd)  #155 (line in Coconut source)


def takeWhileEnd(pred: _coconut.typing.Callable[[T.Any], bool], xs: T.Any) -> T.Any:  #163 (line in Coconut source)
    """
    takeWhileEnd :: (a -> Bool) -> [a] -> [a]
    """  #166 (line in Coconut source)
    return spanEnd(pred, xs)[1]  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileEnd)  #163 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def _like(xs: T.Any, items: _coconut.typing.Iterable[T.Any]) -> T.Any:  #170 (line in Coconut source)
    return _coconut_tail_call_of(rebuild)(xs if (isinstance)(xs, _Sequence) else [], items)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_like)  #170 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def _find(needle: T.Any, xs: T.Any, starts: _coconut.typing.Iterable[int]) -> Maybe[int]:  #173 (line in Coconut source)
    """The first of some positions in xs that needle is at."""  #174 (line in Coconut source)
    n = len(needle)  #175 (line in Coconut source)
    return _coconut_tail_call_of(next)((Just(i) for i in starts if xs[i:i + n] == needle), nothing)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find)  #173 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def _positions(needle: T.Any, xs: T.Any) -> range:  #179 (line in Coconut source)
    return _coconut_tail_call_of(range)(len(xs) - len(needle) + 1)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_positions)  #179 (line in Coconut source)


def breakOn(needle: T.Any, xs: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #182 (line in Coconut source)
    """
    breakOn :: Eq a => [a] -> [a] -> ([a], [a])
    -- what's before the first needle, and the rest starting from it
    """  #186 (line in Coconut source)
    _coconut_where_ys_2 = _seq(xs)  #188 (line in Coconut source)
    _coconut_where_i_1 = _find(needle, _coconut_where_ys_2, _positions(needle, _coconut_where_ys_2))  #189 (line in Coconut source)


    return (_coconut_where_ys_2[:_coconut_where_i_1.x], _coconut_where_ys_2[_coconut_where_i_1.x:]) if (isinstance)(_coconut_where_i_1, Just) else (_coconut_where_ys_2, _coconut_where_ys_2[:0])  #187 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakOn)  #182 (line in Coconut source)


def breakOnEnd(needle: T.Any, xs: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #192 (line in Coconut source)
    """
    breakOnEnd :: Eq a => [a] -> [a] -> ([a], [a])
    -- everything up to the last needle, including it, and what's after it
    """  #196 (line in Coconut source)
    _coconut_where_ys_3 = _seq(xs)  #198 (line in Coconut source)
    _coconut_where_n_0 = len(needle)  #199 (line in Coconut source)
    _coconut_where_i_2 = _find(needle, _coconut_where_ys_3, _positions(needle, _coconut_where_ys_3)[::-1])  #200 (line in Coconut source)


    return (_coconut_where_ys_3[:_coconut_where_i_2.x + _coconut_where_n_0], _coconut_where_ys_3[_coconut_where_i_2.x + _coconut_where_n_0:]) if (isinstance)(_coconut_where_i_2, Just) else (_coconut_where_ys_3[:0], _coconut_where_ys_3)  #197 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakOnEnd)  #192 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def stripInfix(needle: T.Any, xs: T.Any) -> Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]:  #203 (line in Coconut source)
    """
    stripInfix :: Eq a => [a] -> [a] -> Maybe ([a], [a])
    -- what's before and after the first needle, if there is one
    """  #207 (line in Coconut source)
    _coconut_where_ys_4 = _seq(xs)  #209 (line in Coconut source)
    _coconut_where_i_3 = _find(needle, _coconut_where_ys_4, _positions(needle, _coconut_where_ys_4))  #210 (line in Coconut source)


    if (isinstance)(_coconut_where_i_3, Just):  #208 (line in Coconut source)
        return _coconut_tail_call_of(Just)((_coconut_where_ys_4[:_coconut_where_i_3.x], _coconut_where_ys_4[_coconut_where_i_3.x + len(needle):]))  #208 (line in Coconut source)
    return nothing  #208 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripInfix)  #203 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def stripInfixEnd(needle: T.Any, xs: T.Any) -> Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]:  #213 (line in Coconut source)
    """
    stripInfixEnd :: Eq a => [a] -> [a] -> Maybe ([a], [a])
    -- what's before and after the last needle, if there is one
    """  #217 (line in Coconut source)
    _coconut_where_ys_5 = _seq(xs)  #219 (line in Coconut source)
    _coconut_where_i_4 = _find(needle, _coconut_where_ys_5, _positions(needle, _coconut_where_ys_5)[::-1])  #220 (line in Coconut source)


    if (isinstance)(_coconut_where_i_4, Just):  #218 (line in Coconut source)
        return _coconut_tail_call_of(Just)((_coconut_where_ys_5[:_coconut_where_i_4.x], _coconut_where_ys_5[_coconut_where_i_4.x + len(needle):]))  #218 (line in Coconut source)
    return nothing  #218 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripInfixEnd)  #213 (line in Coconut source)


def dropPrefix(prefix: T.Any, xs: T.Any) -> T.Any:  #223 (line in Coconut source)
    """
    dropPrefix :: Eq a => [a] -> [a] -> [a]
    -- xs without prefix, if it starts with it
    """  #227 (line in Coconut source)
    _coconut_where_ys_6 = _seq(xs)  #229 (line in Coconut source)


    return _coconut_where_ys_6[len(prefix):] if _coconut_where_ys_6[:len(prefix)] == prefix else _coconut_where_ys_6  #228 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropPrefix)  #223 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def dropSuffix(suffix: T.Any, xs: T.Any) -> T.Any:  #232 (line in Coconut source)
    """
    dropSuffix :: Eq a => [a] -> [a] -> [a]
    -- xs without suffix, if it ends with it
    """  #236 (line in Coconut source)
    (_coconut_where_rest_1, _coconut_where_end_0) = splitAtEnd(len(suffix), xs)  #238 (line in Coconut source)


    if _coconut_where_end_0 == suffix:  #237 (line in Coconut source)
        return _coconut_where_rest_1  #237 (line in Coconut source)
    return _coconut_tail_call_of(_seq)(xs)  #237 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropSuffix)  #232 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def split(pred: _coconut.typing.Callable[[T.Any], bool], xs: T.Any) -> T.List[T.Any]:  #241 (line in Coconut source)
    """
    split :: (a -> Bool) -> [a] -> [[a]]
    -- the pieces between the elements that satisfy pred
    """  #245 (line in Coconut source)
    return _coconut_tail_call_of(splitWhen)(pred, xs)  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #241 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def replace(old: T.Any, new: T.Any, xs: T.Any) -> T.Any:  #249 (line in Coconut source)
    """
    replace :: Eq a => [a] -> [a] -> [a] -> [a]
    -- replaces every occurrence of old
    """  #253 (line in Coconut source)
    if (isinstance)(xs, str):  #255 (line in Coconut source)
        return _coconut_tail_call_of(xs.replace)(old, new)  #255 (line in Coconut source)
    return _coconut_tail_call_of(rebuild)(xs, _replaced(old, new, _seq(xs)))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replace)  #249 (line in Coconut source)


def _replaced(old: T.Any, new: T.Any, xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #260 (line in Coconut source)
    return (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: flatten(((*new, x) for x in xs)), _coconut_eager_thunk(lambda: new)))) if not old  #261 (line in Coconut source)
        else _coconut_iter_getitem((flatten(((*new, *piece) for piece in splitOn(old, xs)))), (_coconut.slice(len(new), None))))  #262 (line in Coconut source)


# Building and transforming:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replaced)  #260 (line in Coconut source)


@_coconut_tco  #269 (line in Coconut source)
def headDef(default: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #269 (line in Coconut source)
    """
    headDef :: a -> [a] -> a
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(next)(iter(xs), default)  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headDef)  #269 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def lastDef(default: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #276 (line in Coconut source)
    """
    lastDef :: a -> [a] -> a
    """  #279 (line in Coconut source)
    return _coconut_tail_call_of(reduce)(lambda _, x: x, xs, default)  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lastDef)  #276 (line in Coconut source)


def notNull(xs: _coconut.typing.Iterable[T.Any]) -> bool:  #283 (line in Coconut source)
    """
    notNull :: [a] -> Bool
    """  #286 (line in Coconut source)
    return not null(xs)  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notNull)  #283 (line in Coconut source)


@_coconut_tco  #290 (line in Coconut source)
def list_(default: T.Any, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> T.Any:  #290 (line in Coconut source)
    """
    list :: b -> (a -> [a] -> b) -> [a] -> b
    -- maybe, but for a list: func gets its head and its tail
    """  #294 (line in Coconut source)
    _coconut_where_ys_7 = _seq(xs)  #296 (line in Coconut source)


    if _coconut_where_ys_7:  #295 (line in Coconut source)
        return _coconut_tail_call_of(func)(_coconut_where_ys_7[0], _coconut_where_ys_7[1:])  #295 (line in Coconut source)
    return default  #295 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(list_)  #290 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def snoc(xs: T.Any, x: T.Any) -> T.Any:  #299 (line in Coconut source)
    """
    snoc :: [a] -> a -> [a]
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(rebuild)(xs, (*xs, x))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snoc)  #299 (line in Coconut source)


def drop1(xs: T.Any) -> T.Any:  #306 (line in Coconut source)
    """
    drop1 :: [a] -> [a]
    """  #309 (line in Coconut source)
    return _seq(xs)[1:]  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop1)  #306 (line in Coconut source)


def dropEnd1(xs: T.Any) -> T.Any:  #313 (line in Coconut source)
    """
    dropEnd1 :: [a] -> [a]
    """  #316 (line in Coconut source)
    return _seq(xs)[:-1]  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropEnd1)  #313 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def mconcatMap(func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #320 (line in Coconut source)
    """
    mconcatMap :: Monoid b => (a -> b) -> [a] -> b
    """  #323 (line in Coconut source)
    return _coconut_tail_call_of(reduce)(mappend, _map(func, xs), mempty)  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mconcatMap)  #320 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #327 (line in Coconut source)

@_coconut_tco  #327 (line in Coconut source)
def enumerate_(tp: TypeForm[_coconut_typevar_A_0]) -> T.List[_coconut_typevar_A_0]:  #327 (line in Coconut source)
    """
    enumerate :: (Enum a, Bounded a) => [a]
    -- all the values of a type, which Haskell infers
    """  #331 (line in Coconut source)
    return _coconut_tail_call_of(list)(enumFromTo(minBound(tp), maxBound(tp)))  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumerate_)  #327 (line in Coconut source)


@_coconut_tco  #335 (line in Coconut source)
def repeatedly(func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])], xs: T.Any) -> T.List[T.Any]:  #335 (line in Coconut source)
    """
    repeatedly :: ([a] -> (b, [a])) -> [a] -> [b]
    -- func gives an element and the rest of the list, until it's empty
    """  #339 (line in Coconut source)
    return _coconut_tail_call_of((list))(unfold(lambda rest: func(rest) if rest else None, _seq(xs)))  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeatedly)  #335 (line in Coconut source)


@_coconut_tco  #343 (line in Coconut source)
def repeatedlyNE(func: _coconut.typing.Callable[[NonEmpty], (_coconut.typing.Tuple[T.Any, T.Any])], xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #343 (line in Coconut source)
    """
    repeatedlyNE :: (NonEmpty a -> (b, [a])) -> [a] -> [b]
    -- repeatedly, with func getting a NonEmpty
    """  #347 (line in Coconut source)
    return _coconut_tail_call_of(repeatedly)(_coconut_base_compose(fromList, (func, 0, False)), xs)  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeatedlyNE)  #343 (line in Coconut source)


@_coconut_tco  #351 (line in Coconut source)
def firstJust(func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], xs: _coconut.typing.Iterable[T.Any]) -> Maybe[T.Any]:  #351 (line in Coconut source)
    """
    firstJust :: (a -> Maybe b) -> [a] -> Maybe b
    """  #354 (line in Coconut source)
    return _coconut_tail_call_of(next)((m for m in _map(func, xs) if (isinstance)(m, Just)), nothing)  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(firstJust)  #351 (line in Coconut source)


@_coconut_tco  #358 (line in Coconut source)
def _joined(xss: T.List[T.Any]) -> T.Any:  #358 (line in Coconut source)
    if xss:  #358 (line in Coconut source)
        return _coconut_tail_call_of(rebuild)(xss[0], flatten(xss))  #358 (line in Coconut source)
    return []  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #358 (line in Coconut source)


def concatUnzip(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #361 (line in Coconut source)
    """
    concatUnzip :: [([a], [b])] -> ([a], [b])
    """  #364 (line in Coconut source)
    _coconut_where_items_0 = list(pairs)  #366 (line in Coconut source)


    return (_joined([xs for xs, _ in _coconut_where_items_0]), _joined([ys for _, ys in _coconut_where_items_0]))  #365 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatUnzip)  #361 (line in Coconut source)


def concatUnzip3(triples: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any, T.Any])]) -> (_coconut.typing.Tuple[T.Any, T.Any, T.Any]):  #369 (line in Coconut source)
    """
    concatUnzip3 :: [([a], [b], [c])] -> ([a], [b], [c])
    """  #372 (line in Coconut source)
    _coconut_where_items_1 = list(triples)  #374 (line in Coconut source)


    return (_joined([t[0] for t in _coconut_where_items_1]), _joined([t[1] for t in _coconut_where_items_1]), _joined([t[2] for t in _coconut_where_items_1]))  #373 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatUnzip3)  #369 (line in Coconut source)


@_coconut_tco  #377 (line in Coconut source)
def zipFrom(start: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> T.List[(_coconut.typing.Tuple[T.Any, T.Any])]:  #377 (line in Coconut source)
    """
    zipFrom :: Enum a => a -> [b] -> [(a, b)]
    -- numbers the elements, from start
    """  #381 (line in Coconut source)
    return _coconut_tail_call_of(zipWithFrom)((_coconut_comma_op), start, xs)  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipFrom)  #377 (line in Coconut source)


@_coconut_tco  #385 (line in Coconut source)
def zipWithFrom(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], start: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #385 (line in Coconut source)
    """
    zipWithFrom :: Enum a => (a -> b -> c) -> a -> [b] -> [c]
    """  #388 (line in Coconut source)
    return _coconut_tail_call_of((list))(_map(func, enumFrom(start), xs))  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWithFrom)  #385 (line in Coconut source)


@_coconut_tco  #392 (line in Coconut source)
def zipWithLongest(func: _coconut.typing.Callable[[Maybe, Maybe], T.Any], xs: _coconut.typing.Iterable[T.Any], ys: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #392 (line in Coconut source)
    """
    zipWithLongest :: (Maybe a -> Maybe b -> c) -> [a] -> [b] -> [c]
    """  #395 (line in Coconut source)
    return _coconut_tail_call_of((list))(  #396 (line in Coconut source)
        (starmap)(func,  #398 (line in Coconut source)
        zip_longest(_map(Just, xs), _map(Just, ys), fillvalue=nothing)))  #397 (line in Coconut source)


# Sorting and grouping:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWithLongest)  #392 (line in Coconut source)


def groupOn(key: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #406 (line in Coconut source)
    """
    groupOn :: Eq k => (a -> k) -> [a] -> [[a]]
    -- groups adjacent elements with the same key
    """  #410 (line in Coconut source)
    return [group_ for _, group_ in groupOnKey(key, xs)]  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupOn)  #406 (line in Coconut source)


def groupOnKey(key: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.List[(_coconut.typing.Tuple[T.Any, T.Any])]:  #414 (line in Coconut source)
    """
    groupOnKey :: Eq k => (a -> k) -> [a] -> [(k, [a])]
    """  #417 (line in Coconut source)
    return [  #418 (line in Coconut source)
        (pairs[0][0], _like(xs, [x for _, x in pairs]))  #419 (line in Coconut source)
        for pairs in groupBy(lambda a, b: a[0] == b[0], [(key(x), x) for x in xs])]  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupOnKey)  #414 (line in Coconut source)


def groupSort(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> T.List[(_coconut.typing.Tuple[T.Any, T.List[T.Any]])]:  #424 (line in Coconut source)
    """
    groupSort :: Ord k => [(k, v)] -> [(k, [v])]
    -- the values with each key, sorted by key
    """  #428 (line in Coconut source)
    return [(group_[0][0], [val for _, val in group_]) for group_ in groupOn((_coconut.operator.itemgetter((0))), sortOn((_coconut.operator.itemgetter((0))), pairs))]  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupSort)  #424 (line in Coconut source)


@_coconut_tco  #432 (line in Coconut source)
def groupSortOn(key: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #432 (line in Coconut source)
    """
    groupSortOn :: Ord b => (a -> b) -> [a] -> [[a]]
    """  #435 (line in Coconut source)
    return _coconut_tail_call_of(groupOn)(key, sortOn(key, xs))  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupSortOn)  #432 (line in Coconut source)


@_coconut_tco  #439 (line in Coconut source)
def groupSortBy(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #439 (line in Coconut source)
    """
    groupSortBy :: (a -> a -> Ordering) -> [a] -> [[a]]
    """  #442 (line in Coconut source)
    return _coconut_tail_call_of((list))(groupBy(lambda x, y: cmp(x, y) == eq, sortBy(cmp, xs)))  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupSortBy)  #439 (line in Coconut source)


@_coconut_tco  #446 (line in Coconut source)
def nubOrdOn(key: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #446 (line in Coconut source)
    """
    nubOrdOn :: Ord b => (a -> b) -> [a] -> [a]
    -- keeps the first element with each key
    """  #450 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, (_map)(_coconut.operator.itemgetter((0)), collectby(key, xs).values()))  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubOrdOn)  #446 (line in Coconut source)


@_coconut_tco  #454 (line in Coconut source)
def nubOn(key: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #454 (line in Coconut source)
    """
    nubOn :: Eq b => (a -> b) -> [a] -> [a]
    -- nubOrdOn, for keys that aren't hashable
    """  #458 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, nubBy(lambda x, y: key(x) == key(y), xs))  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubOn)  #454 (line in Coconut source)


@_coconut_tco  #462 (line in Coconut source)
def nubOrdBy(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #462 (line in Coconut source)
    """
    nubOrdBy :: (a -> a -> Ordering) -> [a] -> [a]
    """  #465 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, nubBy(lambda x, y: cmp(x, y) == eq, xs))  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubOrdBy)  #462 (line in Coconut source)


@_coconut_tco  #469 (line in Coconut source)
def nubSort(xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #469 (line in Coconut source)
    """
    nubSort :: Ord a => [a] -> [a]
    """  #472 (line in Coconut source)
    return _coconut_tail_call_of(nubSortOn)(ident, xs)  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubSort)  #469 (line in Coconut source)


@_coconut_tco  #476 (line in Coconut source)
def nubSortOn(key: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #476 (line in Coconut source)
    """
    nubSortOn :: Ord b => (a -> b) -> [a] -> [a]
    """  #479 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, [group_[0] for group_ in groupSortOn(key, xs)])  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubSortOn)  #476 (line in Coconut source)


@_coconut_tco  #483 (line in Coconut source)
def nubSortBy(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #483 (line in Coconut source)
    """
    nubSortBy :: (a -> a -> Ordering) -> [a] -> [a]
    """  #486 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, [group_[0] for group_ in groupSortBy(cmp, xs)])  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubSortBy)  #483 (line in Coconut source)


@_coconut_tco  #490 (line in Coconut source)
def maximumOn(key: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #490 (line in Coconut source)
    """
    maximumOn :: Ord b => (a -> b) -> [a] -> a
    -- the first element with the largest key
    """  #494 (line in Coconut source)
    return _coconut_tail_call_of(max)(xs, key=key)  #495 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumOn)  #490 (line in Coconut source)


@_coconut_tco  #498 (line in Coconut source)
def minimumOn(key: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #498 (line in Coconut source)
    """
    minimumOn :: Ord b => (a -> b) -> [a] -> a
    """  #501 (line in Coconut source)
    return _coconut_tail_call_of(min)(xs, key=key)  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumOn)  #498 (line in Coconut source)


@_coconut_tco  #505 (line in Coconut source)
def sumOn_(key: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #505 (line in Coconut source)
    """
    sumOn' :: Num b => (a -> b) -> [a] -> b
    """  #508 (line in Coconut source)
    return _coconut_tail_call_of(reduce)((_coconut.operator.add), _map(key, xs), 0)  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sumOn_)  #505 (line in Coconut source)


@_coconut_tco  #512 (line in Coconut source)
def productOn_(key: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #512 (line in Coconut source)
    """
    productOn' :: Num b => (a -> b) -> [a] -> b
    """  #515 (line in Coconut source)
    return _coconut_tail_call_of(reduce)((_coconut.operator.mul), _map(key, xs), 1)  #516 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(productOn_)  #512 (line in Coconut source)


@_coconut_tco  #519 (line in Coconut source)
def merge(xs: _coconut.typing.Iterable[T.Any], ys: _coconut.typing.Iterable[T.Any]) -> T.Any:  #519 (line in Coconut source)
    """
    merge :: Ord a => [a] -> [a] -> [a]
    -- merges two sorted lists
    """  #523 (line in Coconut source)
    return _coconut_tail_call_of(mergeBy)(compare, xs, ys)  #524 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(merge)  #519 (line in Coconut source)


@_coconut_tco  #527 (line in Coconut source)
def mergeBy(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any], ys: _coconut.typing.Iterable[T.Any]) -> T.Any:  #527 (line in Coconut source)
    """
    mergeBy :: (a -> a -> Ordering) -> [a] -> [a] -> [a]
    """  #530 (line in Coconut source)
    _coconut_where_left_0 = _seq(xs)  #532 (line in Coconut source)
    _coconut_where_right_0 = _seq(ys)  #533 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #534 (line in Coconut source)
    def _coconut_where_smallest_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #534 (line in Coconut source)
        _coconut_match_check_0 = False  #534 (line in Coconut source)
        if TYPE_CHECKING:  #534 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_sentinel  #534 (line in Coconut source)
            _coconut_match_set_name_j = _coconut_sentinel  #534 (line in Coconut source)
            i = _coconut_sentinel  #534 (line in Coconut source)
            j = _coconut_sentinel  #534 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #535 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #534 (line in Coconut source)
        if _coconut_match_args_len == 1:  #534 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #534 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #534 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_0[0]  #534 (line in Coconut source)
                _coconut_match_set_name_j = _coconut_match_temp_0[1]  #534 (line in Coconut source)
                if not _coconut_match_kwargs:  #534 (line in Coconut source)
                    _coconut_match_check_0 = True  #534 (line in Coconut source)
        if _coconut_match_check_0:  #534 (line in Coconut source)
            i = _coconut_match_set_name_i  #534 (line in Coconut source)
            j = _coconut_match_set_name_j  #534 (line in Coconut source)
        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #534 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def smallest((i, j)) = (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #534 (line in Coconut source)
        if _coconut_match_check_0 is False:  #534 (line in Coconut source)
            raise _coconut_FunctionMatchError('def smallest((i, j)) = (', _coconut_match_args, _coconut_match_kwargs)  #534 (line in Coconut source)

        return (None if i == len(_coconut_where_left_0) and j == len(_coconut_where_right_0) else  #535 (line in Coconut source)
            (_coconut_where_left_0[i], (i + 1, j)) if j == len(_coconut_where_right_0) or (i < len(_coconut_where_left_0) and cmp(_coconut_where_left_0[i], _coconut_where_right_0[j]) != gt)  #536 (line in Coconut source)
            else (_coconut_where_right_0[j], (i, j + 1)))  #537 (line in Coconut source)


#: sum' :: Num a => [a] -> a
    if TYPE_CHECKING:  #534 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_smallest_0)  # type: ignore  #534 (line in Coconut source)
        def _coconut_where_smallest_0(_coconut_match_arg_0: _coconut.typing.Any, /): ...  #534 (line in Coconut source)


    return _coconut_tail_call_of(_like)(xs, unfold(_coconut_where_smallest_0, (0, 0)))  #531 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeBy)  #527 (line in Coconut source)


sum_ = _List.sum  #542 (line in Coconut source)

#: product' :: Num a => [a] -> a
product_ = _List.product  #545 (line in Coconut source)

#: dropWhileEnd' :: (a -> Bool) -> [a] -> [a]
dropWhileEnd_ = dropWhileEnd  #548 (line in Coconut source)


# Properties:


@_coconut_tco  #554 (line in Coconut source)
def comparingLength(xs: _coconut.typing.Iterable[T.Any], ys: _coconut.typing.Iterable[T.Any]) -> T.Any:  #554 (line in Coconut source)
    """
    comparingLength :: [a] -> [b] -> Ordering
    -- lazily, so one of them can be infinite
    """  #558 (line in Coconut source)
    _coconut_where_pairs_0 = zip_longest(xs, ys, fillvalue=_end)  #560 (line in Coconut source)


    return _coconut_tail_call_of(next)((lt if x is _end else gt for x, y in _coconut_where_pairs_0 if x is _end or y is _end), eq)  #559 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(comparingLength)  #554 (line in Coconut source)


_end: T.Any = sentinel("_end")  #563 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #563 (line in Coconut source)


def disjoint(xs: _coconut.typing.Iterable[T.Any], ys: _coconut.typing.Iterable[T.Any]) -> bool:  #566 (line in Coconut source)
    """
    disjoint :: Eq a => [a] -> [a] -> Bool
    """  #569 (line in Coconut source)
    return not any((_coconut_complex_partial(_coconut_in, {1: _seq(ys)}, 2, ())), xs)  #570 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjoint)  #566 (line in Coconut source)


@_coconut_tco  #573 (line in Coconut source)
def disjointOrdBy(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any], ys: _coconut.typing.Iterable[T.Any]) -> bool:  #573 (line in Coconut source)
    """
    disjointOrdBy :: (a -> a -> Ordering) -> [a] -> [a] -> Bool
    """  #576 (line in Coconut source)
    if TYPE_CHECKING:  #577 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(cmp(x, y) != eq) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #577 (line in Coconut source)
    else:  #577 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #577 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #577 (line in Coconut source)
            _coconut_match_check_1 = False  #577 (line in Coconut source)
            if TYPE_CHECKING:  #577 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #577 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #577 (line in Coconut source)
                x = _coconut_sentinel  #577 (line in Coconut source)
                y = _coconut_sentinel  #577 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #577 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #577 (line in Coconut source)
            if _coconut_match_args_len == 1:  #577 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #577 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #577 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[0]  #577 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_1[1]  #577 (line in Coconut source)
                    if not _coconut_match_kwargs:  #577 (line in Coconut source)
                        _coconut_match_check_1 = True  #577 (line in Coconut source)
            if _coconut_match_check_1:  #577 (line in Coconut source)
                x = _coconut_match_set_name_x  #577 (line in Coconut source)
                y = _coconut_match_set_name_y  #577 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #577 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'all((def ((x, y)) => cmp(x, y) != eq), cartesian_product(list(xs), list(ys)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #577 (line in Coconut source)
            if _coconut_match_check_1 is False:  #577 (line in Coconut source)
                raise _coconut_FunctionMatchError('all((def ((x, y)) => cmp(x, y) != eq), cartesian_product(list(xs), list(ys)))', _coconut_match_args, _coconut_match_kwargs)  #577 (line in Coconut source)
            return cmp(x, y) != eq  #577 (line in Coconut source)

    return _coconut_tail_call_of(all)((((lambda _coconut_lambda_arg_0: ([(cmp(x, y) != eq) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), cartesian_product(list(xs), list(ys)))  #577 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjointOrdBy)  #573 (line in Coconut source)


@_coconut_tco  #580 (line in Coconut source)
def disjointOrd(xs: _coconut.typing.Iterable[T.Any], ys: _coconut.typing.Iterable[T.Any]) -> bool:  #580 (line in Coconut source)
    """
    disjointOrd :: Ord a => [a] -> [a] -> Bool
    -- disjoint, for hashable elements
    """  #584 (line in Coconut source)
    return _coconut_tail_call_of(frozenset(xs).isdisjoint)(ys)  #585 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjointOrd)  #580 (line in Coconut source)


@_coconut_tco  #588 (line in Coconut source)
def allSame(xs: _coconut.typing.Iterable[T.Any]) -> bool:  #588 (line in Coconut source)
    """
    allSame :: Eq a => [a] -> Bool
    """  #591 (line in Coconut source)
    return _coconut_tail_call_of(all_equal)(xs)  #592 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allSame)  #588 (line in Coconut source)


@_coconut_tco  #595 (line in Coconut source)
def anySame(xs: _coconut.typing.Iterable[T.Any]) -> bool:  #595 (line in Coconut source)
    """
    anySame :: Eq a => [a] -> Bool
    -- whether any element occurs more than once; stops at the first one that does
    """  #599 (line in Coconut source)
    _coconut_where_seen_0 = _seq(xs)  #601 (line in Coconut source)


    if TYPE_CHECKING:  #604 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(x in _coconut_where_seen_0[:i]) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #604 (line in Coconut source)
    else:  #604 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #604 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #604 (line in Coconut source)
            _coconut_match_check_2 = False  #604 (line in Coconut source)
            if TYPE_CHECKING:  #604 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #604 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #604 (line in Coconut source)
                i = _coconut_sentinel  #604 (line in Coconut source)
                x = _coconut_sentinel  #604 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #604 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #604 (line in Coconut source)
            if _coconut_match_args_len == 1:  #604 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #604 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #604 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_2[0]  #604 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2[1]  #604 (line in Coconut source)
                    if not _coconut_match_kwargs:  #604 (line in Coconut source)
                        _coconut_match_check_2 = True  #604 (line in Coconut source)
            if _coconut_match_check_2:  #604 (line in Coconut source)
                i = _coconut_match_set_name_i  #604 (line in Coconut source)
                x = _coconut_match_set_name_x  #604 (line in Coconut source)
            if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #604 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'any((def ((i, x)) => x in seen[:i]), enumerate(seen)) where:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #604 (line in Coconut source)
            if _coconut_match_check_2 is False:  #604 (line in Coconut source)
                raise _coconut_FunctionMatchError('any((def ((i, x)) => x in seen[:i]), enumerate(seen)) where:', _coconut_match_args, _coconut_match_kwargs)  #604 (line in Coconut source)
            return x in _coconut_where_seen_0[:i]  #604 (line in Coconut source)

    return _coconut_tail_call_of(any)((((lambda _coconut_lambda_arg_0: ([(x in _coconut_where_seen_0[:i]) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), enumerate(_coconut_where_seen_0))  #600 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(anySame)  #595 (line in Coconut source)


__all__ = [  #604 (line in Coconut source)
    "splitOn",  #605 (line in Coconut source)
    "chunksOf",  #606 (line in Coconut source)
    "wordsBy",  #607 (line in Coconut source)
    "linesBy",  #608 (line in Coconut source)
    "lower",  #609 (line in Coconut source)
    "upper",  #610 (line in Coconut source)
    "trim",  #611 (line in Coconut source)
    "trimStart",  #612 (line in Coconut source)
    "trimEnd",  #613 (line in Coconut source)
    "word1",  #614 (line in Coconut source)
    "line1",  #615 (line in Coconut source)
    "escapeHTML",  #616 (line in Coconut source)
    "unescapeHTML",  #617 (line in Coconut source)
    "escapeJSON",  #618 (line in Coconut source)
    "unescapeJSON",  #619 (line in Coconut source)
    "dropEnd",  #620 (line in Coconut source)
    "takeEnd",  #621 (line in Coconut source)
    "splitAtEnd",  #622 (line in Coconut source)
    "spanEnd",  #623 (line in Coconut source)
    "breakEnd",  #624 (line in Coconut source)
    "takeWhileEnd",  #625 (line in Coconut source)
    "breakOn",  #626 (line in Coconut source)
    "breakOnEnd",  #627 (line in Coconut source)
    "stripInfix",  #628 (line in Coconut source)
    "stripInfixEnd",  #629 (line in Coconut source)
    "dropPrefix",  #630 (line in Coconut source)
    "dropSuffix",  #631 (line in Coconut source)
    "split",  #632 (line in Coconut source)
    "replace",  #633 (line in Coconut source)
    "headDef",  #634 (line in Coconut source)
    "lastDef",  #635 (line in Coconut source)
    "notNull",  #636 (line in Coconut source)
    "list_",  #637 (line in Coconut source)
    "snoc",  #638 (line in Coconut source)
    "drop1",  #639 (line in Coconut source)
    "dropEnd1",  #640 (line in Coconut source)
    "mconcatMap",  #641 (line in Coconut source)
    "enumerate_",  #642 (line in Coconut source)
    "repeatedly",  #643 (line in Coconut source)
    "repeatedlyNE",  #644 (line in Coconut source)
    "firstJust",  #645 (line in Coconut source)
    "concatUnzip",  #646 (line in Coconut source)
    "concatUnzip3",  #647 (line in Coconut source)
    "zipFrom",  #648 (line in Coconut source)
    "zipWithFrom",  #649 (line in Coconut source)
    "zipWithLongest",  #650 (line in Coconut source)
    "groupOn",  #651 (line in Coconut source)
    "groupOnKey",  #652 (line in Coconut source)
    "groupSort",  #653 (line in Coconut source)
    "groupSortOn",  #654 (line in Coconut source)
    "groupSortBy",  #655 (line in Coconut source)
    "nubOrdOn",  #656 (line in Coconut source)
    "nubOn",  #657 (line in Coconut source)
    "nubOrdBy",  #658 (line in Coconut source)
    "nubSort",  #659 (line in Coconut source)
    "nubSortOn",  #660 (line in Coconut source)
    "nubSortBy",  #661 (line in Coconut source)
    "maximumOn",  #662 (line in Coconut source)
    "minimumOn",  #663 (line in Coconut source)
    "sumOn_",  #664 (line in Coconut source)
    "productOn_",  #665 (line in Coconut source)
    "merge",  #666 (line in Coconut source)
    "mergeBy",  #667 (line in Coconut source)
    "sum_",  #668 (line in Coconut source)
    "product_",  #669 (line in Coconut source)
    "dropWhileEnd_",  #670 (line in Coconut source)
    "comparingLength",  #671 (line in Coconut source)
    "disjoint",  #672 (line in Coconut source)
    "disjointOrdBy",  #673 (line in Coconut source)
    "disjointOrd",  #674 (line in Coconut source)
    "allSame",  #675 (line in Coconut source)
    "anySame"]  #676 (line in Coconut source)
__all__.extend(_List.__all__)  # NOQA (re-exported; pyright reads this form)  #678 (line in Coconut source)
