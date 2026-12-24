#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x389be401

# Compiled with Coconut version 3.4.0-post_dev38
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
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #44 (line in Coconut source)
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
        return _coconut_tail_call_of(_like)(  #32 (line in Coconut source)
            self,  #33 (line in Coconut source)
            _unions([  #34 (line in Coconut source)
                    self,  #36 (line in Coconut source)
                    other,  #37 (line in Coconut source)
                    AdjacencyMap(frozendict.fromkeys(self.adjacencyMap, targets))]))  #38 (line in Coconut source)


    @staticmethod  #43 (line in Coconut source)
    @_coconut_tco  #44 (line in Coconut source)
    def __vertex__(x: _coconut_typevar_B_0) -> AdjacencyMap[_coconut_typevar_B_0]:  #44 (line in Coconut source)
        return _coconut_tail_call_of(vertex)(x)  #44 (line in Coconut source)


    @staticmethod  #46 (line in Coconut source)
    def __mempty__() -> AdjacencyMap[T.Any]:  #47 (line in Coconut source)
        return empty  #47 (line in Coconut source)


    @_coconut_tco  #49 (line in Coconut source)
    def __toAdjacencyMap__(self) -> AdjacencyMap[_coconut_typevar_A_0]:  #49 (line in Coconut source)
        return _coconut_tail_call_of(AdjacencyMap)(self.adjacencyMap)  #49 (line in Coconut source)


    def __orderKey__(self) -> T.Any:  #51 (line in Coconut source)
        return (vertexCount(self), vertexList(self), edgeCount(self), edgeList(self))  #52 (line in Coconut source)


    @_coconut_tco  #55 (line in Coconut source)
    def __showsPrec__(self, d: int) -> (_coconut.typing.Callable[[str], str]):  #55 (line in Coconut source)
        return _coconut_tail_call_of(showGraph)(  #56 (line in Coconut source)
            d,  #57 (line in Coconut source)
            ("vertex", "vertices", "edge", "edges"),  #58 (line in Coconut source)
            (vertexList(self), edgeList(self), _in_edges(self)))  #59 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('adjacencyMap',))  #56 (line in Coconut source)

_coconut_typevar_G_0 = _coconut.typing.TypeVar("_coconut_typevar_G_0", bound='AdjacencyMap[T.Any]', infer_variance=True)  #63 (line in Coconut source)

def _like(  #63 (line in Coconut source)
    g: _coconut_typevar_G_0,  #64 (line in Coconut source)
    sets: T.Mapping[T.Any, T.FrozenSet[T.Any]]) -> _coconut_typevar_G_0:  #65 (line in Coconut source)
    """A graph of the same type as another one."""  #67 (line in Coconut source)
    return makedata(type(g), frozendict(sets))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_like)  #63 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def _unions(graphs: _coconut.typing.Iterable[AdjacencyMap[T.Any]]) -> T.Mapping[T.Any, T.FrozenSet[T.Any]]:  #71 (line in Coconut source)
    return _coconut_tail_call_of(_grouped)(flatten((g.adjacencyMap.items() for g in graphs)))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unions)  #71 (line in Coconut source)


def _grouped(sets: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.AbstractSet[T.Any]])]) -> T.Mapping[T.Any, T.FrozenSet[T.Any]]:  #75 (line in Coconut source)
    """The union of all of the sets that are with each vertex."""  #76 (line in Coconut source)
    return {x: _coconut.frozenset().union(*found) for x, found in collectby(_coconut.operator.itemgetter((0)), sets, _coconut.operator.itemgetter((1))).items()}  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_grouped)  #75 (line in Coconut source)


def _in_edges(g: AdjacencyMap[T.Any]) -> T.Set[T.Any]:  #80 (line in Coconut source)
    return {*flatten(((_coconut_flatten(_coconut.next(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (x,), _coconut_eager_thunk(lambda: ys))) for x in (x,)))) for x, ys in g.adjacencyMap.items() if ys))}  #81 (line in Coconut source)


#: empty :: AdjacencyMap a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_edges)  #80 (line in Coconut source)


empty: AdjacencyMap[T.Any] = AdjacencyMap(_coconut_frozendict())  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #88 (line in Coconut source)

