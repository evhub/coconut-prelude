#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x43577920

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Geometry/Box.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Geometry.Box: axis-aligned boxes, in any dimension, and rectangles.

    boundingBoxList([Point2(3, 1), Point2(1, 5), Point2(2, 2)])
    # Box(Point2(1, 1), Point2(3, 5))
    Point2(0, 0) `inBox` Box(Point2(-1, -1), Point2(1, 1))
    # True
    horizontalLine(1) `intersect` Box(Point2(0, 0), Point2(2, 2))
    # ClosedLineSegment(Point2(0, 1), Point2(2, 1))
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.deriving import deriving  #14 (line in Coconut source)
from prelude.base.deriving import Ord  #14 (line in Coconut source)
from prelude.base.foldable import toList  #15 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.Data.Ext import coreOf  #17 (line in Coconut source)
from prelude.Data.Ext import overCore  #17 (line in Coconut source)
from prelude.Data.Geometry.Boundary import Inside  #18 (line in Coconut source)
from prelude.Data.Geometry.Boundary import OnBoundary  #18 (line in Coconut source)
from prelude.Data.Geometry.Boundary import Outside  #18 (line in Coconut source)
from prelude.Data.Geometry.Boundary import PointLocationResult  #18 (line in Coconut source)
from prelude.Data.Geometry.Directions import CardinalDirection  #24 (line in Coconut source)
from prelude.Data.Geometry.Directions import East  #24 (line in Coconut source)
from prelude.Data.Geometry.Directions import North  #24 (line in Coconut source)
from prelude.Data.Geometry.Directions import South  #24 (line in Coconut source)
from prelude.Data.Geometry.Directions import West  #24 (line in Coconut source)
from prelude.Data.Geometry.Internal import ClosedLineSegment  #31 (line in Coconut source)
from prelude.Data.Geometry.Internal import LineSegment  #31 (line in Coconut source)
from prelude.Data.Geometry.Internal import Straight  #31 (line in Coconut source)
from prelude.Data.Geometry.Internal import clippedTo  #31 (line in Coconut source)
from prelude.Data.Geometry.Point import Point  #37 (line in Coconut source)
from prelude.Data.Geometry.Point import Point2  #37 (line in Coconut source)
from prelude.Data.Geometry.Point import point  #37 (line in Coconut source)
from prelude.Data.Geometry.Vector import quotient  #38 (line in Coconut source)
from prelude.Data.Geometry.Vector import vectorFromList  #38 (line in Coconut source)
from prelude.Data.Intersection import NoIntersection  #39 (line in Coconut source)
from prelude.Data.Range import ClosedRange  #40 (line in Coconut source)
from prelude.Data.Range import Range  #40 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #44 (line in Coconut source)
if TYPE_CHECKING:  #44 (line in Coconut source)
    class _coconut_data_fields_Box(_coconut.typing.Tuple['_coconut_typevar_P_0', '_coconut_typevar_P_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_0]):  #44 (line in Coconut source)
        __match_args__ = ('minPoint', 'maxPoint')  #44 (line in Coconut source)
        def __new__(cls, minPoint: '_coconut_typevar_P_0', maxPoint: '_coconut_typevar_P_0'):  #44 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #44 (line in Coconut source)
        @_coconut.property  #44 (line in Coconut source)
        def minPoint(self) -> '_coconut_typevar_P_0':  #44 (line in Coconut source)
            raise _coconut.NotImplementedError()  #44 (line in Coconut source)
        @_coconut.property  #44 (line in Coconut source)
        def maxPoint(self) -> '_coconut_typevar_P_0':  #44 (line in Coconut source)
            raise _coconut.NotImplementedError()  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    class _coconut_data_fields_Box(_coconut.NamedTuple("Box", [("minPoint", '_coconut_typevar_P_0'), ("maxPoint", '_coconut_typevar_P_0')]), _coconut.typing.Generic[_coconut_typevar_P_0]):  #44 (line in Coconut source)
        __slots__ = ()  #44 (line in Coconut source)
@deriving(Ord)  #43 (line in Coconut source)
class Box(_coconut_data_fields_Box[_coconut_typevar_P_0], _coconut.typing.Generic[_coconut_typevar_P_0]):  #44 (line in Coconut source)
    """
    data Box d p r = Box { _minP :: CWMin (Point d r) :+ p, _maxP :: CWMax (Point d r) :+ p }
    -- a box, from its lowest and highest corners
    """  #48 (line in Coconut source)

    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('minPoint', 'maxPoint')  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        minPoint: _coconut_typevar_P_0  #44 (line in Coconut source)
        maxPoint: _coconut_typevar_P_0  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (minPoint, maxPoint,) = _coconut.data_field_getters(2)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)

    @_coconut_tco  #50 (line in Coconut source)
    def __mappend__(self, other: Box[T.Any]) -> Box[T.Any]:  #50 (line in Coconut source)
        return _coconut_tail_call_of(_around)(  #50 (line in Coconut source)
            map(coreOf, [*_corners(self), *_corners(other)]))  #51 (line in Coconut source)


    @_coconut_tco  #54 (line in Coconut source)
    def __pmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Box[T.Any]:  #54 (line in Coconut source)
        return _coconut_tail_call_of(Box)(  #54 (line in Coconut source)
            overCore(func, self.minPoint), overCore(func, self.maxPoint))  #55 (line in Coconut source)


    @_coconut_tco  #58 (line in Coconut source)
    def __boundingPoints__(self) -> _coconut.typing.Iterable[T.Any]:  #58 (line in Coconut source)
        return _coconut_tail_call_of(_corners)(self)  #58 (line in Coconut source)


    @_coconut_tco  #60 (line in Coconut source)
    def __closestTo__(self, q: T.Any) -> T.Any:  #60 (line in Coconut source)
        return _coconut_tail_call_of(point)(*(  #60 (line in Coconut source)
                max(low, min(high, x))  #62 (line in Coconut source)
                for low, x, high in zip(*map(((lambda _coconut_obj: _coconut_obj._coords()) if TYPE_CHECKING else _coconut.operator.methodcaller("_coords")), (_low(self), q, _high(self))))))  #63 (line in Coconut source)


    def sides(self) -> T.List[(_coconut.typing.Tuple[T.Any, T.Any])]:  #67 (line in Coconut source)
        """A point and a vector to the inside for each side."""  #68 (line in Coconut source)
        size = len(_low(self)._coords())  #69 (line in Coconut source)
        return [  #70 (line in Coconut source)
            (corner, vectorFromList([sign if i == j else 0 for j in range(size)]))  #71 (line in Coconut source)
            for corner, sign in ((_low(self), 1), (_high(self), -1))  #72 (line in Coconut source)
            for i in range(size)]  #73 (line in Coconut source)


    @_coconut_tco  #76 (line in Coconut source)
    def __intersect__(self, other: T.Any) -> T.Any:  #76 (line in Coconut source)
        if (isinstance)(other, Point):  #78 (line in Coconut source)
            if inBox(other, self):  #77 (line in Coconut source)
                return other  #77 (line in Coconut source)
            return _coconut_tail_call_of(NoIntersection)()  #77 (line in Coconut source)
        if (isinstance)(other, Box):  #80 (line in Coconut source)
            return _coconut_tail_call_of(_commonBox)(self, other)  #79 (line in Coconut source)
        if (isinstance)(other, Straight):  #82 (line in Coconut source)
            return _coconut_tail_call_of(clippedTo)(other, self.sides())  #81 (line in Coconut source)
        return None  #76 (line in Coconut source)


    @_coconut_tco  #86 (line in Coconut source)
    def __intersectBoundary__(self, other: T.Any) -> T.Any:  #86 (line in Coconut source)
        return _coconut_tail_call_of(onSides)(  #86 (line in Coconut source)
            other, self.sides(), (lambda p: inBox(p, self) and not insideBox(p, self)))  #87 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('minPoint', 'maxPoint'))  #86 (line in Coconut source)

Rectangle = Box  #91 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def _low(b: Box[T.Any]) -> T.Any:  #94 (line in Coconut source)
    return _coconut_tail_call_of(coreOf)(b.minPoint)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_low)  #94 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def _high(b: Box[T.Any]) -> T.Any:  #97 (line in Coconut source)
    return _coconut_tail_call_of(coreOf)(b.maxPoint)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_high)  #97 (line in Coconut source)


