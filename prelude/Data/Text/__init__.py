#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf3634b77

# Compiled with Coconut version 3.4.0-post_dev138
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)
import builtins as _builtins  #14 (line in Coconut source)

from prelude.base.classes import fmap as _fmap  #16 (line in Coconut source)
from prelude.base.classes import bind as _bind  #16 (line in Coconut source)
from prelude.base.classes import pure as _pure  #16 (line in Coconut source)
from prelude.base.foldable import foldlM  #17 (line in Coconut source)
from prelude.base.show import show  #18 (line in Coconut source)
from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import nothing  #19 (line in Coconut source)
from prelude.base.types import Ordering  #19 (line in Coconut source)
from prelude.base.types import compare  #19 (line in Coconut source)
from prelude.base.types import error  #19 (line in Coconut source)
from prelude.base.types import maybe  #19 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #20 (line in Coconut source)


Text = str  #23 (line in Coconut source)
StrictText = str  #24 (line in Coconut source)
LazyText = str  #25 (line in Coconut source)


@_coconut_tco  #28 (line in Coconut source)
def _nonempty(name: str, t: str) -> str:  #28 (line in Coconut source)
    if t:  #29 (line in Coconut source)
        return t  #29 (line in Coconut source)
    return _coconut_tail_call_of(error)("Data.Text." + name + ": empty input")  #29 (line in Coconut source)


# Creation and elimination:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonempty)  #28 (line in Coconut source)


def pack(s: _coconut.typing.Iterable[str]) -> str:  #35 (line in Coconut source)
    """
    pack :: String -> Text
    -- joins any iterable of characters into a str
    """  #39 (line in Coconut source)
    return s if (_coconut.isinstance)(s, str) else "".join(s)  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pack)  #35 (line in Coconut source)


def unpack(t: str) -> str:  #43 (line in Coconut source)
    """
    unpack :: Text -> String
    -- the identity: a str is already a String
    """  #47 (line in Coconut source)
    return t  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unpack)  #43 (line in Coconut source)


def singleton(c: str) -> str:  #51 (line in Coconut source)
    """
    singleton :: Char -> Text
    """  #54 (line in Coconut source)
    return c  #55 (line in Coconut source)


#: empty :: Text
if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #51 (line in Coconut source)


empty: str = ""  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)


# Basic interface:


def cons(c: str, t: str) -> str:  #65 (line in Coconut source)
    """
    cons :: Char -> Text -> Text
    """  #68 (line in Coconut source)
    return c + t  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #65 (line in Coconut source)


def snoc(t: str, c: str) -> str:  #72 (line in Coconut source)
    """
    snoc :: Text -> Char -> Text
    """  #75 (line in Coconut source)
    return t + c  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snoc)  #72 (line in Coconut source)


def append(a: str, b: str) -> str:  #79 (line in Coconut source)
    """
    append :: Text -> Text -> Text
    """  #82 (line in Coconut source)
    return a + b  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(append)  #79 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def uncons(t: str) -> Maybe[(_coconut.typing.Tuple[str, str])]:  #86 (line in Coconut source)
    """
    uncons :: Text -> Maybe (Char, Text)
    """  #89 (line in Coconut source)
    if t:  #90 (line in Coconut source)
        return _coconut_tail_call_of(Just)((t[0], t[1:]))  #90 (line in Coconut source)
    return nothing  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncons)  #86 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def unsnoc(t: str) -> Maybe[(_coconut.typing.Tuple[str, str])]:  #93 (line in Coconut source)
    """
    unsnoc :: Text -> Maybe (Text, Char)
    """  #96 (line in Coconut source)
    if t:  #97 (line in Coconut source)
        return _coconut_tail_call_of(Just)((t[:-1], t[-1]))  #97 (line in Coconut source)
    return nothing  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsnoc)  #93 (line in Coconut source)


def head(t: str) -> str:  #100 (line in Coconut source)
    """
    head :: Text -> Char
    """  #103 (line in Coconut source)
    return _nonempty("head", t)[0]  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #100 (line in Coconut source)


def last(t: str) -> str:  #107 (line in Coconut source)
    """
    last :: Text -> Char
    """  #110 (line in Coconut source)
    return _nonempty("last", t)[-1]  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #107 (line in Coconut source)


def tail(t: str) -> str:  #114 (line in Coconut source)
    """
    tail :: Text -> Text
    """  #117 (line in Coconut source)
    return _nonempty("tail", t)[1:]  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tail)  #114 (line in Coconut source)


def init(t: str) -> str:  #121 (line in Coconut source)
    """
    init :: Text -> Text
    """  #124 (line in Coconut source)
    return _nonempty("init", t)[:-1]  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(init)  #121 (line in Coconut source)


def null(t: str) -> bool:  #128 (line in Coconut source)
    """
    null :: Text -> Bool
    """  #131 (line in Coconut source)
    return not t  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #128 (line in Coconut source)


