#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd1adc1f2

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)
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
from prelude.base.indexing import atMaybe  #32 (line in Coconut source)
from prelude.base.foldable import is_finite  #33 (line in Coconut source)
from prelude.base.foldable import known_length  #33 (line in Coconut source)
from prelude.base.foldable import foldl  #34 (line in Coconut source)
from prelude.base.foldable import foldr  #34 (line in Coconut source)
from prelude.base.foldable import foldl1  #34 (line in Coconut source)
from prelude.base.foldable import foldr1  #34 (line in Coconut source)
from prelude.base.foldable import foldl_  #34 (line in Coconut source)
from prelude.base.foldable import null  #34 (line in Coconut source)
from prelude.base.foldable import length  #34 (line in Coconut source)
from prelude.base.foldable import elem  #34 (line in Coconut source)
from prelude.base.foldable import notElem  #34 (line in Coconut source)
from prelude.base.foldable import sum  #34 (line in Coconut source)
from prelude.base.foldable import product  #34 (line in Coconut source)
from prelude.base.foldable import maximum  #34 (line in Coconut source)
from prelude.base.foldable import minimum  #34 (line in Coconut source)
from prelude.base.foldable import maximumBy  #34 (line in Coconut source)
from prelude.base.foldable import minimumBy  #34 (line in Coconut source)
from prelude.base.foldable import and_  #34 (line in Coconut source)
from prelude.base.foldable import or_  #34 (line in Coconut source)
from prelude.base.foldable import any  #34 (line in Coconut source)
from prelude.base.foldable import all  #34 (line in Coconut source)
from prelude.base.foldable import concat  #34 (line in Coconut source)
from prelude.base.foldable import concatMap  #34 (line in Coconut source)
from prelude.base.foldable import find  #34 (line in Coconut source)
from prelude.base.foldable import mapAccumL  #34 (line in Coconut source)
from prelude.base.foldable import mapAccumR  #34 (line in Coconut source)


# Python built-ins, before we shadow them
_builtin_map: T.Any = map  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)
_builtin_filter: T.Any = filter  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)
_builtin_zip: T.Any = zip  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)
_builtin_iterate: T.Any = iterate  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)
_builtin_cycle: T.Any = cycle  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)


def _like(xs: T.Any, items: _coconut.typing.Iterable[T.Any]) -> T.Any:  #70 (line in Coconut source)
    """A str if xs is a str, otherwise a list."""  #71 (line in Coconut source)
    return "".join(items) if (_coconut.isinstance)(xs, str) else list(items)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_like)  #70 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def _built(xs: _coconut.typing.Iterable[T.Any], items: _coconut.typing.Iterable[T.Any]) -> T.Any:  #75 (line in Coconut source)
    """_like, but lazy if xs might be infinite."""  #76 (line in Coconut source)
    if is_finite(xs):  #77 (line in Coconut source)
        return _coconut_tail_call_of(_like)(xs, items)  #77 (line in Coconut source)
    return reiterable(items)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_built)  #75 (line in Coconut source)


def _built_all(xs: _coconut.typing.Iterable[T.Any], items: _coconut.typing.Iterable[T.Any]) -> T.Any:  #80 (line in Coconut source)
    """A list of items, but lazy if xs might be infinite."""  #81 (line in Coconut source)
    return list(items) if is_finite(xs) else reiterable(items)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_built_all)  #80 (line in Coconut source)


def _built_up_to(size: int, xs: _coconut.typing.Iterable[T.Any], items: _coconut.typing.Iterable[T.Any]) -> T.Any:  #85 (line in Coconut source)
    """A list of items, but lazy if xs has more than size elements."""  #86 (line in Coconut source)
    _coconut_where_n_0 = known_length(xs)  #88 (line in Coconut source)


    return reiterable(items) if _coconut_where_n_0 is None or _coconut_where_n_0 > size else list(items)  #87 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_built_up_to)  #85 (line in Coconut source)


def _ordering_to_int(o: Ordering) -> int:  #91 (line in Coconut source)
    return -1 if o == lt else 1 if o == gt else 0  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ordering_to_int)  #91 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #95 (line in Coconut source)

@_coconut_tco  # type: ignore  #96 (line in Coconut source)
def _key_of(cmp: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], Ordering]) -> _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]:  #95 (line in Coconut source)
    return _coconut_tail_call_of(_cmp_to_key)(lambda x, y: _ordering_to_int(cmp(x, y)))  # type: ignore  #96 (line in Coconut source)


# Basic functions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key_of)  #95 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #102 (line in Coconut source)

def cons(x: _coconut_typevar_A_1, xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> _coconut.typing.Iterable[_coconut_typevar_A_1]:  #102 (line in Coconut source)
    """
    cons :: a -> [a] -> [a]
    cons = (:)
    """  #106 (line in Coconut source)
    return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: (x,), _coconut_eager_thunk(lambda: xs))))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #102 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #110 (line in Coconut source)

def chain(xs: _coconut.typing.Iterable[_coconut_typevar_A_2], ys: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> _coconut.typing.Iterable[_coconut_typevar_A_2]:  #110 (line in Coconut source)
    """
    chain :: [a] -> [a] -> [a]
    chain = (++)
    -- the result is a lazy iterator, unless both are strs
    """  #115 (line in Coconut source)
    return xs + ys if (_coconut.isinstance)(xs, str) and (_coconut.isinstance)(ys, str) else _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: xs), _coconut_eager_thunk(lambda: ys))))  # type: ignore  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chain)  #110 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #119 (line in Coconut source)

@_coconut_tco  #122 (line in Coconut source)
def head(xs: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> _coconut_typevar_A_3:  #119 (line in Coconut source)
    """
    head :: [a] -> a
    """  #122 (line in Coconut source)
    _coconut_where_first_0: T.Any = next(iter(xs), _missing)  #124 (line in Coconut source)


    if _coconut_where_first_0 is _missing:  #123 (line in Coconut source)
        return _coconut_tail_call_of(_require_some)("head")  #123 (line in Coconut source)
    return _coconut_where_first_0  #123 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #119 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #127 (line in Coconut source)

@_coconut_tco  #130 (line in Coconut source)
def last(xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> _coconut_typevar_A_4:  #127 (line in Coconut source)
    """
    last :: [a] -> a
    """  #130 (line in Coconut source)
    if known_length(xs) == 0:  #131 (line in Coconut source)
        return _coconut_tail_call_of(_require_some)("last")  #131 (line in Coconut source)
    return _coconut_iter_getitem(xs, -1)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #127 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #134 (line in Coconut source)

@_coconut_tco  #138 (line in Coconut source)
def tail(xs: _coconut.typing.Iterable[_coconut_typevar_A_5]) -> _coconut.typing.Iterable[_coconut_typevar_A_5]:  #134 (line in Coconut source)
    """
    tail :: [a] -> [a]
    -- lazy if xs is, in which case the tail of an empty xs is empty
    """  #138 (line in Coconut source)
    if known_length(xs) == 0:  #139 (line in Coconut source)
        return _coconut_tail_call_of(_require_some)("tail")  #139 (line in Coconut source)
    return _coconut_iter_getitem(xs, _coconut.slice(1, None))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tail)  #134 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #142 (line in Coconut source)

@_coconut_tco  #146 (line in Coconut source)
def init(xs: _coconut.typing.Iterable[_coconut_typevar_A_6]) -> _coconut.typing.Iterable[_coconut_typevar_A_6]:  #142 (line in Coconut source)
    """
    init :: [a] -> [a]
    -- lazy if xs is, in which case the init of an empty xs is empty
    """  #146 (line in Coconut source)
    if known_length(xs) == 0:  #147 (line in Coconut source)
        return _coconut_tail_call_of(_require_some)("init")  #147 (line in Coconut source)
    return _coconut_iter_getitem(xs, _coconut.slice(None, -1))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(init)  #142 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #150 (line in Coconut source)

@_coconut_tco  #153 (line in Coconut source)
def uncons(xs: _coconut.typing.Iterable[_coconut_typevar_A_7]) -> Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut.typing.Iterable[_coconut_typevar_A_7]])]:  #150 (line in Coconut source)
    """
    uncons :: [a] -> Maybe (a, [a])
    """  #153 (line in Coconut source)
    # (the rest can be used more than once, even if xs is an iterator)
    items: T.Any = xs if is_finite(xs) else reiterable(xs)  #155 (line in Coconut source)
    if null(items):  #156 (line in Coconut source)
        return nothing  #156 (line in Coconut source)
    return _coconut_tail_call_of(Just)((head(items), _coconut_iter_getitem(items, _coconut.slice(1, None))))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncons)  #150 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #159 (line in Coconut source)

@_coconut_tco  #162 (line in Coconut source)
def unsnoc(xs: _coconut.typing.Iterable[_coconut_typevar_A_8]) -> Maybe[(_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_8], _coconut_typevar_A_8])]:  #159 (line in Coconut source)
    """
    unsnoc :: [a] -> Maybe ([a], a)
    """  #162 (line in Coconut source)
    items: T.Any = xs if (_coconut.isinstance)(xs, str) else list(xs)  #163 (line in Coconut source)
    if items:  #164 (line in Coconut source)
        return _coconut_tail_call_of(Just)((items[:-1], items[-1]))  #164 (line in Coconut source)
    return nothing  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsnoc)  #159 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #167 (line in Coconut source)

def singleton(x: _coconut_typevar_A_9) -> _coconut.typing.Sequence[_coconut_typevar_A_9]:  #167 (line in Coconut source)
    """
    singleton :: a -> [a]
    """  #170 (line in Coconut source)
    return [x,]  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #167 (line in Coconut source)


