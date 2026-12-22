#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x783709c

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../prelude-source/base/foldable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The Foldable and Traversable type classes.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #6 (line in Coconut source)
from collections.abc import Sized as _Sized  #6 (line in Coconut source)

from prelude.base.instances import defines  #8 (line in Coconut source)
from prelude.base.instances import method  #8 (line in Coconut source)
from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.classes import liftA2  #9 (line in Coconut source)
from prelude.base.classes import seqAr  #9 (line in Coconut source)
from prelude.base.classes import seqM  #9 (line in Coconut source)
from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.classes import rebuild  #9 (line in Coconut source)
from prelude.base.classes import mappend  #9 (line in Coconut source)
from prelude.base.classes import mempty  #9 (line in Coconut source)
from prelude.base.classes import alt  #9 (line in Coconut source)
from prelude.base.classes import empty  #9 (line in Coconut source)
from prelude.base.types import Ordering  #22 (line in Coconut source)
from prelude.base.types import gt  #22 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import nothing  #22 (line in Coconut source)


# Python built-ins, before we shadow them
_builtin_sum: T.Any = sum  #32 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #32 (line in Coconut source)
_builtin_any: T.Any = any  #33 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #33 (line in Coconut source)
_builtin_all: T.Any = all  #34 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #34 (line in Coconut source)
_builtin_max: T.Any = max  #35 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #35 (line in Coconut source)
_builtin_min: T.Any = min  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)


