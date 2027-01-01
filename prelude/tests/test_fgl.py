#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdb2baecc

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



import random  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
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
from prelude.Data.Graph.Inductive.Example import a  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import ab  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import clr486  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import clr489  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import clr508  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import clr528  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import clr595  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import cyc3  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import d3  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import dag4  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import e3  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import g3  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import g3b  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import kin248  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import loop  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import star  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import ucycle  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.Example import vor  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.Internal.Heap import heapsort  #42 (line in Coconut source)
from prelude.Data.Tree import Node as TreeNode  #43 (line in Coconut source)
from prelude.tests.helpers import raised  #44 (line in Coconut source)
import prelude.Data.Graph.Inductive as G  #45 (line in Coconut source)
import prelude.Data.Graph.Inductive.NodeMap as NM  #46 (line in Coconut source)


def _random_graph(seed: int) -> (_coconut.typing.Tuple[T.List[int], T.List[(_coconut.typing.Tuple[int, int, int])]]):  #49 (line in Coconut source)
    rng = random.Random(seed)  #50 (line in Coconut source)
    vs = rng.sample(range(-20, 20), rng.randrange(1, 9))  #51 (line in Coconut source)
    es = [  #52 (line in Coconut source)
        (rng.choice(vs), rng.choice(vs), rng.randrange(1, 10))  #53 (line in Coconut source)
        for _ in range(rng.randrange(0, 16))]  #54 (line in Coconut source)
    return (sorted(vs), es)  #56 (line in Coconut source)


#: (nodes, edges, graph) for a lot of small random graphs
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_random_graph)  #49 (line in Coconut source)


_graphs: T.List[(_coconut.typing.Tuple[T.List[int], T.List[(_coconut.typing.Tuple[int, int, int])], G.Gr[str, int]])] = [  #60 (line in Coconut source)
    (vs, es, G.mkGraph([(v, str(v)) for v in vs], es))  #61 (line in Coconut source)
    for vs, es in map(_random_graph, range(150))]  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)


def _both_ways(es: T.List[(_coconut.typing.Tuple[int, int, int])]) -> T.List[(_coconut.typing.Tuple[int, int, int])]:  #66 (line in Coconut source)
    return [e for v, w, l in es if v != w for e in ((v, w, l), (w, v, l))]  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both_ways)  #66 (line in Coconut source)


def _leads_to(  #70 (line in Coconut source)
    vs: T.List[int],  #71 (line in Coconut source)
    es: T.List[(_coconut.typing.Tuple[int, int, int])]  #72 (line in Coconut source)
    ) -> T.Dict[(_coconut.typing.Tuple[int, int]), float]:  #73 (line in Coconut source)
    """The lengths of the shortest paths between all nodes, by Floyd and Warshall."""  #74 (line in Coconut source)

    def relax(d: T.Dict[(_coconut.typing.Tuple[int, int]), float], u: int) -> T.Dict[(_coconut.typing.Tuple[int, int]), float]:  #76 (line in Coconut source)
        return {(v, w): min(d[v, w], d[v, u] + d[u, w]) for v in vs for w in vs}  #77 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(relax, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "int": lambda: int, "float": lambda: float})  #76 (line in Coconut source)


    return reduce(relax, vs, {  #79 (line in Coconut source)
        (v, w): 0 if v == w else min(  #80 (line in Coconut source)
            (l for x, y, l in es if (x, y) == (v, w)), default=float("inf"))  #81 (line in Coconut source)
        for v in vs  #83 (line in Coconut source)
        for w in vs})  #84 (line in Coconut source)


# The graphs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_leads_to)  #70 (line in Coconut source)


