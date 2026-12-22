#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf63485ce

# Compiled with Coconut version 3.4.0-post_dev17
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
_coconut_header_info = ('3.4.0-post_dev17', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
from prelude.base.indexing import atMaybe  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.base.foldable import toList  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.base.foldable import foldl  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.base.foldable import foldr  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.base.foldable import foldl1  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.base.foldable import foldr1  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.base.foldable import foldl_  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.base.foldable import null  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.base.foldable import length  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.base.foldable import elem  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.base.foldable import notElem  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.base.foldable import sum  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.base.foldable import product  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.base.foldable import maximum  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.base.foldable import minimum  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.base.foldable import maximumBy  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.base.foldable import minimumBy  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.base.foldable import and_  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.base.foldable import or_  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.base.foldable import any  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.base.foldable import all  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.base.foldable import concat  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.base.foldable import concatMap  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.base.foldable import find  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.base.foldable import mapAccumL  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.base.foldable import mapAccumR  # NOQA (re-exported)  #27 (line in Coconut source)


# Python built-ins, before we shadow them
_builtin_map: T.Any = map  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)
_builtin_filter: T.Any = filter  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)
_builtin_zip: T.Any = zip  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)
_builtin_iterate: T.Any = iterate  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)
_builtin_cycle: T.Any = cycle  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)


def _like(xs: T.Any, items: _coconut.typing.Iterable[T.Any]) -> T.Any:  #64 (line in Coconut source)
    """A str if xs is a str, otherwise a list."""  #65 (line in Coconut source)
    return "".join(items) if (isinstance)(xs, str) else list(items)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_like)  #64 (line in Coconut source)


def _ordering_to_int(o: Ordering) -> int:  #69 (line in Coconut source)
    return -1 if o == lt else 1 if o == gt else 0  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ordering_to_int)  #69 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #73 (line in Coconut source)

@_coconut_tco  #73 (line in Coconut source)
def _key_of(cmp: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], Ordering]) -> _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]:  #73 (line in Coconut source)
    return _coconut_tail_call_of(_cmp_to_key)(lambda x, y: _ordering_to_int(cmp(x, y)))  # type: ignore  #74 (line in Coconut source)


# Basic functions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key_of)  #73 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #80 (line in Coconut source)

def cons(x: _coconut_typevar_A_1, xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> _coconut.typing.Iterable[_coconut_typevar_A_1]:  #80 (line in Coconut source)
    """
    cons :: a -> [a] -> [a]
    cons = (:)
    """  #84 (line in Coconut source)
    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (x,), _coconut_eager_thunk(lambda: xs))))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #80 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #88 (line in Coconut source)

def chain(xs: _coconut.typing.Iterable[_coconut_typevar_A_2], ys: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> _coconut.typing.Iterable[_coconut_typevar_A_2]:  #88 (line in Coconut source)
    """
    chain :: [a] -> [a] -> [a]
    chain = (++)
    -- the result is a lazy iterator, unless both are strs
    """  #93 (line in Coconut source)
    return xs + ys if (isinstance)(xs, str) and (isinstance)(ys, str) else _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: xs), _coconut_eager_thunk(lambda: ys))))  # type: ignore  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chain)  #88 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #97 (line in Coconut source)

def head(xs: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> _coconut_typevar_A_3:  #97 (line in Coconut source)
    """
    head :: [a] -> a
    """  #100 (line in Coconut source)
    return _coconut_iter_getitem(xs, 0)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #97 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #104 (line in Coconut source)

def last(xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> _coconut_typevar_A_4:  #104 (line in Coconut source)
    """
    last :: [a] -> a
    """  #107 (line in Coconut source)
    return _coconut_iter_getitem(xs, -1)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #104 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #111 (line in Coconut source)

def tail(xs: _coconut.typing.Iterable[_coconut_typevar_A_5]) -> _coconut.typing.Iterable[_coconut_typevar_A_5]:  #111 (line in Coconut source)
    """
    tail :: [a] -> [a]
    """  #114 (line in Coconut source)
    return _coconut_iter_getitem(xs, _coconut.slice(1, None))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tail)  #111 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #118 (line in Coconut source)

def init(xs: _coconut.typing.Iterable[_coconut_typevar_A_6]) -> _coconut.typing.Iterable[_coconut_typevar_A_6]:  #118 (line in Coconut source)
    """
    init :: [a] -> [a]
    """  #121 (line in Coconut source)
    return _coconut_iter_getitem(xs, _coconut.slice(None, -1))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(init)  #118 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #125 (line in Coconut source)

@_coconut_tco  #125 (line in Coconut source)
def uncons(xs: _coconut.typing.Iterable[_coconut_typevar_A_7]) -> Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut.typing.Iterable[_coconut_typevar_A_7]])]:  #125 (line in Coconut source)
    """
    uncons :: [a] -> Maybe (a, [a])
    """  #128 (line in Coconut source)
    _coconut_match_to_0 = xs  #129 (line in Coconut source)
    _coconut_match_check_0 = False  #129 (line in Coconut source)
    if TYPE_CHECKING:  #129 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #129 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #129 (line in Coconut source)
        x = _coconut_sentinel  #129 (line in Coconut source)
        rest = _coconut_sentinel  #129 (line in Coconut source)
    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list)) or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Iterable)):  #129 (line in Coconut source)
        _coconut_match_temp_0 = _coconut.iter(_coconut_match_to_0)  #129 (line in Coconut source)
        _coconut_match_temp_1 = _coconut.tuple(_coconut_iter_getitem(_coconut_match_temp_0, _coconut.slice(None, 1)))  #129 (line in Coconut source)
        if _coconut.len(_coconut_match_temp_1) == 1:  #129 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_1[0]  #129 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_0  #129 (line in Coconut source)
            _coconut_match_check_0 = True  #129 (line in Coconut source)
    if _coconut_match_check_0:  #129 (line in Coconut source)
        x = _coconut_match_set_name_x  #129 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #129 (line in Coconut source)
    if _coconut_match_check_0:  #129 (line in Coconut source)
        return _coconut_tail_call_of(Just)((x, rest))  #130 (line in Coconut source)
    else:  #131 (line in Coconut source)
        return nothing  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncons)  #125 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #135 (line in Coconut source)
def unsnoc(xs: _coconut.typing.Iterable[_coconut_typevar_A_8]) -> Maybe[(_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_8], _coconut_typevar_A_8])]:  #135 (line in Coconut source)
    """
    unsnoc :: [a] -> Maybe ([a], a)
    """  #138 (line in Coconut source)
    items = list(xs)  #139 (line in Coconut source)
    if items:  #140 (line in Coconut source)
        return _coconut_tail_call_of(Just)((items[:-1], items[-1]))  #140 (line in Coconut source)
    return nothing  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsnoc)  #135 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #143 (line in Coconut source)

def singleton(x: _coconut_typevar_A_9) -> _coconut.typing.Sequence[_coconut_typevar_A_9]:  #143 (line in Coconut source)
    """
    singleton :: a -> [a]
    """  #146 (line in Coconut source)
    return [x,]  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #143 (line in Coconut source)


