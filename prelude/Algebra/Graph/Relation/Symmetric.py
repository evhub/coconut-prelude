#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8c0ffcaa

# Compiled with Coconut version 3.4.0-post_dev75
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
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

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
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #39 (line in Coconut source)
class Relation(_R.Relation[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
    """
    newtype Relation a = SR {fromSymmetric :: R.Relation a}
    """  #31 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)

    @_coconut_tco  #34 (line in Coconut source)
    def __connect__(self, other: T.Any) -> T.Any:  #34 (line in Coconut source)
        return _coconut_tail_call_of(_symmetric)(  #34 (line in Coconut source)
            _AM.connect(_directed(self), _directed(other)))  #35 (line in Coconut source)


    @staticmethod  #38 (line in Coconut source)
    @_coconut_tco  #39 (line in Coconut source)
    def __vertex__(x: _coconut_typevar_B_0) -> Relation[_coconut_typevar_B_0]:  #39 (line in Coconut source)
        return _coconut_tail_call_of(vertex)(x)  #39 (line in Coconut source)


    @staticmethod  #41 (line in Coconut source)
    def __mempty__() -> Relation[T.Any]:  #42 (line in Coconut source)
        return empty  #42 (line in Coconut source)


    def __orderKey__(self) -> T.Any:  #44 (line in Coconut source)
        return (_AM.vertexCount(self), _AM.vertexList(self), edgeCount(self), edgeList(self))  #45 (line in Coconut source)


    @_coconut_tco  #48 (line in Coconut source)
    def __showsPrec__(self, d: int) -> (_coconut.typing.Callable[[str], str]):  #48 (line in Coconut source)
        return _coconut_tail_call_of(showGraph)(  #49 (line in Coconut source)
            d,  #50 (line in Coconut source)
            ("vertex", "vertices", "edge", "edges"),  #51 (line in Coconut source)
            (_AM.vertexList(self), edgeList(self), _AM._in_edges(self)))  #52 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #49 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #49 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #56 (line in Coconut source)

def _symmetric(g: _AM.AdjacencyMap[_coconut_typevar_A_1]) -> Relation[_coconut_typevar_A_1]:  #56 (line in Coconut source)
    return Relation(  #56 (line in Coconut source)
        _AM.symmetricClosure(g).adjacencyMap)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_symmetric)  #56 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #61 (line in Coconut source)

@_coconut_tco  #61 (line in Coconut source)
def _directed(g: _AM.AdjacencyMap[_coconut_typevar_A_2]) -> _AM.AdjacencyMap[_coconut_typevar_A_2]:  #61 (line in Coconut source)
    return _coconut_tail_call_of(_AM.AdjacencyMap)(  #61 (line in Coconut source)
        g.adjacencyMap)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_directed)  #61 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #66 (line in Coconut source)

@_coconut_tco  #67 (line in Coconut source)
def toSymmetric(r: _R.Relation[_coconut_typevar_A_3]) -> Relation[_coconut_typevar_A_3]:  #66 (line in Coconut source)
    """toSymmetric :: Ord a => R.Relation a -> Relation a -- with every edge in both directions"""  #67 (line in Coconut source)
    return _coconut_tail_call_of(_symmetric)(r)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSymmetric)  #66 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #71 (line in Coconut source)

@_coconut_tco  #72 (line in Coconut source)
def fromSymmetric(r: Relation[_coconut_typevar_A_4]) -> _R.Relation[_coconut_typevar_A_4]:  #71 (line in Coconut source)
    """fromSymmetric :: Relation a -> R.Relation a"""  #72 (line in Coconut source)
    return _coconut_tail_call_of(_R.Relation)(r.adjacencyMap)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSymmetric)  #71 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #76 (line in Coconut source)

