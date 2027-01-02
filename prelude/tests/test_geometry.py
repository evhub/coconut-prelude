#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa7a6f619

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_geometry.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.Geometry's points, lines, and shapes, with exact numbers."""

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



from fractions import Fraction  #3 (line in Coconut source)
from itertools import combinations  #4 (line in Coconut source)
from random import Random  #5 (line in Coconut source)

import pytest  #7 (line in Coconut source)


_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (all of it is tested)  #10 (line in Coconut source)
from prelude import *  # NOQA (all of it is tested)  #10 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #10 (line in Coconut source)

from prelude.Control.Lens import over  #12 (line in Coconut source)
from prelude.Control.Lens import set_  #12 (line in Coconut source)
from prelude.Control.Lens import view  #12 (line in Coconut source)
from prelude.Control.Monad.Random import evalRand  #13 (line in Coconut source)
from prelude.Data.Ext import Ext  #14 (line in Coconut source)
from prelude.Data.Geometry.Ball import Ball  #15 (line in Coconut source)
from prelude.Data.Geometry.Ball import Circle  #15 (line in Coconut source)
from prelude.Data.Geometry.Ball import Sphere  #15 (line in Coconut source)
from prelude.Data.Geometry.Ball import Touching  #15 (line in Coconut source)
from prelude.Data.Geometry.Ball import disk  #15 (line in Coconut source)
from prelude.Data.Geometry.Ball import fromCenterAndPoint  #15 (line in Coconut source)
from prelude.Data.Geometry.Ball import fromDiameter  #15 (line in Coconut source)
from prelude.Data.Geometry.Ball import inBall  #15 (line in Coconut source)
from prelude.Data.Geometry.Ball import insideBall  #15 (line in Coconut source)
from prelude.Data.Geometry.Ball import radius  #15 (line in Coconut source)
from prelude.Data.Geometry.Ball import unitBall  #15 (line in Coconut source)
from prelude.Data.Geometry.Boundary import Boundary  #28 (line in Coconut source)
from prelude.Data.Geometry.Boundary import Inside  #28 (line in Coconut source)
from prelude.Data.Geometry.Boundary import OnBoundary  #28 (line in Coconut source)
from prelude.Data.Geometry.Boundary import Outside  #28 (line in Coconut source)
from prelude.Data.Geometry.Box import Box  #29 (line in Coconut source)
from prelude.Data.Geometry.Box import Corners  #29 (line in Coconut source)
from prelude.Data.Geometry.Box import boundingBox  #29 (line in Coconut source)
from prelude.Data.Geometry.Box import boundingBoxList  #29 (line in Coconut source)
from prelude.Data.Geometry.Box import centerPoint  #29 (line in Coconut source)
from prelude.Data.Geometry.Box import corners  #29 (line in Coconut source)
from prelude.Data.Geometry.Box import extent  #29 (line in Coconut source)
from prelude.Data.Geometry.Box import fromCenter  #29 (line in Coconut source)
from prelude.Data.Geometry.Box import fromExtent  #29 (line in Coconut source)
from prelude.Data.Geometry.Box import grow  #29 (line in Coconut source)
from prelude.Data.Geometry.Box import height  #29 (line in Coconut source)
from prelude.Data.Geometry.Box import inBox  #29 (line in Coconut source)
from prelude.Data.Geometry.Box import inBox_  #29 (line in Coconut source)
from prelude.Data.Geometry.Box import insideBox  #29 (line in Coconut source)
from prelude.Data.Geometry.Box import sides  #29 (line in Coconut source)
from prelude.Data.Geometry.Box import sides_  #29 (line in Coconut source)
from prelude.Data.Geometry.Box import size as boxSize  #29 (line in Coconut source)
from prelude.Data.Geometry.Box import width  #29 (line in Coconut source)
from prelude.Data.Geometry.Box import widthIn_  #29 (line in Coconut source)
from prelude.Data.Geometry.Duality import dualLine  #50 (line in Coconut source)
from prelude.Data.Geometry.Duality import dualPoint  #50 (line in Coconut source)
from prelude.Data.Geometry.HalfLine import HalfLine  #51 (line in Coconut source)
from prelude.Data.Geometry.HalfLine import onHalfLine  #51 (line in Coconut source)
from prelude.Data.Geometry.HalfLine import toHalfLine  #51 (line in Coconut source)
from prelude.Data.Geometry.HalfSpace import above  #52 (line in Coconut source)
from prelude.Data.Geometry.HalfSpace import below  #52 (line in Coconut source)
from prelude.Data.Geometry.HalfSpace import inHalfSpace  #52 (line in Coconut source)
from prelude.Data.Geometry.HalfSpace import leftOf  #52 (line in Coconut source)
from prelude.Data.Geometry.HalfSpace import rightOf  #52 (line in Coconut source)
from prelude.Data.Geometry.HyperPlane import HyperPlane  #59 (line in Coconut source)
from prelude.Data.Geometry.HyperPlane import from3Points  #59 (line in Coconut source)
from prelude.Data.Geometry.HyperPlane import planeCoordinatesWith  #59 (line in Coconut source)
from prelude.Data.Geometry.HyperPlane import supportingPlane  #59 (line in Coconut source)
from prelude.Data.Geometry.Internal import Above  #65 (line in Coconut source)
from prelude.Data.Geometry.Internal import Below  #65 (line in Coconut source)
from prelude.Data.Geometry.Internal import On  #65 (line in Coconut source)
from prelude.Data.Geometry.Internal import bisector  #65 (line in Coconut source)
from prelude.Data.Geometry.Internal import cmpSlope  #65 (line in Coconut source)
from prelude.Data.Geometry.Internal import isIdenticalTo  #65 (line in Coconut source)
from prelude.Data.Geometry.Internal import isParallelTo  #65 (line in Coconut source)
from prelude.Data.Geometry.Internal import onLine  #65 (line in Coconut source)
from prelude.Data.Geometry.Internal import onSideUpDown  #65 (line in Coconut source)
from prelude.Data.Geometry.Internal import pointClosestTo  #65 (line in Coconut source)
from prelude.Data.Geometry.Internal import sqDistanceToArg  #65 (line in Coconut source)
from prelude.Data.Geometry.Internal import squaredEuclideanDistTo  #65 (line in Coconut source)
from prelude.Data.Geometry.Internal import supportingLine  #65 (line in Coconut source)
from prelude.Data.Geometry.Internal import toLinearFunction  #65 (line in Coconut source)
from prelude.Data.Geometry.Line import Line  #81 (line in Coconut source)
from prelude.Data.Geometry.Line import fromLinearFunction  #81 (line in Coconut source)
from prelude.Data.Geometry.Line import horizontalLine  #81 (line in Coconut source)
from prelude.Data.Geometry.Line import lineThrough  #81 (line in Coconut source)
from prelude.Data.Geometry.Line import verticalLine  #81 (line in Coconut source)
from prelude.Data.Geometry.LineSegment import ClosedLineSegment  #88 (line in Coconut source)
from prelude.Data.Geometry.LineSegment import LineSegment  #88 (line in Coconut source)
from prelude.Data.Geometry.LineSegment import OpenLineSegment  #88 (line in Coconut source)
from prelude.Data.Geometry.LineSegment import interpolate  #88 (line in Coconut source)
from prelude.Data.Geometry.LineSegment import sqDistanceToSeg  #88 (line in Coconut source)
from prelude.Data.Geometry.LineSegment import sqSegmentLength  #88 (line in Coconut source)
from prelude.Data.Geometry.LineSegment import validSegment  #88 (line in Coconut source)
from prelude.Data.Geometry.LineSegment import xCoordAt  #88 (line in Coconut source)
from prelude.Data.Geometry.LineSegment import yCoordAt  #88 (line in Coconut source)
from prelude.Data.Geometry.Matrix import Matrix  #99 (line in Coconut source)
from prelude.Data.Geometry.Matrix import det  #99 (line in Coconut source)
from prelude.Data.Geometry.Matrix import identityMatrix  #99 (line in Coconut source)
from prelude.Data.Geometry.Matrix import inverse_  #99 (line in Coconut source)
from prelude.Data.Geometry.Matrix import multM  #99 (line in Coconut source)
from prelude.Data.Geometry.Point import CCW  #100 (line in Coconut source)
from prelude.Data.Geometry.Point import CW  #100 (line in Coconut source)
from prelude.Data.Geometry.Point import CoLinear  #100 (line in Coconut source)
from prelude.Data.Geometry.Point import Point  #100 (line in Coconut source)
from prelude.Data.Geometry.Point import Point2  #100 (line in Coconut source)
from prelude.Data.Geometry.Point import Point3  #100 (line in Coconut source)
from prelude.Data.Geometry.Point import ccw  #100 (line in Coconut source)
from prelude.Data.Geometry.Point import cmpByDistanceTo  #100 (line in Coconut source)
from prelude.Data.Geometry.Point import insertIntoCyclicOrder  #100 (line in Coconut source)
from prelude.Data.Geometry.Point import origin  #100 (line in Coconut source)
from prelude.Data.Geometry.Point import partitionIntoQuadrants  #100 (line in Coconut source)
from prelude.Data.Geometry.Point import point  #100 (line in Coconut source)
from prelude.Data.Geometry.Point import pointFromList  #100 (line in Coconut source)
from prelude.Data.Geometry.Point import projectPoint  #100 (line in Coconut source)
from prelude.Data.Geometry.Point import sortAround  #100 (line in Coconut source)
from prelude.Data.Geometry.Point import squaredEuclideanDist  #100 (line in Coconut source)
from prelude.Data.Geometry.Point import turn  #100 (line in Coconut source)
from prelude.Data.Geometry.Point import xCoord  #100 (line in Coconut source)
from prelude.Data.Geometry.Point import zCoord  #100 (line in Coconut source)
from prelude.Data.Geometry.PolyLine import PolyLine  #121 (line in Coconut source)
from prelude.Data.Geometry.PolyLine import asLineSegment_  #121 (line in Coconut source)
from prelude.Data.Geometry.PolyLine import edgeSegments  #121 (line in Coconut source)
from prelude.Data.Geometry.PolyLine import fromPoints as polyLineFrom  #121 (line in Coconut source)
from prelude.Data.Geometry.PolyLine import interpolatePoly  #121 (line in Coconut source)
from prelude.Data.Geometry.Polygon import Convex  #128 (line in Coconut source)
from prelude.Data.Geometry.Polygon import Monotone  #128 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import MultiPolygon  #129 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import SimplePolygon  #129 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import area  #129 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import centroid  #129 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import extremesLinear  #129 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import findDiagonal  #129 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import findRotateTo  #129 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import fromPoints  #129 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import inPolygon  #129 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import isCounterClockwise  #129 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import isSimple  #129 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import numberVertices  #129 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import outerBoundary  #129 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import pickPoint  #129 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import polygonHoles  #129 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import polygonVertices  #129 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import reflexVertices  #129 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import rotateLeft  #129 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import rotateRight  #129 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import signedArea  #129 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import simpleFromPoints  #129 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import size  #129 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import strictlyConvexVertices  #129 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import toClockwiseOrder  #129 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import toCounterClockWiseOrder  #129 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import toPoints  #129 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import withIncidentEdges  #129 (line in Coconut source)
from prelude.Data.Geometry.Transformation import identity  #158 (line in Coconut source)
from prelude.Data.Geometry.Transformation import inverseOf  #158 (line in Coconut source)
from prelude.Data.Geometry.Transformation import _coconut_op_U7c_U2e_U7c  #158 (line in Coconut source)
from prelude.Data.Geometry.Transformation import reflection  #158 (line in Coconut source)
from prelude.Data.Geometry.Transformation import rotation  #158 (line in Coconut source)
from prelude.Data.Geometry.Transformation import scaleBy  #158 (line in Coconut source)
from prelude.Data.Geometry.Transformation import scaleUniformlyBy  #158 (line in Coconut source)
from prelude.Data.Geometry.Transformation import skewX  #158 (line in Coconut source)
from prelude.Data.Geometry.Transformation import transformBy  #158 (line in Coconut source)
from prelude.Data.Geometry.Transformation import translateBy  #158 (line in Coconut source)
from prelude.Data.Geometry.Transformation import translation  #158 (line in Coconut source)
from prelude.Data.Geometry.Transformation import uniformScaling  #158 (line in Coconut source)
from prelude.Data.Geometry.Triangle import Triangle  #172 (line in Coconut source)
from prelude.Data.Geometry.Triangle import area as triangleArea  #172 (line in Coconut source)
from prelude.Data.Geometry.Triangle import fromBarricentric  #172 (line in Coconut source)
from prelude.Data.Geometry.Triangle import inTriangle  #172 (line in Coconut source)
from prelude.Data.Geometry.Triangle import inscribedDisk  #172 (line in Coconut source)
from prelude.Data.Geometry.Triangle import isDegenerateTriangle  #172 (line in Coconut source)
from prelude.Data.Geometry.Triangle import toBarricentric  #172 (line in Coconut source)
from prelude.Data.Geometry.Vector import Vector2  #181 (line in Coconut source)
from prelude.Data.Geometry.Vector import Vector3  #181 (line in Coconut source)
from prelude.Data.Geometry.Vector import isScalarMultipleOf  #181 (line in Coconut source)
from prelude.Data.Geometry.Vector import quotient  #181 (line in Coconut source)
from prelude.Data.Geometry.Vector import scalarMultiple  #181 (line in Coconut source)
from prelude.Data.Intersection import NoIntersection  #188 (line in Coconut source)
from prelude.Data.Intersection import intersect  #188 (line in Coconut source)
from prelude.Data.Intersection import intersects  #188 (line in Coconut source)
from prelude.Data.Range import Closed  #189 (line in Coconut source)
from prelude.Data.Range import ClosedRange  #189 (line in Coconut source)
from prelude.Data.Range import Open  #189 (line in Coconut source)
from prelude.Data.Range import OpenRange  #189 (line in Coconut source)
from prelude.Data.Range import Range  #189 (line in Coconut source)
from prelude.Data.Range import clampTo  #189 (line in Coconut source)
from prelude.Data.Range import covers  #189 (line in Coconut source)
from prelude.Data.Range import inRange  #189 (line in Coconut source)
from prelude.Data.Range import prettyShow  #189 (line in Coconut source)
from prelude.Data.Range import shiftRight  #189 (line in Coconut source)
from prelude.Data.Range import width as rangeWidth  #189 (line in Coconut source)
from prelude.Data.UnBounded import MaxInfinity  #202 (line in Coconut source)
from prelude.Data.UnBounded import MinInfinity  #202 (line in Coconut source)
from prelude.Data.UnBounded import Val  #202 (line in Coconut source)
from prelude.System.Random import mkStdGen  #203 (line in Coconut source)
from prelude.tests.geometry_helpers import p2  #204 (line in Coconut source)
from prelude.tests.geometry_helpers import randomPolygon  #204 (line in Coconut source)
from prelude.tests.helpers import raised  #205 (line in Coconut source)

