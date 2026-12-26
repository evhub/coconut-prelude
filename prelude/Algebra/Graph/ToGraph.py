#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x41ac24a

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Algebra/Graph/ToGraph.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algebra.Graph.ToGraph (from the algebraic-graphs package): functions of any
type of graph.

    vertexList(1 * AM.vertex(2)) == vertexList(G.edge(1, 2)) == [1, 2]
    topSort(Relation.path([2, 1])) == Right([2, 1])

A type of your own is a graph if it has __toAdjacencyMap__, which gives an
Algebra.Graph.AdjacencyMap. Then toGraph and foldg work too, which give an
expression of the same graph, unless it has __foldg__, as the types that are
expressions do.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.instances import defines  #16 (line in Coconut source)
from prelude.base.instances import method  #16 (line in Coconut source)
from prelude.base.instances import noInstance  #16 (line in Coconut source)
from prelude.base.types import Either  #17 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import AdjacencyMap  #18 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #19 (line in Coconut source)
from prelude.Data.Tree import Node  #20 (line in Coconut source)
import prelude.Algebra.Graph as _G  #21 (line in Coconut source)
import prelude.Algebra.Graph.AdjacencyMap as _AM  #22 (line in Coconut source)
import prelude.Algebra.Graph.AdjacencyMap.Algorithm as _A  #23 (line in Coconut source)


@_coconut_tco  #26 (line in Coconut source)
def toAdjacencyMap(g: T.Any) -> AdjacencyMap[T.Any]:  #26 (line in Coconut source)
    """toAdjacencyMap :: (ToGraph t, Ord (ToVertex t)) => t -> AdjacencyMap (ToVertex t)"""  #27 (line in Coconut source)
    if (defines)(g, "__toAdjacencyMap__"):  #30 (line in Coconut source)
        return _coconut_tail_call_of(method(g, "__toAdjacencyMap__"))()  #29 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("ToGraph", g)  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toAdjacencyMap)  #26 (line in Coconut source)


@_coconut_tco  #35 (line in Coconut source)
def toAdjacencyMapTranspose(g: T.Any) -> AdjacencyMap[T.Any]:  #35 (line in Coconut source)
    """toAdjacencyMapTranspose :: (ToGraph t, Ord (ToVertex t)) => t -> AdjacencyMap (ToVertex t)"""  #36 (line in Coconut source)
    return _coconut_tail_call_of(_AM.transpose)(toAdjacencyMap(g))  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toAdjacencyMapTranspose)  #35 (line in Coconut source)


@_coconut_tco  #40 (line in Coconut source)
def toGraph(g: T.Any) -> _G.Graph[T.Any]:  #40 (line in Coconut source)
    """toGraph :: ToGraph t => t -> Graph (ToVertex t)"""  #41 (line in Coconut source)
    return _coconut_tail_call_of(foldg)(_G.Empty(), _G.Vertex, _G.Overlay, _G.Connect, g)  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toGraph)  #40 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #45 (line in Coconut source)

