#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe65d4f52

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Data/SortedList.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.SortedList (the sorted-list package): lists that are always in order, so
that looking for something in one, or for its smallest elements, is fast.
Import it qualified:

    import prelude.Data.SortedList as SL
    from prelude import operator <>

    ages = SL.toSortedList([31, 7, 52, 7])      # shown as [7,7,31,52]
    SL.insert(40, ages) <> SL.toSortedList([1, 60])
    SL.filterGE(30, ages)                       # [31,52]
    fst(just(SL.uncons(ages)))                  # 7

A SortedList can go on forever, like SL.iterate((2 * .), 1); taking elements from
the front of it, or merging it with another one, only makes as many as are
needed. It's Foldable, but not a Functor, since map might change the order:
use SL.map.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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
    from __coconut__ import MYPY, _coconut_after_mypy
    if MYPY:
        from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
        _coconut_after_mypy()
    else:
        from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #20 (line in Coconut source)
from bisect import bisect_left as _bisect_left  #21 (line in Coconut source)
from bisect import bisect_right as _bisect_right  #21 (line in Coconut source)
from heapq import merge as _merge  #22 (line in Coconut source)
from itertools import count as _count  #23 (line in Coconut source)
from itertools import groupby as _groupby  #23 (line in Coconut source)
from itertools import repeat as _forever  #23 (line in Coconut source)
from itertools import takewhile as _takewhile  #23 (line in Coconut source)

from prelude.base.classes import fmap  #30 (line in Coconut source)
from prelude.base.classes import liftA2 as _liftA2  #30 (line in Coconut source)
from prelude.base.foldable import traverse as _traverse  #31 (line in Coconut source)
from prelude.base.show import showsPrec  #32 (line in Coconut source)
from prelude.base.types import Just  #33 (line in Coconut source)
from prelude.base.types import Maybe  #33 (line in Coconut source)
from prelude.base.types import Nothing  #33 (line in Coconut source)
from prelude.base.types import nothing  #33 (line in Coconut source)
from prelude.Data.Ord import Down  #34 (line in Coconut source)

