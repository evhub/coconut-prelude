#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa06e88bc

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Data/PlanarGraph.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.PlanarGraph: graphs in a plane, as the order of the edges around each vertex, as in
hgeometry-combinatorial.

    g = fromAdjacencyLists([[1, 2], [2, 0], [0, 1]])
    numVertices(g), numEdges(g), numFaces(g)
    # (3, 3, 2)
    neighboursOf(VertexId(0), g)
    # [VertexId(1), VertexId(2)]
    boundaryVertices(leftFace(Dart(0), g), g)
    # [VertexId(0), VertexId(2), VertexId(1)]

Every edge is two darts, Dart(0) and its twin, Dart(0, -1), one for each direction. The
edges around a vertex are in counterclockwise order, and so the darts around a face, which
is to the right of each of them, go around it clockwise.

These functions take the planar subdivisions of prelude.Data.Geometry.PlanarSubdivision
too, whose vertices have places. Haskell's vertices', darts', edges', and faces', which
only list what there is, are vertexIds, dartIds, edgeIds, and faceIds.
"""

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



if TYPE_CHECKING:  #22 (line in Coconut source)
    import typing as T  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    try:  #22 (line in Coconut source)
        T = _coconut.typing  #22 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #22 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #22 (line in Coconut source)

from prelude.base.deriving import deriving  #24 (line in Coconut source)
from prelude.base.deriving import Ord  #24 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #25 (line in Coconut source)


@deriving(Ord)  #28 (line in Coconut source)
class VertexId(_coconut.NamedTuple("VertexId", [("unVertexId", 'int')])):  #29 (line in Coconut source)
    """
    newtype VertexId s w = VertexId Int
    """  #32 (line in Coconut source)


    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('unVertexId',)  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        unVertexId: int  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unVertexId,) = _coconut.data_field_getters(1)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unVertexId',))  #29 (line in Coconut source)

@deriving(Ord)  #35 (line in Coconut source)
class FaceId(_coconut.NamedTuple("FaceId", [("unFaceId", 'int')])):  #36 (line in Coconut source)
    """
    newtype FaceId s w = FaceId (VertexId s (DualOf w))
    """  #39 (line in Coconut source)


    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('unFaceId',)  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        unFaceId: int  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unFaceId,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unFaceId',))  #36 (line in Coconut source)

@deriving(Ord)  #42 (line in Coconut source)
class Dart(_coconut.NamedTuple("Dart", [("arc", 'int'), ("direction", 'int')])):  #43 (line in Coconut source)
    """
    data Dart s = Dart (Arc s) Direction
    -- an edge in one of its directions, 1 for Haskell's Positive, and -1 for Negative
    """  #47 (line in Coconut source)

    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('arc', 'direction')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        arc: int  #43 (line in Coconut source)
        direction: int  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (arc, direction,) = _coconut.data_field_getters(2)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    def __new__(cls, arc: int, direction: int=1):  #43 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (arc, direction))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #43 (line in Coconut source)
        _field_defaults = {"direction": __new__.__defaults__[0]}  #43 (line in Coconut source)

    def __repr__(self) -> str:  #49 (line in Coconut source)
        return (f"Dart({self.arc})" if self.direction == 1 else f"Dart({self.arc}, -1)")  #50 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('arc', 'direction'))  #49 (line in Coconut source)

@_coconut_tco  #54 (line in Coconut source)
def twin(d: Dart) -> Dart:  #54 (line in Coconut source)
    """
    twin :: Dart s -> Dart s
    -- the other direction of an edge
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(Dart)(d.arc, -d.direction)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(twin)  #54 (line in Coconut source)


def isPositive(d: Dart) -> bool:  #62 (line in Coconut source)
    """
    isPositive :: Dart s -> Bool
    """  #65 (line in Coconut source)
    return d.direction == 1  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPositive)  #62 (line in Coconut source)


if TYPE_CHECKING:  #69 (line in Coconut source)
    Cycle = _coconut.TypeAliasType("Cycle", 'T.Tuple[Dart, ...]')  # type: _coconut.typing.TypeAlias  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    Cycle = _coconut_type_alias('Cycle', 'T.Tuple[Dart, ...]', _coconut.globals())  #69 (line in Coconut source)



class Embedding(_coconut.NamedTuple("Embedding", [("around", 'T.Tuple[Cycle, ...]'), ("faceCycles", 'T.Tuple[T.Tuple[Cycle, ...], ...]'), ("places", 'T.Mapping[Dart, (_coconut.typing.Tuple[int, int])]'), ("sides", 'T.Mapping[Dart, (_coconut.typing.Tuple[int, int, int])]')])):  #72 (line in Coconut source)
    """
    How the edges of a graph go around its vertices and its faces: the darts that leave each
    vertex, and the cycles of darts that have each face to their right, where the first
    one is around it, and the others are around its holes; and where each dart is in those.
    """  #82 (line in Coconut source)


    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ('around', 'faceCycles', 'places', 'sides')  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        around: T.Tuple[Cycle, ...]  #72 (line in Coconut source)
        faceCycles: T.Tuple[T.Tuple[Cycle, ...], ...]  #72 (line in Coconut source)
        places: T.Mapping[Dart, (_coconut.typing.Tuple[int, int])]  #72 (line in Coconut source)
        sides: T.Mapping[Dart, (_coconut.typing.Tuple[int, int, int])]  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (around, faceCycles, places, sides,) = _coconut.data_field_getters(4)  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('around', 'faceCycles', 'places', 'sides'))  #72 (line in Coconut source)

