#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x164fc757

# Compiled with Coconut version 3.4.0-post_dev75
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

from prelude.Data.Tree import Node  #18 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import overlay  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import connect  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import fromAdjacencySets  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import isSubgraphOf  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import isEmpty  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import hasVertex  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import hasEdge  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import vertexCount  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import edgeCount  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import vertexList  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import edgeList  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import adjacencyList  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import vertexSet  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import edgeSet  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import preSet  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import postSet  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import removeVertex  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import removeEdge  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import replaceVertex  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import mergeVertices  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import transpose  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import induce  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import induceJust  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import compose  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import box  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import closure  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import reflexiveClosure  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import symmetricClosure  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import transitiveClosure  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import consistent  # NOQA (re-exported)  #19 (line in Coconut source)
import prelude.Algebra.Graph.AdjacencyMap as _AM  #25 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #28 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #35 (line in Coconut source)
class Relation(_AM.AdjacencyMap[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
    """
    data Relation a = Relation {domain :: Set a, relation :: Set (a, a)}
    """  #31 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)

    @staticmethod  #34 (line in Coconut source)
    @_coconut_tco  #35 (line in Coconut source)
    def __vertex__(x: _coconut_typevar_B_0) -> Relation[_coconut_typevar_B_0]:  #35 (line in Coconut source)
        return _coconut_tail_call_of(vertex)(x)  #35 (line in Coconut source)


    @staticmethod  #37 (line in Coconut source)
    def __mempty__() -> Relation[T.Any]:  #38 (line in Coconut source)
        return empty  #38 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #38 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #38 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #41 (line in Coconut source)

def _relation(g: _AM.AdjacencyMap[_coconut_typevar_A_1]) -> Relation[_coconut_typevar_A_1]:  #41 (line in Coconut source)
    return Relation(g.adjacencyMap)  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_relation)  #41 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #44 (line in Coconut source)

@_coconut_tco  #45 (line in Coconut source)
def domain(r: Relation[_coconut_typevar_A_2]) -> T.FrozenSet[_coconut_typevar_A_2]:  #44 (line in Coconut source)
    """domain :: Relation a -> Set a"""  #45 (line in Coconut source)
    return _coconut_tail_call_of(_AM.vertexSet)(r)  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(domain)  #44 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #49 (line in Coconut source)

@_coconut_tco  #50 (line in Coconut source)
def relation(r: Relation[_coconut_typevar_A_3]) -> T.FrozenSet[(_coconut.typing.Tuple[_coconut_typevar_A_3, _coconut_typevar_A_3])]:  #49 (line in Coconut source)
    """relation :: Relation a -> Set (a, a)"""  #50 (line in Coconut source)
    return _coconut_tail_call_of(_AM.edgeSet)(r)  #51 (line in Coconut source)


#: empty :: Relation a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(relation)  #49 (line in Coconut source)


empty: Relation[T.Any] = _relation(_AM.empty)  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #58 (line in Coconut source)

@_coconut_tco  #59 (line in Coconut source)
def vertex(x: _coconut_typevar_A_4) -> Relation[_coconut_typevar_A_4]:  #58 (line in Coconut source)
    """vertex :: a -> Relation a"""  #59 (line in Coconut source)
    return _coconut_tail_call_of(_relation)(_AM.vertex(x))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertex)  #58 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #63 (line in Coconut source)

@_coconut_tco  #64 (line in Coconut source)
def edge(x: _coconut_typevar_A_5, y: _coconut_typevar_A_5) -> Relation[_coconut_typevar_A_5]:  #63 (line in Coconut source)
    """edge :: Ord a => a -> a -> Relation a"""  #64 (line in Coconut source)
    return _coconut_tail_call_of(_relation)(_AM.edge(x, y))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edge)  #63 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #68 (line in Coconut source)

@_coconut_tco  #69 (line in Coconut source)
def vertices(xs: _coconut.typing.Iterable[_coconut_typevar_A_6]) -> Relation[_coconut_typevar_A_6]:  #68 (line in Coconut source)
    """vertices :: Ord a => [a] -> Relation a"""  #69 (line in Coconut source)
    return _coconut_tail_call_of(_relation)(_AM.vertices(xs))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertices)  #68 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #73 (line in Coconut source)

