#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x55789219

# Compiled with Coconut version 3.3.1-post_dev11
# This file was compiled from ../../../prelude-source/Data/Text/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Text: the text package's strict Text API, on Python strs.

Text is str (and a Char is a one-character str), so pack and unpack are
the identity on strs, and every function here returns strs where Haskell's
returns Text. Import it qualified, as in Haskell: many names (map, filter,
zip, count, ...) clash with the Prelude's.

    import prelude.Data.Text as T
    T.splitOn(",", "a,b,,c") == ["a", "b", "", "c"]
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev11', '39', True)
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)
import builtins as _builtins  #14 (line in Coconut source)

from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.base.types import Ordering  #16 (line in Coconut source)
from prelude.base.types import compare  #16 (line in Coconut source)
from prelude.base.types import error  #16 (line in Coconut source)
from prelude.base.types import maybe  #16 (line in Coconut source)


Text = str  #19 (line in Coconut source)


@_coconut_tco  #22 (line in Coconut source)
def _nonempty(name: str, t: str) -> str:  #22 (line in Coconut source)
    if t:  #23 (line in Coconut source)
        return t  #23 (line in Coconut source)
    return _coconut_tail_call(error, "Data.Text." + name + ": empty input")  #23 (line in Coconut source)


# Creation and elimination:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonempty)  #22 (line in Coconut source)


@_coconut_tco  #29 (line in Coconut source)
def pack(s: _coconut.typing.Iterable[str]) -> str:  #29 (line in Coconut source)
    """
    pack :: String -> Text
    -- joins any iterable of characters into a str
    """  #33 (line in Coconut source)
    if (isinstance)(s, str):  #34 (line in Coconut source)
        return s  #34 (line in Coconut source)
    return _coconut_tail_call("".join, s)  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pack)  #29 (line in Coconut source)


def unpack(t: str) -> str:  #37 (line in Coconut source)
    """
    unpack :: Text -> String
    -- the identity: a str is already a String
    """  #41 (line in Coconut source)
    return t  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unpack)  #37 (line in Coconut source)


def singleton(c: str) -> str:  #45 (line in Coconut source)
    """
    singleton :: Char -> Text
    """  #48 (line in Coconut source)
    return c  #49 (line in Coconut source)


#: empty :: Text
if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #45 (line in Coconut source)


empty: str = ""  #53 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)


# Basic interface:


def cons(c: str, t: str) -> str:  #59 (line in Coconut source)
    """
    cons :: Char -> Text -> Text
    """  #62 (line in Coconut source)
    return c + t  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #59 (line in Coconut source)


def snoc(t: str, c: str) -> str:  #66 (line in Coconut source)
    """
    snoc :: Text -> Char -> Text
    """  #69 (line in Coconut source)
    return t + c  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snoc)  #66 (line in Coconut source)


def append(a: str, b: str) -> str:  #73 (line in Coconut source)
    """
    append :: Text -> Text -> Text
    """  #76 (line in Coconut source)
    return a + b  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(append)  #73 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def uncons(t: str) -> Maybe[(_coconut.typing.Tuple[str, str])]:  #80 (line in Coconut source)
    """
    uncons :: Text -> Maybe (Char, Text)
    """  #83 (line in Coconut source)
    if t:  #84 (line in Coconut source)
        return _coconut_tail_call(Just, (t[0], t[1:]))  #84 (line in Coconut source)
    return nothing  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncons)  #80 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def unsnoc(t: str) -> Maybe[(_coconut.typing.Tuple[str, str])]:  #87 (line in Coconut source)
    """
    unsnoc :: Text -> Maybe (Text, Char)
    """  #90 (line in Coconut source)
    if t:  #91 (line in Coconut source)
        return _coconut_tail_call(Just, (t[:-1], t[-1]))  #91 (line in Coconut source)
    return nothing  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsnoc)  #87 (line in Coconut source)


def head(t: str) -> str:  #94 (line in Coconut source)
    """
    head :: Text -> Char
    """  #97 (line in Coconut source)
    return _nonempty("head", t)[0]  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #94 (line in Coconut source)


def last(t: str) -> str:  #101 (line in Coconut source)
    """
    last :: Text -> Char
    """  #104 (line in Coconut source)
    return _nonempty("last", t)[-1]  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #101 (line in Coconut source)


def tail(t: str) -> str:  #108 (line in Coconut source)
    """
    tail :: Text -> Text
    """  #111 (line in Coconut source)
    return _nonempty("tail", t)[1:]  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tail)  #108 (line in Coconut source)


def init(t: str) -> str:  #115 (line in Coconut source)
    """
    init :: Text -> Text
    """  #118 (line in Coconut source)
    return _nonempty("init", t)[:-1]  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(init)  #115 (line in Coconut source)


def null(t: str) -> bool:  #122 (line in Coconut source)
    """
    null :: Text -> Bool
    """  #125 (line in Coconut source)
    return not t  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #122 (line in Coconut source)


