#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcbee8010

# Compiled with Coconut version 3.4.0-post_dev39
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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

        xss = (xs,)  #184 (line in Coconut source)
        return _builtin_map(func, *xss)  #184 (line in Coconut source)


    @_coconut.typing.overload  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    def map(func: _coconut.typing.Callable[..., _coconut_typevar_B_0], xs: _coconut.typing.Iterable[T.Any], ys: _coconut.typing.Iterable[T.Any], *more: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[_coconut_typevar_B_0]:  #175 (line in Coconut source)
        """
    map :: (a -> b) -> [a] -> [b]
    -- the result is a lazy Coconut map, which supports len and indexing
    --  whenever xs does; as with Python's map, more lists give the function
    --  more arguments (Haskell's zipWith)
    """  #175 (line in Coconut source)

        xss = ((xs, ys,) + more)  #184 (line in Coconut source)
        return _builtin_map(func, *xss)  #184 (line in Coconut source)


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
    columns = (map)(  #241 (line in Coconut source)
        lambda row: [x for x in row if x is not _missing],  #242 (line in Coconut source)
        zip_longest(*xss, fillvalue=_missing))  #241 (line in Coconut source)
    return _coconut_tail_call_of(_built_all)(columns, columns)  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transpose)  #236 (line in Coconut source)


_missing = sentinel("_missing")  #247 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #250 (line in Coconut source)

@_coconut_tco  #250 (line in Coconut source)
def subsequences(xs: _coconut.typing.Iterable[_coconut_typevar_A_16]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_16]]:  #250 (line in Coconut source)
    """
    subsequences :: [a] -> [[a]]
    -- in the same order as Haskell's (lazily for more than 20 elements,
    --  which have over a million)
    """  #255 (line in Coconut source)
    return _coconut_tail_call_of(_built_up_to)(  #256 (line in Coconut source)
        20,  #257 (line in Coconut source)
        xs,  #258 (line in Coconut source)
        (map)(_coconut_partial(_like, xs), (flatten)((map)(_coconut.operator.itemgetter((1)), scan(_with_added, xs, ([[],], [[],]))))))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subsequences)  #250 (line in Coconut source)


def _with_added(acc: T.Any, x: T.Any) -> T.Any:  #263 (line in Coconut source)
    """The subsequences so far, and the ones among them that end in x."""  #264 (line in Coconut source)
    seen = acc[0]  #265 (line in Coconut source)
    added = [ys + [x,] for ys in seen]  #266 (line in Coconut source)
    return (seen + added, added)  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_added)  #263 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #270 (line in Coconut source)

