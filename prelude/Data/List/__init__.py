#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe7e0adbf

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../prelude-source/Data/List/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
import Data.List

Operations on lists. These accept any iterable, and, following Coconut's
conventions, return lazy iterators where Haskell's laziness matters (so that
they work on infinite lists), keep sequences as sequences where they can
(e.g. take(2, [1, 2, 3]) == [1, 2]), and otherwise return lists, except that
functions that rebuild a String from a String return a str. The functions that
return lists return lazy iterables (which can be iterated over more than once)
for something whose length isn't known, such as a filter or an infinite list,
if Haskell would give some of the result before the end of it: nub, group,
partition, span, tails, union, and so on.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #15 (line in Coconut source)
import builtins as _builtins  #16 (line in Coconut source)
from functools import cmp_to_key as _cmp_to_key  #17 (line in Coconut source)
from itertools import groupby as _groupby  #18 (line in Coconut source)


from prelude.base.types import _require_some  #21 (line in Coconut source)
from prelude.base.types import Ordering  #22 (line in Coconut source)
from prelude.base.types import lt  #22 (line in Coconut source)
from prelude.base.types import gt  #22 (line in Coconut source)
from prelude.base.types import compare  #22 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import nothing  #22 (line in Coconut source)
from prelude.base.types import maybe  #22 (line in Coconut source)
from prelude.base.indexing import atMaybe  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.base.foldable import is_finite  #33 (line in Coconut source)
from prelude.base.foldable import known_length  #33 (line in Coconut source)
from prelude.base.foldable import toList  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.base.foldable import foldl  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.base.foldable import foldr  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.base.foldable import foldl1  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.base.foldable import foldr1  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.base.foldable import foldl_  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.base.foldable import null  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.base.foldable import length  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.base.foldable import elem  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.base.foldable import notElem  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.base.foldable import sum  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.base.foldable import product  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.base.foldable import maximum  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.base.foldable import minimum  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.base.foldable import maximumBy  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.base.foldable import minimumBy  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.base.foldable import and_  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.base.foldable import or_  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.base.foldable import any  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.base.foldable import all  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.base.foldable import concat  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.base.foldable import concatMap  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.base.foldable import find  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.base.foldable import mapAccumL  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.base.foldable import mapAccumR  # NOQA (re-exported)  #34 (line in Coconut source)


# Python built-ins, before we shadow them
_builtin_map: T.Any = map  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)
_builtin_filter: T.Any = filter  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)
_builtin_zip: T.Any = zip  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)
_builtin_iterate: T.Any = iterate  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)
_builtin_cycle: T.Any = cycle  #68 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #68 (line in Coconut source)


def _like(xs: T.Any, items: _coconut.typing.Iterable[T.Any]) -> T.Any:  #71 (line in Coconut source)
    """A str if xs is a str, otherwise a list."""  #72 (line in Coconut source)
    return "".join(items) if (isinstance)(xs, str) else list(items)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_like)  #71 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def _built(xs: _coconut.typing.Iterable[T.Any], items: _coconut.typing.Iterable[T.Any]) -> T.Any:  #76 (line in Coconut source)
    """_like, but lazy if xs might be infinite."""  #77 (line in Coconut source)
    if is_finite(xs):  #78 (line in Coconut source)
        return _coconut_tail_call_of(_like)(xs, items)  #78 (line in Coconut source)
    return reiterable(items)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_built)  #76 (line in Coconut source)


def _built_all(xs: _coconut.typing.Iterable[T.Any], items: _coconut.typing.Iterable[T.Any]) -> T.Any:  #81 (line in Coconut source)
    """A list of items, but lazy if xs might be infinite."""  #82 (line in Coconut source)
    return list(items) if is_finite(xs) else reiterable(items)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_built_all)  #81 (line in Coconut source)


def _built_up_to(size: int, xs: _coconut.typing.Iterable[T.Any], items: _coconut.typing.Iterable[T.Any]) -> T.Any:  #86 (line in Coconut source)
    """A list of items, but lazy if xs has more than size elements."""  #87 (line in Coconut source)
    _coconut_where_n_0 = known_length(xs)  #89 (line in Coconut source)


    return reiterable(items) if _coconut_where_n_0 is None or _coconut_where_n_0 > size else list(items)  #88 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_built_up_to)  #86 (line in Coconut source)


def _ordering_to_int(o: Ordering) -> int:  #92 (line in Coconut source)
    return -1 if o == lt else 1 if o == gt else 0  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ordering_to_int)  #92 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #96 (line in Coconut source)

@_coconut_tco  #96 (line in Coconut source)
def _key_of(cmp: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], Ordering]) -> _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]:  #96 (line in Coconut source)
    return _coconut_tail_call_of(_cmp_to_key)(lambda x, y: _ordering_to_int(cmp(x, y)))  # type: ignore  #97 (line in Coconut source)


# Basic functions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key_of)  #96 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #103 (line in Coconut source)

def cons(x: _coconut_typevar_A_1, xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> _coconut.typing.Iterable[_coconut_typevar_A_1]:  #103 (line in Coconut source)
    """
    cons :: a -> [a] -> [a]
    cons = (:)
    """  #107 (line in Coconut source)
    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (x,), _coconut_eager_thunk(lambda: xs))))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #103 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #111 (line in Coconut source)

def chain(xs: _coconut.typing.Iterable[_coconut_typevar_A_2], ys: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> _coconut.typing.Iterable[_coconut_typevar_A_2]:  #111 (line in Coconut source)
    """
    chain :: [a] -> [a] -> [a]
    chain = (++)
    -- the result is a lazy iterator, unless both are strs
    """  #116 (line in Coconut source)
    return xs + ys if (isinstance)(xs, str) and (isinstance)(ys, str) else _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: xs), _coconut_eager_thunk(lambda: ys))))  # type: ignore  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chain)  #111 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #120 (line in Coconut source)

@_coconut_tco  #120 (line in Coconut source)
def head(xs: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> _coconut_typevar_A_3:  #120 (line in Coconut source)
    """
    head :: [a] -> a
    """  #123 (line in Coconut source)
    _coconut_where_first_0: T.Any = next(iter(xs), _missing)  #125 (line in Coconut source)


    if _coconut_where_first_0 is _missing:  #124 (line in Coconut source)
        return _coconut_tail_call_of(_require_some)("head")  #124 (line in Coconut source)
    return _coconut_where_first_0  #124 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #120 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #128 (line in Coconut source)

@_coconut_tco  #128 (line in Coconut source)
def last(xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> _coconut_typevar_A_4:  #128 (line in Coconut source)
    """
    last :: [a] -> a
    """  #131 (line in Coconut source)
    if known_length(xs) == 0:  #132 (line in Coconut source)
        return _coconut_tail_call_of(_require_some)("last")  #132 (line in Coconut source)
    return _coconut_iter_getitem(xs, -1)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #128 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #135 (line in Coconut source)
def tail(xs: _coconut.typing.Iterable[_coconut_typevar_A_5]) -> _coconut.typing.Iterable[_coconut_typevar_A_5]:  #135 (line in Coconut source)
    """
    tail :: [a] -> [a]
    -- lazy if xs is, in which case the tail of an empty xs is empty
    """  #139 (line in Coconut source)
    if known_length(xs) == 0:  #140 (line in Coconut source)
        return _coconut_tail_call_of(_require_some)("tail")  #140 (line in Coconut source)
    return _coconut_iter_getitem(xs, _coconut.slice(1, None))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tail)  #135 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #143 (line in Coconut source)

@_coconut_tco  #143 (line in Coconut source)
def init(xs: _coconut.typing.Iterable[_coconut_typevar_A_6]) -> _coconut.typing.Iterable[_coconut_typevar_A_6]:  #143 (line in Coconut source)
    """
    init :: [a] -> [a]
    -- lazy if xs is, in which case the init of an empty xs is empty
    """  #147 (line in Coconut source)
    if known_length(xs) == 0:  #148 (line in Coconut source)
        return _coconut_tail_call_of(_require_some)("init")  #148 (line in Coconut source)
    return _coconut_iter_getitem(xs, _coconut.slice(None, -1))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(init)  #143 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #151 (line in Coconut source)

@_coconut_tco  #151 (line in Coconut source)
def uncons(xs: _coconut.typing.Iterable[_coconut_typevar_A_7]) -> Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut.typing.Iterable[_coconut_typevar_A_7]])]:  #151 (line in Coconut source)
    """
    uncons :: [a] -> Maybe (a, [a])
    """  #154 (line in Coconut source)
# (the rest can be used more than once, even if xs is an iterator)
    items: T.Any = xs if is_finite(xs) else reiterable(xs)  #156 (line in Coconut source)
    if null(items):  #157 (line in Coconut source)
        return nothing  #157 (line in Coconut source)
    return _coconut_tail_call_of(Just)((head(items), _coconut_iter_getitem(items, _coconut.slice(1, None))))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncons)  #151 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #160 (line in Coconut source)

@_coconut_tco  #160 (line in Coconut source)
def unsnoc(xs: _coconut.typing.Iterable[_coconut_typevar_A_8]) -> Maybe[(_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_8], _coconut_typevar_A_8])]:  #160 (line in Coconut source)
    """
    unsnoc :: [a] -> Maybe ([a], a)
    """  #163 (line in Coconut source)
    items = list(xs)  #164 (line in Coconut source)
    if items:  #165 (line in Coconut source)
        return _coconut_tail_call_of(Just)((items[:-1], items[-1]))  #165 (line in Coconut source)
    return nothing  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsnoc)  #160 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #168 (line in Coconut source)

def singleton(x: _coconut_typevar_A_9) -> _coconut.typing.Sequence[_coconut_typevar_A_9]:  #168 (line in Coconut source)
    """
    singleton :: a -> [a]
    """  #171 (line in Coconut source)
    return [x,]  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #168 (line in Coconut source)