def length(t: str) -> int:  #135 (line in Coconut source)
    """
    length :: Text -> Int
    """  #138 (line in Coconut source)
    return len(t)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #135 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def compareLength(t: str, n: int) -> Ordering:  #142 (line in Coconut source)
    """
    compareLength :: Text -> Int -> Ordering
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(compare)(len(t), n)  #146 (line in Coconut source)


# Transformations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compareLength)  #142 (line in Coconut source)


def map(func: _coconut.typing.Callable[[str], str], t: str) -> str:  #152 (line in Coconut source)
    """
    map :: (Char -> Char) -> Text -> Text
    """  #155 (line in Coconut source)
    return "".join([func(c) for c in t])  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #152 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def intercalate(sep: str, ts: _coconut.typing.Iterable[str]) -> str:  #159 (line in Coconut source)
    """
    intercalate :: Text -> [Text] -> Text
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(sep.join)(ts)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intercalate)  #159 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def intersperse(c: str, t: str) -> str:  #166 (line in Coconut source)
    """
    intersperse :: Char -> Text -> Text
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(c.join)(t)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperse)  #166 (line in Coconut source)


def transpose(ts: _coconut.typing.Iterable[str]) -> T.List[str]:  #173 (line in Coconut source)
    """
    transpose :: [Text] -> [Text]
    -- transpose(["abc", "de"]) == ["ad", "be", "c"]
    """  #177 (line in Coconut source)
    return ["".join(column) for column in zip_longest(*ts, fillvalue="")]  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transpose)  #173 (line in Coconut source)


def reverse(t: str) -> str:  #181 (line in Coconut source)
    """
    reverse :: Text -> Text
    """  #184 (line in Coconut source)
    return t[::-1]  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverse)  #181 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def replace(needle: str, replacement: str, haystack: str) -> str:  #188 (line in Coconut source)
    """
    replace :: Text -> Text -> Text -> Text
    -- replaces every (non-overlapping) needle in haystack
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(haystack.replace)(_nonempty("replace", needle), replacement)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replace)  #188 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def toCaseFold(t: str) -> str:  #196 (line in Coconut source)
    """
    toCaseFold :: Text -> Text
    -- for caseless comparison (e.g. "ß" becomes "ss")
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(t.casefold)()  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toCaseFold)  #196 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def toLower(t: str) -> str:  #204 (line in Coconut source)
    """
    toLower :: Text -> Text
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(t.lower)()  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toLower)  #204 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def toUpper(t: str) -> str:  #211 (line in Coconut source)
    """
    toUpper :: Text -> Text
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(t.upper)()  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toUpper)  #211 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def toTitle(t: str) -> str:  #218 (line in Coconut source)
    """
    toTitle :: Text -> Text
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(t.title)()  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toTitle)  #218 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def justifyLeft(k: int, c: str, t: str) -> str:  #225 (line in Coconut source)
    """
    justifyLeft :: Int -> Char -> Text -> Text
    -- pads t on the right with c to length k
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of(t.ljust)(k, c)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(justifyLeft)  #225 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def justifyRight(k: int, c: str, t: str) -> str:  #233 (line in Coconut source)
    """
    justifyRight :: Int -> Char -> Text -> Text
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of(t.rjust)(k, c)  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(justifyRight)  #233 (line in Coconut source)


def center(k: int, c: str, t: str) -> str:  #240 (line in Coconut source)
    """
    center :: Int -> Char -> Text -> Text
    -- center(8, "x", "HS") == "xxxHSxxx" (any extra padding goes on the left)
    """  #244 (line in Coconut source)
    _coconut_where_pad_0 = max(0, k - len(t))  #246 (line in Coconut source)


    # Folds:


    return c * (_coconut_where_pad_0 - _coconut_where_pad_0 // 2) + t + c * (_coconut_where_pad_0 // 2)  #245 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(center)  #240 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #252 (line in Coconut source)

def foldl(func: _coconut.typing.Callable[[_coconut_typevar_A_0, str], _coconut_typevar_A_0], z: _coconut_typevar_A_0, t: str) -> _coconut_typevar_A_0:  #252 (line in Coconut source)
    """
    foldl :: (a -> Char -> a) -> a -> Text -> a
    """  #255 (line in Coconut source)
    return reduce(func, t, z)  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl)  #252 (line in Coconut source)


foldl_ = foldl  #259 (line in Coconut source)


def foldl1(func: _coconut.typing.Callable[[str, str], str], t: str) -> str:  #262 (line in Coconut source)
    """
    foldl1 :: (Char -> Char -> Char) -> Text -> Char
    """  #265 (line in Coconut source)
    return reduce(func, _nonempty("foldl1", t))  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl1)  #262 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #269 (line in Coconut source)

def foldr(func: _coconut.typing.Callable[[str, _coconut_typevar_A_1], _coconut_typevar_A_1], z: _coconut_typevar_A_1, t: str) -> _coconut_typevar_A_1:  #269 (line in Coconut source)
    """
    foldr :: (Char -> a -> a) -> a -> Text -> a
    """  #272 (line in Coconut source)
    return reduce(lambda acc, c: func(c, acc), reversed(t), z)  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr)  #269 (line in Coconut source)


def foldr1(func: _coconut.typing.Callable[[str, str], str], t: str) -> str:  #276 (line in Coconut source)
    """
    foldr1 :: (Char -> Char -> Char) -> Text -> Char
    """  #279 (line in Coconut source)
    return reduce(lambda acc, c: func(c, acc), reversed(_nonempty("foldr1", t)))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr1)  #276 (line in Coconut source)


def concat(ts: _coconut.typing.Iterable[str]) -> str:  #283 (line in Coconut source)
    """
    concat :: [Text] -> Text
    """  #286 (line in Coconut source)
    return "".join(ts)  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concat)  #283 (line in Coconut source)


