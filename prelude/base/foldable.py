#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf9ad32aa

# Compiled with Coconut version 3.3.1-post_dev14
# This file was compiled from ../../prelude-source/base/foldable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The Foldable and Traversable type classes.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev14', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import liftA2  #8 (line in Coconut source)
from prelude.base.classes import seqAr  #8 (line in Coconut source)
from prelude.base.classes import seqM  #8 (line in Coconut source)
from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import rebuild  #8 (line in Coconut source)
from prelude.base.classes import mappend  #8 (line in Coconut source)
from prelude.base.classes import mempty  #8 (line in Coconut source)
from prelude.base.classes import alt  #8 (line in Coconut source)
from prelude.base.classes import empty  #8 (line in Coconut source)
from prelude.base.types import Ordering  #21 (line in Coconut source)
from prelude.base.types import gt  #21 (line in Coconut source)
from prelude.base.types import Maybe  #21 (line in Coconut source)
from prelude.base.types import Just  #21 (line in Coconut source)
from prelude.base.types import nothing  #21 (line in Coconut source)


# Python built-ins, before we shadow them
_builtin_sum: T.Any = sum  #31 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #31 (line in Coconut source)
_builtin_any: T.Any = any  #32 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #32 (line in Coconut source)
_builtin_all: T.Any = all  #33 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #33 (line in Coconut source)
_builtin_max: T.Any = max  #34 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #34 (line in Coconut source)
_builtin_min: T.Any = min  #35 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #35 (line in Coconut source)


