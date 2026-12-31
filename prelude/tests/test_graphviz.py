#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xef682eaf

# Compiled with Coconut version 3.4.0-post_dev117
# This file was compiled from ../../prelude-source/tests/test_graphviz.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the Data.GraphViz modules (the graphviz package), with its own properties."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev117', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



import shutil  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

from prelude import read  #8 (line in Coconut source)
from prelude import show  #8 (line in Coconut source)
from prelude.base.classes import liftA2  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.io import unIO  #11 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Nothing  #12 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.Control.Monad import mapM_  #13 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import edges  #14 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import emap  #14 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import labEdges  #14 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import labNodes  #14 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import mkGraph  #14 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import nmap  #14 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import nodes  #14 (line in Coconut source)
from prelude.Data.GraphViz import quitWithoutGraphviz  #23 (line in Coconut source)
from prelude.Data.GraphViz import C  #23 (line in Coconut source)
from prelude.Data.GraphViz import Circle  #23 (line in Coconut source)
from prelude.Data.GraphViz import Circo  #23 (line in Coconut source)
from prelude.Data.GraphViz import DotEdge  #23 (line in Coconut source)
from prelude.Data.GraphViz import DotNode  #23 (line in Coconut source)
from prelude.Data.GraphViz import GraphAttrs  #23 (line in Coconut source)
from prelude.Data.GraphViz import MDiamond  #23 (line in Coconut source)
from prelude.Data.GraphViz import N  #23 (line in Coconut source)
from prelude.Data.GraphViz import Num  #23 (line in Coconut source)
from prelude.Data.GraphViz import Png  #23 (line in Coconut source)
from prelude.Data.GraphViz import Record  #23 (line in Coconut source)
from prelude.Data.GraphViz import Str  #23 (line in Coconut source)
from prelude.Data.GraphViz import Svg  #23 (line in Coconut source)
from prelude.Data.GraphViz import XDot  #23 (line in Coconut source)
from prelude.Data.GraphViz import addExtension  #23 (line in Coconut source)
from prelude.Data.GraphViz import color  #23 (line in Coconut source)
from prelude.Data.GraphViz import defaultParams  #23 (line in Coconut source)
from prelude.Data.GraphViz import dotizeGraph  #23 (line in Coconut source)
from prelude.Data.GraphViz import dotToGraph  #23 (line in Coconut source)
from prelude.Data.GraphViz import edgeInformation  #23 (line in Coconut source)
from prelude.Data.GraphViz import edgeInformationClean  #23 (line in Coconut source)
from prelude.Data.GraphViz import filled  #23 (line in Coconut source)
from prelude.Data.GraphViz import fromCanonical  #23 (line in Coconut source)
from prelude.Data.GraphViz import graphEdges  #23 (line in Coconut source)
from prelude.Data.GraphViz import graphIsDirected  #23 (line in Coconut source)
from prelude.Data.GraphViz import graphNodes  #23 (line in Coconut source)
from prelude.Data.GraphViz import graphStructureInformation  #23 (line in Coconut source)
from prelude.Data.GraphViz import graphToDot  #23 (line in Coconut source)
from prelude.Data.GraphViz import isGraphvizInstalled  #23 (line in Coconut source)
from prelude.Data.GraphViz import nodeInformation  #23 (line in Coconut source)
from prelude.Data.GraphViz import nodeInformationClean  #23 (line in Coconut source)
from prelude.Data.GraphViz import nonClusteredParams  #23 (line in Coconut source)
from prelude.Data.GraphViz import parseDotGraph  #23 (line in Coconut source)
from prelude.Data.GraphViz import parseDotGraphLiberally  #23 (line in Coconut source)
from prelude.Data.GraphViz import printDotGraph  #23 (line in Coconut source)
from prelude.Data.GraphViz import quickParams  #23 (line in Coconut source)
from prelude.Data.GraphViz import runGraphviz  #23 (line in Coconut source)
from prelude.Data.GraphViz import runGraphvizCommand  #23 (line in Coconut source)
from prelude.Data.GraphViz import setDirectedness  #23 (line in Coconut source)
from prelude.Data.GraphViz import shape  #23 (line in Coconut source)
from prelude.Data.GraphViz import style  #23 (line in Coconut source)
from prelude.Data.GraphViz import textLabel  #23 (line in Coconut source)
from prelude.Data.GraphViz import toLabel  #23 (line in Coconut source)
from prelude.Data.GraphViz import unAnonymise  #23 (line in Coconut source)
from prelude.Data.GraphViz.Algorithms import canonicalise  #70 (line in Coconut source)
from prelude.Data.GraphViz.Algorithms import canonicaliseOptions  #70 (line in Coconut source)
from prelude.Data.GraphViz.Algorithms import transitiveReduction  #70 (line in Coconut source)
from prelude.Data.GraphViz.Algorithms import transitiveReductionOptions  #70 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import HTML  #76 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Complete as A  #77 (line in Coconut source)
from prelude.Data.GraphViz.Attributes import Values as V  #78 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Colors import X11  #79 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Internal import PN  #80 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Internal import LabelledPort  #80 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Internal import North  #80 (line in Coconut source)
from prelude.Data.GraphViz.Commands.IO import hGetStrict  #81 (line in Coconut source)
from prelude.Data.GraphViz.Commands.IO import readDotFile  #81 (line in Coconut source)
from prelude.Data.GraphViz.Commands.IO import runCommand  #81 (line in Coconut source)
from prelude.Data.GraphViz.Commands.IO import toUTF8  #81 (line in Coconut source)
from prelude.Data.GraphViz.Commands.IO import writeDotFile  #81 (line in Coconut source)
from prelude.Data.GraphViz.Exception import GVProgramExc  #88 (line in Coconut source)
from prelude.Data.GraphViz.Exception import NotDotCode  #88 (line in Coconut source)
from prelude.Data.GraphViz.Exception import NotUTF8Dot  #88 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import parseIt_  #89 (line in Coconut source)
from prelude.Data.GraphViz.PreProcessing import preProcess  #90 (line in Coconut source)
from prelude.Data.GraphViz.Printing import printIt  #91 (line in Coconut source)
from prelude.Data.GraphViz.Types import Canonical  #92 (line in Coconut source)
from prelude.Data.GraphViz.Types import Generalised  #92 (line in Coconut source)
from prelude.Data.GraphViz.Types import Graph  #92 (line in Coconut source)
from prelude.Data.GraphViz.Types import Monadic  #92 (line in Coconut source)
from prelude.Data.GraphViz.Types.Monadic import _coconut_op_U2d_U2d_U3e  #93 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #94 (line in Coconut source)
from prelude.Data.Version import Version  #95 (line in Coconut source)
from prelude.tests.graphviz_helpers import by_constructor  #96 (line in Coconut source)
from prelude.tests.graphviz_helpers import canonical_graph  #96 (line in Coconut source)
from prelude.tests.graphviz_helpers import generalised_graph  #96 (line in Coconut source)
from prelude.tests.graphviz_helpers import html_label  #96 (line in Coconut source)
from prelude.tests.graphviz_helpers import options  #96 (line in Coconut source)
from prelude.tests.helpers import raised  #103 (line in Coconut source)
from prelude.Test.QuickCheck import Gen  #104 (line in Coconut source)
from prelude.Test.QuickCheck import arbitrary  #104 (line in Coconut source)
from prelude.Test.QuickCheck import forAll  #104 (line in Coconut source)
from prelude.Test.QuickCheck import isSuccess  #104 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckResult  #104 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def _holds(gen: T.Any, pred: _coconut.typing.Callable[[T.Any], T.Any]) -> bool:  #113 (line in Coconut source)
    return _coconut_tail_call_of(isSuccess)(unIO(quickCheckResult(forAll(gen, pred))))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_holds)  #113 (line in Coconut source)