if TYPE_CHECKING:  #150 (line in Coconut source)
    _coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #150 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #150 (line in Coconut source)
    @_coconut.typing.overload  #150 (line in Coconut source)
    @_coconut_tco  #150 (line in Coconut source)
    def map(func: _coconut.typing.Callable[[_coconut_typevar_A_10], _coconut_typevar_B_0], xs: _coconut.typing.Iterable[_coconut_typevar_A_10]) -> _coconut.typing.Iterable[_coconut_typevar_B_0]:  #150 (line in Coconut source)
        """
    map :: (a -> b) -> [a] -> [b]
    -- the result is a lazy Coconut map, which supports len and indexing
    --  whenever xs does; as with Python's map, more lists give the function
    --  more arguments (Haskell's zipWith)
    """  #150 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #150 (line in Coconut source)
    @_coconut.typing.overload  #150 (line in Coconut source)
    @_coconut_tco  #150 (line in Coconut source)
    def map(func: _coconut.typing.Callable[..., _coconut_typevar_B_0], xs: _coconut.typing.Iterable[T.Any], ys: _coconut.typing.Iterable[T.Any], *more: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[_coconut_typevar_B_0]:  #150 (line in Coconut source)
        """
    map :: (a -> b) -> [a] -> [b]
    -- the result is a lazy Coconut map, which supports len and indexing
    --  whenever xs does; as with Python's map, more lists give the function
    --  more arguments (Haskell's zipWith)
    """  #150 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #150 (line in Coconut source)
    @_coconut_tco  #150 (line in Coconut source)
    def map(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #150 (line in Coconut source)
        """
    map :: (a -> b) -> [a] -> [b]
    -- the result is a lazy Coconut map, which supports len and indexing
    --  whenever xs does; as with Python's map, more lists give the function
    --  more arguments (Haskell's zipWith)
    """  #150 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #150 (line in Coconut source)
else:  #150 (line in Coconut source)
    @_coconut_tco  #150 (line in Coconut source)
    @_coconut_match_params('0 func, *xss')  #156 (line in Coconut source)
    def map(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #150 (line in Coconut source)
        """
    map :: (a -> b) -> [a] -> [b]
    -- the result is a lazy Coconut map, which supports len and indexing
    --  whenever xs does; as with Python's map, more lists give the function
    --  more arguments (Haskell's zipWith)
    """  #150 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #150 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #150 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #150 (line in Coconut source)
        if not _coconut_match_check_1:  #159 (line in Coconut source)
            if TYPE_CHECKING:  #159 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #159 (line in Coconut source)
                _coconut_match_set_name_xss = _coconut_sentinel  #159 (line in Coconut source)
                func = _coconut_sentinel  #159 (line in Coconut source)
                xss = _coconut_sentinel  #159 (line in Coconut source)
            if _coconut_match_args_len >= 1 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                _coconut_match_set_name_xss = _coconut_match_args[1:]  #159 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #159 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_2  #159 (line in Coconut source)
                if not _coconut_match_kwargs:  #159 (line in Coconut source)
                    _coconut_match_check_1 = True  #159 (line in Coconut source)
            if _coconut_match_check_1:  #159 (line in Coconut source)
                func = _coconut_match_set_name_func  #159 (line in Coconut source)
                xss = _coconut_match_set_name_xss  #159 (line in Coconut source)

                return _coconut_tail_call_of(_builtin_map)(func, *xss)  #159 (line in Coconut source)



        if _coconut_match_check_1 is False:  #150 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\map[A, B]:', _coconut_match_args)  #150 (line in Coconut source)




_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #162 (line in Coconut source)

@_coconut_tco  #162 (line in Coconut source)
def reverse(xs: _coconut.typing.Iterable[_coconut_typevar_A_11]) -> _coconut.typing.Iterable[_coconut_typevar_A_11]:  #162 (line in Coconut source)
    """
    reverse :: [a] -> [a]
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, reversed(list(xs)))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverse)  #162 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #169 (line in Coconut source)

def at(xs: _coconut.typing.Iterable[_coconut_typevar_A_12], n: int) -> _coconut_typevar_A_12:  #169 (line in Coconut source)
    """
    at :: [a] -> Int -> a
    at = (!!)
    """  #173 (line in Coconut source)
    if n < 0:  #174 (line in Coconut source)
        raise IndexError("Prelude.!!: negative index")  #175 (line in Coconut source)
    return _coconut_iter_getitem(xs, n)  #176 (line in Coconut source)


# List transformations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(at)  #169 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #182 (line in Coconut source)

@_coconut_tco  #182 (line in Coconut source)
def intersperse(sep: _coconut_typevar_A_13, xs: _coconut.typing.Iterable[_coconut_typevar_A_13]) -> _coconut.typing.Iterable[_coconut_typevar_A_13]:  #182 (line in Coconut source)
    """
    intersperse :: a -> [a] -> [a]
    """  #185 (line in Coconut source)
    _coconut_where_items_0 = (  #187 (line in Coconut source)
        _coconut_iter_getitem(((flatten)(  #190 (line in Coconut source)
        (map)(lambda x: (sep, x),  #189 (line in Coconut source)
        xs))), (_coconut.slice(1, None))))  #188 (line in Coconut source)


    if (isinstance)(xs, str):  #186 (line in Coconut source)
        return _coconut_tail_call_of(_like)(xs, _coconut_where_items_0)  #186 (line in Coconut source)
    return _coconut_where_items_0  #186 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperse)  #182 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #195 (line in Coconut source)

@_coconut_tco  #195 (line in Coconut source)
def intercalate(sep: _coconut.typing.Iterable[_coconut_typevar_A_14], xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_14]]) -> _coconut.typing.Iterable[_coconut_typevar_A_14]:  #195 (line in Coconut source)
    """
    intercalate :: [a] -> [[a]] -> [a]
    -- the result is a str if sep is a str
    """  #199 (line in Coconut source)
    if (isinstance)(sep, str):  #200 (line in Coconut source)
        return _coconut_tail_call_of(sep.join)(xss)  # type: ignore  #201 (line in Coconut source)
    return (  #202 (line in Coconut source)
        (flatten)(  #207 (line in Coconut source)
        _coconut_iter_getitem(((flatten)(  #205 (line in Coconut source)
        (map)(lambda xs: (sep, xs),  #204 (line in Coconut source)
        xss))), (_coconut.slice(1, None)))))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intercalate)  #195 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #211 (line in Coconut source)

def transpose(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_15]]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_15]]:  #211 (line in Coconut source)
    """
    transpose :: [[a]] -> [[a]]
    -- rows may have different lengths, as in Haskell
    """  #215 (line in Coconut source)
    return (list)((map)(lambda row: [x for x in row if x is not _missing], zip_longest(*xss, fillvalue=_missing)))  # type: ignore  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transpose)  #211 (line in Coconut source)


_missing = sentinel("_missing")  #219 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #222 (line in Coconut source)

def subsequences(xs: _coconut.typing.Iterable[_coconut_typevar_A_16]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_16]]:  #222 (line in Coconut source)
    """
    subsequences :: [a] -> [[a]]
    -- in the same order as Haskell's
    """  #226 (line in Coconut source)
    return [[],] + _nonEmptySubsequences(list(xs))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subsequences)  #222 (line in Coconut source)


def _nonEmptySubsequences(xs: T.List[T.Any]) -> T.List[T.Any]:  #230 (line in Coconut source)
    if not xs:  #231 (line in Coconut source)
        return []  #232 (line in Coconut source)
    x, rest = xs[0], xs[1:]  #233 (line in Coconut source)
    return [[x,],] + [ys2 for ys in _nonEmptySubsequences(rest) for ys2 in (ys, [x,] + ys)]  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonEmptySubsequences)  #230 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #237 (line in Coconut source)

def permutations(xs: _coconut.typing.Iterable[_coconut_typevar_A_17]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_17]]:  #237 (line in Coconut source)
    """
    permutations :: [a] -> [[a]]
    -- in the same order as Haskell's
    """  #241 (line in Coconut source)
    _coconut_where_items_1 = list(xs)  #243 (line in Coconut source)


    return [_coconut_where_items_1,] + _perms(_coconut_where_items_1, [])  #242 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(permutations)  #237 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def _perms(tts: T.List[T.Any], is_: T.List[T.Any]) -> T.List[T.List[T.Any]]:  #246 (line in Coconut source)
    if not tts:  #247 (line in Coconut source)
        return []  #248 (line in Coconut source)
    t, ts = tts[0], tts[1:]  #249 (line in Coconut source)

    def interleave_(f: _coconut.typing.Callable[[T.List[T.Any]], T.List[T.Any]], ys: T.List[T.Any], r: T.List[T.List[T.Any]]) -> (_coconut.typing.Tuple[T.List[T.Any], T.List[T.List[T.Any]]]):  #251 (line in Coconut source)
        if not ys:  #252 (line in Coconut source)
            return (ts, r)  #253 (line in Coconut source)
        y, ys_rest = ys[0], ys[1:]  #254 (line in Coconut source)
        us, zs = interleave_(_coconut_base_compose((_coconut_left_section(_coconut.operator.add, [y,])), (f, 0, False)), ys_rest, r)  #255 (line in Coconut source)
        return ([y,] + us, [f([t, y] + us),] + zs)  #256 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(interleave_, None, {"_coconut": lambda: _coconut, "T": lambda: T})  #251 (line in Coconut source)


    def interleave(xs_: T.List[T.Any], r: T.List[T.List[T.Any]]) -> T.List[T.List[T.Any]]:  #258 (line in Coconut source)
        return interleave_(ident, xs_, r)[1]  #259 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(interleave, None, {"T": lambda: T})  #258 (line in Coconut source)


    return _coconut_tail_call_of(foldr)(interleave, _perms(ts, [t,] + is_), [list(is_),] + _perms(is_, []))  #261 (line in Coconut source)


# Reducing lists (folds):

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_perms)  #246 (line in Coconut source)


foldl1_ = foldl1  #266 (line in Coconut source)


# Building lists:


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #272 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #272 (line in Coconut source)

def scanl(func: _coconut.typing.Callable[[_coconut_typevar_B_1, _coconut_typevar_A_18], _coconut_typevar_B_1], init: _coconut_typevar_B_1, xs: _coconut.typing.Iterable[_coconut_typevar_A_18]) -> _coconut.typing.Iterable[_coconut_typevar_B_1]:  #272 (line in Coconut source)
    """
    scanl :: (b -> a -> b) -> b -> [a] -> [b]
    """  #275 (line in Coconut source)
    return scan(func, xs, init)  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl)  #272 (line in Coconut source)


scanl_ = scanl  #279 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #282 (line in Coconut source)

def scanl1(func: _coconut.typing.Callable[[_coconut_typevar_A_19, _coconut_typevar_A_19], _coconut_typevar_A_19], xs: _coconut.typing.Iterable[_coconut_typevar_A_19]) -> _coconut.typing.Iterable[_coconut_typevar_A_19]:  #282 (line in Coconut source)
    """
    scanl1 :: (a -> a -> a) -> [a] -> [a]
    """  #285 (line in Coconut source)
    return scan(func, xs)  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl1)  #282 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #289 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #289 (line in Coconut source)

def scanr(func: _coconut.typing.Callable[[_coconut_typevar_A_20, _coconut_typevar_B_2], _coconut_typevar_B_2], init: _coconut_typevar_B_2, xs: _coconut.typing.Iterable[_coconut_typevar_A_20]) -> _coconut.typing.Sequence[_coconut_typevar_B_2]:  #289 (line in Coconut source)
    """
    scanr :: (a -> b -> b) -> b -> [a] -> [b]
    """  #292 (line in Coconut source)
    return (  #293 (line in Coconut source)
        (list)(  #297 (line in Coconut source)
        (reversed)(  #296 (line in Coconut source)
        (list)(  #295 (line in Coconut source)
        scan(lambda acc, x: func(x, acc), reversed(list(xs)), init)))))  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr)  #289 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #301 (line in Coconut source)

def scanr1(func: _coconut.typing.Callable[[_coconut_typevar_A_21, _coconut_typevar_A_21], _coconut_typevar_A_21], xs: _coconut.typing.Iterable[_coconut_typevar_A_21]) -> _coconut.typing.Sequence[_coconut_typevar_A_21]:  #301 (line in Coconut source)
    """
    scanr1 :: (a -> a -> a) -> [a] -> [a]
    """  #304 (line in Coconut source)
    return (  #305 (line in Coconut source)
        (list)(  #309 (line in Coconut source)
        (reversed)(  #308 (line in Coconut source)
        (list)(  #307 (line in Coconut source)
        scan(lambda acc, x: func(x, acc), reversed(list(xs)))))))  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr1)  #301 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #313 (line in Coconut source)

@_coconut_tco  #313 (line in Coconut source)
def iterate(func: _coconut.typing.Callable[[_coconut_typevar_A_22], _coconut_typevar_A_22], x: _coconut_typevar_A_22) -> _coconut.typing.Iterable[_coconut_typevar_A_22]:  #313 (line in Coconut source)
    """
    iterate :: (a -> a) -> a -> [a]
    -- the result is Coconut's iterate, which is lazy and memoized
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_iterate)(func, x)  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterate)  #313 (line in Coconut source)


iterate_ = iterate  #321 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #324 (line in Coconut source)

@_coconut_tco  #324 (line in Coconut source)
def repeat(x: _coconut_typevar_A_23) -> _coconut.typing.Iterable[_coconut_typevar_A_23]:  #324 (line in Coconut source)
    """
    repeat :: a -> [a]
    -- Coconut's cycle of a single item (lazy, indexable, and reiterable)
    """  #328 (line in Coconut source)
    return _coconut_tail_call_of(cycle)((x,))  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeat)  #324 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #332 (line in Coconut source)

