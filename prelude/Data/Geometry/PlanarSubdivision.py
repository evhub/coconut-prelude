#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe4223cc4

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Geometry/PlanarSubdivision.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Geometry.PlanarSubdivision: what line segments divide the plane into.

    square = [Point2(0, 0), Point2(4, 0), Point2(4, 4), Point2(0, 4)]
    found = fromSegments(
        ClosedLineSegment(p, q) for p, q in zip(square, [*square[1:], square[0]])
    )
    numFaces(found), outerFaceId(found)
    # (2, FaceId(0))
    area(internalFacePolygon(FaceId(1), found).core)
    # 16

The functions of prelude.Data.PlanarGraph say what's next to what in it. Its face 0 is the
one around everything. Any other one has edges around it, but can have holes, in which other
parts of the subdivision are. Haskell's PlaneGraph, for connected ones, and its
PlanarSubdivision are the same type here.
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



if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #19 (line in Coconut source)

import prelude.Data.PlanarGraph as _PlanarGraph  #21 (line in Coconut source)
from prelude.base.types import error  #22 (line in Coconut source)
from prelude.base.types import nothing  #22 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #23 (line in Coconut source)
from prelude.Algorithms.Geometry.LineSegmentIntersection import cutSegments  #24 (line in Coconut source)
from prelude.Data.Ext import Ext  #25 (line in Coconut source)
from prelude.Data.Ext import coreOf  #25 (line in Coconut source)
from prelude.Data.Ext import extraOf  #25 (line in Coconut source)
from prelude.Data.Geometry.Boundary import Inside  #26 (line in Coconut source)
from prelude.Data.Geometry.Boundary import Outside  #26 (line in Coconut source)
from prelude.Data.Geometry.Boundary import PointLocationResult  #26 (line in Coconut source)
from prelude.Data.Geometry.Box import boundingBoxList  #27 (line in Coconut source)
from prelude.Data.Geometry.Box import corners  #27 (line in Coconut source)
from prelude.Data.Geometry.Box import grow  #27 (line in Coconut source)
from prelude.Data.Geometry.LineSegment import ClosedLineSegment  #28 (line in Coconut source)
from prelude.Data.Geometry.Point import Point2  #29 (line in Coconut source)
from prelude.Data.Geometry.Point import sortAround  #29 (line in Coconut source)
from prelude.Data.Geometry.Point import sortAroundWith  #29 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import MultiPolygon  #30 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import Polygon  #30 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import SimplePolygon  #30 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import toClockwiseOrder  #30 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import toCounterClockWiseOrder  #30 (line in Coconut source)
from prelude.Data.Geometry.Vector import Vector2  #37 (line in Coconut source)
from prelude.Data.Geometry.VerticalRayShooting import VerticalRayShootingStructure  #38 (line in Coconut source)
from prelude.Data.Geometry.VerticalRayShooting import heightAt  #38 (line in Coconut source)
from prelude.Data.Geometry.VerticalRayShooting import segmentAbove  #38 (line in Coconut source)
from prelude.Data.Geometry.VerticalRayShooting import verticalRayShootingStructure  #38 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.PlanarGraph")  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Data.PlanarGraph import *  # NOQA (re-exported)  #44 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Data.PlanarGraph import orbits  #45 (line in Coconut source)


_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #48 (line in Coconut source)
_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #48 (line in Coconut source)
_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #48 (line in Coconut source)
if TYPE_CHECKING:  #48 (line in Coconut source)
    class _coconut_data_fields_PlanarSubdivision(_coconut.typing.Tuple['Embedding', 'T.Tuple[T.Any, ...]', 'T.Tuple[_coconut_typevar_V_0, ...]', 'T.Mapping[Dart, _coconut_typevar_E_0]', 'T.Tuple[_coconut_typevar_F_0, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_E_0, _coconut_typevar_F_0]):  #48 (line in Coconut source)
        __match_args__ = ('embedding', 'locations', 'vertexData', 'dartData', 'faceData')  #48 (line in Coconut source)
        def __new__(cls,  #48 (line in Coconut source)
            embedding: 'Embedding',  #49 (line in Coconut source)
            locations: 'T.Tuple[T.Any, ...]',  #50 (line in Coconut source)
            vertexData: 'T.Tuple[_coconut_typevar_V_0, ...]',  #51 (line in Coconut source)
            dartData: 'T.Mapping[Dart, _coconut_typevar_E_0]',  #52 (line in Coconut source)
            faceData: 'T.Tuple[_coconut_typevar_F_0, ...]'):  #53 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #48 (line in Coconut source)
        @_coconut.property  #48 (line in Coconut source)
        def embedding(self) -> 'Embedding':  #48 (line in Coconut source)
            raise _coconut.NotImplementedError()  #48 (line in Coconut source)
        @_coconut.property  #48 (line in Coconut source)
        def locations(self) -> 'T.Tuple[T.Any, ...]':  #48 (line in Coconut source)
            raise _coconut.NotImplementedError()  #48 (line in Coconut source)
        @_coconut.property  #48 (line in Coconut source)
        def vertexData(self) -> 'T.Tuple[_coconut_typevar_V_0, ...]':  #48 (line in Coconut source)
            raise _coconut.NotImplementedError()  #48 (line in Coconut source)
        @_coconut.property  #48 (line in Coconut source)
        def dartData(self) -> 'T.Mapping[Dart, _coconut_typevar_E_0]':  #48 (line in Coconut source)
            raise _coconut.NotImplementedError()  #48 (line in Coconut source)
        @_coconut.property  #48 (line in Coconut source)
        def faceData(self) -> 'T.Tuple[_coconut_typevar_F_0, ...]':  #48 (line in Coconut source)
            raise _coconut.NotImplementedError()  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    class _coconut_data_fields_PlanarSubdivision(_coconut.NamedTuple("PlanarSubdivision", [("embedding", 'Embedding'), ("locations", 'T.Tuple[T.Any, ...]'), ("vertexData", 'T.Tuple[_coconut_typevar_V_0, ...]'), ("dartData", 'T.Mapping[Dart, _coconut_typevar_E_0]'), ("faceData", 'T.Tuple[_coconut_typevar_F_0, ...]')]), _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_E_0, _coconut_typevar_F_0]):  #48 (line in Coconut source)
        __slots__ = ()  #48 (line in Coconut source)
class PlanarSubdivision(_coconut_data_fields_PlanarSubdivision[_coconut_typevar_V_0, _coconut_typevar_E_0, _coconut_typevar_F_0], _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_E_0, _coconut_typevar_F_0]):  #48 (line in Coconut source)
    """
    data PlanarSubdivision s v e f r
    """  #57 (line in Coconut source)

    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('embedding', 'locations', 'vertexData', 'dartData', 'faceData')  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        embedding: Embedding  #48 (line in Coconut source)
        locations: T.Tuple[T.Any, ...]  #48 (line in Coconut source)
        vertexData: T.Tuple[_coconut_typevar_V_0, ...]  #48 (line in Coconut source)
        dartData: T.Mapping[Dart, _coconut_typevar_E_0]  #48 (line in Coconut source)
        faceData: T.Tuple[_coconut_typevar_F_0, ...]  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (embedding, locations, vertexData, dartData, faceData,) = _coconut.data_field_getters(5)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)

    @_coconut_tco  #59 (line in Coconut source)
    def __pmap__(  #59 (line in Coconut source)
        self,  #60 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #61 (line in Coconut source)
        ) -> PlanarSubdivision[_coconut_typevar_V_0, _coconut_typevar_E_0, _coconut_typevar_F_0]:  #62 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(  #62 (line in Coconut source)
            locations=tuple(map(func, self.locations)))  #63 (line in Coconut source)


    def __boundingPoints__(self) -> _coconut.typing.Iterable[T.Any]:  #66 (line in Coconut source)
        return self.locations  #66 (line in Coconut source)


    # Making them.



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('embedding', 'locations', 'vertexData', 'dartData', 'faceData'))  #66 (line in Coconut source)

