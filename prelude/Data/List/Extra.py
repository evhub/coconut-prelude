#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1d70fc60

# Compiled with Coconut version 3.4.0-post_dev75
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)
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
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.List")  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.List import *  # NOQA (re-exported)  #23 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #23 (line in Coconut source)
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
    return _coconut_tail_call_of(rebuild)(  #170 (line in Coconut source)
        xs if (isinstance)(xs, _Sequence) else [], items)  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_like)  #170 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def _find(needle: T.Any, xs: T.Any, starts: _coconut.typing.Iterable[int]) -> Maybe[int]:  #175 (line in Coconut source)
    """The first of some positions in xs that needle is at."""  #176 (line in Coconut source)
    n = len(needle)  #177 (line in Coconut source)
    return _coconut_tail_call_of(next)((Just(i) for i in starts if xs[i:i + n] == needle), nothing)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find)  #175 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def _positions(needle: T.Any, xs: T.Any) -> range:  #181 (line in Coconut source)
    return _coconut_tail_call_of(range)(len(xs) - len(needle) + 1)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_positions)  #181 (line in Coconut source)


def breakOn(needle: T.Any, xs: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #184 (line in Coconut source)
    """
    breakOn :: Eq a => [a] -> [a] -> ([a], [a])
    -- what's before the first needle, and the rest starting from it
    """  #188 (line in Coconut source)
    _coconut_where_ys_2 = _seq(xs)  #190 (line in Coconut source)
    _coconut_where_i_1 = _find(needle, _coconut_where_ys_2, _positions(needle, _coconut_where_ys_2))  #191 (line in Coconut source)


    return (_coconut_where_ys_2[:_coconut_where_i_1.x], _coconut_where_ys_2[_coconut_where_i_1.x:]) if (isinstance)(_coconut_where_i_1, Just) else (_coconut_where_ys_2, _coconut_where_ys_2[:0])  #189 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakOn)  #184 (line in Coconut source)


def breakOnEnd(needle: T.Any, xs: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #194 (line in Coconut source)
    """
    breakOnEnd :: Eq a => [a] -> [a] -> ([a], [a])
    -- everything up to the last needle, including it, and what's after it
    """  #198 (line in Coconut source)
    _coconut_where_ys_3 = _seq(xs)  #200 (line in Coconut source)
    _coconut_where_n_0 = len(needle)  #201 (line in Coconut source)
    _coconut_where_i_2 = _find(needle, _coconut_where_ys_3, _positions(needle, _coconut_where_ys_3)[::-1])  #202 (line in Coconut source)


    return (_coconut_where_ys_3[:_coconut_where_i_2.x + _coconut_where_n_0], _coconut_where_ys_3[_coconut_where_i_2.x + _coconut_where_n_0:]) if (isinstance)(_coconut_where_i_2, Just) else (_coconut_where_ys_3[:0], _coconut_where_ys_3)  #199 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakOnEnd)  #194 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def stripInfix(needle: T.Any, xs: T.Any) -> Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]:  #205 (line in Coconut source)
    """
    stripInfix :: Eq a => [a] -> [a] -> Maybe ([a], [a])
    -- what's before and after the first needle, if there is one
    """  #209 (line in Coconut source)
    _coconut_where_ys_4 = _seq(xs)  #211 (line in Coconut source)
    _coconut_where_i_3 = _find(needle, _coconut_where_ys_4, _positions(needle, _coconut_where_ys_4))  #212 (line in Coconut source)


    if (isinstance)(_coconut_where_i_3, Just):  #210 (line in Coconut source)
        return _coconut_tail_call_of(Just)((_coconut_where_ys_4[:_coconut_where_i_3.x], _coconut_where_ys_4[_coconut_where_i_3.x + len(needle):]))  #210 (line in Coconut source)
    return nothing  #210 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripInfix)  #205 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def stripInfixEnd(needle: T.Any, xs: T.Any) -> Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]:  #215 (line in Coconut source)
    """
    stripInfixEnd :: Eq a => [a] -> [a] -> Maybe ([a], [a])
    -- what's before and after the last needle, if there is one
    """  #219 (line in Coconut source)
    _coconut_where_ys_5 = _seq(xs)  #221 (line in Coconut source)
    _coconut_where_i_4 = _find(needle, _coconut_where_ys_5, _positions(needle, _coconut_where_ys_5)[::-1])  #222 (line in Coconut source)


    if (isinstance)(_coconut_where_i_4, Just):  #220 (line in Coconut source)
        return _coconut_tail_call_of(Just)((_coconut_where_ys_5[:_coconut_where_i_4.x], _coconut_where_ys_5[_coconut_where_i_4.x + len(needle):]))  #220 (line in Coconut source)
    return nothing  #220 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripInfixEnd)  #215 (line in Coconut source)


def dropPrefix(prefix: T.Any, xs: T.Any) -> T.Any:  #225 (line in Coconut source)
    """
    dropPrefix :: Eq a => [a] -> [a] -> [a]
    -- xs without prefix, if it starts with it
    """  #229 (line in Coconut source)
    _coconut_where_ys_6 = _seq(xs)  #231 (line in Coconut source)


    return _coconut_where_ys_6[len(prefix):] if _coconut_where_ys_6[:len(prefix)] == prefix else _coconut_where_ys_6  #230 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropPrefix)  #225 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def dropSuffix(suffix: T.Any, xs: T.Any) -> T.Any:  #234 (line in Coconut source)
    """
    dropSuffix :: Eq a => [a] -> [a] -> [a]
    -- xs without suffix, if it ends with it
    """  #238 (line in Coconut source)
    (_coconut_where_rest_1, _coconut_where_end_0) = splitAtEnd(len(suffix), xs)  #240 (line in Coconut source)


    if _coconut_where_end_0 == suffix:  #239 (line in Coconut source)
        return _coconut_where_rest_1  #239 (line in Coconut source)
    return _coconut_tail_call_of(_seq)(xs)  #239 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropSuffix)  #234 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def split(pred: _coconut.typing.Callable[[T.Any], bool], xs: T.Any) -> T.List[T.Any]:  #243 (line in Coconut source)
    """
    split :: (a -> Bool) -> [a] -> [[a]]
    -- the pieces between the elements that satisfy pred
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(splitWhen)(pred, xs)  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #243 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def replace(old: T.Any, new: T.Any, xs: T.Any) -> T.Any:  #251 (line in Coconut source)
    """
    replace :: Eq a => [a] -> [a] -> [a] -> [a]
    -- replaces every occurrence of old
    """  #255 (line in Coconut source)
    if (isinstance)(xs, str):  #257 (line in Coconut source)
        return _coconut_tail_call_of(xs.replace)(old, new)  #257 (line in Coconut source)
    return _coconut_tail_call_of(rebuild)(xs, _replaced(old, new, _seq(xs)))  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replace)  #251 (line in Coconut source)


def _replaced(old: T.Any, new: T.Any, xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #262 (line in Coconut source)
    return (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: flatten(((*new, x) for x in xs)), _coconut_eager_thunk(lambda: new)))) if not old  #263 (line in Coconut source)
        else _coconut_iter_getitem((flatten(((*new, *piece) for piece in splitOn(old, xs)))), (_coconut.slice(len(new), None))))  #264 (line in Coconut source)


# Building and transforming:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replaced)  #262 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def headDef(default: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #271 (line in Coconut source)
    """
    headDef :: a -> [a] -> a
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(next)(iter(xs), default)  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headDef)  #271 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def lastDef(default: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #278 (line in Coconut source)
    """
    lastDef :: a -> [a] -> a
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of(reduce)(lambda _, x: x, xs, default)  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lastDef)  #278 (line in Coconut source)


def notNull(xs: _coconut.typing.Iterable[T.Any]) -> bool:  #285 (line in Coconut source)
    """
    notNull :: [a] -> Bool
    """  #288 (line in Coconut source)
    return not null(xs)  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notNull)  #285 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def list_(default: T.Any, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> T.Any:  #292 (line in Coconut source)
    """
    list :: b -> (a -> [a] -> b) -> [a] -> b
    -- maybe, but for a list: func gets its head and its tail
    """  #296 (line in Coconut source)
    _coconut_where_ys_7 = _seq(xs)  #298 (line in Coconut source)


    if _coconut_where_ys_7:  #297 (line in Coconut source)
        return _coconut_tail_call_of(func)(_coconut_where_ys_7[0], _coconut_where_ys_7[1:])  #297 (line in Coconut source)
    return default  #297 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(list_)  #292 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def snoc(xs: T.Any, x: T.Any) -> T.Any:  #301 (line in Coconut source)
    """
    snoc :: [a] -> a -> [a]
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(rebuild)(xs, (*xs, x))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snoc)  #301 (line in Coconut source)


