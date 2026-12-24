#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1cd050b8

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../../prelude-source/Algebra/Graph/AdjacencyMap/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algebra.Graph.AdjacencyMap (from the algebraic-graphs package): graphs as
maps from each vertex to the set of those that it has an edge to.

    g = edges([(1, 2), (2, 3)]) + vertex(4)
    postSet(1, g) == {2}
    show(1 * (2 + vertex(3)))  # edges [(1,2),(1,3)]

These can be compared, and are sorted by their numbers of vertices, then
their vertices, and likewise their edges, so a graph is never greater than
one that it's a part of. Vertices can be anything that can be put in order.
A function that changes a graph gives one of the same type, for the types
that are based on this one, like Algebra.Graph.Relation's.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #16 (line in Coconut source)

from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.Algebra.Graph.Internal import Algebraic  #19 (line in Coconut source)
from prelude.Algebra.Graph.Internal import ordered  #19 (line in Coconut source)
from prelude.Algebra.Graph.Internal import showGraph  #19 (line in Coconut source)
from prelude.Data.Tree import Node  #20 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #24 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #35 (line in Coconut source)
if TYPE_CHECKING:  #24 (line in Coconut source)
    class _coconut_data_fields_AdjacencyMap(_coconut.typing.Tuple['frozendict[_coconut_typevar_A_0, T.FrozenSet[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
        __match_args__ = ('adjacencyMap',)  #24 (line in Coconut source)
        def __new__(cls, adjacencyMap: 'frozendict[_coconut_typevar_A_0, T.FrozenSet[_coconut_typevar_A_0]]'):  #24 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def adjacencyMap(self) -> 'frozendict[_coconut_typevar_A_0, T.FrozenSet[_coconut_typevar_A_0]]':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    class _coconut_data_fields_AdjacencyMap(_coconut.typing.NamedTuple("AdjacencyMap", [("adjacencyMap", 'frozendict[_coconut_typevar_A_0, T.FrozenSet[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
        __slots__ = ()  #24 (line in Coconut source)
@ordered  #23 (line in Coconut source)
class AdjacencyMap(_coconut_data_fields_AdjacencyMap[_coconut_typevar_A_0], Algebraic, _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
    """
    newtype AdjacencyMap a = AM {adjacencyMap :: Map a (Set a)}
    """  #27 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('adjacencyMap',)  #24 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #24 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #24 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        adjacencyMap: frozendict[_coconut_typevar_A_0, T.FrozenSet[_coconut_typevar_A_0]]  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (adjacencyMap,) = _coconut.data_field_getters(1)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)

    @_coconut_tco  #28 (line in Coconut source)
    def __overlay__(self, other: T.Any) -> T.Self:  #28 (line in Coconut source)
        return _coconut_tail_call_of(_like)(self, _unions([self, other]))  #28 (line in Coconut source)


    @_coconut_tco  #30 (line in Coconut source)
    def __connect__(self, other: T.Any) -> T.Self:  #30 (line in Coconut source)
        targets = vertexSet(other)  #31 (line in Coconut source)
        return _coconut_tail_call_of(_like)(self, _unions([self, other, AdjacencyMap(frozendict.fromkeys(self.adjacencyMap, targets))]))  #32 (line in Coconut source)


    @staticmethod  #34 (line in Coconut source)
    @_coconut_tco  #35 (line in Coconut source)
    def __vertex__(x: _coconut_typevar_B_0) -> AdjacencyMap[_coconut_typevar_B_0]:  #35 (line in Coconut source)
        return _coconut_tail_call_of(vertex)(x)  #35 (line in Coconut source)


    @staticmethod  #37 (line in Coconut source)
    def __mempty__() -> AdjacencyMap[T.Any]:  #38 (line in Coconut source)
        return empty  #38 (line in Coconut source)


    @_coconut_tco  #40 (line in Coconut source)
    def __toAdjacencyMap__(self) -> AdjacencyMap[_coconut_typevar_A_0]:  #40 (line in Coconut source)
        return _coconut_tail_call_of(AdjacencyMap)(self.adjacencyMap)  #40 (line in Coconut source)


    def __orderKey__(self) -> T.Any:  #42 (line in Coconut source)
        return (vertexCount(self), vertexList(self), edgeCount(self), edgeList(self))  #42 (line in Coconut source)


    @_coconut_tco  #44 (line in Coconut source)
    def __showsPrec__(self, d: int) -> (_coconut.typing.Callable[[str], str]):  #44 (line in Coconut source)
        return _coconut_tail_call_of(showGraph)(d, ("vertex", "vertices", "edge", "edges"), (vertexList(self), edgeList(self), _in_edges(self)))  #45 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('adjacencyMap',))  #45 (line in Coconut source)

_coconut_typevar_G_0 = _coconut.typing.TypeVar("_coconut_typevar_G_0", bound='AdjacencyMap[T.Any]', infer_variance=True)  #48 (line in Coconut source)

def _like(g: _coconut_typevar_G_0, sets: T.Mapping[T.Any, T.FrozenSet[T.Any]]) -> _coconut_typevar_G_0:  #48 (line in Coconut source)
    """A graph of the same type as another one."""  #49 (line in Coconut source)
    return makedata(type(g), frozendict(sets))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_like)  #48 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def _unions(graphs: _coconut.typing.Iterable[AdjacencyMap[T.Any]]) -> T.Mapping[T.Any, T.FrozenSet[T.Any]]:  #53 (line in Coconut source)
    return _coconut_tail_call_of(_grouped)(flatten((g.adjacencyMap.items() for g in graphs)))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unions)  #53 (line in Coconut source)


def _grouped(sets: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.AbstractSet[T.Any]])]) -> T.Mapping[T.Any, T.FrozenSet[T.Any]]:  #57 (line in Coconut source)
    """The union of all of the sets that are with each vertex."""  #58 (line in Coconut source)
    return {x: _coconut.frozenset().union(*found) for x, found in collectby(_coconut.operator.itemgetter((0)), sets, _coconut.operator.itemgetter((1))).items()}  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_grouped)  #57 (line in Coconut source)


