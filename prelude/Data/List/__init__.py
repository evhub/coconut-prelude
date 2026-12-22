#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x56cfef15

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../../prelude-source/Data/List/__init__.coco by the Coconut compiler; edit that file rather than this one.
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #11 (line in Coconut source)
import builtins as _builtins  #12 (line in Coconut source)
from functools import cmp_to_key as _cmp_to_key  #13 (line in Coconut source)


from prelude.base.types import Ordering  #16 (line in Coconut source)
from prelude.base.types import lt  #16 (line in Coconut source)
from prelude.base.types import gt  #16 (line in Coconut source)
from prelude.base.types import compare  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.base.types import maybe  #16 (line in Coconut source)
from prelude.base.foldable import toList  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.foldable import foldl  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.foldable import foldr  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.foldable import foldl1  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.foldable import foldr1  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.foldable import foldl_  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.foldable import null  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.foldable import length  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.foldable import elem  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.foldable import notElem  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.foldable import sum  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.foldable import product  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.foldable import maximum  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.foldable import minimum  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.foldable import maximumBy  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.foldable import minimumBy  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.foldable import and_  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.foldable import or_  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.foldable import any  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.foldable import all  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.foldable import concat  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.foldable import concatMap  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.foldable import find  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.foldable import mapAccumL  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.foldable import mapAccumR  # NOQA (re-exported)  #26 (line in Coconut source)


# Python built-ins, before we shadow them
_builtin_map: T.Any = map  #56 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #56 (line in Coconut source)
_builtin_filter: T.Any = filter  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)
_builtin_zip: T.Any = zip  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)
_builtin_iterate: T.Any = iterate  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)
_builtin_cycle: T.Any = cycle  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)


def _like(xs: T.Any, items: _coconut.typing.Iterable[T.Any]) -> T.Any:  #63 (line in Coconut source)
    """A str if xs is a str, otherwise a list."""  #64 (line in Coconut source)
    return "".join(items) if (isinstance)(xs, str) else list(items)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_like)  #63 (line in Coconut source)


def _ordering_to_int(o: Ordering) -> int:  #68 (line in Coconut source)
    return -1 if o == lt else 1 if o == gt else 0  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ordering_to_int)  #68 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #72 (line in Coconut source)

@_coconut_tco  #72 (line in Coconut source)
def _key_of(cmp: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], Ordering]) -> _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]:  #72 (line in Coconut source)
    return _coconut_tail_call_of(_cmp_to_key)(lambda x, y: _ordering_to_int(cmp(x, y)))  # type: ignore  #73 (line in Coconut source)


# Basic functions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key_of)  #72 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #79 (line in Coconut source)

def cons(x: _coconut_typevar_A_1, xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> _coconut.typing.Iterable[_coconut_typevar_A_1]:  #79 (line in Coconut source)
    """
    cons :: a -> [a] -> [a]
    cons = (:)
    """  #83 (line in Coconut source)
    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (x,), _coconut_eager_thunk(lambda: xs))))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #79 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #87 (line in Coconut source)

def chain(xs: _coconut.typing.Iterable[_coconut_typevar_A_2], ys: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> _coconut.typing.Iterable[_coconut_typevar_A_2]:  #87 (line in Coconut source)
    """
    chain :: [a] -> [a] -> [a]
    chain = (++)
    -- the result is a lazy iterator, unless both are strs
    """  #92 (line in Coconut source)
    return xs + ys if (isinstance)(xs, str) and (isinstance)(ys, str) else _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: xs), _coconut_eager_thunk(lambda: ys))))  # type: ignore  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chain)  #87 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #96 (line in Coconut source)

def head(xs: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> _coconut_typevar_A_3:  #96 (line in Coconut source)
    """
    head :: [a] -> a
    """  #99 (line in Coconut source)
    return _coconut_iter_getitem(xs, 0)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #96 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #103 (line in Coconut source)

def last(xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> _coconut_typevar_A_4:  #103 (line in Coconut source)
    """
    last :: [a] -> a
    """  #106 (line in Coconut source)
    return _coconut_iter_getitem(xs, -1)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #103 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #110 (line in Coconut source)

def tail(xs: _coconut.typing.Iterable[_coconut_typevar_A_5]) -> _coconut.typing.Iterable[_coconut_typevar_A_5]:  #110 (line in Coconut source)
    """
    tail :: [a] -> [a]
    """  #113 (line in Coconut source)
    return _coconut_iter_getitem(xs, _coconut.slice(1, None))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tail)  #110 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #117 (line in Coconut source)

def init(xs: _coconut.typing.Iterable[_coconut_typevar_A_6]) -> _coconut.typing.Iterable[_coconut_typevar_A_6]:  #117 (line in Coconut source)
    """
    init :: [a] -> [a]
    """  #120 (line in Coconut source)
    return _coconut_iter_getitem(xs, _coconut.slice(None, -1))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(init)  #117 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #124 (line in Coconut source)

@_coconut_tco  #124 (line in Coconut source)
def uncons(xs: _coconut.typing.Iterable[_coconut_typevar_A_7]) -> Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut.typing.Iterable[_coconut_typevar_A_7]])]:  #124 (line in Coconut source)
    """
    uncons :: [a] -> Maybe (a, [a])
    """  #127 (line in Coconut source)
    _coconut_match_to_0 = xs  #128 (line in Coconut source)
    _coconut_match_check_0 = False  #128 (line in Coconut source)
    _coconut_match_set_name_x = _coconut_sentinel  #128 (line in Coconut source)
    _coconut_match_set_name_rest = _coconut_sentinel  #128 (line in Coconut source)
    if TYPE_CHECKING:  #128 (line in Coconut source)
        x = _coconut_sentinel  #128 (line in Coconut source)
        rest = _coconut_sentinel  #128 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Iterable):  #128 (line in Coconut source)
        _coconut_match_temp_0 = _coconut.iter(_coconut_match_to_0)  #128 (line in Coconut source)
        _coconut_match_temp_1 = _coconut.tuple(_coconut_iter_getitem(_coconut_match_temp_0, _coconut.slice(None, 1)))  #128 (line in Coconut source)
        if _coconut.len(_coconut_match_temp_1) == 1:  #128 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_1[0]  #128 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_0  #128 (line in Coconut source)
            _coconut_match_check_0 = True  #128 (line in Coconut source)
    if _coconut_match_check_0:  #128 (line in Coconut source)
        if _coconut_match_set_name_x is not _coconut_sentinel:  #128 (line in Coconut source)
            x = _coconut_match_set_name_x  #128 (line in Coconut source)
        if _coconut_match_set_name_rest is not _coconut_sentinel:  #128 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #128 (line in Coconut source)
    if _coconut_match_check_0:  #128 (line in Coconut source)
        return _coconut_tail_call_of(Just)((x, rest))  #129 (line in Coconut source)
    else:  #130 (line in Coconut source)
        return nothing  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncons)  #124 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #134 (line in Coconut source)

@_coconut_tco  #134 (line in Coconut source)
def unsnoc(xs: _coconut.typing.Iterable[_coconut_typevar_A_8]) -> Maybe[(_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_8], _coconut_typevar_A_8])]:  #134 (line in Coconut source)
    """
    unsnoc :: [a] -> Maybe ([a], a)
    """  #137 (line in Coconut source)
    items = list(xs)  #138 (line in Coconut source)
    if items:  #139 (line in Coconut source)
        return _coconut_tail_call_of(Just)((items[:-1], items[-1]))  #139 (line in Coconut source)
    return nothing  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsnoc)  #134 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #142 (line in Coconut source)

