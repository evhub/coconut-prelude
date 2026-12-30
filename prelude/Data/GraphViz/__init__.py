#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x36f4b54b

# Compiled with Coconut version 3.4.0-post_dev113
# This file was compiled from ../../../prelude-source/Data/GraphViz/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.GraphViz (from the graphviz package): graphs in Graphviz's Dot language,
which its programs lay out and draw.

    from prelude.Data.Graph.Inductive.Graph import mkGraph

    graph = mkGraph([(1, "one"), (2, "two")], [(1, 2, "next")])
    putStrLn(printDotGraph(graphToDot(quickParams, graph)))
    runGraphviz(graphToDot(quickParams, graph), Svg(), "graph.svg")

How the graph looks is in Params: attributes (see Data.GraphViz.Attributes) of
the graph, of each node and edge, and of the clusters that nodes are in.
Data.GraphViz.Types.Monadic writes graphs with do notation instead,
Data.GraphViz.Types reads Dot code, and Data.GraphViz.Algorithms simplifies it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev113', '39', True)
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

from prelude.base.deriving import Ord  #19 (line in Coconut source)
from prelude.base.deriving import deriving  #19 (line in Coconut source)
from prelude.base.io import IO  #20 (line in Coconut source)
from prelude.base.io import unsafePerformIO  #20 (line in Coconut source)
from prelude.base.types import Nothing  #21 (line in Coconut source)
from prelude.base.types import Unit  #21 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #22 (line in Coconut source)
from prelude.Control.Monad import void  #23 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import Gr  #24 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import labEdges  #24 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import labNodes  #24 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import mkGraph  #24 (line in Coconut source)
from prelude.Data.GraphViz.Internal.Util import noItems  #25 (line in Coconut source)
from prelude.Data.GraphViz.Algorithms.Clustering import C  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.GraphViz.Algorithms.Clustering import N  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.GraphViz.Algorithms.Clustering import NodeCluster  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.GraphViz.Algorithms.Clustering import clustersToNodes  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Complete import Attribute  #32 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Complete import customAttribute  #32 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Complete import customValue  #32 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Complete import findSpecifiedCustom  #32 (line in Coconut source)
from prelude.Data.GraphViz.Types import Generalised as _G  #38 (line in Coconut source)
from prelude.Data.GraphViz.Commands.IO import hGetDot  #41 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #42 (line in Coconut source)
from prelude.Data.GraphViz.Types import DotEdge  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import DotNode  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import EdgeAttrs  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import GlobalAttributes  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import GraphAttrs  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import GraphID  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import NodeAttrs  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import Num  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import Str  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import numericValue  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import withGlob  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import ClusterLookup  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import NodeLookup  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import Path  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import getDotEdges  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import getGraphInfo  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import getNodeLookup  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import Dbl  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import Int  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import Number  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import DotRepr  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import fromCanonical  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import getID  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import setID  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import graphIsDirected  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import setIsDirected  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import graphIsStrict  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import setStrictness  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import mapDotGraph  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import graphStructureInformation  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import nodeInformation  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import edgeInformation  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import unAnonymise  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import graphStructureInformationClean  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import nodeInformationClean  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import edgeInformationClean  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import graphNodes  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import graphEdges  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import printDotGraph  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import parseDotGraph  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import parseDotGraphLiberally  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import toGraphID  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types import textGraphID  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Data.GraphViz.Types.Canonical import DotGraph  # NOQA (re-exported)  #88 (line in Coconut source)
from prelude.Data.GraphViz.Types.Canonical import DotStmts  # NOQA (re-exported)  #88 (line in Coconut source)
from prelude.Data.GraphViz.Types.Canonical import DotStatements  # NOQA (re-exported)  #88 (line in Coconut source)
from prelude.Data.GraphViz.Types.Canonical import DotSG  # NOQA (re-exported)  #88 (line in Coconut source)
from prelude.Data.GraphViz.Types.Canonical import DotSubGraph  # NOQA (re-exported)  #88 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import ArrMod  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import ArrowShape  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import ArrowType  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import AType  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Box  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import BothSides  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Crow  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Diamond  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import DotArrow  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Inv  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import NoArrow  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import OpenArrow  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Tee  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Vee  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import noMods  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import normal  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import openMod  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Assembly  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Back  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Both  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Box3D  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import BoxShape  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import CDS  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Circle  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Component  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import DiamondShape  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import DirType  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import DoubleCircle  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import DoubleOctagon  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Egg  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Ellipse  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import FivePovOverhang  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Folder  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Forward  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Hexagon  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import House  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import InEdges  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Insulator  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import InvHouse  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import InvTrapezium  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import InvTriangle  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import LArrow  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import LPromoter  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import MaxRank  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import MCircle  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import MDiamond  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import MinRank  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import MRecord  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import MSquare  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import NoDir  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import NoOverhang  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Note  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Octagon  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Order  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import OutEdges  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Parallelogram  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Pentagon  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import PlainText  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import PointShape  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Polygon  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import PrimerSite  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Promoter  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import ProteaseSite  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import ProteinStab  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import RankType  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import RArrow  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Record  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import RestrictionSite  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Ribosite  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import RNAStab  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import RPromoter  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import SameRank  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Septagon  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Shape  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Signature  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import SinkRank  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import SItem  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import SourceRank  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Square  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Star  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import StyleItem  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Tab  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Terminator  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import ThreePovOverhang  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Trapezium  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Triangle  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import TripleOctagon  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Underline  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import UTR  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import toLabelValue  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import toLabel  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import textLabel  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import xLabel  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import xTextLabel  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import textLabelValue  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import forceLabels  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import bgColor  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import bgColors  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import fillColor  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import fillColors  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import fontColor  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import penColor  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import color  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Style  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import style  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import styles  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import dashed  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import dotted  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import solid  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import bold  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import invis  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import filled  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import diagonals  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import striped  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import wedged  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import rounded  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import tapered  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import radial  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import penWidth  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import gradientAngle  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import shape  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Arrow  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import arrowTo  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import arrowFrom  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import edgeEnds  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import box  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import crow  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import diamond  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import dotArrow  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import inv  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import noArrow  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import vee  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import oDot  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import oBox  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import oDiamond  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import invDot  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import invODot  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import ordering  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import rank  # NOQA (re-exported)  #95 (line in Coconut source)
from prelude.Data.GraphViz.Commands import Circo  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import Dot  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import Fdp  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import GraphvizCommand  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import Neato  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import Osage  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import Patchwork  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import Sfdp  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import TwoPi  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import dirCommand  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import undirCommand  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import commandFor  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import GraphvizOutput  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import Bmp  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import Canon  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import DotOutput  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import XDot  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import Eps  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import Fig  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import Gd  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import Gd2  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import Gif  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import Ico  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import Imap  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import Cmapx  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import ImapNP  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import CmapxNP  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import Jpeg  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import Pdf  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import Plain  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import PlainExt  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import Png  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import Ps  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import Ps2  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import Svg  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import SvgZ  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import Tiff  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import Vml  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import VmlZ  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import Vrml  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import WBmp  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import WebP  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import GraphvizCanvas  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import Gtk  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import Xlib  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import addExtension  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import runGraphviz  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import runGraphvizCommand  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import graphvizWithHandle  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import runGraphvizCanvas  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import runGraphvizCanvas_  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import isGraphvizInstalled  # NOQA (re-exported)  #236 (line in Coconut source)
from prelude.Data.GraphViz.Commands import quitWithoutGraphviz  # NOQA (re-exported)  #236 (line in Coconut source)

