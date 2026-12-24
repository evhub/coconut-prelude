#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9422dfcd

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/tests/test_fgl.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests of Data.Graph.Inductive (the fgl package).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



import random  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)
from itertools import combinations  #7 (line in Coconut source)

from prelude import Just  #9 (line in Coconut source)
from prelude import maybe  #9 (line in Coconut source)
from prelude import fmap  #9 (line in Coconut source)
from prelude import nothing  #9 (line in Coconut source)
from prelude import read  #9 (line in Coconut source)
from prelude import show  #9 (line in Coconut source)
from prelude import do  #9 (line in Coconut source)
from prelude import pure  #9 (line in Coconut source)
from prelude.Data.Bifunctor import bimap  #10 (line in Coconut source)
from prelude.Data.Graph.Inductive.Basic import efilter  #11 (line in Coconut source)
from prelude.Data.Graph.Inductive.Basic import elfilter  #11 (line in Coconut source)
from prelude.Data.Graph.Inductive.Basic import gfold  #11 (line in Coconut source)
from prelude.Data.Graph.Inductive.Basic import grev  #11 (line in Coconut source)
from prelude.Data.Graph.Inductive.Basic import gsel  #11 (line in Coconut source)
from prelude.Data.Graph.Inductive.Basic import hasLoop  #11 (line in Coconut source)
from prelude.Data.Graph.Inductive.Basic import isSimple  #11 (line in Coconut source)
from prelude.Data.Graph.Inductive.Basic import undir  #11 (line in Coconut source)
from prelude.Data.Graph.Inductive.Basic import unlab  #11 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import a  #12 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import ab  #12 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import clr486  #12 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import clr489  #12 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import clr508  #12 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import clr528  #12 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import clr595  #12 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import cyc3  #12 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import d3  #12 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import dag4  #12 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import e3  #12 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import g3  #12 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import g3b  #12 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import kin248  #12 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import loop  #12 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import star  #12 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import ucycle  #12 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import vor  #12 (line in Coconut source)
from prelude.Data.Graph.Inductive.Internal.Heap import heapsort  #15 (line in Coconut source)
from prelude.Data.Tree import Node as TreeNode  #16 (line in Coconut source)
from prelude.tests.helpers import raised  #17 (line in Coconut source)
import prelude.Data.Graph.Inductive as G  #18 (line in Coconut source)
import prelude.Data.Graph.Inductive.NodeMap as NM  #19 (line in Coconut source)


def _random_graph(seed: int) -> (_coconut.typing.Tuple[T.List[int], T.List[(_coconut.typing.Tuple[int, int, int])]]):  #22 (line in Coconut source)
    rng = random.Random(seed)  #23 (line in Coconut source)
    vs = rng.sample(range(-20, 20), rng.randrange(1, 9))  #24 (line in Coconut source)
    es = [(rng.choice(vs), rng.choice(vs), rng.randrange(1, 10)) for _ in range(rng.randrange(0, 16))]  #25 (line in Coconut source)
    return (sorted(vs), es)  #26 (line in Coconut source)


#: (nodes, edges, graph) for a lot of small random graphs
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_random_graph)  #22 (line in Coconut source)


_graphs: T.List[(_coconut.typing.Tuple[T.List[int], T.List[(_coconut.typing.Tuple[int, int, int])], G.Gr[str, int]])] = [  #30 (line in Coconut source)
    (vs, es, G.mkGraph([(v, str(v)) for v in vs], es)) for vs, es in map(_random_graph, range(150))]  #31 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #30 (line in Coconut source)


def _both_ways(es: T.List[(_coconut.typing.Tuple[int, int, int])]) -> T.List[(_coconut.typing.Tuple[int, int, int])]:  #35 (line in Coconut source)
    return [e for v, w, l in es if v != w for e in ((v, w, l), (w, v, l))]  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both_ways)  #35 (line in Coconut source)


