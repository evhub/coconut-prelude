#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb1cdcfed

# Compiled with Coconut version 3.4.0-post_dev113
# This file was compiled from ../../../../prelude-source/Data/GraphViz/Types/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.GraphViz.Types: what all of the kinds of graphs have in common. There are
three of these: Types.Canonical's have global attributes, then subgraphs, then
nodes, and then edges; Types.Generalised's have any statements in any order,
as Dot code can; and Types.Graph's are for looking things up and changing them.
(Types.Monadic makes Generalised ones with do notation.) They're generic in
the type of the nodes:

    graph = parseDotGraph(Generalised.DotGraph[str], "digraph { a -> b }")
    graphNodes(graph) |> map$(.nodeID) |> list     # ["a", "b"]
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev113', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.instances import method  #15 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Complete import Attribute  #17 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Complete import rmUnwantedAttributes  #17 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Complete import usedByClusters  #17 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Complete import usedByEdges  #17 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Complete import usedByGraphs  #17 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Complete import usedByNodes  #17 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Dbl  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Int  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Values import Number  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Data.GraphViz.Internal.State import GraphvizState  #26 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import checkValidParseWithRest  #27 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import parse  #27 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import parseLiberally  #27 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import runParserWith  #27 (line in Coconut source)
from prelude.Data.GraphViz.PreProcessing import preProcess  #33 (line in Coconut source)
from prelude.Data.GraphViz.Printing import printIt  #34 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import DotEdge  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import DotNode  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import EdgeAttrs  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import GlobalAttributes  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import GraphAttrs  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import GraphID  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import NodeAttrs  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import Num  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import Str  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import numericValue  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import withGlob  # NOQA (re-exported)  #35 (line in Coconut source)
from prelude.Data.GraphViz.Types.State import ClusterLookup  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.Data.GraphViz.Types.State import NodeLookup  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.Data.GraphViz.Types.State import Path  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.Data.GraphViz.Types.State import getDotEdges  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.Data.GraphViz.Types.State import getGraphInfo  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.Data.GraphViz.Types.State import getNodeLookup  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.typevars import TypeForm  #56 (line in Coconut source)
from prelude.util import type_parts  #57 (line in Coconut source)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #60 (line in Coconut source)
class DotRepr(_coconut.typing.Generic[_coconut_typevar_N_0]):  #60 (line in Coconut source)
    """
    class Ord n => DotRepr dg n
    -- a base class for data types with the fields strictGraph, directedGraph,
    --  and graphID. __items__ gives what's in the graph: GlobalAttributes,
    --  DotNodes, DotEdges, and subgraphs, which have __items__ too.
    """  #66 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)

    if T.TYPE_CHECKING:  #69 (line in Coconut source)
        def _replace(self, **kwargs: T.Any) -> T.Self:  #70 (line in Coconut source)
            return self  #70 (line in Coconut source)


        def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_N_0], T.Any]) -> T.Any:  #72 (line in Coconut source)
            return ...  #72 (line in Coconut source)


        def __items__(self) -> _coconut.typing.Iterable[T.Any]:  #74 (line in Coconut source)
            return ()  #74 (line in Coconut source)


        @staticmethod  #76 (line in Coconut source)
        def __fromCanonical__(graph: T.Any) -> T.Any:  #77 (line in Coconut source)
            return ...  #77 (line in Coconut source)


    @_coconut_tco  #79 (line in Coconut source)
    def __graphStructureInformation__(self) -> (_coconut.typing.Tuple[GlobalAttributes, ClusterLookup]):  #79 (line in Coconut source)
        return _coconut_tail_call_of(getGraphInfo)(self.__items__())  #80 (line in Coconut source)


    @_coconut_tco  #82 (line in Coconut source)
    def __nodeInformation__(self, with_globals: bool) -> NodeLookup:  #82 (line in Coconut source)
        return _coconut_tail_call_of(getNodeLookup)(with_globals, self.__items__())  #83 (line in Coconut source)


    @_coconut_tco  #85 (line in Coconut source)
    def __edgeInformation__(self, with_globals: bool) -> T.List[DotEdge[_coconut_typevar_N_0]]:  #85 (line in Coconut source)
        return _coconut_tail_call_of(getDotEdges)(with_globals, self.__items__())  #86 (line in Coconut source)


    def __unAnonymise__(self) -> T.Self:  #88 (line in Coconut source)
        return self  #88 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #88 (line in Coconut source)