@_coconut_tco  #88 (line in Coconut source)
def vertex(x: _coconut_typevar_A_1) -> AdjacencyMap[_coconut_typevar_A_1]:  #88 (line in Coconut source)
    """vertex :: a -> AdjacencyMap a"""  #89 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(_coconut_frozendict({x: _coconut.frozenset()}))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertex)  #88 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #93 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def edge(x: _coconut_typevar_A_2, y: _coconut_typevar_A_2) -> AdjacencyMap[_coconut_typevar_A_2]:  #93 (line in Coconut source)
    """edge :: Ord a => a -> a -> AdjacencyMap a"""  #94 (line in Coconut source)
    return _coconut_tail_call_of(edges)([(x, y),])  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edge)  #93 (line in Coconut source)


_coconut_typevar_G_1 = _coconut.typing.TypeVar("_coconut_typevar_G_1", bound='AdjacencyMap[T.Any]', infer_variance=True)  #98 (line in Coconut source)

@_coconut_tco  #98 (line in Coconut source)
def overlay(x: _coconut_typevar_G_1, y: _coconut_typevar_G_1) -> _coconut_typevar_G_1:  #98 (line in Coconut source)
    """overlay :: Ord a => AdjacencyMap a -> AdjacencyMap a -> AdjacencyMap a -- the vertices and edges of both"""  #99 (line in Coconut source)
    return _coconut_tail_call_of(x.__overlay__)(y)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlay)  #98 (line in Coconut source)


