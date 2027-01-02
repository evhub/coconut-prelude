#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x38bfe6e4

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Geometry/PointLocation.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Geometry.PointLocation: which face of a planar subdivision a point is in.

    cornersOf = (x) => [Point2(x, 0), Point2(x + 4, 0), Point2(x + 4, 4), Point2(x, 4)]
    squares = [Ext(fromPoints(cornersOf(x)), x) for x in (0, 9)]
    found = pointLocationDS(fromPolygons("none", squares))
    [faceContaining(Point2(x, 2), found) for x in (1, 7, 11)]
    # [0, 'none', 9]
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import maybe  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.Data.Ext import Ext  #14 (line in Coconut source)
from prelude.Data.Ext import coreOf  #14 (line in Coconut source)
from prelude.Data.Geometry.Boundary import Inside  #15 (line in Coconut source)
from prelude.Data.Geometry.Boundary import OnBoundary  #15 (line in Coconut source)
from prelude.Data.Geometry.Boundary import Outside  #15 (line in Coconut source)
from prelude.Data.Geometry.Boundary import PointLocationResult  #15 (line in Coconut source)
from prelude.Data.Geometry.Internal import isOn  #21 (line in Coconut source)
from prelude.Data.Geometry.LineSegment import LineSegment  #22 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import Dart  #23 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import FaceId  #23 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import PlanarSubdivision  #23 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import dartAboveIn  #23 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import edgeSegment  #23 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import edgeSegments  #23 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import fromPolygon  #23 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import headOf  #23 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import leftFace  #23 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import outerFaceId  #23 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import outgoingEdges  #23 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import rightFace  #23 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import VertexId  #23 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import Polygon  #38 (line in Coconut source)
from prelude.Data.Geometry.VerticalRayShooting import VerticalRayShootingStructure  #39 (line in Coconut source)
from prelude.Data.Geometry.VerticalRayShooting import segmentAboveOrOn  #39 (line in Coconut source)
from prelude.Data.Geometry.VerticalRayShooting import verticalRayShootingStructure  #39 (line in Coconut source)


_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #46 (line in Coconut source)
_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #46 (line in Coconut source)
_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #46 (line in Coconut source)
if TYPE_CHECKING:  #46 (line in Coconut source)
    class _coconut_data_fields_PointLocationDS(_coconut.typing.Tuple['PlanarSubdivision[_coconut_typevar_V_0, _coconut_typevar_E_0, _coconut_typevar_F_0]', 'VerticalRayShootingStructure', 'T.Mapping[T.Any, int]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_E_0, _coconut_typevar_F_0]):  #46 (line in Coconut source)
        __match_args__ = ('subdivision', 'structure', 'places')  #46 (line in Coconut source)
        def __new__(cls,  #46 (line in Coconut source)
            subdivision: 'PlanarSubdivision[_coconut_typevar_V_0, _coconut_typevar_E_0, _coconut_typevar_F_0]',  #47 (line in Coconut source)
            structure: 'VerticalRayShootingStructure',  #48 (line in Coconut source)
            places: 'T.Mapping[T.Any, int]'):  #49 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #46 (line in Coconut source)
        @_coconut.property  #46 (line in Coconut source)
        def subdivision(self) -> 'PlanarSubdivision[_coconut_typevar_V_0, _coconut_typevar_E_0, _coconut_typevar_F_0]':  #46 (line in Coconut source)
            raise _coconut.NotImplementedError()  #46 (line in Coconut source)
        @_coconut.property  #46 (line in Coconut source)
        def structure(self) -> 'VerticalRayShootingStructure':  #46 (line in Coconut source)
            raise _coconut.NotImplementedError()  #46 (line in Coconut source)
        @_coconut.property  #46 (line in Coconut source)
        def places(self) -> 'T.Mapping[T.Any, int]':  #46 (line in Coconut source)
            raise _coconut.NotImplementedError()  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    class _coconut_data_fields_PointLocationDS(_coconut.NamedTuple("PointLocationDS", [("subdivision", 'PlanarSubdivision[_coconut_typevar_V_0, _coconut_typevar_E_0, _coconut_typevar_F_0]'), ("structure", 'VerticalRayShootingStructure'), ("places", 'T.Mapping[T.Any, int]')]), _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_E_0, _coconut_typevar_F_0]):  #46 (line in Coconut source)
        __slots__ = ()  #46 (line in Coconut source)
class PointLocationDS(_coconut_data_fields_PointLocationDS[_coconut_typevar_V_0, _coconut_typevar_E_0, _coconut_typevar_F_0], _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_E_0, _coconut_typevar_F_0]):  #46 (line in Coconut source)
    """
    data PointLocationDS s v e f r
    """  #53 (line in Coconut source)


    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('subdivision', 'structure', 'places')  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        subdivision: PlanarSubdivision[_coconut_typevar_V_0, _coconut_typevar_E_0, _coconut_typevar_F_0]  #46 (line in Coconut source)
        structure: VerticalRayShootingStructure  #46 (line in Coconut source)
        places: T.Mapping[T.Any, int]  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (subdivision, structure, places,) = _coconut.data_field_getters(3)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('subdivision', 'structure', 'places'))  #46 (line in Coconut source)

