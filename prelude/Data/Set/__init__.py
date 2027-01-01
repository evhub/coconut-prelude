#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2592d22a

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/Set/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Set: finite sets of ordered elements.

Sets are Python frozensets (any Set is accepted as input); operations
return new frozensets, and toList, elems, folds, and show follow
ascending order as in Haskell.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, isinstance, issubclass, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)
import bisect as _bisect  #10 (line in Coconut source)
import itertools as _itertools  #11 (line in Coconut source)

from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.base.types import error  #13 (line in Coconut source)
from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.base.classes import fmap  #14 (line in Coconut source)
from prelude.base.foldable import traverse  #15 (line in Coconut source)
from prelude.base.newtype import Wrapper  #16 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #19 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    Set = _coconut.TypeAliasType("Set", 'T.AbstractSet[_coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    Set = _coconut_type_alias('Set', 'T.AbstractSet[_coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #19 (line in Coconut source)


A = T.TypeVar("A")  #21 (line in Coconut source)
B = T.TypeVar("B")  #22 (line in Coconut source)


def _sorted(s: T.AbstractSet[A]) -> T.List[A]:  # type: ignore  #25 (line in Coconut source)
    return sorted(s)  # type: ignore  #25 (line in Coconut source)


#: empty :: Set a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted)  # type: ignore  #25 (line in Coconut source)


empty: T.FrozenSet[T.Any] = frozenset()  #29 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #29 (line in Coconut source)


def singleton(x: A) -> T.FrozenSet[A]:  #32 (line in Coconut source)
    """
    singleton :: a -> Set a
    """  #35 (line in Coconut source)
    return frozenset((x,))  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #32 (line in Coconut source)


def fromList(xs: _coconut.typing.Iterable[A]) -> T.FrozenSet[A]:  #39 (line in Coconut source)
    """
    fromList :: Ord a => [a] -> Set a
    """  #42 (line in Coconut source)
    return frozenset(xs)  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #39 (line in Coconut source)


fromAscList = fromList  #46 (line in Coconut source)
fromDistinctAscList = fromList  #47 (line in Coconut source)
fromDescList = fromList  #48 (line in Coconut source)
fromDistinctDescList = fromList  #49 (line in Coconut source)


def insert(x: A, s: T.AbstractSet[A]) -> T.FrozenSet[A]:  #52 (line in Coconut source)
    """
    insert :: Ord a => a -> Set a -> Set a
    """  #55 (line in Coconut source)
    return frozenset(s) | {x}  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #52 (line in Coconut source)


def delete(x: A, s: T.AbstractSet[A]) -> T.FrozenSet[A]:  #59 (line in Coconut source)
    """
    delete :: Ord a => a -> Set a -> Set a
    """  #62 (line in Coconut source)
    return frozenset(s) - {x}  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #59 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def pop(x: A, s: T.AbstractSet[A]) -> Maybe[T.FrozenSet[A]]:  #66 (line in Coconut source)
    """
    pop :: Ord a => a -> Set a -> Maybe (Set a)
    -- the set without x, if x is in it
    """  #70 (line in Coconut source)
    if x in s:  #71 (line in Coconut source)
        return _coconut_tail_call_of(Just)(delete(x, s))  #71 (line in Coconut source)
    return nothing  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pop)  #66 (line in Coconut source)


def member(x: A, s: T.AbstractSet[A]) -> bool:  #74 (line in Coconut source)
    """
    member :: Ord a => a -> Set a -> Bool
    """  #77 (line in Coconut source)
    return x in s  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(member)  #74 (line in Coconut source)


def notMember(x: A, s: T.AbstractSet[A]) -> bool:  #81 (line in Coconut source)
    """
    notMember :: Ord a => a -> Set a -> Bool
    """  #84 (line in Coconut source)
    return x not in s  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notMember)  #81 (line in Coconut source)


def size(s: T.AbstractSet[A]) -> int:  #88 (line in Coconut source)
    """
    size :: Set a -> Int
    """  #91 (line in Coconut source)
    return len(s)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #88 (line in Coconut source)


def null(s: T.AbstractSet[A]) -> bool:  #95 (line in Coconut source)
    """
    null :: Set a -> Bool
    """  #98 (line in Coconut source)
    return not s  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #95 (line in Coconut source)