def _leads_to(vs: T.List[int], es: T.List[(_coconut.typing.Tuple[int, int, int])]) -> T.Dict[(_coconut.typing.Tuple[int, int]), float]:  #39 (line in Coconut source)
    """The lengths of the shortest paths between all nodes, by Floyd and Warshall."""  #40 (line in Coconut source)

    def relax(d: T.Dict[(_coconut.typing.Tuple[int, int]), float], u: int) -> T.Dict[(_coconut.typing.Tuple[int, int]), float]:  #42 (line in Coconut source)
        return {(v, w): min(d[v, w], d[v, u] + d[u, w]) for v in vs for w in vs}  #43 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(relax, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "int": lambda: int, "float": lambda: float})  #42 (line in Coconut source)


    return reduce(relax, vs, {  #45 (line in Coconut source)
        (v, w): 0 if v == w else min((l for x, y, l in es if (x, y) == (v, w)), default=float("inf"))  #46 (line in Coconut source)
        for v in vs  #47 (line in Coconut source)
        for w in vs})  #48 (line in Coconut source)


# The graphs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_leads_to)  #39 (line in Coconut source)


def test_taking_apart_and_putting_together() -> None:  #55 (line in Coconut source)
    assert [G.nodes(g) for _, _, g in _graphs] == [vs for vs, _, _ in _graphs]  #56 (line in Coconut source)
    assert [sorted(G.labEdges(g)) for _, _, g in _graphs] == [sorted(es) for _, es, _ in _graphs]  #57 (line in Coconut source)

    def check(g: G.Gr[str, int], v: int) -> bool:  #59 (line in Coconut source)
        _coconut_case_match_to_0 = G.match(v, g)  #60 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #61 (line in Coconut source)
        if TYPE_CHECKING:  #61 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_sentinel  #61 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #61 (line in Coconut source)
            c = _coconut_sentinel  #61 (line in Coconut source)
            rest = _coconut_sentinel  #61 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #61 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #61 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #61 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_0, Just):  #61 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #61 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #61 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_1[0]  #61 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #61 (line in Coconut source)
        if _coconut_case_match_check_0:  #61 (line in Coconut source)
            c = _coconut_match_set_name_c  #61 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #61 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #61 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(c), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #61 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #61 (line in Coconut source)
            back: G.Gr[str, int] = c & rest  #62 (line in Coconut source)
            return (  #63 (line in Coconut source)
                v not in rest and len(rest) == len(g) - 1 and G.node_(c) == v  #64 (line in Coconut source)
                and all((v not in e[:2] for e in G.labEdges(rest)))  #65 (line in Coconut source)
                and back == g and back.tree == g.tree and G.labEdges(back) == G.labEdges(g)  #66 (line in Coconut source)
                and sorted(G.out_(c)) == sorted((e for e in G.labEdges(g) if e[0] == v))  #67 (line in Coconut source)
                and sorted(G.inn_(c)) == sorted((e for e in G.labEdges(g) if e[1] == v)))  #68 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #70 (line in Coconut source)
            return False  #71 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"G": lambda: G, "str": lambda: str, "int": lambda: int, "bool": lambda: bool})  #59 (line in Coconut source)


    assert all((check(g, v) for vs, _, g in _graphs for v in vs))  #73 (line in Coconut source)
    assert G.match(100, dag4) == (nothing, dag4)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_taking_apart_and_putting_together)  #55 (line in Coconut source)