def concatMap(func: _coconut.typing.Callable[[str], str], t: str) -> str:  #290 (line in Coconut source)
    """
    concatMap :: (Char -> Text) -> Text -> Text
    """  #293 (line in Coconut source)
    return "".join([func(c) for c in t])  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatMap)  #290 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def any(pred: _coconut.typing.Callable[[str], bool], t: str) -> bool:  #297 (line in Coconut source)
    """
    any :: (Char -> Bool) -> Text -> Bool
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.any)((pred(c) for c in t))  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #297 (line in Coconut source)


@_coconut_tco  #304 (line in Coconut source)
def all(pred: _coconut.typing.Callable[[str], bool], t: str) -> bool:  #304 (line in Coconut source)
    """
    all :: (Char -> Bool) -> Text -> Bool
    """  #307 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.all)((pred(c) for c in t))  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #304 (line in Coconut source)


def maximum(t: str) -> str:  #311 (line in Coconut source)
    """
    maximum :: Text -> Char
    """  #314 (line in Coconut source)
    return max(_nonempty("maximum", t))  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum)  #311 (line in Coconut source)


def minimum(t: str) -> str:  #318 (line in Coconut source)
    """
    minimum :: Text -> Char
    """  #321 (line in Coconut source)
    return min(_nonempty("minimum", t))  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum)  #318 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def isAscii(t: str) -> bool:  #325 (line in Coconut source)
    """
    isAscii :: Text -> Bool
    """  #328 (line in Coconut source)
    return _coconut_tail_call_of(t.isascii)()  #329 (line in Coconut source)


# Scans and accumulating maps:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAscii)  #325 (line in Coconut source)


def scanl(func: _coconut.typing.Callable[[str, str], str], z: str, t: str) -> str:  #335 (line in Coconut source)
    """
    scanl :: (Char -> Char -> Char) -> Char -> Text -> Text
    -- scanl(f, z, t) has length len(t) + 1
    """  #339 (line in Coconut source)
    return "".join(scan(func, t, z))  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl)  #335 (line in Coconut source)


def scanl1(func: _coconut.typing.Callable[[str, str], str], t: str) -> str:  #343 (line in Coconut source)
    """
    scanl1 :: (Char -> Char -> Char) -> Text -> Text
    """  #346 (line in Coconut source)
    return "".join(scan(func, t))  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl1)  #343 (line in Coconut source)


@_coconut_tco  #350 (line in Coconut source)
def scanr(func: _coconut.typing.Callable[[str, str], str], z: str, t: str) -> str:  #350 (line in Coconut source)
    """
    scanr :: (Char -> Char -> Char) -> Char -> Text -> Text
    """  #353 (line in Coconut source)
    return _coconut_tail_call_of((reverse))(  #354 (line in Coconut source)
        "".join(  #356 (line in Coconut source)
        scan(lambda acc, c: func(c, acc), reversed(t), z)))  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr)  #350 (line in Coconut source)


@_coconut_tco  #361 (line in Coconut source)
def scanr1(func: _coconut.typing.Callable[[str, str], str], t: str) -> str:  #361 (line in Coconut source)
    """
    scanr1 :: (Char -> Char -> Char) -> Text -> Text
    """  #364 (line in Coconut source)
    return _coconut_tail_call_of((reverse))(  #365 (line in Coconut source)
        "".join(  #367 (line in Coconut source)
        scan(lambda acc, c: func(c, acc), reversed(t))))  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr1)  #361 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #372 (line in Coconut source)

def mapAccumL(func: _coconut.typing.Callable[[_coconut_typevar_A_2, str], (_coconut.typing.Tuple[_coconut_typevar_A_2, str])], acc: _coconut_typevar_A_2, t: str) -> (_coconut.typing.Tuple[_coconut_typevar_A_2, str]):  #372 (line in Coconut source)
    """
    mapAccumL :: (a -> Char -> (a, Char)) -> a -> Text -> (a, Text)
    """  #375 (line in Coconut source)
    _coconut_where_steps_0: T.List[T.Any] = (  #377 (line in Coconut source)
        (list)(scan(lambda acc_c, c: func(acc_c[0], c), t, (acc, ""))))  #378 (line in Coconut source)


    return (_coconut_where_steps_0[-1][0], "".join((fmap)(_coconut.operator.itemgetter((1)), _coconut_where_steps_0[1:])))  #376 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumL)  #372 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #382 (line in Coconut source)

def mapAccumR(func: _coconut.typing.Callable[[_coconut_typevar_A_3, str], (_coconut.typing.Tuple[_coconut_typevar_A_3, str])], acc: _coconut_typevar_A_3, t: str) -> (_coconut.typing.Tuple[_coconut_typevar_A_3, str]):  #382 (line in Coconut source)
    """
    mapAccumR :: (a -> Char -> (a, Char)) -> a -> Text -> (a, Text)
    """  #385 (line in Coconut source)
    _coconut_where_out_acc_0, _coconut_where_out_0 = mapAccumL(func, acc, reverse(t))  #387 (line in Coconut source)


    # Generation:


    return (_coconut_where_out_acc_0, reverse(_coconut_where_out_0))  #386 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumR)  #382 (line in Coconut source)


def replicate(n: int, t: str) -> str:  #393 (line in Coconut source)
    """
    replicate :: Int -> Text -> Text
    """  #396 (line in Coconut source)
    return t * n  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #393 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #400 (line in Coconut source)

def unfoldr(func: _coconut.typing.Callable[[_coconut_typevar_B_0], Maybe[(_coconut.typing.Tuple[str, _coconut_typevar_B_0])]], seed: _coconut_typevar_B_0) -> str:  #400 (line in Coconut source)
    """
    unfoldr :: (a -> Maybe (Char, a)) -> a -> Text
    """  #403 (line in Coconut source)
    return "".join(unfold(lambda b: maybe(None, ident, func(b)), seed))  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #400 (line in Coconut source)


_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #407 (line in Coconut source)

def unfoldrN(n: int, func: _coconut.typing.Callable[[_coconut_typevar_B_1], Maybe[(_coconut.typing.Tuple[str, _coconut_typevar_B_1])]], seed: _coconut_typevar_B_1) -> str:  #407 (line in Coconut source)
    """
    unfoldrN :: Int -> (a -> Maybe (Char, a)) -> a -> Text
    -- like unfoldr, but produces at most n characters
    """  #411 (line in Coconut source)
    return "".join(_coconut_iter_getitem(unfold(lambda b: maybe(None, ident, func(b)), seed), _coconut.slice(None, n)))  #412 (line in Coconut source)


# Substrings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldrN)  #407 (line in Coconut source)


def take(n: int, t: str) -> str:  #418 (line in Coconut source)
    """
    take :: Int -> Text -> Text
    """  #421 (line in Coconut source)
    return t[:max(0, n)]  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #418 (line in Coconut source)


def takeEnd(n: int, t: str) -> str:  #425 (line in Coconut source)
    """
    takeEnd :: Int -> Text -> Text
    """  #428 (line in Coconut source)
    return t[max(0, len(t) - n):] if n > 0 else ""  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeEnd)  #425 (line in Coconut source)


def drop(n: int, t: str) -> str:  #432 (line in Coconut source)
    """
    drop :: Int -> Text -> Text
    """  #435 (line in Coconut source)
    return t[max(0, n):]  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #432 (line in Coconut source)


def dropEnd(n: int, t: str) -> str:  #439 (line in Coconut source)
    """
    dropEnd :: Int -> Text -> Text
    """  #442 (line in Coconut source)
    return t[:max(0, len(t) - n)] if n > 0 else t  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropEnd)  #439 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #446 (line in Coconut source)

def _prefix_length(pred: _coconut.typing.Callable[[_coconut_typevar_A_4], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> int:  #446 (line in Coconut source)
    return sum((1 for _ in takewhile(pred, xs)))  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prefix_length)  #446 (line in Coconut source)


def takeWhile(pred: _coconut.typing.Callable[[str], bool], t: str) -> str:  #450 (line in Coconut source)
    """
    takeWhile :: (Char -> Bool) -> Text -> Text
    """  #453 (line in Coconut source)
    return t[:_prefix_length(pred, t)]  #454 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #450 (line in Coconut source)


def takeWhileEnd(pred: _coconut.typing.Callable[[str], bool], t: str) -> str:  #457 (line in Coconut source)
    """
    takeWhileEnd :: (Char -> Bool) -> Text -> Text
    """  #460 (line in Coconut source)
    return t[len(t) - _prefix_length(pred, t[::-1]):]  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileEnd)  #457 (line in Coconut source)


def dropWhile(pred: _coconut.typing.Callable[[str], bool], t: str) -> str:  #464 (line in Coconut source)
    """
    dropWhile :: (Char -> Bool) -> Text -> Text
    """  #467 (line in Coconut source)
    return t[_prefix_length(pred, t):]  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #464 (line in Coconut source)


def dropWhileEnd(pred: _coconut.typing.Callable[[str], bool], t: str) -> str:  #471 (line in Coconut source)
    """
    dropWhileEnd :: (Char -> Bool) -> Text -> Text
    """  #474 (line in Coconut source)
    return t[:len(t) - _prefix_length(pred, t[::-1])]  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileEnd)  #471 (line in Coconut source)


@_coconut_tco  #478 (line in Coconut source)
def dropAround(pred: _coconut.typing.Callable[[str], bool], t: str) -> str:  #478 (line in Coconut source)
    """
    dropAround :: (Char -> Bool) -> Text -> Text
    """  #481 (line in Coconut source)
    return _coconut_tail_call_of((dropWhileEnd))(pred,  #482 (line in Coconut source)
        (dropWhile)(pred, t))  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropAround)  #478 (line in Coconut source)


@_coconut_tco  #489 (line in Coconut source)
def strip(t: str) -> str:  #489 (line in Coconut source)
    """
    strip :: Text -> Text
    -- removes leading and trailing whitespace
    """  #493 (line in Coconut source)
    return _coconut_tail_call_of(t.strip)()  #494 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strip)  #489 (line in Coconut source)


@_coconut_tco  #497 (line in Coconut source)
def stripStart(t: str) -> str:  #497 (line in Coconut source)
    """
    stripStart :: Text -> Text
    """  #500 (line in Coconut source)
    return _coconut_tail_call_of(t.lstrip)()  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripStart)  #497 (line in Coconut source)


@_coconut_tco  #504 (line in Coconut source)
def stripEnd(t: str) -> str:  #504 (line in Coconut source)
    """
    stripEnd :: Text -> Text
    """  #507 (line in Coconut source)
    return _coconut_tail_call_of(t.rstrip)()  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripEnd)  #504 (line in Coconut source)


def splitAt(n: int, t: str) -> (_coconut.typing.Tuple[str, str]):  #511 (line in Coconut source)
    """
    splitAt :: Int -> Text -> (Text, Text)
    """  #514 (line in Coconut source)
    return (take(n, t), drop(n, t))  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #511 (line in Coconut source)


def breakOn(needle: str, haystack: str) -> (_coconut.typing.Tuple[str, str]):  #518 (line in Coconut source)
    """
    breakOn :: Text -> Text -> (Text, Text)
    -- breakOn("::", "a::b::c") == ("a", "::b::c")
    """  #522 (line in Coconut source)
    _coconut_where_i_0 = haystack.find(_nonempty("breakOn", needle))  #524 (line in Coconut source)


    return (haystack, "") if _coconut_where_i_0 < 0 else (haystack[:_coconut_where_i_0], haystack[_coconut_where_i_0:])  #523 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakOn)  #518 (line in Coconut source)


def breakOnEnd(needle: str, haystack: str) -> (_coconut.typing.Tuple[str, str]):  #527 (line in Coconut source)
    """
    breakOnEnd :: Text -> Text -> (Text, Text)
    -- breakOnEnd("::", "a::b::c") == ("a::b::", "c")
    """  #531 (line in Coconut source)
    _coconut_where_i_1 = haystack.rfind(_nonempty("breakOnEnd", needle))  #537 (line in Coconut source)


    return (  #532 (line in Coconut source)
        ("", haystack)  #533 (line in Coconut source)
        if _coconut_where_i_1 < 0  #534 (line in Coconut source)
        else (haystack[:_coconut_where_i_1 + len(needle)], haystack[_coconut_where_i_1 + len(needle):]))  #535 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakOnEnd)  #527 (line in Coconut source)


def breakOnAll(needle: str, haystack: str) -> T.List[(_coconut.typing.Tuple[str, str])]:  #540 (line in Coconut source)
    """
    breakOnAll :: Text -> Text -> [(Text, Text)]
    -- every way of splitting haystack at a (non-overlapping) needle:
    --  breakOnAll("::", "a::b::c") == [("a", "::b::c"), ("a::b", "::c")]
    """  #545 (line in Coconut source)
    return [  #546 (line in Coconut source)
        (haystack[:i], haystack[i:])  #547 (line in Coconut source)
        for i in _find_all(_nonempty("breakOnAll", needle), haystack)]  #548 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakOnAll)  #540 (line in Coconut source)


def _find_all(needle: str, haystack: str) -> _coconut.typing.Iterable[int]:  #552 (line in Coconut source)
    return ((takewhile)(_coconut_complex_partial(_coconut.operator.ge, {1: 0}, 2, ()),  #554 (line in Coconut source)
        iterate(lambda i: haystack.find(needle, i + len(needle)), haystack.find(needle))))  #553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find_all)  #552 (line in Coconut source)


@_coconut_tco  #558 (line in Coconut source)
def break_(pred: _coconut.typing.Callable[[str], bool], t: str) -> (_coconut.typing.Tuple[str, str]):  #558 (line in Coconut source)
    """
    break :: (Char -> Bool) -> Text -> (Text, Text)
    """  #561 (line in Coconut source)
    return _coconut_tail_call_of(span)(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), t)  #562 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(break_)  #558 (line in Coconut source)


@_coconut_tco  #565 (line in Coconut source)
def span(pred: _coconut.typing.Callable[[str], bool], t: str) -> (_coconut.typing.Tuple[str, str]):  #565 (line in Coconut source)
    """
    span :: (Char -> Bool) -> Text -> (Text, Text)
    """  #568 (line in Coconut source)
    return _coconut_tail_call_of(splitAt)(_prefix_length(pred, t), t)  #569 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #565 (line in Coconut source)


def groupBy(eq: _coconut.typing.Callable[[str, str], bool], t: str) -> T.List[str]:  #572 (line in Coconut source)
    """
    groupBy :: (Char -> Char -> Bool) -> Text -> [Text]
    -- each group runs while eq(first character of the group, c)
    """  #576 (line in Coconut source)
    return (  #577 (line in Coconut source)
        (list)(  #581 (line in Coconut source)
        (fmap)(lambda rest: rest[:_group_length(eq, rest)],  #580 (line in Coconut source)
        (takewhile)(bool,  #579 (line in Coconut source)
        iterate(lambda rest: rest[_group_length(eq, rest):], t)))))  #578 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #572 (line in Coconut source)


def _group_length(eq: _coconut.typing.Callable[[str, str], bool], t: str) -> int:  #585 (line in Coconut source)
    return 1 + _prefix_length(_coconut_partial(eq, t[0]), t[1:])  #586 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_group_length)  #585 (line in Coconut source)


@_coconut_tco  #589 (line in Coconut source)
def group(t: str) -> T.List[str]:  #589 (line in Coconut source)
    """
    group :: Text -> [Text]
    -- group("Mississippi") == ["M", "i", "ss", "i", "ss", "i", "pp", "i"]
    """  #593 (line in Coconut source)
    return _coconut_tail_call_of(groupBy)((_coconut.operator.eq), t)  #594 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group)  #589 (line in Coconut source)


def inits(t: str) -> T.List[str]:  #597 (line in Coconut source)
    """
    inits :: Text -> [Text]
    """  #600 (line in Coconut source)
    return [t[:i] for i in range(len(t) + 1)]  #601 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inits)  #597 (line in Coconut source)


def tails(t: str) -> T.List[str]:  #604 (line in Coconut source)
    """
    tails :: Text -> [Text]
    """  #607 (line in Coconut source)
    return [t[i:] for i in range(len(t) + 1)]  #608 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails)  #604 (line in Coconut source)


@_coconut_tco  #611 (line in Coconut source)
def splitOn(sep: str, t: str) -> T.List[str]:  #611 (line in Coconut source)
    """
    splitOn :: Text -> Text -> [Text]
    -- splitOn(",", "a,b,,c") == ["a", "b", "", "c"]; the separator
    --  can't be empty
    """  #616 (line in Coconut source)
    return _coconut_tail_call_of(t.split)(_nonempty("splitOn", sep))  #617 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitOn)  #611 (line in Coconut source)


def split(pred: _coconut.typing.Callable[[str], bool], t: str) -> T.List[str]:  #620 (line in Coconut source)
    """
    split :: (Char -> Bool) -> Text -> [Text]
    -- splits at every character satisfying pred:
    --  split((=="a"), "aabbaca") == ["", "", "bb", "c", ""]
    """  #625 (line in Coconut source)
    _coconut_where_cuts_0 = [i for i, c in enumerate(t) if pred(c)]  #631 (line in Coconut source)


    return [  #626 (line in Coconut source)
        t[start:stop]  #627 (line in Coconut source)
        for start,  #628 (line in Coconut source)
        stop in _builtins.zip(_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: (0,), lambda: (i + 1 for i in _coconut_where_cuts_0)))), _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_where_cuts_0), lambda: (len(t),)))))]  #629 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #620 (line in Coconut source)


def chunksOf(k: int, t: str) -> T.List[str]:  #634 (line in Coconut source)
    """
    chunksOf :: Int -> Text -> [Text]
    -- chunksOf(3, "foobarba") == ["foo", "bar", "ba"]; [] if k <= 0
    """  #638 (line in Coconut source)
    return [t[i:i + k] for i in range(0, len(t), k)] if k > 0 else []  #639 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunksOf)  #634 (line in Coconut source)


@_coconut_tco  #642 (line in Coconut source)
def lines(t: str) -> T.List[str]:  #642 (line in Coconut source)
    """
    lines :: Text -> [Text]
    -- splits at newlines (only "\\n", as in Haskell)
    """  #646 (line in Coconut source)
    if t.endswith("\n"):  #647 (line in Coconut source)
        return t.split("\n")[:-1]  #647 (line in Coconut source)
    if t:  #647 (line in Coconut source)
        return _coconut_tail_call_of(t.split)("\n")  #647 (line in Coconut source)
    return []  #647 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lines)  #642 (line in Coconut source)


@_coconut_tco  #650 (line in Coconut source)
def words(t: str) -> T.List[str]:  #650 (line in Coconut source)
    """
    words :: Text -> [Text]
    """  #653 (line in Coconut source)
    return _coconut_tail_call_of(t.split)()  #654 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(words)  #650 (line in Coconut source)


def unlines(ts: _coconut.typing.Iterable[str]) -> str:  #657 (line in Coconut source)
    """
    unlines :: [Text] -> Text
    """  #660 (line in Coconut source)
    return "".join([line + "\n" for line in ts])  #661 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unlines)  #657 (line in Coconut source)


def unwords(ts: _coconut.typing.Iterable[str]) -> str:  #664 (line in Coconut source)
    """
    unwords :: [Text] -> Text
    """  #667 (line in Coconut source)
    return " ".join(ts)  #668 (line in Coconut source)


# Predicates and views:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unwords)  #664 (line in Coconut source)


@_coconut_tco  #674 (line in Coconut source)
def isPrefixOf(a: str, b: str) -> bool:  #674 (line in Coconut source)
    """
    isPrefixOf :: Text -> Text -> Bool
    """  #677 (line in Coconut source)
    return _coconut_tail_call_of(b.startswith)(a)  #678 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPrefixOf)  #674 (line in Coconut source)


@_coconut_tco  #681 (line in Coconut source)
def isSuffixOf(a: str, b: str) -> bool:  #681 (line in Coconut source)
    """
    isSuffixOf :: Text -> Text -> Bool
    """  #684 (line in Coconut source)
    return _coconut_tail_call_of(b.endswith)(a)  #685 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSuffixOf)  #681 (line in Coconut source)


def isInfixOf(a: str, b: str) -> bool:  #688 (line in Coconut source)
    """
    isInfixOf :: Text -> Text -> Bool
    """  #691 (line in Coconut source)
    return a in b  #692 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isInfixOf)  #688 (line in Coconut source)


@_coconut_tco  #695 (line in Coconut source)
def stripPrefix(prefix: str, t: str) -> Maybe[str]:  #695 (line in Coconut source)
    """
    stripPrefix :: Text -> Text -> Maybe Text
    """  #698 (line in Coconut source)
    if t.startswith(prefix):  #699 (line in Coconut source)
        return _coconut_tail_call_of(Just)(t[len(prefix):])  #699 (line in Coconut source)
    return nothing  #699 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripPrefix)  #695 (line in Coconut source)


@_coconut_tco  #702 (line in Coconut source)
def stripSuffix(suffix: str, t: str) -> Maybe[str]:  #702 (line in Coconut source)
    """
    stripSuffix :: Text -> Text -> Maybe Text
    """  #705 (line in Coconut source)
    if t.endswith(suffix):  #706 (line in Coconut source)
        return _coconut_tail_call_of(Just)(t[:len(t) - len(suffix)])  #706 (line in Coconut source)
    return nothing  #706 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripSuffix)  #702 (line in Coconut source)


@_coconut_tco  #709 (line in Coconut source)
def commonPrefixes(a: str, b: str) -> Maybe[(_coconut.typing.Tuple[str, str, str])]:  #709 (line in Coconut source)
    """
    commonPrefixes :: Text -> Text -> Maybe (Text, Text, Text)
    -- commonPrefixes("foobar", "fooquux") == Just(("foo", "bar", "quux")),
    --  and Nothing if a and b have no common prefix
    """  #714 (line in Coconut source)
    _coconut_where_n_0 = _prefix_length(lambda i: a[i] == b[i], range(min(len(a), len(b))))  #716 (line in Coconut source)


    # Searching:


    if _coconut_where_n_0:  #715 (line in Coconut source)
        return _coconut_tail_call_of(Just)((a[:_coconut_where_n_0], a[_coconut_where_n_0:], b[_coconut_where_n_0:]))  #715 (line in Coconut source)
    return nothing  #715 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(commonPrefixes)  #709 (line in Coconut source)


def filter(pred: _coconut.typing.Callable[[str], bool], t: str) -> str:  #722 (line in Coconut source)
    """
    filter :: (Char -> Bool) -> Text -> Text
    """  #725 (line in Coconut source)
    return "".join([c for c in t if pred(c)])  #726 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #722 (line in Coconut source)


@_coconut_tco  #729 (line in Coconut source)
def find(pred: _coconut.typing.Callable[[str], bool], t: str) -> Maybe[str]:  #729 (line in Coconut source)
    """
    find :: (Char -> Bool) -> Text -> Maybe Char
    """  #732 (line in Coconut source)
    _coconut_where_i_2 = _prefix_length(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), t)  #734 (line in Coconut source)


    if _coconut_where_i_2 < len(t):  #733 (line in Coconut source)
        return _coconut_tail_call_of(Just)(t[_coconut_where_i_2])  #733 (line in Coconut source)
    return nothing  #733 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #729 (line in Coconut source)


def elem(c: str, t: str) -> bool:  #737 (line in Coconut source)
    """
    elem :: Char -> Text -> Bool
    """  #740 (line in Coconut source)
    return c in t  #741 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #737 (line in Coconut source)


def partition(pred: _coconut.typing.Callable[[str], bool], t: str) -> (_coconut.typing.Tuple[str, str]):  #744 (line in Coconut source)
    """
    partition :: (Char -> Bool) -> Text -> (Text, Text)
    """  #747 (line in Coconut source)
    return ("".join([_coconut_comp_c for _coconut_comp_c in t if pred(_coconut_comp_c)]), "".join([_coconut_comp_c for _coconut_comp_c in t if not pred(_coconut_comp_c)]))  #748 (line in Coconut source)


# Indexing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #744 (line in Coconut source)


@_coconut_tco  #754 (line in Coconut source)
def index(t: str, n: int) -> str:  #754 (line in Coconut source)
    """
    index :: Text -> Int -> Char
    """  #757 (line in Coconut source)
    if 0 <= n < len(t):  #758 (line in Coconut source)
        return t[n]  #758 (line in Coconut source)
    return _coconut_tail_call_of(error)("Data.Text.index: index out of bounds")  #758 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #754 (line in Coconut source)


@_coconut_tco  #761 (line in Coconut source)
def findIndex(pred: _coconut.typing.Callable[[str], bool], t: str) -> Maybe[int]:  #761 (line in Coconut source)
    """
    findIndex :: (Char -> Bool) -> Text -> Maybe Int
    """  #764 (line in Coconut source)
    _coconut_where_i_3 = _prefix_length(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), t)  #766 (line in Coconut source)


    if _coconut_where_i_3 < len(t):  #765 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_i_3)  #765 (line in Coconut source)
    return nothing  #765 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #761 (line in Coconut source)


@_coconut_tco  #769 (line in Coconut source)
def count(needle: str, haystack: str) -> int:  #769 (line in Coconut source)
    """
    count :: Text -> Text -> Int
    -- the number of non-overlapping occurrences of needle in haystack
    """  #773 (line in Coconut source)
    return _coconut_tail_call_of(haystack.count)(_nonempty("count", needle))  #774 (line in Coconut source)


# Zipping:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #769 (line in Coconut source)


def zip(a: str, b: str) -> T.List[(_coconut.typing.Tuple[str, str])]:  #780 (line in Coconut source)
    """
    zip :: Text -> Text -> [(Char, Char)]
    """  #783 (line in Coconut source)
    return (list)(_builtins.zip(a, b))  #784 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip)  #780 (line in Coconut source)


def zipWith(func: _coconut.typing.Callable[[str, str], str], a: str, b: str) -> str:  #787 (line in Coconut source)
    """
    zipWith :: (Char -> Char -> Char) -> Text -> Text -> Text
    """  #790 (line in Coconut source)
    return "".join([func(x, y) for x, y in _builtins.zip(a, b)])  #791 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #787 (line in Coconut source)


def copy(t: str) -> str:  #794 (line in Coconut source)
    """
    copy :: Text -> Text
    -- the identity (strs are immutable)
    """  #798 (line in Coconut source)
    return t  #799 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copy)  #794 (line in Coconut source)


fromString = pack  #802 (line in Coconut source)
foldl1_ = foldl1  # foldl1' (evaluation is already strict)  #803 (line in Coconut source)
foldr_ = foldr  # foldr'  #804 (line in Coconut source)


@_coconut_tco  #807 (line in Coconut source)
def foldlM_(func: _coconut.typing.Callable[[T.Any, str], T.Any], z: T.Any, t: str) -> T.Any:  #807 (line in Coconut source)
    """
    foldlM' :: Monad m => (a -> Char -> m a) -> a -> Text -> m a
    """  #810 (line in Coconut source)
    return _coconut_tail_call_of(foldlM)(func, z, t)  #811 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlM_)  #807 (line in Coconut source)


@_coconut_tco  #814 (line in Coconut source)
def _spanM(pred: _coconut.typing.Callable[[str], T.Any], cs: str, n: int) -> T.Any:  #814 (line in Coconut source)
    """How many of the characters in cs, from the nth on, satisfy pred before one doesn't (plus n)."""  #815 (line in Coconut source)
    if n < len(cs):  #818 (line in Coconut source)
        return _coconut_tail_call_of((_bind))(pred(cs[n]), (lambda ok: _spanM(pred, cs, n + 1) if ok else _pure(n)))  #817 (line in Coconut source)
    return _coconut_tail_call_of(_pure)(n)  #818 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_spanM)  #814 (line in Coconut source)