def singleton(x: _coconut_typevar_A_9) -> _coconut.typing.Sequence[_coconut_typevar_A_9]:  #142 (line in Coconut source)
    """
    singleton :: a -> [a]
    """  #145 (line in Coconut source)
    return [x,]  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #142 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #149 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #149 (line in Coconut source)

@_coconut_tco  #149 (line in Coconut source)
def map(func: _coconut.typing.Callable[[_coconut_typevar_A_10], _coconut_typevar_B_0], xs: _coconut.typing.Iterable[_coconut_typevar_A_10]) -> _coconut.typing.Iterable[_coconut_typevar_B_0]:  #149 (line in Coconut source)
    """
    map :: (a -> b) -> [a] -> [b]
    -- the result is a lazy Coconut map, which supports len and indexing
    --  whenever xs does
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_map)(func, xs)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #149 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #158 (line in Coconut source)

@_coconut_tco  #158 (line in Coconut source)
def reverse(xs: _coconut.typing.Iterable[_coconut_typevar_A_11]) -> _coconut.typing.Iterable[_coconut_typevar_A_11]:  #158 (line in Coconut source)
    """
    reverse :: [a] -> [a]
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, reversed(list(xs)))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverse)  #158 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #165 (line in Coconut source)

def at(xs: _coconut.typing.Iterable[_coconut_typevar_A_12], n: int) -> _coconut_typevar_A_12:  #165 (line in Coconut source)
    """
    at :: [a] -> Int -> a
    at = (!!)
    """  #169 (line in Coconut source)
    if n < 0:  #170 (line in Coconut source)
        raise IndexError("Prelude.!!: negative index")  #171 (line in Coconut source)
    return _coconut_iter_getitem(xs, n)  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(at)  #165 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #175 (line in Coconut source)

@_coconut_tco  #175 (line in Coconut source)
def atMaybe(xs: _coconut.typing.Iterable[_coconut_typevar_A_13], n: int) -> Maybe[_coconut_typevar_A_13]:  #175 (line in Coconut source)
    """
    atMaybe :: [a] -> Int -> Maybe a
    atMaybe = (!?)
    """  #179 (line in Coconut source)
    if n < 0:  #180 (line in Coconut source)
        return nothing  #181 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(next, {1: nothing}, 2, ())))((map)(Just, _coconut_iter_getitem(xs, _coconut.slice(n, n + 1))))  # type: ignore  #182 (line in Coconut source)


# List transformations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atMaybe)  #175 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #188 (line in Coconut source)

def intersperse(sep: _coconut_typevar_A_14, xs: _coconut.typing.Iterable[_coconut_typevar_A_14]) -> _coconut.typing.Iterable[_coconut_typevar_A_14]:  #188 (line in Coconut source)
    """
    intersperse :: a -> [a] -> [a]
    """  #191 (line in Coconut source)
    _coconut_where_items_0 = (_coconut_iter_getitem(((flatten)((map)(lambda x: (sep, x), xs))), (_coconut.slice(1, None))))  #193 (line in Coconut source)


    return _like(xs, _coconut_where_items_0) if (isinstance)(xs, str) else _coconut_where_items_0  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperse)  #188 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #192 (line in Coconut source)

@_coconut_tco  #192 (line in Coconut source)
def intercalate(sep: _coconut.typing.Iterable[_coconut_typevar_A_15], xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_15]]) -> _coconut.typing.Iterable[_coconut_typevar_A_15]:  #201 (line in Coconut source)
    """
    intercalate :: [a] -> [[a]] -> [a]
    -- the result is a str if sep is a str
    """  #205 (line in Coconut source)
    if (isinstance)(sep, str):  #206 (line in Coconut source)
        return _coconut_tail_call_of(sep.join)(xss)  # type: ignore  #207 (line in Coconut source)
    return ((flatten)(_coconut_iter_getitem(((flatten)((map)(lambda xs: (sep, xs), xss))), (_coconut.slice(1, None)))))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intercalate)  #201 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #217 (line in Coconut source)

def transpose(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_16]]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_16]]:  #217 (line in Coconut source)
    """
    transpose :: [[a]] -> [[a]]
    -- rows may have different lengths, as in Haskell
    """  #221 (line in Coconut source)
    return (list)((map)(lambda row: [x for x in row if x is not _missing], zip_longest(*xss, fillvalue=_missing)))  # type: ignore  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transpose)  #217 (line in Coconut source)


_missing = sentinel("_missing")  #225 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #228 (line in Coconut source)

def subsequences(xs: _coconut.typing.Iterable[_coconut_typevar_A_17]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_17]]:  #228 (line in Coconut source)
    """
    subsequences :: [a] -> [[a]]
    -- in the same order as Haskell's
    """  #232 (line in Coconut source)
    return [[],] + _nonEmptySubsequences(list(xs))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subsequences)  #228 (line in Coconut source)


def _nonEmptySubsequences(xs: T.List[T.Any]) -> T.List[T.Any]:  #236 (line in Coconut source)
    if not xs:  #237 (line in Coconut source)
        return []  #238 (line in Coconut source)
    x, rest = xs[0], xs[1:]  #239 (line in Coconut source)
    return [[x,],] + [ys2 for ys in _nonEmptySubsequences(rest) for ys2 in (ys, [x,] + ys)]  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonEmptySubsequences)  #236 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #243 (line in Coconut source)

def permutations(xs: _coconut.typing.Iterable[_coconut_typevar_A_18]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_18]]:  #243 (line in Coconut source)
    """
    permutations :: [a] -> [[a]]
    -- in the same order as Haskell's
    """  #247 (line in Coconut source)
    _coconut_where_items_1 = list(xs)  #249 (line in Coconut source)


    return [_coconut_where_items_1,] + _perms(_coconut_where_items_1, [])  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(permutations)  #243 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def _perms(tts: T.List[T.Any], is_: T.List[T.Any]) -> T.List[T.List[T.Any]]:  #252 (line in Coconut source)
    if not tts:  #253 (line in Coconut source)
        return []  #254 (line in Coconut source)
    t, ts = tts[0], tts[1:]  #255 (line in Coconut source)

    def interleave_(f: _coconut.typing.Callable[[T.List[T.Any]], T.List[T.Any]], ys: T.List[T.Any], r: T.List[T.List[T.Any]]) -> (_coconut.typing.Tuple[T.List[T.Any], T.List[T.List[T.Any]]]):  #257 (line in Coconut source)
        if not ys:  #258 (line in Coconut source)
            return (ts, r)  #259 (line in Coconut source)
        y, ys_rest = ys[0], ys[1:]  #260 (line in Coconut source)
        us, zs = interleave_(_coconut_base_compose((_coconut_left_section(_coconut.operator.add, [y,])), (f, 0, False)), ys_rest, r)  #261 (line in Coconut source)
        return ([y,] + us, [f([t, y] + us),] + zs)  #262 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(interleave_, None, {"_coconut": lambda: _coconut, "T": lambda: T})  #257 (line in Coconut source)


    def interleave(xs_: T.List[T.Any], r: T.List[T.List[T.Any]]) -> T.List[T.List[T.Any]]:  #264 (line in Coconut source)
        return interleave_(ident, xs_, r)[1]  #265 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(interleave, None, {"T": lambda: T})  #264 (line in Coconut source)


    return _coconut_tail_call_of(foldr)(interleave, _perms(ts, [t,] + is_), [list(is_),] + _perms(is_, []))  #267 (line in Coconut source)


# Reducing lists (folds):

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_perms)  #252 (line in Coconut source)


foldl1_ = foldl1  #272 (line in Coconut source)


# Building lists:


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #278 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #278 (line in Coconut source)