#: a node's or edge's attributes, and its label
_coconut_typevar_NL_0 = _coconut.typing.TypeVar("_coconut_typevar_NL_0", infer_variance=True)  #293 (line in Coconut source)
if TYPE_CHECKING:  #293 (line in Coconut source)
    AttributeNode = _coconut.TypeAliasType("AttributeNode", '(_coconut.typing.Tuple[_coconut.typing.Sequence[Attribute], _coconut_typevar_NL_0])', type_params=(_coconut_typevar_NL_0,))  # type: _coconut.typing.TypeAlias  #293 (line in Coconut source)
else:  #293 (line in Coconut source)
    AttributeNode = _coconut_type_alias('AttributeNode', '(_coconut.typing.Tuple[_coconut.typing.Sequence[Attribute], _coconut_typevar_NL_0])', _coconut.globals(), None, None, (_coconut_typevar_NL_0,))  #293 (line in Coconut source)

_coconut_typevar_EL_0 = _coconut.typing.TypeVar("_coconut_typevar_EL_0", infer_variance=True)  #294 (line in Coconut source)
if TYPE_CHECKING:  #294 (line in Coconut source)
    AttributeEdge = _coconut.TypeAliasType("AttributeEdge", '(_coconut.typing.Tuple[_coconut.typing.Sequence[Attribute], _coconut_typevar_EL_0])', type_params=(_coconut_typevar_EL_0,))  # type: _coconut.typing.TypeAlias  #294 (line in Coconut source)
else:  #294 (line in Coconut source)
    AttributeEdge = _coconut_type_alias('AttributeEdge', '(_coconut.typing.Tuple[_coconut.typing.Sequence[Attribute], _coconut_typevar_EL_0])', _coconut.globals(), None, None, (_coconut_typevar_EL_0,))  #294 (line in Coconut source)



