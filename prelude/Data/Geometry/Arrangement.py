#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd010b76b

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Geometry/Arrangement.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Geometry.Arrangement: what lines divide the plane into.

    lines = [horizontalLine(0), verticalLine(0), lineThrough(Point2(0, 1), Point2(1, 0))]
    found = constructArrangement(lines)
    numFaces(found.subdivision) - 1
    # 7
    len(traverseLine(lines[0], found))
    # 3

It's a planar subdivision, in a rectangle around every point where two lines meet.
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.Data.Ext import coreOf  #17 (line in Coconut source)
from prelude.Data.Ext import Ext  #17 (line in Coconut source)
from prelude.Data.Geometry.Box import Box  #18 (line in Coconut source)
from prelude.Data.Geometry.Box import boundingBoxList  #18 (line in Coconut source)
from prelude.Data.Geometry.Box import centerPoint  #18 (line in Coconut source)
from prelude.Data.Geometry.Box import grow  #18 (line in Coconut source)
from prelude.Data.Geometry.Box import inBox  #18 (line in Coconut source)
from prelude.Data.Geometry.Box import sides_  #18 (line in Coconut source)
from prelude.Data.Geometry.Internal import dotted  #26 (line in Coconut source)
from prelude.Data.Geometry.Internal import isOn  #26 (line in Coconut source)
from prelude.Data.Geometry.Internal import Line  #26 (line in Coconut source)
from prelude.Data.Geometry.LineSegment import ClosedLineSegment  #27 (line in Coconut source)
from prelude.Data.Geometry.LineSegment import LineSegment  #27 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import Dart  #28 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import edgeSegment  #28 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import edgeSegments  #28 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import fromSegments  #28 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import headOf  #28 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import outgoingEdges  #28 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import PlanarSubdivision  #28 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import twin  #28 (line in Coconut source)
from prelude.Data.Geometry.Point import Point  #38 (line in Coconut source)
from prelude.Data.Geometry.Point import Point2  #38 (line in Coconut source)
from prelude.Data.Geometry.Point import sortAround  #38 (line in Coconut source)
from prelude.Data.Geometry.Point import turn  #38 (line in Coconut source)
from prelude.Data.Intersection import intersect  #39 (line in Coconut source)
from prelude.Data.Maybe import listToMaybe  #40 (line in Coconut source)


_coconut_typevar_L_0 = _coconut.typing.TypeVar("_coconut_typevar_L_0", infer_variance=True)  #43 (line in Coconut source)
if TYPE_CHECKING:  #43 (line in Coconut source)
    class _coconut_data_fields_Arrangement(_coconut.typing.Tuple['T.Tuple[_coconut_typevar_L_0, ...]', 'PlanarSubdivision[(_coconut.typing.Tuple[()]), Maybe[_coconut_typevar_L_0], (_coconut.typing.Tuple[()])]', 'Box', 'T.Tuple[(_coconut.typing.Tuple[T.Any, _coconut_typevar_L_0]), ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_L_0]):  #43 (line in Coconut source)
        __match_args__ = ('inputLines', 'subdivision', 'boundedArea', 'unboundedIntersections')  #43 (line in Coconut source)
        def __new__(cls,  #43 (line in Coconut source)
            inputLines: 'T.Tuple[_coconut_typevar_L_0, ...]',  #44 (line in Coconut source)
            subdivision: 'PlanarSubdivision[(_coconut.typing.Tuple[()]), Maybe[_coconut_typevar_L_0], (_coconut.typing.Tuple[()])]',  #45 (line in Coconut source)
            boundedArea: 'Box',  #46 (line in Coconut source)
            unboundedIntersections: 'T.Tuple[(_coconut.typing.Tuple[T.Any, _coconut_typevar_L_0]), ...]'):  #47 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def inputLines(self) -> 'T.Tuple[_coconut_typevar_L_0, ...]':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def subdivision(self) -> 'PlanarSubdivision[(_coconut.typing.Tuple[()]), Maybe[_coconut_typevar_L_0], (_coconut.typing.Tuple[()])]':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def boundedArea(self) -> 'Box':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def unboundedIntersections(self) -> 'T.Tuple[(_coconut.typing.Tuple[T.Any, _coconut_typevar_L_0]), ...]':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    class _coconut_data_fields_Arrangement(_coconut.NamedTuple("Arrangement", [("inputLines", 'T.Tuple[_coconut_typevar_L_0, ...]'), ("subdivision", 'PlanarSubdivision[(_coconut.typing.Tuple[()]), Maybe[_coconut_typevar_L_0], (_coconut.typing.Tuple[()])]'), ("boundedArea", 'Box'), ("unboundedIntersections", 'T.Tuple[(_coconut.typing.Tuple[T.Any, _coconut_typevar_L_0]), ...]')]), _coconut.typing.Generic[_coconut_typevar_L_0]):  #43 (line in Coconut source)
        __slots__ = ()  #43 (line in Coconut source)
class Arrangement(_coconut_data_fields_Arrangement[_coconut_typevar_L_0], _coconut.typing.Generic[_coconut_typevar_L_0]):  #43 (line in Coconut source)
    """
    data Arrangement s l v e f r
    -- lines, and the rectangle that's divided by them. An edge's data is the line that it's
    -- on, if it isn't on the rectangle. The last field is where the lines leave it, in
    -- counterclockwise order
    """  #54 (line in Coconut source)


    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('inputLines', 'subdivision', 'boundedArea', 'unboundedIntersections')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        inputLines: T.Tuple[_coconut_typevar_L_0, ...]  #43 (line in Coconut source)
        subdivision: PlanarSubdivision[(_coconut.typing.Tuple[()]), Maybe[_coconut_typevar_L_0], (_coconut.typing.Tuple[()])]  #43 (line in Coconut source)
        boundedArea: Box  #43 (line in Coconut source)
        unboundedIntersections: T.Tuple[(_coconut.typing.Tuple[T.Any, _coconut_typevar_L_0]), ...]  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inputLines, subdivision, boundedArea, unboundedIntersections,) = _coconut.data_field_getters(4)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inputLines', 'subdivision', 'boundedArea', 'unboundedIntersections'))  #43 (line in Coconut source)

def _consecutive(points: _coconut.typing.Iterable[T.Any]) -> T.List[LineSegment]:  #57 (line in Coconut source)
    along = sorted(set(points))  #58 (line in Coconut source)
    return [ClosedLineSegment(p, q) for p, q in zip(along, along[1:])]  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_consecutive)  #57 (line in Coconut source)