def _corners(b: Box[T.Any]) -> T.List[T.Any]:  #100 (line in Coconut source)
    return [b.minPoint, b.maxPoint]  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_corners)  #100 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def _around(points: _coconut.typing.Iterable[T.Any]) -> Box[T.Any]:  #103 (line in Coconut source)
    _coconut_where_given_0 = [p._coords() for p in points]  #105 (line in Coconut source)
    _coconut_where_coords_0 = _coconut_where_given_0 if len(_coconut_where_given_0) > 1 else _coconut_where_given_0 * 2  #106 (line in Coconut source)


    return _coconut_tail_call_of(Box)(point(*map(min, *_coconut_where_coords_0)), point(*map(max, *_coconut_where_coords_0)))  #104 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_around)  #103 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def _commonBox(a: Box[T.Any], b: Box[T.Any]) -> T.Any:  #109 (line in Coconut source)
    _coconut_where_low_0 = point(*map(max, _low(a)._coords(), _low(b)._coords()))  #114 (line in Coconut source)
    _coconut_where_high_0 = point(*map(min, _high(a)._coords(), _high(b)._coords()))  #115 (line in Coconut source)


    if all((x <= y for x, y in zip(_coconut_where_low_0._coords(), _coconut_where_high_0._coords()))):  #111 (line in Coconut source)
        return _coconut_tail_call_of(Box)(_coconut_where_low_0, _coconut_where_high_0)  #110 (line in Coconut source)
    return _coconut_tail_call_of(NoIntersection)()  #112 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_commonBox)  #109 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def onSides(x: T.Any, sides: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])], onBoundary: _coconut.typing.Callable[[T.Any], bool]) -> T.Any:  #118 (line in Coconut source)
    """
    What something and the boundary of something convex have in common: nothing, a point, a
    pair of them, or a line segment along one of its sides.
    """  #122 (line in Coconut source)
    if (isinstance)(x, Point):  #123 (line in Coconut source)
        if onBoundary(x):  #124 (line in Coconut source)
            return x  #124 (line in Coconut source)
        return _coconut_tail_call_of(NoIntersection)()  #124 (line in Coconut source)
    found = clippedTo(x, sides)  #125 (line in Coconut source)
    if not (isinstance)(found, LineSegment):  #126 (line in Coconut source)
        return found  #127 (line in Coconut source)
    ends = [  #128 (line in Coconut source)
        coreOf(p)  #129 (line in Coconut source)
        for p in (found.start, found.end)  #130 (line in Coconut source)
        if onBoundary(coreOf(p)) and found.__span__().has(int(p is found.end))]  #131 (line in Coconut source)
    if onBoundary(found.__span__().at(quotient(1, 2))):  #135 (line in Coconut source)
        return found  #135 (line in Coconut source)
    if not ends:  #137 (line in Coconut source)
        return _coconut_tail_call_of(NoIntersection)()  #136 (line in Coconut source)
    return ends[0] if len(ends) == 1 else tuple(ends)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onSides)  #118 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def grow(x: T.Any, b: Box[T.Any]) -> Box[T.Any]:  #144 (line in Coconut source)
    """
    grow :: (Num r, Arity d) => r -> Box d p r -> Box d p r
    -- a box that goes that much further in every direction
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(Box)(  #149 (line in Coconut source)
        overCore((lambda p: point(*(a - x for a in p._coords()))), b.minPoint),  #150 (line in Coconut source)
        overCore((lambda p: point(*(a + x for a in p._coords()))), b.maxPoint))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(grow)  #144 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def fromExtent(ranges: _coconut.typing.Iterable[Range[T.Any]]) -> Box[T.Any]:  #155 (line in Coconut source)
    """
    fromExtent :: Arity d => Vector d (Range r) -> Box d () r
    """  #158 (line in Coconut source)
    _coconut_where_given_1 = list(toList(ranges))  #160 (line in Coconut source)


    return _coconut_tail_call_of(Box)(point(*(r.lower.x for r in _coconut_where_given_1)), point(*(r.upper.x for r in _coconut_where_given_1)))  #159 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromExtent)  #155 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def fromCenter(center: T.Any, sizes: T.Any) -> Box[T.Any]:  #163 (line in Coconut source)
    """
    fromCenter :: (Arity d, Fractional r) => Point d r -> Vector d r -> Box d () r
    -- a box with its center at a point, and a size in each direction
    """  #167 (line in Coconut source)
    _coconut_where_coords_1 = coreOf(center)._coords()  #172 (line in Coconut source)
    _coconut_where_halves_0 = [quotient(w, 2) for w in toList(sizes)]  #173 (line in Coconut source)


    return _coconut_tail_call_of(Box)(  #168 (line in Coconut source)
        point(*(x - w for x, w in zip(_coconut_where_coords_1, _coconut_where_halves_0))),  #169 (line in Coconut source)
        point(*(x + w for x, w in zip(_coconut_where_coords_1, _coconut_where_halves_0))))  #170 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromCenter)  #163 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def centerPoint(b: Box[T.Any]) -> T.Any:  #176 (line in Coconut source)
    """
    centerPoint :: (Arity d, Fractional r) => Box d p r -> Point d r
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of(point)(*(quotient(x + y, 2) for x, y in zip(_low(b)._coords(), _high(b)._coords())))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(centerPoint)  #176 (line in Coconut source)