HALF = Fraction(1, 2)  #207 (line in Coconut source)


def test_ranges():  #210 (line in Coconut source)
    assert (intersect)(OpenRange(1, 10), ClosedRange(5, 12)) == Range(Closed(5), Open(10))  #211 (line in Coconut source)
    assert (intersect)(OpenRange(5, 10), ClosedRange(10, 12)) == NoIntersection()  #212 (line in Coconut source)
    assert (intersect)(ClosedRange(5, 10), ClosedRange(10, 12)) == ClosedRange(10, 10)  #213 (line in Coconut source)
    assert [inRange(x, Range(Open(0), Closed(2))) for x in range(4)] == [  #214 (line in Coconut source)
        False,  #215 (line in Coconut source)
        True,  #216 (line in Coconut source)
        True,  #217 (line in Coconut source)
        False]  #218 (line in Coconut source)
    assert prettyShow(Range(Open(0), Closed(10))) == "(0,10]"  #220 (line in Coconut source)
    assert clampTo(ClosedRange(0, 10), 20) == 10  #221 (line in Coconut source)
    assert covers(ClosedRange(0, 10), OpenRange(0, 10))  #222 (line in Coconut source)
    assert not covers(OpenRange(0, 10), ClosedRange(0, 10))  #223 (line in Coconut source)
    assert rangeWidth(shiftRight(3, ClosedRange(0, 10))) == 10  #224 (line in Coconut source)
    assert MinInfinity() < Val(3) < MaxInfinity()  #225 (line in Coconut source)



