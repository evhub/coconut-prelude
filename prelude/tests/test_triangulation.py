#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfc08f3fa

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_triangulation.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for triangulations of polygons, and for what's made from them."""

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
from math import sqrt  #6 (line in Coconut source)
from random import Random  #7 (line in Coconut source)

import pytest  #9 (line in Coconut source)

from prelude.Algorithms.Geometry.PolygonTriangulation import computeDiagonals  #11 (line in Coconut source)
from prelude.Algorithms.Geometry.PolygonTriangulation import triangles  #11 (line in Coconut source)
from prelude.Algorithms.Geometry.PolygonTriangulation import triangulate  #11 (line in Coconut source)
from prelude.Algorithms.Geometry.PolygonTriangulation.EarClip import earClip  #16 (line in Coconut source)
from prelude.Algorithms.Geometry.PolygonTriangulation.EarClip import earClipRandom  #16 (line in Coconut source)
from prelude.Algorithms.Geometry.PolygonTriangulation.MakeMonotone import classifyVertices  #20 (line in Coconut source)
from prelude.Algorithms.Geometry.PolygonTriangulation.MakeMonotone import End  #20 (line in Coconut source)
from prelude.Algorithms.Geometry.PolygonTriangulation.MakeMonotone import makeMonotone  #20 (line in Coconut source)
from prelude.Algorithms.Geometry.PolygonTriangulation.MakeMonotone import Merge  #20 (line in Coconut source)
from prelude.Algorithms.Geometry.PolygonTriangulation.MakeMonotone import Start  #20 (line in Coconut source)
from prelude.Algorithms.Geometry.RayShooting import firstHit  #27 (line in Coconut source)
from prelude.Algorithms.Geometry.SSSP import pathTo  #28 (line in Coconut source)
from prelude.Algorithms.Geometry.SSSP import sssp  #28 (line in Coconut source)
from prelude.Algorithms.Geometry.SSSP.Naive import sssp as naiveSSSP  #29 (line in Coconut source)
from prelude.Algorithms.Geometry.VisibilityPolygon import visibilityPolygon  #30 (line in Coconut source)
from prelude.Algorithms.Geometry.VisibilityPolygon import visibilityPolygonFromVertex  #30 (line in Coconut source)
from prelude.Algorithms.Geometry.WSPD import fairSplitTree  #34 (line in Coconut source)
from prelude.Algorithms.Geometry.WSPD import groupOf  #34 (line in Coconut source)
from prelude.Algorithms.Geometry.WSPD import wellSeparatedPairs  #34 (line in Coconut source)
from prelude.Data.Ext import coreOf  #39 (line in Coconut source)
from prelude.Data.Ext import Ext  #39 (line in Coconut source)
from prelude.Data.Geometry.Arrangement import constructArrangement  #40 (line in Coconut source)
from prelude.Data.Geometry.Arrangement import findStart  #40 (line in Coconut source)
from prelude.Data.Geometry.Arrangement import follow  #40 (line in Coconut source)
from prelude.Data.Geometry.Arrangement import traverseLine  #40 (line in Coconut source)
from prelude.Data.Geometry.Boundary import Inside  #46 (line in Coconut source)
from prelude.Data.Geometry.HalfLine import HalfLine  #47 (line in Coconut source)
from prelude.Data.Geometry.Line import Line  #48 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import internalFacePolygons  #49 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import numFaces  #49 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import numVertices  #49 (line in Coconut source)
from prelude.Data.Geometry.Point import Point2  #54 (line in Coconut source)
from prelude.Data.Geometry.Point import squaredEuclideanDist  #54 (line in Coconut source)
from prelude.Data.Geometry.Point import turn  #54 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import area  #55 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import fromPoints  #55 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import inPolygon  #55 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import insidePolygon  #55 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import isSimple  #55 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import MultiPolygon  #55 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import Polygon  #55 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import polygonVertices  #55 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import size  #55 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import toPoints  #55 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Monotone import isMonotone  #67 (line in Coconut source)
from prelude.Data.Geometry.Transformation import translateBy  #68 (line in Coconut source)
from prelude.Data.Geometry.Triangle import area as triangleArea  #69 (line in Coconut source)
from prelude.Data.Geometry.Vector import quotient  #70 (line in Coconut source)
from prelude.Data.Geometry.Vector import Vector2  #70 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #71 (line in Coconut source)
from prelude.base.types import Just  #72 (line in Coconut source)
from prelude.base.types import nothing  #72 (line in Coconut source)
from prelude.tests.geometry_helpers import p2  #73 (line in Coconut source)
from prelude.tests.geometry_helpers import randomPolygon  #73 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def simplePolygon(r: Random, n: int) -> Polygon[T.Any]:  #76 (line in Coconut source)
    while True:  #76 (line in Coconut source)
        found = randomPolygon(r, n)  #77 (line in Coconut source)
        if isSimple(found):  #78 (line in Coconut source)
            return found  #78 (line in Coconut source)
        try:  #78 (line in Coconut source)
            _coconut_tre_check_0 = simplePolygon is _coconut_recursive_func_0  #78 (line in Coconut source)
        except _coconut.NameError:  #78 (line in Coconut source)
            _coconut_tre_check_0 = False  #78 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #78 (line in Coconut source)
            continue  #78 (line in Coconut source)
        else:  #78 (line in Coconut source)
            return _coconut_tail_call_of(simplePolygon)(r, n)  #78 (line in Coconut source)
        return None  #76 (line in Coconut source)