def length(t: str) -> int:  #129 (line in Coconut source)
    """
    length :: Text -> Int
    """  #132 (line in Coconut source)
    return len(t)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #129 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def compareLength(t: str, n: int) -> Ordering:  #136 (line in Coconut source)
    """
    compareLength :: Text -> Int -> Ordering
    """  #139 (line in Coconut source)
    return _coconut_tail_call(compare, len(t), n)  #140 (line in Coconut source)


# Transformations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compareLength)  #136 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def map(func: _coconut.typing.Callable[[str], str], t: str) -> str:  #146 (line in Coconut source)
    """
    map :: (Char -> Char) -> Text -> Text
    """  #149 (line in Coconut source)
    return _coconut_tail_call("".join, (func(c) for c in t))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #146 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def intercalate(sep: str, ts: _coconut.typing.Iterable[str]) -> str:  #153 (line in Coconut source)
    """
    intercalate :: Text -> [Text] -> Text
    """  #156 (line in Coconut source)
    return _coconut_tail_call(sep.join, ts)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intercalate)  #153 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def intersperse(c: str, t: str) -> str:  #160 (line in Coconut source)
    """
    intersperse :: Char -> Text -> Text
    """  #163 (line in Coconut source)
    return _coconut_tail_call(c.join, t)  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperse)  #160 (line in Coconut source)


def transpose(ts: _coconut.typing.Iterable[str]) -> T.List[str]:  #167 (line in Coconut source)
    """
    transpose :: [Text] -> [Text]
    -- transpose(["abc", "de"]) == ["ad", "be", "c"]
    """  #171 (line in Coconut source)
    return ["".join(column) for column in zip_longest(*ts, fillvalue="")]  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transpose)  #167 (line in Coconut source)


def reverse(t: str) -> str:  #175 (line in Coconut source)
    """
    reverse :: Text -> Text
    """  #178 (line in Coconut source)
    return t[::-1]  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverse)  #175 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def replace(needle: str, replacement: str, haystack: str) -> str:  #182 (line in Coconut source)
    """
    replace :: Text -> Text -> Text -> Text
    -- replaces every (non-overlapping) needle in haystack
    """  #186 (line in Coconut source)
    return _coconut_tail_call(haystack.replace, _nonempty("replace", needle), replacement)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replace)  #182 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def toCaseFold(t: str) -> str:  #190 (line in Coconut source)
    """
    toCaseFold :: Text -> Text
    -- for caseless comparison (e.g. "ß" becomes "ss")
    """  #194 (line in Coconut source)
    return _coconut_tail_call(t.casefold)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toCaseFold)  #190 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def toLower(t: str) -> str:  #198 (line in Coconut source)
    """
    toLower :: Text -> Text
    """  #201 (line in Coconut source)
    return _coconut_tail_call(t.lower)  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toLower)  #198 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def toUpper(t: str) -> str:  #205 (line in Coconut source)
    """
    toUpper :: Text -> Text
    """  #208 (line in Coconut source)
    return _coconut_tail_call(t.upper)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toUpper)  #205 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def toTitle(t: str) -> str:  #212 (line in Coconut source)
    """
    toTitle :: Text -> Text
    """  #215 (line in Coconut source)
    return _coconut_tail_call(t.title)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toTitle)  #212 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def justifyLeft(k: int, c: str, t: str) -> str:  #219 (line in Coconut source)
    """
    justifyLeft :: Int -> Char -> Text -> Text
    -- pads t on the right with c to length k
    """  #223 (line in Coconut source)
    return _coconut_tail_call(t.ljust, k, c)  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(justifyLeft)  #219 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def justifyRight(k: int, c: str, t: str) -> str:  #227 (line in Coconut source)
    """
    justifyRight :: Int -> Char -> Text -> Text
    """  #230 (line in Coconut source)
    return _coconut_tail_call(t.rjust, k, c)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(justifyRight)  #227 (line in Coconut source)


def center(k: int, c: str, t: str) -> str:  #234 (line in Coconut source)
    """
    center :: Int -> Char -> Text -> Text
    -- center(8, "x", "HS") == "xxxHSxxx" (any extra padding goes on the left)
    """  #238 (line in Coconut source)
    _coconut_where_pad_0 = max(0, k - len(t))  #240 (line in Coconut source)


# Folds:


    return c * (_coconut_where_pad_0 - _coconut_where_pad_0 // 2) + t + c * (_coconut_where_pad_0 // 2)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(center)  #234 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #239 (line in Coconut source)

def foldl(func: _coconut.typing.Callable[[_coconut_typevar_A_0, str], _coconut_typevar_A_0], z: _coconut_typevar_A_0, t: str) -> _coconut_typevar_A_0:  #246 (line in Coconut source)
    """
    foldl :: (a -> Char -> a) -> a -> Text -> a
    """  #249 (line in Coconut source)
    return reduce(func, t, z)  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl)  #246 (line in Coconut source)


