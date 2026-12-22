#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x81f4c061

# Compiled with Coconut version 3.4.0-post_dev6
# This file was compiled from ../../prelude-source/tests/test_containers_extra.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.Tree, Data.Array, Data.Graph, Data.Sequence, Data.IntMap, Data.IntSet, and Data.Version."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev6', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



from prelude import *  # NOQA  #3 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #4 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e_U3d  #4 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a  #4 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #4 (line in Coconut source)
import prelude.Data.Array as A  #5 (line in Coconut source)
import prelude.Data.Sequence as Q  #6 (line in Coconut source)
import prelude.Data.IntMap as IM  #7 (line in Coconut source)
import prelude.Data.IntSet as IS  #8 (line in Coconut source)
from prelude.Data.Tree import Node  #9 (line in Coconut source)
from prelude.Data.Tree import foldTree  #9 (line in Coconut source)
from prelude.Data.Tree import flatten  #9 (line in Coconut source)
from prelude.Data.Tree import levels  #9 (line in Coconut source)
from prelude.Data.Tree import unfoldTree  #9 (line in Coconut source)
from prelude.Data.Tree import unfoldTreeM  #9 (line in Coconut source)
from prelude.Data.Tree import drawTree  #9 (line in Coconut source)
from prelude.Data.Tree import preorder  #9 (line in Coconut source)
from prelude.Data.Tree import postorder  #9 (line in Coconut source)
from prelude.Data.Graph import buildG  #20 (line in Coconut source)
from prelude.Data.Graph import vertices  #20 (line in Coconut source)
from prelude.Data.Graph import edges  #20 (line in Coconut source)
from prelude.Data.Graph import transposeG  #20 (line in Coconut source)
from prelude.Data.Graph import indegree  #20 (line in Coconut source)
from prelude.Data.Graph import outdegree  #20 (line in Coconut source)
from prelude.Data.Graph import graphFromEdges  #20 (line in Coconut source)
from prelude.Data.Graph import dfs  #20 (line in Coconut source)
from prelude.Data.Graph import topSort  #20 (line in Coconut source)
from prelude.Data.Graph import reverseTopSort  #20 (line in Coconut source)
from prelude.Data.Graph import components  #20 (line in Coconut source)
from prelude.Data.Graph import scc  #20 (line in Coconut source)
from prelude.Data.Graph import reachable  #20 (line in Coconut source)
from prelude.Data.Graph import path  #20 (line in Coconut source)
from prelude.Data.Graph import stronglyConnComp  #20 (line in Coconut source)
from prelude.Data.Graph import flattenSCC  #20 (line in Coconut source)
from prelude.Data.Graph import flattenSCCs  #20 (line in Coconut source)
from prelude.Data.Graph import AcyclicSCC  #20 (line in Coconut source)
from prelude.Data.Graph import CyclicSCC  #20 (line in Coconut source)
from prelude.Data.Version import Version  #41 (line in Coconut source)
from prelude.Data.Version import makeVersion  #41 (line in Coconut source)
from prelude.Data.Version import showVersion  #41 (line in Coconut source)
from prelude.Data.Version import parseVersion  #41 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import readP_to_S  #42 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import eof  #42 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def _binary(n: int) -> Node[int]:  #45 (line in Coconut source)
    return _coconut_tail_call_of(unfoldTree)(lambda k: (k, [m for m in (2 * k, 2 * k + 1) if m <= n]), 1)  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_binary)  #45 (line in Coconut source)