def fromSegments(  #72 (line in Coconut source)
    segments: _coconut.typing.Iterable[T.Any]  #73 (line in Coconut source)
    ) -> PlanarSubdivision[T.Tuple[T.Any, ...], T.Any, (_coconut.typing.Tuple[()])]:  #74 (line in Coconut source)
    """
    fromConnectedSegments :: (Ord r, Num r) => [LineSegment 2 p r :+ e] -> PlanarSubdivision s (NonEmpty p) e () r
    -- from line segments that only meet at their ends, which needn't be connected. A
    -- vertex's data is everything extra about the ends that are there, and the vertices are
    -- in order from left to right. The i-th segment is Dart(i)
    """  #80 (line in Coconut source)
    given = list(segments)  #81 (line in Coconut source)
    ends = [(coreOf(s).start, coreOf(s).end) for s in given]  #82 (line in Coconut source)
    extras = collectby(coreOf, [p for pair in ends for p in pair], extraOf)  #83 (line in Coconut source)
    points = tuple(sorted(extras))  #84 (line in Coconut source)
    leaving = collectby(  #85 (line in Coconut source)
        _coconut.operator.itemgetter((0)), [  #86 (line in Coconut source)
            pair  #88 (line in Coconut source)
            for i, (p, q) in enumerate(ends)  #89 (line in Coconut source)
            for pair in (  #90 (line in Coconut source)
                (coreOf(p), Ext(coreOf(q), Dart(i))),  #91 (line in Coconut source)
                (coreOf(q), Ext(coreOf(p), Dart(i, -1))))], _coconut.operator.itemgetter((1)))  #92 (line in Coconut source)
    around = tuple((tuple((e.extra for e in sortAround(p, leaving[p]))) for p in points))  #97 (line in Coconut source)
    embedded = embedding(around, _faces(ends, points, around))  #98 (line in Coconut source)
    return PlanarSubdivision(  #99 (line in Coconut source)
        embedded,  #100 (line in Coconut source)
        points,  #101 (line in Coconut source)
        tuple((tuple(extras[p]) for p in points)),  #102 (line in Coconut source)
        frozendict(  #103 (line in Coconut source)
            {d: extraOf(s) for i, s in enumerate(given) for d in (Dart(i), Dart(i, -1))}),  #104 (line in Coconut source)
        ((),) * len(embedded.faceCycles))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSegments)  #72 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def fromCrossingSegments(  #110 (line in Coconut source)
    segments: _coconut.typing.Iterable[T.Any]  #111 (line in Coconut source)
    ) -> PlanarSubdivision[T.Tuple[T.Any, ...], T.List[T.Any], (_coconut.typing.Tuple[()])]:  #112 (line in Coconut source)
    """
    What any line segments divide the plane into, which can also cross each other, or go
    along each other. An edge's data is the segments that it's a part of.
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(fromSegments)(cutSegments(segments))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromCrossingSegments)  #110 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def fromConnectedSegments(  #120 (line in Coconut source)
    segments: _coconut.typing.Iterable[T.Any]  #121 (line in Coconut source)
    ) -> PlanarSubdivision[T.Tuple[T.Any, ...], T.Any, (_coconut.typing.Tuple[()])]:  #122 (line in Coconut source)
    """
    fromConnectedSegments :: (Ord r, Num r) => [LineSegment 2 p r :+ e] -> PlanarSubdivision s (NonEmpty p) e () r
    -- the same as fromSegments
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(fromSegments)(segments)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromConnectedSegments)  #120 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def _faces(  #130 (line in Coconut source)
    ends: T.List[(_coconut.typing.Tuple[T.Any, T.Any])],  #131 (line in Coconut source)
    points: T.Tuple[T.Any, ...],  #132 (line in Coconut source)
    around: T.Tuple[Cycle, ...]  #133 (line in Coconut source)
    ) -> T.Tuple[T.Tuple[Cycle, ...], ...]:  #134 (line in Coconut source)
    """
    The cycles around each face, by finding the face that each part of the subdivision is in.
    """  #137 (line in Coconut source)
    tails = {d: points[v] for v, ds in enumerate(around) for d in ds}  #138 (line in Coconut source)
    cycles = orbits(around)  #139 (line in Coconut source)
    # Cycles go around a face clockwise, and around a part of the subdivision the other way.
    inner = [ds for ds in cycles if _doubleArea(ds, tails) < 0]  #141 (line in Coconut source)
    outer = [ds for ds in cycles if _doubleArea(ds, tails) >= 0]  #142 (line in Coconut source)
    cycleOf = {d: i for i, ds in enumerate(inner) for d in ds}  #143 (line in Coconut source)
    partOf = {d: i for i, ds in enumerate(outer) for d in ds}  #144 (line in Coconut source)
    rays = verticalRayShootingStructure(  #145 (line in Coconut source)
        (Ext(ClosedLineSegment(*s), i) for i, s in enumerate(ends))  #146 (line in Coconut source)
        ) if len(outer) > 1 else None  #147 (line in Coconut source)
    places = {p: v for v, p in enumerate(points)}  #148 (line in Coconut source)
    above = [  #149 (line in Coconut source)
        None  #150 (line in Coconut source)
        if rays is None  #151 (line in Coconut source)
        else dartAboveIn(  #152 (line in Coconut source)
            max((tails[d] for d in ds), key=(lambda p: (p.y, p.x))),  #153 (line in Coconut source)
            rays,  #154 (line in Coconut source)
            lambda p: [Ext(tails[twin(d)], d) for d in around[places[p]]])  #155 (line in Coconut source)
        for ds in outer]  #157 (line in Coconut source)

    # Each part's first vertex is below the one that it's in, if that's another one's hole.
    @_coconut_tco  #161 (line in Coconut source)
    def faceOf(d: _coconut.typing.Optional[Dart]) -> int:  #161 (line in Coconut source)
        while True:  #161 (line in Coconut source)
            if d is None:  #162 (line in Coconut source)
                return 0  #162 (line in Coconut source)
            if d in cycleOf:  #162 (line in Coconut source)
                return cycleOf[d] + 1  #162 (line in Coconut source)
            try:  #162 (line in Coconut source)
                _coconut_tre_check_0 = faceOf is _coconut_recursive_func_0  #162 (line in Coconut source)
            except _coconut.NameError:  #162 (line in Coconut source)
                _coconut_tre_check_0 = False  #162 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #162 (line in Coconut source)
                (d,) = (above[partOf[d]],)  #162 (line in Coconut source)
                continue  #162 (line in Coconut source)
            else:  #162 (line in Coconut source)
                return _coconut_tail_call_of(faceOf)(above[partOf[d]])  #162 (line in Coconut source)
            return None  #161 (line in Coconut source)

    _coconut_recursive_func_0 = faceOf  #161 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(faceOf, None, lambda: {"_coconut": lambda: _coconut, "Dart": lambda: Dart, "int": lambda: int})  #161 (line in Coconut source)


    holes = collectby(_coconut.operator.itemgetter((0)), [(faceOf(d), ds) for d, ds in zip(above, outer)], _coconut.operator.itemgetter((1)))  #165 (line in Coconut source)
    return _coconut_tail_call_of(tuple)(  #166 (line in Coconut source)
        ((*([] if i == 0 else [inner[i - 1],]), *holes.get(i, []))  #167 (line in Coconut source)
        for i in range(len(inner) + 1)))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_faces)  #130 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def _doubleArea(ds: Cycle, tails: T.Mapping[Dart, T.Any]) -> T.Any:  #172 (line in Coconut source)
    return _coconut_tail_call_of(sum)(  #172 (line in Coconut source)
        (p.x * q.y - p.y * q.x for d in ds for p, q in [(tails[d], tails[twin(d)]),]))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_doubleArea)  #172 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def dartAboveIn(  #177 (line in Coconut source)
    p: T.Any,  #178 (line in Coconut source)
    rays: VerticalRayShootingStructure,  #179 (line in Coconut source)
    leaving: _coconut.typing.Callable[[T.Any], T.List[T.Any]]) -> _coconut.typing.Optional[Dart]:  #180 (line in Coconut source)
    """
    A dart whose right face is directly above a point, from a structure of the segments with
    the numbers of their edges, and the darts that leave a vertex, as what's extra about the
    places where they go to.
    """  #186 (line in Coconut source)
    found: T.Any = segmentAbove(p, rays)  #187 (line in Coconut source)
    if found == nothing:  #188 (line in Coconut source)
        return None  #189 (line in Coconut source)
    s = found.x.core  #190 (line in Coconut source)
    ends = [coreOf(s.start), coreOf(s.end)]  #191 (line in Coconut source)
    at = Point2(p.x, heightAt(p.x, min(ends), max(ends)))  #192 (line in Coconut source)
    if at in ends:  #195 (line in Coconut source)
        return _coconut_tail_call_of(twin)(sortAroundWith(Vector2(0, -1), at, leaving(at))[-1].extra)  #194 (line in Coconut source)
    return _coconut_tail_call_of(Dart)(found.x.extra, 1 if ends[0].x < ends[1].x else -1)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dartAboveIn)  #177 (line in Coconut source)


