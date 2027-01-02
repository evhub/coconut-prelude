#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xce2b4ae8

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Geometry/Triangle.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Geometry.Triangle: triangles, in two dimensions or more.

    t = Triangle(Point2(0, 0), Point2(4, 0), Point2(0, 4))
    area(t)
    # 8
    Point2(1, 1) `inTriangle` t
    # Inside()
    horizontalLine(2) `intersect` t
    # ClosedLineSegment(Point2(0, 2), Point2(2, 2))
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.deriving import deriving  #15 (line in Coconut source)
from prelude.base.deriving import Ord  #15 (line in Coconut source)
from prelude.base.foldable import toList  #16 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.Data.Ext import coreOf  #18 (line in Coconut source)
from prelude.Data.Ext import overCore  #18 (line in Coconut source)
from prelude.Data.Geometry.Ball import Ball  #19 (line in Coconut source)
from prelude.Data.Geometry.Ball import disk  #19 (line in Coconut source)
from prelude.Data.Geometry.Boundary import Inside  #20 (line in Coconut source)
from prelude.Data.Geometry.Boundary import OnBoundary  #20 (line in Coconut source)
from prelude.Data.Geometry.Boundary import Outside  #20 (line in Coconut source)
from prelude.Data.Geometry.Boundary import PointLocationResult  #20 (line in Coconut source)
from prelude.Data.Geometry.Box import onSides  #26 (line in Coconut source)
from prelude.Data.Geometry.HyperPlane import HyperPlane  #27 (line in Coconut source)
from prelude.Data.Geometry.HyperPlane import from3Points  #27 (line in Coconut source)
from prelude.Data.Geometry.HyperPlane import supportingPlane  #27 (line in Coconut source)
from prelude.Data.Geometry.Internal import ClosedLineSegment  #28 (line in Coconut source)
from prelude.Data.Geometry.Internal import LineSegment  #28 (line in Coconut source)
from prelude.Data.Geometry.Internal import Straight  #28 (line in Coconut source)
from prelude.Data.Geometry.Internal import clippedTo  #28 (line in Coconut source)
from prelude.Data.Geometry.Internal import dotted  #28 (line in Coconut source)
from prelude.Data.Geometry.Point import Point  #35 (line in Coconut source)
from prelude.Data.Geometry.Point import point  #35 (line in Coconut source)
from prelude.Data.Geometry.Point import turn  #35 (line in Coconut source)
from prelude.Data.Geometry.Vector import V2  #36 (line in Coconut source)
from prelude.Data.Geometry.Vector import V3  #36 (line in Coconut source)
from prelude.Data.Geometry.Vector import cross  #36 (line in Coconut source)
from prelude.Data.Geometry.Vector import quotient  #36 (line in Coconut source)
from prelude.Data.Geometry.Vector import simplified  #36 (line in Coconut source)
from prelude.Data.Intersection import NoIntersection  #37 (line in Coconut source)
from prelude.Data.Intersection import intersect  #37 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #41 (line in Coconut source)
if TYPE_CHECKING:  #41 (line in Coconut source)
    class _coconut_data_fields_Triangle(_coconut.typing.Tuple['_coconut_typevar_P_0', '_coconut_typevar_P_0', '_coconut_typevar_P_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_0]):  #41 (line in Coconut source)
        __match_args__ = ('first', 'second', 'third')  #41 (line in Coconut source)
        def __new__(cls, first: '_coconut_typevar_P_0', second: '_coconut_typevar_P_0', third: '_coconut_typevar_P_0'):  #41 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def first(self) -> '_coconut_typevar_P_0':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def second(self) -> '_coconut_typevar_P_0':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def third(self) -> '_coconut_typevar_P_0':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    class _coconut_data_fields_Triangle(_coconut.NamedTuple("Triangle", [("first", '_coconut_typevar_P_0'), ("second", '_coconut_typevar_P_0'), ("third", '_coconut_typevar_P_0')]), _coconut.typing.Generic[_coconut_typevar_P_0]):  #41 (line in Coconut source)
        __slots__ = ()  #41 (line in Coconut source)
@deriving(Ord)  #40 (line in Coconut source)
class Triangle(_coconut_data_fields_Triangle[_coconut_typevar_P_0], _coconut.typing.Generic[_coconut_typevar_P_0]):  #41 (line in Coconut source)
    """
    data Triangle d p r = Triangle (Point d r :+ p) (Point d r :+ p) (Point d r :+ p)
    """  #44 (line in Coconut source)

    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('first', 'second', 'third')  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        first: _coconut_typevar_P_0  #41 (line in Coconut source)
        second: _coconut_typevar_P_0  #41 (line in Coconut source)
        third: _coconut_typevar_P_0  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second, third,) = _coconut.data_field_getters(3)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)

    def _points(self) -> T.List[T.Any]:  #46 (line in Coconut source)
        return [self.first, self.second, self.third]  #46 (line in Coconut source)


    @_coconut_tco  #48 (line in Coconut source)
    def __pmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Triangle[T.Any]:  #48 (line in Coconut source)
        return _coconut_tail_call_of(Triangle)(  #48 (line in Coconut source)
            *(overCore(func, p) for p in self._points()))  #49 (line in Coconut source)


    @_coconut_tco  #52 (line in Coconut source)
    def __boundingPoints__(self) -> _coconut.typing.Iterable[T.Any]:  #52 (line in Coconut source)
        return _coconut_tail_call_of(self._points)()  #52 (line in Coconut source)


    @_coconut_tco  #54 (line in Coconut source)
    def __supportingPlane__(self) -> HyperPlane[T.Any]:  #54 (line in Coconut source)
        return _coconut_tail_call_of(from3Points)(*self._points())  #54 (line in Coconut source)


    def sides(self) -> T.List[(_coconut.typing.Tuple[T.Any, T.Any])]:  #56 (line in Coconut source)
        """A point of each side, with a vector to the inside that's in the triangle's plane."""  #57 (line in Coconut source)
        ps = [coreOf(p) for p in self._points()]  #58 (line in Coconut source)
        edges = [(p, q - p) for p, q in zip(ps, [*ps[1:], ps[0]])]  #59 (line in Coconut source)
        if len(ps[0]._coords()) == 2:  #60 (line in Coconut source)
            sign = 1 if turn(*ps) >= 0 else -1  #61 (line in Coconut source)
            return [(p, V2(-sign * v.y, sign * v.x)) for p, v in edges]  #62 (line in Coconut source)
        normal = supportingPlane(self).normalVec  #63 (line in Coconut source)
        return [(p, cross(normal, v)) for p, v in edges]  #64 (line in Coconut source)


    @_coconut_tco  #66 (line in Coconut source)
    def __intersect__(self, other: T.Any) -> T.Any:  #66 (line in Coconut source)
        if len(coreOf(self.first)._coords()) == 3 and (isinstance)(other, (Straight, Point)):  #68 (line in Coconut source)
            return _coconut_tail_call_of(_clippedTo3D)(other, self)  #67 (line in Coconut source)
        if (isinstance)(other, Point):  #70 (line in Coconut source)
            if onTriangleRelaxed(other, self):  #70 (line in Coconut source)
                return other  #70 (line in Coconut source)
            return _coconut_tail_call_of(NoIntersection)()  #70 (line in Coconut source)
        if (isinstance)(other, Straight):  #72 (line in Coconut source)
            return _coconut_tail_call_of(clippedTo)(other, self.sides())  #72 (line in Coconut source)
        return None  #66 (line in Coconut source)


    @_coconut_tco  #77 (line in Coconut source)
    def __intersectBoundary__(self, other: T.Any) -> T.Any:  #77 (line in Coconut source)
        return _coconut_tail_call_of(onSides)(  #77 (line in Coconut source)
            other,  #78 (line in Coconut source)
            self.sides(),  #79 (line in Coconut source)
            (lambda p: (isinstance)(inTriangleRelaxed(p, self), OnBoundary)))  #80 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second', 'third'))  #77 (line in Coconut source)