@_coconut_tco  #46 (line in Coconut source)
def foldg(e: _coconut_typevar_R_0, v: _coconut.typing.Callable[[T.Any], _coconut_typevar_R_0], o: _coconut.typing.Callable[[_coconut_typevar_R_0, _coconut_typevar_R_0], _coconut_typevar_R_0], c: _coconut.typing.Callable[[_coconut_typevar_R_0, _coconut_typevar_R_0], _coconut_typevar_R_0], g: T.Any) -> _coconut_typevar_R_0:  #45 (line in Coconut source)
    """foldg :: ToGraph t => r -> (ToVertex t -> r) -> (r -> r -> r) -> (r -> r -> r) -> t -> r"""  #46 (line in Coconut source)
    if (defines)(g, "__foldg__"):  #47 (line in Coconut source)
        return _coconut_tail_call_of(method(g, "__foldg__"))(e, v, o, c)  #47 (line in Coconut source)
    return _coconut_tail_call_of(_G.foldg)(  #47 (line in Coconut source)
        e, v, o, c, _G.fromAdjacencyMap(toAdjacencyMap(g)))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldg)  #45 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def isEmpty(g: T.Any) -> bool:  #52 (line in Coconut source)
    """isEmpty :: (ToGraph t, Ord (ToVertex t)) => t -> Bool"""  #53 (line in Coconut source)
    return _coconut_tail_call_of(_AM.isEmpty)(toAdjacencyMap(g))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmpty)  #52 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def vertexCount(g: T.Any) -> int:  #57 (line in Coconut source)
    """vertexCount :: (ToGraph t, Ord (ToVertex t)) => t -> Int"""  #58 (line in Coconut source)
    return _coconut_tail_call_of(_AM.vertexCount)(toAdjacencyMap(g))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexCount)  #57 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def edgeCount(g: T.Any) -> int:  #62 (line in Coconut source)
    """edgeCount :: (ToGraph t, Ord (ToVertex t)) => t -> Int"""  #63 (line in Coconut source)
    return _coconut_tail_call_of(_AM.edgeCount)(toAdjacencyMap(g))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeCount)  #62 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def vertexList(g: T.Any) -> T.List[T.Any]:  #67 (line in Coconut source)
    """vertexList :: (ToGraph t, Ord (ToVertex t)) => t -> [ToVertex t]"""  #68 (line in Coconut source)
    return _coconut_tail_call_of(_AM.vertexList)(toAdjacencyMap(g))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexList)  #67 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def edgeList(g: T.Any) -> T.List[(_coconut.typing.Tuple[T.Any, T.Any])]:  #72 (line in Coconut source)
    """edgeList :: (ToGraph t, Ord (ToVertex t)) => t -> [(ToVertex t, ToVertex t)]"""  #73 (line in Coconut source)
    return _coconut_tail_call_of(_AM.edgeList)(toAdjacencyMap(g))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeList)  #72 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def vertexSet(g: T.Any) -> T.FrozenSet[T.Any]:  #77 (line in Coconut source)
    """vertexSet :: (ToGraph t, Ord (ToVertex t)) => t -> Set (ToVertex t)"""  #78 (line in Coconut source)
    return _coconut_tail_call_of(_AM.vertexSet)(toAdjacencyMap(g))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexSet)  #77 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def edgeSet(g: T.Any) -> T.FrozenSet[(_coconut.typing.Tuple[T.Any, T.Any])]:  #82 (line in Coconut source)
    """edgeSet :: (ToGraph t, Ord (ToVertex t)) => t -> Set (ToVertex t, ToVertex t)"""  #83 (line in Coconut source)
    return _coconut_tail_call_of(_AM.edgeSet)(toAdjacencyMap(g))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeSet)  #82 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def adjacencyList(g: T.Any) -> T.List[(_coconut.typing.Tuple[T.Any, T.List[T.Any]])]:  #87 (line in Coconut source)
    """adjacencyList :: (ToGraph t, Ord (ToVertex t)) => t -> [(ToVertex t, [ToVertex t])]"""  #88 (line in Coconut source)
    return _coconut_tail_call_of(_AM.adjacencyList)(toAdjacencyMap(g))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjacencyList)  #87 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def dfsForest(g: T.Any) -> T.List[Node[T.Any]]:  #92 (line in Coconut source)
    """dfsForest :: (ToGraph t, Ord (ToVertex t)) => t -> Forest (ToVertex t)"""  #93 (line in Coconut source)
    return _coconut_tail_call_of(_A.dfsForest)(toAdjacencyMap(g))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dfsForest)  #92 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def topSort(g: T.Any) -> Either[NonEmpty[T.Any], T.List[T.Any]]:  #97 (line in Coconut source)
    """topSort :: (ToGraph t, Ord (ToVertex t)) => t -> Either (Cycle (ToVertex t)) [ToVertex t]"""  #98 (line in Coconut source)
    return _coconut_tail_call_of(_A.topSort)(toAdjacencyMap(g))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(topSort)  #97 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def isAcyclic(g: T.Any) -> bool:  #102 (line in Coconut source)
    """isAcyclic :: (ToGraph t, Ord (ToVertex t)) => t -> Bool"""  #103 (line in Coconut source)
    return _coconut_tail_call_of(_A.isAcyclic)(toAdjacencyMap(g))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAcyclic)  #102 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def hasVertex(x: T.Any, g: T.Any) -> bool:  #107 (line in Coconut source)
    """hasVertex :: (ToGraph t, Ord (ToVertex t)) => ToVertex t -> t -> Bool"""  #108 (line in Coconut source)
    return _coconut_tail_call_of(_AM.hasVertex)(x, toAdjacencyMap(g))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasVertex)  #107 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def hasEdge(x: T.Any, y: T.Any, g: T.Any) -> bool:  #112 (line in Coconut source)
    """hasEdge :: (ToGraph t, Ord (ToVertex t)) => ToVertex t -> ToVertex t -> t -> Bool"""  #113 (line in Coconut source)
    return _coconut_tail_call_of(_AM.hasEdge)(x, y, toAdjacencyMap(g))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasEdge)  #112 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def preSet(x: T.Any, g: T.Any) -> T.FrozenSet[T.Any]:  #117 (line in Coconut source)
    """preSet :: (ToGraph t, Ord (ToVertex t)) => ToVertex t -> t -> Set (ToVertex t)"""  #118 (line in Coconut source)
    return _coconut_tail_call_of(_AM.preSet)(x, toAdjacencyMap(g))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preSet)  #117 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def postSet(x: T.Any, g: T.Any) -> T.FrozenSet[T.Any]:  #122 (line in Coconut source)
    """postSet :: (ToGraph t, Ord (ToVertex t)) => ToVertex t -> t -> Set (ToVertex t)"""  #123 (line in Coconut source)
    return _coconut_tail_call_of(_AM.postSet)(x, toAdjacencyMap(g))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postSet)  #122 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def dfsForestFrom(g: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> T.List[Node[T.Any]]:  #127 (line in Coconut source)
    """dfsForestFrom :: (ToGraph t, Ord (ToVertex t)) => t -> [ToVertex t] -> Forest (ToVertex t)"""  #128 (line in Coconut source)
    return _coconut_tail_call_of(_A.dfsForestFrom)(toAdjacencyMap(g), xs)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dfsForestFrom)  #127 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def dfs(g: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #132 (line in Coconut source)
    """dfs :: (ToGraph t, Ord (ToVertex t)) => t -> [ToVertex t] -> [ToVertex t]"""  #133 (line in Coconut source)
    return _coconut_tail_call_of(_A.dfs)(toAdjacencyMap(g), xs)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dfs)  #132 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def reachable(g: T.Any, x: T.Any) -> T.List[T.Any]:  #137 (line in Coconut source)
    """reachable :: (ToGraph t, Ord (ToVertex t)) => t -> ToVertex t -> [ToVertex t]"""  #138 (line in Coconut source)
    return _coconut_tail_call_of(_A.reachable)(toAdjacencyMap(g), x)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reachable)  #137 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def isDfsForestOf(trees: T.List[Node[T.Any]], g: T.Any) -> bool:  #142 (line in Coconut source)
    """isDfsForestOf :: (ToGraph t, Ord (ToVertex t)) => Forest (ToVertex t) -> t -> Bool"""  #143 (line in Coconut source)
    return _coconut_tail_call_of(_A.isDfsForestOf)(trees, toAdjacencyMap(g))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isDfsForestOf)  #142 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def isTopSortOf(xs: _coconut.typing.Sequence[T.Any], g: T.Any) -> bool:  #147 (line in Coconut source)
    """isTopSortOf :: (ToGraph t, Ord (ToVertex t)) => [ToVertex t] -> t -> Bool"""  #148 (line in Coconut source)
    return _coconut_tail_call_of(_A.isTopSortOf)(xs, toAdjacencyMap(g))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isTopSortOf)  #147 (line in Coconut source)