_coconut_typevar_G_2 = _coconut.typing.TypeVar("_coconut_typevar_G_2", bound='AdjacencyMap[T.Any]', infer_variance=True)  #103 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
def connect(x: _coconut_typevar_G_2, y: _coconut_typevar_G_2) -> _coconut_typevar_G_2:  #103 (line in Coconut source)
    """
    connect :: Ord a => AdjacencyMap a -> AdjacencyMap a -> AdjacencyMap a
    -- the overlay of both, with an edge from every vertex of x to every one of y
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(x.__connect__)(y)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connect)  #103 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #111 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def vertices(xs: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> AdjacencyMap[_coconut_typevar_A_3]:  #111 (line in Coconut source)
    """vertices :: Ord a => [a] -> AdjacencyMap a"""  #112 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(frozendict.fromkeys(xs, _coconut.frozenset()))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertices)  #111 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #116 (line in Coconut source)

@_coconut_tco  #116 (line in Coconut source)
def edges(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_4, _coconut_typevar_A_4])]) -> AdjacencyMap[_coconut_typevar_A_4]:  #116 (line in Coconut source)
    """edges :: Ord a => [(a, a)] -> AdjacencyMap a"""  #117 (line in Coconut source)
    return _coconut_tail_call_of(fromAdjacencySets)(((x, frozenset(ys)) for x, ys in collectby(_coconut.operator.itemgetter((0)), xs, _coconut.operator.itemgetter((1))).items()))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edges)  #116 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #121 (line in Coconut source)

@_coconut_tco  #121 (line in Coconut source)
def overlays(graphs: _coconut.typing.Iterable[AdjacencyMap[_coconut_typevar_A_5]]) -> AdjacencyMap[_coconut_typevar_A_5]:  #121 (line in Coconut source)
    """overlays :: Ord a => [AdjacencyMap a] -> AdjacencyMap a"""  #122 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(frozendict(_unions(graphs)))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlays)  #121 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #126 (line in Coconut source)

def connects(graphs: _coconut.typing.Iterable[AdjacencyMap[_coconut_typevar_A_6]]) -> AdjacencyMap[_coconut_typevar_A_6]:  #126 (line in Coconut source)
    """connects :: Ord a => [AdjacencyMap a] -> AdjacencyMap a"""  #127 (line in Coconut source)
    return reduce(connect, graphs, empty)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connects)  #126 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #131 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def fromAdjacencySets(sets: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_7, T.AbstractSet[_coconut_typevar_A_7]])]) -> AdjacencyMap[_coconut_typevar_A_7]:  #131 (line in Coconut source)
    """fromAdjacencySets :: Ord a => [(a, Set a)] -> AdjacencyMap a"""  #132 (line in Coconut source)
    from_each = _grouped(sets)  #133 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(  #134 (line in Coconut source)
        frozendict.fromkeys(flatten(from_each.values()), _coconut.frozenset()) | from_each)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromAdjacencySets)  #131 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #139 (line in Coconut source)

def isSubgraphOf(x: AdjacencyMap[_coconut_typevar_A_8], y: AdjacencyMap[_coconut_typevar_A_8]) -> bool:  #139 (line in Coconut source)
    """isSubgraphOf :: Ord a => AdjacencyMap a -> AdjacencyMap a -> Bool"""  #140 (line in Coconut source)
    return all(  #141 (line in Coconut source)
        (v in y.adjacencyMap and vs <= y.adjacencyMap[v]  #142 (line in Coconut source)
        for v, vs in x.adjacencyMap.items()))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubgraphOf)  #139 (line in Coconut source)


def isEmpty(g: AdjacencyMap[T.Any]) -> bool:  #147 (line in Coconut source)
    """isEmpty :: AdjacencyMap a -> Bool"""  #148 (line in Coconut source)
    return not g.adjacencyMap  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmpty)  #147 (line in Coconut source)


def hasVertex(x: T.Any, g: AdjacencyMap[T.Any]) -> bool:  #152 (line in Coconut source)
    """hasVertex :: Ord a => a -> AdjacencyMap a -> Bool"""  #153 (line in Coconut source)
    return x in g.adjacencyMap  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasVertex)  #152 (line in Coconut source)


def hasEdge(x: T.Any, y: T.Any, g: AdjacencyMap[T.Any]) -> bool:  #157 (line in Coconut source)
    """hasEdge :: Ord a => a -> a -> AdjacencyMap a -> Bool"""  #158 (line in Coconut source)
    return y in postSet(x, g)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasEdge)  #157 (line in Coconut source)


def vertexCount(g: AdjacencyMap[T.Any]) -> int:  #162 (line in Coconut source)
    """vertexCount :: AdjacencyMap a -> Int"""  #163 (line in Coconut source)
    return len(g.adjacencyMap)  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexCount)  #162 (line in Coconut source)


def edgeCount(g: AdjacencyMap[T.Any]) -> int:  #167 (line in Coconut source)
    """edgeCount :: AdjacencyMap a -> Int"""  #168 (line in Coconut source)
    return sum(map(len, g.adjacencyMap.values()))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeCount)  #167 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #172 (line in Coconut source)

def vertexList(g: AdjacencyMap[_coconut_typevar_A_9]) -> T.List[_coconut_typevar_A_9]:  #172 (line in Coconut source)
    """vertexList :: AdjacencyMap a -> [a] -- in order"""  #173 (line in Coconut source)
    return sorted(g.adjacencyMap)  # type: ignore  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexList)  #172 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #177 (line in Coconut source)

def edgeList(g: AdjacencyMap[_coconut_typevar_A_10]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_10, _coconut_typevar_A_10])]:  #177 (line in Coconut source)
    """edgeList :: AdjacencyMap a -> [(a, a)] -- in order"""  #178 (line in Coconut source)
    return [(x, y) for x in vertexList(g) for y in sorted(g.adjacencyMap[x])]  # type: ignore  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeList)  #177 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #182 (line in Coconut source)

def adjacencyList(g: AdjacencyMap[_coconut_typevar_A_11]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_11, T.List[_coconut_typevar_A_11]])]:  #182 (line in Coconut source)
    """adjacencyList :: AdjacencyMap a -> [(a, [a])]"""  #183 (line in Coconut source)
    return [(x, sorted(g.adjacencyMap[x])) for x in vertexList(g)]  # type: ignore  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjacencyList)  #182 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #187 (line in Coconut source)

def vertexSet(g: AdjacencyMap[_coconut_typevar_A_12]) -> T.FrozenSet[_coconut_typevar_A_12]:  #187 (line in Coconut source)
    """vertexSet :: AdjacencyMap a -> Set a"""  #188 (line in Coconut source)
    return frozenset(g.adjacencyMap)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexSet)  #187 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #192 (line in Coconut source)

def edgeSet(g: AdjacencyMap[_coconut_typevar_A_13]) -> T.FrozenSet[(_coconut.typing.Tuple[_coconut_typevar_A_13, _coconut_typevar_A_13])]:  #192 (line in Coconut source)
    """edgeSet :: Eq a => AdjacencyMap a -> Set (a, a)"""  #193 (line in Coconut source)
    return frozenset(((x, y) for x, ys in g.adjacencyMap.items() for y in ys))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeSet)  #192 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #197 (line in Coconut source)

def preSet(x: _coconut_typevar_A_14, g: AdjacencyMap[_coconut_typevar_A_14]) -> T.FrozenSet[_coconut_typevar_A_14]:  #197 (line in Coconut source)
    """preSet :: Ord a => a -> AdjacencyMap a -> Set a -- the vertices with an edge to this one"""  #198 (line in Coconut source)
    return frozenset((v for v, vs in g.adjacencyMap.items() if x in vs))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preSet)  #197 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #202 (line in Coconut source)

@_coconut_tco  #202 (line in Coconut source)
def postSet(x: _coconut_typevar_A_15, g: AdjacencyMap[_coconut_typevar_A_15]) -> T.FrozenSet[_coconut_typevar_A_15]:  #202 (line in Coconut source)
    """postSet :: Ord a => a -> AdjacencyMap a -> Set a -- the vertices that this one has an edge to"""  #203 (line in Coconut source)
    return _coconut_tail_call_of(g.adjacencyMap.get)(x, _coconut.frozenset())  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postSet)  #202 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #207 (line in Coconut source)

@_coconut_tco  #207 (line in Coconut source)
def path(xs: _coconut.typing.Iterable[_coconut_typevar_A_16]) -> AdjacencyMap[_coconut_typevar_A_16]:  #207 (line in Coconut source)
    """path :: Ord a => [a] -> AdjacencyMap a"""  #208 (line in Coconut source)
    items = list(xs)  #209 (line in Coconut source)
    if len(items) < 2:  #210 (line in Coconut source)
        return _coconut_tail_call_of(vertices)(items)  #210 (line in Coconut source)
    return _coconut_tail_call_of(edges)(zip(items, items[1:]))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(path)  #207 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #213 (line in Coconut source)

@_coconut_tco  #213 (line in Coconut source)
def circuit(xs: _coconut.typing.Iterable[_coconut_typevar_A_17]) -> AdjacencyMap[_coconut_typevar_A_17]:  #213 (line in Coconut source)
    """circuit :: Ord a => [a] -> AdjacencyMap a"""  #214 (line in Coconut source)
    items = list(xs)  #215 (line in Coconut source)
    return _coconut_tail_call_of(path)(items + items[:1])  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(circuit)  #213 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #219 (line in Coconut source)

@_coconut_tco  #219 (line in Coconut source)
def clique(xs: _coconut.typing.Iterable[_coconut_typevar_A_18]) -> AdjacencyMap[_coconut_typevar_A_18]:  #219 (line in Coconut source)
    """clique :: Ord a => [a] -> AdjacencyMap a -- with an edge from each vertex to all of those after it"""  #220 (line in Coconut source)
    items = list(xs)  #221 (line in Coconut source)
    after = (  #222 (line in Coconut source)
        (reversed)(  #225 (line in Coconut source)
        (list)(  #224 (line in Coconut source)
        scan(lambda later, x: later | _coconut.frozenset([x]), reversed(items), _coconut.frozenset()))))  #223 (line in Coconut source)
    return _coconut_tail_call_of(fromAdjacencySets)(zip(items, _coconut_iter_getitem(after, _coconut.slice(1, None))))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clique)  #219 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #230 (line in Coconut source)

@_coconut_tco  #230 (line in Coconut source)
def biclique(xs: _coconut.typing.Iterable[_coconut_typevar_A_19], ys: _coconut.typing.Iterable[_coconut_typevar_A_19]) -> AdjacencyMap[_coconut_typevar_A_19]:  #230 (line in Coconut source)
    """biclique :: Ord a => [a] -> [a] -> AdjacencyMap a -- with an edge from each of xs to each of ys"""  #231 (line in Coconut source)
    return _coconut_tail_call_of(connect)(vertices(xs), vertices(ys))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biclique)  #230 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #235 (line in Coconut source)

@_coconut_tco  #235 (line in Coconut source)
def star(x: _coconut_typevar_A_20, ys: _coconut.typing.Iterable[_coconut_typevar_A_20]) -> AdjacencyMap[_coconut_typevar_A_20]:  #235 (line in Coconut source)
    """star :: Ord a => a -> [a] -> AdjacencyMap a -- with an edge from x to each of ys"""  #236 (line in Coconut source)
    return _coconut_tail_call_of(stars)([(x, ys),])  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(star)  #235 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #240 (line in Coconut source)

@_coconut_tco  #240 (line in Coconut source)
def stars(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_21, _coconut.typing.Iterable[_coconut_typevar_A_21]])]) -> AdjacencyMap[_coconut_typevar_A_21]:  #240 (line in Coconut source)
    """stars :: Ord a => [(a, [a])] -> AdjacencyMap a -- the opposite of adjacencyList"""  #241 (line in Coconut source)
    return _coconut_tail_call_of(fromAdjacencySets)(((x, frozenset(ys)) for x, ys in xs))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stars)  #240 (line in Coconut source)


def _tree_edges(trees: T.List[Node[T.Any]]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.List[T.Any]])]:  #245 (line in Coconut source)
    """Every node of these trees, with what's right below it, however deep they are."""  #246 (line in Coconut source)
    return (map)(  #247 (line in Coconut source)
        lambda t: (t.rootLabel, [below.rootLabel for below in t.subForest]),  #248 (line in Coconut source)
        flatten(takewhile(bool, iterate(lambda level: [t for above in level for t in above.subForest], trees))))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tree_edges)  #245 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #252 (line in Coconut source)