def test_Tree() -> None:  #49 (line in Coconut source)
    t = _binary(7)  #50 (line in Coconut source)
    assert t == Node(1, [Node(2, [Node(4), Node(5)]), Node(3, [Node(6), Node(7)])])  #51 (line in Coconut source)
    assert show(Node(1, [Node(2),])) == "Node {rootLabel = 1, subForest = [Node {rootLabel = 2, subForest = []}]}"  #52 (line in Coconut source)
    assert read(show(t)) == t  #53 (line in Coconut source)
    assert flatten(t) == [1, 2, 4, 5, 3, 6, 7] == toList(t)  #54 (line in Coconut source)
    assert [n.rootLabel for n in postorder(t)] == [4, 5, 2, 6, 7, 3, 1]  #55 (line in Coconut source)
    assert [n.rootLabel for n in preorder(t)] == flatten(t)  #56 (line in Coconut source)
    assert levels(t) == [[1,], [2, 3], [4, 5, 6, 7]]  #57 (line in Coconut source)
    assert sum(t) == 28 and length(t) == 7 and maximum(t) == 7 and elem(5, t)  #58 (line in Coconut source)
    assert foldTree(lambda x, depths: 1 + reduce(max, depths, 0), t) == 3  #59 (line in Coconut source)
    assert flatten(fmap(lambda x: x * 10, t)) == [10, 20, 40, 50, 30, 60, 70]  #60 (line in Coconut source)
    assert traverse(lambda x: Just(x) if x > 0 else nothing, t) == Just(t)  #61 (line in Coconut source)
    assert traverse(lambda x: Just(x) if x > 1 else nothing, t) == nothing  #62 (line in Coconut source)
    assert ((_coconut_op_U3e_U3e_U3e_U3d)(Node(1, [Node(2),]), (lambda x: Node(x, [Node(-x),])))) == Node(1, [Node(-1), Node(2, [Node(-2),])])  # type: ignore  #63 (line in Coconut source)
    assert drawTree(fmap(show, Node(1, [Node(2, [Node(4),]), Node(3)]))) == ("1\n|\n+- 2\n|  |\n|  `- 4\n|\n`- 3\n")  #64 (line in Coconut source)
    assert unfoldTreeM(lambda n: Just((n, [n - 1,] if n > 0 else [])), 2) == Just(Node(2, [Node(1, [Node(0),]),]))  #67 (line in Coconut source)
# deep trees don't overflow the stack
    deep = reduce(lambda acc, i: Node(i, [acc,]), range(1, 20000), Node(0))  #69 (line in Coconut source)
    assert len(flatten(deep)) == 20000 and foldTree(lambda x, ys: x + sum(ys), deep) == sum(range(20000))  #70 (line in Coconut source)
    assert length(fmap(str, deep)) == 20000  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Tree)  #49 (line in Coconut source)