def test_construction() -> None:  #77 (line in Coconut source)
    one_by_one = [G.insEdges(es, G.insNodes([(v, str(v)) for v in vs], G.empty)) for vs, es, _ in _graphs]  #78 (line in Coconut source)
    assert one_by_one == [g for _, _, g in _graphs]  #79 (line in Coconut source)
    assert [G.labEdges(g) for g in one_by_one] == [G.labEdges(g) for _, _, g in _graphs]  #80 (line in Coconut source)
    assert G.isEmpty(G.empty) and not G.isEmpty(a)  #81 (line in Coconut source)
    assert cyc3 == G.mkGraph([(1, "a"), (2, "b"), (3, "c")], [(3, 1, "ca"), (1, 2, "ab"), (2, 3, "bc")])  #82 (line in Coconut source)
    assert g3 == g3b, _coconut_assert_msg('g3 == g3b', 'g3', g3, 'g3b', g3b)  #83 (line in Coconut source)
    assert G.newNodes(2, dag4) == [5, 6] and G.newNodes(2, G.empty) == [0, 1]  #84 (line in Coconut source)
    assert (G.order(dag4), G.size(dag4), G.nodeRange(dag4)) == (4, 5, (1, 4))  #85 (line in Coconut source)
    assert "no node 7" in str(raised(lambda: G.insEdge((1, 7, ()), dag4)))  #86 (line in Coconut source)
    assert "no node 7" in str(raised(lambda: G.mkGraph([(1, "a"),], [(1, 7, ()),])))  #87 (line in Coconut source)
    assert "already" in str(raised(lambda: G.insert(([], 1, 1, []), dag4)))  #88 (line in Coconut source)
# changing a label keeps the edges
    assert G.labEdges(G.insNode((1, 10), dag4)) == G.labEdges(dag4)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_construction)  #77 (line in Coconut source)


def test_deleting() -> None:  #93 (line in Coconut source)
    g = G.insEdge((1, 2, "b"), e3)  #94 (line in Coconut source)
    assert G.labEdges(g) == [(1, 2, "b"), (1, 2, "a"), (1, 2, "b"), (1, 2, "a")]  #95 (line in Coconut source)
    assert G.labEdges(G.delLEdge((1, 2, "a"), g)) == [(1, 2, "b"), (1, 2, "b"), (1, 2, "a")]  #96 (line in Coconut source)
    assert G.labEdges(G.delAllLEdge((1, 2, "a"), g)) == [(1, 2, "b"), (1, 2, "b")]  #97 (line in Coconut source)
    assert G.labEdges(G.delEdge((1, 2), g)) == [] == G.inn(G.delEdge((1, 2), g), 2)  #98 (line in Coconut source)
    assert G.delEdge((2, 1), g) == g == G.delLEdge((1, 2, "c"), g)  #99 (line in Coconut source)
    assert G.delNodes([1, 9], dag4) == G.mkGraph([(2, 2), (3, 3), (4, 4)], [(2, 3, ()), (2, 4, ()), (4, 3, ())])  #100 (line in Coconut source)
    assert G.subgraph([2, 3, 4], dag4) == G.delNode(1, dag4) == G.labfilter((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), dag4)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deleting)  #93 (line in Coconut source)


def test_inspecting() -> None:  #104 (line in Coconut source)
    assert (G.suc(clr528, 4), G.pre(clr528, 4)) == ([2, 3, 5], [1, 2])  #105 (line in Coconut source)
    assert G.lsuc(clr528, 4) == [(2, 3), (3, 9), (5, 2)] and G.lpre(clr528, 4) == [(1, 5), (2, 2)]  #106 (line in Coconut source)
    assert G.out(clr528, 1) == [(1, 2, 10), (1, 4, 5)] and G.inn(clr528, 1) == [(5, 1, 7),]  #107 (line in Coconut source)
    assert (G.outdeg(clr528, 4), G.indeg(clr528, 4), G.deg(clr528, 4)) == (3, 2, 5)  #108 (line in Coconut source)
    assert G.neighbors(clr528, 1) == [5, 2, 4] and G.suc(loop, 1) == [1,] == G.pre(loop, 1)  #109 (line in Coconut source)
    assert (G.lab(clr528, 2), G.lab(clr528, 9)) == (Just("u"), nothing)  #110 (line in Coconut source)
    assert (T.cast(T.Any, clr528)[2], 2 in clr528, len(clr528), list(clr528)) == ("u", True, 5, [1, 2, 3, 4, 5])  #111 (line in Coconut source)
    assert G.hasEdge(ab, (2, 1)) and not G.hasEdge(dag4, (2, 1)) and G.hasLEdge(d3, (1, 3, 4))  #112 (line in Coconut source)
    assert G.hasNeighbor(dag4, 2, 1) and G.hasNeighborAdj(d3, 3, (4, 1))  #113 (line in Coconut source)
    assert "Node: 9" in str(raised(lambda: G.context(dag4, 9)))  #114 (line in Coconut source)
    assert G.prettify(d3) == "1:1->[(1,2),(4,3)]\n2:2->[(2,3)]\n3:3->[]\n"  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_inspecting)  #104 (line in Coconut source)