def replicate(n: int, x: _coconut_typevar_A_24) -> _coconut.typing.Sequence[_coconut_typevar_A_24]:  #332 (line in Coconut source)
    """
    replicate :: Int -> a -> [a]
    """  #335 (line in Coconut source)
    return [x,] * max(n, 0)  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #332 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #339 (line in Coconut source)

@_coconut_tco  #339 (line in Coconut source)
def cycle(xs: _coconut.typing.Iterable[_coconut_typevar_A_25]) -> _coconut.typing.Iterable[_coconut_typevar_A_25]:  #339 (line in Coconut source)
    """
    cycle :: [a] -> [a]
    """  #342 (line in Coconut source)
    items = reiterable(xs)  #343 (line in Coconut source)
    if null(items):  #344 (line in Coconut source)
        raise ValueError("Prelude.cycle: empty list")  #345 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_cycle)(items)  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cycle)  #339 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #349 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #349 (line in Coconut source)

@_coconut_tco  #349 (line in Coconut source)
def unfoldr(func: _coconut.typing.Callable[[_coconut_typevar_B_3], Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_26, _coconut_typevar_B_3])]], seed: _coconut_typevar_B_3) -> _coconut.typing.Iterable[_coconut_typevar_A_26]:  #349 (line in Coconut source)
    """
    unfoldr :: (b -> Maybe (a, b)) -> b -> [a]
    """  #352 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(lambda b: maybe(None, ident, func(b)), seed)  #353 (line in Coconut source)


# Sublists:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #349 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #359 (line in Coconut source)

def take(n: int, xs: _coconut.typing.Iterable[_coconut_typevar_A_27]) -> _coconut.typing.Iterable[_coconut_typevar_A_27]:  #359 (line in Coconut source)
    """
    take :: Int -> [a] -> [a]
    """  #362 (line in Coconut source)
    return _coconut_iter_getitem(xs, _coconut.slice(None, max(n, 0)))  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #359 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #366 (line in Coconut source)

def drop(n: int, xs: _coconut.typing.Iterable[_coconut_typevar_A_28]) -> _coconut.typing.Iterable[_coconut_typevar_A_28]:  #366 (line in Coconut source)
    """
    drop :: Int -> [a] -> [a]
    """  #369 (line in Coconut source)
    return _coconut_iter_getitem(xs, _coconut.slice(max(n, 0), None))  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #366 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #373 (line in Coconut source)

def splitAt(n: int, xs: _coconut.typing.Iterable[_coconut_typevar_A_29]) -> (_coconut.typing.Tuple[_coconut.typing.Iterable[_coconut_typevar_A_29], _coconut.typing.Iterable[_coconut_typevar_A_29]]):  #373 (line in Coconut source)
    """
    splitAt :: Int -> [a] -> ([a], [a])
    """  #376 (line in Coconut source)
    _coconut_where_items_2 = reiterable(xs)  #378 (line in Coconut source)


    return (take(n, _coconut_where_items_2), drop(n, _coconut_where_items_2))  #377 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #373 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #381 (line in Coconut source)

@_coconut_tco  #381 (line in Coconut source)
def takeWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_30], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_30]) -> _coconut.typing.Iterable[_coconut_typevar_A_30]:  #381 (line in Coconut source)
    """
    takeWhile :: (a -> Bool) -> [a] -> [a]
    """  #384 (line in Coconut source)
    _coconut_where_items_3 = takewhile(pred, xs)  #386 (line in Coconut source)


    if (isinstance)(xs, str):  #385 (line in Coconut source)
        return _coconut_tail_call_of(_like)(xs, _coconut_where_items_3)  #385 (line in Coconut source)
    return _coconut_where_items_3  #385 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #381 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #389 (line in Coconut source)

@_coconut_tco  #389 (line in Coconut source)
def dropWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_31], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_31]) -> _coconut.typing.Iterable[_coconut_typevar_A_31]:  #389 (line in Coconut source)
    """
    dropWhile :: (a -> Bool) -> [a] -> [a]
    """  #392 (line in Coconut source)
    _coconut_where_items_4 = dropwhile(pred, xs)  #394 (line in Coconut source)


    if (isinstance)(xs, str):  #393 (line in Coconut source)
        return _coconut_tail_call_of(_like)(xs, _coconut_where_items_4)  #393 (line in Coconut source)
    return _coconut_where_items_4  #393 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #389 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #397 (line in Coconut source)

@_coconut_tco  #397 (line in Coconut source)
def dropWhileEnd(pred: _coconut.typing.Callable[[_coconut_typevar_A_32], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_32]) -> _coconut.typing.Sequence[_coconut_typevar_A_32]:  #397 (line in Coconut source)
    """
    dropWhileEnd :: (a -> Bool) -> [a] -> [a]
    """  #400 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, (reversed)((list)(dropwhile(pred, reversed(list(xs))))))  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileEnd)  #397 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #404 (line in Coconut source)

def span(pred: _coconut.typing.Callable[[_coconut_typevar_A_33], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_33]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_33], _coconut.typing.Sequence[_coconut_typevar_A_33]]):  #404 (line in Coconut source)
    """
    span :: (a -> Bool) -> [a] -> ([a], [a])
    """  #407 (line in Coconut source)
    _coconut_where_items_5 = list(xs)  #409 (line in Coconut source)
    _coconut_where_n_0 = (  #410 (line in Coconut source)
        (len)(  #414 (line in Coconut source)
        (tuple)(  #413 (line in Coconut source)
        (takewhile)(pred, _coconut_where_items_5))))  #412 (line in Coconut source)


    return (_like(xs, _coconut_where_items_5[:_coconut_where_n_0]), _like(xs, _coconut_where_items_5[_coconut_where_n_0:]))  #408 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #404 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #418 (line in Coconut source)

@_coconut_tco  #418 (line in Coconut source)
def break_(pred: _coconut.typing.Callable[[_coconut_typevar_A_34], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_34]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_34], _coconut.typing.Sequence[_coconut_typevar_A_34]]):  #418 (line in Coconut source)
    """
    break_ :: (a -> Bool) -> [a] -> ([a], [a])
    break_ = break
    """  #422 (line in Coconut source)
    return _coconut_tail_call_of(span)(lambda x: not pred(x), xs)  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(break_)  #418 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #426 (line in Coconut source)