def embedding(  #85 (line in Coconut source)
    around: T.Tuple[Cycle, ...],  #86 (line in Coconut source)
    faceCycles: T.Tuple[T.Tuple[Cycle, ...], ...]  #87 (line in Coconut source)
    ) -> Embedding:  #88 (line in Coconut source)
    """
    An embedding from the darts around each vertex, and those around each face.
    """  #91 (line in Coconut source)
    return Embedding(  #92 (line in Coconut source)
        around,  #93 (line in Coconut source)
        faceCycles,  #94 (line in Coconut source)
        frozendict({d: (v, i) for v, ds in enumerate(around) for i, d in enumerate(ds)}),  #95 (line in Coconut source)
        frozendict({  #96 (line in Coconut source)
                d: (f, c, i)  #98 (line in Coconut source)
                for f, cycles in enumerate(faceCycles)  #99 (line in Coconut source)
                for c, ds in enumerate(cycles)  #100 (line in Coconut source)
                for i, d in enumerate(ds)}))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(embedding)  #85 (line in Coconut source)


def orbits(around: T.Tuple[Cycle, ...]) -> T.List[Cycle]:  #107 (line in Coconut source)
    """
    The cycles of darts that have the same face to their right, from the darts around each
    vertex.
    """  #111 (line in Coconut source)
    after = {  #112 (line in Coconut source)
        twin(d): e for ds in around for d, e in zip(ds, (*ds[1:], *ds[:1]))}  #113 (line in Coconut source)
    seen: T.Set[Dart] = set()  #115 (line in Coconut source)
    return [ds for start in around for d in start if d not in seen for ds in [(d, *takewhile((_coconut_complex_partial(_coconut.operator.ne, {1: d}, 2, ())), iterate(_coconut_partial(_coconut.operator.getitem, after), after[d]))),] if seen.update(ds) is None]  # NOQA (only this function sees it)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orbits)  #107 (line in Coconut source)


_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #126 (line in Coconut source)
_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #126 (line in Coconut source)
_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #126 (line in Coconut source)
if TYPE_CHECKING:  #126 (line in Coconut source)
    class _coconut_data_fields_PlanarGraph(_coconut.typing.Tuple['Embedding', 'T.Tuple[_coconut_typevar_V_0, ...]', 'T.Mapping[Dart, _coconut_typevar_E_0]', 'T.Tuple[_coconut_typevar_F_0, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_E_0, _coconut_typevar_F_0]):  #126 (line in Coconut source)
        __match_args__ = ('embedding', 'vertexData', 'dartData', 'faceData')  #126 (line in Coconut source)
        def __new__(cls,  #126 (line in Coconut source)
            embedding: 'Embedding',  #127 (line in Coconut source)
            vertexData: 'T.Tuple[_coconut_typevar_V_0, ...]',  #128 (line in Coconut source)
            dartData: 'T.Mapping[Dart, _coconut_typevar_E_0]',  #129 (line in Coconut source)
            faceData: 'T.Tuple[_coconut_typevar_F_0, ...]'):  #130 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #126 (line in Coconut source)
        @_coconut.property  #126 (line in Coconut source)
        def embedding(self) -> 'Embedding':  #126 (line in Coconut source)
            raise _coconut.NotImplementedError()  #126 (line in Coconut source)
        @_coconut.property  #126 (line in Coconut source)
        def vertexData(self) -> 'T.Tuple[_coconut_typevar_V_0, ...]':  #126 (line in Coconut source)
            raise _coconut.NotImplementedError()  #126 (line in Coconut source)
        @_coconut.property  #126 (line in Coconut source)
        def dartData(self) -> 'T.Mapping[Dart, _coconut_typevar_E_0]':  #126 (line in Coconut source)
            raise _coconut.NotImplementedError()  #126 (line in Coconut source)
        @_coconut.property  #126 (line in Coconut source)
        def faceData(self) -> 'T.Tuple[_coconut_typevar_F_0, ...]':  #126 (line in Coconut source)
            raise _coconut.NotImplementedError()  #126 (line in Coconut source)
else:  #126 (line in Coconut source)
    class _coconut_data_fields_PlanarGraph(_coconut.NamedTuple("PlanarGraph", [("embedding", 'Embedding'), ("vertexData", 'T.Tuple[_coconut_typevar_V_0, ...]'), ("dartData", 'T.Mapping[Dart, _coconut_typevar_E_0]'), ("faceData", 'T.Tuple[_coconut_typevar_F_0, ...]')]), _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_E_0, _coconut_typevar_F_0]):  #126 (line in Coconut source)
        __slots__ = ()  #126 (line in Coconut source)
class PlanarGraph(_coconut_data_fields_PlanarGraph[_coconut_typevar_V_0, _coconut_typevar_E_0, _coconut_typevar_F_0], _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_E_0, _coconut_typevar_F_0]):  #126 (line in Coconut source)
    """
    data PlanarGraph s w v e f
    -- a connected graph in the plane, with data for its vertices, darts, and faces
    """  #135 (line in Coconut source)


    __slots__ = ()  #126 (line in Coconut source)
    _coconut_is_data = True  #126 (line in Coconut source)
    __match_args__ = ('embedding', 'vertexData', 'dartData', 'faceData')  #126 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #126 (line in Coconut source)
    def __eq__(self, other):  #126 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #126 (line in Coconut source)
    def __hash__(self):  #126 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #126 (line in Coconut source)
    if not TYPE_CHECKING:  #126 (line in Coconut source)
        embedding: Embedding  #126 (line in Coconut source)
        vertexData: T.Tuple[_coconut_typevar_V_0, ...]  #126 (line in Coconut source)
        dartData: T.Mapping[Dart, _coconut_typevar_E_0]  #126 (line in Coconut source)
        faceData: T.Tuple[_coconut_typevar_F_0, ...]  #126 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #126 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #126 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #126 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #126 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #126 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #126 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (embedding, vertexData, dartData, faceData,) = _coconut.data_field_getters(4)  #126 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #126 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('embedding', 'vertexData', 'dartData', 'faceData'))  #126 (line in Coconut source)