@_coconut_tco  #270 (line in Coconut source)
def permutations(xs: _coconut.typing.Iterable[_coconut_typevar_A_17]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_17]]:  #270 (line in Coconut source)
    """
    permutations :: [a] -> [[a]]
    -- in the same order as Haskell's (lazily for more than 9 elements,
    --  which have millions)
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(_built_up_to)(9, xs, (map)(_coconut_partial(_like, xs), _all_perms(list(xs))))  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(permutations)  #270 (line in Coconut source)


def _all_perms(xs: T.List[T.Any]) -> _coconut.typing.Iterable[T.List[T.Any]]:  #279 (line in Coconut source)
    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: [xs,], lambda: _perms(xs, []))))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_perms)  #279 (line in Coconut source)


if TYPE_CHECKING:  #282 (line in Coconut source)
    def _perms(ts: T.List[T.Any], before: T.List[T.Any]) -> _coconut.typing.Iterable[T.List[T.Any]]:  #282 (line in Coconut source)
        """The permutations that move an element of ts to somewhere among the ones before it, which are given reversed."""  #282 (line in Coconut source)

        if _coconut.isinstance(ts, _coconut.abc.Sequence) and _coconut.len(ts) == 0:  #285 (line in Coconut source)
            return ()  #285 (line in Coconut source)
        if _coconut.isinstance(ts, _coconut.abc.Sequence) and _coconut.len(ts) >= 1:  #286 (line in Coconut source)
            t = ts[0]  # pyright: ignore[reportGeneralTypeIssues]  #286 (line in Coconut source)
            _coconut_case_ts_0 = _coconut.list(ts)[1:]  #287 (line in Coconut source)
            return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in  #287 (line in Coconut source)
                (lambda: (  #286 (line in Coconut source)
                ys[:i] + [t,] + ys[i:] + _coconut_case_ts_0 for ys in _all_perms(before) for i in range(len(ys))),  #287 (line in Coconut source)
                lambda: _perms(_coconut_case_ts_0, [t,] + before))))  #288 (line in Coconut source)


# Reducing lists (folds):

        raise _coconut.NotImplementedError  #282 (line in Coconut source)
else:  #282 (line in Coconut source)
    @_coconut_match_params('1 ts, before', {"ts": 'T.List[T.Any]', "before": 'T.List[T.Any]', "return": '_coconut.typing.Iterable[T.List[T.Any]]'})  #282 (line in Coconut source)
    def _perms(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #282 (line in Coconut source)
        """The permutations that move an element of ts to somewhere among the ones before it, which are given reversed."""  #282 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #282 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #282 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #282 (line in Coconut source)
        if not _coconut_match_check_1:  #285 (line in Coconut source)
            if _coconut_match_args_len == 2:  #285 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #285 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 0):  #285 (line in Coconut source)
                    if not _coconut_match_kwargs:  #285 (line in Coconut source)
                        _coconut_match_check_1 = True  #285 (line in Coconut source)
            if _coconut_match_check_1:  #285 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #285 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _perms:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #285 (line in Coconut source)

                return ()  #285 (line in Coconut source)

        if not _coconut_match_check_1:  #286 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("before" in _coconut_match_kwargs)):  #286 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #286 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("before")  #286 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) >= 1):  #286 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_2[0]  #286 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_match_temp_3  #286 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut.list(_coconut_match_temp_2)[1:]  #286 (line in Coconut source)
                    _coconut_match_set_name_ts = _coconut_match_temp_4  #286 (line in Coconut source)
                    if not _coconut_match_kwargs:  #286 (line in Coconut source)
                        _coconut_match_check_1 = True  #286 (line in Coconut source)
            if _coconut_match_check_1:  #286 (line in Coconut source)
                t = _coconut_match_set_name_t  #286 (line in Coconut source)
                ts = _coconut_match_set_name_ts  #286 (line in Coconut source)
                before = _coconut_match_set_name_before  #286 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #286 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _perms:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #286 (line in Coconut source)

                return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in  #287 (line in Coconut source)
                    (lambda: (  #286 (line in Coconut source)
                    ys[:i] + [t,] + ys[i:] + ts for ys in _all_perms(before) for i in range(len(ys))),  #287 (line in Coconut source)
                    lambda: _perms(ts, [t,] + before))))  #288 (line in Coconut source)





        if _coconut_match_check_1 is False:  #282 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _perms:', _coconut_match_args, _coconut_match_kwargs)  #282 (line in Coconut source)




foldl1_ = foldl1  #293 (line in Coconut source)


# Building lists:


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #299 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #299 (line in Coconut source)

def scanl(func: _coconut.typing.Callable[[_coconut_typevar_B_1, _coconut_typevar_A_18], _coconut_typevar_B_1], init: _coconut_typevar_B_1, xs: _coconut.typing.Iterable[_coconut_typevar_A_18]) -> _coconut.typing.Iterable[_coconut_typevar_B_1]:  #299 (line in Coconut source)
    """
    scanl :: (b -> a -> b) -> b -> [a] -> [b]
    """  #302 (line in Coconut source)
    return scan(func, xs, init)  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl)  #299 (line in Coconut source)


scanl_ = scanl  #306 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #309 (line in Coconut source)

def scanl1(func: _coconut.typing.Callable[[_coconut_typevar_A_19, _coconut_typevar_A_19], _coconut_typevar_A_19], xs: _coconut.typing.Iterable[_coconut_typevar_A_19]) -> _coconut.typing.Iterable[_coconut_typevar_A_19]:  #309 (line in Coconut source)
    """
    scanl1 :: (a -> a -> a) -> [a] -> [a]
    """  #312 (line in Coconut source)
    return scan(func, xs)  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl1)  #309 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #316 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #316 (line in Coconut source)

def scanr(func: _coconut.typing.Callable[[_coconut_typevar_A_20, _coconut_typevar_B_2], _coconut_typevar_B_2], init: _coconut_typevar_B_2, xs: _coconut.typing.Iterable[_coconut_typevar_A_20]) -> _coconut.typing.Sequence[_coconut_typevar_B_2]:  #316 (line in Coconut source)
    """
    scanr :: (a -> b -> b) -> b -> [a] -> [b]
    """  #319 (line in Coconut source)
    return (  #320 (line in Coconut source)
        (list)(  #324 (line in Coconut source)
        (reversed)(  #323 (line in Coconut source)
        (list)(  #322 (line in Coconut source)
        scan(lambda acc, x: func(x, acc), reversed(list(xs)), init)))))  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr)  #316 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #328 (line in Coconut source)

def scanr1(func: _coconut.typing.Callable[[_coconut_typevar_A_21, _coconut_typevar_A_21], _coconut_typevar_A_21], xs: _coconut.typing.Iterable[_coconut_typevar_A_21]) -> _coconut.typing.Sequence[_coconut_typevar_A_21]:  #328 (line in Coconut source)
    """
    scanr1 :: (a -> a -> a) -> [a] -> [a]
    """  #331 (line in Coconut source)
    return (  #332 (line in Coconut source)
        (list)(  #336 (line in Coconut source)
        (reversed)(  #335 (line in Coconut source)
        (list)(  #334 (line in Coconut source)
        scan(lambda acc, x: func(x, acc), reversed(list(xs)))))))  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr1)  #328 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #340 (line in Coconut source)

@_coconut_tco  #340 (line in Coconut source)
def iterate(func: _coconut.typing.Callable[[_coconut_typevar_A_22], _coconut_typevar_A_22], x: _coconut_typevar_A_22) -> _coconut.typing.Iterable[_coconut_typevar_A_22]:  #340 (line in Coconut source)
    """
    iterate :: (a -> a) -> a -> [a]
    -- the result is Coconut's iterate, which is lazy and memoized
    """  #344 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_iterate)(func, x)  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterate)  #340 (line in Coconut source)


iterate_ = iterate  #348 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #351 (line in Coconut source)

@_coconut_tco  #351 (line in Coconut source)
def repeat(x: _coconut_typevar_A_23) -> _coconut.typing.Iterable[_coconut_typevar_A_23]:  #351 (line in Coconut source)
    """
    repeat :: a -> [a]
    -- Coconut's cycle of a single item (lazy, indexable, and reiterable)
    """  #355 (line in Coconut source)
    return _coconut_tail_call_of(cycle)((x,))  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeat)  #351 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #359 (line in Coconut source)

def replicate(n: int, x: _coconut_typevar_A_24) -> _coconut.typing.Sequence[_coconut_typevar_A_24]:  #359 (line in Coconut source)
    """
    replicate :: Int -> a -> [a]
    """  #362 (line in Coconut source)
    return [x,] * max(n, 0)  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #359 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #366 (line in Coconut source)

@_coconut_tco  #366 (line in Coconut source)
def cycle(xs: _coconut.typing.Iterable[_coconut_typevar_A_25]) -> _coconut.typing.Iterable[_coconut_typevar_A_25]:  #366 (line in Coconut source)
    """
    cycle :: [a] -> [a]
    """  #369 (line in Coconut source)
    items = reiterable(xs)  #370 (line in Coconut source)
    if null(items):  #371 (line in Coconut source)
        _require_some("cycle")  #372 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_cycle)(items)  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cycle)  #366 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #376 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #376 (line in Coconut source)

@_coconut_tco  #376 (line in Coconut source)
def unfoldr(func: _coconut.typing.Callable[[_coconut_typevar_B_3], Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_26, _coconut_typevar_B_3])]], seed: _coconut_typevar_B_3) -> _coconut.typing.Iterable[_coconut_typevar_A_26]:  #376 (line in Coconut source)
    """
    unfoldr :: (b -> Maybe (a, b)) -> b -> [a]
    """  #379 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(lambda b: maybe(None, ident, func(b)), seed)  #380 (line in Coconut source)


# Sublists:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #376 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #386 (line in Coconut source)

def take(n: int, xs: _coconut.typing.Iterable[_coconut_typevar_A_27]) -> _coconut.typing.Iterable[_coconut_typevar_A_27]:  #386 (line in Coconut source)
    """
    take :: Int -> [a] -> [a]
    """  #389 (line in Coconut source)
    return _coconut_iter_getitem(xs, _coconut.slice(None, max(n, 0)))  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #386 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #393 (line in Coconut source)

def drop(n: int, xs: _coconut.typing.Iterable[_coconut_typevar_A_28]) -> _coconut.typing.Iterable[_coconut_typevar_A_28]:  #393 (line in Coconut source)
    """
    drop :: Int -> [a] -> [a]
    """  #396 (line in Coconut source)
    return _coconut_iter_getitem(xs, _coconut.slice(max(n, 0), None))  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #393 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #400 (line in Coconut source)

def splitAt(n: int, xs: _coconut.typing.Iterable[_coconut_typevar_A_29]) -> (_coconut.typing.Tuple[_coconut.typing.Iterable[_coconut_typevar_A_29], _coconut.typing.Iterable[_coconut_typevar_A_29]]):  #400 (line in Coconut source)
    """
    splitAt :: Int -> [a] -> ([a], [a])
    """  #403 (line in Coconut source)
    _coconut_where_items_1 = reiterable(xs)  #405 (line in Coconut source)


    return (take(n, _coconut_where_items_1), drop(n, _coconut_where_items_1))  #404 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #400 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #408 (line in Coconut source)

@_coconut_tco  #408 (line in Coconut source)
def takeWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_30], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_30]) -> _coconut.typing.Iterable[_coconut_typevar_A_30]:  #408 (line in Coconut source)
    """
    takeWhile :: (a -> Bool) -> [a] -> [a]
    """  #411 (line in Coconut source)
    _coconut_where_items_2 = takewhile(pred, xs)  #413 (line in Coconut source)


    if (isinstance)(xs, str):  #412 (line in Coconut source)
        return _coconut_tail_call_of(_like)(xs, _coconut_where_items_2)  #412 (line in Coconut source)
    return _coconut_where_items_2  #412 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #408 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #416 (line in Coconut source)

@_coconut_tco  #416 (line in Coconut source)
def dropWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_31], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_31]) -> _coconut.typing.Iterable[_coconut_typevar_A_31]:  #416 (line in Coconut source)
    """
    dropWhile :: (a -> Bool) -> [a] -> [a]
    """  #419 (line in Coconut source)
    _coconut_where_items_3 = dropwhile(pred, xs)  #421 (line in Coconut source)


    if (isinstance)(xs, str):  #420 (line in Coconut source)
        return _coconut_tail_call_of(_like)(xs, _coconut_where_items_3)  #420 (line in Coconut source)
    return _coconut_where_items_3  #420 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #416 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #424 (line in Coconut source)

@_coconut_tco  #424 (line in Coconut source)
def dropWhileEnd(pred: _coconut.typing.Callable[[_coconut_typevar_A_32], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_32]) -> _coconut.typing.Sequence[_coconut_typevar_A_32]:  #424 (line in Coconut source)
    """
    dropWhileEnd :: (a -> Bool) -> [a] -> [a]
    """  #427 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, (reversed)((list)(dropwhile(pred, reversed(list(xs))))))  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileEnd)  #424 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #431 (line in Coconut source)

def span(pred: _coconut.typing.Callable[[_coconut_typevar_A_33], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_33]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_33], _coconut.typing.Sequence[_coconut_typevar_A_33]]):  #431 (line in Coconut source)
    """
    span :: (a -> Bool) -> [a] -> ([a], [a])
    """  #434 (line in Coconut source)
    _coconut_where_items_4 = reiterable(xs)  #436 (line in Coconut source)


    return (_built(xs, takewhile(pred, _coconut_where_items_4)), _built(xs, dropwhile(pred, _coconut_where_items_4)))  #435 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #431 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #439 (line in Coconut source)

@_coconut_tco  #439 (line in Coconut source)
def break_(pred: _coconut.typing.Callable[[_coconut_typevar_A_34], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_34]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_34], _coconut.typing.Sequence[_coconut_typevar_A_34]]):  #439 (line in Coconut source)
    """
    break_ :: (a -> Bool) -> [a] -> ([a], [a])
    break_ = break
    """  #443 (line in Coconut source)
    return _coconut_tail_call_of(span)(lambda x: not pred(x), xs)  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(break_)  #439 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #447 (line in Coconut source)

@_coconut_tco  #447 (line in Coconut source)
def stripPrefix(prefix: _coconut.typing.Iterable[_coconut_typevar_A_35], xs: _coconut.typing.Iterable[_coconut_typevar_A_35]) -> Maybe[_coconut.typing.Iterable[_coconut_typevar_A_35]]:  #447 (line in Coconut source)
    """
    stripPrefix :: Eq a => [a] -> [a] -> Maybe [a]
    """  #450 (line in Coconut source)
    _coconut_where_items_5 = xs if (isinstance)(xs, str) else reiterable(xs)  #452 (line in Coconut source)


    if isPrefixOf(prefix, _coconut_where_items_5):  #451 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_built(xs, _coconut_iter_getitem(_coconut_where_items_5, _coconut.slice(length(prefix), None))))  #451 (line in Coconut source)
    return nothing  #451 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripPrefix)  #447 (line in Coconut source)


_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #455 (line in Coconut source)

def stripSuffix(suffix: _coconut.typing.Iterable[_coconut_typevar_A_36], xs: _coconut.typing.Iterable[_coconut_typevar_A_36]) -> Maybe[_coconut.typing.Iterable[_coconut_typevar_A_36]]:  #455 (line in Coconut source)
    """
    import Data.List (stripSuffix)  -- from the extra package
    stripSuffix :: Eq a => [a] -> [a] -> Maybe [a]
    """  #459 (line in Coconut source)
    return (fmap)(reverse, stripPrefix(reverse(suffix), reverse(xs)))  # type: ignore  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripSuffix)  #455 (line in Coconut source)


_coconut_typevar_A_37 = _coconut.typing.TypeVar("_coconut_typevar_A_37", infer_variance=True)  #463 (line in Coconut source)

@_coconut_tco  #463 (line in Coconut source)
def group(xs: _coconut.typing.Iterable[_coconut_typevar_A_37]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_37]]:  #463 (line in Coconut source)
    """
    group :: Eq a => [a] -> [[a]]
    """  #466 (line in Coconut source)
    return _coconut_tail_call_of(groupBy)((_coconut.operator.eq), xs)  #467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group)  #463 (line in Coconut source)


_coconut_typevar_A_38 = _coconut.typing.TypeVar("_coconut_typevar_A_38", infer_variance=True)  #470 (line in Coconut source)

@_coconut_tco  #470 (line in Coconut source)
def groupBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_38, _coconut_typevar_A_38], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_38]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_38]]:  #470 (line in Coconut source)
    """
    groupBy :: (a -> a -> Bool) -> [a] -> [[a]]
    -- each element is compared to the first element of its group, as in Haskell
    """  #474 (line in Coconut source)
# (each x with the number and the first element of its group)
# (typed as Any, since there's no first element to start with)
    same: T.Any = eq_func  #477 (line in Coconut source)
    if TYPE_CHECKING:  #478 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_like(xs, map(_coconut.operator.itemgetter((2)), found))) for [_coconut_wildcard, found] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #480 (line in Coconut source)
    else:  #478 (line in Coconut source)
        @_coconut_tco  #478 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #478 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #478 (line in Coconut source)
            _coconut_match_check_2 = False  #478 (line in Coconut source)
            if TYPE_CHECKING:  #478 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_sentinel  #478 (line in Coconut source)
                found = _coconut_sentinel  #478 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #480 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #478 (line in Coconut source)
            if _coconut_match_args_len == 1:  #478 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #478 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #478 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_5[1]  #478 (line in Coconut source)
                    if not _coconut_match_kwargs:  #478 (line in Coconut source)
                        _coconut_match_check_2 = True  #478 (line in Coconut source)
            if _coconut_match_check_2:  #478 (line in Coconut source)
                found = _coconut_match_set_name_found  #478 (line in Coconut source)
            if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #478 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \') |> .$[1:] |> _groupby$(?, .[0]) |> map$(def ((_, found)) => _like(xs, map(.[2], found))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #478 (line in Coconut source)
            if _coconut_match_check_2 is False:  #478 (line in Coconut source)
                raise _coconut_FunctionMatchError(') |> .$[1:] |> _groupby$(?, .[0]) |> map$(def ((_, found)) => _like(xs, map(.[2], found))))', _coconut_match_args, _coconut_match_kwargs)  #478 (line in Coconut source)
            return _coconut_tail_call_of(_like)(xs, map(_coconut.operator.itemgetter((2)), found))  #480 (line in Coconut source)

    if TYPE_CHECKING:  #478 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0, x: ([((n, first, x) if n and same(first, x) else (n + 1, x, x)) for [n, first, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #479 (line in Coconut source)
    else:  #478 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0, x')  #478 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #478 (line in Coconut source)
            _coconut_match_check_3 = False  #478 (line in Coconut source)
            if TYPE_CHECKING:  #478 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #478 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_sentinel  #478 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #478 (line in Coconut source)
                n = _coconut_sentinel  #478 (line in Coconut source)
                first = _coconut_sentinel  #478 (line in Coconut source)
                x = _coconut_sentinel  #478 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #478 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #478 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #478 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #478 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #478 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 3):  #478 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_6[0]  #478 (line in Coconut source)
                    _coconut_match_set_name_first = _coconut_match_temp_6[1]  #478 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #478 (line in Coconut source)
                    if not _coconut_match_kwargs:  #478 (line in Coconut source)
                        _coconut_match_check_3 = True  #478 (line in Coconut source)
            if _coconut_match_check_3:  #478 (line in Coconut source)
                n = _coconut_match_set_name_n  #478 (line in Coconut source)
                first = _coconut_match_set_name_first  #478 (line in Coconut source)
                x = _coconut_match_set_name_x  #478 (line in Coconut source)
            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #478 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((n, first, _), x) => (n, first, x) if n and same(first, x) else (n + 1, x, x)), xs, (0, None, None),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #478 (line in Coconut source)
            if _coconut_match_check_3 is False:  #478 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def ((n, first, _), x) => (n, first, x) if n and same(first, x) else (n + 1, x, x)), xs, (0, None, None),', _coconut_match_args, _coconut_match_kwargs)  #478 (line in Coconut source)
            return (n, first, x) if n and same(first, x) else (n + 1, x, x)  #479 (line in Coconut source)

    return _coconut_tail_call_of(_built_all)(xs,  #478 (line in Coconut source)
        (map)(((lambda _coconut_lambda_arg_0: ([(_like(xs, map(_coconut.operator.itemgetter((2)), found))) for [_coconut_wildcard, found] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0), (_coconut_complex_partial(_groupby, {1: _coconut.operator.itemgetter((0))}, 2  #480 (line in Coconut source)
        , ()))(_coconut_iter_getitem((scan(  #478 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0, x: ([((n, first, x) if n and same(first, x) else (n + 1, x, x)) for [n, first, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), xs, (0, None, None))), (_coconut.slice(1, None))))))  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #470 (line in Coconut source)


_coconut_typevar_A_39 = _coconut.typing.TypeVar("_coconut_typevar_A_39", infer_variance=True)  #483 (line in Coconut source)

@_coconut_tco  #483 (line in Coconut source)
def inits(xs: _coconut.typing.Iterable[_coconut_typevar_A_39]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_39]]:  #483 (line in Coconut source)
    """
    inits :: [a] -> [[a]]
    """  #486 (line in Coconut source)
    if is_finite(xs):  #487 (line in Coconut source)
        items: T.Any = xs if (isinstance)(xs, (str, list)) else list(xs)  #488 (line in Coconut source)
        return [items[:n] for n in range(len(items) + 1)]  #489 (line in Coconut source)
    return _coconut_tail_call_of(_built_all)(xs, scan(lambda ys, x: ys + [x,], xs, []))  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inits)  #483 (line in Coconut source)


_coconut_typevar_A_40 = _coconut.typing.TypeVar("_coconut_typevar_A_40", infer_variance=True)  #493 (line in Coconut source)

@_coconut_tco  #493 (line in Coconut source)
def tails(xs: _coconut.typing.Iterable[_coconut_typevar_A_40]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_40]]:  #493 (line in Coconut source)
    """
    tails :: [a] -> [[a]]
    """  #496 (line in Coconut source)
    if is_finite(xs):  #497 (line in Coconut source)
        items: T.Any = xs if (isinstance)(xs, (str, list)) else list(xs)  #498 (line in Coconut source)
        return [items[n:] for n in range(len(items) + 1)]  #499 (line in Coconut source)
    longer = (takewhile)(  #500 (line in Coconut source)
        lambda ys: not null(ys),  #501 (line in Coconut source)
        _builtin_iterate(lambda ys: reiterable(_coconut_iter_getitem(ys, _coconut.slice(1, None))), reiterable(xs)))  #500 (line in Coconut source)
    return _coconut_tail_call_of(_built_all)(xs, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: longer), lambda: ([],)))))  #503 (line in Coconut source)


# Predicates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails)  #493 (line in Coconut source)


if TYPE_CHECKING:  #509 (line in Coconut source)
    _coconut_typevar_A_41 = _coconut.typing.TypeVar("_coconut_typevar_A_41", infer_variance=True)  #509 (line in Coconut source)
    @_coconut_tco  #509 (line in Coconut source)
    def isPrefixOf(prefix: _coconut.typing.Iterable[_coconut_typevar_A_41], xs: _coconut.typing.Iterable[_coconut_typevar_A_41]) -> bool:  #509 (line in Coconut source)
        """
    isPrefixOf :: Eq a => [a] -> [a] -> Bool
    """  #509 (line in Coconut source)

        if _coconut.isinstance(prefix, str) and _coconut.isinstance(xs, str):  #514 (line in Coconut source)
            _coconut_case_prefix_0 = prefix  #514 (line in Coconut source)
            _coconut_case_xs_0 = xs  #514 (line in Coconut source)
            return _coconut_case_xs_0.startswith(_coconut_case_prefix_0)  #514 (line in Coconut source)
        _coconut_where_items_6: T.Iterator[T.Any] = iter(xs)  #516 (line in Coconut source)


        return _builtins.all((next(_coconut_where_items_6, _missing) == x for x in prefix))  #515 (line in Coconut source)

else:  #509 (line in Coconut source)
    @_coconut_tco  #509 (line in Coconut source)
    @_coconut_match_params('0 prefix, xs', {"return": 'bool'})  #512 (line in Coconut source)
    def isPrefixOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #509 (line in Coconut source)
        """
    isPrefixOf :: Eq a => [a] -> [a] -> Bool
    """  #509 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #509 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #509 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #509 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #509 (line in Coconut source)
        if not _coconut_match_check_4:  #514 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #514 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("prefix" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #514 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("prefix")  #514 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #514 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_8, str):  #514 (line in Coconut source)
                    _coconut_match_set_name_prefix = _coconut_match_temp_8  #514 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_9, str):  #514 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_9  #514 (line in Coconut source)
                        if not _coconut_match_kwargs:  #514 (line in Coconut source)
                            _coconut_match_check_4 = True  #514 (line in Coconut source)
            if _coconut_match_check_4:  #514 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #514 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #514 (line in Coconut source)

                return _coconut_tail_call_of(xs.startswith)(prefix)  #514 (line in Coconut source)

        if not _coconut_match_check_4:  #515 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #515 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("prefix" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #515 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("prefix")  #515 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #515 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_match_temp_10  #515 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_11  #515 (line in Coconut source)
                if not _coconut_match_kwargs:  #515 (line in Coconut source)
                    _coconut_match_check_4 = True  #515 (line in Coconut source)
            if _coconut_match_check_4:  #515 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #515 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #515 (line in Coconut source)

                _coconut_where_items_6: T.Iterator[T.Any] = iter(xs)  #516 (line in Coconut source)


                return _coconut_tail_call_of(_builtins.all)((next(_coconut_where_items_6, _missing) == x for x in prefix))  #515 (line in Coconut source)


        if _coconut_match_check_4 is False:  #509 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def isPrefixOf[A]:', _coconut_match_args, _coconut_match_kwargs)  #509 (line in Coconut source)




if TYPE_CHECKING:  #519 (line in Coconut source)
    _coconut_typevar_A_42 = _coconut.typing.TypeVar("_coconut_typevar_A_42", infer_variance=True)  #519 (line in Coconut source)
    @_coconut_tco  #519 (line in Coconut source)
    def isSuffixOf(suffix: _coconut.typing.Iterable[_coconut_typevar_A_42], xs: _coconut.typing.Iterable[_coconut_typevar_A_42]) -> bool:  #519 (line in Coconut source)
        """
    isSuffixOf :: Eq a => [a] -> [a] -> Bool
    """  #519 (line in Coconut source)

        if _coconut.isinstance(suffix, str) and _coconut.isinstance(xs, str):  #524 (line in Coconut source)
            _coconut_case_suffix_0 = suffix  #524 (line in Coconut source)
            _coconut_case_xs_1 = xs  #524 (line in Coconut source)
            return _coconut_case_xs_1.endswith(_coconut_case_suffix_0)  #524 (line in Coconut source)
        _coconut_where_items_7 = list(xs)  #526 (line in Coconut source)
# (enough of it to tell if it's longer)
        _coconut_where_end_0 = list(_coconut_iter_getitem(suffix, _coconut.slice(None, len(_coconut_where_items_7) + 1)))  #528 (line in Coconut source)


        return not _coconut_where_end_0 or _coconut_where_items_7[-len(_coconut_where_end_0):] == _coconut_where_end_0  #525 (line in Coconut source)

else:  #519 (line in Coconut source)
    @_coconut_tco  #519 (line in Coconut source)
    @_coconut_match_params('0 suffix, xs', {"return": 'bool'})  #522 (line in Coconut source)
    def isSuffixOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #519 (line in Coconut source)
        """
    isSuffixOf :: Eq a => [a] -> [a] -> Bool
    """  #519 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #519 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #519 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #519 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #519 (line in Coconut source)
        if not _coconut_match_check_5:  #524 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #524 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("suffix" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #524 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("suffix")  #524 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #524 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_12, str):  #524 (line in Coconut source)
                    _coconut_match_set_name_suffix = _coconut_match_temp_12  #524 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_13, str):  #524 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_13  #524 (line in Coconut source)
                        if not _coconut_match_kwargs:  #524 (line in Coconut source)
                            _coconut_match_check_5 = True  #524 (line in Coconut source)
            if _coconut_match_check_5:  #524 (line in Coconut source)
                suffix = _coconut_match_set_name_suffix  #524 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #524 (line in Coconut source)

                return _coconut_tail_call_of(xs.endswith)(suffix)  #524 (line in Coconut source)

        if not _coconut_match_check_5:  #525 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #525 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("suffix" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #525 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("suffix")  #525 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #525 (line in Coconut source)
                _coconut_match_set_name_suffix = _coconut_match_temp_14  #525 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_15  #525 (line in Coconut source)
                if not _coconut_match_kwargs:  #525 (line in Coconut source)
                    _coconut_match_check_5 = True  #525 (line in Coconut source)
            if _coconut_match_check_5:  #525 (line in Coconut source)
                suffix = _coconut_match_set_name_suffix  #525 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #525 (line in Coconut source)

                _coconut_where_items_7 = list(xs)  #526 (line in Coconut source)

                _coconut_where_end_0 = list(_coconut_iter_getitem(suffix, _coconut.slice(None, len(_coconut_where_items_7) + 1)))  #528 (line in Coconut source)


                return not _coconut_where_end_0 or _coconut_where_items_7[-len(_coconut_where_end_0):] == _coconut_where_end_0  #525 (line in Coconut source)


        if _coconut_match_check_5 is False:  #519 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def isSuffixOf[A]:', _coconut_match_args, _coconut_match_kwargs)  #519 (line in Coconut source)




if TYPE_CHECKING:  #531 (line in Coconut source)
    _coconut_typevar_A_43 = _coconut.typing.TypeVar("_coconut_typevar_A_43", infer_variance=True)  #531 (line in Coconut source)
    @_coconut_tco  #531 (line in Coconut source)
    def isInfixOf(needle: _coconut.typing.Iterable[_coconut_typevar_A_43], haystack: _coconut.typing.Iterable[_coconut_typevar_A_43]) -> bool:  #531 (line in Coconut source)
        """
    isInfixOf :: Eq a => [a] -> [a] -> Bool
    """  #531 (line in Coconut source)

        if _coconut.isinstance(needle, str) and _coconut.isinstance(haystack, str):  #536 (line in Coconut source)
            _coconut_case_needle_0 = needle  #536 (line in Coconut source)
            _coconut_case_haystack_0 = haystack  #536 (line in Coconut source)
            return _coconut_case_needle_0 in _coconut_case_haystack_0  #536 (line in Coconut source)
        return (any)(_coconut_partial(isPrefixOf, reiterable(needle)), tails(haystack))  #537 (line in Coconut source)


else:  #531 (line in Coconut source)
    @_coconut_tco  #531 (line in Coconut source)
    @_coconut_match_params('0 needle, haystack', {"return": 'bool'})  #534 (line in Coconut source)
    def isInfixOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #531 (line in Coconut source)
        """
    isInfixOf :: Eq a => [a] -> [a] -> Bool
    """  #531 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #531 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #531 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #531 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #531 (line in Coconut source)
        if not _coconut_match_check_6:  #536 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #536 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("needle" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("haystack" in _coconut_match_kwargs)):  #536 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("needle")  #536 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("haystack")  #536 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_16, str):  #536 (line in Coconut source)
                    _coconut_match_set_name_needle = _coconut_match_temp_16  #536 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_17, str):  #536 (line in Coconut source)
                        _coconut_match_set_name_haystack = _coconut_match_temp_17  #536 (line in Coconut source)
                        if not _coconut_match_kwargs:  #536 (line in Coconut source)
                            _coconut_match_check_6 = True  #536 (line in Coconut source)
            if _coconut_match_check_6:  #536 (line in Coconut source)
                needle = _coconut_match_set_name_needle  #536 (line in Coconut source)
                haystack = _coconut_match_set_name_haystack  #536 (line in Coconut source)

                return needle in haystack  #536 (line in Coconut source)

        if not _coconut_match_check_6:  #537 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #537 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("needle" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("haystack" in _coconut_match_kwargs)):  #537 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("needle")  #537 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("haystack")  #537 (line in Coconut source)
                _coconut_match_set_name_needle = _coconut_match_temp_18  #537 (line in Coconut source)
                _coconut_match_set_name_haystack = _coconut_match_temp_19  #537 (line in Coconut source)
                if not _coconut_match_kwargs:  #537 (line in Coconut source)
                    _coconut_match_check_6 = True  #537 (line in Coconut source)
            if _coconut_match_check_6:  #537 (line in Coconut source)
                needle = _coconut_match_set_name_needle  #537 (line in Coconut source)
                haystack = _coconut_match_set_name_haystack  #537 (line in Coconut source)

                return _coconut_tail_call_of((any))(_coconut_partial(isPrefixOf, reiterable(needle)), tails(haystack))  #537 (line in Coconut source)



        if _coconut_match_check_6 is False:  #531 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def isInfixOf[A]:', _coconut_match_args, _coconut_match_kwargs)  #531 (line in Coconut source)




_coconut_typevar_A_44 = _coconut.typing.TypeVar("_coconut_typevar_A_44", infer_variance=True)  #540 (line in Coconut source)

@_coconut_tco  #540 (line in Coconut source)
def isSubsequenceOf(xs: _coconut.typing.Iterable[_coconut_typevar_A_44], ys: _coconut.typing.Iterable[_coconut_typevar_A_44]) -> bool:  #540 (line in Coconut source)
    """
    isSubsequenceOf :: Eq a => [a] -> [a] -> Bool
    """  #543 (line in Coconut source)
    remaining = iter(ys)  #544 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.all)((x in remaining for x in xs))  #545 (line in Coconut source)


# Searching lists:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubsequenceOf)  #540 (line in Coconut source)


_coconut_typevar_A_45 = _coconut.typing.TypeVar("_coconut_typevar_A_45", infer_variance=True)  #551 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #551 (line in Coconut source)

def lookup(key: _coconut_typevar_A_45, assocs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_45, _coconut_typevar_B_4])]) -> Maybe[_coconut_typevar_B_4]:  #551 (line in Coconut source)
    """
    lookup :: Eq a => a -> [(a, b)] -> Maybe b
    """  #554 (line in Coconut source)
    return (next)((map)(lambda pair: Just(pair[1]), (filter)(lambda pair: pair[0] == key, assocs)), nothing)  # type: ignore  #555 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #551 (line in Coconut source)


_coconut_typevar_A_46 = _coconut.typing.TypeVar("_coconut_typevar_A_46", infer_variance=True)  #558 (line in Coconut source)

@_coconut_tco  #558 (line in Coconut source)
def filter(pred: _coconut.typing.Optional[(_coconut.typing.Callable[[_coconut_typevar_A_46], bool])], xs: _coconut.typing.Iterable[_coconut_typevar_A_46]) -> _coconut.typing.Iterable[_coconut_typevar_A_46]:  #558 (line in Coconut source)
    """
    filter :: (a -> Bool) -> [a] -> [a]
    -- the result is lazy, unless xs is a str, in which case it's a str
    """  #562 (line in Coconut source)
    _coconut_where_items_8 = _builtin_filter(pred, xs)  #564 (line in Coconut source)


    if (isinstance)(xs, str):  #563 (line in Coconut source)
        return _coconut_tail_call_of(_like)(xs, _coconut_where_items_8)  #563 (line in Coconut source)
    return _coconut_where_items_8  #563 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #558 (line in Coconut source)


_coconut_typevar_A_47 = _coconut.typing.TypeVar("_coconut_typevar_A_47", infer_variance=True)  #567 (line in Coconut source)

def partition(pred: _coconut.typing.Callable[[_coconut_typevar_A_47], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_47]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_47], _coconut.typing.Sequence[_coconut_typevar_A_47]]):  #567 (line in Coconut source)
    """
    partition :: (a -> Bool) -> [a] -> ([a], [a])
    """  #570 (line in Coconut source)
    _coconut_where_items_9 = reiterable(xs)  #572 (line in Coconut source)


# Indexing lists:


    return (_built(xs, (filter)(pred, _coconut_where_items_9)), _built(xs, (filter)(lambda x: not pred(x), _coconut_where_items_9)))  #571 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #567 (line in Coconut source)


_coconut_typevar_A_48 = _coconut.typing.TypeVar("_coconut_typevar_A_48", infer_variance=True)  #578 (line in Coconut source)

@_coconut_tco  #578 (line in Coconut source)
def elemIndex(x: _coconut_typevar_A_48, xs: _coconut.typing.Iterable[_coconut_typevar_A_48]) -> Maybe[int]:  #578 (line in Coconut source)
    """
    elemIndex :: Eq a => a -> [a] -> Maybe Int
    """  #581 (line in Coconut source)
    return _coconut_tail_call_of(findIndex)(lambda y: y == x, xs)  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndex)  #578 (line in Coconut source)


_coconut_typevar_A_49 = _coconut.typing.TypeVar("_coconut_typevar_A_49", infer_variance=True)  #585 (line in Coconut source)

@_coconut_tco  #585 (line in Coconut source)
def elemIndices(x: _coconut_typevar_A_49, xs: _coconut.typing.Iterable[_coconut_typevar_A_49]) -> _coconut.typing.Iterable[int]:  #585 (line in Coconut source)
    """
    elemIndices :: Eq a => a -> [a] -> [Int]
    """  #588 (line in Coconut source)
    return _coconut_tail_call_of(findIndices)(lambda y: y == x, xs)  #589 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndices)  #585 (line in Coconut source)


_coconut_typevar_A_50 = _coconut.typing.TypeVar("_coconut_typevar_A_50", infer_variance=True)  #592 (line in Coconut source)

def findIndex(pred: _coconut.typing.Callable[[_coconut_typevar_A_50], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_50]) -> Maybe[int]:  #592 (line in Coconut source)
    """
    findIndex :: (a -> Bool) -> [a] -> Maybe Int
    """  #595 (line in Coconut source)
    return (next)((map)(Just, findIndices(pred, xs)), nothing)  # type: ignore  #596 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #592 (line in Coconut source)


_coconut_typevar_A_51 = _coconut.typing.TypeVar("_coconut_typevar_A_51", infer_variance=True)  #599 (line in Coconut source)

@_coconut_tco  #599 (line in Coconut source)
def findIndices(pred: _coconut.typing.Callable[[_coconut_typevar_A_51], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_51]) -> _coconut.typing.Iterable[int]:  #599 (line in Coconut source)
    """
    findIndices :: (a -> Bool) -> [a] -> [Int]
    """  #602 (line in Coconut source)
    return _coconut_tail_call_of((map))(_coconut.operator.itemgetter((0)),  #603 (line in Coconut source)
        (filter)(lambda ix: pred(ix[1]),  #605 (line in Coconut source)
        enumerate(xs)))  #604 (line in Coconut source)


# Zipping and unzipping lists:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndices)  #599 (line in Coconut source)


if TYPE_CHECKING:  #613 (line in Coconut source)
    _coconut_typevar_A_52 = _coconut.typing.TypeVar("_coconut_typevar_A_52", infer_variance=True)  #613 (line in Coconut source)
    _coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #613 (line in Coconut source)
    @_coconut.typing.overload  #613 (line in Coconut source)
    @_coconut_tco  #613 (line in Coconut source)
    def zip(xs: _coconut.typing.Iterable[_coconut_typevar_A_52], ys: _coconut.typing.Iterable[_coconut_typevar_B_5]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_52, _coconut_typevar_B_5])]:  #613 (line in Coconut source)
        """
    zip :: [a] -> [b] -> [(a, b)]
    -- as with Python's zip, any number of lists will do (see zip3)
    """  #613 (line in Coconut source)

        _coconut_case_xss_0 = (xs, ys,)  #620 (line in Coconut source)
        return _builtin_zip(*_coconut_case_xss_0)  #620 (line in Coconut source)


    @_coconut.typing.overload  #613 (line in Coconut source)
    @_coconut_tco  #613 (line in Coconut source)
    def zip(*xss: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[T.Tuple[T.Any, ...]]:  #613 (line in Coconut source)
        """
    zip :: [a] -> [b] -> [(a, b)]
    -- as with Python's zip, any number of lists will do (see zip3)
    """  #613 (line in Coconut source)

        _coconut_case_xss_0 = xss  #620 (line in Coconut source)
        return _builtin_zip(*_coconut_case_xss_0)  #620 (line in Coconut source)


    @_coconut_tco  #613 (line in Coconut source)
    def zip(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #613 (line in Coconut source)
        """
    zip :: [a] -> [b] -> [(a, b)]
    -- as with Python's zip, any number of lists will do (see zip3)
    """  #613 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #613 (line in Coconut source)
else:  #613 (line in Coconut source)
    @_coconut_tco  #613 (line in Coconut source)
    @_coconut_match_params('0 *xss')  #617 (line in Coconut source)
    def zip(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #613 (line in Coconut source)
        """
    zip :: [a] -> [b] -> [(a, b)]
    -- as with Python's zip, any number of lists will do (see zip3)
    """  #613 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #613 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #613 (line in Coconut source)

        if not _coconut_match_check_7:  #620 (line in Coconut source)
            _coconut_match_set_name_xss = _coconut_match_args[0:]  #620 (line in Coconut source)
            if not _coconut_match_kwargs:  #620 (line in Coconut source)
                _coconut_match_check_7 = True  #620 (line in Coconut source)
            if _coconut_match_check_7:  #620 (line in Coconut source)
                xss = _coconut_match_set_name_xss  #620 (line in Coconut source)

                return _coconut_tail_call_of(_builtin_zip)(*xss)  #620 (line in Coconut source)



        if _coconut_match_check_7 is False:  #613 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\zip[A, B]:', _coconut_match_args, _coconut_match_kwargs)  #613 (line in Coconut source)




_coconut_typevar_A_53 = _coconut.typing.TypeVar("_coconut_typevar_A_53", infer_variance=True)  #623 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #623 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #623 (line in Coconut source)

@_coconut_tco  #623 (line in Coconut source)
def zip3(xs: _coconut.typing.Iterable[_coconut_typevar_A_53], ys: _coconut.typing.Iterable[_coconut_typevar_B_6], zs: _coconut.typing.Iterable[_coconut_typevar_C_0]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_53, _coconut_typevar_B_6, _coconut_typevar_C_0])]:  #623 (line in Coconut source)
    """
    zip3 :: [a] -> [b] -> [c] -> [(a, b, c)]
    """  #626 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_zip)(xs, ys, zs)  #627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip3)  #623 (line in Coconut source)


@_coconut_tco  #630 (line in Coconut source)
def zipN(*xss: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[T.Tuple[T.Any, ...]]:  #630 (line in Coconut source)
    """
    zipN(xs1, xs2, ...) is zip, zip3, zip4, ... for any number of lists
    """  #633 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_zip)(*xss)  #634 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipN)  #630 (line in Coconut source)


zip4 = zip5 = zip6 = zip7 = zipN  #637 (line in Coconut source)


_coconut_typevar_A_54 = _coconut.typing.TypeVar("_coconut_typevar_A_54", infer_variance=True)  #640 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #640 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #640 (line in Coconut source)

@_coconut_tco  #640 (line in Coconut source)
def zipWith(func: _coconut.typing.Callable[[_coconut_typevar_A_54, _coconut_typevar_B_7], _coconut_typevar_C_1], xs: _coconut.typing.Iterable[_coconut_typevar_A_54], ys: _coconut.typing.Iterable[_coconut_typevar_B_7]) -> _coconut.typing.Iterable[_coconut_typevar_C_1]:  #640 (line in Coconut source)
    """
    zipWith :: (a -> b -> c) -> [a] -> [b] -> [c]
    """  #643 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_map)(func, xs, ys)  #644 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #640 (line in Coconut source)


_coconut_typevar_A_55 = _coconut.typing.TypeVar("_coconut_typevar_A_55", infer_variance=True)  #647 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #647 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #647 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #647 (line in Coconut source)

@_coconut_tco  #647 (line in Coconut source)
def zipWith3(func: _coconut.typing.Callable[[_coconut_typevar_A_55, _coconut_typevar_B_8, _coconut_typevar_C_2], _coconut_typevar_D_0], xs: _coconut.typing.Iterable[_coconut_typevar_A_55], ys: _coconut.typing.Iterable[_coconut_typevar_B_8], zs: _coconut.typing.Iterable[_coconut_typevar_C_2]) -> _coconut.typing.Iterable[_coconut_typevar_D_0]:  #647 (line in Coconut source)
    """
    zipWith3 :: (a -> b -> c -> d) -> [a] -> [b] -> [c] -> [d]
    """  #650 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_map)(func, xs, ys, zs)  #651 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith3)  #647 (line in Coconut source)


@_coconut_tco  #654 (line in Coconut source)
def zipWithN(func: _coconut.typing.Callable[..., T.Any], *xss: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[T.Any]:  #654 (line in Coconut source)
    """
    zipWithN(func, xs1, xs2, ...) is zipWith, zipWith3, ... for any number of lists
    """  #657 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_map)(func, *xss)  #658 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWithN)  #654 (line in Coconut source)


zipWith4 = zipWith5 = zipWith6 = zipWith7 = zipWithN  #661 (line in Coconut source)


_coconut_typevar_A_56 = _coconut.typing.TypeVar("_coconut_typevar_A_56", infer_variance=True)  #664 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #664 (line in Coconut source)

@_coconut_tco  #664 (line in Coconut source)
def unzip(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_56, _coconut_typevar_B_9])]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_56], _coconut.typing.Sequence[_coconut_typevar_B_9]]):  #664 (line in Coconut source)
    """
    unzip :: [(a, b)] -> ([a], [b])
    """  #667 (line in Coconut source)
    return _coconut_tail_call_of(unzipN)(pairs, 2)  # type: ignore  #668 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip)  #664 (line in Coconut source)


_coconut_typevar_A_57 = _coconut.typing.TypeVar("_coconut_typevar_A_57", infer_variance=True)  #671 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #671 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #671 (line in Coconut source)

@_coconut_tco  #671 (line in Coconut source)
def unzip3(triples: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_57, _coconut_typevar_B_10, _coconut_typevar_C_3])]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_57], _coconut.typing.Sequence[_coconut_typevar_B_10], _coconut.typing.Sequence[_coconut_typevar_C_3]]):  #671 (line in Coconut source)
    """
    unzip3 :: [(a, b, c)] -> ([a], [b], [c])
    """  #674 (line in Coconut source)
    return _coconut_tail_call_of(unzipN)(triples, 3)  # type: ignore  #675 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip3)  #671 (line in Coconut source)


def unzipN(tuples: _coconut.typing.Iterable[T.Tuple[T.Any, ...]], n: int) -> T.Tuple[T.List[T.Any], ...]:  #678 (line in Coconut source)
    """
    unzipN(tuples, n) is unzip, unzip3, ... for tuples of length n
    """  #681 (line in Coconut source)
    _coconut_where_items_10 = list(tuples)  #683 (line in Coconut source)


    return tuple((list(col) for col in zip(*_coconut_where_items_10))) if _coconut_where_items_10 else ([],) * n  #682 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzipN)  #678 (line in Coconut source)


unzip4 = _coconut_complex_partial(unzipN, {1: 4}, 2, ())  #686 (line in Coconut source)
unzip5 = _coconut_complex_partial(unzipN, {1: 5}, 2, ())  #687 (line in Coconut source)
unzip6 = _coconut_complex_partial(unzipN, {1: 6}, 2, ())  #688 (line in Coconut source)
unzip7 = _coconut_complex_partial(unzipN, {1: 7}, 2, ())  #689 (line in Coconut source)


# Functions on strings:


@_coconut_tco  #695 (line in Coconut source)
def lines(s: str) -> _coconut.typing.Sequence[str]:  #695 (line in Coconut source)
    """
    lines :: String -> [String]
    """  #698 (line in Coconut source)
    if s.endswith("\n"):  #699 (line in Coconut source)
        return s.split("\n")[:-1]  #699 (line in Coconut source)
    if s:  #699 (line in Coconut source)
        return _coconut_tail_call_of(s.split)("\n")  #699 (line in Coconut source)
    return []  #699 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lines)  #695 (line in Coconut source)


@_coconut_tco  #702 (line in Coconut source)
def words(s: str) -> _coconut.typing.Sequence[str]:  #702 (line in Coconut source)
    """
    words :: String -> [String]
    """  #705 (line in Coconut source)
    return _coconut_tail_call_of(s.split)()  #706 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(words)  #702 (line in Coconut source)


def unlines(strs: _coconut.typing.Iterable[str]) -> str:  #709 (line in Coconut source)
    """
    unlines :: [String] -> String
    """  #712 (line in Coconut source)
    return "".join((s + "\n" for s in strs))  #713 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unlines)  #709 (line in Coconut source)


def unwords(strs: _coconut.typing.Iterable[str]) -> str:  #716 (line in Coconut source)
    """
    unwords :: [String] -> String
    """  #719 (line in Coconut source)
    return " ".join(strs)  #720 (line in Coconut source)


# "Set" operations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unwords)  #716 (line in Coconut source)


_coconut_typevar_A_58 = _coconut.typing.TypeVar("_coconut_typevar_A_58", infer_variance=True)  #726 (line in Coconut source)

@_coconut_tco  #726 (line in Coconut source)
def nub(xs: _coconut.typing.Iterable[_coconut_typevar_A_58]) -> _coconut.typing.Iterable[_coconut_typevar_A_58]:  #726 (line in Coconut source)
    """
    nub :: Eq a => [a] -> [a]
    -- O(n^2), as in Haskell, since it only requires Eq (see nubOrd for O(n log n))
    """  #730 (line in Coconut source)
    return _coconut_tail_call_of(nubBy)((_coconut.operator.eq), xs)  #731 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nub)  #726 (line in Coconut source)


_coconut_typevar_A_59 = _coconut.typing.TypeVar("_coconut_typevar_A_59", infer_variance=True)  #734 (line in Coconut source)

@_coconut_tco  #734 (line in Coconut source)
def nubBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_59, _coconut_typevar_A_59], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_59]) -> _coconut.typing.Iterable[_coconut_typevar_A_59]:  #734 (line in Coconut source)
    """
    nubBy :: (a -> a -> Bool) -> [a] -> [a]
    """  #737 (line in Coconut source)
    if TYPE_CHECKING:  #738 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0, x: ([((seen, _missing) if _builtins.any((eq_func(y, x) for y in seen)) else (seen + (x,), x)) for [seen, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #739 (line in Coconut source)
    else:  #738 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0, x')  #738 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #738 (line in Coconut source)
            _coconut_match_check_8 = False  #738 (line in Coconut source)
            if TYPE_CHECKING:  #738 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_sentinel  #738 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #738 (line in Coconut source)
                seen = _coconut_sentinel  #738 (line in Coconut source)
                x = _coconut_sentinel  #738 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #738 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #738 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #738 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #738 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #738 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 2):  #738 (line in Coconut source)
                    _coconut_match_set_name_seen = _coconut_match_temp_20[0]  #738 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_21  #738 (line in Coconut source)
                    if not _coconut_match_kwargs:  #738 (line in Coconut source)
                        _coconut_match_check_8 = True  #738 (line in Coconut source)
            if _coconut_match_check_8:  #738 (line in Coconut source)
                seen = _coconut_match_set_name_seen  #738 (line in Coconut source)
                x = _coconut_match_set_name_x  #738 (line in Coconut source)
            if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #738 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((seen, _), x) => (seen, _missing) if _builtins.any(eq_func(y, x) for y in seen) else (seen + (x,), x)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #738 (line in Coconut source)
            if _coconut_match_check_8 is False:  #738 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def ((seen, _), x) => (seen, _missing) if _builtins.any(eq_func(y, x) for y in seen) else (seen + (x,), x)),', _coconut_match_args, _coconut_match_kwargs)  #738 (line in Coconut source)
            return (seen, _missing) if _builtins.any((eq_func(y, x) for y in seen)) else (seen + (x,), x)  #739 (line in Coconut source)

    return _coconut_tail_call_of(_built)(xs,  #738 (line in Coconut source)
        (filter)(lambda x: x is not _missing, (map)(_coconut.operator.itemgetter((1))  #742 (line in Coconut source)
        , scan(  #738 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0, x: ([((seen, _missing) if _builtins.any((eq_func(y, x) for y in seen)) else (seen + (x,), x)) for [seen, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)),  #739 (line in Coconut source)
        xs, ((),  #740 (line in Coconut source)
        _missing)))))  #742 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubBy)  #734 (line in Coconut source)


_coconut_typevar_A_60 = _coconut.typing.TypeVar("_coconut_typevar_A_60", infer_variance=True)  #745 (line in Coconut source)

@_coconut_tco  #745 (line in Coconut source)
def nubOrd(xs: _coconut.typing.Iterable[_coconut_typevar_A_60]) -> _coconut.typing.Iterable[_coconut_typevar_A_60]:  #745 (line in Coconut source)
    """
    import Data.Containers.ListUtils
    nubOrd :: Ord a => [a] -> [a]
    -- requires hashable elements
    """  #750 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, dict.fromkeys(xs))  #751 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubOrd)  #745 (line in Coconut source)


_coconut_typevar_A_61 = _coconut.typing.TypeVar("_coconut_typevar_A_61", infer_variance=True)  #754 (line in Coconut source)

@_coconut_tco  #754 (line in Coconut source)
def delete(x: _coconut_typevar_A_61, xs: _coconut.typing.Iterable[_coconut_typevar_A_61]) -> _coconut.typing.Sequence[_coconut_typevar_A_61]:  #754 (line in Coconut source)
    """
    delete :: Eq a => a -> [a] -> [a]
    """  #757 (line in Coconut source)
    return _coconut_tail_call_of(deleteBy)((_coconut.operator.eq), x, xs)  #758 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #754 (line in Coconut source)


_coconut_typevar_A_62 = _coconut.typing.TypeVar("_coconut_typevar_A_62", infer_variance=True)  #761 (line in Coconut source)

@_coconut_tco  #761 (line in Coconut source)
def deleteBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_62, _coconut_typevar_A_62], bool], x: _coconut_typevar_A_62, xs: _coconut.typing.Iterable[_coconut_typevar_A_62]) -> _coconut.typing.Sequence[_coconut_typevar_A_62]:  #761 (line in Coconut source)
    """
    deleteBy :: (a -> a -> Bool) -> a -> [a] -> [a]
    """  #764 (line in Coconut source)
    _coconut_where_items_11 = reiterable(xs)  #766 (line in Coconut source)
    _coconut_where_is_other_0 = lambda y: not eq_func(x, y)  #767 (line in Coconut source)


    return _coconut_tail_call_of(_built)(xs, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: takewhile(_coconut_where_is_other_0, _coconut_where_items_11), lambda: _coconut_iter_getitem(dropwhile(_coconut_where_is_other_0, _coconut_where_items_11), _coconut.slice(1, None))))))  #765 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteBy)  #761 (line in Coconut source)


_coconut_typevar_A_63 = _coconut.typing.TypeVar("_coconut_typevar_A_63", infer_variance=True)  #770 (line in Coconut source)

@_coconut_tco  #770 (line in Coconut source)
def difference(xs: _coconut.typing.Iterable[_coconut_typevar_A_63], ys: _coconut.typing.Iterable[_coconut_typevar_A_63]) -> _coconut.typing.Sequence[_coconut_typevar_A_63]:  #770 (line in Coconut source)
    """
    difference :: Eq a => [a] -> [a] -> [a]
    difference = (\\\\)
    """  #774 (line in Coconut source)
    return _coconut_tail_call_of(deleteFirstsBy)((_coconut.operator.eq), xs, ys)  #775 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(difference)  #770 (line in Coconut source)


_coconut_typevar_A_64 = _coconut.typing.TypeVar("_coconut_typevar_A_64", infer_variance=True)  #778 (line in Coconut source)

@_coconut_tco  #778 (line in Coconut source)
def deleteFirstsBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_64, _coconut_typevar_A_64], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_64], ys: _coconut.typing.Iterable[_coconut_typevar_A_64]) -> _coconut.typing.Sequence[_coconut_typevar_A_64]:  #778 (line in Coconut source)
    """
    deleteFirstsBy :: (a -> a -> Bool) -> [a] -> [a] -> [a]
    """  #781 (line in Coconut source)
    return _coconut_tail_call_of(foldl)(lambda acc, y: deleteBy(eq_func, y, acc), _built(xs, xs), ys)  #782 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteFirstsBy)  #778 (line in Coconut source)


_coconut_typevar_A_65 = _coconut.typing.TypeVar("_coconut_typevar_A_65", infer_variance=True)  #785 (line in Coconut source)

@_coconut_tco  #785 (line in Coconut source)
def union(xs: _coconut.typing.Iterable[_coconut_typevar_A_65], ys: _coconut.typing.Iterable[_coconut_typevar_A_65]) -> _coconut.typing.Sequence[_coconut_typevar_A_65]:  #785 (line in Coconut source)
    """
    union :: Eq a => [a] -> [a] -> [a]
    """  #788 (line in Coconut source)
    return _coconut_tail_call_of(unionBy)((_coconut.operator.eq), xs, ys)  #789 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #785 (line in Coconut source)


_coconut_typevar_A_66 = _coconut.typing.TypeVar("_coconut_typevar_A_66", infer_variance=True)  #792 (line in Coconut source)

@_coconut_tco  #792 (line in Coconut source)
def unionBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_66, _coconut_typevar_A_66], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_66], ys: _coconut.typing.Iterable[_coconut_typevar_A_66]) -> _coconut.typing.Sequence[_coconut_typevar_A_66]:  #792 (line in Coconut source)
    """
    unionBy :: (a -> a -> Bool) -> [a] -> [a] -> [a]
    """  #795 (line in Coconut source)
# (what's added is only worked out if the end of xs is reached)
    _coconut_where_items_12 = reiterable(xs)  #798 (line in Coconut source)


    return _coconut_tail_call_of(_built)(xs, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_where_items_12), lambda: foldl(lambda acc, x: deleteBy(eq_func, x, acc), nubBy(eq_func, ys), _coconut_where_items_12)))))  #797 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionBy)  #792 (line in Coconut source)


_coconut_typevar_A_67 = _coconut.typing.TypeVar("_coconut_typevar_A_67", infer_variance=True)  #801 (line in Coconut source)

@_coconut_tco  #801 (line in Coconut source)
def intersect(xs: _coconut.typing.Iterable[_coconut_typevar_A_67], ys: _coconut.typing.Iterable[_coconut_typevar_A_67]) -> _coconut.typing.Sequence[_coconut_typevar_A_67]:  #801 (line in Coconut source)
    """
    intersect :: Eq a => [a] -> [a] -> [a]
    """  #804 (line in Coconut source)
    return _coconut_tail_call_of(intersectBy)((_coconut.operator.eq), xs, ys)  #805 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersect)  #801 (line in Coconut source)


_coconut_typevar_A_68 = _coconut.typing.TypeVar("_coconut_typevar_A_68", infer_variance=True)  #808 (line in Coconut source)

@_coconut_tco  #808 (line in Coconut source)
def intersectBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_68, _coconut_typevar_A_68], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_68], ys: _coconut.typing.Iterable[_coconut_typevar_A_68]) -> _coconut.typing.Sequence[_coconut_typevar_A_68]:  #808 (line in Coconut source)
    """
    intersectBy :: (a -> a -> Bool) -> [a] -> [a] -> [a]
    """  #811 (line in Coconut source)
    _coconut_where_others_0 = reiterable(ys)  #813 (line in Coconut source)


# Ordered lists:


    return _coconut_tail_call_of(_built)(xs, (filter)(lambda x: _builtins.any((eq_func(x, y) for y in _coconut_where_others_0)), xs))  #812 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectBy)  #808 (line in Coconut source)


_coconut_typevar_A_69 = _coconut.typing.TypeVar("_coconut_typevar_A_69", infer_variance=True)  #819 (line in Coconut source)

@_coconut_tco  #819 (line in Coconut source)
def sort(xs: _coconut.typing.Iterable[_coconut_typevar_A_69]) -> _coconut.typing.Sequence[_coconut_typevar_A_69]:  #819 (line in Coconut source)
    """
    sort :: Ord a => [a] -> [a]
    -- a stable sort, as in Haskell
    """  #823 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, sorted(xs))  # type: ignore  #824 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort)  #819 (line in Coconut source)


_coconut_typevar_A_70 = _coconut.typing.TypeVar("_coconut_typevar_A_70", infer_variance=True)  #827 (line in Coconut source)

@_coconut_tco  #827 (line in Coconut source)
def sortOn(key: _coconut.typing.Callable[[_coconut_typevar_A_70], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_70]) -> _coconut.typing.Sequence[_coconut_typevar_A_70]:  #827 (line in Coconut source)
    """
    sortOn :: Ord b => (a -> b) -> [a] -> [a]
    """  #830 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, sorted(xs, key=key))  #831 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortOn)  #827 (line in Coconut source)


_coconut_typevar_A_71 = _coconut.typing.TypeVar("_coconut_typevar_A_71", infer_variance=True)  #834 (line in Coconut source)

@_coconut_tco  #834 (line in Coconut source)
def sortBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_71, _coconut_typevar_A_71], Ordering], xs: _coconut.typing.Iterable[_coconut_typevar_A_71]) -> _coconut.typing.Sequence[_coconut_typevar_A_71]:  #834 (line in Coconut source)
    """
    sortBy :: (a -> a -> Ordering) -> [a] -> [a]
    """  #837 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, sorted(xs, key=_key_of(cmp)))  #838 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortBy)  #834 (line in Coconut source)


_coconut_typevar_A_72 = _coconut.typing.TypeVar("_coconut_typevar_A_72", infer_variance=True)  #841 (line in Coconut source)

@_coconut_tco  #841 (line in Coconut source)
def insert(x: _coconut_typevar_A_72, xs: _coconut.typing.Iterable[_coconut_typevar_A_72]) -> _coconut.typing.Sequence[_coconut_typevar_A_72]:  #841 (line in Coconut source)
    """
    insert :: Ord a => a -> [a] -> [a]
    """  #844 (line in Coconut source)
    return _coconut_tail_call_of(insertBy)(compare, x, xs)  # type: ignore  #845 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #841 (line in Coconut source)


_coconut_typevar_A_73 = _coconut.typing.TypeVar("_coconut_typevar_A_73", infer_variance=True)  #848 (line in Coconut source)

@_coconut_tco  #848 (line in Coconut source)
def insertBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_73, _coconut_typevar_A_73], Ordering], x: _coconut_typevar_A_73, xs: _coconut.typing.Iterable[_coconut_typevar_A_73]) -> _coconut.typing.Sequence[_coconut_typevar_A_73]:  #848 (line in Coconut source)
    """
    insertBy :: (a -> a -> Ordering) -> a -> [a] -> [a]
    """  #851 (line in Coconut source)
    _coconut_where_items_13 = reiterable(xs)  #853 (line in Coconut source)
    _coconut_where_is_less_0 = lambda y: cmp(x, y) == gt  #854 (line in Coconut source)


# Generalized functions:

    return _coconut_tail_call_of(_built)(xs, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: takewhile(_coconut_where_is_less_0, _coconut_where_items_13), lambda: (x,), lambda: dropwhile(_coconut_where_is_less_0, _coconut_where_items_13)))))  #852 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertBy)  #848 (line in Coconut source)


genericLength = length  #859 (line in Coconut source)
genericTake = take  #860 (line in Coconut source)
genericDrop = drop  #861 (line in Coconut source)
genericSplitAt = splitAt  #862 (line in Coconut source)
genericIndex = at  #863 (line in Coconut source)
genericReplicate = replicate  #864 (line in Coconut source)


_coconut_typevar_A_74 = _coconut.typing.TypeVar("_coconut_typevar_A_74", infer_variance=True)  #867 (line in Coconut source)

@_coconut_tco  #867 (line in Coconut source)
def compareLength(xs: _coconut.typing.Iterable[_coconut_typevar_A_74], n: int) -> Ordering:  #867 (line in Coconut source)
    """
    compareLength :: [a] -> Int -> Ordering
    -- compare(length(xs), n), but only looking at as much of xs as it has
    --  to (so xs can be infinite)
    """  #872 (line in Coconut source)
    return _coconut_tail_call_of(compare)(sum((1 for _ in _coconut_iter_getitem(xs, _coconut.slice(None, n + 1)))) if n >= 0 else 1, max(n, 0))  #873 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compareLength)  #867 (line in Coconut source)


_coconut_typevar_A_75 = _coconut.typing.TypeVar("_coconut_typevar_A_75", infer_variance=True)  #876 (line in Coconut source)

@_coconut_tco  #876 (line in Coconut source)
def inits1(xs: _coconut.typing.Iterable[_coconut_typevar_A_75]) -> T.List[T.Any]:  #876 (line in Coconut source)
    """
    inits1 :: [a] -> [NonEmpty a]
    -- the non-empty prefixes of xs
    """  #880 (line in Coconut source)
    from prelude.Data.List.NonEmpty import fromList  #881 (line in Coconut source)
    return _coconut_tail_call_of(_built_all)(xs, (map)(fromList, _coconut_iter_getitem(inits(xs), _coconut.slice(1, None))))  #882 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inits1)  #876 (line in Coconut source)


_coconut_typevar_A_76 = _coconut.typing.TypeVar("_coconut_typevar_A_76", infer_variance=True)  #885 (line in Coconut source)

@_coconut_tco  #885 (line in Coconut source)
def tails1(xs: _coconut.typing.Iterable[_coconut_typevar_A_76]) -> T.List[T.Any]:  #885 (line in Coconut source)
    """
    tails1 :: [a] -> [NonEmpty a]
    -- the non-empty suffixes of xs
    """  #889 (line in Coconut source)
    from prelude.Data.List.NonEmpty import fromList  #890 (line in Coconut source)
    return _coconut_tail_call_of(_built_all)(xs, (map)(fromList, (filter)(lambda ys: not null(ys), tails(xs))))  #891 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails1)  #885 (line in Coconut source)


__all__ = [  #894 (line in Coconut source)
    "cons",  #895 (line in Coconut source)
    "chain",  #896 (line in Coconut source)
    "head",  #897 (line in Coconut source)
    "last",  #898 (line in Coconut source)
    "tail",  #899 (line in Coconut source)
    "init",  #900 (line in Coconut source)
    "uncons",  #901 (line in Coconut source)
    "unsnoc",  #902 (line in Coconut source)
    "singleton",  #903 (line in Coconut source)
    "null",  #904 (line in Coconut source)
    "length",  #905 (line in Coconut source)
    "map",  #906 (line in Coconut source)
    "reverse",  #907 (line in Coconut source)
    "at",  #908 (line in Coconut source)
    "atMaybe",  #909 (line in Coconut source)
    "intersperse",  #910 (line in Coconut source)
    "intercalate",  #911 (line in Coconut source)
    "transpose",  #912 (line in Coconut source)
    "subsequences",  #913 (line in Coconut source)
    "permutations",  #914 (line in Coconut source)
    "foldl",  #915 (line in Coconut source)
    "foldl_",  #916 (line in Coconut source)
    "foldl1",  #917 (line in Coconut source)
    "foldl1_",  #918 (line in Coconut source)
    "foldr",  #919 (line in Coconut source)
    "foldr1",  #920 (line in Coconut source)
    "concat",  #921 (line in Coconut source)
    "concatMap",  #922 (line in Coconut source)
    "and_",  #923 (line in Coconut source)
    "or_",  #924 (line in Coconut source)
    "any",  #925 (line in Coconut source)
    "all",  #926 (line in Coconut source)
    "sum",  #927 (line in Coconut source)
    "product",  #928 (line in Coconut source)
    "maximum",  #929 (line in Coconut source)
    "minimum",  #930 (line in Coconut source)
    "scanl",  #931 (line in Coconut source)
    "scanl_",  #932 (line in Coconut source)
    "scanl1",  #933 (line in Coconut source)
    "scanr",  #934 (line in Coconut source)
    "scanr1",  #935 (line in Coconut source)
    "mapAccumL",  #936 (line in Coconut source)
    "mapAccumR",  #937 (line in Coconut source)
    "iterate",  #938 (line in Coconut source)
    "iterate_",  #939 (line in Coconut source)
    "repeat",  #940 (line in Coconut source)
    "replicate",  #941 (line in Coconut source)
    "cycle",  #942 (line in Coconut source)
    "unfoldr",  #943 (line in Coconut source)
    "take",  #944 (line in Coconut source)
    "drop",  #945 (line in Coconut source)
    "splitAt",  #946 (line in Coconut source)
    "takeWhile",  #947 (line in Coconut source)
    "dropWhile",  #948 (line in Coconut source)
    "dropWhileEnd",  #949 (line in Coconut source)
    "span",  #950 (line in Coconut source)
    "break_",  #951 (line in Coconut source)
    "stripPrefix",  #952 (line in Coconut source)
    "stripSuffix",  #953 (line in Coconut source)
    "group",  #954 (line in Coconut source)
    "inits",  #955 (line in Coconut source)
    "tails",  #956 (line in Coconut source)
    "isPrefixOf",  #957 (line in Coconut source)
    "isSuffixOf",  #958 (line in Coconut source)
    "isInfixOf",  #959 (line in Coconut source)
    "isSubsequenceOf",  #960 (line in Coconut source)
    "elem",  #961 (line in Coconut source)
    "notElem",  #962 (line in Coconut source)
    "lookup",  #963 (line in Coconut source)
    "find",  #964 (line in Coconut source)
    "filter",  #965 (line in Coconut source)
    "partition",  #966 (line in Coconut source)
    "elemIndex",  #967 (line in Coconut source)
    "elemIndices",  #968 (line in Coconut source)
    "findIndex",  #969 (line in Coconut source)
    "findIndices",  #970 (line in Coconut source)
    "zip",  #971 (line in Coconut source)
    "zip3",  #972 (line in Coconut source)
    "zip4",  #973 (line in Coconut source)
    "zip5",  #974 (line in Coconut source)
    "zip6",  #975 (line in Coconut source)
    "zip7",  #976 (line in Coconut source)
    "zipN",  #977 (line in Coconut source)
    "zipWith",  #978 (line in Coconut source)
    "zipWith3",  #979 (line in Coconut source)
    "zipWith4",  #980 (line in Coconut source)
    "zipWith5",  #981 (line in Coconut source)
    "zipWith6",  #982 (line in Coconut source)
    "zipWith7",  #983 (line in Coconut source)
    "zipWithN",  #984 (line in Coconut source)
    "unzip",  #985 (line in Coconut source)
    "unzip3",  #986 (line in Coconut source)
    "unzip4",  #987 (line in Coconut source)
    "unzip5",  #988 (line in Coconut source)
    "unzip6",  #989 (line in Coconut source)
    "unzip7",  #990 (line in Coconut source)
    "unzipN",  #991 (line in Coconut source)
    "lines",  #992 (line in Coconut source)
    "words",  #993 (line in Coconut source)
    "unlines",  #994 (line in Coconut source)
    "unwords",  #995 (line in Coconut source)
    "nub",  #996 (line in Coconut source)
    "nubOrd",  #997 (line in Coconut source)
    "delete",  #998 (line in Coconut source)
    "difference",  #999 (line in Coconut source)
    "union",  #1000 (line in Coconut source)
    "intersect",  #1001 (line in Coconut source)
    "sort",  #1002 (line in Coconut source)
    "sortOn",  #1003 (line in Coconut source)
    "sortBy",  #1004 (line in Coconut source)
    "insert",  #1005 (line in Coconut source)
    "insertBy",  #1006 (line in Coconut source)
    "nubBy",  #1007 (line in Coconut source)
    "deleteBy",  #1008 (line in Coconut source)
    "deleteFirstsBy",  #1009 (line in Coconut source)
    "unionBy",  #1010 (line in Coconut source)
    "intersectBy",  #1011 (line in Coconut source)
    "groupBy",  #1012 (line in Coconut source)
    "maximumBy",  #1013 (line in Coconut source)
    "minimumBy",  #1014 (line in Coconut source)
    "genericLength",  #1015 (line in Coconut source)
    "genericTake",  #1016 (line in Coconut source)
    "genericDrop",  #1017 (line in Coconut source)
    "genericSplitAt",  #1018 (line in Coconut source)
    "genericIndex",  #1019 (line in Coconut source)
    "genericReplicate",  #1020 (line in Coconut source)
    "compareLength",  #1021 (line in Coconut source)
    "inits1",  #1022 (line in Coconut source)
    "tails1"]  #1023 (line in Coconut source)
