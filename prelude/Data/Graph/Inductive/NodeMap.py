#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa0eb9209

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../../../prelude-source/Data/Graph/Inductive/NodeMap.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Graph.Inductive.NodeMap: making graphs from the labels of their nodes,
with a NodeMap to keep track of which node has which label.

    g, _ = mkMapGraph(["a", "b", "c"], [("a", "b", 1), ("b", "c", 2)])

There's also a monad with a NodeMap and a graph as its state:

    @do
    async def build():
        await insMapNodesM(["a", "b"])
        return insMapEdgeM(("a", "b", 1))

    g = run_(empty, build())
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #17 (line in Coconut source)

from prelude.base.classes import bind  #19 (line in Coconut source)
from prelude.base.classes import fmap  #19 (line in Coconut source)
from prelude.base.foldable import traverse  #20 (line in Coconut source)
from prelude.base.types import Maybe  #21 (line in Coconut source)
from prelude.base.types import Just  #21 (line in Coconut source)
from prelude.base.types import Nothing  #21 (line in Coconut source)
from prelude.base.types import Unit  #21 (line in Coconut source)
from prelude.base.types import error  #21 (line in Coconut source)
from prelude.base.types import nothing  #21 (line in Coconut source)
from prelude.Control.Monad.State import State  #22 (line in Coconut source)
from prelude.Control.Monad.State import get  #22 (line in Coconut source)
from prelude.Control.Monad.State import put  #22 (line in Coconut source)
from prelude.Control.Monad.State import runState  #22 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import Edge  #23 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import Gr  #23 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import LEdge  #23 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import LNode  #23 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import delEdges  #23 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import delNodes  #23 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import insEdges  #23 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import insNodes  #23 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import labNodes  #23 (line in Coconut source)
from prelude.Data.Graph.Inductive.Graph import mkGraph  #23 (line in Coconut source)
from prelude.Data.Map import insert as _insert  #26 (line in Coconut source)
from prelude.Data.Map import lookup as _lookup  #26 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #29 (line in Coconut source)
if TYPE_CHECKING:  #29 (line in Coconut source)
    class _coconut_data_fields_NodeMap(_coconut.typing.Tuple['T.Mapping[_coconut_typevar_A_0, int]', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #29 (line in Coconut source)
        __match_args__ = ('map', 'key')  #29 (line in Coconut source)
        def __new__(cls, map: 'T.Mapping[_coconut_typevar_A_0, int]', key: 'int'):  #29 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #29 (line in Coconut source)
        @_coconut.property  #29 (line in Coconut source)
        def map(self) -> 'T.Mapping[_coconut_typevar_A_0, int]':  #29 (line in Coconut source)
            raise _coconut.NotImplementedError()  #29 (line in Coconut source)
        @_coconut.property  #29 (line in Coconut source)
        def key(self) -> 'int':  #29 (line in Coconut source)
            raise _coconut.NotImplementedError()  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    class _coconut_data_fields_NodeMap(_coconut.typing.NamedTuple("NodeMap", [("map", 'T.Mapping[_coconut_typevar_A_0, int]'), ("key", 'int')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #29 (line in Coconut source)
        __slots__ = ()  #29 (line in Coconut source)
class NodeMap(_coconut_data_fields_NodeMap[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #29 (line in Coconut source)
    """
    data NodeMap a = NodeMap {map :: Map a Node, key :: Int}
    -- key is the next new node
    """  #33 (line in Coconut source)


#: type NodeMapM a b g r = State (NodeMap a, g a b) r
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('map', 'key')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        map: T.Mapping[_coconut_typevar_A_0, int]  #29 (line in Coconut source)
        key: int  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (map, key,) = _coconut.data_field_getters(2)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('map', 'key'))  #29 (line in Coconut source)

_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #37 (line in Coconut source)
if TYPE_CHECKING:  #37 (line in Coconut source)
    NodeMapM = _coconut.TypeAliasType("NodeMapM", 'State[T.Any, _coconut_typevar_R_0]', type_params=(_coconut_typevar_R_0,))  # type: _coconut.typing.TypeAlias  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    NodeMapM = _coconut_type_alias('NodeMapM', 'State[T.Any, _coconut_typevar_R_0]', _coconut.globals(), None, None, (_coconut_typevar_R_0,))  #37 (line in Coconut source)



#: new :: NodeMap a
new: NodeMap[T.Any] = NodeMap(_coconut_frozendict(), 0)  #41 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #41 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #44 (line in Coconut source)

def fromGraph(g: Gr[_coconut_typevar_A_1, T.Any]) -> NodeMap[_coconut_typevar_A_1]:  #44 (line in Coconut source)
    """
    fromGraph :: (Ord a, Graph g) => g a b -> NodeMap a
    -- if several nodes have the same label, it stands for the first
    """  #48 (line in Coconut source)
    return NodeMap(  #49 (line in Coconut source)
        frozendict([(l, v) for v, l in labNodes(g)[::-1]]),  #50 (line in Coconut source)
        max((v for v, _ in labNodes(g)), default=-1) + 1)  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromGraph)  #44 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #55 (line in Coconut source)

def memberNode(x: _coconut_typevar_A_2, m: NodeMap[_coconut_typevar_A_2]) -> bool:  #55 (line in Coconut source)
    """
    memberNode :: Ord a => a -> NodeMap a -> Bool
    """  #58 (line in Coconut source)
    return x in m.map  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(memberNode)  #55 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #62 (line in Coconut source)

@_coconut_tco  #62 (line in Coconut source)
def lookupNode(x: _coconut_typevar_A_3, m: NodeMap[_coconut_typevar_A_3]) -> Maybe[int]:  #62 (line in Coconut source)
    """
    lookupNode :: Ord a => a -> NodeMap a -> Maybe Node
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(_lookup)(x, m.map)  #66 (line in Coconut source)


# Making nodes and edges:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupNode)  #62 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #72 (line in Coconut source)

def mkLookupNode(m: NodeMap[_coconut_typevar_A_4], x: _coconut_typevar_A_4) -> (_coconut.typing.Tuple[bool, LNode[_coconut_typevar_A_4], NodeMap[_coconut_typevar_A_4]]):  #72 (line in Coconut source)
    """
    mkLookupNode :: Ord a => NodeMap a -> a -> (Bool, LNode a, NodeMap a)
    -- like mkNode, with whether the label already had a node
    """  #76 (line in Coconut source)
    return (  #77 (line in Coconut source)
        (True, (m.map[x], x), m)  #78 (line in Coconut source)
        if x in m.map  #79 (line in Coconut source)
        else (False, (m.key, x), NodeMap(_insert(x, m.key, m.map), m.key + 1)))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkLookupNode)  #72 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #84 (line in Coconut source)

def mkNode(m: NodeMap[_coconut_typevar_A_5], x: _coconut_typevar_A_5) -> (_coconut.typing.Tuple[LNode[_coconut_typevar_A_5], NodeMap[_coconut_typevar_A_5]]):  #84 (line in Coconut source)
    """
    mkNode :: Ord a => NodeMap a -> a -> (LNode a, NodeMap a)
    -- the node with a label, which is a new one if there's none
    """  #88 (line in Coconut source)
    return mkLookupNode(m, x)[1:]  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkNode)  #84 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #92 (line in Coconut source)

def mkNode_(m: NodeMap[_coconut_typevar_A_6], x: _coconut_typevar_A_6) -> LNode[_coconut_typevar_A_6]:  #92 (line in Coconut source)
    """
    mkNode_ :: Ord a => NodeMap a -> a -> LNode a
    """  #95 (line in Coconut source)
    return mkNode(m, x)[0]  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkNode_)  #92 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #99 (line in Coconut source)

def mkNodes(m: NodeMap[_coconut_typevar_A_7], xs: _coconut.typing.Iterable[_coconut_typevar_A_7]) -> (_coconut.typing.Tuple[T.List[LNode[_coconut_typevar_A_7]], NodeMap[_coconut_typevar_A_7]]):  #99 (line in Coconut source)
    """
    mkNodes :: Ord a => NodeMap a -> [a] -> ([LNode a], NodeMap a)
    """  #102 (line in Coconut source)
    _coconut_where_labels_0 = list(xs)  #104 (line in Coconut source)
    _coconut_where_fresh_0 = [x for x in dict.fromkeys(_coconut_where_labels_0) if x not in m.map]  #105 (line in Coconut source)
    _coconut_where_known_0 = frozendict(  #106 (line in Coconut source)
        [*m.map.items(), *((x, m.key + i) for i, x in enumerate(_coconut_where_fresh_0))])  #107 (line in Coconut source)


    return ([(_coconut_where_known_0[x], x) for x in _coconut_where_labels_0], NodeMap(_coconut_where_known_0, m.key + len(_coconut_where_fresh_0)))  #103 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkNodes)  #99 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #111 (line in Coconut source)

def mkNodes_(m: NodeMap[_coconut_typevar_A_8], xs: _coconut.typing.Iterable[_coconut_typevar_A_8]) -> T.List[LNode[_coconut_typevar_A_8]]:  #111 (line in Coconut source)
    """
    mkNodes_ :: Ord a => NodeMap a -> [a] -> [LNode a]
    """  #114 (line in Coconut source)
    return mkNodes(m, xs)[0]  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkNodes_)  #111 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #118 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #118 (line in Coconut source)

@_coconut_tco  #118 (line in Coconut source)
def mkEdge(m: NodeMap[_coconut_typevar_A_9], edge: (_coconut.typing.Tuple[_coconut_typevar_A_9, _coconut_typevar_A_9, _coconut_typevar_B_0])) -> Maybe[LEdge[_coconut_typevar_B_0]]:  #118 (line in Coconut source)
    """
    mkEdge :: Ord a => NodeMap a -> (a, a, b) -> Maybe (LEdge b)
    -- the edge between the nodes with some labels, if there are any
    """  #122 (line in Coconut source)
    _coconut_where_x_0, _coconut_where_y_0, _coconut_where_l_0 = edge  #124 (line in Coconut source)


    if _coconut_where_x_0 in m.map and _coconut_where_y_0 in m.map:  #123 (line in Coconut source)
        return _coconut_tail_call_of(Just)((m.map[_coconut_where_x_0], m.map[_coconut_where_y_0], _coconut_where_l_0))  #123 (line in Coconut source)
    return nothing  #123 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkEdge)  #118 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #127 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #127 (line in Coconut source)

@_coconut_tco  #127 (line in Coconut source)
def mkEdges(m: NodeMap[_coconut_typevar_A_10], es: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_10, _coconut_typevar_A_10, _coconut_typevar_B_1])]) -> Maybe[T.List[LEdge[_coconut_typevar_B_1]]]:  #127 (line in Coconut source)
    """
    mkEdges :: Ord a => NodeMap a -> [(a, a, b)] -> Maybe [LEdge b]
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(traverse)(_coconut_partial(mkEdge, m), list(es))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkEdges)  #127 (line in Coconut source)


_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #134 (line in Coconut source)

@_coconut_tco  #134 (line in Coconut source)
def _edges(name: str, m: NodeMap[T.Any], es: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any, _coconut_typevar_B_2])]) -> T.List[LEdge[_coconut_typevar_B_2]]:  #134 (line in Coconut source)
    _coconut_case_match_to_0 = mkEdges(m, es)  #135 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #136 (line in Coconut source)
    if TYPE_CHECKING:  #136 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #136 (line in Coconut source)
        _coconut_match_set_name_edges = _coconut_sentinel  #136 (line in Coconut source)
        edges = _coconut_sentinel  #136 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #136 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #136 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #136 (line in Coconut source)
            _coconut_match_set_name_edges = _coconut_match_temp_0[0]  #136 (line in Coconut source)
            _coconut_case_match_check_0 = True  #136 (line in Coconut source)
    if _coconut_case_match_check_0:  #136 (line in Coconut source)
        edges = _coconut_match_set_name_edges  #136 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #136 (line in Coconut source)
        return edges  #137 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #138 (line in Coconut source)
        if TYPE_CHECKING:  #138 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #138 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #138 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #138 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #138 (line in Coconut source)
                _coconut_case_match_check_0 = True  #138 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #138 (line in Coconut source)
            return _coconut_tail_call_of(error)(f"{name}: invalid edge")  #139 (line in Coconut source)


# Changing graphs:


    if _coconut_case_match_check_0 is False:  #135 (line in Coconut source)
        if TYPE_CHECKING:  #135 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #135 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #135 (line in Coconut source)
                _coconut.match_already_handled()  #135 (line in Coconut source)
            else:  #135 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #135 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #135 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_edges)  #134 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #145 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #145 (line in Coconut source)

def insMapLookupNode(m: NodeMap[_coconut_typevar_A_11], x: _coconut_typevar_A_11, g: Gr[_coconut_typevar_A_11, _coconut_typevar_B_3]) -> (_coconut.typing.Tuple[bool, Gr[_coconut_typevar_A_11, _coconut_typevar_B_3], NodeMap[_coconut_typevar_A_11], LNode[_coconut_typevar_A_11]]):  #145 (line in Coconut source)
    """
    insMapLookupNode :: (Ord a, DynGraph g) => NodeMap a -> a -> g a b -> (Bool, g a b, NodeMap a, LNode a)
    -- like insMapNode, with whether the label already had a node
    """  #149 (line in Coconut source)
    _coconut_where_known_1, _coconut_where_node_0, _coconut_where_after_0 = mkLookupNode(m, x)  #151 (line in Coconut source)


    return (_coconut_where_known_1, insNodes([_coconut_where_node_0,], g), _coconut_where_after_0, _coconut_where_node_0)  #150 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(insMapLookupNode)  #145 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #154 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #154 (line in Coconut source)

def insMapNode(m: NodeMap[_coconut_typevar_A_12], x: _coconut_typevar_A_12, g: Gr[_coconut_typevar_A_12, _coconut_typevar_B_4]) -> (_coconut.typing.Tuple[Gr[_coconut_typevar_A_12, _coconut_typevar_B_4], NodeMap[_coconut_typevar_A_12], LNode[_coconut_typevar_A_12]]):  #154 (line in Coconut source)
    """
    insMapNode :: (Ord a, DynGraph g) => NodeMap a -> a -> g a b -> (g a b, NodeMap a, LNode a)
    """  #157 (line in Coconut source)
    return insMapLookupNode(m, x, g)[1:]  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insMapNode)  #154 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #161 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #161 (line in Coconut source)