class Params(_coconut.NamedTuple("Params", [("isDirected", 'bool'), ("globalAttributes", '_coconut.typing.Sequence[GlobalAttributes]'), ("clusterBy", '_coconut.typing.Callable[[T.Any], NodeCluster[T.Any, T.Any]]'), ("isDotCluster", '_coconut.typing.Callable[[T.Any], bool]'), ("clusterID", '_coconut.typing.Callable[[T.Any], GraphID]'), ("fmtCluster", '_coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[GlobalAttributes]]'), ("fmtNode", '_coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[Attribute]]'), ("fmtEdge", '_coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[Attribute]]')])):  #297 (line in Coconut source)
    """
    data GraphvizParams n nl el cl l = Params
        { isDirected :: Bool, globalAttributes :: [GlobalAttributes]
        , clusterBy :: (n, nl) -> NodeCluster cl (n, l), isDotCluster :: cl -> Bool
        , clusterID :: cl -> GraphID, fmtCluster :: cl -> [GlobalAttributes]
        , fmtNode :: (n, l) -> Attributes, fmtEdge :: (n, n, el) -> Attributes }
    -- how to make Dot code of a graph. The functions take a node and its label
    --  in a tuple, an edge's nodes and its label, or a cluster, which can be
    --  of any type that has an order. clusterBy gives the clusters around a
    --  node, such as C("outer", C("inner", N(node)))
    """  #317 (line in Coconut source)


    __slots__ = ()  #297 (line in Coconut source)
    _coconut_is_data = True  #297 (line in Coconut source)
    __match_args__ = ('isDirected', 'globalAttributes', 'clusterBy', 'isDotCluster', 'clusterID', 'fmtCluster', 'fmtNode', 'fmtEdge')  #297 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #297 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #297 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #297 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #297 (line in Coconut source)
    def __eq__(self, other):  #297 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #297 (line in Coconut source)
    def __hash__(self):  #297 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #297 (line in Coconut source)
    if not TYPE_CHECKING:  #297 (line in Coconut source)
        isDirected: bool  #297 (line in Coconut source)
        globalAttributes: _coconut.typing.Sequence[GlobalAttributes]  #297 (line in Coconut source)
        clusterBy: _coconut.typing.Callable[[T.Any], NodeCluster[T.Any, T.Any]]  #297 (line in Coconut source)
        isDotCluster: _coconut.typing.Callable[[T.Any], bool]  #297 (line in Coconut source)
        clusterID: _coconut.typing.Callable[[T.Any], GraphID]  #297 (line in Coconut source)
        fmtCluster: _coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[GlobalAttributes]]  #297 (line in Coconut source)
        fmtNode: _coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[Attribute]]  #297 (line in Coconut source)
        fmtEdge: _coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[Attribute]]  #297 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #297 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #297 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #297 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #297 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #297 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (isDirected, globalAttributes, clusterBy, isDotCluster, clusterID, fmtCluster, fmtNode, fmtEdge,) = _coconut.data_field_getters(8)  #297 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #297 (line in Coconut source)
    def __new__(cls,  #297 (line in Coconut source)
        isDirected: bool=True,  #298 (line in Coconut source)
        globalAttributes: _coconut.typing.Sequence[GlobalAttributes]=noItems,  #299 (line in Coconut source)
        clusterBy: _coconut.typing.Callable[[T.Any], NodeCluster[T.Any, T.Any]]=N,  #300 (line in Coconut source)
        isDotCluster: _coconut.typing.Callable[[T.Any], bool]=lambda _: True,  #301 (line in Coconut source)
        clusterID: _coconut.typing.Callable[[T.Any], GraphID]=lambda _: Num(Int(0)),  #302 (line in Coconut source)
        fmtCluster: _coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[GlobalAttributes]]=lambda _: [],  #303 (line in Coconut source)
        fmtNode: _coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[Attribute]]=lambda _: [],  #304 (line in Coconut source)
        fmtEdge: _coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[Attribute]]=lambda _: []):  #305 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (isDirected, globalAttributes, clusterBy, isDotCluster, clusterID, fmtCluster, fmtNode, fmtEdge))  #297 (line in Coconut source)
    if not TYPE_CHECKING:  #297 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7]}  #297 (line in Coconut source)
        _field_defaults = {"isDirected": __new__.__defaults__[0], "globalAttributes": __new__.__defaults__[1], "clusterBy": __new__.__defaults__[2], "isDotCluster": __new__.__defaults__[3], "clusterID": __new__.__defaults__[4], "fmtCluster": __new__.__defaults__[5], "fmtNode": __new__.__defaults__[6], "fmtEdge": __new__.__defaults__[7]}  #297 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('isDirected', 'globalAttributes', 'clusterBy', 'isDotCluster', 'clusterID', 'fmtCluster', 'fmtNode', 'fmtEdge'))  #297 (line in Coconut source)

if TYPE_CHECKING:  #320 (line in Coconut source)
    GraphvizParams = _coconut.TypeAliasType("GraphvizParams", 'Params')  # type: _coconut.typing.TypeAlias  #320 (line in Coconut source)
else:  #320 (line in Coconut source)
    GraphvizParams = _coconut_type_alias('GraphvizParams', 'Params', _coconut.globals())  #320 (line in Coconut source)


#: defaultParams :: GraphvizParams n nl el cl nl
#: -- a directed graph, without clusters or attributes
defaultParams = Params()  #324 (line in Coconut source)

#: nonClusteredParams :: GraphvizParams n nl el () nl
nonClusteredParams = defaultParams  #327 (line in Coconut source)

#: quickParams :: (Labellable nl, Labellable el) => GraphvizParams n nl el () nl
#: -- shows the labels
quickParams = Params(  #331 (line in Coconut source)
    fmtNode=lambda node: [toLabel(node[1]),],  #332 (line in Coconut source)
    fmtEdge=lambda edge: [toLabel(edge[2]),])  #333 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #337 (line in Coconut source)

@_coconut_tco  #343 (line in Coconut source)
def setDirectedness(func: _coconut.typing.Callable[[Params, Gr], _coconut_typevar_R_0], params: Params, graph: Gr) -> _coconut_typevar_R_0:  #337 (line in Coconut source)
    """
    setDirectedness :: (Ord el, Graph gr) => (GraphvizParams Node nl el cl l -> gr nl el -> a)
                       -> GraphvizParams Node nl el cl l -> gr nl el -> a
    -- gives the function an undirected graph if every edge has one back that's
    --  the same: setDirectedness(graphToDot, params, graph)
    """  #343 (line in Coconut source)
    return _coconut_tail_call_of(func)(params._replace(isDirected=not _is_undirected(graph)), graph)  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setDirectedness)  #337 (line in Coconut source)


def _is_undirected(graph: Gr) -> bool:  #347 (line in Coconut source)
    _coconut_where_edges_0 = labEdges(graph)  #349 (line in Coconut source)


    return all(((end, start, label) in _coconut_where_edges_0 for start, end, label in _coconut_where_edges_0))  #348 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_undirected)  #347 (line in Coconut source)


