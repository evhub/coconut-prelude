#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4e1ec487

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../../prelude-source/Algebra/Graph/Relation/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algebra.Graph.Relation (from the algebraic-graphs package): graphs as binary
relations, which are a set (the domain, whose elements are the vertices)
and the set of the pairs of its elements that are related (the edges).

    r = edges([(1, 2), (2, 3)])
    relation(r) == {(1, 2), (2, 3)}
    transitiveClosure(r) == clique([1, 2, 3])

A Relation is also an Algebra.Graph.AdjacencyMap, so all of the functions of
those take one, and give one if they're given one. For relations that are
always symmetric, reflexive, or transitive, see Symmetric, Reflexive,
Transitive, and Preorder.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

from prelude.Data.Tree import Node  #18 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import overlay  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import connect  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import fromAdjacencySets  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import isSubgraphOf  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import isEmpty  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import hasVertex  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import hasEdge  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import vertexCount  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import edgeCount  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import vertexList  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import edgeList  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import adjacencyList  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import vertexSet  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import edgeSet  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import preSet  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import postSet  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import removeVertex  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import removeEdge  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import replaceVertex  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import mergeVertices  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import transpose  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import induce  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import induceJust  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import compose  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import box  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import closure  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import reflexiveClosure  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import symmetricClosure  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import transitiveClosure  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import consistent  #19 (line in Coconut source)
import prelude.Algebra.Graph.AdjacencyMap as _AM  #49 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #52 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #59 (line in Coconut source)
class Relation(_AM.AdjacencyMap[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #52 (line in Coconut source)
    """
    data Relation a = Relation {domain :: Set a, relation :: Set (a, a)}
    """  #55 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)

    @staticmethod  #58 (line in Coconut source)
    @_coconut_tco  #59 (line in Coconut source)
    def __vertex__(x: _coconut_typevar_B_0) -> Relation[_coconut_typevar_B_0]:  #59 (line in Coconut source)
        return _coconut_tail_call_of(vertex)(x)  #59 (line in Coconut source)


    @staticmethod  #61 (line in Coconut source)
    def __mempty__() -> Relation[T.Any]:  #62 (line in Coconut source)
        return empty  #62 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #62 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #62 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #65 (line in Coconut source)

def _relation(g: _AM.AdjacencyMap[_coconut_typevar_A_1]) -> Relation[_coconut_typevar_A_1]:  #65 (line in Coconut source)
    return Relation(g.adjacencyMap)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_relation)  #65 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #68 (line in Coconut source)

@_coconut_tco  #69 (line in Coconut source)
def domain(r: Relation[_coconut_typevar_A_2]) -> T.FrozenSet[_coconut_typevar_A_2]:  #68 (line in Coconut source)
    """domain :: Relation a -> Set a"""  #69 (line in Coconut source)
    return _coconut_tail_call_of(_AM.vertexSet)(r)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(domain)  #68 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #73 (line in Coconut source)

@_coconut_tco  #74 (line in Coconut source)
def relation(r: Relation[_coconut_typevar_A_3]) -> T.FrozenSet[(_coconut.typing.Tuple[_coconut_typevar_A_3, _coconut_typevar_A_3])]:  #73 (line in Coconut source)
    """relation :: Relation a -> Set (a, a)"""  #74 (line in Coconut source)
    return _coconut_tail_call_of(_AM.edgeSet)(r)  #75 (line in Coconut source)


#: empty :: Relation a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(relation)  #73 (line in Coconut source)


empty: Relation[T.Any] = _relation(_AM.empty)  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #79 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #82 (line in Coconut source)

@_coconut_tco  #83 (line in Coconut source)
def vertex(x: _coconut_typevar_A_4) -> Relation[_coconut_typevar_A_4]:  #82 (line in Coconut source)
    """vertex :: a -> Relation a"""  #83 (line in Coconut source)
    return _coconut_tail_call_of(_relation)(_AM.vertex(x))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertex)  #82 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #87 (line in Coconut source)

