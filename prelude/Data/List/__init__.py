#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2e399419

# Compiled with Coconut version 3.3.1-post_dev3
# This file was compiled from __init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
import Data.List

Operations on lists. These accept any iterable, and, following Coconut's
conventions, return lazy iterators where Haskell's laziness matters (so that
they work on infinite lists), keep sequences as sequences where they can
(e.g. take(2, [1, 2, 3]) == [1, 2]), and otherwise return lists, except that
functions that rebuild a String from a String return a str.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev3', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
_coconut_pop_path = False
if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
    if _coconut_cached__coconut__ is not None:
        _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_cached__coconut__
        del _coconut_sys.modules['__coconut__']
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_reiterable, _coconut_self_match_types, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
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
import builtins as _builtins  #12 (line in Coconut source)
from functools import cmp_to_key as _cmp_to_key  #13 (line in Coconut source)
from itertools import zip_longest as _zip_longest  #14 (line in Coconut source)
from itertools import repeat as _repeat  #14 (line in Coconut source)


from prelude.base.types import Ordering  #20 (line in Coconut source)
from prelude.base.types import lt  #20 (line in Coconut source)
from prelude.base.types import gt  #20 (line in Coconut source)
from prelude.base.types import compare  #20 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import nothing  #20 (line in Coconut source)
from prelude.base.types import maybe  #20 (line in Coconut source)
from prelude.base.foldable import toList  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.base.foldable import foldl  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.base.foldable import foldr  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.base.foldable import foldl1  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.base.foldable import foldr1  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.base.foldable import foldl_  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.base.foldable import null  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.base.foldable import length  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.base.foldable import elem  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.base.foldable import notElem  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.base.foldable import sum  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.base.foldable import product  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.base.foldable import maximum  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.base.foldable import minimum  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.base.foldable import maximumBy  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.base.foldable import minimumBy  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.base.foldable import and_  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.base.foldable import or_  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.base.foldable import any  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.base.foldable import all  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.base.foldable import concat  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.base.foldable import concatMap  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.base.foldable import find  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.base.foldable import mapAccumL  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.base.foldable import mapAccumR  # NOQA (re-exported)  #30 (line in Coconut source)


# Python built-ins, before we shadow them
_builtin_map: T.Any = map  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)
_builtin_filter: T.Any = filter  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)
_builtin_zip: T.Any = zip  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #62 (line in Coconut source)
_builtin_iterate: T.Any = iterate  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)
_builtin_cycle: T.Any = cycle  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)


def _like(xs: T.Any, items: T.Iterable[T.Any]) -> T.Any:  #67 (line in Coconut source)
    """A str if xs is a str, otherwise a list."""  #68 (line in Coconut source)
    return "".join(items) if (isinstance)(xs, str) else list(items)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_like)  #71 (line in Coconut source)

def _ordering_to_int(o: Ordering) -> int:  #72 (line in Coconut source)
    return -1 if o == lt else 1 if o == gt else 0  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ordering_to_int)  #75 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #76 (line in Coconut source)

@_coconut_tco  #76 (line in Coconut source)
def _key_of(cmp: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], Ordering]) -> T.Callable[[_coconut_typevar_A_0,], T.Any]:  #76 (line in Coconut source)
    return _coconut_tail_call(_cmp_to_key, lambda x, y: _ordering_to_int(cmp(x, y)))  # type: ignore  #77 (line in Coconut source)


# Basic functions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key_of)  #82 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #83 (line in Coconut source)

@_coconut_tco  #83 (line in Coconut source)
def cons(x: _coconut_typevar_A_1, xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> _coconut.typing.Iterable[_coconut_typevar_A_1]:  #83 (line in Coconut source)
    """
    cons :: a -> [a] -> [a]
    cons = (:)
    """  #87 (line in Coconut source)
    return _coconut_tail_call(_coconut_flatten, _coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (x,), _coconut_eager_thunk(lambda: xs))))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #90 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #91 (line in Coconut source)

def chain(xs: _coconut.typing.Iterable[_coconut_typevar_A_2], ys: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> _coconut.typing.Iterable[_coconut_typevar_A_2]:  #91 (line in Coconut source)
    """
    chain :: [a] -> [a] -> [a]
    chain = (++)
    -- the result is a lazy iterator, unless both are strs
    """  #96 (line in Coconut source)
    return xs + ys if (isinstance)(xs, str) and (isinstance)(ys, str) else _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: xs), _coconut_eager_thunk(lambda: ys))))  # type: ignore  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chain)  #99 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #100 (line in Coconut source)

@_coconut_tco  #100 (line in Coconut source)
def head(xs: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> _coconut_typevar_A_3:  #100 (line in Coconut source)
    """
    head :: [a] -> a
    """  #103 (line in Coconut source)
    return _coconut_tail_call(_coconut_iter_getitem, xs, 0)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #106 (line in Coconut source)

_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #107 (line in Coconut source)
def last(xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> _coconut_typevar_A_4:  #107 (line in Coconut source)
    """
    last :: [a] -> a
    """  #110 (line in Coconut source)
    return _coconut_tail_call(_coconut_iter_getitem, xs, -1)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #113 (line in Coconut source)

_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #114 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def tail(xs: _coconut.typing.Iterable[_coconut_typevar_A_5]) -> _coconut.typing.Iterable[_coconut_typevar_A_5]:  #114 (line in Coconut source)
    """
    tail :: [a] -> [a]
    """  #117 (line in Coconut source)
    return _coconut_tail_call(_coconut_iter_getitem, xs, _coconut.slice(1, None))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tail)  #120 (line in Coconut source)

_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #121 (line in Coconut source)

@_coconut_tco  #121 (line in Coconut source)
def init(xs: _coconut.typing.Iterable[_coconut_typevar_A_6]) -> _coconut.typing.Iterable[_coconut_typevar_A_6]:  #121 (line in Coconut source)
    """
    init :: [a] -> [a]
    """  #124 (line in Coconut source)
    return _coconut_tail_call(_coconut_iter_getitem, xs, _coconut.slice(None, -1))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(init)  #127 (line in Coconut source)

_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #128 (line in Coconut source)

@_coconut_tco  #128 (line in Coconut source)
def uncons(xs: _coconut.typing.Iterable[_coconut_typevar_A_7]) -> Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut.typing.Iterable[_coconut_typevar_A_7]])]:  #128 (line in Coconut source)
    """
    uncons :: [a] -> Maybe (a, [a])
    """  #131 (line in Coconut source)
    _coconut_match_to_0 = xs  #132 (line in Coconut source)
    _coconut_match_check_0 = False  #132 (line in Coconut source)
    _coconut_match_set_name_x = _coconut_sentinel  #132 (line in Coconut source)
    _coconut_match_set_name_rest = _coconut_sentinel  #132 (line in Coconut source)
    if TYPE_CHECKING:  #132 (line in Coconut source)
        x = _coconut_sentinel  #132 (line in Coconut source)
        rest = _coconut_sentinel  #132 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Iterable):  #132 (line in Coconut source)
        _coconut_match_temp_0 = _coconut.iter(_coconut_match_to_0)  #132 (line in Coconut source)
        _coconut_match_temp_1 = _coconut.tuple(_coconut_iter_getitem(_coconut_match_temp_0, _coconut.slice(None, 1)))  #132 (line in Coconut source)
        if _coconut.len(_coconut_match_temp_1) == 1:  #132 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_1[0]  #132 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_0  #132 (line in Coconut source)
            _coconut_match_check_0 = True  #132 (line in Coconut source)
    if _coconut_match_check_0:  #132 (line in Coconut source)
        if _coconut_match_set_name_x is not _coconut_sentinel:  #132 (line in Coconut source)
            x = _coconut_match_set_name_x  #132 (line in Coconut source)
        if _coconut_match_set_name_rest is not _coconut_sentinel:  #132 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #132 (line in Coconut source)
    if _coconut_match_check_0:  #132 (line in Coconut source)
        return _coconut_tail_call(Just, (x, rest))  #133 (line in Coconut source)
    else:  #134 (line in Coconut source)
        return nothing  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncons)  #137 (line in Coconut source)

