#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x401d54b8

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../prelude-source/Data/IntervalSet.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.IntervalSet (from the data-interval package): sets of numbers, or
whatever else has an order, that are made of any number of intervals. Import
it qualified:

    import prelude.Data.IntervalSet as IntervalSet
    from prelude.Data.Interval import inf, operator <=..<, operator <=..<=

    free = IntervalSet.complement(IntervalSet.fromList([9 <=..< 12, 13 <=..< 17]))
    12.5 in free                                # True
    free & IntervalSet.singleton(8 <=..<= 18)   # three intervals
    IntervalSet.toList(free)

The intervals of a set never overlap or touch, so sets of the same things are
equal. | is union and & is intersection, and the arithmetic operators work on
everything that's in the sets.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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



if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #19 (line in Coconut source)
from bisect import bisect_right as _bisect_right  #20 (line in Coconut source)
from collections.abc import Sequence as _Sequence  #21 (line in Coconut source)

from prelude.base.classes import mconcat  #23 (line in Coconut source)
from prelude.base.num import FloatingNumber  #24 (line in Coconut source)
from prelude.base.show import showPrec  #25 (line in Coconut source)
import prelude.Data.Interval as I  #26 (line in Coconut source)
from prelude.Data.Interval import AnyInterval  #27 (line in Coconut source)
from prelude.Data.Interval import extended  #27 (line in Coconut source)
from prelude.Data.Interval import Interval  #27 (line in Coconut source)
from prelude.Data.Interval import _low_order  #27 (line in Coconut source)
from prelude.Data.Interval import _everything  #27 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #32 (line in Coconut source)
if TYPE_CHECKING:  #32 (line in Coconut source)
    class _coconut_data_fields_IntervalSet(_coconut.data_ops, _coconut.data_own.contains, _coconut.typing.Tuple['T.Tuple[Interval[_coconut_typevar_A_0], ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #32 (line in Coconut source)
        __match_args__ = ('intervals',)  #32 (line in Coconut source)
        def __new__(cls, intervals: 'T.Tuple[Interval[_coconut_typevar_A_0], ...]'):  #32 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #32 (line in Coconut source)
        @_coconut.property  #32 (line in Coconut source)
        def intervals(self) -> 'T.Tuple[Interval[_coconut_typevar_A_0], ...]':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    class _coconut_data_fields_IntervalSet(_coconut.NamedTuple("IntervalSet", [("intervals", 'T.Tuple[Interval[_coconut_typevar_A_0], ...]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #32 (line in Coconut source)
        __slots__ = ()  #32 (line in Coconut source)
class IntervalSet(_coconut_data_fields_IntervalSet[_coconut_typevar_A_0], FloatingNumber, _coconut.typing.Generic[_coconut_typevar_A_0]):  #32 (line in Coconut source)
    """
    data IntervalSet r
    -- made by fromList, singleton, whole, or empty; its field is its
    --  intervals, in order
    """  #37 (line in Coconut source)

    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('intervals',)  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        intervals: T.Tuple[Interval[_coconut_typevar_A_0], ...]  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (intervals,) = _coconut.data_field_getters(1)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #32 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #32 (line in Coconut source)
        __iter_getitem__ = None  #32 (line in Coconut source)

    @_coconut_tco  #39 (line in Coconut source)
    def __contains__(self, x: T.Any) -> bool:  #39 (line in Coconut source)
        return _coconut_tail_call_of(member)(x, self)  #39 (line in Coconut source)


    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #41 (line in Coconut source)
        shown = "fromList " + showPrec(11, [*self.intervals,])  #42 (line in Coconut source)
        return lambda rest: (f"({shown})" if d > 10 else shown) + rest  #43 (line in Coconut source)


    def __repr__(self) -> str:  #45 (line in Coconut source)
        return f"fromList({[*self.intervals,]!r})"  #45 (line in Coconut source)


    @staticmethod  #47 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    def __fromList__(xs: T.List[T.Any]) -> IntervalSet[T.Any]:  #48 (line in Coconut source)
        return _coconut_tail_call_of(fromList)(xs)  #48 (line in Coconut source)

    # As a lattice and a monoid:


    @_coconut_tco  #52 (line in Coconut source)
    def __or__(self, other: IntervalSet[_coconut_typevar_A_0]) -> IntervalSet[_coconut_typevar_A_0]:  #52 (line in Coconut source)
        return _coconut_tail_call_of(union)(self, other)  #52 (line in Coconut source)


    @_coconut_tco  #54 (line in Coconut source)
    def __and__(  #54 (line in Coconut source)
        self,  #55 (line in Coconut source)
        other: IntervalSet[_coconut_typevar_A_0]  #56 (line in Coconut source)
        ) -> IntervalSet[_coconut_typevar_A_0]:  #57 (line in Coconut source)
        return _coconut_tail_call_of(intersection)(self, other)  #57 (line in Coconut source)


    @_coconut_tco  #59 (line in Coconut source)
    def __invert__(self) -> IntervalSet[_coconut_typevar_A_0]:  #59 (line in Coconut source)
        return _coconut_tail_call_of(complement)(self)  #59 (line in Coconut source)


    def __bottom__(self) -> IntervalSet[_coconut_typevar_A_0]:  #61 (line in Coconut source)
        return empty  #61 (line in Coconut source)


    def __top__(self) -> IntervalSet[_coconut_typevar_A_0]:  #63 (line in Coconut source)
        return whole  #63 (line in Coconut source)


    @_coconut_tco  #65 (line in Coconut source)
    def __mappend__(self, other: IntervalSet[_coconut_typevar_A_0]) -> IntervalSet[_coconut_typevar_A_0]:  #65 (line in Coconut source)
        return _coconut_tail_call_of(union)(self, other)  #65 (line in Coconut source)


    @staticmethod  #67 (line in Coconut source)
    def __mempty__() -> IntervalSet[T.Any]:  #68 (line in Coconut source)
        return empty  #68 (line in Coconut source)

    # Arithmetic:


    @_coconut_tco  #72 (line in Coconut source)
    def __add__(self, other: T.Any) -> IntervalSet[T.Any]:  #72 (line in Coconut source)
        return _coconut_tail_call_of(_combined)((_coconut.operator.add), self, other)  #72 (line in Coconut source)


    def __radd__(self, other: T.Any) -> IntervalSet[T.Any]:  #74 (line in Coconut source)
        return self + other  #74 (line in Coconut source)


    @_coconut_tco  #76 (line in Coconut source)
    def __sub__(self, other: T.Any) -> IntervalSet[T.Any]:  #76 (line in Coconut source)
        return _coconut_tail_call_of(_combined)((_coconut_minus), self, other)  #76 (line in Coconut source)


    def __rsub__(self, other: T.Any) -> IntervalSet[T.Any]:  #78 (line in Coconut source)
        return _asSet(other) - self  #78 (line in Coconut source)


    @_coconut_tco  #80 (line in Coconut source)
    def __mul__(self, other: T.Any) -> IntervalSet[T.Any]:  #80 (line in Coconut source)
        return _coconut_tail_call_of(_combined)((_coconut.operator.mul), self, other)  #80 (line in Coconut source)


    def __rmul__(self, other: T.Any) -> IntervalSet[T.Any]:  #82 (line in Coconut source)
        return self * other  #82 (line in Coconut source)


    @_coconut_tco  #84 (line in Coconut source)
    def __truediv__(self, other: T.Any) -> IntervalSet[T.Any]:  #84 (line in Coconut source)
        return _coconut_tail_call_of(_combined)((_coconut.operator.truediv)  #84 (line in Coconut source)
            , self, delete(I.singleton(0), _asSet(other)))  #85 (line in Coconut source)


    def __rtruediv__(self, other: T.Any) -> IntervalSet[T.Any]:  #88 (line in Coconut source)
        return _asSet(other) / self  #88 (line in Coconut source)


    @_coconut_tco  #90 (line in Coconut source)
    def __neg__(self) -> IntervalSet[_coconut_typevar_A_0]:  #90 (line in Coconut source)
        return _coconut_tail_call_of(fromList)((-i for i in self.intervals))  #90 (line in Coconut source)


    @_coconut_tco  #92 (line in Coconut source)
    def __abs__(self) -> IntervalSet[_coconut_typevar_A_0]:  #92 (line in Coconut source)
        return _coconut_tail_call_of(fromList)((abs(i) for i in self.intervals))  #92 (line in Coconut source)


    @_coconut_tco  #94 (line in Coconut source)
    def __signum__(self) -> IntervalSet[T.Any]:  #94 (line in Coconut source)
        return _coconut_tail_call_of(fromList)(  #94 (line in Coconut source)
            (I.singleton(x)  #95 (line in Coconut source)
            for i in self.intervals  #96 (line in Coconut source)
            for x, part in (  #97 (line in Coconut source)
                (0, I.singleton(0)), (1, I.open(0, I.inf)), (-1, I.open(-I.inf, 0)))  #98 (line in Coconut source)
            if not I.null(i & part)))  #100 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('intervals',))  #94 (line in Coconut source)

class _Lowers(_Sequence[T.Any]):  #104 (line in Coconut source)
    """What the lower ends of sorted entries' intervals are ordered by, for bisect to look through."""  #105 (line in Coconut source)

    def __init__(self, entries: _coconut.typing.Sequence[T.Any], interval_of: _coconut.typing.Callable[[T.Any], Interval[T.Any]]) -> None:  #107 (line in Coconut source)
        self._entries = entries  # NOQA (setting up the new object)  #108 (line in Coconut source)
        self._interval_of = interval_of  # NOQA (setting up the new object)  #109 (line in Coconut source)


    def __len__(self) -> int:  #111 (line in Coconut source)
        return len(self._entries)  #111 (line in Coconut source)


    @_coconut_tco  #113 (line in Coconut source)
    def __getitem__(self, i: T.Any) -> T.Any:  #113 (line in Coconut source)
        return _coconut_tail_call_of(_low_order)(  #113 (line in Coconut source)
            self._interval_of(self._entries[i]).lower)  #114 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #113 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #113 (line in Coconut source)

@_coconut_tco  #118 (line in Coconut source)
def _starting_by(  #118 (line in Coconut source)
    end: I.Bound[T.Any],  #119 (line in Coconut source)
    entries: _coconut.typing.Sequence[T.Any],  #120 (line in Coconut source)
    interval_of: _coconut.typing.Callable[[T.Any], Interval[T.Any]]=ident  #121 (line in Coconut source)
    ) -> int:  #122 (line in Coconut source)
    """How many of the entries have intervals that start at the latest with this lower end."""  #123 (line in Coconut source)
    return _coconut_tail_call_of(_bisect_right)(_Lowers(entries, interval_of), _low_order(end))  #124 (line in Coconut source)


# Making sets:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_starting_by)  #118 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #130 (line in Coconut source)

@_coconut_tco  #133 (line in Coconut source)
def fromList(intervals: _coconut.typing.Iterable[Interval[_coconut_typevar_A_1]]) -> IntervalSet[_coconut_typevar_A_1]:  #130 (line in Coconut source)
    """
    fromList :: Ord r => [Interval r] -> IntervalSet r
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(fromAscList)(sorted(  #134 (line in Coconut source)
        (i for i in intervals if not I.null(i)), key=lambda i: _low_order(i.lower)))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #130 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #139 (line in Coconut source)

def fromAscList(intervals: _coconut.typing.Iterable[Interval[_coconut_typevar_A_2]]) -> IntervalSet[_coconut_typevar_A_2]:  #139 (line in Coconut source)
    """
    fromAscList :: Ord r => [Interval r] -> IntervalSet r
    -- for intervals that are in order already
    """  #143 (line in Coconut source)
    # each interval joined with those before it that it's connected with, of
    # which the last one before a gap is one of the set's
    joined = [*scan(  #146 (line in Coconut source)
        lambda i, j: i | j if I.isConnected(i, j) else j,  #147 (line in Coconut source)
        (i for i in intervals if not I.null(i))),]  #148 (line in Coconut source)
    return IntervalSet(tuple(  #150 (line in Coconut source)
        (i  #151 (line in Coconut source)
        for i, following in zip(joined, _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: joined[1:], lambda: (None,)))))  #152 (line in Coconut source)
        if following is None or following.lower != i.lower)))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromAscList)  #139 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #157 (line in Coconut source)

def singleton(i: Interval[_coconut_typevar_A_3]) -> IntervalSet[_coconut_typevar_A_3]:  #157 (line in Coconut source)
    """
    singleton :: Ord r => Interval r -> IntervalSet r
    """  #160 (line in Coconut source)
    return IntervalSet(() if I.null(i) else (i,))  #161 (line in Coconut source)


#: empty :: Ord r => IntervalSet r
if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #157 (line in Coconut source)


empty: IntervalSet[T.Any] = IntervalSet(())  #165 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #165 (line in Coconut source)

#: whole :: Ord r => IntervalSet r
whole: IntervalSet[T.Any] = singleton(I.whole)  #168 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #168 (line in Coconut source)


if TYPE_CHECKING:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    def _asSet(x: T.Any) -> IntervalSet[T.Any]:  #171 (line in Coconut source)

        if _coconut.isinstance(x, IntervalSet):  #173 (line in Coconut source)
            _coconut_case_x_0 = x  #173 (line in Coconut source)
            return _coconut_case_x_0  #173 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(AnyInterval, _coconut.typing.cast(AnyInterval, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #174 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #174 (line in Coconut source)
            _coconut_case_x_1 = x  #174 (line in Coconut source)
            return singleton(_coconut_case_x_1._real())  #174 (line in Coconut source)
        return singleton(I.singleton(x))  #175 (line in Coconut source)


else:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'IntervalSet[T.Any]'})  #171 (line in Coconut source)
    def _asSet(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #171 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #171 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #171 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #171 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #171 (line in Coconut source)
        if not _coconut_match_check_0:  #173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #173 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #173 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #173 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, IntervalSet):  #173 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #173 (line in Coconut source)
                    if not _coconut_match_kwargs:  #173 (line in Coconut source)
                        _coconut_match_check_0 = True  #173 (line in Coconut source)
            if _coconut_match_check_0:  #173 (line in Coconut source)
                x = _coconut_match_set_name_x  #173 (line in Coconut source)

                return x  #173 (line in Coconut source)

        if not _coconut_match_check_0:  #174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #174 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #174 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, AnyInterval):  #174 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #174 (line in Coconut source)
                    if not _coconut_match_kwargs:  #174 (line in Coconut source)
                        _coconut_match_check_0 = True  #174 (line in Coconut source)
            if _coconut_match_check_0:  #174 (line in Coconut source)
                x = _coconut_match_set_name_x  #174 (line in Coconut source)

                return _coconut_tail_call_of(singleton)(x._real())  #174 (line in Coconut source)

        if not _coconut_match_check_0:  #175 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #175 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #175 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #175 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #175 (line in Coconut source)
                if not _coconut_match_kwargs:  #175 (line in Coconut source)
                    _coconut_match_check_0 = True  #175 (line in Coconut source)
            if _coconut_match_check_0:  #175 (line in Coconut source)
                x = _coconut_match_set_name_x  #175 (line in Coconut source)

                return _coconut_tail_call_of(singleton)(I.singleton(x))  #175 (line in Coconut source)



        if _coconut_match_check_0 is False:  #171 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _asSet', _coconut_match_args, _coconut_match_kwargs)  #171 (line in Coconut source)




@_coconut_tco  #178 (line in Coconut source)
def _combined(  #178 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #179 (line in Coconut source)
    xs: T.Any,  #180 (line in Coconut source)
    ys: T.Any  #181 (line in Coconut source)
    ) -> IntervalSet[T.Any]:  #182 (line in Coconut source)
    return _coconut_tail_call_of(fromList)((func(i, j) for i in _asSet(xs).intervals for j in _asSet(ys).intervals))  #183 (line in Coconut source)


# Looking into them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_combined)  #178 (line in Coconut source)


def null(xs: IntervalSet[T.Any]) -> bool:  #189 (line in Coconut source)
    """
    null :: IntervalSet r -> Bool
    """  #192 (line in Coconut source)
    return not xs.intervals  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #189 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #196 (line in Coconut source)

def member(x: _coconut_typevar_A_4, xs: IntervalSet[_coconut_typevar_A_4]) -> bool:  #196 (line in Coconut source)
    """
    member :: Ord r => r -> IntervalSet r -> Bool
    -- (also written x in xs)
    """  #200 (line in Coconut source)
    found = _starting_by((extended(x), I.Closed()), xs.intervals)  #201 (line in Coconut source)
    return found > 0 and x in xs.intervals[found - 1]  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(member)  #196 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #205 (line in Coconut source)

def notMember(x: _coconut_typevar_A_5, xs: IntervalSet[_coconut_typevar_A_5]) -> bool:  #205 (line in Coconut source)
    """
    notMember :: Ord r => r -> IntervalSet r -> Bool
    """  #208 (line in Coconut source)
    return not member(x, xs)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notMember)  #205 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #212 (line in Coconut source)

def isSubsetOf(xs: IntervalSet[_coconut_typevar_A_6], ys: IntervalSet[_coconut_typevar_A_6]) -> bool:  #212 (line in Coconut source)
    """
    isSubsetOf :: Ord r => IntervalSet r -> IntervalSet r -> Bool
    """  #215 (line in Coconut source)
    return all(  #216 (line in Coconut source)
        (found > 0 and I.isSubsetOf(i, ys.intervals[found - 1])  #217 (line in Coconut source)
        for i in xs.intervals  #218 (line in Coconut source)
        for found in (_starting_by(i.lower, ys.intervals),)))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubsetOf)  #212 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #223 (line in Coconut source)

@_coconut_tco  #226 (line in Coconut source)
def isProperSubsetOf(xs: IntervalSet[_coconut_typevar_A_7], ys: IntervalSet[_coconut_typevar_A_7]) -> bool:  #223 (line in Coconut source)
    """
    isProperSubsetOf :: Ord r => IntervalSet r -> IntervalSet r -> Bool
    """  #226 (line in Coconut source)
    if TYPE_CHECKING:  #227 (line in Coconut source)
        return xs != ys and isSubsetOf(xs, ys)  #227 (line in Coconut source)
    else:  #227 (line in Coconut source)
        _coconut_tail_operand_0 = xs != ys  #227 (line in Coconut source)
        if not _coconut_tail_operand_0:  #227 (line in Coconut source)
            return _coconut_tail_operand_0  #227 (line in Coconut source)
        return _coconut_tail_call_of(isSubsetOf)(xs, ys)  #227 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(isProperSubsetOf)  #223 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #230 (line in Coconut source)

@_coconut_tco  #234 (line in Coconut source)
def span(xs: IntervalSet[_coconut_typevar_A_8]) -> Interval[_coconut_typevar_A_8]:  #230 (line in Coconut source)
    """
    span :: Ord r => IntervalSet r -> Interval r
    -- the smallest interval that the whole set is in
    """  #234 (line in Coconut source)
    if xs.intervals:  #237 (line in Coconut source)
        return _coconut_tail_call_of(I.interval)(xs.intervals[0].lower, xs.intervals[-1].upper)  #236 (line in Coconut source)
    return I.empty  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #230 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #242 (line in Coconut source)

def toList(xs: IntervalSet[_coconut_typevar_A_9]) -> T.List[Interval[_coconut_typevar_A_9]]:  #242 (line in Coconut source)
    """
    toList :: Ord r => IntervalSet r -> [Interval r]
    """  #245 (line in Coconut source)
    return [*xs.intervals,]  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #242 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #249 (line in Coconut source)

def toAscList(xs: IntervalSet[_coconut_typevar_A_10]) -> T.List[Interval[_coconut_typevar_A_10]]:  #249 (line in Coconut source)
    """
    toAscList :: Ord r => IntervalSet r -> [Interval r]
    """  #252 (line in Coconut source)
    return [*xs.intervals,]  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toAscList)  #249 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #256 (line in Coconut source)

def toDescList(xs: IntervalSet[_coconut_typevar_A_11]) -> T.List[Interval[_coconut_typevar_A_11]]:  #256 (line in Coconut source)
    """
    toDescList :: Ord r => IntervalSet r -> [Interval r]
    """  #259 (line in Coconut source)
    return [*reversed(xs.intervals),]  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toDescList)  #256 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #263 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #263 (line in Coconut source)

def foldr(func: _coconut.typing.Callable[[Interval[_coconut_typevar_A_12], _coconut_typevar_B_0], _coconut_typevar_B_0], z: _coconut_typevar_B_0, xs: IntervalSet[_coconut_typevar_A_12]) -> _coconut_typevar_B_0:  #263 (line in Coconut source)
    """
    foldr :: Ord r => (Interval r -> b -> b) -> b -> IntervalSet r -> b
    """  #266 (line in Coconut source)
    return reduce(lambda acc, i: func(i, acc), reversed(xs.intervals), z)  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr)  #263 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #270 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #270 (line in Coconut source)

def foldl_(func: _coconut.typing.Callable[[_coconut_typevar_B_1, Interval[_coconut_typevar_A_13]], _coconut_typevar_B_1], z: _coconut_typevar_B_1, xs: IntervalSet[_coconut_typevar_A_13]) -> _coconut_typevar_B_1:  #270 (line in Coconut source)
    """
    foldl' :: Ord r => (a -> Interval r -> a) -> a -> IntervalSet r -> a
    """  #273 (line in Coconut source)
    return reduce(func, xs.intervals, z)  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl_)  #270 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def foldMap(func: _coconut.typing.Callable[[Interval[T.Any]], T.Any], xs: IntervalSet[T.Any]) -> T.Any:  #277 (line in Coconut source)
    """
    foldMap :: (Ord r, Monoid m) => (Interval r -> m) -> IntervalSet r -> m
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of(mconcat)([func(i) for i in xs.intervals])  #281 (line in Coconut source)


# Combining them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMap)  #277 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #287 (line in Coconut source)

def complement(xs: IntervalSet[_coconut_typevar_A_14]) -> IntervalSet[_coconut_typevar_A_14]:  #287 (line in Coconut source)
    """
    complement :: Ord r => IntervalSet r -> IntervalSet r
    -- everything that isn't in it
    """  #291 (line in Coconut source)
    return IntervalSet(tuple(  #292 (line in Coconut source)
        (gap  #293 (line in Coconut source)
        for low, high in zip(_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in  #294 (line in Coconut source)
            (lambda: (_everything[0],), lambda: (_beyond(i.upper) for i in xs.intervals)))), _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in  #295 (line in Coconut source)
            (lambda: (_beyond(i.lower) for i in xs.intervals), lambda: (_everything[1],)))))  #296 (line in Coconut source)
        for gap in (I.interval(low, high),)  #298 (line in Coconut source)
        if not I.null(gap))))  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(complement)  #287 (line in Coconut source)


def _beyond(end: I.Bound[T.Any]) -> I.Bound[T.Any]:  #303 (line in Coconut source)
    """The other side of an end, as the end of what's next to it."""  #304 (line in Coconut source)
    return (end[0], I.Open() if end[1] == I.Closed() else I.Closed())  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_beyond)  #303 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #308 (line in Coconut source)

@_coconut_tco  #311 (line in Coconut source)
def insert(i: Interval[_coconut_typevar_A_15], xs: IntervalSet[_coconut_typevar_A_15]) -> IntervalSet[_coconut_typevar_A_15]:  #308 (line in Coconut source)
    """
    insert :: Ord r => Interval r -> IntervalSet r -> IntervalSet r
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of(union)(singleton(i), xs)  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #308 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #315 (line in Coconut source)

@_coconut_tco  #318 (line in Coconut source)
def delete(i: Interval[_coconut_typevar_A_16], xs: IntervalSet[_coconut_typevar_A_16]) -> IntervalSet[_coconut_typevar_A_16]:  #315 (line in Coconut source)
    """
    delete :: Ord r => Interval r -> IntervalSet r -> IntervalSet r
    """  #318 (line in Coconut source)
    return _coconut_tail_call_of(difference)(xs, singleton(i))  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #315 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #322 (line in Coconut source)

@_coconut_tco  #326 (line in Coconut source)
def union(xs: IntervalSet[_coconut_typevar_A_17], ys: IntervalSet[_coconut_typevar_A_17]) -> IntervalSet[_coconut_typevar_A_17]:  #322 (line in Coconut source)
    """
    union :: Ord r => IntervalSet r -> IntervalSet r -> IntervalSet r
    -- (also written xs | ys)
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(unions)((xs, ys))  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #322 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #330 (line in Coconut source)

@_coconut_tco  #333 (line in Coconut source)
def unions(sets: _coconut.typing.Iterable[IntervalSet[_coconut_typevar_A_18]]) -> IntervalSet[_coconut_typevar_A_18]:  #330 (line in Coconut source)
    """
    unions :: Ord r => [IntervalSet r] -> IntervalSet r
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of(fromList)((i for xs in sets for i in xs.intervals))  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unions)  #330 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #337 (line in Coconut source)

def intersection(xs: IntervalSet[_coconut_typevar_A_19], ys: IntervalSet[_coconut_typevar_A_19]) -> IntervalSet[_coconut_typevar_A_19]:  #337 (line in Coconut source)
    """
    intersection :: Ord r => IntervalSet r -> IntervalSet r -> IntervalSet r
    -- (also written xs & ys)
    """  #341 (line in Coconut source)
    # the ys that could have something in common with i are those from the last
    # one that starts before it does to the last one that starts before it ends
    return IntervalSet(tuple(  #344 (line in Coconut source)
        (both  #345 (line in Coconut source)
        for i in xs.intervals  #346 (line in Coconut source)
        for j in ys.intervals[  #347 (line in Coconut source)
            max(0, _starting_by(i.lower, ys.intervals) - 1)  #348 (line in Coconut source)
            :_starting_by((i.upper[0], I.Closed()), ys.intervals)]  #349 (line in Coconut source)
        for both in (i & j,)  #351 (line in Coconut source)
        if not I.null(both))))  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersection)  #337 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #356 (line in Coconut source)

def intersections(sets: _coconut.typing.Iterable[IntervalSet[_coconut_typevar_A_20]]) -> IntervalSet[_coconut_typevar_A_20]:  #356 (line in Coconut source)
    """
    intersections :: Ord r => [IntervalSet r] -> IntervalSet r
    """  #359 (line in Coconut source)
    return reduce(intersection, sets, whole)  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersections)  #356 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #363 (line in Coconut source)

@_coconut_tco  #366 (line in Coconut source)
def difference(xs: IntervalSet[_coconut_typevar_A_21], ys: IntervalSet[_coconut_typevar_A_21]) -> IntervalSet[_coconut_typevar_A_21]:  #363 (line in Coconut source)
    """
    difference :: Ord r => IntervalSet r -> IntervalSet r -> IntervalSet r
    """  #366 (line in Coconut source)
    return _coconut_tail_call_of(intersection)(xs, complement(ys))  #367 (line in Coconut source)


# Beside maps and sets:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(difference)  #363 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #373 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #373 (line in Coconut source)

@_coconut_tco  #379 (line in Coconut source)
def restrictMapKeysToIntervalSet(  #373 (line in Coconut source)
    m: T.Mapping[_coconut_typevar_K_0, _coconut_typevar_V_0],  #374 (line in Coconut source)
    xs: IntervalSet[_coconut_typevar_K_0]  #375 (line in Coconut source)
    ) -> T.Mapping[_coconut_typevar_K_0, _coconut_typevar_V_0]:  #376 (line in Coconut source)
    """
    restrictMapKeysToIntervalSet :: Ord k => Map k a -> IntervalSet k -> Map k a
    """  #379 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({k: v for k, v in m.items() if member(k, xs)})  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(restrictMapKeysToIntervalSet)  #373 (line in Coconut source)


_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #383 (line in Coconut source)
_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #383 (line in Coconut source)

@_coconut_tco  #389 (line in Coconut source)
def withoutMapKeysFromIntervalSet(  #383 (line in Coconut source)
    xs: IntervalSet[_coconut_typevar_K_1],  #384 (line in Coconut source)
    m: T.Mapping[_coconut_typevar_K_1, _coconut_typevar_V_1]  #385 (line in Coconut source)
    ) -> T.Mapping[_coconut_typevar_K_1, _coconut_typevar_V_1]:  #386 (line in Coconut source)
    """
    withoutMapKeysFromIntervalSet :: Ord k => IntervalSet k -> Map k a -> Map k a
    """  #389 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({k: v for k, v in m.items() if not member(k, xs)})  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withoutMapKeysFromIntervalSet)  #383 (line in Coconut source)


_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #393 (line in Coconut source)

def intersectionSetAndIntervalSet(  #393 (line in Coconut source)
    s: T.AbstractSet[_coconut_typevar_K_2],  #394 (line in Coconut source)
    xs: IntervalSet[_coconut_typevar_K_2]  #395 (line in Coconut source)
    ) -> frozenset[_coconut_typevar_K_2]:  #396 (line in Coconut source)
    """
    intersectionSetAndIntervalSet :: Ord k => Set k -> IntervalSet k -> Set k
    """  #399 (line in Coconut source)
    return frozenset((x for x in s if member(x, xs)))  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectionSetAndIntervalSet)  #393 (line in Coconut source)


_coconut_typevar_K_3 = _coconut.typing.TypeVar("_coconut_typevar_K_3", infer_variance=True)  #403 (line in Coconut source)

def differenceSetAndIntervalSet(  #403 (line in Coconut source)
    s: T.AbstractSet[_coconut_typevar_K_3],  #404 (line in Coconut source)
    xs: IntervalSet[_coconut_typevar_K_3]  #405 (line in Coconut source)
    ) -> frozenset[_coconut_typevar_K_3]:  #406 (line in Coconut source)
    """
    differenceSetAndIntervalSet :: Ord k => Set k -> IntervalSet k -> Set k
    """  #409 (line in Coconut source)
    return frozenset((x for x in s if not member(x, xs)))  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(differenceSetAndIntervalSet)  #403 (line in Coconut source)


__all__ = [  #413 (line in Coconut source)
    "IntervalSet",  #414 (line in Coconut source)
    "fromList",  #415 (line in Coconut source)
    "fromAscList",  #416 (line in Coconut source)
    "singleton",  #417 (line in Coconut source)
    "empty",  #418 (line in Coconut source)
    "whole",  #419 (line in Coconut source)
    "null",  #420 (line in Coconut source)
    "member",  #421 (line in Coconut source)
    "notMember",  #422 (line in Coconut source)
    "isSubsetOf",  #423 (line in Coconut source)
    "isProperSubsetOf",  #424 (line in Coconut source)
    "span",  #425 (line in Coconut source)
    "toList",  #426 (line in Coconut source)
    "toAscList",  #427 (line in Coconut source)
    "toDescList",  #428 (line in Coconut source)
    "foldr",  #429 (line in Coconut source)
    "foldl_",  #430 (line in Coconut source)
    "foldMap",  #431 (line in Coconut source)
    "complement",  #432 (line in Coconut source)
    "insert",  #433 (line in Coconut source)
    "delete",  #434 (line in Coconut source)
    "union",  #435 (line in Coconut source)
    "unions",  #436 (line in Coconut source)
    "intersection",  #437 (line in Coconut source)
    "intersections",  #438 (line in Coconut source)
    "difference",  #439 (line in Coconut source)
    "restrictMapKeysToIntervalSet",  #440 (line in Coconut source)
    "withoutMapKeysFromIntervalSet",  #441 (line in Coconut source)
    "intersectionSetAndIntervalSet",  #442 (line in Coconut source)
    "differenceSetAndIntervalSet"]  #443 (line in Coconut source)