def test_taking_apart_and_putting_together() -> None:  #91 (line in Coconut source)
    assert [G.nodes(g) for _, _, g in _graphs] == [vs for vs, _, _ in _graphs]  #92 (line in Coconut source)
    assert [sorted(G.labEdges(g)) for _, _, g in _graphs] == [  #93 (line in Coconut source)
        sorted(es) for _, es, _ in _graphs]  #94 (line in Coconut source)

    def check(g: G.Gr[str, int], v: int) -> bool:  #97 (line in Coconut source)
        _coconut_case_match_to_0 = G.match(v, g)  #98 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #99 (line in Coconut source)
        if TYPE_CHECKING:  #99 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #99 (line in Coconut source)
            _coconut_match_set_name_c = _coconut.unmatched  #99 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #99 (line in Coconut source)
            c = _coconut.unmatched  #99 (line in Coconut source)
            rest = _coconut.unmatched  #99 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #99 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #99 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #99 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #99 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #99 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #99 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_1[0]  #99 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #99 (line in Coconut source)
        if _coconut_case_match_check_0:  #99 (line in Coconut source)
            c = _coconut_match_set_name_c  #99 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #99 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #99 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(c), rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #99 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #99 (line in Coconut source)
            back: G.Gr[str, int] = c & rest  #100 (line in Coconut source)
            return (  #101 (line in Coconut source)
                v not in rest and len(rest) == len(g) - 1 and G.node_(c) == v  #102 (line in Coconut source)
                and all((v not in e[:2] for e in G.labEdges(rest)))  #103 (line in Coconut source)
                and back == g and back.tree == g.tree and G.labEdges(  #104 (line in Coconut source)
                    back  #105 (line in Coconut source)
                ) == G.labEdges(g)  #106 (line in Coconut source)
                and sorted(G.out_(c)) == sorted(  #107 (line in Coconut source)
                    (e for e in G.labEdges(g) if e[0] == v))  #108 (line in Coconut source)
                and sorted(G.inn_(c)) == sorted(  #110 (line in Coconut source)
                    (e for e in G.labEdges(g) if e[1] == v)))  #111 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #114 (line in Coconut source)
            return False  #115 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"G": lambda: G, "str": lambda: str, "int": lambda: int, "bool": lambda: bool})  #97 (line in Coconut source)


    assert all((check(g, v) for vs, _, g in _graphs for v in vs))  #117 (line in Coconut source)
    assert G.match(100, dag4) == (nothing, dag4)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_taking_apart_and_putting_together)  #91 (line in Coconut source)


def test_construction() -> None:  #121 (line in Coconut source)
    one_by_one = [  #122 (line in Coconut source)
        G.insEdges(es, G.insNodes([(v, str(v)) for v in vs], G.empty))  #123 (line in Coconut source)
        for vs, es, _ in _graphs]  #124 (line in Coconut source)
    assert one_by_one == [g for _, _, g in _graphs]  #126 (line in Coconut source)
    assert [G.labEdges(g) for g in one_by_one] == [G.labEdges(g) for _, _, g in _graphs]  #127 (line in Coconut source)
    assert G.isEmpty(G.empty) and not G.isEmpty(a)  #128 (line in Coconut source)
    assert cyc3 == G.mkGraph(  #129 (line in Coconut source)
        [(1, "a"), (2, "b"), (3, "c")], [(3, 1, "ca"), (1, 2, "ab"), (2, 3, "bc")])  #130 (line in Coconut source)
    assert g3 == g3b, TYPE_CHECKING or _coconut_assert_msg('g3 == g3b', 'g3', g3, 'g3b', g3b)  #132 (line in Coconut source)
    assert G.newNodes(2, dag4) == [5, 6] and G.newNodes(2, G.empty) == [0, 1]  #133 (line in Coconut source)
    assert (G.order(dag4), G.size(dag4), G.nodeRange(dag4)) == (4, 5, (1, 4))  #134 (line in Coconut source)
    assert "no node 7" in str(raised(lambda: G.insEdge((1, 7, ()), dag4)))  #135 (line in Coconut source)
    assert "no node 7" in str(raised(lambda: G.mkGraph([(1, "a"),], [(1, 7, ()),])))  #136 (line in Coconut source)
    assert "already" in str(raised(lambda: G.insert(([], 1, 1, []), dag4)))  #137 (line in Coconut source)
    # changing a label keeps the edges
    assert G.labEdges(G.insNode((1, 10), dag4)) == G.labEdges(dag4)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_construction)  #121 (line in Coconut source)