_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #138 (line in Coconut source)

def unsnoc(xs: _coconut.typing.Iterable[_coconut_typevar_A_8]) -> Maybe[(_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_8], _coconut_typevar_A_8])]:  #138 (line in Coconut source)
    """
    unsnoc :: [a] -> Maybe ([a], a)
    """  #141 (line in Coconut source)
    items = list(xs)  #142 (line in Coconut source)
    return Just((items[:-1], items[-1])) if items else nothing  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsnoc)  #145 (line in Coconut source)

_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #146 (line in Coconut source)

def singleton(x: _coconut_typevar_A_9) -> _coconut.typing.Sequence[_coconut_typevar_A_9]:  #146 (line in Coconut source)
    """
    singleton :: a -> [a]
    """  #149 (line in Coconut source)
    return [x,]  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #152 (line in Coconut source)

_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #153 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #153 (line in Coconut source)

@_coconut_tco  #153 (line in Coconut source)
def map(func: _coconut.typing.Callable[[_coconut_typevar_A_10], _coconut_typevar_B_0], xs: _coconut.typing.Iterable[_coconut_typevar_A_10]) -> _coconut.typing.Iterable[_coconut_typevar_B_0]:  #153 (line in Coconut source)
    """
    map :: (a -> b) -> [a] -> [b]
    -- the result is a lazy Coconut map, which supports len and indexing
    --  whenever xs does
    """  #158 (line in Coconut source)
    return _coconut_tail_call(_builtin_map, func, xs)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #161 (line in Coconut source)

_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #162 (line in Coconut source)

@_coconut_tco  #162 (line in Coconut source)
def reverse(xs: _coconut.typing.Iterable[_coconut_typevar_A_11]) -> _coconut.typing.Iterable[_coconut_typevar_A_11]:  #162 (line in Coconut source)
    """
    reverse :: [a] -> [a]
    """  #165 (line in Coconut source)
    return _coconut_tail_call(_like, xs, reversed(list(xs)))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverse)  #168 (line in Coconut source)

_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #169 (line in Coconut source)

@_coconut_tco  #169 (line in Coconut source)
def at(xs: _coconut.typing.Iterable[_coconut_typevar_A_12], n: int) -> _coconut_typevar_A_12:  #169 (line in Coconut source)
    """
    at :: [a] -> Int -> a
    at = (!!)
    """  #173 (line in Coconut source)
    if n < 0:  #174 (line in Coconut source)
        raise IndexError("Prelude.!!: negative index")  #175 (line in Coconut source)
    return _coconut_tail_call(_coconut_iter_getitem, xs, n)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(at)  #178 (line in Coconut source)

_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #179 (line in Coconut source)

@_coconut_tco  #179 (line in Coconut source)
def atMaybe(xs: _coconut.typing.Iterable[_coconut_typevar_A_13], n: int) -> Maybe[_coconut_typevar_A_13]:  #179 (line in Coconut source)
    """
    atMaybe :: [a] -> Int -> Maybe a
    atMaybe = (!?)
    """  #183 (line in Coconut source)
    if n < 0:  #184 (line in Coconut source)
        return nothing  #185 (line in Coconut source)
    return _coconut_tail_call((_coconut_complex_partial(next, {1: nothing}, 2, ())), (map)(Just, _coconut_iter_getitem(xs, _coconut.slice(n, n + 1))))  # type: ignore  #186 (line in Coconut source)


# List transformations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atMaybe)  #191 (line in Coconut source)

_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #192 (line in Coconut source)

def intersperse(sep: _coconut_typevar_A_14, xs: _coconut.typing.Iterable[_coconut_typevar_A_14]) -> _coconut.typing.Iterable[_coconut_typevar_A_14]:  #192 (line in Coconut source)
    """
    intersperse :: a -> [a] -> [a]
    """  #195 (line in Coconut source)
    _coconut_where_items_0 = (_coconut_iter_getitem(((flatten)((map)(lambda x: (sep, x), xs))), (_coconut.slice(1, None))))  #197 (line in Coconut source)


    return _like(xs, _coconut_where_items_0) if (isinstance)(xs, str) else _coconut_where_items_0  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperse)  #195 (line in Coconut source)

_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #196 (line in Coconut source)

@_coconut_tco  #196 (line in Coconut source)
def intercalate(sep: _coconut.typing.Iterable[_coconut_typevar_A_15], xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_15]]) -> _coconut.typing.Iterable[_coconut_typevar_A_15]:  #205 (line in Coconut source)
    """
    intercalate :: [a] -> [[a]] -> [a]
    -- the result is a str if sep is a str
    """  #209 (line in Coconut source)
    if (isinstance)(sep, str):  #210 (line in Coconut source)
        return _coconut_tail_call(sep.join, xss)  # type: ignore  #211 (line in Coconut source)
    return _coconut_tail_call((flatten), _coconut_iter_getitem(((flatten)((map)(lambda xs: (sep, xs), xss))), (_coconut.slice(1, None))))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intercalate)  #220 (line in Coconut source)

_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #221 (line in Coconut source)

@_coconut_tco  #221 (line in Coconut source)
def transpose(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_16]]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_16]]:  #221 (line in Coconut source)
    """
    transpose :: [[a]] -> [[a]]
    -- rows may have different lengths, as in Haskell
    """  #225 (line in Coconut source)
    return _coconut_tail_call((list), (map)(lambda row: [x for x in row if x is not _missing], _zip_longest(*xss, fillvalue=_missing)))  # type: ignore  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transpose)  #228 (line in Coconut source)

_missing = object()  #229 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #232 (line in Coconut source)

def subsequences(xs: _coconut.typing.Iterable[_coconut_typevar_A_17]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_17]]:  #232 (line in Coconut source)
    """
    subsequences :: [a] -> [[a]]
    -- in the same order as Haskell's
    """  #236 (line in Coconut source)
    return [[],] + _nonEmptySubsequences(list(xs))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subsequences)  #239 (line in Coconut source)

def _nonEmptySubsequences(xs: T.List[T.Any]) -> T.List[T.Any]:  #240 (line in Coconut source)
    if not xs:  #241 (line in Coconut source)
        return []  #242 (line in Coconut source)
    x, rest = xs[0], xs[1:]  #243 (line in Coconut source)
    return [[x,],] + [ys2 for ys in _nonEmptySubsequences(rest) for ys2 in (ys, [x,] + ys)]  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonEmptySubsequences)  #246 (line in Coconut source)

_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #247 (line in Coconut source)

def permutations(xs: _coconut.typing.Iterable[_coconut_typevar_A_18]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_18]]:  #247 (line in Coconut source)
    """
    permutations :: [a] -> [[a]]
    -- in the same order as Haskell's
    """  #251 (line in Coconut source)
    _coconut_where_items_1 = list(xs)  #253 (line in Coconut source)


    return [_coconut_where_items_1,] + _perms(_coconut_where_items_1, [])  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(permutations)  #251 (line in Coconut source)