# (this module has its own)
_map: T.Any = map  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)
_filter: T.Any = filter  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #42 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #84 (line in Coconut source)
if TYPE_CHECKING:  #42 (line in Coconut source)
    class _coconut_data_fields_SortedList(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.data_own.contains, _coconut.data_own.getitem, _coconut.typing.Tuple['_coconut_typevar_A_0', ...], _coconut.data_fields_of[_coconut.typing.Tuple['T.Any']], _coconut.typing.Generic[_coconut_typevar_A_0]):  #42 (line in Coconut source)
        __match_args__ = ('elements',)  #42 (line in Coconut source)
        def __new__(cls, elements: 'T.Any') -> 'SortedList[_coconut.typing.Any]':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
        @_coconut.property  #42 (line in Coconut source)
        def elements(self) -> 'T.Any':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    class _coconut_data_fields_SortedList(_coconut.NamedTuple("SortedList", [("elements", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #42 (line in Coconut source)
        __slots__ = ()  #42 (line in Coconut source)
@derive_data_methods  #41 (line in Coconut source)
class SortedList(_coconut_data_fields_SortedList[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #42 (line in Coconut source)
    """
    data SortedList a
    -- made by toSortedList; its field is a tuple, or, if it might go on
    --  forever, another reusable iterable
    """  #47 (line in Coconut source)

    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('elements',)  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        elements: T.Any  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (elements,) = _coconut.data_field_getters(1)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)

    def __iter__(self) -> T.Iterator[_coconut_typevar_A_0]:  #49 (line in Coconut source)
        return iter(self.elements)  #49 (line in Coconut source)


    def __len__(self) -> int:  #51 (line in Coconut source)
        return len(self.elements)  #51 (line in Coconut source)


    def __bool__(self) -> bool:  #53 (line in Coconut source)
        return not null(self)  #53 (line in Coconut source)


    def __getitem__(self, i: T.Any) -> T.Any:  #55 (line in Coconut source)
        return self.elements[i]  #55 (line in Coconut source)


    @_coconut_tco  #57 (line in Coconut source)
    def __contains__(self, x: T.Any) -> bool:  #57 (line in Coconut source)
        return _coconut_tail_call_of(elemOrd)(x, self)  #57 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #59 (line in Coconut source)
        return ((isinstance)(other, SortedList) and [*self,] == [*other,])  #60 (line in Coconut source)


    def __ne__(self, other: T.Any) -> bool:  #63 (line in Coconut source)
        return not self == other  #63 (line in Coconut source)


    def __hash__(self) -> int:  #65 (line in Coconut source)
        return hash(tuple([*self,]))  #65 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #67 (line in Coconut source)
        return [*self,] < [*other,]  #67 (line in Coconut source)


    def __le__(self, other: T.Any) -> bool:  #69 (line in Coconut source)
        return [*self,] <= [*other,]  #69 (line in Coconut source)


    def __gt__(self, other: T.Any) -> bool:  #71 (line in Coconut source)
        return [*self,] > [*other,]  #71 (line in Coconut source)


    def __ge__(self, other: T.Any) -> bool:  #73 (line in Coconut source)
        return [*self,] >= [*other,]  #73 (line in Coconut source)


    def __repr__(self) -> str:  #75 (line in Coconut source)
        return f"toSortedList({[*self,]!r})"  #75 (line in Coconut source)


    @_coconut_tco  #77 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #77 (line in Coconut source)
        return _coconut_tail_call_of(showsPrec)(d, [*self,])  #77 (line in Coconut source)


    @staticmethod  #79 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    def __fromList__(xs: T.List[T.Any]) -> SortedList[T.Any]:  #80 (line in Coconut source)
        return _coconut_tail_call_of(toSortedList)(xs)  #80 (line in Coconut source)


    @_coconut_tco  #82 (line in Coconut source)
    def __toList__(self) -> T.Any:  #82 (line in Coconut source)
        return _coconut_tail_call_of(fromSortedList)(self)  #82 (line in Coconut source)


    @_coconut_tco  #84 (line in Coconut source)
    def __mappend__(self, other: SortedList[_coconut_typevar_B_0]) -> SortedList[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_0]]:  #84 (line in Coconut source)
        # (sorted finds the two runs, and merges them)
        return _coconut_tail_call_of(SortedList)(tuple(T.cast(T.Any, sorted)(self.elements + other.elements)) if _finite(self) and _finite(other) else reiterable(_merge(self, other)))  # type: ignore  #86 (line in Coconut source)


    @staticmethod  #92 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    def __mempty__() -> SortedList[T.Any]:  #93 (line in Coconut source)
        return _coconut_tail_call_of(SortedList)(())  #93 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('elements',))  #93 (line in Coconut source)

def _finite(xs: SortedList[T.Any]) -> bool:  #96 (line in Coconut source)
    return (_coconut.isinstance)(xs.elements, tuple)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finite)  #96 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def _below(x: T.Any, xs: SortedList[T.Any]) -> int:  #99 (line in Coconut source)
    """How many elements are less than x."""  #100 (line in Coconut source)
    if _finite(xs):  #102 (line in Coconut source)
        return _coconut_tail_call_of(_bisect_left)(xs.elements, x)  #102 (line in Coconut source)
    return len(takeWhile((_coconut_complex_partial(_coconut.operator.lt, {1: x}, 2, ())), xs))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_below)  #99 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def _up_to(x: T.Any, xs: SortedList[T.Any]) -> int:  #107 (line in Coconut source)
    """How many elements are no more than x."""  #108 (line in Coconut source)
    if _finite(xs):  #110 (line in Coconut source)
        return _coconut_tail_call_of(_bisect_right)(xs.elements, x)  #110 (line in Coconut source)
    return len(takeWhile((_coconut_complex_partial(_coconut.operator.le, {1: x}, 2, ())), xs))  #111 (line in Coconut source)


# From and to lists:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_up_to)  #107 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #118 (line in Coconut source)

@_coconut_tco  #121 (line in Coconut source)
def toSortedList(xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> SortedList[_coconut_typevar_A_1]:  #118 (line in Coconut source)
    """
    toSortedList :: Ord a => [a] -> SortedList a
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(SortedList)(tuple(T.cast(T.Any, sorted)(xs)))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSortedList)  #118 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #125 (line in Coconut source)

def fromSortedList(xs: SortedList[_coconut_typevar_A_2]) -> _coconut.typing.Sequence[_coconut_typevar_A_2]:  #125 (line in Coconut source)
    """
    fromSortedList :: SortedList a -> [a]
    -- (a lazy list, if it might go on forever)
    """  #129 (line in Coconut source)
    return list(xs) if _finite(xs) else xs.elements  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSortedList)  #125 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #133 (line in Coconut source)

@_coconut_tco  #137 (line in Coconut source)
def unsafeToSortedList(xs: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> SortedList[_coconut_typevar_A_3]:  #133 (line in Coconut source)
    """
    unsafeToSortedList :: [a] -> SortedList a
    -- of a list that's in order already, which isn't checked
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(SortedList)(tuple(xs))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeToSortedList)  #133 (line in Coconut source)


def isSorted(xs: SortedList[T.Any]) -> bool:  #141 (line in Coconut source)
    """
    isSorted :: Ord a => SortedList a -> Bool
    -- always true, unless unsafeToSortedList was given something else
    """  #145 (line in Coconut source)
    return all(_map((_coconut.operator.le), xs.elements, _coconut_iter_getitem(xs.elements, _coconut.slice(1, None))))  #146 (line in Coconut source)


# Making them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSorted)  #141 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #152 (line in Coconut source)

@_coconut_tco  #155 (line in Coconut source)
def singleton(x: _coconut_typevar_A_4) -> SortedList[_coconut_typevar_A_4]:  #152 (line in Coconut source)
    """
    singleton :: a -> SortedList a
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(SortedList)((x,))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #152 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #159 (line in Coconut source)

@_coconut_tco  #163 (line in Coconut source)
def repeat(x: _coconut_typevar_A_5) -> SortedList[_coconut_typevar_A_5]:  #159 (line in Coconut source)
    """
    repeat :: a -> SortedList a
    -- x forever
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(SortedList)(reiterable(_forever(x)))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeat)  #159 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #167 (line in Coconut source)

@_coconut_tco  #170 (line in Coconut source)
def replicate(n: int, x: _coconut_typevar_A_6) -> SortedList[_coconut_typevar_A_6]:  #167 (line in Coconut source)
    """
    replicate :: Int -> a -> SortedList a
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(SortedList)((x,) * n)  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #167 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #174 (line in Coconut source)
_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #174 (line in Coconut source)

@_coconut_tco  #179 (line in Coconut source)
def unfoldr(step: _coconut.typing.Callable[[_coconut_typevar_S_0], Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut_typevar_S_0])]], start: _coconut_typevar_S_0) -> SortedList[_coconut_typevar_A_7]:  #174 (line in Coconut source)
    """
    unfoldr :: Ord a => (b -> Maybe (a, b)) -> b -> SortedList a
    -- what step makes from each state, for as long as it keeps increasing (or
    --  staying the same)
    """  #179 (line in Coconut source)

    def onward(state: (_coconut.typing.Tuple[_coconut.typing.Optional[(_coconut.typing.Tuple[_coconut_typevar_A_7,])], _coconut_typevar_S_0])) -> _coconut.typing.Optional[(_coconut.typing.Tuple[_coconut_typevar_A_7, (_coconut.typing.Tuple[_coconut.typing.Optional[(_coconut.typing.Tuple[_coconut_typevar_A_7,])], _coconut_typevar_S_0])])]:  #181 (line in Coconut source)
        last, s = state  #182 (line in Coconut source)
        _coconut_case_match_to_0 = step(s)  #183 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  # type: ignore  #184 (line in Coconut source)
        if TYPE_CHECKING:  # type: ignore  #184 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  # type: ignore  #184 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  # type: ignore  #184 (line in Coconut source)
            _coconut_match_set_name_s2 = _coconut.unmatched  # type: ignore  #184 (line in Coconut source)
            x = _coconut.unmatched  # type: ignore  #184 (line in Coconut source)
            s2 = _coconut.unmatched  # type: ignore  #184 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  # type: ignore  #184 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  # type: ignore  #184 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  # type: ignore  #184 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_temp_0[0]  # type: ignore  #184 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  # type: ignore  #184 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[0]  # type: ignore  #184 (line in Coconut source)
                    _coconut_match_set_name_s2 = _coconut_match_temp_1[1]  # type: ignore  #184 (line in Coconut source)
                    _coconut_case_match_check_0 = True  # type: ignore  #184 (line in Coconut source)
        if _coconut_case_match_check_0:  # type: ignore  #184 (line in Coconut source)
            x = _coconut_match_set_name_x  # type: ignore  #184 (line in Coconut source)
            s2 = _coconut_match_set_name_s2  # type: ignore  #184 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  # type: ignore  #184 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((x, s2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  # type: ignore  #184 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  # type: ignore  #184 (line in Coconut source)
            return (x, ((x,), s2)) if last is None or last[0] <= x else None  # type: ignore  #184 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #185 (line in Coconut source)
            if TYPE_CHECKING:  #185 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #185 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #185 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #185 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #185 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #185 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #185 (line in Coconut source)
                return None  #185 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #183 (line in Coconut source)
            if TYPE_CHECKING:  #183 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #183 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #183 (line in Coconut source)
                    _coconut.match_already_handled()  #183 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #183 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #183 (line in Coconut source)
                    _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_match_to_0))[0]  #183 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #183 (line in Coconut source)
                        _coconut.match_already_handled()  #183 (line in Coconut source)
                    else:  #183 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #183 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #183 (line in Coconut source)
                else:  #183 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #183 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #183 (line in Coconut source)

        raise _coconut_MatchError('match step(s):', _coconut_case_match_to_0)  #183 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(onward, None, lambda: {"_coconut": lambda: _coconut, "_coconut_typevar_A_7": lambda: _coconut_typevar_A_7, "_coconut_typevar_S_0": lambda: _coconut_typevar_S_0})  #181 (line in Coconut source)


    return _coconut_tail_call_of(SortedList)(reiterable(unfold(onward, (None, start))))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #174 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #190 (line in Coconut source)

@_coconut_tco  #194 (line in Coconut source)
def iterate(func: _coconut.typing.Callable[[_coconut_typevar_A_8], _coconut_typevar_A_8], x: _coconut_typevar_A_8) -> SortedList[_coconut_typevar_A_8]:  #190 (line in Coconut source)
    """
    iterate :: Ord a => (a -> a) -> a -> SortedList a
    -- x, func(x), func(func(x)), and so on, for as long as it increases
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(unfoldr)(lambda y: Just((y, func(y))), x)  #195 (line in Coconut source)


# Looking into them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterate)  #190 (line in Coconut source)


def null(xs: SortedList[T.Any]) -> bool:  #201 (line in Coconut source)
    """
    null :: SortedList a -> Bool
    """  #204 (line in Coconut source)
    return not [*_coconut_iter_getitem(xs.elements, _coconut.slice(None, 1)),]  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #201 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #208 (line in Coconut source)

@_coconut_tco  #212 (line in Coconut source)
def uncons(xs: SortedList[_coconut_typevar_A_9]) -> Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_9, SortedList[_coconut_typevar_A_9]])]:  #208 (line in Coconut source)
    """
    uncons :: SortedList a -> Maybe (a, SortedList a)
    -- the smallest element, and the rest
    """  #212 (line in Coconut source)
    if null(xs):  #213 (line in Coconut source)
        return nothing  #213 (line in Coconut source)
    return _coconut_tail_call_of(Just)((_coconut_iter_getitem(xs.elements, 0), drop(1, xs)))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncons)  #208 (line in Coconut source)