def isSubsetOf(s1: T.AbstractSet[A], s2: T.AbstractSet[A]) -> bool:  #102 (line in Coconut source)
    """
    isSubsetOf :: Ord a => Set a -> Set a -> Bool
    """  #105 (line in Coconut source)
    return s1 <= s2  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubsetOf)  #102 (line in Coconut source)


def isProperSubsetOf(s1: T.AbstractSet[A], s2: T.AbstractSet[A]) -> bool:  #109 (line in Coconut source)
    """
    isProperSubsetOf :: Ord a => Set a -> Set a -> Bool
    """  #112 (line in Coconut source)
    return s1 < s2  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isProperSubsetOf)  #109 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def disjoint(s1: T.AbstractSet[A], s2: T.AbstractSet[A]) -> bool:  #116 (line in Coconut source)
    """
    disjoint :: Ord a => Set a -> Set a -> Bool
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(s1.isdisjoint)(s2)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjoint)  #116 (line in Coconut source)


def union(s1: T.AbstractSet[A], s2: T.AbstractSet[A]) -> T.FrozenSet[A]:  #123 (line in Coconut source)
    """
    union :: Ord a => Set a -> Set a -> Set a
    """  #126 (line in Coconut source)
    return frozenset(s1) | frozenset(s2)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #123 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def unions(ss: _coconut.typing.Iterable[T.AbstractSet[A]]) -> T.FrozenSet[A]:  #130 (line in Coconut source)
    """
    unions :: (Foldable f, Ord a) => f (Set a) -> Set a
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(frozenset().union)(*ss)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unions)  #130 (line in Coconut source)


def difference(s1: T.AbstractSet[A], s2: T.AbstractSet[A]) -> T.FrozenSet[A]:  #137 (line in Coconut source)
    """
    difference :: Ord a => Set a -> Set a -> Set a
    (\\\\) = difference
    """  #141 (line in Coconut source)
    return frozenset(s1) - frozenset(s2)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(difference)  #137 (line in Coconut source)


def intersection(s1: T.AbstractSet[A], s2: T.AbstractSet[A]) -> T.FrozenSet[A]:  #145 (line in Coconut source)
    """
    intersection :: Ord a => Set a -> Set a -> Set a
    """  #148 (line in Coconut source)
    return frozenset(s1) & frozenset(s2)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersection)  #145 (line in Coconut source)


def intersections(ss: _coconut.typing.Iterable[T.AbstractSet[A]]) -> T.FrozenSet[A]:  #152 (line in Coconut source)
    """
    intersections :: Ord a => NonEmpty (Set a) -> Set a
    -- (ss can be any iterable, but not an empty one)
    """  #156 (line in Coconut source)
    return reduce(intersection, [frozenset(s) for s in ss])  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersections)  #152 (line in Coconut source)


def symmetricDifference(s1: T.AbstractSet[A], s2: T.AbstractSet[A]) -> T.FrozenSet[A]:  #160 (line in Coconut source)
    """
    symmetricDifference :: Ord a => Set a -> Set a -> Set a
    -- the elements in exactly one of the sets
    """  #164 (line in Coconut source)
    return frozenset(s1) ^ frozenset(s2)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symmetricDifference)  #160 (line in Coconut source)


def cartesianProduct(s1: T.AbstractSet[A], s2: T.AbstractSet[B]) -> T.FrozenSet[(_coconut.typing.Tuple[A, B])]:  #168 (line in Coconut source)
    """
    cartesianProduct :: Set a -> Set b -> Set (a, b)
    """  #171 (line in Coconut source)
    return (frozenset)(cartesian_product(s1, s2))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cartesianProduct)  #168 (line in Coconut source)


def powerSet(s: T.AbstractSet[A]) -> T.FrozenSet[T.FrozenSet[A]]:  #175 (line in Coconut source)
    """
    powerSet :: Set a -> Set (Set a)
    """  #178 (line in Coconut source)
    return frozenset(  #179 (line in Coconut source)
        (frozenset(combo)  #180 (line in Coconut source)
        for n in range(len(s) + 1)  #181 (line in Coconut source)
        for combo in _itertools.combinations(_sorted(s), n)))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(powerSet)  #175 (line in Coconut source)