@_coconut_tco  #252 (line in Coconut source)
def _perms(tts: T.List[T.Any], is_: T.List[T.Any]) -> T.List[T.List[T.Any]]:  #256 (line in Coconut source)
    if not tts:  #257 (line in Coconut source)
        return []  #258 (line in Coconut source)
    t, ts = tts[0], tts[1:]  #259 (line in Coconut source)

    def interleave_(f: T.Callable[[T.List[T.Any],], T.List[T.Any]], ys: T.List[T.Any], r: T.List[T.List[T.Any]]) -> (_coconut.typing.Tuple[T.List[T.Any], T.List[T.List[T.Any]]]):  #261 (line in Coconut source)
        if not ys:  #262 (line in Coconut source)
            return (ts, r)  #263 (line in Coconut source)
        y, ys_rest = ys[0], ys[1:]  #264 (line in Coconut source)
        us, zs = interleave_(_coconut_base_compose((_coconut_left_section(_coconut.operator.add, [y,])), (f, 0, False)), ys_rest, r)  #265 (line in Coconut source)
        return ([y,] + us, [f([t, y] + us),] + zs)  #266 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(interleave_, None, {"T": lambda: T, "_coconut": lambda: _coconut})  #267 (line in Coconut source)

    def interleave(xs_: T.List[T.Any], r: T.List[T.List[T.Any]]) -> T.List[T.List[T.Any]]:  #268 (line in Coconut source)
        return interleave_(ident, xs_, r)[1]  #269 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(interleave, None, {"T": lambda: T})  #270 (line in Coconut source)

    return _coconut_tail_call(foldr, interleave, _perms(ts, [t,] + is_), [list(is_),] + _perms(is_, []))  #271 (line in Coconut source)


# Reducing lists (folds):

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_perms)  #275 (line in Coconut source)

foldl1_ = foldl1  #276 (line in Coconut source)


# Building lists:


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #282 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #282 (line in Coconut source)

@_coconut_tco  #282 (line in Coconut source)
def scanl(func: _coconut.typing.Callable[[_coconut_typevar_B_1, _coconut_typevar_A_19], _coconut_typevar_B_1], init: _coconut_typevar_B_1, xs: _coconut.typing.Iterable[_coconut_typevar_A_19]) -> _coconut.typing.Iterable[_coconut_typevar_B_1]:  #282 (line in Coconut source)
    """
    scanl :: (b -> a -> b) -> b -> [a] -> [b]
    """  #285 (line in Coconut source)
    return _coconut_tail_call(scan, func, xs, init)  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl)  #288 (line in Coconut source)

scanl_ = scanl  #289 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #292 (line in Coconut source)

@_coconut_tco  #292 (line in Coconut source)
def scanl1(func: _coconut.typing.Callable[[_coconut_typevar_A_20, _coconut_typevar_A_20], _coconut_typevar_A_20], xs: _coconut.typing.Iterable[_coconut_typevar_A_20]) -> _coconut.typing.Iterable[_coconut_typevar_A_20]:  #292 (line in Coconut source)
    """
    scanl1 :: (a -> a -> a) -> [a] -> [a]
    """  #295 (line in Coconut source)
    return _coconut_tail_call(scan, func, xs)  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl1)  #298 (line in Coconut source)

_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #299 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #299 (line in Coconut source)

@_coconut_tco  #299 (line in Coconut source)
def scanr(func: _coconut.typing.Callable[[_coconut_typevar_A_21, _coconut_typevar_B_2], _coconut_typevar_B_2], init: _coconut_typevar_B_2, xs: _coconut.typing.Iterable[_coconut_typevar_A_21]) -> _coconut.typing.Sequence[_coconut_typevar_B_2]:  #299 (line in Coconut source)
    """
    scanr :: (a -> b -> b) -> b -> [a] -> [b]
    """  #302 (line in Coconut source)
    return _coconut_tail_call((list), (reversed)((list)(scan(lambda acc, x: func(x, acc), reversed(list(xs)), init))))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr)  #310 (line in Coconut source)

_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #311 (line in Coconut source)

@_coconut_tco  #311 (line in Coconut source)
def scanr1(func: _coconut.typing.Callable[[_coconut_typevar_A_22, _coconut_typevar_A_22], _coconut_typevar_A_22], xs: _coconut.typing.Iterable[_coconut_typevar_A_22]) -> _coconut.typing.Sequence[_coconut_typevar_A_22]:  #311 (line in Coconut source)
    """
    scanr1 :: (a -> a -> a) -> [a] -> [a]
    """  #314 (line in Coconut source)
    return _coconut_tail_call((list), (reversed)((list)(scan(lambda acc, x: func(x, acc), reversed(list(xs))))))  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr1)  #322 (line in Coconut source)

_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #323 (line in Coconut source)

@_coconut_tco  #323 (line in Coconut source)
def iterate(func: _coconut.typing.Callable[[_coconut_typevar_A_23], _coconut_typevar_A_23], x: _coconut_typevar_A_23) -> _coconut.typing.Iterable[_coconut_typevar_A_23]:  #323 (line in Coconut source)
    """
    iterate :: (a -> a) -> a -> [a]
    -- the result is Coconut's iterate, which is lazy and memoized
    """  #327 (line in Coconut source)
    return _coconut_tail_call(_builtin_iterate, func, x)  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterate)  #330 (line in Coconut source)

iterate_ = iterate  #331 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #334 (line in Coconut source)

@_coconut_tco  #334 (line in Coconut source)
def repeat(x: _coconut_typevar_A_24) -> _coconut.typing.Iterable[_coconut_typevar_A_24]:  #334 (line in Coconut source)
    """
    repeat :: a -> [a]
    """  #337 (line in Coconut source)
    return _coconut_tail_call(_repeat, x)  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeat)  #340 (line in Coconut source)

_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #341 (line in Coconut source)

def replicate(n: int, x: _coconut_typevar_A_25) -> _coconut.typing.Sequence[_coconut_typevar_A_25]:  #341 (line in Coconut source)
    """
    replicate :: Int -> a -> [a]
    """  #344 (line in Coconut source)
    return [x,] * max(n, 0)  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #347 (line in Coconut source)

_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #348 (line in Coconut source)

@_coconut_tco  #348 (line in Coconut source)
def cycle(xs: _coconut.typing.Iterable[_coconut_typevar_A_26]) -> _coconut.typing.Iterable[_coconut_typevar_A_26]:  #348 (line in Coconut source)
    """
    cycle :: [a] -> [a]
    """  #351 (line in Coconut source)
    items = reiterable(xs)  #352 (line in Coconut source)
    if null(items):  #353 (line in Coconut source)
        raise ValueError("Prelude.cycle: empty list")  #354 (line in Coconut source)
    return _coconut_tail_call(_builtin_cycle, items)  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cycle)  #357 (line in Coconut source)

_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #358 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #358 (line in Coconut source)

@_coconut_tco  #358 (line in Coconut source)
def unfoldr(func: _coconut.typing.Callable[[_coconut_typevar_B_3], Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_27, _coconut_typevar_B_3])]], seed: _coconut_typevar_B_3) -> _coconut.typing.Iterable[_coconut_typevar_A_27]:  #358 (line in Coconut source)
    """
    unfoldr :: (b -> Maybe (a, b)) -> b -> [a]
    """  #361 (line in Coconut source)
    return _coconut_tail_call(unfold, lambda b: maybe(None, ident, func(b)), seed)  #362 (line in Coconut source)


# Sublists:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #367 (line in Coconut source)

_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #368 (line in Coconut source)

@_coconut_tco  #368 (line in Coconut source)
def take(n: int, xs: _coconut.typing.Iterable[_coconut_typevar_A_28]) -> _coconut.typing.Iterable[_coconut_typevar_A_28]:  #368 (line in Coconut source)
    """
    take :: Int -> [a] -> [a]
    """  #371 (line in Coconut source)
    return _coconut_tail_call(_coconut_iter_getitem, xs, _coconut.slice(None, max(n, 0)))  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #374 (line in Coconut source)

_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #375 (line in Coconut source)

@_coconut_tco  #375 (line in Coconut source)
def drop(n: int, xs: _coconut.typing.Iterable[_coconut_typevar_A_29]) -> _coconut.typing.Iterable[_coconut_typevar_A_29]:  #375 (line in Coconut source)
    """
    drop :: Int -> [a] -> [a]
    """  #378 (line in Coconut source)
    return _coconut_tail_call(_coconut_iter_getitem, xs, _coconut.slice(max(n, 0), None))  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #381 (line in Coconut source)

