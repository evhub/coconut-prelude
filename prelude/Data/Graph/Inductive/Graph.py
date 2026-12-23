#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa4834a04

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../prelude-source/Data/Graph/Inductive/Graph.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Graph.Inductive.Graph: the operations on inductive graphs, from Haskell's
fgl package.

A graph is either empty or a node, with its label and the edges between it and
the rest, put into a graph. match takes a graph apart in that way, at any of
its nodes, and context & g puts it together. So a function on graphs can be a
recursion like one on lists, which needs no set of visited nodes, as the node
it's at is no longer in the graph that it goes on with:

    def dfs(vs, g):
        if not vs:
            return []
        match match(vs[0], g):
            case (Just(c), rest):
                return [vs[0]] + dfs(suc_(c) + vs[1:], rest)
            case (Nothing(), _):
                return dfs(vs[1:], g)

Haskell's primes are underscores: suc_ is suc', the successors in a Context.
In Haskell these work on any instance of the classes Graph and DynGraph, but
all of fgl's own are the same as Gr, which is the only one here.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #25 (line in Coconut source)
    import typing as T  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    try:  #25 (line in Coconut source)
        T = _coconut.typing  #25 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #25 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #25 (line in Coconut source)

from prelude.base.inttree import firstKey  #27 (line in Coconut source)
from prelude.base.io import IO  #28 (line in Coconut source)
from prelude.base.io import putStr  #28 (line in Coconut source)
from prelude.base.foldable import foldr  #29 (line in Coconut source)
from prelude.base.show import show  #30 (line in Coconut source)
from prelude.base.show import showsPrec  #30 (line in Coconut source)
from prelude.base.show import ShowS  #30 (line in Coconut source)
from prelude.base.types import Maybe  #31 (line in Coconut source)
from prelude.base.types import Just  #31 (line in Coconut source)
from prelude.base.types import Nothing  #31 (line in Coconut source)
from prelude.base.types import Unit  #31 (line in Coconut source)
from prelude.base.types import error  #31 (line in Coconut source)
from prelude.base.types import maybe  #31 (line in Coconut source)
from prelude.base.types import nothing  #31 (line in Coconut source)
from prelude.Data.Graph.Inductive.PatriciaTree import Gr  #32 (line in Coconut source)
from prelude.Data.Graph.Inductive.PatriciaTree import Node  #32 (line in Coconut source)
from prelude.Data.Graph.Inductive.PatriciaTree import LNode  #32 (line in Coconut source)
from prelude.Data.Graph.Inductive.PatriciaTree import LEdge  #32 (line in Coconut source)
from prelude.Data.Graph.Inductive.PatriciaTree import Adj  #32 (line in Coconut source)
from prelude.Data.Graph.Inductive.PatriciaTree import Context  #32 (line in Coconut source)
from prelude.Data.Graph.Inductive.PatriciaTree import _del_edges_to  #32 (line in Coconut source)
from prelude.Data.Graph.Inductive.PatriciaTree import _ins_edge  #32 (line in Coconut source)
from prelude.Data.Graph.Inductive.PatriciaTree import _ins_node  #32 (line in Coconut source)
from prelude.Data.Graph.Inductive.PatriciaTree import _lab_edges  #32 (line in Coconut source)
from prelude.Data.Graph.Inductive.PatriciaTree import _lab_nodes  #32 (line in Coconut source)
from prelude.Data.Graph.Inductive.PatriciaTree import _match  #32 (line in Coconut source)
from prelude.Data.Graph.Inductive.PatriciaTree import mkGraph  #32 (line in Coconut source)


if TYPE_CHECKING:  #37 (line in Coconut source)
    UNode = _coconut.TypeAliasType("UNode", 'LNode[Unit]')  # type: _coconut.typing.TypeAlias  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    UNode = _coconut_type_alias('UNode', 'LNode[Unit]', _coconut.globals())  #37 (line in Coconut source)

if TYPE_CHECKING:  #38 (line in Coconut source)
    Edge = _coconut.TypeAliasType("Edge", '(_coconut.typing.Tuple[int, int])')  # type: _coconut.typing.TypeAlias  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    Edge = _coconut_type_alias('Edge', '(_coconut.typing.Tuple[int, int])', _coconut.globals())  #38 (line in Coconut source)

if TYPE_CHECKING:  #39 (line in Coconut source)
    UEdge = _coconut.TypeAliasType("UEdge", 'LEdge[Unit]')  # type: _coconut.typing.TypeAlias  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    UEdge = _coconut_type_alias('UEdge', 'LEdge[Unit]', _coconut.globals())  #39 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #40 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #40 (line in Coconut source)
if TYPE_CHECKING:  #40 (line in Coconut source)
    MContext = _coconut.TypeAliasType("MContext", 'Maybe[Context[_coconut_typevar_A_0, _coconut_typevar_B_0]]', type_params=(_coconut_typevar_A_0, _coconut_typevar_B_0,))  # type: _coconut.typing.TypeAlias  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    MContext = _coconut_type_alias('MContext', 'Maybe[Context[_coconut_typevar_A_0, _coconut_typevar_B_0]]', _coconut.globals(), None, None, (_coconut_typevar_A_0, _coconut_typevar_B_0,))  #40 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #41 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #41 (line in Coconut source)
if TYPE_CHECKING:  #41 (line in Coconut source)
    Decomp = _coconut.TypeAliasType("Decomp", '(_coconut.typing.Tuple[MContext[_coconut_typevar_A_1, _coconut_typevar_B_1], Gr[_coconut_typevar_A_1, _coconut_typevar_B_1]])', type_params=(_coconut_typevar_A_1, _coconut_typevar_B_1,))  # type: _coconut.typing.TypeAlias  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    Decomp = _coconut_type_alias('Decomp', '(_coconut.typing.Tuple[MContext[_coconut_typevar_A_1, _coconut_typevar_B_1], Gr[_coconut_typevar_A_1, _coconut_typevar_B_1]])', _coconut.globals(), None, None, (_coconut_typevar_A_1, _coconut_typevar_B_1,))  #41 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #42 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #42 (line in Coconut source)
if TYPE_CHECKING:  #42 (line in Coconut source)
    GDecomp = _coconut.TypeAliasType("GDecomp", '(_coconut.typing.Tuple[Context[_coconut_typevar_A_2, _coconut_typevar_B_2], Gr[_coconut_typevar_A_2, _coconut_typevar_B_2]])', type_params=(_coconut_typevar_A_2, _coconut_typevar_B_2,))  # type: _coconut.typing.TypeAlias  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    GDecomp = _coconut_type_alias('GDecomp', '(_coconut.typing.Tuple[Context[_coconut_typevar_A_2, _coconut_typevar_B_2], Gr[_coconut_typevar_A_2, _coconut_typevar_B_2]])', _coconut.globals(), None, None, (_coconut_typevar_A_2, _coconut_typevar_B_2,))  #42 (line in Coconut source)

if TYPE_CHECKING:  #43 (line in Coconut source)
    UContext = _coconut.TypeAliasType("UContext", '(_coconut.typing.Tuple[T.List[int], int, T.List[int]])')  # type: _coconut.typing.TypeAlias  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    UContext = _coconut_type_alias('UContext', '(_coconut.typing.Tuple[T.List[int], int, T.List[int]])', _coconut.globals())  #43 (line in Coconut source)

if TYPE_CHECKING:  #44 (line in Coconut source)
    UDecomp = _coconut.TypeAliasType("UDecomp", '(_coconut.typing.Tuple[Maybe[UContext], Gr])')  # type: _coconut.typing.TypeAlias  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    UDecomp = _coconut_type_alias('UDecomp', '(_coconut.typing.Tuple[Maybe[UContext], Gr])', _coconut.globals())  #44 (line in Coconut source)

if TYPE_CHECKING:  #45 (line in Coconut source)
    Path = _coconut.TypeAliasType("Path", 'T.List[int]')  # type: _coconut.typing.TypeAlias  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    Path = _coconut_type_alias('Path', 'T.List[int]', _coconut.globals())  #45 (line in Coconut source)

if TYPE_CHECKING:  #46 (line in Coconut source)
    UPath = _coconut.TypeAliasType("UPath", 'T.List[UNode]')  # type: _coconut.typing.TypeAlias  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    UPath = _coconut_type_alias('UPath', 'T.List[UNode]', _coconut.globals())  #46 (line in Coconut source)