def test_points():  #228 (line in Coconut source)
    assert Point2(3, 4) - Point2(1, 1) == Vector2(2, 3)  #229 (line in Coconut source)
    assert Point2(1, 1) + Vector2(2, 3) == Point2(3, 4)  #230 (line in Coconut source)
    assert show(Ext(Point2(1, -2), "a")) == 'Point2 1 (-2) :+ "a"'  #231 (line in Coconut source)
    assert view(xCoord, Point3(1, 2, 3)) == 1  #232 (line in Coconut source)
    assert over(zCoord, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Point3(1, 2, 3)) == Point3(1, 2, 4)  #233 (line in Coconut source)
    assert pointFromList(3, [1, 2, 3]) == Just(Point3(1, 2, 3))  #234 (line in Coconut source)
    assert pointFromList(3, [1, 2]) == nothing  #235 (line in Coconut source)
    assert projectPoint(2, Point3(1, 2, 3)) == Point2(1, 2)  #236 (line in Coconut source)
    assert point(1, 2, 3, 4, 5) == point(*range(1, 6))  #237 (line in Coconut source)
    assert [ccw(Point2(0, 0), Point2(1, 0), q) for q in (Point2(1, 1), Point2(1, -1), Point2(9, 0))] == [  #238 (line in Coconut source)
        CCW(),  #239 (line in Coconut source)
        CW(),  #240 (line in Coconut source)
        CoLinear()]  #241 (line in Coconut source)
    assert cmpByDistanceTo(Point2(0, 0), Point2(1, 0), Point2(3, 0)) == LT()  #243 (line in Coconut source)



def test_around_a_point():  #246 (line in Coconut source)
    ring = [Point2(1, 0), Point2(2, 0), Point2(0, 1), Point2(-1, 0), Point2(1, -1)]  #247 (line in Coconut source)
    assert sortAround(origin(2), ring[::-1]) == ring  #248 (line in Coconut source)
    found = insertIntoCyclicOrder(origin(2), Point2(0, -1), [ring[0], *ring[2:4]])  #249 (line in Coconut source)
    assert SimplePolygon(found) == SimplePolygon([ring[0], *ring[2:4], Point2(0, -1)])  #250 (line in Coconut source)
    ne, nw, sw, se = partitionIntoQuadrants(origin(2), ring)  #251 (line in Coconut source)
    assert sum(map(len, (ne, nw, sw, se))) == len(ring)  #252 (line in Coconut source)