_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #382 (line in Coconut source)

def splitAt(n: int, xs: _coconut.typing.Iterable[_coconut_typevar_A_30]) -> (_coconut.typing.Tuple[_coconut.typing.Iterable[_coconut_typevar_A_30], _coconut.typing.Iterable[_coconut_typevar_A_30]]):  #382 (line in Coconut source)
    """
    splitAt :: Int -> [a] -> ([a], [a])
    """  #385 (line in Coconut source)
    _coconut_where_items_2 = reiterable(xs)  #387 (line in Coconut source)


    return (take(n, _coconut_where_items_2), drop(n, _coconut_where_items_2))  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #385 (line in Coconut source)

_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #386 (line in Coconut source)

def takeWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_31], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_31]) -> _coconut.typing.Iterable[_coconut_typevar_A_31]:  #390 (line in Coconut source)
    """
    takeWhile :: (a -> Bool) -> [a] -> [a]
    """  #393 (line in Coconut source)
    _coconut_where_items_3 = takewhile(pred, xs)  #395 (line in Coconut source)


    return _like(xs, _coconut_where_items_3) if (isinstance)(xs, str) else _coconut_where_items_3  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #393 (line in Coconut source)

_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #394 (line in Coconut source)

def dropWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_32], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_32]) -> _coconut.typing.Iterable[_coconut_typevar_A_32]:  #398 (line in Coconut source)
    """
    dropWhile :: (a -> Bool) -> [a] -> [a]
    """  #401 (line in Coconut source)
    _coconut_where_items_4 = dropwhile(pred, xs)  #403 (line in Coconut source)


    return _like(xs, _coconut_where_items_4) if (isinstance)(xs, str) else _coconut_where_items_4  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #401 (line in Coconut source)

_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #402 (line in Coconut source)

@_coconut_tco  #402 (line in Coconut source)
def dropWhileEnd(pred: _coconut.typing.Callable[[_coconut_typevar_A_33], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_33]) -> _coconut.typing.Sequence[_coconut_typevar_A_33]:  #406 (line in Coconut source)
    """
    dropWhileEnd :: (a -> Bool) -> [a] -> [a]
    """  #409 (line in Coconut source)
    return _coconut_tail_call(_like, xs, (reversed)((list)(dropwhile(pred, reversed(list(xs))))))  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileEnd)  #412 (line in Coconut source)

_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #413 (line in Coconut source)

def span(pred: _coconut.typing.Callable[[_coconut_typevar_A_34], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_34]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_34], _coconut.typing.Sequence[_coconut_typevar_A_34]]):  #413 (line in Coconut source)
    """
    span :: (a -> Bool) -> [a] -> ([a], [a])
    """  #416 (line in Coconut source)
    _coconut_where_items_5 = list(xs)  #418 (line in Coconut source)
    _coconut_where_n_0 = ((len)((tuple)((takewhile)(pred, _coconut_where_items_5))))  #419 (line in Coconut source)


    return (_like(xs, _coconut_where_items_5[:_coconut_where_n_0]), _like(xs, _coconut_where_items_5[_coconut_where_n_0:]))  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #416 (line in Coconut source)

_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #417 (line in Coconut source)

@_coconut_tco  #417 (line in Coconut source)
def break_(pred: _coconut.typing.Callable[[_coconut_typevar_A_35], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_35]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_35], _coconut.typing.Sequence[_coconut_typevar_A_35]]):  #427 (line in Coconut source)
    """
    break_ :: (a -> Bool) -> [a] -> ([a], [a])
    break_ = break
    """  #431 (line in Coconut source)
    return _coconut_tail_call(span, lambda x: not pred(x), xs)  #432 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(break_)  #434 (line in Coconut source)

_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #435 (line in Coconut source)

def stripPrefix(prefix: _coconut.typing.Iterable[_coconut_typevar_A_36], xs: _coconut.typing.Iterable[_coconut_typevar_A_36]) -> Maybe[_coconut.typing.Iterable[_coconut_typevar_A_36]]:  #435 (line in Coconut source)
    """
    stripPrefix :: Eq a => [a] -> [a] -> Maybe [a]
    """  #438 (line in Coconut source)
    _coconut_where_pre_0 = list(prefix)  #440 (line in Coconut source)
    _coconut_where_items_6 = list(xs)  #441 (line in Coconut source)


    return Just(_like(xs, _coconut_where_items_6[len(_coconut_where_pre_0):])) if _coconut_where_items_6[:len(_coconut_where_pre_0)] == _coconut_where_pre_0 else nothing  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripPrefix)  #438 (line in Coconut source)

_coconut_typevar_A_37 = _coconut.typing.TypeVar("_coconut_typevar_A_37", infer_variance=True)  #439 (line in Coconut source)

@_coconut_tco  #439 (line in Coconut source)
def stripSuffix(suffix: _coconut.typing.Iterable[_coconut_typevar_A_37], xs: _coconut.typing.Iterable[_coconut_typevar_A_37]) -> Maybe[_coconut.typing.Iterable[_coconut_typevar_A_37]]:  #444 (line in Coconut source)
    """
    import Data.List (stripSuffix)  -- from the extra package
    stripSuffix :: Eq a => [a] -> [a] -> Maybe [a]
    """  #448 (line in Coconut source)
    return _coconut_tail_call((fmap), reverse, stripPrefix(reverse(suffix), reverse(xs)))  # type: ignore  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripSuffix)  #451 (line in Coconut source)

_coconut_typevar_A_38 = _coconut.typing.TypeVar("_coconut_typevar_A_38", infer_variance=True)  #452 (line in Coconut source)

@_coconut_tco  #452 (line in Coconut source)
def group(xs: _coconut.typing.Iterable[_coconut_typevar_A_38]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_38]]:  #452 (line in Coconut source)
    """
    group :: Eq a => [a] -> [[a]]
    """  #455 (line in Coconut source)
    return _coconut_tail_call(groupBy, (_coconut.operator.eq), xs)  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group)  #458 (line in Coconut source)

_coconut_typevar_A_39 = _coconut.typing.TypeVar("_coconut_typevar_A_39", infer_variance=True)  #459 (line in Coconut source)

@_coconut_tco  #459 (line in Coconut source)
def groupBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_39, _coconut_typevar_A_39], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_39]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_39]]:  #459 (line in Coconut source)
    """
    groupBy :: (a -> a -> Bool) -> [a] -> [[a]]
    -- each element is compared to the first element of its group, as in Haskell
    """  #463 (line in Coconut source)

    def go(groups: T.Tuple[T.Any, ...], x: T.Any) -> T.Tuple[T.Any, ...]:  #465 (line in Coconut source)
        return groups[:-1] + (groups[-1] + (x,),) if groups and eq_func(groups[-1][0], x) else groups + ((x,),)  #466 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, {"T": lambda: T})  #467 (line in Coconut source)

    return _coconut_tail_call((list), (map)(_coconut_partial(_like, xs), reduce(go, xs, ())))  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #474 (line in Coconut source)

_coconut_typevar_A_40 = _coconut.typing.TypeVar("_coconut_typevar_A_40", infer_variance=True)  #475 (line in Coconut source)

@_coconut_tco  #475 (line in Coconut source)
def inits(xs: _coconut.typing.Iterable[_coconut_typevar_A_40]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_40]]:  #475 (line in Coconut source)
    """
    inits :: [a] -> [[a]]
    """  #478 (line in Coconut source)
    items = list(xs)  #479 (line in Coconut source)
    return _coconut_tail_call((list), (map)(lambda n: _like(xs, items[:n]), range(len(items) + 1)))  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inits)  #486 (line in Coconut source)