def edgeSet(r: Relation[_coconut_typevar_A_5]) -> T.FrozenSet[(_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut_typevar_A_5])]:  #76 (line in Coconut source)
    """edgeSet :: Ord a => Relation a -> Set (a, a) -- each with the lesser vertex first"""  #77 (line in Coconut source)
    return frozenset(((x, y) for x, y in _AM.edgeSet(r) if x <= y))  # type: ignore  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeSet)  #76 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #81 (line in Coconut source)

def edgeList(r: Relation[_coconut_typevar_A_6]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_6, _coconut_typevar_A_6])]:  #81 (line in Coconut source)
    """edgeList :: Ord a => Relation a -> [(a, a)]"""  #82 (line in Coconut source)
    return sorted(edgeSet(r))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeList)  #81 (line in Coconut source)


def edgeCount(r: Relation[T.Any]) -> int:  #86 (line in Coconut source)
    """edgeCount :: Ord a => Relation a -> Int"""  #87 (line in Coconut source)
    return len(edgeSet(r))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeCount)  #86 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #91 (line in Coconut source)

@_coconut_tco  #92 (line in Coconut source)
def neighbours(x: _coconut_typevar_A_7, r: Relation[_coconut_typevar_A_7]) -> T.FrozenSet[_coconut_typevar_A_7]:  #91 (line in Coconut source)
    """neighbours :: Ord a => a -> Relation a -> Set a"""  #92 (line in Coconut source)
    return _coconut_tail_call_of(_AM.postSet)(x, r)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(neighbours)  #91 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #96 (line in Coconut source)

@_coconut_tco  #97 (line in Coconut source)
def removeEdge(x: _coconut_typevar_A_8, y: _coconut_typevar_A_8, r: Relation[_coconut_typevar_A_8]) -> Relation[_coconut_typevar_A_8]:  #96 (line in Coconut source)
    """removeEdge :: Ord a => a -> a -> Relation a -> Relation a"""  #97 (line in Coconut source)
    return _coconut_tail_call_of(_AM.removeEdge)(x, y, _AM.removeEdge(y, x, r))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeEdge)  #96 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #101 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #101 (line in Coconut source)

@_coconut_tco  #102 (line in Coconut source)
def gmap(func: _coconut.typing.Callable[[_coconut_typevar_A_9], _coconut_typevar_B_1], r: Relation[_coconut_typevar_A_9]) -> Relation[_coconut_typevar_B_1]:  #101 (line in Coconut source)
    """gmap :: Ord b => (a -> b) -> Relation a -> Relation b"""  #102 (line in Coconut source)
    return _coconut_tail_call_of(_symmetric)(_AM.gmap(func, r))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gmap)  #101 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #106 (line in Coconut source)

@_coconut_tco  #107 (line in Coconut source)
def induceJust(r: Relation[Maybe[_coconut_typevar_A_10]]) -> Relation[_coconut_typevar_A_10]:  #106 (line in Coconut source)
    """induceJust :: Ord a => Relation (Maybe a) -> Relation a"""  #107 (line in Coconut source)
    return _coconut_tail_call_of(_symmetric)(_AM.induceJust(r))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(induceJust)  #106 (line in Coconut source)


def consistent(r: Relation[T.Any]) -> bool:  #111 (line in Coconut source)
    """consistent :: Ord a => Relation a -> Bool"""  #112 (line in Coconut source)
    return _AM.consistent(r) and r == _AM.transpose(r)  #113 (line in Coconut source)


#: empty :: Relation a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(consistent)  #111 (line in Coconut source)


empty: Relation[T.Any] = _symmetric(_AM.empty)  #117 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #117 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #120 (line in Coconut source)

@_coconut_tco  #121 (line in Coconut source)
def vertex(x: _coconut_typevar_A_11) -> Relation[_coconut_typevar_A_11]:  #120 (line in Coconut source)
    """vertex :: a -> Relation a"""  #121 (line in Coconut source)
    return _coconut_tail_call_of(_symmetric)(_AM.vertex(x))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertex)  #120 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #125 (line in Coconut source)