@_coconut_tco  #426 (line in Coconut source)
def stripPrefix(prefix: _coconut.typing.Iterable[_coconut_typevar_A_35], xs: _coconut.typing.Iterable[_coconut_typevar_A_35]) -> Maybe[_coconut.typing.Iterable[_coconut_typevar_A_35]]:  #426 (line in Coconut source)
    """
    stripPrefix :: Eq a => [a] -> [a] -> Maybe [a]
    """  #429 (line in Coconut source)
    _coconut_where_pre_0 = list(prefix)  #431 (line in Coconut source)
    _coconut_where_items_6 = list(xs)  #432 (line in Coconut source)


    if _coconut_where_items_6[:len(_coconut_where_pre_0)] == _coconut_where_pre_0:  #430 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_like(xs, _coconut_where_items_6[len(_coconut_where_pre_0):]))  #430 (line in Coconut source)
    return nothing  #430 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripPrefix)  #426 (line in Coconut source)


_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #435 (line in Coconut source)

def stripSuffix(suffix: _coconut.typing.Iterable[_coconut_typevar_A_36], xs: _coconut.typing.Iterable[_coconut_typevar_A_36]) -> Maybe[_coconut.typing.Iterable[_coconut_typevar_A_36]]:  #435 (line in Coconut source)
    """
    import Data.List (stripSuffix)  -- from the extra package
    stripSuffix :: Eq a => [a] -> [a] -> Maybe [a]
    """  #439 (line in Coconut source)
    return (fmap)(reverse, stripPrefix(reverse(suffix), reverse(xs)))  # type: ignore  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripSuffix)  #435 (line in Coconut source)


_coconut_typevar_A_37 = _coconut.typing.TypeVar("_coconut_typevar_A_37", infer_variance=True)  #443 (line in Coconut source)

@_coconut_tco  #443 (line in Coconut source)
def group(xs: _coconut.typing.Iterable[_coconut_typevar_A_37]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_37]]:  #443 (line in Coconut source)
    """
    group :: Eq a => [a] -> [[a]]
    """  #446 (line in Coconut source)
    return _coconut_tail_call_of(groupBy)((_coconut.operator.eq), xs)  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group)  #443 (line in Coconut source)


_coconut_typevar_A_38 = _coconut.typing.TypeVar("_coconut_typevar_A_38", infer_variance=True)  #450 (line in Coconut source)

def groupBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_38, _coconut_typevar_A_38], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_38]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_38]]:  #450 (line in Coconut source)
    """
    groupBy :: (a -> a -> Bool) -> [a] -> [[a]]
    -- each element is compared to the first element of its group, as in Haskell
    """  #454 (line in Coconut source)

    def go(groups: T.Tuple[T.Any, ...], x: T.Any) -> T.Tuple[T.Any, ...]:  #456 (line in Coconut source)
        return groups[:-1] + (groups[-1] + (x,),) if groups and eq_func(groups[-1][0], x) else groups + ((x,),)  #457 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, {"T": lambda: T})  #456 (line in Coconut source)


    return (  #459 (line in Coconut source)
        (list)(  #462 (line in Coconut source)
        (map)(_coconut_partial(_like, xs),  #461 (line in Coconut source)
        reduce(go, xs, ()))))  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #450 (line in Coconut source)


_coconut_typevar_A_39 = _coconut.typing.TypeVar("_coconut_typevar_A_39", infer_variance=True)  #466 (line in Coconut source)

def inits(xs: _coconut.typing.Iterable[_coconut_typevar_A_39]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_39]]:  #466 (line in Coconut source)
    """
    inits :: [a] -> [[a]]
    """  #469 (line in Coconut source)
    items = list(xs)  #470 (line in Coconut source)
    return (  #471 (line in Coconut source)
        (list)(  #474 (line in Coconut source)
        (map)(lambda n: _like(xs, items[:n]),  #473 (line in Coconut source)
        range(len(items) + 1))))  #472 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inits)  #466 (line in Coconut source)


_coconut_typevar_A_40 = _coconut.typing.TypeVar("_coconut_typevar_A_40", infer_variance=True)  #478 (line in Coconut source)

def tails(xs: _coconut.typing.Iterable[_coconut_typevar_A_40]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_40]]:  #478 (line in Coconut source)
    """
    tails :: [a] -> [[a]]
    """  #481 (line in Coconut source)
    items = list(xs)  #482 (line in Coconut source)
    return (  #483 (line in Coconut source)
        (list)(  #486 (line in Coconut source)
        (map)(lambda n: _like(xs, items[n:]),  #485 (line in Coconut source)
        range(len(items) + 1))))  #484 (line in Coconut source)


# Predicates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails)  #478 (line in Coconut source)


_coconut_typevar_A_41 = _coconut.typing.TypeVar("_coconut_typevar_A_41", infer_variance=True)  #493 (line in Coconut source)

def isPrefixOf(prefix: _coconut.typing.Iterable[_coconut_typevar_A_41], xs: _coconut.typing.Iterable[_coconut_typevar_A_41]) -> bool:  #493 (line in Coconut source)
    """
    isPrefixOf :: Eq a => [a] -> [a] -> Bool
    """  #496 (line in Coconut source)
    return stripPrefix(prefix, xs) != nothing  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPrefixOf)  #493 (line in Coconut source)


_coconut_typevar_A_42 = _coconut.typing.TypeVar("_coconut_typevar_A_42", infer_variance=True)  #500 (line in Coconut source)

@_coconut_tco  #500 (line in Coconut source)
def isSuffixOf(suffix: _coconut.typing.Iterable[_coconut_typevar_A_42], xs: _coconut.typing.Iterable[_coconut_typevar_A_42]) -> bool:  #500 (line in Coconut source)
    """
    isSuffixOf :: Eq a => [a] -> [a] -> Bool
    """  #503 (line in Coconut source)
    return _coconut_tail_call_of(isPrefixOf)(reversed(list(suffix)), reversed(list(xs)))  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSuffixOf)  #500 (line in Coconut source)


_coconut_typevar_A_43 = _coconut.typing.TypeVar("_coconut_typevar_A_43", infer_variance=True)  #507 (line in Coconut source)

@_coconut_tco  #507 (line in Coconut source)
def isInfixOf(needle: _coconut.typing.Iterable[_coconut_typevar_A_43], haystack: _coconut.typing.Iterable[_coconut_typevar_A_43]) -> bool:  #507 (line in Coconut source)
    """
    isInfixOf :: Eq a => [a] -> [a] -> Bool
    """  #510 (line in Coconut source)
    return _coconut_tail_call_of((any))(_coconut_partial(isPrefixOf, list(needle)), tails(haystack))  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isInfixOf)  #507 (line in Coconut source)


_coconut_typevar_A_44 = _coconut.typing.TypeVar("_coconut_typevar_A_44", infer_variance=True)  #514 (line in Coconut source)

@_coconut_tco  #514 (line in Coconut source)
def isSubsequenceOf(xs: _coconut.typing.Iterable[_coconut_typevar_A_44], ys: _coconut.typing.Iterable[_coconut_typevar_A_44]) -> bool:  #514 (line in Coconut source)
    """
    isSubsequenceOf :: Eq a => [a] -> [a] -> Bool
    """  #517 (line in Coconut source)
    remaining = iter(ys)  #518 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.all)((x in remaining for x in xs))  #519 (line in Coconut source)


# Searching lists:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubsequenceOf)  #514 (line in Coconut source)


_coconut_typevar_A_45 = _coconut.typing.TypeVar("_coconut_typevar_A_45", infer_variance=True)  #525 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #525 (line in Coconut source)

def lookup(key: _coconut_typevar_A_45, assocs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_45, _coconut_typevar_B_4])]) -> Maybe[_coconut_typevar_B_4]:  #525 (line in Coconut source)
    """
    lookup :: Eq a => a -> [(a, b)] -> Maybe b
    """  #528 (line in Coconut source)
    return (next)((map)(lambda pair: Just(pair[1]), (filter)(lambda pair: pair[0] == key, assocs)), nothing)  # type: ignore  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #525 (line in Coconut source)


_coconut_typevar_A_46 = _coconut.typing.TypeVar("_coconut_typevar_A_46", infer_variance=True)  #532 (line in Coconut source)

@_coconut_tco  #532 (line in Coconut source)
def filter(pred: _coconut.typing.Callable[[_coconut_typevar_A_46], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_46]) -> _coconut.typing.Iterable[_coconut_typevar_A_46]:  #532 (line in Coconut source)
    """
    filter :: (a -> Bool) -> [a] -> [a]
    -- the result is lazy, unless xs is a str, in which case it's a str
    """  #536 (line in Coconut source)
    _coconut_where_items_7 = _builtin_filter(pred, xs)  #538 (line in Coconut source)


    if (isinstance)(xs, str):  #537 (line in Coconut source)
        return _coconut_tail_call_of(_like)(xs, _coconut_where_items_7)  #537 (line in Coconut source)
    return _coconut_where_items_7  #537 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #532 (line in Coconut source)


