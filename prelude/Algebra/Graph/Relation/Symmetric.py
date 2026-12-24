#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8dbce4a0

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../../prelude-source/Algebra/Graph/Relation/Symmetric.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algebra.Graph.Relation.Symmetric (from the algebraic-graphs package):
symmetric relations, which are undirected graphs: if there's an edge from x
to y, there's one from y to x, and the two are the same edge.

    edge(1, 2) == edge(2, 1)
    edgeList(path([3, 1, 2])) == [(1, 2), (1, 3)]
    neighbours(1, path([3, 1, 2])) == {2, 3}

A Relation is also an Algebra.Graph.Relation (with the edges in both
directions), so the functions that aren't here are those of
Algebra.Graph.AdjacencyMap.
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #15 (line in Coconut source)

from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.Algebra.Graph.Internal import showGraph  #18 (line in Coconut source)
from prelude.Data.Tree import Node  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import overlay  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import connect  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import isSubgraphOf  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import isEmpty  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import hasVertex  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import hasEdge  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import vertexCount  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import vertexList  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import adjacencyList  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import vertexSet  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import removeVertex  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import replaceVertex  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import mergeVertices  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import induce  # NOQA (re-exported)  #20 (line in Coconut source)
import prelude.Algebra.Graph.AdjacencyMap as _AM  #24 (line in Coconut source)
import prelude.Algebra.Graph.Relation as _R  #25 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #28 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #37 (line in Coconut source)
class Relation(_R.Relation[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
    """
    newtype Relation a = SR {fromSymmetric :: R.Relation a}
    """  #31 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)

    @_coconut_tco  #34 (line in Coconut source)
    def __connect__(self, other: T.Any) -> T.Any:  #34 (line in Coconut source)
        return _coconut_tail_call_of(_symmetric)(_AM.connect(_directed(self), _directed(other)))  #34 (line in Coconut source)


    @staticmethod  #36 (line in Coconut source)
    @_coconut_tco  #37 (line in Coconut source)
    def __vertex__(x: _coconut_typevar_B_0) -> Relation[_coconut_typevar_B_0]:  #37 (line in Coconut source)
        return _coconut_tail_call_of(vertex)(x)  #37 (line in Coconut source)


    @staticmethod  #39 (line in Coconut source)
    def __mempty__() -> Relation[T.Any]:  #40 (line in Coconut source)
        return empty  #40 (line in Coconut source)


    def __orderKey__(self) -> T.Any:  #42 (line in Coconut source)
        return (_AM.vertexCount(self), _AM.vertexList(self), edgeCount(self), edgeList(self))  #42 (line in Coconut source)


    @_coconut_tco  #44 (line in Coconut source)
    def __showsPrec__(self, d: int) -> (_coconut.typing.Callable[[str], str]):  #44 (line in Coconut source)
        return _coconut_tail_call_of(showGraph)(  #45 (line in Coconut source)
            d, ("vertex", "vertices", "edge", "edges"), (_AM.vertexList(self), edgeList(self), _AM._in_edges(self)))  #46 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #45 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #45 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #50 (line in Coconut source)

def _symmetric(g: _AM.AdjacencyMap[_coconut_typevar_A_1]) -> Relation[_coconut_typevar_A_1]:  #50 (line in Coconut source)
    return Relation(_AM.symmetricClosure(g).adjacencyMap)  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_symmetric)  #50 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #53 (line in Coconut source)

@_coconut_tco  #53 (line in Coconut source)
def _directed(g: _AM.AdjacencyMap[_coconut_typevar_A_2]) -> _AM.AdjacencyMap[_coconut_typevar_A_2]:  #53 (line in Coconut source)
    return _coconut_tail_call_of(_AM.AdjacencyMap)(g.adjacencyMap)  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_directed)  #53 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #56 (line in Coconut source)

@_coconut_tco  #56 (line in Coconut source)
def toSymmetric(r: _R.Relation[_coconut_typevar_A_3]) -> Relation[_coconut_typevar_A_3]:  #56 (line in Coconut source)
    """toSymmetric :: Ord a => R.Relation a -> Relation a -- with every edge in both directions"""  #57 (line in Coconut source)
    return _coconut_tail_call_of(_symmetric)(r)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSymmetric)  #56 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #61 (line in Coconut source)