@_coconut_tco  #823 (line in Coconut source)
def spanM(pred: _coconut.typing.Callable[[str], T.Any], t: str) -> T.Any:  #823 (line in Coconut source)
    """
    spanM :: Monad m => (Char -> m Bool) -> Text -> m (Text, Text)
    -- span, with a predicate that has effects
    """  #827 (line in Coconut source)
    return _coconut_tail_call_of(_fmap)(_coconut_complex_partial(splitAt, {1: t}, 2, ()), _spanM(pred, t, 0))  #828 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanM)  #823 (line in Coconut source)


@_coconut_tco  #831 (line in Coconut source)
def spanEndM(pred: _coconut.typing.Callable[[str], T.Any], t: str) -> T.Any:  #831 (line in Coconut source)
    """
    spanEndM :: Monad m => (Char -> m Bool) -> Text -> m (Text, Text)
    -- the longest suffix whose characters (from the last one back) satisfy
    --  pred, and what comes before it
    """  #836 (line in Coconut source)
    return _coconut_tail_call_of(_fmap)(lambda n: splitAt(len(t) - n, t), _spanM(pred, t[::-1], 0))  #837 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanEndM)  #831 (line in Coconut source)


@_coconut_tco  #840 (line in Coconut source)
def _nonEmpty(ts: T.List[str]) -> NonEmpty[str]:  #840 (line in Coconut source)
    return _coconut_tail_call_of(NonEmpty)(ts[0], ts[1:])  #840 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonEmpty)  #840 (line in Coconut source)