# Foldable:

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #40 (line in Coconut source)
if TYPE_CHECKING:  #40 (line in Coconut source)
    Foldable: _coconut.typing.TypeAlias = '_coconut.typing.Iterable[_coconut_typevar_A_0]'  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    Foldable = _coconut_type_alias('Foldable', '_coconut.typing.Iterable[_coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #40 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #43 (line in Coconut source)

@_coconut_tco  #43 (line in Coconut source)
def toList(xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> _coconut.typing.Iterable[_coconut_typevar_A_1]:  #43 (line in Coconut source)
    """
    toList :: Foldable t => t a -> [a]
    -- toList is overridden by the __toList__ method; by default, it iterates,
    --  except for mappings, which are folded over their values (as with
    --  Haskell's Data.Map); the result may be lazy (see toList_ for a list)
    """  #49 (line in Coconut source)
    if (hasattr)(xs, "__toList__"):  # type: ignore  #50 (line in Coconut source)
        return _coconut_tail_call_of(xs.__toList__)()  # type: ignore  #50 (line in Coconut source)
    if (isinstance)(xs, _Mapping):  # type: ignore  #50 (line in Coconut source)
        return _coconut_tail_call_of(xs.values)()  # type: ignore  #50 (line in Coconut source)
    return xs  # type: ignore  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #43 (line in Coconut source)


def _list(xs: T.Any) -> list:  #57 (line in Coconut source)
    return (list)(toList(xs))  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_list)  #57 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #61 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #61 (line in Coconut source)

@_coconut_tco  #61 (line in Coconut source)
def foldr(func: _coconut.typing.Callable[[_coconut_typevar_A_2, _coconut_typevar_B_0], _coconut_typevar_B_0], init: _coconut_typevar_B_0, xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> _coconut_typevar_B_0:  #61 (line in Coconut source)
    """
    foldr :: Foldable t => (a -> b -> b) -> b -> t a -> b
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(reduce, {0: lambda acc, x: func(x, acc), 2: init}, 3, ())))(reversed(_list(xs)))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr)  #61 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #68 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #68 (line in Coconut source)

def foldl(func: _coconut.typing.Callable[[_coconut_typevar_B_1, _coconut_typevar_A_3], _coconut_typevar_B_1], init: _coconut_typevar_B_1, xs: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> _coconut_typevar_B_1:  #68 (line in Coconut source)
    """
    foldl :: Foldable t => (b -> a -> b) -> b -> t a -> b
    """  #71 (line in Coconut source)
    return reduce(func, toList(xs), init)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl)  #68 (line in Coconut source)


foldl_ = foldl  #75 (line in Coconut source)
foldr_ = foldr  #76 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #79 (line in Coconut source)

def foldr1(func: _coconut.typing.Callable[[_coconut_typevar_A_4, _coconut_typevar_A_4], _coconut_typevar_A_4], xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> _coconut_typevar_A_4:  #79 (line in Coconut source)
    """
    foldr1 :: Foldable t => (a -> a -> a) -> t a -> a
    """  #82 (line in Coconut source)
    return (reduce)(lambda acc, x: func(x, acc), reversed(_list(xs)))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr1)  #79 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #86 (line in Coconut source)

def foldl1(func: _coconut.typing.Callable[[_coconut_typevar_A_5, _coconut_typevar_A_5], _coconut_typevar_A_5], xs: _coconut.typing.Iterable[_coconut_typevar_A_5]) -> _coconut_typevar_A_5:  #86 (line in Coconut source)
    """
    foldl1 :: Foldable t => (a -> a -> a) -> t a -> a
    """  #89 (line in Coconut source)
    return reduce(func, toList(xs))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl1)  #86 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #93 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def foldMap(func: _coconut.typing.Callable[[_coconut_typevar_A_6], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_6]) -> T.Any:  #93 (line in Coconut source)
    """
    foldMap :: (Foldable t, Monoid m) => (a -> m) -> t a -> m
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(lambda x, acc: mappend(func(x), acc), mempty, xs)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMap)  #93 (line in Coconut source)


foldMap_ = foldMap  # foldMap' (evaluation is already strict)  #100 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def fold(xs: T.Any) -> T.Any:  #103 (line in Coconut source)
    """
    import Data.Foldable
    fold :: (Foldable t, Monoid m) => t m -> m
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(foldMap)(ident, xs)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #103 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def null(xs: T.Any) -> bool:  #111 (line in Coconut source)
    """
    null :: Foldable t => t a -> Bool
    """  #114 (line in Coconut source)
    items = toList(xs)  #115 (line in Coconut source)
    if (isinstance)(items, _Sized):  #116 (line in Coconut source)
        return len(items) == 0  #117 (line in Coconut source)
    return _coconut_tail_call_of(((_coconut.operator.is_)))(_sentinel, (_coconut_complex_partial(next, {1: _sentinel}, 2, ()))((iter)(items)))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #111 (line in Coconut source)


_sentinel = object()  #126 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def length(xs: T.Any) -> int:  #129 (line in Coconut source)
    """
    length :: Foldable t => t a -> Int
    """  #132 (line in Coconut source)
    items = toList(xs)  #133 (line in Coconut source)
    if (isinstance)(items, _Sized):  #134 (line in Coconut source)
        return len(items)  #135 (line in Coconut source)
    return _coconut_tail_call_of((_builtin_sum))((map)(const(1), items))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #129 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #143 (line in Coconut source)

def elem(x: _coconut_typevar_A_7, xs: _coconut.typing.Iterable[_coconut_typevar_A_7]) -> bool:  #143 (line in Coconut source)
    """
    elem :: (Foldable t, Eq a) => a -> t a -> Bool
    """  #146 (line in Coconut source)
    return x in toList(xs)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #143 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #150 (line in Coconut source)

def notElem(x: _coconut_typevar_A_8, xs: _coconut.typing.Iterable[_coconut_typevar_A_8]) -> bool:  #150 (line in Coconut source)
    """
    notElem :: (Foldable t, Eq a) => a -> t a -> Bool
    """  #153 (line in Coconut source)
    return x not in toList(xs)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem)  #150 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #157 (line in Coconut source)

@_coconut_tco  #157 (line in Coconut source)
def maximum(xs: _coconut.typing.Iterable[_coconut_typevar_A_9]) -> _coconut_typevar_A_9:  #157 (line in Coconut source)
    """
    maximum :: (Foldable t, Ord a) => t a -> a
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_max)(toList(xs))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum)  #157 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #164 (line in Coconut source)

@_coconut_tco  #164 (line in Coconut source)
def minimum(xs: _coconut.typing.Iterable[_coconut_typevar_A_10]) -> _coconut_typevar_A_10:  #164 (line in Coconut source)
    """
    minimum :: (Foldable t, Ord a) => t a -> a
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_min)(toList(xs))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum)  #164 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #171 (line in Coconut source)

@_coconut_tco  #171 (line in Coconut source)
def maximumBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_11, _coconut_typevar_A_11], Ordering], xs: _coconut.typing.Iterable[_coconut_typevar_A_11]) -> _coconut_typevar_A_11:  #171 (line in Coconut source)
    """
    maximumBy :: Foldable t => (a -> a -> Ordering) -> t a -> a
    -- returns the last of the largest elements, as in Haskell
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(foldl1)(lambda x, y: x if cmp(x, y) == gt else y, xs)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumBy)  #171 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #179 (line in Coconut source)