_coconut_typevar_A_47 = _coconut.typing.TypeVar("_coconut_typevar_A_47", infer_variance=True)  #541 (line in Coconut source)

def partition(pred: _coconut.typing.Callable[[_coconut_typevar_A_47], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_47]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_47], _coconut.typing.Sequence[_coconut_typevar_A_47]]):  #541 (line in Coconut source)
    """
    partition :: (a -> Bool) -> [a] -> ([a], [a])
    """  #544 (line in Coconut source)
    _coconut_where_items_8 = list(xs)  #546 (line in Coconut source)


# Indexing lists:


    return (_like(xs, (filter)(pred, _coconut_where_items_8)), _like(xs, (filter)(lambda x: not pred(x), _coconut_where_items_8)))  #545 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #541 (line in Coconut source)


_coconut_typevar_A_48 = _coconut.typing.TypeVar("_coconut_typevar_A_48", infer_variance=True)  #552 (line in Coconut source)

@_coconut_tco  #552 (line in Coconut source)
def elemIndex(x: _coconut_typevar_A_48, xs: _coconut.typing.Iterable[_coconut_typevar_A_48]) -> Maybe[int]:  #552 (line in Coconut source)
    """
    elemIndex :: Eq a => a -> [a] -> Maybe Int
    """  #555 (line in Coconut source)
    return _coconut_tail_call_of(findIndex)(lambda y: y == x, xs)  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndex)  #552 (line in Coconut source)


_coconut_typevar_A_49 = _coconut.typing.TypeVar("_coconut_typevar_A_49", infer_variance=True)  #559 (line in Coconut source)

@_coconut_tco  #559 (line in Coconut source)
def elemIndices(x: _coconut_typevar_A_49, xs: _coconut.typing.Iterable[_coconut_typevar_A_49]) -> _coconut.typing.Iterable[int]:  #559 (line in Coconut source)
    """
    elemIndices :: Eq a => a -> [a] -> [Int]
    """  #562 (line in Coconut source)
    return _coconut_tail_call_of(findIndices)(lambda y: y == x, xs)  #563 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndices)  #559 (line in Coconut source)


_coconut_typevar_A_50 = _coconut.typing.TypeVar("_coconut_typevar_A_50", infer_variance=True)  #566 (line in Coconut source)

def findIndex(pred: _coconut.typing.Callable[[_coconut_typevar_A_50], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_50]) -> Maybe[int]:  #566 (line in Coconut source)
    """
    findIndex :: (a -> Bool) -> [a] -> Maybe Int
    """  #569 (line in Coconut source)
    return (next)((map)(Just, findIndices(pred, xs)), nothing)  # type: ignore  #570 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #566 (line in Coconut source)


_coconut_typevar_A_51 = _coconut.typing.TypeVar("_coconut_typevar_A_51", infer_variance=True)  #573 (line in Coconut source)

@_coconut_tco  #573 (line in Coconut source)
def findIndices(pred: _coconut.typing.Callable[[_coconut_typevar_A_51], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_51]) -> _coconut.typing.Iterable[int]:  #573 (line in Coconut source)
    """
    findIndices :: (a -> Bool) -> [a] -> [Int]
    """  #576 (line in Coconut source)
    return _coconut_tail_call_of((map))(_coconut.operator.itemgetter((0)),  #577 (line in Coconut source)
        (filter)(lambda ix: pred(ix[1]),  #579 (line in Coconut source)
        enumerate(xs)))  #578 (line in Coconut source)


# Zipping and unzipping lists:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndices)  #573 (line in Coconut source)


if TYPE_CHECKING:  #587 (line in Coconut source)
    _coconut_typevar_A_52 = _coconut.typing.TypeVar("_coconut_typevar_A_52", infer_variance=True)  #587 (line in Coconut source)
    _coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #587 (line in Coconut source)
    @_coconut.typing.overload  #587 (line in Coconut source)
    @_coconut_tco  #587 (line in Coconut source)
    def zip(xs: _coconut.typing.Iterable[_coconut_typevar_A_52], ys: _coconut.typing.Iterable[_coconut_typevar_B_5]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_52, _coconut_typevar_B_5])]:  #587 (line in Coconut source)
        """
    zip :: [a] -> [b] -> [(a, b)]
    -- as with Python's zip, any number of lists will do (see zip3)
    """  #587 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #587 (line in Coconut source)
    @_coconut.typing.overload  #587 (line in Coconut source)
    @_coconut_tco  #587 (line in Coconut source)
    def zip(*xss: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[T.Tuple[T.Any, ...]]:  #587 (line in Coconut source)
        """
    zip :: [a] -> [b] -> [(a, b)]
    -- as with Python's zip, any number of lists will do (see zip3)
    """  #587 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #587 (line in Coconut source)
    @_coconut_tco  #587 (line in Coconut source)
    def zip(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #587 (line in Coconut source)
        """
    zip :: [a] -> [b] -> [(a, b)]
    -- as with Python's zip, any number of lists will do (see zip3)
    """  #587 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #587 (line in Coconut source)
else:  #587 (line in Coconut source)
    @_coconut_tco  #587 (line in Coconut source)
    @_coconut_match_params('0 *xss')  #591 (line in Coconut source)
    def zip(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #587 (line in Coconut source)
        """
    zip :: [a] -> [b] -> [(a, b)]
    -- as with Python's zip, any number of lists will do (see zip3)
    """  #587 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #587 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #587 (line in Coconut source)

        if not _coconut_match_check_2:  #594 (line in Coconut source)
            if TYPE_CHECKING:  #594 (line in Coconut source)
                _coconut_match_set_name_xss = _coconut_sentinel  #594 (line in Coconut source)
                xss = _coconut_sentinel  #594 (line in Coconut source)
            _coconut_match_set_name_xss = _coconut_match_args[0:]  #594 (line in Coconut source)
            if not _coconut_match_kwargs:  #594 (line in Coconut source)
                _coconut_match_check_2 = True  #594 (line in Coconut source)
            if _coconut_match_check_2:  #594 (line in Coconut source)
                xss = _coconut_match_set_name_xss  #594 (line in Coconut source)

                return _coconut_tail_call_of(_builtin_zip)(*xss)  #594 (line in Coconut source)



        if _coconut_match_check_2 is False:  #587 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\zip[A, B]:', _coconut_match_args)  #587 (line in Coconut source)




_coconut_typevar_A_53 = _coconut.typing.TypeVar("_coconut_typevar_A_53", infer_variance=True)  #597 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #597 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #597 (line in Coconut source)

@_coconut_tco  #597 (line in Coconut source)
def zip3(xs: _coconut.typing.Iterable[_coconut_typevar_A_53], ys: _coconut.typing.Iterable[_coconut_typevar_B_6], zs: _coconut.typing.Iterable[_coconut_typevar_C_0]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_53, _coconut_typevar_B_6, _coconut_typevar_C_0])]:  #597 (line in Coconut source)
    """
    zip3 :: [a] -> [b] -> [c] -> [(a, b, c)]
    """  #600 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_zip)(xs, ys, zs)  #601 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip3)  #597 (line in Coconut source)


@_coconut_tco  #604 (line in Coconut source)
def zipN(*xss: _coconut.typing.Iterable[T.Any]) -> T.Iterator[T.Tuple[T.Any, ...]]:  #604 (line in Coconut source)
    """
    zipN(xs1, xs2, ...) is zip, zip3, zip4, ... for any number of lists
    """  #607 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_zip)(*xss)  #608 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipN)  #604 (line in Coconut source)


zip4 = zip5 = zip6 = zip7 = zipN  #611 (line in Coconut source)


_coconut_typevar_A_54 = _coconut.typing.TypeVar("_coconut_typevar_A_54", infer_variance=True)  #614 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #614 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #614 (line in Coconut source)

@_coconut_tco  #614 (line in Coconut source)
def zipWith(func: _coconut.typing.Callable[[_coconut_typevar_A_54, _coconut_typevar_B_7], _coconut_typevar_C_1], xs: _coconut.typing.Iterable[_coconut_typevar_A_54], ys: _coconut.typing.Iterable[_coconut_typevar_B_7]) -> _coconut.typing.Iterable[_coconut_typevar_C_1]:  #614 (line in Coconut source)
    """
    zipWith :: (a -> b -> c) -> [a] -> [b] -> [c]
    """  #617 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_map)(func, xs, ys)  #618 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #614 (line in Coconut source)


_coconut_typevar_A_55 = _coconut.typing.TypeVar("_coconut_typevar_A_55", infer_variance=True)  #621 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #621 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #621 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #621 (line in Coconut source)

@_coconut_tco  #621 (line in Coconut source)
def zipWith3(func: _coconut.typing.Callable[[_coconut_typevar_A_55, _coconut_typevar_B_8, _coconut_typevar_C_2], _coconut_typevar_D_0], xs: _coconut.typing.Iterable[_coconut_typevar_A_55], ys: _coconut.typing.Iterable[_coconut_typevar_B_8], zs: _coconut.typing.Iterable[_coconut_typevar_C_2]) -> _coconut.typing.Iterable[_coconut_typevar_D_0]:  #621 (line in Coconut source)
    """
    zipWith3 :: (a -> b -> c -> d) -> [a] -> [b] -> [c] -> [d]
    """  #624 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_map)(func, xs, ys, zs)  #625 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith3)  #621 (line in Coconut source)


@_coconut_tco  #628 (line in Coconut source)
def zipWithN(func: _coconut.typing.Callable[..., T.Any], *xss: _coconut.typing.Iterable[T.Any]) -> T.Iterator[T.Any]:  #628 (line in Coconut source)
    """
    zipWithN(func, xs1, xs2, ...) is zipWith, zipWith3, ... for any number of lists
    """  #631 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_map)(func, *xss)  #632 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWithN)  #628 (line in Coconut source)


zipWith4 = zipWith5 = zipWith6 = zipWith7 = zipWithN  #635 (line in Coconut source)


_coconut_typevar_A_56 = _coconut.typing.TypeVar("_coconut_typevar_A_56", infer_variance=True)  #638 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #638 (line in Coconut source)

@_coconut_tco  #638 (line in Coconut source)
def unzip(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_56, _coconut_typevar_B_9])]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_56], _coconut.typing.Sequence[_coconut_typevar_B_9]]):  #638 (line in Coconut source)
    """
    unzip :: [(a, b)] -> ([a], [b])
    """  #641 (line in Coconut source)
    return _coconut_tail_call_of(unzipN)(pairs, 2)  # type: ignore  #642 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip)  #638 (line in Coconut source)