def test_instances() -> None:  #118 (line in Coconut source)
    assert show(Just(ab)) == 'Just (mkGraph [(1,"a"),(2,"b")] [(1,2,()),(2,1,())])'  #119 (line in Coconut source)
    assert read(show(Just(clr528))) == Just(clr528) and read(show(clr528), G.Gr) == clr528  #120 (line in Coconut source)
    assert G.labEdges(fmap((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), d3)) == [(1, 2, 2), (1, 3, 8), (2, 3, 4)] and G.emap((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), d3) == fmap((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), d3)  #121 (line in Coconut source)
    assert bimap(str, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), d3) == G.nemap(str, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), d3) == G.nmap(str, G.emap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), d3))  #122 (line in Coconut source)
    assert G.gmap(ident, clr508) == clr508 and hash(g3) == hash(g3b)  #123 (line in Coconut source)
# in any order of the edges between two nodes, but as many times
    assert e3 == G.mkGraph(G.labNodes(e3), G.labEdges(e3)) != G.delLEdge((1, 2, "a"), e3)  #125 (line in Coconut source)
    assert G.OrdGr(ab) > G.OrdGr(a) and G.OrdGr(ab) <= G.OrdGr(ab)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_instances)  #118 (line in Coconut source)


def test_basic() -> None:  #129 (line in Coconut source)
    assert [grev(g) for _, _, g in _graphs] == [  #130 (line in Coconut source)
        G.mkGraph(G.labNodes(g), [(w, v, l) for v, w, l in es]) for _, es, g in _graphs]  #131 (line in Coconut source)
    assert G.edges(undir(dag4)) == sorted([*G.edges(dag4), *((w, v) for v, w in G.edges(dag4))])  #133 (line in Coconut source)
    assert undir(undir(clr508)) == undir(clr508)  #134 (line in Coconut source)
    assert unlab(d3) == G.mkUGraph([1, 2, 3], [(1, 2), (1, 3), (2, 3)])  #135 (line in Coconut source)
    assert G.labEdges(elfilter((_coconut_complex_partial(_coconut.operator.gt, {1: 3}, 2, ())), d3)) == [(1, 3, 4),] == G.labEdges(efilter(lambda e: e[1] - e[0] == 2, d3))  #136 (line in Coconut source)
    assert [G.node_(c) for c in gsel(lambda c: G.outdeg_(c) == 0, ucycle(4))] == [4,]  #137 (line in Coconut source)
    assert hasLoop(loop) and hasLoop(kin248) and isSimple(ab)  #138 (line in Coconut source)
    assert G.ufold(lambda c, n: n + G.outdeg_(c) + G.indeg_(c), 0, dag4) == 5  #139 (line in Coconut source)
    assert G.gfiltermap(lambda c: Just(c) if G.node_(c) != 2 else nothing, dag4) == G.delNode(2, dag4)  #140 (line in Coconut source)
# the number of nodes on the longest path down from the first one
    height = gfold(G.suc_, lambda _, n: n + 1, (lambda x, n: maybe(n, _coconut_partial(max, n), x), 0), [1,], ucycle(6))  #142 (line in Coconut source)
    assert height == 6, _coconut_assert_msg('height == 6', 'height', height)  #143 (line in Coconut source)


# The queries:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_basic)  #129 (line in Coconut source)