@_coconut_tco  #61 (line in Coconut source)
def fromSymmetric(r: Relation[_coconut_typevar_A_4]) -> _R.Relation[_coconut_typevar_A_4]:  #61 (line in Coconut source)
    """fromSymmetric :: Relation a -> R.Relation a"""  #62 (line in Coconut source)
    return _coconut_tail_call_of(_R.Relation)(r.adjacencyMap)  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSymmetric)  #61 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #66 (line in Coconut source)

def edgeSet(r: Relation[_coconut_typevar_A_5]) -> T.FrozenSet[(_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut_typevar_A_5])]:  #66 (line in Coconut source)
    """edgeSet :: Ord a => Relation a -> Set (a, a) -- each with the lesser vertex first"""  #67 (line in Coconut source)
    return frozenset(((x, y) for x, y in _AM.edgeSet(r) if x <= y))  # type: ignore  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeSet)  #66 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #71 (line in Coconut source)

def edgeList(r: Relation[_coconut_typevar_A_6]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_6, _coconut_typevar_A_6])]:  #71 (line in Coconut source)
    """edgeList :: Ord a => Relation a -> [(a, a)]"""  #72 (line in Coconut source)
    return sorted(edgeSet(r))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeList)  #71 (line in Coconut source)


def edgeCount(r: Relation[T.Any]) -> int:  #76 (line in Coconut source)
    """edgeCount :: Ord a => Relation a -> Int"""  #77 (line in Coconut source)
    return len(edgeSet(r))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeCount)  #76 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #81 (line in Coconut source)

@_coconut_tco  #81 (line in Coconut source)
def neighbours(x: _coconut_typevar_A_7, r: Relation[_coconut_typevar_A_7]) -> T.FrozenSet[_coconut_typevar_A_7]:  #81 (line in Coconut source)
    """neighbours :: Ord a => a -> Relation a -> Set a"""  #82 (line in Coconut source)
    return _coconut_tail_call_of(_AM.postSet)(x, r)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(neighbours)  #81 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #86 (line in Coconut source)

@_coconut_tco  #86 (line in Coconut source)
def removeEdge(x: _coconut_typevar_A_8, y: _coconut_typevar_A_8, r: Relation[_coconut_typevar_A_8]) -> Relation[_coconut_typevar_A_8]:  #86 (line in Coconut source)
    """removeEdge :: Ord a => a -> a -> Relation a -> Relation a"""  #87 (line in Coconut source)
    return _coconut_tail_call_of(_AM.removeEdge)(x, y, _AM.removeEdge(y, x, r))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeEdge)  #86 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #91 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #91 (line in Coconut source)

@_coconut_tco  #91 (line in Coconut source)
def gmap(func: _coconut.typing.Callable[[_coconut_typevar_A_9], _coconut_typevar_B_1], r: Relation[_coconut_typevar_A_9]) -> Relation[_coconut_typevar_B_1]:  #91 (line in Coconut source)
    """gmap :: Ord b => (a -> b) -> Relation a -> Relation b"""  #92 (line in Coconut source)
    return _coconut_tail_call_of(_symmetric)(_AM.gmap(func, r))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gmap)  #91 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #96 (line in Coconut source)

@_coconut_tco  #96 (line in Coconut source)
def induceJust(r: Relation[Maybe[_coconut_typevar_A_10]]) -> Relation[_coconut_typevar_A_10]:  #96 (line in Coconut source)
    """induceJust :: Ord a => Relation (Maybe a) -> Relation a"""  #97 (line in Coconut source)
    return _coconut_tail_call_of(_symmetric)(_AM.induceJust(r))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(induceJust)  #96 (line in Coconut source)


def consistent(r: Relation[T.Any]) -> bool:  #101 (line in Coconut source)
    """consistent :: Ord a => Relation a -> Bool"""  #102 (line in Coconut source)
    return _AM.consistent(r) and r == _AM.transpose(r)  #103 (line in Coconut source)


#: empty :: Relation a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(consistent)  #101 (line in Coconut source)


empty: Relation[T.Any] = _symmetric(_AM.empty)  #107 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #107 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #110 (line in Coconut source)