def _round_trips(tp: T.Any, x: T.Any) -> bool:  #117 (line in Coconut source)
    return parseIt_(tp, printIt(x)) == x  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_round_trips)  #117 (line in Coconut source)


@pytest.mark.parametrize("con", by_constructor, ids=((lambda _coconut_obj: _coconut_obj.__name__) if TYPE_CHECKING else _coconut.operator.attrgetter("__name__")))  #120 (line in Coconut source)
def test_attributes(con: T.Any) -> None:  #121 (line in Coconut source)
    assert _holds(by_constructor[con], lambda a: _round_trips(A.Attribute, a))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_attributes)  #120 (line in Coconut source)


def test_html_labels() -> None:  #125 (line in Coconut source)
    assert _holds(html_label, _coconut_partial(_round_trips, HTML.Label))  #126 (line in Coconut source)


# Graphs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_html_labels)  #125 (line in Coconut source)


_KINDS = (Canonical.DotGraph, Generalised.DotGraph, Graph.DotGraph)  #132 (line in Coconut source)


@pytest.mark.parametrize("gen", [canonical_graph, generalised_graph])  #135 (line in Coconut source)
def test_graphs(gen: T.Any) -> None:  #136 (line in Coconut source)
    kind = Canonical.DotGraph if gen is canonical_graph else Generalised.DotGraph  #137 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and kind[int]  # type: ignore  #138 (line in Coconut source)
    assert _holds(gen, lambda graph: parseDotGraph(_coconut.Annotated['kind[int]', _coconut_type_expr_0], printDotGraph(graph)) == graph)  # type: ignore  #138 (line in Coconut source)
    assert _holds(gen, lambda graph: preProcess(printDotGraph(graph)) == printDotGraph(graph))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_graphs)  #135 (line in Coconut source)


