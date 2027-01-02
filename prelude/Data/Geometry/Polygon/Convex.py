#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xee00f3fd

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/Geometry/Polygon/Convex.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Geometry.Polygon.Convex: convex polygons, where some things can be found faster than in
others: whether a point is inside takes a number of steps that's logarithmic in its size.

    square = ConvexPolygon(
        fromPoints([Point2(0, 0), Point2(2, 0), Point2(2, 2), Point2(0, 2)])
    )
    extremes(Vector2(1, 2), square)
    # (Point2(0, 0), Point2(2, 2))
    Point2(1, 1) `inConvex` square
    # Inside()
    diametralPair(square)
    # (Point2(0, 0), Point2(2, 2))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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

from prelude.base.classes import pure  #18 (line in Coconut source)
from prelude.base.do_notation import do  #19 (line in Coconut source)
from prelude.Control.Monad.Random import Rand  #20 (line in Coconut source)
from prelude.Control.Monad.Random import getRandomR  #20 (line in Coconut source)
from prelude.Data.Ext import Ext  #21 (line in Coconut source)
from prelude.Data.Ext import coreOf  #21 (line in Coconut source)
from prelude.Data.Geometry.Ball import exactSqrt  #22 (line in Coconut source)
from prelude.Data.Geometry.Boundary import Inside  #23 (line in Coconut source)
from prelude.Data.Geometry.Boundary import OnBoundary  #23 (line in Coconut source)
from prelude.Data.Geometry.Boundary import Outside  #23 (line in Coconut source)
from prelude.Data.Geometry.Boundary import PointLocationResult  #23 (line in Coconut source)
from prelude.Data.Geometry.Internal import ClosedLineSegment  #29 (line in Coconut source)
from prelude.Data.Geometry.Internal import LineSegment  #29 (line in Coconut source)
from prelude.Data.Geometry.Internal import Straight  #29 (line in Coconut source)
from prelude.Data.Geometry.Internal import clippedTo  #29 (line in Coconut source)
from prelude.Data.Geometry.Point import Point  #35 (line in Coconut source)
from prelude.Data.Geometry.Point import Point2  #35 (line in Coconut source)
from prelude.Data.Geometry.Point import origin  #35 (line in Coconut source)
from prelude.Data.Geometry.Point import sortAround  #35 (line in Coconut source)
from prelude.Data.Geometry.Point import squaredEuclideanDist  #35 (line in Coconut source)
from prelude.Data.Geometry.Point import turn  #35 (line in Coconut source)
from prelude.Data.Geometry.Box import onSides  #43 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import Polygon  #44 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import SimplePolygon  #44 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import centroid  #44 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import isSimple  #44 (line in Coconut source)
from prelude.Data.Geometry.Vector import V2  #50 (line in Coconut source)
from prelude.Data.Geometry.Vector import quotient  #50 (line in Coconut source)
from prelude.Data.Intersection import NoIntersection  #51 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #54 (line in Coconut source)
if TYPE_CHECKING:  #54 (line in Coconut source)
    class _coconut_data_fields_ConvexPolygon(_coconut.typing.Tuple['Polygon[_coconut_typevar_P_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_0]):  #54 (line in Coconut source)
        __match_args__ = ('simplePolygon',)  #54 (line in Coconut source)
        def __new__(cls, simplePolygon: 'Polygon[_coconut_typevar_P_0]'):  #54 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #54 (line in Coconut source)
        @_coconut.property  #54 (line in Coconut source)
        def simplePolygon(self) -> 'Polygon[_coconut_typevar_P_0]':  #54 (line in Coconut source)
            raise _coconut.NotImplementedError()  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    class _coconut_data_fields_ConvexPolygon(_coconut.NamedTuple("ConvexPolygon", [("simplePolygon", 'Polygon[_coconut_typevar_P_0]')]), _coconut.typing.Generic[_coconut_typevar_P_0]):  #54 (line in Coconut source)
        __slots__ = ()  #54 (line in Coconut source)
class ConvexPolygon(_coconut_data_fields_ConvexPolygon[_coconut_typevar_P_0], _coconut.typing.Generic[_coconut_typevar_P_0]):  #54 (line in Coconut source)
    """
    newtype ConvexPolygon p r = ConvexPolygon { _simplePolygon :: SimplePolygon p r }
    -- a polygon that's convex, and where no three points are on a line, which isn't checked
    """  #58 (line in Coconut source)

    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('simplePolygon',)  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        simplePolygon: Polygon[_coconut_typevar_P_0]  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (simplePolygon,) = _coconut.data_field_getters(1)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

    @_coconut_tco  #60 (line in Coconut source)
    def _rings(self) -> _coconut.typing.Sequence[T.Tuple[_coconut_typevar_P_0, ...]]:  #60 (line in Coconut source)
        return _coconut_tail_call_of(self.simplePolygon._rings)()  #60 (line in Coconut source)


    @_coconut_tco  #62 (line in Coconut source)
    def _sides(self) -> T.List[(_coconut.typing.Tuple[T.Any, T.Any])]:  #62 (line in Coconut source)
        return _coconut_tail_call_of(self.simplePolygon._sides)()  #62 (line in Coconut source)


    @_coconut_tco  #64 (line in Coconut source)
    def edges(self) -> T.List[LineSegment]:  #64 (line in Coconut source)
        return _coconut_tail_call_of(self.simplePolygon.edges)()  #64 (line in Coconut source)


    def sides(self) -> T.List[(_coconut.typing.Tuple[T.Any, T.Any])]:  #66 (line in Coconut source)
        return [(a, V2(a.y - b.y, b.x - a.x)) for a, b in self._sides()]  #67 (line in Coconut source)


    def __pmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> ConvexPolygon[T.Any]:  #70 (line in Coconut source)
        return ConvexPolygon(  #70 (line in Coconut source)
            self.simplePolygon.__pmap__(func))  #71 (line in Coconut source)


    def __boundingPoints__(self) -> _coconut.typing.Iterable[T.Any]:  #74 (line in Coconut source)
        return self._rings()[0]  #74 (line in Coconut source)


    @_coconut_tco  #76 (line in Coconut source)
    def __closestTo__(self, q: T.Any) -> T.Any:  #76 (line in Coconut source)
        return _coconut_tail_call_of(self.simplePolygon.__closestTo__)(q)  #76 (line in Coconut source)


    @_coconut_tco  #78 (line in Coconut source)
    def __intersect__(self, other: T.Any) -> T.Any:  #78 (line in Coconut source)
        if (isinstance)(other, Point):  #80 (line in Coconut source)
            if inConvex(other, self) != Outside():  #79 (line in Coconut source)
                return other  #79 (line in Coconut source)
            return _coconut_tail_call_of(NoIntersection)()  #79 (line in Coconut source)
        if (isinstance)(other, Straight):  #82 (line in Coconut source)
            return _coconut_tail_call_of(clippedTo)(other, self.sides())  #81 (line in Coconut source)
        return None  #78 (line in Coconut source)


    @_coconut_tco  #86 (line in Coconut source)
    def __intersectBoundary__(self, other: T.Any) -> T.Any:  #86 (line in Coconut source)
        return _coconut_tail_call_of(onSides)(  #86 (line in Coconut source)
            other, self.sides(), (lambda p: inConvex(p, self) == OnBoundary()))  #87 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('simplePolygon',))  #86 (line in Coconut source)

_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #91 (line in Coconut source)

def _pointsOf(p: ConvexPolygon[_coconut_typevar_P_1]) -> T.Tuple[_coconut_typevar_P_1, ...]:  #91 (line in Coconut source)
    return p.simplePolygon._rings()[0]  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pointsOf)  #91 (line in Coconut source)


_coconut_typevar_P_2 = _coconut.typing.TypeVar("_coconut_typevar_P_2", infer_variance=True)  #94 (line in Coconut source)

@_coconut_tco  #98 (line in Coconut source)
def convexPolygon(polygon: Polygon[_coconut_typevar_P_2]) -> ConvexPolygon[_coconut_typevar_P_2]:  #94 (line in Coconut source)
    """
    convexPolygon :: (Ord r, Num r, Show r, Show p) => Polygon t p r -> ConvexPolygon p r
    -- the convex hull of a polygon
    """  #98 (line in Coconut source)
    from prelude.Algorithms.Geometry.ConvexHull import convexHull as _coconut_where_convexHull_0  #100 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_convexHull_0)(polygon._rings()[0])  #99 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(convexPolygon)  #94 (line in Coconut source)


def isConvex(polygon: Polygon[T.Any]) -> bool:  #103 (line in Coconut source)
    """
    isConvex :: (Ord r, Num r) => SimplePolygon p r -> Bool
    -- whether a polygon is convex, without any angles of 180 degrees
    """  #107 (line in Coconut source)
    _coconut_where_ring_0 = polygon._rings()[0]  #112 (line in Coconut source)


    return all(  #108 (line in Coconut source)
        (turn(_coconut_where_ring_0[i - 1], _coconut_where_ring_0[i], _coconut_where_ring_0[(i + 1) % len(_coconut_where_ring_0)]) > 0  #109 (line in Coconut source)
        for i in range(len(_coconut_where_ring_0))))  #110 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(isConvex)  #103 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def verifyConvex(polygon: ConvexPolygon[T.Any]) -> bool:  #115 (line in Coconut source)
    """
    verifyConvex :: (Ord r, Num r) => ConvexPolygon p r -> Bool
    """  #118 (line in Coconut source)
    if TYPE_CHECKING:  #119 (line in Coconut source)
        return isConvex(polygon.simplePolygon) and isSimple(polygon.simplePolygon)  #119 (line in Coconut source)
    else:  #119 (line in Coconut source)
        _coconut_tail_operand_0 = isConvex(polygon.simplePolygon)  #119 (line in Coconut source)
        if not _coconut_tail_operand_0:  #119 (line in Coconut source)
            return _coconut_tail_operand_0  #119 (line in Coconut source)
        return _coconut_tail_call_of(isSimple)(polygon.simplePolygon)  #119 (line in Coconut source)



# The farthest points, and tangents


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verifyConvex)  #115 (line in Coconut source)