@_coconut_tco  #179 (line in Coconut source)
def minimumBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_12, _coconut_typevar_A_12], Ordering], xs: _coconut.typing.Iterable[_coconut_typevar_A_12]) -> _coconut_typevar_A_12:  #179 (line in Coconut source)
    """
    minimumBy :: Foldable t => (a -> a -> Ordering) -> t a -> a
    -- returns the first of the smallest elements, as in Haskell
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(foldl1)(lambda x, y: y if cmp(x, y) == gt else x, xs)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumBy)  #179 (line in Coconut source)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #187 (line in Coconut source)

@_coconut_tco  #187 (line in Coconut source)
def sum(xs: _coconut.typing.Iterable[_coconut_typevar_N_0]) -> _coconut_typevar_N_0:  #187 (line in Coconut source)
    """
    sum :: (Foldable t, Num a) => t a -> a
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_sum)(toList(xs))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sum)  #187 (line in Coconut source)


_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #194 (line in Coconut source)

def product(xs: _coconut.typing.Iterable[_coconut_typevar_N_1]) -> _coconut_typevar_N_1:  #194 (line in Coconut source)
    """
    product :: (Foldable t, Num a) => t a -> a
    """  #197 (line in Coconut source)
    return reduce((_coconut.operator.mul), toList(xs), 1)  # type: ignore  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(product)  #194 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def and_(xs: _coconut.typing.Iterable[bool]) -> bool:  #201 (line in Coconut source)
    """
    and_ :: Foldable t => t Bool -> Bool
    and_ = and
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_all)(toList(xs))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(and_)  #201 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def or_(xs: _coconut.typing.Iterable[bool]) -> bool:  #209 (line in Coconut source)
    """
    or_ :: Foldable t => t Bool -> Bool
    or_ = or
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_any)(toList(xs))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(or_)  #209 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #217 (line in Coconut source)

@_coconut_tco  #217 (line in Coconut source)
def any(pred: _coconut.typing.Callable[[_coconut_typevar_A_13], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_13]) -> bool:  #217 (line in Coconut source)
    """
    any :: Foldable t => (a -> Bool) -> t a -> Bool
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of((_builtin_any))((map)(pred, toList(xs)))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #217 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #228 (line in Coconut source)

@_coconut_tco  #228 (line in Coconut source)
def all(pred: _coconut.typing.Callable[[_coconut_typevar_A_14], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_14]) -> bool:  #228 (line in Coconut source)
    """
    all :: Foldable t => (a -> Bool) -> t a -> Bool
    """  #231 (line in Coconut source)
    return _coconut_tail_call_of((_builtin_all))((map)(pred, toList(xs)))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #228 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #239 (line in Coconut source)

def concat(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_15]]) -> _coconut.typing.Iterable[_coconut_typevar_A_15]:  #239 (line in Coconut source)
    """
    concat :: Foldable t => t [a] -> [a]
    -- the result is a lazy iterator
    """  #243 (line in Coconut source)
    return ((flatten)((map)(toList, toList(xss))))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concat)  #239 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #251 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #251 (line in Coconut source)

def concatMap(func: _coconut.typing.Callable[[_coconut_typevar_A_16], _coconut.typing.Iterable[_coconut_typevar_B_2]], xs: _coconut.typing.Iterable[_coconut_typevar_A_16]) -> _coconut.typing.Iterable[_coconut_typevar_B_2]:  #251 (line in Coconut source)
    """
    concatMap :: Foldable t => (a -> [b]) -> t a -> [b]
    -- the result is a lazy iterator
    """  #255 (line in Coconut source)
    return ((flatten)((map)(_coconut_base_compose(func, (toList, 0, False)), toList(xs))))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatMap)  #251 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #263 (line in Coconut source)

@_coconut_tco  #263 (line in Coconut source)
def find(pred: _coconut.typing.Callable[[_coconut_typevar_A_17], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_17]) -> Maybe[_coconut_typevar_A_17]:  #263 (line in Coconut source)
    """
    import Data.Foldable
    find :: Foldable t => (a -> Bool) -> t a -> Maybe a
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(next, {1: nothing}, 2, ())))((map)(Just, (filter)(pred, toList(xs))))  # type: ignore  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #263 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def traverse_(func: T.Any, xs: T.Any) -> T.Any:  #271 (line in Coconut source)
    """
    traverse_ :: (Foldable t, Applicative f) => (a -> f b) -> t a -> f ()
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(lambda x, acc: seqAr(func(x), acc), pure(()), xs)  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverse_)  #271 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def for_(xs: T.Any, func: T.Any) -> T.Any:  #278 (line in Coconut source)
    """
    import Data.Foldable
    for_ :: (Foldable t, Applicative f) => t a -> (a -> f b) -> f ()
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of(traverse_)(func, xs)  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(for_)  #278 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def mapM_(func: T.Any, xs: T.Any) -> T.Any:  #286 (line in Coconut source)
    """
    mapM_ :: (Foldable t, Monad m) => (a -> m b) -> t a -> m ()
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(lambda x, acc: (seqM)(func(x), acc), pure(()), xs)  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM_)  #286 (line in Coconut source)


@_coconut_tco  #293 (line in Coconut source)
def forM_(xs: T.Any, func: T.Any) -> T.Any:  #293 (line in Coconut source)
    """
    import Control.Monad
    forM_ :: (Foldable t, Monad m) => t a -> (a -> m b) -> m ()
    """  #297 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(func, xs)  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forM_)  #293 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def sequenceA_(xs: T.Any) -> T.Any:  #301 (line in Coconut source)
    """
    sequenceA_ :: (Foldable t, Applicative f) => t (f a) -> f ()
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(traverse_)(ident, xs)  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequenceA_)  #301 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def sequence_(xs: T.Any) -> T.Any:  #308 (line in Coconut source)
    """
    sequence_ :: (Foldable t, Monad m) => t (m a) -> m ()
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(ident, xs)  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequence_)  #308 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def asum(xs: T.Any) -> T.Any:  #315 (line in Coconut source)
    """
    import Data.Foldable
    asum :: (Foldable t, Alternative f) => t (f a) -> f a
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(alt, empty, xs)  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asum)  #315 (line in Coconut source)


