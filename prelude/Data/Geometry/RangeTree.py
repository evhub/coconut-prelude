#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2d3a395e

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Geometry/RangeTree.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Geometry.RangeTree: points, of any dimension, for finding those that are in a box.

    points = [Point2(1, 1), Point2(2, 5), Point2(4, 2), Point2(6, 6)]
    tree = createRangeTree(points)
    search([ClosedRange(1, 4), ClosedRange(1, 4)], tree)
    # [Point2(1, 1), Point2(4, 2)]
    count([ClosedRange(1, 4), OpenRange(1, 6)], tree)
    # 2

With d dimensions, that takes time in O(log^d n), and the time to list what's found. Import
this module qualified.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

from prelude.Data.Ext import coreOf  #17 (line in Coconut source)
from prelude.Data.Geometry.Internal import firstWhere  #18 (line in Coconut source)
from prelude.Data.Range import isClosed  #19 (line in Coconut source)
from prelude.Data.Range import Range  #19 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  # a tree of the same points by the next axis  #22 (line in Coconut source)
if TYPE_CHECKING:  # a tree of the same points by the next axis  #22 (line in Coconut source)
    class _coconut_data_fields_RangeTree(_coconut.typing.Tuple['int', 'T.Tuple[_coconut_typevar_P_0, ...]', 'T.Any', 'T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_0]):  # a tree of the same points by the next axis  #22 (line in Coconut source)
        __match_args__ = ('axis', 'points', 'below', 'left', 'right')  # a tree of the same points by the next axis  #22 (line in Coconut source)
        def __new__(cls,  #22 (line in Coconut source)
            axis: 'int',  #23 (line in Coconut source)
            points: 'T.Tuple[_coconut_typevar_P_0, ...]',  #24 (line in Coconut source)
            below: 'T.Any',  # a tree of the same points by the next axis  #25 (line in Coconut source)
            left: 'T.Any',  #26 (line in Coconut source)
            right: 'T.Any'):  #27 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  # a tree of the same points by the next axis  #22 (line in Coconut source)
        @_coconut.property  # a tree of the same points by the next axis  #22 (line in Coconut source)
        def axis(self) -> 'int':  # a tree of the same points by the next axis  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  # a tree of the same points by the next axis  #22 (line in Coconut source)
        @_coconut.property  # a tree of the same points by the next axis  #22 (line in Coconut source)
        def points(self) -> 'T.Tuple[_coconut_typevar_P_0, ...]':  # a tree of the same points by the next axis  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  # a tree of the same points by the next axis  #22 (line in Coconut source)
        @_coconut.property  # a tree of the same points by the next axis  #22 (line in Coconut source)
        def below(self) -> 'T.Any':  # a tree of the same points by the next axis  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  # a tree of the same points by the next axis  #22 (line in Coconut source)
        @_coconut.property  # a tree of the same points by the next axis  #22 (line in Coconut source)
        def left(self) -> 'T.Any':  # a tree of the same points by the next axis  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  # a tree of the same points by the next axis  #22 (line in Coconut source)
        @_coconut.property  # a tree of the same points by the next axis  #22 (line in Coconut source)
        def right(self) -> 'T.Any':  # a tree of the same points by the next axis  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  # a tree of the same points by the next axis  #22 (line in Coconut source)
else:  # a tree of the same points by the next axis  #22 (line in Coconut source)
    class _coconut_data_fields_RangeTree(_coconut.NamedTuple("RangeTree", [("axis", 'int'), ("points", 'T.Tuple[_coconut_typevar_P_0, ...]'), ("below", 'T.Any'), ("left", 'T.Any'), ("right", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_P_0]):  # a tree of the same points by the next axis  #22 (line in Coconut source)
        __slots__ = ()  # a tree of the same points by the next axis  #22 (line in Coconut source)
class RangeTree(_coconut_data_fields_RangeTree[_coconut_typevar_P_0], _coconut.typing.Generic[_coconut_typevar_P_0]):  # a tree of the same points by the next axis  #22 (line in Coconut source)
    """
    newtype RT i d v p r
    -- points by one of their coordinates
    """  #32 (line in Coconut source)


    __slots__ = ()  # a tree of the same points by the next axis  #22 (line in Coconut source)
    _coconut_is_data = True  # a tree of the same points by the next axis  #22 (line in Coconut source)
    __match_args__ = ('axis', 'points', 'below', 'left', 'right')  # a tree of the same points by the next axis  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # a tree of the same points by the next axis  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # a tree of the same points by the next axis  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # a tree of the same points by the next axis  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # a tree of the same points by the next axis  #22 (line in Coconut source)
    def __eq__(self, other):  # a tree of the same points by the next axis  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # a tree of the same points by the next axis  #22 (line in Coconut source)
    def __hash__(self):  # a tree of the same points by the next axis  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # a tree of the same points by the next axis  #22 (line in Coconut source)
    if not TYPE_CHECKING:  # a tree of the same points by the next axis  #22 (line in Coconut source)
        axis: int  # a tree of the same points by the next axis  #22 (line in Coconut source)
        points: T.Tuple[_coconut_typevar_P_0, ...]  # a tree of the same points by the next axis  #22 (line in Coconut source)
        below: T.Any  # a tree of the same points by the next axis  #22 (line in Coconut source)
        left: T.Any  # a tree of the same points by the next axis  #22 (line in Coconut source)
        right: T.Any  # a tree of the same points by the next axis  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # a tree of the same points by the next axis  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # a tree of the same points by the next axis  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # a tree of the same points by the next axis  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # a tree of the same points by the next axis  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # a tree of the same points by the next axis  #22 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  # a tree of the same points by the next axis  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (axis, points, below, left, right,) = _coconut.data_field_getters(5)  # a tree of the same points by the next axis  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # a tree of the same points by the next axis  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('axis', 'points', 'below', 'left', 'right'))  # a tree of the same points by the next axis  #22 (line in Coconut source)

def _at(axis: int, p: T.Any) -> T.Any:  #35 (line in Coconut source)
    return coreOf(p)._coords()[axis]  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #35 (line in Coconut source)


_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #38 (line in Coconut source)

def _created(axis: int, dimensions: int, points: T.List[_coconut_typevar_P_1]) -> RangeTree[_coconut_typevar_P_1]:  #38 (line in Coconut source)
    """A tree of points that are in order by this axis."""  #39 (line in Coconut source)
    middle = len(points) // 2  #40 (line in Coconut source)
    isLast = axis + 1 == dimensions  #41 (line in Coconut source)
    halves = [] if isLast or len(points) < 2 else [points[:middle], points[middle:]]  #42 (line in Coconut source)
    left, right = [_created(axis, dimensions, half) for half in halves] or [None, None]  #43 (line in Coconut source)
    return RangeTree(  #44 (line in Coconut source)
        axis,  #45 (line in Coconut source)
        tuple(points),  #46 (line in Coconut source)
        None  #47 (line in Coconut source)
        if isLast  #48 (line in Coconut source)
        else _created(axis + 1, dimensions, sorted(points, key=_coconut_partial(_at, axis + 1))),  #49 (line in Coconut source)
        left,  #50 (line in Coconut source)
        right)  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_created)  #38 (line in Coconut source)


_coconut_typevar_P_2 = _coconut.typing.TypeVar("_coconut_typevar_P_2", infer_variance=True)  #55 (line in Coconut source)

@_coconut_tco  #58 (line in Coconut source)
def createRangeTree(points: _coconut.typing.Iterable[_coconut_typevar_P_2]) -> _coconut.typing.Optional[RangeTree[_coconut_typevar_P_2]]:  #55 (line in Coconut source)
    """
    createRangeTree' :: (Ord r, RTMeasure v d p r) => [Point d r :+ p] -> Maybe (RT i d v p r)
    """  #58 (line in Coconut source)
    _coconut_where_given_0 = sorted(points, key=_coconut_partial(_at, 0))  #60 (line in Coconut source)


    if _coconut_where_given_0:  #59 (line in Coconut source)
        return _coconut_tail_call_of(_created)(0, len(coreOf(_coconut_where_given_0[0])._coords()), _coconut_where_given_0)  #59 (line in Coconut source)
    return None  #59 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(createRangeTree)  #55 (line in Coconut source)


_coconut_typevar_P_3 = _coconut.typing.TypeVar("_coconut_typevar_P_3", infer_variance=True)  #63 (line in Coconut source)

def toAscList(tree: _coconut.typing.Optional[RangeTree[_coconut_typevar_P_3]]) -> T.List[_coconut_typevar_P_3]:  #63 (line in Coconut source)
    """
    toAscList :: RT i d v p r -> [Point d r :+ p]
    -- the points, by their first coordinate
    """  #67 (line in Coconut source)
    return list(tree.points) if tree is not None else []  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toAscList)  #63 (line in Coconut source)


def _bounds(r: Range[T.Any], points: _coconut.typing.Sequence[T.Any], axis: int) -> (_coconut.typing.Tuple[int, int]):  #71 (line in Coconut source)
    """Where the points that are in a range start and end."""  #72 (line in Coconut source)
    low, high = r.lower.x, r.upper.x  #73 (line in Coconut source)
    return (  #74 (line in Coconut source)
        firstWhere(  #75 (line in Coconut source)
            lambda p: _at(axis, p) >= low if isClosed(r.lower) else _at(axis, p) > low, points),  #76 (line in Coconut source)
        firstWhere(  #78 (line in Coconut source)
            lambda p: _at(axis, p) > high if isClosed(r.upper) else _at(axis, p) >= high,  #79 (line in Coconut source)
            points))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bounds)  #71 (line in Coconut source)


_coconut_typevar_P_4 = _coconut.typing.TypeVar("_coconut_typevar_P_4", infer_variance=True)  #85 (line in Coconut source)

@_coconut_tco  #86 (line in Coconut source)
def _found(ranges: _coconut.typing.Sequence[Range[T.Any]], tree: RangeTree[_coconut_typevar_P_4]) -> _coconut.typing.Sequence[T.List[_coconut_typevar_P_4]]:  #85 (line in Coconut source)
    """Parts of the tree's last dimension, which together are all of the points in the box."""  #86 (line in Coconut source)
    while True:  #85 (line in Coconut source)
        low, high = _bounds(ranges[tree.axis], tree.points, tree.axis)  #87 (line in Coconut source)
        if low >= high:  #90 (line in Coconut source)
            return []  #90 (line in Coconut source)
        if tree.below is None:  #92 (line in Coconut source)
            return [list(tree.points[low:high]),]  #91 (line in Coconut source)
        if high - low == len(tree.points):  #94 (line in Coconut source)
            try:  #93 (line in Coconut source)
                _coconut_tre_check_0 = _found is _coconut_recursive_func_0  #93 (line in Coconut source)
            except _coconut.NameError:  #93 (line in Coconut source)
                _coconut_tre_check_0 = False  #93 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #93 (line in Coconut source)
                (ranges, tree,) = (ranges, tree.below,)  #93 (line in Coconut source)
                continue  #93 (line in Coconut source)
            else:  #93 (line in Coconut source)
                return _coconut_tail_call_of(_found)(ranges, tree.below)  #93 (line in Coconut source)
        return [*_found(ranges, tree.left), *_found(ranges, tree.right)]  #95 (line in Coconut source)
        return None  #85 (line in Coconut source)


_coconut_recursive_func_0 = _found  #85 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_found)  #85 (line in Coconut source)


_coconut_typevar_P_5 = _coconut.typing.TypeVar("_coconut_typevar_P_5", infer_variance=True)  #99 (line in Coconut source)

def search(ranges: _coconut.typing.Iterable[Range[T.Any]], tree: _coconut.typing.Optional[RangeTree[_coconut_typevar_P_5]]) -> T.List[_coconut_typevar_P_5]:  #99 (line in Coconut source)
    """
    search :: (Ord r, Monoid (v (Point d r :+ p)), Query i d) => Vector d (Range r) -> RT i d v p r -> v (Point d r :+ p)
    -- the points whose coordinates are each in their range
    """  #103 (line in Coconut source)
    return [] if tree is None else [p for part in _found(tuple(ranges), tree) for p in part]  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(search)  #99 (line in Coconut source)


def count(ranges: _coconut.typing.Iterable[Range[T.Any]], tree: _coconut.typing.Optional[RangeTree[T.Any]]) -> int:  #107 (line in Coconut source)
    """
    How many points search would find.
    """  #110 (line in Coconut source)
    return 0 if tree is None else sum(_coconut.map(len, _found(tuple(ranges), tree)))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #107 (line in Coconut source)


__all__ = [  #114 (line in Coconut source)
    "count",  #115 (line in Coconut source)
    "createRangeTree",  #116 (line in Coconut source)
    "RangeTree",  #117 (line in Coconut source)
    "search",  #118 (line in Coconut source)
    "toAscList"]  #119 (line in Coconut source)