@_coconut_tco  #91 (line in Coconut source)
def fromCanonical(tp: T.Any, graph: T.Any) -> T.Any:  #91 (line in Coconut source)
    """
    fromCanonical :: DotRepr dg n => DotGraph n -> dg n
    -- takes the kind of graph to make from one of Types.Canonical
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(method(type_parts(tp)[0], "__fromCanonical__"))(graph)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromCanonical)  #91 (line in Coconut source)


def getID(graph: DotRepr[T.Any]) -> Maybe[GraphID]:  #99 (line in Coconut source)
    """
    getID :: DotRepr dg n => dg n -> Maybe GraphID
    """  #102 (line in Coconut source)
    return graph.graphID  # type: ignore  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getID)  #99 (line in Coconut source)


_coconut_typevar_G_0 = _coconut.typing.TypeVar("_coconut_typevar_G_0", bound='DotRepr[T.Any]', infer_variance=True)  #106 (line in Coconut source)

@_coconut_tco  #109 (line in Coconut source)
def setID(name: GraphID, graph: _coconut_typevar_G_0) -> _coconut_typevar_G_0:  #106 (line in Coconut source)
    """
    setID :: DotRepr dg n => GraphID -> dg n -> dg n
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(graph._replace)(graphID=Just(name))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setID)  #106 (line in Coconut source)


def graphIsDirected(graph: DotRepr[T.Any]) -> bool:  #113 (line in Coconut source)
    """
    graphIsDirected :: DotRepr dg n => dg n -> Bool
    """  #116 (line in Coconut source)
    return graph.directedGraph  # type: ignore  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(graphIsDirected)  #113 (line in Coconut source)


_coconut_typevar_G_1 = _coconut.typing.TypeVar("_coconut_typevar_G_1", bound='DotRepr[T.Any]', infer_variance=True)  #120 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def setIsDirected(directed: bool, graph: _coconut_typevar_G_1) -> _coconut_typevar_G_1:  #120 (line in Coconut source)
    """
    setIsDirected :: DotRepr dg n => Bool -> dg n -> dg n
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(graph._replace)(directedGraph=directed)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setIsDirected)  #120 (line in Coconut source)


def graphIsStrict(graph: DotRepr[T.Any]) -> bool:  #127 (line in Coconut source)
    """
    graphIsStrict :: DotRepr dg n => dg n -> Bool
    -- whether only one edge can be between two nodes
    """  #131 (line in Coconut source)
    return graph.strictGraph  # type: ignore  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(graphIsStrict)  #127 (line in Coconut source)


_coconut_typevar_G_2 = _coconut.typing.TypeVar("_coconut_typevar_G_2", bound='DotRepr[T.Any]', infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #138 (line in Coconut source)
def setStrictness(strict: bool, graph: _coconut_typevar_G_2) -> _coconut_typevar_G_2:  #135 (line in Coconut source)
    """
    setStrictness :: DotRepr dg n => Bool -> dg n -> dg n
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(graph._replace)(strictGraph=strict)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setStrictness)  #135 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def mapDotGraph(func: _coconut.typing.Callable[[T.Any], T.Any], graph: DotRepr[T.Any]) -> T.Any:  #142 (line in Coconut source)
    """
    mapDotGraph :: (DotRepr dg n, DotRepr dg n') => (n -> n') -> dg n -> dg n'
    -- changes the nodes, where different ones should stay different
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(graph.__fmap__)(func)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapDotGraph)  #142 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def graphStructureInformation(  #150 (line in Coconut source)
    graph: DotRepr[T.Any]) -> (  #151 (line in Coconut source)
    _coconut.typing.Tuple[GlobalAttributes, ClusterLookup]):  #152 (line in Coconut source)
    """
    graphStructureInformation :: DotRepr dg n => dg n -> (GlobalAttributes, ClusterLookup)
    -- the graph's attributes, and each cluster's, with the paths to where it is
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(graph.__graphStructureInformation__)()  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(graphStructureInformation)  #150 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def nodeInformation(with_globals: bool, graph: DotRepr[T.Any]) -> NodeLookup:  #160 (line in Coconut source)
    """
    nodeInformation :: DotRepr dg n => Bool -> dg n -> NodeLookup n
    -- all of the nodes, also those that are only in edges, with the paths to
    --  their clusters, and their attributes, maybe with the global ones too
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(graph.__nodeInformation__)(with_globals)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nodeInformation)  #160 (line in Coconut source)


_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #169 (line in Coconut source)

@_coconut_tco  #172 (line in Coconut source)
def edgeInformation(with_globals: bool, graph: DotRepr[_coconut_typevar_N_1]) -> T.List[DotEdge[_coconut_typevar_N_1]]:  #169 (line in Coconut source)
    """
    edgeInformation :: DotRepr dg n => Bool -> dg n -> [DotEdge n]
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of(graph.__edgeInformation__)(with_globals)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeInformation)  #169 (line in Coconut source)