def test_vectors():  #255 (line in Coconut source)
    assert quotient(6, 3) == 2 and quotient(1, 2) == HALF and quotient(1.0, 2) == 0.5  #256 (line in Coconut source)
    assert scalarMultiple(Vector2(2, 1), Vector2(4, 2)) == Just(HALF)  #257 (line in Coconut source)
    assert not (isScalarMultipleOf)(Vector3(2, 1, 0), Vector3(4, 0, 5))  #258 (line in Coconut source)



def test_lines():  #261 (line in Coconut source)
    l = lineThrough(Point2(0, 0), Point2(2, 2))  #262 (line in Coconut source)
    assert (intersect)(l, horizontalLine(3)) == Point2(3, 3)  #263 (line in Coconut source)
    assert (intersect)(l, Line(Point2(0, 1), Vector2(5, 5))) == NoIntersection()  #264 (line in Coconut source)
    assert (intersect)(l, Line(Point2(4, 4), Vector2(-1, -1))) == l  #265 (line in Coconut source)
    assert l == Line(Point2(4, 4), Vector2(-1, -1))  #266 (line in Coconut source)
    assert hash(l) == hash(Line(Point2(4, 4), Vector2(-1, -1)))  #267 (line in Coconut source)
    assert isIdenticalTo(l, l) and isParallelTo(l, Line(Point2(0, 1), Vector2(5, 5)))  #268 (line in Coconut source)
    assert onLine(Point2(HALF, HALF), l) and not onLine(Point2(0, 1), l)  #269 (line in Coconut source)
    assert toLinearFunction(fromLinearFunction(3, 4)) == Just((3, 4))  #270 (line in Coconut source)
    assert toLinearFunction(verticalLine(3)) == nothing  #271 (line in Coconut source)
    assert [onSideUpDown(Point2(1, y), l) for y in (0, 1, 2)] == [Below(), On(), Above()]  #272 (line in Coconut source)
    assert bisector(Point2(0, 0), Point2(4, 0)) == verticalLine(2)  #273 (line in Coconut source)
    assert sqDistanceToArg(Point2(0, 4), l) == (8, Point2(2, 2))  #274 (line in Coconut source)
    assert cmpSlope(horizontalLine(1), fromLinearFunction(1, 0)) == LT()  #275 (line in Coconut source)



def test_lines_in_three_dimensions():  #278 (line in Coconut source)
    a = Line(Point3(0, 0, 0), Vector3(1, 1, 1))  #279 (line in Coconut source)
    assert (intersect)(a, Line(Point3(3, 3, 0), Vector3(0, 0, 1))) == Point3(3, 3, 3)  #280 (line in Coconut source)
    assert (intersect)(a, Line(Point3(3, 2, 0), Vector3(0, 0, 1))) == NoIntersection()  #281 (line in Coconut source)
    plane = from3Points(Point3(0, 0, 2), Point3(1, 0, 2), Point3(0, 1, 2))  #282 (line in Coconut source)
    assert (intersect)(a, plane) == Point3(2, 2, 2)  #283 (line in Coconut source)
    assert onSideUpDown(Point3(0, 0, 9), plane) == Above()  #284 (line in Coconut source)
    assert pointClosestTo(Point3(7, 8, 9), plane) == Point3(7, 8, 2)  #285 (line in Coconut source)
    assert planeCoordinatesWith(  #286 (line in Coconut source)
        HyperPlane(Point3(1, 1, 1), Vector3(0, 0, 1)), Vector3(0, 1, 0), Point3(4, 6, 1)  #287 (line in Coconut source)
        ) == Point2(3, 5)  #288 (line in Coconut source)



def test_half_lines():  #291 (line in Coconut source)
    h = HalfLine(Point2(1, 0), Vector2(2, 0))  #292 (line in Coconut source)
    assert onHalfLine(Point2(9, 0), h) and not onHalfLine(Point2(0, 0), h)  #293 (line in Coconut source)
    assert (intersect)(h, HalfLine(Point2(5, 0), Vector2(-1, 0))) == ClosedLineSegment(  #294 (line in Coconut source)
        Point2(1, 0), Point2(5, 0))  #295 (line in Coconut source)
    assert (intersect)(h, HalfLine(Point2(1, 0), Vector2(-1, 0))) == Point2(1, 0)  #297 (line in Coconut source)
    assert (intersect)(h, verticalLine(0)) == NoIntersection()  #298 (line in Coconut source)
    assert supportingLine(h) == horizontalLine(0)  #299 (line in Coconut source)
    assert toHalfLine(ClosedLineSegment(Point2(1, 0), Point2(3, 0))) == h  #300 (line in Coconut source)



def test_line_segments():  #303 (line in Coconut source)
    s = ClosedLineSegment(Point2(0, 0), Point2(10, 10))  #304 (line in Coconut source)
    assert interpolate(HALF, s) == Point2(5, 5)  #305 (line in Coconut source)
    assert (intersect)(s, ClosedLineSegment(Point2(0, 10), Point2(10, 0))) == Point2(5, 5)  #306 (line in Coconut source)
    assert (intersect)(s, OpenLineSegment(Point2(5, 5), Point2(20, 20))) == LineSegment(  #307 (line in Coconut source)
        Open(Point2(5, 5)), Closed(Point2(10, 10)))  #308 (line in Coconut source)
    assert (  #310 (line in Coconut source)
        (intersect)(s, OpenLineSegment(Point2(10, 10), Point2(20, 20))) == NoIntersection())  #311 (line in Coconut source)
    assert xCoordAt(3, s) == 3 == yCoordAt(3, s)  #313 (line in Coconut source)
    assert sqSegmentLength(s) == 200  #314 (line in Coconut source)
    assert sqDistanceToSeg(Point2(12, 10), s) == 4  #315 (line in Coconut source)
    assert validSegment(Open(Point2(1, 1)), Closed(Point2(1, 1))) == nothing  #316 (line in Coconut source)