def test_depth_first() -> None:  #149 (line in Coconut source)
# (from Introduction to Algorithms, where the components are abe, cd, fg, and h)
    assert sorted(map(sorted, G.scc(clr489))) == [[1, 2, 5], [3, 4], [6, 7], [8,]]  #151 (line in Coconut source)
    assert (len)((G.edges)(G.condensation(clr489))) == 5  #152 (line in Coconut source)
    assert G.dff([1,], dag4) == [TreeNode(1, [TreeNode(2, [TreeNode(3), TreeNode(4)]),]),]  #153 (line in Coconut source)
    order = G.topsort(clr486)  #154 (line in Coconut source)
    assert all((order.index(v) < order.index(w) for v, w in G.edges(clr486)))  #155 (line in Coconut source)
    assert G.topsort_(clr486) == [clr for v in order for clr in G.lab(clr486, v)]  #156 (line in Coconut source)
    assert (G.dfs([1,], dag4), G.rdfs([3,], dag4), G.udfs([3,], dag4)) == ([1, 2, 3, 4], [3, 2, 1, 4], [3, 2, 1, 4])  #157 (line in Coconut source)
    assert G.components(G.mkUGraph([1, 2, 3, 4], [(1, 2), (4, 3)])) == [[1, 2], [3, 4]]  #158 (line in Coconut source)
    assert G.isConnected(dag4) and G.noComponents(G.empty) == 0  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_depth_first)  #149 (line in Coconut source)


def test_against_all_paths() -> None:  #162 (line in Coconut source)
    lengths = [_leads_to(vs, es) for vs, es, _ in _graphs]  #163 (line in Coconut source)
    reached = [{(v, w) for v in vs for w in vs if ls[v, w] < float("inf")} for (vs, _, _), ls in zip(_graphs, lengths)]  #164 (line in Coconut source)
    assert [{(v, w) for v in vs for w in G.reachable(v, g)} for vs, _, g in _graphs] == reached  #165 (line in Coconut source)
    assert [{(v, w) for v in vs for w in G.bfs(v, g)} for vs, _, g in _graphs] == reached  #166 (line in Coconut source)
    assert [set(G.edges(G.trc(g))) for _, _, g in _graphs] == reached  #167 (line in Coconut source)
    assert [set(G.edges(G.tc(g))) for _, _, g in _graphs] == [  #168 (line in Coconut source)
        {(v, w) for v, w in r if v != w or any((x == v and (y, v) in r for x, y, _ in es))}  #169 (line in Coconut source)
        for (_, es, _), r in zip(_graphs, reached)]  #170 (line in Coconut source)
    assert [{tuple(sorted(vs)) for vs in G.scc(g)} for _, _, g in _graphs] == [  #172 (line in Coconut source)
        {tuple((w for w in vs if (v, w) in r and (w, v) in r)) for v in vs} for (vs, _, _), r in zip(_graphs, reached)]  #173 (line in Coconut source)
    assert [{(v, w): G.spLength(v, w, g) for v in vs for w in vs} for vs, _, g in _graphs] == [  #175 (line in Coconut source)
        {vw: Just(l) if l < float("inf") else nothing for vw, l in ls.items()} for ls in lengths]  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_against_all_paths)  #162 (line in Coconut source)


def _path_length(g: G.Gr[str, int], path: T.List[int]) -> int:  #180 (line in Coconut source)
    return sum((min((l for x, l in G.lsuc(g, v) if x == w)) for v, w in zip(path, path[1:])))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path_length)  #180 (line in Coconut source)


def test_shortest_paths() -> None:  #184 (line in Coconut source)
# (from Introduction to Algorithms)
    assert [(p.unLPath[0]) for p in G.spTree(1, clr528)] == [(1, 0), (4, 5), (5, 7), (2, 8), (3, 9)]  #186 (line in Coconut source)
    assert G.sp(1, 3, clr528) == Just([1, 4, 2, 3]) and G.sp(1, 2, a) == nothing  #187 (line in Coconut source)
    paths = [(g, G.sp(v, w, g), G.spLength(v, w, g)) for vs, _, g in _graphs for v in vs for w in vs]  #188 (line in Coconut source)
    assert all((fmap(_coconut_partial(_path_length, g), p) == l for g, p, l in paths))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_shortest_paths)  #184 (line in Coconut source)