_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #56 (line in Coconut source)
_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #56 (line in Coconut source)
_coconut_typevar_F_1 = _coconut.typing.TypeVar("_coconut_typevar_F_1", infer_variance=True)  #56 (line in Coconut source)

def pointLocationDS(  #56 (line in Coconut source)
    g: PlanarSubdivision[_coconut_typevar_V_1, _coconut_typevar_E_1, _coconut_typevar_F_1]  #57 (line in Coconut source)
    ) -> PointLocationDS[_coconut_typevar_V_1, _coconut_typevar_E_1, _coconut_typevar_F_1]:  #58 (line in Coconut source)
    """
    pointLocationDS :: (Ord r, Fractional r) => PlanarSubdivision s v e f r -> PointLocationDS s v e f r
    """  #61 (line in Coconut source)
    return PointLocationDS(  #62 (line in Coconut source)
        g,  #63 (line in Coconut source)
        verticalRayShootingStructure((Ext(s.core, d.arc) for d, s in edgeSegments(g))),  #64 (line in Coconut source)
        frozendict({p: i for i, p in enumerate(g.locations)}))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pointLocationDS)  #56 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def dartAbove(p: T.Any, ds: PointLocationDS[T.Any, T.Any, T.Any]) -> Maybe[Dart]:  #69 (line in Coconut source)
    """
    dartAbove :: (Ord r, Fractional r) => Point 2 r -> PointLocationDS s v e f r -> Maybe (Dart s)
    -- a dart strictly above a point, which has the face that's directly above the point to
    -- its right
    """  #74 (line in Coconut source)
    _coconut_where_g_0 = ds.subdivision  #76 (line in Coconut source)
    _coconut_where_leaving_0 = lambda at: [  #77 (line in Coconut source)
        Ext(_coconut_where_g_0.locations[headOf(d, _coconut_where_g_0).unVertexId], d)  #78 (line in Coconut source)
        for d in outgoingEdges(VertexId(ds.places[at]), _coconut_where_g_0)]  #79 (line in Coconut source)
    _coconut_where_d_0 = dartAboveIn(coreOf(p), ds.structure, _coconut_where_leaving_0)  #81 (line in Coconut source)


    if _coconut_where_d_0 is not None:  #75 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_d_0)  #75 (line in Coconut source)
    return nothing  #75 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dartAbove)  #69 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def dartAboveOrOn(p: T.Any, ds: PointLocationDS[T.Any, T.Any, T.Any]) -> Maybe[Dart]:  #84 (line in Coconut source)
    """
    dartAboveOrOn :: (Ord r, Fractional r) => Point 2 r -> PointLocationDS s v e f r -> Maybe (Dart s)
    -- a dart that the point is on, from left to right, or else one that's above it
    """  #88 (line in Coconut source)
    found: T.Any = segmentAboveOrOn(p, ds.structure)  #89 (line in Coconut source)
    if found != nothing and (isOn)(coreOf(p), (s := found.x.core)):  #92 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Dart(found.x.extra, 1 if coreOf(s.start) < coreOf(s.end) else -1))  #91 (line in Coconut source)
    return _coconut_tail_call_of(dartAbove)(p, ds)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dartAboveOrOn)  #84 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def faceIdContaining(p: T.Any, ds: PointLocationDS[T.Any, T.Any, T.Any]) -> FaceId:  #97 (line in Coconut source)
    """
    faceIdContaining :: (Ord r, Fractional r) => Point 2 r -> PointLocationDS s v e f r -> FaceId' s
    -- the face that a point is in, or, if it's on an edge, the one that's above it
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #102 (line in Coconut source)
        outerFaceId(ds.subdivision), lambda d: rightFace(d, ds.subdivision), dartAbove(p, ds))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(faceIdContaining)  #97 (line in Coconut source)


def faceIdsContaining(  #107 (line in Coconut source)
    p: T.Any,  #108 (line in Coconut source)
    ds: PointLocationDS[T.Any, T.Any, T.Any]  #109 (line in Coconut source)
    ) -> T.List[FaceId]:  #110 (line in Coconut source)
    """
    faceIdContaining' :: (Ord r, Fractional r) => Point 2 r -> PointLocationDS s v e f r -> OneOrTwo (FaceId' s)
    -- the face that a point is in, or all of those that it's between
    """  #114 (line in Coconut source)
    g = ds.subdivision  #115 (line in Coconut source)
    found: T.Any = dartAboveOrOn(p, ds)  #116 (line in Coconut source)
    return list(  #117 (line in Coconut source)
        dict.fromkeys(  #118 (line in Coconut source)
            [outerFaceId(g),]  #119 (line in Coconut source)
            if found == nothing  #120 (line in Coconut source)
            else [  #121 (line in Coconut source)
                rightFace(d, g) for d in outgoingEdges(VertexId(ds.places[coreOf(p)]), g)]  #122 (line in Coconut source)
            if coreOf(p) in ds.places  #124 (line in Coconut source)
            else [leftFace(found.x, g), rightFace(found.x, g)]  #125 (line in Coconut source)
            if (isOn)(coreOf(p), edgeSegment(found.x, g).core)  #126 (line in Coconut source)
            else [rightFace(found.x, g),]))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(faceIdsContaining)  #107 (line in Coconut source)


_coconut_typevar_F_2 = _coconut.typing.TypeVar("_coconut_typevar_F_2", infer_variance=True)  #132 (line in Coconut source)

def faceContaining(p: T.Any, ds: PointLocationDS[T.Any, T.Any, _coconut_typevar_F_2]) -> _coconut_typevar_F_2:  #132 (line in Coconut source)
    """
    faceContaining :: (Ord r, Fractional r) => Point 2 r -> PointLocationDS s v e f r -> f
    -- the data of the face that a point is in
    """  #136 (line in Coconut source)
    return ds.subdivision.faceData[faceIdContaining(p, ds).unFaceId]  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(faceContaining)  #132 (line in Coconut source)


class InPolygonDS(_coconut.NamedTuple("InPolygonDS", [("located", 'PointLocationDS[T.Any, (_coconut.typing.Tuple[()]), PointLocationResult]')])):  #140 (line in Coconut source)
    """
    newtype InPolygonDS v r
    -- a polygon's edges, as what tells fast whether points are inside of it
    """  #144 (line in Coconut source)


    __slots__ = ()  #140 (line in Coconut source)
    _coconut_is_data = True  #140 (line in Coconut source)
    __match_args__ = ('located',)  #140 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #140 (line in Coconut source)
    def __eq__(self, other):  #140 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #140 (line in Coconut source)
    def __hash__(self):  #140 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #140 (line in Coconut source)
    if not TYPE_CHECKING:  #140 (line in Coconut source)
        located: PointLocationDS[T.Any, (_coconut.typing.Tuple[()]), PointLocationResult]  #140 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #140 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #140 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #140 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #140 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #140 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (located,) = _coconut.data_field_getters(1)  #140 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #140 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('located',))  #140 (line in Coconut source)

def inPolygonDS(polygon: Polygon[T.Any]) -> InPolygonDS:  #147 (line in Coconut source)
    """
    inPolygonDS :: (Fractional r, Ord r) => SimplePolygon v r -> InPolygonDS v r
    """  #150 (line in Coconut source)
    return InPolygonDS(pointLocationDS(fromPolygon(polygon, Inside(), Outside())))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inPolygonDS)  #147 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def edgeOnOrAbove(p: T.Any, ds: InPolygonDS) -> Maybe[LineSegment]:  #154 (line in Coconut source)
    """
    edgeOnOrAbove :: (Ord r, Fractional r) => Point 2 r -> InPolygonDS v r -> Maybe (LineSegment 2 (SP Int v) r)
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(segmentAboveOrOn(p, ds.located.structure).__fmap__)(((lambda _coconut_obj: _coconut_obj.core) if TYPE_CHECKING else _coconut.operator.attrgetter("core")))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeOnOrAbove)  #154 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def pointInPolygon(p: T.Any, ds: InPolygonDS) -> PointLocationResult:  #161 (line in Coconut source)
    """
    pointInPolygon :: (Ord r, Fractional r) => Point 2 r -> InPolygonDS v r -> InOut
    """  #164 (line in Coconut source)
    edge: T.Any = edgeOnOrAbove(p, ds)  #165 (line in Coconut source)
    if edge != nothing and (isOn)(coreOf(p), edge.x):  #168 (line in Coconut source)
        return _coconut_tail_call_of(OnBoundary)()  #167 (line in Coconut source)
    return _coconut_tail_call_of(faceContaining)(p, ds.located)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pointInPolygon)  #161 (line in Coconut source)


__all__ = [  #173 (line in Coconut source)
    "dartAbove",  #174 (line in Coconut source)
    "dartAboveOrOn",  #175 (line in Coconut source)
    "edgeOnOrAbove",  #176 (line in Coconut source)
    "faceContaining",  #177 (line in Coconut source)
    "faceIdContaining",  #178 (line in Coconut source)
    "faceIdsContaining",  #179 (line in Coconut source)
    "InPolygonDS",  #180 (line in Coconut source)
    "inPolygonDS",  #181 (line in Coconut source)
    "pointInPolygon",  #182 (line in Coconut source)
    "PointLocationDS",  #183 (line in Coconut source)
    "pointLocationDS"]  #184 (line in Coconut source)