def test_half_planes():  #319 (line in Coconut source)
    assert (intersect)(horizontalLine(2), leftOf(verticalLine(5))) == HalfLine(  #320 (line in Coconut source)
        Point2(5, 2), Vector2(-1, 0))  #321 (line in Coconut source)
    assert (intersect)(horizontalLine(2), above(horizontalLine(3))) == NoIntersection()  #323 (line in Coconut source)
    assert inHalfSpace(Point2(0, 1), above(horizontalLine(0))) == Inside()  #324 (line in Coconut source)
    assert inHalfSpace(Point2(0, 1), below(horizontalLine(0))) == Outside()  #325 (line in Coconut source)
    assert inHalfSpace(Point2(0, 0), below(horizontalLine(0))) == OnBoundary()  #326 (line in Coconut source)
    assert inHalfSpace(Point2(0, 0), rightOf(verticalLine(3))) == Outside()  #327 (line in Coconut source)
    up = Line(Point2(0, 0), Vector2(-1, 0))  #328 (line in Coconut source)
    assert inHalfSpace(Point2(0, 1), above(up)) == Inside()  #329 (line in Coconut source)
    assert inHalfSpace(Point2(0, 1), leftOf(up)) == Outside()  #330 (line in Coconut source)



def test_duality():  #333 (line in Coconut source)
    l = fromLinearFunction(2, 3)  #334 (line in Coconut source)
    assert dualPoint(l).__fmap__(dualLine) == Just(l)  #335 (line in Coconut source)
    assert dualPoint(verticalLine(1)) == nothing  #336 (line in Coconut source)



def test_boxes():  #339 (line in Coconut source)
    b = Box(Point2(0, 0), Point2(4, 2))  #340 (line in Coconut source)
    assert (width(b), height(b), boxSize(b)) == (4, 2, Vector2(4, 2))  #341 (line in Coconut source)
    assert list(extent(b)._elements()) == [ClosedRange(0, 4), ClosedRange(0, 2)]  #342 (line in Coconut source)
    assert fromExtent(extent(b)) == b  #343 (line in Coconut source)
    assert centerPoint(b) == Point2(2, 1)  #344 (line in Coconut source)
    assert fromCenter(Point2(2, 1), Vector2(4, 2)) == b  #345 (line in Coconut source)
    assert widthIn_(3, b) == nothing  #346 (line in Coconut source)
    assert inBox(Point2(4, 2), b) and not insideBox(Point2(4, 2), b)  #347 (line in Coconut source)
    assert [inBox_(Point2(x, 1), b) for x in (0, 1, 5)] == [  #348 (line in Coconut source)
        OnBoundary(),  #349 (line in Coconut source)
        Inside(),  #350 (line in Coconut source)
        Outside()]  #351 (line in Coconut source)
    assert grow(1, b) == Box(Point2(-1, -1), Point2(5, 3))  #353 (line in Coconut source)
    assert (intersect)(b, Box(Point2(4, 1), Point2(9, 9))) == Box(  #354 (line in Coconut source)
        Point2(4, 1), Point2(4, 2))  #355 (line in Coconut source)
    assert (intersect)(b, Box(Point2(5, 1), Point2(9, 9))) == NoIntersection()  #357 (line in Coconut source)
    assert mappend(b, Box(Point2(5, 1), Point2(9, 9))) == Box(Point2(0, 0), Point2(9, 9))  #358 (line in Coconut source)
    assert corners(b) == Corners(Point2(0, 2), Point2(4, 2), Point2(4, 0), Point2(0, 0))  #359 (line in Coconut source)
    assert sides(b).south == ClosedLineSegment(Point2(4, 0), Point2(0, 0))  #360 (line in Coconut source)
    assert sides_(b).south == ClosedLineSegment(Point2(0, 0), Point2(4, 0))  #361 (line in Coconut source)
    assert boundingBox(Ball(Point2(1, 1), 9)) == Box(Point2(-2, -2), Point2(4, 4))  #362 (line in Coconut source)
    assert boundingBoxList([Point2(3, 1), ClosedLineSegment(Point2(1, 5), Point2(2, 2))]) == Box(  #363 (line in Coconut source)
        Point2(1, 1), Point2(3, 5))  #364 (line in Coconut source)
    assert (intersect)(horizontalLine(1), b) == ClosedLineSegment(  #366 (line in Coconut source)
        Point2(0, 1), Point2(4, 1))  #367 (line in Coconut source)
    assert (intersect)(horizontalLine(1), Boundary(b)) == (Point2(0, 1), Point2(4, 1))  #369 (line in Coconut source)
    assert (intersect)(horizontalLine(2), Boundary(b)) == ClosedLineSegment(  #370 (line in Coconut source)
        Point2(0, 2), Point2(4, 2))  #371 (line in Coconut source)
    assert (intersect)(horizontalLine(3), b) == NoIntersection()  #373 (line in Coconut source)
    assert (intersect)(lineThrough(Point2(0, 2), Point2(-1, 1)), Boundary(b)) == Point2(  #374 (line in Coconut source)
        0, 2)  #375 (line in Coconut source)
    assert pointClosestTo(Point2(9, 1), b) == Point2(4, 1)  #377 (line in Coconut source)



def test_balls():  #380 (line in Coconut source)
    b = Ball(Point2(0, 0), 25)  #381 (line in Coconut source)
    assert view(radius, b) == 5  #382 (line in Coconut source)
    assert set_(radius, 3, b) == Ball(Point2(0, 0), 9)  #383 (line in Coconut source)
    assert [inBall(Point2(3, y), b) for y in (3, 4, 5)] == [  #384 (line in Coconut source)
        Inside(),  #385 (line in Coconut source)
        OnBoundary(),  #386 (line in Coconut source)
        Outside()]  #387 (line in Coconut source)
    assert insideBall(Point3(0, 0, 0), unitBall(3))  #389 (line in Coconut source)
    assert (intersect)(horizontalLine(3), b) == ClosedLineSegment(  #390 (line in Coconut source)
        Point2(-4, 3), Point2(4, 3))  #391 (line in Coconut source)
    circle = Circle(Point2(0, 0), 25)  #393 (line in Coconut source)
    assert (intersect)(horizontalLine(3), circle) == (Point2(-4, 3), Point2(4, 3))  #394 (line in Coconut source)
    assert (intersect)(horizontalLine(5), circle) == Touching(Point2(0, 5))  #395 (line in Coconut source)
    assert (intersect)(horizontalLine(6), circle) == NoIntersection()  #396 (line in Coconut source)
    inner = ClosedLineSegment(Point2(0, 3), Point2(9, 3))  #397 (line in Coconut source)
    assert (intersect)(inner, circle) == Point2(4, 3)  #398 (line in Coconut source)
    assert (intersect)(inner, b) == ClosedLineSegment(Point2(0, 3), Point2(4, 3))  #399 (line in Coconut source)
    assert (intersect)(Line(Point3(0, 3, 0), Vector3(1, 0, 0)), Sphere(  #400 (line in Coconut source)
        Point3(0, 0, 0), 25)  #401 (line in Coconut source)
        ) == (Point3(-4, 3, 0), Point3(4, 3, 0))  #402 (line in Coconut source)
    assert fromDiameter(Point2(0, 0), Point2(4, 0)) == Ball(Point2(2, 0), 4)  #403 (line in Coconut source)
    assert fromCenterAndPoint(Point2(0, 0), Point2(1, 1)) == Ball(Point2(0, 0), 2)  #404 (line in Coconut source)
    assert disk(Point2(0, 10), Point2(10, 0), Point2(-10, 0)) == Just(  #405 (line in Coconut source)
        Ball(Point2(0, 0), 100))  #406 (line in Coconut source)
    assert disk(Point2(0, 0), Point2(1, 1), Point2(2, 2)) == nothing  #408 (line in Coconut source)
    assert squaredEuclideanDistTo(Point2(9, 12), b) == 100  #409 (line in Coconut source)