_coconut_typevar_P_3 = _coconut.typing.TypeVar("_coconut_typevar_P_3", infer_variance=True)  #125 (line in Coconut source)

def extremes(u: T.Any, polygon: ConvexPolygon[_coconut_typevar_P_3]) -> (_coconut.typing.Tuple[_coconut_typevar_P_3, _coconut_typevar_P_3]):  #125 (line in Coconut source)
    """
    extremes :: (Num r, Ord r) => Vector 2 r -> ConvexPolygon p r -> (Point 2 r :+ p, Point 2 r :+ p)
    -- the points that are the least and the most far in a direction
    """  #129 (line in Coconut source)
    return (maxInDirection(-u, polygon), maxInDirection(u, polygon))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extremes)  #125 (line in Coconut source)


_coconut_typevar_P_4 = _coconut.typing.TypeVar("_coconut_typevar_P_4", infer_variance=True)  #133 (line in Coconut source)

def maxInDirection(u: T.Any, polygon: ConvexPolygon[_coconut_typevar_P_4]) -> _coconut_typevar_P_4:  #133 (line in Coconut source)
    """
    maxInDirection :: (Num r, Ord r) => Vector 2 r -> ConvexPolygon p r -> Point 2 r :+ p
    """  #136 (line in Coconut source)
    return max(_pointsOf(polygon), key=(lambda p: u.x * coreOf(p).x + u.y * coreOf(p).y))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxInDirection)  #133 (line in Coconut source)