foldl_ = foldl  #253 (line in Coconut source)


def foldl1(func: _coconut.typing.Callable[[str, str], str], t: str) -> str:  #256 (line in Coconut source)
    """
    foldl1 :: (Char -> Char -> Char) -> Text -> Char
    """  #259 (line in Coconut source)
    return reduce(func, _nonempty("foldl1", t))  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl1)  #256 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #263 (line in Coconut source)

def foldr(func: _coconut.typing.Callable[[str, _coconut_typevar_A_1], _coconut_typevar_A_1], z: _coconut_typevar_A_1, t: str) -> _coconut_typevar_A_1:  #263 (line in Coconut source)
    """
    foldr :: (Char -> a -> a) -> a -> Text -> a
    """  #266 (line in Coconut source)
    return reduce(lambda acc, c: func(c, acc), reversed(t), z)  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr)  #263 (line in Coconut source)


def foldr1(func: _coconut.typing.Callable[[str, str], str], t: str) -> str:  #270 (line in Coconut source)
    """
    foldr1 :: (Char -> Char -> Char) -> Text -> Char
    """  #273 (line in Coconut source)
    return reduce(lambda acc, c: func(c, acc), reversed(_nonempty("foldr1", t)))  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr1)  #270 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def concat(ts: _coconut.typing.Iterable[str]) -> str:  #277 (line in Coconut source)
    """
    concat :: [Text] -> Text
    """  #280 (line in Coconut source)
    return _coconut_tail_call("".join, ts)  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concat)  #277 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def concatMap(func: _coconut.typing.Callable[[str], str], t: str) -> str:  #284 (line in Coconut source)
    """
    concatMap :: (Char -> Text) -> Text -> Text
    """  #287 (line in Coconut source)
    return _coconut_tail_call("".join, (func(c) for c in t))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatMap)  #284 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def any(pred: _coconut.typing.Callable[[str], bool], t: str) -> bool:  #291 (line in Coconut source)
    """
    any :: (Char -> Bool) -> Text -> Bool
    """  #294 (line in Coconut source)
    return _coconut_tail_call(_builtins.any, (pred(c) for c in t))  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #291 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def all(pred: _coconut.typing.Callable[[str], bool], t: str) -> bool:  #298 (line in Coconut source)
    """
    all :: (Char -> Bool) -> Text -> Bool
    """  #301 (line in Coconut source)
    return _coconut_tail_call(_builtins.all, (pred(c) for c in t))  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #298 (line in Coconut source)


def maximum(t: str) -> str:  #305 (line in Coconut source)
    """
    maximum :: Text -> Char
    """  #308 (line in Coconut source)
    return max(_nonempty("maximum", t))  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum)  #305 (line in Coconut source)


def minimum(t: str) -> str:  #312 (line in Coconut source)
    """
    minimum :: Text -> Char
    """  #315 (line in Coconut source)
    return min(_nonempty("minimum", t))  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum)  #312 (line in Coconut source)


@_coconut_tco  #319 (line in Coconut source)
def isAscii(t: str) -> bool:  #319 (line in Coconut source)
    """
    isAscii :: Text -> Bool
    """  #322 (line in Coconut source)
    return _coconut_tail_call(t.isascii)  #323 (line in Coconut source)


# Scans and accumulating maps:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAscii)  #319 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def scanl(func: _coconut.typing.Callable[[str, str], str], z: str, t: str) -> str:  #329 (line in Coconut source)
    """
    scanl :: (Char -> Char -> Char) -> Char -> Text -> Text
    -- scanl(f, z, t) has length len(t) + 1
    """  #333 (line in Coconut source)
    return _coconut_tail_call(("".join), scan(func, t, z))  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl)  #329 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def scanl1(func: _coconut.typing.Callable[[str, str], str], t: str) -> str:  #337 (line in Coconut source)
    """
    scanl1 :: (Char -> Char -> Char) -> Text -> Text
    """  #340 (line in Coconut source)
    return _coconut_tail_call(("".join), scan(func, t))  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl1)  #337 (line in Coconut source)


@_coconut_tco  #344 (line in Coconut source)
def scanr(func: _coconut.typing.Callable[[str, str], str], z: str, t: str) -> str:  #344 (line in Coconut source)
    """
    scanr :: (Char -> Char -> Char) -> Char -> Text -> Text
    """  #347 (line in Coconut source)
    return _coconut_tail_call((reverse), ("".join)(scan(lambda acc, c: func(c, acc), reversed(t), z)))  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr)  #344 (line in Coconut source)


@_coconut_tco  #355 (line in Coconut source)
def scanr1(func: _coconut.typing.Callable[[str, str], str], t: str) -> str:  #355 (line in Coconut source)
    """
    scanr1 :: (Char -> Char -> Char) -> Text -> Text
    """  #358 (line in Coconut source)
    return _coconut_tail_call((reverse), ("".join)(scan(lambda acc, c: func(c, acc), reversed(t))))  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr1)  #355 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #366 (line in Coconut source)