_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #138 (line in Coconut source)

def planarGraph(darts: _coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[Dart, _coconut_typevar_E_1])]]) -> PlanarGraph[(_coconut.typing.Tuple[()]), _coconut_typevar_E_1, (_coconut.typing.Tuple[()])]:  #138 (line in Coconut source)
    """
    planarGraph :: [[(Dart s, e)]] -> PlanarGraph s Primal () e ()
    -- from the darts that leave each vertex, in counterclockwise order
    """  #142 (line in Coconut source)
    around = tuple((tuple((d for d, _ in ds)) for ds in darts))  #143 (line in Coconut source)
    cycles = orbits(around)  #144 (line in Coconut source)
    return PlanarGraph(  #145 (line in Coconut source)
        embedding(around, tuple(((ds,) for ds in cycles))),  #146 (line in Coconut source)
        ((),) * len(around),  #147 (line in Coconut source)
        frozendict({d: e for ds in darts for d, e in ds}),  #148 (line in Coconut source)
        ((),) * len(cycles))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(planarGraph)  #138 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def fromAdjacencyLists(neighbors: _coconut.typing.Sequence[_coconut.typing.Sequence[int]]) -> PlanarGraph[(_coconut.typing.Tuple[()]), (_coconut.typing.Tuple[()]), (_coconut.typing.Tuple[()])]:  #153 (line in Coconut source)
    """
    fromAdjacencyLists :: [(VertexId s w, C.NonEmpty (VertexId s w))] -> PlanarGraph s w () () ()
    -- from the numbers of each vertex's neighbors, in counterclockwise order
    """  #157 (line in Coconut source)
    arcs = {  #158 (line in Coconut source)
        pair: i  #159 (line in Coconut source)
        for i, pair in enumerate(  #160 (line in Coconut source)
            dict.fromkeys(  #161 (line in Coconut source)
                ((min(u, v), max(u, v)) for u, vs in enumerate(neighbors) for v in vs)))}  #162 (line in Coconut source)
    return _coconut_tail_call_of(planarGraph)([  #166 (line in Coconut source)
            [(Dart(arcs[min(u, v), max(u, v)], 1 if u < v else -1), ()) for v in vs]  #168 (line in Coconut source)
            for u, vs in enumerate(neighbors)])  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromAdjacencyLists)  #153 (line in Coconut source)


def toAdjacencyLists(g: T.Any) -> T.List[(_coconut.typing.Tuple[VertexId, T.List[VertexId]])]:  #174 (line in Coconut source)
    """
    toAdjacencyLists :: PlanarGraph s w v e f -> [(VertexId s w, Vector (VertexId s w))]
    """  #177 (line in Coconut source)
    return [(v, neighboursOf(v, g)) for v in vertexIds(g)]  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toAdjacencyLists)  #174 (line in Coconut source)


_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #181 (line in Coconut source)
_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #181 (line in Coconut source)
_coconut_typevar_F_1 = _coconut.typing.TypeVar("_coconut_typevar_F_1", infer_variance=True)  #181 (line in Coconut source)

def dual(g: PlanarGraph[_coconut_typevar_V_1, _coconut_typevar_E_2, _coconut_typevar_F_1]) -> PlanarGraph[_coconut_typevar_F_1, _coconut_typevar_E_2, _coconut_typevar_V_1]:  #181 (line in Coconut source)
    """
    dual :: PlanarGraph s w v e f -> PlanarGraph s (DualOf w) f e v
    -- the graph whose vertices are the faces of this one, and the other way around. Each
    -- dart goes from the face to its right to the one to its left
    """  #186 (line in Coconut source)
    around = tuple((cycles[0] for cycles in g.embedding.faceCycles))  #187 (line in Coconut source)
    # A dart's right face in the dual is the vertex that it goes to.
    vertexOf = lambda ds: g.embedding.places[twin(ds[0])][0]  #189 (line in Coconut source)
    cycles = sorted(orbits(around), key=vertexOf)  #190 (line in Coconut source)
    return PlanarGraph(  #191 (line in Coconut source)
        embedding(around, tuple(((ds,) for ds in cycles))),  #192 (line in Coconut source)
        g.faceData,  #193 (line in Coconut source)
        g.dartData,  #194 (line in Coconut source)
        g.vertexData)  #195 (line in Coconut source)


# What there is.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dual)  #181 (line in Coconut source)