_coconut_typevar_P_5 = _coconut.typing.TypeVar("_coconut_typevar_P_5", infer_variance=True)  #140 (line in Coconut source)

@_coconut_tco  #145 (line in Coconut source)
def leftTangent(polygon: ConvexPolygon[_coconut_typevar_P_5], q: T.Any) -> _coconut_typevar_P_5:  #140 (line in Coconut source)
    """
    leftTangent :: (Ord r, Num r) => ConvexPolygon p r -> Point 2 r -> Point 2 r :+ p
    -- the point where a line from a point that's outside touches the polygon, so that all of
    -- it is to the right of that line
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(_tangent)(-1, polygon, q)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftTangent)  #140 (line in Coconut source)


_coconut_typevar_P_6 = _coconut.typing.TypeVar("_coconut_typevar_P_6", infer_variance=True)  #149 (line in Coconut source)

@_coconut_tco  #152 (line in Coconut source)
def rightTangent(polygon: ConvexPolygon[_coconut_typevar_P_6], q: T.Any) -> _coconut_typevar_P_6:  #149 (line in Coconut source)
    """
    rightTangent :: (Ord r, Num r) => ConvexPolygon p r -> Point 2 r -> Point 2 r :+ p
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(_tangent)(1, polygon, q)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rightTangent)  #149 (line in Coconut source)


_coconut_typevar_P_7 = _coconut.typing.TypeVar("_coconut_typevar_P_7", infer_variance=True)  #156 (line in Coconut source)

def _tangent(side: int, polygon: ConvexPolygon[_coconut_typevar_P_7], q: T.Any) -> _coconut_typevar_P_7:  #156 (line in Coconut source)
    return reduce(  #156 (line in Coconut source)
        lambda p, r: r if side * turn(q, p, r) < 0 else p, _pointsOf(polygon))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tangent)  #156 (line in Coconut source)


_coconut_typevar_P_8 = _coconut.typing.TypeVar("_coconut_typevar_P_8", infer_variance=True)  #161 (line in Coconut source)