def insMapNode_(m: NodeMap[_coconut_typevar_A_13], x: _coconut_typevar_A_13, g: Gr[_coconut_typevar_A_13, _coconut_typevar_B_5]) -> Gr[_coconut_typevar_A_13, _coconut_typevar_B_5]:  #161 (line in Coconut source)
    """
    insMapNode_ :: (Ord a, DynGraph g) => NodeMap a -> a -> g a b -> g a b
    """  #164 (line in Coconut source)
    return insMapNode(m, x, g)[0]  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insMapNode_)  #161 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #168 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #168 (line in Coconut source)

def insMapNodes(m: NodeMap[_coconut_typevar_A_14], xs: _coconut.typing.Iterable[_coconut_typevar_A_14], g: Gr[_coconut_typevar_A_14, _coconut_typevar_B_6]) -> (_coconut.typing.Tuple[Gr[_coconut_typevar_A_14, _coconut_typevar_B_6], NodeMap[_coconut_typevar_A_14], T.List[LNode[_coconut_typevar_A_14]]]):  #168 (line in Coconut source)
    """
    insMapNodes :: (Ord a, DynGraph g) => NodeMap a -> [a] -> g a b -> (g a b, NodeMap a, [LNode a])
    """  #171 (line in Coconut source)
    _coconut_where_ns_0, _coconut_where_after_1 = mkNodes(m, xs)  #173 (line in Coconut source)


    return (insNodes(_coconut_where_ns_0, g), _coconut_where_after_1, _coconut_where_ns_0)  #172 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(insMapNodes)  #168 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #176 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #176 (line in Coconut source)