def scanl(func: _coconut.typing.Callable[[_coconut_typevar_B_1, _coconut_typevar_A_19], _coconut_typevar_B_1], init: _coconut_typevar_B_1, xs: _coconut.typing.Iterable[_coconut_typevar_A_19]) -> _coconut.typing.Iterable[_coconut_typevar_B_1]:  #278 (line in Coconut source)
    """
    scanl :: (b -> a -> b) -> b -> [a] -> [b]
    """  #281 (line in Coconut source)
    return scan(func, xs, init)  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl)  #278 (line in Coconut source)


scanl_ = scanl  #285 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #288 (line in Coconut source)

def scanl1(func: _coconut.typing.Callable[[_coconut_typevar_A_20, _coconut_typevar_A_20], _coconut_typevar_A_20], xs: _coconut.typing.Iterable[_coconut_typevar_A_20]) -> _coconut.typing.Iterable[_coconut_typevar_A_20]:  #288 (line in Coconut source)
    """
    scanl1 :: (a -> a -> a) -> [a] -> [a]
    """  #291 (line in Coconut source)
    return scan(func, xs)  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl1)  #288 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #295 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #295 (line in Coconut source)

def scanr(func: _coconut.typing.Callable[[_coconut_typevar_A_21, _coconut_typevar_B_2], _coconut_typevar_B_2], init: _coconut_typevar_B_2, xs: _coconut.typing.Iterable[_coconut_typevar_A_21]) -> _coconut.typing.Sequence[_coconut_typevar_B_2]:  #295 (line in Coconut source)
    """
    scanr :: (a -> b -> b) -> b -> [a] -> [b]
    """  #298 (line in Coconut source)
    return ((list)((reversed)((list)(scan(lambda acc, x: func(x, acc), reversed(list(xs)), init)))))  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr)  #295 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #307 (line in Coconut source)

def scanr1(func: _coconut.typing.Callable[[_coconut_typevar_A_22, _coconut_typevar_A_22], _coconut_typevar_A_22], xs: _coconut.typing.Iterable[_coconut_typevar_A_22]) -> _coconut.typing.Sequence[_coconut_typevar_A_22]:  #307 (line in Coconut source)
    """
    scanr1 :: (a -> a -> a) -> [a] -> [a]
    """  #310 (line in Coconut source)
    return ((list)((reversed)((list)(scan(lambda acc, x: func(x, acc), reversed(list(xs)))))))  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr1)  #307 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #319 (line in Coconut source)

@_coconut_tco  #319 (line in Coconut source)
def iterate(func: _coconut.typing.Callable[[_coconut_typevar_A_23], _coconut_typevar_A_23], x: _coconut_typevar_A_23) -> _coconut.typing.Iterable[_coconut_typevar_A_23]:  #319 (line in Coconut source)
    """
    iterate :: (a -> a) -> a -> [a]
    -- the result is Coconut's iterate, which is lazy and memoized
    """  #323 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_iterate)(func, x)  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterate)  #319 (line in Coconut source)


iterate_ = iterate  #327 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #330 (line in Coconut source)