@_coconut_tco  #843 (line in Coconut source)
def initsNE(t: str) -> NonEmpty[str]:  #843 (line in Coconut source)
    """
    initsNE :: Text -> NonEmpty Text
    """  #846 (line in Coconut source)
    return _coconut_tail_call_of(_nonEmpty)(inits(t))  #847 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initsNE)  #843 (line in Coconut source)


@_coconut_tco  #850 (line in Coconut source)
def tailsNE(t: str) -> NonEmpty[str]:  #850 (line in Coconut source)
    """
    tailsNE :: Text -> NonEmpty Text
    """  #853 (line in Coconut source)
    return _coconut_tail_call_of(_nonEmpty)(tails(t))  #854 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tailsNE)  #850 (line in Coconut source)


@_coconut_tco  #857 (line in Coconut source)
def splitOnNE(sep: str, t: str) -> NonEmpty[str]:  #857 (line in Coconut source)
    """
    splitOnNE :: Text -> Text -> NonEmpty Text
    """  #860 (line in Coconut source)
    return _coconut_tail_call_of(_nonEmpty)(splitOn(sep, t))  #861 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitOnNE)  #857 (line in Coconut source)


@_coconut_tco  #864 (line in Coconut source)
def splitNE(pred: _coconut.typing.Callable[[str], bool], t: str) -> NonEmpty[str]:  #864 (line in Coconut source)
    """
    splitNE :: (Char -> Bool) -> Text -> NonEmpty Text
    """  #867 (line in Coconut source)
    return _coconut_tail_call_of(_nonEmpty)(split(pred, t))  #868 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitNE)  #864 (line in Coconut source)