@_coconut_tco  #252 (line in Coconut source)
def tree(t: Node[_coconut_typevar_A_22]) -> AdjacencyMap[_coconut_typevar_A_22]:  #252 (line in Coconut source)
    """tree :: Ord a => Tree a -> AdjacencyMap a"""  #253 (line in Coconut source)
    return _coconut_tail_call_of(forest)([t,])  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tree)  #252 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #257 (line in Coconut source)

@_coconut_tco  #257 (line in Coconut source)
def forest(trees: _coconut.typing.Iterable[Node[_coconut_typevar_A_23]]) -> AdjacencyMap[_coconut_typevar_A_23]:  #257 (line in Coconut source)
    """forest :: Ord a => Forest a -> AdjacencyMap a"""  #258 (line in Coconut source)
    return _coconut_tail_call_of(stars)(_tree_edges(list(trees)))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forest)  #257 (line in Coconut source)


_coconut_typevar_G_3 = _coconut.typing.TypeVar("_coconut_typevar_G_3", bound='AdjacencyMap[T.Any]', infer_variance=True)  #262 (line in Coconut source)

@_coconut_tco  #262 (line in Coconut source)
def removeVertex(x: T.Any, g: _coconut_typevar_G_3) -> _coconut_typevar_G_3:  #262 (line in Coconut source)
    """removeVertex :: Ord a => a -> AdjacencyMap a -> AdjacencyMap a"""  #263 (line in Coconut source)
    return _coconut_tail_call_of(_like)(g, {v: vs - _coconut.frozenset([x]) for v, vs in g.adjacencyMap.items() if v != x})  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeVertex)  #262 (line in Coconut source)