def _meetings(lines: _coconut.typing.Sequence[T.Any]) -> T.List[T.Any]:  #62 (line in Coconut source)
    return [p  #63 (line in Coconut source)
        for i, l in enumerate(lines)  #64 (line in Coconut source)
        for m in lines[i + 1:]  #65 (line in Coconut source)
        for p in [(intersect)(coreOf(l), coreOf(m)),] if  #66 (line in Coconut source)
        (isinstance)(p, Point)]  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_meetings)  #62 (line in Coconut source)


_coconut_typevar_L_1 = _coconut.typing.TypeVar("_coconut_typevar_L_1", infer_variance=True)  #71 (line in Coconut source)

@_coconut_tco  #75 (line in Coconut source)
def constructArrangement(lines: _coconut.typing.Iterable[_coconut_typevar_L_1]) -> Arrangement[_coconut_typevar_L_1]:  #71 (line in Coconut source)
    """
    constructArrangement :: (Ord r, Fractional r) => [Line 2 r :+ l] -> Arrangement s l () (Maybe l) () r
    -- in O(n² log n) time, where the lines all have to be different
    """  #75 (line in Coconut source)
    given = tuple(lines)  #76 (line in Coconut source)
    inside = [*_meetings(given), *(coreOf(l).anchorPoint for l in given)]  #77 (line in Coconut source)
    return _coconut_tail_call_of(constructArrangementInBox)(  #78 (line in Coconut source)
        grow(1, boundingBoxList(inside or [Point2(0, 0),])), given)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constructArrangement)  #71 (line in Coconut source)


_coconut_typevar_L_2 = _coconut.typing.TypeVar("_coconut_typevar_L_2", infer_variance=True)  #83 (line in Coconut source)