def filter(pred: _coconut.typing.Callable[[A], bool], s: T.AbstractSet[A]) -> T.FrozenSet[A]:  #186 (line in Coconut source)
    """
    filter :: (a -> Bool) -> Set a -> Set a
    """  #189 (line in Coconut source)
    return frozenset((x for x in s if pred(x)))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #186 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def filterA(pred: _coconut.typing.Callable[[A], T.Any], s: T.AbstractSet[A]) -> T.Any:  #193 (line in Coconut source)
    """
    filterA :: Applicative f => (a -> f Bool) -> Set a -> f (Set a)
    -- runs pred in ascending order
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #198 (line in Coconut source)
        lambda kept: frozenset((x for x, keep in kept if keep)),  #199 (line in Coconut source)
        traverse(lambda x: fmap(lambda keep: (x, keep), pred(x)), _sorted(s)))  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterA)  #193 (line in Coconut source)


def mapMaybe(func: _coconut.typing.Callable[[A], Maybe[B]], s: T.AbstractSet[A]) -> T.FrozenSet[B]:  #203 (line in Coconut source)
    """
    mapMaybe :: Ord b => (a -> Maybe b) -> Set a -> Set b
    """  #206 (line in Coconut source)
    return frozenset((my.x for x in s for my in (func(x),) if (isinstance)(my, Just)))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybe)  #203 (line in Coconut source)


def partition(pred: _coconut.typing.Callable[[A], bool], s: T.AbstractSet[A]) -> (_coconut.typing.Tuple[T.FrozenSet[A], T.FrozenSet[A]]):  #210 (line in Coconut source)
    """
    partition :: (a -> Bool) -> Set a -> (Set a, Set a)
    """  #213 (line in Coconut source)
    return (filter(pred, s), filter(lambda x: not pred(x), s))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #210 (line in Coconut source)


def split(x: A, s: T.AbstractSet[A]) -> (_coconut.typing.Tuple[T.FrozenSet[A], T.FrozenSet[A]]):  #217 (line in Coconut source)
    """
    split :: Ord a => a -> Set a -> (Set a, Set a)
    -- the elements smaller than x, and the elements larger than x
    """  #221 (line in Coconut source)
    return (filter(lambda y: y < x, s), filter(lambda y: y > x, s))  # type: ignore  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #217 (line in Coconut source)


def splitMember(x: A, s: T.AbstractSet[A]) -> (_coconut.typing.Tuple[T.FrozenSet[A], bool, T.FrozenSet[A]]):  #225 (line in Coconut source)
    """
    splitMember :: Ord a => a -> Set a -> (Set a, Bool, Set a)
    """  #228 (line in Coconut source)
    _coconut_where_lo_0, _coconut_where_hi_0 = split(x, s)  #230 (line in Coconut source)


    return (_coconut_where_lo_0, x in s, _coconut_where_hi_0)  #229 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitMember)  #225 (line in Coconut source)


def map(func: _coconut.typing.Callable[[A], B], s: T.AbstractSet[A]) -> T.FrozenSet[B]:  #233 (line in Coconut source)
    """
    map :: Ord b => (a -> b) -> Set a -> Set b
    """  #236 (line in Coconut source)
    return frozenset((func(x) for x in s))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #233 (line in Coconut source)


def foldr(func: _coconut.typing.Callable[[A, T.Any], T.Any], z: T.Any, s: T.AbstractSet[A]) -> T.Any:  #240 (line in Coconut source)
    """
    foldr :: (a -> b -> b) -> b -> Set a -> b
    """  #243 (line in Coconut source)
    return (reduce)(lambda acc, x: func(x, acc), reversed(_sorted(s)), z)  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr)  #240 (line in Coconut source)


def foldl(func: _coconut.typing.Callable[[T.Any, A], T.Any], z: T.Any, s: T.AbstractSet[A]) -> T.Any:  #247 (line in Coconut source)
    """
    foldl :: (a -> b -> a) -> a -> Set b -> a
    """  #250 (line in Coconut source)
    return (reduce)(func, _sorted(s), z)  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl)  #247 (line in Coconut source)


foldr_ = foldr  # foldr' (evaluation is already strict)  #254 (line in Coconut source)
foldl_ = foldl  # foldl'  #255 (line in Coconut source)
fold = foldr  #256 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def toList(s: T.AbstractSet[A]) -> T.List[A]:  #259 (line in Coconut source)
    """
    toList :: Set a -> [a]
    -- in ascending order
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(_sorted)(s)  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #259 (line in Coconut source)