_coconut_typevar_G_4 = _coconut.typing.TypeVar("_coconut_typevar_G_4", bound='AdjacencyMap[T.Any]', infer_variance=True)  #267 (line in Coconut source)

@_coconut_tco  #267 (line in Coconut source)
def removeEdge(x: T.Any, y: T.Any, g: _coconut_typevar_G_4) -> _coconut_typevar_G_4:  #267 (line in Coconut source)
    """removeEdge :: Ord a => a -> a -> AdjacencyMap a -> AdjacencyMap a"""  #268 (line in Coconut source)
    if x in g.adjacencyMap:  #269 (line in Coconut source)
        return _coconut_tail_call_of(_like)(g, g.adjacencyMap | {x: postSet(x, g) - _coconut.frozenset([y])})  #269 (line in Coconut source)
    return g  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeEdge)  #267 (line in Coconut source)


_coconut_typevar_G_5 = _coconut.typing.TypeVar("_coconut_typevar_G_5", bound='AdjacencyMap[T.Any]', infer_variance=True)  #272 (line in Coconut source)

@_coconut_tco  #272 (line in Coconut source)
def replaceVertex(x: T.Any, y: T.Any, g: _coconut_typevar_G_5) -> _coconut_typevar_G_5:  #272 (line in Coconut source)
    """replaceVertex :: Ord a => a -> a -> AdjacencyMap a -> AdjacencyMap a -- x by y"""  #273 (line in Coconut source)
    return _coconut_tail_call_of(mergeVertices)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), y, g)  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceVertex)  #272 (line in Coconut source)


_coconut_typevar_G_6 = _coconut.typing.TypeVar("_coconut_typevar_G_6", bound='AdjacencyMap[T.Any]', infer_variance=True)  #277 (line in Coconut source)