def constructArrangementInBox(box: Box, lines: _coconut.typing.Iterable[_coconut_typevar_L_2]) -> Arrangement[_coconut_typevar_L_2]:  #83 (line in Coconut source)
    """
    constructArrangementInBox :: (Ord r, Fractional r) => Rectangle () r -> [Line 2 r :+ l] -> Arrangement s l () (Maybe l) () r
    -- only what's inside of a rectangle
    """  #87 (line in Coconut source)
    given = tuple(lines)  #88 (line in Coconut source)
    parts = [  #89 (line in Coconut source)
        (l, part)  #90 (line in Coconut source)
        for l in given  #91 (line in Coconut source)
        for part in [(intersect)(coreOf(l), box),] if  #92 (line in Coconut source)
        (isinstance)(part, LineSegment)]  #93 (line in Coconut source)
    hits = [(p, l) for l, part in parts for p in (part.start, part.end)]  #95 (line in Coconut source)
    alongLines = [  #96 (line in Coconut source)
        Ext(s, Just(l))  #97 (line in Coconut source)
        for l, part in parts  #98 (line in Coconut source)
        for s in _consecutive([  #99 (line in Coconut source)
                part.start,  #101 (line in Coconut source)
                part.end, *(  #102 (line in Coconut source)
                    p  #104 (line in Coconut source)
                    for m, _ in parts  #105 (line in Coconut source)
                    if m is not l  #106 (line in Coconut source)
                    for p in [(intersect)(coreOf(l), coreOf(m)),] if  #107 (line in Coconut source)
                    (isinstance)(p, Point) and inBox(p, box))])]  #108 (line in Coconut source)
    alongSides = [  #113 (line in Coconut source)
        Ext(s, nothing)  #114 (line in Coconut source)
        for side in sides_(box)  #115 (line in Coconut source)
        for s in _consecutive(  #116 (line in Coconut source)
            [side.start, side.end, *(p for p, _ in hits if (isOn)(p, side))])]  #117 (line in Coconut source)
    # A line can go along a side.
    edges = {(s.core.start, s.core.end): s for s in [*alongSides, *alongLines]}  #121 (line in Coconut source)
    found = fromSegments(edges.values())  #122 (line in Coconut source)
    return Arrangement(  #123 (line in Coconut source)
        given,  #124 (line in Coconut source)
        found._replace(vertexData=((),) * len(found.locations)),  #125 (line in Coconut source)
        box,  #126 (line in Coconut source)
        tuple(  #127 (line in Coconut source)
            ((e.core, e.extra)  #128 (line in Coconut source)
            for e in sortAround(centerPoint(box), [Ext(p, l) for p, l in hits]))))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constructArrangementInBox)  #83 (line in Coconut source)


def traverseLine(line: Line[T.Any], arrangement: Arrangement[T.Any]) -> T.List[Dart]:  #134 (line in Coconut source)
    """
    traverseLine :: (Ord r, Fractional r) => Line 2 r -> Arrangement s l v (Maybe e) f r -> [Dart s]
    -- the edges on one of the lines, in its direction
    """  #138 (line in Coconut source)
    g = arrangement.subdivision  #139 (line in Coconut source)
    along = lambda p: dotted(line.direction, coreOf(p) - line.anchorPoint)  #140 (line in Coconut source)
    found = [  #141 (line in Coconut source)
        (along(s.core.start), d if along(s.core.start) < along(s.core.end) else twin(d))  #142 (line in Coconut source)
        for d, s in edgeSegments(g)  #143 (line in Coconut source)
        if (isinstance)(s.extra, Just) and coreOf(s.extra.x) == line]  #144 (line in Coconut source)
    return [d for _, d in sorted(found, key=_coconut.operator.itemgetter((0)))]  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseLine)  #134 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def follow(arrangement: Arrangement[T.Any], d: Dart) -> Maybe[Dart]:  #149 (line in Coconut source)
    """
    follow :: (Ord r, Num r) => Arrangement s l v e f r -> Dart s -> Maybe (Dart s)
    -- the next edge on the same line, if that goes on inside of the rectangle
    """  #153 (line in Coconut source)
    g = arrangement.subdivision  #154 (line in Coconut source)
    s = edgeSegment(d, g).core  #155 (line in Coconut source)
    start, end = coreOf(s.start), coreOf(s.end)  #156 (line in Coconut source)
    return _coconut_tail_call_of(listToMaybe)([  #157 (line in Coconut source)
            e  #159 (line in Coconut source)
            for e in outgoingEdges(headOf(d, g), g)  #160 (line in Coconut source)
            for q in [coreOf(edgeSegment(e, g).core.end),]  #161 (line in Coconut source)
            if turn(start, end, q) == 0 and dotted(end - start, q - end) > 0])  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(follow)  #149 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def findStart(line: Line[T.Any], arrangement: Arrangement[T.Any]) -> Maybe[Dart]:  #167 (line in Coconut source)
    """
    findStart :: (Ord r, Fractional r) => Line 2 r -> Arrangement s l v (Maybe e) f r -> Maybe (Dart s)
    -- the first edge of one of the lines
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(listToMaybe)(traverseLine(line, arrangement))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findStart)  #167 (line in Coconut source)


__all__ = [  #175 (line in Coconut source)
    "Arrangement",  #176 (line in Coconut source)
    "constructArrangement",  #177 (line in Coconut source)
    "constructArrangementInBox",  #178 (line in Coconut source)
    "findStart",  #179 (line in Coconut source)
    "follow",  #180 (line in Coconut source)
    "traverseLine"]  #181 (line in Coconut source)