msum = asum  #323 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #326 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #326 (line in Coconut source)

@_coconut_tco  #326 (line in Coconut source)
def foldrM(func: _coconut.typing.Callable[[_coconut_typevar_A_18, _coconut_typevar_B_3], T.Any], init: _coconut_typevar_B_3, xs: _coconut.typing.Iterable[_coconut_typevar_A_18]) -> T.Any:  #326 (line in Coconut source)
    """
    import Data.Foldable
    foldrM :: (Foldable t, Monad m) => (a -> b -> m b) -> b -> t a -> m b
    """  #330 (line in Coconut source)
    return _coconut_tail_call_of(foldl(lambda k, x: (lambda acc: (bind)(func(x, acc), k)), (lambda acc: pure(acc)), xs))(init)  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrM)  #326 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #334 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #334 (line in Coconut source)

@_coconut_tco  #334 (line in Coconut source)
def foldlM(func: _coconut.typing.Callable[[_coconut_typevar_B_4, _coconut_typevar_A_19], T.Any], init: _coconut_typevar_B_4, xs: _coconut.typing.Iterable[_coconut_typevar_A_19]) -> T.Any:  #334 (line in Coconut source)
    """
    import Data.Foldable
    foldlM :: (Foldable t, Monad m) => (b -> a -> m b) -> b -> t a -> m b
    """  #338 (line in Coconut source)
    return _coconut_tail_call_of(foldr(lambda x, k: (lambda acc: (bind)(func(acc, x), k)), (lambda acc: pure(acc)), xs))(init)  #339 (line in Coconut source)


# Traversable:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlM)  #334 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #344 (line in Coconut source)
if TYPE_CHECKING:  #344 (line in Coconut source)
    Traversable: _coconut.typing.TypeAlias = '_coconut.typing.Iterable[_coconut_typevar_A_20]'  #344 (line in Coconut source)
else:  #344 (line in Coconut source)
    Traversable = _coconut_type_alias('Traversable', '_coconut.typing.Iterable[_coconut_typevar_A_20]', _coconut.globals(), None, None, (_coconut_typevar_A_20,))  #344 (line in Coconut source)