def drop1(xs: T.Any) -> T.Any:  #308 (line in Coconut source)
    """
    drop1 :: [a] -> [a]
    """  #311 (line in Coconut source)
    return _seq(xs)[1:]  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop1)  #308 (line in Coconut source)


def dropEnd1(xs: T.Any) -> T.Any:  #315 (line in Coconut source)
    """
    dropEnd1 :: [a] -> [a]
    """  #318 (line in Coconut source)
    return _seq(xs)[:-1]  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropEnd1)  #315 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def mconcatMap(func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #322 (line in Coconut source)
    """
    mconcatMap :: Monoid b => (a -> b) -> [a] -> b
    """  #325 (line in Coconut source)
    return _coconut_tail_call_of(reduce)(mappend, _map(func, xs), mempty)  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mconcatMap)  #322 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #329 (line in Coconut source)

@_coconut_tco  #333 (line in Coconut source)
def enumerate_(tp: TypeForm[_coconut_typevar_A_0]) -> T.List[_coconut_typevar_A_0]:  #329 (line in Coconut source)
    """
    enumerate :: (Enum a, Bounded a) => [a]
    -- all the values of a type, which Haskell infers
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of(list)(enumFromTo(minBound(tp), maxBound(tp)))  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumerate_)  #329 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def repeatedly(func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])], xs: T.Any) -> T.List[T.Any]:  #337 (line in Coconut source)
    """
    repeatedly :: ([a] -> (b, [a])) -> [a] -> [b]
    -- func gives an element and the rest of the list, until it's empty
    """  #341 (line in Coconut source)
    return _coconut_tail_call_of((list))(unfold(lambda rest: func(rest) if rest else None, _seq(xs)))  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeatedly)  #337 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def repeatedlyNE(func: _coconut.typing.Callable[[NonEmpty], (_coconut.typing.Tuple[T.Any, T.Any])], xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #345 (line in Coconut source)
    """
    repeatedlyNE :: (NonEmpty a -> (b, [a])) -> [a] -> [b]
    -- repeatedly, with func getting a NonEmpty
    """  #349 (line in Coconut source)
    return _coconut_tail_call_of(repeatedly)(_coconut_base_compose(fromList, (func, 0, False)), xs)  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeatedlyNE)  #345 (line in Coconut source)


@_coconut_tco  #353 (line in Coconut source)
def firstJust(func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], xs: _coconut.typing.Iterable[T.Any]) -> Maybe[T.Any]:  #353 (line in Coconut source)
    """
    firstJust :: (a -> Maybe b) -> [a] -> Maybe b
    """  #356 (line in Coconut source)
    return _coconut_tail_call_of(next)((m for m in _map(func, xs) if (isinstance)(m, Just)), nothing)  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(firstJust)  #353 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def _joined(xss: T.List[T.Any]) -> T.Any:  #360 (line in Coconut source)
    if xss:  #360 (line in Coconut source)
        return _coconut_tail_call_of(rebuild)(xss[0], flatten(xss))  #360 (line in Coconut source)
    return []  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #360 (line in Coconut source)


def concatUnzip(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #363 (line in Coconut source)
    """
    concatUnzip :: [([a], [b])] -> ([a], [b])
    """  #366 (line in Coconut source)
    _coconut_where_items_0 = list(pairs)  #368 (line in Coconut source)


    return (_joined([xs for xs, _ in _coconut_where_items_0]), _joined([ys for _, ys in _coconut_where_items_0]))  #367 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatUnzip)  #363 (line in Coconut source)


def concatUnzip3(triples: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any, T.Any])]) -> (_coconut.typing.Tuple[T.Any, T.Any, T.Any]):  #371 (line in Coconut source)
    """
    concatUnzip3 :: [([a], [b], [c])] -> ([a], [b], [c])
    """  #374 (line in Coconut source)
    _coconut_where_items_1 = list(triples)  #380 (line in Coconut source)


    return (  #375 (line in Coconut source)
        _joined([t[0] for t in _coconut_where_items_1]),  #376 (line in Coconut source)
        _joined([t[1] for t in _coconut_where_items_1]),  #377 (line in Coconut source)
        _joined([t[2] for t in _coconut_where_items_1]))  #378 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatUnzip3)  #371 (line in Coconut source)


@_coconut_tco  #383 (line in Coconut source)
def zipFrom(start: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> T.List[(_coconut.typing.Tuple[T.Any, T.Any])]:  #383 (line in Coconut source)
    """
    zipFrom :: Enum a => a -> [b] -> [(a, b)]
    -- numbers the elements, from start
    """  #387 (line in Coconut source)
    return _coconut_tail_call_of(zipWithFrom)((_coconut_comma_op), start, xs)  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipFrom)  #383 (line in Coconut source)


@_coconut_tco  #391 (line in Coconut source)
def zipWithFrom(  #391 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #392 (line in Coconut source)
    start: T.Any,  #393 (line in Coconut source)
    xs: _coconut.typing.Iterable[T.Any]  #394 (line in Coconut source)
    ) -> T.List[T.Any]:  #395 (line in Coconut source)
    """
    zipWithFrom :: Enum a => (a -> b -> c) -> a -> [b] -> [c]
    """  #398 (line in Coconut source)
    return _coconut_tail_call_of((list))(_map(func, enumFrom(start), xs))  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWithFrom)  #391 (line in Coconut source)


@_coconut_tco  #402 (line in Coconut source)
def zipWithLongest(  #402 (line in Coconut source)
    func: _coconut.typing.Callable[[Maybe, Maybe], T.Any],  #403 (line in Coconut source)
    xs: _coconut.typing.Iterable[T.Any],  #404 (line in Coconut source)
    ys: _coconut.typing.Iterable[T.Any]  #405 (line in Coconut source)
    ) -> T.List[T.Any]:  #406 (line in Coconut source)
    """
    zipWithLongest :: (Maybe a -> Maybe b -> c) -> [a] -> [b] -> [c]
    """  #409 (line in Coconut source)
    return _coconut_tail_call_of((list))(  #410 (line in Coconut source)
        (starmap)(func,  #412 (line in Coconut source)
        zip_longest(_map(Just, xs), _map(Just, ys), fillvalue=nothing)))  #411 (line in Coconut source)


# Sorting and grouping:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWithLongest)  #402 (line in Coconut source)


def groupOn(key: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #420 (line in Coconut source)
    """
    groupOn :: Eq k => (a -> k) -> [a] -> [[a]]
    -- groups adjacent elements with the same key
    """  #424 (line in Coconut source)
    return [group_ for _, group_ in groupOnKey(key, xs)]  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupOn)  #420 (line in Coconut source)


def groupOnKey(key: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.List[(_coconut.typing.Tuple[T.Any, T.Any])]:  #428 (line in Coconut source)
    """
    groupOnKey :: Eq k => (a -> k) -> [a] -> [(k, [a])]
    """  #431 (line in Coconut source)
    return [  #432 (line in Coconut source)
        (pairs[0][0], _like(xs, [x for _, x in pairs]))  #433 (line in Coconut source)
        for pairs in groupBy(lambda a, b: a[0] == b[0], [(key(x), x) for x in xs])]  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupOnKey)  #428 (line in Coconut source)


def groupSort(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> T.List[(_coconut.typing.Tuple[T.Any, T.List[T.Any]])]:  #438 (line in Coconut source)
    """
    groupSort :: Ord k => [(k, v)] -> [(k, [v])]
    -- the values with each key, sorted by key
    """  #442 (line in Coconut source)
    return [  #443 (line in Coconut source)
        (group_[0][0], [val for _, val in group_])  #444 (line in Coconut source)
        for group_ in groupOn((_coconut.operator.itemgetter((0))), sortOn((_coconut.operator.itemgetter((0))), pairs))]  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupSort)  #438 (line in Coconut source)


@_coconut_tco  #449 (line in Coconut source)
def groupSortOn(key: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #449 (line in Coconut source)
    """
    groupSortOn :: Ord b => (a -> b) -> [a] -> [[a]]
    """  #452 (line in Coconut source)
    return _coconut_tail_call_of(groupOn)(key, sortOn(key, xs))  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupSortOn)  #449 (line in Coconut source)


@_coconut_tco  #456 (line in Coconut source)
def groupSortBy(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #456 (line in Coconut source)
    """
    groupSortBy :: (a -> a -> Ordering) -> [a] -> [[a]]
    """  #459 (line in Coconut source)
    return _coconut_tail_call_of((list))(groupBy(lambda x, y: cmp(x, y) == eq, sortBy(cmp, xs)))  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupSortBy)  #456 (line in Coconut source)


@_coconut_tco  #463 (line in Coconut source)
def nubOrdOn(key: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #463 (line in Coconut source)
    """
    nubOrdOn :: Ord b => (a -> b) -> [a] -> [a]
    -- keeps the first element with each key
    """  #467 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, (_map)(_coconut.operator.itemgetter((0)), collectby(key, xs).values()))  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubOrdOn)  #463 (line in Coconut source)


@_coconut_tco  #471 (line in Coconut source)
def nubOn(key: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #471 (line in Coconut source)
    """
    nubOn :: Eq b => (a -> b) -> [a] -> [a]
    -- nubOrdOn, for keys that aren't hashable
    """  #475 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, nubBy(lambda x, y: key(x) == key(y), xs))  #476 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubOn)  #471 (line in Coconut source)


@_coconut_tco  #479 (line in Coconut source)
def nubOrdBy(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #479 (line in Coconut source)
    """
    nubOrdBy :: (a -> a -> Ordering) -> [a] -> [a]
    """  #482 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, nubBy(lambda x, y: cmp(x, y) == eq, xs))  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubOrdBy)  #479 (line in Coconut source)


@_coconut_tco  #486 (line in Coconut source)
def nubSort(xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #486 (line in Coconut source)
    """
    nubSort :: Ord a => [a] -> [a]
    """  #489 (line in Coconut source)
    return _coconut_tail_call_of(nubSortOn)(ident, xs)  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubSort)  #486 (line in Coconut source)


@_coconut_tco  #493 (line in Coconut source)
def nubSortOn(key: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #493 (line in Coconut source)
    """
    nubSortOn :: Ord b => (a -> b) -> [a] -> [a]
    """  #496 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, [group_[0] for group_ in groupSortOn(key, xs)])  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubSortOn)  #493 (line in Coconut source)


@_coconut_tco  #500 (line in Coconut source)
def nubSortBy(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #500 (line in Coconut source)
    """
    nubSortBy :: (a -> a -> Ordering) -> [a] -> [a]
    """  #503 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, [group_[0] for group_ in groupSortBy(cmp, xs)])  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubSortBy)  #500 (line in Coconut source)


@_coconut_tco  #507 (line in Coconut source)
def maximumOn(key: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #507 (line in Coconut source)
    """
    maximumOn :: Ord b => (a -> b) -> [a] -> a
    -- the first element with the largest key
    """  #511 (line in Coconut source)
    return _coconut_tail_call_of(max)(xs, key=key)  #512 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumOn)  #507 (line in Coconut source)


@_coconut_tco  #515 (line in Coconut source)
def minimumOn(key: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #515 (line in Coconut source)
    """
    minimumOn :: Ord b => (a -> b) -> [a] -> a
    """  #518 (line in Coconut source)
    return _coconut_tail_call_of(min)(xs, key=key)  #519 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumOn)  #515 (line in Coconut source)


@_coconut_tco  #522 (line in Coconut source)
def sumOn_(key: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #522 (line in Coconut source)
    """
    sumOn' :: Num b => (a -> b) -> [a] -> b
    """  #525 (line in Coconut source)
    return _coconut_tail_call_of(reduce)((_coconut.operator.add), _map(key, xs), 0)  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sumOn_)  #522 (line in Coconut source)


@_coconut_tco  #529 (line in Coconut source)
def productOn_(key: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #529 (line in Coconut source)
    """
    productOn' :: Num b => (a -> b) -> [a] -> b
    """  #532 (line in Coconut source)
    return _coconut_tail_call_of(reduce)((_coconut.operator.mul), _map(key, xs), 1)  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(productOn_)  #529 (line in Coconut source)


@_coconut_tco  #536 (line in Coconut source)
def merge(xs: _coconut.typing.Iterable[T.Any], ys: _coconut.typing.Iterable[T.Any]) -> T.Any:  #536 (line in Coconut source)
    """
    merge :: Ord a => [a] -> [a] -> [a]
    -- merges two sorted lists
    """  #540 (line in Coconut source)
    return _coconut_tail_call_of(mergeBy)(compare, xs, ys)  #541 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(merge)  #536 (line in Coconut source)


@_coconut_tco  #544 (line in Coconut source)
def mergeBy(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any], ys: _coconut.typing.Iterable[T.Any]) -> T.Any:  #544 (line in Coconut source)
    """
    mergeBy :: (a -> a -> Ordering) -> [a] -> [a] -> [a]
    """  #547 (line in Coconut source)
    _coconut_where_left_0 = _seq(xs)  #549 (line in Coconut source)
    _coconut_where_right_0 = _seq(ys)  #550 (line in Coconut source)

    @_coconut_match_params('1 _coconut_match_arg_0')  #552 (line in Coconut source)
    def _coconut_where_smallest_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #552 (line in Coconut source)
        if TYPE_CHECKING:  #552 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_sentinel  #552 (line in Coconut source)
            _coconut_match_set_name_j = _coconut_sentinel  #552 (line in Coconut source)
            i = _coconut_sentinel  #552 (line in Coconut source)
            j = _coconut_sentinel  #552 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #553 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #552 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #552 (line in Coconut source)
            raise _coconut_FunctionMatchError('def smallest((i, j))', _coconut_match_args, _coconut_match_kwargs)  #552 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #552 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #552 (line in Coconut source)
            raise _coconut_FunctionMatchError('def smallest((i, j))', _coconut_match_args, _coconut_match_kwargs)  #552 (line in Coconut source)
        _coconut_match_set_name_i = _coconut_match_temp_0[0]  #552 (line in Coconut source)
        _coconut_match_set_name_j = _coconut_match_temp_0[1]  #552 (line in Coconut source)
        if _coconut_match_kwargs:  #552 (line in Coconut source)
            raise _coconut_FunctionMatchError('def smallest((i, j))', _coconut_match_args, _coconut_match_kwargs)  #552 (line in Coconut source)
        i = _coconut_match_set_name_i  #552 (line in Coconut source)
        j = _coconut_match_set_name_j  #552 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #552 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def smallest((i, j))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #552 (line in Coconut source)

        return (None if i == len(_coconut_where_left_0) and j == len(_coconut_where_right_0) else  #553 (line in Coconut source)
            (_coconut_where_left_0[i], (i + 1, j)) if j == len(_coconut_where_right_0) or (  #554 (line in Coconut source)
                i < len(_coconut_where_left_0) and cmp(_coconut_where_left_0[i], _coconut_where_right_0[j]) != gt)  #555 (line in Coconut source)
            else (_coconut_where_right_0[j], (i, j + 1)))  #557 (line in Coconut source)


    #: sum' :: Num a => [a] -> a
    if TYPE_CHECKING:  #552 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_smallest_0)  # type: ignore  #552 (line in Coconut source)
        def _coconut_where_smallest_0(_coconut_match_arg_0: _coconut.typing.Any, /): ...  #552 (line in Coconut source)


    return _coconut_tail_call_of(_like)(xs, unfold(_coconut_where_smallest_0, (0, 0)))  #548 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeBy)  #544 (line in Coconut source)


sum_ = _List.sum  #562 (line in Coconut source)

#: product' :: Num a => [a] -> a
product_ = _List.product  #565 (line in Coconut source)

#: dropWhileEnd' :: (a -> Bool) -> [a] -> [a]
dropWhileEnd_ = dropWhileEnd  #568 (line in Coconut source)


# Properties:


@_coconut_tco  #574 (line in Coconut source)
def comparingLength(xs: _coconut.typing.Iterable[T.Any], ys: _coconut.typing.Iterable[T.Any]) -> T.Any:  #574 (line in Coconut source)
    """
    comparingLength :: [a] -> [b] -> Ordering
    -- lazily, so one of them can be infinite
    """  #578 (line in Coconut source)
    _coconut_where_pairs_0 = zip_longest(xs, ys, fillvalue=_end)  #582 (line in Coconut source)


    return _coconut_tail_call_of(next)(  #579 (line in Coconut source)
        (lt if x is _end else gt for x, y in _coconut_where_pairs_0 if x is _end or y is _end), eq)  #580 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(comparingLength)  #574 (line in Coconut source)


_end: T.Any = sentinel("_end")  #585 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #585 (line in Coconut source)


def disjoint(xs: _coconut.typing.Iterable[T.Any], ys: _coconut.typing.Iterable[T.Any]) -> bool:  #588 (line in Coconut source)
    """
    disjoint :: Eq a => [a] -> [a] -> Bool
    """  #591 (line in Coconut source)
    return not any((_coconut_complex_partial(_coconut_in, {1: _seq(ys)}, 2, ())), xs)  #592 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjoint)  #588 (line in Coconut source)


@_coconut_tco  #595 (line in Coconut source)
def disjointOrdBy(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any], ys: _coconut.typing.Iterable[T.Any]) -> bool:  #595 (line in Coconut source)
    """
    disjointOrdBy :: (a -> a -> Ordering) -> [a] -> [a] -> Bool
    """  #598 (line in Coconut source)
    if TYPE_CHECKING:  #599 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(cmp(x, y) != eq) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #599 (line in Coconut source)
    else:  #599 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #599 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #599 (line in Coconut source)
            if TYPE_CHECKING:  #599 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #599 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #599 (line in Coconut source)
                x = _coconut_sentinel  #599 (line in Coconut source)
                y = _coconut_sentinel  #599 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #599 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #599 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #599 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #599 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #599 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #599 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #599 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_1[0]  #599 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_1[1]  #599 (line in Coconut source)
            if _coconut_match_kwargs:  #599 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #599 (line in Coconut source)
            x = _coconut_match_set_name_x  #599 (line in Coconut source)
            y = _coconut_match_set_name_y  #599 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #599 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #599 (line in Coconut source)
            return cmp(x, y) != eq  #599 (line in Coconut source)

    return _coconut_tail_call_of(all)((((lambda _coconut_lambda_arg_0: ([(cmp(x, y) != eq) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), cartesian_product(list(xs), list(ys)))  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjointOrdBy)  #595 (line in Coconut source)


@_coconut_tco  #602 (line in Coconut source)
def disjointOrd(xs: _coconut.typing.Iterable[T.Any], ys: _coconut.typing.Iterable[T.Any]) -> bool:  #602 (line in Coconut source)
    """
    disjointOrd :: Ord a => [a] -> [a] -> Bool
    -- disjoint, for hashable elements
    """  #606 (line in Coconut source)
    return _coconut_tail_call_of(frozenset(xs).isdisjoint)(ys)  #607 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjointOrd)  #602 (line in Coconut source)


@_coconut_tco  #610 (line in Coconut source)
def allSame(xs: _coconut.typing.Iterable[T.Any]) -> bool:  #610 (line in Coconut source)
    """
    allSame :: Eq a => [a] -> Bool
    """  #613 (line in Coconut source)
    return _coconut_tail_call_of(all_equal)(xs)  #614 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allSame)  #610 (line in Coconut source)


@_coconut_tco  #617 (line in Coconut source)
def anySame(xs: _coconut.typing.Iterable[T.Any]) -> bool:  #617 (line in Coconut source)
    """
    anySame :: Eq a => [a] -> Bool
    -- whether any element occurs more than once; stops at the first one that does
    """  #621 (line in Coconut source)
    _coconut_where_seen_0 = _seq(xs)  #623 (line in Coconut source)


    if TYPE_CHECKING:  #622 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(x in _coconut_where_seen_0[:i]) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #622 (line in Coconut source)
    else:  #622 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #622 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #622 (line in Coconut source)
            if TYPE_CHECKING:  #622 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #622 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #622 (line in Coconut source)
                i = _coconut_sentinel  #622 (line in Coconut source)
                x = _coconut_sentinel  #622 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #622 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #622 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #622 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #622 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[0]  #622 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #622 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #622 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_2[0]  #622 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_2[1]  #622 (line in Coconut source)
            if _coconut_match_kwargs:  #622 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #622 (line in Coconut source)
            i = _coconut_match_set_name_i  #622 (line in Coconut source)
            x = _coconut_match_set_name_x  #622 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #622 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #622 (line in Coconut source)
            return x in _coconut_where_seen_0[:i]  #622 (line in Coconut source)

    return _coconut_tail_call_of(any)((((lambda _coconut_lambda_arg_0: ([(x in _coconut_where_seen_0[:i]) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), enumerate(_coconut_where_seen_0))  #622 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(anySame)  #617 (line in Coconut source)


__all__ = [  #626 (line in Coconut source)
    "splitOn",  #627 (line in Coconut source)
    "chunksOf",  #628 (line in Coconut source)
    "wordsBy",  #629 (line in Coconut source)
    "linesBy",  #630 (line in Coconut source)
    "lower",  #631 (line in Coconut source)
    "upper",  #632 (line in Coconut source)
    "trim",  #633 (line in Coconut source)
    "trimStart",  #634 (line in Coconut source)
    "trimEnd",  #635 (line in Coconut source)
    "word1",  #636 (line in Coconut source)
    "line1",  #637 (line in Coconut source)
    "escapeHTML",  #638 (line in Coconut source)
    "unescapeHTML",  #639 (line in Coconut source)
    "escapeJSON",  #640 (line in Coconut source)
    "unescapeJSON",  #641 (line in Coconut source)
    "dropEnd",  #642 (line in Coconut source)
    "takeEnd",  #643 (line in Coconut source)
    "splitAtEnd",  #644 (line in Coconut source)
    "spanEnd",  #645 (line in Coconut source)
    "breakEnd",  #646 (line in Coconut source)
    "takeWhileEnd",  #647 (line in Coconut source)
    "breakOn",  #648 (line in Coconut source)
    "breakOnEnd",  #649 (line in Coconut source)
    "stripInfix",  #650 (line in Coconut source)
    "stripInfixEnd",  #651 (line in Coconut source)
    "dropPrefix",  #652 (line in Coconut source)
    "dropSuffix",  #653 (line in Coconut source)
    "split",  #654 (line in Coconut source)
    "replace",  #655 (line in Coconut source)
    "headDef",  #656 (line in Coconut source)
    "lastDef",  #657 (line in Coconut source)
    "notNull",  #658 (line in Coconut source)
    "list_",  #659 (line in Coconut source)
    "snoc",  #660 (line in Coconut source)
    "drop1",  #661 (line in Coconut source)
    "dropEnd1",  #662 (line in Coconut source)
    "mconcatMap",  #663 (line in Coconut source)
    "enumerate_",  #664 (line in Coconut source)
    "repeatedly",  #665 (line in Coconut source)
    "repeatedlyNE",  #666 (line in Coconut source)
    "firstJust",  #667 (line in Coconut source)
    "concatUnzip",  #668 (line in Coconut source)
    "concatUnzip3",  #669 (line in Coconut source)
    "zipFrom",  #670 (line in Coconut source)
    "zipWithFrom",  #671 (line in Coconut source)
    "zipWithLongest",  #672 (line in Coconut source)
    "groupOn",  #673 (line in Coconut source)
    "groupOnKey",  #674 (line in Coconut source)
    "groupSort",  #675 (line in Coconut source)
    "groupSortOn",  #676 (line in Coconut source)
    "groupSortBy",  #677 (line in Coconut source)
    "nubOrdOn",  #678 (line in Coconut source)
    "nubOn",  #679 (line in Coconut source)
    "nubOrdBy",  #680 (line in Coconut source)
    "nubSort",  #681 (line in Coconut source)
    "nubSortOn",  #682 (line in Coconut source)
    "nubSortBy",  #683 (line in Coconut source)
    "maximumOn",  #684 (line in Coconut source)
    "minimumOn",  #685 (line in Coconut source)
    "sumOn_",  #686 (line in Coconut source)
    "productOn_",  #687 (line in Coconut source)
    "merge",  #688 (line in Coconut source)
    "mergeBy",  #689 (line in Coconut source)
    "sum_",  #690 (line in Coconut source)
    "product_",  #691 (line in Coconut source)
    "dropWhileEnd_",  #692 (line in Coconut source)
    "comparingLength",  #693 (line in Coconut source)
    "disjoint",  #694 (line in Coconut source)
    "disjointOrdBy",  #695 (line in Coconut source)
    "disjointOrd",  #696 (line in Coconut source)
    "allSame",  #697 (line in Coconut source)
    "anySame"]  #698 (line in Coconut source)
__all__.extend(_List.__all__)  # NOQA (re-exported; pyright reads this form)  #700 (line in Coconut source)
