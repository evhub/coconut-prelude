#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xae544bf0

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_geometry_trees.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for trees of intervals and points, and for Bézier curves."""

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
from random import Random  #5 (line in Coconut source)

import pytest  #7 (line in Coconut source)

import prelude.Data.Geometry.IntervalTree as IntervalTree  #9 (line in Coconut source)
import prelude.Data.Geometry.PrioritySearchTree as PrioritySearchTree  #10 (line in Coconut source)
import prelude.Data.Geometry.QuadTree as QuadTree  #11 (line in Coconut source)
import prelude.Data.Geometry.RangeTree as RangeTree  #12 (line in Coconut source)
import prelude.Data.Geometry.SegmentTree as SegmentTree  #13 (line in Coconut source)
from prelude.base.types import ErrorCall  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.Data.Ext import Ext  #15 (line in Coconut source)
import prelude.Data.Geometry.BezierSpline as Bezier  #16 (line in Coconut source)
from prelude.Data.Geometry.BezierSpline import BezierSpline  #17 (line in Coconut source)
from prelude.Data.Geometry.Box import Box  #18 (line in Coconut source)
from prelude.Data.Geometry.Box import inBox  #18 (line in Coconut source)
from prelude.Data.Geometry.KDTree import buildKDTree  #19 (line in Coconut source)
from prelude.Data.Geometry.KDTree import reportSubTree  #19 (line in Coconut source)
from prelude.Data.Geometry.KDTree import searchKDTree  #19 (line in Coconut source)
from prelude.Data.Geometry.Point import point  #20 (line in Coconut source)
from prelude.Data.Geometry.Point import Point2  #20 (line in Coconut source)
from prelude.Data.Geometry.Point import squaredEuclideanDist  #20 (line in Coconut source)
from prelude.Data.Geometry.Polygon import fromPoints  #25 (line in Coconut source)
from prelude.Data.Geometry.Polygon import isStarShaped  #25 (line in Coconut source)
from prelude.Data.Geometry.Polygon import toPoints  #25 (line in Coconut source)
from prelude.Data.Geometry.Vector import Vector2  #26 (line in Coconut source)
from prelude.Data.Monoid import Sum  #27 (line in Coconut source)
from prelude.Data.Range import Closed  #28 (line in Coconut source)
from prelude.Data.Range import ClosedRange  #28 (line in Coconut source)
from prelude.Data.Range import inRange  #28 (line in Coconut source)
from prelude.Data.Range import Open  #28 (line in Coconut source)
from prelude.Data.Range import Range  #28 (line in Coconut source)
from prelude.tests.geometry_helpers import p2  #29 (line in Coconut source)
from prelude.tests.helpers import raised  #30 (line in Coconut source)
from prelude.tests.test_triangulation import simplePolygon  #31 (line in Coconut source)


@_coconut_tco  #34 (line in Coconut source)
def someRange(r: Random) -> Range[int]:  #34 (line in Coconut source)
    a, b = sorted((r.randint(0, 20) for _ in range(2)))  #35 (line in Coconut source)
    if a == b:  #36 (line in Coconut source)
        return _coconut_tail_call_of(ClosedRange)(a, b)  #37 (line in Coconut source)
    low, high = (r.choice([Open, Closed]) for _ in range(2))  #38 (line in Coconut source)
    return _coconut_tail_call_of(Range)(low(a), high(b))  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(someRange)  #34 (line in Coconut source)


@pytest.mark.parametrize("seed", range(150))  #42 (line in Coconut source)
def test_intervals(seed):  #43 (line in Coconut source)
    r = Random(seed)  #44 (line in Coconut source)
    given = [Ext(someRange(r), i) for i in range(r.randint(0, 20))]  #45 (line in Coconut source)
    places = [Fraction(i, 2) for i in range(-2, 44)]  #46 (line in Coconut source)
    expected = [[i.extra for i in given if (inRange)(x, i.core)] for x in places]  #47 (line in Coconut source)
    found = IntervalTree.fromIntervals(given)  #48 (line in Coconut source)
    added = reduce(  #49 (line in Coconut source)
        lambda tree, i: IntervalTree.insert(i, tree),  #50 (line in Coconut source)
        given,  #51 (line in Coconut source)
        IntervalTree.createTree(r.sample(range(20), 5)))  #52 (line in Coconut source)
    for_ = [  #54 (line in Coconut source)
        [sorted((i.extra for i in IntervalTree.search(x, t))) for x in places]  #55 (line in Coconut source)
        for t in (found, added)]  #56 (line in Coconut source)
    assert for_ == [expected,] * 2  #58 (line in Coconut source)
    fewer = reduce(lambda tree, i: IntervalTree.delete(i, tree), given[::2], added)  #59 (line in Coconut source)
    assert sorted((i.extra for i in IntervalTree.toList(fewer))) == [  #60 (line in Coconut source)
        i.extra for i in given[1::2]]  #61 (line in Coconut source)
    assert sorted((i.extra for i in IntervalTree.toList(found))) == [  #63 (line in Coconut source)
        i.extra for i in given]  #64 (line in Coconut source)
    assert IntervalTree.stab(100, found) == []  #66 (line in Coconut source)
    sums = SegmentTree.fromIntervals(lambda i: Sum(2**i.extra), given)  #67 (line in Coconut source)
    assert [SegmentTree.search(x, sums) for x in places] == [  #68 (line in Coconut source)
        Just(Sum(sum((2**i for i in e)))) if e else nothing for e in expected]  #69 (line in Coconut source)



def test_intervals_of_a_segment_tree_made_before():  #73 (line in Coconut source)
    tree = SegmentTree.createTree([1, 3, 7])  #74 (line in Coconut source)
    both = (  #75 (line in Coconut source)
        (SegmentTree.insert)(const("b"), ClosedRange(3, 7),  #78 (line in Coconut source)
        (SegmentTree.insert)(const("a"), ClosedRange(1, 7), tree)))  #77 (line in Coconut source)
    assert [sorted(SegmentTree.stab(x, both)) for x in (0, 1, 2, 3, 7, 8)] == [  #80 (line in Coconut source)
        [], ["a",], ["a",], ["a", "b"], ["a", "b"], []]  #81 (line in Coconut source)



@pytest.mark.parametrize("dimensions", [1, 2, 3])  #85 (line in Coconut source)
@pytest.mark.parametrize("seed", range(60))  #86 (line in Coconut source)
def test_points_in_boxes(seed, dimensions):  #87 (line in Coconut source)
    r = Random(seed)  #88 (line in Coconut source)
    points = [  #89 (line in Coconut source)
        Ext(point(*(r.randint(0, 20) for _ in range(dimensions))), i)  #90 (line in Coconut source)
        for i in range(r.randint(0, 40))]  #91 (line in Coconut source)
    ranges = [[someRange(r) for _ in range(dimensions)] for _ in range(10)]  #93 (line in Coconut source)
    tree = RangeTree.createRangeTree(points)  #94 (line in Coconut source)
    kd = buildKDTree(points)  #95 (line in Coconut source)
    boxes = [  #96 (line in Coconut source)
        Box(  #97 (line in Coconut source)
            point(*(x.lower.x for x in xs)), point(*(x.upper.x for x in xs)))  #98 (line in Coconut source)
        for xs in ranges]  #100 (line in Coconut source)
    within = lambda xs, p: all(((inRange)(c, x) for c, x in zip(p.core._coords(), xs)))  #102 (line in Coconut source)
    assert [sorted((p.extra for p in RangeTree.search(xs, tree))) for xs in ranges] == [  #103 (line in Coconut source)
        [p.extra for p in points if within(xs, p)] for xs in ranges]  #104 (line in Coconut source)
    assert [RangeTree.count(xs, tree) for xs in ranges] == [  #106 (line in Coconut source)
        len([p for p in points if within(xs, p)]) for xs in ranges]  #107 (line in Coconut source)
    assert [sorted((p.extra for p in searchKDTree(box, kd))) for box in boxes] == [  #109 (line in Coconut source)
        [p.extra for p in points if (inBox)(p.core, box)] for box in boxes]  #110 (line in Coconut source)
    assert len(reportSubTree(kd)) == len(RangeTree.toAscList(tree)) == len(points)  #112 (line in Coconut source)



@pytest.mark.parametrize("seed", range(100))  #115 (line in Coconut source)
def test_priority_search_trees(seed):  #116 (line in Coconut source)
    r = Random(seed)  #117 (line in Coconut source)
    points = [Ext(p2(r, 15), i) for i in range(r.randint(0, 40))]  #118 (line in Coconut source)
    queries = [(someRange(r), r.randint(0, 15)) for _ in range(20)]  #119 (line in Coconut source)
    half = len(points) // 2  #120 (line in Coconut source)
    trees = [  #121 (line in Coconut source)
        PrioritySearchTree.createTree(points),  #122 (line in Coconut source)
        reduce(  #123 (line in Coconut source)
            lambda tree, p: PrioritySearchTree.insert(p, tree),  #124 (line in Coconut source)
            points[half:],  #125 (line in Coconut source)
            PrioritySearchTree.createTree(points[:half]))]  #126 (line in Coconut source)
    found = [[  #129 (line in Coconut source)
            sorted((p.extra for p in PrioritySearchTree.queryRange(xs, y, t)))  #131 (line in Coconut source)
            for xs, y in queries]  #132 (line in Coconut source)
        for t in trees]  #134 (line in Coconut source)
    assert found == [[  #136 (line in Coconut source)
            [p.extra for p in points if (inRange)(p.core.x, xs) and p.core.y >= y]  #138 (line in Coconut source)
            for xs, y in queries],  #139 (line in Coconut source)
        ] * 2  #141 (line in Coconut source)



@pytest.mark.parametrize("seed", range(40))  #144 (line in Coconut source)
def test_quad_trees(seed):  #145 (line in Coconut source)
    r = Random(seed)  #146 (line in Coconut source)
    points = list({p2(r, 30) for _ in range(r.randint(1, 30))})  #147 (line in Coconut source)
    tree: T.Any = QuadTree.fromPoints(points)  #148 (line in Coconut source)
    assert sorted((p.x for p in QuadTree.leaves(tree) if p != nothing)) == sorted(points)  #149 (line in Coconut source)
    found: T.Any = [QuadTree.findLeaf(p, tree) for p in points]  #150 (line in Coconut source)
    assert [f.x.core for f in found] == [Just(p) for p in points]  #151 (line in Coconut source)
    assert all((QuadTree.inCell(p, f.x.extra) for p, f in zip(points, found)))  #152 (line in Coconut source)
    cells = [leaf.extra for leaf in QuadTree.leaves(QuadTree.withCells(tree))]  #153 (line in Coconut source)
    assert sum((QuadTree.cellWidth(c)**2 for c in cells)) == (  #154 (line in Coconut source)
        QuadTree.cellWidth(tree.startingCell)**2)  #155 (line in Coconut source)
    assert QuadTree.findLeaf(Point2(-50, 0), tree) == nothing  #157 (line in Coconut source)
    levels = QuadTree.perLevel(tree)  #158 (line in Coconut source)
    assert len(levels) == QuadTree.height(tree.tree)  #159 (line in Coconut source)
    assert sum((1 for level in levels for n in level if (isinstance)(n, Right))) == len(  #160 (line in Coconut source)
        cells)  #161 (line in Coconut source)



def test_zeros():  #165 (line in Coconut source)
    start = QuadTree.Cell(3, Point2(0, 0))  #166 (line in Coconut source)
    circle = QuadTree.fromZeros(start, lambda p: p.x**2 + p.y**2 - 9)  #167 (line in Coconut source)
    found = [  #168 (line in Coconut source)
        leaf.extra  #169 (line in Coconut source)
        for leaf in QuadTree.leaves(QuadTree.withCells(circle))  #170 (line in Coconut source)
        if QuadTree.isZeroCell(QuadTree.Zero(), leaf.core)]  #171 (line in Coconut source)
    assert QuadTree.height(circle.tree) == 5  #173 (line in Coconut source)
    assert found and all((QuadTree.cellWidth(c) == Fraction(1, 2) for c in found))  #174 (line in Coconut source)
    # Each of those has the circle going through it.
    assert all(  #176 (line in Coconut source)
        (min(d) <= 9 <= max(d)  #177 (line in Coconut source)
        for c in found  #178 (line in Coconut source)
        for d in [[p.x**2 + p.y**2 for p in QuadTree.cellCorners(c)],]))  #179 (line in Coconut source)
    assert len(QuadTree.leaves(QuadTree.completeTree(start))) == 64  #181 (line in Coconut source)
    assert (  #182 (line in Coconut source)
        len(  #183 (line in Coconut source)
            QuadTree.leaves(QuadTree.build(QuadTree.limitWidthTo(1, _always), start, ())))  #184 (line in Coconut source)
        == 16)  #186 (line in Coconut source)



@_coconut_tco  #190 (line in Coconut source)
def _always(_c: T.Any, _x: T.Any) -> T.Any:  #190 (line in Coconut source)
    return _coconut_tail_call_of(QuadTree.Yes)(  #190 (line in Coconut source)
        (), QuadTree.Corners((), (), (), ()))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_always)  #190 (line in Coconut source)


@pytest.mark.parametrize("seed", range(150))  #195 (line in Coconut source)
def test_star_shaped(seed):  #196 (line in Coconut source)
    polygon = simplePolygon(Random(seed), 7)  #197 (line in Coconut source)
    found = isStarShaped(polygon)  #198 (line in Coconut source)
    ring = toPoints(polygon)  #199 (line in Coconut source)
    left = lambda p: all(  #200 (line in Coconut source)
        ((b.x - a.x) * (p.y - a.y) >= (b.y - a.y) * (p.x - a.x)  #201 (line in Coconut source)
        for a, b in zip(ring, [*ring[1:], ring[0]])))  #202 (line in Coconut source)
    if found == nothing:  #204 (line in Coconut source)
        grid = [  #205 (line in Coconut source)
            Point2(Fraction(x, 4), Fraction(y, 4)) for x in range(33) for y in range(33)]  #206 (line in Coconut source)
        assert not any(map(left, grid))  #208 (line in Coconut source)
    else:  #209 (line in Coconut source)
        assert left(T.cast(T.Any, found).x)  #210 (line in Coconut source)



def test_a_star():  #213 (line in Coconut source)
    star = [  #214 (line in Coconut source)
        Point2(0, 6),  #215 (line in Coconut source)
        Point2(-1, 1),  #216 (line in Coconut source)
        Point2(-6, 0),  #217 (line in Coconut source)
        Point2(-1, -1),  #218 (line in Coconut source)
        Point2(0, -6),  #219 (line in Coconut source)
        Point2(1, -1),  #220 (line in Coconut source)
        Point2(6, 0),  #221 (line in Coconut source)
        Point2(1, 1)]  #222 (line in Coconut source)
    assert isStarShaped(fromPoints(star)) != nothing  #224 (line in Coconut source)
    u = [  #225 (line in Coconut source)
        Point2(0, 0),  #226 (line in Coconut source)
        Point2(5, 0),  #227 (line in Coconut source)
        Point2(5, 5),  #228 (line in Coconut source)
        Point2(4, 5),  #229 (line in Coconut source)
        Point2(4, 1),  #230 (line in Coconut source)
        Point2(1, 1),  #231 (line in Coconut source)
        Point2(1, 5),  #232 (line in Coconut source)
        Point2(0, 5)]  #233 (line in Coconut source)
    assert isStarShaped(fromPoints(u)) == nothing  #235 (line in Coconut source)



@_coconut_tco  #238 (line in Coconut source)
def cubic(r: Random) -> BezierSpline[T.Any]:  #238 (line in Coconut source)
    return _coconut_tail_call_of(BezierSpline)([p2(r, 20) for _ in range(4)])  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cubic)  #238 (line in Coconut source)


@pytest.mark.parametrize("seed", range(60))  #241 (line in Coconut source)
def test_bezier_curves(seed):  #242 (line in Coconut source)
    r = Random(seed)  #243 (line in Coconut source)
    b = cubic(r)  #244 (line in Coconut source)
    ts = [Fraction(i, 7) for i in range(8)]  #245 (line in Coconut source)
    p, q, s, e = b.controlPoints  #246 (line in Coconut source)
    at = lambda t: Point2(*(  #247 (line in Coconut source)
            (1 - t)**3 * w + 3 * t * (1 - t)**2 * x + 3 * t**2 * (  #249 (line in Coconut source)
                1 - t  #250 (line in Coconut source)
            ) * y + t**3 * z  #251 (line in Coconut source)
            for w, x, y, z in zip(p, q, s, e)))  #252 (line in Coconut source)
    assert [Bezier.evaluate(b, t) for t in ts] == [at(t) for t in ts]  #255 (line in Coconut source)
    assert [Bezier.evaluate(Bezier.reverse(b), 1 - t) for t in ts] == [at(t) for t in ts]  #256 (line in Coconut source)
    u, v = Fraction(1, 5), Fraction(2, 3)  #257 (line in Coconut source)
    part = Bezier.subBezier(u, v, b)  #258 (line in Coconut source)
    assert [Bezier.evaluate(part, t) for t in ts] == [at(u + (v - u) * t) for t in ts]  #259 (line in Coconut source)
    first, second, third = Bezier.splitMany([v, u], b)  #260 (line in Coconut source)
    assert (  #261 (line in Coconut source)
        second == part  #262 (line in Coconut source)
        and first.controlPoints[-1] == at(u)  #263 (line in Coconut source)
        and third.controlPoints[0] == at(v))  #264 (line in Coconut source)
    longer = Bezier.extend(2, b)  #266 (line in Coconut source)
    assert [Bezier.evaluate(longer, t) for t in ts] == [at(2 * t) for t in ts]  #267 (line in Coconut source)
    before = Bezier.extension(-1, b)  #268 (line in Coconut source)
    assert [Bezier.evaluate(before, t) for t in ts] == [at(-t) for t in ts]  #269 (line in Coconut source)
    assert [Bezier.evaluate(Bezier.extend(-1, b), t) for t in ts] == [  #270 (line in Coconut source)
        at(2 * t - 1) for t in ts]  #271 (line in Coconut source)
    line = Bezier.approximate(Fraction(1, 4), b).points  #273 (line in Coconut source)
    assert line[0] == p and line[-1] == e  #274 (line in Coconut source)
    assert all(  #275 (line in Coconut source)
        (min((_toSegment(at(t), a, c) for a, c in zip(line, line[1:]))) <= Fraction(1, 16)  #276 (line in Coconut source)
        for t in (Fraction(i, 50) for i in range(51))))  #277 (line in Coconut source)



@_coconut_tco  #281 (line in Coconut source)
def _toSegment(p: T.Any, a: T.Any, b: T.Any) -> T.Any:  #281 (line in Coconut source)
    d = b - a  #282 (line in Coconut source)
    size = d.x * d.x + d.y * d.y  #283 (line in Coconut source)
    t = Fraction((p.x - a.x) * d.x + (p.y - a.y) * d.y, size) if size else 0  #284 (line in Coconut source)
    return _coconut_tail_call_of(squaredEuclideanDist)(p, a + d * max(0, min(1, t)))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_toSegment)  #281 (line in Coconut source)


def test_quadratic_curves():  #288 (line in Coconut source)
    b = BezierSpline([Point2(0, 0), Point2(2, 6), Point2(8, 0)])  #289 (line in Coconut source)
    c = Bezier.quadToCubic(b)  #290 (line in Coconut source)
    ts = [Fraction(i, 5) for i in range(6)]  #291 (line in Coconut source)
    assert [Bezier.evaluate(b, t) for t in ts] == [Bezier.evaluate(c, t) for t in ts]  #292 (line in Coconut source)
    assert Bezier.tangent(b) == Vector2(2, 6)  #293 (line in Coconut source)
    assert (isinstance)(raised(lambda: Bezier.split(2, b)), ErrorCall)  #294 (line in Coconut source)
    assert (isinstance)(raised(lambda: Bezier.extend(Fraction(1, 2), b)), ErrorCall)  #295 (line in Coconut source)



@pytest.mark.parametrize("seed", range(40))  #298 (line in Coconut source)
def test_nearest_points_of_curves(seed):  #299 (line in Coconut source)
    r = Random(seed)  #300 (line in Coconut source)
    b = BezierSpline([p.__fmap__(float) for p in cubic(r).controlPoints])  #301 (line in Coconut source)
    p = Point2(r.uniform(-5, 25), r.uniform(-5, 25))  #302 (line in Coconut source)
    found = squaredEuclideanDist(p, Bezier.snap(1e-3, b, p))**0.5  #303 (line in Coconut source)
    best = min(  #304 (line in Coconut source)
        (squaredEuclideanDist(p, Bezier.evaluate(b, i / 1000))**0.5 for i in range(1001)))  #305 (line in Coconut source)
    assert found <= best + 2e-3  #307 (line in Coconut source)
    t = r.random()  #308 (line in Coconut source)
    on = Bezier.evaluate(b, t)  #309 (line in Coconut source)
    assert squaredEuclideanDist(on, Bezier.snap(1e-3, b, on)) < 1e-5  #310 (line in Coconut source)



def test_extremes():  #313 (line in Coconut source)
    wave = BezierSpline([Point2(0, 0), Point2(1, 9), Point2(2, -9), Point2(3, 0)])  #314 (line in Coconut source)
    at = Bezier.locallyExtremalParameters(2, wave)  #315 (line in Coconut source)
    assert len(at) == 2 and at[0] + at[1] == pytest.approx(1)  #316 (line in Coconut source)
    assert Bezier.locallyExtremalParameters(1, wave) == []  #317 (line in Coconut source)
    parts = Bezier.splitMonotone(2, wave)  #318 (line in Coconut source)
    assert len(parts) == 3  #319 (line in Coconut source)
    assert [  #320 (line in Coconut source)
        ys in (sorted(ys), sorted(ys, reverse=True))  #321 (line in Coconut source)
        for part in parts  #322 (line in Coconut source)
        for ys in [[Bezier.evaluate(part, i / 20).y for i in range(21)],]] == [True,  #323 (line in Coconut source)
        ] * 3  #324 (line in Coconut source)
    assert Bezier.solveQuadraticEquation(1, -3, 2) == [1, 2]  #325 (line in Coconut source)
    assert Bezier.solveQuadraticEquation(0, 2, 1) == [Fraction(-1, 2),]  #326 (line in Coconut source)
    assert Bezier.solveQuadraticEquation(1, 0, 1) == []  #327 (line in Coconut source)



def test_curves_that_meet():  #330 (line in Coconut source)
    a = BezierSpline(  #331 (line in Coconut source)
        [Point2(0.0, 0.0), Point2(1.0, 9.0), Point2(2.0, -9.0), Point2(3.0, 0.0)])  #332 (line in Coconut source)
    line = BezierSpline([Point2(-1.0, 0.1), Point2(4.0, -0.1)])  #334 (line in Coconut source)
    found = sorted(Bezier.intersectB(1e-3, a, line))  #335 (line in Coconut source)
    assert len(found) == 3  #336 (line in Coconut source)
    assert all((abs(p.y - 0.06 + 0.04 * p.x) < 2e-3 for p in found))  #337 (line in Coconut source)
    far = BezierSpline([Point2(0.0, 9.0), Point2(3.0, 9.0)])  #338 (line in Coconut source)
    assert Bezier.intersectB(1e-3, a, far) == []  #339 (line in Coconut source)
    halves = Bezier.splitByPoints(1e-3, [found[1],], a)  #340 (line in Coconut source)
    assert halves[0].controlPoints[-1] == found[1] == halves[1].controlPoints[0]  #341 (line in Coconut source)