if TYPE_CHECKING:  #174 (line in Coconut source)
    _coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #174 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #174 (line in Coconut source)
    @_coconut.typing.overload  #174 (line in Coconut source)
    @_coconut_tco  #174 (line in Coconut source)
    def map(func: _coconut.typing.Callable[[_coconut_typevar_A_10], _coconut_typevar_B_0], xs: _coconut.typing.Iterable[_coconut_typevar_A_10]) -> _coconut.typing.Iterable[_coconut_typevar_B_0]:  #174 (line in Coconut source)
        """
    map :: (a -> b) -> [a] -> [b]
    -- the result is a lazy Coconut map, which supports len and indexing
    --  whenever xs does; as with Python's map, more lists give the function
    --  more arguments (Haskell's zipWith)
    """  #174 (line in Coconut source)

        xss = (xs,)  #183 (line in Coconut source)
        return _builtin_map(func, *xss)  #183 (line in Coconut source)


    @_coconut.typing.overload  #174 (line in Coconut source)
    @_coconut_tco  #174 (line in Coconut source)
    def map(func: _coconut.typing.Callable[..., _coconut_typevar_B_0], xs: _coconut.typing.Iterable[T.Any], ys: _coconut.typing.Iterable[T.Any], *more: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[_coconut_typevar_B_0]:  #174 (line in Coconut source)
        """
    map :: (a -> b) -> [a] -> [b]
    -- the result is a lazy Coconut map, which supports len and indexing
    --  whenever xs does; as with Python's map, more lists give the function
    --  more arguments (Haskell's zipWith)
    """  #174 (line in Coconut source)

        xss = ((xs, ys,) + more)  #183 (line in Coconut source)
        return _builtin_map(func, *xss)  #183 (line in Coconut source)


    @_coconut_tco  #174 (line in Coconut source)
    def map(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #174 (line in Coconut source)
        """
    map :: (a -> b) -> [a] -> [b]
    -- the result is a lazy Coconut map, which supports len and indexing
    --  whenever xs does; as with Python's map, more lists give the function
    --  more arguments (Haskell's zipWith)
    """  #174 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #174 (line in Coconut source)
else:  #174 (line in Coconut source)
    @_coconut_tco  #174 (line in Coconut source)
    @_coconut_match_params('0 func, *xss')  #174 (line in Coconut source)
    def map(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #174 (line in Coconut source)
        """
    map :: (a -> b) -> [a] -> [b]
    -- the result is a lazy Coconut map, which supports len and indexing
    --  whenever xs does; as with Python's map, more lists give the function
    --  more arguments (Haskell's zipWith)
    """  #174 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #174 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #174 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #174 (line in Coconut source)
        if not _coconut_match_check_0:  #183 (line in Coconut source)
            if _coconut_match_args_len >= 1 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                _coconut_match_set_name_xss = _coconut_match_args[1:]  #183 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #183 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_0  #183 (line in Coconut source)
                if not _coconut_match_kwargs:  #183 (line in Coconut source)
                    _coconut_match_check_0 = True  #183 (line in Coconut source)
            if _coconut_match_check_0:  #183 (line in Coconut source)
                func = _coconut_match_set_name_func  #183 (line in Coconut source)
                xss = _coconut_match_set_name_xss  #183 (line in Coconut source)

                return _coconut_tail_call_of(_builtin_map)(func, *xss)  #183 (line in Coconut source)



        if _coconut_match_check_0 is False:  #174 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\map[A, B]', _coconut_match_args, _coconut_match_kwargs)  #174 (line in Coconut source)




_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #186 (line in Coconut source)

@_coconut_tco  #189 (line in Coconut source)
def reverse(xs: _coconut.typing.Iterable[_coconut_typevar_A_11]) -> _coconut.typing.Iterable[_coconut_typevar_A_11]:  #186 (line in Coconut source)
    """
    reverse :: [a] -> [a]
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, reversed(list(xs)))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverse)  #186 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #193 (line in Coconut source)

def at(xs: _coconut.typing.Iterable[_coconut_typevar_A_12], n: int) -> _coconut_typevar_A_12:  #193 (line in Coconut source)
    """
    at :: [a] -> Int -> a
    at = (!!)
    """  #197 (line in Coconut source)
    if n < 0:  #198 (line in Coconut source)
        raise IndexError("Prelude.!!: negative index")  #199 (line in Coconut source)
    return _coconut_iter_getitem(xs, n)  #200 (line in Coconut source)


# List transformations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(at)  #193 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #206 (line in Coconut source)

@_coconut_tco  #209 (line in Coconut source)
def intersperse(sep: _coconut_typevar_A_13, xs: _coconut.typing.Iterable[_coconut_typevar_A_13]) -> _coconut.typing.Iterable[_coconut_typevar_A_13]:  #206 (line in Coconut source)
    """
    intersperse :: a -> [a] -> [a]
    """  #209 (line in Coconut source)
    _coconut_where_items_0 = (  #211 (line in Coconut source)
        _coconut_iter_getitem(((flatten)(  #214 (line in Coconut source)
        (map)(lambda x: (sep, x),  #213 (line in Coconut source)
        xs))), (_coconut.slice(1, None))))  #212 (line in Coconut source)


    if (_coconut.isinstance)(xs, str):  #210 (line in Coconut source)
        return _coconut_tail_call_of(_like)(xs, _coconut_where_items_0)  #210 (line in Coconut source)
    return _coconut_where_items_0  #210 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperse)  #206 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #219 (line in Coconut source)

@_coconut_tco  #223 (line in Coconut source)
def intercalate(sep: _coconut.typing.Iterable[_coconut_typevar_A_14], xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_14]]) -> _coconut.typing.Iterable[_coconut_typevar_A_14]:  #219 (line in Coconut source)
    """
    intercalate :: [a] -> [[a]] -> [a]
    -- the result is a str if sep is a str
    """  #223 (line in Coconut source)
    if (_coconut.isinstance)(sep, str):  #224 (line in Coconut source)
        return _coconut_tail_call_of(sep.join)(xss)  # type: ignore  #225 (line in Coconut source)
    return (  #226 (line in Coconut source)
        (flatten)(  #231 (line in Coconut source)
        _coconut_iter_getitem(((flatten)(  #229 (line in Coconut source)
        (map)(lambda xs: (sep, xs),  #228 (line in Coconut source)
        xss))), (_coconut.slice(1, None)))))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intercalate)  #219 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #235 (line in Coconut source)

@_coconut_tco  #239 (line in Coconut source)
def transpose(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_15]]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_15]]:  #235 (line in Coconut source)
    """
    transpose :: [[a]] -> [[a]]
    -- rows may have different lengths, as in Haskell
    """  #239 (line in Coconut source)
    columns = (map)(  #240 (line in Coconut source)
        lambda row: [x for x in row if x is not _missing],  #241 (line in Coconut source)
        zip_longest(*xss, fillvalue=_missing))  #240 (line in Coconut source)
    return _coconut_tail_call_of(_built_all)(columns, columns)  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transpose)  #235 (line in Coconut source)


_missing = sentinel("_missing")  #246 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #249 (line in Coconut source)

@_coconut_tco  #254 (line in Coconut source)
def subsequences(xs: _coconut.typing.Iterable[_coconut_typevar_A_16]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_16]]:  #249 (line in Coconut source)
    """
    subsequences :: [a] -> [[a]]
    -- in the same order as Haskell's (lazily for more than 20 elements,
    --  which have over a million)
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of(_built_up_to)(  #255 (line in Coconut source)
        20,  #256 (line in Coconut source)
        xs,  #257 (line in Coconut source)
        (map)(_coconut_partial(_like, xs), (flatten)((map)(_coconut.operator.itemgetter((1)), scan(_with_added, xs, ([[],], [[],]))))))  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subsequences)  #249 (line in Coconut source)


def _with_added(acc: T.Any, x: T.Any) -> T.Any:  #262 (line in Coconut source)
    """The subsequences so far, and the ones among them that end in x."""  #263 (line in Coconut source)
    seen = acc[0]  #264 (line in Coconut source)
    added = [ys + [x,] for ys in seen]  #265 (line in Coconut source)
    return (seen + added, added)  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_added)  #262 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #269 (line in Coconut source)