# Foldable:

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #41 (line in Coconut source)
if TYPE_CHECKING:  #41 (line in Coconut source)
    Foldable: _coconut.typing.TypeAlias = '_coconut.typing.Iterable[_coconut_typevar_A_0]'  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    Foldable = _coconut_type_alias('Foldable', '_coconut.typing.Iterable[_coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #41 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #44 (line in Coconut source)

@_coconut_tco  #44 (line in Coconut source)
def toList(xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> _coconut.typing.Iterable[_coconut_typevar_A_1]:  #44 (line in Coconut source)
    """
    toList :: Foldable t => t a -> [a]
    -- toList is overridden by the __toList__ method; by default, it iterates,
    --  except for mappings, which are folded over their values (as with
    --  Haskell's Data.Map); the result may be lazy (see toList_ for a list)
    """  #50 (line in Coconut source)
    if (defines)(xs, "__toList__"):  # type: ignore  #51 (line in Coconut source)
        return _coconut_tail_call_of(method(xs, "__toList__"))()  # type: ignore  #51 (line in Coconut source)
    if (isinstance)(xs, _Mapping):  # type: ignore  #51 (line in Coconut source)
        return _coconut_tail_call_of(xs.values)()  # type: ignore  #51 (line in Coconut source)
    return xs  # type: ignore  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #44 (line in Coconut source)


def _list(xs: T.Any) -> list:  #58 (line in Coconut source)
    return (list)(toList(xs))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_list)  #58 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #62 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #62 (line in Coconut source)

@_coconut_tco  #62 (line in Coconut source)
def foldr(func: _coconut.typing.Callable[[_coconut_typevar_A_2, _coconut_typevar_B_0], _coconut_typevar_B_0], init: _coconut_typevar_B_0, xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> _coconut_typevar_B_0:  #62 (line in Coconut source)
    """
    foldr :: Foldable t => (a -> b -> b) -> b -> t a -> b
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(reduce, {0: lambda acc, x: func(x, acc), 2: init}, 3, ())))(reversed(_list(xs)))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr)  #62 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #69 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #69 (line in Coconut source)

def foldl(func: _coconut.typing.Callable[[_coconut_typevar_B_1, _coconut_typevar_A_3], _coconut_typevar_B_1], init: _coconut_typevar_B_1, xs: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> _coconut_typevar_B_1:  #69 (line in Coconut source)
    """
    foldl :: Foldable t => (b -> a -> b) -> b -> t a -> b
    """  #72 (line in Coconut source)
    return reduce(func, toList(xs), init)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl)  #69 (line in Coconut source)


foldl_ = foldl  #76 (line in Coconut source)
foldr_ = foldr  #77 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #80 (line in Coconut source)

def foldr1(func: _coconut.typing.Callable[[_coconut_typevar_A_4, _coconut_typevar_A_4], _coconut_typevar_A_4], xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> _coconut_typevar_A_4:  #80 (line in Coconut source)
    """
    foldr1 :: Foldable t => (a -> a -> a) -> t a -> a
    """  #83 (line in Coconut source)
    return (reduce)(lambda acc, x: func(x, acc), reversed(_list(xs)))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr1)  #80 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #87 (line in Coconut source)

def foldl1(func: _coconut.typing.Callable[[_coconut_typevar_A_5, _coconut_typevar_A_5], _coconut_typevar_A_5], xs: _coconut.typing.Iterable[_coconut_typevar_A_5]) -> _coconut_typevar_A_5:  #87 (line in Coconut source)
    """
    foldl1 :: Foldable t => (a -> a -> a) -> t a -> a
    """  #90 (line in Coconut source)
    return reduce(func, toList(xs))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl1)  #87 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #94 (line in Coconut source)

@_coconut_tco  #94 (line in Coconut source)
def foldMap(func: _coconut.typing.Callable[[_coconut_typevar_A_6], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_6]) -> T.Any:  #94 (line in Coconut source)
    """
    foldMap :: (Foldable t, Monoid m) => (a -> m) -> t a -> m
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(lambda x, acc: mappend(func(x), acc), mempty, xs)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMap)  #94 (line in Coconut source)


foldMap_ = foldMap  # foldMap' (evaluation is already strict)  #101 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def fold(xs: T.Any) -> T.Any:  #104 (line in Coconut source)
    """
    import Data.Foldable
    fold :: (Foldable t, Monoid m) => t m -> m
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(foldMap)(ident, xs)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #104 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def null(xs: T.Any) -> bool:  #112 (line in Coconut source)
    """
    null :: Foldable t => t a -> Bool
    """  #115 (line in Coconut source)
    items = toList(xs)  #116 (line in Coconut source)
    if (isinstance)(items, _Sized):  #117 (line in Coconut source)
        return len(items) == 0  #118 (line in Coconut source)
    return _coconut_tail_call_of(((_coconut.operator.is_)))(_sentinel, (_coconut_complex_partial(next, {1: _sentinel}, 2, ()))((iter)(items)))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #112 (line in Coconut source)


_sentinel = sentinel("_sentinel")  #127 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def length(xs: T.Any) -> int:  #130 (line in Coconut source)
    """
    length :: Foldable t => t a -> Int
    """  #133 (line in Coconut source)
    items = toList(xs)  #134 (line in Coconut source)
    if (isinstance)(items, _Sized):  #135 (line in Coconut source)
        return len(items)  #136 (line in Coconut source)
    return _coconut_tail_call_of((_builtin_sum))((map)(const(1), items))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #130 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #144 (line in Coconut source)

def elem(x: _coconut_typevar_A_7, xs: _coconut.typing.Iterable[_coconut_typevar_A_7]) -> bool:  #144 (line in Coconut source)
    """
    elem :: (Foldable t, Eq a) => a -> t a -> Bool
    """  #147 (line in Coconut source)
    return x in toList(xs)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #144 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #151 (line in Coconut source)

def notElem(x: _coconut_typevar_A_8, xs: _coconut.typing.Iterable[_coconut_typevar_A_8]) -> bool:  #151 (line in Coconut source)
    """
    notElem :: (Foldable t, Eq a) => a -> t a -> Bool
    """  #154 (line in Coconut source)
    return x not in toList(xs)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem)  #151 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #158 (line in Coconut source)

@_coconut_tco  #158 (line in Coconut source)
def maximum(xs: _coconut.typing.Iterable[_coconut_typevar_A_9]) -> _coconut_typevar_A_9:  #158 (line in Coconut source)
    """
    maximum :: (Foldable t, Ord a) => t a -> a
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_max)(toList(xs))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum)  #158 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #165 (line in Coconut source)

@_coconut_tco  #165 (line in Coconut source)
def minimum(xs: _coconut.typing.Iterable[_coconut_typevar_A_10]) -> _coconut_typevar_A_10:  #165 (line in Coconut source)
    """
    minimum :: (Foldable t, Ord a) => t a -> a
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_min)(toList(xs))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum)  #165 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #172 (line in Coconut source)

@_coconut_tco  #172 (line in Coconut source)
def maximumBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_11, _coconut_typevar_A_11], Ordering], xs: _coconut.typing.Iterable[_coconut_typevar_A_11]) -> _coconut_typevar_A_11:  #172 (line in Coconut source)
    """
    maximumBy :: Foldable t => (a -> a -> Ordering) -> t a -> a
    -- returns the last of the largest elements, as in Haskell
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(foldl1)(lambda x, y: x if cmp(x, y) == gt else y, xs)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumBy)  #172 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #180 (line in Coconut source)