def numVertices(g: T.Any) -> int:  #202 (line in Coconut source)
    """
    numVertices :: PlanarGraph s w v e f -> Int
    """  #205 (line in Coconut source)
    return len(g.embedding.around)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(numVertices)  #202 (line in Coconut source)


def numDarts(g: T.Any) -> int:  #209 (line in Coconut source)
    """
    numDarts :: PlanarGraph s w v e f -> Int
    """  #212 (line in Coconut source)
    return len(g.embedding.places)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(numDarts)  #209 (line in Coconut source)


def numEdges(g: T.Any) -> int:  #216 (line in Coconut source)
    """
    numEdges :: PlanarGraph s w v e f -> Int
    """  #219 (line in Coconut source)
    return numDarts(g) // 2  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(numEdges)  #216 (line in Coconut source)


def numFaces(g: T.Any) -> int:  #223 (line in Coconut source)
    """
    numFaces :: PlanarGraph s w v e f -> Int
    """  #226 (line in Coconut source)
    return len(g.embedding.faceCycles)  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(numFaces)  #223 (line in Coconut source)


def vertexIds(g: T.Any) -> T.List[VertexId]:  #230 (line in Coconut source)
    """
    vertices' :: PlanarGraph s w v e f -> Vector (VertexId s w)
    """  #233 (line in Coconut source)
    return [VertexId(i) for i in range(numVertices(g))]  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexIds)  #230 (line in Coconut source)


def faceIds(g: T.Any) -> T.List[FaceId]:  #237 (line in Coconut source)
    """
    faces' :: PlanarGraph s w v e f -> Vector (FaceId s w)
    """  #240 (line in Coconut source)
    return [FaceId(i) for i in range(numFaces(g))]  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(faceIds)  #237 (line in Coconut source)


def dartIds(g: T.Any) -> T.List[Dart]:  #244 (line in Coconut source)
    """
    darts' :: PlanarGraph s w v e f -> Vector (Dart s)
    """  #247 (line in Coconut source)
    return [d for e in edgeIds(g) for d in (e, twin(e))]  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dartIds)  #244 (line in Coconut source)


def edgeIds(g: T.Any) -> T.List[Dart]:  #251 (line in Coconut source)
    """
    edges' :: PlanarGraph s w v e f -> Vector (Dart s)
    -- only the positive darts
    """  #255 (line in Coconut source)
    return [Dart(i) for i in range(numEdges(g))]  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeIds)  #251 (line in Coconut source)


def vertices(g: T.Any) -> T.List[(_coconut.typing.Tuple[VertexId, T.Any])]:  #259 (line in Coconut source)
    """
    vertices :: PlanarGraph s w v e f -> Vector (VertexId s w, v)
    """  #262 (line in Coconut source)
    return list(zip(vertexIds(g), g.vertexData))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertices)  #259 (line in Coconut source)


def darts(g: T.Any) -> T.List[(_coconut.typing.Tuple[Dart, T.Any])]:  #266 (line in Coconut source)
    """
    darts :: PlanarGraph s w v e f -> Vector (Dart s, e)
    """  #269 (line in Coconut source)
    return [(d, g.dartData[d]) for d in dartIds(g)]  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(darts)  #266 (line in Coconut source)


def edges(g: T.Any) -> T.List[(_coconut.typing.Tuple[Dart, T.Any])]:  #273 (line in Coconut source)
    """
    edges :: PlanarGraph s w v e f -> Vector (Dart s, e)
    """  #276 (line in Coconut source)
    return [(d, g.dartData[d]) for d in edgeIds(g)]  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edges)  #273 (line in Coconut source)


def faces(g: T.Any) -> T.List[(_coconut.typing.Tuple[FaceId, T.Any])]:  #280 (line in Coconut source)
    """
    faces :: PlanarGraph s w v e f -> Vector (FaceId s w, f)
    """  #283 (line in Coconut source)
    return list(zip(faceIds(g), g.faceData))  #284 (line in Coconut source)


# What's next to what.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(faces)  #280 (line in Coconut source)


