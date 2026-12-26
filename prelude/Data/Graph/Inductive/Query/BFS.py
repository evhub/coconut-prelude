#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x499ff9da

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../../prelude-source/Data/Graph/Inductive/Query/BFS.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Graph.Inductive.Query.BFS: breadth-first search, which visits nodes in
order of how many edges they are away.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.Data.Graph.Inductive.Graph import Context  #8 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import Edge  #8 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import Gr  #8 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import LEdge  #8 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import LPath  #8 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import Path  #8 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import lsuc_  #8 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import node_  #8 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import out  #8 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import out_  #8 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import suc_  #8 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import toEdge  #8 (line in Coconut source)
from prelude.Data.Graph.Inductive.Internal.RootPath import LRTree  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Graph.Inductive.Internal.RootPath import RTree  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Graph.Inductive.Internal.Thread import breadthFirst  #12 (line in Coconut source)


if TYPE_CHECKING:  #15 (line in Coconut source)
    _Graph = _coconut.TypeAliasType("_Graph", 'Gr[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    _Graph = _coconut_type_alias('_Graph', 'Gr[T.Any, T.Any]', _coconut.globals())  #15 (line in Coconut source)



# The nodes:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #21 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #21 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #21 (line in Coconut source)

def bfsnWith(func: _coconut.typing.Callable[[Context[_coconut_typevar_A_0, _coconut_typevar_B_0]], _coconut_typevar_C_0], vs: _coconut.typing.Iterable[int], g: Gr[_coconut_typevar_A_0, _coconut_typevar_B_0]) -> T.List[_coconut_typevar_C_0]:  #21 (line in Coconut source)
    """
    bfsnWith :: Graph gr => (Context a b -> c) -> [Node] -> gr a b -> [c]
    -- the results of func for vs and the nodes they lead to
    """  #25 (line in Coconut source)
    return [func(c) for _, c in breadthFirst(ident, lambda _, c: suc_(c), vs, g)]  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bfsnWith)  #21 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #29 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #29 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #29 (line in Coconut source)

@_coconut_tco  #32 (line in Coconut source)
def bfsWith(func: _coconut.typing.Callable[[Context[_coconut_typevar_A_1, _coconut_typevar_B_1]], _coconut_typevar_C_1], v: int, g: Gr[_coconut_typevar_A_1, _coconut_typevar_B_1]) -> T.List[_coconut_typevar_C_1]:  #29 (line in Coconut source)
    """
    bfsWith :: Graph gr => (Context a b -> c) -> Node -> gr a b -> [c]
    """  #32 (line in Coconut source)
    return _coconut_tail_call_of(bfsnWith)(func, [v,], g)  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bfsWith)  #29 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def bfsn(vs: _coconut.typing.Iterable[int], g: _Graph) -> T.List[int]:  #36 (line in Coconut source)
    """
    bfsn :: Graph gr => [Node] -> gr a b -> [Node]
    """  #39 (line in Coconut source)
    return _coconut_tail_call_of(bfsnWith)(node_, vs, g)  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bfsn)  #36 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def bfs(v: int, g: _Graph) -> T.List[int]:  #43 (line in Coconut source)
    """
    bfs :: Graph gr => Node -> gr a b -> [Node]
    """  #46 (line in Coconut source)
    return _coconut_tail_call_of(bfsn)([v,], g)  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bfs)  #43 (line in Coconut source)


def leveln(vs: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, int])], g: _Graph) -> T.List[(_coconut.typing.Tuple[int, int])]:  #50 (line in Coconut source)
    """
    leveln :: Graph gr => [(Node, Int)] -> gr a b -> [(Node, Int)]
    -- like level, from several nodes whose depths are given
    """  #54 (line in Coconut source)
    return [s for s, _ in breadthFirst(_coconut.operator.itemgetter((0)), lambda s, c: [(w, s[1] + 1) for w in suc_(c)], vs, g)]  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leveln)  #50 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def level(v: int, g: _Graph) -> T.List[(_coconut.typing.Tuple[int, int])]:  #58 (line in Coconut source)
    """
    level :: Graph gr => Node -> gr a b -> [(Node, Int)]
    -- the nodes with their distances from v
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(leveln)([(v, 0),], g)  #63 (line in Coconut source)


# The edges:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(level)  #58 (line in Coconut source)


def bfen(es: _coconut.typing.Iterable[Edge], g: _Graph) -> T.List[Edge]:  #69 (line in Coconut source)
    """
    bfen :: Graph gr => [Edge] -> gr a b -> [Edge]
    -- like bfe, from the nodes that some edges lead to
    """  #73 (line in Coconut source)
    return [s for s, _ in breadthFirst(_coconut.operator.itemgetter((1)), lambda _, c: map(toEdge, out_(c)), es, g)]  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bfen)  #69 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def bfe(v: int, g: _Graph) -> T.List[Edge]:  #77 (line in Coconut source)
    """
    bfe :: Graph gr => Node -> gr a b -> [Edge]
    -- the edges that nodes are first reached by, starting with (v, v)
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(bfen)([(v, v),], g)  #82 (line in Coconut source)


