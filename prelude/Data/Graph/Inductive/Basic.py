#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x62ac0460

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Data/Graph/Inductive/Basic.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Graph.Inductive.Basic: basic operations on inductive graphs.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.types import Maybe  #7 (line in Coconut source)
from prelude.base.types import Unit  #7 (line in Coconut source)
from prelude.base.foldable import foldr  #8 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import Context  #9 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import Gr  #9 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import LEdge  #9 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import _decompose  #9 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import edges  #9 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import labEdges  #9 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import labNodes  #9 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import mkGraph  #9 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import nemap  #9 (line in Coconut source)
from prelude.Data.Graph.Inductive.Internal.Thread import depthFirst  #12 (line in Coconut source)
from prelude.Data.Tree import Node  #13 (line in Coconut source)
from prelude.Data.Tree import flatten  #13 (line in Coconut source)
from prelude.Data.Tree import postorder as _postorder  #13 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #16 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #16 (line in Coconut source)

@_coconut_tco  #20 (line in Coconut source)
def grev(g: Gr[_coconut_typevar_A_0, _coconut_typevar_B_0]) -> Gr[_coconut_typevar_A_0, _coconut_typevar_B_0]:  #16 (line in Coconut source)
    """
    grev :: DynGraph gr => gr a b -> gr a b
    -- turns every edge around
    """  #20 (line in Coconut source)
    return _coconut_tail_call_of(mkGraph)(labNodes(g), [(w, v, l) for v, w, l in labEdges(g)])  #21 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(grev)  #16 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #24 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #24 (line in Coconut source)

@_coconut_tco  #28 (line in Coconut source)
def undir(g: Gr[_coconut_typevar_A_1, _coconut_typevar_B_1]) -> Gr[_coconut_typevar_A_1, _coconut_typevar_B_1]:  #24 (line in Coconut source)
    """
    undir :: (Eq b, DynGraph gr) => gr a b -> gr a b
    -- makes every edge go both ways (once for each different label)
    """  #28 (line in Coconut source)
    return _coconut_tail_call_of(mkGraph)(  #29 (line in Coconut source)
        labNodes(g),  #30 (line in Coconut source)
        _distinct([d for v, w, l in labEdges(g) for d in ((v, w, l), (w, v, l))]))  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(undir)  #24 (line in Coconut source)


_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #35 (line in Coconut source)
# (labels might not be hashable)
def _distinct(es: T.List[LEdge[_coconut_typevar_B_2]]) -> T.List[LEdge[_coconut_typevar_B_2]]:  #35 (line in Coconut source)

    _coconut_where_by_nodes_0: T.Any = collectby(_coconut.operator.itemgetter((_coconut.slice(None, 2))), es, value_func=_coconut.operator.itemgetter((2)))  #43 (line in Coconut source)


    return [  #37 (line in Coconut source)
        (v, w, l)  #38 (line in Coconut source)
        for (v, w), ls in _coconut_where_by_nodes_0.items()  #39 (line in Coconut source)
        for i, l in enumerate(ls)  #40 (line in Coconut source)
        if l not in ls[:i]]  #41 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_distinct)  #35 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def unlab(g: Gr[T.Any, T.Any]) -> Gr[Unit, Unit]:  #46 (line in Coconut source)
    """
    unlab :: DynGraph gr => gr a b -> gr () ()
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(nemap)(const(()), const(()), g)  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unlab)  #46 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #53 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #53 (line in Coconut source)

def gsel(pred: _coconut.typing.Callable[[Context[_coconut_typevar_A_2, _coconut_typevar_B_3]], bool], g: Gr[_coconut_typevar_A_2, _coconut_typevar_B_3]) -> T.List[Context[_coconut_typevar_A_2, _coconut_typevar_B_3]]:  #53 (line in Coconut source)
    """
    gsel :: Graph gr => (Context a b -> Bool) -> gr a b -> [Context a b]
    -- the contexts that satisfy pred, as the graph is taken apart
    """  #57 (line in Coconut source)
    return [c for c in _decompose(g) if pred(c)]  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gsel)  #53 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #61 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #61 (line in Coconut source)

@_coconut_tco  #64 (line in Coconut source)
def efilter(pred: _coconut.typing.Callable[[LEdge[_coconut_typevar_B_4]], bool], g: Gr[_coconut_typevar_A_3, _coconut_typevar_B_4]) -> Gr[_coconut_typevar_A_3, _coconut_typevar_B_4]:  #61 (line in Coconut source)
    """
    efilter :: DynGraph gr => (LEdge b -> Bool) -> gr a b -> gr a b
    """  #64 (line in Coconut source)
    # (reversed, so that the edges stay in the same order)
    return _coconut_tail_call_of(mkGraph)(labNodes(g), [e for e in labEdges(g)[::-1] if pred(e)])  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(efilter)  #61 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #69 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #69 (line in Coconut source)

@_coconut_tco  #73 (line in Coconut source)
def elfilter(pred: _coconut.typing.Callable[[_coconut_typevar_B_5], bool], g: Gr[_coconut_typevar_A_4, _coconut_typevar_B_5]) -> Gr[_coconut_typevar_A_4, _coconut_typevar_B_5]:  #69 (line in Coconut source)
    """
    elfilter :: DynGraph gr => (b -> Bool) -> gr a b -> gr a b
    -- filters the edges by their labels
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(efilter)(lambda e: pred(e[2]), g)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elfilter)  #69 (line in Coconut source)