@_coconut_tco  #88 (line in Coconut source)
def edge(x: _coconut_typevar_A_5, y: _coconut_typevar_A_5) -> Relation[_coconut_typevar_A_5]:  #87 (line in Coconut source)
    """edge :: Ord a => a -> a -> Relation a"""  #88 (line in Coconut source)
    return _coconut_tail_call_of(_relation)(_AM.edge(x, y))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edge)  #87 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #92 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def vertices(xs: _coconut.typing.Iterable[_coconut_typevar_A_6]) -> Relation[_coconut_typevar_A_6]:  #92 (line in Coconut source)
    """vertices :: Ord a => [a] -> Relation a"""  #93 (line in Coconut source)
    return _coconut_tail_call_of(_relation)(_AM.vertices(xs))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertices)  #92 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #97 (line in Coconut source)

@_coconut_tco  #98 (line in Coconut source)
def edges(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut_typevar_A_7])]) -> Relation[_coconut_typevar_A_7]:  #97 (line in Coconut source)
    """edges :: Ord a => [(a, a)] -> Relation a"""  #98 (line in Coconut source)
    return _coconut_tail_call_of(_relation)(_AM.edges(xs))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edges)  #97 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #102 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
def overlays(graphs: _coconut.typing.Iterable[Relation[_coconut_typevar_A_8]]) -> Relation[_coconut_typevar_A_8]:  #102 (line in Coconut source)
    """overlays :: Ord a => [Relation a] -> Relation a"""  #103 (line in Coconut source)
    return _coconut_tail_call_of(_relation)(_AM.overlays(graphs))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlays)  #102 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #108 (line in Coconut source)
def connects(graphs: _coconut.typing.Iterable[Relation[_coconut_typevar_A_9]]) -> Relation[_coconut_typevar_A_9]:  #107 (line in Coconut source)
    """connects :: Ord a => [Relation a] -> Relation a"""  #108 (line in Coconut source)
    return _coconut_tail_call_of(_relation)(_AM.connects(graphs))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connects)  #107 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #112 (line in Coconut source)

@_coconut_tco  #113 (line in Coconut source)
def path(xs: _coconut.typing.Iterable[_coconut_typevar_A_10]) -> Relation[_coconut_typevar_A_10]:  #112 (line in Coconut source)
    """path :: Ord a => [a] -> Relation a"""  #113 (line in Coconut source)
    return _coconut_tail_call_of(_relation)(_AM.path(xs))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(path)  #112 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #117 (line in Coconut source)

@_coconut_tco  #118 (line in Coconut source)
def circuit(xs: _coconut.typing.Iterable[_coconut_typevar_A_11]) -> Relation[_coconut_typevar_A_11]:  #117 (line in Coconut source)
    """circuit :: Ord a => [a] -> Relation a"""  #118 (line in Coconut source)
    return _coconut_tail_call_of(_relation)(_AM.circuit(xs))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(circuit)  #117 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #122 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def clique(xs: _coconut.typing.Iterable[_coconut_typevar_A_12]) -> Relation[_coconut_typevar_A_12]:  #122 (line in Coconut source)
    """clique :: Ord a => [a] -> Relation a"""  #123 (line in Coconut source)
    return _coconut_tail_call_of(_relation)(_AM.clique(xs))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clique)  #122 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #127 (line in Coconut source)

@_coconut_tco  #128 (line in Coconut source)
def biclique(xs: _coconut.typing.Iterable[_coconut_typevar_A_13], ys: _coconut.typing.Iterable[_coconut_typevar_A_13]) -> Relation[_coconut_typevar_A_13]:  #127 (line in Coconut source)
    """biclique :: Ord a => [a] -> [a] -> Relation a"""  #128 (line in Coconut source)
    return _coconut_tail_call_of(_relation)(_AM.biclique(xs, ys))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biclique)  #127 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #132 (line in Coconut source)

@_coconut_tco  #133 (line in Coconut source)
def star(x: _coconut_typevar_A_14, ys: _coconut.typing.Iterable[_coconut_typevar_A_14]) -> Relation[_coconut_typevar_A_14]:  #132 (line in Coconut source)
    """star :: Ord a => a -> [a] -> Relation a"""  #133 (line in Coconut source)
    return _coconut_tail_call_of(_relation)(_AM.star(x, ys))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(star)  #132 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #137 (line in Coconut source)