def mapAccumL(func: _coconut.typing.Callable[[_coconut_typevar_A_2, str], (_coconut.typing.Tuple[_coconut_typevar_A_2, str])], acc: _coconut_typevar_A_2, t: str) -> (_coconut.typing.Tuple[_coconut_typevar_A_2, str]):  #366 (line in Coconut source)
    """
    mapAccumL :: (a -> Char -> (a, Char)) -> a -> Text -> (a, Text)
    """  #369 (line in Coconut source)
    _coconut_where_steps_0: T.List[T.Any] = (list)(scan(lambda acc_c, c: func(acc_c[0], c), t, (acc, "")))  #371 (line in Coconut source)


    return (_coconut_where_steps_0[-1][0], ("".join)((fmap)(_coconut.operator.itemgetter((1)), _coconut_where_steps_0[1:])))  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumL)  #366 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #370 (line in Coconut source)

def mapAccumR(func: _coconut.typing.Callable[[_coconut_typevar_A_3, str], (_coconut.typing.Tuple[_coconut_typevar_A_3, str])], acc: _coconut_typevar_A_3, t: str) -> (_coconut.typing.Tuple[_coconut_typevar_A_3, str]):  #374 (line in Coconut source)
    """
    mapAccumR :: (a -> Char -> (a, Char)) -> a -> Text -> (a, Text)
    """  #377 (line in Coconut source)
    _coconut_where_out_acc_0, _coconut_where_out_0 = mapAccumL(func, acc, reverse(t))  #379 (line in Coconut source)


# Generation:


    return (_coconut_where_out_acc_0, reverse(_coconut_where_out_0))  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumR)  #374 (line in Coconut source)


def replicate(n: int, t: str) -> str:  #385 (line in Coconut source)
    """
    replicate :: Int -> Text -> Text
    """  #388 (line in Coconut source)
    return t * n  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #385 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #392 (line in Coconut source)

@_coconut_tco  #392 (line in Coconut source)
def unfoldr(func: _coconut.typing.Callable[[_coconut_typevar_B_0], Maybe[(_coconut.typing.Tuple[str, _coconut_typevar_B_0])]], seed: _coconut_typevar_B_0) -> str:  #392 (line in Coconut source)
    """
    unfoldr :: (a -> Maybe (Char, a)) -> a -> Text
    """  #395 (line in Coconut source)
    return _coconut_tail_call(("".join), unfold(lambda b: maybe(None, ident, func(b)), seed))  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #392 (line in Coconut source)


_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #399 (line in Coconut source)

@_coconut_tco  #399 (line in Coconut source)
def unfoldrN(n: int, func: _coconut.typing.Callable[[_coconut_typevar_B_1], Maybe[(_coconut.typing.Tuple[str, _coconut_typevar_B_1])]], seed: _coconut_typevar_B_1) -> str:  #399 (line in Coconut source)
    """
    unfoldrN :: Int -> (a -> Maybe (Char, a)) -> a -> Text
    -- like unfoldr, but produces at most n characters
    """  #403 (line in Coconut source)
    return _coconut_tail_call(("".join), _coconut_iter_getitem(unfold(lambda b: maybe(None, ident, func(b)), seed), _coconut.slice(None, n)))  #404 (line in Coconut source)


# Substrings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldrN)  #399 (line in Coconut source)


def take(n: int, t: str) -> str:  #410 (line in Coconut source)
    """
    take :: Int -> Text -> Text
    """  #413 (line in Coconut source)
    return t[:max(0, n)]  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #410 (line in Coconut source)


def takeEnd(n: int, t: str) -> str:  #417 (line in Coconut source)
    """
    takeEnd :: Int -> Text -> Text
    """  #420 (line in Coconut source)
    return t[len(t) - n:] if n > 0 else ""  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeEnd)  #417 (line in Coconut source)


def drop(n: int, t: str) -> str:  #424 (line in Coconut source)
    """
    drop :: Int -> Text -> Text
    """  #427 (line in Coconut source)
    return t[max(0, n):]  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #424 (line in Coconut source)


def dropEnd(n: int, t: str) -> str:  #431 (line in Coconut source)
    """
    dropEnd :: Int -> Text -> Text
    """  #434 (line in Coconut source)
    return t[:max(0, len(t) - n)] if n > 0 else t  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropEnd)  #431 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #438 (line in Coconut source)