def minPoint(b: Box[T.Any]) -> T.Any:  #183 (line in Coconut source)
    """
    minPoint :: Box d p r -> Point d r :+ p
    """  #186 (line in Coconut source)
    return b.minPoint  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minPoint)  #183 (line in Coconut source)


def maxPoint(b: Box[T.Any]) -> T.Any:  #190 (line in Coconut source)
    """
    maxPoint :: Box d p r -> Point d r :+ p
    """  #193 (line in Coconut source)
    return b.maxPoint  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxPoint)  #190 (line in Coconut source)


def inBox(p: T.Any, b: Box[T.Any]) -> bool:  #197 (line in Coconut source)
    """
    inBox :: (Arity d, Ord r) => Point d r -> Box d p r -> Bool
    -- whether a point is in a box, or on its boundary
    """  #201 (line in Coconut source)
    return all(  #202 (line in Coconut source)
        (low <= x <= high  #203 (line in Coconut source)
        for low, x, high in zip(*map(((lambda _coconut_obj: _coconut_obj._coords()) if TYPE_CHECKING else _coconut.operator.methodcaller("_coords")), (_low(b), coreOf(p), _high(b))))))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inBox)  #197 (line in Coconut source)


def insideBox(p: T.Any, b: Box[T.Any]) -> bool:  #208 (line in Coconut source)
    """
    insideBox :: (Arity d, Ord r) => Point d r -> Box d p r -> Bool
    -- whether a point is in a box, and not on its boundary
    """  #212 (line in Coconut source)
    return all(  #213 (line in Coconut source)
        (low < x < high  #214 (line in Coconut source)
        for low, x, high in zip(*map(((lambda _coconut_obj: _coconut_obj._coords()) if TYPE_CHECKING else _coconut.operator.methodcaller("_coords")), (_low(b), coreOf(p), _high(b))))))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insideBox)  #208 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def inBox_(p: T.Any, b: Box[T.Any]) -> PointLocationResult:  #219 (line in Coconut source)
    """
    inBox' :: (Arity d, Ord r) => Point d r -> Box d p r -> PointLocationResult
    """  #222 (line in Coconut source)
    if insideBox(p, b):  #223 (line in Coconut source)
        return _coconut_tail_call_of(Inside)()  #223 (line in Coconut source)
    if inBox(p, b):  #223 (line in Coconut source)
        return _coconut_tail_call_of(OnBoundary)()  #223 (line in Coconut source)
    return _coconut_tail_call_of(Outside)()  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inBox_)  #219 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def extent(b: Box[T.Any]) -> T.Any:  #226 (line in Coconut source)
    """
    extent :: Arity d => Box d p r -> Vector d (Range r)
    -- the box's range in each direction
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(vectorFromList)(map(ClosedRange, _low(b)._coords(), _high(b)._coords()))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extent)  #226 (line in Coconut source)


def size(b: Box[T.Any]) -> T.Any:  #234 (line in Coconut source)
    """
    size :: (Arity d, Num r) => Box d p r -> Vector d r
    """  #237 (line in Coconut source)
    return _high(b) - _low(b)  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #234 (line in Coconut source)


def widthIn(i: int, b: Box[T.Any]) -> T.Any:  #241 (line in Coconut source)
    """
    widthIn :: Num r => Box d p r -> r
    -- the size in the ith direction, counted from 1
    """  #245 (line in Coconut source)
    return _high(b)._coords()[i - 1] - _low(b)._coords()[i - 1]  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(widthIn)  #241 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def widthIn_(i: int, b: Box[T.Any]) -> Maybe[T.Any]:  #249 (line in Coconut source)
    """
    widthIn' :: (Arity d, Num r) => Int -> Box d p r -> Maybe r
    """  #252 (line in Coconut source)
    if 1 <= i <= len(_low(b)._coords()):  #253 (line in Coconut source)
        return _coconut_tail_call_of(Just)(widthIn(i, b))  #253 (line in Coconut source)
    return nothing  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(widthIn_)  #249 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def width(b: Box[T.Any]) -> T.Any:  #256 (line in Coconut source)
    """
    width :: Num r => Rectangle p r -> r
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(widthIn)(1, b)  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(width)  #256 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def height(b: Box[T.Any]) -> T.Any:  #263 (line in Coconut source)
    """
    height :: Num r => Rectangle p r -> r
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(widthIn)(2, b)  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(height)  #263 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def boundingBox(x: T.Any) -> Box[T.Any]:  #270 (line in Coconut source)
    """
    boundingBox :: (IsBoxable g, Ord (NumType g)) => g -> Box (Dimension g) () (NumType g)
    -- the smallest box that something is in, by its `__boundingPoints__` (any things whose
    -- boxes make up its box)
    """  #275 (line in Coconut source)
    _coconut_where_shape_0 = coreOf(x)  #283 (line in Coconut source)


    if (isinstance)(_coconut_where_shape_0, Point):  #277 (line in Coconut source)
        return _coconut_tail_call_of(Box)(_coconut_where_shape_0, _coconut_where_shape_0)  #277 (line in Coconut source)
    if (isinstance)(_coconut_where_shape_0, Box):  #279 (line in Coconut source)
        return _coconut_tail_call_of(Box)(coreOf(_coconut_where_shape_0.minPoint), coreOf(_coconut_where_shape_0.maxPoint))  #279 (line in Coconut source)
    return _coconut_tail_call_of(boundingBoxList)(_coconut_where_shape_0.__boundingPoints__())  #281 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(boundingBox)  #270 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def boundingBoxList(xs: _coconut.typing.Iterable[T.Any]) -> Box[T.Any]:  #286 (line in Coconut source)
    """
    boundingBoxList :: (IsBoxable g, Foldable1 c, Ord (NumType g), Arity (Dimension g)) => c g -> Box (Dimension g) () (NumType g)
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of(_around)((p for x in xs for p in _corners(boundingBox(x))))  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boundingBoxList)  #286 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #294 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #299 (line in Coconut source)
if TYPE_CHECKING:  #294 (line in Coconut source)
    class _coconut_data_fields_Corners(_coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut_typevar_A_0', '_coconut_typevar_A_0', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #294 (line in Coconut source)
        __match_args__ = ('northWest', 'northEast', 'southEast', 'southWest')  #294 (line in Coconut source)
        def __new__(cls, northWest: '_coconut_typevar_A_0', northEast: '_coconut_typevar_A_0', southEast: '_coconut_typevar_A_0', southWest: '_coconut_typevar_A_0'):  #294 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #294 (line in Coconut source)
        @_coconut.property  #294 (line in Coconut source)
        def northWest(self) -> '_coconut_typevar_A_0':  #294 (line in Coconut source)
            raise _coconut.NotImplementedError()  #294 (line in Coconut source)
        @_coconut.property  #294 (line in Coconut source)
        def northEast(self) -> '_coconut_typevar_A_0':  #294 (line in Coconut source)
            raise _coconut.NotImplementedError()  #294 (line in Coconut source)
        @_coconut.property  #294 (line in Coconut source)
        def southEast(self) -> '_coconut_typevar_A_0':  #294 (line in Coconut source)
            raise _coconut.NotImplementedError()  #294 (line in Coconut source)
        @_coconut.property  #294 (line in Coconut source)
        def southWest(self) -> '_coconut_typevar_A_0':  #294 (line in Coconut source)
            raise _coconut.NotImplementedError()  #294 (line in Coconut source)
else:  #294 (line in Coconut source)
    class _coconut_data_fields_Corners(_coconut.NamedTuple("Corners", [("northWest", '_coconut_typevar_A_0'), ("northEast", '_coconut_typevar_A_0'), ("southEast", '_coconut_typevar_A_0'), ("southWest", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #294 (line in Coconut source)
        __slots__ = ()  #294 (line in Coconut source)
@deriving(Ord)  #293 (line in Coconut source)
class Corners(_coconut_data_fields_Corners[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #294 (line in Coconut source)
    """
    data Corners a = Corners { _northWest :: a, _northEast :: a, _southEast :: a, _southWest :: a }
    """  #297 (line in Coconut source)

    __slots__ = ()  #294 (line in Coconut source)
    _coconut_is_data = True  #294 (line in Coconut source)
    __match_args__ = ('northWest', 'northEast', 'southEast', 'southWest')  #294 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #294 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #294 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #294 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #294 (line in Coconut source)
    def __eq__(self, other):  #294 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #294 (line in Coconut source)
    def __hash__(self):  #294 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #294 (line in Coconut source)
    if not TYPE_CHECKING:  #294 (line in Coconut source)
        northWest: _coconut_typevar_A_0  #294 (line in Coconut source)
        northEast: _coconut_typevar_A_0  #294 (line in Coconut source)
        southEast: _coconut_typevar_A_0  #294 (line in Coconut source)
        southWest: _coconut_typevar_A_0  #294 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #294 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #294 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #294 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #294 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #294 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #294 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (northWest, northEast, southEast, southWest,) = _coconut.data_field_getters(4)  #294 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #294 (line in Coconut source)

    @_coconut_tco  #299 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Corners[_coconut_typevar_B_0]:  #299 (line in Coconut source)
        return _coconut_tail_call_of(Corners)(  #299 (line in Coconut source)
            func(self.northWest),  #300 (line in Coconut source)
            func(self.northEast),  #301 (line in Coconut source)
            func(self.southEast),  #302 (line in Coconut source)
            func(self.southWest))  #303 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('northWest', 'northEast', 'southEast', 'southWest'))  #299 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #308 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #313 (line in Coconut source)
if TYPE_CHECKING:  #308 (line in Coconut source)
    class _coconut_data_fields_Sides(_coconut.typing.Tuple['_coconut_typevar_A_1', '_coconut_typevar_A_1', '_coconut_typevar_A_1', '_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #308 (line in Coconut source)
        __match_args__ = ('north', 'east', 'south', 'west')  #308 (line in Coconut source)
        def __new__(cls, north: '_coconut_typevar_A_1', east: '_coconut_typevar_A_1', south: '_coconut_typevar_A_1', west: '_coconut_typevar_A_1'):  #308 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #308 (line in Coconut source)
        @_coconut.property  #308 (line in Coconut source)
        def north(self) -> '_coconut_typevar_A_1':  #308 (line in Coconut source)
            raise _coconut.NotImplementedError()  #308 (line in Coconut source)
        @_coconut.property  #308 (line in Coconut source)
        def east(self) -> '_coconut_typevar_A_1':  #308 (line in Coconut source)
            raise _coconut.NotImplementedError()  #308 (line in Coconut source)
        @_coconut.property  #308 (line in Coconut source)
        def south(self) -> '_coconut_typevar_A_1':  #308 (line in Coconut source)
            raise _coconut.NotImplementedError()  #308 (line in Coconut source)
        @_coconut.property  #308 (line in Coconut source)
        def west(self) -> '_coconut_typevar_A_1':  #308 (line in Coconut source)
            raise _coconut.NotImplementedError()  #308 (line in Coconut source)
else:  #308 (line in Coconut source)
    class _coconut_data_fields_Sides(_coconut.NamedTuple("Sides", [("north", '_coconut_typevar_A_1'), ("east", '_coconut_typevar_A_1'), ("south", '_coconut_typevar_A_1'), ("west", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #308 (line in Coconut source)
        __slots__ = ()  #308 (line in Coconut source)
@deriving(Ord)  #307 (line in Coconut source)
class Sides(_coconut_data_fields_Sides[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #308 (line in Coconut source)
    """
    data Sides a = Sides { _north :: a, _east :: a, _south :: a, _west :: a }
    """  #311 (line in Coconut source)

    __slots__ = ()  #308 (line in Coconut source)
    _coconut_is_data = True  #308 (line in Coconut source)
    __match_args__ = ('north', 'east', 'south', 'west')  #308 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #308 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #308 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #308 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #308 (line in Coconut source)
    def __eq__(self, other):  #308 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #308 (line in Coconut source)
    def __hash__(self):  #308 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #308 (line in Coconut source)
    if not TYPE_CHECKING:  #308 (line in Coconut source)
        north: _coconut_typevar_A_1  #308 (line in Coconut source)
        east: _coconut_typevar_A_1  #308 (line in Coconut source)
        south: _coconut_typevar_A_1  #308 (line in Coconut source)
        west: _coconut_typevar_A_1  #308 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #308 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #308 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #308 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #308 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #308 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #308 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (north, east, south, west,) = _coconut.data_field_getters(4)  #308 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #308 (line in Coconut source)

    @_coconut_tco  #313 (line in Coconut source)
    def __fmap__(  #313 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_1]) -> Sides[_coconut_typevar_B_1]:  #314 (line in Coconut source)
        return _coconut_tail_call_of(Sides)(  #313 (line in Coconut source)
            func(self.north), func(self.east), func(self.south), func(self.west))  #314 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('north', 'east', 'south', 'west'))  #313 (line in Coconut source)

@_coconut_tco  #318 (line in Coconut source)
def corners(r: Box[T.Any]) -> Corners[T.Any]:  #318 (line in Coconut source)
    """
    corners :: Num r => Rectangle p r -> Corners (Point 2 r :+ p)
    -- those at the top have what's extra about the highest point, if anything is
    """  #322 (line in Coconut source)
    return _coconut_tail_call_of(Corners)(  #323 (line in Coconut source)
        overCore((lambda p: Point2(_low(r).x, p.y)), r.maxPoint),  #324 (line in Coconut source)
        r.maxPoint,  #325 (line in Coconut source)
        overCore((lambda p: Point2(_high(r).x, p.y)), r.minPoint),  #326 (line in Coconut source)
        r.minPoint)  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(corners)  #318 (line in Coconut source)


if TYPE_CHECKING:  #331 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #331 (line in Coconut source)
    def cornersInDirection(d: CardinalDirection, c: Corners[_coconut_typevar_A_2]) -> (_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_A_2]):  #331 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #331 (line in Coconut source)
            if _coconut.isinstance(d, _coconut.unhandled_data_type(North, 0)[0] or North) or _coconut.isinstance(d, _coconut.unhandled_data_type(East, 0)[0] or East) or _coconut.isinstance(d, _coconut.unhandled_data_type(South, 0)[0] or South) or _coconut.isinstance(d, _coconut.unhandled_data_type(West, 0)[0] or West):  #331 (line in Coconut source)
                pass  #331 (line in Coconut source)
            else:  #331 (line in Coconut source)
                _coconut.match_must_be_total(d)  #331 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, North, 'North', 0)  # type: _coconut_matched_fields  #333 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, East, 'East', 0)  # type: _coconut_matched_fields  #339 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, South, 'South', 0)  # type: _coconut_matched_fields  #340 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, West, 'West', 0)  # type: _coconut_matched_fields  #341 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(North, _coconut.typing.cast(North, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #333 (line in Coconut source)
        if _coconut.is_instance(d, _coconut_case_instance_0):  #333 (line in Coconut source)
            """
        cornersInDirection :: CardinalDirection -> Corners p -> Two p
        -- the corners of one side, in clockwise order
        """  #337 (line in Coconut source)
            return (c.northWest, c.northEast)  #338 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(East, _coconut.typing.cast(East, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #339 (line in Coconut source)
        if _coconut.is_instance(d, _coconut_case_instance_1):  #339 (line in Coconut source)
            return (c.northEast, c.southEast)  #339 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(South, _coconut.typing.cast(South, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #340 (line in Coconut source)
        if _coconut.is_instance(d, _coconut_case_instance_2):  #340 (line in Coconut source)
            return (c.southEast, c.southWest)  #340 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(West, _coconut.typing.cast(West, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #341 (line in Coconut source)
        if _coconut.is_instance(d, _coconut_case_instance_3):  #341 (line in Coconut source)
            return (c.southWest, c.northWest)  #341 (line in Coconut source)


        raise _coconut.NotImplementedError  #331 (line in Coconut source)
else:  #331 (line in Coconut source)
    @_coconut_match_params('1 d, c', {"d": 'CardinalDirection'})  #331 (line in Coconut source)
    def cornersInDirection(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #331 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #331 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #331 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #331 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #331 (line in Coconut source)
        if not _coconut_match_check_0:  #333 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #333 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("c" in _coconut_match_kwargs)):  #333 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #333 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("c")  #333 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, North if TYPE_CHECKING or _coconut_type(North) is _coconut_type else _coconut_checkable(North)):  #333 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, North, 'North', 0)  # type: _coconut_matched_fields  #333 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_1  #333 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #333 (line in Coconut source)
                        if not _coconut_match_kwargs:  #333 (line in Coconut source)
                            _coconut_match_check_0 = True  #333 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #333 (line in Coconut source)
                        _coconut_match_check_0 = None  #333 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, North, 'North', 0, ())  #333 (line in Coconut source)
            if _coconut_match_check_0:  #333 (line in Coconut source)
                c = _coconut_match_set_name_c  #333 (line in Coconut source)

                """
        cornersInDirection :: CardinalDirection -> Corners p -> Two p
        -- the corners of one side, in clockwise order
        """  #337 (line in Coconut source)
                return (c.northWest, c.northEast)  #338 (line in Coconut source)

        if not _coconut_match_check_0:  #339 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #339 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("c" in _coconut_match_kwargs)):  #339 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #339 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("c")  #339 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, East if TYPE_CHECKING or _coconut_type(East) is _coconut_type else _coconut_checkable(East)):  #339 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_3, East, 'East', 0)  # type: _coconut_matched_fields  #339 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_4  #339 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #339 (line in Coconut source)
                        if not _coconut_match_kwargs:  #339 (line in Coconut source)
                            _coconut_match_check_0 = True  #339 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #339 (line in Coconut source)
                        _coconut_match_check_0 = None  #339 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, East, 'East', 0, ())  #339 (line in Coconut source)
            if _coconut_match_check_0:  #339 (line in Coconut source)
                c = _coconut_match_set_name_c  #339 (line in Coconut source)

                return (c.northEast, c.southEast)  #339 (line in Coconut source)

        if not _coconut_match_check_0:  #340 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #340 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("c" in _coconut_match_kwargs)):  #340 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #340 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("c")  #340 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, South if TYPE_CHECKING or _coconut_type(South) is _coconut_type else _coconut_checkable(South)):  #340 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, South, 'South', 0)  # type: _coconut_matched_fields  #340 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_7  #340 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #340 (line in Coconut source)
                        if not _coconut_match_kwargs:  #340 (line in Coconut source)
                            _coconut_match_check_0 = True  #340 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #340 (line in Coconut source)
                        _coconut_match_check_0 = None  #340 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, South, 'South', 0, ())  #340 (line in Coconut source)
            if _coconut_match_check_0:  #340 (line in Coconut source)
                c = _coconut_match_set_name_c  #340 (line in Coconut source)

                return (c.southEast, c.southWest)  #340 (line in Coconut source)

        if not _coconut_match_check_0:  #341 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #341 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("c" in _coconut_match_kwargs)):  #341 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #341 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("c")  #341 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, West if TYPE_CHECKING or _coconut_type(West) is _coconut_type else _coconut_checkable(West)):  #341 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_9, West, 'West', 0)  # type: _coconut_matched_fields  #341 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_10  #341 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #341 (line in Coconut source)
                        if not _coconut_match_kwargs:  #341 (line in Coconut source)
                            _coconut_match_check_0 = True  #341 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #341 (line in Coconut source)
                        _coconut_match_check_0 = None  #341 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, West, 'West', 0, ())  #341 (line in Coconut source)
            if _coconut_match_check_0:  #341 (line in Coconut source)
                c = _coconut_match_set_name_c  #341 (line in Coconut source)

                return (c.southWest, c.northWest)  #341 (line in Coconut source)



        if not _coconut_match_check_0:  #331 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cornersInDirection[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #331 (line in Coconut source)




sideDirections: Sides[CardinalDirection] = Sides(North(), East(), South(), West())  #344 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #344 (line in Coconut source)


@_coconut_tco  #347 (line in Coconut source)
def topSide(r: Box[T.Any]) -> LineSegment:  #347 (line in Coconut source)
    """
    topSide :: Num r => Rectangle p r -> LineSegment 2 p r
    -- from left to right
    """  #351 (line in Coconut source)
    return _coconut_tail_call_of(ClosedLineSegment)(corners(r).northWest, corners(r).northEast)  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(topSide)  #347 (line in Coconut source)


@_coconut_tco  #355 (line in Coconut source)
def bottomSide(r: Box[T.Any]) -> LineSegment:  #355 (line in Coconut source)
    """
    bottomSide :: Num r => Rectangle p r -> LineSegment 2 p r
    -- from left to right
    """  #359 (line in Coconut source)
    return _coconut_tail_call_of(ClosedLineSegment)(corners(r).southWest, corners(r).southEast)  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bottomSide)  #355 (line in Coconut source)


@_coconut_tco  #363 (line in Coconut source)
def leftSide(r: Box[T.Any]) -> LineSegment:  #363 (line in Coconut source)
    """
    leftSide :: Num r => Rectangle p r -> LineSegment 2 p r
    -- from bottom to top
    """  #367 (line in Coconut source)
    return _coconut_tail_call_of(ClosedLineSegment)(corners(r).southWest, corners(r).northWest)  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftSide)  #363 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def rightSide(r: Box[T.Any]) -> LineSegment:  #371 (line in Coconut source)
    """
    rightSide :: Num r => Rectangle p r -> LineSegment 2 p r
    -- from bottom to top
    """  #375 (line in Coconut source)
    return _coconut_tail_call_of(ClosedLineSegment)(corners(r).southEast, corners(r).northEast)  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rightSide)  #371 (line in Coconut source)


@_coconut_tco  #379 (line in Coconut source)
def sides(r: Box[T.Any]) -> Sides[LineSegment]:  #379 (line in Coconut source)
    """
    sides :: Num r => Rectangle p r -> Sides (LineSegment 2 p r)
    -- clockwise all around it
    """  #383 (line in Coconut source)
    _coconut_where_c_0 = corners(r)  #390 (line in Coconut source)


    return _coconut_tail_call_of(Sides)(*(  #384 (line in Coconut source)
            ClosedLineSegment(a, b)  #386 (line in Coconut source)
            for a, b in (cornersInDirection(d, _coconut_where_c_0) for d in sideDirections)))  #387 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sides)  #379 (line in Coconut source)


@_coconut_tco  #393 (line in Coconut source)
def sides_(r: Box[T.Any]) -> Sides[LineSegment]:  #393 (line in Coconut source)
    """
    sides' :: Num r => Rectangle p r -> Sides (LineSegment 2 p r)
    -- from left to right, and from bottom to top
    """  #397 (line in Coconut source)
    return _coconut_tail_call_of(Sides)(topSide(r), rightSide(r), bottomSide(r), leftSide(r))  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sides_)  #393 (line in Coconut source)


__all__ = [  #401 (line in Coconut source)
    "bottomSide",  #402 (line in Coconut source)
    "boundingBox",  #403 (line in Coconut source)
    "boundingBoxList",  #404 (line in Coconut source)
    "Box",  #405 (line in Coconut source)
    "centerPoint",  #406 (line in Coconut source)
    "corners",  #407 (line in Coconut source)
    "Corners",  #408 (line in Coconut source)
    "cornersInDirection",  #409 (line in Coconut source)
    "extent",  #410 (line in Coconut source)
    "fromCenter",  #411 (line in Coconut source)
    "fromExtent",  #412 (line in Coconut source)
    "grow",  #413 (line in Coconut source)
    "height",  #414 (line in Coconut source)
    "inBox",  #415 (line in Coconut source)
    "inBox_",  #416 (line in Coconut source)
    "insideBox",  #417 (line in Coconut source)
    "leftSide",  #418 (line in Coconut source)
    "maxPoint",  #419 (line in Coconut source)
    "minPoint",  #420 (line in Coconut source)
    "onSides",  #421 (line in Coconut source)
    "Rectangle",  #422 (line in Coconut source)
    "rightSide",  #423 (line in Coconut source)
    "sideDirections",  #424 (line in Coconut source)
    "Sides",  #425 (line in Coconut source)
    "sides",  #426 (line in Coconut source)
    "sides_",  #427 (line in Coconut source)
    "size",  #428 (line in Coconut source)
    "topSide",  #429 (line in Coconut source)
    "width",  #430 (line in Coconut source)
    "widthIn",  #431 (line in Coconut source)
    "widthIn_"]  #432 (line in Coconut source)
