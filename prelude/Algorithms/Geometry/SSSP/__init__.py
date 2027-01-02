#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x30bbda51

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Algorithms/Geometry/SSSP/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algorithms.Geometry.SSSP: the shortest paths inside of a polygon, from its first vertex to
all others.

    hook = fromPoints(
        [Point2(0, 0), Point2(5, 0), Point2(5, 5), Point2(4, 5), Point2(4, 1), Point2(0, 1)]
    )
    sssp(hook)
    # [0, 0, 4, 4, 0, 0]
    pathTo(3, sssp(hook))
    # [0, 4, 3]

Such a path goes through the triangles of the polygon between the two vertices. All of the
paths that go through an edge between two of them are in a funnel, whose sides are the
shortest paths to the edge's ends.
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)

from prelude.Algorithms.Geometry.PolygonTriangulation import triangulate  #20 (line in Coconut source)
from prelude.Data.Ext import coreOf  #21 (line in Coconut source)
from prelude.Data.Ext import Ext  #21 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import boundaryFrom  #22 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import Dart  #22 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import headOf  #22 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import outgoingEdges  #22 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import PlanarSubdivision  #22 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import rightFace  #22 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import tailOf  #22 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import twin  #22 (line in Coconut source)
from prelude.Data.Geometry.PlanarSubdivision import VertexId  #22 (line in Coconut source)
from prelude.Data.Geometry.Boundary import Inside  #33 (line in Coconut source)
from prelude.Data.Geometry.Point import turn  #34 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import Polygon  #35 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import SimplePolygon  #35 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import toPoints  #35 (line in Coconut source)


if TYPE_CHECKING:  #38 (line in Coconut source)
    SSSP = _coconut.TypeAliasType("SSSP", 'T.List[int]')  # type: _coconut.typing.TypeAlias  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    SSSP = _coconut_type_alias('SSSP', 'T.List[int]', _coconut.globals())  #38 (line in Coconut source)



class _Funnel(_coconut.NamedTuple("_Funnel", [("door", 'Dart'), ("left", 'T.Tuple[int, ...]'), ("right", 'T.Tuple[int, ...]')])):  #41 (line in Coconut source)
    """
    The shortest paths to the two ends of an edge from the last vertex that they have in
    common, where the edge is a dart that goes to the left end.
    """  #45 (line in Coconut source)


    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('door', 'left', 'right')  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        door: Dart  #41 (line in Coconut source)
        left: T.Tuple[int, ...]  #41 (line in Coconut source)
        right: T.Tuple[int, ...]  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (door, left, right,) = _coconut.data_field_getters(3)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('door', 'left', 'right'))  #41 (line in Coconut source)

def _along(  #48 (line in Coconut source)
    at: _coconut.typing.Callable[[int], T.Any],  #49 (line in Coconut source)
    side: T.Tuple[int, ...],  #50 (line in Coconut source)
    w: int,  #51 (line in Coconut source)
    sign: int  #52 (line in Coconut source)
    ) -> int:  #53 (line in Coconut source)
    """How many edges of a funnel's side the shortest path to w goes along."""  #54 (line in Coconut source)
    return len([  #55 (line in Coconut source)
            *takewhile(  #57 (line in Coconut source)
                lambda pair: turn(at(pair[0]), at(pair[1]), at(w)) * sign >= 0,  #58 (line in Coconut source)
                zip(side, side[1:])),])  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_along)  #48 (line in Coconut source)


def _through(  #65 (line in Coconut source)
    g: PlanarSubdivision[T.Any, T.Any, T.Any],  #66 (line in Coconut source)
    funnel: _Funnel) -> _coconut.typing.Optional[(_coconut.typing.Tuple[(_coconut.typing.Tuple[int, int]), T.List[_Funnel]])]:  #67 (line in Coconut source)
    """
    The vertex behind the funnel's edge, with the one before it on its path, and the funnels
    to the edges behind.
    """  #72 (line in Coconut source)
    door, left, right = funnel  #73 (line in Coconut source)
    if g.faceData[rightFace(door, g).unFaceId] != Inside():  #74 (line in Coconut source)
        return None  #75 (line in Coconut source)
    _, first, second = boundaryFrom(door, g)  #76 (line in Coconut source)
    w = headOf(first, g).unVertexId  #77 (line in Coconut source)
    at = lambda v: g.locations[v]  #78 (line in Coconut source)
    i, j = _along(at, left, w, 1), _along(at, right, w, -1)  #79 (line in Coconut source)
    doors = (twin(first), twin(second))  #80 (line in Coconut source)
    if i > 0:  #81 (line in Coconut source)
        return (  #82 (line in Coconut source)
            (w, left[i]), [  #83 (line in Coconut source)
                _Funnel(doors[0], left[i:], (left[i], w)),  #85 (line in Coconut source)
                _Funnel(doors[1], (*left[:i + 1], w), right)])  #86 (line in Coconut source)
    return (  #89 (line in Coconut source)
        (w, right[j]), [  #90 (line in Coconut source)
            _Funnel(doors[0], left, (*right[:j + 1], w)),  #92 (line in Coconut source)
            _Funnel(doors[1], (right[j], w), right[j:])])  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_through)  #65 (line in Coconut source)