def _prefix_length(pred: _coconut.typing.Callable[[_coconut_typevar_A_4], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> int:  #438 (line in Coconut source)
    return sum((1 for _ in takewhile(pred, xs)))  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prefix_length)  #438 (line in Coconut source)


def takeWhile(pred: _coconut.typing.Callable[[str], bool], t: str) -> str:  #442 (line in Coconut source)
    """
    takeWhile :: (Char -> Bool) -> Text -> Text
    """  #445 (line in Coconut source)
    return t[:_prefix_length(pred, t)]  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #442 (line in Coconut source)


def takeWhileEnd(pred: _coconut.typing.Callable[[str], bool], t: str) -> str:  #449 (line in Coconut source)
    """
    takeWhileEnd :: (Char -> Bool) -> Text -> Text
    """  #452 (line in Coconut source)
    return t[len(t) - _prefix_length(pred, t[::-1]):]  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileEnd)  #449 (line in Coconut source)


def dropWhile(pred: _coconut.typing.Callable[[str], bool], t: str) -> str:  #456 (line in Coconut source)
    """
    dropWhile :: (Char -> Bool) -> Text -> Text
    """  #459 (line in Coconut source)
    return t[_prefix_length(pred, t):]  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #456 (line in Coconut source)


def dropWhileEnd(pred: _coconut.typing.Callable[[str], bool], t: str) -> str:  #463 (line in Coconut source)
    """
    dropWhileEnd :: (Char -> Bool) -> Text -> Text
    """  #466 (line in Coconut source)
    return t[:len(t) - _prefix_length(pred, t[::-1])]  #467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileEnd)  #463 (line in Coconut source)


@_coconut_tco  #470 (line in Coconut source)
def dropAround(pred: _coconut.typing.Callable[[str], bool], t: str) -> str:  #470 (line in Coconut source)
    """
    dropAround :: (Char -> Bool) -> Text -> Text
    """  #473 (line in Coconut source)
    return _coconut_tail_call((dropWhileEnd), pred, (dropWhile)(pred, t))  #474 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropAround)  #470 (line in Coconut source)


@_coconut_tco  #481 (line in Coconut source)
def strip(t: str) -> str:  #481 (line in Coconut source)
    """
    strip :: Text -> Text
    -- removes leading and trailing whitespace
    """  #485 (line in Coconut source)
    return _coconut_tail_call(t.strip)  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strip)  #481 (line in Coconut source)


@_coconut_tco  #489 (line in Coconut source)
def stripStart(t: str) -> str:  #489 (line in Coconut source)
    """
    stripStart :: Text -> Text
    """  #492 (line in Coconut source)
    return _coconut_tail_call(t.lstrip)  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripStart)  #489 (line in Coconut source)


@_coconut_tco  #496 (line in Coconut source)
def stripEnd(t: str) -> str:  #496 (line in Coconut source)
    """
    stripEnd :: Text -> Text
    """  #499 (line in Coconut source)
    return _coconut_tail_call(t.rstrip)  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripEnd)  #496 (line in Coconut source)


def splitAt(n: int, t: str) -> (_coconut.typing.Tuple[str, str]):  #503 (line in Coconut source)
    """
    splitAt :: Int -> Text -> (Text, Text)
    """  #506 (line in Coconut source)
    return (take(n, t), drop(n, t))  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #503 (line in Coconut source)


def breakOn(needle: str, haystack: str) -> (_coconut.typing.Tuple[str, str]):  #510 (line in Coconut source)
    """
    breakOn :: Text -> Text -> (Text, Text)
    -- breakOn("::", "a::b::c") == ("a", "::b::c")
    """  #514 (line in Coconut source)
    _coconut_where_i_0 = haystack.find(_nonempty("breakOn", needle))  #516 (line in Coconut source)


    return (haystack, "") if _coconut_where_i_0 < 0 else (haystack[:_coconut_where_i_0], haystack[_coconut_where_i_0:])  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakOn)  #510 (line in Coconut source)


def breakOnEnd(needle: str, haystack: str) -> (_coconut.typing.Tuple[str, str]):  #519 (line in Coconut source)
    """
    breakOnEnd :: Text -> Text -> (Text, Text)
    -- breakOnEnd("::", "a::b::c") == ("a::b::", "c")
    """  #523 (line in Coconut source)
    _coconut_where_i_1 = haystack.rfind(_nonempty("breakOnEnd", needle))  #525 (line in Coconut source)


    return ("", haystack) if _coconut_where_i_1 < 0 else (haystack[:_coconut_where_i_1 + len(needle)], haystack[_coconut_where_i_1 + len(needle):])  #524 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakOnEnd)  #519 (line in Coconut source)


def breakOnAll(needle: str, haystack: str) -> T.List[(_coconut.typing.Tuple[str, str])]:  #528 (line in Coconut source)
    """
    breakOnAll :: Text -> Text -> [(Text, Text)]
    -- every way of splitting haystack at a (non-overlapping) needle:
    --  breakOnAll("::", "a::b::c") == [("a", "::b::c"), ("a::b", "::c")]
    """  #533 (line in Coconut source)
    return [(haystack[:i], haystack[i:]) for i in _find_all(_nonempty("breakOnAll", needle), haystack)]  #534 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakOnAll)  #528 (line in Coconut source)