def _in_edges(g: AdjacencyMap[T.Any]) -> T.Set[T.Any]:  #62 (line in Coconut source)
    return {*flatten(((_coconut_flatten(_coconut.next(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (x,), _coconut_eager_thunk(lambda: ys))) for x in (x,)))) for x, ys in g.adjacencyMap.items() if ys))}  #63 (line in Coconut source)


#: empty :: AdjacencyMap a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_edges)  #62 (line in Coconut source)


empty: AdjacencyMap[T.Any] = AdjacencyMap(_coconut_frozendict())  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #70 (line in Coconut source)

@_coconut_tco  #70 (line in Coconut source)
def vertex(x: _coconut_typevar_A_1) -> AdjacencyMap[_coconut_typevar_A_1]:  #70 (line in Coconut source)
    """vertex :: a -> AdjacencyMap a"""  #71 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(_coconut_frozendict({x: _coconut.frozenset()}))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertex)  #70 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #75 (line in Coconut source)

@_coconut_tco  #75 (line in Coconut source)
def edge(x: _coconut_typevar_A_2, y: _coconut_typevar_A_2) -> AdjacencyMap[_coconut_typevar_A_2]:  #75 (line in Coconut source)
    """edge :: Ord a => a -> a -> AdjacencyMap a"""  #76 (line in Coconut source)
    return _coconut_tail_call_of(edges)([(x, y),])  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edge)  #75 (line in Coconut source)


_coconut_typevar_G_1 = _coconut.typing.TypeVar("_coconut_typevar_G_1", bound='AdjacencyMap[T.Any]', infer_variance=True)  #80 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def overlay(x: _coconut_typevar_G_1, y: _coconut_typevar_G_1) -> _coconut_typevar_G_1:  #80 (line in Coconut source)
    """overlay :: Ord a => AdjacencyMap a -> AdjacencyMap a -> AdjacencyMap a -- the vertices and edges of both"""  #81 (line in Coconut source)
    return _coconut_tail_call_of(x.__overlay__)(y)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlay)  #80 (line in Coconut source)


_coconut_typevar_G_2 = _coconut.typing.TypeVar("_coconut_typevar_G_2", bound='AdjacencyMap[T.Any]', infer_variance=True)  #85 (line in Coconut source)