def test_generalising_keeps_code() -> None:  #142 (line in Coconut source)
    assert _holds(  #143 (line in Coconut source)
        canonical_graph,  #144 (line in Coconut source)
        lambda graph: printDotGraph(  #145 (line in Coconut source)
            fromCanonical(Generalised.DotGraph, graph)  #146 (line in Coconut source)
        ) == printDotGraph(graph))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_generalising_keeps_code)  #142 (line in Coconut source)


def test_indexed_graphs() -> None:  #151 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and Graph.DotGraph[int]  #152 (line in Coconut source)
    assert _holds(  #152 (line in Coconut source)
        canonical_graph.__fmap__(Graph.fromDotRepr),  #153 (line in Coconut source)
        lambda graph: parseDotGraph(_coconut.Annotated['Graph.DotGraph[int]', _coconut_type_expr_1], printDotGraph(graph)) == graph)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_indexed_graphs)  #151 (line in Coconut source)


_configured: Gen[T.Any] = liftA2((_coconut_comma_op), options, canonical_graph)  #158 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #158 (line in Coconut source)


def test_canonicalising_twice() -> None:  #161 (line in Coconut source)
    def right(given: T.Any) -> bool:  #162 (line in Coconut source)
        _coconut_where_opts_0, _coconut_where_graph_0 = given  #164 (line in Coconut source)
        _coconut_where_once_0 = canonicaliseOptions(_coconut_where_opts_0, _coconut_where_graph_0)  #165 (line in Coconut source)

        return canonicaliseOptions(_coconut_where_opts_0, _coconut_where_once_0) == _coconut_where_once_0  #163 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(right, None, lambda: {"T": lambda: T, "bool": lambda: bool})  #162 (line in Coconut source)


    assert _holds(_configured, right)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_canonicalising_twice)  #161 (line in Coconut source)


def test_canonicalising_keeps_nodes_and_edges() -> None:  #170 (line in Coconut source)
    def right(given: T.Any) -> bool:  #171 (line in Coconut source)
        _coconut_where_opts_1, _coconut_where_graph_1 = given  #175 (line in Coconut source)
        _coconut_where_after_0 = canonicaliseOptions(_coconut_where_opts_1, _coconut_where_graph_1)  #176 (line in Coconut source)

        return (nodeInformationClean(True, _coconut_where_graph_1) == nodeInformationClean(True, _coconut_where_after_0) and  #172 (line in Coconut source)
            _sorted_edges(_coconut_where_graph_1) == _sorted_edges(_coconut_where_after_0))  #173 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(right, None, lambda: {"T": lambda: T, "bool": lambda: bool})  #171 (line in Coconut source)


    assert _holds(_configured, right)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_canonicalising_keeps_nodes_and_edges)  #170 (line in Coconut source)


def _sorted_edges(graph: T.Any) -> T.List[str]:  #181 (line in Coconut source)
    return sorted(map(show, edgeInformationClean(True, graph)))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted_edges)  #181 (line in Coconut source)


def test_transitive_reduction() -> None:  #185 (line in Coconut source)
    def right(given: T.Any) -> bool:  #186 (line in Coconut source)
        _coconut_where_opts_2, _coconut_where_graph_2 = given  #190 (line in Coconut source)
        _coconut_where_once_1 = transitiveReductionOptions(_coconut_where_opts_2, _coconut_where_graph_2)  #191 (line in Coconut source)

        return (transitiveReductionOptions(_coconut_where_opts_2, _coconut_where_once_1) == _coconut_where_once_1 and  #187 (line in Coconut source)
            nodeInformationClean(True, _coconut_where_graph_2) == nodeInformationClean(True, _coconut_where_once_1))  #188 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(right, None, lambda: {"T": lambda: T, "bool": lambda: bool})  #186 (line in Coconut source)


    assert _holds(_configured, right)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_transitive_reduction)  #185 (line in Coconut source)


_coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[(_coconut.typing.Tuple[int, int, int])]  #196 (line in Coconut source)
_fgl: Gen[T.Any] = (  #196 (line in Coconut source)
    arbitrary(_coconut.Annotated['_coconut.typing.Sequence[(_coconut.tuple[int, int, int])]', _coconut_type_expr_2])  #197 (line in Coconut source)
    .__fmap__(lambda es: [(a % 7, b % 7, c) for a, b, c in es])  #198 (line in Coconut source)
    .__fmap__(lambda es: mkGraph([(n, str(n)) for n in range(7)], es)))  #199 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #196 (line in Coconut source)