_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #49 (line in Coconut source)
if TYPE_CHECKING:  #49 (line in Coconut source)
    class _coconut_data_fields_LPath(_coconut.typing.Tuple['T.List[LNode[_coconut_typevar_B_3]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_B_3]):  #49 (line in Coconut source)
        __match_args__ = ('unLPath',)  #49 (line in Coconut source)
        def __new__(cls, unLPath: 'T.List[LNode[_coconut_typevar_B_3]]'):  #49 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #49 (line in Coconut source)
        @_coconut.property  #49 (line in Coconut source)
        def unLPath(self) -> 'T.List[LNode[_coconut_typevar_B_3]]':  #49 (line in Coconut source)
            raise _coconut.NotImplementedError()  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    class _coconut_data_fields_LPath(_coconut.typing.NamedTuple("LPath", [("unLPath", 'T.List[LNode[_coconut_typevar_B_3]]')]), _coconut.typing.Generic[_coconut_typevar_B_3]):  #49 (line in Coconut source)
        __slots__ = ()  #49 (line in Coconut source)
class LPath(_coconut_data_fields_LPath[_coconut_typevar_B_3], _coconut.typing.Generic[_coconut_typevar_B_3]):  #49 (line in Coconut source)
    """
    newtype LPath a = LP {unLPath :: [LNode a]}
    -- a path whose nodes are labeled with those of the edges to them. As in
    --  fgl, paths are compared by their first labels alone, since that's
    --  what the shortest path algorithms need
    """  #55 (line in Coconut source)

    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('unLPath',)  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        unLPath: T.List[LNode[_coconut_typevar_B_3]]  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unLPath,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)

    def __eq__(self, other: T.Any) -> bool:  #57 (line in Coconut source)
        return (isinstance)(other, LPath) and [l for _, l in self.unLPath[:1]] == [l for _, l in other.unLPath[:1]]  #58 (line in Coconut source)


    def __ne__(self, other: T.Any) -> bool:  #60 (line in Coconut source)
        return not self == other  #60 (line in Coconut source)


    def __hash__(self) -> int:  #62 (line in Coconut source)
        return hash(tuple((l for _, l in self.unLPath[:1])))  #62 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #64 (line in Coconut source)
        return self.unLPath[0][1] < other.unLPath[0][1]  #64 (line in Coconut source)


    def __le__(self, other: T.Any) -> bool:  #66 (line in Coconut source)
        return self.unLPath[0][1] <= other.unLPath[0][1]  #66 (line in Coconut source)


    def __gt__(self, other: T.Any) -> bool:  #68 (line in Coconut source)
        return self.unLPath[0][1] > other.unLPath[0][1]  #68 (line in Coconut source)


    def __ge__(self, other: T.Any) -> bool:  #70 (line in Coconut source)
        return self.unLPath[0][1] >= other.unLPath[0][1]  #70 (line in Coconut source)


    @_coconut_tco  #72 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #72 (line in Coconut source)
        return _coconut_tail_call_of(showsPrec)(d, self.unLPath)  #72 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unLPath',))  #72 (line in Coconut source)

LP = LPath  #75 (line in Coconut source)


# The classes Graph and DynGraph:

#: empty :: Graph gr => gr a b
empty: Gr[T.Any, T.Any] = Gr(None)  #81 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #81 (line in Coconut source)


def isEmpty(g: Gr[T.Any, T.Any]) -> bool:  #84 (line in Coconut source)
    """
    isEmpty :: Graph gr => gr a b -> Bool
    """  #87 (line in Coconut source)
    return not g  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmpty)  #84 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #91 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #91 (line in Coconut source)

@_coconut_tco  #91 (line in Coconut source)
def match(v: int, g: Gr[_coconut_typevar_A_3, _coconut_typevar_B_4]) -> Decomp[_coconut_typevar_A_3, _coconut_typevar_B_4]:  #91 (line in Coconut source)
    """
    match :: Graph gr => Node -> gr a b -> Decomp gr a b
    -- takes v out of g: Just its context (its predecessors, itself, its label,
    --  and its successors, which any edges to itself are only in) and the rest
    --  of the graph, or Nothing and the same graph if it isn't there
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(_match)(v, g)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(match)  #91 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #101 (line in Coconut source)

@_coconut_tco  #101 (line in Coconut source)
def labNodes(g: Gr[_coconut_typevar_A_4, T.Any]) -> T.List[LNode[_coconut_typevar_A_4]]:  #101 (line in Coconut source)
    """
    labNodes :: Graph gr => gr a b -> [LNode a]
    -- in order
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(_lab_nodes)(g)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labNodes)  #101 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #109 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #109 (line in Coconut source)

@_coconut_tco  #109 (line in Coconut source)
def matchAny(g: Gr[_coconut_typevar_A_5, _coconut_typevar_B_5]) -> GDecomp[_coconut_typevar_A_5, _coconut_typevar_B_5]:  #109 (line in Coconut source)
    """
    matchAny :: Graph gr => gr a b -> GDecomp gr a b
    -- takes out some node of a graph that isn't empty (the first)
    """  #113 (line in Coconut source)
    _coconut_case_match_to_0 = _match(firstKey(g.tree) if g else 0, g)  #114 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #115 (line in Coconut source)
    if TYPE_CHECKING:  #115 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #115 (line in Coconut source)
        _coconut_match_set_name_c = _coconut_sentinel  #115 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #115 (line in Coconut source)
        c = _coconut_sentinel  #115 (line in Coconut source)
        rest = _coconut_sentinel  #115 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #115 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #115 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #115 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_0, Just):  #115 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #115 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_1[0]  #115 (line in Coconut source)
                _coconut_case_match_check_0 = True  #115 (line in Coconut source)
    if _coconut_case_match_check_0:  #115 (line in Coconut source)
        c = _coconut_match_set_name_c  #115 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #115 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #115 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(c), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #115 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #115 (line in Coconut source)
        return (c, rest)  #116 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #117 (line in Coconut source)
        if TYPE_CHECKING:  #117 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #117 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #117 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_case_match_to_0[0]  #117 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_2, Nothing):  #117 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #117 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #117 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #117 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #117 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Nothing(), _):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #117 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #117 (line in Coconut source)
            return _coconut_tail_call_of(error)("Match Exception, Empty Graph")  #118 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #114 (line in Coconut source)
        if TYPE_CHECKING:  #114 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #114 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) and _coconut.len(_coconut_case_match_to_0) == 2:  #114 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut_case_match_to_0[0]  #114 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #114 (line in Coconut source)
                    _coconut.match_already_handled()  #114 (line in Coconut source)
                else:  #114 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #114 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #114 (line in Coconut source)
            else:  #114 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_0, _coconut_case_match_to_0 if not _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #114 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #114 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchAny)  #109 (line in Coconut source)


def noNodes(g: Gr[T.Any, T.Any]) -> int:  #121 (line in Coconut source)
    """
    noNodes :: Graph gr => gr a b -> Int
    """  #124 (line in Coconut source)
    return len(g)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noNodes)  #121 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def nodeRange(g: Gr[T.Any, T.Any]) -> (_coconut.typing.Tuple[int, int]):  #128 (line in Coconut source)
    """
    nodeRange :: Graph gr => gr a b -> (Node, Node)
    -- the first and the last
    """  #132 (line in Coconut source)
    ns = nodes(g)  #133 (line in Coconut source)
    if ns:  #134 (line in Coconut source)
        return (ns[0], ns[-1])  #134 (line in Coconut source)
    return _coconut_tail_call_of(error)("nodeRange of empty graph")  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nodeRange)  #128 (line in Coconut source)


_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #137 (line in Coconut source)

@_coconut_tco  #137 (line in Coconut source)
def labEdges(g: Gr[T.Any, _coconut_typevar_B_6]) -> T.List[LEdge[_coconut_typevar_B_6]]:  #137 (line in Coconut source)
    """
    labEdges :: Graph gr => gr a b -> [LEdge b]
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(_lab_edges)(g)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labEdges)  #137 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #144 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #144 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #144 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #144 (line in Coconut source)

@_coconut_tco  #144 (line in Coconut source)
def insert(c: Context[_coconut_typevar_A_6, _coconut_typevar_B_7], g: Gr[_coconut_typevar_C_0, _coconut_typevar_D_0]) -> Gr[_coconut.typing.Union[_coconut_typevar_A_6, _coconut_typevar_C_0], _coconut.typing.Union[_coconut_typevar_B_7, _coconut_typevar_D_0]]:  #144 (line in Coconut source)
    """
    insert :: DynGraph gr => Context a b -> gr a b -> gr a b
    insert = (&)
    -- puts in a node that isn't there yet, with edges between it and ones
    --  that are (or itself); it's the inverse of match
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(g.__rand__)(c)  #151 (line in Coconut source)