def _startingAt(ring: _coconut.typing.Sequence[_coconut_typevar_P_8], best: _coconut.typing.Callable[[_coconut.typing.Iterable[T.Any]], T.Any], key: _coconut.typing.Callable[[T.Any], T.Any]) -> T.List[_coconut_typevar_P_8]:  #161 (line in Coconut source)
    i = best(((key(coreOf(p)), i) for i, p in enumerate(ring)))[1]  #162 (line in Coconut source)
    return [*ring[i:], *ring[:i]]  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_startingAt)  #161 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def _touching(  #166 (line in Coconut source)
    side: int,  #167 (line in Coconut source)
    left: T.List[T.Any],  #168 (line in Coconut source)
    right: T.List[T.Any],  #169 (line in Coconut source)
    i: int=0,  #170 (line in Coconut source)
    j: int=0) -> (  #171 (line in Coconut source)
    _coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, T.List[T.Any]]), (_coconut.typing.Tuple[T.Any, T.List[T.Any]])]):  #172 (line in Coconut source)
    """
    The line segment that touches two convex chains, which both go away from each other, with
    everything on one side of it, and what comes after each of its ends.
    """  #176 (line in Coconut source)
    while True:  #166 (line in Coconut source)
        l, r = left[i], right[j]  #177 (line in Coconut source)
        if j + 1 < len(right) and side * turn(l, r, right[j + 1]) <= 0:  #180 (line in Coconut source)
            try:  #179 (line in Coconut source)
                _coconut_tre_check_0 = _touching is _coconut_recursive_func_0  #179 (line in Coconut source)
            except _coconut.NameError:  #179 (line in Coconut source)
                _coconut_tre_check_0 = False  #179 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #179 (line in Coconut source)
                (side, left, right, i, j,) = (side, left, right, i, j + 1,)  #179 (line in Coconut source)
                continue  #179 (line in Coconut source)
            else:  #179 (line in Coconut source)
                return _coconut_tail_call_of(_touching)(side, left, right, i, j + 1)  #179 (line in Coconut source)
        if i + 1 < len(left) and side * turn(l, r, left[i + 1]) <= 0:  #182 (line in Coconut source)
            try:  #181 (line in Coconut source)
                _coconut_tre_check_0 = _touching is _coconut_recursive_func_0  #181 (line in Coconut source)
            except _coconut.NameError:  #181 (line in Coconut source)
                _coconut_tre_check_0 = False  #181 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #181 (line in Coconut source)
                (side, left, right, i, j,) = (side, left, right, i + 1, j,)  #181 (line in Coconut source)
                continue  #181 (line in Coconut source)
            else:  #181 (line in Coconut source)
                return _coconut_tail_call_of(_touching)(side, left, right, i + 1, j)  #181 (line in Coconut source)
        return ((l, left[i + 1:]), (r, right[j + 1:]))  #183 (line in Coconut source)
        return None  #166 (line in Coconut source)


_coconut_recursive_func_0 = _touching  #166 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_touching)  #166 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def lowerTangent_(  #187 (line in Coconut source)
    left: _coconut.typing.Iterable[T.Any],  #188 (line in Coconut source)
    right: _coconut.typing.Iterable[T.Any]) -> (  #189 (line in Coconut source)
    _coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, T.List[T.Any]]), (_coconut.typing.Tuple[T.Any, T.List[T.Any]])]):  #190 (line in Coconut source)
    """
    lowerTangent' :: (Ord r, Num r, Foldable1 f) => f (Point 2 r :+ p) -> f (Point 2 r :+ p) -> Two ((Point 2 r :+ p) :+ [Point 2 r :+ p])
    -- lowerTangent of two hulls, from the left one's points starting at the rightmost one and
    -- going on clockwise, and the right one's from the leftmost one counterclockwise, with
    -- the points after those that it touches
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(_touching)(1, list(left), list(right))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lowerTangent_)  #187 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def upperTangent_(  #200 (line in Coconut source)
    left: _coconut.typing.Iterable[T.Any],  #201 (line in Coconut source)
    right: _coconut.typing.Iterable[T.Any]) -> (  #202 (line in Coconut source)
    _coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, T.List[T.Any]]), (_coconut.typing.Tuple[T.Any, T.List[T.Any]])]):  #203 (line in Coconut source)
    """
    upperTangent' :: (Ord r, Num r, Foldable1 f) => f (Point 2 r :+ p) -> f (Point 2 r :+ p) -> Two ((Point 2 r :+ p) :+ [Point 2 r :+ p])
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(_touching)(-1, list(left), list(right))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upperTangent_)  #200 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def _fromRight(p: ConvexPolygon[T.Any]) -> T.List[T.Any]:  #210 (line in Coconut source)
    return _coconut_tail_call_of(_startingAt)(  #210 (line in Coconut source)
        _pointsOf(p), max, ident)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fromRight)  #210 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def _fromLeft(p: ConvexPolygon[T.Any]) -> T.List[T.Any]:  #215 (line in Coconut source)
    return _coconut_tail_call_of(_startingAt)(  #215 (line in Coconut source)
        _pointsOf(p), min, ident)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fromLeft)  #215 (line in Coconut source)