@_coconut_tco  #277 (line in Coconut source)
def mergeVertices(pred: _coconut.typing.Callable[[T.Any], bool], y: T.Any, g: _coconut_typevar_G_6) -> _coconut_typevar_G_6:  #277 (line in Coconut source)
    """mergeVertices :: Ord a => (a -> Bool) -> a -> AdjacencyMap a -> AdjacencyMap a -- those that satisfy it into y"""  #278 (line in Coconut source)
    return _coconut_tail_call_of(_mapped)(lambda x: y if pred(x) else x, g)  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeVertices)  #277 (line in Coconut source)


_coconut_typevar_G_7 = _coconut.typing.TypeVar("_coconut_typevar_G_7", bound='AdjacencyMap[T.Any]', infer_variance=True)  #282 (line in Coconut source)

@_coconut_tco  #282 (line in Coconut source)
def transpose(g: _coconut_typevar_G_7) -> _coconut_typevar_G_7:  #282 (line in Coconut source)
    """transpose :: Ord a => AdjacencyMap a -> AdjacencyMap a -- with every edge the other way"""  #283 (line in Coconut source)
    return _coconut_tail_call_of(_like)(g, frozendict.fromkeys(g.adjacencyMap, _coconut.frozenset()) | {  #284 (line in Coconut source)
        y: frozenset(xs)  #285 (line in Coconut source)
        for y,  #286 (line in Coconut source)
        xs in collectby(  #287 (line in Coconut source)
            _coconut.operator.itemgetter((1)), ((x, y) for x, ys in g.adjacencyMap.items() for y in ys), _coconut.operator.itemgetter((0))  #288 (line in Coconut source)
        ).items()})  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transpose)  #282 (line in Coconut source)


_coconut_typevar_G_8 = _coconut.typing.TypeVar("_coconut_typevar_G_8", bound='AdjacencyMap[T.Any]', infer_variance=True)  #293 (line in Coconut source)

@_coconut_tco  #293 (line in Coconut source)
def _mapped(func: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut_typevar_G_8) -> _coconut_typevar_G_8:  #293 (line in Coconut source)
    return _coconut_tail_call_of(_like)(g, _grouped(((func(x), _coconut.frozenset([*map(func, ys)])) for x, ys in g.adjacencyMap.items())))  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapped)  #293 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #297 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #297 (line in Coconut source)

@_coconut_tco  #297 (line in Coconut source)
def gmap(func: _coconut.typing.Callable[[_coconut_typevar_A_24], _coconut_typevar_B_1], g: AdjacencyMap[_coconut_typevar_A_24]) -> AdjacencyMap[_coconut_typevar_B_1]:  #297 (line in Coconut source)
    """gmap :: (Ord a, Ord b) => (a -> b) -> AdjacencyMap a -> AdjacencyMap b"""  #298 (line in Coconut source)
    return _coconut_tail_call_of(_mapped)(func, g)  # type: ignore  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gmap)  #297 (line in Coconut source)


_coconut_typevar_G_9 = _coconut.typing.TypeVar("_coconut_typevar_G_9", bound='AdjacencyMap[T.Any]', infer_variance=True)  #302 (line in Coconut source)

@_coconut_tco  #302 (line in Coconut source)
def induce(pred: _coconut.typing.Callable[[T.Any], bool], g: _coconut_typevar_G_9) -> _coconut_typevar_G_9:  #302 (line in Coconut source)
    """induce :: (a -> Bool) -> AdjacencyMap a -> AdjacencyMap a -- only the vertices that satisfy it"""  #303 (line in Coconut source)
    return _coconut_tail_call_of(_like)(g, {x: _coconut.frozenset([*filter(pred, ys)]) for x, ys in g.adjacencyMap.items() if pred(x)})  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(induce)  #302 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #307 (line in Coconut source)

@_coconut_tco  #307 (line in Coconut source)
def induceJust(g: AdjacencyMap[Maybe[_coconut_typevar_A_25]]) -> AdjacencyMap[_coconut_typevar_A_25]:  #307 (line in Coconut source)
    """induceJust :: Ord a => AdjacencyMap (Maybe a) -> AdjacencyMap a"""  #308 (line in Coconut source)
    return _coconut_tail_call_of(gmap)(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), induce(_coconut_complex_partial(isinstance, {1: Just}, 2, ()), g))  # type: ignore  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(induceJust)  #307 (line in Coconut source)