_coconut_typevar_G_3 = _coconut.typing.TypeVar("_coconut_typevar_G_3", bound='DotRepr[T.Any]', infer_variance=True)  #176 (line in Coconut source)

@_coconut_tco  #180 (line in Coconut source)
def unAnonymise(graph: _coconut_typevar_G_3) -> _coconut_typevar_G_3:  #176 (line in Coconut source)
    """
    unAnonymise :: DotRepr dg n => dg n -> dg n
    -- gives numbers to the subgraphs without names
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(graph.__unAnonymise__)()  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unAnonymise)  #176 (line in Coconut source)


def _clean(pred: _coconut.typing.Callable[[Attribute], bool], attributes: _coconut.typing.Sequence[Attribute]) -> T.List[Attribute]:  #184 (line in Coconut source)
    return ((list)(  #188 (line in Coconut source)
        (filter)(pred,  #187 (line in Coconut source)
        (rmUnwantedAttributes)(attributes))))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clean)  #184 (line in Coconut source)


def graphStructureInformationClean(  #192 (line in Coconut source)
    graph: DotRepr[T.Any]) -> (  #193 (line in Coconut source)
    _coconut.typing.Tuple[GlobalAttributes, ClusterLookup]):  #194 (line in Coconut source)
    """
    graphStructureInformationClean :: DotRepr dg n => dg n -> (GlobalAttributes, ClusterLookup)
    -- without attributes that do nothing, such as those with their default values
    """  #198 (line in Coconut source)
    _coconut_where_globs_0, _coconut_where_clusters_0 = graphStructureInformation(graph)  #206 (line in Coconut source)


    return (  #199 (line in Coconut source)
        withGlob(_coconut_partial(_clean, usedByGraphs), _coconut_where_globs_0),  #200 (line in Coconut source)
        frozendict({  #201 (line in Coconut source)
            name: (paths, withGlob(_coconut_partial(_clean, usedByClusters), attributes))  #202 (line in Coconut source)
            for name, (paths, attributes) in _coconut_where_clusters_0.items()}))  #203 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(graphStructureInformationClean)  #192 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def nodeInformationClean(with_globals: bool, graph: DotRepr[T.Any]) -> NodeLookup:  #209 (line in Coconut source)
    """
    nodeInformationClean :: DotRepr dg n => Bool -> dg n -> NodeLookup n
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({  #213 (line in Coconut source)
        n: (path, _clean(usedByNodes, attributes))  #214 (line in Coconut source)
        for n, (path, attributes) in nodeInformation(with_globals, graph).items()})  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nodeInformationClean)  #209 (line in Coconut source)