_coconut_typevar_A_57 = _coconut.typing.TypeVar("_coconut_typevar_A_57", infer_variance=True)  #645 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #645 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #645 (line in Coconut source)

@_coconut_tco  #645 (line in Coconut source)
def unzip3(triples: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_57, _coconut_typevar_B_10, _coconut_typevar_C_3])]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_57], _coconut.typing.Sequence[_coconut_typevar_B_10], _coconut.typing.Sequence[_coconut_typevar_C_3]]):  #645 (line in Coconut source)
    """
    unzip3 :: [(a, b, c)] -> ([a], [b], [c])
    """  #648 (line in Coconut source)
    return _coconut_tail_call_of(unzipN)(triples, 3)  # type: ignore  #649 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip3)  #645 (line in Coconut source)


def unzipN(tuples: _coconut.typing.Iterable[T.Tuple[T.Any, ...]], n: int) -> T.Tuple[T.List[T.Any], ...]:  #652 (line in Coconut source)
    """
    unzipN(tuples, n) is unzip, unzip3, ... for tuples of length n
    """  #655 (line in Coconut source)
    _coconut_where_items_9 = list(tuples)  #657 (line in Coconut source)


    return tuple((list(col) for col in zip(*_coconut_where_items_9))) if _coconut_where_items_9 else ([],) * n  #656 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzipN)  #652 (line in Coconut source)


unzip4 = _coconut_complex_partial(unzipN, {1: 4}, 2, ())  #660 (line in Coconut source)
unzip5 = _coconut_complex_partial(unzipN, {1: 5}, 2, ())  #661 (line in Coconut source)
unzip6 = _coconut_complex_partial(unzipN, {1: 6}, 2, ())  #662 (line in Coconut source)
unzip7 = _coconut_complex_partial(unzipN, {1: 7}, 2, ())  #663 (line in Coconut source)


# Functions on strings:


@_coconut_tco  #669 (line in Coconut source)
def lines(s: str) -> _coconut.typing.Sequence[str]:  #669 (line in Coconut source)
    """
    lines :: String -> [String]
    """  #672 (line in Coconut source)
    if s.endswith("\n"):  #673 (line in Coconut source)
        return s.split("\n")[:-1]  #673 (line in Coconut source)
    if s:  #673 (line in Coconut source)
        return _coconut_tail_call_of(s.split)("\n")  #673 (line in Coconut source)
    return []  #673 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lines)  #669 (line in Coconut source)


@_coconut_tco  #676 (line in Coconut source)
def words(s: str) -> _coconut.typing.Sequence[str]:  #676 (line in Coconut source)
    """
    words :: String -> [String]
    """  #679 (line in Coconut source)
    return _coconut_tail_call_of(s.split)()  #680 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(words)  #676 (line in Coconut source)


def unlines(strs: _coconut.typing.Iterable[str]) -> str:  #683 (line in Coconut source)
    """
    unlines :: [String] -> String
    """  #686 (line in Coconut source)
    return "".join((s + "\n" for s in strs))  #687 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unlines)  #683 (line in Coconut source)


def unwords(strs: _coconut.typing.Iterable[str]) -> str:  #690 (line in Coconut source)
    """
    unwords :: [String] -> String
    """  #693 (line in Coconut source)
    return " ".join(strs)  #694 (line in Coconut source)


# "Set" operations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unwords)  #690 (line in Coconut source)


_coconut_typevar_A_58 = _coconut.typing.TypeVar("_coconut_typevar_A_58", infer_variance=True)  #700 (line in Coconut source)

@_coconut_tco  #700 (line in Coconut source)
def nub(xs: _coconut.typing.Iterable[_coconut_typevar_A_58]) -> _coconut.typing.Iterable[_coconut_typevar_A_58]:  #700 (line in Coconut source)
    """
    nub :: Eq a => [a] -> [a]
    -- O(n^2), as in Haskell, since it only requires Eq (see nubOrd for O(n log n))
    """  #704 (line in Coconut source)
    return _coconut_tail_call_of(nubBy)((_coconut.operator.eq), xs)  #705 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nub)  #700 (line in Coconut source)


_coconut_typevar_A_59 = _coconut.typing.TypeVar("_coconut_typevar_A_59", infer_variance=True)  #708 (line in Coconut source)

@_coconut_tco  #708 (line in Coconut source)
def nubBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_59, _coconut_typevar_A_59], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_59]) -> _coconut.typing.Iterable[_coconut_typevar_A_59]:  #708 (line in Coconut source)
    """
    nubBy :: (a -> a -> Bool) -> [a] -> [a]
    """  #711 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, reduce(lambda seen, x: seen if _builtins.any((eq_func(y, x) for y in seen)) else seen + (x,), xs, ()))  # type: ignore  #712 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubBy)  #708 (line in Coconut source)


_coconut_typevar_A_60 = _coconut.typing.TypeVar("_coconut_typevar_A_60", infer_variance=True)  #715 (line in Coconut source)

@_coconut_tco  #715 (line in Coconut source)
def nubOrd(xs: _coconut.typing.Iterable[_coconut_typevar_A_60]) -> _coconut.typing.Iterable[_coconut_typevar_A_60]:  #715 (line in Coconut source)
    """
    import Data.Containers.ListUtils
    nubOrd :: Ord a => [a] -> [a]
    -- requires hashable elements
    """  #720 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, dict.fromkeys(xs))  #721 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubOrd)  #715 (line in Coconut source)


_coconut_typevar_A_61 = _coconut.typing.TypeVar("_coconut_typevar_A_61", infer_variance=True)  #724 (line in Coconut source)

@_coconut_tco  #724 (line in Coconut source)
def delete(x: _coconut_typevar_A_61, xs: _coconut.typing.Iterable[_coconut_typevar_A_61]) -> _coconut.typing.Sequence[_coconut_typevar_A_61]:  #724 (line in Coconut source)
    """
    delete :: Eq a => a -> [a] -> [a]
    """  #727 (line in Coconut source)
    return _coconut_tail_call_of(deleteBy)((_coconut.operator.eq), x, xs)  #728 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #724 (line in Coconut source)


_coconut_typevar_A_62 = _coconut.typing.TypeVar("_coconut_typevar_A_62", infer_variance=True)  #731 (line in Coconut source)

@_coconut_tco  #731 (line in Coconut source)
def deleteBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_62, _coconut_typevar_A_62], bool], x: _coconut_typevar_A_62, xs: _coconut.typing.Iterable[_coconut_typevar_A_62]) -> _coconut.typing.Sequence[_coconut_typevar_A_62]:  #731 (line in Coconut source)
    """
    deleteBy :: (a -> a -> Bool) -> a -> [a] -> [a]
    """  #734 (line in Coconut source)
    _coconut_where_items_10 = list(xs)  #736 (line in Coconut source)
    _coconut_where_i_0 = next((j for j, y in enumerate(_coconut_where_items_10) if eq_func(x, y)), None)  #737 (line in Coconut source)


    if _coconut_where_i_0 is not None:  #735 (line in Coconut source)
        return _coconut_tail_call_of(_like)(xs, _coconut_where_items_10[:_coconut_where_i_0] + _coconut_where_items_10[_coconut_where_i_0 + 1:])  #735 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, _coconut_where_items_10)  #735 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteBy)  #731 (line in Coconut source)