_coconut_typevar_G_10 = _coconut.typing.TypeVar("_coconut_typevar_G_10", bound='AdjacencyMap[T.Any]', infer_variance=True)  #312 (line in Coconut source)

@_coconut_tco  #312 (line in Coconut source)
def compose(x: _coconut_typevar_G_10, y: _coconut_typevar_G_10) -> _coconut_typevar_G_10:  #312 (line in Coconut source)
    """
    compose :: Ord a => AdjacencyMap a -> AdjacencyMap a -> AdjacencyMap a
    -- an edge from u to w for each from u to v in x and from v to w in y
    """  #316 (line in Coconut source)
    found = [  #317 (line in Coconut source)
        (u, frozenset().union(*(postSet(v, y) for v in vs)))  #318 (line in Coconut source)
        for u, vs in x.adjacencyMap.items()]  #319 (line in Coconut source)
    return _coconut_tail_call_of(_like)(x, fromAdjacencySets(((u, ws) for u, ws in found if ws)).adjacencyMap)  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compose)  #312 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #324 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #324 (line in Coconut source)

@_coconut_tco  #324 (line in Coconut source)
def box(x: AdjacencyMap[_coconut_typevar_A_26], y: AdjacencyMap[_coconut_typevar_B_2]) -> AdjacencyMap[(_coconut.typing.Tuple[_coconut_typevar_A_26, _coconut_typevar_B_2])]:  #324 (line in Coconut source)
    """
    box :: (Ord a, Ord b) => AdjacencyMap a -> AdjacencyMap b -> AdjacencyMap (a, b)
    -- their Cartesian product, so a box of two paths is a grid
    """  #328 (line in Coconut source)
    return _coconut_tail_call_of(_like)(x, {(a, b): _coconut.frozenset([*((a_, b) for a_ in as_)]) | _coconut.frozenset([*((a, b_) for b_ in bs)]) for a, as_ in x.adjacencyMap.items() for b, bs in y.adjacencyMap.items()})  # type: ignore  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(box)  #324 (line in Coconut source)


_coconut_typevar_G_11 = _coconut.typing.TypeVar("_coconut_typevar_G_11", bound='AdjacencyMap[T.Any]', infer_variance=True)  #335 (line in Coconut source)

@_coconut_tco  #335 (line in Coconut source)
def closure(g: _coconut_typevar_G_11) -> _coconut_typevar_G_11:  #335 (line in Coconut source)
    """closure :: Ord a => AdjacencyMap a -> AdjacencyMap a -- both reflexive and transitive"""  #336 (line in Coconut source)
    return _coconut_tail_call_of(reflexiveClosure)(transitiveClosure(g))  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closure)  #335 (line in Coconut source)


_coconut_typevar_G_12 = _coconut.typing.TypeVar("_coconut_typevar_G_12", bound='AdjacencyMap[T.Any]', infer_variance=True)  #340 (line in Coconut source)

@_coconut_tco  #340 (line in Coconut source)
def reflexiveClosure(g: _coconut_typevar_G_12) -> _coconut_typevar_G_12:  #340 (line in Coconut source)
    """reflexiveClosure :: Ord a => AdjacencyMap a -> AdjacencyMap a -- with an edge from every vertex to itself"""  #341 (line in Coconut source)
    return _coconut_tail_call_of(_like)(g, {x: ys | _coconut.frozenset([x]) for x, ys in g.adjacencyMap.items()})  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reflexiveClosure)  #340 (line in Coconut source)


_coconut_typevar_G_13 = _coconut.typing.TypeVar("_coconut_typevar_G_13", bound='AdjacencyMap[T.Any]', infer_variance=True)  #345 (line in Coconut source)

@_coconut_tco  #345 (line in Coconut source)
def symmetricClosure(g: _coconut_typevar_G_13) -> _coconut_typevar_G_13:  #345 (line in Coconut source)
    """symmetricClosure :: Ord a => AdjacencyMap a -> AdjacencyMap a -- with every edge in both directions"""  #346 (line in Coconut source)
    return _coconut_tail_call_of(overlay)(g, transpose(g))  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symmetricClosure)  #345 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #350 (line in Coconut source)

