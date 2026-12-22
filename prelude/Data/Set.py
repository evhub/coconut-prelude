#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x884f90ab

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../prelude-source/Data/Set.coco by the Coconut compiler; edit that file rather than this one.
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #9 (line in Coconut source)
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


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #17 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    Set: _coconut.typing.TypeAlias = 'T.AbstractSet[_coconut_typevar_A_0]'  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    Set = _coconut_type_alias('Set', 'T.AbstractSet[_coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #17 (line in Coconut source)


A = T.TypeVar("A")  #19 (line in Coconut source)
B = T.TypeVar("B")  #20 (line in Coconut source)


def _sorted(s: T.AbstractSet[A]) -> T.List[A]:  # type: ignore  #23 (line in Coconut source)
    return sorted(s)  # type: ignore  #23 (line in Coconut source)


#: empty :: Set a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted)  # type: ignore  #23 (line in Coconut source)


empty: T.FrozenSet[T.Any] = frozenset()  #27 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #27 (line in Coconut source)


def singleton(x: A) -> T.FrozenSet[A]:  #30 (line in Coconut source)
    """
    singleton :: a -> Set a
    """  #33 (line in Coconut source)
    return frozenset((x,))  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #30 (line in Coconut source)


def fromList(xs: _coconut.typing.Iterable[A]) -> T.FrozenSet[A]:  #37 (line in Coconut source)
    """
    fromList :: Ord a => [a] -> Set a
    """  #40 (line in Coconut source)
    return frozenset(xs)  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #37 (line in Coconut source)


fromAscList = fromList  #44 (line in Coconut source)
fromDistinctAscList = fromList  #45 (line in Coconut source)


def insert(x: A, s: T.AbstractSet[A]) -> T.FrozenSet[A]:  #48 (line in Coconut source)
    """
    insert :: Ord a => a -> Set a -> Set a
    """  #51 (line in Coconut source)
    return frozenset(s) | {x}  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #48 (line in Coconut source)


def delete(x: A, s: T.AbstractSet[A]) -> T.FrozenSet[A]:  #55 (line in Coconut source)
    """
    delete :: Ord a => a -> Set a -> Set a
    """  #58 (line in Coconut source)
    return frozenset(s) - {x}  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #55 (line in Coconut source)


def member(x: A, s: T.AbstractSet[A]) -> bool:  #62 (line in Coconut source)
    """
    member :: Ord a => a -> Set a -> Bool
    """  #65 (line in Coconut source)
    return x in s  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(member)  #62 (line in Coconut source)


def notMember(x: A, s: T.AbstractSet[A]) -> bool:  #69 (line in Coconut source)
    """
    notMember :: Ord a => a -> Set a -> Bool
    """  #72 (line in Coconut source)
    return x not in s  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notMember)  #69 (line in Coconut source)


def size(s: T.AbstractSet[A]) -> int:  #76 (line in Coconut source)
    """
    size :: Set a -> Int
    """  #79 (line in Coconut source)
    return len(s)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #76 (line in Coconut source)


def null(s: T.AbstractSet[A]) -> bool:  #83 (line in Coconut source)
    """
    null :: Set a -> Bool
    """  #86 (line in Coconut source)
    return not s  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #83 (line in Coconut source)


def isSubsetOf(s1: T.AbstractSet[A], s2: T.AbstractSet[A]) -> bool:  #90 (line in Coconut source)
    """
    isSubsetOf :: Ord a => Set a -> Set a -> Bool
    """  #93 (line in Coconut source)
    return s1 <= s2  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubsetOf)  #90 (line in Coconut source)