def _backwards(xs: T.List[T.Any]) -> T.List[T.Any]:  #220 (line in Coconut source)
    return [xs[0], *reversed(xs[1:])]  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_backwards)  #220 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def lowerTangent(  #223 (line in Coconut source)
    left: ConvexPolygon[T.Any],  #224 (line in Coconut source)
    right: ConvexPolygon[T.Any]  #225 (line in Coconut source)
    ) -> LineSegment:  #226 (line in Coconut source)
    """
    lowerTangent :: (Num r, Ord r) => ConvexPolygon p r -> ConvexPolygon p r -> LineSegment 2 p r
    -- from one polygon to another that's all to the right of it, with both above it
    """  #230 (line in Coconut source)
    (_coconut_where_a_0, _coconut_where___0), (_coconut_where_b_0, _coconut_where___0) = lowerTangent_(_backwards(_fromRight(left)), _fromLeft(right))  #232 (line in Coconut source)


    return _coconut_tail_call_of(ClosedLineSegment)(_coconut_where_a_0, _coconut_where_b_0)  #231 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lowerTangent)  #223 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def upperTangent(  #235 (line in Coconut source)
    left: ConvexPolygon[T.Any],  #236 (line in Coconut source)
    right: ConvexPolygon[T.Any]  #237 (line in Coconut source)
    ) -> LineSegment:  #238 (line in Coconut source)
    """
    upperTangent :: (Num r, Ord r) => ConvexPolygon p r -> ConvexPolygon p r -> LineSegment 2 p r
    """  #241 (line in Coconut source)
    (_coconut_where_a_1, _coconut_where___1), (_coconut_where_b_1, _coconut_where___1) = upperTangent_(_fromRight(left), _backwards(_fromLeft(right)))  #243 (line in Coconut source)


    return _coconut_tail_call_of(ClosedLineSegment)(_coconut_where_a_1, _coconut_where_b_1)  #242 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(upperTangent)  #235 (line in Coconut source)


def merge(  #246 (line in Coconut source)
    left: ConvexPolygon[T.Any],  #247 (line in Coconut source)
    right: ConvexPolygon[T.Any]) -> (  #248 (line in Coconut source)
    _coconut.typing.Tuple[ConvexPolygon[T.Any], LineSegment, LineSegment]):  #249 (line in Coconut source)
    """
    merge :: (Num r, Ord r) => ConvexPolygon p r -> ConvexPolygon p r -> (ConvexPolygon p r, LineSegment 2 p r, LineSegment 2 p r)
    -- the convex hull of two polygons, the second of which is all to the right of the first,
    -- with the lower and the upper tangent
    """  #254 (line in Coconut source)
    lower, upper = lowerTangent(left, right), upperTangent(left, right)  #255 (line in Coconut source)
    return (  #256 (line in Coconut source)
        ConvexPolygon(  #257 (line in Coconut source)
            SimplePolygon([  #258 (line in Coconut source)
                    *_between(_pointsOf(right), lower.end, upper.end),  #260 (line in Coconut source)
                    *_between(_pointsOf(left), upper.start, lower.start)])),  #261 (line in Coconut source)
        lower,  #265 (line in Coconut source)
        upper)  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(merge)  #246 (line in Coconut source)


def _between(ring: _coconut.typing.Sequence[T.Any], first: T.Any, last: T.Any) -> _coconut.typing.Sequence[T.Any]:  #270 (line in Coconut source)
    i, j = ring.index(first), ring.index(last)  #271 (line in Coconut source)
    return ring[i:j + 1] if i <= j else (*ring[i:], *ring[:j + 1])  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_between)  #270 (line in Coconut source)


def _edgesFrom(ring: T.List[T.Any]) -> T.List[(_coconut.typing.Tuple[T.Any, T.Any])]:  #275 (line in Coconut source)
    return [(p, coreOf(q) - coreOf(p)) for p, q in zip(ring, [*ring[1:], ring[0]])]  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_edgesFrom)  #275 (line in Coconut source)


def minkowskiSum(  #280 (line in Coconut source)
    p: ConvexPolygon[T.Any],  #281 (line in Coconut source)
    q: ConvexPolygon[T.Any]  #282 (line in Coconut source)
    ) -> ConvexPolygon[T.Any]:  #283 (line in Coconut source)
    """
    minkowskiSum :: (Ord r, Num r) => ConvexPolygon p r -> ConvexPolygon q r -> ConvexPolygon (p, q) r
    -- everywhere that a point of one polygon goes, if it's moved by a point of the other.
    -- What's extra about its points are pairs, if the polygons' had anything
    """  #288 (line in Coconut source)
    _coconut_where__fromBelow_0 = lambda r: _edgesFrom(_startingAt(_pointsOf(r), min, (lambda c: (c.y, c.x))))  #290 (line in Coconut source)


    return ConvexPolygon(SimplePolygon(_summed(*map(_coconut_where__fromBelow_0, (p, q)))))  #289 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(minkowskiSum)  #280 (line in Coconut source)


def _summed(ps: T.List[(_coconut.typing.Tuple[T.Any, T.Any])], qs: T.List[(_coconut.typing.Tuple[T.Any, T.Any])]) -> T.List[T.Any]:  #293 (line in Coconut source)
    _coconut_where_steps_0 = [*unfold(_coconut_partial(_nextPair, ps, qs), (0, 0)), (len(ps), len(qs))]  #296 (line in Coconut source)


    return [_plus(ps[i % len(ps)][0], qs[j % len(qs)][0]) for i, j in _coconut_where_steps_0[:-1]]  #294 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_summed)  #293 (line in Coconut source)