if TYPE_CHECKING:  #200 (line in Coconut source)
    def _rings(polygon: Polygon[T.Any]) -> T.List[Polygon[T.Any]]:  #200 (line in Coconut source)
        """A polygon's boundaries, all of which have its inside to their left."""  #200 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #200 (line in Coconut source)
            if _coconut.isinstance(polygon, _coconut.unhandled_data_type(SimplePolygon, 1)[0] or SimplePolygon) or _coconut.isinstance(polygon, _coconut.unhandled_data_type(MultiPolygon, 2)[0] or MultiPolygon):  #200 (line in Coconut source)
                pass  #200 (line in Coconut source)
            else:  #200 (line in Coconut source)
                _coconut.match_must_be_total(polygon)  #200 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, SimplePolygon, 'SimplePolygon', 1)  # type: _coconut_matched_fields  #203 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, MultiPolygon, 'MultiPolygon', 2)  # type: _coconut_matched_fields  #204 (line in Coconut source)
        if _coconut.isinstance(polygon, SimplePolygon):  #203 (line in Coconut source)
            _coconut_case_p_0 = polygon  #203 (line in Coconut source)
            return [toCounterClockWiseOrder(_coconut_case_p_0),]  #203 (line in Coconut source)
        if _coconut.isinstance(polygon, MultiPolygon):  #204 (line in Coconut source)
            _coconut_case_p_1 = _coconut.data_fields_tuple(_coconut.fields_of(MultiPolygon)(polygon))[0]  #204 (line in Coconut source)
            holes = _coconut.data_fields_tuple(_coconut.fields_of(MultiPolygon)(polygon))[1]  #204 (line in Coconut source)
            return [toCounterClockWiseOrder(_coconut_case_p_1), *(toClockwiseOrder(h) for h in holes)]  #205 (line in Coconut source)


        raise _coconut.NotImplementedError  #200 (line in Coconut source)