def test_deleting() -> None:  #142 (line in Coconut source)
    g = G.insEdge((1, 2, "b"), e3)  #143 (line in Coconut source)
    assert G.labEdges(g) == [(1, 2, "b"), (1, 2, "a"), (1, 2, "b"), (1, 2, "a")]  #144 (line in Coconut source)
    assert G.labEdges(G.delLEdge((1, 2, "a"), g)) == [  #145 (line in Coconut source)
        (1, 2, "b"), (1, 2, "b"), (1, 2, "a")]  #146 (line in Coconut source)
    assert G.labEdges(G.delAllLEdge((1, 2, "a"), g)) == [(1, 2, "b"), (1, 2, "b")]  #148 (line in Coconut source)
    assert G.labEdges(G.delEdge((1, 2), g)) == [] == G.inn(G.delEdge((1, 2), g), 2)  #149 (line in Coconut source)
    assert G.delEdge((2, 1), g) == g == G.delLEdge((1, 2, "c"), g)  #150 (line in Coconut source)
    assert G.delNodes([1, 9], dag4) == G.mkGraph(  #151 (line in Coconut source)
        [(2, 2), (3, 3), (4, 4)], [(2, 3, ()), (2, 4, ()), (4, 3, ())])  #152 (line in Coconut source)
    assert G.subgraph([2, 3, 4], dag4) == G.delNode(1, dag4) == G.labfilter((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), dag4)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deleting)  #142 (line in Coconut source)


def test_inspecting() -> None:  #157 (line in Coconut source)
    assert (G.suc(clr528, 4), G.pre(clr528, 4)) == ([2, 3, 5], [1, 2])  #158 (line in Coconut source)
    assert G.lsuc(clr528, 4) == [(2, 3), (3, 9), (5, 2)] and G.lpre(clr528, 4) == [  #159 (line in Coconut source)
        (1, 5), (2, 2)]  #160 (line in Coconut source)
    assert G.out(clr528, 1) == [(1, 2, 10), (1, 4, 5)] and G.inn(clr528, 1) == [  #162 (line in Coconut source)
        (5, 1, 7),]  #163 (line in Coconut source)
    assert (G.outdeg(clr528, 4), G.indeg(clr528, 4), G.deg(clr528, 4)) == (3, 2, 5)  #165 (line in Coconut source)
    assert G.neighbors(clr528, 1) == [5, 2, 4] and G.suc(loop, 1) == [1,] == G.pre(  #166 (line in Coconut source)
        loop, 1)  #167 (line in Coconut source)
    assert (G.lab(clr528, 2), G.lab(clr528, 9)) == (Just("u"), nothing)  #169 (line in Coconut source)
    assert (T.cast(T.Any, clr528)[2], 2 in clr528, len(clr528), list(clr528)) == (  #170 (line in Coconut source)
        "u", True, 5, [1, 2, 3, 4, 5])  #171 (line in Coconut source)
    assert (  #173 (line in Coconut source)
        G.hasEdge(ab, (2, 1))  #174 (line in Coconut source)
        and not G.hasEdge(dag4, (2, 1))  #175 (line in Coconut source)
        and G.hasLEdge(d3, (1, 3, 4)))  #176 (line in Coconut source)
    assert G.hasNeighbor(dag4, 2, 1) and G.hasNeighborAdj(d3, 3, (4, 1))  #178 (line in Coconut source)
    assert "Node: 9" in str(raised(lambda: G.context(dag4, 9)))  #179 (line in Coconut source)
    assert G.prettify(d3) == "1:1->[(1,2),(4,3)]\n2:2->[(2,3)]\n3:3->[]\n"  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_inspecting)  #157 (line in Coconut source)


def test_instances() -> None:  #183 (line in Coconut source)
    assert show(Just(ab)) == 'Just (mkGraph [(1,"a"),(2,"b")] [(1,2,()),(2,1,())])'  #184 (line in Coconut source)
    assert (  #185 (line in Coconut source)
        read(show(Just(clr528))) == Just(clr528) and read(show(clr528), G.Gr) == clr528)  #186 (line in Coconut source)
    assert (  #188 (line in Coconut source)
        G.labEdges(fmap((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), d3)) == [(1, 2, 2), (1, 3, 8), (2, 3, 4)]  #189 (line in Coconut source)
        and G.emap((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), d3) == fmap((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), d3))  #190 (line in Coconut source)
    assert (  #192 (line in Coconut source)
        bimap(str, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), d3)  #193 (line in Coconut source)
        == G.nemap(str, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), d3)  #194 (line in Coconut source)
        == G.nmap(str, G.emap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), d3)))  #195 (line in Coconut source)
    assert G.gmap(ident, clr508) == clr508 and hash(g3) == hash(g3b)  #197 (line in Coconut source)
    # in any order of the edges between two nodes, but as many times
    assert e3 == G.mkGraph(G.labNodes(e3), G.labEdges(e3)) != G.delLEdge((1, 2, "a"), e3)  #199 (line in Coconut source)
    assert G.OrdGr(ab) > G.OrdGr(a) and G.OrdGr(ab) <= G.OrdGr(ab)  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_instances)  #183 (line in Coconut source)