_coconut_recursive_func_0 = simplePolygon  #76 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(simplePolygon)  #76 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def withHoles(r: Random) -> Polygon[T.Any]:  #81 (line in Coconut source)
    """A big polygon with small ones in some cells of a grid."""  #82 (line in Coconut source)
    holes = [  #83 (line in Coconut source)
        translateBy(Vector2(10 * x + 1, 10 * y + 1), simplePolygon(r, 6))  #84 (line in Coconut source)
        for x in range(3)  #85 (line in Coconut source)
        for y in range(3)  #86 (line in Coconut source)
        if r.random() < 0.6]  #87 (line in Coconut source)
    return _coconut_tail_call_of(MultiPolygon)(  #89 (line in Coconut source)
        fromPoints([Point2(-5, -3), Point2(40, 0), Point2(31, 31), Point2(0, 30)]), holes)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withHoles)  #81 (line in Coconut source)


def checked(polygon: Polygon[T.Any], holes: int) -> None:  #94 (line in Coconut source)
    n = size(polygon)  #95 (line in Coconut source)
    diagonals = computeDiagonals(polygon)  #96 (line in Coconut source)
    assert len(diagonals) == n + 3 * holes - 3  #97 (line in Coconut source)
    found = triangles(polygon)  #98 (line in Coconut source)
    assert len(found) == n + 2 * holes - 2  #99 (line in Coconut source)
    assert sum(map(triangleArea, found)) == area(polygon)  #100 (line in Coconut source)
    assert all((turn(*(coreOf(p) for p in t)) > 0 for t in found))  #101 (line in Coconut source)
    assert {p for t in found for p in t} == set(polygonVertices(polygon))  #102 (line in Coconut source)
    parts = [  #103 (line in Coconut source)
        x.core  #104 (line in Coconut source)
        for _, x in internalFacePolygons(makeMonotone(polygon))  #105 (line in Coconut source)
        if x.extra == Inside()]  #106 (line in Coconut source)
    assert sum(map(area, parts)) == area(polygon)  #108 (line in Coconut source)
    assert all((isMonotone(Vector2(0, 1), part) for part in parts))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checked)  #94 (line in Coconut source)


@pytest.mark.parametrize("seed", range(200))  #112 (line in Coconut source)
def test_triangulations(seed):  #113 (line in Coconut source)
    checked(simplePolygon(Random(seed), 30), 0)  #114 (line in Coconut source)



@pytest.mark.parametrize("seed", range(40))  #117 (line in Coconut source)
def test_triangulations_with_holes(seed):  #118 (line in Coconut source)
    polygon = withHoles(Random(seed))  #119 (line in Coconut source)
    checked(  #120 (line in Coconut source)
        polygon,  #121 (line in Coconut source)
        len(T.cast(T.Any, polygon).holes) if (isinstance)(polygon, MultiPolygon) else 0)  #122 (line in Coconut source)



def test_types_of_vertices():  #126 (line in Coconut source)
    chevron = fromPoints([Point2(0, 4), Point2(4, 0), Point2(8, 4), Point2(4, 2)])  #127 (line in Coconut source)
    assert [p.extra.extra for p in polygonVertices(classifyVertices(chevron))] == [  #128 (line in Coconut source)
        Start(), End(), Start(), Merge()]  #129 (line in Coconut source)
    found = triangulate(chevron)  #131 (line in Coconut source)
    assert numFaces(found) == 3 and numVertices(found) == 4  #132 (line in Coconut source)