elems = toList  #267 (line in Coconut source)
toAscList = toList  #268 (line in Coconut source)


def toDescList(s: T.AbstractSet[A]) -> T.List[A]:  #271 (line in Coconut source)
    """
    toDescList :: Set a -> [a]
    """  #274 (line in Coconut source)
    return _sorted(s)[::-1]  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toDescList)  #271 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def lookupMin(s: T.AbstractSet[A]) -> Maybe[A]:  #278 (line in Coconut source)
    """
    lookupMin :: Set a -> Maybe a
    """  #281 (line in Coconut source)
    if s:  # type: ignore  #282 (line in Coconut source)
        return _coconut_tail_call_of(Just)(min(s))  # type: ignore  #282 (line in Coconut source)
    return nothing  # type: ignore  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupMin)  #278 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def lookupMax(s: T.AbstractSet[A]) -> Maybe[A]:  #285 (line in Coconut source)
    """
    lookupMax :: Set a -> Maybe a
    """  #288 (line in Coconut source)
    if s:  # type: ignore  #289 (line in Coconut source)
        return _coconut_tail_call_of(Just)(max(s))  # type: ignore  #289 (line in Coconut source)
    return nothing  # type: ignore  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupMax)  #285 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def findMin(s: T.AbstractSet[A]) -> A:  #292 (line in Coconut source)
    """
    findMin :: Set a -> a
    """  #295 (line in Coconut source)
    if s:  # type: ignore  #296 (line in Coconut source)
        return min(s)  # type: ignore  #296 (line in Coconut source)
    return _coconut_tail_call_of(error)("Set.findMin: empty set has no minimal element")  # type: ignore  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findMin)  #292 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def findMax(s: T.AbstractSet[A]) -> A:  #299 (line in Coconut source)
    """
    findMax :: Set a -> a
    """  #302 (line in Coconut source)
    if s:  # type: ignore  #303 (line in Coconut source)
        return max(s)  # type: ignore  #303 (line in Coconut source)
    return _coconut_tail_call_of(error)("Set.findMax: empty set has no maximal element")  # type: ignore  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findMax)  #299 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def deleteMin(s: T.AbstractSet[A]) -> T.FrozenSet[A]:  #306 (line in Coconut source)
    """
    deleteMin :: Set a -> Set a
    """  #309 (line in Coconut source)
    if s:  # type: ignore  #310 (line in Coconut source)
        return _coconut_tail_call_of(delete)(min(s), s)  # type: ignore  #310 (line in Coconut source)
    return frozenset()  # type: ignore  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMin)  #306 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def deleteMax(s: T.AbstractSet[A]) -> T.FrozenSet[A]:  #313 (line in Coconut source)
    """
    deleteMax :: Set a -> Set a
    """  #316 (line in Coconut source)
    if s:  # type: ignore  #317 (line in Coconut source)
        return _coconut_tail_call_of(delete)(max(s), s)  # type: ignore  #317 (line in Coconut source)
    return frozenset()  # type: ignore  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMax)  #313 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def minView(s: T.AbstractSet[A]) -> Maybe[(_coconut.typing.Tuple[A, T.FrozenSet[A]])]:  #320 (line in Coconut source)
    """
    minView :: Set a -> Maybe (a, Set a)
    """  #323 (line in Coconut source)
    if s:  #324 (line in Coconut source)
        return _coconut_tail_call_of(Just)((findMin(s), deleteMin(s)))  #324 (line in Coconut source)
    return nothing  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minView)  #320 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def maxView(s: T.AbstractSet[A]) -> Maybe[(_coconut.typing.Tuple[A, T.FrozenSet[A]])]:  #327 (line in Coconut source)
    """
    maxView :: Set a -> Maybe (a, Set a)
    """  #330 (line in Coconut source)
    if s:  #331 (line in Coconut source)
        return _coconut_tail_call_of(Just)((findMax(s), deleteMax(s)))  #331 (line in Coconut source)
    return nothing  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxView)  #327 (line in Coconut source)