@_coconut_tco  #84 (line in Coconut source)
def _clippedTo3D(x: T.Any, t: Triangle[T.Any]) -> T.Any:  #84 (line in Coconut source)
    found = (intersect)(x, supportingPlane(t))  #85 (line in Coconut source)
    if (isinstance)(found, Straight):  #88 (line in Coconut source)
        return _coconut_tail_call_of(clippedTo)(found, t.sides())  #87 (line in Coconut source)
    if (isinstance)(found, Point) and all((dotted(normal, found - p) >= 0 for p, normal in t.sides())):  #90 (line in Coconut source)
        return found  #90 (line in Coconut source)
    return _coconut_tail_call_of(NoIntersection)()  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clippedTo3D)  #84 (line in Coconut source)


def sideSegments(t: Triangle[T.Any]) -> T.List[LineSegment]:  #96 (line in Coconut source)
    """
    sideSegments :: Triangle d p r -> [LineSegment d p r]
    """  #99 (line in Coconut source)
    return [  #100 (line in Coconut source)
        ClosedLineSegment(t.first, t.second),  #101 (line in Coconut source)
        ClosedLineSegment(t.second, t.third),  #102 (line in Coconut source)
        ClosedLineSegment(t.third, t.first)]  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sideSegments)  #96 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def area(t: Triangle[T.Any]) -> T.Any:  #107 (line in Coconut source)
    """
    area :: Fractional r => Triangle 2 p r -> r
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(quotient)(doubleArea(t), 2)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(area)  #107 (line in Coconut source)


def doubleArea(t: Triangle[T.Any]) -> T.Any:  #114 (line in Coconut source)
    """
    doubleArea :: Num r => Triangle 2 p r -> r
    """  #117 (line in Coconut source)
    return abs(turn(t.first, t.second, t.third))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doubleArea)  #114 (line in Coconut source)


def isDegenerateTriangle(t: Triangle[T.Any]) -> bool:  #121 (line in Coconut source)
    """
    isDegenerateTriangle :: (Num r, Eq r) => Triangle 2 p r -> Bool
    -- whether its points are on a line
    """  #125 (line in Coconut source)
    return doubleArea(t) == 0  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isDegenerateTriangle)  #121 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def inscribedDisk(t: Triangle[T.Any]) -> Maybe[Ball[T.Any]]:  #129 (line in Coconut source)
    """
    inscribedDisk :: (Ord r, Fractional r) => Triangle 2 p r -> Maybe (Disk () r)
    -- the disk that all three of the points are on the boundary of, in spite of the name
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(disk)(t.first, t.second, t.third)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inscribedDisk)  #129 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def toBarricentric(q: T.Any, t: Triangle[T.Any]) -> T.Any:  #137 (line in Coconut source)
    """
    toBarricentric :: Fractional r => Point 2 r -> Triangle 2 p r -> Vector 3 r
    -- the weights of the triangle's points whose weighted mean is a point
    """  #141 (line in Coconut source)
    _coconut_where_whole_0 = turn(t.first, t.second, t.third)  #143 (line in Coconut source)
    _coconut_where_alpha_0 = quotient(turn(q, t.second, t.third), _coconut_where_whole_0)  #144 (line in Coconut source)
    _coconut_where_beta_0 = quotient(turn(t.first, q, t.third), _coconut_where_whole_0)  #145 (line in Coconut source)


    return _coconut_tail_call_of(V3)(_coconut_where_alpha_0, _coconut_where_beta_0, simplified(1 - _coconut_where_alpha_0 - _coconut_where_beta_0))  #142 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toBarricentric)  #137 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def fromBarricentric(weights: T.Any, t: Triangle[T.Any]) -> T.Any:  #148 (line in Coconut source)
    """
    fromBarricentric :: (Arity d, Num r) => Vector 3 r -> Triangle d p r -> Point d r
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(point)(*(  #152 (line in Coconut source)
            simplified(sum((w * x for w, x in zip(toList(weights), xs))))  #154 (line in Coconut source)
            for xs in zip(*(coreOf(p)._coords() for p in t._points()))))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromBarricentric)  #148 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def inTriangleRelaxed(q: T.Any, t: Triangle[T.Any]) -> PointLocationResult:  #160 (line in Coconut source)
    """
    inTriangleRelaxed :: (Ord r, Num r) => Point 2 r -> Triangle 2 p r -> PointLocationResult
    """  #163 (line in Coconut source)
    whole = turn(t.first, t.second, t.third)  #164 (line in Coconut source)
    sign = 1 if whole >= 0 else -1  #165 (line in Coconut source)
    parts = [  #166 (line in Coconut source)
        sign * turn(t.first, t.second, q),  #167 (line in Coconut source)
        sign * turn(t.second, t.third, q),  #168 (line in Coconut source)
        sign * turn(t.third, t.first, q)]  #169 (line in Coconut source)
    if min(parts) > 0:  #173 (line in Coconut source)
        return _coconut_tail_call_of(Inside)()  #172 (line in Coconut source)
    if min(parts) < 0 or (whole == 0 and not _between(q, t)):  #175 (line in Coconut source)
        return _coconut_tail_call_of(Outside)()  #174 (line in Coconut source)
    return _coconut_tail_call_of(OnBoundary)()  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inTriangleRelaxed)  #160 (line in Coconut source)


def _between(q: T.Any, t: Triangle[T.Any]) -> bool:  #180 (line in Coconut source)
    """Whether a point on the same line as all of a triangle's is between two of them."""  #181 (line in Coconut source)
    ps = [coreOf(p) for p in t._points()]  #182 (line in Coconut source)
    return min(ps) <= coreOf(q) <= max(ps)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_between)  #180 (line in Coconut source)