@_coconut_tco  #352 (line in Coconut source)
def graphToDot(params: Params, graph: Gr) -> DotGraph[int]:  #352 (line in Coconut source)
    """
    graphToDot :: (Ord cl, Graph gr) => GraphvizParams Node nl el cl l -> gr nl el -> DotGraph Node
    """  #355 (line in Coconut source)
    return _coconut_tail_call_of(graphElemsToDot)(params, labNodes(graph), labEdges(graph))  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(graphToDot)  #352 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #359 (line in Coconut source)

@_coconut_tco  #370 (line in Coconut source)
def graphElemsToDot(  #359 (line in Coconut source)
    params: Params,  #360 (line in Coconut source)
    nodes: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.Any])],  #361 (line in Coconut source)
    edges: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_A_0, T.Any])]  #362 (line in Coconut source)
    ) -> DotGraph[_coconut_typevar_A_0]:  #363 (line in Coconut source)
    """
    graphElemsToDot :: (Ord cl, Ord n)
                    => GraphvizParams n nl el cl l -> [(n, nl)] -> [(n, n, el)] -> DotGraph n
    -- graphToDot, for a graph of any kind. Edges in an undirected graph go
    --  from smaller nodes to larger ones, and the others are left out, since
    --  they're taken to be the same edges
    """  #370 (line in Coconut source)
    _coconut_where_subs_0, _coconut_where_alone_0 = clustersToNodes(  #386 (line in Coconut source)
        params.clusterBy,  #387 (line in Coconut source)
        params.isDotCluster,  #388 (line in Coconut source)
        params.clusterID,  #389 (line in Coconut source)
        params.fmtCluster,  #390 (line in Coconut source)
        params.fmtNode,  #391 (line in Coconut source)
        nodes)  #392 (line in Coconut source)


    return _coconut_tail_call_of(DotGraph)(False, params.isDirected, Nothing(), DotStmts(params.globalAttributes, _coconut_where_subs_0, _coconut_where_alone_0, [DotEdge(edge[0], edge[1], params.fmtEdge(edge)) for edge in edges if params.isDirected or edge[0] <= edge[1]]))  # type: ignore  #371 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(graphElemsToDot)  #359 (line in Coconut source)


@_coconut_tco  #396 (line in Coconut source)
def dotToGraph(graph: DotRepr[int]) -> Gr[_coconut.typing.Sequence[Attribute], _coconut.typing.Sequence[Attribute]]:  #396 (line in Coconut source)
    """
    dotToGraph :: (DotRepr dg Node, Graph gr) => dg Node -> gr Attributes Attributes
    -- without the clusters or global attributes, and with edges in both
    --  directions if the graph is undirected
    """  #401 (line in Coconut source)
    return _coconut_tail_call_of(mkGraph)(  #402 (line in Coconut source)
        [(node.nodeID, node.nodeAttributes) for node in graphNodes(graph)], [  #403 (line in Coconut source)
            both  #405 (line in Coconut source)
            for start, end, attributes in graphEdges(graph)  #406 (line in Coconut source)
            for both in (  #407 (line in Coconut source)
                [(start, end, attributes),]  #408 (line in Coconut source)
                if graphIsDirected(graph)  #409 (line in Coconut source)
                else [(end, start, attributes), (start, end, attributes)])])  #410 (line in Coconut source)


# Attributes from Graphviz:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dotToGraph)  #396 (line in Coconut source)


@_coconut_tco  #419 (line in Coconut source)
def graphToGraph(params: Params, graph: Gr) -> IO[Gr]:  #419 (line in Coconut source)
    """
    graphToGraph :: (Ord cl, Graph gr) => GraphvizParams Node nl el cl l -> gr nl el
                                       -> IO (gr (AttributeNode nl) (AttributeEdge el))
    -- the graph with the attributes that Graphviz gives it, such as each
    --  node's position, before the labels: (attributes, label)
    """  #425 (line in Coconut source)
    _coconut_where_with_ids_0 = addEdgeIDs(graph)  #433 (line in Coconut source)


    return _coconut_tail_call_of(dotAttributes)(  #426 (line in Coconut source)
        params.isDirected,  #427 (line in Coconut source)
        _coconut_where_with_ids_0,  #428 (line in Coconut source)
        graphToDot(  #429 (line in Coconut source)
            params._replace(fmtEdge=setEdgeIDAttribute(params.fmtEdge)), _coconut_where_with_ids_0))  #430 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(graphToGraph)  #419 (line in Coconut source)


@_coconut_tco  #436 (line in Coconut source)
def dotizeGraph(params: Params, graph: Gr) -> Gr:  #436 (line in Coconut source)
    """
    dotizeGraph :: (Ord cl, Graph gr) => GraphvizParams Node nl el cl l -> gr nl el
                                      -> gr (AttributeNode nl) (AttributeEdge el)
    -- graphToGraph for only the layout, without any IO, since the same graph
    --  is always laid out in the same way
    """  #442 (line in Coconut source)
    return _coconut_tail_call_of(unsafePerformIO)(  #443 (line in Coconut source)
        graphToGraph(  #444 (line in Coconut source)
            params._replace(fmtCluster=lambda _: [], fmtNode=lambda _: [], fmtEdge=lambda _: []),  #445 (line in Coconut source)
            graph))  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dotizeGraph)  #436 (line in Coconut source)


