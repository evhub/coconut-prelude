#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1ce27812

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_planar_subdivisions.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.PlanarGraph, Data.Geometry.PlanarSubdivision, and what's made from them."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)
from fractions import Fraction  #4 (line in Coconut source)
from itertools import combinations  #5 (line in Coconut source)
from random import Random  #6 (line in Coconut source)

import pytest  #8 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (all of it is tested)  #10 (line in Coconut source)
from prelude import *  # NOQA (all of it is tested)  #10 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #10 (line in Coconut source)
from prelude.Control.Lens import set_  #11 (line in Coconut source)
from prelude.Control.Lens import view  #11 (line in Coconut source)
from prelude.Data.Ext import coreOf  #12 (line in Coconut source)
from prelude.Data.Ext import Ext  #12 (line in Coconut source)
from prelude.Data.Geometry.Boundary import Outside  #13 (line in Coconut source)
from prelude.Data.Geometry.LineSegment import ClosedLineSegment  #14 (line in Coconut source)
from prelude.Data.Geometry.Point import Point2  #15 (line in Coconut source)
from prelude.Data.Geometry.Point import turn  #15 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Data.Geometry.PlanarSubdivision")  # NOQA (all of it is tested)  #16 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import *  # NOQA (all of it is tested)  #16 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #16 (line in Coconut source)
from prelude.Data.Geometry.PointLocation import dartAbove  #17 (line in Coconut source)
from prelude.Data.Geometry.PointLocation import dartAboveOrOn  #17 (line in Coconut source)
from prelude.Data.Geometry.PointLocation import faceContaining  #17 (line in Coconut source)
from prelude.Data.Geometry.PointLocation import faceIdContaining  #17 (line in Coconut source)
from prelude.Data.Geometry.PointLocation import faceIdsContaining  #17 (line in Coconut source)
from prelude.Data.Geometry.PointLocation import inPolygonDS  #17 (line in Coconut source)
from prelude.Data.Geometry.PointLocation import pointInPolygon  #17 (line in Coconut source)
from prelude.Data.Geometry.PointLocation import pointLocationDS  #17 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import MultiPolygon  #27 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import area  #27 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import fromPoints  #27 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import inPolygon  #27 (line in Coconut source)
from prelude.Data.Geometry.VerticalRayShooting import segmentAbove  #33 (line in Coconut source)
from prelude.Data.Geometry.VerticalRayShooting import segmentAboveOrOn  #33 (line in Coconut source)
from prelude.Data.Geometry.VerticalRayShooting import verticalRayShootingStructure  #33 (line in Coconut source)
from prelude.Data.PlanarGraph import dual  #38 (line in Coconut source)
from prelude.Data.PlanarGraph import fromAdjacencyLists  #38 (line in Coconut source)
from prelude.Data.PlanarGraph import planarGraph  #38 (line in Coconut source)
from prelude.Data.PlanarGraph import toAdjacencyLists  #38 (line in Coconut source)
from prelude.Data.PlanarGraph import vertices as graphVertices  #38 (line in Coconut source)

V, F = VertexId, FaceId  #46 (line in Coconut source)

# The example of Haskell's Data.PlanarGraph

a, b, c, d, e, g = (Dart(i) for i in range(6))  #50 (line in Coconut source)
GRAPH = planarGraph([  #51 (line in Coconut source)
        [(twin(a), "a-"), (c, "c+"), (b, "b+"), (a, "a+")],  #53 (line in Coconut source)
        [(twin(e), "e-"), (twin(b), "b-"), (twin(d), "d-"), (g, "g+")],  #54 (line in Coconut source)
        [(e, "e+"), (d, "d+"), (twin(c), "c-")],  #55 (line in Coconut source)
        [(twin(g), "g-"),]]  #56 (line in Coconut source)
    )._replace(  #58 (line in Coconut source)
    vertexData=("u", "v", "w", "x"), faceData=("f_3", "f_infty", "f_1", "f_2"))  #59 (line in Coconut source)