@pytest.mark.parametrize("kind", _KINDS, ids=["Canonical", "Generalised", "Graph"])  #203 (line in Coconut source)
def test_everything_is_found(kind: T.Any) -> None:  #204 (line in Coconut source)
    def right(g: T.Any) -> bool:  #205 (line in Coconut source)
        directed = fromCanonical(kind, graphToDot(nonClusteredParams, g))  #206 (line in Coconut source)
        graph = fromCanonical(kind, setDirectedness(graphToDot, nonClusteredParams, g))  #207 (line in Coconut source)
        return (  #208 (line in Coconut source)
            [node.nodeID for node in graphNodes(graph)] == nodes(g)  #209 (line in Coconut source)
            and sorted(((e.fromNode, e.toNode) for e in graphEdges(directed))) == sorted(  #210 (line in Coconut source)
                edges(g))  #211 (line in Coconut source)
            and graphStructureInformation(graph) == (GraphAttrs([]), {}))  #213 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(right, None, lambda: {"T": lambda: T, "bool": lambda: bool})  #205 (line in Coconut source)


    assert _holds(_fgl, right)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_everything_is_found)  #203 (line in Coconut source)


def test_nodes_only_in_edges() -> None:  #219 (line in Coconut source)
    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and Generalised.DotGraph[int]  #220 (line in Coconut source)
    graph = parseDotGraph(_coconut.Annotated['Generalised.DotGraph[int]', _coconut_type_expr_3], "digraph { 3 -> 1 -> 2 }")  #220 (line in Coconut source)
    assert [node.nodeID for node in graphNodes(graph)] == [1, 2, 3]  #221 (line in Coconut source)


# Dot code:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nodes_only_in_edges)  #219 (line in Coconut source)


_SOURCE = r"""
/* a comment */ digraph G { // hi
#line 3
  rankdir=LR; size="5,5";
  node [shape=box, style=filled, color="red"]
  subgraph cluster_0 { label="first"; a -> b -> {c d} [weight=2]; e [label=<<b>x</b> y>] }
  subgraph cluster_1 { subgraph { rank=same; x; y } ; label="sec" + "ond"; z:f0:n -> x }
  a -> c; a -> z; "q r"; 12
  "long\
name" [URL="http://example.com/#x", my_own="yes"]
}"""  #237 (line in Coconut source)


def test_parsing() -> None:  #240 (line in Coconut source)
    _coconut_type_expr_4 = lambda: not TYPE_CHECKING and Generalised.DotGraph[str]  #241 (line in Coconut source)
    graph = parseDotGraph(_coconut.Annotated['Generalised.DotGraph[str]', _coconut_type_expr_4], _SOURCE)  #241 (line in Coconut source)
    assert graph.graphID == Just(Str("G"))  #242 (line in Coconut source)
    assert graphIsDirected(graph)  #243 (line in Coconut source)
    assert [node.nodeID for node in graphNodes(graph)] == [  #244 (line in Coconut source)
        "12",  #245 (line in Coconut source)
        "a",  #246 (line in Coconut source)
        "b",  #247 (line in Coconut source)
        "c",  #248 (line in Coconut source)
        "d",  #249 (line in Coconut source)
        "e",  #250 (line in Coconut source)
        "longname",  #251 (line in Coconut source)
        "q r",  #252 (line in Coconut source)
        "x",  #253 (line in Coconut source)
        "y",  #254 (line in Coconut source)
        "z"]  #255 (line in Coconut source)
    info = nodeInformation(True, graph)  #257 (line in Coconut source)
    assert info["x"][0] == (Just(Num(V.Int(1))),)  #258 (line in Coconut source)
    assert [show(a) for a in info["e"][1]] == [  #259 (line in Coconut source)
        "Color [WC (X11Color Red) Nothing]",  #260 (line in Coconut source)
        'Label (HtmlLabel (Text [Format Bold [Str "x"],Str " y"]))',  #261 (line in Coconut source)
        "Shape BoxShape",  #262 (line in Coconut source)
        "Style [SItem Filled []]"]  #263 (line in Coconut source)
    assert graphEdges(graph)[-1] == DotEdge("a", "z", [])  #265 (line in Coconut source)
    assert (  #266 (line in Coconut source)
        DotEdge("z", "x", [A.TailPort(LabelledPort(PN("f0"), Just(North()))),])  #267 (line in Coconut source)
        in graphEdges(graph))  #268 (line in Coconut source)
    globs, clusters = graphStructureInformation(graph)  #270 (line in Coconut source)
    assert globs == GraphAttrs(  #271 (line in Coconut source)
        [A.RankDir(V.FromLeft()), A.Size(V.GSize(5.0, Just(5.0)))])  #272 (line in Coconut source)
    assert list(clusters) == [Just(Num(V.Int(0))), Just(Num(V.Int(1)))]  #274 (line in Coconut source)
    _coconut_type_expr_5 = lambda: not TYPE_CHECKING and Generalised.DotGraph[str]  #275 (line in Coconut source)
    assert parseDotGraph(_coconut.Annotated['Generalised.DotGraph[str]', _coconut_type_expr_5], printDotGraph(graph)) == graph  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parsing)  #240 (line in Coconut source)