def elemOrd(x: T.Any, xs: SortedList[T.Any]) -> bool:  #216 (line in Coconut source)
    """
    elemOrd :: Ord a => a -> SortedList a -> Bool
    -- whether x is in it, without looking at everything (so is `x in xs`)
    """  #220 (line in Coconut source)
    _coconut_where_i_0 = _below(x, xs)  #222 (line in Coconut source)


    return [*_coconut_iter_getitem(xs.elements, _coconut.slice(_coconut_where_i_0, _coconut_where_i_0 + 1)),] == [x,]  #221 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemOrd)  #216 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def findIndices(pred: _coconut.typing.Callable[[T.Any], bool], xs: SortedList[T.Any]) -> SortedList[int]:  #225 (line in Coconut source)
    """
    findIndices :: (a -> Bool) -> SortedList a -> SortedList Int
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(_keeping)(xs, (_map)(_coconut.operator.itemgetter((0)), (_filter)(_coconut_base_compose(_coconut.operator.itemgetter((1)), (pred, 0, False)), zip(_count(), xs))))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndices)  #225 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def _keeping(xs: SortedList[T.Any], ys: _coconut.typing.Iterable[T.Any]) -> SortedList[T.Any]:  #232 (line in Coconut source)
    """Elements that are in order, all at once only if xs was."""  #233 (line in Coconut source)
    return _coconut_tail_call_of(SortedList)(tuple(ys) if _finite(xs) else reiterable(ys))  #234 (line in Coconut source)


# Changing them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keeping)  #232 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #240 (line in Coconut source)

@_coconut_tco  #243 (line in Coconut source)
def insert(x: _coconut_typevar_A_10, xs: SortedList[_coconut_typevar_A_10]) -> SortedList[_coconut_typevar_A_10]:  #240 (line in Coconut source)
    """
    insert :: Ord a => a -> SortedList a -> SortedList a
    """  #243 (line in Coconut source)
    before, after = splitAt(_below(x, xs), xs)  #244 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(before, singleton(x), after)  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #240 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def _joined(*parts: SortedList[T.Any]) -> SortedList[T.Any]:  #248 (line in Coconut source)
    """Lists that are each no more than the next. Only the last can go on forever."""  #249 (line in Coconut source)
    return _coconut_tail_call_of(_keeping)(parts[-1], (flatten)((_map)(((lambda _coconut_obj: _coconut_obj.elements) if TYPE_CHECKING else _coconut.operator.attrgetter("elements")), parts)))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #248 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #253 (line in Coconut source)

@_coconut_tco  #257 (line in Coconut source)
def delete(x: _coconut_typevar_A_11, xs: SortedList[_coconut_typevar_A_11]) -> SortedList[_coconut_typevar_A_11]:  #253 (line in Coconut source)
    """
    delete :: Ord a => a -> SortedList a -> SortedList a
    -- deletes one occurrence of x, if there is one
    """  #257 (line in Coconut source)
    before, after = splitAt(_below(x, xs), xs)  #258 (line in Coconut source)
    if [*_coconut_iter_getitem(after.elements, _coconut.slice(None, 1)),] == [x,]:  #259 (line in Coconut source)
        return _coconut_tail_call_of(_joined)(before, drop(1, after))  #259 (line in Coconut source)
    return xs  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #253 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #262 (line in Coconut source)

@_coconut_tco  #265 (line in Coconut source)
def deleteAll(x: _coconut_typevar_A_12, xs: SortedList[_coconut_typevar_A_12]) -> SortedList[_coconut_typevar_A_12]:  #262 (line in Coconut source)
    """
    deleteAll :: Ord a => a -> SortedList a -> SortedList a
    """  #265 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(filterLT(x, xs), filterGT(x, xs))  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteAll)  #262 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #269 (line in Coconut source)

@_coconut_tco  #272 (line in Coconut source)
def take(n: int, xs: SortedList[_coconut_typevar_A_13]) -> SortedList[_coconut_typevar_A_13]:  #269 (line in Coconut source)
    """
    take :: Int -> SortedList a -> SortedList a
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(SortedList)(tuple(_coconut_iter_getitem(xs.elements, _coconut.slice(None, max(n, 0)))))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #269 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #276 (line in Coconut source)