def test_basic() -> None:  #203 (line in Coconut source)
    assert [grev(g) for _, _, g in _graphs] == [  #204 (line in Coconut source)
        G.mkGraph(G.labNodes(g), [(w, v, l) for v, w, l in es]) for _, es, g in _graphs]  #205 (line in Coconut source)
    assert G.edges(undir(dag4)) == sorted(  #207 (line in Coconut source)
        [*G.edges(dag4), *((w, v) for v, w in G.edges(dag4))])  #208 (line in Coconut source)
    assert undir(undir(clr508)) == undir(clr508)  #210 (line in Coconut source)
    assert unlab(d3) == G.mkUGraph([1, 2, 3], [(1, 2), (1, 3), (2, 3)])  #211 (line in Coconut source)
    assert (  #212 (line in Coconut source)
        G.labEdges(elfilter((_coconut_complex_partial(_coconut.operator.gt, {1: 3}, 2, ())), d3))  #213 (line in Coconut source)
        == [(1, 3, 4),]  #214 (line in Coconut source)
        == G.labEdges(efilter(lambda e: e[1] - e[0] == 2, d3)))  #215 (line in Coconut source)
    assert [G.node_(c) for c in gsel(lambda c: G.outdeg_(c) == 0, ucycle(4))] == [4,]  #217 (line in Coconut source)
    assert hasLoop(loop) and hasLoop(kin248) and isSimple(ab)  #218 (line in Coconut source)
    assert G.ufold(lambda c, n: n + G.outdeg_(c) + G.indeg_(c), 0, dag4) == 5  #219 (line in Coconut source)
    assert G.gfiltermap(lambda c: Just(c) if G.node_(c) != 2 else nothing, dag4) == G.delNode(  #220 (line in Coconut source)
        2, dag4)  #221 (line in Coconut source)
    # the number of nodes on the longest path down from the first one
    height = gfold(  #224 (line in Coconut source)
        G.suc_, lambda _, n: n + 1, (lambda x, n: maybe(n, _coconut_partial(max, n), x), 0), [1,], ucycle(6))  #225 (line in Coconut source)
    assert height == 6, TYPE_CHECKING or _coconut_assert_msg('height == 6', 'height', height)  #227 (line in Coconut source)


# The queries:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_basic)  #203 (line in Coconut source)


def test_depth_first() -> None:  #233 (line in Coconut source)
    # (from Introduction to Algorithms, where the components are abe, cd, fg, and h)
    assert sorted(_coconut.map(sorted, G.scc(clr489))) == [[1, 2, 5], [3, 4], [6, 7], [8,]]  #235 (line in Coconut source)
    assert (len)((G.edges)(G.condensation(clr489))) == 5  #236 (line in Coconut source)
    assert G.dff([1,], dag4) == [TreeNode(1, [TreeNode(2, [TreeNode(3), TreeNode(4)]),]),]  #237 (line in Coconut source)
    order = G.topsort(clr486)  #238 (line in Coconut source)
    assert all((order.index(v) < order.index(w) for v, w in G.edges(clr486)))  #239 (line in Coconut source)
    assert G.topsort_(clr486) == [clr for v in order for clr in G.lab(clr486, v)]  #240 (line in Coconut source)
    assert (G.dfs([1,], dag4), G.rdfs([3,], dag4), G.udfs([3,], dag4)) == (  #241 (line in Coconut source)
        [1, 2, 3, 4], [3, 2, 1, 4], [3, 2, 1, 4])  #242 (line in Coconut source)
    assert G.components(G.mkUGraph([1, 2, 3, 4], [(1, 2), (4, 3)])) == [[1, 2], [3, 4]]  #244 (line in Coconut source)
    assert G.isConnected(dag4) and G.noComponents(G.empty) == 0  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_depth_first)  #233 (line in Coconut source)