def _find_all(needle: str, haystack: str) -> _coconut.typing.Iterable[int]:  #537 (line in Coconut source)
    return (takewhile)(_coconut_complex_partial(_coconut.operator.ge, {1: 0}, 2, ()), iterate(lambda i: haystack.find(needle, i + len(needle)), haystack.find(needle)))  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find_all)  #537 (line in Coconut source)


@_coconut_tco  #541 (line in Coconut source)
def break_(pred: _coconut.typing.Callable[[str], bool], t: str) -> (_coconut.typing.Tuple[str, str]):  #541 (line in Coconut source)
    """
    break :: (Char -> Bool) -> Text -> (Text, Text)
    """  #544 (line in Coconut source)
    return _coconut_tail_call(span, _coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), t)  #545 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(break_)  #541 (line in Coconut source)


@_coconut_tco  #548 (line in Coconut source)
def span(pred: _coconut.typing.Callable[[str], bool], t: str) -> (_coconut.typing.Tuple[str, str]):  #548 (line in Coconut source)
    """
    span :: (Char -> Bool) -> Text -> (Text, Text)
    """  #551 (line in Coconut source)
    return _coconut_tail_call(splitAt, _prefix_length(pred, t), t)  #552 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #548 (line in Coconut source)


def groupBy(eq: _coconut.typing.Callable[[str, str], bool], t: str) -> T.List[str]:  #555 (line in Coconut source)
    """
    groupBy :: (Char -> Char -> Bool) -> Text -> [Text]
    -- each group runs while eq(first character of the group, c)
    """  #559 (line in Coconut source)
    return ((list)((fmap)(lambda rest: rest[:_group_length(eq, rest)], (takewhile)(bool, iterate(lambda rest: rest[_group_length(eq, rest):], t)))))  #560 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #555 (line in Coconut source)


def _group_length(eq: _coconut.typing.Callable[[str, str], bool], t: str) -> int:  #568 (line in Coconut source)
    return 1 + _prefix_length(_coconut_partial(eq, t[0]), t[1:])  #569 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_group_length)  #568 (line in Coconut source)


@_coconut_tco  #572 (line in Coconut source)
def group(t: str) -> T.List[str]:  #572 (line in Coconut source)
    """
    group :: Text -> [Text]
    -- group("Mississippi") == ["M", "i", "ss", "i", "ss", "i", "pp", "i"]
    """  #576 (line in Coconut source)
    return _coconut_tail_call(groupBy, (_coconut.operator.eq), t)  #577 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group)  #572 (line in Coconut source)


def inits(t: str) -> T.List[str]:  #580 (line in Coconut source)
    """
    inits :: Text -> [Text]
    """  #583 (line in Coconut source)
    return [t[:i] for i in range(len(t) + 1)]  #584 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inits)  #580 (line in Coconut source)


def tails(t: str) -> T.List[str]:  #587 (line in Coconut source)
    """
    tails :: Text -> [Text]
    """  #590 (line in Coconut source)
    return [t[i:] for i in range(len(t) + 1)]  #591 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails)  #587 (line in Coconut source)


@_coconut_tco  #594 (line in Coconut source)
def splitOn(sep: str, t: str) -> T.List[str]:  #594 (line in Coconut source)
    """
    splitOn :: Text -> Text -> [Text]
    -- splitOn(",", "a,b,,c") == ["a", "b", "", "c"]; the separator
    --  can't be empty
    """  #599 (line in Coconut source)
    return _coconut_tail_call(t.split, _nonempty("splitOn", sep))  #600 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitOn)  #594 (line in Coconut source)


def split(pred: _coconut.typing.Callable[[str], bool], t: str) -> T.List[str]:  #603 (line in Coconut source)
    """
    split :: (Char -> Bool) -> Text -> [Text]
    -- splits at every character satisfying pred:
    --  split((=="a"), "aabbaca") == ["", "", "bb", "c", ""]
    """  #608 (line in Coconut source)
    _coconut_where_cuts_0 = [i for i, c in enumerate(t) if pred(c)]  #610 (line in Coconut source)


    return [t[start:stop] for start, stop in _builtins.zip(_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (0,), lambda: (i + 1 for i in _coconut_where_cuts_0)))), _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_where_cuts_0), lambda: (len(t),)))))]  #609 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #603 (line in Coconut source)


def chunksOf(k: int, t: str) -> T.List[str]:  #613 (line in Coconut source)
    """
    chunksOf :: Int -> Text -> [Text]
    -- chunksOf(3, "foobarba") == ["foo", "bar", "ba"]; [] if k <= 0
    """  #617 (line in Coconut source)
    return [t[i:i + k] for i in range(0, len(t), k)] if k > 0 else []  #618 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunksOf)  #613 (line in Coconut source)