else:  #200 (line in Coconut source)
    @_coconut_match_params('1 polygon', {"polygon": 'Polygon[T.Any]', "return": 'T.List[Polygon[T.Any]]'})  #200 (line in Coconut source)
    def _rings(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #200 (line in Coconut source)
        """A polygon's boundaries, all of which have its inside to their left."""  #200 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #200 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #200 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #200 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #200 (line in Coconut source)
        if not _coconut_match_check_0:  #203 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #203 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #203 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #203 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, SimplePolygon if TYPE_CHECKING or _coconut_type(SimplePolygon) is _coconut_type else _coconut_checkable(SimplePolygon)):  #203 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_0  #203 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, SimplePolygon, 'SimplePolygon', 1)  # type: _coconut_matched_fields  #203 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #203 (line in Coconut source)
                        if not _coconut_match_kwargs:  #203 (line in Coconut source)
                            _coconut_match_check_0 = True  #203 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #203 (line in Coconut source)
                        _coconut_match_check_0 = None  #203 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, SimplePolygon, 'SimplePolygon', 1, ())  #203 (line in Coconut source)
            if _coconut_match_check_0:  #203 (line in Coconut source)
                p = _coconut_match_set_name_p  #203 (line in Coconut source)

                return [toCounterClockWiseOrder(p),]  #203 (line in Coconut source)

        if not _coconut_match_check_0:  #204 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #204 (line in Coconut source)
            if _coconut_match_args_len == 1:  #204 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #204 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, MultiPolygon if TYPE_CHECKING or _coconut_type(MultiPolygon) is _coconut_type else _coconut_checkable(MultiPolygon)):  #204 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, MultiPolygon, 'MultiPolygon', 2)  # type: _coconut_matched_fields  #204 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #204 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_3[0]  #204 (line in Coconut source)
                        _coconut_match_set_name_holes = _coconut_match_temp_3[1]  #204 (line in Coconut source)
                        if not _coconut_match_kwargs:  #204 (line in Coconut source)
                            _coconut_match_check_0 = True  #204 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #204 (line in Coconut source)
                        _coconut_match_check_0 = None  #204 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, MultiPolygon, 'MultiPolygon', 2, ())  #204 (line in Coconut source)
            if _coconut_match_check_0:  #204 (line in Coconut source)
                p = _coconut_match_set_name_p  #204 (line in Coconut source)
                holes = _coconut_match_set_name_holes  #204 (line in Coconut source)

                return [toCounterClockWiseOrder(p), *(toClockwiseOrder(h) for h in holes)]  #205 (line in Coconut source)



        if not _coconut_match_check_0:  #200 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _rings', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #200 (line in Coconut source)




@_coconut_tco  #209 (line in Coconut source)
def fromPolygons(  #209 (line in Coconut source)
    outside: T.Any,  #210 (line in Coconut source)
    polygons: _coconut.typing.Iterable[T.Any]  #211 (line in Coconut source)
    ) -> PlanarSubdivision[T.Any, (_coconut.typing.Tuple[()]), T.Any]:  #212 (line in Coconut source)
    """
    fromPolygons :: (Ord r, Num r) => f -> NonEmpty (Polygon t p r :+ f) -> PlanarSubdivision s p () f r
    -- from disjoint polygons, with each one's extra as the data of its face, and the given
    -- data for the rest. A polygon can be in another one's hole
    """  #217 (line in Coconut source)
    given = [  #218 (line in Coconut source)
        Ext(s, extraOf(p)) for p in polygons for ring in _rings(coreOf(p))  #219 (line in Coconut source)
        for s in ring.edges()]  #220 (line in Coconut source)
    found = fromSegments(given)  #222 (line in Coconut source)
    inside = {leftFace(Dart(i), found): s.extra for i, s in enumerate(given)}  #223 (line in Coconut source)
    return _coconut_tail_call_of(found._replace)(  #224 (line in Coconut source)
        vertexData=tuple((extras[0] for extras in found.vertexData)),  #225 (line in Coconut source)
        dartData=frozendict({d: () for d in found.dartData}),  #226 (line in Coconut source)
        faceData=tuple((inside.get(f, outside) for f in faceIds(found))))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromPolygons)  #209 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def fromPolygon(  #231 (line in Coconut source)
    polygon: Polygon[T.Any],  #232 (line in Coconut source)
    inside: T.Any,  #233 (line in Coconut source)
    outside: T.Any  #234 (line in Coconut source)
    ) -> PlanarSubdivision[T.Any, (_coconut.typing.Tuple[()]), T.Any]:  #235 (line in Coconut source)
    """
    fromPolygon :: (Ord r, Num r) => Polygon t p r -> f -> f -> PlanarSubdivision s p () f r
    -- with the data for its inside, and for the outside
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of(fromPolygons)(outside, [Ext(polygon, inside),])  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromPolygon)  #231 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def fromSimplePolygon(  #243 (line in Coconut source)
    polygon: Polygon[T.Any],  #244 (line in Coconut source)
    inside: T.Any,  #245 (line in Coconut source)
    outside: T.Any  #246 (line in Coconut source)
    ) -> PlanarSubdivision[T.Any, (_coconut.typing.Tuple[()]), T.Any]:  #247 (line in Coconut source)
    """
    fromSimplePolygon :: (Ord r, Num r) => SimplePolygon p r -> f -> f -> PlanarSubdivision s p () f r
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(fromPolygon)(polygon, inside, outside)  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSimplePolygon)  #243 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def polygonFaceData(  #254 (line in Coconut source)
    n: int,  #255 (line in Coconut source)
    found: PlanarSubdivision[T.Any, T.Any, T.Any]  #256 (line in Coconut source)
    ) -> T.Tuple[PointLocationResult, ...]:  #257 (line in Coconut source)
    """
    Which of a subdivision's faces are inside of a polygon, where its first n edges are the
    polygon's, which have the inside to their left, and the others are diagonals.
    """  #261 (line in Coconut source)
    inside = {  #262 (line in Coconut source)
        leftFace(d, found) for d in dartIds(found) if isPositive(d) or d.arc >= n}  #263 (line in Coconut source)
    return _coconut_tail_call_of(tuple)((Inside() if f in inside else Outside() for f in faceIds(found)))  #265 (line in Coconut source)