def isProperSubsetOf(s1: T.AbstractSet[A], s2: T.AbstractSet[A]) -> bool:  #97 (line in Coconut source)
    """
    isProperSubsetOf :: Ord a => Set a -> Set a -> Bool
    """  #100 (line in Coconut source)
    return s1 < s2  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isProperSubsetOf)  #97 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def disjoint(s1: T.AbstractSet[A], s2: T.AbstractSet[A]) -> bool:  #104 (line in Coconut source)
    """
    disjoint :: Ord a => Set a -> Set a -> Bool
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(s1.isdisjoint)(s2)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjoint)  #104 (line in Coconut source)


def union(s1: T.AbstractSet[A], s2: T.AbstractSet[A]) -> T.FrozenSet[A]:  #111 (line in Coconut source)
    """
    union :: Ord a => Set a -> Set a -> Set a
    """  #114 (line in Coconut source)
    return frozenset(s1) | frozenset(s2)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #111 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def unions(ss: _coconut.typing.Iterable[T.AbstractSet[A]]) -> T.FrozenSet[A]:  #118 (line in Coconut source)
    """
    unions :: (Foldable f, Ord a) => f (Set a) -> Set a
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(frozenset().union)(*ss)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unions)  #118 (line in Coconut source)


def difference(s1: T.AbstractSet[A], s2: T.AbstractSet[A]) -> T.FrozenSet[A]:  #125 (line in Coconut source)
    """
    difference :: Ord a => Set a -> Set a -> Set a
    (\\\\) = difference
    """  #129 (line in Coconut source)
    return frozenset(s1) - frozenset(s2)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(difference)  #125 (line in Coconut source)


def intersection(s1: T.AbstractSet[A], s2: T.AbstractSet[A]) -> T.FrozenSet[A]:  #133 (line in Coconut source)
    """
    intersection :: Ord a => Set a -> Set a -> Set a
    """  #136 (line in Coconut source)
    return frozenset(s1) & frozenset(s2)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersection)  #133 (line in Coconut source)


def cartesianProduct(s1: T.AbstractSet[A], s2: T.AbstractSet[B]) -> T.FrozenSet[(_coconut.typing.Tuple[A, B])]:  #140 (line in Coconut source)
    """
    cartesianProduct :: Set a -> Set b -> Set (a, b)
    """  #143 (line in Coconut source)
    return (frozenset)(cartesian_product(s1, s2))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cartesianProduct)  #140 (line in Coconut source)


def powerSet(s: T.AbstractSet[A]) -> T.FrozenSet[T.FrozenSet[A]]:  #147 (line in Coconut source)
    """
    powerSet :: Set a -> Set (Set a)
    """  #150 (line in Coconut source)
    return frozenset((frozenset(combo) for n in range(len(s) + 1) for combo in _itertools.combinations(_sorted(s), n)))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(powerSet)  #147 (line in Coconut source)


def filter(pred: _coconut.typing.Callable[[A], bool], s: T.AbstractSet[A]) -> T.FrozenSet[A]:  #158 (line in Coconut source)
    """
    filter :: (a -> Bool) -> Set a -> Set a
    """  #161 (line in Coconut source)
    return frozenset((x for x in s if pred(x)))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #158 (line in Coconut source)


def partition(pred: _coconut.typing.Callable[[A], bool], s: T.AbstractSet[A]) -> (_coconut.typing.Tuple[T.FrozenSet[A], T.FrozenSet[A]]):  #165 (line in Coconut source)
    """
    partition :: (a -> Bool) -> Set a -> (Set a, Set a)
    """  #168 (line in Coconut source)
    return (filter(pred, s), filter(lambda x: not pred(x), s))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #165 (line in Coconut source)


def split(x: A, s: T.AbstractSet[A]) -> (_coconut.typing.Tuple[T.FrozenSet[A], T.FrozenSet[A]]):  #172 (line in Coconut source)
    """
    split :: Ord a => a -> Set a -> (Set a, Set a)
    -- the elements smaller than x, and the elements larger than x
    """  #176 (line in Coconut source)
    return (filter(lambda y: y < x, s), filter(lambda y: y > x, s))  # type: ignore  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #172 (line in Coconut source)


def splitMember(x: A, s: T.AbstractSet[A]) -> (_coconut.typing.Tuple[T.FrozenSet[A], bool, T.FrozenSet[A]]):  #180 (line in Coconut source)
    """
    splitMember :: Ord a => a -> Set a -> (Set a, Bool, Set a)
    """  #183 (line in Coconut source)
    _coconut_where_lo_0, _coconut_where_hi_0 = split(x, s)  #185 (line in Coconut source)


    return (_coconut_where_lo_0, x in s, _coconut_where_hi_0)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitMember)  #180 (line in Coconut source)