@pytest.mark.parametrize("seed", range(150))  #135 (line in Coconut source)
def test_ear_clipping(seed):  #136 (line in Coconut source)
    polygon = simplePolygon(Random(seed), 20)  #137 (line in Coconut source)
    ring = toPoints(polygon)  #138 (line in Coconut source)
    for_ = [list(earClip(polygon)), list(earClipRandom(polygon))]  #139 (line in Coconut source)
    assert [len(found) for found in for_] == [len(ring) - 2,] * 2  #140 (line in Coconut source)
    assert all(  #141 (line in Coconut source)
        (turn(ring[i], ring[j], ring[k]) > 0 for found in for_ for i, j, k in found))  #142 (line in Coconut source)
    assert [  #144 (line in Coconut source)
        sum((quotient(turn(ring[i], ring[j], ring[k]), 2) for i, j, k in found))  #145 (line in Coconut source)
        for found in for_  #146 (line in Coconut source)
        ] == [area(polygon),] * 2  #147 (line in Coconut source)



def lengths(polygon: Polygon[T.Any], parents: T.List[int]) -> T.List[float]:  #150 (line in Coconut source)
    ring = toPoints(polygon)  #151 (line in Coconut source)
    return [  #152 (line in Coconut source)
        sum(  #153 (line in Coconut source)
            (sqrt(squaredEuclideanDist(ring[a], ring[b]))  #154 (line in Coconut source)
            for path in [pathTo(i, parents),]  #155 (line in Coconut source)
            for a, b in zip(path, path[1:])))  #156 (line in Coconut source)
        for i in range(len(ring))]  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lengths)  #150 (line in Coconut source)


@pytest.mark.parametrize("seed", range(200))  #162 (line in Coconut source)
def test_shortest_paths(seed):  #163 (line in Coconut source)
    polygon = simplePolygon(Random(seed), 20)  #164 (line in Coconut source)
    assert lengths(polygon, sssp(polygon)) == pytest.approx(  #165 (line in Coconut source)
        lengths(polygon, naiveSSSP(polygon)))  #166 (line in Coconut source)



def sees(polygon: Polygon[T.Any], p: T.Any, q: T.Any) -> bool:  #170 (line in Coconut source)
    """Whether q is strictly visible: nothing of the boundary is between p and q."""  #171 (line in Coconut source)
    ring = toPoints(polygon)  #172 (line in Coconut source)
    return inPolygon(q, polygon) == Inside() and all(  #173 (line in Coconut source)
        (turn(a, b, p) * turn(a, b, q) > 0 or turn(p, q, a) * turn(p, q, b) > 0  #174 (line in Coconut source)
        for a, b in zip(ring, [*ring[1:], ring[0]])  #175 (line in Coconut source)
        if p not in (a, b) and turn(a, b, p) != 0))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sees)  #170 (line in Coconut source)


@pytest.mark.parametrize("seed", range(250))  #180 (line in Coconut source)
def test_visibility(seed):  #181 (line in Coconut source)
    r = Random(seed)  #182 (line in Coconut source)
    polygon = simplePolygon(r, 14)  #183 (line in Coconut source)
    ring = toPoints(polygon)  #184 (line in Coconut source)
    place = lambda: Point2(  #185 (line in Coconut source)
        Fraction(r.randint(0, 800), 101), Fraction(r.randint(0, 800), 103))  #186 (line in Coconut source)
    inner = [p for p in (place() for _ in range(30)) if insidePolygon(p, polygon)][:2]  #188 (line in Coconut source)
    middle = ring[0] + (ring[1] - ring[0]) * Fraction(1, 3)  #189 (line in Coconut source)
    for_ = [  #190 (line in Coconut source)
        *((p, visibilityPolygon(p, polygon)) for p in [*inner, middle]),  #191 (line in Coconut source)
        (ring[0], visibilityPolygonFromVertex(polygon, 0))]  #192 (line in Coconut source)
    tried = [place() for _ in range(60)]  #194 (line in Coconut source)
    assert all(  #195 (line in Coconut source)
        (sees(polygon, p, q) == insidePolygon(q, visible)  #196 (line in Coconut source)
        for p, visible in for_  #197 (line in Coconut source)
        for q in tried))  #198 (line in Coconut source)



def test_visibility_with_holes():  #202 (line in Coconut source)
    square = fromPoints([Point2(0, 0), Point2(10, 0), Point2(10, 10), Point2(0, 10)])  #203 (line in Coconut source)
    hole = fromPoints([Point2(4, 4), Point2(6, 4), Point2(6, 6), Point2(4, 6)])  #204 (line in Coconut source)
    found = visibilityPolygon(Point2(0, 5), MultiPolygon(square, [hole,]))  #205 (line in Coconut source)
    # the shadow is from a side of 2 at 4 to one of 5 at 10
    assert area(found) == 100 - Fraction(7, 2) * 6  #207 (line in Coconut source)