@_coconut_tco  #350 (line in Coconut source)
def _reached(  #350 (line in Coconut source)
    g: AdjacencyMap[_coconut_typevar_A_27],  #351 (line in Coconut source)
    found: T.FrozenSet[_coconut_typevar_A_27],  #352 (line in Coconut source)
    new: T.FrozenSet[_coconut_typevar_A_27]  #353 (line in Coconut source)
    ) -> T.FrozenSet[_coconut_typevar_A_27]:  #354 (line in Coconut source)
    """Everything that there's a path to, going on from what's new."""  #355 (line in Coconut source)
    if not new:  #356 (line in Coconut source)
        return found  #357 (line in Coconut source)
    return _coconut_tail_call_of(_reached)(  #358 (line in Coconut source)
        g,  #359 (line in Coconut source)
        found | new,  #360 (line in Coconut source)
        frozenset().union(*(g.adjacencyMap[x] for x in new)) - found - new)  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reached)  #350 (line in Coconut source)


_coconut_typevar_G_14 = _coconut.typing.TypeVar("_coconut_typevar_G_14", bound='AdjacencyMap[T.Any]', infer_variance=True)  #365 (line in Coconut source)

@_coconut_tco  #365 (line in Coconut source)
def transitiveClosure(g: _coconut_typevar_G_14) -> _coconut_typevar_G_14:  #365 (line in Coconut source)
    """transitiveClosure :: Ord a => AdjacencyMap a -> AdjacencyMap a -- with an edge wherever there's a path"""  #366 (line in Coconut source)
    return _coconut_tail_call_of(_like)(g, {x: _reached(g, _coconut.frozenset(), ys) for x, ys in g.adjacencyMap.items()})  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transitiveClosure)  #365 (line in Coconut source)


def consistent(g: AdjacencyMap[T.Any]) -> bool:  #370 (line in Coconut source)
    """
    consistent :: Ord a => AdjacencyMap a -> Bool
    -- whether every vertex that has an edge to it is a vertex, as is always so
    """  #374 (line in Coconut source)
    return _in_edges(g) <= vertexSet(g)  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(consistent)  #370 (line in Coconut source)


__all__ = [  #378 (line in Coconut source)
    "AdjacencyMap",  #379 (line in Coconut source)
    "empty",  #380 (line in Coconut source)
    "vertex",  #381 (line in Coconut source)
    "edge",  #382 (line in Coconut source)
    "overlay",  #383 (line in Coconut source)
    "connect",  #384 (line in Coconut source)
    "vertices",  #385 (line in Coconut source)
    "edges",  #386 (line in Coconut source)
    "overlays",  #387 (line in Coconut source)
    "connects",  #388 (line in Coconut source)
    "fromAdjacencySets",  #389 (line in Coconut source)
    "isSubgraphOf",  #390 (line in Coconut source)
    "isEmpty",  #391 (line in Coconut source)
    "hasVertex",  #392 (line in Coconut source)
    "hasEdge",  #393 (line in Coconut source)
    "vertexCount",  #394 (line in Coconut source)
    "edgeCount",  #395 (line in Coconut source)
    "vertexList",  #396 (line in Coconut source)
    "edgeList",  #397 (line in Coconut source)
    "adjacencyList",  #398 (line in Coconut source)
    "vertexSet",  #399 (line in Coconut source)
    "edgeSet",  #400 (line in Coconut source)
    "preSet",  #401 (line in Coconut source)
    "postSet",  #402 (line in Coconut source)
    "path",  #403 (line in Coconut source)
    "circuit",  #404 (line in Coconut source)
    "clique",  #405 (line in Coconut source)
    "biclique",  #406 (line in Coconut source)
    "star",  #407 (line in Coconut source)
    "stars",  #408 (line in Coconut source)
    "tree",  #409 (line in Coconut source)
    "forest",  #410 (line in Coconut source)
    "removeVertex",  #411 (line in Coconut source)
    "removeEdge",  #412 (line in Coconut source)
    "replaceVertex",  #413 (line in Coconut source)
    "mergeVertices",  #414 (line in Coconut source)
    "transpose",  #415 (line in Coconut source)
    "gmap",  #416 (line in Coconut source)
    "induce",  #417 (line in Coconut source)
    "induceJust",  #418 (line in Coconut source)
    "compose",  #419 (line in Coconut source)
    "box",  #420 (line in Coconut source)
    "closure",  #421 (line in Coconut source)
    "reflexiveClosure",  #422 (line in Coconut source)
    "symmetricClosure",  #423 (line in Coconut source)
    "transitiveClosure",  #424 (line in Coconut source)
    "consistent"]  #425 (line in Coconut source)
