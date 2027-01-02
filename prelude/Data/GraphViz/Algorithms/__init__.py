#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf68a1ccf

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/GraphViz/Algorithms/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.GraphViz.Algorithms: graphs in the order that Graphviz's canonical ones
have, and graphs without the edges that say nothing new.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.deriving import Ord  #8 (line in Coconut source)
from prelude.base.deriving import Read  #8 (line in Coconut source)
from prelude.base.deriving import deriving  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Complete import Attribute  #10 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Complete import defaultAttributeValue  #10 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Same import toSAttr  #14 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Same import union  #14 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Same import unSame  #14 (line in Coconut source)
from prelude.Data.GraphViz.Types import ClusterLookup  #15 (line in Coconut source)
from prelude.Data.GraphViz.Types import DotRepr  #15 (line in Coconut source)
from prelude.Data.GraphViz.Types import NodeLookup  #15 (line in Coconut source)
from prelude.Data.GraphViz.Types import edgeInformationClean  #15 (line in Coconut source)
from prelude.Data.GraphViz.Types import getID  #15 (line in Coconut source)
from prelude.Data.GraphViz.Types import graphIsDirected  #15 (line in Coconut source)
from prelude.Data.GraphViz.Types import graphIsStrict  #15 (line in Coconut source)
from prelude.Data.GraphViz.Types import graphStructureInformationClean  #15 (line in Coconut source)
from prelude.Data.GraphViz.Types import nodeInformationClean  #15 (line in Coconut source)
from prelude.Data.GraphViz.Types.Canonical import DotEdge  #26 (line in Coconut source)
from prelude.Data.GraphViz.Types.Canonical import DotGraph  #26 (line in Coconut source)
from prelude.Data.GraphViz.Types.Canonical import DotNode  #26 (line in Coconut source)
from prelude.Data.GraphViz.Types.Canonical import DotSG  #26 (line in Coconut source)
from prelude.Data.GraphViz.Types.Canonical import DotStmts  #26 (line in Coconut source)
from prelude.Data.GraphViz.Types.Canonical import GlobalAttributes  #26 (line in Coconut source)
from prelude.Data.GraphViz.Types.Canonical import GraphID  #26 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import partitionGlobal  #35 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import unPartitionGlobal  #35 (line in Coconut source)


@deriving(Ord, Read)  #41 (line in Coconut source)
class COpts(_coconut.NamedTuple("COpts", [("edgesInClusters", 'bool'), ("groupAttributes", 'bool')])):  #42 (line in Coconut source)
    """
    data CanonicaliseOptions = COpts {edgesInClusters, groupAttributes :: Bool}
    -- whether edges are put into the clusters that both of their nodes are in,
    --  and whether what all of the nodes or edges somewhere have becomes global
    """  #47 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('edgesInClusters', 'groupAttributes')  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        edgesInClusters: bool  #42 (line in Coconut source)
        groupAttributes: bool  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (edgesInClusters, groupAttributes,) = _coconut.data_field_getters(2)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    def __new__(cls, edgesInClusters: bool=True, groupAttributes: bool=True):  #42 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (edgesInClusters, groupAttributes))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #42 (line in Coconut source)
        _field_defaults = {"edgesInClusters": __new__.__defaults__[0], "groupAttributes": __new__.__defaults__[1]}  #42 (line in Coconut source)
    __record_syntax__ = True  #48 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('edgesInClusters', 'groupAttributes'))  #48 (line in Coconut source)

if TYPE_CHECKING:  #51 (line in Coconut source)
    CanonicaliseOptions = _coconut.TypeAliasType("CanonicaliseOptions", 'COpts')  # type: _coconut.typing.TypeAlias  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    CanonicaliseOptions = _coconut_type_alias('CanonicaliseOptions', 'COpts', _coconut.globals())  #51 (line in Coconut source)


defaultCanonOptions = COpts()  #53 (line in Coconut source)

#: dotLikeOptions :: CanonicaliseOptions
#: -- like dot -Tcanon
dotLikeOptions = COpts(groupAttributes=False)  #57 (line in Coconut source)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #60 (line in Coconut source)