_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #219 (line in Coconut source)

def edgeInformationClean(  #219 (line in Coconut source)
    with_globals: bool,  #220 (line in Coconut source)
    graph: DotRepr[_coconut_typevar_N_2]  #221 (line in Coconut source)
    ) -> T.List[DotEdge[_coconut_typevar_N_2]]:  #222 (line in Coconut source)
    """
    edgeInformationClean :: DotRepr dg n => Bool -> dg n -> [DotEdge n]
    """  #225 (line in Coconut source)
    return [  #226 (line in Coconut source)
        edge._replace(edgeAttributes=_clean(usedByEdges, edge.edgeAttributes))  #227 (line in Coconut source)
        for edge in edgeInformation(with_globals, graph)]  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeInformationClean)  #219 (line in Coconut source)


_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", infer_variance=True)  #232 (line in Coconut source)

def graphNodes(graph: DotRepr[_coconut_typevar_N_3]) -> T.List[DotNode[_coconut_typevar_N_3]]:  #232 (line in Coconut source)
    """
    graphNodes :: DotRepr dg n => dg n -> [DotNode n]
    -- all of the nodes, in order, without the global attributes
    """  #236 (line in Coconut source)
    return [  #237 (line in Coconut source)
        DotNode(n, attributes)  #238 (line in Coconut source)
        for n, (_, attributes) in nodeInformation(False, graph).items()]  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(graphNodes)  #232 (line in Coconut source)


_coconut_typevar_N_4 = _coconut.typing.TypeVar("_coconut_typevar_N_4", infer_variance=True)  #243 (line in Coconut source)

@_coconut_tco  #246 (line in Coconut source)
def graphEdges(graph: DotRepr[_coconut_typevar_N_4]) -> T.List[DotEdge[_coconut_typevar_N_4]]:  #243 (line in Coconut source)
    """
    graphEdges :: DotRepr dg n => dg n -> [DotEdge n]
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of(edgeInformation)(False, graph)  #247 (line in Coconut source)


# Dot code:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(graphEdges)  #243 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def printDotGraph(graph: DotRepr[T.Any]) -> str:  #253 (line in Coconut source)
    """
    printDotGraph :: PrintDotRepr dg n => dg n -> Text
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(printIt)(graph)  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printDotGraph)  #253 (line in Coconut source)


_coconut_typevar_G_4 = _coconut.typing.TypeVar("_coconut_typevar_G_4", infer_variance=True)  #260 (line in Coconut source)

@_coconut_tco  #265 (line in Coconut source)
def parseDotGraph(tp: TypeForm[_coconut_typevar_G_4], s: str) -> _coconut_typevar_G_4:  #260 (line in Coconut source)
    """
    parseDotGraph :: ParseDotRepr dg n => Text -> dg n
    -- takes the type of graph first: parseDotGraph(DotGraph[int], s). Raises
    --  NotDotCode if there isn't one
    """  #265 (line in Coconut source)
    return _coconut_tail_call_of(_parse_graph)(tp, ident, s)  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseDotGraph)  #260 (line in Coconut source)


_coconut_typevar_G_5 = _coconut.typing.TypeVar("_coconut_typevar_G_5", infer_variance=True)  #269 (line in Coconut source)

@_coconut_tco  #273 (line in Coconut source)
def parseDotGraphLiberally(tp: TypeForm[_coconut_typevar_G_5], s: str) -> _coconut_typevar_G_5:  #269 (line in Coconut source)
    """
    parseDotGraphLiberally :: ParseDotRepr dg n => Text -> dg n
    -- attributes that have wrong values become UnknownAttributes
    """  #273 (line in Coconut source)
    return _coconut_tail_call_of(_parse_graph)(tp, parseLiberally, s)  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseDotGraphLiberally)  #269 (line in Coconut source)