_coconut_typevar_EL_1 = _coconut.typing.TypeVar("_coconut_typevar_EL_1", infer_variance=True)  #452 (line in Coconut source)
if TYPE_CHECKING:  #452 (line in Coconut source)
    class _coconut_data_fields_EID(_coconut.typing.Tuple['str', '_coconut_typevar_EL_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_EL_1]):  #452 (line in Coconut source)
        __match_args__ = ('eID', 'eLbl')  #452 (line in Coconut source)
        def __new__(cls, eID: 'str', eLbl: '_coconut_typevar_EL_1'):  #452 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #452 (line in Coconut source)
        @_coconut.property  #452 (line in Coconut source)
        def eID(self) -> 'str':  #452 (line in Coconut source)
            raise _coconut.NotImplementedError()  #452 (line in Coconut source)
        @_coconut.property  #452 (line in Coconut source)
        def eLbl(self) -> '_coconut_typevar_EL_1':  #452 (line in Coconut source)
            raise _coconut.NotImplementedError()  #452 (line in Coconut source)
else:  #452 (line in Coconut source)
    class _coconut_data_fields_EID(_coconut.NamedTuple("EID", [("eID", 'str'), ("eLbl", '_coconut_typevar_EL_1')]), _coconut.typing.Generic[_coconut_typevar_EL_1]):  #452 (line in Coconut source)
        __slots__ = ()  #452 (line in Coconut source)
@deriving(Ord)  #451 (line in Coconut source)
class EID(_coconut_data_fields_EID[_coconut_typevar_EL_1], _coconut.typing.Generic[_coconut_typevar_EL_1]):  #452 (line in Coconut source)
    """
    data EdgeID el = EID {eID :: Text, eLbl :: el}
    -- an edge's label, and something to tell it apart by from the others
    --  between the same nodes
    """  #457 (line in Coconut source)
    __slots__ = ()  #452 (line in Coconut source)
    _coconut_is_data = True  #452 (line in Coconut source)
    __match_args__ = ('eID', 'eLbl')  #452 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #452 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #452 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #452 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #452 (line in Coconut source)
    def __eq__(self, other):  #452 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #452 (line in Coconut source)
    def __hash__(self):  #452 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #452 (line in Coconut source)
    if not TYPE_CHECKING:  #452 (line in Coconut source)
        eID: str  #452 (line in Coconut source)
        eLbl: _coconut_typevar_EL_1  #452 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #452 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #452 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #452 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #452 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #452 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (eID, eLbl,) = _coconut.data_field_getters(2)  #452 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #452 (line in Coconut source)
    __record_syntax__ = True  #458 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('eID', 'eLbl'))  #458 (line in Coconut source)

_coconut_typevar_EL_2 = _coconut.typing.TypeVar("_coconut_typevar_EL_2", infer_variance=True)  #461 (line in Coconut source)
if TYPE_CHECKING:  #461 (line in Coconut source)
    EdgeID = _coconut.TypeAliasType("EdgeID", 'EID[_coconut_typevar_EL_2]', type_params=(_coconut_typevar_EL_2,))  # type: _coconut.typing.TypeAlias  #461 (line in Coconut source)
else:  #461 (line in Coconut source)
    EdgeID = _coconut_type_alias('EdgeID', 'EID[_coconut_typevar_EL_2]', _coconut.globals(), None, None, (_coconut_typevar_EL_2,))  #461 (line in Coconut source)



@_coconut_tco  #464 (line in Coconut source)
def addEdgeIDs(graph: Gr) -> Gr:  #464 (line in Coconut source)
    """
    addEdgeIDs :: Graph gr => gr nl el -> gr nl (EdgeID el)
    """  #467 (line in Coconut source)
    return _coconut_tail_call_of(mkGraph)(  #468 (line in Coconut source)
        labNodes(graph), [  #469 (line in Coconut source)
            (start, end, EID(str(i), label))  #471 (line in Coconut source)
            for i, (start, end, label) in enumerate(labEdges(graph), 1)])  #472 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addEdgeIDs)  #464 (line in Coconut source)


_ID_NAME = "graphviz_distinguish_multiple_edges"  #477 (line in Coconut source)


def setEdgeIDAttribute(func: _coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[Attribute]]) -> _coconut.typing.Callable[[T.Any], T.List[Attribute]]:  #480 (line in Coconut source)
    """
    setEdgeIDAttribute :: (LEdge el -> Attributes) -> (LEdge (EdgeID el) -> Attributes)
    -- also puts the ID into a custom attribute
    """  #484 (line in Coconut source)
    return lambda edge: [  #485 (line in Coconut source)
        customAttribute(_ID_NAME, edge[2].eID),  #486 (line in Coconut source)
        *func((edge[0], edge[1], edge[2].eLbl))]  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setEdgeIDAttribute)  #480 (line in Coconut source)


@_coconut_tco  #491 (line in Coconut source)
def dotAttributes(directed: bool, graph: Gr, dot: DotRepr[int]) -> IO[Gr]:  #491 (line in Coconut source)
    """
    dotAttributes :: (Graph gr, PPDotRepr dg Node, FromGeneralisedDot dg Node)
                  => Bool -> gr nl (EdgeID el) -> dg Node
                  -> IO (gr (AttributeNode nl) (AttributeEdge el))
    -- the graph with the attributes that Graphviz gives to Dot code for it,
    --  which has to have the edges' IDs
    """  #498 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _G.DotGraph[int]  #499 (line in Coconut source)
    return _coconut_tail_call_of(graphvizWithHandle(  #499 (line in Coconut source)
        dirCommand if directed else undirCommand,  #500 (line in Coconut source)
        dot,  #501 (line in Coconut source)
        DotOutput(),  #502 (line in Coconut source)
        _coconut_partial(hGetDot, _coconut.Annotated['_G.DotGraph[int]', _coconut_type_expr_0])  #503 (line in Coconut source)
        ).__fmap__)(_coconut_partial(augmentGraph, graph))  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dotAttributes)  #491 (line in Coconut source)