# The paths, as nested pairs (last, (..., (first, None))) whose ends are shared:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bfe)  #77 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #88 (line in Coconut source)

def _path(p: T.Any) -> T.List[_coconut_typevar_A_2]:  #88 (line in Coconut source)
    return (list)(unfold(ident, p))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path)  #88 (line in Coconut source)


def _bft(v: int, g: _Graph) -> _coconut.typing.Iterable[T.Any]:  #91 (line in Coconut source)
    return (  #92 (line in Coconut source)
        p  #93 (line in Coconut source)
        for p,  #94 (line in Coconut source)
        _ in breadthFirst(_coconut.operator.itemgetter((0)), lambda p, c: ((w, p) for w in suc_(c)), [(v, None),], g))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bft)  #91 (line in Coconut source)


def bft(v: int, g: _Graph) -> RTree:  #99 (line in Coconut source)
    """
    bft :: Graph gr => Node -> gr a b -> RTree
    -- the paths of fewest edges from each node back to v
    """  #103 (line in Coconut source)
    return [_path(p) for p in _bft(v, g)]  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bft)  #99 (line in Coconut source)


def esp(s: int, t: int, g: _Graph) -> Path:  #107 (line in Coconut source)
    """
    esp :: Graph gr => Node -> Node -> gr a b -> Path
    -- the path of fewest edges from s to t, or [] if there's none
    """  #111 (line in Coconut source)
    return next((_path(p) for p in _bft(s, g) if p[0] == t), [])[::-1]  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(esp)  #107 (line in Coconut source)


_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #115 (line in Coconut source)

def _lbft(v: int, g: Gr[T.Any, _coconut_typevar_B_2], keep: _coconut.typing.Callable[[LEdge[_coconut_typevar_B_2]], bool]) -> _coconut.typing.Iterable[T.Any]:  #115 (line in Coconut source)
    """The paths of labeled nodes to v along the edges that satisfy keep."""  #116 (line in Coconut source)
    first = next((l for _, _, l in out(g, v)), None)  #117 (line in Coconut source)
    following = lambda p, c: (((w, l), p) for w, l in lsuc_(c) if keep((c[1], w, l)))  #118 (line in Coconut source)
    return (p for p, _ in breadthFirst(lambda p: p[0][0], following, [((v, first), None),], g))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lbft)  #115 (line in Coconut source)


_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #122 (line in Coconut source)

def lbft(v: int, g: Gr[T.Any, _coconut_typevar_B_3]) -> LRTree[_coconut_typevar_B_3]:  #122 (line in Coconut source)
    """
    lbft :: Graph gr => Node -> gr a b -> LRTree b
    -- like bft, with each node labeled with that of the edge to it (which for
    --  v doesn't mean anything)
    """  #127 (line in Coconut source)
    return [LPath(_path(p)) for p in _lbft(v, g, const(True))] if out(g, v) else [LPath([]),]  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lbft)  #122 (line in Coconut source)


_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #131 (line in Coconut source)

@_coconut_tco  #135 (line in Coconut source)
def lesp(s: int, t: int, g: Gr[T.Any, _coconut_typevar_B_4]) -> LPath[_coconut_typevar_B_4]:  #131 (line in Coconut source)
    """
    lesp :: Graph gr => Node -> Node -> gr a b -> LPath b
    -- like esp, with labels
    """  #135 (line in Coconut source)
    if out(g, s):  #136 (line in Coconut source)
        return _coconut_tail_call_of(_lesp)(s, t, g, const(True))  #136 (line in Coconut source)
    return _coconut_tail_call_of(LPath)([])  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lesp)  #131 (line in Coconut source)


_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #139 (line in Coconut source)

@_coconut_tco  #140 (line in Coconut source)
def _lesp(s: int, t: int, g: Gr[T.Any, _coconut_typevar_B_5], keep: _coconut.typing.Callable[[LEdge[_coconut_typevar_B_5]], bool]) -> LPath[_coconut_typevar_B_5]:  #139 (line in Coconut source)
    return _coconut_tail_call_of(LPath)(next((_path(p) for p in _lbft(s, g, keep) if p[0][0] == t), [])[::-1])  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lesp)  #139 (line in Coconut source)


__all__ = [  #143 (line in Coconut source)
    "RTree",  #144 (line in Coconut source)
    "LRTree",  #145 (line in Coconut source)
    "bfsnWith",  #146 (line in Coconut source)
    "bfsWith",  #147 (line in Coconut source)
    "bfsn",  #148 (line in Coconut source)
    "bfs",  #149 (line in Coconut source)
    "leveln",  #150 (line in Coconut source)
    "level",  #151 (line in Coconut source)
    "bfen",  #152 (line in Coconut source)
    "bfe",  #153 (line in Coconut source)
    "bft",  #154 (line in Coconut source)
    "esp",  #155 (line in Coconut source)
    "lbft",  #156 (line in Coconut source)
    "lesp"]  #157 (line in Coconut source)