@_coconut_tco  #110 (line in Coconut source)
def vertex(x: _coconut_typevar_A_11) -> Relation[_coconut_typevar_A_11]:  #110 (line in Coconut source)
    """vertex :: a -> Relation a"""  #111 (line in Coconut source)
    return _coconut_tail_call_of(_symmetric)(_AM.vertex(x))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertex)  #110 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #115 (line in Coconut source)

@_coconut_tco  #115 (line in Coconut source)
def edge(x: _coconut_typevar_A_12, y: _coconut_typevar_A_12) -> Relation[_coconut_typevar_A_12]:  #115 (line in Coconut source)
    """edge :: Ord a => a -> a -> Relation a"""  #116 (line in Coconut source)
    return _coconut_tail_call_of(_symmetric)(_AM.edge(x, y))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edge)  #115 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #120 (line in Coconut source)

@_coconut_tco  #120 (line in Coconut source)
def vertices(xs: _coconut.typing.Iterable[_coconut_typevar_A_13]) -> Relation[_coconut_typevar_A_13]:  #120 (line in Coconut source)
    """vertices :: Ord a => [a] -> Relation a"""  #121 (line in Coconut source)
    return _coconut_tail_call_of(_symmetric)(_AM.vertices(xs))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertices)  #120 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #125 (line in Coconut source)

@_coconut_tco  #125 (line in Coconut source)
def edges(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_14, _coconut_typevar_A_14])]) -> Relation[_coconut_typevar_A_14]:  #125 (line in Coconut source)
    """edges :: Ord a => [(a, a)] -> Relation a"""  #126 (line in Coconut source)
    return _coconut_tail_call_of(_symmetric)(_AM.edges(xs))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edges)  #125 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #130 (line in Coconut source)

@_coconut_tco  #130 (line in Coconut source)
def overlays(graphs: _coconut.typing.Iterable[Relation[_coconut_typevar_A_15]]) -> Relation[_coconut_typevar_A_15]:  #130 (line in Coconut source)
    """overlays :: Ord a => [Relation a] -> Relation a"""  #131 (line in Coconut source)
    return _coconut_tail_call_of(_symmetric)(_AM.overlays(graphs))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlays)  #130 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #135 (line in Coconut source)
def path(xs: _coconut.typing.Iterable[_coconut_typevar_A_16]) -> Relation[_coconut_typevar_A_16]:  #135 (line in Coconut source)
    """path :: Ord a => [a] -> Relation a"""  #136 (line in Coconut source)
    return _coconut_tail_call_of(_symmetric)(_AM.path(xs))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(path)  #135 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #140 (line in Coconut source)

@_coconut_tco  #140 (line in Coconut source)
def circuit(xs: _coconut.typing.Iterable[_coconut_typevar_A_17]) -> Relation[_coconut_typevar_A_17]:  #140 (line in Coconut source)
    """circuit :: Ord a => [a] -> Relation a"""  #141 (line in Coconut source)
    return _coconut_tail_call_of(_symmetric)(_AM.circuit(xs))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(circuit)  #140 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #145 (line in Coconut source)

@_coconut_tco  #145 (line in Coconut source)
def clique(xs: _coconut.typing.Iterable[_coconut_typevar_A_18]) -> Relation[_coconut_typevar_A_18]:  #145 (line in Coconut source)
    """clique :: Ord a => [a] -> Relation a"""  #146 (line in Coconut source)
    return _coconut_tail_call_of(_symmetric)(_AM.clique(xs))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clique)  #145 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #150 (line in Coconut source)

@_coconut_tco  #150 (line in Coconut source)
def biclique(xs: _coconut.typing.Iterable[_coconut_typevar_A_19], ys: _coconut.typing.Iterable[_coconut_typevar_A_19]) -> Relation[_coconut_typevar_A_19]:  #150 (line in Coconut source)
    """biclique :: Ord a => [a] -> [a] -> Relation a"""  #151 (line in Coconut source)
    return _coconut_tail_call_of(_symmetric)(_AM.biclique(xs, ys))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biclique)  #150 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #155 (line in Coconut source)