def test_printing() -> None:  #278 (line in Coconut source)
    _coconut_type_expr_6 = lambda: not TYPE_CHECKING and Generalised.DotGraph[str]  #279 (line in Coconut source)
    graph = parseDotGraph(_coconut.Annotated['Generalised.DotGraph[str]', _coconut_type_expr_6], _SOURCE)  #279 (line in Coconut source)
    assert printDotGraph(canonicalise(graph)) == """\
digraph G {
    graph [rankdir=LR
          ,size="5,5"];
    node [color=red
         ,shape=box
         ,style=filled];
    subgraph cluster_0 {
        graph [label=first
              ,rankdir=TB];
        a;
        b;
        c;
        d;
        e [label=<<B>x</B> y>];
        a -> b [weight=2];
        b -> c [weight=2];
        b -> d [weight=2];
        a -> c;
    }
    subgraph cluster_1 {
        graph [label=second
              ,rankdir=TB];
        x;
        y;
        z;
        z -> x [tailport="f0:n"];
    }
    12;
    longname [URL="http://example.com/#x"
             ,my_own=yes];
    "q r";
    a -> z;
}"""  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_printing)  #278 (line in Coconut source)


def test_reducing() -> None:  #316 (line in Coconut source)
    _coconut_type_expr_7 = lambda: not TYPE_CHECKING and Canonical.DotGraph[int]  #317 (line in Coconut source)
    graph = parseDotGraph(_coconut.Annotated['Canonical.DotGraph[int]', _coconut_type_expr_7],  #317 (line in Coconut source)
        "digraph { 1 -> 2; 2 -> 3; 1 -> 3; 3 -> 4; 1 -> 4; 4 -> 1; 5 -> 5 }")  #319 (line in Coconut source)
    assert [(e.fromNode, e.toNode) for e in transitiveReduction(graph).graphStatements.edgeStmts] == [  #321 (line in Coconut source)
        (1, 2),  #322 (line in Coconut source)
        (2, 3),  #323 (line in Coconut source)
        (3, 4),  #324 (line in Coconut source)
        (4, 1)]  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reducing)  #316 (line in Coconut source)


def test_errors() -> None:  #329 (line in Coconut source)
    wrong = "digraph { a [shape=nonsense] }"  #330 (line in Coconut source)
    _coconut_type_expr_8 = lambda: not TYPE_CHECKING and Canonical.DotGraph[str]  #331 (line in Coconut source)
    parse_as = _coconut_partial(parseDotGraph, _coconut.Annotated['Canonical.DotGraph[str]', _coconut_type_expr_8])  #331 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: parse_as(wrong))), NotDotCode)  #332 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: parse_as("not a graph"))), NotDotCode)  #333 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: toUTF8(b"\xff"))), NotUTF8Dot)  #334 (line in Coconut source)
    _coconut_type_expr_9 = lambda: not TYPE_CHECKING and Canonical.DotGraph[str]  #335 (line in Coconut source)
    liberal = parseDotGraphLiberally(_coconut.Annotated['Canonical.DotGraph[str]', _coconut_type_expr_9], wrong)  #335 (line in Coconut source)
    assert graphNodes(liberal) == [  #336 (line in Coconut source)
        DotNode("a", [A.UnknownAttribute("shape", "nonsense"),]),]  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors)  #329 (line in Coconut source)


def test_unanonymising() -> None:  #341 (line in Coconut source)
    _coconut_type_expr_10 = lambda: not TYPE_CHECKING and Generalised.DotGraph[str]  #342 (line in Coconut source)
    graph = parseDotGraph(_coconut.Annotated['Generalised.DotGraph[str]', _coconut_type_expr_10],  #342 (line in Coconut source)
        "digraph 3 { subgraph 7 { subgraph { a } } { b } }")  #344 (line in Coconut source)
    assert "subgraph 8 {" in printDotGraph(unAnonymise(graph))  #346 (line in Coconut source)
    assert "subgraph 9 {" in printDotGraph(unAnonymise(graph))  #347 (line in Coconut source)


# Types.Monadic:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_unanonymising)  #341 (line in Coconut source)


@do  #353 (line in Coconut source)
async def _inside() -> Monadic.DotM[str, Unit]:  #354 (line in Coconut source)
    await Monadic.nodeAttrs([style(filled), color(X11.White)])  #355 (line in Coconut source)
    await ((_coconut_op_U2d_U2d_U3e)("a0", "a1"))  #356 (line in Coconut source)
    await Monadic.graphAttrs([textLabel("process #1"),])  #357 (line in Coconut source)
    return Monadic.DotM.__pure__(())  #358 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inside)  #353 (line in Coconut source)


@do  #361 (line in Coconut source)
async def _whole() -> Monadic.DotM[str, Unit]:  #362 (line in Coconut source)
    await Monadic.cluster(Num(V.Int(0)), _inside())  #363 (line in Coconut source)
    await Monadic.node("start", [shape(MDiamond()),])  #364 (line in Coconut source)
    await ((_coconut_op_U2d_U2d_U3e)("start", "a0"))  #365 (line in Coconut source)
    await mapM_(lambda n: (_coconut_op_U2d_U2d_U3e)("a1", n), ["b", "c"])  #366 (line in Coconut source)
    await Monadic.anonSubgraph(Monadic.node_("d"))  #367 (line in Coconut source)
    return Monadic.DotM.__pure__(())  #368 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_whole)  #361 (line in Coconut source)