def test_planar_graphs():  #63 (line in Coconut source)
    assert (numVertices(GRAPH), numDarts(GRAPH), numEdges(GRAPH), numFaces(GRAPH)) == (  #64 (line in Coconut source)
        4,  #65 (line in Coconut source)
        12,  #66 (line in Coconut source)
        6,  #67 (line in Coconut source)
        4)  #68 (line in Coconut source)
    assert graphVertices(GRAPH)[0] == (V(0), "u")  #70 (line in Coconut source)
    assert [x for _, x in edges(GRAPH)] == ["a+", "b+", "c+", "d+", "e+", "g+"]  #71 (line in Coconut source)
    assert [leftFace(x, GRAPH) for x in (b, twin(b), a)] == [F(1), F(2), F(0)]  #72 (line in Coconut source)
    assert [rightFace(x, GRAPH) for x in (b, twin(b), a)] == [F(2), F(1), F(1)]  #73 (line in Coconut source)
    assert nextEdge(b, GRAPH) == twin(d) and nextEdge(c, GRAPH) == e  #74 (line in Coconut source)
    assert prevEdge(b, GRAPH) == twin(c) and prevEdge(twin(d), GRAPH) == b  #75 (line in Coconut source)
    assert boundaryDart(F(2), GRAPH) == b  #76 (line in Coconut source)
    assert boundary(F(2), GRAPH) == [b, twin(d), twin(c)] == boundaryFrom(b, GRAPH)  #77 (line in Coconut source)
    assert boundaryFrom(twin(d), GRAPH) == [twin(d), twin(c), b]  #78 (line in Coconut source)
    assert [view(dataOf(x), GRAPH) for x in boundaryVertices(F(2), GRAPH)] == [  #79 (line in Coconut source)
        "u",  #80 (line in Coconut source)
        "v",  #81 (line in Coconut source)
        "w"]  #82 (line in Coconut source)
    assert view(dataOf(F(1)), GRAPH) == "f_infty"  #84 (line in Coconut source)
    assert view(dataOf(twin(a)), set_(dataOf(twin(a)), "!", GRAPH)) == "!"  #85 (line in Coconut source)
    assert view(dataOf(V(3)), set_(dataOf(V(3)), "!", GRAPH)) == "!"  #86 (line in Coconut source)
    assert endPointData(b, GRAPH) == ("u", "v")  #87 (line in Coconut source)
    assert incomingEdges(V(3), GRAPH) == [g,] and tailOf(g, GRAPH) == V(1)  #88 (line in Coconut source)
    assert nextIncidentEdgeFrom(c, GRAPH) == b == prevIncidentEdgeFrom(a, GRAPH)  #89 (line in Coconut source)
    assert nextIncidentEdge(twin(c), GRAPH) == b == prevIncidentEdge(twin(a), GRAPH)  #90 (line in Coconut source)
    assert repr(twin(b)) == "Dart(1, -1)"  #91 (line in Coconut source)



def test_dual():  #94 (line in Coconut source)
    other = dual(GRAPH)  #95 (line in Coconut source)
    assert (numVertices(other), numFaces(other)) == (4, 4)  #96 (line in Coconut source)
    assert view(dataOf(tailOf(b, other)), other) == "f_1"  #97 (line in Coconut source)
    assert view(dataOf(headOf(b, other)), other) == "f_infty"  #98 (line in Coconut source)
    assert dual(other).vertexData == GRAPH.vertexData  #99 (line in Coconut source)
    assert (isRotationOf)(dual(other).embedding.around[1], GRAPH.embedding.around[1])  #100 (line in Coconut source)



@_coconut_tco  #103 (line in Coconut source)
def isRotationOf(xs: T.Any, ys: T.Any) -> bool:  #103 (line in Coconut source)
    return _coconut_tail_call_of(any)(  #103 (line in Coconut source)
        ((*xs[i:], *xs[:i]) == ys for i in range(len(xs))))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isRotationOf)  #103 (line in Coconut source)


def test_adjacency_lists():  #108 (line in Coconut source)
    square = fromAdjacencyLists([[1, 2, 3], [2, 0], [3, 0, 1], [0, 2]])  #109 (line in Coconut source)
    assert numFaces(square) == 3  #110 (line in Coconut source)
    assert toAdjacencyLists(square)[1] == (V(1), [V(2), V(0)])  #111 (line in Coconut source)
    assert neighboursOf(V(2), square) == [V(3), V(0), V(1)]  #112 (line in Coconut source)



@_coconut_tco  #115 (line in Coconut source)
def rectangle(x: T.Any, y: T.Any, w: T.Any, h: T.Any) -> T.Any:  #115 (line in Coconut source)
    return _coconut_tail_call_of(fromPoints)(  #115 (line in Coconut source)
        [Point2(x, y), Point2(x + w, y), Point2(x + w, y + h), Point2(x, y + h)])  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rectangle)  #115 (line in Coconut source)