@_coconut_tco  #74 (line in Coconut source)
def edges(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut_typevar_A_7])]) -> Relation[_coconut_typevar_A_7]:  #73 (line in Coconut source)
    """edges :: Ord a => [(a, a)] -> Relation a"""  #74 (line in Coconut source)
    return _coconut_tail_call_of(_relation)(_AM.edges(xs))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edges)  #73 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #78 (line in Coconut source)

@_coconut_tco  #79 (line in Coconut source)
def overlays(graphs: _coconut.typing.Iterable[Relation[_coconut_typevar_A_8]]) -> Relation[_coconut_typevar_A_8]:  #78 (line in Coconut source)
    """overlays :: Ord a => [Relation a] -> Relation a"""  #79 (line in Coconut source)
    return _coconut_tail_call_of(_relation)(_AM.overlays(graphs))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlays)  #78 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #83 (line in Coconut source)

@_coconut_tco  #84 (line in Coconut source)
def connects(graphs: _coconut.typing.Iterable[Relation[_coconut_typevar_A_9]]) -> Relation[_coconut_typevar_A_9]:  #83 (line in Coconut source)
    """connects :: Ord a => [Relation a] -> Relation a"""  #84 (line in Coconut source)
    return _coconut_tail_call_of(_relation)(_AM.connects(graphs))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connects)  #83 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #88 (line in Coconut source)

@_coconut_tco  #89 (line in Coconut source)
def path(xs: _coconut.typing.Iterable[_coconut_typevar_A_10]) -> Relation[_coconut_typevar_A_10]:  #88 (line in Coconut source)
    """path :: Ord a => [a] -> Relation a"""  #89 (line in Coconut source)
    return _coconut_tail_call_of(_relation)(_AM.path(xs))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(path)  #88 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #93 (line in Coconut source)

@_coconut_tco  #94 (line in Coconut source)
def circuit(xs: _coconut.typing.Iterable[_coconut_typevar_A_11]) -> Relation[_coconut_typevar_A_11]:  #93 (line in Coconut source)
    """circuit :: Ord a => [a] -> Relation a"""  #94 (line in Coconut source)
    return _coconut_tail_call_of(_relation)(_AM.circuit(xs))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(circuit)  #93 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #98 (line in Coconut source)

@_coconut_tco  #99 (line in Coconut source)
def clique(xs: _coconut.typing.Iterable[_coconut_typevar_A_12]) -> Relation[_coconut_typevar_A_12]:  #98 (line in Coconut source)
    """clique :: Ord a => [a] -> Relation a"""  #99 (line in Coconut source)
    return _coconut_tail_call_of(_relation)(_AM.clique(xs))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clique)  #98 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #103 (line in Coconut source)

@_coconut_tco  #104 (line in Coconut source)
def biclique(xs: _coconut.typing.Iterable[_coconut_typevar_A_13], ys: _coconut.typing.Iterable[_coconut_typevar_A_13]) -> Relation[_coconut_typevar_A_13]:  #103 (line in Coconut source)
    """biclique :: Ord a => [a] -> [a] -> Relation a"""  #104 (line in Coconut source)
    return _coconut_tail_call_of(_relation)(_AM.biclique(xs, ys))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biclique)  #103 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #108 (line in Coconut source)

@_coconut_tco  #109 (line in Coconut source)
def star(x: _coconut_typevar_A_14, ys: _coconut.typing.Iterable[_coconut_typevar_A_14]) -> Relation[_coconut_typevar_A_14]:  #108 (line in Coconut source)
    """star :: Ord a => a -> [a] -> Relation a"""  #109 (line in Coconut source)
    return _coconut_tail_call_of(_relation)(_AM.star(x, ys))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(star)  #108 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #113 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def stars(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_15, _coconut.typing.Iterable[_coconut_typevar_A_15]])]) -> Relation[_coconut_typevar_A_15]:  #113 (line in Coconut source)
    """stars :: Ord a => [(a, [a])] -> Relation a"""  #114 (line in Coconut source)
    return _coconut_tail_call_of(_relation)(_AM.stars(xs))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stars)  #113 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #118 (line in Coconut source)