@_coconut_tco  #279 (line in Coconut source)
def drop(n: int, xs: SortedList[_coconut_typevar_A_14]) -> SortedList[_coconut_typevar_A_14]:  #276 (line in Coconut source)
    """
    drop :: Int -> SortedList a -> SortedList a
    """  #279 (line in Coconut source)
    return _coconut_tail_call_of(_keeping)(xs, _coconut_iter_getitem(xs.elements, _coconut.slice(max(n, 0), None)))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #276 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #283 (line in Coconut source)

def splitAt(n: int, xs: SortedList[_coconut_typevar_A_15]) -> (_coconut.typing.Tuple[SortedList[_coconut_typevar_A_15], SortedList[_coconut_typevar_A_15]]):  #283 (line in Coconut source)
    """
    splitAt :: Int -> SortedList a -> (SortedList a, SortedList a)
    """  #286 (line in Coconut source)
    return (take(n, xs), drop(n, xs))  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #283 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #290 (line in Coconut source)

def span(pred: _coconut.typing.Callable[[_coconut_typevar_A_16], bool], xs: SortedList[_coconut_typevar_A_16]) -> (_coconut.typing.Tuple[SortedList[_coconut_typevar_A_16], SortedList[_coconut_typevar_A_16]]):  #290 (line in Coconut source)
    """
    span :: (a -> Bool) -> SortedList a -> (SortedList a, SortedList a)
    """  #293 (line in Coconut source)
    first = takeWhile(pred, xs)  #294 (line in Coconut source)
    return (first, drop(len(first), xs))  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #290 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #298 (line in Coconut source)

