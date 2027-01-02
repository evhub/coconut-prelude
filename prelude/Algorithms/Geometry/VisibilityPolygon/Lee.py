#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x97508414

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Algorithms/Geometry/VisibilityPolygon/Lee.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algorithms.Geometry.VisibilityPolygon.Lee: what can be seen from a point in a polygon, by
turning a ray around the point, and keeping track of the edges that it goes through, in
order of how far away they are.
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
from itertools import groupby  #8 (line in Coconut source)

from prelude.Algorithms.Geometry.PolygonTriangulation.MakeMonotone import insideToLeft  #10 (line in Coconut source)
from prelude.Data.Ext import coreOf  #11 (line in Coconut source)
from prelude.Data.Geometry.Internal import dotted  #12 (line in Coconut source)
from prelude.Data.Geometry.Internal import firstWhere  #12 (line in Coconut source)
from prelude.Data.Geometry.Point import sortAroundWith  #13 (line in Coconut source)
from prelude.Data.Geometry.Point import turn  #13 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import Polygon  #14 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import polygonVertices  #14 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import SimplePolygon  #14 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import toPoints  #14 (line in Coconut source)
from prelude.Data.Geometry.Vector import quotient  #20 (line in Coconut source)
from prelude.Data.Geometry.Vector import Vector2  #20 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #23 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    StarShapedPolygon = _coconut.TypeAliasType("StarShapedPolygon", 'Polygon[_coconut_typevar_P_0]', type_params=(_coconut_typevar_P_0,))  # type: _coconut.typing.TypeAlias  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    StarShapedPolygon = _coconut_type_alias('StarShapedPolygon', 'Polygon[_coconut_typevar_P_0]', _coconut.globals(), None, None, (_coconut_typevar_P_0,))  #23 (line in Coconut source)


# The ends of an edge, which has the inside of the polygon to its left.
if TYPE_CHECKING:  #26 (line in Coconut source)
    _Edge = _coconut.TypeAliasType("_Edge", '(_coconut.typing.Tuple[T.Any, T.Any])')  # type: _coconut.typing.TypeAlias  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    _Edge = _coconut_type_alias('_Edge', '(_coconut.typing.Tuple[T.Any, T.Any])', _coconut.globals())  #26 (line in Coconut source)



@_coconut_tco  #29 (line in Coconut source)
def _far(q: T.Any, direction: T.Any, edge: _Edge) -> T.Any:  #29 (line in Coconut source)
    """How far it is from q to an edge, in a direction."""  #30 (line in Coconut source)
    a, b = edge  #31 (line in Coconut source)
    along, apart = b - a, a - q  #32 (line in Coconut source)
    return _coconut_tail_call_of(quotient)(  #33 (line in Coconut source)
        apart.x * along.y - apart.y * along.x,  #34 (line in Coconut source)
        direction.x * along.y - direction.y * along.x)  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_far)  #29 (line in Coconut source)


class _Turn(_coconut.NamedTuple("_Turn", [("status", 'T.Tuple[_Edge, ...]'), ("front", '_coconut.typing.Optional[_Edge]')])):  #39 (line in Coconut source)
    """
    The edges that the ray goes through, and the one that's seen, if the ray is inside.
    """  #42 (line in Coconut source)


    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('status', 'front')  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        status: T.Tuple[_Edge, ...]  #39 (line in Coconut source)
        front: _coconut.typing.Optional[_Edge]  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (status, front,) = _coconut.data_field_getters(2)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('status', 'front'))  #39 (line in Coconut source)

def _directions(q: T.Any, points: T.List[T.Any]) -> T.List[T.List[T.Any]]:  #45 (line in Coconut source)
    """The points around q, where those that are in the same direction are together."""  #46 (line in Coconut source)
    around = sortAroundWith(Vector2(1, 0), q, [p for p in points if p != q])  #47 (line in Coconut source)
    same = [  #48 (line in Coconut source)
        turn(q, a, b) == 0 and dotted(a - q, b - q) > 0  #49 (line in Coconut source)
        for a, b in zip(around, around[1:])]  #50 (line in Coconut source)
    numbers = scan(lambda n, joined: n if joined else n + 1, same, 0)  #52 (line in Coconut source)
    return [[p for _, p in group] for _, group in groupby(zip(numbers, around), _coconut.operator.itemgetter((0)))]  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_directions)  #45 (line in Coconut source)


def _turned(  #56 (line in Coconut source)
    q: T.Any,  #57 (line in Coconut source)
    starting: T.Mapping[int, T.List[_Edge]],  #58 (line in Coconut source)
    ending: T.Mapping[int, T.List[_Edge]],  #59 (line in Coconut source)
    state: _Turn,  #60 (line in Coconut source)
    gap: (_coconut.typing.Tuple[int, T.Any, T.Any])  #61 (line in Coconut source)
    ) -> _Turn:  #62 (line in Coconut source)
    """Goes on to what's between two directions that are next to each other."""  #63 (line in Coconut source)
    k, a, b = gap  #64 (line in Coconut source)
    if turn(q, a, b) <= 0:  #65 (line in Coconut source)
        # Only on the polygon's boundary, on its outside.
        return _Turn((), None)  #67 (line in Coconut source)
    far = _coconut_partial(_far, q, (a - q) + (b - q))  #68 (line in Coconut source)
    gone = ending.get(k, [])  #69 (line in Coconut source)
    status = reduce(  #70 (line in Coconut source)
        lambda edges, edge: (  #71 (line in Coconut source)
            *edges[:(i := firstWhere(lambda e: far(e) >= far(edge), edges))],  #72 (line in Coconut source)
            edge,  #73 (line in Coconut source)
            *edges[i:]),  #74 (line in Coconut source)
        starting.get(k, []),  #76 (line in Coconut source)
        tuple((e for e in state.status if e not in gone)))  #77 (line in Coconut source)
    seen = status and turn(status[0][0], status[0][1], q) > 0  #79 (line in Coconut source)
    return _Turn(status, status[0] if seen else None)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_turned)  #56 (line in Coconut source)