@_coconut_tco  #126 (line in Coconut source)
def edge(x: _coconut_typevar_A_12, y: _coconut_typevar_A_12) -> Relation[_coconut_typevar_A_12]:  #125 (line in Coconut source)
    """edge :: Ord a => a -> a -> Relation a"""  #126 (line in Coconut source)
    return _coconut_tail_call_of(_symmetric)(_AM.edge(x, y))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edge)  #125 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #130 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def vertices(xs: _coconut.typing.Iterable[_coconut_typevar_A_13]) -> Relation[_coconut_typevar_A_13]:  #130 (line in Coconut source)
    """vertices :: Ord a => [a] -> Relation a"""  #131 (line in Coconut source)
    return _coconut_tail_call_of(_symmetric)(_AM.vertices(xs))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertices)  #130 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #136 (line in Coconut source)
def edges(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_14, _coconut_typevar_A_14])]) -> Relation[_coconut_typevar_A_14]:  #135 (line in Coconut source)
    """edges :: Ord a => [(a, a)] -> Relation a"""  #136 (line in Coconut source)
    return _coconut_tail_call_of(_symmetric)(_AM.edges(xs))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edges)  #135 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #140 (line in Coconut source)

@_coconut_tco  #141 (line in Coconut source)
def overlays(graphs: _coconut.typing.Iterable[Relation[_coconut_typevar_A_15]]) -> Relation[_coconut_typevar_A_15]:  #140 (line in Coconut source)
    """overlays :: Ord a => [Relation a] -> Relation a"""  #141 (line in Coconut source)
    return _coconut_tail_call_of(_symmetric)(_AM.overlays(graphs))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlays)  #140 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #145 (line in Coconut source)

@_coconut_tco  #146 (line in Coconut source)
def path(xs: _coconut.typing.Iterable[_coconut_typevar_A_16]) -> Relation[_coconut_typevar_A_16]:  #145 (line in Coconut source)
    """path :: Ord a => [a] -> Relation a"""  #146 (line in Coconut source)
    return _coconut_tail_call_of(_symmetric)(_AM.path(xs))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(path)  #145 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #150 (line in Coconut source)

@_coconut_tco  #151 (line in Coconut source)
def circuit(xs: _coconut.typing.Iterable[_coconut_typevar_A_17]) -> Relation[_coconut_typevar_A_17]:  #150 (line in Coconut source)
    """circuit :: Ord a => [a] -> Relation a"""  #151 (line in Coconut source)
    return _coconut_tail_call_of(_symmetric)(_AM.circuit(xs))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(circuit)  #150 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #155 (line in Coconut source)

@_coconut_tco  #156 (line in Coconut source)
def clique(xs: _coconut.typing.Iterable[_coconut_typevar_A_18]) -> Relation[_coconut_typevar_A_18]:  #155 (line in Coconut source)
    """clique :: Ord a => [a] -> Relation a"""  #156 (line in Coconut source)
    return _coconut_tail_call_of(_symmetric)(_AM.clique(xs))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clique)  #155 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #160 (line in Coconut source)

@_coconut_tco  #161 (line in Coconut source)
def biclique(xs: _coconut.typing.Iterable[_coconut_typevar_A_19], ys: _coconut.typing.Iterable[_coconut_typevar_A_19]) -> Relation[_coconut_typevar_A_19]:  #160 (line in Coconut source)
    """biclique :: Ord a => [a] -> [a] -> Relation a"""  #161 (line in Coconut source)
    return _coconut_tail_call_of(_symmetric)(_AM.biclique(xs, ys))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biclique)  #160 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #165 (line in Coconut source)

@_coconut_tco  #166 (line in Coconut source)
def star(x: _coconut_typevar_A_20, ys: _coconut.typing.Iterable[_coconut_typevar_A_20]) -> Relation[_coconut_typevar_A_20]:  #165 (line in Coconut source)
    """star :: Ord a => a -> [a] -> Relation a"""  #166 (line in Coconut source)
    return _coconut_tail_call_of(_symmetric)(_AM.star(x, ys))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(star)  #165 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #170 (line in Coconut source)