def measureOff(n: int, t: str) -> int:  #871 (line in Coconut source)
    """
    measureOff :: Int -> Text -> Int
    -- the size in UTF-8 of t's first n characters, or, if it has fewer,
    --  minus how many it has
    """  #876 (line in Coconut source)
    return len(t[:n].encode("utf-8")) if n <= len(t) else -len(t)  #877 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(measureOff)  #871 (line in Coconut source)


__all__ = [  #880 (line in Coconut source)
    "Text",  #881 (line in Coconut source)
    "pack",  #882 (line in Coconut source)
    "unpack",  #883 (line in Coconut source)
    "singleton",  #884 (line in Coconut source)
    "empty",  #885 (line in Coconut source)
    "cons",  #886 (line in Coconut source)
    "snoc",  #887 (line in Coconut source)
    "append",  #888 (line in Coconut source)
    "uncons",  #889 (line in Coconut source)
    "unsnoc",  #890 (line in Coconut source)
    "head",  #891 (line in Coconut source)
    "last",  #892 (line in Coconut source)
    "tail",  #893 (line in Coconut source)
    "init",  #894 (line in Coconut source)
    "null",  #895 (line in Coconut source)
    "length",  #896 (line in Coconut source)
    "compareLength",  #897 (line in Coconut source)
    "map",  #898 (line in Coconut source)
    "intercalate",  #899 (line in Coconut source)
    "intersperse",  #900 (line in Coconut source)
    "transpose",  #901 (line in Coconut source)
    "reverse",  #902 (line in Coconut source)
    "replace",  #903 (line in Coconut source)
    "toCaseFold",  #904 (line in Coconut source)
    "toLower",  #905 (line in Coconut source)
    "toUpper",  #906 (line in Coconut source)
    "toTitle",  #907 (line in Coconut source)
    "justifyLeft",  #908 (line in Coconut source)
    "justifyRight",  #909 (line in Coconut source)
    "center",  #910 (line in Coconut source)
    "foldl",  #911 (line in Coconut source)
    "foldl_",  #912 (line in Coconut source)
    "foldl1",  #913 (line in Coconut source)
    "foldr",  #914 (line in Coconut source)
    "foldr1",  #915 (line in Coconut source)
    "concat",  #916 (line in Coconut source)
    "concatMap",  #917 (line in Coconut source)
    "any",  #918 (line in Coconut source)
    "all",  #919 (line in Coconut source)
    "maximum",  #920 (line in Coconut source)
    "minimum",  #921 (line in Coconut source)
    "isAscii",  #922 (line in Coconut source)
    "scanl",  #923 (line in Coconut source)
    "scanl1",  #924 (line in Coconut source)
    "scanr",  #925 (line in Coconut source)
    "scanr1",  #926 (line in Coconut source)
    "mapAccumL",  #927 (line in Coconut source)
    "mapAccumR",  #928 (line in Coconut source)
    "replicate",  #929 (line in Coconut source)
    "unfoldr",  #930 (line in Coconut source)
    "unfoldrN",  #931 (line in Coconut source)
    "take",  #932 (line in Coconut source)
    "takeEnd",  #933 (line in Coconut source)
    "drop",  #934 (line in Coconut source)
    "dropEnd",  #935 (line in Coconut source)
    "takeWhile",  #936 (line in Coconut source)
    "takeWhileEnd",  #937 (line in Coconut source)
    "dropWhile",  #938 (line in Coconut source)
    "dropWhileEnd",  #939 (line in Coconut source)
    "dropAround",  #940 (line in Coconut source)
    "strip",  #941 (line in Coconut source)
    "stripStart",  #942 (line in Coconut source)
    "stripEnd",  #943 (line in Coconut source)
    "splitAt",  #944 (line in Coconut source)
    "breakOn",  #945 (line in Coconut source)
    "breakOnEnd",  #946 (line in Coconut source)
    "breakOnAll",  #947 (line in Coconut source)
    "break_",  #948 (line in Coconut source)
    "span",  #949 (line in Coconut source)
    "groupBy",  #950 (line in Coconut source)
    "group",  #951 (line in Coconut source)
    "inits",  #952 (line in Coconut source)
    "tails",  #953 (line in Coconut source)
    "splitOn",  #954 (line in Coconut source)
    "split",  #955 (line in Coconut source)
    "chunksOf",  #956 (line in Coconut source)
    "lines",  #957 (line in Coconut source)
    "words",  #958 (line in Coconut source)
    "unlines",  #959 (line in Coconut source)
    "unwords",  #960 (line in Coconut source)
    "isPrefixOf",  #961 (line in Coconut source)
    "isSuffixOf",  #962 (line in Coconut source)
    "isInfixOf",  #963 (line in Coconut source)
    "stripPrefix",  #964 (line in Coconut source)
    "stripSuffix",  #965 (line in Coconut source)
    "commonPrefixes",  #966 (line in Coconut source)
    "filter",  #967 (line in Coconut source)
    "find",  #968 (line in Coconut source)
    "elem",  #969 (line in Coconut source)
    "partition",  #970 (line in Coconut source)
    "index",  #971 (line in Coconut source)
    "findIndex",  #972 (line in Coconut source)
    "count",  #973 (line in Coconut source)
    "zip",  #974 (line in Coconut source)
    "zipWith",  #975 (line in Coconut source)
    "copy",  #976 (line in Coconut source)
    "StrictText",  #977 (line in Coconut source)
    "LazyText",  #978 (line in Coconut source)
    "show",  #979 (line in Coconut source)
    "fromString",  #980 (line in Coconut source)
    "foldl1_",  #981 (line in Coconut source)
    "foldr_",  #982 (line in Coconut source)
    "foldlM_",  #983 (line in Coconut source)
    "spanM",  #984 (line in Coconut source)
    "spanEndM",  #985 (line in Coconut source)
    "initsNE",  #986 (line in Coconut source)
    "tailsNE",  #987 (line in Coconut source)
    "splitOnNE",  #988 (line in Coconut source)
    "splitNE",  #989 (line in Coconut source)
    "measureOff"]  #990 (line in Coconut source)