@_coconut_tco  #65 (line in Coconut source)
def canonicalise(graph: DotRepr[_coconut_typevar_N_0]) -> DotGraph[_coconut_typevar_N_0]:  #60 (line in Coconut source)
    """
    canonicalise :: DotRepr dg n => dg n -> DotGraph n
    -- the same graph with each node in one place, where it isn't kept what
    --  order things were in, which can change how it's drawn
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(canonicaliseOptions)(defaultCanonOptions, graph)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(canonicalise)  #60 (line in Coconut source)


_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #69 (line in Coconut source)

@_coconut_tco  #75 (line in Coconut source)
def canonicaliseOptions(  #69 (line in Coconut source)
    options: CanonicaliseOptions,  #70 (line in Coconut source)
    graph: DotRepr[_coconut_typevar_N_1]  #71 (line in Coconut source)
    ) -> DotGraph[_coconut_typevar_N_1]:  #72 (line in Coconut source)
    """
    canonicaliseOptions :: DotRepr dg n => CanonicaliseOptions -> dg n -> DotGraph n
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(_canonical)(options, graph, edgeInformationClean(True, graph))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(canonicaliseOptions)  #69 (line in Coconut source)


_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #79 (line in Coconut source)

@_coconut_tco  #84 (line in Coconut source)
def transitiveReduction(graph: DotRepr[_coconut_typevar_N_2]) -> DotGraph[_coconut_typevar_N_2]:  #79 (line in Coconut source)
    """
    transitiveReduction :: DotRepr dg n => dg n -> DotGraph n
    -- canonicalise, for a directed graph without its edges between nodes that
    --  are also connected by a longer path, which often makes it easier to read
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(transitiveReductionOptions)(defaultCanonOptions, graph)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transitiveReduction)  #79 (line in Coconut source)


_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", infer_variance=True)  #88 (line in Coconut source)

@_coconut_tco  #94 (line in Coconut source)
def transitiveReductionOptions(  #88 (line in Coconut source)
    options: CanonicaliseOptions,  #89 (line in Coconut source)
    graph: DotRepr[_coconut_typevar_N_3]  #90 (line in Coconut source)
    ) -> DotGraph[_coconut_typevar_N_3]:  #91 (line in Coconut source)
    """
    transitiveReductionOptions :: DotRepr dg n => CanonicaliseOptions -> dg n -> DotGraph n
    """  #94 (line in Coconut source)
    _coconut_where_edges_0 = edgeInformationClean(True, graph)  #98 (line in Coconut source)


    # Canonicalisation:


    #: a list of the clusters that something is in, and it
    return _coconut_tail_call_of(_canonical)(  #95 (line in Coconut source)
        options, graph, _reduced(_coconut_where_edges_0) if graphIsDirected(graph) else _coconut_where_edges_0)  #96 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(transitiveReductionOptions)  #88 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #105 (line in Coconut source)
if TYPE_CHECKING:  #105 (line in Coconut source)
    _Located = _coconut.TypeAliasType("_Located", '(_coconut.typing.Tuple[T.Tuple[Maybe[GraphID], ...], _coconut_typevar_A_0])', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #105 (line in Coconut source)
else:  #105 (line in Coconut source)
    _Located = _coconut_type_alias('_Located', '(_coconut.typing.Tuple[T.Tuple[Maybe[GraphID], ...], _coconut_typevar_A_0])', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #105 (line in Coconut source)



@_coconut_tco  #108 (line in Coconut source)
def _canonical(  #108 (line in Coconut source)
    options: CanonicaliseOptions,  #109 (line in Coconut source)
    graph: DotRepr[T.Any],  #110 (line in Coconut source)
    edges: _coconut.typing.Sequence[DotEdge[T.Any]]  #111 (line in Coconut source)
    ) -> DotGraph[T.Any]:  #112 (line in Coconut source)
    globs, clusters = graphStructureInformationClean(graph)  #113 (line in Coconut source)
    nodes = nodeInformationClean(True, graph)  #114 (line in Coconut source)
    located = [  #115 (line in Coconut source)
        (_common_clusters(nodes, edge) if options.edgesInClusters else (), edge)  #116 (line in Coconut source)
        for edge in edges]  #117 (line in Coconut source)
    statements = _statements(options, clusters, globs.attrs, [(path, DotNode(n, attributes)) for n, (path, attributes) in nodes.items()], located)  # type: ignore  #119 (line in Coconut source)
    return _coconut_tail_call_of(DotGraph)(  #126 (line in Coconut source)
        graphIsStrict(graph), graphIsDirected(graph), getID(graph), statements)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_canonical)  #108 (line in Coconut source)


def _common_clusters(  #131 (line in Coconut source)
    nodes: NodeLookup,  #132 (line in Coconut source)
    edge: DotEdge[T.Any]  #133 (line in Coconut source)
    ) -> T.Tuple[Maybe[GraphID], ...]:  #134 (line in Coconut source)
    """The clusters that both of an edge's nodes are in."""  #135 (line in Coconut source)
    return tuple(  #136 (line in Coconut source)
        (a  #137 (line in Coconut source)
        for a, _ in takewhile(  #138 (line in Coconut source)
            (lambda ab: ab[0] == ab[1]),  #139 (line in Coconut source)
            zip(nodes[edge.fromNode][0], nodes[edge.toNode][0]))))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_common_clusters)  #131 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def _statements(  #145 (line in Coconut source)
    options: CanonicaliseOptions,  #146 (line in Coconut source)
    clusters: ClusterLookup,  #147 (line in Coconut source)
    globs: _coconut.typing.Sequence[Attribute],  #148 (line in Coconut source)
    nodes: _coconut.typing.Sequence[_Located[DotNode[T.Any]]],  #149 (line in Coconut source)
    edges: _coconut.typing.Sequence[_Located[DotEdge[T.Any]]]  #150 (line in Coconut source)
    ) -> DotStmts[T.Any]:  #151 (line in Coconut source)
    """
    What's in the graph or a cluster: the clusters that nodes are in, in
    order, and the nodes and edges that are here.
    """  #155 (line in Coconut source)
    inner_nodes = collectby(((lambda _coconut_obj: _coconut_obj[0][_coconut.slice(None, 1)]) if TYPE_CHECKING else _coconut_attritemgetter(None, (False, (0)), (False, (_coconut.slice(None, 1))))), nodes)  #156 (line in Coconut source)
    inner_edges = collectby(((lambda _coconut_obj: _coconut_obj[0][_coconut.slice(None, 1)]) if TYPE_CHECKING else _coconut_attritemgetter(None, (False, (0)), (False, (_coconut.slice(None, 1))))), edges)  #157 (line in Coconut source)
    inside = [DotSG(True, name, _statements(options, clusters, clusters[name][1].attrs, _one_further(inner_nodes[(name,)]), _one_further(inner_edges.get((name,), [])))) for name, in sorted((path for path in inner_nodes if path))]  # type: ignore  #158 (line in Coconut source)
    here = DotStmts([],  #172 (line in Coconut source)
        inside,  #174 (line in Coconut source)
        [node for _, node in inner_nodes.get((), [])],  #175 (line in Coconut source)
        [edge for _, edge in inner_edges.get((), [])])  #176 (line in Coconut source)
    return _coconut_tail_call_of(_with_globals)(options, globs, here)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_statements)  #145 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #181 (line in Coconut source)