if TYPE_CHECKING:  #98 (line in Coconut source)
    def _step(g: PlanarSubdivision[T.Any, T.Any, T.Any], funnels: T.List[_Funnel]) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.List[(_coconut.typing.Tuple[int, int])], T.List[_Funnel]])]:  #98 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((funnels,)))  #103 (line in Coconut source)
        if _coconut.isinstance(funnels, _coconut.abc.Sequence) and _coconut.len(funnels) == 0:  #103 (line in Coconut source)
            return None  #103 (line in Coconut source)
        found = [f for f in map(_coconut_partial(_through, g), funnels) if f is not None]  #105 (line in Coconut source)
        return ([pair for pair, _ in found], [f for _, more in found for f in more])  #106 (line in Coconut source)


else:  #98 (line in Coconut source)
    @_coconut_match_params('0 g, funnels', {"g": 'PlanarSubdivision[T.Any, T.Any, T.Any]', "funnels": 'T.List[_Funnel]', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[T.List[(_coconut.typing.Tuple[int, int])], T.List[_Funnel]])]'})  #98 (line in Coconut source)
    def _step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #98 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
        if not _coconut_match_check_0:  #103 (line in Coconut source)
            if _coconut_match_args_len == 2:  #103 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #103 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 0):  #103 (line in Coconut source)
                    if not _coconut_match_kwargs:  #103 (line in Coconut source)
                        _coconut_match_check_0 = True  #103 (line in Coconut source)
            if _coconut_match_check_0:  #103 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #103 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #103 (line in Coconut source)

                return None  #103 (line in Coconut source)

        if not _coconut_match_check_0:  #104 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("funnels" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("g")  #104 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("funnels")  #104 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_1  #104 (line in Coconut source)
                _coconut_match_set_name_funnels = _coconut_match_temp_2  #104 (line in Coconut source)
                if not _coconut_match_kwargs:  #104 (line in Coconut source)
                    _coconut_match_check_0 = True  #104 (line in Coconut source)
            if _coconut_match_check_0:  #104 (line in Coconut source)
                g = _coconut_match_set_name_g  #104 (line in Coconut source)
                funnels = _coconut_match_set_name_funnels  #104 (line in Coconut source)

                found = [f for f in map(_coconut_partial(_through, g), funnels) if f is not None]  #105 (line in Coconut source)
                return ([pair for pair, _ in found], [f for _, more in found for f in more])  #106 (line in Coconut source)



        if _coconut_match_check_0 is False:  #98 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _step', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)




def ssspIn(g: PlanarSubdivision[int, T.Any, T.Any]) -> SSSP:  #109 (line in Coconut source)
    """
    sssp :: (Ord r, Fractional r) => PlaneGraph s Int PolygonEdgeType PolygonFaceData r -> SSSP
    -- the shortest paths in a triangulated polygon, whose vertices' data is their numbers
    """  #113 (line in Coconut source)
    start = g.vertexData.index(0)  #114 (line in Coconut source)
    # The triangles at the first vertex, each with the edge that's not at it.
    funnels = [  #116 (line in Coconut source)
        _Funnel(  #117 (line in Coconut source)
            twin(door),  #118 (line in Coconut source)
            (start, tailOf(door, g).unVertexId),  #119 (line in Coconut source)
            (start, headOf(door, g).unVertexId))  #120 (line in Coconut source)
        for d in outgoingEdges(VertexId(start), g)  #122 (line in Coconut source)
        if g.faceData[rightFace(d, g).unFaceId] == Inside()  #123 (line in Coconut source)
        for door in [boundaryFrom(d, g)[1],]]  #124 (line in Coconut source)
    near = [(v, start) for f in funnels for v in (f.left[-1], f.right[-1])]  #126 (line in Coconut source)
    found = frozendict({  #127 (line in Coconut source)
            g.vertexData[v]: g.vertexData[parent]  #129 (line in Coconut source)
            for v, parent in _coconut.itertools.chain.from_iterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: near), lambda: flatten(unfold(_coconut_partial(_step, g), funnels))))})  #130 (line in Coconut source)
    return [found.get(i, 0) for i in range(len(g.vertexData))]  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ssspIn)  #109 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def sssp(polygon: Polygon[T.Any]) -> SSSP:  #136 (line in Coconut source)
    """
    sssp :: (Ord r, Fractional r) => SimplePolygon p r -> SSSP
    -- for each vertex, the number of the one before it on the shortest path from the first
    -- one, whose own is 0
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(ssspIn)(  #142 (line in Coconut source)
        triangulate(  #143 (line in Coconut source)
            SimplePolygon([Ext(coreOf(p), i) for i, p in enumerate(toPoints(polygon))])))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sssp)  #136 (line in Coconut source)


def pathTo(i: int, found: SSSP) -> T.List[int]:  #149 (line in Coconut source)
    """
    The numbers of the vertices on the shortest path from the first one to another one.
    """  #152 (line in Coconut source)
    return [*takewhile((_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ())), iterate(_coconut_partial(_coconut.operator.getitem, found), i)), 0][::-1]  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathTo)  #149 (line in Coconut source)


__all__ = [  #156 (line in Coconut source)
    "pathTo",  #157 (line in Coconut source)
    "SSSP",  #158 (line in Coconut source)
    "sssp",  #159 (line in Coconut source)
    "ssspIn"]  #160 (line in Coconut source)