@_coconut_tco  #119 (line in Coconut source)
def tree(t: Node[_coconut_typevar_A_16]) -> Relation[_coconut_typevar_A_16]:  #118 (line in Coconut source)
    """tree :: Ord a => Tree a -> Relation a"""  #119 (line in Coconut source)
    return _coconut_tail_call_of(_relation)(_AM.tree(t))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tree)  #118 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #123 (line in Coconut source)

@_coconut_tco  #124 (line in Coconut source)
def forest(trees: _coconut.typing.Iterable[Node[_coconut_typevar_A_17]]) -> Relation[_coconut_typevar_A_17]:  #123 (line in Coconut source)
    """forest :: Ord a => Forest a -> Relation a"""  #124 (line in Coconut source)
    return _coconut_tail_call_of(_relation)(_AM.forest(trees))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forest)  #123 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #128 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #128 (line in Coconut source)

@_coconut_tco  #129 (line in Coconut source)
def gmap(func: _coconut.typing.Callable[[_coconut_typevar_A_18], _coconut_typevar_B_1], r: Relation[_coconut_typevar_A_18]) -> Relation[_coconut_typevar_B_1]:  #128 (line in Coconut source)
    """gmap :: Ord b => (a -> b) -> Relation a -> Relation b"""  #129 (line in Coconut source)
    return _coconut_tail_call_of(_relation)(_AM.gmap(func, r))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gmap)  #128 (line in Coconut source)


__all__ = [  #133 (line in Coconut source)
    "Relation",  #134 (line in Coconut source)
    "domain",  #135 (line in Coconut source)
    "relation",  #136 (line in Coconut source)
    "empty",  #137 (line in Coconut source)
    "vertex",  #138 (line in Coconut source)
    "edge",  #139 (line in Coconut source)
    "vertices",  #140 (line in Coconut source)
    "edges",  #141 (line in Coconut source)
    "overlays",  #142 (line in Coconut source)
    "connects",  #143 (line in Coconut source)
    "path",  #144 (line in Coconut source)
    "circuit",  #145 (line in Coconut source)
    "clique",  #146 (line in Coconut source)
    "biclique",  #147 (line in Coconut source)
    "star",  #148 (line in Coconut source)
    "stars",  #149 (line in Coconut source)
    "tree",  #150 (line in Coconut source)
    "forest",  #151 (line in Coconut source)
    "gmap",  #152 (line in Coconut source)
    "overlay",  #153 (line in Coconut source)
    "connect",  #154 (line in Coconut source)
    "fromAdjacencySets",  #155 (line in Coconut source)
    "isSubgraphOf",  #156 (line in Coconut source)
    "isEmpty",  #157 (line in Coconut source)
    "hasVertex",  #158 (line in Coconut source)
    "hasEdge",  #159 (line in Coconut source)
    "vertexCount",  #160 (line in Coconut source)
    "edgeCount",  #161 (line in Coconut source)
    "vertexList",  #162 (line in Coconut source)
    "edgeList",  #163 (line in Coconut source)
    "adjacencyList",  #164 (line in Coconut source)
    "vertexSet",  #165 (line in Coconut source)
    "edgeSet",  #166 (line in Coconut source)
    "preSet",  #167 (line in Coconut source)
    "postSet",  #168 (line in Coconut source)
    "removeVertex",  #169 (line in Coconut source)
    "removeEdge",  #170 (line in Coconut source)
    "replaceVertex",  #171 (line in Coconut source)
    "mergeVertices",  #172 (line in Coconut source)
    "transpose",  #173 (line in Coconut source)
    "induce",  #174 (line in Coconut source)
    "induceJust",  #175 (line in Coconut source)
    "compose",  #176 (line in Coconut source)
    "box",  #177 (line in Coconut source)
    "closure",  #178 (line in Coconut source)
    "reflexiveClosure",  #179 (line in Coconut source)
    "symmetricClosure",  #180 (line in Coconut source)
    "transitiveClosure",  #181 (line in Coconut source)
    "consistent"]  #182 (line in Coconut source)