def test_Array() -> None:  #74 (line in Coconut source)
    a = A.listArray((0, 4), [10, 20, 30, 40, 50])  #75 (line in Coconut source)
    assert A.index(a, 2) == 30 and A.bounds(a) == (0, 4) and A.numElements(a) == 5  #76 (line in Coconut source)
    assert A.indices(a) == [0, 1, 2, 3, 4] and A.elems(a) == [10, 20, 30, 40, 50]  #77 (line in Coconut source)
    assert show(A.listArray((1, 2), "ab")) == 'array (1,2) [(1,"a"),(2,"b")]'  #78 (line in Coconut source)
    assert A.elems(A.update(a, [(1, 0), (3, 0)])) == [10, 0, 30, 0, 50]  #79 (line in Coconut source)
    assert A.elems(a) == [10, 20, 30, 40, 50]  # not mutated  #80 (line in Coconut source)
    assert A.elems(A.accum((_coconut.operator.add), a, [(0, 1), (0, 2)])) == [13, 20, 30, 40, 50]  #81 (line in Coconut source)
    hist = A.accumArray((_coconut.operator.add), 0, (0, 3), [(x % 4, 1) for x in range(10)])  #82 (line in Coconut source)
    assert A.assocs(hist) == [(0, 3), (1, 3), (2, 2), (3, 2)]  #83 (line in Coconut source)
    grid = A.listArray(((0, 0), (1, 2)), range(6))  #84 (line in Coconut source)
    assert A.index(grid, (1, 0)) == 3 and A.bounds(grid) == ((0, 0), (1, 2))  #85 (line in Coconut source)
    if TYPE_CHECKING:  #86 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((j, i)) for [i, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #86 (line in Coconut source)
    else:  #86 (line in Coconut source)
        @_coconut_mark_as_match  #86 (line in Coconut source)
        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #86 (line in Coconut source)
            _coconut_match_check_0 = False  #86 (line in Coconut source)
            _coconut_match_temp_0 = False  #86 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_sentinel  #86 (line in Coconut source)
            _coconut_match_set_name_j = _coconut_sentinel  #86 (line in Coconut source)
            if TYPE_CHECKING:  #86 (line in Coconut source)
                i = _coconut_sentinel  #86 (line in Coconut source)
                j = _coconut_sentinel  #86 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #86 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #86 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #86 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #86 (line in Coconut source)
            if _coconut_match_args_len == 1:  #86 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #86 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #86 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)  #86 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_1[0]  #86 (line in Coconut source)
                    _coconut_match_set_name_j = _coconut_match_temp_1[1]  #86 (line in Coconut source)
                    if not _coconut_match_kwargs:  #86 (line in Coconut source)
                        _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                if _coconut_match_set_name_i is not _coconut_sentinel:  #86 (line in Coconut source)
                    i = _coconut_match_set_name_i  #86 (line in Coconut source)
                if _coconut_match_set_name_j is not _coconut_sentinel:  #86 (line in Coconut source)
                    j = _coconut_match_set_name_j  #86 (line in Coconut source)
            if _coconut_match_check_0 and (_coconut_match_temp_0):  #86 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'transposed = A.ixmap(((0, 0), (2, 1)), (def ((i, j)) => (j, i)), grid)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #86 (line in Coconut source)
            if _coconut_match_check_0 is False:  #86 (line in Coconut source)
                raise _coconut_FunctionMatchError('transposed = A.ixmap(((0, 0), (2, 1)), (def ((i, j)) => (j, i)), grid)', _coconut_match_args)  #86 (line in Coconut source)
            return (j, i)  #86 (line in Coconut source)

    transposed = A.ixmap(((0, 0), (2, 1)), (((lambda _coconut_lambda_arg_0: ([((j, i)) for [i, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), grid)  #86 (line in Coconut source)
    assert A.elems(transposed) == [0, 3, 1, 4, 2, 5]  #87 (line in Coconut source)
    letters = A.array(("a", "c"), [("c", 3), ("a", 1)])  #88 (line in Coconut source)
    assert A.index(letters, "c") == 3  #89 (line in Coconut source)
    try:  #90 (line in Coconut source)
        A.index(letters, "b")  #91 (line in Coconut source)
        assert False  #92 (line in Coconut source)
    except ErrorCall:  #93 (line in Coconut source)
        pass  #94 (line in Coconut source)
    try:  #95 (line in Coconut source)
        A.index(a, 5)  #96 (line in Coconut source)
        assert False  #97 (line in Coconut source)
    except IndexError:  #98 (line in Coconut source)
        pass  #99 (line in Coconut source)
    assert sum(a) == 150 and A.elems(fmap(str, a)) == ["10", "20", "30", "40", "50"]  #100 (line in Coconut source)
    assert traverse(Just, a) == Just(a)  #101 (line in Coconut source)
    assert A.listArray((0, 1), [1, 2]) < A.listArray((0, 1), [1, 3])  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Array)  #74 (line in Coconut source)


def test_Graph() -> None:  #105 (line in Coconut source)
    g = buildG((0, 4), [(0, 1), (1, 2), (2, 0), (3, 4)])  #106 (line in Coconut source)
    assert vertices(g) == [0, 1, 2, 3, 4] and edges(g) == [(0, 1), (1, 2), (2, 0), (3, 4)]  #107 (line in Coconut source)
    assert edges(transposeG(g)) == [(0, 2), (1, 0), (2, 1), (4, 3)]  #108 (line in Coconut source)
    assert A.elems(outdegree(g)) == [1, 1, 1, 1, 0] and A.elems(indegree(g)) == [1, 1, 1, 0, 1]  #109 (line in Coconut source)
    assert [flatten(t) for t in dfs(g, [3, 0])] == [[3, 4], [0, 1, 2]]  #110 (line in Coconut source)
# dfs doesn't grow Python's stack, however deep the graph
    chain = buildG((0, 50000), [(i, i + 1) for i in range(50000)])  #112 (line in Coconut source)
    assert len(topSort(chain)) == 50001 and topSort(chain)[-1] == 50000  #113 (line in Coconut source)
    dag = buildG((0, 3), [(0, 1), (1, 2), (0, 3), (3, 2)])  #114 (line in Coconut source)
    assert topSort(dag) == [0, 3, 1, 2] and reverseTopSort(dag) == [2, 1, 3, 0]  #115 (line in Coconut source)
    assert sorted((sorted(flatten(t)) for t in scc(g))) == [[0, 1, 2], [3,], [4,]]  #116 (line in Coconut source)
    assert sorted((sorted(flatten(t)) for t in components(g))) == [[0, 1, 2], [3, 4]]  #117 (line in Coconut source)
    assert reachable(g, 3) == [3, 4] and path(g, 0, 2) and not path(g, 0, 3)  #118 (line in Coconut source)
    graph, node_from_vertex, vertex_from_key = graphFromEdges([("b", 2, [1,]), ("a", 1, [])])  #119 (line in Coconut source)
    assert edges(graph) == [(1, 0),] and node_from_vertex(0) == ("a", 1, []) and vertex_from_key(2) == Just(1)  #120 (line in Coconut source)
    assert vertex_from_key(9) == nothing  #121 (line in Coconut source)
    sccs = stronglyConnComp([("a", 1, [2,]), ("b", 2, [1,]), ("c", 3, [3,]), ("d", 4, [1,])])  #122 (line in Coconut source)
    assert sccs == [CyclicSCC(["c",]), CyclicSCC(["a", "b"]), AcyclicSCC("d")]  #123 (line in Coconut source)
    assert flattenSCCs(sccs) == ["c", "a", "b", "d"] and flattenSCC(AcyclicSCC(1)) == [1,]  #124 (line in Coconut source)
    assert fmap(str.upper, CyclicSCC(["a",])) == CyclicSCC(["A",])  #125 (line in Coconut source)
# long paths don't overflow the stack
    line = buildG((0, 20000), [(i, i + 1) for i in range(20000)])  #127 (line in Coconut source)
    assert topSort(line)[:3] == [0, 1, 2] and len(scc(line)) == 20001  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Graph)  #105 (line in Coconut source)


def test_Sequence() -> None:  #131 (line in Coconut source)
    s = Q.fromList([3, 1, 2])  #132 (line in Coconut source)
    assert s == Q.Seq(3, 1, 2) and len(s) == 3 and s[0] == 3 and list(s) == [3, 1, 2]  #133 (line in Coconut source)
    assert show(s) == "fromList [3,1,2]"  #134 (line in Coconut source)
    _coconut_match_to_0 = s  #135 (line in Coconut source)
    _coconut_match_check_1 = False  #135 (line in Coconut source)
    if TYPE_CHECKING:  #135 (line in Coconut source)
        _coconut_match_temp_2 = False  # type: _coconut.bool  #135 (line in Coconut source)
        x = _coconut_sentinel  #135 (line in Coconut source)
        rest = _coconut_sentinel  #135 (line in Coconut source)
    _coconut_match_temp_3 = Q.Seq  #135 (line in Coconut source)
    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_to_0, _coconut_match_temp_3)):  #135 (line in Coconut source)
        _coconut_match_temp_4 = _coconut.getattr(_coconut_match_temp_3, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_3)  #135 (line in Coconut source)
        _coconut_match_check_1 = True  #135 (line in Coconut source)
    if _coconut_match_check_1:  #135 (line in Coconut source)
        _coconut_match_check_1 = False  #135 (line in Coconut source)
        if not _coconut_match_check_1 and not TYPE_CHECKING:  #135 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #135 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #135 (line in Coconut source)
            if _coconut_match_temp_4:  #135 (line in Coconut source)
                if TYPE_CHECKING:  #135 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_to_0  #135 (line in Coconut source)
                else:  #135 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_tuple_getitem(_coconut_match_to_0, _coconut_all_fields)  #135 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_5) >= 1:  #135 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5[0]  #135 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_5[1:]  #135 (line in Coconut source)
                    _coconut_match_check_1 = True  #135 (line in Coconut source)
            if _coconut_match_check_1:  #135 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #135 (line in Coconut source)
                    x = _coconut_match_set_name_x  #135 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #135 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #135 (line in Coconut source)

        if not _coconut_match_check_1:  #135 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #135 (line in Coconut source)
            if not _coconut_match_temp_4:  #135 (line in Coconut source)
                if TYPE_CHECKING:  #135 (line in Coconut source)
                    assert _coconut.isinstance(_coconut_match_to_0, Q.Seq)  #135 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_self_match(Q.Seq, _coconut_match_to_0)  #135 (line in Coconut source)
                else:  #135 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_self_match(Q.Seq, _coconut_match_to_0)  #135 (line in Coconut source)
                _coconut_match_temp_6 = _coconut.getattr(Q.Seq, '__match_args__', ())  #135 (line in Coconut source)
                _coconut_match_temp_7 = _coconut.tuple(_coconut.getattr(_coconut_match_to_0, _coconut_match_temp_6[i]) for i in _coconut.range(1, _coconut.len(_coconut_match_temp_6)))  #135 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_7  #135 (line in Coconut source)
                _coconut_match_check_1 = True  #135 (line in Coconut source)
            if _coconut_match_check_1:  #135 (line in Coconut source)
                _coconut_match_check_1 = False  #135 (line in Coconut source)
                if not _coconut_match_check_1 and not TYPE_CHECKING:  #135 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #135 (line in Coconut source)
                    if _coconut_match_temp_2:  #135 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_to_0  #135 (line in Coconut source)
                        _coconut_match_check_1 = True  #135 (line in Coconut source)
                    if _coconut_match_check_1:  #135 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #135 (line in Coconut source)
                            x = _coconut_match_set_name_x  #135 (line in Coconut source)

                if not _coconut_match_check_1:  #135 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #135 (line in Coconut source)
                    if not _coconut_match_temp_2:  #135 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut.getattr(Q.Seq, '__match_args__', ())  # type: _coconut.typing.Any  #135 (line in Coconut source)
                        if _coconut_type(_coconut_match_temp_8) is not _coconut.tuple:  #135 (line in Coconut source)
                            raise _coconut.TypeError("Q.Seq.__match_args__ must be a tuple")  #135 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_8) < 1:  #135 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Q.Seq' only supports %s)" % (_coconut.len(_coconut_match_temp_8),))  #135 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_8[0], _coconut_sentinel)  #135 (line in Coconut source)
                        if _coconut_match_temp_9 is not _coconut_sentinel:  #135 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_9  #135 (line in Coconut source)
                            _coconut_match_check_1 = True  #135 (line in Coconut source)
                    if _coconut_match_check_1:  #135 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #135 (line in Coconut source)
                            x = _coconut_match_set_name_x  #135 (line in Coconut source)


            if _coconut_match_check_1:  #135 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #135 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #135 (line in Coconut source)


    if _coconut_match_check_1:  #135 (line in Coconut source)
        assert x == 3 and rest == (1, 2)  #136 (line in Coconut source)
    else:  #137 (line in Coconut source)
        assert False  #138 (line in Coconut source)
    assert Q.cons(0, s) == Q.Seq(0, 3, 1, 2) and Q.snoc(s, 9) == Q.Seq(3, 1, 2, 9)  #139 (line in Coconut source)
    assert Q.append(s, s) == ((_coconut_op_U3c_U3e)(s, s)) == Q.Seq(3, 1, 2, 3, 1, 2)  #140 (line in Coconut source)
    assert ((_coconut_op_U3c_U3e)(s, mempty)) == s  #141 (line in Coconut source)
    assert Q.viewl(s) == Q.ConsL(3, Q.Seq(1, 2)) and Q.viewr(s) == Q.SnocR(Q.Seq(3, 1), 2)  #142 (line in Coconut source)
    assert Q.viewl(Q.empty) == Q.EmptyL() and Q.viewr(Q.empty) == Q.EmptyR()  #143 (line in Coconut source)
    assert Q.lookup(1, s) == Just(1) and Q.lookup(3, s) == nothing and Q.index(s, 2) == 2  #144 (line in Coconut source)
    assert Q.adjust(lambda x: x * 10, 2, s) == Q.Seq(3, 1, 20) and Q.update(0, 7, s) == Q.Seq(7, 1, 2)  #145 (line in Coconut source)
    assert Q.insertAt(1, 9, s) == Q.Seq(3, 9, 1, 2) and Q.deleteAt(0, s) == Q.Seq(1, 2)  #146 (line in Coconut source)
    assert Q.splitAt(1, s) == (Q.Seq(3), Q.Seq(1, 2)) and Q.reverse(s) == Q.Seq(2, 1, 3)  #147 (line in Coconut source)
    assert Q.sort(s) == Q.Seq(1, 2, 3) and Q.sortBy(flip(compare), s) == Q.Seq(3, 2, 1)  #148 (line in Coconut source)
    assert Q.sortOn(negate, s) == Q.Seq(3, 2, 1)  #149 (line in Coconut source)
    assert Q.chunksOf(2, s) == Q.Seq(Q.Seq(3, 1), Q.Seq(2))  #150 (line in Coconut source)
    assert Q.mapWithIndex(lambda i, x: i * x, s) == Q.Seq(0, 1, 4)  #151 (line in Coconut source)
    assert Q.foldlWithIndex(lambda acc, i, x: acc + [(i, x),], [], s) == [(0, 3), (1, 1), (2, 2)]  #152 (line in Coconut source)
    assert Q.foldrWithIndex(lambda i, x, acc: acc + [(i, x),], [], s) == [(2, 2), (1, 1), (0, 3)]  #153 (line in Coconut source)
    assert Q.scanl((_coconut.operator.add), 0, s) == Q.Seq(0, 3, 4, 6) and Q.intersperse(0, s) == Q.Seq(3, 0, 1, 0, 2)  #154 (line in Coconut source)
    assert Q.tails(Q.Seq(1, 2)) == Q.Seq(Q.Seq(1, 2), Q.Seq(2), Q.Seq())  #155 (line in Coconut source)
    assert Q.inits(Q.Seq(1, 2)) == Q.Seq(Q.Seq(), Q.Seq(1), Q.Seq(1, 2))  #156 (line in Coconut source)
    assert Q.spanl(lambda x: x > 2, s) == (Q.Seq(3), Q.Seq(1, 2)) and Q.takeWhileR(lambda x: x < 3, s) == Q.Seq(2, 1)  #157 (line in Coconut source)
    assert Q.dropWhileR(lambda x: x < 3, s) == Q.Seq(3) and Q.findIndexL(lambda x: x < 3, s) == Just(1)  #158 (line in Coconut source)
    assert Q.elemIndexL(2, s) == Just(2) and Q.elemIndicesL(1, s) == [1,]  #159 (line in Coconut source)
    assert Q.zip_(s, Q.fromList("abc")) == Q.Seq((3, "a"), (1, "b"), (2, "c"))  #160 (line in Coconut source)
    assert Q.unzip(Q.Seq((1, "a"), (2, "b"))) == (Q.Seq(1, 2), Q.Seq("a", "b"))  #161 (line in Coconut source)
    assert Q.replicate(2, "x") == Q.Seq("x", "x") and Q.iterateN(4, (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), 1) == Q.Seq(1, 2, 4, 8)  #162 (line in Coconut source)
    assert Q.fromFunction(3, (_coconut_complex_partial(_coconut.operator.pow, {1: 2}, 2, ()))) == Q.Seq(0, 1, 4)  #163 (line in Coconut source)
    assert Q.unfoldr(lambda n: Just((n, n - 1)) if n else nothing, 3) == Q.Seq(3, 2, 1)  #164 (line in Coconut source)
# class instances
    assert fmap(str, s) == Q.Seq("3", "1", "2") and sum(s) == 6 and toList(s) == (3, 1, 2)  #166 (line in Coconut source)
    assert traverse(Just, s) == Just(s) and ((_coconut_op_U3e_U3e_U3e_U3d)(s, (lambda x: Q.replicate(x, x)))) == Q.Seq(3, 3, 3, 1, 2, 2)  # type: ignore  #167 (line in Coconut source)
    assert Q.traverseWithIndex(lambda i, x: Just(i + x), s) == Just(Q.Seq(3, 2, 4))  #168 (line in Coconut source)
    assert ((_coconut_op_U3c_U7c_U3e)(Q.empty, s)) == s  # type: ignore  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Sequence)  #131 (line in Coconut source)


def test_IntMap_IntSet() -> None:  #172 (line in Coconut source)
    m = IM.fromList([(2, "b"), (1, "a")])  #173 (line in Coconut source)
    assert IM.toList(m) == [(1, "a"), (2, "b")] and IM.lookup(1, m) == Just("a")  #174 (line in Coconut source)
    assert IS.toList(IS.insert(0, IS.fromList([3, 1]))) == [0, 1, 3]  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_IntMap_IntSet)  #172 (line in Coconut source)


def test_Version() -> None:  #178 (line in Coconut source)
    v = Version([1, 2, 3], ["beta",])  #179 (line in Coconut source)
    assert showVersion(v) == "1.2.3-beta" and showVersion(makeVersion([2, 0])) == "2.0"  #180 (line in Coconut source)
    assert show(v) == 'Version {versionBranch = [1,2,3], versionTags = ["beta"]}'  #181 (line in Coconut source)
    assert read(show(v)) == v  #182 (line in Coconut source)
    assert makeVersion([1, 2]) < makeVersion([1, 10]) and Version([1,], ["a", "b"]) == Version([1,], ["b", "a"])  #183 (line in Coconut source)
    assert readP_to_S((_coconut_op_U3c_U2a)(parseVersion, eof), "10.0.1-rc1") == [(Version([10, 0, 1], ["rc1",]), ""),]  # type: ignore  #184 (line in Coconut source)
    assert [v for v, rest in readP_to_S(parseVersion, "1.2")] == [makeVersion([1,]), makeVersion([1, 2])]  #185 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Version)  #178 (line in Coconut source)