@_coconut_tco  #180 (line in Coconut source)
def minimumBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_12, _coconut_typevar_A_12], Ordering], xs: _coconut.typing.Iterable[_coconut_typevar_A_12]) -> _coconut_typevar_A_12:  #180 (line in Coconut source)
    """
    minimumBy :: Foldable t => (a -> a -> Ordering) -> t a -> a
    -- returns the first of the smallest elements, as in Haskell
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(foldl1)(lambda x, y: y if cmp(x, y) == gt else x, xs)  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumBy)  #180 (line in Coconut source)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #188 (line in Coconut source)

@_coconut_tco  #188 (line in Coconut source)
def sum(xs: _coconut.typing.Iterable[_coconut_typevar_N_0]) -> _coconut_typevar_N_0:  #188 (line in Coconut source)
    """
    sum :: (Foldable t, Num a) => t a -> a
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_sum)(toList(xs))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sum)  #188 (line in Coconut source)


_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #195 (line in Coconut source)

def product(xs: _coconut.typing.Iterable[_coconut_typevar_N_1]) -> _coconut_typevar_N_1:  #195 (line in Coconut source)
    """
    product :: (Foldable t, Num a) => t a -> a
    """  #198 (line in Coconut source)
    return reduce((_coconut.operator.mul), toList(xs), 1)  # type: ignore  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(product)  #195 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def and_(xs: _coconut.typing.Iterable[bool]) -> bool:  #202 (line in Coconut source)
    """
    and_ :: Foldable t => t Bool -> Bool
    and_ = and
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_all)(toList(xs))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(and_)  #202 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def or_(xs: _coconut.typing.Iterable[bool]) -> bool:  #210 (line in Coconut source)
    """
    or_ :: Foldable t => t Bool -> Bool
    or_ = or
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_any)(toList(xs))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(or_)  #210 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #218 (line in Coconut source)

@_coconut_tco  #218 (line in Coconut source)
def any(pred: _coconut.typing.Callable[[_coconut_typevar_A_13], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_13]) -> bool:  #218 (line in Coconut source)
    """
    any :: Foldable t => (a -> Bool) -> t a -> Bool
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of((_builtin_any))((map)(pred, toList(xs)))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #218 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #229 (line in Coconut source)

@_coconut_tco  #229 (line in Coconut source)
def all(pred: _coconut.typing.Callable[[_coconut_typevar_A_14], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_14]) -> bool:  #229 (line in Coconut source)
    """
    all :: Foldable t => (a -> Bool) -> t a -> Bool
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of((_builtin_all))((map)(pred, toList(xs)))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #229 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #240 (line in Coconut source)

def concat(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_15]]) -> _coconut.typing.Iterable[_coconut_typevar_A_15]:  #240 (line in Coconut source)
    """
    concat :: Foldable t => t [a] -> [a]
    -- the result is a lazy iterator
    """  #244 (line in Coconut source)
    return ((flatten)((map)(toList, toList(xss))))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concat)  #240 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #252 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #252 (line in Coconut source)

def concatMap(func: _coconut.typing.Callable[[_coconut_typevar_A_16], _coconut.typing.Iterable[_coconut_typevar_B_2]], xs: _coconut.typing.Iterable[_coconut_typevar_A_16]) -> _coconut.typing.Iterable[_coconut_typevar_B_2]:  #252 (line in Coconut source)
    """
    concatMap :: Foldable t => (a -> [b]) -> t a -> [b]
    -- the result is a lazy iterator
    """  #256 (line in Coconut source)
    return ((flatten)((map)(_coconut_base_compose(func, (toList, 0, False)), toList(xs))))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatMap)  #252 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #264 (line in Coconut source)