def _nextPair(  #299 (line in Coconut source)
    ps: T.List[(_coconut.typing.Tuple[T.Any, T.Any])],  #300 (line in Coconut source)
    qs: T.List[(_coconut.typing.Tuple[T.Any, T.Any])],  #301 (line in Coconut source)
    at: (_coconut.typing.Tuple[int, int])) -> _coconut.typing.Optional[(_coconut.typing.Tuple[(_coconut.typing.Tuple[int, int]), (_coconut.typing.Tuple[int, int])])]:  #302 (line in Coconut source)
    """The edge that turns less comes first, or both at once if they're parallel."""  #304 (line in Coconut source)
    i, j = at  #305 (line in Coconut source)
    if i == len(ps) and j == len(qs):  #306 (line in Coconut source)
        return None  #307 (line in Coconut source)
    angle = (  #308 (line in Coconut source)
        -1  #309 (line in Coconut source)
        if i == len(ps)  #310 (line in Coconut source)
        else 1  #311 (line in Coconut source)
        if j == len(qs)  #312 (line in Coconut source)
        else _isBefore(ps[i][1], qs[j][1]))  #313 (line in Coconut source)
    return (at, (i + int(angle >= 0), j + int(angle <= 0)))  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nextPair)  #299 (line in Coconut source)


def _isBefore(u: T.Any, v: T.Any) -> T.Any:  #318 (line in Coconut source)
    """Positive if the angle from the x axis to u is less than that to v."""  #319 (line in Coconut source)
    halves = [int(w.y < 0 or (w.y == 0 and w.x < 0)) for w in (u, v)]  #320 (line in Coconut source)
    return halves[1] - halves[0] if halves[0] != halves[1] else u.x * v.y - u.y * v.x  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_isBefore)  #318 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def _plus(p: T.Any, q: T.Any) -> T.Any:  #324 (line in Coconut source)
    _coconut_where_moved_0 = coreOf(p) + coreOf(q).vector  #329 (line in Coconut source)


    if (isinstance)(p, Ext) and (isinstance)(q, Ext):  #326 (line in Coconut source)
        return _coconut_tail_call_of(Ext)(_coconut_where_moved_0, (p.extra, q.extra))  #325 (line in Coconut source)
    return _coconut_where_moved_0  #326 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plus)  #324 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def inConvex(q: T.Any, polygon: ConvexPolygon[T.Any]) -> PointLocationResult:  #332 (line in Coconut source)
    """
    inConvex :: (Fractional r, Ord r) => Point 2 r -> ConvexPolygon p r -> PointLocationResult
    """  #335 (line in Coconut source)
    _coconut_where_ring_1 = _pointsOf(polygon)  #337 (line in Coconut source)


    return _coconut_tail_call_of(_inFan)(coreOf(q), _coconut_where_ring_1, 1, len(_coconut_where_ring_1) - 1)  #336 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(inConvex)  #332 (line in Coconut source)


@_coconut_tco  #340 (line in Coconut source)
def _inFan(q: T.Any, ring: _coconut.typing.Sequence[T.Any], low: int, high: int) -> PointLocationResult:  #340 (line in Coconut source)
    """Looks for the triangle from the first point that a point could be in."""  #341 (line in Coconut source)
    while True:  #340 (line in Coconut source)
        if high - low > 1:  #342 (line in Coconut source)
            mid = (low + high) // 2  #343 (line in Coconut source)
            if turn(ring[0], ring[mid], q) > 0:  #346 (line in Coconut source)
                try:  #345 (line in Coconut source)
                    _coconut_tre_check_0 = _inFan is _coconut_recursive_func_1  #345 (line in Coconut source)
                except _coconut.NameError:  #345 (line in Coconut source)
                    _coconut_tre_check_0 = False  #345 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #345 (line in Coconut source)
                    (q, ring, low, high,) = (q, ring, mid, high,)  #345 (line in Coconut source)
                    continue  #345 (line in Coconut source)
                else:  #345 (line in Coconut source)
                    return _coconut_tail_call_of(_inFan)(q, ring, mid, high)  #345 (line in Coconut source)
            try:  #347 (line in Coconut source)
                _coconut_tre_check_0 = _inFan is _coconut_recursive_func_1  #347 (line in Coconut source)
            except _coconut.NameError:  #347 (line in Coconut source)
                _coconut_tre_check_0 = False  #347 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #347 (line in Coconut source)
                (q, ring, low, high,) = (q, ring, low, mid,)  #347 (line in Coconut source)
                continue  #347 (line in Coconut source)
            else:  #347 (line in Coconut source)
                return _coconut_tail_call_of(_inFan)(q, ring, low, mid)  #347 (line in Coconut source)

        turns = [  #349 (line in Coconut source)
            turn(ring[0], ring[low], q),  #350 (line in Coconut source)
            turn(ring[low], ring[high], q),  #351 (line in Coconut source)
            turn(ring[high], ring[0], q)]  #352 (line in Coconut source)
        if min(turns) < 0:  #356 (line in Coconut source)
            return _coconut_tail_call_of(Outside)()  #355 (line in Coconut source)
        if turns[1] == 0 or (  #358 (line in Coconut source)
            turns[0] == 0 and low == 1) or (  #359 (line in Coconut source)
            turns[2] == 0 and high == len(ring) - 1):  #360 (line in Coconut source)
            return _coconut_tail_call_of(OnBoundary)()  #357 (line in Coconut source)
        return _coconut_tail_call_of(Inside)()  #361 (line in Coconut source)
        return None  #340 (line in Coconut source)