@_coconut_tco  #621 (line in Coconut source)
def lines(t: str) -> T.List[str]:  #621 (line in Coconut source)
    """
    lines :: Text -> [Text]
    -- splits at newlines (only "\\n", as in Haskell)
    """  #625 (line in Coconut source)
    if t.endswith("\n"):  #626 (line in Coconut source)
        return t.split("\n")[:-1]  #626 (line in Coconut source)
    if t:  #626 (line in Coconut source)
        return _coconut_tail_call(t.split, "\n")  #626 (line in Coconut source)
    return []  #626 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lines)  #621 (line in Coconut source)


@_coconut_tco  #629 (line in Coconut source)
def words(t: str) -> T.List[str]:  #629 (line in Coconut source)
    """
    words :: Text -> [Text]
    """  #632 (line in Coconut source)
    return _coconut_tail_call(t.split)  #633 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(words)  #629 (line in Coconut source)


@_coconut_tco  #636 (line in Coconut source)
def unlines(ts: _coconut.typing.Iterable[str]) -> str:  #636 (line in Coconut source)
    """
    unlines :: [Text] -> Text
    """  #639 (line in Coconut source)
    return _coconut_tail_call("".join, (line + "\n" for line in ts))  #640 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unlines)  #636 (line in Coconut source)


@_coconut_tco  #643 (line in Coconut source)
def unwords(ts: _coconut.typing.Iterable[str]) -> str:  #643 (line in Coconut source)
    """
    unwords :: [Text] -> Text
    """  #646 (line in Coconut source)
    return _coconut_tail_call(" ".join, ts)  #647 (line in Coconut source)


# Predicates and views:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unwords)  #643 (line in Coconut source)


@_coconut_tco  #653 (line in Coconut source)
def isPrefixOf(a: str, b: str) -> bool:  #653 (line in Coconut source)
    """
    isPrefixOf :: Text -> Text -> Bool
    """  #656 (line in Coconut source)
    return _coconut_tail_call(b.startswith, a)  #657 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPrefixOf)  #653 (line in Coconut source)


@_coconut_tco  #660 (line in Coconut source)
def isSuffixOf(a: str, b: str) -> bool:  #660 (line in Coconut source)
    """
    isSuffixOf :: Text -> Text -> Bool
    """  #663 (line in Coconut source)
    return _coconut_tail_call(b.endswith, a)  #664 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSuffixOf)  #660 (line in Coconut source)


def isInfixOf(a: str, b: str) -> bool:  #667 (line in Coconut source)
    """
    isInfixOf :: Text -> Text -> Bool
    """  #670 (line in Coconut source)
    return a in b  #671 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isInfixOf)  #667 (line in Coconut source)


@_coconut_tco  #674 (line in Coconut source)
def stripPrefix(prefix: str, t: str) -> Maybe[str]:  #674 (line in Coconut source)
    """
    stripPrefix :: Text -> Text -> Maybe Text
    """  #677 (line in Coconut source)
    if t.startswith(prefix):  #678 (line in Coconut source)
        return _coconut_tail_call(Just, t[len(prefix):])  #678 (line in Coconut source)
    return nothing  #678 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripPrefix)  #674 (line in Coconut source)


@_coconut_tco  #681 (line in Coconut source)
def stripSuffix(suffix: str, t: str) -> Maybe[str]:  #681 (line in Coconut source)
    """
    stripSuffix :: Text -> Text -> Maybe Text
    """  #684 (line in Coconut source)
    if t.endswith(suffix):  #685 (line in Coconut source)
        return _coconut_tail_call(Just, t[:len(t) - len(suffix)])  #685 (line in Coconut source)
    return nothing  #685 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripSuffix)  #681 (line in Coconut source)


def commonPrefixes(a: str, b: str) -> Maybe[(_coconut.typing.Tuple[str, str, str])]:  #688 (line in Coconut source)
    """
    commonPrefixes :: Text -> Text -> Maybe (Text, Text, Text)
    -- commonPrefixes("foobar", "fooquux") == Just(("foo", "bar", "quux")),
    --  and Nothing if a and b have no common prefix
    """  #693 (line in Coconut source)
    _coconut_where_n_0 = _prefix_length(lambda i: a[i] == b[i], range(min(len(a), len(b))))  #695 (line in Coconut source)


# Searching:


    return Just((a[:_coconut_where_n_0], a[_coconut_where_n_0:], b[_coconut_where_n_0:])) if _coconut_where_n_0 else nothing  #694 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commonPrefixes)  #688 (line in Coconut source)


@_coconut_tco  #694 (line in Coconut source)
def filter(pred: _coconut.typing.Callable[[str], bool], t: str) -> str:  #701 (line in Coconut source)
    """
    filter :: (Char -> Bool) -> Text -> Text
    """  #704 (line in Coconut source)
    return _coconut_tail_call("".join, (c for c in t if pred(c)))  #705 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #701 (line in Coconut source)