def _snoc(xs: T.Tuple[T.Any, ...], x: T.Any) -> T.Tuple[T.Any, ...]:  #347 (line in Coconut source)
    return xs + (x,)  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_snoc)  #347 (line in Coconut source)


if TYPE_CHECKING:  #351 (line in Coconut source)
    @_coconut_tco  #351 (line in Coconut source)
    def traverse(func: T.Any, xs: T.Any) -> T.Any:  #351 (line in Coconut source)
        """
    traverse :: (Traversable t, Applicative f) => (a -> f b) -> t a -> f (t b)
    -- traverse is overridden by the __traverse__ method; by default, it
    --  traverses sequences (and the values of mappings), rebuilding the
    --  same type of container
    """  #351 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #351 (line in Coconut source)
else:  #351 (line in Coconut source)
    @_coconut_tco  #351 (line in Coconut source)
    @_coconut_mark_as_match  #357 (line in Coconut source)
    def traverse(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #351 (line in Coconut source)
        """
    traverse :: (Traversable t, Applicative f) => (a -> f b) -> t a -> f (t b)
    -- traverse is overridden by the __traverse__ method; by default, it
    --  traverses sequences (and the values of mappings), rebuilding the
    --  same type of container
    """  #351 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #351 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #351 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #351 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #351 (line in Coconut source)
        if TYPE_CHECKING:  #351 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #351 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #351 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #351 (line in Coconut source)
        if not _coconut_match_check_0:  #359 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #359 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #359 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #359 (line in Coconut source)
            if TYPE_CHECKING:  #359 (line in Coconut source)
                func = _coconut_sentinel  #359 (line in Coconut source)
                xs = _coconut_sentinel  #359 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #359 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #359 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #359 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_0  #359 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_1  #359 (line in Coconut source)
                if not _coconut_match_kwargs:  #359 (line in Coconut source)
                    _coconut_match_check_0 = True  #359 (line in Coconut source)
            if _coconut_match_check_0:  #359 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #359 (line in Coconut source)
                    func = _coconut_match_set_name_func  #359 (line in Coconut source)
                if _coconut_match_set_name_xs is not _coconut_sentinel:  #359 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #359 (line in Coconut source)
            if _coconut_match_check_0 and not ((hasattr)(xs, "__traverse__")):  #359 (line in Coconut source)
                _coconut_match_check_0 = False  #359 (line in Coconut source)

            if _coconut_match_check_0:  #359 (line in Coconut source)

                    if TYPE_CHECKING:  #359 (line in Coconut source)
                        assert (hasattr)(xs, "__traverse__")  #359 (line in Coconut source)
                    return _coconut_tail_call_of(xs.__traverse__)(func)  #359 (line in Coconut source)

        if not _coconut_match_check_0:  #360 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #360 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #360 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #360 (line in Coconut source)
            if TYPE_CHECKING:  #360 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #360 (line in Coconut source)
                func = _coconut_sentinel  #360 (line in Coconut source)
                xs = _coconut_sentinel  #360 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #360 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #360 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #360 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, _Mapping):  #360 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_2  #360 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_3  #360 (line in Coconut source)
                    if not _coconut_match_kwargs:  #360 (line in Coconut source)
                        _coconut_match_check_0 = True  #360 (line in Coconut source)
            if _coconut_match_check_0:  #360 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #360 (line in Coconut source)
                    func = _coconut_match_set_name_func  #360 (line in Coconut source)
                if _coconut_match_set_name_xs is not _coconut_sentinel:  #360 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #360 (line in Coconut source)

            if _coconut_match_check_0:  #360 (line in Coconut source)

                    keys = (tuple)(xs.keys())  #361 (line in Coconut source)
                    return (fmap)(lambda vals: rebuild(xs, zip(keys, vals)), traverse(func, (tuple)(xs.values())))  #362 (line in Coconut source)

        if not _coconut_match_check_0:  #363 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #363 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #363 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #363 (line in Coconut source)
            if TYPE_CHECKING:  #363 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #363 (line in Coconut source)
                func = _coconut_sentinel  #363 (line in Coconut source)
                xs = _coconut_sentinel  #363 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #363 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #363 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #363 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_4  #363 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_5  #363 (line in Coconut source)
                if not _coconut_match_kwargs:  #363 (line in Coconut source)
                    _coconut_match_check_0 = True  #363 (line in Coconut source)
            if _coconut_match_check_0:  #363 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #363 (line in Coconut source)
                    func = _coconut_match_set_name_func  #363 (line in Coconut source)
                if _coconut_match_set_name_xs is not _coconut_sentinel:  #363 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #363 (line in Coconut source)

            if _coconut_match_check_0:  #363 (line in Coconut source)

                    return (fmap)(_coconut_partial(rebuild, xs), reduce(lambda acc, x: liftA2(_snoc, acc, func(x)), toList(xs), pure(())))  #364 (line in Coconut source)



        if _coconut_match_check_0 is False:  #351 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def traverse:', _coconut_match_args)  #351 (line in Coconut source)




@_coconut_tco  #367 (line in Coconut source)
def sequenceA(xs: T.Any) -> T.Any:  #367 (line in Coconut source)
    """
    sequenceA :: (Traversable t, Applicative f) => t (f a) -> f (t a)
    """  #370 (line in Coconut source)
    return _coconut_tail_call_of(traverse)(ident, xs)  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequenceA)  #367 (line in Coconut source)