@_coconut_tco  #334 (line in Coconut source)
def _lookup_one(xs: T.List[A]) -> Maybe[A]:  #334 (line in Coconut source)
    if xs:  #334 (line in Coconut source)
        return _coconut_tail_call_of(Just)(xs[0])  #334 (line in Coconut source)
    return nothing  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lookup_one)  #334 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def lookupLT(x: A, s: T.AbstractSet[A]) -> Maybe[A]:  #337 (line in Coconut source)
    """
    lookupLT :: Ord a => a -> Set a -> Maybe a
    """  #340 (line in Coconut source)
    _coconut_where_xs_0 = _sorted(s)  #342 (line in Coconut source)


    return _coconut_tail_call_of(_lookup_one)(_coconut_where_xs_0[:_bisect.bisect_left(_coconut_where_xs_0, x)][-1:])  # type: ignore  #341 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupLT)  #337 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def lookupGT(x: A, s: T.AbstractSet[A]) -> Maybe[A]:  #345 (line in Coconut source)
    """
    lookupGT :: Ord a => a -> Set a -> Maybe a
    """  #348 (line in Coconut source)
    _coconut_where_xs_1 = _sorted(s)  #350 (line in Coconut source)


    return _coconut_tail_call_of(_lookup_one)(_coconut_where_xs_1[_bisect.bisect_right(_coconut_where_xs_1, x):][:1])  # type: ignore  #349 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupGT)  #345 (line in Coconut source)


@_coconut_tco  #353 (line in Coconut source)
def lookupLE(x: A, s: T.AbstractSet[A]) -> Maybe[A]:  #353 (line in Coconut source)
    """
    lookupLE :: Ord a => a -> Set a -> Maybe a
    """  #356 (line in Coconut source)
    _coconut_where_xs_2 = _sorted(s)  #358 (line in Coconut source)


    return _coconut_tail_call_of(_lookup_one)(_coconut_where_xs_2[:_bisect.bisect_right(_coconut_where_xs_2, x)][-1:])  # type: ignore  #357 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupLE)  #353 (line in Coconut source)


@_coconut_tco  #361 (line in Coconut source)
def lookupGE(x: A, s: T.AbstractSet[A]) -> Maybe[A]:  #361 (line in Coconut source)
    """
    lookupGE :: Ord a => a -> Set a -> Maybe a
    """  #364 (line in Coconut source)
    _coconut_where_xs_3 = _sorted(s)  #366 (line in Coconut source)


    return _coconut_tail_call_of(_lookup_one)(_coconut_where_xs_3[_bisect.bisect_left(_coconut_where_xs_3, x):][:1])  # type: ignore  #365 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupGE)  #361 (line in Coconut source)


@_coconut_tco  #369 (line in Coconut source)
def elemAt(i: int, s: T.AbstractSet[A]) -> A:  #369 (line in Coconut source)
    """
    elemAt :: Int -> Set a -> a
    """  #372 (line in Coconut source)
    if 0 <= i < len(s):  #373 (line in Coconut source)
        return _sorted(s)[i]  #373 (line in Coconut source)
    return _coconut_tail_call_of(error)("Set.elemAt: index out of range")  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemAt)  #369 (line in Coconut source)


@_coconut_tco  #376 (line in Coconut source)
def findIndex(x: A, s: T.AbstractSet[A]) -> int:  #376 (line in Coconut source)
    """
    findIndex :: Ord a => a -> Set a -> Int
    """  #379 (line in Coconut source)
    if x in s:  #380 (line in Coconut source)
        return _coconut_tail_call_of(_sorted(s).index)(x)  #380 (line in Coconut source)
    return _coconut_tail_call_of(error)("Set.findIndex: element is not in the set")  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #376 (line in Coconut source)


@_coconut_tco  #383 (line in Coconut source)
def lookupIndex(x: A, s: T.AbstractSet[A]) -> Maybe[int]:  #383 (line in Coconut source)
    """
    lookupIndex :: Ord a => a -> Set a -> Maybe Int
    """  #386 (line in Coconut source)
    if x in s:  #387 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_sorted(s).index(x))  #387 (line in Coconut source)
    return nothing  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupIndex)  #383 (line in Coconut source)