@_coconut_tco  #85 (line in Coconut source)
def connect(x: _coconut_typevar_G_2, y: _coconut_typevar_G_2) -> _coconut_typevar_G_2:  #85 (line in Coconut source)
    """
    connect :: Ord a => AdjacencyMap a -> AdjacencyMap a -> AdjacencyMap a
    -- the overlay of both, with an edge from every vertex of x to every one of y
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(x.__connect__)(y)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connect)  #85 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #93 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def vertices(xs: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> AdjacencyMap[_coconut_typevar_A_3]:  #93 (line in Coconut source)
    """vertices :: Ord a => [a] -> AdjacencyMap a"""  #94 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(frozendict.fromkeys(xs, _coconut.frozenset()))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertices)  #93 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #98 (line in Coconut source)

@_coconut_tco  #98 (line in Coconut source)
def edges(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_4, _coconut_typevar_A_4])]) -> AdjacencyMap[_coconut_typevar_A_4]:  #98 (line in Coconut source)
    """edges :: Ord a => [(a, a)] -> AdjacencyMap a"""  #99 (line in Coconut source)
    return _coconut_tail_call_of(fromAdjacencySets)(((x, frozenset(ys)) for x, ys in collectby(_coconut.operator.itemgetter((0)), xs, _coconut.operator.itemgetter((1))).items()))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edges)  #98 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #103 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
def overlays(graphs: _coconut.typing.Iterable[AdjacencyMap[_coconut_typevar_A_5]]) -> AdjacencyMap[_coconut_typevar_A_5]:  #103 (line in Coconut source)
    """overlays :: Ord a => [AdjacencyMap a] -> AdjacencyMap a"""  #104 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(frozendict(_unions(graphs)))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlays)  #103 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #108 (line in Coconut source)

def connects(graphs: _coconut.typing.Iterable[AdjacencyMap[_coconut_typevar_A_6]]) -> AdjacencyMap[_coconut_typevar_A_6]:  #108 (line in Coconut source)
    """connects :: Ord a => [AdjacencyMap a] -> AdjacencyMap a"""  #109 (line in Coconut source)
    return reduce(connect, graphs, empty)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connects)  #108 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #113 (line in Coconut source)

@_coconut_tco  #113 (line in Coconut source)
def fromAdjacencySets(sets: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_7, T.AbstractSet[_coconut_typevar_A_7]])]) -> AdjacencyMap[_coconut_typevar_A_7]:  #113 (line in Coconut source)
    """fromAdjacencySets :: Ord a => [(a, Set a)] -> AdjacencyMap a"""  #114 (line in Coconut source)
    from_each = _grouped(sets)  #115 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(frozendict.fromkeys(flatten(from_each.values()), _coconut.frozenset()) | from_each)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromAdjacencySets)  #113 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #119 (line in Coconut source)

def isSubgraphOf(x: AdjacencyMap[_coconut_typevar_A_8], y: AdjacencyMap[_coconut_typevar_A_8]) -> bool:  #119 (line in Coconut source)
    """isSubgraphOf :: Ord a => AdjacencyMap a -> AdjacencyMap a -> Bool"""  #120 (line in Coconut source)
    return all((v in y.adjacencyMap and vs <= y.adjacencyMap[v] for v, vs in x.adjacencyMap.items()))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubgraphOf)  #119 (line in Coconut source)


def isEmpty(g: AdjacencyMap[T.Any]) -> bool:  #124 (line in Coconut source)
    """isEmpty :: AdjacencyMap a -> Bool"""  #125 (line in Coconut source)
    return not g.adjacencyMap  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmpty)  #124 (line in Coconut source)


def hasVertex(x: T.Any, g: AdjacencyMap[T.Any]) -> bool:  #129 (line in Coconut source)
    """hasVertex :: Ord a => a -> AdjacencyMap a -> Bool"""  #130 (line in Coconut source)
    return x in g.adjacencyMap  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasVertex)  #129 (line in Coconut source)


def hasEdge(x: T.Any, y: T.Any, g: AdjacencyMap[T.Any]) -> bool:  #134 (line in Coconut source)
    """hasEdge :: Ord a => a -> a -> AdjacencyMap a -> Bool"""  #135 (line in Coconut source)
    return y in postSet(x, g)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasEdge)  #134 (line in Coconut source)


def vertexCount(g: AdjacencyMap[T.Any]) -> int:  #139 (line in Coconut source)
    """vertexCount :: AdjacencyMap a -> Int"""  #140 (line in Coconut source)
    return len(g.adjacencyMap)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexCount)  #139 (line in Coconut source)


def edgeCount(g: AdjacencyMap[T.Any]) -> int:  #144 (line in Coconut source)
    """edgeCount :: AdjacencyMap a -> Int"""  #145 (line in Coconut source)
    return sum(map(len, g.adjacencyMap.values()))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeCount)  #144 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #149 (line in Coconut source)

def vertexList(g: AdjacencyMap[_coconut_typevar_A_9]) -> T.List[_coconut_typevar_A_9]:  #149 (line in Coconut source)
    """vertexList :: AdjacencyMap a -> [a] -- in order"""  #150 (line in Coconut source)
    return sorted(g.adjacencyMap)  # type: ignore  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexList)  #149 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #154 (line in Coconut source)

def edgeList(g: AdjacencyMap[_coconut_typevar_A_10]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_10, _coconut_typevar_A_10])]:  #154 (line in Coconut source)
    """edgeList :: AdjacencyMap a -> [(a, a)] -- in order"""  #155 (line in Coconut source)
    return [(x, y) for x in vertexList(g) for y in sorted(g.adjacencyMap[x])]  # type: ignore  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeList)  #154 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #159 (line in Coconut source)

def adjacencyList(g: AdjacencyMap[_coconut_typevar_A_11]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_11, T.List[_coconut_typevar_A_11]])]:  #159 (line in Coconut source)
    """adjacencyList :: AdjacencyMap a -> [(a, [a])]"""  #160 (line in Coconut source)
    return [(x, sorted(g.adjacencyMap[x])) for x in vertexList(g)]  # type: ignore  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjacencyList)  #159 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #164 (line in Coconut source)

def vertexSet(g: AdjacencyMap[_coconut_typevar_A_12]) -> T.FrozenSet[_coconut_typevar_A_12]:  #164 (line in Coconut source)
    """vertexSet :: AdjacencyMap a -> Set a"""  #165 (line in Coconut source)
    return frozenset(g.adjacencyMap)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexSet)  #164 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #169 (line in Coconut source)

def edgeSet(g: AdjacencyMap[_coconut_typevar_A_13]) -> T.FrozenSet[(_coconut.typing.Tuple[_coconut_typevar_A_13, _coconut_typevar_A_13])]:  #169 (line in Coconut source)
    """edgeSet :: Eq a => AdjacencyMap a -> Set (a, a)"""  #170 (line in Coconut source)
    return frozenset(((x, y) for x, ys in g.adjacencyMap.items() for y in ys))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeSet)  #169 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #174 (line in Coconut source)

def preSet(x: _coconut_typevar_A_14, g: AdjacencyMap[_coconut_typevar_A_14]) -> T.FrozenSet[_coconut_typevar_A_14]:  #174 (line in Coconut source)
    """preSet :: Ord a => a -> AdjacencyMap a -> Set a -- the vertices with an edge to this one"""  #175 (line in Coconut source)
    return frozenset((v for v, vs in g.adjacencyMap.items() if x in vs))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preSet)  #174 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #179 (line in Coconut source)

@_coconut_tco  #179 (line in Coconut source)
def postSet(x: _coconut_typevar_A_15, g: AdjacencyMap[_coconut_typevar_A_15]) -> T.FrozenSet[_coconut_typevar_A_15]:  #179 (line in Coconut source)
    """postSet :: Ord a => a -> AdjacencyMap a -> Set a -- the vertices that this one has an edge to"""  #180 (line in Coconut source)
    return _coconut_tail_call_of(g.adjacencyMap.get)(x, _coconut.frozenset())  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postSet)  #179 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #184 (line in Coconut source)

@_coconut_tco  #184 (line in Coconut source)
def path(xs: _coconut.typing.Iterable[_coconut_typevar_A_16]) -> AdjacencyMap[_coconut_typevar_A_16]:  #184 (line in Coconut source)
    """path :: Ord a => [a] -> AdjacencyMap a"""  #185 (line in Coconut source)
    items = list(xs)  #186 (line in Coconut source)
    if len(items) < 2:  #187 (line in Coconut source)
        return _coconut_tail_call_of(vertices)(items)  #187 (line in Coconut source)
    return _coconut_tail_call_of(edges)(zip(items, items[1:]))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(path)  #184 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #190 (line in Coconut source)

@_coconut_tco  #190 (line in Coconut source)
def circuit(xs: _coconut.typing.Iterable[_coconut_typevar_A_17]) -> AdjacencyMap[_coconut_typevar_A_17]:  #190 (line in Coconut source)
    """circuit :: Ord a => [a] -> AdjacencyMap a"""  #191 (line in Coconut source)
    items = list(xs)  #192 (line in Coconut source)
    return _coconut_tail_call_of(path)(items + items[:1])  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(circuit)  #190 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #196 (line in Coconut source)

@_coconut_tco  #196 (line in Coconut source)
def clique(xs: _coconut.typing.Iterable[_coconut_typevar_A_18]) -> AdjacencyMap[_coconut_typevar_A_18]:  #196 (line in Coconut source)
    """clique :: Ord a => [a] -> AdjacencyMap a -- with an edge from each vertex to all of those after it"""  #197 (line in Coconut source)
    items = list(xs)  #198 (line in Coconut source)
    after = (  #199 (line in Coconut source)
        (reversed)(  #202 (line in Coconut source)
        (list)(  #201 (line in Coconut source)
        scan(lambda later, x: later | _coconut.frozenset([x]), reversed(items), _coconut.frozenset()))))  #200 (line in Coconut source)
    return _coconut_tail_call_of(fromAdjacencySets)(zip(items, _coconut_iter_getitem(after, _coconut.slice(1, None))))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clique)  #196 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #207 (line in Coconut source)

@_coconut_tco  #207 (line in Coconut source)
def biclique(xs: _coconut.typing.Iterable[_coconut_typevar_A_19], ys: _coconut.typing.Iterable[_coconut_typevar_A_19]) -> AdjacencyMap[_coconut_typevar_A_19]:  #207 (line in Coconut source)
    """biclique :: Ord a => [a] -> [a] -> AdjacencyMap a -- with an edge from each of xs to each of ys"""  #208 (line in Coconut source)
    return _coconut_tail_call_of(connect)(vertices(xs), vertices(ys))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biclique)  #207 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #212 (line in Coconut source)

@_coconut_tco  #212 (line in Coconut source)
def star(x: _coconut_typevar_A_20, ys: _coconut.typing.Iterable[_coconut_typevar_A_20]) -> AdjacencyMap[_coconut_typevar_A_20]:  #212 (line in Coconut source)
    """star :: Ord a => a -> [a] -> AdjacencyMap a -- with an edge from x to each of ys"""  #213 (line in Coconut source)
    return _coconut_tail_call_of(stars)([(x, ys),])  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(star)  #212 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #217 (line in Coconut source)

@_coconut_tco  #217 (line in Coconut source)
def stars(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_21, _coconut.typing.Iterable[_coconut_typevar_A_21]])]) -> AdjacencyMap[_coconut_typevar_A_21]:  #217 (line in Coconut source)
    """stars :: Ord a => [(a, [a])] -> AdjacencyMap a -- the opposite of adjacencyList"""  #218 (line in Coconut source)
    return _coconut_tail_call_of(fromAdjacencySets)(((x, frozenset(ys)) for x, ys in xs))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stars)  #217 (line in Coconut source)


def _tree_edges(trees: T.List[Node[T.Any]]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.List[T.Any]])]:  #222 (line in Coconut source)
    """Every node of these trees, with what's right below it, however deep they are."""  #223 (line in Coconut source)
    return (map)(  #224 (line in Coconut source)
        lambda t: (t.rootLabel, [below.rootLabel for below in t.subForest]),  #225 (line in Coconut source)
        flatten(takewhile(bool, iterate(lambda level: [t for above in level for t in above.subForest], trees))))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tree_edges)  #222 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #229 (line in Coconut source)