mapM = traverse  #374 (line in Coconut source)
sequence = sequenceA  #375 (line in Coconut source)


@_coconut_tco  #378 (line in Coconut source)
def forM(xs: T.Any, func: T.Any) -> T.Any:  #378 (line in Coconut source)
    """
    import Control.Monad
    forM :: (Traversable t, Monad m) => t a -> (a -> m b) -> m (t b)
    """  #382 (line in Coconut source)
    return _coconut_tail_call_of(traverse)(func, xs)  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forM)  #378 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #386 (line in Coconut source)
_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #386 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #386 (line in Coconut source)

def mapAccumL(func: _coconut.typing.Callable[[_coconut_typevar_S_0, _coconut_typevar_A_21], (_coconut.typing.Tuple[_coconut_typevar_S_0, _coconut_typevar_B_5])], init: _coconut_typevar_S_0, xs: _coconut.typing.Iterable[_coconut_typevar_A_21]) -> (_coconut.typing.Tuple[_coconut_typevar_S_0, _coconut.typing.Sequence[_coconut_typevar_B_5]]):  #386 (line in Coconut source)
    """
    import Data.Traversable
    mapAccumL :: Traversable t => (s -> a -> (s, b)) -> s -> t a -> (s, t b)
    """  #390 (line in Coconut source)
    steps: T.List[T.Any] = (list)(scan(lambda acc_y, x: func(acc_y[0], x), toList(xs), (init, None)))  #391 (line in Coconut source)
    return (steps[-1][0], (list)((map)(_coconut.operator.itemgetter((1)), steps[1:])))  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumL)  #386 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #395 (line in Coconut source)
_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #395 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #395 (line in Coconut source)

def mapAccumR(func: _coconut.typing.Callable[[_coconut_typevar_S_1, _coconut_typevar_A_22], (_coconut.typing.Tuple[_coconut_typevar_S_1, _coconut_typevar_B_6])], init: _coconut_typevar_S_1, xs: _coconut.typing.Iterable[_coconut_typevar_A_22]) -> (_coconut.typing.Tuple[_coconut_typevar_S_1, _coconut.typing.Sequence[_coconut_typevar_B_6]]):  #395 (line in Coconut source)
    """
    import Data.Traversable
    mapAccumR :: Traversable t => (s -> a -> (s, b)) -> s -> t a -> (s, t b)
    """  #399 (line in Coconut source)
    _coconut_where_acc_0, _coconut_where_ys_0 = mapAccumL(func, init, reversed(_list(xs)))  #401 (line in Coconut source)


    return (_coconut_where_acc_0, _coconut_where_ys_0[::-1])  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumR)  #395 (line in Coconut source)


__all__ = ["Foldable", "toList", "foldr", "foldl", "foldr_", "foldl_", "foldMap_", "foldr1", "foldl1", "foldMap", "fold", "null", "length", "elem", "notElem", "maximum", "minimum", "maximumBy", "minimumBy", "sum", "product", "and_", "or_", "any", "all", "concat", "concatMap", "find", "traverse_", "for_", "mapM_", "forM_", "sequenceA_", "sequence_", "asum", "msum", "foldrM", "foldlM", "Traversable", "traverse", "sequenceA", "mapM", "sequence", "forM", "mapAccumL", "mapAccumR"]  #404 (line in Coconut source)