def test_monadic() -> None:  #371 (line in Coconut source)
    assert printDotGraph(Monadic.digraph(Str("G"), _whole())) == """\
digraph G {
    subgraph cluster_0 {
        node [style=filled
             ,color=white];
        a0 -> a1;
        graph [label="process #1"];
    }
    start [shape=Mdiamond];
    start -> a0;
    a1 -> b;
    a1 -> c;
    subgraph {
        d;
    }
}"""  #387 (line in Coconut source)
    assert (  #388 (line in Coconut source)
        printDotGraph(Monadic.graph_(Monadic.edge(1, 2, [])))  #389 (line in Coconut source)
        == "graph {\n    1 -- 2;\n}")  #390 (line in Coconut source)


# Types.Graph:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_monadic)  #371 (line in Coconut source)


def test_edge_order() -> None:  #397 (line in Coconut source)
    first: T.Any = Graph.Cntxt(1, predecessors=[(0, []),])  #398 (line in Coconut source)
    composed = first & (Graph.Cntxt(0) & Graph.emptyGraph)  #399 (line in Coconut source)
    made = Graph.mkGraph([DotNode(0), DotNode(1)], [DotEdge(0, 1),])  #400 (line in Coconut source)
    added = Graph.addEdge(0, 1, [], Graph.mkGraph([DotNode(0), DotNode(1)], []))  #401 (line in Coconut source)
    assert (  #402 (line in Coconut source)
        [edgeInformation(False, g) for g in (composed, made, added)]  #403 (line in Coconut source)
        == [[DotEdge(0, 1, []),],] * 3)  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_edge_order)  #397 (line in Coconut source)


def test_taking_apart() -> None:  #408 (line in Coconut source)
    def right(graph: T.Any) -> bool:  #409 (line in Coconut source)
        return Graph.composeList(Graph.decomposeList(graph)).values == graph.values and all(  #410 (line in Coconut source)
            ((context & rest) == graph  #411 (line in Coconut source)
            for n in graph.values  #412 (line in Coconut source)
            for context, rest in [fromJust(Graph.decompose(n, graph)),]))  #413 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(right, None, lambda: {"T": lambda: T, "bool": lambda: bool})  #409 (line in Coconut source)


    assert _holds(  #416 (line in Coconut source)
        _fgl.__fmap__(lambda g: Graph.fromDotRepr(graphToDot(nonClusteredParams, g))), right)  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_taking_apart)  #408 (line in Coconut source)


def test_changing_graphs() -> None:  #421 (line in Coconut source)
    one, two = Num(V.Int(1)), Num(V.Int(2))  #422 (line in Coconut source)
    graph = (  #423 (line in Coconut source)
        (Graph.setClusterAttributes)(two, [GraphAttrs([textLabel("outer"),]),],  #430 (line in Coconut source)
        (Graph.setClusterParent)(one, Just(two),  #429 (line in Coconut source)
        (Graph.addEdge)("a", "a", [],  #428 (line in Coconut source)
        (Graph.addEdge)("a", "b", [],  #427 (line in Coconut source)
        (Graph.addNode)("b", Nothing(), [],  #426 (line in Coconut source)
        (Graph.addNode)("a", Just(one), [shape(Circle()),],  #425 (line in Coconut source)
        Graph.emptyGraph)))))))  #424 (line in Coconut source)
    assert Graph.parentOf(graph, one) == Just(two)  #432 (line in Coconut source)
    assert Graph.foundInCluster(graph, "a") == Just(one)  #433 (line in Coconut source)
    assert Graph.attributesOf(graph, "a") == [A.Shape(Circle()),]  #434 (line in Coconut source)
    assert Graph.successorsOf(graph, "a") == [  #435 (line in Coconut source)
        DotEdge("a", "a", []),  #436 (line in Coconut source)
        DotEdge("a", "b", [])]  #437 (line in Coconut source)
    assert Graph.predecessorsOf(graph, "b") == [DotEdge("a", "b", []),]  #439 (line in Coconut source)
    assert Graph.predecessorsOf(graph, "a") == []  #440 (line in Coconut source)
    assert nodeInformation(False, graph)["a"][0] == (Just(two), Just(one))  #441 (line in Coconut source)
    assert Graph.clusterAttributes(graph, two) == [GraphAttrs([textLabel("outer"),]),]  #442 (line in Coconut source)
    without = Graph.deleteCluster(one, graph)  #443 (line in Coconut source)
    assert Graph.foundInCluster(without, "a") == Just(two)  #444 (line in Coconut source)
    assert (  #445 (line in Coconut source)
        Graph.hasClusters(Graph.removeEmptyClusters(Graph.deleteNode("a", without)))  #446 (line in Coconut source)
        is False)  #447 (line in Coconut source)
    assert graphEdges(Graph.deleteEdge("a", "b", [], graph)) == [DotEdge("a", "a", []),]  #449 (line in Coconut source)
    assert graphEdges(Graph.deleteAllEdges("a", "a", graph)) == [DotEdge("a", "b", []),]  #450 (line in Coconut source)
    assert graphEdges(Graph.deleteNode("b", graph)) == [DotEdge("a", "a", []),]  #451 (line in Coconut source)
    assert raised(_coconut_implicit_lambda(lambda _=None: Graph.addCluster(one, Nothing(), [], graph))) is not None  #452 (line in Coconut source)
    assert Graph.isEmptyGraph(Graph.emptyGraph)  #453 (line in Coconut source)
    _coconut_type_expr_11 = lambda: not TYPE_CHECKING and Graph.DotGraph[str]  #454 (line in Coconut source)
    assert read(show(graph), _coconut.Annotated['Graph.DotGraph[str]', _coconut_type_expr_11]) == graph  #454 (line in Coconut source)