def hasLoop(g: Gr[T.Any, T.Any]) -> bool:  #77 (line in Coconut source)
    """
    hasLoop :: Graph gr => gr a b -> Bool
    -- whether there's an edge from a node to itself
    """  #81 (line in Coconut source)
    return any((v == w for v, w in edges(g)))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasLoop)  #77 (line in Coconut source)


def isSimple(g: Gr[T.Any, T.Any]) -> bool:  #85 (line in Coconut source)
    """
    isSimple :: Graph gr => gr a b -> Bool
    isSimple = not . hasLoop
    """  #89 (line in Coconut source)
    return not hasLoop(g)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSimple)  #85 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #93 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #93 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #93 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #93 (line in Coconut source)

@_coconut_tco  #106 (line in Coconut source)
def gfold(  #93 (line in Coconut source)
    direction: _coconut.typing.Callable[[Context[_coconut_typevar_A_5, _coconut_typevar_B_6]], _coconut.typing.Iterable[int]],  #94 (line in Coconut source)
    depth: _coconut.typing.Callable[[Context[_coconut_typevar_A_5, _coconut_typevar_B_6], _coconut_typevar_C_0], _coconut_typevar_D_0],  #95 (line in Coconut source)
    breadth: (_coconut.typing.Tuple[_coconut.typing.Callable[[Maybe[_coconut_typevar_D_0], _coconut_typevar_C_0], _coconut_typevar_C_0], _coconut_typevar_C_0]),  #96 (line in Coconut source)
    vs: _coconut.typing.Iterable[int],  #97 (line in Coconut source)
    g: Gr[_coconut_typevar_A_5, _coconut_typevar_B_6]) -> _coconut_typevar_C_0:  #98 (line in Coconut source)
    """
    gfold :: Graph gr => (Context a b -> [Node]) -> (Context a b -> c -> d)
        -> (Maybe d -> c -> c, c) -> [Node] -> gr a b -> c
    -- a depth-first fold from the nodes vs: direction gives the nodes to go
    --  to from each one, depth combines it with the result for those, and
    --  breadth folds the results for a list of nodes
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(depthFirst)(direction, depth, _coconut_partial(foldr, breadth[0], breadth[1]), vs, g)  #107 (line in Coconut source)


# Trees:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gfold)  #93 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #113 (line in Coconut source)

def postorder(tree: Node[_coconut_typevar_A_6]) -> T.List[_coconut_typevar_A_6]:  #113 (line in Coconut source)
    """
    postorder :: Tree a -> [a]
    """  #116 (line in Coconut source)
    return [t.rootLabel for t in _postorder(tree)]  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postorder)  #113 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #120 (line in Coconut source)

def postorderF(trees: _coconut.typing.Iterable[Node[_coconut_typevar_A_7]]) -> T.List[_coconut_typevar_A_7]:  #120 (line in Coconut source)
    """
    postorderF :: [Tree a] -> [a]
    """  #123 (line in Coconut source)
    return [x for tree in trees for x in postorder(tree)]  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postorderF)  #120 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #127 (line in Coconut source)

@_coconut_tco  #130 (line in Coconut source)
def preorder(tree: Node[_coconut_typevar_A_8]) -> T.List[_coconut_typevar_A_8]:  #127 (line in Coconut source)
    """
    preorder :: Tree a -> [a]
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(flatten)(tree)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preorder)  #127 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #134 (line in Coconut source)

def preorderF(trees: _coconut.typing.Iterable[Node[_coconut_typevar_A_9]]) -> T.List[_coconut_typevar_A_9]:  #134 (line in Coconut source)
    """
    preorderF :: [Tree a] -> [a]
    """  #137 (line in Coconut source)
    return [x for tree in trees for x in preorder(tree)]  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preorderF)  #134 (line in Coconut source)


__all__ = [  #141 (line in Coconut source)
    "grev",  #142 (line in Coconut source)
    "undir",  #143 (line in Coconut source)
    "unlab",  #144 (line in Coconut source)
    "gsel",  #145 (line in Coconut source)
    "efilter",  #146 (line in Coconut source)
    "elfilter",  #147 (line in Coconut source)
    "hasLoop",  #148 (line in Coconut source)
    "isSimple",  #149 (line in Coconut source)
    "gfold",  #150 (line in Coconut source)
    "postorder",  #151 (line in Coconut source)
    "postorderF",  #152 (line in Coconut source)
    "preorder",  #153 (line in Coconut source)
    "preorderF"]  #154 (line in Coconut source)