_coconut_recursive_func_1 = _inFan  #340 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inFan)  #340 (line in Coconut source)


# The points that are the farthest apart
def diametralIndexPair(polygon: ConvexPolygon[T.Any]) -> (_coconut.typing.Tuple[int, int]):  #368 (line in Coconut source)
    """
    diametralIndexPair :: (Ord r, Num r) => ConvexPolygon p r -> (Int, Int)
    """  #371 (line in Coconut source)
    ring = [coreOf(p) for p in _pointsOf(polygon)]  #372 (line in Coconut source)
    size = len(ring)  #373 (line in Coconut source)
    turned = lambda i, k: _cross(  #374 (line in Coconut source)
        ring[(i + 1) % size] - ring[i], ring[(k + 1) % size] - ring[k % size])  #375 (line in Coconut source)
    opposite = [  #377 (line in Coconut source)
        *scan(lambda k, i: _stepped(_coconut_partial(turned, i), max(k, i + 1)), range(size), 1),]  #378 (line in Coconut source)
    return max((  #380 (line in Coconut source)
            (i, k % size)  #382 (line in Coconut source)
            for i, (first, last) in enumerate(zip(opposite, opposite[1:]))  #383 (line in Coconut source)
            for k in range(first, last + 1)),  #384 (line in Coconut source)
        key=(lambda ij: squaredEuclideanDist(ring[ij[0]], ring[ij[1]])))  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diametralIndexPair)  #368 (line in Coconut source)


@_coconut_tco  #390 (line in Coconut source)
def _stepped(turned: _coconut.typing.Callable[[int], T.Any], k: int) -> int:  #390 (line in Coconut source)
    """
    The farthest point from an edge, going on from k: two parallel lines, one of which goes
    through the edge, can have the polygon between them if the other goes through it.
    """  #394 (line in Coconut source)
    while True:  #390 (line in Coconut source)
        if turned(k) > 0:  #395 (line in Coconut source)
            try:  #395 (line in Coconut source)
                _coconut_tre_check_0 = _stepped is _coconut_recursive_func_2  #395 (line in Coconut source)
            except _coconut.NameError:  #395 (line in Coconut source)
                _coconut_tre_check_0 = False  #395 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #395 (line in Coconut source)
                (turned, k,) = (turned, k + 1,)  #395 (line in Coconut source)
                continue  #395 (line in Coconut source)
            else:  #395 (line in Coconut source)
                return _coconut_tail_call_of(_stepped)(turned, k + 1)  #395 (line in Coconut source)
        return k  #395 (line in Coconut source)
        return None  #390 (line in Coconut source)


_coconut_recursive_func_2 = _stepped  #390 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stepped)  #390 (line in Coconut source)


def _cross(u: T.Any, v: T.Any) -> T.Any:  #398 (line in Coconut source)
    return u.x * v.y - u.y * v.x  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cross)  #398 (line in Coconut source)


_coconut_typevar_P_9 = _coconut.typing.TypeVar("_coconut_typevar_P_9", infer_variance=True)  #401 (line in Coconut source)

def diametralPair(polygon: ConvexPolygon[_coconut_typevar_P_9]) -> (_coconut.typing.Tuple[_coconut_typevar_P_9, _coconut_typevar_P_9]):  #401 (line in Coconut source)
    """
    diametralPair :: (Ord r, Num r) => ConvexPolygon p r -> (Point 2 r :+ p, Point 2 r :+ p)
    -- the two points that are the farthest apart
    """  #405 (line in Coconut source)
    _coconut_where_i_0, _coconut_where_j_0 = diametralIndexPair(polygon)  #407 (line in Coconut source)


    return (_pointsOf(polygon)[_coconut_where_i_0], _pointsOf(polygon)[_coconut_where_j_0])  #406 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(diametralPair)  #401 (line in Coconut source)