def insMapNodes_(m: NodeMap[_coconut_typevar_A_15], xs: _coconut.typing.Iterable[_coconut_typevar_A_15], g: Gr[_coconut_typevar_A_15, _coconut_typevar_B_7]) -> Gr[_coconut_typevar_A_15, _coconut_typevar_B_7]:  #176 (line in Coconut source)
    """
    insMapNodes_ :: (Ord a, DynGraph g) => NodeMap a -> [a] -> g a b -> g a b
    """  #179 (line in Coconut source)
    return insMapNodes(m, xs, g)[0]  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insMapNodes_)  #176 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #183 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #183 (line in Coconut source)

@_coconut_tco  #183 (line in Coconut source)
def insMapEdge(m: NodeMap[_coconut_typevar_A_16], edge: (_coconut.typing.Tuple[_coconut_typevar_A_16, _coconut_typevar_A_16, _coconut_typevar_B_8]), g: Gr[_coconut_typevar_A_16, _coconut_typevar_B_8]) -> Gr[_coconut_typevar_A_16, _coconut_typevar_B_8]:  #183 (line in Coconut source)
    """
    insMapEdge :: (Ord a, DynGraph g) => NodeMap a -> (a, a, b) -> g a b -> g a b
    -- an error if there's no node with one of the labels
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(insEdges)(_edges("insMapEdge", m, [edge,]), g)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insMapEdge)  #183 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #191 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #191 (line in Coconut source)

@_coconut_tco  #191 (line in Coconut source)
def insMapEdges(m: NodeMap[_coconut_typevar_A_17], es: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_17, _coconut_typevar_A_17, _coconut_typevar_B_9])], g: Gr[_coconut_typevar_A_17, _coconut_typevar_B_9]) -> Gr[_coconut_typevar_A_17, _coconut_typevar_B_9]:  #191 (line in Coconut source)
    """
    insMapEdges :: (Ord a, DynGraph g) => NodeMap a -> [(a, a, b)] -> g a b -> g a b
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(insEdges)(_edges("insMapEdges", m, es), g)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insMapEdges)  #191 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #198 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #198 (line in Coconut source)