def adjacencyMap(g: T.Any) -> T.Mapping[T.Any, T.FrozenSet[T.Any]]:  #152 (line in Coconut source)
    """adjacencyMap :: (ToGraph t, Ord (ToVertex t)) => t -> Map (ToVertex t) (Set (ToVertex t))"""  #153 (line in Coconut source)
    return toAdjacencyMap(g).adjacencyMap  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjacencyMap)  #152 (line in Coconut source)


def adjacencyMapTranspose(g: T.Any) -> T.Mapping[T.Any, T.FrozenSet[T.Any]]:  #157 (line in Coconut source)
    """adjacencyMapTranspose :: (ToGraph t, Ord (ToVertex t)) => t -> Map (ToVertex t) (Set (ToVertex t))"""  #158 (line in Coconut source)
    return toAdjacencyMapTranspose(g).adjacencyMap  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjacencyMapTranspose)  #157 (line in Coconut source)


__all__ = [  #162 (line in Coconut source)
    "toAdjacencyMap",  #163 (line in Coconut source)
    "toAdjacencyMapTranspose",  #164 (line in Coconut source)
    "toGraph",  #165 (line in Coconut source)
    "foldg",  #166 (line in Coconut source)
    "isEmpty",  #167 (line in Coconut source)
    "vertexCount",  #168 (line in Coconut source)
    "edgeCount",  #169 (line in Coconut source)
    "vertexList",  #170 (line in Coconut source)
    "edgeList",  #171 (line in Coconut source)
    "vertexSet",  #172 (line in Coconut source)
    "edgeSet",  #173 (line in Coconut source)
    "adjacencyList",  #174 (line in Coconut source)
    "dfsForest",  #175 (line in Coconut source)
    "topSort",  #176 (line in Coconut source)
    "isAcyclic",  #177 (line in Coconut source)
    "hasVertex",  #178 (line in Coconut source)
    "hasEdge",  #179 (line in Coconut source)
    "preSet",  #180 (line in Coconut source)
    "postSet",  #181 (line in Coconut source)
    "dfsForestFrom",  #182 (line in Coconut source)
    "dfs",  #183 (line in Coconut source)
    "reachable",  #184 (line in Coconut source)
    "isDfsForestOf",  #185 (line in Coconut source)
    "isTopSortOf",  #186 (line in Coconut source)
    "adjacencyMap",  #187 (line in Coconut source)
    "adjacencyMapTranspose"]  #188 (line in Coconut source)
