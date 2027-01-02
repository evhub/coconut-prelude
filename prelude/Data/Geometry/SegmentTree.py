#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd9708ad6

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Geometry/SegmentTree.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Geometry.SegmentTree: intervals, for combining something about all of those that a
number is in.

    shifts = [Ext(ClosedRange(8, 16), 2), Ext(ClosedRange(12, 20), 3), Ext(ClosedRange(15, 23), 1)]
    workers = fromIntervals(shift => Sum(shift.extra), shifts)
    search(13, workers)
    # Just(Sum(5))
    search(24, workers)
    # Nothing()

Each interval's value is in O(log n) places of the tree, so that only the values on the way
to a number have to be combined. Import this module qualified.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)
from bisect import bisect_left  #17 (line in Coconut source)

from prelude.base.classes import mappend  #19 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import nothing  #20 (line in Coconut source)
from prelude.Data.Ext import coreOf  #21 (line in Coconut source)
from prelude.Data.Range import isClosed  #22 (line in Coconut source)


_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #25 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    class _coconut_data_fields__Node(_coconut.typing.Tuple['int', 'int', 'Maybe[_coconut_typevar_V_0]', 'T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_0]):  #25 (line in Coconut source)
        __match_args__ = ('low', 'high', 'value', 'left', 'right')  #25 (line in Coconut source)
        def __new__(cls, low: 'int', high: 'int', value: 'Maybe[_coconut_typevar_V_0]', left: 'T.Any', right: 'T.Any'):  #25 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def low(self) -> 'int':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def high(self) -> 'int':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def value(self) -> 'Maybe[_coconut_typevar_V_0]':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def left(self) -> 'T.Any':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def right(self) -> 'T.Any':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    class _coconut_data_fields__Node(_coconut.NamedTuple("_Node", [("low", 'int'), ("high", 'int'), ("value", 'Maybe[_coconut_typevar_V_0]'), ("left", 'T.Any'), ("right", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_V_0]):  #25 (line in Coconut source)
        __slots__ = ()  #25 (line in Coconut source)
class _Node(_coconut_data_fields__Node[_coconut_typevar_V_0], _coconut.typing.Generic[_coconut_typevar_V_0]):  #25 (line in Coconut source)
    """
    The places from the low one to the high one, with what's combined about the intervals
    that are in all of them. Even places are those of a single number, and odd ones are
    what's between two of them.
    """  #30 (line in Coconut source)


    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('low', 'high', 'value', 'left', 'right')  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        low: int  #25 (line in Coconut source)
        high: int  #25 (line in Coconut source)
        value: Maybe[_coconut_typevar_V_0]  #25 (line in Coconut source)
        left: T.Any  #25 (line in Coconut source)
        right: T.Any  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (low, high, value, left, right,) = _coconut.data_field_getters(5)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('low', 'high', 'value', 'left', 'right'))  #25 (line in Coconut source)

_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #33 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    class _coconut_data_fields_SegmentTree(_coconut.typing.Tuple['T.Tuple[T.Any, ...]', '_coconut.typing.Optional[_Node[_coconut_typevar_V_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_1]):  #33 (line in Coconut source)
        __match_args__ = ('ends', 'root')  #33 (line in Coconut source)
        def __new__(cls, ends: 'T.Tuple[T.Any, ...]', root: '_coconut.typing.Optional[_Node[_coconut_typevar_V_1]]'):  #33 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def ends(self) -> 'T.Tuple[T.Any, ...]':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def root(self) -> '_coconut.typing.Optional[_Node[_coconut_typevar_V_1]]':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    class _coconut_data_fields_SegmentTree(_coconut.NamedTuple("SegmentTree", [("ends", 'T.Tuple[T.Any, ...]'), ("root", '_coconut.typing.Optional[_Node[_coconut_typevar_V_1]]')]), _coconut.typing.Generic[_coconut_typevar_V_1]):  #33 (line in Coconut source)
        __slots__ = ()  #33 (line in Coconut source)
class SegmentTree(_coconut_data_fields_SegmentTree[_coconut_typevar_V_1], _coconut.typing.Generic[_coconut_typevar_V_1]):  #33 (line in Coconut source)
    """
    data SegmentTree v r
    """  #36 (line in Coconut source)


    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('ends', 'root')  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        ends: T.Tuple[T.Any, ...]  #33 (line in Coconut source)
        root: _coconut.typing.Optional[_Node[_coconut_typevar_V_1]]  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ends, root,) = _coconut.data_field_getters(2)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ends', 'root'))  #33 (line in Coconut source)

def _place(ends: T.Tuple[T.Any, ...], x: T.Any) -> int:  #39 (line in Coconut source)
    i = bisect_left(ends, x)  #40 (line in Coconut source)
    return 2 * i if i < len(ends) and ends[i] == x else 2 * i - 1  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_place)  #39 (line in Coconut source)