# Data.GraphViz:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_changing_graphs)  #421 (line in Coconut source)


_colors = mkGraph(  #460 (line in Coconut source)
    [(1, "red"), (2, "green"), (3, "blue"), (4, "black")],  #461 (line in Coconut source)
    [(1, 2, "x"), (1, 2, "y"), (3, 4, "z")])  #462 (line in Coconut source)


def test_params() -> None:  #466 (line in Coconut source)
    params = quickParams._replace(  #467 (line in Coconut source)
        clusterBy=lambda node: (  #468 (line in Coconut source)
            C("odd", C("more", N(node)) if node[0] > 2 else N(node))  #469 (line in Coconut source)
            if node[0] % 2  #470 (line in Coconut source)
            else N(node)),  #471 (line in Coconut source)
        clusterID=Str,  #473 (line in Coconut source)
        isDotCluster=(_coconut_complex_partial(_coconut.operator.ne, {1: "more"}, 2, ())),  #474 (line in Coconut source)
        fmtCluster=lambda name: [GraphAttrs([toLabel(name),]),],  #475 (line in Coconut source)
        fmtEdge=lambda _: [])  #476 (line in Coconut source)
    assert printDotGraph(graphToDot(params, _colors)) == """\
digraph {
    subgraph cluster_odd {
        graph [label=odd];
        subgraph more {
            graph [label=more];
            3 [label=blue];
        }
        1 [label=red];
    }
    2 [label=green];
    4 [label=black];
    1 -> 2;
    1 -> 2;
    3 -> 4;
}"""  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_params)  #466 (line in Coconut source)


def test_dot_to_graph() -> None:  #496 (line in Coconut source)
    _coconut_type_expr_12 = lambda: not TYPE_CHECKING and Canonical.DotGraph[int]  #497 (line in Coconut source)
    dot = parseDotGraph(_coconut.Annotated['Canonical.DotGraph[int]', _coconut_type_expr_12], "graph { 1 [label=x]; 1 -- 2 }")  #497 (line in Coconut source)
    graph = dotToGraph(dot)  #498 (line in Coconut source)
    assert labNodes(graph) == [(1, [textLabel("x"),]), (2, [])]  #499 (line in Coconut source)
    assert sorted(edges(graph)) == [(1, 2), (2, 1)]  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dot_to_graph)  #496 (line in Coconut source)


def test_files(tmp_path: T.Any) -> None:  #503 (line in Coconut source)
    path = str(tmp_path / "graph.gv")  #504 (line in Coconut source)
    dot = graphToDot(quickParams, _colors)  #505 (line in Coconut source)
    unIO(writeDotFile(path, dot))  #506 (line in Coconut source)
    _coconut_type_expr_13 = lambda: not TYPE_CHECKING and Canonical.DotGraph[int]  #507 (line in Coconut source)
    assert unIO(readDotFile(_coconut.Annotated['Canonical.DotGraph[int]', _coconut_type_expr_13], path)) == dot  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_files)  #503 (line in Coconut source)


_needs_dot = pytest.mark.skipif(  #510 (line in Coconut source)
    shutil.which("dot") is None, reason="Graphviz isn't installed")  #511 (line in Coconut source)