_coconut_typevar_G_6 = _coconut.typing.TypeVar("_coconut_typevar_G_6", infer_variance=True)  #277 (line in Coconut source)

@_coconut_tco  #278 (line in Coconut source)
def _parse_graph(tp: TypeForm[_coconut_typevar_G_6], func: _coconut.typing.Callable[[GraphvizState], GraphvizState], s: str) -> _coconut_typevar_G_6:  #277 (line in Coconut source)
    return _coconut_tail_call_of(checkValidParseWithRest)(  #278 (line in Coconut source)
        runParserWith(func, parse(tp).adjustErr((_coconut_left_section(_coconut.operator.add, _COULD_NOT))), preProcess(s)))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_graph)  #277 (line in Coconut source)


_COULD_NOT = """Unable to parse the Dot graph; usually this is because of either:
  * Wrong choice of representation: try the Generalised one
  * Wrong choice of node type; try with `DotGraph[str]`.

The actual parsing error was:
\t"""  #288 (line in Coconut source)


# Names:


if TYPE_CHECKING:  #294 (line in Coconut source)
    @_coconut_tco  #294 (line in Coconut source)
    def toGraphID(x: _coconut.typing.Union[GraphID, str, float]) -> GraphID:  #294 (line in Coconut source)
        """
    toGraphID :: ToGraphID a => a -> GraphID
    """  #294 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(GraphID, _coconut.typing.cast(GraphID, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #299 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #299 (line in Coconut source)
            _coconut_case_x_0 = x  #299 (line in Coconut source)
            return _coconut_case_x_0  #299 (line in Coconut source)
        if _coconut.isinstance(x, int):  #300 (line in Coconut source)
            _coconut_case_x_1 = x  #300 (line in Coconut source)
            return Num(Int(int(_coconut_case_x_1)))  #300 (line in Coconut source)
        if _coconut.isinstance(x, float):  #301 (line in Coconut source)
            _coconut_case_x_2 = x  #301 (line in Coconut source)
            return Num(Dbl(_coconut_case_x_2))  #301 (line in Coconut source)
        return Str(str(x))  #302 (line in Coconut source)


else:  #294 (line in Coconut source)
    @_coconut_tco  #294 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": '_coconut.typing.Union[GraphID, str, float]', "return": 'GraphID'})  #294 (line in Coconut source)
    def toGraphID(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #294 (line in Coconut source)
        """
    toGraphID :: ToGraphID a => a -> GraphID
    """  #294 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #294 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #294 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #294 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #294 (line in Coconut source)
        if not _coconut_match_check_0:  #299 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #299 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #299 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #299 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, GraphID):  #299 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #299 (line in Coconut source)
                    if not _coconut_match_kwargs:  #299 (line in Coconut source)
                        _coconut_match_check_0 = True  #299 (line in Coconut source)
            if _coconut_match_check_0:  #299 (line in Coconut source)
                x = _coconut_match_set_name_x  #299 (line in Coconut source)

                return x  #299 (line in Coconut source)

        if not _coconut_match_check_0:  #300 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #300 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #300 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #300 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, int):  #300 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #300 (line in Coconut source)
                    if not _coconut_match_kwargs:  #300 (line in Coconut source)
                        _coconut_match_check_0 = True  #300 (line in Coconut source)
            if _coconut_match_check_0:  #300 (line in Coconut source)
                x = _coconut_match_set_name_x  #300 (line in Coconut source)

                return _coconut_tail_call_of(Num)(Int(int(x)))  #300 (line in Coconut source)

        if not _coconut_match_check_0:  #301 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #301 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #301 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #301 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, float):  #301 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #301 (line in Coconut source)
                    if not _coconut_match_kwargs:  #301 (line in Coconut source)
                        _coconut_match_check_0 = True  #301 (line in Coconut source)
            if _coconut_match_check_0:  #301 (line in Coconut source)
                x = _coconut_match_set_name_x  #301 (line in Coconut source)

                return _coconut_tail_call_of(Num)(Dbl(x))  #301 (line in Coconut source)

        if not _coconut_match_check_0:  #302 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #302 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #302 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #302 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #302 (line in Coconut source)
                if not _coconut_match_kwargs:  #302 (line in Coconut source)
                    _coconut_match_check_0 = True  #302 (line in Coconut source)
            if _coconut_match_check_0:  #302 (line in Coconut source)
                x = _coconut_match_set_name_x  #302 (line in Coconut source)

                return _coconut_tail_call_of(Str)(str(x))  #302 (line in Coconut source)



        if _coconut_match_check_0 is False:  #294 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toGraphID', _coconut_match_args, _coconut_match_kwargs)  #294 (line in Coconut source)




@_coconut_tco  #305 (line in Coconut source)
def textGraphID(s: str) -> GraphID:  #305 (line in Coconut source)
    """
    textGraphID :: Text -> GraphID
    """  #308 (line in Coconut source)
    return _coconut_tail_call_of(Str)(s)  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textGraphID)  #305 (line in Coconut source)