if TYPE_CHECKING:  #175 (line in Coconut source)
    _coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #175 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #175 (line in Coconut source)
    @_coconut.typing.overload  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    def map(func: _coconut.typing.Callable[[_coconut_typevar_A_10], _coconut_typevar_B_0], xs: _coconut.typing.Iterable[_coconut_typevar_A_10]) -> _coconut.typing.Iterable[_coconut_typevar_B_0]:  #175 (line in Coconut source)
        """
    map :: (a -> b) -> [a] -> [b]
    -- the result is a lazy Coconut map, which supports len and indexing
    --  whenever xs does; as with Python's map, more lists give the function
    --  more arguments (Haskell's zipWith)
    """  #175 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #175 (line in Coconut source)
    @_coconut.typing.overload  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    def map(func: _coconut.typing.Callable[..., _coconut_typevar_B_0], xs: _coconut.typing.Iterable[T.Any], ys: _coconut.typing.Iterable[T.Any], *more: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[_coconut_typevar_B_0]:  #175 (line in Coconut source)
        """
    map :: (a -> b) -> [a] -> [b]
    -- the result is a lazy Coconut map, which supports len and indexing
    --  whenever xs does; as with Python's map, more lists give the function
    --  more arguments (Haskell's zipWith)
    """  #175 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    def map(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #175 (line in Coconut source)
        """
    map :: (a -> b) -> [a] -> [b]
    -- the result is a lazy Coconut map, which supports len and indexing
    --  whenever xs does; as with Python's map, more lists give the function
    --  more arguments (Haskell's zipWith)
    """  #175 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #175 (line in Coconut source)
else:  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    @_coconut_match_params('0 func, *xss')  #181 (line in Coconut source)
    def map(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #175 (line in Coconut source)
        """
    map :: (a -> b) -> [a] -> [b]
    -- the result is a lazy Coconut map, which supports len and indexing
    --  whenever xs does; as with Python's map, more lists give the function
    --  more arguments (Haskell's zipWith)
    """  #175 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #175 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #175 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #175 (line in Coconut source)
        if not _coconut_match_check_0:  #184 (line in Coconut source)
            if TYPE_CHECKING:  #184 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #184 (line in Coconut source)
                _coconut_match_set_name_xss = _coconut_sentinel  #184 (line in Coconut source)
                func = _coconut_sentinel  #184 (line in Coconut source)
                xss = _coconut_sentinel  #184 (line in Coconut source)
            if _coconut_match_args_len >= 1 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #184 (line in Coconut source)
                _coconut_match_set_name_xss = _coconut_match_args[1:]  #184 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #184 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_0  #184 (line in Coconut source)
                if not _coconut_match_kwargs:  #184 (line in Coconut source)
                    _coconut_match_check_0 = True  #184 (line in Coconut source)
            if _coconut_match_check_0:  #184 (line in Coconut source)
                func = _coconut_match_set_name_func  #184 (line in Coconut source)
                xss = _coconut_match_set_name_xss  #184 (line in Coconut source)

                return _coconut_tail_call_of(_builtin_map)(func, *xss)  #184 (line in Coconut source)



        if _coconut_match_check_0 is False:  #175 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\map[A, B]:', _coconut_match_args, _coconut_match_kwargs)  #175 (line in Coconut source)




_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #187 (line in Coconut source)

@_coconut_tco  #187 (line in Coconut source)
def reverse(xs: _coconut.typing.Iterable[_coconut_typevar_A_11]) -> _coconut.typing.Iterable[_coconut_typevar_A_11]:  #187 (line in Coconut source)
    """
    reverse :: [a] -> [a]
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, reversed(list(xs)))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverse)  #187 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #194 (line in Coconut source)

def at(xs: _coconut.typing.Iterable[_coconut_typevar_A_12], n: int) -> _coconut_typevar_A_12:  #194 (line in Coconut source)
    """
    at :: [a] -> Int -> a
    at = (!!)
    """  #198 (line in Coconut source)
    if n < 0:  #199 (line in Coconut source)
        raise IndexError("Prelude.!!: negative index")  #200 (line in Coconut source)
    return _coconut_iter_getitem(xs, n)  #201 (line in Coconut source)


# List transformations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(at)  #194 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #207 (line in Coconut source)

@_coconut_tco  #207 (line in Coconut source)
def intersperse(sep: _coconut_typevar_A_13, xs: _coconut.typing.Iterable[_coconut_typevar_A_13]) -> _coconut.typing.Iterable[_coconut_typevar_A_13]:  #207 (line in Coconut source)
    """
    intersperse :: a -> [a] -> [a]
    """  #210 (line in Coconut source)
    _coconut_where_items_0 = (  #212 (line in Coconut source)
        _coconut_iter_getitem(((flatten)(  #215 (line in Coconut source)
        (map)(lambda x: (sep, x),  #214 (line in Coconut source)
        xs))), (_coconut.slice(1, None))))  #213 (line in Coconut source)


    if (isinstance)(xs, str):  #211 (line in Coconut source)
        return _coconut_tail_call_of(_like)(xs, _coconut_where_items_0)  #211 (line in Coconut source)
    return _coconut_where_items_0  #211 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperse)  #207 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #220 (line in Coconut source)

@_coconut_tco  #220 (line in Coconut source)
def intercalate(sep: _coconut.typing.Iterable[_coconut_typevar_A_14], xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_14]]) -> _coconut.typing.Iterable[_coconut_typevar_A_14]:  #220 (line in Coconut source)
    """
    intercalate :: [a] -> [[a]] -> [a]
    -- the result is a str if sep is a str
    """  #224 (line in Coconut source)
    if (isinstance)(sep, str):  #225 (line in Coconut source)
        return _coconut_tail_call_of(sep.join)(xss)  # type: ignore  #226 (line in Coconut source)
    return (  #227 (line in Coconut source)
        (flatten)(  #232 (line in Coconut source)
        _coconut_iter_getitem(((flatten)(  #230 (line in Coconut source)
        (map)(lambda xs: (sep, xs),  #229 (line in Coconut source)
        xss))), (_coconut.slice(1, None)))))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intercalate)  #220 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #236 (line in Coconut source)

@_coconut_tco  #236 (line in Coconut source)
def transpose(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_15]]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_15]]:  #236 (line in Coconut source)
    """
    transpose :: [[a]] -> [[a]]
    -- rows may have different lengths, as in Haskell
    """  #240 (line in Coconut source)
    columns = (map)(lambda row: [x for x in row if x is not _missing], zip_longest(*xss, fillvalue=_missing))  #241 (line in Coconut source)
    return _coconut_tail_call_of(_built_all)(columns, columns)  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transpose)  #236 (line in Coconut source)


_missing = sentinel("_missing")  #245 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #248 (line in Coconut source)

@_coconut_tco  #248 (line in Coconut source)
def subsequences(xs: _coconut.typing.Iterable[_coconut_typevar_A_16]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_16]]:  #248 (line in Coconut source)
    """
    subsequences :: [a] -> [[a]]
    -- in the same order as Haskell's (lazily for more than 20 elements,
    --  which have over a million)
    """  #253 (line in Coconut source)
    return _coconut_tail_call_of(_built_up_to)(20, xs, (map)(_coconut_partial(_like, xs), (flatten)((map)(_coconut.operator.itemgetter((1)), scan(_with_added, xs, ([[],], [[],]))))))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subsequences)  #248 (line in Coconut source)


def _with_added(acc: T.Any, x: T.Any) -> T.Any:  #257 (line in Coconut source)
    """The subsequences so far, and the ones among them that end in x."""  #258 (line in Coconut source)
    seen = acc[0]  #259 (line in Coconut source)
    added = [ys + [x,] for ys in seen]  #260 (line in Coconut source)
    return (seen + added, added)  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_added)  #257 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #264 (line in Coconut source)

@_coconut_tco  #264 (line in Coconut source)
def permutations(xs: _coconut.typing.Iterable[_coconut_typevar_A_17]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_17]]:  #264 (line in Coconut source)
    """
    permutations :: [a] -> [[a]]
    -- in the same order as Haskell's (lazily for more than 9 elements,
    --  which have millions)
    """  #269 (line in Coconut source)
    return _coconut_tail_call_of(_built_up_to)(9, xs, (map)(_coconut_partial(_like, xs), _all_perms(list(xs))))  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(permutations)  #264 (line in Coconut source)


def _all_perms(xs: T.List[T.Any]) -> _coconut.typing.Iterable[T.List[T.Any]]:  #273 (line in Coconut source)
    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: [xs,], lambda: _perms(xs, []))))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_perms)  #273 (line in Coconut source)


if TYPE_CHECKING:  #276 (line in Coconut source)
    def _perms(ts: T.List[T.Any], before: T.List[T.Any]) -> _coconut.typing.Iterable[T.List[T.Any]]:  #276 (line in Coconut source)
        """The permutations that move an element of ts to somewhere among the ones before it, which are given reversed."""  #276 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #276 (line in Coconut source)
else:  #276 (line in Coconut source)
    @_coconut_match_params('1 ts, before', {"ts": 'T.List[T.Any]', "before": 'T.List[T.Any]', "return": '_coconut.typing.Iterable[T.List[T.Any]]'})  #276 (line in Coconut source)
    def _perms(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #276 (line in Coconut source)
        """The permutations that move an element of ts to somewhere among the ones before it, which are given reversed."""  #276 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #276 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #276 (line in Coconut source)

        if TYPE_CHECKING:  #276 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #276 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #276 (line in Coconut source)
        if not _coconut_match_check_1:  #279 (line in Coconut source)
            if _coconut_match_args_len == 2:  #279 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #279 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 0):  #279 (line in Coconut source)
                    if not _coconut_match_kwargs:  #279 (line in Coconut source)
                        _coconut_match_check_1 = True  #279 (line in Coconut source)
            if _coconut_match_check_1:  #279 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #279 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _perms:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #279 (line in Coconut source)

                return ()  #279 (line in Coconut source)

        if not _coconut_match_check_1:  #280 (line in Coconut source)
            if TYPE_CHECKING:  #280 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #280 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #280 (line in Coconut source)
                _coconut_match_set_name_ts = _coconut_sentinel  #280 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_sentinel  #280 (line in Coconut source)
                t = _coconut_sentinel  #280 (line in Coconut source)
                ts = _coconut_sentinel  #280 (line in Coconut source)
                before = _coconut_sentinel  #280 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("before" in _coconut_match_kwargs)):  #280 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #280 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("before")  #280 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) >= 1):  #280 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_2[0]  #280 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_match_temp_3  #280 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut.list(_coconut_match_temp_2)[1:]  #280 (line in Coconut source)
                    _coconut_match_set_name_ts = _coconut_match_temp_4  #280 (line in Coconut source)
                    if not _coconut_match_kwargs:  #280 (line in Coconut source)
                        _coconut_match_check_1 = True  #280 (line in Coconut source)
            if _coconut_match_check_1:  #280 (line in Coconut source)
                t = _coconut_match_set_name_t  #280 (line in Coconut source)
                ts = _coconut_match_set_name_ts  #280 (line in Coconut source)
                before = _coconut_match_set_name_before  #280 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #280 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _perms:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #280 (line in Coconut source)

                return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in  #281 (line in Coconut source)
                    (lambda: (  #280 (line in Coconut source)
                    ys[:i] + [t,] + ys[i:] + ts for ys in _all_perms(before) for i in range(len(ys))),  #281 (line in Coconut source)
                    lambda: _perms(ts, [t,] + before))))  #282 (line in Coconut source)


# Reducing lists (folds):


        if _coconut_match_check_1 is False:  #276 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _perms:', _coconut_match_args, _coconut_match_kwargs)  #276 (line in Coconut source)




foldl1_ = foldl1  #287 (line in Coconut source)


# Building lists:


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #293 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #293 (line in Coconut source)

def scanl(func: _coconut.typing.Callable[[_coconut_typevar_B_1, _coconut_typevar_A_18], _coconut_typevar_B_1], init: _coconut_typevar_B_1, xs: _coconut.typing.Iterable[_coconut_typevar_A_18]) -> _coconut.typing.Iterable[_coconut_typevar_B_1]:  #293 (line in Coconut source)
    """
    scanl :: (b -> a -> b) -> b -> [a] -> [b]
    """  #296 (line in Coconut source)
    return scan(func, xs, init)  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl)  #293 (line in Coconut source)


scanl_ = scanl  #300 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #303 (line in Coconut source)

def scanl1(func: _coconut.typing.Callable[[_coconut_typevar_A_19, _coconut_typevar_A_19], _coconut_typevar_A_19], xs: _coconut.typing.Iterable[_coconut_typevar_A_19]) -> _coconut.typing.Iterable[_coconut_typevar_A_19]:  #303 (line in Coconut source)
    """
    scanl1 :: (a -> a -> a) -> [a] -> [a]
    """  #306 (line in Coconut source)
    return scan(func, xs)  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl1)  #303 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #310 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #310 (line in Coconut source)

def scanr(func: _coconut.typing.Callable[[_coconut_typevar_A_20, _coconut_typevar_B_2], _coconut_typevar_B_2], init: _coconut_typevar_B_2, xs: _coconut.typing.Iterable[_coconut_typevar_A_20]) -> _coconut.typing.Sequence[_coconut_typevar_B_2]:  #310 (line in Coconut source)
    """
    scanr :: (a -> b -> b) -> b -> [a] -> [b]
    """  #313 (line in Coconut source)
    return (  #314 (line in Coconut source)
        (list)(  #318 (line in Coconut source)
        (reversed)(  #317 (line in Coconut source)
        (list)(  #316 (line in Coconut source)
        scan(lambda acc, x: func(x, acc), reversed(list(xs)), init)))))  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr)  #310 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #322 (line in Coconut source)

def scanr1(func: _coconut.typing.Callable[[_coconut_typevar_A_21, _coconut_typevar_A_21], _coconut_typevar_A_21], xs: _coconut.typing.Iterable[_coconut_typevar_A_21]) -> _coconut.typing.Sequence[_coconut_typevar_A_21]:  #322 (line in Coconut source)
    """
    scanr1 :: (a -> a -> a) -> [a] -> [a]
    """  #325 (line in Coconut source)
    return (  #326 (line in Coconut source)
        (list)(  #330 (line in Coconut source)
        (reversed)(  #329 (line in Coconut source)
        (list)(  #328 (line in Coconut source)
        scan(lambda acc, x: func(x, acc), reversed(list(xs)))))))  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr1)  #322 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #334 (line in Coconut source)

@_coconut_tco  #334 (line in Coconut source)
def iterate(func: _coconut.typing.Callable[[_coconut_typevar_A_22], _coconut_typevar_A_22], x: _coconut_typevar_A_22) -> _coconut.typing.Iterable[_coconut_typevar_A_22]:  #334 (line in Coconut source)
    """
    iterate :: (a -> a) -> a -> [a]
    -- the result is Coconut's iterate, which is lazy and memoized
    """  #338 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_iterate)(func, x)  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterate)  #334 (line in Coconut source)


iterate_ = iterate  #342 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #345 (line in Coconut source)

@_coconut_tco  #345 (line in Coconut source)
def repeat(x: _coconut_typevar_A_23) -> _coconut.typing.Iterable[_coconut_typevar_A_23]:  #345 (line in Coconut source)
    """
    repeat :: a -> [a]
    -- Coconut's cycle of a single item (lazy, indexable, and reiterable)
    """  #349 (line in Coconut source)
    return _coconut_tail_call_of(cycle)((x,))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeat)  #345 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #353 (line in Coconut source)

def replicate(n: int, x: _coconut_typevar_A_24) -> _coconut.typing.Sequence[_coconut_typevar_A_24]:  #353 (line in Coconut source)
    """
    replicate :: Int -> a -> [a]
    """  #356 (line in Coconut source)
    return [x,] * max(n, 0)  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #353 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #360 (line in Coconut source)

@_coconut_tco  #360 (line in Coconut source)
def cycle(xs: _coconut.typing.Iterable[_coconut_typevar_A_25]) -> _coconut.typing.Iterable[_coconut_typevar_A_25]:  #360 (line in Coconut source)
    """
    cycle :: [a] -> [a]
    """  #363 (line in Coconut source)
    items = reiterable(xs)  #364 (line in Coconut source)
    if null(items):  #365 (line in Coconut source)
        _require_some("cycle")  #366 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_cycle)(items)  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cycle)  #360 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #370 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #370 (line in Coconut source)

@_coconut_tco  #370 (line in Coconut source)
def unfoldr(func: _coconut.typing.Callable[[_coconut_typevar_B_3], Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_26, _coconut_typevar_B_3])]], seed: _coconut_typevar_B_3) -> _coconut.typing.Iterable[_coconut_typevar_A_26]:  #370 (line in Coconut source)
    """
    unfoldr :: (b -> Maybe (a, b)) -> b -> [a]
    """  #373 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(lambda b: maybe(None, ident, func(b)), seed)  #374 (line in Coconut source)


# Sublists:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #370 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #380 (line in Coconut source)

def take(n: int, xs: _coconut.typing.Iterable[_coconut_typevar_A_27]) -> _coconut.typing.Iterable[_coconut_typevar_A_27]:  #380 (line in Coconut source)
    """
    take :: Int -> [a] -> [a]
    """  #383 (line in Coconut source)
    return _coconut_iter_getitem(xs, _coconut.slice(None, max(n, 0)))  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #380 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #387 (line in Coconut source)

def drop(n: int, xs: _coconut.typing.Iterable[_coconut_typevar_A_28]) -> _coconut.typing.Iterable[_coconut_typevar_A_28]:  #387 (line in Coconut source)
    """
    drop :: Int -> [a] -> [a]
    """  #390 (line in Coconut source)
    return _coconut_iter_getitem(xs, _coconut.slice(max(n, 0), None))  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #387 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #394 (line in Coconut source)

def splitAt(n: int, xs: _coconut.typing.Iterable[_coconut_typevar_A_29]) -> (_coconut.typing.Tuple[_coconut.typing.Iterable[_coconut_typevar_A_29], _coconut.typing.Iterable[_coconut_typevar_A_29]]):  #394 (line in Coconut source)
    """
    splitAt :: Int -> [a] -> ([a], [a])
    """  #397 (line in Coconut source)
    _coconut_where_items_1 = reiterable(xs)  #399 (line in Coconut source)


    return (take(n, _coconut_where_items_1), drop(n, _coconut_where_items_1))  #398 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #394 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #402 (line in Coconut source)

@_coconut_tco  #402 (line in Coconut source)
def takeWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_30], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_30]) -> _coconut.typing.Iterable[_coconut_typevar_A_30]:  #402 (line in Coconut source)
    """
    takeWhile :: (a -> Bool) -> [a] -> [a]
    """  #405 (line in Coconut source)
    _coconut_where_items_2 = takewhile(pred, xs)  #407 (line in Coconut source)


    if (isinstance)(xs, str):  #406 (line in Coconut source)
        return _coconut_tail_call_of(_like)(xs, _coconut_where_items_2)  #406 (line in Coconut source)
    return _coconut_where_items_2  #406 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #402 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #410 (line in Coconut source)

@_coconut_tco  #410 (line in Coconut source)
def dropWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_31], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_31]) -> _coconut.typing.Iterable[_coconut_typevar_A_31]:  #410 (line in Coconut source)
    """
    dropWhile :: (a -> Bool) -> [a] -> [a]
    """  #413 (line in Coconut source)
    _coconut_where_items_3 = dropwhile(pred, xs)  #415 (line in Coconut source)


    if (isinstance)(xs, str):  #414 (line in Coconut source)
        return _coconut_tail_call_of(_like)(xs, _coconut_where_items_3)  #414 (line in Coconut source)
    return _coconut_where_items_3  #414 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #410 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #418 (line in Coconut source)

@_coconut_tco  #418 (line in Coconut source)
def dropWhileEnd(pred: _coconut.typing.Callable[[_coconut_typevar_A_32], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_32]) -> _coconut.typing.Sequence[_coconut_typevar_A_32]:  #418 (line in Coconut source)
    """
    dropWhileEnd :: (a -> Bool) -> [a] -> [a]
    """  #421 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, (reversed)((list)(dropwhile(pred, reversed(list(xs))))))  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileEnd)  #418 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #425 (line in Coconut source)

def span(pred: _coconut.typing.Callable[[_coconut_typevar_A_33], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_33]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_33], _coconut.typing.Sequence[_coconut_typevar_A_33]]):  #425 (line in Coconut source)
    """
    span :: (a -> Bool) -> [a] -> ([a], [a])
    """  #428 (line in Coconut source)
    _coconut_where_items_4 = reiterable(xs)  #430 (line in Coconut source)


    return (_built(xs, takewhile(pred, _coconut_where_items_4)), _built(xs, dropwhile(pred, _coconut_where_items_4)))  #429 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #425 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #433 (line in Coconut source)

@_coconut_tco  #433 (line in Coconut source)
def break_(pred: _coconut.typing.Callable[[_coconut_typevar_A_34], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_34]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_34], _coconut.typing.Sequence[_coconut_typevar_A_34]]):  #433 (line in Coconut source)
    """
    break_ :: (a -> Bool) -> [a] -> ([a], [a])
    break_ = break
    """  #437 (line in Coconut source)
    return _coconut_tail_call_of(span)(lambda x: not pred(x), xs)  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(break_)  #433 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #441 (line in Coconut source)

@_coconut_tco  #441 (line in Coconut source)
def stripPrefix(prefix: _coconut.typing.Iterable[_coconut_typevar_A_35], xs: _coconut.typing.Iterable[_coconut_typevar_A_35]) -> Maybe[_coconut.typing.Iterable[_coconut_typevar_A_35]]:  #441 (line in Coconut source)
    """
    stripPrefix :: Eq a => [a] -> [a] -> Maybe [a]
    """  #444 (line in Coconut source)
    _coconut_where_items_5 = xs if (isinstance)(xs, str) else reiterable(xs)  #446 (line in Coconut source)


    if isPrefixOf(prefix, _coconut_where_items_5):  #445 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_built(xs, _coconut_iter_getitem(_coconut_where_items_5, _coconut.slice(length(prefix), None))))  #445 (line in Coconut source)
    return nothing  #445 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripPrefix)  #441 (line in Coconut source)


_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #449 (line in Coconut source)

def stripSuffix(suffix: _coconut.typing.Iterable[_coconut_typevar_A_36], xs: _coconut.typing.Iterable[_coconut_typevar_A_36]) -> Maybe[_coconut.typing.Iterable[_coconut_typevar_A_36]]:  #449 (line in Coconut source)
    """
    import Data.List (stripSuffix)  -- from the extra package
    stripSuffix :: Eq a => [a] -> [a] -> Maybe [a]
    """  #453 (line in Coconut source)
    return (fmap)(reverse, stripPrefix(reverse(suffix), reverse(xs)))  # type: ignore  #454 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripSuffix)  #449 (line in Coconut source)


_coconut_typevar_A_37 = _coconut.typing.TypeVar("_coconut_typevar_A_37", infer_variance=True)  #457 (line in Coconut source)

@_coconut_tco  #457 (line in Coconut source)
def group(xs: _coconut.typing.Iterable[_coconut_typevar_A_37]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_37]]:  #457 (line in Coconut source)
    """
    group :: Eq a => [a] -> [[a]]
    """  #460 (line in Coconut source)
    return _coconut_tail_call_of(groupBy)((_coconut.operator.eq), xs)  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group)  #457 (line in Coconut source)


_coconut_typevar_A_38 = _coconut.typing.TypeVar("_coconut_typevar_A_38", infer_variance=True)  #464 (line in Coconut source)

@_coconut_tco  #464 (line in Coconut source)
def groupBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_38, _coconut_typevar_A_38], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_38]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_38]]:  #464 (line in Coconut source)
    """
    groupBy :: (a -> a -> Bool) -> [a] -> [[a]]
    -- each element is compared to the first element of its group, as in Haskell
    """  #468 (line in Coconut source)
# (each x with the number and the first element of its group)
# (typed as Any, since there's no first element to start with)
    same: T.Any = eq_func  #471 (line in Coconut source)
    if TYPE_CHECKING:  #472 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_like(xs, map(_coconut.operator.itemgetter((2)), found))) for [_coconut_wildcard, found] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #474 (line in Coconut source)
    else:  #472 (line in Coconut source)
        @_coconut_tco  #472 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #472 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #472 (line in Coconut source)
            _coconut_match_check_2 = False  #472 (line in Coconut source)
            if TYPE_CHECKING:  #472 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_sentinel  #472 (line in Coconut source)
                found = _coconut_sentinel  #472 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #474 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #472 (line in Coconut source)
            if _coconut_match_args_len == 1:  #472 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #472 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #472 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_5[1]  #472 (line in Coconut source)
                    if not _coconut_match_kwargs:  #472 (line in Coconut source)
                        _coconut_match_check_2 = True  #472 (line in Coconut source)
            if _coconut_match_check_2:  #472 (line in Coconut source)
                found = _coconut_match_set_name_found  #472 (line in Coconut source)
            if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #472 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \') |> .$[1:] |> _groupby$(?, .[0]) |> map$(def ((_, found)) => _like(xs, map(.[2], found))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #472 (line in Coconut source)
            if _coconut_match_check_2 is False:  #472 (line in Coconut source)
                raise _coconut_FunctionMatchError(') |> .$[1:] |> _groupby$(?, .[0]) |> map$(def ((_, found)) => _like(xs, map(.[2], found))))', _coconut_match_args, _coconut_match_kwargs)  #472 (line in Coconut source)
            return _coconut_tail_call_of(_like)(xs, map(_coconut.operator.itemgetter((2)), found))  #474 (line in Coconut source)

    if TYPE_CHECKING:  #472 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0, x: ([((n, first, x) if n and same(first, x) else (n + 1, x, x)) for [n, first, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #473 (line in Coconut source)
    else:  #472 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0, x')  #472 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #472 (line in Coconut source)
            _coconut_match_check_3 = False  #472 (line in Coconut source)
            if TYPE_CHECKING:  #472 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #472 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_sentinel  #472 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #472 (line in Coconut source)
                n = _coconut_sentinel  #472 (line in Coconut source)
                first = _coconut_sentinel  #472 (line in Coconut source)
                x = _coconut_sentinel  #472 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #472 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #472 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #472 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #472 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #472 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 3):  #472 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_6[0]  #472 (line in Coconut source)
                    _coconut_match_set_name_first = _coconut_match_temp_6[1]  #472 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #472 (line in Coconut source)
                    if not _coconut_match_kwargs:  #472 (line in Coconut source)
                        _coconut_match_check_3 = True  #472 (line in Coconut source)
            if _coconut_match_check_3:  #472 (line in Coconut source)
                n = _coconut_match_set_name_n  #472 (line in Coconut source)
                first = _coconut_match_set_name_first  #472 (line in Coconut source)
                x = _coconut_match_set_name_x  #472 (line in Coconut source)
            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #472 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((n, first, _), x) => (n, first, x) if n and same(first, x) else (n + 1, x, x)), xs, (0, None, None),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #472 (line in Coconut source)
            if _coconut_match_check_3 is False:  #472 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def ((n, first, _), x) => (n, first, x) if n and same(first, x) else (n + 1, x, x)), xs, (0, None, None),', _coconut_match_args, _coconut_match_kwargs)  #472 (line in Coconut source)
            return (n, first, x) if n and same(first, x) else (n + 1, x, x)  #473 (line in Coconut source)

    return _coconut_tail_call_of(_built_all)(xs,  #472 (line in Coconut source)
        (map)(((lambda _coconut_lambda_arg_0: ([(_like(xs, map(_coconut.operator.itemgetter((2)), found))) for [_coconut_wildcard, found] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0), (_coconut_complex_partial(_groupby, {1: _coconut.operator.itemgetter((0))}, 2  #474 (line in Coconut source)
        , ()))(_coconut_iter_getitem((scan(  #472 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0, x: ([((n, first, x) if n and same(first, x) else (n + 1, x, x)) for [n, first, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), xs, (0, None, None))), (_coconut.slice(1, None))))))  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #464 (line in Coconut source)


_coconut_typevar_A_39 = _coconut.typing.TypeVar("_coconut_typevar_A_39", infer_variance=True)  #477 (line in Coconut source)

@_coconut_tco  #477 (line in Coconut source)
def inits(xs: _coconut.typing.Iterable[_coconut_typevar_A_39]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_39]]:  #477 (line in Coconut source)
    """
    inits :: [a] -> [[a]]
    """  #480 (line in Coconut source)
    if is_finite(xs):  #481 (line in Coconut source)
        items: T.Any = xs if (isinstance)(xs, (str, list)) else list(xs)  #482 (line in Coconut source)
        return [items[:n] for n in range(len(items) + 1)]  #483 (line in Coconut source)
    return _coconut_tail_call_of(_built_all)(xs, scan(lambda ys, x: ys + [x,], xs, []))  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inits)  #477 (line in Coconut source)


_coconut_typevar_A_40 = _coconut.typing.TypeVar("_coconut_typevar_A_40", infer_variance=True)  #487 (line in Coconut source)

@_coconut_tco  #487 (line in Coconut source)
def tails(xs: _coconut.typing.Iterable[_coconut_typevar_A_40]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_40]]:  #487 (line in Coconut source)
    """
    tails :: [a] -> [[a]]
    """  #490 (line in Coconut source)
    if is_finite(xs):  #491 (line in Coconut source)
        items: T.Any = xs if (isinstance)(xs, (str, list)) else list(xs)  #492 (line in Coconut source)
        return [items[n:] for n in range(len(items) + 1)]  #493 (line in Coconut source)
    longer = (takewhile)(lambda ys: not null(ys), _builtin_iterate(lambda ys: reiterable(_coconut_iter_getitem(ys, _coconut.slice(1, None))), reiterable(xs)))  #494 (line in Coconut source)
    return _coconut_tail_call_of(_built_all)(xs, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: longer), lambda: ([],)))))  #495 (line in Coconut source)


# Predicates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails)  #487 (line in Coconut source)


if TYPE_CHECKING:  #501 (line in Coconut source)
    _coconut_typevar_A_41 = _coconut.typing.TypeVar("_coconut_typevar_A_41", infer_variance=True)  #501 (line in Coconut source)
    @_coconut_tco  #501 (line in Coconut source)
    def isPrefixOf(prefix: _coconut.typing.Iterable[_coconut_typevar_A_41], xs: _coconut.typing.Iterable[_coconut_typevar_A_41]) -> bool:  #501 (line in Coconut source)
        """
    isPrefixOf :: Eq a => [a] -> [a] -> Bool
    """  #501 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #501 (line in Coconut source)
else:  #501 (line in Coconut source)
    @_coconut_tco  #501 (line in Coconut source)
    @_coconut_match_params('0 prefix, xs', {"return": 'bool'})  #504 (line in Coconut source)
    def isPrefixOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #501 (line in Coconut source)
        """
    isPrefixOf :: Eq a => [a] -> [a] -> Bool
    """  #501 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #501 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #501 (line in Coconut source)

        if TYPE_CHECKING:  #501 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #501 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #501 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #501 (line in Coconut source)
        if not _coconut_match_check_4:  #506 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #506 (line in Coconut source)
            if TYPE_CHECKING:  #506 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_sentinel  #506 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #506 (line in Coconut source)
                prefix = _coconut_sentinel  #506 (line in Coconut source)
                xs = _coconut_sentinel  #506 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("prefix" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #506 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("prefix")  #506 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #506 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_8, str):  #506 (line in Coconut source)
                    _coconut_match_set_name_prefix = _coconut_match_temp_8  #506 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_9, str):  #506 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_9  #506 (line in Coconut source)
                        if not _coconut_match_kwargs:  #506 (line in Coconut source)
                            _coconut_match_check_4 = True  #506 (line in Coconut source)
            if _coconut_match_check_4:  #506 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #506 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #506 (line in Coconut source)

                return _coconut_tail_call_of(xs.startswith)(prefix)  #506 (line in Coconut source)

        if not _coconut_match_check_4:  #507 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #507 (line in Coconut source)
            if TYPE_CHECKING:  #507 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #507 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_sentinel  #507 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #507 (line in Coconut source)
                prefix = _coconut_sentinel  #507 (line in Coconut source)
                xs = _coconut_sentinel  #507 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("prefix" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #507 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("prefix")  #507 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #507 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_match_temp_10  #507 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_11  #507 (line in Coconut source)
                if not _coconut_match_kwargs:  #507 (line in Coconut source)
                    _coconut_match_check_4 = True  #507 (line in Coconut source)
            if _coconut_match_check_4:  #507 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #507 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #507 (line in Coconut source)

                _coconut_where_items_6: T.Iterator[T.Any] = iter(xs)  #508 (line in Coconut source)


                return _coconut_tail_call_of(_builtins.all)((next(_coconut_where_items_6, _missing) == x for x in prefix))  #507 (line in Coconut source)


        if _coconut_match_check_4 is False:  #501 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def isPrefixOf[A]:', _coconut_match_args, _coconut_match_kwargs)  #501 (line in Coconut source)




if TYPE_CHECKING:  #511 (line in Coconut source)
    _coconut_typevar_A_42 = _coconut.typing.TypeVar("_coconut_typevar_A_42", infer_variance=True)  #511 (line in Coconut source)
    @_coconut_tco  #511 (line in Coconut source)
    def isSuffixOf(suffix: _coconut.typing.Iterable[_coconut_typevar_A_42], xs: _coconut.typing.Iterable[_coconut_typevar_A_42]) -> bool:  #511 (line in Coconut source)
        """
    isSuffixOf :: Eq a => [a] -> [a] -> Bool
    """  #511 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #511 (line in Coconut source)
else:  #511 (line in Coconut source)
    @_coconut_tco  #511 (line in Coconut source)
    @_coconut_match_params('0 suffix, xs', {"return": 'bool'})  #514 (line in Coconut source)
    def isSuffixOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #511 (line in Coconut source)
        """
    isSuffixOf :: Eq a => [a] -> [a] -> Bool
    """  #511 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #511 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #511 (line in Coconut source)

        if TYPE_CHECKING:  #511 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #511 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #511 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #511 (line in Coconut source)
        if not _coconut_match_check_5:  #516 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #516 (line in Coconut source)
            if TYPE_CHECKING:  #516 (line in Coconut source)
                _coconut_match_set_name_suffix = _coconut_sentinel  #516 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #516 (line in Coconut source)
                suffix = _coconut_sentinel  #516 (line in Coconut source)
                xs = _coconut_sentinel  #516 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("suffix" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #516 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("suffix")  #516 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #516 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_12, str):  #516 (line in Coconut source)
                    _coconut_match_set_name_suffix = _coconut_match_temp_12  #516 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_13, str):  #516 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_13  #516 (line in Coconut source)
                        if not _coconut_match_kwargs:  #516 (line in Coconut source)
                            _coconut_match_check_5 = True  #516 (line in Coconut source)
            if _coconut_match_check_5:  #516 (line in Coconut source)
                suffix = _coconut_match_set_name_suffix  #516 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #516 (line in Coconut source)

                return _coconut_tail_call_of(xs.endswith)(suffix)  #516 (line in Coconut source)

        if not _coconut_match_check_5:  #517 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #517 (line in Coconut source)
            if TYPE_CHECKING:  #517 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #517 (line in Coconut source)
                _coconut_match_set_name_suffix = _coconut_sentinel  #517 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #517 (line in Coconut source)
                suffix = _coconut_sentinel  #517 (line in Coconut source)
                xs = _coconut_sentinel  #517 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("suffix" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #517 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("suffix")  #517 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #517 (line in Coconut source)
                _coconut_match_set_name_suffix = _coconut_match_temp_14  #517 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_15  #517 (line in Coconut source)
                if not _coconut_match_kwargs:  #517 (line in Coconut source)
                    _coconut_match_check_5 = True  #517 (line in Coconut source)
            if _coconut_match_check_5:  #517 (line in Coconut source)
                suffix = _coconut_match_set_name_suffix  #517 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #517 (line in Coconut source)

                _coconut_where_items_7 = list(xs)  #518 (line in Coconut source)
# (enough of it to tell if it's longer)
                _coconut_where_end_0 = list(_coconut_iter_getitem(suffix, _coconut.slice(None, len(_coconut_where_items_7) + 1)))  #520 (line in Coconut source)


                return not _coconut_where_end_0 or _coconut_where_items_7[-len(_coconut_where_end_0):] == _coconut_where_end_0  #517 (line in Coconut source)


        if _coconut_match_check_5 is False:  #511 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def isSuffixOf[A]:', _coconut_match_args, _coconut_match_kwargs)  #511 (line in Coconut source)




if TYPE_CHECKING:  #523 (line in Coconut source)
    _coconut_typevar_A_43 = _coconut.typing.TypeVar("_coconut_typevar_A_43", infer_variance=True)  #523 (line in Coconut source)
    @_coconut_tco  #523 (line in Coconut source)
    def isInfixOf(needle: _coconut.typing.Iterable[_coconut_typevar_A_43], haystack: _coconut.typing.Iterable[_coconut_typevar_A_43]) -> bool:  #523 (line in Coconut source)
        """
    isInfixOf :: Eq a => [a] -> [a] -> Bool
    """  #523 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #523 (line in Coconut source)
else:  #523 (line in Coconut source)
    @_coconut_tco  #523 (line in Coconut source)
    @_coconut_match_params('0 needle, haystack', {"return": 'bool'})  #526 (line in Coconut source)
    def isInfixOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #523 (line in Coconut source)
        """
    isInfixOf :: Eq a => [a] -> [a] -> Bool
    """  #523 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #523 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #523 (line in Coconut source)

        if TYPE_CHECKING:  #523 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #523 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #523 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #523 (line in Coconut source)
        if not _coconut_match_check_6:  #528 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #528 (line in Coconut source)
            if TYPE_CHECKING:  #528 (line in Coconut source)
                _coconut_match_set_name_needle = _coconut_sentinel  #528 (line in Coconut source)
                _coconut_match_set_name_haystack = _coconut_sentinel  #528 (line in Coconut source)
                needle = _coconut_sentinel  #528 (line in Coconut source)
                haystack = _coconut_sentinel  #528 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("needle" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("haystack" in _coconut_match_kwargs)):  #528 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("needle")  #528 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("haystack")  #528 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_16, str):  #528 (line in Coconut source)
                    _coconut_match_set_name_needle = _coconut_match_temp_16  #528 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_17, str):  #528 (line in Coconut source)
                        _coconut_match_set_name_haystack = _coconut_match_temp_17  #528 (line in Coconut source)
                        if not _coconut_match_kwargs:  #528 (line in Coconut source)
                            _coconut_match_check_6 = True  #528 (line in Coconut source)
            if _coconut_match_check_6:  #528 (line in Coconut source)
                needle = _coconut_match_set_name_needle  #528 (line in Coconut source)
                haystack = _coconut_match_set_name_haystack  #528 (line in Coconut source)

                return needle in haystack  #528 (line in Coconut source)

        if not _coconut_match_check_6:  #529 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #529 (line in Coconut source)
            if TYPE_CHECKING:  #529 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #529 (line in Coconut source)
                _coconut_match_set_name_needle = _coconut_sentinel  #529 (line in Coconut source)
                _coconut_match_set_name_haystack = _coconut_sentinel  #529 (line in Coconut source)
                needle = _coconut_sentinel  #529 (line in Coconut source)
                haystack = _coconut_sentinel  #529 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("needle" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("haystack" in _coconut_match_kwargs)):  #529 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("needle")  #529 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("haystack")  #529 (line in Coconut source)
                _coconut_match_set_name_needle = _coconut_match_temp_18  #529 (line in Coconut source)
                _coconut_match_set_name_haystack = _coconut_match_temp_19  #529 (line in Coconut source)
                if not _coconut_match_kwargs:  #529 (line in Coconut source)
                    _coconut_match_check_6 = True  #529 (line in Coconut source)
            if _coconut_match_check_6:  #529 (line in Coconut source)
                needle = _coconut_match_set_name_needle  #529 (line in Coconut source)
                haystack = _coconut_match_set_name_haystack  #529 (line in Coconut source)

                return _coconut_tail_call_of((any))(_coconut_partial(isPrefixOf, reiterable(needle)), tails(haystack))  #529 (line in Coconut source)



        if _coconut_match_check_6 is False:  #523 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def isInfixOf[A]:', _coconut_match_args, _coconut_match_kwargs)  #523 (line in Coconut source)




_coconut_typevar_A_44 = _coconut.typing.TypeVar("_coconut_typevar_A_44", infer_variance=True)  #532 (line in Coconut source)

@_coconut_tco  #532 (line in Coconut source)
def isSubsequenceOf(xs: _coconut.typing.Iterable[_coconut_typevar_A_44], ys: _coconut.typing.Iterable[_coconut_typevar_A_44]) -> bool:  #532 (line in Coconut source)
    """
    isSubsequenceOf :: Eq a => [a] -> [a] -> Bool
    """  #535 (line in Coconut source)
    remaining = iter(ys)  #536 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.all)((x in remaining for x in xs))  #537 (line in Coconut source)


# Searching lists:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubsequenceOf)  #532 (line in Coconut source)


_coconut_typevar_A_45 = _coconut.typing.TypeVar("_coconut_typevar_A_45", infer_variance=True)  #543 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #543 (line in Coconut source)

def lookup(key: _coconut_typevar_A_45, assocs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_45, _coconut_typevar_B_4])]) -> Maybe[_coconut_typevar_B_4]:  #543 (line in Coconut source)
    """
    lookup :: Eq a => a -> [(a, b)] -> Maybe b
    """  #546 (line in Coconut source)
    return (next)((map)(lambda pair: Just(pair[1]), (filter)(lambda pair: pair[0] == key, assocs)), nothing)  # type: ignore  #547 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #543 (line in Coconut source)


_coconut_typevar_A_46 = _coconut.typing.TypeVar("_coconut_typevar_A_46", infer_variance=True)  #550 (line in Coconut source)

@_coconut_tco  #550 (line in Coconut source)
def filter(pred: _coconut.typing.Optional[(_coconut.typing.Callable[[_coconut_typevar_A_46], bool])], xs: _coconut.typing.Iterable[_coconut_typevar_A_46]) -> _coconut.typing.Iterable[_coconut_typevar_A_46]:  #550 (line in Coconut source)
    """
    filter :: (a -> Bool) -> [a] -> [a]
    -- the result is lazy, unless xs is a str, in which case it's a str
    """  #554 (line in Coconut source)
    _coconut_where_items_8 = _builtin_filter(pred, xs)  #556 (line in Coconut source)


    if (isinstance)(xs, str):  #555 (line in Coconut source)
        return _coconut_tail_call_of(_like)(xs, _coconut_where_items_8)  #555 (line in Coconut source)
    return _coconut_where_items_8  #555 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #550 (line in Coconut source)


_coconut_typevar_A_47 = _coconut.typing.TypeVar("_coconut_typevar_A_47", infer_variance=True)  #559 (line in Coconut source)

def partition(pred: _coconut.typing.Callable[[_coconut_typevar_A_47], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_47]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_47], _coconut.typing.Sequence[_coconut_typevar_A_47]]):  #559 (line in Coconut source)
    """
    partition :: (a -> Bool) -> [a] -> ([a], [a])
    """  #562 (line in Coconut source)
    _coconut_where_items_9 = reiterable(xs)  #564 (line in Coconut source)


# Indexing lists:


    return (_built(xs, (filter)(pred, _coconut_where_items_9)), _built(xs, (filter)(lambda x: not pred(x), _coconut_where_items_9)))  #563 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #559 (line in Coconut source)


_coconut_typevar_A_48 = _coconut.typing.TypeVar("_coconut_typevar_A_48", infer_variance=True)  #570 (line in Coconut source)

@_coconut_tco  #570 (line in Coconut source)
def elemIndex(x: _coconut_typevar_A_48, xs: _coconut.typing.Iterable[_coconut_typevar_A_48]) -> Maybe[int]:  #570 (line in Coconut source)
    """
    elemIndex :: Eq a => a -> [a] -> Maybe Int
    """  #573 (line in Coconut source)
    return _coconut_tail_call_of(findIndex)(lambda y: y == x, xs)  #574 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndex)  #570 (line in Coconut source)


_coconut_typevar_A_49 = _coconut.typing.TypeVar("_coconut_typevar_A_49", infer_variance=True)  #577 (line in Coconut source)

@_coconut_tco  #577 (line in Coconut source)
def elemIndices(x: _coconut_typevar_A_49, xs: _coconut.typing.Iterable[_coconut_typevar_A_49]) -> _coconut.typing.Iterable[int]:  #577 (line in Coconut source)
    """
    elemIndices :: Eq a => a -> [a] -> [Int]
    """  #580 (line in Coconut source)
    return _coconut_tail_call_of(findIndices)(lambda y: y == x, xs)  #581 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndices)  #577 (line in Coconut source)


_coconut_typevar_A_50 = _coconut.typing.TypeVar("_coconut_typevar_A_50", infer_variance=True)  #584 (line in Coconut source)

def findIndex(pred: _coconut.typing.Callable[[_coconut_typevar_A_50], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_50]) -> Maybe[int]:  #584 (line in Coconut source)
    """
    findIndex :: (a -> Bool) -> [a] -> Maybe Int
    """  #587 (line in Coconut source)
    return (next)((map)(Just, findIndices(pred, xs)), nothing)  # type: ignore  #588 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #584 (line in Coconut source)


_coconut_typevar_A_51 = _coconut.typing.TypeVar("_coconut_typevar_A_51", infer_variance=True)  #591 (line in Coconut source)

@_coconut_tco  #591 (line in Coconut source)
def findIndices(pred: _coconut.typing.Callable[[_coconut_typevar_A_51], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_51]) -> _coconut.typing.Iterable[int]:  #591 (line in Coconut source)
    """
    findIndices :: (a -> Bool) -> [a] -> [Int]
    """  #594 (line in Coconut source)
    return _coconut_tail_call_of((map))(_coconut.operator.itemgetter((0)),  #595 (line in Coconut source)
        (filter)(lambda ix: pred(ix[1]),  #597 (line in Coconut source)
        enumerate(xs)))  #596 (line in Coconut source)


# Zipping and unzipping lists:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndices)  #591 (line in Coconut source)


if TYPE_CHECKING:  #605 (line in Coconut source)
    _coconut_typevar_A_52 = _coconut.typing.TypeVar("_coconut_typevar_A_52", infer_variance=True)  #605 (line in Coconut source)
    _coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #605 (line in Coconut source)
    @_coconut.typing.overload  #605 (line in Coconut source)
    @_coconut_tco  #605 (line in Coconut source)
    def zip(xs: _coconut.typing.Iterable[_coconut_typevar_A_52], ys: _coconut.typing.Iterable[_coconut_typevar_B_5]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_52, _coconut_typevar_B_5])]:  #605 (line in Coconut source)
        """
    zip :: [a] -> [b] -> [(a, b)]
    -- as with Python's zip, any number of lists will do (see zip3)
    """  #605 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #605 (line in Coconut source)
    @_coconut.typing.overload  #605 (line in Coconut source)
    @_coconut_tco  #605 (line in Coconut source)
    def zip(*xss: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[T.Tuple[T.Any, ...]]:  #605 (line in Coconut source)
        """
    zip :: [a] -> [b] -> [(a, b)]
    -- as with Python's zip, any number of lists will do (see zip3)
    """  #605 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #605 (line in Coconut source)
    @_coconut_tco  #605 (line in Coconut source)
    def zip(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #605 (line in Coconut source)
        """
    zip :: [a] -> [b] -> [(a, b)]
    -- as with Python's zip, any number of lists will do (see zip3)
    """  #605 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #605 (line in Coconut source)
else:  #605 (line in Coconut source)
    @_coconut_tco  #605 (line in Coconut source)
    @_coconut_match_params('0 *xss')  #609 (line in Coconut source)
    def zip(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #605 (line in Coconut source)
        """
    zip :: [a] -> [b] -> [(a, b)]
    -- as with Python's zip, any number of lists will do (see zip3)
    """  #605 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #605 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #605 (line in Coconut source)

        if not _coconut_match_check_7:  #612 (line in Coconut source)
            if TYPE_CHECKING:  #612 (line in Coconut source)
                _coconut_match_set_name_xss = _coconut_sentinel  #612 (line in Coconut source)
                xss = _coconut_sentinel  #612 (line in Coconut source)
            _coconut_match_set_name_xss = _coconut_match_args[0:]  #612 (line in Coconut source)
            if not _coconut_match_kwargs:  #612 (line in Coconut source)
                _coconut_match_check_7 = True  #612 (line in Coconut source)
            if _coconut_match_check_7:  #612 (line in Coconut source)
                xss = _coconut_match_set_name_xss  #612 (line in Coconut source)

                return _coconut_tail_call_of(_builtin_zip)(*xss)  #612 (line in Coconut source)



        if _coconut_match_check_7 is False:  #605 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\zip[A, B]:', _coconut_match_args, _coconut_match_kwargs)  #605 (line in Coconut source)




_coconut_typevar_A_53 = _coconut.typing.TypeVar("_coconut_typevar_A_53", infer_variance=True)  #615 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #615 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #615 (line in Coconut source)

@_coconut_tco  #615 (line in Coconut source)
def zip3(xs: _coconut.typing.Iterable[_coconut_typevar_A_53], ys: _coconut.typing.Iterable[_coconut_typevar_B_6], zs: _coconut.typing.Iterable[_coconut_typevar_C_0]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_53, _coconut_typevar_B_6, _coconut_typevar_C_0])]:  #615 (line in Coconut source)
    """
    zip3 :: [a] -> [b] -> [c] -> [(a, b, c)]
    """  #618 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_zip)(xs, ys, zs)  #619 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip3)  #615 (line in Coconut source)


@_coconut_tco  #622 (line in Coconut source)
def zipN(*xss: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[T.Tuple[T.Any, ...]]:  #622 (line in Coconut source)
    """
    zipN(xs1, xs2, ...) is zip, zip3, zip4, ... for any number of lists
    """  #625 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_zip)(*xss)  #626 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipN)  #622 (line in Coconut source)


zip4 = zip5 = zip6 = zip7 = zipN  #629 (line in Coconut source)


_coconut_typevar_A_54 = _coconut.typing.TypeVar("_coconut_typevar_A_54", infer_variance=True)  #632 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #632 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #632 (line in Coconut source)

@_coconut_tco  #632 (line in Coconut source)
def zipWith(func: _coconut.typing.Callable[[_coconut_typevar_A_54, _coconut_typevar_B_7], _coconut_typevar_C_1], xs: _coconut.typing.Iterable[_coconut_typevar_A_54], ys: _coconut.typing.Iterable[_coconut_typevar_B_7]) -> _coconut.typing.Iterable[_coconut_typevar_C_1]:  #632 (line in Coconut source)
    """
    zipWith :: (a -> b -> c) -> [a] -> [b] -> [c]
    """  #635 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_map)(func, xs, ys)  #636 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #632 (line in Coconut source)


_coconut_typevar_A_55 = _coconut.typing.TypeVar("_coconut_typevar_A_55", infer_variance=True)  #639 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #639 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #639 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #639 (line in Coconut source)

@_coconut_tco  #639 (line in Coconut source)
def zipWith3(func: _coconut.typing.Callable[[_coconut_typevar_A_55, _coconut_typevar_B_8, _coconut_typevar_C_2], _coconut_typevar_D_0], xs: _coconut.typing.Iterable[_coconut_typevar_A_55], ys: _coconut.typing.Iterable[_coconut_typevar_B_8], zs: _coconut.typing.Iterable[_coconut_typevar_C_2]) -> _coconut.typing.Iterable[_coconut_typevar_D_0]:  #639 (line in Coconut source)
    """
    zipWith3 :: (a -> b -> c -> d) -> [a] -> [b] -> [c] -> [d]
    """  #642 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_map)(func, xs, ys, zs)  #643 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith3)  #639 (line in Coconut source)


@_coconut_tco  #646 (line in Coconut source)
def zipWithN(func: _coconut.typing.Callable[..., T.Any], *xss: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[T.Any]:  #646 (line in Coconut source)
    """
    zipWithN(func, xs1, xs2, ...) is zipWith, zipWith3, ... for any number of lists
    """  #649 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_map)(func, *xss)  #650 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWithN)  #646 (line in Coconut source)


zipWith4 = zipWith5 = zipWith6 = zipWith7 = zipWithN  #653 (line in Coconut source)


_coconut_typevar_A_56 = _coconut.typing.TypeVar("_coconut_typevar_A_56", infer_variance=True)  #656 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #656 (line in Coconut source)

@_coconut_tco  #656 (line in Coconut source)
def unzip(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_56, _coconut_typevar_B_9])]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_56], _coconut.typing.Sequence[_coconut_typevar_B_9]]):  #656 (line in Coconut source)
    """
    unzip :: [(a, b)] -> ([a], [b])
    """  #659 (line in Coconut source)
    return _coconut_tail_call_of(unzipN)(pairs, 2)  # type: ignore  #660 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip)  #656 (line in Coconut source)


_coconut_typevar_A_57 = _coconut.typing.TypeVar("_coconut_typevar_A_57", infer_variance=True)  #663 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #663 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #663 (line in Coconut source)

@_coconut_tco  #663 (line in Coconut source)
def unzip3(triples: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_57, _coconut_typevar_B_10, _coconut_typevar_C_3])]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_57], _coconut.typing.Sequence[_coconut_typevar_B_10], _coconut.typing.Sequence[_coconut_typevar_C_3]]):  #663 (line in Coconut source)
    """
    unzip3 :: [(a, b, c)] -> ([a], [b], [c])
    """  #666 (line in Coconut source)
    return _coconut_tail_call_of(unzipN)(triples, 3)  # type: ignore  #667 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip3)  #663 (line in Coconut source)


def unzipN(tuples: _coconut.typing.Iterable[T.Tuple[T.Any, ...]], n: int) -> T.Tuple[T.List[T.Any], ...]:  #670 (line in Coconut source)
    """
    unzipN(tuples, n) is unzip, unzip3, ... for tuples of length n
    """  #673 (line in Coconut source)
    _coconut_where_items_10 = list(tuples)  #675 (line in Coconut source)


    return tuple((list(col) for col in zip(*_coconut_where_items_10))) if _coconut_where_items_10 else ([],) * n  #674 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzipN)  #670 (line in Coconut source)


unzip4 = _coconut_complex_partial(unzipN, {1: 4}, 2, ())  #678 (line in Coconut source)
unzip5 = _coconut_complex_partial(unzipN, {1: 5}, 2, ())  #679 (line in Coconut source)
unzip6 = _coconut_complex_partial(unzipN, {1: 6}, 2, ())  #680 (line in Coconut source)
unzip7 = _coconut_complex_partial(unzipN, {1: 7}, 2, ())  #681 (line in Coconut source)


# Functions on strings:


@_coconut_tco  #687 (line in Coconut source)
def lines(s: str) -> _coconut.typing.Sequence[str]:  #687 (line in Coconut source)
    """
    lines :: String -> [String]
    """  #690 (line in Coconut source)
    if s.endswith("\n"):  #691 (line in Coconut source)
        return s.split("\n")[:-1]  #691 (line in Coconut source)
    if s:  #691 (line in Coconut source)
        return _coconut_tail_call_of(s.split)("\n")  #691 (line in Coconut source)
    return []  #691 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lines)  #687 (line in Coconut source)


@_coconut_tco  #694 (line in Coconut source)
def words(s: str) -> _coconut.typing.Sequence[str]:  #694 (line in Coconut source)
    """
    words :: String -> [String]
    """  #697 (line in Coconut source)
    return _coconut_tail_call_of(s.split)()  #698 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(words)  #694 (line in Coconut source)


def unlines(strs: _coconut.typing.Iterable[str]) -> str:  #701 (line in Coconut source)
    """
    unlines :: [String] -> String
    """  #704 (line in Coconut source)
    return "".join((s + "\n" for s in strs))  #705 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unlines)  #701 (line in Coconut source)


def unwords(strs: _coconut.typing.Iterable[str]) -> str:  #708 (line in Coconut source)
    """
    unwords :: [String] -> String
    """  #711 (line in Coconut source)
    return " ".join(strs)  #712 (line in Coconut source)


# "Set" operations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unwords)  #708 (line in Coconut source)


_coconut_typevar_A_58 = _coconut.typing.TypeVar("_coconut_typevar_A_58", infer_variance=True)  #718 (line in Coconut source)

@_coconut_tco  #718 (line in Coconut source)
def nub(xs: _coconut.typing.Iterable[_coconut_typevar_A_58]) -> _coconut.typing.Iterable[_coconut_typevar_A_58]:  #718 (line in Coconut source)
    """
    nub :: Eq a => [a] -> [a]
    -- O(n^2), as in Haskell, since it only requires Eq (see nubOrd for O(n log n))
    """  #722 (line in Coconut source)
    return _coconut_tail_call_of(nubBy)((_coconut.operator.eq), xs)  #723 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nub)  #718 (line in Coconut source)


_coconut_typevar_A_59 = _coconut.typing.TypeVar("_coconut_typevar_A_59", infer_variance=True)  #726 (line in Coconut source)

@_coconut_tco  #726 (line in Coconut source)
def nubBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_59, _coconut_typevar_A_59], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_59]) -> _coconut.typing.Iterable[_coconut_typevar_A_59]:  #726 (line in Coconut source)
    """
    nubBy :: (a -> a -> Bool) -> [a] -> [a]
    """  #729 (line in Coconut source)
    if TYPE_CHECKING:  #730 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0, x: ([((seen, _missing) if _builtins.any((eq_func(y, x) for y in seen)) else (seen + (x,), x)) for [seen, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #731 (line in Coconut source)
    else:  #730 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0, x')  #730 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #730 (line in Coconut source)
            _coconut_match_check_8 = False  #730 (line in Coconut source)
            if TYPE_CHECKING:  #730 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_sentinel  #730 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #730 (line in Coconut source)
                seen = _coconut_sentinel  #730 (line in Coconut source)
                x = _coconut_sentinel  #730 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #730 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #730 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #730 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #730 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #730 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 2):  #730 (line in Coconut source)
                    _coconut_match_set_name_seen = _coconut_match_temp_20[0]  #730 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_21  #730 (line in Coconut source)
                    if not _coconut_match_kwargs:  #730 (line in Coconut source)
                        _coconut_match_check_8 = True  #730 (line in Coconut source)
            if _coconut_match_check_8:  #730 (line in Coconut source)
                seen = _coconut_match_set_name_seen  #730 (line in Coconut source)
                x = _coconut_match_set_name_x  #730 (line in Coconut source)
            if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #730 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((seen, _), x) => (seen, _missing) if _builtins.any(eq_func(y, x) for y in seen) else (seen + (x,), x)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #730 (line in Coconut source)
            if _coconut_match_check_8 is False:  #730 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def ((seen, _), x) => (seen, _missing) if _builtins.any(eq_func(y, x) for y in seen) else (seen + (x,), x)),', _coconut_match_args, _coconut_match_kwargs)  #730 (line in Coconut source)
            return (seen, _missing) if _builtins.any((eq_func(y, x) for y in seen)) else (seen + (x,), x)  #731 (line in Coconut source)

    return _coconut_tail_call_of(_built)(xs,  #730 (line in Coconut source)
        (filter)(lambda x: x is not _missing, (map)(_coconut.operator.itemgetter((1))  #734 (line in Coconut source)
        , scan(  #730 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0, x: ([((seen, _missing) if _builtins.any((eq_func(y, x) for y in seen)) else (seen + (x,), x)) for [seen, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)),  #731 (line in Coconut source)
        xs, ((),  #732 (line in Coconut source)
        _missing)))))  #734 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubBy)  #726 (line in Coconut source)


_coconut_typevar_A_60 = _coconut.typing.TypeVar("_coconut_typevar_A_60", infer_variance=True)  #737 (line in Coconut source)

@_coconut_tco  #737 (line in Coconut source)
def nubOrd(xs: _coconut.typing.Iterable[_coconut_typevar_A_60]) -> _coconut.typing.Iterable[_coconut_typevar_A_60]:  #737 (line in Coconut source)
    """
    import Data.Containers.ListUtils
    nubOrd :: Ord a => [a] -> [a]
    -- requires hashable elements
    """  #742 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, dict.fromkeys(xs))  #743 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubOrd)  #737 (line in Coconut source)


_coconut_typevar_A_61 = _coconut.typing.TypeVar("_coconut_typevar_A_61", infer_variance=True)  #746 (line in Coconut source)

@_coconut_tco  #746 (line in Coconut source)
def delete(x: _coconut_typevar_A_61, xs: _coconut.typing.Iterable[_coconut_typevar_A_61]) -> _coconut.typing.Sequence[_coconut_typevar_A_61]:  #746 (line in Coconut source)
    """
    delete :: Eq a => a -> [a] -> [a]
    """  #749 (line in Coconut source)
    return _coconut_tail_call_of(deleteBy)((_coconut.operator.eq), x, xs)  #750 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #746 (line in Coconut source)


_coconut_typevar_A_62 = _coconut.typing.TypeVar("_coconut_typevar_A_62", infer_variance=True)  #753 (line in Coconut source)

@_coconut_tco  #753 (line in Coconut source)
def deleteBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_62, _coconut_typevar_A_62], bool], x: _coconut_typevar_A_62, xs: _coconut.typing.Iterable[_coconut_typevar_A_62]) -> _coconut.typing.Sequence[_coconut_typevar_A_62]:  #753 (line in Coconut source)
    """
    deleteBy :: (a -> a -> Bool) -> a -> [a] -> [a]
    """  #756 (line in Coconut source)
    _coconut_where_items_11 = reiterable(xs)  #758 (line in Coconut source)
    _coconut_where_is_other_0 = lambda y: not eq_func(x, y)  #759 (line in Coconut source)


    return _coconut_tail_call_of(_built)(xs, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: takewhile(_coconut_where_is_other_0, _coconut_where_items_11), lambda: _coconut_iter_getitem(dropwhile(_coconut_where_is_other_0, _coconut_where_items_11), _coconut.slice(1, None))))))  #757 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteBy)  #753 (line in Coconut source)


_coconut_typevar_A_63 = _coconut.typing.TypeVar("_coconut_typevar_A_63", infer_variance=True)  #762 (line in Coconut source)

@_coconut_tco  #762 (line in Coconut source)
def difference(xs: _coconut.typing.Iterable[_coconut_typevar_A_63], ys: _coconut.typing.Iterable[_coconut_typevar_A_63]) -> _coconut.typing.Sequence[_coconut_typevar_A_63]:  #762 (line in Coconut source)
    """
    difference :: Eq a => [a] -> [a] -> [a]
    difference = (\\\\)
    """  #766 (line in Coconut source)
    return _coconut_tail_call_of(deleteFirstsBy)((_coconut.operator.eq), xs, ys)  #767 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(difference)  #762 (line in Coconut source)


_coconut_typevar_A_64 = _coconut.typing.TypeVar("_coconut_typevar_A_64", infer_variance=True)  #770 (line in Coconut source)

@_coconut_tco  #770 (line in Coconut source)
def deleteFirstsBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_64, _coconut_typevar_A_64], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_64], ys: _coconut.typing.Iterable[_coconut_typevar_A_64]) -> _coconut.typing.Sequence[_coconut_typevar_A_64]:  #770 (line in Coconut source)
    """
    deleteFirstsBy :: (a -> a -> Bool) -> [a] -> [a] -> [a]
    """  #773 (line in Coconut source)
    return _coconut_tail_call_of(foldl)(lambda acc, y: deleteBy(eq_func, y, acc), _built(xs, xs), ys)  #774 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteFirstsBy)  #770 (line in Coconut source)


_coconut_typevar_A_65 = _coconut.typing.TypeVar("_coconut_typevar_A_65", infer_variance=True)  #777 (line in Coconut source)

@_coconut_tco  #777 (line in Coconut source)
def union(xs: _coconut.typing.Iterable[_coconut_typevar_A_65], ys: _coconut.typing.Iterable[_coconut_typevar_A_65]) -> _coconut.typing.Sequence[_coconut_typevar_A_65]:  #777 (line in Coconut source)
    """
    union :: Eq a => [a] -> [a] -> [a]
    """  #780 (line in Coconut source)
    return _coconut_tail_call_of(unionBy)((_coconut.operator.eq), xs, ys)  #781 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #777 (line in Coconut source)


_coconut_typevar_A_66 = _coconut.typing.TypeVar("_coconut_typevar_A_66", infer_variance=True)  #784 (line in Coconut source)

@_coconut_tco  #784 (line in Coconut source)
def unionBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_66, _coconut_typevar_A_66], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_66], ys: _coconut.typing.Iterable[_coconut_typevar_A_66]) -> _coconut.typing.Sequence[_coconut_typevar_A_66]:  #784 (line in Coconut source)
    """
    unionBy :: (a -> a -> Bool) -> [a] -> [a] -> [a]
    """  #787 (line in Coconut source)
# (what's added is only worked out if the end of xs is reached)
    _coconut_where_items_12 = reiterable(xs)  #790 (line in Coconut source)


    return _coconut_tail_call_of(_built)(xs, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_where_items_12), lambda: foldl(lambda acc, x: deleteBy(eq_func, x, acc), nubBy(eq_func, ys), _coconut_where_items_12)))))  #789 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionBy)  #784 (line in Coconut source)


_coconut_typevar_A_67 = _coconut.typing.TypeVar("_coconut_typevar_A_67", infer_variance=True)  #793 (line in Coconut source)

@_coconut_tco  #793 (line in Coconut source)
def intersect(xs: _coconut.typing.Iterable[_coconut_typevar_A_67], ys: _coconut.typing.Iterable[_coconut_typevar_A_67]) -> _coconut.typing.Sequence[_coconut_typevar_A_67]:  #793 (line in Coconut source)
    """
    intersect :: Eq a => [a] -> [a] -> [a]
    """  #796 (line in Coconut source)
    return _coconut_tail_call_of(intersectBy)((_coconut.operator.eq), xs, ys)  #797 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersect)  #793 (line in Coconut source)


_coconut_typevar_A_68 = _coconut.typing.TypeVar("_coconut_typevar_A_68", infer_variance=True)  #800 (line in Coconut source)

@_coconut_tco  #800 (line in Coconut source)
def intersectBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_68, _coconut_typevar_A_68], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_68], ys: _coconut.typing.Iterable[_coconut_typevar_A_68]) -> _coconut.typing.Sequence[_coconut_typevar_A_68]:  #800 (line in Coconut source)
    """
    intersectBy :: (a -> a -> Bool) -> [a] -> [a] -> [a]
    """  #803 (line in Coconut source)
    _coconut_where_others_0 = reiterable(ys)  #805 (line in Coconut source)


# Ordered lists:


    return _coconut_tail_call_of(_built)(xs, (filter)(lambda x: _builtins.any((eq_func(x, y) for y in _coconut_where_others_0)), xs))  #804 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectBy)  #800 (line in Coconut source)


_coconut_typevar_A_69 = _coconut.typing.TypeVar("_coconut_typevar_A_69", infer_variance=True)  #811 (line in Coconut source)

@_coconut_tco  #811 (line in Coconut source)
def sort(xs: _coconut.typing.Iterable[_coconut_typevar_A_69]) -> _coconut.typing.Sequence[_coconut_typevar_A_69]:  #811 (line in Coconut source)
    """
    sort :: Ord a => [a] -> [a]
    -- a stable sort, as in Haskell
    """  #815 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, sorted(xs))  # type: ignore  #816 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort)  #811 (line in Coconut source)


_coconut_typevar_A_70 = _coconut.typing.TypeVar("_coconut_typevar_A_70", infer_variance=True)  #819 (line in Coconut source)

@_coconut_tco  #819 (line in Coconut source)
def sortOn(key: _coconut.typing.Callable[[_coconut_typevar_A_70], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_70]) -> _coconut.typing.Sequence[_coconut_typevar_A_70]:  #819 (line in Coconut source)
    """
    sortOn :: Ord b => (a -> b) -> [a] -> [a]
    """  #822 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, sorted(xs, key=key))  #823 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortOn)  #819 (line in Coconut source)


_coconut_typevar_A_71 = _coconut.typing.TypeVar("_coconut_typevar_A_71", infer_variance=True)  #826 (line in Coconut source)

@_coconut_tco  #826 (line in Coconut source)
def sortBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_71, _coconut_typevar_A_71], Ordering], xs: _coconut.typing.Iterable[_coconut_typevar_A_71]) -> _coconut.typing.Sequence[_coconut_typevar_A_71]:  #826 (line in Coconut source)
    """
    sortBy :: (a -> a -> Ordering) -> [a] -> [a]
    """  #829 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, sorted(xs, key=_key_of(cmp)))  #830 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortBy)  #826 (line in Coconut source)


_coconut_typevar_A_72 = _coconut.typing.TypeVar("_coconut_typevar_A_72", infer_variance=True)  #833 (line in Coconut source)

@_coconut_tco  #833 (line in Coconut source)
def insert(x: _coconut_typevar_A_72, xs: _coconut.typing.Iterable[_coconut_typevar_A_72]) -> _coconut.typing.Sequence[_coconut_typevar_A_72]:  #833 (line in Coconut source)
    """
    insert :: Ord a => a -> [a] -> [a]
    """  #836 (line in Coconut source)
    return _coconut_tail_call_of(insertBy)(compare, x, xs)  # type: ignore  #837 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #833 (line in Coconut source)


_coconut_typevar_A_73 = _coconut.typing.TypeVar("_coconut_typevar_A_73", infer_variance=True)  #840 (line in Coconut source)

@_coconut_tco  #840 (line in Coconut source)
def insertBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_73, _coconut_typevar_A_73], Ordering], x: _coconut_typevar_A_73, xs: _coconut.typing.Iterable[_coconut_typevar_A_73]) -> _coconut.typing.Sequence[_coconut_typevar_A_73]:  #840 (line in Coconut source)
    """
    insertBy :: (a -> a -> Ordering) -> a -> [a] -> [a]
    """  #843 (line in Coconut source)
    _coconut_where_items_13 = reiterable(xs)  #845 (line in Coconut source)
    _coconut_where_is_less_0 = lambda y: cmp(x, y) == gt  #846 (line in Coconut source)


# Generalized functions:

    return _coconut_tail_call_of(_built)(xs, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: takewhile(_coconut_where_is_less_0, _coconut_where_items_13), lambda: (x,), lambda: dropwhile(_coconut_where_is_less_0, _coconut_where_items_13)))))  #844 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertBy)  #840 (line in Coconut source)


genericLength = length  #851 (line in Coconut source)
genericTake = take  #852 (line in Coconut source)
genericDrop = drop  #853 (line in Coconut source)
genericSplitAt = splitAt  #854 (line in Coconut source)
genericIndex = at  #855 (line in Coconut source)
genericReplicate = replicate  #856 (line in Coconut source)


_coconut_typevar_A_74 = _coconut.typing.TypeVar("_coconut_typevar_A_74", infer_variance=True)  #859 (line in Coconut source)

@_coconut_tco  #859 (line in Coconut source)
def compareLength(xs: _coconut.typing.Iterable[_coconut_typevar_A_74], n: int) -> Ordering:  #859 (line in Coconut source)
    """
    compareLength :: [a] -> Int -> Ordering
    -- compare(length(xs), n), but only looking at as much of xs as it has
    --  to (so xs can be infinite)
    """  #864 (line in Coconut source)
    return _coconut_tail_call_of(compare)(sum((1 for _ in _coconut_iter_getitem(xs, _coconut.slice(None, n + 1)))) if n >= 0 else 1, max(n, 0))  #865 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compareLength)  #859 (line in Coconut source)


_coconut_typevar_A_75 = _coconut.typing.TypeVar("_coconut_typevar_A_75", infer_variance=True)  #868 (line in Coconut source)

@_coconut_tco  #868 (line in Coconut source)
def inits1(xs: _coconut.typing.Iterable[_coconut_typevar_A_75]) -> T.List[T.Any]:  #868 (line in Coconut source)
    """
    inits1 :: [a] -> [NonEmpty a]
    -- the non-empty prefixes of xs
    """  #872 (line in Coconut source)
    from prelude.Data.List.NonEmpty import fromList  #873 (line in Coconut source)
    return _coconut_tail_call_of(_built_all)(xs, (map)(fromList, _coconut_iter_getitem(inits(xs), _coconut.slice(1, None))))  #874 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inits1)  #868 (line in Coconut source)


_coconut_typevar_A_76 = _coconut.typing.TypeVar("_coconut_typevar_A_76", infer_variance=True)  #877 (line in Coconut source)

@_coconut_tco  #877 (line in Coconut source)
def tails1(xs: _coconut.typing.Iterable[_coconut_typevar_A_76]) -> T.List[T.Any]:  #877 (line in Coconut source)
    """
    tails1 :: [a] -> [NonEmpty a]
    -- the non-empty suffixes of xs
    """  #881 (line in Coconut source)
    from prelude.Data.List.NonEmpty import fromList  #882 (line in Coconut source)
    return _coconut_tail_call_of(_built_all)(xs, (map)(fromList, (filter)(lambda ys: not null(ys), tails(xs))))  #883 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails1)  #877 (line in Coconut source)


__all__ = [  #886 (line in Coconut source)
    "cons",  #887 (line in Coconut source)
    "chain",  #888 (line in Coconut source)
    "head",  #889 (line in Coconut source)
    "last",  #890 (line in Coconut source)
    "tail",  #891 (line in Coconut source)
    "init",  #892 (line in Coconut source)
    "uncons",  #893 (line in Coconut source)
    "unsnoc",  #894 (line in Coconut source)
    "singleton",  #895 (line in Coconut source)
    "null",  #896 (line in Coconut source)
    "length",  #897 (line in Coconut source)
    "map",  #898 (line in Coconut source)
    "reverse",  #899 (line in Coconut source)
    "at",  #900 (line in Coconut source)
    "atMaybe",  #901 (line in Coconut source)
    "intersperse",  #902 (line in Coconut source)
    "intercalate",  #903 (line in Coconut source)
    "transpose",  #904 (line in Coconut source)
    "subsequences",  #905 (line in Coconut source)
    "permutations",  #906 (line in Coconut source)
    "foldl",  #907 (line in Coconut source)
    "foldl_",  #908 (line in Coconut source)
    "foldl1",  #909 (line in Coconut source)
    "foldl1_",  #910 (line in Coconut source)
    "foldr",  #911 (line in Coconut source)
    "foldr1",  #912 (line in Coconut source)
    "concat",  #913 (line in Coconut source)
    "concatMap",  #914 (line in Coconut source)
    "and_",  #915 (line in Coconut source)
    "or_",  #916 (line in Coconut source)
    "any",  #917 (line in Coconut source)
    "all",  #918 (line in Coconut source)
    "sum",  #919 (line in Coconut source)
    "product",  #920 (line in Coconut source)
    "maximum",  #921 (line in Coconut source)
    "minimum",  #922 (line in Coconut source)
    "scanl",  #923 (line in Coconut source)
    "scanl_",  #924 (line in Coconut source)
    "scanl1",  #925 (line in Coconut source)
    "scanr",  #926 (line in Coconut source)
    "scanr1",  #927 (line in Coconut source)
    "mapAccumL",  #928 (line in Coconut source)
    "mapAccumR",  #929 (line in Coconut source)
    "iterate",  #930 (line in Coconut source)
    "iterate_",  #931 (line in Coconut source)
    "repeat",  #932 (line in Coconut source)
    "replicate",  #933 (line in Coconut source)
    "cycle",  #934 (line in Coconut source)
    "unfoldr",  #935 (line in Coconut source)
    "take",  #936 (line in Coconut source)
    "drop",  #937 (line in Coconut source)
    "splitAt",  #938 (line in Coconut source)
    "takeWhile",  #939 (line in Coconut source)
    "dropWhile",  #940 (line in Coconut source)
    "dropWhileEnd",  #941 (line in Coconut source)
    "span",  #942 (line in Coconut source)
    "break_",  #943 (line in Coconut source)
    "stripPrefix",  #944 (line in Coconut source)
    "stripSuffix",  #945 (line in Coconut source)
    "group",  #946 (line in Coconut source)
    "inits",  #947 (line in Coconut source)
    "tails",  #948 (line in Coconut source)
    "isPrefixOf",  #949 (line in Coconut source)
    "isSuffixOf",  #950 (line in Coconut source)
    "isInfixOf",  #951 (line in Coconut source)
    "isSubsequenceOf",  #952 (line in Coconut source)
    "elem",  #953 (line in Coconut source)
    "notElem",  #954 (line in Coconut source)
    "lookup",  #955 (line in Coconut source)
    "find",  #956 (line in Coconut source)
    "filter",  #957 (line in Coconut source)
    "partition",  #958 (line in Coconut source)
    "elemIndex",  #959 (line in Coconut source)
    "elemIndices",  #960 (line in Coconut source)
    "findIndex",  #961 (line in Coconut source)
    "findIndices",  #962 (line in Coconut source)
    "zip",  #963 (line in Coconut source)
    "zip3",  #964 (line in Coconut source)
    "zip4",  #965 (line in Coconut source)
    "zip5",  #966 (line in Coconut source)
    "zip6",  #967 (line in Coconut source)
    "zip7",  #968 (line in Coconut source)
    "zipN",  #969 (line in Coconut source)
    "zipWith",  #970 (line in Coconut source)
    "zipWith3",  #971 (line in Coconut source)
    "zipWith4",  #972 (line in Coconut source)
    "zipWith5",  #973 (line in Coconut source)
    "zipWith6",  #974 (line in Coconut source)
    "zipWith7",  #975 (line in Coconut source)
    "zipWithN",  #976 (line in Coconut source)
    "unzip",  #977 (line in Coconut source)
    "unzip3",  #978 (line in Coconut source)
    "unzip4",  #979 (line in Coconut source)
    "unzip5",  #980 (line in Coconut source)
    "unzip6",  #981 (line in Coconut source)
    "unzip7",  #982 (line in Coconut source)
    "unzipN",  #983 (line in Coconut source)
    "lines",  #984 (line in Coconut source)
    "words",  #985 (line in Coconut source)
    "unlines",  #986 (line in Coconut source)
    "unwords",  #987 (line in Coconut source)
    "nub",  #988 (line in Coconut source)
    "nubOrd",  #989 (line in Coconut source)
    "delete",  #990 (line in Coconut source)
    "difference",  #991 (line in Coconut source)
    "union",  #992 (line in Coconut source)
    "intersect",  #993 (line in Coconut source)
    "sort",  #994 (line in Coconut source)
    "sortOn",  #995 (line in Coconut source)
    "sortBy",  #996 (line in Coconut source)
    "insert",  #997 (line in Coconut source)
    "insertBy",  #998 (line in Coconut source)
    "nubBy",  #999 (line in Coconut source)
    "deleteBy",  #1000 (line in Coconut source)
    "deleteFirstsBy",  #1001 (line in Coconut source)
    "unionBy",  #1002 (line in Coconut source)
    "intersectBy",  #1003 (line in Coconut source)
    "groupBy",  #1004 (line in Coconut source)
    "maximumBy",  #1005 (line in Coconut source)
    "minimumBy",  #1006 (line in Coconut source)
    "genericLength",  #1007 (line in Coconut source)
    "genericTake",  #1008 (line in Coconut source)
    "genericDrop",  #1009 (line in Coconut source)
    "genericSplitAt",  #1010 (line in Coconut source)
    "genericIndex",  #1011 (line in Coconut source)
    "genericReplicate",  #1012 (line in Coconut source)
    "compareLength",  #1013 (line in Coconut source)
    "inits1",  #1014 (line in Coconut source)
    "tails1"]  #1015 (line in Coconut source)