@_coconut_tco  #229 (line in Coconut source)
def tree(t: Node[_coconut_typevar_A_22]) -> AdjacencyMap[_coconut_typevar_A_22]:  #229 (line in Coconut source)
    """tree :: Ord a => Tree a -> AdjacencyMap a"""  #230 (line in Coconut source)
    return _coconut_tail_call_of(forest)([t,])  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tree)  #229 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #234 (line in Coconut source)

@_coconut_tco  #234 (line in Coconut source)
def forest(trees: _coconut.typing.Iterable[Node[_coconut_typevar_A_23]]) -> AdjacencyMap[_coconut_typevar_A_23]:  #234 (line in Coconut source)
    """forest :: Ord a => Forest a -> AdjacencyMap a"""  #235 (line in Coconut source)
    return _coconut_tail_call_of(stars)(_tree_edges(list(trees)))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forest)  #234 (line in Coconut source)


_coconut_typevar_G_3 = _coconut.typing.TypeVar("_coconut_typevar_G_3", bound='AdjacencyMap[T.Any]', infer_variance=True)  #239 (line in Coconut source)

@_coconut_tco  #239 (line in Coconut source)
def removeVertex(x: T.Any, g: _coconut_typevar_G_3) -> _coconut_typevar_G_3:  #239 (line in Coconut source)
    """removeVertex :: Ord a => a -> AdjacencyMap a -> AdjacencyMap a"""  #240 (line in Coconut source)
    return _coconut_tail_call_of(_like)(g, {v: vs - _coconut.frozenset([x]) for v, vs in g.adjacencyMap.items() if v != x})  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeVertex)  #239 (line in Coconut source)