@_coconut_tco  #138 (line in Coconut source)
def stars(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_15, _coconut.typing.Iterable[_coconut_typevar_A_15]])]) -> Relation[_coconut_typevar_A_15]:  #137 (line in Coconut source)
    """stars :: Ord a => [(a, [a])] -> Relation a"""  #138 (line in Coconut source)
    return _coconut_tail_call_of(_relation)(_AM.stars(xs))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stars)  #137 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #142 (line in Coconut source)

@_coconut_tco  #143 (line in Coconut source)
def tree(t: Node[_coconut_typevar_A_16]) -> Relation[_coconut_typevar_A_16]:  #142 (line in Coconut source)
    """tree :: Ord a => Tree a -> Relation a"""  #143 (line in Coconut source)
    return _coconut_tail_call_of(_relation)(_AM.tree(t))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tree)  #142 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #147 (line in Coconut source)

@_coconut_tco  #148 (line in Coconut source)
def forest(trees: _coconut.typing.Iterable[Node[_coconut_typevar_A_17]]) -> Relation[_coconut_typevar_A_17]:  #147 (line in Coconut source)
    """forest :: Ord a => Forest a -> Relation a"""  #148 (line in Coconut source)
    return _coconut_tail_call_of(_relation)(_AM.forest(trees))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forest)  #147 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #152 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #152 (line in Coconut source)

@_coconut_tco  #153 (line in Coconut source)
def gmap(func: _coconut.typing.Callable[[_coconut_typevar_A_18], _coconut_typevar_B_1], r: Relation[_coconut_typevar_A_18]) -> Relation[_coconut_typevar_B_1]:  #152 (line in Coconut source)
    """gmap :: Ord b => (a -> b) -> Relation a -> Relation b"""  #153 (line in Coconut source)
    return _coconut_tail_call_of(_relation)(_AM.gmap(func, r))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gmap)  #152 (line in Coconut source)


__all__ = [  #157 (line in Coconut source)
    "Relation",  #158 (line in Coconut source)
    "domain",  #159 (line in Coconut source)
    "relation",  #160 (line in Coconut source)
    "empty",  #161 (line in Coconut source)
    "vertex",  #162 (line in Coconut source)
    "edge",  #163 (line in Coconut source)
    "vertices",  #164 (line in Coconut source)
    "edges",  #165 (line in Coconut source)
    "overlays",  #166 (line in Coconut source)
    "connects",  #167 (line in Coconut source)
    "path",  #168 (line in Coconut source)
    "circuit",  #169 (line in Coconut source)
    "clique",  #170 (line in Coconut source)
    "biclique",  #171 (line in Coconut source)
    "star",  #172 (line in Coconut source)
    "stars",  #173 (line in Coconut source)
    "tree",  #174 (line in Coconut source)
    "forest",  #175 (line in Coconut source)
    "gmap",  #176 (line in Coconut source)
    "overlay",  #177 (line in Coconut source)
    "connect",  #178 (line in Coconut source)
    "fromAdjacencySets",  #179 (line in Coconut source)
    "isSubgraphOf",  #180 (line in Coconut source)
    "isEmpty",  #181 (line in Coconut source)
    "hasVertex",  #182 (line in Coconut source)
    "hasEdge",  #183 (line in Coconut source)
    "vertexCount",  #184 (line in Coconut source)
    "edgeCount",  #185 (line in Coconut source)
    "vertexList",  #186 (line in Coconut source)
    "edgeList",  #187 (line in Coconut source)
    "adjacencyList",  #188 (line in Coconut source)
    "vertexSet",  #189 (line in Coconut source)
    "edgeSet",  #190 (line in Coconut source)
    "preSet",  #191 (line in Coconut source)
    "postSet",  #192 (line in Coconut source)
    "removeVertex",  #193 (line in Coconut source)
    "removeEdge",  #194 (line in Coconut source)
    "replaceVertex",  #195 (line in Coconut source)
    "mergeVertices",  #196 (line in Coconut source)
    "transpose",  #197 (line in Coconut source)
    "induce",  #198 (line in Coconut source)
    "induceJust",  #199 (line in Coconut source)
    "compose",  #200 (line in Coconut source)
    "box",  #201 (line in Coconut source)
    "closure",  #202 (line in Coconut source)
    "reflexiveClosure",  #203 (line in Coconut source)
    "symmetricClosure",  #204 (line in Coconut source)
    "transitiveClosure",  #205 (line in Coconut source)
    "consistent"]  #206 (line in Coconut source)