# Folds and maps:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #144 (line in Coconut source)


def order(g: Gr[T.Any, T.Any]) -> int:  #157 (line in Coconut source)
    """
    order :: Graph gr => gr a b -> Int
    -- the number of nodes
    """  #161 (line in Coconut source)
    return len(g)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(order)  #157 (line in Coconut source)


def size(g: Gr[T.Any, T.Any]) -> int:  #165 (line in Coconut source)
    """
    size :: Graph gr => gr a b -> Int
    -- the number of edges
    """  #169 (line in Coconut source)
    return len(labEdges(g))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #165 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #173 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #173 (line in Coconut source)

def _decompose(g: Gr[_coconut_typevar_A_7, _coconut_typevar_B_8]) -> T.List[Context[_coconut_typevar_A_7, _coconut_typevar_B_8]]:  #173 (line in Coconut source)
    """The contexts that matchAny gives until the graph is empty."""  #174 (line in Coconut source)
    return (list)(unfold((lambda h: matchAny(h) if h else None), g))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decompose)  #173 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #178 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #178 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #178 (line in Coconut source)

@_coconut_tco  #178 (line in Coconut source)
def ufold(func: _coconut.typing.Callable[[Context[_coconut_typevar_A_8, _coconut_typevar_B_9], _coconut_typevar_C_1], _coconut_typevar_C_1], unit_: _coconut_typevar_C_1, g: Gr[_coconut_typevar_A_8, _coconut_typevar_B_9]) -> _coconut_typevar_C_1:  #178 (line in Coconut source)
    """
    ufold :: Graph gr => (Context a b -> c -> c) -> c -> gr a b -> c
    -- folds over the contexts of a graph that's taken apart node by node, so
    --  each has only the edges between it and the nodes after it
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(func, unit_, _decompose(g))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ufold)  #178 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #187 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #187 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #187 (line in Coconut source)
_coconut_typevar_D_1 = _coconut.typing.TypeVar("_coconut_typevar_D_1", infer_variance=True)  #187 (line in Coconut source)

@_coconut_tco  #187 (line in Coconut source)
def gmap(func: _coconut.typing.Callable[[Context[_coconut_typevar_A_9, _coconut_typevar_B_10]], Context[_coconut_typevar_C_2, _coconut_typevar_D_1]], g: Gr[_coconut_typevar_A_9, _coconut_typevar_B_10]) -> Gr[_coconut_typevar_C_2, _coconut_typevar_D_1]:  #187 (line in Coconut source)
    """
    gmap :: DynGraph gr => (Context a b -> Context c d) -> gr a b -> gr c d
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(ufold)(lambda c, h: insert(func(c), h), empty, g)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gmap)  #187 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #194 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #194 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #194 (line in Coconut source)

@_coconut_tco  #194 (line in Coconut source)
def nmap(func: _coconut.typing.Callable[[_coconut_typevar_A_10], _coconut_typevar_C_3], g: Gr[_coconut_typevar_A_10, _coconut_typevar_B_11]) -> Gr[_coconut_typevar_C_3, _coconut_typevar_B_11]:  #194 (line in Coconut source)
    """
    nmap :: DynGraph gr => (a -> c) -> gr a b -> gr c b
    -- maps over the labels of the nodes
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(g.__bimap__)(func, ident)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nmap)  #194 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #202 (line in Coconut source)
_coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #202 (line in Coconut source)
_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #202 (line in Coconut source)

@_coconut_tco  #202 (line in Coconut source)
def emap(func: _coconut.typing.Callable[[_coconut_typevar_B_12], _coconut_typevar_C_4], g: Gr[_coconut_typevar_A_11, _coconut_typevar_B_12]) -> Gr[_coconut_typevar_A_11, _coconut_typevar_C_4]:  #202 (line in Coconut source)
    """
    emap :: DynGraph gr => (b -> c) -> gr a b -> gr a c
    -- maps over the labels of the edges (as fmap does)
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(g.__bimap__)(ident, func)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(emap)  #202 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #210 (line in Coconut source)
_coconut_typevar_B_13 = _coconut.typing.TypeVar("_coconut_typevar_B_13", infer_variance=True)  #210 (line in Coconut source)
_coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #210 (line in Coconut source)
_coconut_typevar_D_2 = _coconut.typing.TypeVar("_coconut_typevar_D_2", infer_variance=True)  #210 (line in Coconut source)

@_coconut_tco  #210 (line in Coconut source)
def nemap(on_nodes: _coconut.typing.Callable[[_coconut_typevar_A_12], _coconut_typevar_C_5], on_edges: _coconut.typing.Callable[[_coconut_typevar_B_13], _coconut_typevar_D_2], g: Gr[_coconut_typevar_A_12, _coconut_typevar_B_13]) -> Gr[_coconut_typevar_C_5, _coconut_typevar_D_2]:  #210 (line in Coconut source)
    """
    nemap :: DynGraph gr => (a -> c) -> (b -> d) -> gr a b -> gr c d
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(g.__bimap__)(on_nodes, on_edges)  #214 (line in Coconut source)


# Projections:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nemap)  #210 (line in Coconut source)


def nodes(g: Gr[T.Any, T.Any]) -> T.List[int]:  #220 (line in Coconut source)
    """
    nodes :: Graph gr => gr a b -> [Node]
    """  #223 (line in Coconut source)
    return [v for v, _ in labNodes(g)]  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nodes)  #220 (line in Coconut source)


def edges(g: Gr[T.Any, T.Any]) -> T.List[Edge]:  #227 (line in Coconut source)
    """
    edges :: Graph gr => gr a b -> [Edge]
    """  #230 (line in Coconut source)
    return [(v, w) for v, w, _ in labEdges(g)]  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edges)  #227 (line in Coconut source)


def toEdge(e: LEdge[T.Any]) -> Edge:  #234 (line in Coconut source)
    """
    toEdge :: LEdge b -> Edge
    """  #237 (line in Coconut source)
    return e[:2]  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toEdge)  #234 (line in Coconut source)


_coconut_typevar_B_14 = _coconut.typing.TypeVar("_coconut_typevar_B_14", infer_variance=True)  #241 (line in Coconut source)

def edgeLabel(e: LEdge[_coconut_typevar_B_14]) -> _coconut_typevar_B_14:  #241 (line in Coconut source)
    """
    edgeLabel :: LEdge b -> b
    """  #244 (line in Coconut source)
    return e[2]  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeLabel)  #241 (line in Coconut source)


_coconut_typevar_B_15 = _coconut.typing.TypeVar("_coconut_typevar_B_15", infer_variance=True)  #248 (line in Coconut source)

def toLEdge(e: Edge, l: _coconut_typevar_B_15) -> LEdge[_coconut_typevar_B_15]:  #248 (line in Coconut source)
    """
    toLEdge :: Edge -> b -> LEdge b
    """  #251 (line in Coconut source)
    return (e[0], e[1], l)  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toLEdge)  #248 (line in Coconut source)


def newNodes(n: int, g: Gr[T.Any, T.Any]) -> T.List[int]:  #255 (line in Coconut source)
    """
    newNodes :: Graph gr => Int -> gr a b -> [Node]
    -- n nodes that aren't in g
    """  #259 (line in Coconut source)
    _coconut_where_start_0 = nodeRange(g)[1] + 1 if g else 0  #261 (line in Coconut source)


    return list(range(_coconut_where_start_0, _coconut_where_start_0 + n))  #260 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(newNodes)  #255 (line in Coconut source)


def gelem(v: int, g: Gr[T.Any, T.Any]) -> bool:  #264 (line in Coconut source)
    """
    gelem :: Graph gr => Node -> gr a b -> Bool
    """  #267 (line in Coconut source)
    return v in g  #268 (line in Coconut source)


# Construction and destruction:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gelem)  #264 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #274 (line in Coconut source)
_coconut_typevar_B_16 = _coconut.typing.TypeVar("_coconut_typevar_B_16", infer_variance=True)  #274 (line in Coconut source)
_coconut_typevar_C_6 = _coconut.typing.TypeVar("_coconut_typevar_C_6", infer_variance=True)  #274 (line in Coconut source)

@_coconut_tco  #274 (line in Coconut source)
def insNode(node: LNode[_coconut_typevar_A_13], g: Gr[_coconut_typevar_C_6, _coconut_typevar_B_16]) -> Gr[_coconut.typing.Union[_coconut_typevar_A_13, _coconut_typevar_C_6], _coconut_typevar_B_16]:  #274 (line in Coconut source)
    """
    insNode :: DynGraph gr => LNode a -> gr a b -> gr a b
    -- if the node is already there, this only changes its label (in fgl it
    --  isn't defined)
    """  #279 (line in Coconut source)
    return _coconut_tail_call_of(_ins_node)(node, g)  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insNode)  #274 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #283 (line in Coconut source)
_coconut_typevar_B_17 = _coconut.typing.TypeVar("_coconut_typevar_B_17", infer_variance=True)  #283 (line in Coconut source)
_coconut_typevar_D_3 = _coconut.typing.TypeVar("_coconut_typevar_D_3", infer_variance=True)  #283 (line in Coconut source)

@_coconut_tco  #283 (line in Coconut source)
def insEdge(edge: LEdge[_coconut_typevar_B_17], g: Gr[_coconut_typevar_A_14, _coconut_typevar_D_3]) -> Gr[_coconut_typevar_A_14, _coconut.typing.Union[_coconut_typevar_B_17, _coconut_typevar_D_3]]:  #283 (line in Coconut source)
    """
    insEdge :: DynGraph gr => LEdge b -> gr a b -> gr a b
    -- between nodes that are there; it doesn't replace any other edge
    """  #287 (line in Coconut source)
    return _coconut_tail_call_of(_ins_edge)(edge, g)  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insEdge)  #283 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #291 (line in Coconut source)
_coconut_typevar_B_18 = _coconut.typing.TypeVar("_coconut_typevar_B_18", infer_variance=True)  #291 (line in Coconut source)

def delNode(v: int, g: Gr[_coconut_typevar_A_15, _coconut_typevar_B_18]) -> Gr[_coconut_typevar_A_15, _coconut_typevar_B_18]:  #291 (line in Coconut source)
    """
    delNode :: Graph gr => Node -> gr a b -> gr a b
    """  #294 (line in Coconut source)
    return _match(v, g)[1]  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delNode)  #291 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #298 (line in Coconut source)
_coconut_typevar_B_19 = _coconut.typing.TypeVar("_coconut_typevar_B_19", infer_variance=True)  #298 (line in Coconut source)

@_coconut_tco  #298 (line in Coconut source)
def delEdge(edge: Edge, g: Gr[_coconut_typevar_A_16, _coconut_typevar_B_19]) -> Gr[_coconut_typevar_A_16, _coconut_typevar_B_19]:  #298 (line in Coconut source)
    """
    delEdge :: DynGraph gr => Edge -> gr a b -> gr a b
    -- deletes every edge from one node to another
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(_del_edges_to)(*edge, const(()), g)  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delEdge)  #298 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #306 (line in Coconut source)
_coconut_typevar_B_20 = _coconut.typing.TypeVar("_coconut_typevar_B_20", infer_variance=True)  #306 (line in Coconut source)