_coconut_typevar_G_4 = _coconut.typing.TypeVar("_coconut_typevar_G_4", bound='AdjacencyMap[T.Any]', infer_variance=True)  #244 (line in Coconut source)

@_coconut_tco  #244 (line in Coconut source)
def removeEdge(x: T.Any, y: T.Any, g: _coconut_typevar_G_4) -> _coconut_typevar_G_4:  #244 (line in Coconut source)
    """removeEdge :: Ord a => a -> a -> AdjacencyMap a -> AdjacencyMap a"""  #245 (line in Coconut source)
    if x in g.adjacencyMap:  #246 (line in Coconut source)
        return _coconut_tail_call_of(_like)(g, g.adjacencyMap | {x: postSet(x, g) - _coconut.frozenset([y])})  #246 (line in Coconut source)
    return g  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeEdge)  #244 (line in Coconut source)


_coconut_typevar_G_5 = _coconut.typing.TypeVar("_coconut_typevar_G_5", bound='AdjacencyMap[T.Any]', infer_variance=True)  #249 (line in Coconut source)

@_coconut_tco  #249 (line in Coconut source)
def replaceVertex(x: T.Any, y: T.Any, g: _coconut_typevar_G_5) -> _coconut_typevar_G_5:  #249 (line in Coconut source)
    """replaceVertex :: Ord a => a -> a -> AdjacencyMap a -> AdjacencyMap a -- x by y"""  #250 (line in Coconut source)
    return _coconut_tail_call_of(mergeVertices)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), y, g)  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceVertex)  #249 (line in Coconut source)