def _cleaned(points: T.List[T.Any]) -> T.List[T.Any]:  #83 (line in Coconut source)
    """A closed path without its points that change nothing."""  #84 (line in Coconut source)
    apart = [p for p, before in zip(points, [*points[-1:], *points]) if p != before]  #85 (line in Coconut source)
    return [  #86 (line in Coconut source)
        p  #87 (line in Coconut source)
        for before, p, after in zip(  #88 (line in Coconut source)
            [*apart[-1:], *apart], apart, [*apart[1:], *apart[:1]])  #89 (line in Coconut source)
        if turn(before, p, after) != 0]  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cleaned)  #83 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def visibilityPolygon(q: T.Any, polygon: Polygon[T.Any]) -> StarShapedPolygon[T.Any]:  #95 (line in Coconut source)
    """
    visibilityPolygon :: (Ord r, Fractional r) => Point 2 r -> Polygon t p r -> StarShapedPolygon (Definer p () r) r
    -- everything that can be seen from a point in a polygon, or on its boundary, without
    -- lines that one can only look along
    """  #100 (line in Coconut source)
    center = coreOf(q)  #101 (line in Coconut source)
    edges: T.List[_Edge] = [  #102 (line in Coconut source)
        (coreOf(s.start), coreOf(s.end)) for s in insideToLeft(polygon).edges()]  #103 (line in Coconut source)
    groups = _directions(center, [a for a, _ in edges])  #105 (line in Coconut source)
    n = len(groups)  #106 (line in Coconut source)
    firsts = [ps[0] for ps in groups]  #107 (line in Coconut source)
    places = {p: k for k, ps in enumerate(groups) for p in ps}  #108 (line in Coconut source)
    # Each edge with the directions where it starts and ends, counterclockwise.
    spans = [  #110 (line in Coconut source)
        (edge, places[a], places[b])  #111 (line in Coconut source)
        for edge in edges  #112 (line in Coconut source)
        for a, b in [edge if turn(center, *edge) > 0 else edge[::-1],]  #113 (line in Coconut source)
        if turn(center, a, b) != 0]  #114 (line in Coconut source)
    gaps = [(k, firsts[k], firsts[(k + 1) % n]) for k in range(n)]  #116 (line in Coconut source)
    # It goes around twice, since some edges are already there when it starts.
    states = scan(  #118 (line in Coconut source)
        _coconut_partial(_turned, center, collectby(_coconut.operator.itemgetter((1)), spans, _coconut.operator.itemgetter((0))), collectby(_coconut.operator.itemgetter((2)), spans, _coconut.operator.itemgetter((0)))),  #119 (line in Coconut source)
        [*gaps, *gaps],  #120 (line in Coconut source)
        _Turn((), None))  #121 (line in Coconut source)
    hit = lambda p, edge: center + (p - center) * _far(center, p - center, edge)  #123 (line in Coconut source)
    path = [  #124 (line in Coconut source)
        p  #125 (line in Coconut source)
        for (_, a, b), state in zip(gaps, list(states)[n + 1:])  #126 (line in Coconut source)
        for p in (  #127 (line in Coconut source)
            [center,]  #128 (line in Coconut source)
            if state.front is None  #129 (line in Coconut source)
            else [hit(a, state.front), hit(b, state.front)])]  #130 (line in Coconut source)
    given = {coreOf(p): p for p in polygonVertices(polygon)}  #133 (line in Coconut source)
    return _coconut_tail_call_of(SimplePolygon)([given.get(p, p) for p in _cleaned(path)])  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(visibilityPolygon)  #95 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def visibilityPolygonFromVertex(  #137 (line in Coconut source)
    polygon: Polygon[T.Any],  #138 (line in Coconut source)
    i: int  #139 (line in Coconut source)
    ) -> StarShapedPolygon[T.Any]:  #140 (line in Coconut source)
    """
    visibilityPolygonFromVertex :: (Ord r, Fractional r) => Polygon t p r -> Int -> VisibilityPolygon p () r
    -- what can be seen from a vertex of a polygon
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(visibilityPolygon)(toPoints(polygon)[i], polygon)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(visibilityPolygonFromVertex)  #137 (line in Coconut source)


__all__ = [  #148 (line in Coconut source)
    "StarShapedPolygon",  #149 (line in Coconut source)
    "visibilityPolygon",  #150 (line in Coconut source)
    "visibilityPolygonFromVertex"]  #151 (line in Coconut source)