NESTED = fromPolygons(  #120 (line in Coconut source)
    "outside", [  #121 (line in Coconut source)
        Ext(MultiPolygon(rectangle(0, 0, 10, 10), [rectangle(1, 1, 8, 8),]), "ring"),  #123 (line in Coconut source)
        Ext(rectangle(2, 2, 2, 2), "left"),  #124 (line in Coconut source)
        Ext(MultiPolygon(rectangle(5, 2, 3, 3), [rectangle(6, 3, 1, 1),]), "small ring"),  #125 (line in Coconut source)
        Ext(rectangle(20, 0, 3, 3), "right")])  #126 (line in Coconut source)


def test_faces_with_holes():  #131 (line in Coconut source)
    assert numComponents(NESTED) == 6 and numFaces(NESTED) == 7  #132 (line in Coconut source)
    assert sorted(NESTED.faceData) == [  #133 (line in Coconut source)
        "left", "outside", "outside", "outside", "right", "ring", "small ring"]  #134 (line in Coconut source)
    assert {  #136 (line in Coconut source)
        (x.extra, area(x.core)) for _, x in internalFacePolygons(NESTED)  #137 (line in Coconut source)
        } == {  #138 (line in Coconut source)
        ("ring", 36), ("outside", 64 - 4 - 9), ("left", 4), ("small ring", 8),  #139 (line in Coconut source)
        ("outside", 1), ("right", 9),}  #140 (line in Coconut source)
    located = pointLocationDS(NESTED)  #142 (line in Coconut source)
    assert [faceContaining(Point2(x, Fraction(7, 2)), located) for x in (-1, Fraction(1, 2), 3, Fraction(9, 2), Fraction(13, 2), 21, 30)] == [  #143 (line in Coconut source)
        "outside", "ring", "left", "outside", "outside", "right", "outside"  #144 (line in Coconut source)
        ][:5] + ["outside", "outside"]  #145 (line in Coconut source)
    assert faceContaining(Point2(21, 1), located) == "right"  #146 (line in Coconut source)
    assert all(  #147 (line in Coconut source)
        ({rightFace(h, NESTED) for h in holesOf(f, NESTED)} <= {f}  #148 (line in Coconut source)
        for f in faceIds(NESTED)))  #149 (line in Coconut source)
    outer = outerFacePolygon(NESTED)  #151 (line in Coconut source)
    assert area(outer.core) == 25 * 12 - 100 - 9  #152 (line in Coconut source)



def test_subdivisions():  #155 (line in Coconut source)
    points = [Point2(0, 0), Point2(4, 0), Point2(4, 4), Point2(0, 4)]  #156 (line in Coconut source)
    found = fromSegments([*(  #157 (line in Coconut source)
                Ext(ClosedLineSegment(Ext(p, i), Ext(q, i + 1)), f"side {i}")  #160 (line in Coconut source)
                for i, (p, q) in enumerate(zip(points, [*points[1:], points[0]]))),  #161 (line in Coconut source)
            Ext(ClosedLineSegment(Ext(points[0], "x"), Ext(points[2], "y")), "diagonal"),  #163 (line in Coconut source)
            Ext(  #164 (line in Coconut source)
                ClosedLineSegment(Ext(Point2(2, 1), "p"), Ext(Point2(3, 1), "q")),  #165 (line in Coconut source)
                "inside")])  #166 (line in Coconut source)
    assert vertices(found)[0] == (V(0), Ext(Point2(0, 0), (0, 4, "x")))  #170 (line in Coconut source)
    assert numFaces(found) == 3 and numComponents(found) == 2  #171 (line in Coconut source)
    assert view(locationOf(headOf(Dart(4), found)), found) == Point2(4, 4)  #172 (line in Coconut source)
    assert edgeSegment(Dart(5), found).core.start.extra == ("p",)  #173 (line in Coconut source)
    assert [x.extra for _, x in edgeSegments(found)][-2:] == ["diagonal", "inside"]  #174 (line in Coconut source)
    low = rightFace(Dart(4), found)  #175 (line in Coconut source)
    assert (list)((map)(((lambda _coconut_obj: _coconut_obj.arc) if TYPE_CHECKING else _coconut.operator.attrgetter("arc")), holesOf(low, found))) == [5,]  #176 (line in Coconut source)
    assert commonDarts(found, low, leftFace(Dart(4), found)) == [Dart(4),]  #177 (line in Coconut source)
    assert commonVertices(found, Dart(0), Dart(1)) == [headOf(Dart(0), found),]  #178 (line in Coconut source)
    assert commonFaces(found, Dart(0), Dart(4)) == [low,]  #179 (line in Coconut source)