_coconut_typevar_A_41 = _coconut.typing.TypeVar("_coconut_typevar_A_41", infer_variance=True)  #487 (line in Coconut source)

@_coconut_tco  #487 (line in Coconut source)
def tails(xs: _coconut.typing.Iterable[_coconut_typevar_A_41]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_41]]:  #487 (line in Coconut source)
    """
    tails :: [a] -> [[a]]
    """  #490 (line in Coconut source)
    items = list(xs)  #491 (line in Coconut source)
    return _coconut_tail_call((list), (map)(lambda n: _like(xs, items[n:]), range(len(items) + 1)))  #492 (line in Coconut source)


# Predicates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails)  #501 (line in Coconut source)

_coconut_typevar_A_42 = _coconut.typing.TypeVar("_coconut_typevar_A_42", infer_variance=True)  #502 (line in Coconut source)

def isPrefixOf(prefix: _coconut.typing.Iterable[_coconut_typevar_A_42], xs: _coconut.typing.Iterable[_coconut_typevar_A_42]) -> bool:  #502 (line in Coconut source)
    """
    isPrefixOf :: Eq a => [a] -> [a] -> Bool
    """  #505 (line in Coconut source)
    return stripPrefix(prefix, xs) != nothing  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPrefixOf)  #508 (line in Coconut source)

_coconut_typevar_A_43 = _coconut.typing.TypeVar("_coconut_typevar_A_43", infer_variance=True)  #509 (line in Coconut source)

@_coconut_tco  #509 (line in Coconut source)
def isSuffixOf(suffix: _coconut.typing.Iterable[_coconut_typevar_A_43], xs: _coconut.typing.Iterable[_coconut_typevar_A_43]) -> bool:  #509 (line in Coconut source)
    """
    isSuffixOf :: Eq a => [a] -> [a] -> Bool
    """  #512 (line in Coconut source)
    return _coconut_tail_call(isPrefixOf, reversed(list(suffix)), reversed(list(xs)))  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSuffixOf)  #515 (line in Coconut source)

_coconut_typevar_A_44 = _coconut.typing.TypeVar("_coconut_typevar_A_44", infer_variance=True)  #516 (line in Coconut source)

@_coconut_tco  #516 (line in Coconut source)
def isInfixOf(needle: _coconut.typing.Iterable[_coconut_typevar_A_44], haystack: _coconut.typing.Iterable[_coconut_typevar_A_44]) -> bool:  #516 (line in Coconut source)
    """
    isInfixOf :: Eq a => [a] -> [a] -> Bool
    """  #519 (line in Coconut source)
    return _coconut_tail_call((any), _coconut_partial(isPrefixOf, list(needle)), tails(haystack))  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isInfixOf)  #522 (line in Coconut source)

_coconut_typevar_A_45 = _coconut.typing.TypeVar("_coconut_typevar_A_45", infer_variance=True)  #523 (line in Coconut source)

@_coconut_tco  #523 (line in Coconut source)
def isSubsequenceOf(xs: _coconut.typing.Iterable[_coconut_typevar_A_45], ys: _coconut.typing.Iterable[_coconut_typevar_A_45]) -> bool:  #523 (line in Coconut source)
    """
    isSubsequenceOf :: Eq a => [a] -> [a] -> Bool
    """  #526 (line in Coconut source)
    remaining = iter(ys)  #527 (line in Coconut source)
    return _coconut_tail_call(_builtins.all, (x in remaining for x in xs))  #528 (line in Coconut source)


# Searching lists:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubsequenceOf)  #533 (line in Coconut source)

_coconut_typevar_A_46 = _coconut.typing.TypeVar("_coconut_typevar_A_46", infer_variance=True)  #534 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #534 (line in Coconut source)

@_coconut_tco  #534 (line in Coconut source)
def lookup(key: _coconut_typevar_A_46, assocs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_46, _coconut_typevar_B_4])]) -> Maybe[_coconut_typevar_B_4]:  #534 (line in Coconut source)
    """
    lookup :: Eq a => a -> [(a, b)] -> Maybe b
    """  #537 (line in Coconut source)
    return _coconut_tail_call((_coconut_complex_partial(next, {1: nothing}, 2, ())), (map)(lambda pair: Just(pair[1]), (filter)(lambda pair: pair[0] == key, assocs)))  # type: ignore  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #540 (line in Coconut source)

_coconut_typevar_A_47 = _coconut.typing.TypeVar("_coconut_typevar_A_47", infer_variance=True)  #541 (line in Coconut source)

def filter(pred: _coconut.typing.Callable[[_coconut_typevar_A_47], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_47]) -> _coconut.typing.Iterable[_coconut_typevar_A_47]:  #541 (line in Coconut source)
    """
    filter :: (a -> Bool) -> [a] -> [a]
    -- the result is lazy, unless xs is a str, in which case it's a str
    """  #545 (line in Coconut source)
    _coconut_where_items_7 = _builtin_filter(pred, xs)  #547 (line in Coconut source)


    return _like(xs, _coconut_where_items_7) if (isinstance)(xs, str) else _coconut_where_items_7  #546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #545 (line in Coconut source)

_coconut_typevar_A_48 = _coconut.typing.TypeVar("_coconut_typevar_A_48", infer_variance=True)  #546 (line in Coconut source)

def partition(pred: _coconut.typing.Callable[[_coconut_typevar_A_48], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_48]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_48], _coconut.typing.Sequence[_coconut_typevar_A_48]]):  #550 (line in Coconut source)
    """
    partition :: (a -> Bool) -> [a] -> ([a], [a])
    """  #553 (line in Coconut source)
    _coconut_where_items_8 = list(xs)  #555 (line in Coconut source)


# Indexing lists:


    return (_like(xs, (filter)(pred, _coconut_where_items_8)), _like(xs, (filter)(lambda x: not pred(x), _coconut_where_items_8)))  #554 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #553 (line in Coconut source)

_coconut_typevar_A_49 = _coconut.typing.TypeVar("_coconut_typevar_A_49", infer_variance=True)  #554 (line in Coconut source)

@_coconut_tco  #554 (line in Coconut source)
def elemIndex(x: _coconut_typevar_A_49, xs: _coconut.typing.Iterable[_coconut_typevar_A_49]) -> Maybe[int]:  #561 (line in Coconut source)
    """
    elemIndex :: Eq a => a -> [a] -> Maybe Int
    """  #564 (line in Coconut source)
    return _coconut_tail_call(findIndex, lambda y: y == x, xs)  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndex)  #567 (line in Coconut source)

_coconut_typevar_A_50 = _coconut.typing.TypeVar("_coconut_typevar_A_50", infer_variance=True)  #568 (line in Coconut source)

@_coconut_tco  #568 (line in Coconut source)
def elemIndices(x: _coconut_typevar_A_50, xs: _coconut.typing.Iterable[_coconut_typevar_A_50]) -> _coconut.typing.Iterable[int]:  #568 (line in Coconut source)
    """
    elemIndices :: Eq a => a -> [a] -> [Int]
    """  #571 (line in Coconut source)
    return _coconut_tail_call(findIndices, lambda y: y == x, xs)  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndices)  #574 (line in Coconut source)

_coconut_typevar_A_51 = _coconut.typing.TypeVar("_coconut_typevar_A_51", infer_variance=True)  #575 (line in Coconut source)

@_coconut_tco  #575 (line in Coconut source)
def findIndex(pred: _coconut.typing.Callable[[_coconut_typevar_A_51], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_51]) -> Maybe[int]:  #575 (line in Coconut source)
    """
    findIndex :: (a -> Bool) -> [a] -> Maybe Int
    """  #578 (line in Coconut source)
    return _coconut_tail_call((_coconut_complex_partial(next, {1: nothing}, 2, ())), (map)(Just, findIndices(pred, xs)))  # type: ignore  #579 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #581 (line in Coconut source)