def test_against_all_paths() -> None:  #248 (line in Coconut source)
    lengths = [_leads_to(vs, es) for vs, es, _ in _graphs]  #249 (line in Coconut source)
    reached = [  #250 (line in Coconut source)
        {(v, w) for v in vs for w in vs if ls[v, w] < float("inf")}  #251 (line in Coconut source)
        for (vs, _, _), ls in zip(_graphs, lengths)]  #252 (line in Coconut source)
    assert (  #254 (line in Coconut source)
        [{(v, w) for v in vs for w in G.reachable(v, g)} for vs, _, g in _graphs]  #255 (line in Coconut source)
        == reached)  #256 (line in Coconut source)
    assert [{(v, w) for v in vs for w in G.bfs(v, g)} for vs, _, g in _graphs] == reached  #258 (line in Coconut source)
    assert [set(G.edges(G.trc(g))) for _, _, g in _graphs] == reached  #259 (line in Coconut source)
    assert [set(G.edges(G.tc(g))) for _, _, g in _graphs] == [  #260 (line in Coconut source)
        {(v, w) for v, w in r if v != w or any((x == v and (y, v) in r for x, y, _ in es))}  #261 (line in Coconut source)
        for (_, es, _), r in zip(_graphs, reached)]  #262 (line in Coconut source)
    assert [{tuple(sorted(vs)) for vs in G.scc(g)} for _, _, g in _graphs] == [  #264 (line in Coconut source)
        {tuple((w for w in vs if (v, w) in r and (w, v) in r)) for v in vs}  #265 (line in Coconut source)
        for (vs, _, _), r in zip(_graphs, reached)]  #266 (line in Coconut source)
    assert [{(v, w): G.spLength(v, w, g) for v in vs for w in vs} for vs, _, g in _graphs] == [  #268 (line in Coconut source)
        {vw: Just(l) if l < float("inf") else nothing for vw, l in ls.items()}  #269 (line in Coconut source)
        for ls in lengths]  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_against_all_paths)  #248 (line in Coconut source)


def _path_length(g: G.Gr[str, int], path: T.List[int]) -> int:  #274 (line in Coconut source)
    return sum((min((l for x, l in G.lsuc(g, v) if x == w)) for v, w in zip(path, path[1:])))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path_length)  #274 (line in Coconut source)


def test_shortest_paths() -> None:  #278 (line in Coconut source)
    # (from Introduction to Algorithms)
    assert [(p.unLPath[0]) for p in G.spTree(1, clr528)] == [  #280 (line in Coconut source)
        (1, 0), (4, 5), (5, 7), (2, 8), (3, 9)]  #281 (line in Coconut source)
    assert G.sp(1, 3, clr528) == Just([1, 4, 2, 3]) and G.sp(1, 2, a) == nothing  #283 (line in Coconut source)
    paths = [  #284 (line in Coconut source)
        (g, G.sp(v, w, g), G.spLength(v, w, g))  #285 (line in Coconut source)
        for vs, _, g in _graphs  #286 (line in Coconut source)
        for v in vs  #287 (line in Coconut source)
        for w in vs]  #288 (line in Coconut source)
    assert all((fmap(_coconut_partial(_path_length, g), p) == l for g, p, l in paths))  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_shortest_paths)  #278 (line in Coconut source)


def test_breadth_first() -> None:  #293 (line in Coconut source)
    assert G.level(1, clr489) == [  #294 (line in Coconut source)
        (1, 0), (2, 1), (3, 2), (5, 2), (6, 2), (4, 3), (7, 3), (8, 4)]  #295 (line in Coconut source)
    assert G.bfe(1, dag4) == [(1, 1), (1, 2), (1, 4), (2, 3)]  #297 (line in Coconut source)
    assert G.bft(1, dag4) == [[1,], [2, 1], [4, 1], [3, 2, 1]]  #298 (line in Coconut source)
    assert (G.esp(1, 8, clr489), G.esp(8, 1, clr489)) == ([1, 2, 3, 4, 8], [])  #299 (line in Coconut source)
    assert G.lesp(1, 3, d3).unLPath[1:] == [(3, 4),]  #300 (line in Coconut source)
    assert G.leveln([(3, 0), (6, 0)], clr489) == [(3, 0), (6, 0), (4, 1), (7, 1), (8, 2)]  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_breadth_first)  #293 (line in Coconut source)