@_coconut_tco  #290 (line in Coconut source)
def tailOf(d: Dart, g: T.Any) -> VertexId:  #290 (line in Coconut source)
    """
    tailOf :: Dart s -> PlanarGraph s w v e f -> VertexId s w
    -- the vertex that a dart leaves
    """  #294 (line in Coconut source)
    return _coconut_tail_call_of(VertexId)(g.embedding.places[d][0])  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tailOf)  #290 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def headOf(d: Dart, g: T.Any) -> VertexId:  #298 (line in Coconut source)
    """
    headOf :: Dart s -> PlanarGraph s w v e f -> VertexId s w
    -- the vertex that a dart goes to
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(tailOf)(twin(d), g)  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headOf)  #298 (line in Coconut source)


def endPoints(d: Dart, g: T.Any) -> (_coconut.typing.Tuple[VertexId, VertexId]):  #306 (line in Coconut source)
    """
    endPoints :: Dart s -> PlanarGraph s w v e f -> (VertexId s w, VertexId s w)
    """  #309 (line in Coconut source)
    return (tailOf(d, g), headOf(d, g))  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endPoints)  #306 (line in Coconut source)


def outgoingEdges(v: VertexId, g: T.Any) -> T.List[Dart]:  #313 (line in Coconut source)
    """
    outgoingEdges :: VertexId s w -> PlanarGraph s w v e f -> Vector (Dart s)
    -- the darts that leave a vertex, in counterclockwise order
    """  #317 (line in Coconut source)
    return list(g.embedding.around[v.unVertexId])  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outgoingEdges)  #313 (line in Coconut source)


@_coconut_tco  #321 (line in Coconut source)
def incidentEdges(v: VertexId, g: T.Any) -> T.List[Dart]:  #321 (line in Coconut source)
    """
    incidentEdges :: VertexId s w -> PlanarGraph s w v e f -> Vector (Dart s)
    """  #324 (line in Coconut source)
    return _coconut_tail_call_of(outgoingEdges)(v, g)  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(incidentEdges)  #321 (line in Coconut source)


def incomingEdges(v: VertexId, g: T.Any) -> T.List[Dart]:  #328 (line in Coconut source)
    """
    incomingEdges :: VertexId s w -> PlanarGraph s w v e f -> Vector (Dart s)
    """  #331 (line in Coconut source)
    return [twin(d) for d in outgoingEdges(v, g)]  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(incomingEdges)  #328 (line in Coconut source)


def neighboursOf(v: VertexId, g: T.Any) -> T.List[VertexId]:  #335 (line in Coconut source)
    """
    neighboursOf :: VertexId s w -> PlanarGraph s w v e f -> Vector (VertexId s w)
    """  #338 (line in Coconut source)
    return [headOf(d, g) for d in outgoingEdges(v, g)]  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(neighboursOf)  #335 (line in Coconut source)


def _turned(d: Dart, by: int, g: T.Any) -> Dart:  #342 (line in Coconut source)
    """The dart that's so many places further around the vertex that this one leaves."""  #343 (line in Coconut source)
    v, i = g.embedding.places[d]  #344 (line in Coconut source)
    ds = g.embedding.around[v]  #345 (line in Coconut source)
    return ds[(i + by) % len(ds)]  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_turned)  #342 (line in Coconut source)


@_coconut_tco  #349 (line in Coconut source)
def nextIncidentEdgeFrom(d: Dart, g: T.Any) -> Dart:  #349 (line in Coconut source)
    """
    nextIncidentEdgeFrom :: Dart s -> PlanarGraph s w v e f -> Dart s
    -- the one after this dart in counterclockwise order around the vertex that it leaves
    """  #353 (line in Coconut source)
    return _coconut_tail_call_of(_turned)(d, 1, g)  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nextIncidentEdgeFrom)  #349 (line in Coconut source)


@_coconut_tco  #357 (line in Coconut source)
def prevIncidentEdgeFrom(d: Dart, g: T.Any) -> Dart:  #357 (line in Coconut source)
    """
    prevIncidentEdgeFrom :: Dart s -> PlanarGraph s w v e f -> Dart s
    """  #360 (line in Coconut source)
    return _coconut_tail_call_of(_turned)(d, -1, g)  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prevIncidentEdgeFrom)  #357 (line in Coconut source)


@_coconut_tco  #364 (line in Coconut source)
def nextIncidentEdge(d: Dart, g: T.Any) -> Dart:  #364 (line in Coconut source)
    """
    nextIncidentEdge :: Dart s -> PlanarGraph s w v e f -> Dart s
    -- the one after this dart in counterclockwise order around the vertex that it goes to
    """  #368 (line in Coconut source)
    return _coconut_tail_call_of(_turned)(twin(d), 1, g)  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nextIncidentEdge)  #364 (line in Coconut source)


@_coconut_tco  #372 (line in Coconut source)
def prevIncidentEdge(d: Dart, g: T.Any) -> Dart:  #372 (line in Coconut source)
    """
    prevIncidentEdge :: Dart s -> PlanarGraph s w v e f -> Dart s
    """  #375 (line in Coconut source)
    return _coconut_tail_call_of(_turned)(twin(d), -1, g)  #376 (line in Coconut source)


# Faces.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prevIncidentEdge)  #372 (line in Coconut source)


@_coconut_tco  #382 (line in Coconut source)
def rightFace(d: Dart, g: T.Any) -> FaceId:  #382 (line in Coconut source)
    """
    rightFace :: Dart s -> PlanarGraph s w v e f -> FaceId s w
    """  #385 (line in Coconut source)
    return _coconut_tail_call_of(FaceId)(g.embedding.sides[d][0])  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rightFace)  #382 (line in Coconut source)


@_coconut_tco  #389 (line in Coconut source)
def leftFace(d: Dart, g: T.Any) -> FaceId:  #389 (line in Coconut source)
    """
    leftFace :: Dart s -> PlanarGraph s w v e f -> FaceId s w
    """  #392 (line in Coconut source)
    return _coconut_tail_call_of(rightFace)(twin(d), g)  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftFace)  #389 (line in Coconut source)


def boundary(f: FaceId, g: T.Any) -> T.List[Dart]:  #396 (line in Coconut source)
    """
    boundary :: FaceId s w -> PlanarGraph s w v e f -> Vector (Dart s)
    -- the darts that have a face to their right, in order
    """  #400 (line in Coconut source)
    return list(g.embedding.faceCycles[f.unFaceId][0])  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boundary)  #396 (line in Coconut source)


def boundaryDart(f: FaceId, g: T.Any) -> Dart:  #404 (line in Coconut source)
    """
    boundaryDart :: FaceId s w -> PlanarGraph s w v e f -> Dart s
    """  #407 (line in Coconut source)
    return boundary(f, g)[0]  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boundaryDart)  #404 (line in Coconut source)


