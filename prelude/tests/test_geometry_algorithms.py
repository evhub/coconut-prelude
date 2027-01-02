#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbe4055d5

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_geometry_algorithms.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Algorithms.Geometry, mostly against definitions, with exact numbers."""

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
from itertools import combinations  #4 (line in Coconut source)
from random import Random  #5 (line in Coconut source)

import pytest  #7 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (all of it is tested)  #9 (line in Coconut source)
from prelude import *  # NOQA (all of it is tested)  #9 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #9 (line in Coconut source)
from prelude.Algorithms.Geometry.ClosestPair import closestPair  #10 (line in Coconut source)
from prelude.Algorithms.Geometry.ClosestPair import Naive as ClosestPairNaive  #11 (line in Coconut source)
from prelude.Algorithms.Geometry.ConvexHull import DivideAndConquer  #12 (line in Coconut source)
from prelude.Algorithms.Geometry.ConvexHull import GrahamScan  #12 (line in Coconut source)
from prelude.Algorithms.Geometry.ConvexHull import JarvisMarch  #12 (line in Coconut source)
from prelude.Algorithms.Geometry.ConvexHull import Naive as HullNaive  #12 (line in Coconut source)
from prelude.Algorithms.Geometry.ConvexHull import QuickHull  #12 (line in Coconut source)
from prelude.Algorithms.Geometry.DelaunayTriangulation import delaunayTriangulation  #19 (line in Coconut source)
from prelude.Algorithms.Geometry.DelaunayTriangulation import edgesAsVertices  #19 (line in Coconut source)
from prelude.Algorithms.Geometry.DelaunayTriangulation import triangles  #19 (line in Coconut source)
from prelude.Algorithms.Geometry.DelaunayTriangulation import Naive as DelaunayNaive  #24 (line in Coconut source)
from prelude.Algorithms.Geometry.DelaunayTriangulation.Naive import inCircle  #25 (line in Coconut source)
from prelude.Algorithms.Geometry.Diameter import diameter  #26 (line in Coconut source)
from prelude.Algorithms.Geometry.Diameter import diametralPair  #26 (line in Coconut source)
from prelude.Algorithms.Geometry.Diameter import Naive as DiameterNaive  #27 (line in Coconut source)
from prelude.Algorithms.Geometry.EuclideanMST import euclideanMST  #28 (line in Coconut source)
from prelude.Algorithms.Geometry.FrechetDistance import discreteFrechetDistance  #29 (line in Coconut source)
from prelude.Algorithms.Geometry.LinearProgramming import LinearProgram  #30 (line in Coconut source)
from prelude.Algorithms.Geometry.LinearProgramming import NoSolution  #30 (line in Coconut source)
from prelude.Algorithms.Geometry.LinearProgramming import Single  #30 (line in Coconut source)
from prelude.Algorithms.Geometry.LinearProgramming import oneDLinearProgramming  #30 (line in Coconut source)
from prelude.Algorithms.Geometry.LinearProgramming import solveBoundedLinearProgram  #30 (line in Coconut source)
from prelude.Algorithms.Geometry.LinearProgramming import solveLinearProgram  #30 (line in Coconut source)
from prelude.Algorithms.Geometry.LineSegmentIntersection import hasIntersections  #38 (line in Coconut source)
from prelude.Algorithms.Geometry.LineSegmentIntersection import hasSelfIntersections  #38 (line in Coconut source)
from prelude.Algorithms.Geometry.LineSegmentIntersection import interiorIntersections  #38 (line in Coconut source)
from prelude.Algorithms.Geometry.LineSegmentIntersection import intersections  #38 (line in Coconut source)
from prelude.Algorithms.Geometry.LineSegmentIntersection import Naive as SegmentsNaive  #44 (line in Coconut source)
from prelude.Algorithms.Geometry.LowerEnvelope import lowerEnvelope  #45 (line in Coconut source)
from prelude.Algorithms.Geometry.LowerEnvelope import vertices  #45 (line in Coconut source)
from prelude.Algorithms.Geometry.PolyLineSimplification import douglasPeucker  #46 (line in Coconut source)
from prelude.Algorithms.Geometry.PolyLineSimplification import simplify  #46 (line in Coconut source)
from prelude.Algorithms.Geometry.RedBlueSeparator import separatingLine  #50 (line in Coconut source)
from prelude.Algorithms.Geometry.RedBlueSeparator.RIC import strictVerticalSeparatingLine  #51 (line in Coconut source)
from prelude.Algorithms.Geometry.SmallestEnclosingBall import smallestEnclosingDisk  #54 (line in Coconut source)
from prelude.Algorithms.Geometry.SmallestEnclosingBall import Naive as DiskNaive  #55 (line in Coconut source)
from prelude.Data.Ext import Ext  #56 (line in Coconut source)

from prelude.Data.Geometry.HyperPlane import HyperPlane  #58 (line in Coconut source)
from prelude.Data.Geometry.HalfSpace import HalfSpace  #59 (line in Coconut source)
from prelude.Data.Geometry.LineSegment import ClosedLineSegment  #60 (line in Coconut source)
from prelude.Data.Geometry.LineSegment import LineSegment  #60 (line in Coconut source)
from prelude.Data.Geometry.LineSegment import sqDistanceToSeg  #60 (line in Coconut source)
from prelude.Data.Geometry.Internal import Line  #65 (line in Coconut source)
from prelude.Data.Geometry.Internal import fromLinearFunction  #65 (line in Coconut source)
from prelude.Data.Geometry.Internal import verticalLine  #65 (line in Coconut source)
from prelude.Data.Geometry.Internal import toLinearFunction  #65 (line in Coconut source)
from prelude.Data.Geometry.Point import Point  #71 (line in Coconut source)
from prelude.Data.Geometry.Point import Point2  #71 (line in Coconut source)
from prelude.Data.Geometry.Point import Point3  #71 (line in Coconut source)
from prelude.Data.Geometry.Point import squaredEuclideanDist  #71 (line in Coconut source)
from prelude.Data.Geometry.Point import turn  #71 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Convex import isConvex  #78 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Convex import inConvex  #78 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import fromPoints  #79 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import toPoints  #79 (line in Coconut source)
from prelude.Data.Geometry.PolyLine import PolyLine  #80 (line in Coconut source)
from prelude.Data.Geometry.Boundary import Outside  #81 (line in Coconut source)
from prelude.Data.Geometry.Vector import Vector2  #82 (line in Coconut source)
from prelude.Data.Intersection import intersect  #83 (line in Coconut source)
from prelude.Data.Intersection import intersects  #83 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #84 (line in Coconut source)
from prelude.Data.Range import Closed  #85 (line in Coconut source)
from prelude.Data.Range import Open  #85 (line in Coconut source)

SEEDS = range(150)  #87 (line in Coconut source)


def points(r: Random, most: int, n: int) -> T.List[T.Any]:  #90 (line in Coconut source)
    return [Point2(r.randint(0, n), r.randint(0, n)) for _ in range(r.randint(1, most))]  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(points)  #90 (line in Coconut source)


@pytest.mark.parametrize("seed", SEEDS)  #95 (line in Coconut source)
def test_convex_hulls(seed):  #96 (line in Coconut source)
    r = Random(seed)  #97 (line in Coconut source)
    ps = points(r, 12, r.choice([2, 4, 30]))  #98 (line in Coconut source)
    hull = GrahamScan.convexHull(ps)  #99 (line in Coconut source)
    corners = toPoints(hull.simplePolygon)  #100 (line in Coconut source)
    others = [DivideAndConquer, QuickHull, JarvisMarch]  #101 (line in Coconut source)
    assert [m.convexHull(ps) for m in others] == [hull,] * 3  #102 (line in Coconut source)
    assert [m.upperHull(ps) for m in (DivideAndConquer, JarvisMarch)] == [  #103 (line in Coconut source)
        GrahamScan.upperHull(ps),  #104 (line in Coconut source)
        ] * 2  #105 (line in Coconut source)
    assert [m.lowerHull(ps) for m in (DivideAndConquer, JarvisMarch)] == [  #106 (line in Coconut source)
        GrahamScan.lowerHull(ps),  #107 (line in Coconut source)
        ] * 2  #108 (line in Coconut source)
    assert set(corners) <= set(ps)  #109 (line in Coconut source)
    if len(corners) > 2:  #110 (line in Coconut source)
        assert isConvex(hull.simplePolygon)  #111 (line in Coconut source)
        assert all((inConvex(p, hull) != Outside() for p in ps))  #112 (line in Coconut source)
    else:  #113 (line in Coconut source)
        assert all((turn(corners[0], corners[-1], p) == 0 for p in ps))  #114 (line in Coconut source)



def test_upper_and_lower_hulls():  #117 (line in Coconut source)
    ps = [Point2(0, 0), Point2(0, 4), Point2(4, 0), Point2(4, 4), Point2(2, 2)]  #118 (line in Coconut source)
    assert GrahamScan.upperHull(ps) == [Point2(0, 4), Point2(4, 4), Point2(4, 0)]  #119 (line in Coconut source)
    assert GrahamScan.upperHull_(ps) == [Point2(0, 4), Point2(4, 4)]  #120 (line in Coconut source)
    assert GrahamScan.lowerHull(ps) == [Point2(0, 4), Point2(0, 0), Point2(4, 0)]  #121 (line in Coconut source)
    assert GrahamScan.lowerHull_(ps) == [Point2(0, 0), Point2(4, 0)]  #122 (line in Coconut source)
    named = [Ext(p, i) for i, p in enumerate(ps)]  #123 (line in Coconut source)
    assert toPoints(GrahamScan.convexHull(named).simplePolygon) == [  #124 (line in Coconut source)
        named[i] for i in (2, 3, 1, 0)]  #125 (line in Coconut source)



def test_hull_in_three_dimensions():  #129 (line in Coconut source)
    top = Point3(1, 1, 9)  #130 (line in Coconut source)
    ps = [Point3(0, 0, 0), Point3(9, 0, 1), Point3(0, 9, 2), top]  #131 (line in Coconut source)
    found = HullNaive.lowerHull_(ps)  #132 (line in Coconut source)
    assert len(found) == 1  #133 (line in Coconut source)
    assert top not in found[0]._points()  #134 (line in Coconut source)
    assert len(HullNaive.lowerHullAll(ps)) == 1  #135 (line in Coconut source)



@pytest.mark.parametrize("seed", SEEDS)  #138 (line in Coconut source)
def test_delaunay(seed):  #139 (line in Coconut source)
    r = Random(seed)  #140 (line in Coconut source)
    ps = points(r, 14, r.choice([2, 4, 1000]))  #141 (line in Coconut source)
    t: T.Any = delaunayTriangulation(ps)  #142 (line in Coconut source)
    naive = DelaunayNaive.delaunayTriangulation(ps)  #143 (line in Coconut source)
    given = sorted(set(ps))  #144 (line in Coconut source)
    assert list(t.positions) == given == list(naive.positions)  #145 (line in Coconut source)
    edges = edgesAsVertices(t)  #146 (line in Coconut source)
    hull = toPoints(GrahamScan.convexHull(ps).simplePolygon)  #147 (line in Coconut source)
    if len(hull) < 3:  #148 (line in Coconut source)
        assert edges == [(i, i + 1) for i in range(len(given) - 1)]  #149 (line in Coconut source)
        return  #150 (line in Coconut source)
    assert set(edges) <= set(edgesAsVertices(naive))  #151 (line in Coconut source)
    found: T.Any = triangles(t)  #152 (line in Coconut source)
    assert sum((turn(*tri._points()) for tri in found)) == sum(  #153 (line in Coconut source)
        (p.x * q.y - q.x * p.y for p, q in zip(hull, [*hull[1:], hull[0]])))  #154 (line in Coconut source)
    assert all(  #156 (line in Coconut source)
        (T.cast(T.Any, inCircle)(*tri._points(), p) <= 0 for tri in found for p in given))  #157 (line in Coconut source)
    assert len(given) - len(edges) + len(found) == 1  #159 (line in Coconut source)
    assert all(  #160 (line in Coconut source)
        (turn(given[i], given[a], given[b]) > 0  #161 (line in Coconut source)
        or any((p == given[i] for p in hull))  #162 (line in Coconut source)
        or turn(given[i], given[a], given[b]) == 0  #163 (line in Coconut source)
        for i, near in enumerate(t.neighbours)  #164 (line in Coconut source)
        for a, b in zip(near, near[1:])))  #165 (line in Coconut source)



@pytest.mark.parametrize("seed", SEEDS)  #169 (line in Coconut source)
def test_spanning_tree(seed):  #170 (line in Coconut source)
    r = Random(seed)  #171 (line in Coconut source)
    ps = sorted(set(points(r, 7, r.choice([3, 100]))))  #172 (line in Coconut source)
    tree = euclideanMST(ps)  #173 (line in Coconut source)
    assert sorted(list[T.Any](toList(tree))) == ps  #174 (line in Coconut source)
    weight = lambda edges: sum((float(squaredEuclideanDist(p, q))**0.5 for p, q in edges))  #175 (line in Coconut source)
    connected = lambda edges: len(reach(edges, {ps[0]})) == len(ps)  #176 (line in Coconut source)
    best = min(  #177 (line in Coconut source)
        (weight(es)  #178 (line in Coconut source)
        for es in combinations([*combinations(ps, 2),], len(ps) - 1)  #179 (line in Coconut source)
        if connected(es))  #180 (line in Coconut source)
        ) if len(ps) < 7 else None  #181 (line in Coconut source)
    if best is not None:  #182 (line in Coconut source)
        assert weight(treeEdges(tree)) == pytest.approx(best)  #183 (line in Coconut source)



@_coconut_tco  #186 (line in Coconut source)
def reach(edges: T.Any, seen: T.Any) -> T.Any:  #186 (line in Coconut source)
    while True:  #186 (line in Coconut source)
        more = seen | {  #187 (line in Coconut source)
            x for p, q in edges for a, b in ((p, q), (q, p)) if a in seen for x in (b,)}  #188 (line in Coconut source)
        if more == seen:  #190 (line in Coconut source)
            return seen  #190 (line in Coconut source)
        try:  #190 (line in Coconut source)
            _coconut_tre_check_0 = reach is _coconut_recursive_func_0  #190 (line in Coconut source)
        except _coconut.NameError:  #190 (line in Coconut source)
            _coconut_tre_check_0 = False  #190 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #190 (line in Coconut source)
            (edges, seen,) = (edges, more,)  #190 (line in Coconut source)
            continue  #190 (line in Coconut source)
        else:  #190 (line in Coconut source)
            return _coconut_tail_call_of(reach)(edges, more)  #190 (line in Coconut source)
        return None  #186 (line in Coconut source)


_coconut_recursive_func_0 = reach  #186 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(reach)  #186 (line in Coconut source)


def treeEdges(tree: T.Any) -> T.List[T.Any]:  #193 (line in Coconut source)
    return [e  #194 (line in Coconut source)
        for child in tree.subForest  #195 (line in Coconut source)
        for e in [(tree.rootLabel, child.rootLabel), *treeEdges(child)]]  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(treeEdges)  #193 (line in Coconut source)


@pytest.mark.parametrize("seed", SEEDS)  #200 (line in Coconut source)
def test_pairs_and_disks(seed):  #201 (line in Coconut source)
    r = Random(seed)  #202 (line in Coconut source)
    ps = points(r, 20, r.choice([3, 20, 1000])) + [Point2(1, 1),]  #203 (line in Coconut source)
    dist = lambda pq: squaredEuclideanDist(*pq)  #204 (line in Coconut source)
    assert dist(closestPair(ps)) == dist(ClosestPairNaive.closestPair(ps))  #205 (line in Coconut source)
    assert dist(fromJust(diametralPair(ps))) == dist(  #206 (line in Coconut source)
        fromJust(DiameterNaive.diametralPair(ps)))  #207 (line in Coconut source)
    assert diameter(ps) == DiameterNaive.diameter(ps)  #209 (line in Coconut source)
    few = ps[-8:]  #210 (line in Coconut source)
    disk = smallestEnclosingDisk(few)  #211 (line in Coconut source)
    assert disk.enclosingDisk == DiskNaive.smallestEnclosingDisk(few).enclosingDisk  #212 (line in Coconut source)
    assert DiskNaive.enclosesAll(disk, few)  #213 (line in Coconut source)
    assert DiskNaive.enclosesAll(smallestEnclosingDisk(ps), ps)  #214 (line in Coconut source)
    assert all(  #215 (line in Coconut source)
        (squaredEuclideanDist(p, disk.enclosingDisk.center)  #216 (line in Coconut source)
        == disk.enclosingDisk.squaredRadius  #217 (line in Coconut source)
        for p in disk.definingPoints))  #218 (line in Coconut source)



def heightAt(x: T.Any, l: T.Any) -> T.Any:  #222 (line in Coconut source)
    a, b = fromJust(toLinearFunction(l))  #223 (line in Coconut source)
    return a * x + b  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(heightAt)  #222 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def segment(r: Random, n: int) -> LineSegment:  #227 (line in Coconut source)
    end = lambda: (Open if r.random() < 0.3 else Closed)(  #228 (line in Coconut source)
        Point2(r.randint(0, n), r.randint(0, n)))  #229 (line in Coconut source)
    a, b = end(), end()  #231 (line in Coconut source)
    if a.x != b.x:  #232 (line in Coconut source)
        return _coconut_tail_call_of(LineSegment)(a, b)  #232 (line in Coconut source)
    return _coconut_tail_call_of(segment)(r, n)  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(segment)  #227 (line in Coconut source)


@pytest.mark.parametrize("seed", SEEDS)  #235 (line in Coconut source)
def test_segment_intersections(seed):  #236 (line in Coconut source)
    r = Random(seed)  #237 (line in Coconut source)
    n = r.choice([2, 3, 5, 20])  #238 (line in Coconut source)
    segments = [segment(r, n) for _ in range(r.randint(2, 9))]  #239 (line in Coconut source)
    found, naive = intersections(segments), SegmentsNaive.intersections(segments)  #240 (line in Coconut source)
    those = lambda a: {s for part in tuple(a) for s in part}  #241 (line in Coconut source)
    assert all((p in found and those(a) <= those(found[p]) for p, a in naive.items()))  #242 (line in Coconut source)
    assert all(  #243 (line in Coconut source)
        (any((intersects(s, t) for s, t in combinations(segments, 2) if {s, t} <= those(a)))  #244 (line in Coconut source)
        for a in found.values()))  #245 (line in Coconut source)
    assert hasIntersections(segments) == bool(naive)  #247 (line in Coconut source)
    assert set(interiorIntersections(segments)) == {  #248 (line in Coconut source)
        p for p, a in found.items() if a.interiorTo}  #249 (line in Coconut source)



def test_self_intersections():  #253 (line in Coconut source)
    bow = fromPoints([Point2(0, 0), Point2(2, 2), Point2(2, 0), Point2(0, 3)])  #254 (line in Coconut source)
    assert hasSelfIntersections(bow)  #255 (line in Coconut source)
    assert not hasSelfIntersections(  #256 (line in Coconut source)
        fromPoints([Point2(0, 0), Point2(2, 0), Point2(1, 1), Point2(0, 3)]))  #257 (line in Coconut source)



@_coconut_tco  #261 (line in Coconut source)
def halfPlane(r: Random) -> HalfSpace:  #261 (line in Coconut source)
    while True:  #261 (line in Coconut source)
        n = Vector2(r.randint(-3, 3), r.randint(-3, 3))  #262 (line in Coconut source)
        p = Point2(r.randint(-5, 5), r.randint(-5, 5))  #263 (line in Coconut source)
        if n.x != 0 or n.y != 0:  #264 (line in Coconut source)
            return _coconut_tail_call_of(HalfSpace)(HyperPlane(p, n))  #264 (line in Coconut source)
        try:  #264 (line in Coconut source)
            _coconut_tre_check_0 = halfPlane is _coconut_recursive_func_1  #264 (line in Coconut source)
        except _coconut.NameError:  #264 (line in Coconut source)
            _coconut_tre_check_0 = False  #264 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #264 (line in Coconut source)
            continue  #264 (line in Coconut source)
        else:  #264 (line in Coconut source)
            return _coconut_tail_call_of(halfPlane)(r)  #264 (line in Coconut source)
        return None  #261 (line in Coconut source)


_coconut_recursive_func_1 = halfPlane  #261 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(halfPlane)  #261 (line in Coconut source)


def corners(halves: T.List[HalfSpace]) -> T.List[T.Any]:  #267 (line in Coconut source)
    return [p  #268 (line in Coconut source)
        for g, h in combinations(halves, 2)  #269 (line in Coconut source)
        for p in [  #270 (line in Coconut source)
            (intersect)(Line(g.boundingPlane.inPlane, turned(g)), Line(  #271 (line in Coconut source)
                h.boundingPlane.inPlane, turned(h))),] if  #272 (line in Coconut source)
        (isinstance)(p, Point)]  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(corners)  #267 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def turned(h: HalfSpace) -> T.Any:  #279 (line in Coconut source)
    return _coconut_tail_call_of(Vector2)(  #279 (line in Coconut source)
        -h.boundingPlane.normalVec.y, h.boundingPlane.normalVec.x)  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(turned)  #279 (line in Coconut source)


@pytest.mark.parametrize("seed", range(600))  #284 (line in Coconut source)
def test_linear_programs(seed):  #285 (line in Coconut source)
    r = Random(seed)  #286 (line in Coconut source)
    halves = [halfPlane(r) for _ in range(r.randint(1, 7))]  #287 (line in Coconut source)
    c = Vector2(r.randint(-3, 3), r.randint(-3, 3))  #288 (line in Coconut source)
    value = lambda p: c.x * p.x + c.y * p.y  #289 (line in Coconut source)
    feasible = [p for p in corners(halves) if all((intersects(p, h) for h in halves))]  #290 (line in Coconut source)
    found: T.Any = solveLinearProgram(LinearProgram(c, halves))  #291 (line in Coconut source)
    if found == NoSolution():  #292 (line in Coconut source)
        # Boxes around what's asked for show that nothing at all is in all of them.
        assert not feasible  #294 (line in Coconut source)
        box = [  #295 (line in Coconut source)
            HalfSpace(HyperPlane(Point2(x * 999, y * 999), Vector2(-x, -y)))  #296 (line in Coconut source)
            for x, y in ((1, 0), (-1, 0), (0, 1), (0, -1))]  #297 (line in Coconut source)
        assert not [  #299 (line in Coconut source)
            p  #300 (line in Coconut source)
            for p in corners([*halves, *box])  #301 (line in Coconut source)
            if all((intersects(p, h) for h in [*halves, *box]))]  #302 (line in Coconut source)
    elif (isinstance)(found, Single):  #304 (line in Coconut source)
        assert all((intersects(found.solution, h) for h in halves))  #305 (line in Coconut source)
        assert all((value(p) <= value(found.solution) for p in feasible))  #306 (line in Coconut source)
        assert solveBoundedLinearProgram(LinearProgram(c, halves)) == Just(  #307 (line in Coconut source)
            found.solution)  #308 (line in Coconut source)
    else:  #310 (line in Coconut source)
        line = found.direction  #311 (line in Coconut source)
        far = line.startPoint + line.halfLineDirection * 10**6  #312 (line in Coconut source)
        assert all(  #313 (line in Coconut source)
            (intersects(p, h) for p in (line.startPoint, far) for h in halves))  #314 (line in Coconut source)
        assert value(far) > value(line.startPoint)  #316 (line in Coconut source)



def test_separating_lines():  #319 (line in Coconut source)
    reds = [Point2(0, 0), Point2(4, 1), Point2(2, 3)]  #320 (line in Coconut source)
    line = fromJust(separatingLine(reds, [Point2(0, 9), Point2(3, 7), Point2(5, 5)]))  #321 (line in Coconut source)
    assert all((heightAt(p.x, line) >= p.y for p in reds))  #322 (line in Coconut source)
    assert separatingLine(reds, [Point2(2, 1),]) == nothing  #323 (line in Coconut source)
    assert separatingLine(reds, [Point2(4, 0), Point2(6, 9)]) == Just(verticalLine(4))  #324 (line in Coconut source)
    assert strictVerticalSeparatingLine(reds, [Point2(-4, 0),]) == Just(verticalLine(-2))  #325 (line in Coconut source)
    assert strictVerticalSeparatingLine(reds, [Point2(0, 0),]) == nothing  #326 (line in Coconut source)



@pytest.mark.parametrize("seed", range(40))  #329 (line in Coconut source)
def test_separating_random_points(seed):  #330 (line in Coconut source)
    r = Random(seed)  #331 (line in Coconut source)
    reds, blues = points(r, 5, 9), points(r, 5, 9)  #332 (line in Coconut source)
    found: T.Any = separatingLine(reds, blues)  #333 (line in Coconut source)
    sides = lambda l, ps: {compare(side(l, p), 0) for p in ps} - {EQ()}  #334 (line in Coconut source)
    overlap = [  #335 (line in Coconut source)
        l  #336 (line in Coconut source)
        for p, q in combinations({*reds, *blues}, 2)  #337 (line in Coconut source)
        for l in [Line(p, q - p),]  #338 (line in Coconut source)
        if len(sides(l, reds)) < 2  #339 (line in Coconut source)
        and len(sides(l, blues)) < 2  #340 (line in Coconut source)
        and not (sides(l, reds) & sides(l, blues))]  #341 (line in Coconut source)
    assert (found == nothing) == (not overlap and len({*reds, *blues}) > 1)  #343 (line in Coconut source)
    if found != nothing:  #344 (line in Coconut source)
        red, blue = sides(found.x, reds), sides(found.x, blues)  #345 (line in Coconut source)
        assert len(red) < 2 and len(blue) < 2 and not red & blue  #346 (line in Coconut source)



@_coconut_tco  #349 (line in Coconut source)
def side(l: T.Any, p: T.Any) -> T.Any:  #349 (line in Coconut source)
    return _coconut_tail_call_of(turn)(  #349 (line in Coconut source)
        l.anchorPoint, l.anchorPoint + l.direction, p)  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(side)  #349 (line in Coconut source)


def test_one_dimension():  #354 (line in Coconut source)
    from prelude.Data.Geometry.Internal import HalfLine  #355 (line in Coconut source)

    x = Line(Point2(0, 0), Vector2(2, 0))  #357 (line in Coconut source)
    halves = [  #358 (line in Coconut source)
        HalfLine(Point2(3, 0), Vector2(1, 0)),  #359 (line in Coconut source)
        HalfLine(Point2(8, 0), Vector2(-5, 0))]  #360 (line in Coconut source)
    assert oneDLinearProgramming(Vector2(1, 1), x, halves) == Just(Point2(8, 0))  #362 (line in Coconut source)
    assert oneDLinearProgramming(Vector2(-1, 1), x, halves) == Just(Point2(3, 0))  #363 (line in Coconut source)
    assert oneDLinearProgramming(Vector2(1, 1), x, halves[:1]) == nothing  #364 (line in Coconut source)



@pytest.mark.parametrize("seed", range(60))  #367 (line in Coconut source)
def test_lower_envelope(seed):  #368 (line in Coconut source)
    r = Random(seed)  #369 (line in Coconut source)
    lines = [  #370 (line in Coconut source)
        Ext(fromLinearFunction(r.randint(-4, 4), r.randint(-9, 9)), i) for i in range(8)]  #371 (line in Coconut source)
    found = lowerEnvelope(lines)  #373 (line in Coconut source)
    turns = vertices(found)  #374 (line in Coconut source)
    xs = [p.core.x for p in turns]  #375 (line in Coconut source)
    assert xs == sorted(set(xs))  #376 (line in Coconut source)
    assert all(  #377 (line in Coconut source)
        (heightAt(p.core.x, lines[i].core)  #378 (line in Coconut source)
        == p.core.y  #379 (line in Coconut source)
        == min((heightAt(p.core.x, l.core) for l in lines))  #380 (line in Coconut source)
        for p in turns  #381 (line in Coconut source)
        for i in p.extra))  #382 (line in Coconut source)
    assert heightAt(-100, found[0].core) == min((heightAt(-100, l.core) for l in lines))  #384 (line in Coconut source)
    assert heightAt(100, found[-1].core) == min((heightAt(100, l.core) for l in lines))  #385 (line in Coconut source)



@pytest.mark.parametrize("seed", range(40))  #388 (line in Coconut source)
def test_simpler_lines(seed):  #389 (line in Coconut source)
    r = Random(seed)  #390 (line in Coconut source)
    line = PolyLine([Point2(i, r.randint(0, 3)) for i in range(9)])  #391 (line in Coconut source)
    for_ = [(f(1, line), f) for f in (douglasPeucker, simplify)]  #392 (line in Coconut source)
    assert len(for_[1][0].points) <= len(for_[0][0].points)  #393 (line in Coconut source)
    assert all(  #394 (line in Coconut source)
        (short.points[0] == line.points[0] and short.points[-1] == line.points[-1]  #395 (line in Coconut source)
        for short, _ in for_))  #396 (line in Coconut source)
    assert all(  #398 (line in Coconut source)
        (min(  #399 (line in Coconut source)
            (sqDistanceToSeg(p, ClosedLineSegment(a, b))  #400 (line in Coconut source)
            for a, b in zip(short.points, short.points[1:])))  #401 (line in Coconut source)
        <= 1  #403 (line in Coconut source)
        for short, _ in for_  #404 (line in Coconut source)
        for p in line.points))  #405 (line in Coconut source)



def test_frechet_distance():  #409 (line in Coconut source)
    a = [Point2(0, 0), Point2(1, 0), Point2(2, 0)]  #410 (line in Coconut source)
    b = [Point2(0, 1), Point2(1, 2), Point2(2, 1)]  #411 (line in Coconut source)
    assert discreteFrechetDistance(a, b) == 4  #412 (line in Coconut source)
    assert discreteFrechetDistance(a, a[:1]) == 4  #413 (line in Coconut source)
    assert discreteFrechetDistance(a, a) == 0  #414 (line in Coconut source)