_coconut_typevar_G_6 = _coconut.typing.TypeVar("_coconut_typevar_G_6", bound='AdjacencyMap[T.Any]', infer_variance=True)  #254 (line in Coconut source)

@_coconut_tco  #254 (line in Coconut source)
def mergeVertices(pred: _coconut.typing.Callable[[T.Any], bool], y: T.Any, g: _coconut_typevar_G_6) -> _coconut_typevar_G_6:  #254 (line in Coconut source)
    """mergeVertices :: Ord a => (a -> Bool) -> a -> AdjacencyMap a -> AdjacencyMap a -- those that satisfy it into y"""  #255 (line in Coconut source)
    return _coconut_tail_call_of(_mapped)(lambda x: y if pred(x) else x, g)  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeVertices)  #254 (line in Coconut source)


_coconut_typevar_G_7 = _coconut.typing.TypeVar("_coconut_typevar_G_7", bound='AdjacencyMap[T.Any]', infer_variance=True)  #259 (line in Coconut source)

@_coconut_tco  #259 (line in Coconut source)
def transpose(g: _coconut_typevar_G_7) -> _coconut_typevar_G_7:  #259 (line in Coconut source)
    """transpose :: Ord a => AdjacencyMap a -> AdjacencyMap a -- with every edge the other way"""  #260 (line in Coconut source)
    return _coconut_tail_call_of(_like)(g, frozendict.fromkeys(g.adjacencyMap, _coconut.frozenset()) | {  #261 (line in Coconut source)
        y: frozenset(xs)  #262 (line in Coconut source)
        for y, xs in collectby(_coconut.operator.itemgetter((1)), ((x, y) for x, ys in g.adjacencyMap.items() for y in ys), _coconut.operator.itemgetter((0))).items()})  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transpose)  #259 (line in Coconut source)


_coconut_typevar_G_8 = _coconut.typing.TypeVar("_coconut_typevar_G_8", bound='AdjacencyMap[T.Any]', infer_variance=True)  #267 (line in Coconut source)

@_coconut_tco  #267 (line in Coconut source)
def _mapped(func: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut_typevar_G_8) -> _coconut_typevar_G_8:  #267 (line in Coconut source)
    return _coconut_tail_call_of(_like)(g, _grouped(((func(x), _coconut.frozenset([*map(func, ys)])) for x, ys in g.adjacencyMap.items())))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapped)  #267 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #271 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #271 (line in Coconut source)

@_coconut_tco  #271 (line in Coconut source)
def gmap(func: _coconut.typing.Callable[[_coconut_typevar_A_24], _coconut_typevar_B_1], g: AdjacencyMap[_coconut_typevar_A_24]) -> AdjacencyMap[_coconut_typevar_B_1]:  #271 (line in Coconut source)
    """gmap :: (Ord a, Ord b) => (a -> b) -> AdjacencyMap a -> AdjacencyMap b"""  #272 (line in Coconut source)
    return _coconut_tail_call_of(_mapped)(func, g)  # type: ignore  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gmap)  #271 (line in Coconut source)


_coconut_typevar_G_9 = _coconut.typing.TypeVar("_coconut_typevar_G_9", bound='AdjacencyMap[T.Any]', infer_variance=True)  #276 (line in Coconut source)

@_coconut_tco  #276 (line in Coconut source)
def induce(pred: _coconut.typing.Callable[[T.Any], bool], g: _coconut_typevar_G_9) -> _coconut_typevar_G_9:  #276 (line in Coconut source)
    """induce :: (a -> Bool) -> AdjacencyMap a -> AdjacencyMap a -- only the vertices that satisfy it"""  #277 (line in Coconut source)
    return _coconut_tail_call_of(_like)(g, {x: _coconut.frozenset([*filter(pred, ys)]) for x, ys in g.adjacencyMap.items() if pred(x)})  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(induce)  #276 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #281 (line in Coconut source)