@_coconut_tco  #198 (line in Coconut source)
def delMapNode(m: NodeMap[_coconut_typevar_A_18], x: _coconut_typevar_A_18, g: Gr[_coconut_typevar_A_18, _coconut_typevar_B_10]) -> Gr[_coconut_typevar_A_18, _coconut_typevar_B_10]:  #198 (line in Coconut source)
    """
    delMapNode :: (Ord a, DynGraph g) => NodeMap a -> a -> g a b -> g a b
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(delMapNodes)(m, [x,], g)  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delMapNode)  #198 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #205 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #205 (line in Coconut source)

@_coconut_tco  #205 (line in Coconut source)
def delMapNodes(m: NodeMap[_coconut_typevar_A_19], xs: _coconut.typing.Iterable[_coconut_typevar_A_19], g: Gr[_coconut_typevar_A_19, _coconut_typevar_B_11]) -> Gr[_coconut_typevar_A_19, _coconut_typevar_B_11]:  #205 (line in Coconut source)
    """
    delMapNodes :: (Ord a, DynGraph g) => NodeMap a -> [a] -> g a b -> g a b
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(delNodes)([v for v, _ in mkNodes_(m, xs)], g)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delMapNodes)  #205 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #212 (line in Coconut source)
_coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #212 (line in Coconut source)