@_coconut_tco  #330 (line in Coconut source)
def repeat(x: _coconut_typevar_A_24) -> _coconut.typing.Iterable[_coconut_typevar_A_24]:  #330 (line in Coconut source)
    """
    repeat :: a -> [a]
    -- Coconut's cycle of a single item (lazy, indexable, and reiterable)
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of(cycle)((x,))  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeat)  #330 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #338 (line in Coconut source)

def replicate(n: int, x: _coconut_typevar_A_25) -> _coconut.typing.Sequence[_coconut_typevar_A_25]:  #338 (line in Coconut source)
    """
    replicate :: Int -> a -> [a]
    """  #341 (line in Coconut source)
    return [x,] * max(n, 0)  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #338 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #345 (line in Coconut source)

@_coconut_tco  #345 (line in Coconut source)
def cycle(xs: _coconut.typing.Iterable[_coconut_typevar_A_26]) -> _coconut.typing.Iterable[_coconut_typevar_A_26]:  #345 (line in Coconut source)
    """
    cycle :: [a] -> [a]
    """  #348 (line in Coconut source)
    items = reiterable(xs)  #349 (line in Coconut source)
    if null(items):  #350 (line in Coconut source)
        raise ValueError("Prelude.cycle: empty list")  #351 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_cycle)(items)  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cycle)  #345 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #355 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #355 (line in Coconut source)

@_coconut_tco  #355 (line in Coconut source)
def unfoldr(func: _coconut.typing.Callable[[_coconut_typevar_B_3], Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_27, _coconut_typevar_B_3])]], seed: _coconut_typevar_B_3) -> _coconut.typing.Iterable[_coconut_typevar_A_27]:  #355 (line in Coconut source)
    """
    unfoldr :: (b -> Maybe (a, b)) -> b -> [a]
    """  #358 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(lambda b: maybe(None, ident, func(b)), seed)  #359 (line in Coconut source)


# Sublists:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #355 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #365 (line in Coconut source)

def take(n: int, xs: _coconut.typing.Iterable[_coconut_typevar_A_28]) -> _coconut.typing.Iterable[_coconut_typevar_A_28]:  #365 (line in Coconut source)
    """
    take :: Int -> [a] -> [a]
    """  #368 (line in Coconut source)
    return _coconut_iter_getitem(xs, _coconut.slice(None, max(n, 0)))  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #365 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #372 (line in Coconut source)

def drop(n: int, xs: _coconut.typing.Iterable[_coconut_typevar_A_29]) -> _coconut.typing.Iterable[_coconut_typevar_A_29]:  #372 (line in Coconut source)
    """
    drop :: Int -> [a] -> [a]
    """  #375 (line in Coconut source)
    return _coconut_iter_getitem(xs, _coconut.slice(max(n, 0), None))  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #372 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #379 (line in Coconut source)

def splitAt(n: int, xs: _coconut.typing.Iterable[_coconut_typevar_A_30]) -> (_coconut.typing.Tuple[_coconut.typing.Iterable[_coconut_typevar_A_30], _coconut.typing.Iterable[_coconut_typevar_A_30]]):  #379 (line in Coconut source)
    """
    splitAt :: Int -> [a] -> ([a], [a])
    """  #382 (line in Coconut source)
    _coconut_where_items_2 = reiterable(xs)  #384 (line in Coconut source)


    return (take(n, _coconut_where_items_2), drop(n, _coconut_where_items_2))  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #379 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #383 (line in Coconut source)

def takeWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_31], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_31]) -> _coconut.typing.Iterable[_coconut_typevar_A_31]:  #387 (line in Coconut source)
    """
    takeWhile :: (a -> Bool) -> [a] -> [a]
    """  #390 (line in Coconut source)
    _coconut_where_items_3 = takewhile(pred, xs)  #392 (line in Coconut source)


    return _like(xs, _coconut_where_items_3) if (isinstance)(xs, str) else _coconut_where_items_3  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #387 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #391 (line in Coconut source)

def dropWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_32], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_32]) -> _coconut.typing.Iterable[_coconut_typevar_A_32]:  #395 (line in Coconut source)
    """
    dropWhile :: (a -> Bool) -> [a] -> [a]
    """  #398 (line in Coconut source)
    _coconut_where_items_4 = dropwhile(pred, xs)  #400 (line in Coconut source)


    return _like(xs, _coconut_where_items_4) if (isinstance)(xs, str) else _coconut_where_items_4  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #395 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #399 (line in Coconut source)

@_coconut_tco  #399 (line in Coconut source)
def dropWhileEnd(pred: _coconut.typing.Callable[[_coconut_typevar_A_33], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_33]) -> _coconut.typing.Sequence[_coconut_typevar_A_33]:  #403 (line in Coconut source)
    """
    dropWhileEnd :: (a -> Bool) -> [a] -> [a]
    """  #406 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, (reversed)((list)(dropwhile(pred, reversed(list(xs))))))  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileEnd)  #403 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #410 (line in Coconut source)

def span(pred: _coconut.typing.Callable[[_coconut_typevar_A_34], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_34]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_34], _coconut.typing.Sequence[_coconut_typevar_A_34]]):  #410 (line in Coconut source)
    """
    span :: (a -> Bool) -> [a] -> ([a], [a])
    """  #413 (line in Coconut source)
    _coconut_where_items_5 = list(xs)  #415 (line in Coconut source)
    _coconut_where_n_0 = ((len)((tuple)((takewhile)(pred, _coconut_where_items_5))))  #416 (line in Coconut source)


    return (_like(xs, _coconut_where_items_5[:_coconut_where_n_0]), _like(xs, _coconut_where_items_5[_coconut_where_n_0:]))  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #410 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #414 (line in Coconut source)

@_coconut_tco  #414 (line in Coconut source)
def break_(pred: _coconut.typing.Callable[[_coconut_typevar_A_35], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_35]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_35], _coconut.typing.Sequence[_coconut_typevar_A_35]]):  #424 (line in Coconut source)
    """
    break_ :: (a -> Bool) -> [a] -> ([a], [a])
    break_ = break
    """  #428 (line in Coconut source)
    return _coconut_tail_call_of(span)(lambda x: not pred(x), xs)  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(break_)  #424 (line in Coconut source)


_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #432 (line in Coconut source)

def stripPrefix(prefix: _coconut.typing.Iterable[_coconut_typevar_A_36], xs: _coconut.typing.Iterable[_coconut_typevar_A_36]) -> Maybe[_coconut.typing.Iterable[_coconut_typevar_A_36]]:  #432 (line in Coconut source)
    """
    stripPrefix :: Eq a => [a] -> [a] -> Maybe [a]
    """  #435 (line in Coconut source)
    _coconut_where_pre_0 = list(prefix)  #437 (line in Coconut source)
    _coconut_where_items_6 = list(xs)  #438 (line in Coconut source)


    return Just(_like(xs, _coconut_where_items_6[len(_coconut_where_pre_0):])) if _coconut_where_items_6[:len(_coconut_where_pre_0)] == _coconut_where_pre_0 else nothing  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripPrefix)  #432 (line in Coconut source)


_coconut_typevar_A_37 = _coconut.typing.TypeVar("_coconut_typevar_A_37", infer_variance=True)  #436 (line in Coconut source)

def stripSuffix(suffix: _coconut.typing.Iterable[_coconut_typevar_A_37], xs: _coconut.typing.Iterable[_coconut_typevar_A_37]) -> Maybe[_coconut.typing.Iterable[_coconut_typevar_A_37]]:  #441 (line in Coconut source)
    """
    import Data.List (stripSuffix)  -- from the extra package
    stripSuffix :: Eq a => [a] -> [a] -> Maybe [a]
    """  #445 (line in Coconut source)
    return (fmap)(reverse, stripPrefix(reverse(suffix), reverse(xs)))  # type: ignore  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripSuffix)  #441 (line in Coconut source)


_coconut_typevar_A_38 = _coconut.typing.TypeVar("_coconut_typevar_A_38", infer_variance=True)  #449 (line in Coconut source)

@_coconut_tco  #449 (line in Coconut source)
def group(xs: _coconut.typing.Iterable[_coconut_typevar_A_38]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_38]]:  #449 (line in Coconut source)
    """
    group :: Eq a => [a] -> [[a]]
    """  #452 (line in Coconut source)
    return _coconut_tail_call_of(groupBy)((_coconut.operator.eq), xs)  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group)  #449 (line in Coconut source)


_coconut_typevar_A_39 = _coconut.typing.TypeVar("_coconut_typevar_A_39", infer_variance=True)  #456 (line in Coconut source)

def groupBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_39, _coconut_typevar_A_39], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_39]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_39]]:  #456 (line in Coconut source)
    """
    groupBy :: (a -> a -> Bool) -> [a] -> [[a]]
    -- each element is compared to the first element of its group, as in Haskell
    """  #460 (line in Coconut source)

    def go(groups: T.Tuple[T.Any, ...], x: T.Any) -> T.Tuple[T.Any, ...]:  #462 (line in Coconut source)
        return groups[:-1] + (groups[-1] + (x,),) if groups and eq_func(groups[-1][0], x) else groups + ((x,),)  #463 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, {"T": lambda: T})  #462 (line in Coconut source)


    return ((list)((map)(_coconut_partial(_like, xs), reduce(go, xs, ()))))  #465 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #456 (line in Coconut source)


_coconut_typevar_A_40 = _coconut.typing.TypeVar("_coconut_typevar_A_40", infer_variance=True)  #472 (line in Coconut source)

def inits(xs: _coconut.typing.Iterable[_coconut_typevar_A_40]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_40]]:  #472 (line in Coconut source)
    """
    inits :: [a] -> [[a]]
    """  #475 (line in Coconut source)
    items = list(xs)  #476 (line in Coconut source)
    return ((list)((map)(lambda n: _like(xs, items[:n]), range(len(items) + 1))))  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inits)  #472 (line in Coconut source)


_coconut_typevar_A_41 = _coconut.typing.TypeVar("_coconut_typevar_A_41", infer_variance=True)  #484 (line in Coconut source)

def tails(xs: _coconut.typing.Iterable[_coconut_typevar_A_41]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_41]]:  #484 (line in Coconut source)
    """
    tails :: [a] -> [[a]]
    """  #487 (line in Coconut source)
    items = list(xs)  #488 (line in Coconut source)
    return ((list)((map)(lambda n: _like(xs, items[n:]), range(len(items) + 1))))  #489 (line in Coconut source)


# Predicates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails)  #484 (line in Coconut source)


_coconut_typevar_A_42 = _coconut.typing.TypeVar("_coconut_typevar_A_42", infer_variance=True)  #499 (line in Coconut source)

def isPrefixOf(prefix: _coconut.typing.Iterable[_coconut_typevar_A_42], xs: _coconut.typing.Iterable[_coconut_typevar_A_42]) -> bool:  #499 (line in Coconut source)
    """
    isPrefixOf :: Eq a => [a] -> [a] -> Bool
    """  #502 (line in Coconut source)
    return stripPrefix(prefix, xs) != nothing  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPrefixOf)  #499 (line in Coconut source)


_coconut_typevar_A_43 = _coconut.typing.TypeVar("_coconut_typevar_A_43", infer_variance=True)  #506 (line in Coconut source)

@_coconut_tco  #506 (line in Coconut source)
def isSuffixOf(suffix: _coconut.typing.Iterable[_coconut_typevar_A_43], xs: _coconut.typing.Iterable[_coconut_typevar_A_43]) -> bool:  #506 (line in Coconut source)
    """
    isSuffixOf :: Eq a => [a] -> [a] -> Bool
    """  #509 (line in Coconut source)
    return _coconut_tail_call_of(isPrefixOf)(reversed(list(suffix)), reversed(list(xs)))  #510 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSuffixOf)  #506 (line in Coconut source)


_coconut_typevar_A_44 = _coconut.typing.TypeVar("_coconut_typevar_A_44", infer_variance=True)  #513 (line in Coconut source)

@_coconut_tco  #513 (line in Coconut source)
def isInfixOf(needle: _coconut.typing.Iterable[_coconut_typevar_A_44], haystack: _coconut.typing.Iterable[_coconut_typevar_A_44]) -> bool:  #513 (line in Coconut source)
    """
    isInfixOf :: Eq a => [a] -> [a] -> Bool
    """  #516 (line in Coconut source)
    return _coconut_tail_call_of((any))(_coconut_partial(isPrefixOf, list(needle)), tails(haystack))  #517 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isInfixOf)  #513 (line in Coconut source)


_coconut_typevar_A_45 = _coconut.typing.TypeVar("_coconut_typevar_A_45", infer_variance=True)  #520 (line in Coconut source)

@_coconut_tco  #520 (line in Coconut source)
def isSubsequenceOf(xs: _coconut.typing.Iterable[_coconut_typevar_A_45], ys: _coconut.typing.Iterable[_coconut_typevar_A_45]) -> bool:  #520 (line in Coconut source)
    """
    isSubsequenceOf :: Eq a => [a] -> [a] -> Bool
    """  #523 (line in Coconut source)
    remaining = iter(ys)  #524 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.all)((x in remaining for x in xs))  #525 (line in Coconut source)


# Searching lists:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubsequenceOf)  #520 (line in Coconut source)


_coconut_typevar_A_46 = _coconut.typing.TypeVar("_coconut_typevar_A_46", infer_variance=True)  #531 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #531 (line in Coconut source)

@_coconut_tco  #531 (line in Coconut source)
def lookup(key: _coconut_typevar_A_46, assocs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_46, _coconut_typevar_B_4])]) -> Maybe[_coconut_typevar_B_4]:  #531 (line in Coconut source)
    """
    lookup :: Eq a => a -> [(a, b)] -> Maybe b
    """  #534 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(next, {1: nothing}, 2, ())))((map)(lambda pair: Just(pair[1]), (filter)(lambda pair: pair[0] == key, assocs)))  # type: ignore  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #531 (line in Coconut source)


_coconut_typevar_A_47 = _coconut.typing.TypeVar("_coconut_typevar_A_47", infer_variance=True)  #538 (line in Coconut source)

def filter(pred: _coconut.typing.Callable[[_coconut_typevar_A_47], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_47]) -> _coconut.typing.Iterable[_coconut_typevar_A_47]:  #538 (line in Coconut source)
    """
    filter :: (a -> Bool) -> [a] -> [a]
    -- the result is lazy, unless xs is a str, in which case it's a str
    """  #542 (line in Coconut source)
    _coconut_where_items_7 = _builtin_filter(pred, xs)  #544 (line in Coconut source)


    return _like(xs, _coconut_where_items_7) if (isinstance)(xs, str) else _coconut_where_items_7  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #538 (line in Coconut source)


_coconut_typevar_A_48 = _coconut.typing.TypeVar("_coconut_typevar_A_48", infer_variance=True)  #543 (line in Coconut source)

def partition(pred: _coconut.typing.Callable[[_coconut_typevar_A_48], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_48]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_48], _coconut.typing.Sequence[_coconut_typevar_A_48]]):  #547 (line in Coconut source)
    """
    partition :: (a -> Bool) -> [a] -> ([a], [a])
    """  #550 (line in Coconut source)
    _coconut_where_items_8 = list(xs)  #552 (line in Coconut source)


# Indexing lists:


    return (_like(xs, (filter)(pred, _coconut_where_items_8)), _like(xs, (filter)(lambda x: not pred(x), _coconut_where_items_8)))  #551 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #547 (line in Coconut source)


_coconut_typevar_A_49 = _coconut.typing.TypeVar("_coconut_typevar_A_49", infer_variance=True)  #551 (line in Coconut source)

@_coconut_tco  #551 (line in Coconut source)
def elemIndex(x: _coconut_typevar_A_49, xs: _coconut.typing.Iterable[_coconut_typevar_A_49]) -> Maybe[int]:  #558 (line in Coconut source)
    """
    elemIndex :: Eq a => a -> [a] -> Maybe Int
    """  #561 (line in Coconut source)
    return _coconut_tail_call_of(findIndex)(lambda y: y == x, xs)  #562 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndex)  #558 (line in Coconut source)


_coconut_typevar_A_50 = _coconut.typing.TypeVar("_coconut_typevar_A_50", infer_variance=True)  #565 (line in Coconut source)

@_coconut_tco  #565 (line in Coconut source)
def elemIndices(x: _coconut_typevar_A_50, xs: _coconut.typing.Iterable[_coconut_typevar_A_50]) -> _coconut.typing.Iterable[int]:  #565 (line in Coconut source)
    """
    elemIndices :: Eq a => a -> [a] -> [Int]
    """  #568 (line in Coconut source)
    return _coconut_tail_call_of(findIndices)(lambda y: y == x, xs)  #569 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndices)  #565 (line in Coconut source)


_coconut_typevar_A_51 = _coconut.typing.TypeVar("_coconut_typevar_A_51", infer_variance=True)  #572 (line in Coconut source)

@_coconut_tco  #572 (line in Coconut source)
def findIndex(pred: _coconut.typing.Callable[[_coconut_typevar_A_51], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_51]) -> Maybe[int]:  #572 (line in Coconut source)
    """
    findIndex :: (a -> Bool) -> [a] -> Maybe Int
    """  #575 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(next, {1: nothing}, 2, ())))((map)(Just, findIndices(pred, xs)))  # type: ignore  #576 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #572 (line in Coconut source)


_coconut_typevar_A_52 = _coconut.typing.TypeVar("_coconut_typevar_A_52", infer_variance=True)  #579 (line in Coconut source)

@_coconut_tco  #579 (line in Coconut source)
def findIndices(pred: _coconut.typing.Callable[[_coconut_typevar_A_52], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_52]) -> _coconut.typing.Iterable[int]:  #579 (line in Coconut source)
    """
    findIndices :: (a -> Bool) -> [a] -> [Int]
    """  #582 (line in Coconut source)
    return _coconut_tail_call_of((map))(_coconut.operator.itemgetter((0)), (filter)(lambda ix: pred(ix[1]), enumerate(xs)))  #583 (line in Coconut source)


# Zipping and unzipping lists:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndices)  #579 (line in Coconut source)


_coconut_typevar_A_53 = _coconut.typing.TypeVar("_coconut_typevar_A_53", infer_variance=True)  #593 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #593 (line in Coconut source)

@_coconut_tco  #593 (line in Coconut source)
def zip(xs: _coconut.typing.Iterable[_coconut_typevar_A_53], ys: _coconut.typing.Iterable[_coconut_typevar_B_5]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_53, _coconut_typevar_B_5])]:  #593 (line in Coconut source)
    """
    zip :: [a] -> [b] -> [(a, b)]
    """  #596 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_zip)(xs, ys)  #597 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip)  #593 (line in Coconut source)


_coconut_typevar_A_54 = _coconut.typing.TypeVar("_coconut_typevar_A_54", infer_variance=True)  #600 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #600 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #600 (line in Coconut source)

@_coconut_tco  #600 (line in Coconut source)
def zip3(xs: _coconut.typing.Iterable[_coconut_typevar_A_54], ys: _coconut.typing.Iterable[_coconut_typevar_B_6], zs: _coconut.typing.Iterable[_coconut_typevar_C_0]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_54, _coconut_typevar_B_6, _coconut_typevar_C_0])]:  #600 (line in Coconut source)
    """
    zip3 :: [a] -> [b] -> [c] -> [(a, b, c)]
    """  #603 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_zip)(xs, ys, zs)  #604 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip3)  #600 (line in Coconut source)


@_coconut_tco  #607 (line in Coconut source)
def zipN(*xss: _coconut.typing.Iterable[T.Any]) -> T.Iterator[T.Tuple[T.Any, ...]]:  #607 (line in Coconut source)
    """
    zipN(xs1, xs2, ...) is zip, zip3, zip4, ... for any number of lists
    """  #610 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_zip)(*xss)  #611 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipN)  #607 (line in Coconut source)


zip4 = zip5 = zip6 = zip7 = zipN  #614 (line in Coconut source)


_coconut_typevar_A_55 = _coconut.typing.TypeVar("_coconut_typevar_A_55", infer_variance=True)  #617 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #617 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #617 (line in Coconut source)

@_coconut_tco  #617 (line in Coconut source)
def zipWith(func: _coconut.typing.Callable[[_coconut_typevar_A_55, _coconut_typevar_B_7], _coconut_typevar_C_1], xs: _coconut.typing.Iterable[_coconut_typevar_A_55], ys: _coconut.typing.Iterable[_coconut_typevar_B_7]) -> _coconut.typing.Iterable[_coconut_typevar_C_1]:  #617 (line in Coconut source)
    """
    zipWith :: (a -> b -> c) -> [a] -> [b] -> [c]
    """  #620 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_map)(func, xs, ys)  #621 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #617 (line in Coconut source)


_coconut_typevar_A_56 = _coconut.typing.TypeVar("_coconut_typevar_A_56", infer_variance=True)  #624 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #624 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #624 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #624 (line in Coconut source)

@_coconut_tco  #624 (line in Coconut source)
def zipWith3(func: _coconut.typing.Callable[[_coconut_typevar_A_56, _coconut_typevar_B_8, _coconut_typevar_C_2], _coconut_typevar_D_0], xs: _coconut.typing.Iterable[_coconut_typevar_A_56], ys: _coconut.typing.Iterable[_coconut_typevar_B_8], zs: _coconut.typing.Iterable[_coconut_typevar_C_2]) -> _coconut.typing.Iterable[_coconut_typevar_D_0]:  #624 (line in Coconut source)
    """
    zipWith3 :: (a -> b -> c -> d) -> [a] -> [b] -> [c] -> [d]
    """  #627 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_map)(func, xs, ys, zs)  #628 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith3)  #624 (line in Coconut source)


@_coconut_tco  #631 (line in Coconut source)
def zipWithN(func: _coconut.typing.Callable[..., T.Any], *xss: _coconut.typing.Iterable[T.Any]) -> T.Iterator[T.Any]:  #631 (line in Coconut source)
    """
    zipWithN(func, xs1, xs2, ...) is zipWith, zipWith3, ... for any number of lists
    """  #634 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_map)(func, *xss)  #635 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWithN)  #631 (line in Coconut source)


zipWith4 = zipWith5 = zipWith6 = zipWith7 = zipWithN  #638 (line in Coconut source)


_coconut_typevar_A_57 = _coconut.typing.TypeVar("_coconut_typevar_A_57", infer_variance=True)  #641 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #641 (line in Coconut source)

@_coconut_tco  #641 (line in Coconut source)
def unzip(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_57, _coconut_typevar_B_9])]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_57], _coconut.typing.Sequence[_coconut_typevar_B_9]]):  #641 (line in Coconut source)
    """
    unzip :: [(a, b)] -> ([a], [b])
    """  #644 (line in Coconut source)
    return _coconut_tail_call_of(unzipN)(pairs, 2)  # type: ignore  #645 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip)  #641 (line in Coconut source)


_coconut_typevar_A_58 = _coconut.typing.TypeVar("_coconut_typevar_A_58", infer_variance=True)  #648 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #648 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #648 (line in Coconut source)

@_coconut_tco  #648 (line in Coconut source)
def unzip3(triples: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_58, _coconut_typevar_B_10, _coconut_typevar_C_3])]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_58], _coconut.typing.Sequence[_coconut_typevar_B_10], _coconut.typing.Sequence[_coconut_typevar_C_3]]):  #648 (line in Coconut source)
    """
    unzip3 :: [(a, b, c)] -> ([a], [b], [c])
    """  #651 (line in Coconut source)
    return _coconut_tail_call_of(unzipN)(triples, 3)  # type: ignore  #652 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip3)  #648 (line in Coconut source)


def unzipN(tuples: _coconut.typing.Iterable[T.Tuple[T.Any, ...]], n: int) -> T.Tuple[T.List[T.Any], ...]:  #655 (line in Coconut source)
    """
    unzipN(tuples, n) is unzip, unzip3, ... for tuples of length n
    """  #658 (line in Coconut source)
    _coconut_where_items_9 = list(tuples)  #660 (line in Coconut source)


    return tuple((list(col) for col in zip(*_coconut_where_items_9))) if _coconut_where_items_9 else ([],) * n  #659 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzipN)  #655 (line in Coconut source)


unzip4 = _coconut_complex_partial(unzipN, {1: 4}, 2, ())  #663 (line in Coconut source)
unzip5 = _coconut_complex_partial(unzipN, {1: 5}, 2, ())  #664 (line in Coconut source)
unzip6 = _coconut_complex_partial(unzipN, {1: 6}, 2, ())  #665 (line in Coconut source)
unzip7 = _coconut_complex_partial(unzipN, {1: 7}, 2, ())  #666 (line in Coconut source)


# Functions on strings:


@_coconut_tco  #672 (line in Coconut source)
def lines(s: str) -> _coconut.typing.Sequence[str]:  #672 (line in Coconut source)
    """
    lines :: String -> [String]
    """  #675 (line in Coconut source)
    if s.endswith("\n"):  #676 (line in Coconut source)
        return s.split("\n")[:-1]  #676 (line in Coconut source)
    if s:  #676 (line in Coconut source)
        return _coconut_tail_call_of(s.split)("\n")  #676 (line in Coconut source)
    return []  #676 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lines)  #672 (line in Coconut source)


@_coconut_tco  #679 (line in Coconut source)
def words(s: str) -> _coconut.typing.Sequence[str]:  #679 (line in Coconut source)
    """
    words :: String -> [String]
    """  #682 (line in Coconut source)
    return _coconut_tail_call_of(s.split)()  #683 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(words)  #679 (line in Coconut source)


def unlines(strs: _coconut.typing.Iterable[str]) -> str:  #686 (line in Coconut source)
    """
    unlines :: [String] -> String
    """  #689 (line in Coconut source)
    return "".join((s + "\n" for s in strs))  #690 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unlines)  #686 (line in Coconut source)


def unwords(strs: _coconut.typing.Iterable[str]) -> str:  #693 (line in Coconut source)
    """
    unwords :: [String] -> String
    """  #696 (line in Coconut source)
    return " ".join(strs)  #697 (line in Coconut source)


# "Set" operations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unwords)  #693 (line in Coconut source)


_coconut_typevar_A_59 = _coconut.typing.TypeVar("_coconut_typevar_A_59", infer_variance=True)  #703 (line in Coconut source)

@_coconut_tco  #703 (line in Coconut source)
def nub(xs: _coconut.typing.Iterable[_coconut_typevar_A_59]) -> _coconut.typing.Iterable[_coconut_typevar_A_59]:  #703 (line in Coconut source)
    """
    nub :: Eq a => [a] -> [a]
    -- O(n^2), as in Haskell, since it only requires Eq (see nubOrd for O(n log n))
    """  #707 (line in Coconut source)
    return _coconut_tail_call_of(nubBy)((_coconut.operator.eq), xs)  #708 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nub)  #703 (line in Coconut source)


_coconut_typevar_A_60 = _coconut.typing.TypeVar("_coconut_typevar_A_60", infer_variance=True)  #711 (line in Coconut source)

@_coconut_tco  #711 (line in Coconut source)
def nubBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_60, _coconut_typevar_A_60], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_60]) -> _coconut.typing.Iterable[_coconut_typevar_A_60]:  #711 (line in Coconut source)
    """
    nubBy :: (a -> a -> Bool) -> [a] -> [a]
    """  #714 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, reduce(lambda seen, x: seen if _builtins.any((eq_func(y, x) for y in seen)) else seen + (x,), xs, ()))  # type: ignore  #715 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubBy)  #711 (line in Coconut source)


_coconut_typevar_A_61 = _coconut.typing.TypeVar("_coconut_typevar_A_61", infer_variance=True)  #718 (line in Coconut source)

@_coconut_tco  #718 (line in Coconut source)
def nubOrd(xs: _coconut.typing.Iterable[_coconut_typevar_A_61]) -> _coconut.typing.Iterable[_coconut_typevar_A_61]:  #718 (line in Coconut source)
    """
    import Data.Containers.ListUtils
    nubOrd :: Ord a => [a] -> [a]
    -- requires hashable elements
    """  #723 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, dict.fromkeys(xs))  #724 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubOrd)  #718 (line in Coconut source)


_coconut_typevar_A_62 = _coconut.typing.TypeVar("_coconut_typevar_A_62", infer_variance=True)  #727 (line in Coconut source)

@_coconut_tco  #727 (line in Coconut source)
def delete(x: _coconut_typevar_A_62, xs: _coconut.typing.Iterable[_coconut_typevar_A_62]) -> _coconut.typing.Sequence[_coconut_typevar_A_62]:  #727 (line in Coconut source)
    """
    delete :: Eq a => a -> [a] -> [a]
    """  #730 (line in Coconut source)
    return _coconut_tail_call_of(deleteBy)((_coconut.operator.eq), x, xs)  #731 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #727 (line in Coconut source)


_coconut_typevar_A_63 = _coconut.typing.TypeVar("_coconut_typevar_A_63", infer_variance=True)  #734 (line in Coconut source)

def deleteBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_63, _coconut_typevar_A_63], bool], x: _coconut_typevar_A_63, xs: _coconut.typing.Iterable[_coconut_typevar_A_63]) -> _coconut.typing.Sequence[_coconut_typevar_A_63]:  #734 (line in Coconut source)
    """
    deleteBy :: (a -> a -> Bool) -> a -> [a] -> [a]
    """  #737 (line in Coconut source)
    _coconut_where_items_10 = list(xs)  #739 (line in Coconut source)
    _coconut_where_i_0: _coconut.typing.Optional[int] = ((_coconut_complex_partial(next, {1: None}, 2, ()))((filter)(lambda j: eq_func(x, _coconut_where_items_10[j]), range(len(_coconut_where_items_10)))))  #740 (line in Coconut source)


    return _like(xs, _coconut_where_items_10[:_coconut_where_i_0] + _coconut_where_items_10[_coconut_where_i_0 + 1:]) if _coconut_where_i_0 is not None else _like(xs, _coconut_where_items_10)  #738 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteBy)  #734 (line in Coconut source)


_coconut_typevar_A_64 = _coconut.typing.TypeVar("_coconut_typevar_A_64", infer_variance=True)  #738 (line in Coconut source)

@_coconut_tco  #738 (line in Coconut source)
def difference(xs: _coconut.typing.Iterable[_coconut_typevar_A_64], ys: _coconut.typing.Iterable[_coconut_typevar_A_64]) -> _coconut.typing.Sequence[_coconut_typevar_A_64]:  #747 (line in Coconut source)
    """
    difference :: Eq a => [a] -> [a] -> [a]
    difference = (\\\\)
    """  #751 (line in Coconut source)
    return _coconut_tail_call_of(deleteFirstsBy)((_coconut.operator.eq), xs, ys)  #752 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(difference)  #747 (line in Coconut source)


_coconut_typevar_A_65 = _coconut.typing.TypeVar("_coconut_typevar_A_65", infer_variance=True)  #755 (line in Coconut source)

@_coconut_tco  #755 (line in Coconut source)
def deleteFirstsBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_65, _coconut_typevar_A_65], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_65], ys: _coconut.typing.Iterable[_coconut_typevar_A_65]) -> _coconut.typing.Sequence[_coconut_typevar_A_65]:  #755 (line in Coconut source)
    """
    deleteFirstsBy :: (a -> a -> Bool) -> [a] -> [a] -> [a]
    """  #758 (line in Coconut source)
    return _coconut_tail_call_of(foldl)(lambda acc, y: deleteBy(eq_func, y, acc), _like(xs, xs), ys)  #759 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteFirstsBy)  #755 (line in Coconut source)


_coconut_typevar_A_66 = _coconut.typing.TypeVar("_coconut_typevar_A_66", infer_variance=True)  #762 (line in Coconut source)

@_coconut_tco  #762 (line in Coconut source)
def union(xs: _coconut.typing.Iterable[_coconut_typevar_A_66], ys: _coconut.typing.Iterable[_coconut_typevar_A_66]) -> _coconut.typing.Sequence[_coconut_typevar_A_66]:  #762 (line in Coconut source)
    """
    union :: Eq a => [a] -> [a] -> [a]
    """  #765 (line in Coconut source)
    return _coconut_tail_call_of(unionBy)((_coconut.operator.eq), xs, ys)  #766 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #762 (line in Coconut source)


_coconut_typevar_A_67 = _coconut.typing.TypeVar("_coconut_typevar_A_67", infer_variance=True)  #769 (line in Coconut source)

def unionBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_67, _coconut_typevar_A_67], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_67], ys: _coconut.typing.Iterable[_coconut_typevar_A_67]) -> _coconut.typing.Sequence[_coconut_typevar_A_67]:  #769 (line in Coconut source)
    """
    unionBy :: (a -> a -> Bool) -> [a] -> [a] -> [a]
    """  #772 (line in Coconut source)
    _coconut_where_items_11 = list(xs)  #774 (line in Coconut source)


    return _like(xs, _coconut_where_items_11 + list(foldl(lambda acc, x: deleteBy(eq_func, x, acc), list(nubBy(eq_func, ys)), _coconut_where_items_11)))  #773 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionBy)  #769 (line in Coconut source)


_coconut_typevar_A_68 = _coconut.typing.TypeVar("_coconut_typevar_A_68", infer_variance=True)  #773 (line in Coconut source)

@_coconut_tco  #773 (line in Coconut source)
def intersect(xs: _coconut.typing.Iterable[_coconut_typevar_A_68], ys: _coconut.typing.Iterable[_coconut_typevar_A_68]) -> _coconut.typing.Sequence[_coconut_typevar_A_68]:  #777 (line in Coconut source)
    """
    intersect :: Eq a => [a] -> [a] -> [a]
    """  #780 (line in Coconut source)
    return _coconut_tail_call_of(intersectBy)((_coconut.operator.eq), xs, ys)  #781 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersect)  #777 (line in Coconut source)


_coconut_typevar_A_69 = _coconut.typing.TypeVar("_coconut_typevar_A_69", infer_variance=True)  #784 (line in Coconut source)

def intersectBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_69, _coconut_typevar_A_69], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_69], ys: _coconut.typing.Iterable[_coconut_typevar_A_69]) -> _coconut.typing.Sequence[_coconut_typevar_A_69]:  #784 (line in Coconut source)
    """
    intersectBy :: (a -> a -> Bool) -> [a] -> [a] -> [a]
    """  #787 (line in Coconut source)
    _coconut_where_others_0 = list(ys)  #789 (line in Coconut source)


# Ordered lists:


    return _like(xs, (filter)(lambda x: _builtins.any((eq_func(x, y) for y in _coconut_where_others_0)), xs))  #788 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectBy)  #784 (line in Coconut source)


_coconut_typevar_A_70 = _coconut.typing.TypeVar("_coconut_typevar_A_70", infer_variance=True)  #788 (line in Coconut source)

@_coconut_tco  #788 (line in Coconut source)
def sort(xs: _coconut.typing.Iterable[_coconut_typevar_A_70]) -> _coconut.typing.Sequence[_coconut_typevar_A_70]:  #795 (line in Coconut source)
    """
    sort :: Ord a => [a] -> [a]
    -- a stable sort, as in Haskell
    """  #799 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, sorted(xs))  # type: ignore  #800 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort)  #795 (line in Coconut source)


_coconut_typevar_A_71 = _coconut.typing.TypeVar("_coconut_typevar_A_71", infer_variance=True)  #803 (line in Coconut source)

@_coconut_tco  #803 (line in Coconut source)
def sortOn(key: _coconut.typing.Callable[[_coconut_typevar_A_71], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_71]) -> _coconut.typing.Sequence[_coconut_typevar_A_71]:  #803 (line in Coconut source)
    """
    sortOn :: Ord b => (a -> b) -> [a] -> [a]
    """  #806 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, sorted(xs, key=key))  #807 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortOn)  #803 (line in Coconut source)


_coconut_typevar_A_72 = _coconut.typing.TypeVar("_coconut_typevar_A_72", infer_variance=True)  #810 (line in Coconut source)

@_coconut_tco  #810 (line in Coconut source)
def sortBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_72, _coconut_typevar_A_72], Ordering], xs: _coconut.typing.Iterable[_coconut_typevar_A_72]) -> _coconut.typing.Sequence[_coconut_typevar_A_72]:  #810 (line in Coconut source)
    """
    sortBy :: (a -> a -> Ordering) -> [a] -> [a]
    """  #813 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, sorted(xs, key=_key_of(cmp)))  #814 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortBy)  #810 (line in Coconut source)


_coconut_typevar_A_73 = _coconut.typing.TypeVar("_coconut_typevar_A_73", infer_variance=True)  #817 (line in Coconut source)

@_coconut_tco  #817 (line in Coconut source)
def insert(x: _coconut_typevar_A_73, xs: _coconut.typing.Iterable[_coconut_typevar_A_73]) -> _coconut.typing.Sequence[_coconut_typevar_A_73]:  #817 (line in Coconut source)
    """
    insert :: Ord a => a -> [a] -> [a]
    """  #820 (line in Coconut source)
    return _coconut_tail_call_of(insertBy)(compare, x, xs)  # type: ignore  #821 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #817 (line in Coconut source)


_coconut_typevar_A_74 = _coconut.typing.TypeVar("_coconut_typevar_A_74", infer_variance=True)  #824 (line in Coconut source)

def insertBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_74, _coconut_typevar_A_74], Ordering], x: _coconut_typevar_A_74, xs: _coconut.typing.Iterable[_coconut_typevar_A_74]) -> _coconut.typing.Sequence[_coconut_typevar_A_74]:  #824 (line in Coconut source)
    """
    insertBy :: (a -> a -> Ordering) -> a -> [a] -> [a]
    """  #827 (line in Coconut source)
    _coconut_where_items_12 = list(xs)  #829 (line in Coconut source)
    _coconut_where_n_1 = ((len)((tuple)((takewhile)(lambda y: cmp(x, y) == gt, _coconut_where_items_12))))  #830 (line in Coconut source)


# Generalized functions:

    return _like(xs, _coconut_where_items_12[:_coconut_where_n_1] + [x,] + _coconut_where_items_12[_coconut_where_n_1:])  #828 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertBy)  #824 (line in Coconut source)


genericLength = length  #840 (line in Coconut source)
genericTake = take  #841 (line in Coconut source)
genericDrop = drop  #842 (line in Coconut source)
genericSplitAt = splitAt  #843 (line in Coconut source)
genericIndex = at  #844 (line in Coconut source)
genericReplicate = replicate  #845 (line in Coconut source)


_coconut_typevar_A_75 = _coconut.typing.TypeVar("_coconut_typevar_A_75", infer_variance=True)  #848 (line in Coconut source)

@_coconut_tco  #848 (line in Coconut source)
def compareLength(xs: _coconut.typing.Iterable[_coconut_typevar_A_75], n: int) -> Ordering:  #848 (line in Coconut source)
    """
    compareLength :: [a] -> Int -> Ordering
    -- compare(length(xs), n), but only looking at as much of xs as it has
    --  to (so xs can be infinite)
    """  #853 (line in Coconut source)
    return _coconut_tail_call_of(compare)(sum((1 for _ in _coconut_iter_getitem(xs, _coconut.slice(None, n + 1)))) if n >= 0 else 1, max(n, 0))  #854 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compareLength)  #848 (line in Coconut source)


_coconut_typevar_A_76 = _coconut.typing.TypeVar("_coconut_typevar_A_76", infer_variance=True)  #857 (line in Coconut source)

def inits1(xs: _coconut.typing.Iterable[_coconut_typevar_A_76]) -> T.List[T.Any]:  #857 (line in Coconut source)
    """
    inits1 :: [a] -> [NonEmpty a]
    -- the non-empty prefixes of xs
    """  #861 (line in Coconut source)
    from prelude.Data.List.NonEmpty import fromList  #862 (line in Coconut source)
    return [fromList(ys) for ys in inits(xs)[1:]]  #863 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inits1)  #857 (line in Coconut source)


_coconut_typevar_A_77 = _coconut.typing.TypeVar("_coconut_typevar_A_77", infer_variance=True)  #866 (line in Coconut source)

def tails1(xs: _coconut.typing.Iterable[_coconut_typevar_A_77]) -> T.List[T.Any]:  #866 (line in Coconut source)
    """
    tails1 :: [a] -> [NonEmpty a]
    -- the non-empty suffixes of xs
    """  #870 (line in Coconut source)
    from prelude.Data.List.NonEmpty import fromList  #871 (line in Coconut source)
    return [fromList(ys) for ys in tails(xs)[:-1]]  #872 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails1)  #866 (line in Coconut source)


__all__ = ["cons", "chain", "head", "last", "tail", "init", "uncons", "unsnoc", "singleton", "null", "length", "map", "reverse", "at", "atMaybe", "intersperse", "intercalate", "transpose", "subsequences", "permutations", "foldl", "foldl_", "foldl1", "foldl1_", "foldr", "foldr1", "concat", "concatMap", "and_", "or_", "any", "all", "sum", "product", "maximum", "minimum", "scanl", "scanl_", "scanl1", "scanr", "scanr1", "mapAccumL", "mapAccumR", "iterate", "iterate_", "repeat", "replicate", "cycle", "unfoldr", "take", "drop", "splitAt", "takeWhile", "dropWhile", "dropWhileEnd", "span", "break_", "stripPrefix", "stripSuffix", "group", "inits", "tails", "isPrefixOf", "isSuffixOf", "isInfixOf", "isSubsequenceOf", "elem", "notElem", "lookup", "find", "filter", "partition", "elemIndex", "elemIndices", "findIndex", "findIndices", "zip", "zip3", "zip4", "zip5", "zip6", "zip7", "zipN", "zipWith", "zipWith3", "zipWith4", "zipWith5", "zipWith6", "zipWith7", "zipWithN", "unzip", "unzip3", "unzip4", "unzip5", "unzip6", "unzip7", "unzipN", "lines", "words", "unlines", "unwords", "nub", "nubOrd", "delete", "difference", "union", "intersect", "sort", "sortOn", "sortBy", "insert", "insertBy", "nubBy", "deleteBy", "deleteFirstsBy", "unionBy", "intersectBy", "groupBy", "maximumBy", "minimumBy", "genericLength", "genericTake", "genericDrop", "genericSplitAt", "genericIndex", "genericReplicate", "compareLength", "inits1", "tails1"]  #875 (line in Coconut source)