def boundaryFrom(d: Dart, g: T.Any) -> T.List[Dart]:  #411 (line in Coconut source)
    """
    boundary' :: Dart s -> PlanarGraph s w v e f -> Vector (Dart s)
    -- the darts that have the same face to their right as this one, from it on
    """  #415 (line in Coconut source)
    f, c, i = g.embedding.sides[d]  #416 (line in Coconut source)
    ds = g.embedding.faceCycles[f][c]  #417 (line in Coconut source)
    return [*ds[i:], *ds[:i]]  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boundaryFrom)  #411 (line in Coconut source)


def boundaryVertices(f: FaceId, g: T.Any) -> T.List[VertexId]:  #421 (line in Coconut source)
    """
    boundaryVertices :: FaceId s w -> PlanarGraph s w v e f -> Vector (VertexId s w)
    """  #424 (line in Coconut source)
    return [tailOf(d, g) for d in boundary(f, g)]  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boundaryVertices)  #421 (line in Coconut source)


@_coconut_tco  #428 (line in Coconut source)
def nextEdge(d: Dart, g: T.Any) -> Dart:  #428 (line in Coconut source)
    """
    nextEdge :: Dart s -> PlanarGraph s w v e f -> Dart s
    -- the next dart along the face to the right of this one
    """  #432 (line in Coconut source)
    return _coconut_tail_call_of(nextIncidentEdge)(d, g)  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nextEdge)  #428 (line in Coconut source)


@_coconut_tco  #436 (line in Coconut source)
def prevEdge(d: Dart, g: T.Any) -> Dart:  #436 (line in Coconut source)
    """
    prevEdge :: Dart s -> PlanarGraph s w v e f -> Dart s
    """  #439 (line in Coconut source)
    return _coconut_tail_call_of(twin)(prevIncidentEdgeFrom(d, g))  #440 (line in Coconut source)


# Data.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prevEdge)  #436 (line in Coconut source)


if TYPE_CHECKING:  #446 (line in Coconut source)
    def _dataAt(i: _coconut.typing.Union[VertexId, FaceId, Dart], g: T.Any) -> T.Any:  #446 (line in Coconut source)

        if _coconut.isinstance(i, VertexId):  #448 (line in Coconut source)
            _coconut_case_i_0 = i.unVertexId  #448 (line in Coconut source)
            return g.vertexData[_coconut_case_i_0]  #448 (line in Coconut source)
        if _coconut.isinstance(i, FaceId):  #449 (line in Coconut source)
            _coconut_case_i_1 = i.unFaceId  #449 (line in Coconut source)
            return g.faceData[_coconut_case_i_1]  #449 (line in Coconut source)
        if _coconut.isinstance(i, Dart):  #450 (line in Coconut source)
            d = i  #450 (line in Coconut source)
            return g.dartData[d]  #450 (line in Coconut source)


        raise _coconut.NotImplementedError  #446 (line in Coconut source)
else:  #446 (line in Coconut source)
    @_coconut_match_params('1 i, g', {"i": '_coconut.typing.Union[VertexId, FaceId, Dart]', "g": 'T.Any', "return": 'T.Any'})  #446 (line in Coconut source)
    def _dataAt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #446 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #446 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #446 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #446 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #446 (line in Coconut source)
        if not _coconut_match_check_0:  #448 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #448 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #448 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #448 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #448 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, VertexId if TYPE_CHECKING or _coconut_type(VertexId) is _coconut_type else _coconut_checkable(VertexId)):  #448 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, VertexId, 'VertexId', 1)  #448 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_1  #448 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #448 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_2[0]  #448 (line in Coconut source)
                        if not _coconut_match_kwargs:  #448 (line in Coconut source)
                            _coconut_match_check_0 = True  #448 (line in Coconut source)
            if _coconut_match_check_0:  #448 (line in Coconut source)
                i = _coconut_match_set_name_i  #448 (line in Coconut source)
                g = _coconut_match_set_name_g  #448 (line in Coconut source)

                return g.vertexData[i]  #448 (line in Coconut source)

        if not _coconut_match_check_0:  #449 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #449 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #449 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #449 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #449 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, FaceId if TYPE_CHECKING or _coconut_type(FaceId) is _coconut_type else _coconut_checkable(FaceId)):  #449 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_3, FaceId, 'FaceId', 1)  #449 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_4  #449 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #449 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_5[0]  #449 (line in Coconut source)
                        if not _coconut_match_kwargs:  #449 (line in Coconut source)
                            _coconut_match_check_0 = True  #449 (line in Coconut source)
            if _coconut_match_check_0:  #449 (line in Coconut source)
                i = _coconut_match_set_name_i  #449 (line in Coconut source)
                g = _coconut_match_set_name_g  #449 (line in Coconut source)

                return g.faceData[i]  #449 (line in Coconut source)

        if not _coconut_match_check_0:  #450 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #450 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #450 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #450 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #450 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_6, Dart):  #450 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_6  #450 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_7  #450 (line in Coconut source)
                    if not _coconut_match_kwargs:  #450 (line in Coconut source)
                        _coconut_match_check_0 = True  #450 (line in Coconut source)
            if _coconut_match_check_0:  #450 (line in Coconut source)
                d = _coconut_match_set_name_d  #450 (line in Coconut source)
                g = _coconut_match_set_name_g  #450 (line in Coconut source)

                return g.dartData[d]  #450 (line in Coconut source)



        if _coconut_match_check_0 is False:  #446 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _dataAt', _coconut_match_args, _coconut_match_kwargs)  #446 (line in Coconut source)