@_coconut_tco  #302 (line in Coconut source)
def takeWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_17], bool], xs: SortedList[_coconut_typevar_A_17]) -> SortedList[_coconut_typevar_A_17]:  #298 (line in Coconut source)
    """
    takeWhile :: (a -> Bool) -> SortedList a -> SortedList a
    -- (what this gives is always finished, even if xs isn't)
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(SortedList)(tuple(_takewhile(pred, xs)))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #298 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #306 (line in Coconut source)

def dropWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_18], bool], xs: SortedList[_coconut_typevar_A_18]) -> SortedList[_coconut_typevar_A_18]:  #306 (line in Coconut source)
    """
    dropWhile :: (a -> Bool) -> SortedList a -> SortedList a
    """  #309 (line in Coconut source)
    return span(pred, xs)[1]  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #306 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #313 (line in Coconut source)

def partition(pred: _coconut.typing.Callable[[_coconut_typevar_A_19], bool], xs: SortedList[_coconut_typevar_A_19]) -> (_coconut.typing.Tuple[SortedList[_coconut_typevar_A_19], SortedList[_coconut_typevar_A_19]]):  #313 (line in Coconut source)
    """
    partition :: (a -> Bool) -> SortedList a -> (SortedList a, SortedList a)
    """  #316 (line in Coconut source)
    return (filter(pred, xs), filter(lambda x: not pred(x), xs))  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #313 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #320 (line in Coconut source)

@_coconut_tco  #323 (line in Coconut source)
def filter(pred: _coconut.typing.Callable[[_coconut_typevar_A_20], bool], xs: SortedList[_coconut_typevar_A_20]) -> SortedList[_coconut_typevar_A_20]:  #320 (line in Coconut source)
    """
    filter :: (a -> Bool) -> SortedList a -> SortedList a
    """  #323 (line in Coconut source)
    return _coconut_tail_call_of(_keeping)(xs, (x for x in xs if pred(x)))  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #320 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #327 (line in Coconut source)

@_coconut_tco  #331 (line in Coconut source)
def filterLT(x: _coconut_typevar_A_21, xs: SortedList[_coconut_typevar_A_21]) -> SortedList[_coconut_typevar_A_21]:  #327 (line in Coconut source)
    """
    filterLT :: Ord a => a -> SortedList a -> SortedList a
    -- the elements that are less than x
    """  #331 (line in Coconut source)
    return _coconut_tail_call_of(take)(_below(x, xs), xs)  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterLT)  #327 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #335 (line in Coconut source)

@_coconut_tco  #338 (line in Coconut source)
def filterGT(x: _coconut_typevar_A_22, xs: SortedList[_coconut_typevar_A_22]) -> SortedList[_coconut_typevar_A_22]:  #335 (line in Coconut source)
    """
    filterGT :: Ord a => a -> SortedList a -> SortedList a
    """  #338 (line in Coconut source)
    return _coconut_tail_call_of(drop)(_up_to(x, xs), xs)  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterGT)  #335 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #342 (line in Coconut source)

@_coconut_tco  #345 (line in Coconut source)
def filterLE(x: _coconut_typevar_A_23, xs: SortedList[_coconut_typevar_A_23]) -> SortedList[_coconut_typevar_A_23]:  #342 (line in Coconut source)
    """
    filterLE :: Ord a => a -> SortedList a -> SortedList a
    """  #345 (line in Coconut source)
    return _coconut_tail_call_of(take)(_up_to(x, xs), xs)  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterLE)  #342 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #349 (line in Coconut source)

@_coconut_tco  #352 (line in Coconut source)
def filterGE(x: _coconut_typevar_A_24, xs: SortedList[_coconut_typevar_A_24]) -> SortedList[_coconut_typevar_A_24]:  #349 (line in Coconut source)
    """
    filterGE :: Ord a => a -> SortedList a -> SortedList a
    """  #352 (line in Coconut source)
    return _coconut_tail_call_of(drop)(_below(x, xs), xs)  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterGE)  #349 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #356 (line in Coconut source)

@_coconut_tco  #359 (line in Coconut source)
def nub(xs: SortedList[_coconut_typevar_A_25]) -> SortedList[_coconut_typevar_A_25]:  #356 (line in Coconut source)
    """
    nub :: Eq a => SortedList a -> SortedList a
    """  #359 (line in Coconut source)
    return _coconut_tail_call_of(_keeping)(xs, (_map)(_coconut.operator.itemgetter((0)), _groupby(xs)))  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nub)  #356 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #363 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #363 (line in Coconut source)

@_coconut_tco  #367 (line in Coconut source)
def map(func: _coconut.typing.Callable[[_coconut_typevar_A_26], _coconut_typevar_B_1], xs: SortedList[_coconut_typevar_A_26]) -> SortedList[_coconut_typevar_B_1]:  #363 (line in Coconut source)
    """
    map :: Ord b => (a -> b) -> SortedList a -> SortedList b
    -- (which has to sort them again)
    """  #367 (line in Coconut source)
    return _coconut_tail_call_of(toSortedList)((func(x) for x in xs))  #368 (line in Coconut source)


#: mapDec :: Ord b => (a -> b) -> SortedList a -> SortedList b
#: -- map, for functions that turn the order around, in Haskell; here, both are as fast
if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #363 (line in Coconut source)


mapDec = map  #373 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #376 (line in Coconut source)

@_coconut_tco  #379 (line in Coconut source)
def reverse(xs: SortedList[_coconut_typevar_A_27]) -> SortedList[Down[_coconut_typevar_A_27]]:  #376 (line in Coconut source)
    """
    reverse :: SortedList a -> SortedList (Down a)
    """  #379 (line in Coconut source)
    return _coconut_tail_call_of(SortedList)(tuple((Down(x) for x in [*xs,][::-1])))  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverse)  #376 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #383 (line in Coconut source)

@_coconut_tco  #386 (line in Coconut source)
def reverseDown(xs: SortedList[Down[_coconut_typevar_A_28]]) -> SortedList[_coconut_typevar_A_28]:  #383 (line in Coconut source)
    """
    reverseDown :: SortedList (Down a) -> SortedList a
    """  #386 (line in Coconut source)
    return _coconut_tail_call_of(SortedList)(tuple((down.getDown for down in [*xs,][::-1])))  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverseDown)  #383 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #390 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #390 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #390 (line in Coconut source)

@_coconut_tco  #397 (line in Coconut source)
def liftA2(  #390 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_29, _coconut_typevar_B_2], _coconut_typevar_C_0],  #391 (line in Coconut source)
    xs: SortedList[_coconut_typevar_A_29],  #392 (line in Coconut source)
    ys: SortedList[_coconut_typevar_B_2]  #393 (line in Coconut source)
    ) -> SortedList[_coconut_typevar_C_0]:  #394 (line in Coconut source)
    """
    liftA2 :: Ord c => (a -> b -> c) -> SortedList a -> SortedList b -> SortedList c
    """  #397 (line in Coconut source)
    return _coconut_tail_call_of(toSortedList)(_liftA2(func, [*xs,], [*ys,]))  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA2)  #390 (line in Coconut source)


@_coconut_tco  #401 (line in Coconut source)
def traverse(func: _coconut.typing.Callable[[T.Any], T.Any], xs: SortedList[T.Any]) -> T.Any:  #401 (line in Coconut source)
    """
    traverse :: (Monad m, Ord b) => (a -> m b) -> SortedList a -> m (SortedList b)
    -- starting with the largest element
    """  #405 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(toSortedList, _traverse(func, [*xs,][::-1]))  #406 (line in Coconut source)


# As sets:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverse)  #401 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #412 (line in Coconut source)

@_coconut_tco  #416 (line in Coconut source)
def intersect(xs: SortedList[_coconut_typevar_A_30], ys: SortedList[_coconut_typevar_A_30]) -> SortedList[_coconut_typevar_A_30]:  #412 (line in Coconut source)
    """
    intersect :: Ord a => SortedList a -> SortedList a -> SortedList a
    -- the elements of xs that are in ys too
    """  #416 (line in Coconut source)
    return _coconut_tail_call_of(filter)(_coconut_complex_partial(elemOrd, {1: ys}, 2, ()), xs)  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersect)  #412 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #420 (line in Coconut source)

@_coconut_tco  #424 (line in Coconut source)
def union(xs: SortedList[_coconut_typevar_A_31], ys: SortedList[_coconut_typevar_A_31]) -> SortedList[_coconut_typevar_A_31]:  #420 (line in Coconut source)
    """
    union :: Ord a => SortedList a -> SortedList a -> SortedList a
    -- xs, and one of each element that's only in ys
    """  #424 (line in Coconut source)
    return _coconut_tail_call_of(xs.__mappend__)(filter(lambda y: not elemOrd(y, xs), nub(ys)))  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #420 (line in Coconut source)


__all__ = [  #428 (line in Coconut source)
    "SortedList",  #429 (line in Coconut source)
    "toSortedList",  #430 (line in Coconut source)
    "fromSortedList",  #431 (line in Coconut source)
    "unsafeToSortedList",  #432 (line in Coconut source)
    "isSorted",  #433 (line in Coconut source)
    "singleton",  #434 (line in Coconut source)
    "repeat",  #435 (line in Coconut source)
    "replicate",  #436 (line in Coconut source)
    "unfoldr",  #437 (line in Coconut source)
    "iterate",  #438 (line in Coconut source)
    "null",  #439 (line in Coconut source)
    "uncons",  #440 (line in Coconut source)
    "elemOrd",  #441 (line in Coconut source)
    "findIndices",  #442 (line in Coconut source)
    "insert",  #443 (line in Coconut source)
    "delete",  #444 (line in Coconut source)
    "deleteAll",  #445 (line in Coconut source)
    "take",  #446 (line in Coconut source)
    "drop",  #447 (line in Coconut source)
    "splitAt",  #448 (line in Coconut source)
    "span",  #449 (line in Coconut source)
    "takeWhile",  #450 (line in Coconut source)
    "dropWhile",  #451 (line in Coconut source)
    "partition",  #452 (line in Coconut source)
    "filter",  #453 (line in Coconut source)
    "filterLT",  #454 (line in Coconut source)
    "filterGT",  #455 (line in Coconut source)
    "filterLE",  #456 (line in Coconut source)
    "filterGE",  #457 (line in Coconut source)
    "nub",  #458 (line in Coconut source)
    "map",  #459 (line in Coconut source)
    "mapDec",  #460 (line in Coconut source)
    "reverse",  #461 (line in Coconut source)
    "reverseDown",  #462 (line in Coconut source)
    "liftA2",  #463 (line in Coconut source)
    "traverse",  #464 (line in Coconut source)
    "intersect",  #465 (line in Coconut source)
    "union"]  #466 (line in Coconut source)