__all__ = [  #312 (line in Coconut source)
    "DotEdge",  #313 (line in Coconut source)
    "DotNode",  #314 (line in Coconut source)
    "EdgeAttrs",  #315 (line in Coconut source)
    "GlobalAttributes",  #316 (line in Coconut source)
    "GraphAttrs",  #317 (line in Coconut source)
    "GraphID",  #318 (line in Coconut source)
    "NodeAttrs",  #319 (line in Coconut source)
    "Num",  #320 (line in Coconut source)
    "Str",  #321 (line in Coconut source)
    "numericValue",  #322 (line in Coconut source)
    "withGlob",  #323 (line in Coconut source)
    "ClusterLookup",  #324 (line in Coconut source)
    "NodeLookup",  #325 (line in Coconut source)
    "Path",  #326 (line in Coconut source)
    "getDotEdges",  #327 (line in Coconut source)
    "getGraphInfo",  #328 (line in Coconut source)
    "getNodeLookup",  #329 (line in Coconut source)
    "Dbl",  #330 (line in Coconut source)
    "Int",  #331 (line in Coconut source)
    "Number",  #332 (line in Coconut source)
    "DotRepr",  #333 (line in Coconut source)
    "fromCanonical",  #334 (line in Coconut source)
    "getID",  #335 (line in Coconut source)
    "setID",  #336 (line in Coconut source)
    "graphIsDirected",  #337 (line in Coconut source)
    "setIsDirected",  #338 (line in Coconut source)
    "graphIsStrict",  #339 (line in Coconut source)
    "setStrictness",  #340 (line in Coconut source)
    "mapDotGraph",  #341 (line in Coconut source)
    "graphStructureInformation",  #342 (line in Coconut source)
    "nodeInformation",  #343 (line in Coconut source)
    "edgeInformation",  #344 (line in Coconut source)
    "unAnonymise",  #345 (line in Coconut source)
    "graphStructureInformationClean",  #346 (line in Coconut source)
    "nodeInformationClean",  #347 (line in Coconut source)
    "edgeInformationClean",  #348 (line in Coconut source)
    "graphNodes",  #349 (line in Coconut source)
    "graphEdges",  #350 (line in Coconut source)
    "printDotGraph",  #351 (line in Coconut source)
    "parseDotGraph",  #352 (line in Coconut source)
    "parseDotGraphLiberally",  #353 (line in Coconut source)
    "toGraphID",  #354 (line in Coconut source)
    "textGraphID"]  #355 (line in Coconut source)