@_coconut_tco  #264 (line in Coconut source)
def find(pred: _coconut.typing.Callable[[_coconut_typevar_A_17], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_17]) -> Maybe[_coconut_typevar_A_17]:  #264 (line in Coconut source)
    """
    import Data.Foldable
    find :: Foldable t => (a -> Bool) -> t a -> Maybe a
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(next, {1: nothing}, 2, ())))((map)(Just, (filter)(pred, toList(xs))))  # type: ignore  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #264 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def traverse_(func: T.Any, xs: T.Any) -> T.Any:  #272 (line in Coconut source)
    """
    traverse_ :: (Foldable t, Applicative f) => (a -> f b) -> t a -> f ()
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(lambda x, acc: seqAr(func(x), acc), pure(()), xs)  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverse_)  #272 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def for_(xs: T.Any, func: T.Any) -> T.Any:  #279 (line in Coconut source)
    """
    import Data.Foldable
    for_ :: (Foldable t, Applicative f) => t a -> (a -> f b) -> f ()
    """  #283 (line in Coconut source)
    return _coconut_tail_call_of(traverse_)(func, xs)  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(for_)  #279 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def mapM_(func: T.Any, xs: T.Any) -> T.Any:  #287 (line in Coconut source)
    """
    mapM_ :: (Foldable t, Monad m) => (a -> m b) -> t a -> m ()
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(lambda x, acc: (seqM)(func(x), acc), pure(()), xs)  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM_)  #287 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def forM_(xs: T.Any, func: T.Any) -> T.Any:  #294 (line in Coconut source)
    """
    import Control.Monad
    forM_ :: (Foldable t, Monad m) => t a -> (a -> m b) -> m ()
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(func, xs)  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forM_)  #294 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def sequenceA_(xs: T.Any) -> T.Any:  #302 (line in Coconut source)
    """
    sequenceA_ :: (Foldable t, Applicative f) => t (f a) -> f ()
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(traverse_)(ident, xs)  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequenceA_)  #302 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def sequence_(xs: T.Any) -> T.Any:  #309 (line in Coconut source)
    """
    sequence_ :: (Foldable t, Monad m) => t (m a) -> m ()
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(ident, xs)  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequence_)  #309 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def asum(xs: T.Any) -> T.Any:  #316 (line in Coconut source)
    """
    import Data.Foldable
    asum :: (Foldable t, Alternative f) => t (f a) -> f a
    """  #320 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(alt, empty, xs)  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asum)  #316 (line in Coconut source)


msum = asum  #324 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #327 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #327 (line in Coconut source)

@_coconut_tco  #327 (line in Coconut source)
def foldrM(func: _coconut.typing.Callable[[_coconut_typevar_A_18, _coconut_typevar_B_3], T.Any], init: _coconut_typevar_B_3, xs: _coconut.typing.Iterable[_coconut_typevar_A_18]) -> T.Any:  #327 (line in Coconut source)
    """
    import Data.Foldable
    foldrM :: (Foldable t, Monad m) => (a -> b -> m b) -> b -> t a -> m b
    """  #331 (line in Coconut source)
    return _coconut_tail_call_of(foldl(lambda k, x: (lambda acc: (bind)(func(x, acc), k)), (lambda acc: pure(acc)), xs))(init)  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrM)  #327 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #335 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #335 (line in Coconut source)

@_coconut_tco  #335 (line in Coconut source)
def foldlM(func: _coconut.typing.Callable[[_coconut_typevar_B_4, _coconut_typevar_A_19], T.Any], init: _coconut_typevar_B_4, xs: _coconut.typing.Iterable[_coconut_typevar_A_19]) -> T.Any:  #335 (line in Coconut source)
    """
    import Data.Foldable
    foldlM :: (Foldable t, Monad m) => (b -> a -> m b) -> b -> t a -> m b
    """  #339 (line in Coconut source)
    return _coconut_tail_call_of(foldr(lambda x, k: (lambda acc: (bind)(func(acc, x), k)), (lambda acc: pure(acc)), xs))(init)  #340 (line in Coconut source)


# Traversable:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlM)  #335 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #345 (line in Coconut source)
if TYPE_CHECKING:  #345 (line in Coconut source)
    Traversable: _coconut.typing.TypeAlias = '_coconut.typing.Iterable[_coconut_typevar_A_20]'  #345 (line in Coconut source)
else:  #345 (line in Coconut source)
    Traversable = _coconut_type_alias('Traversable', '_coconut.typing.Iterable[_coconut_typevar_A_20]', _coconut.globals(), None, None, (_coconut_typevar_A_20,))  #345 (line in Coconut source)