def test_spanning_tree() -> None:  #304 (line in Coconut source)
    # (from Introduction to Algorithms, where its total is 37)
    tree = G.msTree(undir(clr508))  #306 (line in Coconut source)
    assert sum((p.unLPath[0][1] for p in tree)) == 37 and len(tree) == 9  #307 (line in Coconut source)
    path = G.msPath(tree, 5, 9)  #308 (line in Coconut source)
    assert (path[0], path[-1], len(path)) == (5, 9, 4)  #309 (line in Coconut source)
    assert G.msPath(tree, 5, 5) == [5,]  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_spanning_tree)  #304 (line in Coconut source)


def test_voronoi() -> None:  #313 (line in Coconut source)
    v = G.gvdIn([4, 5], vor)  #314 (line in Coconut source)
    assert (sorted(G.voronoiSet(4, v)), sorted(G.voronoiSet(5, v))) == (  #315 (line in Coconut source)
        [1, 2, 4], [5, 6])  #316 (line in Coconut source)
    assert (G.nearestNode(1, v), G.nearestDist(1, v), G.nearestPath(6, v)) == (  #318 (line in Coconut source)
        Just(4), Just(3), Just([6, 5]))  #319 (line in Coconut source)
    assert G.nearestNode(3, v) == nothing  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_voronoi)  #313 (line in Coconut source)


def test_independent_sets() -> None:  #324 (line in Coconut source)
    def is_independent(vs: _coconut.typing.Iterable[int], es: T.List[(_coconut.typing.Tuple[int, int, int])]) -> bool:  #325 (line in Coconut source)
        kept = set(vs)  #326 (line in Coconut source)
        return not any((v != w and v in kept and w in kept for v, w, _ in es))  #327 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_independent, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "T": lambda: T, "bool": lambda: bool})  #325 (line in Coconut source)


    largest = [  #329 (line in Coconut source)
        max(  #330 (line in Coconut source)
            (n  #331 (line in Coconut source)
            for n in range(len(vs) + 1)  #332 (line in Coconut source)
            if any((is_independent(ws, es) for ws in combinations(vs, n)))))  #333 (line in Coconut source)
        for vs, es, _ in _graphs]  #335 (line in Coconut source)
    found = [G.indepSize(g) for _, _, g in _graphs]  #337 (line in Coconut source)
    assert [n for _, n in found] == [len(vs) for vs, _ in found] == largest  #338 (line in Coconut source)
    assert all((is_independent(vs, es) for (vs, _), (_, es, _) in zip(found, _graphs)))  #339 (line in Coconut source)
    assert len(G.indep(star(8))) == 7  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_independent_sets)  #324 (line in Coconut source)


def test_articulation_points() -> None:  #343 (line in Coconut source)
    connected = [  #344 (line in Coconut source)
        (vs, g)  #345 (line in Coconut source)
        for vs, es, h in _graphs  #346 (line in Coconut source)
        if G.isConnected(h)  #347 (line in Coconut source)
        for g in (G.mkGraph(G.labNodes(h), _both_ways(es)),)]  #348 (line in Coconut source)
    assert len(connected) > 20  #350 (line in Coconut source)
    assert [sorted(G.ap(g)) for _, g in connected] == [  #351 (line in Coconut source)
        [v for v in vs if G.noComponents(G.delNode(v, g)) > 1] for vs, g in connected]  #352 (line in Coconut source)
    parts = [G.bcc(g) for _, g in connected]  #354 (line in Coconut source)
    assert all((G.isConnected(p) and not G.ap(p) for ps in parts for p in ps))  #355 (line in Coconut source)
    # every edge is in one of them
    assert [sorted((e for p in ps for e in G.labEdges(p))) for ps in parts] == [  #357 (line in Coconut source)
        sorted(G.labEdges(g)) for _, g in connected]  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_articulation_points)  #343 (line in Coconut source)