@_coconut_tco  #274 (line in Coconut source)
def permutations(xs: _coconut.typing.Iterable[_coconut_typevar_A_17]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_17]]:  #269 (line in Coconut source)
    """
    permutations :: [a] -> [[a]]
    -- in the same order as Haskell's (lazily for more than 9 elements,
    --  which have millions)
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(_built_up_to)(9, xs, (map)(_coconut_partial(_like, xs), _all_perms(list(xs))))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(permutations)  #269 (line in Coconut source)


def _all_perms(xs: T.List[T.Any]) -> _coconut.typing.Iterable[T.List[T.Any]]:  #278 (line in Coconut source)
    return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: [xs,], lambda: _perms(xs, []))))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_perms)  #278 (line in Coconut source)


if TYPE_CHECKING:  #281 (line in Coconut source)
    def _perms(ts: T.List[T.Any], before: T.List[T.Any]) -> _coconut.typing.Iterable[T.List[T.Any]]:  #281 (line in Coconut source)
        """The permutations that move an element of ts to somewhere among the ones before it, which are given reversed."""  #281 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((ts,)))  #284 (line in Coconut source)
        if _coconut.isinstance(ts, _coconut.abc.Sequence) and _coconut.len(ts) == 0:  #284 (line in Coconut source)
            return ()  #284 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((ts,)))  #285 (line in Coconut source)
        if _coconut.isinstance(ts, _coconut.abc.Sequence) and _coconut.len(ts) >= 1:  #285 (line in Coconut source)
            t = ts[0]  # pyright: ignore[reportGeneralTypeIssues]  #285 (line in Coconut source)
            _coconut_case_ts_0 = _coconut.list(ts)[1:]  #286 (line in Coconut source)
            return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in  #286 (line in Coconut source)
                (lambda: (  #285 (line in Coconut source)
                ys[:i] + [t,] + ys[i:] + _coconut_case_ts_0 for ys in _all_perms(before) for i in range(len(ys))),  #286 (line in Coconut source)
                lambda: _perms(_coconut_case_ts_0, [t,] + before))))  #287 (line in Coconut source)


        # Reducing lists (folds):

        raise _coconut.NotImplementedError  #281 (line in Coconut source)
else:  #281 (line in Coconut source)
    @_coconut_match_params('1 ts, before', {"ts": 'T.List[T.Any]', "before": 'T.List[T.Any]', "return": '_coconut.typing.Iterable[T.List[T.Any]]'})  #281 (line in Coconut source)
    def _perms(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #281 (line in Coconut source)
        """The permutations that move an element of ts to somewhere among the ones before it, which are given reversed."""  #281 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #281 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #281 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #281 (line in Coconut source)
        if not _coconut_match_check_1:  #284 (line in Coconut source)
            if _coconut_match_args_len == 2:  #284 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #284 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 0):  #284 (line in Coconut source)
                    if not _coconut_match_kwargs:  #284 (line in Coconut source)
                        _coconut_match_check_1 = True  #284 (line in Coconut source)
            if _coconut_match_check_1:  #284 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #284 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([], _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #284 (line in Coconut source)

                return ()  #284 (line in Coconut source)

        if not _coconut_match_check_1:  #285 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("before" in _coconut_match_kwargs)):  #285 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #285 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("before")  #285 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) >= 1):  #285 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_2[0]  #285 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_match_temp_3  #285 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut.list(_coconut_match_temp_2)[1:]  #285 (line in Coconut source)
                    _coconut_match_set_name_ts = _coconut_match_temp_4  #285 (line in Coconut source)
                    if not _coconut_match_kwargs:  #285 (line in Coconut source)
                        _coconut_match_check_1 = True  #285 (line in Coconut source)
            if _coconut_match_check_1:  #285 (line in Coconut source)
                t = _coconut_match_set_name_t  #285 (line in Coconut source)
                ts = _coconut_match_set_name_ts  #285 (line in Coconut source)
                before = _coconut_match_set_name_before  #285 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #285 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([t] + ts, before)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #285 (line in Coconut source)

                return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in  #286 (line in Coconut source)
                    (lambda: (  #285 (line in Coconut source)
                    ys[:i] + [t,] + ys[i:] + ts for ys in _all_perms(before) for i in range(len(ys))),  #286 (line in Coconut source)
                    lambda: _perms(ts, [t,] + before))))  #287 (line in Coconut source)





        if _coconut_match_check_1 is False:  #281 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _perms', _coconut_match_args, _coconut_match_kwargs)  #281 (line in Coconut source)




foldl1_ = foldl1  #292 (line in Coconut source)


# Building lists:


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #298 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #298 (line in Coconut source)

def scanl(func: _coconut.typing.Callable[[_coconut_typevar_B_1, _coconut_typevar_A_18], _coconut_typevar_B_1], init: _coconut_typevar_B_1, xs: _coconut.typing.Iterable[_coconut_typevar_A_18]) -> _coconut.typing.Iterable[_coconut_typevar_B_1]:  #298 (line in Coconut source)
    """
    scanl :: (b -> a -> b) -> b -> [a] -> [b]
    """  #301 (line in Coconut source)
    return scan(func, xs, init)  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl)  #298 (line in Coconut source)


scanl_ = scanl  #305 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #308 (line in Coconut source)

def scanl1(func: _coconut.typing.Callable[[_coconut_typevar_A_19, _coconut_typevar_A_19], _coconut_typevar_A_19], xs: _coconut.typing.Iterable[_coconut_typevar_A_19]) -> _coconut.typing.Iterable[_coconut_typevar_A_19]:  #308 (line in Coconut source)
    """
    scanl1 :: (a -> a -> a) -> [a] -> [a]
    """  #311 (line in Coconut source)
    return scan(func, xs)  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl1)  #308 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #315 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #315 (line in Coconut source)

def scanr(func: _coconut.typing.Callable[[_coconut_typevar_A_20, _coconut_typevar_B_2], _coconut_typevar_B_2], init: _coconut_typevar_B_2, xs: _coconut.typing.Iterable[_coconut_typevar_A_20]) -> _coconut.typing.Sequence[_coconut_typevar_B_2]:  #315 (line in Coconut source)
    """
    scanr :: (a -> b -> b) -> b -> [a] -> [b]
    """  #318 (line in Coconut source)
    return (  #319 (line in Coconut source)
        (list)(  #323 (line in Coconut source)
        (reversed)(  #322 (line in Coconut source)
        (list)(  #321 (line in Coconut source)
        scan(lambda acc, x: func(x, acc), reversed(list(xs)), init)))))  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr)  #315 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #327 (line in Coconut source)

def scanr1(func: _coconut.typing.Callable[[_coconut_typevar_A_21, _coconut_typevar_A_21], _coconut_typevar_A_21], xs: _coconut.typing.Iterable[_coconut_typevar_A_21]) -> _coconut.typing.Sequence[_coconut_typevar_A_21]:  #327 (line in Coconut source)
    """
    scanr1 :: (a -> a -> a) -> [a] -> [a]
    """  #330 (line in Coconut source)
    return (  #331 (line in Coconut source)
        (list)(  #335 (line in Coconut source)
        (reversed)(  #334 (line in Coconut source)
        (list)(  #333 (line in Coconut source)
        scan(lambda acc, x: func(x, acc), reversed(list(xs)))))))  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr1)  #327 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #339 (line in Coconut source)

@_coconut_tco  #343 (line in Coconut source)
def iterate(func: _coconut.typing.Callable[[_coconut_typevar_A_22], _coconut_typevar_A_22], x: _coconut_typevar_A_22) -> _coconut.typing.Iterable[_coconut_typevar_A_22]:  #339 (line in Coconut source)
    """
    iterate :: (a -> a) -> a -> [a]
    -- the result is Coconut's iterate, which is lazy and memoized
    """  #343 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_iterate)(func, x)  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterate)  #339 (line in Coconut source)


iterate_ = iterate  #347 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #350 (line in Coconut source)

@_coconut_tco  #354 (line in Coconut source)
def repeat(x: _coconut_typevar_A_23) -> _coconut.typing.Iterable[_coconut_typevar_A_23]:  #350 (line in Coconut source)
    """
    repeat :: a -> [a]
    -- Coconut's cycle of a single item (lazy, indexable, and reiterable)
    """  #354 (line in Coconut source)
    return _coconut_tail_call_of(cycle)((x,))  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeat)  #350 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #358 (line in Coconut source)

def replicate(n: int, x: _coconut_typevar_A_24) -> _coconut.typing.Sequence[_coconut_typevar_A_24]:  #358 (line in Coconut source)
    """
    replicate :: Int -> a -> [a]
    """  #361 (line in Coconut source)
    return [x,] * max(n, 0)  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #358 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #365 (line in Coconut source)

@_coconut_tco  #368 (line in Coconut source)
def cycle(xs: _coconut.typing.Iterable[_coconut_typevar_A_25]) -> _coconut.typing.Iterable[_coconut_typevar_A_25]:  #365 (line in Coconut source)
    """
    cycle :: [a] -> [a]
    """  #368 (line in Coconut source)
    items = reiterable(xs)  #369 (line in Coconut source)
    if null(items):  #370 (line in Coconut source)
        _require_some("cycle")  #371 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_cycle)(items)  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cycle)  #365 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #375 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #375 (line in Coconut source)

@_coconut_tco  #378 (line in Coconut source)
def unfoldr(func: _coconut.typing.Callable[[_coconut_typevar_B_3], Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_26, _coconut_typevar_B_3])]], seed: _coconut_typevar_B_3) -> _coconut.typing.Iterable[_coconut_typevar_A_26]:  #375 (line in Coconut source)
    """
    unfoldr :: (b -> Maybe (a, b)) -> b -> [a]
    """  #378 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(lambda b: maybe(None, ident, func(b)), seed)  #379 (line in Coconut source)


# Sublists:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #375 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #385 (line in Coconut source)

def take(n: int, xs: _coconut.typing.Iterable[_coconut_typevar_A_27]) -> _coconut.typing.Iterable[_coconut_typevar_A_27]:  #385 (line in Coconut source)
    """
    take :: Int -> [a] -> [a]
    """  #388 (line in Coconut source)
    return _coconut_iter_getitem(xs, _coconut.slice(None, max(n, 0)))  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #385 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #392 (line in Coconut source)

def drop(n: int, xs: _coconut.typing.Iterable[_coconut_typevar_A_28]) -> _coconut.typing.Iterable[_coconut_typevar_A_28]:  #392 (line in Coconut source)
    """
    drop :: Int -> [a] -> [a]
    """  #395 (line in Coconut source)
    return _coconut_iter_getitem(xs, _coconut.slice(max(n, 0), None))  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #392 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #399 (line in Coconut source)

def splitAt(n: int, xs: _coconut.typing.Iterable[_coconut_typevar_A_29]) -> (_coconut.typing.Tuple[_coconut.typing.Iterable[_coconut_typevar_A_29], _coconut.typing.Iterable[_coconut_typevar_A_29]]):  #399 (line in Coconut source)
    """
    splitAt :: Int -> [a] -> ([a], [a])
    """  #402 (line in Coconut source)
    _coconut_where_items_1 = reiterable(xs)  #404 (line in Coconut source)


    return (take(n, _coconut_where_items_1), drop(n, _coconut_where_items_1))  #403 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #399 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #407 (line in Coconut source)

@_coconut_tco  #410 (line in Coconut source)
def takeWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_30], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_30]) -> _coconut.typing.Iterable[_coconut_typevar_A_30]:  #407 (line in Coconut source)
    """
    takeWhile :: (a -> Bool) -> [a] -> [a]
    """  #410 (line in Coconut source)
    _coconut_where_items_2 = takewhile(pred, xs)  #412 (line in Coconut source)


    if (_coconut.isinstance)(xs, str):  #411 (line in Coconut source)
        return _coconut_tail_call_of(_like)(xs, _coconut_where_items_2)  #411 (line in Coconut source)
    return _coconut_where_items_2  #411 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #407 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #415 (line in Coconut source)

@_coconut_tco  #418 (line in Coconut source)
def dropWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_31], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_31]) -> _coconut.typing.Iterable[_coconut_typevar_A_31]:  #415 (line in Coconut source)
    """
    dropWhile :: (a -> Bool) -> [a] -> [a]
    """  #418 (line in Coconut source)
    _coconut_where_items_3 = dropwhile(pred, xs)  #420 (line in Coconut source)


    if (_coconut.isinstance)(xs, str):  #419 (line in Coconut source)
        return _coconut_tail_call_of(_like)(xs, _coconut_where_items_3)  #419 (line in Coconut source)
    return _coconut_where_items_3  #419 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #415 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #423 (line in Coconut source)

@_coconut_tco  #426 (line in Coconut source)
def dropWhileEnd(pred: _coconut.typing.Callable[[_coconut_typevar_A_32], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_32]) -> _coconut.typing.Sequence[_coconut_typevar_A_32]:  #423 (line in Coconut source)
    """
    dropWhileEnd :: (a -> Bool) -> [a] -> [a]
    """  #426 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, (reversed)((list)(dropwhile(pred, reversed(list(xs))))))  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileEnd)  #423 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #430 (line in Coconut source)

def span(pred: _coconut.typing.Callable[[_coconut_typevar_A_33], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_33]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_33], _coconut.typing.Sequence[_coconut_typevar_A_33]]):  #430 (line in Coconut source)
    """
    span :: (a -> Bool) -> [a] -> ([a], [a])
    """  #433 (line in Coconut source)
    _coconut_where_items_4 = reiterable(xs)  #435 (line in Coconut source)


    return (_built(xs, takewhile(pred, _coconut_where_items_4)), _built(xs, dropwhile(pred, _coconut_where_items_4)))  #434 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #430 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #438 (line in Coconut source)

@_coconut_tco  #442 (line in Coconut source)
def break_(pred: _coconut.typing.Callable[[_coconut_typevar_A_34], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_34]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_34], _coconut.typing.Sequence[_coconut_typevar_A_34]]):  #438 (line in Coconut source)
    """
    break_ :: (a -> Bool) -> [a] -> ([a], [a])
    break_ = break
    """  #442 (line in Coconut source)
    return _coconut_tail_call_of(span)(lambda x: not pred(x), xs)  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(break_)  #438 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #446 (line in Coconut source)

@_coconut_tco  #449 (line in Coconut source)
def stripPrefix(prefix: _coconut.typing.Iterable[_coconut_typevar_A_35], xs: _coconut.typing.Iterable[_coconut_typevar_A_35]) -> Maybe[_coconut.typing.Iterable[_coconut_typevar_A_35]]:  #446 (line in Coconut source)
    """
    stripPrefix :: Eq a => [a] -> [a] -> Maybe [a]
    """  #449 (line in Coconut source)
    _coconut_where_items_5 = xs if (_coconut.isinstance)(xs, str) else reiterable(xs)  #455 (line in Coconut source)


    if isPrefixOf(prefix, _coconut_where_items_5):  #452 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_built(xs, _coconut_iter_getitem(_coconut_where_items_5, _coconut.slice(length(prefix), None))))  #451 (line in Coconut source)
    return nothing  #453 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripPrefix)  #446 (line in Coconut source)


_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #458 (line in Coconut source)

def stripSuffix(suffix: _coconut.typing.Iterable[_coconut_typevar_A_36], xs: _coconut.typing.Iterable[_coconut_typevar_A_36]) -> Maybe[_coconut.typing.Iterable[_coconut_typevar_A_36]]:  #458 (line in Coconut source)
    """
    import Data.List (stripSuffix)  -- from the extra package
    stripSuffix :: Eq a => [a] -> [a] -> Maybe [a]
    """  #462 (line in Coconut source)
    return (fmap)(reverse, stripPrefix(reverse(suffix), reverse(xs)))  # type: ignore  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripSuffix)  #458 (line in Coconut source)


_coconut_typevar_A_37 = _coconut.typing.TypeVar("_coconut_typevar_A_37", infer_variance=True)  #466 (line in Coconut source)

@_coconut_tco  #469 (line in Coconut source)
def group(xs: _coconut.typing.Iterable[_coconut_typevar_A_37]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_37]]:  #466 (line in Coconut source)
    """
    group :: Eq a => [a] -> [[a]]
    """  #469 (line in Coconut source)
    return _coconut_tail_call_of(groupBy)((_coconut.operator.eq), xs)  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group)  #466 (line in Coconut source)


_coconut_typevar_A_38 = _coconut.typing.TypeVar("_coconut_typevar_A_38", infer_variance=True)  #473 (line in Coconut source)

@_coconut_tco  #477 (line in Coconut source)
def groupBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_38, _coconut_typevar_A_38], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_38]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_38]]:  #473 (line in Coconut source)
    """
    groupBy :: (a -> a -> Bool) -> [a] -> [[a]]
    -- each element is compared to the first element of its group, as in Haskell
    """  #477 (line in Coconut source)
    # (each x with the number and the first element of its group)
    # (typed as Any, since there's no first element to start with)
    same: T.Any = eq_func  #480 (line in Coconut source)
    if TYPE_CHECKING:  #481 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_like(xs, map(_coconut.operator.itemgetter((2)), found))) for [_coconut_wildcard, found] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #489 (line in Coconut source)
    else:  #481 (line in Coconut source)
        @_coconut_tco  #481 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #481 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #481 (line in Coconut source)
            if TYPE_CHECKING:  #481 (line in Coconut source)
                _coconut_match_set_name_found = _coconut.unmatched  #481 (line in Coconut source)
                found = _coconut.unmatched  #489 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #489 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #481 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #481 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, found))', _coconut_match_args, _coconut_match_kwargs)  #481 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_args[0]  #481 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #481 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, found))', _coconut_match_args, _coconut_match_kwargs)  #481 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_5[1]  #481 (line in Coconut source)
            if _coconut_match_kwargs:  #481 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, found))', _coconut_match_args, _coconut_match_kwargs)  #481 (line in Coconut source)
            found = _coconut_match_set_name_found  #481 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #481 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, found))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #481 (line in Coconut source)
            return _coconut_tail_call_of(_like)(xs, map(_coconut.operator.itemgetter((2)), found))  #489 (line in Coconut source)

    if TYPE_CHECKING:  #481 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0, x: ([((n, first, x) if n and same(first, x) else (  #483 (line in Coconut source)
                    n + 1, x, x)) for  #484 (line in Coconut source)
                [n, first, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #483 (line in Coconut source)
    else:  #481 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0, x')  #481 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #481 (line in Coconut source)
            if TYPE_CHECKING:  #481 (line in Coconut source)
                _coconut_match_set_name_n = _coconut.unmatched  #481 (line in Coconut source)
                _coconut_match_set_name_first = _coconut.unmatched  #481 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #481 (line in Coconut source)
                n = _coconut.unmatched  #483 (line in Coconut source)
                first = _coconut.unmatched  #483 (line in Coconut source)
                x = _coconut.unmatched  #483 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #481 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #481 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs))):  #481 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((n, first, _), x)', _coconut_match_args, _coconut_match_kwargs)  #481 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_args[0]  #481 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #481 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 3)):  #481 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((n, first, _), x)', _coconut_match_args, _coconut_match_kwargs)  #481 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_match_temp_6[0]  #481 (line in Coconut source)
            _coconut_match_set_name_first = _coconut_match_temp_6[1]  #481 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_7  #481 (line in Coconut source)
            if _coconut_match_kwargs:  #481 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((n, first, _), x)', _coconut_match_args, _coconut_match_kwargs)  #481 (line in Coconut source)
            n = _coconut_match_set_name_n  #481 (line in Coconut source)
            first = _coconut_match_set_name_first  #481 (line in Coconut source)
            x = _coconut_match_set_name_x  #481 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #481 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((n, first, _), x)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #481 (line in Coconut source)
            return (n, first, x) if n and same(first, x) else (  #483 (line in Coconut source)
                        n + 1, x, x)  #484 (line in Coconut source)

    return _coconut_tail_call_of(_built_all)(xs,  #481 (line in Coconut source)
        (map)(((lambda _coconut_lambda_arg_0: ([(_like(xs, map(_coconut.operator.itemgetter((2)), found))) for [_coconut_wildcard, found] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0), (_coconut_complex_partial(_groupby, {1: _coconut.operator.itemgetter((0))}, 2  #489 (line in Coconut source)
        , ()))(_coconut_iter_getitem((scan((  #481 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0, x: ([((n, first, x) if n and same(first, x) else (  #483 (line in Coconut source)
                n + 1, x, x)) for  #484 (line in Coconut source)
            [n, first, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)),  #483 (line in Coconut source)
        xs,  #487 (line in Coconut source)
        (0, None, None))), (_coconut.slice(1, None))))))  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #473 (line in Coconut source)


_coconut_typevar_A_39 = _coconut.typing.TypeVar("_coconut_typevar_A_39", infer_variance=True)  #492 (line in Coconut source)

@_coconut_tco  #495 (line in Coconut source)
def inits(xs: _coconut.typing.Iterable[_coconut_typevar_A_39]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_39]]:  #492 (line in Coconut source)
    """
    inits :: [a] -> [[a]]
    """  #495 (line in Coconut source)
    if is_finite(xs):  #496 (line in Coconut source)
        items: T.Any = xs if (_coconut.isinstance)(xs, (str, list)) else list(xs)  #497 (line in Coconut source)
        return [items[:n] for n in range(len(items) + 1)]  #498 (line in Coconut source)
    return _coconut_tail_call_of(_built_all)(xs, scan(lambda ys, x: ys + [x,], xs, []))  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inits)  #492 (line in Coconut source)


_coconut_typevar_A_40 = _coconut.typing.TypeVar("_coconut_typevar_A_40", infer_variance=True)  #502 (line in Coconut source)

@_coconut_tco  #505 (line in Coconut source)
def tails(xs: _coconut.typing.Iterable[_coconut_typevar_A_40]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_40]]:  #502 (line in Coconut source)
    """
    tails :: [a] -> [[a]]
    """  #505 (line in Coconut source)
    if is_finite(xs):  #506 (line in Coconut source)
        items: T.Any = xs if (_coconut.isinstance)(xs, (str, list)) else list(xs)  #507 (line in Coconut source)
        return [items[n:] for n in range(len(items) + 1)]  #508 (line in Coconut source)
    longer = (takewhile)(  #509 (line in Coconut source)
        lambda ys: not null(ys),  #510 (line in Coconut source)
        _builtin_iterate(lambda ys: reiterable(_coconut_iter_getitem(ys, _coconut.slice(1, None))), reiterable(xs)))  #509 (line in Coconut source)
    return _coconut_tail_call_of(_built_all)(xs, _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: longer), lambda: ([],)))))  #512 (line in Coconut source)


# Predicates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails)  #502 (line in Coconut source)


if TYPE_CHECKING:  #518 (line in Coconut source)
    _coconut_typevar_A_41 = _coconut.typing.TypeVar("_coconut_typevar_A_41", infer_variance=True)  #518 (line in Coconut source)
    @_coconut_tco  #518 (line in Coconut source)
    def isPrefixOf(prefix: _coconut.typing.Iterable[_coconut_typevar_A_41], xs: _coconut.typing.Iterable[_coconut_typevar_A_41]) -> bool:  #518 (line in Coconut source)
        """
    isPrefixOf :: Eq a => [a] -> [a] -> Bool
    """  #518 (line in Coconut source)

        if _coconut.isinstance(prefix, str) and _coconut.isinstance(xs, str):  #523 (line in Coconut source)
            _coconut_case_prefix_0 = prefix  #523 (line in Coconut source)
            _coconut_case_xs_0 = xs  #523 (line in Coconut source)
            return _coconut_case_xs_0.startswith(_coconut_case_prefix_0)  #523 (line in Coconut source)
        _coconut_where_items_6: T.Iterator[T.Any] = iter(xs)  #525 (line in Coconut source)


        return _builtins.all((next(_coconut_where_items_6, _missing) == x for x in prefix))  #524 (line in Coconut source)

else:  #518 (line in Coconut source)
    @_coconut_tco  #518 (line in Coconut source)
    @_coconut_match_params('0 prefix, xs', {"return": 'bool'})  #518 (line in Coconut source)
    def isPrefixOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #518 (line in Coconut source)
        """
    isPrefixOf :: Eq a => [a] -> [a] -> Bool
    """  #518 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #518 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #518 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #518 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #518 (line in Coconut source)
        if not _coconut_match_check_2:  #523 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #523 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("prefix" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #523 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("prefix")  #523 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #523 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_8, str):  #523 (line in Coconut source)
                    _coconut_match_set_name_prefix = _coconut_match_temp_8  #523 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_9, str):  #523 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_9  #523 (line in Coconut source)
                        if not _coconut_match_kwargs:  #523 (line in Coconut source)
                            _coconut_match_check_2 = True  #523 (line in Coconut source)
            if _coconut_match_check_2:  #523 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #523 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #523 (line in Coconut source)

                return _coconut_tail_call_of(xs.startswith)(prefix)  #523 (line in Coconut source)

        if not _coconut_match_check_2:  #524 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #524 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("prefix" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #524 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("prefix")  #524 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #524 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_match_temp_10  #524 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_11  #524 (line in Coconut source)
                if not _coconut_match_kwargs:  #524 (line in Coconut source)
                    _coconut_match_check_2 = True  #524 (line in Coconut source)
            if _coconut_match_check_2:  #524 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #524 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #524 (line in Coconut source)

                _coconut_where_items_6: T.Iterator[T.Any] = iter(xs)  #525 (line in Coconut source)


                return _coconut_tail_call_of(_builtins.all)((next(_coconut_where_items_6, _missing) == x for x in prefix))  #524 (line in Coconut source)


        if _coconut_match_check_2 is False:  #518 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def isPrefixOf[A]', _coconut_match_args, _coconut_match_kwargs)  #518 (line in Coconut source)




if TYPE_CHECKING:  #528 (line in Coconut source)
    _coconut_typevar_A_42 = _coconut.typing.TypeVar("_coconut_typevar_A_42", infer_variance=True)  #528 (line in Coconut source)
    @_coconut_tco  #528 (line in Coconut source)
    def isSuffixOf(suffix: _coconut.typing.Iterable[_coconut_typevar_A_42], xs: _coconut.typing.Iterable[_coconut_typevar_A_42]) -> bool:  #528 (line in Coconut source)
        """
    isSuffixOf :: Eq a => [a] -> [a] -> Bool
    """  #528 (line in Coconut source)

        if _coconut.isinstance(suffix, str) and _coconut.isinstance(xs, str):  #533 (line in Coconut source)
            _coconut_case_suffix_0 = suffix  #533 (line in Coconut source)
            _coconut_case_xs_1 = xs  #533 (line in Coconut source)
            return _coconut_case_xs_1.endswith(_coconut_case_suffix_0)  #533 (line in Coconut source)
        _coconut_where_items_7 = list(xs)  #535 (line in Coconut source)
        # (enough of it to tell if it's longer)
        _coconut_where_end_0 = list(_coconut_iter_getitem(suffix, _coconut.slice(None, len(_coconut_where_items_7) + 1)))  #537 (line in Coconut source)


        return not _coconut_where_end_0 or _coconut_where_items_7[-len(_coconut_where_end_0):] == _coconut_where_end_0  #534 (line in Coconut source)

else:  #528 (line in Coconut source)
    @_coconut_tco  #528 (line in Coconut source)
    @_coconut_match_params('0 suffix, xs', {"return": 'bool'})  #528 (line in Coconut source)
    def isSuffixOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #528 (line in Coconut source)
        """
    isSuffixOf :: Eq a => [a] -> [a] -> Bool
    """  #528 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #528 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #528 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #528 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #528 (line in Coconut source)
        if not _coconut_match_check_3:  #533 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #533 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("suffix" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #533 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("suffix")  #533 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #533 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_12, str):  #533 (line in Coconut source)
                    _coconut_match_set_name_suffix = _coconut_match_temp_12  #533 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_13, str):  #533 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_13  #533 (line in Coconut source)
                        if not _coconut_match_kwargs:  #533 (line in Coconut source)
                            _coconut_match_check_3 = True  #533 (line in Coconut source)
            if _coconut_match_check_3:  #533 (line in Coconut source)
                suffix = _coconut_match_set_name_suffix  #533 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #533 (line in Coconut source)

                return _coconut_tail_call_of(xs.endswith)(suffix)  #533 (line in Coconut source)

        if not _coconut_match_check_3:  #534 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #534 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("suffix" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #534 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("suffix")  #534 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #534 (line in Coconut source)
                _coconut_match_set_name_suffix = _coconut_match_temp_14  #534 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_15  #534 (line in Coconut source)
                if not _coconut_match_kwargs:  #534 (line in Coconut source)
                    _coconut_match_check_3 = True  #534 (line in Coconut source)
            if _coconut_match_check_3:  #534 (line in Coconut source)
                suffix = _coconut_match_set_name_suffix  #534 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #534 (line in Coconut source)

                _coconut_where_items_7 = list(xs)  #535 (line in Coconut source)

                _coconut_where_end_0 = list(_coconut_iter_getitem(suffix, _coconut.slice(None, len(_coconut_where_items_7) + 1)))  #537 (line in Coconut source)


                return not _coconut_where_end_0 or _coconut_where_items_7[-len(_coconut_where_end_0):] == _coconut_where_end_0  #534 (line in Coconut source)


        if _coconut_match_check_3 is False:  #528 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def isSuffixOf[A]', _coconut_match_args, _coconut_match_kwargs)  #528 (line in Coconut source)




if TYPE_CHECKING:  #540 (line in Coconut source)
    _coconut_typevar_A_43 = _coconut.typing.TypeVar("_coconut_typevar_A_43", infer_variance=True)  #540 (line in Coconut source)
    @_coconut_tco  #540 (line in Coconut source)
    def isInfixOf(needle: _coconut.typing.Iterable[_coconut_typevar_A_43], haystack: _coconut.typing.Iterable[_coconut_typevar_A_43]) -> bool:  #540 (line in Coconut source)
        """
    isInfixOf :: Eq a => [a] -> [a] -> Bool
    """  #540 (line in Coconut source)

        if _coconut.isinstance(needle, str) and _coconut.isinstance(haystack, str):  #545 (line in Coconut source)
            _coconut_case_needle_0 = needle  #545 (line in Coconut source)
            _coconut_case_haystack_0 = haystack  #545 (line in Coconut source)
            return _coconut_case_needle_0 in _coconut_case_haystack_0  #545 (line in Coconut source)
        return (any)(_coconut_partial(isPrefixOf, reiterable(needle)), tails(haystack))  #546 (line in Coconut source)


else:  #540 (line in Coconut source)
    @_coconut_tco  #540 (line in Coconut source)
    @_coconut_match_params('0 needle, haystack', {"return": 'bool'})  #540 (line in Coconut source)
    def isInfixOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #540 (line in Coconut source)
        """
    isInfixOf :: Eq a => [a] -> [a] -> Bool
    """  #540 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #540 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #540 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #540 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #540 (line in Coconut source)
        if not _coconut_match_check_4:  #545 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #545 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("needle" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("haystack" in _coconut_match_kwargs)):  #545 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("needle")  #545 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("haystack")  #545 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_16, str):  #545 (line in Coconut source)
                    _coconut_match_set_name_needle = _coconut_match_temp_16  #545 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_17, str):  #545 (line in Coconut source)
                        _coconut_match_set_name_haystack = _coconut_match_temp_17  #545 (line in Coconut source)
                        if not _coconut_match_kwargs:  #545 (line in Coconut source)
                            _coconut_match_check_4 = True  #545 (line in Coconut source)
            if _coconut_match_check_4:  #545 (line in Coconut source)
                needle = _coconut_match_set_name_needle  #545 (line in Coconut source)
                haystack = _coconut_match_set_name_haystack  #545 (line in Coconut source)

                return needle in haystack  #545 (line in Coconut source)

        if not _coconut_match_check_4:  #546 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #546 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("needle" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("haystack" in _coconut_match_kwargs)):  #546 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("needle")  #546 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("haystack")  #546 (line in Coconut source)
                _coconut_match_set_name_needle = _coconut_match_temp_18  #546 (line in Coconut source)
                _coconut_match_set_name_haystack = _coconut_match_temp_19  #546 (line in Coconut source)
                if not _coconut_match_kwargs:  #546 (line in Coconut source)
                    _coconut_match_check_4 = True  #546 (line in Coconut source)
            if _coconut_match_check_4:  #546 (line in Coconut source)
                needle = _coconut_match_set_name_needle  #546 (line in Coconut source)
                haystack = _coconut_match_set_name_haystack  #546 (line in Coconut source)

                return _coconut_tail_call_of((any))(_coconut_partial(isPrefixOf, reiterable(needle)), tails(haystack))  #546 (line in Coconut source)



        if _coconut_match_check_4 is False:  #540 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def isInfixOf[A]', _coconut_match_args, _coconut_match_kwargs)  #540 (line in Coconut source)




_coconut_typevar_A_44 = _coconut.typing.TypeVar("_coconut_typevar_A_44", infer_variance=True)  #549 (line in Coconut source)

@_coconut_tco  #552 (line in Coconut source)
def isSubsequenceOf(xs: _coconut.typing.Iterable[_coconut_typevar_A_44], ys: _coconut.typing.Iterable[_coconut_typevar_A_44]) -> bool:  #549 (line in Coconut source)
    """
    isSubsequenceOf :: Eq a => [a] -> [a] -> Bool
    """  #552 (line in Coconut source)
    remaining = iter(ys)  #553 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.all)((x in remaining for x in xs))  #554 (line in Coconut source)


# Searching lists:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubsequenceOf)  #549 (line in Coconut source)


_coconut_typevar_A_45 = _coconut.typing.TypeVar("_coconut_typevar_A_45", infer_variance=True)  #560 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #560 (line in Coconut source)

def lookup(key: _coconut_typevar_A_45, assocs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_45, _coconut_typevar_B_4])]) -> Maybe[_coconut_typevar_B_4]:  #560 (line in Coconut source)
    """
    lookup :: Eq a => a -> [(a, b)] -> Maybe b
    """  #563 (line in Coconut source)
    return (next)((map)(lambda pair: Just(pair[1]), (filter)(lambda pair: pair[0] == key, assocs)), nothing)  # type: ignore  #564 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #560 (line in Coconut source)


_coconut_typevar_A_46 = _coconut.typing.TypeVar("_coconut_typevar_A_46", infer_variance=True)  #567 (line in Coconut source)

@_coconut_tco  #571 (line in Coconut source)
def filter(pred: _coconut.typing.Optional[(_coconut.typing.Callable[[_coconut_typevar_A_46], bool])], xs: _coconut.typing.Iterable[_coconut_typevar_A_46]) -> _coconut.typing.Iterable[_coconut_typevar_A_46]:  #567 (line in Coconut source)
    """
    filter :: (a -> Bool) -> [a] -> [a]
    -- the result is lazy, unless xs is a str, in which case it's a str
    """  #571 (line in Coconut source)
    _coconut_where_items_8 = _builtin_filter(pred, xs)  #573 (line in Coconut source)


    if (_coconut.isinstance)(xs, str):  #572 (line in Coconut source)
        return _coconut_tail_call_of(_like)(xs, _coconut_where_items_8)  #572 (line in Coconut source)
    return _coconut_where_items_8  #572 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #567 (line in Coconut source)


_coconut_typevar_A_47 = _coconut.typing.TypeVar("_coconut_typevar_A_47", infer_variance=True)  #576 (line in Coconut source)

def partition(pred: _coconut.typing.Callable[[_coconut_typevar_A_47], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_47]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_47], _coconut.typing.Sequence[_coconut_typevar_A_47]]):  #576 (line in Coconut source)
    """
    partition :: (a -> Bool) -> [a] -> ([a], [a])
    """  #579 (line in Coconut source)
    _coconut_where_items_9 = reiterable(xs)  #584 (line in Coconut source)


    # Indexing lists:


    return (  #580 (line in Coconut source)
        _built(xs, (filter)(pred, _coconut_where_items_9)),  #581 (line in Coconut source)
        _built(xs, (filter)(lambda x: not pred(x), _coconut_where_items_9)))  #582 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #576 (line in Coconut source)


_coconut_typevar_A_48 = _coconut.typing.TypeVar("_coconut_typevar_A_48", infer_variance=True)  #590 (line in Coconut source)

@_coconut_tco  #593 (line in Coconut source)
def elemIndex(x: _coconut_typevar_A_48, xs: _coconut.typing.Iterable[_coconut_typevar_A_48]) -> Maybe[int]:  #590 (line in Coconut source)
    """
    elemIndex :: Eq a => a -> [a] -> Maybe Int
    """  #593 (line in Coconut source)
    return _coconut_tail_call_of(findIndex)(lambda y: y == x, xs)  #594 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndex)  #590 (line in Coconut source)


_coconut_typevar_A_49 = _coconut.typing.TypeVar("_coconut_typevar_A_49", infer_variance=True)  #597 (line in Coconut source)

@_coconut_tco  #600 (line in Coconut source)
def elemIndices(x: _coconut_typevar_A_49, xs: _coconut.typing.Iterable[_coconut_typevar_A_49]) -> _coconut.typing.Iterable[int]:  #597 (line in Coconut source)
    """
    elemIndices :: Eq a => a -> [a] -> [Int]
    """  #600 (line in Coconut source)
    return _coconut_tail_call_of(findIndices)(lambda y: y == x, xs)  #601 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndices)  #597 (line in Coconut source)


_coconut_typevar_A_50 = _coconut.typing.TypeVar("_coconut_typevar_A_50", infer_variance=True)  #604 (line in Coconut source)

def findIndex(pred: _coconut.typing.Callable[[_coconut_typevar_A_50], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_50]) -> Maybe[int]:  #604 (line in Coconut source)
    """
    findIndex :: (a -> Bool) -> [a] -> Maybe Int
    """  #607 (line in Coconut source)
    return (next)((map)(Just, findIndices(pred, xs)), nothing)  # type: ignore  #608 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #604 (line in Coconut source)


_coconut_typevar_A_51 = _coconut.typing.TypeVar("_coconut_typevar_A_51", infer_variance=True)  #611 (line in Coconut source)

@_coconut_tco  #614 (line in Coconut source)
def findIndices(pred: _coconut.typing.Callable[[_coconut_typevar_A_51], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_51]) -> _coconut.typing.Iterable[int]:  #611 (line in Coconut source)
    """
    findIndices :: (a -> Bool) -> [a] -> [Int]
    """  #614 (line in Coconut source)
    return _coconut_tail_call_of((map))(_coconut.operator.itemgetter((0)),  #615 (line in Coconut source)
        (filter)(lambda ix: pred(ix[1]),  #617 (line in Coconut source)
        enumerate(xs)))  #616 (line in Coconut source)


# Zipping and unzipping lists:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndices)  #611 (line in Coconut source)


if TYPE_CHECKING:  #625 (line in Coconut source)
    _coconut_typevar_A_52 = _coconut.typing.TypeVar("_coconut_typevar_A_52", infer_variance=True)  #625 (line in Coconut source)
    _coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #625 (line in Coconut source)
    @_coconut.typing.overload  #625 (line in Coconut source)
    @_coconut_tco  #625 (line in Coconut source)
    def zip(xs: _coconut.typing.Iterable[_coconut_typevar_A_52], ys: _coconut.typing.Iterable[_coconut_typevar_B_5]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_52, _coconut_typevar_B_5])]:  #625 (line in Coconut source)
        """
    zip :: [a] -> [b] -> [(a, b)]
    -- as with Python's zip, any number of lists will do (see zip3)
    """  #625 (line in Coconut source)

        _coconut_case_xss_0 = (xs, ys,)  #632 (line in Coconut source)
        return _builtin_zip(*_coconut_case_xss_0)  #632 (line in Coconut source)


    @_coconut.typing.overload  #625 (line in Coconut source)
    @_coconut_tco  #625 (line in Coconut source)
    def zip(*xss: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[T.Tuple[T.Any, ...]]:  #625 (line in Coconut source)
        """
    zip :: [a] -> [b] -> [(a, b)]
    -- as with Python's zip, any number of lists will do (see zip3)
    """  #625 (line in Coconut source)

        _coconut_case_xss_0 = xss  #632 (line in Coconut source)
        return _builtin_zip(*_coconut_case_xss_0)  #632 (line in Coconut source)


    @_coconut_tco  #625 (line in Coconut source)
    def zip(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #625 (line in Coconut source)
        """
    zip :: [a] -> [b] -> [(a, b)]
    -- as with Python's zip, any number of lists will do (see zip3)
    """  #625 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #625 (line in Coconut source)
else:  #625 (line in Coconut source)
    @_coconut_tco  #625 (line in Coconut source)
    @_coconut_match_params('0 *xss')  #625 (line in Coconut source)
    def zip(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #625 (line in Coconut source)
        """
    zip :: [a] -> [b] -> [(a, b)]
    -- as with Python's zip, any number of lists will do (see zip3)
    """  #625 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #625 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #625 (line in Coconut source)

        if not _coconut_match_check_5:  #632 (line in Coconut source)
            _coconut_match_set_name_xss = _coconut_match_args[0:]  #632 (line in Coconut source)
            if not _coconut_match_kwargs:  #632 (line in Coconut source)
                _coconut_match_check_5 = True  #632 (line in Coconut source)
            if _coconut_match_check_5:  #632 (line in Coconut source)
                xss = _coconut_match_set_name_xss  #632 (line in Coconut source)

                return _coconut_tail_call_of(_builtin_zip)(*xss)  #632 (line in Coconut source)



        if _coconut_match_check_5 is False:  #625 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\zip[A, B]', _coconut_match_args, _coconut_match_kwargs)  #625 (line in Coconut source)




_coconut_typevar_A_53 = _coconut.typing.TypeVar("_coconut_typevar_A_53", infer_variance=True)  #635 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #635 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #635 (line in Coconut source)

@_coconut_tco  #638 (line in Coconut source)
def zip3(xs: _coconut.typing.Iterable[_coconut_typevar_A_53], ys: _coconut.typing.Iterable[_coconut_typevar_B_6], zs: _coconut.typing.Iterable[_coconut_typevar_C_0]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_53, _coconut_typevar_B_6, _coconut_typevar_C_0])]:  #635 (line in Coconut source)
    """
    zip3 :: [a] -> [b] -> [c] -> [(a, b, c)]
    """  #638 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_zip)(xs, ys, zs)  #639 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip3)  #635 (line in Coconut source)


@_coconut_tco  #642 (line in Coconut source)
def zipN(*xss: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[T.Tuple[T.Any, ...]]:  #642 (line in Coconut source)
    """
    zipN(xs1, xs2, ...) is zip, zip3, zip4, ... for any number of lists
    """  #645 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_zip)(*xss)  #646 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipN)  #642 (line in Coconut source)


zip4 = zip5 = zip6 = zip7 = zipN  #649 (line in Coconut source)


_coconut_typevar_A_54 = _coconut.typing.TypeVar("_coconut_typevar_A_54", infer_variance=True)  #652 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #652 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #652 (line in Coconut source)

@_coconut_tco  #655 (line in Coconut source)
def zipWith(func: _coconut.typing.Callable[[_coconut_typevar_A_54, _coconut_typevar_B_7], _coconut_typevar_C_1], xs: _coconut.typing.Iterable[_coconut_typevar_A_54], ys: _coconut.typing.Iterable[_coconut_typevar_B_7]) -> _coconut.typing.Iterable[_coconut_typevar_C_1]:  #652 (line in Coconut source)
    """
    zipWith :: (a -> b -> c) -> [a] -> [b] -> [c]
    """  #655 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_map)(func, xs, ys)  #656 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #652 (line in Coconut source)


_coconut_typevar_A_55 = _coconut.typing.TypeVar("_coconut_typevar_A_55", infer_variance=True)  #659 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #659 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #659 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #659 (line in Coconut source)

@_coconut_tco  #662 (line in Coconut source)
def zipWith3(func: _coconut.typing.Callable[[_coconut_typevar_A_55, _coconut_typevar_B_8, _coconut_typevar_C_2], _coconut_typevar_D_0], xs: _coconut.typing.Iterable[_coconut_typevar_A_55], ys: _coconut.typing.Iterable[_coconut_typevar_B_8], zs: _coconut.typing.Iterable[_coconut_typevar_C_2]) -> _coconut.typing.Iterable[_coconut_typevar_D_0]:  #659 (line in Coconut source)
    """
    zipWith3 :: (a -> b -> c -> d) -> [a] -> [b] -> [c] -> [d]
    """  #662 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_map)(func, xs, ys, zs)  #663 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith3)  #659 (line in Coconut source)


@_coconut_tco  #666 (line in Coconut source)
def zipWithN(func: _coconut.typing.Callable[..., T.Any], *xss: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[T.Any]:  #666 (line in Coconut source)
    """
    zipWithN(func, xs1, xs2, ...) is zipWith, zipWith3, ... for any number of lists
    """  #669 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_map)(func, *xss)  #670 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWithN)  #666 (line in Coconut source)


zipWith4 = zipWith5 = zipWith6 = zipWith7 = zipWithN  #673 (line in Coconut source)


_coconut_typevar_A_56 = _coconut.typing.TypeVar("_coconut_typevar_A_56", infer_variance=True)  #676 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #676 (line in Coconut source)

@_coconut_tco  #679 (line in Coconut source)
def unzip(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_56, _coconut_typevar_B_9])]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_56], _coconut.typing.Sequence[_coconut_typevar_B_9]]):  #676 (line in Coconut source)
    """
    unzip :: [(a, b)] -> ([a], [b])
    """  #679 (line in Coconut source)
    return _coconut_tail_call_of(unzipN)(pairs, 2)  # type: ignore  #680 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip)  #676 (line in Coconut source)


_coconut_typevar_A_57 = _coconut.typing.TypeVar("_coconut_typevar_A_57", infer_variance=True)  #683 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #683 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #683 (line in Coconut source)

@_coconut_tco  #686 (line in Coconut source)
def unzip3(triples: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_57, _coconut_typevar_B_10, _coconut_typevar_C_3])]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_57], _coconut.typing.Sequence[_coconut_typevar_B_10], _coconut.typing.Sequence[_coconut_typevar_C_3]]):  #683 (line in Coconut source)
    """
    unzip3 :: [(a, b, c)] -> ([a], [b], [c])
    """  #686 (line in Coconut source)
    return _coconut_tail_call_of(unzipN)(triples, 3)  # type: ignore  #687 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip3)  #683 (line in Coconut source)


def unzipN(tuples: _coconut.typing.Iterable[T.Tuple[T.Any, ...]], n: int) -> T.Tuple[T.List[T.Any], ...]:  #690 (line in Coconut source)
    """
    unzipN(tuples, n) is unzip, unzip3, ... for tuples of length n
    """  #693 (line in Coconut source)
    _coconut_where_items_10 = list(tuples)  #695 (line in Coconut source)


    return tuple((list(col) for col in zip(*_coconut_where_items_10))) if _coconut_where_items_10 else ([],) * n  #694 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzipN)  #690 (line in Coconut source)


unzip4 = _coconut_complex_partial(unzipN, {1: 4}, 2, ())  #698 (line in Coconut source)
unzip5 = _coconut_complex_partial(unzipN, {1: 5}, 2, ())  #699 (line in Coconut source)
unzip6 = _coconut_complex_partial(unzipN, {1: 6}, 2, ())  #700 (line in Coconut source)
unzip7 = _coconut_complex_partial(unzipN, {1: 7}, 2, ())  #701 (line in Coconut source)


# Functions on strings:


@_coconut_tco  #707 (line in Coconut source)
def lines(s: str) -> _coconut.typing.Sequence[str]:  #707 (line in Coconut source)
    """
    lines :: String -> [String]
    """  #710 (line in Coconut source)
    if s.endswith("\n"):  #711 (line in Coconut source)
        return s.split("\n")[:-1]  #711 (line in Coconut source)
    if s:  #711 (line in Coconut source)
        return _coconut_tail_call_of(s.split)("\n")  #711 (line in Coconut source)
    return []  #711 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lines)  #707 (line in Coconut source)


@_coconut_tco  #714 (line in Coconut source)
def words(s: str) -> _coconut.typing.Sequence[str]:  #714 (line in Coconut source)
    """
    words :: String -> [String]
    """  #717 (line in Coconut source)
    return _coconut_tail_call_of(s.split)()  #718 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(words)  #714 (line in Coconut source)


def unlines(strs: _coconut.typing.Iterable[str]) -> str:  #721 (line in Coconut source)
    """
    unlines :: [String] -> String
    """  #724 (line in Coconut source)
    return "".join([s + "\n" for s in strs])  #725 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unlines)  #721 (line in Coconut source)


def unwords(strs: _coconut.typing.Iterable[str]) -> str:  #728 (line in Coconut source)
    """
    unwords :: [String] -> String
    """  #731 (line in Coconut source)
    return " ".join(strs)  #732 (line in Coconut source)


# "Set" operations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unwords)  #728 (line in Coconut source)


_coconut_typevar_A_58 = _coconut.typing.TypeVar("_coconut_typevar_A_58", infer_variance=True)  #738 (line in Coconut source)

@_coconut_tco  #742 (line in Coconut source)
def nub(xs: _coconut.typing.Iterable[_coconut_typevar_A_58]) -> _coconut.typing.Iterable[_coconut_typevar_A_58]:  #738 (line in Coconut source)
    """
    nub :: Eq a => [a] -> [a]
    -- O(n^2), as in Haskell, since it only requires Eq (see nubOrd for O(n log n))
    """  #742 (line in Coconut source)
    return _coconut_tail_call_of(nubBy)((_coconut.operator.eq), xs)  #743 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nub)  #738 (line in Coconut source)


_coconut_typevar_A_59 = _coconut.typing.TypeVar("_coconut_typevar_A_59", infer_variance=True)  #746 (line in Coconut source)

@_coconut_tco  #749 (line in Coconut source)
def nubBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_59, _coconut_typevar_A_59], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_59]) -> _coconut.typing.Iterable[_coconut_typevar_A_59]:  #746 (line in Coconut source)
    """
    nubBy :: (a -> a -> Bool) -> [a] -> [a]
    """  #749 (line in Coconut source)
    if TYPE_CHECKING:  #750 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0, x: ([((seen, _missing) if _builtins.any(  #752 (line in Coconut source)
                    (eq_func(y, x) for y in seen))  #753 (line in Coconut source)
                else (seen + (x,), x)) for  #754 (line in Coconut source)
                [seen, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #752 (line in Coconut source)
    else:  #750 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0, x')  #750 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #750 (line in Coconut source)
            if TYPE_CHECKING:  #750 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut.unmatched  #750 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #750 (line in Coconut source)
                seen = _coconut.unmatched  #750 (line in Coconut source)
                x = _coconut.unmatched  #750 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #752 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #750 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs))):  #750 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((seen, _), x)', _coconut_match_args, _coconut_match_kwargs)  #750 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_args[0]  #750 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #750 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_20, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_20) == 2)):  #750 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((seen, _), x)', _coconut_match_args, _coconut_match_kwargs)  #750 (line in Coconut source)
            _coconut_match_set_name_seen = _coconut_match_temp_20[0]  #750 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_21  #750 (line in Coconut source)
            if _coconut_match_kwargs:  #750 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((seen, _), x)', _coconut_match_args, _coconut_match_kwargs)  #750 (line in Coconut source)
            seen = _coconut_match_set_name_seen  #750 (line in Coconut source)
            x = _coconut_match_set_name_x  #750 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #750 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((seen, _), x)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #750 (line in Coconut source)
            return (seen, _missing) if _builtins.any(  #752 (line in Coconut source)
                        (eq_func(y, x) for y in seen)) else (  #753 (line in Coconut source)
                    seen + (x,), x)  #754 (line in Coconut source)

    return _coconut_tail_call_of(_built)(xs,  #750 (line in Coconut source)
        (filter)(lambda x: x is not _missing, (map)(_coconut.operator.itemgetter((1))  #758 (line in Coconut source)
        , scan((  #750 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0, x: ([((seen, _missing) if _builtins.any(  #752 (line in Coconut source)
                (eq_func(y, x) for y in seen))  #753 (line in Coconut source)
            else (seen + (x,), x)) for  #754 (line in Coconut source)
            [seen, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)),  #752 (line in Coconut source)
        xs, ((),  #756 (line in Coconut source)
        _missing)))))  #758 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubBy)  #746 (line in Coconut source)


_coconut_typevar_A_60 = _coconut.typing.TypeVar("_coconut_typevar_A_60", infer_variance=True)  #761 (line in Coconut source)

@_coconut_tco  #766 (line in Coconut source)
def nubOrd(xs: _coconut.typing.Iterable[_coconut_typevar_A_60]) -> _coconut.typing.Iterable[_coconut_typevar_A_60]:  #761 (line in Coconut source)
    """
    import Data.Containers.ListUtils
    nubOrd :: Ord a => [a] -> [a]
    -- requires hashable elements
    """  #766 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, dict.fromkeys(xs))  #767 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubOrd)  #761 (line in Coconut source)


_coconut_typevar_A_61 = _coconut.typing.TypeVar("_coconut_typevar_A_61", infer_variance=True)  #770 (line in Coconut source)

@_coconut_tco  #773 (line in Coconut source)
def delete(x: _coconut_typevar_A_61, xs: _coconut.typing.Iterable[_coconut_typevar_A_61]) -> _coconut.typing.Sequence[_coconut_typevar_A_61]:  #770 (line in Coconut source)
    """
    delete :: Eq a => a -> [a] -> [a]
    """  #773 (line in Coconut source)
    return _coconut_tail_call_of(deleteBy)((_coconut.operator.eq), x, xs)  #774 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #770 (line in Coconut source)


_coconut_typevar_A_62 = _coconut.typing.TypeVar("_coconut_typevar_A_62", infer_variance=True)  #777 (line in Coconut source)

@_coconut_tco  #780 (line in Coconut source)
def deleteBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_62, _coconut_typevar_A_62], bool], x: _coconut_typevar_A_62, xs: _coconut.typing.Iterable[_coconut_typevar_A_62]) -> _coconut.typing.Sequence[_coconut_typevar_A_62]:  #777 (line in Coconut source)
    """
    deleteBy :: (a -> a -> Bool) -> a -> [a] -> [a]
    """  #780 (line in Coconut source)
    _coconut_where_items_11 = reiterable(xs)  #782 (line in Coconut source)
    _coconut_where_is_other_0 = lambda y: not eq_func(x, y)  #783 (line in Coconut source)


    return _coconut_tail_call_of(_built)(xs, _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: takewhile(_coconut_where_is_other_0, _coconut_where_items_11), lambda: _coconut_iter_getitem(dropwhile(_coconut_where_is_other_0, _coconut_where_items_11), _coconut.slice(1, None))))))  #781 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteBy)  #777 (line in Coconut source)


_coconut_typevar_A_63 = _coconut.typing.TypeVar("_coconut_typevar_A_63", infer_variance=True)  #786 (line in Coconut source)

@_coconut_tco  #790 (line in Coconut source)
def difference(xs: _coconut.typing.Iterable[_coconut_typevar_A_63], ys: _coconut.typing.Iterable[_coconut_typevar_A_63]) -> _coconut.typing.Sequence[_coconut_typevar_A_63]:  #786 (line in Coconut source)
    """
    difference :: Eq a => [a] -> [a] -> [a]
    difference = (\\\\)
    """  #790 (line in Coconut source)
    return _coconut_tail_call_of(deleteFirstsBy)((_coconut.operator.eq), xs, ys)  #791 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(difference)  #786 (line in Coconut source)


_coconut_typevar_A_64 = _coconut.typing.TypeVar("_coconut_typevar_A_64", infer_variance=True)  #794 (line in Coconut source)

@_coconut_tco  #797 (line in Coconut source)
def deleteFirstsBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_64, _coconut_typevar_A_64], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_64], ys: _coconut.typing.Iterable[_coconut_typevar_A_64]) -> _coconut.typing.Sequence[_coconut_typevar_A_64]:  #794 (line in Coconut source)
    """
    deleteFirstsBy :: (a -> a -> Bool) -> [a] -> [a] -> [a]
    """  #797 (line in Coconut source)
    return _coconut_tail_call_of(foldl)(lambda acc, y: deleteBy(eq_func, y, acc), _built(xs, xs), ys)  #798 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteFirstsBy)  #794 (line in Coconut source)


_coconut_typevar_A_65 = _coconut.typing.TypeVar("_coconut_typevar_A_65", infer_variance=True)  #801 (line in Coconut source)

@_coconut_tco  #804 (line in Coconut source)
def union(xs: _coconut.typing.Iterable[_coconut_typevar_A_65], ys: _coconut.typing.Iterable[_coconut_typevar_A_65]) -> _coconut.typing.Sequence[_coconut_typevar_A_65]:  #801 (line in Coconut source)
    """
    union :: Eq a => [a] -> [a] -> [a]
    """  #804 (line in Coconut source)
    return _coconut_tail_call_of(unionBy)((_coconut.operator.eq), xs, ys)  #805 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #801 (line in Coconut source)


_coconut_typevar_A_66 = _coconut.typing.TypeVar("_coconut_typevar_A_66", infer_variance=True)  #808 (line in Coconut source)

@_coconut_tco  #811 (line in Coconut source)
def unionBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_66, _coconut_typevar_A_66], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_66], ys: _coconut.typing.Iterable[_coconut_typevar_A_66]) -> _coconut.typing.Sequence[_coconut_typevar_A_66]:  #808 (line in Coconut source)
    """
    unionBy :: (a -> a -> Bool) -> [a] -> [a] -> [a]
    """  #811 (line in Coconut source)
    # (what's added is only worked out if the end of xs is reached)
    _coconut_where_items_12 = reiterable(xs)  #817 (line in Coconut source)


    return _coconut_tail_call_of(_built)(  #813 (line in Coconut source)
        xs, _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_where_items_12),  #814 (line in Coconut source)
        lambda: foldl(lambda acc, x: deleteBy(eq_func, x, acc), nubBy(eq_func, ys), _coconut_where_items_12)))))  #815 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionBy)  #808 (line in Coconut source)


_coconut_typevar_A_67 = _coconut.typing.TypeVar("_coconut_typevar_A_67", infer_variance=True)  #820 (line in Coconut source)

@_coconut_tco  #823 (line in Coconut source)
def intersect(xs: _coconut.typing.Iterable[_coconut_typevar_A_67], ys: _coconut.typing.Iterable[_coconut_typevar_A_67]) -> _coconut.typing.Sequence[_coconut_typevar_A_67]:  #820 (line in Coconut source)
    """
    intersect :: Eq a => [a] -> [a] -> [a]
    """  #823 (line in Coconut source)
    return _coconut_tail_call_of(intersectBy)((_coconut.operator.eq), xs, ys)  #824 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersect)  #820 (line in Coconut source)


_coconut_typevar_A_68 = _coconut.typing.TypeVar("_coconut_typevar_A_68", infer_variance=True)  #827 (line in Coconut source)

@_coconut_tco  #830 (line in Coconut source)
def intersectBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_68, _coconut_typevar_A_68], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_68], ys: _coconut.typing.Iterable[_coconut_typevar_A_68]) -> _coconut.typing.Sequence[_coconut_typevar_A_68]:  #827 (line in Coconut source)
    """
    intersectBy :: (a -> a -> Bool) -> [a] -> [a] -> [a]
    """  #830 (line in Coconut source)
    _coconut_where_others_0 = reiterable(ys)  #832 (line in Coconut source)


    # Ordered lists:


    return _coconut_tail_call_of(_built)(xs, (filter)(lambda x: _builtins.any((eq_func(x, y) for y in _coconut_where_others_0)), xs))  #831 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectBy)  #827 (line in Coconut source)


_coconut_typevar_A_69 = _coconut.typing.TypeVar("_coconut_typevar_A_69", infer_variance=True)  #838 (line in Coconut source)

@_coconut_tco  #842 (line in Coconut source)
def sort(xs: _coconut.typing.Iterable[_coconut_typevar_A_69]) -> _coconut.typing.Sequence[_coconut_typevar_A_69]:  #838 (line in Coconut source)
    """
    sort :: Ord a => [a] -> [a]
    -- a stable sort, as in Haskell
    """  #842 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, sorted(xs))  # type: ignore  #843 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort)  #838 (line in Coconut source)


_coconut_typevar_A_70 = _coconut.typing.TypeVar("_coconut_typevar_A_70", infer_variance=True)  #846 (line in Coconut source)

@_coconut_tco  #849 (line in Coconut source)
def sortOn(key: _coconut.typing.Callable[[_coconut_typevar_A_70], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_70]) -> _coconut.typing.Sequence[_coconut_typevar_A_70]:  #846 (line in Coconut source)
    """
    sortOn :: Ord b => (a -> b) -> [a] -> [a]
    """  #849 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, sorted(xs, key=key))  #850 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortOn)  #846 (line in Coconut source)


_coconut_typevar_A_71 = _coconut.typing.TypeVar("_coconut_typevar_A_71", infer_variance=True)  #853 (line in Coconut source)

@_coconut_tco  #856 (line in Coconut source)
def sortBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_71, _coconut_typevar_A_71], Ordering], xs: _coconut.typing.Iterable[_coconut_typevar_A_71]) -> _coconut.typing.Sequence[_coconut_typevar_A_71]:  #853 (line in Coconut source)
    """
    sortBy :: (a -> a -> Ordering) -> [a] -> [a]
    """  #856 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, sorted(xs, key=_key_of(cmp)))  #857 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortBy)  #853 (line in Coconut source)


_coconut_typevar_A_72 = _coconut.typing.TypeVar("_coconut_typevar_A_72", infer_variance=True)  #860 (line in Coconut source)

@_coconut_tco  #863 (line in Coconut source)
def insert(x: _coconut_typevar_A_72, xs: _coconut.typing.Iterable[_coconut_typevar_A_72]) -> _coconut.typing.Sequence[_coconut_typevar_A_72]:  #860 (line in Coconut source)
    """
    insert :: Ord a => a -> [a] -> [a]
    """  #863 (line in Coconut source)
    return _coconut_tail_call_of(insertBy)(compare, x, xs)  # type: ignore  #864 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #860 (line in Coconut source)


_coconut_typevar_A_73 = _coconut.typing.TypeVar("_coconut_typevar_A_73", infer_variance=True)  #867 (line in Coconut source)

@_coconut_tco  #870 (line in Coconut source)
def insertBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_73, _coconut_typevar_A_73], Ordering], x: _coconut_typevar_A_73, xs: _coconut.typing.Iterable[_coconut_typevar_A_73]) -> _coconut.typing.Sequence[_coconut_typevar_A_73]:  #867 (line in Coconut source)
    """
    insertBy :: (a -> a -> Ordering) -> a -> [a] -> [a]
    """  #870 (line in Coconut source)
    _coconut_where_items_13 = reiterable(xs)  #872 (line in Coconut source)
    _coconut_where_is_less_0 = lambda y: cmp(x, y) == gt  #873 (line in Coconut source)


    # Generalized functions:

    return _coconut_tail_call_of(_built)(xs, _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: takewhile(_coconut_where_is_less_0, _coconut_where_items_13), lambda: (x,), lambda: dropwhile(_coconut_where_is_less_0, _coconut_where_items_13)))))  #871 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertBy)  #867 (line in Coconut source)


genericLength = length  #878 (line in Coconut source)
genericTake = take  #879 (line in Coconut source)
genericDrop = drop  #880 (line in Coconut source)
genericSplitAt = splitAt  #881 (line in Coconut source)
genericIndex = at  #882 (line in Coconut source)
genericReplicate = replicate  #883 (line in Coconut source)


_coconut_typevar_A_74 = _coconut.typing.TypeVar("_coconut_typevar_A_74", infer_variance=True)  #886 (line in Coconut source)

@_coconut_tco  #891 (line in Coconut source)
def compareLength(xs: _coconut.typing.Iterable[_coconut_typevar_A_74], n: int) -> Ordering:  #886 (line in Coconut source)
    """
    compareLength :: [a] -> Int -> Ordering
    -- compare(length(xs), n), but only looking at as much of xs as it has
    --  to (so xs can be infinite)
    """  #891 (line in Coconut source)
    return _coconut_tail_call_of(compare)(sum((1 for _ in _coconut_iter_getitem(xs, _coconut.slice(None, n + 1)))) if n >= 0 else 1, max(n, 0))  #892 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compareLength)  #886 (line in Coconut source)


_coconut_typevar_A_75 = _coconut.typing.TypeVar("_coconut_typevar_A_75", infer_variance=True)  #895 (line in Coconut source)

@_coconut_tco  #899 (line in Coconut source)
def inits1(xs: _coconut.typing.Iterable[_coconut_typevar_A_75]) -> T.List[T.Any]:  #895 (line in Coconut source)
    """
    inits1 :: [a] -> [NonEmpty a]
    -- the non-empty prefixes of xs
    """  #899 (line in Coconut source)
    from prelude.Data.List.NonEmpty import fromList  #900 (line in Coconut source)
    return _coconut_tail_call_of(_built_all)(xs, (map)(fromList, _coconut_iter_getitem(inits(xs), _coconut.slice(1, None))))  #901 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inits1)  #895 (line in Coconut source)


_coconut_typevar_A_76 = _coconut.typing.TypeVar("_coconut_typevar_A_76", infer_variance=True)  #904 (line in Coconut source)

@_coconut_tco  #908 (line in Coconut source)
def tails1(xs: _coconut.typing.Iterable[_coconut_typevar_A_76]) -> T.List[T.Any]:  #904 (line in Coconut source)
    """
    tails1 :: [a] -> [NonEmpty a]
    -- the non-empty suffixes of xs
    """  #908 (line in Coconut source)
    from prelude.Data.List.NonEmpty import fromList  #909 (line in Coconut source)
    return _coconut_tail_call_of(_built_all)(xs, (map)(fromList, (filter)(lambda ys: not null(ys), tails(xs))))  #910 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails1)  #904 (line in Coconut source)


__all__ = [  #913 (line in Coconut source)
    "cons",  #914 (line in Coconut source)
    "chain",  #915 (line in Coconut source)
    "head",  #916 (line in Coconut source)
    "last",  #917 (line in Coconut source)
    "tail",  #918 (line in Coconut source)
    "init",  #919 (line in Coconut source)
    "uncons",  #920 (line in Coconut source)
    "unsnoc",  #921 (line in Coconut source)
    "singleton",  #922 (line in Coconut source)
    "null",  #923 (line in Coconut source)
    "length",  #924 (line in Coconut source)
    "map",  #925 (line in Coconut source)
    "reverse",  #926 (line in Coconut source)
    "at",  #927 (line in Coconut source)
    "atMaybe",  #928 (line in Coconut source)
    "intersperse",  #929 (line in Coconut source)
    "intercalate",  #930 (line in Coconut source)
    "transpose",  #931 (line in Coconut source)
    "subsequences",  #932 (line in Coconut source)
    "permutations",  #933 (line in Coconut source)
    "foldl",  #934 (line in Coconut source)
    "foldl_",  #935 (line in Coconut source)
    "foldl1",  #936 (line in Coconut source)
    "foldl1_",  #937 (line in Coconut source)
    "foldr",  #938 (line in Coconut source)
    "foldr1",  #939 (line in Coconut source)
    "concat",  #940 (line in Coconut source)
    "concatMap",  #941 (line in Coconut source)
    "and_",  #942 (line in Coconut source)
    "or_",  #943 (line in Coconut source)
    "any",  #944 (line in Coconut source)
    "all",  #945 (line in Coconut source)
    "sum",  #946 (line in Coconut source)
    "product",  #947 (line in Coconut source)
    "maximum",  #948 (line in Coconut source)
    "minimum",  #949 (line in Coconut source)
    "scanl",  #950 (line in Coconut source)
    "scanl_",  #951 (line in Coconut source)
    "scanl1",  #952 (line in Coconut source)
    "scanr",  #953 (line in Coconut source)
    "scanr1",  #954 (line in Coconut source)
    "mapAccumL",  #955 (line in Coconut source)
    "mapAccumR",  #956 (line in Coconut source)
    "iterate",  #957 (line in Coconut source)
    "iterate_",  #958 (line in Coconut source)
    "repeat",  #959 (line in Coconut source)
    "replicate",  #960 (line in Coconut source)
    "cycle",  #961 (line in Coconut source)
    "unfoldr",  #962 (line in Coconut source)
    "take",  #963 (line in Coconut source)
    "drop",  #964 (line in Coconut source)
    "splitAt",  #965 (line in Coconut source)
    "takeWhile",  #966 (line in Coconut source)
    "dropWhile",  #967 (line in Coconut source)
    "dropWhileEnd",  #968 (line in Coconut source)
    "span",  #969 (line in Coconut source)
    "break_",  #970 (line in Coconut source)
    "stripPrefix",  #971 (line in Coconut source)
    "stripSuffix",  #972 (line in Coconut source)
    "group",  #973 (line in Coconut source)
    "inits",  #974 (line in Coconut source)
    "tails",  #975 (line in Coconut source)
    "isPrefixOf",  #976 (line in Coconut source)
    "isSuffixOf",  #977 (line in Coconut source)
    "isInfixOf",  #978 (line in Coconut source)
    "isSubsequenceOf",  #979 (line in Coconut source)
    "elem",  #980 (line in Coconut source)
    "notElem",  #981 (line in Coconut source)
    "lookup",  #982 (line in Coconut source)
    "find",  #983 (line in Coconut source)
    "filter",  #984 (line in Coconut source)
    "partition",  #985 (line in Coconut source)
    "elemIndex",  #986 (line in Coconut source)
    "elemIndices",  #987 (line in Coconut source)
    "findIndex",  #988 (line in Coconut source)
    "findIndices",  #989 (line in Coconut source)
    "zip",  #990 (line in Coconut source)
    "zip3",  #991 (line in Coconut source)
    "zip4",  #992 (line in Coconut source)
    "zip5",  #993 (line in Coconut source)
    "zip6",  #994 (line in Coconut source)
    "zip7",  #995 (line in Coconut source)
    "zipN",  #996 (line in Coconut source)
    "zipWith",  #997 (line in Coconut source)
    "zipWith3",  #998 (line in Coconut source)
    "zipWith4",  #999 (line in Coconut source)
    "zipWith5",  #1000 (line in Coconut source)
    "zipWith6",  #1001 (line in Coconut source)
    "zipWith7",  #1002 (line in Coconut source)
    "zipWithN",  #1003 (line in Coconut source)
    "unzip",  #1004 (line in Coconut source)
    "unzip3",  #1005 (line in Coconut source)
    "unzip4",  #1006 (line in Coconut source)
    "unzip5",  #1007 (line in Coconut source)
    "unzip6",  #1008 (line in Coconut source)
    "unzip7",  #1009 (line in Coconut source)
    "unzipN",  #1010 (line in Coconut source)
    "lines",  #1011 (line in Coconut source)
    "words",  #1012 (line in Coconut source)
    "unlines",  #1013 (line in Coconut source)
    "unwords",  #1014 (line in Coconut source)
    "nub",  #1015 (line in Coconut source)
    "nubOrd",  #1016 (line in Coconut source)
    "delete",  #1017 (line in Coconut source)
    "difference",  #1018 (line in Coconut source)
    "union",  #1019 (line in Coconut source)
    "intersect",  #1020 (line in Coconut source)
    "sort",  #1021 (line in Coconut source)
    "sortOn",  #1022 (line in Coconut source)
    "sortBy",  #1023 (line in Coconut source)
    "insert",  #1024 (line in Coconut source)
    "insertBy",  #1025 (line in Coconut source)
    "nubBy",  #1026 (line in Coconut source)
    "deleteBy",  #1027 (line in Coconut source)
    "deleteFirstsBy",  #1028 (line in Coconut source)
    "unionBy",  #1029 (line in Coconut source)
    "intersectBy",  #1030 (line in Coconut source)
    "groupBy",  #1031 (line in Coconut source)
    "maximumBy",  #1032 (line in Coconut source)
    "minimumBy",  #1033 (line in Coconut source)
    "genericLength",  #1034 (line in Coconut source)
    "genericTake",  #1035 (line in Coconut source)
    "genericDrop",  #1036 (line in Coconut source)
    "genericSplitAt",  #1037 (line in Coconut source)
    "genericIndex",  #1038 (line in Coconut source)
    "genericReplicate",  #1039 (line in Coconut source)
    "compareLength",  #1040 (line in Coconut source)
    "inits1",  #1041 (line in Coconut source)
    "tails1"]  #1042 (line in Coconut source)