@_coconut_tco  #306 (line in Coconut source)
def delLEdge(edge: LEdge[_coconut_typevar_B_20], g: Gr[_coconut_typevar_A_17, _coconut_typevar_B_20]) -> Gr[_coconut_typevar_A_17, _coconut_typevar_B_20]:  #306 (line in Coconut source)
    """
    delLEdge :: (DynGraph gr, Eq b) => LEdge b -> gr a b -> gr a b
    -- deletes one edge with this label, even if there are others
    """  #310 (line in Coconut source)
    _coconut_where_v_0, _coconut_where_w_0, _coconut_where_l_0 = edge  #312 (line in Coconut source)


    return _coconut_tail_call_of(_del_edges_to)(_coconut_where_v_0, _coconut_where_w_0, (lambda ls: ls if _coconut_where_l_0 not in ls else ls[:ls.index(_coconut_where_l_0)] + ls[ls.index(_coconut_where_l_0) + 1:]), g)  #311 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(delLEdge)  #306 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #315 (line in Coconut source)
_coconut_typevar_B_21 = _coconut.typing.TypeVar("_coconut_typevar_B_21", infer_variance=True)  #315 (line in Coconut source)

@_coconut_tco  #315 (line in Coconut source)
def delAllLEdge(edge: LEdge[_coconut_typevar_B_21], g: Gr[_coconut_typevar_A_18, _coconut_typevar_B_21]) -> Gr[_coconut_typevar_A_18, _coconut_typevar_B_21]:  #315 (line in Coconut source)
    """
    delAllLEdge :: (DynGraph gr, Eq b) => LEdge b -> gr a b -> gr a b
    """  #318 (line in Coconut source)
    _coconut_where_v_1, _coconut_where_w_1, _coconut_where_l_1 = edge  #320 (line in Coconut source)


    return _coconut_tail_call_of(_del_edges_to)(_coconut_where_v_1, _coconut_where_w_1, (lambda ls: tuple((m for m in ls if m != _coconut_where_l_1))), g)  #319 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(delAllLEdge)  #315 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #323 (line in Coconut source)
_coconut_typevar_B_22 = _coconut.typing.TypeVar("_coconut_typevar_B_22", infer_variance=True)  #323 (line in Coconut source)
_coconut_typevar_C_7 = _coconut.typing.TypeVar("_coconut_typevar_C_7", infer_variance=True)  #323 (line in Coconut source)

def insNodes(ns: _coconut.typing.Iterable[LNode[_coconut_typevar_A_19]], g: Gr[_coconut_typevar_C_7, _coconut_typevar_B_22]) -> Gr[_coconut.typing.Union[_coconut_typevar_A_19, _coconut_typevar_C_7], _coconut_typevar_B_22]:  #323 (line in Coconut source)
    """
    insNodes :: DynGraph gr => [LNode a] -> gr a b -> gr a b
    """  #326 (line in Coconut source)
    return reduce(lambda h, n: _ins_node(n, h), ns, g)  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insNodes)  #323 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #330 (line in Coconut source)
_coconut_typevar_B_23 = _coconut.typing.TypeVar("_coconut_typevar_B_23", infer_variance=True)  #330 (line in Coconut source)
_coconut_typevar_D_4 = _coconut.typing.TypeVar("_coconut_typevar_D_4", infer_variance=True)  #330 (line in Coconut source)

def insEdges(es: _coconut.typing.Iterable[LEdge[_coconut_typevar_B_23]], g: Gr[_coconut_typevar_A_20, _coconut_typevar_D_4]) -> Gr[_coconut_typevar_A_20, _coconut.typing.Union[_coconut_typevar_B_23, _coconut_typevar_D_4]]:  #330 (line in Coconut source)
    """
    insEdges :: DynGraph gr => [LEdge b] -> gr a b -> gr a b
    """  #333 (line in Coconut source)
    return reduce(lambda h, e: _ins_edge(e, h), es, g)  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insEdges)  #330 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #337 (line in Coconut source)
_coconut_typevar_B_24 = _coconut.typing.TypeVar("_coconut_typevar_B_24", infer_variance=True)  #337 (line in Coconut source)

def delNodes(vs: _coconut.typing.Iterable[int], g: Gr[_coconut_typevar_A_21, _coconut_typevar_B_24]) -> Gr[_coconut_typevar_A_21, _coconut_typevar_B_24]:  #337 (line in Coconut source)
    """
    delNodes :: Graph gr => [Node] -> gr a b -> gr a b
    """  #340 (line in Coconut source)
    return reduce(lambda h, v: delNode(v, h), vs, g)  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delNodes)  #337 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #344 (line in Coconut source)
_coconut_typevar_B_25 = _coconut.typing.TypeVar("_coconut_typevar_B_25", infer_variance=True)  #344 (line in Coconut source)

def delEdges(es: _coconut.typing.Iterable[Edge], g: Gr[_coconut_typevar_A_22, _coconut_typevar_B_25]) -> Gr[_coconut_typevar_A_22, _coconut_typevar_B_25]:  #344 (line in Coconut source)
    """
    delEdges :: DynGraph gr => [Edge] -> gr a b -> gr a b
    """  #347 (line in Coconut source)
    return reduce(lambda h, e: delEdge(e, h), es, g)  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delEdges)  #344 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #351 (line in Coconut source)
_coconut_typevar_B_26 = _coconut.typing.TypeVar("_coconut_typevar_B_26", infer_variance=True)  #351 (line in Coconut source)

