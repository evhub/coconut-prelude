#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1174df42

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../prelude-source/base/foldable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The Foldable and Traversable type classes.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #6 (line in Coconut source)
from collections.abc import Sequence as _Sequence  #6 (line in Coconut source)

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
from prelude.util import with_arity  #22 (line in Coconut source)
from prelude.base.types import Ordering  #23 (line in Coconut source)
from prelude.base.types import gt  #23 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import nothing  #23 (line in Coconut source)
from prelude.base.types import _require_some  #23 (line in Coconut source)


# Python built-ins, before we shadow them
_builtin_sum: T.Any = sum  #34 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #34 (line in Coconut source)
_builtin_any: T.Any = any  #35 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #35 (line in Coconut source)
_builtin_all: T.Any = all  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)
_builtin_max: T.Any = max  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)
_builtin_min: T.Any = min  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)


# Foldable:

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #43 (line in Coconut source)
if TYPE_CHECKING:  #43 (line in Coconut source)
    Foldable = _coconut.TypeAliasType("Foldable", '_coconut.typing.Iterable[_coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    Foldable = _coconut_type_alias('Foldable', '_coconut.typing.Iterable[_coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #43 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #46 (line in Coconut source)

@_coconut_tco  #46 (line in Coconut source)
def toList(xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> _coconut.typing.Iterable[_coconut_typevar_A_1]:  #46 (line in Coconut source)
    """
    toList :: Foldable t => t a -> [a]
    -- toList is overridden by the __toList__ method; by default, it iterates,
    --  except for mappings, which are folded over their values (as with
    --  Haskell's Data.Map); the result may be lazy (see toList_ for a list)
    """  #52 (line in Coconut source)
    if (defines)(xs, "__toList__"):  # type: ignore  #53 (line in Coconut source)
        return _coconut_tail_call_of(method(xs, "__toList__"))()  # type: ignore  #53 (line in Coconut source)
    if (isinstance)(xs, _Mapping):  # type: ignore  #53 (line in Coconut source)
        return _coconut_tail_call_of(xs.values)()  # type: ignore  #53 (line in Coconut source)
    return xs  # type: ignore  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #46 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #60 (line in Coconut source)

def toList_(xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> T.List[_coconut_typevar_A_2]:  #60 (line in Coconut source)
    """
    toList, but always a Python list
    """  #63 (line in Coconut source)
    return (list)(toList(xs))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList_)  #60 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #67 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #67 (line in Coconut source)

def foldr(func: _coconut.typing.Callable[[_coconut_typevar_A_3, _coconut_typevar_B_0], _coconut_typevar_B_0], init: _coconut_typevar_B_0, xs: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> _coconut_typevar_B_0:  #67 (line in Coconut source)
    """
    foldr :: Foldable t => (a -> b -> b) -> b -> t a -> b
    """  #70 (line in Coconut source)
    return (reduce)(lambda acc, x: func(x, acc), reversed(toList_(xs)), init)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr)  #67 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #74 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #74 (line in Coconut source)

def foldl(func: _coconut.typing.Callable[[_coconut_typevar_B_1, _coconut_typevar_A_4], _coconut_typevar_B_1], init: _coconut_typevar_B_1, xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> _coconut_typevar_B_1:  #74 (line in Coconut source)
    """
    foldl :: Foldable t => (b -> a -> b) -> b -> t a -> b
    """  #77 (line in Coconut source)
    return reduce(func, toList(xs), init)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl)  #74 (line in Coconut source)


foldl_ = foldl  #81 (line in Coconut source)
foldr_ = foldr  #82 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #85 (line in Coconut source)

@_coconut_tco  #85 (line in Coconut source)
def foldr1(func: _coconut.typing.Callable[[_coconut_typevar_A_5, _coconut_typevar_A_5], _coconut_typevar_A_5], xs: _coconut.typing.Iterable[_coconut_typevar_A_5]) -> _coconut_typevar_A_5:  #85 (line in Coconut source)
    """
    foldr1 :: Foldable t => (a -> a -> a) -> t a -> a
    """  #88 (line in Coconut source)
    _coconut_where_items_0 = toList_(xs)  #90 (line in Coconut source)


    if _coconut_where_items_0:  #89 (line in Coconut source)
        return (reduce)(lambda acc, x: func(x, acc), reversed(_coconut_where_items_0))  #89 (line in Coconut source)
    return _coconut_tail_call_of(_require_some)("foldr1")  #89 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr1)  #85 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #93 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def foldl1(func: _coconut.typing.Callable[[_coconut_typevar_A_6, _coconut_typevar_A_6], _coconut_typevar_A_6], xs: _coconut.typing.Iterable[_coconut_typevar_A_6]) -> _coconut_typevar_A_6:  #93 (line in Coconut source)
    """
    foldl1 :: Foldable t => (a -> a -> a) -> t a -> a
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(_reduce1)("foldl1", func, xs)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl1)  #93 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def _reduce1(name: str, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #100 (line in Coconut source)
    items = iter(toList(xs))  #101 (line in Coconut source)
    first = next(items, _sentinel)  #102 (line in Coconut source)
    if first is _sentinel:  #103 (line in Coconut source)
        return _coconut_tail_call_of(_require_some)(name, "structure" if name != "foldl1" else "list")  #103 (line in Coconut source)
    return reduce(  #103 (line in Coconut source)
        func, items, first)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reduce1)  #100 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #108 (line in Coconut source)

@_coconut_tco  #108 (line in Coconut source)
def foldMap(func: _coconut.typing.Callable[[_coconut_typevar_A_7], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_7]) -> T.Any:  #108 (line in Coconut source)
    """
    foldMap :: (Foldable t, Monoid m) => (a -> m) -> t a -> m
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(lambda x, acc: mappend(func(x), acc), mempty, xs)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMap)  #108 (line in Coconut source)


foldMap_ = foldMap  # foldMap' (evaluation is already strict)  #115 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def fold(xs: T.Any) -> T.Any:  #118 (line in Coconut source)
    """
    import Data.Foldable
    fold :: (Foldable t, Monoid m) => t m -> m
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(foldMap)(ident, xs)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #118 (line in Coconut source)


def null(xs: T.Any) -> bool:  #126 (line in Coconut source)
    """
    null :: Foldable t => t a -> Bool
    """  #129 (line in Coconut source)
    _coconut_where_items_1 = toList(xs)  #131 (line in Coconut source)
    _coconut_where_known_0 = known_length(_coconut_where_items_1)  #132 (line in Coconut source)


    return next(iter(_coconut_where_items_1), _sentinel) is _sentinel if _coconut_where_known_0 is None else _coconut_where_known_0 == 0  #130 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #126 (line in Coconut source)


_sentinel = sentinel("_sentinel")  #135 (line in Coconut source)


def known_length(xs: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Optional[int]:  #138 (line in Coconut source)
    """
    How long xs is, if it can say so without being iterated over. (Coconut's
    lazy types always have a __len__, which raises a TypeError if what
    they're made from doesn't have one, so isinstance(xs, Sized) doesn't tell.)
    """  #143 (line in Coconut source)
    try:  #144 (line in Coconut source)
        return len(xs)  # type: ignore  #145 (line in Coconut source)
    except TypeError:  #146 (line in Coconut source)
        return None  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(known_length)  #138 (line in Coconut source)


def is_finite(xs: _coconut.typing.Iterable[T.Any]) -> bool:  #150 (line in Coconut source)
    """Whether xs is known to end, since it has a length."""  #151 (line in Coconut source)
    return known_length(xs) is not None  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_finite)  #150 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def length(xs: T.Any) -> int:  #155 (line in Coconut source)
    """
    length :: Foldable t => t a -> Int
    """  #158 (line in Coconut source)
    _coconut_where_items_2 = toList(xs)  #160 (line in Coconut source)
    _coconut_where_known_1 = known_length(_coconut_where_items_2)  #161 (line in Coconut source)


    if _coconut_where_known_1 is None:  #159 (line in Coconut source)
        return _coconut_tail_call_of(_builtin_sum)((1 for _ in _coconut_where_items_2))  #159 (line in Coconut source)
    return _coconut_where_known_1  #159 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #155 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #164 (line in Coconut source)

def elem(x: _coconut_typevar_A_8, xs: _coconut.typing.Iterable[_coconut_typevar_A_8]) -> bool:  #164 (line in Coconut source)
    """
    elem :: (Foldable t, Eq a) => a -> t a -> Bool
    """  #167 (line in Coconut source)
    return x in toList(xs)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #164 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #171 (line in Coconut source)

def notElem(x: _coconut_typevar_A_9, xs: _coconut.typing.Iterable[_coconut_typevar_A_9]) -> bool:  #171 (line in Coconut source)
    """
    notElem :: (Foldable t, Eq a) => a -> t a -> Bool
    """  #174 (line in Coconut source)
    return x not in toList(xs)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem)  #171 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #178 (line in Coconut source)

@_coconut_tco  #178 (line in Coconut source)
def maximum(xs: _coconut.typing.Iterable[_coconut_typevar_A_10]) -> _coconut_typevar_A_10:  #178 (line in Coconut source)
    """
    maximum :: (Foldable t, Ord a) => t a -> a
    """  #181 (line in Coconut source)
    found = _builtin_max(toList(xs), default=_sentinel)  #182 (line in Coconut source)
    if found is _sentinel:  #183 (line in Coconut source)
        return _coconut_tail_call_of(_require_some)("maximum")  #183 (line in Coconut source)
    return found  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum)  #178 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #186 (line in Coconut source)

@_coconut_tco  #186 (line in Coconut source)
def minimum(xs: _coconut.typing.Iterable[_coconut_typevar_A_11]) -> _coconut_typevar_A_11:  #186 (line in Coconut source)
    """
    minimum :: (Foldable t, Ord a) => t a -> a
    """  #189 (line in Coconut source)
    found = _builtin_min(toList(xs), default=_sentinel)  #190 (line in Coconut source)
    if found is _sentinel:  #191 (line in Coconut source)
        return _coconut_tail_call_of(_require_some)("minimum")  #191 (line in Coconut source)
    return found  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum)  #186 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #194 (line in Coconut source)

@_coconut_tco  #194 (line in Coconut source)
def maximumBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_12, _coconut_typevar_A_12], Ordering], xs: _coconut.typing.Iterable[_coconut_typevar_A_12]) -> _coconut_typevar_A_12:  #194 (line in Coconut source)
    """
    maximumBy :: Foldable t => (a -> a -> Ordering) -> t a -> a
    -- returns the last of the largest elements, as in Haskell
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(_reduce1)("maximumBy", lambda x, y: x if cmp(x, y) == gt else y, xs)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumBy)  #194 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #202 (line in Coconut source)

@_coconut_tco  #202 (line in Coconut source)
def minimumBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_13, _coconut_typevar_A_13], Ordering], xs: _coconut.typing.Iterable[_coconut_typevar_A_13]) -> _coconut_typevar_A_13:  #202 (line in Coconut source)
    """
    minimumBy :: Foldable t => (a -> a -> Ordering) -> t a -> a
    -- returns the first of the smallest elements, as in Haskell
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(_reduce1)("minimumBy", lambda x, y: y if cmp(x, y) == gt else x, xs)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumBy)  #202 (line in Coconut source)


if TYPE_CHECKING:  #210 (line in Coconut source)
    _coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #210 (line in Coconut source)
    @_coconut.typing.overload  #210 (line in Coconut source)
    @with_arity(1)  #210 (line in Coconut source)
    @_coconut_tco  #210 (line in Coconut source)
    def sum(xs: _coconut.typing.Iterable[_coconut_typevar_N_0]) -> _coconut_typevar_N_0:  #210 (line in Coconut source)
        """
    sum :: (Foldable t, Num a) => t a -> a
    -- (Python's sum(xs, start) works too)
    """  #210 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #210 (line in Coconut source)
    @_coconut.typing.overload  #210 (line in Coconut source)
    @with_arity(1)  #210 (line in Coconut source)
    @_coconut_tco  #210 (line in Coconut source)
    def sum(xs: _coconut.typing.Iterable[T.Any], start: _coconut_typevar_N_0) -> _coconut_typevar_N_0:  #210 (line in Coconut source)
        """
    sum :: (Foldable t, Num a) => t a -> a
    -- (Python's sum(xs, start) works too)
    """  #210 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #210 (line in Coconut source)
    @with_arity(1)  #210 (line in Coconut source)
    @_coconut_tco  #210 (line in Coconut source)
    def sum(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #210 (line in Coconut source)
        """
    sum :: (Foldable t, Num a) => t a -> a
    -- (Python's sum(xs, start) works too)
    """  #210 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #210 (line in Coconut source)
else:  #210 (line in Coconut source)
    @with_arity(1)  #210 (line in Coconut source)
    @_coconut_tco  #211 (line in Coconut source)
    @_coconut_match_params(('0 xs', '0 xs, start'))  #211 (line in Coconut source)
    def sum(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #211 (line in Coconut source)
        """
    sum :: (Foldable t, Num a) => t a -> a
    -- (Python's sum(xs, start) works too)
    """  #211 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #211 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #211 (line in Coconut source)

        if TYPE_CHECKING:  #211 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #211 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #211 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #211 (line in Coconut source)
        if not _coconut_match_check_0:  #218 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #218 (line in Coconut source)
            if TYPE_CHECKING:  #218 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #218 (line in Coconut source)
                xs = _coconut_sentinel  #218 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #218 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #218 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_0  #218 (line in Coconut source)
                if not _coconut_match_kwargs:  #218 (line in Coconut source)
                    _coconut_match_check_0 = True  #218 (line in Coconut source)
            if _coconut_match_check_0:  #218 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #218 (line in Coconut source)

                return _coconut_tail_call_of(_builtin_sum)(toList(xs))  #218 (line in Coconut source)

        if not _coconut_match_check_0:  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #219 (line in Coconut source)
            if TYPE_CHECKING:  #219 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #219 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #219 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #219 (line in Coconut source)
                xs = _coconut_sentinel  #219 (line in Coconut source)
                start = _coconut_sentinel  #219 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("start" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #219 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("start")  #219 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_1  #219 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_2  #219 (line in Coconut source)
                if not _coconut_match_kwargs:  #219 (line in Coconut source)
                    _coconut_match_check_0 = True  #219 (line in Coconut source)
            if _coconut_match_check_0:  #219 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #219 (line in Coconut source)
                start = _coconut_match_set_name_start  #219 (line in Coconut source)

                return _coconut_tail_call_of(_builtin_sum)(toList(xs), start)  #219 (line in Coconut source)



        if _coconut_match_check_0 is False:  #211 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\sum[N]:', _coconut_match_args, _coconut_match_kwargs)  #211 (line in Coconut source)




_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #222 (line in Coconut source)

def product(xs: _coconut.typing.Iterable[_coconut_typevar_N_1]) -> _coconut_typevar_N_1:  #222 (line in Coconut source)
    """
    product :: (Foldable t, Num a) => t a -> a
    """  #225 (line in Coconut source)
    return reduce((_coconut.operator.mul), toList(xs), 1)  # type: ignore  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(product)  #222 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def and_(xs: _coconut.typing.Iterable[bool]) -> bool:  #229 (line in Coconut source)
    """
    and_ :: Foldable t => t Bool -> Bool
    and_ = and
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_all)(toList(xs))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(and_)  #229 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def or_(xs: _coconut.typing.Iterable[bool]) -> bool:  #237 (line in Coconut source)
    """
    or_ :: Foldable t => t Bool -> Bool
    or_ = or
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_any)(toList(xs))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(or_)  #237 (line in Coconut source)


if TYPE_CHECKING:  #245 (line in Coconut source)
    _coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #245 (line in Coconut source)
    @_coconut.typing.overload  #245 (line in Coconut source)
    @with_arity(2)  #245 (line in Coconut source)
    @_coconut_tco  #245 (line in Coconut source)
    def any(pred: _coconut.typing.Callable[[_coconut_typevar_A_14], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_14]) -> bool:  #245 (line in Coconut source)
        """
    any :: Foldable t => (a -> Bool) -> t a -> Bool
    -- (Python's any(xs) works too; it's Haskell's or)
    """  #245 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #245 (line in Coconut source)
    @_coconut.typing.overload  #245 (line in Coconut source)
    @with_arity(2)  #245 (line in Coconut source)
    @_coconut_tco  #245 (line in Coconut source)
    def any(xs: _coconut.typing.Iterable[T.Any]) -> bool:  #245 (line in Coconut source)
        """
    any :: Foldable t => (a -> Bool) -> t a -> Bool
    -- (Python's any(xs) works too; it's Haskell's or)
    """  #245 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #245 (line in Coconut source)
    @with_arity(2)  #245 (line in Coconut source)
    @_coconut_tco  #245 (line in Coconut source)
    def any(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #245 (line in Coconut source)
        """
    any :: Foldable t => (a -> Bool) -> t a -> Bool
    -- (Python's any(xs) works too; it's Haskell's or)
    """  #245 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #245 (line in Coconut source)
else:  #245 (line in Coconut source)
    @with_arity(2)  #245 (line in Coconut source)
    @_coconut_tco  #246 (line in Coconut source)
    @_coconut_match_params(('0 pred, xs', '0 xs'))  #246 (line in Coconut source)
    def any(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #246 (line in Coconut source)
        """
    any :: Foldable t => (a -> Bool) -> t a -> Bool
    -- (Python's any(xs) works too; it's Haskell's or)
    """  #246 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #246 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #246 (line in Coconut source)

        if TYPE_CHECKING:  #246 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #246 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #246 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #246 (line in Coconut source)
        if not _coconut_match_check_1:  #253 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #253 (line in Coconut source)
            if TYPE_CHECKING:  #253 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_sentinel  #253 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #253 (line in Coconut source)
                pred = _coconut_sentinel  #253 (line in Coconut source)
                xs = _coconut_sentinel  #253 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("pred" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #253 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pred")  #253 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #253 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_temp_3  #253 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_4  #253 (line in Coconut source)
                if not _coconut_match_kwargs:  #253 (line in Coconut source)
                    _coconut_match_check_1 = True  #253 (line in Coconut source)
            if _coconut_match_check_1:  #253 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #253 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #253 (line in Coconut source)

                return _coconut_tail_call_of((_builtin_any))(  #256 (line in Coconut source)
                    (map)(pred,  #255 (line in Coconut source)
                    toList(xs)))  #254 (line in Coconut source)

        if not _coconut_match_check_1:  #258 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #258 (line in Coconut source)
            if TYPE_CHECKING:  #258 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #258 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #258 (line in Coconut source)
                xs = _coconut_sentinel  #258 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #258 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #258 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_5  #258 (line in Coconut source)
                if not _coconut_match_kwargs:  #258 (line in Coconut source)
                    _coconut_match_check_1 = True  #258 (line in Coconut source)
            if _coconut_match_check_1:  #258 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #258 (line in Coconut source)

                return _coconut_tail_call_of(_builtin_any)(toList(xs))  #258 (line in Coconut source)



        if _coconut_match_check_1 is False:  #246 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\any[A]:', _coconut_match_args, _coconut_match_kwargs)  #246 (line in Coconut source)




if TYPE_CHECKING:  #261 (line in Coconut source)
    _coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #261 (line in Coconut source)
    @_coconut.typing.overload  #261 (line in Coconut source)
    @with_arity(2)  #261 (line in Coconut source)
    @_coconut_tco  #261 (line in Coconut source)
    def all(pred: _coconut.typing.Callable[[_coconut_typevar_A_15], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_15]) -> bool:  #261 (line in Coconut source)
        """
    all :: Foldable t => (a -> Bool) -> t a -> Bool
    -- (Python's all(xs) works too; it's Haskell's and)
    """  #261 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #261 (line in Coconut source)
    @_coconut.typing.overload  #261 (line in Coconut source)
    @with_arity(2)  #261 (line in Coconut source)
    @_coconut_tco  #261 (line in Coconut source)
    def all(xs: _coconut.typing.Iterable[T.Any]) -> bool:  #261 (line in Coconut source)
        """
    all :: Foldable t => (a -> Bool) -> t a -> Bool
    -- (Python's all(xs) works too; it's Haskell's and)
    """  #261 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #261 (line in Coconut source)
    @with_arity(2)  #261 (line in Coconut source)
    @_coconut_tco  #261 (line in Coconut source)
    def all(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #261 (line in Coconut source)
        """
    all :: Foldable t => (a -> Bool) -> t a -> Bool
    -- (Python's all(xs) works too; it's Haskell's and)
    """  #261 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #261 (line in Coconut source)
else:  #261 (line in Coconut source)
    @with_arity(2)  #261 (line in Coconut source)
    @_coconut_tco  #262 (line in Coconut source)
    @_coconut_match_params(('0 pred, xs', '0 xs'))  #262 (line in Coconut source)
    def all(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #262 (line in Coconut source)
        """
    all :: Foldable t => (a -> Bool) -> t a -> Bool
    -- (Python's all(xs) works too; it's Haskell's and)
    """  #262 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #262 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #262 (line in Coconut source)

        if TYPE_CHECKING:  #262 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #262 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #262 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #262 (line in Coconut source)
        if not _coconut_match_check_2:  #269 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #269 (line in Coconut source)
            if TYPE_CHECKING:  #269 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_sentinel  #269 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #269 (line in Coconut source)
                pred = _coconut_sentinel  #269 (line in Coconut source)
                xs = _coconut_sentinel  #269 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("pred" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #269 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pred")  #269 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #269 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_temp_6  #269 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_7  #269 (line in Coconut source)
                if not _coconut_match_kwargs:  #269 (line in Coconut source)
                    _coconut_match_check_2 = True  #269 (line in Coconut source)
            if _coconut_match_check_2:  #269 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #269 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #269 (line in Coconut source)

                return _coconut_tail_call_of((_builtin_all))(  #272 (line in Coconut source)
                    (map)(pred,  #271 (line in Coconut source)
                    toList(xs)))  #270 (line in Coconut source)

        if not _coconut_match_check_2:  #274 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #274 (line in Coconut source)
            if TYPE_CHECKING:  #274 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #274 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #274 (line in Coconut source)
                xs = _coconut_sentinel  #274 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #274 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #274 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_8  #274 (line in Coconut source)
                if not _coconut_match_kwargs:  #274 (line in Coconut source)
                    _coconut_match_check_2 = True  #274 (line in Coconut source)
            if _coconut_match_check_2:  #274 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #274 (line in Coconut source)

                return _coconut_tail_call_of(_builtin_all)(toList(xs))  #274 (line in Coconut source)



        if _coconut_match_check_2 is False:  #262 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\all[A]:', _coconut_match_args, _coconut_match_kwargs)  #262 (line in Coconut source)




_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #277 (line in Coconut source)

def concat(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_16]]) -> _coconut.typing.Iterable[_coconut_typevar_A_16]:  #277 (line in Coconut source)
    """
    concat :: Foldable t => t [a] -> [a]
    -- the result is a lazy iterator
    """  #281 (line in Coconut source)
    return (  #282 (line in Coconut source)
        (flatten)(  #285 (line in Coconut source)
        (map)(toList,  #284 (line in Coconut source)
        toList(xss))))  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concat)  #277 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #289 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #289 (line in Coconut source)

def concatMap(func: _coconut.typing.Callable[[_coconut_typevar_A_17], _coconut.typing.Iterable[_coconut_typevar_B_2]], xs: _coconut.typing.Iterable[_coconut_typevar_A_17]) -> _coconut.typing.Iterable[_coconut_typevar_B_2]:  #289 (line in Coconut source)
    """
    concatMap :: Foldable t => (a -> [b]) -> t a -> [b]
    -- the result is a lazy iterator
    """  #293 (line in Coconut source)
    return (  #294 (line in Coconut source)
        (flatten)(  #297 (line in Coconut source)
        (map)(_coconut_base_compose(func, (toList, 0, False)),  #296 (line in Coconut source)
        toList(xs))))  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatMap)  #289 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #301 (line in Coconut source)

def find(pred: _coconut.typing.Callable[[_coconut_typevar_A_18], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_18]) -> Maybe[_coconut_typevar_A_18]:  #301 (line in Coconut source)
    """
    import Data.Foldable
    find :: Foldable t => (a -> Bool) -> t a -> Maybe a
    """  #305 (line in Coconut source)
    return (next)((map)(Just, (filter)(pred, toList(xs))), nothing)  # type: ignore  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #301 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def traverse_(func: T.Any, xs: T.Any) -> T.Any:  #309 (line in Coconut source)
    """
    traverse_ :: (Foldable t, Applicative f) => (a -> f b) -> t a -> f ()
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(lambda x, acc: seqAr(func(x), acc), pure(()), xs)  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverse_)  #309 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def for_(xs: T.Any, func: T.Any) -> T.Any:  #316 (line in Coconut source)
    """
    import Data.Foldable
    for_ :: (Foldable t, Applicative f) => t a -> (a -> f b) -> f ()
    """  #320 (line in Coconut source)
    return _coconut_tail_call_of(traverse_)(func, xs)  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(for_)  #316 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def mapM_(func: T.Any, xs: T.Any) -> T.Any:  #324 (line in Coconut source)
    """
    mapM_ :: (Foldable t, Monad m) => (a -> m b) -> t a -> m ()
    """  #327 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(lambda x, acc: (seqM)(func(x), acc), pure(()), xs)  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM_)  #324 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def forM_(xs: T.Any, func: T.Any) -> T.Any:  #331 (line in Coconut source)
    """
    import Control.Monad
    forM_ :: (Foldable t, Monad m) => t a -> (a -> m b) -> m ()
    """  #335 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(func, xs)  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forM_)  #331 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def sequenceA_(xs: T.Any) -> T.Any:  #339 (line in Coconut source)
    """
    sequenceA_ :: (Foldable t, Applicative f) => t (f a) -> f ()
    """  #342 (line in Coconut source)
    return _coconut_tail_call_of(traverse_)(ident, xs)  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequenceA_)  #339 (line in Coconut source)


@_coconut_tco  #346 (line in Coconut source)
def sequence_(xs: T.Any) -> T.Any:  #346 (line in Coconut source)
    """
    sequence_ :: (Foldable t, Monad m) => t (m a) -> m ()
    """  #349 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(ident, xs)  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequence_)  #346 (line in Coconut source)


@_coconut_tco  #353 (line in Coconut source)
def asum(xs: T.Any) -> T.Any:  #353 (line in Coconut source)
    """
    import Data.Foldable
    asum :: (Foldable t, Alternative f) => t (f a) -> f a
    """  #357 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(alt, empty, xs)  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asum)  #353 (line in Coconut source)


msum = asum  #361 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #364 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #364 (line in Coconut source)

@_coconut_tco  #364 (line in Coconut source)
def foldrM(func: _coconut.typing.Callable[[_coconut_typevar_A_19, _coconut_typevar_B_3], T.Any], init: _coconut_typevar_B_3, xs: _coconut.typing.Iterable[_coconut_typevar_A_19]) -> T.Any:  #364 (line in Coconut source)
    """
    import Data.Foldable
    foldrM :: (Foldable t, Monad m) => (a -> b -> m b) -> b -> t a -> m b
    """  #368 (line in Coconut source)
    return _coconut_tail_call_of(foldl(lambda k, x: (lambda acc: (bind)(func(x, acc), k)), (lambda acc: pure(acc)), xs))(init)  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrM)  #364 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #372 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #372 (line in Coconut source)

@_coconut_tco  #372 (line in Coconut source)
def foldlM(func: _coconut.typing.Callable[[_coconut_typevar_B_4, _coconut_typevar_A_20], T.Any], init: _coconut_typevar_B_4, xs: _coconut.typing.Iterable[_coconut_typevar_A_20]) -> T.Any:  #372 (line in Coconut source)
    """
    import Data.Foldable
    foldlM :: (Foldable t, Monad m) => (b -> a -> m b) -> b -> t a -> m b
    """  #376 (line in Coconut source)
    return _coconut_tail_call_of(foldr(lambda x, k: (lambda acc: (bind)(func(acc, x), k)), (lambda acc: pure(acc)), xs))(init)  #377 (line in Coconut source)


# Traversable:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlM)  #372 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #382 (line in Coconut source)
if TYPE_CHECKING:  #382 (line in Coconut source)
    Traversable = _coconut.TypeAliasType("Traversable", '_coconut.typing.Iterable[_coconut_typevar_A_21]', type_params=(_coconut_typevar_A_21,))  # type: _coconut.typing.TypeAlias  #382 (line in Coconut source)
else:  #382 (line in Coconut source)
    Traversable = _coconut_type_alias('Traversable', '_coconut.typing.Iterable[_coconut_typevar_A_21]', _coconut.globals(), None, None, (_coconut_typevar_A_21,))  #382 (line in Coconut source)



def _push(stack: T.Any, x: T.Any) -> T.Any:  #385 (line in Coconut source)
    return (x, stack)  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_push)  #385 (line in Coconut source)


def _pushed(stack: T.Any) -> T.List[T.Any]:  #388 (line in Coconut source)
    """What _push put on a stack, in the order it was pushed."""  #389 (line in Coconut source)
    return list((map)(_coconut.operator.itemgetter((0)), (takewhile)(bool, iterate(_coconut.operator.itemgetter((1)), stack))))[::-1]  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pushed)  #388 (line in Coconut source)


if TYPE_CHECKING:  #393 (line in Coconut source)
    @_coconut_tco  #393 (line in Coconut source)
    def traverse(func: T.Any, xs: T.Any) -> T.Any:  #393 (line in Coconut source)
        """
    traverse :: (Traversable t, Applicative f) => (a -> f b) -> t a -> f (t b)
    -- traverse is overridden by the __traverse__ method; by default, it
    --  traverses sequences (and the values of mappings), rebuilding the
    --  same type of container
    """  #393 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #393 (line in Coconut source)
else:  #393 (line in Coconut source)
    @_coconut_tco  #393 (line in Coconut source)
    @_coconut_match_params('0 func, xs', {"func": 'T.Any', "xs": 'T.Any', "return": 'T.Any'})  #399 (line in Coconut source)
    def traverse(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #393 (line in Coconut source)
        """
    traverse :: (Traversable t, Applicative f) => (a -> f b) -> t a -> f (t b)
    -- traverse is overridden by the __traverse__ method; by default, it
    --  traverses sequences (and the values of mappings), rebuilding the
    --  same type of container
    """  #393 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #393 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #393 (line in Coconut source)

        if TYPE_CHECKING:  #393 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #393 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #393 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #393 (line in Coconut source)
        if not _coconut_match_check_3:  #401 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #401 (line in Coconut source)
            if TYPE_CHECKING:  #401 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #401 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #401 (line in Coconut source)
                func = _coconut_sentinel  #401 (line in Coconut source)
                xs = _coconut_sentinel  #401 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #401 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #401 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #401 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_9  #401 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_10  #401 (line in Coconut source)
                if not _coconut_match_kwargs:  #401 (line in Coconut source)
                    _coconut_match_check_3 = True  #401 (line in Coconut source)
            if _coconut_match_check_3:  #401 (line in Coconut source)
                func = _coconut_match_set_name_func  #401 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #401 (line in Coconut source)
                if (defines)(xs, "__traverse__"):  #401 (line in Coconut source)

                    return _coconut_tail_call_of(method(xs, "__traverse__"))(func)  #401 (line in Coconut source)
                else:  #401 (line in Coconut source)
                    _coconut_match_check_3 = False  #401 (line in Coconut source)

        if not _coconut_match_check_3:  #402 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #402 (line in Coconut source)
            if TYPE_CHECKING:  #402 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #402 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #402 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #402 (line in Coconut source)
                func = _coconut_sentinel  #402 (line in Coconut source)
                xs = _coconut_sentinel  #402 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #402 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #402 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #402 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_11  #402 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_12, _Mapping):  #402 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_12  #402 (line in Coconut source)
                    if not _coconut_match_kwargs:  #402 (line in Coconut source)
                        _coconut_match_check_3 = True  #402 (line in Coconut source)
            if _coconut_match_check_3:  #402 (line in Coconut source)
                func = _coconut_match_set_name_func  #402 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #402 (line in Coconut source)

                keys = (tuple)(xs.keys())  #403 (line in Coconut source)
                return _coconut_tail_call_of((fmap))(lambda vals: rebuild(xs, zip(keys, vals)), traverse(func, (tuple)(xs.values())))  #404 (line in Coconut source)

        if not _coconut_match_check_3:  #405 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #405 (line in Coconut source)
            if TYPE_CHECKING:  #405 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #405 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #405 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #405 (line in Coconut source)
                func = _coconut_sentinel  #405 (line in Coconut source)
                xs = _coconut_sentinel  #405 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #405 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #405 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #405 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_13  #405 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_14  #405 (line in Coconut source)
                if not _coconut_match_kwargs:  #405 (line in Coconut source)
                    _coconut_match_check_3 = True  #405 (line in Coconut source)
            if _coconut_match_check_3:  #405 (line in Coconut source)
                func = _coconut_match_set_name_func  #405 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #405 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(_coconut_base_compose(_pushed, (_coconut_partial(rebuild, xs), 0, False)), reduce(lambda acc, x: liftA2(_push, acc, func(x)), toList(xs), pure(())))  #406 (line in Coconut source)



        if _coconut_match_check_3 is False:  #393 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def traverse:', _coconut_match_args, _coconut_match_kwargs)  #393 (line in Coconut source)




@_coconut_tco  #409 (line in Coconut source)
def sequenceA(xs: T.Any) -> T.Any:  #409 (line in Coconut source)
    """
    sequenceA :: (Traversable t, Applicative f) => t (f a) -> f (t a)
    """  #412 (line in Coconut source)
    return _coconut_tail_call_of(traverse)(ident, xs)  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequenceA)  #409 (line in Coconut source)


mapM = traverse  #416 (line in Coconut source)
sequence = sequenceA  #417 (line in Coconut source)


@_coconut_tco  #420 (line in Coconut source)
def forM(xs: T.Any, func: T.Any) -> T.Any:  #420 (line in Coconut source)
    """
    import Control.Monad
    forM :: (Traversable t, Monad m) => t a -> (a -> m b) -> m (t b)
    """  #424 (line in Coconut source)
    return _coconut_tail_call_of(traverse)(func, xs)  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forM)  #420 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #428 (line in Coconut source)
_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #428 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #428 (line in Coconut source)

def mapAccumL(func: _coconut.typing.Callable[[_coconut_typevar_S_0, _coconut_typevar_A_22], (_coconut.typing.Tuple[_coconut_typevar_S_0, _coconut_typevar_B_5])], init: _coconut_typevar_S_0, xs: _coconut.typing.Iterable[_coconut_typevar_A_22]) -> (_coconut.typing.Tuple[_coconut_typevar_S_0, T.Any]):  #428 (line in Coconut source)
    """
    import Data.Traversable
    mapAccumL :: Traversable t => (s -> a -> (s, b)) -> s -> t a -> (s, t b)
    """  #432 (line in Coconut source)
    _coconut_where_acc_0, _coconut_where_ys_0 = _map_accum(func, init, toList(xs))  #434 (line in Coconut source)


    return (_coconut_where_acc_0, _replaced(xs, _coconut_where_ys_0))  #433 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumL)  #428 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #437 (line in Coconut source)
_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #437 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #437 (line in Coconut source)

def mapAccumR(func: _coconut.typing.Callable[[_coconut_typevar_S_1, _coconut_typevar_A_23], (_coconut.typing.Tuple[_coconut_typevar_S_1, _coconut_typevar_B_6])], init: _coconut_typevar_S_1, xs: _coconut.typing.Iterable[_coconut_typevar_A_23]) -> (_coconut.typing.Tuple[_coconut_typevar_S_1, T.Any]):  #437 (line in Coconut source)
    """
    import Data.Traversable
    mapAccumR :: Traversable t => (s -> a -> (s, b)) -> s -> t a -> (s, t b)
    """  #441 (line in Coconut source)
    _coconut_where_acc_1, _coconut_where_ys_1 = _map_accum(func, init, reversed(toList_(xs)))  #443 (line in Coconut source)


    return (_coconut_where_acc_1, _replaced(xs, _coconut_where_ys_1[::-1]))  #442 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumR)  #437 (line in Coconut source)


def _map_accum(func: T.Any, init: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> (_coconut.typing.Tuple[T.Any, T.List[T.Any]]):  #446 (line in Coconut source)
    steps: T.List[T.Any] = list(scan(lambda acc_y, x: func(acc_y[0], x), xs, (init, None)))  #447 (line in Coconut source)
    return (steps[-1][0], [y for _, y in steps[1:]])  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_accum)  #446 (line in Coconut source)


if TYPE_CHECKING:  #451 (line in Coconut source)
    @_coconut_tco  #451 (line in Coconut source)
    def _replaced(xs: T.Any, ys: T.List[T.Any]) -> T.Any:  #451 (line in Coconut source)
        """xs with its elements replaced by the ones in ys."""  #451 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #451 (line in Coconut source)
else:  #451 (line in Coconut source)
    @_coconut_tco  #451 (line in Coconut source)
    @_coconut_match_params('0 xs, ys', {"xs": 'T.Any', "ys": 'T.List[T.Any]', "return": 'T.Any'})  #452 (line in Coconut source)
    def _replaced(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #451 (line in Coconut source)
        """xs with its elements replaced by the ones in ys."""  #451 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #451 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #451 (line in Coconut source)

        if TYPE_CHECKING:  #451 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #451 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #451 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #451 (line in Coconut source)
        if not _coconut_match_check_4:  #454 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #454 (line in Coconut source)
            if TYPE_CHECKING:  #454 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #454 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #454 (line in Coconut source)
                xs = _coconut_sentinel  #454 (line in Coconut source)
                ys = _coconut_sentinel  #454 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #454 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #454 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #454 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_15  #454 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_16  #454 (line in Coconut source)
                if not _coconut_match_kwargs:  #454 (line in Coconut source)
                    _coconut_match_check_4 = True  #454 (line in Coconut source)
            if _coconut_match_check_4:  #454 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #454 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #454 (line in Coconut source)
                if (defines)(xs, "__traverse__"):  #454 (line in Coconut source)

                    from prelude.Data.Functor.Identity import Identity  #455 (line in Coconut source)
                    from prelude.Data.Functor.Identity import runIdentity  #455 (line in Coconut source)
                    rest = iter(ys)  #456 (line in Coconut source)
                    return _coconut_tail_call_of(runIdentity)(traverse(lambda _: Identity(next(rest)), xs))  #457 (line in Coconut source)
                else:  #454 (line in Coconut source)
                    _coconut_match_check_4 = False  #454 (line in Coconut source)

        if not _coconut_match_check_4:  #458 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #458 (line in Coconut source)
            if TYPE_CHECKING:  #458 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #458 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #458 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #458 (line in Coconut source)
                xs = _coconut_sentinel  #458 (line in Coconut source)
                ys = _coconut_sentinel  #458 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #458 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #458 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #458 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_17, _Mapping):  #458 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_17  #458 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_18  #458 (line in Coconut source)
                    if not _coconut_match_kwargs:  #458 (line in Coconut source)
                        _coconut_match_check_4 = True  #458 (line in Coconut source)
            if _coconut_match_check_4:  #458 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #458 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #458 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(xs, zip(xs.keys(), ys))  #458 (line in Coconut source)

        if not _coconut_match_check_4:  #459 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #459 (line in Coconut source)
            if TYPE_CHECKING:  #459 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #459 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #459 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #459 (line in Coconut source)
                xs = _coconut_sentinel  #459 (line in Coconut source)
                ys = _coconut_sentinel  #459 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #459 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #459 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #459 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_19, _Sequence):  #459 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_19  #459 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_20  #459 (line in Coconut source)
                    if not _coconut_match_kwargs:  #459 (line in Coconut source)
                        _coconut_match_check_4 = True  #459 (line in Coconut source)
            if _coconut_match_check_4:  #459 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #459 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #459 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(xs, ys)  #459 (line in Coconut source)

        if not _coconut_match_check_4:  #460 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #460 (line in Coconut source)
            if TYPE_CHECKING:  #460 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #460 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #460 (line in Coconut source)
                ys = _coconut_sentinel  #460 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #460 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #460 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_21  #460 (line in Coconut source)
                if not _coconut_match_kwargs:  #460 (line in Coconut source)
                    _coconut_match_check_4 = True  #460 (line in Coconut source)
            if _coconut_match_check_4:  #460 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #460 (line in Coconut source)

                return ys  #460 (line in Coconut source)



        if _coconut_match_check_4 is False:  #451 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _replaced:', _coconut_match_args, _coconut_match_kwargs)  #451 (line in Coconut source)




__all__ = [  #463 (line in Coconut source)
    "Foldable",  #464 (line in Coconut source)
    "toList",  #465 (line in Coconut source)
    "toList_",  #466 (line in Coconut source)
    "foldr",  #467 (line in Coconut source)
    "foldl",  #468 (line in Coconut source)
    "foldr_",  #469 (line in Coconut source)
    "foldl_",  #470 (line in Coconut source)
    "foldMap_",  #471 (line in Coconut source)
    "foldr1",  #472 (line in Coconut source)
    "foldl1",  #473 (line in Coconut source)
    "foldMap",  #474 (line in Coconut source)
    "fold",  #475 (line in Coconut source)
    "null",  #476 (line in Coconut source)
    "length",  #477 (line in Coconut source)
    "elem",  #478 (line in Coconut source)
    "notElem",  #479 (line in Coconut source)
    "maximum",  #480 (line in Coconut source)
    "minimum",  #481 (line in Coconut source)
    "maximumBy",  #482 (line in Coconut source)
    "minimumBy",  #483 (line in Coconut source)
    "sum",  #484 (line in Coconut source)
    "product",  #485 (line in Coconut source)
    "and_",  #486 (line in Coconut source)
    "or_",  #487 (line in Coconut source)
    "any",  #488 (line in Coconut source)
    "all",  #489 (line in Coconut source)
    "concat",  #490 (line in Coconut source)
    "concatMap",  #491 (line in Coconut source)
    "find",  #492 (line in Coconut source)
    "traverse_",  #493 (line in Coconut source)
    "for_",  #494 (line in Coconut source)
    "mapM_",  #495 (line in Coconut source)
    "forM_",  #496 (line in Coconut source)
    "sequenceA_",  #497 (line in Coconut source)
    "sequence_",  #498 (line in Coconut source)
    "asum",  #499 (line in Coconut source)
    "msum",  #500 (line in Coconut source)
    "foldrM",  #501 (line in Coconut source)
    "foldlM",  #502 (line in Coconut source)
    "Traversable",  #503 (line in Coconut source)
    "traverse",  #504 (line in Coconut source)
    "sequenceA",  #505 (line in Coconut source)
    "mapM",  #506 (line in Coconut source)
    "sequence",  #507 (line in Coconut source)
    "forM",  #508 (line in Coconut source)
    "mapAccumL",  #509 (line in Coconut source)
    "mapAccumR"]  #510 (line in Coconut source)