def test_triangles():  #412 (line in Coconut source)
    t = Triangle(Point2(0, 0), Point2(4, 0), Point2(0, 4))  #413 (line in Coconut source)
    assert triangleArea(t) == 8  #414 (line in Coconut source)
    assert [inTriangle(q, t) for q in (Point2(1, 1), Point2(2, 2), Point2(3, 2), Point2(-1, 0))] == [  #415 (line in Coconut source)
        Inside(),  #416 (line in Coconut source)
        OnBoundary(),  #417 (line in Coconut source)
        Outside(),  #418 (line in Coconut source)
        Outside()]  #419 (line in Coconut source)
    assert (intersect)(horizontalLine(2), t) == ClosedLineSegment(  #421 (line in Coconut source)
        Point2(0, 2), Point2(2, 2))  #422 (line in Coconut source)
    assert (intersect)(horizontalLine(4), t) == Point2(0, 4)  #424 (line in Coconut source)
    weights = toBarricentric(Point2(1, 1), t)  #425 (line in Coconut source)
    assert weights == Vector3(HALF, Fraction(1, 4), Fraction(1, 4))  #426 (line in Coconut source)
    assert fromBarricentric(weights, t) == Point2(1, 1)  #427 (line in Coconut source)
    assert inscribedDisk(t) == Just(Ball(Point2(2, 2), 8))  #428 (line in Coconut source)
    assert isDegenerateTriangle(Triangle(Point2(0, 0), Point2(1, 1), Point2(2, 2)))  #429 (line in Coconut source)
    flat = Triangle(Point3(0, 0, 1), Point3(4, 0, 1), Point3(0, 4, 1))  #430 (line in Coconut source)
    assert supportingPlane(flat) == HyperPlane(Point3(9, 9, 1), Vector3(0, 0, 1))  #431 (line in Coconut source)
    up = lambda x, y: Line(Point3(x, y, 0), Vector3(0, 0, 1))  #432 (line in Coconut source)
    assert (intersect)(up(1, 1), flat) == Point3(1, 1, 1)  #433 (line in Coconut source)
    assert (intersect)(up(3, 3), flat) == NoIntersection()  #434 (line in Coconut source)
    assert (intersect)(Line(Point3(0, 2, 1), Vector3(1, 0, 0)), flat) == ClosedLineSegment(  #435 (line in Coconut source)
        Point3(0, 2, 1), Point3(2, 2, 1))  #436 (line in Coconut source)



def test_matrices():  #440 (line in Coconut source)
    m = Matrix([[1, 2], [3, 4]])  #441 (line in Coconut source)
    assert det(m) == -2  #442 (line in Coconut source)
    assert multM(m, inverse_(m)) == identityMatrix(2)  #443 (line in Coconut source)
    assert det(Matrix([[0, 1, 2], [1, 0, 3], [4, -3, 8]])) == -2  #444 (line in Coconut source)
    assert (  #445 (line in Coconut source)
        (isinstance)(raised(lambda: inverse_(Matrix([[1, 2], [2, 4]]))), ZeroDivisionError))  #446 (line in Coconut source)



def test_transformations():  #450 (line in Coconut source)
    s = ClosedLineSegment(Point2(1, 1), Point2(2, 3))  #451 (line in Coconut source)
    assert translateBy(Vector2(1, 2), s) == ClosedLineSegment(Point2(2, 3), Point2(3, 5))  #452 (line in Coconut source)
    assert scaleBy(Vector2(2, -1), s) == ClosedLineSegment(Point2(2, -1), Point2(4, -3))  #453 (line in Coconut source)
    move = (_coconut_op_U7c_U2e_U7c)((_coconut_op_U7c_U2e_U7c)(skewX(2), translation(Vector2(1, 2))), uniformScaling(3))  #454 (line in Coconut source)
    assert transformBy(move, Point2(1, 1)) == Point2(14, 5)  #455 (line in Coconut source)
    assert transformBy(inverseOf(move), Point2(14, 5)) == Point2(1, 1)  #456 (line in Coconut source)
    assert (_coconut_op_U7c_U2e_U7c)(inverseOf(move), move) == identity()  #457 (line in Coconut source)
    assert transformBy(move, Vector2(1, 0)) == Vector2(3, 0)  #458 (line in Coconut source)
    quarter = transformBy(rotation(pi / 2), Point2(1, 0))  #459 (line in Coconut source)
    assert quarter._coords() == pytest.approx((0, 1))  #460 (line in Coconut source)
    assert transformBy(reflection(pi / 2), Point2(3, 1))._coords() == pytest.approx(  #461 (line in Coconut source)
        (-3, 1))  #462 (line in Coconut source)
    assert scaleUniformlyBy(2, Point3(1, 2, 3)) == Point3(2, 4, 6)  #464 (line in Coconut source)
    assert translateBy(Vector2(0, 1), horizontalLine(2)) == horizontalLine(3)  #465 (line in Coconut source)
    assert translateBy(Vector2(0, 1), Box(Point2(0, 0), Point2(1, 1))) == Box(  #466 (line in Coconut source)
        Point2(0, 1), Point2(1, 2))  #467 (line in Coconut source)
    assert transformBy(identity(), Ext(Point2(1, 2), "a")) == Ext(Point2(1, 2), "a")  #469 (line in Coconut source)