def test_breadth_first() -> None:  #192 (line in Coconut source)
    assert G.level(1, clr489) == [(1, 0), (2, 1), (3, 2), (5, 2), (6, 2), (4, 3), (7, 3), (8, 4)]  #193 (line in Coconut source)
    assert G.bfe(1, dag4) == [(1, 1), (1, 2), (1, 4), (2, 3)]  #194 (line in Coconut source)
    assert G.bft(1, dag4) == [[1,], [2, 1], [4, 1], [3, 2, 1]]  #195 (line in Coconut source)
    assert (G.esp(1, 8, clr489), G.esp(8, 1, clr489)) == ([1, 2, 3, 4, 8], [])  #196 (line in Coconut source)
    assert G.lesp(1, 3, d3).unLPath[1:] == [(3, 4),]  #197 (line in Coconut source)
    assert G.leveln([(3, 0), (6, 0)], clr489) == [(3, 0), (6, 0), (4, 1), (7, 1), (8, 2)]  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_breadth_first)  #192 (line in Coconut source)


def test_spanning_tree() -> None:  #201 (line in Coconut source)
# (from Introduction to Algorithms, where its total is 37)
    tree = G.msTree(undir(clr508))  #203 (line in Coconut source)
    assert sum((p.unLPath[0][1] for p in tree)) == 37 and len(tree) == 9  #204 (line in Coconut source)
    path = G.msPath(tree, 5, 9)  #205 (line in Coconut source)
    assert (path[0], path[-1], len(path)) == (5, 9, 4)  #206 (line in Coconut source)
    assert G.msPath(tree, 5, 5) == [5,]  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_spanning_tree)  #201 (line in Coconut source)


def test_voronoi() -> None:  #210 (line in Coconut source)
    v = G.gvdIn([4, 5], vor)  #211 (line in Coconut source)
    assert (sorted(G.voronoiSet(4, v)), sorted(G.voronoiSet(5, v))) == ([1, 2, 4], [5, 6])  #212 (line in Coconut source)
    assert (G.nearestNode(1, v), G.nearestDist(1, v), G.nearestPath(6, v)) == (Just(4), Just(3), Just([6, 5]))  #213 (line in Coconut source)
    assert G.nearestNode(3, v) == nothing  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_voronoi)  #210 (line in Coconut source)


def test_independent_sets() -> None:  #217 (line in Coconut source)
    def is_independent(vs: _coconut.typing.Iterable[int], es: T.List[(_coconut.typing.Tuple[int, int, int])]) -> bool:  #218 (line in Coconut source)
        kept = set(vs)  #219 (line in Coconut source)
        return not any((v != w and v in kept and w in kept for v, w, _ in es))  #220 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_independent, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "T": lambda: T, "bool": lambda: bool})  #218 (line in Coconut source)


    largest = [  #222 (line in Coconut source)
        max((n for n in range(len(vs) + 1) if any((is_independent(ws, es) for ws in combinations(vs, n)))))  #223 (line in Coconut source)
        for vs, es, _ in _graphs]  #224 (line in Coconut source)
    found = [G.indepSize(g) for _, _, g in _graphs]  #226 (line in Coconut source)
    assert [n for _, n in found] == [len(vs) for vs, _ in found] == largest  #227 (line in Coconut source)
    assert all((is_independent(vs, es) for (vs, _), (_, es, _) in zip(found, _graphs)))  #228 (line in Coconut source)
    assert len(G.indep(star(8))) == 7  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_independent_sets)  #217 (line in Coconut source)


def test_articulation_points() -> None:  #232 (line in Coconut source)
    connected = [  #233 (line in Coconut source)
        (vs, g) for vs, es, h in _graphs if G.isConnected(h) for g in (G.mkGraph(G.labNodes(h), _both_ways(es)),)]  #234 (line in Coconut source)
    assert len(connected) > 20  #236 (line in Coconut source)
    assert [sorted(G.ap(g)) for _, g in connected] == [  #237 (line in Coconut source)
        [v for v in vs if G.noComponents(G.delNode(v, g)) > 1] for vs, g in connected]  #238 (line in Coconut source)
    parts = [G.bcc(g) for _, g in connected]  #240 (line in Coconut source)
    assert all((G.isConnected(p) and not G.ap(p) for ps in parts for p in ps))  #241 (line in Coconut source)