@_coconut_tco  #182 (line in Coconut source)
def randomSubdivision(r: Random) -> T.List[T.Any]:  #182 (line in Coconut source)
    return _coconut_tail_call_of(reduce)(  #182 (line in Coconut source)
        lambda found, s: found if any((crosses(s, t) for t in found)) else [*found, s], [  #183 (line in Coconut source)
            ClosedLineSegment(p, q)  #185 (line in Coconut source)
            for _ in range(r.randint(1, 25))  #186 (line in Coconut source)
            for p, q in [(  #187 (line in Coconut source)
                    Point2(r.randint(0, 8), r.randint(0, 8)),  #189 (line in Coconut source)
                    Point2(r.randint(0, 8), r.randint(0, 8))),]  #190 (line in Coconut source)
            if p != q],  #193 (line in Coconut source)
        T.cast(T.Any, []))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomSubdivision)  #182 (line in Coconut source)


def crosses(s: T.Any, t: T.Any) -> bool:  #199 (line in Coconut source)
    """Whether two segments have a point in common that isn't an end of both of them."""  #200 (line in Coconut source)
    signs = [turn(s.start, s.end, p) for p in (t.start, t.end)]  #201 (line in Coconut source)
    others = [turn(t.start, t.end, p) for p in (s.start, s.end)]  #202 (line in Coconut source)
    between = lambda p, u: turn(u.start, u.end, p) == 0 and min(u.start, u.end) < p < max(  #203 (line in Coconut source)
        u.start, u.end)  #204 (line in Coconut source)
    return (  #206 (line in Coconut source)
        signs[0] * signs[1] < 0 and others[0] * others[1] < 0  #207 (line in Coconut source)
        or any((between(p, t) for p in (s.start, s.end)))  #208 (line in Coconut source)
        or any((between(p, s) for p in (t.start, t.end)))  #209 (line in Coconut source)
        or {s.start, s.end} == {t.start, t.end})  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(crosses)  #199 (line in Coconut source)


@pytest.mark.parametrize("seed", range(250))  #214 (line in Coconut source)
def test_random_subdivisions(seed):  #215 (line in Coconut source)
    r = Random(seed)  #216 (line in Coconut source)
    segments = randomSubdivision(r)  #217 (line in Coconut source)
    if not segments:  #218 (line in Coconut source)
        return  #219 (line in Coconut source)
    found = fromSegments(segments)  #220 (line in Coconut source)
    # Euler's formula
    assert numVertices(found) - numEdges(found) + numFaces(found) == 1 + numComponents(  #222 (line in Coconut source)
        found)  #223 (line in Coconut source)
    rays = verticalRayShootingStructure(segments)  #225 (line in Coconut source)
    located = pointLocationDS(found)  #226 (line in Coconut source)
    polygons = internalFacePolygons(found)  #227 (line in Coconut source)
    half = lambda: Point2(Fraction(r.randint(-1, 33), 4), Fraction(r.randint(-1, 33), 4))  #228 (line in Coconut source)
    for_ = [*(half() for _ in range(40)), *found.locations]  #229 (line in Coconut source)
    assert [height(segmentAbove(p, rays), p) for p in for_] == [  #230 (line in Coconut source)
        naiveAbove(p, segments, False) for p in for_]  #231 (line in Coconut source)
    assert [height(segmentAboveOrOn(p, rays), p) for p in for_] == [  #233 (line in Coconut source)
        naiveAbove(p, segments, True) for p in for_]  #234 (line in Coconut source)
    on = [any((onSegment(p, s) for s in segments)) for p in for_]  #236 (line in Coconut source)
    assert all(  #237 (line in Coconut source)
        (([f for f, x in polygons if inPolygon(p, x.core) != Outside()] or [FaceId(0),])  #238 (line in Coconut source)
        == [faceIdContaining(p, located),]  #239 (line in Coconut source)
        == faceIdsContaining(p, located)  #240 (line in Coconut source)
        for p, isOn_ in zip(for_, on)  #241 (line in Coconut source)
        if not isOn_))  #242 (line in Coconut source)
    # around a point on an edge
    near = Fraction(1, 10000)  #245 (line in Coconut source)
    assert all(({  #246 (line in Coconut source)
            faceIdContaining(Point2(p.x + x * near, p.y + y * near), located)  #248 (line in Coconut source)
            for x in range(-9, 10)  #249 (line in Coconut source)
            for y in range(-9, 10)  #250 (line in Coconut source)
            if max(abs(x), abs(y)) == 9}  #251 (line in Coconut source)
        <= set(faceIdsContaining(p, located))  #253 (line in Coconut source)
        for p, isOn_ in zip(for_, on)  #254 (line in Coconut source)
        if isOn_))  #255 (line in Coconut source)
    assert all(  #257 (line in Coconut source)
        (dartAboveOrOn(p, located) != dartAbove(p, located)  #258 (line in Coconut source)
        for p, isOn_ in zip(for_, on)  #259 (line in Coconut source)
        if isOn_ and p not in found.locations))  #260 (line in Coconut source)