def _snoc(xs: T.Tuple[T.Any, ...], x: T.Any) -> T.Tuple[T.Any, ...]:  #348 (line in Coconut source)
    return xs + (x,)  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_snoc)  #348 (line in Coconut source)


if TYPE_CHECKING:  #352 (line in Coconut source)
    @_coconut_tco  #352 (line in Coconut source)
    def traverse(func: T.Any, xs: T.Any) -> T.Any:  #352 (line in Coconut source)
        """
    traverse :: (Traversable t, Applicative f) => (a -> f b) -> t a -> f (t b)
    -- traverse is overridden by the __traverse__ method; by default, it
    --  traverses sequences (and the values of mappings), rebuilding the
    --  same type of container
    """  #352 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #352 (line in Coconut source)
else:  #352 (line in Coconut source)
    @_coconut_tco  #352 (line in Coconut source)
    @_coconut_match_params('0 func, xs', {"func": 'T.Any', "xs": 'T.Any', "return": 'T.Any'})  #358 (line in Coconut source)
    def traverse(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #352 (line in Coconut source)
        """
    traverse :: (Traversable t, Applicative f) => (a -> f b) -> t a -> f (t b)
    -- traverse is overridden by the __traverse__ method; by default, it
    --  traverses sequences (and the values of mappings), rebuilding the
    --  same type of container
    """  #352 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #352 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #352 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #352 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #352 (line in Coconut source)
        if TYPE_CHECKING:  #352 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #352 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #352 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #352 (line in Coconut source)
        if not _coconut_match_check_0:  #360 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #360 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #360 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #360 (line in Coconut source)
            if TYPE_CHECKING:  #360 (line in Coconut source)
                func = _coconut_sentinel  #360 (line in Coconut source)
                xs = _coconut_sentinel  #360 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #360 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #360 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #360 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_0  #360 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_1  #360 (line in Coconut source)
                if not _coconut_match_kwargs:  #360 (line in Coconut source)
                    _coconut_match_check_0 = True  #360 (line in Coconut source)
            if _coconut_match_check_0:  #360 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #360 (line in Coconut source)
                    func = _coconut_match_set_name_func  #360 (line in Coconut source)
                if _coconut_match_set_name_xs is not _coconut_sentinel:  #360 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #360 (line in Coconut source)
            if _coconut_match_check_0 and not ((defines)(xs, "__traverse__")):  #360 (line in Coconut source)
                _coconut_match_check_0 = False  #360 (line in Coconut source)

            if _coconut_match_check_0:  #360 (line in Coconut source)

                    if TYPE_CHECKING:  #360 (line in Coconut source)
                        assert (defines)(xs, "__traverse__")  #360 (line in Coconut source)
                    return _coconut_tail_call_of(method(xs, "__traverse__"))(func)  #360 (line in Coconut source)

        if not _coconut_match_check_0:  #361 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #361 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #361 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #361 (line in Coconut source)
            if TYPE_CHECKING:  #361 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #361 (line in Coconut source)
                func = _coconut_sentinel  #361 (line in Coconut source)
                xs = _coconut_sentinel  #361 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #361 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #361 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #361 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, _Mapping):  #361 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_2  #361 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_3  #361 (line in Coconut source)
                    if not _coconut_match_kwargs:  #361 (line in Coconut source)
                        _coconut_match_check_0 = True  #361 (line in Coconut source)
            if _coconut_match_check_0:  #361 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #361 (line in Coconut source)
                    func = _coconut_match_set_name_func  #361 (line in Coconut source)
                if _coconut_match_set_name_xs is not _coconut_sentinel:  #361 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #361 (line in Coconut source)

            if _coconut_match_check_0:  #361 (line in Coconut source)

                    keys = (tuple)(xs.keys())  #362 (line in Coconut source)
                    return _coconut_tail_call_of((fmap))(lambda vals: rebuild(xs, zip(keys, vals)), traverse(func, (tuple)(xs.values())))  #363 (line in Coconut source)

        if not _coconut_match_check_0:  #364 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #364 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #364 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #364 (line in Coconut source)
            if TYPE_CHECKING:  #364 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #364 (line in Coconut source)
                func = _coconut_sentinel  #364 (line in Coconut source)
                xs = _coconut_sentinel  #364 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #364 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #364 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #364 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_4  #364 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_5  #364 (line in Coconut source)
                if not _coconut_match_kwargs:  #364 (line in Coconut source)
                    _coconut_match_check_0 = True  #364 (line in Coconut source)
            if _coconut_match_check_0:  #364 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #364 (line in Coconut source)
                    func = _coconut_match_set_name_func  #364 (line in Coconut source)
                if _coconut_match_set_name_xs is not _coconut_sentinel:  #364 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #364 (line in Coconut source)

            if _coconut_match_check_0:  #364 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(_coconut_partial(rebuild, xs), reduce(lambda acc, x: liftA2(_snoc, acc, func(x)), toList(xs), pure(())))  #365 (line in Coconut source)



        if _coconut_match_check_0 is False:  #352 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def traverse:', _coconut_match_args)  #352 (line in Coconut source)




@_coconut_tco  #368 (line in Coconut source)
def sequenceA(xs: T.Any) -> T.Any:  #368 (line in Coconut source)
    """
    sequenceA :: (Traversable t, Applicative f) => t (f a) -> f (t a)
    """  #371 (line in Coconut source)
    return _coconut_tail_call_of(traverse)(ident, xs)  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequenceA)  #368 (line in Coconut source)