_coconut_typevar_A_52 = _coconut.typing.TypeVar("_coconut_typevar_A_52", infer_variance=True)  #582 (line in Coconut source)

@_coconut_tco  #582 (line in Coconut source)
def findIndices(pred: _coconut.typing.Callable[[_coconut_typevar_A_52], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_52]) -> _coconut.typing.Iterable[int]:  #582 (line in Coconut source)
    """
    findIndices :: (a -> Bool) -> [a] -> [Int]
    """  #585 (line in Coconut source)
    return _coconut_tail_call((map), _coconut.operator.itemgetter((0)), (filter)(lambda ix: pred(ix[1]), enumerate(xs)))  #586 (line in Coconut source)


# Zipping and unzipping lists:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndices)  #595 (line in Coconut source)

_coconut_typevar_A_53 = _coconut.typing.TypeVar("_coconut_typevar_A_53", infer_variance=True)  #596 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #596 (line in Coconut source)

@_coconut_tco  #596 (line in Coconut source)
def zip(xs: _coconut.typing.Iterable[_coconut_typevar_A_53], ys: _coconut.typing.Iterable[_coconut_typevar_B_5]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_53, _coconut_typevar_B_5])]:  #596 (line in Coconut source)
    """
    zip :: [a] -> [b] -> [(a, b)]
    """  #599 (line in Coconut source)
    return _coconut_tail_call(_builtin_zip, xs, ys)  #600 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip)  #602 (line in Coconut source)

_coconut_typevar_A_54 = _coconut.typing.TypeVar("_coconut_typevar_A_54", infer_variance=True)  #603 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #603 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #603 (line in Coconut source)

@_coconut_tco  #603 (line in Coconut source)
def zip3(xs: _coconut.typing.Iterable[_coconut_typevar_A_54], ys: _coconut.typing.Iterable[_coconut_typevar_B_6], zs: _coconut.typing.Iterable[_coconut_typevar_C_0]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_54, _coconut_typevar_B_6, _coconut_typevar_C_0])]:  #603 (line in Coconut source)
    """
    zip3 :: [a] -> [b] -> [c] -> [(a, b, c)]
    """  #606 (line in Coconut source)
    return _coconut_tail_call(_builtin_zip, xs, ys, zs)  #607 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip3)  #609 (line in Coconut source)

@_coconut_tco  #610 (line in Coconut source)
def zipN(*xss: T.Iterable[T.Any]) -> T.Iterator[T.Tuple[T.Any, ...]]:  #610 (line in Coconut source)
    """
    zipN(xs1, xs2, ...) is zip, zip3, zip4, ... for any number of lists
    """  #613 (line in Coconut source)
    return _coconut_tail_call(_builtin_zip, *xss)  #614 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipN)  #616 (line in Coconut source)

zip4 = zip5 = zip6 = zip7 = zipN  #617 (line in Coconut source)


_coconut_typevar_A_55 = _coconut.typing.TypeVar("_coconut_typevar_A_55", infer_variance=True)  #620 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #620 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #620 (line in Coconut source)

@_coconut_tco  #620 (line in Coconut source)
def zipWith(func: _coconut.typing.Callable[[_coconut_typevar_A_55, _coconut_typevar_B_7], _coconut_typevar_C_1], xs: _coconut.typing.Iterable[_coconut_typevar_A_55], ys: _coconut.typing.Iterable[_coconut_typevar_B_7]) -> _coconut.typing.Iterable[_coconut_typevar_C_1]:  #620 (line in Coconut source)
    """
    zipWith :: (a -> b -> c) -> [a] -> [b] -> [c]
    """  #623 (line in Coconut source)
    return _coconut_tail_call(_builtin_map, func, xs, ys)  #624 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #626 (line in Coconut source)

_coconut_typevar_A_56 = _coconut.typing.TypeVar("_coconut_typevar_A_56", infer_variance=True)  #627 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #627 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #627 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #627 (line in Coconut source)

@_coconut_tco  #627 (line in Coconut source)
def zipWith3(func: _coconut.typing.Callable[[_coconut_typevar_A_56, _coconut_typevar_B_8, _coconut_typevar_C_2], _coconut_typevar_D_0], xs: _coconut.typing.Iterable[_coconut_typevar_A_56], ys: _coconut.typing.Iterable[_coconut_typevar_B_8], zs: _coconut.typing.Iterable[_coconut_typevar_C_2]) -> _coconut.typing.Iterable[_coconut_typevar_D_0]:  #627 (line in Coconut source)
    """
    zipWith3 :: (a -> b -> c -> d) -> [a] -> [b] -> [c] -> [d]
    """  #630 (line in Coconut source)
    return _coconut_tail_call(_builtin_map, func, xs, ys, zs)  #631 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith3)  #633 (line in Coconut source)

@_coconut_tco  #634 (line in Coconut source)
def zipWithN(func: T.Callable[..., T.Any], *xss: T.Iterable[T.Any]) -> T.Iterator[T.Any]:  #634 (line in Coconut source)
    """
    zipWithN(func, xs1, xs2, ...) is zipWith, zipWith3, ... for any number of lists
    """  #637 (line in Coconut source)
    return _coconut_tail_call(_builtin_map, func, *xss)  #638 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWithN)  #640 (line in Coconut source)

zipWith4 = zipWith5 = zipWith6 = zipWith7 = zipWithN  #641 (line in Coconut source)


_coconut_typevar_A_57 = _coconut.typing.TypeVar("_coconut_typevar_A_57", infer_variance=True)  #644 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #644 (line in Coconut source)

@_coconut_tco  #644 (line in Coconut source)
def unzip(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_57, _coconut_typevar_B_9])]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_57], _coconut.typing.Sequence[_coconut_typevar_B_9]]):  #644 (line in Coconut source)
    """
    unzip :: [(a, b)] -> ([a], [b])
    """  #647 (line in Coconut source)
    return _coconut_tail_call(unzipN, pairs, 2)  # type: ignore  #648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip)  #650 (line in Coconut source)

_coconut_typevar_A_58 = _coconut.typing.TypeVar("_coconut_typevar_A_58", infer_variance=True)  #651 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #651 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #651 (line in Coconut source)

@_coconut_tco  #651 (line in Coconut source)
def unzip3(triples: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_58, _coconut_typevar_B_10, _coconut_typevar_C_3])]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_58], _coconut.typing.Sequence[_coconut_typevar_B_10], _coconut.typing.Sequence[_coconut_typevar_C_3]]):  #651 (line in Coconut source)
    """
    unzip3 :: [(a, b, c)] -> ([a], [b], [c])
    """  #654 (line in Coconut source)
    return _coconut_tail_call(unzipN, triples, 3)  # type: ignore  #655 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip3)  #657 (line in Coconut source)

def unzipN(tuples: T.Iterable[T.Tuple[T.Any, ...]], n: int) -> T.Tuple[T.List[T.Any], ...]:  #658 (line in Coconut source)
    """
    unzipN(tuples, n) is unzip, unzip3, ... for tuples of length n
    """  #661 (line in Coconut source)
    _coconut_where_items_9 = list(tuples)  #663 (line in Coconut source)


# Functions on strings:


    return tuple((list(col) for col in zip(*_coconut_where_items_9))) if _coconut_where_items_9 else ([],) * n  #662 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzipN)  #661 (line in Coconut source)

def lines(s: str) -> _coconut.typing.Sequence[str]:  #669 (line in Coconut source)
    """
    lines :: String -> [String]
    """  #672 (line in Coconut source)
    return s.split("\n")[:-1] if s.endswith("\n") else s.split("\n") if s else []  #673 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lines)  #675 (line in Coconut source)