def _span(ends: T.Tuple[T.Any, ...], interval: T.Any) -> (_coconut.typing.Tuple[int, int]):  #44 (line in Coconut source)
    """The first and the last place that an interval is in."""  #45 (line in Coconut source)
    r = coreOf(interval)  #46 (line in Coconut source)
    return (  #47 (line in Coconut source)
        _place(ends, r.lower.x) + (0 if isClosed(r.lower) else 1),  #48 (line in Coconut source)
        _place(ends, r.upper.x) - (0 if isClosed(r.upper) else 1))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_span)  #44 (line in Coconut source)


def _empty(low: int, high: int) -> _Node[T.Any]:  #53 (line in Coconut source)
    _coconut_where_middle_0 = (low + high) // 2  #58 (line in Coconut source)


    return (_Node(low, high, nothing, None, None)  #54 (line in Coconut source)
        if low == high  #55 (line in Coconut source)
        else _Node(low, high, nothing, _empty(low, _coconut_where_middle_0), _empty(_coconut_where_middle_0 + 1, high)))  #56 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_empty)  #53 (line in Coconut source)


_coconut_typevar_V_2 = _coconut.typing.TypeVar("_coconut_typevar_V_2", infer_variance=True)  #61 (line in Coconut source)

@_coconut_tco  #62 (line in Coconut source)
def _added(span: (_coconut.typing.Tuple[int, int]), value: _coconut_typevar_V_2, node: _Node[_coconut_typevar_V_2]) -> _Node[_coconut_typevar_V_2]:  #61 (line in Coconut source)
    a, b = span  #62 (line in Coconut source)
    if b < node.low or node.high < a:  #65 (line in Coconut source)
        return node  #65 (line in Coconut source)
    if a <= node.low and node.high <= b:  #67 (line in Coconut source)
        return _coconut_tail_call_of(node._replace)(value=mappend(node.value, Just(value)))  #66 (line in Coconut source)
    return _coconut_tail_call_of(node._replace)(  #68 (line in Coconut source)
            left=_added(span, value, node.left), right=_added(span, value, node.right))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_added)  #61 (line in Coconut source)


def createTree(ends: _coconut.typing.Iterable[T.Any]) -> SegmentTree[T.Any]:  #74 (line in Coconut source)
    """
    createTree :: NonEmpty r -> v -> SegmentTree v r
    -- without any intervals, for those that will start and end at some numbers
    """  #78 (line in Coconut source)
    places = tuple(sorted(set(ends)))  #79 (line in Coconut source)
    return SegmentTree(places, _empty(0, 2 * len(places) - 2) if places else None)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createTree)  #74 (line in Coconut source)


_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", infer_variance=True)  #83 (line in Coconut source)
_coconut_typevar_V_3 = _coconut.typing.TypeVar("_coconut_typevar_V_3", infer_variance=True)  #83 (line in Coconut source)

@_coconut_tco  #87 (line in Coconut source)
def insert(func: _coconut.typing.Callable[[_coconut_typevar_I_0], _coconut_typevar_V_3], interval: _coconut_typevar_I_0, tree: SegmentTree[_coconut_typevar_V_3]) -> SegmentTree[_coconut_typevar_V_3]:  #83 (line in Coconut source)
    """
    insert :: (Assoc v i, NumType i ~ r, Ord r, IntervalLike i) => i -> SegmentTree v r -> SegmentTree v r
    -- an interval whose ends are among those that the tree was made for
    """  #87 (line in Coconut source)
    if tree.root is None:  #90 (line in Coconut source)
        return tree  #90 (line in Coconut source)
    return _coconut_tail_call_of(tree._replace)(  #91 (line in Coconut source)
            root=_added(_span(tree.ends, interval), func(interval), tree.root))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #83 (line in Coconut source)


_coconut_typevar_I_1 = _coconut.typing.TypeVar("_coconut_typevar_I_1", infer_variance=True)  #97 (line in Coconut source)
_coconut_typevar_V_4 = _coconut.typing.TypeVar("_coconut_typevar_V_4", infer_variance=True)  #97 (line in Coconut source)

def fromIntervals(func: _coconut.typing.Callable[[_coconut_typevar_I_1], _coconut_typevar_V_4], intervals: _coconut.typing.Iterable[_coconut_typevar_I_1]) -> SegmentTree[_coconut_typevar_V_4]:  #97 (line in Coconut source)
    """
    fromIntervals :: (Ord r, Eq p, Assoc v i, IntervalLike i, Monoid v, NumType i ~ r) => (Interval p r -> i) -> NonEmpty (Interval p r) -> SegmentTree v r
    -- with a value for each interval, from any semigroup
    """  #101 (line in Coconut source)
    given = list(intervals)  #102 (line in Coconut source)
    empty: SegmentTree[_coconut_typevar_V_4] = createTree(  #103 (line in Coconut source)
        (x for i in given for r in [coreOf(i),] for x in (r.lower.x, r.upper.x)))  #104 (line in Coconut source)
    return reduce(lambda tree, i: insert(func, i, tree), given, empty)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromIntervals)  #97 (line in Coconut source)