# What's in them.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(polygonFaceData)  #254 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def numComponents(g: PlanarSubdivision[T.Any, T.Any, T.Any]) -> int:  #271 (line in Coconut source)
    """
    numComponents :: PlanarSubdivision s v e f r -> Int
    -- how many parts it has that aren't connected
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(sum)((len(cycles) - (i > 0) for i, cycles in enumerate(g.embedding.faceCycles)))  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(numComponents)  #271 (line in Coconut source)


def vertices(g: PlanarSubdivision[T.Any, T.Any, T.Any]) -> T.List[(_coconut.typing.Tuple[VertexId, T.Any])]:  #279 (line in Coconut source)
    """
    vertices :: PlanarSubdivision s v e f r -> Vector (VertexId' s, VertexData r v)
    -- with their places, and their data as what's extra about those
    """  #283 (line in Coconut source)
    return [(v, Ext(p, x)) for v, p, x in zip(vertexIds(g), g.locations, g.vertexData)]  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertices)  #279 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def locationOf(v: VertexId) -> T.Any:  #287 (line in Coconut source)
    """
    locationOf :: VertexId' s -> Lens' (PlanarSubdivision s v e f r) (Point 2 r)
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(lens)(  #291 (line in Coconut source)
        lambda g: g.locations[v.unVertexId],  #292 (line in Coconut source)
        lambda g, p: g._replace(  #293 (line in Coconut source)
            locations=tuple(  #294 (line in Coconut source)
                (p if i == v.unVertexId else q for i, q in enumerate(g.locations)))))  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(locationOf)  #287 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def _placed(v: VertexId, g: T.Any) -> T.Any:  #301 (line in Coconut source)
    return _coconut_tail_call_of(Ext)(  #301 (line in Coconut source)
        g.locations[v.unVertexId], g.vertexData[v.unVertexId])  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_placed)  #301 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def edgeSegment(d: Dart, g: PlanarSubdivision[T.Any, T.Any, T.Any]) -> T.Any:  #306 (line in Coconut source)
    """
    edgeSegment :: Dart s -> PlanarSubdivision s v e f r -> LineSegment 2 v r :+ e
    """  #309 (line in Coconut source)
    return _coconut_tail_call_of(Ext)(  #310 (line in Coconut source)
        ClosedLineSegment(_placed(tailOf(d, g), g), _placed(headOf(d, g), g)),  #311 (line in Coconut source)
        g.dartData[d])  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeSegment)  #306 (line in Coconut source)


def edgeSegments(g: PlanarSubdivision[T.Any, T.Any, T.Any]) -> T.List[(_coconut.typing.Tuple[Dart, T.Any])]:  #316 (line in Coconut source)
    """
    edgeSegments :: PlanarSubdivision s v e f r -> Vector (Dart s, LineSegment 2 v r :+ e)
    """  #319 (line in Coconut source)
    return [(d, edgeSegment(d, g)) for d in edgeIds(g)]  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeSegments)  #316 (line in Coconut source)