@_coconut_tco  #390 (line in Coconut source)
def alterF(func: _coconut.typing.Callable[[bool], T.Any], x: A, s: T.AbstractSet[A]) -> T.Any:  #390 (line in Coconut source)
    """
    alterF :: (Ord a, Functor f) => (Bool -> f Bool) -> a -> Set a -> f (Set a)
    -- func gets whether x is in s, and says (in any Functor) whether it
    --  should be
    """  #395 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda keep: insert(x, s) if keep else delete(x, s), func(x in s))  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alterF)  #390 (line in Coconut source)


def disjointUnion(  #399 (line in Coconut source)
    s1: T.AbstractSet[A],  #400 (line in Coconut source)
    s2: T.AbstractSet[B]  #401 (line in Coconut source)
    ) -> T.FrozenSet[Either[A, B]]:  #402 (line in Coconut source)
    """
    disjointUnion :: Set a -> Set b -> Set (Either a b)
    """  #405 (line in Coconut source)
    return frozenset(map(Left, s1)) | frozenset(map(Right, s2))  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjointUnion)  #399 (line in Coconut source)


mapMonotonic = map  #409 (line in Coconut source)


def valid(s: T.AbstractSet[T.Any]) -> bool:  #412 (line in Coconut source)
    """
    valid :: Ord a => Set a -> Bool
    -- (a frozenset has no structure that could be wrong)
    """  #416 (line in Coconut source)
    return True  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(valid)  #412 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #420 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #426 (line in Coconut source)