_coconut_typevar_A_63 = _coconut.typing.TypeVar("_coconut_typevar_A_63", infer_variance=True)  #740 (line in Coconut source)

@_coconut_tco  #740 (line in Coconut source)
def difference(xs: _coconut.typing.Iterable[_coconut_typevar_A_63], ys: _coconut.typing.Iterable[_coconut_typevar_A_63]) -> _coconut.typing.Sequence[_coconut_typevar_A_63]:  #740 (line in Coconut source)
    """
    difference :: Eq a => [a] -> [a] -> [a]
    difference = (\\\\)
    """  #744 (line in Coconut source)
    return _coconut_tail_call_of(deleteFirstsBy)((_coconut.operator.eq), xs, ys)  #745 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(difference)  #740 (line in Coconut source)


_coconut_typevar_A_64 = _coconut.typing.TypeVar("_coconut_typevar_A_64", infer_variance=True)  #748 (line in Coconut source)

@_coconut_tco  #748 (line in Coconut source)
def deleteFirstsBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_64, _coconut_typevar_A_64], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_64], ys: _coconut.typing.Iterable[_coconut_typevar_A_64]) -> _coconut.typing.Sequence[_coconut_typevar_A_64]:  #748 (line in Coconut source)
    """
    deleteFirstsBy :: (a -> a -> Bool) -> [a] -> [a] -> [a]
    """  #751 (line in Coconut source)
    return _coconut_tail_call_of(foldl)(lambda acc, y: deleteBy(eq_func, y, acc), _like(xs, xs), ys)  #752 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteFirstsBy)  #748 (line in Coconut source)


_coconut_typevar_A_65 = _coconut.typing.TypeVar("_coconut_typevar_A_65", infer_variance=True)  #755 (line in Coconut source)

@_coconut_tco  #755 (line in Coconut source)
def union(xs: _coconut.typing.Iterable[_coconut_typevar_A_65], ys: _coconut.typing.Iterable[_coconut_typevar_A_65]) -> _coconut.typing.Sequence[_coconut_typevar_A_65]:  #755 (line in Coconut source)
    """
    union :: Eq a => [a] -> [a] -> [a]
    """  #758 (line in Coconut source)
    return _coconut_tail_call_of(unionBy)((_coconut.operator.eq), xs, ys)  #759 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #755 (line in Coconut source)


_coconut_typevar_A_66 = _coconut.typing.TypeVar("_coconut_typevar_A_66", infer_variance=True)  #762 (line in Coconut source)

@_coconut_tco  #762 (line in Coconut source)
def unionBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_66, _coconut_typevar_A_66], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_66], ys: _coconut.typing.Iterable[_coconut_typevar_A_66]) -> _coconut.typing.Sequence[_coconut_typevar_A_66]:  #762 (line in Coconut source)
    """
    unionBy :: (a -> a -> Bool) -> [a] -> [a] -> [a]
    """  #765 (line in Coconut source)
    _coconut_where_items_11 = list(xs)  #767 (line in Coconut source)


    return _coconut_tail_call_of(_like)(xs, _coconut_where_items_11 + list(foldl(lambda acc, x: deleteBy(eq_func, x, acc), list(nubBy(eq_func, ys)), _coconut_where_items_11)))  #766 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionBy)  #762 (line in Coconut source)


_coconut_typevar_A_67 = _coconut.typing.TypeVar("_coconut_typevar_A_67", infer_variance=True)  #770 (line in Coconut source)

@_coconut_tco  #770 (line in Coconut source)
def intersect(xs: _coconut.typing.Iterable[_coconut_typevar_A_67], ys: _coconut.typing.Iterable[_coconut_typevar_A_67]) -> _coconut.typing.Sequence[_coconut_typevar_A_67]:  #770 (line in Coconut source)
    """
    intersect :: Eq a => [a] -> [a] -> [a]
    """  #773 (line in Coconut source)
    return _coconut_tail_call_of(intersectBy)((_coconut.operator.eq), xs, ys)  #774 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersect)  #770 (line in Coconut source)


_coconut_typevar_A_68 = _coconut.typing.TypeVar("_coconut_typevar_A_68", infer_variance=True)  #777 (line in Coconut source)

@_coconut_tco  #777 (line in Coconut source)
def intersectBy(eq_func: _coconut.typing.Callable[[_coconut_typevar_A_68, _coconut_typevar_A_68], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_68], ys: _coconut.typing.Iterable[_coconut_typevar_A_68]) -> _coconut.typing.Sequence[_coconut_typevar_A_68]:  #777 (line in Coconut source)
    """
    intersectBy :: (a -> a -> Bool) -> [a] -> [a] -> [a]
    """  #780 (line in Coconut source)
    _coconut_where_others_0 = list(ys)  #782 (line in Coconut source)


# Ordered lists:


    return _coconut_tail_call_of(_like)(xs, (filter)(lambda x: _builtins.any((eq_func(x, y) for y in _coconut_where_others_0)), xs))  #781 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectBy)  #777 (line in Coconut source)


_coconut_typevar_A_69 = _coconut.typing.TypeVar("_coconut_typevar_A_69", infer_variance=True)  #788 (line in Coconut source)

@_coconut_tco  #788 (line in Coconut source)
def sort(xs: _coconut.typing.Iterable[_coconut_typevar_A_69]) -> _coconut.typing.Sequence[_coconut_typevar_A_69]:  #788 (line in Coconut source)
    """
    sort :: Ord a => [a] -> [a]
    -- a stable sort, as in Haskell
    """  #792 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, sorted(xs))  # type: ignore  #793 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort)  #788 (line in Coconut source)


_coconut_typevar_A_70 = _coconut.typing.TypeVar("_coconut_typevar_A_70", infer_variance=True)  #796 (line in Coconut source)

@_coconut_tco  #796 (line in Coconut source)
def sortOn(key: _coconut.typing.Callable[[_coconut_typevar_A_70], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_70]) -> _coconut.typing.Sequence[_coconut_typevar_A_70]:  #796 (line in Coconut source)
    """
    sortOn :: Ord b => (a -> b) -> [a] -> [a]
    """  #799 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, sorted(xs, key=key))  #800 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortOn)  #796 (line in Coconut source)


_coconut_typevar_A_71 = _coconut.typing.TypeVar("_coconut_typevar_A_71", infer_variance=True)  #803 (line in Coconut source)

@_coconut_tco  #803 (line in Coconut source)
def sortBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_71, _coconut_typevar_A_71], Ordering], xs: _coconut.typing.Iterable[_coconut_typevar_A_71]) -> _coconut.typing.Sequence[_coconut_typevar_A_71]:  #803 (line in Coconut source)
    """
    sortBy :: (a -> a -> Ordering) -> [a] -> [a]
    """  #806 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, sorted(xs, key=_key_of(cmp)))  #807 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortBy)  #803 (line in Coconut source)


_coconut_typevar_A_72 = _coconut.typing.TypeVar("_coconut_typevar_A_72", infer_variance=True)  #810 (line in Coconut source)

@_coconut_tco  #810 (line in Coconut source)
def insert(x: _coconut_typevar_A_72, xs: _coconut.typing.Iterable[_coconut_typevar_A_72]) -> _coconut.typing.Sequence[_coconut_typevar_A_72]:  #810 (line in Coconut source)
    """
    insert :: Ord a => a -> [a] -> [a]
    """  #813 (line in Coconut source)
    return _coconut_tail_call_of(insertBy)(compare, x, xs)  # type: ignore  #814 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #810 (line in Coconut source)


_coconut_typevar_A_73 = _coconut.typing.TypeVar("_coconut_typevar_A_73", infer_variance=True)  #817 (line in Coconut source)

@_coconut_tco  #817 (line in Coconut source)
def insertBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_73, _coconut_typevar_A_73], Ordering], x: _coconut_typevar_A_73, xs: _coconut.typing.Iterable[_coconut_typevar_A_73]) -> _coconut.typing.Sequence[_coconut_typevar_A_73]:  #817 (line in Coconut source)
    """
    insertBy :: (a -> a -> Ordering) -> a -> [a] -> [a]
    """  #820 (line in Coconut source)
    _coconut_where_items_12 = list(xs)  #822 (line in Coconut source)
    _coconut_where_n_1 = (  #823 (line in Coconut source)
        (len)(  #827 (line in Coconut source)
        (tuple)(  #826 (line in Coconut source)
        (takewhile)(lambda y: cmp(x, y) == gt, _coconut_where_items_12))))  #825 (line in Coconut source)


# Generalized functions:

    return _coconut_tail_call_of(_like)(xs, _coconut_where_items_12[:_coconut_where_n_1] + [x,] + _coconut_where_items_12[_coconut_where_n_1:])  #821 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertBy)  #817 (line in Coconut source)