@_coconut_tco  #507 (line in Coconut source)
def augmentGraph(graph: Gr, dot: DotRepr[int]) -> Gr:  #507 (line in Coconut source)
    """
    augmentGraph :: (Graph gr, DotRepr dg Node)
                 => gr nl (EdgeID el) -> dg Node -> gr (AttributeNode nl) (AttributeEdge el)
    """  #511 (line in Coconut source)
    _coconut_where_nodes_0 = {node.nodeID: node.nodeAttributes for node in graphNodes(dot)}  #519 (line in Coconut source)
    _coconut_where_edges_1 = {  #520 (line in Coconut source)
        customValue(name): attributes  #521 (line in Coconut source)
        for edge in graphEdges(dot)  #522 (line in Coconut source)
        for name, attributes in [  #523 (line in Coconut source)
            fromJust(findSpecifiedCustom(_ID_NAME, edge.edgeAttributes)),]}  #524 (line in Coconut source)


    return _coconut_tail_call_of(mkGraph)(  #512 (line in Coconut source)
        [(n, (_coconut_where_nodes_0[n], label)) for n, label in labNodes(graph)], [  #513 (line in Coconut source)
            (start, end, (_coconut_where_edges_1[label.eID], label.eLbl))  #515 (line in Coconut source)
            for start, end, label in labEdges(graph)])  #516 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(augmentGraph)  #507 (line in Coconut source)


@_coconut_tco  #529 (line in Coconut source)
def preview(graph: Gr) -> IO[Unit]:  #529 (line in Coconut source)
    """
    preview :: (Ord el, Graph gr, Labellable nl, Labellable el) => gr nl el -> IO ()
    -- shows a graph with its labels in a window (of the X Window System), and
    --  goes on without waiting for it to be closed
    """  #534 (line in Coconut source)
    return _coconut_tail_call_of(void)(  #535 (line in Coconut source)
        forkIO(  #536 (line in Coconut source)
            void(  #537 (line in Coconut source)
                runGraphvizCanvas_(  #538 (line in Coconut source)
                    setDirectedness(graphToDot, quickParams, graph), Xlib()))))  #539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preview)  #529 (line in Coconut source)