@_needs_dot  #515 (line in Coconut source)
def test_drawing(tmp_path: T.Any) -> None:  #516 (line in Coconut source)
    path = str(tmp_path / "graph")  #517 (line in Coconut source)
    dot = graphToDot(quickParams, _colors)  #518 (line in Coconut source)
    assert unIO(isGraphvizInstalled)  #519 (line in Coconut source)
    assert unIO(addExtension(_coconut_partial(runGraphviz, dot), Svg(), path)) == f"{path}.svg"  #520 (line in Coconut source)
    assert ">green</text>" in (tmp_path / "graph.svg").read_text()  #521 (line in Coconut source)
    assert (  #522 (line in Coconut source)
        unIO(addExtension(_coconut_partial(runGraphvizCommand, Circo(), dot), Png(), path))  #523 (line in Coconut source)
        == f"{path}.png")  #524 (line in Coconut source)
    assert (tmp_path / "graph.png").read_bytes().startswith(b"\x89PNG")  #526 (line in Coconut source)
    err = raised(_coconut_implicit_lambda(lambda _=None: unIO(runGraphviz(dot, XDot(Just(Version([99,], []))), path))))  #527 (line in Coconut source)
    assert (isinstance)(err, GVProgramExc)  #528 (line in Coconut source)
    assert "xdot99" in str(err)  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_drawing)  #515 (line in Coconut source)


@_needs_dot  #532 (line in Coconut source)
def test_layout() -> None:  #533 (line in Coconut source)
    laid_out = dotizeGraph(defaultParams, _colors)  #534 (line in Coconut source)
    assert emap(_coconut.operator.itemgetter((1)), nmap(_coconut.operator.itemgetter((1)), laid_out)) == _colors  #535 (line in Coconut source)
    assert all(  #536 (line in Coconut source)
        (any(((isinstance)(a, A.Pos) for a in attributes))  #537 (line in Coconut source)
        for _, (attributes, _) in labNodes(laid_out)))  #538 (line in Coconut source)
    routes = [  #540 (line in Coconut source)
        attributes for start, _, (attributes, _) in labEdges(laid_out) if start == 1]  #541 (line in Coconut source)
    assert len(routes) == 2  #543 (line in Coconut source)
    assert routes[0] != routes[1], TYPE_CHECKING or _coconut_assert_msg('routes[0] != routes[1]', 'routes[0]', routes[0], 'routes[1]', routes[1])  #544 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_layout)  #532 (line in Coconut source)


@_needs_dot  #547 (line in Coconut source)
def test_graphviz_reads_every_kind_of_label(tmp_path: T.Any) -> None:  #548 (line in Coconut source)
    dot = Canonical.DotGraph(  #549 (line in Coconut source)
        False,  #550 (line in Coconut source)
        True,  #551 (line in Coconut source)
        Nothing(),  #552 (line in Coconut source)
        Canonical.DotStmts([], [], [  #553 (line in Coconut source)
                DotNode(1, [textLabel('quotes " and \\ and é'),]),  #557 (line in Coconut source)
                DotNode(2, [toLabel([HTML.Str("a < b & c"), HTML.Newline([])]),]),  #558 (line in Coconut source)
                DotNode(  #559 (line in Coconut source)
                    3, [  #560 (line in Coconut source)
                        shape(Record()),  #562 (line in Coconut source)
                        toLabel(  #563 (line in Coconut source)
                            [V.FlipFields([V.FieldLabel("a|b"), V.PortName(PN("p"))]),])])], []))  #564 (line in Coconut source)
    path = str(tmp_path / "labels.svg")  #572 (line in Coconut source)
    unIO(runGraphviz(dot, Svg(), path))  #573 (line in Coconut source)
    svg = (tmp_path / "labels.svg").read_text()  #574 (line in Coconut source)
    assert all((s in svg for s in ("quotes", "é", "a &lt; b &amp; c", ">a|b<")))  #575 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_graphviz_reads_every_kind_of_label)  #547 (line in Coconut source)


def test_missing_program() -> None:  #578 (line in Coconut source)
    err = raised(_coconut_implicit_lambda(lambda _=None:  #579 (line in Coconut source)
        unIO(runCommand("no-such-program", ["-x",], hGetStrict, Graph.emptyGraph))))  #580 (line in Coconut source)
    assert (isinstance)(err, GVProgramExc)  #582 (line in Coconut source)
    assert "Unable to call the command no-such-program" in str(err)  #583 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_missing_program)  #578 (line in Coconut source)


def test_quitting_without_graphviz(  #586 (line in Coconut source)
    monkeypatch: pytest.MonkeyPatch,  #587 (line in Coconut source)
    capsys: pytest.CaptureFixture[str]  #588 (line in Coconut source)
    ) -> None:  #589 (line in Coconut source)
    monkeypatch.setenv("PATH", "")  #590 (line in Coconut source)
    ended = raised(lambda: unIO(quitWithoutGraphviz("Graphviz is needed")))  #591 (line in Coconut source)
    assert (isinstance)(ended, SystemExit) and ended.code == 1  #592 (line in Coconut source)
    assert "Graphviz is needed" in capsys.readouterr().err  #593 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_quitting_without_graphviz)  #586 (line in Coconut source)


@_needs_dot  #596 (line in Coconut source)
def test_going_on_with_graphviz() -> None:  #597 (line in Coconut source)
    assert unIO(quitWithoutGraphviz("Graphviz is needed")) == ()  #598 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_going_on_with_graphviz)  #596 (line in Coconut source)