_coconut_typevar_V_5 = _coconut.typing.TypeVar("_coconut_typevar_V_5", infer_variance=True)  #109 (line in Coconut source)

@_coconut_tco  #113 (line in Coconut source)
def stab(x: T.Any, tree: SegmentTree[_coconut_typevar_V_5]) -> T.List[_coconut_typevar_V_5]:  #109 (line in Coconut source)
    """
    stab :: Ord r => r -> SegmentTree v r -> [v]
    -- the values on the way to a number
    """  #113 (line in Coconut source)
    if tree.ends and tree.ends[0] <= x <= tree.ends[-1]:  #116 (line in Coconut source)
        return _coconut_tail_call_of(_stabbed)(_place(tree.ends, x), tree.root)  #115 (line in Coconut source)
    return []  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stab)  #109 (line in Coconut source)


if TYPE_CHECKING:  #121 (line in Coconut source)
    _coconut_typevar_V_6 = _coconut.typing.TypeVar("_coconut_typevar_V_6", infer_variance=True)  #121 (line in Coconut source)
    def _stabbed(place: int, node: _coconut.typing.Optional[_Node[_coconut_typevar_V_6]]) -> T.List[_coconut_typevar_V_6]:  #121 (line in Coconut source)

        if node is None:  #123 (line in Coconut source)
            return []  #123 (line in Coconut source)
        return [  #124 (line in Coconut source)
            *([value.x,] if (isinstance)((value := node.value), Just) else []),  #125 (line in Coconut source)
            *_stabbed(  #126 (line in Coconut source)
                place, node.left if place <= (node.low + node.high) // 2 else node.right)]  #127 (line in Coconut source)


else:  #121 (line in Coconut source)
    @_coconut_match_params('0 place, node', {"place": 'int'})  #121 (line in Coconut source)
    def _stabbed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #121 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #121 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #121 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #121 (line in Coconut source)
        if not _coconut_match_check_0:  #123 (line in Coconut source)
            if _coconut_match_args_len == 2:  #123 (line in Coconut source)
                if _coconut_match_args[1] is None:  #123 (line in Coconut source)
                    if not _coconut_match_kwargs:  #123 (line in Coconut source)
                        _coconut_match_check_0 = True  #123 (line in Coconut source)
            if _coconut_match_check_0:  #123 (line in Coconut source)

                return []  #123 (line in Coconut source)

        if not _coconut_match_check_0:  #124 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("place" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("node" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("place")  #124 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("node")  #124 (line in Coconut source)
                _coconut_match_set_name_place = _coconut_match_temp_0  #124 (line in Coconut source)
                _coconut_match_set_name_node = _coconut_match_temp_1  #124 (line in Coconut source)
                if not _coconut_match_kwargs:  #124 (line in Coconut source)
                    _coconut_match_check_0 = True  #124 (line in Coconut source)
            if _coconut_match_check_0:  #124 (line in Coconut source)
                place = _coconut_match_set_name_place  #124 (line in Coconut source)
                node = _coconut_match_set_name_node  #124 (line in Coconut source)

                return [*([value.x,] if (isinstance)((value := node.value), Just) else []),  #125 (line in Coconut source)
                    *_stabbed(  #126 (line in Coconut source)
                        place, node.left if place <= (node.low + node.high) // 2 else node.right)]  #127 (line in Coconut source)



        if _coconut_match_check_0 is False:  #121 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _stabbed[V]', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)




_coconut_typevar_V_7 = _coconut.typing.TypeVar("_coconut_typevar_V_7", infer_variance=True)  #132 (line in Coconut source)

def search(x: T.Any, tree: SegmentTree[_coconut_typevar_V_7]) -> Maybe[_coconut_typevar_V_7]:  #132 (line in Coconut source)
    """
    search :: (Ord r, Monoid v) => r -> SegmentTree v r -> v
    -- the values of all the intervals that a number is in, combined, if there are any
    """  #136 (line in Coconut source)
    return reduce(lambda found, v: mappend(found, Just(v)), stab(x, tree), T.cast(T.Any, nothing))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(search)  #132 (line in Coconut source)


__all__ = [  #140 (line in Coconut source)
    "createTree",  #141 (line in Coconut source)
    "fromIntervals",  #142 (line in Coconut source)
    "insert",  #143 (line in Coconut source)
    "search",  #144 (line in Coconut source)
    "SegmentTree",  #145 (line in Coconut source)
    "stab"]  #146 (line in Coconut source)