def test_dominators() -> None:  #362 (line in Coconut source)
    def dominators(g: G.Gr[str, int], root: int) -> T.Dict[int, T.Set[int]]:  #363 (line in Coconut source)
        there = G.reachable(root, g)  #364 (line in Coconut source)
        return {  #365 (line in Coconut source)
            v: {  #366 (line in Coconut source)
                u  #367 (line in Coconut source)
                for u in there  #368 (line in Coconut source)
                if u == v or v == root == u or v not in _without(g, root, u)}  #369 (line in Coconut source)
            for v in there}  #371 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(dominators, None, lambda: {"G": lambda: G, "str": lambda: str, "int": lambda: int, "T": lambda: T})  #363 (line in Coconut source)


    @_coconut_tco  #374 (line in Coconut source)
    def _without(g: G.Gr[str, int], root: int, u: int) -> T.List[int]:  #374 (line in Coconut source)
        if u == root:  #375 (line in Coconut source)
            return []  #375 (line in Coconut source)
        return _coconut_tail_call_of(G.reachable)(root, G.delNode(u, g))  #375 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without, None, lambda: {"G": lambda: G, "str": lambda: str, "int": lambda: int, "T": lambda: T})  #374 (line in Coconut source)


    roots = [(g, v) for vs, _, g in _graphs for v in vs]  #378 (line in Coconut source)
    assert [{v: set(ds) for v, ds in G.dom(g, v)} for g, v in roots] == [  #379 (line in Coconut source)
        dominators(g, v) for g, v in roots]  #380 (line in Coconut source)
    assert all(  #382 (line in Coconut source)
        ([v, *dict(G.dom(g, r))[d]] == dict(G.dom(g, r))[v]  #383 (line in Coconut source)
        for g, r in roots  #384 (line in Coconut source)
        for v, d in G.iDom(g, r)))  #385 (line in Coconut source)
    assert "root" in str(raised(lambda: G.dom(dag4, 9)))  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dominators)  #362 (line in Coconut source)


def _smallest_cut(vs: T.List[int], es: T.List[(_coconut.typing.Tuple[int, int, int])], s: int, t: int) -> int:  #390 (line in Coconut source)
    others = [v for v in vs if v not in (s, t)]  #391 (line in Coconut source)
    sides = [{s, *ws} for n in range(len(others) + 1) for ws in combinations(others, n)]  #392 (line in Coconut source)
    return min((sum((l for v, w, l in es if v in side and w not in side)) for side in sides))  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_smallest_cut)  #390 (line in Coconut source)


def test_max_flow() -> None:  #396 (line in Coconut source)
    assert G.maxFlow(clr595, 1, 6) == 23  #397 (line in Coconut source)
    flows = G.labEdges(G.maxFlowgraph(clr595, 1, 6))  #398 (line in Coconut source)
    assert all((flow <= capacity for _, _, (flow, capacity) in flows))  #399 (line in Coconut source)
    assert all(  #400 (line in Coconut source)
        (sum((f for _, w, (f, _) in flows if w == v))  #401 (line in Coconut source)
        == sum((f for u, _, (f, _) in flows if u == v))  #402 (line in Coconut source)
        for v in (2, 3, 4, 5)))  #403 (line in Coconut source)
    cases = [  #405 (line in Coconut source)
        (vs, es, g, s, t)  #406 (line in Coconut source)
        for vs, es, g in _graphs[:60]  #407 (line in Coconut source)
        for s in vs[:2]  #408 (line in Coconut source)
        for t in vs[-2:]  #409 (line in Coconut source)
        if s != t]  #410 (line in Coconut source)
    cuts = [_smallest_cut(vs, es, s, t) for vs, es, _, s, t in cases]  #412 (line in Coconut source)
    assert [G.maxFlow(g, s, t) for _, _, g, s, t in cases] == cuts  #413 (line in Coconut source)
    networks = [G.nemap(const(()), lambda l: (l, 0), g) for _, _, g, _, _ in cases]  #414 (line in Coconut source)
    assert (  #415 (line in Coconut source)
        [G.ekSimple(n, s, t)[1] for n, (_, _, _, s, t) in zip(networks, cases)] == cuts)  #416 (line in Coconut source)
    assert G.ekList(G.ekFused(networks[0], *cases[0][3:])[0], *cases[0][3:])[1] == 0  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_max_flow)  #396 (line in Coconut source)