# every edge is in one of them
    assert [sorted((e for p in ps for e in G.labEdges(p))) for ps in parts] == [  #243 (line in Coconut source)
        sorted(G.labEdges(g)) for _, g in connected]  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_articulation_points)  #232 (line in Coconut source)


def test_dominators() -> None:  #248 (line in Coconut source)
    def dominators(g: G.Gr[str, int], root: int) -> T.Dict[int, T.Set[int]]:  #249 (line in Coconut source)
        there = G.reachable(root, g)  #250 (line in Coconut source)
        return {v: {u for u in there if u == v or v == root == u or v not in _without(g, root, u)} for v in there}  #251 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(dominators, None, lambda: {"G": lambda: G, "str": lambda: str, "int": lambda: int, "T": lambda: T})  #249 (line in Coconut source)


    @_coconut_tco  #253 (line in Coconut source)
    def _without(g: G.Gr[str, int], root: int, u: int) -> T.List[int]:  #253 (line in Coconut source)
        if u == root:  #254 (line in Coconut source)
            return []  #254 (line in Coconut source)
        return _coconut_tail_call_of(G.reachable)(root, G.delNode(u, g))  #254 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without, None, lambda: {"G": lambda: G, "str": lambda: str, "int": lambda: int, "T": lambda: T})  #253 (line in Coconut source)


    roots = [(g, v) for vs, _, g in _graphs for v in vs]  #257 (line in Coconut source)
    assert [{v: set(ds) for v, ds in G.dom(g, v)} for g, v in roots] == [dominators(g, v) for g, v in roots]  #258 (line in Coconut source)
    assert all(([v, *dict(G.dom(g, r))[d]] == dict(G.dom(g, r))[v] for g, r in roots for v, d in G.iDom(g, r)))  #259 (line in Coconut source)
    assert "root" in str(raised(lambda: G.dom(dag4, 9)))  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dominators)  #248 (line in Coconut source)


def _smallest_cut(vs: T.List[int], es: T.List[(_coconut.typing.Tuple[int, int, int])], s: int, t: int) -> int:  #263 (line in Coconut source)
    others = [v for v in vs if v not in (s, t)]  #264 (line in Coconut source)
    sides = [{s, *ws} for n in range(len(others) + 1) for ws in combinations(others, n)]  #265 (line in Coconut source)
    return min((sum((l for v, w, l in es if v in side and w not in side)) for side in sides))  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_smallest_cut)  #263 (line in Coconut source)


def test_max_flow() -> None:  #269 (line in Coconut source)
    assert G.maxFlow(clr595, 1, 6) == 23  #270 (line in Coconut source)
    flows = G.labEdges(G.maxFlowgraph(clr595, 1, 6))  #271 (line in Coconut source)
    assert all((flow <= capacity for _, _, (flow, capacity) in flows))  #272 (line in Coconut source)
    assert all(  #273 (line in Coconut source)
        (sum((f for _, w, (f, _) in flows if w == v)) == sum((f for u, _, (f, _) in flows if u == v)) for v in (2, 3, 4, 5)))  #274 (line in Coconut source)
    cases = [(vs, es, g, s, t) for vs, es, g in _graphs[:60] for s in vs[:2] for t in vs[-2:] if s != t]  #276 (line in Coconut source)
    cuts = [_smallest_cut(vs, es, s, t) for vs, es, _, s, t in cases]  #277 (line in Coconut source)
    assert [G.maxFlow(g, s, t) for _, _, g, s, t in cases] == cuts  #278 (line in Coconut source)
    networks = [G.nemap(const(()), lambda l: (l, 0), g) for _, _, g, _, _ in cases]  #279 (line in Coconut source)
    assert [G.ekSimple(n, s, t)[1] for n, (_, _, _, s, t) in zip(networks, cases)] == cuts  #280 (line in Coconut source)
    assert G.ekList(G.ekFused(networks[0], *cases[0][3:])[0], *cases[0][3:])[1] == 0  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_max_flow)  #269 (line in Coconut source)