def _one_further(located: _coconut.typing.Sequence[_Located[_coconut_typevar_A_1]]) -> T.List[_Located[_coconut_typevar_A_1]]:  #181 (line in Coconut source)
    return [(path[1:], x) for path, x in located]  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one_further)  #181 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def _with_globals(  #185 (line in Coconut source)
    options: CanonicaliseOptions,  #186 (line in Coconut source)
    globs: _coconut.typing.Sequence[Attribute],  #187 (line in Coconut source)
    here: DotStmts[T.Any]  #188 (line in Coconut source)
    ) -> DotStmts[T.Any]:  #189 (line in Coconut source)
    """
    Statements with their attributes, and those that everything here has made
    global, so that they can be left out of the clusters.
    """  #193 (line in Coconut source)
    inside = [sub.subGraphStmts for sub in here.subGraphs]  #194 (line in Coconut source)
    theirs = [partitionGlobal(statements.attrStmts) for statements in inside]  #195 (line in Coconut source)
    node_globs = _common(  #196 (line in Coconut source)
        options,  #197 (line in Coconut source)
        [ns for (_, ns, _), sub in zip(theirs, inside) if _has_any(((lambda _coconut_obj: _coconut_obj.nodeStmts) if TYPE_CHECKING else _coconut.operator.attrgetter("nodeStmts")), sub)],  #198 (line in Coconut source)
        [node.nodeAttributes for node in here.nodeStmts])  #199 (line in Coconut source)
    edge_globs = _common(  #201 (line in Coconut source)
        options,  #202 (line in Coconut source)
        [es for (_, _, es), sub in zip(theirs, inside) if _has_any(((lambda _coconut_obj: _coconut_obj.edgeStmts) if TYPE_CHECKING else _coconut.operator.attrgetter("edgeStmts")), sub)],  #203 (line in Coconut source)
        [edge.edgeAttributes for edge in here.edgeStmts])  #204 (line in Coconut source)
    return _coconut_tail_call_of(DotStmts)(  #206 (line in Coconut source)
        _nonempty(unPartitionGlobal(globs, node_globs, edge_globs)), [  #207 (line in Coconut source)
            sub._replace(  #209 (line in Coconut source)
                subGraphStmts=statements._replace(  #210 (line in Coconut source)
                    attrStmts=_nonempty(  #211 (line in Coconut source)
                        unPartitionGlobal(  #212 (line in Coconut source)
                            _overriding(globs, gs),  #213 (line in Coconut source)
                            _without(ns, node_globs),  #214 (line in Coconut source)
                            _without(es, edge_globs)))))  #215 (line in Coconut source)
            for sub, statements, (gs, ns, es) in zip(here.subGraphs, inside, theirs)], [  #220 (line in Coconut source)
            node._replace(nodeAttributes=_without(node.nodeAttributes, node_globs))  #223 (line in Coconut source)
            for node in here.nodeStmts], [  #224 (line in Coconut source)
            edge._replace(edgeAttributes=_without(edge.edgeAttributes, edge_globs))  #227 (line in Coconut source)
            for edge in here.edgeStmts])  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_globals)  #185 (line in Coconut source)