inTriangle = inTriangleRelaxed  #186 (line in Coconut source)
"""
inTriangle :: (Ord r, Fractional r) => Point 2 r -> Triangle 2 p r -> PointLocationResult
"""  #189 (line in Coconut source)


def onTriangle(q: T.Any, t: Triangle[T.Any]) -> bool:  #192 (line in Coconut source)
    """
    onTriangle :: (Ord r, Fractional r) => Point 2 r -> Triangle 2 p r -> Bool
    -- whether a point is in a triangle, or on its boundary
    """  #196 (line in Coconut source)
    return not (isinstance)(inTriangle(q, t), Outside)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onTriangle)  #192 (line in Coconut source)


onTriangleRelaxed = onTriangle  #200 (line in Coconut source)


__all__ = [  #203 (line in Coconut source)
    "area",  #204 (line in Coconut source)
    "doubleArea",  #205 (line in Coconut source)
    "fromBarricentric",  #206 (line in Coconut source)
    "inscribedDisk",  #207 (line in Coconut source)
    "inTriangle",  #208 (line in Coconut source)
    "inTriangleRelaxed",  #209 (line in Coconut source)
    "isDegenerateTriangle",  #210 (line in Coconut source)
    "onTriangle",  #211 (line in Coconut source)
    "onTriangleRelaxed",  #212 (line in Coconut source)
    "sideSegments",  #213 (line in Coconut source)
    "toBarricentric",  #214 (line in Coconut source)
    "Triangle"]  #215 (line in Coconut source)