if TYPE_CHECKING:  #420 (line in Coconut source)
    class _coconut_data_fields_Intersection(_coconut.typing.Tuple['T.AbstractSet[_coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #420 (line in Coconut source)
        __match_args__ = ('getIntersection',)  #420 (line in Coconut source)
        def __new__(cls, getIntersection: 'T.AbstractSet[_coconut_typevar_A_1]'):  #420 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #420 (line in Coconut source)
        @_coconut.property  #420 (line in Coconut source)
        def getIntersection(self) -> 'T.AbstractSet[_coconut_typevar_A_1]':  #420 (line in Coconut source)
            raise _coconut.NotImplementedError()  #420 (line in Coconut source)
else:  #420 (line in Coconut source)
    class _coconut_data_fields_Intersection(_coconut.NamedTuple("Intersection", [("getIntersection", 'T.AbstractSet[_coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #420 (line in Coconut source)
        __slots__ = ()  #420 (line in Coconut source)
class Intersection(_coconut_data_fields_Intersection[_coconut_typevar_A_1], Wrapper, _coconut.typing.Generic[_coconut_typevar_A_1]):  #420 (line in Coconut source)
    """
    newtype Intersection a = Intersection {getIntersection :: Set a}
    -- the Semigroup of sets under intersection
    """  #424 (line in Coconut source)

    __slots__ = ()  #420 (line in Coconut source)
    _coconut_is_data = True  #420 (line in Coconut source)
    __match_args__ = ('getIntersection',)  #420 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #420 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #420 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #420 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #420 (line in Coconut source)
    def __eq__(self, other):  #420 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #420 (line in Coconut source)
    def __hash__(self):  #420 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #420 (line in Coconut source)
    if not TYPE_CHECKING:  #420 (line in Coconut source)
        getIntersection: T.AbstractSet[_coconut_typevar_A_1]  #420 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #420 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #420 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #420 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #420 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #420 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #420 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getIntersection,) = _coconut.data_field_getters(1)  #420 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #420 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #420 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #420 (line in Coconut source)
        __iter_getitem__ = None  #420 (line in Coconut source)

    def __mappend__(self, other: Intersection[_coconut_typevar_B_0]) -> Intersection[_coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_0]]:  #426 (line in Coconut source)
        return Intersection(intersection(self.getIntersection, other.getIntersection))  #427 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getIntersection',))  #427 (line in Coconut source)

def spanAntitone(  #430 (line in Coconut source)
    pred: _coconut.typing.Callable[[A], bool],  #431 (line in Coconut source)
    s: T.AbstractSet[A]) -> (  #432 (line in Coconut source)
    _coconut.typing.Tuple[T.FrozenSet[A], T.FrozenSet[A]]):  #433 (line in Coconut source)
    """
    spanAntitone :: (a -> Bool) -> Set a -> (Set a, Set a)
    -- splits where pred (true for a prefix of the elements) becomes false
    """  #437 (line in Coconut source)
    _coconut_where_n_0 = (  #439 (line in Coconut source)
        (len)(  #443 (line in Coconut source)
        (tuple)(  #442 (line in Coconut source)
        (takewhile)(pred,  #441 (line in Coconut source)
        _sorted(s)))))  #440 (line in Coconut source)


    return (lambda xs: (frozenset(xs[:_coconut_where_n_0]), frozenset(xs[_coconut_where_n_0:])))(_sorted(s))  #438 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanAntitone)  #430 (line in Coconut source)


def takeWhileAntitone(pred: _coconut.typing.Callable[[A], bool], s: T.AbstractSet[A]) -> T.FrozenSet[A]:  #447 (line in Coconut source)
    """
    takeWhileAntitone :: (a -> Bool) -> Set a -> Set a
    """  #450 (line in Coconut source)
    return spanAntitone(pred, s)[0]  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileAntitone)  #447 (line in Coconut source)


def dropWhileAntitone(pred: _coconut.typing.Callable[[A], bool], s: T.AbstractSet[A]) -> T.FrozenSet[A]:  #454 (line in Coconut source)
    """
    dropWhileAntitone :: (a -> Bool) -> Set a -> Set a
    """  #457 (line in Coconut source)
    return spanAntitone(pred, s)[1]  #458 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileAntitone)  #454 (line in Coconut source)


def take(n: int, s: T.AbstractSet[A]) -> T.FrozenSet[A]:  #461 (line in Coconut source)
    """
    take :: Int -> Set a -> Set a
    -- the n smallest elements
    """  #465 (line in Coconut source)
    return frozenset(_sorted(s)[:max(n, 0)])  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #461 (line in Coconut source)


def drop(n: int, s: T.AbstractSet[A]) -> T.FrozenSet[A]:  #469 (line in Coconut source)
    """
    drop :: Int -> Set a -> Set a
    """  #472 (line in Coconut source)
    return frozenset(_sorted(s)[max(n, 0):])  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #469 (line in Coconut source)


def splitAt(n: int, s: T.AbstractSet[A]) -> (_coconut.typing.Tuple[T.FrozenSet[A], T.FrozenSet[A]]):  #476 (line in Coconut source)
    """
    splitAt :: Int -> Set a -> (Set a, Set a)
    """  #479 (line in Coconut source)
    return (take(n, s), drop(n, s))  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #476 (line in Coconut source)


def splitRoot(s: T.AbstractSet[A]) -> T.List[T.FrozenSet[A]]:  #483 (line in Coconut source)
    """
    splitRoot :: Set a -> [Set a]
    -- the set split around its middle element (no pieces if it's empty)
    """  #487 (line in Coconut source)
    _coconut_where_n_1 = len(s) // 2  #489 (line in Coconut source)


    return [take(_coconut_where_n_1, s), take(1, drop(_coconut_where_n_1, s)), drop(_coconut_where_n_1 + 1, s)] if s else []  #488 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitRoot)  #483 (line in Coconut source)


@_coconut_tco  #492 (line in Coconut source)
def deleteAt(i: int, s: T.AbstractSet[A]) -> T.FrozenSet[A]:  #492 (line in Coconut source)
    """
    deleteAt :: Int -> Set a -> Set a
    """  #495 (line in Coconut source)
    return _coconut_tail_call_of(delete)(elemAt(i, s), s)  #496 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteAt)  #492 (line in Coconut source)


@_coconut_tco  #499 (line in Coconut source)
def deleteFindMin(s: T.AbstractSet[A]) -> (_coconut.typing.Tuple[A, T.FrozenSet[A]]):  #499 (line in Coconut source)
    """
    deleteFindMin :: Set a -> (a, Set a)
    """  #502 (line in Coconut source)
    if s:  #505 (line in Coconut source)
        return (findMin(s), deleteMin(s))  #504 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #506 (line in Coconut source)
            "Set.deleteFindMin: can not return the minimal element of an empty set")  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteFindMin)  #499 (line in Coconut source)


@_coconut_tco  #512 (line in Coconut source)
def deleteFindMax(s: T.AbstractSet[A]) -> (_coconut.typing.Tuple[A, T.FrozenSet[A]]):  #512 (line in Coconut source)
    """
    deleteFindMax :: Set a -> (a, Set a)
    """  #515 (line in Coconut source)
    if s:  #518 (line in Coconut source)
        return (findMax(s), deleteMax(s))  #517 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #519 (line in Coconut source)
            "Set.deleteFindMax: can not return the maximal element of an empty set")  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteFindMax)  #512 (line in Coconut source)