def _nonempty(statements: _coconut.typing.Iterable[GlobalAttributes]) -> T.List[GlobalAttributes]:  #233 (line in Coconut source)
    return [statement for statement in statements if statement.attrs]  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonempty)  #233 (line in Coconut source)


def _without(attributes: _coconut.typing.Iterable[Attribute], others: _coconut.typing.Sequence[Attribute]) -> T.List[Attribute]:  #237 (line in Coconut source)
    return [attribute for attribute in attributes if attribute not in others]  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without)  #237 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def _overriding(globs: _coconut.typing.Sequence[Attribute], attributes: _coconut.typing.Sequence[Attribute]) -> T.List[Attribute]:  #241 (line in Coconut source)
    """
    A cluster's attributes, inside of something with globs: without what's the
    same, and with the default values of the ones that it doesn't have.
    """  #245 (line in Coconut source)
    _coconut_where_defaults_0 = [  #247 (line in Coconut source)
        default.x  #248 (line in Coconut source)
        for attribute in globs  #249 (line in Coconut source)
        for default in [defaultAttributeValue(attribute),] if  #250 (line in Coconut source)
        (isinstance)(default, Just) and default.x != attribute]  #251 (line in Coconut source)


    return _coconut_tail_call_of(_without)(unSame((union)(toSAttr(attributes), toSAttr(_coconut_where_defaults_0))), globs)  #246 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_overriding)  #241 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def _common(  #255 (line in Coconut source)
    options: CanonicaliseOptions,  #256 (line in Coconut source)
    theirs: _coconut.typing.Sequence[_coconut.typing.Sequence[Attribute]],  #257 (line in Coconut source)
    ours: _coconut.typing.Sequence[_coconut.typing.Sequence[Attribute]]  #258 (line in Coconut source)
    ) -> T.List[Attribute]:  #259 (line in Coconut source)
    """The attributes that all of some things have, if there's more than one of them."""  #260 (line in Coconut source)
    if options.groupAttributes:  #261 (line in Coconut source)
        return _coconut_tail_call_of(_shared)([*theirs, *ours])  #261 (line in Coconut source)
    return []  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_common)  #255 (line in Coconut source)


if TYPE_CHECKING:  #264 (line in Coconut source)
    def _shared(lists: _coconut.typing.Sequence[_coconut.typing.Sequence[Attribute]]) -> T.List[Attribute]:  #264 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((lists,)))  #266 (line in Coconut source)
        if (_coconut.isinstance(lists, _coconut.abc.Sequence) and not _coconut.isinstance(lists, (_coconut.str, _coconut.bytes)) and _coconut.len(lists) == 0 or _coconut.isinstance(lists, _coconut.abc.Sequence) and not _coconut.isinstance(lists, (_coconut.str, _coconut.bytes)) and _coconut.len(lists) == 1):  #266 (line in Coconut source)
            return []  #266 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((lists,)))  #267 (line in Coconut source)
        _coconut_case_item_0 = lists  #267 (line in Coconut source)
        if _coconut.bool():  #267 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #267 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 1  #267 (line in Coconut source)
            first = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #267 (line in Coconut source)
            others = _coconut.list(_coconut_case_item_0)[1:]  #267 (line in Coconut source)
            return [a for a in unSame(toSAttr(first)) if all((a in other for other in others))]  #268 (line in Coconut source)


        raise _coconut.NotImplementedError  #264 (line in Coconut source)