def test_deep_graphs() -> None:  #284 (line in Coconut source)
    n = 5000  #285 (line in Coconut source)
    g = ucycle(n)  #286 (line in Coconut source)
    assert G.dfs([1,], g) == G.bfs(1, g) == list(range(1, n + 1)) == G.topsort(G.delEdge((n, 1), g))  #287 (line in Coconut source)
    assert len(G.scc(g)) == 1 and G.esp(1, n, g) == list(range(1, n + 1))  #288 (line in Coconut source)
    assert G.sp(1, n, G.emap(const(1), g)) == Just(list(range(1, n + 1)))  #289 (line in Coconut source)
    assert G.ap(undir(g)) == []  #290 (line in Coconut source)
    assert len(G.delNodes(range(1, n), star(n))) == 1  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deep_graphs)  #284 (line in Coconut source)


def test_heaps() -> None:  #294 (line in Coconut source)
    xs = [6, 9, 2, 13, 6, 8, 14, 9, 10, 7, 5]  #295 (line in Coconut source)
    assert heapsort(xs) == sorted(xs)  #296 (line in Coconut source)


# Node maps:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_heaps)  #294 (line in Coconut source)


def test_node_maps() -> None:  #302 (line in Coconut source)
    g, m = NM.mkMapGraph(["a", "b", "c", "a"], [("a", "b", 1), ("b", "c", 2)])  #303 (line in Coconut source)
    assert g == G.mkGraph([(0, "a"), (1, "b"), (2, "c")], [(0, 1, 1), (1, 2, 2)])  #304 (line in Coconut source)
    assert (NM.lookupNode("c", m), NM.memberNode("d", m), NM.mkNode_(m, "d")) == (Just(2), False, (3, "d"))  #305 (line in Coconut source)
    assert NM.mkNodes(m, ["d", "a", "d", "e"])[0] == [(3, "d"), (0, "a"), (3, "d"), (4, "e")]  #306 (line in Coconut source)
    h, m2, node = NM.insMapNode(NM.fromGraph(g), "d", g)  #307 (line in Coconut source)
    assert node == (3, "d") and (G.edges)(NM.insMapEdge(m2, ("d", "a", 3), h)) == [(0, 1), (1, 2), (3, 0)]  #308 (line in Coconut source)
    assert (G.nodes)(NM.delMapNode(m, "b", g)) == [0, 2] and (G.edges)(NM.delMapEdge(m, ("a", "b"), g)) == [(1, 2),]  #309 (line in Coconut source)
    assert NM.mkEdge(m, ("a", "z", 1)) == nothing  #310 (line in Coconut source)
    assert "insMapEdge" in str(raised(lambda: NM.insMapEdge(m, ("a", "z", 1), g)))  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_node_maps)  #302 (line in Coconut source)


def test_node_map_monad() -> None:  #314 (line in Coconut source)
    @do  #315 (line in Coconut source)
    async def build() -> T.Any:  #316 (line in Coconut source)
        ns = await NM.insMapNodesM(["a", "b"])  #317 (line in Coconut source)
        await NM.insMapEdgeM(("a", "b", 1))  #318 (line in Coconut source)
        _, c = await NM.insMapNodeM("c")  #319 (line in Coconut source)
        await NM.insMapEdgesM([("b", c, 2), (c, "a", 3)])  #320 (line in Coconut source)
        await NM.delMapEdgeM(("a", "b"))  #321 (line in Coconut source)
        edge = await NM.mkEdgeM(("c", "b", 4))  #322 (line in Coconut source)
        return pure((ns, edge))  #323 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(build, None, lambda: {"T": lambda: T})  #315 (line in Coconut source)


    result, (_, g) = NM.run(G.empty, build())  #325 (line in Coconut source)
    assert result == ([(0, "a"), (1, "b")], Just((2, 1, 4)))  #326 (line in Coconut source)
    assert G.labEdges(g) == [(1, 2, 2), (2, 0, 3)] and NM.run_(G.empty, build()) == g  #327 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_node_map_monad)  #314 (line in Coconut source)