def test_polylines():  #472 (line in Coconut source)
    line = PolyLine([Point2(0, 0), Point2(10, 10), Point2(10, 20)])  #473 (line in Coconut source)
    assert interpolatePoly(Fraction(3, 2), line) == Point2(10, 15)  #474 (line in Coconut source)
    assert interpolatePoly(HALF, line) == Point2(5, 5)  #475 (line in Coconut source)
    assert interpolatePoly(2, line) == Point2(10, 20)  #476 (line in Coconut source)
    assert len(edgeSegments(line)) == 2  #477 (line in Coconut source)
    assert asLineSegment_(line) == nothing  #478 (line in Coconut source)
    assert polyLineFrom([Point2(0, 0),]) == nothing  #479 (line in Coconut source)
    assert squaredEuclideanDistTo(Point2(12, 15), line) == 4  #480 (line in Coconut source)


# Haskell's examples


SIMPLE = fromPoints(  #485 (line in Coconut source)
    [Point2(0, 0), Point2(10, 0), Point2(10, 10), Point2(5, 15), Point2(1, 11)])  #486 (line in Coconut source)
TRIANGLE = fromPoints([Point2(0, 0), Point2(2, 0), Point2(1, 1)])  #488 (line in Coconut source)
MULTI = MultiPolygon(  #489 (line in Coconut source)
    fromPoints([Point2(-1, -1), Point2(3, -1), Point2(2, 3)]),  #490 (line in Coconut source)
    [toClockwiseOrder(TRIANGLE),])  #491 (line in Coconut source)


def test_polygons():  #495 (line in Coconut source)
    assert [inPolygon(q, SIMPLE) for q in (Point2(1, 1), Point2(0, 0), Point2(5, 0), Point2(0, 5), Point2(-1, 0))] == [  #496 (line in Coconut source)
        Inside(),  #497 (line in Coconut source)
        OnBoundary(),  #498 (line in Coconut source)
        OnBoundary(),  #499 (line in Coconut source)
        Outside(),  #500 (line in Coconut source)
        Outside()]  #501 (line in Coconut source)
    assert polygonVertices(numberVertices(TRIANGLE)) == [  #503 (line in Coconut source)
        Ext(Point2(0, 0), 0),  #504 (line in Coconut source)
        Ext(Point2(2, 0), 1),  #505 (line in Coconut source)
        Ext(Point2(1, 1), 2)]  #506 (line in Coconut source)
    assert polygonVertices(withIncidentEdges(SIMPLE))[0] == Ext(  #508 (line in Coconut source)
        Point2(0, 0), (  #509 (line in Coconut source)
            ClosedLineSegment(Point2(1, 11), Point2(0, 0)),  #511 (line in Coconut source)
            ClosedLineSegment(Point2(0, 0), Point2(10, 0))))  #512 (line in Coconut source)
    assert findRotateTo((_coconut_complex_partial(_coconut.operator.eq, {1: Point2(1, 1)}, 2, ())), TRIANGLE).__fmap__(toPoints) == Just(  #515 (line in Coconut source)
        [Point2(1, 1), Point2(0, 0), Point2(2, 0)])  #516 (line in Coconut source)
    assert findRotateTo((_coconut_complex_partial(_coconut.operator.eq, {1: Point2(7, 0)}, 2, ())), TRIANGLE) == nothing  #518 (line in Coconut source)
    assert toPoints(rotateRight(1, TRIANGLE)) == [  #519 (line in Coconut source)
        Point2(2, 0),  #520 (line in Coconut source)
        Point2(1, 1),  #521 (line in Coconut source)
        Point2(0, 0)]  #522 (line in Coconut source)
    assert rotateLeft(1, rotateRight(1, TRIANGLE)) == TRIANGLE  #524 (line in Coconut source)
    assert hash(rotateRight(1, TRIANGLE)) == hash(TRIANGLE)  #525 (line in Coconut source)
    assert rotateRight(1, TRIANGLE) == TRIANGLE != toClockwiseOrder(TRIANGLE)  #526 (line in Coconut source)
    assert (  #527 (line in Coconut source)
        (isinstance)(  #533 (line in Coconut source)
        raised(  #528 (line in Coconut source)
            lambda: simpleFromPoints(  #529 (line in Coconut source)
                [Point2(0, 0), Point2(2, 2), Point2(2, 0), Point2(0, 3)])),  #530 (line in Coconut source)
        ValueError))  #533 (line in Coconut source)
    assert (isinstance)(raised(lambda: fromPoints([Point2(0, 0), Point2(2, 2)])), ValueError)  #535 (line in Coconut source)



def test_polygons_with_holes():  #538 (line in Coconut source)
    assert area(MULTI) == area(outerBoundary(MULTI)) - 1  #539 (line in Coconut source)
    assert polygonHoles(MULTI) == [toClockwiseOrder(TRIANGLE),]  #540 (line in Coconut source)
    assert size(MULTI) == 6  #541 (line in Coconut source)
    assert inPolygon(Point2(1, HALF), MULTI) == Outside()  #542 (line in Coconut source)
    assert inPolygon(Point2(1, 0), MULTI) == OnBoundary()  #543 (line in Coconut source)
    assert inPolygon(Point2(1, -HALF), MULTI) == Inside()  #544 (line in Coconut source)
    assert toCounterClockWiseOrder(toClockwiseOrder(MULTI)) == MULTI  #545 (line in Coconut source)
    assert (len)((intersect)(horizontalLine(0), Boundary(MULTI))) == 3  #546 (line in Coconut source)
    assert (len)((intersect)(horizontalLine(HALF), MULTI)) == 2  #547 (line in Coconut source)
    assert inPolygon(pickPoint(MULTI), MULTI) == Inside()  #548 (line in Coconut source)
    assert [i for i, _ in reflexVertices(MULTI)] == [3, 4, 5]  #549 (line in Coconut source)