@_coconut_tco  #212 (line in Coconut source)
def delMapEdge(m: NodeMap[_coconut_typevar_A_20], edge: (_coconut.typing.Tuple[_coconut_typevar_A_20, _coconut_typevar_A_20]), g: Gr[_coconut_typevar_A_20, _coconut_typevar_B_12]) -> Gr[_coconut_typevar_A_20, _coconut_typevar_B_12]:  #212 (line in Coconut source)
    """
    delMapEdge :: (Ord a, DynGraph g) => NodeMap a -> (a, a) -> g a b -> g a b
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(delEdges)(_unlabeled("delMapEdge", m, [edge,]), g)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delMapEdge)  #212 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #219 (line in Coconut source)
_coconut_typevar_B_13 = _coconut.typing.TypeVar("_coconut_typevar_B_13", infer_variance=True)  #219 (line in Coconut source)

@_coconut_tco  #219 (line in Coconut source)
def delMapEdges(m: NodeMap[_coconut_typevar_A_21], es: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_21, _coconut_typevar_A_21])], g: Gr[_coconut_typevar_A_21, _coconut_typevar_B_13]) -> Gr[_coconut_typevar_A_21, _coconut_typevar_B_13]:  #219 (line in Coconut source)
    """
    delMapEdges :: (Ord a, DynGraph g) => NodeMap a -> [(a, a)] -> g a b -> g a b
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(delEdges)(_unlabeled("delMapEdges", m, es), g)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delMapEdges)  #219 (line in Coconut source)


def _unlabeled(name: str, m: NodeMap[T.Any], es: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> T.List[Edge]:  #226 (line in Coconut source)
    return [(v, w) for v, w, _ in _edges(name, m, ((x, y, ()) for x, y in es))]  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unlabeled)  #226 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #230 (line in Coconut source)
_coconut_typevar_B_14 = _coconut.typing.TypeVar("_coconut_typevar_B_14", infer_variance=True)  #230 (line in Coconut source)

def mkMapGraph(xs: _coconut.typing.Iterable[_coconut_typevar_A_22], es: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_22, _coconut_typevar_A_22, _coconut_typevar_B_14])]) -> (_coconut.typing.Tuple[Gr[_coconut_typevar_A_22, _coconut_typevar_B_14], NodeMap[_coconut_typevar_A_22]]):  #230 (line in Coconut source)
    """
    mkMapGraph :: (Ord a, DynGraph g) => [a] -> [(a, a, b)] -> (g a b, NodeMap a)
    -- a graph from the labels of its nodes and edges between those
    """  #234 (line in Coconut source)
    _coconut_where_ns_1, _coconut_where_m_0 = mkNodes(new, xs)  #236 (line in Coconut source)