@_coconut_tco  #281 (line in Coconut source)
def induceJust(g: AdjacencyMap[Maybe[_coconut_typevar_A_25]]) -> AdjacencyMap[_coconut_typevar_A_25]:  #281 (line in Coconut source)
    """induceJust :: Ord a => AdjacencyMap (Maybe a) -> AdjacencyMap a"""  #282 (line in Coconut source)
    return _coconut_tail_call_of(gmap)(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), induce(_coconut_complex_partial(isinstance, {1: Just}, 2, ()), g))  # type: ignore  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(induceJust)  #281 (line in Coconut source)


_coconut_typevar_G_10 = _coconut.typing.TypeVar("_coconut_typevar_G_10", bound='AdjacencyMap[T.Any]', infer_variance=True)  #286 (line in Coconut source)

@_coconut_tco  #286 (line in Coconut source)
def compose(x: _coconut_typevar_G_10, y: _coconut_typevar_G_10) -> _coconut_typevar_G_10:  #286 (line in Coconut source)
    """
    compose :: Ord a => AdjacencyMap a -> AdjacencyMap a -> AdjacencyMap a
    -- an edge from u to w for each from u to v in x and from v to w in y
    """  #290 (line in Coconut source)
    found = [(u, frozenset().union(*(postSet(v, y) for v in vs))) for u, vs in x.adjacencyMap.items()]  #291 (line in Coconut source)
    return _coconut_tail_call_of(_like)(x, fromAdjacencySets(((u, ws) for u, ws in found if ws)).adjacencyMap)  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compose)  #286 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #295 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #295 (line in Coconut source)

@_coconut_tco  #295 (line in Coconut source)
def box(x: AdjacencyMap[_coconut_typevar_A_26], y: AdjacencyMap[_coconut_typevar_B_2]) -> AdjacencyMap[(_coconut.typing.Tuple[_coconut_typevar_A_26, _coconut_typevar_B_2])]:  #295 (line in Coconut source)
    """
    box :: (Ord a, Ord b) => AdjacencyMap a -> AdjacencyMap b -> AdjacencyMap (a, b)
    -- their Cartesian product, so a box of two paths is a grid
    """  #299 (line in Coconut source)
    return _coconut_tail_call_of(_like)(x, {(a, b): _coconut.frozenset([*((a_, b) for a_ in as_)]) | _coconut.frozenset([*((a, b_) for b_ in bs)]) for a, as_ in x.adjacencyMap.items() for b, bs in y.adjacencyMap.items()})  # type: ignore  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(box)  #295 (line in Coconut source)


_coconut_typevar_G_11 = _coconut.typing.TypeVar("_coconut_typevar_G_11", bound='AdjacencyMap[T.Any]', infer_variance=True)  #306 (line in Coconut source)

@_coconut_tco  #306 (line in Coconut source)
def closure(g: _coconut_typevar_G_11) -> _coconut_typevar_G_11:  #306 (line in Coconut source)
    """closure :: Ord a => AdjacencyMap a -> AdjacencyMap a -- both reflexive and transitive"""  #307 (line in Coconut source)
    return _coconut_tail_call_of(reflexiveClosure)(transitiveClosure(g))  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closure)  #306 (line in Coconut source)


_coconut_typevar_G_12 = _coconut.typing.TypeVar("_coconut_typevar_G_12", bound='AdjacencyMap[T.Any]', infer_variance=True)  #311 (line in Coconut source)

@_coconut_tco  #311 (line in Coconut source)
def reflexiveClosure(g: _coconut_typevar_G_12) -> _coconut_typevar_G_12:  #311 (line in Coconut source)
    """reflexiveClosure :: Ord a => AdjacencyMap a -> AdjacencyMap a -- with an edge from every vertex to itself"""  #312 (line in Coconut source)
    return _coconut_tail_call_of(_like)(g, {x: ys | _coconut.frozenset([x]) for x, ys in g.adjacencyMap.items()})  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reflexiveClosure)  #311 (line in Coconut source)


_coconut_typevar_G_13 = _coconut.typing.TypeVar("_coconut_typevar_G_13", bound='AdjacencyMap[T.Any]', infer_variance=True)  #316 (line in Coconut source)

@_coconut_tco  #316 (line in Coconut source)
def symmetricClosure(g: _coconut_typevar_G_13) -> _coconut_typevar_G_13:  #316 (line in Coconut source)
    """symmetricClosure :: Ord a => AdjacencyMap a -> AdjacencyMap a -- with every edge in both directions"""  #317 (line in Coconut source)
    return _coconut_tail_call_of(overlay)(g, transpose(g))  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symmetricClosure)  #316 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #321 (line in Coconut source)