@_coconut_tco  #410 (line in Coconut source)
def diameter(polygon: ConvexPolygon[T.Any]) -> T.Any:  #410 (line in Coconut source)
    """
    diameter :: (Ord r, Floating r) => ConvexPolygon p r -> r
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of(exactSqrt)(squaredEuclideanDist(*diametralPair(polygon)))  #414 (line in Coconut source)


# Random ones


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diameter)  #410 (line in Coconut source)


@do  #420 (line in Coconut source)
@_coconut_lazy_annotated  #421 (line in Coconut source)
async def _between0(n: int, most: int) -> Rand[T.Any, T.List[int]]:  #421 (line in Coconut source)
    """Numbers that add up to 0, as the differences of two ways to divide a length."""  #422 (line in Coconut source)
    first = await _divided(n, most, frozenset())  #423 (line in Coconut source)
    second = await _divided(n, most, frozenset())  #424 (line in Coconut source)
    return pure([a - b for a, b in zip(first, second)])  #425 (line in Coconut source)



@do  #428 (line in Coconut source)
@_coconut_lazy_annotated  #429 (line in Coconut source)
async def _divided(n: int, most: int, seen: frozenset[int]) -> Rand[T.Any, T.List[int]]:  #429 (line in Coconut source)
    if len(seen) == n - 1:  #430 (line in Coconut source)
        cuts = [0, *sorted(seen), most]  #431 (line in Coconut source)
        return pure([b - a for a, b in zip(cuts, cuts[1:])])  #432 (line in Coconut source)
    cut = await getRandomR((1, most - 1))  #433 (line in Coconut source)
    return _divided(n, most, seen | {cut})  #434 (line in Coconut source)



@do  #437 (line in Coconut source)
@_coconut_lazy_annotated  #438 (line in Coconut source)
async def randomConvex(n: int, most: int) -> Rand[T.Any, ConvexPolygon[T.Any]]:  #438 (line in Coconut source)
    """
    randomConvex :: RandomGen g => Int -> Int -> Rand g (ConvexPolygon () Rational)
    -- a polygon with n edges at most (fewer, if some of them are parallel), around the
    -- origin, whose coordinates are multiples of 1 / most
    """  #443 (line in Coconut source)
    if not 3 <= n <= most:  #444 (line in Coconut source)
        raise ValueError("randomConvex takes at least 3, and at most what's next")  #445 (line in Coconut source)
    xs = await _between0(n, most)  #446 (line in Coconut source)
    ys = await _between0(n, most)  #447 (line in Coconut source)
    edges = _together(  #448 (line in Coconut source)
        sortAround(origin(2), [Point2(x, y) for x, y in zip(xs, ys) if (x, y) != (0, 0)]))  #449 (line in Coconut source)
    if len(edges) < 3:  #451 (line in Coconut source)
        return randomConvex(n, most)  #452 (line in Coconut source)
    corners = [*scan((_coconut.operator.add), [e.vector for e in edges[:-1]], Point2(0, 0)),]  #453 (line in Coconut source)
    middle = centroid(SimplePolygon(corners))  #454 (line in Coconut source)
    return pure(  #455 (line in Coconut source)
        ConvexPolygon(  #456 (line in Coconut source)
            SimplePolygon(  #457 (line in Coconut source)
                (Point2(quotient(p.x - middle.x, most), quotient(p.y - middle.y, most))  #458 (line in Coconut source)
                for p in corners))))  #459 (line in Coconut source)



def _together(edges: T.List[T.Any]) -> T.List[T.Any]:  #465 (line in Coconut source)
    """Joins edges in the same direction, which are next to each other."""  #466 (line in Coconut source)
    return reduce(_joining, edges, T.cast(T.List[T.Any], []))  #467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_together)  #465 (line in Coconut source)


def _joining(done: T.List[T.Any], e: T.Any) -> T.List[T.Any]:  #470 (line in Coconut source)
    return ([*done[:-1], done[-1] + e.vector]  #471 (line in Coconut source)
        if done  #472 (line in Coconut source)
        and _cross(done[-1].vector, e.vector) == 0  #473 (line in Coconut source)
        and done[-1].x * e.x + done[-1].y * e.y > 0  #474 (line in Coconut source)
        else [*done, e])  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joining)  #470 (line in Coconut source)


__all__ = [  #479 (line in Coconut source)
    "convexPolygon",  #480 (line in Coconut source)
    "ConvexPolygon",  #481 (line in Coconut source)
    "diameter",  #482 (line in Coconut source)
    "diametralIndexPair",  #483 (line in Coconut source)
    "diametralPair",  #484 (line in Coconut source)
    "extremes",  #485 (line in Coconut source)
    "inConvex",  #486 (line in Coconut source)
    "isConvex",  #487 (line in Coconut source)
    "leftTangent",  #488 (line in Coconut source)
    "lowerTangent",  #489 (line in Coconut source)
    "lowerTangent_",  #490 (line in Coconut source)
    "maxInDirection",  #491 (line in Coconut source)
    "merge",  #492 (line in Coconut source)
    "minkowskiSum",  #493 (line in Coconut source)
    "randomConvex",  #494 (line in Coconut source)
    "rightTangent",  #495 (line in Coconut source)
    "upperTangent",  #496 (line in Coconut source)
    "upperTangent_",  #497 (line in Coconut source)
    "verifyConvex"]  #498 (line in Coconut source)