@_coconut_tco  #171 (line in Coconut source)
def stars(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_21, _coconut.typing.Iterable[_coconut_typevar_A_21]])]) -> Relation[_coconut_typevar_A_21]:  #170 (line in Coconut source)
    """stars :: Ord a => [(a, [a])] -> Relation a"""  #171 (line in Coconut source)
    return _coconut_tail_call_of(_symmetric)(_AM.stars(xs))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stars)  #170 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #175 (line in Coconut source)

@_coconut_tco  #176 (line in Coconut source)
def tree(t: Node[_coconut_typevar_A_22]) -> Relation[_coconut_typevar_A_22]:  #175 (line in Coconut source)
    """tree :: Ord a => Tree a -> Relation a"""  #176 (line in Coconut source)
    return _coconut_tail_call_of(_symmetric)(_AM.tree(t))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tree)  #175 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #180 (line in Coconut source)

@_coconut_tco  #181 (line in Coconut source)
def forest(trees: _coconut.typing.Iterable[Node[_coconut_typevar_A_23]]) -> Relation[_coconut_typevar_A_23]:  #180 (line in Coconut source)
    """forest :: Ord a => Forest a -> Relation a"""  #181 (line in Coconut source)
    return _coconut_tail_call_of(_symmetric)(_AM.forest(trees))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forest)  #180 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #185 (line in Coconut source)

def connects(graphs: _coconut.typing.Iterable[Relation[_coconut_typevar_A_24]]) -> Relation[_coconut_typevar_A_24]:  #185 (line in Coconut source)
    """connects :: Ord a => [Relation a] -> Relation a"""  #186 (line in Coconut source)
    return reduce(_AM.connect, graphs, empty)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connects)  #185 (line in Coconut source)


__all__ = [  #190 (line in Coconut source)
    "Relation",  #191 (line in Coconut source)
    "toSymmetric",  #192 (line in Coconut source)
    "fromSymmetric",  #193 (line in Coconut source)
    "edgeSet",  #194 (line in Coconut source)
    "edgeList",  #195 (line in Coconut source)
    "edgeCount",  #196 (line in Coconut source)
    "neighbours",  #197 (line in Coconut source)
    "removeEdge",  #198 (line in Coconut source)
    "gmap",  #199 (line in Coconut source)
    "induceJust",  #200 (line in Coconut source)
    "consistent",  #201 (line in Coconut source)
    "empty",  #202 (line in Coconut source)
    "vertex",  #203 (line in Coconut source)
    "edge",  #204 (line in Coconut source)
    "vertices",  #205 (line in Coconut source)
    "edges",  #206 (line in Coconut source)
    "overlays",  #207 (line in Coconut source)
    "path",  #208 (line in Coconut source)
    "circuit",  #209 (line in Coconut source)
    "clique",  #210 (line in Coconut source)
    "biclique",  #211 (line in Coconut source)
    "star",  #212 (line in Coconut source)
    "stars",  #213 (line in Coconut source)
    "tree",  #214 (line in Coconut source)
    "forest",  #215 (line in Coconut source)
    "connects",  #216 (line in Coconut source)
    "overlay",  #217 (line in Coconut source)
    "connect",  #218 (line in Coconut source)
    "isSubgraphOf",  #219 (line in Coconut source)
    "isEmpty",  #220 (line in Coconut source)
    "hasVertex",  #221 (line in Coconut source)
    "hasEdge",  #222 (line in Coconut source)
    "vertexCount",  #223 (line in Coconut source)
    "vertexList",  #224 (line in Coconut source)
    "adjacencyList",  #225 (line in Coconut source)
    "vertexSet",  #226 (line in Coconut source)
    "removeVertex",  #227 (line in Coconut source)
    "replaceVertex",  #228 (line in Coconut source)
    "mergeVertices",  #229 (line in Coconut source)
    "induce"]  #230 (line in Coconut source)