genericLength = length  #833 (line in Coconut source)
genericTake = take  #834 (line in Coconut source)
genericDrop = drop  #835 (line in Coconut source)
genericSplitAt = splitAt  #836 (line in Coconut source)
genericIndex = at  #837 (line in Coconut source)
genericReplicate = replicate  #838 (line in Coconut source)


_coconut_typevar_A_74 = _coconut.typing.TypeVar("_coconut_typevar_A_74", infer_variance=True)  #841 (line in Coconut source)

@_coconut_tco  #841 (line in Coconut source)
def compareLength(xs: _coconut.typing.Iterable[_coconut_typevar_A_74], n: int) -> Ordering:  #841 (line in Coconut source)
    """
    compareLength :: [a] -> Int -> Ordering
    -- compare(length(xs), n), but only looking at as much of xs as it has
    --  to (so xs can be infinite)
    """  #846 (line in Coconut source)
    return _coconut_tail_call_of(compare)(sum((1 for _ in _coconut_iter_getitem(xs, _coconut.slice(None, n + 1)))) if n >= 0 else 1, max(n, 0))  #847 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compareLength)  #841 (line in Coconut source)


_coconut_typevar_A_75 = _coconut.typing.TypeVar("_coconut_typevar_A_75", infer_variance=True)  #850 (line in Coconut source)

def inits1(xs: _coconut.typing.Iterable[_coconut_typevar_A_75]) -> T.List[T.Any]:  #850 (line in Coconut source)
    """
    inits1 :: [a] -> [NonEmpty a]
    -- the non-empty prefixes of xs
    """  #854 (line in Coconut source)
    from prelude.Data.List.NonEmpty import fromList  #855 (line in Coconut source)
    return [fromList(ys) for ys in inits(xs)[1:]]  #856 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inits1)  #850 (line in Coconut source)


_coconut_typevar_A_76 = _coconut.typing.TypeVar("_coconut_typevar_A_76", infer_variance=True)  #859 (line in Coconut source)

def tails1(xs: _coconut.typing.Iterable[_coconut_typevar_A_76]) -> T.List[T.Any]:  #859 (line in Coconut source)
    """
    tails1 :: [a] -> [NonEmpty a]
    -- the non-empty suffixes of xs
    """  #863 (line in Coconut source)
    from prelude.Data.List.NonEmpty import fromList  #864 (line in Coconut source)
    return [fromList(ys) for ys in tails(xs)[:-1]]  #865 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails1)  #859 (line in Coconut source)


__all__ = [  #868 (line in Coconut source)
    "cons",  #869 (line in Coconut source)
    "chain",  #870 (line in Coconut source)
    "head",  #871 (line in Coconut source)
    "last",  #872 (line in Coconut source)
    "tail",  #873 (line in Coconut source)
    "init",  #874 (line in Coconut source)
    "uncons",  #875 (line in Coconut source)
    "unsnoc",  #876 (line in Coconut source)
    "singleton",  #877 (line in Coconut source)
    "null",  #878 (line in Coconut source)
    "length",  #879 (line in Coconut source)
    "map",  #880 (line in Coconut source)
    "reverse",  #881 (line in Coconut source)
    "at",  #882 (line in Coconut source)
    "atMaybe",  #883 (line in Coconut source)
    "intersperse",  #884 (line in Coconut source)
    "intercalate",  #885 (line in Coconut source)
    "transpose",  #886 (line in Coconut source)
    "subsequences",  #887 (line in Coconut source)
    "permutations",  #888 (line in Coconut source)
    "foldl",  #889 (line in Coconut source)
    "foldl_",  #890 (line in Coconut source)
    "foldl1",  #891 (line in Coconut source)
    "foldl1_",  #892 (line in Coconut source)
    "foldr",  #893 (line in Coconut source)
    "foldr1",  #894 (line in Coconut source)
    "concat",  #895 (line in Coconut source)
    "concatMap",  #896 (line in Coconut source)
    "and_",  #897 (line in Coconut source)
    "or_",  #898 (line in Coconut source)
    "any",  #899 (line in Coconut source)
    "all",  #900 (line in Coconut source)
    "sum",  #901 (line in Coconut source)
    "product",  #902 (line in Coconut source)
    "maximum",  #903 (line in Coconut source)
    "minimum",  #904 (line in Coconut source)
    "scanl",  #905 (line in Coconut source)
    "scanl_",  #906 (line in Coconut source)
    "scanl1",  #907 (line in Coconut source)
    "scanr",  #908 (line in Coconut source)
    "scanr1",  #909 (line in Coconut source)
    "mapAccumL",  #910 (line in Coconut source)
    "mapAccumR",  #911 (line in Coconut source)
    "iterate",  #912 (line in Coconut source)
    "iterate_",  #913 (line in Coconut source)
    "repeat",  #914 (line in Coconut source)
    "replicate",  #915 (line in Coconut source)
    "cycle",  #916 (line in Coconut source)
    "unfoldr",  #917 (line in Coconut source)
    "take",  #918 (line in Coconut source)
    "drop",  #919 (line in Coconut source)
    "splitAt",  #920 (line in Coconut source)
    "takeWhile",  #921 (line in Coconut source)
    "dropWhile",  #922 (line in Coconut source)
    "dropWhileEnd",  #923 (line in Coconut source)
    "span",  #924 (line in Coconut source)
    "break_",  #925 (line in Coconut source)
    "stripPrefix",  #926 (line in Coconut source)
    "stripSuffix",  #927 (line in Coconut source)
    "group",  #928 (line in Coconut source)
    "inits",  #929 (line in Coconut source)
    "tails",  #930 (line in Coconut source)
    "isPrefixOf",  #931 (line in Coconut source)
    "isSuffixOf",  #932 (line in Coconut source)
    "isInfixOf",  #933 (line in Coconut source)
    "isSubsequenceOf",  #934 (line in Coconut source)
    "elem",  #935 (line in Coconut source)
    "notElem",  #936 (line in Coconut source)
    "lookup",  #937 (line in Coconut source)
    "find",  #938 (line in Coconut source)
    "filter",  #939 (line in Coconut source)
    "partition",  #940 (line in Coconut source)
    "elemIndex",  #941 (line in Coconut source)
    "elemIndices",  #942 (line in Coconut source)
    "findIndex",  #943 (line in Coconut source)
    "findIndices",  #944 (line in Coconut source)
    "zip",  #945 (line in Coconut source)
    "zip3",  #946 (line in Coconut source)
    "zip4",  #947 (line in Coconut source)
    "zip5",  #948 (line in Coconut source)
    "zip6",  #949 (line in Coconut source)
    "zip7",  #950 (line in Coconut source)
    "zipN",  #951 (line in Coconut source)
    "zipWith",  #952 (line in Coconut source)
    "zipWith3",  #953 (line in Coconut source)
    "zipWith4",  #954 (line in Coconut source)
    "zipWith5",  #955 (line in Coconut source)
    "zipWith6",  #956 (line in Coconut source)
    "zipWith7",  #957 (line in Coconut source)
    "zipWithN",  #958 (line in Coconut source)
    "unzip",  #959 (line in Coconut source)
    "unzip3",  #960 (line in Coconut source)
    "unzip4",  #961 (line in Coconut source)
    "unzip5",  #962 (line in Coconut source)
    "unzip6",  #963 (line in Coconut source)
    "unzip7",  #964 (line in Coconut source)
    "unzipN",  #965 (line in Coconut source)
    "lines",  #966 (line in Coconut source)
    "words",  #967 (line in Coconut source)
    "unlines",  #968 (line in Coconut source)
    "unwords",  #969 (line in Coconut source)
    "nub",  #970 (line in Coconut source)
    "nubOrd",  #971 (line in Coconut source)
    "delete",  #972 (line in Coconut source)
    "difference",  #973 (line in Coconut source)
    "union",  #974 (line in Coconut source)
    "intersect",  #975 (line in Coconut source)
    "sort",  #976 (line in Coconut source)
    "sortOn",  #977 (line in Coconut source)
    "sortBy",  #978 (line in Coconut source)
    "insert",  #979 (line in Coconut source)
    "insertBy",  #980 (line in Coconut source)
    "nubBy",  #981 (line in Coconut source)
    "deleteBy",  #982 (line in Coconut source)
    "deleteFirstsBy",  #983 (line in Coconut source)
    "unionBy",  #984 (line in Coconut source)
    "intersectBy",  #985 (line in Coconut source)
    "groupBy",  #986 (line in Coconut source)
    "maximumBy",  #987 (line in Coconut source)
    "minimumBy",  #988 (line in Coconut source)
    "genericLength",  #989 (line in Coconut source)
    "genericTake",  #990 (line in Coconut source)
    "genericDrop",  #991 (line in Coconut source)
    "genericSplitAt",  #992 (line in Coconut source)
    "genericIndex",  #993 (line in Coconut source)
    "genericReplicate",  #994 (line in Coconut source)
    "compareLength",  #995 (line in Coconut source)
    "inits1",  #996 (line in Coconut source)
    "tails1"]  #997 (line in Coconut source)