def map(func: _coconut.typing.Callable[[A], B], s: T.AbstractSet[A]) -> T.FrozenSet[B]:  #188 (line in Coconut source)
    """
    map :: Ord b => (a -> b) -> Set a -> Set b
    """  #191 (line in Coconut source)
    return frozenset((func(x) for x in s))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #188 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def foldr(func: _coconut.typing.Callable[[A, T.Any], T.Any], z: T.Any, s: T.AbstractSet[A]) -> T.Any:  #195 (line in Coconut source)
    """
    foldr :: (a -> b -> b) -> b -> Set a -> b
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(reduce, {0: lambda acc, x: func(x, acc), 2: z}, 3, ())))(reversed(_sorted(s)))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr)  #195 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def foldl(func: _coconut.typing.Callable[[T.Any, A], T.Any], z: T.Any, s: T.AbstractSet[A]) -> T.Any:  #202 (line in Coconut source)
    """
    foldl :: (a -> b -> a) -> a -> Set b -> a
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(reduce, {0: func, 2: z}, 3, ())))(_sorted(s))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl)  #202 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def toList(s: T.AbstractSet[A]) -> T.List[A]:  #209 (line in Coconut source)
    """
    toList :: Set a -> [a]
    -- in ascending order
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(_sorted)(s)  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #209 (line in Coconut source)


elems = toList  #217 (line in Coconut source)
toAscList = toList  #218 (line in Coconut source)


def toDescList(s: T.AbstractSet[A]) -> T.List[A]:  #221 (line in Coconut source)
    """
    toDescList :: Set a -> [a]
    """  #224 (line in Coconut source)
    return _sorted(s)[::-1]  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toDescList)  #221 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def lookupMin(s: T.AbstractSet[A]) -> Maybe[A]:  #228 (line in Coconut source)
    """
    lookupMin :: Set a -> Maybe a
    """  #231 (line in Coconut source)
    if s:  # type: ignore  #232 (line in Coconut source)
        return _coconut_tail_call_of(Just)(min(s))  # type: ignore  #232 (line in Coconut source)
    return nothing  # type: ignore  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupMin)  #228 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def lookupMax(s: T.AbstractSet[A]) -> Maybe[A]:  #235 (line in Coconut source)
    """
    lookupMax :: Set a -> Maybe a
    """  #238 (line in Coconut source)
    if s:  # type: ignore  #239 (line in Coconut source)
        return _coconut_tail_call_of(Just)(max(s))  # type: ignore  #239 (line in Coconut source)
    return nothing  # type: ignore  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupMax)  #235 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def findMin(s: T.AbstractSet[A]) -> A:  #242 (line in Coconut source)
    """
    findMin :: Set a -> a
    """  #245 (line in Coconut source)
    if s:  # type: ignore  #246 (line in Coconut source)
        return min(s)  # type: ignore  #246 (line in Coconut source)
    return _coconut_tail_call_of(error)("Set.findMin: empty set has no minimal element")  # type: ignore  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findMin)  #242 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def findMax(s: T.AbstractSet[A]) -> A:  #249 (line in Coconut source)
    """
    findMax :: Set a -> a
    """  #252 (line in Coconut source)
    if s:  # type: ignore  #253 (line in Coconut source)
        return max(s)  # type: ignore  #253 (line in Coconut source)
    return _coconut_tail_call_of(error)("Set.findMax: empty set has no maximal element")  # type: ignore  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findMax)  #249 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def deleteMin(s: T.AbstractSet[A]) -> T.FrozenSet[A]:  #256 (line in Coconut source)
    """
    deleteMin :: Set a -> Set a
    """  #259 (line in Coconut source)
    if s:  # type: ignore  #260 (line in Coconut source)
        return _coconut_tail_call_of(delete)(min(s), s)  # type: ignore  #260 (line in Coconut source)
    return frozenset()  # type: ignore  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMin)  #256 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def deleteMax(s: T.AbstractSet[A]) -> T.FrozenSet[A]:  #263 (line in Coconut source)
    """
    deleteMax :: Set a -> Set a
    """  #266 (line in Coconut source)
    if s:  # type: ignore  #267 (line in Coconut source)
        return _coconut_tail_call_of(delete)(max(s), s)  # type: ignore  #267 (line in Coconut source)
    return frozenset()  # type: ignore  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMax)  #263 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def minView(s: T.AbstractSet[A]) -> Maybe[(_coconut.typing.Tuple[A, T.FrozenSet[A]])]:  #270 (line in Coconut source)
    """
    minView :: Set a -> Maybe (a, Set a)
    """  #273 (line in Coconut source)
    if s:  #274 (line in Coconut source)
        return _coconut_tail_call_of(Just)((findMin(s), deleteMin(s)))  #274 (line in Coconut source)
    return nothing  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minView)  #270 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def maxView(s: T.AbstractSet[A]) -> Maybe[(_coconut.typing.Tuple[A, T.FrozenSet[A]])]:  #277 (line in Coconut source)
    """
    maxView :: Set a -> Maybe (a, Set a)
    """  #280 (line in Coconut source)
    if s:  #281 (line in Coconut source)
        return _coconut_tail_call_of(Just)((findMax(s), deleteMax(s)))  #281 (line in Coconut source)
    return nothing  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxView)  #277 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def _lookup_one(xs: T.List[A]) -> Maybe[A]:  #284 (line in Coconut source)
    if xs:  #284 (line in Coconut source)
        return _coconut_tail_call_of(Just)(xs[0])  #284 (line in Coconut source)
    return nothing  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lookup_one)  #284 (line in Coconut source)


def lookupLT(x: A, s: T.AbstractSet[A]) -> Maybe[A]:  #287 (line in Coconut source)
    """
    lookupLT :: Ord a => a -> Set a -> Maybe a
    """  #290 (line in Coconut source)
    _coconut_where_xs_0 = _sorted(s)  #292 (line in Coconut source)


    return _lookup_one(_coconut_where_xs_0[:_bisect.bisect_left(_coconut_where_xs_0, x)][-1:])  # type: ignore  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupLT)  #287 (line in Coconut source)


def lookupGT(x: A, s: T.AbstractSet[A]) -> Maybe[A]:  #295 (line in Coconut source)
    """
    lookupGT :: Ord a => a -> Set a -> Maybe a
    """  #298 (line in Coconut source)
    _coconut_where_xs_1 = _sorted(s)  #300 (line in Coconut source)


    return _lookup_one(_coconut_where_xs_1[_bisect.bisect_right(_coconut_where_xs_1, x):][:1])  # type: ignore  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupGT)  #295 (line in Coconut source)


def lookupLE(x: A, s: T.AbstractSet[A]) -> Maybe[A]:  #303 (line in Coconut source)
    """
    lookupLE :: Ord a => a -> Set a -> Maybe a
    """  #306 (line in Coconut source)
    _coconut_where_xs_2 = _sorted(s)  #308 (line in Coconut source)


    return _lookup_one(_coconut_where_xs_2[:_bisect.bisect_right(_coconut_where_xs_2, x)][-1:])  # type: ignore  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupLE)  #303 (line in Coconut source)


def lookupGE(x: A, s: T.AbstractSet[A]) -> Maybe[A]:  #311 (line in Coconut source)
    """
    lookupGE :: Ord a => a -> Set a -> Maybe a
    """  #314 (line in Coconut source)
    _coconut_where_xs_3 = _sorted(s)  #316 (line in Coconut source)


    return _lookup_one(_coconut_where_xs_3[_bisect.bisect_left(_coconut_where_xs_3, x):][:1])  # type: ignore  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupGE)  #311 (line in Coconut source)


@_coconut_tco  # type: ignore  #315 (line in Coconut source)
def elemAt(i: int, s: T.AbstractSet[A]) -> A:  #319 (line in Coconut source)
    """
    elemAt :: Int -> Set a -> a
    """  #322 (line in Coconut source)
    if 0 <= i < len(s):  #323 (line in Coconut source)
        return _sorted(s)[i]  #323 (line in Coconut source)
    return _coconut_tail_call_of(error)("Set.elemAt: index out of range")  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemAt)  #319 (line in Coconut source)


@_coconut_tco  #326 (line in Coconut source)
def findIndex(x: A, s: T.AbstractSet[A]) -> int:  #326 (line in Coconut source)
    """
    findIndex :: Ord a => a -> Set a -> Int
    """  #329 (line in Coconut source)
    if x in s:  #330 (line in Coconut source)
        return _coconut_tail_call_of(_sorted(s).index)(x)  #330 (line in Coconut source)
    return _coconut_tail_call_of(error)("Set.findIndex: element is not in the set")  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #326 (line in Coconut source)


@_coconut_tco  #333 (line in Coconut source)
def lookupIndex(x: A, s: T.AbstractSet[A]) -> Maybe[int]:  #333 (line in Coconut source)
    """
    lookupIndex :: Ord a => a -> Set a -> Maybe Int
    """  #336 (line in Coconut source)
    if x in s:  #337 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_sorted(s).index(x))  #337 (line in Coconut source)
    return nothing  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupIndex)  #333 (line in Coconut source)


@_coconut_tco  #340 (line in Coconut source)
def alterF(func: _coconut.typing.Callable[[bool], T.Any], x: A, s: T.AbstractSet[A]) -> T.Any:  #340 (line in Coconut source)
    """
    alterF :: (Ord a, Functor f) => (Bool -> f Bool) -> a -> Set a -> f (Set a)
    -- func gets whether x is in s, and says (in any Functor) whether it
    --  should be
    """  #345 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda keep: insert(x, s) if keep else delete(x, s), func(x in s))  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alterF)  #340 (line in Coconut source)


def disjointUnion(s1: T.AbstractSet[A], s2: T.AbstractSet[B]) -> T.FrozenSet[Either[A, B]]:  #349 (line in Coconut source)
    """
    disjointUnion :: Set a -> Set b -> Set (Either a b)
    """  #352 (line in Coconut source)
    return frozenset(map(Left, s1)) | frozenset(map(Right, s2))  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjointUnion)  #349 (line in Coconut source)


mapMonotonic = map  #356 (line in Coconut source)


def spanAntitone(pred: _coconut.typing.Callable[[A], bool], s: T.AbstractSet[A]) -> (_coconut.typing.Tuple[T.FrozenSet[A], T.FrozenSet[A]]):  #359 (line in Coconut source)
    """
    spanAntitone :: (a -> Bool) -> Set a -> (Set a, Set a)
    -- splits where pred (true for a prefix of the elements) becomes false
    """  #363 (line in Coconut source)
    _coconut_where_n_0 = ((len)((tuple)((takewhile)(pred, _sorted(s)))))  #365 (line in Coconut source)


    return (lambda xs: (frozenset(xs[:_coconut_where_n_0]), frozenset(xs[_coconut_where_n_0:])))(_sorted(s))  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanAntitone)  #359 (line in Coconut source)


def takeWhileAntitone(pred: _coconut.typing.Callable[[A], bool], s: T.AbstractSet[A]) -> T.FrozenSet[A]:  #373 (line in Coconut source)
    """
    takeWhileAntitone :: (a -> Bool) -> Set a -> Set a
    """  #376 (line in Coconut source)
    return spanAntitone(pred, s)[0]  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileAntitone)  #373 (line in Coconut source)


def dropWhileAntitone(pred: _coconut.typing.Callable[[A], bool], s: T.AbstractSet[A]) -> T.FrozenSet[A]:  #380 (line in Coconut source)
    """
    dropWhileAntitone :: (a -> Bool) -> Set a -> Set a
    """  #383 (line in Coconut source)
    return spanAntitone(pred, s)[1]  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileAntitone)  #380 (line in Coconut source)


def take(n: int, s: T.AbstractSet[A]) -> T.FrozenSet[A]:  #387 (line in Coconut source)
    """
    take :: Int -> Set a -> Set a
    -- the n smallest elements
    """  #391 (line in Coconut source)
    return frozenset(_sorted(s)[:max(n, 0)])  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #387 (line in Coconut source)


def drop(n: int, s: T.AbstractSet[A]) -> T.FrozenSet[A]:  #395 (line in Coconut source)
    """
    drop :: Int -> Set a -> Set a
    """  #398 (line in Coconut source)
    return frozenset(_sorted(s)[max(n, 0):])  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #395 (line in Coconut source)


def splitAt(n: int, s: T.AbstractSet[A]) -> (_coconut.typing.Tuple[T.FrozenSet[A], T.FrozenSet[A]]):  #402 (line in Coconut source)
    """
    splitAt :: Int -> Set a -> (Set a, Set a)
    """  #405 (line in Coconut source)
    return (take(n, s), drop(n, s))  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #402 (line in Coconut source)


def splitRoot(s: T.AbstractSet[A]) -> T.List[T.FrozenSet[A]]:  #409 (line in Coconut source)
    """
    splitRoot :: Set a -> [Set a]
    -- the set split around its middle element (no pieces if it's empty)
    """  #413 (line in Coconut source)
    _coconut_where_n_1 = len(s) // 2  #415 (line in Coconut source)


    return [take(_coconut_where_n_1, s), take(1, drop(_coconut_where_n_1, s)), drop(_coconut_where_n_1 + 1, s)] if s else []  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitRoot)  #409 (line in Coconut source)


@_coconut_tco  #414 (line in Coconut source)
def deleteAt(i: int, s: T.AbstractSet[A]) -> T.FrozenSet[A]:  #418 (line in Coconut source)
    """
    deleteAt :: Int -> Set a -> Set a
    """  #421 (line in Coconut source)
    return _coconut_tail_call_of(delete)(elemAt(i, s), s)  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteAt)  #418 (line in Coconut source)


@_coconut_tco  #425 (line in Coconut source)
def deleteFindMin(s: T.AbstractSet[A]) -> (_coconut.typing.Tuple[A, T.FrozenSet[A]]):  #425 (line in Coconut source)
    """
    deleteFindMin :: Set a -> (a, Set a)
    """  #428 (line in Coconut source)
    if s:  #429 (line in Coconut source)
        return (findMin(s), deleteMin(s))  #429 (line in Coconut source)
    return _coconut_tail_call_of(error)("Set.deleteFindMin: can not return the minimal element of an empty set")  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteFindMin)  #425 (line in Coconut source)


@_coconut_tco  #432 (line in Coconut source)
def deleteFindMax(s: T.AbstractSet[A]) -> (_coconut.typing.Tuple[A, T.FrozenSet[A]]):  #432 (line in Coconut source)
    """
    deleteFindMax :: Set a -> (a, Set a)
    """  #435 (line in Coconut source)
    if s:  #436 (line in Coconut source)
        return (findMax(s), deleteMax(s))  #436 (line in Coconut source)
    return _coconut_tail_call_of(error)("Set.deleteFindMax: can not return the maximal element of an empty set")  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteFindMax)  #432 (line in Coconut source)


__all__ = ["Set", "empty", "singleton", "fromList", "fromAscList", "fromDistinctAscList", "insert", "delete", "member", "notMember", "size", "null", "isSubsetOf", "isProperSubsetOf", "disjoint", "union", "unions", "difference", "intersection", "cartesianProduct", "powerSet", "filter", "partition", "split", "splitMember", "map", "foldr", "foldl", "toList", "elems", "toAscList", "toDescList", "lookupMin", "lookupMax", "findMin", "findMax", "deleteMin", "deleteMax", "minView", "maxView", "lookupLT", "lookupGT", "lookupLE", "lookupGE", "elemAt", "findIndex", "lookupIndex", "alterF", "disjointUnion", "mapMonotonic", "spanAntitone", "takeWhileAntitone", "dropWhileAntitone", "take", "drop", "splitAt", "splitRoot", "deleteAt", "deleteFindMin", "deleteFindMax"]  #439 (line in Coconut source)