@_coconut_tco  #155 (line in Coconut source)
def star(x: _coconut_typevar_A_20, ys: _coconut.typing.Iterable[_coconut_typevar_A_20]) -> Relation[_coconut_typevar_A_20]:  #155 (line in Coconut source)
    """star :: Ord a => a -> [a] -> Relation a"""  #156 (line in Coconut source)
    return _coconut_tail_call_of(_symmetric)(_AM.star(x, ys))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(star)  #155 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #160 (line in Coconut source)

@_coconut_tco  #160 (line in Coconut source)
def stars(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_21, _coconut.typing.Iterable[_coconut_typevar_A_21]])]) -> Relation[_coconut_typevar_A_21]:  #160 (line in Coconut source)
    """stars :: Ord a => [(a, [a])] -> Relation a"""  #161 (line in Coconut source)
    return _coconut_tail_call_of(_symmetric)(_AM.stars(xs))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stars)  #160 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #165 (line in Coconut source)

@_coconut_tco  #165 (line in Coconut source)
def tree(t: Node[_coconut_typevar_A_22]) -> Relation[_coconut_typevar_A_22]:  #165 (line in Coconut source)
    """tree :: Ord a => Tree a -> Relation a"""  #166 (line in Coconut source)
    return _coconut_tail_call_of(_symmetric)(_AM.tree(t))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tree)  #165 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #170 (line in Coconut source)

@_coconut_tco  #170 (line in Coconut source)
def forest(trees: _coconut.typing.Iterable[Node[_coconut_typevar_A_23]]) -> Relation[_coconut_typevar_A_23]:  #170 (line in Coconut source)
    """forest :: Ord a => Forest a -> Relation a"""  #171 (line in Coconut source)
    return _coconut_tail_call_of(_symmetric)(_AM.forest(trees))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forest)  #170 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #175 (line in Coconut source)

def connects(graphs: _coconut.typing.Iterable[Relation[_coconut_typevar_A_24]]) -> Relation[_coconut_typevar_A_24]:  #175 (line in Coconut source)
    """connects :: Ord a => [Relation a] -> Relation a"""  #176 (line in Coconut source)
    return reduce(_AM.connect, graphs, empty)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connects)  #175 (line in Coconut source)


__all__ = [  #180 (line in Coconut source)
    "Relation",  #181 (line in Coconut source)
    "toSymmetric",  #182 (line in Coconut source)
    "fromSymmetric",  #183 (line in Coconut source)
    "edgeSet",  #184 (line in Coconut source)
    "edgeList",  #185 (line in Coconut source)
    "edgeCount",  #186 (line in Coconut source)
    "neighbours",  #187 (line in Coconut source)
    "removeEdge",  #188 (line in Coconut source)
    "gmap",  #189 (line in Coconut source)
    "induceJust",  #190 (line in Coconut source)
    "consistent",  #191 (line in Coconut source)
    "empty",  #192 (line in Coconut source)
    "vertex",  #193 (line in Coconut source)
    "edge",  #194 (line in Coconut source)
    "vertices",  #195 (line in Coconut source)
    "edges",  #196 (line in Coconut source)
    "overlays",  #197 (line in Coconut source)
    "path",  #198 (line in Coconut source)
    "circuit",  #199 (line in Coconut source)
    "clique",  #200 (line in Coconut source)
    "biclique",  #201 (line in Coconut source)
    "star",  #202 (line in Coconut source)
    "stars",  #203 (line in Coconut source)
    "tree",  #204 (line in Coconut source)
    "forest",  #205 (line in Coconut source)
    "connects",  #206 (line in Coconut source)
    "overlay",  #207 (line in Coconut source)
    "connect",  #208 (line in Coconut source)
    "isSubgraphOf",  #209 (line in Coconut source)
    "isEmpty",  #210 (line in Coconut source)
    "hasVertex",  #211 (line in Coconut source)
    "hasEdge",  #212 (line in Coconut source)
    "vertexCount",  #213 (line in Coconut source)
    "vertexList",  #214 (line in Coconut source)
    "adjacencyList",  #215 (line in Coconut source)
    "vertexSet",  #216 (line in Coconut source)
    "removeVertex",  #217 (line in Coconut source)
    "replaceVertex",  #218 (line in Coconut source)
    "mergeVertices",  #219 (line in Coconut source)
    "induce"]  #220 (line in Coconut source)