@_coconut_tco  #676 (line in Coconut source)
def words(s: str) -> _coconut.typing.Sequence[str]:  #676 (line in Coconut source)
    """
    words :: String -> [String]
    """  #679 (line in Coconut source)
    return _coconut_tail_call(s.split)  #680 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(words)  #682 (line in Coconut source)

@_coconut_tco  #683 (line in Coconut source)
def unlines(strs: _coconut.typing.Iterable[str]) -> str:  #683 (line in Coconut source)
    """
    unlines :: [String] -> String
    """  #686 (line in Coconut source)
    return _coconut_tail_call("".join, (s + "\n" for s in strs))  #687 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unlines)  #689 (line in Coconut source)

@_coconut_tco  #690 (line in Coconut source)
def unwords(strs: _coconut.typing.Iterable[str]) -> str:  #690 (line in Coconut source)
    """
    unwords :: [String] -> String
    """  #693 (line in Coconut source)
    return _coconut_tail_call(" ".join, strs)  #694 (line in Coconut source)


# "Set" operations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unwords)  #699 (line in Coconut source)

_coconut_typevar_A_59 = _coconut.typing.TypeVar("_coconut_typevar_A_59", infer_variance=True)  #700 (line in Coconut source)

@_coconut_tco  #700 (line in Coconut source)
def nub(xs: _coconut.typing.Iterable[_coconut_typevar_A_59]) -> _coconut.typing.Iterable[_coconut_typevar_A_59]:  #700 (line in Coconut source)
    """
    nub :: Eq a => [a] -> [a]
    -- O(n^2), as in Haskell, since it only requires Eq (see nubOrd for O(n log n))
    """  #704 (line in Coconut source)
    return _coconut_tail_call(nubBy, (_coconut.operator.eq), xs)  #705 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nub)  #707 (line in Coconut source)

_coconut_typevar_A_60 = _coconut.typing.TypeVar("_coconut_typevar_A_60", infer_variance=True)  #708 (line in Coconut source)

@_coconut_tco  #708 (line in Coconut source)
def nubBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_60, _coconut_typevar_A_60], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_60]) -> _coconut.typing.Iterable[_coconut_typevar_A_60]:  #708 (line in Coconut source)
    """
    nubBy :: (a -> a -> Bool) -> [a] -> [a]
    """  #711 (line in Coconut source)
    return _coconut_tail_call(_like, xs, reduce(lambda seen, x: seen if _builtins.any((eq_func(y, x) for y in seen)) else seen + (x,), xs, ()))  # type: ignore  #712 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubBy)  #714 (line in Coconut source)

_coconut_typevar_A_61 = _coconut.typing.TypeVar("_coconut_typevar_A_61", infer_variance=True)  #715 (line in Coconut source)

@_coconut_tco  #715 (line in Coconut source)
def nubOrd(xs: _coconut.typing.Iterable[_coconut_typevar_A_61]) -> _coconut.typing.Iterable[_coconut_typevar_A_61]:  #715 (line in Coconut source)
    """
    import Data.Containers.ListUtils
    nubOrd :: Ord a => [a] -> [a]
    -- requires hashable elements
    """  #720 (line in Coconut source)
    return _coconut_tail_call(_like, xs, dict.fromkeys(xs))  #721 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubOrd)  #723 (line in Coconut source)

_coconut_typevar_A_62 = _coconut.typing.TypeVar("_coconut_typevar_A_62", infer_variance=True)  #724 (line in Coconut source)

@_coconut_tco  #724 (line in Coconut source)
def delete(x: _coconut_typevar_A_62, xs: _coconut.typing.Iterable[_coconut_typevar_A_62]) -> _coconut.typing.Sequence[_coconut_typevar_A_62]:  #724 (line in Coconut source)
    """
    delete :: Eq a => a -> [a] -> [a]
    """  #727 (line in Coconut source)
    return _coconut_tail_call(deleteBy, (_coconut.operator.eq), x, xs)  #728 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #730 (line in Coconut source)

_coconut_typevar_A_63 = _coconut.typing.TypeVar("_coconut_typevar_A_63", infer_variance=True)  #731 (line in Coconut source)

def deleteBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_63, _coconut_typevar_A_63], bool], x: _coconut_typevar_A_63, xs: _coconut.typing.Iterable[_coconut_typevar_A_63]) -> _coconut.typing.Sequence[_coconut_typevar_A_63]:  #731 (line in Coconut source)
    """
    deleteBy :: (a -> a -> Bool) -> a -> [a] -> [a]
    """  #734 (line in Coconut source)
    _coconut_where_items_10 = list(xs)  #736 (line in Coconut source)
    _coconut_where_i_0: _coconut.typing.Optional[int] = ((_coconut_complex_partial(next, {1: None}, 2, ()))((filter)(lambda j: eq_func(x, _coconut_where_items_10[j]), range(len(_coconut_where_items_10)))))  #737 (line in Coconut source)


    return _like(xs, _coconut_where_items_10[:_coconut_where_i_0] + _coconut_where_items_10[_coconut_where_i_0 + 1:]) if _coconut_where_i_0 is not None else _like(xs, _coconut_where_items_10)  #735 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteBy)  #734 (line in Coconut source)

_coconut_typevar_A_64 = _coconut.typing.TypeVar("_coconut_typevar_A_64", infer_variance=True)  #735 (line in Coconut source)

@_coconut_tco  #735 (line in Coconut source)
def difference(xs: _coconut.typing.Iterable[_coconut_typevar_A_64], ys: _coconut.typing.Iterable[_coconut_typevar_A_64]) -> _coconut.typing.Sequence[_coconut_typevar_A_64]:  #744 (line in Coconut source)
    """
    difference :: Eq a => [a] -> [a] -> [a]
    difference = (\\\\)
    """  #748 (line in Coconut source)
    return _coconut_tail_call(deleteFirstsBy, (_coconut.operator.eq), xs, ys)  #749 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(difference)  #751 (line in Coconut source)

_coconut_typevar_A_65 = _coconut.typing.TypeVar("_coconut_typevar_A_65", infer_variance=True)  #752 (line in Coconut source)

@_coconut_tco  #752 (line in Coconut source)
def deleteFirstsBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_65, _coconut_typevar_A_65], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_65], ys: _coconut.typing.Iterable[_coconut_typevar_A_65]) -> _coconut.typing.Sequence[_coconut_typevar_A_65]:  #752 (line in Coconut source)
    """
    deleteFirstsBy :: (a -> a -> Bool) -> [a] -> [a] -> [a]
    """  #755 (line in Coconut source)
    return _coconut_tail_call(foldl, lambda acc, y: deleteBy(eq_func, y, acc), _like(xs, xs), ys)  #756 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteFirstsBy)  #758 (line in Coconut source)

_coconut_typevar_A_66 = _coconut.typing.TypeVar("_coconut_typevar_A_66", infer_variance=True)  #759 (line in Coconut source)

@_coconut_tco  #759 (line in Coconut source)
def union(xs: _coconut.typing.Iterable[_coconut_typevar_A_66], ys: _coconut.typing.Iterable[_coconut_typevar_A_66]) -> _coconut.typing.Sequence[_coconut_typevar_A_66]:  #759 (line in Coconut source)
    """
    union :: Eq a => [a] -> [a] -> [a]
    """  #762 (line in Coconut source)
    return _coconut_tail_call(unionBy, (_coconut.operator.eq), xs, ys)  #763 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #765 (line in Coconut source)

_coconut_typevar_A_67 = _coconut.typing.TypeVar("_coconut_typevar_A_67", infer_variance=True)  #766 (line in Coconut source)

def unionBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_67, _coconut_typevar_A_67], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_67], ys: _coconut.typing.Iterable[_coconut_typevar_A_67]) -> _coconut.typing.Sequence[_coconut_typevar_A_67]:  #766 (line in Coconut source)
    """
    unionBy :: (a -> a -> Bool) -> [a] -> [a] -> [a]
    """  #769 (line in Coconut source)
    _coconut_where_items_11 = list(xs)  #771 (line in Coconut source)


    return _like(xs, _coconut_where_items_11 + list(foldl(lambda acc, x: deleteBy(eq_func, x, acc), list(nubBy(eq_func, ys)), _coconut_where_items_11)))  #770 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionBy)  #769 (line in Coconut source)

_coconut_typevar_A_68 = _coconut.typing.TypeVar("_coconut_typevar_A_68", infer_variance=True)  #770 (line in Coconut source)

@_coconut_tco  #770 (line in Coconut source)
def intersect(xs: _coconut.typing.Iterable[_coconut_typevar_A_68], ys: _coconut.typing.Iterable[_coconut_typevar_A_68]) -> _coconut.typing.Sequence[_coconut_typevar_A_68]:  #774 (line in Coconut source)
    """
    intersect :: Eq a => [a] -> [a] -> [a]
    """  #777 (line in Coconut source)
    return _coconut_tail_call(intersectBy, (_coconut.operator.eq), xs, ys)  #778 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersect)  #780 (line in Coconut source)

_coconut_typevar_A_69 = _coconut.typing.TypeVar("_coconut_typevar_A_69", infer_variance=True)  #781 (line in Coconut source)

def intersectBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_69, _coconut_typevar_A_69], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_69], ys: _coconut.typing.Iterable[_coconut_typevar_A_69]) -> _coconut.typing.Sequence[_coconut_typevar_A_69]:  #781 (line in Coconut source)
    """
    intersectBy :: (a -> a -> Bool) -> [a] -> [a] -> [a]
    """  #784 (line in Coconut source)
    _coconut_where_others_0 = list(ys)  #786 (line in Coconut source)


# Ordered lists:


    return _like(xs, (filter)(lambda x: _builtins.any((eq_func(x, y) for y in _coconut_where_others_0)), xs))  #785 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectBy)  #784 (line in Coconut source)

_coconut_typevar_A_70 = _coconut.typing.TypeVar("_coconut_typevar_A_70", infer_variance=True)  #785 (line in Coconut source)

@_coconut_tco  #785 (line in Coconut source)
def sort(xs: _coconut.typing.Iterable[_coconut_typevar_A_70]) -> _coconut.typing.Sequence[_coconut_typevar_A_70]:  #792 (line in Coconut source)
    """
    sort :: Ord a => [a] -> [a]
    -- a stable sort, as in Haskell
    """  #796 (line in Coconut source)
    return _coconut_tail_call(_like, xs, sorted(xs))  # type: ignore  #797 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort)  #799 (line in Coconut source)

_coconut_typevar_A_71 = _coconut.typing.TypeVar("_coconut_typevar_A_71", infer_variance=True)  #800 (line in Coconut source)

@_coconut_tco  #800 (line in Coconut source)
def sortOn(key: _coconut.typing.Callable[[_coconut_typevar_A_71], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_71]) -> _coconut.typing.Sequence[_coconut_typevar_A_71]:  #800 (line in Coconut source)
    """
    sortOn :: Ord b => (a -> b) -> [a] -> [a]
    """  #803 (line in Coconut source)
    return _coconut_tail_call(_like, xs, sorted(xs, key=key))  #804 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortOn)  #806 (line in Coconut source)

_coconut_typevar_A_72 = _coconut.typing.TypeVar("_coconut_typevar_A_72", infer_variance=True)  #807 (line in Coconut source)

@_coconut_tco  #807 (line in Coconut source)
def sortBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_72, _coconut_typevar_A_72], Ordering], xs: _coconut.typing.Iterable[_coconut_typevar_A_72]) -> _coconut.typing.Sequence[_coconut_typevar_A_72]:  #807 (line in Coconut source)
    """
    sortBy :: (a -> a -> Ordering) -> [a] -> [a]
    """  #810 (line in Coconut source)
    return _coconut_tail_call(_like, xs, sorted(xs, key=_key_of(cmp)))  #811 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortBy)  #813 (line in Coconut source)

_coconut_typevar_A_73 = _coconut.typing.TypeVar("_coconut_typevar_A_73", infer_variance=True)  #814 (line in Coconut source)

@_coconut_tco  #814 (line in Coconut source)
def insert(x: _coconut_typevar_A_73, xs: _coconut.typing.Iterable[_coconut_typevar_A_73]) -> _coconut.typing.Sequence[_coconut_typevar_A_73]:  #814 (line in Coconut source)
    """
    insert :: Ord a => a -> [a] -> [a]
    """  #817 (line in Coconut source)
    return _coconut_tail_call(insertBy, compare, x, xs)  # type: ignore  #818 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #820 (line in Coconut source)

_coconut_typevar_A_74 = _coconut.typing.TypeVar("_coconut_typevar_A_74", infer_variance=True)  #821 (line in Coconut source)

def insertBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_74, _coconut_typevar_A_74], Ordering], x: _coconut_typevar_A_74, xs: _coconut.typing.Iterable[_coconut_typevar_A_74]) -> _coconut.typing.Sequence[_coconut_typevar_A_74]:  #821 (line in Coconut source)
    """
    insertBy :: (a -> a -> Ordering) -> a -> [a] -> [a]
    """  #824 (line in Coconut source)
    _coconut_where_items_12 = list(xs)  #826 (line in Coconut source)
    _coconut_where_n_1 = ((len)((tuple)((takewhile)(lambda y: cmp(x, y) == gt, _coconut_where_items_12))))  #827 (line in Coconut source)


# Generalized functions:

    return _like(xs, _coconut_where_items_12[:_coconut_where_n_1] + [x,] + _coconut_where_items_12[_coconut_where_n_1:])  #825 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertBy)  #824 (line in Coconut source)

genericLength = length  #837 (line in Coconut source)
genericTake = take  #838 (line in Coconut source)
genericDrop = drop  #839 (line in Coconut source)
genericSplitAt = splitAt  #840 (line in Coconut source)
genericIndex = at  #841 (line in Coconut source)
genericReplicate = replicate  #842 (line in Coconut source)


__all__ = ["cons", "chain", "head", "last", "tail", "init", "uncons", "unsnoc", "singleton", "null", "length", "map", "reverse", "at", "atMaybe", "intersperse", "intercalate", "transpose", "subsequences", "permutations", "foldl", "foldl_", "foldl1", "foldl1_", "foldr", "foldr1", "concat", "concatMap", "and_", "or_", "any", "all", "sum", "product", "maximum", "minimum", "scanl", "scanl_", "scanl1", "scanr", "scanr1", "mapAccumL", "mapAccumR", "iterate", "iterate_", "repeat", "replicate", "cycle", "unfoldr", "take", "drop", "splitAt", "takeWhile", "dropWhile", "dropWhileEnd", "span", "break_", "stripPrefix", "stripSuffix", "group", "inits", "tails", "isPrefixOf", "isSuffixOf", "isInfixOf", "isSubsequenceOf", "elem", "notElem", "lookup", "find", "filter", "partition", "elemIndex", "elemIndices", "findIndex", "findIndices", "zip", "zip3", "zip4", "zip5", "zip6", "zip7", "zipN", "zipWith", "zipWith3", "zipWith4", "zipWith5", "zipWith6", "zipWith7", "zipWithN", "unzip", "unzip3", "unzipN", "lines", "words", "unlines", "unwords", "nub", "nubOrd", "delete", "difference", "union", "intersect", "sort", "sortOn", "sortBy", "insert", "insertBy", "nubBy", "deleteBy", "deleteFirstsBy", "unionBy", "intersectBy", "groupBy", "maximumBy", "minimumBy", "genericLength", "genericTake", "genericDrop", "genericSplitAt", "genericIndex", "genericReplicate"]  #845 (line in Coconut source)