if TYPE_CHECKING:  #453 (line in Coconut source)
    @_coconut_tco  #453 (line in Coconut source)
    def _withDataAt(i: _coconut.typing.Union[VertexId, FaceId, Dart], g: T.Any, x: T.Any) -> T.Any:  #453 (line in Coconut source)

        if _coconut.isinstance(i, VertexId):  #455 (line in Coconut source)
            _coconut_case_i_2 = i.unVertexId  #455 (line in Coconut source)
            return g._replace(vertexData=_updated(_coconut_case_i_2, g.vertexData, x))  #455 (line in Coconut source)
        if _coconut.isinstance(i, FaceId):  #456 (line in Coconut source)
            _coconut_case_i_3 = i.unFaceId  #456 (line in Coconut source)
            return g._replace(faceData=_updated(_coconut_case_i_3, g.faceData, x))  #456 (line in Coconut source)
        if _coconut.isinstance(i, Dart):  #457 (line in Coconut source)
            d = i  #457 (line in Coconut source)
            return g._replace(  #457 (line in Coconut source)
                dartData=frozendict({**g.dartData, d: x}))  #458 (line in Coconut source)


        raise _coconut.NotImplementedError  #453 (line in Coconut source)
else:  #453 (line in Coconut source)
    @_coconut_tco  #453 (line in Coconut source)
    @_coconut_match_params('1 i, g, x', {"i": '_coconut.typing.Union[VertexId, FaceId, Dart]', "g": 'T.Any', "x": 'T.Any', "return": 'T.Any'})  #453 (line in Coconut source)
    def _withDataAt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #453 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #453 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #453 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #453 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #453 (line in Coconut source)
        if not _coconut_match_check_1:  #455 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #455 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #455 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #455 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #455 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #455 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, VertexId if TYPE_CHECKING or _coconut_type(VertexId) is _coconut_type else _coconut_checkable(VertexId)):  #455 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_8, VertexId, 'VertexId', 1)  #455 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_9  #455 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10  #455 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #455 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_11[0]  #455 (line in Coconut source)
                        if not _coconut_match_kwargs:  #455 (line in Coconut source)
                            _coconut_match_check_1 = True  #455 (line in Coconut source)
            if _coconut_match_check_1:  #455 (line in Coconut source)
                i = _coconut_match_set_name_i  #455 (line in Coconut source)
                g = _coconut_match_set_name_g  #455 (line in Coconut source)
                x = _coconut_match_set_name_x  #455 (line in Coconut source)

                return _coconut_tail_call_of(g._replace)(vertexData=_updated(i, g.vertexData, x))  #455 (line in Coconut source)

        if not _coconut_match_check_1:  #456 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #456 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #456 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #456 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #456 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #456 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, FaceId if TYPE_CHECKING or _coconut_type(FaceId) is _coconut_type else _coconut_checkable(FaceId)):  #456 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_12, FaceId, 'FaceId', 1)  #456 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_13  #456 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14  #456 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #456 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_15[0]  #456 (line in Coconut source)
                        if not _coconut_match_kwargs:  #456 (line in Coconut source)
                            _coconut_match_check_1 = True  #456 (line in Coconut source)
            if _coconut_match_check_1:  #456 (line in Coconut source)
                i = _coconut_match_set_name_i  #456 (line in Coconut source)
                g = _coconut_match_set_name_g  #456 (line in Coconut source)
                x = _coconut_match_set_name_x  #456 (line in Coconut source)

                return _coconut_tail_call_of(g._replace)(faceData=_updated(i, g.faceData, x))  #456 (line in Coconut source)

        if not _coconut_match_check_1:  #457 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #457 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #457 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #457 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #457 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #457 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_16, Dart):  #457 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_16  #457 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_17  #457 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_18  #457 (line in Coconut source)
                    if not _coconut_match_kwargs:  #457 (line in Coconut source)
                        _coconut_match_check_1 = True  #457 (line in Coconut source)
            if _coconut_match_check_1:  #457 (line in Coconut source)
                d = _coconut_match_set_name_d  #457 (line in Coconut source)
                g = _coconut_match_set_name_g  #457 (line in Coconut source)
                x = _coconut_match_set_name_x  #457 (line in Coconut source)

                return _coconut_tail_call_of(g._replace)(  #457 (line in Coconut source)
                    dartData=frozendict({**g.dartData, d: x}))  #458 (line in Coconut source)



        if _coconut_match_check_1 is False:  #453 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _withDataAt', _coconut_match_args, _coconut_match_kwargs)  #453 (line in Coconut source)




def _updated(i: int, xs: T.Tuple[T.Any, ...], x: T.Any) -> T.Tuple[T.Any, ...]:  #462 (line in Coconut source)
    return (*xs[:i],  #463 (line in Coconut source)
        x,  #464 (line in Coconut source)
        *xs[i + 1:])  #465 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_updated)  #462 (line in Coconut source)