def find(pred: _coconut.typing.Callable[[str], bool], t: str) -> Maybe[str]:  #708 (line in Coconut source)
    """
    find :: (Char -> Bool) -> Text -> Maybe Char
    """  #711 (line in Coconut source)
    _coconut_where_i_2 = _prefix_length(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), t)  #713 (line in Coconut source)


    return Just(t[_coconut_where_i_2]) if _coconut_where_i_2 < len(t) else nothing  #712 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #708 (line in Coconut source)


def elem(c: str, t: str) -> bool:  #716 (line in Coconut source)
    """
    elem :: Char -> Text -> Bool
    """  #719 (line in Coconut source)
    return c in t  #720 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #716 (line in Coconut source)


def partition(pred: _coconut.typing.Callable[[str], bool], t: str) -> (_coconut.typing.Tuple[str, str]):  #723 (line in Coconut source)
    """
    partition :: (Char -> Bool) -> Text -> (Text, Text)
    """  #726 (line in Coconut source)
    return ("".join((c for c in t if pred(c))), "".join((c for c in t if not pred(c))))  #727 (line in Coconut source)


# Indexing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #723 (line in Coconut source)


@_coconut_tco  #733 (line in Coconut source)
def index(t: str, n: int) -> str:  #733 (line in Coconut source)
    """
    index :: Text -> Int -> Char
    """  #736 (line in Coconut source)
    if 0 <= n < len(t):  #737 (line in Coconut source)
        return t[n]  #737 (line in Coconut source)
    return _coconut_tail_call(error, "Data.Text.index: index out of bounds")  #737 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #733 (line in Coconut source)


def findIndex(pred: _coconut.typing.Callable[[str], bool], t: str) -> Maybe[int]:  #740 (line in Coconut source)
    """
    findIndex :: (Char -> Bool) -> Text -> Maybe Int
    """  #743 (line in Coconut source)
    _coconut_where_i_3 = _prefix_length(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), t)  #745 (line in Coconut source)


    return Just(_coconut_where_i_3) if _coconut_where_i_3 < len(t) else nothing  #744 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #740 (line in Coconut source)


@_coconut_tco  #744 (line in Coconut source)
def count(needle: str, haystack: str) -> int:  #748 (line in Coconut source)
    """
    count :: Text -> Text -> Int
    -- the number of non-overlapping occurrences of needle in haystack
    """  #752 (line in Coconut source)
    return _coconut_tail_call(haystack.count, _nonempty("count", needle))  #753 (line in Coconut source)


# Zipping:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #748 (line in Coconut source)


def zip(a: str, b: str) -> T.List[(_coconut.typing.Tuple[str, str])]:  #759 (line in Coconut source)
    """
    zip :: Text -> Text -> [(Char, Char)]
    """  #762 (line in Coconut source)
    return (list)(_builtins.zip(a, b))  #763 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip)  #759 (line in Coconut source)


@_coconut_tco  #766 (line in Coconut source)
def zipWith(func: _coconut.typing.Callable[[str, str], str], a: str, b: str) -> str:  #766 (line in Coconut source)
    """
    zipWith :: (Char -> Char -> Char) -> Text -> Text -> Text
    """  #769 (line in Coconut source)
    return _coconut_tail_call("".join, (func(x, y) for x, y in _builtins.zip(a, b)))  #770 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #766 (line in Coconut source)


def copy(t: str) -> str:  #773 (line in Coconut source)
    """
    copy :: Text -> Text
    -- the identity (strs are immutable)
    """  #777 (line in Coconut source)
    return t  #778 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copy)  #773 (line in Coconut source)


__all__ = ["Text", "pack", "unpack", "singleton", "empty", "cons", "snoc", "append", "uncons", "unsnoc", "head", "last", "tail", "init", "null", "length", "compareLength", "map", "intercalate", "intersperse", "transpose", "reverse", "replace", "toCaseFold", "toLower", "toUpper", "toTitle", "justifyLeft", "justifyRight", "center", "foldl", "foldl_", "foldl1", "foldr", "foldr1", "concat", "concatMap", "any", "all", "maximum", "minimum", "isAscii", "scanl", "scanl1", "scanr", "scanr1", "mapAccumL", "mapAccumR", "replicate", "unfoldr", "unfoldrN", "take", "takeEnd", "drop", "dropEnd", "takeWhile", "takeWhileEnd", "dropWhile", "dropWhileEnd", "dropAround", "strip", "stripStart", "stripEnd", "splitAt", "breakOn", "breakOnEnd", "breakOnAll", "break_", "span", "groupBy", "group", "inits", "tails", "splitOn", "split", "chunksOf", "lines", "words", "unlines", "unwords", "isPrefixOf", "isSuffixOf", "isInfixOf", "stripPrefix", "stripSuffix", "commonPrefixes", "filter", "find", "elem", "partition", "index", "findIndex", "count", "zip", "zipWith", "copy"]  #781 (line in Coconut source)