def onSegment(p: T.Any, s: T.Any) -> bool:  #264 (line in Coconut source)
    return (turn(s.start, s.end, p) == 0 and min(s.start, s.end) <= p <= max(s.start, s.end))  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onSegment)  #264 (line in Coconut source)


def heightOf(s: T.Any, p: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #269 (line in Coconut source)
    """The lowest and the highest point of a segment above or below p."""  #270 (line in Coconut source)
    a, b = sorted([s.start, s.end])  #271 (line in Coconut source)
    return (  #272 (line in Coconut source)
        (a.y, b.y)  #273 (line in Coconut source)
        if a.x == b.x  #274 (line in Coconut source)
        else ((y := a.y + Fraction((b.y - a.y) * (p.x - a.x), b.x - a.x)), y))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(heightOf)  #269 (line in Coconut source)


def height(found: T.Any, p: T.Any) -> T.Any:  #279 (line in Coconut source)
    return None if found == nothing else heightOf(found.x, p)[0]  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(height)  #279 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def naiveAbove(p: T.Any, segments: T.Any, orOn: bool) -> T.Any:  #283 (line in Coconut source)
    above = [  #284 (line in Coconut source)
        low  #285 (line in Coconut source)
        for s in segments  #286 (line in Coconut source)
        if min(s.start.x, s.end.x) <= p.x <= max(s.start.x, s.end.x)  #287 (line in Coconut source)
        for low, high in [heightOf(s, p),]  #288 (line in Coconut source)
        if (high >= p.y if orOn else low > p.y)]  #289 (line in Coconut source)
    return _coconut_tail_call_of(min)(above, default=None)  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(naiveAbove)  #283 (line in Coconut source)


def test_points_in_polygons():  #294 (line in Coconut source)
    polygon = MultiPolygon(rectangle(0, 0, 4, 4), [rectangle(1, 1, 2, 2),])  #295 (line in Coconut source)
    found = inPolygonDS(polygon)  #296 (line in Coconut source)
    at = [  #297 (line in Coconut source)
        Point2(Fraction(x, 2), Fraction(y, 2))  #298 (line in Coconut source)
        for x in range(-1, 10)  #299 (line in Coconut source)
        for y in range(-1, 10)]  #300 (line in Coconut source)
    assert [pointInPolygon(p, found) for p in at] == [inPolygon(p, polygon) for p in at]  #302 (line in Coconut source)



@pytest.mark.parametrize("seed", range(120))  #305 (line in Coconut source)
def test_segments_that_cross(seed):  #306 (line in Coconut source)
    r = Random(seed)  #307 (line in Coconut source)
    place = lambda: Point2(r.randint(0, 6), r.randint(0, 6))  #308 (line in Coconut source)
    pairs = [(place(), place()) for _ in range(r.randint(1, 12))]  #309 (line in Coconut source)
    segments = [ClosedLineSegment(p, q) for p, q in pairs if p != q]  #310 (line in Coconut source)
    found = fromCrossingSegments(segments)  #311 (line in Coconut source)
    assert numVertices(found) - numEdges(found) + numFaces(found) == 1 + numComponents(  #312 (line in Coconut source)
        found)  #313 (line in Coconut source)
    edges = [  #315 (line in Coconut source)
        (d, Ext(ClosedLineSegment(coreOf(s.core.start), coreOf(s.core.end)), s.extra))  #316 (line in Coconut source)
        for d, s in edgeSegments(found)]  #317 (line in Coconut source)
    assert not any((crosses(s.core, t.core) for (_, s), (_, t) in combinations(edges, 2)))  #319 (line in Coconut source)
    # Each segment is as long as the edges that are parts of it.
    long = lambda s: abs(s.end.x - s.start.x) + abs(s.end.y - s.start.y)  #321 (line in Coconut source)
    assert [  #322 (line in Coconut source)
        sum((long(s.core) for _, s in edges if any((t is u for u in s.extra))))  #323 (line in Coconut source)
        for t in segments  #324 (line in Coconut source)
        ] == [long(t) for t in segments]  #325 (line in Coconut source)