@_coconut_tco  #321 (line in Coconut source)
def _reached(g: AdjacencyMap[_coconut_typevar_A_27], found: T.FrozenSet[_coconut_typevar_A_27], new: T.FrozenSet[_coconut_typevar_A_27]) -> T.FrozenSet[_coconut_typevar_A_27]:  #321 (line in Coconut source)
    """Everything that there's a path to, going on from what's new."""  #322 (line in Coconut source)
    if not new:  #323 (line in Coconut source)
        return found  #324 (line in Coconut source)
    return _coconut_tail_call_of(_reached)(g, found | new, frozenset().union(*(g.adjacencyMap[x] for x in new)) - found - new)  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reached)  #321 (line in Coconut source)


_coconut_typevar_G_14 = _coconut.typing.TypeVar("_coconut_typevar_G_14", bound='AdjacencyMap[T.Any]', infer_variance=True)  #328 (line in Coconut source)

@_coconut_tco  #328 (line in Coconut source)
def transitiveClosure(g: _coconut_typevar_G_14) -> _coconut_typevar_G_14:  #328 (line in Coconut source)
    """transitiveClosure :: Ord a => AdjacencyMap a -> AdjacencyMap a -- with an edge wherever there's a path"""  #329 (line in Coconut source)
    return _coconut_tail_call_of(_like)(g, {x: _reached(g, _coconut.frozenset(), ys) for x, ys in g.adjacencyMap.items()})  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transitiveClosure)  #328 (line in Coconut source)


def consistent(g: AdjacencyMap[T.Any]) -> bool:  #333 (line in Coconut source)
    """
    consistent :: Ord a => AdjacencyMap a -> Bool
    -- whether every vertex that has an edge to it is a vertex, as is always so
    """  #337 (line in Coconut source)
    return _in_edges(g) <= vertexSet(g)  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(consistent)  #333 (line in Coconut source)


__all__ = [  #341 (line in Coconut source)
    "AdjacencyMap",  #342 (line in Coconut source)
    "empty",  #343 (line in Coconut source)
    "vertex",  #344 (line in Coconut source)
    "edge",  #345 (line in Coconut source)
    "overlay",  #346 (line in Coconut source)
    "connect",  #347 (line in Coconut source)
    "vertices",  #348 (line in Coconut source)
    "edges",  #349 (line in Coconut source)
    "overlays",  #350 (line in Coconut source)
    "connects",  #351 (line in Coconut source)
    "fromAdjacencySets",  #352 (line in Coconut source)
    "isSubgraphOf",  #353 (line in Coconut source)
    "isEmpty",  #354 (line in Coconut source)
    "hasVertex",  #355 (line in Coconut source)
    "hasEdge",  #356 (line in Coconut source)
    "vertexCount",  #357 (line in Coconut source)
    "edgeCount",  #358 (line in Coconut source)
    "vertexList",  #359 (line in Coconut source)
    "edgeList",  #360 (line in Coconut source)
    "adjacencyList",  #361 (line in Coconut source)
    "vertexSet",  #362 (line in Coconut source)
    "edgeSet",  #363 (line in Coconut source)
    "preSet",  #364 (line in Coconut source)
    "postSet",  #365 (line in Coconut source)
    "path",  #366 (line in Coconut source)
    "circuit",  #367 (line in Coconut source)
    "clique",  #368 (line in Coconut source)
    "biclique",  #369 (line in Coconut source)
    "star",  #370 (line in Coconut source)
    "stars",  #371 (line in Coconut source)
    "tree",  #372 (line in Coconut source)
    "forest",  #373 (line in Coconut source)
    "removeVertex",  #374 (line in Coconut source)
    "removeEdge",  #375 (line in Coconut source)
    "replaceVertex",  #376 (line in Coconut source)
    "mergeVertices",  #377 (line in Coconut source)
    "transpose",  #378 (line in Coconut source)
    "gmap",  #379 (line in Coconut source)
    "induce",  #380 (line in Coconut source)
    "induceJust",  #381 (line in Coconut source)
    "compose",  #382 (line in Coconut source)
    "box",  #383 (line in Coconut source)
    "closure",  #384 (line in Coconut source)
    "reflexiveClosure",  #385 (line in Coconut source)
    "symmetricClosure",  #386 (line in Coconut source)
    "transitiveClosure",  #387 (line in Coconut source)
    "consistent"]  #388 (line in Coconut source)