# In a monad:


    return (mkGraph(dict(_coconut_where_ns_1).items(), _edges("mkMapGraph", _coconut_where_m_0, es)), _coconut_where_m_0)  #235 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkMapGraph)  #230 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #242 (line in Coconut source)
_coconut_typevar_B_15 = _coconut.typing.TypeVar("_coconut_typevar_B_15", infer_variance=True)  #242 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #242 (line in Coconut source)

@_coconut_tco  #242 (line in Coconut source)
def run(g: Gr[_coconut_typevar_A_23, _coconut_typevar_B_15], m: NodeMapM[_coconut_typevar_R_1]) -> (_coconut.typing.Tuple[_coconut_typevar_R_1, (_coconut.typing.Tuple[NodeMap[_coconut_typevar_A_23], Gr[_coconut_typevar_A_23, _coconut_typevar_B_15]])]):  #242 (line in Coconut source)
    """
    run :: (DynGraph g, Ord a) => g a b -> NodeMapM a b g r -> (r, (NodeMap a, g a b))
    """  #245 (line in Coconut source)
    return _coconut_tail_call_of(runState)(m, (fromGraph(g), g))  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #242 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #249 (line in Coconut source)
_coconut_typevar_B_16 = _coconut.typing.TypeVar("_coconut_typevar_B_16", infer_variance=True)  #249 (line in Coconut source)

def run_(g: Gr[_coconut_typevar_A_24, _coconut_typevar_B_16], m: NodeMapM[T.Any]) -> Gr[_coconut_typevar_A_24, _coconut_typevar_B_16]:  #249 (line in Coconut source)
    """
    run_ :: (DynGraph g, Ord a) => g a b -> NodeMapM a b g r -> g a b
    """  #252 (line in Coconut source)
    return run(g, m)[1][1]  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run_)  #249 (line in Coconut source)


_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #256 (line in Coconut source)

@_coconut_tco  #256 (line in Coconut source)
def _making(make: _coconut.typing.Callable[[NodeMap[T.Any]], (_coconut.typing.Tuple[_coconut_typevar_R_2, NodeMap[T.Any]])]) -> NodeMapM[_coconut_typevar_R_2]:  #256 (line in Coconut source)
    """An action that makes something, and might add to the NodeMap."""  #257 (line in Coconut source)

    @_coconut_tco  #259 (line in Coconut source)
    def then(state: T.Any) -> T.Any:  #259 (line in Coconut source)
        r, after = make(state[0])  #260 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(const(r), put((after, state[1])))  #261 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(then, None, lambda: {"T": lambda: T})  #259 (line in Coconut source)


    return _coconut_tail_call_of((bind))(get, then)  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_making)  #256 (line in Coconut source)


_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #266 (line in Coconut source)

@_coconut_tco  #266 (line in Coconut source)
def _changing(change: _coconut.typing.Callable[[NodeMap[T.Any], Gr[T.Any, T.Any]], (_coconut.typing.Tuple[Gr[T.Any, T.Any], NodeMap[T.Any], _coconut_typevar_R_3])]) -> NodeMapM[_coconut_typevar_R_3]:  #266 (line in Coconut source)
    """An action that changes the graph."""  #267 (line in Coconut source)

    @_coconut_tco  #269 (line in Coconut source)
    def then(state: T.Any) -> T.Any:  #269 (line in Coconut source)
        g, after, r = change(*state)  #270 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(const(r), put((after, g)))  #271 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(then, None, lambda: {"T": lambda: T})  #269 (line in Coconut source)


    return _coconut_tail_call_of((bind))(get, then)  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changing)  #266 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #276 (line in Coconut source)

@_coconut_tco  #276 (line in Coconut source)
def mkNodeM(x: _coconut_typevar_A_25) -> NodeMapM[LNode[_coconut_typevar_A_25]]:  #276 (line in Coconut source)
    """
    mkNodeM :: Ord a => a -> NodeMapM a b g (LNode a)
    """  #279 (line in Coconut source)
    return _coconut_tail_call_of(_making)(_coconut_complex_partial(mkNode, {1: x}, 2, ()))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkNodeM)  #276 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #283 (line in Coconut source)