mapM = traverse  #375 (line in Coconut source)
sequence = sequenceA  #376 (line in Coconut source)


@_coconut_tco  #379 (line in Coconut source)
def forM(xs: T.Any, func: T.Any) -> T.Any:  #379 (line in Coconut source)
    """
    import Control.Monad
    forM :: (Traversable t, Monad m) => t a -> (a -> m b) -> m (t b)
    """  #383 (line in Coconut source)
    return _coconut_tail_call_of(traverse)(func, xs)  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forM)  #379 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #387 (line in Coconut source)
_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #387 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #387 (line in Coconut source)

def mapAccumL(func: _coconut.typing.Callable[[_coconut_typevar_S_0, _coconut_typevar_A_21], (_coconut.typing.Tuple[_coconut_typevar_S_0, _coconut_typevar_B_5])], init: _coconut_typevar_S_0, xs: _coconut.typing.Iterable[_coconut_typevar_A_21]) -> (_coconut.typing.Tuple[_coconut_typevar_S_0, _coconut.typing.Sequence[_coconut_typevar_B_5]]):  #387 (line in Coconut source)
    """
    import Data.Traversable
    mapAccumL :: Traversable t => (s -> a -> (s, b)) -> s -> t a -> (s, t b)
    """  #391 (line in Coconut source)
    steps: T.List[T.Any] = (list)(scan(lambda acc_y, x: func(acc_y[0], x), toList(xs), (init, None)))  #392 (line in Coconut source)
    return (steps[-1][0], (list)((map)(_coconut.operator.itemgetter((1)), steps[1:])))  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumL)  #387 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #396 (line in Coconut source)
_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #396 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #396 (line in Coconut source)

def mapAccumR(func: _coconut.typing.Callable[[_coconut_typevar_S_1, _coconut_typevar_A_22], (_coconut.typing.Tuple[_coconut_typevar_S_1, _coconut_typevar_B_6])], init: _coconut_typevar_S_1, xs: _coconut.typing.Iterable[_coconut_typevar_A_22]) -> (_coconut.typing.Tuple[_coconut_typevar_S_1, _coconut.typing.Sequence[_coconut_typevar_B_6]]):  #396 (line in Coconut source)
    """
    import Data.Traversable
    mapAccumR :: Traversable t => (s -> a -> (s, b)) -> s -> t a -> (s, t b)
    """  #400 (line in Coconut source)
    _coconut_where_acc_0, _coconut_where_ys_0 = mapAccumL(func, init, reversed(_list(xs)))  #402 (line in Coconut source)


    return (_coconut_where_acc_0, _coconut_where_ys_0[::-1])  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumR)  #396 (line in Coconut source)


__all__ = ["Foldable", "toList", "foldr", "foldl", "foldr_", "foldl_", "foldMap_", "foldr1", "foldl1", "foldMap", "fold", "null", "length", "elem", "notElem", "maximum", "minimum", "maximumBy", "minimumBy", "sum", "product", "and_", "or_", "any", "all", "concat", "concatMap", "find", "traverse_", "for_", "mapM_", "forM_", "sequenceA_", "sequence_", "asum", "msum", "foldrM", "foldlM", "Traversable", "traverse", "sequenceA", "mapM", "sequence", "forM", "mapAccumL", "mapAccumR"]  #405 (line in Coconut source)