@_coconut_tco  #469 (line in Coconut source)
def dataOf(i: _coconut.typing.Union[VertexId, FaceId, Dart]) -> T.Any:  #469 (line in Coconut source)
    """
    dataOf :: HasDataOf g i => i -> Lens' g (DataOf g i)
    -- the data of a vertex, a dart, or a face, as a lens
    """  #473 (line in Coconut source)
    return _coconut_tail_call_of(lens)(lambda g: _dataAt(i, g), lambda g, x: _withDataAt(i, g, x))  #474 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dataOf)  #469 (line in Coconut source)


def endPointData(d: Dart, g: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #477 (line in Coconut source)
    """
    endPointData :: Dart s -> PlanarGraph s w v e f -> (v, v)
    """  #480 (line in Coconut source)
    return (_dataAt(tailOf(d, g), g), _dataAt(headOf(d, g), g))  #481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endPointData)  #477 (line in Coconut source)


@_coconut_tco  #484 (line in Coconut source)
def mapVertices(func: _coconut.typing.Callable[[VertexId, T.Any], T.Any], g: T.Any) -> T.Any:  #484 (line in Coconut source)
    """
    mapVertices :: (VertexId s w -> v -> v') -> PlanarGraph s w v e f -> PlanarGraph s w v' e f
    """  #487 (line in Coconut source)
    return _coconut_tail_call_of(g._replace)(vertexData=tuple(map(func, vertexIds(g), g.vertexData)))  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapVertices)  #484 (line in Coconut source)


@_coconut_tco  #491 (line in Coconut source)
def mapDarts(func: _coconut.typing.Callable[[Dart, T.Any], T.Any], g: T.Any) -> T.Any:  #491 (line in Coconut source)
    """
    mapDarts :: (Dart s -> e -> e') -> PlanarGraph s w v e f -> PlanarGraph s w v e' f
    """  #494 (line in Coconut source)
    return _coconut_tail_call_of(g._replace)(dartData=frozendict({d: func(d, e) for d, e in g.dartData.items()}))  #495 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapDarts)  #491 (line in Coconut source)


@_coconut_tco  #498 (line in Coconut source)
def mapFaces(func: _coconut.typing.Callable[[FaceId, T.Any], T.Any], g: T.Any) -> T.Any:  #498 (line in Coconut source)
    """
    mapFaces :: (FaceId s w -> f -> f') -> PlanarGraph s w v e f -> PlanarGraph s w v e f'
    """  #501 (line in Coconut source)
    return _coconut_tail_call_of(g._replace)(faceData=tuple(map(func, faceIds(g), g.faceData)))  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapFaces)  #498 (line in Coconut source)


__all__ = [  #505 (line in Coconut source)
    "boundary",  #506 (line in Coconut source)
    "boundaryDart",  #507 (line in Coconut source)
    "boundaryFrom",  #508 (line in Coconut source)
    "boundaryVertices",  #509 (line in Coconut source)
    "Cycle",  #510 (line in Coconut source)
    "Dart",  #511 (line in Coconut source)
    "dartIds",  #512 (line in Coconut source)
    "darts",  #513 (line in Coconut source)
    "dataOf",  #514 (line in Coconut source)
    "dual",  #515 (line in Coconut source)
    "edgeIds",  #516 (line in Coconut source)
    "edges",  #517 (line in Coconut source)
    "embedding",  #518 (line in Coconut source)
    "Embedding",  #519 (line in Coconut source)
    "endPointData",  #520 (line in Coconut source)
    "endPoints",  #521 (line in Coconut source)
    "FaceId",  #522 (line in Coconut source)
    "faceIds",  #523 (line in Coconut source)
    "faces",  #524 (line in Coconut source)
    "fromAdjacencyLists",  #525 (line in Coconut source)
    "headOf",  #526 (line in Coconut source)
    "incidentEdges",  #527 (line in Coconut source)
    "incomingEdges",  #528 (line in Coconut source)
    "isPositive",  #529 (line in Coconut source)
    "leftFace",  #530 (line in Coconut source)
    "mapDarts",  #531 (line in Coconut source)
    "mapFaces",  #532 (line in Coconut source)
    "mapVertices",  #533 (line in Coconut source)
    "neighboursOf",  #534 (line in Coconut source)
    "nextEdge",  #535 (line in Coconut source)
    "nextIncidentEdge",  #536 (line in Coconut source)
    "nextIncidentEdgeFrom",  #537 (line in Coconut source)
    "numDarts",  #538 (line in Coconut source)
    "numEdges",  #539 (line in Coconut source)
    "numFaces",  #540 (line in Coconut source)
    "numVertices",  #541 (line in Coconut source)
    "orbits",  #542 (line in Coconut source)
    "outgoingEdges",  #543 (line in Coconut source)
    "planarGraph",  #544 (line in Coconut source)
    "PlanarGraph",  #545 (line in Coconut source)
    "prevEdge",  #546 (line in Coconut source)
    "prevIncidentEdge",  #547 (line in Coconut source)
    "prevIncidentEdgeFrom",  #548 (line in Coconut source)
    "rightFace",  #549 (line in Coconut source)
    "tailOf",  #550 (line in Coconut source)
    "toAdjacencyLists",  #551 (line in Coconut source)
    "twin",  #552 (line in Coconut source)
    "VertexId",  #553 (line in Coconut source)
    "vertexIds",  #554 (line in Coconut source)
    "vertices"]  #555 (line in Coconut source)