@_coconut_tco  #283 (line in Coconut source)
def mkNodesM(xs: _coconut.typing.Iterable[_coconut_typevar_A_26]) -> NodeMapM[T.List[LNode[_coconut_typevar_A_26]]]:  #283 (line in Coconut source)
    """
    mkNodesM :: Ord a => [a] -> NodeMapM a b g [LNode a]
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of(_making)(_coconut_complex_partial(mkNodes, {1: list(xs)}, 2, ()))  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkNodesM)  #283 (line in Coconut source)


_coconut_typevar_B_17 = _coconut.typing.TypeVar("_coconut_typevar_B_17", infer_variance=True)  #290 (line in Coconut source)

@_coconut_tco  #290 (line in Coconut source)
def mkEdgeM(edge: (_coconut.typing.Tuple[T.Any, T.Any, _coconut_typevar_B_17])) -> NodeMapM[Maybe[LEdge[_coconut_typevar_B_17]]]:  #290 (line in Coconut source)
    """
    mkEdgeM :: Ord a => (a, a, b) -> NodeMapM a b g (Maybe (LEdge b))
    """  #293 (line in Coconut source)
    return _coconut_tail_call_of(_making)(lambda m: (mkEdge(m, edge), m))  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkEdgeM)  #290 (line in Coconut source)


_coconut_typevar_B_18 = _coconut.typing.TypeVar("_coconut_typevar_B_18", infer_variance=True)  #297 (line in Coconut source)

@_coconut_tco  #297 (line in Coconut source)
def mkEdgesM(es: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any, _coconut_typevar_B_18])]) -> NodeMapM[Maybe[T.List[LEdge[_coconut_typevar_B_18]]]]:  #297 (line in Coconut source)
    """
    mkEdgesM :: Ord a => [(a, a, b)] -> NodeMapM a b g (Maybe [LEdge b])
    """  #300 (line in Coconut source)
    _coconut_where_labeled_0 = list(es)  #302 (line in Coconut source)


    return _coconut_tail_call_of(_making)(lambda m: (mkEdges(m, _coconut_where_labeled_0), m))  #301 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkEdgesM)  #297 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #305 (line in Coconut source)

@_coconut_tco  #305 (line in Coconut source)
def insMapNodeM(x: _coconut_typevar_A_27) -> NodeMapM[LNode[_coconut_typevar_A_27]]:  #305 (line in Coconut source)
    """
    insMapNodeM :: (Ord a, DynGraph g) => a -> NodeMapM a b g (LNode a)
    """  #308 (line in Coconut source)
    return _coconut_tail_call_of(_changing)(lambda m, g: insMapNode(m, x, g))  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insMapNodeM)  #305 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #312 (line in Coconut source)

@_coconut_tco  #312 (line in Coconut source)
def insMapNodesM(xs: _coconut.typing.Iterable[_coconut_typevar_A_28]) -> NodeMapM[T.List[LNode[_coconut_typevar_A_28]]]:  #312 (line in Coconut source)
    """
    insMapNodesM :: (Ord a, DynGraph g) => [a] -> NodeMapM a b g [LNode a]
    """  #315 (line in Coconut source)
    _coconut_where_labels_1 = list(xs)  #317 (line in Coconut source)


    return _coconut_tail_call_of(_changing)(lambda m, g: insMapNodes(m, _coconut_where_labels_1, g))  #316 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(insMapNodesM)  #312 (line in Coconut source)


_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #320 (line in Coconut source)

@_coconut_tco  #320 (line in Coconut source)
def _updating(  #320 (line in Coconut source)
    update: _coconut.typing.Callable[[NodeMap[T.Any], _coconut_typevar_C_0, Gr[T.Any, T.Any]], Gr[T.Any, T.Any]],  #321 (line in Coconut source)
    x:  #322 (line in Coconut source)
    _coconut_typevar_C_0) -> NodeMapM[Unit]:  #323 (line in Coconut source)
    return _coconut_tail_call_of(_changing)(lambda m, g: (update(m, x, g), m, ()))  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_updating)  #320 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def insMapEdgeM(edge: (_coconut.typing.Tuple[T.Any, T.Any, T.Any])) -> NodeMapM[Unit]:  #327 (line in Coconut source)
    """
    insMapEdgeM :: (Ord a, DynGraph g) => (a, a, b) -> NodeMapM a b g ()
    """  #330 (line in Coconut source)
    return _coconut_tail_call_of(_updating)(insMapEdge, edge)  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insMapEdgeM)  #327 (line in Coconut source)


@_coconut_tco  #334 (line in Coconut source)
def insMapEdgesM(es: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any, T.Any])]) -> NodeMapM[Unit]:  #334 (line in Coconut source)
    """
    insMapEdgesM :: (Ord a, DynGraph g) => [(a, a, b)] -> NodeMapM a b g ()
    """  #337 (line in Coconut source)
    return _coconut_tail_call_of(_updating)(insMapEdges, list(es))  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insMapEdgesM)  #334 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def delMapNodeM(x: T.Any) -> NodeMapM[Unit]:  #341 (line in Coconut source)
    """
    delMapNodeM :: (Ord a, DynGraph g) => a -> NodeMapM a b g ()
    """  #344 (line in Coconut source)
    return _coconut_tail_call_of(_updating)(delMapNode, x)  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delMapNodeM)  #341 (line in Coconut source)


@_coconut_tco  #348 (line in Coconut source)
def delMapNodesM(xs: _coconut.typing.Iterable[T.Any]) -> NodeMapM[Unit]:  #348 (line in Coconut source)
    """
    delMapNodesM :: (Ord a, DynGraph g) => [a] -> NodeMapM a b g ()
    """  #351 (line in Coconut source)
    return _coconut_tail_call_of(_updating)(delMapNodes, list(xs))  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delMapNodesM)  #348 (line in Coconut source)


@_coconut_tco  #355 (line in Coconut source)
def delMapEdgeM(edge: (_coconut.typing.Tuple[T.Any, T.Any])) -> NodeMapM[Unit]:  #355 (line in Coconut source)
    """
    delMapEdgeM :: (Ord a, DynGraph g) => (a, a) -> NodeMapM a b g ()
    """  #358 (line in Coconut source)
    return _coconut_tail_call_of(_updating)(delMapEdge, edge)  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delMapEdgeM)  #355 (line in Coconut source)


@_coconut_tco  #362 (line in Coconut source)
def delMapEdgesM(es: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> NodeMapM[Unit]:  #362 (line in Coconut source)
    """
    delMapEdgesM :: (Ord a, DynGraph g) => [(a, a)] -> NodeMapM a b g ()
    """  #365 (line in Coconut source)
    return _coconut_tail_call_of(_updating)(delMapEdges, list(es))  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delMapEdgesM)  #362 (line in Coconut source)


__all__ = [  #369 (line in Coconut source)
    "NodeMapM",  #370 (line in Coconut source)
    "NodeMap",  #371 (line in Coconut source)
    "new",  #372 (line in Coconut source)
    "fromGraph",  #373 (line in Coconut source)
    "memberNode",  #374 (line in Coconut source)
    "lookupNode",  #375 (line in Coconut source)
    "mkLookupNode",  #376 (line in Coconut source)
    "mkNode",  #377 (line in Coconut source)
    "mkNode_",  #378 (line in Coconut source)
    "mkNodes",  #379 (line in Coconut source)
    "mkNodes_",  #380 (line in Coconut source)
    "mkEdge",  #381 (line in Coconut source)
    "mkEdges",  #382 (line in Coconut source)
    "insMapLookupNode",  #383 (line in Coconut source)
    "insMapNode",  #384 (line in Coconut source)
    "insMapNode_",  #385 (line in Coconut source)
    "insMapNodes",  #386 (line in Coconut source)
    "insMapNodes_",  #387 (line in Coconut source)
    "insMapEdge",  #388 (line in Coconut source)
    "insMapEdges",  #389 (line in Coconut source)
    "delMapNode",  #390 (line in Coconut source)
    "delMapNodes",  #391 (line in Coconut source)
    "delMapEdge",  #392 (line in Coconut source)
    "delMapEdges",  #393 (line in Coconut source)
    "mkMapGraph",  #394 (line in Coconut source)
    "run",  #395 (line in Coconut source)
    "run_",  #396 (line in Coconut source)
    "mkNodeM",  #397 (line in Coconut source)
    "mkNodesM",  #398 (line in Coconut source)
    "mkEdgeM",  #399 (line in Coconut source)
    "mkEdgesM",  #400 (line in Coconut source)
    "insMapNodeM",  #401 (line in Coconut source)
    "insMapNodesM",  #402 (line in Coconut source)
    "insMapEdgeM",  #403 (line in Coconut source)
    "insMapEdgesM",  #404 (line in Coconut source)
    "delMapNodeM",  #405 (line in Coconut source)
    "delMapNodesM",  #406 (line in Coconut source)
    "delMapEdgeM",  #407 (line in Coconut source)
    "delMapEdgesM"]  #408 (line in Coconut source)