@_coconut_tco  #323 (line in Coconut source)
def outerFaceId(g: PlanarSubdivision[T.Any, T.Any, T.Any]) -> FaceId:  #323 (line in Coconut source)
    """
    outerFaceId :: PlanarSubdivision s v e f r -> FaceId' s
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(FaceId)(0)  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outerFaceId)  #323 (line in Coconut source)


def internalFaceIds(g: PlanarSubdivision[T.Any, T.Any, T.Any]) -> T.List[FaceId]:  #330 (line in Coconut source)
    """
    internalFaces' :: PlanarSubdivision s v e f r -> Vector (FaceId' s)
    """  #333 (line in Coconut source)
    return faceIds(g)[1:]  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(internalFaceIds)  #330 (line in Coconut source)


def internalFaces(  #337 (line in Coconut source)
    g: PlanarSubdivision[T.Any, T.Any, T.Any]  #338 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[FaceId, T.Any])]:  #339 (line in Coconut source)
    """
    internalFaces :: PlanarSubdivision s v e f r -> Vector (FaceId' s, FaceData (Dart s) f)
    """  #342 (line in Coconut source)
    return faces(g)[1:]  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(internalFaces)  #337 (line in Coconut source)


@_coconut_tco  #346 (line in Coconut source)
def outerBoundaryDarts(  #346 (line in Coconut source)
    f: FaceId,  #347 (line in Coconut source)
    g: PlanarSubdivision[T.Any, T.Any, T.Any]  #348 (line in Coconut source)
    ) -> T.List[Dart]:  #349 (line in Coconut source)
    """
    outerBoundaryDarts :: FaceId' s -> PlanarSubdivision s v e f r -> Vector (Dart s)
    -- the darts around a face, without those around its holes
    """  #353 (line in Coconut source)
    return _coconut_tail_call_of(boundary)(f, g)  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outerBoundaryDarts)  #346 (line in Coconut source)


def holesOf(f: FaceId, g: PlanarSubdivision[T.Any, T.Any, T.Any]) -> T.List[Dart]:  #357 (line in Coconut source)
    """
    holesOf :: FaceId' s -> PlanarSubdivision s v e f r -> Seq (Dart s)
    -- a dart of each of a face's holes, which has the face to its right (in Haskell, it's
    -- to its left). The outer face's holes are all that isn't in another face
    """  #362 (line in Coconut source)
    return [ds[0] for ds in _holes(f, g)]  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(holesOf)  #357 (line in Coconut source)


def _holes(f: FaceId, g: T.Any) -> T.Tuple[Cycle, ...]:  #366 (line in Coconut source)
    """The cycles around the holes of a face."""  #367 (line in Coconut source)
    cycles = g.embedding.faceCycles[f.unFaceId]  #368 (line in Coconut source)
    return cycles if f == FaceId(0) else cycles[1:]  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_holes)  #366 (line in Coconut source)


@_coconut_tco  #372 (line in Coconut source)
def _polygonOf(ds: T.List[Dart], g: T.Any) -> Polygon[T.Any]:  #372 (line in Coconut source)
    return _coconut_tail_call_of(SimplePolygon)(  #372 (line in Coconut source)
        [_placed(tailOf(d, g), g) for d in ds])  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_polygonOf)  #372 (line in Coconut source)


@_coconut_tco  #377 (line in Coconut source)
def faceBoundary(f: FaceId, g: PlanarSubdivision[T.Any, T.Any, T.Any]) -> T.Any:  #377 (line in Coconut source)
    """
    faceBoundary :: FaceId' s -> PlanarSubdivision s v e f r -> SimplePolygon v r :+ f
    -- of a face that isn't the outer one, in counterclockwise order
    """  #381 (line in Coconut source)
    if f == FaceId(0):  #384 (line in Coconut source)
        return _coconut_tail_call_of(error)("faceBoundary: the outer face")  #383 (line in Coconut source)
    return _coconut_tail_call_of(Ext)(_polygonOf(boundary(f, g)[::-1], g), g.faceData[f.unFaceId])  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(faceBoundary)  #377 (line in Coconut source)


@_coconut_tco  #389 (line in Coconut source)
def internalFacePolygon(f: FaceId, g: PlanarSubdivision[T.Any, T.Any, T.Any]) -> T.Any:  #389 (line in Coconut source)
    """
    internalFacePolygon :: FaceId' s -> PlanarSubdivision s v e f r -> SomePolygon v r :+ f
    -- a face as a polygon, whose holes are those that have an inside
    """  #393 (line in Coconut source)
    outer = faceBoundary(f, g)  #394 (line in Coconut source)
    holes = _holePolygons(f, g)  #395 (line in Coconut source)
    if holes:  #396 (line in Coconut source)
        return _coconut_tail_call_of(Ext)(MultiPolygon(outer.core, holes), outer.extra)  #396 (line in Coconut source)
    return outer  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(internalFacePolygon)  #389 (line in Coconut source)


def _holePolygons(f: FaceId, g: T.Any) -> T.List[Polygon[T.Any]]:  #399 (line in Coconut source)
    return [_polygonOf(list(ds)[::-1], g) for ds in _holes(f, g) if len(ds) > 2  #400 (line in Coconut source)
        if (  #401 (line in Coconut source)
            _doubleArea(  #402 (line in Coconut source)
                ds,  #403 (line in Coconut source)
                {d: g.locations[tailOf(d, g).unVertexId] for e in ds for d in (e, twin(e))}) > 0)]  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_holePolygons)  #399 (line in Coconut source)


@_coconut_tco  #411 (line in Coconut source)
def outerFacePolygon(g: PlanarSubdivision[T.Any, T.Any, T.Any]) -> T.Any:  #411 (line in Coconut source)
    """
    outerFacePolygon :: (Num r, Ord r) => PlanarSubdivision s v e f r -> MultiPolygon (Maybe v) r :+ f
    -- a rectangle around the whole subdivision, in which that's a hole
    """  #415 (line in Coconut source)
    _coconut_where_around_0 = corners(grow(1, boundingBoxList(g.locations)))  #417 (line in Coconut source)


    return _coconut_tail_call_of(outerFacePolygonIn)(SimplePolygon(list(_coconut_where_around_0)[::-1]), g)  #416 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(outerFacePolygon)  #411 (line in Coconut source)


@_coconut_tco  #420 (line in Coconut source)
def outerFacePolygonIn(  #420 (line in Coconut source)
    outer: Polygon[T.Any],  #421 (line in Coconut source)
    g: PlanarSubdivision[T.Any, T.Any, T.Any]  #422 (line in Coconut source)
    ) -> T.Any:  #423 (line in Coconut source)
    """
    outerFacePolygon' :: SimplePolygon v' r -> PlanarSubdivision s v e f r -> MultiPolygon (Either v' v) r :+ f
    -- what's outside of the subdivision, but inside of a polygon that's large enough
    """  #427 (line in Coconut source)
    return _coconut_tail_call_of(Ext)(MultiPolygon(outer, _holePolygons(FaceId(0), g)), g.faceData[0])  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outerFacePolygonIn)  #420 (line in Coconut source)


def internalFacePolygons(  #431 (line in Coconut source)
    g: PlanarSubdivision[T.Any, T.Any, T.Any]  #432 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[FaceId, T.Any])]:  #433 (line in Coconut source)
    """
    internalFacePolygons :: PlanarSubdivision s v e f r -> Vector (FaceId' s, SomePolygon v r :+ f)
    """  #436 (line in Coconut source)
    return [(f, internalFacePolygon(f, g)) for f in internalFaceIds(g)]  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(internalFacePolygons)  #431 (line in Coconut source)


def facePolygons(  #440 (line in Coconut source)
    g: PlanarSubdivision[T.Any, T.Any, T.Any]) -> (  #441 (line in Coconut source)
    _coconut.typing.Tuple[(_coconut.typing.Tuple[FaceId, T.Any]), T.List[(_coconut.typing.Tuple[FaceId, T.Any])]]):  #442 (line in Coconut source)
    """
    facePolygons :: (Num r, Ord r) => PlanarSubdivision s v e f r -> ((FaceId' s, MultiPolygon (Maybe v) r :+ f), Vector (FaceId' s, SomePolygon v r :+ f))
    -- the outer face's, and the others'
    """  #446 (line in Coconut source)
    return ((FaceId(0), outerFacePolygon(g)), internalFacePolygons(g))  #447 (line in Coconut source)


# What two things have in common.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(facePolygons)  #440 (line in Coconut source)


if TYPE_CHECKING:  #453 (line in Coconut source)
    def incidences(g: T.Any, x: _coconut.typing.Union[VertexId, FaceId, Dart]) -> T.List[_coconut.Union[VertexId, FaceId, Dart]]:  #453 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, FaceId, 'FaceId', 1)  # type: _coconut_matched_fields  #466 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(VertexId, _coconut.typing.cast(VertexId, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #458 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #458 (line in Coconut source)
            v = x  #458 (line in Coconut source)
            """
        incidences :: Incident s a b => PlanarSubdivision s v e f r -> a -> [b]
        -- everything that's next to a vertex, a dart, or a face
        """  #462 (line in Coconut source)
            _coconut_case_ds_0 = outgoingEdges(v, g)  #463 (line in Coconut source)
            return [*_coconut_case_ds_0, *dict.fromkeys((rightFace(d, g) for d in _coconut_case_ds_0))]  #464 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Dart, _coconut.typing.cast(Dart, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #465 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #465 (line in Coconut source)
            _coconut_case_d_0 = x  #465 (line in Coconut source)
            return [*endPoints(_coconut_case_d_0, g), leftFace(_coconut_case_d_0, g), rightFace(_coconut_case_d_0, g)]  #465 (line in Coconut source)
        if _coconut.isinstance(x, FaceId):  #466 (line in Coconut source)
            f = _coconut.data_fields_tuple(_coconut.fields_of(FaceId)(x))[0]  #466 (line in Coconut source)
            _coconut_case_ds_1 = [d for cycle_ in g.embedding.faceCycles[f] for d in cycle_]  #467 (line in Coconut source)
            return [*_coconut_case_ds_1, *dict.fromkeys((tailOf(d, g) for d in _coconut_case_ds_1))]  #468 (line in Coconut source)


        raise _coconut.NotImplementedError  #453 (line in Coconut source)
else:  #453 (line in Coconut source)
    @_coconut_match_params('2 g, x', {"g": 'T.Any', "x": '_coconut.typing.Union[VertexId, FaceId, Dart]', "return": 'T.List[_coconut.Union[VertexId, FaceId, Dart]]'})  #453 (line in Coconut source)
    def incidences(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #453 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #453 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #453 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #453 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #453 (line in Coconut source)
        if not _coconut_match_check_1:  #458 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #458 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #458 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("g")  #458 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #458 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_4  #458 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_5, VertexId):  #458 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_5  #458 (line in Coconut source)
                    if not _coconut_match_kwargs:  #458 (line in Coconut source)
                        _coconut_match_check_1 = True  #458 (line in Coconut source)
            if _coconut_match_check_1:  #458 (line in Coconut source)
                g = _coconut_match_set_name_g  #458 (line in Coconut source)
                v = _coconut_match_set_name_v  #458 (line in Coconut source)

                """
        incidences :: Incident s a b => PlanarSubdivision s v e f r -> a -> [b]
        -- everything that's next to a vertex, a dart, or a face
        """  #462 (line in Coconut source)
                ds = outgoingEdges(v, g)  #463 (line in Coconut source)
                return [*ds, *dict.fromkeys((rightFace(d, g) for d in ds))]  #464 (line in Coconut source)

        if not _coconut_match_check_1:  #465 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #465 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #465 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("g")  #465 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #465 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_6  #465 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_7, Dart):  #465 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_7  #465 (line in Coconut source)
                    if not _coconut_match_kwargs:  #465 (line in Coconut source)
                        _coconut_match_check_1 = True  #465 (line in Coconut source)
            if _coconut_match_check_1:  #465 (line in Coconut source)
                g = _coconut_match_set_name_g  #465 (line in Coconut source)
                d = _coconut_match_set_name_d  #465 (line in Coconut source)

                return [*endPoints(d, g), leftFace(d, g), rightFace(d, g)]  #465 (line in Coconut source)

        if not _coconut_match_check_1:  #466 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #466 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("g" not in _coconut_match_kwargs):  #466 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_args[0]  #466 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #466 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, FaceId if TYPE_CHECKING or _coconut_type(FaceId) is _coconut_type else _coconut_checkable(FaceId)):  #466 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, FaceId, 'FaceId', 1)  # type: _coconut_matched_fields  #466 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #466 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_9[0]  #466 (line in Coconut source)
                        if not _coconut_match_kwargs:  #466 (line in Coconut source)
                            _coconut_match_check_1 = True  #466 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #466 (line in Coconut source)
                        _coconut_match_check_1 = None  #466 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, FaceId, 'FaceId', 1, ())  #466 (line in Coconut source)
            if _coconut_match_check_1:  #466 (line in Coconut source)
                g = _coconut_match_set_name_g  #466 (line in Coconut source)
                f = _coconut_match_set_name_f  #466 (line in Coconut source)

                ds = [d for cycle_ in g.embedding.faceCycles[f] for d in cycle_]  #467 (line in Coconut source)
                return [*ds, *dict.fromkeys((tailOf(d, g) for d in ds))]  #468 (line in Coconut source)



        if not _coconut_match_check_1:  #453 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def incidences', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #453 (line in Coconut source)




def commonVertices(  #471 (line in Coconut source)
    g: T.Any,  #472 (line in Coconut source)
    x: _coconut.typing.Union[VertexId, FaceId, Dart],  #473 (line in Coconut source)
    y: _coconut.typing.Union[VertexId, FaceId, Dart]  #474 (line in Coconut source)
    ) -> T.List[VertexId]:  #475 (line in Coconut source)
    """
    commonVertices :: (Incident s a (VertexId' s), Incident s b (VertexId' s)) => PlanarSubdivision s v e f r -> a -> b -> [VertexId' s]
    """  #478 (line in Coconut source)
    return [v for v in incidences(g, x) if (isinstance)(v, VertexId) and v in incidences(g, y)]  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commonVertices)  #471 (line in Coconut source)


def commonDarts(  #482 (line in Coconut source)
    g: T.Any,  #483 (line in Coconut source)
    x: _coconut.typing.Union[VertexId, FaceId, Dart],  #484 (line in Coconut source)
    y: _coconut.typing.Union[VertexId, FaceId, Dart]  #485 (line in Coconut source)
    ) -> T.List[Dart]:  #486 (line in Coconut source)
    """
    commonDarts :: (Incident s a (Dart s), Incident s b (Dart s)) => PlanarSubdivision s v e f r -> a -> b -> [Dart s]
    """  #489 (line in Coconut source)
    return [  #490 (line in Coconut source)
        d for d in incidences(g, x)  #491 (line in Coconut source)
        if (isinstance)(d, Dart) and {d, twin(d)} & set(incidences(g, y))]  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commonDarts)  #482 (line in Coconut source)


def commonFaces(  #496 (line in Coconut source)
    g: T.Any,  #497 (line in Coconut source)
    x: _coconut.typing.Union[VertexId, FaceId, Dart],  #498 (line in Coconut source)
    y: _coconut.typing.Union[VertexId, FaceId, Dart]  #499 (line in Coconut source)
    ) -> T.List[FaceId]:  #500 (line in Coconut source)
    """
    commonFaces :: (Incident s a (FaceId' s), Incident s b (FaceId' s)) => PlanarSubdivision s v e f r -> a -> b -> [FaceId' s]
    """  #503 (line in Coconut source)
    return [f for f in incidences(g, x) if (isinstance)(f, FaceId) and f in incidences(g, y)]  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commonFaces)  #496 (line in Coconut source)


__all__ = [  #507 (line in Coconut source)
    "commonDarts",  #508 (line in Coconut source)
    "commonFaces",  #509 (line in Coconut source)
    "commonVertices",  #510 (line in Coconut source)
    "dartAboveIn",  #511 (line in Coconut source)
    "edgeSegment",  #512 (line in Coconut source)
    "edgeSegments",  #513 (line in Coconut source)
    "faceBoundary",  #514 (line in Coconut source)
    "facePolygons",  #515 (line in Coconut source)
    "fromConnectedSegments",  #516 (line in Coconut source)
    "fromCrossingSegments",  #517 (line in Coconut source)
    "fromPolygon",  #518 (line in Coconut source)
    "fromPolygons",  #519 (line in Coconut source)
    "fromSegments",  #520 (line in Coconut source)
    "fromSimplePolygon",  #521 (line in Coconut source)
    "holesOf",  #522 (line in Coconut source)
    "incidences",  #523 (line in Coconut source)
    "internalFaceIds",  #524 (line in Coconut source)
    "internalFacePolygon",  #525 (line in Coconut source)
    "internalFacePolygons",  #526 (line in Coconut source)
    "internalFaces",  #527 (line in Coconut source)
    "locationOf",  #528 (line in Coconut source)
    "numComponents",  #529 (line in Coconut source)
    "outerBoundaryDarts",  #530 (line in Coconut source)
    "outerFaceId",  #531 (line in Coconut source)
    "outerFacePolygon",  #532 (line in Coconut source)
    "outerFacePolygonIn",  #533 (line in Coconut source)
    "PlanarSubdivision",  #534 (line in Coconut source)
    "polygonFaceData",  #535 (line in Coconut source)
    "vertices"]  #536 (line in Coconut source)
__all__.extend(_PlanarGraph.__all__)  # NOQA (re-exported)  #538 (line in Coconut source)