def test_deep_graphs() -> None:  #421 (line in Coconut source)
    n = 5000  #422 (line in Coconut source)
    g = ucycle(n)  #423 (line in Coconut source)
    assert (  #424 (line in Coconut source)
        G.dfs([1,], g)  #425 (line in Coconut source)
        == G.bfs(1, g)  #426 (line in Coconut source)
        == list(range(1, n + 1))  #427 (line in Coconut source)
        == G.topsort(G.delEdge((n, 1), g)))  #428 (line in Coconut source)
    assert len(G.scc(g)) == 1 and G.esp(1, n, g) == list(range(1, n + 1))  #430 (line in Coconut source)
    assert G.sp(1, n, G.emap(const(1), g)) == Just(list(range(1, n + 1)))  #431 (line in Coconut source)
    assert G.ap(undir(g)) == []  #432 (line in Coconut source)
    assert len(G.delNodes(range(1, n), star(n))) == 1  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deep_graphs)  #421 (line in Coconut source)


def test_heaps() -> None:  #436 (line in Coconut source)
    xs = [6, 9, 2, 13, 6, 8, 14, 9, 10, 7, 5]  #437 (line in Coconut source)
    assert heapsort(xs) == sorted(xs)  #438 (line in Coconut source)


# Node maps:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_heaps)  #436 (line in Coconut source)


def test_node_maps() -> None:  #444 (line in Coconut source)
    g, m = NM.mkMapGraph(["a", "b", "c", "a"], [("a", "b", 1), ("b", "c", 2)])  #445 (line in Coconut source)
    assert g == G.mkGraph([(0, "a"), (1, "b"), (2, "c")], [(0, 1, 1), (1, 2, 2)])  #446 (line in Coconut source)
    assert (NM.lookupNode("c", m), NM.memberNode("d", m), NM.mkNode_(m, "d")) == (  #447 (line in Coconut source)
        Just(2), False, (3, "d"))  #448 (line in Coconut source)
    assert NM.mkNodes(m, ["d", "a", "d", "e"])[0] == [  #450 (line in Coconut source)
        (3, "d"), (0, "a"), (3, "d"), (4, "e")]  #451 (line in Coconut source)
    h, m2, node = NM.insMapNode(NM.fromGraph(g), "d", g)  #453 (line in Coconut source)
    assert node == (3, "d") and (G.edges)(NM.insMapEdge(m2, ("d", "a", 3), h)) == [  #454 (line in Coconut source)
        (0, 1), (1, 2), (3, 0)]  #455 (line in Coconut source)
    assert (  #457 (line in Coconut source)
        (G.nodes)(NM.delMapNode(m, "b", g)) == [0, 2]  #458 (line in Coconut source)
        and (G.edges)(NM.delMapEdge(m, ("a", "b"), g)) == [(1, 2),])  #459 (line in Coconut source)
    assert NM.mkEdge(m, ("a", "z", 1)) == nothing  #461 (line in Coconut source)
    assert "insMapEdge" in str(raised(lambda: NM.insMapEdge(m, ("a", "z", 1), g)))  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_node_maps)  #444 (line in Coconut source)


def test_node_map_monad() -> None:  #465 (line in Coconut source)
    @do  #466 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #467 (line in Coconut source)
    async def build() -> T.Any:  #467 (line in Coconut source)
        ns = await NM.insMapNodesM(["a", "b"])  #468 (line in Coconut source)
        await NM.insMapEdgeM(("a", "b", 1))  #469 (line in Coconut source)
        _, c = await NM.insMapNodeM("c")  #470 (line in Coconut source)
        await NM.insMapEdgesM([("b", c, 2), (c, "a", 3)])  #471 (line in Coconut source)
        await NM.delMapEdgeM(("a", "b"))  #472 (line in Coconut source)
        edge = await NM.mkEdgeM(("c", "b", 4))  #473 (line in Coconut source)
        return pure((ns, edge))  #474 (line in Coconut source)


    result, (_, g) = NM.run(G.empty, build())  #476 (line in Coconut source)
    assert result == ([(0, "a"), (1, "b")], Just((2, 1, 4)))  #477 (line in Coconut source)
    assert G.labEdges(g) == [(1, 2, 2), (2, 0, 3)] and NM.run_(G.empty, build()) == g  #478 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_node_map_monad)  #465 (line in Coconut source)