@_coconut_tco  #351 (line in Coconut source)
def buildGr(cs: _coconut.typing.Sequence[Context[_coconut_typevar_A_23, _coconut_typevar_B_26]]) -> Gr[_coconut_typevar_A_23, _coconut_typevar_B_26]:  #351 (line in Coconut source)
    """
    buildGr :: DynGraph gr => [Context a b] -> gr a b
    -- the last context goes in first
    """  #355 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(insert, empty, cs)  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildGr)  #351 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def mkUGraph(vs: _coconut.typing.Iterable[int], es: _coconut.typing.Iterable[Edge]) -> Gr[Unit, Unit]:  #359 (line in Coconut source)
    """
    mkUGraph :: Graph gr => [Node] -> [Edge] -> gr () ()
    -- a graph without labels
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of(mkGraph)([(v, ()) for v in vs], [(v, w, ()) for v, w in es])  #364 (line in Coconut source)


# Subgraphs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkUGraph)  #359 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #370 (line in Coconut source)
_coconut_typevar_B_27 = _coconut.typing.TypeVar("_coconut_typevar_B_27", infer_variance=True)  #370 (line in Coconut source)
_coconut_typevar_C_8 = _coconut.typing.TypeVar("_coconut_typevar_C_8", infer_variance=True)  #370 (line in Coconut source)
_coconut_typevar_D_5 = _coconut.typing.TypeVar("_coconut_typevar_D_5", infer_variance=True)  #370 (line in Coconut source)

@_coconut_tco  #370 (line in Coconut source)
def gfiltermap(func: _coconut.typing.Callable[[Context[_coconut_typevar_A_24, _coconut_typevar_B_27]], MContext[_coconut_typevar_C_8, _coconut_typevar_D_5]], g: Gr[_coconut_typevar_A_24, _coconut_typevar_B_27]) -> Gr[_coconut_typevar_C_8, _coconut_typevar_D_5]:  #370 (line in Coconut source)
    """
    gfiltermap :: DynGraph gr => (Context a b -> MContext c d) -> gr a b -> gr c d
    """  #373 (line in Coconut source)
# (without the edges to nodes that were left out)
    return _coconut_tail_call_of(ufold)(lambda c, h: maybe(h, lambda d: insert(_context_in(d, h), h), func(c)), empty, g)  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gfiltermap)  #370 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #378 (line in Coconut source)
_coconut_typevar_B_28 = _coconut.typing.TypeVar("_coconut_typevar_B_28", infer_variance=True)  #378 (line in Coconut source)

def _context_in(c: Context[_coconut_typevar_A_25, _coconut_typevar_B_28], g: Gr[T.Any, T.Any]) -> Context[_coconut_typevar_A_25, _coconut_typevar_B_28]:  #378 (line in Coconut source)
    """A context with only the edges to and from a graph, and any loops."""  #379 (line in Coconut source)
    _coconut_where_ps_0, _coconut_where_v_2, _coconut_where_a_0, _coconut_where_ss_0 = c  #381 (line in Coconut source)


    return ([(l, w) for l, w in _coconut_where_ps_0 if w in g or w == _coconut_where_v_2], _coconut_where_v_2, _coconut_where_a_0, [(l, w) for l, w in _coconut_where_ss_0 if w in g or w == _coconut_where_v_2])  #380 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_context_in)  #378 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #384 (line in Coconut source)
_coconut_typevar_B_29 = _coconut.typing.TypeVar("_coconut_typevar_B_29", infer_variance=True)  #384 (line in Coconut source)

@_coconut_tco  #384 (line in Coconut source)
def labnfilter(pred: _coconut.typing.Callable[[LNode[_coconut_typevar_A_26]], bool], g: Gr[_coconut_typevar_A_26, _coconut_typevar_B_29]) -> Gr[_coconut_typevar_A_26, _coconut_typevar_B_29]:  #384 (line in Coconut source)
    """
    labnfilter :: Graph gr => (LNode a -> Bool) -> gr a b -> gr a b
    -- the subgraph of the labeled nodes that satisfy pred
    """  #388 (line in Coconut source)
    return _coconut_tail_call_of(delNodes)([v for v, l in labNodes(g) if not pred((v, l))], g)  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labnfilter)  #384 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #392 (line in Coconut source)
_coconut_typevar_B_30 = _coconut.typing.TypeVar("_coconut_typevar_B_30", infer_variance=True)  #392 (line in Coconut source)

@_coconut_tco  #392 (line in Coconut source)
def nfilter(pred: _coconut.typing.Callable[[int], bool], g: Gr[_coconut_typevar_A_27, _coconut_typevar_B_30]) -> Gr[_coconut_typevar_A_27, _coconut_typevar_B_30]:  #392 (line in Coconut source)
    """
    nfilter :: DynGraph gr => (Node -> Bool) -> gr a b -> gr a b
    """  #395 (line in Coconut source)
    return _coconut_tail_call_of(delNodes)([v for v in nodes(g) if not pred(v)], g)  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nfilter)  #392 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #399 (line in Coconut source)
_coconut_typevar_B_31 = _coconut.typing.TypeVar("_coconut_typevar_B_31", infer_variance=True)  #399 (line in Coconut source)

@_coconut_tco  #399 (line in Coconut source)
def labfilter(pred: _coconut.typing.Callable[[_coconut_typevar_A_28], bool], g: Gr[_coconut_typevar_A_28, _coconut_typevar_B_31]) -> Gr[_coconut_typevar_A_28, _coconut_typevar_B_31]:  #399 (line in Coconut source)
    """
    labfilter :: DynGraph gr => (a -> Bool) -> gr a b -> gr a b
    """  #402 (line in Coconut source)
    return _coconut_tail_call_of(delNodes)([v for v, l in labNodes(g) if not pred(l)], g)  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labfilter)  #399 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #406 (line in Coconut source)
_coconut_typevar_B_32 = _coconut.typing.TypeVar("_coconut_typevar_B_32", infer_variance=True)  #406 (line in Coconut source)

@_coconut_tco  #406 (line in Coconut source)
def subgraph(vs: _coconut.typing.Iterable[int], g: Gr[_coconut_typevar_A_29, _coconut_typevar_B_32]) -> Gr[_coconut_typevar_A_29, _coconut_typevar_B_32]:  #406 (line in Coconut source)
    """
    subgraph :: DynGraph gr => [Node] -> gr a b -> gr a b
    """  #409 (line in Coconut source)
    _coconut_where_kept_0 = frozenset(vs)  #411 (line in Coconut source)


# Inspection:


    return _coconut_tail_call_of(nfilter)((_coconut_complex_partial(_coconut_in, {1: _coconut_where_kept_0}, 2, ())), g)  #410 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(subgraph)  #406 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #417 (line in Coconut source)
_coconut_typevar_B_33 = _coconut.typing.TypeVar("_coconut_typevar_B_33", infer_variance=True)  #417 (line in Coconut source)

@_coconut_tco  #417 (line in Coconut source)
def context(g: Gr[_coconut_typevar_A_30, _coconut_typevar_B_33], v: int) -> Context[_coconut_typevar_A_30, _coconut_typevar_B_33]:  #417 (line in Coconut source)
    """
    context :: Graph gr => gr a b -> Node -> Context a b
    """  #420 (line in Coconut source)
    _coconut_case_match_to_1 = _match(v, g)[0]  #421 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #422 (line in Coconut source)
    if TYPE_CHECKING:  #422 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #422 (line in Coconut source)
        _coconut_match_set_name_c = _coconut_sentinel  #422 (line in Coconut source)
        c = _coconut_sentinel  #422 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #422 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #422 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #422 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_match_temp_4[0]  #422 (line in Coconut source)
            _coconut_case_match_check_1 = True  #422 (line in Coconut source)
    if _coconut_case_match_check_1:  #422 (line in Coconut source)
        c = _coconut_match_set_name_c  #422 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #422 (line in Coconut source)
        return c  #423 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #424 (line in Coconut source)
        if TYPE_CHECKING:  #424 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #424 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #424 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #424 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #424 (line in Coconut source)
                _coconut_case_match_check_1 = True  #424 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #424 (line in Coconut source)
            return _coconut_tail_call_of(error)(f"Match Exception, Node: {v}")  #425 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #421 (line in Coconut source)
        if TYPE_CHECKING:  #421 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #421 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #421 (line in Coconut source)
                _coconut.match_already_handled()  #421 (line in Coconut source)
            else:  #421 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #421 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #421 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(context)  #417 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #428 (line in Coconut source)

@_coconut_tco  #428 (line in Coconut source)
def _context_or(func: _coconut.typing.Callable[[Context[T.Any, T.Any]], _coconut_typevar_R_0], default: _coconut_typevar_R_0, g: Gr[T.Any, T.Any], v: int) -> _coconut_typevar_R_0:  #428 (line in Coconut source)
    _coconut_case_match_to_2 = _match(v, g)[0]  #429 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #430 (line in Coconut source)
    if TYPE_CHECKING:  #430 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #430 (line in Coconut source)
        _coconut_match_set_name_c = _coconut_sentinel  #430 (line in Coconut source)
        c = _coconut_sentinel  #430 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just):  #430 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #430 (line in Coconut source)
        if _coconut_match_temp_6 is not None:  #430 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_match_temp_6[0]  #430 (line in Coconut source)
            _coconut_case_match_check_2 = True  #430 (line in Coconut source)
    if _coconut_case_match_check_2:  #430 (line in Coconut source)
        c = _coconut_match_set_name_c  #430 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #430 (line in Coconut source)
        return _coconut_tail_call_of(func)(c)  #431 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #432 (line in Coconut source)
        if TYPE_CHECKING:  #432 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #432 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing):  #432 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #432 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #432 (line in Coconut source)
                _coconut_case_match_check_2 = True  #432 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #432 (line in Coconut source)
            return default  #433 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #429 (line in Coconut source)
        if TYPE_CHECKING:  #429 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #429 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #429 (line in Coconut source)
                _coconut.match_already_handled()  #429 (line in Coconut source)
            else:  #429 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #429 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #429 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_context_or)  #428 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #436 (line in Coconut source)

@_coconut_tco  #436 (line in Coconut source)
def lab(g: Gr[_coconut_typevar_A_31, T.Any], v: int) -> Maybe[_coconut_typevar_A_31]:  #436 (line in Coconut source)
    """
    lab :: Graph gr => gr a b -> Node -> Maybe a
    """  #439 (line in Coconut source)
    if v in g:  #440 (line in Coconut source)
        return _coconut_tail_call_of(Just)(g[v])  #440 (line in Coconut source)
    return nothing  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lab)  #436 (line in Coconut source)


@_coconut_tco  #443 (line in Coconut source)
def neighbors(g: Gr[T.Any, T.Any], v: int) -> T.List[int]:  #443 (line in Coconut source)
    """
    neighbors :: Graph gr => gr a b -> Node -> [Node]
    -- the nodes with an edge to or from v (once for each)
    """  #447 (line in Coconut source)
    return _coconut_tail_call_of(_context_or)(neighbors_, [], g, v)  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(neighbors)  #443 (line in Coconut source)


_coconut_typevar_B_34 = _coconut.typing.TypeVar("_coconut_typevar_B_34", infer_variance=True)  #451 (line in Coconut source)

@_coconut_tco  #451 (line in Coconut source)
def lneighbors(g: Gr[T.Any, _coconut_typevar_B_34], v: int) -> Adj[_coconut_typevar_B_34]:  #451 (line in Coconut source)
    """
    lneighbors :: Graph gr => gr a b -> Node -> Adj b
    """  #454 (line in Coconut source)
    return _coconut_tail_call_of(_context_or)(lneighbors_, [], g, v)  #455 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lneighbors)  #451 (line in Coconut source)


@_coconut_tco  #458 (line in Coconut source)
def suc(g: Gr[T.Any, T.Any], v: int) -> T.List[int]:  #458 (line in Coconut source)
    """
    suc :: Graph gr => gr a b -> Node -> [Node]
    -- the nodes that v has edges to
    """  #462 (line in Coconut source)
    return _coconut_tail_call_of(_context_or)(suc_, [], g, v)  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suc)  #458 (line in Coconut source)


@_coconut_tco  #466 (line in Coconut source)
def pre(g: Gr[T.Any, T.Any], v: int) -> T.List[int]:  #466 (line in Coconut source)
    """
    pre :: Graph gr => gr a b -> Node -> [Node]
    -- the nodes that have edges to v
    """  #470 (line in Coconut source)
    return _coconut_tail_call_of(_context_or)(pre_, [], g, v)  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pre)  #466 (line in Coconut source)


_coconut_typevar_B_35 = _coconut.typing.TypeVar("_coconut_typevar_B_35", infer_variance=True)  #474 (line in Coconut source)

@_coconut_tco  #474 (line in Coconut source)
def lsuc(g: Gr[T.Any, _coconut_typevar_B_35], v: int) -> T.List[(_coconut.typing.Tuple[int, _coconut_typevar_B_35])]:  #474 (line in Coconut source)
    """
    lsuc :: Graph gr => gr a b -> Node -> [(Node, b)]
    """  #477 (line in Coconut source)
    return _coconut_tail_call_of(_context_or)(lsuc_, [], g, v)  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lsuc)  #474 (line in Coconut source)


_coconut_typevar_B_36 = _coconut.typing.TypeVar("_coconut_typevar_B_36", infer_variance=True)  #481 (line in Coconut source)

@_coconut_tco  #481 (line in Coconut source)
def lpre(g: Gr[T.Any, _coconut_typevar_B_36], v: int) -> T.List[(_coconut.typing.Tuple[int, _coconut_typevar_B_36])]:  #481 (line in Coconut source)
    """
    lpre :: Graph gr => gr a b -> Node -> [(Node, b)]
    """  #484 (line in Coconut source)
    return _coconut_tail_call_of(_context_or)(lpre_, [], g, v)  #485 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lpre)  #481 (line in Coconut source)


_coconut_typevar_B_37 = _coconut.typing.TypeVar("_coconut_typevar_B_37", infer_variance=True)  #488 (line in Coconut source)

@_coconut_tco  #488 (line in Coconut source)
def out(g: Gr[T.Any, _coconut_typevar_B_37], v: int) -> T.List[LEdge[_coconut_typevar_B_37]]:  #488 (line in Coconut source)
    """
    out :: Graph gr => gr a b -> Node -> [LEdge b]
    -- the edges from v
    """  #492 (line in Coconut source)
    return _coconut_tail_call_of(_context_or)(out_, [], g, v)  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(out)  #488 (line in Coconut source)


_coconut_typevar_B_38 = _coconut.typing.TypeVar("_coconut_typevar_B_38", infer_variance=True)  #496 (line in Coconut source)

@_coconut_tco  #496 (line in Coconut source)
def inn(g: Gr[T.Any, _coconut_typevar_B_38], v: int) -> T.List[LEdge[_coconut_typevar_B_38]]:  #496 (line in Coconut source)
    """
    inn :: Graph gr => gr a b -> Node -> [LEdge b]
    -- the edges to v
    """  #500 (line in Coconut source)
    return _coconut_tail_call_of(_context_or)(inn_, [], g, v)  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inn)  #496 (line in Coconut source)


def outdeg(g: Gr[T.Any, T.Any], v: int) -> int:  #504 (line in Coconut source)
    """
    outdeg :: Graph gr => gr a b -> Node -> Int
    """  #507 (line in Coconut source)
    return len(suc(g, v))  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outdeg)  #504 (line in Coconut source)


def indeg(g: Gr[T.Any, T.Any], v: int) -> int:  #511 (line in Coconut source)
    """
    indeg :: Graph gr => gr a b -> Node -> Int
    """  #514 (line in Coconut source)
    return len(pre(g, v))  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indeg)  #511 (line in Coconut source)


@_coconut_tco  #518 (line in Coconut source)
def deg(g: Gr[T.Any, T.Any], v: int) -> int:  #518 (line in Coconut source)
    """
    deg :: Graph gr => gr a b -> Node -> Int
    """  #521 (line in Coconut source)
    return _coconut_tail_call_of(deg_)(context(g, v))  #522 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deg)  #518 (line in Coconut source)


def hasEdge(g: Gr[T.Any, T.Any], edge: Edge) -> bool:  #525 (line in Coconut source)
    """
    hasEdge :: Graph gr => gr a b -> Edge -> Bool
    """  #528 (line in Coconut source)
    return edge[1] in suc(g, edge[0])  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasEdge)  #525 (line in Coconut source)


def hasNeighbor(g: Gr[T.Any, T.Any], v: int, w: int) -> bool:  #532 (line in Coconut source)
    """
    hasNeighbor :: Graph gr => gr a b -> Node -> Node -> Bool
    """  #535 (line in Coconut source)
    return w in neighbors(g, v)  #536 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasNeighbor)  #532 (line in Coconut source)


_coconut_typevar_B_39 = _coconut.typing.TypeVar("_coconut_typevar_B_39", infer_variance=True)  #539 (line in Coconut source)

def hasLEdge(g: Gr[T.Any, _coconut_typevar_B_39], edge: LEdge[_coconut_typevar_B_39]) -> bool:  #539 (line in Coconut source)
    """
    hasLEdge :: (Graph gr, Eq b) => gr a b -> LEdge b -> Bool
    """  #542 (line in Coconut source)
    _coconut_where_v_3, _coconut_where_w_2, _coconut_where_l_2 = edge  #544 (line in Coconut source)


    return (_coconut_where_w_2, _coconut_where_l_2) in lsuc(g, _coconut_where_v_3)  #543 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasLEdge)  #539 (line in Coconut source)


_coconut_typevar_B_40 = _coconut.typing.TypeVar("_coconut_typevar_B_40", infer_variance=True)  #547 (line in Coconut source)

def hasNeighborAdj(g: Gr[T.Any, _coconut_typevar_B_40], v: int, adj: (_coconut.typing.Tuple[_coconut_typevar_B_40, int])) -> bool:  #547 (line in Coconut source)
    """
    hasNeighborAdj :: (Graph gr, Eq b) => gr a b -> Node -> (b, Node) -> Bool
    """  #550 (line in Coconut source)
    return adj in lneighbors(g, v)  #551 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasNeighborAdj)  #547 (line in Coconut source)


def equal(g: Gr[T.Any, T.Any], h: Gr[T.Any, T.Any]) -> bool:  #554 (line in Coconut source)
    """
    equal :: (Eq a, Eq b, Graph gr) => gr a b -> gr a b -> Bool
    -- the same as ==
    """  #558 (line in Coconut source)
    return g == h  #559 (line in Coconut source)


# Inspecting contexts:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(equal)  #554 (line in Coconut source)


def node_(c: Context[T.Any, T.Any]) -> int:  #565 (line in Coconut source)
    """
    node' :: Context a b -> Node
    """  #568 (line in Coconut source)
    return c[1]  #569 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(node_)  #565 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #572 (line in Coconut source)

def lab_(c: Context[_coconut_typevar_A_32, T.Any]) -> _coconut_typevar_A_32:  #572 (line in Coconut source)
    """
    lab' :: Context a b -> a
    """  #575 (line in Coconut source)
    return c[2]  #576 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lab_)  #572 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #579 (line in Coconut source)

def labNode_(c: Context[_coconut_typevar_A_33, T.Any]) -> LNode[_coconut_typevar_A_33]:  #579 (line in Coconut source)
    """
    labNode' :: Context a b -> LNode a
    """  #582 (line in Coconut source)
    return (c[1], c[2])  #583 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labNode_)  #579 (line in Coconut source)


def neighbors_(c: Context[T.Any, T.Any]) -> T.List[int]:  #586 (line in Coconut source)
    """
    neighbors' :: Context a b -> [Node]
    """  #589 (line in Coconut source)
    return [w for _, w in lneighbors_(c)]  #590 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(neighbors_)  #586 (line in Coconut source)


_coconut_typevar_B_41 = _coconut.typing.TypeVar("_coconut_typevar_B_41", infer_variance=True)  #593 (line in Coconut source)

def lneighbors_(c: Context[T.Any, _coconut_typevar_B_41]) -> Adj[_coconut_typevar_B_41]:  #593 (line in Coconut source)
    """
    lneighbors' :: Context a b -> Adj b
    """  #596 (line in Coconut source)
    return [*c[0], *c[3]]  #597 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lneighbors_)  #593 (line in Coconut source)


_coconut_typevar_B_42 = _coconut.typing.TypeVar("_coconut_typevar_B_42", infer_variance=True)  #600 (line in Coconut source)

def lsuc_(c: Context[T.Any, _coconut_typevar_B_42]) -> T.List[(_coconut.typing.Tuple[int, _coconut_typevar_B_42])]:  #600 (line in Coconut source)
    """
    lsuc' :: Context a b -> [(Node, b)]
    """  #603 (line in Coconut source)
# (loops can be in either part of a context that wasn't made by match)
    _coconut_where_ps_1, _coconut_where_v_4, _coconut_where___0, _coconut_where_ss_1 = c  #606 (line in Coconut source)


    return [(w, l) for l, w in _coconut_where_ss_1] + [(w, l) for l, w in _coconut_where_ps_1 if w == _coconut_where_v_4]  #605 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lsuc_)  #600 (line in Coconut source)


_coconut_typevar_B_43 = _coconut.typing.TypeVar("_coconut_typevar_B_43", infer_variance=True)  #609 (line in Coconut source)

def lpre_(c: Context[T.Any, _coconut_typevar_B_43]) -> T.List[(_coconut.typing.Tuple[int, _coconut_typevar_B_43])]:  #609 (line in Coconut source)
    """
    lpre' :: Context a b -> [(Node, b)]
    """  #612 (line in Coconut source)
    _coconut_where_ps_2, _coconut_where_v_5, _coconut_where___1, _coconut_where_ss_2 = c  #614 (line in Coconut source)


    return [(w, l) for l, w in _coconut_where_ps_2] + [(w, l) for l, w in _coconut_where_ss_2 if w == _coconut_where_v_5]  #613 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lpre_)  #609 (line in Coconut source)


def suc_(c: Context[T.Any, T.Any]) -> T.List[int]:  #617 (line in Coconut source)
    """
    suc' :: Context a b -> [Node]
    """  #620 (line in Coconut source)
    return [w for w, _ in lsuc_(c)]  #621 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suc_)  #617 (line in Coconut source)


def pre_(c: Context[T.Any, T.Any]) -> T.List[int]:  #624 (line in Coconut source)
    """
    pre' :: Context a b -> [Node]
    """  #627 (line in Coconut source)
    return [w for w, _ in lpre_(c)]  #628 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pre_)  #624 (line in Coconut source)


_coconut_typevar_B_44 = _coconut.typing.TypeVar("_coconut_typevar_B_44", infer_variance=True)  #631 (line in Coconut source)

def out_(c: Context[T.Any, _coconut_typevar_B_44]) -> T.List[LEdge[_coconut_typevar_B_44]]:  #631 (line in Coconut source)
    """
    out' :: Context a b -> [LEdge b]
    """  #634 (line in Coconut source)
    return [(c[1], w, l) for w, l in lsuc_(c)]  #635 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(out_)  #631 (line in Coconut source)


_coconut_typevar_B_45 = _coconut.typing.TypeVar("_coconut_typevar_B_45", infer_variance=True)  #638 (line in Coconut source)

def inn_(c: Context[T.Any, _coconut_typevar_B_45]) -> T.List[LEdge[_coconut_typevar_B_45]]:  #638 (line in Coconut source)
    """
    inn' :: Context a b -> [LEdge b]
    """  #641 (line in Coconut source)
    return [(w, c[1], l) for w, l in lpre_(c)]  #642 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inn_)  #638 (line in Coconut source)


def outdeg_(c: Context[T.Any, T.Any]) -> int:  #645 (line in Coconut source)
    """
    outdeg' :: Context a b -> Int
    """  #648 (line in Coconut source)
    return len(lsuc_(c))  #649 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outdeg_)  #645 (line in Coconut source)


def indeg_(c: Context[T.Any, T.Any]) -> int:  #652 (line in Coconut source)
    """
    indeg' :: Context a b -> Int
    """  #655 (line in Coconut source)
    return len(lpre_(c))  #656 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indeg_)  #652 (line in Coconut source)


def deg_(c: Context[T.Any, T.Any]) -> int:  #659 (line in Coconut source)
    """
    deg' :: Context a b -> Int
    """  #662 (line in Coconut source)
    return len(c[0]) + len(c[3])  #663 (line in Coconut source)


# Printing and ordering:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deg_)  #659 (line in Coconut source)


def prettify(g: Gr[T.Any, T.Any]) -> str:  #669 (line in Coconut source)
    """
    prettify :: (Graph gr, Show a, Show b) => gr a b -> String
    -- a line for each node, such as 1:'a'->[("edge",2)]
    """  #673 (line in Coconut source)
    return "".join((f"{v}:{show(l)}->{show(ss)}\n" for _, v, l, ss in map(_coconut_partial(context, g), nodes(g))))  #674 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettify)  #669 (line in Coconut source)


@_coconut_tco  #677 (line in Coconut source)
def prettyPrint(g: Gr[T.Any, T.Any]) -> IO[Unit]:  #677 (line in Coconut source)
    """
    prettyPrint :: (DynGraph gr, Show a, Show b) => gr a b -> IO ()
    """  #680 (line in Coconut source)
    return _coconut_tail_call_of(putStr)(prettify(g))  #681 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyPrint)  #677 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #684 (line in Coconut source)
_coconut_typevar_B_46 = _coconut.typing.TypeVar("_coconut_typevar_B_46", infer_variance=True)  #684 (line in Coconut source)
if TYPE_CHECKING:  #684 (line in Coconut source)
    class _coconut_data_fields_OrdGr(_coconut.typing.Tuple['Gr[_coconut_typevar_A_34, _coconut_typevar_B_46]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_34, _coconut_typevar_B_46]):  #684 (line in Coconut source)
        __match_args__ = ('unOrdGr',)  #684 (line in Coconut source)
        def __new__(cls, unOrdGr: 'Gr[_coconut_typevar_A_34, _coconut_typevar_B_46]'):  #684 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #684 (line in Coconut source)
        @_coconut.property  #684 (line in Coconut source)
        def unOrdGr(self) -> 'Gr[_coconut_typevar_A_34, _coconut_typevar_B_46]':  #684 (line in Coconut source)
            raise _coconut.NotImplementedError()  #684 (line in Coconut source)
else:  #684 (line in Coconut source)
    class _coconut_data_fields_OrdGr(_coconut.typing.NamedTuple("OrdGr", [("unOrdGr", 'Gr[_coconut_typevar_A_34, _coconut_typevar_B_46]')]), _coconut.typing.Generic[_coconut_typevar_A_34, _coconut_typevar_B_46]):  #684 (line in Coconut source)
        __slots__ = ()  #684 (line in Coconut source)
class OrdGr(_coconut_data_fields_OrdGr[_coconut_typevar_A_34, _coconut_typevar_B_46], _coconut.typing.Generic[_coconut_typevar_A_34, _coconut_typevar_B_46]):  #684 (line in Coconut source)
    """
    newtype OrdGr gr a b = OrdGr {unOrdGr :: gr a b}
    -- graphs ordered by their nodes and then their edges
    """  #688 (line in Coconut source)

    __slots__ = ()  #684 (line in Coconut source)
    _coconut_is_data = True  #684 (line in Coconut source)
    __match_args__ = ('unOrdGr',)  #684 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #684 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #684 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #684 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #684 (line in Coconut source)
    def __eq__(self, other):  #684 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #684 (line in Coconut source)
    def __hash__(self):  #684 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #684 (line in Coconut source)
    if not TYPE_CHECKING:  #684 (line in Coconut source)
        unOrdGr: Gr[_coconut_typevar_A_34, _coconut_typevar_B_46]  #684 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #684 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #684 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #684 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #684 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #684 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unOrdGr,) = _coconut.data_field_getters(1)  #684 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #684 (line in Coconut source)

    def __lt__(self, other: T.Any) -> bool:  #690 (line in Coconut source)
        return _ordering_key(self) < _ordering_key(other)  #690 (line in Coconut source)


    def __le__(self, other: T.Any) -> bool:  #692 (line in Coconut source)
        return _ordering_key(self) <= _ordering_key(other)  #692 (line in Coconut source)


    def __gt__(self, other: T.Any) -> bool:  #694 (line in Coconut source)
        return _ordering_key(self) > _ordering_key(other)  #694 (line in Coconut source)


    def __ge__(self, other: T.Any) -> bool:  #696 (line in Coconut source)
        return _ordering_key(self) >= _ordering_key(other)  #696 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unOrdGr',))  #696 (line in Coconut source)

def _ordering_key(g: OrdGr[T.Any, T.Any]) -> T.Any:  #699 (line in Coconut source)
    return (labNodes(g.unOrdGr), sorted(labEdges(g.unOrdGr)))  #699 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ordering_key)  #699 (line in Coconut source)


__all__ = [  #702 (line in Coconut source)
    "UNode",  #703 (line in Coconut source)
    "Edge",  #704 (line in Coconut source)
    "UEdge",  #705 (line in Coconut source)
    "MContext",  #706 (line in Coconut source)
    "Decomp",  #707 (line in Coconut source)
    "GDecomp",  #708 (line in Coconut source)
    "UContext",  #709 (line in Coconut source)
    "UDecomp",  #710 (line in Coconut source)
    "Path",  #711 (line in Coconut source)
    "UPath",  #712 (line in Coconut source)
    "Gr",  #713 (line in Coconut source)
    "Node",  #714 (line in Coconut source)
    "LNode",  #715 (line in Coconut source)
    "LEdge",  #716 (line in Coconut source)
    "Adj",  #717 (line in Coconut source)
    "Context",  #718 (line in Coconut source)
    "LPath",  #719 (line in Coconut source)
    "LP",  #720 (line in Coconut source)
    "empty",  #721 (line in Coconut source)
    "isEmpty",  #722 (line in Coconut source)
    "match",  #723 (line in Coconut source)
    "mkGraph",  #724 (line in Coconut source)
    "labNodes",  #725 (line in Coconut source)
    "matchAny",  #726 (line in Coconut source)
    "noNodes",  #727 (line in Coconut source)
    "nodeRange",  #728 (line in Coconut source)
    "labEdges",  #729 (line in Coconut source)
    "insert",  #730 (line in Coconut source)
    "order",  #731 (line in Coconut source)
    "size",  #732 (line in Coconut source)
    "ufold",  #733 (line in Coconut source)
    "gmap",  #734 (line in Coconut source)
    "nmap",  #735 (line in Coconut source)
    "emap",  #736 (line in Coconut source)
    "nemap",  #737 (line in Coconut source)
    "nodes",  #738 (line in Coconut source)
    "edges",  #739 (line in Coconut source)
    "toEdge",  #740 (line in Coconut source)
    "edgeLabel",  #741 (line in Coconut source)
    "toLEdge",  #742 (line in Coconut source)
    "newNodes",  #743 (line in Coconut source)
    "gelem",  #744 (line in Coconut source)
    "insNode",  #745 (line in Coconut source)
    "insEdge",  #746 (line in Coconut source)
    "delNode",  #747 (line in Coconut source)
    "delEdge",  #748 (line in Coconut source)
    "delLEdge",  #749 (line in Coconut source)
    "delAllLEdge",  #750 (line in Coconut source)
    "insNodes",  #751 (line in Coconut source)
    "insEdges",  #752 (line in Coconut source)
    "delNodes",  #753 (line in Coconut source)
    "delEdges",  #754 (line in Coconut source)
    "buildGr",  #755 (line in Coconut source)
    "mkUGraph",  #756 (line in Coconut source)
    "gfiltermap",  #757 (line in Coconut source)
    "labnfilter",  #758 (line in Coconut source)
    "nfilter",  #759 (line in Coconut source)
    "labfilter",  #760 (line in Coconut source)
    "subgraph",  #761 (line in Coconut source)
    "context",  #762 (line in Coconut source)
    "lab",  #763 (line in Coconut source)
    "neighbors",  #764 (line in Coconut source)
    "lneighbors",  #765 (line in Coconut source)
    "suc",  #766 (line in Coconut source)
    "pre",  #767 (line in Coconut source)
    "lsuc",  #768 (line in Coconut source)
    "lpre",  #769 (line in Coconut source)
    "out",  #770 (line in Coconut source)
    "inn",  #771 (line in Coconut source)
    "outdeg",  #772 (line in Coconut source)
    "indeg",  #773 (line in Coconut source)
    "deg",  #774 (line in Coconut source)
    "hasEdge",  #775 (line in Coconut source)
    "hasNeighbor",  #776 (line in Coconut source)
    "hasLEdge",  #777 (line in Coconut source)
    "hasNeighborAdj",  #778 (line in Coconut source)
    "equal",  #779 (line in Coconut source)
    "node_",  #780 (line in Coconut source)
    "lab_",  #781 (line in Coconut source)
    "labNode_",  #782 (line in Coconut source)
    "neighbors_",  #783 (line in Coconut source)
    "lneighbors_",  #784 (line in Coconut source)
    "lsuc_",  #785 (line in Coconut source)
    "lpre_",  #786 (line in Coconut source)
    "suc_",  #787 (line in Coconut source)
    "pre_",  #788 (line in Coconut source)
    "out_",  #789 (line in Coconut source)
    "inn_",  #790 (line in Coconut source)
    "outdeg_",  #791 (line in Coconut source)
    "indeg_",  #792 (line in Coconut source)
    "deg_",  #793 (line in Coconut source)
    "prettify",  #794 (line in Coconut source)
    "prettyPrint",  #795 (line in Coconut source)
    "OrdGr"]  #796 (line in Coconut source)