__all__ = [  #525 (line in Coconut source)
    "Set",  #526 (line in Coconut source)
    "empty",  #527 (line in Coconut source)
    "singleton",  #528 (line in Coconut source)
    "fromList",  #529 (line in Coconut source)
    "fromAscList",  #530 (line in Coconut source)
    "fromDistinctAscList",  #531 (line in Coconut source)
    "insert",  #532 (line in Coconut source)
    "delete",  #533 (line in Coconut source)
    "member",  #534 (line in Coconut source)
    "notMember",  #535 (line in Coconut source)
    "size",  #536 (line in Coconut source)
    "null",  #537 (line in Coconut source)
    "isSubsetOf",  #538 (line in Coconut source)
    "isProperSubsetOf",  #539 (line in Coconut source)
    "disjoint",  #540 (line in Coconut source)
    "union",  #541 (line in Coconut source)
    "unions",  #542 (line in Coconut source)
    "difference",  #543 (line in Coconut source)
    "intersection",  #544 (line in Coconut source)
    "cartesianProduct",  #545 (line in Coconut source)
    "powerSet",  #546 (line in Coconut source)
    "filter",  #547 (line in Coconut source)
    "partition",  #548 (line in Coconut source)
    "split",  #549 (line in Coconut source)
    "splitMember",  #550 (line in Coconut source)
    "map",  #551 (line in Coconut source)
    "foldr",  #552 (line in Coconut source)
    "foldl",  #553 (line in Coconut source)
    "toList",  #554 (line in Coconut source)
    "elems",  #555 (line in Coconut source)
    "toAscList",  #556 (line in Coconut source)
    "toDescList",  #557 (line in Coconut source)
    "lookupMin",  #558 (line in Coconut source)
    "lookupMax",  #559 (line in Coconut source)
    "findMin",  #560 (line in Coconut source)
    "findMax",  #561 (line in Coconut source)
    "deleteMin",  #562 (line in Coconut source)
    "deleteMax",  #563 (line in Coconut source)
    "minView",  #564 (line in Coconut source)
    "maxView",  #565 (line in Coconut source)
    "lookupLT",  #566 (line in Coconut source)
    "lookupGT",  #567 (line in Coconut source)
    "lookupLE",  #568 (line in Coconut source)
    "lookupGE",  #569 (line in Coconut source)
    "elemAt",  #570 (line in Coconut source)
    "findIndex",  #571 (line in Coconut source)
    "lookupIndex",  #572 (line in Coconut source)
    "alterF",  #573 (line in Coconut source)
    "disjointUnion",  #574 (line in Coconut source)
    "mapMonotonic",  #575 (line in Coconut source)
    "spanAntitone",  #576 (line in Coconut source)
    "takeWhileAntitone",  #577 (line in Coconut source)
    "dropWhileAntitone",  #578 (line in Coconut source)
    "take",  #579 (line in Coconut source)
    "drop",  #580 (line in Coconut source)
    "splitAt",  #581 (line in Coconut source)
    "splitRoot",  #582 (line in Coconut source)
    "deleteAt",  #583 (line in Coconut source)
    "deleteFindMin",  #584 (line in Coconut source)
    "deleteFindMax",  #585 (line in Coconut source)
    "fromDescList",  #586 (line in Coconut source)
    "fromDistinctDescList",  #587 (line in Coconut source)
    "pop",  #588 (line in Coconut source)
    "intersections",  #589 (line in Coconut source)
    "symmetricDifference",  #590 (line in Coconut source)
    "filterA",  #591 (line in Coconut source)
    "mapMaybe",  #592 (line in Coconut source)
    "foldr_",  #593 (line in Coconut source)
    "foldl_",  #594 (line in Coconut source)
    "fold",  #595 (line in Coconut source)
    "valid",  #596 (line in Coconut source)
    "Intersection"]  #597 (line in Coconut source)