@pytest.mark.parametrize("seed", range(200))  #552 (line in Coconut source)
def test_random_polygons(seed):  #553 (line in Coconut source)
    r = Random(seed)  #554 (line in Coconut source)
    polygon = randomPolygon(r)  #555 (line in Coconut source)
    if not isSimple(polygon):  #556 (line in Coconut source)
        return  #557 (line in Coconut source)
    assert isCounterClockwise(polygon)  #558 (line in Coconut source)
    assert signedArea(polygon) == area(polygon) > 0  #559 (line in Coconut source)
    assert inPolygon(pickPoint(polygon), polygon) == Inside()  #560 (line in Coconut source)
    ring = toPoints(polygon)  #561 (line in Coconut source)
    assert len(strictlyConvexVertices(polygon)) >= 3  #562 (line in Coconut source)
    if len(ring) > 3:  #563 (line in Coconut source)
        d = findDiagonal(polygon)  #564 (line in Coconut source)
        i, j = sorted([ring.index(d.start), ring.index(d.end)])  #565 (line in Coconut source)
        parts = [  #566 (line in Coconut source)
            SimplePolygon(ring[i:j + 1]),  #567 (line in Coconut source)
            SimplePolygon([*ring[j:], *ring[:i + 1]])]  #568 (line in Coconut source)
        assert sum(map(signedArea, parts)) == area(polygon)  #570 (line in Coconut source)
        assert all((signedArea(p) >= 0 for p in parts))  #571 (line in Coconut source)
    low, high = extremesLinear(Vector2(1, 2), polygon)  #572 (line in Coconut source)
    along = lambda q: q.x + 2 * q.y  #573 (line in Coconut source)
    assert (along(low), along(high)) == (min(map(along, ring)), max(map(along, ring)))  #574 (line in Coconut source)
    line = Line(p2(r, 8), Vector2(r.randint(1, 3), r.randint(-3, 3)))  #575 (line in Coconut source)
    parts_ = (intersect)(line, polygon)  #576 (line in Coconut source)
    at = lambda t: line.anchorPoint + line.direction * t  #577 (line in Coconut source)
    assert all(  #578 (line in Coconut source)
        ((inPolygon(at(Fraction(k, 7)), polygon) != Outside())  #579 (line in Coconut source)
        == any(((intersects)(at(Fraction(k, 7)), part) for part in parts_))  #580 (line in Coconut source)
        for k in range(-30, 30)))  #581 (line in Coconut source)
    edges = (intersect)(line, Boundary(polygon))  #583 (line in Coconut source)
    assert all(  #584 (line in Coconut source)
        (inPolygon(q, polygon) == OnBoundary() for q in edges if (isinstance)(q, Point)))  #585 (line in Coconut source)
    assert all(  #587 (line in Coconut source)
        ((inPolygon(at(Fraction(k, 7)), polygon) == OnBoundary())  #588 (line in Coconut source)
        == any(((intersects)(at(Fraction(k, 7)), part) for part in edges))  #589 (line in Coconut source)
        for k in range(-30, 30)))  #590 (line in Coconut source)



@pytest.mark.parametrize("seed", range(60))  #594 (line in Coconut source)
def test_convex_polygons(seed):  #595 (line in Coconut source)
    r = Random(seed)  #596 (line in Coconut source)
    convex = evalRand(Convex.randomConvex(r.randint(3, 9), 20), mkStdGen(seed))  #597 (line in Coconut source)
    polygon = convex.simplePolygon  #598 (line in Coconut source)
    assert Convex.verifyConvex(convex)  #599 (line in Coconut source)
    assert centroid(polygon) == Point2(0, 0)  #600 (line in Coconut source)
    ring = toPoints(polygon)  #601 (line in Coconut source)
    at = lambda: Point2(Fraction(r.randint(-9, 9), 10), Fraction(r.randint(-9, 9), 10))  #602 (line in Coconut source)
    tried = [*ring, *(at() for _ in range(20))]  #603 (line in Coconut source)
    assert [Convex.inConvex(q, convex) for q in tried] == [  #604 (line in Coconut source)
        inPolygon(q, polygon) for q in tried]  #605 (line in Coconut source)
    assert squaredEuclideanDist(*Convex.diametralPair(convex)) == max(  #607 (line in Coconut source)
        (squaredEuclideanDist(a, b) for a, b in combinations(ring, 2)))  #608 (line in Coconut source)
    for_ = [q for q in tried if Convex.inConvex(q, convex) == Outside()]  #610 (line in Coconut source)
    assert all(  #611 (line in Coconut source)
        (turn(q, Convex.leftTangent(convex, q), v) <= 0  #612 (line in Coconut source)
        and turn(q, Convex.rightTangent(convex, q), v) >= 0  #613 (line in Coconut source)
        for q in for_  #614 (line in Coconut source)
        for v in ring))  #615 (line in Coconut source)
    other = evalRand(Convex.randomConvex(5, 20), mkStdGen(seed + 1000))  #617 (line in Coconut source)
    total = Convex.minkowskiSum(convex, other)  #618 (line in Coconut source)
    from prelude.Algorithms.Geometry.ConvexHull import convexHull  #619 (line in Coconut source)

    others = toPoints(other.simplePolygon)  #621 (line in Coconut source)
    assert total == convexHull([a + b.vector for a in ring for b in others])  #622 (line in Coconut source)
    far = translateBy(Vector2(5, 0), other)  #623 (line in Coconut source)
    merged, lower, upper = Convex.merge(convex, far)  #624 (line in Coconut source)
    assert merged == convexHull([*ring, *toPoints(far.simplePolygon)])  #625 (line in Coconut source)
    line = Line(at(), Vector2(r.randint(1, 3), r.randint(-3, 3)))  #626 (line in Coconut source)
    found = (intersect)(line, convex)  #627 (line in Coconut source)
    assert ([] if found == NoIntersection() else [found,]) == (intersect)(line, polygon)  #628 (line in Coconut source)



def test_monotone_polygons():  #631 (line in Coconut source)
    made = Monotone.monotoneFrom(  #632 (line in Coconut source)
        Vector2(1, 0), [Point2(0, 0), Point2(1, 3), Point2(3, 0), Point2(2, -1)])  #633 (line in Coconut source)
    assert toPoints(made) == [Point2(0, 0), Point2(2, -1), Point2(3, 0), Point2(1, 3)]  #635 (line in Coconut source)
    assert Monotone.isMonotone(Vector2(1, 0), made)  #636 (line in Coconut source)
    made_ = evalRand(Monotone.randomMonotoneDirected(20, Vector2(1, 2)), mkStdGen(1))  #637 (line in Coconut source)
    assert Monotone.isMonotone(Vector2(1, 2), made_)  #638 (line in Coconut source)
    zigzag = fromPoints(  #639 (line in Coconut source)
        [Point2(0, 0), Point2(9, 0), Point2(2, 1), Point2(9, 2), Point2(0, 2)])  #640 (line in Coconut source)
    assert not Monotone.isMonotone(Vector2(1, 0), zigzag)  #642 (line in Coconut source)
    assert Monotone.isMonotone(Vector2(0, 1), zigzag)  #643 (line in Coconut source)