def test_rays():  #210 (line in Coconut source)
    square = fromPoints([Point2(0, 0), Point2(4, 0), Point2(4, 4), Point2(0, 4)])  #211 (line in Coconut source)
    hit = firstHit(HalfLine(Point2(1, 1), Vector2(1, 0)), square)  #212 (line in Coconut source)
    assert fromJust(hit).start == Point2(4, 0)  #213 (line in Coconut source)
    assert firstHit(HalfLine(Point2(9, 1), Vector2(1, 0)), square) == nothing  #214 (line in Coconut source)



@pytest.mark.parametrize("seed", range(40))  #217 (line in Coconut source)
def test_well_separated_pairs(seed):  #218 (line in Coconut source)
    r = Random(seed)  #219 (line in Coconut source)
    points = list({p2(r, 40) for _ in range(r.randint(1, 30))})  #220 (line in Coconut source)
    pairs = [  #221 (line in Coconut source)
        (groupOf(a), groupOf(b)) for a, b in wellSeparatedPairs(2, fairSplitTree(points))]  #222 (line in Coconut source)
    both = [frozenset((p, q)) for a, b in pairs for p in a for q in b]  #224 (line in Coconut source)
    assert len(both) == len(set(both)) == len(points) * (len(points) - 1) // 2  #225 (line in Coconut source)
    # Any two of a pair's points are at most three times as far apart as any others.
    assert all(  #227 (line in Coconut source)
        (max(far) <= 9 * min(far)  #228 (line in Coconut source)
        for a, b in pairs  #229 (line in Coconut source)
        for far in [[squaredEuclideanDist(p, q) for p in a for q in b],]))  #230 (line in Coconut source)



@pytest.mark.parametrize("seed", range(40))  #234 (line in Coconut source)
def test_arrangements(seed):  #235 (line in Coconut source)
    r = Random(seed)  #236 (line in Coconut source)
    lines = reduce(  #237 (line in Coconut source)
        lambda found, l: found if l in found else [*found, l], [  #238 (line in Coconut source)
            Line(p2(r, 5), Vector2(r.randint(0, 3), r.randint(1, 3)))  #240 (line in Coconut source)
            for _ in range(r.randint(1, 8))],  #241 (line in Coconut source)
        T.cast(T.Any, []))  #243 (line in Coconut source)
    found = constructArrangement([Ext(l, i) for i, l in enumerate(lines)])  #245 (line in Coconut source)
    at = [  #246 (line in Coconut source)
        q  #247 (line in Coconut source)
        for l, m in combinations(lines, 2)  #248 (line in Coconut source)
        for q in [meeting(l, m),]  #249 (line in Coconut source)
        if q is not None]  #250 (line in Coconut source)
    through = {  #252 (line in Coconut source)
        q: sum((turn(l.anchorPoint, l.anchorPoint + l.direction, q) == 0 for l in lines))  #253 (line in Coconut source)
        for q in at}  #254 (line in Coconut source)
    # Each line adds a face, and another one for every time that it meets earlier ones.
    assert numFaces(found.subdivision) - 1 == 1 + len(lines) + sum(  #257 (line in Coconut source)
        (n - 1 for n in through.values()))  #258 (line in Coconut source)
    assert len(found.unboundedIntersections) == 2 * len(lines)  #260 (line in Coconut source)
    assert all(  #261 (line in Coconut source)
        (len(along) == 1 + len([  #262 (line in Coconut source)
                q  #264 (line in Coconut source)
                for q in through  #265 (line in Coconut source)
                if turn(l.anchorPoint, l.anchorPoint + l.direction, q) == 0])  #266 (line in Coconut source)
        and findStart(l, found) == Just(along[0])  #269 (line in Coconut source)
        and [follow(found, d) for d in along] == [*(Just(d) for d in along[1:]), nothing]  #270 (line in Coconut source)
        for l in lines  #271 (line in Coconut source)
        for along in [traverseLine(l, found),]))  #272 (line in Coconut source)



def meeting(l: T.Any, m: T.Any) -> T.Any:  #276 (line in Coconut source)
    d = l.direction.x * m.direction.y - l.direction.y * m.direction.x  #277 (line in Coconut source)
    v = m.anchorPoint - l.anchorPoint  #278 (line in Coconut source)
    return (  #279 (line in Coconut source)
        None  #280 (line in Coconut source)
        if d == 0  #281 (line in Coconut source)
        else l.anchorPoint  #282 (line in Coconut source)
        + l.direction * quotient(v.x * m.direction.y - v.y * m.direction.x, d))  #283 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(meeting)  #276 (line in Coconut source)