else:  #264 (line in Coconut source)
    @_coconut_match_params('1 lists', {"lists": '_coconut.typing.Sequence[_coconut.typing.Sequence[Attribute]]', "return": 'T.List[Attribute]'})  #264 (line in Coconut source)
    def _shared(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #264 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #264 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #264 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #264 (line in Coconut source)
        if not _coconut_match_check_0:  #266 (line in Coconut source)
            if _coconut_match_args_len == 1:  #266 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #266 (line in Coconut source)
                if not _coconut_match_kwargs:  #266 (line in Coconut source)
                    _coconut_match_check_0 = True  #266 (line in Coconut source)
            _coconut_match_temp_1 = False  #266 (line in Coconut source)
            _coconut_match_temp_2 = False  #266 (line in Coconut source)
            if _coconut_match_check_0:  #266 (line in Coconut source)
                _coconut_match_check_0 = False  #266 (line in Coconut source)
                if not _coconut_match_check_0:  #266 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 0):  #266 (line in Coconut source)
                        _coconut_match_check_0 = True  #266 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #266 (line in Coconut source)
                        _coconut_match_temp_1 = True  #266 (line in Coconut source)

                if not _coconut_match_check_0:  #266 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_0  #266 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 1):  #266 (line in Coconut source)
                        _coconut_match_check_0 = True  #266 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #266 (line in Coconut source)
                        _coconut_match_temp_2 = True  #266 (line in Coconut source)

            if _coconut_match_check_0:  #266 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (_coconut_match_temp_1 or _coconut_match_temp_2):  #266 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([] | [_])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #266 (line in Coconut source)

                return []  #266 (line in Coconut source)

        if not _coconut_match_check_0:  #267 (line in Coconut source)
            if _coconut_match_args_len == 1:  #267 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)):  #267 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut.list(_coconut_match_args[0]) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #267 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_4) >= 1:  #267 (line in Coconut source)
                        _coconut_match_set_name_first = _coconut_match_temp_4[0]  #267 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4[1:]  #267 (line in Coconut source)
                        _coconut_match_set_name_others = _coconut_match_temp_5  #267 (line in Coconut source)
                        if not _coconut_match_kwargs:  #267 (line in Coconut source)
                            _coconut_match_check_0 = True  #267 (line in Coconut source)
            if _coconut_match_check_0:  #267 (line in Coconut source)
                first = _coconut_match_set_name_first  #267 (line in Coconut source)
                others = _coconut_match_set_name_others  #267 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #267 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([first, *others])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #267 (line in Coconut source)

                return [a for a in unSame(toSAttr(first)) if all((a in other for other in others))]  #268 (line in Coconut source)



        if _coconut_match_check_0 is False:  #264 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shared', _coconut_match_args, _coconut_match_kwargs)  #264 (line in Coconut source)




def _has_any(items: _coconut.typing.Callable[[DotStmts[T.Any]], _coconut.typing.Sequence[T.Any]], statements: DotStmts[T.Any]) -> bool:  #271 (line in Coconut source)
    return bool(items(statements)) or any(  #272 (line in Coconut source)
        (_has_any(items, sub.subGraphStmts) for sub in statements.subGraphs))  #273 (line in Coconut source)


# Transitive reduction:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has_any)  #271 (line in Coconut source)


if TYPE_CHECKING:  #280 (line in Coconut source)
    _Tagged = _coconut.TypeAliasType("_Tagged", '(_coconut.typing.Tuple[int, DotEdge[T.Any]])')  # type: _coconut.typing.TypeAlias  #280 (line in Coconut source)
else:  #280 (line in Coconut source)
    _Tagged = _coconut_type_alias('_Tagged', '(_coconut.typing.Tuple[int, DotEdge[T.Any]])', _coconut.globals())  #280 (line in Coconut source)



class _Frame(_coconut.NamedTuple("_Frame", [("edges", '_coconut.typing.Sequence[_Tagged]'), ("position", 'int'), ("path", 'T.FrozenSet[T.Any]'), ("parent", '_coconut.typing.Optional[_Frame]')])):  #283 (line in Coconut source)
    """The edges of a node, how many of them were followed, and the nodes on the way there."""  #284 (line in Coconut source)


    __slots__ = ()  #283 (line in Coconut source)
    _coconut_is_data = True  #283 (line in Coconut source)
    __match_args__ = ('edges', 'position', 'path', 'parent')  #283 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #283 (line in Coconut source)
    def __eq__(self, other):  #283 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #283 (line in Coconut source)
    def __hash__(self):  #283 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #283 (line in Coconut source)
    if not TYPE_CHECKING:  #283 (line in Coconut source)
        edges: _coconut.typing.Sequence[_Tagged]  #283 (line in Coconut source)
        position: int  #283 (line in Coconut source)
        path: T.FrozenSet[T.Any]  #283 (line in Coconut source)
        parent: _coconut.typing.Optional[_Frame]  #283 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #283 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #283 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #283 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #283 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #283 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (edges, position, path, parent,) = _coconut.data_field_getters(4)  #283 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #283 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('edges', 'position', 'path', 'parent'))  #283 (line in Coconut source)

def _reduced(edges: _coconut.typing.Sequence[DotEdge[T.Any]]) -> T.List[DotEdge[T.Any]]:  #287 (line in Coconut source)
    """
    The edges, by their first nodes, except the ones from a node to one that
    a longer path from there gets to.
    """  #291 (line in Coconut source)
    _coconut_where_tagged_0 = list(enumerate(edges))  #293 (line in Coconut source)
    _coconut_where_outgoing_0 = collectby(((lambda _coconut_obj: _coconut_obj[1].fromNode) if TYPE_CHECKING else _coconut_forward_compose(_coconut_attritemgetter(None, (False, (1))), _coconut.operator.attrgetter("fromNode"))), _coconut_where_tagged_0)  #294 (line in Coconut source)
    _coconut_where_incoming_0 = collectby(((lambda _coconut_obj: _coconut_obj[1].toNode) if TYPE_CHECKING else _coconut_forward_compose(_coconut_attritemgetter(None, (False, (1))), _coconut.operator.attrgetter("toNode"))), _coconut_where_tagged_0)  #295 (line in Coconut source)
    _coconut_where_nodes_0 = sorted(_coconut_where_outgoing_0)  #296 (line in Coconut source)
    _coconut_where_removed_0 = reduce(  #297 (line in Coconut source)
        lambda gone, n: _follow(  #298 (line in Coconut source)
            _coconut_where_outgoing_0, _coconut_where_incoming_0, *_visit(_coconut_where_outgoing_0, _coconut_where_incoming_0, n, None, None, gone)),  #299 (line in Coconut source)
        _coconut_where_nodes_0,  #301 (line in Coconut source)
        frozenset())  #302 (line in Coconut source)


    return [edge for n in _coconut_where_nodes_0 for i, edge in _coconut_where_outgoing_0[n] if i not in _coconut_where_removed_0]  #292 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reduced)  #287 (line in Coconut source)


def _visit(  #306 (line in Coconut source)
    outgoing: T.Mapping[T.Any, _coconut.typing.Sequence[_Tagged]],  #307 (line in Coconut source)
    incoming: T.Mapping[T.Any, _coconut.typing.Sequence[_Tagged]],  #308 (line in Coconut source)
    node: T.Any,  #309 (line in Coconut source)
    tag: _coconut.typing.Optional[int],  #310 (line in Coconut source)
    parent: _coconut.typing.Optional[_Frame],  #311 (line in Coconut source)
    removed: T.FrozenSet[int]) -> (  #312 (line in Coconut source)
    _coconut.typing.Tuple[_Frame, T.FrozenSet[int]]):  #313 (line in Coconut source)
    """
    Goes to a node, where any other edges from the nodes on the way there can
    be removed.
    """  #317 (line in Coconut source)
    _coconut_where_path_0 = (parent.path if parent is not None else frozenset()) | {node}  #324 (line in Coconut source)


    return (  #318 (line in Coconut source)
        _Frame(outgoing.get(node, []), 0, _coconut_where_path_0, parent),  #319 (line in Coconut source)
        removed | {  #320 (line in Coconut source)
            i for i, edge in incoming.get(node, []) if i != tag and edge.fromNode in _coconut_where_path_0})  #321 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_visit)  #306 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def _follow(  #327 (line in Coconut source)
    outgoing: T.Mapping[T.Any, _coconut.typing.Sequence[_Tagged]],  #328 (line in Coconut source)
    incoming: T.Mapping[T.Any, _coconut.typing.Sequence[_Tagged]],  #329 (line in Coconut source)
    frame: _coconut.typing.Optional[_Frame],  #330 (line in Coconut source)
    removed: T.FrozenSet[int]  #331 (line in Coconut source)
    ) -> T.FrozenSet[int]:  #332 (line in Coconut source)
    """Follows every path from a node, for which edges can be removed."""  #333 (line in Coconut source)
    def _coconut_mock_0(outgoing, incoming, frame, removed):  # type: (...) -> _coconut.typing.Any  #327 (line in Coconut source)
        return (outgoing,  #328 (line in Coconut source)
            incoming,  #329 (line in Coconut source)
            frame,  #330 (line in Coconut source)
            removed,)  #331 (line in Coconut source)
    while True:  #327 (line in Coconut source)
        _coconut_case_match_to_0 = frame  #333 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #335 (line in Coconut source)
        if TYPE_CHECKING:  #335 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #335 (line in Coconut source)
        if _coconut_case_match_to_0 is None:  #335 (line in Coconut source)
            _coconut_case_match_check_0 = True  #335 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #335 (line in Coconut source)
            return removed  #336 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #337 (line in Coconut source)
            if TYPE_CHECKING:  #337 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #337 (line in Coconut source)
                _coconut_match_set_name_edges = _coconut.unmatched  #337 (line in Coconut source)
                _coconut_match_set_name_position = _coconut.unmatched  #337 (line in Coconut source)
                _coconut_match_set_name_parent = _coconut.unmatched  #337 (line in Coconut source)
                edges = _coconut.unmatched  #337 (line in Coconut source)
                position = _coconut.unmatched  #337 (line in Coconut source)
                parent = _coconut.unmatched  #337 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Frame):  #337 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Frame and _coconut.len(_coconut_case_match_to_0) == 4 else _coconut_match_data_fields(_coconut_case_match_to_0, _Frame, '_Frame', 4)  #337 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #337 (line in Coconut source)
                    _coconut_match_set_name_edges = _coconut_match_temp_6[0]  #337 (line in Coconut source)
                    _coconut_match_set_name_position = _coconut_match_temp_6[1]  #337 (line in Coconut source)
                    _coconut_match_set_name_parent = _coconut_match_temp_6[3]  #337 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #337 (line in Coconut source)
            if _coconut_case_match_check_0:  #337 (line in Coconut source)
                edges = _coconut_match_set_name_edges  #337 (line in Coconut source)
                position = _coconut_match_set_name_position  #337 (line in Coconut source)
                parent = _coconut_match_set_name_parent  #337 (line in Coconut source)
            if _coconut_case_match_check_0 and not (position == len(edges)):  #337 (line in Coconut source)
                _coconut_case_match_check_0 = False  #337 (line in Coconut source)

            if _coconut_case_match_check_0 is True:  #337 (line in Coconut source)
                if TYPE_CHECKING:  #337 (line in Coconut source)
                    assert position == len(edges)  #337 (line in Coconut source)
                try:  #338 (line in Coconut source)
                    _coconut_tre_check_0 = _follow is _coconut_recursive_func_0  #338 (line in Coconut source)
                except _coconut.NameError:  #338 (line in Coconut source)
                    _coconut_tre_check_0 = False  #338 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #338 (line in Coconut source)
                    (outgoing, incoming, frame, removed,) = (outgoing, incoming, parent, removed,)  #338 (line in Coconut source)
                    continue  #338 (line in Coconut source)
                else:  #338 (line in Coconut source)
                    return _coconut_tail_call_of(_follow)(outgoing, incoming, parent, removed)  #338 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #339 (line in Coconut source)
            if TYPE_CHECKING:  #339 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #339 (line in Coconut source)
                assert frame is not None  #339 (line in Coconut source)
                _coconut_match_set_name_edges = _coconut.unmatched  #339 (line in Coconut source)
                _coconut_match_set_name_position = _coconut.unmatched  #339 (line in Coconut source)
                _coconut_match_set_name_path = _coconut.unmatched  #339 (line in Coconut source)
                edges = _coconut.unmatched  #339 (line in Coconut source)
                position = _coconut.unmatched  #339 (line in Coconut source)
                path = _coconut.unmatched  #339 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Frame):  #339 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Frame and _coconut.len(_coconut_case_match_to_0) == 4 else _coconut_match_data_fields(_coconut_case_match_to_0, _Frame, '_Frame', 4)  #339 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #339 (line in Coconut source)
                    _coconut_match_set_name_edges = _coconut_match_temp_7[0]  #339 (line in Coconut source)
                    _coconut_match_set_name_position = _coconut_match_temp_7[1]  #339 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_7[2]  #339 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #339 (line in Coconut source)
            if _coconut_case_match_check_0:  #339 (line in Coconut source)
                edges = _coconut_match_set_name_edges  #339 (line in Coconut source)
                position = _coconut_match_set_name_position  #339 (line in Coconut source)
                path = _coconut_match_set_name_path  #339 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #339 (line in Coconut source)
                if TYPE_CHECKING:  #339 (line in Coconut source)
                    assert _coconut.isinstance(frame, _Frame)  #339 (line in Coconut source)
                i, edge = edges[position]  #340 (line in Coconut source)
                after = frame._replace(position=position + 1)  #341 (line in Coconut source)
                if i in removed or edge.toNode in path:  #342 (line in Coconut source)
                    try:  #343 (line in Coconut source)
                        _coconut_tre_check_0 = _follow is _coconut_recursive_func_0  #343 (line in Coconut source)
                    except _coconut.NameError:  #343 (line in Coconut source)
                        _coconut_tre_check_0 = False  #343 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #343 (line in Coconut source)
                        (outgoing, incoming, frame, removed,) = (outgoing, incoming, after, removed,)  #343 (line in Coconut source)
                        continue  #343 (line in Coconut source)
                    else:  #343 (line in Coconut source)
                        return _coconut_tail_call_of(_follow)(outgoing, incoming, after, removed)  #343 (line in Coconut source)

                try:  #344 (line in Coconut source)
                    _coconut_tre_check_0 = _follow is _coconut_recursive_func_0  #344 (line in Coconut source)
                except _coconut.NameError:  #344 (line in Coconut source)
                    _coconut_tre_check_0 = False  #344 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #344 (line in Coconut source)
                    (outgoing, incoming, frame, removed,) = _coconut_mock_0(  #344 (line in Coconut source)
                        outgoing,  #345 (line in Coconut source)
                        incoming,  #346 (line in Coconut source)
                        *_visit(outgoing, incoming, edge.toNode, i, after, removed))  #347 (line in Coconut source)
                    continue  #344 (line in Coconut source)
                else:  #344 (line in Coconut source)
                    return _coconut_tail_call_of(_follow)(  #344 (line in Coconut source)
                        outgoing,  #345 (line in Coconut source)
                        incoming,  #346 (line in Coconut source)
                        *_visit(outgoing, incoming, edge.toNode, i, after, removed))  #347 (line in Coconut source)



        if _coconut_case_match_check_0 is False:  #334 (line in Coconut source)
            if TYPE_CHECKING:  #334 (line in Coconut source)
                edges = position = _coconut_sentinel  #334 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #334 (line in Coconut source)
                if _coconut_case_match_to_0 is None or _coconut.isinstance(_coconut_case_match_to_0, _Frame):  #334 (line in Coconut source)
                    _coconut.match_already_handled()  #334 (line in Coconut source)
                else:  #334 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #334 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #334 (line in Coconut source)
                assert not _coconut.isinstance(frame, _Frame)  #334 (line in Coconut source)
        return None  #327 (line in Coconut source)
_coconut_recursive_func_0 = _follow  #327 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_follow)  #327 (line in Coconut source)


__all__ = [  #351 (line in Coconut source)
    "COpts",  #352 (line in Coconut source)
    "CanonicaliseOptions",  #353 (line in Coconut source)
    "defaultCanonOptions",  #354 (line in Coconut source)
    "dotLikeOptions",  #355 (line in Coconut source)
    "canonicalise",  #356 (line in Coconut source)
    "canonicaliseOptions",  #357 (line in Coconut source)
    "transitiveReduction",  #358 (line in Coconut source)
    "transitiveReductionOptions"]  #359 (line in Coconut source)