__all__ = [  #546 (line in Coconut source)
    "C",  #547 (line in Coconut source)
    "N",  #548 (line in Coconut source)
    "NodeCluster",  #549 (line in Coconut source)
    "clustersToNodes",  #550 (line in Coconut source)
    "AttributeNode",  #551 (line in Coconut source)
    "AttributeEdge",  #552 (line in Coconut source)
    "Params",  #553 (line in Coconut source)
    "GraphvizParams",  #554 (line in Coconut source)
    "defaultParams",  #555 (line in Coconut source)
    "nonClusteredParams",  #556 (line in Coconut source)
    "quickParams",  #557 (line in Coconut source)
    "setDirectedness",  #558 (line in Coconut source)
    "graphToDot",  #559 (line in Coconut source)
    "graphElemsToDot",  #560 (line in Coconut source)
    "dotToGraph",  #561 (line in Coconut source)
    "graphToGraph",  #562 (line in Coconut source)
    "dotizeGraph",  #563 (line in Coconut source)
    "EID",  #564 (line in Coconut source)
    "EdgeID",  #565 (line in Coconut source)
    "addEdgeIDs",  #566 (line in Coconut source)
    "setEdgeIDAttribute",  #567 (line in Coconut source)
    "dotAttributes",  #568 (line in Coconut source)
    "augmentGraph",  #569 (line in Coconut source)
    "preview",  #570 (line in Coconut source)
    "DotEdge",  #571 (line in Coconut source)
    "DotNode",  #572 (line in Coconut source)
    "EdgeAttrs",  #573 (line in Coconut source)
    "GlobalAttributes",  #574 (line in Coconut source)
    "GraphAttrs",  #575 (line in Coconut source)
    "GraphID",  #576 (line in Coconut source)
    "NodeAttrs",  #577 (line in Coconut source)
    "Num",  #578 (line in Coconut source)
    "Str",  #579 (line in Coconut source)
    "numericValue",  #580 (line in Coconut source)
    "withGlob",  #581 (line in Coconut source)
    "ClusterLookup",  #582 (line in Coconut source)
    "NodeLookup",  #583 (line in Coconut source)
    "Path",  #584 (line in Coconut source)
    "getDotEdges",  #585 (line in Coconut source)
    "getGraphInfo",  #586 (line in Coconut source)
    "getNodeLookup",  #587 (line in Coconut source)
    "Dbl",  #588 (line in Coconut source)
    "Int",  #589 (line in Coconut source)
    "Number",  #590 (line in Coconut source)
    "DotRepr",  #591 (line in Coconut source)
    "fromCanonical",  #592 (line in Coconut source)
    "getID",  #593 (line in Coconut source)
    "setID",  #594 (line in Coconut source)
    "graphIsDirected",  #595 (line in Coconut source)
    "setIsDirected",  #596 (line in Coconut source)
    "graphIsStrict",  #597 (line in Coconut source)
    "setStrictness",  #598 (line in Coconut source)
    "mapDotGraph",  #599 (line in Coconut source)
    "graphStructureInformation",  #600 (line in Coconut source)
    "nodeInformation",  #601 (line in Coconut source)
    "edgeInformation",  #602 (line in Coconut source)
    "unAnonymise",  #603 (line in Coconut source)
    "graphStructureInformationClean",  #604 (line in Coconut source)
    "nodeInformationClean",  #605 (line in Coconut source)
    "edgeInformationClean",  #606 (line in Coconut source)
    "graphNodes",  #607 (line in Coconut source)
    "graphEdges",  #608 (line in Coconut source)
    "printDotGraph",  #609 (line in Coconut source)
    "parseDotGraph",  #610 (line in Coconut source)
    "parseDotGraphLiberally",  #611 (line in Coconut source)
    "toGraphID",  #612 (line in Coconut source)
    "textGraphID",  #613 (line in Coconut source)
    "DotGraph",  #614 (line in Coconut source)
    "DotStmts",  #615 (line in Coconut source)
    "DotStatements",  #616 (line in Coconut source)
    "DotSG",  #617 (line in Coconut source)
    "DotSubGraph",  #618 (line in Coconut source)
    "ArrMod",  #619 (line in Coconut source)
    "ArrowShape",  #620 (line in Coconut source)
    "ArrowType",  #621 (line in Coconut source)
    "AType",  #622 (line in Coconut source)
    "Box",  #623 (line in Coconut source)
    "BothSides",  #624 (line in Coconut source)
    "Crow",  #625 (line in Coconut source)
    "Diamond",  #626 (line in Coconut source)
    "DotArrow",  #627 (line in Coconut source)
    "Inv",  #628 (line in Coconut source)
    "NoArrow",  #629 (line in Coconut source)
    "OpenArrow",  #630 (line in Coconut source)
    "Tee",  #631 (line in Coconut source)
    "Vee",  #632 (line in Coconut source)
    "noMods",  #633 (line in Coconut source)
    "normal",  #634 (line in Coconut source)
    "openMod",  #635 (line in Coconut source)
    "Assembly",  #636 (line in Coconut source)
    "Back",  #637 (line in Coconut source)
    "Both",  #638 (line in Coconut source)
    "Box3D",  #639 (line in Coconut source)
    "BoxShape",  #640 (line in Coconut source)
    "CDS",  #641 (line in Coconut source)
    "Circle",  #642 (line in Coconut source)
    "Component",  #643 (line in Coconut source)
    "DiamondShape",  #644 (line in Coconut source)
    "DirType",  #645 (line in Coconut source)
    "DoubleCircle",  #646 (line in Coconut source)
    "DoubleOctagon",  #647 (line in Coconut source)
    "Egg",  #648 (line in Coconut source)
    "Ellipse",  #649 (line in Coconut source)
    "FivePovOverhang",  #650 (line in Coconut source)
    "Folder",  #651 (line in Coconut source)
    "Forward",  #652 (line in Coconut source)
    "Hexagon",  #653 (line in Coconut source)
    "House",  #654 (line in Coconut source)
    "InEdges",  #655 (line in Coconut source)
    "Insulator",  #656 (line in Coconut source)
    "InvHouse",  #657 (line in Coconut source)
    "InvTrapezium",  #658 (line in Coconut source)
    "InvTriangle",  #659 (line in Coconut source)
    "LArrow",  #660 (line in Coconut source)
    "LPromoter",  #661 (line in Coconut source)
    "MaxRank",  #662 (line in Coconut source)
    "MCircle",  #663 (line in Coconut source)
    "MDiamond",  #664 (line in Coconut source)
    "MinRank",  #665 (line in Coconut source)
    "MRecord",  #666 (line in Coconut source)
    "MSquare",  #667 (line in Coconut source)
    "NoDir",  #668 (line in Coconut source)
    "NoOverhang",  #669 (line in Coconut source)
    "Note",  #670 (line in Coconut source)
    "Octagon",  #671 (line in Coconut source)
    "Order",  #672 (line in Coconut source)
    "OutEdges",  #673 (line in Coconut source)
    "Parallelogram",  #674 (line in Coconut source)
    "Pentagon",  #675 (line in Coconut source)
    "PlainText",  #676 (line in Coconut source)
    "PointShape",  #677 (line in Coconut source)
    "Polygon",  #678 (line in Coconut source)
    "PrimerSite",  #679 (line in Coconut source)
    "Promoter",  #680 (line in Coconut source)
    "ProteaseSite",  #681 (line in Coconut source)
    "ProteinStab",  #682 (line in Coconut source)
    "RankType",  #683 (line in Coconut source)
    "RArrow",  #684 (line in Coconut source)
    "Record",  #685 (line in Coconut source)
    "RestrictionSite",  #686 (line in Coconut source)
    "Ribosite",  #687 (line in Coconut source)
    "RNAStab",  #688 (line in Coconut source)
    "RPromoter",  #689 (line in Coconut source)
    "SameRank",  #690 (line in Coconut source)
    "Septagon",  #691 (line in Coconut source)
    "Shape",  #692 (line in Coconut source)
    "Signature",  #693 (line in Coconut source)
    "SinkRank",  #694 (line in Coconut source)
    "SItem",  #695 (line in Coconut source)
    "SourceRank",  #696 (line in Coconut source)
    "Square",  #697 (line in Coconut source)
    "Star",  #698 (line in Coconut source)
    "StyleItem",  #699 (line in Coconut source)
    "Tab",  #700 (line in Coconut source)
    "Terminator",  #701 (line in Coconut source)
    "ThreePovOverhang",  #702 (line in Coconut source)
    "Trapezium",  #703 (line in Coconut source)
    "Triangle",  #704 (line in Coconut source)
    "TripleOctagon",  #705 (line in Coconut source)
    "Underline",  #706 (line in Coconut source)
    "UTR",  #707 (line in Coconut source)
    "toLabelValue",  #708 (line in Coconut source)
    "toLabel",  #709 (line in Coconut source)
    "textLabel",  #710 (line in Coconut source)
    "xLabel",  #711 (line in Coconut source)
    "xTextLabel",  #712 (line in Coconut source)
    "textLabelValue",  #713 (line in Coconut source)
    "forceLabels",  #714 (line in Coconut source)
    "bgColor",  #715 (line in Coconut source)
    "bgColors",  #716 (line in Coconut source)
    "fillColor",  #717 (line in Coconut source)
    "fillColors",  #718 (line in Coconut source)
    "fontColor",  #719 (line in Coconut source)
    "penColor",  #720 (line in Coconut source)
    "color",  #721 (line in Coconut source)
    "Style",  #722 (line in Coconut source)
    "style",  #723 (line in Coconut source)
    "styles",  #724 (line in Coconut source)
    "dashed",  #725 (line in Coconut source)
    "dotted",  #726 (line in Coconut source)
    "solid",  #727 (line in Coconut source)
    "bold",  #728 (line in Coconut source)
    "invis",  #729 (line in Coconut source)
    "filled",  #730 (line in Coconut source)
    "diagonals",  #731 (line in Coconut source)
    "striped",  #732 (line in Coconut source)
    "wedged",  #733 (line in Coconut source)
    "rounded",  #734 (line in Coconut source)
    "tapered",  #735 (line in Coconut source)
    "radial",  #736 (line in Coconut source)
    "penWidth",  #737 (line in Coconut source)
    "gradientAngle",  #738 (line in Coconut source)
    "shape",  #739 (line in Coconut source)
    "Arrow",  #740 (line in Coconut source)
    "arrowTo",  #741 (line in Coconut source)
    "arrowFrom",  #742 (line in Coconut source)
    "edgeEnds",  #743 (line in Coconut source)
    "box",  #744 (line in Coconut source)
    "crow",  #745 (line in Coconut source)
    "diamond",  #746 (line in Coconut source)
    "dotArrow",  #747 (line in Coconut source)
    "inv",  #748 (line in Coconut source)
    "noArrow",  #749 (line in Coconut source)
    "vee",  #750 (line in Coconut source)
    "oDot",  #751 (line in Coconut source)
    "oBox",  #752 (line in Coconut source)
    "oDiamond",  #753 (line in Coconut source)
    "invDot",  #754 (line in Coconut source)
    "invODot",  #755 (line in Coconut source)
    "ordering",  #756 (line in Coconut source)
    "rank",  #757 (line in Coconut source)
    "Circo",  #758 (line in Coconut source)
    "Dot",  #759 (line in Coconut source)
    "Fdp",  #760 (line in Coconut source)
    "GraphvizCommand",  #761 (line in Coconut source)
    "Neato",  #762 (line in Coconut source)
    "Osage",  #763 (line in Coconut source)
    "Patchwork",  #764 (line in Coconut source)
    "Sfdp",  #765 (line in Coconut source)
    "TwoPi",  #766 (line in Coconut source)
    "dirCommand",  #767 (line in Coconut source)
    "undirCommand",  #768 (line in Coconut source)
    "commandFor",  #769 (line in Coconut source)
    "GraphvizOutput",  #770 (line in Coconut source)
    "Bmp",  #771 (line in Coconut source)
    "Canon",  #772 (line in Coconut source)
    "DotOutput",  #773 (line in Coconut source)
    "XDot",  #774 (line in Coconut source)
    "Eps",  #775 (line in Coconut source)
    "Fig",  #776 (line in Coconut source)
    "Gd",  #777 (line in Coconut source)
    "Gd2",  #778 (line in Coconut source)
    "Gif",  #779 (line in Coconut source)
    "Ico",  #780 (line in Coconut source)
    "Imap",  #781 (line in Coconut source)
    "Cmapx",  #782 (line in Coconut source)
    "ImapNP",  #783 (line in Coconut source)
    "CmapxNP",  #784 (line in Coconut source)
    "Jpeg",  #785 (line in Coconut source)
    "Pdf",  #786 (line in Coconut source)
    "Plain",  #787 (line in Coconut source)
    "PlainExt",  #788 (line in Coconut source)
    "Png",  #789 (line in Coconut source)
    "Ps",  #790 (line in Coconut source)
    "Ps2",  #791 (line in Coconut source)
    "Svg",  #792 (line in Coconut source)
    "SvgZ",  #793 (line in Coconut source)
    "Tiff",  #794 (line in Coconut source)
    "Vml",  #795 (line in Coconut source)
    "VmlZ",  #796 (line in Coconut source)
    "Vrml",  #797 (line in Coconut source)
    "WBmp",  #798 (line in Coconut source)
    "WebP",  #799 (line in Coconut source)
    "GraphvizCanvas",  #800 (line in Coconut source)
    "Gtk",  #801 (line in Coconut source)
    "Xlib",  #802 (line in Coconut source)
    "addExtension",  #803 (line in Coconut source)
    "runGraphviz",  #804 (line in Coconut source)
    "runGraphvizCommand",  #805 (line in Coconut source)
    "graphvizWithHandle",  #806 (line in Coconut source)
    "runGraphvizCanvas",  #807 (line in Coconut source)
    "runGraphvizCanvas_",  #808 (line in Coconut source)
    "isGraphvizInstalled",  #809 (line in Coconut source)
    "quitWithoutGraphviz"]  #810 (line in Coconut source)
